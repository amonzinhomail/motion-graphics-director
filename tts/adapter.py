"""
Adaptador desacoplado de geração de voz multi-falante (TTS) — sem modelos pesados no plugin.
Suporta 3 modos configuráveis:
  - "mock"  : gera um .wav curto de teste (48 kHz) sem depender de IA
  - "local" : envia requisição para http://127.0.0.1:8765/generate (VoxCPM2 / Qwen3-TTS / ZONOS3-Mini)
  - "cloud" : ElevenLabs ou Azure Speech lendo chaves do .env
"""

import json
import math
import os
import shutil
import struct
import subprocess
import urllib.error
import urllib.request
import wave
from pathlib import Path

TTS_ROOT = Path(__file__).resolve().parent
REGISTRY_PATH = TTS_ROOT / "voices" / "registry.json"
ENV_PATH = TTS_ROOT / ".env"
TARGET_SAMPLE_RATE = 48000


def _load_env() -> dict:
    env = dict(os.environ)
    if ENV_PATH.exists():
        for raw_line in ENV_PATH.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return env


def load_registry() -> dict:
    if not REGISTRY_PATH.exists():
        raise FileNotFoundError(f"Registro de vozes não encontrado: {REGISTRY_PATH}")
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def get_wav_duration_s(wav_path: str | Path) -> float:
    with wave.open(str(wav_path), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return round(frames / float(rate), 3) if rate > 0 else 0.0


def _ensure_wav_48k(src_bytes: bytes, src_ext: str, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if src_ext.lower() == ".wav" and len(src_bytes) >= 44 and src_bytes[:4] == b"RIFF":
        tmp_raw = output_path.with_suffix(".raw.wav")
        tmp_raw.write_bytes(src_bytes)
        try:
            with wave.open(str(tmp_raw), "rb") as wf:
                if wf.getframerate() == TARGET_SAMPLE_RATE and wf.getsampwidth() == 2:
                    shutil.move(str(tmp_raw), str(output_path))
                    return
        except wave.Error:
            pass
        ffmpeg = shutil.which("ffmpeg")
        if ffmpeg:
            subprocess.run(
                [ffmpeg, "-y", "-i", str(tmp_raw), "-ar", str(TARGET_SAMPLE_RATE), "-ac", "1", "-c:a", "pcm_s16le", str(output_path)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            tmp_raw.unlink(missing_ok=True)
            return
        shutil.move(str(tmp_raw), str(output_path))
        return

    tmp_in = output_path.with_suffix(src_ext or ".bin")
    tmp_in.write_bytes(src_bytes)
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        tmp_in.unlink(missing_ok=True)
        raise RuntimeError("ffmpeg não encontrado no PATH para converter áudio para WAV 48 kHz.")
    subprocess.run(
        [ffmpeg, "-y", "-i", str(tmp_in), "-ar", str(TARGET_SAMPLE_RATE), "-ac", "1", "-c:a", "pcm_s16le", str(output_path)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    tmp_in.unlink(missing_ok=True)


def _generate_mock_wav(speaker: str, text: str, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Duração proporcional curta (0.6s a 1.8s) + tom distinto por speaker para validar visual/áudio
    word_count = max(1, len(text.split()))
    dur_s = min(1.8, max(0.6, 0.35 + word_count * 0.08))
    n_frames = int(TARGET_SAMPLE_RATE * dur_s)
    base_freq = 280.0 + (sum(ord(c) for c in speaker) % 7) * 55.0

    with wave.open(str(output_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(TARGET_SAMPLE_RATE)
        frames = bytearray()
        beep_frames = int(TARGET_SAMPLE_RATE * 0.18)
        for i in range(n_frames):
            if i < beep_frames:
                env = math.sin(math.pi * i / beep_frames)
                val = int(7500 * env * math.sin(2 * math.pi * base_freq * (i / TARGET_SAMPLE_RATE)))
            else:
                val = 0
            frames.extend(struct.pack("<h", val))
        wf.writeframes(bytes(frames))


def _generate_local_wav(speaker: str, text: str, voice_cfg: dict, registry: dict, env: dict, output_path: Path) -> None:
    endpoint = env.get("LOCAL_TTS_URL") or registry.get("local_endpoint") or "http://127.0.0.1:8765/generate"
    ref_raw = voice_cfg.get("ref_audio", "")
    ref_path = str((TTS_ROOT / ref_raw).resolve()) if ref_raw and not os.path.isabs(ref_raw) else ref_raw

    payload = json.dumps({
        "speaker": speaker,
        "text": text,
        "language": voice_cfg.get("language", "pt"),
        "speed": voice_cfg.get("speed", 1.0),
        "ref_audio": ref_path,
        "sample_rate": TARGET_SAMPLE_RATE,
        "output_path": str(output_path),
    }).encode("utf-8")

    req = urllib.request.Request(endpoint, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            ctype = (resp.headers.get("Content-Type") or "").lower()
            body = resp.read()
            if "application/json" in ctype:
                info = json.loads(body.decode("utf-8"))
                gen_path = Path(info.get("output_path") or info.get("path") or output_path)
                if not gen_path.exists():
                    raise RuntimeError(f"Servidor local retornou JSON sem arquivo válido: {info}")
                _ensure_wav_48k(gen_path.read_bytes(), gen_path.suffix or ".wav", output_path)
            else:
                ext = ".mp3" if "mpeg" in ctype or "mp3" in ctype else ".wav"
                _ensure_wav_48k(body, ext, output_path)
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Falha ao conectar no servidor TTS local ({endpoint}): {exc}") from exc


def _generate_cloud_wav(speaker: str, text: str, voice_cfg: dict, env: dict, output_path: Path) -> None:
    provider = (voice_cfg.get("cloud_provider") or "elevenlabs").lower()
    voice_id = voice_cfg.get("voice_id") or ""

    if provider == "elevenlabs":
        api_key = env.get("ELEVENLABS_API_KEY", "")
        if not api_key:
            raise RuntimeError("ELEVENLABS_API_KEY não configurada no .env.")
        if not voice_id:
            raise RuntimeError(f"voice_id não definido para '{speaker}' no registry.json.")
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
        payload = json.dumps({
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
        }).encode("utf-8")
        req = urllib.request.Request(
            url, data=payload,
            headers={"xi-api-key": api_key, "Content-Type": "application/json", "Accept": "audio/mpeg"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            _ensure_wav_48k(resp.read(), ".mp3", output_path)
        return

    if provider == "azure":
        az_key = env.get("AZURE_SPEECH_KEY", "")
        az_region = env.get("AZURE_SPEECH_REGION", "brazilsouth")
        if not az_key:
            raise RuntimeError("AZURE_SPEECH_KEY não configurada no .env.")
        az_voice = voice_id or "pt-BR-AntonioNeural"
        rate_pct = int(round((float(voice_cfg.get("speed", 1.0)) - 1.0) * 100))
        ssml = (
            f"<speak version='1.0' xml:lang='pt-BR'>"
            f"<voice name='{az_voice}'><prosody rate='{rate_pct:+d}%'>{text}</prosody></voice></speak>"
        ).encode("utf-8")
        url = f"https://{az_region}.tts.speech.microsoft.com/cognitiveservices/v1"
        req = urllib.request.Request(
            url, data=ssml,
            headers={
                "Ocp-Apim-Subscription-Key": az_key,
                "Content-Type": "application/ssml+xml",
                "X-Microsoft-OutputFormat": "riff-48khz-16bit-mono-pcm",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            _ensure_wav_48k(resp.read(), ".wav", output_path)
        return

    raise ValueError(f"Provedor cloud não suportado: {provider}")


def generateSpeech(speaker: str, text: str, outputPath: str, mode: str | None = None) -> dict:
    """
    Função única de síntese desacoplada.
    Modos: "mock" | "local" | "cloud" (se mode=None, usa default_mode do registry.json).
    Retorna {"path": str, "duration_s": float, "mode": str, "speaker": str}.
    """
    registry = load_registry()
    env = _load_env()
    sp_key = speaker.strip().lower()
    voice_cfg = registry.get("speakers", {}).get(sp_key)
    if not voice_cfg:
        raise KeyError(f"Speaker '{speaker}' não encontrado em voices/registry.json.")

    active_mode = (mode or registry.get("default_mode") or "mock").lower()
    out_path = Path(outputPath).resolve()

    if active_mode == "mock":
        _generate_mock_wav(sp_key, text, out_path)
    elif active_mode == "local":
        _generate_local_wav(sp_key, text, voice_cfg, registry, env, out_path)
    elif active_mode == "cloud":
        _generate_cloud_wav(sp_key, text, voice_cfg, env, out_path)
    else:
        raise ValueError(f"Modo TTS inválido: '{active_mode}'. Use 'mock', 'local' ou 'cloud'.")

    return {
        "speaker": sp_key,
        "mode": active_mode,
        "path": str(out_path),
        "duration_s": get_wav_duration_s(out_path),
    }

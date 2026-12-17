"""
Gerador em lote de falas multi-voz + manifesto com duração exata (48 kHz WAV + cache).
"""

import argparse
import json
import re
from pathlib import Path
from typing import Callable

from adapter import generateSpeech, get_wav_duration_s


def _safe_slug(val: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", str(val).strip()).strip("_") or "item"


def generate_batch(
    script_items: list[dict],
    output_dir: str | Path,
    mode: str | None = None,
    use_cache: bool = True,
    on_progress: Callable[[str, str, float | None, str | None], None] | None = None,
) -> dict:
    """
    Recebe roteiro [{ id, speaker, text }], salva cada fala em output_audio/{id}_{speaker}.wav (48 kHz),
    reaproveita arquivos existentes válidos quando use_cache=True e gera manifest.json.
    """
    out_dir = Path(output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = []

    for item in script_items:
        item_id = _safe_slug(str(item["id"]))
        speaker = str(item["speaker"]).strip().lower()
        text = str(item["text"]).strip()
        wav_path = out_dir / f"{item_id}_{speaker}.wav"

        if on_progress:
            on_progress(str(item["id"]), "gerando", None, None)

        try:
            cached = use_cache and wav_path.exists() and wav_path.stat().st_size > 44
            if cached:
                dur = get_wav_duration_s(wav_path)
            else:
                res = generateSpeech(speaker, text, str(wav_path), mode=mode)
                dur = res["duration_s"]

            entries.append({
                "id": str(item["id"]),
                "speaker": speaker,
                "text": text,
                "filename": wav_path.name,
                "path": str(wav_path),
                "duration_s": dur,
                "cached": cached,
            })
            if on_progress:
                on_progress(str(item["id"]), "concluído", dur, None)
        except Exception as exc:
            if on_progress:
                on_progress(str(item["id"]), "erro", None, str(exc))
            raise

    manifest = {
        "sample_rate": 48000,
        "count": len(entries),
        "total_duration_s": round(sum(e["duration_s"] for e in entries), 3),
        "items": entries,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"manifest_path": str(manifest_path), **manifest}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gerador em lote TTS multi-voz (48 kHz + manifest.json)")
    parser.add_argument("--script", required=True, help="Caminho para JSON [{id, speaker, text}]")
    parser.add_argument("--out", default="output_audio", help="Diretório de saída dos .wav e manifest.json")
    parser.add_argument("--mode", default=None, choices=["mock", "local", "cloud"], help="Modo TTS")
    parser.add_argument("--no-cache", action="store_true", help="Força regerar mesmo se o .wav já existir")
    args = parser.parse_args()

    items = json.loads(Path(args.script).read_text(encoding="utf-8"))
    result = generate_batch(items, args.out, mode=args.mode, use_cache=not args.no_cache)
    print(f"OK: {result['count']} áudios | total={result['total_duration_s']}s | {result['manifest_path']}")

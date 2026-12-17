"""
Servidor HTTP mínimo para UI de teste 1 voz, geração em lote e status por linha.
Uso: python server.py (abre http://127.0.0.1:8780)
"""

import json
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from adapter import TTS_ROOT, generateSpeech, load_registry
from batch import generate_batch

UI_PATH = TTS_ROOT / "ui" / "index.html"
SAMPLE_PATH = TTS_ROOT / "sample_script.json"
DEFAULT_OUT = TTS_ROOT / "output_audio"

STATE_LOCK = threading.Lock()
BATCH_STATE = {"running": False, "manifest_path": None, "items": []}


def _run_batch_bg(items: list[dict], out_dir: Path, mode: str, use_cache: bool) -> None:
    def on_prog(item_id: str, status: str, dur: float | None, err: str | None) -> None:
        with STATE_LOCK:
            for row in BATCH_STATE["items"]:
                if row["id"] == item_id:
                    row["status"] = status
                    if dur is not None:
                        row["duration_s"] = dur
                    if err:
                        row["error"] = err
                    break

    try:
        res = generate_batch(items, out_dir, mode=mode, use_cache=use_cache, on_progress=on_prog)
        with STATE_LOCK:
            BATCH_STATE["manifest_path"] = res["manifest_path"]
    except Exception:
        pass
    finally:
        with STATE_LOCK:
            BATCH_STATE["running"] = False


class TTSHandler(BaseHTTPRequestHandler):
    def _send_json(self, code: int, payload: dict) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(body.decode("utf-8"))

    def do_GET(self) -> None:
        path = urllib.parse.urlparse(self.path).path
        if path in ("/", "/index.html"):
            html = UI_PATH.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return

        if path == "/api/registry":
            reg = load_registry()
            sample = json.loads(SAMPLE_PATH.read_text(encoding="utf-8")) if SAMPLE_PATH.exists() else []
            self._send_json(200, {
                "default_mode": reg.get("default_mode", "mock"),
                "speakers": list(reg.get("speakers", {}).keys()),
                "sample_script": sample,
            })
            return

        if path == "/api/status":
            with STATE_LOCK:
                self._send_json(200, BATCH_STATE)
            return

        if path.startswith("/audio/"):
            fname = Path(urllib.parse.unquote(path[len("/audio/"):])).name
            wav = DEFAULT_OUT / fname
            if wav.exists():
                data = wav.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "audio/wav")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            self._send_json(404, {"error": "Áudio não encontrado"})
            return

        self._send_json(404, {"error": "Rota não encontrada"})

    def do_POST(self) -> None:
        path = urllib.parse.urlparse(self.path).path
        try:
            data = self._read_json()
        except Exception as exc:
            self._send_json(400, {"error": f"JSON inválido: {exc}"})
            return

        if path == "/api/test":
            try:
                speaker = data["speaker"]
                text = data["text"]
                mode = data.get("mode") or "mock"
                DEFAULT_OUT.mkdir(parents=True, exist_ok=True)
                out_wav = DEFAULT_OUT / f"_preview_{speaker}.wav"
                res = generateSpeech(speaker, text, str(out_wav), mode=mode)
                res["audio_url"] = f"/audio/{out_wav.name}"
                self._send_json(200, res)
            except Exception as exc:
                self._send_json(500, {"error": str(exc)})
            return

        if path == "/api/batch":
            with STATE_LOCK:
                if BATCH_STATE["running"]:
                    self._send_json(409, {"error": "Lote já está em execução."})
                    return
                items = data.get("items") or []
                mode = data.get("mode") or "mock"
                use_cache = bool(data.get("use_cache", True))
                BATCH_STATE["running"] = True
                BATCH_STATE["manifest_path"] = None
                BATCH_STATE["items"] = [
                    {"id": str(it["id"]), "speaker": it["speaker"], "text": it["text"], "status": "pendente", "duration_s": None, "error": None}
                    for it in items
                ]
            t = threading.Thread(target=_run_batch_bg, args=(items, DEFAULT_OUT, mode, use_cache), daemon=True)
            t.start()
            self._send_json(202, {"ok": True})
            return

        self._send_json(404, {"error": "Rota não encontrada"})

    def log_message(self, format: str, *args) -> None:
        return


if __name__ == "__main__":
    srv = ThreadingHTTPServer(("127.0.0.1", 8780), TTSHandler)
    print("TTS UI rodando em http://127.0.0.1:8780 (Ctrl+C para encerrar)")
    srv.serve_forever()

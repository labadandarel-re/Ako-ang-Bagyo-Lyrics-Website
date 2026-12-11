"""Local server for the Ako ang Bagyo website.

Run:  python server.py
Then open http://localhost:8000 (it opens by itself).
Typing text on the page and pressing G opens the lyrics window with that text
in place of MANNY TAGAAN.
"""
import json
import os
import subprocess
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "ako ang bagyo - SHEAN.py")
PAGE = os.path.join(HERE, "index.html")
HOST, PORT = "127.0.0.1", 8000
MAX_LEN = 40

proc = None
lock = threading.Lock()


def clean(text):
    text = " ".join(str(text).split())
    text = "".join(ch for ch in text if ch.isprintable())
    return text.strip()[:MAX_LEN]


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            with open(PAGE, "rb") as f:
                self._send(200, f.read(), "text/html; charset=utf-8")
        else:
            self._send(404, {"error": "Not found"})

    def do_POST(self):
        global proc
        if self.path != "/run":
            return self._send(404, {"error": "Not found"})
        # Requiring JSON keeps other websites from triggering this from your browser.
        if "application/json" not in self.headers.get("Content-Type", ""):
            return self._send(415, {"error": "Expected JSON"})
        try:
            size = min(int(self.headers.get("Content-Length", "0")), 4096)
            payload = json.loads(self.rfile.read(size) or b"{}")
        except (ValueError, json.JSONDecodeError):
            return self._send(400, {"error": "Bad request"})

        text = clean(payload.get("text", ""))
        if not text:
            return self._send(400, {"error": "Type something first."})

        with lock:
            if proc is not None and proc.poll() is None:
                return self._send(409, {"error": "The lyrics window is already running. Press Esc to close it, then try again."})
            proc = subprocess.Popen([sys.executable, SCRIPT, text], cwd=HERE)
        self._send(200, {"ok": True, "text": text})

    def log_message(self, fmt, *args):
        pass


def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    url = f"http://localhost:{PORT}"
    print(f"Website running at {url}  (Ctrl+C to stop)")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

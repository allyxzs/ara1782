"""Local-only HTTP server on 127.0.0.1:17820."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import compute, DEMO
from .web import PAGE
PORT = 17820
class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/":
            body = PAGE.encode()
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
        elif self.path == "/api/health": self._json(200, {"ok": True, "agente": "ara1782", "porta": PORT})
        elif self.path == "/api/demo": self._json(200, compute(DEMO))
        else: self._json(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/api/guide": return self._json(404, {"error": "not found"})
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            self._json(200, compute(data))
        except Exception as e: self._json(400, {"error": str(e)})
    def log_message(self, *a): pass
def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)
def serve():
    print(f"ARA 1782 on http://127.0.0.1:{PORT}")
    make_server().serve_forever()

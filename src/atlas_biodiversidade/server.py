"""Local HTTP server for ARA 1032 — binds only to 127.0.0.1."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import AGENT, DEMO_DATASET, PORT, atlas, demo_report
from .web import render_page


def make_server(port=PORT):
    class Handler(BaseHTTPRequestHandler):
        def _send(self, code, body, content_type="application/json"):
            data = body if isinstance(body, bytes) else body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _json(self, code, payload):
            self._send(code, json.dumps(payload, ensure_ascii=False))

        def do_GET(self):
            if self.path == "/":
                self._send(200, render_page(), "text/html; charset=utf-8")
            elif self.path == "/api/health":
                self._json(200, {"ok": True, "agente": AGENT, "porta": PORT})
            elif self.path == "/api/demo":
                self._json(200, {"dataset": DEMO_DATASET, "report": demo_report()})
            else:
                self._json(404, {"error": "not found"})

        def do_POST(self):
            if self.path != "/api/atlas":
                self._json(404, {"error": "not found"})
                return
            try:
                length = int(self.headers.get("Content-Length", 0))
                payload = json.loads(self.rfile.read(length) or b"{}")
                self._json(200, atlas(payload))
            except (ValueError, json.JSONDecodeError) as exc:
                self._json(400, {"error": str(exc)})

        def log_message(self, *args):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(port=PORT):
    server = make_server(port)
    print(f"ARA 1032 Biodiversity Atlas at http://127.0.0.1:{port}/ (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

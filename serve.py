#!/usr/bin/env python3
"""Local preview server for the city population viewer.

Some browser and dev-tool integrations probe `/health` when they open a localhost
URL. `python -m http.server` has no such route, so that probe returns 404 even
though the actual page is fine. This server serves the project folder and answers
`/health` (and `/healthz`) with 200.

Usage:
    python serve.py          # http://localhost:8000/
    python serve.py 8080     # custom port
"""
import http.server
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PORT = 8000


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE, **kwargs)

    def do_GET(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]
        if path in ("/health", "/healthz"):
            self._plain(200, b"ok\n")
            return
        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

    def _plain(self, status, body):
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PORT
    with http.server.ThreadingHTTPServer(("", port), Handler) as httpd:
        print(f"Serving {BASE}")
        print(f"Open http://localhost:{port}/")
        print("Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3

import http.server
import socketserver
import subprocess
import threading
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def check_http_assets(port):
    for path in ("", "css/style.css", "js/app.js", "js/features.js", "favicon.svg"):
        url = f"http://127.0.0.1:{port}/{path}"
        with urllib.request.urlopen(url, timeout=5) as response:
            assert response.status == 200, f"{url} returned {response.status}"
            assert response.read(), f"{url} returned an empty response"


def main():
    for script in ("js/app.js", "js/features.js"):
        subprocess.run(["node", "--check", str(ROOT / script)], check=True)

    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(ROOT), **kwargs)
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as server:
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            check_http_assets(port)
        finally:
            server.shutdown()
            thread.join()

    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'aria-modal="true"' in html
    assert 'href="favicon.svg"' in html
    print("Static smoke test passed")


if __name__ == "__main__":
    main()

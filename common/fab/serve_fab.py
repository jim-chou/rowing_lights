"""Serve a board's three JLCPCB files to JLCPCB's quote page, for uploading them from the browser.

The quote page (https://cart.jlcpcb.com/quote) takes files only through its file inputs. An agent
driving the browser cannot pick local files, so it fetches them from this server inside the page
and hands them to the input with a DataTransfer (see AGENTS.md, "JLCPCB quotes").

Serves only gerbers.zip, bom.csv and cpl.csv from FAB_DIR, only on 127.0.0.1:8765, and allows only
https://cart.jlcpcb.com to read them (CORS, including Chrome's private-network preflight).

Usage:  .venv/Scripts/python.exe -I common/fab/serve_fab.py designs/d18650/combined/fab/jlcpcb
Run it in the background and stop it (by its own PID or task) when the upload is done.
"""
import sys

if __name__ == "__main__" and {"-h", "--help"} & set(sys.argv[1:]):
    print(__doc__)
    sys.exit()

import http.server
import os

if len(sys.argv) < 2:
    sys.exit(__doc__)
ROOT = sys.argv[1]
ALLOWED = {"gerbers.zip", "bom.csv", "cpl.csv"}


class Handler(http.server.BaseHTTPRequestHandler):
    def cors(self):
        self.send_header("Access-Control-Allow-Origin", "https://cart.jlcpcb.com")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Access-Control-Allow-Methods", "GET")
        self.send_header("Access-Control-Allow-Headers", "*")

    def do_OPTIONS(self):
        self.send_response(204)
        self.cors()
        self.end_headers()

    def do_GET(self):
        name = self.path.strip("/")
        if name not in ALLOWED:
            self.send_response(404)
            self.end_headers()
            return
        with open(os.path.join(ROOT, name), "rb") as f:
            data = f.read()
        self.send_response(200)
        self.cors()
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


http.server.HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()

"""Serve a board's three JLCPCB files to JLCPCB's quote page, for uploading them from the browser.

The quote page (https://cart.jlcpcb.com/quote) takes files only through its file inputs. An agent
driving the browser cannot pick local files, so it fetches them from this server inside the page
and hands them to the input with a DataTransfer (see common/fab/JLCPCB_QUOTES.md).

Serves only gerbers.zip, bom.csv and cpl.csv from FAB_DIR, only on 127.0.0.1:8765, and allows only
https://cart.jlcpcb.com to read them (CORS, including Chrome's private-network preflight).

Usage:  .venv/Scripts/python.exe -I common/fab/serve_fab.py designs/d18650/combined/fab/jlcpcb
Run it in the background and stop it (by its own PID or task) when the upload is done.
"""
import argparse
import os
import sys

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("fab_dir", metavar="FAB_DIR", help="folder containing gerbers.zip, bom.csv and cpl.csv")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import http.server

ROOT = ""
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


def main(fab_dir, rec=None):
    global ROOT
    ROOT = fab_dir
    if rec is not None:
        rec.work["fab_dir"] = fab_dir
    http.server.HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.fab_dir, rec)

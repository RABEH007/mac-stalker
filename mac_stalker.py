#!/usr/bin/env python3
"""Mac Stalker — run a local web interface for scanning your network.

Usage:
    python mac_stalker.py
    python mac_stalker.py --port 8899 --no-open
"""

from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from stalker.server import VERSION, serve  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="mac-stalker",
        description="Mac Stalker — local network and MAC address scanner with a web UI.",
    )
    parser.add_argument("--host", default="127.0.0.1", help="address to bind (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765, help="port to listen on (default: 8765)")
    parser.add_argument(
        "--no-open",
        action="store_true",
        help="do not open the browser automatically",
    )
    parser.add_argument("--version", action="version", version=f"Mac Stalker {VERSION}")
    args = parser.parse_args()

    serve(host=args.host, port=args.port, open_browser=not args.no_open)


if __name__ == "__main__":
    main()

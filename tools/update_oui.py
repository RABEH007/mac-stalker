#!/usr/bin/env python3
"""Rebuild data/oui.csv from the official IEEE OUI registry.

Usage:
    python tools/update_oui.py
    python tools/update_oui.py --url https://standards-oui.ieee.org/oui/oui.csv
"""

from __future__ import annotations

import argparse
import csv
import io
import os
import sys
import urllib.request

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_OUT = os.path.join(BASE_DIR, "data", "oui.csv")
DEFAULT_URL = "https://standards-oui.ieee.org/oui/oui.csv"


def download(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "mac-stalker/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8", errors="replace")


def build(text: str) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    reader = csv.DictReader(io.StringIO(text))
    for row in reader:
        if (row.get("Registry") or "").strip() != "MA-L":
            continue
        prefix = (row.get("Assignment") or "").strip().upper()
        if len(prefix) != 6 or any(c not in "0123456789ABCDEF" for c in prefix):
            continue
        org = " ".join((row.get("Organization Name") or "").split())
        if org:
            rows.append((prefix, org))
    rows.sort()
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL)
    parser.add_argument("--out", default=DEFAULT_OUT)
    args = parser.parse_args()

    print(f"تحميل {args.url} …")
    text = download(args.url)
    rows = build(text)
    if not rows:
        print("لم يتم العثور على أي إدخالات MA-L.", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerows(rows)

    size_kb = os.path.getsize(args.out) / 1024
    print(f"تمت الكتابة: {len(rows)} شركة → {args.out} ({size_kb:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

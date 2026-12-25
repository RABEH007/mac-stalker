"""Offline MAC address vendor lookup backed by the IEEE OUI registry.

The bundled database (data/oui.csv) contains the 24-bit MA-L assignments
from the IEEE OUI registry: one "PREFIX,Organization" line per vendor.
"""

from __future__ import annotations

import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PATH = os.path.join(BASE_DIR, "data", "oui.csv")

_HEX_RE = re.compile(r"[^0-9A-Fa-f]")


def normalize_mac(value: str | None) -> str | None:
    """Return a MAC address as 12 uppercase hex characters, or None."""
    if not value:
        return None
    raw = _HEX_RE.sub("", str(value))
    if len(raw) != 12:
        return None
    return raw.upper()


def format_mac(value: str | None) -> str:
    """Return a colon-separated uppercase MAC, or an empty string."""
    norm = normalize_mac(value)
    if not norm:
        return ""
    return ":".join(norm[i:i + 2] for i in range(0, 12, 2))


def is_locally_administered(mac: str) -> bool:
    """True for randomized / locally administered addresses (common on phones)."""
    norm = normalize_mac(mac)
    if not norm:
        return False
    return bool(int(norm[:2], 16) & 0x02)


class OuiDB:
    """Vendor lookup table loaded from a compact OUI CSV file."""

    def __init__(self, path: str | None = None):
        self.path = path or DEFAULT_PATH
        self.entries: dict[str, str] = {}
        self.load()

    def load(self) -> None:
        self.entries.clear()
        try:
            with open(self.path, encoding="utf-8", errors="replace") as handle:
                for line in handle:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    prefix, sep, org = line.partition(",")
                    if not sep:
                        continue
                    prefix = prefix.strip().upper()
                    if len(prefix) != 6 or any(c not in "0123456789ABCDEF" for c in prefix):
                        continue
                    org = org.strip().strip('"')
                    if org:
                        self.entries[prefix] = org
        except OSError:
            # The tool still works without the vendor database.
            self.entries = {}

    def __len__(self) -> int:
        return len(self.entries)

    def lookup(self, mac: str | None) -> str | None:
        """Return the vendor name, a marker for randomized MACs, or None."""
        norm = normalize_mac(mac)
        if not norm:
            return None
        if is_locally_administered(norm):
            return "خاص (MAC عشوائي)"
        return self.entries.get(norm[:6])

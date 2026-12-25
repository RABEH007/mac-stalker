"""Local network discovery and MAC address scanning for Mac Stalker.

The scanner works without root privileges and without third-party Python
packages. It combines three sources of information:

1. A concurrent ICMP ping sweep to find live hosts.
2. The kernel neighbor table (``ip neigh`` or ``/proc/net/arp``) for MAC
   addresses and their state.
3. The bundled IEEE OUI registry for vendor names.

On Android/Termux the kernel may hide the neighbor table from unprivileged
apps. In that case the scan still lists hosts that answered the ping sweep,
and reports a warning instead of failing.
"""

from __future__ import annotations

import ipaddress
import json
import os
import re
import shutil
import socket
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Callable, Iterable

MAX_HOSTS = 1024
DEFAULT_WORKERS = 64
DEFAULT_TIMEOUT = 1.0

# Termux usually exposes Android's toybox binaries in /system/bin; fall back
# to them when the Termux package is not installed.
def _resolve(name: str, fallback: str) -> str:
    return shutil.which(name) or (fallback if os.path.exists(fallback) else name)


IP_BIN = _resolve("ip", "/system/bin/ip")
PING_BIN = _resolve("ping", "/system/bin/ping")

_IP_ADDR_RE = re.compile(
    r"^\d+:\s+(\S+)\s+inet\s+(\d+\.\d+\.\d+\.\d+)/(\d+)", re.MULTILINE
)
_ROUTE_RE = re.compile(
    r"default\s+via\s+(\d+\.\d+\.\d+\.\d+)\s+dev\s+(\S+)"
    r"(?:.*?src\s+(\d+\.\d+\.\d+\.\d+))?"
)
_LINK_MAC_RE = re.compile(r"link/ether\s+([0-9a-fA-F:]{17})")
_NEIGH_RE = re.compile(
    r"^(\d+\.\d+\.\d+\.\d+)\s+.*?lladdr\s+([0-9a-fA-F:]{17})(?:\s+(\w+))?",
    re.MULTILINE,
)


class ScanError(RuntimeError):
    """Raised when the scanner cannot run in the current environment."""


def _run(cmd: list[str], timeout: float = 5.0) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return proc.returncode, (proc.stdout or "").strip(), (proc.stderr or "").strip()
    except FileNotFoundError:
        return 127, "", "not found"
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"


def normalize_mac(value: str | None) -> str | None:
    if not value:
        return None
    raw = re.sub(r"[^0-9A-Fa-f]", "", str(value))
    if len(raw) != 12:
        return None
    return raw.upper()


def parse_neigh(text: str) -> dict[str, dict]:
    """Parse ``ip neigh show`` output into {ip: {mac, state}}."""
    neighbors: dict[str, dict] = {}
    for line in text.splitlines():
        match = _NEIGH_RE.match(line.strip())
        if not match:
            continue
        ip, mac, state = match.group(1), match.group(2), (match.group(3) or "").upper()
        if state in ("FAILED", "INCOMPLETE"):
            continue
        normalized = normalize_mac(mac)
        if normalized:
            neighbors[ip] = {"mac": normalized, "state": state or "UNKNOWN"}
    return neighbors


def parse_arp(text: str) -> dict[str, dict]:
    """Parse ``/proc/net/arp`` output into {ip: {mac, state}}."""
    neighbors: dict[str, dict] = {}
    lines = text.splitlines()
    for line in lines[1:]:
        parts = line.split()
        if len(parts) < 4:
            continue
        ip, flags, mac = parts[0], parts[2], parts[3]
        if flags == "0x0" or mac == "00:00:00:00:00:00":
            continue
        normalized = normalize_mac(mac)
        if normalized:
            neighbors[ip] = {"mac": normalized, "state": "ARP"}
    return neighbors


def read_neighbors() -> dict[str, dict]:
    rc, out, _ = _run([IP_BIN, "neigh", "show"])
    if rc == 0 and out:
        neighbors = parse_neigh(out)
        if neighbors:
            return neighbors
    try:
        with open("/proc/net/arp", encoding="utf-8", errors="replace") as handle:
            return parse_arp(handle.read())
    except OSError:
        return {}


def _termux_wifi_info() -> dict | None:
    """Return Termux:API Wi-Fi details, if the add-on is installed."""
    rc, out, _ = _run(["termux-wifi-connectioninfo"], timeout=4)
    if rc != 0 or not out:
        return None
    try:
        data = json.loads(out)
    except ValueError:
        return None
    if not isinstance(data, dict) or not data.get("ip"):
        return None
    return data


def _mask_to_prefix(mask: str) -> int | None:
    try:
        return ipaddress.IPv4Network(f"0.0.0.0/{mask}").prefixlen
    except ValueError:
        return None


def detect_network() -> dict:
    """Detect the active IPv4 interface, address, subnet and gateway."""
    iface = ip = None
    prefix: int | None = None
    gateway = self_mac = None

    rc, out, _ = _run([IP_BIN, "-4", "-o", "addr", "show", "scope", "global"])
    addresses: list[tuple[str, str, int]] = []
    if rc == 0:
        for match in _IP_ADDR_RE.finditer(out):
            addresses.append((match.group(1), match.group(2), int(match.group(3))))

    rc_route, route_out, _ = _run([IP_BIN, "-4", "route", "show", "default"])
    if rc_route == 0:
        match = _ROUTE_RE.search(route_out or "")
        if match:
            gateway, dev = match.group(1), match.group(2)
            for name, addr, plen in addresses:
                if name == dev:
                    iface, ip, prefix = name, addr, plen
                    break

    if ip is None and addresses:
        iface, ip, prefix = addresses[0]

    if ip is None:
        wifi = _termux_wifi_info()
        if wifi:
            ip = wifi.get("ip")
            gateway = wifi.get("gateway") or gateway
            self_mac = wifi.get("mac_address") or self_mac
            iface = "wlan0"
            prefix = _mask_to_prefix(str(wifi.get("netmask") or "")) or 24

    if not ip:
        raise ScanError(
            "تعذّر تحديد عنوان الشبكة. تأكد من اتصال Wi‑Fi وتثبيت iproute2 "
            "(pkg install iproute2)."
        )

    if prefix is None:
        prefix = 24

    if self_mac is None and iface:
        rc_link, link_out, _ = _run([IP_BIN, "link", "show", "dev", iface])
        if rc_link == 0:
            match = _LINK_MAC_RE.search(link_out or "")
            if match:
                self_mac = normalize_mac(match.group(1))

    network = ipaddress.ip_interface(f"{ip}/{prefix}").network
    return {
        "iface": iface or "—",
        "ip": ip,
        "prefix": prefix,
        "subnet": str(network),
        "gateway": gateway,
        "self_mac": self_mac,
        "hostname": socket.gethostname(),
    }


def network_hosts(network: ipaddress.IPv4Network) -> list[str]:
    hosts = [str(host) for host in network.hosts()]
    if not hosts:
        hosts = [str(network.network_address)]
    if len(hosts) > MAX_HOSTS:
        raise ScanError(
            f"الشبكة كبيرة ({len(hosts)} عنوانًا). حدّد نطاقًا أصغر، مثل /24."
        )
    return hosts


def ping_host(ip: str, timeout: float = DEFAULT_TIMEOUT) -> bool:
    wait = max(1, int(round(timeout)))
    rc, _, _ = _run([PING_BIN, "-c", "1", "-W", str(wait), ip], timeout=wait + 2)
    if rc == 2:  # Some ping builds do not support -W.
        rc, _, _ = _run([PING_BIN, "-c", "1", ip], timeout=wait + 2)
    return rc == 0


def _ping_available() -> bool:
    rc, _, _ = _run([PING_BIN, "-c", "1", "-W", "1", "127.0.0.1"], timeout=3)
    return rc in (0, 1, 2)


def scan(
    cidr: str | None = None,
    timeout: float = DEFAULT_TIMEOUT,
    workers: int = DEFAULT_WORKERS,
    progress: Callable[[int, int], None] | None = None,
    include_self: bool = True,
    oui=None,
) -> dict:
    """Scan a subnet and return devices with MAC addresses and vendors."""
    started_at = time.time()
    network_info = detect_network()
    warnings: list[str] = []

    if cidr:
        try:
            network = ipaddress.ip_network(cidr.strip(), strict=False)
        except ValueError as exc:
            raise ScanError("صيغة الشبكة غير صحيحة. مثال: 192.168.1.0/24") from exc
        if network.version != 4:
            raise ScanError("تدعم الأداة عناوين IPv4 فقط.")
        network_info = dict(network_info)
        network_info["subnet"] = str(network)
    else:
        network = ipaddress.ip_network(network_info["subnet"], strict=False)

    hosts = network_hosts(network)
    total = len(hosts)
    alive: set[str] = set()

    if not _ping_available():
        warnings.append(
            "أمر ping غير متوفر؛ تم تخطي فحص الاستجابة والاعتماد على جدول ARP فقط."
        )
        if progress:
            progress(total, total)
    else:
        if progress:
            progress(0, total)
        with ThreadPoolExecutor(max_workers=min(workers, total)) as pool:
            futures = {pool.submit(ping_host, host, timeout): host for host in hosts}
            done = 0
            for future in as_completed(futures):
                host = futures[future]
                try:
                    if future.result():
                        alive.add(host)
                except Exception:
                    pass
                done += 1
                if progress:
                    progress(done, total)

    neighbors = read_neighbors()
    if not neighbors:
        warnings.append(
            "تعذّر قراءة جدول ARP على هذا الجهاز (شائع في أندرويد). "
            "ستظهر الأجهزة التي استجابت لـ ping دون عناوين MAC."
        )

    results: dict[str, dict] = {}
    for ip in alive:
        results[ip] = {
            "ip": ip,
            "mac": None,
            "vendor": None,
            "state": "PING",
            "alive": True,
        }

    for ip, info in neighbors.items():
        try:
            address = ipaddress.ip_address(ip)
        except ValueError:
            continue
        if address not in network:
            continue
        entry = results.setdefault(
            ip,
            {
                "ip": ip,
                "mac": None,
                "vendor": None,
                "state": info["state"],
                "alive": ip in alive,
            },
        )
        entry["mac"] = info["mac"]
        entry["state"] = info["state"]

    if include_self and network_info.get("ip"):
        try:
            self_address = ipaddress.ip_address(network_info["ip"])
        except ValueError:
            self_address = None
        if self_address and self_address in network:
            ip = network_info["ip"]
            entry = results.setdefault(
                ip,
                {
                    "ip": ip,
                    "mac": None,
                    "vendor": None,
                    "state": "SELF",
                    "alive": True,
                },
            )
            entry["mac"] = network_info.get("self_mac") or entry["mac"]
            entry["state"] = "SELF"
            entry["alive"] = True

    devices = []
    for entry in results.values():
        if oui is not None and entry.get("mac"):
            entry["vendor"] = oui.lookup(entry["mac"])
        devices.append(entry)

    devices.sort(key=lambda item: ipaddress.ip_address(item["ip"]))

    return {
        "network": network_info,
        "subnet": str(network),
        "started_at": started_at,
        "finished_at": time.time(),
        "duration": round(time.time() - started_at, 2),
        "hosts_total": total,
        "results": devices,
        "warnings": warnings,
    }

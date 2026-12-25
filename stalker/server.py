"""Tiny local web server and JSON API for Mac Stalker."""

from __future__ import annotations

import csv
import io
import json
import mimetypes
import os
import shutil
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from . import scanner
from .oui import OuiDB, format_mac

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB_DIR = os.path.join(BASE_DIR, "web")
VERSION = "1.0.0"


class AppState:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.running = False
        self.progress = {"done": 0, "total": 0}
        self.result: dict | None = None
        self.error: str | None = None
        self.started: float | None = None
        self.finished: float | None = None


def _json_bytes(payload: dict) -> bytes:
    return json.dumps(payload, ensure_ascii=False).encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    server_version = "MacStalker/" + VERSION
    state: AppState
    oui: OuiDB

    # ---------- helpers ----------
    def _send(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _send_json(self, payload: dict, status: int = 200) -> None:
        self._send(status, _json_bytes(payload), "application/json; charset=utf-8")

    def _send_error_json(self, message: str, status: int = 400) -> None:
        self._send_json({"error": message}, status)

    def log_message(self, fmt: str, *args) -> None:  # quieter console
        if os.environ.get("MAC_STALKER_DEBUG"):
            super().log_message(fmt, *args)

    def _read_json(self) -> dict:
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        if length <= 0:
            return {}
        if length > 65536:
            raise ValueError("request body too large")
        raw = self.rfile.read(length)
        try:
            data = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError) as exc:
            raise ValueError("invalid JSON body") from exc
        if not isinstance(data, dict):
            raise ValueError("JSON body must be an object")
        return data

    # ---------- GET ----------
    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            self._serve_static("index.html")
        elif path == "/api/status":
            self._api_status()
        elif path == "/api/scan":
            self._api_scan_state()
        elif path == "/api/export.csv":
            self._api_export()
        elif path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
        elif path.startswith("/web/"):
            self._serve_static(path[len("/web/"):])
        else:
            self._send_error_json("not found", 404)

    def _serve_static(self, name: str) -> None:
        safe = os.path.normpath(name).lstrip(os.sep)
        if safe.startswith("..") or os.path.isabs(safe):
            self._send_error_json("forbidden", 403)
            return
        full = os.path.join(WEB_DIR, safe)
        if not os.path.isfile(full):
            self._send_error_json("not found", 404)
            return
        ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype in ("application/javascript", "application/json"):
            ctype += "; charset=utf-8"
        try:
            with open(full, "rb") as handle:
                body = handle.read()
        except OSError:
            self._send_error_json("not found", 404)
            return
        self._send(200, body, ctype)

    def _api_status(self) -> None:
        network = None
        network_error = None
        try:
            network = scanner.detect_network()
        except Exception as exc:  # noqa: BLE001 - surfaced to the UI
            network_error = str(exc)
        with self.state.lock:
            payload = {
                "version": VERSION,
                "platform": sys.platform,
                "network": network,
                "network_error": network_error,
                "oui_count": len(self.oui),
                "running": self.state.running,
                "progress": dict(self.state.progress),
            }
        self._send_json(payload)

    def _api_scan_state(self) -> None:
        with self.state.lock:
            payload = {
                "running": self.state.running,
                "progress": dict(self.state.progress),
                "result": self.state.result,
                "error": self.state.error,
                "started": self.state.started,
                "finished": self.state.finished,
            }
        self._send_json(payload)

    def _api_export(self) -> None:
        with self.state.lock:
            result = self.state.result
        if not result:
            self._send_error_json("لا توجد نتائج للتصدير بعد.", 404)
            return
        buffer = io.StringIO()
        writer = csv.writer(buffer)
        writer.writerow(["ip", "mac", "vendor", "state", "alive"])
        for device in result.get("results", []):
            writer.writerow(
                [
                    device.get("ip", ""),
                    format_mac(device.get("mac")),
                    device.get("vendor") or "",
                    device.get("state", ""),
                    "1" if device.get("alive") else "0",
                ]
            )
        body = ("\ufeff" + buffer.getvalue()).encode("utf-8")
        stamp = time.strftime("%Y%m%d-%H%M%S")
        self.send_response(200)
        self.send_header("Content-Type", "text/csv; charset=utf-8")
        self.send_header("Content-Disposition", f'attachment; filename="mac-stalker-{stamp}.csv"')
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    # ---------- POST ----------
    def do_POST(self) -> None:
        path = urlparse(self.path).path
        if path != "/api/scan":
            self._send_error_json("not found", 404)
            return
        try:
            body = self._read_json()
        except ValueError as exc:
            self._send_error_json(str(exc), 400)
            return

        cidr = body.get("cidr") or None
        timeout = body.get("timeout", scanner.DEFAULT_TIMEOUT)
        try:
            timeout = float(timeout)
        except (TypeError, ValueError):
            self._send_error_json("قيمة timeout غير صحيحة.", 400)
            return
        timeout = min(5.0, max(0.3, timeout))

        with self.state.lock:
            if self.state.running:
                self._send_error_json("هناك فحص قيد التنفيذ بالفعل.", 409)
                return
            self.state.running = True
            self.state.progress = {"done": 0, "total": 0}
            self.state.result = None
            self.state.error = None
            self.state.started = time.time()
            self.state.finished = None

        thread = threading.Thread(
            target=self._run_scan, args=(cidr, timeout), daemon=True
        )
        thread.start()
        self._send_json({"accepted": True}, 202)

    def _run_scan(self, cidr: str | None, timeout: float) -> None:
        def on_progress(done: int, total: int) -> None:
            with self.state.lock:
                self.state.progress = {"done": done, "total": total}

        try:
            result = scanner.scan(
                cidr=cidr,
                timeout=timeout,
                progress=on_progress,
                oui=self.oui,
            )
            with self.state.lock:
                self.state.result = result
                self.state.error = None
        except Exception as exc:  # noqa: BLE001 - surfaced to the UI
            with self.state.lock:
                self.state.result = None
                self.state.error = str(exc)
        finally:
            with self.state.lock:
                self.state.running = False
                self.state.finished = time.time()


def _open_browser(url: str) -> bool:
    if shutil.which("termux-open-url"):
        try:
            subprocess.Popen(
                ["termux-open-url", url],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return True
        except OSError:
            pass
    if sys.platform == "darwin":
        try:
            subprocess.Popen(["open", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except OSError:
            pass
    if os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"):
        try:
            return webbrowser.open(url)
        except Exception:  # noqa: BLE001
            return False
    return False


def serve(host: str = "127.0.0.1", port: int = 8765, open_browser: bool = True) -> None:
    oui = OuiDB()
    state = AppState()
    handler = type("BoundHandler", (Handler,), {"state": state, "oui": oui})

    try:
        httpd = ThreadingHTTPServer((host, port), handler)
    except OSError as exc:
        print(f"تعذّر تشغيل الخادم على {host}:{port} — {exc}", file=sys.stderr)
        print("جرّب منفذًا آخر: python mac_stalker.py --port 8899", file=sys.stderr)
        raise SystemExit(1)

    display_host = "127.0.0.1" if host in ("0.0.0.0", "") else host
    url = f"http://{display_host}:{port}/"

    print()
    print("  Mac Stalker — فاحص الشبكة المحلية وعناوين MAC")
    print(f"  قاعدة OUI: {len(oui)} شركة مصنّعة")
    print(f"  الواجهة:   {url}")
    if host in ("0.0.0.0", ""):
        print("  تنبيه: الواجهة متاحة لكل من يستطيع الوصول إلى هذا الجهاز.")
    print("  اضغط Ctrl+C للإيقاف.")
    print()

    if open_browser:
        _open_browser(url)

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nإيقاف Mac Stalker…")
    finally:
        httpd.server_close()

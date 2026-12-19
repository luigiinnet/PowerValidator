import ipaddress
import json
import os
import re
import subprocess
import sqlite3
import threading
import time
import uuid
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import storage
import excel_sites
from storage import LOG_FIELDS, server_indexes

ROOT = Path(__file__).resolve().parent
SITE_FIELDS = ("id", "name", "server1", "ip1", "server2", "ip2")
STATIC = {
    "/": ("index.html", "text/html"),
    "/style.css": ("style.css", "text/css"),
    "/app.js": ("app.js", "text/javascript"),
}
monitor_lock = threading.Lock()
monitors = {}
MONITOR_INTERVAL = 60


def history_filters(query):
    filters = {}
    for name, values in parse_qs(query, keep_blank_values=True).items():
        if len(values) != 1:
            raise ValueError
        value = values[0]
        if name == "site_id" and re.fullmatch(r"[a-f0-9]{32}", value):
            filters[name] = value
        elif name == "status" and value in storage.STATUSES:
            filters[name] = value
        elif name in ("from", "to"):
            filters[name] = datetime.fromisoformat(value.replace("Z", "+00:00")).isoformat()
        elif name == "limit" and 1 <= int(value) <= 10000:
            filters[name] = int(value)
        else:
            raise ValueError
    return filters


def validate_ip(value):
    if not isinstance(value, str):
        raise ValueError
    return str(ipaddress.IPv4Address(value.strip()))


def validate_name(value):
    if not isinstance(value, str) or not value.strip() or len(value.strip()) > 120:
        raise ValueError
    if any(ord(char) < 32 for char in value):
        raise ValueError
    return value.strip()


def update_site(site, indexes, data):
    removals = data.get("remove_servers", [])
    if not isinstance(removals, list):
        raise ValueError
    removed = set()
    for server in removals:
        if not isinstance(server, dict):
            raise ValueError
        index = server.get("index")
        if (type(index) is not int or index not in indexes
                or site[f"server{index}"] != server.get("server")
                or site[f"ip{index}"] != server.get("ip")):
            raise ValueError
        removed.add(index)
    remaining = [index for index in indexes if index not in removed]
    if not remaining:
        raise ValueError
    fields = ("name", *(
        field for index in remaining for field in (f"server{index}", f"ip{index}")
    ))
    updates = {
        field: validate_ip(data[field]) if field.startswith("ip") else validate_name(data[field])
        for field in fields if field in data
    }
    if not updates and not removed:
        raise ValueError
    site.update(updates)
    if removed:
        servers = [(site[f"server{index}"], site[f"ip{index}"]) for index in remaining]
        for index in indexes:
            del site[f"server{index}"], site[f"ip{index}"]
        for index, (server, ip) in enumerate(servers, start=1):
            site[f"server{index}"] = server
            site[f"ip{index}"] = ip


def ping(ip):
    timestamp = datetime.now().astimezone().isoformat(timespec="milliseconds")
    started = time.monotonic()
    try:
        result = subprocess.run(
            [str(Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "PING.EXE"),
             "-4", "-n", "1", "-w", "1500", ip],
            capture_output=True,
            timeout=5,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        # Windows ping can exit successfully for an ICMP destination-unreachable message.
        output = result.stdout.lower()
        if result.returncode == 0 and re.search(rb"\bttl\s*=\s*\d+", output):
            status = "reply"
        elif result.returncode in (0, 1) and any(
            word in output for word in (b"timed out", b"unreachable", b"agotado", b"inaccesible")
        ):
            status = "no_reply"
        else:
            status = "execution_error"
    except (OSError, subprocess.TimeoutExpired):
        status = "execution_error"
    return timestamp, status, round((time.monotonic() - started) * 1000)


def check_site(site):
    check_id = uuid.uuid4().hex
    attempts = []
    for index in server_indexes(site):
        ip = site[f"ip{index}"]
        timestamp, status, duration = ping(ip)
        attempts.append(dict(zip(LOG_FIELDS, (
            timestamp, check_id, site["name"], site[f"server{index}"], ip, status, duration
        ))))
    with storage.connect(write=True) as db:
        storage.save_attempts(db, site["id"], attempts)
    return attempts


def run_monitor(site_id, monitor, previous_worker):
    if previous_worker is not None:
        previous_worker.join()
    previous = {}
    stopped = monitor["stopped"]
    while not stopped.is_set():
        started = time.monotonic()
        try:
            with storage.connect() as db:
                site = next(iter(storage.read_sites(db, site_id)))
            attempts = check_site(site)
            for index, attempt in enumerate(attempts):
                key = (index, attempt["server"], attempt["ip"])
                failures, last_reply = previous.get(key, (0, None))
                status = attempt["status"]
                failures = failures + 1 if status == "no_reply" else 0
                if status == "reply":
                    last_reply = attempt["timestamp"]
                attempt["last_reply"] = last_reply
                attempt["display_status"] = (
                    "pending" if status == "no_reply" and failures < 3 else status
                )
                previous[key] = (failures, last_reply)
            with monitor_lock:
                monitor.update(attempts=attempts, error=False)
        except (OSError, sqlite3.Error, StopIteration):
            with monitor_lock:
                monitor["error"] = True
        stopped.wait(max(0, MONITOR_INTERVAL - (time.monotonic() - started)))


def monitor_state(monitor):
    if monitor is None:
        return {"enabled": False, "attempts": [], "error": False}
    return {
        "enabled": not monitor["stopped"].is_set(),
        "attempts": monitor["attempts"],
        "error": monitor["error"],
    }


class Handler(BaseHTTPRequestHandler):
    def send_data(self, status, data, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def send_json(self, status, value):
        self.send_data(status, json.dumps(value).encode("utf-8"), "application/json")

    def read_json(self):
        if self.headers.get_content_type() != "application/json":
            raise ValueError
        length = int(self.headers.get("Content-Length", "0"))
        if not 0 < length <= 8192:
            raise ValueError
        value = json.loads(self.rfile.read(length))
        if not isinstance(value, dict):
            raise ValueError
        return value

    def do_GET(self):
        if self.path in STATIC:
            name, content_type = STATIC[self.path]
            self.send_data(200, (ROOT / "static" / name).read_bytes(), content_type)
        elif self.path in ("/api/template.xlsx", "/api/sites.xlsx"):
            with storage.connect() as db:
                sites = storage.read_sites(db) if self.path == "/api/sites.xlsx" else []
            self.send_data(200, excel_sites.export(sites), excel_sites.MIME)
        elif self.path == "/api/monitors":
            with monitor_lock:
                states = {site_id: monitor_state(monitor) for site_id, monitor in monitors.items()}
            self.send_json(200, states)
        elif urlsplit(self.path).path in ("/api/sites", "/api/history", "/api/history/summary"):
            request = urlsplit(self.path)
            try:
                with storage.connect() as db:
                    if request.path == "/api/history":
                        rows = storage.read_history(db, history_filters(request.query))
                    elif request.path == "/api/history/summary":
                        rows = storage.read_summary(db)
                    else:
                        rows = storage.read_sites(db)
                self.send_json(200, rows)
            except ValueError:
                self.send_json(400, {"error": "invalid"})
            except (OSError, sqlite3.Error):
                self.send_json(500, {"error": "storage"})
        else:
            self.send_json(404, {"error": "missing"})

    def do_POST(self):
        self.mutate()

    def do_PATCH(self):
        self.mutate()

    def mutate(self):
        if self.headers.get("Host") not in ("127.0.0.1:5000", "localhost:5000") or (
            self.headers.get("Origin") not in (None, "http://127.0.0.1:5000", "http://localhost:5000")
        ):
            self.send_json(403, {"error": "forbidden"})
            return
        try:
            self.handle_mutation()
        except (ValueError, KeyError):
            self.send_json(400, {"error": "invalid"})
        except (OSError, sqlite3.Error):
            self.send_json(500, {"error": "storage"})

    def handle_mutation(self):
        if self.command == "POST" and self.path == "/api/import":
            length = int(self.headers.get("Content-Length", "0"))
            if self.headers.get_content_type() != excel_sites.MIME or not 0 < length <= 2097152:
                raise ValueError
            rows = excel_sites.read_rows(self.rfile.read(length))
            try:
                with storage.connect(write=True) as db:
                    added = excel_sites.merge(db, rows, validate_name, validate_ip)
            except ValueError as exc:
                self.send_json(400, {"error": "invalid", "row": exc.args[0]})
                return
            self.send_json(200, {"added": added})
            return
        match = re.fullmatch(r"/api/sites/([a-f0-9]{32})(/check|/servers|/monitor)?", self.path)
        if self.command == "POST" and self.path == "/api/sites":
            data = self.read_json()
            site = {"id": uuid.uuid4().hex, **{
                field: validate_ip(data[field]) if field.startswith("ip") else validate_name(data[field])
                for field in SITE_FIELDS[1:]
            }}
            with storage.connect(write=True) as db:
                storage.save_site(db, site)
            self.send_json(201, site)
        elif match:
            site_id, suffix = match.groups()
            if self.command == "POST" and suffix == "/monitor":
                enabled = self.read_json().get("enabled")
                if not isinstance(enabled, bool):
                    raise ValueError
                with storage.connect() as db:
                    exists = bool(storage.read_sites(db, site_id))
                if not exists:
                    self.send_json(404, {"error": "missing"})
                    return
                with monitor_lock:
                    monitor = monitors.get(site_id)
                    if enabled and not monitor_state(monitor)["enabled"]:
                        previous_worker = monitor["worker"] if monitor else None
                        monitor = {"stopped": threading.Event(), "attempts": [], "error": False}
                        worker = threading.Thread(
                            target=run_monitor, args=(site_id, monitor, previous_worker), daemon=True
                        )
                        monitor["worker"] = worker
                        monitors[site_id] = monitor
                        worker.start()
                    elif not enabled and monitor is not None:
                        monitor["stopped"].set()
                    state = monitor_state(monitor)
                self.send_json(200, state)
            elif self.command == "POST" and suffix == "/check":
                self.read_json()
                with storage.connect() as db:
                    site = next(iter(storage.read_sites(db, site_id)), None)
                if site is None:
                    self.send_json(404, {"error": "missing"})
                else:
                    self.send_json(200, check_site(site))
            elif (self.command == "POST" and suffix == "/servers") or (
                self.command == "PATCH" and suffix is None
            ):
                data = self.read_json()
                with storage.connect(write=True) as db:
                    site = next(iter(storage.read_sites(db, site_id)), None)
                    if site is not None:
                        indexes = list(server_indexes(site))
                        if suffix == "/servers":
                            index = len(indexes) + 1
                            site.update({
                                f"server{index}": validate_name(data["server"]),
                                f"ip{index}": validate_ip(data["ip"]),
                            })
                        else:
                            update_site(site, indexes, data)
                        storage.save_site(db, site)
                if site is None:
                    self.send_json(404, {"error": "missing"})
                else:
                    self.send_json(201 if suffix == "/servers" else 200, site)
            else:
                self.send_json(404, {"error": "missing"})
        else:
            self.send_json(404, {"error": "missing"})


if __name__ == "__main__":
    storage.initialize()
    with ThreadingHTTPServer(("127.0.0.1", 5000), Handler) as server:
        print("PowerValidator · http://127.0.0.1:5000", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

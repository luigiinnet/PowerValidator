import csv
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import ipaddress
import json
import logging
import os
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile
from threading import Lock
from time import monotonic
from uuid import uuid4

ROOT = Path(__file__).resolve().parent
SITE_FIELDS = ("id", "site", "name1", "ip1", "name2", "ip2")
LOG_FIELDS = ("local_time", "check_id", "site", "server", "ip", "status", "duration_ms")


def ipv4(value):
    if not isinstance(value, str):
        raise ValueError
    address = ipaddress.IPv4Address(value.strip())
    if address.is_unspecified or address.is_multicast or int(address) == 0xFFFFFFFF:
        raise ValueError
    return str(address)


def ping(address):
    if os.name != "nt":
        return "execution_error"
    try:
        result = subprocess.run(
            ["ping.exe", "-4", "-n", "1", "-w", "1500", ipv4(address)],
            capture_output=True, timeout=5, creationflags=subprocess.CREATE_NO_WINDOW,
        )
    except subprocess.TimeoutExpired:
        return "no_reply"
    except OSError:
        return "execution_error"

    # Windows may return zero for an ICMP destination-unreachable message.
    if re.search(rb"\bTTL\s*=\s*\d+", result.stdout, re.IGNORECASE):
        return "reply"
    # Windows prints a packet-loss percentage in the summary of a completed ping.
    if re.search(rb"\d+\s*%", result.stdout) and not re.search(
        rb"general failure|error general", result.stdout, re.IGNORECASE
    ):
        return "no_reply"
    return "execution_error"


def create_app(data_dir=ROOT, probe=ping):
    sites_path = Path(data_dir) / "sites.csv"
    log_path = Path(data_dir) / "ping_log.csv"
    lock = Lock()

    def read_sites():
        if not sites_path.exists():
            return []
        with sites_path.open(encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if tuple(reader.fieldnames or ()) != SITE_FIELDS:
                raise ValueError("Invalid sites.csv header")
            rows = list(reader)
        ids = set()
        for row in rows:
            if set(row) != set(SITE_FIELDS) or any(not row[key] for key in SITE_FIELDS):
                raise ValueError("Invalid site row")
            if row["id"] in ids or ipv4(row["ip1"]) == ipv4(row["ip2"]):
                raise ValueError("Invalid site configuration")
            ids.add(row["id"])
        return rows

    def write_sites(rows):
        with NamedTemporaryFile(
            mode="w", dir=sites_path.parent, encoding="utf-8-sig", newline="", delete=False
        ) as file:
            temporary_path = Path(file.name)
            try:
                writer = csv.DictWriter(file, SITE_FIELDS)
                writer.writeheader()
                writer.writerows(rows)
                file.close()
                temporary_path.replace(sites_path)
            finally:
                file.close()
                temporary_path.unlink(missing_ok=True)

    def append_log(row):
        with lock, log_path.open("a", encoding="utf-8-sig", newline="") as file:
            writer = csv.DictWriter(file, LOG_FIELDS)
            if file.tell() == 0:
                writer.writeheader()
            writer.writerow(row)

    def save_site(payload, site_id=None):
        if not isinstance(payload, dict):
            return {"error": "invalid_request"}, 400

        values = {}
        if site_id is None:
            for key in ("site", "name1", "name2"):
                name = payload.get(key)
                if (
                    not isinstance(name, str) or not 1 <= len(name.strip()) <= 80
                    or name.strip()[0] in "=+-@" or any(ord(c) < 32 for c in name)
                ):
                    return {"error": "invalid_name", "field": key}, 400
                values[key] = name.strip()

        for key in ("ip1", "ip2"):
            try:
                values[key] = ipv4(payload.get(key))
            except ValueError:
                return {"error": "invalid_ip", "field": key}, 400
        if values["ip1"] == values["ip2"]:
            return {"error": "duplicate_ip", "field": "ip2"}, 400

        with lock:
            rows = read_sites()
            if site_id is None:
                row = {"id": uuid4().hex, **values}
                rows.append(row)
            else:
                row = next((item for item in rows if item["id"] == site_id), None)
                if row is None:
                    return {"error": "not_found"}, 404
                row.update(values)
            write_sites(rows)
        return row, 201 if site_id is None else 200

    def check(site_id):
        with lock:
            site = next((item for item in read_sites() if item["id"] == site_id), None)
        if site is None:
            return {"error": "not_found"}, 404

        check_id = uuid4().hex
        results = []
        logged = True
        for number in (1, 2):
            address = ipv4(site[f"ip{number}"])
            started_at = datetime.now().astimezone().isoformat(timespec="milliseconds")
            started = monotonic()
            status = probe(address)
            row = dict(
                local_time=started_at, check_id=check_id, site=site["site"],
                server=site[f"name{number}"], ip=address, status=status,
                duration_ms=round((monotonic() - started) * 1000),
            )
            results.append(row)
            try:
                append_log(row)
            except (OSError, csv.Error) as error:
                logging.error("Could not append ping log: %s", error)
                logged = False
        return {"results": results, "logged": logged}, 200

    class Handler(BaseHTTPRequestHandler):
        assets = {
            "/": ("index.html", "text/html"),
            "/static/style.css": ("style.css", "text/css"),
            "/static/app.js": ("app.js", "text/javascript"),
        }

        def send_body(self, content, content_type, status):
            self.send_response(status)
            self.send_header("Content-Type", content_type + "; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(content)

        def send_json(self, data, status):
            self.send_body(json.dumps(data).encode("utf-8"), "application/json", status)

        def trusted_host(self):
            port = self.server.server_port
            if self.headers.get("Host") in {f"127.0.0.1:{port}", f"localhost:{port}"}:
                return True
            self.send_json({"error": "invalid_request"}, 400)
            return False

        def do_GET(self):
            if not self.trusted_host():
                return
            if self.path in self.assets:
                name, content_type = self.assets[self.path]
                self.send_body((ROOT / "static" / name).read_bytes(), content_type, 200)
            elif self.path == "/api/sites":
                try:
                    with lock:
                        rows = read_sites()
                except (OSError, ValueError, csv.Error) as error:
                    logging.error("Could not read sites: %s", error)
                    self.send_json({"error": "storage_error"}, 500)
                    return
                self.send_json(rows, 200)
            else:
                self.send_json({"error": "not_found"}, 404)

        def do_POST(self):
            self.modify()

        def do_PUT(self):
            self.modify()

        def modify(self):
            if not self.trusted_host():
                return
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if self.headers.get_content_type() != "application/json" or not 0 < size <= 8192:
                    raise ValueError
                payload = json.loads(self.rfile.read(size))
            except ValueError:
                self.send_json({"error": "invalid_request"}, 400)
                return

            match = re.fullmatch(r"/api/sites/([a-zA-Z0-9_-]+)(/check)?", self.path)
            try:
                if self.command == "POST" and self.path == "/api/sites":
                    response = save_site(payload)
                elif match and self.command == "PUT" and not match[2]:
                    response = save_site(payload, match[1])
                elif match and self.command == "POST" and match[2]:
                    response = check(match[1])
                else:
                    response = {"error": "not_found"}, 404
            except (OSError, ValueError, csv.Error) as error:
                logging.error("CSV operation failed: %s", error)
                response = {"error": "storage_error"}, 500
            self.send_json(*response)

    return Handler


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 5000), create_app()) as server:
        print("Power validation: http://127.0.0.1:5000", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

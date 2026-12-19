import csv
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DATABASE = Path(__file__).resolve().with_name("power_validation.sqlite3")
LOG_FIELDS = ("timestamp", "check_id", "site", "server", "ip", "status", "duration_ms")
STATUSES = ("reply", "no_reply", "execution_error")


@contextmanager
def connect(*, write=False):
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    try:
        db.execute("PRAGMA foreign_keys = ON")
        with db:
            db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            yield db
    finally:
        db.close()


def csv_rows(path):
    try:
        with path.open(encoding="utf-8-sig", newline="") as file:
            yield from csv.DictReader(file)
    except FileNotFoundError:
        return


def server_indexes(site):
    index = 1
    while site.get(f"ip{index}"):
        yield index
        index += 1


def initialize():
    with connect(write=True) as db:
        if db.execute("PRAGMA user_version").fetchone()[0]:
            return
        db.execute("CREATE TABLE sites (id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL)")
        db.execute("""
            CREATE TABLE servers (
                site_id TEXT NOT NULL REFERENCES sites(id),
                position INTEGER NOT NULL,
                name TEXT NOT NULL,
                ip TEXT NOT NULL,
                PRIMARY KEY (site_id, position)
            )
        """)
        db.execute("""
            CREATE TABLE ping_attempts (
                id INTEGER PRIMARY KEY,
                site_id TEXT REFERENCES sites(id),
                timestamp TEXT NOT NULL,
                check_id TEXT NOT NULL,
                site TEXT NOT NULL,
                server TEXT NOT NULL,
                ip TEXT NOT NULL,
                status TEXT NOT NULL,
                duration_ms INTEGER NOT NULL
            )
        """)
        db.execute("CREATE INDEX ping_attempts_site ON ping_attempts(site_id)")
        site_ids = {}
        for site in csv_rows(DATABASE.with_name("sites.csv")):
            save_site(db, site)
            site_ids.setdefault(site["name"], []).append(site["id"])
        for attempt in csv_rows(DATABASE.with_name("ping_log.csv")):
            matches = site_ids.get(attempt["site"], [])
            attempt["duration_ms"] = int(attempt["duration_ms"])
            save_attempts(db, matches[0] if len(matches) == 1 else None, [attempt])
        db.execute("PRAGMA user_version = 1")


def save_site(db, site):
    db.execute("""
        INSERT INTO sites (id, name) VALUES (?, ?)
        ON CONFLICT(id) DO UPDATE SET name = excluded.name
    """, (site["id"], site["name"]))
    db.execute("DELETE FROM servers WHERE site_id = ?", (site["id"],))
    db.executemany("""
        INSERT INTO servers (site_id, position, name, ip) VALUES (?, ?, ?, ?)
    """, ((site["id"], index, site[f"server{index}"], site[f"ip{index}"])
          for index in server_indexes(site)))


def read_sites(db, site_id=None):
    query = """
        SELECT sites.id, sites.name, servers.position, servers.name AS server, servers.ip
        FROM sites LEFT JOIN servers ON sites.id = servers.site_id
    """
    params = ()
    if site_id is not None:
        query += " WHERE sites.id = ?"
        params = (site_id,)
    sites = {}
    for row in db.execute(query + " ORDER BY sites.rowid, servers.position", params):
        site = sites.setdefault(row["id"], {"id": row["id"], "name": row["name"]})
        if row["position"] is not None:
            site[f"server{row['position']}"] = row["server"]
            site[f"ip{row['position']}"] = row["ip"]
    return list(sites.values())


def save_attempts(db, site_id, attempts):
    db.executemany("""
        INSERT INTO ping_attempts (site_id, timestamp, check_id, site, server, ip, status, duration_ms)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, ((site_id, *(row[field] for field in LOG_FIELDS)) for row in attempts))


def read_history(db, filters):
    clauses = {
        "site_id": "site_id = ?",
        "status": "status = ?",
        "from": "julianday(timestamp) >= julianday(?)",
        "to": "julianday(timestamp) < julianday(?)",
    }
    conditions = [clause for name, clause in clauses.items() if name in filters]
    params = [filters[name] for name in clauses if name in filters]
    query = "SELECT timestamp, check_id, site, server, ip, status, duration_ms FROM ping_attempts"
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    query += " ORDER BY id DESC"
    if "limit" in filters:
        query += " LIMIT ?"
        params.append(filters["limit"])
    return [dict(row) for row in db.execute(query, params)]


def read_summary(db):
    return [dict(row) for row in db.execute("""
        SELECT sites.id AS site_id, sites.name AS site,
               COUNT(ping_attempts.id) AS attempts,
               COUNT(CASE WHEN status = 'reply' THEN 1 END) AS replies,
               ROUND(100.0 * COUNT(CASE WHEN status = 'reply' THEN 1 END)
                     / NULLIF(COUNT(ping_attempts.id), 0), 2) AS reply_percentage
        FROM sites LEFT JOIN ping_attempts ON sites.id = ping_attempts.site_id
        GROUP BY sites.id, sites.name
        ORDER BY sites.rowid
    """)]

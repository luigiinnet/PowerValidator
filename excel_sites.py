from io import BytesIO
from zipfile import ZipFile
import uuid

import defusedxml
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

import storage

MIME = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
HEADERS = ("Sitio", "Servidor", "IPv4")


def export(sites):
    book = Workbook()
    sheet = book.active
    sheet.title = "Sitios"
    sheet.freeze_panes = "A2"
    sheet.append(HEADERS)
    for cell, width in zip(sheet[1], (36, 36, 22)):
        column = sheet.column_dimensions[cell.column_letter]
        column.width = width
        column.number_format = "@"
        cell.font = Font(color="FFFFFF", bold=True)
        cell.fill = PatternFill("solid", fgColor="164E63")
    row_number = 1
    for site in sites:
        for i in storage.server_indexes(site):
            sheet.append([site["name"], site[f"server{i}"], site[f"ip{i}"]])
            row_number += 1
            for cell in sheet[row_number]:
                cell.data_type = "s"
    output = BytesIO()
    book.save(output)
    return output.getvalue()


def read_rows(data):
    try:
        stream = BytesIO(data)
        with ZipFile(stream) as archive:
            if sum(item.file_size for item in archive.infolist()) > 16000000:
                raise ValueError
        book = load_workbook(stream, read_only=True, keep_links=False)
        try:
            sheet = book.worksheets[0]
            sheet.reset_dimensions()
            rows = sheet.iter_rows(max_row=10002)
            if tuple(c.value for c in next(rows)) != HEADERS:
                raise ValueError
            result = []
            for n, row in enumerate(rows, 2):
                if n > 10001:
                    raise ValueError
                if all(c.value is None for c in row):
                    continue
                if len(row) != 3 or any(c.data_type in ("f", "e") for c in row):
                    raise ValueError(n)
                result.append((n, *(c.value for c in row)))
            if not result:
                raise ValueError
            return result
        finally:
            book.close()
    except Exception as exc:
        # Workbook parsers raise several exception types for malformed files.
        raise ValueError from exc


def merge(db, rows, validate_name, validate_ip):
    sites = {}
    servers = {}
    ambiguous = set()
    for site in storage.read_sites(db):
        key = site["name"].casefold()
        if key in sites:
            ambiguous.add(key)
        sites[key] = site
        servers[key] = [(site[f"server{i}"], site[f"ip{i}"]) for i in storage.server_indexes(site)]
    changed = set()
    added = 0
    for n, name, server, ip in rows:
        try:
            name = validate_name(str(name) if isinstance(name, int) else name)
            server = validate_name(str(server) if isinstance(server, int) else server)
            ip = validate_ip(ip)
        except ValueError:
            raise ValueError(n) from None
        key = name.casefold()
        if key in ambiguous:
            raise ValueError(n)
        if key not in sites:
            sites[key] = {"name": name, "id": uuid.uuid4().hex}
            servers[key] = []
        entries = servers[key]
        if (server, ip) in entries:
            continue
        if any(s.casefold() == server.casefold() or address == ip for s, address in entries):
            raise ValueError(n)
        entries.append((server, ip))
        sites[key][f"server{len(entries)}"] = server
        sites[key][f"ip{len(entries)}"] = ip
        changed.add(key)
        added += 1
    for key, site in sites.items():
        if key in changed:
            storage.save_site(db, site)
    return added

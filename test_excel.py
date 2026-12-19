import unittest
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from openpyxl import load_workbook

import PowerValidator
import excel_sites
import storage


class ExcelTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        database = patch.object(storage, "DATABASE", Path(folder.name) / "test.db")
        database.start()
        self.addCleanup(database.stop)
        storage.initialize()

    def upload(self, *rows):
        book = load_workbook(BytesIO(excel_sites.export([])))
        for row in rows:
            book.active.append(row)
        output = BytesIO()
        book.save(output)
        data = excel_sites.read_rows(output.getvalue())
        with storage.connect(write=True) as db:
            return excel_sites.merge(db, data, PowerValidator.validate_name, PowerValidator.validate_ip)

    def test_round_trip(self):
        first = ("Norte", "Uno", "192.0.2.1")
        second = ("Norte", "Dos", "192.0.2.2")
        self.assertEqual(self.upload(first), 1)
        self.assertEqual(self.upload(first, second), 1)
        self.assertEqual(self.upload(first, second), 0)
        with storage.connect() as db:
            data = excel_sites.export(storage.read_sites(db))
        self.assertEqual(excel_sites.read_rows(data), [(2, *first), (3, *second)])

    def test_invalid_batch(self):
        for ip in ("invalid", "192.0.2.1"):
            with self.assertRaisesRegex(ValueError, "3"):
                self.upload(("Sur", "Uno", "192.0.2.1"), ("Sur", "Dos", ip))
            with storage.connect() as db:
                self.assertEqual(storage.read_sites(db), [])

    def test_formula(self):
        with self.assertRaises(ValueError):
            self.upload(("Sur", "=1+1", "192.0.2.1"))

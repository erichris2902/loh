import csv
from pathlib import Path


class ImportResult:
    def __init__(self, name):
        self.name = name
        self.created = 0
        self.updated = 0
        self.skipped = 0
        self.warnings = []

    def add_warning(self, message):
        self.warnings.append(message)


class BaseImporter:
    file_name = None

    def __init__(self, base_path):
        self.base_path = Path(base_path)
        self.result = ImportResult(self.__class__.__name__)

    @property
    def file_path(self):
        return self.base_path / self.file_name

    def read_rows(self):
        if not self.file_path.exists():
            self.result.add_warning(f"File not found: {self.file_path}")
            return []

        with open(self.file_path, "r", encoding="utf-8-sig", newline="") as file:
            return list(csv.DictReader(
                file,
                delimiter=",",
                quotechar='"',
                skipinitialspace=True
            ))

    def clean(self, value):
        return (value or "").strip()

    def bool_value(self, value, default=True):
        value = self.clean(value).lower()

        if value in ["true", "1", "yes", "si", "sí"]:
            return True

        if value in ["false", "0", "no"]:
            return False

        return default

    def int_value(self, value, default=0):
        try:
            return int(self.clean(value))
        except Exception:
            return default

    def run(self):
        raise NotImplementedError
"""Private first-pass inventory. Never execute macros, follow links or save a workbook."""
from hashlib import sha256
from pathlib import Path
import sys
import zipfile
import openpyxl


def inspect(path):
    if path.suffix.lower() != ".xlsx":
        raise ValueError("Only .xlsx files are supported")
    with zipfile.ZipFile(path) as archive:
        members = archive.namelist()
        if any(m.lower().endswith("vbaproject.bin") for m in members):
            raise ValueError("Macro-enabled file")
        print("External link parts", sum(m.startswith("xl/externalLinks/") for m in members))
    print("SHA256", sha256(path.read_bytes()).hexdigest())
    formula, cache = [openpyxl.load_workbook(path, read_only=True, keep_links=False, data_only=d)
                      for d in [False, True]]
    try:
        for index, (s, t) in enumerate(zip(formula, cache), 1):
            count = missing = errors = 0
            for line, cached in zip(s.rows, t.rows):
                for cell, value in zip(line, cached):
                    if cell.data_type == "f":
                        count += 1
                        missing += value.value is None
                    errors += value.data_type == "e"
            print(index, s.sheet_state, "formulas", count, "missing caches", missing, "errors", errors)
    finally:
        formula.close()
        cache.close()


if __name__ == "__main__":
    inspect(Path(sys.argv[1]))

"""Fetch public inputs without overwriting existing files."""
import csv
import hashlib
from pathlib import Path
import urllib.request

root = Path("data/raw")
root.mkdir(exist_ok=True)
for record in csv.DictReader(open("data/sources.csv")):
    target = root / record["file_name"]
    if not target.exists():
        with urllib.request.urlopen(record["source_url"], timeout=120) as response:
            payload = response.read()
        if hashlib.sha256(payload).hexdigest() != record["checksum"]:
            print("Changed source, review before registering", target)
            continue
        with target.open("xb") as output:
            output.write(payload)
    print(target, hashlib.sha256(target.read_bytes()).hexdigest() == record["checksum"])

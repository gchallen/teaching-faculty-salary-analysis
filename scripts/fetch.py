"""Download the raw files that are not kept in the repository.

Which files are kept out, and why, is set out in data/README.md. In short: files
from student newspapers and volunteer projects that state no license, files whose
publisher's terms do not clearly allow copies to be redistributed, and one file
the analysis cannot use. This script downloads each from its publisher and
compares it with the size and SHA-256 recorded in data/sources.csv on the day it
was first retrieved.

Usage:
    .venv/bin/python -I scripts/fetch.py            # fetch what is missing
    .venv/bin/python -I scripts/fetch.py --force    # fetch everything again

A file that no longer matches its recorded hash is still saved, with a warning:
the publisher has changed it since the analysis was run, so results may differ.
Google re-creates its XLSX and text exports on every request, so those files are
never byte-identical and only their size is compared.
"""

import csv
import hashlib
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENT = {"User-Agent": "Mozilla/5.0 (salary-data research script)"}
DRIVE = "https://drive.usercontent.google.com/download?id={}&export=download&confirm=t"


def get(url: str) -> bytes:
    request = urllib.request.Request(url, headers=AGENT)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except OSError:
            if attempt == 4:
                raise
            time.sleep(3 * (attempt + 1))
    raise AssertionError("unreachable")


def diamondback() -> bytes:
    """The Diamondback serves ten records a page; join every page into one file."""
    records, page, count = [], 1, None
    while True:
        data = json.loads(get(f"https://api.dbknews.com/salary/year/2025?page={page}"))
        if not data["data"]:
            break
        count = data.get("count", count)
        records.extend(data["data"])
        page += 1
        time.sleep(0.1)
    return json.dumps({"year": "2025", "count": count, "data": records}).encode()


# path -> (how to fetch it, whether the bytes are stable between downloads)
FETCH = {
    "data/raw/texas-college-salaries/TCS Export 05_25_2026.csv":
        (DRIVE.format("1OgAy1oMlwYjDwbwzFM-mRUYpKX-anzrq"), True),
    "data/raw/arizona-state-press/2025.csv":
        ("https://raw.githubusercontent.com/TheStatePress/SalaryList/HEAD/data-csv/2025.csv", True),
    "data/raw/wisconsin-wuu/Updated 2026-09 All Faculty and Staff Title and Salary Information.xlsx":
        (DRIVE.format("1mWXb416u25EW5BNUcM4iPpbdgRpMOWi0"), True),
    "data/raw/wisconsin-wuu/WUU Data Dictionary.txt":
        ("https://docs.google.com/document/d/1G78NsVwHvwW7o4WnDpEGrQx12x6fcJaIQWgMhjjhhUA/export?format=txt", False),
    "data/raw/maryland-diamondback/salary-2025.json":
        (diamondback, True),
    "data/raw/ubc-sofi/FY26-UBC-Statement-of-Financial-Information.pdf":
        ("https://vpfo-finance-2024.sites.olt.ubc.ca/files/2026/10/FY26-UBC-Statement-of-Financial-Information.pdf", True),
    "data/raw/ontario-salary-disclosure/tbs-pssd-compendium-salary-disclosed-2025-en-utf-8-2026-03-23.csv":
        ("https://www.ontario.ca/public-sector-salary-disclosure_artifacts/2025/Compendium/"
         "b0f64c65-7552-4e43-9e31-86340dd68916/"
         "tbs-pssd-compendium-salary-disclosed-2025-en-utf-8-2026-03-23.csv", True),
    "data/raw/new-mexico/salary-book.json":
        ("https://sunshine.unm.edu/cache/salary-book.json", True),
    "data/raw/vcu-commonwealth-times/vcu-salaries-2026.xlsx":
        ("https://docs.google.com/spreadsheets/d/1QKy6J5R1itXlScoFJclv6Ne-3u2zSVnF4quHCAebUGU/export?format=xlsx", False),
}


def main() -> int:
    force = "--force" in sys.argv[1:]
    with (ROOT / "data" / "sources.csv").open(newline="") as handle:
        recorded = {row["path"]: row for row in csv.DictReader(handle)}
    changed = 0
    for path, (how, stable) in FETCH.items():
        target = ROOT / path
        if target.exists() and not force:
            print(f"have     {path}")
            continue
        content = how() if callable(how) else get(how)
        if content[:15].lower().startswith((b"<!doctype html", b"<html")):
            print(f"FAILED   {path}: the publisher returned a web page, not the file")
            changed += 1
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        row = recorded[path]
        if hashlib.sha256(content).hexdigest() == row["sha256"]:
            print(f"verified {path}")
        elif not stable:
            print(f"fetched  {path} ({len(content):,} bytes; {int(row['bytes']):,} on "
                  f"{row['retrieved']}; this export is rebuilt on every download)")
        else:
            changed += 1
            print(f"CHANGED  {path}: {len(content):,} bytes now, {int(row['bytes']):,} on "
                  f"{row['retrieved']}. The publisher has altered the file; results may differ.")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main())

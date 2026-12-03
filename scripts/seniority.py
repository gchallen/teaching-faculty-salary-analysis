"""Check whether seniority explains the gap, at the two campuses that publish it.

Usage: .venv/bin/python scripts/seniority.py
Input:  data/processed/faculty.csv (from classify.py) and two raw files
Output: data/processed/seniority.csv

Clemson's report gives each person's years in their current position. Oregon's
personnel list gives the date each person's current job started; its rank dates are
not used, because the teaching ranks were retitled recently and nearly all carry a
date in the last three years. Teaching-track and tenure-line faculty of the equivalent
rank (matching as in compare.py) are compared campus-wide inside bands of that time:
the ratio is median teaching pay over median tenure-line pay in the same rank and
band of years. Bands are too small to split by department as well. Cells with fewer than
MIN_CELL people on either side are left out.
"""

import csv
import re
import statistics
from collections import defaultdict
from datetime import date

from compare import LECTURER_EQUIVALENT, PROCESSED, RANKS

RAW = PROCESSED.parent / "raw"
MIN_CELL = 5
BANDS = [(0, 3), (3, 6), (6, 10), (10, 20), (20, 99)]
OREGON_AS_OF = date(2025, 11, 1)


def clemson_years():
    """(name, state title) -> years in current position."""
    import openpyxl

    path = RAW / "clemson" / "clemson-fy2026-salary-report-all-tabs.xlsx"
    rows = openpyxl.load_workbook(path, read_only=True)["Initial Logic File"].iter_rows(values_only=True)
    header = [str(h) for h in next(rows)]
    years = {}
    for values in rows:
        row = dict(zip(header, values))
        if isinstance(row["Years in Current Position"], (int, float)):
            years[(row["Name"], row["State Title"])] = float(row["Years in Current Position"])
    return years


def oregon_years():
    """(name, rank) -> years since the job started."""
    import pdfplumber

    path = RAW / "oregon" / "unclassified-2025-11-01.pdf"
    with pdfplumber.open(path) as pdf:
        lines = [line for page in pdf.pages[1:] for line in (page.extract_text() or "").split("\n")]
    years, name, started, previous = {}, "", None, ""
    for line in lines:
        if line.startswith("JOB TYPE "):
            name, started = previous, None
        match = re.match(r"^JOB START DATE (\d+)/(\d+)/(\d{4})", line)
        if match:
            month, day, year = (int(part) for part in match.groups())
            started = date(year, month, day)
        match = re.match(r"^RANK (.*?) ?RANK DATE", line)
        if match and started:
            held = (OREGON_AS_OF - started).days / 365.25
            key = (name, match.group(1))
            years[key] = max(held, years.get(key, 0))
        previous = line
    return years


CAMPUSES = {"Clemson University": clemson_years, "University of Oregon": oregon_years}


def main():
    with (PROCESSED / "faculty.csv").open(newline="") as handle:
        rows = [r for r in csv.DictReader(handle) if r["institution"] in CAMPUSES]
    has_teaching_titles = {r["institution"] for r in rows if r["track"] == "teaching"}
    out = []
    for campus, load in CAMPUSES.items():
        years = load()
        cells = defaultdict(lambda: {"teaching": [], "tenure": []})
        for row in rows:
            track, rank = row["track"], row["rank"]
            if row["institution"] != campus:
                continue
            if track == "lecturer" and campus not in has_teaching_titles:
                track, rank = "teaching", LECTURER_EQUIVALENT.get(rank)
            held = years.get((row["name"], row["title"]))
            if track not in ("teaching", "tenure") or rank not in RANKS or held is None:
                continue
            band = next(b for b in BANDS if b[0] <= max(held, 0) < b[1])
            for key in ("all", band):
                cells[(rank, key)][track].append(float(row["ay_salary"]))
        for rank in RANKS:
            for key in ["all"] + BANDS:
                teaching, tenure = cells[(rank, key)]["teaching"], cells[(rank, key)]["tenure"]
                if min(len(teaching), len(tenure)) < MIN_CELL:
                    continue
                label = "all" if key == "all" else (
                    f"{key[0]}+" if key[1] == 99 else f"{key[0]} to {key[1]}")
                out.append({
                    "campus": campus, "rank": rank, "years": label,
                    "n_teaching": len(teaching), "n_tenure_line": len(tenure),
                    "median_teaching": round(statistics.median(teaching)),
                    "median_tenure_line": round(statistics.median(tenure)),
                    "ratio": round(statistics.median(teaching) / statistics.median(tenure), 3)})
    with (PROCESSED / "seniority.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(out[0]))
        writer.writeheader()
        writer.writerows(out)
    print(f"{len(out)} rows")


if __name__ == "__main__":
    main()

"""Merge the regional inventory files into inventory/summary.csv.

One row per institution, describing its first-listed (best) source.
Usage: python3 scripts/build_summary.py
"""

import csv
import json
from pathlib import Path

INVENTORY = Path(__file__).resolve().parent.parent / "inventory"
FIELDS = ["name", "title", "department", "fte", "appointment_months", "pay_type"]


def main() -> None:
    rows = []
    for path in sorted(INVENTORY.glob("*.json")):
        data = json.loads(path.read_text())
        for inst in data["institutions"]:
            sources = inst.get("sources") or []
            best = sources[0] if sources else {}
            fields = best.get("fields", {})
            rows.append(
                {
                    "state": inst["state"],
                    "institution": inst["institution"],
                    "region": path.stem,
                    "best_access": inst["best_access"],
                    "source": best.get("name", ""),
                    "publisher": best.get("publisher", ""),
                    "format": best.get("format", ""),
                    "latest_year": best.get("latest_year", ""),
                    **{f: fields.get(f, "") for f in FIELDS},
                    "verified": best.get("verified", ""),
                    "source_count": len(sources),
                    "url": best.get("url", ""),
                }
            )
    rows.sort(key=lambda r: (r["state"], r["institution"]))
    out = INVENTORY / "summary.csv"
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} institutions -> {out}")


if __name__ == "__main__":
    main()

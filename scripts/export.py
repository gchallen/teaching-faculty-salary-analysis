"""Write the aggregate results for publication: no names, no individual salaries.

Usage: .venv/bin/python -I scripts/export.py
Input:  data/processed/faculty.csv, rank_comparison.csv, summary.csv, cs_comparison.csv,
        deeper_*.csv (from deeper.py), seniority.csv (from seniority.py), data/sources.csv
Output: data/export/teaching-pay.json and data/export/teaching-pay-campuses.csv

Any comparison with fewer than MIN_CELL people on either side is suppressed.
share_teaching_higher is the share of same-rank pairings in which the teaching-track
member earns more, which is (1 - separation) / 2.
"""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROCESSED, EXPORT = ROOT / "data" / "processed", ROOT / "data" / "export"
MIN_CELL = 5
LECTURER_RANK = {"assistant": "base", "associate": "senior"}
RAW_FOLDER = {  # source key in the processed tables -> folder under data/raw
    "illinois-gray-book": "illinois-gray-book-2026-27", "michigan-salary-disclosure":
    "michigan-salary-disclosure", "texas-college-salaries": "texas-college-salaries",
    "unc-salary-database": "unc-system", "california-sco": "california-sco-uc",
    "ontario-salary-disclosure": "ontario-salary-disclosure", "ohio-state-salaries":
    "ohio-state", "unm-salary-book": "new-mexico", "asu-state-press": "arizona-state-press",
    "iowa-salary-book": "iowa-salary-book", "oregon-personnel-list": "oregon",
    "wisconsin-wuu": "wisconsin-wuu", "massachusetts-cthru": "massachusetts-cthru",
    "missouri-salary-report": "missouri", "maryland-diamondback": "maryland-diamondback",
    "colorado-state-report": "colorado-state", "clemson-salary-report": "clemson",
    "florida-bog": "florida-bog", "georgia-open": "georgia-open", "idaho-transparent": "idaho-transparent", "maine-ums": "maine-ums",
    "connecticut-open-payroll": "connecticut-open-payroll",
    "kansas-kanview": "kansas-kanview", "usnh-salary-book": "usnh-salary-book",
    "uvm-base-pay": "uvm-base-pay",
}
METHOD = {
    "statistic": "Medians throughout. Ratios are teaching-track pay divided by the median "
                 "tenure-line pay at the equivalent rank.",
    "rank_equivalence": "Teaching Assistant, Associate and full Professor (or the local "
                        "equivalent title) are compared with the same tenure-line rank. Where "
                        "a campus has no professorial teaching titles, Lecturer or Instructor "
                        "is compared with Assistant Professor and Senior Lecturer with "
                        "Associate Professor. A third rung (Principal Lecturer, Master "
                        "Instructor) is also compared with Associate Professor.",
    "excluded": "Clinical, research, visiting, adjunct, emeritus, practice, named and "
                "administrative professor titles. One row per person: the largest appointment.",
    "salary_basis": {
        "exact": "Full-time base rate converted to a nine-month equivalent using the "
                 "source's FTE and service months.",
        "rate": "Annual base rate as published; service months not given. Part-time rows "
                "dropped where the source flags them.",
        "earnings": "Pay received in the calendar year; FTE and service months not given.",
        "gross": "All pay received in the fiscal year, including summer and extra pay; "
                 "FTE and service months not given. Rows under $30,000 are dropped as "
                 "part-time or part-year. A weaker comparison than the others.",
    },
    "within_department": "Each teaching-track member is compared only with tenure-line "
                         "faculty of the equivalent rank in the same department, and a "
                         "department needs at least two of them.",
    "ratio_percentiles": "ratio_p10 to ratio_p90 are percentiles of the individual "
                         "within-department ratios on a campus: a tenth of its teaching-track "
                         "faculty fall below ratio_p10 and a tenth above ratio_p90.",
    "below_every_colleague": "Share of teaching-track faculty paid less than the "
                             "lowest-paid tenure-line colleague of the equivalent rank in "
                             "their department, where there are at least three.",
    "research_multiplier": "Implied pay for an hour of research relative to an hour of "
                           "teaching. Teaching-track pay sets the price of teaching and a "
                           "tenure-line member is assumed to split time evenly between "
                           "teaching and research, so the multiplier is 2 / ratio - 1.",
    "cost": "Cost of raising each teaching-track member to a share of the same-rank "
            "tenure-line median in their department (campus-wide median where the "
            "department has too few), as a share of the combined nine-month pay of the "
            "teaching-track and tenure-line faculty compared. Base pay only.",
    "spread": "Mean pay difference between two same-rank colleagues in a department as a "
              "share of their mean pay (twice the Gini coefficient), median over "
              "departments with at least five people on each track.",
    "rank_ranges": "Percentiles of pay at each rank on each track, where each person's pay "
                   "is divided by the median tenure-line assistant professor's pay in their "
                   "own department (at least two such assistant professors).",
    "fields": "Departments are assigned to broad fields by keywords in their names.",
    "seniority": "Campus-wide ratio of medians within bands of years in the current "
                 "position (Clemson) or since the current job started (Oregon).",
    "suppression": f"Comparisons with fewer than {MIN_CELL} people on either side are omitted.",
    "retrieved": "2026-11-16 to 2026-11-17",
}


def read(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def number(text):
    return float(text) if text not in ("", None) else None


def typed(row):
    """Numbers as numbers; blanks dropped."""
    out = {}
    for key, value in row.items():
        if value == "":
            continue
        try:
            out[key] = int(value) if value.isdigit() else float(value)
        except ValueError:
            out[key] = value
    return out


def share(separation):
    return None if separation is None else round((1 - separation) / 2, 3)


def main():
    faculty = read(PROCESSED / "faculty.csv")
    source_of = {r["institution"]: (r["source"], r["year"]) for r in faculty}
    urls = {}
    for row in read(ROOT / "data" / "sources.csv"):
        urls.setdefault(row["path"].split("/")[2], row["url"])
    medians = {(r["institution"], r["track"], r["rank"]): int(r["median"])
               for r in read(PROCESSED / "summary.csv")}

    campuses = {}
    for row in read(PROCESSED / "rank_comparison.csv"):
        name, rank = row["institution"], row["rank"]
        source, year = source_of[name]
        campus = campuses.setdefault(name, {
            "name": name, "source": source, "data_year": year,
            "source_url": urls.get(RAW_FOLDER[source], ""), "salary_basis": row["basis"],
            "teaching_titles": row["teaching_titles"], "comparisons": [],
        })
        n_teaching, n_tenure = int(row["n_teaching"]), int(row["n_tenure"])
        if n_teaching < MIN_CELL or n_tenure < MIN_CELL:
            continue
        entry = {"rank": rank, "n_teaching": n_teaching, "campus_wide": {
            "ratio": number(row["ratio"]),
            "share_teaching_higher": share(number(row["separation"]))}}
        if rank != "all ranks":
            entry["n_tenure_line"] = n_tenure
            lecturer = row["teaching_titles"] == "lecturer"
            entry["median_teaching"] = medians.get(
                (name, "lecturer", LECTURER_RANK[rank]) if lecturer else (name, "teaching", rank))
            entry["median_tenure_line"] = medians.get((name, "tenure", rank))
        if int(row["n_teaching_matched"]) >= MIN_CELL:
            entry["within_department"] = {
                "n_teaching_matched": int(row["n_teaching_matched"]),
                "ratio": number(row["ratio_within_dept"]),
                "share_teaching_higher": share(number(row["separation_within_dept"]))}
        campus["comparisons"].append(entry)
    campuses = [c for c in campuses.values() if c["comparisons"]]

    departments = []
    for row in read(PROCESSED / "cs_comparison.csv"):
        if int(row["n_teaching_matched"]) < MIN_CELL:
            continue
        ranks = []
        for rank in ("assistant", "associate", "full"):
            n_teaching, n_tenure = int(row[f"n_teaching_{rank}"]), int(row[f"n_tenure_{rank}"])
            if n_teaching >= MIN_CELL and n_tenure >= MIN_CELL:
                ranks.append({"rank": rank, "n_teaching": n_teaching, "n_tenure_line": n_tenure,
                              "median_teaching": int(row[f"median_teaching_{rank}"]),
                              "median_tenure_line": int(row[f"median_tenure_{rank}"])})
        departments.append({
            "campus": row["institution"], "field": "computer science",
            "teaching_titles": row["teaching_titles"],
            "n_teaching_matched": int(row["n_teaching_matched"]),
            "ratio": number(row["ratio"]),
            "share_teaching_higher": share(number(row["separation"])), "ranks": ranks})

    summary = [typed(r) for r in read(PROCESSED / "deeper_campus.csv")]
    fields = [typed(r) for r in read(PROCESSED / "deeper_fields.csv")]
    by_rank = []
    for row in read(PROCESSED / "deeper_ranks.csv"):
        entry = {"group": row["campus"], "ranks": [
            {"rank": rank, "n_teaching_matched": int(row[f"n_{rank}"]),
             "ratio": float(row[f"ratio_{rank}"])}
            for rank in ("assistant", "associate", "full")
            if row[f"ratio_{rank}"] != "" and int(row[f"n_{rank}"]) >= MIN_CELL]}
        if entry["ranks"]:
            by_rank.append(entry)
    spread = [typed(r) for r in read(PROCESSED / "deeper_spread.csv")]
    seniority = [typed(r) for r in read(PROCESSED / "seniority.csv")]
    rank_ranges = [typed(r) for r in read(PROCESSED / "deeper_rank_ranges.csv")]

    EXPORT.mkdir(parents=True, exist_ok=True)
    with (EXPORT / "teaching-pay.json").open("w") as handle:
        json.dump({"method": METHOD, "campuses": campuses, "departments": departments,
                   "within_department_summary": summary, "fields": fields,
                   "ranks": by_rank, "rank_ranges": rank_ranges, "spread": spread, "seniority": seniority},
                  handle, indent=1)
    with (EXPORT / "teaching-pay-campuses.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["campus", "data_year", "salary_basis", "teaching_titles", "rank",
                         "n_teaching", "n_tenure_line", "median_teaching", "median_tenure_line",
                         "ratio_campus_wide", "share_teaching_higher_campus_wide",
                         "n_teaching_matched", "ratio_within_department",
                         "share_teaching_higher_within_department"])
        for campus in campuses:
            for entry in campus["comparisons"]:
                within = entry.get("within_department", {})
                writer.writerow([
                    campus["name"], campus["data_year"], campus["salary_basis"],
                    campus["teaching_titles"], entry["rank"], entry["n_teaching"],
                    entry.get("n_tenure_line", ""), entry.get("median_teaching", ""),
                    entry.get("median_tenure_line", ""), entry["campus_wide"]["ratio"],
                    entry["campus_wide"]["share_teaching_higher"],
                    within.get("n_teaching_matched", ""), within.get("ratio", ""),
                    within.get("share_teaching_higher", "")])
    print(f"{len(campuses)} campuses, {len(departments)} departments")


if __name__ == "__main__":
    main()

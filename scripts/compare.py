"""Compare teaching-track pay with tenure-line pay at the equivalent rank.

Usage: .venv/bin/python -I scripts/compare.py
Input:  data/processed/faculty.csv (from classify.py)
Output: data/processed/rank_comparison.csv

Rank equivalence:
  Teaching Assistant / Associate / full Professor compare with the same tenure-line rank.
  Where an institution has no professorial teaching titles, Lecturer compares with
  Assistant Professor and Senior Lecturer with Associate Professor.

Measures, each computed institution-wide and again within department:
  ratio       teaching pay as a share of tenure-line pay. Institution-wide it is the
              ratio of medians at each rank; for all ranks it is the median, over
              teaching faculty, of own salary / median tenure-line salary at the same
              rank campus-wide. Within department it is the median, over teaching
              faculty, of own salary / median tenure-line salary at the same rank in
              the same department.
  separation  1 - 2 * P(teaching > tenure-line) over all same-rank pairs, ties
              counting half. 0 means the two pay distributions are indistinguishable,
              1 means every tenure-line member out-earns every teaching member, and
              negative means teaching faculty tend to earn more. This is the Gini
              index of the two-group comparison (2 * AUC - 1).
Within-department figures pair people only inside the same department, which removes
differences in field mix. They need a department field, so California has none.
"""

import csv
import statistics
from bisect import bisect_left, bisect_right
from collections import defaultdict
from pathlib import Path

PROCESSED = Path(__file__).resolve().parent.parent / "data" / "processed"
RANKS = ["assistant", "associate", "full"]
LECTURER_EQUIVALENT = {"base": "assistant", "senior": "associate", "principal": "associate"}
MIN_DEPARTMENT_TENURE = 2  # tenure-line faculty needed for a department median


def pair_counts(teaching, tenure):
    """Return (pairs where tenure-line earns more, where teaching earns more, total)."""
    ordered = sorted(tenure)
    more = less = 0
    for value in teaching:
        less += bisect_left(ordered, value)            # tenure-line below teaching
        more += len(ordered) - bisect_right(ordered, value)
    return more, less, len(teaching) * len(tenure)


def separation(more, less, total):
    return (more - less) / total if total else None


def main():
    people = defaultdict(lambda: defaultdict(list))  # institution -> (side, rank) -> rows
    with (PROCESSED / "faculty.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    has_teaching_titles = {r["institution"] for r in rows if r["track"] == "teaching"}
    for row in rows:
        institution, track, rank = row["institution"], row["track"], row["rank"]
        if track == "tenure":
            side = "tenure"
        elif track == "teaching":
            side = "teaching"
        elif track == "lecturer" and institution not in has_teaching_titles:
            rank = LECTURER_EQUIVALENT.get(rank)
            side = "teaching"
        else:
            continue
        if rank in RANKS:
            people[institution][(side, rank)].append(
                (float(row["ay_salary"]), row["department"]))

    out = []
    for institution in sorted(people):
        groups = people[institution]
        basis = next(r["basis"] for r in rows if r["institution"] == institution)
        titles = "teaching professor" if institution in has_teaching_titles else "lecturer"
        pooled = {"all": [0, 0, 0], "dept": [0, 0, 0]}
        pooled_ratios, pooled_campus = [], []
        for rank in RANKS + ["all ranks"]:
            if rank == "all ranks":
                teaching = [p for r in RANKS for p in groups.get(("teaching", r), [])]
                tenure = [p for r in RANKS for p in groups.get(("tenure", r), [])]
                if not teaching:
                    continue
                overall = pooled["all"]
                within = pooled["dept"]
                ratios = pooled_ratios
                ratio_all = round(statistics.median(pooled_campus), 3) if pooled_campus else ""
            else:
                teaching = groups.get(("teaching", rank), [])
                tenure = groups.get(("tenure", rank), [])
                if not teaching or not tenure:
                    continue
                overall = pair_counts([s for s, _ in teaching], [s for s, _ in tenure])
                by_department = defaultdict(list)
                for salary, department in tenure:
                    if department:
                        by_department[department].append(salary)
                within, ratios = [0, 0, 0], []
                for salary, department in teaching:
                    peers = by_department.get(department, [])
                    if len(peers) < MIN_DEPARTMENT_TENURE:
                        continue
                    ratios.append(salary / statistics.median(peers))
                    for i, count in enumerate(pair_counts([salary], peers)):
                        within[i] += count
                for i in range(3):
                    pooled["all"][i] += overall[i]
                    pooled["dept"][i] += within[i]
                pooled_ratios.extend(ratios)
                rank_median = statistics.median(s for s, _ in tenure)
                pooled_campus.extend(s / rank_median for s, _ in teaching)
                ratio_all = round(statistics.median(s for s, _ in teaching) / rank_median, 3)
            sep_all, sep_dept = separation(*overall), separation(*within)
            out.append({
                "institution": institution, "basis": basis, "teaching_titles": titles,
                "rank": rank, "n_teaching": len(teaching), "n_tenure": len(tenure),
                "ratio": ratio_all,
                "separation": "" if sep_all is None else round(sep_all, 3),
                "n_teaching_matched": len(ratios),
                "ratio_within_dept": round(statistics.median(ratios), 3) if ratios else "",
                "separation_within_dept": "" if sep_dept is None else round(sep_dept, 3),
            })

    with (PROCESSED / "rank_comparison.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(out[0]))
        writer.writeheader()
        writer.writerows(out)
    print(f"{len(out)} rows")


if __name__ == "__main__":
    main()

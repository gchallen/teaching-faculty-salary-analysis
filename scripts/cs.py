"""Compare teaching-track with tenure-line pay inside computer science departments.

Usage: .venv/bin/python -I scripts/cs.py
Input:  data/processed/faculty.csv (from classify.py)
Output: data/processed/cs_comparison.csv

One row per campus. Ranks are matched as in compare.py. ratio is the median, over
teaching faculty, of own salary / median tenure-line salary at the same rank in the
department; a rank needs at least two tenure-line members. separation is
1 - 2 * P(teaching > tenure-line) over same-rank pairs.
"""

import csv
import statistics
from collections import defaultdict
from pathlib import Path

from compare import LECTURER_EQUIVALENT, MIN_DEPARTMENT_TENURE, PROCESSED, RANKS, pair_counts

# The computer science department at each campus, as the source names it.
CS_DEPARTMENT = {
    "Arizona State University": "School of Computing and Augmented Intelligence Program Administration",
    "Clemson University": "School of Computing",
    "Colorado State University": "Computer Science",
    "Missouri University of Science and Technology": "Computer Science",
    "North Carolina State University": "Computer Science-engr",
    "Ohio State University": "Computer Science and Engineering",
    "Texas A&M University": "Computer Science",
    "Texas Tech University": "Computer Science",
    "University of Houston": "Computer Science",
    "University of Illinois Chicago": "699 - Computer Science",
    "University of Illinois Urbana-Champaign": "434 - Siebel School Comp & Data Sci",
    "University of Michigan": "EECS - CSE Division",
    "University of Michigan-Dearborn": "Dbn Col of Eng-Computer & Info",
    "University of Michigan-Flint": "Flint Computer Science",
    "University of Missouri": "Electrical Eng & Computer Sci",
    "University of Missouri-Kansas City": "Computer Science",
    "University of Missouri-St. Louis": "Computer Science",
    "University of New Mexico": "Computer Science",
    "University of North Carolina at Chapel Hill": "Computer Science",
    "University of Oregon": "CAS CIS Computer & Information Sci",
    "University of Texas at Austin": "Department of Computer Science",
    "University of Texas at Dallas": "Computer Science",
    "University of Toronto": "Computer Science",
    "University of Wisconsin-Madison": "Computer Sciences",
}


def main():
    with (PROCESSED / "faculty.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    has_teaching_titles = {r["institution"] for r in rows if r["track"] == "teaching"}
    groups = defaultdict(lambda: defaultdict(list))
    for row in rows:
        institution, track, rank = row["institution"], row["track"], row["rank"]
        if CS_DEPARTMENT.get(institution) != row["department"]:
            continue
        if track == "lecturer" and institution not in has_teaching_titles:
            track, rank = "teaching", LECTURER_EQUIVALENT.get(rank)
        if track in ("teaching", "tenure") and rank in RANKS:
            groups[institution][(track, rank)].append(float(row["ay_salary"]))

    out = []
    for institution in sorted(groups):
        ratios, counts = [], [0, 0, 0]
        record = {"institution": institution, "department": CS_DEPARTMENT[institution],
                  "teaching_titles": "teaching professor" if institution in has_teaching_titles
                  else "lecturer"}
        for rank in RANKS:
            teaching = groups[institution].get(("teaching", rank), [])
            tenure = groups[institution].get(("tenure", rank), [])
            record[f"n_teaching_{rank}"] = len(teaching)
            record[f"n_tenure_{rank}"] = len(tenure)
            record[f"median_teaching_{rank}"] = round(statistics.median(teaching)) if teaching else ""
            record[f"median_tenure_{rank}"] = round(statistics.median(tenure)) if tenure else ""
            if teaching and len(tenure) >= MIN_DEPARTMENT_TENURE:
                middle = statistics.median(tenure)
                ratios.extend(salary / middle for salary in teaching)
                for i, count in enumerate(pair_counts(teaching, tenure)):
                    counts[i] += count
        record["n_teaching_matched"] = len(ratios)
        record["ratio"] = round(statistics.median(ratios), 3) if ratios else ""
        record["separation"] = round((counts[0] - counts[1]) / counts[2], 3) if counts[2] else ""
        out.append(record)

    with (PROCESSED / "cs_comparison.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(out[0]))
        writer.writeheader()
        writer.writerows(out)
    print(f"{len(out)} campuses")


if __name__ == "__main__":
    main()

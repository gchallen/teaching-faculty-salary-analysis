"""Four closer looks at the within-department gap.

Usage: .venv/bin/python scripts/deeper.py
Input:  data/processed/faculty.csv (from classify.py)
Output: data/processed/deeper_fields.csv   gap by broad field, pooled over campuses
        data/processed/deeper_ranks.csv    gap by rank, pooled and per campus
        data/processed/deeper_campus.csv   per campus: share of teaching faculty paid
                                           less than every same-rank tenure-line colleague
                                           in the department, the spread of individual
                                           ratios (percentiles), and the cost of raising
                                           teaching pay to a share of the department's
                                           same-rank tenure-line median
        data/processed/deeper_spread.csv   how spread out pay is among same-rank
                                           colleagues in a department, each track
        data/processed/deeper_rank_ranges.csv  the range of pay at each rank on each
                                           track, as multiples of the median tenure-line
                                           assistant professor in the same department

Only campuses whose source gives a department are used. A teaching-track member is
compared with tenure-line faculty of the equivalent rank in the same department
(rank matching as in compare.py). Ratios need at least MIN_DEPARTMENT_TENURE such
colleagues; the "below everyone" share needs at least MIN_FLOOR_PEERS.

Spread is the mean pay difference between two same-rank colleagues in a department as
a share of their mean pay (twice the Gini coefficient, with the small-sample
correction), taken where both tracks have at least MIN_SPREAD_PEOPLE people, and
summarized as the median over departments. Every pooled row (fields, ranks, spread)
leaves out NOT_US.

The research multiplier turns a pay ratio into the implied price of an hour of research
relative to an hour of teaching. Teaching-track pay sets the price of teaching, and a
tenure-line member is taken to spend TENURE_TEACHING_SHARE of their time on it, so the
rest of their pay is for research: (1 / ratio - share) / (1 - share).
"""

import csv
import re
import statistics
from collections import defaultdict

from compare import LECTURER_EQUIVALENT, MIN_DEPARTMENT_TENURE, PROCESSED, RANKS

MIN_FLOOR_PEERS = 3
TARGETS = (0.8, 0.9, 1.0)
MIN_SPREAD_PEOPLE = 5
NOT_US = {"University of Toronto"}
TENURE_TEACHING_SHARE = 0.5  # assumed share of tenure-line time spent teaching


def research_multiplier(ratio):
    return round((1 / ratio - TENURE_TEACHING_SHARE) / (1 - TENURE_TEACHING_SHARE), 2)

# Broad fields, matched in order against the lower-cased department name.
FIELDS = [
    ("health and medicine", r"medic|nurs|pharm|dent|health|surg|pediatr|clinic|veterin|"
                            r"kinesi|nutrition|physical therapy|speech|epidem|psychiatr|"
                            r"radiol|neurol|patholog|anesthes|ophthal|obstet|oncol|optomet"),
    ("computing", r"comput|informatics|information sci|data sci|\beecs\b|\bcis\b|ischool"),
    ("engineering", r"engineer|engr|\beng\b|aerospace|materials sci"),
    ("business", r"business|account|financ|marketing|management|\bmgmt\b|supply chain|"
                 r"real estate|hospitality|entrepreneur"),
    ("mathematics and statistics", r"math|statist"),
    ("natural sciences", r"physic|chem|biolog|astronom|geolog|geosci|earth|ecolog|"
                         r"atmospher|ocean|marine|zoolog|botan|plant|animal|agric|agron|"
                         r"forest|entomolog|horticult|soil|crop|food sci|environment|"
                         r"genetic|neurosci|microbio|natural res|wildlife"),
    ("education", r"educ|teach|curriculum|learning"),
    ("arts and design", r"music|\bart\b|\barts\b|theat|dance|design|architect|film|cinema|"
                        r"drama|studio"),
    ("humanities", r"english|histor|philos|languag|literat|spanish|french|german|classic|"
                   r"writing|rhetoric|linguist|religio|humanit|italian|slavic|asian|"
                   r"american studies|gender|african|latin|composition"),
    ("social sciences", r"psych|sociol|politic|econ|anthrop|communic|journal|geograph|"
                        r"public (policy|affairs|admin)|social|government|criminol|"
                        r"international|urban|media|advertis"),
    ("law", r"\blaw\b"),
]


def field_of(department):
    name = department.lower()
    for field, pattern in FIELDS:
        if re.search(pattern, name):
            return field
    return "other"


def load():
    """Return {campus: {"teaching": [...], "tenure": [...]}} of (rank, department, salary)."""
    with (PROCESSED / "faculty.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    has_teaching_titles = {r["institution"] for r in rows if r["track"] == "teaching"}
    campuses = defaultdict(lambda: {"teaching": [], "tenure": [], "titles": "lecturer"})
    for row in rows:
        campus, track, rank = row["institution"], row["track"], row["rank"]
        if not row["department"]:
            continue
        if track == "lecturer" and campus not in has_teaching_titles:
            track, rank = "teaching", LECTURER_EQUIVALENT.get(rank)
        if track in ("teaching", "tenure") and rank in RANKS:
            campuses[campus][track].append((rank, row["department"], float(row["ay_salary"])))
        if campus in has_teaching_titles:
            campuses[campus]["titles"] = "teaching professor"
    return {name: data for name, data in campuses.items() if data["teaching"]}


def spread(salaries):
    """Mean difference between two people as a share of mean pay."""
    ordered, n = sorted(salaries), len(salaries)
    total = sum((2 * i - n + 1) * value for i, value in enumerate(ordered))
    return 2 * total / (n * (n - 1)) / (sum(ordered) / n)


def spread_row(label, rank, cells):
    """cells: (teaching salaries, tenure-line salaries) per department."""
    teaching = [spread(a) for a, _ in cells]
    tenure = [spread(b) for _, b in cells]
    return {"group": label, "rank": rank, "n_departments": len(cells),
            "spread_teaching": round(statistics.median(teaching), 3),
            "spread_tenure": round(statistics.median(tenure), 3),
            "share_departments_teaching_tighter": round(
                sum(a < b for a, b in zip(teaching, tenure)) / len(cells), 2),
            "top_over_median_teaching": round(statistics.median(
                max(a) / statistics.median(a) for a, _ in cells), 2),
            "top_over_median_tenure": round(statistics.median(
                max(b) / statistics.median(b) for _, b in cells), 2)}


def write(name, rows):
    with (PROCESSED / name).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    campuses = load()
    by_field = defaultdict(list)            # field -> (campus, ratio)
    by_rank = defaultdict(list)             # (campus, rank) -> ratio
    campus_rows = []
    for campus in sorted(campuses):
        data = campuses[campus]
        peers, campus_rank = defaultdict(list), defaultdict(list)
        for rank, department, salary in data["tenure"]:
            peers[(rank, department)].append(salary)
            campus_rank[rank].append(salary)
        matched = floor_eligible = below_everyone = 0
        ratios = []
        payroll = sum(s for _, _, s in data["teaching"]) + sum(s for _, _, s in data["tenure"])
        cost = dict.fromkeys(TARGETS, 0.0)
        for rank, department, salary in data["teaching"]:
            colleagues = peers.get((rank, department), [])
            if len(colleagues) >= MIN_DEPARTMENT_TENURE:
                middle = statistics.median(colleagues)
                matched += 1
                ratios.append(salary / middle)
                by_field[field_of(department)].append((campus, salary / middle))
                by_rank[(campus, rank)].append(salary / middle)
            elif campus_rank[rank]:
                middle = statistics.median(campus_rank[rank])  # no department peers
            else:
                continue
            for target in TARGETS:
                cost[target] += max(0.0, target * middle - salary)
            if len(colleagues) >= MIN_FLOOR_PEERS:
                floor_eligible += 1
                below_everyone += salary < min(colleagues)
        if matched < 20:
            continue
        cuts = statistics.quantiles(ratios, n=20, method="inclusive")  # every 5th percentile
        row = {"campus": campus, "teaching_titles": data["titles"],
               "n_teaching": len(data["teaching"]), "n_matched": matched,
               "ratio_within_dept": round(statistics.median(ratios), 3),
               **{f"ratio_p{q}": round(cuts[q // 5 - 1], 3) for q in (10, 25, 75, 90)},
               "research_multiplier": research_multiplier(statistics.median(ratios)),
               "share_below_every_colleague": round(below_everyone / floor_eligible, 3)}
        for target in TARGETS:
            row[f"cost_to_{int(target * 100)}_pct_share_of_payroll"] = round(cost[target] / payroll, 4)
            row[f"cost_to_{int(target * 100)}_pct_millions"] = round(cost[target] / 1e6, 1)
        campus_rows.append(row)
    kept = {row["campus"] for row in campus_rows}
    write("deeper_campus.csv", campus_rows)

    field_rows = []
    for field, pairs in by_field.items():
        pairs = [(campus, ratio) for campus, ratio in pairs if campus not in NOT_US]
        ratios = [ratio for campus, ratio in pairs if campus in kept]
        if len(ratios) < 20:
            continue
        per_campus = defaultdict(list)
        for campus, ratio in pairs:
            if campus in kept:
                per_campus[campus].append(ratio)
        medians = [statistics.median(v) for v in per_campus.values() if len(v) >= 5]
        field_rows.append({
            "field": field, "n_teaching": len(ratios), "n_campuses": len(medians),
            "ratio_pooled": round(statistics.median(ratios), 3),
            "research_multiplier": research_multiplier(statistics.median(ratios)),
            "ratio_median_campus": round(statistics.median(medians), 3) if medians else "",
            "ratio_lowest_campus": round(min(medians), 3) if medians else "",
            "ratio_highest_campus": round(max(medians), 3) if medians else ""})
    field_rows.sort(key=lambda r: r["ratio_pooled"])
    write("deeper_fields.csv", field_rows)

    rank_rows = []
    professorial = [c for c in kept if campuses[c]["titles"] == "teaching professor"]
    for label, group in (("US campuses with teaching professor titles", professorial),
                         ("US campuses with lecturer titles", [c for c in kept if c not in professorial])):
        row = {"campus": label}
        for rank in RANKS:
            ratios = [r for c in group if c not in NOT_US for r in by_rank.get((c, rank), [])]
            row[f"n_{rank}"] = len(ratios)
            row[f"ratio_{rank}"] = round(statistics.median(ratios), 3) if ratios else ""
        rank_rows.append(row)
    for campus in sorted(kept):
        row = {"campus": campus}
        for rank in RANKS:
            ratios = by_rank.get((campus, rank), [])
            row[f"n_{rank}"] = len(ratios)
            row[f"ratio_{rank}"] = round(statistics.median(ratios), 3) if len(ratios) >= 5 else ""
        rank_rows.append(row)
    write("deeper_ranks.csv", rank_rows)

    cells = defaultdict(list)               # (campus, rank) -> (teaching, tenure) lists
    for campus in kept:
        sides = {"teaching": defaultdict(list), "tenure": defaultdict(list)}
        for side, people in sides.items():
            for rank, department, salary in campuses[campus][side]:
                people[(rank, department)].append(salary)
        for (rank, department), salaries in sides["teaching"].items():
            colleagues = sides["tenure"].get((rank, department), [])
            if min(len(salaries), len(colleagues)) >= MIN_SPREAD_PEOPLE:
                cells[(campus, rank)].append((salaries, colleagues))
    spread_rows = []
    for label, group in (("US campuses with teaching professor titles", professorial),
                         ("US campuses with lecturer titles", [c for c in kept if c not in professorial])):
        for rank in RANKS:
            pooled = [cell for c in group if c not in NOT_US for cell in cells.get((c, rank), [])]
            if len(pooled) >= 5:
                spread_rows.append(spread_row(label, rank, pooled))
    for campus in sorted(kept):
        pooled = [cell for rank in RANKS for cell in cells.get((campus, rank), [])]
        if len(pooled) >= 5:
            spread_rows.append(spread_row(campus, "all ranks", pooled))
    write("deeper_spread.csv", spread_rows)

    # Pay ranges by rank on one scale: everyone's pay as a multiple of the median
    # tenure-line assistant professor in their own department.
    range_rows = []
    us = [c for c in professorial if c not in NOT_US]
    for label, group in [("US campuses with teaching professor titles", us)] + [
            (c, [c]) for c in sorted(NOT_US) if c in professorial]:
        scaled = defaultdict(list)          # (track, rank) -> multiples
        for campus in group:
            starting = defaultdict(list)
            for rank, department, salary in campuses[campus]["tenure"]:
                if rank == "assistant":
                    starting[department].append(salary)
            for track in ("teaching", "tenure"):
                for rank, department, salary in campuses[campus][track]:
                    if len(starting[department]) >= MIN_DEPARTMENT_TENURE:
                        scaled[(track, rank)].append(salary / statistics.median(starting[department]))
        for track in ("teaching", "tenure"):
            for rank in RANKS:
                if len(scaled[(track, rank)]) < 20:
                    continue
                cuts = statistics.quantiles(scaled[(track, rank)], n=20, method="inclusive")
                range_rows.append({"group": label, "track": track, "rank": rank,
                                   "n": len(scaled[(track, rank)]),
                                   **{f"p{q}": round(cuts[q // 5 - 1], 3) for q in (10, 25, 50, 75, 90)}})
    write("deeper_rank_ranges.csv", range_rows)
    print(f"{len(campus_rows)} campuses, {len(field_rows)} fields")


if __name__ == "__main__":
    main()

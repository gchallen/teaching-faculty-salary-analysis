"""Pick out teaching-track and tenure-line faculty and put salaries on a common basis.

Usage: .venv/bin/python -I scripts/classify.py
Input:  data/processed/<source>.csv (from normalize.py)
Output: data/processed/faculty.csv   one row per person and institution
        data/processed/summary.csv   counts and quartiles by institution, track, rank

Tracks:
  teaching   professorial-rank teaching titles (Teaching Professor, Professor of
             Instruction, Instructional Professor, Professor of Teaching)
  lecturer   Lecturer and Instructor titles
  practice   Professor of (the) Practice
  tenure     plain Assistant / Associate / full Professor, as a baseline

Clinical, research, visiting, adjunct and emeritus titles are left out. Named and
administrative professor titles ("Professor & Department Head") are also left out,
so the tenure baseline undercounts.

ay_salary is a 9-month full-time equivalent where the source allows it:
  exact        full-time rate known and service months known (Illinois, Michigan)
  rate         annual rate, service months and FTE not given; full-time flag used
               where the source has one (Texas, UNC)
  earnings     regular pay received in the year, FTE unknown (California)
  gross        all pay received in the year, extras included, FTE unknown; rows
               under GROSS_FLOOR dropped (Georgia, Kansas)
"""

import csv
import re
import statistics
from collections import defaultdict
from pathlib import Path

PROCESSED = Path(__file__).resolve().parent.parent / "data" / "processed"

RANK = {"asst": "assistant", "assist": "assistant", "assistant": "assistant",
        "assoc": "associate", "associate": "associate", "": "full"}
R = r"(?P<rank>assistant|assist\.?|asst|associate|assoc\.?)?\s*"


def rule(pattern, track, rank=None):
    return re.compile(pattern, re.I), track, rank


ON_TAIL = (r"((,| of) (?!.*(/|\b(teaching|clinical|chair|dean|director|principal|vice|"
           r"emerit\w*|status|adjunct|visiting|research|sessional|librarian)\b)).*)?$")

ME_TAIL = r"(( of| in|,) .*)?( - (ay|fy))?$"

# Ordered rules per source. The first match wins; rank=None reads the named group.
RULES = {
    "illinois-gray-book": [
        rule(r"^(tch|teach|teaching) " + R + r"prof$", "teaching"),
        rule(r"^sr (lecturer|instr|instructor)$", "lecturer", "senior"),
        rule(r"^(lecturer|instr|instructor)$", "lecturer", "base"),
        rule(r"^" + R + r"prof of (the )?pract(ice)?$", "practice"),
        rule(r"^" + R + r"prof$", "tenure"),
    ],
    "michigan-salary-disclosure": [
        # Lecturer I and II teach only; III and IV add service or administrative duties.
        # Within each pair a major review promotes I to II and III to IV, so the numeral
        # pairs are parallel ladders, not four steps of one.
        rule(r"^LEO Lecturer (II|IV)$", "lecturer", "senior"),
        rule(r"^LEO Lecturer (I|III)$", "lecturer", "base"),
        rule(r"^" + R + r"prof(essor)? of pract(ice)?$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    "texas-college-salaries": [
        rule(r"^" + R + r"prof(essor|\.)? of instruction$", "teaching"),
        rule(r"^instructional " + R + r"professor$", "teaching"),
        rule(r"^" + R + r"professor, instruct$", "teaching"),
        rule(r"^(senior|sr|distinguished senior|principal) lecturer$", "lecturer", "senior"),
        rule(r"^lecturer ii$", "lecturer", "senior"),
        rule(r"^(lecturer|lecturer i|instructor)$", "lecturer", "base"),
        rule(r"^" + R + r"prof(essor|\.)? of (the )?practice$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    "unc-salary-database": [
        rule(r"^teaching " + R + r"professor$", "teaching"),
        rule(r"^" + R + r"teaching professor$", "teaching"),
        rule(r"^senior lecturer$", "lecturer", "senior"),
        rule(r"^lecturer$", "lecturer", "base"),
        rule(r"^" + R + r"prof(essor)? of the practice$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # Ontario titles may carry a department after the rank ("Professor of Physics",
    # "Assistant Professor, Teaching Stream, Mathematics"). Titles that add an
    # administrative role or another track are left out.
    "ontario-salary-disclosure": [
        rule(r"^" + R + r"professor, teaching( stream)?" + ON_TAIL, "teaching"),
        rule(r"^" + R + r"professor" + ON_TAIL, "tenure"),
    ],
    # UC payroll titles end in a pay basis: Ay (academic year), Fy (fiscal year),
    # and -1/9 or -1/10 variants. Only academic-year titles are kept.
    "california-sco": [
        rule(r"^(act )?" + R + r"\s*prof of teach-ay(-1/9|-1/10)?(-b/e/e)?$", "teaching"),
        rule(r"^sr lect(ure|urer)?-ay(-1/9|-1/10)?-continuing$", "lecturer", "senior"),
        rule(r"^lect(ure|urer)?-ay(-1/9|-1/10)?-continuing$", "lecturer", "continuing"),
        rule(r"^lect(ure|urer)?-ay(-1/9|-1/10)?$", "lecturer", "base"),
        rule(r"^" + R + r"prof-ay(-1/9|-1/10)?(-b/e/e)?$", "tenure"),
    ],
    # Ohio State's career teaching track is its clinical/teaching/practice faculty (rule
    # 3335-7), which the payroll titles record as "- Clinical". Outside the health
    # colleges (TEACHING_EXCLUDED_UNITS) these are counted as the teaching track.
    # Lecturers are associated faculty on term appointments. "- Practice" titles sit
    # almost entirely in the health colleges and are not compared.
    "ohio-state-salaries": [
        rule(r"^" + R + r"professor - clinical$", "teaching"),
        rule(r"^senior lecturer$", "lecturer", "senior"),
        rule(r"^lecturer$", "lecturer", "base"),
        rule(r"^" + R + r"professor - practice$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    "unm-salary-book": [
        # The numeral is the degree class (I bachelor's, II master's, III terminal);
        # the rank is Lecturer, Senior Lecturer (5 years) or Principal Lecturer (11).
        rule(r"^principal lecturer (i|ii|iii)$", "lecturer", "principal"),
        rule(r"^senior lecturer (i|ii|iii)$", "lecturer", "senior"),
        rule(r"^lecturer (i|ii|iii)$", "lecturer", "base"),
        rule(r"^" + R + r"professor of practice$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    "asu-state-press": [
        rule(r"^" + R + r"teaching professor( multi-year)?$", "teaching"),
        rule(r"^senior instructor$", "lecturer", "senior"),
        rule(r"^instructor$", "lecturer", "base"),
        rule(r"^" + R + r"professor of practice$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    "iowa-salary-book": [
        rule(r"^" + R + r"professor of instruction( tenured)?$", "teaching"),
        rule(r"^" + R + r"teaching professor$", "teaching"),
        rule(r"^senior lecturer$", "lecturer", "senior"),
        rule(r"^(lecturer|instructor)$", "lecturer", "base"),
        rule(r"^" + R + r"professor of practice?$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # Oregon's title column is the academic rank. A plain professor rank counts as
    # tenure-line only with a tenured or tenure-track appointment (TENURE_STATUS).
    "oregon-personnel-list": [
        rule(r"^teaching " + R + r"professor$", "teaching"),
        rule(r"^senior (lecturer|instructor) (i|ii)$", "lecturer", "senior"),
        rule(r"^(lecturer|instructor)$", "lecturer", "base"),
        rule(r"^" + R + r"professor of practice$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # UW-Madison's professorial teaching track is the Teaching Professor series
    # (Teaching Assistant, Associate and full Professor; campus guidelines of April
    # 2020). Teaching Faculty I-IV are levels of a separate instructional title with no
    # stated professorial equivalent (IV adds oversight of other instructors), so like
    # lecturers elsewhere they are not compared.
    "wisconsin-wuu": [
        rule(r"^teaching " + R + r"professor$", "teaching"),
        rule(r"^lecturer$", "lecturer", "base"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    "massachusetts-cthru": [
        rule(r"^" + R + r"teaching professor$", "teaching"),
        rule(r"^senior lecturer( ii| iii)?( a)?( u of m)?$", "lecturer", "senior"),
        rule(r"^(associate |assoc )?lecturer( a)?,?( u of m)?$", "lecturer", "base"),
        rule(r"^" + R + r"professor( a)?( u of m)?$", "tenure"),
    ],
    "missouri-salary-report": [
        rule(r"^prof, ast teach$", "teaching", "assistant"),
        rule(r"^prof, asoc teach$", "teaching", "associate"),
        rule(r"^prof, teach$", "teaching", "full"),
        rule(r"^(lecturer|instructor)$", "lecturer", "base"),
        rule(r"^prof, ast/profl pract$", "practice", "assistant"),
        rule(r"^prof, asoc profl practice$", "practice", "associate"),
        rule(r"^prof, profl practice$", "practice", "full"),
        rule(r"^prof, ast$", "tenure", "assistant"),
        rule(r"^prof, asoc$", "tenure", "associate"),
        rule(r"^professor$", "tenure", "full"),
    ],
    # Maryland's lecturers are left out: the list has no FTE or part-time flag, and
    # half of its Lecturer rows are under $29,000, so they cannot be compared.
    "maryland-diamondback": [
        rule(r"^" + R + r"professor of the practice$", "practice"),
        rule(r"^" + R + r"professor( \((tenured|tenure track)\))?$", "tenure"),
    ],
    # Colorado State's teaching ranks are Instructor, Senior Instructor and Master
    # Instructor. Plain professor titles count as tenure-line only with a tenured or
    # tenure-track appointment type (TENURE_STATUS).
    "colorado-state-report": [
        rule(r"^master instructor$", "lecturer", "principal"),
        rule(r"^senior instructor$", "lecturer", "senior"),
        rule(r"^instructor$", "lecturer", "base"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    "clemson-salary-report": [
        rule(r"^principal lecturer$", "lecturer", "principal"),
        rule(r"^senior lecturer$", "lecturer", "senior"),
        rule(r"^lecturer$", "lecturer", "base"),
        rule(r"^" + R + r"professor of practice$", "practice"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # Florida's class titles do not separate senior lecturers or instructors.
    "florida-bog": [
        rule(r"^(lecturer|instructor)$", "lecturer", "base"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # UConn's teaching track is its "in Residence" professors: non-tenure-track
    # faculty with a standard seven-course load (College of Liberal Arts and Sciences
    # guidelines; faculty titles dictionary). Plain professor titles count as
    # tenure-line only for tenured and pending-tenure employees (TENURE_STATUS).
    "connecticut-open-payroll": [
        rule(r"^asst professor in res$", "teaching", "assistant"),
        rule(r"^assoc professor in res$", "teaching", "associate"),
        rule(r"^professor in residence$", "teaching", "full"),
        rule(r"^lecturer$", "lecturer", "base"),
        rule(r"^asst professor$", "tenure", "assistant"),
        rule(r"^assoc professor$", "tenure", "associate"),
        rule(r"^professor$", "tenure", "full"),
    ],
    # University System of Georgia policy 8.3.8 sets the ladder Lecturer, Senior
    # Lecturer, Principal Lecturer. Academic Professionals have mixed duties and are
    # not counted. The University of Georgia reports nearly all of its lecturers
    # under the plain title, so its senior lecturers cannot be told apart.
    "georgia-open": [
        rule(r"^principal lecturer$", "lecturer", "principal"),
        rule(r"^senior lecturer$", "lecturer", "senior"),
        rule(r"^lecturer$", "lecturer", "base"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # Both Kansas campuses have a Teaching Professor series (KU's Teaching Professor
    # Job Title Series Guidelines; K-State University Handbook C10 and C12.4), so
    # their lecturers and instructors are classified but not compared. K-State's
    # instructor ladder is Instructor, Advanced Instructor, Senior Instructor.
    "kansas-kanview": [
        rule(r"^" + R + r"teaching professor$", "teaching"),
        rule(r"^teaching " + R + r"professor$", "teaching"),
        rule(r"^senior instructor$", "lecturer", "principal"),
        rule(r"^(senior lecturer|advanced instructor)$", "lecturer", "senior"),
        rule(r"^(lecturer|multi-term lecturer|instructor)$", "lecturer", "base"),
        rule(r"^(senior |asst |assc )?professor of (the )?practice$", "practice", "full"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # Boise State's Teaching Faculty hold the titles Assistant Teaching Professor,
    # Associate Teaching Professor and Teaching Professor (policy 4730). Its lecturers
    # are paid at levels I to III (policy 4250) and are not compared.
    "idaho-transparent": [
        rule(r"^" + R + r"teaching professor$", "teaching"),
        rule(r"^lecturer (i|ii|iii|1|2|3)$", "lecturer", "base"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # Maine titles are free text: a rank, sometimes abbreviated, sometimes followed by
    # a field ("Professor of English", "Assoc Prof, Civil Engineering") or by "- AY".
    # Titles that add an administrative or coaching role are left out.
    "maine-ums": [
        rule(r"^(principal|prin\.|pr\.?) lecturer" + ME_TAIL, "lecturer", "principal"),
        rule(r"^(senior|sr\.) lecturer" + ME_TAIL, "lecturer", "senior"),
        rule(r"^lecturer" + ME_TAIL, "lecturer", "base"),
        rule(r"^" + R + r"prof(essor|\.)?" + ME_TAIL, "tenure"),
    ],
    # UNH lecturer faculty hold the ranks Lecturer, Senior Lecturer and Principal
    # Lecturer (UNH Lecturers United-AAUP agreement, article 13).
    "usnh-salary-book": [
        rule(r"^principal lecturer$", "lecturer", "principal"),
        rule(r"^sr lecturer$", "lecturer", "senior"),
        rule(r"^lecturer$", "lecturer", "base"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
    # UVM's full-time ladder is Lecturer then Senior Lecturer (full-time United
    # Academics agreement). Lecturer I-III and "Lecturer (Part-Time)" belong to the
    # part-time unit, and "(COM)" titles to the College of Medicine; none are counted.
    "uvm-base-pay": [
        rule(r"^senior lecturer$", "lecturer", "senior"),
        rule(r"^lecturer$", "lecturer", "base"),
        rule(r"^" + R + r"professor$", "tenure"),
    ],
}

# Sources that report all pay received in a year list part-time and part-year people
# with no flag. Rows under this amount are dropped on both tracks; it is below any
# full-time faculty salary at these campuses and matches the floor in Clemson's report.
GROSS_FLOOR = 30000

TENURE_STATUS = {"oregon-personnel-list": {"Indefinite Tenure", "Tenure Track"},
                 "wisconsin-wuu": {"Faculty"},
                 "connecticut-open-payroll": {"Tenured", "UConn Pending Tenure"},
                 "colorado-state-report": {"Tenured Faculty", "Tenure-Track Faculty"}}

# Units whose teaching-track titles are clinical practice, not classroom teaching.
TEACHING_EXCLUDED_UNITS = {"ohio-state-salaries": {
    "Medicine", "Dentistry", "Nursing", "Optometry", "Pharmacy", "Veterinary Medicine",
    "Veterinary Medical Center", "Public Health"}}


def classify(source, title):
    cleaned = re.sub(r"\s+", " ", title).strip()
    for pattern, track, rank in RULES[source]:
        match = pattern.match(cleaned)
        if match:
            if rank is None:
                found = (match.group("rank") or "").lower().rstrip(".")
                rank = RANK[found]
            return track, rank
    return None


def number(text):
    try:
        return float(text)
    except ValueError:
        return None


def ay_salary(row):
    """Return (9-month full-time equivalent, basis) or None if not usable."""
    salary, fte, months = number(row["salary"]), number(row["fte"]), number(row["months"])
    if not salary or salary <= 0:
        return None
    kind = row["salary_kind"]
    if kind == "rate_at_fte":
        if not fte or not months:
            return None  # zero-FTE rows are stipends and courtesy titles
        return salary / fte * 9 / max(months, 9), "exact"
    if kind == "rate_full_time":
        if not fte or not months:
            return None
        return salary * 9 / max(months, 9), "exact"
    if kind == "rate_at_fte_no_months":
        if not fte:
            return None
        return salary / fte, "rate"
    if kind == "rate_unknown_fte":
        if row["appt_class"] == "Part-time":
            return None
        return salary, "rate"
    if kind == "gross":
        if salary < GROSS_FLOOR:
            return None
        return salary, "gross"
    return salary, "earnings"


def main():
    best = {}  # one row per person and institution: the largest appointment
    anonymous = 0
    for path in sorted(PROCESSED.glob("*.csv")):
        if path.stem in ("faculty", "summary", "rank_comparison", "cs_comparison", "seniority") or path.stem.startswith("deeper_"):
            continue
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                found = classify(row["source"], row["title"])
                if not found:
                    continue
                allowed = TENURE_STATUS.get(row["source"])
                if found[0] == "tenure" and allowed and row["tenure_code"] not in allowed:
                    continue
                excluded = TEACHING_EXCLUDED_UNITS.get(row["source"], ())
                if found[0] == "teaching" and row["unit"] in excluded:
                    continue
                converted = ay_salary(row)
                if not converted:
                    continue
                record = dict(row, track=found[0], rank=found[1],
                              ay_salary=round(converted[0]), basis=converted[1])
                if row["name"]:
                    key = (row["institution"], row["name"])
                else:
                    anonymous += 1
                    key = (row["institution"], anonymous)
                weight = (number(row["fte"]) or 0, converted[0])
                if key not in best or weight > best[key][0]:
                    best[key] = (weight, record)

    records = [record for _, record in best.values()]
    records.sort(key=lambda r: (r["institution"], r["track"], r["rank"], -r["ay_salary"]))
    with (PROCESSED / "faculty.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)

    groups = defaultdict(list)
    for record in records:
        groups[(record["institution"], record["basis"], record["track"],
                record["rank"])].append(record["ay_salary"])
    with (PROCESSED / "summary.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["institution", "basis", "track", "rank", "n", "p25", "median", "p75"])
        for key in sorted(groups):
            values = sorted(groups[key])
            if len(values) >= 4:
                q1, q2, q3 = statistics.quantiles(values, n=4)
            else:
                q1 = q3 = ""
                q2 = statistics.median(values)
            writer.writerow([*key, len(values), *(round(q) if q != "" else "" for q in (q1, q2, q3))])
    print(f"{len(records)} faculty rows, {len(groups)} groups")


if __name__ == "__main__":
    main()

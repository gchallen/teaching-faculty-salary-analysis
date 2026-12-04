"""Parse the raw pilot sources into one table per source with a common schema.

Usage: .venv/bin/python -I scripts/normalize.py [source ...]
Sources: the keys of SOURCES at the bottom of this file (default: all)
Output: data/processed/<source>.csv

Common columns:
  source, institution, year, name, title, department, unit
  tenure_code, appt_class   source-specific codes, blank where absent
  fte                       appointment fraction, blank where absent
  months                    service basis in months, blank where absent
  salary                    dollars per year as the source reports it
  salary_kind               "rate_at_fte"  appointment salary at the listed FTE
                            "rate_full_time" annualized full-time rate
                            "rate_unknown_fte" annual rate, FTE not given
                            "earnings" regular pay actually received in the year
                            "gross" all pay received in the year, extras included
                            "rate_at_fte_no_months" as rate_at_fte, service basis
                              not given
"""

import csv
import io
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"

COLUMNS = [
    "source", "institution", "year", "name", "title", "department", "unit",
    "tenure_code", "appt_class", "fte", "months", "salary", "salary_kind",
]


def money(text: str) -> str:
    cleaned = re.sub(r"[$,\s]", "", text or "")
    return cleaned if re.fullmatch(r"-?\d+(\.\d+)?", cleaned) else ""


# Illinois -------------------------------------------------------------------

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
IL_MONTHS = {"AA": 9, "AB": 9, "BC": 9, "BD": 9, "AG": 10, "AH": 10, "BG": 10,
             "BH": 10, "AL": 12, "AM": 12, "BA": 12, "BB": 12, "PA": 12, "PB": 12}
IL_FILES = {
    "26-27-Gray-Book-Urbana.docx": "University of Illinois Urbana-Champaign",
    "26-27-Gray-Book-Chicago.docx": "University of Illinois Chicago",
}


def illinois():
    """One row per job. Salary is the 2026-27 ("proposed") amount at the listed FTE."""
    import docx

    for filename, institution in IL_FILES.items():
        document = docx.Document(RAW / "illinois-gray-book-2026-27" / filename)
        college = department = name = ""
        for row in document.element.body.iter(W + "tr"):
            cells = ["".join(t.text or "" for t in tc.iter(W + "t"))
                     for tc in row.findall(W + "tc")]
            if len(cells) != 8:
                continue
            first = cells[0]
            if first.strip() and not any(c.strip() for c in cells[1:]):
                if re.match(r"\s+\d+ - ", first):
                    department = first.strip()
                elif re.match(r"[A-Z0-9]{2} - ", first):
                    college, department = first.strip(), ""
                continue
            if first.startswith("Employee Total") or cells[1] == "Job Title":
                continue
            salary = money(cells[7])
            if not cells[7].strip().startswith("$") or not salary:
                continue  # index pages and other non-salary rows
            if first.strip():
                name = first.strip()
            yield {
                "source": "illinois-gray-book", "institution": institution,
                "year": "2026-27", "name": name, "title": cells[1].strip(),
                "department": department, "unit": college,
                "tenure_code": cells[2].strip(), "appt_class": cells[3].strip(),
                "fte": cells[5].strip(),
                "months": IL_MONTHS.get(cells[3].strip(), ""),
                "salary": salary, "salary_kind": "rate_at_fte",
            }


# Michigan -------------------------------------------------------------------

MI_CAMPUS = {"UM_ANN-ARBOR": "University of Michigan", "UM_DEARBORN":
             "University of Michigan-Dearborn", "UM_FLINT": "University of Michigan-Flint"}
MI_TITLE_X, MI_DEPT_X, MI_RATE_X = 266, 408, 560


def michigan():
    """One row per appointment. Salary is the annualized full-time rate."""
    import pdfplumber

    path = RAW / "michigan-salary-disclosure" / "salary_disclosure_2024.pdf"
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages[1:]:
            lines = defaultdict(list)
            for word in page.extract_words(keep_blank_chars=False):
                lines[round(word["top"] / 3)].append(word)
            for key in sorted(lines):
                words = sorted(lines[key], key=lambda w: w["x0"])
                if words[0]["text"] not in MI_CAMPUS:
                    continue
                tail = [w["text"] for w in words if w["x0"] >= MI_RATE_X]
                if len(tail) != 4:
                    print("michigan: unparsed line on page", page.page_number, file=sys.stderr)
                    continue

                def span(lo, hi):
                    return " ".join(w["text"] for w in words[1:] if lo <= w["x0"] < hi)

                months = re.match(r"(\d+)-Month", tail[1])
                yield {
                    "source": "michigan-salary-disclosure",
                    "institution": MI_CAMPUS[words[0]["text"]], "year": "2024-25",
                    "name": span(0, MI_TITLE_X), "title": span(MI_TITLE_X, MI_DEPT_X),
                    "department": span(MI_DEPT_X, MI_RATE_X), "unit": "",
                    "tenure_code": "", "appt_class": "", "fte": tail[2],
                    "months": months.group(1) if months else "",
                    "salary": money(tail[0]), "salary_kind": "rate_full_time",
                }


# Texas ----------------------------------------------------------------------

TX_KEEP = {
    "The University of Texas at Austin": "University of Texas at Austin",
    "Texas A&M": "Texas A&M University",
    "The University of Texas at Dallas": "University of Texas at Dallas",
    "University of Houston": "University of Houston",
    "Texas Tech": "Texas Tech University",
}


def texas():
    """In-scope institutions only. Base salary; full-time or part-time flag, no FTE."""
    path = RAW / "texas-college-salaries" / "TCS Export 05_25_2026.csv"
    with path.open(newline="", encoding="utf-8", errors="replace") as handle:
        for row in csv.DictReader(handle):
            if row["institution"] not in TX_KEEP:
                continue
            yield {
                "source": "texas-college-salaries",
                "institution": TX_KEEP[row["institution"]],
                "year": row["data_date"][-4:], "name": row["full_name"],
                "title": row["job_title"], "department": row["department"],
                "unit": "", "tenure_code": "", "appt_class": row["employment_time"],
                "fte": "", "months": "", "salary": money(row["salary"]),
                "salary_kind": "rate_unknown_fte",
            }


# UNC ------------------------------------------------------------------------

UNC_FILES = {
    "UNC-CH-2026-09-30.xlsx": "University of North Carolina at Chapel Hill",
    "NCSU-2026-09-30.xlsx": "North Carolina State University",
}


def unc():
    """Permanent employees. Annual base salary; FTE and service months are not given."""
    import openpyxl

    for filename, institution in UNC_FILES.items():
        book = openpyxl.load_workbook(RAW / "unc-system" / filename, read_only=True)
        rows = book.active.iter_rows(values_only=True)
        header = [str(h) for h in next(rows)]
        for values in rows:
            row = dict(zip(header, values))
            title = str(row["PRIMARY WORKING TITLE"] or "")
            yield {
                "source": "unc-salary-database", "institution": institution,
                "year": "2026", "name": f'{row["LAST NAME"]}, {row["FIRST NAME"]}',
                "title": title, "department": row["EMPLOYEE HOME DEPARTMENT"] or "",
                "unit": "", "tenure_code": "", "appt_class": row["JOB CATEGORY"] or "",
                "fte": "", "months": "",
                "salary": money(str(row["EMPLOYEE ANNUAL BASE SALARY"])),
                "salary_kind": "rate_unknown_fte",
            }


# California -----------------------------------------------------------------

def california():
    """No names or departments. Salary is regular pay received in calendar 2025."""
    path = RAW / "california-sco-uc" / "2025_UniversityOfCalifornia.zip"
    with zipfile.ZipFile(path) as archive:
        member = archive.namelist()[0]
        with archive.open(member) as raw:
            for row in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig")):
                yield {
                    "source": "california-sco", "institution": row["EmployerName"],
                    "year": row["Year"], "name": "", "title": row["Position"],
                    "department": "", "unit": "", "tenure_code": "",
                    "appt_class": "", "fte": "", "months": "",
                    "salary": money(row["RegularPay"]), "salary_kind": "earnings",
                }


# Ontario --------------------------------------------------------------------

ON_DEPARTMENT = re.compile(
    r"^(?:Assistant |Associate )?Professor(?:, Teaching(?: Stream)?)?(?: of |, )(.+)$", re.I)


def ontario():
    """Universities only. Salary paid in calendar 2025, in Canadian dollars, and only
    for people paid $100,000 or more. Department is read from the job title where the
    title carries one (mainly the University of Toronto)."""
    folder = RAW / "ontario-salary-disclosure"
    path = next(folder.glob("*.csv"))
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            if row["Sector"] != "Universities":
                continue
            title = re.sub(r"\s+", " ", row["Job Title"]).strip()
            match = ON_DEPARTMENT.match(title)
            department = match.group(1) if match else ""
            if department.lower().startswith("teaching"):
                department = ""  # "Assistant Professor, Teaching Stream" names no department
            department = re.sub(r"^(the )?(department|faculty|school|institute) (of|for) ", "",
                                department, flags=re.I)
            yield {
                "source": "ontario-salary-disclosure",
                "institution": row["Employer"].replace(" Of ", " of "),
                "year": row["Year"], "name": f'{row["Last Name"]}, {row["First Name"]}',
                "title": title, "department": department, "unit": "",
                "tenure_code": "", "appt_class": "", "fte": "", "months": "",
                "salary": money(row["Salary"]), "salary_kind": "earnings",
            }


# Ohio State -----------------------------------------------------------------

def ohio_state():
    """University positions paid a salary (not hourly, health system or athletics).
    Salary is the annual rate at the listed FTE as of 2026-09-30. A "(9M)" suffix on
    the job profile marks a nine-month appointment; it is moved to the months column."""
    import openpyxl

    path = RAW / "ohio-state" / "2026-Salaries-Combined.xlsx"
    rows = openpyxl.load_workbook(path, read_only=True)["Salaries"].iter_rows(values_only=True)
    header = [str(h) for h in next(rows)]
    for values in rows:
        row = dict(zip(header, values))
        if row["Position Group Based on Position"] != "University" or row["Pay Rate Type"] != "Salary":
            continue
        title = str(row["Job Profile"] or "")
        nine = title.endswith(" (9M)")
        unit, _, department = re.sub(r"^CC\d+ ", "", str(row["Cost Center"] or "")).partition(" | ")
        yield {
            "source": "ohio-state-salaries", "institution": "Ohio State University",
            "year": "2026", "name": f'{row["Preferred Last Name"]}, {row["Preferred First Name"]}',
            "title": title[:-5] if nine else title, "department": department or unit,
            "unit": unit, "tenure_code": "", "appt_class": "", "fte": row["FTE"],
            "months": 9 if nine else 12, "salary": money(str(row["Base Pay (Position)"])),
            "salary_kind": "rate_at_fte",
        }


# New Mexico -----------------------------------------------------------------

def new_mexico():
    """UNM salary book. Annual salary with an appointment percent; service months are
    not given. Rows below 100 percent are flagged part-time."""
    import json

    data = json.loads((RAW / "new-mexico" / "salary-book.json").read_text())["data"]
    for name, department, grade, title, job, percent, salary in data:
        yield {
            "source": "unm-salary-book", "institution": "University of New Mexico",
            "year": "2026", "name": name, "title": title, "department": department,
            "unit": "", "tenure_code": "", "fte": "", "months": "",
            "appt_class": "Full-time" if percent == "100" else "Part-time",
            "salary": money(salary), "salary_kind": "rate_unknown_fte",
        }


# Arizona State --------------------------------------------------------------

def arizona_state():
    """The State Press copy of ASU's 2025 salary list. Annual salary with an FTE
    percent; service months are not given. Rows below 100 percent are flagged part-time."""
    path = RAW / "arizona-state-press" / "2025.csv"
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            yield {
                "source": "asu-state-press", "institution": "Arizona State University",
                "year": row["Calendar Year"], "name": row["Full Name"],
                "title": row["Job Description"], "department": row["Department Description"],
                "unit": "", "tenure_code": "", "fte": "", "months": "",
                "appt_class": "Full-time" if row["FTE"].strip() == "100" else "Part-time",
                "salary": money(row["Salary"]), "salary_kind": "rate_unknown_fte",
            }


# Iowa -----------------------------------------------------------------------

IA_KEEP = {"UNIVERSITY OF IOWA": "University of Iowa",
           "IOWA STATE UNIVERSITY": "Iowa State University",
           "UNIVERSITY OF NORTHERN IOWA": "University of Northern Iowa"}


def iowa():
    """Regents universities, fiscal 2026. Salary is the base salary where it is an
    annual dollar figure; hourly rates, "$0" and "SEPARATED" are skipped. There is no
    academic department, FTE or service basis."""
    path = next((RAW / "iowa-salary-book").glob("*.zip"))
    with zipfile.ZipFile(path) as archive:
        with archive.open(archive.namelist()[0]) as raw:
            for row in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig")):
                if row["fiscal_year"] != "2026" or row["department_name"] not in IA_KEEP:
                    continue
                salary = money(row["employee_base_salary"])
                if not salary or float(salary) <= 0:
                    continue
                yield {
                    "source": "iowa-salary-book",
                    "institution": IA_KEEP[row["department_name"]], "year": "FY2026",
                    "name": row["employee_name"], "title": row["employee_position"],
                    "department": "", "unit": row["sub_organization_name"],
                    "tenure_code": "", "appt_class": "", "fte": "", "months": "",
                    "salary": salary, "salary_kind": "rate_unknown_fte",
                }


# Oregon ---------------------------------------------------------------------

OR_FIELDS = {
    "job_type": r"^JOB TYPE (.*?) ?JOB STATUS ?(.*)$",
    "home": r"^HOME DEPARTMENT (?:\d+ )?(.*?) ?APPT STATUS ?(.*)$",
    "rank": r"^RANK (.*?) ?RANK DATE",
    "title": r"^ACADEMIC TITLE (.*?) ?TERM OF SVC ?(.*)$",
    "pay": r"^PAY DEPARTMENT (?:\d+ )?(.*?) ?PRIMARY ACTIVITY",
    "rate": r"^ANNUAL SALARY RATE (\S+)",
    "percent": r"^APPT PERCENT ([\d.]+)%",
}


def oregon():
    """Unclassified personnel on 2025-11-01. One row per primary or secondary job that
    is not terminated. Salary is the full-time rate for the 9- or 12-month term. The
    title column holds the academic rank, and tenure_code the appointment status."""
    import pdfplumber

    path = RAW / "oregon" / "unclassified-2025-11-01.pdf"
    with pdfplumber.open(path) as pdf:
        lines = [line for page in pdf.pages[1:] for line in (page.extract_text() or "").split("\n")]
    record, previous = None, ""

    def finish(rec):
        if not rec or rec.get("job_type", ("",))[0] not in ("Primary", "Secondary"):
            return None
        if rec["job_type"][1] == "Terminated" or "rate" not in rec or "percent" not in rec:
            return None
        home, status = rec.get("home", ("", ""))
        department = home if rec["job_type"][0] == "Primary" else rec.get("pay", (home,))[0]
        return {
            "source": "oregon-personnel-list", "institution": "University of Oregon",
            "year": "2025-26", "name": rec["name"], "title": rec.get("rank", ("",))[0],
            "department": department, "unit": "", "tenure_code": status,
            "appt_class": rec["job_type"][0], "fte": float(rec["percent"][0]) / 100,
            "months": rec.get("title", ("", ""))[1], "salary": money(rec["rate"][0]),
            "salary_kind": "rate_full_time",
        }

    for line in lines:
        if line.startswith("JOB TYPE "):
            done = finish(record)
            if done:
                yield done
            record = {"name": previous}
        if record is not None:
            for key, pattern in OR_FIELDS.items():
                match = re.match(pattern, line)
                if match:
                    record[key] = match.groups()
        previous = line
    done = finish(record)
    if done:
        yield done


# Wisconsin ------------------------------------------------------------------

def wisconsin():
    """UW-Madison, September 2026, released under a records request and posted by the
    Wisconsin University Union. Salary is the annualized full-time rate for the 9- or
    12-month basis; hourly rows are skipped. tenure_code holds the employee category."""
    import openpyxl

    path = next((RAW / "wisconsin-wuu").glob("*.xlsx"))
    rows = openpyxl.load_workbook(path, read_only=True).active.iter_rows(values_only=True)
    header = [str(h) for h in next(rows)]
    for values in rows:
        row = dict(zip(header, values))
        basis = re.match(r"(\d+) Month", str(row["Compensation_Basis"]))
        if row["Pay_Rate_Type"] != "Salary" or not basis:
            continue
        yield {
            "source": "wisconsin-wuu", "institution": "University of Wisconsin-Madison",
            "year": "2026", "name": f'{row["Last_Name"]}, {row["First_Name"]}',
            "title": row["Title"], "department": row["Department"],
            "unit": row["Division"], "tenure_code": row["Employee_Category"],
            "appt_class": row["Employee_Contract_Type"] or "", "fte": row["FTE"],
            "months": basis.group(1), "salary": money(str(row["Annualized_Rate_Amount"])),
            "salary_kind": "rate_full_time",
        }


# Massachusetts --------------------------------------------------------------

MA_KEEP = {"U Mass Amherst": "University of Massachusetts Amherst",
           "U Mass Lowell": "University of Massachusetts Lowell",
           "U Mass Boston": "University of Massachusetts Boston",
           "U Mass Dartmouth": "University of Massachusetts Dartmouth"}


def massachusetts():
    """UMass campuses from the state payroll (CTHRU), 2025. Salary is the annual rate;
    there is no department, FTE or service basis, only a full- or part-time flag."""
    path = RAW / "massachusetts-cthru" / "ums-2025.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            campus = row["department_location_zip_code"]
            if campus not in MA_KEEP:
                continue
            yield {
                "source": "massachusetts-cthru", "institution": MA_KEEP[campus],
                "year": row["year"], "name": f'{row["name_last"]}, {row["name_first"]}',
                "title": row["position_title"], "department": "", "unit": "",
                "tenure_code": "", "fte": "", "months": "",
                "appt_class": "Full-time" if row["position_type"] == "Full Time Employee" else "Part-time",
                "salary": money(row["annual_rate"]), "salary_kind": "rate_unknown_fte",
            }


# Missouri -------------------------------------------------------------------

MO_CAMPUS = {"COLUM": "University of Missouri", "KCITY": "University of Missouri-Kansas City",
             "ROLLA": "Missouri University of Science and Technology",
             "STLOU": "University of Missouri-St. Louis"}
MO_UNIT_X, MO_DEPT_X, MO_TITLE_X, MO_RATE_X = 225, 270, 380, 500
MO_HOURLY_BELOW = 1000  # the rate column is an hourly rate for hourly staff


def missouri():
    """UM System 2025-26 salary report. Salary rate is annual for salaried staff; rows
    with an hourly rate are skipped. There is no FTE or service basis."""
    import pdfplumber

    path = next((RAW / "missouri").glob("*.pdf"))
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            lines = defaultdict(list)
            for word in page.extract_words():
                lines[round(word["top"] / 3)].append(word)
            for key in sorted(lines):
                words = sorted(lines[key], key=lambda w: w["x0"])
                unit = [w["text"] for w in words if MO_UNIT_X <= w["x0"] < MO_DEPT_X]
                if len(unit) != 1 or unit[0] not in MO_CAMPUS:
                    continue

                def span(lo, hi):
                    return " ".join(w["text"] for w in words if lo <= w["x0"] < hi)

                salary = money(span(MO_RATE_X, 10000))
                if not salary or float(salary) < MO_HOURLY_BELOW:
                    continue
                name = " ".join(w["text"] for w in words
                                if w["x0"] < MO_UNIT_X and not w["text"].startswith("$"))
                yield {
                    "source": "missouri-salary-report", "institution": MO_CAMPUS[unit[0]],
                    "year": "2025-26", "name": name, "title": span(MO_TITLE_X, MO_RATE_X),
                    "department": span(MO_DEPT_X, MO_TITLE_X), "unit": "",
                    "tenure_code": "", "appt_class": "", "fte": "", "months": "",
                    "salary": salary, "salary_kind": "rate_unknown_fte",
                }


# Maryland -------------------------------------------------------------------

def maryland():
    """The Diamondback's copy of the University of Maryland, College Park salary list
    for 2025. Base salary; no FTE or service basis."""
    import json

    data = json.loads((RAW / "maryland-diamondback" / "salary-2025.json").read_text())["data"]
    for row in data:
        yield {
            "source": "maryland-diamondback",
            "institution": "University of Maryland, College Park", "year": "2025",
            "name": row["Employee"], "title": row["Title"], "department": row["Department"],
            "unit": row["Division"], "tenure_code": "", "appt_class": row["Employee Type"],
            "fte": "", "months": "", "salary": money(row["Salary"]),
            "salary_kind": "rate_unknown_fte",
        }


# Colorado State -------------------------------------------------------------

def colorado_state():
    """CSU compensation report, extracted 2026-11-11. Annual salary is already scaled
    by FTE. Only a last name and first initial are given, so the department is added
    to the name to keep people apart. tenure_code holds the appointment type."""
    import openpyxl

    path = RAW / "colorado-state" / "CSU_Compensation_Report.xlsx"
    rows = openpyxl.load_workbook(path, read_only=True)["Data"].iter_rows(values_only=True)
    header = [str(h) for h in next(rows)]
    for values in rows:
        row = dict(zip(header, values))
        months = re.match(r"(\d+)-Month", str(row["Contract"]))
        yield {
            "source": "colorado-state-report", "institution": "Colorado State University",
            "year": "2026",
            "name": f'{row["Last Name"]}, {row["First Initial"]} ({row["Department"]})',
            "title": row["Job Profile"], "department": row["Department"],
            "unit": row["Unit Name"], "tenure_code": row["Appointment Type"],
            "appt_class": "", "fte": row["FTE"],
            "months": months.group(1) if months else "",
            "salary": money(str(row["Annual Salary"])), "salary_kind": "rate_at_fte",
        }


# Clemson --------------------------------------------------------------------

CLEMSON_SKIP = re.compile(r"part.?time|temporary|visiting|adjunct", re.I)
CLEMSON_FLOOR = 30000  # the report's own floor; lower base rates are part-time


def clemson():
    """Clemson FY2026 salary report (data from 2025-10-01), faculty class only. Salary
    is the base rate without supplements, for a 9- or 12-month salary type. There is
    no FTE, so the rate is treated as full-time; part-time, temporary and visiting
    working titles and base rates under the report's $30,000 floor are skipped. The
    title column is the state title."""
    import openpyxl

    path = RAW / "clemson" / "clemson-fy2026-salary-report-all-tabs.xlsx"
    sheet = openpyxl.load_workbook(path, read_only=True)["Initial Logic File"]
    rows = sheet.iter_rows(values_only=True)
    header = [str(h) for h in next(rows)]
    for values in rows:
        row = dict(zip(header, values))
        months = re.match(r"(\d+) month", str(row["Salary Type"]), re.I)
        base = row["Base_Rate"] or 0
        if (row["Employee_Class"] != "Faculty" or not months or base < CLEMSON_FLOOR
                or CLEMSON_SKIP.search(str(row["Clemson Title"]))):
            continue
        yield {
            "source": "clemson-salary-report", "institution": "Clemson University",
            "year": "FY2026", "name": row["Name"], "title": row["State Title"],
            "department": str(row["Department Name"]).strip(),
            "unit": row["Budget Center Name"], "tenure_code": "", "appt_class": "",
            "fte": 1, "months": months.group(1), "salary": money(str(base)),
            "salary_kind": "rate_full_time",
        }


# Florida --------------------------------------------------------------------

FL_NAMES = {
    "UF": "University of Florida", "FSU": "Florida State University",
    "USF": "University of South Florida", "UCF": "University of Central Florida",
    "FIU": "Florida International University", "FAU": "Florida Atlantic University",
    "UNF": "University of North Florida", "FGCU": "Florida Gulf Coast University",
    "FAMU": "Florida A&M University", "UWF": "University of West Florida",
    "NCF": "New College of Florida", "FPU": "Florida Polytechnic University",
}
FL_MEDICAL = "Health Or Medical Center"
FL_FULL_TIME = 0.75  # nine-month faculty are listed at 0.75 FTE at some universities


def florida():
    """State University System, Spring 2026. The export has one row per person, title
    and funding source; salaried rows are summed, and the salary is total compensation
    divided by total FTE. There is no department or service basis, so anyone paid in
    part from a health or medical center is dropped to keep clinical pay out."""
    path = RAW / "florida-bog" / "sus-salaries-spring-2026.csv"
    totals, medical = defaultdict(lambda: [0.0, 0.0]), set()
    with path.open(newline="", encoding="latin-1") as handle:
        next(handle)  # "Data in download is for Spring 2026"
        for row in csv.DictReader(handle):
            pay, fte = money(row["Annual Compensation"]), row["FTE"].strip()
            if row["Employment Type"] != "Salaried" or not pay or not fte:
                continue
            key = (row["University"], row["Name"], row["Class Title"])
            totals[key][0] += float(pay)
            totals[key][1] += float(fte)
            if row["Funding Source"] == FL_MEDICAL:
                medical.add(key)
    for (university, name, title), (pay, fte) in totals.items():
        if fte <= 0 or (university, name, title) in medical:
            continue
        yield {
            "source": "florida-bog", "institution": FL_NAMES.get(university, university),
            "year": "Spring 2026", "name": name, "title": title, "department": "",
            "unit": "", "tenure_code": "", "fte": round(fte, 3), "months": "",
            "appt_class": "Full-time" if fte >= FL_FULL_TIME else "Part-time",
            "salary": round(pay / min(fte, 1), 2), "salary_kind": "rate_unknown_fte",
        }


# Connecticut ----------------------------------------------------------------

def connecticut():
    """Open Payroll paychecks for the University of Connecticut, calendar 2026. One
    row per job: the most recent paycheck, which carries the annual rate, department,
    full- or part-time flag and employee class (tenured, pending tenure, durational).
    UConn Health is a separate agency and is not in the file."""
    import gzip

    path = RAW / "connecticut-open-payroll" / "checkbook-university-of-connecticut-2026.csv.gz"
    latest = {}
    with gzip.open(path, "rt", newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            job = row["emplid_empl_rcd"]
            if job not in latest or row["check_dt"] > latest[job]["check_dt"]:
                latest[job] = row
    for row in latest.values():
        yield {
            "source": "connecticut-open-payroll",
            "institution": "University of Connecticut", "year": row["calendar_year"],
            "name": f'{row["Last Name"]}, {row["First Name"]}',
            "title": row["job_cd_descr"], "department": row["department"], "unit": "",
            "tenure_code": row["ee_class_descr"],
            "appt_class": "Full-time" if row["full_part"] == "F" else "Part-time",
            "fte": "", "months": "", "salary": money(row["annual_rate"]),
            "salary_kind": "rate_unknown_fte",
        }


# Idaho ----------------------------------------------------------------------

ID_HOURS = 2080  # the state reports salaried faculty at an hourly rate


def idaho():
    """Transparent Idaho pay rates, December 2026. Boise State only: the University of
    Idaho reports its professors as "Regular Faculty" with no rank. Faculty pay is an
    hourly rate, shown here times 2,080 hours; service months are not given."""
    path = RAW / "idaho-transparent" / "The State of Idaho_Pay Rates_detail_export.csv"
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            if row["Agency"] != "BOISE STATE UNIVERSITY":
                continue
            rate = money(row["Pay Rate"])
            if rate and row["Pay Basis"] == "HOURLY":
                rate = f"{float(rate) * ID_HOURS:.2f}"
            yield {
                "source": "idaho-transparent", "institution": "Boise State University",
                "year": "2026", "name": row["Employee Name"], "title": row["Job Title"],
                "department": "", "unit": "", "tenure_code": "",
                "appt_class": "Full-time" if row["Full-time/Part-time"] == "FULL-TIME" else "Part-time",
                "fte": "", "months": "", "salary": rate,
                "salary_kind": "rate_unknown_fte",
            }


# Maine ----------------------------------------------------------------------

ME_MONTHS = {"AY": "9", "FY": "12"}


def maine():
    """University of Maine System regular employees, November 2026. Flagship campus
    only. Salary is annual base pay at the listed FTE; the faculty appointment column
    gives academic-year or fiscal-year service. Department is a code, not a name."""
    import openpyxl

    path = RAW / "maine-ums" / "Regular Employee Compensation Report November 2026.xlsx"
    sheet = openpyxl.load_workbook(path, read_only=True, data_only=True).active
    started = False
    for row in sheet.iter_rows(values_only=True):
        if not started:
            started = bool(row) and row[0] == "Campus"
            continue
        campus, name, department, title, salary, status, _, appointment, fte = row[:9]
        if campus != "UM" or not title:
            continue
        yield {
            "source": "maine-ums", "institution": "University of Maine",
            "year": "2026", "name": name, "title": title,
            "department": department or "", "unit": "", "tenure_code": "",
            "appt_class": status or "", "fte": fte if fte is not None else "",
            "months": ME_MONTHS.get(appointment, ""),
            "salary": money(str(salary)), "salary_kind": "rate_at_fte",
        }


# Georgia --------------------------------------------------------------------

GA_KEEP = {"UNIVERSITY OF GEORGIA": "University of Georgia",
           "GEORGIA INSTITUTE OF TECHNOLOGY": "Georgia Institute of Technology"}


def georgia():
    """Open Georgia, fiscal 2025. Salary is everything paid in the fiscal year (gross):
    part-year, part-time and summer pay are mixed in, with no FTE or department."""
    path = RAW / "georgia-open" / "SalaryTravelDataExport2025.zip"
    with zipfile.ZipFile(path) as archive:
        with archive.open(archive.namelist()[0]) as raw:
            reader = csv.DictReader(io.TextIOWrapper(raw, encoding="latin-1"))
            for row in reader:
                campus = row["ORGANIZATION"].strip("'")
                if campus not in GA_KEEP:
                    continue
                yield {
                    "source": "georgia-open", "institution": GA_KEEP[campus],
                    "year": row["FISCAL_YEAR"].strip("'"), "name": row["NAME"],
                    "title": row["TITLE"].strip("'"), "department": "", "unit": "",
                    "tenure_code": "", "appt_class": "", "fte": "", "months": "",
                    "salary": money(row["SALARY"].strip("'")), "salary_kind": "gross",
                }


# Kansas ---------------------------------------------------------------------

KS_KEEP = {"University of Kansas": "University of Kansas",
           "Kansas State University": "Kansas State University"}


def kansas():
    """KanView, fiscal 2026. Salary is total gross pay for the fiscal year, with no FTE
    or department. The University of Kansas Medical Center is a separate agency and is
    left out."""
    path = RAW / "kansas-kanview" / "EmployeeData_2026.csv"
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            if row["Agency_Name"] not in KS_KEEP:
                continue
            yield {
                "source": "kansas-kanview", "institution": KS_KEEP[row["Agency_Name"]],
                "year": row["Fiscal_Year"], "name": row["Employee_Name"],
                "title": row["Job_Title"], "department": "", "unit": "",
                "tenure_code": "", "appt_class": "", "fte": "", "months": "",
                "salary": money(row["Total_Gross_Pay"]), "salary_kind": "gross",
            }


# New Hampshire --------------------------------------------------------------

NH_LINE = re.compile(r"^(\S+) (.+?, \S+) (.+) (\d\.\d\d) \$([\d,]+\.\d\d)$")


def new_hampshire():
    """USNH salary book, base pay as of June 30, 2026. Base pay is shown at the listed
    FTE. No department and no service basis. Durham and Manchester rows only (UNH)."""
    import pdfplumber

    path = RAW / "usnh-salary-book" / "usnh-salary-book-2026.pdf"
    with pdfplumber.open(path) as book:
        for page in book.pages:
            for line in (page.extract_text() or "").splitlines():
                match = NH_LINE.match(line)
                if not match or match.group(1) != "UNH":
                    continue
                yield {
                    "source": "usnh-salary-book",
                    "institution": "University of New Hampshire", "year": "2026",
                    "name": match.group(2), "title": match.group(3), "department": "",
                    "unit": "", "tenure_code": "", "appt_class": "",
                    "fte": match.group(4), "months": "",
                    "salary": money(match.group(5)), "salary_kind": "rate_at_fte_no_months",
                }


# Vermont --------------------------------------------------------------------

VT_LINE = re.compile(r"^(\S.*?,\S.*?) (.+) \$([\d,]+)$")
VT_COMMON = 3  # a title seen this often is taken as a real title


def vermont():
    """UVM list of base pay, November 2025. Base pay already reflects FTE and
    appointment length, neither of which is shown. No department."""
    import pdfplumber

    rows = []
    path = RAW / "uvm-base-pay" / "Final-FY26-Base-Pay.pdf"
    with pdfplumber.open(path) as book:
        for page in book.pages:
            for line in (page.extract_text() or "").splitlines():
                match = VT_LINE.match(line)
                if match:
                    rows.append(list(match.groups()))
    # A middle name is read as the start of the title. Where a title is rare, move
    # leading words to the name until the rest is a title that is common.
    seen = defaultdict(int)
    for _, title, _ in rows:
        seen[title] += 1
    for name, title, pay in rows:
        words = title.split()
        for cut in range(1, len(words) if seen[title] < VT_COMMON else 0):
            rest = " ".join(words[cut:])
            if seen[rest] >= VT_COMMON:
                name, title = name + " " + " ".join(words[:cut]), rest
                break
        yield {
            "source": "uvm-base-pay", "institution": "University of Vermont",
            "year": "2025", "name": name, "title": title, "department": "", "unit": "",
            "tenure_code": "", "appt_class": "", "fte": "", "months": "",
            "salary": money(pay), "salary_kind": "rate_unknown_fte",
        }


SOURCES = {"illinois": illinois, "michigan": michigan, "texas": texas,
           "unc": unc, "california": california, "ontario": ontario,
           "ohio_state": ohio_state, "new_mexico": new_mexico,
           "arizona_state": arizona_state, "iowa": iowa, "oregon": oregon,
           "wisconsin": wisconsin, "massachusetts": massachusetts,
           "missouri": missouri, "maryland": maryland,
           "colorado_state": colorado_state, "clemson": clemson, "florida": florida,
           "connecticut": connecticut, "georgia": georgia, "idaho": idaho, "maine": maine, "kansas": kansas, "new_hampshire": new_hampshire,
           "vermont": vermont}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for key in sys.argv[1:] or SOURCES:
        count = 0
        with (OUT / f"{key}.csv").open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=COLUMNS)
            writer.writeheader()
            for record in SOURCES[key]():
                writer.writerow(record)
                count += 1
        print(f"{key}: {count} rows")


if __name__ == "__main__":
    main()

# Sources and Methods

This appendix describes the data and calculations behind the comparison of teaching-track and tenure-line faculty pay at public universities. Every figure is computed from individual salary records that the universities or their governments publish. The published results are aggregates only: no names or individual salaries, and no comparison with fewer than five people on either side.

## Sources

All files were retrieved on November 16 and 17, 2026. Each source is the most recent year available on that date; nothing here is a comparison over time.

| Campuses | Publisher | Period | Pay figure | Department given |
|---|---|---|---|---|
| Illinois Urbana-Champaign, Illinois Chicago | [University of Illinois Board of Trustees (the Gray Book)](https://www.trustees.uillinois.edu/trustees/resources/26-27-Gray-Book-Chicago.docx) | 2026-27 appointments | Full-time base rate, with FTE and service months | Yes |
| Michigan (Ann Arbor, Dearborn, Flint) | [University of Michigan Office of Budget and Planning](https://obp.umich.edu/wp-content/uploads/pubdata/mandatoryreports/salary_disclosure_2024.pdf) | Appointments on November 1, 2024 | Full-time base rate, with FTE and service months | Yes |
| Ohio State | [Ohio State University Human Resources](https://apps.hr.osu.edu/public/documents/salaries/2026-Salaries-Combined.xlsx) | Salaries on September 30, 2026 | Base rate, with FTE and service months | Yes |
| Oregon | [University of Oregon Institutional Research](https://uoregon.sharepoint.com/:b:/s/UOInstitutionalResearchPublicMaterials/IQBNH2t_wE6dR4LPEpxgTIF2AdBkoxxg9XxSdncj8BOnl5M) | Employees on November 1, 2025 | Full-time base rate, with FTE and service months | Yes |
| Wisconsin-Madison | [Wisconsin University Union, posting records released by the university](https://drive.google.com/drive/folders/1kpRy_g0RB04DE2HWsEGa7aareKl6vdIj) | September 2026 | Full-time base rate, with FTE and service months | Yes |
| Colorado State | [Colorado State University Institutional Research](https://www.ir.colostate.edu/wp-content/uploads/sites/21/2023/07/CSU_Compensation_Report.xlsx) | Extract of November 11, 2026 | Base rate, with FTE and service months | Yes |
| Clemson | [Clemson University (Clemson OPEN)](https://open.clemson.edu/salary/52/) | Fiscal 2026, data from October 1, 2025 | Base rate without supplements, with service months; no FTE | Yes |
| UT Austin, UT Dallas, Texas A&M, Texas Tech, Houston | [Texas College Salaries, a volunteer site built from public information requests](https://drive.google.com/drive/folders/1RHnj46y3B5X8T4siwudKJOBmuJYDAMRF) | 2025 or 2026, by campus | Annual rate; part-time rows flagged | Yes |
| UNC-Chapel Hill, NC State | [UNC System Office salary database](https://uncdm.northcarolina.edu/salaries/index.php) | Snapshot of September 30, 2026 | Annual rate; part-time rows flagged | Yes |
| New Mexico | [University of New Mexico Sunshine Portal](https://sunshine.unm.edu/cache/salary-book.json) | Updated November 6, 2026 | Annual rate; part-time rows flagged | Yes |
| Arizona State | [The State Press, from university records](https://raw.githubusercontent.com/TheStatePress/SalaryList/HEAD/data-csv/2025.csv) | Calendar 2025 | Annual rate; part-time rows flagged | Yes |
| Missouri (Columbia, Kansas City, St. Louis, Science and Technology) | [University of Missouri System](https://mospace.umsystem.edu/handle/10355/43679) | 2025-26 | Annual rate; hourly rows dropped | Yes |
| Toronto, York, Waterloo, St. Jerome's | [Government of Ontario, Public Sector Salary Disclosure](https://www.ontario.ca/public-sector-salary-disclosure/2025/all-sectors-and-seconded-employees/) | Calendar 2025 | Pay received in the year, for people paid $100,000 CAD or more | Toronto only |
| Nine University of California campuses | [California State Controller](https://gcc.sco.ca.gov/Reports/RawExport.aspx) | Calendar 2025 | Regular pay received in the year; no names | No |
| Iowa, Iowa State, Northern Iowa | [State of Iowa salary book](https://idh-be.iowa.gov/api/v1/datasets/1001/rows.csv) | Fiscal 2026 | Annual rate | No |
| UMass Amherst, Boston, Dartmouth, Lowell | [Massachusetts Comptroller (CTHRU)](https://cthru.data.socrata.com/resource/9ttk-7vz6.csv) | Calendar 2025 | Annual rate; part-time rows flagged | No |
| Eleven Florida state universities | [Florida Board of Governors](https://prod.flbog.net/ords/f?p=140:1::::::) | Spring 2026 | Annual rate, with FTE; no service months | No |
| Connecticut | [Connecticut Office of the State Comptroller (Open Payroll)](https://openpayroll.ct.gov/) | Paychecks of calendar 2026 through October 16 | Annual rate; part-time rows flagged | Yes |
| Maine | [University of Maine System](https://www.maine.edu/human-resources/reports/) | November 2026 | Base rate, with FTE and service months | Yes, as a code |
| New Hampshire | [University System of New Hampshire](https://www.usnh.edu/sites/default/files/media/2026-07/usnh-salary-book-2026.pdf) | June 30, 2026 | Base rate, with FTE; no service months | No |
| Vermont | [University of Vermont](https://www.uvm.edu/d10-files/documents/2025-11/Final-FY26-Base-Pay.pdf) | November 1, 2025 | Base pay as paid: FTE and service months already applied and not shown | No |
| Boise State | [Idaho State Controller (Transparent Idaho)](https://transparent.idaho.gov/workforce-salary) | Loaded December 4, 2026 | Hourly rate, shown times 2,080 hours; part-time rows flagged | No |
| Georgia Tech, Georgia | [Georgia Department of Audits and Accounts (Open Georgia)](https://open.ga.gov/download.html) | Fiscal 2025 | **Gross pay:** everything paid in the year | No |
| Kansas, Kansas State | [Kansas Department of Administration (KanView)](https://kanview.ks.gov/DataDownload.aspx) | Fiscal 2026 | **Gross pay:** everything paid in the year | No |

The records cover 63 campuses. Twenty-five of them give each person's department and have at least 20 teaching-track faculty who can be matched to colleagues in the same department; the within-department results rest on those 25 (24 in the United States, plus Toronto), and on 6,491 matched teaching-track faculty.

Nine campuses were added on December 4, 2026 from sources that are weaker in one of two ways, and each is marked in the results by its `salary_basis`. Seven have no department (New Hampshire, Vermont, Boise State and the four below), so they appear in the campus-wide table only. Four report gross pay in place of a salary rate (Georgia Tech, Georgia, Kansas, Kansas State): see "Making Salaries Comparable".

Three of the sources (Texas College Salaries, The State Press and the Wisconsin University Union) are student newspapers or volunteer projects republishing records the university released. They were used because the university does not post the file itself.

## Who Is Counted

Each source has its own list of titles, written out by hand in `scripts/classify.py`. Titles are matched exactly, not by keyword.

- **Tenure-line:** Assistant Professor, Associate Professor and Professor, with no modifier. At Oregon, Wisconsin and Colorado State the source also gives appointment status, and a plain professor title counts only with a tenured or tenure-track status.
- **Teaching track:** the campus's professorial teaching titles, whatever it calls them: Teaching Assistant, Associate and full Professor; Professor of Instruction; Instructional Professor; Professor of Teaching (University of California); Professor, Teaching Stream (Ontario).
- **Lecturers:** counted as the teaching track only at campuses that have no professorial teaching titles (see the next section).
- **Left out everywhere:** clinical, research, visiting, adjunct, emeritus, professor-of-practice, named-chair and administrative titles, and anyone flagged as part-time where the source says so.

A person with more than one appointment is counted once, at their largest appointment.

## Matching Ranks

Teaching-track faculty are compared with tenure-line faculty at the equivalent rank: assistant with assistant, associate with associate, full with full.

Where a campus has only a lecturer ladder, Lecturer (or Instructor) is compared with Assistant Professor and Senior Lecturer with Associate Professor. Where the ladder has a third rung (Principal Lecturer at Clemson and New Mexico, Master Instructor at Colorado State), that rung is also compared with Associate Professor. This is the generous choice: comparing the third rung with full Professor would lower those campuses' ratios by two to four points.

Each lecturer ladder was checked against the campus's own policy documents, which led to these campus-specific decisions:

| Campus | Decision | Basis |
|---|---|---|
| Ohio State | The teaching track is the faculty titled "Professor - Clinical" outside the health colleges. Lecturers are not compared. | University rule 3335-7 defines clinical, teaching and practice faculty as the career non-tenure track; lecturers are term "associated faculty". Payroll records all three under the clinical title. |
| Wisconsin-Madison | The teaching track is the Teaching Professor series only. Teaching Faculty I through IV are not compared. | Campus guidelines of April 2020 define the Teaching Professor series as the career track; Teaching Faculty levels have no stated professorial equivalent. |
| Michigan | Lecturer I and III are the base rank; Lecturer II and IV the senior rank. | Under the lecturers' contract, I and II teach only and III and IV add service; a major review promotes I to II and III to IV. |
| New Mexico | Rank is Lecturer, Senior Lecturer or Principal Lecturer. The numeral in the title is ignored. | The numeral records the degree held, not seniority (Faculty Handbook B3.3). |
| Connecticut | The teaching track is the "in Residence" professors. Plain professor titles count as tenure-line only for tenured and pending-tenure employees. | In-residence faculty are non-tenure-track with a standard seven-course load (College of Liberal Arts and Sciences guidelines; the university's faculty titles dictionary). Checked December 4, 2026. |
| Boise State | The teaching track is the Teaching Professor series. Lecturers I to III are not compared. | Policy 4730 defines Assistant Teaching Professor, Associate Teaching Professor and Teaching Professor; policy 4250 sets lecturer pay levels. Checked December 4, 2026. |
| Kansas, Kansas State | The teaching track is the Teaching Professor series on both campuses. Lecturers and instructors are not compared. | KU's Teaching Professor Job Title Series Guidelines; K-State University Handbook C10 and C12.4. Read through search results on December 4, 2026, not in full. |
| Georgia Tech, Georgia | Rank is Lecturer, Senior Lecturer or Principal Lecturer. Academic Professionals are not counted. Georgia's file puts nearly all its lecturers under the plain title, so its senior lecturers are compared as Lecturers. | Board of Regents policy 8.3.8, as cited by campus policies. Read through search results on December 4, 2026, not in full. |
| New Hampshire | Rank is Lecturer, Senior Lecturer or Principal Lecturer. | UNH Lecturers United-AAUP agreement, article 13, and the provost's lecturer promotion policy of September 2025. Read through search results on December 4, 2026, not in full. |
| Vermont | Rank is Lecturer or Senior Lecturer. Lecturer I to III, part-time lecturers and College of Medicine titles are not counted. | Full-time and part-time United Academics agreements. Read through search results on December 4, 2026, not in full. |
| Maine | Rank is Lecturer, Senior Lecturer or Principal Lecturer, read from free-text titles. | The titles themselves and the university's promotion announcements. The faculty agreement's article on lecturer promotion was not read. |
| Texas Tech | Lecturers and Senior Lecturers are the teaching track. Professors of Practice are not compared. | Full Professors of Practice there earn more than full Professors, which suggests senior practitioners. |

## Making Salaries Comparable

All salaries are converted to a nine-month, full-time base rate where the source allows it.

- **Exact** (Illinois, Michigan, Ohio State, Oregon, Wisconsin, Colorado State, Clemson, Maine): the source gives the full-time rate and the months of service, so twelve-month salaries are scaled by 9/12. Clemson gives no FTE; rates under its own $30,000 reporting floor and part-time working titles are dropped.
- **Rate** (Texas, North Carolina, New Mexico, Arizona State, Iowa, Missouri, Massachusetts, Florida, Connecticut, New Hampshire, Vermont, Boise State): the source gives an annual rate but not the months of service. Twelve-month appointments cannot be scaled, which overstates the pay of whoever holds them. Part-time rows are dropped where flagged. New Hampshire's rates are divided by the listed FTE. Vermont's are used as published, so a part-time appointment there counts at its reduced pay. Boise State's hourly rates are multiplied by 2,080 hours.
- **Earnings** (California, Ontario): the source gives pay received in the calendar year. Ontario lists only people paid $100,000 CAD or more, which removes the lowest-paid on both tracks.
- **Gross** (Georgia Tech, Georgia, Kansas, Kansas State): the source gives everything paid in the fiscal year, including summer salary, overloads and stipends, with no FTE and no flag for part-time or part-year employment. Rows under $30,000 are dropped on both tracks as part-time or part-year. This is the weakest basis: summer and extra pay go mostly to tenure-line faculty, so these ratios run lower than a base-pay ratio would, and anyone hired or leaving mid-year is understated.

Ratios are computed inside one campus, so differences between sources in what "salary" means affect both tracks alike. Dollar figures should not be compared across the four groups.

## Measures

**Pay ratio.** Campus-wide, each teaching-track member's salary is divided by the median tenure-line salary at the equivalent rank on their campus, and the ratio reported is the median of those. Within department, the divisor is the median tenure-line salary at the equivalent rank in the same department, which needs at least two such colleagues. The within-department ratio removes differences in field mix, such as teaching faculty being concentrated in lower-paid fields.

**Range of ratios.** For each campus the 10th, 25th, 75th and 90th percentiles of the individual within-department ratios are reported alongside the median, to show how far the whole teaching track sits from its colleagues and not only its middle.

**Pooled figures.** Results pooled across campuses (by rank, by field, pay spread) cover the 24 United States campuses. Toronto is reported on its own.

**Share paid below every colleague.** The share of teaching-track faculty whose salary is lower than that of the lowest-paid tenure-line colleague of the equivalent rank in their department, in departments with at least three such colleagues.

**Research multiplier.** The implied pay for an hour of research relative to an hour of teaching. It assumes that a teaching-track salary pays entirely for teaching and that a tenure-line professor splits their time evenly between teaching and research. Half the professor's time is then priced at the teaching rate and the rest of their salary pays for research, giving 2 / ratio - 1. The even split is an assumption, not a measurement. If professors spend less than half their time teaching, the multiplier is somewhat lower (it approaches 1 / ratio). Service is ignored, as both tracks do it.

**Cost of closing the gap.** The cost of raising each teaching-track member to 80, 90 or 100 percent of the same-rank tenure-line median in their department (the campus-wide median where the department has too few colleagues). It is reported in dollars and as a share of the combined nine-month base pay of the teaching-track and tenure-line faculty in the comparison. That base is narrower than a campus's instructional budget, and the figures exclude benefits.

**Pay spread.** The average pay difference between two same-rank colleagues in a department, as a share of their average pay (twice the Gini coefficient, with the small-sample correction). It is computed for each track in departments with at least five people on each, and summarized as the median across departments.

**Pay ranges by rank.** To put all ranks on one scale without comparing dollars across campuses, each person's pay is divided by the median pay of the tenure-line assistant professors in their own department (at least two). The 10th, 25th, 50th, 75th and 90th percentiles of those multiples are reported for each rank on each track, pooled over the United States campuses with professorial teaching titles.

**Fields.** Departments are grouped into twelve broad fields by keywords in the department name. The assignment is approximate, and about one teaching-track member in nine falls into "other".

**Seniority.** Two sources report time in position: Clemson gives years in the current position and Oregon the date the current job started. For those campuses the campus-wide ratio is recomputed inside bands of years. The gap is present in every band and does not shrink with experience, so differences in seniority do not explain it.

## Limitations

- **Base pay only**, except at the four gross-pay campuses. Summer salary from grants, endowed-chair supplements and administrative stipends are not included. Most of these go to tenure-line faculty, so total pay gaps are larger than the ones reported.
- **Gross-pay campuses are a rougher comparison.** Georgia Tech, Georgia, Kansas and Kansas State mix base pay with everything else and cannot separate part-time or part-year people except by the $30,000 floor. At Georgia Tech more than half of the rows titled Lecturer fall under the floor. Read these four as approximate.
- **Workload is not observed.** The records say nothing about courses taught or hours worked.
- **Title matching is imperfect.** Universities name teaching positions differently, and some record teaching faculty under titles shared with other roles. Campuses where the tracks could not be told apart were left out: British Columbia (no titles published), McMaster and Virginia Commonwealth (teaching faculty hold plain professor titles), Maryland's lecturers (no FTE), Florida State (no lecturer title), the University of Idaho (professors recorded as "Regular Faculty" with no rank), Indiana and Purdue (the state report gives only a job category such as "Faculty") and the California State University campuses (lecturers are mostly part-time, with no FTE).
- **Years in rank are not controlled** outside the two campuses that report them.
- **Florida is not comparable with the rest.** Its lecturer ranks are not separated, service months are not given, and the University of Florida's tenure-line figures include medical faculty. Florida appears only in the campus-wide table.
- **Medical schools.** Clinical titles are excluded, but tenure-line faculty in medical and health departments are included where a campus has them. They affect campus-wide ratios more than within-department ones.
- **Michigan's file is a year older** than the others (November 2024).
- **These are public universities that publish individual salaries.** They are not a random sample, and private universities are absent.

## Reproducing the Results

The publisher, address, retrieval date and checksum of every raw file are in `data/sources.csv`. The repository holds most files published by governments and universities as downloaded. The rest, including those from the five student newspapers and volunteer projects, are not redistributed; `scripts/fetch.py` downloads them from their publishers and checks them against the recorded checksums. `data/README.md` credits every source and says which is which. The scripts then run in this order:

1. `scripts/normalize.py` reads each raw file into a common table.
2. `scripts/classify.py` applies the title rules and converts salaries.
3. `scripts/compare.py` computes the campus-wide and within-department ratios.
4. `scripts/cs.py` repeats the comparison for computer science departments.
5. `scripts/deeper.py` computes the field, rank, cost, multiplier and spread results.
6. `scripts/seniority.py` runs the Clemson and Oregon check.
7. `scripts/export.py` writes the aggregate tables in `data/export/`.

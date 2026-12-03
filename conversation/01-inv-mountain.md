# Source Inventory: Mountain West

> This is a rendering of a working conversation, not a statement of results. Figures quoted along the way were often revised later, sometimes because a title mapping turned out to be wrong. The figures in `data/export/` and the account in `data/export/sources-and-methods.md` are the ones to rely on.

## 2026-11-16

**Message from the main session:**

You are surveying where individual-level employee salary data is publicly available for US public universities. The eventual goal is to compare pay of teaching-focused faculty across institutions, so what matters is whether a source lists individuals with title, department, and salary, and how easily the whole dataset can be obtained (bulk download beats a search form, which beats a PDF, which beats filing a records request).

First read inventory/README.md. It defines the output format and the rules; follow it exactly.

Your region: CO, UT, AZ, NM, NV, WY, MT, ID.
Institutions: University of Colorado Boulder; Colorado State; Colorado School of Mines; University of Utah; Utah State; University of Arizona; Arizona State; University of New Mexico; New Mexico State; UNLV; University of Nevada Reno; University of Wyoming; University of Montana; Montana State; University of Idaho; Boise State.

For each state, find the state-level route first (transparency portal, comptroller payroll database, system-wide salary book), check whether it actually includes university employees, then check each institution for its own publication and for news or third-party databases (student newspapers in this region sometimes publish the full salary database obtained by records request; include those and note how old they are).

Use web search and fetch the actual pages. Do not rely on memory for whether a source exists or is current.

Write your results to inventory/mountain.json (valid JSON, matching the README). Write only that file. Then reply with a short summary: per state, one line with the best access level and the main source, plus anything you could not verify and any institution where you found nothing.

- Read `inventory/README.md`
- Searched the web: University of Colorado employee salary database download cu.edu
- Searched the web: Colorado State University employee salaries database Collegian OR library salary book
- Searched the web: transparent.utah.gov employee compensation University of Utah Utah State University higher education
- Searched the web: Arizona university salary database 2026 University of Arizona Arizona State employees State Press OR Daily Wildcat OR Daily Star
- Searched the web: UNM salary book sunshine portal University of New Mexico employee salaries
- Searched the web: Transparent Nevada NSHE salaries UNLV UNR employee pay download
- Searched the web: University of Wyoming employee salaries list by name budget office salary data
- Searched the web: Montana University System employee salaries database University of Montana Montana State transparency.mt.gov
- Searched the web: Transparent Idaho state controller employee pay Boise State University of Idaho salaries download
- Fetched https://www.cu.edu/budget/cu-salary-database
- Fetched https://old.transparent.utah.gov/entity_comp.php
- Fetched https://azluminaria.org/2025/11/21/university-of-arizona-searchable-salary-database-for-2023-2024/
- Fetched https://sunshine.unm.edu/
- Fetched https://transparentnevada.com/salaries/2024/university-nevada-las-vegas/
- Fetched https://guides.lib.montana.edu/salaries
- Fetched https://transparent.idaho.gov/
- Fetched https://www.openthebooks.com/wyoming-state-employees/
- Ran a shell command
- Fetched https://transparentnevada.com/salaries/university-nevada-reno/
- Fetched http://employeepay.mt.gov/
- Fetched https://www.montana.edu/data/facultystaff/salaryinfo.html
- Searched the web: Colorado State University salary data employees by name "salary" lib.colostate.edu OR coloradoan database 2025
- Searched the web: Arizona State University employee salary database by name State Press 2025 OR 2026
- Searched the web: New Mexico State University employee salaries list by name NMSU salary book OR "salary report" sunshine
- Searched the web: University of Wyoming salaries database WyoFile OR "Branding Iron" OR "Laramie Boomerang" employee salary list download
- Searched the web: University of Montana employee salaries database by name Montana Kaimin OR Missoulian salary database
- Searched the web: Colorado School of Mines employee salaries by name database public records
- Ran a shell command
- Fetched https://www.uwyo.edu/budget-finance/budget-and-institutional-planning/budget-office/operating-budget/budget-and-salary-archive.html
- Fetched https://www.umt.edu/human-resources/payroll/
- Fetched https://www.colorado.edu/hr/compensation-archive
- Fetched https://askalibrarian.asu.edu/faq/268746
- Fetched https://nmsu.libanswers.com/circ/faq/43915
- Fetched https://coloradofoic.org/news/heres-why-the-coloradoan-published-a-database-of-colorado-state-university-salaries/
- Fetched https://transparent.utah.gov/
- Ran a shell command
- Searched the web: umt.edu human-resources "wages" pdf faculty admin contract professionals classified employees fy26 wages
- Searched the web: statepress.com ASU salary database update 2025 salaries
- Searched the web: NSHE employee salary report by name Nevada System of Higher Education "salary" public records UNLV faculty salaries list 2025
- Searched the web: Utah State University OR "University of Utah" employee salaries "Utah's Right" OR "utahsright" salary database
- Searched the web: Coloradoan Data Central Colorado State University salaries database search
- Searched the web: Colorado transparency online project TOPS state employee salaries higher education institutions included?
- Searched the web: Idaho Ed News higher education salaries database Boise State University of Idaho employees 2026
- Ran a shell command
- Ran a shell command
- Loaded the `claude-in-chrome` skill
- Browser: tabs context
- Browser: opened https://transparent.utah.gov/entities/compensation-downloader
- Browser: get page text
- Browser: find
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: read page
- Browser: computer
- Browser: computer
- Browser: find
- Fetched https://old.transparent.utah.gov/help.php
- Browser: opened https://transparent.idaho.gov/workforce-salary
- Browser: get page text
- Browser: computer
- Fetched https://old.transparent.utah.gov/database_schema.php
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: tabs context
- Browser: computer
- Browser: computer
- Browser: get page text
- Browser: tabs close
- Browser: opened https://employeepay.mt.gov/
- Browser: computer
- Browser: computer

### Claude

Check the Department dropdown for university entries.

- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: opened https://www.cu.edu/budget/cu-salary-database
- Browser: computer
- Browser: find
- Browser: tabs context
- Browser: computer
- Browser: find


One test search with Boulder campus.

- Browser: computer
- Browser: computer
- Browser: computer
- Browser: read network requests
- Browser: find
- Browser: computer
- Browser: computer
- Fetched https://www.statepress.com/article/2025/11/salary-database-2024
- Fetched https://transparentnevada.com/salaries/university-nevada-las-vegas/
- Fetched https://www.uwyo.edu/budget-finance/_files/budget-and-institutional-planning/docs/budget/alpha-book-online-fy24.pdf
- Fetched https://www.umt.edu/human-resources/forms-docs/faculty-admin-contract-professionals-fy24-wages.pdf
- Searched the web: University of Wyoming "salary information" departmental listing FY2026 OR FY2025 alpha book salaried employees
- Searched the web: Rocky Mountain Collegian CSU salary database employees salaries searchable
- Searched the web: University of Idaho OR "Boise State" salary book employees by name budget office "salary" published annual listing
- Searched the web: Arizona Daily Star University of Arizona salary database 2025 OR 2026 searchable employees
- Ran a shell command
- Fetched https://www.uwyo.edu/budget-finance/budget-and-institutional-planning/budget-office/operating-budget/final-board-approved-fy2027-operating-budget.html
- Fetched https://uwyo.libanswers.com/faq/88118
- Fetched https://www.umt.edu/human-resources/payroll/faculty-admin-contract-professionals-fy25-wages.pdf
- Fetched https://www.coloradovirtuallibrary.org/?p=2519
- Fetched https://coloradofoic.org/news/csu-denies-newspapers-request-for-digital-copy-of-salary-report/
- Fetched https://www.openthebooks.com/colorado-state-employees/
- Searched the web: NSHE "salary" data transparency Nevada System of Higher Education employee compensation report by institution name title 2024 OR 2025 nshe.nevada.edu
- Ran a shell command
- Fetched https://accountability.colostate.edu/compensation-report/
- Fetched https://nevadafacultyalliance.org/NewsArchive/13443424
- Searched the web: Daily Wildcat University of Arizona salary database 2024-25 OR 2025-26
- Searched the web: Colorado School of Mines salary list employees CORA "Oredigger" OR "Golden Transcript" OR "Denver Post" database faculty salaries
- Searched the web: Montana State University employee salaries by name database Bozeman Daily Chronicle OR Exponent OR "Montana Free Press" university system salaries
- Ran a shell command
- Fetched https://www.ir.colostate.edu/compensation-report/
- Fetched https://lib.arizona.edu/find/ua-info
- Fetched https://www.github.com/astrochun/uarizona-salary-app
- Fetched https://www.sunshineportalnm.com/about-the-sunshine-portal/employee-details/
- Fetched https://www.openthebooks.com/nevada-state-employees/
- Fetched https://www.openthebooks.com/new-mexico-state-employees/
- Fetched https://www.openthebooks.com/montana-state-employees/
- Fetched https://www.openthebooks.com/arizona-state-employees/
- Ran a shell command
- Browser: opened https://www.ir.colostate.edu/compensation-report/
- Browser: computer
- Browser: computer
- Browser: opened https://thestatepress.github.io/SalaryList/?year=2024
- Browser: computer
- Browser: computer
- Browser: read network requests
- Ran a shell command
- Browser: opened https://sunshine.unm.edu/salary-book/salary-by-employee-name.html
- Browser: computer
- Browser: tabs close
- Searched the web: CU Boulder salaries by name database Daily Camera OR "CU Independent" OR "Colorado Sun" University of Colorado employee names salary records request
- Searched the web: NMSU "salary book" OR "budget estimate salaries" pdf online New Mexico State University employees names salaries IPRA
- Fetched https://www.uwyo.edu/generalcounsel/transparency-initiative/index.html
- Ran a shell command
- Sent a message to `team-lead`


The Mountain West inventory is written to `inventory/mountain.json` (8 states, 16 institutions), and the summary has been sent to the team lead.

Best access per state:

| State | Institution | Best access | Main source | Key limit |
|---|---|---|---|---|
| CO | Colorado State | bulk_download | CSU Compensation Report (Excel, monthly) | Last name and first initial only |
| CO | CU Boulder | search_only | CU Salary Database | No names; 100 rows per page, no export |
| CO | Mines | search_only | OpenTheBooks | No official or news source found |
| UT | Utah, Utah State | bulk_download | Transparent Utah compensation downloader | Pay received with benefits, not base salary |
| AZ | Arizona State | bulk_download | The State Press (JSON per year, 2012–2025) | No FTE, no license |
| AZ | Arizona | search_only | Arizona Luminaria (FY2019–FY2026) | Flourish table, no download link |
| NM | New Mexico | bulk_download | UNM Sunshine Portal salary book (CSV) | Current snapshot only |
| NM | New Mexico State | search_only | OpenTheBooks | Own salary book is print-only |
| NV | UNLV, Reno | bulk_download | Transparent Nevada (CSV per year) | Data stops at 2021 |
| WY | Wyoming | pdf | Budget office departmental listing, FY2019–FY2027 | No names |
| MT | Montana | pdf | Annual reappointment roster (FY27) | Contract faculty and professionals only |
| MT | Montana State | search_only | OpenTheBooks | Own route is an email request |
| ID | Idaho, Boise State | bulk_download | Transparent Idaho Pay Rates (CSV export) | No department or numeric FTE |

Not verified:
- **Bulk downloads:** I downloaded no bulk file, so "bulk_download" means I saw the export control or the data file's headers.
- **Utah:** I did not check whether the universities fill the optional title and department fields, or the University of Utah's year range.
- **Idaho:** the default view filters out Boise State and University of Idaho; I saw the filter chips but did not remove them to confirm the rows appear.
- **UNM:** the meaning of the "Appt" column is unknown; it could be FTE or term.
- **Wyoming:** I opened only the FY2024 PDF and assumed FY2025–FY2027 share its layout.
- **State Press:** the 2025 file is in the repo but I did not open it; the latest article I loaded covers 2024.
- **OpenTheBooks:** I loaded the filters for CO, AZ, NM, NV, WY and MT but ran no searches, so per-institution year coverage is unconfirmed.
- **Other gaps:** the New Mexico state Sunshine Portal page would not load, and I found no Colorado state portal covering higher ed.
- **Search-result-only sources:** the Coloradoan CSU database and the Daily Wildcat UA databases were not opened.

Nothing official or news-published with names turned up for Mines, CU Boulder, Wyoming, Montana State, New Mexico State, or UNLV and Reno after 2021. For each, OpenTheBooks is the only named online source, and a records request is the real route.

WebFetch auto-saved the Wyoming FY2024 PDF into the session tool-results directory; I read its header layout and deleted it, and did the same with the Montana roster.

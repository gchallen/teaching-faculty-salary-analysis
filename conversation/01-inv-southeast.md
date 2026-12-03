# Source Inventory: Southeast

> This is a rendering of a working conversation, not a statement of results. Figures quoted along the way were often revised later, sometimes because a title mapping turned out to be wrong. The figures in `data/export/` and the account in `data/export/sources-and-methods.md` are the ones to rely on.

## 2026-11-16

**Message from the main session:**

You are surveying where individual-level employee salary data is publicly available for US public universities. The eventual goal is to compare pay of teaching-focused faculty across institutions, so what matters is whether a source lists individuals with title, department, and salary, and how easily the whole dataset can be obtained (bulk download beats a search form, which beats a PDF, which beats filing a records request).

First read inventory/README.md. It defines the output format and the rules; follow it exactly.

Your region: VA, WV, NC, SC, GA, FL, AL, MS, TN, KY.
Institutions: University of Virginia; Virginia Tech; William & Mary; George Mason; VCU; West Virginia University; UNC Chapel Hill; NC State; Clemson; University of South Carolina; Georgia Tech; University of Georgia; University of Florida; Florida State; University of South Florida; UCF; FIU; University of Alabama; Auburn; UAB; University of Mississippi; Mississippi State; University of Tennessee Knoxville; University of Kentucky; University of Louisville.

For each state, find the state-level route first (transparency portal, comptroller payroll database, system-wide salary book), check whether it actually includes university employees, then check each institution for its own publication and for news or third-party databases. Some states only disclose salaries above a threshold; record any such floor.

Use web search and fetch the actual pages. Do not rely on memory for whether a source exists or is current.

Write your results to inventory/southeast.json (valid JSON, matching the README). Write only that file. Then reply with a short summary: per state, one line with the best access level and the main source, plus anything you could not verify and any institution where you found nothing.

- Read `inventory/README.md`
- Searched the web: Virginia state employee salary database university faculty UVA Virginia Tech 2025 2026 searchable
- Searched the web: West Virginia University employee salaries state auditor wvcheckbook payroll database
- Searched the web: UNC System employee salary database download NC State UNC Chapel Hill salary information
- Searched the web: South Carolina state employee salary database $50,000 Clemson University of South Carolina Department of Administration
- Searched the web: open.ga.gov salaries and travel reimbursements Board of Regents Georgia Tech University of Georgia download
- Fetched https://www.whro.org/virginia-center-for-investigative-journalism/2026-07-09/search-our-virginia-salary-database
- Fetched https://ask.lib.vt.edu/faq/38198
- Fetched https://uncdm.northcarolina.edu/salaries/index.php
- Fetched https://www.admin.sc.gov/index.php/transparency/state-salaries
- Fetched https://open.ga.gov/download.html
- Fetched https://www.open.ga.gov/description.html
- Fetched http://www.admin.sc.gov/transparency/state-salaries
- Fetched https://www.datapoint.apa.virginia.gov/salaries.php
- Fetched https://www.wvtf.org/2026-07-09/search-our-virginia-salary-database
- Fetched https://asklib.hsl.unc.edu/faq/193401
- Ran: Inspect UNC salary database page structure
- Ran: Inspect Virginia Data Point salary page
- Ran: Show UNC salary search form
- Searched the web: Virginia public employee salary database 2025 WHRO VCIJ search name agency position download
- Searched the web: Richmond Times-Dispatch state employee salaries database 2025 2026 Virginia universities UVA George Mason William & Mary
- Ran: Load UNC search form and WHRO database page
- Ran: Retry UNC form and Virginia news pages
- Ran: Check UNC data definitions and VCIJ database page
- Ran: Read UNC data definitions; inspect WHRO data tool
- Ran: Find data file reference in WHRO tool script
- Ran: Check headers of WHRO backing CSV files
- Searched the web: West Virginia State Auditor transparency employee compensation search "West Virginia University" wvcheckbook.gov payroll
- Searched the web: Florida state university system employee salaries database floridahasarighttoknow.myflorida.com SUS download
- Searched the web: Alabama open.alabama.gov state employee salaries University of Alabama Auburn UAB salary database
- Searched the web: Mississippi public university employee salaries database Ole Miss Mississippi State IHL transparency.ms.gov salary
- Searched the web: University of Tennessee employee salary database 2026 Knoxville search Tennessee state employee salaries
- Searched the web: University of Kentucky salary database 2026 Kentucky Kernel; University of Louisville employee salaries database transparency.ky.gov
- Fetched https://floridahasarighttoknow.myflorida.com/search_state_payroll
- Fetched https://tennessee.edu/about/facts-figures/data-dashboards/human-resources/
- Fetched https://www.alligator.org/page/salaries
- Fetched https://open.alabama.gov/
- Searched the web: wvcheckbook.gov "employee compensation" OR "payroll" search state employees higher education WVU included
- Searched the web: Lexington Herald-Leader University of Kentucky salary database 2025-26 search; Courier Journal University of Louisville salaries database 2025
- Ran: Load Florida payroll portal and UT salary dashboard pages
- Ran: Find embedded dashboards and Florida portal scripts
- Ran: Probe Florida transparency site for university salary pages
- Ran: Load Florida college salaries site and portal links
- Ran: Load Florida Board of Governors salary app
- Ran: Read Florida BOG notes; check UF IR salary PDFs
- Ran: Load Open Georgia download and salary search pages
- Searched the web: Clemson institutional effectiveness salaries $50,000 and above PDF list 2025 2026
- Searched the web: University of South Carolina employee salaries database The State 2025 2026 search USC salaries
- Searched the web: University of Alabama employee salaries public database OIRA salary list; Auburn University salaries database 2025; UAB salaries al.com database
- Searched the web: Mississippi state employee salary database search name university "Mississippi State University" OR "University of Mississippi" salaries 2025 seethespending OR…
- Searched the web: West Virginia University salaries database 2025 Daily Athenaeum OR "WVU salaries" searchable public employees FOIA
- Searched the web: University of Louisville salary database employees 2025 2026 search Courier Journal OR "Louisville Cardinal" OR transparency
- Ran: Load Auburn, UAB library FAQs and Clemson salary page
- Ran: Build keyword extractor; load Auburn FAQ and Clemson salary pages
- Ran: Check Clemson file format, Auburn salary list, UAB expenditures app
- Ran: Find Alabama university expenditure site links
- Searched the web: ACHE "University Expenditures" Alabama public universities monthly expenditures links University of Alabama Auburn "open checkbook" OR "expenditure" payee sala…
- Searched the web: Kentucky transparency portal salary search state employees universities "University of Kentucky" salary data open records "salary" budget office personnel list…
- Searched the web: Tennessee state employee salary search database "Tennessee Board of Regents" OR "University of Tennessee" salaries Tennessean database 2026
- Searched the web: West Virginia state auditor "Transparency" payroll state employee salaries search "higher education" wvsao.gov OR transparencywv.org
- Searched the web: Mississippi transparency.ms.gov "salaries" state employees search universities IHL included OR excluded "Institutions of Higher Learning" employee salary publi…
- Ran: Load Kentucky, Tennessee, West Virginia transparency pages
- Ran: Find UT dashboard embed, Transparent TN salaries, WV checkbook
- Loaded the `claude-in-chrome` skill
- Browser: tabs context
- Browser: tabs create
- Browser: browser batch
- Browser: browser batch
- Browser: browser batch
- Browser: get page text
- Browser: browser batch
- Browser: browser batch
- Browser: browser batch
- Browser: browser batch
- Browser: tabs context
- Browser: browser batch
- Ran: Inspect Mississippi transparency workforce section
- Searched the web: University of Virginia employee salaries public list library OR "Cavalier Daily" salary database 2025; George Mason University salaries "Fourth Estate" databas…
- Searched the web: University of Alabama Tuscaloosa employee salary list "salary" library OR "Crimson White" database public records faculty salaries by name
- Searched the web: University of Mississippi OR "Mississippi State University" faculty staff salaries by name budget book library "salary" public records Daily Mississippian OR R…
- Searched the web: University of Louisville "salary" list employees by name library guide OR "operating budget" personnel OR "open records" salary database kentucky universities
- Searched the web: University of Kentucky employee salary database 2025 kentucky.com Herald-Leader "salary database" UK employees 2024-25
- Searched the web: News & Observer UNC system salaries database 2026; "The State" South Carolina state salary database 2026 searchable; AJC Georgia state employee salaries databa…
- Ran: Load VCU student paper, UVA union, and Herald-Leader salary pages
- Ran: Load ACHE expenditures page and third-party aggregator pages
- Browser: browser batch
- Browser: tabs create
- Browser: tabs context
- Browser: browser batch
- Browser: browser batch
- Browser: tabs close
- Ran: Write southeast.json inventory and validate it
- Sent a message to `team-lead`

### Claude

The Southeast inventory is written to `inventory/southeast.json` (10 states, 25 institutions), and the summary has been sent to the team lead.

| State | Best access | Main source |
|---|---|---|
| FL | bulk download | Board of Governors "Right to Know" app, all 12 universities, Spring 2026; has class title, FTE and adjunct rows, no department |
| GA | bulk download | Open Georgia yearly files, FY2015–FY2025; name, title, amount paid; no department or FTE |
| NC | bulk download | UNC System Salary Information Database, snapshot of 2026-09-30; has department and working title; permanent employees only |
| WV | bulk download | State Auditor's WV Checkbook, calendar 2024, includes WVU; no job title |
| SC | Clemson bulk download; USC search only | Clemson's own annual files (floor $30,000); state salary database for USC (floor $50,000, no export) |
| VA | VCU bulk download; the other four search only | Commonwealth Times payroll Google Sheet for VCU; VCIJ/WHRO calendar-2025 database for the rest |
| TN | search only | UT System Power BI dashboard, as of 2026-01-23; name, title, base salary |
| KY | search only | Herald-Leader 2023-24 database for UK (stale); OpenTheBooks for both UK and Louisville |
| AL | search only | Each university's expenditure database: payment-level rows by payee, no title or department |
| MS | search only (third party) | OpenTheBooks only; the state portal has aggregates, official data needs records requests |

- **Virginia CSV:** the VCIJ/WHRO search tool reads a full 12 MB CSV served without authentication. I recorded it as search only because no download is offered and no reuse terms are stated; whether to pull it is the lead's call.
- **Nothing official found:** Ole Miss, Mississippi State and Louisville have no official online source. William & Mary and George Mason have only the statewide news database.
- **Auburn:** the real salary list exists but sits behind an Auburn login.

Not verified:
- I ran no exports or downloads, so row caps and the Clemson and VCU file layouts are unconfirmed.
- The three Alabama expenditure forms were loaded but not searched.
- OpenPayrolls is behind a CAPTCHA and is marked blocked.
- Mississippi State's presence in OpenTheBooks was not confirmed.
- The UVA union salary table showed column headers only, and looks to be from about 2023.
- I left out the News & Observer, The State, Richmond Times-Dispatch and UF Institutional Research sources because I could not confirm they are live.

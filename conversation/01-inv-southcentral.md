# Source Inventory: South Central

> This is a rendering of a working conversation, not a statement of results. Figures quoted along the way were often revised later, sometimes because a title mapping turned out to be wrong. The figures in `data/export/` and the account in `data/export/sources-and-methods.md` are the ones to rely on.

## 2026-11-16

**Message from the main session:**

You are surveying where individual-level employee salary data is publicly available for US public universities. The eventual goal is to compare pay of teaching-focused faculty across institutions, so what matters is whether a source lists individuals with title, department, and salary, and how easily the whole dataset can be obtained (bulk download beats a search form, which beats a PDF, which beats filing a records request).

First read inventory/README.md. It defines the output format and the rules; follow it exactly.

Your region: MO, KS, NE, ND, SD, OK, AR, LA, TX.
Institutions: University of Missouri (Columbia); Missouri S&T; University of Kansas; Kansas State; University of Nebraska-Lincoln; North Dakota State; University of North Dakota; South Dakota State; University of Oklahoma; Oklahoma State; University of Arkansas; LSU; UT Austin; Texas A&M; UT Dallas; University of Houston; Texas Tech.

For each state, find the state-level route first (transparency portal, comptroller payroll database, system-wide salary book), check whether it actually includes university employees, then check each institution for its own publication and for news or third-party databases. Texas is of particular interest: the Texas Tribune ran a government salaries database that may or may not still be maintained, so establish its current status and what the best present-day route is for UT Austin and Texas A&M.

Use web search and fetch the actual pages. Do not rely on memory for whether a source exists or is current.

Write your results to inventory/southcentral.json (valid JSON, matching the README). Write only that file. Then reply with a short summary: per state, one line with the best access level and the main source, plus anything you could not verify and any institution where you found nothing.

- Read `inventory/README.md`
- Searched the web: Texas Tribune government salaries explorer discontinued status
- Searched the web: University of Missouri system employee salaries database download
- Searched the web: KanView Kansas employee pay university of Kansas salaries download
- Searched the web: University of Nebraska salary information personnel roster budget individual salaries
- Searched the web: North Dakota University System employee salaries database NDSU UND individual salary list
- Searched the web: South Dakota open.sd.gov employee salaries Board of Regents SDSU
- Searched the web: Oklahoma state payroll data download higher education University of Oklahoma salaries checkbook
- Searched the web: Arkansas transparency employee salaries University of Arkansas Fayetteville salary database
- Searched the web: LSU employee salaries database Louisiana checkbook higher education payroll
- Fetched https://salaries.texastribune.org/about/
- Fetched https://mospace.umsystem.edu/xmlui/handle/10355/43679
- Fetched https://graphics.stltoday.com/apps/payrolls/salaries_2025/116/
- Fetched https://kansasopengov.org/databank/payroll-all-state-employees/
- Fetched https://nebraska.edu/offices/business-finance/budget-and-planning/budgeted-employees-as-of-july-1
- Fetched https://www.omb.nd.gov/financial-transparency/dashboards/frequently-asked-questions
- Fetched https://open.sd.gov/employees.aspx
- Fetched https://oklahomawatch.opalstacked.com/university-salaries/about
- Fetched https://budgetua.uark.edu
- Fetched https://repository.lsu.edu/employeesalaries
- Searched the web: UT Austin employee salaries database 2025 OR 2026 public information request faculty salary list
- Searched the web: Texas A&M University employee salaries database 2025 individual salary search
- Searched the web: University of Houston employee salary database individual salaries Daily Cougar OR "salary" budget listing
- Searched the web: Texas Tech University employee salaries list individual operating budget salary detail
- Searched the web: UT Dallas employee salaries database The Mercury salary individual
- Searched the web: Oklahoma State University employee salaries database O'Colly OR "salary" individual faculty 2025
- Searched the web: Kansas State University employee salaries list Collegian OR "salary database" KU "salary" Lawrence Journal-World database
- Searched the web: Louisiana Checkbook state employee payroll search LSU employees included LaTrac
- Searched the web: Missouri Accountability Portal employee pay University of Missouri included? state employee salaries
- Fetched https://salaries.texastribune.org/faq
- Fetched https://texascollegesalaries.com/
- Fetched https://mapyourtaxes.mo.gov/Map/Employees/
- Fetched https://www.omb.nd.gov/financial-transparency/dashboards/employee-compensation-dashboard
- Fetched https://checkbook.la.gov/
- Fetched https://www.arkansasonline.com/right2know/collegesdb/
- Fetched https://transparency.arkansas.gov/
- Fetched https://data.ok.gov/organization/data-ok-gov
- Ran: Fetch four salary portal pages and print their text
- Ran: Create fetch helper and inspect KanView, BudgetUA, Open SD
- Ran: Inspect KanView years, ND, LA, AR portals and Texas College Salaries FAQ
- Ran: Find Texas College Salaries download link and coverage; ND dashboard details
- Ran: Locate raw data link, ND dashboard embed, Arkansas salary links, LSU repository contents
- Ran: Check ND dashboard embed, AR salary links, SD employee page, NE Excel file
- Ran: Read ND dashboard how-to and Arkansas employee salaries page
- Ran: Find Arkansas portal data endpoint
- Ran: Query Arkansas portal agency list for universities
- Ran: List higher-education agencies in Arkansas salary portal
- Ran: Check MOspace API, BudgetUA links, Democrat-Gazette database, raw data folder
- Ran: List MOspace salary report items and BudgetUA search page
- Ran: Inspect latest UM salary report metadata and file format
- Ran: Check UM System IR page and Post-Dispatch pay index
- Ran: Look for UM entries in Post-Dispatch database and UM IR salary link
- Ran: Read Post-Dispatch Public Pay about page
- Ran: Check Post-Dispatch MU page fields and Oklahoma portals
- Ran: Set up private fetch helper; check Oklahoma FY2026 payroll dataset and Post-Dispatch MU page
- Ran: Summarize Post-Dispatch MU page and find Oklahoma CSV URL
- Ran: Find Oklahoma payroll resource links
- Ran: Query Oklahoma payroll schema and agency names for universities
- Ran: Check whether OU and OSU appear in Oklahoma payroll data
- Searched the web: University of Oklahoma employee salaries by name title department budget book OR "salary database" OU Daily
- Searched the web: South Dakota Board of Regents employee salaries list by name title open records "Board of Regents" salaries database SDSU faculty
- Searched the web: LSU faculty staff salaries database by name title department 2025 OR 2026
- Searched the web: NDSU OR UND employee salary list by name position "salary" budget book annual salaries public Forum database
- Searched the web: Texas A&M University System employee salary public data "salary" site:tamus.edu OR site:tamu.edu budget "by employee" OR "salary listing"
- Searched the web: University of Texas at Austin "salary" open records frequently requested employee salary file download utexas.edu
- Ran: Check UND salary book, NDSU budget resources, LSU budget office pages
- Ran: Probe ND Cognos dashboard and SD salary lookup form
- Ran: Run one test lookup on Open SD to see fields and whether Regents staff appear
- Loaded the `claude-in-chrome` skill
- Browser: tabs context
- Browser: tabs create
- Browser: browser batch
- Browser: browser batch
- Browser: tabs close
- Ran: Check UND salary book guide, OpenPayrolls coverage and terms, LSU public records page
- Ran: Read UND salary data guide text; probe LSU public records URLs
- Searched the web: LSU public records request office of general counsel submit request lsu.edu
- Ran: Peek at the intro text of the UM salary report to learn its columns
- Ran: Write southcentral.json and confirm Texas institution page IDs
- Ran: Confirm Texas College Salaries institution IDs
- Ran: Confirm Texas College Salaries institution IDs with page text

## 2026-11-17

### Claude

IDs confirmed. The file is written and valid.

- Sent a message to `team-lead`


The South Central inventory is written to `inventory/southcentral.json` (valid JSON, 9 states, 17 institutions), and the summary has been sent to the team lead.

| State | Best access | Main source | Main limitation |
|---|---|---|---|
| MO | pdf | UM System annual salary report on MOspace, all four campuses, 2013-14 to 2025-26 | PDF only, though it has a text layer and full columns (name, department, title, gross and rate) |
| KS | bulk_download | KanView Data Download Center, FY2012 to FY2026, includes KU and K-State | No department; gross pay rather than contract salary |
| NE | bulk_download | University of Nebraska "Budgeted Employees as of July 1" XLSX, 2026-27 | File confirmed to exist but not opened, so columns are unverified |
| ND | search_only | OMB Employee Compensation dashboard, covers universities | No employee names, only position number and monthly amounts |
| SD | search_only | Open SD salary lookup, includes Board of Regents staff | One name at a time; no campus or department |
| OK | bulk_download | data.ok.gov monthly payroll CSVs, include OU and OSU | No title or department; last name plus initials only |
| AR | search_only | BudgetUA (Fayetteville), FY2013 to FY2027 | Unrestricted budget only; the state portal has no universities |
| LA | records_request | LSU public records request | Louisiana Checkbook does not list LSU among covered bodies |
| TX | bulk_download | texascollegesalaries.com statewide CSV (May 2026), covers all five institutions | Third-party, built from Public Information Act requests; base salary only |

On Texas: the Texas Tribune explorer is still maintained (updated Oct. 1, 2026) but has covered state agencies only since May 2020. No Texas institution in scope publishes its own named list, so the official route is a Public Information Act request.

Not verified:
- **Blocked pages:** OpenPayrolls (bot check) and the Arkansas Democrat-Gazette college database (403).
- **Dead host:** the Oklahoma Watch university salary database no longer resolves.
- **Open questions:** whether the Missouri Accountability Portal includes UM, and whether North Dakota's Mass Download includes payroll.
- **Seen in search results only:** the LSU public records page. No records-request page was verified for ND or SD.
- **Not opened:** the Arkansas "FY2027 Budget Book" PDF, which may lift Arkansas to pdf access.
- **Possible undercount:** Texas A&M shows about 10,600 employees on Texas College Salaries, so some A&M System units may be listed separately.

Nothing with names was found for NDSU, UND (print budget in the library only) or LSU. SDSU has only the per-name lookup.

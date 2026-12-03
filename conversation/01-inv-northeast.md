# Source Inventory: Northeast

> This is a rendering of a working conversation, not a statement of results. Figures quoted along the way were often revised later, sometimes because a title mapping turned out to be wrong. The figures in `data/export/` and the account in `data/export/sources-and-methods.md` are the ones to rely on.

## 2026-11-16

**Message from the main session:**

You are surveying where individual-level employee salary data is publicly available for US public universities. The eventual goal is to compare pay of teaching-focused faculty across institutions, so what matters is whether a source lists individuals with title, department, and salary, and how easily the whole dataset can be obtained (bulk download beats a search form, which beats a PDF, which beats filing a records request).

First read inventory/README.md. It defines the output format and the rules; follow it exactly.

Your region: ME, NH, VT, MA, RI, CT, NY, NJ, PA, DE, MD.
Institutions: University of Maine; University of New Hampshire; University of Vermont; UMass Amherst; UMass Lowell; University of Rhode Island; University of Connecticut; SUNY Buffalo; Stony Brook; Binghamton; SUNY Albany; CUNY (City College or Graduate Center, treat as one entry); Rutgers New Brunswick; NJIT; Penn State; University of Pittsburgh; Temple; University of Delaware; University of Maryland College Park; UMBC.

For each state, find the state-level route first (transparency portal, comptroller payroll database, system-wide salary book), check whether it actually includes university employees, then check each institution for its own publication and for news or third-party databases. I believe some institutions here (the Pennsylvania state-related universities, Delaware) are largely exempt from their state records laws; confirm or refute that rather than taking my word for it, and record what limited disclosure exists.

Use web search and fetch the actual pages. Do not rely on memory for whether a source exists or is current.

Write your results to inventory/northeast.json (valid JSON, matching the README). Write only that file. Then reply with a short summary: per state, one line with the best access level and the main source, plus anything you could not verify and any institution where you found nothing.

- Read `inventory/README.md`
- Searched the web: Maine Open Checkbook University of Maine System employee salaries database
- Searched the web: University System of New Hampshire employee salary data TransparentNH USNH salary book
- Searched the web: University of Vermont list of base pay employees salary PDF Office of Institutional Research
- Searched the web: CTHRU Massachusetts statewide payroll University of Massachusetts UMS download
- Searched the web: Rhode Island transparency portal payroll University of Rhode Island employee salaries
- Searched the web: Connecticut Open Payroll University of Connecticut employee salaries openpayroll.ct.gov download
- Fetched https://www.maine.edu/human-resources/
- Fetched https://www.usnh.edu/sites/default/files/hr/resources/compensation/pdf/usnh-salary-book-2023.pdf
- Fetched https://www.uvm.edu/oir/faculty-and-staff
- Fetched https://macomptroller.org/cthru
- Fetched https://openpayroll.ct.gov/
- Fetched https://transparency.ri.gov/payroll/
- Fetched https://www.maine.edu/human-resources/reports/
- Ran: Check USNH salary book URLs and payroll portal landing pages
- Searched the web: SeeThroughNY payroll SUNY CUNY state employee payroll search download Empire Center
- Searched the web: New Jersey "Authority Payroll" OR "YourMoney" data.nj.gov Rutgers NJIT payroll dataset employee salaries
- Searched the web: Pennsylvania Right-to-Know Law state-related institutions Penn State Pitt Temple exempt Chapter 15 report highest 25 salaries
- Searched the web: University of Delaware FOIA exempt salaries public funds only employee salary disclosure
- Searched the web: University of Maryland salary guide Diamondback database College Park UMBC employee salaries 2025
- Ran: Query open data catalogs for payroll dataset metadata
- Fetched https://www.seethroughny.net/payrolls
- Fetched https://www.nj.gov/transparency/payroll
- Fetched https://dbknews.com/tag/salaries
- Ran: Run aggregate test queries on MA and NJ payroll datasets
- Fetched https://salaryguide.dbknews.com/
- Searched the web: UMBC employee salaries database Baltimore Sun state employee salaries University System of Maryland public information act salary list
- Searched the web: Rutgers employee salary database search NJ.com OR app.com DataUniverse Rutgers salaries 2025 OR 2026
- Searched the web: Penn State Right-to-Know Law report 2026 OR 2025 highest 25 salaries budget.psu.edu; Pitt Right-to-Know disclosure report; Temple Right to Know report
- Ran: Inspect CT, NJ, RI payroll portal metadata
- Fetched https://budgetandfinance.psu.edu/public-reports
- Fetched https://finance.temple.edu/node/331
- Searched the web: University of Pittsburgh Right-to-Know Law disclosure report fiscal year 2025 highest paid non-officer employees pitt.edu
- Searched the web: Pennsylvania state-related universities transparency law signed 2024 OR 2025 Right-to-Know expansion Penn State Pitt Temple salaries searchable database Act
- Fetched https://attorneygeneral.delaware.gov/2025/04/07/25-ib21-4-07-25-foia-opinion-letter-to-…
- Fetched https://financeoperations.pitt.edu/right-know-disclosures
- Fetched https://webcms.pahousegop.com/News-Print/33188/Klunk-Warner-Bill-to-Increase-Transparency-for-State-Related-Universities-Signed-into-Law-?SiteID=1
- Ran: Fetch Penn State public reports links and Delaware AG opinion text
- Searched the web: Connecticut Open Payroll "State Employee Payroll" data.ct.gov checkbook dataset calendar year 2015 to present UConn
- Searched the web: Rutgers OPRA request salary information "rutgers" employee salaries public record database NJIT salaries "Authority Payroll" includes NJIT
- Ran: Check CT dataset metadata, NJ authority list, Diamondback site, USNH page
- Searched the web: USNH "salary book" OR "list of base pay" 2025 usnh.edu
- Fetched https://umainesystem.sharepoint.com/:x:/s/USERVICES-OnlineDocs/IQCgcsuTGyr5R4I5s3itgvu6AXjmzJWpnxoGi0JFG94bRyQ?e=tWe2T0
- Fetched https://salaries.news.baltimoresun.com/salaries/2018+Maryland+state+salaries/10
- Fetched https://www.seethroughny.net/terms-of-use
- Fetched https://www.uvm.edu/d10-files/documents/2025-11/Final-FY26-Base-Pay.pdf
- Fetched https://budgetandfinance.psu.edu/sites/budgetandfinance/files/right-to-know-report-final-2025.pdf
- Ran: Peek at USNH salary book header, list USNH links, check SeeThroughNY export and Delaware AG opinions
- Ran: Extract non-salary header text from UVM and Penn State PDFs
- Ran: Read UVM and Penn State report introductions without individual rows
- Ran: Probe CT dataset, RI form, Maine spreadsheet link, SeeThroughNY search endpoint
- Searched the web: Pennsylvania "Act 29" OR "Act 77" 2023 OR 2024 state-related universities Right-to-Know Chapter 15 "highest 200 salaries"
- Searched the web: data.app.com DataUniverse Rutgers University salaries database NJIT public employee salaries search
- Searched the web: University of Delaware FOIA "public funds" 29 Del. C. 10002 university exempt salaries not public records request udel.edu FOIA
- Ran: Run test searches on SeeThroughNY for SUNY and CUNY agencies
- Fetched https://www.udel.edu/about/general-counsel/foia/
- Fetched https://attorneygeneral.delaware.gov/wp-content/uploads/sites/50/2026/09/Attorney-General-Opinion-No.-26-IB47.pdf
- Fetched https://github.com/The-Diamondback-Lab/salaryguidereloaded
- Ran: Identify SeeThroughNY agency naming and read Delaware AG opinion
- Ran: Test SeeThroughNY subagency searches and read Delaware FOIA statute text
- Ran: Probe CT open payroll config, Delaware and Maryland catalogs, Diamondback app
- Ran: Find API endpoints in Diamondback and CT payroll app bundles
- Ran: Query CT open payroll and Diamondback APIs for metadata
- Ran: Check Diamondback record fields and CT API status codes
- Ran: Read CT open payroll API metadata
- Ran: List CT payroll record field names only
- Searched the web: UMBC employee salaries list The Retriever salary database OR "salary guide" University of Maryland Baltimore County public information act
- Searched the web: Maryland state employee salaries database 2025 Baltimore Sun OR "Baltimore Banner" University System of Maryland employees searchable
- Searched the web: NJIT employee salaries public database OPRA "New Jersey Institute of Technology" salary list faculty names
- Searched the web: Rutgers AAUP-AFT salary database faculty salaries search by name department rutgersaaup.org
- Searched the web: University of Delaware employee salaries database Delaware Online OR "The Review" faculty salaries not public state employees "Open Checkbook"
- Ran: Inspect RI payroll search form structure
- Ran: Check RI search, Baltimore Sun, DataUniverse, MaineOpenGov availability
- Fetched https://montclair.libanswers.com/faq/267594
- Fetched https://www.maine.edu/human-resources/wp-content/uploads/sites/7/2021/11/UMS_PUBLICINFO_MAIN_11-22-21-dist-1.pdf
- Ran: Read Maine PDF header text and DataUniverse higher ed page
- Ran: Retry Maine SharePoint link with cookies
- Fetched https://www.pennwatch.pa.gov/employees/Pages/Employee-Salaries.aspx
- Searched the web: PennWATCH employee salaries which agencies included State System of Higher Education state-related universities not included
- Searched the web: TransparentNH state employee pay search business.nh.gov "University System" included OR excluded
- Searched the web: Delaware Open Data state employee pay rates dataset "University of Delaware" included; Delaware open checkbook employee salaries
- Searched the web: UMBC Public Information Act request page; NJIT OPRA request custodian of records page; Rutgers OPRA request portal
- Searched the web: Maryland Public Information Act salary of public employee is public record General Provisions 4-311 University System of Maryland salary disclosure
- Ran: Check whether MA payroll data distinguishes UMass campuses
- Wrote `inventory/northeast.json`
- Ran: Validate the inventory JSON
- Sent a message to `team-lead`

### Claude

The Northeast inventory is written to `inventory/northeast.json` (valid JSON, 11 states, 20 institutions), and the summary has been sent to the team lead.

| State | Best access | Main source |
|---|---|---|
| ME | bulk_download | UMS Regular Employee Compensation Report (Excel on SharePoint, November 2026) |
| NH | pdf | USNH salary book, 2022 to 2026 |
| VT | pdf | UVM List of Base Pay, 2009-10 to FY2026 |
| MA | bulk_download | CTHRU Statewide Payroll; UMass records carry a campus label |
| RI | bulk_download | State Transparency Portal payroll CSV; stale since October 2025 |
| CT | bulk_download | Comptroller Open Payroll, 2010 to 2026 |
| NY | search_only | SeeThroughNY (third party), latest year 2025, covers SUNY and CUNY |
| NJ | records_request | Rutgers and NJIT are absent from both state payroll datasets |
| PA | pdf (partial) | Annual Right-to-Know reports: officers plus top 200 non-officers only |
| DE | none_found | UD public records are limited by statute to spending of public funds |
| MD | bulk_download (College Park), records_request (UMBC) | Diamondback Salary Guide with open JSON API, 2013 to 2025 |

The exemption hunch held for both Pennsylvania and Delaware. Nothing usable was found online for Delaware, Rutgers, NJIT or UMBC, and the Pennsylvania top-200 lists will contain few if any teaching faculty.

Main things I could not verify:
- **Maine workbook:** it opened without login, but I did not read its columns; the field list comes from the 2021 PDF edition.
- **Pennsylvania:** I did not read the act behind the 25-to-200 change, and I did not open the top-200 lists themselves, so their columns are unknown.
- **State portals:** PennWATCH returned 404 and TransparentNH was not opened, so their exclusion of university employees rests on news reports.
- **Rhode Island and Connecticut fields:** I saw no RI result rows, and CT was checked through the site's JSON endpoints, so job-title fields need confirming in a browser.
- **SeeThroughNY terms:** the terms page I tried returned 404, so they are unread.
- **Records-request pages:** the Rutgers, NJIT, UMD and UMBC request pages were seen only in search results.
- **Blocked sites:** the Baltimore Sun salary database returned 502 and the Asbury Park Press higher-ed page showed "Site being updated".

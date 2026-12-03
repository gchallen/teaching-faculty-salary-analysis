# Source Inventory: Pacific

> This is a rendering of a working conversation, not a statement of results. Figures quoted along the way were often revised later, sometimes because a title mapping turned out to be wrong. The figures in `data/export/` and the account in `data/export/sources-and-methods.md` are the ones to rely on.

## 2026-11-16

**Message from the main session:**

You are surveying where individual-level employee salary data is publicly available for US public universities. The eventual goal is to compare pay of teaching-focused faculty across institutions, so what matters is whether a source lists individuals with title, department, and salary, and how easily the whole dataset can be obtained (bulk download beats a search form, which beats a PDF, which beats filing a records request).

First read inventory/README.md. It defines the output format and the rules; follow it exactly.

Your region: CA, OR, WA, AK, HI.
Institutions: UC Berkeley; UCLA; UC San Diego; UC Davis; UC Irvine; UC Santa Barbara; UC Santa Cruz; UC Riverside; UC Merced; San Diego State; Cal Poly San Luis Obispo; University of Oregon; Oregon State; University of Washington; Washington State; University of Alaska Fairbanks; University of Hawaii at Manoa.

For each state, find the state-level route first (transparency portal, controller payroll database, system-wide salary book), check whether it actually includes university employees, then check each institution for its own publication and for news or third-party databases. For the University of California, the UC campuses share system-level sources, so describe those once thoroughly (what the UC Office of the President publishes, the State Controller's data, and third-party sites), and be precise about whether pay is reported as base, gross, or both, whether names are included, and whether department is given: I believe UC data reports gross pay and may omit department, which would matter a lot, so confirm or refute it.

Use web search and fetch the actual pages. Do not rely on memory for whether a source exists or is current.

Write your results to inventory/pacific.json (valid JSON, matching the README). Write only that file. Then reply with a short summary: per state, one line with the best access level and the main source, plus anything you could not verify and any institution where you found nothing.

- Read `inventory/README.md`
- Searched the web: University of California employee pay database ucannualwage compensation search
- Searched the web: California State Controller Government Compensation in California publicpay.ca.gov University of California raw export download
- Searched the web: Washington OFM state employee salaries database download higher education University of Washington
- Searched the web: Oregon State University unclassified personnel list salary; University of Oregon unclassified personnel salary report
- Searched the web: University of Alaska employee salary database public; University of Hawaii employee salaries database Civil Beat
- Fetched https://ucannualwage.ucop.edu/wage/
- Fetched https://publicpay.ca.gov/Reports/RawExport.aspx
- Fetched https://www.ucop.edu/institutional-research-academic-planning/content-analysis/employees/compensation-reporting.html
- Fetched https://fiscal.wa.gov/Staffing/Salaries
- Fetched https://ir.uoregon.edu/salary
- Fetched https://hr.oregonstate.edu/node/529
- Fetched https://www.alaska.edu/news/system/2026-notice-ua-salaries-public-data.php
- Fetched https://civilbeat.org/2025/12/civil-beats-public-salary-database-updated-guide/
- Fetched https://gcc.sco.ca.gov/Reports/RawExport.aspx
- Fetched https://data.uoregon.edu/salary
- Fetched https://hr.oregonstate.edu/policies-procedures/administrators/classification-compensation/salary-reports/unclassified-personnel
- Fetched https://www.civilbeat.org/data/hawaii-state-salaries/
- Searched the web: fiscal.wa.gov state employee salaries download data University of Washington job title agency salary 2025
- Searched the web: California State University employee salaries database CSU San Diego State Cal Poly publicpay Transparent California Sacramento Bee state worker pay
- Searched the web: Transparent California University of California salaries download data CSV
- Searched the web: Oregon transparency website state employee salaries universities included? Oregonian public employee salary database Oregon State University University of Oreg…
- Ran: Fetch the Controller raw export page and list its file links
- Fetched https://hr.oregonstate.edu/policies-procedures/documents/unclassified-salary-report
- Fetched https://transparentcalifornia.com/salaries/2023/university-of-california/
- Fetched https://dailyevergreen.com/23354/transparency/washington-state-salaries-database
- Searched the web: University of Washington employee salaries public database "fiscal.wa.gov" OR "Kitsap Sun" OR "Spokesman-Review" state employee salary database 2025 University…
- Searched the web: University of Hawaii salary data public "salary" UH employees list OHR "Act 265" OR "UIPA" salary ranges faculty BU07 exact salary
- Searched the web: University of Alaska employee salaries searchable database 2025 OR 2026 Alaska Beacon OR "Anchorage Daily News" OR KTOO state employee salary database universi…
- Ran: List non-data links on raw export page and fetch only the first bytes of the UC file to read its header
- Ran: Fetch the Washington fiscal salaries page and list its links
- Ran: Find the Oregon State personnel list file link
- Ran: Decode the header row and column fill rates from the partial UC file
- Ran: Read the Controller data dictionary, CSU file head, and Oregon State list view structure
- Ran: Summarize CSU file columns, Oregon State column value patterns (names excluded), and UC wage page links
- Fetched https://fiscal.wa.gov/staffing/SalaryPersonnelIncluded.pdf
- Fetched https://fiscal.wa.gov/staffing/SalaryDataFAQ.pdf
- Fetched https://uhpa.org/?p=6614
- Fetched https://www.hawaii.edu/govrel/docs/reports/2026/hrs304a-1004_2026_salaries_annual-report_508.pdf
- Fetched https://uoregon.sharepoint.com/:b:/s/UOInstitutionalResearchPublicMaterials/IQBNH2t_wE6dR4LPEpxgTIF2AdBkoxxg9XxSdncj8BOnl5M
- Fetched https://transparentcalifornia.com/pages/disclaimer
- Fetched https://www.ucop.edu/terms/index.html
- Searched the web: Sacramento Bee state worker pay database University of California CSU salaries search 2025
- Ran: Extract text from the saved Washington and Hawaii PDFs
- Ran: Load several third-party salary database pages
- Ran: Summarize the Hawaii report structure and third-party page structures
- Ran: Inspect Transparent California download links, Civil Beat embed, and the Oregon census file type
- Searched the web: Cal Poly San Luis Obispo employee salaries database Mustang News OR "San Diego State" Daily Aztec faculty salary database CSU employee pay names
- Searched the web: Washington state employee salary database University of Washington search by name Spokesman-Review OR "Kitsap Sun" OR "Seattle Times" OR govsalaries data.wa.gov
- Searched the web: Oregon state employee salary data data.oregon.gov "salaries" state agencies does not include public universities; OregonLive public employee salaries database …
- Ran: Retry the Oregon census file with cookies and load the Oregon transparency page
- Fetched https://www.sacbee.com/news/databases/state-pay/
- Fetched https://openpayrolls.com/university-college/university-of-alaska
- Fetched https://govsalaries.com/state/AK
- Ran: Read the header and layout of the Oregon unclassified census report with names masked
- Searched the web: University of Washington faculty staff salaries lookup by department third-party site "University of Washington" salary database 2025 names job title
- Searched the web: UC employee salary data with department home department public records request dataset UC Berkeley OR UCLA faculty salaries by department "department" annual w…
- Fetched https://transparentcalifornia.com/about
- Fetched https://c0esh131.caspio.com/dp/99302000c9b5fde0f9f6420db19b
- Fetched https://www.alaska.edu/hr/
- Ran: Load the Civil Beat search form, the UCLA payroll disclosure page, and a University of Alaska records page
- Ran: Build and validate the Pacific inventory JSON
- Sent a message to `team-lead`

### Claude

The Pacific inventory is written to `inventory/pacific.json` (5 states, 17 institutions), and the summary has been sent to the team lead.

The UC belief is confirmed: no UC source gives department, FTE or a base salary rate. Every source reports calendar-year earnings by payroll title and campus only.

| State | Institutions | Best access | Main source | Key limits |
|---|---|---|---|---|
| CA | 9 UC campuses | bulk_download | State Controller CSV (2013-2025); UCOP Annual Wage search database (2010-2025) | The CSV has no names; the UCOP database has names but no export |
| CA | San Diego State, Cal Poly SLO | bulk_download | State Controller CSU CSV (2009-2025) | No names, no department; Transparent California has names through 2024 |
| OR | University of Oregon | pdf | Institutional Research Unclassified Personnel List (917 pages, Nov 2025) | Has name, rank, department, salary rate, percent and 9/12-month basis |
| OR | Oregon State | search_only | HR web table (about 224 pages) | Same fields as Oregon; current snapshot only, no export |
| WA | UW, WSU | bulk_download | fiscal.wa.gov State Employee Salary Database | Names, title, gross earnings; no FTE; full file comes via an emailed link, which I did not request |
| AK | UAF | records_request | UA's June 2026 notice that salaries are releasable on request | Nothing published online |
| HI | UH Manoa | search_only | Civil Beat database; official HRS 304A-1004 report (PDF) | Civil Beat has names but some salaries as ranges; the PDF has exact salary and FTE but no names |

Not verified:
- **WA:** the search report's columns, the latest year, and the download file format; fields come from the 2021 FAQ.
- **HI:** the Civil Beat search form would not render, so no test search was run.
- **CA:** the Sacramento Bee database was blocked and is listed as a lead only. The CSU rows I sampled were from other campuses, not SDSU or Cal Poly. Whether Transparent California's download needs a login is untested. I ran no test search on the UCOP database.
- **OR:** the University of Oregon fiscal-year PDFs and archive folder were not opened.
- **AK:** OpenPayrolls returned 403; its UA records appeared only in search results.

No institution-published list was found for any UC or CSU campus, UW, WSU or UAF. UAF is the only one with no usable online source at all.

For UH Manoa I ordered the sources by usefulness (official PDF first) rather than by access level, and said so in the notes.

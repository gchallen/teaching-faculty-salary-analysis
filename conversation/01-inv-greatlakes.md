# Source Inventory: Great Lakes

> This is a rendering of a working conversation, not a statement of results. Figures quoted along the way were often revised later, sometimes because a title mapping turned out to be wrong. The figures in `data/export/` and the account in `data/export/sources-and-methods.md` are the ones to rely on.

## 2026-11-16

**Message from the main session:**

You are surveying where individual-level employee salary data is publicly available for US public universities. The eventual goal is to compare pay of teaching-focused faculty across institutions, so what matters is whether a source lists individuals with title, department, and salary, and how easily the whole dataset can be obtained (bulk download beats a search form, which beats a PDF, which beats filing a records request).

First read inventory/README.md. It defines the output format and the rules; follow it exactly.

Your region: IL, IN, MI, OH, WI, MN, IA.
Institutions: University of Illinois Urbana-Champaign; University of Illinois Chicago; Purdue; Indiana University Bloomington; University of Michigan; Michigan State; Wayne State; Ohio State; University of Cincinnati; Miami University (Ohio); Ohio University; University of Wisconsin-Madison; University of Minnesota Twin Cities; University of Iowa; Iowa State.

For each state, find the state-level route first (transparency portal, comptroller payroll database, system-wide salary book), check whether it actually includes university employees, then check each institution for its own publication and for news or third-party databases. The University of Illinois publishes the "Gray Book" and Michigan a salary disclosure report; verify both, and note exactly which fields they carry (tenure status, FTE, appointment type), because they are the benchmark for what a good source looks like.

Use web search and fetch the actual pages. Do not rely on memory for whether a source exists or is current.

Write your results to inventory/greatlakes.json (valid JSON, matching the README). Write only that file. Then reply with a short summary: per state, one line with the best access level and the main source, plus anything you could not verify and any institution where you found nothing.

- Read `inventory/README.md`
- Searched the web: University of Illinois Gray Book academic and administrative appointments salary
- Searched the web: University of Michigan salary disclosure report faculty staff download
- Searched the web: Illinois Board of Higher Education salary database public university employees IBHE
- Searched the web: Indiana Gateway employee compensation Purdue Indiana University salary database download
- Fetched https://www.bot.uillinois.edu/gray-book
- Fetched https://www.trustees.uillinois.edu/trustees/resources/25-26-Graybook/AA.html
- Fetched https://salarysearch.ibhe.org
- Fetched https://illinoiscomptroller.gov/financial-reports-data/data-sets-portals/salary-database
- Ran: Fetch the Gray Book index page and list its links
- Ran: Inspect the blocked response and probe Gray Book file URLs
- Fetched https://salarysearch.ibhe.org/search.aspx
- Fetched https://faq.library.illinois.edu/faq/84426
- Fetched https://oir.uic.edu/data/faculty-staff-data/university-system-data
- Fetched https://record.umich.edu/tags/salary-report
- Searched the web: University of Michigan salary disclosure 2025 faculty and staff salary report 2025-26 hr.umich.edu
- Fetched https://michigannow.vpcomm.umich.edu/tag/salary-report/
- Fetched https://hr.umich.edu/working-u-m/management-administration/compensation-classification/salary-disclosure
- Fetched https://obp.umich.edu/wp-content/uploads/pubdata/mandatoryreports/salary_disclosure_2024.pdf
- Searched the web: Michigan State University faculty staff salary list download FOIA "salary" msu.edu OR statenews.com database 2025
- Searched the web: Wayne State University employee salary database faculty salaries public list
- Ran: Read header structure of the Michigan salary PDF
- Fetched https://libguides.lib.msu.edu/facultysalaries
- Searched the web: Wayne State University "budget and performance transparency" OR "transparency reporting" salary employee compensation Section 245
- Searched the web: Michigan State University "transparency reporting" budget performance salary list Section 245 FY2026 OR FY2025
- Ran: Read the rest of the explanatory header and column header line
- Fetched https://www.msu.edu/state-transparency-reporting/financial
- Fetched https://irda.wayne.edu/institutional-research/section-245-act-94-2023
- Fetched https://obp.umich.edu/mandatory-reporting/state-reporting/
- Loaded the `claude-in-chrome` skill
- Ran: Check Wayback availability for blocked pages and fetch MSU transparency page
- Ran: Read archived Gray Book and U-M state reporting pages
- Ran: Parse archived Gray Book and U-M reporting pages
- Ran: Verify current Gray Book files and read explanatory notes
- Ran: Inspect Gray Book unit page table structure with values masked
- Ran: List U-M state reporting links and probe for the 2025 PDF
- Fetched https://obp.umich.edu/mandatory-reporting/budget-transparency/
- Fetched https://obp.umich.edu/wp-content/uploads/pubdata/mandatoryreports/salary_disclosure_2025.pdf
- Fetched https://www.msu.edu/state-transparency-reporting
- Fetched https://irda.wayne.edu/institutional-research/section-241a4-2025
- Fetched https://catalog.lib.msu.edu/Record/folio.in00005029489
- Fetched https://listings.lib.msu.edu/eres-open/MSUFacultyStaffSalary
- Searched the web: Mackinac Center Michigan government salaries database university employees Wayne State Michigan State
- Searched the web: Purdue University salary database employee compensation public record download Exponent OR "salary guide" 2025
- Searched the web: Indiana University employee salary database Bloomington Herald-Times OR IDS salary list 2025
- Searched the web: Indiana Gateway "employee compensation" report search state universities download gateway.ifionline.org 100R
- Fetched https://gateway.ifionline.org/public/download.aspx
- Fetched https://gateway.ifionline.org/report_builder/Default3a.aspx?rptType=employComp&rpt=EmployComp&rptName=Employee%20Compensation
- Fetched https://www.mackinac.org/salaries
- Searched the web: Ohio State University salary data download hr.osu.edu employee earnings database
- Searched the web: Ohio higher education salary database Buckeye Institute OR "Ohio Checkbook" university employees University of Cincinnati Miami University Ohio University
- Ran: Fetch Indiana Gateway download and employee compensation pages
- Ran: Search Gateway pages for university coverage and download files
- Searched the web: Indiana gateway employee compensation "Purdue University" OR "Indiana University" unit type "State" 100R universities included
- Fetched https://answers.library.pfw.edu/faq/339194
- Fetched https://apps.hr.osu.edu/Salaries/
- Fetched https://www.ohio.edu/hr/compensation-pay/salary-database
- Fetched https://www.buckeyeinstitute.org/higher-ed
- Searched the web: Miami University Ohio employee salary roster public "salary" list library OR "Miami Student" database 2025
- Searched the web: University of Cincinnati employee salary database public records faculty salaries list News Record OR Enquirer
- Fetched https://www.buckeyeinstitute.org/data/Higher_Ed_Salary
- Searched the web: University of Wisconsin System salary data all employees download UW-Madison salaries Wisconsin State Journal database 2025 OR 2026
- Searched the web: University of Minnesota employee salary data download public "salary" humanresources.umn.edu OR Minnesota Daily database
- Searched the web: Iowa state employee salary book download University of Iowa Iowa State data.iowa.gov "State of Iowa Salary Book"
- Searched the web: Minnesota transparency state employee salary data mn.gov/mmb university of minnesota included?
- Fetched https://askmn.libanswers.com/umtc_faq/faq/341039
- Fetched https://data.iowa.gov/Government-Employees/State-of-Iowa-Salary-Book/s3p7-wy6w
- Fetched https://www.legis.iowa.gov/publications/fiscal/salarybook
- Fetched https://search.data.wisc.edu/specifications/29713
- Searched the web: UW-Madison "salary" public records all faculty staff title and salary information spreadsheet open records "Office of Human Resources" OR "ohr.wisc.edu"
- Searched the web: "All Faculty and Staff Title and Salary Information" wisc.edu
- Ran: Read Iowa Salary Book dataset metadata and aggregate counts
- Fetched https://catalog.data.gov/dataset/state-of-iowa-salary-book
- Searched the web: Iowa Data Hub "Salary Book" state of Iowa dataset 2026 data.iowa.gov mydata.iowa.gov
- Fetched https://drive.google.com/drive/folders/1kpRy_g0RB04DE2HWsEGa7aareKl6vdIj
- Searched the web: UW-Madison salary data spreadsheet google drive "title and salary" public records office monthly posted hr.wisc.edu "salary information" open records requests …
- Ran: Read Iowa Salary Book column schema and check download endpoint headers
- Fetched https://hr.wisc.edu/employer-relations/openbook-wisconsin
- Searched the web: Wisconsin United University Union WUU UW-Madison faculty staff title salary data public folder records request
- Fetched https://publicrecordmedia.org/when-it-comes-to-salaries-at-the-u-of-m,-thousands-earn-more-than-gov.-tim-walz
- Searched the web: University of Minnesota salaries database searchable all employees 2025 Star Tribune OR "Minnesota Daily" OR "public record media" OR openthebooks
- Searched the web: Miami University "salary roster" libraries Oxford Ohio
- Searched the web: Purdue salaries database Journal &amp; Courier OR Exponent "Purdue" salary lookup all employees 2025 OR 2026
- Searched the web: Indiana University salary list libguides "salary" IU libraries employee salaries public where to find
- Searched the web: Wayne State University salaries where to find library guide OR FOIA "salary" all employees South End database
- Fetched https://dailyillini.com/salaryguide/
- Fetched https://mn.gov/mmb/transparency-mn/payrolldata.jsp
- Browser: tabs context
- Fetched https://mn.gov/mmb/transparency-mn/payrolldata.jsp
- Fetched https://in.gov/itp/state-employees/employee-salaries/
- Browser: tabs create
- Browser: opened https://gateway.ifionline.org/report_builder/Default3a.aspx?rptType=employComp&rpt=EmployComp&rptName=Employee%20Compensation
- Browser: javascript tool
- Browser: javascript tool
- Browser: javascript tool

### Claude

Select year 2025 and county "State" to see which units appear.

- Browser: javascript tool
- Browser: tabs close
- Ran: Build and validate greatlakes.json
- Sent a message to `team-lead`


The Great Lakes inventory is written to `inventory/greatlakes.json` (7 states, 15 institutions, valid JSON), and the summary has been sent to the team lead.

| State | Best access | Main source |
|---|---|---|
| IL | bulk_download | Gray Book for UIUC and UIC, 2026-27 edition (DOCX per campus, HTML per college, PDF); PDFs back to 1961 |
| IN | bulk_download | Indiana Gateway Employee Compensation report for Purdue and IU, 2012-2025; gross pay, system-wide, no FTE |
| MI | pdf | U-M salary disclosure PDF (2024 verified); MSU PDFs stop at FY22; Wayne State is records_request |
| OH | bulk_download | Ohio State and Ohio University XLSX files; Cincinnati and Miami are search_only via the Buckeye Institute, which stops at 2022 |
| WI | bulk_download | Third-party public Google Drive folder of UW-Madison XLSX files through 2026-09; no official posting |
| MN | records_request | University of Minnesota is excluded from the state payroll files; data comes on request |
| IA | bulk_download | State of Iowa Salary Book (CSV/JSON, FY2007 onward) covers Iowa and Iowa State |

Benchmark fields:
- **Gray Book:** name, job title, tenure code, employee class (academic vs academic professional, 9/12, 10/12 or 12-month service, benefit eligibility), present and proposed FTE, present and proposed salary, by department. It omits civil service staff.
- **U-M:** campus, name, appointment title, appointing department, annual full-time rate, rate basis in months, appointment fraction, amount from general fund. There is no tenure column.

Not verified:
- **Gray Book index page:** it sits behind a Cloudflare challenge, so I read the Internet Archive copy of 2026-10-10. The data files themselves loaded directly.
- **U-M:** the HR and budget pages returned 403. Only the 2024 PDF loaded, and I could not locate the 2025 file.
- **MSU transparency page:** blocked by an Incapsula check; it may hold a current position list.
- **Indiana Gateway:** I confirmed Purdue and IU are selectable units but did not run the report, so columns and export formats come from guides.
- **UW-Madison folder:** the owner is not shown and the files were not opened; the union provenance is my inference.
- **Mackinac Center database:** MSU is in it; U-M and Wayne State were not in the visible rows.

I did not use the browser to get past any bot check. I sent one curl request with a browser user-agent to the Gray Book page before recognising the challenge; it failed and I did not repeat it.

Nothing individual-level was found for Wayne State. Nothing current was found for Cincinnati and Miami (2022 at best), MSU (FY22 at best), or Minnesota (request only).

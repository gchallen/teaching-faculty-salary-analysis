# Session 1

> This is a rendering of a working conversation, not a statement of results. Figures quoted along the way were often revised later, sometimes because a title mapping turned out to be wrong. The figures in `data/export/` and the account in `data/export/sources-and-methods.md` are the ones to rely on.

## 2026-11-16

### User

I'd like to explore what colleges and universities in the US provide public salary information. Many public institution do, I believe. The idea here would be to look at how teaching-focused faculty are paid at different places. For example, Illinois has the Grey Book. Perhaps UT has a similar resource? Is this something that you'd be able to work on with me? We could develop a plan first for searching out this data and seeing how accessible it is, and then run the analysis later.

### Claude

Yes, this is very doable, and most of it is work I can do directly: finding the sources, checking how downloadable they are, and later pulling and normalizing the data.

On UT: Texas public university salaries are public record, but I don't believe UT publishes anything as tidy as the Gray Book. Access has historically been through third-party databases (the Texas Tribune ran one) and records requests, and I'd need to verify what's current.

## What Exists

- **Institution-published books:** Illinois' Gray Book and Michigan's salary disclosure are the examples I know. These are usually the best, with title, department, FTE and base salary.
- **State transparency portals:** Washington, Florida, Georgia, North Carolina (UNC system), California (UC) and others publish state employee pay, including universities. Fields vary a lot.
- **Newspaper and third-party databases:** these often cover states with no official portal, but may be stale, restricted to search forms, or restricted by terms of use.
- **Records requests:** the fallback for public schools with nothing posted.
- **Aggregate surveys:** IPEDS, AAUP, and the CRA Taulbee Survey (which reports CS teaching-faculty salaries) have no individual records, but are useful for sanity checks and for private schools, which otherwise publish nothing.

## The Hard Parts

- **Identifying teaching-focused faculty:** titles differ everywhere (Teaching Professor, Lecturer, Professor of Instruction, Professor of Practice, Clinical, Instructor, UC's Lecturer with Security of Employment). Each school needs its own title mapping.
- **Comparability:** sources differ on base pay versus gross pay (UC reports gross, including summer), 9- versus 12-month appointments, and whether FTE is given. Department is sometimes missing.

## Proposed Plan

1. **Scope:** pick the institution list, the fields and the title taxonomy.
2. **Source inventory:** for each school, record the source, URL, format, available fields, years covered, and whether it is a bulk download, a search form, or a PDF. The output is one table rating accessibility.
3. **Pilot:** run three or four schools with different source types (say Illinois, Michigan, UT Austin, and a UC) end to end to surface the normalization problems.
4. **Full collection and analysis:** only after the pilot shows what's comparable.

## Questions for You

- **Fields:** CS only, or teaching faculty across all fields? I'd start with CS and adjacent departments, since the title mapping is tractable and Taulbee gives a cross-check.
- **Institutions:** I'd suggest the Big Ten publics plus the top public CS programs, about 25 to 30 schools. Or do you have a specific peer list?
- **Output:** is this for your own curiosity, or to support something like a salary equity case or a report? That affects how careful we need to be about base-pay comparability and about naming individuals.

If those defaults sound right, I'll start on the source inventory.

### User

Let's also create a CLAUDE.md and Git repository here.

- Ran: List the project directory and initialize a Git repository
- Wrote `CLAUDE.md`
- Wrote `.gitignore`

### Claude

The repository is initialized, with a `CLAUDE.md` and a small `.gitignore` (Python and macOS noise). Nothing is committed yet; say the word and I'll make the initial commit.

`CLAUDE.md` records the project goal, the four-step plan, the source types, and data-handling rules (provenance, base versus gross pay, per-school title mappings, reporting aggregates rather than named people). It marks the scope as unsettled: CS-first and the roughly 25 to 30 school list are written down as proposals, not decisions.

I haven't started the source inventory, since it depends on your answers on fields, institution list and intended use. Whether raw downloads get committed to the repository is also still open.

### User

I'd start by trying to get as much public salary data for top public programs, not just CS, nationwide. I'd start by just seeing what's out there. Maybe take the Top 50 or Top 100 public institutions?

- Wrote `inventory/README.md`
- Edited `CLAUDE.md`
- Started an agent: Salary sources: Northeast
- Started an agent: Salary sources: Southeast
- Started an agent: Salary sources: Great Lakes
- Started an agent: Salary sources: South Central
- Started an agent: Salary sources: Mountain West
- Started an agent: Salary sources: Pacific

### Claude

The source survey is underway: six research agents are each covering one region of the country, about 110 public universities across all 50 states. Nothing has come back yet.

- **Institution list:** I went with roughly the top 100 rather than 50, since disclosure is mostly set at the state level and covering every state costs little extra. I picked the list myself (each state's flagship, land-grant, and other major public research universities) rather than from a published ranking, so tell me if you want it tied to one.
- **What each agent records:** for every school, the sources it could actually open, whether the data is a bulk download, search form, PDF, or records request, and which fields are present (title, department, FTE, base versus gross pay).
- **Where it lands:** one JSON file per region in `inventory/`, with the format described in `inventory/README.md`. No salary data is being downloaded at this stage.

I also updated `CLAUDE.md` to reflect the all-fields, nationwide scope. When the agents finish I'll merge their results into a single accessibility table and summarize which states are easy, hard, or closed.

## 2026-11-17

**Message from agent `inv-pacific`:**

Pacific inventory is written to inventory/pacific.json (valid JSON, 5 states, 17 institutions).

Your UC belief is confirmed: no UC source gives department, FTE or a base salary rate.
- UCOP Annual Wage database (ucannualwage.ucop.edu, 2010-2025): names, payroll title, campus, and Gross / Regular / Overtime / Other pay. Search form only, no export. "Regular Pay" is regular earnings actually paid in the calendar year, not a contract rate. Student-status employees' names are redacted.
- State Controller raw export (gcc.sco.ca.gov, UC 2013-2025): bulk CSV, but no names at all. Its "DepartmentOrSubdivision" column holds only the campus name. I read the header and the first ~7,600 rows by partial range request; I did not download the full file.
- Transparent California: per-year CSV with names for all of UC (2011-2025). Whether its Department/Employer column holds anything, and whether download needs a login, I did not verify.
- UC payroll titles do encode series and AY/FY basis, which partly substitutes.

Per state:
- CA (9 UC campuses): bulk_download. State Controller CSV (no names) plus the UCOP search database (names); earnings only, no department.
- CA (San Diego State, Cal Poly SLO): bulk_download. State Controller CSU CSV, 2009-2025, no names, department empty in the rows sampled, but position includes classification and salary range. Transparent California has names through 2024.
- OR: University of Oregon is pdf (IR Unclassified Personnel List, 917 pages, Nov 2025 census). Oregon State is search_only (HR web table, about 224 pages, current snapshot only, no export). Both have name, rank/title, home department, annual salary rate, appointment percent and 9/12-month basis: the best data in the region. The state portal excludes universities.
- WA (UW, WSU): bulk_download. fiscal.wa.gov State Employee Salary Database: names, job title, gross calendar-year earnings rounded to $100, five rolling years, no FTE. The full file comes via a link LEAP emails on request (a mailto button); I did not send it.
- AK (UAF): records_request. UA's June 2026 notice confirms name, department, title and compensation are releasable on request; nothing is published.
- HI (UH Manoa): search_only. Civil Beat database has names, with some UH salaries as ranges only. The official HRS 304A-1004 report (PDF, 142 pages, Dec 1, 2025) lists every faculty position with campus, title, division, FTE and exact salary, but no names.

Could not verify:
- WA: the Power BI report's columns, the latest year, the download file format, and whether any unit below institution is given. The fields are from the 2021 FAQ PDF.
- HI: the Civil Beat search form would not render, so no test search; whether faculty are ranges or exact figures this year is unconfirmed.
- CA: Sacramento Bee database was blocked, so it is listed as a lead only. For the CSU file, the rows I sampled were Humboldt, Pomona and the Chancellor's Office, not SDSU or Cal Poly.
- OR: the University of Oregon fiscal-year "actual pay" PDFs and archive folder were not opened; a third-party UO database (byclark.github.io) was seen only by its description.
- AK: OpenPayrolls returned 403; its UA records appeared only in search results.
- No test search was run on the UCOP database; its fields are from the page's own description.

Nothing institution-published was found for any UC or CSU campus, UW, WSU or UAF. UAF is the only one with no usable online source at all.

One judgment call: for UH Manoa I ordered sources by usefulness (official PDF first) rather than by access level, and said so in the notes.

**Message from agent `inv-greatlakes`:**

Great Lakes inventory is written to inventory/greatlakes.json (7 states, 15 institutions, valid JSON); several pages were bot-blocked and are marked as such.

Per state:
- IL: bulk_download. Gray Book (UIUC and UIC), 2026-27 edition dated 2026-08-24: DOCX per campus, HTML per college, one PDF; PDFs back to 1961. IBHE salary search (FY2010-FY2025) is search_only. Comptroller database has no universities.
- IN: bulk_download. Indiana Gateway Employee Compensation report (Form 100R), 2012-2025, county "State", units "Purdue University" and "Indiana University". Gross calendar-year pay, system-wide, no FTE. Neither university publishes its own list.
- MI: pdf. U-M salary disclosure PDF (2024 verified, 1,071 pages). MSU: PDFs FY13-FY22 only, stale. Wayne State: records_request, nothing published.
- OH: bulk_download for Ohio State (XLSX, salaries 2022-2026, earnings 2021-2025) and Ohio University (XLSX, as of 2025-12-31). Cincinnati and Miami: search_only via the Buckeye Institute database, which stops at 2022.
- WI: bulk_download, third-party only. A public Google Drive folder of UW-Madison "All Faculty and Staff Title and Salary Information" XLSX files, 2021-11 through 2026-09. No official posting.
- MN: records_request. University of Minnesota is explicitly excluded from the state's Transparency MN payroll files; data comes on request via the library or Institutional Data and Research.
- IA: bulk_download. State of Iowa Salary Book on the Iowa Data Hub (CSV/JSON, FY2007 onward, base and total pay) covers Iowa and Iowa State; legislative search goes back to FY1993.

Benchmark fields:
- Gray Book: name, job title, tenure code (A/M/N/P/Q/T/W), employee class (academic vs academic professional, 9/12, 10/12 or 12-month service, benefit eligibility), present and proposed FTE, present and proposed salary, department. Academic and academic professional staff only; no civil service.
- U-M: campus, name, appointment title, appointing department, annual full-time rate, FTR basis (months), appointment fraction, amount from general fund. No tenure column; excludes temporary staff, graduate students and supplemental pay.

Could not verify:
- Gray Book index page (bot.uillinois.edu) is behind a Cloudflare challenge. I read it from the Internet Archive copy of 2026-10-10; the data files on trustees.uillinois.edu loaded directly.
- U-M: HR and budget office pages returned 403. Only the 2024 PDF loaded; the 2025 report was announced 2025-12-09 but I could not locate the file.
- MSU state transparency page is behind an Incapsula check (marked blocked); it may hold a current position list.
- I did not use the browser to get past any of these bot checks. I did send one curl request with a browser user-agent to the Gray Book page before I recognised the challenge; it failed and I did not repeat it.
- Indiana Gateway: I confirmed the units in the form but did not run the report, so export formats and columns come from the Gateway guide and a Purdue Fort Wayne library FAQ.
- UW-Madison folder: owner not shown; "WUU" suggests a campus union, which is my inference. Files not opened.
- Mackinac Center database: MSU is in it; U-M and Wayne State were not in the visible rows.
- Spreadsheets and PDFs were not opened (per the no-download rule) apart from the U-M 2024 PDF, which the fetch tool saved automatically; I read only its header page. Column lists elsewhere come from page descriptions.
- Daily Illini guide says raw data is on GitHub; repo not opened.

Nothing individual-level found: Wayne State. Nothing current found: Cincinnati, Miami (2022 at best), MSU (FY22 at best), Minnesota (request only).

**Message from agent `inv-mountain`:**

Mountain West inventory is written to inventory/mountain.json (valid JSON, 8 states, 16 institutions).

Per state, best access and main source:
- CO: mixed. Colorado State is bulk_download: its own Compensation Report (ir.colostate.edu/compensation-report) has an Excel download, updated monthly, with last name + first initial, job profile, department, FTE, 9-month contract flag and annual salary. CU Boulder is search_only: the official CU Salary Database has title, department, FTE % and base salary but no names (roster ID instead), 100 rows per page, no export. Mines is search_only via OpenTheBooks only.
- UT: bulk_download for both. Transparent Utah's Entity Compensation Downloader (State Auditor) exports CSV/Excel/JSON per entity per fiscal year. Amounts are pay actually received, with benefits included, not base salary.
- AZ: Arizona State is bulk_download via The State Press (news): one JSON file per year, 2012-2025, with name, job, department and salary, but no FTE and no license. University of Arizona is search_only via Arizona Luminaria (news): FY2019-FY2026 with name, title, department and FTE in a Flourish table.
- NM: University of New Mexico is bulk_download: the UNM Sunshine Portal salary book has a CSV button, updated 2026-11-06. New Mexico State is search_only (OpenTheBooks); its own salary book is print-only in the library.
- NV: bulk_download for both, but stale. Transparent Nevada (third party) has CSV per year, and its UNLV and UNR data stop at 2021. Current data needs a records request to NSHE.
- WY: pdf. The UW budget office posts a departmental salary listing for FY2019-FY2027, but it has department, title and salary with no names.
- MT: University of Montana is pdf: an annual reappointment roster (FY27) with name, title/rank, department, base salary and FTE, covering contract faculty and professionals only. Montana State is search_only (OpenTheBooks); its own route is an email request to the data office. The state pay dashboard excludes both campuses.
- ID: bulk_download for both. Transparent Idaho's Pay Rates report has an Export CSV button and is a current snapshot (updated 2026-11-16). The default view filters out Boise State and University of Idaho, so those filters must be removed. Agency is the only org field: no department, no numeric FTE.

Could not verify:
- No bulk file was downloaded or exported anywhere, per the rules, so "bulk_download" means I saw the export control or the data file's headers.
- Utah: whether the universities fill the optional title and department fields; University of Utah's year range (Utah State's dropdown shows FY2021-FY2027).
- Idaho: I saw the university filter chips but did not remove them to confirm the rows appear.
- UNM: the meaning of the "Appt" column (could be FTE or term).
- UW: I opened only the FY2024 PDF; FY2025-FY2027 are assumed to have the same layout.
- State Press: the 2025 file is in the repo but I did not open it; the latest article I loaded covers 2024.
- OpenTheBooks: employer and year filters were loaded for CO, AZ, NM, NV, WY and MT, but I ran no searches, so per-institution year coverage is unconfirmed. Results cap at 10,000 rows per query.
- The NM state Sunshine Portal page failed to load (SSL error), so whether it covers universities is unknown.
- The Coloradoan CSU database and the Daily Wildcat UA databases (2016-17 to 2019-20) are marked search_result_only.
- I did not find or verify any Colorado state portal covering higher ed.

Found nothing official or news-published with names for: Colorado School of Mines, CU Boulder, University of Wyoming, Montana State, New Mexico State, and UNLV/UNR after 2021. For each, OpenTheBooks is the only named online source, and a records request is the real route.

One side effect: WebFetch auto-saved the UW FY2024 PDF into the session tool-results directory; I read its header layout and deleted it, and did the same with the UM roster in the scratchpad.

**Message from agent `inv-southeast`:**

Southeast inventory is written to inventory/southeast.json (valid JSON, 10 states, 25 institutions).

Per state, best access and main source:
- FL: bulk_download. Board of Governors "Right to Know" app (prod.flbog.net), all 12 universities, Spring 2026, Excel download with class title, FTE, funding source, and OPS/adjunct rows. No department.
- GA: bulk_download. Open Georgia yearly TXT files, FY2015-FY2025, name/title/amount paid for every USG institution. No department or FTE; amounts are fiscal-year payments.
- NC: bulk_download. UNC System Salary Information Database, snapshot of 2026-09-30, with department, working title, base salary and Excel export. Permanent employees only.
- WV: bulk_download. State Auditor's WV Checkbook Total Compensation table, calendar 2024, includes WVU. Name, agency and amount only: no job title.
- SC: Clemson bulk_download (its own annual salary files FY2008-FY2026, floor $30,000, separate faculty files). USC search_only via the state salary database, floor $50,000, no export.
- VA: VCU bulk_download (Commonwealth Times FOIA payroll in a public Google Sheet, April 2026, with department). UVA, Virginia Tech, W&M, GMU search_only via the VCIJ/WHRO calendar-2025 database (agency, name, position, gross). The official Commonwealth Data Point has no names or titles. FOIA exempts pay rates of $10,000 or less.
- TN: search_only. UT System Power BI dashboard, as of 2026-01-23: name, title, base salary. The state salary search does not include UT.
- KY: search_only. UK via the Herald-Leader 2023-24 database (stale) and OpenTheBooks; UofL via OpenTheBooks only. The state portal excludes universities.
- AL: search_only. Each university's expenditure database (open.ua.edu, openalabama.auburn.edu, UAB Expenditure Transactions): payment-level rows by payee, no title or department. Auburn's real salary list is behind Auburn login.
- MS: search_only, third party only (OpenTheBooks). The state portal has aggregates only; official data needs records requests.

Worth knowing:
- The VCIJ/WHRO Virginia search tool reads a full CSV (12 MB, plus a 5.7 MB higher-ed subset) served without authentication. I recorded it as search_only because no download is offered and no reuse terms are stated; whether to pull the CSV is your call.
- No official source found at all for Ole Miss, Mississippi State, or Louisville; W&M and GMU have only the statewide news database.

Not verified:
- I ran no exports or downloads, so row caps (UNC export, FL download) and the Clemson and VCU file column layouts are unconfirmed. A scripted request for a Clemson file returned 403.
- UA, Auburn and UAB expenditure forms were loaded but no search was run.
- OpenPayrolls is behind a Cloudflare CAPTCHA (marked blocked). OpenTheBooks was loaded for AL, KY and MS only; Mississippi State rows there were not confirmed, and the WV entry is search_result_only.
- UVA union table (ucwva.org): saw column headers, not rows; the year looks like about 2023.
- Not listed because I could not confirm they are live: News & Observer UNC database, The State's USC database, Richmond Times-Dispatch state salaries, UF Institutional Research salary PDFs (404). Virginia Tech's printed salary book is noted but is library-only.
- Records-request portals for the MS universities and UofL were not located.

**Message from agent `inv-northeast`:**

Northeast inventory is written to inventory/northeast.json (valid JSON, 11 states, 20 institutions). Your exemption hunch holds for Pennsylvania and Delaware.

Per state, best access and main source:
- ME: bulk_download. UMS "Regular Employee Compensation Report, November 2026", an Excel workbook on SharePoint linked from maine.edu/human-resources/reports. It opened without login, but I did not read its columns; the 2021 PDF edition had campus, dept ID, title, base salary, FTE and AY/FY appointment.
- NH: pdf. USNH salary book (List of Base Pay as of 06/30/2026), with 2022 to 2026 linked. Campus, name, title, FTE, base pay; no department.
- VT: pdf. UVM List of Base Pay, FY2026, archive back to 2009-10. Name, title, base pay only; no FTE or appointment length.
- MA: bulk_download. CTHRU Statewide Payroll (Socrata CSV/API), 2009 to 2026. All of UMass is one department, but each record has a campus label (Amherst, Lowell). Title, annual rate, and pay actually received; no department.
- RI: bulk_download. State Transparency Portal payroll, with a "Download all records" CSV and "U R I" as a department. It is stale: last updated October 9, 2025.
- CT: bulk_download. Comptroller Open Payroll (openpayroll.ct.gov), 2010 to 2026, with UConn as its own agency. I checked it through the site's JSON endpoints, not a browser.
- NY: search_only. SeeThroughNY (Empire Center, third party), latest year 2025. Test searches returned records for Buffalo, Stony Brook, Binghamton, Albany, and CUNY City College / Graduate Center. Title, pay rate, total pay; no department. No official bulk source found.
- NJ: records_request. Rutgers and NJIT are absent from both state payroll datasets on data.nj.gov (I listed the agencies and authorities). OPRA is the only route.
- PA: pdf, but only a partial list. Penn State, Pitt and Temple are outside ordinary Right-to-Know requests. Each publishes an annual Chapter 15 report with officers plus the top 200 non-officer salaries (top 25 before FY2024), which will contain few if any teaching faculty.
- DE: none_found. 29 Del. C. 10002(l) limits UD public records to documents on spending public funds. No salary list of any kind was found.
- MD: College Park is bulk_download through the Diamondback Salary Guide, a student-newspaper republication of the university's spreadsheet with an open paginated JSON API, 2013 to 2025, including division, department, title and salary. UMBC is records_request only.

Could not verify:
- **PA law change:** I did not read the act behind the 25-to-200 change. Pitt calls it "Act 29"; HB 1556 of 2023 is the likely vehicle. A sponsor press release says the universities are now "fully under" the law, which their own 2025 and 2026 filings contradict.
- **PA report columns:** I read only the introduction of Penn State's report and only the index pages for Pitt and Temple, so the columns in the top-200 lists are unknown.
- **State portals not loaded:** PennWATCH returned 404 and TransparentNH was not opened; their exclusion of university employees rests on news reports. I did not look for state portals in ME or VT.
- **RI and CT fields:** I did not see RI result rows or the CSV, so whether it has job title is unknown. The CT title and annual-rate fields should be confirmed in a browser.
- **SeeThroughNY terms:** the terms-of-use address I tried returned 404, so the terms are unread.
- **Records-request pages:** the Rutgers, NJIT, UMD and UMBC request pages were seen only in search results.
- **Blocked sites:** the Baltimore Sun state salary database returned 502, and the Asbury Park Press DataUniverse higher-ed page showed "Site being updated".

Nothing usable online for: University of Delaware, Rutgers, NJIT and UMBC. The three Pennsylvania schools have only the top-200 lists.

- Ran: Validate the regional inventory files and count access levels
- Wrote `scripts/build_summary.py`

### Claude

Five of the six regions are back (93 institutions); the South Central agent, which covers Texas, is still running. I've written a merge script and will build the combined table once that last file lands.

Interim picture from the five regions, by best available route per school:

| Best access | Schools |
|---|---|
| Bulk download | 49 |
| Search form only | 27 |
| PDF | 10 |
| Records request | 6 |
| Nothing found | 1 (Delaware) |

- **Bulk download overstates usability.** Many of those sources lack department, FTE, or a base salary rate. UC is the biggest case: no UC source gives department, FTE or base rate, only calendar-year earnings by payroll title and campus.
- **Gray Book-quality sources are rare.** The ones with title, department, base rate and FTE or appointment basis so far: Illinois, Michigan, Oregon, Oregon State, Colorado State, the UNC system, Montana, and the Maryland student-paper database.
- **Closed or nearly closed:** Penn State, Pitt and Temple (top 200 salaries only), Delaware, Rutgers, NJIT, Minnesota, Wayne State, UMBC and Alaska need records requests or have nothing.

The agents downloaded no datasets, so most column lists come from page descriptions, not from the files themselves.

**Message from agent `inv-southcentral`:**

South Central inventory is written to inventory/southcentral.json (valid JSON, 9 states, 17 institutions). Bulk data exists for KS, NE, OK and TX; MO is a clean PDF; AR, ND and SD are search-only; LSU needs a records request.

Per state:
- MO: pdf. UM System annual salary report on MOspace covers all four campuses (Columbia and S&T included), 2013-14 to 2025-26. Columns are name, W-2 gross, business unit, department, job title and salary rate. The Post-Dispatch Public Pay database is a searchable secondary source.
- KS: bulk_download. KanView Data Download Center, FY2012 to FY2026, includes KU and K-State. It has name, job title and total gross pay, but no department.
- NE: bulk_download. University of Nebraska "Budgeted Employees as of July 1" XLSX, 2026-27, system-wide. I confirmed the file exists but did not open it, so the columns are unverified.
- ND: search_only, and weak. The OMB Employee Compensation dashboard covers universities but has no employee names, only position description and number with monthly amounts. No named source was found for NDSU or UND.
- SD: search_only, and weak. The Open SD salary lookup includes Board of Regents staff (one test search), but it is one name at a time and shows no campus or department.
- OK: bulk_download. The data.ok.gov monthly payroll CSVs include OU and OSU (confirmed through the API), but have no title or department, and only last name plus initials.
- AR: search_only. BudgetUA covers Fayetteville, FY2013 to FY2027, with name, title, unit and budgeted salary for the unrestricted budget only. The state portal has CSV export but includes no universities.
- LA: records_request. Louisiana Checkbook payroll does not list LSU among covered bodies, and the LSU Digital Commons salary series loaded empty.
- TX: bulk_download through a third party. The Texas Tribune explorer is still maintained (updated Oct. 1, 2026, with a CSV) but has covered state agencies only since May 2020. The best route now is texascollegesalaries.com, a volunteer site that files Public Information Act requests two to three times a year and posts a statewide CSV (22.5 MB, May 2026) with name, title, department and base salary. It covers all five Texas institutions; Texas Tech's data is older (10/2025). I found no official published list for any of them.

Could not verify:
- OpenPayrolls (bot check) and the Arkansas Democrat-Gazette college database (403) were blocked. OpenPayrolls is mentioned in notes only.
- The Oklahoma Watch university salary database host no longer resolves.
- Whether the Missouri Accountability Portal includes UM.
- Whether ND's Mass Download includes payroll.
- The LSU public records page was seen in search results only.
- No records-request page was verified for ND or SD.
- The Arkansas "FY2027 Budget Book" PDF was not opened; it may lift Arkansas to pdf access.
- Texas A&M's count on Texas College Salaries (about 10,600) looks low, so some A&M System units may be listed separately.

Nothing with names was found for NDSU, UND (print budget in the library only) or LSU. SDSU has only the per-name lookup.

One caution for the other agents: the session scratchpad is shared. My fetch helper there was overwritten mid-run by another agent's file of the same name, so a per-agent subdirectory is safer.

- Ran: Build the merged summary table and tally access and field coverage

### Claude

The survey is complete: all six regions are in, covering 110 public universities across all 50 states, and merged into `inventory/summary.csv` (one row per school, describing its best source).

Some individual salary data is reachable online for most of these schools, but only about a quarter have a source good enough for a teaching-faculty comparison without extra work.

## Accessibility

| Best route | Schools |
|---|---|
| Bulk download | 59 |
| Search form only | 31 |
| PDF | 12 |
| Records request | 7 |
| Nothing found | 1 |

## What the Sources Contain

- **Usable as is (29 schools):** the best source has title, department and a base salary rate. Of these, 13 are bulk downloads, 9 are search-only and 7 are PDFs.
- **Closest to the Gray Book (7 schools):** Illinois (Urbana and Chicago), Michigan, Oregon, Oregon State, Colorado State and Montana also give FTE and the 9- versus 12-month basis. Ohio State has FTE but not appointment basis.
- **Bulk but thin (37 of the 59):** these lack department, and many report gross earnings rather than a salary rate. UC, Washington, Georgia, Florida, Massachusetts, Kansas, Indiana and Utah are in this group.
- **Texas:** UT has no official equivalent of the Gray Book. The best route is texascollegesalaries.com, a volunteer site that files records requests and posts a statewide CSV with name, title, department and base salary. The Texas Tribune explorer has covered only state agencies since 2020.
- **Closed or nearly so:** Delaware (nothing found); Penn State, Pitt and Temple (top 200 salaries only); Rutgers, NJIT, Minnesota, Wayne State, UMBC, LSU and Alaska (records request only).

## Caveats

- **Field lists are mostly unconfirmed.** The agents downloaded no datasets, so columns usually come from page descriptions or a file header.
- **Much of it is third-party.** Texas, Wisconsin, Arizona State, Maryland and VCU depend on student papers, news outlets or volunteers, with unclear reuse terms and no guarantee of upkeep.
- **Missing department is not always fatal.** UC and Florida titles encode the faculty series, so teaching-track faculty can still be identified, just not by field.
- **The school list was my own pick**, not drawn from a published ranking.

## Next Step

I'd recommend the pilot now: actually pull the data for four or five schools with different source types (Illinois, Michigan, UT Austin, the UNC system, and UC as the hard case) and see whether teaching-track titles can be identified and salaries put on a common basis.

That means downloading the files, including the third-party Texas CSV, so tell me whether you're comfortable with that and whether raw downloads should be committed or kept out of Git.

The per-school detail, including every secondary source and what each agent could not verify, is in the six regional JSON files in `inventory/`. Nothing is committed yet.


That last message is just the South Central agent confirming it has finished; its results were already included in the merged table and the summary above, so nothing changes.

All six agents are now idle and the survey stands as reported: 110 schools in `inventory/summary.csv`, 29 of them with a source that has title, department and base salary.

I'm waiting on two decisions from you before starting the pilot:

- **Downloading:** whether to pull the actual files for the pilot schools (Illinois, Michigan, UT Austin, the UNC system, and UC), including the third-party Texas CSV.
- **Raw data in Git:** whether downloaded files are committed or kept out of the repository.

### User

Great start! Let's pull the CSVs and try to maintain raw data in this repository. Commit those files here; the repo will stay private.

- Ran: Print the inventory entries for the five pilot schools
- Ran: Download the Illinois, Michigan and California State Controller files
- Ran: Inspect the California block page and list the Texas data folder
- Ran: Download the Texas College Salaries statewide CSV and preview its header
- Ran: Fetch the UNC salary database page and list its form controls
- Ran: Read the UNC welcome text, click through, and list the search form controls
- Ran: Read the UNC page script that handles search and Excel export
- Ran: Find the script behind the UNC export button
- Ran: Read the UNC site script to find the export request
- Ran: Export the UNC-Chapel Hill and NC State salary spreadsheets

### Claude

Pulling the pilot files now: Illinois, Michigan and Texas are downloaded; the UNC export returned a web page instead of a spreadsheet, so I'm sorting that out, and California is still to do.

- Ran: Check what the UNC export returned and remove the bad files
- Ran: Read the UNC export waiting page to see how the file is delivered
- Ran: Request the two UNC exports, wait for each build, and download them


My script misread the UNC build number, so the export requests went through but the downloads didn't; fetching those two already-built files now.

- Ran: Download the two UNC export files that were already built
- Ran: Check whether the Transparent California page and its CSV link load
- Ran: Look for the CSV download link and the site's robots rules
- Loaded the `claude-in-chrome` skill
- Browser: tabs context
- Browser: opened https://gcc.sco.ca.gov/Reports/RawExport.aspx
- Browser: find
- Browser: computer
- Browser: computer
- Ran: Check the Downloads folder for the new file
- Ran: Move the California file into the repository and preview its contents
- Browser: opened https://transparentcalifornia.com/salaries/2025/university-of-california/
- Browser: find
- Browser: computer
- Browser: computer
- Browser: computer
- Ran: Check the Downloads folder for the new file
- Browser: computer
- Browser: computer
- Ran: Check the Downloads folder again
- Browser: find
- Browser: computer
- Browser: computer
- Browser: javascript tool
- Ran: Check the Downloads folder again


Still on the Transparent California file: two clicks on its download button produced nothing, so I'm checking once whether the site wants a sign-in before I set it aside.

- Browser: javascript tool
- Browser: find
- Browser: computer
- Browser: computer
- Browser: computer
- Browser: javascript tool
- Ran: Check the Downloads folder again
- Browser: tabs close
- Ran: Write the provenance manifest with checksums and sanity-check the Texas and California files
- Ran: Commit the raw data and provenance manifest


Raw data for all five pilot sources is downloaded and committed, about 40 MB in total. The one file I could not get is the Transparent California CSV, which is the only UC source with names.

| Source | Files | Notes |
|---|---|---|
| Illinois Gray Book 2026-27 | Urbana and Chicago DOCX, plus the explanatory notes | Dated 2026-08-24 |
| Michigan salary disclosure | 2024 PDF | The 2025 file has not been located; the 2026 one is due in December |
| Texas College Salaries | Statewide CSV, 170,129 rows | 19,390 rows for UT Austin; every Texas public institution is in the file |
| UNC System | One XLSX each for UNC-Chapel Hill and NC State | Snapshot of 2026-09-30 |
| California State Controller | 2025 UC ZIP (119 MB CSV inside) | 357,167 rows, no names, no department |

- **Not everything is a CSV.** Illinois is Word, Michigan is a PDF and UNC is Excel, so those need parsing before they are usable tables.
- **Provenance:** `data/sources.csv` lists each file's URL, retrieval date, coverage and SHA-256 checksum.
- **Transparent California:** the download button did nothing in three tries, with an ad-free promotion dialog that would not dismiss. The State Controller file covers the same UC employees without names, which is enough for a pay comparison by title.
- **California needed a real browser.** The State Controller's site blocks scripted downloads, so I fetched that file through Chrome.
- **UNC scope:** I exported only the two campuses in our list, not all 17.

The commit contains only `data/`. `CLAUDE.md`, `.gitignore`, `inventory/` and `scripts/` are still uncommitted, since you asked for the data files specifically; say the word and I'll commit those too.

Next is the pilot itself: parse these five into a common table and see how well teaching-track titles can be picked out at each school.

### User

Sounds good! Let's continue.

- Ran: Create a virtual environment and inspect the layout of the Illinois, UNC and Michigan files
- Ran: Examine row shapes in the Gray Book and column positions in the Michigan PDF
- Ran: Read the Gray Book explanatory notes for the meaning of its codes
- Wrote `scripts/normalize.py`
- Ran: Parse the Illinois, Texas, UNC and California sources
- Ran: Parse the Michigan PDF
- Ran: Check institution counts and list the most common teaching-related titles per source
- Ran: List teaching-related titles at the remaining Texas schools and across UC
- Ran: Fix the Texas institution names, re-parse, and list Texas A&M teaching titles
- Ran: Check appointment-length and category fields in the UNC data and codes on Illinois teaching rows
- Ran: Drop the mistaken UNC months field, re-parse UNC, and check Michigan progress
- Ran: List faculty-related titles in the Michigan rows parsed so far
- Wrote `scripts/classify.py`
- Ran: Check whether the Michigan parse has finished
- Ran: Run the classifier and print the summary for a sample of schools
- Ran: Check whether the Michigan parse has finished

### Claude

The pipeline works end to end for four sources, and the Michigan PDF is on its last pages. Once it finishes I'll rerun the classifier with Michigan included and report the full comparison.

- Ran: Rerun the classifier with Michigan included and print the Michigan summary
- Edited `CLAUDE.md`


The pilot runs end to end: all five sources are parsed into a common table, and a per-school title mapping picks out teaching-track and tenure-line faculty at 21 campuses. About 34,900 faculty are classified, roughly 11,000 of them teaching-track.

## First Comparison

These are median 9-month-equivalent salaries, across all fields, with tenure-line medians as a baseline:

| School | Teaching Asst | Teaching Assoc | Teaching Full | Lecturer | Tenure-line Asst | Tenure-line Full |
|---|---|---|---|---|---|---|
| Illinois (Urbana) | $88,266 | $101,798 | $125,656 | $72,614 | $102,538 | $174,338 |
| Michigan (Ann Arbor) | n/a | n/a | n/a | $71,931 / $92,316 | $110,289 | $180,000 |
| UT Austin | $60,936 | $74,471 | $109,000 | $64,609 | $114,359 | $193,348 |
| Texas A&M | $74,000 | $86,054 | $104,412 | $62,906 | $107,708 | $176,911 |
| UNC-Chapel Hill | $72,934 | $80,135 | $86,528 | n/a | $127,308 | $182,651 |
| NC State | $75,141 | $87,752 | $110,535 | $50,000 | $104,157 | $153,306 |
| UC Berkeley | $129,358 | $148,750 | $182,283 | $82,646 | $131,071 | $236,267 |

Michigan has no professorial teaching titles; its two lecturer figures are Lecturer I–II and Lecturer III–IV. Berkeley's lecturer figure is continuing lecturers only.

## How Far to Trust It

- **Illinois and Michigan are solid.** Both give a full-time rate and the service months, so the 9-month conversion is exact.
- **Texas and UNC are annual rates with no service months.** A 12-month appointment looks like a higher salary than it is. Texas has a full-time flag, which I used; UNC has nothing, so part-time faculty may pull its numbers down.
- **California is earnings, not rates.** Berkeley's figures are what people were paid in 2025, so part-timers and mid-year hires drag them down and summer pay pushes them up. Non-continuing UC lecturers are unusable for this reason (Berkeley median $13,446).
- **Fields are mixed.** These medians blend engineering with humanities, and medical schools inflate some tenure-line figures (UNC-Chapel Hill especially). A by-department comparison is the obvious next cut and is possible everywhere except California.
- **Years differ.** Michigan is 2024-25; Illinois is 2026-27; the rest are 2025 or 2026.
- **Tenure-line is undercounted.** I matched only plain Assistant, Associate and full Professor titles, so named chairs and department heads are left out.
- **Title rules are a first pass.** I built them from the most common titles at each school and have not spot-checked the rarer ones or the 9-month conversion against known cases.

## State of the Repository

Only the raw data is committed. `CLAUDE.md`, `.gitignore`, `inventory/` and `scripts/` are still uncommitted, as is `data/processed/` (about 55 MB of derived tables, including names). Tell me whether to commit the code and inventory, and whether the processed tables should be committed or ignored as regenerable.

Next I'd add the by-department cut, starting with CS and a few other fields, since that is what makes the cross-school comparison meaningful.

### User

Thanks! Can we try to do equivalent rank comparisons? Meaning, Assistant tenure-line v. Teaching Assistant? At some institutions they may only have Lecturers and Senior Lecturers; I'd map those to Assistant and Associate tenure-line, to be generous. And is there some way to quantify the level of unfairness or underpay, something like a Gini coefficient or something?

- Wrote `scripts/compare.py`
- Ran: Run the rank-equivalent comparison and print the results

### Claude

I ran the equivalent-rank comparison at all 21 campuses. Teaching-track faculty earn less than same-rank tenure-line colleagues in the same department everywhere I could measure it, from about 57 cents on the dollar at UT Austin to 83 cents at Illinois. UC is the exception at the junior ranks, where pay is close to parity, but that comparison could not be made within departments.

## On the Gini Idea

A Gini coefficient measures inequality within one group, so it doesn't directly capture a gap between two groups. Two measures do the job together:

- **Pay ratio:** teaching pay as a share of tenure-line pay at the same rank. This is the size of the gap, in cents on the dollar.
- **Separation index:** take every same-rank pair of one teaching and one tenure-line person and ask who earns more. The index is 0 if it's a coin flip, and 1 if the tenure-line person always earns more. This is the Gini index of a two-group comparison, so it is the closest thing to what you asked for.

I computed both within departments, which removes field mix: each teaching faculty member is compared only with tenure-line colleagues of the same rank in their own department.

## Results, All Ranks Combined, Within Department

| School | Teaching titles | Teaching faculty matched | Pay ratio | Separation |
|---|---|---|---|---|
| Illinois (Urbana) | Teaching professor | 251 | 0.83 | 0.86 |
| Illinois (Chicago) | Teaching professor | 18 | 0.89 | 0.90 |
| NC State | Teaching professor | 243 | 0.77 | 0.94 |
| Houston | Instructional professor | 127 | 0.76 | 0.87 |
| Michigan (Flint) | Lecturer | 138 | 0.73 | 0.97 |
| Michigan (Dearborn) | Lecturer | 159 | 0.71 | 1.00 |
| Michigan (Ann Arbor) | Lecturer | 846 | 0.69 | 0.73 |
| Texas Tech | Lecturer | 177 | 0.69 | 0.94 |
| Texas A&M | Instructional professor | 375 | 0.68 | 0.95 |
| UNC-Chapel Hill | Teaching professor | 312 | 0.66 | 0.93 |
| UT Dallas | Professor of instruction | 249 | 0.60 | 0.98 |
| UT Austin | Professor of instruction | 288 | 0.57 | 0.98 |

- **The gap widens with rank where teaching faculty have professorial titles.** At Illinois (Urbana) the ratio is 0.85 for assistant, 0.83 for associate and 0.72 for full; at UT Austin it is 0.56, 0.58 and 0.49. At the Michigan campuses and Texas Tech, where lecturers stand in for the ranks, the ratio is flat or rises slightly.
- **Separation is near its ceiling almost everywhere.** In a typical department, nearly every tenure-line person out-earns every same-rank teaching colleague. That makes it a poor ranking tool here; the ratio discriminates between schools better.
- **Lecturer mapping:** Michigan and Texas Tech have no professorial teaching titles, so Lecturer is compared with Assistant and Senior Lecturer with Associate, as you suggested. For Michigan I treated Lecturer I–II as the junior rank and III–IV as the senior one.

## UC, Institution-Wide Only

UC data has no department, so these ratios compare medians across the whole campus:

| Campus | Assistant | Associate | Full |
|---|---|---|---|
| Berkeley | 0.99 | 0.94 | 0.77 |
| San Diego | 0.88 | 0.89 | 0.76 |
| Irvine | 0.90 | 0.99 | 0.85 |
| Davis | 1.04 | 1.03 | 0.89 |
| Santa Barbara | 0.99 | 0.97 | 0.81 |

UC's Professor of Teaching series sits on the same salary scale as the regular professor series, which fits near-parity at the junior ranks. These are earnings and the groups are small (10 to 60 people per rank), so treat them as indicative.

## Cautions

- **Texas and UNC numbers may overstate the gap.** Neither source gives service months, and the Texas site warns that schools report 9-month salaries inconsistently. If tenure-line salaries include 12-month appointments more often, the ratio is biased down. Illinois and Michigan do not have this problem.
- **Schools with both tracks:** where a school has teaching professors and lecturers (Illinois, UT, A&M, NC State), only the teaching professors are in this comparison. Adding lecturers would lower those ratios.
- **Small departments are dropped.** A teaching faculty member is matched only if their department has at least two tenure-line faculty at the same rank.
- **Rank is not seniority.** Same rank does not mean same years of service, and none of these sources except Texas gives a hire date.

The full table, including per-rank rows for every campus, is in `data/processed/rank_comparison.csv`, produced by `scripts/compare.py`. Code and processed tables are still uncommitted.

### User

Yeah, fair enough. Still, clear picture here, eh?

### Claude

Yes, the direction is about as clear as this kind of data gets. Across twelve campuses in four states, with different sources and different title systems, the same-rank, same-department gap never closes, and at Illinois and Michigan, where the salary basis is exact, it is still 17 to 31 cents on the dollar.

The widening at full rank is the part I find most telling: at the schools with professorial teaching titles, promotion closes none of the gap, so a teaching full professor is further behind than a teaching assistant professor.

Two things the data cannot say on its own:

- **Magnitude at Texas and UNC.** The gap there is real, but the 57 to 68 cent figures could be several points too low because of the unknown mix of 9- and 12-month appointments.
- **Whether it is unfair.** The numbers show the gap, not the reason. A defender would point to different job expectations and different outside markets. UC is the useful counterexample: it puts teaching professors on the same scale and gets near-parity at the junior ranks, so the gap is a policy choice, not something inherent to the role.

If you want to make the case to someone, the by-field cut is still worth doing: showing the gap inside CS specifically, at named peer departments, is harder to wave away than an all-fields median.

### User

At nearly every institution, it's teaching that generates the revenue that pays both teaching-focused and research-focused salaries. Teaching faculty pay the salaries of their research-focused colleagues. More detailed analysis of my school at Illinois makes that very clear. As far as the market, universities _create_ the market for teaching-focused faculty! If they decided to pay better, it's very likely that they would get better instructors. But I agree that, with better pay can and should come stronger expectations as far as educational innovation. Oh, hey, another thought: can we broaden this to Canada, and try to get data for places like UBC and the University of Toronto, both of which have teaching faculty titles? I've also put a XLSX sheet in /tmp/ which you may want to use to see about other ideas for institutions to include.

- Ran: Find the spreadsheet in /tmp
- Ran: Read the sheet names, sizes and first rows of the survey spreadsheet
- Ran: List the survey's column headers and the institutions with their teaching-track titles
- Ran: Copy the survey spreadsheet into the repository so it outlives /tmp
- Searched the web: Ontario public sector salary disclosure 2025 all sectors CSV download universities
- Searched the web: UBC Statement of Financial Information schedule of remuneration employees earning over $75,000 PDF 2026
- Searched the web: UBC faculty salary data by rank title individual "Professor of Teaching" salaries public database
- Ran: Look for the download link on Ontario's salary disclosure page and the UBC report link
- Ran: Find the actual Ontario data file addresses and the UBC report file
- Ran: Read Ontario's file index to find the 2025 CSV address
- Ran: Download the Ontario 2025 file and UBC's financial report, then inspect their contents
- Ran: List teaching-stream titles at four Ontario universities and locate the salary schedule in the UBC report
- Ran: Add Ontario to the parser and title rules, rerun the pipeline, and print the Ontario comparison
- Ran: Fix the Ontario title rule, rerun the pipeline, and print the Ontario comparison
- Ran: Fix department parsing, update the provenance manifest, rerun, and commit the two new raw files

### Claude

Canada works for Ontario but not, so far, for UBC. The survey sheet is also useful: it gives the exact teaching-track titles for 56 CS departments.

## Ontario

Ontario publishes one CSV a year naming every public-sector employee paid $100,000 CAD or more, with employer and job title. It covers every Ontario university, and the titles mark the teaching stream explicitly at Toronto, Waterloo and York.

| School | Rank | Teaching | Tenure-line | Pay ratio | Separation |
|---|---|---|---|---|---|
| Toronto | Assistant | 287 | 458 | 0.86 | 0.46 |
| Toronto | Associate | 188 | 548 | 0.92 | 0.32 |
| Toronto | Full | 159 | 1,283 | 0.83 | 0.50 |
| Waterloo | Assistant | 73 | 183 | 0.88 | 0.39 |
| Waterloo | Associate | 163 | 436 | 0.93 | 0.23 |
| York | Assistant | 35 | 164 | 1.00 | 0.08 |
| York | Associate | 67 | 484 | 0.84 | 0.53 |

Toronto's figures are within department, because its titles carry the department; Waterloo and York are campus-wide.

- **Toronto looks much better than the US schools.** Its 0.87 overall ratio beats every US campus measured within department, and the separation index of 0.46 means teaching-stream faculty quite often out-earn tenure-line colleagues at the same rank, which almost never happens in the US data.
- **The $100,000 floor flatters these numbers.** Anyone paid less is missing, and those are more likely to be teaching-stream, so the true gap is somewhat larger. At Toronto the effect looks modest: the lowest tenth of teaching-stream assistant professors sits near $109,000, not bunched at the floor.
- **These are earnings in Canadian dollars**, not salary rates. Currency does not affect the ratios.
- **McMaster cannot be done.** Its teaching-track faculty carry plain professor titles, so they cannot be told apart.

## UBC

UBC's annual financial report lists everyone paid over $75,000 CAD, but with name and amount only: no title and no department. I downloaded it (148 pages of names), but on its own it cannot identify Professors of Teaching.

Two ways forward: match names against department faculty pages, which is workable for a single department like CS, or file a BC freedom of information request for rank and department. The first is something I can try if you want it.

## The Survey Sheet

I copied it to `data/reference/` since `/tmp` gets cleared. Of its 56 departments:

- **Already analyzed (13):** Illinois (both campuses), Michigan, UT Austin, Texas A&M, NC State, Toronto, and the six UC campuses.
- **Public with a usable source in the inventory (about 20):** the strongest are Oregon and Iowa, which have base salary and department. Wisconsin, UMass Amherst, Washington, Florida, South Florida, Utah, Georgia and Kansas State have bulk data with thinner fields. Virginia, Virginia Tech, George Mason, Arizona, Colorado Boulder, Stony Brook and Tennessee are search-only.
- **Closed (3):** Penn State, Delaware and Minnesota.
- **Private (15):** CMU, Stanford, Northwestern, Duke and the rest publish nothing.

Its real value is the title column: it tells me what each school calls its teaching track, which is the hard part of adding a school.

## On Your Argument

Your market point shows up in this data: UC and Toronto pay their teaching faculty close to parity on a shared scale and still staff those roles, so the 57 to 70 cent ratios elsewhere are a choice. The revenue argument can't be tested from salary files alone, but it could be with tuition and credit-hour data by instructor type, if your Illinois analysis is something you want to bring in.

## Repository

I committed the two new raw files and the updated provenance list. Scripts, inventory, processed tables, `CLAUDE.md` and the survey copy are still uncommitted.

Next I'd add the survey's public schools that have good sources, starting with Oregon, Iowa, Wisconsin and Washington, and do the CS-only cut using the survey's titles.

Sources:
- [Ontario public sector salary disclosure 2025](https://www.ontario.ca/public-sector-salary-disclosure/2025/all-sectors-and-seconded-employees/)
- [UBC 2026 Statement of Financial Information announcement](https://finance.ubc.ca/news/2026-statement-of-financial-information-sofi-now-available/)
- [UBC FY26 Statement of Financial Information (PDF)](https://vpfo-finance-2024.sites.olt.ubc.ca/files/2026/10/FY26-UBC-Statement-of-Financial-Information.pdf)

*The session ran out of context here and continued from an automatic summary, which is not reproduced.*

### User

Sounds good! Let's continue this project. I do think that, if possible, we want to look separately at the situation for teaching faculty generally but also within the same department, since there can frequently be significant pay disparities between departments. I'd look at this across institutions and not really over time, using the latest data available. Thanks! This might help spur some change or at least attract attention to the issue.

- Ran: Check repo state and list inventory sources with bulk or PDF access
- Ran: Print inventory notes for candidate sources
- Ran: Probe download endpoints for seven new sources
- Ran: Download Ohio State, New Mexico, Arizona State and Iowa files; probe Maryland, Oregon and Colorado State
- Ran: Find Colorado State link and Maryland paging; download Oregon PDF

### Claude

Pulling new sources that have both title and department: Ohio State, New Mexico, Arizona State, Iowa and Oregon are downloaded; working out Maryland's paging and Colorado State's export next.

- Ran: Read the Maryland salary API's parameter documentation
- Ran: Look for a page-size parameter on the Maryland API
- Ran: Page through the Maryland salary guide API for 2025
- Ran: Inspect columns and faculty titles in Ohio State, Arizona State and New Mexico files
- Loaded the `commitall` skill
- Ran: Show git state, sizes of untracked paths, and print statements in scripts
- Asked the user: I'll commit CLAUDE.md, .gitignore, inventory/, scripts/ and data/reference/ (the survey sheet) now, and the new raw downloads once their provenance rows are written. What should happen to data/processed/ (68 MB of parsed tables with names, fully regenerable from raw by the scripts)?
- Ran: Ignore processed data and commit instructions, inventory, scripts and reference sheet in four commits
- Ran: Inspect Iowa salary book columns and titles, and the Oregon PDF layout
- Ran: Find the university rows and titles in the Iowa salary book
- Ran: Inspect Iowa university rows, sub-organizations and titles


Committed the scripts, inventory and reference sheet (processed tables are now ignored). Now checking title vocabularies at Ohio State, Oregon and Iowa before writing their parsers.

- Ran: Recompress the Iowa file and list salary formats and faculty titles for Iowa, Ohio State and Oregon
- Ran: Add five parsers to normalize.py, run them, and check Oregon ranks


Parsers for Ohio State, New Mexico, Arizona State, Iowa and Oregon are written and run; adding their title rules and rerunning the comparison now.

- Ran: Add title rules for five new sources and rerun classify and compare
- Ran: Probe Wisconsin, Missouri, VCU, Florida and Massachusetts sources
- Ran: Download Wisconsin and VCU spreadsheets; locate Missouri and Massachusetts data
- Ran: Fetch Wisconsin data dictionary and UMass 2025 rows, list Missouri reports, inspect Wisconsin and VCU sheets
- Ran: Tidy VCU files and list Missouri report bundles
- Ran: List faculty titles in Wisconsin, VCU and UMass files
- Ran: Download the Missouri salary report and inspect its layout
- Ran: Add Wisconsin, Massachusetts, Missouri and Maryland parsers and list their faculty titles


Wisconsin, UMass, Missouri and Maryland are parsed; adding their title rules and rerunning the comparison.

- Ran: Add title rules for four more sources and rerun classify and compare
- Ran: Drop Maryland lecturers, add an all-ranks campus-wide ratio, rerun, and print all institutions
- Ran: Record provenance for new raw files, update project notes, and stage everything
- Ran: Commit new raw data and script changes in two commits


Twelve more campuses are in, including Wisconsin, and every campus now has both views: campus-wide and within the same department. The pattern holds: outside California and Ontario, teaching faculty typically earn 55 to 85 cents per dollar of a same-rank tenure-line colleague.

The pay ratio is teaching-track pay per dollar of same-rank tenure-line pay, with all ranks pooled. "Within department" compares each person only with tenure-line colleagues in their own department.

## Campuses With Department Data

| Campus | Teaching faculty | Campus-wide | Within department |
|---|---|---|---|
| UT Austin | 361 | 0.55 | 0.57 |
| Ohio State (lecturers) | 685 | 0.55 | 0.58 |
| UT Dallas | 269 | 0.57 | 0.60 |
| Wisconsin | 549 | 0.63 | 0.61 |
| Oregon | 343 | 0.64 | 0.64 |
| UNC-Chapel Hill | 348 | 0.54 | 0.66 |
| Missouri-Kansas City | 124 | 0.79 | 0.67 |
| Texas A&M | 414 | 0.67 | 0.68 |
| Texas Tech (lecturers) | 222 | 0.66 | 0.69 |
| Michigan (lecturers) | 1,094 | 0.66 | 0.69 |
| Arizona State | 636 | 0.66 | 0.70 |
| Michigan-Dearborn (lecturers) | 245 | 0.59 | 0.71 |
| Michigan-Flint (lecturers) | 216 | 0.73 | 0.73 |
| Missouri S&T | 75 | 0.72 | 0.76 |
| Houston | 160 | 0.75 | 0.76 |
| NC State | 294 | 0.72 | 0.77 |
| Missouri (Columbia) | 408 | 0.84 | 0.78 |
| New Mexico (lecturers) | 297 | 0.79 | 0.82 |
| Illinois Urbana-Champaign | 279 | 0.84 | 0.83 |
| Missouri-St. Louis | 121 | 0.77 | 0.85 |
| Toronto | 634 | 0.87 | 0.87 |
| Illinois Chicago | 37 | 0.80 | 0.89 |

"Lecturers" marks campuses with no professorial teaching titles, where Lecturer is compared with Assistant Professor and Senior Lecturer with Associate.

## Campuses Without Department Data

| Campus | Teaching faculty | Campus-wide |
|---|---|---|
| Iowa State | 373 | 0.59 |
| Iowa | 277 | 0.61 |
| UMass Boston (lecturers) | 195 | 0.71 |
| UCLA | 24 | 0.76 |
| UMass Dartmouth | 128 | 0.77 |
| UMass Amherst (lecturers) | 489 | 0.79 |
| UMass Lowell | 115 | 0.83 |
| Northern Iowa | 37 | 0.84 |
| UC San Diego | 165 | 0.86 |
| York | 108 | 0.89 |
| UC Irvine, Berkeley, Santa Barbara | 39 to 92 | 0.90 to 0.91 |
| Waterloo, UC Santa Cruz | 236, 50 | 0.92 |
| UC Merced, Riverside | 39, 73 | 0.94, 0.96 |
| UC Davis | 63 | 1.01 |

## What the Two Views Show

- **Department mix is not the explanation.** At most campuses the two ratios are within a few points of each other, so the gap is not caused by teaching faculty sitting in lower-paid fields.
- **Where they differ, it goes both ways.** UNC-Chapel Hill rises from 0.54 to 0.66 within department, while Missouri (Columbia) falls from 0.84 to 0.78 and Kansas City from 0.79 to 0.67.
- **Inside a department the ordering is nearly absolute.** At Ohio State, Wisconsin, Oregon, Arizona State and the Texas campuses, a teaching-track member out-earns a same-rank tenure-line colleague in the same department in about 1 to 2 percent of pairings. At Toronto it is about 27 percent.

## Caveats

- **Wisconsin's rank mapping is my assumption.** Its official titles are Teaching Faculty I to IV; I mapped I and II to assistant, III to associate and IV to full. The file is a records-request release posted by the campus union, not a university publication.
- **Iowa's gap may be overstated.** The three Iowa campuses have no FTE or part-time flag, so some part-time teaching faculty are probably included at part-time pay. Missouri has the same limitation, though its figures look unaffected.
- **Three sources could not be used.** Maryland's lecturers have no FTE and half are listed under $29,000. VCU's teaching faculty hold plain professor titles, like McMaster's.
- **Not yet pulled.** Colorado State, Clemson and Florida's five campuses are good sources, but they need a browser session to export.

## Repository

Everything is committed, including this round's raw files, parsers and the updated `CLAUDE.md`; I treated your commit request as covering the work finished after it. `data/processed/` is now ignored and rebuilt by the scripts. The full per-rank table is `data/processed/rank_comparison.csv`.

Next I'd pull Colorado State, Clemson and Florida, then do the CS-only cut using the survey's titles. If you want something shareable for making the case, I can turn these tables into a report page with charts.

## 2026-11-18

### User

I'd like to make sure that data set inputs are being committed so that we can rerun the analysis scripts if needed. Does that make sense? Also it's helpful for establishing provenance. And yes! We're definitely going to write this up. Can you /commitall and then get the data for Colorado State, Clemson, and Florida?

- Loaded the `commitall` skill
- Ran: Check for uncommitted changes and whether dependencies are recorded
- Ran: Commit a requirements file, then probe Florida, Clemson and Colorado State download routes
- Browser: tabs context
- Ran: Open Claude's Chrome Beta profile for this account
- Browser: tabs context
- Browser: list connected browsers
- Browser: tabs context
- Ran: Look for direct download links for Colorado State, Florida and Clemson

### Claude

The browser extension isn't connecting yet, so I'm trying direct downloads first: Clemson's file links are visible, and I'm testing whether they'll serve to a script.

- Ran: Identify Clemson's files and test a scripted download
- Browser: tabs context
- Browser: opened https://open.clemson.edu/salary/52/
- Browser: find
- Browser: computer
- Ran: Check Downloads for the Clemson file
- Ran: Search for a recently downloaded spreadsheet
- Browser: computer
- Browser: javascript tool


Clemson's file needs a real browser to download; the click went through but no file has appeared yet, so I'm checking what the browser did with it.

- Browser: javascript tool
- Browser: javascript tool
- Ran: Locate the downloaded Clemson file and Chrome Beta's download folder
- Ran: Store and inspect the Clemson workbook; find Florida's university salary link
- Browser: opened https://www.floridahasarighttoknow.myflorida.com/search_state_payroll
- Browser: find
- Ran: Inspect Clemson's detail sheet columns and faculty titles
- Browser: javascript tool
- Ran: Fetch the Florida university salary search page and list its controls
- Ran: Request Florida's full result set as a CSV export
- Ran: Store the Florida export and list its universities and faculty titles
- Browser: opened https://www.ir.colostate.edu/compensation-report/
- Ran: List universities and faculty titles in the Florida export
- Browser: find


Clemson and Florida are downloaded (Florida's export covers all 12 state universities). Now working on Colorado State, whose download sits inside an embedded Power BI report.

- Browser: opened https://app.powerbi.com/view (report key omitted)
- Browser: computer
- Browser: find
- Browser: javascript tool
- Browser: tabs close
- Ran: Download the Colorado State compensation workbook and inspect it
- Ran: Add Colorado State, Clemson and Florida parsers and check their FTE and title patterns


All three files are in and parsed; fixing a Clemson filter that dropped its nine-month faculty, then adding title rules.

- Ran: Check Clemson's salary type values
- Ran: Check whether Florida's funding source separates medical faculty
- Ran: Fix Clemson months, drop Florida medical-funded rows, add title rules, and rerun the pipeline
- Ran: Record provenance, commit the three new raw files, and verify the manifest matches the raw folder


Colorado State, Clemson and Florida are downloaded, committed and parsed. Colorado State and Clemson show the familiar gap; Florida's figures look better but aren't yet comparable.

## Commits

- **Inputs:** every raw file is committed, and each has a row in `data/sources.csv` with its publisher, URL, coverage, retrieval date, size and SHA-256. I checked that the manifest and `data/raw/` match exactly.
- **Rerunning:** your `/commitall` found nothing uncommitted, so I added and committed a `requirements.txt` pinning the three Python libraries the scripts need.
- **Still uncommitted:** the parsers and title rules for the three new sources (`scripts/normalize.py`, `scripts/classify.py`) and a `CLAUDE.md` update. I wrote these after your commit request, so say the word and I'll commit them.

## New Results

| Campus | Teaching faculty | Campus-wide | Within department |
|---|---|---|---|
| Clemson (lecturers) | 480 | 0.67 | 0.69 |
| Colorado State (instructors) | 271 | 0.65 | 0.72 |

At both campuses a teaching-track member out-earns a same-rank tenure-line colleague in the same department in about 1 percent of pairings.

Florida's export has no department, so only the campus-wide ratio is available:

| Campus | Lecturers and instructors | Campus-wide |
|---|---|---|
| Florida | 451 | 0.73 |
| South Florida | 413 | 0.75 |
| North Florida | 228 | 0.77 |
| West Florida | 104 | 0.81 |
| Central Florida | 566 | 0.82 |
| Florida Atlantic | 164 | 0.84 |
| Florida A&M | 87 | 0.87 |
| Florida International | 495 | 0.94 |

Florida Gulf Coast, Florida Polytechnic and New College are parsed but have 13 or fewer lecturers each. Florida State has no result: the export shows no Lecturer or Instructor class title for it.

## Why Florida Is Not Comparable Yet

- **The ratios flatter Florida.** The state's class titles lump all lecturer ranks together, so senior lecturers are being compared with assistant professors.
- **The University of Florida's baseline is inflated.** I dropped anyone paid from a health or medical center, but a quarter of its remaining assistant professors are listed above $256,000, so medical faculty are clearly still in there.
- **No 9- versus 12-month field.** I can't put salaries on a common basis there.

## How the Files Were Obtained

- **Colorado State:** direct link to an Excel file behind the embedded report, extract dated 2026-11-11.
- **Clemson:** downloaded through the browser, since the site refuses scripted requests. I kept faculty with a base rate of at least $30,000 and dropped part-time, temporary and visiting titles, because the file has no FTE.
- **Florida:** the Board of Governors' full export for Spring 2026, covering all 12 state universities.

The comparison now covers about 50 campuses. Next I'd do the CS-only cut using the survey's titles, then start the write-up.

### User

Sounds great! This is pretty interesting. We don't have to use every campus.

- Ran: List computing-related departments by campus in the classified faculty table
- Ran: Find the Urbana computer science department name
- Ran: Write and run the computer-science-only comparison

### Claude

The computer-science-only cut is done, and it has a result you'll want to see: Urbana's CS department is the closest to parity of the 22 I could measure, at 0.94. Most CS departments sit between 0.60 and 0.75, about the same as their campuses overall.

The ratio is the typical teaching-track salary per dollar of the median same-rank tenure-line salary in the same CS department. Salaries are nine-month equivalents.

| CS department | Teaching faculty | Pay ratio |
|---|---|---|
| Ohio State (lecturers) | 18 | 0.46 |
| Michigan-Dearborn (lecturers) | 15 | 0.53 |
| Oregon | 6 | 0.63 |
| Michigan-Flint (lecturers) | 6 | 0.65 |
| Wisconsin | 22 | 0.65 |
| Clemson (lecturers) | 11 | 0.66 |
| Missouri (Columbia, EECS) | 6 | 0.66 |
| Colorado State (instructors) | 5 | 0.67 |
| UT Dallas | 38 | 0.67 |
| Texas A&M | 17 | 0.70 |
| UT Austin | 21 | 0.71 |
| Toronto (CAD) | 14 | 0.72 |
| Arizona State | 29 | 0.72 |
| Houston | 5 | 0.74 |
| NC State | 14 | 0.75 |
| UNC-Chapel Hill | 9 | 0.75 |
| Michigan (CSE, lecturers) | 23 | 0.93 |
| Illinois Urbana-Champaign | 26 | 0.94 |

- **Urbana CS is the outlier.** Its teaching assistant professors are at $146k against $150k for tenure-track assistants, and the gap stays small at associate ($168k vs $180k) before widening at full ($186k vs $230k).
- **Michigan's 0.93 is driven by senior lecturers.** Its 16 senior lecturers have a median of $147k against $157k for associate professors; its 7 junior lecturers are at 0.70.
- **Toronto's CS gap is wider than its campus gap.** The department is at 0.72 against 0.87 campus-wide, though Toronto CS teaching-stream faculty still out-earn a same-rank colleague in about 9 percent of pairings, which happens almost nowhere else.
- **Small numbers.** Several departments have six or fewer teaching faculty, so treat those rows as indicative.
- **Two departments could not be measured.** Illinois Chicago and Texas Tech show no teaching-track faculty in CS under the titles I'm matching; UIC probably uses a title I haven't mapped.

The script is `scripts/cs.py` and the full per-rank table is `data/processed/cs_comparison.csv`. The script changes since the last commit (`cs.py`, the three new parsers and their title rules, the `CLAUDE.md` update) are still uncommitted.

On not using every campus: for the write-up I'd lead with the roughly 25 campuses that have department data and a clean salary basis, use UC and Toronto as the "parity is possible" contrast, and leave Florida, Iowa and UMass to an appendix because of their data limits.

Before I draft, who is the write-up for? A piece for faculty colleagues and administrators, a public post, and a paper would each be organised differently.

### User

Can you discuss with the agent in geoffreychallen.com? […]

- Sent a message to `geoffreychallen-com-fe`
- Searched the web: teaching-track faculty salary gap versus tenure-track analysis public salary data "teaching professor"
- Searched the web: Chronicle of Higher Education OR "Inside Higher Ed" full-time non-tenure-track teaching faculty pay disparity study same rank same department
- Searched the web: adjunct OR lecturer OR "teaching faculty" pay professors university
- Searched the web: study "teaching-track" OR "teaching professors" full-time faculty salary compared tenure-track individual salary records multiple universities 2025 OR 2026

### Claude

I've sent the website session a briefing and four questions; it hasn't replied yet. In the meantime I checked for prior work: I found no one who has done this comparison.

## With the Website Agent

I gave the `geoffreychallen.com` session the headline findings and your framing, and asked:

1. Whether you've already written about teaching-faculty pay or the teaching track on the site.
2. The site's conventions for an essay like this: length, voice, charts, footnotes, where drafts live.
4. What data format it would want for charts or an appendix.

Its reply will come back to this session, and I'll pick it up from there.

## What Has Already Been Published

- **National surveys (CUPA-HR, AAUP, NEA):** they report averages by tenure status and rank, never same-rank comparisons inside a department. AAUP's figures put full-time lecturers at about $74k against $84k for assistant professors nationally, which makes the gap look far smaller than what the individual records show.
- **AACSB:** uses individual records, but only for business schools, and compares tenure status, not teaching-track rank.
- **GAO, 2017:** found full-time contingent faculty paid about 10 percent less per course section than tenure-track faculty, using only North Dakota and Ohio.
- **Single-campus reporting:** Colorado Public Radio did a same-rank, same-department comparison at Colorado State in 2022, and the Michigan lecturers' union published a report arguing lecturer pay would need to rise about 40 percent. The Michigan Daily has run opinion pieces on the same theme.
- **Academic work:** a 2025 Economics Bulletin paper used public salary records from Florida, New York, North Carolina and Texas, but restricted to tenured and tenure-track faculty.

So the pieces exist separately (individual public records, same-rank matching, within-department comparison, many campuses) but I found nothing that combines them. The national averages understating the gap is itself a hook: the commonly cited numbers suggest a 10 to 12 percent gap, and the records show 25 to 45 percent at most flagships.

Sources:
- [AAUP, "The Underclass Is in Session"](https://www.aaup.org/issue/winter-2026/underclass-session)
- [CUPA-HR, 2025-26 Workforce Pay Increases](https://www.cupahr.org/resource/workforce-pay-increases/)
- [Inside Higher Ed, "Admin Raises Outpace Inflation While Faculty Salaries Lag"](https://www.insidehighered.com/news/faculty/career-development/2026/03/27/admin-raises-outpace-inflation-while-faculty-salaries)
- [AACSB 2026 Trend Watch: Faculty Salaries](https://www.aacsb.edu/-/media/publications/data-reports/2026-faculty-salary-report-final.pdf)
- [Colorado Public Radio on Colorado State nontenured faculty wages](https://cpr.org/2022/11/29/colorado-state-university-nontenured-faculty-wages)
- [Chronicle, Michigan lecturers' union report](https://www.chronicle.com/article/Michigan-Unions-Report/136115/)
- [Michigan Daily, "UMich lecturers are underpaid and undervalued"](https://www.michigandaily.com/opinion/umich-lecturers-are-underpaid-and-undervalued/)
- [Economics Bulletin 2025 study of public university systems](https://www.accessecon.com/Pubs/EB/2025/Volume45/EB-25-V45-I1-P4.pdf)
- [NEA 2026 faculty salary report](https://www.mnea.org/sites/default/files/publications/SalaryResearch/2026.nea_.hefacultysalaryreport.pdf)

- Ran: Write and run an aggregates-only export for the write-up


The website session answered, and I've built the aggregates-only data file it asked for.

## What the Website Session Said

- **Existing writing to stay consistent with:** "Evaluating Teaching Faculty Positions" parts 1 to 3 (2022) is the closest prior work, and "Time to Try Teaching" (published 2026-11-05) is the model for tone and length; its "teaching pays the bills" framing overlaps this piece.
- **Disclosure:** you're a Teaching Professor in Illinois CS, so the Illinois and Illinois CS numbers involve your own department and salary class. The piece should say so, which matters more given that Illinois CS came out closest to parity.
- **Site version:** the template is "Mind the Gap": argument on top, static charts built from a committed JSON file, method section at the bottom.
- **Data rule:** aggregates only on the site, no names or individual salaries, and suppress any cell with fewer than five people per side.

It has not started a draft and won't until you ask it there.

## What I Built

`scripts/export.py` writes `data/export/teaching-pay.json` and a matching CSV: 54 campuses and 18 CS departments, with counts, medians, ratios, the share of pairings where the teaching-track member earns more, source URLs and a method block. Small cells are suppressed, which drops four of the 22 CS departments.

## Questions Readers Will Ask

The website session listed these; here is where each stands.

| Question | Status |
|---|---|
| Medians or means | Medians throughout |
| 9- versus 12-month and FTE | Handled exactly for Illinois, Michigan, Ohio State, Oregon, Wisconsin, Colorado State; approximate elsewhere |
| How rank equivalence was decided | Documented per source in `scripts/classify.py`; Wisconsin's mapping is my assumption |
| Field mix | Answered by the within-department view |
| Years in rank | Not done. Oregon and Clemson have the dates to test it |
| Summer salary and grant supplements | Not an issue for base-rate sources; California and Ontario are earnings and may include them |

Years in rank is the strongest objection still open: if teaching faculty are newer in rank on average, part of the gap is seniority. I'd test that on Oregon and Clemson next.

## Next Steps

1. Run the years-in-rank check.
2. Write a numbers brief and a sources document.
3. Commit the uncommitted scripts (`cs.py`, `export.py`, the three newest parsers) and the export files, once you say so.

- Ran: Test whether seniority explains the gap at Clemson and Oregon


I ran the seniority check while waiting, and it does not explain the gap: comparing people with the same time in position, the ratios barely move.

**Clemson** (years in current position):

| Comparison | Overall | 0–3 years | 3–6 years | 6–10 years |
|---|---|---|---|---|
| Lecturer vs Assistant Professor | 0.66 | 0.67 | 0.66 | 0.60 |
| Senior Lecturer vs Associate Professor | 0.65 | 0.65 | 0.61 | 0.64 |

Clemson's lecturers and assistant professors have the same median time in position, 2.2 years.

**Oregon** (years since job start):

| Comparison | Overall | 0–3 years | 3–6 years | 6–10 years | 10–20 years |
|---|---|---|---|---|---|
| Teaching Assistant vs Assistant Professor | 0.71 | 0.75 | 0.79 | 0.64 | too few |
| Teaching Associate vs Associate Professor | 0.75 | 0.71 | 0.90 | 0.59 | 0.80 |
| Teaching Professor vs Professor | 0.51 | too few | too few | too few | 0.55 |

- **Oregon's junior teaching faculty are the more senior group.** Teaching assistant professors have a median of 2.9 years in the job against 1.1 for tenure-track assistants, and still earn about 25 percent less.
- **Oregon's bands are noisier** because the groups are small (13 to 36 teaching faculty in the associate bands), but none approaches parity.
- **These are campus-wide comparisons**, not within department, and cover two campuses. Oregon's own rank dates were reset by its 2025 retitling, so I used job start date there.

This was a one-off check and is not yet in the repository scripts. I'd fold it in as a small script if you want it cited in the piece.

The notice that just arrived was only the website session going idle; its answers are the ones I summarised above. The scripts and export files from the last two rounds are still uncommitted, waiting on your go-ahead.

## 2026-11-20

### User

Nice! Should we /commitall and then what's next? We probably have enough data to take a deeper look, yes?

- Loaded the `commitall` skill
- Ran: Show uncommitted changes and check new scripts for stray debugging output
- Ran: Update project notes and commit the outstanding scripts and export in three commits

### Claude

Everything is committed in three commits: the Colorado State, Clemson and Florida parsers; the CS comparison; and the aggregates export with the `CLAUDE.md` update. The working tree is clean.

Yes, there's enough data to go deeper. About 25 campuses have department, rank and a clean salary basis, covering roughly 9,000 teaching-track and 25,000 tenure-line faculty. Here is what I'd look at, in order of how much each adds to the piece:

1. **Which fields have the widest gap.** Group departments into broad fields (engineering, business, sciences, humanities, health) across campuses and compare ratios. This answers whether teaching faculty in high-enrollment, high-revenue fields like CS and business are the ones furthest behind, which bears directly on your revenue argument.
2. **How the gap grows with rank.** At most campuses the ratio falls from assistant to full (Wisconsin goes 0.69, 0.58, 0.45 within department). Pooling this across campuses would show that promotion on the teaching track buys much less than promotion on the tenure track, a clean finding that nobody disputes on seniority grounds.
3. **The dollar cost of closing the gap.** For each campus, total what it would take to bring teaching faculty to some share of same-rank, same-department tenure-line pay, as a share of the instructional salary budget. This turns "underpaid" into a number an administrator can't wave away, and it is usually small.
4. **Overlap, stated plainly.** What share of teaching faculty earn less than the lowest-paid tenure-line colleague at their rank in their department. It is the most vivid single statistic.
5. **Shared scale versus separate scale.** UC and Toronto pay near parity and both use a common salary scale; a short structural comparison would support "this is a choice".

I'd skip a formal regression for the write-up: the within-department medians already make the case, and a model invites arguments about specification.

My recommendation is to do 1 through 4 as one pass, since they all run off the existing classified table, then pick the three or four strongest numbers. The one thing I can't do from salary data is the revenue side (credit hours taught by track); if your Illinois analysis has that, it would pair well with number 3.

### User

Sounds good! Let's continue with your plan.

- Ran: Write and run the deeper analysis: fields, rank gradient, floor share and cost
- Ran: Print full cost columns and US summary figures

### Claude

The deeper pass is done across 23 campuses with department data. The strongest finding is how absolute the ordering is: at the typical US campus, 92 percent of teaching faculty are paid less than every same-rank tenure-line colleague in their own department.

## Paid Less Than Every Colleague

This counts teaching faculty whose salary is below the lowest-paid tenure-line colleague of the equivalent rank in the same department (departments with at least three such colleagues).

| Campus | Share below every colleague |
|---|---|
| Michigan-Dearborn, UT Dallas, Oregon, Colorado State, UT Austin | 97 to 99% |
| Michigan-Flint, Arizona State, Clemson, Ohio State, Wisconsin, Texas Tech | 95 to 97% |
| Texas A&M, Missouri S&T, UNC-Chapel Hill | 86 to 89% |
| NC State, Michigan, Illinois Urbana-Champaign, UM-Kansas City | 82 to 84% |
| Houston, New Mexico | 79%, 77% |
| Missouri (Columbia), UM-St. Louis | 70%, 66% |
| Toronto | 23% |

## Promotion Buys Less on the Teaching Track

Pooled across the 15 campuses with professorial teaching titles, the within-department ratio falls with each promotion:

| Rank | Teaching faculty | Pay ratio |
|---|---|---|
| Assistant | 1,828 | 0.74 |
| Associate | 1,339 | 0.71 |
| Full | 791 | 0.63 |

Wisconsin is the steepest (0.69, 0.58, 0.45), then Oregon (0.67, 0.67, 0.54) and UT Austin (0.56, 0.58, 0.49). Toronto is flat (0.86, 0.92, 0.83). At lecturer-title campuses the ratio is 0.67 at both levels.

## Gap by Field

| Field | Teaching faculty | Campuses | Pay ratio |
|---|---|---|---|
| Business | 586 | 20 | 0.52 |
| Law | 44 | 5 | 0.57 |
| Mathematics and statistics | 416 | 17 | 0.61 |
| Humanities | 925 | 19 | 0.68 |
| Natural sciences | 743 | 23 | 0.68 |
| Social sciences | 850 | 22 | 0.69 |
| Computing | 481 | 20 | 0.72 |
| Health and medicine | 545 | 18 | 0.74 |
| Arts and design | 767 | 21 | 0.75 |
| Engineering | 351 | 16 | 0.78 |
| Education | 215 | 12 | 0.81 |

Business is the widest by a clear margin, and mathematics is third: both are heavy service-teaching fields, which fits your revenue argument. Computing sits mid-table, not at the bottom as I'd guessed. Fields are assigned by keywords in department names, so the edges are rough; about 800 people fell into "other".

## Cost of Closing the Gap

This is the cost of raising each teaching-track member to a share of the same-rank tenure-line median in their department, as a percentage of the combined pay of the teaching and tenure-line faculty in the comparison.

| Target | Typical US campus | Range |
|---|---|---|
| 80% of the tenure-line median | 3.1% | 0.7% to 9.5% |
| 90% | 5.0% | 1.4% to 14.4% |
| Full parity | 6.8% | 2.4% to 19.7% |

In dollars, reaching 80 percent would cost about $2.3M a year at Illinois Urbana-Champaign, $12.4M at UT Austin, $19.6M at Ohio State and $21.2M at Wisconsin.

- **The denominator is narrow.** It is faculty base pay in the comparison only, not the whole instructional budget, so the true share of a campus budget is much smaller. It does include medical-school tenure-line faculty at campuses that have them.
- **These are base salary costs**, without benefits.

## Headline Numbers

The numbers I'd build the write-up around:

1. Teaching faculty earn about 70 cents on the dollar against same-rank colleagues in the same department.
2. More than nine in ten earn less than every one of those colleagues.
3. The gap widens with each promotion.
4. Closing most of it would cost about 3 percent of faculty pay, and UC and Toronto show it can be done.

The new script is `scripts/deeper.py`; it and a one-line change to `scripts/classify.py` are uncommitted. These results are not yet in the `data/export/` file for the website session.

*The session ran out of context here and continued from an automatic summary, which is not reproduced.*

### User

OK, another question to try to get at the heart of the issue, which is how much these institutions value teaching v. research. Let's assume that teaching faculty spend goes 80% to teaching, and research-focused faculty spend goes 40% to teaching. Based on that, what's the dollar equivalent? Do you see what I'm getting at?

- Ran a shell command

### Claude

I think so: if you price a year of teaching at what the institution pays the people it hires mainly to teach, you can back out what it must be paying for the rest of a tenure-line professor's time. On your 80/40 split, the typical US campus pays about **$1.73 for a year of research-side time for every $1.00 it pays for a year of teaching time**.

The calculation, per teaching-track member against the same-rank tenure-line median in their department:

- **Teaching price:** a full-time year of teaching costs the teaching-track salary.
- **Research price:** 40% of a tenure-line year is teaching at that same price, so the remaining 60% absorbs the rest of the salary: (tenure-line salary − 0.4 × teaching salary) / 0.6.

At the typical US campus that works out to about $77,000 for a year of teaching and $129,000 for a year of research.

| Campus | Year of teaching | Year of research | Research per $1 of teaching |
|---|---|---|---|
| UT Austin | $70,700 | $156,400 | $2.27 |
| Ohio State | $60,200 | $138,600 | $2.20 |
| UT Dallas | $78,700 | $169,600 | $2.11 |
| Wisconsin | $97,700 | $188,700 | $2.05 |
| Oregon | $73,700 | $139,800 | $1.94 |
| UNC-Chapel Hill | $77,200 | $143,600 | $1.87 |
| Texas A&M | $79,500 | $140,600 | $1.78 |
| Michigan | $76,500 | $130,200 | $1.75 |
| Clemson | $65,200 | $114,200 | $1.74 |
| Arizona State | $74,100 | $126,400 | $1.71 |
| Colorado State | $70,400 | $108,600 | $1.67 |
| NC State | $89,300 | $129,300 | $1.50 |
| Missouri | $89,300 | $129,200 | $1.46 |
| New Mexico | $77,800 | $105,700 | $1.37 |
| Illinois Urbana-Champaign | $97,600 | $137,100 | $1.35 |
| Toronto | $172,000 | $221,300 | $1.25 |

The dollar columns are campus medians; the last column is the median of the per-person figure, so it won't exactly equal the quotient of the other two. Eight smaller campuses are left out of the table; they fall between $1.30 and $1.82.

Three things to know about the number:

- **It is sensitive to the 40%.** A 70% pay ratio becomes $1.71 at your split; if tenure-line faculty spend 50% on teaching it becomes $1.86, and at 30% it is $1.61. The direction doesn't change.
- **"Research" here means everything that isn't teaching.** The 60% lumps research with service, and I priced the teaching track's other 20% at the teaching rate.
- **There is a second reading of the same arithmetic.** If you instead say a tenure-line professor's teaching is paid at their own salary rate, then the institution pays two prices for the same work: $1.00 per unit of teaching from a tenure-line professor and about 70 cents from a teaching professor in the same department at the same rank.

The first reading is the one that speaks to "how much do they value teaching versus research", and it pairs well with your revenue point: the activity that brings in the tuition is priced at a bit over half of the one it subsidizes.

This was an ad hoc calculation, not yet in `scripts/deeper.py`. If I've misread what you were getting at (for example, you wanted total teaching dollars by track), say so and I'll rerun it that way.

### User

Essentially what's the difference in hourly rate for each activity, based on the spreads at different institutions? Should be a pretty mechanical calculation.

### Claude

At the typical US campus, an hour of teaching is paid about **$49 and an hour of research about $83**, a difference of $34 an hour. That uses your 80/40 split and a nine-month year of 1,560 hours (39 weeks at 40 hours).

| Campus | Teaching, per hour | Research, per hour | Difference |
|---|---|---|---|
| Wisconsin | $63 | $121 | $58 |
| UT Dallas | $50 | $109 | $58 |
| UT Austin | $45 | $100 | $55 |
| Ohio State | $39 | $89 | $50 |
| UNC-Chapel Hill | $49 | $92 | $43 |
| Oregon | $47 | $90 | $42 |
| Texas A&M | $51 | $90 | $39 |
| Michigan | $49 | $83 | $34 |
| Arizona State | $48 | $81 | $34 |
| Clemson | $42 | $73 | $31 |
| NC State | $57 | $83 | $26 |
| Missouri | $57 | $83 | $26 |
| Illinois Urbana-Champaign | $63 | $88 | $25 |
| Colorado State | $45 | $70 | $24 |
| New Mexico | $50 | $68 | $18 |
| Toronto (CAD) | $110 | $142 | $32 |

- **Teaching rate:** the median teaching-track salary divided by 1,560, since the teaching track sets the price of a teaching hour.
- **Research rate:** what is left of the same-rank, same-department tenure-line salary after paying for its 40% teaching at that price, spread over the other 60% of the hours.
- **Hours assumption:** a different hours figure moves both columns together, so the ratio between them (about 1.7 to 1 in the US) doesn't change.
- **Toronto:** its figures are annual earnings in Canadian dollars, so compare its ratio and not its dollar amounts with the US rows.

These are the same numbers as the previous table divided by hours; still ad hoc and not in `scripts/deeper.py`.

### User

Maybe we use a multiplier? How much _more_ valuable does the institution consider teaching versus research? And, honestly, I'm surprised that these numbers aren't higher! But let's check.

- Ran a shell command
- Ran a shell command
- Ran a shell command

### Claude

The calculation checks out, but my first version understated the multiplier by lumping service in with research. Splitting it out, the typical US campus pays about **2.1 times as much for an hour of research as for an hour of teaching**.

The corrected setup is tenure-line time at 40% teaching, 40% research and 20% service, and teaching-track time at 80% teaching and 20% service. Teaching and service are both priced at the teaching-track rate, so research absorbs the whole pay difference. My earlier 1.7 spread that difference over 60% of the hours instead of 40%.

| Campus | Pay ratio | Research multiplier | Teaching faculty facing more than 3x |
|---|---|---|---|
| UT Austin | 0.57 | 2.9 | 47% |
| Ohio State | 0.58 | 2.8 | 41% |
| UT Dallas | 0.60 | 2.7 | 39% |
| Wisconsin | 0.61 | 2.6 | 39% |
| Oregon | 0.64 | 2.4 | 31% |
| UNC-Chapel Hill | 0.66 | 2.3 | 5% |
| Texas A&M | 0.68 | 2.2 | 7% |
| Michigan, Clemson | 0.69 | 2.1 | 17%, 16% |
| Arizona State | 0.70 | 2.1 | 7% |
| Colorado State | 0.71 | 2.0 | 11% |
| NC State | 0.77 | 1.8 | 2% |
| Missouri | 0.78 | 1.7 | 8% |
| New Mexico | 0.82 | 1.6 | 12% |
| Illinois Urbana-Champaign | 0.83 | 1.5 | 5% |
| Toronto | 0.87 | 1.4 | 6% |

It gets higher in the places you'd expect:

| Group (US, pooled) | Research multiplier |
|---|---|
| Business | 3.4 |
| Law | 2.9 |
| Mathematics and statistics | 2.6 |
| Full teaching professors | 2.6 |
| Computing | 2.1 |
| Engineering | 1.7 |
| Education | 1.6 |

Pooled across all 6,290 matched US teaching faculty, 57% face a multiplier above 2 and 19% above 3.

Why it isn't higher still:

- **The arithmetic caps it.** The multiplier is (1/ratio − 0.6) / 0.4, so a 70% pay ratio can only ever produce about 2.1. It takes a ratio of 0.5 to reach 3.5.
- **Assuming less tenure-line teaching doesn't raise it much.** At 30% teaching and 50% research, a 0.70 ratio gives 2.06, almost the same, because the same pay gap is spread over more research hours.
- **Base salary leaves out most of what research pays.** Summer salary from grants, endowed-chair supplements, startup funds and research leaves are not in these nine-month figures, and none of them go to teaching faculty.
- **The comparison is same rank, same department.** It doesn't count the fact that teaching faculty are concentrated in lower ranks and promoted more slowly.

So 2x is a floor on base pay alone, not the full premium. Of these, summer salary is the one we could plausibly measure: sources that report earnings alongside base rate would show it.

### User

Help me develop some intuition here. If teaching faculty are essentially paid 100% for teaching, whereas research faculty we'll say 50%, but maybe that's a parameter? That might be simpler. Let's ignore service for now, since that's shared equally. Or include it like you did.

### Claude

With your simpler model the whole thing reduces to one line: **multiplier = (1/ratio − p) / (1 − p)**, where the ratio is teaching pay over tenure-line pay and p is the share of a tenure-line professor's time that is teaching. At p = 50% that is just 2/ratio − 1, which gives about 1.9 for the typical US campus.

A worked example makes it concrete. Take a teaching professor at $70,000 and a same-rank colleague at $100,000:

- A full year of teaching is priced at $70,000, so the colleague's teaching half is worth $35,000.
- The other $65,000 pays for the research half.
- $65,000 against $35,000 for the same number of hours is 1.86.

The entire pay gap gets loaded onto the research hours, which is why the multiplier is always bigger than the raw pay gap.

Here is how it moves with both inputs:

| Pay ratio | p = 25% | p = 40% | p = 50% | p = 60% | p = 75% |
|---|---|---|---|---|---|
| 0.50 | 2.3 | 2.7 | 3.0 | 3.5 | 5.0 |
| 0.60 | 1.9 | 2.1 | 2.3 | 2.7 | 3.7 |
| 0.70 | 1.6 | 1.7 | 1.9 | 2.1 | 2.7 |
| 0.80 | 1.3 | 1.4 | 1.5 | 1.6 | 2.0 |
| 0.90 | 1.1 | 1.2 | 1.2 | 1.3 | 1.4 |

Three things to take from the table:

- **The pay ratio matters most.** Going from 0.70 to 0.50 moves the multiplier from about 2 to about 3 at any reasonable p.
- **More tenure-line teaching means a higher multiplier.** This is the counterintuitive part: if professors teach more, fewer research hours are left to carry the same pay gap, so each one is priced higher. As p falls toward zero, the multiplier falls toward 1/ratio (1.43 at a 0.70 ratio).
- **Service is just a choice of p.** Ignoring service is the p = 50% column. Including it as I did last time (40/40/20, service priced like teaching) is exactly the p = 60% column, which is where the 2.1 came from.

At p = 50%, some of the real figures:

| Group | Pay ratio | Multiplier |
|---|---|---|
| Business (US, pooled) | 0.51 | 2.9 |
| UT Austin | 0.57 | 2.5 |
| Ohio State | 0.58 | 2.4 |
| Wisconsin | 0.61 | 2.3 |
| All US teaching faculty, pooled | 0.68 | 1.9 |
| Michigan | 0.69 | 1.9 |
| Illinois Urbana-Champaign | 0.83 | 1.4 |
| Toronto | 0.87 | 1.3 |

For the essay, I'd use the p = 50% version: "half their time" needs no explanation, the formula is one line, and it gives the more conservative number of the two.

### User

Sorry, is p above how much research or how much teaching? I'd expect realistic values of teaching for research-focused faculty be less than the stated values.

### Claude

p is the teaching share: the fraction of a tenure-line professor's time that goes to teaching. If the realistic value is lower than the stated one, say 25% and not 40 or 50%, the hourly multiplier goes down, not up: at a 0.70 pay ratio it is 1.6 at p = 25% against 1.9 at p = 50%.

That feels backwards, but it follows from what the multiplier measures. The pay gap is a fixed number of dollars, and it gets spread over the research hours. A professor who teaches little has many research hours to spread it over, so each one looks cheaper. In the limit of no teaching at all, the multiplier is just the salary ratio (1.43).

What a lower p does raise is the share of the salary that pays for research:

| Teaching share (p) | Teaching dollars | Research dollars | Research share of salary |
|---|---|---|---|
| 50% | $35,000 | $65,000 | 65% |
| 40% | $28,000 | $72,000 | 72% |
| 25% | $17,500 | $82,500 | 83% |

This is the same $100,000 professor and $70,000 teaching professor as before, with teaching priced at the teaching-track rate.

If the point you want to make is "they teach less than the stated share", there is a framing where that works in the direction you expect: the same work at two prices. Suppose the institution says teaching is 40% of the job, so it nominally pays $40,000 for it, but the teaching really takes 25% of the time. Then it pays the professor at a rate of $160,000 a year for teaching, against $70,000 for the teaching professor down the hall: 2.3 times as much for the same activity.

So there are two different claims, and the stated-versus-realistic gap helps only the second:

- **Research versus teaching:** the institution prices a research hour at about 2 times a teaching hour. This is fairly insensitive to p, and falls slightly as p falls.
- **Teaching versus teaching:** the institution pays tenure-line faculty more per hour for the teaching itself. This is at least 1/ratio (1.4 times) if stated and real shares match, and grows as the real share falls below the stated one.

We can't measure real time use from salary records, so the second claim would need an outside source on course loads or time use.

### User

Yeah, maybe we just say, for simplicity, that it's half and half; that's easy to understand.

- Ran a shell command
- Ran a shell command

### Claude

Half and half it is. I've built it into `scripts/deeper.py` as a single parameter (`TENURE_TEACHING_SHARE = 0.5`), so the multiplier is now a column in the campus and field tables and can be changed in one place.

On that assumption, the typical US campus pays about **1.9 times as much for an hour of research as for an hour of teaching**.

| Campus | Pay ratio | Research multiplier |
|---|---|---|
| UT Austin | 0.57 | 2.5 |
| Ohio State | 0.58 | 2.4 |
| UT Dallas | 0.60 | 2.3 |
| Wisconsin | 0.61 | 2.3 |
| Oregon | 0.64 | 2.1 |
| UNC-Chapel Hill | 0.66 | 2.1 |
| Texas A&M, Texas Tech, Michigan, Clemson | 0.68 to 0.69 | 1.9 |
| Arizona State, Michigan-Dearborn, Colorado State | 0.70 to 0.72 | 1.8 |
| Houston, NC State | 0.76, 0.77 | 1.6 |
| Missouri | 0.78 | 1.6 |
| New Mexico, Illinois Urbana-Champaign | 0.82, 0.83 | 1.4 |
| Toronto | 0.87 | 1.3 |

| Field (US and Toronto, pooled) | Pay ratio | Research multiplier |
|---|---|---|
| Business | 0.52 | 2.9 |
| Law | 0.57 | 2.5 |
| Mathematics and statistics | 0.61 | 2.3 |
| Humanities, natural sciences, social sciences | 0.68 | 1.9 to 2.0 |
| Computing | 0.72 | 1.8 |
| Engineering | 0.78 | 1.6 |
| Education | 0.81 | 1.5 |

For the essay, the sentence would be something like: "If a professor splits their time evenly between teaching and research, these salaries mean the university pays about twice as much for an hour of research as for an hour of teaching, and closer to three times as much in a business school."

`scripts/deeper.py` and the earlier one-line change to `scripts/classify.py` are still uncommitted.

### User

So a research multiplier of 2.5 means that a university is paying 2.5x for research effort compared to teaching effort?

### Claude

Yes. A multiplier of 2.5 means that an hour of a tenure-line professor's research time is paid 2.5 times what an hour of teaching time is paid, where the teaching rate is set by what the university pays a teaching-track colleague of the equivalent rank in the same department.

In dollars, using UT Austin's medians ($70,700 teaching track, $122,100 tenure-line):

- A full year of teaching is priced at $70,700, so the professor's teaching half costs about $35,400.
- The remaining $86,700 pays for the research half.
- $86,700 against $35,400 is about 2.5.

Three qualifications on what it does and doesn't say:

- **It rests on the half-and-half assumption.** We don't observe how professors split their time; the salary data supply only the pay ratio.
- **It is a statement about base salary.** Grant-paid summer salary, chair supplements and startup funds aren't counted, so the true premium for research is larger.
- **It is the price the university pays, not a measure of what either activity is worth.** A defender would say the premium reflects a competitive national market for researchers. Your argument that universities set the teaching market themselves is the answer to that, but the number alone doesn't settle it.

### User

I mean, universities really set the market for both. I suspect that part of the root cause here is that universities don't evaluate teaching properly, and so don't know how to reward effective instructors. But that's a note for a separate piece.

### Claude

That's fair, and I'd withdraw "competitive national market" as a defense: universities are the only buyers on both sides, so the research premium is as much their collective choice as the teaching discount.

Your evaluation point may be the mechanism behind the gap, not a separate topic. Research output is legible across institutions: publications, grants and citations travel with the person, so another university can judge a researcher from the outside and bid for them. That bidding is what produces outside offers, retention raises and the spread in tenure-line pay. Teaching quality isn't legible in that way. No other university can tell who the excellent instructors are, so nobody bids for them, and the home institution has neither the information nor the pressure to pay them differently.

If that's right, it predicts something the salary data could show: teaching-track pay should be more compressed than tenure-line pay within the same department and rank, because there is nothing to differentiate people on. That would be a quick check with what we already have, and it would give the separate piece an empirical hook.

### User

Yeah, let's take a look at that as well. That's my sense.

- Ran a shell command
- Ran a shell command

### Claude

The prediction holds only at the top rank. At assistant and associate level teaching pay is not more compressed than tenure-line pay; at full rank it is much more compressed, in every department I could test.

The measure is the average pay difference between two same-rank colleagues in the same department, as a share of their average pay (twice the Gini coefficient). These are US campuses with professorial teaching titles, departments with at least five people on each side:

| Rank | Departments | Teaching track | Tenure line | Teaching pay tighter in |
|---|---|---|---|---|
| Assistant | 73 | 7% | 4% | 32% of departments |
| Associate | 52 | 8% | 10% | 58% |
| Full | 28 | 9% | 19% | 100% |

The same pattern shows in the top earner's premium over the department median:

| Rank | Teaching track | Tenure line |
|---|---|---|
| Assistant | 12% | 6% |
| Associate | 10% | 15% |
| Full | 15% | 49% |

So the cleaner statement is about what happens over a career. Tenure-line pay fans out with each promotion (4%, then 10%, then 19%), which is what you'd expect if people are being told apart and paid accordingly. Teaching-track pay stays flat at 7 to 9% at every rank: a full teaching professor is no more differentiated from their peers than a new one. That fits your account of evaluation, and it lines up with the earlier finding that the pay ratio falls with rank.

- **Assistant professors are the exception, not teaching faculty.** New tenure-line hires in a department come in at nearly the same market salary, so there is almost no spread to beat. Teaching assistant professors vary a little more, probably from mixed hiring years and backgrounds.
- **Lecturer-title campuses don't fit at all.** There teaching pay is more spread out than tenure-line pay at both levels (10 to 12% against 4 to 8%). I think this is title mixing: at Michigan, for example, Lecturer I through IV map onto two ranks, so the spread partly reflects that grouping.
- **The full-rank result rests on 28 departments at 11 campuses.** Loosening to three people per side gives 66 departments and teaching pay tighter in 91% of them, with the same magnitudes.
- **Years in rank aren't controlled.** Full professors span 30 years of raises, and the teaching track is newer at most campuses, so some of the tenure-line spread is simply longer careers.
- **Cell size isn't driving it.** Resampling every department to five people per side gives the same overall figures.

This was ad hoc and isn't in `scripts/deeper.py` yet.

### User

Yeah, let's add it. And should we do a more case-by-case look at lecturer -> research title mappings and maybe do some individual school adjustments?

- Ran a shell command
- Ran a shell command
- Ran a shell command
- Ran a shell command
- Searched the web: University of Michigan LEO Lecturer I II III IV definitions major review continuing appointment titles
- Searched the web: University of New Mexico faculty handbook Lecturer I II III Senior Lecturer Principal Lecturer rank definitions
- Searched the web: Clemson faculty manual Lecturer Senior Lecturer Principal Lecturer years of service promotion
- Searched the web: Colorado State University contract continuing faculty ranks Instructor Senior Instructor Master Instructor promotion
- Searched the web: Ohio State University clinical/teaching/practice faculty titles "professor of teaching practice" lecturer senior lecturer associated faculty rule 3335-7
- Searched the web: Texas Tech OP 32.34 non-tenure-track faculty titles professor of practice lecturer senior lecturer instructor definitions
- Fetched https://www.depts.ttu.edu/opmanual/OP32.17.php
- Fetched https://handbook.unm.edu/b3_3/
- Fetched https://codes.ohio.gov/ohio-administrative-code/rule-3335-7-02
- Fetched https://hr.umich.edu/working-u-m/my-employment/academic-human-resources/lecturers
- Ran a shell command

### Claude

Still working: I'm checking each lecturer-title campus's rank ladder against its own policy documents, and Ohio State looks like the one most likely to change, so I'm looking at its data next.

- Ran a shell command
- Ran a shell command
- Ran a shell command


Nearly there: the title adjustments are in and rerun, and I'm now adding the pay-spread measure to the script before reporting both.

- Ran a shell command
- Ran a shell command


Both are done. The spread measure is in `scripts/deeper.py`, and the case-by-case look changed three campuses, one of them substantially: Ohio State moves from 0.58 to 0.78.

## Title Adjustments

| Campus | What the policy says | Change | Within-department ratio |
|---|---|---|---|
| Ohio State | Lecturers are short-term "associated faculty". The career teaching track is the clinical/teaching/practice faculty, which payroll records as "Professor - Clinical". | Use those titles outside the health colleges as the teaching track; lecturers drop out, as at other campuses with professorial titles. | 0.58 → 0.78 |
| Michigan (all three campuses) | Lecturer I and II teach only; III and IV add service duties. A major review promotes I to II and III to IV. | I and III are the base rank, II and IV the senior one. I had I and II as base. | Ann Arbor 0.69 → 0.65; Dearborn 0.71 → 0.68; Flint 0.73 → 0.69 |
| New Mexico | The numeral is the degree held; the ranks are Lecturer, Senior Lecturer (5 years) and Principal Lecturer (11 years). | Ranks now split correctly; no change to results yet (see below). | 0.82 |
| Clemson, Colorado State | Three rungs: Lecturer, Senior, Principal (Clemson); Instructor, Senior, Master (Colorado State). | Same. | 0.69, 0.72 |
| Texas Tech | Lecturer is full-time teaching with promotion to Senior Lecturer. | None. | 0.69 |

Ohio State was the second-lowest campus in every table so far, and that was an artifact of comparing its term lecturers with professors. It now sits mid-table on 256 matched teaching faculty, with a research multiplier of 1.6 instead of 2.4. The typical US multiplier is still about 1.9.

## Decisions for You

- **Third rung of a lecturer ladder.** I kept Principal Lecturer and Master Instructor mapped to Associate Professor, following your "be generous" rule. Mapping them to full Professor is the stricter parallel, and matches how we already treat Teaching Professor. It would lower Clemson to 0.65, Colorado State to 0.68 and New Mexico to 0.80. I'd stay with the generous version for a piece that will be scrutinized.
- **Texas Tech's Professors of Practice.** Its policy describes them as primarily teaching, and there are about 185 of them, paid more than its lecturers. Counting them as the teaching track would raise Texas Tech's ratio, but full Professors of Practice there earn more than full Professors, which suggests senior professionals and not career teachers. I left them out.
- **Ohio State's law and engineering clinical faculty.** About 80 of the 256 are in those two colleges, where "clinical" may mean professional practice more than classroom teaching. Arts and Sciences supplies 123.

I did not review the Massachusetts campuses or Florida in the same depth, since neither has department data and neither is in the main tables.

## Pay Spread

Adding Ohio State's teaching faculty changed the figures only slightly. This is the typical pay difference between two same-rank colleagues in a department, at US campuses with professorial teaching titles:

| Rank | Departments | Teaching track | Tenure line | Teaching pay tighter in |
|---|---|---|---|---|
| Assistant | 77 | 7% | 5% | 31% of departments |
| Associate | 56 | 8% | 10% | 57% |
| Full | 29 | 9% | 19% | 100% |

At lecturer-title campuses teaching pay is still the more spread out (12 to 13% against 5 to 8%). Fixing Michigan's mapping did not shrink that: its lecturers differ by about 20% within a department and rank, so the spread there is real and not a grouping artifact, as I had guessed.

## State of the Repo

Uncommitted: `scripts/deeper.py` (new), `scripts/classify.py`, `scripts/compare.py`, `CLAUDE.md`, and the regenerated `data/export/` files, which now carry the adjusted numbers. Earlier figures I gave you for Ohio State and Michigan are superseded.

Sources:
- [Ohio State rule 3335-7-02, faculty titles](https://codes.ohio.gov/ohio-administrative-code/rule-3335-7-02)
- [University of Michigan HR, lecturers](https://hr.umich.edu/working-u-m/my-employment/academic-human-resources/lecturers) (read through search results; the page blocked a direct fetch)
- [University of New Mexico Faculty Handbook B3.3](https://handbook.unm.edu/b3_3/)
- [Texas Tech OP 32.17, faculty appointments and titles](https://www.depts.ttu.edu/opmanual/OP32.17.php)
- [Inside Clemson, on the principal lecturer rank](https://blogs.clemson.edu/inside-clemson/?p=11586)
- [Colorado State Faculty Manual, section E](https://facultycouncil.colostate.edu/faculty-manual-section-e/)

## 2026-11-21

### User

`/commitall`

- Ran a shell command
- Ran a shell command

### Claude

Committed in two commits, and the working tree is clean:

- `1dfb3f3` adds `scripts/deeper.py` (field and rank gaps, the "below every colleague" share, cost of closing the gap, research multiplier, pay spread).
- `baf0546` has the campus-by-campus title adjustments in `scripts/classify.py` and `scripts/compare.py`, the `CLAUDE.md` update, and the regenerated `data/export/` files.

`scripts/deeper.py` was untracked; I added it without asking since it is the script you asked for. I found no stray debugging output in the changes.

## 2026-11-30

### User

Hey! Curious where we are on this study. Is it ready for me to blog about?

- Ran a shell command

### Claude

The analysis is ready to write from, but the package the blog post would be built on is not: the publishable export is missing the newer findings, and three judgment calls are still open. I'd call it a few hours of work short of a draft, not more data collection.

## What Is Solid

Everything is committed and reproducible from raw data across 18 sources and about 60 campuses, 23 of them with department data. The findings I'd stand behind:

- **Pay ratio:** teaching faculty earn about 70 cents on the dollar against same-rank tenure-line colleagues in the same department, ranging from 0.57 (UT Austin) to 0.87 (Toronto).
- **Ordering:** at the typical US campus, about nine in ten earn less than every one of those colleagues.
- **Rank:** the gap widens with promotion, from 0.74 at assistant to 0.63 at full.
- **Research multiplier:** on a half-and-half split, universities pay about 1.9 times as much for an hour of research as for an hour of teaching, and close to 3 times in business schools.
- **Spread:** tenure-line pay fans out over a career (5%, 10%, 19% by rank) while teaching pay stays flat at 7 to 9%.
- **Cost:** raising teaching pay to 80% of the department's same-rank median would cost about 3% of the compared faculty payroll.

## What Is Not Done

- **The export is behind.** `data/export/` has the campus and computer science comparisons with the corrected title mappings, but none of the six findings above except the pay ratio. The site's charts are built from that file, so it needs the field, rank, "below every colleague", multiplier, spread and cost tables added.
- **Three calls are yours and still open.** Whether a third lecturer rung maps to Associate (current, generous) or full Professor; whether Texas Tech's Professors of Practice count as teaching faculty; and whether Ohio State's law and engineering clinical faculty belong in its teaching track. None moves the headline, but each moves a named campus.
- **One mapping is still my assumption.** Wisconsin's Teaching Faculty I through IV to ranks was never checked against policy the way the lecturer campuses were, and Wisconsin is one of the lowest campuses in every table.
- **The seniority check is not in the repo.** The Clemson and Oregon result (the gap holds at every experience level) was ad hoc, and it answers the first objection a reader will raise.
- **No sources document or method section yet.** The site's data-essay template needs one.

*[A passage about the author's other writing is omitted.]*

My recommendation is to settle the three calls, let me check Wisconsin, fold the seniority check and the deeper tables into the export, and write the sources document. After that the website session has everything it needs.

### User

Let's fix the export. Third lecture can map to associate, but let's make sure we document all of this. Let's double-check Wisconsin, and add the seniority check to the repository. And complete the sources and methods so that we can include that as an appendix on the post.

- Ran a shell command
- Ran a shell command
- Ran a shell command
- Searched the web: UW-Madison title and total compensation "Teaching Faculty I" "Teaching Faculty II" "Teaching Faculty III" "Teaching Professor" assistant associate prefix acade…
- Started an agent: Fetch UW teaching title policy
- Ran a shell command
- Ran a shell command

### Claude

Checking Wisconsin's title policy now (reading the appendix that describes its instructional titles); the seniority script, export and methods appendix come next.

- Ran a shell command
- Ran a shell command
- Ran a shell command
- Ran a shell command
- Wrote `scripts/seniority.py`
- Ran a shell command


Fixing the seniority script: Oregon's rank dates all reset when it renamed its teaching titles, so I'm switching it to job start dates. Export and the methods appendix follow.

- Ran a shell command
- Ran a shell command


Export is rebuilt with all the new tables. Now pulling the final numbers and source list to write the methods appendix.

- Ran a shell command
- Ran a shell command
- Ran a shell command
- Ran a shell command


All four pieces are done, and nothing is committed yet. The Wisconsin check changed its result, and the corrected title mappings moved several of the headline numbers I gave you earlier.

## Wisconsin

My mapping of Teaching Faculty I through IV to professor ranks was wrong. Wisconsin's campus guidelines define a separate Teaching Professor series (Teaching Assistant, Associate and full Professor) as the career teaching track, and give Teaching Faculty levels no professorial equivalent. Level IV is actually paid less than level III in the data, so it is not a rank ladder.

I now count only the Teaching Professor series. That leaves 98 matched teaching faculty, down from 405, and moves Wisconsin's within-department ratio from 0.61 to 0.67. By rank it is 0.79, 0.75 and 0.50, so the steep drop at full rank is still there.

## Headline Numbers After the Corrections

These are the 22 US campuses with department data, after the Ohio State, Michigan and Wisconsin fixes:

| Measure | Now | Earlier figure |
|---|---|---|
| Within-department pay ratio, typical campus | 0.69 | about 0.70 |
| Paid less than every same-rank colleague | 88% | 92% |
| Research multiplier | 1.9 | 1.9 |
| Cost of reaching 80% of the tenure-line median | 2.5% of compared faculty pay | 3.1% |
| Ratio by rank, professorial-title campuses | 0.74, 0.72, 0.64 | 0.74, 0.71, 0.63 |
| Pay spread at full rank, teaching against tenure-line | 9% against 19% | same |

"Nine in ten" should now be "nearly nine in ten". Business is still the widest field at 0.52, a multiplier of 2.9.

## Seniority Check

`scripts/seniority.py` reproduces the earlier result. At Clemson the ratio is 0.67, 0.66 and 0.60 for lecturers at zero to three, three to six and six to ten years in position, against 0.66 overall. Oregon is noisier but shows no narrowing with experience.

One correction to what I did before: Oregon's rank dates are unusable, because its teaching titles were renamed recently and nearly all carry a date in the last three years. The script uses job start dates there, as the original ad hoc check did.

## Export

`data/export/teaching-pay.json` now carries everything: the campus and computer science comparisons, plus the within-department summary per campus (ratio, multiplier, share below every colleague, cost), fields, ranks, spread and seniority. The method notes inside it describe each measure.

## Sources and Methods

The appendix is at `data/export/sources-and-methods.md`. It covers:

- a table of all 17 sources used, with publisher links, period, what the pay figure is, and whether departments are given;
- who is counted and what is left out;
- the rank-matching rule, including the third lecturer rung mapping to Associate as you decided;
- a table of the five campus-specific decisions (Ohio State, Wisconsin, Michigan, New Mexico, Texas Tech) with the policy basis for each;
- how salaries are made comparable, each measure, the limitations, and the script order for reproducing it.

Two decisions I left as they were and documented, since you didn't rule on them: Texas Tech's Professors of Practice stay out, and Ohio State's law and engineering clinical faculty stay in.

The policy basis for Michigan comes from search-result excerpts of its HR page, which blocked a direct read; the appendix states the rule but you may want to confirm it against the lecturers' contract before publishing.

## Uncommitted

`scripts/seniority.py` and `data/export/sources-and-methods.md` are new; `scripts/classify.py`, `scripts/export.py`, `CLAUDE.md` and the two export data files are modified. Say the word and I'll commit them.

### User

Great work! Let's /commitall. And then let's think about what are the handful of graphs and statistics that would make this really apparent, and think Tufte style about effective, intuitive, and attractive data visualization.

- Ran a shell command

### Claude

Committed in two commits (`313c518` Wisconsin and the seniority script, `edcec76` the export and the methods appendix); the tree is clean.

On the graphics: I'd use three charts and one small table, and keep the remaining numbers in the prose. The story has three beats (how big the gap is, how it grows, what it would cost to fix) and each chart should carry exactly one.

## Chart 1: Where Teaching Faculty Sit Among Their Colleagues

This is the hero. One row per campus, sorted from widest gap to narrowest, on a shared horizontal axis where 1.0 means "paid the same as the typical same-rank colleague in your department".

- **Mark:** a thin line from the 10th to 90th percentile of teaching faculty, a thicker segment for the middle half, and a dot at the median.
- **Reference:** a single vertical rule at parity, labeled once. No other gridlines.
- **Right margin:** the share paid below every colleague, as a plain column of numbers, so the chart doubles as a table.
- **Contrast:** Toronto in a second color at the bottom, the only row whose range crosses parity. Illinois is labeled, since you disclose your stake.

A reader sees at once that at most campuses the entire range sits left of the line, which a bar chart of medians cannot show.

## Chart 2: Promotion Buys Less

A slopegraph with three columns (assistant, associate, full) and one line per campus in light grey, with the pooled line in the accent color and labeled at both ends: 0.74, 0.72, 0.64. Label only three or four campuses directly: Wisconsin (steepest), Illinois, Toronto (flat).

## Chart 3: One Track Fans Out, the Other Does Not

Two lines across the same three ranks: pay spread among same-rank colleagues, tenure-line rising 4%, 9%, 19% and teaching flat at 6%, 7%, 9%. It should sit beside Chart 2 at the same size and x-axis, so the pair reads as "the level falls and the spread never opens". This is the evidence for your evaluation argument.

## Table: Fields

Twelve rows is too few for a chart to beat a table. Sort by ratio and give three columns: field, pay ratio, research multiplier, with a small inline dot on a 0.5 to 1.0 scale in each row. Business (0.52, 2.9 times) and mathematics (0.62, 2.2 times) at the top make the service-teaching point without comment.

## Statistics for the Prose

- 69 cents on the dollar against same-rank colleagues in the same department.
- Nearly nine in ten paid less than every one of those colleagues.
- About twice as much for an hour of research as for an hour of teaching; nearly three times in business schools.
- Closing most of the gap would cost about 2.5% of what these campuses pay the faculty in the comparison.

The cost and the multiplier work better as sentences than as charts: each is one number per campus, and the multiplier is a transformation of Chart 1.

## Design Rules I'd Hold To

- **One accent color** for the teaching track, grey for tenure-line, used the same way in every chart.
- **Direct labels**, no legends, no chart borders, no gridlines except parity.
- **Sorted by the data**, never alphabetically.
- **Ratio axes need not start at zero** for dot and range marks, but the parity line must always be visible.
- **Captions state the finding**, not the chart type.

## What I Would Leave Out

A map (geography is not the story), a campus bar chart of medians (Chart 1 replaces it), dollar-salary charts across campuses (the pay bases differ, as the appendix says), and a scatter of ratio against anything.

## What This Needs

Chart 1 needs the 10th, 25th, 75th and 90th percentiles of the within-department ratio per campus, which the export does not carry yet; these are aggregates, so they fit the site's no-individuals rule. Everything else is already in `data/export/teaching-pay.json`. My next step would be to add those percentiles and draft the three charts as static SVG so you can react to real ones.

*The session ran out of context here and continued from an automatic summary, which is not reproduced.*

### User

Sounds good! Yes, let's proceed as you suggested.

- Loaded the `dataviz` skill
- Read `scripts/deeper.py`
- Read `scripts/export.py`
- Ran: Read the chart palette and mark specifications
- Ran: Show the rank and spread aggregates in the export
- Ran: Add ratio percentiles per campus and rebuild the export
- Ran: Find uses of the pooled rank labels and list the field rows
- Ran: Leave Toronto out of the pooled field and rank rows and rebuild

### Claude

Percentiles are in the export, and I've taken Toronto out of the pooled US rows for consistency (rank gradient is now 74%, 71%, 61%). Writing the chart script next.

- Ran: Read the measures section of the appendix and validate the two chart colors
- Ran: Write the chart script, draw the four charts and render them to images for checking


Agreed. Toronto is only out of the pooled US averages; it keeps its own highlighted row in the campus chart and its own colored line in the rank chart. Checking the renders now.

- Read `<scratch>/campus-ranges.png`
- Read `<scratch>/rank-gradient.png`
- Read `<scratch>/spread-by-rank.png`
- Read `<scratch>/fields.png`
- Ran: Fix label collisions and clipping, then redraw and re-render
- Read `<scratch>/campus-ranges.png`
- Read `<scratch>/rank-gradient.png`
- Read `<scratch>/spread-by-rank.png`
- Read `<scratch>/fields.png`
- Ran: Note the chart script in the project instructions and open the preview page


The four draft charts are drawn and should be open in your browser: `data/export/charts/preview.html`. Nothing is committed.

## What Is There

- **Where Teaching Faculty Sit Among Their Colleagues:** one row per campus, sorted from widest gap to narrowest, with the median, middle half and middle 80% against an equal-pay line. The right column gives the share paid less than every colleague. Toronto is the last row, in its own color.
- **Promotion Buys Less:** the ratio at assistant, associate and full rank. Each campus is a grey line, the US pooled line is blue (74%, 71%, 61%), and Toronto is orange (86%, 92%, 83%).
- **One Track Fans Out, the Other Does Not:** pay spread by rank, tenure-line rising from 4% to 19% and teaching track from 6% to 9%.
- **Business and Mathematics Pay Teaching Least:** fields as a table with an inline dot, the range across campuses, and the research multiplier.

## Two Things That Changed

- **Pooled US figures no longer include Toronto.** The rank and field averages had Toronto mixed in, while the spread figures did not. Leaving it out moves the rank gradient from 74%, 72%, 64% to 74%, 71%, 61%, and business from 0.52 to 0.51 (2.9 times). Toronto is still reported everywhere, on its own.
- **I was wrong that only Toronto's range crosses equal pay.** At Missouri, New Mexico and Missouri-St. Louis the top tenth of teaching faculty also reach it. At the other 19 US campuses, nine in ten teaching faculty sit below the line.

## On Toronto

It is the contrast in the first two charts, and the 23% in the right-hand column of the first chart is the starkest number on the page (against 66% to 99% in the US). It is missing from the spread chart because that needs five people per track per department at each rank. Across all ranks, Toronto's teaching stream is as spread out as its tenure stream (21% against 22%), which supports your evaluation point. I can add that as a labeled pair of points if you want it there.

## Loose Ends

- The Health and medicine range in the field chart is cut off at 105%; its highest campus is 115%.
- The colors are a neutral blue and orange, not your site's palette.
- I added `scripts/charts.py`, the percentiles in `deeper.py` and the export, and two paragraphs in the methods appendix (range of ratios, pooled figures).

### User

OK, these are OK. I don't love the triangle figures though. And the fan-out graph could show that visually using triangles, yes?

- Ran: Replace the two slope charts with one fan chart and render it
- Read `<scratch>/ranks-fan.png`
- Ran: Restore the line helper and redraw
- Read `<scratch>/ranks-fan.png`
- Ran: Shade wedges from the median to the highest-paid colleague and redraw
- Read `<scratch>/ranks-fan.png`

### Claude

I replaced the two slope charts with one, where the fan is the picture: refresh `data/export/charts/preview.html`.

Everything is plotted as a share of the tenure-line median at that rank, so that track is a flat line at 100%. Each track gets a shaded wedge from its median up to the highest-paid same-rank colleague in a typical department.

- **Tenure-line:** the wedge opens from 106% at assistant to 116% at associate and 146% at full.
- **Teaching track:** the median falls from 74% to 71% to 61%, and the wedge stays a thin sliver the whole way (82%, 77%, 70% at the top).
- **Toronto:** its teaching median sits between the two as an orange line (86%, 92%, 83%). It has no wedge because Toronto lacks enough departments at each rank.

The chart also shows that at full rank, the best-paid teaching professor in a typical department earns about 70% of what the median full professor does.

Two caveats belong in the caption or methods:

- **Department size:** "highest paid" depends partly on size. Tenure-line groups are usually larger than teaching groups, which by itself pushes their maximum up a little. The pay-spread measure does not have that problem and points the same way (19% against 9% at full rank), so the fan is not an artifact of size, but the wedge overstates it somewhat.
- **Different department sets:** the medians come from all matched departments, and the wedges only from departments with at least five people on each track.

I also tried a symmetric band using the spread measure. It is more defensible, but the fan is much less visible (the tenure-line band is only about ±10% at full rank). I can switch to it, or draw both, if you prefer rigor over impact here.

The campus chart and the field table are unchanged. Nothing is committed.

### User

OK, sorry. I still don't understand the triangles when there are three data points and one in the middle and you're filling them... why?

- Ran: Redraw the rank chart as separate rows per rank with no connecting lines
- Read `<scratch>/ranks-fan.png`
- Ran: Fix the overlapping rank labels and redraw
- Read `<scratch>/ranks-fan.png`

### Claude

You're right, and there was no good reason for it. Assistant, associate and full are three separate categories, so joining them with a line and filling under it implies something continuous between ranks that doesn't exist. The bend at associate was an artifact of that choice.

I've redrawn it with no connecting lines and no fill (refresh `data/export/charts/preview.html`). It now uses the same visual language as the campus chart:

- **Three groups of rows**, one per rank, on one horizontal scale where the vertical rule is the tenure-line median at that rank.
- **A dot at each track's median**, with a bar reaching to the highest-paid colleague at that rank in a typical department.
- **Tenure-line:** the bar grows from 106% to 116% to 146% down the page.
- **Teaching track:** the dot slides left from 74% to 71% to 61%, and its bar stays short (82%, 77%, 70%).
- **Toronto:** a dot in each group at 86%, 92% and 83%, with no bar because it lacks enough departments at each rank.

The same two caveats apply as before: "highest paid" is partly a matter of group size, and the bars come from the subset of departments with at least five people on each track.

Nothing is committed.

### User

Can we show spread at every rank, left to right, grouped vertical or horizontal bars?

- Ran: Add a grouped column chart of pay spread by rank and render it
- Read `<scratch>/spread-by-rank.png`

### Claude

Yes, and it reads better than anything before it. It's in the preview as a fourth figure (refresh `data/export/charts/preview.html`).

It is a grouped column chart: assistant, associate and full from left to right, with a teaching-track and a tenure-line column in each group. The height is the typical pay difference between two same-rank colleagues in a department.

| Rank | Teaching track | Tenure-line |
|---|---|---|
| Assistant | 6% | 4% |
| Associate | 7% | 9% |
| Full | 9% | 19% |

This uses the spread measure, which does not depend on group size, so it drops the caveat the "highest paid" bars needed. Toronto is not in it, because it doesn't have enough departments at each rank.

Decision for you: the row chart from the last round still carries "highest paid" bars, which now say the same thing less rigorously. I'd strip those bars and leave it as medians only (74%, 71%, 61%, with Toronto's 86%, 92%, 83%), so one chart shows the level falling and this one shows the spread. Say so and I'll make that change.

Nothing is committed.

### User

Ah, sorry. I was suggesting that you show the range for each, not just the difference, so it would also show the increase from assistant to full.

- Ran: Compute pay ranges by rank on a common department scale and export them
- Ran: Replace the spread columns with a range-by-rank chart and render it
- Read `<scratch>/rank-ranges.png`
- Ran: Move the reference label clear of the marks and redraw
- Read `<scratch>/rank-ranges.png`

### Claude

That makes sense, and it's a better chart: refresh `data/export/charts/preview.html`. It replaces the column chart.

Each rank now shows the actual range of pay for both tracks, left to right, on one vertical scale. To put ranks on a common scale without comparing dollars across campuses, everyone's pay is divided by the median tenure-line assistant professor in their own department, so 1.0 is a department's starting tenure-line salary.

| Rank | Teaching track median (middle 80%) | Tenure-line median (middle 80%) |
|---|---|---|
| Assistant | 0.74 (0.55 to 0.92) | 1.00 (0.95 to 1.07) |
| Associate | 0.81 (0.62 to 1.05) | 1.17 (1.04 to 1.36) |
| Full | 0.90 (0.72 to 1.21) | 1.54 (1.25 to 2.15) |

- **Both climb, at very different rates:** two promotions are worth 54% on the tenure line and about 23% on the teaching track.
- **Only one range opens:** the tenure-line range at full is several times wider than at assistant, while the teaching range barely changes.
- **New headline:** the typical full teaching professor earns less than the typical assistant professor in the same department (0.90), a number the piece did not have before.

Some things to know:

- **Assistant range is narrow by construction:** the tenure-line assistant range is measured against its own department median, so the growth in spread from there is real but the starting point is tight by definition.
- **Coverage:** this covers the US campuses with professorial teaching titles, in departments with at least two tenure-line assistant professors.
- **Toronto:** it is not in this chart. It still has its own row in the campus chart and its own dots in the by-rank row chart.
- **Overlap:** the by-rank row chart now overlaps with this one. I'd cut it down to medians only, or drop it and add Toronto here as a third series.

The new figures are in the export and the methods appendix. Nothing is committed.

### User

Good, thanks. I think that replaces the graph above.

- Ran: Compute the same pay ranges by rank for Toronto
- Ran: Drop the earlier rank chart, add Toronto to the range chart and redraw
- Read `<scratch>/rank-ranges.png`
- Ran: Label the US series explicitly and redraw

### Claude

Done: the earlier by-rank chart is gone, and the set is now three figures (refresh `data/export/charts/preview.html`).

1. **Where Teaching Faculty Sit Among Their Colleagues**, by campus.
2. **Promotion Opens One Range and Not the Other**, the range chart by rank.
3. **Business and Mathematics Pay Teaching Least**, by field.

Removing that chart would have dropped Toronto from the rank story, so I added Toronto's teaching stream to the range chart as a third series, measured the same way against Toronto's own assistant professors:

| Rank | US teaching track | Toronto teaching stream | US tenure-line |
|---|---|---|---|
| Assistant | 0.74 | 0.86 | 1.00 |
| Associate | 0.81 | 1.11 | 1.17 |
| Full | 0.90 | 1.20 | 1.54 |

Toronto's line makes the US picture look like a choice: its teaching stream gains about 40% over two promotions (against about 23% in the US), and its range opens with rank the way a tenure-line range does (0.77 to 1.50 at full). If you'd prefer the chart with only the two US series, it's a one-line removal.

The title describes the US pair; with Toronto in it you may want a different one. Nothing is committed.

### User

Nice! Let's /commitall.

- Ran: Review pending changes and check for stray debugging output
- Ran: Commit the analysis changes and the charts as two commits

### Claude

Committed in two commits, and the tree is clean:

- `49c7c16` adds the per-campus percentiles and the pay ranges by rank, and takes Toronto out of the pooled US figures (export and methods appendix updated to match).
- `0b1fbfb` adds `scripts/charts.py`, the three SVG figures with their preview page, and the note in `CLAUDE.md`.

The chart script and the `data/export/charts/` folder were untracked; I included them without asking, since they are the work you just reviewed. No debugging output was found.

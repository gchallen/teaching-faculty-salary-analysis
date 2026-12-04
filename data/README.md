# Data Sources and Attribution

Every figure in this project is computed from salary records published by the organizations below. They did the work of releasing these records; this project only reads them. If you reuse anything here, please credit the original publisher as well as this repository.

`sources.csv` lists every raw file with its publisher, address, the period it covers, the date it was retrieved, its size and its SHA-256.

## How Reuse Terms Were Checked

Each source's page was read for a license or terms of use when the source was inventoried on November 16 and 17, 2026, several were read again on December 3, 2026, and the sources added on December 4, 2026 were read that day. "None stated" means no license or reuse condition was found on the pages read. It does not mean the publisher has granted permission, and nothing here is legal advice.

The licenses in this repository cover the code and the aggregate results. They do not cover any raw file: those remain subject to whatever rights and terms their publishers hold.

## Files Mirrored in This Repository

These are published by a government or by the university itself, and either a license allows unmodified copies or no restriction on copying was found. They are stored unmodified in `raw/`.

| Folder | Publisher | Covers | Reuse terms found |
|---|---|---|---|
| `california-sco-uc` | [California State Controller, Government Compensation in California](https://gcc.sco.ca.gov/Reports/RawExport.aspx) | Calendar year 2025 | None stated. The download page says data is posted as submitted by each employer. The file has no employee names. |
| `illinois-gray-book-2026-27` | [University of Illinois Board of Trustees](https://www.trustees.uillinois.edu/trustees/resources/26-27-Gray-Book-Chicago.docx) | 2026-27 appointments, dated 2026-08-24 | None stated in the explanatory notes or on the index page. |
| `michigan-salary-disclosure` | [University of Michigan Office of Budget and Planning](https://obp.umich.edu/wp-content/uploads/pubdata/mandatoryreports/salary_disclosure_2024.pdf) | Appointments as of 2024-11-01 | None stated in the document. |
| `unc-system` | [UNC System Office Salary Information Database](https://uncdm.northcarolina.edu/salaries/index.php) | Snapshot as of 2026-09-30 | None stated; the database opens from a click-through welcome page with no conditions. |
| `ohio-state` | [Ohio State University Human Resources](https://apps.hr.osu.edu/public/documents/salaries/2026-Salaries-Combined.xlsx) | Salaries as of 2026-09-30 | None stated (the site has a privacy statement only). |
| `iowa-salary-book` | [State of Iowa, Iowa Data Hub](https://idh-be.iowa.gov/api/v1/datasets/1001/rows.csv) | State salary book, all fiscal years through FY2026 | Creative Commons Attribution 4.0, stated on the [dataset page](https://data.iowa.gov/catalog/dataset/1001). Publishing agency: Iowa Department of Administrative Services. |
| `oregon` | [University of Oregon Institutional Research](https://uoregon.sharepoint.com/:b:/s/UOInstitutionalResearchPublicMaterials/IQBNH2t_wE6dR4LPEpxgTIF2AdBkoxxg9XxSdncj8BOnl5M) | Unclassified employees on record 2025-11-01 | None stated. |
| `massachusetts-cthru` | [Massachusetts Comptroller, CTHRU statewide payroll](https://cthru.data.socrata.com/resource/9ttk-7vz6.csv) | Year 2025, University of Massachusetts System rows only (filtered in the API query) | None stated on the payroll site or in the dataset's metadata. The Commonwealth's [terms of use](https://www.mass.gov/massgov-terms-of-use) say material on its websites that is available without a login is public record, that most of it can be copied and used for any purpose, and that material in which the Commonwealth holds copyright may be used only as fair use, which it describes as including research (read December 3, 2026). |
| `missouri` | [University of Missouri System, via MOspace](https://mospace.umsystem.edu/handle/10355/43679) | 2025-26 salary report, all four campuses | Creative Commons Attribution-NonCommercial-NoDerivs 4.0, stated in the license file attached to the [item](https://hdl.handle.net/10355/110985). The repository's pages add that items are protected by copyright, with all rights reserved, unless otherwise indicated (read December 3, 2026). The file is reproduced here unmodified and for non-commercial use. |
| `colorado-state` | [Colorado State University Institutional Research](https://www.ir.colostate.edu/wp-content/uploads/sites/21/2023/07/CSU_Compensation_Report.xlsx) | Extract dated 2026-11-11 | None stated on the report page. The site-wide disclaimer was not read. |
| `clemson` | [Clemson University, Clemson OPEN](https://open.clemson.edu/salary/52/) | FY2026 Salary Report - All tabs, data from 2025-10-01 | None stated on the listing. |
| `florida-bog` | [Florida Board of Governors, via Florida Has a Right to Know](https://prod.flbog.net/ords/f?p=140:1::::::) | Spring 2026, all 12 state universities | None stated; the site notes that confidential or exempt information is excluded. |
| `connecticut-open-payroll` | [Connecticut Office of the State Comptroller, Open Payroll](https://openpayroll.ct.gov/) | University of Connecticut paychecks, calendar 2026 through October 16 (stored gzip-compressed) | None seen on the site (checked 2026-12-04). |
| `maine-ums` | [University of Maine System](https://www.maine.edu/human-resources/reports/) | Regular employees, November 2026 | None seen on the reports page (checked 2026-12-04). |
| `usnh-salary-book` | [University System of New Hampshire](https://www.usnh.edu/sites/default/files/media/2026-07/usnh-salary-book-2026.pdf) | Base pay as of 2026-06-30 | None stated in the document (checked 2026-12-04). |
| `uvm-base-pay` | [University of Vermont](https://www.uvm.edu/d10-files/documents/2025-11/Final-FY26-Base-Pay.pdf) | Base pay as of 2025-11-01 | None stated in the document (checked 2026-12-04). |
| `idaho-transparent` | [Idaho State Controller's Office, Transparent Idaho](https://transparent.idaho.gov/workforce-salary) | Pay rates of all state employees as loaded 2026-12-04 | None seen (checked 2026-12-04). |
| `georgia-open` | [Georgia Department of Audits and Accounts, Open Georgia](https://open.ga.gov/download.html) | Fiscal year 2025, all state, university and school district personnel | The download page says the files are an unaudited compilation, an open record under Georgia law, used at the user's own risk. No reuse restriction seen (checked 2026-12-04). |
| `kansas-kanview` | [Kansas Department of Administration, KanView](https://kanview.ks.gov/DataDownload.aspx) | Fiscal year 2026, all state agencies | The [terms of use](https://kanview.ks.gov/Terms.aspx) have users certify under K.S.A. 45-220(c)(2) that they will not use, sell or pass on any list of names from the records for the purpose of selling goods or services to the people listed. **Anyone reusing this file is bound by the same condition** (read 2026-12-04). |

## Files Not Mirrored

These are listed in `sources.csv` but are not stored here. `scripts/fetch.py` downloads each from its publisher and checks it against the recorded checksum. They are kept out for one of three reasons: the publisher is a student newspaper or volunteer project that states no license and may correct or remove entries; the publisher's terms do not clearly allow redistribution; or the analysis does not use the file.

| Folder | Publisher | Covers | Reuse terms found |
|---|---|---|---|
| `texas-college-salaries` | [Texas College Salaries (volunteer site, from Public Information Act requests)](https://drive.google.com/drive/folders/1RHnj46y3B5X8T4siwudKJOBmuJYDAMRF) | Export of 2026-05-25 | None stated; the site's FAQ invites downloading the raw data. |
| `ontario-salary-disclosure` | [Government of Ontario, Public Sector Salary Disclosure](https://www.ontario.ca/public-sector-salary-disclosure/2025/all-sectors-and-seconded-employees/) | Calendar year 2025 | Ontario publishes open data under the [Open Government Licence – Ontario](https://www.ontario.ca/page/open-government-licence-ontario), which does not extend to personal information. Whether this file carries that licence could not be confirmed from its page. |
| `ubc-sofi` | [University of British Columbia Finance](https://vpfo-finance-2024.sites.olt.ubc.ca/files/2026/10/FY26-UBC-Statement-of-Financial-Information.pdf) | Year ended 2026-03-31 | Not checked. The file lists names without titles and no script reads it. |
| `new-mexico` | [University of New Mexico Sunshine Portal](https://sunshine.unm.edu/cache/salary-book.json) | Salary book last updated 2026-11-06 | No terms on the salary pages. The university's [site-wide notice](https://www.unm.edu/legal.html) allows use "for non-commercial, personal, or educational purposes only" without modification. |
| `arizona-state-press` | [The State Press (student newspaper; data from ASU by records request)](https://raw.githubusercontent.com/TheStatePress/SalaryList/HEAD/data-csv/2025.csv) | Calendar year 2025 | No license on the repository and no terms on the article. |
| `wisconsin-wuu` | [Wisconsin University Union (UW-Madison records-request release)](https://drive.google.com/drive/folders/1kpRy_g0RB04DE2HWsEGa7aareKl6vdIj) | UW-Madison faculty and staff, September 2026 | None stated on the folder. The data dictionary says the records were obtained through Wisconsin public records requests. |
| `maryland-diamondback` | [The Diamondback (student newspaper; data from the University of Maryland)](https://api.dbknews.com/salary/year/2025) | 2025 salary guide | None stated for the data (the site's code is BSD-3-Clause, which does not cover it). |
| `vcu-commonwealth-times` | [The Commonwealth Times (student newspaper; data from VCU by FOIA)](https://docs.google.com/spreadsheets/d/1QKy6J5R1itXlScoFJclv6Ne-3u2zSVnF4quHCAebUGU) | 2026 salaries and 2025 earnings | None stated. The paper says the data is public information as supplied by the university, with some names removed on request. |

## Corrections and Concerns

If you publish one of these sources and want it credited differently or removed from this repository, or if you are named in a mirrored file and have a concern, please open an issue. The authoritative copy of every file is the publisher's.

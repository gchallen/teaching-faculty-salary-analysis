# Source Inventory

One JSON file per region, listing where individual-level salary data can be found for each public university in scope. This is a survey of what exists and how accessible it is. No salary data is collected at this stage.

## Scope

About 100 leading public universities nationwide, all fields. Most salary disclosure is set at the state level, so the survey is organized by state: each state's entry covers the state-level source (if any), then each listed institution.

## File Format

`<region>.json` is an object with two arrays.

`states`: one entry per state.

- `state`: two-letter code.
- `summary`: two or three sentences on how salary disclosure works in the state (law, portal, known exemptions).

`institutions`: one entry per institution.

- `institution`, `state`.
- `best_access`: one of `bulk_download`, `search_only`, `pdf`, `records_request`, `none_found`. The best route across all sources.
- `sources`: array, best first. Each has:
  - `name`, `url`.
  - `publisher`: `institution`, `state`, `news`, or `third_party`.
  - `access`: `bulk_download`, `search_only`, `pdf`, or `records_request`.
  - `format`: for example CSV, XLSX, PDF, HTML table, API.
  - `latest_year` and `years_available`.
  - `fields`: object with `name`, `title`, `department`, `fte`, `appointment_months` as `yes`, `no`, or `unknown`, and `pay_type` as `base`, `gross`, `both`, or `unknown`.
  - `terms`: any terms of use, scraping restrictions, or login requirement. `none seen` if you looked and found none.
  - `verified`: `loaded` if you opened the page and saw the data or download link yourself, `search_result_only` if you only saw it in search results, `blocked` if the page would not load.
  - `checked`: date checked, YYYY-MM-DD.
  - `notes`: anything that affects use, such as a salary floor, missing part-time staff, or stale data.
- `notes`: institution-level caveats, such as an exemption from the state records law.

## Rules

- Report only what you verified, and mark how you verified it. A source remembered but not found is not a source.
- Do not download bulk datasets, submit records requests, or create accounts. Loading a page and running one test search is fine.
- Do not record any individual's name or salary.
- Prefer official sources (institution, state) over news and third-party sites, but list all usable ones.

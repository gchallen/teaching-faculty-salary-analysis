# Public Teaching Faculty Salary Data

Explore which US colleges and universities publish individual salary data, and use it to compare how teaching-focused faculty are paid at different institutions. The Illinois Gray Book is the model of a good source.

## Status

Source inventory done for 110 schools (`inventory/`, format in `inventory/README.md`, merged table in `inventory/summary.csv`). Salary data parsed for 25 sources covering 63 campuses in the US and Ontario; the list is the `SOURCES` table at the bottom of `scripts/normalize.py`.

- The repository is public. Raw files live in `data/raw/<source>/`, with provenance in `data/sources.csv`. Files published by governments and universities are committed where no restriction on copying was found; `data/README.md` credits every source and records the reuse terms found. Files from the five intermediaries (Texas College Salaries, State Press, Diamondback, Commonwealth Times, Wisconsin University Union) plus Ontario and New Mexico (terms unclear) and the unused UBC statement, are ignored and downloaded by `scripts/fetch.py`, which checks them against the recorded checksums. `data/processed/` names individuals, is ignored, and is rebuilt by the scripts.
- `scripts/normalize.py` parses raw files into `data/processed/<source>.csv` (the Michigan PDF takes about ten minutes).
- `scripts/classify.py` holds the per-source title rules and writes `data/processed/faculty.csv` and `summary.csv`.
- `scripts/compare.py` compares teaching-track with tenure-line pay at the equivalent rank, campus-wide and within department, and writes `data/processed/rank_comparison.csv`.
- `scripts/cs.py` repeats the comparison inside computer science departments (`data/processed/cs_comparison.csv`).
- `scripts/deeper.py` adds the gap by field and rank, the share paid below every colleague, the cost of closing the gap, the research multiplier and pay spread (`data/processed/deeper_*.csv`).
- `scripts/seniority.py` checks the gap within bands of years in position at Clemson and Oregon (`data/processed/seniority.csv`).
- `scripts/export.py` writes the aggregates meant for publication to `data/export/` (committed; no names, cells under five people suppressed).
- `scripts/charts.py` draws the figures for the piece from the export as static SVG (`data/export/charts/`, with a `preview.html`).
- Run scripts with `.venv/bin/python -I`; `cs.py`, `deeper.py` and `seniority.py` import `compare.py`, so run them without `-I`.
- `scripts/render_conversation.py` renders the session logs into `conversation/` (no tool output, screenshots or injected text). Rerun it before publishing new work and check the result for named people.
- `data/reference/Teaching Track Survey.xlsx` lists teaching-track titles for 56 CS departments. It is a community survey, kept locally only (ignored), and no script reads it.

Scope and decisions:

- All fields, not just CS. About 100 leading public universities, plus Canada.
- Cross-sectional: latest year per source, no time series.
- Always report two views: teaching faculty campus-wide, and within the same department.
- Lecturer maps to Assistant Professor and Senior Lecturer to Associate Professor only where a campus has no professorial teaching titles.
- Lecturer ladders were checked against each campus's policy: a third rung (Principal Lecturer, Master Instructor) also maps to Associate Professor, the generous choice; Michigan's Lecturer I/III are the base rank and II/IV the senior one; Ohio State's teaching track is its "- Clinical" professors outside the health colleges, not its lecturers. Wisconsin's teaching track is the Teaching Professor series only, not Teaching Faculty I-IV. Texas Tech's Professors of Practice are not counted.
- The reasons for every such decision are written up in `data/export/sources-and-methods.md`, the appendix for the published piece; keep it in step with the scripts.
- Sources with gross pay only (Georgia, Kansas) are included with `salary_basis` `gross` and a $30,000 floor (`GROSS_FLOOR` in `scripts/classify.py`); sources with no department are included campus-wide only.
- Not usable so far: University of Idaho (no rank in titles), Indiana and Purdue (job category only), California State University (part-time lecturers, no FTE), Washington (file only by email request to LEAP), Michigan State and Nevada (latest files are 2022 and 2021), SUNY (search-only third party; see `inventory/northeast.json`), UBC (no titles), McMaster and VCU (teaching faculty hold plain professor titles), Maryland lecturers (no FTE), Florida State (no lecturer class title). The University of Florida's tenure-line baseline still includes medical faculty.
- Every raw file, committed or fetched, must have a row in `data/sources.csv`, so the analysis can be rerun and its provenance shown.
- Nothing that names an individual goes in code comments, documents, commit messages or `conversation/`.

## Plan

1. **Scope:** fix the institution list, fields, and title taxonomy.
2. **Source inventory:** for each school, record the source, URL, format, available fields, years covered, and access method (bulk download, search form, PDF, records request). Output is one table rating accessibility.
3. **Pilot:** take three or four schools with different source types end to end to surface normalization problems.
4. **Full collection and analysis:** only after the pilot shows what is comparable.

## Source Types

- Institution-published salary books (Illinois Gray Book, Michigan salary disclosure).
- State transparency portals.
- Newspaper and third-party databases: check freshness and terms of use before relying on them.
- Public records requests, as the fallback.
- Aggregate surveys (IPEDS, AAUP, CRA Taulbee): no individual records, but useful as cross-checks and for private schools.

## Data Rules

- Record provenance for every dataset: source URL, retrieval date, and the year the data covers.
- Keep raw downloads unmodified; do all cleaning in scripts so it can be rerun.
- Never compare salaries without checking, per source: base versus gross pay, 9- versus 12-month appointment, and FTE. Note in the inventory when a source does not say.
- Teaching-focused titles differ at every school (Teaching Professor, Lecturer, Professor of Instruction, Professor of Practice, Clinical, Instructor, UC's Lecturer with Security of Employment). Keep an explicit per-school title mapping rather than matching on keywords.
- The records are public but name individuals. Report distributions and aggregates, not named people, unless asked otherwise.
- Do not state that a source exists or is current from memory: verify it and record the date checked.

## Conventions

- Python dependencies go in a virtual environment (`.venv`).
- Do not commit without explicit permission.

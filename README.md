# Teaching Faculty Salary Analysis

How are teaching-track faculty paid compared with tenure-line faculty of the same rank, on the same campus and in the same department? This repository answers that from the individual salary records that public universities and their governments publish.

It holds the source inventory, the raw files, the analysis scripts, the aggregate results, and a record of the conversation in which the analysis was designed.

## What Is Here

- **Source inventory:** where individual salary data can be found for 110 public universities, and how accessible it is (`inventory/`).
- **Salary records:** 25 sources covering 63 campuses in the United States and Ontario, the latest year available in late 2026 (`data/raw/`, listed in `data/sources.csv`).
- **Results:** pay ratios campus-wide and within department, by rank and field, with the measures built on them (`data/export/`).
- **Methods:** every source, title mapping and calculation, with its limitations (`data/export/sources-and-methods.md`).

Across the 24 United States campuses with department-level data, a teaching-track member at the median is paid about 74 percent of the same-rank tenure-line median in their own department at the assistant level, 71 percent at associate and 62 percent at full. The methods document explains what these figures do and do not show.

## Layout

| Path | Contents |
|---|---|
| `inventory/` | One JSON file per region and a merged `summary.csv`; format in `inventory/README.md` |
| `data/README.md` | Attribution: every source, its publisher and the reuse terms found |
| `data/sources.csv` | Publisher, address, coverage, retrieval date, size and SHA-256 of every raw file |
| `data/raw/` | Raw files exactly as downloaded |
| `data/export/` | Aggregate results (`teaching-pay.json`, `teaching-pay-campuses.csv`), charts and the methods document |
| `scripts/` | The analysis, in the order given below |
| `conversation/` | The conversation behind the project, rendered as Markdown |

## Reproducing the Results

You need Python 3.11 or later.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -I scripts/fetch.py        # the files not kept here (see Data)
.venv/bin/python -I scripts/normalize.py    # about ten minutes, most of it the Michigan PDF
.venv/bin/python -I scripts/classify.py
.venv/bin/python -I scripts/compare.py
.venv/bin/python scripts/cs.py
.venv/bin/python scripts/deeper.py
.venv/bin/python scripts/seniority.py
.venv/bin/python -I scripts/export.py
.venv/bin/python -I scripts/charts.py
```

Intermediate tables go to `data/processed/`, which is not committed because it names individuals.

## Data

The records are public, and they name people. The rules this project follows:

- **Results are aggregates.** Nothing in `data/export/` names anyone, and any comparison with fewer than five people on either side is suppressed.
- **Files from governments and universities are mirrored** in `data/raw/` unmodified where a license allows it or no restriction on copying was found, so the analysis can be rerun against exactly what was read.
- **Other files are fetched, not mirrored.** Five sources are student newspapers and volunteer projects that obtained records by public records request and state no license; two more (Ontario and New Mexico) have terms that do not clearly allow redistribution; and one (British Columbia) is not used. `scripts/fetch.py` downloads each from its publisher and checks it against the recorded checksum, warning if the publisher has changed it since.
- **Every source is credited** in `data/README.md`, with the reuse terms found for each and the date they were checked.
- **Dollar figures are not comparable across sources.** Some report a base rate, some an annual rate, some pay received. Each campus carries a `salary_basis` in the results; `gross` marks the weakest, where the source reports everything paid in a year. Ratios are computed inside one campus for that reason.

If you are named in a file mirrored here and want to raise a concern, please open an issue. The authoritative copy remains with the publisher listed in `data/sources.csv`.

The titles used for teaching faculty in computer science departments were first oriented by a community-maintained survey of teaching-track positions, which is not redistributed here and which no script reads. The title rules in `scripts/classify.py` were each checked against campus policy.

## The Conversation

This analysis was carried out by Geoffrey Challen working with Claude, Anthropic's AI model, in Claude Code. `conversation/` holds that exchange so that readers can see how each decision was reached, including the false starts.

It is a rendering and not the raw log. It keeps what was typed, what Claude replied, and one line for each action Claude took. It leaves out tool output (which contains named salary records), screenshots, Claude's private reasoning and text injected by the software, and it shortens local paths. `scripts/render_conversation.py` is the script that produced it and documents exactly what is dropped.

## Contributing

Corrections and new campuses are welcome: see `CONTRIBUTING.md`. The most useful contributions are a title mapping that is wrong for a campus you know, and a source for a campus that is missing.

## License

- **Code** (`scripts/`): MIT, in `LICENSE`.
- **Inventory, aggregate results, charts, methods document and conversation:** Creative Commons Attribution 4.0, in `LICENSE-CC-BY-4.0.txt`.
- **Raw files** (`data/raw/`): these belong to their publishers and are reproduced as public records. Neither license above applies to them. See `data/README.md`. Two carry licenses of their own: the Iowa file is published under CC BY 4.0 by the Iowa Department of Administrative Services, and the Missouri report under CC BY-NC-ND 4.0 by the University of Missouri, so it may not be altered or used commercially.

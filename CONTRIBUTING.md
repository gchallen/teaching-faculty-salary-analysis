# Contributing

Thank you for helping. Open an issue to discuss anything substantial before sending a pull request.

## Correcting a Title Mapping

Every campus names its teaching positions differently, and the mappings in `scripts/classify.py` are the part of this analysis most likely to be wrong. If one is wrong for your campus:

1. Say which titles belong to the career teaching track and which rank each corresponds to.
2. Point to the policy that says so: a faculty handbook section, a union contract, a provost's guideline. Mappings are decided on documents, not on what the pay suggests.
3. Change the rule in `scripts/classify.py` and record the decision and its basis in the table under "Matching Ranks" in `data/export/sources-and-methods.md`.

## Adding a Campus

1. **Find the source.** Check `inventory/` first; it may already be listed. Prefer a file the university or its government publishes over a third-party copy.
2. **Check what the salary means** before anything else: base or gross pay, nine- or twelve-month appointment, and whether FTE is given. A source that cannot answer these may still be usable, but the methods document has to say so.
3. **Save the raw file unmodified** under `data/raw/<source>/` and add a row to `data/sources.csv` with its publisher, address, coverage, retrieval date, size and SHA-256. If the publisher is not a government or university and states no license, do not commit the file: add it to `scripts/fetch.py` and `.gitignore` instead.
4. **Add a parser** to `scripts/normalize.py` and register it in `SOURCES`.
5. **Add title rules** to `scripts/classify.py`, matching titles exactly and not by keyword.
6. **Rerun the scripts** in the order given in the README and update the source table in `data/export/sources-and-methods.md`.

## Rules

- **No named individuals** in code comments, issues, pull requests, results or discussion. Report distributions and aggregates.
- **Suppress small cells:** no published comparison with fewer than five people on either side.
- **Do all cleaning in scripts.** Never edit a raw file by hand.
- **Verify, then record.** Do not state that a source exists or is current without checking it, and record the date you checked.
- **Respect access controls.** Do not get around logins, paywalls, bot checks or terms of use to obtain data.

## Development

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Run scripts with `.venv/bin/python -I`, except `cs.py`, `deeper.py` and `seniority.py`, which import `compare.py` and need to run without `-I`.

# Session 2

> This is a rendering of a working conversation, not a statement of results. Figures quoted along the way were often revised later, sometimes because a title mapping turned out to be wrong. The figures in `data/export/` and the account in `data/export/sources-and-methods.md` are the ones to rely on.

## 2026-12-03

### User

Great work on this! I'm wondering if we can publish this repository for others to use and contribute to? We'd want to include all data sources, analysis scripts, as well as the entirety of our conversation that resulted in the analysis. Is that possible?

### Claude

I'll check what's actually in the repository and where the conversation transcripts live before answering.

- Ran: Survey repository size, contents, remotes and large files
- Ran: Locate session transcripts for this project and measure them
- Ran: Show the provenance table and inventory format
- Ran: List each raw source's publisher and any recorded terms of use
- Ran: Scan the session transcripts for tools used, emails, secrets and paths outside the project
- Ran: Check for transcripts under the other account and for screenshots or private instructions inside them


Yes, it's possible, and the repository is in better shape for it than most. The code and aggregates can go out nearly as they are, but the raw data and the transcripts each need a decision first.

## What Is Ready

- **Provenance:** all 24 raw files have a row in `data/sources.csv` with URL, retrieval date and SHA-256.
- **Size:** `data/raw` is 171 MB and the largest file is 46 MB (the Ontario CSV), so it fits on GitHub without LFS.
- **Aggregates:** `data/export/` already has no names and suppresses small cells.
- **Missing:** there is no remote, no README and no LICENSE yet.

## Raw Data

The raw files name every employee, which is the one place publication cuts against the project's own rule of reporting aggregates, not people.

- **Government and university sources (15 of 20):** these are published by the institutions or states themselves, so mirroring them is low risk. I have not checked each one's reuse terms; the inventory mostly records "none seen", which is not the same as permission.
- **Intermediary sources (5):** Texas College Salaries, The State Press, The Diamondback, The Commonwealth Times and the Wisconsin University Union obtained their data by records request. None states a data license. The Commonwealth Times removes names on request, so a mirror would freeze a copy that ignores later removals.
- **`Teaching Track Survey.xlsx`:** I don't know whose this is or whether it is yours to redistribute.

My recommendation is to commit the government files and replace the five intermediary ones with a fetch script that downloads from the recorded URL and checks the hash. Since the raw files are already in git history, dropping any of them means publishing from a fresh history, not pushing the current 19 commits.

## Conversation Transcripts

The transcripts exist: two sessions plus eight subagent logs, 34 MB of JSONL from 2026-11-16 to today, with about 69 turns typed by you. I would not publish them raw, because they contain:

- **Your private global instructions:** these are injected into every session, including your account setup, both email addresses and local paths.
- **87 browser screenshots:** I have not reviewed what else is visible in them.
- **Named salary rows:** raw tool output includes large amounts of them.
- **Harness records:** internal bookkeeping that is of no use to a reader.

A pattern scan found no real credentials, but that is not a full review.

What works is a rendered version: your prompts, my replies, and each tool call as a one-line summary, with tool output, screenshots and injected instructions dropped. That keeps the reasoning and every methodological decision readable, and I can write the script that produces it so the redaction is reproducible.

## Decisions for You

1. **Raw data:** do you want my recommended split, everything mirrored, or everything fetch-only?
2. **Survey file:** where did `Teaching Track Survey.xlsx` come from, and can it be shared?
3. **License:** I'd suggest MIT for the scripts and CC BY 4.0 for the aggregates and write-up, with the raw files stated as belonging to their publishers.
4. **Transcripts:** is the rendered, redacted form acceptable, and will you read it through before it goes public?
5. **Destination:** which GitHub account and repository name?

Once you answer, I can write the README, licenses, contribution guide, fetch script and transcript renderer locally for your review. Nothing gets committed or pushed until you say so.

### User

1. Yes, I'm OK with your recommendation; thanks. 2. I don't think we used that for anything critical, so I'd just reference it somewhere or extract whatever list we might have used. 3. Agreed with your recommendations. 4. Yes, let's do the rendered form. I don't plan to read them but I'll trust your judgement. Check carefully using a few different models and flag anything for review. 5. Somewhere on gchallen, maybe gchallen/teaching-faculty-salary-analysis or similar?

- Ran: Check how the survey file and the five intermediary sources are used
- Ran: Outline the user turns and record structure of the two main sessions
- Ran: Find how the survey spreadsheet entered the project and what it holds
- Ran: Recover how the five intermediary files were originally downloaded
- Ran: Inspect subagent briefs, message tool inputs and the active source list

### Claude

Surveying is done; now writing the fetch script for the five intermediary sources and the transcript renderer.

- Wrote `scripts/fetch.py`
- Ran: Test the fetch script against the live publishers in a scratch copy
- Wrote `scripts/render_conversation.py`
- Ran: Render the transcripts and preview the start of the first session


The fetch script works (five of six files verified byte-identical against the publishers) and the transcripts are rendered; now checking the rendered text for named people and private details.

- Ran: Match every name in the salary records against the rendered transcripts and list leftover private details
- Ran: Hide undescribed shell commands and re-render
- Started an agent: Privacy review (Opus)
- Started an agent: Privacy review (Sonnet)
- Started an agent: Privacy review (Haiku)
- Ran: Read the rest of the methods appendix and the export's headline figures
- Ran: Add license texts and ignore rules, and check the inventory for personal names or emails
- Wrote `README.md`
- Wrote `CONTRIBUTING.md`
- Ran: Run the same name and private-detail check over the rest of the files to be published


README, licenses, contribution guide and fetch script are written; three reviewers (Opus, Sonnet, Haiku) are still reading the rendered transcripts. Tidying the remaining docs while they finish.

- Ran: Remove hardcoded personal paths from the renderer and bring the methods document and project notes in step
- Ran: Check GitHub login and whether the proposed repository name is free


The local work is in place and the repository name `gchallen/teaching-faculty-salary-analysis` is free. I'm waiting on the three model reviews of the rendered transcripts before deciding what to change or flag; I'll pick up when they report.

- Ran: Read the passages the first reviewer flagged
- Ran: Look up the group sizes behind the computer science table quoted in the transcript
- Ran: Scan the rendered transcripts for other small-group or single-person pay figures
- Ran: Check what the Wisconsin file's own documentation says about who published it
- Ran: Add review-driven redaction rules to the renderer and re-render


Two of three reviews are in and agree; I'm applying their findings as redaction rules in the renderer and checking the result.

- Ran: Verify the redactions changed only the intended lines
- Ran: Confine the table redaction to the one table and re-render


Redactions from the first two reviews are applied and confined to the intended lines. One review (Haiku) is still running; I'll fold in anything new it finds and then give you the full list of what was changed and what needs your call.

- Ran: Move the unused UBC name list to fetch-only and test its download
- Ran: Final re-render, repeat the name and private-detail checks, and list what would be published


*The rest of this session reviewed these transcripts before publication. It is omitted because it quotes the passages that were removed; the rules that removed them are in `scripts/render_conversation.py`.*

"""Render the Claude Code session logs behind this project as readable Markdown.

The raw logs are not published: they hold tool output with named salary records,
browser screenshots, and private configuration. This script keeps what a reader
needs to follow the work and drops the rest.

Kept:    what the user typed, what Claude wrote in reply, and one line per tool
         call (what it was for, or the address or file it touched); messages
         between the main session and the agents it started.
Dropped: tool output, screenshots, Claude's private reasoning, instructions the
         software injects, automatic summaries written when a session ran out of
         context, and messages exchanged with sessions working on other projects.
Changed: paths on the author's machine are shortened and email addresses are
         removed. A few passages are cut or shortened by the REDACT rules below:
         pay figures for groups of fewer than five people, remarks relayed from
         another project about the author's other writing, discussion of where
         the write-up might be submitted, two links, and the end of the last
         session, which quotes what was removed.

Usage:
    python3 -I scripts/render_conversation.py <session-log-directory> [conversation]
"""

import json
import re
import sys
from pathlib import Path

PROJECT = str(Path(__file__).resolve().parent.parent)
HOME = str(Path.home())

SCRUB = [
    (re.compile(r"/(?:private/)?tmp/claude-\d+/[^\s\"'`)]*?scratchpad"), "<scratch>"),
    (re.compile(r"/(?:private/)?tmp/claude-\d+(?:/[\w.-]+)*"), "<scratch>"),
    (re.compile(re.escape(PROJECT) + r"/?"), ""),
    (re.compile(re.escape(HOME)), "~"),
    (re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b"), "[email removed]"),
]
def small_cells(table: str) -> str:
    """Keep the first three columns; drop rows that count fewer than five people."""
    kept = []
    for row in table.splitlines():
        cells = row.strip("|").split("|")[:3]
        count = cells[1].strip()
        if count.isdigit() and int(count) < 5:
            continue
        kept.append("|" + "|".join(cells) + "|")
    return "\n".join(kept) + "\n"


# Passages removed or shortened after review. Each rule matches on structure, not
# on the text it removes, so the rules themselves give nothing away.
OMITTED = "*[A passage about the author's other writing is omitted.]*"
REDACT = [
    # A working table gave dollar medians for single departments before the
    # five-person rule was applied. Drop its dollar column, and any row that
    # describes fewer than five people.
    (re.compile(r"^\| CS department \| Teaching faculty \| Pay ratio \|.*\n(?:\|.*\n)+", re.M),
     lambda match: small_cells(match.group(0))),
    # What another project's session reported about the author's other essays.
    (re.compile(r"^- \*\*(?:Pitching precedent|How you draft):\*\*[^\n]*\n", re.M), ""),
    (re.compile(r"^## One Thing to Decide First\n\n[^\n]*\n", re.M), OMITTED + "\n"),
    (re.compile(r", following the `[\w.-]+` pattern the website session described,"), ""),
    # Where the write-up might be submitted, which has nothing to do with the analysis.
    (re.compile(r"^(Can you discuss with the agent in [^\n?]*\?)[^\n]*$", re.M), r"\1 […]"),
    (re.compile(r"^- Searched the web: [^\n]*(?:Atlantic|New York Times)[^\n]*\n", re.M), ""),
    (re.compile(r"^- \*\*The Atlantic and the NYT:\*\*[^\n]*\n", re.M), ""),
    (re.compile(r"^\d\. How you prefer to pitch[^\n]*\n", re.M), ""),
    (re.compile(r" The main point from its reply:[^\n]*"), ""),
    (re.compile(r"^## Questions Editors Will Ask$", re.M), "## Questions Readers Will Ask"),
    (re.compile(r"^## For the Pitch$", re.M), "## Headline Numbers"),
    (re.compile(r"Both the outlet pitch and the site's data-essay template need one"),
     "The site's data-essay template needs one"),
    (re.compile(r"the outlet version"), "the write-up"),
    (re.compile(r" for the pitch(?: for you to dictate against)?"), ""),
    (re.compile(r" to draft from your voice note"), ""),
    (re.compile(r" for an op-ed"), ""),
    # Links carrying keys, or naming a private person in their address.
    (re.compile(r"(https://app\.powerbi\.com/view)\?r=\S+"), r"\1 (report key omitted)"),
    (re.compile(r"(https?://\S*opinion-letter-to-)[^\s/)]*"), r"\1…"),
]
REVIEW_START = re.compile(r"^Everything is prepared locally", re.M)
PREFACE = (
    "> This is a rendering of a working conversation, not a statement of results. "
    "Figures quoted along the way were often revised later, sometimes because a title "
    "mapping turned out to be wrong. The figures in `data/export/` and the account in "
    "`data/export/sources-and-methods.md` are the ones to rely on."
)
REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>\s*", re.S)
TEAMMATE = re.compile(r'<teammate-message teammate_id="([^"]+)"[^>]*>\n?(.*?)\n?</teammate-message>', re.S)
COMMAND = re.compile(r"<command-name>(/[\w:-]+)</command-name>")

TITLES = {
    "inv-pacific": "Source Inventory: Pacific",
    "inv-mountain": "Source Inventory: Mountain West",
    "inv-southcentral": "Source Inventory: South Central",
    "inv-southeast": "Source Inventory: Southeast",
    "inv-greatlakes": "Source Inventory: Great Lakes",
    "inv-northeast": "Source Inventory: Northeast",
}


def scrub(text: str) -> str:
    for pattern, replacement in SCRUB:
        text = pattern.sub(replacement, text)
    return text


def one_line(text: str, limit: int = 160) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def tool_line(name: str, args: dict) -> str | None:
    """One line saying what a tool call was for. None hides the call."""
    if name == "Bash":
        described = args.get("description")
        return f"Ran: {one_line(described)}" if described else "Ran a shell command"
    if name == "WebFetch":
        return f"Fetched {args.get('url', '')}"
    if name == "WebSearch":
        return f"Searched the web: {one_line(args.get('query', ''))}"
    if name in ("Read", "Write", "Edit"):
        verb = {"Read": "Read", "Write": "Wrote", "Edit": "Edited"}[name]
        return f"{verb} `{args.get('file_path', '')}`"
    if name == "Agent":
        return f"Started an agent: {one_line(args.get('description', ''))}"
    if name == "SendMessage":
        return f"Sent a message to `{args.get('to', '')}`"
    if name == "Skill":
        return f"Loaded the `{args.get('skill', '')}` skill"
    if name == "AskUserQuestion":
        asked = "; ".join(q.get("question", "") for q in args.get("questions", []))
        return f"Asked the user: {one_line(asked, 300)}"
    if name == "mcp__claude-in-chrome__navigate":
        return f"Browser: opened {args.get('url', '')}"
    if name.startswith("mcp__claude-in-chrome__"):
        return "Browser: " + name.rsplit("__", 1)[1].replace("_mcp", "").replace("_", " ")
    if name in ("ToolSearch", "ListAgents"):
        return None
    return name


def user_text(record: dict) -> list[tuple[str, str]]:
    """Blocks a user record contributes, as (kind, text)."""
    if record.get("isMeta"):
        return []
    content = record["message"]["content"]
    if isinstance(content, list):
        content = "\n\n".join(b["text"] for b in content
                              if isinstance(b, dict) and b.get("type") == "text")
    content = REMINDER.sub("", content).strip()
    if not content:
        return []
    if content.startswith("This session is being continued from a previous conversation"):
        return [("note", "The session ran out of context here and continued from an "
                         "automatic summary, which is not reproduced.")]
    if content.startswith(("<task-notification>", "<local-command", "[Cross-session")):
        return []
    command = COMMAND.search(content)
    if command:
        return [] if command.group(1) == "/clear" else [("user", f"`{command.group(1)}`")]
    messages = TEAMMATE.findall(content)
    if messages:
        blocks = []
        for sender, body in messages:
            if body.lstrip().startswith("{"):  # idle and shutdown notices
                continue
            sender = "the main session" if sender == "team-lead" else f"agent `{sender}`"
            blocks.append(("message", f"**Message from {sender}:**\n\n{body.strip()}"))
        return blocks
    if content.startswith("Another Claude session sent a message"):
        return []
    return [("user", content)]


def render(path: Path, title: str) -> str:
    out = [f"# {title}", "", PREFACE, ""]
    day = None
    pending: list[str] = []

    def flush() -> None:
        if pending:
            out.extend(f"- {line}" for line in pending)
            out.append("")
            pending.clear()

    for raw in path.open(errors="replace"):
        try:
            record = json.loads(raw)
        except json.JSONDecodeError:
            continue
        kind = record.get("type")
        if kind not in ("user", "assistant") or "message" not in record:
            continue
        blocks: list[tuple[str, str]] = []
        if kind == "user":
            blocks = user_text(record)
        else:
            for block in record["message"].get("content") or []:
                if block.get("type") == "text" and block["text"].strip():
                    blocks.append(("claude", block["text"].strip()))
                elif block.get("type") == "tool_use":
                    line = tool_line(block["name"], block.get("input") or {})
                    if line:
                        blocks.append(("tool", line))
        for what, text in blocks:
            stamp = (record.get("timestamp") or "")[:10]
            if stamp and stamp != day and what != "tool":
                flush()
                day = stamp
                out += [f"## {day}", ""]
            text = scrub(text)
            if what == "tool":
                pending.append(text)
                continue
            flush()
            if what == "user":
                out += ["### User", "", text, ""]
            elif what == "claude":
                out += ["### Claude", "", text, ""]
            elif what == "note":
                out += [f"*{text}*", ""]
            else:
                out += [text, ""]
    flush()
    # Merge consecutive speaker headings so one reply reads as one block.
    merged, last = [], None
    for line in out:
        if line in ("### User", "### Claude"):
            if line == last:
                if merged and merged[-1] == "":
                    continue
                continue
            last = line
        elif line.startswith(("## ", "**Message from", "*The session")):
            last = None
        merged.append(line)
    text = "\n".join(merged).rstrip() + "\n"
    for pattern, replacement in REDACT:
        text = pattern.sub(replacement, text)
    # The publication session ends by quoting the passages that were then removed.
    cut = REVIEW_START.search(text)
    if cut:
        text = text[: cut.start()] + (
            "*The rest of this session reviewed these transcripts before publication. It is "
            "omitted because it quotes the passages that were removed; the rules that "
            "removed them are in `scripts/render_conversation.py`.*\n")
    return text


def main() -> None:
    logs = Path(sys.argv[1])
    dest = Path(sys.argv[2] if len(sys.argv) > 2 else "conversation")
    dest.mkdir(parents=True, exist_ok=True)
    sessions = sorted(logs.glob("*.jsonl"), key=lambda p: p.open().readline())

    def started(path: Path) -> str:
        for raw in path.open(errors="replace"):
            stamp = json.loads(raw).get("timestamp")
            if stamp:
                return stamp
        return ""

    written = []
    for number, path in enumerate(sorted(sessions, key=started), start=1):
        name = f"{number:02d}-session.md"
        (dest / name).write_text(render(path, f"Session {number}"))
        written.append(name)
        for sub in sorted((logs / path.stem / "subagents").glob("*.jsonl"), key=started):
            meta = json.loads(sub.with_suffix(".meta.json").read_text())
            agent = meta.get("name")
            if agent not in TITLES:  # one-off page fetches; their findings are in the session
                continue
            name = f"{number:02d}-{agent}.md"
            (dest / name).write_text(render(sub, TITLES[agent]))
            written.append(name)
    for name in written:
        print(name, (dest / name).stat().st_size)


if __name__ == "__main__":
    main()

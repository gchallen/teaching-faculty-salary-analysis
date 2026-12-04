"""Draw the charts for the published piece as static SVG.

Usage: .venv/bin/python -I scripts/charts.py
Input:  data/export/teaching-pay.json (from export.py)
Output: data/export/charts/*.svg and data/export/charts/preview.html

Three figures, each carrying one finding: where teaching faculty sit among their
same-rank department colleagues on each campus, how the level and the spread of pay
change with rank on each track, and the gap by field. One accent color
marks the teaching track everywhere; a second marks Toronto, the comparison outside
the United States. Colors switch with the reader's light or dark setting.
"""

import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPORT = ROOT / "data" / "export"
CHARTS = EXPORT / "charts"
RANKS = ("assistant", "associate", "full")
OUTSIDE_US = "University of Toronto"
POOLED = "US campuses with teaching professor titles"
SHORT = {
    "University of Texas at Austin": "UT Austin", "University of Texas at Dallas": "UT Dallas",
    "University of Oregon": "Oregon", "University of Michigan": "Michigan",
    "University of North Carolina at Chapel Hill": "UNC-Chapel Hill",
    "University of Wisconsin-Madison": "Wisconsin", "Texas A&M University": "Texas A&M",
    "University of Missouri-Kansas City": "Missouri-Kansas City",
    "University of Michigan-Dearborn": "Michigan-Dearborn", "Texas Tech University": "Texas Tech",
    "University of Michigan-Flint": "Michigan-Flint", "Clemson University": "Clemson",
    "Arizona State University": "Arizona State", "Colorado State University": "Colorado State",
    "Missouri University of Science and Technology": "Missouri S&T",
    "University of Houston": "Houston", "North Carolina State University": "NC State",
    "Ohio State University": "Ohio State", "University of Missouri": "Missouri",
    "University of New Mexico": "New Mexico",
    "University of Illinois Urbana-Champaign": "Illinois Urbana-Champaign",
    "University of Missouri-St. Louis": "Missouri-St. Louis",
    "University of Toronto": "Toronto (Canada)",
    "University of Connecticut": "Connecticut", "University of Maine": "Maine",
}
STYLE = """
text { font-family: system-ui, -apple-system, "Segoe UI", sans-serif; font-size: 12px; fill: #191919; }
.surface { fill: #ffffff; } .ring { stroke: #ffffff; stroke-width: 2; }
.title { font-size: 16px; font-weight: 600; } .sub { font-size: 12.5px; fill: #666666; }
.quiet { fill: #666666; } .num { font-variant-numeric: tabular-nums; } .strong { font-weight: 600; }
.rule { stroke: #c2c2c2; stroke-width: 1; } .faint { stroke: #e7e7e7; stroke-width: 1; }
.teach { stroke: #257de0; fill: #257de0; } .other { stroke: #f47230; fill: #f47230; }
.tenure { stroke: #666666; fill: #666666; } .context { stroke: #c2c2c2; fill: none; }
.line { fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.line.thin { stroke-width: 1; }
@media (prefers-color-scheme: dark) {
  text { fill: #efefef; } .surface { fill: #191919; } .ring { stroke: #191919; }
  .sub, .quiet { fill: #9c9c9c; } .rule { stroke: #474747; } .faint { stroke: #303030; }
  .teach { stroke: #338ced; fill: #338ced; } .other { stroke: #e76624; fill: #e76624; }
  .tenure { stroke: #9c9c9c; fill: #9c9c9c; } .context { stroke: #474747; }
}
"""


def pct(value, digits=0):
    return f"{value * 100:.{digits}f}%"


def text(x, y, content, cls="", anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{escape(content)}</text>'


def svg(width, height, title, subtitle, body):
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="{escape(title)}">',
            f"<style>{STYLE}</style>", f'<rect class="surface" width="{width}" height="{height}"/>',
            text(0, 18, title, "title")]
    head += [text(0, 38 + 17 * i, line, "sub") for i, line in enumerate(subtitle)]
    return "\n".join(head + body + ["</svg>"])


def campus_ranges(data):
    """One row per campus: the middle 80%, the middle half and the median."""
    rows = sorted(data["within_department_summary"], key=lambda r: r["ratio_within_dept"])
    width, left, right, top, step = 720, 170, 560, 100, 22
    low, high = 0.4, 1.25
    x = lambda v: left + (v - low) / (high - low) * (right - left)
    bottom = top + step * len(rows)
    body = [f'<line class="rule" x1="{x(1):.1f}" x2="{x(1):.1f}" y1="{top - 14}" y2="{bottom}"/>',
            text(x(1), top - 20, "Equal pay", "quiet", "middle")]
    for tick in (0.5, 0.75):
        body.append(f'<line class="faint" x1="{x(tick):.1f}" x2="{x(tick):.1f}" y1="{top - 14}" y2="{bottom}"/>')
        body.append(text(x(tick), top - 20, pct(tick), "quiet num", "middle"))
    body += [text(width, top - 34, "Paid less than", "quiet", "end"),
             text(width, top - 20, "every colleague", "quiet", "end")]
    # key, drawn with the real marks
    ky = bottom + 24
    body += [f'<line class="teach" stroke-width="1.5" x1="0" x2="62" y1="{ky}" y2="{ky}"/>',
             f'<line class="teach" stroke-width="6" x1="16" x2="46" y1="{ky}" y2="{ky}"/>',
             f'<circle class="teach ring" cx="30" cy="{ky}" r="5"/>',
             text(70, ky + 4, "median, middle half, middle 80%", "quiet")]
    for i, row in enumerate(rows):
        y = top + step * i + step / 2
        cls = "other" if row["campus"] == OUTSIDE_US else "teach"
        tip = (f'{row["campus"]}: median {pct(row["ratio_within_dept"])}; middle half '
               f'{pct(row["ratio_p25"])} to {pct(row["ratio_p75"])}; middle 80% {pct(row["ratio_p10"])} '
               f'to {pct(row["ratio_p90"])}; {row["n_matched"]:,} teaching-track faculty')
        body += [f"<g><title>{escape(tip)}</title>",
                 f'<rect x="0" y="{y - step / 2}" width="{width}" height="{step}" fill="none" pointer-events="all"/>',
                 text(left - 14, y + 4, SHORT[row["campus"]], "", "end"),
                 f'<line class="{cls}" stroke-width="1.5" x1="{x(row["ratio_p10"]):.1f}" '
                 f'x2="{x(row["ratio_p90"]):.1f}" y1="{y}" y2="{y}"/>',
                 f'<line class="{cls}" stroke-width="6" x1="{x(row["ratio_p25"]):.1f}" '
                 f'x2="{x(row["ratio_p75"]):.1f}" y1="{y}" y2="{y}"/>',
                 f'<circle class="{cls} ring" cx="{x(row["ratio_within_dept"]):.1f}" cy="{y}" r="5"/>',
                 text(width, y + 4, pct(row["share_below_every_colleague"]), "num", "end"), "</g>"]
    return svg(width, bottom + 40, "Where Teaching Faculty Sit Among Their Colleagues",
               ["Pay of teaching-track faculty as a share of the typical tenure-line colleague",
                "at the same rank in the same department."], body)


def rank_ranges(data):
    """Range of pay at each rank, both tracks, left to right on one vertical scale."""
    width, left, top, bottom, low, high = 720, 60, 124, 450, 0.5, 2.25
    edge = 560
    y = lambda v: bottom - (v - low) / (high - low) * (bottom - top)
    rows = {(r["group"], r["track"], r["rank"]): r for r in data["rank_ranges"]}
    tracks = (("teach", "US teaching track", (POOLED, "teaching")),
              ("other", "Toronto teaching stream", (OUTSIDE_US, "teaching")),
              ("tenure", "US tenure-line", (POOLED, "tenure")))
    body = []
    for i, (cls, label, _) in enumerate(tracks):  # legend
        body += [f'<circle class="{cls}" cx="{6 + (0, 140, 330)[i]}" cy="90" r="5" style="stroke:none"/>',
                 text(18 + (0, 140, 330)[i], 94.5, label, "quiet")]
    body += [f'<line class="rule" x1="{left}" x2="{edge}" y1="{y(1):.1f}" y2="{y(1):.1f}"/>',
             text(edge + 8, y(1) + 4, "Median assistant professor", "quiet")]
    for tick in (0.5, 1.0, 1.5, 2.0):
        body.append(text(left - 12, y(tick) + 4, f"{tick:.1f}x", "quiet num", "end"))
        if tick != 1.0:
            body.append(f'<line class="faint" x1="{left}" x2="{edge}" y1="{y(tick):.1f}" y2="{y(tick):.1f}"/>')
    for i, rank in enumerate(RANKS):
        center = left + 90 + i * 160
        for j, (cls, label, key) in enumerate(tracks):
            row, px = rows[(*key, rank)], center - 44 + j * 44
            tip = (f'{rank.capitalize()}, {label}: median {row["p50"]:.2f}; middle half {row["p25"]:.2f} to '
                   f'{row["p75"]:.2f}; middle 80% {row["p10"]:.2f} to {row["p90"]:.2f}; {row["n"]:,} people')
            body += [f"<g><title>{escape(tip)}</title>",
                     f'<rect x="{px - 22}" y="{top}" width="44" height="{bottom - top}" fill="none" pointer-events="all"/>',
                     f'<line class="{cls}" stroke-width="1.5" x1="{px}" x2="{px}" y1="{y(row["p10"]):.1f}" y2="{y(row["p90"]):.1f}"/>',
                     f'<line class="{cls}" stroke-width="6" x1="{px}" x2="{px}" y1="{y(row["p25"]):.1f}" y2="{y(row["p75"]):.1f}"/>',
                     f'<circle class="{cls} ring" cx="{px}" cy="{y(row["p50"]):.1f}" r="5"/>',
                     text(px, y(row["p90"]) - 8, f'{row["p50"]:.2f}', "num", "middle"),
                     "</g>"]
        body.append(text(center, bottom + 22, rank.capitalize(), "quiet", "middle"))
    return svg(width, bottom + 34, "Promotion Opens One Range and Not the Other",
               ["Pay as a multiple of the median tenure-line assistant professor in the same department.",
                "Dot and number: median. Thick bar: middle half. Thin line: middle 80%."], body)


def fields(data):
    """Field table with an inline mark: pooled ratio and the range of campus medians."""
    rows = [r for r in data["fields"] if r["field"] != "other"]
    width, left, right, top, step = 720, 190, 470, 100, 24
    low, high = 0.35, 1.05
    x = lambda v: left + (v - low) / (high - low) * (right - left)
    bottom = top + step * len(rows)
    body = [f'<line class="rule" x1="{x(1):.1f}" x2="{x(1):.1f}" y1="{top - 14}" y2="{bottom}"/>',
            text(x(1), top - 20, "Equal pay", "quiet", "middle"),
            f'<line class="faint" x1="{x(0.5):.1f}" x2="{x(0.5):.1f}" y1="{top - 14}" y2="{bottom}"/>',
            text(x(0.5), top - 20, "50%", "quiet num", "middle"),
            text(610, top - 34, "Teaching pay,", "quiet", "end"), text(610, top - 20, "share of colleagues", "quiet", "end"),
            text(width, top - 34, "Research hour,", "quiet", "end"), text(width, top - 20, "in teaching hours", "quiet", "end")]
    for i, row in enumerate(rows):
        y = top + step * i + step / 2
        low_c, high_c = row["ratio_lowest_campus"], min(row["ratio_highest_campus"], high)
        tip = (f'{row["field"]}: {pct(row["ratio_pooled"])} pooled over {row["n_teaching"]:,} teaching-track '
               f'faculty; campus medians from {pct(row["ratio_lowest_campus"])} to {pct(row["ratio_highest_campus"])}')
        body += [f"<g><title>{escape(tip)}</title>",
                 f'<rect x="0" y="{y - step / 2}" width="{width}" height="{step}" fill="none" pointer-events="all"/>',
                 text(left - 14, y + 4, row["field"].capitalize(), "", "end"),
                 f'<line class="teach" stroke-width="1.5" x1="{x(low_c):.1f}" x2="{x(high_c):.1f}" y1="{y}" y2="{y}"/>',
                 f'<circle class="teach ring" cx="{x(row["ratio_pooled"]):.1f}" cy="{y}" r="5"/>',
                 text(610, y + 4, pct(row["ratio_pooled"]), "num", "end"),
                 text(width, y + 4, f'{row["research_multiplier"]:.1f}', "num", "end"), "</g>"]
    return svg(width, bottom + 8, "Business and Mathematics Pay Teaching Least",
               ["Teaching-track pay as a share of same-rank department colleagues, by field.",
                "Dot: all US campuses pooled. Line: lowest to highest campus."], body)


PREVIEW = """<!doctype html><meta charset="utf-8"><title>Teaching Pay Charts</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>body {{ font-family: system-ui, sans-serif; max-width: 760px; margin: 2rem auto; padding: 0 16px;
background: #fff; color: #191919; }} figure {{ margin: 0 0 3rem; }} img {{ max-width: 100%; height: auto; }}
.pair {{ display: flex; flex-wrap: wrap; gap: 24px; }}
@media (prefers-color-scheme: dark) {{ body {{ background: #191919; color: #efefef; }} }}</style>
<figure>{campus}</figure><figure>{ranks}</figure>
<figure>{fields}</figure>"""


def main():
    data = json.loads((EXPORT / "teaching-pay.json").read_text())
    CHARTS.mkdir(parents=True, exist_ok=True)
    drawn = {"campus": campus_ranges(data), "ranks": rank_ranges(data), "fields": fields(data)}
    names = {"campus": "campus-ranges", "ranks": "rank-ranges", "fields": "fields"}
    for key, content in drawn.items():
        (CHARTS / f"{names[key]}.svg").write_text(content + "\n")
    (CHARTS / "preview.html").write_text(PREVIEW.format(**drawn))
    print(f"{len(drawn)} charts")


if __name__ == "__main__":
    main()

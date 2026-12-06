#!/usr/bin/env python3
"""Regenerate the root README.md index from problems.yaml."""
import os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NONSOLVED = ("STILL OPEN", "OPEN", "PARTIALLY SOLVED", "UNCLEAR")


def esc(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def main():
    data = yaml.safe_load(open(os.path.join(ROOT, "problems.yaml"))) or {}
    probs = data.get("problems", [])
    areas = data.get("area_order") or sorted({p["area"] for p in probs})
    lines = [
        "# Open problems from Fedor Nazarov's papers",
        "",
        "Private collection of open problems, questions and conjectures stated in Fedor Nazarov's papers",
        "(and problems attributed to him in later papers), with a literature check of their status as of",
        "December 2026 and the progress made in the NAZAROV72 project. Built from `problems.yaml` by",
        "`scripts/build.sh`; each problem has a PDF with the verbatim statement, a precise restatement,",
        "previous results and our progress.",
        "",
        "Supporting files: [CATALOG.md](CATALOG.md) (paper-by-paper catalogue), [OPEN_STATUS.md](OPEN_STATUS.md)",
        "(openness checks), [PROGRESS.md](PROGRESS.md) (log), [REPORT.md](REPORT.md) (final report), `targets/` (attack notes and audits).",
        "",
        "Progress labels: **verified** (passed hostile audit and blind reconstruction), **claimed, audit pending**,",
        "**conditional on X**, **gap found**, **No progress yet.**",
        "",
    ]
    nonsolved = [p for p in probs if p.get("literature_status") in NONSOLVED]
    solved = [p for p in probs if p.get("literature_status") == "SOLVED"]
    lines.append(f"## Open, partially solved and unclear problems ({len(nonsolved)})")
    lines.append("")
    for area in areas:
        group = [p for p in nonsolved if p["area"] == area]
        if not group:
            continue
        lines += [f"### {area}", "",
                  "| ID | Problem | Source (year) | Literature status | Our progress | PDF |",
                  "|---|---|---|---|---|---|"]
        for p in sorted(group, key=lambda q: q["id"]):
            d = f"problems/{p['id']}-{p['slug']}"
            pdf = f"[PDF]({d}/problem.pdf)" if os.path.exists(os.path.join(ROOT, d, "problem.pdf")) else "(pending)"
            lines.append(f"| {p['id']} | {esc(p['title'])} | {esc(p['source_short'])} ({p['year']}) | "
                         f"{esc(p['literature_status'])} | {esc(p.get('our_status', 'No progress yet.'))} | {pdf} |")
        lines.append("")
    lines += [f"## Solved problems ({len(solved)})", "",
              "Problems stated in Nazarov's papers that have since been solved (no PDF; see OPEN_STATUS.md).", "",
              "| ID | Problem | Source (year) | Solution |", "|---|---|---|---|"]
    for p in sorted(solved, key=lambda q: q["id"]):
        lines.append(f"| {p['id']} | {esc(p['title'])} | {esc(p['source_short'])} ({p['year']}) | {esc(p.get('solution_citation'))} |")
    lines.append("")
    open(os.path.join(ROOT, "README.md"), "w").write("\n".join(lines))


if __name__ == "__main__":
    main()

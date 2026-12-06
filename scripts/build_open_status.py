#!/usr/bin/env python3
"""Compile OPEN_STATUS.md from catalog/openness/*.md (blocks headed '### <id>: <title>' with a '- Status:' line)."""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["STILL OPEN", "PARTIALLY SOLVED", "UNCLEAR", "SOLVED"]


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "catalog", "openness", "*.md")))
    entries = []
    for f in files:
        text = open(f).read()
        for block in re.split(r"(?m)^(?=### )", text):
            m = re.match(r"### (\S+?):?\s+(.*)", block)
            if not m:
                continue
            st = re.search(r"(?m)^- Status:\s*\**\s*([A-Z ]+[A-Z])", block)
            status = st.group(1).strip() if st else "UNCLEAR"
            for o in ORDER:
                if status.startswith(o):
                    status = o
            entries.append((m.group(1), m.group(2).strip(), status, block.strip(), os.path.basename(f)))
    counts = {o: sum(1 for e in entries if e[2] == o) for o in ORDER}
    lines = [
        "# OPEN_STATUS — openness verification of every catalogued problem",
        "",
        "Each candidate from [CATALOG.md](CATALOG.md) was checked against the later literature (citing works via OpenAlex,",
        "OpenAlex full-text search, arXiv search, web search, MathOverflow, surveys) up to December 2026. Verdicts:",
        "SOLVED (with citation), PARTIALLY SOLVED (what remains), STILL OPEN (searches done + most recent confirmation), UNCLEAR.",
        "Compiled by `scripts/build_open_status.py` from `catalog/openness/*.md`.",
        "",
        "Counts: " + ", ".join(f"{o}: {counts[o]}" for o in ORDER) + f" (total {len(entries)}).",
        "",
        "## Summary",
        "",
        "| Problem | Short title | Status |",
        "|---|---|---|",
    ]
    for o in ORDER:
        for e in sorted((e for e in entries if e[2] == o), key=lambda e: e[0]):
            lines.append(f"| {e[0]} | {e[1].replace('|', '/')} | {o} |")
    lines += ["", "## Details", ""]
    for e in sorted(entries, key=lambda e: e[0]):
        lines.append(e[3].replace("### ", "### ", 1))
        lines.append("")
    open(os.path.join(ROOT, "OPEN_STATUS.md"), "w").write("\n".join(lines) + "\n")
    print(counts, len(entries))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Compile OPEN_STATUS.md from catalog/openness/*.md (blocks headed '### <id>: <title>' with a '- Status:' line).

The literature verdicts come only from catalog/openness/*.md. The "Our progress" column and lines are taken from problems.yaml
(fields progress/result, matched through catalog_ids); they record our verified attacks, not the literature.
"""
import glob, os, re

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["STILL OPEN", "PARTIALLY SOLVED", "UNCLEAR", "SOLVED"]
CID = re.compile(r"\b(?:P\d{3}-Q\d+|W\d{3}-Q\d+|ATT-[A-Za-z0-9-]*[A-Za-z0-9])")


def our_progress():
    data = yaml.safe_load(open(os.path.join(ROOT, "problems.yaml")))
    probs = data["problems"] if isinstance(data, dict) and "problems" in data else data
    by_cid = {}
    for p in probs:
        if p.get("progress") not in ("partial", "full"):
            continue
        label = "partial" if p["progress"] == "partial" else ("answered (disproved)" if p.get("result") == "disproved" else "answered")
        d = f"problems/{p['id']}-{p['slug']}"
        rec = (p["id"], label, d if os.path.isdir(os.path.join(ROOT, d)) else None, p.get("target"))
        for cid in p.get("catalog_ids") or []:
            by_cid.setdefault(cid, []).append(rec)
    return by_cid


def main():
    by_cid = our_progress()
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
            heading = block.splitlines()[0]
            ours, seen = [], set()
            for cid in CID.findall(heading):
                for rec in by_cid.get(cid, []):
                    if rec[0] not in seen:
                        seen.add(rec[0])
                        ours.append(rec)
            entries.append((m.group(1), m.group(2).strip(), status, block.strip(), os.path.basename(f), ours))
    counts = {o: sum(1 for e in entries if e[2] == o) for o in ORDER}
    n_ours = sum(1 for e in entries if e[5])
    lines = [
        "# OPEN_STATUS — openness verification of every catalogued problem",
        "",
        "Each candidate from [CATALOG.md](CATALOG.md) was checked against the later literature (citing works via OpenAlex,",
        "OpenAlex full-text search, arXiv search, web search, MathOverflow, surveys) up to December 2026. Verdicts:",
        "SOLVED (with citation), PARTIALLY SOLVED (what remains), STILL OPEN (searches done + most recent confirmation), UNCLEAR.",
        "Compiled by `scripts/build_open_status.py` from `catalog/openness/*.md`.",
        "",
        "All searches, audits and readings of this project were made by automated readers (Grok Bot using Grok Build), not by human referees.",
        "",
        "Counts: " + ", ".join(f"{o}: {counts[o]}" for o in ORDER) + f" (total {len(entries)}).",
        "",
        "The column \"Our progress\" is not a literature verdict: it lists our verified attacks (hostile audit and blind reconstruction,",
        f"recorded in `targets/<slug>/AUDIT.md`), taken from `problems.yaml`; {n_ours} catalogued problems have one. Details are in the problem sheets.",
        "",
        "Some blocks name records in `targets/` and `paper/` that are not on this branch yet; they are in",
        "[pull request #3](https://github.com/paatai/nazarov-problems/pull/3).",
        "",
        "## Summary",
        "",
        "| Problem | Short title | Status | Our progress |",
        "|---|---|---|---|",
    ]
    for o in ORDER:
        for e in sorted((e for e in entries if e[2] == o), key=lambda e: e[0]):
            ours = "; ".join(f"{r[0]}: {r[1]}" for r in e[5]) or "—"
            lines.append(f"| {e[0]} | {e[1].replace('|', '/')} | {o} | {ours} |")
    lines += ["", "## Details", ""]
    for e in sorted(entries, key=lambda e: e[0]):
        lines.append(e[3].replace("### ", "### ", 1))
        for r in e[5]:
            where = [f"[sheet]({r[2]}/problem.pdf)"] if r[2] else []
            if r[3]:
                where.append(f"`targets/{r[3]}/AUDIT.md`")
            lines.append(f"- Our progress (verified, from `problems.yaml`): {r[0]} — {r[1]}" + (f"; see {', '.join(where)}." if where else "."))
        lines.append("")
    open(os.path.join(ROOT, "OPEN_STATUS.md"), "w").write("\n".join(lines) + "\n")
    print(counts, len(entries))


if __name__ == "__main__":
    main()

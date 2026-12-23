#!/usr/bin/env python3
"""Compile CATALOG.md from data/master_list.json, catalog/papers/<Pid>.md and catalog/attributed/*.md."""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def short_authors(auth):
    out = []
    for a in auth:
        out.append(a.split(",")[0].strip() if "," in a else a.split()[-1])
    return ", ".join(out)


def main():
    items = json.load(open(os.path.join(ROOT, "data", "master_list.json")))
    rows, bodies, total = [], [], 0
    for it in items:
        f = os.path.join(ROOT, "catalog", "papers", it["id"] + ".md")
        if os.path.exists(f):
            body = open(f).read().strip()
            qs = re.findall(r"^###\s+(%s-Q\d+)" % it["id"], body, flags=re.M)
            n = len(qs)
            total += n
            m = re.search(r"Text used:\s*(.*)", body)
            used = m.group(1).strip() if m else ""
            status = "NOT ACCESSED" if "NOT ACCESSED" in used.upper() else "catalogued"
            bodies.append(body.replace("\n# ", "\n## ").replace("# " + it["id"], "## " + it["id"], 1)
                          .replace("\n## Open problems", "\n#### Open problems").replace("\n## Soft remarks", "\n#### Soft remarks")
                          .replace("\n## Problems solved", "\n#### Problems solved").replace("\n## Hints", "\n#### Hints")
                          .replace("\n### " + it["id"], "\n##### " + it["id"]))
        else:
            n, status = "", "pending"
        link = f"arXiv:{it['arxiv']}" if it.get("arxiv") else (f"doi:{it['doi']}" if it.get("doi") else "")
        rows.append(f"| {it['id']} | {it['year']} | {short_authors(it['authors'])} | {it['title'].replace('|', '/')} | {link} | {status} | {n} |")
    known = {it["id"] for it in items}
    extra = sorted(f for f in glob.glob(os.path.join(ROOT, "catalog", "papers", "*.md"))
                   if os.path.basename(f)[:-3] not in known)
    extra_bodies = []
    for f in extra:
        body = open(f).read().strip()
        total += len(re.findall(r"^###\s+\S+-Q\d+", body, flags=re.M))
        extra_bodies.append(body.replace("\n## ", "\n#### ").replace("# ", "## ", 1).replace("\n### ", "\n##### "))
    att = sorted(glob.glob(os.path.join(ROOT, "catalog", "attributed", "*.md")))
    lines = [
        "# CATALOG — open problems stated in Fedor Nazarov's papers",
        "",
        "Every explicitly stated open problem, question or conjecture found in Nazarov's papers, quoted verbatim with its location,",
        "followed by problems attributed to Nazarov in later papers. Compiled by `scripts/build_catalog.py` from `catalog/papers/*.md`",
        "and `catalog/attributed/*.md`. Paper list: `data/master_list.json` (zbMATH author `nazarov.fedor-l`, arXiv, OpenAlex,",
        "archived MSU publication page). Problem IDs are `<paper id>-Q<k>`; openness verdicts are in [OPEN_STATUS.md](OPEN_STATUS.md).",
        "",
        "The assessments and notes under each problem were mostly written when it was catalogued (December 2026) and are in general not "
        "updated when a problem is solved; for the current status see [README.md](README.md) and [OPEN_STATUS.md](OPEN_STATUS.md).",
        "",
        "All assessments, checks and readings of this project were made by automated readers (Grok Bot using Grok Build), not by human referees.",
        "",
        f"Papers listed: {len(items)}. Papers catalogued: {sum(1 for r in rows if '| catalogued |' in r or 'NOT ACCESSED' in r)}. "
        f"Problems extracted from papers: {total}. Attributed-problem files: {len(att)}.",
        "",
        "## Paper index",
        "",
        "| ID | Year | Authors | Title | Link | Status | #Problems |",
        "|---|---|---|---|---|---|---|",
        *rows,
        "",
        "## Papers and their problems",
        "",
    ]
    lines += [b + "\n" for b in bodies]
    if extra_bodies:
        lines += ["## Nazarov's own problem lists (non-paper sources)", ""]
        lines += [b + "\n" for b in extra_bodies]
    lines += ["## Problems attributed to Nazarov in later papers", ""]
    idx = os.path.join(ROOT, "catalog", "ATTRIBUTED_INDEX.md")
    if os.path.exists(idx):
        lines.append(open(idx).read().replace("\n# ", "\n### ").lstrip("# ").strip())
        lines.append("")
    for f in att:
        lines.append(open(f).read().strip().replace("\n## ", "\n#### ").replace("# ", "### ", 1))
        lines.append("")
    open(os.path.join(ROOT, "CATALOG.md"), "w").write("\n".join(lines) + "\n")
    print("papers catalogued:", sum(1 for r in rows if "pending" not in r), "problems:", total, "attributed files:", len(att))


if __name__ == "__main__":
    main()

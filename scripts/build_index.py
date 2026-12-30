#!/usr/bin/env python3
"""Regenerate the root README.md index from problems.yaml.

Links: `solution_refs` (SOLVED entries) and `status_refs` (PARTIALLY SOLVED / UNCLEAR entries) are lists of
{label, url, locator?}; every url must have been checked to resolve to the right paper (DOI preferred, else arXiv).
Our own papers are linked automatically from `target` when `paper/<target>/main.pdf` exists.

Status disks (20x20 px, last column; in the results table next to the result word): yellow if the literature status is SOLVED; otherwise green or half red/half green only when
`our_status` starts with "verified" (passed hostile audit and blind reconstruction) and `progress` is `full` resp. `partial`;
red in every other case (no progress, `progress: none`, or claims still under audit).

The counts table near the top is computed from the same disk() classification: solved in the literature (yellow), solved in
this repo (green), partially solved in this repo (half), and open (red) split by literature status; the build stops if the
rows do not sum to the number of problems."""
from functools import lru_cache
import os
import re
import subprocess
import sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NONSOLVED = ("STILL OPEN", "OPEN", "PARTIALLY SOLVED", "UNCLEAR")
DISK_TEXT = {"solved": "solved by this project", "partial": "partial progress by this project", "open": "still open",
             "known": "already solved in the literature"}


# GitHub lets table cells compress images (max-width: 100%), so every disk column needs a header word wider than DISK_PX;
# otherwise disks would come out in different sizes.
DISK_PX = 20
STATUS_TH = "Status"

# GitHub scrolls a table sideways once the longest unbreakable strings of its columns add up to more than the README width
# (838 px), so tables keep few columns and long formula-like tokens get break points. GitHub strips <wbr>, so the break
# points are zero-width spaces (&#8203;). Link targets, tags, entities, math and code must stay intact.
WRAP_PROTECTED = re.compile(r"\]\((?:[^()\s]|\([^()\s]*\))*\)|</?[A-Za-z][^<>]*>|&#?\w+;|\$[^$]+\$|`[^`]*`|https?://\S+")
WRAP_AFTER = re.compile(r"(\)(?=[^\W\d_]|\()|/(?=\()|[,;=→≤≥≲≳×](?=[\w(√]|\\[A-Za-z])|\}(?=\(|\\[A-Za-z]))")


def disk_img(kind):
    return f'<img src="assets/status/{kind}.svg" width="{DISK_PX}" height="{DISK_PX}" alt="{kind}">'


def disk(p):
    if p.get("literature_status") == "SOLVED":
        return "known"
    verified = str(p.get("our_status", "")).startswith("verified")
    progress = p.get("progress")
    if verified and progress is None:
        print(f"WARNING: {p['id']} is verified but has no 'progress' (full/partial/none); shown as open", file=sys.stderr)
    if verified and progress == "full":
        return "solved"
    if verified and progress == "partial":
        return "partial"
    return "open"


def esc(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def github_math(cell):
    """GitHub rejects \\operatorname and applies markdown backslash escapes inside $...$ before rendering the math, so
    control symbols such as \\{ or \\, need a doubled backslash."""
    def fix(m):
        s = re.sub(r"\\operatorname\{([^{}]*)\}", r"\\mathop{\\mathrm{\1}}", m.group(0))
        return re.sub(r"\\([{},;:!])", r"\\\\\1", s)

    return re.sub(r"\$[^$]+\$", fix, cell)


def soft_wrap(cell, longest=20):
    def words(text):
        return re.sub(r"\S{%d,}" % (longest + 1), lambda m: WRAP_AFTER.sub(r"\1&#8203;", m.group(0)), text)

    out, pos = [], 0
    for m in WRAP_PROTECTED.finditer(cell):
        out += [words(cell[pos:m.start()]), m.group(0)]
        pos = m.end()
    return "".join(out) + words(cell[pos:])


def table_row(*cells):
    return "| " + " | ".join(soft_wrap(github_math(str(c))) for c in cells) + " |"


def link_label(s):
    return esc(s).replace("[", "\\[").replace("]", "\\]")


def link_ids(text):
    """Turn arXiv numbers and DOIs in plain text (locators) into links."""
    text = re.sub(r"arXiv:((?:\d{4}\.\d{4,5}|[a-z-]+/\d{7})(?:v\d+)?)", r"[arXiv:\1](https://arxiv.org/abs/\1)", text)
    return re.sub(r"(?<![\w/(\[])(10\.\d{4,9}/[^\s,;()\]]+)", r"[\1](https://doi.org/\1)", text)


def render_refs(refs):
    out = []
    for r in refs or []:
        if not r.get("url"):
            continue
        item = f"[{link_label(r['label'])}]({r['url']})"
        if r.get("locator"):
            item += f", {link_ids(esc(r['locator']))}"
        out.append(item)
    return "; ".join(out)


@lru_cache(maxsize=None)
def git_files(*args):
    """One git call for all papers: a separate call for every paper makes the build slow on a busy machine."""
    out = subprocess.run(["git", "-C", ROOT, *args, "-z", "--", "paper"], capture_output=True, text=True, check=True).stdout
    return frozenset(out.split("\0"))


def paper_source_for_pdf(target):
    """main.tex as of the commit that last changed the tracked main.pdf, so the README title matches the
    linked PDF even while a new (unaudited) version is being drafted in the working tree."""
    rel_pdf = os.path.join("paper", target, "main.pdf")
    rel_tex = os.path.join("paper", target, "main.tex")
    staged = rel_pdf in git_files("diff", "--cached", "--name-only")
    last = "" if staged else subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%H", "--", rel_pdf],
                                            capture_output=True, text=True).stdout.strip()
    if last:
        shown = subprocess.run(["git", "-C", ROOT, "show", f"{last}:{rel_tex}"], capture_output=True, text=True)
        if shown.returncode == 0:
            return shown.stdout
    try:
        return open(os.path.join(ROOT, rel_tex)).read()
    except OSError:
        return None


@lru_cache(maxsize=None)
def paper_title(target):
    src = paper_source_for_pdf(target)
    if src is None:
        return None
    m = re.search(r"\\title(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}", src, re.S)
    if not m:
        return None
    t = re.sub(r"\\\\|\\newline", " ", m.group(1))
    t = re.sub(r"\\frac\s*(\d)\s*(\d)", r"\1/\2", t)
    t = re.sub(r"\\bar\s*z", "z\u0304", t)
    for a, b in (("gamma", "γ"), ("ell", "ℓ"), ("infty", "∞"), ("alpha", "α"), ("lambda", "λ"), ("varphi", "φ"), ("varepsilon", "ε"),
                 ("times", " × "), ("le", " ≤ "), ("R", "ℝ"), ("pm", "±")):
        t = re.sub(r"\\" + a + r"(?![A-Za-z])", b, t)
    t = t.replace("\\H{o}", "ő").replace("\\ ", " ")
    t = re.sub(r"\^\{([^{}]*)\}", lambda k: "^" + k.group(1) if k.group(1).isalnum() or len(k.group(1)) == 1 else f"^({k.group(1)})", t).replace("$", "")
    t = re.sub(r"\\texorpdfstring\{[^{}]*\}\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\emph\{([^{}]*)\}|\\textit\{([^{}]*)\}", lambda k: k.group(1) or k.group(2), t)
    for acc, table in (('"', {"o": "ö", "a": "ä", "u": "ü", "O": "Ö", "A": "Ä", "U": "Ü"}),
                       ("'", {"e": "é", "a": "á", "o": "ó", "E": "É"}), ("`", {"e": "è", "a": "à"})):
        for ch, rep in table.items():
            t = t.replace("\\" + acc + "{" + ch + "}", rep).replace("\\" + acc + ch, rep)
    t = t.replace("~", " ").replace("--", "–")
    return " ".join(t.split())


def tracked(path):
    """A paper PDF is linked only once it is in the git index, so drafts never produce dead links."""
    return path in git_files("ls-files")


def paper_slugs(p):
    """Directories under paper/ for a problem: the optional `papers` (list) or `paper` field of problems.yaml, else its target."""
    slugs = p.get("papers") or [p.get("paper") or p.get("target")]
    return [s for s in slugs if s]


def paper_info_for(p, target):
    if not target or p.get("our_status", "").startswith("No progress"):
        return None
    pdf = os.path.join("paper", target, "main.pdf")
    if not os.path.exists(os.path.join(ROOT, pdf)) or not tracked(pdf):
        return None
    status_file = os.path.join(ROOT, "paper", target, "STATUS.md")
    final = os.path.exists(status_file) and "FINAL" in open(status_file).read()
    return paper_title(target) or "paper", pdf, final


def paper_infos(p):
    return [i for i in (paper_info_for(p, s) for s in paper_slugs(p)) if i]


def paper_info(p):
    return next(iter(paper_infos(p)), None)


def our_paper_link(p):
    out = ""
    for title, pdf, final in paper_infos(p):
        tag = "paper (final)" if final else "paper (in preparation)"
        out += f" — {tag}: [{link_label(title)}]({pdf})"
    return out


def counts_section(probs):
    """Exact counts by status, computed with disk(); the rows partition all problems."""
    by = {k: [p for p in probs if disk(p) == k] for k in ("known", "solved", "partial", "open")}
    red = {s: [p for p in by["open"] if p.get("literature_status") == s] for s in ("STILL OPEN", "PARTIALLY SOLVED", "UNCLEAR")}
    if sum(len(v) for v in red.values()) != len(by["open"]):
        raise SystemExit("counts table: some open problem has an unexpected literature status")
    n_solved = sum(p.get("result") == "solved" for p in by["solved"])
    n_disproved = sum(p.get("result") == "disproved" for p in by["solved"])
    pending = sorted(p["id"] for p in by["open"] if str(p.get("our_status", "")).startswith("claimed"))
    rows = [
        ("SOLVED IN THE LITERATURE", len(by["known"]), "known",
         "solved by others; citation, and a sheet (PDF) where our check needed one (section *Solved problems*)"),
        ("SOLVED IN THIS REPO", len(by["solved"]), "solved",
         f"answered by this project ({n_solved} solved, {n_disproved} disproved); verified: the hostile audit and the blind "
         "reconstruction both passed (where a part of a result has no blind reconstruction, the entry or the sheet says how it was checked)"),
        ("PARTIALLY SOLVED IN THIS REPO", len(by["partial"]), "partial",
         "verified partial result of this project (hostile audit and blind reconstruction both passed); a part of the problem, "
         "named on the sheet, is still open"),
        ("OPEN — literature status STILL OPEN", len(red["STILL OPEN"]), "open", "no verified result of this project"),
        ("OPEN — literature status PARTIALLY SOLVED", len(red["PARTIALLY SOLVED"]), "open",
         "partly answered by others; no verified result of this project"),
        ("OPEN — literature status UNCLEAR", len(red["UNCLEAR"]), "open", "no verified result of this project"),
    ]
    total = sum(r[1] for r in rows)
    if total != len(probs):
        raise SystemExit(f"counts table: rows sum to {total}, not {len(probs)}")
    out = [f"## Counts by status ({len(probs)} problems)", "",
           f"| Category | Problems | Definition | {STATUS_TH} |", "|---|--:|---|:-:|"]
    out += [table_row(name, n, text, disk_img(kind)) for name, n, kind, text in rows]
    out += [f"| **Total** | **{total}** | | |", "",
            f"The rows partition all {total} problems and match the disks: *Results of this project* lists the "
            f"{len(by['solved']) + len(by['partial'])} problems of the green and half rows, *Open, partially solved and unclear "
            f"problems* lists the {total - len(by['known'])} problems not solved in the literature, and *Solved problems* lists the "
            f"{len(by['known'])} problems solved in the literature."
            + (f" The OPEN rows include {len(pending)} problems with claims of this project still under audit "
               f"({', '.join(pending)}); they count as open until verified." if pending else ""), ""]
    return out


def results_section(probs):
    """Problems with a verified result of this project (green or half disk), newest first by `recorded`."""
    rows = [p for p in probs if disk(p) in ("solved", "partial")]
    for p in rows:
        missing = [k for k in ("short_title", "keywords", "result", "recorded") if not p.get(k)]
        if missing or len(p.get("keywords") or []) < 5:
            print(f"WARNING: results table entry {p['id']} lacks {missing or ['five keywords']}", file=sys.stderr)
    rows.sort(key=lambda q: q["id"])
    rows.sort(key=lambda q: str(q.get("recorded") or ""), reverse=True)
    out = [f"## Results of this project ({len(rows)})", "",
           "Problems on which this project recorded a verified argument (passed the hostile audit and the blind reconstruction): "
           "solved, disproved or partial. Newest first by the date found; *Found (verified)* is the time of the first commit that "
           "records the result as verified (git history of `problems.yaml` or of the target's `AUDIT.md`; filled by "
           "`scripts/record_dates.py`).", "",
           "| Found (verified) | ID | Problem | Keywords | Paper | Result |", "|---|---|---|---|---|---|"]
    for p in rows:
        infos = paper_infos(p)
        if infos:
            paper = "; ".join(f"[{link_label(title)}]({pdf}) ({'final' if final else 'in preparation'})" for title, pdf, final in infos)
        elif any(os.path.isdir(os.path.join(ROOT, "paper", s)) for s in paper_slugs(p)):
            paper = "in preparation"
        else:
            paper = "—"
        out.append(table_row(esc(p.get("recorded")), p["id"], esc(p.get("short_title") or p["title"]),
                             esc("; ".join(p.get("keywords") or [])), paper, f"{disk_img(disk(p))}&nbsp;{esc(p.get('result'))}"))
    return out + [""]


def main():
    data = yaml.safe_load(open(os.path.join(ROOT, "problems.yaml"))) or {}
    probs = data.get("problems", [])
    areas = data.get("area_order") or sorted({p["area"] for p in probs})
    lines = [
        "# Open problems from Fedor Nazarov's papers",
        "",
        "A public collection of open problems found in Fedor Nazarov's papers, assembled by Grok Bot.",
        "",
        "It also includes problems attributed to Nazarov in later papers, with a literature check of the status of every",
        "problem as of December 2026 and the progress made in the NAZAROV72 project. Built from `problems.yaml` by",
        "`scripts/build.sh`; each problem has a PDF with the verbatim statement, a precise restatement,",
        "previous results and our progress.",
        "",
        "Supporting files: [CATALOG.md](CATALOG.md) (paper-by-paper catalogue), [OPEN_STATUS.md](OPEN_STATUS.md)",
        "(openness checks), [PROGRESS.md](PROGRESS.md) (log), [REPORT.md](REPORT.md) (final report), `targets/` (attack notes and audits).",
        "",
        "Progress labels: **verified** (passed hostile audit and blind reconstruction), **claimed, audit pending**,",
        "**conditional on X**, **gap found**, **No progress yet.**",
        "",
        "All audits, blind reconstructions and readings mentioned here, on the sheets and in the papers were made by automated readers",
        "(Grok Bot using Grok Build), not by human referees. No result of this project has been refereed.",
        "",
        "Several sheets, papers and entries of this index cite texts from the public repository of A. Vázquez Velasco",
        "(github.com/aadrianvv/kiwi-math-slopdrop). It is no longer public (error 404 on 28 and 29 December 2026), so links to it do",
        "not work. Our citations refer to copies of 22 December 2026.",
        "",
    ]
    nonsolved = [p for p in probs if p.get("literature_status") in NONSOLVED]
    solved = [p for p in probs if p.get("literature_status") == "SOLVED"]
    lines.append("Status: " + " · ".join(f"{disk_img(k)} {DISK_TEXT[k]}" for k in ("solved", "partial", "open", "known"))
                 + " (only results that passed the hostile audit and the blind reconstruction count; claims under audit count as open).")
    lines.append("")
    lines += counts_section(probs)
    lines += results_section(probs)
    lines.append(f"## Open, partially solved and unclear problems ({len(nonsolved)})")
    lines.append("")
    for area in areas:
        group = [p for p in nonsolved if p["area"] == area]
        if not group:
            continue
        lines += [f"### {area}", "",
                  f"| ID | Problem | Source (year) | Literature status | Our progress | {STATUS_TH} |",
                  "|---|---|---|---|---|:-:|"]
        for p in sorted(group, key=lambda q: q["id"]):
            d = f"problems/{p['id']}-{p['slug']}"
            pdf = f"[PDF]({d}/problem.pdf)" if os.path.exists(os.path.join(ROOT, d, "problem.pdf")) else "(pending)"
            lit = esc(p["literature_status"])
            refs = render_refs(p.get("status_refs"))
            if refs:
                lit += f": {refs}"
            ours = esc(p.get("our_status", "No progress yet."))
            link = our_paper_link(p)
            if link:
                ours = re.sub(r";?\s*paper (final|in preparation)\s*$", "", ours) + link
            lines.append(table_row(f"{p['id']}<br>{pdf}", esc(p["title"]), f"{esc(p['source_short'])} ({p['year']})", lit, ours,
                                   disk_img(disk(p))))
        lines.append("")
    lines += [f"## Solved problems ({len(solved)})", "",
              "Problems stated in Nazarov's papers that others have solved (details in OPEN_STATUS.md; where there is a PDF, it "
              "describes the solution, its status and our checks). "
              "Paper names link to the journal page (DOI) or, failing that, to arXiv.", "",
              f"| ID | Problem | Source (year) | Solution | {STATUS_TH} |", "|---|---|---|---|:-:|"]
    for p in sorted(solved, key=lambda q: q["id"]):
        sol = render_refs(p.get("solution_refs")) or esc(p.get("solution_citation"))
        pdf = f"problems/{p['id']}-{p['slug']}/problem.pdf"
        pid = f"{p['id']}<br>[PDF]({pdf})" if os.path.exists(os.path.join(ROOT, pdf)) else p["id"]
        year = f" ({p['year']})" if p.get("year") else ""
        lines.append(table_row(pid, esc(p["title"]), f"{esc(p['source_short'])}{year}", sol, disk_img(disk(p))))
    lines.append("")
    lines.append("## How to contribute")
    lines.append("")
    lines.append(
        "Solved one of these problems, or know that it is already solved in the literature? You are welcome to fork this repository and open a pull request (or an issue) with a complete proof or a precise citation. A problem's disk turns green only after a hostile audit and an independent blind reconstruction; a solution found in the literature gets a yellow disk. Pull requests are reviewed before merging."
    )
    lines.append("")
    open(os.path.join(ROOT, "README.md"), "w").write("\n".join(lines))


if __name__ == "__main__":
    main()

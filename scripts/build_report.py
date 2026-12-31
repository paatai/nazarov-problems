#!/usr/bin/env python3
"""Write REPORT.md: problems checked, confirmed open, what was proved, what failed, and the list of final papers.

Everything is computed from problems.yaml, paper/<slug>/STATUS.md and targets/<slug>/; rerun after every change.
"""
import glob
import importlib.util
import os
import re
import subprocess
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("build_index", os.path.join(ROOT, "scripts", "build_index.py"))
bi = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bi)


def pages(pdf):
    try:
        out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
        m = re.search(r"^Pages:\s+(\d+)", out, re.M)
        return int(m.group(1)) if m else None
    except (OSError, subprocess.CalledProcessError):
        return None


def papers_in_volume():
    """Number of papers in paper.pdf, as its preface states it (None if it cannot be read)."""
    try:
        out = subprocess.run(["pdftotext", "-l", "2", os.path.join(ROOT, "paper.pdf"), "-"], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    m = re.search(r"collects the (\d+) papers", " ".join(out.split()))
    return int(m.group(1)) if m else None


def is_final(slug):
    st = os.path.join(ROOT, "paper", slug, "STATUS.md")
    return os.path.exists(st) and "FINAL" in open(st).read()


def first_sentence(text, limit=260):
    text = " ".join(str(text).split())
    text = re.sub(r"^verified \(passed hostile audit and blind reconstruction\) — ", "", text)
    if len(text) <= limit:
        return text
    cut = text[:limit]
    return cut[: cut.rfind(" ")] + " …"


def named_targets(problem):
    """Target folders named in the index entry or on the sheet of a problem (many problems have several)."""
    names = {problem["target"]} if problem.get("target") else set()
    for tex in glob.glob(os.path.join(ROOT, "problems", problem["id"] + "-*", "problem.tex")):
        # Sheets write "targets/\allowbreak name-\allowbreak rest"; TeX ignores the spaces after \allowbreak.
        sheet = re.sub(r"\\allowbreak\s*", "", open(tex, encoding="utf-8").read().replace("\\_", "_"))
        names |= set(re.findall(r"targets/([A-Za-z0-9-]+)", sheet))
    return names


# These records give their verdicts claim by claim, without the word that has_verified_result looks for.
VERDICTS_BY_CLAIM = {"busemann-petty-5-linear", "busemann-petty-8-small-n", "turan-constant-four-C3", "turan-constant-four-Z",
                     "volume-product-intersection-body"}


def has_verified_result(slug):
    """True if the audit record says that a result of the target passed both checks."""
    if slug in VERDICTS_BY_CLAIM:
        return True
    path = os.path.join(ROOT, "targets", slug, "AUDIT.md")
    if not os.path.exists(path):
        return False
    return bool(re.search(r"(?<!not )\bVERIFIED\b|[Vv]erified \(passed hostile audit|\*\*Blind reconstruction A[^\n]*\bVALID\b",
                          open(path, encoding="utf-8").read()))


def main():
    data = yaml.safe_load(open(os.path.join(ROOT, "problems.yaml")))
    probs = data["problems"] if isinstance(data, dict) else data
    by_disk = {k: [p for p in probs if bi.disk(p) == k] for k in ("known", "solved", "partial", "open")}
    open_by_lit = {s: [p for p in by_disk["open"] if p.get("literature_status") == s] for s in ("STILL OPEN", "PARTIALLY SOLVED", "UNCLEAR")}
    n_solved = sum(p.get("result") == "solved" for p in by_disk["solved"])
    n_disproved = sum(p.get("result") == "disproved" for p in by_disk["solved"])

    targets_verified = {t for p in by_disk["solved"] + by_disk["partial"] for t in named_targets(p)}
    # Verified results on problems that count as solved in the literature: not in the table of Section 2, but not failures either.
    also_verified = {}
    for p in by_disk["known"]:
        for t in named_targets(p) - targets_verified:
            if has_verified_result(t):
                also_verified.setdefault(t, []).append(p["id"])
    papers = []
    for slug in sorted(os.listdir(os.path.join(ROOT, "paper"))):
        pdf = os.path.join(ROOT, "paper", slug, "main.pdf")
        if not os.path.isdir(os.path.join(ROOT, "paper", slug)) or not os.path.exists(pdf):
            continue
        ids = [p["id"] for p in probs if slug == p.get("target") or slug in bi.paper_slugs(p)]
        papers.append((slug, bi.paper_title(slug) or slug, pages(pdf), is_final(slug), ids))
    finals = [x for x in papers if x[3]]

    attacked_open = []
    verified_unnamed = []
    for slug in sorted(os.listdir(os.path.join(ROOT, "targets"))):
        d = os.path.join(ROOT, "targets", slug)
        if not os.path.isdir(d) or slug in targets_verified or slug in also_verified:
            continue
        if has_verified_result(slug):
            head = open(os.path.join(d, "AUDIT.md"), encoding="utf-8").read()[:400]
            verified_unnamed.append((slug, sorted(set(re.findall(r"\bN\d{3}\b", head)))))
            continue
        note = os.path.join(d, "NOTE.md")
        text = open(note).read() if os.path.exists(note) else ""
        head = text[:3000]
        ids = set(re.findall(r"\bN\d{3}\b", head))
        for cid in set(re.findall(r"\b(?:P\d+-Q\d+|W\d+-Q\d+)\b", head)):
            ids |= {p["id"] for p in probs if cid in (p.get("catalog_ids") or [])}
        status = ""
        for line in text.splitlines():
            if line.strip():
                status = line.strip()
                break
        status = re.sub(r"^STATUS[^:]*:\s*", "", status)
        attacked_open.append((slug, sorted(ids), first_sentence(status, 230)))

    L = []
    L.append("# Report — open problems from the papers of F. L. Nazarov")
    L.append("")
    L.append("Curated by Paata Ivanisvili")
    L.append("")
    L.append(f"This report summarizes a research hunt (December 6–11, 20–22 and 29–31, 2026) for still-open problems stated in the papers of "
             f"Fedor (Fedja) L. Nazarov. It is generated by `scripts/build_report.py` from `problems.yaml`, the paper records in "
             f"`paper/` and the attack records in `targets/`. The browsable index is [README.md](README.md).")
    L.append("")
    L.append("## Summary")
    L.append("")
    L.append(f"- **Problems checked:** {len(probs)} problems were extracted from Nazarov's papers ([CATALOG.md](CATALOG.md)), and the "
             f"current status of each was checked against the literature ([OPEN_STATUS.md](OPEN_STATUS.md)).")
    L.append(f"- **Solved by others:** {len(by_disk['known'])} (citations in the README; for solutions that are preprints the entry "
             f"says so).")
    L.append(f"- **Solved in this repository:** {len(by_disk['solved'])} ({n_solved} answered positively or constructively, "
             f"{n_disproved} disproved). In some entries (N144 and N145, for example) the source asks for results of a certain kind or "
             f"states an expectation, but gives no precise statement; there the entry says which reading is answered.")
    L.append(f"- **Partially solved in this repository:** {len(by_disk['partial'])} (a part of the problem, named on the sheet, is still open).")
    L.append(f"- **Open, with no verified result of this project:** {len(by_disk['open'])} "
             f"({len(open_by_lit['STILL OPEN'])} still open in the literature, {len(open_by_lit['PARTIALLY SOLVED'])} partially "
             f"solved by others, {len(open_by_lit['UNCLEAR'])} of unclear status).")
    in_volume = papers_in_volume()
    volume = "combined in [paper.pdf](paper.pdf)"
    if in_volume is not None and in_volume != len(finals):
        volume = f"{in_volume} of them are combined in [paper.pdf](paper.pdf)"
    L.append(f"- **Papers:** {len(finals)} papers passed two separate paper audits ({volume}).")
    L.append("")
    L.append("A result counts as verified only if it passed both a hostile audit (with a literature check) and an independent blind "
             "reconstruction from the statements alone (at a second level, with key lemmas, when the first was inconclusive). "
             "Where a part of a result has no blind reconstruction, its entry or its sheet says how that part was checked. "
             "Every paper then passed two paper audits, made separately from each other, and all required fixes were applied. "
             "In some papers one of the two auditors had also written a source of some sections; the file `STATUS.md` of the paper says so.")
    L.append("")
    L.append("All audits, blind reconstructions, readings and paper audits mentioned here, on the sheets and in the papers were made by "
             "automated readers (Grok Bot using Grok Build), not by human referees. No result of this project has been refereed.")
    L.append("")
    L.append("## 1. Problems checked")
    L.append("")
    counts = bi.counts_section(probs)
    counts = counts if isinstance(counts, list) else str(counts).split("\n")
    L.extend(line for line in counts if line.startswith("|"))
    L.append("")
    L.append("## 2. What was proved")
    L.append("")
    L.append("Each entry gives the problem, the verified answer (solved, disproved or partial) and the paper. Novelty is stated in each "
             "paper as recorded by its audits (\"new as far as we can tell\", or credited to earlier work).")
    L.append("")
    L.append("| Problem | Result | Short title | Summary | Paper |")
    L.append("|---|---|---|---|---|")
    done = sorted(by_disk["solved"] + by_disk["partial"], key=lambda p: p["id"])
    for p in done:
        paper = "; ".join(f"[{bi.link_label(i[0])}]({i[1]})" + ("" if i[2] else " (in preparation)") for i in bi.paper_infos(p)) or "—"
        L.append(f"| {p['id']} | {p.get('result', '')} | {bi.esc(p.get('short_title') or p.get('title'))} | "
                 f"{bi.esc(first_sentence(p.get('our_status', '')))} | {paper} |")
    L.append("")
    titles = {p["id"]: p.get("short_title") or p.get("title") for p in probs}
    if also_verified:
        L.append("**Verified results on problems that the literature has solved.** These problems count as solved by others, not by this "
                 "project. The targets below contain results of this project on them that passed both checks: another proof, an addition, "
                 "a remark on a special case, or a partial result from the time before the solution was found. The sheets give the credits "
                 "and say what is new.")
        L.append("")
        for slug in sorted(also_verified):
            L.append(f"- `targets/{slug}/` — " + "; ".join(f"{i}: {bi.esc(titles[i])}" for i in sorted(also_verified[slug])))
        L.append("")
    if verified_unnamed:
        L.append("**Other folders with verified results.** The sheets name these folders in a short form or not at all. In each of them at "
                 "least one result passed both checks; `AUDIT.md` in the folder gives the verdicts.")
        L.append("")
        for slug, ids in verified_unnamed:
            L.append(f"- `targets/{slug}/`" + (" — " + "; ".join(f"{i}: {bi.esc(titles.get(i, ''))}" for i in ids) if ids else ""))
        L.append("")
    L.append("## 3. Confirmed open")
    L.append("")
    L.append(f"{len(open_by_lit['STILL OPEN'])} problems are still open in the literature as of December 2026 and have no verified "
             f"result here; {len(open_by_lit['PARTIALLY SOLVED'])} are partially solved by others; {len(open_by_lit['UNCLEAR'])} have an "
             f"unclear status. Each has a problem sheet (`problems/<id>/problem.pdf`) and an openness record in OPEN_STATUS.md.")
    L.append("")
    for s in ("STILL OPEN", "PARTIALLY SOLVED", "UNCLEAR"):
        ids = ", ".join(p["id"] for p in sorted(open_by_lit[s], key=lambda p: p["id"]))
        L.append(f"- **{s.capitalize()}:** {ids}")
    L.append("")
    L.append("## 4. What failed, or remains open after an attack")
    L.append("")
    L.append("These targets were attacked (a locked note and at least one constructor pass) without a verified answer. For some of the problems "
             "named here another target gave a verified result later (Section 2). The attack records, including refuted claims and the smallest missing "
             "lemmas, are in `targets/<slug>/` (`NOTE.md`, `constructor_*.md`, `AUDIT.md`). In addition, many verified results are partial: "
             "the open part of each is stated in its paper and in the table above.")
    L.append("")
    answered = {p["id"] for p in by_disk["solved"]}
    for slug, ids, status in attacked_open:
        named = "; ".join(f"{i}{' (answered by another target, see Section 2)' if i in answered else ''}: {bi.esc(titles.get(i, ''))}"
                          for i in ids)
        L.append(f"- `targets/{slug}/`" + (f" — {named}" if named else ""))
    L.append("")
    L.append("## 5. Papers")
    L.append("")
    L.append(f"{len(finals)} final papers (each passed two separate paper audits), {sum(x[2] or 0 for x in finals)} pages in total.")
    L.append("")
    L.append("| Paper | Problems | Pages | Status |")
    L.append("|---|---|--:|---|")
    for slug, title, pg, fin, ids in papers:
        L.append(f"| [{bi.link_label(title)}](paper/{slug}/main.pdf) | {', '.join(ids) or '—'} | {pg or ''} | "
                 f"{'final' if fin else 'in preparation'} |")
    L.append("")
    L.append("The proofs of this project were generated using Grok Bot using Grok Build.")
    L.append("")
    open(os.path.join(ROOT, "REPORT.md"), "w").write("\n".join(L))
    print(f"REPORT.md: {len(probs)} problems, {len(done)} with results, {len(finals)} final papers, {len(attacked_open)} attacked-open targets")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate problems.yaml (one entry per openness block) from catalog/openness/*.md and data/master_list.json.

Existing entries (matched by their catalog_ids) keep their id, slug and our_status, so the ids are stable across reruns."""
import glob, json, os, re
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AREA = {
    "A1": "Weighted inequalities, Bellman functions and dyadic analysis",
    "A2": "Weighted inequalities, Bellman functions and dyadic analysis",
    "B": "Nonhomogeneous harmonic analysis, Riesz transforms and rectifiability",
    "C1": "Random analytic functions and random zeros",
    "C2": "Nodal sets, eigenfunctions and unique continuation",
    "D": "Convex and geometric analysis",
    "E1": "Uncertainty principles, exponential sums and quasianalyticity",
    "E2": "Approximation theory and Fourier analysis",
    "F": "Operator theory and partial differential equations",
    "G": "Probability, combinatorics and the Hamming cube",
    "W001": "Problems from Nazarov's own problem page",
    "ATT": "Problems attributed to Nazarov in later papers",
}
AREA_ORDER = list(dict.fromkeys(AREA.values()))
STATUSES = ["PARTIALLY SOLVED", "STILL OPEN", "UNCLEAR", "SOLVED"]


def slugify(t, n=48):
    t = re.sub(r"\\\(|\\\)|\$|\\[a-zA-Z]+|[{}^_]", " ", t)
    t = re.sub(r"[^A-Za-z0-9]+", "-", t.lower()).strip("-")
    return t[:n].rstrip("-") or "problem"


def short_auth(auth):
    names = [a.split(",")[0].strip() if "," in a else a.split()[-1] for a in auth]
    return "–".join(names) if len(names) <= 4 else names[0] + " et al."


def main():
    items = {it["id"]: it for it in json.load(open(os.path.join(ROOT, "data", "master_list.json")))}
    ypath = os.path.join(ROOT, "problems.yaml")
    old = yaml.safe_load(open(ypath)) if os.path.exists(ypath) else {}
    old_probs = (old or {}).get("problems", [])
    by_ids = {p["catalog_ids"][0]: p for p in old_probs}
    used_ids = {p["id"] for p in old_probs}
    out = []
    files = sorted(glob.glob(os.path.join(ROOT, "catalog", "openness", "*.md")),
                   key=lambda f: (os.path.basename(f).startswith(("ATT", "W001")), f))
    for f in files:
        key = os.path.basename(f).split("_")[0]
        area = AREA.get(key, "Other")
        for block in re.split(r"(?m)^(?=### )", open(f).read()):
            m = re.match(r"### (.+?)\n", block)
            if not m:
                continue
            head = m.group(1)
            ids = re.findall(r"\b(?:P\d{3}|W\d{3})-Q\d+\b|\bATT-[\w-]+", head)
            if not ids:
                continue
            title = re.sub(r"^.*?:\s*", "", head, count=1) if ":" in head else head
            title = title.strip().strip("*")
            paper_ids = {i for i in ids if not i.startswith("ATT")}
            twin = next((e for e in out if paper_ids & set(e["catalog_ids"])), None)
            if twin is not None and key in ("ATT", "W001"):
                seen = {j for e in out for j in e["catalog_ids"]}
                for i in ids:
                    if i not in seen:
                        twin["catalog_ids"].append(i)
                continue
            st = re.search(r"(?m)^- Status:\s*\**\s*(.*)", block)
            status = "UNCLEAR"
            if st:
                s = st.group(1).upper()
                hits = [(s.find(x), x) for x in STATUSES if x in s]
                if hits:
                    status = min(hits)[1]
            ev = re.search(r"(?ms)^- Evidence:\s*(.*?)(?=^- [A-Z])", block)
            evidence = " ".join((ev.group(1) if ev else "").split())[:400]
            pid = ids[0].split("-Q")[0] if not ids[0].startswith("ATT") else None
            it = items.get(pid) if pid else None
            if it:
                source = f"{short_auth(it['authors'])}, {it['title']}" + (f", {it['venue']}" if it.get("venue") else "") + \
                         (f", arXiv:{it['arxiv']}" if it.get("arxiv") else "")
                source_short, year = short_auth(it["authors"]), it["year"]
            elif pid == "W001":
                source, source_short, year = "F. Nazarov, Unsolved problems (web page, archived 2006–2010)", "Nazarov (web page)", 2008
            else:
                source, source_short, year = "attributed to Nazarov; see catalog/attributed/", "attributed", ""
            prev = by_ids.get(ids[0])
            entry = {
                "id": prev["id"] if prev else None,
                "slug": prev["slug"] if prev else slugify(title),
                "title": title,
                "area": area,
                "catalog_ids": ids,
                "source": source,
                "source_short": source_short,
                "year": year,
                "literature_status": status,
                "solution_citation": evidence if status == "SOLVED" else "",
                "our_status": prev.get("our_status", "No progress yet.") if prev else "No progress yet.",
                "openness_file": os.path.relpath(f, ROOT),
            }
            if prev and prev.get("target"):
                entry["target"] = prev["target"]
            for key in ("solution_refs", "status_refs"):
                if prev and prev.get(key):
                    entry[key] = prev[key]
            out.append(entry)
    out.sort(key=lambda e: (AREA_ORDER.index(e["area"]) if e["area"] in AREA_ORDER else 99, e["catalog_ids"][0]))
    n = 1
    for e in out:
        if e["id"] is None:
            while f"N{n:03d}" in used_ids:
                n += 1
            e["id"] = f"N{n:03d}"
            used_ids.add(e["id"])
    out.sort(key=lambda e: e["id"])
    data = {"area_order": AREA_ORDER, "problems": out}
    yaml.safe_dump(data, open(ypath, "w"), sort_keys=False, allow_unicode=True, width=1000)
    from collections import Counter
    print(len(out), Counter(e["literature_status"] for e in out))


if __name__ == "__main__":
    main()

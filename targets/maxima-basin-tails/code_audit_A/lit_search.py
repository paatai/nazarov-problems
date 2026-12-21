#!/usr/bin/env python3
"""Hostile audit A, point 8: independent literature search (arXiv API + OpenAlex citers), Dec 2026.
Raw responses are written to /tmp/audH_mbt/lit/ (not to the repository); a screened list is printed.
Run:  python3 lit_search.py > lit_search.txt
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

OUT = "/tmp/audH_mbt/lit"
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "audit-literature-check/1.0 (mailto:none@example.org)"}
ATOM = "{http://www.w3.org/2005/Atom}"


def is_math(entry):
    """Only records with a mathematics category (math.*, math-ph) are listed by title; others are only counted
    (keeps unrelated titles, e.g. from machine learning, out of the repository)."""
    return any(c.get("term", "").startswith("math") for c in entry.findall(ATOM + "category"))

ARXIV_QUERIES = [
    'abs:"Gaussian entire function" AND abs:basin',
    'abs:"Gaussian entire function" AND abs:"gradient"',
    'abs:"gravitational allocation"',
    'abs:"Gaussian entire function" AND abs:"local maxima"',
    'abs:"Gaussian entire function" AND abs:"critical points"',
    'abs:"Gaussian entire function" AND abs:"local maximum"',
    'abs:"random analytic function" AND abs:basin',
    'abs:"basins of attraction" AND abs:"random zeros"',
    'abs:"number of basins"',
    'abs:"Nazarov" AND abs:"Sodin" AND abs:"Volberg"',
    'abs:"transportation to random zeroes"',
    'abs:spectrogram AND abs:"local maxima" AND abs:Gaussian',
    'abs:"Fock space" AND abs:"local maxima" AND abs:random',
    'abs:"Gaussian analytic function" AND abs:"critical points"',
    'abs:"Gaussian entire" AND abs:"tail"',
    'abs:"allocation" AND abs:"zeros" AND abs:"Gaussian"',
]
KEYS = re.compile(r"basin|allocation|local max|maxima|gradient (flow|curve)|critical point", re.I)


def get(url, fn, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                data = r.read()
            with open(os.path.join(OUT, fn), "wb") as fh:
                fh.write(data)
            return data
        except Exception as e:  # network retry with backoff
            print("  retry", k, url[:80], repr(e)[:80], flush=True)
            time.sleep(4 * 2**k)
    return None


def arxiv():
    seen = {}
    for qi, q in enumerate(ARXIV_QUERIES):
        url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": q, "start": 0, "max_results": 200, "sortBy": "submittedDate", "sortOrder": "descending"})
        data = get(url, "arxiv_%02d.xml" % qi)
        time.sleep(3.5)
        if data is None:
            print("ARXIV QUERY FAILED:", q)
            continue
        root = ET.fromstring(data)
        n = nm = 0
        for e in root.findall(ATOM + "entry"):
            n += 1
            if not is_math(e):
                continue
            nm += 1
            aid = e.find(ATOM + "id").text.rsplit("/", 1)[-1]
            title = " ".join(e.find(ATOM + "title").text.split())
            summ = " ".join(e.find(ATOM + "summary").text.split())
            pub = e.find(ATOM + "published").text[:10]
            seen.setdefault(aid, (pub, title, summ, set()))[3].add(qi)
        print("arXiv query %2d (%3d hits, %3d with a math category): %s" % (qi, n, nm, q), flush=True)
    return seen


def openalex_citers(wid):
    res, page = [], 1
    while True:
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"filter": "cites:%s" % wid, "per-page": 200, "page": page,
             "select": "id,doi,title,publication_date,abstract_inverted_index,primary_location"})
        data = get(url, "openalex_%s_%d.json" % (wid, page))
        if data is None:
            print("OPENALEX FAILED", wid)
            break
        js = json.loads(data)
        batch = js.get("results", [])
        res += batch
        if len(batch) < 200:
            break
        page += 1
        time.sleep(1)
    return res


def abstract(inv):
    if not inv:
        return ""
    pos = {}
    for w, ps in inv.items():
        for p in ps:
            pos[p] = w
    return " ".join(pos[i] for i in sorted(pos))


if __name__ == "__main__":
    print("== arXiv API (sorted by submission date, newest first) ==")
    seen = arxiv()
    print("\ndistinct arXiv records with a math category: %d" % len(seen))
    print("math records submitted 2023-01-01 or later whose title/abstract mention basins, allocation, maxima,"
          " gradient flow/curves or critical points:")
    for aid, (pub, title, summ, qs) in sorted(seen.items(), key=lambda kv: kv[1][0], reverse=True):
        if pub >= "2023-01-01" and KEYS.search(title + " " + summ):
            hit = [m.group(0) for m in re.finditer(r"[^.]*\b(basin|basins|local maxim[a-z]*|allocation)\b[^.]*\.", summ, re.I)]
            print("  %s  %s  %s" % (pub, aid, title))
            for s in hit[:2]:
                print("        > " + s.strip()[:220])
    print("\n== OpenAlex: all works citing NSV (W2080797741) and Abreu 2022 (W4309583150) ==")
    for wid, name in (("W2080797741", "NSV07 transportation to random zeroes"), ("W4309583150", "Abreu 2022")):
        cit = openalex_citers(wid)
        print("\n%s: %d citing works" % (name, len(cit)))
        for w in sorted(cit, key=lambda w: w.get("publication_date") or "", reverse=True):
            t = w.get("title") or ""
            ab = abstract(w.get("abstract_inverted_index"))
            flag = "*" if KEYS.search(t + " " + ab) else " "
            print(" %s %s  %s  %s" % (flag, w.get("publication_date"), (w.get("doi") or w.get("id") or "")[-40:], t[:120]))

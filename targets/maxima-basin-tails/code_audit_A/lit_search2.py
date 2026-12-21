#!/usr/bin/env python3
"""Hostile audit A, point 8, second pass: broad arXiv listings (all fields), screened by keyword, plus the abstracts of
the December 2026 deposits that cite Abreu 2022 / NSV (OpenAlex), and arXiv listings of the authors closest to the topic.
Raw responses go to /tmp/audH_mbt/lit/.  Run:  python3 lit_search2.py > lit_search2.txt
"""
import json
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET

from lit_search import ATOM, abstract, get, is_math

BROAD = [
    'all:"Gaussian entire function"',
    'all:"Gaussian entire functions"',
    'all:"Gaussian analytic function"',
    'all:"Gaussian analytic functions"',
    'all:"random zeroes" OR all:"random zeros" AND all:allocation',
    'all:spectrogram AND all:zeros AND all:noise',
    'all:"gradient flow" AND all:"random zeros"',
    'all:basins AND all:"Gaussian" AND all:"local maximum"',
    'au:Sodin AND all:zeros',
    'au:Nazarov AND all:Gaussian AND all:zeros',
    'au:Abreu AND all:spectrogram',
    'au:Romero AND all:zeros AND all:Gaussian',
    'au:Haimi',
    'au:Feldheim AND all:Gaussian',
    'au:Ghosh_S AND all:zeros',
    'au:Krishnapur',
]
SCREEN = re.compile(r"basin|allocation|local max|maxima|gradient (flow|curve|line)|critical point|Morse|watershed|"
                    r"transport", re.I)


def main():
    seen = {}
    for qi, q in enumerate(BROAD):
        url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": q, "start": 0, "max_results": 300, "sortBy": "submittedDate", "sortOrder": "descending"})
        data = get(url, "arxiv2_%02d.xml" % qi)
        time.sleep(3.5)
        if data is None:
            print("FAILED:", q)
            continue
        root = ET.fromstring(data)
        n = 0
        for e in root.findall(ATOM + "entry"):
            n += 1
            aid = e.find(ATOM + "id").text.rsplit("/", 1)[-1]
            title = " ".join(e.find(ATOM + "title").text.split())
            summ = " ".join(e.find(ATOM + "summary").text.split())
            pub = e.find(ATOM + "published").text[:10]
            seen.setdefault(aid, (pub, title, summ, is_math(e)))
        print("query %2d: %3d hits  %s" % (qi, n, q), flush=True)
    allrecent = [k for k, v in seen.items() if v[0] >= "2023-01-01"]
    recent = {k: v[:3] for k, v in seen.items() if v[0] >= "2023-01-01" and v[3]}
    print("\ndistinct records: %d, submitted since 2023-01-01: %d, of which with a math category: %d" % (
        len(seen), len(allrecent), len(recent)))
    print("(records without a math category were screened by the same keyword filter; matches among them: %d;"
          " their titles are not listed)" % sum(1 for k in allrecent if not seen[k][3] and SCREEN.search(seen[k][1] + " " + seen[k][2])))
    print("\nAll records since 2023-01-01 whose title or abstract matches basin|allocation|maxima|gradient flow/curve|"
          "critical point|Morse|watershed|transport  (screened by hand below):")
    for aid, (pub, title, summ) in sorted(recent.items(), key=lambda kv: kv[1][0], reverse=True):
        if SCREEN.search(title + " " + summ):
            print("  %s  %-14s %s" % (pub, aid, title[:150]))
            for m in re.finditer(r"[^.]*\b(basins?|local maxim[a-z]*|allocation|gradient (?:flow|curves?|lines?))\b[^.]*\.",
                                 summ, re.I):
                print("        > " + m.group(0).strip()[:240])
    print("\nTitles of all other math records since 2023-01-01 (for completeness):")
    for aid, (pub, title, summ) in sorted(recent.items(), key=lambda kv: kv[1][0], reverse=True):
        if not SCREEN.search(title + " " + summ):
            print("  %s  %-14s %s" % (pub, aid, title[:150]))
    # abstracts of the Dec 2026 OpenAlex deposits
    print("\nAbstracts (OpenAlex) of December 2026 deposits citing NSV / Abreu 2022:")
    for doi in ("10.5281/zenodo.25040753", "10.5281/zenodo.25026503"):
        url = "https://api.openalex.org/works/https://doi.org/" + doi
        data = get(url, "openalex_" + doi.replace("/", "_") + ".json")
        if data is None:
            print("  FAILED", doi)
            continue
        js = json.loads(data)
        print("  %s  %s  (%s)" % (doi, js.get("title"), js.get("publication_date")))
        print("     " + abstract(js.get("abstract_inverted_index"))[:1500])


if __name__ == "__main__":
    main()

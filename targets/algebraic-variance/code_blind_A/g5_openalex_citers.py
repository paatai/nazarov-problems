"""G5 literature screen: works citing the expectation papers on nodal components of random
real algebraic hypersurfaces, filtered for second-moment keywords in title or abstract.

Usage: nice -n 10 python3 g5_openalex_citers.py OUT.tsv
Output (third-party metadata) must be written outside the repository, e.g. under /tmp.
"""
import json
import re
import sys
import time
import urllib.request

CITED = {
    "W2964120864": "Nazarov-Sodin 2016 (asymptotic laws)",
    "W2076581767": "Gayet-Welschinger 2014 (lower estimates)",
    "W1944813039": "Gayet-Welschinger 2016 (JEMS, upper bounds)",
    "W2009351503": "Gayet-Welschinger 2015 (expected topology)",
    "W2088085578": "Gayet-Welschinger 2014 (total Betti number)",
}
KEYWORDS = re.compile(
    r"varian|fluctuat|second moment|central limit|concentrat|moments of the number", re.I
)


def fetch(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except Exception:
            time.sleep(2 ** (attempt + 2))
    raise RuntimeError(url)


def abstract(inv):
    if not inv:
        return ""
    pos = {}
    for word, idx in inv.items():
        for i in idx:
            pos[i] = word
    return " ".join(pos[i] for i in sorted(pos))


def main(out_path):
    works = {}
    for wid in CITED:
        cursor = "*"
        while cursor:
            url = (
                "https://api.openalex.org/works?filter=cites:%s&per-page=200&cursor=%s"
                "&select=id,title,publication_year,doi,abstract_inverted_index" % (wid, cursor)
            )
            d = fetch(url)
            for w in d.get("results", []):
                works.setdefault(w["id"], [w, set()])[1].add(wid)
            cursor = d.get("meta", {}).get("next_cursor")
            if not d.get("results"):
                break
    hits = []
    for wid, (w, cites) in works.items():
        text = (w.get("title") or "") + " " + abstract(w.get("abstract_inverted_index"))
        m = KEYWORDS.findall(text)
        if m:
            hits.append((w.get("publication_year") or 0, w.get("title"), w.get("doi"), sorted(set(x.lower() for x in m)), sorted(cites)))
    hits.sort(key=lambda h: -h[0])
    with open(out_path, "w") as f:
        f.write("total_citing_works\t%d\nkeyword_hits\t%d\n" % (len(works), len(hits)))
        for y, t, doi, kw, cites in hits:
            f.write("%s\t%s\t%s\t%s\t%s\n" % (y, t, doi, ",".join(kw), ",".join(cites)))
    print("citing works:", len(works), "keyword hits:", len(hits))


if __name__ == "__main__":
    main(sys.argv[1])

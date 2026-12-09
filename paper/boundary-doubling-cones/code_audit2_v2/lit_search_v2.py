"""Paper audit 2 (version 2): own literature search (arXiv API abstracts; OpenAlex works citing ZZ and CZ).

Run: nice -n 10 python3 lit_search_v2.py > lit_search_v2_output.txt   (needs network; standard library only)
"""
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-audit/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


QUERIES = [
    'abs:"doubling index" AND abs:cone',
    'abs:"doubling index" AND abs:conical',
    'abs:"doubling index" AND abs:"Lipschitz domains" AND abs:boundary',
    'abs:"almost monotonicity" AND abs:"doubling index"',
    'abs:"frequency function" AND abs:"Lipschitz" AND abs:cone AND abs:boundary',
    'abs:"boundary unique continuation" AND abs:cone',
    'abs:"nodal sets" AND abs:"Dirichlet" AND abs:"Lipschitz" AND abs:"piecewise"',
    'abs:"doubling index" AND abs:"star-shaped"',
    'abs:"quasiconvex" AND abs:"doubling"',
    'abs:"bi-Lipschitz" AND abs:"doubling index"',
]
ns = {"a": "http://www.w3.org/2005/Atom"}
print("== arXiv API searches (newest first, up to 25 each)")
for q in QUERIES:
    url = ("http://export.arxiv.org/api/query?search_query=%s&sortBy=submittedDate&sortOrder=descending&max_results=25"
           % urllib.parse.quote(q))
    try:
        root = ET.fromstring(get(url))
        entries = root.findall("a:entry", ns)
        print("-- %s: %d hits" % (q, len(entries)))
        for e in entries:
            aid = e.find("a:id", ns).text.rsplit("/", 1)[-1]
            title = re.sub(r"\s+", " ", e.find("a:title", ns).text)
            print("   %s %s %s" % (e.find("a:published", ns).text[:10], aid, title))
    except Exception as ex:  # noqa: BLE001
        print("-- %s: ERROR %s" % (q, ex))
    time.sleep(3)

print()
print("== OpenAlex: works citing Zhu-Zhuge (arXiv 2303.02046 / Adv. Math.) and Cai-Zhuge (arXiv 2403.00279)")
for label, search in [("ZZ", "Nodal sets of Dirichlet eigenfunctions in quasiconvex Lipschitz domains"),
                      ("CZ", "The sharp estimate of nodal sets for Dirichlet Laplace eigenfunctions in polytopes")]:
    try:
        res = json.loads(get("https://api.openalex.org/works?search=%s&per-page=5" % urllib.parse.quote(search)))
        ids = [w["id"].rsplit("/", 1)[-1] for w in res["results"]
               if w.get("title") and w["title"].lower().startswith(search.lower()[:30])]
        print("-- %s: OpenAlex ids %s" % (label, ids))
        seen = set()
        for wid in ids:
            cit = json.loads(get("https://api.openalex.org/works?filter=cites:%s&per-page=100" % wid))
            for w in cit["results"]:
                if w["id"] in seen:
                    continue
                seen.add(w["id"])
                print("   %s %s" % (w.get("publication_year"), w.get("title")))
            time.sleep(1)
    except Exception as ex:  # noqa: BLE001
        print("-- %s: ERROR %s" % (label, ex))

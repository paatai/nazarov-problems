"""Paper audit 1: own novelty search (arXiv API, newest first; OpenAlex works citing EJN 2007 and Leydold 1996).
Run:  timeout 900 python3 litsearch.py > litsearch.txt
"""
import json
import re
import time
import urllib.parse
import urllib.request


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-audit/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


QUERIES = [
    'abs:"nodal" AND abs:"spherical harmonics" AND abs:"components"',
    'abs:"nodal domains" AND abs:"spherical harmonics"',
    'all:Leydold AND all:conjecture',
    'abs:"nodal set" AND abs:"spherical harmonic" AND abs:"ovals"',
    'abs:"number of nodal" AND abs:"spherical harmonics" AND abs:"maximal"',
    'all:Eremenko AND all:Jakobson AND all:Nadirashvili',
    'abs:"nodal components" AND abs:"lower bound"',
    'abs:"Nazarov" AND abs:"Sodin" AND abs:"spherical harmonics" AND abs:"maximal"',
]
for q in QUERIES:
    url = ("https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(q)
           + "&sortBy=submittedDate&sortOrder=descending&max_results=12")
    try:
        x = get(url)
        ents = re.findall(r"<entry>(.*?)</entry>", x, re.S)
        print("arXiv query: %s  (%d shown)" % (q, len(ents)))
        for e in ents:
            t = " ".join(re.findall(r"<title>(.*?)</title>", e, re.S)[0].split())
            d = re.findall(r"<published>(.*?)</published>", e)[0][:10]
            i = re.findall(r"<id>(.*?)</id>", e)[0].split("/abs/")[-1]
            print("   %s  %s  %s" % (d, i, t))
    except Exception as ex:
        print("arXiv query failed: %s (%s)" % (q, ex))
    time.sleep(3)

print()
for name, doi in [("EJN 2007", "10.5802/aif.2335"), ("Leydold 1996", "10.1016/0040-9383(95)00028-3"),
                  ("Nazarov-Sodin ICM 2010", "10.1142/9789814324359_0106")]:
    try:
        w = json.loads(get("https://api.openalex.org/works/https://doi.org/" + doi))
        wid = w["id"].split("/")[-1]
        c = json.loads(get("https://api.openalex.org/works?filter=cites:%s&sort=publication_date:desc&per-page=15" % wid))
        print("OpenAlex works citing %s (%s): %d total; newest 15:" % (name, wid, c["meta"]["count"]))
        for r in c["results"]:
            print("   %s  %s" % (r.get("publication_date"), r.get("title")))
    except Exception as ex:
        print("OpenAlex failed for %s: %s" % (name, ex))

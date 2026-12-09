"""Auditor 1 (v2): bibliographic and novelty searches. Output: search.txt.

Run: nice -n 10 timeout 600 python3 search.py > search.txt
Network: Crossref, OpenAlex, arXiv API (read-only queries).
"""
import json
import re
import time
import urllib.parse
import urllib.request


def get(url, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "paper-audit/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(2 * (k + 1))
    return "ERROR " + repr(err)


def crossref(doi):
    t = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
    if t.startswith("ERROR"):
        print(doi, t)
        return
    m = json.loads(t)["message"]
    auth = "; ".join((a.get("given", "") + " " + a.get("family", "")).strip() for a in m.get("author", []))
    eds = "; ".join((a.get("given", "") + " " + a.get("family", "")).strip() for a in m.get("editor", []))
    year = (m.get("published-print") or m.get("published") or m.get("issued") or {}).get("date-parts", [[None]])[0][0]
    print(f"DOI {doi}\n  title: {m.get('title')}\n  container: {m.get('container-title')}\n  authors: {auth}\n"
          f"  editors: {eds}\n  pages: {m.get('page')}  year: {year}  publisher: {m.get('publisher')}\n"
          f"  volume: {m.get('volume')}  issue: {m.get('issue')}")


print("== Crossref: the new reference [Na00] and the [NNS] DOI")
for d in ("10.1007/978-3-0348-8378-8_20", "10.1090/S1061-0022-2014-01300-3"):
    crossref(d)

print("\n== OpenAlex: works citing [NNS] (both records, journal and arXiv)")
t = get("https://api.openalex.org/works?search=" + urllib.parse.quote("Log-integrability of Rademacher Fourier series")
        + "&per-page=10")
ids = []
if not t.startswith("ERROR"):
    for w in json.loads(t)["results"]:
        title = w.get("title") or ""
        if "rademacher fourier" in title.lower() and "log-integrab" in title.lower():
            ids.append(w["id"].rsplit("/", 1)[-1])
            print("  record", ids[-1], w.get("publication_year"), title[:90], "cited_by", w.get("cited_by_count"))
seen = {}
for wid in ids:
    page = 1
    while True:
        u = (f"https://api.openalex.org/works?filter=cites:{wid}&per-page=100&page={page}"
             "&select=id,title,publication_year,doi")
        t = get(u)
        if t.startswith("ERROR"):
            print("  ", t)
            break
        j = json.loads(t)
        for w in j["results"]:
            seen[w["id"]] = (w.get("publication_year"), (w.get("title") or "")[:110])
        if len(j["results"]) < 100:
            break
        page += 1
print(f"  distinct citing works: {len(seen)}")
for wid, (y, ti) in sorted(seen.items(), key=lambda kv: -(kv[1][0] or 0)):
    print(f"   {y}  {ti}")

print("\n== arXiv API (newest first)")
queries = [
    'all:"Rademacher Fourier series"',
    'all:"log-integrability" AND all:Rademacher',
    'all:"distributional inequality" AND all:Rademacher',
    'all:"spreading lemma"',
    'all:"Turan lemma" AND all:Rademacher',
    'all:"random signs" AND all:"small ball" AND all:Fourier',
    'all:"Nazarov" AND all:"small shifts"',
    'all:"Rademacher Taylor series"',
]
for q in queries:
    u = ("https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(q)
         + "&sortBy=submittedDate&sortOrder=descending&max_results=8")
    t = get(u)
    print(f"-- {q}")
    if t.startswith("ERROR"):
        print("  ", t)
        continue
    for ent in re.findall(r"<entry>(.*?)</entry>", t, re.S):
        aid = re.search(r"<id>http[s]?://arxiv.org/abs/([^<]+)</id>", ent)
        ti = re.search(r"<title>(.*?)</title>", ent, re.S)
        pub = re.search(r"<published>(\d{4}-\d{2}-\d{2})", ent)
        print(f"   {pub.group(1) if pub else '?'}  {aid.group(1) if aid else '?'}  {' '.join(ti.group(1).split())[:100] if ti else ''}")
    time.sleep(3)

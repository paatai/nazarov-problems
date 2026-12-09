"""Auditor 1 (v2): second round of searches. Output: search2.txt.

Run: nice -n 10 timeout 600 python3 search2.py > search2.txt
"""
import json
import re
import time
import urllib.parse
import urllib.request


def get(url, tries=3):
    err = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "paper-audit/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(2 * (k + 1))
    return "ERROR " + repr(err)


print("== Crossref: the book containing [Na00]")
t = get("https://api.crossref.org/works/10.1007/978-3-0348-8378-8")
if not t.startswith("ERROR"):
    m = json.loads(t)["message"]
    eds = "; ".join((a.get("given", "") + " " + a.get("family", "")).strip() for a in m.get("editor", []))
    print("  title:", m.get("title"), "\n  series/container:", m.get("container-title"),
          "\n  editors:", eds, "\n  volume:", m.get("volume"), " publisher:", m.get("publisher"),
          " ISBN:", m.get("ISBN"))
else:
    print(" ", t)


def arxiv(q, n=8):
    u = ("https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(q)
         + f"&sortBy=submittedDate&sortOrder=descending&max_results={n}")
    t = get(u)
    out = []
    if t.startswith("ERROR"):
        return [t]
    for ent in re.findall(r"<entry>(.*?)</entry>", t, re.S):
        aid = re.search(r"<id>http[s]?://arxiv.org/abs/([^<]+)</id>", ent)
        ti = re.search(r"<title>(.*?)</title>", ent, re.S)
        pub = re.search(r"<published>(\d{4}-\d{2}-\d{2})", ent)
        ab = re.search(r"<summary>(.*?)</summary>", ent, re.S)
        out.append((pub.group(1) if pub else "?", aid.group(1) if aid else "?",
                    " ".join(ti.group(1).split()) if ti else "", " ".join(ab.group(1).split()) if ab else ""))
    return out


print("\n== arXiv: targeted queries (newest first)")
queries = [
    'abs:Rademacher AND abs:Remez',
    'abs:Rademacher AND abs:Turan',
    'abs:"random Fourier series" AND abs:Remez',
    'abs:"log-integrability"',
    'abs:"logarithmic integrability" AND abs:random',
    'abs:Rademacher AND abs:"uncertainty principle"',
    'abs:Nazarov AND abs:Nishry AND abs:Sodin',
    'abs:"Rademacher" AND abs:"small ball" AND abs:"trigonometric"',
]
for q in queries:
    print(f"-- {q}")
    for pub, aid, ti, ab in arxiv(q):
        print(f"   {pub}  {aid}  {ti[:100]}")
    time.sleep(3)

print("\n== arXiv abstracts of the 2026 works citing [NNS]")
for ti in ("A probabilistic approach to strong natural boundaries",
           "A simple proof of local universality for roots of Kac polynomials",
           "Universal Radial Laws for Random Polynomials"):
    res = arxiv('ti:"' + ti + '"', 2)
    for pub, aid, t2, ab in res:
        print(f"-- {pub} {aid} {t2[:90]}\n   {ab[:600]}")
    if not res:
        print(f"-- not found on arXiv by title: {ti}")
    time.sleep(3)

"""arXiv API screen for the audit (single-threaded, network only).  Usage: python3 lit_search_arxiv.py > lit_search_arxiv_out.txt"""
import re
import time
import urllib.parse
import urllib.request

QUERIES = [
    'abs:"quasi-geostrophic" AND abs:"critical" AND abs:"gradient" AND abs:"lower bound"',
    'abs:"quasi-geostrophic" AND abs:"Lipschitz" AND abs:"growth"',
    'abs:"SQG" AND abs:"critical" AND abs:"gradient growth"',
    'abs:"SQG" AND abs:"double exponential"',
    'abs:"quasi-geostrophic" AND abs:"double exponential"',
    'abs:"SQG" AND abs:"vanishing viscosity"',
    'abs:"quasi-geostrophic" AND abs:"inviscid limit"',
    'abs:"SQG" AND abs:"norm inflation"',
    'abs:"SQG" AND abs:"Kiselev" AND abs:"Nazarov" AND abs:"Volberg"',
]

for q in QUERIES:
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": "0", "max_results": "50", "sortBy": "submittedDate", "sortOrder": "descending"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                xml = r.read().decode("utf-8")
            break
        except Exception:
            time.sleep(2 ** (attempt + 2))
    entries = re.findall(r"<entry>(.*?)</entry>", xml, flags=re.S)
    print("=== %s : %d entries" % (q, len(entries)))
    for e in entries:
        title = " ".join(re.search(r"<title>(.*?)</title>", e, flags=re.S).group(1).split())
        aid = re.search(r"<id>http://arxiv.org/abs/(.*?)</id>", e).group(1)
        date = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
        print("   %s | %s | %s" % (date, aid, title))
    print(flush=True)
    time.sleep(3)

"""arXiv API searches for the literature check (titles and ids printed; network access needed)."""
import re, sys, time, urllib.parse, urllib.request
QUERIES = [
    'all:Rademacher AND all:Fourier AND all:series',
    'abs:"log-integrability" AND abs:random',
    'abs:"Rademacher" AND abs:"distributional inequality"',
    'abs:"Turan" AND abs:"Rademacher"',
    'abs:"spreading lemma"',
    'abs:"random signs" AND abs:"logarithmic integrability"',
    'abs:"Nazarov" AND abs:"Nishry" AND abs:"Sodin"',
    'abs:"small shifts" AND abs:"exponential sums"',
]
for qs in QUERIES:
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": qs, "start": 0, "max_results": 60, "sortBy": "submittedDate", "sortOrder": "descending"})
    t = urllib.request.urlopen(url, timeout=60).read().decode()
    entries = t.split("<entry>")[1:]
    print(f"== {qs}: {len(entries)} entries")
    for e in entries:
        title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        pub = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
        aid = re.search(r"<id>(.*?)</id>", e).group(1).split("/abs/")[-1]
        print(f"  {pub} {aid} {title[:120]}")
    time.sleep(3.5)

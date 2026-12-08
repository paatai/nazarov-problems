"""Novelty search: arXiv API queries (newest first) for work related to Theorem B / Lemma B1 / Theorem B4."""
import re
import subprocess
import time
import urllib.parse

QUERIES = [
    'all:Rademacher AND all:Fourier AND all:series',
    'abs:"random signs" AND abs:"Fourier series" AND abs:logarithm',
    'abs:"log-integrability"',
    'abs:"logarithmic integrability"',
    'abs:"distributional inequality"',
    'abs:"small shifts" AND abs:"exponential"',
    'abs:Turan AND abs:"random signs"',
    'abs:"Rademacher" AND abs:"small ball" AND abs:"Fourier"',
    'abs:"Nazarov" AND abs:"spreading"',
    'abs:"Rademacher Taylor series"',
    'abs:"random analytic functions" AND abs:"Kahane" AND abs:"range"',
]

for q in QUERIES:
    url = ("https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote_plus(q, safe=':')
           + "&max_results=60&sortBy=submittedDate&sortOrder=descending")
    t = subprocess.run(["curl", "-s", "-m", "40", url], capture_output=True, text=True).stdout
    entries = re.findall(r"<entry>(.*?)</entry>", t, re.S)
    print(f"=== {q}  ({len(entries)} entries)")
    for e in entries:
        tid = re.search(r"<id>(.*?)</id>", e).group(1).split("/abs/")[-1]
        ti = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        pub = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
        if pub >= "2019":
            print(pub, tid, "|", ti[:115])
    time.sleep(3.5)

"""Literature search helper for claim U5 (arXiv API). Writes raw results to /tmp only.

Usage: OMP_NUM_THREADS=1 nice -n 10 python3 lit_search.py
"""
import re
import time
import urllib.parse
import urllib.request

QUERIES = [
    'all:Kostlan AND all:concentration',
    'all:Kostlan AND all:"nodal"',
    'all:Kostlan AND all:"connected components"',
    'all:Kostlan AND all:"large deviation"',
    'all:"Kostlan" AND all:"upper tail"',
    'all:"elliptic polynomials" AND all:"components" AND all:"concentration"',
    'all:"random real algebraic" AND all:"concentration"',
    'all:"random algebraic" AND all:"Betti numbers" AND all:"concentration"',
    'all:"nodal domains" AND all:"exponential concentration"',
    'all:"number of nodal components" AND all:"concentration"',
    'all:"nodal set" AND all:"upper tail"',
    'all:rarefaction AND all:"real algebraic"',
    'all:"Bargmann-Fock" AND all:"concentration"',
    'all:"Gaussian random polynomials" AND all:"components" AND all:"deviation"',
    'all:"Kostlan" AND all:"Betti"',
    'all:"Kostlan-Shub-Smale" AND all:"zero set"',
    'all:"real algebraic hypersurfaces" AND all:"random" AND all:"deviation"',
    'all:"overcrowding" AND all:"nodal"',
    'all:"random spherical" AND all:"nodal" AND all:"concentration"',
    'all:"low degree approximation" AND all:"random polynomials"',
]


def run(q, maxres=50):
    url = ('https://export.arxiv.org/api/query?search_query=' + urllib.parse.quote(q)
           + f'&start=0&max_results={maxres}&sortBy=submittedDate&sortOrder=descending')
    with urllib.request.urlopen(url, timeout=60) as r:
        txt = r.read().decode('utf-8', 'replace')
    entries = txt.split('<entry>')[1:]
    out = []
    for e in entries:
        t = re.search(r'<title>(.*?)</title>', e, re.S).group(1)
        i = re.search(r'<id>(.*?)</id>', e, re.S).group(1)
        d = re.search(r'<published>(.*?)</published>', e, re.S).group(1)
        a = re.findall(r'<name>(.*?)</name>', e)
        out.append((d[:10], i.split('/abs/')[-1], ' '.join(t.split()), ', '.join(a[:4])))
    return out


if __name__ == '__main__':
    with open('/tmp/lit_search_out.txt', 'w') as f:
        for q in QUERIES:
            try:
                res = run(q)
            except Exception as exc:  # network hiccup
                f.write(f'### {q}\nERROR {exc}\n\n')
                continue
            f.write(f'### {q}  ({len(res)} hits)\n')
            for d, i, t, a in res:
                f.write(f'{d} {i} | {t} | {a}\n')
            f.write('\n')
            f.flush()
            time.sleep(3)

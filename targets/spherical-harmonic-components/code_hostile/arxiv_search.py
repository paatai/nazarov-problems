"""arXiv API keyword searches for the novelty check (output: arxiv_search.txt)."""
import re
import sys
import time
import urllib.parse
import urllib.request

QUERIES = [
    'all:ovals AND all:"spherical harmonics"',
    'all:ovals AND all:"spherical harmonic"',
    'all:"spherical harmonics" AND all:"connected components" AND all:nodal',
    'ti:"nodal domains" AND ti:"spherical harmonics"',
    'all:"nodal domains" AND all:"spherical harmonics" AND all:maximal',
    'all:"number of nodal domains" AND all:sphere',
    'all:Leydold AND all:nodal',
    'all:"nodal set" AND all:"spherical harmonics" AND all:components',
    'all:"nodal lines" AND all:"spherical harmonics" AND all:perturbation',
    'all:"harmonic polynomials" AND all:ovals',
    'all:"nodal domains" AND all:"separable" AND all:perturbation AND all:crossings',
    'all:"avoided crossings" AND all:"nodal lines"',
    'all:Pleijel AND all:sphere AND all:"nodal domains"',
    'all:"Eremenko" AND all:"Jakobson" AND all:"Nadirashvili"',
    'all:"Courant" AND all:"spherical harmonics" AND all:"nodal domains"',
    'all:"nodal components" AND all:"Laplace eigenfunctions" AND all:maximal',
    'all:"many nodal domains"',
    'all:"nodal set" AND all:"spherical harmonic" AND all:"number of components"',
]

def run(q, n=25):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": 0, "max_results": n, "sortBy": "relevance"})
    t = urllib.request.urlopen(url, timeout=60).read().decode()
    tot = re.search(r"<opensearch:totalResults[^>]*>(\d+)<", t)
    out = [f"### {q}   (total {tot.group(1) if tot else '?'})"]
    for e in re.findall(r"<entry>(.*?)</entry>", t, re.S):
        tid = re.search(r"<id>(.*?)</id>", e).group(1).split("/abs/")[-1]
        ti = " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split())
        pu = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
        au = ", ".join(re.findall(r"<name>(.*?)</name>", e)[:4])
        out.append(f"{pu} {tid} | {ti} | {au}")
    return "\n".join(out)

if __name__ == "__main__":
    qs = sys.argv[1:] or QUERIES
    for q in qs:
        try:
            print(run(q), flush=True)
        except Exception as ex:  # network hiccup
            print(f"### {q}  ERROR {ex}", flush=True)
        time.sleep(3.5)

"""Hostile audit A, item 8: literature queries (arXiv API, OpenAlex). Prints hit lists; read manually."""
import json
import re
import time
import urllib.parse
import urllib.request

ARXIV = [
    'abs:"extremal dilatation" AND abs:argument',
    'abs:"extremal dilatation" AND abs:sector',
    'abs:"Hamilton sequence" AND abs:sector',
    'abs:"angular distribution" AND abs:mass',
    'abs:Bergman AND abs:"inverse image" AND abs:sector',
    'abs:"Bergman space" AND abs:"real part" AND abs:"sharp constant"',
    'abs:"Bergman projection" AND abs:"L^1" AND abs:norm',
    'abs:"Bergman" AND abs:"conjugate function" AND abs:constant',
    'abs:"Riesz" AND abs:"Bergman space" AND abs:"harmonic conjugate"',
    'abs:"Teichmuller" AND abs:"Bergman" AND abs:"real part"',
]

OPENALEX = [
    "extremal dilatation argument sector Bergman constant",
    "Ortel Smith conjecture extremal dilatation dense arguments",
    "angular distribution of mass Bergman functions non-univalent",
    "real part Bergman space L1 norm constant Hardy Littlewood conjugate",
    "norm of weighted Bergman projection on L1",
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "audit-script/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def arxiv(q):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": 30})
    t = get(url)
    tot = re.search(r"<opensearch:totalResults>(\d+)", t)
    print(f"--- arXiv: {q}   (total {tot.group(1) if tot else '?'})")
    for e in t.split("<entry>")[1:]:
        ti = " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split())
        pid = re.search(r"<id>(.*?)</id>", e).group(1).split("/abs/")[-1]
        pub = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
        print(f"  {pub} {pid} | {ti[:130]}")


def openalex(q):
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
        {"search": q, "per-page": 15, "select": "display_name,publication_year,doi,cited_by_count"})
    d = json.loads(get(url))
    print(f"--- OpenAlex search: {q}   (count {d['meta']['count']})")
    for w in d["results"]:
        print(f"  {w['publication_year']} | {w['display_name'][:120]} | {w.get('doi')} | cited {w['cited_by_count']}")


def main():
    for q in ARXIV:
        try:
            arxiv(q)
        except Exception as ex:  # network hiccup
            print("  error", ex)
        time.sleep(3)
    for q in OPENALEX:
        try:
            openalex(q)
        except Exception as ex:
            print("  error", ex)
        time.sleep(1)


if __name__ == "__main__":
    main()

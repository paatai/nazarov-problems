"""Literature screen for the audit (OpenAlex API, single-threaded, network only).

For each key paper: resolve the OpenAlex id, then list citing works whose title/abstract match keywords that a lower bound on
G(M) (gradient growth for critical SQG) would have to use.  Prints counts and titles; the audit reads the titles/abstracts by hand.
Usage: python3 lit_search.py > lit_search_out.txt
"""
import json
import time
import urllib.parse
import urllib.request

API = "https://api.openalex.org/works"


def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # network hiccup: back off and retry
            err = e
            time.sleep(2 ** (attempt + 1))
    raise err


def find(title):
    url = API + "?" + urllib.parse.urlencode({"search": title, "per-page": "5",
                                               "select": "id,title,publication_year,cited_by_count,doi"})
    return get(url)["results"]


def citing(wid, search=None, per=50):
    params = {"filter": "cites:" + wid, "per-page": str(per), "select": "id,title,publication_year,doi"}
    if search:
        params["search"] = search
    d = get(API + "?" + urllib.parse.urlencode(params))
    return d["meta"]["count"], d["results"]


PAPERS = {
    "KNV 2007": "Global well-posedness for the critical 2D dissipative quasi-geostrophic equation",
    "Choi 2023": "Global well-posedness of slightly supercritical SQG equations and gradient estimate",
    "DEJ 2024": "Twisting in Hamiltonian flows and perfect fluids",
    "Constantin-Vicol 2012": "Nonlinear maximum principles for dissipative linear nonlocal operators and applications",
}
KEYWORDS = ["gradient growth", "lower bound", "Lipschitz", "double exponential", "norm inflation",
            "vanishing viscosity", "small scale", "sharp"]

if __name__ == "__main__":
    for name, title in PAPERS.items():
        res = find(title)
        if not res:
            print("### %s: not found" % name)
            continue
        w = res[0]
        wid = w["id"].rsplit("/", 1)[-1]
        print("### %s -> %s | %s | %s | cited_by %s" % (name, wid, w["publication_year"], w["title"], w["cited_by_count"]))
        n_all, _ = citing(wid, per=1)
        print("    all citing works: %d" % n_all)
        for kw in KEYWORDS:
            n, rs = citing(wid, kw)
            print("  -- search '%s': %d" % (kw, n))
            for r in rs:
                print("     %s | %s | %s" % (r["publication_year"], r["title"], r["doi"]))
        print(flush=True)

"""Resolve every DOI of the bibliography of main.tex through the Crossref API and print the metadata.

Single-threaded; prints title, authors, container, volume, issue, pages, year for comparison with the bibliography.
"""
import json
import re
import sys
import time
import urllib.request

TEX = sys.argv[1] if len(sys.argv) > 1 else "main.tex"


def crossref(doi):
    url = "https://api.crossref.org/works/" + doi
    req = urllib.request.Request(url, headers={"User-Agent": "audit-script (mailto:none)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["message"]


def main():
    src = open(TEX, encoding="utf-8").read()
    bib = src[src.index("\\begin{thebibliography}"):]
    items = re.split(r"\\bibitem", bib)[1:]
    for it in items:
        key = re.search(r"\{([^}]*)\}", it[it.index("]") + 1:] if it.startswith("[") else it).group(1)
        dois = re.findall(r"\\doi\{([^}]*)\}", it)
        if not dois:
            print(f"[{key}] no DOI")
            continue
        for d in dois:
            try:
                m = crossref(d)
            except Exception as e:  # noqa: BLE001
                print(f"[{key}] DOI {d}: ERROR {e}")
                continue
            au = "; ".join(f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get("author", []))
            ed = "; ".join(f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get("editor", []))
            yr = (m.get("published-print") or m.get("published") or m.get("issued") or {}).get("date-parts", [[None]])[0]
            yo = (m.get("published-online") or {}).get("date-parts", [[None]])[0]
            print(f"[{key}] DOI {d}")
            print(f"    title:     {m.get('title')}")
            print(f"    authors:   {au}  editors: {ed}")
            print(f"    container: {m.get('container-title')}  vol {m.get('volume')} issue {m.get('issue')} pages {m.get('page')}")
            print(f"    print/issued: {yr}  online: {yo}  type: {m.get('type')}")
            time.sleep(1)


if __name__ == "__main__":
    main()

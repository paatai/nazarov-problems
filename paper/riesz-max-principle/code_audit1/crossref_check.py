"""Fetch Crossref metadata for every DOI in the bibliography of main.tex (audit 1).
Single-threaded; prints authors, title, container, volume, issue, pages, year."""
import json
import re
import urllib.request

TEX = "/workspace/paper/riesz-max-principle/main.tex"
src = open(TEX).read()
bib = src[src.index("\\begin{thebibliography}"):]
items = re.split(r"\\bibitem", bib)[1:]
for it in items:
    key = re.search(r"\{([^}]*)\}", it[it.index("]") + 1:]).group(1)
    m = re.search(r"doi\.org/([^}\s]+)\}", it)
    if not m:
        print(key, "NO DOI")
        continue
    doi = m.group(1)
    try:
        req = urllib.request.Request("https://api.crossref.org/works/" + doi,
                                     headers={"User-Agent": "audit-script"})
        d = json.load(urllib.request.urlopen(req, timeout=60))["message"]
    except Exception as e:  # noqa: BLE001
        print(key, doi, "ERROR", e)
        continue
    auth = "; ".join((a.get("given", "") + " " + a.get("family", "")).strip()
                     for a in d.get("author", []))
    yr = (d.get("published-print") or d.get("published-online") or d.get("issued"))["date-parts"][0]
    print(f"[{key}] doi={doi}")
    print("   authors:", auth)
    print("   title:", d.get("title"))
    print("   container:", d.get("container-title"), "| series/vol:", d.get("volume"),
          "| issue:", d.get("issue"), "| pages:", d.get("page"), "| year:", yr)
    if d.get("ISBN"):
        print("   ISBN:", d.get("ISBN"))

"""Novelty check helper: list works citing Nazarov-Shapiro (2007) on OpenAlex, and the reference list of the 2023 LMMN paper.

Single-threaded; evidence for the literature section of AUDIT_paper_2.md only.
"""
import json
import time
import urllib.parse
import urllib.request


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "audit-script (mailto:none)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)


def show_work(w):
    loc = w.get("primary_location") or {}
    src = (loc.get("source") or {}).get("display_name")
    au = ", ".join(a["author"]["display_name"] for a in w.get("authorships", [])[:4])
    return f"{w.get('publication_year')} | {w.get('display_name')} | {au} | {src} | {w.get('doi')}"


def main():
    ns = get("https://api.openalex.org/works/doi:10.1080/17476930601065342")
    wid = ns["id"].rsplit("/", 1)[1]
    print("NS OpenAlex id", wid, "cited_by_count", ns.get("cited_by_count"))
    cursor = "*"
    n = 0
    while cursor:
        url = (
            "https://api.openalex.org/works?filter=cites:" + wid + "&per-page=50&cursor=" + urllib.parse.quote(cursor)
        )
        d = get(url)
        for w in d["results"]:
            n += 1
            print(f"  [{n}] " + show_work(w))
        cursor = d["meta"].get("next_cursor")
        if not d["results"]:
            break
        time.sleep(1)
    print()
    lm = get("https://api.openalex.org/works/doi:10.1080/17476933.2023.2196417")
    print("LMMN referenced works:", len(lm.get("referenced_works", [])))
    for r in lm.get("referenced_works", []):
        w = get("https://api.openalex.org/works/" + r.rsplit("/", 1)[1])
        print("  - " + show_work(w))
        time.sleep(0.3)


if __name__ == "__main__":
    main()

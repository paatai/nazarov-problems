"""Hostile audit C: OpenAlex citing works of the key papers (ids found by lit_openalex.py). Output: lit_openalex2.txt."""
import json, time, urllib.request, urllib.parse

BASE = "https://api.openalex.org/works"


def get(params):
    url = BASE + "?" + urllib.parse.urlencode(params)
    for k in range(4):
        try:
            with urllib.request.urlopen(url, timeout=40) as r:
                return json.load(r)
        except Exception:
            time.sleep(4 * 2 ** k)
    return {"results": []}


def short(w):
    v = (w.get("primary_location") or {}).get("source") or {}
    return "%s | %s | %s | %s" % (w.get("publication_year"), (w.get("display_name") or "")[:160], v.get("display_name"),
                                  w.get("id", "").split("/")[-1])


targets = {
    "JS survey 2024": "W4399577380",
    "JKS Math Ann": "W4385636233",
    "JKS arXiv": "W4353007195",
    "JKSW JFAA 2025": "W4409415142",
    "Hudson-Leckband 1992": "W2019617219",
    "Remarks on the Inverse Littlewood Conjecture (2026)": "W7163079811",
    "Curved Ingham (2026)": "W7137927626",
    "Collection of trig inequalities (2025)": "W4415128925",
    "MPS 1981": "W2326363311",
}

if __name__ == "__main__":
    out = open("lit_openalex2.txt", "w")
    for name, wid in targets.items():
        allw = []
        page = 1
        while True:
            d = get({"filter": "cites:%s" % wid, "per-page": 200, "page": page,
                     "select": "id,display_name,publication_year,primary_location"})
            allw += d.get("results", [])
            if len(d.get("results", [])) < 200:
                break
            page += 1
            time.sleep(1)
        allw.sort(key=lambda w: -(w.get("publication_year") or 0))
        out.write("## works citing %s (%s): %d\n" % (name, wid, len(allw)))
        for w in allw:
            out.write("   %s\n" % short(w))
        out.flush()
    out.close()

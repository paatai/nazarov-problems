"""Small OpenAlex helper for the literature check (prints id, year, title, venue)."""
import sys, json, urllib.request, urllib.parse

def get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)

def show(d, n=50):
    print("count:", d["meta"]["count"])
    for w in d["results"][:n]:
        venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        print(w["id"].split("/")[-1], w.get("publication_year"), "|", (w.get("display_name") or "")[:140], "|", venue)

mode = sys.argv[1]
arg = sys.argv[2]
sel = "id,display_name,publication_year,primary_location"
if mode == "search":
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"search": arg, "per-page": 50, "select": sel})
elif mode == "title":
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"filter": "title.search:" + arg, "per-page": 50, "select": sel})
elif mode == "cites":
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"filter": "cites:" + arg, "per-page": 100, "select": sel})
elif mode == "abstract":
    w = get("https://api.openalex.org/works/" + arg)
    inv = w.get("abstract_inverted_index") or {}
    pos = sorted((p, t) for t, ps in inv.items() for p in ps)
    print(w["display_name"], w.get("publication_year"))
    print(" ".join(t for _, t in pos))
    sys.exit()
show(get(url))

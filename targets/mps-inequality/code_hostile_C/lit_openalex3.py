"""Hostile audit C: abstracts of the candidate works that might overlap Theorems G/H (OpenAlex abstract_inverted_index).
Output: lit_openalex3.txt."""
import json, time, urllib.request, urllib.parse

ids = ["W7248755873", "W7242444073", "W7137927626", "W2265465104", "W7152669977", "W7151855660", "W7171451281",
       "W7220668251", "W7163079811", "W7214107533", "W7248742594", "W4409415142"]


def get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(url, timeout=40) as r:
                return json.load(r)
        except Exception:
            time.sleep(4 * 2 ** k)
    return {}


def abstract(inv):
    if not inv:
        return "(no abstract)"
    pos = {}
    for w, ps in inv.items():
        for p in ps:
            pos[p] = w
    return " ".join(pos[k] for k in sorted(pos))


if __name__ == "__main__":
    out = open("lit_openalex3.txt", "w")
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
        {"filter": "openalex:" + "|".join(ids), "per-page": 50,
         "select": "id,display_name,publication_year,primary_location,abstract_inverted_index,authorships,ids"})
    d = get(url)
    for w in d.get("results", []):
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        au = ", ".join(a["author"]["display_name"] for a in (w.get("authorships") or [])[:6])
        out.write("## %s | %s | %s | %s | %s\n   ids: %s\n   %s\n\n" % (
            w["id"].split("/")[-1], w.get("publication_year"), w.get("display_name"), src, au, w.get("ids"),
            abstract(w.get("abstract_inverted_index"))[:2500]))
    out.close()

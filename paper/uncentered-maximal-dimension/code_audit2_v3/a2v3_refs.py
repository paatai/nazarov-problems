"""Audit 2, version 3: bibliographic metadata for the works named in the credits of main.tex
(Melas, Aldaz, Grafakos-Kinnunen; the OpenAlex ids are those of audit_hostile_C.md, section 6) and for
the existing bibitems cited in the new version-3 sentences. Queries OpenAlex (metadata and abstract),
Crossref and zbMATH Open; prints the fields needed for a bibitem. Network access is required.
Usage: python3 a2v3_refs.py > a2v3_refs_out.txt"""
import json
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "paper-audit/1.0 (mailto:none)"}


def get(url):
    err = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # network hiccup: retry with backoff
            err = e
            time.sleep(2 ** attempt)
    raise RuntimeError(f"{url}: {err}")


def openalex(wid):
    w = get(f"https://api.openalex.org/works/{wid}")
    b = w.get("biblio", {})
    src = (w.get("primary_location") or {}).get("source") or {}
    inv = w.get("abstract_inverted_index") or {}
    pos = {i: word for word, idx in inv.items() for i in idx}
    return {
        "id": wid,
        "title": w.get("title"),
        "authors": [a["author"]["display_name"] for a in w.get("authorships", [])],
        "year": w.get("publication_year"),
        "venue": src.get("display_name"),
        "volume": b.get("volume"), "issue": b.get("issue"),
        "pages": f"{b.get('first_page')}-{b.get('last_page')}",
        "doi": w.get("doi"),
        "cited_by_count": w.get("cited_by_count"),
        "abstract": " ".join(pos[i] for i in sorted(pos)) or None,
    }


def crossref(doi):
    m = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))["message"]
    issued = m.get("issued", {}).get("date-parts", [[None]])[0]
    return {
        "doi": doi,
        "title": (m.get("title") or [None])[0],
        "authors": [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get("author", [])],
        "container": (m.get("container-title") or [None])[0],
        "volume": m.get("volume"), "issue": m.get("issue"), "page": m.get("page"),
        "issued": issued,
        "published-print": (m.get("published-print") or {}).get("date-parts"),
    }


def zbmath(an):
    q = urllib.parse.quote(f"an:{an}")
    d = get(f"https://api.zbmath.org/v1/document/_search?search_string={q}&page=0&results_per_page=1")
    r = d["result"][0]
    return {
        "zbl": r.get("identifier"),
        "title": (r.get("title") or {}).get("title"),
        "authors": [a.get("name") for a in (r.get("contributors") or {}).get("authors", [])],
        "source": (r.get("source") or {}).get("source"),
    }


NAMED = [  # (OpenAlex id from audit_hostile_C.md, zbMATH accession number)
    ("W2350437989", "1055.42013"),  # Melas
    ("W2099451168", "1230.42025"),  # Aldaz
    ("W2060369791", "0918.42010"),  # Grafakos-Kinnunen
]
EXISTING_DOIS = [
    "10.1093/imrn/rnw106",            # IJN
    "10.1007/s11854-010-0032-1",      # Lerner 2010
    "10.1007/s12220-019-00301-4",     # Zbarsky
]

if __name__ == "__main__":
    print("== works named in the credits (OpenAlex ids from audit_hostile_C.md)")
    for wid, an in NAMED:
        oa = openalex(wid)
        print(json.dumps(oa, ensure_ascii=False))
        if oa["doi"]:
            doi = oa["doi"].replace("https://doi.org/", "")
            print("   crossref:", json.dumps(crossref(doi), ensure_ascii=False))
        try:
            print("   zbmath:", json.dumps(zbmath(an), ensure_ascii=False))
        except Exception as e:
            print("   zbmath lookup failed:", e)
    print("== existing bibitems used in new sentences (Crossref)")
    for doi in EXISTING_DOIS:
        try:
            print(json.dumps(crossref(doi), ensure_ascii=False))
        except Exception as e:
            print(doi, "lookup failed:", e)
    sys.stdout.flush()

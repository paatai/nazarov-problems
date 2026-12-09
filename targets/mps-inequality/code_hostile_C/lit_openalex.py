"""Hostile audit C: OpenAlex novelty search. Step 1: locate the key works; step 2: list every citing work (title, year, venue).
Output: lit_openalex.txt. Few requests (shared free budget)."""
import json, sys, time, urllib.request, urllib.parse

BASE = "https://api.openalex.org/works"


def get(params):
    url = BASE + "?" + urllib.parse.urlencode(params)
    for k in range(4):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            time.sleep(4 * 2 ** k)
    return {"results": [], "error": url}


def short(w):
    v = (w.get("primary_location") or {}).get("source") or {}
    return "%s | %s | %s | %s" % (w.get("publication_year"), (w.get("display_name") or "")[:150], v.get("display_name"),
                                  w.get("id", "").split("/")[-1])


queries = {
    "Nazarov95": "On a proof of the Littlewood conjecture by McGehee, Pigno and Smith",
    "MPS81": "Hardy's inequality and the L1 norm of exponential sums",
    "Konyagin81": "On the Littlewood problem Konyagin",
    "JKS": "The Littlewood problem and non-harmonic Fourier series",
    "JKSW": "On L1-norms for non-harmonic trigonometric polynomials with sparse frequencies",
    "JS": "From Ingham to Nazarov's inequality: a survey on some trigonometric inequalities",
    "HL92": "Hardy's inequality and fractal measures",
    "Nazarov93": "Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type",
}

if __name__ == "__main__":
    out = open("lit_openalex.txt", "w")
    ids = {}
    for key, q in queries.items():
        d = get({"search": q, "per-page": 5, "select": "id,display_name,publication_year,cited_by_count,primary_location"})
        out.write("## search %s: %s\n" % (key, q))
        for w in d.get("results", []):
            out.write("   %s | cited_by=%s\n" % (short(w), w.get("cited_by_count")))
        out.flush()
        time.sleep(1)
    out.close()

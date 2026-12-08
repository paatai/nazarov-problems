"""Compare the bibliography of main.tex with Crossref metadata (title, authors, venue, volume, issue, pages, year)."""
import json
import sys
import urllib.request

ITEMS = {
    "Er": ("10.1088/0951-7715/20/5/005", "On the arithmetic sums of Cantor sets", "Nonlinearity", "20", "5", "1145-1161", 2007),
    "Fa": ("10.1090/S0002-9939-1989-0969315-8", "Dimensions and measures of quasi self-similar sets", "Proc. Amer. Math. Soc.", "106", "2", "543-554", 1989),
    "Ma04": ("10.5565/PUBLMAT_48104_01", "Hausdorff dimension, projections, and the Fourier transform", "Publ. Mat.", "48", "1", "3-48", 2004),
    "NPS": ("10.1007/s11856-011-0164-8", "Convolutions of Cantor measures without resonance", "Israel J. Math.", "187", "1", "93-116", 2012),
    "Or": ("10.1088/0951-7715/26/11/2929", "On the packing measure of self-similar sets", "Nonlinearity", "26", "11", "2929-2934", 2013),
    "PS": ("10.1017/S0143385708000369", "Resonance between Cantor sets", "Ergodic Theory Dynam. Systems", "29", "1", "201-221", 2009),
    "PSS": ("10.1007/BF02773577", "Self-similar sets of zero Hausdorff measure and positive packing measure", "Israel J. Math.", "117", "1", "353-379", 2000),
    "PSo": ("10.1090/S0002-9947-98-02292-2", "Self-similar measures and intersections of Cantor sets", "Trans. Amer. Math. Soc.", "350", "10", "4065-4087", 1998),
    "TT": ("10.1090/S0002-9947-1985-0776398-8", "Packing measure, and its evaluation for a Brownian path", "Trans. Amer. Math. Soc.", "288", "2", "679-699", 1985),
}


def fetch(doi):
    req = urllib.request.Request("https://api.crossref.org/works/" + doi, headers={"User-Agent": "bibliography-check/1.0"})
    with urllib.request.urlopen(req, timeout=60) as f:
        return json.load(f)["message"]


def main():
    for key, (doi, title, venue, vol, issue, pages, year) in ITEMS.items():
        try:
            m = fetch(doi)
        except Exception as e:  # noqa: BLE001
            print(f"[{key}] {doi}: FETCH FAILED {e}")
            continue
        ctitle = " ".join(m.get("title", [""]))
        authors = ", ".join(f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get("author", []))
        cvenue = "; ".join(m.get("container-title", []))
        cyear = (m.get("issued", {}).get("date-parts", [[None]])[0] or [None])[0]
        cpages = m.get("page", "").replace("\u2013", "-")
        print(f"[{key}] {doi}")
        print(f"    paper:    {title} | {venue} {vol}({issue}) {pages}, {year}")
        print(f"    crossref: {ctitle} | {cvenue} {m.get('volume')}({m.get('issue')}) {cpages}, {cyear} | {authors}")
        ok = (str(m.get("volume")) == vol and str(m.get("issue")) == issue and cpages == pages and cyear == year)
        print(f"    volume/issue/pages/year match: {ok}")


if __name__ == "__main__":
    sys.exit(main())

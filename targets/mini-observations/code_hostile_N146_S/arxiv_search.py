"""arXiv API searches for the novelty part of the Theorem S audit (abstract/title fields; XML parsed with ElementTree)."""
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

NS = {"a": "http://www.w3.org/2005/Atom"}
QUERIES = [
    'abs:"local Remez"',
    'abs:"Remez" AND abs:"logarithmic potential"',
    'abs:"Remez" AND abs:"subharmonic"',
    'abs:"Remez" AND abs:"incomplete polynomials"',
    'abs:"sublevel" AND abs:"incomplete polynomials"',
    'abs:"sublevel" AND abs:"logarithmic potential"',
    'abs:"sublevel" AND abs:"subharmonic" AND abs:"interval"',
    'abs:"level sets" AND abs:"logarithmic potentials"',
    'abs:"small values" AND abs:"polynomials" AND abs:"interval" AND abs:"measure"',
    'abs:"two-constant" AND abs:"capacity" AND abs:"Lebesgue measure"',
    'abs:"two constants theorem" AND abs:"polynomials"',
    'abs:"Bernstein-Walsh" AND abs:"Remez"',
    'abs:"Remez" AND abs:"square root" AND abs:"endpoint"',
    'abs:"distribution function" AND abs:"logarithmic potential"',
    'abs:"spreading lemma"',
    'abs:"Borichev" AND abs:"Sodin"',
    'abs:"Bernstein quasianalytic"',
    'abs:"Remez inequality" AND abs:"sharp" AND abs:"small sets"',
    'abs:"measure of the set where" AND abs:"polynomial" AND abs:"small"',
    'abs:"Remez" AND abs:"lemniscate" AND abs:"measure"',
]


def run(q, maxr=50):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": 0, "max_results": maxr, "sortBy": "submittedDate", "sortOrder": "descending"})
    with urllib.request.urlopen(url, timeout=60) as r:
        root = ET.fromstring(r.read())
    total = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults").text
    out = []
    for e in root.findall("a:entry", NS):
        aid = e.find("a:id", NS).text.rsplit("/", 1)[-1]
        title = " ".join(e.find("a:title", NS).text.split())
        pub = e.find("a:published", NS).text[:10]
        out.append((aid, pub, title))
    return total, out


if __name__ == "__main__":
    for q in QUERIES:
        try:
            total, res = run(q)
        except Exception as ex:  # network hiccup: retry once
            time.sleep(5)
            total, res = run(q)
        print(f"== {q}   [total {total}]")
        for aid, pub, title in res:
            print(f"   {aid}  {pub}  {title[:130]}")
        time.sleep(3.5)

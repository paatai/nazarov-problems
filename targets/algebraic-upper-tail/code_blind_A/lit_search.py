"""arXiv API searches for the novelty check P6 (blind reconstruction A, algebraic-upper-tail).

Raw output goes to /tmp only (OUT below); prints a compact listing (id, date, title) per query.
Run: nice -n 10 python3 lit_search.py
"""
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

OUT = "/tmp/aut_blindA_7q/arxiv"
QUERIES = [
    'abs:"real algebraic" AND abs:nodal AND abs:concentration',
    'abs:"real algebraic" AND abs:"large deviation"',
    'abs:"real algebraic" AND abs:components AND abs:deviation',
    'abs:"real algebraic" AND abs:"upper tail"',
    'abs:"real zeros" AND abs:"real algebraic curve"',
    'abs:"real zeros" AND abs:"Riemann surface" AND abs:random',
    'abs:"random real sections"',
    'abs:"real sections" AND abs:concentration AND abs:random',
    'abs:"Betti numbers" AND abs:"random real" AND abs:deviation',
    'abs:"Betti numbers" AND abs:"random real" AND abs:exponential',
    'abs:rarefaction AND abs:real',
    'abs:"exponential concentration" AND abs:nodal',
    'abs:"upper tail" AND abs:nodal',
    'abs:"nodal components" AND abs:concentration',
    'abs:"Bergman kernel" AND abs:"real zeros" AND abs:concentration',
    'abs:"real projective manifold" AND abs:random',
    'abs:Kostlan AND abs:concentration',
    'abs:"number of real roots" AND abs:"exponential"',
    'au:Ancona AND abs:random',
    'au:Letendre AND abs:random',
    'au:Gayet AND au:Welschinger',
    'abs:"random real algebraic" AND abs:hypersurfaces AND abs:probability',
]


def run(q, i):
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": 0, "max_results": 60,
         "sortBy": "submittedDate", "sortOrder": "descending"})
    with urllib.request.urlopen(url, timeout=60) as r:
        data = r.read()
    with open(f"{OUT}_{i:02d}.xml", "wb") as f:
        f.write(data)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(data)
    rows = []
    for e in root.findall("a:entry", ns):
        aid = e.find("a:id", ns).text.rsplit("/", 1)[-1]
        date = e.find("a:published", ns).text[:10]
        title = " ".join(e.find("a:title", ns).text.split())
        rows.append(f"  {aid} {date} {title}")
    return rows


if __name__ == "__main__":
    for i, q in enumerate(QUERIES):
        try:
            rows = run(q, i)
        except Exception as exc:  # network hiccups are reported, not hidden
            rows = [f"  ERROR {exc!r}"]
        print(f"[{i:02d}] {q}  ({len(rows)} hits)")
        print("\n".join(rows))
        time.sleep(3.5)

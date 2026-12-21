"""Second pass of arXiv searches for P6, plus abstracts of the closest hits (raw output in /tmp only).
Run: nice -n 10 python3 lit_search2.py
"""
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

OUT = "/tmp/aut_blindA_7q/arxiv2"
NS = {"a": "http://www.w3.org/2005/Atom"}
QUERIES = [
    'abs:"real algebraic" AND abs:Betti AND abs:probability',
    'au:Ancona AND abs:rarefaction',
    'abs:"real Riemann surface" AND abs:zeros',
    'abs:"real zeros" AND abs:"line bundle"',
    'abs:"line bundle" AND abs:random AND abs:concentration AND abs:real',
    'abs:"connected components" AND abs:"real algebraic" AND abs:random',
    'abs:"large deviations" AND abs:"real zeros"',
    'abs:"real roots" AND abs:concentration AND abs:polynomials',
    'abs:"nodal" AND abs:"real algebraic" AND abs:tail',
    'abs:"random real algebraic" AND abs:components',
    'abs:"Bergman kernel" AND abs:"nodal" AND abs:components',
    'abs:"Kostlan" AND abs:"upper tail"',
]
ABSTRACTS = ["1806.10481", "2501.10226", "1911.12182", "2009.11951", "1005.3228", "2303.11924"]


def fetch(params):
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


if __name__ == "__main__":
    for i, q in enumerate(QUERIES):
        try:
            data = fetch({"search_query": q, "start": 0, "max_results": 60,
                          "sortBy": "submittedDate", "sortOrder": "descending"})
            open(f"{OUT}_{i:02d}.xml", "wb").write(data)
            root = ET.fromstring(data)
            rows = []
            for e in root.findall("a:entry", NS):
                aid = e.find("a:id", NS).text.rsplit("/", 1)[-1]
                date = e.find("a:published", NS).text[:10]
                title = " ".join(e.find("a:title", NS).text.split())
                rows.append(f"  {aid} {date} {title}")
        except Exception as exc:
            rows = [f"  ERROR {exc!r}"]
        print(f"[{i:02d}] {q}  ({len(rows)} hits)")
        print("\n".join(rows))
        time.sleep(3.5)
    try:
        data = fetch({"id_list": ",".join(ABSTRACTS), "max_results": len(ABSTRACTS)})
        open(f"{OUT}_abstracts.xml", "wb").write(data)
        root = ET.fromstring(data)
        for e in root.findall("a:entry", NS):
            aid = e.find("a:id", NS).text.rsplit("/", 1)[-1]
            title = " ".join(e.find("a:title", NS).text.split())
            summ = " ".join(e.find("a:summary", NS).text.split())
            print(f"\n== {aid} {title}\n{summ}")
    except Exception as exc:
        print("ERROR abstracts", repr(exc))

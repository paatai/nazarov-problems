"""P6 literature search: arXiv API (https) and OpenAlex; raw results go to /tmp/p6 only.

Usage: nice -n 10 python3 -B p6_search.py
Prints, for each query, the number of hits and the id, year and title of each hit.
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

OUT = "/tmp/p6"
ATOM = "{http://www.w3.org/2005/Atom}"

ARXIV_QUERIES = [
    'abs:"connected components" AND abs:variance AND abs:"real algebraic"',
    'abs:"Betti numbers" AND abs:variance AND abs:"real algebraic"',
    'abs:"Betti numbers" AND abs:variance AND abs:random AND abs:hypersurfaces',
    'abs:"nodal domains" AND abs:variance AND abs:Kostlan',
    'abs:Kostlan AND abs:variance',
    'abs:"connected components" AND abs:variance AND abs:"Gaussian field"',
    'abs:"number of connected components" AND abs:variance',
    'abs:"Bargmann-Fock" AND abs:variance AND abs:components',
    'abs:"nodal set" AND abs:variance AND abs:components AND abs:"central limit"',
    'abs:"random real algebraic" AND abs:variance',
    'abs:"real algebraic" AND abs:"Bergman kernel" AND abs:variance',
    'abs:"real zeros" AND abs:variance AND abs:"real algebraic curve"',
    'abs:"Betti numbers" AND abs:"random real algebraic"',
    'abs:"nodal components" AND abs:variance',
    'au:Gayet AND au:Welschinger',
    'au:Letendre',
    'au:Ancona AND abs:variance',
    'au:McAuley',
    'au:Beliaev AND au:Muirhead',
    'abs:"Nazarov-Sodin" AND abs:variance',
    'abs:"number of nodal domains" AND abs:variance',
    'abs:"topology of random" AND abs:variance AND abs:"real algebraic"',
]

ARXIV_QUERIES_2 = [  # second round: author names disambiguated, sharper phrases
    'au:Letendre_T',
    'au:McAuley_M',
    'au:Ancona_M',
    'au:Gass_L',
    'au:Stecconi_M',
    'au:Muirhead_S',
    'au:Rivera_A AND abs:Gaussian',
    'au:Sodin_M AND abs:nodal',
    'au:Wigman AND abs:components',
    'abs:Kostlan AND abs:components',
    'abs:Kostlan AND abs:Betti',
    'abs:"real algebraic" AND abs:components AND abs:"central limit"',
    'abs:"Betti numbers" AND abs:fluctuations',
    'abs:"Betti numbers" AND abs:"central limit theorem" AND abs:Gaussian',
    'abs:"excursion sets" AND abs:variance AND abs:sphere',
    'abs:"spherical harmonics" AND abs:"nodal domains" AND abs:variance',
    'abs:"random algebraic" AND abs:components AND abs:variance',
    'abs:"nodal" AND abs:"variance" AND abs:"Betti"',
]

OPENALEX_QUERIES = [
    "variance number of connected components random real algebraic hypersurfaces",
    "variance Betti numbers random real algebraic submanifolds",
    "variance nodal components Kostlan polynomials",
    "fluctuations number of nodal components Gaussian fields variance asymptotics",
]


def fetch(url, path):
    for k in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                data = r.read()
            with open(path, "wb") as f:
                f.write(data)
            return data
        except Exception as e:  # network hiccup: back off
            print("  retry", k, e)
            time.sleep(4 * 2 ** k)
    return b""


def arxiv(i, q):
    url = ("https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(q)
           + "&start=0&max_results=60&sortBy=submittedDate&sortOrder=descending")
    data = fetch(url, os.path.join(OUT, f"arxiv_{i:02d}.xml"))
    time.sleep(3)
    if not data:
        print(f"[arXiv {i}] {q}: FETCH FAILED")
        return
    root = ET.fromstring(data)
    entries = root.findall(ATOM + "entry")
    print(f"[arXiv {i}] {q}: {len(entries)} hits")
    for e in entries:
        aid = e.find(ATOM + "id").text.rsplit("/", 1)[-1]
        year = e.find(ATOM + "published").text[:4]
        title = re.sub(r"\s+", " ", e.find(ATOM + "title").text).strip()
        authors = ", ".join(a.find(ATOM + "name").text for a in e.findall(ATOM + "author"))
        print(f"   {aid} ({year}) {title} -- {authors}")


def openalex(i, q):
    url = ("https://api.openalex.org/works?search=" + urllib.parse.quote(q)
           + "&per-page=25&select=id,doi,title,publication_year,authorships")
    data = fetch(url, os.path.join(OUT, f"openalex_{i:02d}.json"))
    time.sleep(1)
    if not data:
        print(f"[OpenAlex {i}] {q}: FETCH FAILED")
        return
    res = json.loads(data).get("results", [])
    print(f"[OpenAlex {i}] {q}: {len(res)} hits (top 25 by relevance)")
    for w in res:
        names = ", ".join(a["author"]["display_name"] for a in w.get("authorships", [])[:4])
        print(f"   ({w.get('publication_year')}) {w.get('title')} -- {names} [{w.get('doi')}]")


if __name__ == "__main__":
    import sys
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:] == ["2"]:
        for i, q in enumerate(ARXIV_QUERIES_2):
            arxiv(100 + i, q)
    else:
        for i, q in enumerate(ARXIV_QUERIES):
            arxiv(i, q)
        for i, q in enumerate(OPENALEX_QUERIES):
            openalex(i, q)

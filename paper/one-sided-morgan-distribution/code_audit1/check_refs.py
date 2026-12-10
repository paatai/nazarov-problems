"""Resolve the bibliography of main.tex against the DOI registry and the arXiv listing.

For every DOI printed in main.tex: title, container, volume, issue, pages, year
as registered.  For every arXiv identifier: title and authors as registered.
For the entries printed without a DOI: a bibliographic query to the DOI registry, so that
a missing DOI can be reported.  Network access is required; run from this folder
with standard output redirected to check_refs_output.txt.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

TEX = "../main.tex"
UA = {"User-Agent": "paper-audit-reference-check/1.0"}


def get(url, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except Exception as e:  # network hiccup: back off and retry
            if k == tries - 1:
                raise
            time.sleep(4 * 2 ** k)


def registry_doi(doi):
    d = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
    year = (d.get("issued", {}).get("date-parts") or [[None]])[0][0]
    auth = ", ".join((a.get("given", "") + " " + a.get("family", "")).strip()
                     for a in d.get("author", []) or d.get("editor", []))
    return dict(title=" / ".join(d.get("title", [])),
                container=" / ".join(d.get("container-title", [])),
                volume=d.get("volume"), issue=d.get("issue"), page=d.get("page"),
                year=year, authors=auth, type=d.get("type"))


def registry_query(text):
    q = urllib.parse.urlencode({"query.bibliographic": text, "rows": 3})
    items = json.loads(get("https://api.crossref.org/works?" + q))["message"]["items"]
    out = []
    for d in items:
        year = (d.get("issued", {}).get("date-parts") or [[None]])[0][0]
        out.append((d.get("DOI"), " / ".join(d.get("title", [])),
                    " / ".join(d.get("container-title", [])), d.get("volume"),
                    d.get("page"), year))
    return out


def arxiv(ident):
    xml = get("https://export.arxiv.org/api/query?id_list=" + ident)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(xml)
    e = root.find("a:entry", ns)
    title = " ".join(e.find("a:title", ns).text.split())
    authors = ", ".join(a.find("a:name", ns).text for a in e.findall("a:author", ns))
    published = e.find("a:published", ns).text[:10]
    return dict(title=title, authors=authors, published=published)


def main():
    tex = open(TEX, encoding="utf-8").read()
    bib = tex[tex.index("\\begin{thebibliography}"):tex.index("\\end{thebibliography}")]
    entries = re.split(r"\\bibitem\[[^\]]*\]\{([^}]*)\}", bib)[1:]
    entries = dict(zip(entries[0::2], [" ".join(s.split()) for s in entries[1::2]]))

    print("Bibliography entries in main.tex:", len(entries))
    for key, text in entries.items():
        print("\n[%s] %s" % (key, text[:300]))
        dois = sorted(set(re.findall(r"doi\.org/([^}\s]+)\}", text)))
        arx = sorted(set(re.findall(r"arxiv\.org/abs/([0-9.]+)\}", text)))
        for doi in dois:
            try:
                print("   DOI %s -> %s" % (doi, registry_doi(doi)))
            except Exception as ex:
                print("   DOI %s -> FAILED (%s)" % (doi, ex))
        for a in arx:
            try:
                print("   arXiv %s -> %s" % (a, arxiv(a)))
            except Exception as ex:
                print("   arXiv %s -> FAILED (%s)" % (a, ex))
            time.sleep(3)
        if not dois and not arx and key not in ("SOS",):
            plain = re.sub(r"\\[a-zA-Z]+|[{}~\\$]", " ", text)
            try:
                for hit in registry_query(plain[:250]):
                    print("   DOI registry query hit:", hit)
            except Exception as ex:
                print("   DOI registry query FAILED (%s)" % ex)
        sys.stdout.flush()


if __name__ == "__main__":
    main()

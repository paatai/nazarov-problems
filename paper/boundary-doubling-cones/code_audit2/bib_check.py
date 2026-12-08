"""Check the DOIs of main.tex against Crossref and the arXiv identifiers against the arXiv API.

Prints, for each DOI: title, container, volume, issue, pages / article number, issued date-parts;
for each arXiv identifier: title, latest version, journal reference and DOI recorded by arXiv.
Network access is needed; the output is written to bib_check_output.txt by the caller.
"""
import json
import re
import time
import urllib.request
import xml.etree.ElementTree as ET

DOIS = [
    "10.1002/(SICI)1097-0312(199710)50:10<935::AID-CPA1>3.0.CO;2-H",
    "10.4171/RMI/182",
    "10.1515/9781400830114",
    "10.1017/S0308210511001314",
    "10.1007/978-3-642-61798-0",
    "10.4171/RMI/1513",
    "10.1090/S0002-9939-98-04065-9",
    "10.1090/tran/9418",
    "10.1007/s00039-021-00581-5",
    "10.1007/978-3-662-02770-7",
    "10.1112/blms.70356",
    "10.1016/j.aim.2026.111150",
]
ARXIV = ["2403.00279", "1107.4518", "2307.10517", "2402.08881", "2104.09012", "2405.04388", "2303.02046"]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bib-check/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def crossref(doi):
    data = json.loads(get("https://api.crossref.org/works/" + urllib.request.quote(doi, safe="")))["message"]
    title = " ".join(data.get("title", []))
    cont = " | ".join(data.get("container-title", []))
    issued = data.get("issued", {}).get("date-parts")
    printed = data.get("published-print", {}).get("date-parts")
    authors = ", ".join(a.get("family", "?") for a in data.get("author", data.get("editor", [])))
    return (f"DOI {doi}\n  authors: {authors}\n  title: {title}\n  container: {cont}\n"
            f"  volume {data.get('volume')} issue {data.get('issue')} page {data.get('page')} "
            f"article {data.get('article-number')}\n  issued {issued} published-print {printed}")


def arxiv(ids):
    ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(get("https://export.arxiv.org/api/query?max_results=20&id_list=" + ",".join(ids)))
    out = []
    for e in root.findall("a:entry", ns):
        eid = e.find("a:id", ns).text.rsplit("/", 1)[-1]
        title = re.sub(r"\s+", " ", e.find("a:title", ns).text).strip()
        jr = e.find("x:journal_ref", ns)
        doi = e.find("x:doi", ns)
        authors = ", ".join(a.find("a:name", ns).text for a in e.findall("a:author", ns))
        out.append(f"arXiv {eid}\n  authors: {authors}\n  title: {title}\n"
                   f"  journal_ref: {jr.text if jr is not None else None}\n  doi: {doi.text if doi is not None else None}")
    return "\n".join(out)


if __name__ == "__main__":
    for d in DOIS:
        try:
            print(crossref(d))
        except Exception as exc:
            print(f"DOI {d}\n  ERROR {exc}")
        time.sleep(1)
    print(arxiv(ARXIV))

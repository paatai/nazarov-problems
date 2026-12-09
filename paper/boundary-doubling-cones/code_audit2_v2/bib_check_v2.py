"""Paper audit 2 (version 2): DOI records (Crossref) and arXiv identifiers (arXiv API) of the bibliography.

Run: nice -n 10 python3 bib_check_v2.py > bib_check_v2_output.txt   (needs network; standard library only)
"""
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

DOIS = {
    "AE": "10.1002/(SICI)1097-0312(199710)50:10<935::AID-CPA1>3.0.CO;2-H",
    "AEK": "10.4171/RMI/182",
    "AIM": "10.1515/9781400830114",
    "FF": "10.1017/S0308210511001314",
    "GT": "10.1007/978-3-642-61798-0",
    "Ho": "10.6028/jres.049.027",
    "KL": "10.4171/RMI/1513",
    "KN": "10.1090/S0002-9939-98-04065-9",
    "KZ1": "10.1090/tran/9418",
    "KZ2": "10.1007/s44007-026-00218-9",
    "LMNN": "10.1007/s00039-021-00581-5",
    "Po": "10.1007/978-3-662-02770-7",
    "Vi": "10.1112/blms.70356",
    "ZZ": "10.1016/j.aim.2026.111150",
}
ARXIV = {"CZ": "2403.00279", "FF": "1107.4518", "KL": "2307.10517", "KZ1": "2402.08881",
         "LMNN": "2104.09012", "Vi": "2405.04388", "ZZ": "2303.02046"}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-audit/1.0 (mailto:none)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def date(m, key):
    d = m.get(key)
    return "-".join(str(x) for x in d["date-parts"][0]) if d else "-"


print("== Crossref")
for key, doi in DOIS.items():
    try:
        m = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")))["message"]
        authors = ", ".join((a.get("given", "") + " " + a.get("family", "")).strip() for a in m.get("author", []))
        print("[%s] %s" % (key, doi))
        print("    title: %s" % (m.get("title") or ["-"])[0])
        print("    authors: %s" % (authors or "-"))
        print("    container: %s | vol %s | issue %s | page %s | article %s"
              % ((m.get("container-title") or ["-"])[0], m.get("volume", "-"), m.get("issue", "-"),
                 m.get("page", "-"), m.get("article-number", "-")))
        print("    issued %s | print %s | online %s" % (date(m, "issued"), date(m, "published-print"),
                                                     date(m, "published-online")))
    except Exception as e:  # noqa: BLE001
        print("[%s] %s  ERROR %s" % (key, doi, e))
    time.sleep(1)

print()
print("== arXiv API (latest version listed)")
ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
ids = ",".join(ARXIV.values())
root = ET.fromstring(get("http://export.arxiv.org/api/query?id_list=%s&max_results=20" % ids))
for e in root.findall("a:entry", ns):
    aid = e.find("a:id", ns).text.rsplit("/", 1)[-1]
    title = re.sub(r"\s+", " ", e.find("a:title", ns).text)
    jr = e.find("arxiv:journal_ref", ns)
    doi = e.find("arxiv:doi", ns)
    key = [k for k, v in ARXIV.items() if aid.startswith(v)]
    print("[%s] %s  %s" % (",".join(key), aid, title))
    print("    published %s | updated %s | journal_ref %s | doi %s"
          % (e.find("a:published", ns).text[:10], e.find("a:updated", ns).text[:10],
             jr.text if jr is not None else "-", doi.text if doi is not None else "-"))

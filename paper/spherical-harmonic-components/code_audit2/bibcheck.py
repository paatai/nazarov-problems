"""Check every DOI and arXiv id of the bibliography against the public DOI-registry metadata API and the arXiv API.
Run: nice -n 10 python3 bibcheck.py > bibcheck.txt
"""
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

DOIS = {
    "BJ26": "10.5802/ahl.266",
    "BH16": "10.1007/s00605-015-0788-6",
    "Bou15": "10.1093/imrn/rnt241",
    "Don14": "10.1007/s10455-013-9408-7",
    "EJN07": "10.5802/aif.2335",
    "Lew77": "10.1080/03605307708820059",
    "Ley96": "10.1016/0040-9383(95)00028-3",
    "Mae84": "10.2307/2323369",
    "Mil64": "10.1090/S0002-9939-1964-0161339-9",
    "NS10": "10.1142/9789814324359_0106",
    "Ple56": "10.1002/cpa.3160090324",
    "Ste14": "10.1007/s00023-013-0310-4",
}
ARXIV = {
    "BJ26": "2401.07268",
    "BH16": "1407.5564",
    "Bou15": "1308.4422",
    "EJN07": "math/0611627",
    "NS10": "1003.4237",
    "Ste14": "1306.3103",
}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bibcheck/1.0 (mailto:none)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


print("== DOI registry metadata ==")
for key, doi in DOIS.items():
    try:
        msg = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
        auth = ", ".join(a.get("family", "?") for a in msg.get("author", []))
        year = (msg.get("issued", {}).get("date-parts") or [[None]])[0][0]
        print(f"{key}: {doi}")
        print(f"   title  : {(msg.get('title') or ['?'])[0]}")
        print(f"   authors: {auth}")
        print(f"   venue  : {(msg.get('container-title') or ['?'])[0]}")
        print(f"   vol {msg.get('volume')} issue {msg.get('issue')} pages {msg.get('page')} year {year}")
    except Exception as e:  # noqa: BLE001
        print(f"{key}: {doi}  ERROR {e}")
    time.sleep(1)

print("== arXiv ==")
ns = {"a": "http://www.w3.org/2005/Atom"}
for key, aid in ARXIV.items():
    try:
        root = ET.fromstring(get("http://export.arxiv.org/api/query?id_list=" + aid))
        e = root.find("a:entry", ns)
        title = " ".join(e.find("a:title", ns).text.split())
        auth = ", ".join(x.find("a:name", ns).text for x in e.findall("a:author", ns))
        print(f"{key}: arXiv:{aid}\n   title  : {title}\n   authors: {auth}")
    except Exception as e:  # noqa: BLE001
        print(f"{key}: arXiv:{aid}  ERROR {e}")
    time.sleep(3)

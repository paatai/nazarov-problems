"""Paper audit 1: look up every DOI of the bibliography on Crossref and the arXiv ids on the arXiv API.
Run:  timeout 900 python3 dois.py > dois.txt
"""
import json
import re
import urllib.request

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
ARXIV = {"BJ26": "2401.07268", "BH16": "1407.5564", "Bou15": "1308.4422", "EJN07": "math/0611627",
         "NS10": "1003.4237", "Ste14": "1306.3103"}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-audit/1.0 (mailto:none)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


for k, d in DOIS.items():
    try:
        m = json.loads(get("https://api.crossref.org/works/" + d))["message"]
        auth = ", ".join((a.get("given", "") + " " + a.get("family", "")).strip() for a in m.get("author", []))
        year = (m.get("published-print") or m.get("published-online") or m.get("issued"))["date-parts"][0]
        print("%-6s %s\n       title: %s\n       authors: %s\n       journal: %s  vol %s  issue %s  pages %s  date %s" % (
            k, d, " ".join(m.get("title", [""])), auth, " / ".join(m.get("container-title", [""])),
            m.get("volume"), m.get("issue"), m.get("page"), year))
    except Exception as e:
        print("%-6s %s  LOOKUP FAILED: %s" % (k, d, e))

print()
for k, a in ARXIV.items():
    try:
        x = get("https://export.arxiv.org/api/query?id_list=" + a)
        t = re.findall(r"<title>(.*?)</title>", x, re.S)
        print("%-6s arXiv:%s  title: %s" % (k, a, " ".join(t[1].split()) if len(t) > 1 else "NOT FOUND"))
    except Exception as e:
        print("%-6s arXiv:%s  LOOKUP FAILED: %s" % (k, a, e))

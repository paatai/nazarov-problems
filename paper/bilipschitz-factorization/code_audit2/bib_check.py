"""Paper audit 2: check every DOI against Crossref and every arXiv id against the arXiv API.

Run:  python3 bib_check.py > bib_check_output.txt
"""
import json
import re
import time
import urllib.request

DOIS = {
    "Ah": "10.1090/ulect/038",
    "AB": "10.2307/1970141",
    "AIM": "10.1515/9781400830114",
    "AM": "10.1137/S0036141093249080",
    "Ast": "10.1007/BF02392568",
    "GM": "10.1007/BF02788786",
    "GO": "10.1007/BF02798768",
    "LM": "10.4310/CDM.2018.v2018.n1.a4",
    "LMNN": "10.1007/s00222-025-01340-1",
    "LV": "10.1007/978-3-642-65513-5",
    "MOV": "10.1016/j.matpur.2009.01.010",
    "NPS": "10.1353/ajm.2005.0030",
    "Pom": "10.1007/978-3-662-02770-7",
    "Sh": "10.5186/aasfm.2018.4359",
    "Str": "10.1007/978-3-662-02414-0",
}
ARXIV = {
    "LM": "1908.01639v1",
    "LMNN": "2007.07034v1",
    "MOV": "0802.1185v2",
    "MY": "2607.04051v1",
    "NPS": "math/0402412v2",
    "Sh": "1802.09137v2",
}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bib-check/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def crossref(doi):
    m = json.loads(get("https://api.crossref.org/works/" + doi))["message"]
    authors = ", ".join(
        (a.get("given", "") + " " + a.get("family", "")).strip() for a in m.get("author", m.get("editor", []))
    )
    date = m.get("published-print", m.get("published-online", m.get("issued", {})))
    year = date.get("date-parts", [[None]])[0][0]
    return {
        "title": " ".join(m.get("title", [""])),
        "authors": authors,
        "container": " ".join(m.get("container-title", [""])),
        "volume": m.get("volume", ""),
        "issue": m.get("issue", ""),
        "page": m.get("page", ""),
        "year": year,
        "type": m.get("type", ""),
    }


def arxiv(aid):
    xml = get("https://export.arxiv.org/api/query?id_list=" + aid)
    entry = xml.split("<entry>", 1)[1] if "<entry>" in xml else ""
    title = re.search(r"<title>(.*?)</title>", entry, re.S)
    ident = re.search(r"<id>(.*?)</id>", entry, re.S)
    authors = re.findall(r"<name>(.*?)</name>", entry)
    published = re.search(r"<published>(.*?)</published>", entry)
    return {
        "id": ident.group(1).strip() if ident else None,
        "title": " ".join(title.group(1).split()) if title else None,
        "authors": ", ".join(authors),
        "published": published.group(1) if published else None,
    }


if __name__ == "__main__":
    print("Crossref records")
    for key, doi in DOIS.items():
        try:
            rec = crossref(doi)
            print(f"[{key}] {doi}")
            for k, v in rec.items():
                print(f"    {k}: {v}")
        except Exception as e:  # noqa: BLE001
            print(f"[{key}] {doi}  ERROR {e}")
        time.sleep(0.5)
    print()
    print("arXiv records")
    for key, aid in ARXIV.items():
        try:
            rec = arxiv(aid)
            print(f"[{key}] {aid}")
            for k, v in rec.items():
                print(f"    {k}: {v}")
        except Exception as e:  # noqa: BLE001
            print(f"[{key}] {aid}  ERROR {e}")
        time.sleep(3)

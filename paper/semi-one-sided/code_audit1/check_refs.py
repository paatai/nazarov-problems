"""Query Crossref / arXiv for the bibliography of main.tex (single-threaded, standard library only).

Prints, for every DOI, the registered title, authors, container, volume, issue, pages and year,
so that they can be compared with the bibliography entries by eye.
"""
import json
import time
import urllib.request

DOIS = {
    "Co": "10.1007/978-94-010-2196-8",
    "De": "10.24033/msmf.431",
    "FBM": "10.1090/bull/1729",
    "Ga": "10.1007/0-387-49763-3",
    "Ha": "10.1112/jlms/s1-8.3.227",
    "HJ": "10.1007/978-3-642-78377-7",
    "Hv": "10.1007/978-94-010-0662-0_1",
    "Ho": "10.1007/BF02384339",
    "Mo": "10.1112/jlms/s1-9.3.187",
}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-audit/1.0 (mailto:none@example.org)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def main():
    for key, doi in DOIS.items():
        try:
            m = json.loads(get("https://api.crossref.org/works/" + doi))["message"]
        except Exception as exc:  # noqa: BLE001
            print(f"[{key}] {doi}: ERROR {exc}")
            continue
        authors = "; ".join(
            f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get("author", m.get("editor", []))
        )
        year = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
        print(f"[{key}] {doi}")
        print(f"   title    : {' / '.join(m.get('title', []))}")
        print(f"   authors  : {authors}")
        print(f"   container: {' / '.join(m.get('container-title', []))}")
        print(f"   volume={m.get('volume')} issue={m.get('issue')} page={m.get('page')} year={year}"
              f" publisher={m.get('publisher')} type={m.get('type')}")
        time.sleep(1)
    try:
        xml = get("https://export.arxiv.org/api/query?id_list=2310.20188")
        start = xml.find("<entry>")
        entry = xml[start:]
        def tag(t):
            i = entry.find(f"<{t}>")
            j = entry.find(f"</{t}>")
            return " ".join(entry[i + len(t) + 2:j].split()) if i >= 0 else None
        print("[Mal] arXiv:2310.20188")
        print(f"   title    : {tag('title')}")
        print(f"   published: {tag('published')}")
        names = []
        k = 0
        while True:
            i = entry.find("<name>", k)
            if i < 0:
                break
            j = entry.find("</name>", i)
            names.append(entry[i + 6:j])
            k = j
        print(f"   authors  : {'; '.join(names)}")
        print(f"   journal_ref present: {'journal_ref' in entry}")
    except Exception as exc:  # noqa: BLE001
        print(f"[Mal] ERROR {exc}")


if __name__ == "__main__":
    main()

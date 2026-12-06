#!/usr/bin/env python3
"""Second check for the links in data/links/check_report.json: the author family names registered for each DOI
(Crossref, else DataCite) or arXiv id (arXiv API) must occur in the link label.
Writes data/links/author_report.json and prints the refs whose label names none of the registered authors."""
import json
import os
import re
import subprocess
import time
import unicodedata
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (link check)"


def fetch(url):
    try:
        return subprocess.run(["curl", "-s", "-L", "--max-time", "40", "-A", UA, url],
                              capture_output=True, text=True, timeout=60).stdout
    except subprocess.TimeoutExpired:
        return ""


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def doi_authors(doi):
    try:
        m = json.loads(fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
        return [a.get("family") or a.get("name", "") for a in m.get("author", [])]
    except Exception:
        pass
    try:
        m = json.loads(fetch("https://api.datacite.org/dois/" + urllib.parse.quote(doi)))["data"]["attributes"]
        return [c.get("familyName") or c.get("name", "") for c in m.get("creators", [])]
    except Exception:
        return None


def arxiv_authors(aid):
    time.sleep(3)
    xml = fetch("https://export.arxiv.org/api/query?id_list=" + aid)
    entry = xml.split("<entry>", 1)[-1] if "<entry>" in xml else ""
    names = re.findall(r"<name>([^<]+)</name>", entry)
    return [n.split()[-1] for n in names] if names else None


def main():
    report = json.load(open(os.path.join(ROOT, "data/links/check_report.json")))
    out, bad = {}, []
    for pid, v in report.items():
        for r in v["refs"]:
            url = r["url"]
            if "doi.org/" in url:
                fams = doi_authors(url.split("doi.org/", 1)[1])
            elif "arxiv.org/abs/" in url:
                fams = arxiv_authors(re.sub(r"v\d+$", "", url.split("arxiv.org/abs/", 1)[1]))
            else:
                fams = None
            lab = norm(r["label"])
            hit = None if not fams else any(norm(f).split()[-1] in lab for f in fams if f.strip())
            out.setdefault(pid, []).append({"url": url, "authors": fams, "author_in_label": hit})
            if hit is False:
                bad.append((pid, url, fams[:4], r["label"][:90]))
    json.dump(out, open(os.path.join(ROOT, "data/links/author_report.json"), "w"), indent=1, ensure_ascii=False)
    n = sum(len(x) for x in out.values())
    none = sum(1 for x in out.values() for y in x if y["author_in_label"] is None)
    print(f"refs {n}, author not in label {len(bad)}, no author metadata {none}")
    for b in bad:
        print("AUTHOR?", *b)
    for pid, x in out.items():
        for y in x:
            if y["author_in_label"] is None:
                print("NOMETA", pid, y["url"])


if __name__ == "__main__":
    main()

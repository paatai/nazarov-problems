#!/usr/bin/env python3
"""Independently re-verify every external link in data/links/out_*.json.

For a doi.org link: the DOI must be registered at Crossref (metadata title retrieved) and doi.org must redirect to a
publisher host; the final HTTP status is recorded (some publishers answer 403/429 to automated clients).
For an arxiv.org/abs link: the arXiv API must return the entry and the abs page must answer 200.
Other links must answer 200. The retrieved title is compared with the label (word overlap) and low overlaps are flagged.
Writes data/links/check_report.json."""
import glob
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (link check)"


def curl(url, head=False):
    cmd = ["curl", "-s", "-L", "--max-time", "40", "-A", UA, "-o", "/dev/null", "-w", "%{http_code} %{url_effective}"]
    if head:
        cmd.insert(1, "-I")
    try:
        out = subprocess.run(cmd + [url], capture_output=True, text=True, timeout=60).stdout.strip()
    except subprocess.TimeoutExpired:
        return "000", url
    code, _, eff = out.partition(" ")
    return code, eff


def fetch(url):
    try:
        return subprocess.run(["curl", "-s", "-L", "--max-time", "40", "-A", UA, url],
                              capture_output=True, text=True, timeout=60).stdout
    except subprocess.TimeoutExpired:
        return ""


def words(s):
    return {w for w in re.findall(r"[a-zà-ÿ]{4,}", (s or "").lower())}


def check(ref):
    url = ref["url"]
    res = {"url": url, "label": ref.get("label", "")}
    if "doi.org/" in url:
        doi = urllib.parse.unquote(url.split("doi.org/", 1)[1])
        meta = fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/:()<>;"))
        title = ""
        try:
            msg = json.loads(meta)["message"]
            title = " ".join(msg.get("title") or [])
            res["crossref"] = "ok"
        except Exception:
            res["crossref"] = "MISSING"
            dc = fetch("https://api.datacite.org/dois/" + urllib.parse.quote(doi, safe=""))
            try:
                attrs = json.loads(dc)["data"]["attributes"]
                title = " ".join(t.get("title", "") for t in attrs.get("titles") or [])
                res["crossref"] = "ok"
                res["registry"] = "datacite"
            except Exception:
                pass
        code, eff = curl(url)
        res.update(status=code, final=eff, title=title)
        redirected = not eff.startswith("https://doi.org") and eff.startswith("http")
        res["ok"] = res["crossref"] == "ok" and redirected and code in ("200", "301", "302", "303", "403", "429", "418", "202")
    elif "zbmath.org/" in url and "an:" in url:
        # zbMATH pages refuse automated requests; the record is checked through the zbMATH Open API.
        an = urllib.parse.unquote(url).split("an:", 1)[1].split("&")[0]
        api = fetch("https://api.zbmath.org/v1/document/_search?search_string=an%3A" + an + "&results_per_page=1")
        try:
            rec = json.loads(api)["result"][0]
            title = (rec.get("title") or {}).get("title", "")
            ok_api = rec.get("identifier") == an
        except Exception:
            title, ok_api = "", False
        code, eff = curl(url)
        res.update(status=code, final=eff, title=title, zbmath="ok" if ok_api else "MISSING")
        res["ok"] = ok_api and code in ("200", "403")
    elif "arxiv.org/abs/" in url:
        aid = url.split("arxiv.org/abs/", 1)[1].strip("/")
        api = fetch("http://export.arxiv.org/api/query?id_list=" + aid)
        m = re.findall(r"<entry>.*?<title>(.*?)</title>", api, re.S)
        title = " ".join(m[0].split()) if m else ""
        err = "Error" in title or not title
        code, eff = curl(url)
        res.update(status=code, final=eff, title=title, arxiv="ok" if not err else "MISSING")
        res["ok"] = (not err) and code == "200"
        time.sleep(3)
    else:
        code, eff = curl(url)
        res.update(status=code, final=eff, title="")
        res["ok"] = code == "200"
    if res.get("title"):
        lw, tw = words(res["label"]), words(res["title"])
        res["overlap"] = round(len(lw & tw) / max(1, len(tw)), 2)
        res["flag_title"] = res["overlap"] < 0.3
    return res


def main():
    # With file arguments, only those batches are (re)checked and merged into the existing report.
    rpath = os.path.join(ROOT, "data/links/check_report.json")
    files = [os.path.abspath(a) for a in sys.argv[1:]]
    report = json.load(open(rpath)) if files and os.path.exists(rpath) else {}
    for f in files or sorted(glob.glob(os.path.join(ROOT, "data/links/out_*.json"))):
        for entry in json.load(open(f)):
            out = []
            for ref in entry.get("refs", []):
                out.append(check(ref))
            report[entry["id"]] = {"file": os.path.basename(f), "refs": out, "unresolved": entry.get("unresolved", [])}
    json.dump(report, open(rpath, "w"), indent=1, ensure_ascii=False)
    n = sum(len(v["refs"]) for v in report.values())
    bad = [(k, r["url"], r.get("status"), r.get("final")) for k, v in report.items() for r in v["refs"] if not r["ok"]]
    flagged = [(k, r["url"], r.get("overlap"), r["label"][:60], r.get("title", "")[:60]) for k, v in report.items()
               for r in v["refs"] if r.get("flag_title")]
    print(f"entries {len(report)}, refs {n}, failing {len(bad)}, title flags {len(flagged)}")
    for b in bad:
        print("FAIL", *b)
    for fl in flagged:
        print("TITLE?", *fl)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Download arXiv e-print sources (TeX) for every master-list item with an arXiv id.

Sources go to data/src/<Pid>/ (git-ignored); a PDF fallback is converted to text with pdftotext.
"""
import gzip, io, json, os, subprocess, sys, tarfile, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(ROOT, "data", "master_list.json")))
UA = {"User-Agent": "nazarov-problems-catalogue/1.0 (private research; mailto:ivanishvili.paata@gmail.com)"}


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read(), r.headers.get("Content-Type", "")


def main():
    only = set(sys.argv[1:])
    for it in items:
        aid = it.get("arxiv")
        if not aid or (only and it["id"] not in only):
            continue
        out = os.path.join(ROOT, "data", "src", it["id"])
        if os.path.isdir(out) and os.listdir(out):
            continue
        os.makedirs(out, exist_ok=True)
        try:
            data, ctype = fetch(f"https://arxiv.org/e-print/{aid}")
        except Exception as e:  # noqa: BLE001
            print(it["id"], aid, "ERROR", e, flush=True)
            time.sleep(5)
            continue
        kind = "?"
        try:
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as tf:
                tf.extractall(out, filter="data")
            kind = "tar"
        except tarfile.ReadError:
            raw = data
            try:
                raw = gzip.decompress(data)
            except OSError:
                pass
            if raw[:4] == b"%PDF":
                open(os.path.join(out, "paper.pdf"), "wb").write(raw)
                subprocess.run(["pdftotext", "-layout", os.path.join(out, "paper.pdf"), os.path.join(out, "paper.txt")])
                kind = "pdf"
            else:
                open(os.path.join(out, "main.tex"), "wb").write(raw)
                kind = "tex"
        print(it["id"], aid, kind, flush=True)
        time.sleep(3)


if __name__ == "__main__":
    main()

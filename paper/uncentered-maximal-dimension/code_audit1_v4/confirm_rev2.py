#!/usr/bin/env python3
"""Confirm revision 2 of version 4 (commit a5faad62) against revision 1 (43a7709c).

The single replacement must reproduce the new main.tex byte for byte; then a
fresh four-pass build must be clean and its text must equal the text of the
working-tree main.pdf. Nothing in the repository is modified.
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
REPO = os.path.normpath(os.path.join(PAPER, "..", ".."))
REL = "paper/uncentered-maximal-dimension/main.tex"
OLD_COMMIT, NEW_COMMIT = "43a7709c", "a5faad62"
OLD_MD5, NEW_MD5, PDF_MD5 = (
    "64708b39340e64ae2c0a954125f362c0",
    "421f239b68ff08be1600b5727804b26c",
    "d4542fce2e09b3e8b628a1c97562e606",
)
OLD = r"for fixed $\lambda<1$ and $p\ge1+\lambda$ is open"
NEW = r"for fixed $\lambda\in(0,1)$ and $p\ge1+\lambda$ is open"


def md5(b):
    return hashlib.md5(b).hexdigest()


def git_show(commit):
    return subprocess.run(["git", "show", f"{commit}:{REL}"], cwd=REPO, check=True, stdout=subprocess.PIPE).stdout


def main():
    ok = True

    def report(name, cond, extra=""):
        nonlocal ok
        ok &= bool(cond)
        print(f"[{'OK' if cond else 'FAIL'}] {name}{(' ' + extra) if extra else ''}")

    old_b, head_b = git_show(OLD_COMMIT), git_show(NEW_COMMIT)
    new_b = open(os.path.join(PAPER, "main.tex"), "rb").read()
    pdf_b = open(os.path.join(PAPER, "main.pdf"), "rb").read()
    report("revision 1 main.tex (43a7709c) md5", md5(old_b) == OLD_MD5, md5(old_b))
    report("working-tree main.tex md5", md5(new_b) == NEW_MD5, md5(new_b))
    report("working-tree main.tex equals commit a5faad62", new_b == head_b)
    report("working-tree main.pdf md5", md5(pdf_b) == PDF_MD5, md5(pdf_b))

    old, new = old_b.decode("utf-8"), new_b.decode("utf-8")
    report("Old occurs exactly once in revision 1", old.count(OLD) == 1, f"(count {old.count(OLD)})")
    report("New occurs exactly once in revision 2", new.count(NEW) == 1, f"(count {new.count(NEW)})")
    report("revision 1 + the single replacement == revision 2 (byte for byte)", old.replace(OLD, NEW) == new)

    build = tempfile.mkdtemp(prefix="umd-audit1-v4-rev2-")
    with open(os.path.join(build, "main.tex"), "wb") as fh:
        fh.write(new_b)
    for i in range(1, 5):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=build,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
        report(f"pdflatex pass {i} exit 0", r.returncode == 0, f"({build})" if i == 1 else "")
    log = open(os.path.join(build, "main.log"), encoding="latin-1").read()
    for k, v in {
        "errors (lines starting with '!')": len(re.findall(r"^!", log, re.M)),
        "warnings": len(re.findall(r"Warning", log)),
        "undefined references/citations": len(re.findall(r"undefined", log, re.I)),
        "overfull boxes": log.count("Overfull"),
        "underfull boxes": log.count("Underfull"),
    }.items():
        report(k, v == 0, f"= {v}")
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=build, stdout=subprocess.PIPE, text=True).stdout
    tinfo = subprocess.run(["pdfinfo", os.path.join(PAPER, "main.pdf")], stdout=subprocess.PIPE, text=True).stdout
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
    report("pages == 32", pages == 32, f"= {pages}")
    subprocess.run(["pdftotext", "-layout", "main.pdf", "fresh.txt"], cwd=build, check=True)
    subprocess.run(["pdftotext", "-layout", os.path.join(PAPER, "main.pdf"), os.path.join(build, "tree.txt")], check=True)
    fresh = open(os.path.join(build, "fresh.txt"), encoding="utf-8").read()
    tree = open(os.path.join(build, "tree.txt"), encoding="utf-8").read()
    report("no '??' in fresh PDF text", "??" not in fresh)
    report("fresh PDF text == working-tree PDF text", fresh == tree, f"({len(fresh)} chars)")
    flat = re.sub(r"\s+", " ", fresh)
    report("new wording in the PDF text", "for fixed λ ∈ (0, 1) and p ≥ 1 + λ is open" in flat)
    for key in ("Title", "Author", "Pages"):
        a = re.search(rf"^{key}:\s+(.*)$", info, re.M).group(1)
        b = re.search(rf"^{key}:\s+(.*)$", tinfo, re.M).group(1)
        report(f"pdfinfo {key} matches", a == b, f"({a})")
    print("ALL OK" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

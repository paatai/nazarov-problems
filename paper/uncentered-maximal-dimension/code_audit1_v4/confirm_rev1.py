#!/usr/bin/env python3
"""Confirm revision 1 of version 4 (commit 43a7709c).

1. Old text: main.tex at commit e1dc2e5b (read with `git show`, read only).
   New text: the working-tree main.tex (must equal commit 43a7709c).
2. Apply exactly the 18 replacements listed in STATUS.md to the old text:
   audit 1 R1-R6 and R8 (strings of check_fixes.py), audit 2 R9 in place of
   audit 1 R7, and audit 2 R2-R6, R8, R10-R13 (strings parsed from
   AUDIT_paper_2_v4.md). Each Old must occur exactly once when applied, and
   the result must equal the new main.tex byte for byte.
3. Fresh four-pass pdflatex build of the new main.tex in a new /tmp directory:
   log checks, page count, no "??", and the PDF text must equal the text of
   the working-tree main.pdf.

Nothing in the repository is modified.
"""
import difflib
import hashlib
import importlib.util
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
REPO = os.path.normpath(os.path.join(PAPER, "..", ".."))
OLD_COMMIT, NEW_COMMIT = "e1dc2e5b", "43a7709c"
OLD_MD5, NEW_MD5, PDF_MD5 = (
    "0282c9e2fd1a67803bc5fb89f45503fd",
    "64708b39340e64ae2c0a954125f362c0",
    "dbb4bbfd27203ff420d66f277665b438",
)
REL = "paper/uncentered-maximal-dimension/main.tex"


def md5(b):
    return hashlib.md5(b).hexdigest()


def git_show(commit, path):
    return subprocess.run(["git", "show", f"{commit}:{path}"], cwd=REPO, check=True, stdout=subprocess.PIPE).stdout


def audit2_fixes():
    text = open(os.path.join(PAPER, "AUDIT_paper_2_v4.md"), encoding="utf-8").read()
    pat = re.compile(r"\*\*R(\d+)\*\* \(([^\n]*)\)\n```tex\n(.*?)\n```\n```tex\n(.*?)\n```", re.S)
    return {int(m.group(1)): (m.group(2), m.group(3), m.group(4)) for m in pat.finditer(text)}


def main():
    ok = True

    def report(name, cond, extra=""):
        nonlocal ok
        ok &= bool(cond)
        print(f"[{'OK' if cond else 'FAIL'}] {name}{(' ' + extra) if extra else ''}")

    old_b = git_show(OLD_COMMIT, REL)
    new_b = open(os.path.join(PAPER, "main.tex"), "rb").read()
    head_b = git_show(NEW_COMMIT, REL)
    report("old main.tex (e1dc2e5b) md5", md5(old_b) == OLD_MD5, md5(old_b))
    report("new main.tex (working tree) md5", md5(new_b) == NEW_MD5, md5(new_b))
    report("working-tree main.tex equals commit 43a7709c", new_b == head_b)
    pdf_b = open(os.path.join(PAPER, "main.pdf"), "rb").read()
    report("working-tree main.pdf md5", md5(pdf_b) == PDF_MD5, md5(pdf_b))

    old, new = old_b.decode("utf-8"), new_b.decode("utf-8")

    spec = importlib.util.spec_from_file_location("cf", os.path.join(HERE, "check_fixes.py"))
    cf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cf)
    a1 = {name.split()[0]: (name, o, n) for name, o, n in cf.FIXES}
    a2 = audit2_fixes()
    report("audit 2 fixes parsed", sorted(a2) == list(range(1, 15)), str(sorted(a2)))

    reps = []
    for k in ["R1", "R2", "R3", "R4", "R5", "R6", "R8"]:
        reps.append(("audit1 " + a1[k][0], a1[k][1], a1[k][2]))
    reps.append(("audit2 R9 (in place of audit1 R7) " + a2[9][0], a2[9][1], a2[9][2]))
    for k in [2, 3, 4, 5, 6, 8, 10, 11, 12, 13]:
        reps.append((f"audit2 R{k} " + a2[k][0], a2[k][1], a2[k][2]))
    report("number of replacements", len(reps) == 18, str(len(reps)))

    # audit 1 R7 Old must be the Old that audit 2 R9 replaces (same place)
    report("audit1 R7 and audit2 R9 replace the same Old", a1["R7"][1] == a2[9][1])
    # overlapping fixes of the two audits that were merged
    report("audit2 R7 = audit1 R5", (a2[7][1], a2[7][2]) == (a1["R5"][1], a1["R5"][2]))
    report("audit2 R14 = audit1 R8", (a2[14][1], a2[14][2]) == (a1["R8"][1], a1["R8"][2]))
    report("audit2 R1 has the same Old as audit1 R6", a2[1][1] == a1["R6"][1])

    exp = old
    for name, o, n in reps:
        c = exp.count(o)
        report(f"Old unique when applied: {name}", c == 1, f"(count {c})")
        if c == 1:
            exp = exp.replace(o, n)
        report(f"New present once in new main.tex: {name}", new.count(n) == 1, f"(count {new.count(n)})")

    same = exp == new
    report("old + 18 replacements == new main.tex (byte for byte)", same)
    if not same:
        for l in difflib.unified_diff(exp.splitlines(), new.splitlines(), "expected", "new", n=0, lineterm=""):
            print("   ", l[:300])

    ndiff = [l for l in difflib.unified_diff(old.splitlines(), new.splitlines(), n=0, lineterm="")
             if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
    print(f"line diff e1dc2e5b -> new: {sum(l.startswith('-') for l in ndiff)} lines removed, "
          f"{sum(l.startswith('+') for l in ndiff)} added; {len(old.splitlines())} -> {len(new.splitlines())} lines")

    build = tempfile.mkdtemp(prefix="umd-audit1-v4-rev1-")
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
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
    report("pages == 32", pages == 32, f"= {pages}")
    subprocess.run(["pdftotext", "-layout", "main.pdf", "fresh.txt"], cwd=build, check=True)
    subprocess.run(["pdftotext", "-layout", os.path.join(PAPER, "main.pdf"), os.path.join(build, "tree.txt")], check=True)
    fresh = open(os.path.join(build, "fresh.txt"), encoding="utf-8").read()
    tree = open(os.path.join(build, "tree.txt"), encoding="utf-8").read()
    report("no '??' in fresh PDF text", "??" not in fresh)
    report("fresh PDF text == working-tree PDF text", fresh == tree, f"({len(fresh)} chars)")
    tinfo = subprocess.run(["pdfinfo", os.path.join(PAPER, "main.pdf")], stdout=subprocess.PIPE, text=True).stdout
    for key in ("Title", "Author", "Pages"):
        a = re.search(rf"^{key}:\s+(.*)$", info, re.M).group(1)
        b = re.search(rf"^{key}:\s+(.*)$", tinfo, re.M).group(1)
        report(f"pdfinfo {key} matches", a == b, f"({a})")
    print("ALL OK" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Paper audit 1, version 5: confirmation of revision 1.

Applies to the audited source (commit 9fdb8d34) the replacements that revision 1
is stated to consist of: this audit's R1a, R1b, R2a, R2b, R3, R4, R5, R6b
verbatim, R6a and R6c in the merged form (1 < T <= 3/2), and the other audit's
change in Section 1.10.  The result must coincide byte for byte with the
revised main.tex.  Then the revised main.tex is built with four pdflatex passes
in a fresh temporary directory, and the text of the PDF is compared with that of
the working-tree main.pdf.  Read-only use of git (git show).

Usage: python3 confirm_rev1.py
"""
import difflib
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import check_fixes as cf  # noqa: E402

OLD_COMMIT = "9fdb8d34"
OLD_MD5 = "034d2e9f82962748a9a0424e89959dcd"
NEW_MD5 = "1d55f291fdb99cb70bc380b6dd5a0094"
PDF_MD5 = "d7cd60c55d85926e103819275b279c96"

fixes = {lab: (o, n) for lab, o, n in cf.FIXES}

o, n = fixes["R6a"]
n = n.replace(r"For $1<T<\frac32$ the argument", r"For $1<T\le\frac32$ the argument")
n = n.replace(r"the hits with $\tau_a\in[T-1,\frac12)$ are covered",
              r"the hits with $\tau_a\in[T-1,\frac12)$ (for $T=\frac32$, those with $\tau_a$ close"
              r" to $\frac12$) are covered")
fixes["R6a"] = (o, n)
o, n = fixes["R6c"]
fixes["R6c"] = (o, n.replace(r"For $1<T<\frac32$", r"For $1<T\le\frac32$"))
fixes["A2-R3"] = (
    r"It found Lemmas~\ref{lem:upcross} and~\ref{lem:nextlevel}, the shells,"
    r" Proposition~\ref{prop:twoclock} and Corollary~\ref{cor:M} valid,",
    r"It found Lemma~\ref{lem:nextlevel}, Proposition~\ref{prop:twoclock}, Corollary~\ref{cor:M} and"
    r" the write-up's forms of Lemma~\ref{lem:upcross} (with the rate $e^{-3\gamma/32}$) and of the"
    r" shells valid,")
ORDER = ["R1a", "R1b", "R2a", "R2b", "R3", "R4", "R5", "R6a", "R6b", "R6c", "A2-R3"]


def md5(s):
    return hashlib.md5(s if isinstance(s, bytes) else s.encode()).hexdigest()


def pdftext(pdf):
    return subprocess.run(["pdftotext", "-layout", pdf, "-"], stdout=subprocess.PIPE,
                          universal_newlines=True).stdout


def main():
    old = subprocess.run(["git", "show", "%s:paper/chemotaxis-bound/main.tex" % OLD_COMMIT],
                         cwd=PAPER, stdout=subprocess.PIPE, universal_newlines=True).stdout
    new = open(os.path.join(PAPER, "main.tex")).read()
    pdf_md5 = md5(open(os.path.join(PAPER, "main.pdf"), "rb").read())
    print("old main.tex (%s) md5 %s %s" % (OLD_COMMIT, md5(old), "ok" if md5(old) == OLD_MD5 else "MISMATCH"))
    print("new main.tex md5 %s %s" % (md5(new), "ok" if md5(new) == NEW_MD5 else "MISMATCH"))
    print("working-tree main.pdf md5 %s %s" % (pdf_md5, "ok" if pdf_md5 == PDF_MD5 else "MISMATCH"))

    expected = old
    for lab in ORDER:
        o, n = fixes[lab]
        c_old, c_exp = old.count(o), expected.count(o)
        print("%-6s Old in audited source: %d; when applied in order: %d" % (lab, c_old, c_exp))
        expected = expected.replace(o, n)
    same = expected == new
    print("audited source + the 11 replacements == revised main.tex:", same)
    if not same:
        for line in difflib.unified_diff(expected.splitlines(), new.splitlines(),
                                         "expected", "revised", lineterm="", n=0):
            print(line[:400])
    sm = difflib.SequenceMatcher(None, old.splitlines(), new.splitlines(), autojunk=False)
    hunks = ["%d-%d->%d-%d" % (i1 + 1, i2, j1 + 1, j2)
             for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
    print("changed line ranges (old -> new):", len(hunks), "hunks:", " ".join(hunks))

    d = tempfile.mkdtemp(prefix="a1v5_rev1_")
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(new)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=d, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600)
        if r.returncode:
            print("pass %d failed" % (i + 1))
            sys.exit(1)
    log = open(os.path.join(d, "main.log"), errors="replace").read()
    pages = re.search(r"Output written on main\.pdf \((\d+) pages, (\d+) bytes", log)
    t_new = pdftext(os.path.join(d, "main.pdf"))
    t_wt = pdftext(os.path.join(PAPER, "main.pdf"))
    print("fresh build in %s: pages %s, bytes %s" % (d, pages.group(1), pages.group(2)))
    print("  errors %d, warnings %d, undefined %d, overfull %d, underfull %d, '??' in text %d" % (
        len(re.findall(r"^! ", log, re.M)),
        len(re.findall(r"LaTeX Warning|Package \S+ Warning|Class \S+ Warning", log)),
        len(re.findall(r"undefined", log, re.I)), log.count("Overfull"), log.count("Underfull"),
        t_new.count("??")))
    print("  text of fresh build == text of working-tree main.pdf:", t_new == t_wt)
    print("  acknowledgment sentence in text:",
          t_new.replace("\n", " ").count("This work was done with Grok Bot and Cursor agents."))
    shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    main()

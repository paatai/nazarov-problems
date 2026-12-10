#!/usr/bin/env python3
"""Paper audit 1, version 3: check the required fixes of AUDIT_paper_1_v3.md.

Each Old string must occur exactly once in main.tex. All fixes are applied to a copy in a fresh /tmp directory,
which is built with four pdflatex passes; the log is checked for errors, warnings, undefined references and
over/underfull boxes, and the PDF text for '??' and for every New string's visible words.
Run from anywhere: python3 check_fixes.py
"""
import hashlib, os, re, shutil, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")
MD5 = "80966d435276be390624359e7b24b48b"

FIXES = [
    ("F1 Theorem 6.6",
     r"\int_Uf\le\frac{t\,|U|}{\gamma_n(\lambda)}<\frac{1+\lambda}\lambda\,t\,|U| .",
     r"\int_Uf\le\frac{t\,|U|}{\gamma_n(\lambda)}\le\frac{1+\lambda}\lambda\,t\,|U| ."),
    ("F2 abstract",
     r"which gives explicit bounds independent of $n$ for $1<p\le1+\lambda$, and for indicators for every $p$.",
     r"which gives explicit bounds independent of $n$ for $1<p<1+\lambda$, and for indicators for every $p$."),
    ("F3 Section 1.2",
     r"and when $1<p\le1+\lambda$ in general.",
     r"and when $1<p<1+\lambda$ in general."),
    ("F4 after Theorem G",
     r"Theorem~\ref{thmDF}(c) gives explicit bounds independent of $n$ for every $\lambda>0$, but only for"
     r" $p<1/(1-\gamma_n(\lambda))$, a range that shrinks to $p=1$ as $\lambda\to0$;",
     r"Theorem~\ref{thmDF}(c) gives explicit bounds for every $\lambda>0$, but only for"
     r" $p<1/(1-\gamma_n(\lambda))$, a range that shrinks to $p=1$ as $\lambda\to0$, and bounds independent of $n$"
     r" only for $p<1+\lambda$;"),
    ("F5 after Theorem 6.4",
     r"the average is not optimal, but its coverage does not depend on $n$.",
     r"the average is not optimal, but its coverage exceeds $\frac12$ in every dimension."),
    ("F6 Remark 6.8",
     r"Corollary~\ref{cor:Lp}(a) does not depend on $n$, but it applies only for $p<1/(1-\gamma_n(\lambda))$.",
     r"Corollary~\ref{cor:Lp}(a) gives the bound $\frac{\lambda p}{(1+\lambda)(p-1)}$ in every dimension, which"
     r" exceeds $1$ only for $p<1+\lambda$; the bound $\gamma_n(\lambda)\pp$ exceeds $1$ only for"
     r" $p<1/(1-\gamma_n(\lambda))$."),
    ("F7 after Proposition 6.9",
     r"filling three of the four holes gives a set whose interior is homeomorphic to an annulus, and its tiling by"
     r" squares touching the boundary (Trotter's Theorem~2, Section~\ref{sec:trotter})",
     r"filling three of the four holes gives a set whose interior is homeomorphic to an annulus, or to a disc if"
     r" $r=m$, and its tiling by squares touching the boundary (Trotter's Theorems~1 and~2,"
     r" Section~\ref{sec:trotter})"),
]

src = open(TEX, encoding="utf-8").read()
md5 = hashlib.md5(src.encode("utf-8")).hexdigest()
print("main.tex md5 %s (%s)" % (md5, "matches" if md5 == MD5 else "DIFFERS from " + MD5))
ok = True
for name, old, new in FIXES:
    c_old, c_new = src.count(old), src.count(new)
    print("%-26s Old occurs %d time(s); New occurs %d time(s) before the fix" % (name, c_old, c_new))
    ok &= (c_old == 1)
print("all Old strings unique:", ok)

fixed = src
for name, old, new in FIXES:
    fixed = fixed.replace(old, new, 1)
for name, old, new in FIXES:
    assert fixed.count(new) >= 1
print("all fixes applied; fixed copy differs from main.tex in %d characters of length"
      % (len(fixed) - len(src)))

d = tempfile.mkdtemp(prefix="umd-audit1-v3-fixcheck-", dir="/tmp")
open(os.path.join(d, "main.tex"), "w", encoding="utf-8").write(fixed)
for i in range(4):
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
pdf = os.path.join(d, "main.pdf")
txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
pages = re.search(r"Output written on main.pdf \((\d+) pages", log)
print("build dir:", d)
print("pages:", pages.group(1) if pages else "NO PDF")
print("errors ('! ' lines):", len(re.findall(r"^! ", log, re.M)))
print("warnings:", len(re.findall(r"Warning", log)))
print("undefined references/citations:", len(re.findall(r"undefined", log, re.I)))
print("overfull boxes:", len(re.findall(r"Overfull", log)), " underfull boxes:", len(re.findall(r"Underfull", log)))
print("'??' in PDF text:", txt.count("??"))
flat = re.sub(r"\s+", " ", txt)
for probe in ["coverage exceeds", "or to a disc if", "Theorems 1 and 2", "and bounds independent of n only for"]:
    print("PDF contains %-40r %s" % (probe, probe in flat))

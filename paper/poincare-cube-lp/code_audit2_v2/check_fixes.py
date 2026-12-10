#!/usr/bin/env python3
"""Check the Old/New pairs of AUDIT_paper_2_v2.md against main.tex and build patched copies.

For every pair: Old must occur exactly once in main.tex and New must not occur.
Then the required fixes (and, separately, required + optional fixes) are applied to
copies of main.tex in fresh directories under /tmp, each copy is built with four
pdflatex passes, and the logs are scanned for errors, warnings, overfull boxes,
undefined references and '??' in the extracted text.  main.tex is never modified.

Usage: python3 check_fixes.py   (from any directory)
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "..", "main.tex")

REQUIRED = [
    (
        "R1 (Proposition 8.11, definition of delta_1)",
        r"The conditions ``for small $\delta$'' depend only on $c_1$, $C_4$ and $\eps_2$, which gives $\delta_1$.",
        r"So the proposition holds with $\delta_1=\min\{0.1,\delta_B,c_1/(2C_4^2),\delta_2\}$, where $\delta_2>0$ depends only on $c_1$, $C_4$ and $\eps_2$ and is such that the two conditions ``for small $\delta$'' hold for $\delta\le\delta_2$.",
    ),
    (
        "R2 (Marks paragraph, which versions of Section 8 are given)",
        r"Remark~\ref{rem:boolean}(c), the lemmas of Section~\ref{sec:gauss} named above), the version given here is a blind reconstruction's.",
        r"Remark~\ref{rem:boolean}(c), Theorem~\ref{thm:ehrhard}, Lemmas~\ref{lem:G-pointwise}--\ref{lem:G-spikes} and~\ref{lem:G-blowup}, Proposition~\ref{prop:G-global}), the version given here is a blind reconstruction's; Lemmas~\ref{lem:G-affine} and~\ref{lem:G-linear} and Proposition~\ref{prop:G-meanzero} are the write-up's, and the blind reconstructions proved versions of them with other constants.",
    ),
]

OPTIONAL = [
    (
        "O1 (Organization: mention Problem 9.1)",
        r"Section~\ref{sec:open} discusses Problem~\ref{prob:main} and the numerical evidence,",
        r"Section~\ref{sec:open} discusses Problem~\ref{prob:main}, the numerical evidence and Problem~\ref{prob:threshold},",
    ),
    (
        "O2 (Section 1.5: the linear-term bound is also a non-soft input)",
        r"The two inputs that are not soft are a bound for the affine functions $a+x$ (Lemma~\ref{lem:G-affine}) and a Gaussian Hardy inequality,",
        r"The inputs that are not soft are bounds for the affine functions $a+x$ and for the linear term (Lemmas~\ref{lem:G-affine} and~\ref{lem:G-linear}) and a Gaussian Hardy inequality,",
    ),
    (
        "O3 (Problem 9.1: say what p_* is)",
        r"Is $p_G=p_*$?",
        r"Is $p_G=p_*$, the crossover near $1.1156$ seen in the numerics?",
    ),
    (
        "O4 (Lemma 8.3 proof: sigma is the constant of Proposition D)",
        r"For $s=-\sigma\le-1$ and $u=1/\sigma$, $\mathcal Q(s)=\sigma^p[(1-u)^p-u^p+pu^{p-1}]$,",
        r"For $s=-r\le-1$ and $u=1/r$, $\mathcal Q(s)=r^p[(1-u)^p-u^p+pu^{p-1}]$,",
    ),
    ("O5a (Bob97 issue)", r"Ann. Probab. \textbf{25} (1997), 206--214.", r"Ann. Probab. \textbf{25} (1997), no.~1, 206--214."),
    ("O5b (Bor75 issue)", r"Invent. Math. \textbf{30} (1975), 207--216.", r"Invent. Math. \textbf{30} (1975), no.~2, 207--216."),
    (
        "O5c (CK01 issue)",
        r"Calc. Var. Partial Differential Equations \textbf{13} (2001), 1--18.",
        r"Calc. Var. Partial Differential Equations \textbf{13} (2001), no.~1, 1--18.",
    ),
    (
        "O5d (Ehr84 issue)",
        r"Ann. Sci. \'Ecole Norm. Sup. (4) \textbf{17} (1984), 317--332.",
        r"Ann. Sci. \'Ecole Norm. Sup. (4) \textbf{17} (1984), no.~2, 317--332.",
    ),
    ("O5e (ST74 issue)", r"J. Soviet Math. \textbf{9} (1978), 9--18.", r"J. Soviet Math. \textbf{9} (1978), no.~1, 9--18."),
]


def check_pairs(src, pairs):
    ok = True
    for name, old, new in pairs:
        n_old, n_new = src.count(old), src.count(new)
        good = n_old == 1 and n_new == 0
        ok &= good
        print(f"  {'OK  ' if good else 'FAIL'} {name}: Old occurs {n_old}x, New occurs {n_new}x")
    return ok


def apply(src, pairs):
    for _, old, new in pairs:
        assert src.count(old) == 1
        src = src.replace(old, new)
    for _, _, new in pairs:
        assert src.count(new) == 1
    return src


def build(tex, label):
    d = tempfile.mkdtemp(prefix=f"a2v2-fixed-{label}-", dir="/tmp")
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(tex)
    for _ in range(4):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
            cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    stats = {
        "errors": len(re.findall(r"^! ", log, re.M)),
        "warnings": len(re.findall(r"Warning", log)),
        "overfull": len(re.findall(r"Overfull", log)),
        "underfull": len(re.findall(r"Underfull", log)),
        "undefined": len(re.findall(r"undefined", log, re.I)),
        "rerun": len(re.findall(r"Rerun to get|Please rerun|may have changed", log)),
    }
    pdf = os.path.join(d, "main.pdf")
    stats["pdf"] = os.path.exists(pdf)
    if stats["pdf"] and shutil.which("pdftotext"):
        subprocess.run(["pdftotext", pdf, os.path.join(d, "main.txt")], check=False)
        stats["qq"] = open(os.path.join(d, "main.txt"), errors="replace").read().count("??")
        pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
        stats["pages"] = int(pages.group(1)) if pages else None
    clean = stats["pdf"] and not any(stats[k] for k in ("errors", "warnings", "overfull", "undefined", "rerun")) and not stats.get("qq")
    print(f"  build [{label}] in {d}: {stats} -> {'CLEAN' if clean else 'NOT CLEAN'}")
    return clean


def main():
    src = open(MAIN).read()
    print("Required fixes:")
    ok_r = check_pairs(src, REQUIRED)
    print("Optional suggestions:")
    ok_o = check_pairs(src, OPTIONAL)
    if not ok_r:
        sys.exit(1)
    ok_b = build(apply(src, REQUIRED), "required")
    if ok_o:
        ok_b &= build(apply(src, REQUIRED + OPTIONAL), "required+optional")
    sys.exit(0 if ok_b and ok_o else 1)


if __name__ == "__main__":
    main()

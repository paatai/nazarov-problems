"""Audit 2, version 5: check the required fixes of AUDIT_paper_2_v5.md.

Each Old string must occur exactly once in main.tex.  All fixes are applied to a copy in a fresh
temporary directory, which is built with four pdflatex passes; the log must show no error, no
LaTeX/package warning (the infwarerr banner is not a warning), no overfull or underfull box and no
undefined reference, and the text of the PDF must contain no '??'.  main.tex itself is not modified.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

MAIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'main.tex')

FIXES = [
    (  # R1: section 9.10, the polygons of check_E.py (5 to 11 half-planes, at most six vertices each)
        r"On $200$ random convex polygons with $5$ to $11$ edges, the one-sided difference quotients of $\rho$ agree with Lemma~\ref{lem:G1}(a) to relative error $2.2\times10^{-9}$ at random directions and $1.2\times10^{-6}$ at the $1188$ vertex directions.",
        r"On $200$ random convex polygons, each the intersection of $5$ to $11$ random half-planes, the central difference quotients of $\rho$ at random directions and the one-sided ones at $1188$ vertex directions agree with Lemma~\ref{lem:G1}(a) to relative errors $2.2\times10^{-9}$ and $1.2\times10^{-6}$.",
    ),
    (  # R2: section 9.10, the counts and maxima of r4_checks.py
        r"one-sided derivatives of $300$ random polygons, with discrepancies of at most $1.3\times10^{-19}$ and $4.2\times10^{-20}$, and for $240$ derivatives of $40$ random smooth bodies, with discrepancies of at most $2.6\times10^{-31}$;",
        r"one-sided derivatives of $283$ and $287$ random polygons, with discrepancies of at most $1.32\times10^{-19}$ and $4.19\times10^{-20}$, and for $240$ derivatives of $40$ random smooth bodies, with discrepancies of at most $2.53\times10^{-31}$;",
    ),
    (  # R3: section 9.10, step (ii) of the proof of Theorem 8.6 (per-body maxima go down to 0.50)
        r"showed no violation, with largest ratios of the two sides between $0.54$ and $0.93$.",
        r"showed no violation; the largest ratio of the two sides was $0.93$.",
    ),
    (  # R4: section 11, four scripts of the fifth pass, all printing their output
        r"for these three scripts the output is the printed output.",
        r"for these four scripts the output is the printed output.",
    ),
]


def main():
    src = open(MAIN, encoding='utf-8').read()
    ok = True
    for k, (old, new) in enumerate(FIXES, 1):
        n_old = src.count(old)
        n_new = src.count(new)
        print(f"R{k}: Old occurs {n_old} time(s), New occurs {n_new} time(s) in main.tex")
        ok &= (n_old == 1 and n_new == 0)
    patched = src
    for old, new in FIXES:
        patched = patched.replace(old, new, 1)
    d = tempfile.mkdtemp(prefix='bp5v5_audit2_fixes_')
    with open(os.path.join(d, 'main.tex'), 'w', encoding='utf-8') as f:
        f.write(patched)
    for i in range(4):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
                           cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"pass {i + 1}: exit code {r.returncode}")
        ok &= r.returncode == 0
    log = open(os.path.join(d, 'main.log'), encoding='latin-1').read()
    errors = len(re.findall(r'^!', log, re.M))
    warnings = [l for l in log.splitlines() if re.search(r'warning', l, re.I) and 'infwarerr' not in l]
    boxes = len(re.findall(r'(Overfull|Underfull) \\[hv]box', log))
    undef = len(re.findall(r'undefined', log, re.I))
    subprocess.run(['pdftotext', 'main.pdf', 'main.txt'], cwd=d, check=True)
    txt = open(os.path.join(d, 'main.txt'), encoding='utf-8', errors='replace').read()
    pages = subprocess.run(['pdfinfo', 'main.pdf'], cwd=d, capture_output=True, text=True).stdout
    pages = re.search(r'Pages:\s+(\d+)', pages).group(1)
    print(f"errors {errors}, warnings {len(warnings)}, over/underfull boxes {boxes}, "
          f"'undefined' {undef}, '??' in PDF text {txt.count('??')}, pages {pages}")
    for l in warnings:
        print('   ', l)
    ok &= errors == 0 and not warnings and boxes == 0 and undef == 0 and '??' not in txt
    print('build directory:', d)
    print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
    if ok:
        shutil.rmtree(d)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())

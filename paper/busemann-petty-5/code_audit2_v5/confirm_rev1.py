"""Audit 2, version 5: confirmation of revision 1 (commit d668d8d3).

1. The audited source (commit 7bdacedb, read with `git show`) with exactly the seven replacements of revision 1
   applied (R1-R4 of audit 2, taken from check_fixes_v5.py, and R1-R3 of audit 1) must equal the current main.tex
   byte for byte; each Old must occur exactly once in the audited source.
2. A fresh four-pass build of main.tex: no error, no warning other than the infwarerr banner, no overfull or
   underfull box, no undefined reference, no '??'; the PDF text must equal that of the working-tree main.pdf.
Read only: no git write, main.tex and main.pdf are not modified.
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from check_fixes_v5 import FIXES as AUDIT2  # noqa: E402

AUDIT1 = [
    (r"We adopt from it this formula, Lemma~\ref{lem:mono}(b) with its proof, and its proof of Theorem~\ref{thm:n4ends}, which bounds the angle between a normal near the equatorial normal and its support point by Lemma~\ref{lem:n4est}(a); the proofs of Lemmas~\ref{lem:G1}, \ref{lem:G2} and~\ref{lem:n4est} and of Theorem~\ref{thm:n4interior} follow the write-up,",
     r"We adopt from it this formula, Lemma~\ref{lem:mono}(b) with its proof, its proof of Lemma~\ref{lem:G2}, in which Lemma~\ref{lem:G1}(b) replaces a mean value inequality for one-sided derivatives, and its proof of Theorem~\ref{thm:n4ends}, which bounds the angle between a normal near the equatorial normal and its support point by Lemma~\ref{lem:n4est}(a); the proofs of Lemmas~\ref{lem:G1} and~\ref{lem:n4est} and of Theorem~\ref{thm:n4interior} follow the write-up,"),
    (r"Theorem~\ref{thm:crossings} for $k=1$, through Lemmas~\ref{lem:normals}, \ref{lem:crossing}, \ref{lem:quadrant} and~\ref{lem:rolle}",
     r"Theorem~\ref{thm:crossings} for $k=1$, through Lemmas~\ref{lem:normals}, \ref{lem:crossing}, \ref{lem:quadrant}, \ref{lem:intform} and~\ref{lem:rolle}"),
    (r"the side used by every ingredient of the proof of Theorem~\ref{thm:n4interior}, reran the script of the write-up, and tested",
     r"the side used by every ingredient of the proof of Theorem~\ref{thm:n4interior}, checked the numerics of the write-up, and tested"),
]


def md5(path):
    return hashlib.md5(open(path, 'rb').read()).hexdigest()


def main():
    ok = True
    old = subprocess.run(['git', 'show', '7bdacedb:paper/busemann-petty-5/main.tex'], cwd=PAPER,
                         capture_output=True, check=True).stdout.decode('utf-8')
    cur = open(os.path.join(PAPER, 'main.tex'), encoding='utf-8').read()
    print('main.tex md5', md5(os.path.join(PAPER, 'main.tex')), '; main.pdf md5', md5(os.path.join(PAPER, 'main.pdf')))
    patched = old
    for name, fixes in (('audit 2', AUDIT2), ('audit 1', AUDIT1)):
        for k, (o, n) in enumerate(fixes, 1):
            c_old, c_new = old.count(o), cur.count(n)
            print(f'{name} R{k}: Old occurs {c_old} time(s) in the audited source; New occurs {c_new} time(s) in main.tex')
            ok &= c_old == 1 and c_new == 1
            patched = patched.replace(o, n, 1)
    same = patched == cur
    print('audited source + the seven replacements == current main.tex:', same)
    ok &= same

    d = tempfile.mkdtemp(prefix='bp5v5_rev1_confirm2_')
    with open(os.path.join(d, 'main.tex'), 'w', encoding='utf-8') as f:
        f.write(cur)
    for i in range(4):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'], cwd=d,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        ok &= r.returncode == 0
    log = open(os.path.join(d, 'main.log'), encoding='latin-1').read()
    errors = len(re.findall(r'^!', log, re.M))
    warnings = [l for l in log.splitlines() if re.search(r'warning', l, re.I) and 'infwarerr' not in l]
    boxes = len(re.findall(r'(Overfull|Underfull) \\[hv]box', log))
    undef = len(re.findall(r'undefined', log, re.I))
    subprocess.run(['pdftotext', 'main.pdf', 'new.txt'], cwd=d, check=True)
    subprocess.run(['pdftotext', os.path.join(PAPER, 'main.pdf'), 'wt.txt'], cwd=d, check=True)
    new_txt = open(os.path.join(d, 'new.txt'), 'rb').read()
    wt_txt = open(os.path.join(d, 'wt.txt'), 'rb').read()
    info = subprocess.run(['pdfinfo', 'main.pdf'], cwd=d, capture_output=True, text=True).stdout
    pages = re.search(r'Pages:\s+(\d+)', info).group(1)
    q = new_txt.count(b'??')
    print(f'fresh build in {d}: errors {errors}, warnings {len(warnings)}, over/underfull boxes {boxes}, '
          f"'undefined' {undef}, '??' {q}, pages {pages}")
    print('PDF text of the fresh build == PDF text of the working-tree main.pdf:', new_txt == wt_txt)
    ok &= errors == 0 and not warnings and boxes == 0 and undef == 0 and q == 0 and pages == '45' and new_txt == wt_txt
    print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())

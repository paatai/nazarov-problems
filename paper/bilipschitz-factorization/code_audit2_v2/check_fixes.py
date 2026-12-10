#!/usr/bin/env python3
"""Paper audit 2 of version 2: check the required fixes of AUDIT_paper_2_v2.md.

1. main.tex has the audited md5.
2. Every Old string occurs exactly once in main.tex, and every New string occurs nowhere.
3. All fixes are applied to a copy in a fresh /tmp directory, which is built with 4 pdflatex passes;
   the log must have 0 errors, 0 warnings, no undefined references and no over/underfull boxes,
   and the text of the PDF must contain no '??'.
main.tex is only read. Run from any directory: python3 check_fixes.py
"""
import hashlib, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, '..', 'main.tex')
MD5 = '1747e5d02915d454606c7013f72b28a9'

FIXES = [
    ('R1a',
     r'the maxima are $0.85$ and $0.96$',
     r'the maxima are $0.85$ and $0.95$'),
    ('R1b',
     r'they are $1.99$ and $1.16$',
     r'they are $1.99$ and $1.15$'),
    ('R2a',
     r'Theorem~\ref{thm:B} and Propositions~\ref{prop:F} and~\ref{prop:lip} by the hostile audit of the first pass;',
     r'Theorem~\ref{thm:B}, Propositions~\ref{prop:F} and~\ref{prop:lip}, and parts (i)(b) and (ii) of '
     r'Theorem~\ref{thm:D} by the hostile audit of the first pass (the blind reconstruction of the first pass '
     r'checked only the form~(c) of $\mu_h$);'),
    ('R2b',
     r'\item[(b)] $c\,\overline{u_z}\in L^2_{\rm loc}(\D)$',
     r'\item[(b)] \onepass{} $c\,\overline{u_z}\in L^2_{\rm loc}(\D)$'),
    ('R2c',
     r'\item[(ii)] Conversely, for every measurable $c$ with (a) and (b)',
     r'\item[(ii)] \onepass{} Conversely, for every measurable $c$ with (a) and (b)'),
    ('R3',
     r'Lemma~\ref{lem:coeff} is elementary; the point is that its constants do not depend on $N$.',
     r'Lemma~\ref{lem:coeff} is elementary and new as far as we can tell; the point is that its constants do '
     r'not depend on $N$.'),
]


def main():
    src = open(TEX, encoding='utf-8').read()
    md5 = hashlib.md5(src.encode('utf-8')).hexdigest()
    print(f'main.tex md5 {md5} ({"matches" if md5 == MD5 else "DIFFERS FROM"} audited {MD5})')
    ok = md5 == MD5
    for name, old, new in FIXES:
        n_old, n_new = src.count(old), src.count(new)
        print(f'{name}: Old occurs {n_old} time(s), New occurs {n_new} time(s)')
        ok &= n_old == 1 and n_new == 0
    patched = src
    for name, old, new in FIXES:
        patched = patched.replace(old, new, 1)
    for name, old, new in FIXES:
        ok &= patched.count(new) == 1

    d = tempfile.mkdtemp(prefix='audit2v2_fixcheck_', dir='/tmp')
    open(os.path.join(d, 'main.tex'), 'w', encoding='utf-8').write(patched)
    print(f'patched copy in {d}, md5 {hashlib.md5(patched.encode("utf-8")).hexdigest()}')
    for i in range(4):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
                           cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f'pdflatex pass {i + 1}: exit {r.returncode}')
        ok &= r.returncode == 0
    log = open(os.path.join(d, 'main.log'), encoding='latin-1').read()
    counts = {
        'errors': len(re.findall(r'^! ', log, re.M)),
        'warnings': len(re.findall(r'Warning', log)),
        'undefined': len(re.findall(r'undefined', log, re.I)),
        'overfull': log.count('Overfull'),
        'underfull': log.count('Underfull'),
    }
    pages = re.search(r'Output written on main\.pdf \((\d+) pages?', log)
    txt = subprocess.run(['pdftotext', os.path.join(d, 'main.pdf'), '-'], capture_output=True,
                         text=True).stdout
    counts['??'] = txt.count('??')
    print('log counts:', counts, '| pages:', pages.group(1) if pages else None)
    ok &= all(v == 0 for v in counts.values())
    n_ack = txt.count('This work was done with')
    print(f'acknowledgment sentence occurs {n_ack} time(s)')
    ok &= n_ack == 1
    print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED')
    shutil.copy(os.path.join(d, 'main.log'), os.path.join(d, 'main_final.log'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())

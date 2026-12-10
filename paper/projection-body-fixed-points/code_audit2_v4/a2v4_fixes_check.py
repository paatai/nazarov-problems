#!/usr/bin/env python3
"""Paper auditor 2, version 4: each Old string of the proposed fixes must occur exactly once in main.tex;
applying all fixes (in a copy, never in place) must leave every Old replaced and every New present once."""
import sys

TEX = sys.argv[1] if len(sys.argv) > 1 else '../main.tex'
src = open(TEX, encoding='utf-8').read()

FIXES = [
    ('R1 abstract',
     r"with multipliers obtained from $143$ representatives by summing over the permutations of the $n-1$ collinear atoms,",
     r"with multipliers obtained from $143$ representatives by summing their distinct images under the permutations of the $n-1$ collinear atoms,"),
    ('R1 introduction',
     r"the multipliers are obtained from one list of $143$ representatives by summing over the permutations of the lines (Theorem~\ref{thm:uniform});",
     r"the multipliers are obtained from one list of $143$ representatives by summing their distinct images under the permutations of the lines (Definition~\ref{def:orbit} and Theorem~\ref{thm:uniform});"),
    ('R2 disclosure',
     r"the affine law of Lemma~\ref{lem:affine} and a finite check at $N=7,8$)",
     r"the affine law of Lemma~\ref{lem:affine} and a finite check at $N=7,8$ on the monomials with at most six indices)"),
    ('R3 one-pass marker, proof of Theorem 4.40',
     r"For $N=2,\dots,10$ the polynomials $Q^{(N)}$ were also expanded directly, with the same result (\S\ref{sec:code}).",
     r"For $N=2,\dots,10$ the polynomials $Q^{(N)}$ were also expanded directly, with the same result (\S\ref{sec:code}). This finite check, through $B_M=0$, is the blind reconstruction's, which also found the numbers $n_k$, the range of the total degrees and the bound $|J_\varepsilon|\le2$ for $\mathrm{At}_0$ and $\mathrm D_0$; the hostile audit proved the nonnegativity for $N\ge7$ by another finite check, $Q^{(7)}\ge0$ and $Q^{(8)}\ge Q^{(7)}$ coefficientwise on the monomials with indices in $\{1,\dots,7\}$, and checked the closed forms of the diffuse multipliers \onepass."),
    ('R4a first-version credits',
     r"Theorem~\ref{thmC} with the normal form $T=\diag(aU,b)$, Theorem~\ref{thmA} and Proposition~\ref{propD}.",
     r"Theorem~\ref{thmC} with the normal form $T=\diag(aU,b)$, Theorem~\ref{thmA} in the form of that version and Proposition~\ref{propD}."),
    ('R4b first-version credits',
     r"which sharpens the structure theorem to Theorem~\ref{thmA};",
     r"which sharpens the structure theorem to the form of Theorem~\ref{thmA} in that version;"),
]

ok = True
out = src
for name, old, new in FIXES:
    n_old = src.count(old)
    n_new = src.count(new)
    print(f'{name}: Old occurs {n_old} time(s); New occurs {n_new} time(s) before applying')
    ok = ok and n_old == 1 and n_new == 0
    out = out.replace(old, new)
for name, old, new in FIXES:
    ok = ok and out.count(new) == 1 and (old not in out or old in new)
print('ALL OLD STRINGS UNIQUE, ALL FIXES APPLY' if ok else 'PROBLEM WITH A FIX')
if len(sys.argv) > 2:
    open(sys.argv[2], 'w', encoding='utf-8').write(out)
    print('patched copy written to', sys.argv[2])
sys.exit(0 if ok else 1)

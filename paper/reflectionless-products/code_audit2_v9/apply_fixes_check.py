# Audit 2 (paper v9): check that each required-fix old string occurs exactly once in main.tex,
# and write a patched copy (for a test build only; main.tex itself is not modified).
import sys

SRC = '/workspace/paper/reflectionless-products/main.tex'
OUT = sys.argv[1]

FIXES = [
    ("R1",
     r"since $2-\frac1p\ge1$, it gives $\lambda\ge\min\{\frac14,\rho_\beta\min(1,\lambda')\}$.",
     r"since $2-\frac1p\ge1$, it gives $\lambda\ge\min\{\frac14,\rho_\beta\min(1,\lambda')\}$ if $\gamma_r\le\frac18$, as then $\rho_2(\gamma_r)\ge\rho_\beta$, while its proof gives $\lambda>\frac14$ if $\gamma_r>\frac18$."),
    ("R2",
     r"whose weights are multiples of the smallest one, $m$, the smallest ratio",
     r"whose weights are multiples of the smallest one, $m$, and add up to $1$ per period, the smallest ratio"),
    ("R3",
     r"in none of which the smallest ratio was at a gap between two particles of the smallest weight;",
     r"in none of which, apart from four random ones with equal weights, where all ratios equal $1$, the smallest ratio was at a gap between two particles of the smallest weight;"),
    ("R4",
     r"and the proofs of Lemma~\ref{lem:periodiccrit} and Theorem~\ref{thm:ND}, none of which carries a marker.",
     r"and the proofs of Lemma~\ref{lem:periodiccrit} and Theorem~\ref{thm:ND}; none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper."),
]

text = open(SRC, encoding='utf-8').read()
ok = True
for name, old, new in FIXES:
    n_old = text.count(old)
    n_new = text.count(new)
    print(f"{name}: old occurs {n_old} time(s); new occurs {n_new} time(s) before patching")
    ok &= (n_old == 1)
patched = text
for name, old, new in FIXES:
    patched = patched.replace(old, new, 1)
for name, old, new in FIXES:
    print(f"{name}: new occurs {patched.count(new)} time(s) after patching")
open(OUT, 'w', encoding='utf-8').write(patched)
print("ALL OLD STRINGS UNIQUE" if ok else "SOME OLD STRING NOT UNIQUE")

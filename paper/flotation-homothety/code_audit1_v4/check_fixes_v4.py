"""Paper audit 1, version 4: check that every Old string of the required fixes occurs exactly once in main.tex,
and write a patched copy to /tmp/audit1v4_fixed/main.tex (main.tex itself is not touched).

Run from paper/flotation-homothety/:  python3 code_audit1_v4/check_fixes_v4.py
"""
import os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'main.tex')
OUT = '/tmp/audit1v4_fixed/main.tex'

FIXES = [
    ('1a',
     r"and $\xi_3'\le15.9295$ (computed from the unrounded enclosures); for $\lambda_0=\frac12$ it gives $7.0782$, $1.9090$, $16.2878$ and $\xi_3'\le27.9884$.",
     r"and $\xi_3'\le15.9295$; for $\lambda_0=\frac12$ it gives $7.0782$, $1.9090$, $16.2878$ and $\xi_3'\le27.9884$. Both bounds for $\xi_3'$ are computed from the unrounded enclosures; computed from the rounded bounds, they would exceed the printed values in the last digit."),
    ('1b',
     r"with $\eta_0=\frac1{100}$; upper bounds are rounded up.",
     r"with $\eta_0=\frac1{100}$; upper bounds are rounded up. Each entry is computed from the unrounded enclosures of the constants it depends on, so recomputing an entry from the rounded entries can exceed it in the last digit (for instance $C_A'\le100.7514$ for $\lambda_0=\frac25$); this does not change $\Gamma_3$, $\gamma_3$ or $\gamma_2$."),
    ('2',
     r"of Lemma~\ref{lem:E3} with the constants $1.635$ and $1.703$, and of the fact that",
     r"of Lemma~\ref{lem:E3} with the constants $1.635$ and $1.703$ and the claim that its order $\lambda$ cannot be improved to $\lambda^2$, of Proposition~\ref{prop:rig3} for $\lambda_0=\frac25$ with $\Gamma_3=2.58\cdot10^{-4}$, and of the fact that"),
    ('3a',
     r"For $\Phi_0$ in place of $\Phi_\lambda$ the corresponding remainder is not tame in $C^3$,",
     r"\onepass\ For $\Phi_0$ in place of $\Phi_\lambda$ the corresponding remainder is not tame in $C^3$,"),
    ('3b',
     r"(f'f'''')(\cdot+\frac\pi2)$. At $\lambda>0$ the symbol",
     r"(f'f'''')(\cdot+\frac\pi2)$. \onepass\ At $\lambda>0$ the symbol"),
    ('3c',
     r"by the right-hand side of Problem~\ref{prob:tame} \onepass; this does not prove",
     r"by the right-hand side of Problem~\ref{prob:tame}; this does not prove"),
]

text = open(SRC, encoding='utf-8').read()
ok = True
for name, old, new in FIXES:
    n = text.count(old)
    print(f"fix {name}: Old occurs {n} time(s) in main.tex" + ("" if n == 1 else "  <-- NOT UNIQUE"))
    ok &= (n == 1)
patched = text
for name, old, new in FIXES:
    patched = patched.replace(old, new, 1)
for name, old, new in FIXES:
    ok &= (patched.count(new) == 1)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(patched)
print("all Old strings unique and all New strings present once in the patched copy:", ok)
print("patched copy written to", OUT)

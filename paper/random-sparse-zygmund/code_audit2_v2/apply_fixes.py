"""Auditor 2 (v2): check that every old text of the required fixes occurs exactly once in main.tex, apply the fixes
to a scratch copy (build_fixed/main.tex) and report leftovers. main.tex itself is not touched."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "main.tex")
OUT = os.path.join(HERE, "build_fixed")

FIXES = [
    ("F1a", r"Let $\cS_K(k)$ be the family of the sets $E_{D,B}$",
            r"Let $\mathcal G_K(k)$ be the family of the sets $E_{D,B}$"),
    ("F1b", r"Up to null sets, $\cS_1(2k)$ contains",
            r"Up to null sets, $\mathcal G_1(2k)$ contains"),
    ("F1c", r"every $E\in\cS_K(k)$ with $\mu(E)\ge m$, we have",
            r"every $E\in\mathcal G_K(k)$ with $\mu(E)\ge m$, we have"),
    ("F1d", r"$C(E,A_n)\le2/c_{s_{K+1}}(m)$ for every $E\in\cS_K(k)$",
            r"$C(E,A_n)\le2/c_{s_{K+1}}(m)$ for every $E\in\mathcal G_K(k)$"),
    ("F1e", r"holds for the family $\cS_K(k)$:",
            r"holds for the family $\mathcal G_K(k)$:"),
    ("F1f", r"for all $E\in\cS_K(k)$ with $\mu(E)>0$",
            r"for all $E\in\mathcal G_K(k)$ with $\mu(E)>0$"),
    ("F1g", r"let $E=E_{D,B}\in\cS_K(k)$ with",
            r"let $E=E_{D,B}\in\mathcal G_K(k)$ with"),
    ("F1h", r"for the Bohr-type sets of $\cS_K(k)$ with",
            r"for the Bohr-type sets of $\mathcal G_K(k)$ with"),
    ("F1i", r"they also cover the sets of $\cS_K(k)$ with",
            r"they also cover the sets of $\mathcal G_K(k)$ with"),
    ("F2a", r"For $D_1,D_2\le n$, Corollary~\ref{cor:poly}(c), with $k_0=2$ and $C_0=1$, gives the positive answer for these "
            r"sets with probability tending to one, and without Bourgain's theorem.",
            r"For $|D_1|,|D_2|\le n$, Corollary~\ref{cor:poly}(c), with $C_0=1$ and with $k_0=2$ for the boxes and $k_0=2k$ "
            r"for the unions of cells, gives the positive answer for these sets with probability tending to one, and without "
            r"Bourgain's theorem."),
    ("F2b", r"gives it with probability tending to one for $D_1,D_2\le n$.",
            r"gives it with probability tending to one for $|D_1|,|D_2|\le n$."),
    ("F3", r"What remains are sets that depend on $A_n$, have many more than $n^{2(1-p)}$ arcs, and are far from such Bohr "
           r"structure.",
           r"What remains are sets that depend on $A_n$, have more than $a_\eta(m)n^{2(1-p)-\eps}$ arcs, and are far from "
           r"such Bohr structure."),
]

text = open(SRC, encoding="utf-8").read()
ok = True
for name, old, new in FIXES:
    c = text.count(old)
    print(f"{name}: occurrences of old text = {c}")
    ok &= c == 1
fixed = text
for name, old, new in FIXES:
    fixed = fixed.replace(old, new, 1)
print("all old texts unique:", ok)
print(r"leftover '\cS_K' :", fixed.count(r"\cS_K"), r"; leftover '\cS_1(2k)':", fixed.count(r"\cS_1(2k)"),
      r"; leftover 'many more than $n^{2(1-p)}$ arcs, and are far':", fixed.count("many more than $n^{2(1-p)}$ arcs, and are far"),
      r"; leftover 'D_1,D_2\le n$':", fixed.count(r"$D_1,D_2\le n$"))
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "main.tex"), "w", encoding="utf-8").write(fixed)
print("wrote", os.path.join(OUT, "main.tex"))

"""Applies the required fixes R1-R6 (R3 in two parts) of AUDIT_paper_1_v2.md to a scratch copy of main.tex (build_fixed/main.tex).

Each old text must occur exactly once in main.tex. main.tex itself is not modified.
"""
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
src = (here.parent / "main.tex").read_text()

FIXES = [
    ("R1",
     r"$\rho(x,t)\le(320+34\gamma^{1/4})\|\rho_0\|_1$ for $t\ge1$ and $|x|\le1/\sqrt2$",
     r"$\rho(x,t)\le(320+34\gamma^{1/4})\|\rho_0\|_1$ for $\gamma\ge100$, $t\ge1$ and $|x|\le1/\sqrt2$"),
    ("R2",
     r"As $u\to0$, $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$, as for any diffusion with continuous coefficients, so the factor $u^{-1/2}$ cannot be removed.",
     r"As $u\to0$, $e^{H(0)}q_u(r_1,r_1)\ge u^{-1/2}/4$ for all small $u$, so the factor $u^{-1/2}$ cannot be removed. Indeed, let $J:=(r_1-\sqrt u,r_1+\sqrt u)$. By the Chapman--Kolmogorov equations, the symmetry of $q_{u/2}$ and the Cauchy--Schwarz inequality, $q_u(r_1,r_1)=\int q_{u/2}(r_1,y)^2\,m(dy)\ge\P_{r_1}(R_{u/2}\in J)^2/m(J)$. Here $m(J)\le e^{H(0)}\int_Jr\,dr=\sqrt{2u}\,e^{H(0)}$, since $H\le H(0)$; and $\P_{r_1}(R_{u/2}\in J)\to\P(|N|<1)>0.68$ for a standard Gaussian $N$, since $dR=b(R)\,dt+\sqrt2\,d\beta$ for a Brownian motion $\beta$, with $b$ bounded near $r_1$. As $0.68^2/\sqrt2>1/4$, the claim follows. (The sharp asymptotic $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$, standard for diffusions with continuous coefficients, is not proved here and is not used.)"),
    ("R3a",
     r"The audit re-derived every step and constant and reran independent numerics; it found no fatal or serious error.",
     r"The audit re-derived every step and constant of the proofs it was given and reran independent numerics; it found no fatal or serious error."),
    ("R3b",
     r"and a precise statement of what Conjecture~\ref{conj:F} still needs.",
     r"and a precise statement of what Conjecture~\ref{conj:F} still needs. Some proof details were written for this paper, and neither check saw them in this form: the measure form of Lemma~\ref{lem:H}(b), the a.e.\ form of~\eqref{eq:firstpassage} and its use in the proofs of Theorems~\ref{thm:G} and~\ref{thm:layer}, the constant $10.3$ in Corollary~\ref{cor:delay}, the formula for $C_F$ in Proposition~\ref{prop:Freduction}, and the scaling for $a>1$ in Remark~\ref{rem:conditional}."),
    ("R4",
     r"from $18.976$ at $\gamma=100$ to the limit $16$",
     r"from $18.975$ at $\gamma=100$ to the limit $16$"),
    ("R5",
     r"is $0.1901$, $0.1980$, $0.1985$ and $0.1995$, below $(2\sqrt{2\pi})^{-1}=0.19947$",
     r"is $0.19014$, $0.19799$, $0.19846$ and $0.19946$, below $(2\sqrt{2\pi})^{-1}=0.199471$"),
    ("R6",
     r"As $\mu s\to\infty$ the bound in the proof is $(C_2/\sqrt2+o(1))\gamma^{1/2}=(0.14105+o(1))\gamma^{1/2}$, the Gaussian value above, so the reduction loses nothing in this limit.",
     r"As $\mu s\to\infty$, the argument of the proof with $h=o(s)$ and $\mu h\to\infty$ in place of $h=1/\mu$ gives $(C_2/\sqrt2+o(1))\gamma^{1/2}=(0.14105+o(1))\gamma^{1/2}$, the Gaussian value above, so the reduction loses nothing in this limit."),
]

out = src
for tag, old, new in FIXES:
    n = src.count(old)
    if n != 1:
        sys.exit(f"{tag}: old text occurs {n} times")
    out = out.replace(old, new)
    print(f"{tag}: applied (old text unique)")

dst = here / "build_fixed"
dst.mkdir(exist_ok=True)
(dst / "main.tex").write_text(out)
print("wrote", dst / "main.tex")

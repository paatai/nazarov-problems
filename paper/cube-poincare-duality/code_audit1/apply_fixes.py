# Curated by Paata Ivanisvili
"""Audit 1.  All replacements proposed in AUDIT_paper_1.md.  Every old text must occur exactly once in main.tex.
usage: python3 apply_fixes.py IN.tex OUT.tex      (never writes to the paper folder by itself)"""
import sys

FIXES = [
# ---- 1 (MAJOR, credit): the bound pi/2 for Tg in L^q, 2 <= q <= infinity, is in BELP08
("1a", r"""The bound $|Tg|\le\frac\pi2\|g\|_\infty$ (Lemma~\ref{lem:sup}) is in \cite[\S3]{ILHV}; by duality it implies the inequality of \cite{BELP08} for $p=1$. The closest earlier form of Theorem~\ref{thm:dual} that we know is due to Zhang and Yang \cite[Theorem~2.5]{ZY}: if $q\ge2$ and $g$ is a real or complex function with $\E g=0$, then $\|\,|Tg|\,\|_q\le\frac\pi2\|g\|_q$. They write that ``no assertion is made that $\pi/2$ is optimal''. For real $g$""",
 r"""The closest earlier form of Theorem~\ref{thm:dual} that we know is due to Ben Efraim and Lust-Piquard: in our normalization, the proof of \cite[Theorem~5.1 in the arXiv version]{BELP08} (for $2$-convex spaces and the exponent $\beta=1$) gives $\|\,|Tg|\,\|_q\le\frac\pi2\|g\|_q$ for $2\le q\le\infty$ and all real or complex functions $g$ with $\E g=0$. Proofs without non-commutative methods are in \cite[\S3]{ILHV} for $q=\infty$ (Lemma~\ref{lem:sup}) and in \cite[Theorem~2.5]{ZY} for $2\le q<\infty$. By duality Lemma~\ref{lem:sup} implies the inequality of \cite{BELP08} for $p=1$. For real $g$"""),
("1b", r"""The following lemma is due to \cite[\S3]{ILHV}; we also need it for complex Hilbert spaces.""",
 r"""The following lemma is due to \cite{BELP08} and, with this proof, to \cite[\S3]{ILHV}; see Section~\ref{ss:credits}. We also need it for complex Hilbert spaces."""),
("1c", r"""Probab. Theory Related Fields \textbf{141} (2008), no.~3--4, 569--602.""",
 r"""Probab. Theory Related Fields \textbf{141} (2008), no.~3--4, 569--602; arXiv:math/0702233."""),
# ---- 2 (MINOR, credit): what INV17, INV18 dualize
("2", r"""For the martingale differences of $g$ it is the method of \cite{INV17,INV18}.""",
 r"""For the martingale differences of $g$ it corresponds to the method of \cite{INV17,INV18}, a Legendre transform of Bellman functions."""),
# ---- 3 (MINOR, notation): T_2 is the constant T_p for p = 2 in (1.2) and an operator in Section 8
("3a", r"""and $T_2=\wT P_{\ge2}$. We extend $T_2$ to a complex-linear operator""",
 r"""and $T_{\ge2}=\wT P_{\ge2}$. We extend $T_{\ge2}$ to a complex-linear operator"""),
("3b", r"""$\ \E|T_2f|^2\le\frac12\E|f|^2$ and $\ \|T_2f\|_\infty\le(1+\frac\pi2)\|f\|_\infty$.""",
 r"""$\ \E|T_{\ge2}f|^2\le\frac12\E|f|^2$ and $\ \|T_{\ge2}f\|_\infty\le(1+\frac\pi2)\|f\|_\infty$."""),
("3c", r"""By \eqref{eq:T}, $\E|T_2f|^2=\sum_{|S|\ge2}""", r"""By \eqref{eq:T}, $\E|T_{\ge2}f|^2=\sum_{|S|\ge2}"""),
("3d", r"""note that $T_2f=(0,Tf-""", r"""note that $T_{\ge2}f=(0,Tf-"""),
("3e", r"""\E\max(\alpha,|T_2f|)^\delta|T_2f|^2\le\tfrac12C_*^\delta""", r"""\E\max(\alpha,|T_{\ge2}f|)^\delta|T_{\ge2}f|^2\le\tfrac12C_*^\delta"""),
("3f", r"""Let $b=T_2f$; we may assume""", r"""Let $b=T_{\ge2}f$; we may assume"""),
("3g", r"""$\Theta(z)=\E\bigl[T_2f_z\cdot V^zb_0\bigr]$""", r"""$\Theta(z)=\E\bigl[T_{\ge2}f_z\cdot V^zb_0\bigr]$"""),
("3h", r"""|\Theta(z)|\le\|T_2f_z\|_\infty\,\mathcal N+\|T_2f_z\|_2\,\alpha^{1+\tau}""", r"""|\Theta(z)|\le\|T_{\ge2}f_z\|_\infty\,\mathcal N+\|T_{\ge2}f_z\|_2\,\alpha^{1+\tau}"""),
("3i", r"""If $s=0$, then $\wT g=T_2g$, and""", r"""If $s=0$, then $\wT g=T_{\ge2}g$, and"""),
("3j", r"""$b=\wT k=T_2k$.""", r"""$b=\wT k=T_{\ge2}k$."""),
# ---- 4 (MINOR): T_p is defined for 1 <= p <= 2 only
("4", r"""implies $T_p>0$ for every $p\ge1$; see""", r"""implies $T_p>0$ for $1\le p\le2$; see"""),
# ---- 5 (MINOR): Step 1 of Lemma 3.3, the contribution depends also on the region counts
("5", r"""that the contribution of an index $I$ to \eqref{eq:K} depends only on the regions of its entries.""",
 r"""that, for given region counts, the contribution of an index $I$ to \eqref{eq:K} depends only on the regions of its entries."""),
# ---- 6 (MINOR): repetition of a sentence of Section 1.2
("6", r""" For $p=1$ the value of $c_1=T_1$ is claimed in the unrefereed preprints \cite{HW,Tom}.""", r""""""),
# ---- 7 (MINOR): where the numerical evidence of Section 9.2 can be found
("7", r"""There is some numerical evidence, which we do not use in any proof.""",
 r"""There is some numerical evidence, which we do not use in any proof (the programs are in the folder \path{code_A/} of Section~\ref{ss:finite})."""),
# ---- 8 (MINOR): phi also returns listed vectors that happen to be zero, for example for A = B = {i}
("8a", r"""returns the non-zero vectors $\by_{\beta,I}(A,B)$ of Table~\ref{tab:vectors} and (V2)""",
 r"""returns the vectors $\by_{\beta,I}(A,B)$ listed in Table~\ref{tab:vectors} and (V2)"""),
("8b", r"""# the non-zero vectors y_{beta,I}(A,B)""", r"""# the vectors y_{beta,I}(A,B) that are listed"""),
]

if __name__ == "__main__":
    t = open(sys.argv[1], encoding="utf-8").read()
    for name, old, new in FIXES:
        assert t.count(old) == 1, (name, t.count(old))
    for name, old, new in FIXES:
        assert t.count(old) == 1, ("after earlier fixes", name, t.count(old))
        t = t.replace(old, new)
    assert "T_2" not in t
    open(sys.argv[2], "w", encoding="utf-8").write(t)
    print(len(FIXES), "replacements applied; every old text occurred exactly once")

# Curated by Paata Ivanisvili
"""Applies the replacements of AUDIT_paper_1.md to main.tex (md5 63da7878e1b57bd3c8294f5d276ff497).
usage: python3 make_fixes.py main.tex new.tex      every old text must occur exactly once"""
import sys
FIX = []


def fix(name, old, new):
    FIX.append((name, old, new))


fix("m1 abstract: the case s<3 is quoted",
r"""The proof uses an explicit function of the three vertices of a triangle, which contains a power of the area.""",
r"""For $s<3$ the $s$-Riesz transform alone suffices; this is proved in a companion paper. The proof for $s>3$ uses an explicit function of the three vertices of a triangle, which contains a power of the area.""")

fix("m2 credit for the qualitative statement",
r"""The following qualitative consequence is known for the $s$-Riesz transform alone if $0<s<1$ or $d-1<s<d$, and for the pairs $(s,d)$ in \cite{RSF,SFR}; see \cite[Section~1.1]{RSF}.""",
r"""The following qualitative consequence is known for the $s$-Riesz transform alone if $0<s<1$ \cite{MPV05} or $d-1<s<d$ \cite{ENV14,JNRT20}, and for the pairs $(s,d)$ in \cite{RSF,SFR}; see \cite[Section~1.1]{RSF}.""")

fix("m3 integers",
r"""We do not know whether, for all integers $1<s<d$, the boundedness of all homogeneous odd operators implies this condition.""",
r"""The boundedness of the $s$-Riesz transform alone implies this condition if $s=d-1$ \cite[Theorem~1.2]{DT26}, and also if $d\le53$ or $\min\{s,d-s\}\le13$ \cite[Theorem~1.6(c)]{RSF}, \cite[Theorem~1.8(d)]{SFR}. For the other integers $1<s<d$ we do not know whether the boundedness of all homogeneous odd operators implies it.""")

fix("m4 class of kernels in JNT18",
r"""where $\ph\in C^\infty(0,\infty)$ and $|\ph^{(k)}(t)|\le C_kt^{-k}$.""",
r"""where $\ph\in C^\infty([0,\infty))$ and $|\ph^{(k)}(t)|\le C_kt^{-k}$ for all $k\ge0$.""")

fix("m5 second source for Section 4",
r"""Similar results are \cite[Theorem~3.1]{JNT18} and \cite[Theorem~1.1]{CPT16}. We give the proof for completeness.""",
r"""Similar results are \cite[Theorem~3.1]{JNT18} and \cite[Theorem~1.1]{CPT16}. (One can also deduce Corollary~\ref{cor:lower} from \cite[Theorem~3.1]{JNT18}, which concerns the square function with the single kernel $u\,\ph(|u|)$, where $\ph$ is a smooth cut-off function: apply it to the convolution of $\nu$ with a smooth probability density supported in $B(0,\delta)$, and use the terms with $l=1$ in \eqref{eq:squares}.) We give a proof for completeness.""")

fix("m6 Lemma 6.1, the sine of the angle is a metric",
r"""For $e,e'\in S$ the number $\sin\angle(e,e')$ depends only on the lines $\R e$ and $\R e'$.""",
r"""For $e,e'\in S$ the number $\sin\angle(e,e')$ depends only on the lines $\R e$ and $\R e'$, and it is a metric on the set of these lines.""")

fix("m7 Lemma 3.3, definition of Q",
r"""By Lemma~\ref{lem:sizeB}(c) $B_x(y,z)$ is integrable over $\{p>\delta,\,q>\delta\}$ with respect to $d\nu^3$.""",
r"""By Lemma~\ref{lem:sizeB}(c) $B_x(y,z)$ is integrable over $\{p>\delta,\,q>\delta\}$ with respect to $d\nu^3$, and \eqref{eq:Q} converges absolutely for every $x$.""")

fix("m8 Lemma 7.3, limit",
r"""As $\eps\to0$, the right side tends to at least $\frac12(2\varrho)^{1-s}\mu(B)^2$, because $\mu$ has no atoms.""",
r"""As $\eps\to0$, the lower limit of the right side is at least $\frac12(2\varrho)^{1-s}\mu(B)^2$, because $\mu$ has no atoms.""")

fix("m9 unused macro",
"\\DeclareMathOperator{\\im}{Im}\n", "")

fix("bibliography: DT26",
r"""\bibitem{Dav91}""",
r"""\bibitem{DT26}
D.~D{\fontencoding{T1}\selectfont\k{a}}browski and X.~Tolsa, \emph{The measures with $L^2$-bounded Riesz transform and the Painlev\'e problem}, Mem. Amer. Math. Soc. \textbf{321} (2026), no.~1634; arXiv:2402.08615.

\bibitem{Dav91}""")

fix("bibliography: ENV14",
r"""\bibitem{GS19}""",
r"""\bibitem{ENV14}
V.~Eiderman, F.~Nazarov and A.~Volberg, \emph{The $s$-Riesz transform of an $s$-dimensional measure in $\mathbb R^2$ is unbounded for $1<s<2$}, J. Anal. Math. \textbf{122} (2014), 1--23; arXiv:1109.2260.

\bibitem{GS19}""")

if __name__ == "__main__":
    t = open(sys.argv[1], encoding="utf-8").read()
    for name, old, new in FIX:
        k = t.count(old)
        print(f"{name}: occurs {k} time(s)")
        assert k == 1
    for name, old, new in FIX:
        assert t.count(old) == 1, name
        t = t.replace(old, new)
    open(sys.argv[2], "w", encoding="utf-8").write(t)

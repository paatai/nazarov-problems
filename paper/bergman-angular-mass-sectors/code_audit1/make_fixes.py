# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bergman-angular-mass-sectors.
# Usage: python3 make_fixes.py <old main.tex> <new main.tex> [tag ...]
# Every old text must occur exactly once.
import sys

FIXES = [
    ("m1", r"""explicit constants for $\eps>83.70^\circ$ are in \cite{Iva}.
""", r"""explicit constants for $\eps>83.70^\circ$ are in \cite{Iva}. For $p=1$ and every $\beta>-1$ P\'erez-Gonz\'alez and Ramos Fern\'andez proved the inequality of Theorem~\ref{t:weights}(a) for some $\eps<\pi/2$, which depends on $\beta$, and all $f\in A^1_\beta$ with $f(0)=0$ (\cite{PR3}, as quoted in \cite{CR}).
"""),
    ("m1", r"""As far as we know, Theorem~\ref{t:main}, Theorem~\ref{t:weights}(a) for functions that are not univalent, and Corollary~\ref{c:extremal} are new.
""", r"""As far as we know, Theorem~\ref{t:main}, Theorem~\ref{t:weights}(a) and Corollary~\ref{c:extremal} are new, except for the special cases of Theorem~\ref{t:main} and Theorem~\ref{t:weights}(a) listed above.
"""),
    ("m1", r"""\begin{thebibliography}{99}

""", r"""\begin{thebibliography}{99}

\bibitem{CR}
R.~E.~Castillo and J.~C.~Ramos Fern\'andez, \emph{On the angular distribution of mass by Besov functions}, Bull. Belg. Math. Soc. Simon Stevin \textbf{14} (2007), no.~2, 303--310.

"""),
    ("m1", r"""J. Aust. Math. Soc. \textbf{86} (2009), no.~2, 233--247.

""", r"""J. Aust. Math. Soc. \textbf{86} (2009), no.~2, 233--247.

\bibitem{PR3}
F.~P\'erez-Gonz\'alez and J.~C.~Ramos Fern\'andez, \emph{On dominating sets for Bergman spaces}, Bergman Spaces and Related Topics in Complex Analysis, Contemp. Math., vol.~404, Amer. Math. Soc., Providence, RI, 2006, 175--186.

"""),
    ("m2", r"""the inequality with $|f|^p(1-|z|^2)^\beta$ in place of $|f|$ holds if and only if $p(2-2\eps/\pi)<2+\beta$, and the condition is the same for univalent functions.""",
     r"""the inequality with $|f|^p(1-|z|^2)^\beta$ in place of $|f|$ holds, for all such $f$ with a finite right-hand side, if and only if $p(2-2\eps/\pi)<2+\beta$, and the condition is the same for univalent functions."""),
]


def main():
    src, dst = sys.argv[1:3]
    tags = set(sys.argv[3:])
    s = open(src, encoding="utf8").read()
    for tag, old, new in FIXES:
        n = s.count(old)
        assert n == 1, (tag, n, old[:80])
        if not tags or tag in tags:
            s = s.replace(old, new)
    open(dst, "w", encoding="utf8").write(s)


main()

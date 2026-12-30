# Curated by Paata Ivanisvili
# Paper audit 2 of N130, part III (version 0.96): proposed corrections, each old text must occur exactly once.
# usage: python3 fixes.py main.tex patched.tex
import sys
F = []


def fix(n, old, new):
    F.append((n, old, new))


fix("1", r"""If one of the two conditions holds on the whole line, then the answer to (Q1) is yes \cite[Theorem~C]{SHARP}. If one of the two exceptional sets is an interval $(-a,0)$, then the answer is yes with a sharp constant \cite{SOU}.""",
    r"""If one of the two conditions holds on the whole line, then the answer to (Q1) is yes for exceptional sets whose measures tend to infinity with $M$ \cite[Theorem~C]{SHARP}. The same is true, with a sharp constant, if one of the two exceptional sets is an interval $(-a,0)$ \cite{SOU}.""")
fix("2", r"""The polynomial approximation at $x\approx-r$ needs a bound for the density at all $\xi$, also at $\xi>0$, where nothing is known.""",
    r"""The polynomial approximation at $\xi\approx-r$ needs a bound for the density at all $x$, also at $x>0$, where nothing is known.""")
fix("3", r"""because of the logarithms in (ii): products""", r"""because of the logarithms in condition (ii) of Theorem~\ref{t:C}: products""")
fix("4", r"""$|f_1(-n+\tau)|\le C_\eta e^{-(2\pi-\eta)n|\tau|}$""", r"""$|f_1(-n+\tau)|\le\frac{C_\eta}ne^{-(2\pi-\eta)n|\tau|}$""")
fix("5", r"""It rests on a coefficient theorem for the Hardy space of the disc \cite[Corollary~B]{SHARP}, which is also the main tool for the case in which one of the two conditions holds on the whole line.""",
    r"""It rests on a coefficient theorem for the Hardy space of the disc \cite[Corollary~B]{SHARP}. This is a consequence of \cite[Theorem~A]{SHARP}, which is the main tool for the case in which one of the two conditions holds on the whole line.""")
fix("6", r"""By \eqref{eq:N}, and since $\ell^2$ is smaller than every power of $e^{N/10}$, this is at most $\frac12\eps_0$ for large $M$.""",
    r"""By \eqref{eq:N}, and since every fixed multiple of $\ell^2$ is at most $e^{N/10}$ for large $M$, this is at most $\frac12\eps_0$.""")
fix("7a", r"""Another case are \emph{critical chains}: suppose""", r"""Another case is that of \emph{critical chains}: suppose""")
fix("7b", r"""Left are the functions for which, for all large $M$, the critical scales are so many that they cannot be covered as in Theorem~\ref{t:C}.""",
    r"""What is left are the functions for which, for all large $M$, there are too many critical scales to cover them as in Theorem~\ref{t:C}.""")
fix("7c", r"""Let $x$ be of the size $-r$, $r\ge r_0$.""", r"""Let $x\approx-r$ with $r\ge r_0$.""")
fix("7d", r"""for $\xi$ of the size $-r$ and $|x|\le8r$""", r"""for $\xi\approx-r$ and $|x|\le8r$""")

fix("8", r"""\bibitem{Mal} B.~Malman, \emph{Spectral clumping for functions decreasing rapidly on a half-line}, arXiv:2310.20188 (2023).""",
    r"""\bibitem{Mal} B.~Malman, \emph{Spectral clumping for functions and distributions decreasing rapidly on a half-line}, Amer. J. Math., to appear; arXiv:2310.20188 (there with the title \emph{Spectral clumping for functions decreasing rapidly on a half-line}).""")

if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for n, o, w in F:
        c = s.count(o)
        print("fix %-3s occurrences %d, line %d" % (n, c, s[:s.find(o)].count("\n") + 1))
        assert c == 1
        s = s.replace(o, w)
    open(sys.argv[2], "w").write(s)

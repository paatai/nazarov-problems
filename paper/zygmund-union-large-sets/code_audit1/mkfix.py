# Curated by Paata Ivanisvili
"""Builds the corrected main.tex from draft 1 and prints the unified diff (fixes.diff).

usage:  python3 mkfix.py <main.tex of draft 1> <corrected file> > fixes.diff
Every old text has to occur exactly once.
"""
import difflib
import sys

R = []

# M1: credit to Bonami (sums with few digits, fixed sets E)
R.append((
r"""For $d=1$ and sequences with $N_{j+1}\ge(2D+2)N_j$ the numbers $R(\Lambda)$ are bounded in terms of $D$, and the estimates follow from \eqref{eq:naz}. For $d\ge2$ the sets $\Lambda$ in Theorem~\ref{thm:chain} are $\Lambda(4)$-sets (Lemma~\ref{lem:four}), and for each fixed $E$ the finiteness of $C(E,\Lambda)$ follows from Mikheev's theorem; see \cite{Hare} for extensions of this theorem to other groups. The point of the theorems is that the bound depends on $E$ only through $\mu(E)$.""",
r"""For $d=1$ and sequences with $N_{j+1}\ge(2D+2)N_j$ the numbers $R(\Lambda)$ are bounded in terms of $D$, and the estimates follow from \eqref{eq:naz}. Sums with more digits were studied by Bonami \cite{Bon}, for fixed sets $E$. Let $\Lambda$ be the set of all sums $\pm N_{j_1}\pm\dots\pm N_{j_d}$ with $j_1>\dots>j_d$. If $N_{j+1}\ge2N_j$ for all $j$, then $\Lambda$ is a $\Lambda(p)$-set for every $p>2$ \cite[Chapter~II, Corollary~4]{Bon}; the proof uses Riesz products and an average over phases, as our proof of Lemma~\ref{lem:four}. If $N_{j+1}\ge3N_j$ for all $j$, then $C(E,\Lambda)<\infty$ for every $E$ with $\mu(E)>0$ \cite[Chapter~IV, Theorem~5]{Bon}, and there is an analogue for polynomials in infinitely many variables $z_j$ \cite[Chapter~IV, Theorem~6]{Bon}; Bonami writes that this chapter owes much to Y.~Meyer. Our proof of Lemma~\ref{lem:unique} follows the same pattern: induction on the number of digits, and small translations of $E$. In general the sets $\Lambda$ in Theorem~\ref{thm:chain} are $\Lambda(4)$-sets (Lemma~\ref{lem:four}), and for each fixed $E$ the finiteness of $C(E,\Lambda)$ follows from Mikheev's theorem; see \cite{Hare} for extensions of this theorem to other groups. The point of Theorems~\ref{thm:digits} and~\ref{thm:chain} is that the bound depends on $E$ only through $\mu(E)$."""))
R.append((
r"""\bibitem{CW}
A.~Carbery""",
r"""\bibitem{Bon}
A.~Bonami, \emph{\'Etude des coefficients de Fourier des fonctions de $L^p(G)$}, Ann. Inst. Fourier (Grenoble) \textbf{20} (1970), no.~2, 335--402.

\bibitem{CW}
A.~Carbery"""))

# m1: what is used of f_n in Section 7.3
R.append((
r"""In the sequel we use only \eqref{eq:keep} and $\|f_n\|\le1$.""",
r"""In the sequel we use only \eqref{eq:keep}, $\|f_n\|\le1$ and $\|f_n\|\to1$."""))

# m2: Ullrich has the logarithmic form, Favorov negative moments
R.append((
r"""For linear sums $\sum_ja_jz_j$ the estimate is known, also with vectors $a_j$ (Ullrich \cite{Ull}, Favorov \cite{Fav}). Ullrich also noted a logarithmic form for sums""",
r"""For linear sums $\sum_ja_jz_j$ the estimate is known, also with vectors $a_j$: Ullrich \cite{Ull} proved a logarithmic form, and Favorov \cite{Fav} bounded negative moments, which gives a power of $\eps$. Ullrich also noted the logarithmic form for sums"""))

# m3: Theorem 5 uses Proposition 4.5, not Theorem 7
R.append((
r"""Theorems~\ref{thm:digits} and~\ref{thm:chain} are based on an estimate for polynomials in many independent variables. Let $\Pb$""",
r"""Theorem~\ref{thm:digits} is based on an estimate for polynomials in many independent variables, and the proof of Theorem~\ref{thm:chain} uses a more general form of it (Proposition~\ref{prop:top}). Let $\Pb$"""))

# m4: which form of the inequality of Carbery and Wright is needed
R.append((
r"""the estimate follows from the inequality of Carbery and Wright \cite{CW} for polynomials on a cube, if one replaces the exponentials by Taylor polynomials, and this would be enough""",
r"""the estimate follows from the inequality of Carbery and Wright \cite[Theorem~2]{CW} for polynomials on a cube, if one replaces the exponentials by Taylor polynomials (one uses the case $q=1$, in which the constant does not grow with the degree), and this would be enough"""))

# m5: definition of a Lambda(p)-set
R.append((
r"""because $\Lambda_1\cup\Lambda_2$ is a $\Lambda(4)$-set and Mikheev's theorem \cite{Mik} applies, see \cite[Section~3.4]{N93}. So the question is""",
r"""because $\Lambda_1\cup\Lambda_2$ is a $\Lambda(4)$-set and Mikheev's theorem \cite{Mik} applies, see \cite[Section~3.4]{N93}. (For $p>2$ a set $\Lambda$ is called a $\Lambda(p)$-set if $\|f\|_p\le C\|f\|$ for all trigonometric polynomials $f$ with $\spec f\subset\Lambda$, with a constant $C$.) So the question is"""))


def main():
    s = open(sys.argv[1], encoding="utf-8").read()
    t = s
    for a, b in R:
        assert s.count(a) == 1 and t.count(a) == 1, a[:80]
        t = t.replace(a, b)
    open(sys.argv[2], "w", encoding="utf-8").write(t)
    sys.stdout.writelines(difflib.unified_diff(s.splitlines(True), t.splitlines(True),
                                               "a/main.tex", "b/main.tex"))


if __name__ == "__main__":
    main()

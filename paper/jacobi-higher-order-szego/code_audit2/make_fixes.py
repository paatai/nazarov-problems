# Curated by Paata Ivanisvili
"""Applies the replacements of AUDIT_paper_2.md to main.tex (md5 155dfc95156e87b18ca1ab3b9e3814f7).
usage: python3 make_fixes.py main.tex new.tex      every old text must occur exactly once"""
import sys
FIX = []
def fix(name, old, new):
    FIX.append((name, old, new))

fix("m1 abstract",
r"""For matrices with spectrum $[-2,2]$ and zeros of multiplicity at most $6$ in $(-2,2)$ and at most $2$ at $\pm2$ it becomes a decomposition of the Verblunsky coefficients into pieces that oscillate at the zeros of $A$, together with one explicit cubic term.""",
r"""If the spectrum is $[-2,2]$, the Verblunsky coefficients have bounded variation modulo a period, and the zeros of $A$ have multiplicity at most $6$ in $(-2,2)$ and at most $2$ at $\pm2$, then it becomes a decomposition of the Verblunsky coefficients into pieces that oscillate at the zeros of $A$ and at $\pm2$, together with one explicit cubic term.""")

fix("m2 Theorem 1(b), H_A(x)",
r"""the functional $H_A(x)$ of the two-sided matrix with the coefficients $p_n=1+x_{2n}/2$, $q_n=x_{2n+1}$, $n\in\Z$, satisfies""",
r"""the sum $H_A(x)$ of the same local terms for the two-sided matrix with the coefficients $p_n=1+x_{2n}/2$, $q_n=x_{2n+1}$, $n\in\Z$ \textup{(}see Section~\ref{s:prelim}\textup{)}, satisfies""")

fix("m3 Safronov, zeros at +-2",
r"""for $\ddj\in\ell^3$ and all squares $A=W^2$ with $A(\pm2)\ne0$, and he suggested to use""",
r"""for $\ddj\in\ell^3$ and all squares $A=W^2$ with $A(\pm2)\ne0$; he remarked that the case $A(2)=A(-2)=0$ is similar, and he suggested to use""")

fix("m4 Kupin 2003, 2005",
r"""is contained in Kupin \cite{Ku03}, \cite[Theorem~3 and Corollary~4]{Ku05}, who left the converse open.""",
r"""is contained in Kupin \cite[Theorem~3 and Corollary~4]{Ku05} (for $p_n=1$ already in \cite[Corollary~1.2]{Ku03}), who left the converse open.""")

fix("m5 Janas-Simonov",
r"""is known, see Lukic \cite[Theorem~1.2]{Lu11}.""",
r"""is known, see Janas and Simonov \cite{JS} and Lukic \cite[Theorem~1.2]{Lu11}.""")

fix("m6 what is known on the modified conjecture",
r"""One implication is known for one critical point \cite{Yan18} and, for real coefficients, for the critical points $0,\pi$ with multiplicities $2,1$ \cite[Theorem~9.1]{BSZ}. That it is false is due to Yan \cite{Yan26} (unrefereed preprint): for the critical points""",
r"""For the critical points $0,\pi$ with multiplicities $2,1$ it is known if $\alpha\in\ell^6$ and $(S^2-1)\alpha$ is in $\ell^2$ \cite[Theorem~1.3]{Lu13} or in $\ell^3$ \cite[Theorem~4.19]{Du}. That the decomposition is sufficient is known for one critical point \cite[Theorem~4]{Yan18} (that it is necessary is claimed in the unrefereed preprint \cite{Pi}) and, for real coefficients, for the critical points $0,\pi$ with multiplicities $2,1$ \cite[Theorem~9.1]{BSZ}; by the Szeg\H{o} map and the substitution $z\mapsto z^2$ the last result corresponds to the sufficiency in Theorem~\ref{thm:x4} for $q=0$ and spectrum $[-2,2]$. That the decomposition is not sufficient in general is due to Yan \cite{Yan26} (unrefereed preprint): for the critical points""")

fix("m7 Taylor expansion",
r"""For admissible $x$ we expand the terms \eqref{eq:hn} at $J_0$. By \cite[Lemma~6.8]{NPVY} there is no linear part, and the quadratic part is $\frac12\langle A(J_0)x,x\rangle$. So""",
r"""For admissible $x$ we expand the terms \eqref{eq:hn} at $J_0$ and sum over $n$. By \cite[Lemma~6.8]{NPVY} the sum has no linear part, and its quadratic part is $\frac12\langle A(J_0)x,x\rangle$. So""")

fix("m8 proof of Theorem 2(b)",
r"""As in the proof of Lemma~\ref{lem:quartic}, but with \eqref{eq:sums},""",
r"""As in the proof of Lemma~\ref{lem:quartic}, but with \eqref{eq:sums}, and with $(a(S)(\rho\eta))_j=O(j^{-5/4})$ instead of $a(S)y=0$,""")

fix("m9 Proposition 7.3, credit",
r"""Theorem~\ref{thm:gaps} also gives information on the exceptional case in Theorem~\ref{thm:higher}.""",
r"""Theorem~\ref{thm:gaps} also gives information on the exceptional case in Theorem~\ref{thm:higher}. That critical points of different multiplicities need different exponents was found by Lukic \cite{Lu13} on the circle.""")

fix("m10a bibliography: Du",
r"""\bibitem{GNR}""",
r"""\bibitem{Du}
Z.~Du, \emph{Sum rules and Simon spectral gem problem on higher order Szeg\H{o} theorems}, preprint, 2023, arXiv:2312.01323.

\bibitem{GNR}""")

fix("m10b bibliography: Janas-Simonov",
r"""\bibitem{KS}""",
r"""\bibitem{JS}
J.~Janas and S.~Simonov, \emph{A Weyl--Titchmarsh type formula for a discrete Schr\"odinger operator with Wigner--von Neumann potential}, Studia Math. \textbf{201} (2010), no.~2, 167--189; arXiv:1003.3319.

\bibitem{KS}""")

fix("m10c bibliography: Piao",
r"""\bibitem{Saf}""",
r"""\bibitem{Pi}
D.~Piao, \emph{Necessary conditions for single-critical-point higher-order Szeg\H{o} sum rules in OPUC}, unrefereed preprint, 2026, arXiv:2605.06722.

\bibitem{Saf}""")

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

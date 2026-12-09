"""Apply the required fixes of AUDIT_paper_2_v2.md to a copy of main.tex.

Usage: python3 apply_fixes.py IN.tex OUT.tex
Each old string must occur exactly once in IN.tex.
"""
import sys

FIXES = [
    (
        "R1 abstract",
        r"For radial data the transition kernel of $|x|$ at the edge of the flat top is bounded uniformly in $\gamma$, by a one-ball resistance estimate; with bounds for the arrival times this gives $\rho(x,t)\le(320+34\gamma^{1/4})\|\rho_0\|_1$ for $t\ge1$ and $|x|\le1/\sqrt2$, and this order $\gamma^{1/4}$ is attained inside the flat top.",
        r"For radial data the transition kernel of $|x|$ at the edge of the flat top is bounded uniformly in $\gamma>0$ and $t\ge1$, by a one-ball resistance estimate; with bounds for the arrival times this gives $\rho(x,t)\le(320+34\gamma^{1/4})\|\rho_0\|_1$ for $\gamma\ge100$, $t\ge1$ and $|x|\le1/\sqrt2$, and for large $\gamma$ this order $\gamma^{1/4}$ is attained inside the flat top.",
    ),
    (
        "R2 Remark 7.4(b)",
        r"(b) Both terms in Theorem~\ref{thm:F} have the right order. If $\gamma>8$, then $e^{H(0)}q_u(r_1,r_1)\to e^{H(0)}/m((0,\infty))\in(0,4)$ as $u\to\infty$; for $\gamma\le8$ the limit is $0$. As $u\to0$, $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$, as for any diffusion with continuous coefficients, so the factor $u^{-1/2}$ cannot be removed.",
        r"(b) Both terms in Theorem~\ref{thm:F} have the right order. If $\gamma>8$, then $e^{H(0)}q_u(r_1,r_1)\to e^{H(0)}/m((0,\infty))\in(0,4)$ as $u\to\infty$; for $\gamma\le8$ the limit is $0$. Indeed, for $u>2$ we have $q_u(r_1,r_1)=\|P^R_{u/2-1}f\|^2_{L^2(m)}$ with $f:=q_1(r_1,\cdot)$ and $\int f\,dm=1$, and as $v\to\infty$ the operators $P^R_v$ converge strongly to the orthogonal projection onto the null space of the generator, which by (D2) consists of the constant functions in $L^2(m)$. As $u\to0$, the Chapman--Kolmogorov equations and the Cauchy--Schwarz inequality give $q_u(r_1,r_1)\ge\P_{r_1}(R_{u/2}\in J)^2/m(J)$ for $J:=(r_1-\sqrt u,r_1+\sqrt u)$. Here $m(J)\le2r_1\sqrt u\,e^{H(0)}$, because $H\le H(0)$, and $\P_{r_1}(R_{u/2}\in J)\to\P(|N|<1)>0.68$ for a standard normal variable $N$, because $b$ is bounded on $[r_1/2,\infty)$. Hence $e^{H(0)}q_u(r_1,r_1)\ge(0.23+o(1))(r_1\sqrt u)^{-1}$, so the factor $u^{-1/2}$ cannot be removed. (The standard small-time asymptotics give $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$; this is not used.)",
    ),
    (
        "R3a (D2) citation",
        r"We use two standard facts~\cite[\S4.11]{IM}, \cite{FOT}.",
        r"We use two standard facts: (D1) is in~\cite[\S4.11]{IM}, and (D2) is the case of~\cite[Theorem~2.4]{Fu} with no killing and no approachable end ($|s|=\infty$ at both ends); see~\cite{FOT} for the general theory.",
    ),
    (
        "R3b bibliography entry [Fu]",
        "\\bibitem[GJY]{GJY}\n",
        "\\bibitem[Fu]{Fu}\nM.~Fukushima, \\emph{On general boundary conditions for one-dimensional diffusions with symmetry}, J. Math. Soc. Japan \\textbf{66} (2014), no.~1, 289--316.\n\n\\bibitem[GJY]{GJY}\n",
    ),
    (
        "R4 Section 10.2 numerics",
        r"is $0.1901$, $0.1980$, $0.1985$ and $0.1995$, below $(2\sqrt{2\pi})^{-1}=0.19947$",
        r"is $0.1901$, $0.1980$, $0.1985$ and $0.19946$, below $(2\sqrt{2\pi})^{-1}=0.19947$",
    ),
]


def main(src, dst):
    text = open(src, encoding="utf-8").read()
    for name, old, new in FIXES:
        n = text.count(old)
        if n != 1:
            raise SystemExit(f"{name}: old text occurs {n} times")
        text = text.replace(old, new)
        print(f"{name}: applied")
    open(dst, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

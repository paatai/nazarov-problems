# Curated by Paata Ivanisvili
# Paper audit 2 (N213): the necessary changes N1-N4 and the optional changes O1-O8 as exact replacements.
# Usage: python3 fixes.py in.tex out.tex [necessary|all]     (in.tex: md5 956861aad014f791fce840cf5cf25122)
# Every old text must occur exactly once in in.tex.
import sys

NEC = [
("N1", r"We use the notation of \cite[Section~1.4]{GS}: for",
       r"We use the notation of \cite[Section~1.5]{GS}: for"),
("N2", r"so in the second inequality the factor $p-1$ cannot be replaced by a number less than $\frac p2$.",
       r"so in the second inequality the factor $p-1$ cannot be replaced by a number less than $\frac p2$. The polynomials are dense in $L^p(\gamma)$ and invariant under $P_t$, so they are a core of $N$, and both inequalities hold for all $f\ne0$ in the domain of $N$ in $L^p(\gamma)$."),
("N3", r"see \cite[Theorem~1.17 and Proposition~5.5]{HMO17}; so",
       r"see \cite[Theorems~1.17 and~1.18 and Proposition~5.5]{HMO17}; so"),
("N4", r"Better exponents of $t$ follow from complex hypercontractivity, see Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} and Ivanisvili and Nazarov \cite{IN22}.",
       r"For $2<p<4+2\sqrt2$ better exponents of $t$ follow from complex hypercontractivity, see Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} and Ivanisvili and Nazarov \cite[Corollary~1.1]{IN22}."),
]

OPT = [
("O1", r"Hence a certificate for $p=4$ that uses only the eigenvalues of $f$,",
       r"As in the proof of Corollary~\ref{cor:nofield} one can have even positive integers as eigenvalues here, because the inequalities $|a-b|<j<a+b$ for $j\ne0$ are strict. Then $j\equiv a+b$ modulo $2$, as on the cube. Hence a certificate for $p=4$ that uses only the eigenvalues of $f$,"),
("O2", r"The next theorem explains why we consider all chains at once.",
       r"Part (b) is true, with the same proof, for functions with values in any Banach space, and it implies $\|Nf\|_r\ge\frac d{10L}\|f\|_r$. On the cube, for functions with spectrum in $[d,d+m]$, a bound $\|Nf\|_r\ge c\,\frac dm\,\|f\|_r$ is due to Eskenazis and Ivanisvili \cite[Theorem~10]{EI20}, for $1<r<\infty$ and values in $K$-convex Banach spaces, where $c$ depends on $r$ and on the space." + "\n\n" +
       r"The next theorem explains why we consider all chains at once."),
("O3", r"So the transform of such a function cannot vanish on an interval, and by duality",
       r"So the transform of such a function cannot vanish on an interval \cite[Section~6]{Str83}, and by duality"),
("O4", r"This is an interval of one-dimensional Gauss space.",
       r"Here $I_p(f)$ is defined as for finite chains, with the integral over $[0,R]$ with the weight $e^{-x^2/2}$ in place of $\E$. This is an interval of one-dimensional Gauss space."),
("O5", r"For every pair $y\in Y_x$, $y'\in Y_{x'}$ with $x\ne x'$ we take the transposition",
       r"For every unordered pair $\{y,y'\}$ with $y\in Y_x$, $y'\in Y_{x'}$ and $x\ne x'$ we take the transposition"),
("O6", r"have the common bound $C\exp\frac{(|x|+1)^2}{2rA}$, and $rA>1$.",
       r"have the common bound $C\exp\frac{(|y|+1)^2}{2rA}$, and $rA>1$."),
("O7", r"\begin{corollary}\label{cor:nofield}",
       r"The step from \textup{(F)} to \textup{(U)} uses a known device: an inequality for two points gives an inequality for all symmetric Markov semigroups; see Carbonaro and Dragi\v{c}evi\'c \cite[Section~7]{CD17}, who use it with a Bellman function. The converse is the main point of the theorem." + "\n\n" +
       r"\begin{corollary}\label{cor:nofield}"),
("O7, reference", r"\bibitem[CS74]{CS74}",
       r"\bibitem[CD17]{CD17} A.~Carbonaro, O.~Dragi\v{c}evi\'c, \emph{Functional calculus for generators of symmetric contraction semigroups}, Duke Math.\ J.\ \textbf{166} (2017), no.~5, 937--974; arXiv:1308.1338 (numbers of the arXiv version)." + "\n\n" +
       r"\bibitem[CS74]{CS74}"),
("O8", r"the linear rate holds if $d$ is the spectral gap.",
       r"the linear rate holds if $d$ is the spectral gap. For diffusions and $p>2$ such a bound, with another constant, was proved before by Cattiaux, Guillin and Roberto \cite[Theorem~1.4]{CGR10}."),
("O8, reference", r"\bibitem[CS74]{CS74}",
       r"\bibitem[CGR10]{CGR10} P.~Cattiaux, A.~Guillin, C.~Roberto, \emph{Poincar\'e inequality and the $L^p$ convergence of semi-groups}, Electron.\ Commun.\ Probab.\ \textbf{15} (2010), 270--280; arXiv:1003.0784 (numbers of the arXiv version)." + "\n\n" +
       r"\bibitem[CS74]{CS74}"),
]

if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    which = sys.argv[3] if len(sys.argv) > 3 else "all"
    for name, old, new in NEC + (OPT if which == "all" else []):
        n = s.count(old)
        assert n == 1, (name, n)
        line = s[:s.index(old)].count("\n") + 1
        s = s.replace(old, new)
        print(name, "old text found once, line", line)
    open(sys.argv[2], "w").write(s)

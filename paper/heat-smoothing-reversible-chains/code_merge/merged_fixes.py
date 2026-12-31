# Curated by Paata Ivanisvili
# Changes of the merge of the two paper audits of heat-smoothing-reversible-chains: (no., place, source, old, new).
# A1 = AUDIT_paper_1.md, A2 = AUDIT_paper_2.md; O = optional change of a report. Every old text occurs exactly once in version 0.95 (main.tex md5 956861aad014f791fce840cf5cf25122).
# Usage: python3 merged_fixes.py old.tex new.tex
M = [
('1', 'Section 1.2, after Theorem 1.2', 'A2-O4 (second half of the sentence: merger, the same point for Theorem 7.4)',
 r'''This is an interval of one-dimensional Gauss space. It has''',
 r'''Here $I_p(f)$ is defined as for finite chains, with the integral over $[0,R]$ with the weight $e^{-x^2/2}$ in place of $\E$; in Gauss space we use it in the same way. With this weight $[0,R]$ is an interval of one-dimensional Gauss space. It has'''),
('2', 'Section 1.2, after Theorem 1.3', 'A2-O2 (credit; the proof is checked by both auditors)',
 r'''The next theorem explains why we consider all chains at once.''',
 r'''Part (b) is true, with the same proof, for functions with values in any Banach space. It implies $\|Nf\|_r\ge\frac d{10L}\|f\|_r$, because $f-P_tf=\int_0^tP_sNf\,ds$. On the cube, for functions with spectrum in $[d,d+m]$, $m\ge1$, a bound $\|Nf\|_r\ge c\,\frac dm\,\|f\|_r$ is due to Eskenazis and Ivanisvili \cite[Theorem~10]{EI20}, for $1<r<\infty$ and values in $K$-convex Banach spaces; there $c>0$ depends on $r$ and on the space.

The next theorem explains why we consider all chains at once.'''),
('3', 'Theorem 1.4', 'A1-5',
 r'''and put $s(z)=z_1+\dots+z_L$ and $\Phi(a,b)=(a-b)(a_p-b_p)+C(|a|^{p/2}-|b|^{p/2})^2$ for $a,b\in\R$.''',
 r'''and put $s(z)=z_1+\dots+z_L$ and $\Phi(a,b)=(a-b)(a_p-b_p)+C(|a|^{p/2}-|b|^{p/2})^2$ for $a,b\in\R$, where $a_p=|a|^{p-2}a$.'''),
('4', 'Section 1.2, after Theorem 1.4', 'A2-O7 (credit)',
 r'''\begin{corollary}\label{cor:nofield}''',
 r'''The step from \textup{(F)} to \textup{(U)} uses a known device: an inequality for two points gives an inequality for all symmetric Markov semigroups; see Carbonaro and Dragi\v{c}evi\'c \cite[Section~7]{CD17}, who use it with a Bellman function. The converse is the main point of the theorem.

\begin{corollary}\label{cor:nofield}'''),
('5', 'Section 1.4, reference for (1.5)', 'A1-6, A2-N3',
 r'''see \cite[Theorem~1.17 and Proposition~5.5]{HMO17}; so the linear rate holds if $d$ is the spectral gap.''',
 r'''see \cite[Theorem~1.18]{HMO17}, and Theorem~1.17 and Proposition~5.5 there for the equivalent bound for $\|P_tf\|_p$; so the linear rate holds if $d$ is the spectral gap.'''),
('5a', 'Section 1.4, end of "All symmetric Markov semigroups"', 'A2-O8 (credit; placed at the end of the paragraph by the merger)',
 r'''By Theorem~\ref{thm:chains} the first result has no analogue for higher levels.''',
 r'''By Theorem~\ref{thm:chains} the first result has no analogue for higher levels. An earlier bound like \eqref{eq:gap}, with another constant, for diffusions and $p>2$, is due to Cattiaux, Guillin and Roberto \cite[Theorem~1.4]{CGR10}.'''),
('6', 'Section 1.4, "The cube, p > 2"', 'A1-1, A2-N4',
 r'''Better exponents of $t$ follow from complex hypercontractivity, see Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} and Ivanisvili and Nazarov \cite{IN22}.''',
 r'''For $2<p<4+2\sqrt2$ better exponents of $t$ follow from complex hypercontractivity, see Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} and Ivanisvili and Nazarov \cite[Corollary~1.1]{IN22}.'''),
('7', 'Section 1.4, "The mechanism"', 'A1-O3, A2-O3 (credit); "if it is not 0": merger',
 r'''So the transform of such a function cannot vanish on an interval, and by duality''',
 r'''So the transform of such a function, if it is not $0$, cannot vanish on an interval, as Strichartz notes for symmetric spaces. By duality'''),
('8', 'Section 4.4, choice of j_0', 'A1-7',
 r'''Let $j_0$ be an integer for which''',
 r'''Let $j_0\ge1$ be an integer for which'''),
('9', 'Remark 5.1', 'A1-2; "with d = lambda_1" and the last sentence: reader of the merge',
 r'''So a field $g$ which depends only on $z(x)=(f_\lambda(x))_\lambda$ and satisfies \eqref{eq:F1} for all pairs $z(x)$, $z(x^{(i)})$ which occur on cubes is a field as in \textup{(F)}, and by Corollary~\ref{cor:nofield} it cannot give the linear rate for the cube. In fact, if''',
 r'''Let a field $g$ depend only on $z(x)=(f_\lambda(x))_\lambda$, and suppose that \eqref{eq:F1} is true for all pairs $z(x)$, $z(x^{(i)})$ and \eqref{eq:F2}, with $d=\lambda_1$, for all values $z(x)$ which occur on cubes. Then $g$ is a field as in \textup{(F)}. By Corollary~\ref{cor:nofield} there is no $c>0$ for which such fields exist for all finite sets of positive integers. So pointwise estimates of this kind cannot give the linear rate for the cube. The first sentence is seen as follows: if'''),
('10', 'Section 7.2, after Theorem 7.4', 'A1-4, A2-N2',
 r'''so in the second inequality the factor $p-1$ cannot be replaced by a number less than $\frac p2$.''',
 r'''so in the second inequality the factor $p-1$ cannot be replaced by a number less than $\frac p2$. The polynomials are dense in $L^p(\gamma)$ and invariant under $P_t$, so they are a core of the generator $N$ in $L^p(\gamma)$. Hence both inequalities hold for all $f\ne0$ in the domain of $N$ in $L^p(\gamma)$.'''),
('11', 'Proof of Theorem 7.4', 'A2-N1',
 r'''We use the notation of \cite[Section~1.4]{GS}: for''',
 r'''We use the notation of \cite[Section~1.5]{GS}: for'''),
('12', 'Proof of Theorem 7.4, last line', 'A2-O6; wording: reader of the merge',
 r'''on $\R^n$ the functions $|K_\sigma|$ have the common bound $C\exp\frac{(|x|+1)^2}{2rA}$, and $rA>1$.''',
 r'''on $\R^n$ we have $|K_\sigma(y)|\le C\exp\frac{(|y|+1)^2}{2rA}$ with a constant $C$ that does not depend on $\sigma$, and $rA>1$.'''),
('13', 'Proof of Proposition 7.6', 'A2-O5',
 r'''For every pair $y\in Y_x$, $y'\in Y_{x'}$ with $x\ne x'$ we take the transposition of $y$ and $y'$, repeated''',
 r'''For every unordered pair $\{y,y'\}$ with $y\in Y_x$, $y'\in Y_{x'}$ and $x\ne x'$ we take the transposition of $y$ and $y'$, repeated'''),
('14', 'Section 7.5, after Proposition 7.8', 'A1-3, A2-O1; the inequality of Theorem 1.1 and the band: reader of the merge',
 r'''Hence a certificate for $p=4$ that uses only the eigenvalues of $f$,''',
 r'''In Proposition~\ref{prop:rule} all eigenvalues of $N$ can also be even integers, but the chain which we get is no longer a walk on a cycle. Indeed, for $j\ne0$ the proof gives the strict inequalities $|a-b|<j<a+b$. The inequality of Theorem~\ref{thm:chains} is also strict, and the eigenvalues of $f$ lie in the open interval $(d,(1+\delta)d)$. So all this remains true if we replace $N$ by $N+\eps(I-\E)$ with a small $\eps>0$ and then each positive eigenvalue by a sufficiently close rational number, as in the proof of Corollary~\ref{cor:nofield}. Finally we multiply the generator and $d$ by twice a common denominator. The eigenfunctions do not change, so $j=0$ still occurs only for $a=b$. Now $j\equiv a+b$ modulo $2$, as on the cube.

Hence a certificate for $p=4$ that uses only the eigenvalues of $f$,'''),
('15', 'References', 'A2-O7, A2-O8 (for 4 and 5a)',
 r'''\bibitem[CS74]{CS74}''',
 r'''\bibitem[CD17]{CD17} A.~Carbonaro, O.~Dragi\v{c}evi\'c, \emph{Functional calculus for generators of symmetric contraction semigroups}, Duke Math.\ J.\ \textbf{166} (2017), no.~5, 937--974; arXiv:1308.1338 (numbers of the arXiv version).

\bibitem[CGR10]{CGR10} P.~Cattiaux, A.~Guillin, C.~Roberto, \emph{Poincar\'e inequality and the $L^p$ convergence of semi-groups}, Electron.\ Commun.\ Probab.\ \textbf{15} (2010), 270--280; arXiv:1003.0784 (numbers of the arXiv version).

\bibitem[CS74]{CS74}'''),
('16', 'References, [IN22]', 'merger (for 6: the number of the corollary is that of the arXiv version)',
 r'''no.~9, 6991--7020; arXiv:1907.11359.''',
 r'''no.~9, 6991--7020; arXiv:1907.11359 (numbers of the arXiv version).'''),
]


def apply(s):
    for no, place, src, old, new in M:
        assert s.count(old) == 1, (no, s.count(old))
        s = s.replace(old, new)
    return s


if __name__ == '__main__':
    import sys
    open(sys.argv[2], 'w').write(apply(open(sys.argv[1]).read()))
    print(len(M), 'changes applied')

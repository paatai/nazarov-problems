# Curated by Paata Ivanisvili
# Applies the replacements of AUDIT_paper_2.md to a copy of main.tex and writes fixes.diff (patch -p1 inside the paper folder).
# usage: python3 make_fixes.py <paper folder> <work folder>
import sys, os, difflib, hashlib
src, work = sys.argv[1], sys.argv[2]
old = open(os.path.join(src, 'main.tex'), encoding='utf8').read()
F = []
def fix(name, a, b): F.append((name, a, b))

fix('m1', r"""covariances of bounded Lipschitz functions of the restrictions of $\xi$ to two sets decay exponentially in the distance between the sets.""",
          r"""covariances of bounded Lipschitz functions of the restrictions of $\xi$ to two sets, one of them finite, decay exponentially in the distance between the sets.""")
fix('m2', r"""and exponential decay of the mixing coefficients in total variation. Both come""",
          r"""and, for finite sets, exponential decay of the mixing coefficients in total variation. Both come""")
fix('m3a', r"""The function $\sigma$ as the deterministic counterpart of $F$, the independence of $F$ on distant discs up to small errors, and the estimates by Cauchy's inequalities and Jensen's formula in Section~\ref{s:small} are taken from the work of Sodin, Tsirelson, Nazarov and Volberg \cite{ST05,ST06,NSV07,NSV08}.""",
           r"""The function $\sigma$ appears as the deterministic counterpart of $F$ in \cite[Section~2]{So05}. The independence of $F$ on distant discs up to small errors, and the estimates by Cauchy's inequalities and Jensen's formula in Section~\ref{s:small} are taken from the work of Sodin, Tsirelson, Nazarov and Volberg \cite{ST05,ST06,NSV07,NSV08}.""")
fix('m3b', r"""\bibitem{ST05}""",
           r"""\bibitem{So05}
M.~Sodin, \emph{Zeroes of Gaussian analytic functions}, European Congress of Mathematics (Stockholm, 2004), Eur. Math. Soc., Z\"urich, 2005, 445--458; arXiv:math/0410343.

\bibitem{ST05}""")
fix('m4', r"""and an adaptive partition with local fluxes in \cite{ESY26}.""",
          r"""and in \cite{ESY26} an adaptive partition into cubes, each of which is crossed by at most as many displacements as it has lattice points.""")
fix('m13a', r"""The increments of $\arg F$ along curves are studied in \cite{BS17}.""",
            r"""The increments of $\arg F$ along curves are the main tool of \cite{NSV08}; by \cite[Lemma~10 in arXiv version~2]{NSV08} the increment along an arc of length at most $r$ deviates from its mean by more than $Cr^2$ with probability at most $2e^{-cr^4}$. The fluctuations of these increments are studied in \cite{BS17}, and the flux of the electric field of a general invariant point process through curves in \cite{SWY23}.""")
fix('m5a', r"""A translation-invariant matching between the lattice and $\cZ$ with the tail $e^{-cR^4}$, without a statement on correlations, was also claimed in an unrefereed manuscript of December 2026 \cite{He26}, which was removed from its repository; our proof is independent of it.""",
           r"""Translation-invariant matchings of the lattice with $\cZ$ and with the Ginibre process, both with the tail $e^{-cR^4}$, were also claimed in an unrefereed manuscript of December 2026 \cite{He26}, which was removed from its repository. There, too, the flux out of each cell of an adaptive partition is at most half the number of its lattice points; but the fluxes are real-valued, the matching comes from Hall's theorem, and there is no statement on correlations. Our proof is independent of it.""")
fix('m5b', r"""(6) The question about matchings with tails $e^{-cR^4}$ for the Ginibre process is open; for Gaussian perturbations of the lattice it is answered in \cite{ESY26}.""",
           r"""(6) For the Ginibre process we know of no proof of the tail $e^{-cR^4}$, apart from the claim in \cite{He26}; for Gaussian perturbations of the lattice the question is answered in \cite{ESY26}.""")
fix('m6', r"""DOI 10.5281/zenodo.25225187 (record removed)""",
          r"""DOI 10.5281/zenodo.25225186 (record removed)""")
fix('m7', r"""the bound follows from Theorem~\ref{thm:main}(b).

(iii)""",
          r"""the bound follows from Theorem~\ref{thm:main}(b). (If $u$ is uniform on $Q$ and independent of $X$, then $z\mapsto T(z-u)+u$ is a transportation to the zero set $\cZ+u$ of a Gaussian entire function, with the same bound, and the law of its displacement does not depend on $z$; compare \cite[Section~1]{NSV07}.)

(iii)""")
fix('m8', r"""So the rule determines $\cN$ by recursion, and $\cN$ is a maximal set without two points in the relation $\approx$.""",
          r"""So, by K\"onig's lemma, only finitely many points can be reached from a given point by chains with decreasing labels. Hence the rule determines $\cN$ by recursion, as a measurable function of $\cR$ and $\tau$, and $\cN$ is a maximal set without two points in the relation $\approx$.""")
fix('m9', r"""we order them lexicographically; multiple zeros are repeated.)""",
          r"""we order them lexicographically; multiple zeros are repeated. The data $\cD_{\lambda,r}(P)$ and $\Phi_{\lambda,r}(P)$ also depend on the labels $\tau_\mu,\beta_\mu$ with $|\mu-\lambda|\le r$, which the notation does not show.)""")
fix('m10', r"""let $O\subset\C^k$ be the set of all $x$ with $V\in\cG_\alpha$.""",
           r"""let $O\subset\C^k$ be the set of all $x$ with $(V^\perp+\sum_lx_l\,\fj e_l,\tau,\beta)\in\cG_\alpha$.""")
fix('m11', r"""The sum of $|g|$ over the edges in a disc of radius $L$ exceeds $\kappa L^3$ only with probability $C_\kappa e^{-c_\kappa L^4}$.""",
           r"""For every $\kappa>0$ the sum of $|g|$ over the edges in a disc of radius $L$ exceeds $\kappa L^3$ with probability at most $C_\kappa e^{-c_\kappa L^4}$.""")

fix('m13b', r"""\bibitem{Ti23}""",
           r"""\bibitem{SWY23}
M.~Sodin, A.~Wennman and O.~Yakir, \emph{The random Weierstrass zeta function II. Fluctuations of the electric flux through rectifiable curves}, J. Stat. Phys. \textbf{190} (2023), no.~10, Paper No.~164; arXiv:2211.01312.

\bibitem{Ti23}""")
fix('m12', r"""unless a chain of centres with decreasing labels reaches the distance $r$;""",
           r"""unless a chain of lattice points with decreasing labels, each of which competes with the next one in the greedy rule, reaches the distance $r$;""")

new = old
for name, a, b in F:
    n = old.count(a)
    print(name, 'occurrences of the old text:', n)
    assert n == 1 and new.count(a) == 1, name
    new = new.replace(a, b)
os.makedirs(work, exist_ok=True)
open(os.path.join(work, 'main.tex'), 'w', encoding='utf8').write(new)
d = ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'a/main.tex', 'b/main.tex', n=1))
open(os.path.join(work, 'fixes.diff'), 'w', encoding='utf8').write(d)
md = lambda s: hashlib.md5(s.encode('utf8')).hexdigest()
print('md5 old', md(old), 'new', md(new), 'diff', md(d))

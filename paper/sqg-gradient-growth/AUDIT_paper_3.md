Curated by Paata Ivanisvili

# Paper audit 3: `sqg-gradient-growth`, version 2 (N165)

22 December 2026, 02:29–02:47 PT. Audited file: `main.tex`, md5 `c0fbe144fc208141b42b19e5fcb8d285` (11 pages, the same at the end). The report of the other auditor was not opened.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 2. Both fixes concern the text on the literature. All statements are correct as printed, and all proofs are complete and correct. `code_audit3/fixes.diff` (md5 `111d2981e3b4bf937d46f601716d9f05`) contains both fixes; with it the paper compiles without warnings (11 pages).

## 2. Statements and proofs

I derived every step again. "New" marks what no checker had read before (STATUS.md).

| Statement | Result |
|---|---|
| Scaling, (2.2), monotonicity of $G$, independence of the period | correct |
| Lemma 2.1 | constant $\frac1{4\pi}$, the three parts of (2.5) and the symbol: correct; the extension to periodic $f$ and to $\bigcap_rH^r$ by linearity is justified by the bound of the right side |
| Lemma 2.2 | correct; the commutator needs only $\lVert \nabla u\rVert_4\le C\lVert \nabla\Theta\rVert_4$, so no bound for $\lVert \nabla u\rVert_\infty$ is used |
| Symmetry class, (3.1)–(3.4) | correct: $\sigma\Theta\circ R$ solves the equation; frequencies with $\lvert k\rvert=1$ are only $(0,\pm1)$ |
| Lemma 3.2 | correct: $E'\le0$, $\frac12\lVert \Theta^\perp\rVert_2^2\le E$; $A(t)^2\ge1-\frac6\pi\rho-2\kappa t\ge0.804$ |
| Lemma 3.3 | correct, also the sign; checked numerically |
| Section 3.4 | correct: exponents $\frac14+\frac23+\frac1{12}=1$; $C_1$ does not depend on $\rho$, so the choice of $\rho$ is not circular; $\lvert N_1\cup N_2\rvert\le2\pi^2$ gives (3.8) |
| Lemma 3.4 | correct: $\widehat\Phi$ is well defined because $\alpha$ changes by $\Delta_T\alpha$ along trajectories; $m\le J\le T/(2\pi^2)$ is exactly what the crossing of the level $\frac\pi2$ needs; the separation uses the intermediate value theorem on one half of $L$, which does not contain $O$ |
| Section 3.6 | correct: $J/2-1\ge T/(8\pi^2)$ for $T\ge12\pi^2$; order of the constants $\rho,\mu,c_2,T_1,M_0$; $\log T\le\log M$ |
| Remark 3.5 (1), (3) | correct |
| **Remark 3.5 (2), new** ($\kappa=0$) | **correct.** Lemma 3.2 holds with $\kappa=0$ on the interval where the solution is smooth, (3.9) holds with $0$ on the left, and the rest does not use $\kappa>0$ |
| Theorem 2 | correct. (4.1): the first bound is needed for $n+1$ in the second one, and it is available for every $n$. (4.5) for $i\xi^\perp/\lvert\xi\rvert$: also true at $\xi=-k$. The formula for $F$ and the passage to the limit are correct |
| Theorem 1 | correct; the upper bound on the torus follows from Theorem 2 as printed |
| **(5.1), Lemma 5.1, new** | **proof complete and correct.** (i): integration by parts and the choice of $r$ give $2\pi D\ge c^2\lvert g\rvert^3/(4Cm)$. (ii): (5.2) holds with these signs; $\tau(0)=0$ is needed for periodic $f$ and is proved; $\int_{\lvert z\rvert<2r}\lvert K\rvert^2\lvert z\rvert^3dz=r/\pi$; both terms are $C(mD)^{1/3}$ |
| **Theorem 3 (a), new** | **proof complete and correct.** (5.3) has the right signs; $\lvert\nabla u\rvert\lvert g\rvert^2\le C\lVert \theta\rVert_\infty D$ by Lemma 5.1; the passage from maximum points to $\varphi'\le0$ almost everywhere is correct in both cases (T), (R) |
| **Theorem 3 (b), new** | **proof complete and correct.** $\lVert \theta_0\rVert_\infty=M$; the maximum of $\lvert\nabla\theta_0\rvert$ is at $\bar x$; $\Lambda\nabla\theta_0(\bar x)=\frac43g_0$; $\frac12\partial_t\lvert\nabla\theta\rvert^2=(\frac M8-\frac43)\lvert g_0\rvert^2$. Checked symbolically and with a spectral code. The step to the plane uses that $\theta_0$ has mean zero |

*Attempts to refute.* A shift of the lifts by a multiple of $\pi$ in Lemma 3.4; two points $z_m$ on different halves of $L$; a winding that comes only from a small set near $O$ (excluded by the bound on $B$; $x^*$ lies in $N$); a frozen amplitude $\sigma$ that depends on time (it does not); data $\chi_R\theta_0\equiv0$ for small $R$ (irrelevant for $R\to\infty$). None of them gives an error.

*Can the logarithm be removed?* I tried $L^p$ bounds for $\Lambda\Theta$ instead of (2.5). They control $\Theta$ along most trajectories without a logarithm, but the crossing points could lie in the exceptional set, and the measure of the filaments is not known. So Remark 3.5 (3) is a fair description, and I have no stronger statement.

## 3. Issues

**M1 (MINOR, Section 1.3, *Lower bounds*).** The inequality $\|\nabla\theta(T)\|_\infty\ge c\,\varepsilon^{-2}\|\nabla\theta_0\|_\infty$ is correct (with $\beta=1$: $\|\nabla\theta_0\|_\infty\approx\varepsilon\lambda^{2/p}$, $\|I_2\|_\infty\approx\varepsilon^{-1}\lambda^{2/p}$, and the error in (4.12) is $C_\varepsilon N^{-1/2}\lambda^{2/p}$). But the size of the datum comes from (3.5) and (3.6) in \[GL\], which are not named.
Old: `then (3.27) and (3.28) with $q=\infty$ and (4.12) in \cite{GL} show that also`
New: `then (3.5) and (3.6) at the time $0$, (3.27) and (3.28) with $q=\infty$, and (4.12) in \cite{GL} show that also`

**M2 (MINOR, bibliography, \[Sil\]).** The author discloses automated assistance; the sheets N165 and N169 and other papers of the collection say so.
Old: `unrefereed preprint, December 2026, \url{https://math.uchicago.edu/~luis/sqg.pdf}.`
New: `preliminary version of 14 December 2026, \url{https://math.uchicago.edu/~luis/sqg.pdf} (not refereed; automated assistance disclosed by the author).`

*Optional, not in the diff.* A reader may ask what rate the construction of Guo and Luo would give. Their proof uses Gronwall's inequality with an exponent of order $\varepsilon^{-4}$, so $N$ and $\|\theta_0\|_\infty=\varepsilon N^{100}$ must be exponentially large in a power of $1/\varepsilon$, while the factor is $\varepsilon^{-2}$. As it stands, the argument therefore gives at most a power of $\log M$. One sentence would show the distance to Theorem 1. I read this off from their estimates and did not track all constants.

## 4. Sources

| Citation | Checked against the source |
|---|---|
| \[KNV\], quotation | verbatim (arXiv v1, p. 2) |
| \[MX\], Theorem 1.1, Remark 1.1 (v6) | correct, also $u=\Lambda^{\alpha-2}(\partial_2\theta,-\partial_1\theta)$ and "$C$ depends only on $\alpha$, $\nu$" |
| \[DKSV\], Section 3 with $m(r)=c/r$ | correct: (1.2), (1.3), (1.10) hold; $\delta(B)=c\kappa/B$ and (3.7) give $B\le C\lVert \nabla\theta_0\rVert_\infty e^{C\lVert \theta_0\rVert_\infty}$ if $\lVert \theta_0\rVert_\infty$ is not small, and $B=2\lVert \nabla\theta_0\rVert_\infty$ works if it is small; not stated there |
| \[Ch\], Main Theorem 2 | correct, constants depend on $\gamma$ |
| \[GL\] (v2), (3.27), (3.28), (4.12), Section 5 | correct, see M1 |
| \[JK\], Remark 4.3 | correct ("$\mathbb T^2$ can be replaced with $\mathbb R^2$" is said on p. 2) |
| \[Sil\], Theorem 1.1 | correct: torus, smooth datum, finite time |
| \[KN\], \[HK\] Theorem 1.1 | correct |
| \[DEJ\], Theorems 1.1, 2.2, 2.5, 3.10, Lemma 3.9; v3, Appendix A, Theorems A.8, A.9 | correct in every point: counterexample, open status of Theorem 2.2, new proof near $\sin x_2$, vanishing near two vertical lines, influence of Nadirashvili |
| \[CV\], Theorem 2.5, Section 3 | correct; their introduction says that the nonlinear maximum principle gives regularity for small $L^\infty$ norms |
| \[CCW\], \[CC\] | as described in \[KNV\] |
| Journal data | \[CCW\], \[CV\], \[CC\], \[Ch\], \[DKSV\], \[DEJ\], \[GL\], \[HK\], \[JK\], \[KN\], \[KNV\], \[MX\], \[Na\] agree with Crossref |

*Novelty.* arXiv queries (critical SQG; quasi-geostrophic with gradient growth, norm inflation, lower bound) and two web searches: no lower bound for $G$ with a rate, no paper that answers the question. "New as far as we know" is justified. Credit for the mechanism is complete and prominent.

## 5. Form

Author line, `pdfauthor`, title, Acknowledgments sentence (once): as required. No other mention of tools. Abstract and introduction claim nothing beyond the theorems. Notation is consistent, all bibliography entries are cited, no undefined references. The claims agree with the sheet N165.

## 6. Numerical checks

`code_audit3/checks.py`, output `checks.txt` (floating point, evidence only): Theorem 3 (b) for $M=8,\frac{32}3,12,20$; identity (5.1); the symbol of the right side of (5.2) for random frequencies and radii; the winding identity for random stream functions of the symmetry class; the quantities of Lemma 3.2 along a computed solution. All agree with the paper.

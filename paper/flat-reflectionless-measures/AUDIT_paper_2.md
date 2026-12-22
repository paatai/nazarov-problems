Curated by Paata Ivanisvili

# Paper audit 2 of `paper/flat-reflectionless-measures` (problems N051 and N052(b))

**Audited:** `main.tex`, md5 5d2149ab82bd61e9a1d5584308251f6f, 15 pages; unchanged at the end. It compiles without warnings, and the text of `main.pdf` agrees with it.
**Time:** 22 December 2026, 02:03 PT to 02:27 PT.
**Read:** the whole paper; `STATUS.md`; `AUDIT.md` of `targets/constant-potential-flat`; the statements of `constructor_A2.md`; the sheets N051 and N052. I did not open the file of the other auditor.
**Files:** `code_audit2/fixes.diff` (md5 447dda43390429b53f35dad9a9776571), `code_audit2/optional_dimension_one.diff` (md5 ae900a8c78dab0ae858f5c2bd2d5797c; apply it after `fixes.diff`), `code_audit2/checks.py`, `checks.txt`. Both diffs are for `patch -p1` in the paper folder. They were tested together: no warnings, no overfull lines, 16 pages.

## Verdict: ACCEPT WITH FIXES — 0 FATAL, 0 MAJOR, 11 MINOR

All theorems and lemmas are correct, and their proofs are complete. The only false mathematical statement concerns the zero measure (issue 1). The claims do not go beyond the sheets, except for the statement in Section 8.3, whose proof is complete.

## 1. Statements that had not been checked twice

| Statement | Proof complete and correct? |
|---|---|
| **Section 8.3** (support in an affine $(n+1)$-plane $H$ implies flat) | **Yes.** Balls centred at points of the support meet $H$ in balls of $H$ with the same mass. The pairing depends only on the values of $f$ on the support. By (2.3) it may be computed with balls centred in $H$ (issue 10). So $\mu$ is an $n$-AD-regular reflectionless measure on $\mathbb R^{n+1}$, and Theorem 1 applies for every $n\ge1$. |
| **Lemma 3.1** (two arbitrary planes; new form) | **Yes.** The case $t\ge t_0$ needs only $\operatorname{dist}(0,P)\le1+c_0^{-1/2}t$. For $t<t_0$ the points $p_0,\dots,p_n$ span $P$, and the affine map $q\mapsto q-\pi_{P'}q$ is bounded by $Ct$ at them. |
| **Lemma 3.4** (factor $\frac12$ on $[r/4,r]$) | **Yes**, see Section 2. The proof gives $o(\delta_j)$ for all $s\in[\frac14,1]$, so any factor is possible, and $s=r$ is no exception. |
| **Corollary 3.5(i)** with the constant $1$ | **Yes.** $\mathcal E(x,r/4)\le\max(\frac12\mathcal E(x,r),\sup_{[r/4,r]}E)$; then induction and (3.4). |
| Section 1.3: the results of Chen, Liu and Liu follow from Theorem 3 for AD-regular measures | **Yes**; both estimates for $E(x_0,R)$ are correct. |
| Section 8.2: the two functions that are not Lipschitz | **Yes.** $(\partial_1u-i\partial_2u)^2$ is $-z^2$ and $\frac94z$; three rays at $60^\circ,180^\circ,300^\circ$; $\mu(B(x,r))\approx r^{d-1/2}$ on the edge. |

## 2. The points named in the task

**Lemma 3.4.** Correct.
- $\delta_j>0$, and $p_j\to0$. The limit measure lies on $\mathbb R^n\times\{0\}$ and is flat by Lemma 2.5.
- *Strong convergence:* the error of the averages is $C_R\rho$ by the energy bound. The denominators are at least $c\rho^n$ near the plane, and $\Sigma_j\cap B_R$ lies in this neighbourhood for large $j$. So (3.10) holds, and with truncated kernels also the energy bound for $h$.
- *Equation:* only tests with mean value zero are used. The second term of (3.11) is $O(N^{-1/2})$ uniformly in $j$; its part with $h_j(y)$ is even $O(1/N)$. The order $j\to\infty$, $\rho\to0$, $N\to\infty$ is right.
- $\int_{B_R}|h|\le CR^{n+3/2}$, so Lemma 2.4 applies with $\beta=\frac32<2$, and $h$ is affine.
- In Lemma 3.3 the sum $\int|\beta(x)||x|^{-n-1}d\mu$ would diverge. The text is right, because it subtracts $|x|^{-n-1}$ in the inner integral before it integrates in $x$.

**Lemma 5.1(d)–(g).** Correct.
- *(d) No holes:* $|q'-y|\le1.002\,t$ and $|y'|\le0.08\,\delta_1<\delta_1/10$, so $\pi_0(y')\in D$ is closer to $p$ than $q$. The nearest point $q$ exists because $D$ is compact.
- *(e)* The error of one step is $(m_2+1)\kappa(s_N)s_N$ with $\kappa(s_N)\to0$ uniformly in the centre. All intermediate points lie in $\Sigma$, because by (d) the whole graph over $D_0$ does.
- *(f)* The foot point satisfies $|y|<2\delta_0$, so (e) gives $u(y)=0$; it is enough that $\kappa<m_1/(1+m_1)$.
- *(g)* Both rescalings converge uniformly, also in the strip $|z\cdot e|\le\kappa(s)$. The half-ball lies on one side of the graph since it is convex, does not meet $\Sigma$ and contains $\frac12e_0$. The two limits are equal and positive at every point of $\Gamma$, and $a^++a^-=\omega_d$, so $a^+=a^-$ almost everywhere.

## 3. The other proofs

| Part | Result |
|---|---|
| (2.1)–(2.3), Lemmas 2.1–2.5 | correct; (2.2) also checked in exact arithmetic. In Lemma 2.3 the constant is uniform. In Lemma 2.5 the vector $e$ is parallel to $L$, also for $n=1$ |
| (3.1)–(3.6), Lemmas 3.2, 3.3, proof of Theorem 3 | correct |
| Proposition 4.1 and Section 4(a)–(c) | correct: independence of $E$, cancellation of the terms with $k$, the odd kernel $\widetilde K_\varepsilon$, $J_\varepsilon\to0$, uniqueness by $2\omega_d\mu\,\ell=0$ |
| Lemmas 5.2, 5.3 | correct: hole with a uniform radius, $\sum_kE(z,s_k)^2\le2C$, uniform loss of mass, no separation; strong maximum principle on a connected open set |
| Section 6 | correct: $\varepsilon,\varepsilon_2,\delta_0$ do not depend on $j$; both inequalities for $s_j$ follow from the infimum; $C^1$ convergence of $v_j$ keeps the value $M$ at $0$ |
| Corollary 2 | correct; hypotheses of the cited proposition checked at the source |
| Section 7 (Theorem 4) | correct; the frequency is nondecreasing, $N(0+)=1$ and $N\le1$; invariance under $\Sigma$; the last step uses the second equation in (1.4) |

## 4. Issues (all MINOR; exact replacements in `fixes.diff`)

1. **Section 1.1, definition of AD-regular.** "Such a measure is not zero" is false: for $\mu=0$ condition (1.1) is empty. With the printed definition Theorem 1 fails for $\mu=0$. Fix: $\mu\ne0$ in the definition and in the definition of $\mathcal R$.
2. **Sections 1.3 and 1.5, $n=1$ and $d\ge3$.** The paper treats this case as settled but does not say why. Tolsa's survey refers to the 2014 paper of Jaye and Nazarov, whose proof is written for the plane. Fix: say this. (A proof for all $d$ is in the optional diff.)
3. **Missing credit: Jaye–Nazarov, Part I** (J. Anal. Math. 135 (2018), arXiv:1409.8556). The main part of Lemma 2.1 is Corollary 8.5 of the arXiv version, and Lemma 2.2 is in substance its Lemma 7.1; both hold there without a lower bound. The bounded renormalized transform of Proposition 4.1 is in its Section 3.8 and Corollary 7.2. Fix: two sentences and one reference.
4. **Section 1.3, Chen–Liu–Liu.** "They do not assume the lower bound at small scales" is true for their Theorem 1.3 but not for graphs, where the density is bounded below. Fix: "In the first case".
5. **Section 1.3, Theorem 4.** For $u$ constant on the support a recent preprint contains the needed rigidity: D. Restrepo, arXiv:2611.25345, Lemma 2.11 (November 2026). Fix: cite it.
6. **Section 1.5.** "$|\nabla u|^2$ is not subharmonic" is not proved for reflectionless measures. Fix: "need not be".
7. **Lemma 2.1.** The truncated integrand is continuous off a null set only for all but countably many $\rho$. Fix: add this.
8. **Lemma 5.1(c).** The comparison with $e_0$ is stated for $s=\delta_1/2$ only; the dyadic chain ends somewhere in $[\delta_1/4,\delta_1/2]$. Fix: state it for this interval; same proof.
9. **Section 8.2.** The list of places where the lower bound is used is incomplete (also Theorem 3). Fix: "in several places, for example".
10. **Section 8.3.** (1.2) uses balls centred at $0$. Fix: "we may assume that $0\in H$".
11. **Abstract.** "Uses only classical potential theory" leaves out Section 3. Fix: "classical potential theory and an improvement of flatness by compactness".

## 5. Sources and literature

*Opened, statements and numbers correct as cited:* Jaye–Nazarov 2014 (Proposition 8.5) and 2019 (Question 1.2(b), quoted verbatim; Section 2.3; Proposition 3.1); Tolsa 2026 (Question 4.10, quotation exact) and 2025; Chen–Liu–Liu; the preprint on higher codimension (Lemma 3.3, Proposition 6.3, Theorem 6.4); Rodiac (Theorem 1.1); Tavares–Terracini (Lemma 6.1); Vihtilä (proof of Theorem 5: a ball of the complement that touches the support). *Not opened:* the books of David–Semmes and Mattila; Corollary 2.10 of David–Semmes is cited by Jaye and Nazarov for the same statement. Bibliographic data of the journal papers were checked in a registry.

*Searched:* 15 arXiv queries; the papers that cite the three papers of Jaye and Nazarov, both papers of Tolsa, Chen–Liu–Liu and Rodiac; three web searches. I found no earlier proof of Theorem 1 for $d\ge3$. The claim "new as far as we know" is fair.

*Style:* author line, pdfauthor and the Acknowledgments sentence have the prescribed form. No internal jargon.

## 6. Optional addition (mine; needs a second check before use)

`optional_dimension_one.diff` adds Section 8.4: **every 1-AD-regular reflectionless measure on $\mathbb R^d$ is flat, for every $d\ge2$.** So the question of Jaye and Nazarov has a positive answer for $n=1$ in all dimensions, and "open for $2\le n\le d-2$" becomes exact.

*Idea.* Let $0\notin\Sigma$, and let $c(x,y)$ be the Menger curvature of $0,x,y$. Test the reflectionless condition with a cut-off of $K$ minus a multiple of a fixed bump. By Melnikov's identity
$$K(x)\cdot K(y)+K(x-y)\cdot K(x)+K(y-x)\cdot K(y)=\tfrac12c(x,y)^2$$
and Lemma 2.2 all other terms are bounded, so $\iint c^2\,d\mu\,d\mu<\infty$. The tail of this integral bounds $E(x_1,R)^2$ for a point $x_1\in\Sigma$, so $E(x_1,R)\to0$ as $R\to\infty$, and Theorem 3 applies.

*Checks:* the identity symbolically; the decomposition of the test integral on a random discrete measure; for a line at distance $1$ from $0$ the integral of $c^2$ tends to $4\pi^2$ and the test integral stays bounded.

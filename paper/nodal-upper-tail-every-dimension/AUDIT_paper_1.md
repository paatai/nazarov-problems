Curated by Paata Ivanisvili

# Paper audit 1 — `paper/nodal-upper-tail-every-dimension/main.tex`

"The upper tail of the number of nodal components of analytic Gaussian fields in every dimension", draft 1, 24 pages. Problem N095, catalogue P100-Q3.

- md5 of `main.tex` at the start (05:24 PT) and at the end: `c1d4c96543de82004cba2944bcaf7918`. `main.pdf`: `a07ee9004eb45052669bfe174b476497`.
- Version of this report: final, 06:05 PT, Tuesday 22 December 2026 (first version 05:59 PT).
- The report of the second paper audit was not opened.
- Files in `code_audit1/`: `fixes.diff` (six repairs, tested), `optional_joint_tails.diff` and `optional_many_components.diff` (two further theorems with complete proofs, see Section 9; not needed for the paper), `checks.py`, `checks.txt` (numerical evidence).

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 6 (all of them wording or notation; no statement or proof changes).

I read every line and derived every step twice, without using the target files as a source. All proofs that are given in the paper are complete and correct. The statements that are quoted from the two companion papers are there, with the hypotheses that are needed here. The deviations N1–N7 from the target (list in `STATUS.md`) are correct.

## 2. Statement by statement

"Correct" means: the proof is complete, and I obtained the same constants and exponents.

| Statement | Result | What I recomputed |
|---|---|---|
| Theorem 1.1 | correct | Section 8.1; for (C) at every level and for every bounded open convex $S$ (N4) |
| Theorem 1.2, Corollary 1.3 | correct | Section 8.2, given [Ens, 7.4, 1.2, 8.1] |
| Theorem 1.4 | correct | both bounds; upper bound also for (C) (N5) |
| Theorem 1.5 | correct | (i) Proposition 6.2; (ii) with Proposition 7.1 |
| Optimality remarks after 1.1, 1.2 | correct | $\{F>\ell\text{ on }RS\}$ is covered by $CR^m$ unit cubes; $p_0>0$ because the Cameron–Martin space contains a function larger than $\ell+1$ on the cube |
| Lemma 2.1 | correct | weight $w(\mu)=\prod\min(t+1,\frac32t+1-\lvert\mu_j\rvert)$; $S_1\le(t+1)^m\sigma^4\lvert c\rvert^2$; the inner sum is $\le1+2\sum_{i\le t}\frac1i$; $k'\le\frac{k'}2+2k(3+2\log t)^m$ |
| Remark 2.2 (N7) | correct | Weyl's inequality for $2^m$ summands with exactly $k$ eigenvalues $\ge\sigma^2$ each |
| Lemma 2.3 | correct | $\lVert g/\sin\theta\rVert\le(t(t+1))^{1/2}\lVert g\rVert$; $2^{-m/2}\sqrt2(t+1)^{m/2}(2t)^{2m}\le2^{2m+1/2}t^{5m/2}$ |
| Corollary 2.4 | correct | $A_r=2^r(A'-B)+B=A+B$; $t_i$ is even for $i<r$ |
| Lemmas 2.5, 2.6, 2.7 | correct | notation in the proof of 2.7: issue 3 |
| Lemma 3.1 | correct | maximum of $\varsigma\varphi-\varsigma\xi\cdot(x-y)$: $3\rho^2\tau$ against $\frac32\rho^2\tau$ on the boundary; area formula; Chebyshev |
| Lemma 3.2 | correct | also numerically (17 points, `checks.py`, 5) |
| Proposition 3.3 (N2) | correct | $\log(1/\mathsf J_0)=2mh+C$; ellipse: $\lvert\operatorname{Re}\cos\rvert<\frac98$, $\lvert\operatorname{Im}\cos\rvert\le\frac b{16\rho}$; $\varrho^{-T}\le e^{-bT/32\rho}$; $C_*$ depends on $m,C_g$ only, $h_*$ and $c_*$ also on $r$ |
| Lemma 4.1 | correct | (A), (B), (C) in full; for the ensembles [Ens, (P2)] has exactly (a), (b) and $\mathbb E\,\mathsf e_o(F)\le C$; (c) from trace and norm |
| Proposition 4.2 (N1) | correct | see Section 3 |
| Lemma 4.3 (N6) | correct | $V4^{-D}<\frac12e^{-2h}$; [Ens, Lemma 4.1(i)] is stated for an open ball and a polynomial of total degree $\le D$ |
| Lemma 5.1 | correct | exponents $\frac{\varepsilon_1h}{16}(2+1+2)$ for $Q_\nu$, $\frac{6\varepsilon_1h}{16}$ for the norm; $(m+1)\varepsilon_1/2=\frac1{128}<\frac1{32}$ |
| Lemma 5.2 | correct | outer probability, Fatou, affine dependence of $\nabla\varphi_i$ on $\nabla F_i$ for fixed values |
| Proposition 5.3 | correct | exponent per node: $m\varepsilon_0+\frac18+\frac1{32}-1=-\frac{23}{32}$, better than the $-\frac12$ that is claimed |
| Propositions 6.1, 6.2 | correct | $2\eta h_0^{-1/2}(1-2^{-1/2})^{-1}\le0.976\,\eta$ for $h_0=49$; $\theta\eta_h\asymp h^{1/2}(1+\log h)^{-C_5}$ |
| Proposition 7.1, Lemma 7.2, (7.2) (N3) | correct | see Section 3 |
| Section 8.1 | correct | $1-4q_1$, $2q_1$, $\delta$, $t^2$; the total $(\nu+4\eta)s^m\lvert J\rvert$; each unit cube occurs for at most $2^m$ tiles |
| Section 9 | correct | see Section 3 |

## 3. The points named in STATUS.md

1. **Lemma 2.1.** Correct, see the table. The splitting (2.1) into three sums over adapted bases is justified, because the Hilbert–Schmidt norm of a bilinear form does not depend on the two orthonormal bases, and $S_2$, $S_3$ are over a full basis in one variable. The form $\lVert\cdot\rVert_w$ is positive definite on $\Phi$ by (2.2), so the orthonormal basis $c^{(i)}$ exists.
2. **Proposition 4.2.** The order of the choices is consistent in every case.
   - (A): $\eta_1\le\varepsilon_1\alpha/16$; $\delta_1\le\eta_1/\alpha$ and $m\delta_1\le\varepsilon_1/16$ make $\frac{\delta_1}{4\eta_1}\le\frac1{4\alpha}<\frac1{2\alpha}$, so the integral converges with room; $L_1\ge32m$ and $L_1^2\ge256\alpha/\eta_1$.
   - (B): in (4.5), for $\lvert x\rvert>3\rho$, $1+\frac{\lvert\zeta\rvert}{2\rho}\le\frac52+\frac v{2\rho}\le\frac{5.5v}\rho$, then $\frac{6Dv}\rho\le\frac{12\delta_1v^2}{b_0}\le\frac{v^2}2$ for $\delta_1\le\frac{b_0}{24}$. For $\lvert x\rvert\le3\rho$ the factor is $e^{\delta_1hb/(2b_0)}$. $\eta_1$ does not enter. Numerically the constant in (4.5) is $6.1$ for $b=2$ (`checks.py`, 2).
   - (C): $\rho\le N\le2\rho$, $mD\le\frac N2$; the integral over $v'\ge1$ converges since $4N-2D\ge2$; decay $(C_2/L_1)^{N-2m}$ with $L_1\ge C_2e^{5/\eta_1}$.
   - Ensembles: with $r=r'=\rho$, $\rho^{q_*}=\eta_1h$, [Ens, (P3)(c)] gives $e^{(C_3-\vartheta)\eta_1h}$, and $\vartheta=C_3+5/\eta_1$ is chosen after $\eta_1$. $h_{\max}=c_2\mathsf d$ gives $\rho\le(\eta_1c_2)^{1/q_*}L$, inside the range $r\le c_0'L$.
3. **Section 7.** $u$ is a polynomial of degree $\le2n$ for (K), $\ell\ne0$. $\Gamma=C_9^2e^{\varepsilon_2h}$ is what Lemma 3.1 needs, because $\lvert\bar F-\ell\rvert$, not $\lvert u\rvert$, is maximal at $y_i$. The density of $(\bar F,\nabla\bar F)$ is that of Lemma 5.1 for the single map $\psi_o$; $\partial_\tau\Phi=\mathsf b\,\mathsf D^n\cdot2\tau$ with $\lvert2\bar F\rvert\ge\lvert\ell\rvert$. Exponent per node: $\frac1{32}+2m\varepsilon_2+2m\varepsilon_0-1\le-\frac{11}{16}$. The order of choices ($\rho_1$ from (W1), then $\delta_2$ from (W2), then $r$) is consistent; $\lvert\mathcal O\rvert$ depends on $\rho_1$ only. The formulas for the windows, the frequencies on the torus and the degrees $[j_0-g,j_0+g]$ on the sphere were also checked numerically.
4. **Proposition 5.3, Step 1.** $\omega(\operatorname{Im}s)\le e^{Amh}$ on $\mathcal D$ uses only $\eta_1\le1$, so $C_g$ does not depend on $\eta_1$. $C_*=C_*(m,C_g)$ is fixed before $r$. $\mathcal D$ lies in $\{\lvert s\rvert<\varrho-1\}$, as $\lvert s\rvert\le\sqrt{26m}\,\rho<6\sqrt m\rho$.
5. **Section 8.2.** In [Ens, Section 7.4] the core estimate (Proposition 6.2 there) enters once, for $\sum_j(\mathsf n_j-M)_+$, after the choice $M\ge C(s)C_0$. The numbers $C_{10}$ ($\mathbb EN\le C_{10}V$) and $\mathbb E\,\mathsf B_j$ come from local estimates (Lemmas 7.1(iii), 7.5(iii) there). The other exceptional event has probability $e^{-\epsilon_1^2V/8}$. So the replacement is legitimate.
6. **Section 9.3, property (b).** (A): $\lVert\mathsf g\rVert^2\le C\sum4^{-\lvert\mu\rvert}(2\mu)!/(\mu!)^2\le C(2d+1)^m$, and $\lVert\mathsf gP\rVert\le C^d(d!)^{1/2}$. (B): for $v\ge16d$, $(ev/2d)^{2d}\le e^{v/2}$ because $1+\log w\le w/2$ for $w=v/2d\ge8$. Both checked numerically (`checks.py`, 6).

**Uniformity of constants.** In the cases (K), (T), (S) every constant depends on $m$, $\ell$, the constants of the ensemble and the displayed parameters; $L$ enters only through $L\ge L_0$, and for bounded $L$ the bounds are trivial ([Ens, Section 2.1]). The centre of the ball of frequencies in (T) may depend on $L$; it appears only in factors of modulus one on $X$.

**Theorems used from outside.** Bézout (through [Ens, Lemma 4.1(i)], with non-degenerate solutions after a small linear perturbation), Markov's inequality for polynomials, the area formula, Weyl's inequality, Gaussian isoperimetry (Borell; Sudakov–Tsirelson), Šidák's inequality (here $\{\mathsf M\le e^{C_{14}d}\}$ is an intersection of symmetric slabs, so the original theorem suffices), Pitt's theorem. All of them are used within their hypotheses. (The Borell–TIS inequality, entropy of zero sets, Yomdin's and Bertini's theorems are not used in the paper.)

## 4. Quoted statements of the companion papers

I compared each citation with the text of `paper/nodal-upper-tail-plane/main.tex` and `paper/nodal-upper-tail-ensembles/main.tex`. All numbers and hypotheses agree.

| Citation | Found |
|---|---|
| [Plane] Theorems 1.1, 1.2, Propositions 1.3, 1.4, Lemma 2.1 | as described |
| [Plane] Lemma 2.2 ($p\le Ce^{-\tau\lvert\xi\rvert}$), Section 2.3 | yes, with $D=\{\lvert\operatorname{Im}z\rvert<\tau/2\}$ |
| [Plane] Lemma 2.4 (regularity) | the proof uses stationarity, $C^3$ paths and positive variances; so it holds for (C), as the paper says |
| [Plane] Lemma 3.1 (peaks) | deterministic, for $u\in C^\infty$ with $\nabla u\ne0$ on $Z(u)$ |
| [Plane] Section 8.1, Lemma 8.1 (stability), Lemma 8.2 (tiles) | deterministic on the event of Lemma 2.4; no further property of $F$ |
| [Plane] Sections 8.3–8.5 | the arguments repeated in Section 8.1 |
| [Ens] Section 2.1, (2.3), Section 2.2 (P1)–(P4) | constants and ranges as used |
| [Ens] Sections 3.4, 3.5, Lemma 4.1(i) | degrees of products; orthonormal basis; number of components in a ball |
| [Ens] Proposition 6.2, Section 7.4, Lemmas 7.4, 8.1, Section 8.1, Theorems 1.1, 1.2, Proposition 1.5, Section 9 | as described |

## 5. The question of the source, and the credits

- **Source.** Nazarov–Sodin 2016, §1.6.3, and Sodin's Question 7 are quoted correctly (compared with arXiv:1507.02017v1 and with the lecture notes on the author's page). The ensembles named there (trigonometric polynomials with the cube cut-off, Kostlan's ensemble) are covered in every dimension $m\ge2$ by Theorem 1.2 and Corollary 1.3, and the stationary fields under conditions on the spectral density by Theorem 1.1. The paper does not claim more than that.
- **Sheet N095.** Items (12), (16), (22), (28), (29) say what the paper attributes to them. Item (28) has class (C) at the level $0$ and for cubes; item (16) has the lower tail at every level.
- **Literature.** I opened [NS09] (Theorem 1.1), [NS16], [Roz17] (Theorem 1.3), [RV19] (Theorem 1.4; the quotation on the upper tail is exact and stands before the proof of that theorem), [BMR20] (Corollaries 1.6, 2.18), [McA26] (Theorem 2.4, Corollary 2.5; for the level $0$ and $m\ge3$ the hypothesis fails when the critical level is positive, as the paper says), [LP23] (Theorem 1.1; see issue 2), [LP26] (Theorems 1.6, 1.9), [DL22] (Theorem 8), [DRRV23], [GS24], [AL25], [GW11], [Anc24], [KN20], [FY26], [DB26]. Apart from issue 2 the descriptions are fair.
- **Bibliographic data.** 21 of the 23 published items agree with Crossref in volume, number, pages and year. For [Roz17] the record has only the online date, for [Sod16] only the volume is registered. The 20 arXiv numbers are right.
- **Search for earlier work** (05:45–06:00 PT, 14 arXiv queries and two web searches: concentration and large deviations of nodal counts, Kostlan and Bargmann–Fock, overcrowding, rarefaction, multivariate Vandermonde matrices, singular values at two degrees, Hilbert functions). No earlier upper tail near the mean at the natural speed for a field that is not an eigenfunction field in dimension $m\ge2$, and nothing like Lemma 2.1. The claims "new as far as we know" are justified.

## 6. Issues

All are MINOR. The exact old and new texts are in `code_audit1/fixes.diff`; each old text occurs once.

1. **Abstract.** "We also show that at least $\kappa$ components lie in a given bounded open set with probability $\exp(-\kappa^{1+1/m+o(1)})$" does not say for which functions. Theorem 1.4 has both bounds only for (A) and (B). New: "For the Bargmann–Fock field, among others, we also show that …".
2. **Section 1.4, [LP23].** The theorem has the hypothesis (A1): the spectral measure has a nontrivial absolutely continuous part. Without it the statement is false for compactly supported measures (for two atoms the number of zeros in an interval is bounded). New: "that are Gaussian, or compactly supported with a nontrivial absolutely continuous part".
3. **Proof of Lemma 2.7(ii).** In $\lvert\cos(i(\vartheta+i\vartheta'))\rvert$ the letter $i$ is the index and the imaginary unit at the same time. New text with $\zeta=\cos\vartheta$, $\vartheta\in\mathbb C$, $v=\lvert\operatorname{Im}\vartheta\rvert$.
4. **Proof of Lemma 7.2.** $g=\lceil mD\rceil$, but $mD$ is an integer. New: $g=mD$.
5. **After Theorem 1.1.** "The new part is the upper tail for $m\ge3$" is incomplete for (C), where the case $m=2$ at the levels $\ell\ne0$ was not known either (item (28) of the sheet has the level $0$ only). New: "… for $m\ge3$ and, for (C), also for $m=2$ at the levels $\ell\ne0$".
6. **Section 4.3, before (4.4).** $C_g$ is a constant that depends on the function $g$; the same symbol is the constant of Proposition 3.3 in Section 5. New: $C(g)$.

`fixes.diff` was applied with `patch -p1` to a copy; three runs of `pdflatex` give 24 pages without errors, warnings, undefined references, overfull or underfull boxes.

## 7. House style

Author line and `pdfauthor` as required; the acknowledgment subsection occurs once, is unnumbered and has the prescribed sentence; no other mention of tools; no e-mail addresses; no internal vocabulary (the words "target", "audit", "blind" do not occur); the sheet is cited as a problem sheet. Pages looked at: all 24; no layout problems. (Cosmetic: page 24 has only one bibliography item.)

## 8. Numerical checks

`checks.py` (32 seconds, output in `checks.txt`): Lemmas 2.1 and 2.3 for clustered nodes ($m=1,2$, 60 digits; no violation, the left side is at most $0.07$ of the right side); (4.5); the norm identity in case (A); the windows of Section 7 (identity $\mathcal W[Q]\circ\psi_o=wQ$, degrees on $\mathbb S^2$, frequencies on the circle, norm for (K)); Lemma 3.2 for $u=\mathsf D^n(\bar F^2-\ell^2)$ with 17 points; the function $\mathsf g$ of Section 9.

## 9. Two optional additions (not required)

The hostile audit of the target contains two supplements that go beyond the paper, S4 and S1. The author of the target has checked them. I derived both again in the notation of the paper and wrote them as text for it. **Both proofs are complete and correct**; so each of them now has an author and two independent checks. The diffs apply after `fixes.diff` (or without it), alone or together, in both orders; the paper then has 24 pages with one of them and 25 with both, without warnings.

1. `optional_joint_tails.diff`. *For (A), (B), (C), $\ell\in\mathbb R$, $N_u=N(F-\ell;u+(0,1)^m)$, every finite $\mathcal C\subset\mathbb Z^m$ and all $\kappa_u\ge1$:*
$$\mathbb P\{N_u\ge\kappa_u\ \forall u\in\mathcal C\}\le\prod_{u\in\mathcal C}C\exp\big(-c\,\kappa_u^{1+1/m}(1+\log\kappa_u)^{-C}\big).$$
This is the joint form of the upper bound in Theorem 1.4. It gives the joint exponential tails that Section 10, (2) of the plane paper asks for, in every dimension and without separation. Points checked: the two facts taken from the proof of Proposition 6.1 do not involve $\eta$; Hölder's inequality for outer expectations (measurable majorants); $\frac12+\sum_j\frac1{4(1+j)^2}=\frac12+\frac{\pi^2}{24}<1$; $(1+j)^2\mathsf w(2h_j)\le C\theta_j$; $\frac12\kappa\,\mathsf w(c_8\kappa^{1/m})\ge c\,\kappa^{1+1/m}(1+\log\kappa)^{-C_5-2}$; bounded multiplicity of the balls. I recommend this addition.
2. `optional_many_components.diff`. *Kostlan's ensemble: for all $\ell$ and $a_0>0$, $\mathbb P\{N(F_n-\ell)\ge a_0n^m\}\le\exp(-c\,n^{m+1}(\log n)^{-C})$ for $n\ge n_0$; and $\mathbb P\{N(F_n)\ge a_1n^m\}\ge\exp(-Cn^{m+1})$ for some $a_1>0$.* The published bound is $\gamma_1e^{-\gamma_2n}$ ([DL22, Theorem 8], for the total Betti number). Points checked: Section 7 holds with $h_{\max}$ replaced by $\kappa_0n$, with constants that depend on $\kappa_0$; the peaks of height at most $2\kappa_0n$ number at most $C\kappa_0^{m/2}n^m$, because on balls of radius $\asymp(\kappa_0n)^{1/2}$ one Taylor polynomial of degree $\asymp\kappa_0n$ suffices; $\sum_j\eta_j=\frac{\pi^2}{24}a_0<\frac{a_0}2$; in the lower bound $\dim H\le(n+1)^m$ and $\log(1/r_n)\le Cn$. Literature: nine further arXiv queries and one web search (rarefaction, random real algebraic hypersurfaces, Betti numbers, large deviations for Kostlan's ensemble) gave Gayet–Welschinger, Diatta–Lerario, Ancona, and Bayraktar–Karaca (arXiv:2212.02343, sub-Gaussian curves); all have exponents of the order of the degree.

## 10. What was not checked

The proofs inside the two companion papers were read only as far as they are used here (they have their own audits). The numerical checks are evidence, not part of the proof.

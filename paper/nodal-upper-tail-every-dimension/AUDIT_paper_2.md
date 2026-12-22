Curated by Paata Ivanisvili

# Paper audit 2 — paper/nodal-upper-tail-every-dimension (draft 1)

Audited: `main.tex` md5 c1d4c96543de82004cba2944bcaf7918 (24 pages), 05:20–05:45 PT, 22 December 2026. The report of audit 1 was not opened, nor the blind files of the target. **First version, 05:45 PT.**

## Verdict: ACCEPT WITH FIXES — 0 FATAL, 0 MAJOR, 6 MINOR

Every statement is correct as printed, apart from the points below, and every proof is complete. I derived each step again. The repairs are in `code_audit2/fixes.diff` (tested: applies with `patch -p1`, three runs, 24 pages, no warnings).

## 1. Statements and proofs

| Statement | Result | What was checked |
|---|---|---|
| Lemma 2.1 | correct, complete | count of representations $w(\mu)$; codimensions of $I$, $I'$; the gain $\sigma^4\dim I'$ in $S_1$; (2.3) and the sum $3+2\log t$; the absorption $k'/2$. Numerically: no violation for random, clustered and nearly collinear nodes, $m\le3$ (`check_lemma21.py`) |
| Remark 2.2, Lemmas 2.3, 2.5–2.7, Corollary 2.4 | correct, complete | parity classes and the factor $(\sqrt2t)^{m}$; the recursion $A_{i+1}=2A_i-B$; maximal minors; the three bounds for Chebyshev polynomials |
| Lemma 3.1 | correct, complete | the maximum lies inside $W$; area formula; at least $K/2$ good sets for half of the $\xi$ |
| Lemma 3.2, Proposition 3.3 | correct, complete | the image of the strip under $4\rho\cos$ stays in $\mathcal D'$; tail of the Fourier series; $C_*$ does not depend on $r$ |
| Lemma 4.1 | correct, complete | $p\int e^{-2\xi\cdot y}\varpi$ bounded and integrable in the three cases; trace and norm for (c) |
| Proposition 4.2 | correct, complete | all three cases; in (B) the estimate (4.7), also for $|x|>3\rho$; order of the constants $\eta_1,\delta_1,L_1,h_1$; (P3) of the ensembles paper with $r=r'=\rho$ |
| Lemma 4.3 | correct, complete | different peaks give different components of $\{P>\tau\}$ |
| Lemmas 5.1, 5.2, Proposition 5.3 | correct, complete | test functions; $\det(\mathrm{Id}+\mathsf E)$; Kac–Rice with random $\xi_i$ and outer probability; the signs $\pm o_i$ in the case (K); final exponent $-0.71h$ |
| Propositions 6.1, 6.2, Theorem 1.5(i) | correct, complete | sum of the densities $2\eta_{h_j}$; colouring; outer expectations |
| Section 7, Theorem 1.5(ii) | correct, complete | see Section 2 |
| Section 8.1, Theorem 1.1 | correct, complete | both tails for (A), (B), (C), every level, every convex $S$; the quoted Lemmas 2.4, 3.1, 8.1, 8.2 of the plane paper use only the regularity stated here, so they hold for (C) |
| Section 8.2, Theorem 1.2, Corollary 1.3 | correct, complete | Section 7.4 of the ensembles paper uses its core estimate exactly once, for the last sum; (8.5), (8.6) hold for every $C_0$ |
| Section 9, Theorem 1.4 | correct, complete | patterns; both norms; small balls and Šidák's inequality |

The points N1–N7 of `STATUS.md`, where the paper differs from the report of the target: N1 (windows), N2 (Chebyshev series), N3 (rational charts), N4 (class (C) at all levels, all convex $S$), N5 (Theorem 1.4), N6 (factor $\rho^m$), N7 (Remark 2.2): **proof complete and correct** in all seven cases.

## 2. The points of special attention

- **The square in Lemma 2.1.** Two factors of size $\sigma$ on $Y$ give $|\phi_c(gg')|\le\sigma^2|c|$; summing over a basis of $I'$ costs only $(t+1)^m$. The weights $w\ge1$ are needed for (2.2) and (2.3) at once. Correct.
- **Very low peaks.** For heights $\ge h_{\max}=c_2\mathsf d$ the function is a polynomial of degree $C\mathsf d\le Ch$ in one chart, so Step 1 needs no approximation. $\omega_o$ costs $e^{\varepsilon_2h}$, which is paid by $\Gamma$ and $\theta_*$. The union over $h_j$ uses $\mathsf d\ge L$. Correct.
- **Levels $\ell\ne0$.** For (K) $\mathsf D^{n/2}\ell$ is not a polynomial for odd $n$; $\bar F^2-\ell^2$ repairs this, and $|\bar F+\ell|\ge|\ell|$ in $W_i$ because $e^{-h}\le|\ell|/2$. The density bound is applied to $(\bar F,\nabla\bar F)$ and not to $u$. No parity of $F_n$ is used at $-o$: the chart $\chi_{-o}$ is used. Correct.
- **Manifolds.** Windows exist only for $\rho_h\le cL$, that is, $h\le h_{\max}$; the rest is Section 7. Correct.
- **The question.** The quotation from Nazarov–Sodin, §1.6.3, is verbatim. Part (a) of N095 (balls $B_R$, level $0$) is Theorem 1.1 with $S$ the unit ball, for three classes of spectral measures; part (b) is Theorem 1.2 and Corollary 1.3. The paper does not claim more: not all spectral measures of their Theorem 1, not all tame ensembles.
- **Related papers.** `nodal-concentration-exponent`: other question (power of $\varepsilon$ for spherical harmonics), no overlap in the results; it should be cited (F5). `gef-deviations`: no overlap; common to both is overcrowding, where Krishnapur's theorem is the model and should be cited (F4).

## 3. Issues (all MINOR; old and new text in `fixes.diff`)

- **F1** (abstract). The estimate $\exp(-\kappa^{1+1/m+o(1)})$ is announced for all functions of the list. Theorem 1.4 proves it for (A), (B); for (C) only the upper bound; for the ensembles nothing.
- **F2** (Section 1.2). The flat band-limited ensembles are examples of (S) only for large $L$: for $m=4$, $\alpha_0^2=0.9$, $L^2=4.35$ the band is $\{1\}$, while $2\in[\alpha_1L,\alpha_2L]$ whenever $\alpha_1^2\le\frac4{4.35}\le\alpha_2^2$. New sentence: the lower bounds are needed for $L\ge L_0$ only.
- **F3** (Section 1.2). $\mathbb N$ is not defined; it has to exclude $0$ (Corollary 2.4, Lemma 5.2, Proposition 5.3).
- **F4** (Section 1.4). Credit: Krishnapur 2006, Theorem 1, for zeros of the Gaussian entire function.
- **F5** (Section 1.3). The dependence of $c$ on $\varepsilon$ is not discussed; one sentence, with the companion paper on the optimal power for spherical harmonics.
- **F6** (Section 7.2). $\lceil mD\rceil$ with an integer $mD$.

## 4. Literature

Opened: NS16 (§1.6.3, Theorem 1), RV19 (Theorem 1.4 and the quoted sentence: verbatim), BMR20 (Corollaries 1.6, 2.18), McA26 (Theorem 2.4, Corollary 2.5, arm-decay assumptions), DRRV23, DL22 (Theorem 8), LP23 (Theorem 1.1), LP26 (Theorems 1.6, 1.9), Roz17 (Theorem 1.3), KN20, FY26, DB26, Kri06. All statements are quoted correctly. Two searches (05:30 PT) found no result on the upper tail at the natural speed for $m\ge3$ and nothing like Lemma 2.1.

House style: author line, `pdfauthor`, acknowledgment sentence and the wording of the novelty claims follow the rules.

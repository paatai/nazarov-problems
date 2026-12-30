Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 1. Cosmetic: 3 (one of them on the sheet). All theorems, lemmas, propositions and corollaries are true as printed, and the proofs are complete. The minor issue is one sentence of Remark 5.1 ("we do not know …"): the question asked there has an easy answer.

Read: `paper/turan-constant-four-sets/main.tex`, md5 8afa7ca60105ac24918c3c3defb7999d, and main.pdf, 11 pages (commit babe29bbb). Audit 2, started 2026-12-30 06:01 PT, finished 2026-12-30 06:23 PT. I did not open the report of auditor 1.

# N129, paper audit 2: "Turán's lemma for measurable sets: dense sets and widely spread frequencies"

## 1. Table of the statements

| statement | verdict | what was done |
|---|---|---|
| Section 1.6 (β) | VALID | f concave, f(0+) = f(1) = 0, β(1) = log 2, 2e/π = 1.7305 |
| Lemma 2.1 | VALID | means over J_k, kernel ≤ 4^{1−k}/(πy), geometric series |
| Lemma 2.2 | VALID | (2.4), reflected zeros, zeros on the circle, (b): u = log|P| on the circle, |∇P_y| = P_y/y, mean value 0; 300 random sums |
| Lemma 2.3 (a), (b), (c) | VALID | new form, read before only by its author. (2.5) by Fatou; H(2) = δ(β−T); averaging over [−κ,1+κ]; Harnack in |ζ−2| < 1; β−T ≤ 1; first κ, then K₀, independent of δ; limit for arbitrary frequencies; adversarial test |
| Remark 2.4, Lemma 2.5 | VALID | bathtub weight; both signs of λ; Q for λ₊ by conjugation |
| Lemmas 3.1–3.4 | VALID | Langer with the count m + S(b−a)/2π; the integral 0.930 ≤ 1; 3.35 < 4; 8/δ |
| Proposition 3.5 | VALID | N ≤ 2m, X, gradient ≤ 2R/(R−1)² ≤ 8/R, order R, ε′, h |
| Theorem 1.1 (Section 4) | VALID | constants (1)–(7); μ_s is admissible and carried by E; e_{j+1} = a_j; pigeonhole; mean over the block; (β+4γ)m ≤ bm; LP test for n = 2..5 |
| Corollary 1.2 | VALID | δ_k ≤ δ < σδ_k, base 2σ²/δ = A|I|/|E| |
| Theorem 1.3 | VALID | one reader before. Stopping index, m′ ≤ θn−1 ≤ θ(n−1), mean over E by (2.1), multiplicities with 2K |
| Remark 4.1 | VALID | maximum 1.2785 at x = 0.7822 |
| Remark 5.1 | one sentence FALSE | issue 1 |
| Proposition 5.2, Corollary 5.3, text after it | VALID | issue 3 is cosmetic; the constant 2e for the uniform measure |
| Theorem 1.5 | VALID | ϱ nondecreasing, 1+|G| ≤ 2; 3435 random cases |
| Theorem 1.4 | VALID | mediant, α ≤ 1/4, 3.6408 < 3.65, n ≥ 103 (n = 102 fails by 0.0017); LP test for n = 2..5 |
| Section 1.3 (a), (b) | VALID | gaps ≤ (1−δ)r|I|; T_N(1/sin(πδ/2)); β(δ) − log cot(πδ/4) ≥ 0.306 on (0,1] |
| Abstract, Sections 1.1, 1.4, 1.5 | VALID | issue 2 is cosmetic; sources in section 5 |
| Sheet N129, Section on the constant 4: (c), (g), (h), proofs in brief, limits | VALID | agrees with the paper; issue 4 is cosmetic |

## 2. Issues

Every old text occurs exactly once. The patched paper (11 pages) and the patched sheet (14 pages) build without warnings. All texts are in `n129_AUDIT_sets_2_code/issues.py`; `main_patched.tex` contains issues 1–3 and improvement a.

### Issue 1 (minor)

**Place.** Remark 5.1.

**What is wrong.** "we do not know whether these costs can occur in all steps at the same time" is wrong: they can, and the example is the one of Remark 2.4. Let $|I|=1$, $p(t)=(1-e^{i\omega t})^m$, $|1-e^{i\omega x_0}|=2$, and let $E$ be the set $\{t\in I:|1-e^{i\omega t}|\le c\}$ with $|E|=\delta$. Then $S_0=m\omega$, and $p'=-im\omega e^{i\omega t}(1-e^{i\omega t})^{m-1}$, $p'-im\omega p=-im\omega(1-e^{i\omega t})^{m-1}$. So for both choices of $\lambda$ we have $|q_1|=S_0|1-e^{i\omega t}|^{m-1}$, and by induction $|q_{i+1}|/(S_i|q_i|)=1/|1-e^{i\omega t}|$ in every step. Every step costs $\int\log\frac2{|1-e^{i\omega t}|}\,d\mu\to\beta(\delta)$, and $D_\mu(p)$ is $m$ times this number. So (5.1) is sharp, and $e^{\beta(\delta)}$ is the exact base if $\sup_E|p|$ is replaced by the geometric mean of $|p|$ over $E$. What is not known is the best constant for $\sup_E|p|$.

paper/turan-constant-four-sets/main.tex, line 446. Old:

```latex
So for lists with a large spread the constant $4$ is not the natural one. By Remark~\ref{rem:sharp} the cost $\beta(\delta)$ of one step is exact, but we do not know whether these costs can occur in all steps at the same time. For one progression with a large step the constant is smaller, see (b) in Section~\ref{ss:limits}.
```

New:

```latex
So for lists with a large spread the constant $4$ is not the natural one. The proof gives more: in the theorem $\sup_E|p|$ can be replaced by the geometric mean $\exp\bigl(\frac1{|E|}\int_E\log|p|\,dt\bigr)$. For the geometric mean the costs $\beta(\delta)$ in \eqref{eq:spreadsteps} are exact, also if all steps are taken together. Let $|I|=1$, $p(t)=(1-e^{i\omega t})^m$, $|1-e^{i\omega x_0}|=2$ and $E=\{t\in I\,\colon\ |1-e^{i\omega t}|\le c\}$ with $|E|=\delta$. Then $|q_{i+1}|/(S_i|q_i|)=1/|1-e^{i\omega t}|$ for every $i<m$. So every step costs $\int\log\frac2{|1-e^{i\omega t}|}\,d\mu$, which tends to $\beta(\delta)$ for $\omega\to\infty$ by Remark~\ref{rem:sharp}, and $D_\mu(p)$ is $m$ times this number. For the supremum over $E$ we do not know the best constant. For one progression with a large step it is smaller, see (b) in Section~\ref{ss:limits}.
```

### Issue 2 (cosmetic)

**Place.** Abstract, (1).

**What is wrong.** The text says that $r$ depends only on $\theta$ and on a lower bound for $|E|/|I|$. This is right for the constant 4. For "every constant larger than $2/\theta$" the number $r_0(\delta_0,\theta,A)$ of Corollary 1.2 depends also on the constant.

paper/turan-constant-four-sets/main.tex, line 39. Old:

```latex
There is no condition on the frequencies, and every constant larger than $2/\theta$ is sufficient.
```

New:

```latex
There is no condition on the frequencies. Every constant larger than $2/\theta$ is sufficient, with a number $r$ that depends also on this constant.
```

### Issue 3 (cosmetic)

**Place.** Proof of Proposition 5.2.

**What is wrong.** Lemma 2.3(c) asks $B>0$, but $\sup_{J_i}w$ can be $0$.

paper/turan-constant-four-sets/main.tex, line 459. Old:

```latex
such that $\sum_iB_i|J_i|\le1+\eta'$ for $B_i=\sup_{J_i}w$.
```

New:

```latex
such that $\sum_iB_i|J_i|\le1+\eta'$ with numbers $B_i>0$ for which $w\le B_i$ on $J_i$.
```

### Issue 4 (cosmetic)

**Place.** Sheet N129, Section on the constant 4, item (g).

**What is wrong.** The same point as in issue 2.

problems/N129-…/problem.tex, line 122. Old:

```latex
There is no factor, and every constant larger than $2/\theta$ is possible in place of $4$.
```

New:

```latex
There is no factor, and every constant larger than $2/\theta$ is possible in place of $4$; then $r$ depends also on this constant.
```

## 3. The points named in the task

- **Repeated frequencies.** Section 4.2, (6.2) and the end of the proof of Theorem 1.3 pass to the limit in the inequality itself, uniformly on I, with constants that do not depend on the list. In Theorem 1.3 the factor 2 in 2K is needed, and it is there. Lists with fewer than 1/θ elements never satisfy the hypothesis of Theorem 1.3 (an interval around one element contains 1 > θn), so nothing is claimed for small n.
- **Sets of small measure.** K₀(η), θ and K do not depend on δ. This is the point of the estimate β(δ) − T ≤ 1 in Lemma 2.3(b). Theorem 1.3 is true for all |E| > 0.
- **End points.** In Theorem 1.1 the maximum point may be an end point of I; then the longer part is I itself. In Theorem 1.4 the cases of one interval, of touching intervals (g = 0), of a degenerate second interval and of open intervals are covered. In Theorem 1.5 ess inf E = 0 is allowed.
- **Complex frequencies.** The paper claims nothing for them. Only Theorem 1.5 extends without a change, to Im λ_j ≤ 0, because [L1, Theorem 1.2] is proved in this generality.
- **Limits and compactness.** (i) (2.5): ε → 0 by Fatou, poles of V are a discrete set. (ii) Arbitrary frequencies in Lemma 2.3: log|Q_ν| and log|Q′_ν| are bounded in L² by (2.1) and converge almost everywhere, so they converge in L¹. (iii) V(x−iκ²) is periodic, so the maximum exists. (iv) ∫log|q|dμ_s is continuous in s. All correct.
- **What is known, what is new.** Every sentence was compared with its source, as far as I could open it (section 5; [Na], [Re] and [Tu] were not opened). No published improvement of Nazarov's 316 for general sets was found.

## 4. Numerical tests (own programs, `n129_AUDIT_sets_2_code/`)

- `lemmas.py`: Lemma 2.2 (no violation; |V−1|Sy/m ≤ 0.78); Lemma 3.3 (largest integral 1.90, bound 4); Lemma 2.3(b) with an adversarial search over coefficients and frequencies: excess over β(δ) at most 0.163, 0.010, 0.003 for S/m = 20, 100, 1000.
- `dense_sets.py`: Theorem 1.1, density 0.3, 0.5, 0.8 in each of 10 cells, n = 2..5: log(ratio)/(n−1) is at most 0.75·β(δ).
- `main_ineq.py`: Theorem 1.4, |E| = 0.75 and 0.9, n = 2..5: at most 0.905 and 0.434 (bounds 2.387 and 2.205). Theorem 1.3 in the geometric form, S/m = 300: D/m ≤ β(δ) + 0.005. Theorem 1.5: the quotient never exceeds 1/√2.
- The linear programs replace |p| ≤ 1 by 16 half-planes on a grid, so their values are slightly too large. This is evidence only.

## 5. Sources

Opened: [Fr] (arXiv:2606.24823: one of two farthest points, geometric means on the original set), [Ko] (Theorem 2: base C/γ with an unspecified C), [TY] (the equality case for every degree, so also for an even number of frequencies), [L1] (Theorems 1.2, 1.3, Corollary 1.4(b)), [L3] (constant 21), [L4, Section 10], [S, Theorem 1.1], [Rep, Theorem A]: all described correctly. The data of [Ko] and [TY] agree with Crossref. Not opened: [Na], [Re], [Tu]. For the removal of one extreme frequency the sheet names Section 1.4 of [Na].

## 6. Formal points

In order: author line and PDF data, acknowledgments sentence, no e-mail addresses, no other product or company names, no undefined references, no overfull boxes. My build gives the same text as the PDF in the branch.

## 7. Optional improvements

**a.** Theorem 1.3: the geometric mean (see issue 1) can be put into the statement. The proof needs no change; for lists with multiplicities $\log|p_\nu|\to\log|p|$ in $L^1(I)$ by (2.1). Line 85. Old:

```latex
\sup_I|p|\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\sup_E|p|
\]
for all measurable $E\subset I$ with $|E|>0$ and all $p\in\HL$.
\end{theorem}
```

New:

```latex
\sup_I|p|\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\exp\Bigl(\frac1{|E|}\int_E\log|p|\,dt\Bigr)\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\sup_E|p|
\]
for all measurable $E\subset I$ with $|E|>0$ and all $p\in\HL$, $p\ne0$.
\end{theorem}
```

**b.** Theorem 1.4: the exact maximum of the product is 3.4821 (the text estimates it by 3.65). With 3.49 the factor n² disappears for n ≥ 62.

**c.** `code/constants.py` contains checks of an older text (4√2 ≤ 6, (3/2)² ≤ 3.65, f(1/4) = 0, f > 0 on (1/4,1]); delete them.

**d.** Theorem 1.5: add "The theorem and its proof are true also for complex λ_j with Im λ_j ≤ 0".

**e.** After Theorem 1.3: for |E|/|I| → 0 the proof gives every constant larger than 2e/π = 1.73…, because β(δ) = log(2e/(πδ)) + o(1).

## 8. Log

- 2026-12-30 06:01 PT: rules read, files fetched, md5 confirmed.
- 06:02 PT, Section 1 read; checked: Corollary 1.2 (sigma, delta_k, base 2 sigma^2/delta = A|I|/|E|), Section 1.6 (f concave, beta(1)=log 2, 2e/pi=1.7305), n>=103 in Theorem 1.4 (n=102 fails: 9.2499 > 9.2486), Theorem 1.3 is empty for n < 1/theta, Section 1.3 (a), (b) (T_N(1/sin)=..., cot(pi delta/4)), (2.1), Lemma 2.1 (constants m(1+log A), 4^{1-k}/(pi y)): correct. To check: the claims on [Na], [Fr], [Ko], [TY], [L1], [L3], [L4, Section 10], [R], [S].
- 06:03 PT, Lemma 2.2 (formula (2.4), reflected zeros incl. |w_k|=1, (a), (c); (b): u = log|P| on the circle, |grad P_y| = P_y/y, division by dN=S) derived again: correct.
- 06:03 PT, Lemma 2.3 (new form, first independent reader): (2.5) by Fatou; (a) with P_1 >= 4/(5 pi); (b): majorant H, H(2)=delta(beta-T), averaging over [-kappa,1+kappa], Harnack in the disc |zeta-2|<1, beta-T<=1, order kappa, K_0 (independent of delta); limit for arbitrary frequencies (L^2 bound by (2.1)); (c) by scaling; Remark 2.4 (bathtub); Lemma 2.5 (both signs, Q for lambda_+): all correct.
- 06:04 PT, Lemma 3.1 (Langer), 3.2 (constant 0.930 <= 1 in the integral), 3.3 (1/2 (log 4e)^2 + 1/2 = 3.35 < 4), 3.4 (8/delta), first half of 3.5: correct.
- 06:04 PT, Proposition 3.5 (X, gradient 2R/(R-1)^2 <= 8/R, N <= 2m, order R, eps', h), Section 4.1-4.5 (constants (1)-(7), reductions, mu_s admissible and carried by E, 2r = h sigma_G/2, (4.3), e_{j+1}=a_j, pigeonhole, (4.4)): correct.
- 06:05 PT, Section 4.6 (strips increase, 8m'/L, (beta+4 gamma)m), Theorem 1.1 proved; Remark 4.1 (max 1.2785 at x=0.782); Section 5: Theorem 1.3 (stopping index, m' <= theta n - 1 <= theta(n-1), multiplicities with 2K), Remark 5.1, Proposition 5.2, Corollary 5.3, 2e for uniform measure: correct. Cosmetic: Lemma 2.3(c) asks B>0, but B_i = sup w may be 0 in Proposition 5.2.
- 06:05 PT, Section 6: Theorem 1.5 (rho nondecreasing, 1+|G| <= 2), Theorem 1.4 (mediant, alpha <= 1/4, 0.7638+0.1443, 1.909^2 = 3.645 < 3.65): correct, if [L1] says what is quoted. All proofs of the paper read once: no error found so far. Next: companion papers, literature, then numerical tests.
- 06:06 PT, companion papers opened: [L1] Theorem 1.2 (for Im lambda <= 0) and Corollary 1.4(b) (rho(1+x) = rho_0(x)), Theorem 1.3 (intervals, A=4): quoted correctly; [L3] constant 21; [L4] Section 10 (two intervals, step 4 pi); [S] Theorem 1.1; [R] Theorem A: described correctly.
- 06:07 PT, literature: [TY] (equality case e^{i(nz/2+c)}T_n(sec(s/4)cos((z-c0)/2)), all degrees n, so also an even number of frequencies: cited correctly), [Fr] (one of two farthest points, geometric means on the original set: described correctly), Crossref data of [TY], [Ko] correct.
- 06:07 PT, sheet N129 read, Section on the constant 4: (c), (g), (h), the brief proofs, "Sources and checks", "What the theorem does not cover", list of papers: agree with the paper. [Na, Section 1.4] is named there for the removal of an extreme frequency, as in the paper.
- 06:10 PT, own tests (n129_AUDIT_sets_2_code/lemmas.py): beta(d) - log cot(pi d/4) >= 0.3068 on (0,1] (so the two bases in 1.3(b) are ordered); Lemma 2.2: 300 random sums, no violation; |V-1|Sy/m <= 0.78; Lemma 3.3: largest integral 1.90 (bound 4); Remark 4.1: 1.27846 at x=0.7822; Lemma 2.3(b), adversarial search with the bathtub weight: excess over beta(delta) at most 0.163 for S/m=20, 0.010 for 100, 0.003 for 1000.
- 06:15 PT, own tests (main_ineq.py): Theorem 1.4 (LP, n=2..5, 60 sets and lists each, |E|=0.75, 0.9): log(ratio)/(n-1) <= 0.905 and 0.434, bounds 2.387 and 2.205; Theorem 1.3 in the geometric form (S/m=300, n=2..5): D/m <= beta(delta)+0.005; Theorem 1.5: 3435 random cases, quotient <= 1/sqrt 2. ISSUE 1 (minor): Remark 5.1 says "we do not know whether these costs can occur in all steps at the same time". They can: p=(1-e^{i omega t})^m, E a sublevel set of |1-e^{i omega t}|, x_0 a maximum: q_i = const (1-e^{i omega t})^{m-i}, every step costs exactly the mean of log(2/|1-e^{i omega t}|) = beta(delta)+o(1), and D_mu(p) = m beta(delta)+o(1). So e^{beta(delta)} is the exact base for the geometric mean; open is only the form with sup_E. COSMETIC: abstract (1): for "every constant larger than 2/theta" the number r depends also on this constant.
- 06:16 PT, [Ko] opened (Theorem 2: base C/gamma with an unspecified C): described correctly.
- 06:16 PT, build: 11 pages, no warnings, same text as the PDF in the branch; metadata, acknowledgments, names, no e-mail addresses: in order. Web search: no published improvement of Nazarov's 316 for general measurable sets found; so "best known constant 21 [L3]" stands.
- 06:17 PT, decimal constants recomputed: all right (n=102: +0.0017, n=103: -0.0704; 3.6408 < 3.65; the exact maximum in Theorem 1.4 is 3.4820, so 3.49 and n >= 62 would be possible). code/constants.py has lines that do not belong to this text (4 sqrt2 <= 6, (3/2)^2 <= 3.65, f(1/4)=0).
- 06:21 PT, own test of Theorem 1.1 (dense_sets.py; density 0.3, 0.5, 0.8 in each of 10 cells, n=2..5, 40 sets and lists each, LP): largest log(ratio)/(n-1) is between 0.07 and 0.75 of beta(delta); the largest values come from the progression 2 pi M {0,..,n-1} (one exception within the grid error). No violation. Now: exact texts of the corrections, patched build.
- 06:23 PT, patched paper (11 pages) and patched sheet (14 pages, with the Cyrillic fonts) build without warnings. Next: final form of the report.
- 06:23 PT: final form of the report.

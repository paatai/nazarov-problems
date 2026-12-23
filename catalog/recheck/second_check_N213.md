Curated by Paata Ivanisvili

# Second independent check: N213, heat smoothing conjecture (Mendel–Naor), real-valued case

Date: Monday, December 21, 2026 (Pacific time). Written before the first check (`sweep2_G.md`) was opened; the comparison is in Section 8.

**Conflict of interest.** The note checked here is curated (signed) by S. Heilman and P. Ivanisvili; the second is the curator of this project. I looked for reasons to reject it and re-derived every step.

## 1. Verdict

**PARTIALLY SOLVED.** The conjecture on the sheet is stated for each p ∈ (1,∞).

| Range of p | Status | Source |
|---|---|---|
| 1 < p < 2 | **false**, in all three forms of the sheet: (C2) = the conjecture, (C1) = constant one, (W) = ‖Δf‖_p ≥ c′d‖f‖_p | Heilman–Ivanisvili, Theorems 1 and 2; complete human-readable proof, checked here line by line, no gap |
| p = 2 | true, trivial | orthogonality |
| p > 2 | **open.** Best: ‖e^{−tΔ}f‖_p ≤ exp(−λt)‖f‖_p, λ = ((p−1)/(256p²))·d/L(d)², L(d) = 1 + ⌊log₂ d⌋ | Cortooms, Theorem 1; proof also checked here line by line, no gap |

As literally written ("for each p ∈ (1,∞) there are c, C …") the conjecture is false. What is left of it is the range p > 2, up to a factor (log d)².

For 1 < p < 2 even more is true: the exponent of d is smaller than one. For every p there is ε_p > 0 such that for all large d some tail function of level d has ‖Δf‖_p ≤ C_p d^{1−2ε_p}‖f‖_p (appendix of the note, also checked). Lower bound known: d^{2−α_p} (Ivanisvili–Nazarov).

## 2. Sources

- S. Heilman, P. Ivanisvili (curators), *Markov–Bernstein inequalities and heat smoothing below L²*, 4 pages, posted 18 November 2026 on the web page of the second author (list of notes, no. 28). No arXiv version, no DOI. File read: SHA-256 `e1ecae5f3965e451746a3f9755da773c853f49467cea90a6697d95c47ad86efb`. Not refereed by a journal; the word "refereed" on that web page means an automated report. Automated assistance disclosed by the authors ("The proofs in this paper were produced by AI").
- B. Cortooms, *Almost linear heat smoothing on the Hamming cube for exponents at least two*, Hexagon preprint 2612.03357, version 2, 17 December 2026, 11 pages, with a formalization in a public code repository. Unrefereed; automated assistance disclosed by the author; the record says that no human has checked it.

## 3. Match with the question

**The note, Theorem 2, verbatim:** "Fix 1 < p < 2. For every u > 0, sup_{n,d≥1, Q∈P_{≥d}(R^n), ‖Q‖_p=1} ‖T_{u/d}Q‖_p = 1, inf_{n,d≥1, P∈P_{≤d}(R^n), ‖P‖_p=1} ‖T_{u/d}P‖_p = 0. In particular, no constants c, C > 0 depending only on p can give ‖T_tQ‖_p ≤ Ce^{−ctd}‖Q‖_p on P_{≥d} … for all integers n, d ≥ 1 and t > 0." Theorem 1 (second part): "For every M > 1 there also exist integers n, d ≥ 1 and Q ∈ P_{≥d}(R^n) with ‖Q‖_p = 1 such that ‖∇Q‖_p < √d/M, ‖NQ‖_p < d/M." And: "Both theorems hold on {−1,1}^n with uniform measure, Hermite levels replaced by Walsh levels, N = Σ_i D_i …, D_if(x) = (f(x) − f(x^{(i)}))/2."

| Sheet | Note | Match |
|---|---|---|
| f: {−1,1}^n → R, a_S = 0 for \|S\| < d | Walsh tail, real | same |
| Δ = ΣD_j, D_jf = (f(x) − f(…,−x_j,…))/2 | same operator N | same |
| constants depend on p only, all n ≥ d ≥ 1, all t ≥ 0 | sup over n, d at the time t = u/d | the negation is what is proved: given c, C take u with Ce^{−cu} < 1/2 and f with ‖e^{−(u/d)Δ}f‖_p > ½‖f‖_p |
| (W) ‖Δf‖_p ≥ c′d‖f‖_p | ‖NQ‖_p < d/M | refuted |
| (C1), constant one | stronger than (C2) | refuted |

*Not covered:* p ≥ 2; and for 1 < p < 2 the proportional levels d ≥ θn, because in the examples d/n → 0 (the block lift needs large blocks). So the equivalences of the sheet for d ≥ θn and the dimension-dependent Bernstein inequality ‖Δg‖_p ≤ (1−c)n‖g‖_p are not affected, for any p.

**What Mendel and Naor asked.** Their Remark 5.5 (2), (3) asks whether Lemma 5.4 (Meyer), which is stated for p ∈ [2,∞), can be improved to the rate k; question (1) there asks for p ∈ (1,2) only for the weaker rate k·min{t,t²}. So for scalar functions and p ≥ 2, their own range, the question is still open. The conjecture for all 1 < p < ∞ is in Heilman–Mossel–Oleszkiewicz (Conjecture 1.1, constant one), Eskenazis–Ivanisvili, Ivanisvili–Nazarov and on our sheet.

**Vector-valued version (remark of this check, elementary).** Mendel and Naor also ask (Remark 5.12, inequality (152); again Remark 7.5) whether ‖Δf‖_{L_p(X)} ≥ c k‖f‖_{L_p(X)} on tails for every K-convex X, with c depending on p and K(X). **For every p ∈ (1,∞), also p = 2 and p > 2, the answer is no.** Take X = L_q({−1,1}^n) with 1 < q < 2 (uniformly K-convex; all these spaces embed isometrically into ℓ_q) and F(x) = f(x·) for a scalar f. Then ‖F(x)‖_X = ‖f‖_q for every x, F is a tail function if f is, and Δ, e^{−tΔ} commute with f ↦ F. So ‖ΔF‖_{L_p(X)}/‖F‖_{L_p(X)} = ‖Δf‖_q/‖f‖_q, and the scalar examples for q refute the bound for p. The regime k ≍ n, which Remark 7.5 needs, is not covered.

## 4. The argument in short (tails, 1 < p < 2)

Let p′ = p/(p−1) > 2 and 1 < b < s < min(2, p′/2). Let F be a real trigonometric polynomial on the torus T^m with frequencies |k|² ≥ d. Put H(x) = F(rx) on R^m, r large. Under the Gaussian measure γ_s of variance s the wave e^{irk·x} sits at Hermite levels near s r²|k|² ≥ s r²d (Poisson law). So the part L of H below the level D = ⌊br²d⌋ is exponentially small in L²(γ_s). With the density w = dγ_s/dγ the function Q = w(H − L) is orthogonal in L²(γ) to all polynomials of degree < D. For p < 2 the weight w is harmless in L^p(γ) as long as s < p′/2. To leading order NQ = −r²w(ΔF)(r·), and

  ‖NQ‖_p/(D‖Q‖_p) → b^{−1}·‖ΔF‖_p/(d‖F‖_p).

So the level is counted with b r² although the number operator only costs r²: a gain of b^{−1} < 1. Replacing each Gaussian variable by a normalized sum of many independent √2cos θ_i brings Q back to a torus of higher dimension with the same levels and almost the same norms. Iteration makes the ratio as small as one likes; a last replacement by sums of signs gives functions on the cube.

## 5. Table of the proof (the note)

| Item | Verdict | What was checked |
|---|---|---|
| Theorem 2 from Theorem 1, tails | VALID | ‖T_{u/d}Q − Q‖_p ≤ ∫₀^{u/d}‖T_σNQ‖_p dσ ≤ (u/d)‖NQ‖_p < u/M. |
| Estimate (1) and low degrees in Theorem 2 | VALID | Mehler, integration by parts: (e^{2t}−1)^{1/2}∂_vT_tf = ∫(v·y)f(…)dγ; Hölder, then sup over v; R = e^{(u/d)N}P has the same degree. |
| Block lift, laws and norms | VALID | U_{r,m} = r! m^{−r/2}e_r(Y); levels preserved exactly (\|k\|² = r for products of r different cosines, \|S\| = r on the cube), so it commutes with N and T_t; logarithm of the product: coefficients S_m, −(1/2m)ΣY_i² → −1/2, higher ones → 0; bounded moments give convergence of all norms. |
| Block lift, gradients | VALID | derivative r Y_i′U^{(i)}_{r−1,m}/√m; U_{r−1} − U^{(i)}_{r−1} = (r−1)Y_iU^{(i)}_{r−2}/√m; error O(m^{−1/2}) in L²(ℓ²); (1/m)ΣY_i′² → 1 in both cases. |
| Poisson law of a wave | VALID | e^{iξ·x} under γ_s: level j has squared norm e^{−λ}λ^j/j!, λ = s\|ξ\|². |
| Low degrees, limit (2) | VALID | ‖h‖_{L^p(γ)} ≤ C‖h‖_{L²(γ_s)} iff 2(1−s) < 2−p, i.e. s > p/2; ∇Π_{≤D} = Π_{≤D−1}∇; rx mod 2π → Haar. Gain b^{−1/2} > 1. |
| Tails: weight and Hölder | VALID | ∫w^p\|Z\|^pdγ = ∫w^{p−1}\|Z\|^pdγ_s; ∫w^{2(p−1)/(2−p)}dγ_s < ∞ iff s < p′/2; the interval (1, min(2, p′/2)) is not empty exactly because p < 2. |
| Tails: orthogonality, formula for N(wL) | VALID | ∫QA dγ = ∫(H−L)A dγ_s = 0 for deg A < D; w^{−1}N(wL) = −ΔL + (1−2a)x·∇L + [a(1−a)\|x\|² − am]L with a = 1 − 1/s; recurrences lose only a factor D+1 against e^{−cr²}. |
| Limit (3) | VALID | N(wH) = −r²w(ΔF)(r·) + O(r+1) in L^p(γ) (needs pa < 1, true since s < p′); w^pdγ is, normalized, a Gaussian measure with variance 1/(1−pa), so norms converge to torus norms times ‖w‖_p, which cancels. |
| Passage to polynomials | VALID | s < 2 gives Q, NQ ∈ L²(γ); Hermite partial sums commute with N and stay in the D-tail. |
| Iteration | VALID | start x₁, d = 1, ratio 1; each step multiplies the ratio by at most η, b^{−1} < η < 1; F, m, d are fixed when r → ∞, and the block size is chosen before r. |
| Companion bounds | VALID | P − T_tP = ∫₀^tT_σNP dσ; ‖∇P‖_p² ≤ C‖P‖_p‖NP‖_p. |
| Transfer to the cube | VALID | strict inequalities survive for large blocks with the same d; for sup = 1 use contractivity. |
| Homogeneous examples | VALID | not needed here (deg P is even). |
| Appendix, reduction of dimension | VALID | H(x) = F(φ + tV^Tx): φ + tV^Tx is Haar and independent of V; \|Vu\| = \|u\|χ_m/√m; Chernoff: P(χ²_m ≤ (1−η)m) ≤ e^{−2Im}, I = (−η − log(1−η))/4. The deletion is symmetric under k → −k, so H₀ is real. |
| Appendix, removing low degrees | VALID | Mehler with G = e^{iξ·x}/w: product of the two Gaussian integrals gives [1 − ((s−1)z/s)²]^{−m/2}exp(−s(1−z)\|ξ\|²/(1+(s−1)(1−z))); z^{−D} for j < D; τ > 0 for z near 1 iff η < 1 − b/s; M, C, β recomputed (hypercontractivity from 2 to 2v′). |
| Appendix, choice of parameters, one good sample | VALID | exponents: (κ − IB)d, (A + log M)B + κ − τK/b, and (A+C)B + κ + βK − τK/b < κK; reweighting by q_ω^p; r_{j+1} ≤ q r_j + O(e^{−cd_j}); ε_p < log b/(2 log K). |
| Appendix, p = 3/2 | VALID | recomputed: IB = 0.6576, τK/b = 1190.97, (A+log M)B+κ = 918.86, (A+C)B+κ = 1334.1, (κ−β)K = 2.5·10⁵, β = 0.5493, −log‖g‖_{3/2} = 0.1005, log b/(2 log K) = 0.010205. |
| Appendix, generator | VALID | ⟨NT_uP, h⟩ = ⟨∇P, ∇T_uh⟩ and (1) for p′; √u = 1/(4C_p‖∇P‖_p) gives ‖T_uP‖_p ≥ 1/2. |

*Steps left to the reader (none is a gap):* Q ≠ 0 because ‖Q‖_p → ‖w‖_p‖F‖_p > 0; L and Q are real because F is; m = ⌈Bd⌉ instead of Bd changes constants only.

**Numerical tests** (own code). (a) Limit (3) for F = √2cos θ in one variable: p = 1.2, s = 1.9, b = 1.3: 0.7702 for r = 24, limit 0.7692; p = 1.5, s = 1.45, b = 1.15: 0.8704, limit 0.8696; p = 1.1, s = 1.95, b = 1.5: 0.6667, limit 0.6667. (b) For F = cos 2θ − 0.7cos 3θ, p = 1.5: 1.2746, predicted 1.2740. (c) One step on actual cubes, exact tail functions of level D = 20, p = 1.2: ‖Δf‖_p/(D‖f‖_p) = 0.8238 for n = 500 and 0.8247 for n = 128 000; the Gaussian value is 0.8247.

**Attempts to refute.**
- *One Gaussian variable.* Eskenazis–Ivanisvili (arXiv:2011.01359, Corollary 2) prove ‖Lf‖_p ≥ c_pd‖f‖_p for d-tails on R for all 1 < p < ∞. No contradiction: one step from dimension one gives only the factor 1/b, and the iteration raises the dimension.
- *Duality in the same paper.* Their Theorem 1 compares the tail constant at p′ with the constant of *Jackson's* inequality at p, not with a Bernstein constant. So the positive low-degree results for p ≥ 2 (Kosov, arXiv:2606.13575; Chen–Chewi–Lu–Zhang, arXiv:2609.32851; a note of P. Ivanisvili of 18 Sept 2026) do not contradict the failure on tails for p < 2. What follows from the note is that the dimension-free Jackson inequality fails in Gauss space for exponents greater than 2.
- *Known lower bounds* d^{2−α_p}: at p = 3/2 this is d^{0.784}, below the new upper exponent 1 − 2·0.0102 = 0.980.
- *Functions with values in {−1,0,1}* (Heilman–Mossel–Oleszkiewicz, Theorem 1.3) and *Domelevo et al., Proposition 1.8* (with ‖f‖₂ on the right side): the examples have exponentially large ‖Q‖₂/‖Q‖_p, so there is no conflict.
- *Results of this project on the sheet* ((i)–(vi)): consistent; (vi) concerns p = 6, 10, … and d ≥ θn.
- *p → 2:* the interval for b shrinks to a point. *p > 2:* p′/2 < 1, so a gain b > 1 is impossible; the same count suggests that the conjecture is right for p > 2.

## 6. Later developments for p > 2

**Cortooms, Theorem 1:** for 2 ≤ p < ∞, 1 ≤ d ≤ n and every d-tail f with values in a Hilbert space, Re E⟨‖f‖^{p−2}f, Df⟩ ≥ λ‖f‖_p^p with λ = ((p−1)/(256p²))·d/L(d)²; hence ‖e^{−tD}f‖_p ≤ e^{−λt}‖f‖_p for t ≥ 0 and ‖Df‖_p ≥ λ‖f‖_p. I read the complete proof (Sections 2–5) and re-derived it.

| Step | Verdict | What was checked |
|---|---|---|
| Lemma (random erasure): Σ_l\|ν_δ(l)\| ≤ (1+2δ)^{k/q} for μ(S) = f̂(S)·ĥ(S), h = \|g\|^b sgn g, b = 2/q, deg g ≤ k, ‖g‖₂ ≤ 1 | VALID | Parseval on random subcubes; ‖h_x‖₂^q = ‖g_x‖²_{2b}; Hölder with p, q (uses p ≥ 2); 2b ≤ 4 and the inequality of Bonami; E_T3^{\|S∩T\|} = (1+2δ)^{\|S\|}. |
| Lemma (thinning of signed measures) | VALID | A_{j+1}(w)² ≤ A_j(1)A_j(((1+w)/2)²); 1/a_j = 1/a_{j+1} + 1/(4−a_{j+1}), so a₀ ≥ 1/(J+1). |
| Two-point inequality and near-invariance 1 − E Φ(f)T_{1−u}f ≤ 2uE | VALID | both bounds in (two-point); T_{1−u} is Markov. |
| Energy bound E > d/(1024 L(d)²) for H = \|f\|^{p/2}sgn f, ‖f‖_p = 1 | VALID | J maximal with 2^J(J+1) ≤ d, k = ⌊d/(4(J+1)²)⌋; e^{−1/2} + 1/128 + 1/4 = 0.864 < 1. |
| Theorem 1 | VALID | 4(p−1)/p² · 1/1024; Gaussian averaging for Hilbert values; differentiation of ‖f_t‖_p^p. |
| Upper bound: no rate better than (2/p + o(1))d with constant one | VALID | exponentials e^{τx} on the Gaussian line, corrected by the first d Hermite functions of variance p/(2(p−1)); generating function with nonnegative coefficients; transfer by S_n = n^{−1/2}Σx_i. |

So for p > 2 the best rate r with ‖e^{−tΔ}f‖_p ≤ e^{−rt}‖f‖_p on tails of level d satisfies ((p−1)/(256p²))·d/L(d)² ≤ r ≤ (2/p + o(1))d. Before, the best exponents of d were max{2−α_p, 1/2} < 1. The second proof in the preprint (maximum principle) was read but not checked in detail. In addition I rebuilt the author's formal proof from source (Lean 4.37.0, pinned Mathlib): the heat bound, the generator bound and the pairing bound compile and depend only on `propext`, `Classical.choice`, `Quot.sound`; the formal heat bound is the statement above. My verdict rests on the written proof.

I found no other work on tails with p > 2 (web, arXiv, Hexagon; 21 Dec 2026), no proof of the full rate and no counterexample.

## 7. Fixes and reception

**Fixes.** None. No objection, withdrawal or erratum found. The note is quoted by Cortooms for the case p < 2 ("where the statement is false"). It answers negatively, for 1 < p < 2, Questions 3 and 7 and the question in (13) of Eskenazis–Ivanisvili, *Dimension independent Bernstein–Markov inequalities in Gauss space* (I compared the statements).

**Policy.** The note has a complete human-readable proof and discloses automated assistance. By the clarification of 2026-12-21 in `catalog/INSTRUCTIONS_openness.md` it counts if two checkers have read the whole proof; the sheet must name the conflict of interest. The same holds for Cortooms' theorem, which does not rest on its formalization: the written proof is complete.

## 8. Comparison with the first check

Read after Sections 1–7 were written: `sweep2_G.md`, block N213.

- *Verdict on the mathematics:* identical: the conjecture is false for every 1 < p < 2 (checked there by two readers), open for p > 2. The first check still says CLAIMED, because it was written under the older policy; with the clarification of 2026-12-21 the status is PARTIALLY SOLVED.
- *Cortooms' theorem:* one reader of the first check read Sections 2–5 and found them correct. With Section 6 above this makes two complete readings.
- *Taken over from the first check, verified here:*
  1. **For each fixed p the three forms (W), (C1), (C2) are equivalent**, so the sheet is wrong when it calls (C1) "a priori stronger". If f is a tail function of level d on {−1,1}^n, then f(x¹)⋯f(x^m) is one of level md on {−1,1}^{nm}, and e^{−tΔ} acts as a product. (C2) gives ‖e^{−tΔ}f‖_p^m ≤ C e^{−cmdt}‖f‖_p^m; take m-th roots and let m → ∞. So (C2) implies (C1) with the same c.
  2. *p = 1:* Ivanisvili–Vershynin–Xie, arXiv:2410.19949, Corollary 3: for every c₁ < 1/2 there are tail functions of level c₁n with ‖Δf‖₁ ≤ C(c₁)‖f‖₁. Opened, the statement is as quoted.
  3. The one-dimensional positive result is published: Eskenazis–Ivanisvili, Israel J. Math. 253 (2022) 469–485, Corollary 2.
- *Found in both checks independently:* the vector-valued consequence for X = ℓ_q, 1 < q < 2, and every p.
- *Only here:* the appendix of the note (power saving, one reading), the upper bound 2/p in Cortooms' preprint (one reading), the remark that Mendel and Naor state their scalar question for p ≥ 2, the numerical tests.
- *Only there, not rechecked:* the warning that Theorem 1.1 of D. Li, arXiv:1212.0183, should not be cited for this question.

## 9. Text for the sheet

Entered in `problems/N213-*/problem.tex` on 2026-12-21, 22:17 PT, in a longer form (outline of both arguments, equivalence of the three forms, vector-valued consequence). The short version proposed first:

Literature status: **PARTIALLY SOLVED**: false for 1 < p < 2, open for p > 2.

> \item \emph{Negative answer for $1<p<2$.} Heilman and Ivanisvili \cite[Theorems~1 and~2]{HI26}: for $1<p<2$ and every $u>0$ the supremum of $\|e^{-(u/d)\Delta}f\|_p/\|f\|_p$ over all $n\ge d\ge1$ and real tail functions $f$ of level $d$ is $1$, and $\inf\|\Delta f\|_p/(d\|f\|_p)=0$. So the conjecture, its form with $C=1$ and the weak form fail for these $p$. For every such $p$ there is $\varepsilon_p>0$ with $\|\Delta f\|_p\le C_pd^{1-2\varepsilon_p}\|f\|_p$ for some tail function of each large level $d$. In the examples $d/n\to0$.
> \item \emph{Almost linear rate for $p\ge2$.} Cortooms \cite[Theorem~1]{Cort26}: $\|e^{-t\Delta}f\|_p\le e^{-\lambda t}\|f\|_p$ with $\lambda=\frac{p-1}{256p^2}\,d/(1+\lfloor\log_2d\rfloor)^2$.
> \item \emph{What remains open.} The conjecture for $p>2$ (the factor $(\log d)^2$), and for $1<p<2$ the best power of $d$.

## 10. Open doubts

None about the theorem for 1 < p < 2 and none about the almost linear bound for p ≥ 2. The note exists only on a web page, so its text can change; the checksum above fixes the version that was read.

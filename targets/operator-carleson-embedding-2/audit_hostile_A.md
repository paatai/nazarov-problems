Curated by Paata Ivanisvili

# Hostile audit A: `operator-carleson-embedding-2` (N010)

File audited: `constructor_A.md`, md5 049c143bf4ea36f4ee51d04d2bb9bbe5. Tuesday 22 December 2026, Pacific time. Started 05:38 PT; first complete version 06:11 PT; final version 06:16 PT (same verdicts). One complete reading with all estimates derived again, and a second reading of the critical steps listed at the end of Section 4. No `blind_*` file has been opened. The earlier recorded target on N010 is `targets/operator-carleson-curvature` (there is no folder `operator-carleson-embedding`).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (inner columns times kernels suffice) | **VALID** (elementary) |
| Theorem 2 (i), (ii); sharpness of the double exponent; Corollary 2B | **VALID** |
| Corollary 2A | **VALID WITH FIX W1** (which hypothesis the families (b), (c) satisfy; the conclusion is right) |
| Theorem 3 (symmetric conditions) | **VALID** (W4: one clarification) |
| Theorem 4 (i), (ii) | **VALID**; W2: the sharpness of log d in (i) is an immediate consequence of what was known |
| Theorem 5 (i), (ii), Corollary 5A | **VALID**; W2: (ii) is an immediate consequence of (i) |
| Section 3.9 (explicit example) | **VALID**, but superfluous by W2 |
| Lemma 0 | **VALID** (known theorem, proof included) |
| Remark on reflections in the bidisc | correct, conditional on arXiv:2612.24626 as stated |
| Status "partial" for N010 | right |
| Novelty | Theorem 2, the upper bound in Theorem 4(i), Theorem 4(ii) for general small families, Lemma 10 with Theorem 5(i), and the quantitative form of Theorem 3: new as far as I can tell. Not new or immediate: see W2, W3 and Section 5 |

## 2. Required fixes

**W1 (Corollary 2A and the sheet text, item (T2)).** "The following families satisfy the hypotheses" is not correct for (b) and (c). They contain a factor h that runs over the whole unit ball of the scalar H², and already this ball cannot be covered by exp(exp(d^{1−ε})) balls of radius 1/d in the metric of (i) (on polynomials of degree < e^d the metric is at least c times the norm, so at least (cd)^{2e^d} balls are needed). What satisfies a hypothesis is the family {Θx}, respectively {z^{N_1}⋯z^{N_k}x}, and the hypothesis is that of (ii) with N = 1; this is also what the proof uses. *Fix in the file:* "(a), (d) satisfy the hypothesis of (i); for (b), (c) the families {Θx}, {z^{N_1}⋯z^{N_k}x} satisfy that of (ii) with N = 1." *Fix on the sheet:* replace the sentence "Examples: all functions hΘx …" by "The same loss occurs for the set of all functions hΘx, h in the unit ball of the scalar H², x a unit vector, Θ a rational inner function of McMillan degree at most exp(d^{1−ε}): a scalar factor costs nothing, by Carleson's theorem." (for d ≥ d_0(ε)).

**W2 (Theorem 4(i), Section 3.9, Theorem 5(ii): credit and novelty).** The following remark is mine.
> *Let μ be a finite M_d-valued measure on {|z| ≤ 1−h}, K = C(μ), ι = Int(μ) > 0, t = (Kι)^{1/2}, λ = 1·dm on the circle |z| = 1−h, μ^♯ = μ+tλ. Then C(μ^♯) ≥ K and A(μ^♯) ≤ 4(Kι)^{1/2}.*

*Proof.* If |I| < h, then μ^♯(Q_I) = 0. If |I| ≥ h, then (μ^♯(Q_I)x,x) ≥ t|I||x|². As A(·) ≤ C(·) and C(λ) ≤ 1, ‖J_{μ^♯}^*(1_{Q_I}x)‖² ≤ 2K(μ(Q_I)x,x)+2t²(λ(Q_I)x,x) ≤ 2(Kι+t²)|I||x|² ≤ 4t(μ^♯(Q_I)x,x). ∎

So the adjoint test on boxes always loses at least a constant times the square root of the loss of the box test. Consequences: (a) the sharpness of the factor log(d+1) in Theorem 4(i) follows in three lines from the *known* sharpness of log² d in (★); with the measure of Theorem 3 it is explicit. Section 3.9 is not needed. (b) In the bidisc the same proof (rectangles instead of boxes) derives Theorem 5(ii) from Theorem 5(i) applied to a family T that contains the normalized kernels; the second moment estimate and the bounded difference inequality are not needed. The qualitative statement, that the adjoint test on rectangles is not sufficient, follows from the known failure of the rectangle condition for H²(𝔻²) (Carleson 1974 with the reflection argument of Chalmoukis and Dayan 2025). *Fix:* add this remark; in Section 5 replace "The sharpness of log d … (ii): NEW" by "the sharpness of log d for the test on boxes is an immediate consequence of the known sharpness of log² d; new is the statement for all small families"; and say the same for Theorem 5(ii). The remark does not cover Theorem 4(ii): for a general function g on Z the extra measure on the outer circle does not help. There Proposition 9 is needed.

**W3 (literature).** The sentence "We found no statement on the size of a test family for this or a similar embedding" is too strong. Y. Ma, *Vector-Carleson, Calderón, and Poisson-atomic criteria for generalized Hilbert operators on H^p, p > 2*, arXiv:2609.01116 (1 September 2026, unrefereed), Theorems 1.2 and 6.4, shows for another embedding (H^t → ℓ^t(H²)) that outer functions built from finitely many Poisson kernels suffice as test functions, and that no fixed number of kernels does. It does not treat operator measures, and nothing there overlaps with Theorem 2; it should be cited as a related result. *Theorem 1* is the analogue for H² of the "L^∞ testing conditions" for positive dyadic operators with values in Banach lattices (J. Scurry; T. S. Hänninen, Israel J. Math. 219 (2017), 71–114, arXiv:1404.6933, Theorem 1.3): there one tests with 1_Q f for all functions f bounded by 1 instead of constants. This should be said in Section 5; Theorem 1 itself is elementary, as the text says.

**W4 (Theorem 3, "Which conditions are meant").** "A quantity that depends only on the family of scalar measures {(μ(·)e,e)}" must mean: on this family as a *set* of measures, without the labels e. A condition that couples the label e with the complex structure of H, for example a test on functions h(z)e(z), is not symmetric. One sentence is enough.

**W5 (sheet text).** (T4), last sentence: "up to constants" → "up to constants that may depend on ε". (T3): the word "conditions" should be explained by the property S(μ̄) = S(μ) or S(μ^∨) = S(μ), as in the theorem.

## 3. The points of attack

1. *Counting in Theorem 2.* The functions F ∈ 𝓕 are fixed before the vectors are drawn. For one F and one special arc I the bad event has probability ≤ exp(−dL²/(1+log n)²); there are ≤ exp(L²) functions and ≤ 3L^{2n} arcs, and d/(1+log n)² ≥ 2+2n log L. The factor L² in the exponent comes from |I| ≥ 1/N_{k+1} and |M| ≤ 1/N_{k+2} for the arcs of the "future" levels: L² independent vectors per arc. This is why a *double* exponential is reached. The step that carries the proof is Step c: the contribution of the past levels is bounded for *every* function with |F| ≤ 1, by the single matrix G in (8) and Hilbert's inequality; I checked that G does not depend on l and that (7) is used only for the chain above I. The "small errors" are handled by (iii), ∫(dμG,G) ≤ 8n sup|G|², with n ≤ d^{ε/6} and errors 2/d. Correct.
   *Consistency test (mine).* For families of at most exp(d^{1−ε}) functions a much simpler argument gives the same loss. Let m = ⌊d^{ε/2}⌋, let μ₀ be an M_m-valued measure with finitely many atoms, Int(μ₀) ≤ 1 and C(μ₀) ≥ c log² m, and put it into a random m-dimensional subspace with projection P. By concentration |Pf(z)|² ≤ m^{−1}|f(z)|² for all test functions at all atoms, except with probability exp(−cd/m) for each pair; and the trace of μ₀ has intensity ≤ m, so ∫(dμf,f) ≤ C‖f‖². So Theorem 2 is confirmed in a weaker range, and its real content is the *double* exponential.
2. *The source of the example.* The measures are of the known type (lacunary frequencies and Hilbert's matrix), with the basis vectors e_j replaced by independent random vectors attached to the arcs of generation j. The credit in Section 5 (Davidson–Paulsen 1997, Nazarov–Pisier–Treil–Volberg 2002) is there. I could not see the full text of the latter; its result is quoted as in Rydhe, arXiv:1608.06728, Proposition 1.2.
3. *Constants depending on ε.* c_ε ≈ c(ε/7)², d_0(ε) finite, and small d are covered by μ = e_1e_1*δ_0. Correct.
4. *Theorem 4(i).* The identity (12), the projection argument h+Πu_1, Lemma 7 (Schur's test with p = (1−|w|²)^{−1/2}), the far part (distance ≥ 3|I|) and the use of Lemma 0 for κ = (∂M)*(∂M)dv: correct. This upper bound is the substantial part of (i).
5. *Theorem 4(ii).* In Proposition 9 the principal arcs depend on g only, and "future" means level ≥ k(K)+2, so the trace of Γ_K gains L^{−4}. The past part α is estimated only through Σ|α|² ≤ 2Σ|γ|²+2N and the support condition (14); the inequality 1+(l−k)+|j−k| ≤ 5·2^p and the summation B ≤ D+B/2 are right. Correct.
6. *Bidisc.* Lemma 10: the claim |(ψ_α,ψ_β)| ≤ 2q^{−1/4} holds in all cases; the case v < v' ≤ u(α) uses that S_α avoids the child cell. EY* ≤ 3 from X² ≤ X+2^{4n+3}q^{−1/8}. The martingale step uses coefficients ≤ δ. *Rectangles against open sets:* Corollary 5A concerns families of at most exp(exp(D^{1−ε})) open sets. It does not contradict Chang's theorem: all open sets at the resolution e^{−D} are exp(exp(CD)) many. The set S(U) is the one of Chang's theorem.
7. *Conditional remark.* Theorem 1.1 of arXiv:2612.24626 says what is quoted (a measure that is Carleson for H²(𝔻²) and a function u ∈ h² with ∫|u|²dν = ∞); the deduction is right. The status of that text is described correctly (unrefereed; automated assistance disclosed by its authors). Its Theorem 1.2 would also give a quantitative form: for the measures built there from trees of depth n, reflection-invariant conditions lose at least cn. (I did not determine how n depends on the resolution D.)
8. *Rydhe 2017.* Corollary 1.11 is quoted correctly: for dim H = ∞ the analytic embedding does not imply the antianalytic one. It is qualitative; its source (Davidson–Paulsen, Bennett's criterion) gives no rate. So the order log² d in Theorem 3 is an addition, but a short one: the measure is of the classical type, and the new point is the bound C(μ̄) ≤ 11 by blocks.

## 4. Line-by-line check (what was derived again)

(T1)–(T7); Lemma 0 (the formula for ∂∂̄(f*X^{−1}f), the harmonic measure (4/π)arctan√δ); Theorem 1; Theorem 3 (rows l ≤ k: Frobenius norm 0.030 ≤ 0.04; (π+0.04)² = 10.12 < 11); Proposition 6: P(Ω₀) ≥ 0.9, (ii) with all errors ≤ 0.44 (the text allows 1), Steps a–f; the parameters in Section 3.5; Corollaries 2A, 2B; Lemma 7, (9)–(12), parts (α), (β); Lemma 8; Proposition 9, Steps 1–5; the scaling argument at the end of 3.7; (17), Lemmas 10 and 11, the symmetrization, 48 and (n+4)/(48·256); Corollary 5A; the fixed vertices, E Z'² = 1+(n−m)/2 and the bounded differences in (ii); Section 3.9 with the dual large sieve inequality. No error was found.

*Second reading:* Proposition 6, Steps c, e, f (one matrix G for all levels; the Lipschitz constant (1+log n)²/(2dN_{k+2}); the order of the choices: functions first, vectors afterwards); Proposition 9, Steps 3 and 4 (the principal arcs and the matrices Γ_K depend on g only; h^I is constant on the smaller principal arcs); Lemma 10, all cases of the claim, also with the roles of α and β exchanged; the scaling at the end of Section 3.7.

## 5. Numerics (own code, `code_audit_A/`; evidence only)

- `theorem3_blocks.py` (exact block matrices of Theorem 3): C(μ) = 1.87, 3.54, 6.14, 9.67, 14.1, 19.6 for d = 4, 8, …, 128, that is C(μ)/log² d = 0.98, 0.82, 0.80, 0.81, 0.82, 0.83; C(μ̄) = 1.50, 2.06, 2.62, 3.17, 3.68, 4.17 (below 11, still increasing slowly).
- `adjoint_trick.py` (the remark in W2 for the measure of Theorem 3, with the Fourier transform on a grid): d = 3: A(μ^♯) = 2.65 ≤ 5.38; d = 4: 3.20 ≤ 6.84. The run for d = 5 was stopped by its time limit of 20 minutes.
- `adjoint_atoms.py` (Theorem 4(i) for measures with 510 atoms at dyadic points, d = 1, 2, 4, 8; random, tree-like and lacunary matrices; C(μ) and A(μ) computed as eigenvalues): Int/A ≤ 1.43, A/C ≤ 1.00, C/(A·log(d+1)) ≤ 1.61 in all 16 cases. At this small depth C and A are close to each other, so this tests the inequalities and not the growth.

## 6. Literature

Checked against the texts: Rydhe, arXiv:1604.05505 (Corollary 1.11, Section 5) and arXiv:1608.06728 (Propositions 1.1, 1.2); arXiv:2612.24626 (Theorems 1.1, 1.2; the tree with two depth-first orders is theirs, as credited); Chalmoukis–Dayan, arXiv:2412.09099 (reflection argument, failure of the one-box condition); Blasco–Pott, arXiv:0805.0158 (Theorems 2.4 and 3.6 are as quoted, and the dyadic analogue of the upper bound in Theorem 4(i) follows as the text says). Own search: two web searches; OpenAlex, the works that cite Nazarov–Treil–Volberg 1997 (45), Nazarov–Pisier–Treil–Volberg 2002 (64), Rydhe 2017 (5) and Rydhe 2018 (2), by title; six arXiv queries. Found: the items in W3, and T. A. Gillespie, S. Pott, S. Treil, A. Volberg, J. Operator Theory 52 (2004), 103–112 (logarithmic growth for Hankel operators with ‖B‖ and ‖B*‖ bounded in BMO_so; related to the theme of Theorem 3, no overlap).

## 7. Wording that I accept for the sheet

The text of Section 7 with W1 and W5, and with (T4) changed as follows: after "then C(μ) ≤ C log(d+1) A" add "The factor log(d+1) cannot be omitted; this follows from the known sharpness of log² d (add to an extremal measure μ the measure log d·dm on an outer circle)." In (T5) the last sentence may stay, with the addition "(this follows from the first part in the same way)". The paragraph "Consequence for the problem" is correct; I would add "with constants that do not depend on dim H". Status: **partial**; the question of the source (a condition on μ itself) stays open.

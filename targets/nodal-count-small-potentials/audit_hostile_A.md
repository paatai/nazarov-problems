Curated by Paata Ivanisvili

# Hostile audit A: nodal domains of eigenfunctions of −Δ+V on the round sphere (N092, reading (ii), small potentials)

Audited file: `constructor_A.md`, md5 ee921ffc85f9fb4c0fa217471ccc6c5e (as in `MAIN_READY.txt`). Work: Monday 21 December 2026, 21:46–22:58 PT. This is the completed version; the version delivered at 22:32 PT (md5 fc4e23b36c36bb722f30b177d257d1a9) had a placeholder for the table in Section 4. Other changes since then: the condition δ < a in Section 0 and in wording (B), one attribution in Section 1, the grid range in Section 4, the numbers in F3, the bullet at the end of Section 8. Verdicts and Section 6 are unchanged. Also read: `blind_statements_A.md` (statements only, named in my task), the N092 sheet, block N092 of `catalog/recheck/sweep2_C2.md`, `catalog/recheck/second_check_N092.md`. Not opened: `blind_reconstruction_*`, `code_blind_*`. My code: `code_audit_A/`, output in `code_audit_A/results.txt`.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 3.1, 4.1–4.4, Prop. 4.5 | VALID |
| Lemmas 5.2, 5.3, 6.1, Prop. 6.2, Cor. 6.3 | VALID |
| Lemmas 7.1–7.3, Theorem A | VALID |
| Lemmas 8.1–8.3 | VALID |
| **Theorem 1** | **VALID** |
| **Corollary 2** | **VALID** |
| Text around the theorems (novelty, match with the source, Remark 9.4, sheet text) | VALID WITH FIXES (Section 7, all fully specified) |
| Novelty | Theorem A, Theorem 1, Corollary 2: new as far as I can tell. The mechanism "two waves of different amplitude have no closed nodal line" is **not** new (Kurlberg–Wigman 2018): credit is required |
| Status of N092 that I accept | **PARTIAL**: reading (ii) for small smooth potentials has a negative answer; metrics are open |

I found no gap in the proofs. I tried to break every step; the list of attacks is in Section 3.

Two results of this audit that change the text:
1. *The reading.* The authors of the source repeated the question later, more precisely. In 2020 it reads "Do they (or at least some portion of them) behave similarly to random spherical harmonics?". Corollary 2 answers "do they" for potentials; it does **not** answer "some portion", because the proportion c in Theorem 1 is only positive (and tiny in the proof).
2. *A stronger theorem (mine, Section 6).* Theorem A applied to a better potential gives the proportion 1−δ instead of c: for every δ > 0 there is an open cone of small potentials for which at least (1−δ)(2n+1) eigenvalues of the n-th cluster have only eigenfunctions with at most δn² nodal domains. So, for δ < a, at most a δ-portion of the eigenfunctions can have the random-wave count. The proof is half a page and needs no parameter ε. It needs its own second check.

## 1. The question and the reading (attack 1)

**Verbatim source** (F. Nazarov, M. Sodin, ICM 2010, §6.5, checked in arXiv:1003.4237, p. 30): "Nothing is known about the number of connected components of the nodal set for 'randomly chosen' high-energy Laplace eigenfunction f_λ on an arbitrary compact surface M … It is tempting to expect that Theorem 5.7 models what is happening when M is the two-dimensional sphere S² endowed with a generic Riemannian metric g that is sufficiently close (with several derivatives) to the constant one. Instead of perturbing the 'round metric' on the sphere S², one can add a small potential V to the Laplacian on the sphere. The question remains just as hard."

- *Metric or potential?* First the metric, then the potential as an equivalent variant. The word "generic" is used for the metric only.
- *All or most eigenfunctions?* The source says "'randomly chosen' high-energy eigenfunction". It is an expectation, not a formal conjecture.
- *Individual eigenfunctions or random combinations?* The same author repeated the question three times, and these texts settle this point. They are not on the sheet and should be added:
  - M. Sodin, slides, Ascona, May 2010, p. 27: "one can add a small (random) potential to the spherical Laplacian. The question remains just as hard."
  - M. Sodin, *Lectures on random nodal portraits*, Proc. Sympos. Pure Math. 91 (2016), 395–422, §4.3: the same text, and then **Question 8**: for a generic metric g close to the round one, with N(f_λ) for "the Laplace eigenfunction f_λ", "Is it true that limsup N(f_λ) = +∞?", and "Instead of perturbing the 'round metric' on the sphere S², one can add a small potential V … The question remains just as hard."
  - M. Sodin (joint work with F. Nazarov), slides, Les Diablerets, February 2020: "A version of the Sir Michael Berry prediction: Consider high-energy Laplace eigenfunctions on the sphere endowed with a generic smooth Riemannian metric close to the constant one. QUESTION 4. Do they (or at least some portion of them) behave similarly to random spherical harmonics? Instead of perturbing the round metric on the sphere S², one can add a small random potential to the Laplacian on the round sphere. The question remains just as hard."

So individual eigenfunctions are meant. For a uniformly random index j ≤ J, "N(φ_j)/λ_j → a in probability" is the same as convergence along a subsequence of density one, so reading (ii) of the sheet is the faithful formalisation, more faithful than reading (i).

**Is Corollary 2 an answer?** Yes for the potential variant of reading (ii), and the answer is negative: the law fails for all V in a non-empty open cone, so it cannot hold for generic small V. It also fails with positive probability for a random V whose law has full support in C², and this probability does not depend on the size of V, because 𝒱 is a cone. The limits, which must be stated on the sheet:
- V is smooth and fixed while λ → ∞. Potentials that are rough, or whose law changes with n (oscillation on the scale of the wavelength), are not covered.
- "At least some portion of them" is not decided by Corollary 2 for the count N. (For the distribution in phase space it is decided, and known in substance: if the average of V over great circles is not constant, every semiclassical measure lives on a level set of the average, so no sequence of eigenfunctions is equidistributed. This follows from the averaging method of Weinstein and Guillemin; it is proved in Prop. 4.5(1) of the file. Macià–Rivière 2016 prove the invariance under the averaged flow, not this statement; Remark 9.2 of the file should say so.)
- Question 8 (limsup N = ∞) is not decided. The theorem is an upper bound.
- Metrics are not covered.

**Status I accept: PARTIAL.** Not "solved": the main version of the question (metrics) is open. Wording: Section 8.

## 2. The proof, step by step (attacks 2, 3, 4)

I recomputed every formula. Remarks only where something could go wrong.

**Black boxes.** I compared (T1)–(T5), (T7) with version 1.0 (19 August 2022) of the authors' file of Dyatlov–Zworski: Prop. E.16, E.17, E.22, (E.2.2)–(E.2.6), Def. E.28, Prop. E.32, Thm. E.33, Def. E.41, Thm. E.42–E.44 and (E.2.15) are quoted with the right numbers and hypotheses. (T6) is Theorem 14.9 of Zworski's book ("Symbols and functional calculus"). (T8) is the standard inequality L² ≥ A(4π−A). Nazarov–Sodin 2009, Theorem 1.1: N(f) is the number of components of the zero set, as used.

**Lemma 3.1.** The flow of ℓ_b is the rotation about b; signs correct.

**Lemma 4.1.** (iii) is exact, not asymptotic: with W(s)φ(s) = e^{−is(A−1/ħ)}(V−μ)φ the integral over [0,2π] is 2πΠ_n(V−μ)φ, and this is 0 because Π_n applied to the eigenvalue equation gives Π_nVφ = μΠ_nφ. (iv): the remainder is an integral over Δ_{K+1} of K+1 bounded factors.

**Lemmas 4.2–4.4.** (4.1) is Duhamel's formula with the right signs. In Lemma 4.4 the cut-offs are inserted from right to left, each time with disjoint wave front sets; K is fixed, so finitely many cut-offs suffice. The symbol of Q does not depend on K at leading order.

**Prop. 4.5 (3).** This is the only place where a term of order ħ matters. R+R* = (2π)²(V_av−μ)G(V_av−μ) is right (interchange of r and s; V and μ real), so (R+R*)φ = O(ħ) by (4.2), and [R*,B]φ = O(ħ). So ħ⁻¹⟨[V_av,B]φ,φ⟩ → 0. Correct.

**Lemma 5.2.** Uses: the flow of Y on γ has one orbit; the average of V is even; φ is real. *Tunnelling and quasi-degenerate pairs* are harmless here: the two components ±γ are exchanged by complex conjugation, and reality forces the weights ½, ½ for every real eigenfunction, whatever the splitting is. With V even in the coordinates nothing changes. Confirmed numerically with random combinations of the two eigenfunctions of quasi-degenerate pairs (Section 4).

**Lemma 5.3.** Jacobian x·(∇V̄×ω) = ∇V̄·(ω×x): correct, also the factor 1/(4πT). Confirmed numerically including the constant.

**Prop. 6.2, Cor. 6.3.** The factorisation (Hadamard) is on a product set, so it is global on N_i. L_kB − C_kP₁ − C′_kQ has symbol 0 on N_i, because N_i ⊂ {¼ ≤ |ξ|² ≤ 4}. Six steps use ‖Qφ‖ = O(ħ⁶). The left factor ψ₂(x) in the remainder is exact in the standard quantisation, so the wave front set of ℛ is as stated. The limit of |a_i|² is identified by weak limits plus compactness in C⁰: correct.

**Lemma 7.1.** (Im z₁)² ≥ |z₁|² − (|z₂|+O(ħ))²; correct. **Lemma 7.2.** (a) slope ≤ L; (b) both cases are complete (in case 1 the vertical piece contains no zero because z is the nearest zero); (c) consecutive simple zeros have derivatives of opposite sign, spacing ≥ 2cħ/C₁. Correct. The constants depend on the sequence and on the point; the finite cover is chosen after the sequence, so this is allowed.

**Lemma 7.3, Theorem A** (attack 3). Every nodal domain either meets K (at most C/ħ of them) or lies in S²∖K (at most one of area > 2π, the others have area ≥ π/(2Λ)). There is no double counting, since only an upper bound is needed. Points where C_x does not meet {V̄ = μ} (the "forbidden" region), the caustic, and points where the amplitudes agree are all in S²∖K, where nothing is used except the area. So small domains in the forbidden region are covered.

**Uniformity for V that is only C²-close** (attack 2). Claimed uniform: c and δ. Goodness of (V̄,J,K) and c depend only on V̄ in C¹ and V̄_ε; n₀ depends on V and t through all derivatives, and the statement says so. No hidden use of higher derivatives. Only the even part of V enters V̄; an odd part changes nothing at leading order and is allowed.

**Lemma 8.1.** T_n = Π_nP_{cluster}Π_n satisfies 0 ≤ T_n ≤ I with trace 2n+1−O(ħ). The rest is Schur's lemma and the highest-weight function. Correct.

**Lemma 8.2.** Only C¹-closeness is used; "C²" in Theorem 1 is weaker than what is proved.

**Lemma 8.3** (role of εx₁⁴). For a quadratic form V̄ restricted to any great circle is A+B cos 2(s−s₀), even about s₀, so the two amplitudes agree at **every** x: the zero set is an exact grid (the operator is separable) and D/n² has a positive limit (about 0.28 in my numerics near the saddle). A term of degree ≥ 4 is needed to break this. (8.1), (8.2), (8.3) are correct; 𝒵 is a null set since P(e₂) = (d₁−d₃)/2 ≠ 0. I confirmed goodness on K×J by independent root finding.

**Theorem 1.** Order of choices correct: d, δ → K → J, ε₀ → ε → 𝒰, c. The endpoints of tJ are regular values, so Lemma 8.1 applies.

**Corollary 2** (attack 4). N ≤ D−1 holds for every real eigenfunction (all vertices of the nodal graph have even degree ≥ 2; Euler). N(φ_j) < D(φ_j) ≤ (a/2)n² ≤ (2a/3)λ_j as soon as λ_j ≥ ¾n². The clusters are ordered and the n-th one consists of the indices n²+1,…,(n+1)² for large n, multiplicities included, so the lower density is at least c. For a subsequence of density one with N = (a+o(1))λ_j the set {N ≤ (2a/3)λ_j} would have density 0: contradiction. Only a > 0 is used.

## 3. Attacks that failed

1. *Averages that are not good.* Random search for x ∈ K, μ ∈ J violating (g2) or (g3): none (4500 pairs for each of eight cases).
2. *Eigenfunctions with other weights on ±γ* (splitting below rounding): same count.
3. *Counts at finite n that stay of order n²*: apparent counts of 0.4–0.8 n² at ε = 1, n = 160 violate the Faber–Krahn bound 0.69 n²; they are rounding noise in the region where |φ| < 10⁻¹⁰ max|φ|. Counting only resolved domains they disappear.
4. *Small ε*: at ε = −0.1 the count is already far below the grid count at n = 40.
5. *Degenerate cases*: V̄ constant (V odd): not in 𝒱, no contradiction. t large: only n₀ moves.
6. *Contradiction with reading (i)*: none. A Gaussian combination of the cluster has N ≈ an² for every V (sheet, items (1)–(4)); the eigenbasis is a special basis.
7. *Known counterexamples making the claim trivial*: zonal potentials and metrics of revolution violate reading (ii) trivially (connected nodal sets), but they are not generic. An open set needs stability, and this is what (g3) gives.

## 4. Numerics (attack 5)

Own code, independent of `constructor_A.md`: matrices of x₁, x₂, x₃ on spherical harmonics, −Δ+tV on the degrees n−L,…,n+L (L = 0 is the compression Π_nVΠ_n, the limit t → 0), eigenfunctions on a grid with 28–80 points per wavelength, labels of both signs, and at every grid cell with alternating corners the sign of the function at the saddle point (exact crossings on symmetry planes are recognised and not connected). Calibration: Gaussian spherical harmonics give D/n² = 0.066 (n = 40) and 0.060 (n = 80).

Mean of D/n² (domains on which |φ| > 10⁻¹⁰ max|φ| somewhere; for the potentials without symmetry all domains). V_ε is taken with d = (0,1,2); "window" means shifts between 0.02 and 0.10–0.15 above the saddle value of the average.

| Potential | Operator, eigenfunctions | n = 40 | n = 80 | n = 160 | n = 320 |
|---|---|---|---|---|---|
| none: Gaussian spherical harmonics (comparison) | | 0.066 | 0.060 | | |
| V_ε, ε = −2 | compression, window | 0.063 | 0.031 | 0.0171 | 0.0083 |
| the same | −Δ+tV, t = 1 (n = 40, 80), t = 5 (n = 40), window | 0.063; 0.064 | 0.031 | | |
| V_ε+0.1W, ε = −2, W a random polynomial of degree ≤ 4 with sup|W| = 1, no symmetry | −Δ+V, window | 0.019 | 0.0071 | 0.0024 | |
| the same with ε = −1, other W | −Δ+V, window | 0.015 | 0.0064 | 0.0029 | |
| V_ε+0.05W, ε = 0.5, other W | −Δ+V, window | 0.015 | 0.0063 | | |
| ε = 0 (separable; exact crossings) | compression, 3–30 % of the way from the saddle to the maximum of the average | 0.302 | 0.289 | 0.282 | |
| ε = −0.1 / 0.3 / 1 | the same | 0.057 / 0.050 / 0.065 | 0.037 / 0.025 / 0.020 | 0.012 / 0.013 / 0.009 | |
| V₂ of Section 6 | compression, whole cluster | 0.060 (max 0.098) | 0.024 (max 0.044) | | |
| V₄ of Section 6 | compression (for n = 40 also −Δ+V, same values), whole cluster | 0.060 (max 0.098) | 0.024 (max 0.049) | | |
| V₈ of Section 6 | compression, whole cluster | 0.060 (max 0.098) | 0.023 (max 0.037) | 0.0089 (max 0.0141; 17 functions) | |

For ε ≠ 0 the count grows like n or more slowly, for ε = 0 like n². At n = 40 the mean is still about the random-wave value for potentials that are even in each coordinate; from n = 80 on it is far below. For n = 80 whole clusters were sampled at every second eigenfunction: for V₈ the largest value in the sample is 0.037, against 0.060 for random harmonics. For eigenfunctions that are odd in two coordinates I checked the count by counting only in one quarter of the sphere, where there are no exact crossings (`check_quarter.py`): the same numbers.

*Amplitude law (6.2)*, from local fits with the covectors computed from V̄ only: |a_i|²/ρ_i = 1.016 ± 0.048 (n = 80, 12 points), 1.003 ± 0.020 (n = 120, full operator, potential without symmetries); the ratio |a₁|²/|a₂|² agrees with the prediction within 1–2 %.

What this shows: the two-wave picture, its constants and the collapse of the count are real and visible at n = 40–320. It is not used in the proof.

## 5. Novelty (attack 6)

Searches (21 December 2026): web searches on nodal counts for −Δ+V on the sphere, perturbed spherical harmonics, near-integrable and KAM systems, perturbed harmonic oscillators, random potentials on the sphere, "two plane waves"; the 48 works citing the ICM paper, the 44 citing Macià–Rivière 2016, the 13 citing Jung–Zelditch 2020, the 8 citing Aiba–Suzuki 2005 (lists of a citation database, titles read); arXiv queries (part of them refused by the server). I found no theorem on the number of nodal domains of eigenfunctions of −Δ+V on S², and none that answers Questions 4 or 8 above.

What is known and must be credited:
- **P. Kurlberg, I. Wigman, Adv. Math. 330 (2018), 516–552, Lemma 6.1 and Figure 2**: for a₁ ≠ a₂ the function a₁cos(x₁+η₁)+a₂cos(x₂+η₂) has "no compact nodal components at all"; hence the Nazarov–Sodin constant of the four-point spectral measure is 0. This is the mechanism of Lemma 7.1. (See also M. Ingremeau, arXiv:1612.01911, for sums of plane waves in which no amplitude dominates.) The sentence in Section 11 of the file that calls the mechanism new must go.
- F. Macià, G. Rivière, Comm. Math. Phys. 345 (2016), Proposition 4.2 and Theorem 4.3: invariant measures are superpositions of the Haar measures on the tori, with absolutely continuous projections. This contains Lemma 5.2 up to the weights ½. G. Rivière, *Local L^p norms of Schrödinger eigenfunctions on S²* (arXiv:2012.08838) uses the same transversality condition (g2) at a point x.
- H. Aiba, T. Suzuki 2005: numerics **and** a perturbative argument for correlated avoided crossings; described correctly in the file.
- Related, worth a citation: S. Eswarathasan, T. Kolokolnikov, IMA J. Appl. Math. 87 (2022), 20–49, Conjecture 42 (exact nodal counts for ellipsoids close to the sphere: the separable case); J. Jung, S. Zelditch, Ann. Inst. Fourier 70 (2020), 971–1027 (generic circle bundles of dimension 3: density-one eigenfunctions with exactly two nodal domains).

Novelty verdict: Theorem A, Theorem 1 and Corollary 2 are new as far as I can tell; the ingredients are known; the new point is to combine them for individual eigenfunctions with a potential for which the uncontrolled region is small.

## 6. A stronger theorem (mine; needs its own check)

Coordinates about the e₂-axis: ω = (sin θ cos φ, cos θ, sin θ sin φ). For p ≥ 1 let
b_p(ω) = (ω₁²−ω₃²)(1+ω₂²+…+ω₂^{2p−2}) = (1−cos^{2p}θ) cos 2φ.

**Theorem B.** For every p there is an explicit even polynomial V_p = (x₁²−x₃²)Σ_{k<p}c_kx₂^{2k} whose average over great circles is b_p (for p = 2: V₂ = (8/3)(x₃⁴−x₁⁴)). For every δ ∈ (0,1) there is p₀(δ) such that for p ≥ p₀ there is a C²-neighbourhood 𝒰 of V_p in C^∞(S²;ℝ) with: for V ∈ 𝒰 and t > 0 there is n₀(V,t) such that for n ≥ n₀ at least (1−δ)(2n+1) of the eigenvalues of −Δ+tV in the n-th cluster (with multiplicity) have D(φ) ≤ δn² for every real eigenfunction φ.
**Corollary.** For every δ ∈ (0,1) there is a non-empty C²-open cone 𝒱_δ of potentials such that for V ∈ 𝒱_δ and every real orthonormal eigenbasis, ordered by the eigenvalues, liminf_J (1/J)#{j ≤ J : N(φ_j) ≤ δλ_j} ≥ 1−δ. So for these arbitrarily small potentials a randomly chosen eigenfunction has, with probability at least 1−δ−o(1), at most δλ nodal components.

*Proof.* (a) *V_p.* For x on the great circle orthogonal to ω and c = ω₂² the average of (x₁²−x₃²)x₂^{2k} is (ω₁²−ω₃²)g_k(c) with g₀ = −½, g_k(c) = (1−c)^{k−1}I_k((2k+1)c−1)/(2k+2), I_k = 4^{−k}·binom(2k,k). The degree of g_k in c is exactly k, so the triangular system Σc_kg_k = 1+c+…+c^{p−1} has a solution.
(b) *(g1) for b_p, every μ ∈ (−1,1)∖{0}.* Let μ > 0, f(θ) = 1−cos^{2p}θ. {b_p = μ} is {φ = ±ψ(θ) or π±ψ(θ), θ_μ ≤ θ ≤ π−θ_μ}, ψ = ½arccos(μ/f(θ)), f(θ_μ) = μ: two disjoint closed curves, around φ = 0 and φ = π, exchanged by the antipodal map. The gradient is not 0: ∂_φb_p = −2f sin 2φ ≠ 0 if ψ ≠ 0; if ψ = 0 then θ = θ_μ or π−θ_μ and f′(θ) ≠ 0. For μ < 0 replace φ by φ+π/2.
(c) *The limit b_∞ = cos 2φ on S²∖{±e₂}.* Let x₂ ≠ 0. On C_x, parametrised by arc length s, sin²θ·|dφ/ds| = |x₂| (component of ω×ω′ = ±x along e₂), so φ: C_x → ℝ/2πℤ is a diffeomorphism, and x·ω = 0 gives cot θ = −(x₁cos φ+x₃sin φ)/x₂. So for |μ| < 1, b_∞ = μ at exactly four points of C_x, φ = ±ψ, π±ψ, ψ = ½arccos μ, and there
|∂_τb_∞| = 2√(1−μ²)·(x₂²+(x₁cos φ+x₃sin φ)²)/|x₂|.
The values at φ = ψ and φ = −ψ differ by exactly **4(1−μ²)x₁x₃/|x₂|**.
(d) *Good triples.* Let K_r = {|x₂| ≥ r, |x₁x₃| ≥ r}, J_± = ±[η,1−η]. By (c), (g2) and (g3) hold for b_∞ on K_r×J_±, with lower bounds that depend on r and η only. The circles C_x, x ∈ K_r, lie in {|ω₂| ≤ √(1−r²)}, where b_p → b_∞ in C². The proof of Lemma 8.2 for (g2), (g3) uses only the values on these circles. With (b): (b_p,J_±,K_r) is good for p ≥ p₁(r,η).
(e) *Choice.* Take r with (2/π)σ(S²∖K_r) ≤ δ/2 (possible: S²∖K_r shrinks to a null set). Take η, then p, with (1/4π)σ{2η ≤ |b_p| ≤ 1−2η} ≥ 1−δ/2 (as p → ∞ this tends to the proportion for cos 2φ, and that tends to 1 as η → 0). By Lemma 8.2 there is a C²-neighbourhood 𝒰 of V_p with (V̄,J_±,K_r) good and {2η ≤ |b_p| ≤ 1−2η} ⊂ {V̄ ∈ J₊∪J₋} for V ∈ 𝒰. Theorem A for tV and tJ₊, tJ₋ gives D(φ) ≤ δn² for large n and all shifts in tJ₊∪tJ₋; Lemma 8.1 gives the proportion. The Corollary follows as Corollary 2 does, since n² ≤ λ_j for n ≥ ‖V‖_∞. ∎

*Checks done:* the averages of V_p exactly in rational arithmetic (p = 2, 3, 5, 8); the difference formula in (c) to 3·10⁻⁹; (g1)–(g3) for b_p on random samples of K_r×J_± for (r,η,p) = (0.2, 0.1, 250), (0.1, 0.05, 1000), (0.03, 0.02, 12000): no violation in 6000 pairs. Whole clusters: table in Section 4.

*What Theorem B adds.* It is the statement one wants for "randomly chosen": not a tiny proportion, but almost all eigenfunctions of the cluster. It bounds the "portion" in Question 4 by δ. It still does not exclude a portion smaller than δ for a fixed V, and it says nothing about metrics.

**Uniformity as the potential tends to 0 (mine, easy).** In Theorem 1 and Theorem B, n₀(V,t) can be chosen independent of t ∈ (0,1]. Write the shift as tμ′. Lemma 4.1(iii) may be divided by t: ∫e^{−isA}(V−μ′)e^{isA}φ(s)ds = 0, φ(s) = φ+iħt∫G(…)φ(r)dr. So Q becomes an operator Q_{ħ,μ′,t} with symbol V̄∘ω−μ′ at leading order, bounded in Ψ^comp uniformly in t ∈ [0,1], with ‖Qφ‖ = O(ħ^K) uniformly in t; (4.2) becomes 2π(V_av−μ′)φ = −iħtR′φ+O(ħ²). Sections 4–7 then hold for sequences t_j ∈ (0,1], and the error O(1) in Lemma 8.1 is uniform. This removes the objection that for a smaller potential the effect starts only at higher energies. Recommended as a remark.

## 7. Required fixes (all in the text, none in the proofs)

- **F1 (credit).** Section 11 and the sheet text: replace "in particular the mechanism 'two waves of different amplitude have no closed nodal curves' used to refute …" by "the elementary fact that a sum of two non-parallel plane waves with different amplitudes has no closed nodal line is known (Kurlberg–Wigman 2018, Lemma 6.1); its use for individual eigenfunctions is new as far as we can tell". Add Kurlberg–Wigman to the credit paragraph and to the bibliography of the sheet. Say in Section 5 that Lemma 5.2 is Macià–Rivière 2016, Prop. 4.2, up to the weights.
- **F2 (reading).** Section 10 and the sheet: add the later versions of the question (2016 lectures, Question 8; 2020 slides, Question 4) and the list of what is not decided (Section 1 above).
- **F3 (Remark 9.4).** The counts "0.034–0.050 (n = 40), 0.017–0.026 (n = 80), 0.027–0.034 (n = 160, not resolved)" are too low for eigenfunctions that are odd in a coordinate (exact crossings on the coordinate planes were joined by the grid) and unresolved at n = 160. Correct values for shifts in (0.02,0.15) above the saddle value: 0.034–0.083 (n = 40), 0.017–0.041 (n = 80), mean 0.0171 and maximum 0.0177 (n = 160, 8 functions), mean 0.0083 and maximum 0.0105 (n = 320, 4 functions). At n = 40 the mean equals the random-wave value; the collapse is visible only from n = 80 on. Say so, or delete the remark.
- **F4 (sheet, existing text).** The bullet "Reading (ii), open … Nothing unconditional is known, for perturbed spheres or for any other surface" is not correct: for the flat torus there are unconditional asymptotics for individual eigenfunctions (J. Bourgain, Israel J. Math. 201 (2014), 611–630; J. Buckley, I. Wigman, Ann. Henri Poincaré 17 (2016), 3027–3062). Replacement in Section 8.
- **F5 (notation).** ψ₁ denotes two different cut-offs: in Prop. 6.2 it must be 1 near the supports of the kernels, that is, near supp ψ₁ of Cor. 6.3. Rename one of them.
- **F6 (recommended).** Use Theorem B as the main theorem after a second check, and keep Theorem 1 as the example with an explicit potential of degree 4; add the uniformity in t.

## 8. Wording that I accept for the sheet

Label: *verified, partial result; reading (ii) for small smooth potentials: negative answer.* Do not write "solved" or "disproved" without "for small potentials".

(A) With Theorem 1 only:

```latex
\textbf{Reading (ii) fails for an open cone of small potentials.} Individual eigenfunctions are what the authors ask about: see
\cite[\S4.3, Question~8]{Sod16} and the 2020 version ``Do they (or at least some portion of them) behave similarly to random spherical
harmonics?'' \cite[Question~4]{Sod20}. For $d_1<d_2<d_3$ and real $\varepsilon$ let
$V_\varepsilon=d_1x_1^2+d_2x_2^2+d_3x_3^2+\varepsilon x_1^4$ on $\mathbb S^2$. For every $\delta>0$ there is $\varepsilon_0>0$ such that for
$0<|\varepsilon|<\varepsilon_0$ there are $c>0$ and a $C^2$-neighbourhood $\mathcal U$ of $V_\varepsilon$ in $C^\infty(\mathbb S^2)$ with the
following property: for all $V\in\mathcal U$, $t>0$ and $n\ge n_0(V,t)$, at least $c(2n+1)$ of the $2n+1$ eigenvalues of $-\Delta+tV$ near
$n(n+1)$ are such that every real eigenfunction has at most $\delta n^2$ nodal domains. With $\delta=a/2$: for these arbitrarily small smooth
potentials $N(\varphi_j)=(a+o(1))\lambda_j$ fails along every subsequence of density one; so it cannot hold for generic small $V$.
Not decided: perturbations of the metric; whether a smaller portion of the eigenfunctions has $N(\varphi_j)\sim a\lambda_j$; potentials
outside this cone; $\limsup N(\varphi_j)=\infty$ \cite[Question~8]{Sod16}. Reading (i) is not affected.
```

(B) If Theorem B passes a second check, replace the statement by:

```latex
For every $\delta\in(0,1)$ there is a non-empty $C^2$-open cone $\mathcal V_\delta\subset C^\infty(\mathbb S^2)$ of potentials such that for
$V\in\mathcal V_\delta$ and $n\ge n_0(V)$ at least $(1-\delta)(2n+1)$ of the $2n+1$ eigenvalues of $-\Delta+V$ near $n(n+1)$ are such that
every real eigenfunction has at most $\delta n^2$ nodal domains. So for these arbitrarily small potentials a randomly chosen eigenfunction
has, with probability at least $1-\delta-o(1)$, at most $\delta\lambda$ nodal components, and for $\delta<a$ at most a $\delta$-portion of the
eigenfunctions can have the random-wave count $a\lambda$.
```
The complete text for this case is in `sheet_wording_B.md`.

The paragraphs "Proof in brief" and "Credit" of the proposed text are acceptable with F1. Replacement for the bullet "Reading (ii), open":

```latex
\item \emph{Reading (ii)}: this is a quantitative form of Berry's random wave conjecture for individual eigenfunctions. Conditional
results: \cite{Ing21,RS22}. Unconditional asymptotics for individual eigenfunctions are known only for special eigenfunctions of the flat
torus \cite{Bou14,BuW16}. For metrics of revolution and zonal potentials reading (ii) fails trivially (connected nodal sets), so a
genericity assumption is needed. For $-\Delta+V$ on the round sphere the averaging method \cite{Wei77,Gui81} shows: if the mean of $V$ over
great circles is not constant, no sequence of eigenfunctions is equidistributed in phase space (see also \cite{MR16}). For perturbations of the
round metric reading (ii) is open.
```

Bibliography entries checked: P. Kurlberg, I. Wigman, Adv. Math. 330 (2018), 516–552, DOI 10.1016/j.aim.2018.03.026; M. Sodin, Lectures on random nodal portraits, Proc. Sympos. Pure Math. 91 (2016), 395–422; M. Sodin, Nodal sets of random spherical harmonics, slides, Les Diablerets, February 2020 (joint work with F. Nazarov); J. Bourgain, Israel J. Math. 201 (2014), 611–630, DOI 10.1007/s11856-014-1037-z; J. Buckley, I. Wigman, Ann. Henri Poincaré 17 (2016), 3027–3062, DOI 10.1007/s00023-016-0476-7; F. Macià, G. Rivière, Comm. Math. Phys. 345 (2016), 1019–1054; S. Eswarathasan, T. Kolokolnikov, IMA J. Appl. Math. 87 (2022), 20–49, DOI 10.1093/imamat/hxab045; J. Jung, S. Zelditch, Ann. Inst. Fourier 70 (2020), 971–1027, DOI 10.5802/aif.3329.

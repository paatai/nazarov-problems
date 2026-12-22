Curated by Paata Ivanisvili

# Hostile audit A3 — `busemann-k-intersection-2`, part 3 (problem N118)

Audited file: `constructor_A3.md`, md5 870a209839660632e9e9d3ac586eab38 (version of 05:46 PT; the version of 05:43 PT, md5 a57d8617…, is the same without Section 4, Theorem H).
Audit of 22 December 2026, 05:47–06:00 PT. `blind_*` files of part 3 were not opened. (The blind reconstructions of parts 1 and 2 were read after 05:51 PT for the recording of these parts, after my line-by-line check of part 3; they do not treat part 3.)
Notation of the audited file: N_k(K) = (V_k(K)/V_k(B_K))^{k/n} = R_k(ρ_K^{n−k}), d(K) = inf_E|K △ E|/|K|, p = n/(n−k), q = n/k, T(f) = |Λf|^{q−2}Λf.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Theorem E (n ≥ 2, even m ≥ 4, real k near n/m, all star bodies, no sign condition) | **VALID** | new as far as I can tell for this functional and n ≥ 3; the scheme is Christ's (fix 3) |
| Lemma 5 (Lipschitz in k, uniformly in K), Lemma 6 (stability at k = n/m) | **VALID** | – |
| Section 2 (Radon transform form) | **VALID** (a remark, not used) | reformulation |
| Proposition G (monotone iteration) | **VALID** | the argument is known for projection bodies (fix 4) |
| Theorem H (ellipsoids attract, volume metric, all 0 < k < n/2) | **VALID WITH FIX 1** | new as far as I can tell; k = 1 in the Banach–Mazur metric is known, as stated |

**Overall: VALID WITH FIXES.** Fix 1 corrects a false pointwise estimate; the norm estimate that is used remains true, and nothing else changes. No integer pair (n,k) with k ∤ n is reached, as the author says.

## 2. What was checked

1. **k = k₀ = n/m.** Theorem 3.1 of the project's paper is stated and proved for real k_i > 0 with sum n, so l = m, k_i = k₀ is allowed; approximation from smooth to continuous ρ_K is harmless because T_{k₀} is bounded L^p → L^q. For even m, ∫(F^)^m = ∫|F^|^m, so no sign condition is needed. For odd m this step fails if F^ changes sign; see 4.2 for the odd m that are also covered.
2. **Lemma 5.** |x|^{−n+z}g with complex z has the same modulus as for x = Re z, so the weak-type bound does not depend on Im z and is uniform for Re z in compact subsets of (0,n/2). |χ_z|^{p_x} = |χ|^{p_k}, |ρ^{n−z}|^{p_x} = ρⁿ, Φ(k) = ‖T_kρ^{n−k}‖_{q_k}, |Φ(k′)| ≤ ‖T_{k′}ρ^{n−k′}‖_{q_{k′}}. Φ is analytic, because χ is bounded and T_zf is analytic in z for smooth f. Cauchy's estimate and N_k ≤ C finish the proof. Correct. This replaces a compactness argument modulo GL(n) in the parameter k.
3. **Lemma 6.** The layer cake formula for F and G; R_i ≤ R_B by Brascamp–Lieb–Luttinger; the choice of a₁, a₂ near 1 and small a₃,…,a_{m−1}. Both intermediate inequalities are correct (for the second one see fix 5). D_i → 0 on (|a₁−a₂|, a₁+a₂), concavity in the volume variable gives H_i* → H_B a.e. there, H_B is strictly decreasing between the radii b−Σa_j and b+Σa_j, so the radii of the level sets converge for all 0 < s < sup H_B. The first gap has a nonnegative integrand in s.
   *Christ's theorem* was checked in the source (arXiv:1506.00157v1, Theorem 1.1): every dimension d ≥ 1, measurable sets, τ-admissible triples, conclusion |E_j △ (r_jE+v_j)| ≤ ε|E_j| with an ellipsoid E centred at 0. The triple (a₁K_i, a₂K_i, {H_i > s}) is τ-admissible with a fixed τ for large i, and {H_i > s} is symmetric. K_i = −K_i removes the vectors v_i, because |E ∩ (E+tv)| decreases in t ≥ 0. Correct, also for n = 2.
4. **Uniformity of Theorem C in k.** Lemma 1: the interpolation constants are bounded for p in compact subsets of (1,2); 1/2−σ₀/(n−1) < k/n holds with a margin near k₀, so one Sobolev embedding serves all k. θ₀(k) stays below a number < 1, so one κ works; τ, c₀, C_κ are uniform for p ∈ [p₋,p₊] ⊂ (1,2) and q in a compact subset of (2,∞); the exponents 2/p, q/2 stay above 1; the implicit function theorem in Lemma 3 is uniform. Correct.
5. **Theorem E.** The contradiction argument is correct. For n = 2 the statement is contained in Lieb's inequality on the circle (after the doubling of the angle the kernel |x·θ|^{−k} is |ξ−η|^{−k}, p = 2/(2−k)); I checked the exponents.
6. **Section 2.** (4), the factor (2π)^{−(k−1)q}, the Jacobian ρ^{d−1−kq}dρ = −ds, and the formula for W in R⁵ (from |D|√((r²−s²)_+) = 1 for |s| < r and 1−|s|/√(s²−r²) for |s| > r). For g = (1+|x|²)^{−(n−k)/2} both sides of (4) equal |S|λ^q. Correct.
7. **Proposition G.** (q−1)p = q, Λ is self-adjoint between L^p and L^q, Hölder with its equality case. Correct; the equality T(T(f)) = cf uses the signs in Hölder's inequality.
8. **Theorem H.** (1) correct. (2) fix 1. (3) The induction is correct (C₂ ≥ 1). (4) θ_j = R_j/R_{j+1}, ‖(g_j+w_j)/2‖_p ≥ (1+θ_j)/2 and uniform convexity of L^p: correct. (5) fix 2. (6) Λ: L^p → L², compact on L²; (q−1)|m₁| = 1, (q−1)²m₀² ≠ 1; Fredholm alternative on Y. Correct. Only d(I_k^jK) → 0 is claimed, not convergence to one ellipsoid.

## 3. Required fixes

1. **Section 4, step (2).** The pointwise bound |r(u)| ≤ C|u|^{1+s}, s = min{1,q−2}, is false for large |u| if q > 3 (that is, k < n/3), since r(u) ~ |u|^{q−1} and 1+s = 2. Replace it by |r(u)| ≤ C(|u|^{1+s}+|u|^{q−1}). Then ‖r(Λh)‖_p ≤ C(‖Λh‖_q^{1+s}+‖Λh‖_q^{q−1}) ≤ C‖h‖_p^{1+s} for ‖h‖_p ≤ 1, because (1+s)p ≤ q, (q−1)p = q and q−1 ≥ 1+s. The rest is unchanged.
2. **Section 4, step (5).** c_j has the sign of a_j, it need not be positive: T²(af) = sgn(a)|a|^{(q−1)²}T²(f). What is used is λ_j = c_j/(a_j‖T²(g_j)‖_p) > 0 and |a_j||det A_j|^{1/p} = ‖g_j‖_p/‖1+h_j‖_p ≥ 1/(1+Cδ₁).
3. **Credit for Theorem E.** M. Christ, *On an extremization problem concerning Fourier coefficients*, arXiv:1506.00153, Theorem 2.6 (with Proposition 2.5): for exponents q close to an even integer m ≥ 4, ellipsoids are the only maximizers of ‖(1_E)^‖_q for given |E|, with a quadratic remainder. The plan is the same: the even exponent by a rearrangement inequality, stability there, and a local analysis that is uniform in the exponent. The functional is different (V_k(K) is an L^{n/k} norm on the sphere of a Mellin transform of (1_K)^), and I see no implication in either direction.
4. **Credit for Proposition G.** This is the "class reduction" of Schneider and Lutwak, there for projection bodies (see Ortega-Moreno and Schuster, Adv. Math. 392 (2021) 108017, Proposition 1.1); as an argument for operator norms it is the nonlinear power method.
5. **Lemma 6, second inequality.** For m ≥ 6, sup_{|E|=|rB|}∫_EH_i ≤ ∫_{rB}H_B needs the Brascamp–Lieb–Luttinger inequality, not only Riesz's inequality.

## 4. Additions of the auditor

### 4.1 Theorem E with a global remainder
**Claim.** For n ≥ 2 and even m ≥ 4 there are ε, c > 0 such that N_k(K) ≤ 1−c d(K)² for all star bodies K and all real k with |k−n/m| ≤ ε.
*Proof.* Let δ, c′, ε₀ be the constants of the uniform Theorem C. By Lemma 6 there is ζ > 0 with N_{k₀}(K) ≤ 1−ζ for all K with d(K) ≥ δ (otherwise N_{k₀}(K_i) → 1 and d(K_i) ≥ δ). By Lemma 5, N_k(K) ≤ 1−ζ/2 ≤ 1−(ζ/2)d(K)² for these K if |k−k₀| ≤ ζ/(2C), because d(K) ≤ 1. For d(K) ≤ δ use Theorem C. ∎ (This also replaces the argument by contradiction.)

### 4.2 Odd m
The same statement holds for every integer m > n, also odd. Then k₀ = n/m < 1, and for 0 < k < 1 the operator T_k has the positive kernel c_k|x·θ|^{−k}, so F^ > 0 and ∫|F^|^m = ∫(F^)^m for all K. The other steps do not use the parity of m. (For k = n/m < 1 itself the inequality is due to Adamczak, Paouris, Pivovarov and Simanjuntak, arXiv:2211.16263, Theorem 2.3.) For odd m with 3 ≤ m ≤ n the argument gives nothing for bodies whose transform changes sign.

## 5. Numerical checks (`code_audit_A3/part3_check.py`, output `part3_check.txt`; zonal functions, 300 even harmonics)

- Theorem E, k = (1±0.07)n/m, (n,m) = (3,4), (5,4), (6,4), (7,4), (8,6), 200 bodies each, with spikes and with sign changes of F^ in up to 124 of 200: N_k < 1 in every case.
- Lemma 5: |∂N_k/∂k| ≤ 0.26 for all these bodies.
- Proposition G: R(T(f)) > R(f) for 450 signed functions, (5,2), (7,2), (8,3).
- Theorem H: from f = 1+spike (heights 6 and 12) the iteration converges to a function of an ellipsoid (distance 10⁻¹⁴, 1−R < 10⁻¹⁵).
- Fix 1: for q = 3.5, |r(u)|/|u|² = 3.7, 10, 32, 100 at u = 10, 10², 10³, 10⁴.

## 6. Literature

Checked in the sources: Christ, arXiv:1506.00157 and 1506.00153; Fish–Nazarov–Ryabogin–Zvavitch, arXiv:1003.4056 (the theorem of the introduction: I^mL → B for L close to B in the Banach–Mazur distance, d ≥ 3); Milman–Shabelman–Yehudayoff, arXiv:2408.08171; Ortega-Moreno–Schuster 2021; arXiv:2607.09412. For k-intersection bodies, or for functions homogeneous of degree −n+k, I found neither a statement like Theorem E nor one like Theorem H.

## 7. Wording that I accept on the sheet

> **All star bodies, real k near n/m.** The question makes sense for real 0 < k < n/2 (Yaskin, Question 1), with |I_kK| replaced by V_k(K) = vol{|(‖·‖_K^{−n+k})^| > 1}. For every n ≥ 2 and every even m ≥ 4 there is ε > 0 such that V_k(K) ≤ V_k(B_K) for all origin-symmetric star bodies K and all real k with |k−n/m| ≤ ε, with equality only for centred ellipsoids. For n ≥ 3 these are, as far as we know, the first real k with n/k not an integer for which this is known for all star bodies. ε is not explicit, and no new pair of integers is obtained. The scheme is that of a theorem of Christ on the Fourier transforms of indicator functions (arXiv:1506.00153, Theorem 2.6).
>
> **Iteration.** If I_kK and I_k(I_kK) exist, then |I_k(I_kK)|/|I_kK|^{(n−k)/k} ≥ |I_kK|/|K|^{(n−k)/k}. For every 0 < k < n/2 there is δ₀ > 0 such that d(I_k^jK) → 0 as j → ∞ if d(K) ≤ δ₀ and all iterates exist. For k = 1 and bodies close to the ball in the Banach–Mazur distance this is a theorem of Fish, Nazarov, Ryabogin and Zvavitch.

Not acceptable: a sentence that suggests that a new integer pair (n,k) is settled; "Theorem E" without the credit of fix 3.

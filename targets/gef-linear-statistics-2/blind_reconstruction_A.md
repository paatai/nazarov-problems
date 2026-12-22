Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `gef-linear-statistics-2` (problem N078)

Files read: the rules file, `blind_statements_A.md` of this target, and the published sources listed in Section 8. Nothing else of the repository.

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1(a): J_h finite, positive, convex, continuous, strictly increasing on (0, c_*(h)), J_h(0+) = 0 | VALID | Section 2 |
| Theorem 1(b): both limits (> and ≥) equal −J_h(c), 0 < c < c_*(h) | VALID | Sections 3–6 (with the large deviation principle as a quoted theorem); Section 9 (second proof of the probabilistic step, without it) |
| Theorem 1(c): h ≤ 0, c ≥ c_*(h) ⇒ probability 0 | VALID | Section 6 |
| Corollary 2 (both signs, limits in [−∞,0)) | VALID | Section 6 |
| Consistency check (hole constant e²/4) | CONFIRMED | Section 7 |
| Large deviation principle for Weyl polynomials: speed n², rate I_W − min I_W, complex N_C(0,1) coefficients | NORMALIZATION CONFIRMED in both sources and by recomputing the density | Section 3 |

No correction of the statements is needed. Two small remarks on the source of the large deviation principle are in Section 3. Because one half of its proof is only sketched in the source, Section 9 proves the two bounds that are needed directly from the density of the zeros; so the result does not depend on the quoted principle.

## 0. Notation

D_t = {|w| < t}, D(a,t) the disc with centre a, q(w) = ½|w|². For a subharmonic u ≢ −∞: ν_u = Δu/2π. "Subharmonic" functions are pointwise defined and upper semicontinuous. χ ≥ 0 is a fixed radial C^∞ function with support in the unit disc and ∫χ dA = 1; χ_ε(w) = ε^{−2}χ(w/ε); κ_ε = χ_ε ∗ χ_ε. If u is subharmonic, then u∗χ_ε ≥ u and u∗κ_ε ↓ u pointwise as ε ↓ 0. Moreover q∗χ_ε = q + m_ε with 0 ≤ m_ε = ½∫|x|²χ_ε ≤ ε²/2.

For α > 0: ν_α = (1/π)1_{D_√α} dA (mass α), and

 q_α(w) = ½|w|² for |w| ≤ √α, q_α(w) = α log(|w|/√α) + α/2 for |w| ≥ √α.

q_α is C^1, subharmonic, ν_{q_α} = ν_α, q_α ≤ q (use log x ≤ x − 1).

For u ∈ 𝒰 write v = q − u. Then v ≥ 0 has compact support, v ∈ W^{1,2}(ℂ), Δv = 2 − 2πν_u ≤ 2, and ℰ(u) = (1/2π)∫|∇v|² + (2/π)∫v < ∞. L(u) := ∫h dν_u − (1/π)∫h dA is affine in u. L(q) = 0 and ℰ(q) = 0.

## 1. A comparison lemma

**Lemma 1.** Let v₂ ∈ W^{1,2}(ℂ) have compact support K and Δv₂ ≤ 2 in the sense of distributions. Let O ⊃ K be open, v₁ ∈ W^{1,2}_loc(ℂ), ∇v₁ ∈ L²(ℂ), v₁ ≥ v₂ a.e. on O, v₁ ∈ L¹(O). Then
 (1/2π)∫_ℂ|∇v₂|² + (2/π)∫_O v₂ ≤ (1/2π)∫_ℂ|∇v₁|² + (2/π)∫_O v₁.

*Proof.* Put w = v₁ − v₂. Then ∫|∇v₁|² = ∫|∇v₂|² + ∫|∇w|² + 2∫∇v₂·∇w. Take ψ ∈ C_c^∞(O), 0 ≤ ψ ≤ 1, ψ = 1 near K. Since ∇v₂ = 0 a.e. off K, ∫∇v₂·∇w = ∫∇v₂·∇(ψw), and ψw ≥ 0 is in W^{1,2} with compact support in O. For 0 ≤ φ ∈ C_c^∞ we have ∫∇v₂·∇φ = −⟨Δv₂, φ⟩ ≥ −2∫φ, and by mollification this holds for φ = ψw. So ∫∇v₂·∇w ≥ −2∫ψw ≥ −2∫_O w. Hence ∫|∇v₁|² ≥ ∫|∇v₂|² − 4∫_O(v₁ − v₂). Divide by 2π. ∎

(In words: ℰ is a decreasing function of u. No symmetry or regularity of the measures is needed.)

## 2. Part (a)

*Convexity.* 𝒰 is convex, L is affine, ℰ is convex (a nonnegative quadratic form plus a linear form). So J_h : (0,∞) → [0,∞] is convex, and it is nondecreasing by definition.

*Finiteness on (0, c_*).* 
Case max h > 0. For 0 < δ < √M let b = b_{M,δ} be the radial C^{1,1} function b = q for |w| ≥ √M, b = M log(|w|/√M) + M/2 for δ ≤ |w| ≤ √M, b = M log(δ/√M) + M/2 + (M/2)(|w|²/δ² − 1) for |w| ≤ δ. It is subharmonic; ν_b is the uniform distribution of mass M on D_δ plus (1/π)dA on {|w| > √M}. For δ ≤ |w| ≤ √M, q − b = (M/2)(x − 1 − log x) ≥ 0 with x = |w|²/M; on D_δ, q − b has Laplacian 2 − 2M/δ² < 0 and is ≥ 0 on the boundary, so q − b ≥ 0. For a ∈ ℂ put b_a(w) = b(w − a) + Re(ā w) − ½|a|². Since ½|w − a|² + Re(ā w) − ½|a|² = ½|w|², b_a ∈ 𝒰, and ν_{b_a} is the translate of ν_b. Let h(a) = max h, and let h ≥ ½max h on D(a,δ). For all large M, supp h ⊂ D(a,√M), so L(b_a) ≥ ½M max h − (1/π)∫h dA → ∞ as M → ∞. Hence J_h(c) < ∞ for all c > 0.
Case h ≤ 0. Let supp h ⊂ D_ρ, u_ρ(w) = ρ²u_1(w/ρ), where u_1 = 0 on D_1, u_1 = e log|w| for 1 ≤ |w| ≤ √e, u_1 = q for |w| ≥ √e. u_1 is locally Lipschitz, C^1 across |w| = √e, equal to max(0, e log|w|) on |w| ≤ √e, and ≤ q since (e/2)(1 + log x) ≤ (e/2)x with x = |w|²/e. So u_ρ ∈ 𝒰, ν_{u_ρ}(D_ρ) = 0 and L(u_ρ) = (1/π)∫|h| = c_*(h). Hence J_h(c) ≤ ℰ(u_ρ) < ∞ for all c ≤ c_*(h). (For c > c_*(h) the constraint is impossible, because L(u) = c_* − ∫|h|dν_u.)

*Positivity.* Suppose J_h(c) = 0 for some c > 0. Take u_k ∈ 𝒰, ℰ(u_k) → 0, L(u_k) ≥ c. Then v_k = q − u_k → 0 in L¹(ℂ), so ν_{u_k} = dA/π − Δv_k/2π → dA/π in the sense of distributions. Positive measures that converge as distributions converge against all functions of C_c(ℂ). So L(u_k) → 0, a contradiction.

*J_h(0+) = 0.* Let u ∈ 𝒰 with L(u) = c₁ > 0 (exists by the above). For 0 < t ≤ 1, u_t = (1 − t)q + tu ∈ 𝒰, L(u_t) = tc₁, ℰ(u_t) = (t²/2π)∫|∇v|² + (2t/π)∫v → 0 as t → 0.

*Continuity and strict monotonicity.* A finite convex function on an open interval is continuous. If 0 < c₁ < c₂ < c_*, convexity and J_h(0+) = 0 give J_h(c₁) ≤ (c₁/c₂)J_h(c₂) < J_h(c₂), because J_h(c₂) > 0. ∎(a)

## 3. The large deviation principle and its normalization

**Theorem LDP** (R. Butez, thesis, Paris-Dauphine 2017, Theorem 5.2; S. Ghosh, A. Nishry, Constr. Approx. 48 (2018), Theorem 2.3). Let a_0, a_1, … be i.i.d. N_C(0,1), Q_n(z) = Σ_{k≤n} a_k (√n z)^k/√(k!), μ_n = (1/n)Σδ_{zeros of Q_n}. Then (μ_n) satisfies a large deviation principle in M₁(ℂ) (weak topology) with speed n² and good rate function I − min I,

 I(μ) = ∬[−log|z−w| + ½log(1+|z|²) + ½log(1+|w|²)] dμ(z)dμ(w) + sup_z { ∫(log|z−w|² − log(1+|w|²)) dμ(w) − |z|² }. (3.1)

If ∫log(1+|z|²)dμ < ∞, then I(μ) = 2 sup_z(∫log|z−w|dμ(w) − ½|z|²) − ∬log|z−w|dμdμ.

*Check of the normalization.* I read both statements in the sources. The coefficients are complex standard Gaussian, the speed is n² and there is no extra factor (for real coefficients Butez, Theorem 5.3, has the factor ½ and a symmetry condition; this is not our case). Independent check: the monomials (√n)^k z^k/√(k!) are orthogonal with equal norms in L²(e^{−n|z|²}dA), so integrating the leading coefficient out of the Gaussian density gives for the zeros the density
 const·∏_{i<j}|z_i − z_j|²·( n∫∏_j|z − z_j|² e^{−n|z|²} dA(z)/π )^{−(n+1)}.
With μ = μ_n the logarithm of this density is n²∬_{i≠j}log|z−w|dμdμ − (n+1)·(2n sup_z(U^μ(z) − ½|z|²) + O(log n)), which is −n²I(μ) to leading order. The constant is explicit: const = π^{−n}∏_{k≤n}(k!/n^k), whose logarithm is −(3/4)n² + O(n log n), and min I = −3/4 (see Lemma 2). So the normalization is right. The value e²/4 of the hole constant (Section 7) is a third check.

*Two remarks on the source.* (i) In the thesis the lower bound (step 3 of the proof of Theorem 5.2) is given as a sketch that refers to Chapter 1 (the case of a bounded continuous weight, which is the theorem of Zeitouni and Zelditch). Section 9 below makes this remark harmless. (ii) In the survey of Ghosh and Nishry the words "interior" and "closure" are interchanged in the definition of a large deviation principle; the standard definition is meant.

**The rate function in terms of potentials.** For μ ∈ M₁(ℂ) and α > 0 let μ^α be α times the image of μ under z ↦ √α z (mass α).

**Lemma 2.** min I = −3/4 is attained at the uniform distribution on the unit disc. 
(i) Let I(μ) < ∞, α > 0. There is a subharmonic function u on ℂ with ν_u = μ^α, u ≤ q_α on ℂ, such that v := q_α − u ≥ 0 satisfies v ∈ W^{1,2}_loc(ℂ), ∇v ∈ L²(ℂ) and
 α²(I(μ) − min I) ≥ (1/2π)∫_ℂ|∇v|² dA + (2/π)∫_{D_√α} v dA. (3.2)
(ii) Let 0 < R < √α, let u be subharmonic, u ≤ q, u = q_α on {|w| ≥ R}, u ∈ W^{1,2}_loc. Then ν_u = μ^α for some μ ∈ M₁(ℂ) with compact support, and
 α²(I(μ) − min I) ≤ (1/2π)∫_ℂ|∇v|² dA + (2/π)∫_{D_√α} v dA, v = q_α − u. (3.3)

*Proof.* *Scaling.* If u¹ corresponds to α = 1, put u(w) = αu¹(w/√α). Then ν_u is α times the image of ν_{u¹} under z ↦ √α z, αq(w/√α) = q(w), αq_1(w/√α) = q_α(w), ∫|∇v|² = α²∫|∇v¹|², ∫_{D_√α}v = α²∫_{D_1}v¹. So let α = 1.

*Step 1: the identity* I(μ) − I(ν_1) = ∫v d(μ + ν_1) *whenever* I(μ) < ∞. Put p(z) = ∫(log|z−w| − ½log(1+|w|²))dμ(w). For z in a compact set the integrand is bounded for large |w|, so p is subharmonic, p ≢ −∞ and ν_p = μ. By |z−w|² ≤ (1+|z|²)(1+|w|²), p(z) ≤ ½log(1+|z|²). So s := sup_z(p − q) ∈ (−∞, 0], because log(1+x) ≤ x. Put u = p − s ≤ q.
 u ≤ q_1: this is clear on the closed unit disc. In {|z| > 1} the function u − q_1 = u − log|z| − ½ is subharmonic and bounded above, and its upper limits at the unit circle are ≤ 0 (u is upper semicontinuous and u ≤ ½ on the circle). By the maximum principle in the exterior domain (for functions bounded above the point ∞ is negligible) u ≤ q_1. So v = q_1 − u ≥ 0.
 The integrand of the double integral in (3.1) is ≥ 0. By Tonelli it equals ∫(½log(1+|z|²) − p(z))dμ(z), so
 I(μ) = 2s + ∫(½log(1+|z|²) − p)dμ = s + ∫(½log(1+|z|²) − u)dμ. (3.4)
 Next, ∫log|z−w|dν_1(z) = q_1(w) − ½. By Fubini (the inner integral of absolute values is bounded in w) ∫p dν_1 = ∫(q_1(w) − ½ − ½log(1+|w|²))dμ(w), that is,
 s = −½ − ∫u dν_1 + ∫(q_1 − ½log(1+|w|²))dμ. (3.5)
 The last integrand is bounded. Insert (3.5) in (3.4): I(μ) = −½ − ∫u dν_1 + ∫(q_1 − u)dμ = −½ − ∫q_1dν_1 + ∫v dν_1 + ∫v dμ. For μ = ν_1 we have u = q_1 and v = 0, so I(ν_1) = −½ − ∫q_1dν_1 = −½ − ¼ = −¾. This proves the identity; since v ≥ 0, min I = I(ν_1). (No logarithmic moment of μ was used.)

*Step 2: proof of (i).* We must show (1/2π)∫|∇v|² ≤ ∫v d(μ − ν_1); note that ∫v dν_1 < ∞, ∫v dμ < ∞. Let f = v∗χ_ε ≥ 0; f is smooth and −Δf = 2π(μ∗χ_ε − ν_1∗χ_ε). For k > 0 let f_k = min(f,k), and for L > 1 let ψ_L(z) = 1 for |z| ≤ L, 2 − log|z|/log L for L ≤ |z| ≤ L², 0 for |z| ≥ L². Testing with ψ_L f_k,
 ∫ψ_L|∇f_k|² + ∫∇ψ_L·∇Φ_k(f) = 2π∫ψ_L f_k d(μ∗χ_ε − ν_1∗χ_ε), Φ_k(t) = ∫_0^t min(s,k)ds.
 The second term is −∫Φ_k(f)dΔψ_L = (2π/log L)·[mean of Φ_k(f) on |z| = L minus mean of Φ_k(f) on |z| = L²]. Here 0 ≤ Φ_k(f) ≤ kf, and the mean of v on |z| = t is const + ∫_1^t(1 − μ(D_s))ds/s = o(log t), because μ is a probability measure; averaging with the radial kernel χ_ε keeps this. So the second term tends to 0 as L → ∞, and by bounded convergence
 ∫|∇f_k|² = 2π∫f_k d(μ∗χ_ε) − 2π∫f_k d(ν_1∗χ_ε).
 Let k → ∞: ∫|∇f|² ≤ 2π∫v∗κ_ε dμ − 2π∫v∗κ_ε dν_1. Now u∗κ_ε ≥ u, and q_1 − q is superharmonic, so q_1∗κ_ε − q_1 ≤ q∗κ_ε − q ≤ 2ε². So v∗κ_ε ≤ v + 2ε², while v∗κ_ε → v in L¹_loc. Hence liminf_{ε→0}∫|∇(v∗χ_ε)|² ≤ 2π∫v dμ − 2π∫v dν_1 < ∞. So ∇v ∈ L²(ℂ) and (weak lower semicontinuity) ∫|∇v|² ≤ 2π∫v d(μ − ν_1). With Step 1, I(μ) − min I = ∫v d(μ−ν_1) + 2∫v dν_1 ≥ (1/2π)∫|∇v|² + (2/π)∫_{D_1}v.

*Step 3: proof of (ii).* Since u = q_1 outside D_R, μ := ν_u has mass 1 and compact support; u − ∫log|·−w|dμ(w) is entire harmonic and has a limit at ∞, so it is constant; and sup(u − q) = 0 because u = q on D_1∖D_R. So u is the function of Step 1 for μ. With f = v∗χ_ε, ∫f d(μ∗χ_ε) − ∫f d(ν_1∗χ_ε) = (1/2π)∫|∇f|² ≤ (1/2π)∫|∇v|² (f has compact support). Pointwise v∗κ_ε = q_1∗κ_ε − u∗κ_ε → v, and v∗κ_ε ≥ 0, so Fatou's lemma gives ∫v dμ ≤ liminf∫v∗κ_ε dμ ≤ ∫v dν_1 + (1/2π)∫|∇v|² < ∞. By (3.4) I(μ) < ∞ (∫(½log(1+|z|²) − q_1 + v)dμ < ∞), so Step 1 applies: I(μ) − min I = ∫v dμ + ∫v dν_1 ≤ (1/2π)∫|∇v|² + 2∫v dν_1. ∎

## 4. The variational problem for the polynomials and J_h

Fix ρ ≥ 1 with supp h ⊂ D_ρ. Let h_α(z) = h(√α z), so ∫h dμ^α = α∫h_α dμ. Define for α > 0, c ∈ ℝ
 K_α(c) = inf{ α²(I(μ) − min I) : μ ∈ M₁(ℂ), ∫h dμ^α − (1/π)∫h dA ≥ c }, K_α^+(c) the same with ">".

**Lemma 3 (upper bound for K_α^+).** If c < c' and J_h(c') < ∞, then limsup_{α→∞}K_α^+(c) ≤ J_h(c').
*Proof.* Let u ∈ 𝒰, L(u) ≥ c', ℰ(u) ≤ J_h(c') + η, u = q off D_R, R > ρ. For α > R² the function equal to u on D_√α and to q_α off D_√α satisfies the hypotheses of Lemma 2(ii) (it equals u near the closed disc D̄_R and q_α off D̄_R; it is ≤ q). The function q_α minus it equals q − u. So the corresponding μ has α²(I(μ) − min I) ≤ ℰ(u), and ∫h dμ^α = ∫h dν_u because supp h ⊂ D_√α. ∎

**Lemma 4 (localization).** Let E < ∞ and η > 0. There is α_0 = α_0(E, η, h) such that for every α ≥ α_0 and every μ ∈ M₁(ℂ) with α²(I(μ) − min I) ≤ E there is ũ ∈ 𝒰 with
 ℰ(ũ) ≤ α²(I(μ) − min I) and |∫h dν_ũ − ∫h dμ^α| ≤ η.
*Proof.* Let u, v be as in Lemma 2(i). Then (2/π)∫_{D_√α}v ≤ E. Let 0 < ε < 1, v_ε = v∗χ_ε. On O := D_{√α−1}: 0 ≤ v_ε ≤ M := ‖χ_ε‖_∞πE/2, and u_ε := q − v_ε = u∗χ_ε − m_ε is smooth, subharmonic, ≤ q, ν_{u_ε} = μ^α∗χ_ε (use q_α∗χ_ε = q + m_ε on O).
 Choose R > 2ρ (depending on M, ρ only) so large that g(w) := R²log(|w|/R) + R²/2 satisfies g ≤ q − M − 1 on |w| = 2ρ; this is possible since R²(log(2ρ/R) + ½) → −∞. Recall g ≤ q on ℂ, with equality and equal gradients on |w| = R. Let √α > R + 1. Define
 ũ = u_ε on D̄_{2ρ}, ũ = max(u_ε, g) on 2ρ < |w| < R, ũ = q on |w| ≥ R.
 Near |w| = 2ρ we have u_ε ≥ q − M > g, so ũ = u_ε there. Let g̃ = g for |w| ≤ R and g̃ = q for |w| ≥ R; it is C^{1,1} and subharmonic on ℂ∖{0}. Since u_ε ≤ q, ũ = max(u_ε, g̃) on O∖D̄_{2ρ}. So ũ is subharmonic and locally Lipschitz on ℂ, ũ ≤ q, ũ = q off D_R: ũ ∈ 𝒰. Put ṽ = q − ũ. Then supp ṽ ⊂ D̄_R ⊂ O, Δṽ ≤ 2 and ṽ ≤ v_ε on O. By Lemma 1 with v₁ = v_ε, v₂ = ṽ,
 ℰ(ũ) ≤ (1/2π)∫_ℂ|∇v_ε|² + (2/π)∫_O v_ε ≤ (1/2π)∫_ℂ|∇v|² + (2/π)∫_{D_√α}v ≤ α²(I(μ) − min I),
 since ∇v_ε = (∇v)∗χ_ε and convolution with a probability density does not increase the L² norm.
 On D_{2ρ}, ν_ũ = μ^α∗χ_ε. So |∫h dν_ũ − ∫h dμ^α| = |∫(h∗χ_ε − h)dμ^α| ≤ ω_h(ε)·μ^α(D_{ρ+1}), where ω_h is the modulus of continuity of h. Take φ ∈ C_c^∞(D_{ρ+2}), 0 ≤ φ ≤ 1, φ = 1 on D_{ρ+1}. If √α > ρ + 2, then μ^α(D_{ρ+1}) ≤ ∫φ dμ^α = (1/π)∫φ dA − (1/2π)∫vΔφ dA ≤ C_ρ(1 + E). Choose ε with ω_h(ε)C_ρ(1+E) ≤ η; this fixes M, R and α_0. ∎

**Corollary.** If c > 0 and 0 < η < c, then liminf_{α→∞}K_α(c) ≥ J_h(c − η), also when J_h(c−η) = ∞. (If K_α(c) < E' < E for a sequence α → ∞, Lemma 4 gives ũ ∈ 𝒰 with L(ũ) ≥ c − η and ℰ(ũ) ≤ E'.)

## 5. From the polynomials to the entire function

Let α ≥ 1, N = N_r = ⌈αr²⌉, P_N(z) = Σ_{k≤N}ζ_k z^k/√(k!), T_N = F − P_N, n_N(r,h) = Σ_{P_N(a)=0}h(a/r).

**Lemma 5.** For every M < ∞ and δ > 0 there is α_1 = α_1(M, δ, h) such that for every α ≥ α_1
 P{ |n(r,h) − n_N(r,h)| > δr² } ≤ e^{−Mr⁴} for all r ≥ r_0(α, M, δ, h).

*Proof.* Constants C_ρ depend on ρ only. Let M ≥ 1 and let r be large.
 *Step 1 (tail).* P{|ζ_k| > 2^{k/2}} = exp(−2^k). So with probability ≥ 1 − 2exp(−2^N) we have |ζ_k| ≤ 2^{k/2} for all k > N, and then for |w| ≤ 4ρ, using k! ≥ (k/e)^k and k ≥ αr²: |T_N(rw)| ≤ Σ_{k>N}(32eρ²r²/k)^{k/2} ≤ Σ_{k>N}(32eρ²/α)^{k/2} ≤ Σ_{k>N}e^{−k} ≤ e^{−αr²}, if α ≥ 32e³ρ².
 *Step 2 (a priori bounds).* Let G = F or G = P_N and φ_G(w) = r^{−2}log|G(rw)|. With probability ≥ 1 − 2exp(−r⁶), |ζ_k| ≤ r³2^{k/2} for all k ≥ 0. Then on D_{4ρ}, |G(rw)| ≤ r³Σ_k(32ρ²r²)^{k/2}/√(k!) ≤ 2r³e^{32ρ²r²} by the Cauchy–Schwarz inequality, so φ_G ≤ B := 33ρ² on D_{4ρ}. For k ≤ r², k! ≤ r^{2k}, so by Cauchy's inequalities sup_{|w|≤1}|G(rw)| ≥ max_{k≤r²}|ζ_k|r^k/√(k!) ≥ max_{k≤r²}|ζ_k| (note N ≥ r²). Since P{|ζ_k| ≤ t} ≤ t², P{sup_{D̄_1}φ_G < −M} ≤ (e^{−2Mr²})^{r²} = e^{−2Mr⁴}.
 *Step 3 (compactness).* Let φ be subharmonic near D̄_{4ρ}, φ ≤ B on D_{4ρ}, φ(w_0) ≥ −M, |w_0| ≤ 1 (≤ ρ). Claim: ν_φ(D_{ρ}) ≤ C_ρ(M+B) and ∫_{D_ρ}φ² ≤ C_ρ(M+B)². Put Ω = D(w_0,3ρ) ⊂ D_{4ρ}, Ω' = D(w_0,2ρ) ⊃ D_ρ, ψ = B − φ ≥ 0, K = ψ(w_0) ≤ B + M. By the Riesz decomposition ψ = ∫g(·,ζ)dν_φ(ζ) + H on Ω, where g is the Green function (g(w_0,ζ) = log(3ρ/|ζ − w_0|)) and H ≥ 0 is harmonic. So ∫g(w_0,ζ)dν_φ + H(w_0) = K. This gives ν_φ(Ω') ≤ K/log(3/2), and H ≤ 5K on Ω' by Harnack's inequality. If |ζ − w_0| ≥ 5ρ/2, then g(·,ζ) is positive and harmonic in D(w_0,5ρ/2), so g(·,ζ) ≤ 9g(w_0,ζ) on Ω'; if |ζ − w_0| ≤ 5ρ/2, then ‖g(·,ζ)‖_{L²(Ω')} ≤ C_ρ ≤ C_ρg(w_0,ζ)/log(6/5). By Minkowski's inequality ‖ψ‖_{L²(Ω')} ≤ C_ρK. This proves the claim.
 *Step 4 (h of class C²).* Suppose the events of Steps 1 and 2 hold for F and P_N; the exceptional probability is at most e^{−Mr⁴} for large r. Let S = {w ∈ D_ρ : |P_N(rw)| ≤ e^{−αr²/2}}. Off S, |T_N/P_N| ≤ e^{−αr²/2}, so |φ_F − φ_{P_N}| ≤ 2e^{−αr²/2}. On S, φ_{P_N} ≤ −α/2, and |F(rw)| ≤ 2e^{−αr²/2}, so φ_F ≤ −α/4. By Step 3, ∫_S(|φ_F| + |φ_{P_N}|) ≤ (4/α)∫_{D_ρ}(φ_F² + φ_{P_N}²) ≤ C_ρ(M+B)²/α. As n(r,h) − n_N(r,h) = (r²/2π)∫(φ_F − φ_{P_N})Δh dA, we get |n(r,h) − n_N(r,h)| ≤ r²‖Δh‖_∞(C_ρ(M+B)²/α + o(1)) as r → ∞. This is ≤ δr² for α ≥ α_1 and r ≥ r_0.
 *Step 5 (h continuous).* Take h' ∈ C_c^∞(D_ρ) with sup|h − h'| ≤ η (mollify h; supp h is a compact subset of D_ρ). On the same events |n(r,h) − n(r,h')| + |n_N(r,h) − n_N(r,h')| ≤ 2ηr²C_ρ(M+B) by Step 3. Choose η small, then apply Step 4 to h'. ∎

**Lemma 6.** For fixed α ≥ 1, c ∈ ℝ, δ > 0, with n̄_N := n_N(r,h) − (r²/π)∫h dA:
 limsup_{r→∞}r^{−4}log P{n̄_N ≥ cr²} ≤ −K_α(c − δ), liminf_{r→∞}r^{−4}log P{n̄_N > cr²} ≥ −K_α^+(c + δ).
*Proof.* P_N(√N z) is the polynomial Q_N of Theorem LDP. So n_N(r,h) = N∫h((√N/r)z)dμ_N(z). Since √N/r → √α, h is uniformly continuous and has compact support, sup_z|(N/r²)h((√N/r)z) − αh(√α z)| → 0. So r^{−2}n_N(r,h) = α∫h_α dμ_N + o(1) with a deterministic o(1). The map μ ↦ α∫h_α dμ is weakly continuous. The large deviation principle along the integers N_r → ∞, with N_r²/r⁴ → α², gives both bounds: the set {α∫h_αdμ ≥ x} is closed, {α∫h_αdμ > x} is open. ∎

## 6. Proof of Theorem 1(b), (c) and of Corollary 2

*(b)* Let 0 < c < c_*(h), and 0 < 4η < min(c, c_* − c).
 Upper bound. Let M = J_h(c) + 1. For α ≥ α_1(M, η, h), {n̄(r,h) ≥ cr²} ⊂ {n̄_N ≥ (c − η)r²} ∪ {|n(r,h) − n_N(r,h)| > ηr²}. So by Lemmas 5 and 6 limsup r^{−4}log P{n̄(r,h) ≥ cr²} ≤ −min(K_α(c − 2η), M). Let α → ∞ and use the Corollary in Section 4: the limsup is ≤ −min(J_h(c − 3η), M) = −J_h(c − 3η).
 Lower bound. Let M = J_h(c + 3η) + 2. For large α, K_α^+(c + 2η) ≤ J_h(c + 3η) + 1 by Lemma 3. By Lemma 6, P{n̄_N > (c + η)r²} ≥ exp(−(K_α^+(c + 2η) + o(1))r⁴), and by Lemma 5 the event |n − n_N| > ηr² has probability at most e^{−Mr⁴}, which is of smaller order. So liminf r^{−4}log P{n̄(r,h) > cr²} ≥ −K_α^+(c + 2η) for all large α, hence ≥ −J_h(c + 3η).
 Let η → 0. J_h is continuous at c, and {n̄ > cr²} ⊂ {n̄ ≥ cr²}. So both limits exist and equal −J_h(c). ∎

*(c)* If h ≤ 0, then n(r,h) ≤ 0, so n̄(r,h) ≤ −(r²/π)∫h dA = c_*(h)r² for every r > 0 and every realization. So P{n̄ > cr²} = 0 for c ≥ c_*(h). ∎

*Corollary 2.* {rn̄(r,h) > cr³} = {n̄(r,h) > cr²}. For c < c_*(h) use (b); the limit is −J_h(c) ∈ (−∞,0) by (a). For c ≥ c_*(h) (only possible if c_*(h) < ∞) the probability is 0 by (c), so the limit is −∞. Finally n̄(r,−h) = −n̄(r,h), so {rn̄(r,h) < −cr³} = {n̄(r,−h) > cr²}, and the first part applies to −h (also continuous, compactly supported and ≢ 0). ∎

## 7. Checks

1. *Hole constant.* For the hole in the unit disc the minimizer is u_1 of Section 2 (u_1 = 0, e log|w|, q). ∫|∇v|² = 2π(∫_0^1 s³ds + ∫_1^{√e}(s − e/s)²s ds) = 2π(e − e²/4), ∫v = 2π(e²/8 − e/4). So ℰ(u_1) = (e − e²/4) + 4(e²/8 − e/4) = e²/4. This is the constant of Nishry's theorem P{no zeros in D_r} = exp(−(e²/4 + o(1))r⁴) and confirms speed, constant and scaling at once.
2. *Translation invariance.* u ↦ u(· − a) + Re(ā ·) − ½|a|² preserves 𝒰 and ℰ, as it must for a translation invariant point process.
3. *The two inequalities > and ≥.* They can differ in the limit only where J_h jumps. For h ≤ 0 and c = c_*(h) they do differ: P{n̄ > c_*r²} = 0, while {n̄ ≥ c_*r²} = {no zeros in r{h ≠ 0}} has probability at least exp(−Cr⁴). The theorem excludes this value of c, correctly.
4. *Case h ≤ 0, 0 < c < c_*.* Nothing special happens: the proof above does not use the sign of h.
5. *Second check of Lemma 2.* Let μ be uniform on the disc of radius a < 1. Directly: s-term −½, ∬log|z−w|dμdμ = log a − ¼, so I(μ) − min I = −1 − log a + ¼ + ¾ = log(1/a). From the right side of (3.2) with α = 1: v = ½|z|² − log|z| − ½ for a < |z| < 1, v = ½|z|²(1 − a^{−2}) + log(1/a) for |z| < a, and (1/2π)∫|∇v|² + (2/π)∫_{D_1}v = [log(1/a) − ½(1 − a²)] + ½(1 − a²) = log(1/a). Equality, as it should be.
6. *Small deviations of the counting function.* For the indicator of the unit disc and the constraint ν_u(D_1) = 1 + b, b → 0, the problem becomes one-dimensional near the unit circle: minimize ∫(v'² + 4v)dx with v'' ≤ 2, v ≥ 0 and slope |b| at 0 on one side. The minimizer is (|x| − |b|/2)² for |x| < |b|/2, with value (2/3)|b|³. This is the constant in Theorem 5.2 of the survey of Ghosh and Nishry, P{n(R) = R² + bR^a} = exp(−(2|b|³/3)R^{3a−2}(1+o(1))), 4/3 < a < 2 (formally at a = 2). So the normalization of ℰ agrees with two published asymptotics.

## 8. Literature

- R. Butez, *Polynômes aléatoires, gaz de Coulomb, et matrices aléatoires*, thesis, Université Paris-Dauphine, 2017 (theses.fr 2017PSLED055), Theorems 5.2, 5.3, 5.5. Read in the original.
- S. Ghosh, A. Nishry, *Point processes, hole events, and large deviations: random complex zeros and Coulomb gases*, Constr. Approx. 48 (2018), 101–136, arXiv:1810.03268, Theorem 2.3. Read in the original.
- S. Ghosh, A. Nishry, *Gaussian complex zeros on the hole event*, arXiv:1609.00084, Section 8.5: P{|n(r,φ) − (r²/π)∫φ| ≥ λ} ≤ exp(−Cλ²/‖∇φ‖² + O(r² log² r)) for φ ∈ C²_c. This gives the order r⁴ (upper bound for the probability) for λ = cr², but no limit and no matching lower bound; conditional bounds on the hole event are Theorems 3 and 8 there, and Section 9 of A. Nishry, A. Wennman, Comm. Pure Appl. Math. 77 (2024), 1766–1849, arXiv:2009.08774 (general holes).
- A. Nishry, *Asymptotics of the hole probability for zeros of random entire functions*, Int. Math. Res. Not. IMRN 2010, arXiv:0903.4970: the hole constant e²/4 (used only as a check).
- B. Tsirelson, *Moderate deviations for random fields and random complex zeroes*, arXiv:0801.1050 and *Linear response and moderate deviations: hierarchical approach. V*, arXiv:1909.03238: moderate deviations, c log²r/r → 0, far below the scale of this file.

I found no statement of Theorem 1 or Corollary 2 in print. All the tools are in print (the large deviation principle for Weyl polynomials, the truncation of the entire function, the obstacle problem on the hole event), so the result is a natural consequence of known tools, but the limit itself, the identification of the rate function on ℂ, and the localization lemma seem to be unpublished.

*Match with the question of the sheet.* Theorem 1 and Corollary 2 settle the named item "existence and value of the limit of r^{−4}log P{±r n̄(r,h) > cr³} for fixed c", for all continuous compactly supported h ≢ 0; the value is given by a convex variational problem, not in closed form. They do not touch the regimes t ≍ r and r ≪ t ≪ r³.

## 9. The two bounds of Lemma 6 without the large deviation principle

Let α ≥ 2, N = ⌈αr²⌉, β = N/r² ∈ [α, α + r^{−2}], r → ∞. Let w_1, …, w_N be the zeros of w ↦ P_N(rw) in uniformly random order, dγ_r(x) = (r²/π)e^{−r²|x|²}dA(x) (a probability measure), S(w) = ∫∏_j|x − w_j|²dγ_r(x), U^ν(x) = ∫log|x − y|dν(y). Constants C and symbols O(·), o(1) may depend on α, h and the auxiliary parameters, but not on r.

**(9.1) Density.** (w_1,…,w_N) has the density p(w) = A∏_{i≠j}|w_i − w_j|·S(w)^{−(N+1)} on ℂ^N, A = π^{−N}r^{−N(N+1)}∏_{k=0}^N k!.
*Proof.* The coefficients a_k = ζ_k r^k/√(k!) have the joint density ∏_k(k!/(πr^{2k}))exp(−Σ|a_k|²k!/r^{2k}). As ∫x^k x̄^l dγ_r = δ_{kl}k!/r^{2k}, the exponent is −|a_N|²S(w). The map (a_N, w) ↦ (a_k) is N! to 1 with Jacobian |a_N|^{2N}∏_{i<j}|w_i − w_j|². Integrate over a_N: ∫|a|^{2N}e^{−|a|²S}dA(a) = πN!/S^{N+1}. ∎
By Stirling's formula log A = r⁴m_β + O(r² log r), m_β = ½β² log β − ¾β².

For a measure ν ≥ 0 of mass β with compact support let s(ν) = sup_x(U^ν(x) − q(x)) and I_β(ν) = 2βs(ν) − ∬log|x−y|dν(x)dν(y). If ν = μ^β, scaling gives s(ν) = ½β log β + β sup(U^μ − q), hence I_β(ν) = β²I(μ) + ½β² log β and
 I_β(ν) − m_β = β²(I(μ) − min I). (9.2)

**(9.3) Lower bound.** Let u ∈ 𝒰, L(u) > c. For every α ≥ α(u,h), liminf_{r→∞}r^{−4}log P{n̄_N > cr²} ≥ −ℰ(u).

*Proof.* Replace u by q − (q−u)∗χ_ε with small ε. This function is in 𝒰, ℰ does not increase (convexity), and L changes by |∫(h∗χ_ε − h)dν_u| → 0. So we may assume that ν_u has a bounded density m_u. Let u = q off D_R, α ≥ 2, √α > max(R,ρ) + 1. Let ν = 1_{D_√β}ν_u; its mass is β (divergence theorem), and U^ν − s(ν) = u on D_√β, = q_β off D_√β (as in Step 3 of Lemma 2). Let X_1, …, X_N be independent with density ϱ = m_u1_{D_√β}/β, 𝖯 their law on ℂ^N, δ > 0, and
 𝒢 = { |r^{−2}Σh(X_j) − ∫h dν| ≤ δ and log S(X) ≤ 2r²(s(ν) + δ) }.
*Claim: 𝖯(𝒢) → 1.* The first condition follows from Chebyshev's inequality (the mean is ∫h dν). For the second, s(ν) ≥ U^ν(0) ≥ −C. Choose T ≥ 2√(α+1) with (α+1)log(2|x|) − ½|x|² ≤ −¼|x|² + s(ν) for |x| ≥ T. Then r^{−2}Σlog|x − X_j| − q(x) ≤ −¼|x|² + s(ν) for |x| ≥ T. Let κ ∈ (0,1) be so small that ∫log⁺(κ/|x−y|)dν(y) ≤ ½πκ² sup m_u ≤ δ/4 for all x, and ℓ_κ(t) = log max(t,κ). The functions x ↦ ℓ_κ(|x − y|) are bounded for |x| ≤ T, |y| ≤ √β, and Lipschitz with constant 1/κ. Chebyshev's inequality at the points of a fixed finite net of D̄_T gives sup_{|x|≤T}|r^{−2}Σℓ_κ(|x − X_j|) − ∫ℓ_κ(|x−y|)dν(y)| ≤ δ/4 with 𝖯-probability → 1. Then for |x| ≤ T, r^{−2}Σlog|x − X_j| ≤ U^ν(x) + δ/2 ≤ s(ν) + q(x) + δ/2. Hence S(X) ≤ (r²/π)e^{2r²(s(ν)+δ/2)}(πT² + ∫e^{−r²|x|²/2}dA) ≤ e^{2r²(s(ν)+δ)} for large r.
By Jensen's inequality P{w ∈ 𝒢} ≥ ∫_𝒢 p/∏ϱ(X_j) d𝖯 ≥ 𝖯(𝒢)exp( 𝖯(𝒢)^{−1}∫_𝒢 log(p/∏ϱ(X_j)) d𝖯 ). Here ∏ϱ(X_j) ≤ C^N; log S ≤ 2r²(s(ν)+δ) on 𝒢; and since log|X_i − X_j| ≤ log(2√β),
 ∫_𝒢Σ_{i≠j}log|X_i − X_j|d𝖯 ≥ N(N−1)β^{−2}∬log|x−y|dνdν − N² log(2√β)·𝖯(𝒢^c).
So r^{−4}log P{w ∈ 𝒢} ≥ m_β + ∬log|x−y|dνdν − 2β(s(ν)+δ) − o(1) = −(I_β(ν) − m_β) − 2βδ − o(1) ≥ −ℰ(u) − 2βδ − o(1), by (9.2) and Lemma 2(ii) with β in place of α. If w ∈ 𝒢, then n̄_N ≥ (L(u) − δ)r² > cr² for small δ. Let r → ∞, then δ → 0. ∎

**(9.4) Upper bound.** Let 0 < ε < ¼, M < ∞, δ > 0, c ∈ ℝ. For all large r,
 P{n̄_N ≥ cr²} ≤ e^{−Mr⁴} + exp( −r⁴(K_β(c − δ) − 3εβ² − δ) ).

*Proof. Step 1 (few far zeros).* There is T = T(ε,M,α) such that P{#{j : |w_j| > T} ≥ εN} ≤ e^{−Mr⁴} for large r. Let G(y) = y^N P_N(r/y)√(N!)/r^N = Σ_{l=0}^N b_l y^l, b_l = ζ_{N−l}β_l, β_l² = r^{−2l}N!/(N−l)!. Then β_l² ≤ β^l, and β_l² ≥ (β/2)^l ≥ 1 for l ≤ N/2. The points 1/w_j are the zeros of G. With probability ≥ 1 − 2e^{−r⁶} we have |ζ_k| ≤ r³2^{k/2} for all k, and then G_* := max_{|y|≤1}|G| ≤ e^{Cr²}, C = C(α). Suppose that G has at least m = ⌈εN⌉ zeros in |y| < 1/T, T ≥ 2. Divide G by the Blaschke product B of m of them: |G| ≤ G_*|B| ≤ G_*(4/T)^m on |y| = 1/T. By Cauchy's inequality |b_l| ≤ T^l(4/T)^mG_*. For l ≤ m/2 this gives |ζ_{N−l}| ≤ θ := 4^mT^{−m/2}e^{Cr²}. If θ < 1, these independent events have together probability ≤ θ^{2(⌊m/2⌋+1)} ≤ θ^m = exp(−m²(½log T − log 4) + Cr²m). As εαr² ≤ m ≤ N, this is ≤ e^{−2Mr⁴} if T is large.
We take T ≥ 2√(α+1), T ≥ ρ + 1.

*Step 2 (integration).* S(w) ≥ ∏_j|x − w_j|²e^{−r²|x|²} for every x: for a polynomial Q of degree ≤ N the reproducing kernel of the polynomials in L²(γ_r) gives |Q(x)|² ≤ Σ_{k≤N}(r²|x|²)^k/k!·∫|Q|²dγ_r. So log S ≥ 2σ_∞, σ_∞(w) := sup_x(Σ_jlog|x − w_j| − r²q(x)). Also, by Jensen's inequality and ∫log|x − w|dγ_r(x) = ∫max(log|x|, log|w|)dγ_r(x) ≥ log max(|w|, c_0/r) (c_0 > 0 absolute), S ≥ ∏_j max(|w_j|, c_0/r)². Use the first bound for S^{−(N−1)} and the second for S^{−2}. As ∫_ℂ max(|w|,c_0/r)^{−4}dA = 2πr²/c_0², for every Borel set 𝒜 ⊂ ℂ^N
 P{w ∈ 𝒜} ≤ A(2πr²/c_0²)^N sup_𝒜 e^Φ, Φ(w) = Σ_{i≠j}log|w_i − w_j| − 2(N−1)σ_∞(w).

*Step 3 (comparison with I_β).* Let w have distinct entries, let m ≤ εN of the points satisfy |w_i| > T, and number them so that |w_1| ≥ … ≥ |w_m| > T ≥ |w_j| for j > m. Put σ = sup_x(Σ_{j>m}log|x − w_j| − r²q(x)). By the maximum principle in {|x| > √β} (compare with r²q_β, which has the logarithmic growth N ≥ N − m) the supremum is the supremum over |x| ≤ √β. For such x and i ≤ m, |x − w_i| ≥ |w_i|/2. So σ_∞ ≥ σ + Σ_{i≤m}log(|w_i|/2). For i ≤ m and j > i, |w_i − w_j| ≤ 2|w_i|. Therefore
 Φ ≤ Σ_{i≠j; i,j>m}log|w_i − w_j| + Σ_{i≤m}2(N−i)log(2|w_i|) − 2(N−1)σ − 2(N−1)Σ_{i≤m}log(|w_i|/2)
 ≤ Σ_{i≠j; i,j>m}log|w_i − w_j| − 2(N−1)σ − m(m−1)log T + 4mN log 2.
Let λ_{a,t} be the uniform probability measure on the circle |y − a| = t, η = r^{−4}, and ν̂ = r^{−2}Σ_{j>m}λ_{w_j,η} + r^{−2}mλ_{0,T} (mass β). Circular means of log|x − ·| are ≥ its value at the centre, the energy of λ_{a,η} is log η, and ∫log|x−y|dλ_{0,T}(y) = max(log|x|, log T). Hence
 r⁴∬log|x−y|dν̂dν̂ ≥ Σ_{i≠j; i,j>m}log|w_i − w_j| − N log(1/η) + 2m(N−m)log T + m² log T.
Again the supremum in s(ν̂) is attained on |x| ≤ √β, where Σ_{j>m}∫log|x−y|dλ_{w_j,η}(y) is the mean of Σ_{j>m}log|x' − w_j| ≤ σ + r²q(x') over |x' − x| = η; so r²s(ν̂) ≤ σ + m log T + O(r²η). Together
 r⁴I_β(ν̂) ≤ 2Nσ − Σ_{i≠j; i,j>m}log|w_i − w_j| + m² log T + O(r² log r).
Since σ ≤ N log(2T) = O(r²) and m log T = O(r²), we get Φ ≤ −r⁴I_β(ν̂) + 4εN² log 2 + O(r² log r).
If n̄_N ≥ cr², then ∫h dν̂ − (1/π)∫h dA ≥ c − βω_h(η) ≥ c − δ for large r (points outside D_ρ and the circle |y| = T do not matter). By (9.2), I_β(ν̂) ≥ m_β + K_β(c − δ). With Step 2, 4 log 2 < 3 and log A = r⁴m_β + O(r² log r), the probability that n̄_N ≥ cr² and #{|w_j| > T} ≤ εN is at most exp(−r⁴(K_β(c − δ) − 3εβ²) + O(r² log r)). With Step 1 this proves (9.4). ∎

**Use in Section 6.** Lower bound: choose u ∈ 𝒰 with L(u) ≥ c + 2η, ℰ(u) ≤ J_h(c + 2η) + η, M > ℰ(u), α ≥ max(α(u,h), α_1(M,η,h)). Then P{n̄(r,h) > cr²} ≥ P{n̄_N > (c+η)r²} − e^{−Mr⁴}, and (9.3) gives liminf ≥ −J_h(c + 2η) − η. Upper bound: let E = J_h(c) + 1. Lemma 4 holds for all values ≥ α_0(E,η,h) of its parameter, in particular for β ≥ α; so K_β(c − 2η) ≥ min(E, J_h(c − 3η)) = J_h(c − 3η). Use (9.4) with c − η, δ ≤ η in place of c, δ, and let r → ∞, then ε → 0, δ → 0. Then η → 0 as before.

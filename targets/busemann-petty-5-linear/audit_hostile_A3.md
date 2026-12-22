Curated by Paata Ivanisvili

# Hostile audit A3 — `targets/busemann-petty-5-linear/constructor_A3.md` (problem N112, dimensions 5, 7, 8)

**Status: first version, 15:10 PT, 22 December 2026.**
**Audited version:** md5 `24c481799e82734fc66de18c7af5d82f`, equal to `MAIN_READY_A3.txt`; the md5 values of all programs, certificates and outputs listed there were checked as well. Part A2 (Sections 1–4 are used here) was audited before: `audit_hostile_A2.md`.
**Not read:** any `blind_*` file, `targets/volume-product-global/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1′** (n = 5, 7, 8: every solution is an ellipsoid; computer-assisted) | **VALID.** The hand-written part has no gap; all certificates and the covering are confirmed by independent programs |
| **Lemma 1** (every convex body with 0 in the interior, n ≥ 2) | **VALID** |
| **Proposition 2** (certificates with (S), (P) exclude solutions) | **VALID** for every n ≥ 3 |
| **Proposition 3** (certificates with (S), (P″) leave only the ball) | **VALID** for every n ≥ 3 |

Fixes: text only (Section 6).

## 2. The hand-written part

**Lemma 1.** F = ρ^aD^k is Lipschitz, because ρ and h are Lipschitz and bounded below, and k ≥ 1. F ≥ 0, because ρ ≤ h. With φ = log ρ, ψ = log h: 1−D = e^{φ−ψ}, so ∇D = (1−D)(∇ψ−∇φ), and ∇(1/ρ) = −ρ^{−1}∇φ. Hence −⟨∇F,∇(1/ρ)⟩ = ρ^{a−1}[aD^ky+kD^{k−1}(1−D)(s−y)]. All signs are right. For k = 1 the factor D^{k−1} is 1, also where D = 0. Symmetry and smoothness of K are not used. The ball with disjoint caps cut off is an equality case for all a, k (F vanishes outside of the caps), which is a good test of the constants (Section 4).

**(2).** X = h(v+∇ψ) ∈ K ⊂ RB, so h²(1+z) ≤ R². Correct.

**Proposition 2.** θ(s−D) ≥ 0 and θ₂(B²−z) ≥ 0 are added; then (K_s+θ)s ≤ y(K_s+θ)²/(4(Zb²+θ₂))+(Zb²+θ₂)z. The upper bound is affine in y ∈ [0,A²], and (P) is the condition at both ends. θ and θ₂ may depend on the point. EΨ ≥ 0 needs w_j ≥ 0, which the program checks. Correct.

**(P″) and Proposition 3.** In N: no term with k_j is active (t_j ≤ 1−δ). The first condition removes y, the second one gives Φ−θD ≤ Φ|_{D=0} with equality only for D = 0. The terms with w_j vanish at D = 0, because k_j′ ≥ 1. Φ|_{D=0} and its gradient vanish at ρ = c = 1, because μ₁(1) = μ₂(1) = 0 and κ_j = 0; N is convex and contains this point, so the Hessian condition gives Φ|_{D=0} < 0 elsewhere. For c > 1 there is no solution, for c = 1 only the ball. One constant θ for the whole box is enough. Correct.

**4.1, the tail.** For even l > L: 0 < 1/λ_l ≤ 1/λ_L, |ν_l| ≤ |ν_L|, 0 ≤ ν_l² ≤ ν_L², because |ν_{l+2}/ν_l| = (l+1)/(l+n−1) < 1 for n ≥ 3. The products ν_l/λ_l and ν_l²/λ_l lie in the products of the intervals. Elimination in interval arithmetic with positive pivots proves positive definiteness of every symmetric matrix in the interval matrix. So the replacement is legitimate, and boundedness of λ_l|ν_l| is not needed any more. The interval matrix contains T¹ itself, so T¹ is positive definite, as the text says.

**What A3 takes from A2.** Sections 1–4 of A2 hold for all n ≥ 3; nothing there uses n = 6.

## 3. The computer part

@@TABLE@@

## 4. Floating-point tests of the hand-written part (evidence only)

@@TESTS@@

## 5. Remarks

1. *Section 5, remark 1* ("this works for every n ≥ 3 if [r,R] is short") has no proof in the text. I checked the infinitesimal version, and it is true. Write q₀ = ġᵀT⁰ġ, t = ġᵀT¹ġ, σ̃ = σᵀġ, κ̃ = τᵀġ at ρ = 1. With one term k′ = 1 of weight w and m_l = (n−1)ν_l one needs, to second order at the ball,
   q₀−2σ̃+η < 0, (nw−2κ̃)₊² ≤ 4Z(w−t), and q₀+λ_lt+2m_l(σ̃+λ_lκ̃)+m_l²(η−Zλ_l) > 0 for even l ≥ 4.
   The choice q₀ = σ̃ = 1, η = 0.9, κ̃ = nw/2, t = w/2, Z = w² with a small w satisfies all three, because (n−1)|ν₆| = 15/((n+1)(n+3)) ≤ 0.625 < 1.
2. The statements about n = 4 are numerical evidence and are labelled so.

## 6. Fixes (text only)

(to be completed)

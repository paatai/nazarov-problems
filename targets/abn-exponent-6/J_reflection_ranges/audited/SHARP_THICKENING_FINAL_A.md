Curated by Paata Ivanisvili

# N131: a sharp flux inequality and the thickening of the heavy part of a set (fourth round, constructor A)

**Status.** 30 December 2026, version 2 (Theorems 1, 2 unchanged; (3.1) now for 0 < γ ≤ 2 only, after an internal reading, reading_SHARP_THICKENING.md). Complete proofs, elementary potential theory, no computer. This file is independent of THICKENING_FINAL_A.md (frozen for the audit, constant K_0 = 3.711: |𝒩| ≤ K_0δ|T|/(v−K_0δ)); Theorem 2 below is the same statement with ½ in the place of K_0, which is nearly optimal, by means of a new sharp inequality (Theorem 1).

## 0. Setting
T is a finite union of disjoint bounded closed intervals of positive length, u = u_T its Martin function: continuous in ℂ, u = 0 on ℝ∖int T, positive and harmonic in ℂ∖(ℝ∖int T), u(z) = |Im z|+o(1) at ∞, u(z̄) = u(z). Known facts: u ≥ |Im z|; u is subharmonic in ℂ and concave on every component of T; ∂_yu(x+i0) = 0 on int T; X_T(x) := ∂_yu(x+i0) = 1+(1/π)∫_Tu(y)(x−y)^{−2}dy > 1 on ℝ∖T; ∫_{ℝ∖T}(X_T−1)dx = |T|.

    10|## 1. The flux inequality
**Theorem 1.** *Let p ∈ int T, δ > 0, W = (p−δ,p), E = W∖T, m = |E| > 0, s = |W∩T| = δ−m. Then*
 (1.1) **u_T(p) ≤ (s/m)^{1/2}·∫_EX_T dx**, *hence* (1.2) **m·u_T(p) ≤ (ms)^{1/2}∫_EX_T dx ≤ (δ/2)∫_EX_T dx.**
*The same holds for W = (p,p+δ). The constant 1 in (1.1) is optimal (T = [0,L], p = s, W = (−m,s), L → ∞).*

*Proof.* **1.1. The comparison function.** Let K_1 = (−∞,p−δ]∪Ē, D = ℂ∖K_1; p ∈ D. Let M be the positive harmonic function in D with M = 0 on K_1 and M(z)/Re z^{1/2} → 1 at ∞ (Martin function of D at ∞), J_M = ∫_E∂_yM(x+i0)dx. On ℍ = {Im z > 0} let f = M+iN be holomorphic with N = 0 on (max Ē,∞) [∂_yM = 0 on ℝ∖K_1 by symmetry, so N is constant on the components of ℝ∖K_1]. On int K_1 ∂_xN = −∂_yM < 0. So N ≥ 0 on ℝ, N(p−δ) = J_M, and Im f² = 2MN ≥ 0 on ℝ; it vanishes off the set L of the components of W∖Ē on the left of max Ē (on K_1 M = 0, on (max Ē,∞) N = 0). For large |x| f² is real, so f² extends holomorphically to a neighbourhood of ∞ in ℂ∖{0}∪{∞}, with a simple pole: f²(z) = z+c_0+O(1/z). So f²−z is bounded in ℍ, and with ρ = 2MN|_L ≥ 0
  f²(z) = z+c_0+(1/π)∫_Lρ(t)(t−z)^{−1}dt. [ρ is continuous and O(distance^{1/2}) at the end points of L, so all integrals below converge.]
    20|At p f² = M(p)²; at p−δ f² = −J_M² (limit from the left). Subtract:
  (1.3) M(p)²+J_M² = δ−(1/π)∫_Lρ(t)[(p−t)^{−1}+(t−p+δ)^{−1}]dt ≤ δ.
On E f² = −N², so −(N²)′ = 1+(1/π)∫_Lρ(t)(t−x)^{−2}dt ≥ 1; N is constant between the components of E. Hence
  (1.4) J_M² = N(p−δ)² ≥ m, and by (1.3) M(p)² ≤ δ−m = s.
**1.2. Comparison.** *Claim: u(p) ≤ κM(p), κ := J/J_M, J := ∫_EX_T dx.* With (1.4) this gives (1.1).
Suppose that w := u−κM is > 0 at p. w is continuous in ℂ, w(z̄) = w(z), w = 0 on Ē, w = u ≥ 0 on (−∞,p−δ], w is subharmonic in D and harmonic in D∖[p,∞) [the only points of ℝ∖int T in D are in (p,∞)], and ∫_E∂_yw(x+i0)dx = 0.
(i) Let U ∋ p be the component of {z ∈ D : w > 0}. By the maximum principle U is unbounded, or its closure contains a point x_1 ≤ p−δ with w(x_1) > 0. So there is a curve Γ in {w > 0}, which we may take in the closed upper half-plane (reflection), from p to such a point x_1 (≤ p−δ), or from p to points of arbitrarily large modulus.
(ii) As ∂_yw has mean 0 over E, there is x_2 ∈ E with ∂_yw(x_2+i0) < 0, or ∂_yw = 0 on E. In the second case w ≡ 0 near E (w = ∂_yw = 0 on an interval), so w ≡ 0 in the connected set D∖[p,∞), a contradiction to w(p) > 0 (continuity). In the first case let V be the component of {z ∈ D : w < 0} that has points x_2+iε, ε small. V does not meet Γ∪Γ̄. V does not meet (p,∞): otherwise there would be a curve σ in {w < 0}, in the closed upper half-plane, from x_2 to a point of (p,∞), and it would meet Γ (in the second case: a Γ that ends at a modulus > max_σ|z|), because x_1 ≤ p−δ < x_2 < p. So w is harmonic in V, w < 0 in V, w = 0 on ∂V [on K_1 w ≥ 0].
    30|If V is bounded, this is impossible. Let V be unbounded. In V |Im z| ≤ u < κM ≤ C(1+|z|)^{1/2}, so for |z| ≥ R, z ∈ V, we have Re z² ≥ ½|z|², and −w ≤ κM ≤ C(1+|z|)^{1/2}. For ε > 0 the maximum principle in V∩{|z| > R} for −w−ε Re z² gives −w ≤ max_{|z|=R}κM+ε Re z²; ε → 0: −w is bounded in V. A bounded harmonic function in V with boundary values 0 at all finite boundary points is 0 (∂V contains intervals or curves). A contradiction. ∎
[(1.2): (ms)^{1/2} ≤ ½(m+s). Optimality: for T = [0,L] u(s) = (s(L−s))^{1/2}, X_T(−d) = (L/2+d)(d(L+d))^{−1/2}, ∫_0^mX_T(−d)dd = (m(L+m))^{1/2}.]

## 2. Thickening
**Theorem 2.** *Let v > 0, P = {x ∈ T : u_T(x) ≥ v}, δ > 0, 𝒩 = (P+[−δ,δ])∖T. Then*
 (2.1) v|𝒩| ≤ (δ/2)∫_𝒩X_T dx ≤ (δ/2)(|𝒩|+|T|), *so* **|P+[−δ,δ]| ≤ |T|+|𝒩| ≤ |T|·2v/(2v−δ) if δ < 2v.**
*Proof.* P is a finite union of intervals [a_1,b_1],…,[a_k,b_k] (concavity), a_i, b_i ∈ int T, because v > 0. Let D_i = a_{i+1}−b_i. The part of P+[−δ,δ] between b_i and a_{i+1} consists of (b_i,b_i+δ_i) and (a_{i+1}−δ_i,a_{i+1}), δ_i = min{δ,D_i/2}, up to end points; outside of the hull of P there are the windows (a_1−δ,a_1), (b_k,b_k+δ). All these windows W are disjoint, have lengths ≤ δ and one end point p ∈ P, and 𝒩 is the union of the sets W∖T, up to a finite set. Theorem 1 gives v|W∖T| ≤ u_T(p)|W∖T| ≤ (δ/2)∫_{W∖T}X_T dx. Sum up; ∫_𝒩X_T = |𝒩|+∫_𝒩(X_T−1) ≤ |𝒩|+|T|. ∎
    40|No condition on the number, the lengths and the gaps of the components of T. Without the restriction to P the statement is false: n short components at distances ≥ 2δ have |T+[−δ,δ]| ≥ 2nδ.
*Constant.* For a comb (many long intervals of period a, gaps 2ωδ, P reaching up to the distance (1−ω)δ from the gaps; first the number of periods → ∞) |𝒩|v/(δ|T|) → (2/π)ω arccosh(1/ω), δ/a → 0, with the maximum .42 (ω = .55). So 1/2 cannot be replaced by a number < .42.

## 3. Consequence for the removal of a part of S (Theorem 2 of ANY_PARTNER)
In the notation of that theorem (|T| = 1, S = S_0∪C_1∪…∪C_n, a_0 = A*_+(S_0), H ≥ |hull S|, γ = Σγ_i the type of the multiplier, ψ its height function) use T′ := P = {u_T ≥ v}. The removal of {u_T < v} costs Hv, the thickening of T′ by γ/2 on both sides costs a_0((v/(v−γ/4))−1). With v = γ/4+½(a_0γ/H)^{1/2}:
 (3.1) **A_x(S,T) ≤ |T|·[a_0+(a_0Hγ)^{1/2}+¼Hγ+E^{S_0}_xψ(X_τ)−γu_{S_0}(x)], x ∈ S_0, for EVERY finite union T and every γ ∈ (0,2]**, *uniformly on compact subsets of int S_0*
[If |P| = 0, no multiplier is used, and A_x(S,T) ≤ Hv; the right side of (3.1) minus Hv is a_0+½(a_0Hγ)^{1/2}+E^{S_0}_xψ−γu_{S_0}(x) ≥ a_0(1−γ+(γ/2)^{1/2}) ≥ 0 for γ ≤ 2, because u_{S_0} ≤ a_0 and H ≥ |hull S_0| ≥ 2a_0. For γ > 8 (3.1) may be false. Single points of P are dropped.] In a_0 only the sets T′+[−γ/2,γ/2] enter; they have at most as many components as T. So in an induction on the number of components a_0 = ½|S_0| may be used without knowing that S_0 is good for all partners.

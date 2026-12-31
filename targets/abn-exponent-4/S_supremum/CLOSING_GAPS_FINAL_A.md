Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/CLOSING_GAPS_FINAL_A.md` (md5 e1208ae17b4350ad155d65e8ca46648e). The additions of the hostile audit A5 are carried out and marked [FIX A5-...]. No statement is changed. weighted_reflection.md and limit_theorem.md are in `../R_reflection/`. See `../AUDIT.md`.

# N131: closing gaps increases the Martin function; the reflection theorem with filling (two self-contained lemmas, constructor A)

**Status.** Complete proofs, no computer. Lemma G uses only elementary facts about the Poisson kernel. Lemma E uses Theorem W and Corollary W2 of weighted_reflection.md (hence limit_theorem.md).

**Definitions.** T is a finite union of bounded closed intervals. u_T: continuous on ℂ, harmonic in ℂ∖(ℝ∖int T), u_T = 0 on ℝ∖int T, u_T > 0 on int T, u_T(z) = |Im z|+O(1) (|z| → ∞). m(T) = max_ℝu_T. k_h(x) = h/(π(x²+h²)). Λ = |d/dx|, Λf = −(d/dh)(k_h∗f)|_{h=0}.
*Known facts.* (1) u_T(x+iy) = |y|+(k_{|y|}∗u_T)(x). (2) Λu_T = 1 on int T; on ℝ∖T Λu_T(x) = −(1/π)∫_Tu_T(y)(x−y)^{−2}dy < 0; Λu_T is integrable near the end points (it is O(|x−e|^{−1/2})) and O(x^{−2}) at ∞. [(2) follows from (1), because u_T(x+iy) is harmonic across int T and even in y.] (3) For T_r = T+[−r,r] u_{T_r} → u_T uniformly as r → 0. [FIX A5-C2: u_{T_r}−u_T is the bounded harmonic extension of u_{T_r} from ℝ∖T; so it is at most the maximum of u_{T_r} on T_r∖T, and this is ≤ Cr^{1/2}.]

## 1. Lemma G (closing gaps)

Let T = I_1∪…∪I_m, I_1 < … < I_m, and 0 = s_1 ≤ s_2 ≤ … ≤ s_m such that the intervals I_i−s_i still have the same order and disjoint interiors (they may touch). Let T″ = ∪(I_i−s_i) (touching intervals are united) and φ(x) = x−s_i for x ∈ I_i. So T″ arises from T by shortening or closing gaps, |T″| = |T|.

**Lemma G.** u_T(x) ≤ u_{T″}(φ(x)) for all x ∈ T. In particular m(T) ≤ m(T″).

*Proof.* For a finite union G and h > 0 let U_h^G(x) = hΣ_{n≥0}∫_{G^n}k_h(x−x_1)k_h(x_1−x_2)…k_h(x_{n−1}−x_n)dx_1…dx_n for x ∈ G. The series converges, since ∫_Gk_h(x−y)dy ≤ q < 1 for x ∈ G; and U = U_h^G is the only bounded function on G with U−K_hU = h, where K_hf(x) = ∫_Gk_h(x−y)f(y)dy.
*Step 1: U_h^G → u_G uniformly on G as h → 0.* (a) As Λu_G ≤ 1 on ℝ, for x ∈ G
  u_G(x)−K_hu_G(x) = u_G(x)−(k_h∗u_G)(x) = ∫_0^h(k_s∗Λu_G)(x)ds ≤ h.
So f = U_h^G−u_G satisfies f−K_hf ≥ 0 on G, hence f = Σ_nK_h^n(f−K_hf) ≥ 0. (b) Let r > 0 and v = u_{G_r}. For x ∈ G we have Λv = 1 on (x−r,x+r), and by (2) (k_s∗Λv)(x) ≥ 1−ε_r(s) with ε_r(s) → 0 for s → 0, uniformly in x ∈ G. So v(x)−(k_h∗v)(x) ≥ h(1−ε), ε = sup_{s≤h}ε_r(s), and since v ≥ 0, v−K_hv ≥ v−k_h∗v ≥ h(1−ε) on G. As in (a), v ≥ (1−ε)U_h^G on G. Thus u_G ≤ U_h^G ≤ (1−ε)^{−1}u_{G_r} on G. Let h → 0 and then r → 0, and use (3).
*Step 2.* φ : T → T″ is bijective up to finitely many points and preserves the Lebesgue measure. If x ∈ I_i, y ∈ I_j, i < j, then 0 ≤ φ(y)−φ(x) = (y−x)−(s_j−s_i) ≤ y−x. So |φ(x)−φ(y)| ≤ |x−y| on T×T, and k_h(x−y) ≤ k_h(φ(x)−φ(y)), because k_h(x) decreases in |x|. Substituting y_i = φ(x_i) in every term of the series we get U_h^T(x) ≤ U_h^{T″}(φ(x)). Let h → 0. ∎

**Corollary G1.** (a) m(T) ≤ |T|/2 (close all gaps). (b) Let g be the length of one gap of T and m_L, m_R the measures of the parts of T on its two sides. Then m(T) ≤ m([0,m_L]∪[m_L+g,m_L+g+m_R]). (c) The same for every selection of gaps: if all other gaps are closed, m does not decrease. So for |T| = 1 d(T) = 1−2m(T) is at least the maximum, over all selections of gaps, of the values d for the sets with only these gaps.

## 2. Lemma E (reflection with filling)

Notation of weighted_reflection.md: for a finite union S with a component [a,b], l = b−a, let e_R, e_L be the reaches of S beyond b and below a, g_R, g_L the distances from [a,b] to the next components on the right and on the left;
 (W1) e_R+½e_L ≤ ½l, e_L+½e_R ≤ ½l; (W2) 3e_R ≤ l+2g_R if e_R > 0, 3e_L ≤ l+2g_L if e_L > 0.
T, T′ are finite unions of measure 1; T is *good* if A(T,T′) ≤ ½ for all T′. Universal bounds β_i of T: A_y(T,T′) ≤ β_i for all T′, y ∈ K_i.

**Lemma E.** (a) If there is a finite union S′ ⊃ T that satisfies (W1), (W2) for one of its components, then A(T,T′) ≤ m(S′) for every T′. So T is good if m(S′) ≤ ½.
(b) Let T = T_0∪K with a union K of components K_i of T, let S′ ⊃ T_0 satisfy (W1), (W2) for its component [a,b], let S′ not meet K, and let e_* be the larger one of the reaches of S′. Let L : [0,∞) → [0,∞) be a nonincreasing step function with bounded support, constant on [0,e_*], L ≥ β_i at all distances ≤ max_{K_i}dist(·,[a,b]) (at a jump L takes the larger value [FIX A5-C1]). If β_i ≤ ½ for all i and
  max_{x∈[a,b]}[u_{S′}(x)+E_xL(dist(X_τ,[a,b]))] ≤ ½, exit from [a,b],
then T is good.
(c) (Enlarging the long component.) Let [a,b] be a component of T with reaches e_R, e_L and first gaps g_R, g_L of T, and S′ = T∪[a−ζ,b+η], 0 ≤ η < g_R, 0 ≤ ζ < g_L (η ≥ 0, resp. ζ ≥ 0, arbitrary if there is no component on this side). S′ satisfies (W1), (W2) for [a−ζ,b+η], if and only if
  (3/2)η+ζ ≥ e_R+½e_L−½l, η+(3/2)ζ ≥ e_L+½e_R−½l, 2η+ζ ≥ 3e_R−l−2g_R, η+2ζ ≥ 3e_L−l−2g_L
(the first two with (e_R−η)^+ = 0 or (e_L−ζ)^+ = 0 changed in the obvious way if there is no component on one side; the third only if e_R > 0, the fourth only if e_L > 0).
*Proof.* (a) Let F ∈ PW_{tT′}, ∫_{ℝ∖T}|F|² ≤ 1. Then ∫_{ℝ∖S′}|F|² ≤ 1, and Theorem W with ℓ = 0 gives sup|F| ≤ exp(πt(m(S′)+o(1))). (b) ∫_{ℝ∖(S′∪K)}|F|² ≤ 1 and |F| ≤ Ce^{πt(β_i+ε)} on K_i by the definition of β_i. The proof of Corollary W2 uses only these two facts and (W1), (W2) for the set in the place of T_0; so it applies with S′. On K |F| ≤ Ce^{πt(½+ε)} by β_i ≤ ½. [FIX A5, what the proof of (b) gives: without any upper bound on the β_i and on L, A_x(T,T′) ≤ max_{y∈[a,b]}[u_{S′}(y)+E_yL(dist(X_τ,[a,b]))] for x ∈ T_0 and all T′ with |T′| = 1. The measure of T is not used. In this form (b) is used in SUP_ARGUMENT_FINAL_A.md.] (c) The new quantities are l+η+ζ, e_R−η, e_L−ζ, g_R−η, g_L−ζ; insert them in (W1), (W2). ∎
*Remarks.* (1) S′ may also contain filled gaps next to [a,b] (then [a,b] is replaced by the hull of some consecutive components of T). (2) m(S′) ≤ ½ means that the added length is at most |S′|−2m(S′), the defect of S′; by Corollary G1 the defect can be estimated from below with few parameters.

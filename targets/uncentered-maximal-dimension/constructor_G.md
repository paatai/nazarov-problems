# Constructor G (seventh pass) — uncentered-maximal-dimension (N029): cubes, fixed λ ∈ (0,1), large p

Status: seventh pass, written 2026-12-11 01:31–03:00 UTC. Unaudited; every proof below is single-pass.

## 0. Summary

Target: K = [−1,1]ⁿ (axis-parallel cubes), fixed λ ∈ (0,1), p > 1. Is inf_n ε*_cube(n,p,λ) > 0, where
(1+ε*)^p = c_cube(n,p,λ) = inf_f ‖M_λf‖_p^p/‖f‖_p^p? **Not settled.** No counterexample was found, and all evidence points to
"yes", with ε* ≍ ((1+λ)/2)^p/p. Notation: σ = 1/(2+λ), α = (1+λ)σ, β = (1−λ)σ, n₀(λ) = ⌈2(2+λ)/λ⌉.

1. [proved] **Proposition G1.** Constructor F's missing lemma (ML_p), ∫t^{p−2}Ψ ≤ (γ/2)J + C(X−1)‖f‖_p^p for all n and f, is
   *equivalent* to inf_n c_cube(n,p,λ) > 1. So it is a reformulation, not a smaller lemma.
2. [proved] **Face-local reduction (Lemma G2, Corollary G3).** For f = φ(‖x‖_∞) with φ non-increasing,
   ‖M_λf‖_p^p − ‖f‖_p^p ≥ e^{−1}2ⁿΓ_n(ψ). Here ψ(y) = φ(e^{y/n}) and Γ_n is the gain of a one-dimensional, translation-invariant
   averaging operator on (ℝ, e^y dy) with window [y − α_n, y + β_n] → [y − α, y + β] (the "flat-face model").
3. [proved] **Dimension-free gains for a class of radial functions, every p > 1, beyond p_F(λ).**
   - Theorem G5: if ψ is convex, ‖M_λf‖_p^p ≥ (1 + e^{−1}(e^{λσ/2} − 1))‖f‖_p^p for all n ≥ n₀(λ) and all p; the bound does not
     depend on p.
   - Theorem G6 and Corollary G7: if t ↦ φ(e^t) is convex up to a cut-off and then φ = 0 (the class 𝒞, which contains all cube
     indicators and truncated power laws ‖x‖_∞^{−n/q}1_{‖x‖_∞≤R}), the gain is ≥ e^{−1}c₆ with c₆ ≍_λ ((1+λ)/2)^p/p, for all
     n ≥ n₀(λ). This is the correct order in p on 𝒞 (upper bound: F5, single-pass). With IJN Theorem 1 for n < n₀:
     inf_n > 0 on 𝒞 [conditional only on IJN Theorem 1 as used in Theorem F4].
   - Theorem G6′: the same holds, with the same order, for profiles with finitely many drops of ratio ≤ θ₀ < (1+λ)/2 at
     radii separated by factors ≥ e^{(2+τ)/n}, convex in log ρ between the drops.
   - Theorem G12 (every n ≥ 1, no IJN): f = Σ_k b_k1_{r_kQ}, b_k > 0, r_{k+1}/r_k ≥ e^{2/((2+λ)n)}. Then
     ‖M_λf‖_p^p ≥ (1 + e^{−1}((1+λ)/(2+λ))((1+λ)/2)^p/(p+1))‖f‖_p^p, for every p ≥ 1, any number of steps and any step heights.
     The key inequality is (x + r − xr)^p + (xr)^p ≥ x^p + r^p (Karamata).
4. [numerical] **Lemma R** (the flat-face inequality for *all* non-increasing ψ, which would cover all ℓ^∞-radial
   non-increasing f) holds numerically at n = ∞. The infimum is ≈ 0.2–0.5 × ((1+λ)/2)^p/p for λ ∈ {1/3, 1/2}, p ≤ 32, and the
   minimisers are "rounded edges". Smallest missing lemma for the radial class: Lemma R. It suffices to prove it for finite
   staircases [proved reduction, §3], and staircases whose jumps are ≥ 2σ apart are done (G12). So what is missing is
   staircases with jumps closer than 2σ in y = n log ρ.
5. [proved] **No single-level (ML).** Proposition G9: for every a, C, some f and t have Ψ(t) > aΦ(t) + CtD(t) (the flat top of
   1_Q). So any proof must move cost from a level t to new measure at lower levels.
6. **Smallest missing lemma for general f: Lemma L** (two-level landing): Ψ(t) ≤ (γ/2)Φ(t) + C_L∫_{κt}^tD(u)du with κ, C_L
   depending only on λ. [proved] It implies the target for *every* p, with ε* ≳ κ^p (Proposition G10). [proved] It holds for
   cube indicators with κ = (1+λ)/4 (Proposition G11). [open] In general.
7. [failed] Per-point absorption, zeroth-order level-set bounds, linearisation at edges, and level selection as in the paper's
   Lemma levels (§4).

## 1. (ML_p) is a reformulation of the target [proved]

Notation of constructor F §5 / paper Problem prob:MLp: f ∈ C_c^+, G = M_λf, X = ‖G‖_p^p/‖f‖_p^p, J = ‖f‖_p^p/(p(p−1)),
B(t) = Ψ(t) = ∫_{Z_t}(t − f)_+ρ_t, and (paper eq:onelevel with Corollary out(a), both verified) B(t) ≤ t·Out_λ(U_t) ≤ ω t|U_t|
with ω = ω(λ) ≤ 3(1−λ), so
∫₀^∞t^{p−2}B(t)dt ≤ ω‖G‖_p^p/p = (ω/p)X‖f‖_p^p.

**Proposition G1 [proved].** Fix λ ∈ (0,1), p > 1. The following are equivalent:
(i) there is C < ∞ with ∫t^{p−2}B(t)dt ≤ (γ_n(λ)/2)J + C(X − 1)‖f‖_p^p for all n and all f ∈ C_c^+, f ≠ 0 (that is, (ML_p));
(ii) η := inf_n (c_cube(n,p,λ) − 1) > 0.

*Proof.* (i) ⟹ (ii) is constructor F's computation (paper, after Problem prob:MLp; verified there): integrating the one-level
inequality γΦ(t) ≤ A|U_t|^{1/2}I(t)^{1/2} + B(t) against t^{p−2} gives γJ ≤ (A_K/p)‖f‖_p^p√(X(X−1)) + ∫t^{p−2}B, and with (i)
X − 1 ≥ min{1, γ²/(32A₀²(p−1)²), γ/(4Cp(p−1))}, with γ > λ/(1+λ) and A_K ≤ A₀ (Bourgain). Explicitly: (i) gives
(γ/2)J ≤ (A₀/p)‖f‖_p^p√(X(X−1)) + C(X−1)‖f‖_p^p. If X < 2, then √(X(X−1)) ≤ √2·√(X−1), and one of the two terms on the
right is ≥ γJ/4 = γ‖f‖_p^p/(4p(p−1)). Lemma density passes from C_c^+ to L^p.
(ii) ⟹ (i): for every n and f, X − 1 ≥ η, hence X = 1 + (X − 1) ≤ (X − 1)(1 + 1/η), and
∫t^{p−2}B ≤ (ω/p)X‖f‖_p^p ≤ (ω(1+η)/(pη))(X − 1)‖f‖_p^p; so (i) holds with C = ω(1+η)/(pη), even without the term (γ/2)J. ∎

Consequence: a genuinely smaller missing lemma has to say something about the geometry (where the outside transport lands,
or the structure of near-extremizers), not only about the integrated outside cost.

## 2. ℓ^∞-radial functions: the flat-face model [proved]

Throughout K = Q = [−1,1]ⁿ, ‖·‖ = ‖·‖_∞, λ ∈ (0,1], and f(x) = φ(‖x‖_∞) with φ : (0,∞) → [0,∞) non-increasing and f ∈ L^p.

**Lemma G2 (face-local cubes) [proved].** Let x ∈ ℝⁿ have a unique coordinate of maximal modulus, say x₁ = ρ = ‖x‖_∞ > max_{j≥2}|x_j|,
and let r = ρ − max_{j≥2}|x_j| (r = ρ if n = 1). Then for 0 < s ≤ r/(2+λ),
  M_λf(x) ≥ A_sφ(ρ) := (2s)^{−1}∫_{ρ−(1+λ)s}^{ρ+(1−λ)s} φ(u) du.
*Proof.* Let S = c + sQ with c = x − λse₁. Then x − c = λse₁ ∈ λsQ, so x ∈ λS. For y ∈ S: y₁ ∈ [ρ − (1+λ)s, ρ + (1−λ)s]
and y₁ ≥ ρ − (1+λ)s > 0 because (1+λ)s < r ≤ ρ; for j ≥ 2, |y_j| ≤ |x_j| + s ≤ ρ − r + s ≤ ρ − (1+λ)s ≤ y₁, using
r ≥ (2+λ)s. So ‖y‖_∞ = y₁ and f(y) = φ(y₁) on S, and by Fubini ⟨f⟩_S = A_sφ(ρ). ∎

**Corollary G3 (reduction) [proved].** Let n ≥ 1, s_n(ρ) = ρ/((2+λ)n). Then
  ‖M_λf‖_p^p − ‖f‖_p^p ≥ e^{−1}·n2ⁿ∫₀^∞ [max{φ(ρ), A_{s_n(ρ)}φ(ρ)}^p − φ(ρ)^p] ρ^{n−1}dρ,   ‖f‖_p^p = n2ⁿ∫₀^∞φ^pρ^{n−1}dρ.
*Proof.* M_λf ≥ f a.e. (Lebesgue differentiation; the cubes x + sQ are admissible at x). Polar coordinates for the cube
(paper eq:polar with K = Q; the cone measure σ of Q is the normalized surface measure, all facets being at distance 1 from 0):
∫h = n2ⁿ∫₀^∞∫_{∂Q}h(ρθ)dσ(θ)ρ^{n−1}dρ. Under σ the facet is uniform and, on the facet {θ₁ = 1}, θ₂,…,θ_n are i.i.d. uniform
on (−1,1); so W := 1 − max_{j≥2}|θ_j| = r/ρ satisfies P(W ≥ 1/n) = (1 − 1/n)^{n−1} ≥ e^{−1} (W ≡ 1 if n = 1), independently
of ρ. On {W ≥ 1/n}, r ≥ ρ/n = (2+λ)s_n(ρ), so Lemma G2 gives M_λf ≥ A_{s_n}φ(ρ); everywhere (M_λf)^p − f^p ≥ 0. ∎

**The flat-face model.** Put y = n log ρ, ψ(y) = φ(e^{y/n}). Then ρ^{n−1}dρ = n^{−1}e^ydy, and the window
[ρ − (1+λ)s_n, ρ + (1−λ)s_n] = ρ[1 − α/n, 1 + β/n], α = (1+λ)/(2+λ), β = (1−λ)/(2+λ), becomes [y − α_n, y + β_n] with
α_n = −n log(1 − α/n) ↓ α and β_n = n log(1 + β/n) ↑ β, and A_{s_n}φ(ρ) = T_nψ(y) := ∫_{−α_n}^{β_n}ψ(y+u)e^{u/n}du / ∫_{−α_n}^{β_n}e^{u/n}du.
So the gain of every ℓ^∞-radial non-increasing f is at least e^{−1} times the gain of the one-dimensional problem
  Γ_n(ψ) := ∫_ℝ [max{ψ, T_nψ}^p − ψ^p] e^y dy   versus   ∫_ℝ ψ^p e^y dy,
which is translation invariant (ψ(· − h) multiplies both by e^h) and has a limit as n → ∞ (unweighted average over
[y − α, y + β]). The cube indicator is ψ = 1_{(−∞,0)}; there Γ_∞ = ∫₀^α((α − h)/(α+β))^p e^h dh ≍ ((1+λ)/2)^p/(p+1) — the rate of
Lemma F6. The difficulty of the general problem is visible already here: at a level s, the window that reaches the level
set {ψ > s} from outside has the fraction β/(α+β) = (1−λ)/2 of its length outside it (the outside mass of the flat face).

## 3. Consequences of the reduction

Notation: σ := 1/(2+λ), so α = (1+λ)σ, β = (1−λ)σ, α − β = 2λσ, α + β = 2σ. Write U_n for a random variable with density
∝ e^{u/n} on [−α_n, β_n], so that T_nψ(y) = E ψ(y + U_n).

**Lemma G4 (mean of the window) [proved].** For n ≥ 2, E U_n ≤ −λσ + 1/n; in particular E U_n ≤ −λσ/2 for n ≥ n₀(λ) := ⌈2(2+λ)/λ⌉.
*Proof.* For t ≥ 0 let m(t) be the mean of the density ∝ e^{tu} on [A,B] := [−α_n, β_n]. Then m'(t) is the variance of that
density, which is at most (B − A)²/4 (a random variable with values in [A,B] has variance ≤ (B−A)²/4). So
E U_n = m(1/n) ≤ (A+B)/2 + (B−A)²/(4n). Here A + B = β_n − α_n ≤ β − α = −2λσ, because β_n = n log(1+β/n) ≤ β and
α_n = −n log(1 − α/n) ≥ α. Also, for n ≥ 2, x := α/n ≤ 1/2 and −log(1−x) ≤ x/(1−x) ≤ 2x, so α_n ≤ 2α and
B − A ≤ 2α + β < 2(α+β) = 4σ ≤ 2. Hence E U_n ≤ −λσ + 1/n, which is ≤ −λσ/2 when n ≥ 2/(λσ) = 2(2+λ)/λ. ∎

**Theorem G5 (profiles convex in n log‖x‖_∞) [proved].** Let λ ∈ (0,1), p ≥ 1, n ≥ n₀(λ), and f(x) = φ(‖x‖_∞) ∈ L^p(ℝⁿ),
φ ≥ 0 non-increasing, such that ψ(y) = φ(e^{y/n}) is convex on ℝ. Then
  ‖M_λf‖_p^p ≥ (1 + e^{−1}(e^{λσ/2} − 1)) ‖f‖_p^p,   σ = 1/(2+λ).
*Proof.* By Jensen (ψ convex) and Lemma G4 (ψ non-increasing), T_nψ(y) = Eψ(y + U_n) ≥ ψ(y + EU_n) ≥ ψ(y − λσ/2) for every y.
Hence max{ψ, T_nψ}(y) ≥ ψ(y − λσ/2) and ∫max{ψ,T_nψ}^p e^y dy ≥ ∫ψ(y − λσ/2)^p e^y dy = e^{λσ/2}∫ψ^p e^y dy. With
ρ^{n−1}dρ = n^{−1}e^y dy, Corollary G3 reads ‖M_λf‖_p^p − ‖f‖_p^p ≥ e^{−1}2ⁿ∫[max{ψ,T_nψ}^p − ψ^p]e^y dy and
‖f‖_p^p = 2ⁿ∫ψ^p e^y dy, which gives the claim. ∎

Remarks. (a) Convex non-increasing ψ with ∫ψ^p e^y < ∞ tends to 0 at +∞. Examples:
f = (log(R/‖x‖_∞))_+^k with k ≥ 1, where ψ = (n log R − y)_+^k/n^k; and f = (‖x‖_∞^{−n/q} − R^{−n/q})_+ with q > p,
where ψ = (e^{−y/q} − e^{−n log R/q})_+, a maximum of two convex functions. The class contains these power-law singularities,
but not the cube indicator, which has an edge. (b) The gain does not depend on p. (c) Combined with IJN Theorem 1 for the
finitely many n < n₀(λ), used exactly as in Theorem F4 (verified in AUDIT, sixth pass), the infimum over all n of the best
constant restricted to this class exceeds 1 for every p > 1 [proved, conditional on IJN Theorem 1 as cited in Theorem F4].

**The edge (Lemma G4′) [proved].** For 0 ≤ h ≤ α_n, P(U_n < −h) = (α − n(1 − e^{−h/n}))/(α + β) ≥ (α − h)/(α + β).
Indeed e^{−α_n/n} = 1 − α/n and e^{β_n/n} = 1 + β/n by definition, so P(U_n < −h) = ∫_{−α_n}^{−h}e^{u/n}du/∫_{−α_n}^{β_n}e^{u/n}du
= (e^{−h/n} − 1 + α/n)/((α+β)/n), and n(1 − e^{−h/n}) ≤ h. In ρ-coordinates this is the fraction of the window
[ρ(1 − α/n), ρ(1 + β/n)] lying below ρe^{−h/n}. So for ψ = 1_{(−∞,0)} (the cube indicator; ∫ψ^p e^y = 1) and 0 < y < α:
ψ(y) = 0 and T_nψ(y) = P(U_n < −y) ≥ (α − y)/(α + β). Hence Γ_n ≥ ∫₀^α((α−y)/(α+β))^p e^y dy ≥ ((1+λ)/2)^p α/(p+1) for every n,
the order of Lemma F6. A general non-increasing profile mixes the two mechanisms: smooth stretches gain by the outward drift of the
window (Theorem G5), and drops gain from outside. Theorem G6 combines them when there is a single drop at the end of a convex
stretch:

**Theorem G6 (convex profile with one edge) [proved].** Let λ ∈ (0,1), p ≥ 1, n ≥ n₀(λ), y₀ ∈ ℝ, and let ψ ≥ 0 be convex
and non-increasing on (−∞, y₀), ψ = 0 on [y₀, ∞), ∫ψ^p e^y < ∞. Put τ = λσ/2 and
  c₅ := min{ e^{−β}(1 − e^{−τ})τ/(2β),  ½((1+λ)/2)^p α/(p+1) },   c₆ := τc₅/(τ + c₅).
Then Γ_n(ψ) ≥ c₆ ∫ψ^p e^y dy. For large p, c₆ ≍_λ ((1+λ)/2)^p/p, uniformly in n ≥ n₀(λ).
*Proof.* Let s = y₀ − β_n, c₀ = ψ(y₀−) = inf_{y<y₀}ψ, g = ψ^p (convex and non-increasing on (−∞, y₀), as x ↦ x^p is convex and
non-decreasing on [0,∞)), F(u) = ∫_{−∞}^u g e^t, M = ∫ψ^p e^y, G = max{ψ, T_nψ} ≥ ψ.
(1) For y < s the support [y − α_n, y + β_n] of y + U_n lies in (−∞, y₀] and P(y + U_n = y₀) = 0; Jensen and Lemma G4 give
G(y) ≥ ψ(y + EU_n) ≥ ψ(y − τ). For y₀ ≤ y < y₀ + α, ψ(y) = 0, and since ψ ≥ c₀ on (−∞,y₀), Lemma G4′ gives
G(y) ≥ c₀P(U_n < y₀ − y) ≥ c₀(α − (y − y₀))/(α + β). Elsewhere G^p − ψ^p ≥ 0. Hence Γ_n(ψ) ≥ SG + E with
SG := ∫_{−∞}^s (g(t − τ) − g(t))e^t dt ≥ 0 and E := c₀^p e^{y₀}((1+λ)/2)^p α/(p+1).
(2) Bulk: for t ≤ s, g(t − τ) − g(t) = ∫_{t−τ}^t(−g') ≥ τ(−g'_−(t)) (−g' is non-increasing). g is locally absolutely continuous,
and g(u)e^u ≤ (1 − e^{−1})^{−1}∫_{u−1}^u g e^t → 0 as u → −∞, so integration by parts gives
∫_{−∞}^s(−g')e^t dt = F(s) − g(s)e^s. Thus SG ≥ τ(F(s) − ψ(s)^p e^s).
(3) Strip: for s − τ ≤ t ≤ s, the chord of ψ over [t − τ, t] lies to the left of the chord over [s, y₀) (with endpoint value c₀).
By convexity ψ(t − τ) − ψ(t) ≥ τ(ψ(s) − c₀)/β_n ≥ Δ := τ(ψ(s) − c₀)/β (β_n ≤ β). As x ↦ (x + Δ)^p − x^p is non-decreasing on
[0,∞) and ψ(t) ≥ ψ(s), ψ(t−τ)^p − ψ(t)^p ≥ (ψ(s) + Δ)^p − ψ(s)^p. Let X := ψ(s)^p e^{y₀}; if ψ(s) = 0 then X = 0 and
SG + E ≥ c₅X is trivial. Otherwise put θ := c₀/ψ(s) ∈ [0,1]; by Bernoulli,
(ψ(s) + Δ)^p − ψ(s)^p = ψ(s)^p[(1 + τ(1−θ)/β)^p − 1] ≥ ψ(s)^p pτ(1−θ)/β. Integrating over [s − τ, s] with e^s ≥ e^{y₀−β}:
SG ≥ X e^{−β}(1 − e^{−τ})pτ(1−θ)/β, and E = θ^p X((1+λ)/2)^p α/(p+1). If θ ≤ 1 − 1/(2p), the first bound is ≥ X e^{−β}(1−e^{−τ})τ/(2β).
If θ > 1 − 1/(2p), then θ^p ≥ 1 − p/(2p) = 1/2. In both cases SG + E ≥ c₅X.
(4) M = F(s) + ∫_s^{y₀}ψ^p e^y ≤ F(s) + ψ(s)^p(e^{y₀} − e^s) ≤ SG/τ + X by (2). So Γ_n ≥ max{τ(M − X), c₅X}. The convex
combination with weights c₅/(τ+c₅) and τ/(τ+c₅) gives Γ_n ≥ τc₅M/(τ + c₅). ∎

**Theorem G6′ (several big drops) [proved].** Let λ ∈ (0,1), p ≥ 1, n ≥ n₀(λ), 0 ≤ θ₀ < (1+λ)/2, τ = λσ/2, K ≥ 1, and
−∞ = y₀ < y₁ < … < y_K < ∞ with y_k − y_{k−1} ≥ 2 + τ for 2 ≤ k ≤ K. Let ψ ≥ 0 be non-increasing, convex on each (y_{k−1}, y_k),
ψ = 0 on [y_K, ∞), ψ(y_k+) ≤ θ₀ψ(y_k−) for 1 ≤ k < K, and ∫ψ^p e^y < ∞. Put e₀ := ∫₀^α[((α−h)/(α+β))^p − θ₀^p]_+dh > 0,
c₅″ := min{e^{−β}(1 − e^{−τ})τ/(2β), e₀/2}. Then
  Γ_n(ψ) ≥ c₇∫ψ^p e^y,   c₇ := [θ₀^p(e² − 1)/e₀ + 1/τ + 1/c₅″]^{−1}.
For fixed θ₀ < (1+λ)/2, c₇ ≍_{λ,θ₀} ((1+λ)/2)^p/p as p → ∞. K = 1 is Theorem G6 with a different constant.
*Proof.* Notation: c_k^± = ψ(y_k±) (c_K^+ = 0), s_k = y_k − β_n, a_k = y_{k−1} + α_n (a₁ = −∞), g = ψ^p, X_k = ψ(s_k)^p e^{y_k}.
Recall α_n + β_n ≤ 2 (proof of Lemma G4) and τ < α ≤ α_n. Hence a_k + τ ≤ s_k, and [y_k, y_k + α) ⊂ [y_k, a_{k+1}).
The sets J_k = [a_k, s_k) and E′_k = [y_k, y_k + α), k = 1..K, are therefore pairwise disjoint, and G^p − ψ^p ≥ 0 elsewhere.
(i) Edges. For y = y_k + h ∈ E′_k: ψ(y) ≤ c_k^+ ≤ θ₀c_k^− (with θ₀c_K^− ≥ 0 = c_K^+), and ψ ≥ c_k^− on (−∞, y_k), so by Lemma G4′
G(y) ≥ T_nψ(y) ≥ c_k^−(α − h)/(α + β). Thus E_k := ∫_{E′_k}(G^p − ψ^p)e^y ≥ (c_k^−)^p e^{y_k}e₀.
(ii) Convex stretches. For y ∈ J_k the support of y + U_n lies in [y_{k−1}, y_k] with no mass at the endpoints, and
y − τ > y_{k−1}. As in Theorem G6 (1), G(y) ≥ ψ(y − τ), so SG_k := ∫_{J_k}(g(t−τ) − g(t))e^t dt ≤ ∫_{J_k}(G^p − ψ^p)e^y.
Steps (2) and (3) of Theorem G6, on the interval J_k with [t − τ, t] ⊂ (y_{k−1}, y_k) and with c₀ replaced by c_k^−, give the
following. First, SG_k ≥ τ(∫_{J_k}ψ^p e^y − ψ(s_k)^p e^{s_k}); the boundary term g(a_k)e^{a_k} ≥ 0 is dropped, and it tends to 0
for k = 1. Second, SG_k + E_k ≥ c₅″X_k: with θ_k = c_k^−/ψ(s_k), either θ_k ≤ 1 − 1/(2p), or θ_k^p ≥ 1/2 and
E_k ≥ θ_k^p X_k e₀ ≥ X_k e₀/2.
(iii) Mass of a stretch. For k ≥ 2 the layer [y_{k−1}, a_k) carries mass ≤ (c_{k−1}^+)^p(e^{a_k} − e^{y_{k−1}})
≤ θ₀^p(c_{k−1}^−)^p e^{y_{k−1}}(e^{α_n} − 1) ≤ θ₀^p(e² − 1)E_{k−1}/e₀. The strip [s_k, y_k) carries ≤ ψ(s_k)^p(e^{y_k} − e^{s_k}). With (ii),
∫_{y_{k−1}}^{y_k}ψ^p e^y ≤ θ₀^p(e²−1)E_{k−1}/e₀ + SG_k/τ + X_k.
(iv) Summing over k, using Γ_n ≥ Σ_k(SG_k + E_k) and ΣX_k ≤ Σ(SG_k + E_k)/c₅″ ≤ Γ_n/c₅″:
∫ψ^p e^y ≤ [θ₀^p(e²−1)/e₀ + 1/τ + 1/c₅″]Γ_n. For the order in p: for fixed θ₀ < (1+λ)/2, e₀ ≥ ½∫₀^{h_p}((α−h)/(α+β))^p dh with
h_p = α − 2^{1/p}θ₀(α+β) → α − θ₀(α+β) > 0, so e₀ ≍ ((1+λ)/2)^p/p and θ₀^p/e₀ → 0. ∎
In ρ-coordinates the separation condition says that consecutive drop radii satisfy r_k/r_{k−1} ≥ e^{(2+τ)/n}. So for every
fixed profile φ with finitely many drops of ratio ≤ θ₀, convex in log ρ between the drops, Theorem G6′ applies for all
n ≥ max{n₀(λ), (2+τ)/min_k log(r_k/r_{k−1})}. Example: staircases Σ_k b_k1_{r_kQ} with level ratios ≤ θ₀.

**Theorem G12 (separated staircases, every n, no IJN) [proved].** Let λ ∈ (0,1), p ≥ 1, n ≥ 1. Let ψ be a non-increasing step
function, ψ = v_{k} on [y_k, y_{k+1}) for 0 ≤ k ≤ K, with y₀ = −∞ < y₁ < … < y_K < y_{K+1} = ∞, v₀ > v₁ > … > v_K = 0, and
y_{k+1} − y_k ≥ α + β = 2σ for 1 ≤ k < K. Then
  Γ_n(ψ) ≥ (α/(p+1))((1+λ)/2)^p ∫ψ^p e^y dy.
Consequently, for f = Σ_{k=1}^K b_k1_{r_kQ} with b_k > 0 and r_{k+1}/r_k ≥ e^{2σ/n} (concentric cubes with relative radius
gaps ≥ 2/((2+λ)n)): ‖M_λf‖_p^p ≥ (1 + e^{−1}α((1+λ)/2)^p/(p+1))‖f‖_p^p, in every dimension n ≥ 1. The order in p is
correct, since K = 1 is the cube indicator (cf. Lemma F5).
*Proof.* (1) Mass. ∫ψ^p e^y = v₀^p e^{y₁} + Σ_{k=1}^{K−1} v_k^p(e^{y_{k+1}} − e^{y_k}) = Σ_{k=1}^K ν_k e^{y_k}, where
ν_k = v_{k−1}^p − v_k^p (summation by parts, v_K = 0).
(2) Gain after the k-th drop. Let y = y_k + h, 0 ≤ h < α. Then ψ(y) = v_k, since y_{k+1} − y_k ≥ α + β > h (and y_{K+1} = ∞).
On (−∞, y_k), ψ ≥ v_{k−1}. On [y_k, y + β_n] ⊂ [y_k, y_{k+1}), ψ = v_k, using β_n ≤ β. With q = P(U_n < −h) ≥ (α−h)/(α+β) =: x_h
(Lemma G4′), T_nψ(y) ≥ qv_{k−1} + (1−q)v_k ≥ v_k + (v_{k−1} − v_k)x_h. So, with r = v_k/v_{k−1} ∈ [0,1),
G(y)^p − ψ(y)^p ≥ v_{k−1}^p[(r + (1−r)x_h)^p − r^p].
(3) Claim: for x, r ∈ [0,1] and p ≥ 1, (r + (1−r)x)^p − r^p ≥ x^p(1 − r^p). Put a = x + r − xr and b = xr. Then a + b = x + r,
a − max{x,r} = min{x,r}(1 − max{x,r}) ≥ 0, so b ≤ min{x,r}. Thus (a,b) majorises (x,r), and by convexity of t ↦ t^p
(Karamata, or directly: t^p is convex, so a^p − max^p ≥ min^p − b^p because the increments have equal length a − max = min − b
and lie to the right), a^p + b^p ≥ x^p + r^p. That is (r + (1−r)x)^p + (xr)^p ≥ x^p + r^p, which is the claim.
(4) By (2) and (3), G^p − ψ^p ≥ ν_k x_h^p on [y_k, y_k + α). These intervals are disjoint (y_{k+1} − y_k > α), G^p − ψ^p ≥ 0
elsewhere, and e^y ≥ e^{y_k} there. So Γ_n(ψ) ≥ Σ_k ν_k e^{y_k}∫₀^α x_h^p dh = (α/(p+1))((1+λ)/2)^p Σ_k ν_k e^{y_k}, using
α/(α+β) = (1+λ)/2. With (1) this is the claim. For f, ψ(y) = φ(e^{y/n}) with φ = Σ_k b_k1_{[0,r_k)} (up to a null set) jumps
at y_k = n log r_k, the separation is n log(r_{k+1}/r_k) ≥ 2σ, and Corollary G3 applies. ∎
Remarks. (a) No convexity, ratio condition or lower bound on n is needed, and the constant is the indicator's. By (3),
F(r) := ∫₀^α[(r + (1−r)x_h)^p − r^p]dh/(1 − r^p) ≥ F(0), with equality at r = 0 (a drop to 0), so this argument gives no better
constant. A numerical check of F is in code_G/F_min.py and F_min_out.txt. (b) The separation 2σ in y is used only to keep the next drop out of the window. Closer drops, as in the "rounded
edges" and in staircase approximations of smooth profiles, interact through the negative part of the window; this is the
remaining case of Lemma R.

**Corollary G7 (a dimension-free class) [proved for n ≥ n₀; conditional on IJN Theorem 1 for n < n₀].** Let 𝒞 be the set of
f = φ(‖x‖_∞) ∈ L^p with φ ≥ 0 non-increasing and, for some t₀ ∈ (−∞, ∞], t ↦ φ(e^t) convex on (−∞, t₀) and φ = 0 on (e^{t₀}, ∞).
This description does not depend on n: ψ(y) = φ(e^{y/n}) is convex on (−∞, nt₀) iff t ↦ φ(e^t) is convex on (−∞, t₀). Then for
λ ∈ (0,1), p > 1, n ≥ n₀(λ) and all f ∈ 𝒞: ‖M_λf‖_p^p ≥ (1 + e^{−1}c₆(λ,p))‖f‖_p^p, by Corollary G3 and Theorem G6 (or G5
if t₀ = ∞). Here c₆ ≍_λ ((1+λ)/2)^p/p as p → ∞. This is the correct order in p on 𝒞: 1_Q ∈ 𝒞, and its gain is
≤ 2((1+λ)/2)^p/(p−1) by Lemma F5 (constructor F; single-pass per AUDIT, not re-proved here). The class contains the indicators of all cubes rQ, the truncated power
laws ‖x‖_∞^{−n/q}1_{‖x‖_∞≤R} (q > p), the functions (log(R/‖x‖_∞))_+^k (k ≥ 1), and maxima of finitely many functions
in 𝒞 with the same t₀. With IJN Theorem 1 for n < n₀: inf_n inf_{f∈𝒞}‖M_λf‖_p/‖f‖_p > 1.
Theorem G6′ adds, with the same order in p, the profiles with finitely many drops of ratio ≤ θ₀ < (1+λ)/2 at radii separated
by factors ≥ e^{(2+τ)/n}, convex in log ρ between the drops; for each fixed such profile this holds for all large n.
Theorem G12 adds all concentric staircases whose radii are separated by factors ≥ e^{2σ/n}, with any step heights, in every
dimension and without IJN.
Not covered: drops closer together than 2σ/n in log ρ. This includes staircase approximations of smooth or concave profiles
and the "rounded edges" that minimise numerically. Also not covered: convex stretches followed by drops of ratio
≥ (1+λ)/2.

**Missing Lemma R (one-dimensional, flat-face model) [open; numerical evidence].** There are c(λ,p) > 0 and n₁(λ) such that for all n ≥ n₁ and all
non-increasing ψ ≥ 0 with ∫ψ^p e^y < ∞: Γ_n(ψ) ≥ c(λ,p)∫ψ^p e^y dy. Proved special cases: G5, G6, G6′, G12.
By Corollary G3, and IJN Theorem 1 for n < n₁, Lemma R implies inf_n of the best constant over all ℓ^∞-radial
non-increasing f is > 1 [conditional on Lemma R].
*Reduction to finite staircases* [proved]. If Γ_n(ψ) ≥ c∫ψ^p e^y holds for all non-increasing step functions with
finitely many values, it holds for all non-increasing ψ with ∫ψ^p e^y < ∞, with the same c. Take
ψ_j(y) = min{j, 2^{−j}⌊2^jψ(max{y, −j})⌋}: these are non-increasing, have finitely many values, and increase pointwise to
ψ. Then T_nψ_j ↑ T_nψ (monotone convergence) and G_j := max{ψ_j, T_nψ_j} ≤ G, so 0 ≤ G_j^p − ψ_j^p ≤ G^p. Also
∫G^p e^y ≤ ∫ψ^p e^y + ∫T_n(ψ^p)e^y = (1 + E e^{−U_n})∫ψ^p e^y < ∞, by Jensen (T_nψ)^p ≤ T_n(ψ^p) and Tonelli. Dominated convergence
gives Γ_n(ψ_j) → Γ_n(ψ) and ∫ψ_j^p e^y → ∫ψ^p e^y. The numerics below are exactly on such step functions. Status: [numerical] for n = ∞ (below). Partial cases are [proved]: convex ψ
(Theorem G5), and convex ψ followed by one drop to 0 (Theorem G6, which includes the indicator). A proof of Lemma R must
handle several drops and drops after concave stretches; the numerical minimisers are of the second kind. Two facts may
help. First, Γ_n(ψ) ≥ p∫ψ^{p−1}(T_nψ − ψ)e^y always, because a^p − b^p ≥ pb^{p−1}(a − b); this linearised bound is positive
for small relative drops. Second, the edge bound of Lemma G4′ handles drops of ratio < (1+λ)/2. A charging scheme that
combines the two across many drops was not completed.

**Numerics for Lemma R at n = ∞** [numerical; code_G/flatface_inf.py, flatface_largep.py, outputs *_out.txt]. ψ is taken as a
step function on a grid of mesh d with α = ad and β = bd: (a,b) = (4,2) or (8,4) for λ = 1/3, (6,2) for λ = 1/2, (9,1) for λ = 0.8.
It equals 1 on (−∞, d) and 0 beyond N = 40–60 cells. T is computed exactly, being piecewise linear on each cell, and the
gain integral by 24-point Gauss–Legendre. The ratio Γ/∫ψ^p e^y is minimised by L-BFGS from indicator, staircase, exponential
and random starts.
| λ | p | indicator ratio | best ratio found | best/indicator | p·best/((1+λ)/2)^p |
|---|---|---|---|---|---|
| 1/3 | 2 | 0.0983 | 0.0796 | 0.81 | — |
| 1/3 | 8 | 2.63e−3 | 1.42e−3 (b=4) | 0.54 | 0.29 |
| 1/3 | 16 | 5.29e−5 | 1.89e−5 (b=4) | 0.36 | 0.20 |
| 1/3 | 32 | 4.08e−8 | 1.81e−8 (b=4) | 0.44 | 0.25 |
| 1/2 | 8 | 7.10e−3 | 5.93e−3 | 0.84 | 0.48 |
| 1/2 | 16 | 3.66e−4 | 2.61e−4 | 0.71 | 0.42 |
| 0.8 | 2, 4, 8 | 0.205, 0.0943, 0.0328 | same to 0.5% | ≥ 0.995 | — |
The run with b = 2, p = 32 at λ = 1/3 did not improve on the indicator (optimiser stalled) and is discarded. The minimisers are
"rounded edges": ψ ≈ 1, then a ramp down to 0.7–0.85 over one or two window lengths, then a drop to ≈ 0. Evidence: the model
infimum is positive and of the order ((1+λ)/2)^p/p of the indicator, so for ℓ^∞-radial functions the correct order in p
appears to be ((1+λ)/2)^p/p, matching the upper bound of Lemma F5 (single-pass per AUDIT).

**Consistency check of G4, G4′, G6 at finite n** [numerical; code_G/check_G6.py, check_G6_out.txt]. Direct discretisation
(mesh 0.002) of T_n with the weight e^{u/n}, for λ ∈ {1/3, 1/2, 0.8}, n ∈ {12, …, 1000} (n ≥ n₀), and p ∈ {1.5, 2, 4, 8}.
- E U_n ≤ −λσ + 1/n ≤ −λσ/2 in all cases tested.
- On 60 random profiles (convex with an edge, indicators, and steep convex profiles with a tiny value at the edge),
  Γ_n/∫ψ^pe^y ≥ c₆ held in every case, with margins from 2.1 (the indicator, p = 8) to about 300.

## 4. General f: what a proof must do, and the smallest missing lemma

Notation of the paper's proof of the gain inequality (eq:onelevel; verified): G = M_λf, U_t = {G > t}, Z_t = ℝⁿ \ U_t,
E_t = {f > t}, Φ(t) = ∫(f − t)_+, D(t) = |U_t \ E_t|, ρ_t = ρ_{U_t,K,λ}, Ψ(t) = ∫_{Z_t}(t − f)_+ρ_t ≤ t·Out_λ(U_t) ≤ ωt|U_t|, and
‖G‖_p^p − ‖f‖_p^p = ∫₀^∞ pt^{p−1}D(t)dt (E_t ⊂ U_t because G ≥ f).

**Lemma G8 (M_λ1_Q off Q) [proved].** For x ∉ Q = [−1,1]ⁿ, M_λ1_Q(x) ≤ (1+λ)/2.
*Proof.* Let S = c + rQ with |x_i − c_i| ≤ λr for all i, and pick j with |x_j| > 1, say x_j > 1. Then c_j ≥ x_j − λr > 1 − λr, so
|[c_j − r, c_j + r] ∩ [−1,1]| ≤ (1 − c_j + r)_+ < (1+λ)r. Since |S ∩ Q|/|S| is the product over i of
|[c_i − r, c_i + r] ∩ [−1,1]|/(2r) ≤ 1, it is < (1+λ)/2. ∎

**Proposition G9 (no single-level form of (ML)) [proved].** Let λ ∈ (0,1), n ≥ 1, a, C ≥ 0. There are f ≥ 0 (in every L^p) and
t > 0 with Ψ(t) > aΦ(t) + C t D(t).
*Proof.* f = s1_{(−1,1)ⁿ}, s > 0, and s(1+λ)/2 < t < s. G = sM_λ1_Q ≥ s on the open cube (small cubes inside are admissible),
and G ≤ s(1+λ)/2 < t off Q by Lemma G8. Since U_t is open (paper, proof of Theorem lsK), U_t ⊂ int Q, so U_t = E_t = (−1,1)ⁿ
and D(t) = 0. Since f = 0 on Z_t, Ψ(t) = t∫_{Z_t}ρ_t = t·Out_λ((−1,1)ⁿ) (paper, definition of Out_λ). This is positive:
for c ∈ (−1,1)ⁿ with ‖c‖_∞ = 1 − δ(c), the body S_λ(c) = c + (δ(c)/λ)Q crosses the face x_j = ±1 where |c_j| = ‖c‖_∞,
because δ/λ > δ. (The paper's Proposition gives Out_λ((−1,1)ⁿ) ≥ ½(1−λ)2ⁿ.) Meanwhile Φ(t) = (s − t)2ⁿ → 0 as t ↑ s. ∎
So the outside cost at the flat top of a function cannot be paid at the same level. It must be paid by new measure D(u) at
lower levels u. For λ = 1 the paper's Lemma levels discards such levels at the price η(p−1)J. For λ < 1 discarding them
costs ω(p−1)-type terms, which is the origin of the barrier p < p_F(λ).

**Lemma L (two-level landing; conjectured, the smallest natural missing lemma).** There are κ = κ(λ) ∈ (0,1) and C_L = C_L(λ)
such that for all n, all bounded 0 ≤ f ≠ 0 with compact support, and all 0 < t < ess sup f:
  Ψ(t) ≤ (γ_n(λ)/2)Φ(t) + C_L ∫_{κt}^t D(u) du.
It is p-free and involves one level t and the band [κt, t] below it. It is needed only for f ∈ C_c^+, and Propositions
G9 and G11 use indicators of open cubes; for these E_u ⊂ U_u holds exactly.

**Proposition G10 (Lemma L implies the target for every p) [proved].** If Lemma L holds, then for every p > 1 and n,
inf_f X − 1 ≥ min{1, γ²/(32A₀²(p−1)²), γκ^{p−1}/(4C_L)}, with γ > λ/(1+λ). Hence inf_n ε*_cube(n,p,λ) > 0 for all p > 1.
*Proof.* By Tonelli, ∫₀^∞t^{p−2}∫_{κt}^t D(u)du dt = ∫₀^∞D(u)∫_u^{u/κ}t^{p−2}dt du = ((κ^{1−p} − 1)/(p(p−1)))·(X − 1)‖f‖_p^p.
So Lemma L gives (ML_p) with C(λ,p) = C_L(κ^{1−p} − 1)/(p(p−1)). The (i) ⟹ (ii) computation of Proposition G1 gives
X − 1 ≥ min{1, γ²/(32A₀²(p−1)²), γ/(4C(λ,p)p(p−1))}, and γ/(4C(λ,p)p(p−1)) ≥ γκ^{p−1}/(4C_L). Density (paper, Lemma
density) passes from C_c^+ to L^p. ∎

**Proposition G11 (Lemma L for cube indicators) [proved].** Let f = s1_{(−1,1)ⁿ}, κ = (1+λ)/4. Then for all n ≥ 1 and
0 < t < s, Ψ(t) ≤ C_L∫_{κt}^tD(u)du with C_L = ω/(1−κ) + 64eω/(2σ(1+λ)²) (no Φ term needed).
*Proof.* E_u = (−1,1)ⁿ for u < s, so D(u) = |U_u| − 2ⁿ is non-increasing on (0,s) and ∫_{κt}^tD ≥ (1−κ)tD(t). Next, by
Corollary G3's proof (Lemma G2 at points with W ≥ 1/n, together with Lemma G4′ applied to ψ = 1_{(−∞,0)}): for x with
‖x‖_∞ = e^{v/n}, 0 < v < α and W ≥ 1/n, M_λ1_Q(x) ≥ (α − v)/(α+β). So for 0 < θ < α/(α+β) = (1+λ)/2, the set
{M_λ1_Q > θ} \ Q contains a set of measure ≥ e^{−1}2ⁿ(e^{v_θ} − 1) ≥ e^{−1}2ⁿv_θ, v_θ = α − θ(α+β) (polar coordinates as in
Corollary G3). Hence D(u) ≥ e^{−1}2ⁿ(α+β)(1+λ)/8 for u ≤ (3(1+λ)/8)s. The interval [κt, min{t, 3(1+λ)s/8}] has length
≥ min{t/2, (1+λ)s/8} ≥ (1+λ)t/8. So ∫_{κt}^tD ≥ e^{−1}2ⁿ·2σ(1+λ)²t/64. Finally Ψ(t) ≤ ωt|U_t| = ωt2ⁿ + ωtD(t). ∎
(The same computation should work for finite unions of well-separated cubes. Not attempted.)

**Why Lemma L is plausible, and what it needs** [no claim]. At a level t, the λ-transport of U_t leaves U_t and lands on
points z with f(z) ≤ G(z) ≤ t. Since t − f(z) = (t − G(z)) + (G(z) − f(z)) and G(z) − f(z) = |{u : z ∈ U_u \ E_u}|, the part
∫_{Z_t}(G − f)ρ_t is a sum over lower levels u of the transport landing in the new measure U_u \ E_u. Lemma L asks two
things. (1) The landing density is controlled: ρ_t is only in L² (Lemma L2lam), not L^∞. (2) Landing at points with
G(z) < κt costs a bounded multiple of the new measure in the band. For the cube indicator, Proposition G11 shows that (2)
holds on average over the landing distribution. Per landing point it fails: points sticking out of Q in k coordinates have
G ≤ s((1+λ)/2)^k by the proof of Lemma G8, and k has a Poisson-type tail. The radial results of §3 are Lemma-L-type
statements for ℓ^∞-radial f, proved through the explicit face-local cubes of Lemma G2 rather than through ρ_t.

**Failed approaches** [failed].
(a) Per-point absorption, in which each landing point pays its own cost from new measure at the same point: fails by the
tail just described.
(b) The zeroth-order (level-set) bound M_λf ≥ sup_u u·M_λ1_{E_u}, which is a heuristic computation in the flat-face model
(face-local cubes only): for ℓ^∞-radial f with slowly varying profile ψ = e^{−y/q}1_{y<0}, q ≫ p, it is sup_h ψ(y − h)(α − h)/(α+β)
≤ ψ(y)·(1+λ)/2·e^{α/q} < ψ(y) inside the support, so it gives nothing there. The true gain comes from the drift (Theorem G5).
(c) Linearisation G^p − f^p ≥ pf^{p−1}(G − f): its integral is negative at edges (for ψ = 1_{(−∞,0)},
∫ψ^{p−1}(Tψ − ψ)e^y < 0), since the edge gain sits where f = 0.
(d) Level selection as in the paper's Lemma levels: on levels with Φ ≥ ηtm, Ψ ≤ (ω/η)Φ + ωtD. This only gives p < 1 + γ/(2ω),
which is no better than p_F.

## 5. Ledger

| Item | Statement | Tag | Uses |
|---|---|---|---|
| G1 | (ML_p) for all n ⟺ inf_n c_cube(n,p,λ) > 1 | [proved] | gain-inequality computation and eq:onelevel (paper, verified); Out_λ ≤ ω\|U\| |
| G2 | face-local cubes: M_λf(x) ≥ A_sφ(ρ) | [proved] | elementary |
| G3 | radial gain ≥ e^{−1}·(flat-face gain) | [proved] | G2; polar coordinates for Q |
| G4, G4′ | E U_n ≤ −λσ/2 (n ≥ n₀); P(U_n < −h) ≥ (α−h)/(α+β) | [proved] | elementary |
| G5 | ψ convex: gain ≥ e^{−1}(e^{λσ/2} − 1), all p, n ≥ n₀ | [proved] | G3, G4 |
| G6 | ψ convex then one drop to 0: Γ_n ≥ c₆∫ψ^pe^y, c₆ ≍ ((1+λ)/2)^p/p | [proved] | G4, G4′ |
| G6′ | several drops of ratio ≤ θ₀ < (1+λ)/2, separated by ≥ 2+τ in y: Γ_n ≥ c₇∫ψ^pe^y | [proved] | G4, G4′, proof of G6 |
| G12 | separated concentric staircases: gain ≥ e^{−1}α((1+λ)/2)^p/(p+1), every n ≥ 1 | [proved] | G3, G4′, Karamata |
| G7 | class 𝒞: dimension-free gain, every p > 1 | [proved] for n ≥ n₀; [conditional on IJN Thm 1] for n < n₀ | G3, G5, G6 |
| order on 𝒞 | gain of 1_Q ≤ 2((1+λ)/2)^p/(p−1) | [conditional on Lemma F5] (single-pass) | — |
| Lemma R | flat-face inequality for all non-increasing ψ | [numerical] (n = ∞ only) | code_G |
| G8 | M_λ1_Q ≤ (1+λ)/2 off Q | [proved] | elementary |
| G9 | no single-level (ML) | [proved] | G8; U_t open; definition of Out_λ |
| Lemma L | Ψ(t) ≤ (γ/2)Φ(t) + C_L∫_{κt}^tD | open (conjecture) | — |
| G10 | Lemma L ⟹ inf_n ε* > 0 for every p, ε* ≳ κ^p | [proved] | G1; Lemma density (paper) |
| G11 | Lemma L holds for 1_{(−1,1)ⁿ}, κ = (1+λ)/4 | [proved] | G2, G3, G4′, eq:onelevel, Out_λ ≤ ω\|U\| |
| numerics | flat-face infimum ≈ (0.2–0.5)·((1+λ)/2)^p/p | [numerical] | code_G/*.py |
| §4 (a)–(d) | per-point absorption, level-set bound, linearisation, level selection | [failed] | — |

**Cited results and status.**
- Paper, proof of the gain inequality for λ < 1 (eq:onelevel and the integration over t; Theorem F2 of constructor F):
  verified in the sixth-pass audit. It is used in G1 and G10 in exactly that form.
- Paper, Theorem coverage: ρ_t ≥ γ_n(λ) > λ/(1+λ) on U_t; verified. Bourgain's theorem: A_K ≤ A₀ absolute; statement checked
  in the fourth-pass audit.
- Paper, Corollary out(a): Out_λ(U) ≤ ω(λ)|U| for every open U ⊊ ℝⁿ of finite measure, ω(λ) = min{1, (1−λ)(1+2λ)};
  verified (audit-only). Used in G1 and G11.
- IJN Theorem 1, as stated in the paper (§1): for 1 < p < ∞, n ≥ 1, λ ∈ (0,1] there is A(n,p,λ) > 1 with
  ‖M_λf‖_p ≥ A(n,p,λ)‖f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ). Statement and proof checked by the sixth-pass audit. Used only for the
  finitely many n < n₀(λ) in G7 and in the remark after G5.
- Paper, Lemma density (reduction to f ∈ C_c^+) and openness of U_t (proof of Theorem lsK); verified in earlier passes.
- Constructor F, Lemma F5 (upper bound for the gain of the cube indicator): single-pass. It is used only for the remark that
  the order in G7 is sharp, and is not needed for any [proved] item.

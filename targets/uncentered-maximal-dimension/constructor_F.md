# Constructor F (sixth pass) — uncentered-maximal-dimension (N029): fixed λ ∈ (0,1)

Status (2026-12-10, final save of this pass; unaudited). Target 1 reached: the missing lemma (OM_C) of constructor E is proved with C = 3 (Theorem F1),
by an elementary argument (rays, a one-dimensional lemma on lines, Brunn's principle). Target 2 reached for Euclidean balls and
cross-polytopes: for every fixed λ ∈ (0,1] and every p > 1, ε*(n,p,λ) is bounded below by a positive number independent of n
(Theorem F4). For general bodies, cubes included, the dimension-free range of p is extended from p < 1 + λ to
p < p_F(λ) = 1 + λ/((1+λ)(1−λ)(1+2λ)) (Corollary F2′), which is larger for λ > 0.7808… and tends to ∞ as λ → 1. Open: cubes (and
other bodies whose cone measure has flat caps) for fixed λ < 1 and p ≥ p_F(λ); §5 gives the obstruction and the missing lemma.

## 0. Summary

Notation (paper `paper/uncentered-maximal-dimension/main.tex`, version 4). K ⊂ ℝⁿ is a centrally symmetric convex body
(compact, convex, non-empty interior, K = −K), ‖·‖ = ‖·‖_K, h_K(v) = max_{w∈K}⟨v,w⟩, σ_K the cone probability measure on ∂K,
σ_K(A) = |{rθ : 0 ≤ r ≤ 1, θ ∈ A}|/|K|. 𝒦 = {c + rK}; λ(c + rK) = c + λrK; M_λ f(x) = sup{⟨f⟩_S : S ∈ 𝒦, x ∈ λS};
c_K(n,p,λ) = inf_f ‖M_λf‖_p^p/‖f‖_p^p = (1 + ε*_K(n,p,λ))^p. For an open U ⊊ ℝⁿ with |U| < ∞: Z = ℝⁿ ∖ U,
δ(c) = min_{z∈Z}‖c − z‖, S_λ(c) = c + λ^{−1}δ(c)K for c ∈ U, ρ = ρ_{U,K,λ}(y) = ∫_U 1_{S_λ(c)}(y)|S_λ(c)|^{−1}dc (the λ-transport of the
third pass), and the **outside mass**

  Out_λ(U) := ∫_Z ρ_{U,K,λ} = ∫_U |S_λ(c) ∖ U| / |S_λ(c)| dc.

γ = γ_n(λ) = ∫₀¹ λnu^{n−1}/(λ+u)du > λ/(1+λ); A_K = ‖M₀^K‖_{L²→L²} ≤ A₀ (Bourgain). The **cap function** of K is
τ_K(μ) = sup{σ_K({θ ∈ ∂K : ⟨v,θ⟩ > μ}) : v ∈ ℝⁿ, h_K(v) ≤ 1}.

1. **Theorem F1 (outside mass)** [proved; elementary]. For every n, K, λ ∈ (0,1), μ ∈ [0,λ) and open U ⊊ ℝⁿ with |U| < ∞,
     Out_λ(U) ≤ (1 − λⁿ)·((1−μ)/(λ−μ))·τ_K(μ)·|U|.                                                        (F1.1)
   (a) Every K (Brunn's principle gives τ_K(μ) ≤ (1−λμ)/(2(1−λⁿ)); take μ = 2λ−1): Out_λ(U) ≤ ω(λ)|U| with ω(λ) = (1−λ)(1+2λ)
       for λ ≥ ½ and ω(λ) = 1 for λ < ½. So **(OM_C) holds with C = 3**: Out_λ(U) ≤ 3(1−λ)|U| for all n, K, U.
   (b) Euclidean ball B: τ_B(μ) ≤ (1−μ²)^{n/2} (0 ≤ μ ≤ 1/√2), so Out_λ(U) ≤ ((2−λ)/λ)(1 − λ²/4)^{n/2}|U|.
   (c) Cross-polytope B₁ⁿ: τ(μ) ≤ e^{−nμ²/32} + (√e/2)ⁿ, so Out_λ(U) ≤ ((2−λ)/λ)(e^{−nλ²/128} + (√e/2)ⁿ)|U|.
   The order 1 − λ in (a) is sharp: cube in cube gives Out_λ ≥ ½(1−λ)|U| in every dimension (Proposition F3) [proved].
2. **Theorem F2 (gain from an outside-mass bound)** [proved]. If Out_λ(U) ≤ ω|U| for all open U ⊊ ℝⁿ of finite measure and
   ε := γ_n(λ)/(p−1) − ω > 0, then ‖M_λf‖_p^p ≥ (1 + min{1, ε²/(4A_K² + 2ωε)})‖f‖_p^p for every 0 ≤ f ∈ L^p(ℝⁿ).
3. **Corollary F2′ (all bodies, extended range)** [proved; Bourgain]. For every λ ∈ (0,1] and 1 < p < p_F(λ) := 1 + λ/((1+λ)ω(λ)):
   c_K(n,p,λ) ≥ 1 + min{1, ε_*²/(4A₀² + 2ω(λ)ε_*)} with ε_* = λ/((1+λ)(p−1)) − ω(λ) > 0, for all n and K. p_F(λ) > 1 + λ iff
   λ > (√17−1)/4 = 0.7808…; p_F(0.9) = 2.69…, p_F(0.99) = 17.7…, p_F(λ) − 1 ∼ 1/(6(1−λ)). Hence for each p > 1 there is λ_p < 1,
   independent of n and K, with inf_{n,K} ε*_K(n,p,λ) > 0 for all λ ∈ [λ_p, 1]. This makes constructor E's conditional E9(c)
   unconditional.
4. **Theorem F4 (question (a) for balls and cross-polytopes: no decay in n, for every λ and every p)** [proved; cites Bourgain
   (or Stein) for sup_n A_K < ∞ and Ivanisvili–Jaye–Nazarov's Theorem 1 for finitely many n]. Let K_n be the Euclidean unit ball of
   ℝⁿ, or the cross-polytope B₁ⁿ. For every λ ∈ (0,1] and 1 < p < ∞, inf_{n≥1} ε*_{K_n}(n,p,λ) > 0. Explicitly, for balls and
   n ≥ n₀(p,λ) := (8/λ²)log₊(4(1+λ)(p−1)/λ²): c_ball(n,p,λ) ≥ 1 + min{1, ε_B²/(4A₀² + 2ε_B²)}, ε_B = λ/(2(1+λ)(p−1)).
   More generally the same holds for every sequence of bodies with τ_{K_n}(μ) → 0 for each μ > 0 (cone-measure concentration).
5. **Cubes, large p** [open], with three proved facts about it (§5). (i) For K = [−1,1]ⁿ, τ_K(μ) ≥ (1−μ)/2 and Out_λ ≥ ½(1−λ)|U|
   for U = (−1,1)ⁿ, so Theorem F2 is void for p ≥ 1 + 2/(1−λ); at the top levels of 1_Q only the outside mass is available
   (Lemma F5(b), constructor E's E3 re-proved). (ii) Lemma F6 [proved]: D(s) ≥ ((1+λ) − 2s)|Q| for the cube indicator in every
   dimension, so ‖M_λ1_Q‖_p^p ≥ (1 + (1+λ)((1+λ)/2)^p/(p+1))|Q|: exactly the exponential rate ((1+λ)/2)^p that the upper bound
   c_cube ≤ 1 + 2((1+λ)/2)^p/(p−1) (Lemma F5(a)) allows. (iii) Proposition F7 [proved]: the natural per-level "two-level absorption"
   (outside mass at level t paid by D(θt) at a fixed ratio θ) is false for cubes, for every θ < 1 (a pedestal example). The
   smallest missing lemma is therefore the integrated statement (ML_p) of §5.2; it implies the gain for all p, and it is proved for
   p ≤ 1 + γ/(2ω(λ)), for flat-cap-free bodies, and (in its two-level form) for all indicators.
6. [numerical] §6: Monte Carlo of Out_λ(U)/|U| (cube, ball, cross-polytope, Swiss cheese; n up to 200) and of the 1D Lemma F1b.

## 1. Facts used

From the verified paper (version 4):
- (P1) eq:polar: for y ∈ ℝⁿ and Borel h ≥ 0, ∫h = n|K|∫_{∂K}∫₀^∞ h(y + rθ)r^{n−1}dr dσ_K(θ).
- (P2) lem:transport: (c,y) ↦ 1_{S_λ(c)}(y)|S_λ(c)|^{−1} is Borel on U × ℝⁿ; ∫ρ = |U|; ∫gρ = ∫_U⟨g⟩_{S_λ(c)}dc for Borel g ≥ 0.
- (P3) thm:coverage: ρ_{U,K,λ} ≥ γ_n(λ) on U, for every open U ⊊ ℝⁿ; and (eq:kappa) λ/(1+λ) < γ_n(λ) < 1.
- (P4) Bourgain's theorem (thm:bourgain; J. Bourgain, Amer. J. Math. 108 (1986) 1467–1476): there is an absolute A₀ with
  ‖M₀^K g‖₂ ≤ A₀‖g‖₂ for all n, all centrally symmetric convex bodies K (compact, convex, non-empty interior, K = −K) and all g ∈ L².
  For Euclidean balls also Stein (1982) and Stein–Strömberg (1983). A_K ≥ 1.
- (P5) lem:density: c_K(n,p,λ) is the infimum of ‖M_λf‖_p^p/‖f‖_p^p over f ∈ C_c^+, f ≠ 0.
- (P6) Proof of thm:lsK: for f ∈ C_c^+ and t > 0, U_t = {M_λf > t} is open (λ > 0), and for c ∈ U_t, ⟨f⟩_{S_λ(c)} ≤ t
  (λS_λ(c) = c + δ(c)K contains a point z_c ∉ U_t, and M_λf(z_c) ≤ t).
- (P7) Proof of cor:Lp: M_λ ≤ M₁, which is bounded on L^p (1 < p < ∞).
From the literature:
- (L1) Ivanisvili–Jaye–Nazarov (`data/src/P107/main.tex`, Theorem 1 = label mth): for p ∈ (1,∞), n ≥ 1, λ ∈ (0,1] there is
  A(n,p,λ) > 1 with ‖M_λf‖_p ≥ A(n,p,λ)‖f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ) (for every fixed symmetric convex body).
- (L2) Brunn–Minkowski inequality in ℝ^{n−1} (e.g. R. Gardner, Bull. AMS 39 (2002) 355–405, Theorem 4.1): for non-empty compact
  A, B ⊂ ℝ^{n−1} and κ ∈ [0,1], H^{n−1}((1−κ)A + κB)^{1/(n−1)} ≥ (1−κ)H^{n−1}(A)^{1/(n−1)} + κH^{n−1}(B)^{1/(n−1)}.
- (L3) Rademacher's theorem (Lipschitz functions on ℝⁿ are differentiable a.e.).
Nothing from constructor E (unaudited) is used in a proof below; the statements of E quoted in §5 are re-proved in Lemma F5.

## 2. The outside mass of the λ-transport

Throughout, U ⊊ ℝⁿ is open with |U| < ∞, Z = ℝⁿ ∖ U (closed, non-empty), 0 < λ < 1. δ is 1-Lipschitz for ‖·‖ (as K = −K),
δ > 0 exactly on U, and the minimum defining δ is attained. For c ∈ U and θ ∈ ∂K let b_θ(c) = inf{r > 0 : c + rθ ∈ Z} ∈ (0,∞].

**Lemma F1a (rays)** [proved]. (i) (c,θ) ↦ b_θ(c) is lower semicontinuous on U × ∂K, and b_θ(c) ≥ δ(c).
(ii) For c ∈ U, |S_λ(c) ∖ U|/|S_λ(c)| ≤ (1 − λⁿ)σ_K(V(c)), where V(c) = {θ ∈ ∂K : b_θ(c) ≤ δ(c)/λ}.
(iii) Out_λ(U) ≤ (1 − λⁿ)∫_{∂K}|E_θ|dσ_K(θ), where E_θ = {c ∈ U : b_θ(c) ≤ δ(c)/λ}.

*Proof.* (i) The set {r > 0 : c + rθ ∈ Z} is closed in (0,∞) and bounded below by δ(c) > 0 (if c + rθ ∈ Z then
r = ‖(c + rθ) − c‖ ≥ δ(c)), so when b_θ(c) < ∞ the infimum is attained. Hence for R > 0,
{(c,θ) ∈ U × ∂K : b_θ(c) ≤ R} = {(c,θ) ∈ U × ∂K : c + rθ ∈ Z for some r ∈ [0,R]}, which is relatively closed (Z is closed, [0,R]
compact). (ii) Apply (P1) about c to h = 1_{S_λ(c)∖U}. As ‖rθ‖ = r, c + rθ ∈ S_λ(c) iff r ≤ δ/λ (δ = δ(c)), and
|S_λ(c)| = (δ/λ)ⁿ|K|; so |S_λ(c) ∖ U|/|S_λ(c)| = ∫_{∂K}∫₀^{δ/λ}1_Z(c + rθ)nr^{n−1}(λ/δ)ⁿdr dσ_K(θ). For fixed θ,
1_Z(c + rθ) = 0 for r < b_θ(c); so the inner integral is 0 if b_θ(c) > δ/λ, and otherwise at most
∫_{b_θ(c)}^{δ/λ}nr^{n−1}(λ/δ)ⁿdr = 1 − (λb_θ(c)/δ)ⁿ ≤ 1 − λⁿ by (i). (iii) Integrate (ii) over U (Out_λ(U) is given by (P2) with
g = 1_Z) and use Tonelli on the Borel set {(c,θ) : b_θ(c) ≤ δ(c)/λ}. ∎

**Lemma F1b (one-dimensional lemma)** [proved]. Let α < β be real, g : [α,β] → [0,∞) 1-Lipschitz with g(β) = 0, a = −g′
(a.e.; |a| ≤ 1), 0 < λ < 1, −1 < μ < λ, O = {s ∈ (α,β) : g(s) ≥ λ(β − s)}, P = {u ∈ (α,β) : a(u) > μ}. Then
|O| ≤ ((1−μ)/(λ−μ))|P|. (For μ = 2λ − 1 the factor is 2, and it is attained.)

*Proof.* g is absolutely continuous and g(β) = 0, so g(s) = ∫_s^β a. Let s ∈ O, P_s = P ∩ (s,β), N_s = (s,β) ∖ P_s. Since a ≤ 1,
and a ≤ μ on N_s, 0 ≤ g(s) − λ(β − s) = ∫_s^β(a − λ) ≤ (1−λ)|P_s| − (λ−μ)|N_s|. With |N_s| = β − s − |P_s| this gives
|P_s| ≥ κ(β − s), κ = (λ−μ)/(1−μ) ∈ (0,1). So O ⊂ O′ = {s ∈ (α,β) : Γ(s) ≥ 0}, Γ(s) = ∫_s^β(1_P − κ), a continuous function on
[α,β]. If O′ ≠ ∅, let s* = inf O′; then Γ(s*) ≥ 0, i.e. κ(β − s*) ≤ |P ∩ (s*,β)| ≤ |P|, and |O| ≤ |O′| ≤ β − s* ≤ |P|/κ.
Attainment for μ = 2λ − 1: on [β − 3ℓ, β] let a = 1 on (β − ℓ, β) and a = μ elsewhere. Then P = (β − ℓ, β) and
g(s) − λ(β − s) = (1 − λ)(2ℓ − (β − s)) for s ≤ β − ℓ, so O = (β − 2ℓ, β) and |O| = 2|P|. ∎

**Lemma F1c (lines in a fixed direction)** [proved]. For θ ∈ ∂K and y ∈ ℝⁿ let a_θ(y) = limsup_{h→0, h∈ℚ∖{0}}(δ(y) − δ(y + hθ))/h
(Borel in (y,θ): a limit of suprema of countably many continuous functions). For −1 < μ < λ,
|E_θ| ≤ ((1−μ)/(λ−μ))|{y ∈ U : a_θ(y) > μ}|.

*Proof.* Let H be the Euclidean orthogonal complement of θ. The map (x,s) ↦ x + sθ from H × ℝ to ℝⁿ is linear and bijective with
constant Jacobian J_θ > 0, so |A| = J_θ∫_H|{s : x + sθ ∈ A}|dx for Borel A. Fix x ∈ H with |{s : x + sθ ∈ U}| < ∞ (almost every x)
and let g(s) = δ(x + sθ). Since ‖±θ‖ = 1, g is 1-Lipschitz, and {g > 0} = {s : x + sθ ∈ U} is open of finite length, hence a countable
disjoint union of bounded intervals (α_k, β_k) with g(α_k) = g(β_k) = 0. For s ∈ (α_k, β_k) the first point of Z on the ray
x + (s + r)θ, r > 0, is x + β_kθ, so b_θ(x + sθ) = β_k − s and x + sθ ∈ E_θ iff g(s) ≥ λ(β_k − s). Where g is differentiable,
a_θ(x + sθ) = −g′(s). Lemma F1b on each [α_k, β_k], summation over k and integration over x give the claim. ∎

**Theorem F1** [proved]. For every n, K, λ ∈ (0,1), μ ∈ [0,λ) and open U ⊊ ℝⁿ with |U| < ∞, (F1.1) holds:
Out_λ(U) ≤ (1 − λⁿ)((1−μ)/(λ−μ))τ_K(μ)|U|.

*Proof.* By Rademacher (L3) there is a null set N with δ differentiable on U ∖ N. For y ∈ U ∖ N and θ ∈ ∂K,
a_θ(y) = −⟨∇δ(y),θ⟩; and v = −∇δ(y) has h_K(v) ≤ 1, since for w ∈ K, ⟨v,w⟩ = lim_{h→0+}(δ(y) − δ(y + hw))/h ≤ ‖w‖ ≤ 1.
By Lemma F1a(iii), Lemma F1c and Tonelli,
Out_λ(U) ≤ (1 − λⁿ)((1−μ)/(λ−μ))∫_{∂K}|{y ∈ U : a_θ(y) > μ}|dσ_K(θ)
        = (1 − λⁿ)((1−μ)/(λ−μ))∫_{U∖N}σ_K({θ : ⟨−∇δ(y),θ⟩ > μ})dy ≤ (1 − λⁿ)((1−μ)/(λ−μ))τ_K(μ)|U|. ∎

**Lemma F1d (caps of a general body; Brunn)** [proved, citing (L2)]. For 0 ≤ μ ≤ 1 and 0 < s₀ < 1, τ_K(μ) ≤ (1 − s₀μ)/(2(1 − s₀ⁿ)).

*Proof.* Let h_K(v) ≤ 1, v ≠ 0 (for v = 0 the cap is empty), h = h_K(v) ∈ (0,1], A = {θ ∈ ∂K : ⟨v,θ⟩ > μ}, and
C = {rθ : θ ∈ A, s₀ ≤ r ≤ 1}. By (P1) about 0, |C| = (1 − s₀ⁿ)σ_K(A)|K|. Each w = rθ ∈ C lies in K and has ⟨v,w⟩ ≥ s₀⟨v,θ⟩ > s₀μ,
so |C| ≤ |{w ∈ K : ⟨v,w⟩ > τ}| with τ = s₀μ ∈ [0,1). Let φ(u) = H^{n−1}(K ∩ {⟨v,·⟩ = u}) for |u| ≤ h (φ ≡ 1 if n = 1). φ is even
(K = −K). For 0 ≤ u < u′ ≤ h and κ = (u + u′)/(2u′) ∈ (½,1], the section at u contains (1−κ)(K ∩ {⟨v,·⟩ = −u′}) + κ(K ∩ {⟨v,·⟩ = u′})
(convexity), both sections are non-empty and compact with measure φ(u′), so φ(u) ≥ φ(u′) by (L2): φ is non-increasing on [0,h].
By the coarea formula for w ↦ ⟨v,w⟩, |{w ∈ K : ⟨v,w⟩ ∈ I}| = |v|^{−1}∫_I φ; the mean of a non-increasing function over [τ,h] is at
most its mean over [0,h]; and |K| = 2|v|^{−1}∫₀^hφ. Hence for τ ≤ h,
|{w ∈ K : ⟨v,w⟩ > τ}| ≤ ((h − τ)/(2h))|K| ≤ ((1 − τ)/2)|K| (as h ≤ 1), and the set is empty for τ > h. So (1 − s₀ⁿ)σ_K(A) ≤ (1 − s₀μ)/2. ∎

**Lemma F1e (caps of the ball)** [proved]. For the Euclidean unit ball B ⊂ ℝⁿ and 0 ≤ μ ≤ 1/√2, τ_B(μ) ≤ (1 − μ²)^{n/2} ≤ e^{−nμ²/2}.
*Proof.* h_B(v) = |v|, and σ_B is the normalised surface measure on S^{n−1}. If 0 < |v| ≤ 1, then ⟨v,θ⟩ > μ implies
⟨v/|v|,θ⟩ > μ, so by rotation invariance it suffices to bound σ_B(A), A = {θ : θ₁ > μ}. For w = rθ, 0 ≤ r ≤ 1, θ ∈ A:
|w − μe₁|² = r² − 2μrθ₁ + μ² ≤ r² − 2μ²r + μ², a convex function of r with values μ² and 1 − μ² at r = 0, 1; as μ² ≤ ½ it is
≤ 1 − μ². So the cone {rθ : θ ∈ A, r ≤ 1}, of volume σ_B(A)|B|, lies in the ball of radius √(1−μ²) about μe₁. ∎
(The bound e^{−nμ²/2} is K. Ball's Lemma 2.2 in *An elementary introduction to modern convex geometry*, 1997; the proof above is
that proof.)

**Lemma F1f (caps of the cross-polytope)** [proved]. For K = B₁ⁿ = {‖x‖₁ ≤ 1} and 0 < μ ≤ 1, τ_K(μ) ≤ e^{−nμ²/32} + (√e/2)ⁿ.
*Proof.* h_K(v) = ‖v‖_∞. Each facet F_ε = {x : ε_ix_i ≥ 0 ∀i, Σε_ix_i = 1} (ε ∈ {±1}ⁿ) is at Euclidean distance n^{−1/2} from 0, so the
cone over a Borel A ⊂ F_ε has volume n^{−3/2}H^{n−1}(A): σ_K restricted to F_ε is proportional to H^{n−1}, with mass 2^{−n} by symmetry.
The normalised H^{n−1} on the simplex {x ≥ 0, Σx_i = 1} is the law of (E_i/S)_{i≤n}, E_i i.i.d. standard exponential,
S = ΣE_i (Dirichlet(1,…,1)). Hence σ_K is the law of θ = (ε_iE_i/S)_i with independent uniform signs ε_i. Let ‖v‖_∞ ≤ 1.
{⟨v,θ⟩ > μ} ⊂ {Σv_iε_iE_i > μn/2} ∪ {S < n/2}. For 0 < s ≤ ½, E exp(sv_iε_iE_i) = ½(1/(1 − sv_i) + 1/(1 + sv_i)) = 1/(1 − s²v_i²)
≤ e^{2s²v_i²} (as −log(1 − x) ≤ 2x for 0 ≤ x ≤ ½, by convexity and log 2 < 1). Chebyshev's exponential inequality with s = μ/8 gives
P(Σv_iε_iE_i > μn/2) ≤ exp(2ns² − sμn/2) = e^{−nμ²/32}; and P(S < n/2) ≤ e^{n/2}E e^{−S} = (√e/2)ⁿ. ∎

**Corollary F1 (the three cases)** [proved].
(a) Every K: Out_λ(U) ≤ ω(λ)|U|, ω(λ) = (1−λ)(1+2λ) for ½ ≤ λ ≤ 1, ω(λ) = 1 for 0 < λ < ½; always Out_λ(U) ≤ 3(1−λ)|U|.
    (For λ = 1, Out₁(U) = 0 because S₁(c) ∖ U ⊂ c + δ(c)∂K is a null set; paper, second proof of thm:everyp.)
(b) Euclidean ball: Out_λ(U) ≤ ω_B(n,λ)|U|, ω_B(n,λ) := ((2−λ)/λ)(1 − λ²/4)^{n/2} ≤ ((2−λ)/λ)e^{−nλ²/8}.
(c) Cross-polytope: Out_λ(U) ≤ ((2−λ)/λ)(e^{−nλ²/128} + (√e/2)ⁿ)|U|.
*Proof.* (a) For λ ≥ ½, Theorem F1 with μ = 2λ − 1 ∈ [0,λ) and Lemma F1d with s₀ = λ: the bound is
(1−λⁿ)·2·(1 − λμ)/(2(1−λⁿ)) = 1 − λμ = 1 + λ − 2λ² = (1−λ)(1+2λ) ≤ 3(1−λ). For λ < ½, Out_λ(U) ≤ ∫ρ = |U| ≤ 2(1−λ)|U| by (P2).
(b), (c): Theorem F1 with μ = λ/2 (factor (1 − λ/2)/(λ/2) = (2−λ)/λ, and 1 − λⁿ ≤ 1), and Lemmas F1e (λ/2 ≤ 1/√2), F1f. ∎

Remarks. (1) No regularity, connectedness or boundedness of U is used. (2) The loss in (a) is a factor ≈ 6 near λ = 1: the cube in
the cube has Out_λ/|U| → (1−λ)/(1+λ) as n → ∞ (constructor E's E9(b), unaudited; §6 agrees within the Monte Carlo error ±0.002). Optimising μ in (a) gives
≈ 2.91(1−λ) near λ = 1 (not pursued). (3) For bodies whose cone measure has flat caps (cubes, cylinders K' × [−1,1]), τ_K(μ) does
not tend to 0: for the cube and v = e₁, σ{θ₁ > μ} = (1 − 1/n)(1−μ)/2 + 1/(2n). This is exactly the cube-in-cube mechanism.

**Proposition F3 (the order 1 − λ is sharp)** [proved]. K = [−1,1]ⁿ, U = (−1,1)ⁿ, λ ∈ (0,1]: Out_λ(U) ≥ ½(1−λ)|U|.
*Proof.* For c ∈ U, δ(c) = 1 − ‖c‖_∞ =: d. Pick i with |c_i| = ‖c‖_∞, say c_i ≥ 0. The points y ∈ S_λ(c) = c + (d/λ)[−1,1]ⁿ with
y_i − c_i > d have y_i > 1, so lie outside U; they form a slab of relative volume (d/λ − d)/(2d/λ) = (1−λ)/2. Integrate over c. ∎

## 3. Gains

**Lemma F2a (L² bound for the λ-transport)** [proved; lem:L2cov of the paper, verbatim for S_λ]. If ‖M₀^K g‖₂ ≤ A‖g‖₂ for all g ∈ L²,
then ∫ρ_{U,K,λ}² ≤ A²|U| for every open U ⊊ ℝⁿ with |U| < ∞ and λ ∈ (0,1].
*Proof.* S_λ(c) is a dilate of K centred at c, so ⟨g⟩_{S_λ(c)} ≤ M₀g(c) for g ≥ 0 (M₀g is lower semicontinuous, hence Borel). With
ρ_N = min(ρ,N), g = ρ_N ∈ L² (∫ρ_N² ≤ N|U|), and by (P2) and Cauchy–Schwarz on U:
∫ρ_N² ≤ ∫gρ = ∫_U⟨g⟩_{S_λ(c)}dc ≤ ∫_U M₀g ≤ |U|^{1/2}A(∫ρ_N²)^{1/2}. Divide, and let N → ∞ (monotone convergence). ∎

**Theorem F2** [proved]. Let K ⊂ ℝⁿ be a centrally symmetric convex body, λ ∈ (0,1], 1 < p < ∞, γ = γ_n(λ), A = A_K, and let
ω ≥ 0 be such that Out_λ(U) ≤ ω|U| for every open U ⊊ ℝⁿ with |U| < ∞. If ε := γ/(p−1) − ω > 0, then for every 0 ≤ f ∈ L^p(ℝⁿ)
  ‖M_λf‖_p^p ≥ (1 + min{1, ε²/(4A² + 2ωε)})‖f‖_p^p.                                                       (F2.1)
*Proof.* By (P5) take f ∈ C_c^+, f ≠ 0. Put G = M_λf, T = max f, and for t > 0: U_t = {G > t}, Z_t = ℝⁿ ∖ U_t, E_t = {f > t},
Φ(t) = ∫(f − t)₊, ρ_t = ρ_{U_t,K,λ}, I(t) = ∫_{U_t}(t − f)₊².
(a) G ≥ f everywhere: for x ∈ ℝⁿ and r > 0, x ∈ λ(x + rK), and ⟨f⟩_{x+rK} → f(x) as r → 0 (f continuous). ‖G‖_p < ∞ by (P7), so
|U_t| < ∞. For t ≥ T, G ≤ T ≤ t (averages of f are ≤ T), so U_t = ∅ and Φ(t) = 0. For 0 < t < T, U_t is open (P6), contains
E_t ≠ ∅, and U_t ≠ ℝⁿ.
(b) One level, 0 < t < T. By (P6) and (P2), ∫fρ_t = ∫_{U_t}⟨f⟩_{S_λ(c)}dc ≤ t|U_t| = t∫ρ_t < ∞, so ∫(f − t)₊ρ_t ≤ ∫(t − f)₊ρ_t.
The left side is ≥ γΦ(t): (f − t)₊ vanishes off E_t ⊂ U_t and ρ_t ≥ γ on U_t (P3). On Z_t, 0 ≤ f ≤ G ≤ t, so (t − f)₊ ≤ t and
∫_{Z_t}(t − f)₊ρ_t ≤ t·Out_λ(U_t) ≤ ωt|U_t|. On U_t, Cauchy–Schwarz and Lemma F2a give ∫_{U_t}(t − f)₊ρ_t ≤ A|U_t|^{1/2}I(t)^{1/2}. So
  γΦ(t) ≤ A|U_t|^{1/2}I(t)^{1/2} + ωt|U_t|  for every t > 0 (trivially for t ≥ T).                         (F2.2)
(c) Levels. Multiply (F2.2) by t^{p−2} and integrate over t > 0. By Tonelli and ∫₀^a t^{p−2}(a − t)dt = a^p/(p(p−1)),
∫t^{p−2}Φ = ‖f‖_p^p/(p(p−1)); by the layer cake formula ∫t^{p−1}|U_t| = ‖G‖_p^p/p. Writing t^{p−2} = t^{(p−1)/2}t^{(p−3)/2} and using
Cauchy–Schwarz in t, ∫t^{p−2}|U_t|^{1/2}I(t)^{1/2}dt ≤ (‖G‖_p^p/p)^{1/2}(∫t^{p−3}I(t)dt)^{1/2}, and by Tonelli (x ∈ U_t iff t < G(x);
(t − f(x))₊ > 0 iff t > f(x); (t − f(x))² ≤ t² for 0 ≤ f(x) ≤ t)
∫t^{p−3}I(t)dt = ∫dx∫_{f(x)}^{G(x)}t^{p−3}(t − f(x))²dt ≤ ∫dx∫_{f(x)}^{G(x)}t^{p−1}dt = (‖G‖_p^p − ‖f‖_p^p)/p.
With X = ‖G‖_p^p/‖f‖_p^p ≥ 1, after multiplying by p/‖f‖_p^p:
  γ/(p−1) ≤ A√(X(X−1)) + ωX.                                                                                (F2.3)
(d) If X ≥ 2, X − 1 ≥ 1. If X < 2, put y = √(X−1); then √(X(X−1)) ≤ √2·y and ωX = ω + ωy², so (F2.3) gives ε ≤ √2Ay + ωy².
Hence y ≥ y₀ = 2ε/(√2A + √(2A² + 4ωε)) (the non-negative root of ωy² + √2Ay = ε). By √(2A² + 4ωε) ≤ √2A + 2√(ωε) and
(a + b)² ≤ 2a² + 2b², (√2A + √(2A² + 4ωε))² ≤ 16A² + 8ωε, so X − 1 ≥ y₀² ≥ 4ε²/(16A² + 8ωε) = ε²/(4A² + 2ωε). ∎

Remarks. (1) For λ = 1, ω = 0 and (F2.1) is Theorem E(a) of the paper with a weaker constant. (2) (F2.3) shows what the method
can give: nothing once (p − 1)ω ≥ γ. (3) The proof uses Theorem F1 only through the number ω, at every level set U_t.

**Corollary F2′ (every body: the range p < p_F(λ))** [proved, citing (P4)]. Let λ ∈ (0,1], ω(λ) as in Corollary F1(a),
p_F(λ) = 1 + λ/((1+λ)ω(λ)) (= ∞ for λ = 1) and ε_*(λ,p) = λ/((1+λ)(p−1)) − ω(λ). For 1 < p < p_F(λ), every n and every K,
  c_K(n,p,λ) ≥ 1 + min{1, ε_*²/(4A₀² + 2ω(λ)ε_*)} > 0,  ε*_K(n,p,λ) ≥ (1 + min{1, ε_*²/(4A₀² + 2ω(λ)ε_*)})^{1/p} − 1 > 0.
*Proof.* Theorem F2 with ω = ω(λ) (Corollary F1(a)); γ_n(λ) > λ/(1+λ) gives ε ≥ ε_* > 0; ε ↦ ε²/(4A² + 2ωε) is increasing;
A_K ≤ A₀ (P4). ∎
Consequences [proved]. (i) p_F(λ) > 1 + λ ⟺ (1−λ)(1+λ)(1+2λ) < 1 ⟺ 2λ² + λ − 2 > 0 ⟺ λ > (√17−1)/4 = 0.7808…; so for these λ the
dimension-free range exceeds that of Theorem D(c) of the paper (p < 1 + λ). Values: p_F(0.8) = 1.85…, p_F(0.9) = 2.69…,
p_F(0.95) = 4.36…, p_F(0.99) = 17.7…; p_F(λ) − 1 ∼ 1/(6(1−λ)) as λ → 1. (ii) For p > 1 let F_p(λ) = (1−λ)(1+λ)(1+2λ)(p−1) − λ
(continuous, F_p(1) = −1) and λ_p = max({λ ∈ [½,1] : F_p(λ) ≥ 0} ∪ {½}) < 1. Then F_p < 0, i.e. p < p_F(λ), on (λ_p, 1], so
inf_{n,K}ε*_K(n,p,λ) > 0 for all λ ∈ (λ_p, 1]; and 1 − λ_p ∼ 1/(6(p−1)) as p → ∞. Previously (Remark rem:thresholds of the paper) the threshold for large p was
λ > 1 − (2/(np))log(1 + x_p) + O(n^{−2}), which tends to 1 as n → ∞. (iii) This is constructor E's Proposition E9(c) without its
hypothesis (OM_C), with a direct proof and different constants.

**Theorem F4 (no decay in n for balls and cross-polytopes, every λ ∈ (0,1], every p > 1)** [proved, citing (P4) and (L1)].
(a) Let K_n be the Euclidean unit ball of ℝⁿ. For λ ∈ (0,1] and 1 < p < ∞ put ε_B = λ/(2(1+λ)(p−1)) and
n₀(p,λ) = (8/λ²)·log₊(4(1+λ)(p−1)/λ²). For every n ≥ n₀(p,λ),
  c_ball(n,p,λ) ≥ 1 + min{1, ε_B²/(4A₀² + 2ε_B²)}.
For n < n₀(p,λ), c_ball(n,p,λ) ≥ A(n,p,λ)^p > 1 by (L1). Hence inf_{n≥1}ε*_ball(n,p,λ) > 0.
(b) The same conclusion holds for the cross-polytopes B₁ⁿ, with n₀ chosen so that ((2−λ)/λ)(e^{−nλ²/128} + (√e/2)ⁿ) ≤ ε_B.
(c) More generally, let (K_j) be centrally symmetric convex bodies, K_j ⊂ ℝ^{n_j}, n_j → ∞, with τ_{K_j}(μ) → 0 as j → ∞ for every
fixed μ ∈ (0,1). Then for every λ ∈ (0,1] and p > 1, inf_j ε*_{K_j}(n_j,p,λ) > 0.
*Proof.* (a) λ = 1 is Theorem E of the paper; let λ < 1. Let n ≥ n₀. Then e^{−nλ²/8} ≤ λ²/(4(1+λ)(p−1)), so by Corollary F1(b)
ω_B(n,λ) ≤ ((2−λ)/λ)·λ²/(4(1+λ)(p−1)) ≤ λ/(2(1+λ)(p−1)) = ε_B, using 2 − λ ≤ 2. Since γ_n(λ) > λ/(1+λ),
ε = γ_n(λ)/(p−1) − ω_B(n,λ) ≥ λ/((1+λ)(p−1)) − ε_B = ε_B > 0, and Theorem F2 with ω = ω_B(n,λ) ≤ ε_B gives
X − 1 ≥ min{1, ε²/(4A² + 2ωε)} ≥ min{1, ε_B²/(4A₀² + 2ε_B²)} (the bound is increasing in ε and decreasing in ω; A ≤ A₀). For the
finitely many n < n₀, (L1) gives ε*_ball(n,p,λ) ≥ A(n,p,λ) − 1 > 0. (b) Identical, with Corollary F1(c). (c) Identical, with
Theorem F1 at μ = λ/2: ω_j := ((2−λ)/λ)τ_{K_j}(λ/2) → 0, so ω_j ≤ ε_B for large j; (L1) for each of the finitely many other j. ∎
(The Besicovitch-based constant of (L1) enters only through finitely many dimensions; the dimension-free part of the argument does
not use any covering lemma, in line with the forbidden-routes list of NOTE.md.)

Remarks. (1) Theorem F4(a) answers question (a) of the problem for Euclidean balls: for every fixed λ ∈ (0,1] and p > 1 there is
no decay in n. It does not determine whether ε*_ball(n,p,λ) stays bounded or grows (the paper's Theorem H(b) gives only the upper
bound ϑ_n(λ) − 1 for p > n/(n−2), which grows exponentially in n for fixed λ; constructor E's E2, unaudited, suggests growth).
(2) The quantitative constant for small n is the one of (L1), which decays exponentially in n through the Besicovitch constant;
the theorem uses it only for n < n₀(p,λ) = O(λ^{−2}log(p/λ)). (3) For λ → 0 with n fixed, F4 says nothing (n₀ → ∞); this is
consistent with the paper's Theorem H(b) (ε*_ball(n,p,λ) ≤ ϑ_n(λ) − 1 → 0 as λ → 0 for n ≥ 3, p > n/(n−2)). For balls F4(a)
gives a gain once n ≳ λ^{−2}log(p/λ), i.e. for λ ≳ √(log n / n) at fixed p, while H(b) is non-trivial only for λ ≲ 1/n.
(4) The cone measures of balls and cross-polytopes are "flat-cap free"; the cube is not (Remark (3) after Corollary F1), and for
cubes the conclusion of F4 is open for p ≥ p_F(λ).

## 4. Cubes: re-derived facts (from constructor E) used in the discussion

**Lemma F5** [proved]. Let K = [−1,1]ⁿ (axis-parallel cubes), 0 < λ < 1, p > 1.
(a) On ℝ: M_λ1_{[0,1]}(x) = (1+λ)/(2x) for x ≥ 1, (1+λ)/(2(1−x)) for x ≤ 0, and 1 on (0,1); so
    ‖M_λ1_{[0,1]}‖_p^p = 1 + 2((1+λ)/2)^p/(p−1). For every n, c_cube(n,p,λ) ≤ c_cube(1,p,λ) ≤ 1 + 2((1+λ)/2)^p/(p−1).
(b) Q = [−1,1]ⁿ: M_λ1_Q ≤ (1+λ)/2 on ℝⁿ ∖ Q, and M_λ1_Q = 1 on int Q. So for (1+λ)/2 ≤ t < 1: U_t = int Q, D(t) = |U_t ∖ E_t| = 0
    and Φ(t) = (1−t)|Q| > 0.
*Proof.* (a) Let x ≥ 1, S = [c − r, c + r], |x − c| ≤ λr. Then c + r ≥ x + (1−λ)r ≥ 1, and c − r ≥ x − (1+λ)r, so
|S ∩ [0,1]| ≤ min{1, (1 − x + (1+λ)r)₊}. If r ≤ x/(1+λ): ⟨1_{[0,1]}⟩_S ≤ (1+λ)/2 − (x−1)/(2r) ≤ (1+λ)/2 − (x−1)(1+λ)/(2x) = (1+λ)/(2x).
If r > x/(1+λ): ⟨1_{[0,1]}⟩_S ≤ 1/(2r) < (1+λ)/(2x). Equality for r = x/(1+λ), c = r (then S = [0, 2r] ⊃ [0,1], |x − c| = λr).
The case x ≤ 0 follows by y ↦ 1 − y; small intervals give 1 on (0,1). Then ‖M_λ1_{[0,1]}‖_p^p = 1 + 2∫₁^∞((1+λ)/(2x))^pdx.
Monotonicity in n: the proof of Theorem A of the paper (sec:cubes) applies verbatim with M_λ in place of M₁: for a cube S = Q × I of
ℝ^{n+1}, λS = λQ × λI (ℓ^∞ norm), so (x,y) ∈ λS implies x ∈ λQ and ⟨F_T⟩_S ≤ ⟨f⟩_Q ≤ M_λ^{(n)}f(x) (slab); on the caps,
M_λF_T ≤ M₁F_T and the paper's cap estimate o(T) applies unchanged. So c_cube(n+1,p,λ) ≤ R^{(n)}_{p,λ}(f) for bounded f with compact
support, hence ≤ c_cube(n,p,λ) by (P5) and dilation/translation invariance.
(b) Let x ∉ Q, say x_i > 1, and S = c + r[−1,1]ⁿ with x ∈ λS. Then c_i ≥ x_i − λr > 1 − λr, so the fraction of S in Q is at most the
fraction of [c_i − r, c_i + r] in [−1,1], which is ≤ (1 − (c_i − r))₊/(2r) < (1+λ)r/(2r) = (1+λ)/2. Small cubes centred in int Q
give 1. Since |∂Q| = 0, for (1+λ)/2 ≤ t < 1, U_t = int Q and E_t = int Q. ∎

## 5. Target 2 for cubes: what remains

Throughout this section K = [−1,1]ⁿ, Q = [−1,1]ⁿ, 0 < λ < 1, and for f ∈ C_c^+ we keep the notation of the proof of Theorem F2,
with B(t) := ∫_{Z_t}(t − f)₊ρ_t (the outside part of the transport inequality; B(t) ≤ t·Out_λ(U_t)).

**5.1 The limit of Theorem F2 for cubes** [proved]. By Proposition F3, every admissible ω in Theorem F2 satisfies ω ≥ ½(1−λ), so
Theorem F2 is void for p ≥ 1 + 2γ_n(λ)/(1−λ) (in particular for p ≥ 1 + 2/(1−λ)). The reason is structural (Lemma F5(b)): for
f = 1_Q (or a continuous approximation) and t ∈ [(1+λ)/2, 1), f = 1 > t on U_t = int Q, so D(t) = 0 and I(t) = 0, and the transport
inequality at level t is γ(1−t)|Q| ≤ B(t); no quantity of level t other than t|U_t| is available to pay for B(t). These levels carry
almost all of J for large p: ∫_{(0,(1+λ)/2)}t^{p−2}Φ(t)dt ≤ |Q|((1+λ)/2)^{p−1}/(p−1) = p((1+λ)/2)^{p−1}J (Φ ≤ |Q|, J = |Q|/(p(p−1))).
So any argument that bounds B(t) by quantities of the same level t is limited to (p − 1)ω < γ. The gain must be taken from lower
levels, where the outer layer of U_t appears.

**Lemma F6 (outer layer of the cube indicator)** [proved]. For 0 < s < (1+λ)/2, D(s) = |{M_λ1_Q > s} ∖ Q| ≥ ((1+λ) − 2s)|Q|, in every
dimension. Consequently ‖M_λ1_Q‖_p^p ≥ (1 + (1+λ)((1+λ)/2)^p/(p+1))|Q| for every n and p > 1.
*Proof.* Let x = (1 + η, x′) with x′ ∈ (−1,1)^{n−1} (for n = 1, x = 1 + η), r := min_{j≥2}(1 − |x_j|) (r := 1 if n = 1), so 0 < r ≤ 1,
and let S = c + r[−1,1]ⁿ with c = (1 + η − λr, x′). Then x − c = λre₁, so x ∈ λS. In the coordinates j ≥ 2, [x_j − r, x_j + r] ⊂ [−1,1].
In the first coordinate, [c₁ − r, c₁ + r] = [1 + η − (1+λ)r, 1 + η + (1−λ)r], whose left end is ≥ −1 (as r ≤ 1) and right end is > 1, so
its intersection with [−1,1] has length ((1+λ)r − η)₊. Hence M_λ1_Q(x) ≥ ⟨1_Q⟩_S = (1+λ)/2 − η/(2r) for 0 < η ≤ (1+λ)r, which is
> s when η < ((1+λ) − 2s)r. The regions {x : x_i > 1 (resp. x_i < −1), |x_j| < 1 for j ≠ i} (2n of them) are disjoint and lie outside Q,
and by symmetry each contains a set of measure ∫_{(−1,1)^{n−1}}((1+λ) − 2s)min_{j}(1 − |x_j|)dx′ = ((1+λ) − 2s)2^{n−1}·(1/n) of
points of U_s (if u_j are independent and uniform on (−1,1), then 1 − |u_j| are uniform on (0,1) and E min_{j≤n−1}(1 − |u_j|) = 1/n).
Summing over the 2n regions, D(s) ≥ ((1+λ) − 2s)2ⁿ = ((1+λ) − 2s)|Q|. Finally, by the layer cake formula,
‖M_λ1_Q‖_p^p − |Q| = ∫₀^∞pt^{p−1}D(t)dt ≥ |Q|∫₀^{(1+λ)/2}pt^{p−1}((1+λ) − 2t)dt = |Q|((1+λ)/2)^p(1+λ)/(p+1). ∎
So the cube indicator gains with the exact exponential rate ((1+λ)/2)^p that Lemma F5(a) shows cannot be beaten (for the interval,
1 + 2((1+λ)/2)^p/(p−1)); and at every level t < 1 the outside part is paid by the level θt = (1+λ)t/4:
B(t) ≤ t·Out_λ(U_t) ≤ 3(1−λ)t(|Q| + D(t)) ≤ 3(1−λ)((3+λ)/(1+λ))·tD(θt), using Corollary F1(a), D non-increasing (E_s = Q for
s < 1) and |Q| ≤ D(θt)/((1+λ) − 2θt) ≤ 2D(θt)/(1+λ). [proved]
(For every K and every indicator 1_E the same two-level bound holds with θ < γ: by Theorem D(d) of the paper |U_{θt}| ≥ (γ/θ)|E| for
t < 1, so D(θt) ≥ (γ/θ − 1)|E| and B(t) ≤ ω(λ)t(|E| + D(t)) ≤ ω(λ)(γ/(γ−θ))tD(θt) [proved]; for indicators the gain for all p is
anyway Theorem D(d).)

**Proposition F7 (two-level absorption at a fixed ratio is false)** [proved]. For every θ ∈ (0,1), C < ∞ and n ≥ 1 there are a
function f ∈ C_c^+(ℝⁿ) and a set of levels t of positive measure such that
  B(t) > (γ/2)Φ(t) + C t D(θt) + A_K|U_t|^{1/2}I(t)^{1/2}.                                                   (TLA_θ fails)
So no proof of the all-p statement for cubes can pay the outside mass at level t by the level θt alone (as the cube indicator does).
*Proof.* Fix θ, C, n. Choose ε₁ > 0 with h := θ(1 + ε₁) < 1, R ≥ 3 large (below), η ∈ (0,1) small (below), and let W = RQ,
Q_η = {dist_∞(·,Q) ≤ η} = (1+η)Q, W_η = {dist_∞(·,W) ≤ η} = (R+η)Q. Let φ_Q(x) = (1 − dist_∞(x,Q)/η)₊, φ_W(x) = (1 − dist_∞(x,W)/η)₊
(continuous, = 1 on Q resp. W, = 0 off Q_η resp. W_η) and f = max(φ_Q, hφ_W) ∈ C_c^+. Then f = 1 on Q, h ≤ f ≤ 1 on W, f = 0 off W_η,
and f ≤ h1_{W_η} + (1−h)1_{Q_η} (as Q_η ⊂ W).
(i) U_t for t ∈ (t₀, 1), t₀ := h + (1−h)(1+λ)/2 < 1: int Q ⊂ U_t (G ≥ f = 1 on Q), and outside Q_η, by Lemma F5(b) applied to the
cube Q_η, M_λf ≤ h + (1−h)M_λ1_{Q_η} ≤ t₀ < t; so int Q ⊂ U_t ⊂ Q_η.
(ii) Lower bound for B(t). For c ∈ int Q put d = 1 − ‖c‖_∞ and pick i with |c_i| = ‖c‖_∞, say c_i ≥ 0. By (i), d ≤ δ(c) ≤ d + η. The part
of S_λ(c) = c + (δ/λ)Q beyond the hyperplane y_i = 1 + η lies outside Q_η, where f ≤ h, and its relative volume is
½ − λ(d + η)/(2δ) ≥ (1−λ)/2 − λη/(2d) ≥ (1−λ)/4 when d ≥ 2λη/(1−λ). By (P2) with g = (t − f)₊1_{ℝⁿ∖Q_η} ≥ (t − h)1_{ℝⁿ∖Q_η},
B(t) ≥ (t − h)((1−λ)/4)|{c ∈ Q : d ≥ 2λη/(1−λ)}| = (t − h)((1−λ)/4)(1 − 2λη/(1−λ))ⁿ|Q|.
(iii) Upper bounds for the right side. Φ(t) ≤ (1−t)|Q_η| (f ≤ h < t off Q_η, f ≤ 1). I(t) ≤ t²|Q_η ∖ Q| (f = 1 > t on Q) and
|U_t| ≤ |Q_η|. For D(θt): since h > θt (t < 1), E_{θt} ⊃ W. Let x ∉ W_η, and S = c + rQ with x ∈ λS and S ∩ Q_η ∋ y. Then
R ≤ ‖x‖_∞ ≤ ‖x − c‖_∞ + ‖c − y‖_∞ + ‖y‖_∞ ≤ (1+λ)r + 1 + η, so r ≥ (R − 2)/(1+λ) and ⟨1_{Q_η}⟩_S ≤ ((1+η)/r)ⁿ ≤ ((1+η)(1+λ)/(R − 2))ⁿ =: ε₂.
Hence M_λf(x) ≤ hM_λ1_{W_η}(x) + (1−h)ε₂ ≤ h(1+λ)/2 + ε₂ (Lemma F5(b) for the cube W_η). If θt > h(1+λ)/2 + ε₂, such x are not in
U_{θt}, so U_{θt} ∖ E_{θt} ⊂ W_η ∖ W and D(θt) ≤ ((R+η)ⁿ − Rⁿ)|Q|.
(iv) Choice of parameters. Let t₁ = max{t₀, (1+ε₁)(1+λ)/2 + ε₂/θ} and require t₁ < 1 (choose ε₁ small, then R large so that ε₂ is
small). For t ∈ (t₁, 1), (ii) and (iii) give, as η → 0 with all else fixed: B(t)/|Q| ≥ (t − h)(1−λ)/4 − o(1) ≥ (1−h)(1+λ)(1−λ)/8 − o(1)
(as t − h ≥ t₀ − h = (1−h)(1+λ)/2), while the right side of (TLA_θ) divided by |Q| is ≤ (γ/2)(1−t)(1+η)ⁿ + Ct((R+η)ⁿ − Rⁿ)
+ A_K t((1+η)ⁿ((1+η)ⁿ − 1))^{1/2} = (γ/2)(1−t) + o(1), uniformly in t ∈ [0,1]. Fix a compact interval of levels inside
(max{t₁, 1 − (1−h)(1+λ)(1−λ)/(8γ)}, 1); for η small enough, (TLA_θ fails) holds at every t in it. ∎
Interpretation. At the levels t close to 1 the outside mass of the small cube is paid only at levels below ≈ h(1+λ)/2 ≈ θ(1+λ)/2,
where the outer layer of the pedestal W appears (Lemma F6 for W): the payment level ratio is θ(1+λ)/2 < θ, and stacking k pedestals
pushes it to ≈ θ^k. On the other hand each pedestal carries its own share of J, so this does not produce a decaying family: a
self-similar staircase f = Σ_k q^k1_{Q_k∖Q_{k−1}} (|Q_k| = V^k, q^pV < 1) has, by the computation of Lemma F6 at each step, a gain
of order (1−q)p(1 − (1−q)(1−λ)/2)^{p−1}/(1 − 1/V) relative to ‖f‖_p^p, bounded below independently of n [open; heuristic computation,
not written out]. This is why we expect a positive answer for cubes, with a gain of exponential type in p.

**5.2 Smallest missing lemma (ML_p, integrated absorption of the outside mass)** [open]. For K = [−1,1]ⁿ (or any K), λ ∈ (0,1) and
p > 1 there is C = C(λ,p) < ∞ such that for every n and every f ∈ C_c^+, with X = ‖M_λf‖_p^p/‖f‖_p^p,
  ∫₀^∞ t^{p−2}B(t)dt ≤ (γ/2)J + C(X − 1)‖f‖_p^p.                                                               (ML_p)
Why it suffices [proved, conditional on (ML_p)]: integrating step (b) of the proof of Theorem F2 without bounding B gives
γJ ≤ A_K(‖G‖_p^p/p)^{1/2}((‖G‖_p^p − ‖f‖_p^p)/p)^{1/2} + ∫t^{p−2}B; with (ML_p), γ/(2p(p−1)) ≤ (A_K/p)√(X(X−1)) + C(X − 1), hence
X − 1 ≥ min{1, γ²/(32A₀²(p−1)²), γ/(4Cp(p−1))} (if X < 2, one of the two terms is ≥ γ/(4p(p−1)); √(X(X−1)) ≤ √2√(X−1)).
What is known about (ML_p) [proved]: (i) it holds for p ≤ 1 + γ/(2ω(λ)) with C = ω/p (Corollary F1(a): ∫t^{p−2}B ≤ ω‖G‖_p^p/p);
(ii) it holds for flat-cap-free bodies in large dimension (Corollary F1(b,c)); (iii) its two-level, per-level strengthening holds
for indicators and for the cube indicator (Lemma F6 and the remark after it) but is false in general (Proposition F7), so a proof
must use all levels below t, as the staircase does. A natural route: decompose B(t) according to the level s(y) = M_λf(y) of the
outside points y ∈ S_λ(c) ∖ U_t, and show that the transport mass that lands at points of level ≤ θ^k t is at most C₁ν^k t|U_t| with ν
small enough that the resulting series against t^{p−2} converges (it requires ν < θ^p up to constants, consistent with the
exponential rate in Lemma F5(a)).
Why iterating the level-set inequality is not enough [proved, a computation]: Theorem D(b) of the paper at a lower level s = θt gives
t·m(t) ≤ ∫_{U_{θt}}f ≤ (θt/γ)(m(θt) + D(θt)), so the term ωt m(t) of B(t) ≤ ωt(m(t) + D(t)) is bounded by (ωθ/γ)t(m(θt) + D(θt)).
Against t^{p−2}, the m(θt)-part costs (θ^{1−p}/γ)·ω‖f‖_p^p/p, more than the original ω‖f‖_p^p/p since θ^{1−p}/γ > 1, and iteration
gives a divergent geometric series (ratio θ^{1−p}/γ). So the level-set inequality alone cannot pay the outside mass for large p.

### 5.3 Summary of question (a) after this pass
- Every K, fixed λ ∈ (0,1): no decay in n for p < max{1 + λ, p_F(λ)} (Theorem D(c) of the paper and Corollary F2′); open for
  larger p. For cubes, ε*_cube(n,p,λ) is non-increasing in n and at most 2((1+λ)/2)^p/(p(p−1)) (Lemma F5(a)), so it converges to a
  limit ε*_cube(∞,p,λ) ∈ [0, 2((1+λ)/2)^p/(p(p−1))]; the limit is positive for p < max{1 + λ, p_F(λ)} [proved], and its positivity
  for larger p is exactly the open part of question (a) for cubes.
- Balls and cross-polytopes (and every flat-cap-free family): no decay in n, for every λ ∈ (0,1] and every p > 1 (Theorem F4).
- Indicators, every K: no decay (Theorem D(d) of the paper).

## 6. Numerics (evidence only)

Script `code_F/check_F1_outside_mass.py` (numpy, one thread, nice 10, 21 s); output `code_F/check_F1_outside_mass_output.txt`.
All items [numerical]. Monte Carlo with 2·10⁵ samples per case: c uniform in U, y uniform in S_λ(c); the estimate is P(y ∉ U).
(A) Cube in cube, n ∈ {1, 2, 5, 20, 200}: Out_λ/((1−λ)|U|) = 0.60–0.67 (λ = 0.5), 0.54–0.57 (0.75), 0.52–0.54 (0.9), 0.50–0.52 (0.99),
    against the limit 1/(1+λ) = 0.667, 0.571, 0.526, 0.503 of E9(b) and the proved bound ω(λ)/(1−λ) = 1 + 2λ ∈ [2, 2.98].
(B) Euclidean ball K: U = ball: Out_λ/|U| = 0.29, 0.18, 0.015, 0.000 at n = 2, 5, 20, 100 (λ = 0.5); 0.026, 0.002, 0 (λ = 0.9);
    U = cube: 0.26, 0.13, 0.009, 0.000 (λ = 0.5). Exponential decay in n, as Corollary F1(b) predicts (the proved rate λ²/8 is weak).
(C) Cube K with U = Euclidean ball or U = cross-polytope, and cross-polytope K with U = cube: Out_λ/|U| ≤ 0.22 at n = 2 and ≤ 0.035
    at n = 5, 0 (no hit in 2·10⁵) at n ≥ 20: the flat-cap mechanism needs facets of U parallel to facets of K.
(D) Swiss cheese (cube minus 5–30 cubic holes, n = 2, 3, 10): Out_λ/((1−λ)|U|) ≤ 0.67, below cube in cube.
(E) Lemma F1b on 4000 random 1-Lipschitz profiles (three families, λ ∈ (0.5, 1)): max |O|/(2|P|) = 0.866 (≤ 1 as proved; the
    extremal profile of Lemma F1b attains 1).

## 7. Ledger

| item | statement | tag | depends on |
|---|---|---|---|
| F1a–F1c | rays; 1D lemma |O| ≤ ((1−μ)/(λ−μ))|P| (sharp at μ = 2λ−1); lines | [proved] | (P1), (P2) |
| F1 | Out_λ(U) ≤ (1−λⁿ)((1−μ)/(λ−μ))τ_K(μ)|U| | [proved] | F1a–c, Rademacher |
| F1d | τ_K(μ) ≤ (1−s₀μ)/(2(1−s₀ⁿ)) (Brunn) | [proved] | Brunn–Minkowski |
| F1e, F1f | caps: ball (1−μ²)^{n/2}; cross-polytope e^{−nμ²/32} + (√e/2)ⁿ | [proved] | — |
| Cor. F1(a) | (OM_C) with C = 3: Out_λ(U) ≤ (1−λ)(1+2λ)|U| (λ ≥ ½), ≤ 3(1−λ)|U| always | [proved] | F1, F1d |
| Cor. F1(b,c) | balls, cross-polytopes: Out_λ(U) ≤ C(λ)e^{−c(λ)n}|U| | [proved] | F1, F1e, F1f |
| F3 | cube in cube: Out_λ ≥ ½(1−λ)|U| | [proved] | — |
| F2a | ∫ρ_{U,K,λ}² ≤ A_K²|U| | [proved] | (P2) |
| F2 | Out ≤ ω|U| ∀U and ε = γ/(p−1) − ω > 0 ⟹ gain min{1, ε²/(4A_K²+2ωε)} | [proved] | (P2), (P3), (P5)–(P7), F2a |
| F2′ | every K: dimension-free gain for p < p_F(λ) = 1 + λ/((1+λ)(1−λ)(1+2λ)) | [proved] | F2, Cor. F1(a), Bourgain |
| F4 (thm) | balls, cross-polytopes, flat-cap-free families: inf_n ε*(n,p,λ) > 0 for every λ ∈ (0,1], p > 1 | [proved] | F2, Cor. F1(b,c), Bourgain, IJN Thm 1 |
| F5 | cubes: c_cube ≤ 1 + 2((1+λ)/2)^p/(p−1); M_λ1_Q ≤ (1+λ)/2 off Q | [proved] | paper sec:cubes |
| F6 | cube indicator: D(s) ≥ ((1+λ)−2s)|Q|; R_p ≥ 1 + (1+λ)((1+λ)/2)^p/(p+1), every n | [proved] | — |
| F6 remark | two-level absorption for 1_Q (θ = (1+λ)/4) and for all indicators (θ < γ) | [proved] | Cor. F1(a), Thm D(d) |
| F7 | two-level absorption at a fixed ratio θ fails for cubes (pedestal), every θ < 1 | [proved] | F5(b), (P2) |
| ML_p | integrated absorption of the outside mass ⟹ gain for all p | [open]; implication [proved]; true for p ≤ 1 + γ/(2ω) | F2 |
| staircase | gain of self-similar staircases bounded below in n | [open; heuristic] | F6 |
| §6 | Monte Carlo of Out and of Lemma F1b | [numerical] | `code_F/` |

Novelty and literature (to be checked by the audit). The ray reduction (Lemma F1a) is the polar-coordinates step of the paper's
lem:ray; the one-dimensional Lemma F1b is a one-sided "rising sun"-type covering argument; Brunn's principle and spherical-cap
bounds are classical. We know of no prior statement of Theorem F1, of Theorem F4 (the problem file and the paper list the
dimension-free question for fixed λ < 1 and p ≥ 1 + λ as open), or of Corollary F2′.

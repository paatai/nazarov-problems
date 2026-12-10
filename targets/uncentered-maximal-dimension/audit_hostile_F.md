# Hostile audit F (sixth pass) — uncentered-maximal-dimension (N029)

Curated by Paata Ivanisvili.

Claims audited: `constructor_F.md`, 391 lines, md5 `1e9cbb1608bedfae15aef397704314db`. The md5 was the same at the start and at
the end of the audit (2026-12-10, 22:02 UTC). Code: `code_F/`. Context read: `targets/ROLES.md`, `NOTE.md`, `AUDIT.md` (passes 1–5),
`constructor_D.md` (verified), `constructor_E.md` (unaudited; F uses nothing from it in a proof), the paper
`paper/uncentered-maximal-dimension/main.tex` (version 4) and the IJN source `data/src/P107/main.tex`. Scratch code is in
`code_hostile_F/` (numpy/scipy, one thread, nice 10; each run under two minutes).

## 0. Verdict

| Claim | Verdict |
|---|---|
| Lemma F1a (rays, lower semicontinuity, (1−λⁿ)σ_K(V(c)), Tonelli) | VALID (cosmetic fix X5) |
| Lemma F1b (1D lemma \|O\| ≤ ((1−μ)/(λ−μ))\|P\|) | VALID WITH FIXES. The inequality is correct and sharp for every μ. The attainment example is wrong for λ < 1/4 (fix X1). |
| Lemma F1c (lines, Borel a_θ, components, b_θ = β_k − s) | VALID |
| Theorem F1 (Out_λ(U) ≤ (1−λⁿ)((1−μ)/(λ−μ))τ_K(μ)\|U\|) | VALID |
| Lemma F1d (Brunn) | VALID |
| Lemma F1e (ball caps (1−μ²)^{n/2}) | VALID (classical: K. Ball 1997, Lemma 2.2, as F says) |
| Lemma F1f (cross-polytope caps) | VALID |
| Corollary F1 (a), (b), (c) and Remarks (1)–(3) | VALID |
| Proposition F3 | VALID |
| Lemma F2a | VALID |
| Theorem F2 ((F2.2), integration in t, (F2.3), algebra) | VALID |
| Corollary F2′ and consequences (i)–(iii) | VALID. §0 item 3 has the wrong interval end (fix X4). |
| Theorem F4 (a), (b), (c) | VALID. Remark (2) misdescribes the IJN constant for λ < 1 (fix X3). |
| Lemma F5 | VALID (cosmetic fix X2) |
| Lemma F6 and the two remarks after it | VALID |
| Proposition F7 | VALID |
| §5.1; §5.2 ((ML_p) ⇒ gain, facts (i)–(iii), the iteration computation); §5.3; ledger | VALID (wording fixes X6, X7) |
| Citation (L1) = IJN Theorem 1 | Correctly stated. It holds for every centrally symmetric convex body, n ≥ 1, λ ∈ (0,1] and p ∈ (1,∞) (§3). |
| Citations (P1)–(P7), (L2), (L3), Theorems D, E, H(b) of the paper | Correctly stated and used. |
| `code_F/` | Rerun gives output identical to the stored output. |

**No fatal or serious error.** What F proves stands:
- (OM_C) holds with C = 3 for every n, K, open U and λ (Theorem F1, Corollary F1(a)).
- There is a gain independent of n and K for 1 < p < p_F(λ) = 1 + λ/((1+λ)ω(λ)) (Corollary F2′).
- For Euclidean balls, cross-polytopes and every family with vanishing caps, inf_n ε*(n,p,λ) > 0 for every λ ∈ (0,1] and every
  p > 1 (Theorem F4).

Theorem F4 is quantitative only for n ≥ n₀(p,λ); for the finitely many n < n₀ it rests on IJN's qualitative theorem. Cubes with
p ≥ p_F(λ) remain open, as F says.

## 1. Facts used (§1 of F), re-checked

- (P1), (P2), (P3), (P5), (P6), (P7): re-read in version 4. Each holds for every λ ∈ (0,1], as used.
  - (P3): ρ ≥ γ_n(λ) on U, with λ/(1+λ) < γ_n(λ) < 1. F uses it only on E_t ⊂ U_t.
  - (P6): the point z_c ∈ c + δ(c)K with z_c ∉ U_t exists because the minimum defining δ is attained.
- (P4) Bourgain: checked in pass 4 (audit D §3). F uses only A_K ≤ A₀ for all n and K.
- (L2) Brunn–Minkowski for non-empty compact sets in ℝ^{n−1}: standard. F treats n = 1 separately (φ ≡ 1).
- (L3) Rademacher: standard.
- Paper statements quoted by F match version 4: Theorem D(b) (∫_U f ≤ t|U|/γ), D(c), D(d) (|{M_λ1_E > t}| ≥ γ|E|/t),
  Theorem E(a), Theorem H(b) and rem:thresholds.

## 2. Line-by-line checks

### 2.1 Lemma F1a — VALID
(i) If c + rθ ∈ Z then r = ‖rθ‖ ≥ δ(c) > 0, because ‖θ‖ = 1 and δ is the distance in the same norm. So {r > 0 : c + rθ ∈ Z}
is closed in (0,∞) and bounded below by δ(c). Its infimum b_θ(c) is attained when finite, and b_θ(c) ≥ δ(c).
The set {b_θ ≤ R} is the projection along the compact factor [0,R] of the closed set {(c,θ,r) : c + rθ ∈ Z}, so it is relatively
closed in U × ∂K. The value r = 0 never occurs for c ∈ U, so "[0,R]" and "(0,R]" give the same set (X5).
(ii) Use the polar formula about c: c + rθ ∈ S_λ(c) iff r ≤ δ/λ, and |S_λ(c)| = (δ/λ)ⁿ|K|. For r < b_θ(c), c + rθ ∈ U. So the
inner integral is 0 when b_θ > δ/λ (including b_θ = ∞), and otherwise at most 1 − (λb_θ/δ)ⁿ ≤ 1 − λⁿ.
(iii) Integrate (ii) over U. Out_λ(U) = ∫_U|S_λ(c)∖U|/|S_λ(c)|dc by (P2) with g = 1_Z. Tonelli applies because
{(c,θ) : b_θ(c) ≤ δ(c)/λ} is Borel (b is lower semicontinuous, δ is continuous).
There is no slack here to hide an error. For c in a cube U and θ normal to the nearest facet, b_θ = δ and the ray loses exactly
1 − λⁿ. Numerically, F1a(iii) exceeds Out by only 1–3% for cube-like U near λ = 1 (§5, item 2).

### 2.2 Lemma F1b — VALID WITH FIXES
*Inequality.* g is absolutely continuous with g(β) = 0, so g(s) = ∫_s^β a. For s ∈ O:
0 ≤ ∫_s^β(a − λ) ≤ (1−λ)|P_s| − (λ−μ)|N_s|, because a ≤ 1 on P_s and a ≤ μ on N_s.
With |N_s| = β − s − |P_s| this gives |P_s| ≥ κ(β − s), where κ = (λ−μ)/(1−μ) ∈ (0,1) since −1 < μ < λ < 1.
Hence O ⊂ O′ = {Γ ≥ 0}, with Γ(s) = ∫_s^β(1_P − κ) continuous on [α,β] (P is measurable because a is).
The infimum s* of O′ lies in O′ (O′ is closed in [α,β]), and O′ ⊂ [s*,β). So |O′| ≤ β − s* ≤ |P ∩ (s*,β)|/κ ≤ |P|/κ.
This is correct. The condition g(α) = 0 is not needed, here or in Lemma F1c.

*Attainment.* The text takes a = 1 on (β−ℓ,β) and a = μ = 2λ−1 elsewhere on [β−3ℓ, β]. Then g(β−3ℓ) = ℓ(4λ−1) < 0 for λ < 1/4,
so g is not [0,∞)-valued. On [β−2ℓ, β] the same profile has g ≥ 2λℓ > 0, O = (β−2ℓ, β) and |O| = 2|P|, for every λ (fix X1).

The constant is attained for every μ ∈ (−1,λ), not only μ = 2λ−1. Take a = 1 on (β−ℓ,β) and a = μ on (β−ℓ/κ, β−ℓ), on the
domain [β−ℓ/κ, β]. Then g ≥ λ(β − s) on the whole domain, and |O| = ℓ/κ = ((1−μ)/(λ−μ))|P|. The exhaustive search of §5 finds
exactly this ratio and never more.

Only the inequality is used later (in Lemma F1c), so the fix affects nothing else.

### 2.3 Lemma F1c — VALID
- a_θ(y) = inf_m sup_{h∈ℚ, 0<|h|<1/m} (δ(y) − δ(y+hθ))/h. This is Borel in (y,θ): an infimum of suprema of countably many
  continuous functions. Its values lie in [−1,1].
- Fubini holds for the linear bijection (x,s) ↦ x + sθ, which has constant Jacobian. For almost every x ∈ H the section of U has
  finite length.
- g(s) = δ(x+sθ) is 1-Lipschitz (‖±θ‖ = 1). {g > 0} is a countable union of bounded components (α_k,β_k), with g = 0 at their
  endpoints.
- For s ∈ (α_k,β_k), the points x + (s+r)θ with 0 < r < β_k − s lie in U, and x + β_kθ ∈ Z. So b_θ(x+sθ) = β_k − s.
  Hence the section of E_θ in (α_k,β_k) is exactly the set O of Lemma F1b for g on [α_k,β_k].
- Wherever g is differentiable (almost every s, on every line), the full limit exists and a_θ(x+sθ) = −g′(s). So P agrees a.e.
  with {s : a_θ(x+sθ) > μ} ∩ (α_k,β_k).
- Summing over k and integrating in x gives the claim. No exceptional set of lines is needed beyond the null set of x whose
  section has infinite length.

### 2.4 Theorem F1 — VALID
- Rademacher applies to the Lipschitz function δ. At each differentiability point y the directional derivative exists in every
  direction, so a_θ(y) = −⟨∇δ(y),θ⟩ for all θ ∈ ∂K at once. The null set N does not depend on θ.
- h_K(−∇δ(y)) ≤ 1: for w ∈ K, δ(y) − δ(y+hw) ≤ h‖w‖ ≤ h. Divide by h and let h → 0+.
- Tonelli on U × ∂K uses the Borel function 1{a_θ(y) > μ} (joint measurability from F1c). On U∖N the inner measure is
  σ_K{⟨v,θ⟩ > μ} with h_K(v) ≤ 1, which is at most τ_K(μ).
- The statement takes μ ∈ [0,λ). The proof also works for μ ∈ (−1,λ), which is harmless.
- Quantifiers: one inequality for every n, K, λ ∈ (0,1), μ and U, with constant (1−λⁿ)((1−μ)/(λ−μ))τ_K(μ).

### 2.5 Lemma F1d — VALID
- By (P1) about 0, |C| = (1−s₀ⁿ)σ_K(A)|K|.
- For w = rθ ∈ C: ⟨v,w⟩ = r⟨v,θ⟩ ≥ s₀⟨v,θ⟩ > s₀μ. This needs μ ≥ 0, which is assumed.
- Sections: for 0 ≤ u < u′ ≤ h and κ = (u+u′)/(2u′), the section at u contains (1−κ)(section at −u′) + κ(section at u′). The
  sections at ±u′ are non-empty, compact and of equal measure φ(u′) (K = −K). Brunn–Minkowski gives φ(u) ≥ φ(u′).
- Coarea: |{w ∈ K : ⟨v,w⟩ ∈ I}| = |v|^{−1}∫_Iφ. The mean of a non-increasing φ over [τ,h] is at most its mean over [0,h], so
  |{⟨v,w⟩ > τ}| ≤ ((h−τ)/h)|K|/2 ≤ ((1−τ)/2)|K| (τ ≥ 0, h ≤ 1). The set is null for τ ≥ h.
- Together: (1−s₀ⁿ)σ_K(A) ≤ (1−s₀μ)/2. Only the monotonicity of φ is used, not the full Brunn concavity.

### 2.6 Lemma F1e — VALID
For θ₁ > μ ≥ 0 and r ≥ 0, |w − μe₁|² ≤ r² − 2μ²r + μ². This is a convex function of r with values μ² and 1 − μ² at r = 0 and
r = 1, so it is ≤ 1 − μ² when μ² ≤ ½. The cone, of volume σ_B(A)|B|, therefore lies in a ball of radius √(1−μ²).
The reduction from h_B(v) ≤ 1 to |v| = 1 uses μ ≥ 0. The case n = 1 checks directly.
This is Ball's Lemma 2.2 (*An elementary introduction to modern convex geometry*, MSRI Publ. 31, 1997), with the same proof.

### 2.7 Lemma F1f — VALID
- The cone over A ⊂ F_ε has volume n^{−3/2}H^{n−1}(A), and each facet has mass 2^{−n}. The uniform measure on the simplex is
  Dirichlet(1,…,1), the law of (E_i/S). So σ_K is the law of (ε_iE_i/S)_i.
- The inclusion {⟨v,θ⟩ > μ} ⊂ {Σv_iε_iE_i > μn/2} ∪ {S < n/2} holds (μ > 0).
- E e^{sv_iε_iE_i} = 1/(1 − s²v_i²) ≤ e^{2s²v_i²}, using −log(1−x) ≤ 2x on [0,½]; here s = μ/8 and x ≤ 1/64.
  Chernoff gives exp(2ns² − sμn/2) = e^{−nμ²/32}.
- P(S < n/2) ≤ e^{n/2}(E e^{−E₁})ⁿ = (√e/2)ⁿ.

### 2.8 Corollary F1 — VALID
(a) μ = 2λ−1 lies in [0,λ) iff ½ ≤ λ < 1. Theorem F1 gives the factor (1−λⁿ)·2·τ_K(2λ−1). Lemma F1d with s₀ = λ gives
τ_K ≤ (1 − λ(2λ−1))/(2(1−λⁿ)). The factors 1 − λⁿ cancel exactly, and the bound is 1 + λ − 2λ² = (1−λ)(1+2λ) ≤ 3(1−λ).
For λ < ½, Out ≤ ∫ρ = |U| ≤ 2(1−λ)|U|. For λ = 1, c + δ(c)·int K ⊂ U, so S₁(c)∖U ⊂ c + δ(c)∂K is null.
(b) μ = λ/2 ≤ 1/√2; (1−λ/2)/(λ/2) = (2−λ)/λ; 1 − λⁿ ≤ 1; (1−λ²/4)^{n/2} ≤ e^{−nλ²/8}.
(c) The same, with F1f at μ = λ/2, gives e^{−nλ²/128}.
Remarks:
- (1) is correct.
- (2) I re-derived the cube-in-cube formula independently: Out/|U| = 1 − (2λ/(1+λ))(1−qⁿ) − e_n, with q = (1−λ)(3+λ)/4 and
  0 ≤ e_n ≤ (1−λ)ⁿ. The limit is (1−λ)/(1+λ), so the loss factor is (1+λ)(1+2λ) → 6. Optimising μ with s₀ = λ gives
  (1−μ)(1−λμ)/(2(λ−μ)). With 1 − μ = k(1−λ), this is ≈ k(k+1)(1−λ)/(2(k−1)), minimal at k = 1 + √2, where it equals
  (√2 + 3/2)(1−λ) ≈ 2.914(1−λ).
- (3) checks: (1 − 1/n)(1−μ)/2 from the 2n−2 side facets plus 1/(2n) from the facet θ₁ = 1.

### 2.9 Proposition F3 — VALID
δ(c) = 1 − ‖c‖_∞ = d. Take c_i = ‖c‖_∞ ≥ 0. The slab {y ∈ S_λ(c) : y_i − c_i ∈ (d, d/λ]} lies outside U and has relative volume
(1−λ)/2. The statement also holds at λ = 1, with value 0.

### 2.10 Lemma F2a — VALID
⟨g⟩_{S_λ(c)} ≤ M₀g(c), and M₀g is lower semicontinuous. With ρ_N = min(ρ,N) ∈ L²:
∫ρ_N² ≤ ∫ρ_Nρ = ∫_U⟨ρ_N⟩_{S_λ(c)} ≤ ∫_U M₀ρ_N ≤ |U|^{1/2}A‖ρ_N‖₂.
Divide by ‖ρ_N‖₂ < ∞ and use monotone convergence. Valid for every λ ∈ (0,1].

### 2.11 Theorem F2 — VALID
(a) G ≥ f pointwise. |U_t| < ∞ by (P7). U_t = ∅ for t ≥ T. For 0 < t < T, U_t is open, contains E_t ≠ ∅, and is not ℝⁿ.
(b) ∫fρ_t ≤ t|U_t| = t∫ρ_t < ∞, by (P2) and (P6). Both ∫(f−t)₊ρ_t and ∫(t−f)₊ρ_t are finite, so the split is legitimate.
- Left side: ≥ γΦ(t), by (P3) on E_t ⊂ U_t.
- Right side on Z_t: (t−f)₊ ≤ t and ∫_{Z_t}ρ_t = Out_λ(U_t) ≤ ω|U_t|. The hypothesis is applied to U_t, which is an admissible set.
- Right side on U_t: Cauchy–Schwarz and Lemma F2a.
(c) Integration in t:
- ∫t^{p−2}Φ = ‖f‖_p^p/(p(p−1)) and ∫t^{p−1}|U_t| = ‖G‖_p^p/p.
- Cauchy–Schwarz with the weights t^{p−1} and t^{p−3} is fine: t^{p−3}I ≤ t^{p−1}|U_t| is integrable near 0.
- (x,t) ↦ 1{G(x) > t}(t − f(x))₊² is Borel (G is lower semicontinuous), so Tonelli gives
  ∫t^{p−3}I ≤ (‖G‖_p^p − ‖f‖_p^p)/p.
- Multiplying by p/‖f‖_p^p gives (F2.3): γ/(p−1) ≤ A√(X(X−1)) + ωX.
(d) For X < 2: ε ≤ √2Ay + ωy², so y ≥ y₀ = 2ε/(√2A + √(2A² + 4ωε)). Then (√2A + √(2A²+4ωε))² ≤ 16A² + 8ωε, which gives
y₀² ≥ ε²/(4A² + 2ωε). Correct. The extension to all f ∈ L^p is by (P5).

### 2.12 Corollary F2′ and consequences — VALID
ε = γ/(p−1) − ω(λ) > ε_*. The bound ε²/(4A² + 2ωε) increases in ε and decreases in A, and A_K ≤ A₀.
(i) For λ ≥ ½: (1−λ²)(1+2λ) < 1 ⟺ λ(2 − λ − 2λ²) < 0 ⟺ λ > (√17 − 1)/4. For λ < ½, p_F = 1 + λ/(1+λ) < 1 + λ.
Recomputed values: p_F(0.8) = 1.8547, p_F(0.9) = 2.6917, p_F(0.95) = 4.3599, p_F(0.99) = 17.6942. Also 6(1−λ)(p_F − 1) → 1.
(ii) F_p is continuous with F_p(1) = −1, so λ_p < 1 and F_p < 0 on (λ_p,1]. Numerically, 6(p−1)(1−λ_p) → 1.
§0 item 3 says "[λ_p,1]". At λ = λ_p > ½, F_p(λ_p) = 0, i.e. p = p_F(λ_p), where the corollary does not apply (fix X4).
(iii) concerns an unaudited document. F's result does not depend on it.

### 2.13 Theorem F4 — VALID (Remark (2) to be corrected)
(a) λ = 1 is Theorem E of the paper. For λ < 1 and n ≥ n₀, put x = 4(1+λ)(p−1)/λ². If x ≥ 1, e^{−nλ²/8} ≤ 1/x. If x < 1,
n₀ = 0 and e^{−nλ²/8} ≤ 1 < 1/x. Either way ω_B(n,λ) ≤ ((2−λ)/λ)λ²/(4(1+λ)(p−1)) ≤ ε_B.
Then ε ≥ 2ε_B − ε_B = ε_B, and monotonicity in ε, ω and A gives the stated bound. For n < n₀, (L1) applied to the ball of ℝⁿ gives
some A(n,p,λ) > 1. The infimum of finitely many positive numbers and one positive constant is positive.
(b) ((2−λ)/λ)(e^{−nλ²/128} + (√e/2)ⁿ) decreases to 0 in n, so n₀ exists.
(c) ω_j = ((2−λ)/λ)τ_{K_j}(λ/2) → 0. The finitely many exceptions are handled by (L1), each for its own fixed body.
Dependence: for n ≥ n₀ the bound depends only on λ, p and A₀, and n₀ only on (p,λ) (for (b), (c) also on the decay of the caps).
For n < n₀ the IJN constants depend on n, p, λ and the body, and are not explicit for λ < 1 (§3).
Remarks:
- (1) is correct: H(b) is an upper bound only.
- (2) is inaccurate for λ < 1. IJN's constant also contains η(ε,n,λ,K) from the compactness argument of their Lemma 1, which is
  not explicit, so the constant for small n is not "quantitative" (fix X3).
- (3) is consistent with H(b): the explicit F4 bound at n = ⌈n₀⌉ never exceeds the H(b) upper bound (§5, item 5).
- (4) is correct.

### 2.14 Lemma F5 — VALID (cosmetic fix)
(a) Let x ≥ 1 and |x − c| ≤ λr. Then c + r ≥ 1, and the overlap is ≤ min{1, (1 − x + (1+λ)r)₊}.
- For r ≤ x/(1+λ), the average is (1+λ)/2 − (x−1)/(2r) ≤ (1+λ)/(2x), with equality at r = x/(1+λ).
- For r > x/(1+λ), the average is ≤ 1/(2r) < (1+λ)/(2x).
The norm formula follows. Monotonicity in n follows from the slab argument of the paper's Theorem A: λ(Q × I) = λQ × λI in ℓ^∞,
and the cap estimate uses only M_λ ≤ M₁. This is a legitimate substitution into a verified proof.
(b) Off Q, c_i ≥ x_i − λr > 1 − λr, so the fraction is < (1+λ)/2. The same bound holds (non-strictly) on ∂Q, and the value is 1 on
int Q. So U_t = int Q for (1+λ)/2 ≤ t < 1. But E_t = {1_Q > t} = Q, the closed cube, not int Q. D(t) = 0 and
Φ(t) = (1−t)|Q| are unaffected (fix X2).

### 2.15 Lemma F6 and remarks — VALID
- The construction is valid: x − c = λre₁, and the coordinates j ≥ 2 stay inside [−1,1].
- The left end of the first coordinate is 1 + η − (1+λ)r ≥ −1, since r ≤ 1.
- The average is (1+λ)/2 − η/(2r), and E min_{j≤n−1}(1 − |u_j|) = 1/n. The 2n regions are disjoint, giving D(s) ≥ ((1+λ) − 2s)|Q|.
- Layer cake: ∫₀^{(1+λ)/2}pt^{p−1}((1+λ) − 2t)dt = ((1+λ)/2)^p(1+λ)/(p+1).
- First remark (θ = (1+λ)/4): (1+λ) − 2θt ≥ (1+λ)/2 for t ≤ 1, and D is non-increasing because E_s = Q for s < 1. The factor
  is (3+λ)/(1+λ).
- Second remark: Theorem D(d) at level θt < 1 gives D(θt) ≥ (γ/θ − 1)|E|. Hence |E| + D(t) ≤ (γ/(γ−θ))D(θt).

### 2.16 Proposition F7 — VALID
Every step checks:
- (i) M_λf ≤ hM_λ1_{W_η} + (1−h)M_λ1_{Q_η} ≤ t₀ off Q_η, by sublinearity and F5(b) rescaled to Q_η.
- (ii) d ≤ δ ≤ d + η. The relative volume beyond y_i = 1 + η is ½ − λ(d+η)/(2δ) ≥ (1−λ)/2 − λη/(2d). Also
  ℝⁿ∖Q_η ⊂ Z_t, and (P2) applies.
- (iii) If S meets Q_η and λS ∋ x ∉ W_η, then r ≥ (R−2)/(1+λ), so ⟨1_{Q_η}⟩_S ≤ ε₂. F5(b) for W_η gives
  M_λf ≤ h(1+λ)/2 + ε₂ there.
- (iv) The parameters are chosen in the right order: ε₁, then R, then the interval of levels, then η → 0. The o(1) terms are
  uniform in t. The threshold 1 − (1−h)(1+λ)(1−λ)/(8γ) leaves half of the main term as margin.
f = max(φ_Q, hφ_W) is in C_c^+, and any finite A_K works. The 1D numerics confirm the proposition with a wide margin.

### 2.17 §5.1–§5.3 and ledger — VALID (wording fixes)
- §5.1: F3 forces ω ≥ ½(1−λ) for any admissible ω. The low levels carry a fraction ≤ p((1+λ)/2)^{p−1} of J. Correct.
- (ML_p) ⇒ gain: I re-derived (γ/2)J ≤ (A/p)√(X(X−1))‖f‖_p^p + C(X−1)‖f‖_p^p and the stated minimum. Correct.
- Fact (i): ∫t^{p−2}B ≤ (ω/p)‖G‖_p^p, and (ω/p)‖f‖_p^p ≤ (γ/2)J iff p ≤ 1 + γ/(2ω). Facts (ii) and (iii) are correct.
- "Why iterating … is not enough": the computation is correct, with m(t) = |E_t| = |{f > t}| and |U_s| = m(s) + D(s). But
  m(t) is not defined in F (fix X7). The computation shows that this particular iteration gives a geometric series with ratio
  θ^{1−p}/γ > 1. It does not show that every use of the level-set inequality fails (fix X6).
- The staircase is correctly tagged [open; heuristic].
- §5.3: ε*_cube ≤ 2((1+λ)/2)^p/(p(p−1)) follows from (1+ε)^p ≥ 1 + pε; it is monotone in n and has a limit.
- The ledger matches the statements.

## 3. Citation check: IJN Theorem 1 (L1)

Source: P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, Int. Math. Res. Not.
IMRN 2017, no. 8, 2464–2479; arXiv:1602.05895 (`data/src/P107/main.tex`).

**Exact statement** (Theorem 1, label `mth`, lines 189–194): "Fix p ∈ (1,∞), n ≥ 1, and λ ∈ (0,1]. There exists a constant
A(p,n,λ) > 1 such that ‖M_λf‖_{L^p} ≥ A(n,p,λ)‖f‖_{L^p} for all f ≥ 0, f ∈ L^p(ℝⁿ)."

The setting (lines 183–188) matches F and the paper:
- 𝒦 is the family of translates and dilates of one fixed centrally symmetric convex body (compact, convex, non-empty interior);
- λS is the homothetic copy of S with the same centre and ratio λ;
- M_λf(x) = sup{⟨f⟩_S : S ∈ 𝒦, λS ∋ x}.
So the hypotheses are any symmetric convex body, any n, any p ∈ (1,∞) and any λ ∈ (0,1]. The constant may depend on the body; F's
"(for every fixed symmetric convex body)" says this.

**Proof for λ ∈ (0,1)** (§3, lines 306–436), checked:
- *Covering.* Lemma `bcl` (line 530) is a Besicovitch-type covering for homothets of a fixed symmetric convex body, with overlap
  B(n). Its hypotheses (bounded centres, bounded diameters) hold for 𝒦(t) = {⟨f⟩_K = t} when f ∈ C_c and t > 0.
- *Lemma 1 ("either", lines 326–331; proof lines 394–436).* The steps are:
  - reduction to one K₀ by dilation and translation invariance;
  - Stein's L log L inequality (M₀ ≤ M_λ suffices);
  - Dunford–Pettis, and liminf M_λf_j ≥ M_λf;
  - M_λf = f a.e. on K₀;
  - the mollification satisfies M_λf_r = f_r on K_r, and a non-zero gradient contradicts the second-order bound for centred
    averages (this uses K = −K and λ > 0);
  - a finite cover of (1−ε₀)K₀ by sets λK_ℓ.
  The lemma is valid for every symmetric convex body and every λ ∈ (0,1). η depends on ε, n, λ and the body, and is not explicit.
  (There is a typo at the end: "(1−ε)K₀" should read "(1−ε₀)K₀".)
- *Main estimate.* (vspomnil), (krivoi), (pirbolo), (meore), (ragaca) and the final rearrangement check, with three defects.
  None affects the qualitative statement.
  1. *Misprint after (krivoi).* Since ∫₀^{λ^{−n}M}t^{p−2}dt = λ^{−n(p−1)}M^{p−1}/(p−1), the factor B(n)/((p−1)λ^{−n(p−1)}) must
     be B(n)λ^{−n(p−1)}/(p−1). The same correction applies in (pirbolo) and in the final display, where
     p/(η(p−1)λ^{−n(p−1)}) becomes pλ^{−n(p−1)}/(η(p−1)). The final bound is still > 1 once ε is small enough that
     1 − (1−ε)^{−n−p} + 1/(B(n)(p−1)) > 0.
  2. *Measurability.* The Besicovitch subfamily {K_{t,j}} is chosen separately for each t, and the joint measurability of ψ(x,t)
     needed for the (x,t)-integrals is not addressed. The repair is routine, because every inequality used is level-wise:
     integrate against a discrete measure on a geometric grid t_k = (1+κ)^k and let κ → 0, or use upper integrals. The constants
     change by factors tending to 1.
  3. *Function class.* The proof is for f ∈ C_c^+. The extension to L^p follows from |M_λf − M_λg| ≤ M₁|f − g|.
- *IJN's own description* (line 208): ε(n,p,λ) decays exponentially in n through the Besicovitch constant, and the λ-dependence is
  "essentially qualitative".

**Conclusion.** (L1) holds for every centrally symmetric convex body, every n ≥ 1, every λ ∈ (0,1] and every p ∈ (1,∞), with a
non-explicit constant for λ < 1. Theorem F4 uses it only for finitely many n, each with a fixed body, which is legitimate.

## 4. Dependence of the constants

| Quantity | Depends on | Notes |
|---|---|---|
| (1−λⁿ)((1−μ)/(λ−μ))τ_K(μ) (Theorem F1) | n, K, λ, μ | nothing hidden |
| ω(λ) (Corollary F1(a)) | λ only | uniform in n, K, U |
| ω_B(n,λ) and the cross-polytope analogue | n, λ | decay exponentially in n |
| gain in Theorem F2 | γ_n(λ), A_K, ω, p | γ_n(λ) > λ/(1+λ) and A_K ≤ A₀, so uniform in n and K |
| Corollary F2′ | λ, p, A₀ | needs p < p_F(λ) |
| Theorem F4, n ≥ n₀ | λ, p, A₀ | n₀ = (8/λ²)log₊(4(1+λ)(p−1)/λ²) for balls |
| Theorem F4, n < n₀ | n, p, λ, K_n (IJN) | not explicit for λ < 1 |
| Lemmas F5, F6 | λ, p | independent of n |
| Proposition F7 | — | negative statement, for every θ, C, n |
| (ML_p) ⇒ gain | λ, p, C(λ,p), A₀ | conditional |

No constant claimed to be independent of n or K hides a dependence on them. Following the owner directive, I optimised no constants;
the numerics test inequalities, not constants.

## 5. Numerics (evidence only; `code_hostile_F/`)

1. **`irregular_2d.py`** (`irregular_2d.out`), in ℝ²: 225 cases with 4·10⁴ Monte Carlo points each.
   - Norms: square, diamond, regular hexagon, disc, and a random symmetric parallelogram.
   - Open sets: square, L-shape, 5-point and 12-point stars, comb, square with five holes, thin frame, random 25-gon, and a
     1 × 0.05 needle.
   - λ ∈ {0.25, 0.5, 0.75, 0.9, 0.97}.
   - δ and b_θ are computed exactly (norm distance to boundary segments, exact ray–segment intersections).

   Results:
   - The whole chain held in all 225 cases within Monte Carlo error. The chain is: Out ≤ F1a(iii) ≤ F1c line form (finite-difference
     a_θ) ≈ gradient-cap form ≤ τ form ≤ Corollary F1(a), the last link for λ ≥ ½.
   - h_K(−∇δ) ≤ 1 failed at fewer than 10⁻³ of the points, all finite-difference artefacts at ridges of δ.
   - The largest Out/((1−λ)|U|) were 0.776, 0.654, 0.560, 0.531 and 0.522 for λ = 0.25, …, 0.97 (square norm, square-like sets),
     against the allowed 1 + 2λ. The other norms gave lower values: disc ≤ 0.720, random ≤ 0.719, hexagon ≤ 0.667, diamond ≤ 0.654.
2. **`caps_highdim.py`** (`caps_highdim.out`):
   - *Tightest case of item 1*, rerun with 2·10⁶ points (square norm, U = square or thin frame, λ = 0.9, 0.97, 0.99):
     F1a(iii) − Out > 0 with z = +22.7, +5.1, +1.5 (square) and +21.1, +4.8, +1.6 (frame). The exact 1D values are
     (1−λ)/(1+λ) for F1a and Out = 1 − λ + λlog(2λ/(1+λ)) (0.05263 vs 0.05134 at λ = 0.9). So F1a(iii) is tight to a few percent,
     but holds.
   - *Lemma F1b:* all 2¹⁴ two-valued profiles on 14 cells, plus random binary and continuous profiles, for 30 pairs (λ,μ). The best
     |O|/|P| equals (1−μ)/(λ−μ) and never exceeds it. The text's example has g(β−3ℓ) < 0 for λ < 1/4 (confirmed).
   - *Lemma F1e:* the exact cap ½I_{1−μ²}((n−1)/2,½) is ≤ 0.7071(1−μ²)^{n/2} for n ≤ 1000 and μ ≤ 1/√2.
   - *Lemma F1f:* Monte Carlo caps are far below the bound for n = 2…200.
   - *Cube in cube:* Monte Carlo agrees with the formula of §2.8 for n ∈ {1,2,3,5,10,50,200} and λ ∈ [0.3,0.99], always between F3
     and Corollary F1(a). For frames, 1 × 4 boxes and unions of two cubes (n ≤ 100), Out/((1−λ)|U|) ≤ 0.68.
   - *Ball and cross-polytope norms* (n ≤ 50): Out decays in n and stays below Theorem F1 with exact caps and below
     Corollary F1(b), (c).
   - *Theorem F2 algebra:* over 2·10⁴ random (A,ω,ε), min of (X_min − 1)/(claimed gain) = 1.40 ≥ 1, where X_min solves (F2.3) with
     equality.
   - *Theorem F4:* ω_B ≤ ε_B at n = ⌈n₀⌉ on a (λ,p) grid, with no violation.
   - *Corollary F2′:* the values in §2.12, and both asymptotics.
3. **`poly_caps_sym.py`** (`poly_caps_sym.out`): 75 random symmetric polytopes in n = 2…6.
   - Every cap is below the F1d bound (12055 comparisons; max excess −0.023, z ≤ −14.7).
   - The Brunn step has max z = +1.18 over 9644 comparisons. This is noise: equality holds for cylinders.
   - An earlier unsymmetrised run showed +0.0067 at the equality cases μ = 0, τ = 0. It was Monte Carlo noise and is superseded.
4. **`cube_lemmas.py`** (`cube_lemmas.out`), with the exact separable formula for M_λ1_Q:
   - F5(a): brute force within 8·10⁻⁴ (grid), and the norms match.
   - F5(b): sup off Q = (1+λ)/2 for n = 1, 2, 3, 6.
   - F6: the claimed lower bound holds for n ≤ 4 and λ ∈ {0.3, 0.8}.
   - First remark after F6: ratio ≤ 0.05 in 1D.
   - F7 in n = 1 for (θ,λ,C) = (0.6,0.5,10) and (0.9,0.3,100), with A = 2.5 ≥ ‖M₀‖_{L²(ℝ)}: B(t) > right side at all 12 levels,
     e.g. 0.169 against 0.031.
5. **`consistency_F4_Hb.py`**: the explicit F4 bound at n = ⌈n₀⌉ is far below the paper's H(b) upper bound in every tested (λ,p).
   The test uses A₀ = 1, the case most likely to contradict H(b).
6. **Rerun of `code_F/check_F1_outside_mass.py`** (output to /tmp): identical to the stored output.

The numerics cannot show dimension-freeness (they stop at n = 200), Bourgain's constant, or IJN for small n. I checked every step by
hand (§2).

## 6. Novelty

Searches (2026-12-10):
- **Works citing IJN.** OpenAlex `filter=cites:W2277224243` (5 works) and a second citation index (8 entries). Together they give:
  - Lerner, Bull. LMS 2026 (arXiv 2601.19272): an improved restricted reverse weak-type bound;
  - Ivanisvili–Zbarsky, C. R. Math. 2019;
  - Zbarsky, J. Geom. Anal. 2019 (centred operator);
  - Pérez Lázaro, J. Math. Anal. Appl. 2020 (centred, real line);
  - Ostrovsky–Sirota, arXiv 2017 (Orlicz and Grand Lebesgue spaces);
  - Pan–Dong, arXiv 2210.00526 (metric measure spaces; Besicovitch-type constants);
  - Pan, arXiv 2211.15147 (fixed points of the uncentred operator).
- **OpenAlex title and abstract searches** on lower bounds for uncentred or almost centred maximal functions and dimension-free
  lower bounds. These also found Pan, arXiv 2210.09649: the best weak (1,1) constant for the almost uncentred operator on radial
  decreasing functions, which is an upper bound.
- **arXiv API.** Authors Ivanisvili, Zbarsky, Melas and Aldaz with "maximal"; author Deng together with Ivanisvili (no joint paper
  found); "almost centered"; titles with "lower bound" and "maximal"; abstracts with "reverse", "maximal" and "dimension". These found
  Ciccone–Hormozi–Madrid–Niksiński–Wróbel, arXiv 2610.10247, on exact L^p operator norms (not reverse inequalities).
- **Two web searches**: dimension-free lower bounds for almost-centred maximal operators over balls; outside mass, Whitney-type
  bodies and distance-function caps.

**Findings.**
- Every reverse inequality ‖M_λf‖_p ≥ (1+ε)‖f‖_p with λ < 1 that we found is IJN's (ε exponentially small in n, qualitative in λ)
  or its metric-space extension by Pan–Dong (with a Besicovitch-type constant).
- None gives a dimension-free bound for λ < 1, for balls or for any other body, and none bounds the outside mass of the λ-transport.
- The 2026 works concern operator norms or restricted weak-type constants.
- The paper (version 4) lists the case λ < 1, p ≥ 1 + λ as open.

**Known ingredients:**
- the cone-measure polar formula (paper eq:polar, lem:ray);
- Brunn's principle;
- Ball's cap lemma (F1e, cited by F);
- the Dirichlet representation of the simplex;
- Rademacher's theorem.
Lemma F1b is an elementary rising-sun-type covering statement; I did not find it in this form.

**Verdict:**
- Theorem F1 / Corollary F1 (outside-mass bound, (OM_C) with C = 3): **NEW AS FAR AS WE CAN TELL** (classical ingredients).
- Theorem F4 (no decay in n for balls, cross-polytopes and every family with vanishing caps, for every λ ∈ (0,1] and p > 1):
  **NEW AS FAR AS WE CAN TELL.**
- Corollary F2′ (a gain independent of n and K for p < p_F(λ)): **NEW AS FAR AS WE CAN TELL.**
- Lemma F1b: elementary, possibly folklore; not found.
- Lemmas F5, F6 and Proposition F7: elementary. F5(a) is the cube analogue of the paper's Theorem A, and F7 is a statement about a
  proof route.

## 7. Required fixes (all minor and fully specified)

- **X1 (Lemma F1b, attainment, line 100).** Replace "on [β − 3ℓ, β]" by "on [β − 2ℓ, β]". Then g(β−2ℓ) = 2λℓ ≥ 0, O = (β−2ℓ, β)
  and |O| = 2|P| for every λ ∈ (0,1). Optional addition: for any μ ∈ (−1,λ), take a = 1 on (β−ℓ,β) and a = μ on (β−ℓ/κ, β−ℓ),
  on [β−ℓ/κ, β]. This gives |O| = |P|/κ, so the constant is sharp for every μ.
- **X2 (Lemma F5(b), line 260).** Replace "E_t = int Q" by "E_t = Q", and on line 269 "f = 1 > t on U_t = int Q" by "f = 1 > t on Q".
  No measure changes.
- **X3 (Theorem F4, Remark (2), line 236).** Replace the first clause by: "For n < n₀(p,λ) the constant is that of (L1); for λ < 1
  it is not explicit (IJN's Lemma 1 is a compactness argument), and IJN describe it as decaying exponentially in n. So Theorem F4 is
  quantitative only for n ≥ n₀(p,λ)."
- **X4 (§0 item 3, line 36).** Replace "λ ∈ [λ_p, 1]" by "λ ∈ (λ_p, 1]", as in consequence (ii).
- **X5 (Lemma F1a(i), line 85).** Replace "r ∈ [0,R]" by "r ∈ (0,R]", or note that r = 0 is excluded because c ∉ Z.
- **X6 (§5.2, line 341).** Keep the computation as [proved]. Replace the last sentence by: "so this iteration does not close; this
  does not exclude other uses of the level-set inequality."
- **X7 (§5.2, line 339).** Define m(t) := |E_t| = |{f > t}| before its first use, and note that |U_s| = m(s) + D(s).
- **X8 (optional, (L1) in §1).** Add: "IJN's proof for λ < 1 has a misprint (the factor λ^{−n(p−1)} belongs in the numerator after
  (krivoi)) and does not address the joint measurability of ψ(x,t). Both are routine to repair and do not affect the qualitative
  statement used here."

## 8. Most dangerous step

The most dangerous step is the chain in Theorem F1 that makes the bound independent of n:
- *Rays (F1a):* the factor 1 − λⁿ uses b_θ ≥ δ.
- *Lines (F1c):* b_θ(x+sθ) = β_k − s, i.e. the first exit along the ray is the right end of the component on the line. This turns
  the ray condition into the one-dimensional condition g(s) ≥ λ(β_k − s).
- *The 1D lemma (F1b),* with the exact constant (1−μ)/(λ−μ).
- *Rademacher:* a_θ = −⟨∇δ,θ⟩ for all θ at once, with h_K(−∇δ) ≤ 1, so that Tonelli turns line counts into caps of the cone
  measure.
- *Corollary F1(a):* at s₀ = λ the factor 1 − λⁿ from the rays cancels exactly against the denominator of Lemma F1d, which gives
  (1−λ)(1+2λ) in every dimension.

An error anywhere in this chain would either bring back a dependence on n (through 1 − λⁿ or the caps) or break the order 1 − λ.
Each link checks line by line. The numerics put F1a(iii) within a few percent of the true outside mass for cube-like sets near
λ = 1, so there is no slack that could hide an error.

The second risk is the use of IJN for n < n₀. That theorem is published and holds for every symmetric body and every λ ∈ (0,1]. Its
proof has a misprint and an unaddressed measurability point, both routine to repair (§3). F4 uses it only qualitatively and only
for finitely many n.

No gap found.

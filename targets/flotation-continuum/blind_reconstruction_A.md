# Blind reconstruction A — `flotation-continuum` (level 1)

**Role:** blind reconstructor A. **Level:** 1 (original hypotheses + claimed conclusion only).
**Sources used for Phase 1:** `targets/ROLES.md` and the source paper [ANRSY] = M. A. Alfonseca, F. Nazarov,
D. Ryabogin, A. Stancu, V. Yaskin, *Two results on the homothety conjecture for convex bodies of flotation on the
plane*, Rev. Un. Mat. Argentina 69 (2026) 93–108 (`data/pdf/P144.txt`; preprint `data/pdf/P144_preprint.txt`).
No other file of `targets/flotation-continuum/` was opened before Phase 1 (Sections 0–5) was finished and saved.

---

## Phase 1 — summary of the outcome

**The claimed theorem is proved below [proved, this file] — but not from the paper's lemmas alone.**

* The paper's ingredients (Claim 2.1, Claim 2.2, Lemma 2.3, Claim 4.1, Claim 4.2 and the existence argument of §4)
  were re-derived and are correct (two harmless omissions, §1.1 and §1.5).
* These ingredients give **existence** of some α(s) (intermediate value theorem). They do **not** give uniqueness
  of α(s), Lipschitz dependence, or non-equivalence of all pairs. The obstruction is quantitative: from Lemma 2.3 and
  the dilation identity ρ_{t²δ} = t (t⁻¹ρ)_δ one only controls the α-variation of the remainder
  r(s,α) = E(s,α) − µ_l(α)s by O(√s)·|Δα|, while the transversality signal is s·|µ_l(α) − µ_l(α')| ≍ s·|Δα|
  (§1.5).
* The missing ingredient is a **mixed estimate for the dependence of the floating body on the area parameter δ,
  with an explicit first-order term in s** (Lemma M, §2). I prove it by comparing with the smooth reference body
  1 + s cos lθ, and by sharpening the localisation of the minimising normal direction from O(√s) (the paper)
  to O(s^{3/4}).
* With Lemma M, an exact "difference identity" between two solutions (§3.1) yields: E(s,·) is strictly decreasing
  (so α(s) is unique), |α(s) − α(s')| ≤ C s^{-1/2}|s − s'|, ‖ρ_s − ρ_{s'}‖_C ≤ 2|s − s'|. Non-equivalence of all
  pairs then takes a few lines: an affine equivalence would force ρ_{s'} = (s'/s)ρ_s, which moves ρ by ≈ |s − s'|/s,
  far more than 2|s − s'|.

---

## 0. Notation and the precise statement proved

* 𝕋 = ℝ/2πℤ; C = C(𝕋) with ‖f‖ = max|f|. For f ∈ L¹(𝕋): [f]_0 = (1/2π)∫f, and [f]_k = (1/π)∫ f(θ) cos kθ dθ
  for k ≥ 1. Then |[f]_0| ≤ ‖f‖ and |[f]_k| ≤ 2‖f‖.
* e(θ) = (cos θ, sin θ), e'(θ) = (−sin θ, cos θ), W^±(θ,t) as in [ANRSY]. A *star body* is the set
  {r e(τ) : 0 ≤ r ≤ ρ(τ)} with ρ ∈ C, ρ > 0. For a star body K and δ ∈ (0, vol K) the level t_K(θ;δ) is defined by
  vol(K ∩ W⁺(θ, t_K(θ;δ))) = δ (unique near the disk, §1.1). Also K_δ = ∩_θ W⁻(θ, t_K(θ;δ)), and ρ_δ := ρ_{K_δ}.
* δ(α) := α − sin α cos α = vol(B ∩ W⁺(θ, cos α)), with δ'(α) = 2 sin²α > 0; α(·) is its inverse. For the unit
  disk, B_{δ(α)} = (cos α)B, i.e. 1_{δ(α)} ≡ cos α.
* T_α f(θ) = (2 sin α)⁻¹ ∫_{θ−α}^{θ+α} f. It is a cosine multiplier: T_α cos kθ = m_k(α) cos kθ, where
  m_k(α) = sin(kα)/(k sin α) for k ≥ 1 and m_0(α) = α/sin α. Put m := m_l, µ_k := cos α − m_k(α), and
  dF_α := cos α·Id − T_α.
* F_α(ρ) := cos α·ρ − ρ_{δ(α)} for ρ ∈ C near 1. Note F_α(1) = 0.
* C_l = even 2π/l-periodic functions in C (only frequencies in lℕ₀ occur). C'_l = {f ∈ C_l : [f]_l = 0}.
  P f = f − [f]_l cos lθ, with ‖P‖ ≤ 3. B'_r = {φ ∈ C'_l : ‖φ‖ ≤ r}.
* l = 4k+1 ≥ 5 is fixed; α_l, η, I_η = [α_l − η, α_l + η] and J_η := δ(I_η) are fixed in §1.2. Constants C, c
  depend only on l and η.

**Theorem (precise form of the level-1 claim).** There are η > 0, γ_0 > 0, s_0 ∈ (0, 1/4) and K, C_α < ∞ such that:

* **(a) Existence and uniqueness of α(s).** For every s ∈ (0, s_0] there is exactly one pair
  (α, φ) ∈ I_η × B'_{γ_0} with F_α(1 + s cos lθ + φ) = 0. Call it (α(s), φ_s), put ρ_s := 1 + s cos lθ + φ_s, and
  let K_s be its star body. Moreover ‖φ_s‖ ≤ K s^{3/2} and |α(s) − α_l| ≤ C_α √s.
* **(b) α(s) is locally Lipschitz.** |α(s) − α(s')| ≤ C_α s^{−1/2}|s − s'| whenever s, s' ∈ (0, s_0] and
  s/2 ≤ s' ≤ 2s.
* **(c) Lipschitz in the Hausdorff metric.** ‖ρ_s − ρ_{s'}‖ ≤ 2|s − s'|, hence d_H(K_s, K_{s'}) ≤ 2|s − s'|,
  for all s, s' ∈ (0, s_0].
* **(d) Properties of each K_s.** Each K_s is a convex body and (K_s)_{δ(α(s))} = cos α(s)·K_s. That is,
  K_s^{D(s)} = λ(s) K_s with D(s) = δ(α(s))/vol(K_s) ∈ (0, 1/2) and λ(s) = cos α(s). K_s is not an ellipse.
* **(e) Non-equivalence.** For s ≠ s' in (0, s_0], K_s and K_{s'} are not affinely equivalent.

---

## 1. Re-check of the paper's ingredients

### 1.1 Lemma 2.3 (quasi-differential of ρ ↦ ρ_δ) — re-derived, VALID

*Statement.* For every compact I ⊂ (0, π/2) there are γ(I) ∈ (0,1) and L(I) < ∞ such that the following holds.
Suppose α ∈ I, δ = δ(α), 0 < Γ < γ, and K_1, K_2 are star bodies with ‖ρ_j − 1‖ ≤ Γ. Then for every θ,
|ρ_{1,δ}(θ) − ρ_{2,δ}(θ) − T_α(ρ_1 − ρ_2)(θ)| ≤ L(Γ‖ρ_1 − ρ_2‖_{L¹} + Q_{L√Γ}|ρ_1 − ρ_2|(θ)), where
Q_σ f(θ) = ∫_{θ−α−σ}^{θ−α+σ} f + ∫_{θ+α−σ}^{θ+α+σ} f.

Steps checked:

1. **Claim 2.1.** Put c_Γ = πΓ(1+Γ)/(2 sin α) and assume c_Γ < cos α. Then the levels t_± of (1 ± Γ)B satisfy
   |t_± − cos α| ≤ c_Γ.
   * Upper bound: the area excess of (1+Γ)B over B in a half-plane is at most (π/2)((1+Γ)² − 1) ≤ πΓ(1+Γ). The
     level must stay where the chord of (1+Γ)B is ≥ 2 sin α (a segment of a larger disk cut by a chord no longer
     than 2 sin α has area < δ), and there each unit of upward motion removes ≥ 2 sin α of area.
   * Lower bound: moving down by πΓ/(2 sin α) adds ≥ πΓ to the cap of B, while passing to (1−Γ)B removes < πΓ.
   * For any star body with (1−Γ)B ⊂ K ⊂ (1+Γ)B we get t_K(θ) ∈ [t_−, t_+]. The level is unique because the
     cross-section at such levels has length ≥ 2√((1−Γ)² − t_+²) > 0. ✔
2. **Claim 2.2 and the cone inclusion.** Define α_± by (1+Γ)cos α_+ = cos α − c_Γ and (1−Γ)cos α_− = cos α + c_Γ.
   Then for |t − cos α| ≤ c_Γ,
   ((1+Γ)B∖(1−Γ)B) ∩ (W⁺(θ,t) △ C_α(θ)) ⊂ C_{α_+}(θ)∖C_{α_−}(θ).
   Write ψ = ∠(x, e(θ)).
   * If x ∈ W⁺∖C_α, then |x|cos ψ ≥ cos α − c_Γ and |x| ≤ 1+Γ, so ψ ≤ α_+.
   * If x ∈ C_α∖W⁺, then |x|cos ψ < cos α + c_Γ and |x| ≥ 1−Γ, so ψ > α_−.
   * Finally α_+ − α_− ≤ LΓ, since arccos is Lipschitz away from ±1. ✔
3. **Area bookkeeping.** We use:
   * the area identity vol(K∩W⁺) = vol(K∩C_α) + vol(K∩(W⁺∖C_α)) − vol(K∩(C_α∖W⁺));
   * the inequality |vol(K_1∩E) − vol(K_2∩E)| ≤ vol((K_1△K_2)∩E);
   * vol(K_j ∩ C_α(θ)) = ½∫_{θ−α}^{θ+α} ρ_j²;
   * ½(ρ_1² − ρ_2²) = (ρ_1 − ρ_2) + ½(ρ_1 − ρ_2)(ρ_1 + ρ_2 − 2), and |ρ_1² − ρ_2²| ≤ 4|ρ_1 − ρ_2|. ✔
4. **Chord lengths.** At levels |t − cos α| ≤ c_Γ every such K has chord length 2 sin α + O(Γ). So moving the level
   from t_2 to t_1 changes the cap area by 2 sin α (t_1 − t_2) ± LΓ|t_1 − t_2| (both signs checked). ✔
5. **Elementary inequality.** If ax − b|x| ≤ y + z with 0 < b < a/2 and z ≥ 0, then
   x ≤ y/a + 2b|y|/a² + 2z/a. Indeed b|x| ≤ (b/a)(|ax − y| + |y|) ≤ ½|ax − y| + (b/a)|y|, hence
   ax − y ≤ max(0, 2(b/a)|y| + 2z). ✔
6. **Restricting the minimum.** ρ_{K_δ}(θ) = inf_{cos(θ−θ')>0} t(θ')/cos(θ − θ') (using t > 0). If
   cos(θ − θ') ≤ t_−/t_+, the ratio is ≥ t_+ ≥ t(θ). So the infimum is a minimum over
   |θ − θ'| ≤ ω_Γ := arccos(t_−/t_+) ≤ L√Γ. ✔
7. **Window shift.** Take θ' to be a minimiser for K_2 with |θ − θ'| ≤ ω_Γ. Then
   ρ_{1,δ}(θ) − ρ_{2,δ}(θ) ≤ (t_1(θ') − t_2(θ'))/cos(θ − θ'), and replacing the window at θ' by the window at θ
   costs integrals over intervals of length |θ − θ'| at θ ± α. ✔

   *Harmless omission:* the last step ("1 ≤ 1/cos(θ−θ') ≤ 1 + LΓ") also needs
   |t_1(θ') − t_2(θ')| ≤ C‖ρ_1 − ρ_2‖_{L¹}. This holds because the cap areas differ by at most
   vol(K_1△K_2) ≤ 2‖ρ_1 − ρ_2‖_{L¹}, and chord lengths are ≥ sin α.

**Consequences used below.** Here I = I_η and γ_1 := min(γ(I_η), 1).

* **(L1)** |t_K(θ; δ(α)) − cos α| ≤ c_0 Γ, with c_0 := π/sin(α_l − η).
* **(L2)** ρ_δ(θ) = min{t_K(θ';δ)/cos(θ − θ') : |θ' − θ| ≤ ω_Γ}, with ω_Γ ≤ L√Γ.
* **(L3)** ‖ρ_{1,δ} − ρ_{2,δ} − T_α(ρ_1 − ρ_2)‖ ≤ L_1 √Γ ‖ρ_1 − ρ_2‖, with L_1 := L(2π + 4L). This uses
  ‖·‖_{L¹} ≤ 2π‖·‖, Q_σ|f| ≤ 4σ‖f‖ and Γ ≤ √Γ.
* **(L4)** If ρ ∈ C_l then ρ_δ ∈ C_l, because the floating body inherits the dihedral symmetry D_l and ρ_δ is the
  radial function of a convex body containing a disk about 0.

### 1.2 The critical angle α_l — VALID

For l = 4k+1 and α = π/2 − β/l we have cos α = sin(β/l), sin α = cos(β/l) and sin(lα) = sin(2kπ + π/2 − β) = cos β.
Hence µ_l(α) = h(β)/(l cos(β/l)) with h(β) := (l/2) sin(2β/l) − cos β.

On (0, π/2): h' = cos(2β/l) + sin β > 0, h(0) = −1 and h(π/2) = (l/2) sin(π/l) > 0. So h has a unique zero β_l,
and α_l := π/2 − β_l/l ∈ (0, π/2) satisfies µ_l(α_l) = 0 and

  µ_l'(α_l) = −h'(β_l)/cos(β_l/l) = −(cos(2β_l/l) + sin β_l)/cos(β_l/l) < 0   (transversality).

Moreover lα_l ≡ π/2 − β_l (mod 2π) lies in (0, π/2), so sin(lα_l) = cos β_l ∈ (0, 1).

**Choice of η.** Fix η > 0 so small that I_η ⊂ (0, π/2) and:

* **(P1)** µ_l' ≤ −c_µ on I_η, where c_µ := |µ_l'(α_l)|/2. Consequently |µ_l(α) − µ_l(α')| ≥ c_µ|α − α'| on I_η,
  µ_l(α_l − η) ≥ c_µη and µ_l(α_l + η) ≤ −c_µη.
* **(P2)** µ_0 ≤ −c_l and µ_{jl} ≥ c_l (j ≥ 2) on I_η, for some c_l > 0 (see §1.3).

[numerical, l = 5: β_5 = 0.745652, α_5 = 1.421666, µ_5'(α_5) = −1.652643 (matches the closed form),
min_{j≥2} µ_{5j}(α_5) = 0.0478, µ_0(α_5) = −1.289.]

### 1.3 Claim 4.1 (uniform invertibility of dF_α on C'_l) — VALID

On C'_l only the frequencies k ∈ {0} ∪ {jl : j ≥ 2} occur.

* **Frequency 0.** µ_0(α) = (½ sin 2α − α)/sin α < 0, bounded away from 0 on I_η.
* **Frequencies jl, j ≥ 2.** If sin x ≠ 0 then |sin jx| < j|sin x| (induction:
  |sin(j+1)x| ≤ |sin jx||cos x| + |sin x|). Hence µ_{jl}(α_l) > cos α_l − sin(lα_l)/(l sin α_l) = 0. For j ≥ j_0 we
  have |m_{jl}(α)| ≤ 1/(jl sin(α_l/2)) ≤ ¼ cos α_l on I_η. The finitely many j < j_0 are handled by continuity.
  This gives (P2).
* **Inverse on C'_l.** On (L²_l)' the inverse S^{(2)}_α of dF_α has norm ≤ 1/c_l. For f ∈ C'_l put
  S_α f := (cos α)⁻¹(f + T_α S^{(2)}_α f). Since T_α maps L² into C with ‖T_α g‖ ≤ √(2α)‖g‖_{L²}/(2 sin α), and
  S_α f = S^{(2)}_α f a.e. (because cos α·S^{(2)} = Id + T S^{(2)}), we get S_α f ∈ C'_l and dF_α S_α f = f.
  Also dF_α is injective on C'_l ⊂ (L²_l)'. Therefore S_α = (dF_α|_{C'_l})⁻¹ and
  S_* := sup_{α∈I_η} ‖S_α‖_{C'_l→C'_l} ≤ sup_{I_η} (cos α)⁻¹(1 + √(2α)√(2π)/(2c_l sin α)) < ∞.

### 1.4 Claim 4.2 (fixed point) and the function E — VALID

Let s ≥ 0, α ∈ I_η and φ ∈ C'_l with s + ‖φ‖ ≤ γ_1. Set ρ = 1 + s cos lθ + φ and
H_{s,α}(φ) := φ − S_α P F_α(ρ).

* **Contraction estimate.** By (L3) and F_α(1) = 0, for two such φ_1, φ_2 (with Γ := s + max‖φ_i‖) we have
  F_α(ρ_1) − F_α(ρ_2) = dF_α(φ_1 − φ_2) − N_{12}, where ‖N_{12}‖ ≤ L_1√Γ‖φ_1 − φ_2‖. Since S_α P dF_α = Id on
  C'_l, this gives ‖H(φ_1) − H(φ_2)‖ ≤ 3S_* L_1 √Γ ‖φ_1 − φ_2‖.
* **Size of H(0).** F_α(1 + s cos lθ) = µ_l s cos lθ − N_0 with ‖N_0‖ ≤ L_1 s^{3/2}, and P cos lθ = 0. Hence
  ‖H(0)‖ ≤ 3S_* L_1 s^{3/2}.

Fix γ_0 ∈ (0, γ_1/2] and s_* ∈ (0, γ_1/2] such that 3S_*L_1√(s_* + γ_0) ≤ ½ and 3S_*L_1 s_*^{3/2} ≤ γ_0/2. Put
K := 6S_*L_1. Then for s ∈ (0, s_*] and α ∈ I_η, H_{s,α} is a ½-contraction of B'_{γ_0} into itself, and also of
B'_{Ks^{3/2}} into itself when Ks^{3/2} ≤ γ_0. Hence:

* **(F1)** There is a unique fixed point φ_{s,α} ∈ B'_{γ_0}, and ‖φ_{s,α}‖ ≤ K s^{3/2}.
* **(F2)** For φ ∈ B'_{γ_0}: P F_α(1 + s cos lθ + φ) = 0 ⇔ φ = φ_{s,α} (because S_α is injective).
* **(F3)** F_α(ρ_{s,α}) = E(s,α) cos lθ, where ρ_{s,α} := 1 + s cos lθ + φ_{s,α} and
  E(s,α) := [F_α(ρ_{s,α})]_l.
* **(F4)** |E(s,α) − µ_l(α)s| ≤ C_E s^{3/2} with C_E := 4√2 L_1, provided Ks^{3/2} ≤ s. Indeed,
  F_α(ρ_{s,α}) = dF_α(ρ_{s,α} − 1) − N with ‖N‖ ≤ L_1√(2s)·2s, and [dF_α(ρ_{s,α} − 1)]_l = µ_l s.

(F1)–(F4) are the paper's construction. The paper then shows that E(s,·) is continuous and changes sign, which gives
a zero. That part is correct but gives existence only; §3 replaces it.

### 1.5 Why the paper's lemmas do not suffice for the claimed theorem (and minor remarks)

Write E(s,α) = µ_l(α)s + r(s,α). The α-dependence of F_α enters through δ(α). The only tool in the paper for
varying δ is the dilation identity ρ_{t²δ} = t (t⁻¹ρ)_δ followed by Lemma 2.3 at a fixed δ. But ρ and t⁻¹ρ differ by
a pure dilation of size ≈ |t − 1| ≍ |α − α'|, and (L3) has error L_1√Γ|t − 1| with Γ ≍ s. So the best α-Lipschitz
bound for r(s,·) obtainable this way is O(√s). The signal s|µ_l(α) − µ_l(α')| ≥ c_µ s|α − α'| is smaller by a factor
√s. As far as these bounds go, E(s,·) could have many zeros in |α − α_l| ≲ √s.

No sharpening of the first-order error alone can repair this. In the dilation direction the first-order error is a
genuine second-order (mixed) term of size ≍ s|α − α'|, and its l-th Fourier coefficient is exactly
s(m(α) − m(α')), which is part of the signal µ_l(α) − µ_l(α') = (cos α − cos α') − (m(α) − m(α')) itself. That mixed
term must therefore be computed. This is Lemma M.

Minor remarks on [ANRSY] §4; none of them affects existence:

1. The Lemma 2.3 omission noted in §1.1.
2. The paper's non-equivalence remark covers only pairs with s'/s ∉ [¼, 4] (the paper says "differing 10 times").
   That is exactly what it claims.
3. The α-continuity paragraph proves only continuity of S_α : C'_l → C'_l. The resolvent identity
   S_α − S_{α'} = S_α (dF_{α'} − dF_α) S_{α'}, together with ‖T_α − T_{α'}‖_{C→C} ≤ C|α − α'|, even gives Lipschitz
   dependence. This is not needed below.

---

## 2. Lemma M (mixed δ-variation of the floating body) — [proved]

**Lemma M.** There are s_M, ε_M > 0 and C_M < ∞, depending only on l and η, with the following property. Let
0 ≤ s ≤ s_M, let φ ∈ C(𝕋) with ‖φ‖ ≤ ε ≤ ε_M, and put ρ := 1 + s cos lθ + φ. Then for all δ_1, δ_2 ∈ J_η, writing
α_i := α(δ_i),

  ‖ρ_{δ_2} − ρ_{δ_1} − (cos α_2 − cos α_1) − s(m(α_2) − m(α_1)) cos lθ‖ ≤ C_M (s² + ε) |δ_2 − δ_1|.   **(M)**

(No symmetry of φ is needed.) Notation in this proof: ρ_ref := 1 + s cos lθ with star body K_ref; K is the star body
of ρ; Γ := s + ε.

**Step 1 (smooth reference body).** Fix κ > 0 small and let U := [cos(α_l + η) − κ, cos(α_l − η) + κ] ⊂ (0, 1).
For (θ, u, s) ∈ 𝕋 × U × [−s_2, s_2], consider g(τ) := (1 + s cos lτ) cos(τ − θ) − u on (θ − π/2, θ + π/2).

* *Structure of g.* g is C¹-close (distance ≤ (1 + l)|s|) to g_0(τ) = cos(τ − θ) − u. The function g_0 has exactly
  two zeros θ ± arccos u, both simple (|g_0'| = √(1 − u²) ≥ c), and |g_0| ≥ c outside fixed neighbourhoods of them;
  near τ − θ = ±π/2 we have g → −u < 0. Hence, for s_2 small, g has exactly two zeros τ_± = θ ± a_±(θ,u,s) and
  g > 0 exactly between them. The a_± are C^∞, by the implicit function theorem and compactness of 𝕋 × U.
* *Cap area and chord length.* Therefore
  A_ref(θ,u,s) := vol(K_ref ∩ W⁺(θ,u)) = ∫_{τ_−}^{τ_+} ½[(1 + s cos lτ)² − u² sec²(τ − θ)] dτ is C^∞. The
  boundary terms vanish, so ∂_u A_ref = −u[tan a_+ + tan a_−] =: −ℓ_ref(θ,u,s), the chord length of K_ref. Also
  ∂_s A_ref = ∫_{τ_−}^{τ_+} (1 + s cos lτ) cos lτ dτ, and ℓ_ref ≥ ℓ_min := √(1 − max U²) > 0.
* *Reference level.* At s = 0, A_ref(θ, cos α, 0) = δ(α). By the implicit function theorem and compactness, for
  s_2 small the equation A_ref(θ, u, s) = δ (δ ∈ J_η) has a unique solution u = t_ref(θ;δ,s) ∈ U. It is C^∞ in
  (θ, δ, s), with t_ref(θ;δ,0) = cos α(δ) and ∂_δ t_ref = −1/ℓ_ref(θ, t_ref, s).
* *First-order term.* ∂_s t_ref(θ;δ,0) = −∂_s A_ref/∂_u A_ref = (2 sin α)⁻¹ ∫_{θ−α}^{θ+α} cos lτ dτ = m(α) cos lθ.

Taylor's formula with integral remainder therefore gives

  t_ref(θ;δ,s) = cos α(δ) + s m(α(δ)) cos lθ + s² R(θ,δ,s),  with R ∈ C^∞.   (1.1)

The following bounds hold on 𝕋 × J_η × [0, s_2] (respectively 𝕋 × U × [0, s_2]):

* M_1 := max|∂_δ R| < ∞;
* |∂_θ t_ref|, |∂_θ² t_ref| ≤ M_2 s, since both vanish at s = 0;
* M_3 := max|∂_u ℓ_ref| < ∞.

**Step 2 (chord lengths of K).** For u ∈ U let ℓ(θ,u) := |{v ∈ ℝ : u e(θ) + v e'(θ) ∈ K}| (one-dimensional
Lebesgue measure). *Claim:* |ℓ(θ,u) − ℓ_ref(θ,u,s)| ≤ C_2 ε for s ≤ s_2 and ε ≤ ε_2.

*Proof.* Write p(v) = u e(θ) + v e'(θ), so |p(v)| = √(u² + v²) and arg p(v) = θ + arctan(v/u). Then
p(v) ∈ K ⇔ G(v) ≤ φ(arg p(v)), where G(v) := |p(v)| − ρ_ref(arg p(v)). Hence

  {G ≤ −ε} ⊂ {v : p(v) ∈ K} ⊂ {G ≤ ε},  and {G ≤ 0} = [v_−, v_+] is the chord of K_ref.

Now G = G_0 − s cos(l(θ + arctan(v/u))), where G_0(v) = √(u² + v²) − 1 is even and strictly increasing in |v|, with
zero v_0 = √(1 − u²) and G_0' = v/|p(v)|. Fix a width w ≤ v_0/2. On |v| ∈ [v_0 − w, v_0 + w] we have |G_0'| ≥ c;
on |v| ≤ v_0 − w we have G_0 ≤ −c; on |v| ≥ v_0 + w we have G_0 ≥ c. The perturbation has C¹ norm ≤ s(1 + l/min U).
So for s ≤ s_2 the same holds for G with c/2, and G has exactly one zero v_± in each window. For ε < min(c/2, cw/2)
this gives {G ≤ ε} ⊂ [v_− − 2ε/c, v_+ + 2ε/c] and {G ≤ −ε} ⊃ [v_− + 2ε/c, v_+ − 2ε/c]. Hence
|ℓ − ℓ_ref| ≤ 4ε/c =: C_2 ε. ∎

**Step 3 (levels of K versus levels of K_ref).** Let A(θ,u) := vol(K ∩ W⁺(θ,u)) = ∫_u^∞ ℓ(θ,u') du' (Cavalieri)
and t(θ;δ) := t_K(θ;δ). By (L1), t(θ;δ) ∈ U for δ ∈ J_η once c_0Γ < κ.

* **(3a)** |t(θ;δ) − t_ref(θ;δ,s)| ≤ C_1 ε. Indeed |A − A_ref| ≤ vol(K △ K_ref) = ½∫|ρ² − ρ_ref²| ≤ 3πε. So
  ℓ_min|t − t_ref| ≤ |A_ref(θ,t) − A_ref(θ,t_ref)| = |A_ref(θ,t) − A(θ,t)| ≤ 3πε, and we may take C_1 := 3π/ℓ_min.
* **(3b)** For fixed θ, δ ↦ t(θ;δ) − t_ref(θ;δ,s) is Lipschitz on J_η with constant C_3 ε.
  * By Step 2, ℓ ≥ ℓ_min/2 on U, so A(θ,·) is strictly decreasing on U with
    A(θ,u_1) − A(θ,u_2) ≥ (ℓ_min/2)(u_2 − u_1). Hence its inverse δ ↦ t(θ;δ) is Lipschitz.
  * By Lebesgue differentiation, ∂_u A(θ,u) = −ℓ(θ,u) for u outside a null set Z. The set A(θ,Z) is null (a
    Lipschitz image of a null set). For δ ∉ A(θ,Z), the inverse of a continuous strictly monotone function is
    differentiable with ∂_δ t = −1/ℓ(θ, t(θ;δ)).
  * Hence for a.e. δ, |∂_δ(t − t_ref)| = |ℓ(θ,t) − ℓ_ref(θ,t_ref)|/(ℓ ℓ_ref) ≤ (C_2ε + M_3 C_1 ε)/(ℓ_min²/2)
    =: C_3 ε. Since t − t_ref is absolutely continuous in δ, the claim follows.
* **(3c)** Combining (3b) with (1.1): for δ_1, δ_2 ∈ J_η and every θ',

  t(θ';δ_2) − t(θ';δ_1) = D_0 + s D_1 cos lθ' + r(θ'),  |r(θ')| ≤ (C_3 ε + M_1 s²)|δ_2 − δ_1|,   (3.1)

  where D_0 := cos α_2 − cos α_1 and D_1 := m(α_2) − m(α_1). Moreover |D_0| + |D_1| ≤ M_4|δ_2 − δ_1|.

**Step 4 (the minimising normal is within O(s + √ε) of θ).** Fix θ and δ ∈ J_η, and put ω_0 := ½. On
|θ' − θ| ≤ ω_0 define f(θ') := t(θ';δ) sec(θ − θ') and f_ref(θ') := t_ref(θ';δ,s) sec(θ − θ').

* By (L2), ρ_δ(θ) = f(θ*) for some θ* with |θ* − θ| ≤ ω_Γ ≤ L√Γ ≤ ω_0/2 (Γ small), and f(θ*) = inf f.
* By (3a), |f − f_ref| ≤ 2C_1 ε.
* Since sec'' = sec(tan² + sec²) ≥ 1, sec ≤ 2 and |sec'| ≤ 1 on [−½, ½], we get
  f_ref'' ≥ min U − 4M_2 s ≥ ½ min U =: c_2 > 0. Also |f_ref'(θ)| = |∂_θ t_ref(θ)| ≤ M_2 s.
* So f_ref is strictly convex on [θ − ω_0, θ + ω_0], and its minimiser θ*_ref satisfies |θ*_ref − θ| ≤ M_2 s/c_2
  (because f_ref'(θ ± x) has the sign of ±x for x > M_2 s/c_2). Moreover
  f_ref(θ') ≥ f_ref(θ*_ref) + (c_2/2)(θ' − θ*_ref)².
* Then (c_2/2)(θ* − θ*_ref)² ≤ f_ref(θ*) − f_ref(θ*_ref) ≤ f(θ*) − f(θ*_ref) + 4C_1ε ≤ 4C_1ε.

Hence

  |θ* − θ| ≤ σ := M_2 s/c_2 + √(8C_1 ε/c_2).   (4.1)

(The paper's localisation is only |θ* − θ| ≤ L√Γ; σ² = O(s² + ε) is what makes the quadratic error below small.)

**Step 5 (conclusion).** Fix θ and choose minimisers θ_1*, θ_2* for δ_1, δ_2 as in Step 4. By the min formula,

  [t(θ_2*;δ_2) − t(θ_2*;δ_1)] sec(θ − θ_2*) ≤ ρ_{δ_2}(θ) − ρ_{δ_1}(θ) ≤ [t(θ_1*;δ_2) − t(θ_1*;δ_1)] sec(θ − θ_1*).

For θ' ∈ {θ_1*, θ_2*} we have |θ' − θ| ≤ σ. By (3.1),
|t(θ';δ_2) − t(θ';δ_1) − D_0 − sD_1 cos lθ| ≤ (s M_4 l σ + C_3 ε + M_1 s²)|Δδ|. Also
|[·] sec(θ − θ') − [·]| ≤ |[·]| σ² ≤ 2M_4 σ²|Δδ|, using sec σ − 1 ≤ σ² for σ ≤ ½. Both bounds are therefore within
(s M_4 l σ + C_3 ε + M_1 s² + 2M_4 σ²)|Δδ| of D_0 + sD_1 cos lθ. Finally, by (4.1), σ² ≤ C(s² + ε) and
sσ ≤ C(s² + s√ε) ≤ C(s² + ε). This proves (M). ∎

---

## 3. Proof of the Theorem

**3.0 Constants.** Fix η, γ_0, s_*, K, C_E as in §1.2–§1.4, and s_M, ε_M, C_M as in Lemma M. Then choose
s_0 ∈ (0, ¼) so small that all of the following hold:

* s_0 ≤ s_*, s_M; K s_0^{3/2} ≤ min(s_0, ε_M, γ_0); 2s_0 ≤ γ_1;
* 3S_* L_1 √(2s_0) ≤ ½;
* the smallness conditions marked "(s small)" below hold.

**3.1 The difference identity (D).** Let s, s' ∈ (0, s_0] and α, α' ∈ I_η, and write:

* φ := φ_{s,α}, φ' := φ_{s',α'}, ρ := ρ_{s,α}, ρ' := ρ_{s',α'};
* E := E(s,α), E' := E(s',α'), δ := δ(α), δ' := δ(α');
* s_max := max(s, s').

By (F3), cos α ρ − ρ_δ − cos α' ρ' + ρ'_{δ'} = (E − E') cos lθ. Split
ρ_δ − ρ'_{δ'} = [ρ_δ − ρ'_δ] + [ρ'_δ − ρ'_{δ'}]:

* By (L3) with Γ ≤ 2s_max: [ρ_δ − ρ'_δ] = T_α(ρ − ρ') + e_1, with ‖e_1‖ ≤ L_1√(2s_max)(|s − s'| + ‖φ − φ'‖).
* By Lemma M applied to ρ' (ε = Ks'^{3/2}): [ρ'_δ − ρ'_{δ'}] = (cos α − cos α') + s'(m(α) − m(α')) cos lθ + e_2,
  with ‖e_2‖ ≤ C_M(s'² + Ks'^{3/2})|δ − δ'| ≤ 2C_M(1 + K) s'^{3/2}|α − α'|.

Using ρ' − 1 = s' cos lθ + φ' and dF_α(ρ − ρ') = (s − s')µ_l(α) cos lθ + dF_α(φ − φ'), this is exactly

  dF_α(φ − φ') + (cos α − cos α')φ' + [(s − s')µ_l(α) + s'(µ_l(α) − µ_l(α'))] cos lθ
    = (E − E') cos lθ + e_1 + e_2.   **(D)**

* **Applying P.** Note that dF_α(φ − φ') and φ' lie in C'_l, and P cos lθ = 0. Thus
  φ − φ' = S_α[P(e_1 + e_2) − (cos α − cos α')φ']. With a := 3S_*L_1√(2s_max) ≤ ½ this gives

  ‖φ − φ'‖ ≤ C_φ(√s_max |s − s'| + s'^{3/2}|α − α'|).   **(D1)**

* **Taking the l-th coefficient** (and inserting (D1)):

  |E − E' − (s − s')µ_l(α) − s'(µ_l(α) − µ_l(α'))| ≤ 2‖e_1‖ + 2‖e_2‖
    ≤ C_D(√s_max |s − s'| + s_max^{3/2}|α − α'|).   **(D2)**

**3.2 Part (a).**

* *Monotonicity of E(s,·).* Take s = s' in (D2). By (P1), for α < α' in I_η,
  E(s,α) − E(s,α') ≥ c_µ s (α' − α) − C_D s^{3/2}(α' − α) ≥ (c_µ s/2)(α' − α) > 0 (s small). So E(s,·) is continuous
  (Lipschitz) and strictly decreasing on I_η.
* *Sign change.* By (F4) and (P1), E(s, α_l − η) ≥ c_µηs − C_E s^{3/2} > 0 > −c_µηs + C_E s^{3/2} ≥ E(s, α_l + η)
  (s small).
* *Hence* E(s,·) has exactly one zero α(s) in I_η.
* *Identification.* If (α, φ) ∈ I_η × B'_{γ_0} solves F_α(1 + s cos lθ + φ) = 0, then PF_α = 0, so φ = φ_{s,α}
  by (F2) and E(s,α) = 0, i.e. α = α(s). Conversely (α(s), φ_{s,α(s)}) is a solution.
* *Bounds.* ‖φ_s‖ ≤ Ks^{3/2} by (F1). Also |µ_l(α(s))| ≤ C_E√s by (F4), so |α(s) − α_l| ≤ (C_E/c_µ)√s by (P1).

**3.3 Part (b).** Let s/2 ≤ s' ≤ 2s, α = α(s), α' = α(s'), so E = E' = 0. Use the following facts in (D2):

* |µ_l(α)| ≤ C_E√s;
* s'|µ_l(α) − µ_l(α')| ≥ (c_µ s/2)|α − α'|;
* s_max ≤ 2s.

They give (c_µ s/2 − C_D(2s)^{3/2})|α − α'| ≤ (C_E + √2 C_D)√s|s − s'|. Hence (s small)
|α − α'| ≤ C_α s^{−1/2}|s − s'| with C_α := 4(C_E + √2 C_D)/c_µ. On every compact subinterval [a, b] ⊂ (0, s_0],
α(·) is therefore Lipschitz, with constant ≤ C_α a^{−1/2}.

**3.4 Part (c).**

* *Nearby parameters.* Insert (b) into (D1): for s/2 ≤ s' ≤ 2s,
  ‖φ_s − φ_{s'}‖ ≤ C_φ(√(2s) + (2s)^{3/2} C_α s^{−1/2})|s − s'| ≤ C'_φ √s |s − s'|. Hence
  ‖ρ_s − ρ_{s'}‖ ≤ (1 + C'_φ√s)|s − s'| ≤ 2|s − s'| (s small).
* *General pairs.* For arbitrary 0 < s < s' ≤ s_0, use the chain σ_0 = s, σ_{i+1} = min(2σ_i, s'). Consecutive
  points have ratio ≤ 2, and summing gives ‖ρ_s − ρ_{s'}‖ ≤ 2(s' − s).
* *Hausdorff distance.* For star bodies, d_H(K, K') ≤ ‖ρ_K − ρ_{K'}‖: the point r e(θ) ∈ K is within
  (r − ρ_{K'}(θ))_+ of min(r, ρ_{K'}(θ)) e(θ) ∈ K'.

**3.5 Part (d).**

* *Homothety and convexity.* F_{α(s)}(ρ_s) = 0 means ρ_{(K_s)_δ} = cos α(s)·ρ_{K_s} with δ = δ(α(s)), i.e.
  (K_s)_δ = cos α(s)·K_s. Since (K_s)_δ is an intersection of closed half-planes, it is convex, and so is
  K_s = (cos α(s))⁻¹(K_s)_δ. K_s is compact with nonempty interior.
* *Density.* vol(K_s) = ½∫ρ_s² = π + O(s^{3/2}) (using ‖φ_s‖ ≤ Ks^{3/2}), and
  δ(α(s)) ≤ δ(α_l + η) < π/2. So D(s) := δ(α(s))/vol(K_s) ∈ (0, ½) for s small, and λ(s) = cos α(s) ∈ (0, 1).
* *Not an ellipse.* Suppose K_s were an ellipse E. Let R be the rotation by 2π/l. Since ρ_s ∈ C_l, R K_s = K_s.
  * The centroid of E is fixed by R, hence equals 0, so E = {x : ⟨Qx, x⟩ ≤ 1} with Q > 0 uniquely determined.
  * R E = E gives R Q Rᵀ = Q, i.e. Q commutes with R.
  * If v is an eigenvector of Q, so is Rv, and v, Rv are independent because 2π/l ∉ πℤ (l ≥ 3). Hence Q = cI.
  * Then ρ_s would be constant, contradicting [ρ_s]_l = s > 0.

**3.6 Part (e).** Let 0 < s < s' ≤ s_0 and suppose A(K_s) = K_{s'} with A x = Mx + b affine.

* *b = 0.* The centroid is affinely equivariant, and the centroid of each K_s is 0 (it is fixed by R). Hence b = 0.
* *M is a similarity.* The inertia matrix I(K) = ∫_K x xᵀ dx satisfies I(RK) = R I(K) Rᵀ. Rotation invariance
  forces I(K_s) = c_s I by the same commutation argument as in 3.5. On the other hand
  I(MK_s) = |det M| M I(K_s) Mᵀ. So M Mᵀ = c I, i.e. M = tU with t > 0 and U orthogonal.
* *Reduction to a dilation.* Since ρ_s is even, in both cases (rotation or reflection) ρ_{s'}(θ) = t ρ_s(θ − ψ) for
  some ψ. Compare the e^{ilθ} Fourier coefficients: s'/2 = t e^{−ilψ} s/2, so e^{ilψ} = 1 and t = s'/s. Then
  ψ ∈ (2π/l)ℤ, so ρ_s(θ − ψ) = ρ_s(θ). Hence ρ_{s'} = (s'/s) ρ_s.
* *Contradiction.* Then ‖ρ_{s'} − ρ_s‖ = ((s' − s)/s)‖ρ_s‖ ≥ (s' − s)/(2s), because ρ_s ≥ 1 − s − Ks^{3/2} ≥ ½.
  By (c), the same quantity is ≤ 2(s' − s). So s ≥ ¼, contradicting s_0 < ¼.

∎ (Theorem)

---

## 4. Numerical sanity checks — [numerical] (evidence only, l = 5)

Scratch scripts (not stored in the repository, as this task allows writing only this file) used numpy/scipy.

* **Closed forms.** β_5, α_5 and µ_5'(α_5) = −1.652643 were computed. The finite-difference derivative agrees with
  the closed form of §1.2 to 6 digits.
* **Lemma M's first-order term on the reference body ρ = 1 + s cos 5θ.** I computed the levels t(θ;δ) by root-finding
  on the cap area, with α_{1,2} = α_5 ∓ 0.05. The ratio [t(·;δ_2) − t(·;δ_1)]_l/s was 0.065858, 0.065826 and 0.065818
  at s = 0.02, 0.01 and 0.005, against the predicted m(α_2) − m(α_1) = 0.065815. The deviation is ∝ s, i.e. the
  error is O(s²) in absolute terms, as in (M). The 0-th coefficient matched cos α_2 − cos α_1 to 6 digits.
* **Full discretised problem.** I used a grid of N = 4000 points and kept 61 cosine modes (multiples of 5). The
  floating body was computed from Newton-solved levels via the min formula, and the iteration was
  φ ← φ − S P F_α(1 + s cos 5θ + φ).
  * E(s,·) is strictly decreasing on α_5 ± 0.01 for s = 0.005, 0.01, 0.015 (at s = 0.02 as well, on α_5 ± 0.004).
  * The unique root satisfies α(s) − α_5 ≈ 34.7s², 34.4s², 33.5s².
  * ‖φ_s‖ ≈ 22–25s².
  * s/a_0(s) is increasing.
  * The iteration fails for s ≥ 0.04. This is consistent with the small multiplier µ_{10}(α_5) ≈ 0.048 and confirms
    that s_0 is genuinely small.

The numerics indicate that the true behaviour is α(s) − α_l = O(s²) and φ_s = O(s²). The proved bounds O(√s) and
O(s^{3/2}) are weaker but sufficient.

## 5. Ledger (Phase 1)

| Claim | Status |
|---|---|
| Lemma 2.3, Claims 2.1/2.2/4.1/4.2 of [ANRSY] | re-derived, VALID (harmless omissions §1.1, §1.5) |
| Existence of α(s) (paper §4) | VALID |
| Uniqueness of α(s) from the paper's lemmas alone | **not obtainable** with their error terms (§1.5) |
| Lemma M (mixed δ-variation, explicit first-order term, error C(s² + ε)\|Δδ\|) | [proved] §2 |
| Difference identity (D), (D1), (D2) | [proved] §3.1 |
| (a) uniqueness of α(s) in I_η × B'_{γ_0}; ‖φ_s‖ ≤ Ks^{3/2}; \|α(s) − α_l\| ≤ C√s | [proved] §3.2 |
| (b) \|α(s) − α(s')\| ≤ C s^{−1/2}\|s − s'\| (locally Lipschitz) | [proved] §3.3 |
| (c) ‖ρ_s − ρ_{s'}‖ ≤ 2\|s − s'\|, so d_H ≤ 2\|s − s'\| | [proved] §3.4 |
| (d) convex, homothetic to its floating body, not an ellipse | [proved] §3.5 |
| (e) pairwise affine non-equivalence for all s ≠ s' | [proved] §3.6 |
| α(s) − α_l ≈ 34 s², ‖φ_s‖ ≈ 23 s² (l = 5) | [numerical] |

**Phase 1 verdict on the claim itself:** TRUE; the proof is complete given Lemma M, which goes beyond the paper.
Any written proof that obtains uniqueness or Lipschitz dependence of α(s) **only** from Lemma 2.3 (plus scaling or
continuity in α) has a gap at exactly the point described in §1.5.

---

## Phase 2 — comparison with `constructor_A.md`

*(Written only after Phase 1 above was saved; `constructor_A.md` was then read in full. No other file of the target
folder was opened.)*

**Version audited:** `constructor_A.md` as present on Dec 6, 2026: Theorem A, Theorem B, Lemmas 1–5 and 8–9,
Propositions 6–7, ledger A0–A15.

### P2.1 Agreement at the level of architecture

The constructor's proof and mine have the same skeleton and agree on every conclusion.

| Step | constructor_A | this reconstruction |
|---|---|---|
| Gap in the paper | (G1): the intermediate value theorem gives existence only; the α-variation of the O(s^{3/2}) remainder is uncontrolled | §1.5: identical diagnosis |
| Contraction, uniform constants | Lemma 1 (ball B_1 of fixed radius 2L_2 s_1^{3/2}) | §1.4 (ball B'_{γ_0}) |
| Key new estimate | Lemma 5: mixed α-variation, error C Γ(Γ+Λ)\|Δα\| for Lipschitz ρ | Lemma M: mixed δ-variation, error C_M(s² + ε)\|Δδ\| for ρ = 1 + s cos lθ + φ, ‖φ‖ ≤ ε |
| Regularity input for it | Lemma 4: every fixed point has Lip ≤ C√s (via convexity of the floating body, Lemma 3) | none: C⁰-closeness to the smooth reference body suffices |
| φ- and E-differences | Lemma 2 (quantitative contraction principle) + Prop. 6(a)–(e) | difference identity (D), (D1), (D2) |
| Monotonicity, unique zero | Prop. 7: E(s,·) decreasing at rate (c_0/2)s | §3.2: same, rate (c_µ/2)s |
| Lipschitz bounds | \|α(s') − α(s'')\| ≤ C\|s' − s''\|/√max(s',s''); ‖ρ_{s'} − ρ_{s''}‖ ≤ (1 + C√s_0)\|s' − s''\| | ratio-restricted version of the same α bound; constant 2 for ρ |
| Affine classes | Lemma 8 (centroid + inertia ⇒ similarity), Lemma 9 (N_l = 2\|ĉ_l\|/ĉ_0 invariant, strictly increasing) | §3.6 (same reduction, then ρ_{s'} = (s'/s)ρ_s contradicts 2-Lipschitz) |

The two "key estimates" are equivalent statements. (T_{α'} − T_{α''})(ρ − 1) = s(m(α') − m(α''))cos lθ +
(T_{α'} − T_{α''})φ, and the last term is O(ε|Δα|). For the fixed points both errors are O(s^{3/2})|Δα|. In each
case this is exactly what beats the O(s)|Δα| signal.

### P2.2 Line-by-line check of the constructor's new arguments

* **Lemma 3** (radial function of convex Q with rB ⊂ Q ⊂ RB is R√(R²/r² − 1)-Lipschitz). Verified: support
  inequality, cos ψ ≥ r/R, q(Δ)/Δ → τ_0, and the subdivision argument. VALID.
* **Lemma 4** (Lip ρ_{s,α} ≤ C_Λ√s for every α ∈ J_0, not just at α(s)). Verified:
  * identity (4.1), cos α ρ = ρ_{[α]} + E cos lθ, holds at every fixed point;
  * t_−B ⊂ K_{[α]} ⊂ t_+B with |t_± − cos α| ≤ κΓ;
  * R/r ≤ 1 + 8κΓ/(3c) and R²/r² − 1 ≤ 7κΓ/cos a_+;
  * |E| ≤ C_E s.

  VALID. This is a neat observation absent from my route.
* **Lemma 5.** VALID; every displayed identity was re-derived.
  * Claim 5.1 (single chord): window, middle and outside estimates, with constants C_w, c_g, Λ_0 checked.
  * Claim 5.2: Cavalieri; ∂_θA = ½(ρ_+² − ρ_−²) by dominated convergence; C¹ implicit function theorem;
    ∂_δ t = −1/ℓ; |∂_θ t| ≤ C_1Γ.
  * (5.3b)–(5.3c): I re-derived the exact cancellation of the r_± terms and the coefficient
    −τ(1 + sin²α − cos²α)/sin α = −2τ sin α.
  * (5.3d): −1/ℓ against d/dδ[cos α + T_α(ρ − 1)(θ)], including d/dα T_α f = −cot α·T_α f + (f(θ+α) + f(θ−α))/(2 sin α).
  * Claim 5.4: integration over δ ∈ [δ'', δ'], with (Q1) at each intermediate α.
  * Variation bound for M.
  * Claim 5.5: O(Γ) localisation, sharper than my O(s + √ε).
  * Final two-sided estimate.
* **Lemma 2 / (3.1), Prop. 6(a)–(e), transversality, Prop. 7.** Verified. The decomposition (6.1) is correct, and
  P(dF_{α'} − dF_{α''})(s cos lθ + φ'') = (dF_{α'} − dF_{α''})φ''. The closed form
  µ_l'(α_l) = −(cos(2β_l/l) + sin β_l)/cos(β_l/l) agrees with mine (and with my numerics: −1.652643 for l = 5). VALID.
* **Theorem A, Lemmas 8–9, Theorem B.** Verified:
  * the global form |α(s') − α(s'')| ≤ C|s' − s''|/√max(s', s''), via 6(d) and |µ_l(α'')| ≤ C√s'';
  * the Hausdorff bound;
  * the algebra of ν(s') − ν(s'') in Lemma 9(c);
  * reflections handled in Lemma 9(a);
  * "not centrally symmetric" (l odd).

  VALID.

### P2.3 Minor issues (cosmetic; none affects validity)

1. **§1.3 (G1).** The constructor says the paper's tools give
   E(s,α') − E(s,α'') = (µ_l(α') − µ_l(α''))s + O(|Δα|). Using the dilation identity
   ρ_{t²δ} = t (t⁻¹ρ)_δ together with Lemma 2.3, one can get O((√s + √|Δα|)|Δα|). The conclusion (no monotonicity)
   is unchanged.
2. **Claim 5.2(a).** As written, "bounded on I_0" is not literally true: for φ ∈ I_0 and |θ − θ_0| ≤ c',
   |φ − θ| can reach π/2. Only φ in the union of the supports of h_{θ,t} and h_{θ+η,t} matters. There
   |φ − θ| ≤ α + w + |η| ≤ π/2 − 2c' + |η| < π/2, since α + w ≤ a_+ + (π/2 − a_+)/2 = π/2 − 2c'. So the domination
   holds once this is said.
3. **Lemma 5 hypotheses.** Lemma 5 needs the Lipschitz hypothesis, and the constructor correctly flags this (§5.6). My
   Lemma M shows it can be traded for C⁰-closeness to a smooth reference body. Either input suffices for the
   theorem.

### P2.4 Verdict

**VALID** (level 1). My independent reconstruction (Phase 1, written blind) proves the same theorem with the same
architecture. The essential new ingredient — a mixed area-parameter variation estimate whose first-order term is
explicit and whose error is O(s^{3/2})|Δα| — appears in both, with genuinely different proofs: Lipschitz regularity
plus single-chord structure in the constructor, smooth reference body plus chord-measure comparison here. The
remaining steps (unique zero of E(s,·), local Lipschitz α(s), Lipschitz s ↦ K_s in the Hausdorff metric, convexity,
homothety, not an ellipse, pairwise affine non-equivalence) check out line by line. The issues in §P2.3 are cosmetic.

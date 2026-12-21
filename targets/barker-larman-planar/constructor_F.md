STATUS (2026-12-21 00:45 PT): exact counterexample NOT proved. New: Thm F1 [proved] (true Newton in an analytic scale closes despite *multiplicative* width loss — corrects the heuristic of phase 2 §3(b) and constructor E's E7); Lemma F2 [proved; constants from the verified phase-2 certificate]; Thm F3 [conditional on (H_F), a fixed-δ right-inverse estimate at bodies C¹⁵-close to the certified M256 body]; Prop F4 [proved] (no two distinct ellipses have equal tangent-chord functions). In progress: numerical test of (H_F) in analytic weights; M2. Next save ≤ 40 min.

# Constructor F (continuation run) — exact counterexample attempt for N116 (planar Barker–Larman)

Curated by Paata Ivanisvili

Tags: [proved] / [computer-assisted, rigorous] / [conditional on X] / [numerical] / [failed] / [heuristic].
Notation: as in `constructor_A.md` §1, §5, `constructor_A_phase2.md`, and `constructor_E.md` (G-class 𝒢, arc form, drift equation).
Code: `code_F/` (commands stated with each claim). Environment: python-flint 0.9.0 (arb ball arithmetic), mpmath 1.3, numpy, scipy.

## 0. Log

- 2026-12-20 21:24 PT: read `targets/ROLES.md`, `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `constructor_A_phase2.md`, `constructor_E.md`,
  the sheet `problems/N116-*/problem.tex`, and `code_A/rigorous_defect.py`, `code_A/hp_gn.py`, `code_E/*.py` with their outputs.
- 23:26 PT: first save (no results). An earlier working session was lost before it was saved; nothing from it is claimed.
- 2026-12-21 00:45 PT: §§2–5 written (M1 analysis, conditional theorem, ellipse rigidity).

## 1. Starting point (quoted, with the status recorded in AUDIT.md)

- Certified near-solution [computer-assisted, rigorous; verified in AUDIT.md]: at δ = 0.08 the M256 body ρ̄ = Σ_{k even ≤ 256} c_k cos kφ
  (`code_A/hp_gn_coeffs_d0.08_M256.txt`; doubly symmetric) has sup_θ|ℓ_K − ℓ_{R_{π/2}K}| ≤ 2.73·10⁻⁹¹ (independent re-certification;
  2.44·10⁻⁹⁰ in the constructor's certificate), radial gap ρ̄(0) − ρ̄(π/2) ≥ 0.1599, 1.3379B ⊂ K ⊂ 1.498B, curvature numerator ≥ 1.4017.
  The certificate `code_A/hp_gn_coeffs_d0.08_M256_rigorous_N600.txt` also gives, on U = {|Im φ| ≤ 0.25}: |ρ̄| ≥ 1.3286,
  Re(1 − ρ̄⁻²) ≥ 0.4335, sup|α̅′| ≤ 0.1306, sup|Im α̅| ≤ 0.0417, sup|Ē| ≤ 1.1304, where α̅ = arccos(1/ρ̄) and Ē = ρ̄(1 − ρ̄⁻²)^{1/2}.
- Structure [proved in constructor_A_phase2 §2 / constructor_E §1–2]: DF(u)h = Π_odd(h + (h∘σ)σ′); in 𝒢 = {doubly symmetric, ρ(π/4) = √2}
  one has F(𝒢) ⊂ W = {f R-odd, even, f(0) = 0}, and the linear problem reduces to the drift equation S^χ(𝒜_τH₀) = 2S^χF₀ + πm.
- [proved, phase 2 §3, audited with fixes] u ↦ DF(u) is not norm-continuous in any fixed space; compositions map the strip of width τ
  into the strip of width τ/γ with γ > 1 (multiplicative width loss).

## 2. M1: Newton's method in an analytic scale with multiplicative loss

Phase 2 §3(b) states [heuristic] that "an analytic Newton–Kantorovich or Ovsyannikov scheme does not close" because the width is lost by a fixed
factor at each step, and constructor E (E7) concludes that "the analytic scheme diverges" for the same reason. Both are correct for a scheme with
a **fixed** approximate inverse. They are not correct for the true Newton method, which re-inverts DF at every iterate: the error is squared at
each step, which beats any geometric growth of the constants. The limit is then C^∞ (not analytic), which is enough for a convex body.

**Theorem F1 (Newton in a scale with multiplicative loss)** [proved; a routine variant of the classical rapidly convergent scheme].
Let (X_s, ‖·‖_s) and (Y_s, |·|_s), 0 < s ≤ s₀ ≤ 1, be Banach spaces with norm-nonincreasing inclusions X_s ⊂ X_{s′}, Y_s ⊂ Y_{s′} (s′ < s), and
let X₀ be a Banach space with ‖x‖_{X₀} ≤ ‖x‖_s for x ∈ X_s. Let x̄ ∈ X_{s₀}, constants γ₁, γ₂ ≥ 1, k ≥ 1, C₁, C₂, c₀, ϱ > 0, and put
V_s := {x ∈ X_s : ‖x − x̄‖_s ≤ ϱ}. Assume, for every s ∈ (0, s₀]:
- (H1) F maps V_s into Y_{s/γ₂}, is Fréchet differentiable there, and for x ∈ V_s, ‖h‖_s ≤ c₀s with x + h ∈ V_s:
  |F(x + h) − F(x) − DF(x)h|_{s/γ₂} ≤ C₂ s^{−k} ‖h‖_s².
- (H2) for x ∈ V_s there is a linear L(x): Y_s → X_{s/γ₁} with ‖L(x)y‖_{s/γ₁} ≤ C₁s^{−k}|y|_s and DF(x)L(x)y = y for y ∈ Y_s.
Put q := 1/(γ₁γ₂), ε₀ := |F(x̄)|_{s₀/γ₂} and D₀ := C₁γ₂^k s₀^{−k} ε₀. If

  (C1) η₀ := C₂C₁²γ₂^{2k} q^{−4k} s₀^{−3k} ε₀ ≤ 1/2,  (C2) D₀ ≤ min(c₀s₀q, ϱ/2),

then the Newton sequence x_{n+1} = x_n − L(x_n)F(x_n) is defined, x_n ∈ V_{s₀qⁿ}, ‖x_{n+1} − x_n‖_{s₀q^{n+1}} ≤ D₀·2^{1−2ⁿ}, and
|F(x_n)|_{s₀qⁿ/γ₂} ≤ ε₀ q^{3kn} η₀^{2ⁿ−1} → 0. Hence x_n → x_∞ in X₀ with ‖x_∞ − x̄‖_{X₀} ≤ 2D₀. If F extends continuously to the X₀-closure of
⋃_s V_s with values in a space Y₀ with |·|_{Y₀} ≤ |·|_s, then F(x_∞) = 0. If the X_s are spaces of holomorphic functions on strips
{|Im φ| < s} with ‖·‖_s ≥ sup norm, then x_∞ is C^∞ on the real line.

*Proof.* Put s_n = s₀qⁿ and ε_n = |F(x_n)|_{s_n/γ₂}. Suppose x_n ∈ V_{s_n}. Then F(x_n) ∈ Y_{s_n/γ₂}, and since x_n ∈ V_{s_n/γ₂}, (H2) at width s_n/γ₂ gives
Δx_n := −L(x_n)F(x_n) ∈ X_{s_n/(γ₁γ₂)} = X_{s_{n+1}} with ‖Δx_n‖_{s_{n+1}} ≤ C₁(s_n/γ₂)^{−k}ε_n and DF(x_n)Δx_n = −F(x_n).
- *Quadratic step.* If ‖Δx_n‖_{s_{n+1}} ≤ c₀s_{n+1} and x_n, x_{n+1} ∈ V_{s_{n+1}}, then (H1) at width s_{n+1} gives
  ε_{n+1} ≤ C₂s_{n+1}^{−k}‖Δx_n‖² ≤ A Bⁿ ε_n² with A = C₂C₁²γ₂^{2k}q^{−k}s₀^{−3k}, B = q^{−3k}.
  For η_n := AB^{n+1}ε_n this reads η_{n+1} ≤ η_n², so η_n ≤ η₀^{2ⁿ} with η₀ = ABε₀ (this is (C1)), and ε_n = η_n/(AB^{n+1}) ≤ ε₀B^{−n}η₀^{2ⁿ−1}.
- *Size of the corrections.* ‖Δx_n‖_{s_{n+1}} ≤ C₁γ₂^k s₀^{−k}q^{−kn}ε_n ≤ D₀ q^{2kn}η₀^{2ⁿ−1} ≤ D₀2^{1−2ⁿ}. This is ≤ D₀ ≤ c₀s₀q·q^{n}·(q^{(2k−1)n}η₀^{2ⁿ−1}q^{−n}... )
  more simply: D₀q^{2kn}η₀^{2ⁿ−1} ≤ D₀qⁿ ≤ c₀s₀q^{n+1} = c₀s_{n+1}, using k ≥ 1, η₀ ≤ 1 and (C2). So the hypothesis of the quadratic step holds.
- *Staying in the balls.* ‖x_{n+1} − x̄‖_{s_{n+1}} ≤ Σ_{j≤n}‖Δx_j‖_{s_{j+1}} ≤ D₀Σ_j 2^{1−2^j} ≤ 2D₀ ≤ ϱ, by monotonicity of the norms in s.
- *Induction and limit.* Induction on n gives all claims; Σ‖Δx_n‖_{X₀} ≤ 2D₀ < ∞, and |F(x_n)|_{Y₀} ≤ ε_n → 0.
- *Smoothness.* By Cauchy's estimate on the strip of width s_{n+1}, sup_ℝ|∂^mΔx_n| ≤ m! s_{n+1}^{−m}‖Δx_n‖_{s_{n+1}} ≤ m! s₀^{−m}q^{−m(n+1)}D₀q^{2kn}η₀^{2ⁿ−1},
  which is summable in n for every m (super-exponential decay of η₀^{2ⁿ}). ∎

*Remark.* (H2) asks for an **exact** right inverse at every iterate. A fixed approximate inverse A = L(x̄) gives only
‖I − DF(x_n)A‖_{Y_s→Y_{s′}} ≲ ‖x_n − x̄‖/(s − s′), i.e. linear convergence with a geometric loss of width per step, which fails after
finitely many steps; this is the content of phase 2 §3(b), which therefore rules out only the fixed-inverse scheme.

### 2.1 The nonlinear map in the C¹-analytic scale

For 0 < s ≤ s₀ := 0.25 let S_s = {φ : |Im φ| < s} (mod 2π). Let X_s be the real Banach space of functions ρ holomorphic on S_s, real on ℝ,
even and π-periodic (i.e. ρ = Σ_{k even} c_k cos kφ), with ρ, ρ′ continuous and bounded on the closure, normed by ‖ρ‖_s := sup_{S_s}|ρ| + sup_{S_s}|ρ′|.
Let Y_s be the space of bounded holomorphic functions on S_s, real on ℝ, lying in W (R-odd, even, f(0) = 0), with the sup norm, and
X₀ = Y₀ = C(ℝ/πℤ) with the sup norm. For ρ ∈ X_s with ρ > 1 on ℝ and K_ρ convex put F(ρ) := ½(ℓ_{K_ρ} − ℓ_{K_ρ}∘R), with ℓ computed by
Lemma 2 of phase 2: ℓ = E(a) + E(b), a(θ), b(θ) the fixed points of φ ↦ θ ∓ α(φ), α = arccos(1/ρ), E = ρ(1 − ρ⁻²)^{1/2}.

**Lemma F2** [proved; the numerical inputs are those of the verified phase-2 certificate quoted in §1]. Let ρ̄ be the M256 body at δ = 0.08.
There are explicit constants ϱ, c₀ > 0 (e.g. ϱ = c₀ = 10⁻³), γ₂ = 1.2 and M = 2.5 such that for every s ∈ (0, 0.25]:
- (a) F is holomorphic on N_s := {z ∈ X_s^ℂ : ‖z − x‖_s < 2c₀s for some x ∈ V_s}, V_s := {ρ ∈ X_s : ‖ρ − ρ̄‖_s ≤ ϱ}, with values in
  Y_{s/γ₂}^ℂ and |F(z)|_{s/γ₂} ≤ M;
- (b) hence (H1) holds with k = 2 and C₂ = M/(2c₀²);
- (c) F extends continuously (in the sup norm of ρ) to all convex bodies K ⊃ 1.2B, and F(ρ) = 0 iff ℓ_K = ℓ_{R_{π/2}K}.

*Proof.*
1. *Margins at ρ̄.* On S_{0.25}: |ρ̄| ≥ 1.3286, Re(1 − ρ̄⁻²) ≥ 0.4335, |α̅′| ≤ 0.1306, |Ē| ≤ 1.1304 (§1). As α̅ is real on ℝ,
   |Im α̅(x + iy)| ≤ |y|·0.1306.
2. *Perturbation.* Let z = x + w with x ∈ V_s, ‖w‖_s < 2c₀s, so ‖z − ρ̄‖_s ≤ ϱ + 2c₀s ≤ 2·10⁻³ =: κ. On S_s, |z − ρ̄| ≤ κ and |z′ − ρ̄′| ≤ κ.
   Then |z| ≥ 1.32, Re(1 − z⁻²) ≥ 0.43, and since α′ = ρ′/(ρ²(1 − ρ⁻²)^{1/2}) is Lipschitz in (ρ, ρ′) on this region with constant < 5,
   sup_{S_s}|α_z′| ≤ 0.1306 + 5κ < 0.15 =: λ_*. Also |α_z − α_x| ≤ 2|w| (|dα/dρ| = 1/(ρ²(1−ρ⁻²)^{1/2}) ≤ 1/(1.32²·0.65) < 1)
   and |Im α_x(φ)| ≤ |Im φ|·sup|α_x′| ≤ s(0.1306 + 5κ). So sup_{S_s}|Im α_z| ≤ s(0.1406 + 4c₀) ≤ s/6 = s(1 − 1/γ₂).
3. *Fixed points.* For |Im θ| ≤ s/γ₂ the maps φ ↦ θ ∓ α_z(φ) send the closed strip S̄_s into itself (|Im| ≤ s/γ₂ + s/6 = s) and are
   λ_*-contractions. The iterates are holomorphic in (θ, z) and converge uniformly, so the fixed points a_z(θ), b_z(θ) are holomorphic in
   (θ, z) (uniform limits of holomorphic maps); for real z and real θ they are the geometric chord ends (phase 2, Lemma 2).
4. *Bound.* F(z) = ½[E_z(a_z) + E_z(b_z) − (same at θ + π/2)], and |E_z| ≤ 1.1304 + 3κ on S_s, so |F(z)| ≤ 2(1.1304 + 0.006) < 2.5 = M.
   F(z) is R-odd and even by symmetry of z, and F(z)(0) = 0 for z ∈ 𝒢 (constructor E, §1), so F(z) ∈ Y_{s/γ₂}^ℂ. This is (a).
5. *(b).* For real x ∈ V_s and real h with ‖h‖_s ≤ c₀s, g(ζ) := F(x + ζh) is holomorphic for |ζ| < R := 2c₀s/‖h‖_s (≥ 2) with |g| ≤ M,
   so |g(1) − g(0) − g′(0)| ≤ MΣ_{j≥2}R^{−j} = M/(R(R − 1)) ≤ 2M/R² = (M/(2c₀²)) s^{−2}‖h‖_s².
6. *(c).* phase 2, Prop 11 proof: |ℓ_K(θ) − ℓ_L(θ)| ≤ 30 d_H(K, L) for 1.2B ⊂ K, L ⊂ 2B, and d_H ≤ sup|ρ_K − ρ_L|. ∎

### 2.2 The conditional theorem

**Hypothesis (H_F)** (right inverse at bodies near the certified one). There are γ₁ ≥ 1, k ≥ 1 (we may take k ≥ 2) and C₁ such that for every
s ∈ (0, 0.25] and every ρ ∈ 𝒢 ∩ X_s with ‖ρ − ρ̄‖_s ≤ 10⁻⁶⁰, the operator DF(ρ): T𝒢 ∩ X_{s/γ₁} → Y_{s/(γ₁γ₂)} has a right inverse
L(ρ): Y_s → T𝒢 ∩ X_{s/γ₁} with ‖L(ρ)‖ ≤ C₁ s^{−k}. (T𝒢 = {h ∈ X : h(π/4) = 0}.)

**Theorem F3** [conditional on (H_F)]. Assume (H_F) with constants satisfying (C1)–(C2) of Theorem F1 for ε₀ = 2.44·10⁻⁹⁰, s₀ = 0.25,
γ₂ = 1.2, C₂ = M/(2c₀²) = 1.25·10⁶, c₀ = ϱ = 10⁻³ — for instance any C₁ ≤ 10¹⁵, γ₁ ≤ 10, k = 2 (then η₀ ≤ 10⁻²³). Then there is a centrally
symmetric convex body K_∞ (symmetric in both axes, C^∞ boundary) with ℓ_{K_∞} ≡ ℓ_{R_{π/2}K_∞}, sup|ρ_{K_∞} − ρ̄| ≤ 2D₀ < 10⁻⁶⁰,
1.3379B ⊂ K_∞ (so B ⊂ int K_∞), and ρ_{K_∞}(0) − ρ_{K_∞}(π/2) ≥ 0.1599, so K_∞ ≠ R_{π/2}K_∞. This would answer Problem 5 positively
(a counterexample to (BL)).

*Proof.* Lemma F2 gives (H1) with k = 2; (H_F) gives (H2) on the balls V_s of radius ϱ′ = 10⁻⁶⁰ (we apply Theorem F1 with ϱ′ in place of ϱ;
(C2) needs D₀ = C₁γ₂^k s₀^{−k}ε₀ ≤ ϱ′/2, true for C₁ ≤ 10¹⁵: D₀ ≤ 10¹⁵·1.44·16·2.44·10⁻⁹⁰ < 10⁻⁷³). With these numbers
η₀ = C₂C₁²γ₂^{2k}q^{−4k}s₀^{−3k}ε₀ ≤ 1.25·10⁶·10³⁰·2.08·12⁸·4⁶·2.44·10⁻⁹⁰ < 10⁻²³. Theorem F1 gives x_n → x_∞ uniformly with
|F(x_n)| → 0; the iterates are C²-close to ρ̄ (by the smoothness estimate), hence strictly convex bodies, and by Lemma F2(c) F(x_∞) = 0.
Convexity, the inclusion, the symmetries, the constraint ρ(π/4) = √2 and the gap are closed under uniform limits. ∎

*Comparison with the earlier routes.*
- Phase 2's L*₁ needs tame estimates, Hamilton's Nash–Moser theorem and explicit Nash–Moser constants. Constructor E's Theorem E6 needs a tame
  inverse uniform in δ → 0 (Ekeland–Séré). Theorem F3 needs neither smoothing operators nor tame quadratic estimates (Cauchy estimates in the
  Banach space give (H1) for free) nor δ → 0: only a right inverse at one fixed δ, with any finite derivative loss (the factor s^{−k}) and any
  multiplicative loss γ₁. The residual 2.44·10⁻⁹⁰ leaves a margin of more than 20 orders of magnitude for any reasonable constants.
- The price: (H_F) must hold at **every** body of the ball, not only at ρ̄, and in analytic norms on arbitrarily thin strips. Because
  compositions are not norm-continuous (phase 2 §3(a)), (H_F) cannot be deduced from the inverse at ρ̄ by perturbation at frequencies
  ≳ 10⁶⁰; it needs a structural (dynamical) construction of L(ρ) whose bounds depend only on finitely many derivatives of ρ. The iterates
  of the scheme satisfy ‖x_n − ρ̄‖_{C^{15}} ≤ 10⁻³⁰ (from the smoothness estimate), so (H_F) is needed only at bodies that are extremely close
  to ρ̄ in C^{15}; the ball in (H_F) can be replaced by this set.

## 3. M3: finite-dimensional algebraic classes — ellipses

**Proposition F4** [proved; elementary, possibly known]. If E₁, E₂ are ellipses (discs allowed) containing B in their interiors and
ℓ_{E₁}(θ) = ℓ_{E₂}(θ) for all θ in an open interval, then E₁ = E₂.

*Proof.* Write E = {x : (x − c)ᵀA(x − c) ≤ 1}, A positive definite. On L_θ, x = u + tv solves t²q + 2t vᵀA(u − c) + (u − c)ᵀA(u − c) − 1 = 0
with q(θ) := vᵀAv. By the identity (vᵀAv)(wᵀAw) − (vᵀAw)² = det A·(v∧w)² and v∧(u − c) = 1 − ⟨u, c⟩ =: p(θ),
  ℓ_E² = 4(q − D p²)/q²,  D = det A.
Here q = α e^{2iθ} + β + ᾱe^{−2iθ} has only harmonics 0, ±2 and p only 0, ±1. Equality of the chord functions on an interval is the identity
of trigonometric polynomials q₁q₂² − D₁p₁²q₂² = q₁²q₂ − D₂p₂²q₁², which then holds for all complex θ.
1. Suppose A₁ is not a multiple of I. Then q₁ = λ₁ sin²(θ − θ₀) + λ₂cos²(θ − θ₀) (λ₁ ≠ λ₂) has exactly two zeros w₁ ≠ w₂ in w = e^{2iθ},
   i.e. four zeros θ_j, θ_j + π (mod 2π). At a zero of q₁ the identity gives D₁p₁²q₂² = 0. Since p₁(θ) + p₁(θ + π) = 2, p₁ cannot vanish at both
   θ_j and θ_j + π, so q₂ vanishes at one of them, hence (q₂ is π-periodic) at both. So wq₂(w) = α₂w² + β₂w + ᾱ₂ vanishes at w₁, w₂; it is not
   linear (else q₂ ≡ β₂ has no zeros), so q₂ = κq₁ with κ > 0, i.e. A₂ = κA₁ and D₂ = κ²D₁. Substituting and dividing by κq₁²:
   (κ − 1)q₁ = κD₁(p₁² − p₂²) = κD₁⟨u, c₂ − c₁⟩(2 − ⟨u, c₁ + c₂⟩). The left side has no harmonic ±1; on the right the harmonic ±1 part is
   2κD₁⟨u, c₂ − c₁⟩. Hence c₁ = c₂, then the right side vanishes, so κ = 1 and E₁ = E₂.
2. If A₁ = λI, then at the four zeros of q₂ (if A₂ ≠ μI) the identity gives D₂p₂²q₁² = 0, i.e. p₂ = 0 at both θ_j and θ_j + π, impossible.
   So A₂ = μI, and the identity reduces to μ − λ = λμ(p₁² − p₂²); the harmonic ±1 part forces c₁ = c₂ and then μ = λ. ∎

*Scope.* This removes the last finite-dimensional "conic" candidate left open by constructor A's Thm C(d) (which only showed that two distinct
ellipses with equal ℓ would meet in exactly 4 points and be Poncelet-4). It says nothing about the near-disc problem.

## 4. Failures and corrections so far

- [failed] Using the tiny residual alone (one Newton step, or a fixed approximate inverse L(ρ̄)): the error contracts only linearly while the
  width shrinks geometrically, so the scheme stops after finitely many steps (Remark after F1). The residual helps only with the nonlinear part.
- [failed] Descent/minimisation: an interior minimiser of ‖F‖²_{L²} over an H^s-ball in 𝒢 would be an exact solution (the annihilator of the
  range is trivial in L², constructor E Prop E5), but interiority cannot be forced: the expected solution set is infinite-dimensional (unknowns
  are functions on [0, π/2], targets functions on [0, π/4]) and meets every sphere around ρ̄. Same conclusion as constructor E §4.
- [failed] "Soft" constructions with T_ℓ⁴ = id on an annulus (which would give a whole family of invariant graphs): to leading order
  T_ℓ² is the time-1 map of H = ελ − ε³/3 (phase 2 §4b), whose ε³ twist excludes T_ℓ⁴ = id near √2B.
- Correction: phase 2 §3(b) ("an analytic Newton–Kantorovich scheme does not close") and constructor E's E7 ("the analytic scheme diverges"
  because the width loss is multiplicative) hold only for fixed approximate inverses; see Theorem F1.

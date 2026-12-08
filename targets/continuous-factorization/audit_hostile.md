# Hostile audit — continuous-factorization (P131-Q2 / N215), constructor A

Auditor role: hostile referee (targets/ROLES.md). Version audited: `constructor_A.md` as of 2026-12-08 17:37 (file
mtime), with `NOTE.md` (17:36) and `code_A/checks.py`, `code_A/checks_output.txt`. Scratch code:
`code_hostile/`. Status: IN PROGRESS (saved incrementally).

## Verdict table
| item | verdict |
|---|---|
| §1.1 chaos preliminaries, product rule | VALID |
| Lemma 1 (replica functionals, Gaussian identity) | VALID |
| Lemma 2 (shear) | VALID |
| Lemma 3 ((A) in Khasminskii and open L² region) | VALID |
| Lemma 4 (uniform exponential moments) | VALID |
| Lemma 5, Cor. 5′ | VALID |
| **Prop. 6** | **VALID** |
| Prop. 7 (drift continuity) | VALID |
| **Theorem 1** | **VALID** |
| **Theorem 2** | **VALID** |
| Corollary (L² truncations) | VALID |
| **Prop. 8** | **VALID WITH FIXES** (add β ≠ 0) |
| Novelty claim in constructor_A.md §6.1 and NOTE.md §3 | **INCORRECT AS WRITTEN** (prior continuum result missed; see §N) |
| Overall (mathematics) | (see end) |
| Scope | (see end) |
| Novelty | (see end) |

## A. Line-by-line check

### A.0 Model and definitions (NOTE §2.1, constructor §1.2)
- Covariance: ⟨ξ(r,x)ξ(r′,x′)⟩ = δ(r−r′)∫φ(x−w)φ(x′−w)dw = δ(r−r′)R(x−x′), R = φ∗φ̌ even, 0 ≤ R ≤ R(0) = ‖φ‖₂²
  (Cauchy–Schwarz), supp R ⊂ B̄(0,ρ), ‖R‖₁ = (∫φ)². Correct.
- Feynman–Kac remark: η_B(r,w) = 1_{(s,t)}(r)φ(B_r−w), ‖η_B‖² = (t−s)R(0); Wick exponential has kernels
  βⁿη_B^{⊗n}1_{Δ_n} (because I_n(η^{⊗n}) = n! I_n(η^{⊗n}1_{Δ_n}) for the symmetric η^{⊗n}); averaging over the bridge
  gives f_n. Correct. Annealed point-to-point function = p_{t−s}(y−x) exactly (white in time). Correct.
- Consistency Z^T_{x,s} = ∫Z^{y,T}_{x,s}dy: integrating p_{T−s}(y−x)f_n^{x,s;y,T} in y = z_{n+1} kills the last factor and
  gives g_n. Correct. Drifted forward limit = lim_T ∫Z^{y,T}_{x,s} e^{v·(y−x)−|v|²(T−s)/2} dy (since
  p_T(z)e^{v·z−|v|²T/2} = p_T(z−Tv)): the tilted objects are the natural tilted point-to-line functions.
- Isometry for simplex-supported kernels: n!⟨f̃,g̃⟩ = (1/n!)Σ_σ⟨f∘σ,g∘σ⟩ = ⟨f,g⟩. Correct.
- Product rule for disjoint windows: in the product formula all contractions of f̃, g̃ integrate over a common
  (time, space) variable whose time must lie in two disjoint intervals, so they vanish; I_{k+m}(f̃⊗g̃) = I_{k+m}(f⊗g).
  Kernels g_k⊗h_m with different k (same n) have disjoint supports on Δ_n. Correct.
- Convergence of the point-to-point series for every β: by Lemma 1(ii) with G = Δ_n,
  ‖f_n‖² ≤ (4πt)^{d/2}R(0)ⁿ|Δ_n(0,t)|p_{2t}(0) = (tR(0))ⁿ/n!. Correct.
**Verdict §1.1–1.2: VALID.**

### A.1 Lemma 1
- (1.1): ∫φ(z−w)φ(z′−w)dw = R(z−z′). Tonelli is legitimate (φ ≥ 0).
- (i): z_j = B_{r_j}+r_j a under the drifted chain, so z_j−z′_j = X_{r_j}+r_j(a−b), X = B−B′ ~ BM(2I). Correct.
  Backward: z_j = y−a(t−r_j)−B̃_{t−r_j}; the sign of the drift difference is irrelevant (R even, X symmetric).
- (ii): identity p_r(e)p_r(e′) = p_{r/2}((e+e′)/2)p_{2r}(e−e′) re-derived (exponents: |e+e′|²+|e−e′|² = 2|e|²+2|e′|²;
  prefactors (πr)^{−d/2}(4πr)^{−d/2} = (2πr)^{−d}). Map (z,z′) ↦ (u,v) has |det| = 1 per coordinate. u-chain
  integrates (Chapman–Kolmogorov) to p_{t/2}(y); p_{t/2}(y)/p_t(y)² = (2πt)^d(πt)^{−d/2} = (4πt)^{d/2}, the Gaussian
  factors in y cancel exactly. So ‖f_n1_G‖² is y-independent. Correct.
- Summation: Σβ^{2n}∫_{Δ_n}ΠF(r_j)dr = exp(β²∫F) pathwise for F ≥ 0, then Tonelli. Correct;
  ⟨(Z^{T,(a)})²⟩ = E_0e^{β²I(0,T)} is a-independent, ⟨Z^{T,(a)}Z^T⟩ = E_0exp(β²∫_0^T R(X_r+ra)dr). Correct.
**Verdict: VALID.**

### A.2 Lemma 2 (shear) — what the shear does to white-in-time noise
- S_u(r,w) = (r,w+ru) preserves Lebesgue measure on ℝ×ℝ^d (a translation in w for each r), so U_u f = f∘S_u is
  unitary and W^u(f) := W(U_u f) is isonormal. Pointwise, W^u(r,w) = W(r,w−ru); the smoothed field becomes
  ξ^u(r,x) = ξ(r,x−ru), with covariance δ(r−r′)R(x−x′−(r−r′)u) = δ(r−r′)R(x−x′): the delta in time is exactly
  what makes the mollified field shear invariant (for a covariance C(r−r′,x−x′) with time correlations the sheared
  covariance is C(r,x−ru) ≠ C — NOTE §2.2 is right).
- (2.1) I_n^{W^u}(f) = I_n^W(U_u^{⊗n}f): Hermite identity for f = e^{⊗n}, then polarization/density; U_u^{⊗n} acts
  only on space coordinates, hence preserves simplex supports and commutes with symmetrization. Correct.
- (a) bridge identity re-derived: with z_j = z̃_j + r_j v, Σ|Δz_j|²/Δr_j = Σ|Δz̃_j|²/Δr_j + 2v·(z̃_{n+1}−z̃_0) + t|v|²
  and z̃_0 = z̃_{n+1} = 0, so π^{0;y}(z) = π^{0;0}(z−rv) and f_n^{0,0;y,t}(r,w) = f_n^{0,0;0,t}(r,w−rv)
  = (U_{−v}^{⊗n}f_n^{0,0;0,t})(r,w). Correct.
- (b) g_n(r,w−rv) = ∫Πp(Δz)Πφ(z_j−w_j+r_jv)dz; z_j = z̃_j − r_jv turns p(Δz) into p^{(v)}(Δz̃). Correct.
- (c) same substitution with z̃_{n+1} = 0 + tv = y: the backward chain from y with drift v sits at y−(t−r)v = rv,
  exactly where the bridge 0→y sits. Drifted kernels match. Correct.
- Joint law: all three objects are evaluated on the same W^{−v}, which has the law of W; hence
  δ̃^{y,t}_{0,0} =_d δ^{0,t}_{0,0} (and jointly with the truncated versions). Correct. Space-time translation
  invariance of W gives the reduction to (x,s) = (0,0) jointly. Correct.
- Numerical: the constructor's check (2) (log-form bridge identity, error 7.7e−16) is consistent with my derivation.
**Verdict: VALID** (the shear invariance itself is known: Comets–Cosco survey arXiv:1805.10899, eq. (4.1.5),
Poisson case; used for the white-in-time Gaussian model in Cosco–Nakajima–Nakashima SPA 2022, eq. (4.16)).

### A.3 Lemma 3
- (i) Markov property at r_1 gives a_k ≤ K a_{k−1}. g(z) = ∫_0^∞p_{2r}(z)dr = Γ(d/2−1)|z|^{2−d}/(4π^{d/2}) re-derived
  (substitution s = |z|²/4r). sup_x∫_{B_ρ(x)}g = ∫_{B_ρ}g (bathtub/rearrangement, g symmetric decreasing)
  = [Γ(d/2−1)/(4π^{d/2})]·[2π^{d/2}/Γ(d/2)]·ρ²/2 = ρ²/(2(d−2)). So K ≤ R(0)ρ²/(2(d−2)). Correct.
  (Example: d=3, φ = 1_{B(0,1/2)}: R(s) = (π/12)(2+s)(1−s)², ∫_0^1 sR = π/60 = K ✓, bound π/12 ✓.)
- (ii) e^{γI} ≥ γ^kI^k/k! gives a_k ≤ M_γγ^{−k}; M_γ < ∞ by Lemma 4. Correct.
- (iii) Σ p^kβ^{2k}a_k ≤ M/(1−pϱ). Correct.
**Verdict: VALID.**

### A.4 Lemma 4
- δ exists (P_0(|X_δ| > 2ρ) → 0, e^{γR(0)δ} → 1 as δ → 0).
- (a) strong Markov at the hitting time of B̄_ρ (R vanishes outside B̄_ρ), monotonicity Φ_{N′} ≤ Φ_N, Φ ≥ 1:
  S_N = sup_{|y|≤ρ}Φ_N(y). Correct.
- (b) I(0,N) ≤ R(0)δ + I(δ,N+δ); for |y| ≤ ρ, |z| ≤ 3ρ: (2z·y−|y|²)/(4δ) ≤ 5ρ²/(4δ) ≤ 3ρ²/(2δ) (the stated
  constant is valid, slightly lossy); ∫p_{2δ}Φ_N = E_0e^{γI(δ,N+δ)} ≤ Φ(0); far part ≤ S_N/2. S_N < ∞ a priori, so
  S_N ≤ 2e^{…}Φ(0); monotone convergence N → ∞. Correct.
**Verdict: VALID** (uses compact support of R in (a); fine for model (W)).

### A.5 Lemma 5 and Corollary 5′
- {r_k ≥ T} ⊂ ∪_l{r_l − r_{l−1} ≥ T/k}; inner variables ≤ a_{k−l} (Markov), the long gap
  ≤ sup_y∫_{T/k}^∞E_yR(X_u)du ≤ ‖R‖₁(4π)^{−d/2}·(2/(d−2))(T/k)^{1−d/2} = c_1(T/k)^{1−d/2}, outer ≤ a_{l−1}.
  Summing k terms gives c_1k^{d/2}T^{1−d/2}max_l a_{l−1}a_{k−l}. Correct. Under (A): β^{2k}a_{l−1}a_{k−l} ≤ β²M²ϱ^{k−1}.
- Cor. 5′: Z^∞−Z^{s+T} has kernels g_n1{r_n > s+T} (finite-T kernels are restrictions of the T = ∞ kernels);
  drift cancels in the norm (Lemma 1(i) with a = b). Backward by time reversal. Correct.
**Verdict: VALID.**

### A.6 Proposition 6 (zero displacement) — checked in full
- Kernel decomposition: E_k = {r_k < τ, r_{k+1} > t−τ} are disjoint (if k < k′, r_{k′} ≥ r_{k+1} > t−τ > τ);
  G_n = Δ_n∖∪E_k = {∃j: τ ≤ r_j ≤ t−τ}; F_n is supported on ∪E_k and on E_k equals g_k⊗h_{n−k} = ∫Λ_kΦ dz
  (the backward chain Π_{j=k+1}^n p(z_{j+1}−z_j) is Π_{j=k+2}^{n+1}p(Δz_j)). Hence
  ⟨(A−P_τ)²⟩ = Σ_1 + Σ_2 exactly. Correct.
- Σ₁: Lemma 1(ii) with y = 0; a longest gap has Δr_i ≥ t/(n+1), and (4πt)^{d/2}p_{2Δr_i} ≤ (t/Δr_i)^{d/2} ≤ (n+1)^{d/2}.
  If r ∈ G_n and the middle point r_j is left of the long gap then r_{i−1} ≥ τ, if right then t−r_i ≥ τ. After
  bounding the long-gap factor by its sup the v-integral splits into a forward chain from v_0 = 0 and a backward chain
  from v_{n+1} = 0 (p even); enlarging the time domain to a product of two free simplices is allowed (integrand ≥ 0,
  the map is measure preserving). This gives L_{i−1}(τ)a_{n−i+1} + a_{i−1}L_{n−i+1}(τ) with the right index ranges
  (the i = 1 left case and i = n+1 right case are empty). The (A)-bookkeeping and C_G are correct.
- Σ₂: symmetrization (D−1)(D′−1) ≤ ½(D−1)² + ½(D′−1)² with the nonnegative weight ΛΛ′ΠR and z ↔ z′ symmetry:
  correct. On E_k, Δ ∈ (t−2τ, t] ⊂ [t/2, t] (τ ≤ t/4); |D−1| ≤ ((t/Δ)^{d/2}−1) + |ζ|²/(2Δ) (write
  D−1 = ((t/Δ)^{d/2}−1)e^{−u} + (e^{−u}−1)); (1−x)^{−d/2}−1 ≤ d2^{d/2}x for x ≤ ½; so
  |D−1| ≤ c_2τ/t + |ζ|²/t and |D−1|² ≤ 2c_2²(τ/t)² + 16(|z_k|⁴+|z_{k+1}|⁴)/t². The weight-free sum equals
  Σ_{k,m}β^{2k+2m}‖g_k^τ‖²‖h_m^τ‖² ≤ 𝔪². With weight |z_k|⁴: only the forward chain is affected; in (u,v)
  variables the u-chain is a free Gaussian chain with u_k ~ N(0, (r_k/2)I), E|u_k|⁴ = d(d+2)r_k²/4; on {R(v_k) > 0},
  |z_k| ≤ |u_k|+ρ/2, (a+b)⁴ ≤ 8(a⁴+b⁴). The total 𝔪²t^{−2}[2c_2²τ² + 64d(d+2)τ² + 16ρ⁴] ≤ C_E(τ/t)² (τ ≥ 1) is
  arithmetically correct.
- Limits: Cauchy–Schwarz with Cor. 5′ gives 2(𝔪C_A)^{1/2}τ^{(2−d)/4}. No independence of Z^∞ and Z_{−∞} is
  needed, and none is used.
- L² vs L¹: the L² bound is only claimed for A − P_τ (the truncated product is in L² because its factors are
  independent); δ itself is only controlled in L¹ (Z^∞Z_{−∞} is a product of dependent L² variables). This matches
  HKLN's L¹ formulation. Correct.
- Choice τ = t^{4/(d+2)}: it balances all three error terms: τ^{1−d/2} = (τ/t)² = t^{−2(d−2)/(d+2)} and
  τ^{(2−d)/4} = τ/t = t^{−(d−2)/(d+2)}; constraints τ ≥ 1 (t ≥ 1) and τ ≤ t/4 ⇔ t ≥ 4^{(d+2)/(d−2)} = t_0. It is the
  optimal choice *for these bounds* (the bounds themselves are not sharp; see §B).
**Verdict: VALID.**

### A.7 Proposition 7 (drift continuity)
- T = |a|^{−2/(d−1)} ≥ 1; tail terms 2C_A^{1/2}T^{(2−d)/4} = 2C_A^{1/2}|a|^{(d−2)/(2(d−1))}. Correct.
- ⟨(Z^{T,(a)}−Z^T)²⟩ = 2E_0F_T − 2E_0F_T(X+a·) (Lemma 1). Girsanov for X = √2B̃: density
  exp(½a·X_T − ¼|a|²T). Correct. Hölder with p_0 = (1+ϱ)/(2ϱ) ≥ 1, p_0′ = (1+ϱ)/(1−ϱ); Lemma 3(iii) with
  p_0ϱ = (1+ϱ)/2 < 1 gives ‖F_T‖_{p_0} ≤ (2M/(1−ϱ))^{1/p_0}. Y = ½a·X_T ~ N(0, |a|²T/2); σ = 2^{−1/2}|a|^{(d−2)/(d−1)} ≤ 1;
  |e^u−1| ≤ |u|(1+e^u); Hölder ‖·‖_m ≤ ‖·‖_{2m}‖·‖_{2m}; ‖M_T‖_{2m} = e^{(2m−1)σ²/2}. All correct; the constant
  2^{1/4}(…)^{1/2} is correct. Backward case: identical (Lemma 1(i) backward).
**Verdict: VALID** (exponent not sharp; first-order and Monte Carlo evidence in §7 of constructor_A.md and in my §B
point to ‖Z^{∞,(a)}−Z^∞‖₂ ≍ |a|^{(d−2)/2} at small β, d = 3).

### A.8 Theorem 1
Translation invariance (joint), Lemma 2 (joint law of the triple under W^{−v}), Prop. 6. Holds for *all* y, uniformly,
because the law of δ̃^{y,t}_{x,s} does not depend on y at all. No hidden quantifier issue: C_F depends only on
(d, ρ, R(0), ‖R‖₁, β, M, ϱ). **Verdict: VALID.**

### A.9 Theorem 2
AB − A′B′ = (A−A′)B + A′(B−B′); L¹ ≤ ‖A−A′‖₂‖B‖₂ + ‖A′‖₂‖B−B′‖₂ ≤ 2𝔪^{1/2}C_D|v|^{(d−2)/(2(d−1))} (|v| ≤ 1).
For |y−x| ≤ (t−s)^σ: |v| ≤ (t−s)^{σ−1}, so the rate θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/(2(d−1))} is correct
(d = 3: min{1/5, (1−σ)/4}). The HKLN form "lim (t−s)^θ sup⟨|δ|⟩ = 0" follows for every θ < θ(σ). The sub-ballistic
statement lim_{ε→0}limsup sup_{|x−y|≤ε(t−s)}⟨|δ|⟩ = 0 follows (bound C_F(t−s)^{−(d−2)/(d+2)} + Cε^{(d−2)/(2(d−1))}),
and so does sup_{|y−x|≤ε_{t−s}(t−s)}⟨|δ|⟩ → 0 for every ε_{t−s} → 0, i.e. HKLN remark 1 in model (W).
**Verdict: VALID.**

### A.10 Corollary (L² form for truncations)
Lemma 2 with finite T, S (shear does not touch the time indicators) + Prop. 6's L² bound. **Verdict: VALID.**

### A.11 Proposition 8 (ballistic rays)
- Convergence to c_∞(v): truncations at τ = (t−s)/3 make the pairs independent with τ-dependent laws; realizing them
  on two independent copies of the noise and removing the truncations costs ≤ 8(𝔪C_A)^{1/2}τ^{(2−d)/4}. Correct.
- Positivity: c_∞ = 0 ⇒ (Fubini, means 1) B̂ = B̂′ a.s. and Â = Â′ a.s. (pick b ≠ 0; P(B̂ ≠ 0) > 0 as ⟨B̂⟩ = 1).
  Fourier: R̂ = |φ̂|² ∈ L¹; E_0exp(iΣk_j·X_{r_j}) = exp(−Σ|K_l|²Δr_l). The interchange is legitimate in two steps
  (for fixed r, Fubini in (k, ω) since ∫ΠR̂ < ∞; then the (k,r)-integrand is dominated by the v = 0 integrand,
  whose integral is (2π)^{dn}J_n(0) < ∞ by Tonelli). A three-fold Fubini in (k, r, ω) would NOT be justified (the
  r-domain is infinite), but the proof does not need it. J_n(v) ≤ J_n(0); J_1(v) = (2π)^{−d}∫R̂|k|²/(|k|⁴+(k·v)²)
  (imaginary part odd in k) < J_1(0) since R̂ ≠ 0 on a set of positive measure and k·v ≠ 0 a.e. Correct.
- **Gap (trivial):** the conclusion ⟨(Â−Â′)²⟩ ≥ 2β²(J_1(0)−J_1(v)) > 0 needs **β ≠ 0**; at β = 0 everything is 1 and
  c_∞(v) = 0, while (A) holds at β = 0. Fix: add "β ≠ 0" to the hypotheses of Prop. 8 (and of item N in NOTE).
**Verdict: VALID WITH FIXES** (fix fully specified above).

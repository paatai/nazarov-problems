Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 2): continuations of the uniqueness theorem for global solutions (files A2, A3, A4, A5)

Written 21–22 December 2026, Pacific time. Read for this work: the common rules file, `blind_statements_A.md`, `blind_statements_A2.md`, `blind_statements_A3.md`, `blind_statements_A4.md`, `blind_statements_A5.md` and my own `blind_reconstruction_A.md` ("report A"). No other file of the target folder was opened. Disclosures: last section.

## 0. Verdicts

*First complete version for A3 and A2; the parts A4 and A5 are being written. The table will be updated.*

| Claim | Verdict | Where |
|---|---|---|
| A3, Theorem A (p*(β) ≥ 1+2/d under uniform integrability; > for 0 < β < β_c) | **VALID** | Section 2 |
| A3, Theorem B (W1), (W2), (W3) for 0 ≤ β < β_c | **VALID** | Section 3 |
| A3, Theorem C ((0)–(vii) for 0 ≤ β < β_c) | **VALID** | Section 4 (with a proof of the implication (W1)–(W3) ⇒ (0)–(vii)) |
| A2, Theorem (0)–(vii), β² < β²_{L²} | **VALID** | Section 4.5 |
| A4 (semidiscrete lattice model) | open (in progress) | – |
| A5 (Poissonian forcing) | open (in progress) | – |

## 1. Conventions and local estimates (Gaussian model of files A2, A3)

Notation of report A: ⟨z⟩ = 1+|z|; for a random path X (values in ℝ^d∪{†}, adapted auxiliary randomness Ê independent of W), Φ_β(X) = exp(βW(g_X)−½β²‖g_X‖²), F_β[X] = Ê[Φ_β(X)]; I(X,X') = ∫R(X_r−X'_r)dr, H(X,X') = ∫|R|(X_r−X'_r)dr; X^J is X with † on the time set J ("the noise in J is removed"). T_ρ is the Mehler operator; T_ρF_{β'}[X] = F_{ρβ'}[X]. In files A2, A3 φ ≥ 0, so R ≥ 0, H = I. If φ = 0 a.e. or β = 0 all claims are claims on the heat equation; let φ ≠ 0. R is continuous, R(0) > 0. B(x,ρ) are balls. C, c are constants that may change; what they depend on is indicated.

**Shear and translation invariance.** For a ∈ ℝ^d the image of W under (r,w) ↦ (r,w+a(r−s₀)) has the law of W and maps bridges to bridges. So the field (𝒵^{w+a(t−s₀),t}_{x+a(s−s₀),s})_{x,s,w,t} has the law of (𝒵^{w,t}_{x,s}). In particular the law of 𝒵^{w,t}_{x,s} depends on t−s only, and drifts can be removed.

**Lemma 1.1 (local estimates; every β ≥ 0).** The kernel has a version that is continuous and positive on {s < t}. Let 0 < T₀ < T₁ < ∞, q < ∞. There are C, c > 0 (depending on β, q, T₀, T₁, d, φ) such that for all x₀, w₀, s₀, the suprema being over x ∈ B(x₀,1), w ∈ B(w₀,1), s, t ∈ [s₀,s₀+T₁], t−s ≥ T₀,
  (1.1) ‖sup Z^{w,t}_{x,s}‖_q ≤ C e^{−c|x₀−w₀|²}, ‖sup 1/Z^{w,t}_{x,s}‖_q ≤ Ce^{C|x₀−w₀|²}.
The same holds, with the same constants, if the noise is removed on an arbitrary Borel set of times.
*Proof.* Now H ≤ R(0)T₁. So E𝒵^q ≤ exp(½q(q−1)β²R(0)T₁) and, by Jensen's inequality, E𝒵^{−q} ≤ E Ê Φ_β(X)^{−q} ≤ exp(½q(q+1)β²R(0)T₁). In the proof of Lemma 3.4(ii) of report A replace Lemma 2.1 there by e^{κH} ≤ e^{κR(0)T₁}: for every q, ‖𝒵(z)−𝒵(z')‖_q ≤ C(⟨w−x⟩δ₀)^{1/4}, δ₀ the sum of the increments of the four parameters. With ‖1/F−1/F'‖_q ≤ ‖1/F‖_{3q}‖1/F'‖_{3q}‖F−F'‖_{3q} the same holds for 1/𝒵. Kolmogorov's criterion gives the continuous version, its positivity (the product of the versions of 𝒵 and 1/𝒵 is 1) and ‖sup𝒵^{±1}‖_q ≤ C⟨x₀−w₀⟩. Multiply by the supremum of p_{t−s}(w−x)^{±1}. ∎

**Semigroup.** Z^{w,t}_{x,s} = ∫Z^{z,r}_{x,s}Z^{w,t}_{z,r}dz a.s. for fixed parameters (report A, Section 5). For s < t and a finite measure ν put Z_{s,t}(ν;D) := ∫ν(dx)∫_DZ^{w,t}_{x,s}dw, Z_{s,t}(ν) := Z_{s,t}(ν;ℝ^d), Z_t(ν) := Z_{0,t}(ν), Z_t := Z_t(δ₀) = Z_t(β). 𝓕_t is the (completed, right-continuous) σ-algebra of the noise on [0,t]. For every probability measure ν, t ↦ Z_t(ν;f) is continuous on (0,∞) for bounded continuous f (by (1.1), sup_{t∈[T₀,T₁]}sup_{x∈B(x₀,1)}Z_t(δ_x) has a mean bounded in x₀, and the kernel has Gaussian tails), and Z_t(ν) → 1 as t → 0 (Doob's inequality for Z_t(δ_x) and dominated convergence); so Z_t(ν) is a continuous martingale with mean 1. The noise after a stopping time τ is independent of 𝓕_τ; so Z_{τ+s}(ν) = Z_{τ,τ+s}(Z_τ(ν;·)) (strong Markov property).

## 2. Theorem A of file A3

Let β > 0 be such that (Z_T)_{T≥0} is uniformly integrable (UI). By de la Vallée-Poussin there is a convex increasing G with G(u)/u → ∞ and sup_TE G(Z_T) < ∞. By Jensen's inequality E G(Z_t(ν)) ≤ sup_TE G(Z_T) for all probability measures ν and all t; so {Z_t(ν)}_{t,ν} is UI, Z_t(ν) → Z_∞(ν) a.s. and in L¹, Z_t(ν) = E[Z_∞(ν)|𝓕_t]. The event {Z_∞(ν) = 0} coincides up to null sets with {Z_{k,∞}(w) = 0 for a.e. w}, k ∈ ℕ, so it is a tail event; as E Z_∞(ν) = 1,

  (2.1) Z_∞(ν) > 0 a.s. for every ν.

Let λ_x be the uniform distribution on B(x,1), and M(ν) := sup_xν(B(x,1)).

**Step 1 (spread measures are stable).** δ(κ) := sup{P(sup_tZ_t(ν) ≥ 2) : ν a probability measure, M(ν) ≤ κ} → 0 as κ → 0.
*Proof.* ‖Z_∞(ν)−Z_T(ν)‖₁ ≤ ‖Z_∞−Z_T‖₁ =: e_T → 0. For fixed T, E(Z_T(ν)−1)² = ∫∫h_T(x−y)ν(dx)ν(dy), h_T(z) = E exp(β²∫₀^TR(z+√2B_r)dr)−1; h_T is bounded and h_T(z) → 0 as |z| → ∞. So this is ≤ C_{T,ϱ}M(ν)+sup_{|z|>ϱ}h_T(z). Letting κ → 0, ϱ → ∞, T → ∞ we get sup_{M(ν)≤κ}‖Z_∞(ν)−1‖₁ → 0, and by Doob's inequality P(sup_t|Z_t(ν)−1| ≥ 1) ≤ ‖Z_∞(ν)−1‖₁. ∎

**Step 2 (localized passages).** Let Z^*_t := Z_t(λ₀), τ_j := inf{t : Z^*_t ≥ 2^j}, μ_j := 2^{−j}Z_{τ_j}(λ₀;·) on {τ_j < ∞}. Fix κ₀ with δ(κ₀) ≤ 2^{−3} and let ℓ_j := P(τ_j < ∞, M(μ_j) > κ₀). *If p*(β) < p' < 3, then ℓ_j > 2^{−jp'} for infinitely many j.*
*Proof.* First, sup_tE Z_t(λ₀)^p < ∞ implies sup_tE Z_t^p < ∞: cover ℝ^d by unit balls B(x_k,1), Σ_k over a lattice; Z_{1+t} ≤ CΣ_k(sup_{w∈B(x_k,1)}Z^{w,1}_{0,0})Z_{1,1+t}(λ_{x_k}), the two factors are independent, and Σ_k‖sup…‖_p < ∞ by (1.1); use Minkowski's inequality. By the strong Markov property at τ_j and Step 1, P(τ_{j+1} < ∞) ≤ ℓ_j+2^{−3}P(τ_j < ∞). If ℓ_j ≤ 2^{−jp'} for all large j, then P(τ_j < ∞) ≤ C2^{−jp'}, so E sup_t(Z^*_t)^p < ∞ for p < p', hence p*(β) ≥ p', a contradiction. ∎

**Step 3 (fast amplification).** *Let p*(β) < p < 3. There are U > 1 and S₁ < ∞ such that for every m ∈ ℕ there are an event E_m with P(E_m) ≥ U^{−pm}, and on E_m a stopping time t_m ≤ mS₁ and an 𝓕_{t_m}-measurable point w_m with Z_{t_m}(λ₀;dw) ≥ U^mλ_{w_m}(dw).*
*Proof.* Let p*(β) < p' < p. Put γ(w₀) := |B(0,1)|·inf{Z^{w,1}_{x,0} : x, w ∈ B(w₀,1)} > 0; its law does not depend on w₀; choose γ₀ > 0 with P(γ ≥ γ₀) ≥ ½. Then for every measure ν on B(w₀,1), Z_{0,1}(ν;dw) ≥ γ(w₀)ν(B(w₀,1))λ_{w₀}(dw). By Step 2 choose j with ℓ_j ≥ 2^{−jp'}, U := γ₀κ₀2^j > 1 and 2^{j(p−p')} ≥ 4(γ₀κ₀)^{−p}; choose S₀ with P(τ_j ≤ S₀, M(μ_j) > κ₀) ≥ ½ℓ_j. On this event let w₁ be an 𝓕_{τ_j}-measurable point with μ_j(B(w₁,1)) > κ₀. Require in addition that the γ-variable of the noise on [τ_j,τ_j+1] at w₁ is ≥ γ₀. The resulting event E₁ has probability ≥ ¼ℓ_j ≥ ¼2^{j(p−p')}2^{−jp} ≥ (γ₀κ₀2^j)^{−p} = U^{−p}, and on E₁, with t₁ := τ_j+1 ≤ S₁ := S₀+1, Z_{t₁}(λ₀;dw) ≥ γ₀κ₀2^jλ_{w₁}(dw). Restart at t₁ from λ_{w₁} (the kernel is positive, so Z_{t₁,t}(·) is monotone in the measure) and iterate. ∎

**Step 4 (the spine).** Let P̃ be the law of (W,X), X a Brownian motion from 0 and W = W⁰+β∫φ(X_r−w)drdw with W⁰ a white noise independent of X. By the Cameron–Martin formula, for functionals of (W,X) on [0,T],
  (2.2) Ẽ[G(W,X)] = E Ê[Φ_{[0,T]}(X)G(W,X)].
So the W-marginal of P̃ has the density Z_T on 𝓕_T, and by UI the density Z_∞ on 𝓕_∞. Hence

  (2.3) P̃(Z_∞ > A) = E[Z_∞;Z_∞ > A] → 0 as A → ∞.

The same definition with X_s = x started at time s is denoted P̃_{x,s}; by (2.2) for a stopping time t and an 𝓕_t-measurable ball D, for an event E ∈ 𝓕_t of the noise after s: ∫ν(dx)P̃_{x,s}(E, X_t ∈ D) = E[Z_{s,t}(ν;D);E]. As φ ≥ 0, β ≥ 0, partition functions are larger in the environment W than in W⁰:
  (2.4) Z^{w,t}_{x,s}(W) = ∫…exp(β²∫_s^tR(Y_r−X_r)dr) ≥ Z^{w,t}_{x,s}(W⁰).

**Step 5 (p*(β) ≥ 1+2/d).** Suppose p*(β) < 1+2/d. Fix p with p*(β) < p < 1+2/d, take U, S₁ from Step 3, let m ∈ ℕ be large, u := U^m, S := ⌈mS₁⌉+2 ≤ C log u. Let s_j := jS, y_j := X_{s_j}. For j ≥ 0 apply Step 3 to the noise after s_j+1 and the initial measure λ_{y_j}; it gives an event E^{(j)}, a time t^{(j)} ∈ [s_j+1,s_{j+1}] and a point w^{(j)}. Let G_j := E^{(j)}∩{X_{t^{(j)}} ∈ B(w^{(j)},1)}. Under P̃, G_j depends only on the environment and the path in the block [s_j,s_{j+1}] relative to y_j; so the events G_j are independent and have the same probability ϱ. As X_{s_j+1}−y_j has a density ≥ c on B(0,1),
  ϱ ≥ c∫λ_{y_j}(dz)P̃_{z,s_j+1}(E^{(j)}, X_{t^{(j)}} ∈ B(w^{(j)},1)) = cE[Z_{s_j+1,t^{(j)}}(λ_{y_j};B(w^{(j)},1));E^{(j)}] ≥ c u P(E_m) ≥ c u^{1−p}.
On G_j we have Z_{s_j+1,t^{(j)}}(λ_{y_j};dw) ≥ uλ_{w^{(j)}}(dw), so
  (2.5) Z_∞ ≥ ζ'_jζ''_j·c u·ζ'''_j, ζ'_j := Z_{s_j}(δ₀;B(y_j,1)), ζ''_j := inf{Z^{z,s_j+1}_{x,s_j} : x,z ∈ B(y_j,1)}, ζ'''_j := Z_{t^{(j)},∞}(λ_{w^{(j)}}).
Let ε' > 0. There is ε > 0 with the following properties for all j ≥ 1:
- P̃(ζ'_j ≤ εs_j^{−d/2}) ≤ ε'. By (2.2) with s = s_j the left side is E∫Z_s(δ₀;dx)1{Z_s(δ₀;B(x,1)) ≤ εs^{−d/2}}. Cover {|x| ≤ A√s} by C_dA^ds^{d/2} balls D of radius ½. If D contains a point x with Z_s(δ₀;B(x,1)) ≤ εs^{−d/2}, then Z_s(δ₀;D) ≤ εs^{−d/2}. So the integral over |x| ≤ A√s is ≤ C_dA^dε, and the rest has expectation P(|B_s| > A√s). Choose A, then ε.
- P̃(ζ''_j ≤ ε) ≤ ε', because of (2.4) and as the infimum for W⁰ is positive with a law independent of j.
- P̃(ζ'''_j ≤ ε | noise and path up to t^{(j)}) ≤ ε' on G_j, by (2.4), as W⁰ after t^{(j)} is independent of the past, and by (2.1).
Moreover ζ'_j is determined before s_j and ζ''_j(W⁰) by W⁰ on [s_j,s_j+1], so both are independent of G_j. Let N := ⌈2/ϱ⌉. Then P̃(no G_j, N ≤ j < 2N) ≤ e^{−2}, and the expected number of j ∈ [N,2N) for which G_j occurs and one of ζ'_j ≤ εs_j^{−d/2}, ζ''_j ≤ ε, ζ'''_j ≤ ε holds is ≤ 3ε'Nϱ ≤ 9ε'. So with P̃-probability ≥ 1−e^{−2}−9ε' ≥ ½ (ε' := 1/30) there is j ∈ [N,2N) with
  Z_∞ ≥ cε³u s_j^{−d/2} ≥ c_ε u(NS)^{−d/2} ≥ c'_εu·(u^{p−1}log u)^{−d/2} = c'_εu^{1−(p−1)d/2}(log u)^{−d/2}.
As (p−1)d/2 < 1, the right side tends to ∞ as m → ∞. This contradicts (2.3). So **p*(β) ≥ 1+2/d**.

**Step 6 (strict inequality below β_c).** If (Z_T(β'))_T is UI and 0 ≤ β < β', then Z_T(β) = T_ρZ_T(β'), ρ = β/β', and E G(T_ρF) ≤ E G(F) (T_ρ is an average over measure preserving maps; Jensen). So Z_T(β) is UI for all β < β_c. Let 0 < β < β_c and β < β' < β_c. By Step 5, p*(β') ≥ 1+2/d. For 1 < p' < p*(β') let p := 1+(p'−1)(β'/β)². By Nelson's hypercontractivity (‖T_ρF‖_p ≤ ‖F‖_{p'} if ρ² ≤ (p'−1)/(p−1), 1 < p' ≤ p) sup_TE Z_T(β)^p < ∞. Hence p*(β) ≥ 1+(β'/β)²(p*(β')−1) ≥ 1+(β'/β)²(2/d) > 1+2/d. **This proves Theorem A.** ∎

(β_c > 0: for small β the second moments are bounded, d ≥ 3. Nelson's inequality for general exponents 1 < p' ≤ p follows from the computation in Lemma 1.1 of report A with p₀ = p'.)

## 3. Theorem B of file A3

For β = 0 everything is trivial. Let 0 < β < β_c. Fix β < β₂ < β₃ < β_c with (Z_T(β₃))_T UI, and by Theorem A fix p with 1+2/d < p < 2, p < p*(β₃). Put γ₀ := d(p−1)/2−1 > 0. T_ρ is a contraction in L^p and T_ρF_γ = F_{ργ}, so all L^p-norms below are non-decreasing in the coupling γ. Hence for γ ∈ [0,β₃], by shear invariance and time reversal,
  (3.1) ‖Z^{±,τ}_{z,s,a}(γ)‖_p ≤ C for all τ, z, s, a.
By shear invariance a_t(γ) := ‖𝒵^{w,s+t}_{z,s}(γ)‖_p depends on t, γ only. Put â_T := sup_{0<t≤T}a_t.

**Lemma 3.1 (a priori bound).** â_T(γ) ≤ C(1+T)^{d/2} for γ ≤ β₃.
*Proof.* a_t is bounded for t ≤ 3 (Lemma 1.1). For t > 3 cover ℝ^d by unit balls D: Z^{0,t}_{0,0} ≤ Σ_DZ_{t−1}(δ₀;D)·sup_{x∈D}Z^{0,t}_{x,t−1}. The factors are independent; by (3.1) and (1.1) ‖Z^{0,t}_{0,0}‖_p ≤ CΣ_De^{−c dist(0,D)²} ≤ C. Divide by p_t(0). ∎

**Filling a gap.** Let X be the bridge from (z,0) to (w,T). For a finite union E of intervals in [0,T] let F[E] := F_γ[X^{E^c}] (noise present only in E). Let J = (r₀,r₁) ⊂ [2,T−2] be disjoint from E. For r ∈ J let 𝒫⁻_r(x) be the partition function of the bridge from (z,0) to (x,r) with the noise in (E∪J)∩[0,r], and 𝒫⁺_r(x) the one of the bridge from (x,r) to (w,T) with the noise in E∩[r,T]; they are independent.

**Lemma 3.2.** ‖F[E∪J]−F[E]‖_p^p ≤ CΣ_{k∈ℕ:[k,k+1]∩J≠∅}min(k,T−k)^{−d(p−1)/2}(sup_x‖𝒫⁻_{k−1}(x)‖_p·sup_x‖𝒫⁺_{k+2}(x)‖_p)^p. The same holds with the time reversed ("filling backward").
*Proof.* By a shear we may assume z = w = 0. Let 𝓗_r be generated by the noise in E∪(r₀,r]. Then N_r := E[F[E∪J]|𝓗_r] = F[E∪(r₀,r]] is a continuous martingale from F[E] to F[E∪J], d⟨N⟩_r = γ²∫∫q_r(dx)q_r(dx')R(x−x')dr, q_r(dx) = g_r(x)𝒫⁻_r(x)𝒫⁺_r(x)dx, g_r the density of X_r. R is bounded with compact support, so the double integral is ≤ CΣ_Dq_r(D)², D running through a cover by unit balls of bounded multiplicity. By the Burkholder–Davis–Gundy inequality and (Σa_i)^{p/2} ≤ Σa_i^{p/2} (p ≤ 2),
  ‖N_{r₁}−N_{r₀}‖_p^p ≤ CΣ_kΣ_DE sup_{r∈[k,k+1]∩J}q_r(D)^p.
For r ∈ [k,k+1] decompose the path at the times k−1 and k+2: p_T(0)q_r(D) ≤ CΣ_{D',D''}[∫_{D'}p_{k−1}𝒫⁻_{k−1}][S_k(D',D)S'_k(D,D'')][∫_{D''}p_{T−k−2}𝒫⁺_{k+2}], where S_k, S'_k are suprema over r ∈ [k,k+1] and over the balls of kernels with time steps in [1,2]. The first and the last bracket are independent of each other and of the middle one; by (1.1) ‖S_kS'_k‖_p ≤ Ce^{−c(|D'−D|²+|D−D''|²)}. So ‖sup_rq_r(D)‖_p ≤ C sup‖𝒫⁻_{k−1}‖_p sup‖𝒫⁺_{k+2}‖_p·m_k(D) with m_k(D) ≤ C(T/(k(T−k)))^{d/2}exp(−c dist(0,D)²/min(k,T−k)), and Σ_Dm_k(D)^p ≤ C min(k,T−k)^{−dp/2+d/2}. ∎

**Lemma 3.3 (Stein).** Let 1 < p ≤ 2, (𝓗_r) a filtration, f_r a measurable process with values in a separable Hilbert space. Then E(∫‖E[f_r|𝓗_r]‖²dr)^{p/2} ≤ C_pE(∫‖f_r‖²dr)^{p/2}.
*Proof.* By duality it suffices to prove the inequality for the conjugate exponent p' ≥ 2 (p' = 2 is clear). For p' > 2 and 0 ≤ h with ‖h‖_{(p'/2)'} ≤ 1: E∫‖E[f_r|𝓗_r]‖²h dr ≤ E∫E[‖f_r‖²|𝓗_r]h dr = E∫‖f_r‖²E[h|𝓗_r]dr ≤ ‖∫‖f_r‖²dr‖_{p'/2}‖sup_rE[h|𝓗_r]‖_{(p'/2)'}, and Doob's inequality applies. ∎

**Lemma 3.4 (derivative in the coupling).** For the bridge of length T let μ = μ_γ be the polymer measure (density Φ_γ(X)/𝒵(γ)) and O(γ) := μ^{⊗2}[∫₀^TR(X_r−X'_r)dr]. Then (d/dγ)E𝒵(γ)^p = p(p−1)γE[𝒵(γ)^pO(γ)].
*Proof.* ∂_γ𝒵 = Ê[Φ_γ(X)(W(g_X)−γ‖g_X‖²)]. Gaussian integration by parts gives E[𝒵^{p−1}Φ_γ(X)W(g_X)] = E[(p−1)𝒵^{p−2}γÊ'[Φ_γ(X')I(X,X')]Φ_γ(X)]+γ‖g_X‖²E[𝒵^{p−1}Φ_γ(X)]. All moments (also negative ones) are finite for fixed T. ∎

**Proof of (W1).** Let T ≥ T₀ be large, K := T^{1/2}, ϵ := γ₀/(dp), Δ := T^{1−ϵ}, and let w = (m,m+Δ) be one of M := ⌊T^ϵ/4⌋ disjoint windows in [T/4,T/2]. Let γ ∈ [β,β₂]. We insert the noise in four steps.
(S0) E₀ := [0,K]∪[T−K,T]. By Step 2 in the proof of Lemma 3.4(iii) of report A the law of X^{E₀^c} has a density ≤ (T/(T−2K))^{d/2} ≤ 2^{d/2} with respect to two independent Brownian pieces with drift (w−z)/T. So F[E₀] ≤ 2^{d/2}Z^{+,K}Z^{−,K} and ‖F[E₀]‖_p ≤ C.
(S1) Fill (K,m) forward. 𝒫⁻ is a point-to-point function, with norm ≤ â_T; 𝒫⁺_{k+2}(x) has noise only in [T−K,T], and the bridge starts at a time ≤ T/2+2, so as in (S0) its norm is ≤ C. By Lemma 3.2 the cost is ≤ C(Σ_{k≥K−1}k^{−d(p−1)/2})^{1/p}â_T ≤ CK^{−γ₀/p}â_T.
(S2) Fill (m+Δ,T−K) backward. 𝒫⁺ is a point-to-point function; 𝒫⁻_r(x) has noise only in [0,m], and restricted to [0,m] the bridge from (z,0) to (x,r) has a density ≤ (r/(r−m))^{d/2} with respect to Brownian motion with drift, so its norm is ≤ C(T/(r−m))^{d/2}. For r ≥ 3T/4 this is ≤ C and the contribution to the sum is ≤ CK^{−γ₀}â_T^p. For m+Δ ≤ r ≤ 3T/4 the contribution is ≤ CT^{−d(p−1)/2}Σ_{r≥m+Δ−2}(T/(r−m))^{dp/2}â_T^p ≤ CT^{−γ₀}T^{ϵ(dp/2−1)}â_T^p ≤ CT^{−γ₀/2}â_T^p.
(S3) Fill the window. With the martingale of Lemma 3.2 (𝓗_r generated by the noise outside (r,m+Δ)) q_r(dx) = E[Q_r(dx)|𝓗_r], Q_r(dx) := Ê[Φ_γ(X);X_r ∈ dx], and ∫∫q_rq_rR = ‖φ∗q_r‖²_{L²(ℝ^d)}. By BDG and Lemma 3.3 the p-th power of the cost is ≤ CE(∫_w‖φ∗Q_r‖²dr)^{p/2} = CE[𝒵^pO_w^{p/2}], O_w := μ^{⊗2}[∫_wR(X_r−X'_r)dr]. Since Σ_wO_w^{p/2} ≤ M^{1−p/2}(Σ_wO_w)^{p/2} ≤ M^{1−p/2}(1+O), there is a window with E[𝒵^pO_w^{p/2}] ≤ M^{−p/2}E[𝒵^p(1+O)]. Use this window.
Altogether, with some c₁ > 0, for all γ ∈ [β,β₂], T ≥ T₀,
  a_T(γ) ≤ C+CT^{−c₁}(â_T(γ)+(E[𝒵(γ)^pO(γ)])^{1/p}).
Let β ≤ γ₁ < γ₂ ≤ β₂. By Lemma 3.4, ∫_{γ₁}^{γ₂}E[𝒵(γ)^pO(γ)]dγ ≤ Ca_T(γ₂)^p, so for some γ ∈ [γ₁,γ₂] (depending on T) E[𝒵(γ)^pO(γ)] ≤ Ca_T(γ₂)^p/(γ₂−γ₁). By monotonicity in the coupling
  (3.2) a_T(γ₁) ≤ C+C(γ₂−γ₁)^{−1/p}T^{−c₁}â_T(γ₂), T ≥ T₀.
So if â_T(γ₂) ≤ C(1+T)^e for all T, then â_T(γ₁) ≤ C'(1+T)^{(e−c₁)₊}. Start with e = d/2 (Lemma 3.1) at γ = β₂ and apply this along γ = β₂ > … > β with equal steps, more than d/(2c₁) times: sup_Ta_T(β) < ∞. **This is (W1)**, with the p chosen above. ∎

**Proof of (W2).** Let T ≥ 16, K := √T ≥ 4, E₀ as above, J := (K,T−K). In Lemma 3.2 now both factors are bounded: 𝒫⁻ by (W1), and 𝒫⁺_r(x) is an average (over the position at the time T−K) of point-to-point functions. So ‖𝒵^{w,t}_{z,s}−F[E₀]‖_p ≤ C(Σ_{k≥K−1}k^{−d(p−1)/2})^{1/p} ≤ CT^{−γ₀/(2p)}. As E Φ_β(X) = 1, the L¹-distance of F[E₀] and Z^{+,K}_{z,s,a}Z^{−,K}_{w,t,a} is at most the total variation distance of the two path laws. With v := (w−z)/T it is ≤ CK/T (density ℓ in report A, Lemma 3.4(iii), Step 2) plus C|v−a|K^{1/2} (Cameron–Martin), and trivially ≤ 2. If |v−a| ≤ T^{−1/2}, then |v−a|K^{1/2} ≤ T^{−1/4}; otherwise |v−a|K^{1/2} = |v−a|T^{1/4} ≤ |v−a|^{1/2}. So (W2) holds with θ := min{1/4,γ₀/(2p)}. ∎

**Proof of (W3).** Let X be a bridge or a Brownian motion with drift (forward or backward) on an interval of arbitrary finite length, F_γ := F_γ[X], O(γ) := μ_γ^{⊗2}[I(X,X')]. Constants are uniform in X. Let β < β₂ < β₃ < β_c. The proof of (W1) and (3.1), applied to the coupling β₃ instead of β, gives an exponent p > 1 with ‖F_{β₃}‖_p ≤ C.
*(a) A small negative moment at β₂.* 1 = E F_{β₃} ≤ ½+E[F_{β₃};F_{β₃} ≥ ½] ≤ ½+C P(F_{β₃} ≥ ½)^{1−1/p}, so P(F_{β₃} ≥ ½) ≥ c and (E F_{β₃}^u)^{1/u} ≥ c_u > 0 for u ∈ (0,1). Reverse hypercontractivity (Lemma 1.1 of report A, the same computation with p₀ = u: p(t) = 1−(1−u)e^{2t}) says ‖T_ρF‖_{−q₀} ≥ ‖F‖_u for F ≥ 0 and 1+q₀ = (1−u)/ρ². With ρ = β₂/β₃ < 1 and u small, q₀ > 0. So E F_{β₂}^{−q₀} ≤ C, and E ln F_{β₂} ≥ −C as −ln F ≤ F^{−q₀}/q₀.
*(b) Finite-dimensional approximation.* Let (e_i) be an orthonormal basis of L²(ℝ×ℝ^d), ξ_i = W(e_i), F^{(n)}_γ := E[F_γ|ξ₁,…,ξ_n] = Ê exp(γ V_X·ξ−½γ²|V_X|²), V_X := (⟨g_X,e_i⟩)_{i≤n} ∈ ℝ^n, μ^{(n)}_γ the corresponding Gibbs measure and O_n(γ) := |μ^{(n)}_γ[V_X]|². By Jensen's inequality E ln F^{(n)}_{β₂} ≥ E ln F_{β₂} ≥ −C. As in Lemma 3.4, (d/dγ)E ln F^{(n)}_γ = −γE O_n(γ). As E ln F^{(n)}_β ≤ 0, ∫_β^{β₂}γE O_n(γ)dγ ≤ C. So there is γ = γ_n ∈ [β,β₂] with E O_n(γ) ≤ C; moreover E ln F^{(n)}_γ ≥ E ln F^{(n)}_{β₂} ≥ −C, and E(ln F^{(n)}_γ)₊ ≤ E F^{(n)}_γ = 1. So for a constant A the set 𝒜 := {ξ ∈ ℝ^n : ln F^{(n)}_γ ≥ −A, O_n(γ) ≤ A} has probability ≥ ½.
*(c) Isoperimetry.* By Jensen's inequality for μ^{(n)}_γ, for ξ, h ∈ ℝ^n
  (3.3) ln F^{(n)}_γ(ξ+h)−ln F^{(n)}_γ(ξ) = ln μ^{(n)}_{γ,ξ}[e^{γV_X·h}] ≥ γμ^{(n)}_{γ,ξ}[V_X]·h ≥ −γ|h|O_n(γ)(ξ)^{1/2}.
By the Gaussian isoperimetric inequality P(dist(ξ,𝒜) > r) ≤ e^{−r²/2}. So P(ln F^{(n)}_γ < −A−γA^{1/2}r) ≤ e^{−r²/2}, and E(F^{(n)}_γ)^{−q} ≤ C_q for all q, uniformly in n and X.
*(d)* Since F^{(n)}_β = T_ρF^{(n)}_γ, ρ = β/γ, Jensen's inequality gives E(F^{(n)}_β)^{−q} ≤ E(F^{(n)}_γ)^{−q} ≤ C_q. Let n → ∞ (Fatou). **This proves (W3) and Theorem B.** ∎

## 4. (W1)–(W3) imply (0)–(vii): proof of Theorem C and of the theorem of file A2

In this section β ≥ 0 is such that (W1)–(W3) hold (with some p ∈ (1,2], θ ∈ (0,1]). No other property of β is used. b = (y,t) denotes a space-time point, Z^b_{x,s} = Z^{y,t}_{x,s}. By Jensen's inequality (average over the end point) (W1) gives ‖Z^{±,τ}‖_p ≤ C.

### 4.1 Crude bounds

**Lemma 4.1.** Let m₀ := 2d+5. Almost surely, for all j ∈ ℕ and ε > 0 there are finite C_j, C_{j,ε} such that for all z = (x,s,w,t) with t−s ≥ 1/j
  (4.1) −C_{j,ε}−ε ln⟨z⟩ ≤ ln 𝒵^{w,t}_{x,s} ≤ C_j+m₀ln⟨z⟩.
Moreover ln 𝒵 is locally Hölder continuous: |ln 𝒵(z)−ln 𝒵(z')| ≤ C_j⟨z⟩^{m₁}|z−z'|^{1/16} if |z−z'| ≤ 1 and both time differences are ≥ 1/j; m₁ = m₁(d). The identity (0) holds for all s < r < t, x, y.
*Proof.* Let Q be a unit cube of parameters with t−s ≥ 1/j, z_Q ∈ Q, v_Q the velocity (w−x)/(t−s) at z_Q. We show E sup_Q𝒵^p ≤ C⟨z_Q⟩², E sup_Q𝒵^{−q} ≤ C_q⟨z_Q⟩² for all q. Split the s- and the t-interval of Q into ≤ C⟨v_Q⟩ pieces of length ≤ ⟨v_Q⟩^{−1}. For each of the ≤ C⟨z_Q⟩² pairs of pieces a shear and a translation reduce to v_Q = 0, |x|, |w| ≤ C, s ∈ [0,1], t ∈ [T,T+1]. For T ≤ 5 use (1.1). For T > 5 decompose at the times 2 and T−1: Z^{w,t}_{x,s} = ∫∫Z^{x',2}_{x,s}Z^{w',T−1}_{x',2}Z^{w,t}_{w',T−1}dx'dw'. The suprema of the outer kernels over (x,s) and (w,t) are independent of each other and of the middle kernel, with L^p-norms ≤ Ce^{−c|x'|²}, Ce^{−c|w'|²}; ‖Z^{w',T−1}_{x',2}‖_p ≤ CT^{−d/2} by (W1). By Minkowski ‖sup Z‖_p ≤ CT^{−d/2}, so ‖sup 𝒵‖_p ≤ C. For the negative moments restrict x', w' to the unit ball and use Jensen's inequality for the normalized double integral, (1.1) and (W3). Now Σ_QP(sup_Q𝒵 > ⟨z_Q⟩^{m₀}) ≤ CΣ_Q⟨z_Q⟩^{2−m₀p} < ∞ as m₀p > 2d+4, and Σ_QP(inf_Q𝒵 < ⟨z_Q⟩^{−ε}) ≤ C_qΣ_Q⟨z_Q⟩^{2−εq} < ∞ for large q. For the Hölder bound the same decomposition is used with the 1/16-Hölder norms of the outer kernels in (x,s), (w,t) (finite moments by Kolmogorov's criterion as in Lemma 1.1) together with the lower bound in (4.1). (0) holds a.s. for rational parameters and extends by continuity, the integrand being ≤ C(ω)e^{−c|z|²} locally uniformly in the parameters. ∎

### 4.2 Mixing: two starting points with almost the same velocity

For t₀ ∈ ℝ and a starting point (x,s), s < t₀, call V := −x/(t₀−s) its *velocity* (relative to (0,t₀)). For base points b₁, b₂ put r(x,s) := Z^{b₁}_{x,s}/Z^{b₂}_{x,s}.

**Proposition 4.2.** For all ϖ, Λ, C₀ < ∞ there are c > 0, T₁ < ∞ such that for all T ≥ T₁, t₀ ∈ ℝ, |a| ≤ Λ, base points b_j = (y_j,t_j), |y_j| ≤ ϖ, |t_j−t₀| ≤ ϖ, and starting points with t₀−s, t₀−s' ≥ 2T and velocities |V−a|, |V'−a| ≤ T^{−1/2}
  P(|ln r(x,s)−ln r(x',s')| > T^{−c}) ≤ T^{−C₀}.

*Proof.* **Reduction.** The shear (r,w) ↦ (r,w−a(r−t₀)) changes Z^{b}_{x,s} by the factor exp(−a·(y−x)+½|a|²(t−s)), so it changes ln r by a quantity that does not depend on (x,s). So we may assume **a = 0**, with ϖ replaced by ϖ(1+Λ). In the following the constants are chosen in the order C_*, δ, q, i₀, T₁; C, c do not depend on C_*, δ, q, i₀ unless indicated.

**Chain.** Let i₁ := ⌊log₂T⌋, θ_i := t₀−2^i, i₀−1 ≤ i ≤ i₁, 2^{i₀} ≥ 4ϖ, n := i₁−i₀+1. Block i is [θ_i,θ_{i−1}], of length T_i = 2^{i−1}. Put p_i := p_{T_i}, 𝒵_i(z,z') := 𝒵^{z',θ_{i−1}}_{z,θ_i}, I_i(z) := Z^{b₂}_{z,θ_i}. The positions z_{i₁}, z_{i₁−1}, …, z_{i₀−1} at the times θ_i under the polymer measure from (x,s) to b₂ form a Markov chain with transition kernels
  P_i(z,dz') = p_i(z'−z)𝒵_i(z,z')I_{i−1}(z')dz'/I_i(z), i₀ ≤ i ≤ i₁,
that **do not depend on the starting point**. Let 𝒫^x be its law. Let 𝓘_i be the σ-algebra of the noise after θ_i. Put N_i := {|z| ≤ C_*2^{i/2}}, A_i(z) := Z^{+,√T_i}_{z,θ_i,0}, M_i(z') := Z^{−,√T_i}_{z',θ_{i−1},0}, K_i(dz') := M_i(z')I_{i−1}(z')dz' on N_{i−1}. A_i, M_i, 𝒵_i are functions of the noise in block i, so they are independent of 𝓘_{i−1}. For z ∈ N_i let
  LB_i(z) := {z' ∈ N_{i−1} : 𝒵_i(z,z') < ½A_i(z)M_i(z')}, HB_i(z) := {z' ∈ N_{i−1} : 𝒵_i(z,z') > 2A_i(z)M_i(z')},
  Exc_i(z) := {K_i(LB_i(z)) > ¼K_i(N_{i−1})}∪{P_i(z,HB_i(z)) > ¼}.

**(a) Exceptional points are rare.** *For given C_*, δ there is i_* with P(Exc_i(z)|𝓘_{i−1}) ≤ δ for all i ≥ i_*, z ∈ N_i.* For z ∈ N_i, z' ∈ N_{i−1} we have |z'−z|/T_i ≤ 4C_*2^{−i/2}, so by (W2) with a = 0, E|𝒵_i(z,z')−A_i(z)M_i(z')| ≤ e_i := C(T_i^{−θ}+(4C_*2^{−i/2})^θ) → 0. If z' ∈ LB_i(z), then |𝒵_i−A_iM_i| > ½A_iM_i; so for ζ' > 0, P(z' ∈ LB_i(z)) ≤ P(A_i(z) ≤ ζ')+P(M_i(z') ≤ ζ')+2e_iζ'^{−2} ≤ Cζ'+2e_iζ'^{−2} by (W3). By Hölder E[K_i(LB_i(z))|𝓘_{i−1}] ≤ C(Cζ'+2e_iζ'^{−2})^{1−1/p}∫_{N_{i−1}}I_{i−1}, and P(K_i(N_{i−1}) ≤ ζ∫_{N_{i−1}}I_{i−1}|𝓘_{i−1}) ≤ Cζ by Jensen's inequality and (W3). Choosing ζ, ζ', i_* one after the other, the first event in Exc_i has conditional probability ≤ δ/2. On HB_i, 𝒵_i ≤ 2|𝒵_i−A_iM_i|, so E[∫_{HB_i(z)}p_i𝒵_iI_{i−1}|𝓘_{i−1}] ≤ 2e_i∫_{N_{i−1}}p_iI_{i−1}, while I_i(z) ≥ ∫_{N_{i−1}}p_i𝒵_iI_{i−1} > ζ∫_{N_{i−1}}p_iI_{i−1} with conditional probability ≥ 1−Cζ. So the second event has conditional probability ≤ δ/2 for large i.

**(b) Overlap.** Call z *OK at level i* if z ∈ N_i, Exc_i(z) does not occur, and P_i(z,N_{i−1}^c) ≤ ¼. *If z and z̃ are OK at level i, then P_i(z,·)∧P_i(z̃,·) has mass ≥ c_* := e^{−3C_*²}/16.* For z OK, I_i(z) = ∫_{N^c}+∫_{HB}+∫_{N∖HB} ≤ ¼I_i(z)+¼I_i(z)+2A_i(z)(2πT_i)^{−d/2}K_i(N_{i−1}), so I_i(z) ≤ 4A_i(z)(2πT_i)^{−d/2}K_i(N_{i−1}). For z' ∈ N_{i−1}∖LB_i(z), p_i(z'−z) ≥ (2πT_i)^{−d/2}e^{−3C_*²} and 𝒵_i ≥ ½A_iM_i. So P_i(z,dz') ≥ ⅛e^{−3C_*²}K_i(dz')/K_i(N_{i−1}) on N_{i−1}∖LB_i(z). The set N_{i−1}∖(LB_i(z)∪LB_i(z̃)) has relative K_i-mass ≥ ½.

**(c) Most levels are OK.** *C_*, δ can be chosen such that, with c₁ > 0 an absolute constant, for large T and each starting point as in the proposition (a = 0), with probability ≥ 1−T^{−C₀−1}:* 𝒫^x(more than n/4 levels i ∈ [i₀,i₁] are not OK for z_i) ≤ T^{−c₁}.
Let far_i := {z_i ∉ N_i}, exc_i := {z_i ∈ N_i, Exc_i(z_i)}. For sets I₁, I₂ of levels
  (4.2) E[Z^{b₂}_{x,s}𝒫^x(∩_{i∈I₁}far_i∩∩_{i∈I₂}exc_i)] ≤ (Cδ^{1−1/p})^{|I₂|}p_{t₂−s}(y₂−x)P_free(∩_{i∈I₁}far_i),
P_free the Brownian bridge from (x,s) to b₂. Indeed Z^{b₂}_{x,s}𝒫^x(dz_{i₁}…dz_{i₀−1}) = Z^{z_{i₁},θ_{i₁}}_{x,s}∏_i[p_i𝒵_i](z_i,z_{i−1})I_{i₀−1}(z_{i₀−1})dz. Take conditional expectations given 𝓘_{i₁}, 𝓘_{i₁−1}, …, one after the other, **beginning with the outermost block**: the event Exc_i(z_i) is determined by the noise in block i and by 𝓘_{i−1}; so for i ∈ I₂ the factor of block i is E[𝒵_i(z_i,z_{i−1})1_{Exc_i(z_i)}|𝓘_{i−1}] ≤ ‖𝒵_i‖_pδ^{1−1/p}, and for i ∉ I₂ it is 1; the remaining factors are 𝓘_{i−1}-measurable.
Under P_free the z_i are Gaussian; since |V| ≤ T^{−1/2}, |E z_i| ≤ C_ϖ(1+T^{−1/2}2^i) ≤ C_ϖ2^{i/2}, and |Cov(z_i,z_j)| ≤ 2·2^{min(i,j)}. So the covariance matrix of ẑ_i := 2^{−i/2}(z_i−E z_i) has entries ≤ 2·2^{−|i−j|/2}, hence a bounded norm, and E exp(c₂Σ_i|ẑ_i|²) ≤ C₂^n. If C_* ≥ 2C_ϖ, then P_free(∩_{I₁}far_i) ≤ C₂^ne^{−c₂C_*²|I₁|/4}. Let δ₀ := 1/200. There are ≤ 4^{n+1} pairs (I₁,I₂). By (4.2) and Markov's inequality
  P(𝒫^x(#{far_i}+#{exc_i} ≥ δ₀n) > T^{−1}) ≤ P(𝒵^{b₂}_{x,s} < T^{−1})+T²4^{n+1}C₂^n max(Cδ^{1−1/p},e^{−c₂C_*²/4})^{δ₀n}.
As n ≥ ½log₂T for large T, one can choose C_* and δ (depending on C₀) such that the right side is ≤ T^{−C₀−1}; the first term is ≤ C_qT^{−q} for all q. Finally E^x exp(−Σ_i1_{far_{i−1}}+(1−e^{−1})Σ_iP_i(z_i,N^c_{i−1})) ≤ 1 (supermartingale along the chain). So 𝒫^x(Σ_iP_i(z_i,N_{i−1}^c) ≥ n/32, #{far_i} ≤ δ₀n) ≤ e^{δ₀n−(1−e^{−1})n/32} ≤ e^{−n/100}. Outside these events at most δ₀n+4·n/32 ≤ n/4 levels are not OK.

**(d) Coupling.** *Let 𝒫, 𝒫̃ be the laws of two chains with the same kernels P_i and arbitrary initial laws, Π := 𝒫⊗𝒫̃, o_i(z,z̃) the mass of P_i(z,·)∧P_i(z̃,·). Then for S₀ > 0 the total variation distance of the laws of z_{i₀−1} is at most* e^{−S₀/8}+Π(Σ_io_i(z_i,z̃_i) < S₀)^{1/2}.
With κ := 1/8 and ϑ := κ(P_i(z,·)∧P_i(z̃,·)) let the pair, as long as it has not met, jump to a common point with the law ϑ/(κo_i) with probability κo_i, and otherwise move by (P_i(z,·)−ϑ)⊗(P_i(z̃,·)−ϑ)/(1−κo_i)². The probability that the chains never meet is E_Π∏_iG_i, G_i = (1−κα_i)(1−κα̃_i)/(1−κo_i), where α_i, α̃_i ∈ [0,1] are the densities of P_i(z,·)∧P_i(z̃,·) with respect to P_i(z,·), P_i(z̃,·) at the new points, with conditional means o_i. So G_i has the conditional mean 1−κo_i, and E[G_i²|·] ≤ ((1−2κo_i+κ²o_i)/(1−κo_i))² ≤ 1. Hence E_Π[∏G_i;Σo_i ≥ S₀] ≤ e^{−κS₀}E_Π∏(G_i/(1−κo_i)) = e^{−κS₀}, and E_Π[∏G_i;Σo_i < S₀] ≤ (E_Π∏G_i²)^{1/2}Π(Σo_i < S₀)^{1/2}.

**(e) Conclusion.** With probability ≥ 1−2T^{−C₀−1} the statement of (c) holds for both starting points. Then with Π-probability ≥ 1−2T^{−c₁} at least n/2 levels are OK for both chains, so Σo_i ≥ c_*n/2, and by (d) the laws of z_{i₀−1} under 𝒫^x and 𝒫^{x'} have a total variation distance ≤ e^{−c_*n/16}+(2T^{−c₁})^{1/2} ≤ T^{−c₃}, c₃ = c₃(C_*) > 0. Put r̂(z) := Z^{b₁}_{z,θ}/Z^{b₂}_{z,θ}, θ := θ_{i₀−1}. By (0), r(x,s) = ∫r̂ d𝒫^x (law of z_{i₀−1}). For every q
  E[Z^{b₂}_{x,s}∫(r̂^q+r̂^{−q})d𝒫^x] = ∫p_{θ−s}(z−x)E[(Z^{b₁}_{z,θ})^q(Z^{b₂}_{z,θ})^{1−q}+(Z^{b₁}_{z,θ})^{−q}(Z^{b₂}_{z,θ})^{1+q}]dz ≤ C(q,i₀)p_{t₂−s}(y₂−x),
because p_{θ−s}(z−x) ≤ Ce^{C|z|}p_{t₂−s}(y₂−x) (|V| ≤ 1), all moments of 𝒵 are finite on time intervals of the fixed length 2^{i₀−1} (Lemma 1.1), and the Gaussian factors of (Z^{b₁})^{±q}(Z^{b₂})^{1∓q} have the bound C(q,i₀)exp(−c(i₀)|z|²) if 2^{i₀} is large depending on q and ϖ. So for q large (depending on c₃, C₀), with probability ≥ 1−T^{−C₀−1}, ∫(r̂^q+r̂^{−q})d𝒫^x ≤ T^{qc₃/8}, and the same for x'. Then r(x,s) ≥ (∫r̂^{−1}d𝒫^x)^{−1} ≥ T^{−c₃/8}, ∫r̂²d𝒫^x ≤ T^{c₃/4}, and with λ := T^{c₃/2}
  |r(x,s)−r(x',s')| ≤ 2λT^{−c₃}+λ^{−1}∫r̂²d(𝒫^x+𝒫^{x'}) ≤ 4T^{−c₃/4}.
So |r(x',s')/r(x,s)−1| ≤ 4T^{−c₃/8}, which gives the claim with c := c₃/16. ∎

*Why this gives all velocities at once.* A single block is bad for a given point with a probability that is only a small power. But C₀ in Proposition 4.2 is arbitrary: bad events in different blocks multiply, because Exc_i(z) is determined by block i and the blocks closer to the base point, and there are of order log T blocks.

### 4.3 Almost sure mixing for all parameters

**Lemma 4.3.** Almost surely the following holds for every K ∈ ℕ with some c = c(K) > 0 and T(ω,K) < ∞. Let T ≥ T(ω,K), |t₀| ≤ T^K, b_j = (y_j,t_j) with |y_j| ≤ K, |t_j−t₀| ≤ K (j = 1,2), and let (x,s), (x',s') satisfy t₀−s, t₀−s' ≥ 2T and have velocities relative to (0,t₀) with |V|, |V'| ≤ K, |V−V'| ≤ ½T^{−1/2}. Then |ln r(x,s)−ln r(x',s')| ≤ T^{−c}, r(x,s) = Z^{b₁}_{x,s}/Z^{b₂}_{x,s}.
*Proof.* Let first T = 2^k and t₀−s, t₀−s' ∈ [2T,8T]. Let 𝒢_T be the set of parameters (t₀,b₁,b₂,x,s,x',s') as above (with K+1 instead of K) in a lattice of mesh T^{−C₁}; it has at most T^{C(K,C₁)} elements. By (4.1), its Hölder bound and the smoothness of ln p_{t−s}, ln r changes by at most C(ω)T^{C(K)−C₁/16} ≤ T^{−1} between a parameter and the next lattice point, if C₁ = C₁(K) and T are large. Apply Proposition 4.2 with ϖ = Λ = K+1, a = V, and C₀ := C(K,C₁)+1 to all elements of 𝒢_T; Σ_kT^{−1} < ∞ and the Borel–Cantelli lemma give the claim for t₀−s, t₀−s' ∈ [2T,8T]. In general let T ∈ [2^k,2^{k+1}). Join (x,s) with the points of the same velocity V at the distances 2^{l+1}, l ≥ k, from t₀; consecutive distances differ by a factor ≤ 2, so by the first part with T = 2^l the change of ln r along this sequence is ≤ Σ_{l≥k}2·2^{−cl}. The same for (x',s'). At the distance 2^{k+1} compare V with V'. Decrease c. ∎

### 4.4 Displacement of polymers and comparison of base points

*From now on ω is fixed in the event of probability one where Lemmas 4.1 and 4.3 hold. All arguments are deterministic; C, c may depend on ω unless stated otherwise.* For s < r < t the position X_r of the polymer from (x,s) to (y,t) has the density Z^{z,r}_{x,s}Z^{y,t}_{z,r}/Z^{y,t}_{x,s}, and it is a Markov process.

**Lemma 4.4.** There is C_* = C_*(ω) such that for all x, y, s < t, with v := (y−x)/(t−s): if D ≥ 1, D^{1/2} ≥ C_*(1+ln⟨(v,y,t)⟩) and t−s ≥ 2D, then the polymer from (x,s) to (y,t) satisfies |(y−X_{t−D})/D−v| ≤ 7D^{−1/4} with probability ≥ ½.
*Proof.* Let E_j := 2^jD, 0 ≤ j ≤ J, 2E_J ≤ t−s < 4E_J, x_j := X_{t−E_j}, V_j := (y−x_j)/E_j, D_J := x_J−(y−vE_J), D_j := x_j−½(y+x_{j+1}) for j < J. Then V_J = v−D_J/E_J, V_j = V_{j+1}−D_j/E_j. Hence if |D_i| ≤ E_i^{3/4} for i ≥ j, then |V_j−v| ≤ Σ_{i≥j}E_i^{−1/4} ≤ 7E_j^{−1/4}. For the Brownian bridge D_j is, given x_{j+1}, centred Gaussian with covariance ςI, ς ≤ E_j (= E_j/2 for j < J). For the polymer the conditional density of D_j has the additional factor 𝒵^{x_j,t−E_j}_{x_{j+1},t−E_{j+1}}𝒵^{y,t}_{x_j,t−E_j}/𝒵^{y,t}_{x_{j+1},t−E_{j+1}} (for j = J with (x,s) instead of (x_{j+1},t−E_{j+1})). All time differences are ≥ 1. If the bounds |D_i| ≤ E_i^{3/4} hold for i > j, all parameters are ≤ C E_j⟨(v,y,t)⟩⟨D_j⟩, so by (4.1) the factor is ≤ C(ω)(E_j⟨(v,y,t)⟩⟨D_j⟩)^{C}. Therefore the conditional probability of |D_j| > E_j^{3/4} is ≤ C(ω)(E_j⟨(v,y,t)⟩)^Ce^{−E_j^{1/2}/4}, and the sum over j ≥ 0 is ≤ ½ if C_*(ω) is large. ∎

**Lemma 4.5.** Let θ < min(t₁,t₂), s < θ, b_i = (y_i,t_i), r̂(z) := Z^{b₁}_{z,θ}/Z^{b₂}_{z,θ}, and let G_i ⊂ ℝ^d be Borel sets such that the polymer from (x,s) to b_i satisfies X_θ ∈ G_i with probability ≥ ½, i = 1,2. Then ½inf_{G₂}r̂ ≤ Z^{b₁}_{x,s}/Z^{b₂}_{x,s} ≤ 2sup_{G₁}r̂.
*Proof.* Let Q_i be the law of X_θ for the polymer to b_i. By (0), Z^{b₁}_{x,s}/Z^{b₂}_{x,s} = ∫r̂dQ₂ ≥ ½inf_{G₂}r̂ and Z^{b₂}_{x,s}/Z^{b₁}_{x,s} = ∫r̂^{−1}dQ₁ ≥ ½inf_{G₁}r̂^{−1}. ∎

**Lemma 4.6 (tails).** Let y₁, y₂ ∈ ℝ^d, t₁ < t₂. There are S, C, c > 0 with Z^{y₁,t₁}_{x,s}/Z^{y₂,t₂}_{x,s} ≤ Ce^{−c|x/s|²} for all s ≤ −S, x ∈ ℝ^d.
*Proof.* Let V := x/s, v₁ := (y₁−x)/(t₁−s). Then |v₁−V| = |y₁s−xt₁|/(|s|(t₁−s)) ≤ C⟨V⟩/|s|, so |v₁| ≥ ½|V|−1 and |v₁| ≤ 2|V|+1 for S large. Let D := C₁(1+ln⟨V⟩)² with C₁ so large that Lemma 4.4 applies to (y₁,t₁).
*Case |s| ≥ 4D (and S large).* Let θ := t₁−D, G₁ := {z : |(y₁−z)/D−v₁| ≤ 7}. For z ∈ G₁ put v' := (y₁−z)/D, δ := t₂−t₁. The exponent of p_D(y₁−z)/p_{D+δ}(y₂−z) is ≤ −½D|v'|²+(D|v'|+C)²/(2(D+δ)) ≤ −½|v'|²Dδ/(D+δ)+C|v'|+C ≤ −c|V|²+C|V|+C. By (4.1) the quotient of the 𝒵-factors is ≤ C(D⟨V⟩)^C. Use Lemma 4.5.
*Case |s| < 4D.* The exponent of p_{t₁−s}(y₁−x)/p_{t₂−s}(y₂−x) is ≤ −½|x|²(1/(t₁−s)−1/(t₂−s))+O(|x|/|s|)+O(1) ≤ −c|V|²+C|V|+C, and by (4.1) the quotient of the 𝒵-factors is ≤ C⟨(x,s)⟩^C ≤ C⟨V⟩^C. ∎

**Lemma 4.7 (growth).** Put m := 9(m₀+1) = 9(2d+6). For all v, y, t, with L := ⟨(v,y,t)⟩, and all starting points (x,s), −s ≥ C(ω)L^8, |x/s−v| ≤ L^{−2}:
  |ln(Z^{y,t}_{x,s}/Z^{0,0}_{x,s})+v·y−½|v|²t| ≤ C(ω)+m ln L.
*Proof.* Let D₀ := C₁(ω)L^8, θ := −D₀, −s ≥ 4D₀. The velocities of (x,s) relative to (y,t) and (0,0) are v+O(L^{−2}), and Lemma 4.4 applies with D = D₀+t ∈ [½D₀,2D₀] for (y,t) and with D = D₀ for (0,0). So one can take for G₁, G₂ sets of points z = −D₀v̂ with v̂ = v+O(L^{−2}) (for G₁ note z = y−(D₀+t)(v+O(L^{−2}))). The Gaussian part of r̂(z) = Z^{y,t}_{z,θ}/Z^{0,0}_{z,θ} has the exponent
  −|y+D₀v̂|²/(2(D₀+t))+½D₀|v̂|² = (−y·v̂+½|v̂|²t)D₀/(D₀+t)−|y|²/(2(D₀+t)) = −y·v+½|v|²t+O(1),
and a bounded prefactor. All parameters are ≤ C(ω)L^9, so the 𝒵-part lies in [C^{−1}L^{−m},CL^m] by (4.1). Use Lemma 4.5. ∎

### 4.5 Conclusions

**(0)** is part of Lemma 4.1.

**(ii) and the definition of 𝒦_v.** Apply Lemma 4.3 with t₀ = 0, b₁ = (y,t), b₂ = (0,0): Z^{y,t}_{x,s}/Z^{0,0}_{x,s} satisfies the Cauchy criterion as s → −∞, x/s → v, uniformly for (v,y,t) in compact sets (given K and T, all starting points with −s ≥ 2T, |x/s−v| ≤ ¼T^{−1/2} have values of ln r within T^{−c}). Call the limit 𝒦_v(y,t). It is positive, 𝒦_v(0,0) = 1, and it is continuous in (v,y,t) as a locally uniform limit of the continuous functions Z^{y,t}_{vs,s}/Z^{0,0}_{vs,s}. This is (ii).

**(i)** The bound follows from Lemma 4.7 (x = vs, s → −∞), and m depends on d only. *Solution property.* Let s < t, and x₀ = vs₀, s₀ → −∞. By (0), Z^{y,t}_{x₀,s₀}/Z^{0,0}_{x₀,s₀} = ∫(Z^{x,s}_{x₀,s₀}/Z^{0,0}_{x₀,s₀})Z^{y,t}_{x,s}dx. For |x| ≤ |s₀|^{1/10} (|s₀| large) the bracket is ≤ C⟨x⟩^me^{|v||x|} by Lemma 4.7, C = C(ω,v,s). For all x it is ≤ C|s₀|^C⟨x⟩^Ce^{C|x|} by (4.1). As Z^{y,t}_{x,s} ≤ Ce^{−c|x|²}, the part |x| > |s₀|^{1/10} tends to 0, and by dominated convergence
  (4.3) 𝒦_v(y,t) = ∫𝒦_v(x,s)Z^{y,t}_{x,s}dx for all v, y, s < t. ∎

**Law of large numbers.** For v, y, t, η > 0: (4.4) ∫_{|x/s−v|>η}𝒦_v(x,s)Z^{y,t}_{x,s}dx → 0 as s → −∞. Indeed e^{−v·x+½|v|²s}p_{t−s}(y−x) = e^{−v·y+½|v|²t}p_{t−s}(x−y+v(t−s)), so by (i) and (4.1) the integral is ≤ C∫_{|x−vs|>η|s|}⟨(x,s)⟩^Cp_{t−s}(x−vs−(y−vt))dx → 0.

**(iii)** *Existence.* Let u be a positive solution on (−∞,t₀), t₁ < t₀. For s < min(t₁,0) let λ_s be the image of the measure u(x,s)Z^{0,t₁}_{x,s}dx (mass u(0,t₁)) under x ↦ x/s. For t < t₀ and s < min(t,t₁,0), u(y,t) = ∫Ψ_s(v;y,t)λ_s(dv), Ψ_s(v;y,t) := Z^{y,t}_{vs,s}/Z^{0,t₁}_{vs,s} → Ψ(v;y,t) := 𝒦_v(y,t)/𝒦_v(0,t₁) locally uniformly in v, by (ii). Choose t₂ ∈ (max(t,t₁),t₀). By Lemma 4.6 ∫_{|v|≥K}Ψ_s(v;y,t)λ_s(dv) = ∫_{|x/s|≥K}(Z^{y,t}_{x,s}/Z^{0,t₂}_{x,s})u(x,s)Z^{0,t₂}_{x,s}dx ≤ Ce^{−cK²}u(0,t₂). For (y,t) = (0,t₁) this is tightness of (λ_s)_{s≤−S}. Let λ_{s_k} → λ weakly; with cut-off functions χ_K we get u(y,t) = ∫Ψ(v;y,t)λ(dv) for all (y,t), t < t₀. Put μ(dv) := λ(dv)/𝒦_v(0,t₁).
*Uniqueness.* If u = ∫𝒦_vμ(dv) and h is bounded and continuous, then ∫h(x/s)u(x,s)Z^{0,t₁}_{x,s}dx = ∫μ(dv)∫h(x/s)𝒦_v(x,s)Z^{0,t₁}_{x,s}dx; by (4.3) the inner integral is bounded by ‖h‖_∞𝒦_v(0,t₁) ∈ L¹(μ), and by (4.3), (4.4) it tends to h(v)𝒦_v(0,t₁). So 𝒦_v(0,t₁)μ(dv), hence μ, is determined by u. ∎

**(iv)** Let u = ∫𝒦_vμ(dv), v₀ ∈ supp μ, η ∈ (0,1), B := {|v−v₀| ≤ η}. By (i), u(x,t₁) ≥ ∫_B𝒦_v(x,t₁)μ(dv) ≥ c e^{−v₀·x−η|x|}⟨x⟩^{−m}, c > 0. For x = ±R_ke_i the hypothesis gives ±b_iR_k−o(R_k) ≤ ±v_{0,i}R_k+ηR_k+m ln⟨R_k⟩+C, so ±b_i ≤ ±v_{0,i}+η for both signs and all i, η. Hence v₀ = b, supp μ = {b} and u = c𝒦_b, 0 < c < ∞. By (i), −ln 𝒦_b(x,0) = b·x+O(ln⟨x⟩), so 𝒦_b is a solution as in the last statement, and it is the only one up to a factor (t₀ = ∞, t₁ = 0). ∎

**(v)** For ε > 0 let ψ(r) ≤ εr+C_ε. Let |y|, |t| ≤ r₀, s = −T, x = −bT+z. As in Section 6 of report A: −b·x−|y−x|²/(2(T+t)) ≤ ½|b|²T−|z|²/(4T)+C, ε|x| ≤ ε|b|T+|z|²/(16T)+4ε²T, 𝒵^{y,t}_{x,−T} ≤ CT^C⟨z⟩^C by (4.1). So ∫_{|z|>ηT}f_T(x)Z^{y,t}_{x,−T}dx ≤ C_εT^Cexp(½|b|²T+(ε|b|+4ε²−η²/8)T), whereas u_T(0,0) ≥ c_εT^{−C}exp(½|b|²T−ε|b|T) by integration over |z| ≤ 1. For ε small depending on η, b the part |x/s−b| > η is o(1)u_T(0,0), uniformly in |y|, |t| ≤ r₀. On |x/s−b| ≤ η, by (ii) Z^{y,t}_{x,−T}/Z^{0,0}_{x,−T} = 𝒦_{x/s}(y,t)+o(1) uniformly. Let T → ∞, then η → 0, using the continuity of 𝒦. ∎

**(vi)** Let T := t−s → ∞, γ := (3+σ)/4, x = −bT+z. Then −b·x−|y−x|²/(2T) = ½|b|²T−b·y−|y−z|²/(2T) and |ln f(x)+b·x| ≤ C(T^σ+|z|^σ). As γ(2−σ)−1 = (1−σ)(2+σ)/4 > 0, for |z| ≥ T^γ and T large |y−z|²/(2T) ≥ |z|²/(4T) and C(T^σ+|z|^σ) ≤ |z|²/(8T). By (4.1) the part |z| > T^γ of u(y,t) is ≤ exp(½|b|²T−b·y−T^{2γ−1}/16), while the part |z| ≤ T^{1/2} is ≥ cT^{−C}exp(½|b|²T−b·y−CT^σ); 2γ−1 = (1+σ)/2 > σ. So, uniformly in |y| ≤ ϖ,
  (4.5) u(y,t) = (1+o(1))∫_{|z|≤T^γ}f(x)Z^{y,t}_{x,s}dx.
We use Lemma 4.3 with t₀ := t, b₁ := (y,t), b₂ := (0,t) and T₁ := ¼T^{2(1−γ)} instead of T. The velocity of (x,s) relative to (0,t) is −x/T = b−z/T, and |z|/T ≤ T^{γ−1} = ½T₁^{−1/2}. Choose K ≥ |b|+1, ϖ, with t ≤ T₁^K for large t. As T ≥ 2T₁, r(x) := Z^{y,t}_{x,s}/Z^{0,t}_{x,s} satisfies |ln r(x)−ln r(−bT)| ≤ T₁^{−c} for |z| ≤ T^γ. With (4.5) for y and for 0, ln[u(y,t)/u(0,t)] = ln r(−bT)+o(1). On the other hand 𝒦_b(y,t)/𝒦_b(0,t) = lim_{s₀→−∞}Z^{y,t}_{bs₀,s₀}/Z^{0,t}_{bs₀,s₀}, and the velocity of (bs₀,s₀) relative to (0,t) tends to b as s₀ → −∞ (t fixed). By Lemma 4.3 again |ln[𝒦_b(y,t)/𝒦_b(0,t)]−ln r(−bT)| ≤ T₁^{−c}. ∎

**(vii)** The proof of Corollary 3 in Section 8 of report A uses only (0), (4.3), (4.4), (iii) (with t₀ = t) and that for fixed s < r < t, z, y the quotient Z^{z,r}_{x,s}/Z^{y,t}_{x,s} is bounded in x; the latter follows from (4.1), as p_{r−s}(z−x)/p_{t−s}(y−x) ≤ Ce^{−c|x|²}. For completeness: P^v has the densities 𝒦_v(x₁,r₁)∏_{i=1}^nZ^{x_{i+1},r_{i+1}}_{x_i,r_i}/𝒦_v(y,t), consistent by (0), (4.3), and X_s/s → v by (4.4). If Q is a one-sided polymer ending at (y,t) and m_s is the law of X_s, then u(z,r) := ∫m_s(dx)Z^{z,r}_{x,s}/Z^{y,t}_{x,s} is finite, m_r(dz) = u(z,r)Z^{y,t}_{z,r}dz for r > s, and by (0) u does not depend on s < r. So u is a positive solution on (−∞,t), u = ∫𝒦_vμ(dv), and Q = ∫P^vϱ(dv) with ϱ(dv) = 𝒦_v(y,t)μ(dv), a probability measure. The law of X_s/s under Q converges to ϱ; so X_s/s → v₀ in probability forces Q = P^{v₀}. ∎

**Theorem C** follows from Theorem B. **The theorem of file A2:** let β² < β²_{L²} and β² < β'² < β²_{L²}. Then E Z_T(β')² = E exp(β'²∫₀^TR(√2B_r)dr) is bounded, so (Z_T(β'))_T is UI, β < β' ≤ β_c, and Theorem C applies. (For β in the L²-region one can take p = 2 in (W1) directly, see Section 5 for the analogous argument.) ∎

Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 2): continuations of the uniqueness theorem for global solutions (files A2, A3, A4, A5)

Written 21–22 December 2026, Pacific time. Read for this work: the common rules file, `blind_statements_A.md`, `blind_statements_A2.md`, `blind_statements_A3.md`, `blind_statements_A4.md`, `blind_statements_A5.md` and my own `blind_reconstruction_A.md` ("report A"). No other file of the target folder was opened. Disclosures: last section.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| A3, Theorem A (p*(β) ≥ 1+2/d under uniform integrability; > for 0 < β < β_c) | **VALID** | Section 2 |
| A3, Theorem B (W1), (W2), (W3) for 0 ≤ β < β_c | **VALID** | Section 3 |
| A3, Theorem C ((0)–(vii) for 0 ≤ β < β_c) | **VALID** | Section 4 (with a proof of the implication (W1)–(W3) ⇒ (0)–(vii)) |
| A2, Theorem (0)–(vii), β² < β²_{L²} | **VALID** | Section 4.5 |
| A4, Theorem (0)–(vi), lattice ℤ^d, β² < 1/G | **VALID** | Section 5 |
| A5, Theorem (0)–(vi), Poissonian forcing, λ² < γ_d | **VALID** | Section 6 |

All proofs are complete. No correction of the statements is needed.

**Route in short.** *Moments (Section 2):* if p*(β) < 1+2/d, one can find with probability ≥ u^{−p}, p < 1+2/d, within a time O(log u) a place where the partition function is ≥ u; the polymer (spine) finds such a place within u^{p−1+o(1)} time units, and the way back to the origin costs only u^{(p−1)d/2+o(1)} < u; so Z_∞ would be infinite under the size-biased measure. Hypercontractivity gives the strict inequality below β_c. *Point-to-point moments (Section 3):* insert the noise of the bridge step by step; the increments are estimated in L^p, p < 2, by Σ_kk^{−d(p−1)/2} < ∞; the last window is chosen by averaging over many windows, using the derivative of the p-th moment in β; this gains a power of T, and finitely many small changes of β remove the growth. *Negative moments:* reverse hypercontractivity gives one small negative moment, the derivative of E ln Z in β gives a bounded overlap at some coupling in (β,β₂), Gaussian isoperimetry gives all negative moments. *All velocities at once (Section 4.2):* the polymer read at the dyadic distances 2^i from the base point is a Markov chain whose kernels do not depend on the starting point; exceptional blocks have small conditional probability given the blocks closer to the base point, so their probabilities multiply over log T blocks, which gives probabilities ≤ T^{−C₀} with arbitrary C₀, and then a coupling argument. From Section 4.4 on everything is deterministic for fixed ω.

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
*Proof.* Let first T = 2^k and t₀−s, t₀−s' ∈ [2T,8T]. Let 𝒢_T be the set of parameters (t₀,b₁,b₂,x,s,x',s') as above (with K+1 instead of K) in a lattice of mesh T^{−C₁}; it has at most T^{C(K,C₁)} elements. By (4.1), its Hölder bound and the smoothness of ln p_{t−s}, ln r changes by at most C(ω)T^{C(K)−C₁/16} ≤ T^{−1} between a parameter and the next lattice point, if C₁ = C₁(K) and T are large. (So that rounding does no harm, we allow t₀−s, t₀−s' ∈ [T,9T], |V−V'| ≤ T^{−1/2} in 𝒢_T.) Apply Proposition 4.2 with T/2 instead of T, ϖ = Λ = K+1, a = V, and C₀ := C(K,C₁)+1 to all elements of 𝒢_T; Σ_kT^{−1} < ∞ and the Borel–Cantelli lemma give the claim for t₀−s, t₀−s' ∈ [2T,8T]. In general let T ∈ [2^k,2^{k+1}). Join (x,s) with the points of the same velocity V at the distances 2^{l+1}, l ≥ k, from t₀; consecutive distances differ by a factor ≤ 2, so by the first part with T = 2^l the change of ln r along this sequence is ≤ Σ_{l≥k}2·2^{−cl}. The same for (x',s'). At the distance 2^{k+1} compare V with V'. Decrease c. ∎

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

## 5. File A4: the semidiscrete lattice model

Now x, y, z ∈ ℤ^d, times are real, |·|₁ is the ℓ¹-norm. For a random path X (walk or bridge, possibly † on a set of times) Φ_β(X) := exp(β∫dW^{X_r}_r−½β²Leb{X ≠ †}), F_β[X] := ÊΦ_β(X). E Φ_β(X) = 1, E[Φ_β(X)Φ_β(X')] = exp(β²ℒ(X,X')), ℒ(X,X') := ∫1{X_r = X'_r ≠ †}dr; ℒ_J is the integral over J. The conditional expectation of Φ_β(X) given the noise outside J is Φ_β(X^J).

### 5.1 The free walk

Let X^λ be the walk with the jump rates e^{±λ_i}/(2d) for the jumps ±e_i. Its transition function is p^λ_t(x) = e^{λ·x−H(λ)t}p_t(x), its velocity is v(λ). The coordinates of X^λ_t are independent; the i-th is a difference of two independent Poisson variables with the means a_i = te^{λ_i}/(2d), b_i = te^{−λ_i}/(2d) and has the variance σ_i² = t cosh(λ_i)/d ≥ t/d. v is a homeomorphism of ℝ^d and |λ−λ'| ≤ d|v(λ)−v(λ')|.

**Lemma 5.1.** Constants are uniform in λ ∈ ℝ^d.
(a) For σ_i ≥ 1 and k ∈ ℤ, |P((X^λ_t)_i = k)−(2πσ_i²)^{−1/2}exp(−(k−a_i+b_i)²/(2σ_i²))| ≤ Cσ_i^{−2}. Hence sup_xp^λ_t(x) ≤ C∏_iσ_i^{−1} for t ≥ d; for every A there are c(A), t(A) with p^λ_t(tv(λ)+ξ) ≥ c(A)∏_iσ_i^{−1} if t ≥ t(A), |ξ_i| ≤ Aσ_i; and for every K', sup_{0≤r≤K'}sup_xp^λ_{t−r}(x)/p^λ_t(n) ≤ 1+o(1) as t → ∞, uniformly in λ with n = tv(λ) ∈ ℤ^d.
(b) P(|X^λ_t−tv(λ)| > u) ≤ C exp(−c min{u²/(t⟨v(λ)⟩),u}).
(c) For τ, δ > 0: p_{τ+δ}(n) ≥ e^{−δ}(1+δ/τ)^{|n|₁}p_τ(n); p_τ(n+k) ≤ (1+2d|n|/τ)^{|k|₁}p_τ(n); |∂_τln p_τ(n)| ≤ 1+2d|n|/τ.
(d) P(X^λ_r = X'^λ_r) ≤ p_{2r}(0) ≤ C(1+r)^{−d/2} for independent copies X^λ, X'^λ.
*Proof.* (a) The characteristic function gives P(k) = (2π)^{−1}∫_{−π}^{π}exp(−σ²(1−cos θ)−iξθ−i(a−b)(θ−sin θ))dθ, ξ = k−a+b. As |a−b| ≤ σ², |θ−sin θ| ≤ |θ|³/6, 1−cos θ ≥ 2θ²/π² and |e^{−σ²(1−cos θ)}−e^{−σ²θ²/2}| ≤ σ²θ⁴e^{−2σ²θ²/π²}/24, the difference to (2π)^{−1}∫_ℝe^{−σ²θ²/2−iξθ}dθ is ≤ C(σ^{−3}+σ^{−2}). The other statements follow by multiplication over i. (b) E exp(θ(X_i−a_i+b_i)) = exp(a_i(e^θ−1−θ)+b_i(e^{−θ}−1+θ)) ≤ e^{σ_i²θ²} for |θ| ≤ 1, and σ_i² ≤ t⟨v(λ)⟩. (c) p_τ(n) = e^{−τ}Σ_{N≥|n|₁}(τ^N/N!)P(S_N = n), S the discrete time walk; this gives the first bound. p_τ(n) = e^{−τ}∏_iI_{|n_i|}(τ/d) with the Bessel functions I_m, I_{m+1} ≤ I_m (m ≥ 0) and I_{m−1}(u) = I_{m+1}(u)+(2m/u)I_m(u) ≤ (1+2m/u)I_m(u) (m ≥ 1): a step that increases |n_i| gives a factor ≤ 1, a step that decreases it a factor ≤ 1+2d|n_i|/τ. The last bound follows from ∂_τp_τ = Δp_τ. (d) The i-th coordinate of X^λ−X'^λ is a symmetric walk with total rate 2cosh(λ_i)/d ≥ 2/d; its probability to be at 0 is (2π)^{−1}∫exp(−(2r cosh(λ_i)/d)(1−cos θ))dθ, which is decreasing in |λ_i|. ∎

In particular Ê e^{β²ℒ(X^λ,X'^λ)} = Σ_kβ^{2k}(∫₀^∞P(X^λ_r = X'^λ_r)dr)^k ≤ (1−β²G)^{−1} for walks on [0,∞), and the same for finite intervals.

### 5.2 (W1), (W2), (W3) for the lattice

**Proposition 5.2.** Let β² < 1/G. There are q > 1, θ > 0, C, C_u, C_Λ such that for all s < t, z, w ∈ ℤ^d, T = t−s, λ ∈ ℝ^d, τ > 0 (Z^{±,τ}_{·,λ} the partition functions of the walk X^λ that starts at (z,s), resp. ends at (w,t), on an interval of length τ):
(W1) Ê e^{qβ²ℒ(X,X')} ≤ C for independent bridges X, X' from (z,s) to (w,t) and for independent copies of X^λ. In particular E(𝒵^{w,t}_{z,s})² ≤ C, E(Z^{±,τ}_{·,λ})² ≤ C.
(W2) If T ≥ 16, |λ| ≤ Λ: E|𝒵^{w,t}_{z,s}−Z^{+,√T}_{z,s,λ}Z^{−,√T}_{w,t,λ}| ≤ C_Λ(T^{−θ}+|v(λ)−(w−z)/T|^θ).
(W3) E(𝒵^{w,t}_{z,s})^{−u}, E(Z^{±,τ}_{·,λ})^{−u} ≤ C_u for all u < ∞.
*Proof.* **(W1)** Let h_t(x) := p_t(x)², (h⋆g)_T(n) := ∫₀^TΣ_zh_r(z)g_{T−r}(n−z)dr. For bridges from 0 to n of length T, Êℒ^k/k! = h^{⋆(k+1)}_T(n)/h_T(n). Let b_k := sup_{T>0,n}h^{⋆k}_T(n)/h_T(n). *Claim: for every ϵ > 0 there are T₀, C₃ with* b_{k+1} ≤ max{T₀^k/k!,(G+ϵ)b_k+C₃G^k}. For T ≤ T₀ use ℒ ≤ T. Let T > T₀, v(λ) = n/T. Tilting does not change the bridge: h^{⋆k}_T(n)/h_T(n) is the same expression for h^λ := (p^λ)². Split h^{⋆(k+1)}_T(n) = ∫₀^TΣ_zh_r(z)h^{⋆k}_{T−r}(n−z)dr at r = T−K, 2K ≤ T₀.
*r > T−K.* By 5.1(a) p^λ_r(z) ≤ Cp^λ_T(n) for r ≥ T/2, so this part, divided by h_T(n), is ≤ C∫₀^∞Σ_w(h^λ)^{⋆k}_{r'}(w)dr' = C(∫₀^∞P(X^λ_r = X'^λ_r)dr)^k ≤ CG^k.
*r ≤ T−K.* Here h^{⋆k}_{T−r} ≤ b_kh_{T−r}, so this part, divided by h_T(n), is ≤ b_k∫₀^{T−K}P(X_r = X'_r)dr for two bridges X, X', and P(X_r = X'_r) = Σ_zp^λ_r(z)²p^λ_{T−r}(n−z)²/p^λ_T(n)². By 5.1(a),(d) this is ≤ (1+o(1))p_{2r}(0) for r ≤ K', ≤ Cr^{−d/2} for r ≤ T/2, and ≤ C(T−r)^{−d/2} for r ≥ T/2. So the integral is ≤ (1+o(1))G+CK'^{1−d/2}+CK^{1−d/2} ≤ G+ϵ for suitable K', K, T₀. The claim follows. Let C₄ ≥ max{1,C₃,sup_k(T₀/G)^k/k!}. By induction b_{k+1} ≤ C₄(k+1)(G+ϵ)^k. If qβ²(G+ϵ) < 1, then Ê e^{qβ²ℒ} = Σ_k(qβ²)^kÊℒ^k/k! ≤ Σ_k(qβ²)^kb_{k+1} < ∞. The walks X^λ were treated after Lemma 5.1.
**(W2)** Let K := √T, J := (s+K,t−K), X the bridge. As ℒ ≥ 0, ‖F_β[X]−F_β[X^J]‖₂² = Ê[e^{β²ℒ}−e^{β²ℒ_{J^c}}] ≤ β²Ê[ℒ_Je^{β²ℒ}] ≤ C(Êℒ_J^{q'})^{1/q'} ≤ C(Êℒ_J)^{1/(2q')}, 1/q+1/q' = 1, since all moments of ℒ are bounded. By the bounds above (with v(λ') = (w−z)/T; for T ≤ T₀ the claim is trivial) Êℒ_J ≤ CK^{1−d/2} ≤ CK^{−1/2}. It remains to compare path laws, as E Φ_β = 1. Put v := (w−z)/T = v(λ'); we may assume |v−v(λ)| ≤ 1, so |λ'| ≤ Λ+d. The law of X^J has with respect to the pair of independent walks with tilt λ' (from (z,s), and to (w,t), on intervals of length K) the density p^{λ'}_{T−2K}(w'−x')/p^{λ'}_T(w−z), x', w' the inner end points. Here w'−x' = (T−2K)v+ξ, E|ξ|² ≤ C_ΛK. By 5.1(a) the L¹-norm of this density minus 1 is ≤ C_Λ(K/T+T^{−1/2}) ≤ C_ΛT^{−1/2}. The relative entropy of the path laws with tilts λ' and λ on an interval of length K is ≤ C_ΛK|λ−λ'|², so by Pinsker's inequality the change λ' → λ costs ≤ C_ΛK^{1/2}|v−v(λ)|; conclude as in the proof of (W2) in Section 3.
**(W3)** Let F := F_β[X], X one of the paths in (W1). As in (b) of the proof of (W3) in Section 3 let F^{(n)} be the conditional expectation given n orthonormal Gaussian coordinates ξ of the noise, F^{(n)} = Ê exp(βV_X·ξ−½β²|V_X|²), μ^{(n)} its Gibbs measure, O_n := |μ^{(n)}[V_X]|². Then E(F^{(n)})² ≤ E F² ≤ C and E F^{(n)} = 1, so P(F^{(n)} ≥ ½) ≥ c. Furthermore E[(F^{(n)})²O_n] = Ê[(V_X·V_{X'})e^{β²V_X·V_{X'}}] ≤ C+CÊ e^{qβ²V_X·V_{X'}} = C+CE(F^{(n)}_{√qβ})² ≤ C+CE F_{√qβ}² = C+CÊ e^{qβ²ℒ} ≤ C. So E[O_n;F^{(n)} ≥ ½] ≤ C, and for a constant A the set 𝒜 := {F^{(n)} ≥ ½, O_n ≤ A} has probability ≥ c/2. By (3.3) and the Gaussian isoperimetric inequality (P(dist(ξ,𝒜) > r₀(c)+r) ≤ e^{−r²/2}) all negative moments of F^{(n)} are bounded uniformly; let n → ∞. ∎

### 5.3 Crude bounds, version of the kernel

**Lemma 5.3.** 𝒵^{y,t}_{x,s} has a version that is continuous in (s,t), s < t, and positive. Almost surely (0) holds for all s < r < t, x, y, and for all j ∈ ℕ, ε > 0 and all z = (x,s,y,t) with t−s ≥ 1/j
  (5.5) −C_{j,ε}(ω)−ε ln⟨z⟩ ≤ ln 𝒵^{y,t}_{x,s} ≤ C_j(ω)+m₀ln⟨z⟩, m₀ := 2d+4.
Moreover for fixed 0 < T₀ < T₁, all q and all x, y, s₀: ‖sup(𝒵^{y,t}_{x,s})^{±1}‖_q ≤ C(q,T₀,T₁)⟨y−x⟩², the supremum over s, t ∈ [s₀,s₀+T₁], t−s ≥ T₀.
*Proof.* For times in a bounded interval ℒ is bounded, so all positive and negative moments are bounded (as in Lemma 1.1). For fixed x, y, s < s' = s+h: Z^{y,t}_{x,s}−Z^{y,t}_{x,s'} = (Z^{x,s'}_{x,s}−1)Z^{y,t}_{x,s'}+Σ_{x'≠x}Z^{x',s'}_{x,s}Z^{y,t}_{x',s'} has an L^q-norm ≤ Ch^{1/2}; similarly for t and for 1/Z. Kolmogorov's criterion gives the continuous positive version. For rational times (0) holds a.s.; hence for all s < s' < t (by continuity) Z^{y,t}_{x,s} ≥ Z^{x,s'}_{x,s}Z^{y,t}_{x,s'}, and Z^{x,s'}_{x,s} ≥ exp(−(1+½β²)(s'−s)+β(W^x_{s'}−W^x_s)), the contribution of the path without jumps; similarly for t. Let n := y−x and let S, S' be intervals of length δ ≤ 1/(4j) for s and t, with t−s ≥ 1/j for some s ∈ S, t ∈ S', where δ ≤ c_j/⟨n⟩ is so small that p_{t−s}(n) changes at most by a factor 4 on the δ-neighbourhood (5.1(c)). Then sup_{S×S'}𝒵^{y,t}_{x,s} ≤ C𝒵^{y,sup S'}_{x,inf S}e^{βω}, inf_{S×S'}𝒵^{y,t}_{x,s} ≥ c𝒵^{y,inf S'}_{x,sup S}e^{−βω}, ω := osc_SW^x+osc_{S'}W^y. A unit square of times is covered by ≤ C_j⟨n⟩² such pairs. This gives the last statement of the lemma, and with (W1), (W3) and Hölder's inequality E sup_Q𝒵^{3/2} ≤ C_j⟨n⟩², E sup_Q𝒵^{−q} ≤ C_{j,q}⟨n⟩² for unit squares Q of times. As (3/2)m₀−2 > 2d+2, (5.5) follows from the Borel–Cantelli lemma. By (5.5) and the decay of p, both sides of (0) are continuous in the times, so (0) holds for all times. ∎

### 5.4 Mixing

The velocity of (x,s) relative to (0,t₀) is again V := −x/(t₀−s). For base points b = (y₁,t₁) put r_b(x,s) := Z^{y₁,t₁}_{x,s}/Z^{0,t₀}_{x,s}.

**Proposition 5.4.** For all ϖ, Λ, C₀ there are c > 0, T₁ such that for T ≥ T₁, t₀ ∈ ℤ, |λ| ≤ Λ, and integers s, s' ∈ [t₀−8T,t₀−2T], x, x' ∈ ℤ^d with |V−v(λ)|, |V'−v(λ)| ≤ T^{−1/2}
  P(sup_b|ln r_b(x,s)−ln r_b(x',s')| > T^{−c}) ≤ T^{−C₀}, the supremum over b = (y₁,t₁), |y₁| ≤ ϖ, |t₁−t₀| ≤ ϖ, t₁ ∈ ℝ.
*Proof.* This is the proof of Proposition 4.2 with b₂ := (0,t₀) and the following changes. Instead of a shear we multiply all kernels Z^{y,t}_{x,s} by exp(λ·(y−x)−H(λ)(t−s)), that is, p is replaced by p^λ; the polymer measures do not change and ln r_b changes by a quantity independent of (x,s). Put N_i := {z ∈ ℤ^d : |z+2^iv(λ)| ≤ C_*2^{i/2}}, A_i := Z^{+,√T_i}_{·,λ}, M_i := Z^{−,√T_i}_{·,λ}; integrals become sums.
(a) For z ∈ N_i, z' ∈ N_{i−1}: |(z'−z)/T_i−v(λ)| ≤ 4C_*2^{−i/2}. So (W2) gives E|𝒵_i(z,z')−A_i(z)M_i(z')| ≤ e_i → 0. With (W1) (p = 2), (W3) the proof is the same.
(b) By 5.1(a), c(C_*,Λ)T_i^{−d/2} ≤ p^λ_{T_i}(z'−z) ≤ C_ΛT_i^{−d/2} for z ∈ N_i, z' ∈ N_{i−1}, i ≥ i₀. So the overlap of OK points is ≥ c_* := c(C_*,Λ)/(16C_Λ).
(c) (4.2) holds with p^λ. For P_free: the law of the bridge from (x,s) to (0,t₀) on [θ_{i₁},t₀] has with respect to the backward walk with tilt λ from (0,t₀) the density p^λ_{θ_{i₁}−s}(z_{i₁}−x)/p^λ_{t₀−s}(−x) ≤ C, because |−x−(t₀−s)v(λ)| = (t₀−s)|V−v(λ)| ≤ 8T^{1/2}. For the backward walk ẑ_i := 2^{−i/2}(z_i+2^iv(λ)) is a sum 2^{−i/2}Σ_{j≤i}ξ_j of independent centred variables with E exp(2^{−j/2}c|ξ_j|) ≤ C_Λ; since Σ_i|ẑ_i| ≤ CΣ_j2^{−j/2}|ξ_j|, E exp(c₂Σ_i|ẑ_i|) ≤ C₂^{n+1}. Hence P_free(∩_{I₁}far_i) ≤ CC₂^{n+1}e^{−c₂C_*|I₁|}, which is all that is used.
(d) does not change.
(e) Let R̂(z) := sup_b(r̂_b(z)+1/r̂_b(z)), r̂_b(z) = Z^{y₁,t₁}_{z,θ}/Z^{0,t₀}_{z,θ}, θ = t₀−2^{i₀−1}. By 5.1(c) the quotient p_{t₁−θ}(y₁−z)/p_{t₀−θ}(−z) and its inverse are ≤ C(i₀)^{1+|z|}, so by the last statement of Lemma 5.3 E[Z^{0,t₀}_{z,θ}R̂(z)^q] ≤ C(q,i₀)^{1+|z|}p_{t₀−θ}(−z), and by 5.1(a) p^λ_{θ−s}(z−x) ≤ C(i₀)p^λ_{t₀−s}(−x). So E[Z^{0,t₀}_{x,s}∫R̂^qd𝒫^x] ≤ C(q,i₀)p_{t₀−s}(−x), as p_{t₀−θ}(−z) decays faster than exponentially. The end of the proof is unchanged and gives the bound for all b at the same time. ∎

**Lemma 5.5.** Almost surely for every K ∈ ℕ, with some c = c(K) > 0, T(ω,K) < ∞: if T ≥ T(ω,K), t₀ ∈ ℤ, |t₀| ≤ T^K, |y₁| ≤ K, |t₁−t₀| ≤ K, (x,s), (x',s') ∈ ℤ^d×ℝ, t₀−s, t₀−s' ≥ 2T, |V|, |V'| ≤ K, |V−V'| ≤ ½T^{−1/2}, then |ln r_b(x,s)−ln r_b(x',s')| ≤ T^{−c}, b = (y₁,t₁).
*Proof.* For T = 2^k and integers s, s' ∈ [t₀−8T,t₀−2T] there are ≤ T^{C(K)} cases; use Proposition 5.4 with v(λ) = V, C₀ = C(K)+1 and Borel–Cantelli. (As in Lemma 4.3 one can use T/2 instead of T in the proposition; this gives room for |V−V'| ≤ T^{−1/2} and for distances in [T,9T].) *Non-integer s.* Let t₀−s ∈ [2T,8T], s⁺ := ⌈s⌉+1. By (5.5) and 5.1(c) the polymer from (x,s) to (0,t₀) satisfies P(X_{s⁺} = x+k) ≤ C(ω)(T^K⟨k⟩)^CC_K^{1+|k|₁}p_{s⁺−s}(k), p_{s⁺−s}(k) ≤ 2^{|k|₁}/|k|₁!, and r_b(x+k,s⁺) ≤ C(ω)(T^K⟨k⟩)^CC_K^{1+|k|₁}. So in r_b(x,s) = Σ_kP(X_{s⁺} = x+k)r_b(x+k,s⁺) the terms with |k| > T^{1/4} contribute ≤ e^{−T^{1/4}}, while r_b ≥ T^{−C(K)}. For |k| ≤ T^{1/4} the velocity of (x+k,s⁺) is V+O(T^{−3/4}). So r_b(x,s) agrees with the values at integer times up to a factor 1+O(T^{−c}). Distances larger than 8T are treated by a dyadic sequence of points as in Lemma 4.3 (positions rounded to ℤ^d, which changes velocities by O(1/T)). ∎

### 5.5 Displacement, tails, growth

*ω is fixed in the event of probability one of Lemmas 5.3 and 5.5.* Lemma 4.5 holds without change.

**Lemma 5.6.** There is C_* = C_*(ω): if v = (y−x)/(t−s), D ≥ ⟨v⟩², D^{1/2} ≥ C_*(1+ln⟨(v,y,t)⟩), t−s ≥ 2D, then the polymer from (x,s) to (y,t) satisfies |(y−X_{t−D})/D−v| ≤ 7⟨v⟩^{1/2}D^{−1/4} with probability ≥ ½.
*Proof.* Notation E_j, x_j, V_j, D_j as in Lemma 4.4. If |D_i| ≤ ⟨v⟩^{1/2}E_i^{3/4} for i ≥ j, then |V_j−v| ≤ 7⟨v⟩^{1/2}E_j^{−1/4} ≤ 7. Given x_{j+1}, the bridge has with V_{j+1} = v(λ') the probabilities P(D_j = u) = p^{λ'}_{E_j}(E_jV_{j+1}+u)p^{λ'}_{E_j}(E_jV_{j+1}−u)/p^{λ'}_{2E_j}(2E_jV_{j+1}) ≤ Cp^{λ'}_{E_j}(E_jV_{j+1}+u) by 5.1(a) (for j = J similarly with (x,s) and v(λ') = v). By 5.1(b), for u₀ := ⟨v⟩^{1/2}E_j^{3/4}, min{u₀²/(E_j⟨V_{j+1}⟩),u₀} ≥ cE_j^{1/2}. By (5.5) the polymer has an additional factor ≤ C(ω)(E_j⟨(v,y,t)⟩⟨u⟩)^C. So P(|D_j| > u₀) ≤ C(ω)(E_j⟨(v,y,t)⟩)^Ce^{−cE_j^{1/2}}; sum over j. ∎

**Lemma 5.7 (tails).** For y₁, y₂ ∈ ℤ^d, t₁ < t₂ there are S, C, c > 0 with Z^{y₁,t₁}_{x,s}/Z^{y₂,t₂}_{x,s} ≤ Ce^{−c|x/s|} for all s ≤ −S, x ∈ ℤ^d.
*Proof.* Let V := x/s, v₁ := (y₁−x)/(t₁−s) = V+O(⟨V⟩/|s|), δ := t₂−t₁, k := y₂−y₁. By 5.1(c), for τ ≥ 1, n ∈ ℤ^d
  (5.6) p_τ(n)/p_{τ+δ}(n+k) ≤ e^δ(1+δ/τ)^{−|n|₁}(1+2d(|n|+|k|)/τ)^{|k|₁} ≤ Ce^{−c|n|/τ}.
Let D := C₁⟨V⟩², C₁ = C₁(ω) large. If |s| ≥ 4D, use Lemma 4.5 with θ := t₁−D and G₁ := {z : |(y₁−z)/D−v₁| ≤ 7} (Lemma 5.6): for z ∈ G₁ (5.6) with τ = D, n = y₁−z gives ≤ Ce^{−c|V|}, and the 𝒵-factors ≤ C⟨V⟩^C. If |s| < 4D, use (5.6) with τ = t₁−s, n = y₁−x directly; the 𝒵-factors are ≤ C⟨(x,s)⟩^C ≤ C⟨V⟩^C. ∎

**Lemma 5.8 (growth).** Let m := 13(m₀+1), λ ∈ ℝ^d, L := ⟨(v(λ),y,t)⟩, −s ≥ C(ω)L^{12}, |x/s−v(λ)| ≤ L^{−2}. Then |ln(Z^{y,t}_{x,s}/Z^{0,0}_{x,s})+λ·y−H(λ)t| ≤ C(ω)+m ln L.
*Proof.* Let D₀ := C₁(ω)L^{12}, θ := −D₀. As in Lemma 4.7, by Lemma 5.6 one can take G₁, G₂ consisting of points z = −D₀v̂ with v̂ = v(λ)+O(L^{−2}). Let v̂ = v(λ̂); |λ̂−λ| ≤ CL^{−2}. Then
  p_{D₀+t}(y−z)/p_{D₀}(−z) = e^{−λ̂·y+H(λ̂)t}p^{λ̂}_{D₀+t}(y−z)/p^{λ̂}_{D₀}(−z).
−z is the mean of X^{λ̂}_{D₀}, and y−z differs from the mean of X^{λ̂}_{D₀+t} by |y−tv̂| ≤ CL² ≤ D₀^{1/2}; so by 5.1(a) the last quotient is in [1/C,C]. |(λ̂−λ)·y| ≤ C and |H(λ̂)−H(λ)||t| ≤ CL|λ̂−λ||t| ≤ C, since ∇H = v. The 𝒵-factors have parameters ≤ C(ω)L^{13} and are controlled by (5.5). Use Lemma 4.5. ∎

### 5.6 Conclusions for file A4

**(0)**: Lemma 5.3. **(ii)**: by Lemma 5.5 with t₀ = 0, Z^{y,t}_{x,s}/Z^{0,0}_{x,s} converges as s → −∞, x/s → v(λ), uniformly for (λ,y,t) in compact sets; the limit 𝒦_λ(y,t) is positive, 𝒦_λ(0,0) = 1, continuous in t as a uniform limit of continuous functions, and |ln 𝒦_λ(y,t)−ln 𝒦_{λ'}(y,t)| ≤ T^{−c} for |v(λ)−v(λ')| ≤ ¼T^{−1/2}, so it is continuous in (λ,t). **(i)**: the growth bound is Lemma 5.8. *Solution property:* Z^{y,t}_{x₀,s₀}/Z^{0,0}_{x₀,s₀} = Σ_x(Z^{x,s}_{x₀,s₀}/Z^{0,0}_{x₀,s₀})Z^{y,t}_{x,s} with x₀/s₀ → v(λ). For |x| ≤ |s₀|^{1/13} and |x₀/s₀−v(λ)| ≤ C/|s₀| the bracket is ≤ C⟨x⟩^me^{|λ||x|} (Lemma 5.8); for all x it is ≤ C|s₀|^C⟨x⟩^CC^{|x|} by (5.5), 5.1(c); and Z^{y,t}_{x,s} ≤ C⟨x⟩^CC^{|x|}/|x|₁!. Dominated convergence gives
  (5.7) 𝒦_λ(y,t) = Σ_x𝒦_λ(x,s)Z^{y,t}_{x,s}, s < t.
*Law of large numbers:* since e^{−λ·x+H(λ)s}p_{t−s}(y−x) = e^{−λ·y+H(λ)t}p^λ_{t−s}(y−x), by the growth bound, (5.5) and 5.1(b), Σ_{|x/s−v(λ)|>η}𝒦_λ(x,s)Z^{y,t}_{x,s} → 0 as s → −∞. **(iii)**: as in Section 4.5. λ_s is the image of u(x,s)Z^{0,t₁}_{x,s} under x ↦ x/s; Lemma 5.7 gives ∫_{|v|≥K}Ψ_sdλ_s ≤ Ce^{−cK}u(0,t₂); a weak limit on the space of velocities is transported to λ ∈ ℝ^d by the homeomorphism v ↦ λ. Uniqueness as in 4.5 by (5.7) and the law of large numbers. **(iv)**: as in Section 4.5, with 𝒦_λ(x,t₁) ≥ ce^{−λ·x}⟨x⟩^{−m} locally uniformly in λ.

**(v)** With s = −T, x = −Tv(b)+z: e^{−b·x}p_{T+t}(y−x) = e^{−b·y+H(b)(T+t)}p^b_{T+t}(y−x). Let ψ(r) ≤ εr+C_ε. By 5.1(b) and (5.5) the part |z| > ηT of u_T(y,t) is ≤ C_εT^Cexp(H(b)T+ε|v(b)|T)Σ_{|z|>ηT}⟨z⟩^Ce^{ε|z|}p^b_{T+t}(y−x) ≤ C_εT^Cexp(H(b)T+ε|v(b)|T−c_ηT), c_η = c_η(b) > 0, for ε ≤ ε(η,b), whereas u_T(0,0) ≥ c_εT^{−C}exp(H(b)T−ε|v(b)|T). So only |x/s−v(b)| ≤ η matters, and (ii) and the continuity of 𝒦 give (v), as in 4.5.

**(vi)** Let T := t−s, γ := (3+σ)/4, x = −Tv(b)+z. As e^{−b·x}p_T(y−x) = e^{−b·y+H(b)T}p^b_T(y−x), by 5.1(b) and (5.5) the part |z| > T^γ of u(y,t) is ≤ T^Ce^{H(b)T−b·y}Σ_{|z|>T^γ}⟨z⟩^Cexp(C(T^σ+|z|^σ))p^b_T(y−x) ≤ exp(H(b)T−b·y−cT^{2γ−1}), 2γ−1 > σ, and u(y,t) ≥ T^{−C}exp(H(b)T−b·y−CT^σ). For |z| ≤ T^γ the velocities relative to (0,t₀), t₀ := ⌊t⌋, differ from v(b) by ≤ 2T^{γ−1}. Lemma 5.5 with T₁ := T^{2(1−γ)}/64 and the base points (y,t), (0,t) (two quotients with the same denominator Z^{0,t₀}) gives, exactly as in 4.5, ln[u(y,t)/u(0,t)] = ln[Z^{y,t}_{x_b,s}/Z^{0,t}_{x_b,s}]+o(1) with x_b ∈ ℤ^d next to −Tv(b), and the same for 𝒦_b instead of u. ∎

## 6. File A5: Poissonian forcing

λ = e^β−1 > 0. For a path X in ℝ^d (possibly † on a set of times) V(X) := {(r,z) : X_r ≠ †, z ∈ U(X_r)}, |V(X)| = Leb{X ≠ †}, Φ(X) := exp(βη(V(X))−λ|V(X)|), F[X] := ÊΦ(X). E Φ(X)^q = exp((e^{qβ}−1−qλ)|V(X)|), in particular E Φ(X) = 1, and E[Φ(X)Φ(X')] = exp(λ²I(X,X')), I(X,X') := |V(X)∩V(X')| = ∫v₀(X_r−X'_r)dr. The conditional expectation of Φ(X) given η outside the time set J is Φ(X^J). The law of η is invariant under shears (r,z) ↦ (r,z+a(r−s₀)). Kernels Z^{y,t}_{x,s} are also used for real times s < t; the claims concern integer times. ρ₀ is the radius of U(0).

### 6.1 Overlaps

**Lemma 6.1.** Let 0 ≤ κ < γ_d. There is C < ∞ such that for all T > 0
(a) Ê e^{κI(X,X')} ≤ C for independent copies X, X' of a Brownian bridge of length T, or of a (forward or backward) Brownian motion with drift on an interval of length T;
(b) ÊI_J(X,X') ≤ CK^{1−d/2} for bridges of length T and J = (K,T−K).
*Proof.* (b) X−X' is √2 times a bridge from 0 to 0, so Ê v₀(X_r−X'_r) ≤ C min(r,T−r)^{−d/2}. (a) For Brownian motions X−X' is √2B from 0 (or its time reversal), and the bound is h₀(κ) := E exp(κ∫₀^∞v₀(√2B_r)dr) < ∞. For bridges let K_tf(x) := E_x[exp(κ∫₀^tv₀(Y_r)dr)f(Y_t)], Y = √2B started at x, be the Feynman–Kac semigroup of Δ+κv₀, with the continuous symmetric kernel K_t(x,y). Then Ê e^{κI(X,X')} = K_T(0,0)(4πT)^{d/2}. *Step 1.* The Fourier transform of v₀ = 1_{U(0)}∗1_{U(0)} is |1̂_{U(0)}|² ≥ 0 and integrable, so E∏_iv₀(x+ξ_i) ≤ E∏_iv₀(ξ_i) for centred Gaussian vectors (ξ_i). Expanding the exponential, K_t1(x) ≤ K_t1(0) ≤ h₀(κ) for all x, t. So K_t has norm ≤ h₀(κ) on L^∞, by symmetry on L¹, and by interpolation on L², for all t. *Step 2.* Apply Step 1 to κ' ∈ (κ,γ_d): the self-adjoint semigroup of Δ+κ'v₀ is bounded on L² uniformly in t, so Δ+κ'v₀ ≤ 0, i.e. κ'∫v₀g² ≤ ‖∇g‖₂² for g ∈ H¹. *Step 3.* Let 0 ≤ f ∈ L¹∩L², ‖f‖₁ = 1, g_t := K_tf. Then ‖g_t‖₁ ≤ h₀(κ) and
  (d/dt)‖g_t‖₂² = −2(‖∇g_t‖₂²−κ∫v₀g_t²) ≤ −2(1−κ/κ')‖∇g_t‖₂² ≤ −c‖g_t‖₂^{2+4/d}
by Nash's inequality ‖g‖₂^{2+4/d} ≤ C‖∇g‖₂²‖g‖₁^{4/d}. Hence ‖g_t‖₂² ≤ Ct^{−d/2}, and K_{2t}(x,y) = ∫K_t(x,z)K_t(z,y)dz ≤ Ct^{−d/2} for all x, y. For (x,y) = (0,0) this is (a). ∎

### 6.2 (W1), (W2), (W3) for Poissonian forcing

**Proposition 6.2.** Let λ² < γ_d. Then (W1) with p = 2, (W2) and (W3) hold as in file A3 (for all a ∈ ℝ^d, bridges and drifted motions on real time intervals), 𝒵, Z^{±,τ} formed with Φ.
*Proof.* Fix q > 1 with qλ² < γ_d. **(W1)**: E F[X]² = Ê e^{λ²I} ≤ C. **(W2)**: With J = (s+K,t−K), K = √T, ‖F[X]−F[X^J]‖₂² = Ê[e^{λ²I}−e^{λ²I_{J^c}}] ≤ λ²Ê[I_Je^{λ²I}] ≤ C(ÊI_J)^{c} ≤ CT^{−c'} as in Proposition 5.2. The comparison of the laws of X^J and of the two drifted pieces is the one in Section 3; it only uses E Φ = 1. **(W3)**: Let X be one of the paths. Let Q_R ↑ ℝ×ℝ^d be bounded boxes, F_R := E[F|η∩Q_R] = Ê exp(βη(V(X)∩Q_R)−λ|V(X)∩Q_R|), μ_{R,η} its Gibbs measure, w_{R,η}(ζ) := μ_{R,η}(ζ ∈ V(X)), S_R(η) := Σ_{ζ∈η∩Q_R}w_{R,η}(ζ)². Then E F_R = 1, E F_R² ≤ C, and by the Mecke formula, with I_R := |V(X)∩V(X')∩Q_R| ≤ I,
  E[F_R²S_R] = E ÊÊ'[Φ_R(X)Φ_R(X')η(V(X)∩V(X')∩Q_R)] = e^{2β}Ê[I_Re^{λ²I_R}] ≤ C.
So for constants c > 0, C₂ the event 𝒜 := {F_R ≥ ½, S_R ≤ C₂} has probability ≥ c. For two configurations η, η' in Q_R, as adding points increases F_R, and by Jensen's inequality,
  (6.1) ln F_R(η) ≥ ln F_R(η∩η') = ln F_R(η')+ln μ_{R,η'}[e^{−β(η'∖η)(V(X))}] ≥ ln F_R(η')−βΣ_{ζ∈η'∖η}w_{R,η'}(ζ).
Divide Q_R into small cells B₁,…,B_n; η is the vector of the independent components η∩B_i. For a measurable set 𝒢 let d_T(η',𝒢) := sup_{|α|₂≤1}inf_{η∈𝒢}Σ_iα_i1{η∩B_i ≠ η'∩B_i}; Talagrand's inequality for the convex distance says P(𝒢)P(d_T(·,𝒢) ≥ r) ≤ e^{−r²/4}. Let 𝒢 := {ln F_R ≤ −ln 2−r}. For η' ∈ 𝒜 with at most one point in each cell take α_i := C₂^{−1/2}Σ_{ζ∈η'∩B_i}w_{R,η'}(ζ), so |α|₂² = S_R(η')/C₂ ≤ 1. By (6.1), r ≤ βC₂^{1/2}Σ_iα_i1{η∩B_i ≠ η'∩B_i} for all η ∈ 𝒢, that is d_T(η',𝒢) ≥ r/(βC₂^{1/2}). Refining the cells we get P(𝒜)P(𝒢) ≤ exp(−r²/(4β²C₂)). So E F_R^{−u} ≤ C_u uniformly in R and X; let R → ∞ (martingale convergence, Fatou). ∎

### 6.3 Local estimates, continuity, crude bounds

**Lemma 6.3.** (a) 𝒵^{y,t}_{x,s} ≥ e^{−λ(t−s)} for all s < t, x, y and all η.
(b) Let q < ∞, T₁ ∈ ℕ. For cubes Q, Q' of side length 2 and integers k < l ≤ k+T₁, ‖sup_{x∈Q,y∈Q'}Z^{y,l}_{x,k}‖_q ≤ Ce^{−c dist(Q,Q')²}, C, c > 0 depending on q, T₁, d, β.
(c) Almost surely, for all integers k < l, 𝒵^{y,l}_{x,k} is finite and continuous in (x,y) ∈ ℝ^{2d}. (0) holds for all these η, for all x, y.
(d) Let m₀ := d+2. Almost surely for all ε > 0, all integers k < l and all x, y, with z = (x,k,y,l): −C_ε(η)−ε ln⟨z⟩ ≤ ln 𝒵^{y,l}_{x,k} ≤ C(η)+m₀ln⟨z⟩.
*Proof.* (a) η ≥ 0. (b) By Minkowski's inequality (6.2) ‖Z^{y,t}_{x,s}‖_q ≤ Cp_{t−s}(y−x) for fixed x, y and real s < t ≤ s+T₁. Let Q = x₀+[−1,1]^d, Q₃ := x₀+[−3,3]^d, N := η((k,k+½]×(Q₃+U(0))), x ∈ Q, and let τ be the exit time of X from Q₃. As long as X stays in Q₃ it collects at most N points. The law of (τ,X_τ) on {τ < k+½} has a density ≤ C with respect to dr times the surface measure of ∂Q₃, uniformly in x ∈ Q: on a face {w_i = x_{0,i}±3} it is at most the density a(2πr³)^{−1/2}e^{−a²/(2r)}, a ≥ 2, of the passage time of the i-th coordinate times the density ≤ (2πr)^{−(d−1)/2} of the other coordinates (r is the time elapsed), by the independence of the coordinates. So by the strong Markov property
  (6.3) sup_{x∈Q}Z^{z,k+1/2}_{x,k} ≤ Ce^{βN}(1_{Q₃}(z)+∫_k^{k+1/2}∫_{∂Q₃}Z^{z,k+1/2}_{w,r}dw dr).
N has all exponential moments; by Hölder's inequality, (6.2) and ∫₀^{1/2}∫_{∂Q₃}p_r(z−w)dw dr ≤ Ce^{−c|z−x₀|²} the L^q-norm of the left side is ≤ Ce^{−c|z−x₀|²}. The same holds at the end point by time reversal. Decompose Z^{y,l}_{x,k} at the times k+½ and l−½ and use independence and Minkowski's inequality.
(c) Let Z^{(R)} be the part of Z^{y,l}_{x,k} of the paths that leave [−R,R]^d. The proof of (b) with the additional restriction to such paths (in the first, second or third time interval) gives E sup_{x∈Q,y∈Q'}Z^{(R)} ≤ Ce^{−cR²} for R ≥ R(Q,Q'). So a.s. sup_{Q×Q'}Z^{(R)} → 0 as ℕ ∋ R → ∞ for all k, l and all Q, Q' of a countable cover. The part Z−Z^{(R)} of the paths that stay in the cube depends on finitely many points (r_i,z_i) of η, a.s. at different, non-integer times, and it equals e^{−λ(l−k)}E_x[∏_i(1+λ1{|X_{r_i}−z_i| ≤ ρ₀}); no exit; X_l ∈ dy]/dy, which is a continuous function of (x,y), because the transition density of Brownian motion killed outside a cube is continuous and bounded for times bounded away from 0. So Z is a locally uniform limit of continuous functions. (0) is the Markov property of the bridge and Tonelli's theorem, since Φ is multiplicative.
(d) Let Q ∋ x, Q' ∋ y be unit cubes. By a shear (the times are fixed integers) we may assume Q, Q' ⊂ [−C,C]^d. For l−k ≤ 4 use (a), (b). For l−k ≥ 5 decompose at the times k+1, l−1: by (b), (W1) and Minkowski's inequality ‖sup_{Q×Q'}Z^{y,l}_{x,k}‖₂ ≤ C(l−k)^{−d/2}, and by (a), (W3) and Jensen's inequality (restrict the inner points to the unit ball) ‖sup 1/Z^{y,l}_{x,k}‖_u ≤ C_u(l−k)^{d/2}. So E sup 𝒵² ≤ C, E sup 𝒵^{−u} ≤ C_u. The set of (Q,k,Q',l) has the dimension 2d+2 < 2m₀; use Borel–Cantelli. ∎

### 6.4 Mixing

r_b(x,s) := Z^{y₁,t₁}_{x,s}/Z^{0,t₀}_{x,s} for b = (y₁,t₁), and V = −x/(t₀−s), as before.

**Proposition 6.4.** For all ϖ, Λ, C₀ there are c > 0, T₁ such that for T ≥ T₁, t₀ ∈ ℤ, |a| ≤ Λ, integers s ∈ [t₀−8T,t₀−2T] and x ∈ ℝ^d with |V−a| ≤ T^{−1/2} there are events S_a(x,s), measurable in (x,η), with P(S_a(x,s)) ≥ 1−T^{−C₀} and: if S_a(x,s) and S_a(x',s') occur, then |ln r_b(x,s)−ln r_b(x',s')| ≤ T^{−c} for all b = (y₁,t₁), |y₁| ≤ ϖ, t₁ ∈ ℤ, |t₁−t₀| ≤ ϖ.
*Proof.* The proof of Proposition 4.2 applies with b₂ := (0,t₀); the times θ_i = t₀−2^i are integers, it uses (W1)–(W3), shears, the independence of the noise in disjoint time intervals and Gaussian transition densities. Only part (e) is changed: put R̂(z) := sup_b(r̂_b(z)+1/r̂_b(z)), r̂_b(z) := Z^{y₁,t₁}_{z,θ}/Z^{0,t₀}_{z,θ}. For each of the finitely many t₁, a shear that fixes the points at the time t₁ and moves z to 0, together with Lemma 6.3(a),(b), gives ‖sup_{|y₁|≤ϖ}(𝒵^{y₁,t₁}_{z,θ})^{±1}‖_q ≤ C(q,i₀) uniformly in z, so E[Z^{0,t₀}_{z,θ}R̂(z)^q] ≤ C(q,i₀)sup_bp_{t₀−θ}(z)(p_{t₁−θ}(y₁−z)/p_{t₀−θ}(z))^{±q} ≤ C(q,i₀)e^{−c(i₀)|z|²} for 2^{i₀} large depending on q, ϖ. Let S_a(x,s) be the event that (c) holds for (x,s) and ∫R̂^qd𝒫^x ≤ T^{qc₃/8}. On S_a(x,s)∩S_a(x',s') the end of the proof of 4.2 applies for all b. ∎

**Lemma 6.5.** Almost surely for every K ∈ ℕ, with some c = c(K) > 0, T(η,K) < ∞: if T ≥ T(η,K), t₀, t₁ ∈ ℤ, |t₀| ≤ T^K, |t₁−t₀| ≤ K, y₁ ∈ ℝ^d, |y₁| ≤ K, (x,s), (x',s') ∈ ℝ^d×ℤ, t₀−s, t₀−s' ≥ 2T, |V|, |V'| ≤ K, |V−V'| ≤ ½T^{−1/2}, then |ln r_b(x,s)−ln r_b(x',s')| ≤ T^{−c}, b = (y₁,t₁).
*Proof.* Let T = 2^k and let 𝒱_T be a lattice of mesh T^{−1/2}/(8d). For a ∈ 𝒱_T, |a| ≤ K+1, |t₀| ≤ T^K, s ∈ [t₀−8T,t₀−2T] let 𝓔(a,s,t₀) := {x : |V−a| ≤ T^{−1/2}, S_a(x,s) does not occur}. By Fubini E Leb 𝓔(a,s,t₀) ≤ CT^{d/2−C₀}. There are ≤ T^{C(K)} triples (a,s,t₀); so if C₀ is large depending on K, a.s. Leb 𝓔(a,s,t₀) ≤ T^{−C₀/2} for all of them and all T ≥ T(η). Let (x,s) and (x',s') be as in the lemma with t₀−s, t₀−s' ∈ [2T+1,8T], and a ∈ 𝒱_T, |V−a| ≤ ¼T^{−1/2}, |V'−a| ≤ ¾T^{−1/2}. The position x₁ at the time s+1 of the polymer from (x,s) to (0,t₀) has the density Z^{x₁,s+1}_{x,s}Z^{0,t₀}_{x₁,s+1}/Z^{0,t₀}_{x,s} ≤ C(η)T^{C'}e^{−|x₁−x|²/4} by 6.3(d), as p_{D−1}(x₁)/p_D(x) ≤ Ce^{|x||x₁−x|/D}; C' depends only on d, K. So P(x₁ ∈ 𝓔(a,s+1,t₀) or |x₁−x| > T^{1/4}) ≤ T^{C''−C₀/2}. By 6.3(d) r_b(x₁,s+1) ≤ C(η)T^{C''}e^{|x₁−x|²/8} (the Gaussian factor of r_b is ≤ exp(C_K(1+|V₁|²)), V₁ = V(x₁,s+1), |V₁| ≤ C_K+|x₁−x|/T) and r_b(x,s) ≥ T^{−C''}, C'' = C''(d,K). So in r_b(x,s) = E[r_b(x₁,s+1)] these x₁ contribute a relative error ≤ T^{−1} if C₀ is large. All other x₁ satisfy |V(x₁,s+1)−a| ≤ ¾T^{−1/2}+CT^{−3/4} ≤ T^{−1/2} and x₁ ∉ 𝓔(a,s+1,t₀). The same holds for (x',s'). By Proposition 6.4 all these values of r_b differ at most by factors e^{±T^{−c}}. This proves the lemma for these distances (with a smaller c); the general case follows with a dyadic sequence of points as in Lemma 4.3. ∎

### 6.5 Conclusions for file A5

*η is fixed in the event of probability one of Lemmas 6.3 and 6.5.* All times are integers. Lemmas 4.4–4.7 and their proofs hold for integer times and integers D, D₀, since they use only (0), the crude bounds and Gaussian kernels. **(0)** is Lemma 6.3. **(ii), (i)**, (4.3), (4.4) follow as in Section 4.5; 𝒦_v(y,k) is continuous in (v,y) as a locally uniform limit of the functions Z^{y,k}_{vs,s}/Z^{0,0}_{vs,s}, which are continuous by 6.3(c); m = 9(m₀+1).

**(iii)** Let u be a positive solution on {k < k₀}. If k₀ < ∞ put k₁ := k₀−2, otherwise k₁ := 0. In the existence proof of Section 4.5 with t₁ := k₁ one needs for given k an integer t₂ with max(k,k₁) < t₂ < k₀; it exists if k ≤ k₀−2. So there is μ with u(y,k) = ∫𝒦_v(y,k)μ(dv) for all k ≤ k₀−2. For the last time k = k₀−1, by (4.3) and Tonelli's theorem, u(y,k₀−1) = ∫u(x,k₀−2)Z^{y,k₀−1}_{x,k₀−2}dx = ∫μ(dv)∫𝒦_v(x,k₀−2)Z^{y,k₀−1}_{x,k₀−2}dx = ∫𝒦_v(y,k₀−1)μ(dv). Uniqueness as in Section 4.5.

**(iv), (v), (vi)** The proofs in Section 4.5 apply without change, in (vi) with t₀ := k, the base points (y,k), (0,k) and Lemma 6.5 (uniform in |y| ≤ ϖ) instead of Lemma 4.3. ∎

## 7. Special cases, degenerate cases, use of the hypotheses

1. **Trivial noise.** β = 0 (or φ = 0 a.e.): 𝒵 = 1 and the assertions are the classical representation of positive ancient solutions of the heat equation; 𝒦_v = e^{−v·y+½|v|²t}, on the lattice 𝒦_λ = e^{−λ·y+H(λ)t}. The measure μ in (iii) may be infinite and t₀ matters (example in Section 9 of report A).
2. **The number 1+2/d.** For p < 1+2/d the lower bound in Step 5 of Section 2 has the exponent 1−(p−1)d/2 > 0. For p > 1+2/d the sum Σ_kk^{−d(p−1)/2} in Lemma 3.2 converges. So the same number is what is available and what is needed. Without the strict inequality of Theorem A the sum would diverge logarithmically; the strict inequality is where β < β_c (and not only uniform integrability at β) is used.
3. **Role of φ ≥ 0** (and of β > 0 in file A5). It gives R ≥ 0, monotonicity of partition functions under the spine measure (2.4), and that adding points increases F in (6.1).
4. **d ≥ 3.** For d = 1, 2 and φ ≠ 0 there is no weak disorder phase; here d ≥ 3 is used through ∫^∞r^{−d/2}dr < ∞ and, in Section 3, through 1+2/d < 2.
5. **"For all velocities at once."** In (iii) the measures λ_s live on all velocities; the tail bounds (Lemmas 4.6, 5.7) need only polynomial crude bounds with an exponent that depends on d, because already a time of order (ln⟨V⟩)² before the base point the polymer has the right velocity up to O(1) with probability ≥ ½ (Lemma 4.4), whatever happened before, and only the environment in this short time interval enters the comparison. In report A the exponents had to be small; here not.
6. **Integer times in file A5.** With k₀ < ∞ the last time k₀−1 has no later time; (iii) at this time follows from the representation at the time k₀−2.
7. **Slope and velocity on the lattice.** In (iv)–(vi) of file A4 the slope b is the tilt, not the velocity: 𝒦_b has the velocity v(b) = ∇H(b). Tails in the velocity are only exponential (Lemma 5.7), which suffices for tightness.
8. **(W2) on the lattice** is claimed and used only for tilts in compact sets; its constant depends on Λ. (W1), (W3) are uniform in all tilts.
9. **Numerical sanity checks** (small scripts in a temporary directory, not needed for the proofs): the error in Lemma 5.1(a) times σ_i² was ≤ 0.11 for λ_i ∈ [0,5], t ∈ [3,1000]; the bound (d) in the proof of Proposition 4.2 held for 400 random chains; the derivative formulas in Lemma 3.4 and in part (b) of the proof of (W3) agreed with difference quotients to eight digits in a two-dimensional Gaussian example; for d = 3 the mean overlap of two lattice bridges of length T from 0 to (vT,0,0) was close to 2G for v = 0 and smaller for v > 0 (T ≤ 200), in agreement with the proof of (W1) in Section 5.
10. **Consistency of (iv) and (vi).** For f = 𝒦_b(·,s) both sides of (vi) are equal, since u = 𝒦_b by (4.3).

## 8. Imported facts

Used with the hypotheses stated here: Burkholder–Davis–Gundy inequality E sup|N|^p ≤ C_pE⟨N⟩^{p/2} for continuous local martingales N, N₀ = 0, 0 < p < ∞; Doob's inequalities; Nelson's hypercontractivity and reverse hypercontractivity (for exponents 1 < p' ≤ p, resp. −q₀ < u < 1; both follow from the Gaussian logarithmic Sobolev inequality by the computation in Lemma 1.1 of report A with p₀ = p', resp. p₀ = u); Gaussian isoperimetric inequality in ℝ^n (C. Borell; V. Sudakov, B. Tsirelson): P(ξ ∈ 𝒜) ≥ Φ(a) implies P(dist(ξ,𝒜) > r) ≤ 1−Φ(a+r); Kolmogorov's continuity criterion; Cameron–Martin formula; Gaussian integration by parts; de la Vallée-Poussin's criterion; Pinsker's inequality; Nash's inequality in ℝ^d; self-adjointness and the Feynman–Kac formula for Δ+κv₀, v₀ bounded and continuous; the recurrences of the Bessel functions I_m; Mecke's formula; Talagrand's convex distance inequality on product spaces (M. Talagrand, Publ. Math. IHÉS 81 (1995) 73–205, Theorem 4.1.1: ∫exp(¼d_T(·,𝒢)²)dP ≤ 1/P(𝒢)). These are standard textbook theorems; I quote them from memory and did not open the sources. Lemma 3.3 (Stein) is proved above.

## 9. Literature and disclosures

*(To be completed after the search.)*

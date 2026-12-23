Curated by Paata Ivanisvili

# Blind reconstruction (level 1, reader A): factorization formula for Brownian polymers in a Poisson environment (N215)

Input: only `blind_statements_A.md` of this folder and published papers (listed in §9; none of their results on polymers is used). Started 21 December 2026, 22:27 PT; final version 22:44 PT.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (all endpoints, tilted limits, rate (t−s)^{−(d−2)/(d+2)}) | **VALID** | §5 |
| Theorem 2 (untilted formula, extra error (\|y−x\|/(t−s))^{(d−2)/d}) | **VALID** | §6 |
| Consequences (a), (b) of Theorem 2 | **VALID** | §6 |
| Theorem 3 (limit c(a) > 0 along ballistic rays, C independent of a) | **VALID** | §7 |

All proofs are complete and self-contained; the only imported tools are textbook facts (Feynman–Kac, Brownian bridge, martingale convergence, Cameron–Martin, Nash's inequality). No correction of the statements is needed. The constant in Theorem 3 is

  c(a) = ⟨|ξ_aξ'_a − ξ_0ξ'_0|⟩, (ξ_a,ξ_0) = (Z^{∞,(a)}_{0,0}, Z^∞_{0,0}), (ξ'_a,ξ'_0) an independent copy of (Z^{0,0,(a)}_{−∞}, Z^{0,0}_{−∞}),

and c(a) ≥ ⟨|Z^{∞,(a)}_{0,0} − Z^∞_{0,0}|⟩ > 0.

**Route in five lines.** (1) The shear (r,z) ↦ (r, z − x − a(r−s)) preserves the law of η and reduces Theorem 1 to bridges from 0 to 0. (2) In the whole L² region the Feynman–Kac kernel of Δ + λ²v satisfies q_t(x,y) ≤ Ct^{−d/2} (ground state transform and Nash's inequality), so all second moments are bounded and interactions of the two replicas at times ≥ ℓ from the ends cost ℓ^{−(d−2)/2} in L²-norm squared. (3) After removing the environment at times in (ℓ, T−ℓ), the bridge is compared with two independent Brownian motions; this costs ℓ/T in L¹. The choice ℓ = T^{4/(d+2)} balances ℓ^{−(d−2)/4} and ℓ/T. (4) ‖Z^{∞,(a)} − Z^∞‖₂² ≤ C(ℓ^{−(d−2)/2} + |a|²ℓ) by Cameron–Martin and the symmetry X → −X; ℓ = |a|^{−4/d}. (5) Theorem 3: asymptotic independence of the two ends, and strict monotonicity of the second moment in the drift because v is positive definite.

---

## 1. Notation and elementary facts

γ := λ(β)², so 0 ≤ γ < γ_d. If β = 0 then all weights are 1 and δ = 0, and Theorems 1, 2 are trivial; so let β ≠ 0, γ > 0. **C, c denote positive constants depending only on d and β**, possibly different at each occurrence.

v(z) = |U(0) ∩ U(z)| = (1_{U(0)}∗1_{U(0)})(z) is continuous, even, 0 ≤ v ≤ 1, ∫v = 1, and v(z) = 0 for |z| ≥ ρ₀, where ρ₀ is twice the radius of U(0).

X is the Brownian motion with covariance 2·Id; P_x, E_x refer to X₀ = x. Its transition density is h_t(z) = p_{2t}(z) = (4πt)^{−d/2}e^{−|z|²/(4t)} and its generator is Δ. If W, W' are independent standard Brownian motions from 0, then W − W' has the law of X under P₀. If B, B' are independent standard Brownian bridges with the same endpoints on [s,t], then B − B' has the law of the bridge of X from 0 to 0 of duration t − s; its expectation is denoted by Ê^{t−s}.

For a finite union I of intervals put 𝓕_I = σ(η restricted to I×ℝ^d); for disjoint I, J these are independent.

**(1.1)** e_{s,t}(ω) = e_{s,r}(ω)e_{r,t}(ω) for s < r < t; for a fixed path the two factors are independent, each of mean 1.

**(1.2) Two replicas.** For fixed paths ω, ω', ⟨e_{s,t}(ω)e_{s,t}(ω')⟩ = exp(γ∫_s^t v(ω_r − ω'_r)dr).
Indeed, with V = V_{s,t}(ω), V' = V_{s,t}(ω'), ⟨e^{β(η(V)+η(V'))}⟩ = exp((e^{2β}−1)|V∩V'| + λ(|V∖V'| + |V'∖V|)) = exp((e^{2β}−1−2λ)|V∩V'| + 2λ(t−s)), e^{2β} − 1 − 2λ = λ², and |V∩V'| = ∫_s^t v(ω_r−ω'_r)dr. The same holds for products over finitely many disjoint time intervals.

**(1.3) Invariance.** For b, a ∈ ℝ^d and s ∈ ℝ the map S(r,z) = (r, z + b + a(r−s)) preserves Lebesgue measure, so S_*η has the law of η; and η(V(ω)) = (S_*η)(V(ω + b + a(·−s))). Hence the joint law of any family of partition functions does not change if the same function b + a(r−s) is added to all paths. The same holds for time translations.

All integrands below are non-negative or absolutely integrable, so Fubini's theorem applies.

---

## 2. The gauge function and the heat kernel bound in the whole L² region

Let q_t(x,y) = h_t(y−x)·E[exp(γ∫_0^t v(X_r)dr) | X₀ = x, X_t = y] (bridge of X). It is symmetric, continuous in (x,y), satisfies the Chapman–Kolmogorov equation, h_t ≤ q_t ≤ e^{γt}h_t, and is the kernel of e^{−tH}, H = −Δ − γv on L²(ℝ^d) with domain H²(ℝ^d) (Feynman–Kac).

**Lemma 1.** Let u(x) = E_x[exp(γ∫_0^∞ v(X_r)dr)]. Then 1 ≤ u ≤ K with K < ∞ depending on d and β; u ∈ C¹(ℝ^d) with bounded gradient; −Δu = γvu in the sense of distributions; and ∫q_t(x,y)u(y)dy = u(x) for all t > 0, x.

*Proof.* The set of γ' ≥ 0 with E₀exp(γ'∫_0^∞v(X_r)dr) < ∞ is an interval containing 0; as γ < γ_d, u(0) < ∞. For |x| ≤ ρ₀ and all y, h₁(y−x) ≤ C h₂(y), because −|y−x|²/4 + |y|²/8 ≤ |x|²/4. Since v ≤ 1, by the Markov property

  u(x) ≤ e^γ E_x[u(X₁)] = e^γ∫h₁(y−x)u(y)dy ≤ C∫h₂(y)u(y)dy = C E₀[u(X₂)] = C E₀[exp(γ∫_2^∞ v(X_r)dr)] ≤ C u(0).

For |x| > ρ₀ let σ be the hitting time of the ball {|y| ≤ ρ₀}; by the strong Markov property u(x) = P_x(σ = ∞) + E_x[1_{σ<∞}u(X_σ)] ≤ max(1, sup_{|y|≤ρ₀}u). So u ≤ K. The Markov property at time t gives the last claim. From exp(γ∫_0^∞v(X_r)dr) = 1 + γ∫_0^∞ v(X_r)exp(γ∫_r^∞v(X_{r'})dr')dr and the Markov property, u = 1 + γ g∗(vu), g(z) = ∫_0^∞h_t(z)dt = c_d|z|^{2−d}, the fundamental solution of −Δ. As vu is bounded with compact support and ∇g is locally integrable and bounded at infinity, u ∈ C¹ with bounded gradient and −Δu = γvu. ∎

**Lemma 2.** q_t(x,y) ≤ C t^{−d/2} for all t > 0 and x, y ∈ ℝ^d.

*Proof.* Let 𝔥(ψ) = ∫(|∇ψ|² − γvψ²) be the form of H on H¹(ℝ^d).

*Ground state representation:* for ψ ∈ H¹ and f = ψ/u,

  (2.1) 𝔥(ψ) = ∫u²|∇f|² dx.

For f ∈ C_c^∞ test −Δu = γvu with uf² ∈ C_c¹: ∫∇u·∇(uf²) = γ∫vu²f², i.e. ∫(f²|∇u|² + 2uf∇u·∇f) = γ∫vu²f²; adding ∫u²|∇f|² gives (2.1). By Lemma 1, f ↦ uf is an isomorphism of H¹(ℝ^d), and both sides of (2.1) are continuous in H¹; so (2.1) holds for all ψ ∈ H¹.

*Nash's inequality:* ‖f‖₂^{2+4/d} ≤ C_N‖∇f‖₂²‖f‖₁^{4/d} for f ∈ H¹∩L¹(ℝ^d).

Let 0 ≤ ψ ∈ C_c(ℝ^d), ψ ≢ 0, ψ_t = e^{−tH}ψ ≥ 0, f_t = ψ_t/u. Since the kernel is symmetric and ∫q_t(x,y)u(y)dy = u(x), ∫ψ_t u dx = ∫ψu dx. Hence ‖f_t‖₁ ≤ ‖ψ_t‖₁ ≤ ∫ψ_tu = ∫ψu ≤ K‖ψ‖₁, ‖f_t‖₂ ≥ K^{−1}‖ψ_t‖₂, and ‖∇f_t‖₂² ≤ 𝔥(ψ_t) by (2.1) and u ≥ 1. For t > 0, ψ_t ∈ H² and Y(t) = ‖ψ_t‖₂² satisfies

  Y' = −2𝔥(ψ_t) ≤ −(2/C_N)‖f_t‖₂^{2+4/d}‖f_t‖₁^{−4/d} ≤ −c Y^{1+2/d}‖ψ‖₁^{−4/d}.

So (Y^{−2/d})' ≥ (2c/d)‖ψ‖₁^{−4/d} and Y(t) ≤ Ct^{−d/2}‖ψ‖₁². Let ψ run through an approximate identity at x; by continuity of q_t and Fatou's lemma ‖q_t(·,x)‖₂² ≤ Ct^{−d/2}. Finally q_{2t}(x,y) = ∫q_t(x,z)q_t(z,y)dz ≤ ‖q_t(x,·)‖₂‖q_t(·,y)‖₂ ≤ Ct^{−d/2}. ∎

---

## 3. The price of late interactions

**Lemma 3.** Let ℓ ≥ 1.

(i) E₀[exp(γ∫_0^∞v(X_r)dr) − exp(γ∫_0^ℓv(X_r)dr)] ≤ Cℓ^{−(d−2)/2}.

(ii) For T > 2ℓ and I = [0,ℓ]∪[T−ℓ,T]: Ê^T[exp(γ∫_0^Tv(X_r)dr) − exp(γ∫_I v(X_r)dr)] ≤ Cℓ^{−(d−2)/2}. Moreover Ê^T[exp(γ∫_0^Tv(X_r)dr)] ≤ C for all T > 0.

*Proof.* (i) The random variable equals ∫_ℓ^∞ γv(X_r)exp(γ∫_0^rv)dr. By Lemma 2 its expectation is γ∫_ℓ^∞dr∫q_r(0,z)v(z)dz ≤ C∫_ℓ^∞r^{−d/2}dr (∫v = 1), and d ≥ 3.

(ii) The second claim is q_T(0,0)/h_T(0) ≤ C. For the first, exp(γ∫_ℓ^{T−ℓ}v) − 1 = ∫_ℓ^{T−ℓ}γv(X_r)exp(γ∫_ℓ^rv)dr; multiply by exp(γ∫_Iv) and use v ≥ 0:

  exp(γ∫_0^Tv) − exp(γ∫_Iv) ≤ ∫_ℓ^{T−ℓ} γ exp(γ∫_0^rv) v(X_r) exp(γ∫_r^Tv) dr.

Under the bridge X_r has density h_r(z)h_{T−r}(z)/h_T(0) and, given X_r, the two parts are independent bridges. So the expectation of the right side is

  (γ/h_T(0))∫_ℓ^{T−ℓ}dr∫q_r(0,z)v(z)q_{T−r}(z,0)dz ≤ CT^{d/2}∫_ℓ^{T−ℓ}r^{−d/2}(T−r)^{−d/2}dr ≤ 2CT^{d/2}(T/2)^{−d/2}∫_ℓ^∞r^{−d/2}dr ≤ Cℓ^{−(d−2)/2}. ∎

---

## 4. Point-to-line partition functions

For ℓ > 0 write Z^{(a)}(ℓ) = Z^{(a)}_{0,0}(ℓ) and Ẑ^{(a)}(ℓ) = Ẑ^{(a)}_{0,0}(−ℓ).

**Lemma 4.** For a, b ∈ ℝ^d,

  (4.1) ⟨Z^{(a)}(ℓ)Z^{(b)}(ℓ)⟩ = ⟨Ẑ^{(a)}(ℓ)Ẑ^{(b)}(ℓ)⟩ = E₀exp(γ∫_0^ℓv(X_r + (a−b)r)dr).

Every point-to-line martingale (any base point, any drift, forward or backward) converges a.s. and in L², its limit has mean 1 and second moment u(0) ≤ K, and the limit differs in L²-norm from the partition function of length ℓ ≥ 1 by at most Cℓ^{−(d−2)/4}.

*Proof.* (4.1): by Fubini and (1.2); the difference of the two forward paths is (a−b)r + X_r; for the backward ones at time −r it is −(a−b)r + X_r, and one uses that v and the law of X are even. For the rest take a = b, use (1.3) to move the base point and to remove the drift, and Lemma 3(i): the martingale is bounded in L², and by orthogonality of martingale increments ‖Z^∞ − Z(ℓ)‖₂² = ⟨(Z^∞)²⟩ − ⟨Z(ℓ)²⟩ = E₀[exp(γ∫_0^∞v) − exp(γ∫_0^ℓv)]. ∎

---

## 5. Theorem 1

Let T = t − s ≥ 1, a = (y−x)/T. Add −x − a(r−s) to all paths. The bridge from x to y becomes the bridge from 0 to 0, x + a(r−s) + W_{r−s} becomes W_{r−s}, and y − a(t−r) + W_{t−r} becomes y − x − aT + W_{t−r} = W_{t−r}. By (1.3) and a time translation, the triple (Z^{y,t}_{x,s}/p_{t−s}(y−x), Z^{∞,(a)}_{x,s}, Z^{y,t,(a)}_{−∞}) has the same law as (𝒲, Z^∞, Ẑ^∞), where

  𝒲 = E^{0,T}_{0,0}[e_{0,T}(B)], Z^∞ = Z^∞_{0,0}, Ẑ^∞ = Z^{0,T}_{−∞}.

So we must show ⟨|𝒲 − Z^∞Ẑ^∞|⟩ ≤ CT^{−(d−2)/(d+2)} (the constant does not depend on a). Let 1 ≤ ℓ ≤ T/4, Z_ℓ = Z_{0,0}(ℓ), Ẑ_ℓ = Ẑ_{0,T}(T−ℓ), I = [0,ℓ]∪[T−ℓ,T].

**(a) Removing the middle of the environment.** Let 𝒲_ℓ = ⟨𝒲 | 𝓕_{(0,ℓ]∪(T−ℓ,T]}⟩ = E^{0,T}_{0,0}[e_{0,ℓ}(B)e_{T−ℓ,T}(B)] (by (1.1)). By (1.2) and Lemma 3(ii),

  ⟨(𝒲−𝒲_ℓ)²⟩ = ⟨𝒲²⟩ − ⟨𝒲_ℓ²⟩ = Ê^T[exp(γ∫_0^Tv(X_r)dr) − exp(γ∫_Iv(X_r)dr)] ≤ Cℓ^{−(d−2)/2}.

**(b) Bridge versus two free ends.** Let W, W' be independent standard Brownian motions from 0. The law of ((B_r)_{r≤ℓ}, (B_{T−r})_{r≤ℓ}) under the bridge from 0 to 0 of length T is absolutely continuous with respect to the law of ((W_r)_{r≤ℓ}, (W'_r)_{r≤ℓ}) with density g(W_ℓ,W'_ℓ), g(z,z') = p_{T−2ℓ}(z−z')/p_T(0) (given the values at times ℓ and T−ℓ both are pairs of independent bridges). Hence

  𝒲_ℓ − Z_ℓẐ_ℓ = E⊗E'[(g(W_ℓ,W'_ℓ) − 1) e_{0,ℓ}(W) e_{T−ℓ,T}(W'_{T−·})],

and, since the product of the two weights has ⟨·⟩-mean 1 for fixed paths, ⟨|𝒲_ℓ − Z_ℓẐ_ℓ|⟩ ≤ E⊗E'|g(W_ℓ,W'_ℓ) − 1|. With T' = T − 2ℓ ≥ T/2,

  |g(z,z') − 1| ≤ ((T/T')^{d/2} − 1) + (T/T')^{d/2}(1 − e^{−|z−z'|²/(2T')}) ≤ Cℓ/T + C|z−z'|²/T,

and E⊗E'|W_ℓ−W'_ℓ|² = 2dℓ. So ⟨|𝒲_ℓ − Z_ℓẐ_ℓ|⟩ ≤ Cℓ/T.

**(c) Passing to the limits.** By Lemma 4 and Cauchy–Schwarz,

  ⟨|Z_ℓẐ_ℓ − Z^∞Ẑ^∞|⟩ ≤ ‖Z_ℓ − Z^∞‖₂‖Ẑ_ℓ‖₂ + ‖Z^∞‖₂‖Ẑ_ℓ − Ẑ^∞‖₂ ≤ Cℓ^{−(d−2)/4}.

(No independence of Z^∞ and Ẑ^∞ is used; they are dependent.)

Together: ⟨|𝒲 − Z^∞Ẑ^∞|⟩ ≤ C(ℓ^{−(d−2)/4} + ℓ/T) for 1 ≤ ℓ ≤ T/4. Take ℓ = T^{4/(d+2)} ≥ 1. If ℓ ≤ T/4, both terms equal T^{−(d−2)/(d+2)}. If ℓ > T/4, then T^{(d−2)/(d+2)} < 4, and the left side is ≤ ⟨𝒲⟩ + ‖Z^∞‖₂‖Ẑ^∞‖₂ ≤ 1 + K ≤ 4(1+K)T^{−(d−2)/(d+2)}. **Theorem 1 is proved.** ∎

---

## 6. Theorem 2 and its consequences

**Lemma 5.** D(a) := ‖Z^{∞,(a)}_{0,0} − Z^∞_{0,0}‖_{L²} = ‖Z^{0,0,(a)}_{−∞} − Z^{0,0}_{−∞}‖_{L²} satisfies

  (6.1) D(a)² = 2( E₀exp(γ∫_0^∞v(X_r)dr) − E₀exp(γ∫_0^∞v(X_r+ar)dr) ),

and D(a) ≤ C|a|^{(d−2)/d} for |a| ≤ 1.

*Proof.* (6.1) and the equality of the two norms follow from (4.1) by ℓ → ∞ (L²-convergence on the left, monotone convergence on the right). Let 0 < |a| ≤ 1 and ℓ ≥ 1. Since v ≥ 0,

  ½D(a)² ≤ E₀[exp(γ∫_0^∞v(X_r)dr) − exp(γ∫_0^ℓv(X_r)dr)] + E₀[F(X)] − E₀[F(X_· + a·)], F(X) = exp(γ∫_0^ℓv(X_r)dr).

The first term is ≤ Cℓ^{−(d−2)/2} by Lemma 3(i). By the Cameron–Martin theorem (X has covariance 2·Id) E₀[F(X_·+a·)] = E₀[F(X)exp(½a·X_ℓ − ¼|a|²ℓ)]. F is invariant under X → −X because v is even, so the exponential may be replaced by its even part e^{−|a|²ℓ/4}cosh(½a·X_ℓ) ≥ e^{−|a|²ℓ/4}. Hence

  E₀[F(X)] − E₀[F(X_·+a·)] ≤ E₀[F(X)](1 − e^{−|a|²ℓ/4}) ≤ K|a|²ℓ/4.

So D(a)² ≤ C(ℓ^{−(d−2)/2} + |a|²ℓ). With ℓ = |a|^{−4/d} ≥ 1 both terms are |a|^{2(d−2)/d}. ∎

**Proof of Theorem 2.** Let |y−x| ≤ t−s, a = (y−x)/(t−s), |a| ≤ 1. By definition δ^{y,t}_{x,s} = Z^{y,t}_{x,s}/p_{t−s}(y−x) − Z^∞_{x,s}Z^{y,t}_{−∞}. By Theorem 1, translation invariance, Cauchy–Schwarz, Lemma 4 and Lemma 5,

  ⟨|δ^{y,t}_{x,s}|⟩ ≤ C(t−s)^{−(d−2)/(d+2)} + ⟨|Z^{∞,(a)}_{x,s}Z^{y,t,(a)}_{−∞} − Z^∞_{x,s}Z^{y,t}_{−∞}|⟩ ≤ C(t−s)^{−(d−2)/(d+2)} + 2K^{1/2}D(a) ≤ C(t−s)^{−(d−2)/(d+2)} + C|a|^{(d−2)/d}. ∎

*(a)* If |y−x| ≤ (t−s)^σ, σ ∈ (0,1), t−s ≥ 1, then |y−x| ≤ t−s and |a| ≤ (t−s)^{−(1−σ)}; both terms are ≤ C(t−s)^{−ϑ(σ)}. *(b)* If ϱ(T) → 0, then for T large ϱ(T) ≤ 1 and the bound is CT^{−(d−2)/(d+2)} + Cϱ(T)^{(d−2)/d} → 0. ∎

---

## 7. Theorem 3

Let β ≠ 0, a ≠ 0, T = t − s ≥ 1, y = x + aT, and let c(a) be as in §0. (By (1.3) the joint laws of the forward pair (Z^{∞,(a)}_{x,s}, Z^∞_{x,s}) and of the backward pair (Z^{y,t,(a)}_{−∞}, Z^{y,t}_{−∞}) do not depend on the base points.)

**The limit.** Put P_a = Z^{∞,(a)}_{x,s}Z^{y,t,(a)}_{−∞}, P_0 = Z^∞_{x,s}Z^{y,t}_{−∞}. As a = (y−x)/T, Theorem 1 gives

  |⟨|δ^{y,t}_{x,s}|⟩ − ⟨|P_a − P_0|⟩| ≤ ⟨|Z^{y,t}_{x,s}/p_{t−s}(y−x) − P_a|⟩ ≤ CT^{−(d−2)/(d+2)}.

Let T ≥ 2, ℓ = T/2 ≥ 1. Replace in P_a, P_0 the forward limits by the forward partition functions on [s,s+ℓ] and the backward limits by the backward partition functions on [t−ℓ,t]. By Lemma 4 and Cauchy–Schwarz this changes ⟨|P_a−P_0|⟩ by at most Cℓ^{−(d−2)/4}. The truncated forward pair is 𝓕_{(s,s+ℓ]}-measurable, the truncated backward pair is 𝓕_{(t−ℓ,t]}-measurable, and s+ℓ = t−ℓ; so they are independent. The same replacement in c(a) costs at most Cℓ^{−(d−2)/4} and leads to the same number, since in both cases we have independent pairs with the same laws. Hence |⟨|P_a−P_0|⟩ − c(a)| ≤ CT^{−(d−2)/4} ≤ CT^{−(d−2)/(d+2)} (as d + 2 ≥ 4). For 1 ≤ T < 2, ⟨|δ|⟩ ≤ 1 + K and c(a) ≤ 2, so the claim holds with a larger C. All constants are independent of a.

**Positivity of c(a).** Integrating first over the independent pair (ξ'_a,ξ'_0), whose components have mean 1, and using |⟨·⟩| ≤ ⟨|·|⟩,

  c(a) = ⟨|ξ_aξ'_a − ξ_0ξ'_0|⟩ ≥ ⟨|ξ_a − ξ_0|⟩ = ⟨|Z^{∞,(a)}_{0,0} − Z^∞_{0,0}|⟩.

This is positive unless D(a) = 0. We show D(a) > 0. Since γ > 0 and all terms are finite, by (6.1) it is enough that

  m_n(a) := E₀[(∫_0^∞v(X_r+ar)dr)^n] ≤ m_n(0) for all n ≥ 1, and m_1(a) < m_1(0).

v = 1_U∗1_U with U = U(0) symmetric, so v(z) = ∫v̂(k)e^{ik·z}dk with v̂(k) = (2π)^{−d}|∫_Ue^{−ik·z}dz|² ≥ 0, ∫v̂ = v(0) = 1. For r₁,…,r_n > 0,

  E₀∏_jv(X_{r_j}+ar_j) = ∫∏_jv̂(k_j) · e^{ia·Σr_jk_j} · E₀[e^{iΣk_j·X_{r_j}}] dk₁…dk_n ≤ ∫∏_jv̂(k_j)E₀[e^{iΣk_j·X_{r_j}}]dk₁…dk_n = E₀∏_jv(X_{r_j}),

because the Gaussian characteristic function is positive. Integration over r₁,…,r_n gives m_n(a) ≤ m_n(0). For n = 1 and each r > 0,

  E₀v(X_r) − E₀v(X_r+ar) = ∫v̂(k)(1 − cos(r a·k))e^{−r|k|²}dk > 0,

because v̂ > 0 almost everywhere (it is the square of the modulus of a non-zero real-analytic function) and a ≠ 0. All m_n(0) are finite because γ^n m_n(0)/n! ≤ u(0). So m_1(a) < m_1(0), D(a) > 0 and c(a) > 0. **Theorem 3 is proved.** ∎

---

## 8. Tests and remarks

- *β = 0:* λ = 0, δ ≡ 0; Theorem 3 needs β ≠ 0, as stated. *a = 0:* c(0) = 0, consistent with Theorems 1, 2.
- *Consistency of Theorems 2 and 3:* they imply c(a) ≤ C|a|^{(d−2)/d} for |a| ≤ 1; directly, c(a) ≤ 2K^{1/2}D(a).
- *Size of D(a) for small γ:* to first order D(a)² ≈ 2γ∫v̂(k)(a·k)²|k|^{−2}(|k|⁴ + (a·k)²)^{−1}dk, which is of order |a| for d = 3, |a|²log(1/|a|) for d = 4 and |a|² for d ≥ 5. So D(a) ≤ C|a|^{(d−2)/d} is true and not sharp, in agreement with "not claimed to be optimal".
- *Where the L² region enters:* only through u(0) = E₀exp(λ²∫_0^∞v(X_r)dr) < ∞ (Lemma 1). No smallness of β, no Khasminskii-type condition and no second exponential moment (2λ² < γ_d) is used; the passage from the free path to the bridge is done by the pointwise bound of Lemma 2.
- *Not trivially true:* p_{t−s}(y−x) is exponentially small in the range of Theorem 2, and the formula is about the quotient Z/p.
- *Constants:* C depends on d and β only through K = K(d,λ²), λ² and d.

## 9. Literature

- V. Vargas, Ann. Inst. H. Poincaré Probab. Statist. 42 (2006), 521–534, Theorem 2.9 (read in the original): the L¹ factorization formula for this model in the L² region with sup over |y−x| ≤ A√t and error o(1), no rate. The survey F. Comets, C. Cosco, arXiv:1805.10899, Theorem 4.3.1, quotes the same statement. So Theorems 1–3 are not contained in these sources: they add the rates, the range |y−x| = o(t−s), the tilted formula for all endpoints, and the failure on ballistic rays.
- T. Hurth, K. Khanin, B. Navarro Lameda, F. Nazarov, J. Stat. Phys. (2023), arXiv:2107.12738, Theorem 2.3: the formula for |x−y| < (t−s)^σ, σ < 1, on the lattice ℤ^{d+1} with i.i.d. disorder in the L² region, with some rate θ(σ). Its semi-discrete (Wiener) version is arXiv:2605.09377, Theorem 2.4, for β small. These concern discrete space; the Poissonian Brownian model is not covered. Earlier results of Sinai (1995) and Kifer (1997) treat the diffusive range |x−y| = O((t−s)^{1/2}). For the lattice model the formula is known in the whole weak disorder regime (S. Junk, Ann. Probab. 53 (2025), 557–596, as quoted in arXiv:2605.09377; not read by me).
- I found no published statement of Theorems 1–3 for the Poissonian model.

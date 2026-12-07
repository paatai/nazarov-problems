STATUS (2026-12-07 17:30 UTC): FINAL (level 1) — B1 VALID, B2 VALID: own complete proofs (§§2–5), exponent bookkeeping
(§6), numerical sanity checks (§7, evidence only), audit checklist (§8). Comparison with the written proof not done
(blindness rule); left to the coordinator.

# Blind reconstruction B (level 1) — target polymer-tails, claims B1 and B2

**Level:** 1 (statements only). **Inputs used:** `blind_statements_B.md`, `NOTE.md` §§1–5, standard literature (cited below).
**Not opened:** `constructor_A.md`, `NOTE.md` §6, any audit file, `blind_statements_A.md`, `code_A/`, other agents' work.
Consequently no comparison with the written proof was made here; that comparison is left to the coordinator.

## 0. Verdicts

| claim | verdict | key mechanism |
|---|---|---|
| B1 (exponent d) | **VALID** (own complete proof, §4; also a corollary of B2) | worst-case ballistic spreading to a uniform point of an ℓ¹-ball of radius r ≍ u (cost ≍ r), then free walk; collision proxy ≍ r^{2−d}; Talagrand ⇒ exp(−c u²·u^{d−2}) |
| B2 (exponent 1+d, also for Z^N uniformly in N) | **VALID** (own complete proof, §5) | same spreading, then a random product-form drift of strength η(1+s/r)^{−θ}, θ ∈ (1/2, 1−1/d), paid for by a Girsanov change of measure restricted to paths whose log-likelihood ratio stays ≤ c_H ≍ r forever; collision proxy ≍ r^{1−d}; Talagrand ⇒ exp(−c u²·u^{d−1}) |

## 1. Setting (from `NOTE.md` §2) and tools

d ≥ 3; γ simple random walk on ℤ^d, P_{x,s} its law with γ_s = x; q_t^z = P_{0,0}(γ_t = z). Environment ξ(x,t) i.i.d. under Q,
ξ ∈ [a,b] a.s., a < b; w(x,t) = e^{βξ(x,t)}/c(β), so ⟨w⟩ = 1, ⟨w²⟩ = c(2β)/c(β)² = 1 + λ, and e^{−D} ≤ w ≤ e^{D'} with
D = ln c(β) − βa. Z^N = E_{0,0}[∏_{j=0}^N w(γ_j, j)], Z = lim_N Z^N (a.s.), Φ = −ln Z. α_d = Σ_{t≥1} q_{2t}^0 < ∞ (d ≥ 3).
**Hypothesis (L² region): λα_d < 1.** We assume β > 0 (for β = 0, Z ≡ 1). Throughout, C, c denote constants depending only
on (d, β, law of ξ); all of them are made explicit where it matters.

Notation: κ := ln(2d) + D. For a probability measure ρ on (infinite or finite) nearest-neighbour paths started at a fixed time
s₀ we write Z_ρ^N := E_ρ[∏_{j=s₀}^N w(γ_j, j)]; for two independent copies γ, γ' ~ ρ we write
N_c := #{j ≥ s₀ : γ_j = γ'_j} (collision count) and N_c^{(N)} := #{s₀ ≤ j ≤ N : γ_j = γ'_j} ≤ N_c.

Tools used (all standard; hypotheses checked where used):
- **(T1) Talagrand's convex-distance inequality** [M. Talagrand, Publ. Math. IHÉS 81 (1995), Thm 4.1.1]: for a product
  probability measure P on Ω = ∏_{i∈I} Ω_i (I finite) and A ⊂ Ω measurable, ∫ exp(d_T(x,A)²/4) dP(x) ≤ 1/P(A), where
  d_T(x,A) = inf{|ζ|₂ : ζ ∈ conv U_A(x)}, U_A(x) = {ζ ∈ {0,1}^I : ∃ y ∈ A with ζ_i ≥ 1{x_i ≠ y_i} ∀i}.
- **(T2) Paley–Zygmund:** for Y ≥ 0 with ⟨Y⟩ = 1, Q(Y ≥ 1/2) ≥ 1/(4⟨Y²⟩).
- **(T3) Hoeffding's lemma / inequality:** if X ∈ [α, α+ℓ] a.s., ln⟨e^{τ(X−⟨X⟩)}⟩ ≤ τ²ℓ²/8; for independent X_s ∈ [0, ℓ_s],
  P(Σ X_s ≤ ⟨Σ X_s⟩ − x) ≤ exp(−2x²/Σ ℓ_s²). Doob's maximal inequality for the non-negative submartingale e^{τM_n}.
- **(T4) Local bound:** sup_z q_t^z ≤ C_d t^{−d/2}, t ≥ 1 (a consequence of the local CLT; self-contained proof: write the
  walk as "choose a coordinate I_s uniformly, then a fair sign"; given (I_s), the coordinates are independent 1-d simple
  walks with n_i = #{s ≤ t : I_s = i} steps, and sup_k binom(n,k)2^{−n} ≤ 2/√(πn) for n ≥ 1; by Hoeffding
  P(n_i < t/(2d)) ≤ e^{−t/(2d²)}; hence sup_z q_t^z ≤ (8d/(πt))^{d/2} + d e^{−t/(2d²)} ≤ C_d t^{−d/2}).
- **(T5) Replica formula:** for any deterministic probability measure ρ on paths from time s₀,
  ⟨(Z_ρ^N)²⟩ = E_{ρ⊗ρ}[(1+λ)^{N_c^{(N)}}] and ⟨(Z_ρ^N)² · μ^{⊗2}[N_c^{(N)}]⟩ = E_{ρ⊗ρ}[N_c^{(N)}(1+λ)^{N_c^{(N)}}], where μ is the
  polymer (Gibbs) measure of Z_ρ^N. (Proof: expand the square; each path visits one site per time; independence of
  sites, ⟨w⟩ = 1, ⟨w²⟩ = 1 + λ.)
- **(T6) Fourier inversion** on ℤ^d: for a ℤ^d-valued Y, P(Y = 0) = (2π)^{−d} ∫_{[−π,π]^d} ⟨e^{iθ·Y}⟩ dθ.

**Reduction to finite N.** Z^N → Z a.s., so 1{Z < e^{−u}} ≤ liminf_N 1{Z^N < e^{−u}} a.s. and by Fatou
Q(Φ > u) = Q(Z < e^{−u}) ≤ liminf_N Q(Z^N < e^{−u}). Hence it suffices to bound Q(Z^N < e^{−u}) uniformly in N.
For N + 1 ≤ u/(2D), Z^N ≥ e^{−D(N+1)} > e^{−u} deterministically, so only large N matter (we never need this separately).

## 2. Concentration lemma (variance proxy = expected collision count)

**Lemma 1 (Talagrand for a convex function, gradient controlled on a good set).** Let I be finite, ξ = (ξ_i)_{i∈I}
independent, ξ_i ∈ [a,b]. Let F : ℝ^I → ℝ be convex and C¹. Suppose 𝒢 := {F(ξ) ≥ −K, |∇F(ξ)|₂ ≤ L} has Q(𝒢) ≥ p₀ > 0.
Then for every s > K: Q(F(ξ) ≤ −s) ≤ p₀^{−1} exp(−(s − K)²/(4(b−a)²L²)).

*Proof.* Ω = [a,b]^I, A := {x ∈ Ω : F(x) ≤ −s}. (i) conv A ⊂ {y ∈ [a,b]^I : F(y) ≤ −s} since F is convex. (ii) For x ∈ 𝒢
and y ∈ conv A: −s ≥ F(y) ≥ F(x) + ∇F(x)·(y − x) ≥ −K − L|y − x|₂, hence |y − x|₂ ≥ (s − K)/L. (iii) For x ∈ Ω,
dist₂(x, conv A) ≤ (b−a) d_T(x, A): if ζ = Σ_k ω_k ζ^k ∈ conv U_A(x) (ω_k ≥ 0, Σω_k = 1) with ζ^k ≥ 1{x ≠ y^k}
componentwise, y^k ∈ A, put ȳ = Σ_k ω_k y^k ∈ conv A; then |ȳ_i − x_i| ≤ Σ_k ω_k |y^k_i − x_i| ≤ (b−a) Σ_k ω_k 1{y^k_i ≠ x_i}
≤ (b−a) ζ_i, so |ȳ − x|₂ ≤ (b−a)|ζ|₂; take the infimum over ζ. (iv) By (ii)–(iii), d_T(x, A) ≥ t := (s−K)/((b−a)L) on 𝒢, and (T1) gives
Q(A) p₀ e^{t²/4} ≤ Q(A) ∫ e^{d_T(·,A)²/4} dQ ≤ 1. ∎

(The gradient is evaluated at the *good* point x ∈ 𝒢, not at the bad point; this is why the bad set, a convex sublevel set,
is taken as A.) *Measurability-free formulation:* steps (i)–(iii) are the proof of the standard corollary of (T1) for convex
Lipschitz functions [Talagrand 1995, §6; Ledoux, *The Concentration of Measure Phenomenon*, AMS 2001, §4.2]: if h is convex
and 1-Lipschitz on ℝ^I and the coordinates are independent with values in [0,1], then P(h ≤ m)P(h ≥ m + t) ≤ e^{−t²/4}.
Apply it to h(x) := dist₂(x, 𝒦)/(b−a) with the closed convex set 𝒦 := {y ∈ [a,b]^I : F(y) ≤ −s} (in the rescaled
coordinates (x−a)/(b−a)), m = 0: {h ≤ 0} = {F(ξ) ≤ −s} and, by (ii), 𝒢 ⊂ {h ≥ (s−K)/((b−a)L)}; all sets involved are
Borel since h is continuous.

**Lemma 2 (good set from two moments).** Let ρ be a deterministic probability measure on paths from time s₀, N ≥ s₀,
F := ln Z_ρ^N as a function of (ξ(y,j))_{s₀ ≤ j ≤ N} (finitely many sites are involved). Suppose
E_{ρ⊗ρ}[(1+λ)^{N_c}] ≤ C₂ and E_{ρ⊗ρ}[N_c(1+λ)^{N_c}] ≤ M₀. Then for all v > ln 2,
  Q(Z_ρ^N ≤ e^{−v}) ≤ 8C₂ exp(−(v − ln 2)²/(128 β²(b−a)² C₂ M₀)).

*Proof.* F(ξ) = ln Σ_γ ρ(γ) c(β)^{−(N−s₀+1)} exp(β Σ_{j=s₀}^N ξ(γ_j, j)) (sum over the finitely many prefixes) is a
log-sum-exp of affine functions of ξ, hence convex and C¹ on ℝ^I, with ∂F/∂ξ(y,j) = β μ(γ_j = y), so
|∇F|₂² = β² Σ_{j,y} μ(γ_j = y)² = β² R, R := μ^{⊗2}[N_c^{(N)}]. By (T5) and N_c^{(N)} ≤ N_c, ⟨(Z_ρ^N)²⟩ ≤ C₂ and
⟨(Z_ρ^N)² R⟩ ≤ M₀. By (T2), Q(Z_ρ^N ≥ 1/2) ≥ 1/(4C₂); on {Z_ρ^N ≥ 1/2, R > M} we have (Z_ρ^N)²R > M/4, so with
M := 32 C₂ M₀ Markov gives Q(Z_ρ^N ≥ 1/2, R > M) ≤ 4M₀/M = 1/(8C₂). Thus 𝒢 := {F ≥ −ln 2, |∇F| ≤ β√M} has
Q(𝒢) ≥ 1/(8C₂). Apply Lemma 1 with K = ln 2, L = β√M, s = v. ∎

So the whole problem reduces to constructing, for each u, a path measure ρ with
(a) a deterministic comparison Z^N ≥ e^{−u/2} Z_ρ^N for all N (the *entropy/energy budget*), and
(b) C₂ = O(1), M₀ as small as possible (the *variance proxy*); then the exponent is ≍ u²/M₀.

## 3. Collision lemmas (the L² hypothesis enters only here)

**Lemma 3 (renewal bound for the tilted collision count).** Let (γ, γ') be a pair of random paths from time s₀ such that,
conditionally on some parameter Π, γ and γ' are independent random walks with independent (not necessarily identically
distributed) increments, Δ_j := γ_{s₀+j} − γ'_{s₀+j}. Suppose that for every s ≥ 0 and every value of Π,
Σ_{t>s} P(Δ_t − Δ_s = 0 | Π) ≤ ϑ, and q := λϑ < 1. Then
  E[(1+λ)^{N_c}] ≤ 1 + λE[N_c]/(1−q),  E[N_c(1+λ)^{N_c}] ≤ (1+λ)E[N_c]/(1−q)².

*Proof.* Condition on Π. Increments of Δ are independent, so for s₁ < … < s_k,
P(Δ_{s₁} = … = Δ_{s_k} = 0) = P(Δ_{s₁} = 0) ∏_{l<k} P(Δ_{s_{l+1}} − Δ_{s_l} = 0); summing successively over
s_k, …, s₂ and then s₁: E[binom(N_c, k)] ≤ E[N_c] ϑ^{k−1} (k ≥ 1). In particular N_c < ∞ a.s. when E N_c < ∞. Now
(1+λ)^N = Σ_k binom(N,k)λ^k and N(1+λ)^{N−1} = Σ_k k binom(N,k) λ^{k−1}, so E[(1+λ)^{N_c}] ≤ 1 + Σ_{k≥1} λ^k ϑ^{k−1}E N_c
and E[N_c(1+λ)^{N_c}] ≤ (1+λ)Σ_k kλ^{k−1}ϑ^{k−1}E N_c. Average over Π. ∎

**Lemma 4 (return sum for pairs of drifted walks).** For ε ∈ [−η, η]^d, η < 1, let μ_ε(±e_i) := (1 ± ε_i)/(2d)
(a probability on the 2d unit vectors). Let e_j ~ μ_{ε(j)}, e'_j ~ μ_{ε'(j)}, all independent, with arbitrary sequences
ε(j), ε'(j) ∈ [−η,η]^d. Then for all k ≥ 1, P(Σ_{j≤k}(e_j − e'_j) = 0) ≤ (2π)^{−d}∫ψ_η^{2k} (ψ_η defined in the proof), and
  Σ_{k≥1} P(Σ_{j≤k}(e_j − e'_j) = 0) ≤ ϑ_η := (α_d + η²)/(1 − η²).

*Proof.* The characteristic function of μ_ε is φ_ε(θ) = (1/d)Σ_i(cos θ_i + iε_i sin θ_i), so
|φ_ε|² = φ₀² + ((1/d)Σ ε_i sin θ_i)² ≤ φ₀² + η² s̄², with φ₀ = (1/d)Σcos θ_i and s̄ = (1/d)Σ|sin θ_i|. The point
(c̄, s̄) with c̄ = (1/d)Σ|cos θ_i| ≥ |φ₀| is an average of unit vectors of ℝ², so s̄² ≤ 1 − c̄² ≤ 1 − φ₀². Hence
ψ_η² := φ₀² + η²s̄² ≤ 1 − (1−η²)(1 − φ₀²) (< 1 a.e.). By (T6) and independence,
P(Σ(e_j − e'_j) = 0) = (2π)^{−d}∫ ∏_j φ_{ε(j)} conj(φ_{ε'(j)}) ≤ (2π)^{−d}∫ ψ_η^{2k}. Summing the geometric series,
Σ_k ≤ (2π)^{−d}∫ ψ_η²/(1−ψ_η²) ≤ (2π)^{−d}∫ [φ₀² + η²(1−φ₀²)]/[(1−η²)(1−φ₀²)] = (α_d + η²)/(1−η²), because
(2π)^{−d}∫ φ₀²/(1−φ₀²) = Σ_{t≥1}(2π)^{−d}∫φ₀^{2t} = Σ_{t≥1} q_{2t}^0 = α_d (monotone convergence). ∎

For η = 0 (two simple random walks) this is the exact identity Σ_k P(S_{2k} = 0) = α_d, and q = λα_d < 1 is exactly the
L² hypothesis. For B2 we fix
  **η := min(1/2, ((1 − λα_d)/(2(1+λ)))^{1/2})**, so that 1 − q = (1 − λα_d − (1+λ)η²)/(1−η²) ≥ (1−λα_d)/2 > 0, q := λϑ_η.

## 4. Proof of B1 (exponent d)

**Lemma 5 (worst-case spreading).** For r ≥ 1 let X_r := {x ∈ ℤ^d : |x|₁ ≤ r, |x|₁ ≡ r (mod 2)}. For every N ≥ r,
  Z^N ≥ e^{−κr} Ẑ^N,  Ẑ^N := |X_r|^{−1} Σ_{x∈X_r} Z^N_{x,r},  Z^N_{x,r} := E_{x,r}[∏_{j=r}^N w(γ_j, j)].
Moreover |X_r| ≥ (r/(2d))^d for r ≥ 2d.

*Proof.* For each x ∈ X_r fix a nearest-neighbour path σ_x of length r from 0 to x (exists by the parity condition).
The cylinder events {γ_{[0,r]} = σ_x} are disjoint and have P_{0,0}-probability (2d)^{−r}; on each, ∏_{j<r} w ≥ e^{−Dr}.
By the Markov property, Z^N ≥ Σ_x (2d)^{−r}e^{−Dr} Z^N_{x,r} = (2d e^D)^{−r}|X_r| Ẑ^N ≥ e^{−κr}Ẑ^N. For the count: with
k = ⌊r/d⌋ ≥ r/(2d), the cube {−k,…,k}^d lies in the ℓ¹-ball of radius r, and for each choice of x₂,…,x_d at least k of the
2k+1 values of x₁ have the right parity. ∎

**Collision proxy for Ẑ^N.** Ẑ^N = Z_ρ^N with ρ = ρ̄_r := law of (x + simple random walk from time r), x uniform on X_r.
Two independent copies: conditionally on (x, x'), Δ_j = x − x' + Σ_{l≤j}(e_l − e'_l) with i.i.d. SRW steps, and
Σ_{t>s}P(Δ_t − Δ_s = 0) = α_d (Lemma 4, η = 0). With p_t the law of γ_{r+t} under ρ̄_r,
E N_c = Σ_{t≥0} Σ_y p_t(y)² ≤ Σ_{t≥0} ‖p_t‖_∞, and ‖p_t‖_∞ ≤ min(|X_r|^{−1}, sup_z q_t^z) ≤ min((2d/r)^d, C_d t^{−d/2}) by (T4).
Hence, for r ≥ 2d,
  E N_c ≤ (r² + 1)(2d/r)^d + C_d Σ_{t > r²} t^{−d/2} ≤ [2(2d)^d + 2C_d/(d−2)] r^{2−d} =: C_B r^{2−d}.
Lemma 3 with ϑ = α_d, q = λα_d: C₂ := 1 + λC_B/(1−λα_d), M₀ := (1+λ)C_B r^{2−d}/(1−λα_d)².

**Conclusion.** Let r := ⌊u/(2κ)⌋ (r ≥ 2d for u ≥ u₁). If N < r, Z^N ≥ e^{−D(N+1)} ≥ e^{−κr} ≥ e^{−u/2}. If N ≥ r,
{Z^N < e^{−u}} ⊂ {Ẑ^N < e^{−u/2}} by Lemma 5. Lemma 2 with v = u/2 (note u/2 − ln 2 ≥ u/4) gives, for u ≥ max(u₁, 4 ln 2),
  Q(Z^N < e^{−u}) ≤ 8C₂ exp(−(u/4)²/(128β²(b−a)²C₂M₀)) ≤ 8C₂ exp(−c₁ u^d),
since r^{d−2} ≥ (u/(4κ))^{d−2}; c₁ = (1−λα_d)²/(2048 β²(b−a)²C₂(1+λ)C_B (4κ)^{d−2}). For u large, 8C₂e^{−c₁u^d} ≤ 2e^{−(c₁/2)u^d}.
With the Fatou reduction, Q(Φ > u) ≤ 2exp(−(c₁/2)u^d) for large u. **B1 holds.** ∎

*Why this stops at d* (consistent with `NOTE.md` §5.3): after spreading over radius r the free walk keeps the two copies
within distance ≍ √t of each other for t ≥ r², and Σ_{t>r²} t^{−d/2} ≍ r^{2−d} cannot be improved; one needs the copies to
keep separating *ballistically* for a long time, which a change of measure can buy cheaply (§5).

## 5. Proof of B2 (exponent 1 + d, uniformly in N)

Fix θ := 3/4 − 1/(2d), the midpoint of (1/2, 1 − 1/d) (non-empty iff d ≥ 3); then 2θ − 1 = (d−2)/(2d) and
(1−θ)d − 1 = (d−2)/4. For r ≥ 1 put g(s) := (1 + s/r)^{−θ} (s ≥ 1), Γ(t) := Σ_{s=1}^t g(s), S₂ := Σ_{s≥1} g(s)² ≤
∫₀^∞(1+x/r)^{−2θ}dx = r/(2θ−1) = 2dr/(d−2). Note g ≤ 1 and Γ(t) ≥ t g(t), so
  Γ(t) ≥ 2^{−θ} t (t ≤ r),  Γ(t) ≥ 2^{−θ} r^θ t^{1−θ} (t ≥ r)  (as 1 + t/r ≤ 2t/r for t ≥ r).

**Drifted walks.** For a ∈ [−1,1]^d and x ∈ ℤ^d let P^{x,a} be the law of the walk with γ_r = x whose s-th step
γ_{r+s} − γ_{r+s−1} (s ≥ 1) has law μ_{s,a}(±e_i) := (1 ± ηg(s)a_i)/(2d), independently. Equivalently: choose a coordinate
I_s uniform in {1,…,d} (law independent of a), then a sign σ_s = ±1 with P(σ_s = +1) = (1 + ηg(s)a_{I_s})/2.
Since |ηg a_i| ≤ 1/2, P^{x,a} and P_{x,r} are mutually absolutely continuous on every F_{r+n}, with
  L_n := ln (dP^{x,a}/dP_{x,r})|_{F_{r+n}} = Σ_{s=1}^n ℓ_s, ℓ_s := ln(1 + σ_s ηg(s)a_{I_s}).

**Lemma 6 (entropy cost, deterministic on a good path event).** Let M_n := L_n − Σ_{s≤n} E^{x,a}ℓ_s and
E_a := {sup_{n≥0} M_n < 2η√S₂}. Then P^{x,a}(E_a) ≥ 1 − e^{−8/9} > 1/2 (independent of x), and on E_a,
L_n ≤ c_H := η²S₂ + 2η√S₂ for every n ≥ 0.

*Proof.* Using ln(1+y) ≤ y, E^{x,a}ℓ_s = Σ_i (1/(2d))[(1+ε_i)ln(1+ε_i) + (1−ε_i)ln(1−ε_i)] ≤ (1/d)Σ_i ε_i² ≤ η²g(s)²
(ε_i = ηg(s)a_i), so Σ_{s≤n}E ℓ_s ≤ η²S₂. The ℓ_s are independent with values in an interval of length
ln((1+ηg)/(1−ηg)) ≤ 3ηg(s) (as ηg ≤ 1/2). By (T3), E e^{τM_n} ≤ exp(9τ²η²S₂/8); Doob's inequality for e^{τM_n} and
optimisation in τ give P(max_{n≤n₀} M_n ≥ A) ≤ exp(−2A²/(9η²S₂)) for every n₀, hence for sup_n; take A = 2η√S₂. ∎

**Comparison (budget).** For every x, a and N ≥ r, with E_a^{(N)} := {max_{n≤N−r} M_n < 2η√S₂} ∈ F_N, E_a ⊂ E_a^{(N)}:
  Z^N_{x,r} ≥ E_{x,r}[1_{E_a^{(N)}} ∏_{j=r}^N w] = E^{x,a}[e^{−L_{N−r}} 1_{E_a^{(N)}} ∏ w] ≥ e^{−c_H} E^{x,a}[1_{E_a} ∏_{j=r}^N w].
Average over x uniform on X_r and a uniform on [−1,1]^d (density 2^{−d}): with p̄ := ∫ P^{x,a}(E_a) da/2^d ≥ 1/2 and the
probability measure ρ̃ := p̄^{−1}|X_r|^{−1}Σ_x ∫ P^{x,a}(· ∩ E_a) da/2^d on paths from time r,
  Ẑ^N ≥ e^{−c_H} p̄ Z_{ρ̃}^N ≥ e^{−c_H − ln 2} Z_{ρ̃}^N, hence by Lemma 5 **Z^N ≥ e^{−κr − c_H − ln 2} Z_{ρ̃}^N** for all N ≥ r.
Note ρ̃ ≤ 2ρ̄ with ρ̄ := |X_r|^{−1}Σ_x ∫ P^{x,a} da/2^d (the unrestricted mixture), so for every non-negative functional
Ψ of a pair of paths, E_{ρ̃⊗ρ̃}Ψ ≤ 4E_{ρ̄⊗ρ̄}Ψ. The restriction to E_a destroys the Markov property, but all collision
estimates below are done under ρ̄⊗ρ̄, where (conditionally on Π = (x,a,x',a')) the two paths are independent walks with
independent increments with ε(j) = ηg(j)a, ε'(j) = ηg(j)a' ∈ [−η,η]^d. Lemma 4 then gives ϑ = ϑ_η in Lemma 3.

**Lemma 7 (one-dimensional mixture local bound).** Let σ₁,…,σ_n (n ≥ 1) be independent ±1 variables with
E σ_k = a e_k, e_k ∈ [0, 1/2], a ∈ [−1,1], and m := Σ_k e_k > 0. Then for every z ∈ ℤ,
  ∫_{−1}^1 P(Σ_k σ_k = z) da/2 ≤ C₁/m,  C₁ := ½(π/(2κ₀))^{1/2}(√(2π) + 4), κ₀ := 4c(1−c), c := 1/(1+3e²).

*Proof.* Y := Σσ_k, EY = am. For |τ| ≤ 1 let P^τ be P tilted by e^{τY}/E e^{τY}; under P^τ the σ_k are independent with
P^τ(σ_k = 1) ∈ [c, 1−c] (because P(σ_k = 1) ∈ [1/4, 3/4]). Fourier: sup_z P^τ(Y = z) ≤ (2π)^{−1}∫_{−π}^{π}
∏_k(1 − 4p_k(1−p_k)sin²φ)^{1/2}dφ ≤ (2π)^{−1}∫ exp(−κ₀ n sin²φ/2)dφ ≤ (π/(2κ₀n))^{1/2} (using |sin φ| ≥ 2|φ|/π on
[−π/2,π/2] and symmetry). With (T3), E e^{τY} ≤ e^{τam + τ²n/2}, so
P(Y = z) = e^{−τz}E[e^{τY}] P^τ(Y = z) ≤ (π/(2κ₀n))^{1/2} exp(−τ(z − am) + τ²n/2). Choosing τ = (z−am)/n clipped to
[−1,1]: P(Y = z) ≤ (π/(2κ₀n))^{1/2}[e^{−(z−am)²/(2n)} + e^{−|z−am|/2}]. Integrate in a (substitute b = am − z,
da = db/m): ≤ (1/(2m))(π/(2κ₀n))^{1/2}(√(2πn) + 4) ≤ C₁/m. ∎

**Lemma 8 (collision proxy for the decelerating random drift).** For r ≥ 2d, E_{ρ̄⊗ρ̄}N_c ≤ C₃ r^{1−d}, with
C₃ := 2(2d)^d + (2^{1+θ}dC₁/η)^d · 4/(d−2) + C₄, C₄ := sup_{r≥1} r^{d−1} d e^{−r/(8d²)} Σ_{t≥1}exp(−t^{1−θ}/(8d²)) < ∞.

*Proof.* Under ρ̄⊗ρ̄ the copies are independent (parameters included), so E N_c = Σ_{t≥0}‖p_t‖₂² ≤ Σ_t ‖p_t‖_∞,
p_t := law of γ_{r+t} under ρ̄. Write γ_{r+t} = x + W_t^a. (i) ‖p_t‖_∞ ≤ |X_r|^{−1} ≤ (2d/r)^d. (ii) ‖p_t‖_∞ ≤
sup_z ∫P(W_t^a = z) da/2^d. Conditionally on the selection sequence (I_s) (whose law does not depend on a), the coordinates
Y_i of W_t^a are independent, Y_i being a sum of n_i = #{s ≤ t : I_s = i} independent signs with means ηg(s)a_i; Y_i
depends on a_i only. Fubini and Lemma 7 (with e_k = ηg(s_k) ≤ 1/2) give
∫P(W_t^a = z) da/2^d = E[∏_i ∫P(Y_i = z_i | I) da_i/2] ≤ E[∏_i min(1, C₁/m_i)], m_i := ηΣ_{s≤t, I_s=i} g(s).
By (T3), P(m_i < ηΓ(t)/(2d)) ≤ exp(−Γ(t)²/(2d²Σ_{s≤t}g(s)²)) ≤ exp(−Γ(t)/(2d²)) (g ≤ 1). Hence
  ‖p_t‖_∞ ≤ (2dC₁/(ηΓ(t)))^d + d e^{−Γ(t)/(2d²)}  (t ≥ 1).
Sum: t ≤ r contributes ≤ (r+1)(2d/r)^d ≤ 2(2d)^d r^{1−d} by (i). For t > r use (ii) and Γ(t) ≥ 2^{−θ}r^θt^{1−θ}:
Σ_{t>r}(2^{1+θ}dC₁/η)^d r^{−θd} t^{−(1−θ)d} ≤ (2^{1+θ}dC₁/η)^d r^{−θd} r^{1−(1−θ)d}/((1−θ)d−1) = (2^{1+θ}dC₁/η)^d (4/(d−2)) r^{1−d},
using (1−θ)d > 1. Finally r^θt^{1−θ} ≥ (r + t^{1−θ})/2 for t ≥ r ≥ 1 and 2^{−θ}/(2d²) ≥ 1/(4d²), so
Σ_{t>r} d e^{−Γ(t)/(2d²)} ≤ d e^{−r/(8d²)}Σ_t e^{−t^{1−θ}/(8d²)} ≤ C₄ r^{1−d}. ∎

Here is where both constraints on θ enter: θ > 1/2 makes the cost S₂ ≍ r finite and *linear* in r; θ < 1 − 1/d makes
Σ_{t>r}Γ(t)^{−d} converge at the scale r^{1−d} (spread Γ(t) ≍ r^θ t^{1−θ} of the mixture of drift velocities). A constant
drift (θ = 0) would give the same r^{1−d} but infinite cost; for θ ≥ 1 − 1/d the drift-only bound Σ_{t>r}Γ(t)^{−d}
diverges and this argument gives nothing better than §4 (for θ > 1 the total drift displacement Γ(∞) ≍ r/(θ−1) is
bounded, so one is back to spreading + diffusion).

**Assembly.** By Lemmas 3, 4, 8 and ρ̃ ≤ 2ρ̄,
  E_{ρ̃⊗ρ̃}(1+λ)^{N_c} ≤ C₂ := 4(1 + λC₃/(1−q)),  E_{ρ̃⊗ρ̃}N_c(1+λ)^{N_c} ≤ M₀ := 4(1+λ)C₃ r^{1−d}/(1−q)².
Choose ε := 1/(4(κ + 2dη²/(d−2))) and r := ⌊εu⌋. Then κr + c_H + ln 2 ≤ (κ + 2dη²/(d−2))r + 2η(2dr/(d−2))^{1/2} + ln 2
≤ u/4 + u/4 = u/2 for u ≥ u₂ (u₂ also chosen so that r ≥ max(2d, εu/2) and u ≥ 8 ln 2). For N < r,
Z^N ≥ e^{−D(N+1)} ≥ e^{−κr} > e^{−u}. For N ≥ r, {Z^N < e^{−u}} ⊂ {Z_{ρ̃}^N < e^{−u/2}}, and Lemma 2 (v = u/2) gives
  Q(Z^N < e^{−u}) ≤ 8C₂ exp(−(u/4)²/(128β²(b−a)²C₂M₀)) ≤ 8C₂ exp(−c₂ u^{1+d}),
  c₂ := (1−q)² (ε/2)^{d−1} / (8192 β²(b−a)² C₂ (1+λ) C₃),
because (u/4)² r^{d−1} ≥ (u²/16)(εu/2)^{d−1}. For u ≥ u_D (≥ u₂, with 8C₂ ≤ 2e^{c₂u^{1+d}/2}),
**Q(Z^N < e^{−u}) ≤ 2exp(−(c₂/2)u^{1+d}) for all N ≥ 1**, and by the Fatou reduction Q(Φ > u) ≤ 2exp(−(c₂/2)u^{1+d}).
All constants depend only on d, β, λ, α_d, a, b, c(β), i.e. on (d, β, law of ξ). **B2 holds.** ∎

## 6. Exponent bookkeeping and remarks

| construction | budget used | variance proxy M₀ | Talagrand exponent u²/M₀ |
|---|---|---|---|
| no spreading (free walk from 0) | 0 | ≍ 1 | u² (the classical bound) |
| worst-case spreading radius r ≍ u + free walk (B1) | κr ≍ u | ≍ r^{2−d} | ≍ u^d |
| same + decelerating random drift η(1+s/r)^{−θ}, θ ∈ (1/2,1−1/d) (B2) | κr + O(η²r) ≍ u | ≍ r^{1−d} | ≍ u^{1+d} |

- The L² hypothesis is used only through q = λϑ_η < 1 (Lemma 3/4), which needs λα_d < 1 and a small drift strength η;
  this is also why the drift is kept of size ≤ η (two walks with the *same* drift have a less diffusive difference walk and
  more returns; Lemma 4 quantifies the loss as α_d ↦ (α_d + η²)/(1−η²)).
- d ≥ 3 is used for α_d < ∞ and for the non-emptiness of the window θ ∈ (1/2, 1−1/d).
- Boundedness of ξ is used twice: below (w ≥ e^{−D}, worst-case spreading cost) and for Talagrand (range b − a).
- Uniformity in N comes from (i) defining the good path event E_a through sup over *all* n of the likelihood martingale
  (Doob), and (ii) all moment bounds being for the full collision count N_c ≥ N_c^{(N)}.
- u^{1+d} is the natural ceiling of this method (deterministic removal of an initial segment + Talagrand): the
  deterministic removal of the first r' steps costs ≥ Dr' (the weights are only bounded below by e^{−D}), so r' ≤ u/D;
  afterwards the paths of any path measure are at time
  j ≥ r' inside the ℓ¹-ball of radius j, so ‖p_j‖₂² ≥ |B_j|^{−1} ≥ c j^{−d} and E N_c ≥ c Σ_{j≥r'} j^{−d} ≳ u^{1−d}, i.e.
  u²/M₀ ≲ u^{1+d}. The matching lower bound (R−) is outside claims B1/B2 and was not examined here (B2's sentence
  "together with a matching lower bound … gives ≍" is a conditional remark).
- Nothing in the argument is numerical; §7 only records sanity checks.

## 7. Numerical sanity checks [numerical — evidence only]

Code: `code_blindB/checks.py` (single-threaded numpy; outputs `code_blindB/checks_out.txt`, `checks_out_strong.txt`), d = 3.

1. **Lemma 4** (return sum of drifted pairs, midpoint rule on the torus with n = 96 and 160 points per axis, linear
   extrapolation in the mesh size). For η = 0 the extrapolated value is 0.51639, reproducing α₃ = π₃/(1−π₃) = 0.51639
   (π₃ = 0.3405373). For constant drift pairs with η ∈ {0.1, 0.3, 0.5} (equal, opposite, one-sided drifts) all values lie
   below the bound (α₃+η²)/(1−η²); e.g. η = 0.5, equal drifts (½,½,½): 0.622 ≤ 1.022. Equal drifts do *increase* the
   return sum above α₃ (0.520, 0.551, 0.622 for η = 0.1, 0.3, 0.5), confirming that the drift must be small for q < 1.
2. **Lemma 7** (exact convolution, 400-node Gauss–Legendre in a): m·max_z ∫P(Y^a = z)da/2 ∈ [0.34, 0.998] for
   n ∈ {20, 100, 400} and several drift profiles, against the proven constant C₁ ≈ 10.03 (asymptotically the value is 1:
   the a-mixture is uniform over an interval of length 2m on one parity class).
3. **Collision proxy** S(r) := Σ_{t≤t_max}‖p_t‖₂² by Monte Carlo (10⁵ i.i.d. walkers; unbiased U-statistic: coinciding pairs
   / binom(10⁵,2) at each time), start uniform on X_r:
   - free walk after spreading (B1 construction), t_max = 4r²: r·S(r) = 0.466, 0.514, 0.550, 0.572 for r = 4, 8, 16, 32
     (the untruncated tail adds ≈ 0.23/r), i.e. S ≍ r^{−1} = r^{2−d}, as in §4;
   - decelerating random drift (B2 construction, θ = 7/12), t_max = 64r: with the proof's η = 0.4 the range r ≤ 32 is
     pre-asymptotic (drift beats diffusion only for r ≫ (d/η)² ≈ 56; fitted slope −1.29, r²S still rising); with η = 1
     (a legitimate walk; only Lemma 4's tilt condition needs small η) the local log-log slopes are
     −1.63, −1.79, −1.89, −1.93 for r = 8→16→32→64→128 and r²S(r) = 2.30, 2.97, 3.44, 3.72, 3.91 saturates, i.e.
     S ≍ r^{−2} = r^{1−d}, as in Lemma 8.
   What the numerics do not show: anything about the constants C₃, the tail t > 64r (handled analytically in Lemma 8), or
   about Talagrand's step; they only corroborate the two collision exponents 2 − d and 1 − d that drive the tail exponents.

## 8. Checklist for the hostile audit (how each potential gap is handled)

1. *Talagrand gives a bound with the gradient at the wrong point.* For a convex F the lower tail needs the gradient at
   the good point; Lemma 1 takes the bad sublevel set as A (convex hull stays inside it) and the good set 𝒢 as the set of
   far points. No global Lipschitz bound is needed.
2. *Overlap on the good set.* Controlled through ⟨Z²R⟩ = E[N_c(1+λ)^{N_c}] (T5), not through ⟨R⟩, so no division by Z.
3. *Tilted moments.* Lemma 3 uses only independent increments given the parameters; the binomial expansion handles
   (1+λ)^{N_c} without any renewal-time technology; the needed return sum is ϑ_η < 1/λ (Lemma 4, explicit).
4. *Change of measure with random likelihood ratio.* Restriction to a path event E_a of probability > 1/2 on which the
   likelihood ratio is bounded *for all times simultaneously* (Doob); the restricted mixture ρ̃ is dominated by 2ρ̄, so
   the loss of the Markov property is harmless.
5. *Mixture over drift directions.* Averaging the comparison inequality over a (each a separately) avoids the likelihood
   ratio of the mixture; the mixture is essential for the spread Γ(t)^d of the time-t marginal (a single deterministic
   drift would merely translate the initial cloud X_r, so ‖p_t‖₂² ≍ r^{−d} until diffusion takes over at t ≍ r², giving
   back the r^{2−d} of §4).
6. *Uniformity in N and passage to Φ.* All bounds are uniform in N; Fatou passes to Z = lim Z^N.
7. *Parity.* X_r has a fixed parity; collisions are compared at equal times, so no parity issue arises; |X_r| ≥ (r/(2d))^d.
8. *Exponent window.* θ ∈ (1/2, 1 − 1/d) exists iff d ≥ 3; θ = 3/4 − 1/(2d) is used, all constants explicit.

Curated by Paata Ivanisvili

# N214, third part: the whole weak disorder phase

Problem N214. Constructor report A3, continuation of `constructor_A.md` ([A]) and `constructor_A2.md` ([A2]); both are not changed.
Started 23:55 PT, Monday 21 December 2026. Finished: see `MAIN_READY.txt`.

## 1. Status

**PROVED:** the hypotheses (W1)–(W3) of [A2] hold for **every β < β_c**, where β_c = sup{β : the point-to-line partition functions are uniformly integrable} is the end point of the weak disorder phase; φ ≥ 0 bounded with compact support, d ≥ 3, forcing white in time.
By [A2], Theorem 6(a), all results of [A2], Theorem 5 therefore hold in the **whole weak disorder phase β < β_c**: on one event of probability one, for every fixed realisation and all velocities b at once, the global solution of the random Hamilton–Jacobi equation with velocity b exists and is unique up to an additive constant (anticipating solutions included); all positive global solutions are classified; almost sure pullback attraction for all sublinear data; almost sure attraction as t → ∞ for |Ψ(x)| ≤ A(1+|x|)^σ, all σ < 1; one-sided polymers.

*Method.* The moment exponent p*(β) satisfies p* ≥ 1+2/d in weak disorder (Junk; Junk–Lacoin on Z^d); we give the proof for the continuous model. Gaussian hypercontractivity makes the inequality strict for β < β_c. With p > 1+2/d the errors in the local limit theorem are sums Σk^{−d(p−1)/2} < ∞, so they decay polynomially. The negative moments come from a differential inequality in β.

*Not claimed:* β = β_c (if the partition functions are uniformly integrable there); other forcings.

## 2. Claims

> **Setting.** d ≥ 3; φ ≥ 0 bounded, measurable, compact support, not a.e. zero; R(x) = ∫φ(x+w)φ(w)dw; W, 𝒵^{y,t}_{x,s}, Z^{y,t}_{x,s}, Z^{±,τ}_{·,a} as in [A2]. Z_T(β) := Z^{+,T}_{0,0,0} (Brownian motion from 0, horizon T, coupling β); β_c := sup{β ≥ 0 : (Z_T(β))_{T≥0} is uniformly integrable}.
>
> **Theorem 7.** Let β > 0 be such that (Z_T(β))_T is uniformly integrable and p*(β) := sup{p ≥ 1 : sup_TE Z_T(β)^p < ∞}. Then p*(β) ≥ 1+2/d. If 0 < β < β_c, then p*(β) > 1+2/d.
>
> **Theorem 8.** For every 0 ≤ β < β_c hypothesis (W) of [A2] holds: there are p ∈ (1,2], θ ∈ (0,1], C, C_q such that for all s < t, T = t−s, z, w, a ∈ R^d, τ > 0: (W1) ‖𝒵^{w,t}_{z,s}‖_p ≤ C; (W2) E|𝒵^{w,t}_{z,s}−Z^{+,√T}_{z,s,a}Z^{−,√T}_{w,t,a}| ≤ C(T^{−θ}+|a−(w−z)/T|^θ) if T ≥ 16; (W3) all negative moments of 𝒵^{w,t}_{z,s}, Z^{+,τ}_{z,s,a}, Z^{−,τ}_{w,t,a} are bounded by C_q.
>
> **Theorem 9.** For every 0 ≤ β < β_c all assertions (0)–(vii) of [A2], Theorem 5 hold.

Theorem 9 follows from Theorem 8 and [A2], Theorem 6(a). (For β > β_c the partition functions tend to 0; this known fact is not used.)

## 3. Claim ledger

| Claim | Tag |
|---|---|
| Theorem 7 | [proved], Sections 4.1–4.3 |
| Theorem 8 | [proved], Sections 4.4–4.6 |
| Theorem 9 | [proved], from Theorem 8 and [A2], Theorem 6(a) |

## 4. Proofs

### 4.0 Notation and tools

Let β > 0. For x ∈ R^d, s ≤ t let Z^{x,s}_t(dy) = Z^{y,t}_{x,s}dy, a random measure, and Z^{x,s}_t its total mass; Z_t := Z^{0,0}_t. 𝒢_t is the σ-field of the noise on (0,t)×R^d. By (0) of [A2] Z^{x,s}_t(dy) = ∫Z^{x,s}_r(dz)Z^{z,r}_t(dy) for s < r < t. The processes t ↦ Z^{x,s}_t are continuous martingales, and for a stopping time σ the noise after σ is independent of 𝒢_σ. We write :e_I(X): for exp(βW(h_{I,X})−½β²R(0)|I|), so Z_t = E^X:e_{[0,t]}(X):, X a Brownian motion from 0. Q_z = z+[0,1)^d, z ∈ Z^d. C, c depend on d, φ, β and named parameters.

(T1) *Restricted partition functions.* Let 0 ≤ Φ ≤ 1 be a measurable functional of the path X. Z_t[Φ] := E^X[:e_{[0,t]}(X):Φ(X)] is a continuous martingale in t with
 d⟨Z[Φ]⟩_t = β²E^{X,X̃}[:e_{[0,t]}(X)::e_{[0,t]}(X̃):Φ(X)Φ(X̃)R(X_t−X̃_t)]dt ≤ d⟨Z⟩_t = β²∫∫Z_t(dx)Z_t(dx̃)R(x−x̃)dt
(stochastic Fubini theorem; R ≥ 0). By the Burkholder–Davis–Gundy inequalities for continuous martingales and Doob's inequality, for p > 1 and k ≤ T

(4.1) ‖Z_T[Φ]−E^X[:e_{[0,k]}(X):Φ(X)]‖_p ≤ C_p‖Z_T−Z_k‖_p.

(T2) *Short times.* For θ₂ > θ₁ > 0 and r < ∞, ‖sup{Z^{b,θ}_{a,0} : a ∈ Q_z, b ∈ Q_{z'}, θ₁ ≤ θ ≤ θ₂}‖_r ≤ C_re^{−|z−z'|²/C}. By integration over b the same bound holds for the masses sup{Z^{a,0}_θ(Q_{z'}) : a ∈ Q_z, θ₁ ≤ θ ≤ θ₂}. And inf{Z^{b,θ}_{a,0} : a, b ∈ \bar Q_z, θ₁ ≤ θ ≤ θ₂} > 0 a.s. *Proof:* the moment bounds in the proof of [A2], Lemma B1 depend, by translation invariance, on 1+|a−b| instead of 1+|q|; so by Kolmogorov's criterion the supremum of 𝒵^{b,θ}_{a,0} over these parameters has r-th moment ≤ C(1+|z−z'|)^C; multiply by the heat kernel. The last claim is continuity and positivity.

(T3) *Monotonicity in β.* For β < β' and every law 𝐏, 𝓩^β[𝐏] = P_ϑ𝓩^{β'}[𝐏], ϑ = β/β', P_ϑ the Ornstein–Uhlenbeck operator. P_ϑ is a Markov operator that preserves the law P; so EΨ(𝓩^β[𝐏]) ≤ EΨ(𝓩^{β'}[𝐏]) for convex Ψ ≥ 0, and by Nelson's theorem ‖𝓩^β[𝐏]‖_q ≤ ‖𝓩^{β'}[𝐏]‖_p if q−1 ≤ (p−1)(β'/β)². In particular uniform integrability at β' implies uniform integrability at every β < β' (choose Ψ with Ψ(x)/x → ∞ and sup_TEΨ(Z_T(β')) < ∞). So (Z_T(β))_T is uniformly integrable for all β < β_c.

(T4) *Mixtures.* If ν is a probability measure on R^d and Ψ is convex, EΨ(∫ν(dx)Z^{x,s}_t) ≤ EΨ(Z_{t−s}) by Jensen's inequality and stationarity.

### 4.1 Tails of the partition function in the uniformly integrable phase

In Sections 4.1 and 4.2 β > 0 is such that (Z_T)_T is uniformly integrable; Z_∞ = lim Z_T (a.s. and in L¹).

**Lemma 1.** p*(β) > 1, and E(sup_TZ_T)^p < ∞ for every p < p*(β). (In particular ‖Z_∞−Z_T‖_p → 0 for these p ≥ 1.)

*Proof.* Choose K with E(Z_∞−K)^+ ≤ 1/8 and let λ₀ = max(4,4K). For a probability measure ν, by (T4) and Doob's inequality for the submartingale (∫νZ^{x,0}_t−K)^+,
 P(sup_t∫ν(dx)Z^{x,0}_t ≥ λ₀) ≤ (1/8)/(λ₀−K) ≤ 1/(6λ₀).
Let σ_n = inf{t : Z_t = λ₀^n}. By continuity and the strong Markov property, on {σ_n < ∞} Z_{σ_n+t} = λ₀^n∫ν(dx)Z^{x,σ_n}_{σ_n+t} with the 𝒢_{σ_n}-measurable probability measure ν = Z_{σ_n}(dx)/Z_{σ_n}; so P(σ_{n+1} < ∞|𝒢_{σ_n}) ≤ 1/(6λ₀) on this event, and P(sup_tZ_t ≥ λ₀^n) ≤ (6λ₀)^{−n}. So E(sup_tZ_t)^p < ∞ for 1 < p < 1+ln6/lnλ₀. The second claim is Doob's inequality. ∎

We start the polymer also from Lebesgue measure on the cube Q_0: let \bar Z_t(dy) = ∫_{Q_0}dxZ^{x,0}_t(dy), \bar Z_t its mass (a martingale with mean 1).

**Lemma 2.** ‖Z_T‖_p ≤ C_p‖\bar Z_T‖_p ≤ C_p‖Z_T‖_p for T ≥ 0, p ≥ 1, with C_p nondecreasing in p. Suppose p* := p*(β) < ∞. Then P(sup_t\bar Z_t ≥ u) ≥ cu^{−p*} for all u ≥ 1.

*Proof.* The second inequality is (T4). For the first, Z_{T+1} = ∫Z_1(dy)Z^{y,1}_{T+1} ≤ Σ_z(sup_{y∈Q_z}Z^{y,1}_{0,0})∫_{Q_z}Z^{y,1}_{T+1}dy; the two factors are independent, so by (T2) ‖Z_T‖_p ≤ ‖Z_{T+1}‖_p ≤ C_p‖\bar Z_T‖_p. Now let p ∈ (p*,p*+1) and \barσ_u = inf{t : \bar Z_t = u}, u ≥ 1. Given 𝒢_{\barσ_u}, on {\barσ_u ≤ T} the variable \bar Z_T is u times a mixture of variables Z^{x,\barσ_u}_T, so E[\bar Z_T^p;\barσ_u ≤ T] ≤ u^pP(\barσ_u ≤ T)E Z_T^p ≤ C_p^pu^pP(\barσ_u ≤ T)E\bar Z_T^p. Hence E\bar Z_T^p ≤ u^p+C_p^pu^pP(\barσ_u < ∞)E\bar Z_T^p. As T → ∞, E\bar Z_T^p → ∞, so P(\barσ_u < ∞) ≥ (C_pu)^{−p}. Let p ↓ p*. ∎

For integers n ≥ 1 and z ∈ Z^d let V_n(z) = \bar Z_n(Q_z). For T ∈ N∪{∞} let ζ_T(u) = P(sup_{1≤n≤T,z}V_n(z) > u), ζ = ζ_∞.

**Lemma 3 (supermultiplicativity).** There is c₀ ∈ (0,1) with ζ_{T+T'+1}(c₀uv) ≥ ½ζ_T(u)ζ_{T'}(v) for all u, v > 0, T, T' ∈ N∪{∞}. Consequently, if p* < ∞, ζ(u) ≤ 2(c₀u)^{−p*} for u > 1/c₀.

*Proof.* Fix an enumeration of Z^d and let (σ,Y) be the first pair (n,z), 1 ≤ n ≤ T, in the lexicographic order with V_n(z) > u (it exists if sup > u, since Σ_zV_n(z) = \bar Z_n < ∞). Then {(σ,Y) = (n,z)} ∈ 𝒢_n. Let κ_{n,z} = inf_{a,b∈\bar Q_z}Z^{b,n+1}_{a,n}, and let V^{(n+1,z)}_j(z') be defined like V_j(z') for the polymer that starts at time n+1 from Lebesgue measure on Q_z and ends at time n+1+j in Q_{z+z'}. By (0), V_{n+1+j}(z+z') ≥ V_n(z)κ_{n,z}V^{(n+1,z)}_j(z'). The three factors depend on the noise in (0,n), (n,n+1) and (n+1,∞), and the laws of the last two do not depend on (n,z). Choose c₀ with P(κ_{n,z} ≥ c₀) ≥ ½ (T2). Summation over (n,z) gives the claim. For the consequence let g(u) = ½ζ(u/c₀). Then g(u)g(v) ≤ g(uv). For p < p* and u > 1, E(sup_{n,z}V_n(z))^p ≤ E(sup_t\bar Z_t)^p < ∞, so g(u)^k ≤ g(u^k) ≤ C_pu^{−kp} for all k, and g(u) ≤ u^{−p}. Let p ↑ p*. ∎

**Lemma 4 (spread out measures).** Let Γ(η) = sup{P(sup_t∫α(dx)Z^{x,0}_t ≥ 2)}, the supremum over all probability measures α on R^d with sup_zα(Q_z) ≤ η. Then Γ(η) → 0 as η → 0.

*Proof.* Let T₁ > 0. If sup_t∫α(dx)(Z^{x,0}_t−1) ≥ 1, then sup_{t≤T₁}|∫α(dx)(Z^{x,0}_t−1)| ≥ ½ or ∫α(dx)sup_{t≥T₁}(Z^{x,0}_t−Z^{x,0}_{T₁})^+ ≥ ½. The second event has probability ≤ 2E sup_{t≥T₁}(Z_t−Z_{T₁})^+, which tends to 0 as T₁ → ∞ by dominated convergence and Lemma 1. By Doob's and Chebyshev's inequalities the first one has probability ≤ 16∫∫α(dx)α(dx')Cov(Z^{x,0}_{T₁},Z^{x',0}_{T₁}). By [A] (4.1) the covariance is E exp(β²∫_0^{T₁}R(x−x'+√2B_r)dr)−1 ≤ e^{β²R(0)T₁}P(|x−x'+√2B_r| ≤ ϱ for some r ≤ T₁) ≤ C(T₁)e^{−|x−x'|²/C(T₁)}; so the double integral is ≤ C(T₁)sup_zα(Q_z). Let first η → 0, then T₁ → ∞. ∎

**Lemma 5.** Suppose p* = p*(β) < ∞. (a) There are c, u₀ > 0 with ζ(u) ≥ cu^{−p*} for u ≥ u₀. (b) For every ε > 0 there are C_ε, u_ε such that for every u ≥ u_ε there is an integer 1 ≤ m ≤ C_ε ln u with P(\bar Z_m ≥ u) ≥ u^{−p*−ε}.

*Proof.* (a) Let q = p*+1 and let 𝒱 be the set of all u ≥ 1 with P(\barσ_{2u} < ∞) ≥ 2^{−q}P(\barσ_u < ∞). *Claim:* there are η, c₁ > 0 such that for u ∈ 𝒱

(4.2) ζ(c₁ηu/2) ≥ 2^{−q−2}P(\barσ_u < ∞).

Let \barν = \bar Z_{\barσ_u}(dx)/u. By the strong Markov property P(\barσ_{2u} < ∞|𝒢_{\barσ_u}) ≤ Γ(sup_z\barν(Q_z)) on {\barσ_u < ∞}. Choose η with Γ(η) ≤ 2^{−q−1} (Lemma 4). Then for u ∈ 𝒱 the event {\barσ_u < ∞, sup_z\barν(Q_z) > η} has probability ≥ 2^{−q−1}P(\barσ_u < ∞). On it let Y be the first z with \bar Z_{\barσ_u}(Q_z) ≥ ηu, and n = ⌈\barσ_u⌉+1 ∈ [\barσ_u+1,\barσ_u+2]. By (0) V_n(Y) ≥ ηu·inf{∫_{Q_Y}Z^{b,\barσ_u+r}_{a,\barσ_u}db : a ∈ \bar Q_Y, 1 ≤ r ≤ 2}. The infimum is independent of 𝒢_{\barσ_u}, its law does not depend on u, and it is positive by (T2); let c₁ > 0 be such that it is ≥ c₁ with probability ≥ ½. This proves (4.2).
*Gaps.* The set 𝒱 contains infinitely many powers of 2, since otherwise P(\barσ_{2^k} < ∞) ≤ C2^{−qk}, in contradiction to Lemma 2. Let u = 2^k ∈ 𝒱 be large and suppose 2u, …, 2^ju ∉ 𝒱. Then by (4.2) and Lemma 3 P(\barσ_{2^{j+1}u} < ∞) ≤ 2^{−qj}P(\barσ_{2u} < ∞) ≤ 2^{−qj}P(\barσ_u < ∞) ≤ 2^{−qj}2^{q+2}ζ(c₁ηu/2) ≤ C2^{−qj}u^{−p*}; by Lemma 2 the left side is ≥ c(2^{j+1}u)^{−p*}. So 2^{(q−p*)j} ≤ C, that is, j ≤ j₀. So for large u there is 2^k ∈ 𝒱 with u ≤ c₁η2^k/2 ≤ Cu, and ζ(u) ≥ ζ(c₁η2^k/2) ≥ 2^{−q−2}P(\barσ_{2^k} < ∞) ≥ c2^{−kp*} ≥ cu^{−p*}.
(b) By (a) and Lemma 3: for v ≥ u₀ there is T = T(v) ∈ N with ζ_T(v) ≥ ½cv^{−p*}, and by induction ζ_{k(T+1)}(c₀^{k−1}v^k) ≥ 2^{−(k−1)}ζ_T(v)^k ≥ (c/4)^kv^{−kp*}. For given u let k = ⌈ln u/ln(c₀v)⌉ (v > 1/c₀), so c₀^{k−1}v^k ≥ u. Hence P(max_{1≤n≤k(T+1)}\bar Z_n ≥ u) ≥ exp(−k(p*ln v+ln(4/c))), and k(p*ln v+ln(4/c)) ≤ (1+ln u/ln(c₀v))(p*ln v+ln(4/c)). If v is chosen large (depending on ε), this is ≤ (p*+ε/2)ln u for all large u. One of the k(T+1) ≤ C_εln u indices n has P(\bar Z_n ≥ u) ≥ u^{−p*−ε/2}/(k(T+1)) ≥ u^{−p*−ε}. ∎

### 4.2 p*(β) ≥ 1+2/d

**Proposition 6.** If β > 0 and (Z_T(β))_T is uniformly integrable, then p*(β) ≥ 1+2/d.

*Proof.* Suppose 1 < p* < 1+2/d. Then (d+2)/(2p*) < 1/(p*−1). Choose
 α ∈ ((d+2)/(2p*),1/(p*−1)), p₁ ∈ (1,p*) with αp₁ > 1+d/2, ξ ∈ (½,(αp₁−1)/d), ζ' ∈ (p*,1+1/α).
By Lemma 5(b) with u = n^α and ε = ζ'−p*, for large n ∈ N there is an integer m = m(n) ∈ [1,C ln n] with P(\bar Z_m ≥ n^α) ≥ n^{−αζ'}. For r ∈ Z, z ∈ Z^d let \bar Z^{(r,z)}_m = ∫_{Q_z}Z^{x,r}_{r+m}dx, which has the law of \bar Z_m, and
 A_n = {\bar Z^{(r,z)}_m < n^α for all integers 0 ≤ r ≤ n−m and all z ∈ Z^d∩[−n^ξ,n^ξ]^d}.
By Chebyshev's inequality and Lemma 1, P(A_n^c) ≤ Cn^{1+dξ}n^{−αp₁} → 0.
*Size-biased measure.* By the Cameron–Martin formula, for F ≥ 0, E[Z_nF(W)] = E^XE:e_{[0,n]}(X):F(W) = E^XE F(W+βh_{[0,n],X}), X a Brownian motion from 0, independent of W. Let W' = W+βh_{[0,n],X}. So E[Z_n;A_n] = P(W' ∈ A_n). We show that this tends to 0. As E[Z_n;A_n] = 1−E[Z_n;A_n^c] → 1 by uniform integrability, this is a contradiction.
Let t_i = i(m+1), 0 ≤ i < N_n = ⌊n/(m+1)⌋, let Q_{z_i} be the cube that contains X_{t_i}, and let O_i be the event that \bar Z^{(t_i+1,z_i)}_m computed with the noise W' is ≥ n^α. O_i is determined by W and X up to time t_{i+1}. Given the past up to time t_i, X_{t_i} = x₀ ∈ Q_{z_i}, and X_{t_i+1} has a density ≥ c on Q_{z_i}; given X_{t_i+1} = x₁, X is after this time a Brownian motion from x₁. So by the Cameron–Martin formula again
 P(O_i|past up to t_i) ≥ c∫_{Q_{z_i}}dx₁E[Z^{x₁,t_i+1}_{t_{i+1}};\bar Z^{(t_i+1,z_i)}_m ≥ n^α] = cE[\bar Z_m;\bar Z_m ≥ n^α] ≥ cn^{α−αζ'}.
Hence P(no O_i occurs) ≤ (1−cn^{−α(ζ'−1)})^{N_n} ≤ exp(−cn^{1−α(ζ'−1)}/ln n) → 0, because α(ζ'−1) < 1. If W' ∈ A_n and X stays in [−n^ξ+1,n^ξ−1]^d up to time n, then no O_i occurs; and X leaves this cube before time n with a probability that tends to 0, as ξ > ½. So P(W' ∈ A_n) → 0. ∎

### 4.3 Proof of Theorem 7

The first claim is Proposition 6. Let 0 < β < β_c and β' ∈ (β,β_c). (Z_T(β'))_T is uniformly integrable, so p*(β') ≥ 1+2/d. For 1 < p' < p*(β') (T3) gives sup_TE Z_T(β)^q < ∞ for q = 1+(p'−1)(β'/β)². So p*(β) ≥ 1+(2/d)(β'/β)² > 1+2/d. ∎

### 4.4 The p-th moment of the point-to-point partition function

Let (Z_T(β))_T be uniformly integrable, 1 < p ≤ 2, p < p*(β), and let 𝒳_T := 𝒵^{0,T}_{0,0}, g_T := E𝒳_T^p. The noise is invariant in law under translations and under the shears (r,x) ↦ (r,x+ur); so E(𝒵^{w,t}_{z,s})^p = g_{t−s} for all z, w. Let 𝐏^{br} be the law of the bridge from (0,0) to (0,T), 𝒳_T[Φ] := E^{br}[:e_{[0,T]}(X):Φ(X)]. If Φ depends on the path up to time T/2 only, then by the Markov property

(4.3) 𝒳_T[Φ] = ∫Z_{T/2}[Φ;dx](p_{T/2}(x)/p_T(0))𝒵^{0,T}_{x,T/2}, hence E𝒳_T[Φ]^p ≤ 2^{dp/2}g_{T/2}E Z_{T/2}[Φ]^p,

where Z_{T/2}[Φ;dx] is the part of Z_{T/2}[Φ] with X_{T/2} ∈ dx; we used p_{T/2}(x)/p_T(0) ≤ 2^{d/2}, the independence of the noise before and after T/2 and Jensen's inequality.

**Proposition 7** (Junk–Lacoin on Z^d). sup_{T>0}g_T < ∞.

*Proof.* Let δ ∈ (0,¼), κ = δ^{1/4}, a = ½−δ; the slice is 𝒮 = (aT,T/2). Let 𝒴 = E[𝒳_T|noise outside the slice] = E^{br}:e_{[0,T]∖𝒮}(X):. On [0,aT]∪[T/2,T] the bridge has a density ≤ p_{δT}(0)/p_T(0) = δ^{−d/2} with respect to two independent Brownian motions, one from (0,0) and one ending at (0,T). So 𝒴 ≤ δ^{−d/2}Z^{+,aT}_{0,0,0}Z^{−,T/2}_{0,T,0}, and E𝒴^p ≤ C_δ.
Write 𝒳_T² = U₁+U₂, where U₁ is the part of E^{br⊗br}[:e_{[0,T]}(X)::e_{[0,T]}(X̃):] with |X_r−X̃_r| > ϱ for all r ∈ 𝒮, and U₂ the rest. As p/2 ≤ 1, 𝒳_T^p ≤ U₁^{p/2}+U₂^{p/2}. On the event in U₁ the expectation of the slice factors :e_𝒮(X)::e_𝒮(X̃): is exp(β²∫_𝒮R(X−X̃)) = 1, so E[U₁|noise outside 𝒮] ≤ 𝒴², and by Jensen's inequality EU₁^{p/2} ≤ E𝒴^p ≤ C_δ.
*U₂.* Let B be the event sup_{r∈𝒮}|X_r−X_{aT}| ≥ κ√T/4 and C_z the event X_{aT} ∈ κ√T(z+[0,2)^d), z ∈ Z^d. If |X_r−X̃_r| ≤ ϱ for some r ∈ 𝒮 and T is large, then B occurs for X or for X̃, or |X_{aT}−X̃_{aT}| ≤ κ√T and so both paths are in a common C_z. Hence U₂ ≤ 2𝒳_T[B]𝒳_T+Σ_z𝒳_T[C_z]², and by subadditivity, the Cauchy–Schwarz inequality and (4.3)
 EU₂^{p/2} ≤ 2(E𝒳_T[B]^p)^{1/2}(E𝒳_T^p)^{1/2}+Σ_zE𝒳_T[C_z]^p ≤ 2^{dp/2}g_{T/2}{ 2(E Z_{T/2}[B]^p)^{1/2}(E Z_{T/2}^p)^{1/2}+Σ_zE Z_{T/2}[C_z]^p }.
*Claim:* the limsup as T → ∞ of the braces is ≤ ε(δ), where ε(δ) → 0 as δ → 0. Then, choosing δ with 2^{dp/2}ε(δ) ≤ ¼, g_T ≤ C_δ+½g_{T/2} for T ≥ T_δ; as g is bounded on bounded sets of T ([A2], Lemma B1), sup_Tg_T < ∞.
*Proof of the claim.* Let ε_k = sup_{T≥k}‖Z_T−Z_k‖_p; ε_k → 0 as k → ∞, by Lemma 1. We use (4.1) with a fixed k and let T → ∞. (i) B depends on increments after time aT > k, so E^X[:e_{[0,k]}(X):1_B] = Z_kP(B), and ‖Z_{T/2}[B]‖_p ≤ CP(B)+Cε_k, P(B) ≤ Ce^{−cκ²/δ} = Ce^{−cδ^{−1/2}}. (ii) Let m_z = Z_{T/2}[C_z], m'_z = E^X[:e_{[0,k]}(X):1_{C_z}] = ∫Z_k(dx)P(X_{aT} ∈ κ√T(z+[0,2)^d)|X_k = x). For T ≥ 8k the density of X_{aT} given X_k is ≤ CT^{−d/2}, so m'_z ≤ Cκ^dZ_k, and Σ_zm'_z{}^p ≤ (Cκ^dZ_k)^{p−1}Σ_zm'_z ≤ Cκ^{d(p−1)}Z_k^p. By (4.1), ‖m_z−m'_z‖_p ≤ Cε_k. For ℛ ≥ 1, since Σ_z1_{C_z} ≤ 2^d and Σx_i^p ≤ (Σx_i)^p,
 Σ_zE m_z^p ≤ C Σ_{|z|≤ℛ/κ}(E m'_z{}^p+ε_k^p)+E(2^dZ_{T/2}[|X_{aT}| ≥ (ℛ−2√d)√T])^p,
 and by (4.1) the L^p norm of Z_{T/2}[|X_{aT}| ≥ ℛ'√T] is at most Cε_k+‖Z_k‖_psup_{|x|≤√T}P(|X_{aT}| ≥ ℛ'√T|X_k = x)+‖Z_k({|x| > √T})‖_p ≤ Cε_k+Ce^{−cℛ'^2}+o(1) as T → ∞. So limsup_TΣ_zE m_z^p ≤ Cκ^{d(p−1)}+C(ℛ/κ)^dε_k^p+C(ε_k+e^{−cℛ²})^p; let k → ∞ and then ℛ → ∞. This proves the claim with ε(δ) = Ce^{−cδ^{−1/2}}+Cδ^{d(p−1)/4}. ∎

### 4.5 Polynomial rates: (W1) and (W2) for β < β_c

Let 0 < β < β_c. By Theorem 7 we can fix p with 1+2/d < p ≤ 2, p < p*(β) (note 1+2/d < 2). Then **χ := d(p−1)/2 > 1**. Put g := sup_Tg_T < ∞. (W1) is Proposition 7. We shall use Minkowski's inequality in the following form: if m is a random measure and G_y ≥ 0 a random field, independent of m, then ‖∫m(dy)G_y‖_p ≤ ‖∫m(dy)‖G_y‖_p‖_p; and ‖∫f(y)Z_t(dy)‖_p ≤ g^{1/p}∫f(y)p_t(y)dy for f ≥ 0.

**Lemma 8.** (a) For k ∈ N, k ≥ 2, z ∈ Z^d: the L^p norms of sup{Z^{x,r}_{0,0} : x ∈ Q_z, k ≤ r ≤ k+1} and of sup_{k≤r≤k+1}Z_r(Q_z) are ≤ Ck^{−d/2}e^{−|z|²/(Ck)}. (b) ‖Z_∞−Z_T‖_p^p ≤ CT^{1−χ} for T ≥ 2.

*Proof.* (a) By (0), Z^{x,r}_{0,0} ≤ Σ_{z'}Z_{k−1}(Q_{z'})G_{z'}, G_{z'} = sup{Z^{x,r}_{y,k−1} : y ∈ Q_{z'}, x ∈ Q_z, k ≤ r ≤ k+1}. G_{z'} is independent of 𝒢_{k−1}, and ‖G_{z'}‖_p ≤ Ce^{−|z−z'|²/C} by (T2). So the norm is ≤ Σ_{z'}g^{1/p}(∫_{Q_{z'}}p_{k−1})Ce^{−|z−z'|²/C} ≤ Ck^{−d/2}e^{−|z|²/(Ck)}. The mass of Q_z is at most the supremum of the density.
(b) R has bounded support, so ∫∫Z_r(dx)Z_r(dx̃)R(x−x̃) ≤ CΣ_zZ_r(Q_z)². By the Burkholder–Davis–Gundy inequality and p/2 ≤ 1,
 E|Z_∞−Z_T|^p ≤ CE(Σ_{k≥⌊T⌋}∫_k^{k+1}Σ_zZ_r(Q_z)²dr)^{p/2} ≤ CΣ_{k≥⌊T⌋}Σ_zE sup_{k≤r≤k+1}Z_r(Q_z)^p ≤ CΣ_{k≥⌊T⌋}k^{−dp/2+d/2} ≤ CT^{1−χ}. ∎

**Proof of (W2).** By shear invariance we may assume (z,s) = (0,0), (w,t) = (0,T) (then the mean velocity is 0 and the drift a becomes a−(w−z)/T =: a'). Let T ≥ 16, τ = √T, I = [0,τ]∪[T−τ,T]. It suffices to show

(4.4) ‖𝒳_T−E^{br}:e_I(X):‖_p^p ≤ Cτ^{1−χ}, ‖E^{br}:e_I(X):−Z^{+,τ}_{0,0,0}Z^{−,τ}_{0,T,0}‖_p ≤ Cτ/T,

(4.5) ‖Z^{±,τ}_{·,a'}−Z^{±,τ}_{·,0}‖_p ≤ C(|a'|^{(χ−1)/p}+|a'|^{1/2}) for |a'| ≤ 1:

then (W2) holds with θ = min{(χ−1)/(2p),½}, since for |a'| > 1 it is trivial.

*First part of (4.4).* Let N_r = E^{br}:e_{[0,r]∪[T−τ,T]}(X):, τ ≤ r ≤ T−τ: a continuous martingale for the σ-fields generated by the noise on (0,r)∪(T−τ,T), with N_τ = E^{br}:e_I:, N_{T−τ} = 𝒳_T and
 d⟨N⟩_r = β²∫∫w_r(dx)w_r(dx̃)R(x−x̃)dr, w_r(dx) = p_T(0)^{−1}Z_r(dx)H_r(x), H_r(x) = ∫p_{T−τ−r}(y−x)Z^{0,T}_{y,T−τ}dy.
Z_r and H_r are independent. For k ≤ r ≤ k+1, ∫_{Q_z}H_r(x)dx = ∫Z^{0,T}_{y,T−τ}P(y+B_{T−τ−r} ∈ Q_z)dy, and with θ_k = T−τ−k the probability is ≤ C(1+θ_k)^{−d/2}exp(−|y−z|²/(C(1+θ_k))) for all these r. As ‖Z^{0,T}_{y,T−τ}‖_p ≤ g^{1/p}p_τ(y), ‖sup_{k≤r≤k+1}∫_{Q_z}H_r‖_p ≤ C(T−k)^{−d/2}e^{−|z|²/(C(T−k))}. With Lemma 8(a), and k' := min(k,T−k),
 ‖sup_{k≤r≤k+1}w_r(Q_z)‖_p ≤ CT^{d/2}k^{−d/2}(T−k)^{−d/2}e^{−|z|²/(Ck')} ≤ Ck'^{−d/2}e^{−|z|²/(Ck')}.
As in Lemma 8(b), E|N_{T−τ}−N_τ|^p ≤ CΣ_kΣ_zE sup_rw_r(Q_z)^p ≤ CΣ_{⌊τ⌋≤k≤T−τ}min(k,T−k)^{−χ} ≤ Cτ^{1−χ}.
*Second part of (4.4).* By [A], proof of Lemma 3(c), E^{br}:e_I: = E[ρ:e_I:] with respect to the two independent Brownian motions (from (0,0), and ending at (0,T)), with |ρ−1| ≤ C(τ+|g₁|²+|g₂|²)/T, where g₁, g₂ are the positions at the times τ, T−τ. So the difference is at most (C/T)[τZ^+Z^−+Z^−∫|x|²Z_τ(dx)+Z^+·(the same for the other end)], Z^± = Z^{±,τ}, and ‖∫|x|²Z_τ(dx)‖_p ≤ g^{1/p}∫|x|²p_τ(x)dx = Cτ.
*(4.5).* Let h = |a'| ∈ (0,1], S = min(τ,1/h). By Lemma 8(b) and shear invariance ‖Z^{+,τ}_{·,a'}−Z^{+,S}_{·,a'}‖_p ≤ CS^{(1−χ)/p} (0 if S = τ; for S < 2 use the trivial bound), which is ≤ Ch^{(χ−1)/p} if S = 1/h; the same for a' = 0. On [0,S], Z^{+,S}_{0,0,a'}−Z^{+,S}_{0,0,0} = ∫(e^{a'·x−h²S/2}−1)Z_S(dx), so its L^p norm is ≤ g^{1/p}∫|e^{a'·x−h²S/2}−1|p_S(x)dx ≤ C(h²S)^{1/2} ≤ Ch^{1/2}. For Z^{−,τ} use time reversal. ∎

### 4.6 Negative moments: (W3) for β < β_c

Let 0 < β < β_c, β' ∈ (β,β_c), β₁ = (β+β')/2, and p ∈ (1,2], p < p*(β'). Let 𝐏 be the law of a bridge or of a Brownian motion with drift (types (Br), (±) of [A]) on a bounded interval J. By Proposition 7 and Lemma 1 for β', and by shear invariance, E(𝓩^{β'}_J[𝐏])^p ≤ C₀ with C₀ independent of 𝐏. Let F_n(γ) = Σ_im_i:exp(γW(h_i)): be the finite mixtures of the proof of [A], Lemma 5 (discretisation of 𝐏), 0 ≤ γ ≤ β'. F_n(γ) → 𝓩^γ_J[𝐏] in L². So for large n, by (T3), E F_n(γ)^p ≤ E F_n(β')^p ≤ 2C₀ for all γ ≤ β'. As EF_n(γ) = 1, ½ ≤ E[F_n;F_n ≥ ½] ≤ (2C₀)^{1/p}P(F_n(γ) ≥ ½)^{1−1/p}, so P(F_n(γ) ≥ ½) ≥ c₁ > 0, c₁ independent of γ ∈ [0,β'], 𝐏, n.

**Lemma 9.** Let 𝒪_γ = |Σ_iμ_iĥ_i|² = Σ_{i,j}μ_iμ_j⟨h_i,h_j⟩ ≥ 0, μ_i the weight of the i-th term in F_n(γ) divided by F_n(γ). For large n there is γ ∈ [β,β₁] with E𝒪_γ ≤ C₂, where C₂ does not depend on 𝐏 and n.

*Proof.* Let f_γ = ln F_n(γ), a smooth function of a standard Gaussian vector 𝐠, ∇f_γ = γΣμ_iĥ_i, |∇f_γ|² = γ²𝒪_γ. Let G(γ) = −Ef_γ; G ≥ 0 by Jensen's inequality, G(0) = 0. We have ∂_γf_γ = Σ_iμ_i(⟨ĥ_i,𝐠⟩−γ|ĥ_i|²), and Gaussian integration by parts, E[μ_i⟨ĥ_i,𝐠⟩] = E⟨ĥ_i,∇μ_i⟩ = γE[μ_i(|ĥ_i|²−⟨ĥ_i,Σ_jμ_jĥ_j⟩)], gives G'(γ) = γE𝒪_γ ≥ 0. By the Gaussian Poincaré inequality Var f_γ ≤ E|∇f_γ|² = γ²E𝒪_γ = γG'(γ). If G(γ) ≥ 2ln2, then on {F_n(γ) ≥ ½} we have f_γ−Ef_γ ≥ G(γ)−ln2 ≥ G(γ)/2, so by Chebyshev's inequality c₁ ≤ 4γG'(γ)/G(γ)², that is

(4.6) −(1/G)'(γ) = G'(γ)/G(γ)² ≥ c₁/(4β').

G is nondecreasing; so if G(β₁) ≥ 2ln2, (4.6) holds on [β₁,β'], and integration gives 1/G(β₁) ≥ c₁(β'−β₁)/(4β'). In any case G(β₁) ≤ C. Hence ∫_β^{β₁}γE𝒪_γdγ = G(β₁)−G(β) ≤ C, and there is γ ∈ [β,β₁] with E𝒪_γ ≤ C/(β(β₁−β)). ∎

**Proof of (W3).** Let n be large and γ as in Lemma 9. The closed set 𝒜 = {F_n(γ) ≥ ½, 𝒪_γ ≤ 2C₂/c₁} has Gaussian measure ≥ c₁/2. By [A] (4.3) and the Gaussian isoperimetric inequality, as in the proof of [A], Lemma 5, P(F_n(γ) < ½e^{−C₃r}) ≤ e^{−(r−r₀)²/2} for r ≥ r₀, with C₃ = β'(2C₂/c₁)^{1/2} and r₀ depending on c₁ only. So E F_n(γ)^{−q} ≤ C_q for all q < ∞. As β ≤ γ and x ↦ x^{−q} is convex, (T3) gives E F_n(β)^{−q} ≤ E F_n(γ)^{−q} ≤ C_q. Let n → ∞ along a sequence with F_n(β) → 𝓩^β_J[𝐏] a.s.; by Fatou's lemma E(𝓩^β_J[𝐏])^{−q} ≤ C_q, uniformly in 𝐏. ∎

This proves Theorem 8 for 0 < β < β_c; for β = 0 it is trivial. Theorem 9 follows by [A2], Theorem 6(a). ∎

## 5. How this bears on the question of the sheet, and what stays open

For forcing that is white in time and a white noise mollified in space by a bounded φ ≥ 0 of compact support, and for **every β in the weak disorder phase, β < β_c**:

| Part of the question | Answer |
|---|---|
| existence and uniqueness, almost surely | **yes**, on one event for all b, for each fixed realisation, among all global solutions (no stationarity, no measurability in ω) |
| attraction, almost surely, data at time −T, T → ∞ | **yes**, all b, all sublinear Ψ at once |
| attraction, almost surely, t → ∞ | **yes** for |Ψ_i(x)| ≤ A(1+|x|)^σ, all σ < 1; it is **false** for some Ψ_i = o(|x|) in the L² region (item (D) of the sheet) |

This settles items (1), (2) and (4) of the list "What remains open" of the sheet for this class of forcings, except for the critical point β = β_c (where the partition functions may still be uniformly integrable).
*Remark on item (C) of the sheet* (local limit theorem at zero displacement): it is contained in Theorem 8.
*Open:* β = β_c; forcing that is correlated in time or not Gaussian (item (3)); the lattice with b ≠ 0 (item (5)): there the critical point depends on the velocity (Junk–Lacoin, arXiv:2611.02998, Section 1.3), so the statement "for all b at once" has to be restricted to the velocities for which the tilted walk is in weak disorder.

## 6. Literature and novelty

*Opened for this part* (21 December 2026, 23:40–23:55 PT), in addition to [A], Section 6: S. Junk, H. Lacoin, arXiv:2611.02998v1 (local limit theorem on Z^d in L^p, p < p*, all β in weak disorder), Sections 1–4; S. Junk, H. Lacoin, *The tail distribution of the partition function for directed polymers in the weak disorder phase*, Comm. Math. Phys. 406 (2025), arXiv:2405.04335v3, Sections 2, 4 and 5; S. Junk, *Fluctuations of partition functions of directed polymers in weak disorder beyond the L²-phase*, arXiv:2202.02907, Section 1.

| Result | Verdict |
|---|---|
| Theorem 7, p* ≥ 1+2/d | KNOWN on Z^d (Junk 2022 for bounded, Junk–Lacoin 2025 for general environments). Sections 4.1, 4.2 are an adaptation of the proof in arXiv:2405.04335, Sections 4, 5.2 to the continuous model; it is simpler because there is no overshoot. For the continuous model we did not find it in the literature |
| p*(β) > 1+2/d for β < β_c | on Z^d: known under an additional assumption on the environment (Junk, as quoted in arXiv:2611.02998v1, Section 1.2); by hypercontractivity for Gaussian noise: we did not find it, but it is a one-line remark |
| Proposition 7 | KNOWN on Z^d (arXiv:2611.02998, (21)); the proof is an adaptation |
| (W2) with a polynomial rate for all β < β_c and all displacements | NEW AS FAR AS WE CAN TELL for the continuous model (all displacements by shear invariance) |
| (W3) in the whole phase β < β_c | negative moments on Z^d: attributed to Junk–Lacoin in arXiv:2605.23222, p. 11 (we did not check this); the proof by the differential inequality (4.6) we have not seen |
| Theorem 9 | NEW AS FAR AS WE CAN TELL |

## 7. What an auditor should attack hardest

1. Lemma 5(a): the sets 𝒱, the gap argument, and that the constants in (4.2) do not depend on u.
2. Proposition 6: the choice of α, p₁, ξ, ζ'; the independence of the blocks in the size-biased picture (the unit of time between two blocks makes the position of the spine in its cube uniform up to a constant).
3. Lemma 3: independence of the three factors, and c₀.
4. (T1): R ≥ 0 and 0 ≤ Φ ≤ 1 are used for d⟨Z[Φ]⟩ ≤ d⟨Z⟩.
5. Proposition 7: the case distinction for U₂, and the order of the limits T → ∞, k → ∞, ℛ → ∞, δ → 0.
6. Section 4.5: Σk^{−χ} < ∞ needs p > 1+2/d; the end of the interval r → T−τ, where the kernel p_{T−τ−r} is singular (only its integral over Q_z is used).
7. Lemma 9: the differential inequality; that c₁ does not depend on γ ∈ [0,β'].
8. The use of [A2], Theorem 6(a) with p ∈ (1,2], θ possibly small.

## 8. Proposed text for the sheet (LaTeX)

This text replaces those in [A], [A2], Section 8.

```latex
\paragraph{Almost sure uniqueness for every fixed realisation, in the whole weak disorder phase.}
Let $d\ge3$, let the forcing be $\beta\,\xi$, $\xi(t,x)=\int\varphi(x-w)\,W(t,dw)$, $W$ space-time white noise, $\varphi\ge0$
bounded with compact support, and let $Z^{y,t}_{x,s}$ be the fundamental solution of
$\partial_tu=\frac12\Delta u+\beta\xi u$. Let $\beta_c$ be the supremum of all $\beta$ for which the partition functions
$\int Z^{y,T}_{0,0}\,dy$, $T\ge0$, are uniformly integrable. A \emph{positive global solution} for a fixed realisation
$\omega$ is a function $u>0$ on $\mathbb R^d\times\mathbb R$ with $u(y,t)=\int u(x,s)Z^{y,t}_{x,s}(\omega)\,dx$ for all
$s<t$; no measurability in $\omega$ is assumed (so solutions may anticipate the noise).

\begin{theorem*}
Let $0\le\beta<\beta_c$. There is an event of probability one on which the following holds.
\begin{enumerate}
\item For every $v\in\mathbb R^d$ there is a positive global solution $\mathcal K_v$ with $\mathcal K_v(0,0)=1$ and
$-\ln\mathcal K_v(x,t)=v\cdot x-\frac12|v|^2t+O(\ln(2+|x|+|t|))$; it is continuous in $v$, and
$Z^{y,t}_{x,s}/Z^{0,0}_{x,s}\to\mathcal K_v(y,t)$ as $s\to-\infty$, $x/s\to v$, locally uniformly in $v,y,t$.
\item Every positive global solution is $\int\mathcal K_v\,\mu(dv)$ with a unique measure $\mu$. If
$-\ln u(x,t_1)=b\cdot x+o(|x|)$ at one time $t_1$, then $u=c\,\mathcal K_b$.
\item If $u_T$ solves the equation for $t>-T$ with data $e^{-b\cdot x-\Psi(x)}$ at time $-T$, $\Psi(x)=o(|x|)$, then
$u_T(y,t)/u_T(0,0)\to\mathcal K_b(y,t)$ locally uniformly as $T\to\infty$, for all $b$ and $\Psi$ at once.
\item If $u$ has data $e^{-b\cdot x-\Psi(x)}$ at time $0$ and $|\Psi(x)|\le A(1+|x|)^\sigma$, $\sigma<1$, then
$\ln\frac{u(y,t)}{u(0,t)}-\ln\frac{\mathcal K_b(y,t)}{\mathcal K_b(0,t)}\to0$ as $t\to\infty$, locally uniformly in $y$, for all
$b$, $\Psi$, $\sigma$ at once. (For some $\Psi=o(|x|)$ this fails, see~(D).)
\end{enumerate}
\end{theorem*}
\noindent\emph{Idea of the proof.} For a fixed realisation the ratio $K(x)=Z^{y,t}_{x,s}/Z^{0,0}_{x,s}$ is the mean of $K$ over
the position of the quenched polymer at any later time. At the times $-L_j=-T^{1/4+j/(4N)}$ call a point good if factorization in
the window $(-L_j,-L_{j-1})$ works there on average against the later environment. $K$ is nearly constant on the good points of a
level. Given the later environment a point is bad with probability $T^{-c}$ only, and conditioning successively from the past to
the future one gets, with probability $1-T^{-C}$ for any $C$, a level at which all polymers from the far past are at good points.
So $K$ converges uniformly in the starting point. A deterministic argument of Widder type then gives (2); the exponential moments
that it needs come from the values $u(0,t')$ at later times. The estimates that enter are: bounded $p$-th moments ($p>1$) of the
point-to-point partition function, factorization in $L^1$ with a polynomial rate, and bounded negative moments. For $\beta<\beta_c$
the first two follow, as for lattice polymers in the work of Junk and Lacoin, from the fact that the partition function has
moments of order $p>1+2/d$ (the inequality is strict by hypercontractivity), the third from a differential inequality in $\beta$
for $\mathbb E\ln Z$.

\noindent\emph{What remains.} The critical point $\beta=\beta_c$; forcing that is correlated in time or not Gaussian; the lattice
with $b\ne0$.
```

## Errata after the audit (22 December 2026, 01:48 PT)

The hostile audit (`audit_hostile_B.md`) and the blind reconstruction (`blind_reconstruction_A2.md`) found no error in a proof. The following corrections concern the text around the theorems. The labels F1–F8 are those of the audit.

- **F1.** Title, Sections 1, 5, 8: instead of "the whole weak disorder phase" read "every β below the critical value β_c". The critical value itself is not covered (for discrete polymers weak disorder holds at β_c as well).
- **F2.** Section 5: instead of "the critical point depends on the velocity" read "Junk and Lacoin (arXiv:2611.02998, Section 1.3) expect that in discrete time the critical point decreases under a tilt".
- **F3.** Section 6, credits. (1) The strict inequality p*(β) > 1+2/d for β < β_c is known on Z^d: S. Junk, arXiv:2307.05097, Theorem 1.2(ii), by hypercontractivity, for weights of finite support; S. Junk and H. Lacoin, arXiv:2612.34815 (21 December 2026), Proposition 1.1, for general weights. The method used here is Junk's. (2) For the continuous model R. Bazaes, I. Lammers and C. Mukherjee (Probab. Theory Related Fields 190 (2024), 753–801), Theorem 2.3, prove for every β < β_c that the limit has a moment of some order p > 1 (so Lemma 1 is known) and one of some order −q < 0, and all negative moments in the L² region. (3) All negative moments on Z^d: S. Junk and S. Nakajima (Probab. Math. Phys. 6 (2025), 819–856), Theorem 1.2, if p* > 1+2/d and the environment has a concentration property; in the L² region D. Lygkonis and N. Zygouras, arXiv:2005.12706, Proposition 4.2. (4) New as far as we can tell: (W3), all negative moments for every β < β_c in the continuous Gaussian model. Remark 4 of Bazaes, Lammers and Mukherjee calls this an open problem.
- **F4.** Section 8, item (4) of the theorem: the counterexample (D) of the sheet is proved only for 0 < β² < β²_{L²}.
- **F5.** Section 4.5, first part of (4.4): the suprema are over r ∈ [k,k+1]∩[τ,T−τ]. Otherwise the two factors of w_r(Q_z) are not independent for the last k.
- The sheet N214 uses its own text; it replaces Section 8.

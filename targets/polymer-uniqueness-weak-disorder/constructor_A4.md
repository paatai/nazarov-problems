Curated by Paata Ivanisvili

# N214, fourth part: the lattice Z^d (semidiscrete stochastic heat equation), all velocities

Problem N214, item (5) of "What remains open" on the sheet. Constructor report A4; it uses `constructor_A.md` ([A]) and `constructor_A2.md` ([A2]).
Started 00:00 PT, Tuesday 22 December 2026. Finished: see `MAIN_READY.txt`.

## 1. Status

**PROVED.** For the semidiscrete stochastic heat equation du = Δu dt+βu dW on Z^d, d ≥ 3 (independent Brownian motions at the sites; the model of Hurth–Khanin–Navarro Lameda, arXiv:2605.23222), in the whole L² region β²G < 1: on one event of probability one, for every fixed realisation and **all b ∈ R^d at once**, there is up to a factor exactly one positive global solution with −ln u(x,0) = b·x+o(|x|) (no stationarity, no measurability in ω); all positive ancient or global solutions are unique mixtures of these; almost sure pullback attraction for all sublinear data; almost sure attraction as t → ∞ for |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1.
Known before for this model: small β, b = 0, |ln f| ≤ c|x|^{1−ε}, convergence in probability, and uniqueness among time-stationary solutions that are measurable with respect to the past (arXiv:2605.23222, Theorems 2, 3).

*Why all b work with one β.* On the lattice there is no shear invariance; a velocity corresponds to a tilt of the walk. The walk tilted by λ jumps faster in every coordinate, so two independent copies meet less often than for λ = 0. So the L² region for b = 0 is an L² region for all b, with uniform constants.

*Not claimed:* β²G ≥ 1; discrete time; non-Gaussian noise. (In discrete time the critical point depends on the velocity, see arXiv:2611.02998, Section 1.3.)

## 2. Claims

> **Setting.** d ≥ 3; (W^x)_{x∈Z^d} independent two-sided standard Brownian motions; X the continuous-time simple random walk on Z^d with jump rate 1, p_t(x) = P_0(X_t = x). For s < t, x, y ∈ Z^d: 𝒵^{y,t}_{x,s} = E_X exp(β∫_s^tdW^{X_r}_r−½β²(t−s)), X the walk on [s,t] from x conditioned on X_t = y, independent of W; Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}. G = ∫_0^∞p_{2r}(0)dr. H(λ) = (1/d)Σ_i(cosh λ_i−1), v(λ) = ∇H(λ) = (1/d)(sinh λ_i)_i.
> A *positive solution on (−∞,t₀)* for fixed ω: u : Z^d×(−∞,t₀) → (0,∞), u(y,t) = Σ_xu(x,s)Z^{y,t}_{x,s}(ω) for all s < t < t₀, y ∈ Z^d.
>
> **Theorem 10.** Let d ≥ 3, β ≥ 0, β²G < 1. There are a version of the kernel, continuous in (s,t) and positive, and an event Ω₀ with P(Ω₀) = 1 such that for all ω ∈ Ω₀:
> (0) Z^{y,t}_{x,s} = Σ_zZ^{z,r}_{x,s}Z^{y,t}_{z,r}, s < r < t.
> (i) For every λ ∈ R^d there is a positive global solution 𝒦_λ, 𝒦_λ(0,0) = 1, continuous in (λ,t), |ln𝒦_λ(y,t)+λ·y−H(λ)t| ≤ C(ω)+m ln(1+|v(λ)|+|y|+|t|), m = m(d).
> (ii) Z^{y,t}_{x,s}/Z^{0,0}_{x,s} → 𝒦_λ(y,t) as s → −∞, x/s → v(λ), uniformly for (λ,y,t) in compact sets.
> (iii) Every positive solution on (−∞,t₀), t₀ ≤ ∞, is ∫𝒦_λ(·)μ(dλ) with exactly one Borel measure μ on R^d.
> (iv) If u is a positive solution on (−∞,t₀), t₁ < t₀, and for all i and both signs there are integers R_k → ∞ with −ln u(±R_ke_i,t₁) ≥ ±b_iR_k−o(R_k), then u = c𝒦_b. So for every b there is, up to a factor, exactly one positive global solution with −ln u(x,0) = b·x+o(|x|).
> (v) If |ln f_T(x)+b·x| ≤ ψ(|x|), ψ locally bounded, ψ(r)/r → 0, then u_T(y,t) = Σ_xf_T(x)Z^{y,t}_{x,−T} satisfies u_T(y,t)/u_T(0,0) → 𝒦_b(y,t) as T → ∞, uniformly on compact sets.
> (vi) If |ln f(x)+b·x| ≤ A(1+|x|)^σ, σ < 1, then u(y,t) = Σ_xf(x)Z^{y,t}_{x,s} satisfies max_{|y|≤ϖ}|ln[u(y,t)/u(0,t)]−ln[𝒦_b(y,t)/𝒦_b(0,t)]| → 0 as t → ∞.

## 3. Claim ledger

| Claim | Tag |
|---|---|
| Theorem 10 | [proved], Section 4 |

The structure of the proof is that of [A2], Section 4. All statements that change are proved here in full; where the argument is literally the same, this is said.

## 4. Proofs

Constants C, c depend on d, β and named parameters.

### 4.1 Random walk estimates

*Tilted walk.* For λ ∈ R^d let X^λ be the continuous-time walk with jump rates (1/2d)e^{±λ_i} in the directions ±e_i, and p^λ_t its transition function. Then p^λ_t(x) = e^{λ·x−tH(λ)}p_t(x), and the coordinates are independent. X^λ has the mean velocity v = v(λ), and the variance of its i-th coordinate per unit time is ς_i = (1/d)cosh λ_i; so 1/d ≤ ς_i ≤ |v_i|+1/d. The inverse of λ ↦ v(λ) is λ_i = arsinh(dv_i); it is Lipschitz with constant d. As a function of v, H = (1/d)Σ_i(√(1+d²v_i²)−1), which is Lipschitz too. The conditioned walks ("bridges") have the same law for all λ; so for bridges we may use p^λ instead of p with any λ. For t > 0 and any x, y, t' with t+t' > 0

(4.1) p_{t+t'}(y+x)/p_t(x) = e^{−λ·y+H(λ)t'}p^λ_{t+t'}(y+x)/p^λ_t(x) for every λ.

Let q^λ_t be the transition function in one dimension (λ ∈ R; v = sinh λ/d, ς = cosh λ/d).

(R1) q^λ_t(k) ≤ C(1+ςt)^{−1/2}.
(R2) |q^λ_t(vt+j)−(2πςt)^{−1/2}e^{−j²/(2ςt)}| ≤ C/(ςt) for ςt ≥ 1/d and vt+j ∈ Z. Hence for t ≥ 1 and |j| ≤ C₀(ςt)^{1/2}: q^λ_t(vt+j) ≥ c(C₀)(ςt)^{−1/2}.
(R3) q^λ_t(vt+j) ≤ C(1+ςt)^{−1/2}exp(−c min(j²/(ςt),|j|)).

*Proof.* q^λ_t(k) = (1/2π)∫_{−π}^πe^{−ikθ}exp(ςt(cosθ−1)+ivt sinθ)dθ, and 1−cosθ ≥ 2θ²/π²; this gives (R1). For k = vt+j compare exp(ςt(cosθ−1)+ivt(sinθ−θ)) with e^{−ςtθ²/2}: as |v| ≤ ς, the difference is at most e^{−2ςtθ²/π²}(ςtθ⁴+ςt|θ|³), whose integral is ≤ C/(ςt). This gives (R2); the lower bound follows if ςt is large, and if ςt is bounded and t ≥ 1, then λ, t and k−vt are in compact sets and q > 0. For (R3) let |η| ≤ 1. Then q^λ_t(vt+j) = exp(−ηj+t(H₁(λ+η)−H₁(λ)−ηv))q^{λ+η}_t(vt+j), H₁ = (cosh−1)/d, and H₁(λ+η)−H₁(λ)−ηv ≤ 2ςη². With η = sgn(j)min(|j|/(4ςt),1) the exponent is ≤ −½|η||j|; use (R1) for λ+η. ∎

(R4) Let X^λ, X̃^λ be independent. u_λ(r) := P(X^λ_r = X̃^λ_r) = Σ_xp^λ_r(x)² ≤ u_0(r) = p_{2r}(0) ≤ C(1+r)^{−d/2}. *Proof:* the i-th coordinate of X^λ−X̃^λ is a symmetric walk with total jump rate 2ς_i; so u_λ(r) = ∏_ie^{−2ς_ir}I_0(2ς_ir), and e^{−z}I_0(z) = (1/π)∫_0^πe^{−z(1−cosθ)}dθ is decreasing in z. ∎

(R5) q_t(k) = e^{−t/d}I_{|k|}(t/d) satisfies |k|/t−1/d ≤ ∂_t ln q_t(k) ≤ |k|/t and q_t(k−1) ≤ (1+2d|k|/t)q_t(k) for k ≥ 1, q_t(k+1) ≤ q_t(k) for k ≥ 0. *Proof:* I'_ν(z) = I_{ν+1}(z)+(ν/z)I_ν(z), 0 ≤ I_{ν+1} ≤ I_ν and I_{ν−1} = I_{ν+1}+(2ν/z)I_ν. ∎
Consequently, for t < t', y ∈ Z^d there are T₀, C such that for T ≥ T₀ and all v with vT ∈ Z^d

(4.2) p_{T+t}(y+vT)/p_{T+t'}(vT) ≤ C(1+|v|)^Cexp(−½(t'−t)|v|), p_{T+t}(y+vT)/p_T(vT) ≤ C(1+|v|)^Ce^{C|v|}.

(R6) *Bridges.* Let 𝐏 be the law of the walk from (z,−T₁) to (y,t'), T = T₁+t', and v₀ = (y−z)/T. If 1 ≤ T₂ ≤ T₁/2, |t'| ≤ T₂/20, then for u ≥ 1
 𝐏(X_{−T₂} = x) ≤ Cp^λ_{T₂+t'}(y−x), λ = λ(v₀), and 𝐏(|X_{−T₂}−(y−v₀(T₂+t'))| > u) ≤ C exp(−c min(u²/((1+|v₀|)T₂),u))(1+u)^C.
*Proof.* 𝐏(X_{−T₂} = x) = p^λ_{T₁−T₂}(x−z)p^λ_{T₂+t'}(y−x)/p^λ_T(y−z), the denominator is ≥ c∏(ς_iT)^{−1/2} by (R2) (j = 0), and p^λ_{T₁−T₂} ≤ C∏(ς_iT)^{−1/2} by (R1). Then use (R3) and ς_i ≤ 1+|v₀|. ∎

### 4.2 (W1)–(W3) on the lattice

For a law 𝐏 of a walk on an interval I let 𝓩_I[𝐏] = E^𝐏exp(βW(h_{I,X})−½β²|I|), h_{I,X}(r,x) = 1_I(r)1{X_r = x} ∈ L²(R×Z^d), W(h) = Σ_x∫h(r,x)dW^x_r. Then E𝓩_I[𝐏]𝓩_{I'}[𝐏'] = E^{𝐏⊗𝐏'}exp(β²∫_{I∩I'}1{X_r = X̃_r}dr). For λ ∈ R^d let Z^{+,τ}_{z,s,λ}, Z^{−,τ}_{w,t,λ} be the partition functions on [s,s+τ], [t−τ,t] of the walk X^λ that starts at (z,s), respectively of the process r ↦ w−X^λ_{t−r} that ends at (w,t) (X^λ from 0). Fix γ with β² < γ < 1/G. L_I = ∫_I1{X_r = X̃_r}dr.

**Lemma L1.** (W1) E(𝒵^{w,t}_{z,s})² ≤ C for all s < t, z, w. (W2) For every ϖ there is C_ϖ such that for |v(λ)| ≤ ϖ, T = t−s ≥ 16, all z, w: E|𝒵^{w,t}_{z,s}−Z^{+,√T}_{z,s,λ}Z^{−,√T}_{w,t,λ}| ≤ C_ϖ(T^{−1/8}+|v(λ)−(w−z)/T|^{1/8}). (W3) E(𝒵^{w,t}_{z,s})^{−q}, E(Z^{±,τ}_{·,λ})^{−q} ≤ C_q for all q < ∞ and all parameters (all λ ∈ R^d).

*Proof.* *(a) Exponential moments.* For X^λ, X̃^λ from the same point, E e^{γL_{[0,∞)}} = Σ_nγ^n∫_{0<r₁<…<r_n}P(X^λ_{r_i} = X̃^λ_{r_i} ∀i)dr ≤ Σ(γG)^n < ∞ by (R4). For two independent bridges from (0,0) to (D,T), T ≥ 1, let λ = λ(D/T). With gaps ρ₁,…,ρ_{n+1} (ρ_{n+1} = T−r_n)
 P(X_{r_i} = X̃_{r_i} ∀i ≤ n) = p^λ_T(D)^{−2}Σ_{x₁,…,x_n}∏_{i=1}^{n+1}p^λ_{ρ_i}(x_i−x_{i−1})², x₀ = 0, x_{n+1} = D.
Some gap ρ_k is ≥ T/(n+1); by (R1) and (R2) p^λ_{ρ_k}(·)² ≤ C(n+1)^dp^λ_T(D)² (the mean of p^λ_T is D). The rest of the sum factorizes into a chain from 0 and a chain from D and equals ∏_{i≠k}u_λ(ρ_i) ≤ ∏_{i≠k}u_0(ρ_i). So E^{br⊗br}e^{γL_{[0,T]}} ≤ CΣ_nγ^n(n+1)^{d+1}G^n ≤ C, uniformly in D and T ≥ 1; for T ≤ 1 it is ≤ e^γ. This gives (W1) and the exponential moments needed for (W3).
*(b) (W3)* is proved as in [A2], Section 4.6: ⟨h_{I,X},h_{I,X̃}⟩ = L_I ≥ 0; the law 𝐏 is approximated by finite mixtures by sampling the path on a grid of times and truncating it to a finite set (∫1{X^{(n)}_r ≠ X_r}dr → 0 for every path); the exponential moments with γ' = (β²+γ)/2 are those of (a).
*(c) The middle window.* Let τ = √T, I = [0,τ]∪[T−τ,T], (z,s) = (0,0), (w,t) = (D,T). As in (a), and with the counting argument of [A2], Section 4.6(d): if some r_i ∈ (τ,T−τ), then (after a time reversal if necessary, which preserves the law of the pair of bridges up to the reflection x ↦ D−x) there are a gap ρ_j ≥ τ/n and another gap ρ_k ≥ T/(2n); the k-th factor is ≤ C(2n)^dp^λ_T(D)², and ∫_{τ/n}^∞u_0 ≤ C(n/τ)^{(d−2)/2}. So E^{br⊗br}[e^{β²L_{[0,T]}}−e^{β²L_I}] ≤ CΣ_nβ^{2n}n^{C}G^{n−1}τ^{−(d−2)/2} ≤ Cτ^{−(d−2)/2}, and this is ‖𝒵^{D,T}_{0,0}−𝓩_I[br]‖₂².
*(d) The ends.* Let λ₀ = λ(D/T), v₀ = D/T. On I the bridge has with respect to the product of the walk X^{λ₀} from (0,0) and the one that ends at (D,T) the density ρ = p^{λ₀}_{T−2τ}(x₂−x₁)/p^{λ₀}_T(D), x₁ = v₀τ+g₁, x₂ = D−v₀τ−g₂, g₁, g₂ independent centred, x₂−x₁ = v₀(T−2τ)−g₁−g₂. By (R1), (R2) ρ ≤ C and |ρ−1| ≤ C(τ/T+Σ_i(g₁+g₂)_i²/(ς_iT)+T^{−1/2}), and by (R3) E|(g₁+g₂)_i|^{2κ} ≤ C_κ(ς_iτ)^κ. So ‖ρ−1‖_{L^κ} ≤ C_κT^{−1/2} for every κ < ∞, uniformly in D. As in [A2], Section 4.6, (W2), (2), ‖𝓩_I[br]−Z^{+,τ}_{0,0,λ₀}Z^{−,τ}_{D,T,λ₀}‖₂ ≤ CT^{−1/2}.
*(e) Change of the tilt.* We may assume |v(λ)−v₀| ≤ 1, so λ, λ₀ are in a compact set and h := |λ−λ₀| ≤ d|v(λ)−v₀|; let h ≤ 1 (otherwise the claim is trivial). Let S = min(τ,1/h). As in (c), ‖Z^{±,τ}_{·,λ}−Z^{±,S}_{·,λ}‖₂² = E[e^{β²L_{[0,τ]}}−e^{β²L_{[0,S]}}] ≤ Σ_nβ^{2n}nG^{n−1}∫_{S/n}^∞u_0(r)dr ≤ CS^{−(d−2)/2} (it is 0 if S = τ), and the same for λ₀. On a window of length S the density between the two walks is exp((λ−λ₀)·Y−S(H(λ)−H(λ₀))), Y the increment; its L^κ distance from 1 is ≤ C(h²S)^{1/2} ≤ Ch^{1/2}. So ‖Z^{±,τ}_{·,λ}−Z^{±,τ}_{·,λ₀}‖₂ ≤ C(h^{(d−2)/4}+h^{1/2}) ≤ Ch^{1/4}. (c)–(e) give (W2). ∎

### 4.3 Crude bounds and straightness

**Lemma L2.** (a) The kernel has a version that is positive and continuous in (s,t), and (0) holds on one event for all parameters; for η, ε ∈ (0,1), a.s. sup{𝒵_q^{±1}(1+|q|)^{−ε} : q = (x,s,y,t), η ≤ t−s ≤ 1/η} < ∞. (b) There is m = m(d) with 𝒵_q^{±1} ≤ C(ω)(1+|q|)^m for all q with t−s ≥ 1.

*Proof.* (a) For time gaps ≤ 2/η all positive and negative moments of 𝒵_q are bounded by Jensen's inequality ([A2], Lemma B1). *Time regularity.* Let q = (x,s,y,t), q' = (x,s',y,t'), T = t−s, T' = t'−s', h = |q−q'|, and let ϕ : [s,t] → [s',t'] be affine. Let N be the number of jumps. Given N and the jump chain, the jump times of a bridge are uniformly distributed (ordered); so if X has the bridge law 𝐏 on [s,t], X∘ϕ^{−1} has on [s',t'] the density (T/T')^N/E'(T/T')^N with respect to the bridge law 𝐏' there. Moreover N ≤ |y−x|₁+2M with M = ΣM_i, where M_i (the number of jumps in coordinate i against the direction of y_i−x_i) has weights ∝ a^{2k}/((k+|y_i−x_i|)!k!), a = T/(2d), and so is stochastically dominated by a Poisson variable with mean a². Hence E N^k ≤ C_{k,η}(1+|x−y|)^k. The paths X and X∘ϕ^{−1} differ at times of total length ≤ C(1+N)h, so ‖:e^{βW(h_X)}:−:e^{βW(h_{X∘ϕ^{−1}})}:‖_r ≤ C_r((1+N)h)^{1/2}; and the density differs from 1 by at most C(1+N)h e^{CNh}. For h(1+|x−y|)² ≤ c this gives ‖𝒵_q−𝒵_{q'}‖_r ≤ C_{r,η}(1+|x−y|)h^{1/2} by Minkowski's inequality, and for larger h the bound (with (1+|x−y|)^2h^{1/2}) is trivial. The same holds for 𝒵^{−1}. Kolmogorov's criterion in the two time variables on unit squares, for each pair (x,y), with r large, and summation over (x,y) and the squares with the weight (1+|q|)^{−εr} give the bounds as in [A], Lemma 6. (0) holds a.s. for fixed parameters, hence for rational times, and for all times by continuity and dominated convergence, because p_t(x) decays faster than exponentially, uniformly for t in bounded sets.
(b) E Σ_{k<l}Σ_{z,w∈Z^d}(1+|k|+|l|+|z|+|w|)^{−2d−4}(𝒵^{w,l}_{z,k}+(𝒵^{w,l}_{z,k})^{−1}) < ∞ (k, l integers) by (W3); so the bound holds for integer times with m = 2d+4. For t−s > 6 let k = ⌊s⌋+2, l = ⌈t⌉−2. By (0), 𝒵^{y,t}_{x,s} = E^{br}[𝒵^{X_k,k}_{x,s}𝒵^{X_l,l}_{X_k,k}𝒵^{y,t}_{X_l,l}], where the expectation is over (X_k,X_l) under the bridge law from (x,s) to (y,t), and by Jensen's inequality (𝒵^{y,t}_{x,s})^{−1} ≤ E^{br}[(𝒵^{X_k,k}_{x,s}𝒵^{X_l,l}_{X_k,k}𝒵^{y,t}_{X_l,l})^{−1}]. By (a) and the bound at integer times both are ≤ C(ω)E^{br}(1+|q|+|X_k|+|X_l|)^C ≤ C(ω)(1+|q|)^C, since the bridge has at most |y−x|₁+2M jumps, and M has polynomial moments in T by the domination above. ∎

Let Ω₁ be the event of Lemma L2. Q^{y,t}_{x,s} is the quenched polymer, as in [A2].

**Lemma L3.** Let α ∈ (0,1], ϵ ∈ (0,1/20]. There is T(ω) such that for T ≥ T(ω), |l| ≤ T^{1/α}, 20(1+|y|+|t'|) ≤ T, (1+|v₀|)^{2/ϵ} ≤ T, T' ≥ 2T, x = y−v₀(t'+T') ∈ Z^d:
 Q^{y,l+t'}_{x,l−T'}(|X_{l−T}−(y−v₀(t'+T))| > 10T^{1/2+ϵ}) ≤ exp(−T^ϵ).

*Proof.* As [A2], Lemma B3, with the same times T_k and deviations Δ_k. Given X_{l−T_{k+1}} = z, the law of X_{l−T_k} under the bridge has the mean 𝔪(l−T_k)+ρ_kΔ_{k+1} (the increments of a bridge are exchangeable, so its mean is linear in time). If |Δ_{k+1}| ≤ 10T_{k+1}^{1/2+ϵ}, the velocity from z to the end point is ≤ |v₀|+1. By (R6) with u = T_k^{1/2+ϵ} and (1+|v₀|) ≤ T_k^{ϵ/2}, the bridge deviates from its mean by more than u with probability ≤ C exp(−cT_k^{3ϵ/2})T_k^C, also with a polynomial weight; the density of the quenched law with respect to the bridge law is polynomially bounded by Lemma L2(b). The rest is the same. ∎

**Lemma L4.** There are m' = m'(d), C(ω) such that for all l, t' ∈ R, y ∈ Z^d, T' ≥ 1 with T'+t' ≥ 1, x ∈ Z^d, v = −x/T': 𝒵^{y,l+t'}_{x,l−T'}/𝒵^{0,l}_{x,l−T'} lies between C(ω)^{∓1}𝒩^{∓m'}, 𝒩 = 1+|v|+|y|+|t'|+|l|.

*Proof.* As [A2], Lemma B4, with T = max(T(ω),A₀𝒩^{50}) (Lemma L3 with α = 1, ϵ = 1/20) and U = {z : |z+vT| ≤ T^{3/5}}. Instead of [A2] (4.1) use (4.1) above with t = T, x replaced by −z and λ = λ(v_z), v_z = −z/T: then −z is the mean of p^λ_T, and −z+y−v_z(T+t') = y−v_zt', so by (R2)
 (4.3) p_{T+t'}(y−z)/p_T(−z) = e^{−λ(v_z)·y+H(λ(v_z))t'}(1+O(|t'|/T+(|y|+|v_z||t'|)²/T+T^{−1/2})) if the error terms are ≤ 1.
As λ(·) and H(λ(·)) are Lipschitz functions of v, for z ∈ U the exponent differs from −λ(v)·y+H(λ(v))t' by at most CT^{−2/5}(|y|+|t'|) ≤ 1. The same formula holds at x (T' instead of T). ∎

**Lemma L5 (compactness)** is [A2], Lemma B5, with sums instead of integrals: ψ_{y,t}(x) = Z^{y,t}_{x,s}/Z^{0,k}_{x,s} → 0 as |x| → ∞, uniformly for y in finite sets and t ∈ [t_a,t_b], s < t_a, t_b < k, by Lemma L2(a) and p_{t−s}(y−x)/p_{k−s}(x) ≤ C(1+|x|)^{|y|₁}((t−s)/(k−s))^{|x|₁}e^{C} (by (R5)).

### 4.4 The main proposition

Everything in [A2], Section 4.2 is used with the following changes. Velocities v ∈ V_T, |v| ≤ ϖ+1; λ = λ(v) is in a compact set. Brownian motion with drift v is replaced by the walk X^λ, so q^e_j(w) = p^λ_{L_j+t_e}(y_e−w) and Z^{±,τ}_{·,v} becomes Z^{±,τ}_{·,λ}; integrals over space are sums over Z^d; the tubes 𝕋_j = {z ∈ Z^d : |z+vL_j| ≤ L_j^{1/2}T^ϵ} are the same. (W2) is used with this λ and constants that depend on ϖ.

*Lemma B6* is unchanged. *Lemma B7:* the only computation is the ratio q^e_z(w)/q^e_{j−1}(w) for z ∈ 𝕋_j, w ∈ 𝕋_{j−1}. Write z = y_e−v(L_j+t_e)+ζ, w = y_e−v(L_{j−1}+t_e)+ω, |ζ| ≤ 2L_j^{1/2}T^ϵ, |ω| ≤ 2L_{j−1}^{1/2}T^ϵ. Let v_z = (y_e−z)/(L_j+t_e) = v−ζ/(L_j+t_e), λ_z = λ(v_z). Since bridges do not depend on the tilt,
 q^e_z(w)/q^e_{j−1}(w) = [p^{λ_z}_{ℓ_j}(w−z)/p^{λ_z}_{L_j+t_e}(y_e−z)]·[p^{λ_z}_{L_{j−1}+t_e}(y_e−w)/p^λ_{L_{j−1}+t_e}(y_e−w)].
In the first factor y_e−z is the mean of p^{λ_z}_{L_j+t_e}, and w−z−v_zℓ_j = ω−ζ(L_{j−1}+t_e)/(L_j+t_e) = O(L_{j−1}^{1/2}T^ϵ); so by (R2) it is 1+O(T^{2ϵ}L_{j−1}/L_j+L_j^{−1/2}). The second factor is
 exp((λ_z−λ)·(y_e−w)−(L_{j−1}+t_e)(H(λ_z)−H(λ))) = exp(−(λ_z−λ)·ω−(L_{j−1}+t_e)[H(λ_z)−H(λ)−(λ_z−λ)·v]),
 and |λ_z−λ| ≤ C|ζ|/L_j ≤ CL_j^{−1/2}T^ϵ, so the exponent is O(T^{2ϵ}(L_{j−1}/L_j)^{1/2})+O(T^{2ϵ}L_{j−1}/L_j). So the ratio is 1+O(T^{2ϵ−1/(8N)}) = 1+O(T^{−1/(16N)}), as in [A2]. *Lemma B8:* the probability that the walk X^λ that ends at w' ∈ 𝕋_{i−1} is outside 𝕋_{j−1} at level j−1 is ≤ C exp(−cT^{2ϵ})+C exp(−cL_{j−1}^{1/2}) by (R3). *Lemmas B9, B10* are unchanged (U^e_i is a sum over |z| ≤ T²). *Proposition B11:* in (α) use Lemma L3 (the velocities are bounded); in (β) the bridge from (z',l−2T), |z'| ≤ T^{3/2}, satisfies P(X_{l−T} = z) ≤ Ce^{−c|z|} for |z| > T² by (R6); in (δ) use (4.3): for z ∈ 𝕋_i, |v_z−v| ≤ L_i^{−1/2}T^ϵ and |y| ≤ T^ϵ, so p_{L_i+t'}(y−z)/p_{L_i}(−z) = e^{−λ·y+H(λ)t'}(1+O(T^{−1/40})). So [A2] (4.2) holds for all x = −v'T' ∈ Z^d, T' ≥ 4T, |v'−v| ≤ √dT^{−1/4}, with κ = e^{−λ·y+H(λ)t'}S^{e₁}_i/S^{e₀}_i, outside an event of probability ≤ CT^{−C'}.

### 4.5 Proof of Theorem 10

*Limits.* As in [A2], Section 4.3: for each y ∈ Z^d and rational t, a.s. the quotients Z^{y,t}_{−v'T',−T'}/Z^{0,0}_{−v'T',−T'} (v'T' ∈ Z^d) form a uniform Cauchy family for |v'| ≤ ϖ: for T', T'' ≥ 4·2^k and |v'−v''| ≤ ½2^{−k/4} (then v', v'' are within √d2^{−k/4} of the same point of V_{2^k}) they differ by a factor 1+O(2^{−kc}). By Lemma L5 they converge as T' → ∞, v' → v, for all (y,t), locally uniformly, to a function 𝒦_λ(y,t), λ = λ(v), that is continuous in (λ,t) and is a global solution. By (4.3) with v_z = v', G_λ(y,t) := 𝒦_λ(y,t)e^{λ·y−H(λ)t} = lim𝒵^{y,t}_{−v'T',−T'}/𝒵^{0,0}_{−v'T',−T'}, and Lemma L4 gives (i). This also proves (ii).

*Classification (iii).* We follow [A], Theorem D, with v ranging over T^{−1}Z^d. Let u be a positive solution on (−∞,t₀), t_* < t₀, and let ν_T be the image of the measure u(x,−T)Z^{0,t_*}_{x,−T} (on Z^d) under x ↦ v = −x/T, T ∈ N; its mass is u(0,t_*). Then u(y,t) = ∫k_T(v;y,t)ν_T(dv), k_T(v;y,t) = Z^{y,t}_{−vT,−T}/Z^{0,t_*}_{−vT,−T} = [p_{T+t}(y+vT)/p_{T+t_*}(vT)]·(a quotient of 𝒵's that lies between C^{∓1}(1+|v|)^{∓2m'}). For t < t' < t₀, t' > t_*, (4.2) gives k_T(v;y,t)/k_T(v;0,t') ≤ C(1+|v|)^Ce^{−½(t'−t)|v|} for T ≥ T₀, which tends to 0 as |v| → ∞ uniformly in T. So, as in Step 2 of [A], Theorem D, the family (ν_T) is tight, the tails of ∫k_Tdν_T are uniformly small, and along a subsequence u(y,t) = ∫[𝒦_λ(y,t)/𝒦_λ(0,t_*)]ν(dλ) (after the change of variables v ↦ λ(v)). *Uniqueness of μ* (Step 3): the measure x ↦ 𝒦_λ(x,−T)Z^{0,t_*}_{x,−T} has mass 𝒦_λ(0,t_*), and with T' = T+t_* it equals
 e^{−λ·x−H(λ)T}G_λ(x,−T)p_{T'}(−x)𝒵^{0,t_*}_{x,−T} = e^{H(λ)t_*}p^λ_{T'}(−x)G_λ(x,−T)𝒵^{0,t_*}_{x,−T} ≤ C_λ(T+|x|)^Cp^λ_{T'}(−x);
 by (R3) it is concentrated on |x+v(λ)T'| ≤ δT, up to a mass that tends to 0. The rest of Step 3 is unchanged.
*(iv)* is Step 4 of [A], Theorem D, with v replaced by λ: for λ₀ ∈ supp μ, u(x,t₁) ≥ c(1+|x|)^{−m'}e^{−λ₀·x−δ|x|}.
*(v)* (Step 5): e^{−b·x}p_T(−x) = e^{H(b)T}p^b_T(−x). Put j = −x−v(b)T. The denominator u_T(0,0) is ≥ e^{H(b)T−εC_bT−C_ε}(T+1)^{−C} (terms with |j| ≤ √T, (R2)). The part of the numerator with |j| > δT is, by (R3), (4.2) (second bound) and the polynomial bounds, at most
 e^{H(b)T}Σ_{|j|>δT}exp(−c_b min(|j|²/T,|j|)+ε|x|+C_ε+C(1+|j|/T))(T+|x|)^C ≤ e^{H(b)T}exp(−½c_bδ²T) for small ε = ε(δ,b) and large T, since min(|j|²/T,|j|) ≥ δ|j| and |x| ≤ C_bT+|j| ≤ (C_b/δ+1)|j| (δ ≤ 1).
So ν_T concentrates at v(b), and (v) follows as in [A].
*(vi)* As in [A2], Section 4.4, with base times k ∈ N, T = k^α and e₁ = (w,k), w ∈ Z^d, |w| ≤ T^ϵ. Now there are only CT^{dϵ} points w, so by the Borel–Cantelli lemma a.s. for all large k none of the events 𝓑_T(k,(w,k)) occurs, and no exceptional set of w is needed. For t ∈ [k+1,k+2] and x with |x+v(b)T'| ≤ ½T^{−1/4}T' we have Z^{y,t}_{x,s}/Z^{0,k}_{x,s} = Σ_w[Z^{w,k}_{x,s}/Z^{0,k}_{x,s}]Z^{y,t}_{w,k}; for |w| ≤ T^ϵ the bracket is κ_k(w)(1+O(T^{−c})). For |w| > T^ϵ it is ≤ C(ω)(k+|w|)^{m'}(C(1+|w|/T'))^{|w|₁} by Lemma L4 and (R5) (|x|/T' ≤ C), while Z^{y,t}_{w,k} ≤ C(ω)(k+|w|)^C(C/(1+|w|₁))^{|w|₁}, because I_n(z) ≤ (z/2)^ne^z/n! and t−k ≤ 2. The product is ≤ C(ω)(k+|w|)^C(C/min(|w|₁,T'))^{|w|₁}, so these terms add up to ≤ exp(−T^ϵ) for large k. So [A2] (4.3) holds, and the comparison of the solution u with 𝒦_b is the same, with p^b_{T₁} instead of the Gaussian density and (R3) for its tails: with z = y−x−v(b)T₁ and |Ψ(x)| ≤ C'(T₁^σ+|z|^σ) the terms with |z| > T₁^{1−δ} contribute at most e^{−b·y+H(b)T₁}exp(−c_bT₁^{1−2δ}) for large T₁, because min(|z|²/T₁,|z|) ≥ |z|T₁^{−δ} ≥ T₁^{1−2δ} there, |z|T₁^{−δ} ≥ |z|^σT₁^{(1−σ)/2} and σ < 1−2δ. ∎

## 5. Bearing on the sheet; what stays open

This settles item (5) of the list "What remains open" of the sheet (Z^d: b ≠ 0, merely sublinear data) for the semidiscrete model with Gaussian noise, in the whole L² region and in the almost sure form. Open: weak disorder outside the L² region on Z^d for b ≠ 0 (here the tilted walks have moments of the partition function at least as good as for b = 0 in L²; whether this is so for p < 2 I did not examine), discrete time, non-Gaussian weights.

## 6. Literature and novelty

Sources as in [A], Section 6. KNOWN: for b = 0 and small β, attraction in probability for |ln f| ≤ c|x|^{1−ε} and uniqueness of time-stationary past-measurable solutions with |ln Z(y)| = o(|y|^{1−ε}) (arXiv:2605.23222, Theorems 2, 3; the factorization formula is in arXiv:2605.09377); the authors announce the extension to all b. Theorem 10: NEW AS FAR AS WE CAN TELL (all b at once, whole L² region, sublinear data, fixed realisation, classification). The remark that tilting increases transience in continuous time is elementary.

## 7. What an auditor should attack hardest

1. (R4) and Lemma L1(a): uniformity of the exponential moments in the displacement D.
2. Section 4.4, Lemma B7: the two factors, in particular that the additive error C/(ςt) in (R2) is harmless because the first factor is evaluated at the mean up to O(L_{j−1}^{1/2}T^ϵ).
3. (4.2): uniformity in T ≥ T₀ for |v| → ∞ (this replaces the Gaussian growth e^{|v|²t/2}; H(λ(v)) grows only linearly in |v|).
4. Lemma L2(a): time regularity when many jumps occur.
5. Lemma L3: the condition (1+|v₀|)^{2/ϵ} ≤ T.
6. (vi): the bound for |w| > T^ϵ.

## 8. Proposed text for the sheet (LaTeX)

```latex
\paragraph{The lattice.}
Let $d\ge3$, $(W^x)_{x\in\mathbb Z^d}$ independent Brownian motions, and let $Z^{y,t}_{x,s}$ be the fundamental solution of
$du=\Delta u\,dt+\beta u\,dW$ on $\mathbb Z^d$, $\Delta u(y)=\frac1{2d}\sum_{|z-y|=1}(u(z)-u(y))$. Let $p_t$ be the heat kernel
and $\beta^2\int_0^\infty p_{2r}(0)\,dr<1$ (the $L^2$ region). Then all statements of the previous theorem hold with
$H(\lambda)=\frac1d\sum_i(\cosh\lambda_i-1)$ in place of $\frac12|\lambda|^2$ and with the condition $x/s\to\nabla H(\lambda)$: on one event of
probability one, for every fixed realisation and all $b\in\mathbb R^d$ at once, there is up to a factor exactly one positive
global solution with $-\ln u(x,0)=b\cdot x+o(|x|)$; every positive global solution is a unique mixture of these; solutions with
data $e^{-b\cdot x-\Psi(x)}$ at time $-T$, $\Psi(x)=o(|x|)$, are attracted almost surely as $T\to\infty$; and as $t\to\infty$ if
$|\Psi(x)|\le A(1+|x|)^\sigma$, $\sigma<1$. One $\beta$ works for all $b$ because the walk tilted by $\lambda$ jumps faster in each
coordinate, so that two copies of it meet less often than for $\lambda=0$. (For $b=0$, small $\beta$ and convergence in probability this
is due to Hurth, Khanin and Navarro Lameda.)
```

## Errata after the audit (22 December 2026, 01:48 PT)

The hostile audit (`audit_hostile_B.md`) and the blind reconstruction (`blind_reconstruction_A2.md`) found no error in a proof. The following corrections concern the text around the theorems. The labels F1–F8 are those of the audit.

- **F2.** Section 1: instead of "the critical point depends on the velocity" read "Junk and Lacoin (arXiv:2611.02998, Section 1.3) expect that in discrete time the critical point decreases under a tilt".
- **F7.** Sections 1 and 5: for data with merely Ψ(x) = o(|x|) at time 0 the convergence as t → ∞ holds in probability, for each fixed velocity. It follows from (v), because the noise is stationary in time. Almost sure convergence is proved for |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1.
- The sheet N214 uses its own text; it replaces the sheet text of this file.

Curated by Paata Ivanisvili

# N214, second part: almost sure uniqueness of global solutions in the whole L² region

Problem N214. Constructor report A2, continuation of `constructor_A.md` (called [A] here; it is not changed).
Started 23:20 PT, Monday 21 December 2026. Finished: see `MAIN_READY.txt`.

## 1. Status

**PROVED** for all β with β² < β²_{L²} (the L² region of weak disorder), φ ≥ 0 bounded with compact support, d ≥ 3:
all statements of [A], Theorem 1 and Corollary 3 (one event of probability one; every fixed realisation; all velocities at once; anticipating solutions included; classification of all positive solutions; almost sure pullback attraction for all sublinear data), and the almost sure attraction as t → ∞ for data b·x+Ψ, |Ψ(x)| ≤ A(1+|x|)^σ, for **every** σ < 1 with the same β.
The only change is the normalisation: the solution with velocity v is normalised by 𝒦_v(0,0) = 1 (and not by its mean).
The proof does not use high moments. It is given under three hypotheses (W1)–(W3) on point-to-point partition functions (bounded p-th moments for one p > 1, factorization in L¹ with a polynomial rate, bounded negative moments); Section 4.6 verifies them in the L² region.

*Not claimed:* the rest of weak disorder, i.e. (W1)–(W3) beyond the L² region; other forcings.
*Correction to [A]:* the heuristic Remark (1) in Section 5 of [A] ("the answer is probably no") is wrong: statement (vi) below holds for all σ < 1 with one β. That remark was marked as heuristic and is not used in [A].

## 2. Claims

> **Setting.** As in [A]: d ≥ 3, W space-time white noise on R×R^d, φ bounded, measurable, with compact support, R(x) = ∫φ(x+w)φ(w)dw, 𝒵^{y,t}_{x,s} = E_X exp(β∫_s^t∫φ(X_r−w)W(dr,dw)−½β²R(0)(t−s)), X the Brownian bridge from (x,s) to (y,t), Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}. A *positive solution on (−∞,t₀)* for a fixed ω is a function u : R^d×(−∞,t₀) → (0,∞), Borel in space, with u(y,t) = ∫u(x,s)Z^{y,t}_{x,s}(ω)dx for all s < t < t₀, y ∈ R^d; no measurability in ω is assumed.
> β²_{L²} = sup{γ ≥ 0 : E exp(γ∫_0^∞R(√2B_r)dr) < ∞}, B a standard Brownian motion in R^d with B_0 = 0.
>
> **Theorem 5.** Let φ ≥ 0, β ≥ 0 and β² < β²_{L²}. The kernel has a version that is continuous and positive on {s < t}, and there is an event Ω₀, P(Ω₀) = 1, such that for every ω ∈ Ω₀:
> (0) Z^{y,t}_{x,s} = ∫Z^{z,r}_{x,s}Z^{y,t}_{z,r}dz for all s < r < t, x, y.
> (i) There is a continuous (v,y,t) ↦ 𝒦_v(y,t) > 0, 𝒦_v(0,0) = 1, such that every 𝒦_v is a positive global solution and |ln𝒦_v(y,t)+v·y−½|v|²t| ≤ C(ω)+m ln(1+|v|+|y|+|t|), m = m(d).
> (ii) Z^{y,t}_{x,s}/Z^{0,0}_{x,s} → 𝒦_v(y,t) as s → −∞, x/s → v, uniformly for (v,y,t) in compact sets.
> (iii) For every t₀ ∈ (−∞,∞] and every positive solution u on (−∞,t₀) there is exactly one Borel measure μ with u(y,t) = ∫𝒦_v(y,t)μ(dv), y ∈ R^d, t < t₀.
> (iv) If b ∈ R^d, u is a positive solution on (−∞,t₀), t₁ < t₀, and for every i ≤ d and both signs there is a sequence R_k → ∞ with −ln u(±R_ke_i,t₁) ≥ ±b_iR_k−o(R_k), then u = c𝒦_b, c > 0. In particular for every b there is, up to a positive factor, exactly one positive global solution with −ln u(x,0) = b·x+o(|x|).
> (v) If b ∈ R^d, ψ ≥ 0 is locally bounded, ψ(r)/r → 0, and f_T (T ≥ 1) are Borel with |ln f_T(x)+b·x| ≤ ψ(|x|), then u_T(y,t) = ∫f_T(x)Z^{y,t}_{x,−T}dx satisfies u_T(y,t)/u_T(0,0) → 𝒦_b(y,t) (T → ∞), locally uniformly in (y,t).
> (vi) If b ∈ R^d, s ∈ R, σ ∈ (0,1), A, ϖ < ∞, and f is Borel with |ln f(x)+b·x| ≤ A(1+|x|)^σ, then u(y,t) = ∫f(x)Z^{y,t}_{x,s}dx satisfies sup_{|y|≤ϖ}|ln[u(y,t)/u(0,t)]−ln[𝒦_b(y,t)/𝒦_b(0,t)]| → 0 as t → ∞.
> (vii) For every (y,t) and v ∈ R^d there is exactly one one-sided polymer ending at (y,t) (defined as in [A], Corollary 3) with X_s/s → v in probability as s → −∞; all others are mixtures of these.
>
> **Hypothesis (W).** There are p ∈ (1,2], θ ∈ (0,1] and constants C_W, C_q (q < ∞) such that for all s < t, T = t−s, z, w, a ∈ R^d, τ > 0:
> (W1) ‖𝒵^{w,t}_{z,s}‖_p ≤ C_W;
> (W2) if T ≥ 16: E|𝒵^{w,t}_{z,s}−Z^{+,√T}_{z,s,a}Z^{−,√T}_{w,t,a}| ≤ C_W(T^{−θ}+|a−(w−z)/T|^θ);
> (W3) E(𝒵^{w,t}_{z,s})^{−q} ≤ C_q, E(Z^{+,τ}_{z,s,a})^{−q} ≤ C_q, E(Z^{−,τ}_{w,t,a})^{−q} ≤ C_q for all q < ∞.
> Here Z^{+,τ}_{z,s,a} is the partition function on [s,s+τ] of Brownian motion with drift a that starts at (z,s), and Z^{−,τ}_{w,t,a} the one on [t−τ,t] of Brownian motion with drift a that ends at (w,t) (position w−a(t−r)+B_{t−r} at time r).
>
> **Theorem 6.** (a) If (W) holds for some β ≥ 0 and some bounded φ with compact support (of any sign), then all conclusions of Theorem 5 hold for this β, φ. (b) If φ ≥ 0 and β² < β²_{L²}, then (W) holds, with p = 2 and θ = 1/8.

Theorem 5 is Theorem 6(a)+(b). For Φ = −ln u this is the statement of the conjecture in the whole L² region (as in [A], Corollary 4, now also with the last assertion for every σ < 1).

## 3. Claim ledger

| Claim | Tag |
|---|---|
| Theorem 6(a) | [proved], Sections 4.1–4.5 |
| Theorem 6(b) | [proved], Section 4.6 |
| Theorem 5 | [proved] |
| Weak disorder outside the L² region | [conditional on (W)] |

Used from [A]: the densities in the proof of Lemma 3(c), (d), Lemma 5 (method), Lemma 6 (uniform bounds), Theorem D (deterministic), the proof of Corollary 3.

## 4. Proofs

**The idea.** For fixed x the ratio K(x) = Z^{y,t}_{x,s}/Z^{0,0}_{x,s} is harmonic for the polymer that starts at x and ends at (0,0): K(x) is the mean of K over the position at any later time. We look at the positions at the times −L_N, …, −L_1, −L_0 with L_j = T^{1/4+j/(4N)}, and call a point z at time −L_j good if in the window (−L_j,−L_{j−1}) factorization works at z *averaged against the later environment*. From a good point the polymer forgets where it came from: K takes almost the same value at all good points of a level. Given the later environment, a point is bad only with probability T^{−c}. Reading the levels from the past to the future one can multiply these probabilities. So (1) paths that are bad at n consecutive levels have a weight ≤ T^{−cn}, which beats the number of starting points, and (2) among M(n+1) levels there is, with probability 1−T^{−cM}, a level at which *all* polymers from the far past are good, whatever their starting point. At such a level K is constant up to a factor 1+O(T^{−c}).

Constants C, c depend on d, φ, β, the constants in (W) and on parameters that are named; C(ω) is random and finite. For s < r < t the *quenched polymer* Q^{y,t}_{x,s} is the law of the Markov chain/process with f.d.d. ∏Z/Z^{y,t}_{x,s}; under it X_r has the density Z^{z,r}_{x,s}Z^{y,t}_{z,r}/Z^{y,t}_{x,s} = π(z)𝒵^{z,r}_{x,s}𝒵^{y,t}_{z,r}/𝒵^{y,t}_{x,s}, π the density of X_r for the Brownian bridge. For an event E that depends on the path, 𝒵^{y,t}_{x,s}[E] := 𝒵^{y,t}_{x,s}Q^{y,t}_{x,s}(E). All conditional expectations below are of non-negative functions, so Tonelli's theorem applies.

### 4.1 Crude bounds for all parameters

**Lemma B1 (bounded time gaps; every β ≥ 0).** The kernel has a continuous positive version on {s < t} that satisfies (0) for all s < r < t, x, y on an event of probability one. For all η, ε ∈ (0,1), a.s. sup{𝒵_q^{±1}(1+|q|)^{−ε} : q = (x,s,y,t), η ≤ t−s ≤ 1/η} < ∞.

*Proof.* Let r ≥ 2. For every law 𝐏 and every I with |I| ≤ 1/η, by Jensen's inequality E(𝓩_I[𝐏])^{±r} ≤ E^𝐏E(:e^{βW(h_{I,X})}:)^{±r} ≤ exp(½(r²+r)β²R(0)/η). For I ⊂ J, |J∖I| ≤ 1, Minkowski's inequality and the independence of the noise in I and J∖I give ‖𝓩_J[𝐏]−𝓩_I[𝐏]‖_r ≤ E^𝐏[‖:e^{βW(h_{I,X})}:‖_r‖:e^{βW(h_{J∖I,X})}:−1‖_r] ≤ C_{r,η}|J∖I|^{1/2}, and if 𝐏' has the density ρ on I, ‖𝓩_I[𝐏']−𝓩_I[𝐏]‖_r ≤ C_{r,η}E^𝐏|ρ−1|. With the windows and densities of [A], proof of Lemma 3(d) (there |J∖I| ≤ 4ε₁ and ‖ρ−1‖_{L²(𝐏)} ≤ CΛ; no smallness of β is used for this) we get ‖𝒵_q−𝒵_{q'}‖_r ≤ C_{r,η}(1+|q|)|q−q'|^{1/4} for time gaps in [η/2,2/η], and the same for 𝒵^{−1} by Hölder's inequality. As r is arbitrary, [A], Lemma 6 gives the bounds. (0) is proved as in [A], Proposition 7(d). ∎

**Lemma B2.** Assume E(𝒵^{w,t}_{z,s})^{−1} ≤ C₁ for all z, w, s < t (part of (W3)). There is m = m(d) such that a.s. 𝒵_q^{±1} ≤ C(ω)(1+|q|)^m for all q = (x,s,y,t) with t−s ≥ 1.

*Proof.* The random variable 𝒥 = Σ_{k<l; k,l∈Z}∫∫(1+|k|+|l|+|z|+|w|)^{−2d−4}(𝒵^{w,l}_{z,k}+(𝒵^{w,l}_{z,k})^{−1})dzdw has a finite mean, because E𝒵 = 1 and ∫∫(…)^{−2d−4}dzdw ≤ C(1+|k|+|l|)^{−4}. So 𝒥 < ∞ a.s. For 1 ≤ t−s ≤ 6 use Lemma B1. Let t−s > 6, k = ⌊s⌋+2, l = ⌈t⌉−2; then k−s, t−l ∈ [1,2], l−k ≥ t−s−4 > 2. By (0), 𝒵^{y,t}_{x,s} = ∫∫π(z,w)𝒵^{z,k}_{x,s}𝒵^{w,l}_{z,k}𝒵^{y,t}_{w,l}dzdw, π the density of (X_k,X_l) for the bridge. With v₀ = (y−x)/(t−s), z = x+v₀(k−s)+ζ, w = y−v₀(t−l)+ω, as in [A], proof of Lemma 3(c),
 π = ((t−s)/(l−k))^{d/2}(2π)^{−d}((k−s)(t−l))^{−d/2}exp(−|ζ|²/(2(k−s))−|ω−ζ|²/(2(l−k))−|ω|²/(2(t−l))),
so π ≤ Ce^{−(|ζ|²+|ω|²)/4}, and π ≥ c if |ζ|, |ω| ≤ 1. Further |z|+|w|+|k|+|l| ≤ C(1+|q|)+|ζ|+|ω|. By Lemma B1 (ε = ½) the two outer factors and their inverses are ≤ C(ω)(1+|q|+|ζ|+|ω|)^{1/2}. Hence
 𝒵_q ≤ C(ω)∫∫e^{−(|ζ|²+|ω|²)/4}(1+|q|+|ζ|+|ω|)𝒵^{w,l}_{z,k}dzdw ≤ C(ω)(1+|q|)^{2d+5}𝒥,
 𝒵_q ≥ c(ω)(1+|q|)^{−1}∫∫_{|ζ|,|ω|≤1}𝒵^{w,l}_{z,k}dzdw ≥ c(ω)(1+|q|)^{−1}c_d(∫∫_{|ζ|,|ω|≤1}(𝒵^{w,l}_{z,k})^{−1}dzdw)^{−1} ≥ c(ω)(1+|q|)^{−2d−5}𝒥^{−1},
by the Cauchy–Schwarz inequality. So m = 2d+5. ∎

From now on ω is in the event Ω₁ on which the assertions of Lemmas B1 (for all rational η, ε) and B2 hold. Lemmas B3–B5 are deterministic consequences.

**Lemma B3 (polymers are straight).** Let α ∈ (0,1], ϵ ∈ (0,1/20]. There is T(ω) = T(ω,α,ϵ) such that for all T ≥ T(ω), all l ∈ R with |l| ≤ T^{1/α}, all y, v₀ ∈ R^d, t' ∈ R with 20(1+|y|+|t'|+|v₀|) ≤ T and all T' ≥ 2T: if x = y−v₀(t'+T'), then
 Q^{y,l+t'}_{x,l−T'}( |X_{l−T}−(y−v₀(t'+T))| > 10T^{1/2+ϵ} ) ≤ exp(−T^ϵ).

*Proof.* Let K ≥ 0 be the integer with 2^{K+1}T ≤ T' < 2^{K+2}T, T_k = 2^kT for k ≤ K, T_{K+1} = T'. So 2T_k ≤ T_{k+1} ≤ 4T_k, with equality on the left for k < K. Let 𝔪(r) = y−v₀(l+t'−r) (the straight line from (x,l−T') to (y,l+t')) and Δ_k = X_{l−T_k}−𝔪(l−T_k); Δ_{K+1} = 0. Given X_{l−T_{k+1}} = z, the law of X_{l−T_k} under the quenched polymer has the density 𝒵^{z',l−T_k}_{z,l−T_{k+1}}𝒵^{y,l+t'}_{z',l−T_k}/𝒵^{y,l+t'}_{z,l−T_{k+1}} with respect to the law of the Brownian bridge from (z,l−T_{k+1}) to (y,l+t') at time l−T_k. The latter is Gaussian with mean 𝔪(l−T_k)+ρ_kΔ_{k+1}, ρ_k = (t'+T_k)/(t'+T_{k+1}) ≤ 0.55 (as |t'| ≤ T/20), and variance ≤ t'+T_k ≤ 2T_k in each coordinate. If |Δ_{k+1}| ≤ 10T_{k+1}^{1/2+ϵ}, then |z| ≤ CT_{k+1}², and by Lemma B2 the density is ≤ C(ω)(T_k^{1/α}+T_k²+|z'|)^{3m}. So in this case, given X_{l−T_{k+1}} = z, the probability of |Δ_k−ρ_kΔ_{k+1}| > T_k^{1/2+ϵ} is ≤ C(ω)T_k^{C_α}exp(−T_k^{2ϵ}/8). Outside of this event |Δ_k| ≤ 0.55·10·(2T_k)^{1/2+ϵ}+T_k^{1/2+ϵ} ≤ 10T_k^{1/2+ϵ} if k < K, because 5.5·2^{0.55}+1 < 10, and |Δ_K| ≤ T_K^{1/2+ϵ}. So by induction from k = K down to k = 0 the probability in question is ≤ Σ_{k≥0}C(ω)(2^kT)^{C_α}exp(−(2^kT)^{2ϵ}/8) ≤ exp(−T^ϵ) for T ≥ T(ω). ∎

**Lemma B4 (polynomial bounds for the quotients).** There are m' = m'(d) and C(ω) such that for all l, t' ∈ R, v, y ∈ R^d and all T' with T' ≥ 1 and T'+t' ≥ 1, with x = −vT':
 C(ω)^{−1}𝒩^{−m'} ≤ 𝒵^{y,l+t'}_{x,l−T'}/𝒵^{0,l}_{x,l−T'} ≤ C(ω)𝒩^{m'}, 𝒩 := 1+|v|+|y|+|t'|+|l|.

*Proof.* Let T = max(T(ω,1,1/20),A₀𝒩⁶), A₀ a large constant (we may assume that T(ω,·,·) is larger than any given constant). If T' < 2T, the claim follows from Lemma B2, since all space-time points involved have norm ≤ C𝒩T ≤ C(ω)𝒩⁷. Let T' ≥ 2T. The mean velocities of the bridges from x to 0 and to y are v and v₀ = (y+vT')/(t'+T'), |v₀−v| ≤ 2𝒩²/T'. As |y−v₀(t'+T)+vT| ≤ 5𝒩² ≤ T^{1/2}, Lemma B3 (ϵ = 1/20, α = 1) shows that for both end points e = (0,l), (y,l+t') the quenched polymer started at (x,l−T') satisfies X_{l−T} ∈ U := {z : |z+vT| ≤ T^{3/5}} with probability ≥ ½. So ½Z^e_{x,l−T'} ≤ ∫_UZ^{z,l−T}_{x,l−T'}Z^e_{z,l−T}dz ≤ Z^e_{x,l−T'} for both e, and Z^{y,l+t'}_{x,l−T'}/Z^{0,l}_{x,l−T'} lies between ½inf_U and 2sup_U of Z^{y,l+t'}_{z,l−T}/Z^{0,l}_{z,l−T}. For any T > 0 with T+t' > 0 and v_z := −z/T

(4.1) p_{T+t'}(y−z)/p_T(z) = (T/(T+t'))^{d/2}exp( (T/(T+t'))(−v_z·y+½|v_z|²t') − |y|²/(2(T+t')) ).

For z ∈ U we have |v_z−v| ≤ T^{−2/5} ≤ 𝒩^{−12/5}, T ≥ A₀𝒩⁶, so this is e^{O(1)}exp(−v·y+½|v|²t'); the same holds for p_{T'+t'}(y−x)/p_{T'}(x), where v_x = v. By Lemma B2 the quotient 𝒵^{y,l+t'}_{z,l−T}/𝒵^{0,l}_{z,l−T} lies between C(ω)^{∓1}𝒩^{∓14m} for z ∈ U. The claim follows. ∎

**Lemma B5 (compactness).** Let 𝒱 be a set, T_n → ∞, and for v ∈ 𝒱, n ∈ N let u_{n,v} be a positive solution on (−T_n,∞) (that is, (1) of [A] holds for −T_n < s < t). Suppose that sup_{n≥n_k,v∈𝒱}u_{n,v}(0,k) < ∞ for every k ∈ N with some n_k, and that lim_nu_{n,v}(y,t) exists uniformly in v ∈ 𝒱 for every (y,t) ∈ Q^{d+1}. Then lim_nu_{n,v}(y,t) =: u_v(y,t) exists for all (y,t), uniformly in v ∈ 𝒱 and locally uniformly in (y,t), and u_v(y,t) = ∫u_v(x,s)Z^{y,t}_{x,s}dx for all s < t, y.

*Proof.* Let 𝒬 ⊂ R^d×[t_a,t_b] be compact, s < t_a, k > t_b, k ∈ N. For (y,t) ∈ 𝒬 and T_n > −s, u_{n,v}(y,t) = ∫ψ_{y,t}(x)𝔫_{n,v}(dx) with 𝔫_{n,v}(dx) = u_{n,v}(x,s)Z^{0,k}_{x,s}dx and ψ_{y,t}(x) = Z^{y,t}_{x,s}/Z^{0,k}_{x,s}. The mass of 𝔫_{n,v} is u_{n,v}(0,k), which is bounded for n ≥ n_k. ψ is continuous in (x,y,t), and ψ_{y,t}(x) → 0 as |x| → ∞ uniformly in 𝒬, by Lemma B1, since t−s ≤ t_b−s < k−s. So the functions u_{n,v}, n ≥ n_k, v ∈ 𝒱, are equicontinuous on 𝒬, and convergence at rational points (uniform in v) implies uniform convergence on 𝒬×𝒱. For s < t the equation for u_{n,v} passes to the limit: u_{n,v}(x,s) → u_v(x,s) for all x, locally uniformly, and ∫_{|x|>r}u_{n,v}(x,s)Z^{y,t}_{x,s}dx ≤ sup_{|x|>r}ψ_{y,t}(x)·u_{n,v}(0,k) → 0 as r → ∞ uniformly in n. ∎

### 4.2 The main proposition: from the far past all quotients agree

Let (W) hold. Put **c₁ = θ/32, c₂ = (1−1/p)θ/32**. Let ϖ ∈ N, α ∈ (0,1], C' ≥ 1 be given (velocities will satisfy |v| ≤ ϖ+1; the base time l satisfies |l| ≤ T^{1/α}; C' is the required decay of probabilities). With m from Lemma B2 choose, in this order,
 m₁ = m(2+1/α), M = ⌈2(C'+d+1)/c₂⌉, C₅ = 4m₁+2, n = ⌈(C₅+3d+C'+1)/c₂⌉, N = M(n+1), ϵ = min{1/(64N), c₁/16, c₂/16, 1/20},
 and i_r = 1+(r−1)(n+1), 1 ≤ r ≤ M (so i_{r+1}−1 = i_r+n and i_M+n = N).
For T ≥ T_* (a large constant that depends on all the parameters above) let
 L_j = T^{1/4+j/(4N)} (0 ≤ j ≤ N), ℓ_j = L_j−L_{j−1}, τ_j = √ℓ_j, V_T = {v ∈ T^{−1/4}Z^d : |v| ≤ ϖ+1}.
So T^{1/4} = L_0 < … < L_N = T^{1/2}, L_{j−1}/L_j = T^{−1/(4N)}, ℓ_j ≥ L_j/2, #V_T ≤ CT^{d/4}.

*Data.* Fix a base time l and two end points e₀ = (0,l), e₁ = (y,l+t') with |y| ≤ T^ϵ, |t'| ≤ ϖ; for e = e₀, e₁ write e = (y_e,l+t_e). Fix v ∈ V_T. Times are written relative to l: *level j* is the time l−L_j. Let 𝓕_j be the σ-field of the noise after level j (on (l−L_j,∞)×R^d), completed; 𝓕_0 ⊂ 𝓕_1 ⊂ … ⊂ 𝓕_N. We write 𝒵^e_{z,j} for 𝒵^{e}_{z,l−L_j}, which is 𝓕_j-measurable, and 𝒵^{w}_{z} for 𝒵^{w,l−L_{j−1}}_{z,l−L_j} when z is at level j and w at level j−1; it is independent of 𝓕_{j−1}.

*Tubes:* 𝕋_j = {z : |z+vL_j| ≤ L_j^{1/2}T^ϵ}.

*Kernels:* q^e_j(w) = p_{L_j+t_e}(w−y_e+v(L_j+t_e)) is the density at level j of Brownian motion with drift v that ends at e; for z at level j let q^e_z(w) be the density at level j−1 of the bridge from z to e. So ∫q^e_j(z)q^e_z(w)dz = q^e_{j−1}(w). Let Θ^e_j(dw) = q^e_j(w)𝒵^e_{w,j}dw and 𝓩^e_j = Θ^e_j(R^d) (the partition function of Brownian motion with drift v that ends at e, from level j on).

*Local factors:* for z at level j and w at level j−1 let A_j(z) = Z^{+,τ_j}_{z,l−L_j,v}, B_j(w) = Z^{−,τ_j}_{w,l−L_{j−1},v}, D_j(z,w) = 𝒵^w_z−A_j(z)B_j(w). (Continuous versions exist: A_j(z) = ∫p_{τ_j}(z'−z−vτ_j)𝒵^{z',l−L_j+τ_j}_{z,l−L_j}dz', and similarly B_j.) They depend only on the noise between the levels j and j−1.

*Good and bad points.* A point z ∈ 𝕋_j (1 ≤ j ≤ N) is **good** if
 A_j(z) ≥ T^{−ϵ} and ∫_{𝕋_{j−1}}|D_j(z,w)|Θ^e_{j−1}(dw) ≤ T^{−c₁}𝓩^e_{j−1} for e = e₀ and e = e₁;
otherwise z ∈ 𝕋_j is **bad**. The event {z bad} belongs to 𝓕_j.

**Lemma B6.** For z ∈ 𝕋_j: P(z bad | 𝓕_{j−1}) ≤ CT^{−c₁}, and E[𝒵^w_z1{z bad} | 𝓕_{j−1}] ≤ CT^{−c₂} for every w ∈ R^d.

*Proof.* By (W3), P(A_j(z) < T^{−ϵ}) ≤ C_qT^{−qϵ} with q = c₁/ϵ. For z ∈ 𝕋_j, w ∈ 𝕋_{j−1}, |(w−z)−vℓ_j| ≤ 2L_j^{1/2}T^ϵ, so |v−(w−z)/ℓ_j| ≤ 4L_j^{−1/2}T^ϵ ≤ 4T^{−1/8+1/20} ≤ 4T^{−1/16}, and (W2) gives E|D_j(z,w)| ≤ CT^{−θ/16} = CT^{−2c₁}. D_j is independent of 𝓕_{j−1}, and Θ^e_{j−1}, 𝓩^e_{j−1} are 𝓕_{j−1}-measurable, so by Markov's inequality the second condition fails with conditional probability ≤ 2T^{c₁}·CT^{−2c₁}. The second claim follows from Hölder's inequality and (W1): E[𝒵^w_z1{z bad}|𝓕_{j−1}] ≤ ‖𝒵^w_z‖_pP(z bad|𝓕_{j−1})^{1−1/p}, and c₁(1−1/p) = c₂. ∎

**Lemma B7 (a good point forgets its position).** For a Borel function f with 0 ≤ f(w) ≤ 𝒵^e_{w,j−1} let I^e_z[f] = ∫_{𝕋_{j−1}}q^e_z(w)𝒵^w_zf(w)dw and S^e_j[f] = ∫_{𝕋_{j−1}}q^e_{j−1}(w)B_j(w)f(w)dw; S^e_j := S^e_j[𝒵^e_{·,j−1}]. If z ∈ 𝕋_j is good and S^e_j ≥ ¼T^{−ϵ}𝓩^e_{j−1}, then, with c₃ = min(1/(16N),c₁/2),
 I^e_z[𝒵^e_{·,j−1}] = A_j(z)S^e_j(1+O(T^{−c₃})) and I^e_z[f]/I^e_z[𝒵^e_{·,j−1}] ≤ 2S^e_j[f]/S^e_j+T^{−c₁/2}.

*Proof.* Write z = y_e−v(L_j+t_e)+ζ, w = y_e−v(L_{j−1}+t_e)+ω. For z ∈ 𝕋_j, w ∈ 𝕋_{j−1}: |ζ| ≤ 2L_j^{1/2}T^ϵ, |ω| ≤ 2L_{j−1}^{1/2}T^ϵ. Since q^e_z(w) = p_{ℓ_j}(w−z)p_{L_{j−1}+t_e}(y_e−w)/p_{L_j+t_e}(y_e−z), a computation in which the terms with v cancel (as in [A], Lemma 3(c)) gives
 q^e_z(w)/q^e_{j−1}(w) = ((L_j+t_e)/ℓ_j)^{d/2}exp( −|ω−ζ|²/(2ℓ_j)+|ζ|²/(2(L_j+t_e)) ).
The logarithm is O(L_{j−1}/L_j)+O(|ζ|²L_{j−1}/L_j²)+O(|ζ||ω|/L_j)+O(|ω|²/L_j)+O(T^{−1/8}) = O(T^{2ϵ}(L_{j−1}/L_j)^{1/2}) = O(T^{2ϵ−1/(8N)}) = O(T^{−1/(16N)}), because 2ϵ ≤ 1/(32N). So
 I^e_z[f] = (1+O(T^{−1/(16N)}))∫_{𝕋_{j−1}}q^e_{j−1}(w)𝒵^w_zf(w)dw = (1+O(T^{−1/(16N)}))(A_j(z)S^e_j[f]+O(T^{−c₁}𝓩^e_{j−1})),
where |∫_{𝕋_{j−1}}q^e_{j−1}D_j(z,·)f| ≤ ∫_{𝕋_{j−1}}|D_j(z,w)|Θ^e_{j−1}(dw) ≤ T^{−c₁}𝓩^e_{j−1} was used. Finally T^{−c₁}𝓩^e_{j−1} ≤ 4T^{−c₁+2ϵ}A_j(z)S^e_j and 2ϵ ≤ c₁/8. ∎

**Lemma B8 (lower bounds given the later environment).** Let 1 ≤ i ≤ j ≤ N. On the event {Θ^e_{i−1}(𝕋_{i−1}) ≥ ½𝓩^e_{i−1}} ∈ 𝓕_{i−1} we have P(S^e_j < ¼T^{−ϵ}𝓩^e_{i−1} | 𝓕_{i−1}) ≤ C_qT^{−q} for every q < ∞.

*Proof.* By the Markov property of Brownian motion with drift v and (0), S^e_j = ∫Θ^e_{i−1}(dw')Y(w'), where for w' at level i−1, Y(w') = ∫_{𝕋_{j−1}}p^−_{w'}(w)B_j(w)𝒵^{w',l−L_{i−1}}_{w,l−L_{j−1}}dw, p^−_{w'} being the density at level j−1 of Brownian motion with drift v that ends at w' at level i−1 (for j = i: Y = B_i1_{𝕋_{i−1}}). Without the restriction to 𝕋_{j−1} this integral is Y₁(w') := Z^{−,τ'}_{w',l−L_{i−1},v}, τ' = L_{j−1}−L_{i−1}+τ_j. Let w' ∈ 𝕋_{i−1} and Y₂ = Y₁−Y. If j > i, then L_{i−1}^{1/2} ≤ ½L_{j−1}^{1/2}, so EY₂(w') is at most the probability that a Gaussian vector with variance ≤ L_{j−1} is larger than ½L_{j−1}^{1/2}T^ϵ, so EY₂(w') ≤ Ce^{−T^{2ϵ}/16}; for j = i Y₂ = 0. Y₁ and Y₂ are independent of 𝓕_{i−1}. Let π be the probability measure Θ^e_{i−1}|_{𝕋_{i−1}}/Θ^e_{i−1}(𝕋_{i−1}). By Jensen's inequality and (W3), E[(∫Y₁dπ)^{−q'}|𝓕_{i−1}] ≤ ∫E Y₁^{−q'}dπ ≤ C_{q'} for all q', so P(∫Y₁dπ < T^{−ϵ}|𝓕_{i−1}) ≤ C_{q'}T^{−ϵq'}; and P(∫Y₂dπ > ½T^{−ϵ}|𝓕_{i−1}) ≤ 2T^ϵCe^{−T^{2ϵ}/16}. Otherwise S^e_j ≥ ½𝓩^e_{i−1}∫(Y₁−Y₂)dπ ≥ ¼T^{−ϵ}𝓩^e_{i−1}. ∎

*Path events.* For 1 ≤ i ≤ j ≤ N+1 let 𝖡_{i,j} be the event that for every r with i ≤ r < j the path is at level r in 𝕋_r and at a bad point (𝖡_{i,i} is the sure event). For i < j let f^e_{i,j}(w) = 1{w ∈ 𝕋_{j−1}, w bad}·𝒵^e_{w,j−1}[𝖡_{i,j−1}] (a function on level j−1, ≤ 𝒵^e_{w,j−1}, 𝓕_{j−1}-measurable). So for z at level j: 𝒵^e_{z,j}[𝖡_{i,j}] = I^e_z[f^e_{i,j}].

**Lemma B9 (exceptional levels).** Call i ∈ {1,…,N−n} *exceptional* (for v) if Θ^e_{i−1}(𝕋_{i−1}) ≥ ½𝓩^e_{i−1} for e = e₀, e₁, and S^e_j[f^e_{i,j}] > T^{−c₂/4}S^e_j for some e ∈ {e₀,e₁} and some j ∈ {i+1,…,i+n}. Then {i exceptional} ∈ 𝓕_{i+n} and P(i exceptional | 𝓕_{i−1}) ≤ CT^{−c₂/2}. Consequently P(i₁,…,i_M are all exceptional) ≤ CT^{−Mc₂/2}.

*Proof.* The measurability is clear, since S^e_j[·] uses B_j (noise between the levels j and j−1) and 𝓕_{j−1}. We show E[S^e_j[f^e_{i,j}]|𝓕_{i−1}] ≤ CT^{−c₂}𝓩^e_{i−1}. Drop the conditions at all levels except i: f^e_{i,j}(w) ≤ 𝒵^e_{w,j−1}[the path is in 𝕋_i and bad at level i]. By the Markov property (as in Lemma B8)
 S^e_j[f^e_{i,j}] ≤ ∫_{𝕋_i}q^e_i(z)Y'(z)1{z bad}𝒵^e_{z,i}dz,
where Y'(z) is the partition function of Brownian motion with drift v that ends at z at level i, from the time l−L_{j−1}−τ_j on; it has mean one and is independent of 𝓕_i. So E[S^e_j[f^e_{i,j}]|𝓕_i] ≤ ∫_{𝕋_i}q^e_i(z)1{z bad}𝒵^e_{z,i}dz. Insert 𝒵^e_{z,i} = ∫q^e_z(w)𝒵^w_z𝒵^e_{w,i−1}dw and take the conditional expectation given 𝓕_{i−1}; by Lemma B6 it is ≤ CT^{−c₂}∫∫q^e_i(z)q^e_z(w)𝒵^e_{w,i−1}dwdz = CT^{−c₂}𝓩^e_{i−1}. Now by Markov's inequality S^e_j[f^e_{i,j}] ≤ T^{−c₂/2}𝓩^e_{i−1} except with conditional probability ≤ CT^{−c₂/2}, and by Lemma B8 S^e_j ≥ ¼T^{−ϵ}𝓩^e_{i−1} except with conditional probability ≤ C_qT^{−q}. If both hold, S^e_j[f^e_{i,j}] ≤ 4T^{ϵ−c₂/2}S^e_j ≤ T^{−c₂/4}S^e_j, since ϵ ≤ c₂/16 and T is large. Sum over e and j. For the last claim condition successively on 𝓕_{i_M−1}, 𝓕_{i_{M−1}−1}, …: the events for i₁,…,i_{r−1} belong to 𝓕_{i_{r−1}+n} = 𝓕_{i_r−1}. ∎

**Lemma B10 (n bad levels in a row).** For 1 ≤ r ≤ M, i = i_r and e ∈ {e₀,e₁} let U^e_i = ∫_{|z|≤T²}𝒵^e_{z,l−T}[𝖡_{i+1,i+n+1}]dz. Then EU^e_i ≤ CT^{2d−nc₂}.

*Proof.* We show E𝒵^e_{z,l−T}[𝖡_{i+1,i+n+1}] ≤ (CT^{−c₂})^n for each z. The path goes from (z,l−T) through the levels i+n, i+n−1, …, i+1 (T > 2L_N). Take first the conditional expectation given 𝓕_{i+n}: the factor for the time before level i+n has mean one, and we are left with ∫_{𝕋_{i+n}}q̂(z')1{z' bad}𝒵^e_{z',i+n}[𝖡_{i+1,i+n}]dz', q̂ the density at level i+n of the bridge from (z,l−T) to e. Now 𝒵^e_{z',i+n}[𝖡_{i+1,i+n}] = ∫_{𝕋_{i+n−1}}q^e_{z'}(w)𝒵^w_{z'}1{w bad}𝒵^e_{w,i+n−1}[𝖡_{i+1,i+n−1}]dw, and the factors after 𝒵^w_{z'} are 𝓕_{i+n−1}-measurable. By Lemma B6 the conditional expectation given 𝓕_{i+n−1} is at most CT^{−c₂} times the same expression one level lower (with q̂ replaced by the bridge density at level i+n−1). After n steps we have used the levels i+n,…,i+1, and there remains the integral of 𝒵^e_{w,i} against a probability density, with mean one. ∎

**Proposition B11.** There are a constant c₅ > 0 and events 𝓑_T(l,e₁) (T ≥ T_*, l ∈ R, |y| ≤ T^ϵ, |t'| ≤ ϖ, e₁ = (y,l+t')), jointly measurable in (y,ω), with P(𝓑_T(l,e₁)) ≤ CT^{−C'}, and a random T(ω) < ∞ such that for ω ∈ Ω₁, T ≥ T(ω), |l| ≤ T^{1/α}: if 𝓑_T(l,e₁) does not occur, then for every v ∈ V_T there is a number κ = κ(T,l,e₁,v) > 0 with

(4.2) | Z^{y,l+t'}_{x,l−T'}/(κZ^{0,l}_{x,l−T'}) − 1 | ≤ CT^{−c₅} for all T' ≥ 4T and all x = −v'T' with |v'−v| ≤ √d T^{−1/4}.

*Proof.* Let 𝓑_T(l,e₁) be the event that for some v ∈ V_T (1) i₁,…,i_M are all exceptional, or (2) U^e_{i_r} > T^{−C₅} for some r, e, or (3) Θ^e_{j−1}(𝕋_{j−1}) ≥ ½𝓩^e_{j−1} and S^e_j < ¼T^{−ϵ}𝓩^e_{j−1} for some j, e. By Lemmas B8–B10 its probability is ≤ CT^{d/4}(T^{−Mc₂/2}+T^{C₅+2d−nc₂}+C_qT^{−q}) ≤ CT^{−C'} by the choice of M and n (take q = C'+d).
Now let ω ∈ Ω₁, let 𝓑_T(l,e₁) not occur, and let T be large (depending on ω and all parameters). Crude factors: if all space coordinates are ≤ CT² and all times relative to l are ≤ CT, then 𝒵^{±1} ≤ C(ω)T^{m₁} for time gaps ≥ 1 by Lemma B2. In particular Θ^e_j(𝕋_j^c) ≤ C(ω)T^{C}e^{−cT^{2ϵ}} < ½𝓩^e_j for all j, e, v (q^e_j is a Gaussian density with variance L_j+t_e whose mean is at distance ≤ T^ϵ+C from −vL_j; and 𝓩^e_j ≥ c(ω)T^{−C}, from the unit ball around the mean), so the conditions on Θ in (3) and in the definition of exceptional levels are satisfied. Hence, for every v ∈ V_T,
 (3') S^e_j ≥ ¼T^{−ϵ}𝓩^e_{j−1} for all j, e; (1') there is i ∈ {i₁,…,i_M} with S^e_j[f^e_{i,j}] ≤ T^{−c₂/4}S^e_j for e = e₀, e₁ and all j ∈ {i+1,…,i+n}; (2') U^e_i ≤ T^{−C₅}.
Fix v and this i. Let T', x = −v'T' be as in (4.2), e ∈ {e₀,e₁}, and let Q be the law of the quenched polymer from (x,l−T') to e.

*(α) Tubes.* The mean velocity v₀ = (y_e+v'T')/(t_e+T') of the bridge satisfies |v₀−v'| ≤ 3T^ϵ/T'. Lemma B3 with L_j (and with 2T) in the place of T and with α/4 in the place of α (|l| ≤ T^{1/α} ≤ L_j^{4/α}) gives, except for a set of Q-probability ≤ (N+2)exp(−T^{ϵ/4}), that |X_{l−L_j}−(y_e−v₀(t_e+L_j))| ≤ 10L_j^{1/2+ϵ} for 0 ≤ j ≤ N, and |X_{l−2T}| ≤ T^{3/2}. Here |y_e−v₀(t_e+L_j)+vL_j| ≤ CT^ϵ+|v−v₀|L_j ≤ CT^ϵ+CT^{−1/4}L_j ≤ CT^ϵ+CL_j^{1/2}, because L_j ≤ T^{1/2}. As 10L_j^{ϵ} ≤ 10T^{ϵ/2}, the path is in 𝕋_j at level j for all 0 ≤ j ≤ N.

*(β) n bad levels.* Q(𝖡_{i+1,i+n+1}) ≤ T^{−1}: by (α) we may start at a point z' with |z'| ≤ T^{3/2} at time l−2T. The density of X_{l−T} for the bridge from (z',l−2T) to e is ≤ 1 and is ≤ e^{−|z|²/(CT)} for |z| > T². So
 Q^e_{z',l−2T}(𝖡_{i+1,i+n+1}) ≤ ∫π(z)𝒵^{z,l−T}_{z',l−2T}𝒵^e_{z,l−T}[𝖡_{i+1,i+n+1}]dz/𝒵^e_{z',l−2T} ≤ C(ω)T^{2m₁}U^e_i+C(ω)T^Ce^{−T³/C} ≤ C(ω)T^{2m₁−C₅}+C(ω)T^Ce^{−T³/C}.

*(γ) Level i is good for all of them.* Q(X_{l−L_i} ∉ 𝕋_i or X_{l−L_i} bad) ≤ CT^{−c₂/4}: suppose that the path is in the tubes at all levels, that it is bad at level i and that not all the levels i+1,…,i+n are bad. Let j be the smallest index in {i+1,…,i+n} such that level j is good. Then 𝖡_{i,j} occurs, and the path is at a good point z ∈ 𝕋_j at level j. By the Markov property and Lemma B7 the probability of 𝖡_{i,j} given X_{l−L_j} = z is
 I^e_z[f^e_{i,j}]/𝒵^e_{z,j} ≤ I^e_z[f^e_{i,j}]/I^e_z[𝒵^e_{·,j−1}] ≤ 2S^e_j[f^e_{i,j}]/S^e_j+T^{−c₁/2} ≤ 2T^{−c₂/4}+T^{−c₁/2}.
Sum over j ≤ i+n and add the exceptional probabilities of (α), (β).

*(δ) Conclusion.* Let 𝒢 be the set of good points in 𝕋_i. By (α) (levels i, i−1) and (γ),
 (1−CT^{−c₂/4})Z^e_{x,l−T'} ≤ ∫_𝒢Z^{z,l−L_i}_{x,l−T'}p_{L_i+t_e}(y_e−z)I^e_z[𝒵^e_{·,i−1}]dz ≤ Z^e_{x,l−T'} for e = e₀, e₁.
For z ∈ 𝒢, Lemma B7 gives I^{e₁}_z[𝒵^{e₁}]/I^{e₀}_z[𝒵^{e₀}] = (S^{e₁}_i/S^{e₀}_i)(1+O(T^{−c₃})), and by (4.1), since |−z/L_i−v| ≤ L_i^{−1/2}T^ϵ ≤ T^{−1/8+ϵ}, |y| ≤ T^ϵ and |t'| ≤ ϖ, p_{L_i+t'}(y−z)/p_{L_i}(z) = exp(−v·y+½|v|²t')(1+O(T^{−1/40})). So (4.2) holds with κ = exp(−v·y+½|v|²t')S^{e₁}_i/S^{e₀}_i and c₅ = min(c₃,c₂/4,1/40). ∎

### 4.3 Proof of Theorem 6(a): (0)–(v) and (vii)

(0) is Lemma B1. *Convergence for fixed rational (y,t).* Let (y,t) ∈ Q^{d+1}, ϖ ∈ N, ϖ ≥ |t|. Apply Proposition B11 with l = 0, α = 1, C' = 1, e₁ = (y,t), T = 2^k. By the Borel–Cantelli lemma a.s. 𝓑_{2^k}(0,e₁) occurs only for finitely many k. If it does not occur and 2^k ≥ T(ω), then for T', T'' ≥ 4·2^k and |v'| ≤ ϖ the quotients Z^{y,t}_{−v'T',−T'}/Z^{0,0}_{−v'T',−T'} and Z^{y,t}_{−v'T'',−T''}/Z^{0,0}_{−v'T'',−T''} differ by a factor 1+O(2^{−kc₅}), since both are κ(1+O(2^{−kc₅})) with the same κ = κ(2^k,0,e₁,v), v a point of V_{2^k} with |v'−v| ≤ √d2^{−k/4}. So these quotients converge as T' → ∞ (T' real), uniformly for |v'| ≤ ϖ. By Lemma B4 and (4.1) the limits are positive, and for every k ∈ N the quotients for (y,t) = (0,k) are bounded for |v'| ≤ ϖ, T' ≥ 1.
Let Ω₀ ⊂ Ω₁ be the event that this holds for all rational (y,t) and all ϖ. For ω ∈ Ω₀ apply Lemma B5 to the positive solutions u_{T',v}(y,t) = Z^{y,t}_{−vT',−T'}/Z^{0,0}_{−vT',−T'} on (−T',∞) (along arbitrary sequences T' → ∞), 𝒱 = {|v| ≤ ϖ}: they converge, uniformly for v, y, t in compact sets, to a function 𝒦_v(y,t), which is continuous in (v,y,t), satisfies 𝒦_v(0,0) = 1 and 𝒦_v(y,t) = ∫𝒦_v(x,s)Z^{y,t}_{x,s}dx for s < t.
Put G_v(y,t) = 𝒦_v(y,t)e^{v·y−|v|²t/2}. By (4.1) with T = T' → ∞ and v_z = v, G_v(y,t) = lim_{T'→∞}𝒵^{y,t}_{−vT',−T'}/𝒵^{0,0}_{−vT',−T'}. So Lemma B4 (l = 0) gives C(ω)^{−1}(1+|v|+|y|+|t|)^{−m'} ≤ G_v(y,t) ≤ C(ω)(1+|v|+|y|+|t|)^{m'}, in particular 𝒦_v > 0; this is (i). It also gives the two-sided bounds for the quotients in hypothesis (K3) of [A], Theorem D, for all v ∈ R^d; the convergence in (K3) has just been shown (G_v(0,0) = 1). (K2) follows from Lemma B4 and Lemma B2, and (K1) from (0) and the equation for 𝒦_v. So [A], Theorem D applies, with 𝒢_v = 𝒦_v, and gives (ii)–(v).
(vii): the proof of [A], Corollary 3 uses (0), (i), (iii), and for the kernel only bounds of the form 𝒵^{±1} ≤ C(ω)(1+|q|)^C for time gaps bounded below; these are Lemmas B1 and B2. ∎

*Remark.* For fixed v, a.s. 𝒦_v = 𝒢_v/𝒢_v(0,0), where 𝒢_v(y,t) = e^{−v·y+|v|²t/2}lim_{τ→∞}Z^{−,τ}_{y,t,v} (the martingale is bounded in L^p by (W1) and Minkowski's inequality; its limit is positive by (W3)): take f_T = e^{−v·x} in (v). So for each v the solution 𝒦_v is, up to its normalisation, a functional of the past of the noise.

### 4.4 Proof of (vi)

It is enough to consider σ ∈ (0,1)∩Q, ϖ ∈ N and |b| ≤ ϖ. Let δ = (1−σ)/4, α = 2δ ∈ (0,½), and C' = ⌈2(2m'+d+6)/α⌉, with m' from Lemma B4. For k ∈ N (large) let T = k^α, and consider Proposition B11 with the base time l = k and e₁ = (w,k), |w| ≤ T^ϵ (so t' = 0, and |l| ≤ T^{1/α}). Let Λ_k be the Lebesgue measure of {w : |w| ≤ T^ϵ, 𝓑_T(k,(w,k)) occurs}. Then EΛ_k ≤ CT^{dϵ−C'}, so P(Λ_k > T^{−C'/2}) ≤ CT^{d−C'/2} ≤ Ck^{−2}, and a.s. Λ_k ≤ T^{−C'/2} ≤ k^{−2m'−6} for all large k. Let ω be in this event and in Ω₀.
Let 𝒲_k = {w : |w| ≤ T^ϵ, 𝓑_T(k,(w,k)) does not occur}, let v be the point of V_T nearest to b, and κ_k(w) := κ(T,k,(w,k),v). Let T' ≥ 4T and let X(T') be the set of all x with |x+bT'| ≤ ½T^{−1/4}T'; then v' = −x/T' satisfies |v'−v| ≤ √dT^{−1/4}, as d ≥ 3. For x ∈ X(T'), s = k−T', |y| ≤ ϖ and t ∈ [k+1,k+2],
 Z^{y,t}_{x,s}/Z^{0,k}_{x,s} = ∫[Z^{w,k}_{x,s}/Z^{0,k}_{x,s}]Z^{y,t}_{w,k}dw.
For w ∈ 𝒲_k the bracket is κ_k(w)(1+O(T^{−c₅})) by (4.2). For all w it is ≤ C(ω)(k+|w|)^{m'}e^{(ϖ+1)|w|} by Lemma B4 and p_{T'}(w−x)/p_{T'}(x) ≤ e^{|w||x|/T'}; and Z^{y,t}_{w,k} ≤ C(ω)(k+|w|)e^{−|w−y|²/4} by Lemma B1. So the contribution of {|w| ≤ T^ϵ}∖𝒲_k is ≤ C(ω)k^{m'+1}Λ_k ≤ C(ω)k^{−m'−5}, and that of {|w| > T^ϵ} is ≤ exp(−T^ϵ) for large k. Put J_k(y,t) = ∫_{𝒲_k}κ_k(w)Z^{y,t}_{w,k}dw. For w ∈ 𝒲_k, |w| ≤ 1, Lemma B4 gives κ_k(w) ≥ c(ω)k^{−m'}, and Z^{y,t}_{w,k} ≥ c(ω)k^{−1} by Lemma B1; so J_k(y,t) ≥ c(ω)k^{−m'−1}. Hence, with O'-constants that may depend on ω, ϖ and σ but not on x, y, t, T', b,

(4.3) Z^{y,t}_{x,s} = Z^{0,k}_{x,s}J_k(y,t)(1+O'(k^{−κ₀})), κ₀ = min(αc₅,1), for all T' = k−s ≥ 4T, x ∈ X(T'), |y| ≤ ϖ, k+1 ≤ t ≤ k+2.

Take x = −bT' and T' → ∞ in (4.3): by (ii) (x/s = bT'/(T'−k) → b) 𝒦_b(y,t)/𝒦_b(0,k) = J_k(y,t)(1+O'(k^{−κ₀})).
Now let s, A, f = e^{−b·x−Ψ(x)}, |Ψ(x)| ≤ A(1+|x|)^σ be given, and T' = k−s, k → ∞ (then T' ≥ 4T). Let u₁(y,t), u₂(y,t) be the integrals ∫f(x)Z^{y,t}_{x,s}dx over X(T') and its complement. With T₁ = t−s and z = x−y+bT₁ we have f(x)p_{T₁}(y−x) = e^{−b·y+|b|²T₁/2}p_{T₁}(z)e^{−Ψ(x)}. If x ∉ X(T'), then |z| ≥ ½T^{−1/4}T'−C ≥ T₁^{1−δ} for large k, because T^{−1/4} = k^{−δ/2}. As in the proof of [A], Theorem 2 (estimate of I₂; the polynomial factor is now C(ω)(T₁+|z|)^m, Lemma B2), u₂(y,t) ≤ e^{−b·y+|b|²T₁/2}exp(−T₁^{1−2δ}/8), while the part |z| ≤ 1 of u₁ gives u₁(y,t) ≥ e^{−b·y+|b|²T₁/2}exp(−C'T₁^σ), where C' depends on ω, A, b, ϖ. As 1−2δ = (1+σ)/2 > σ, u(y,t) = u₁(y,t)(1+O'(k^{−1})). By (4.3), u₁(y,t) = J_k(y,t)(1+O'(k^{−κ₀}))∫_{X(T')}f(x)Z^{0,k}_{x,s}dx. So for |y| ≤ ϖ and t ∈ [k+1,k+2]
 u(y,t)/u(0,t) = (J_k(y,t)/J_k(0,t))(1+O'(k^{−κ₀})) = (𝒦_b(y,t)/𝒦_b(0,t))(1+O'(k^{−κ₀})). ∎

### 4.5 Remark on the structure

Proposition B11 needs no moment above p > 1. It uses only: independence of the noise in disjoint time windows, (0), (W1)–(W3), and the crude bounds of Section 4.1. The Gaussian law enters otherwise only in Lemma B1.

### 4.6 Proof of Theorem 6(b): (W) in the L² region

Let φ ≥ 0, so R ≥ 0; R is continuous, R ≤ R(0), R(x) = 0 for |x| > ϱ. Let β² < γ < β²_{L²}. Let X = √2B, started at x under P_x; its transition density is q_r(z) = p_{2r}(z). Put A_{r₁,r₂} = ∫_{r₁}^{r₂}R(X_r)dr, A_∞ = A_{0,∞}. Then E₀e^{γA_∞} < ∞. Constants depend on d, φ, β, γ. The estimates (a)–(e) are those of `targets/polymer-factorization-poisson/constructor_A.md`, Sections 2–4, with R and β² instead of the overlap function and coupling there; we repeat them.

(a) *M := sup_xE_xe^{γA_∞} < ∞.* Let u(x) = E_xe^{γA_∞}. By the Markov property ∞ > u(0) ≥ E₀e^{γA_{2,∞}} = ∫q₂(z)u(z)dz. For |x| ≤ ϱ, u(x) ≤ e^{γR(0)}∫q₁(z−x)u(z)dz ≤ C∫q₂(z)u(z)dz, since |z−x|² ≥ ½|z|²−|x|². If |x| > ϱ, let H be the hitting time of {|z| ≤ ϱ}; A_H = 0, so u(x) ≤ 1+sup_{|z|≤ϱ}u(z).

(b) *Chains.* Let 𝒦f(x) = ∫_0^∞E_x[R(X_r)f(X_r)]dr. Then 𝒦^n1(x) = E_x[A_∞^n]/n! ≤ Mγ^{−n}. If in the integral that defines 𝒦^n1(x) = ∫∏_{i=1}^nq_{r_i}(z_i−z_{i−1})R(z_i)dzdr (z₀ = x, r_i the gaps) the j-th gap is restricted to r_j ≥ S, then the integral is ≤ CM²γ^{−n}S^{−(d−2)/2}: bound q_{r_j} ≤ (4πr_j)^{−d/2} and integrate over r_j ≥ S (d ≥ 3); the variables z₁,…,z_{j−1} give 𝒦^{j−1}1(x) ≤ Mγ^{−(j−1)}, and z_j,…,z_n give ∫R(z_j)𝒦^{n−j}1(z_j)dz_j ≤ ‖R‖₁Mγ^{−(n−j)}.

(c) *For λ < γ and τ > 0: E₀[e^{λA_∞}−e^{λA_{0,τ}}] ≤ C_λτ^{−(d−2)/2}.* Expand the exponentials: the left side is Σ_nλ^n times the integral over chains with r₁+…+r_n > τ, so one of the n gaps is ≥ τ/n; by (b) it is ≤ CΣ_nλ^n·n·γ^{−n}(n/τ)^{(d−2)/2} < ∞.

(d) *Let E^{br}_T refer to the bridge of X from 0 to 0 on [0,T]. For λ < γ, 0 < τ ≤ T/2: E^{br}_T[e^{λA_{0,T}}−e^{λ(A_{0,τ}+A_{T−τ,T})}] ≤ C_λτ^{−(d−2)/2}.* The left side is Σ_nλ^n𝒲_n, 𝒲_n = the integral of E^{br}_T∏_iR(X_{t_i}) over 0 < t₁ < … < t_n < T such that some t_i ∈ (τ,T−τ). By time reversal 𝒲_n is at most twice the part where such an i exists with t_i ≤ T/2. Let r₁,…,r_{n+1} be the gaps (t₀ = 0, t_{n+1} = T); the density of the bridge is ∏_{k=1}^{n+1}q_{r_k}(z_k−z_{k−1})/q_T(0), z₀ = z_{n+1} = 0. The first i gaps have a sum > τ, so r_j ≥ τ/n for some j ≤ i; the other n+1−i ≤ n gaps have a sum ≥ T/2, so r_k ≥ T/(2n) for some k > i. For fixed i, j, k bound q_{r_k} ≤ (4πT/(2n))^{−d/2} ≤ (2n)^{d/2}q_T(0) and use the other gaps as independent variables in (0,∞). The rest factorizes into a chain from 0 through z₁,…,z_{k−1} with one gap ≥ τ/n, and a chain from 0 through z_n,…,z_k; by (b) the product is ≤ CM³γ^{−n}(n/τ)^{(d−2)/2}. So 𝒲_n ≤ Cn^{3+d}γ^{−n}τ^{−(d−2)/2}, and the sum converges.

(e) *For λ < γ: sup_{T>0}E^{br}_Te^{λA_{0,T}} < ∞.* For T ≤ 1 this is trivial. For T ≥ 1 use (d) with τ = T/4; the remaining term is E^{br}_Te^{λ(A_{0,τ}+A_{T−τ,T})} ≤ 2^{d/2}M², because the law of the two end pieces of length T/4 has a density ≤ q_{T/2}(0)/q_T(0) = 2^{d/2} with respect to two independent copies of X started at 0 (one run backwards).

**(W1), p = 2.** The difference of two independent Brownian bridges from (z,s) to (w,t) is the bridge of X from 0 to 0. By [A] (4.1), E(𝒵^{w,t}_{z,s})² = E^{br}_{t−s}e^{β²A_{0,t−s}} ≤ C by (e). In the same way E(Z^{±,τ})² = E₀e^{β²A_{0,τ}} ≤ M.

**(W3).** Let γ' = (β²+γ)/2. By (a), (e), E^{𝐏⊗𝐏}exp(γ'∫_JR(X_r−X̃_r)dr) ≤ C₀ for all laws 𝐏 in (W3) (J their time intervals). Let β > 0. We repeat the proof of [A], Lemma 5, with e^{γ'…} instead of e^{2β²…}: for the discretised partition function F (large n) EF² ≤ 2C₀, and E[F²𝒪] = Σm_im_j⟨h_i,h_j⟩e^{β²⟨h_i,h_j⟩} ≤ 2C₀/(γ'−β²), because ⟨h_i,h_j⟩ ≥ 0 and xe^{β²x} ≤ (γ'−β²)^{−1}e^{γ'x} for x ≥ 0. So P(F ≥ ½) ≥ 1/(8C₀), and with K' = 32C₀²/(γ'−β²) the closed set 𝒜 = {F ≥ ½, F²𝒪 ≤ K'} has Gaussian measure ≥ 1/(16C₀); on 𝒜, 𝒪 ≤ 4K'. By [A] (4.3), F ≥ ½exp(−2βK'^{1/2}r) on the r-neighbourhood of 𝒜, and by the Gaussian isoperimetric inequality P(F < ½exp(−2βK'^{1/2}r)) ≤ e^{−(r−a)²/2} for r ≥ a, where P(N(0,1) > a) = 1/(16C₀). Let n → ∞. The bound does not depend on the law 𝐏; it gives all negative moments.

**(W2), θ = 1/8.** Let T = t−s ≥ 16, τ = √T ≤ T/4, v₀ = (w−z)/T, I = [s,s+τ]∪[t−τ,t], κ = (1−β²/γ)^{−1}.
(1) By [A] (4.1) and (d), ‖𝒵^{w,t}_{z,s}−𝓩_I[𝐏^{w,t}_{z,s}]‖₂² = E^{br}_T[e^{β²A_{0,T}}−e^{β²(A_{0,τ}+A_{T−τ,T})}] ≤ Cτ^{−(d−2)/2}.
(2) Let 𝐏 be the product law on I of the forward and backward Brownian motions with drift v₀ from (z,s) and from (w,t), and ρ the density of the bridge on I with respect to 𝐏. By [A], proof of Lemma 3(c), |ρ−1| ≤ C(τ/T+|g₂−g₁|²/T) with independent g₁, g₂ ~ N(0,τId), so ‖ρ−1‖_{L^κ(𝐏)} ≤ Cτ/T. By Hölder's inequality with the exponents κ and γ/β²,
 ‖𝓩_I[𝐏^{w,t}_{z,s}]−Z^{+,τ}_{z,s,v₀}Z^{−,τ}_{w,t,v₀}‖₂² = E^{𝐏⊗𝐏}[(ρ−1)(ρ̃−1)e^{β²∫_IR(X−X̃)}] ≤ ‖ρ−1‖²_{L^κ(𝐏)}(E^{𝐏⊗𝐏}e^{γ∫_IR(X−X̃)})^{β²/γ} ≤ C(τ/T)²M^{2β²/γ}.
(3) *Change of the drift.* Let h = |a−a'| ≤ 1, S = min(τ,1/h). By (c), ‖Z^{−,τ}_{w,t,a}−Z^{−,S}_{w,t,a}‖₂² = E₀[e^{β²A_{0,τ}}−e^{β²A_{0,S}}] ≤ Ch^{(d−2)/2} (it is 0 if S = τ), and the same for a'. On the window of length S the density between the two laws is exp(−(a'−a)·B_S−½h²S), and h²S ≤ h ≤ 1, so by Hölder's inequality as in (2) ‖Z^{−,S}_{w,t,a}−Z^{−,S}_{w,t,a'}‖₂ ≤ Ch^{1/2}. Altogether ‖Z^{−,τ}_{w,t,a}−Z^{−,τ}_{w,t,a'}‖₂ ≤ C(h^{(d−2)/4}+h^{1/2}) ≤ Ch^{1/4}, and by time reversal the same holds for Z^{+,τ}. For h > 1 the difference is bounded by a constant.
By (1)–(3) and the Cauchy–Schwarz inequality the expectation in (W2) is ≤ C(τ^{−(d−2)/4}+τ/T)+C min(1,|a−v₀|^{1/4}) ≤ C(T^{−1/8}+|a−v₀|^{1/8}). ∎

With Theorem 6(a) this proves Theorem 5. ∎

## 5. How this bears on the question of the sheet, and what stays open

For forcing that is white in time and a white noise mollified in space by a bounded φ ≥ 0 of compact support, in the **whole L² region**:

| Part of the question | Answer |
|---|---|
| existence and uniqueness of the global solution with velocity b, almost surely | **yes**: one event of probability one for all b, for each fixed realisation, among all global solutions (Theorem 5 (i), (iv)); all positive global solutions are known (iii) |
| attraction, almost surely, data at time −T, T → ∞ | **yes**, all b, all sublinear Ψ at once (v) |
| attraction, almost surely, t → ∞ | **yes** for |Ψ_i(x)| ≤ A(1+|x|)^σ, every σ < 1 (vi); **no** for some Ψ_i = o(|x|) (`targets/global-solutions-she/`, item (D) of the sheet); in probability for all sublinear Ψ_i (item (A) of the sheet) |

So items 1 and 2 of the list "What remains open" on the sheet are settled in the region in which the sheet's results (A), (B) were proved.

*Open:* (a) weak disorder beyond the L² region. By Theorem 6(a) it is enough to prove (W1) with some p > 1, (W2) and (W3). By shear invariance the bounds for bridges need to be proved only for z = w = 0; what is needed is a local limit theorem at zero displacement with a polynomial rate in L¹, continuity in the drift with a polynomial rate, a uniform bound in L^p, and negative moments. (On Z^d the local limit theorem is known in L^p in the full weak-disorder phase, without a rate: Junk–Lacoin, arXiv:2611.02998v1, Theorem 1.) (b) Forcing that is correlated in time (no shear invariance, and the noise in disjoint windows is not independent), Poisson forcing (the kernel is not continuous in time; (W1), (W2) are available from `targets/polymer-factorization-poisson/`), the lattice (b ≠ 0 needs (W2) for tilted walks).

*Remark (heuristic, not a claim).* The normalisation 𝒦_v(0,0) = 1 is natural: near β_{L²} the mean-one solutions 𝒢_v should be discontinuous in v at random exceptional velocities (a distant region of high local weight changes 𝒢_v by O(1) for |v−v₀| ≤ S^{−1/2}), while such a region changes numerator and denominator of 𝒢_v(y,t)/𝒢_v(0,0) by the same factor. This is what the proof of Proposition B11 makes precise.

## 6. Literature and novelty

The searches and the papers opened are listed in [A], Section 6. For this part I opened in addition Junk–Lacoin, arXiv:2611.02998v1, Section 1 (local limit theorem on Z^d in L^p, p < p*(β), for all β in weak disorder including β_c; no rate; |x| of order √n). Verdicts:

| Result | Verdict |
|---|---|
| Theorem 5 (i): existence for each b | KNOWN ([Li26, Theorem 3.1]; b = 0: Kifer 1997, Cosco–Nakajima–Nakashima 2022); joint continuity in v on one event: NEW AS FAR AS WE CAN TELL |
| Theorem 5 (ii)–(vii) | NEW AS FAR AS WE CAN TELL for d ≥ 3 (d = 1: Bakhtin–Cator–Khanin, Bakhtin–Li, Janjigian–Rassoul-Agha–Seppäläinen, [Li26]). Closest results: [HKN26, Theorems 2, 3] (Z^d, b = 0, small β, in probability; uniqueness for past-measurable stationary solutions); [Ch26, Theorem 1.2] (invariant laws with bounded second moments); `targets/global-solutions-she/` (in probability; solutions that do not anticipate) |
| Theorem 6(a), Proposition B11 | NEW AS FAR AS WE CAN TELL |
| (W) in the L² region | essentially KNOWN: (W1), (W2): factorization/local limit theorems of Sinai, Vargas, Kifer, Cosco–Nakajima–Nakashima, and with uniform error for all end points `paper/continuous-factorization/`; (W3): Comets–Cosco–Mukherjee 2020, Theorem 1.3 (point-to-line), method of Talagrand and Carmona–Hu |

**Credit.** As in [A]. The idea to look at the quenched polymer at several well separated times and to use that a bad event has to happen in each of them is common in multiscale analysis; the use made of it here (conditioning on the later environment, so that badness is measured against the later partition functions) we have not found for directed polymers.

## 7. What an auditor should attack hardest

1. Lemma B6: the bad set is defined with the *later* environment Θ^e_{j−1}; conditionally on 𝓕_{j−1} only the noise between the levels j and j−1 is random. Check that 𝒵^w_z, A_j, B_j, D_j depend only on it, and that Hölder's inequality is used conditionally.
2. Lemma B9: the measurability {i exceptional} ∈ 𝓕_{i+n}, and the successive conditioning with i_{r+1}−1 = i_r+n. The denominators S^e_j are bounded below *relative to* 𝓩^e_{i−1} (Lemma B8), not absolutely.
3. Proposition B11 (γ): the decomposition at the smallest good level above i, and that (1') gives the bound for *every* starting point x and every T' ≥ 4T.
4. The order of the constants: c₁, c₂ from (W); then C₅, M, n, N; then ϵ. The factor 1+O(T^{−1/(16N)}) in Lemma B7 is the only place where the ratio L_{j−1}/L_j = T^{−1/(4N)} matters.
5. Lemma B2 (only first moments of 𝒵 and 𝒵^{−1} are used) and Lemma B3 (chain of scales; uniformity in T').
6. Section 4.4: the exceptional set of w is small in measure (not empty), and crude polynomial bounds are used on it.
7. Section 4.6(d) and the use of φ ≥ 0.

## 8. Proposed text for the sheet (LaTeX)

This text replaces the one in [A], Section 8.

```latex
\paragraph{Almost sure uniqueness for every fixed realisation, in the whole $L^2$ region.}
Let $d\ge3$, let the forcing be $\beta\,\xi$, $\xi(t,x)=\int\varphi(x-w)\,W(t,dw)$, $W$ space-time white noise, $\varphi\ge0$
bounded with compact support, $\beta^2<\beta^2_{L^2}$, and let $Z^{y,t}_{x,s}$ be the fundamental solution of
$\partial_tu=\frac12\Delta u+\beta\xi u$. A \emph{positive global solution} for a fixed realisation $\omega$ is a function
$u>0$ on $\mathbb R^d\times\mathbb R$ with $u(y,t)=\int u(x,s)Z^{y,t}_{x,s}(\omega)\,dx$ for all $s<t$; no measurability
in $\omega$ is assumed (so solutions may anticipate the noise).

\begin{theorem*}
There is an event of probability one on which the following holds.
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
So $K$ converges uniformly in the starting point, without high moments. A deterministic argument of Widder type then gives (2);
the exponential moments that it needs come from the values $u(0,t')$ at later times. For small $\beta$ there is a shorter proof by
hypercontractivity.

\noindent\emph{What remains.} Weak disorder outside the $L^2$ region: by the same proof it is enough to have, for some $p>1$, bounded
$p$-th and negative moments of the point-to-point partition function and the local limit theorem in $L^1$ with a polynomial rate.
Forcing that is correlated in time or not Gaussian; the lattice.
```

## Errata after the audit (22 December 2026, 01:48 PT)

The hostile audit (`audit_hostile_B.md`) and the blind reconstruction (`blind_reconstruction_A2.md`) found no error in a proof. The following corrections concern the text around the theorems. The labels F1–F8 are those of the audit.

- **F4.** Section 8, last sentence of the last item ("For some Ψ = o(|x|) this fails, see (D)"): add "if β > 0". For β = 0 the attraction holds for all Ψ = o(|x|).
- **F6.** Section 1 (and `constructor_A.md`, Section 5): also for φ of any sign one small β works for all σ < 1. For β ≤ β₁(d,φ) the hypotheses (W1)–(W3) hold with p = 2, θ = 1/8: (W1) is `constructor_A.md`, Lemma 3(a); (W3) is Lemma 5 there; (W2) is Lemma 3(c) there together with ‖Z^{±,τ}_a−Z^{±,τ}_{a'}‖₂ ≤ C|a−a'|^{1/4}, which follows as Lemma 3(b) there with the window min(τ,1/|a−a'|). Theorem 6(a) then gives all statements (0)–(vii). So the dependence of β₀ on σ in `constructor_A.md`, Theorem 2, disappears.
- For fixed b and all Ψ = o(|x|) the convergence as t → ∞ holds in probability; this follows from (v), because the noise is stationary in time.
- The sheet N214 uses its own text; it replaces Section 8.

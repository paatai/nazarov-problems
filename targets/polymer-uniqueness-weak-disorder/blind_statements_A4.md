Curated by Paata Ivanisvili

# Statements to be proved (N214, the lattice Z^d: semidiscrete stochastic heat equation)

**Setting.** d ≥ 3. (W^x)_{x∈Z^d} are independent two-sided standard Brownian motions on a complete probability space. X is the continuous-time simple random walk on Z^d with jump rate 1 (rate 1/(2d) to each neighbour), p_t(x) = P_0(X_t = x). For s < t, x, y ∈ Z^d let X be this walk on [s,t], started at x and conditioned on X_t = y, independent of W, and

 𝒵^{y,t}_{x,s} = E_X exp( β∫_s^tdW^{X_r}_r − ½β²(t−s) ),  Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}.

(Z is the fundamental solution of du(y,t) = Δu(y,t)dt+βu(y,t)dW^y_t, Δu(y) = (1/2d)Σ_{|z−y|=1}(u(z)−u(y)).) Let G = ∫_0^∞p_{2r}(0)dr < ∞ and assume 0 ≤ β² < 1/G. (This is the L² region: 1/G is the supremum of all β² for which the point-to-line partition functions are bounded in L².)

For λ ∈ R^d let H(λ) = (1/d)Σ_i(cosh λ_i−1), v(λ) = ∇H(λ) = (1/d)(sinh λ_i)_i. (The functions e^{−λ·y+H(λ)t} are the exponential solutions of the heat equation on Z^d×R.)

**Definition.** Fix ω. Let t₀ ∈ (−∞,∞]. A *positive solution on (−∞,t₀)* is a function u : Z^d×(−∞,t₀) → (0,∞) with u(y,t) = Σ_{x∈Z^d}u(x,s)Z^{y,t}_{x,s}(ω) for all s < t < t₀ and y ∈ Z^d; for t₀ = ∞ a *positive global solution*. Nothing is assumed about the dependence of u on ω.

**Theorem.** There are a version of the kernel that is continuous in (s,t), s < t, and positive, and an event Ω₀ with P(Ω₀) = 1 such that for every ω ∈ Ω₀:

(0) Z^{y,t}_{x,s} = Σ_zZ^{z,r}_{x,s}Z^{y,t}_{z,r} for all s < r < t, x, y ∈ Z^d.

(i) For every λ ∈ R^d there is a positive global solution 𝒦_λ with 𝒦_λ(0,0) = 1; 𝒦_λ(y,t) is continuous in (λ,t), and with a constant m that depends on d only |ln𝒦_λ(y,t)+λ·y−H(λ)t| ≤ C(ω)+m ln(1+|v(λ)|+|y|+|t|) for all λ, y, t.

(ii) Z^{y,t}_{x,s}/Z^{0,0}_{x,s} → 𝒦_λ(y,t) as s → −∞ and x/s → v(λ), uniformly for (λ,y,t) in compact sets.

(iii) For every t₀ ∈ (−∞,∞] and every positive solution u on (−∞,t₀) there is exactly one Borel measure μ on R^d with u(y,t) = ∫𝒦_λ(y,t)μ(dλ), y ∈ Z^d, t < t₀.

(iv) Let b ∈ R^d, u a positive solution on (−∞,t₀), t₁ < t₀, and suppose that for every i ≤ d and both signs there are integers R_k → ∞ with −ln u(±R_ke_i,t₁) ≥ ±b_iR_k−o(R_k). Then u = c𝒦_b, c > 0. In particular, for every b ∈ R^d there is, up to a positive factor, exactly one positive global solution with −ln u(x,0) = b·x+o(|x|), |x| → ∞.

(v) For every b ∈ R^d, every locally bounded ψ ≥ 0 with ψ(r)/r → 0 and all f_T : Z^d → (0,∞), T ≥ 1, with |ln f_T(x)+b·x| ≤ ψ(|x|): u_T(y,t) = Σ_xf_T(x)Z^{y,t}_{x,−T} satisfies u_T(y,t)/u_T(0,0) → 𝒦_b(y,t) as T → ∞, uniformly for (y,t) in compact sets.

(vi) For all b ∈ R^d, s ∈ R, σ ∈ (0,1), A, ϖ < ∞ and all f : Z^d → (0,∞) with |ln f(x)+b·x| ≤ A(1+|x|)^σ: u(y,t) = Σ_xf(x)Z^{y,t}_{x,s} satisfies max_{|y|≤ϖ}|ln[u(y,t)/u(0,t)]−ln[𝒦_b(y,t)/𝒦_b(0,t)]| → 0 as t → ∞.

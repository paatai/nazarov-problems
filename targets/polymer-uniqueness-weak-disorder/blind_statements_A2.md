Curated by Paata Ivanisvili

# Statements to be proved (N214, almost sure uniqueness of global solutions in the whole L² region)

**Setting.** d ≥ 3. φ : R^d → [0,∞) is bounded, measurable, with compact support, R(x) = ∫φ(x+w)φ(w)dw. W is space-time white noise on R×R^d on a complete probability space (Ω, 𝓕, P). p_t(x) = (2πt)^{−d/2}e^{−|x|²/(2t)}. For s < t and x, y ∈ R^d let X be a Brownian bridge from x (at time s) to y (at time t), independent of W, and

 𝒵^{y,t}_{x,s} = E_X exp( β∫_s^t∫_{R^d}φ(X_r−w)W(dr,dw) − ½β²R(0)(t−s) ),  Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}.

Let β²_{L²} := sup{γ ≥ 0 : E exp(γ∫_0^∞R(√2B_r)dr) < ∞}, B a standard Brownian motion in R^d with B_0 = 0 (β²_{L²} > 0 is known). We assume β ≥ 0 and **β² < β²_{L²}**.

**Definition.** Fix ω and a realisation of the kernel Z(ω). Let t₀ ∈ (−∞,∞]. A *positive solution on (−∞,t₀)* is a function u : R^d×(−∞,t₀) → (0,∞) such that u(·,s) is Borel measurable for every s and u(y,t) = ∫u(x,s)Z^{y,t}_{x,s}(ω)dx for all s < t < t₀, y ∈ R^d. For t₀ = ∞ it is called a *positive global solution*. Nothing is assumed about the dependence of u on ω.

**Theorem.** The kernel has a version that is continuous and positive on {(x,s,y,t) : s < t}, and there is an event Ω₀ with P(Ω₀) = 1 such that for every ω ∈ Ω₀:

(0) Z^{y,t}_{x,s} = ∫Z^{z,r}_{x,s}Z^{y,t}_{z,r}dz for all s < r < t and all x, y.

(i) There is a continuous function (v,y,t) ↦ 𝒦_v(y,t) > 0 on R^d×R^d×R with 𝒦_v(0,0) = 1 such that for every v ∈ R^d the function 𝒦_v is a positive global solution, and for a constant m that depends on d only
 |ln𝒦_v(y,t)+v·y−½|v|²t| ≤ C(ω)+m ln(1+|v|+|y|+|t|) for all v, y, t.

(ii) For all v, y, t: Z^{y,t}_{x,s}/Z^{0,0}_{x,s} → 𝒦_v(y,t) as s → −∞ and x/s → v, uniformly for (v,y,t) in compact sets.

(iii) For every t₀ ∈ (−∞,∞] and every positive solution u on (−∞,t₀) there is exactly one Borel measure μ on R^d with u(y,t) = ∫𝒦_v(y,t)μ(dv) for all y ∈ R^d, t < t₀.

(iv) Let b ∈ R^d, let u be a positive solution on (−∞,t₀) and let t₁ < t₀. Suppose that for every i ∈ {1,…,d} and both signs there is a sequence R_k → ∞ with −ln u(±R_ke_i,t₁) ≥ ±b_iR_k−o(R_k). Then u = c𝒦_b with a constant c > 0. In particular, for every b ∈ R^d there is, up to a positive factor, exactly one positive global solution u with −ln u(x,0) = b·x+o(|x|), |x| → ∞.

(v) For every b ∈ R^d, every locally bounded ψ : [0,∞) → [0,∞) with ψ(r)/r → 0 as r → ∞, and every family of Borel functions f_T, T ≥ 1, with |ln f_T(x)+b·x| ≤ ψ(|x|), the functions u_T(y,t) = ∫f_T(x)Z^{y,t}_{x,−T}dx satisfy u_T(y,t)/u_T(0,0) → 𝒦_b(y,t) as T → ∞, locally uniformly in (y,t).

(vi) For all b ∈ R^d, s ∈ R, σ ∈ (0,1), A, ϖ < ∞ and all Borel functions f with |ln f(x)+b·x| ≤ A(1+|x|)^σ: with u(y,t) = ∫f(x)Z^{y,t}_{x,s}dx, t > s,
 sup_{|y|≤ϖ}| ln[u(y,t)/u(0,t)] − ln[𝒦_b(y,t)/𝒦_b(0,t)] | → 0 as t → ∞.

(vii) For every (y,t) and every v ∈ R^d there is exactly one one-sided polymer ending at (y,t) with X_s/s → v in probability as s → −∞, and every one-sided polymer ending at (y,t) is a mixture of these. (A *one-sided polymer ending at (y,t)* is the law of an R^d-valued process (X_r)_{r<t} such that for all s < r₁ < … < r_n < t the conditional law of (X_{r₁},…,X_{r_n}) given (X_q)_{q≤s} has the density ∏_{i=0}^nZ^{x_{i+1},r_{i+1}}_{x_i,r_i}/Z^{y,t}_{x_0,s}, where x_0 = X_s, r_0 = s, x_{n+1} = y, r_{n+1} = t.)

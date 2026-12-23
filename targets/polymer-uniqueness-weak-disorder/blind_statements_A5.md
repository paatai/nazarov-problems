Curated by Paata Ivanisvili

# Statements to be proved (N214, Poissonian forcing)

**Setting.** d ≥ 3. η is a Poisson random measure on R×R^d with intensity ds dz. U(x) is the closed ball of volume 1 with centre x. For a path X on [s,t] let V_{s,t}(X) = {(r,z) : s < r ≤ t, z ∈ U(X_r)}. Let β > 0, λ = e^β−1. For x, y ∈ R^d and s < t let X be a Brownian bridge from x (time s) to y (time t), independent of η, and

 𝒵^{y,t}_{x,s} = E_X exp(βη(V_{s,t}(X))−λ(t−s)),  Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s},  p_t(x) = (2πt)^{−d/2}e^{−|x|²/(2t)}.

(So u(·,t) = ∫f(x)Z^{·,t}_{x,s}dx follows the heat equation ∂_tu = ½Δu−λu between the points of η, and is multiplied by e^β on the ball U(z) at a point (r,z) of η; Φ = −ln u is a viscous Hamilton–Jacobi flow with Poissonian kicks.)

Let v₀(z) = |U(0)∩U(z)| and γ_d = sup{γ ≥ 0 : E exp(γ∫_0^∞v₀(√2B_r)dr) < ∞}, B a standard Brownian motion from 0. Assume **λ² < γ_d** (the L² region).

**Definition.** Fix η. Let k₀ ∈ Z∪{∞}. A *positive solution on {k ∈ Z : k < k₀}* is a function u : R^d×{k ∈ Z : k < k₀} → (0,∞), Borel in the first variable, with u(y,l) = ∫u(x,k)Z^{y,l}_{x,k}dx for all integers k < l < k₀ and all y ∈ R^d; for k₀ = ∞ a *positive global solution*. Nothing is assumed about the dependence of u on η.

**Theorem.** There is an event Ω₀ of probability one such that for every η ∈ Ω₀, with all times in Z:

(0) 0 < 𝒵^{y,l}_{x,k} < ∞ and Z^{y,l}_{x,k} = ∫Z^{z,j}_{x,k}Z^{y,l}_{z,j}dz for all integers k < j < l and all x, y ∈ R^d.

(i) For every v ∈ R^d there is a positive global solution 𝒦_v with 𝒦_v(0,0) = 1; 𝒦_v(y,k) is continuous in (v,y), and |ln𝒦_v(y,k)+v·y−½|v|²k| ≤ C(η)+m ln(1+|v|+|y|+|k|) for all v, y, k, with a constant m = m(d).

(ii) Z^{y,k}_{x,−T}/Z^{0,0}_{x,−T} → 𝒦_v(y,k) as N ∋ T → ∞ and −x/T → v, uniformly for (v,y) in compact sets, for every k ∈ Z.

(iii) Every positive solution on {k < k₀}, k₀ ∈ Z∪{∞}, has the form u(y,k) = ∫𝒦_v(y,k)μ(dv) with exactly one Borel measure μ on R^d.

(iv) If u is a positive solution on {k < k₀}, k₁ < k₀, b ∈ R^d, and for every i ≤ d and both signs there is a sequence R_j → ∞ with −ln u(±R_je_i,k₁) ≥ ±b_iR_j−o(R_j), then u = c𝒦_b with c > 0. In particular, for every b ∈ R^d there is, up to a positive factor, exactly one positive global solution with −ln u(x,0) = b·x+o(|x|).

(v) If b ∈ R^d, ψ ≥ 0 is locally bounded, ψ(r)/r → 0, and f_T, T ∈ N, are Borel with |ln f_T(x)+b·x| ≤ ψ(|x|), then u_T(y,k) = ∫f_T(x)Z^{y,k}_{x,−T}dx satisfies u_T(y,k)/u_T(0,0) → 𝒦_b(y,k) as T → ∞, uniformly for y in compact sets, for every k.

(vi) If b ∈ R^d, s ∈ Z, σ ∈ (0,1), A, ϖ < ∞ and f is Borel with |ln f(x)+b·x| ≤ A(1+|x|)^σ, then u(y,k) = ∫f(x)Z^{y,k}_{x,s}dx satisfies sup_{|y|≤ϖ}|ln[u(y,k)/u(0,k)]−ln[𝒦_b(y,k)/𝒦_b(0,k)]| → 0 as Z ∋ k → ∞.

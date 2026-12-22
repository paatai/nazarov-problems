Curated by Paata Ivanisvili

# N023: Lerner's inequality for the centered maximal function, n ≥ 3, 1 < p < n/(n−2) (coordinator's sketch, unverified)

Claim: for n ≥ 3, 1 < p < n/(n−2), 0 ≤ f ∈ L^p(ℝⁿ): ‖f‖_p ≤ C(n,p) ‖M_0 f − f‖_p. Since (a+b)^p ≥ a^p + b^p, this gives ‖M_0 f‖_p^p ≥ (1 + C^{−p})‖f‖_p^p. The range is sharp for balls.

## Step 1. Iteration costs only a constant
g = M_0 f − f ≥ 0 a.e. By sublinearity M_0^N f ≤ f + Σ_{i<N} M_0^i g, so ‖M_0^N f‖_p ≤ ‖f‖_p + C_N ‖g‖_p with C_N = Σ_{i<N} ‖M_0‖_{p→p}^i. So it is enough to find N = N(n,p) with ‖M_0^N f‖_p ≥ 2‖f‖_p for all f ≥ 0.

## Step 2. Reduction to sets
M_0^N is monotone and positively homogeneous, so M_0^N f ≥ λ M_0^N 1_{f>λ}. If |{M_0^N 1_E ≥ c_0 M^{−(n−2)/n}}| ≥ c_0 M|E| for all E of finite measure, then by the layer-cake formula ‖M_0^N f‖_p^p ≥ (c_0 M^{−(n−2)/n})^p c_0 M ‖f‖_p^p = c_0^{p+1} M^{1−p(n−2)/n} ‖f‖_p^p,
and 1 − p(n−2)/n > 0. Take M large.

## Step 3. The set lemma
For a density point x of E let ρ(x) be the largest ρ with |E ∩ B(x,ρ)| ≥ |B_ρ|/M (finite, since |E| < ∞). Vitali: disjoint balls B_i = B(x_i,ρ_i) with E ⊂ ∪5B_i up to a null set; |E ∩ 5B_i| ≤ 5ⁿ|B_i|/M, so Σ|B_i| ≥ 5^{−n} M|E|. It remains to show, for every y ∈ B_i,
    M_0^N 1_E(y) ≥ c_0 M^{−(n−2)/n},   N = N(n,M).
Rescale: B_i = B(0,1), E′ = E ∩ B(0,1), |E′| = m|B_1| with m ≥ 1/M (take m = 1/M by continuity). Use only one radius s = m^{1/n} ≤ 1. Let T = A_s (average over B(·,s)), random walk X_0 = y, X_{i+1} uniform in B(X_i,s), τ the hitting time of E′. Then M_0^N 1_E(y) ≥ P_y(τ ≤ N), because M_0 h ≥ max(h, A_s h) a.e.
Let θ = 1 − s²/2, u(y) = E_y θ^τ. Then u = 1 on E′, u = θTu off E′, ν := (I − θT)u ≥ 0 is supported on E′, u = Σ_k θ^k T^k ν. Put κ = ∫ν.
- Dirichlet form: κ = ⟨ν,u⟩ = ⟨(I − θT)u,u⟩ = (1−θ)‖u‖² + (θ/2)∬|u(x) − u(z)|² k_s(x−z) dx dz.
- With a smooth bump φ_s at scale s/2, w = φ_s ∗ u: ‖∇w‖_2² ≤ C s^{−2} κ, ‖u − w‖_2² ≤ C κ. Sobolev (n ≥ 3): |{w ≥ 1/2}| ≤ C (s^{−2}κ)^{n/(n−2)}. Since u = 1 on E′: |E′| ≤ C(s^{−2}κ)^{n/(n−2)} + Cκ. With s = m^{1/n} both alternatives give κ ≥ c m.
- Lower bound of the Green function: for y, z ∈ B(0,1), Σ_k θ^k k_s^{(k)}(y−z) ≥ c s^{−2} (sum over k ∈ [C_1 s^{−2}, 2C_1 s^{−2}], local central limit theorem, uniformly in s ∈ (0,1]). Hence u(y) ≥ c s^{−2} κ ≥ c m^{1−2/n} = c m^{(n−2)/n} for every y ∈ B(0,1).
- P_y(τ ≤ N) ≥ u(y) − θ^N; take N = C s^{−2} log(2/m).

## Step 4. General K and n = 1, 2
- Let K be a centrally symmetric convex body. After a linear map K is isotropic (or in John position); the walk with steps uniform in sK is comparable with the one for balls, and all constants depend only on n.
- n = 1, 2: the same scheme with "Sobolev" replaced by recurrence: for every M there is N with |{M_0^N 1_E ≥ 1/2}| ≥ c_0 M|E|; then ‖M_0^N f‖_p^p ≥ 2^{−p} c_0 M ‖f‖_p^p. This recovers Zbarsky's theorem.

## Remarks
- The endpoint p = n/(n−2) and p > n/(n−2) fail for balls (sheet N023), so the range is sharp for balls. For other bodies K the sharp range can be larger (Zbarsky: for generic K there are no fixed points for p ≤ q with some q > n/(n−2)). Optional: is the inequality for (K,p) equivalent to the absence of fixed points in L^p, apart from a critical exponent?
- Check the literature: Zbarsky (J. Geom. Anal. 2021), Ivanisvili–Zbarsky, Korry, Pérez Lázaro, Ivanisvili–Jaye–Nazarov, and everything that cites them.

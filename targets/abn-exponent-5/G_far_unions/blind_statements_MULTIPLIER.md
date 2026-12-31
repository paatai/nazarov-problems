Curated by Paata Ivanisvili

# Statements only (removal by a multiplier). Prove or refute.

**Definitions.** e(s) = e^{2πis}, f^(ξ) = ∫f(x)e(−xξ)dx, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. S, T: finite unions of disjoint compact intervals; #T = number of components; T_ε = T+[−ε,ε]. For x ∈ S: A_x(S,T) ≤ B, if for every ε > 0 there is C with |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖S}|F|² for all t ≥ 1, F ∈ PW_{tT}; uniformly on a set of points, if C does not depend on x. For a finite union G: u_G = Martin function of ℂ∖(ℝ∖int G) (u_G = |Im z|+O(1)), E^G_xφ(X_τ) = value at x of the bounded harmonic function in ℂ∖(ℝ∖int G) with boundary values φ.
J(c,b) = ∫_c^b((b²−s²)/(s²−c²))^{1/2}ds, 0 < c < b.

**Theorem 1.** Let S = S_0∪C_1∪…∪C_n, C_i ⊂ I_i = [m_i−c_i,m_i+c_i], I_i∩S_0 = ∅, A_y(S,T) ≤ β_i uniformly on C_i. Let b_i > c_i, γ_i = β_i/J(c_i,b_i), ψ_i = β_i on I_i, ψ_i(y) = γ_i∫_{|y−m_i|}^{b_i}((b_i²−s²)/(s²−c_i²))^{1/2}ds for c_i < |y−m_i| < b_i, ψ_i = 0 elsewhere, γ = Σγ_i, ψ = Σψ_i, S_1 a union of components of S_0, x ∈ int S_1, ε > γ/2. Then A_x(S,T) ≤ A_x(S_0,T_ε)+E^{S_1}_xψ(X_τ)−γu_{S_1}(x).

**Corollary 2.** Let S_0 = K = [−½,½] be a component of S and |x| < ½. Then A_x(S,T) ≤ (|T|+γ(#T−1))(¼−x²)^{1/2}+E^K_xψ(X_τ).

**Lemma 3.** Let K = [−½,½] be a component of S and let all components of S to the right of K lie in [½,3/2]. If A_{x}(S,T) ≤ B uniformly for x ∈ K, then A_y(S,T) ≤ B for all y ∈ S, y > ½.

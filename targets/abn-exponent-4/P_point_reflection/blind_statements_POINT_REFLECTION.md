Curated by Paata Ivanisvili

# Blind statements: reflection to one evaluation point (N131)

**Setting.** f^(ξ) = ∫f(x)e^{−2πixξ}dx. S, Σ, T, T′ are finite unions of bounded intervals; PW_{tΣ} = {F ∈ L²(ℝ) : F^ = 0 off tΣ}. u_S is the function that is harmonic in ℂ∖(ℝ∖int S), 0 on ℝ∖int S, positive on int S, u_S(z) = |Im z|+O(1). E_xφ(X_τ) is the value at x of the bounded harmonic function in ℂ∖(ℝ∖int S) with the boundary values φ on ℝ∖S ("exit from S"). ℓ ≥ 0 is a step function on ℝ∖S with finitely many steps, upper semicontinuous, 0 outside a bounded set. A^ℓ_x(S,Σ) ≤ B means: for every ε > 0 there is C with |F(x)|² ≤ Ce^{2πt(B+ε)} for all t ≥ 1, F ∈ PW_{tΣ} with ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1. A_x = A^0_x, A(S,Σ) = limsup_{t→∞}(1/(2πt))log(1/δ(S,tΣ)), δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}.
φ = +∞ on S, φ = ℓ off S. A number c is right-admissible if φ(2c−z) ≥ φ(z) for all z > c, left-admissible if φ(2c−z) ≥ φ(z) for all z < c. An admissible step is y → 2c−y with y ≥ c, c right-admissible, or y ≤ c, c left-admissible.

**Given (black box).** Theorem Rw: let c be right-admissible. Then for every sequence t → ∞ there are a subsequence and s = s(t) ∈ [s_0,2s_0] (independent of c) such that sup{|v·𝐅(2c−x)|} ≤ e^{o(t)}sup{|v·𝐅(x)|} for x ≤ c, v ∈ ℂ^N, uniformly on compact sets; 𝐅 = (F_1,…,F_N) are the parts of F ∈ PW_{tΣ} in the N components of Σ, the suprema are over ∫_{ℝ∖S_s}|F|²e^{−2πtℓ_s} ≤ 1, S_s = S+[−s,s], ℓ_s(x) = max{ℓ(x′) : |x′−x| ≤ s}.

**Theorem P.** Let x_1 be an interior point of S. Suppose that for every R_1 every y ∈ ℝ∖S, |y| ≤ R_1, is carried to x_1 by a bounded number of admissible steps with mirrors in a compact set. Then A^ℓ_{x_1}(S,Σ) ≤ |Σ|u_S(x_1)+E_{x_1}ℓ(X_τ). If x ∈ S is carried to x_1 by finitely many admissible steps, A^ℓ_x(S,Σ) has the same bound.

**Theorem J⁺.** Let T = K∪N∪F, K = [−½,½] a component, N the components of T within the distance 1/3 of K, F = ∪K_i the others; right ones ½+[p_i,q_i], left ones −½−[p_i,q_i]. |T′| = 1, A_y(T,T′) ≤ β_i for y ∈ K_i. T_0 = K∪N. For s > 0: b_R(s) = max{β_i : i right, p_i ≤ s ≤ q_i}, B_R(s) = max{β_i : i right, q_i ≥ s}, b_L, B_L for the left ones. Let |x_1| ≤ 1/6, q_R = max of the right q_i, 𝒦_R ⊂ [2/3,∞) finite such that every s ∈ [½−x_1,2q_R] has a k ∈ 𝒦_R with s ≤ k ≤ s+½−x_1; e_R the smallest function with e_R(k−s) ≥ max{b_R(s),e_R(s)} for k ∈ 𝒦_R, k/2 ≤ s < k; 𝒦_L, e_L in the same way with −x_1. Then for x = x_1 and for all x ∈ N
 A_x(T,T′) ≤ u_{T_0}(x_1)+E_{x_1}ℓ(X_τ) (exit from T_0), where ℓ = max{b_R(s),e_R(s),B_R(s+1),B_L(s+½−x_1)} at ½+s and ℓ = max{b_L(u),e_L(u),B_L(u+1),B_R(u+½+x_1)} at −½−u.
For x ∈ (1/6,½] the bound holds with x_1 = 1/6 and ℓ = max{b_R(s),e_R(s),B_R(s+2/3),B_L(s+1/3)} at ½+s, ℓ = max{b_L(u),e_L(u),B_L(u+2/3),B_R(u+1/3)} at −½−u; for x ∈ [−½,−1/6) the mirror image.
Corollary: if all these numbers and all β_i are ≤ ½|T|, then A(T,T′) ≤ ½|T||T′|.

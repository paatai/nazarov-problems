Curated by Paata Ivanisvili

# Blind statement: Theorem J* (reflection to one point, different ranges on the two sides)

*Setting.* e(s) = e^{2πis}, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. T, T′ are finite unions of disjoint bounded closed intervals, |T′| = 1. A_x(T,T′) ≤ B means: for every ε > 0 there is C with |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖T}|F|² for all t ≥ 1, F ∈ PW_{tT′}. For a finite union G u_G is the continuous function on ℂ that is 0 on ℝ∖int G, positive and harmonic off ℝ∖int G, with u_G(z) = |Im z|+O(1); E_xφ(X_τ) is the value at x of the bounded harmonic function in ℂ∖(ℝ∖int G) with the boundary values φ (exit from G).
K = [−½,½] is a component of T, T = K∪N∪F, T_0 = K∪N, F = K_1∪…∪K_n; right components of F: ½+[p_i,q_i], left ones: −½−[p_i,q_i]; β_i ≥ 0, A_y(T,T′) ≤ β_i uniformly on K_i. The distance of a point is its distance from K. For s > 0: b_R(s) = max{β_i : i right, p_i ≤ s ≤ q_i}, B_R(s) = max{β_i : i right, q_i ≥ s}, b_R[s′,s″] = max{β_i : i right, p_i ≤ s″, q_i ≥ s′}, b_L, B_L for the left components, max ∅ = 0.
*Known tool (may be used).* Let φ = +∞ on T_0, φ = ℓ off T_0, ℓ ≥ 0 a bounded upper semicontinuous step function with bounded support. c is right-admissible if φ(2c−z) ≥ φ(z) for all z > c, left-admissible if this holds for all z < c. If all points of ℝ∖T_0 can be carried to an interior point x_1 of T_0 by steps y → 2c−y (y ≥ c, c right-admissible, or y ≤ c, c left-admissible; for bounded y a bounded number of steps with mirrors in a compact set), and ℓ ≥ β_i on K_i, then A_{x_1}(T,T′) ≤ u_{T_0}(x_1)+E_{x_1}ℓ(X_τ), and the same bound holds for all points of T_0 that are carried to x_1.

**Statement.** Let 0 ≤ x_1 < ½, a = ½+x_1, a′ = ½−x_1, s_0 ∈ [0,2x_1] such that T has no point with a distance in (0,s_0) on the right of K; 0 < A ≤ a, 0 < A′ ≤ a′, A+A′ ≤ 2a′+s_0. All right points of N have distances ≤ A, all left points of N distances ≤ A′. Let ℓ have the values
 at ½+s: max{b_R(s), b_L[s+A′,max{s,s_0}+1], B_R(s+A+A′), B_L(s+A+2A′)},
 at −½−u: max{b_L(u), b_R[u+A,u+1+s_0], B_L(u+A+A′), B_R(u+2A+A′)} (s, u > 0).
Then A_x(T,T′) ≤ u_{T_0}(x_1)+E_{x_1}ℓ(X_τ) for x = x_1, for all x ∈ N, for x ∈ K with x ≥ max{x_1,A−x_1} and for x ∈ K with x ≤ −x_1−A′.

Task: prove or disprove; if the statement is false, give a counterexample.
Curated by Paata Ivanisvili

# Blind statements: a sharp flux inequality and the thickening theorem

*Setting.* T is a finite union of disjoint bounded closed intervals of positive length. u = u_T is the continuous function on ℂ with u = 0 on ℝ∖int T, u > 0 harmonic in ℂ∖(ℝ∖int T), u(z) = |Im z|+o(1) at ∞. X_T(x) = ∂_yu_T(x+i0) for x ∈ ℝ∖T.

**Statement 1.** Let p ∈ int T, δ > 0, W = (p−δ,p) or W = (p,p+δ), E = W∖T, m = |E| > 0, s = |W∩T| = δ−m. Then u_T(p) ≤ (s/m)^{1/2}∫_EX_T dx. Consequently m·u_T(p) ≤ (δ/2)∫_EX_T dx. The constant 1 in the first inequality is optimal.

**Statement 2.** Let v > 0, δ > 0, P = {x ∈ T : u_T(x) ≥ v}, 𝒩 = (P+[−δ,δ])∖T. Then v|𝒩| ≤ (δ/2)∫_𝒩X_T dx ≤ (δ/2)(|𝒩|+|T|); so |P+[−δ,δ]| ≤ |T|·2v/(2v−δ) if δ < 2v. (No condition on the number of components.)

Task: prove or disprove; if a statement is false, give a counterexample.

Curated by Paata Ivanisvili

# Blind statements: arbitrary blocks at a reflection point (N131)

**Setting.** As in blind_statements_POINT_REFLECTION.md: S, Σ = Σ_1∪…∪Σ_N finite unions of intervals, ℓ ≥ 0 an upper semicontinuous step function on ℝ∖S with bounded support, φ = +∞ on S, φ = ℓ off S; right- and left-admissible mirrors, admissible steps y → 2c−y. 𝓕_ℓ(t) = {F ∈ PW_{tΣ} : ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1}. F_j is the part of F ∈ PW_{tΣ} with frequencies in tΣ_j. For v ∈ ℂ^N, v ≠ 0: F_v = Σv_jF_j, J = {j : v_j ≠ 0}, Σ_J = ∪_{j∈J}Σ_j. x_1 ∈ int S is *reached* if for every R_1 all y ∈ ℝ∖S, |y| ≤ R_1, are carried to x_1 by a bounded number of admissible steps with mirrors in a compact set. |F_v| ⪯ g on M: for every ε > 0 there is C with |F_v(y)| ≤ Ce^{πt(g(y)+ε)} for y ∈ M, t ≥ 1, F ∈ 𝓕_ℓ(t).

**Given (black boxes).** Theorem Rw (see blind_statements_POINT_REFLECTION.md), and the simple bounds, for the norms ‖F‖_s² = ∫_{ℝ∖S_s}|F|²e^{−2πtℓ_s}, p_{s,x}(v) = sup{|F_v(x)| : ‖F‖_s ≤ 1}, 0 ≤ s ≤ 3s_0: p_{s,x}(v) ≥ c|v| for bounded real x; p_{s,x}(v) ≤ t^C|v| for real |x| ≥ R_1; p_{s′,x} ≤ t^Ce^{C√(s′−s)t}p_{s,x} for s ≤ s′; |F(x)| ≤ Cte^{πtℓ_s(x)}‖F‖_s off S_s.

**Theorem Q.** Let x_1 be reached. (a) If g ≥ 0 is an upper semicontinuous step function on ℝ∖S with bounded support and |F_v| ⪯ g on ℝ∖S, then |F_v| ⪯ |Σ_J|u_S(x_1)+E_{x_1}g(X_τ) at x_1 (exit from S). (b) If |F_v| ⪯ Y at x_1, Y ≥ 0, then |F_v| ⪯ Y on ℝ∖S and at the points of S that are carried to x_1.

**Corollary 1.** Let Σ = Σ_B∪Σ_R be a decomposition into unions of components, |F_R| ⪯ g on ℝ∖S. Then at x_1 |F_B| ⪯ |Σ_B|u_S(x_1)+E_{x_1}[max{ℓ,g}(X_τ)] and |F_R| ⪯ |Σ_R|u_S(x_1)+E_{x_1}g(X_τ); the exponent A^ℓ_{x_1}(S,Σ) is at most the larger number.

**Corollary 2.** If |F_R| ⪯ 0 on ℝ∖(S∪Z), Z a finite union of bounded intervals, P = P_{x_1}(X_τ ∈ Z) < 1, then |F_R| ⪯ |Σ_R|u_S(x_1)/(1−P) at x_1 and on ℝ∖S.

**Corollary 3.** Let S be an interval with centre c, ℓ = 0. Then every x_1 ∈ int S is reached, and for real x, x′ with |x′−c| ≤ |x−c| and all v: p_{s,x}(v) ≤ e^{o(t)}p_{s,x′}(v), uniformly on compact sets (along the subsequences and with the s = s(t) of Theorem Rw).

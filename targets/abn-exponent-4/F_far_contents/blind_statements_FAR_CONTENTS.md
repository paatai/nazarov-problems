Curated by Paata Ivanisvili

# N131, blind statements for FAR_CONTENTS_FINAL_D.md

S, T are finite unions of disjoint bounded closed intervals, t ≥ 1, e(s) = e^{2πis}. 𝓕(t): all F ∈ L²(ℝ) with frequencies in tT, |F| ≤ 1 on ℝ∖S, ∫_{ℝ∖S}|F|² ≤ 1, ‖F‖_2 ≤ C_1e^{C_1t}. F_C = the part of F with frequencies in tC, C a union of components of T. u_G is the Martin function of ℂ∖(ℝ∖G) (u_G = 0 on ℝ∖G, u_G(z) = |Im z|+O(1)); for an interval u_G(x) = (s(|G|−s))^{1/2}. A*_+(C) = lim_{h→0+}sup{A(S,C+[−h,h]) : |S| = 1}, A = exponent as in blind_statements_BOUND.md. For bounded m ≥ 0 with compact support, m_x^±(y) = sup{m(x±y′) : 0 ≤ y′ ≤ y}, 𝓜(x) = (2/π)∫_0^∞(m_x^++m_x^−)(y)y^{−2}dy.

**F1.** Let m = 0 on (−d_0,d_0) and 𝓜(0) < g. For every ε > 0 there are C and entire functions ψ_t, t ≥ 1, with frequencies in [−tg/2,tg/2], ψ_t(0) = 1, |ψ_t(y)| ≤ C(1+|y|)^{−2}exp(πt(ε−m(y))) on ℝ.

**F2.** Let C ≠ T be a union of consecutive components of T, dist(C,T∖C) ≥ g > 0. Suppose log|F| ≤ πt(m+o(1)) on ℝ uniformly for F ∈ 𝓕(t), m ≥ 0 bounded, upper semicontinuous, with compact support. Let K be closed, m = 0 near K, sup_K𝓜 < g. Then log|F_C| ≤ o(t) on K, uniformly for F ∈ 𝓕(t).

**F3.** T = T_0∪…∪T_P (consecutive groups of components, disjoint hulls), h_0 = |hull T_0|, g_i = dist(T_i,T∖T_i). S ⊂ J′∪H_1∪…∪H_Q (disjoint compact intervals). Suppose log|F_{T_i}| ≤ πt(B+o(1)) on ℝ for i ≥ 1 and log|F| ≤ πt(c_j+o(1)) on S∩H_j, uniformly for F ∈ 𝓕(t). B_+ = max{B,c_j}; m = h_0u_{J′}+B_+ on J′, m = c_j on H_j, m = 0 elsewhere; E(g) = J′∪∪H_j∪{𝓜 ≥ g}. Then log|F_{T_i}| ≤ πt(A*_+(T_i)|E(g_i)|+o(1)) on ℝ, i ≥ 1.
You may use: for a finite union K and ε > 0 there is C(K,ε) with ‖G‖_2² ≤ C(K,ε)exp((2πA*_+(K)+ε)|Z|t)∫_{ℝ∖Z}|G|² for all G with frequencies in tK, all measurable Z with |Z| < ∞, t > 0.

**F4.** If a_i ≤ ½|T_i|(L′+λ′Σ_jc_j) (i ≥ 1) and c_j ≤ ½|S_j|(L+λΣ_ia_i) (j ≥ 1), f = Σ_{i≥1}|T_i|, s = Σ_{j≥1}|S_j|, ¼λλ′fs < 1, then a_i ≤ ½|T_i|(L′+½λ′sL)/(1−¼λλ′fs), c_j ≤ ½|S_j|(L+½λfL′)/(1−¼λλ′fs).

Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction, level 1, file B

**Setting.** f^(y) = ∫f(x)e^{−2πixy}dx; P_S = multiplication by 1_S, P_Σ = Fourier multiplier with 1_Σ; C(S,Σ) is the smallest constant with ‖f‖² ≤ C(∫_{S^c}|f|²+∫_{Σ^c}|f^|²); 1/C ≤ 1−‖P_SP_Σ‖² ≤ 2/C. u_Ω(x) = mean exit time from Ω of the Cauchy process on ℝ (jump density 1/(πx²)) started at x; known: max u_Ω ≤ |Ω|/2.
Order: Claim 16, Claim 17, Claim 18.

**Claim 16.** For b, h > 0 put κ(b,h) = 2(b+h)·log cot(πh/(4(b+h))).
(a) Let q ≥ 2, η, τ ∈ (0,1], and let S be contained in the union of q intervals of lengths ≤ b with mutual distances ≥ h ≥ τb. Then C(S,Σ) ≤ C(q,η,τ)e^{(1+η)κ(b,h)|Σ|} for EVERY measurable Σ with |Σ| < ∞.
(b) κ(b,h) cannot be lowered: for S_m = ∪_{|j|≤m}[jP−b/2,jP+b/2], P = b+h, ε > 0, m ≥ m(ε,h/b) and all intervals I: −log(1−‖P_{S_m}P_I‖²) ≥ (1−ε)κ(b,h)|I|−C(m,ε,b,h)−log(1+|I|).
Consequence: exponent π for |S||Σ| if κ(b,h) ≤ π|S|; for q intervals of equal length b: if the gaps are ≥ t_qb, t_2 = 0.0731, t_3 = 0.0123, t_4 = 0.0025.

**Claim 17.** Let S be a union of q ≥ 2 intervals of equal length with equal gaps, of ANY size. Then C(S,Σ) ≤ C(q,η)e^{(π+η)|S||Σ|} for every η ∈ (0,1] and every measurable Σ with |Σ| < ∞.
In Claims 16, 17 S and Σ can be exchanged.

**Claim 18.** Let S be a finite union of disjoint intervals, each of length ≥ |S|/4 (so at most four intervals); the gaps are ARBITRARY. Then C(S,Σ) ≤ C_ηe^{(π+η)|S||Σ|} for every η ∈ (0,1] and EVERY measurable Σ with |Σ| < ∞; C_η depends only on η. The same with S and Σ exchanged.

**Facts that may be used.** You may use: (N) as in Claim 11. (Red) For every η ∈ (0,1] there are N, C < ∞ such that for every S contained in two intervals of length at most b and every Σ of finite measure there is a union Σ* of at most N intervals with |Σ*| ≤ (1+η)|Σ| and C(S,Σ) ≤ Ce^{ηb|Σ|}C(S,Σ*). (One) If S is an interval, C(S,Σ) ≤ C_ηe^{(π+η)|S||Σ|} for every Σ of finite measure.
(BLL) The rearrangement inequality of Brascamp, Lieb and Luttinger; for the Cauchy process killed outside an open set Ω ⊂ ℝ it gives: mean exit time ≤ |Ω|/2, and ∫_AG_Ω(x,y)dy ≤ ∫_{A*}G_{Ω*}(0,y)dy for A ⊂ Ω (A*, Ω* centred intervals of the same measure).
(Red_q) for every η ∈ (0,1] and q there are N, C < ∞ such that for every S contained in q intervals of length at most b and every Σ of finite measure there is a union Σ* of at most N intervals with |Σ*| ≤ (1+η)|Σ| and C(S,Σ) ≤ Ce^{ηb|Σ|}C(S,Σ*). (N) δ(S,Σ) ≥ c_0e^{−C_0|S||Σ|} (Nazarov 1993). Numerical values of max u_S for explicit unions of two or three intervals.

Curated by Paata Ivanisvili

# N131, all measurable sets: input for a blind reader, part 1 (level 1, statements only)

**Notation.** S, Σ ⊂ ℝ measurable of finite positive measure; f^(ξ) = ∫f(x)e^{−2πixξ}dx. P_S = multiplication by 1_S, Q_Σ = the Fourier projection to Σ. δ(S,Σ) = 1−‖P_SQ_Σ‖² = inf{∫_{ℝ∖Σ}|f^|² : f ∈ L²(S), ‖f‖ = 1}, E(S,Σ) = log(1/δ(S,Σ)). E is symmetric in S and Σ and invariant under (S,Σ) → (aS,a^{−1}Σ). For h > 0: S_h = S+(−h/2,h/2), N(h) = |S_h|/h, n_S(h) = number of components of S_h; Σ_g, N_Σ(g) = |Σ_g|/g, n_Σ(g) in the same way.

**May be used without proof.**
(N) [Nazarov] E(S,Σ) ≤ C_0|S||Σ|+C_0 for all measurable S, Σ of finite measure (C_0 absolute).
(H) Let κ ≥ π be a fixed number. For all M, N and ε > 0 there is C(M,N,ε) with E(S,Σ) ≤ (κ+ε)|S||Σ|+C(M,N,ε) whenever S is a union of at most M and Σ a union of at most N intervals. [For the reader: whether this is true for κ = π is not the question here. It is a hypothesis.]
(T10) [follows from (H); proved elsewhere] There is an absolute c_* > 0, and for every ε ∈ (0,1] there is C(ε), such that with T = |S||Σ| and q = exp(−T^{c_*/2}) the two conditions |S_{q|S|}| ≤ (1+ε/20)|S|, |Σ_{q|Σ|}| ≤ (1+ε/20)|Σ| imply E(S,Σ) ≤ (κ+ε)T+C(ε).

**Maximizers.** Let κ′ > κ. Fix two finite grids of intervals (one in x, one in ξ) and T_1 > 0, and consider the finite class of all pairs (S,Σ) of unions of cells of these grids with |S||Σ| ≤ T_1. A *maximizer* is a pair in this class at which E(S,Σ)−κ′|S||Σ| is as large as possible, with E(S,Σ) ≥ κ′|S||Σ|, normalized by dilation to |S| = 1, |Σ| = T. All constants C, T_0 below may depend on κ′, but not on the grids and T_1. k = ⌈C_2T⌉ with an absolute C_2 (large; the reader may choose it), 𝖬 = C(log T)^4.

**Theorem A (localization at every scale).** For every maximizer with T ≥ T_0 and every l > 0: at most 𝖬|Σ_{k/l}|/T cells of a grid of length l meet S, and at most 𝖬|S_{k/l}| cells of a grid of length l meet Σ.

**Theorem B (no slow start).** Let 0 < ε_5 ≤ 1/10. For every maximizer with T ≥ T_0(ε_5) and 2 ≤ K_0 ≤ T^{1/4}: if h_1 = sup{h : |S_h| ≤ 1+ε_5} and h_M = sup{h : |S_h| ≤ K_0}, then log(h_M/h_1) ≤ C(ε_5)K_0^3(log T)^{12}. The same holds for Σ with |Σ_g|/T in the place of |S_h|. (Any fixed powers of K_0 and log T in the place of 3 and 12 are good enough.)

**Hypothesis (BL).** There are y_0 ∈ (0,1/2] and, for every θ_0 ∈ (0,y_0/256], a number T_0(θ_0) such that for every maximizer with T ≥ T_0(θ_0) and every h > 0 with n_S(h) ≥ T^{−θ_0}N(h) there is h′ ∈ [hT^{y_0},hT] with N(h′) ≥ n_S(h)(h/h′)^{1/16}. The same with S and Σ exchanged.

**Theorem C.** Suppose (H) and (BL) (for every κ′ > κ). Then for every ε > 0 there is C(ε) such that E(S,Σ) ≤ (κ+ε)|S||Σ|+C(ε) for ALL measurable S, Σ ⊂ ℝ of finite measure.

**Task.** Prove Theorems A, B, C (Theorem A and B may be used in the proof of C), or show that a statement is false or that it needs a further hypothesis.

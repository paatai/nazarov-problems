Curated by Paata Ivanisvili

# Blind statements, target heat-smoothing-7, constructor A (setting and claims only)

**Setting.** n ≥ 1, {−1,1}^n with the uniform probability measure, E its mean, ‖f‖_p = (E|f|^p)^{1/p}. For f: {−1,1}^n → ℝ write f = Σ_S a_S w_S, S ⊂ {1,…,n}, w_S(x) = ∏_{j∈S}x_j. The operators Δ and e^{−tΔ} (t ≥ 0) are defined by Δw_S = |S|w_S, e^{−tΔ}w_S = e^{−t|S|}w_S.
For 1 ≤ d ≤ n let T_d be the space of all real f with a_S = 0 whenever |S| < d. log is the natural logarithm, e its base.

**Theorem A.** There is an absolute constant c > 0 such that for all p ∈ [2,4], all n ≥ d ≥ 1 and all f ∈ T_d
 (A1) ‖e^{−tΔ}f‖_p ≤ exp(−c d t/log(e/t))‖f‖_p for 0 < t ≤ 1, and ‖e^{−tΔ}f‖_p ≤ exp(−c d t)‖f‖_p for t ≥ 1;
 (A2) ‖Δf‖_p ≥ c (d/log(ed))‖f‖_p.

**Theorem B.** For every p ∈ (2,4] there is c_p > 0 such that for all n ≥ d ≥ 1 and all f ∈ T_d
 (B1) E|f|^{p−2}f·Δf ≥ c_p (d/log(ed)) E|f|^p;
 (B2) ‖e^{−tΔ}f‖_p ≤ exp(−c_p d t/log(ed))‖f‖_p for all t ≥ 0.

**Theorem C.** Let 1 < q ≤ 2, let f ≠ 0 be any real function on {−1,1}^n and B(t,T) = E[(e^{−TΔ}((e^{−tΔ}f)²))^q] for t, T ≥ 0. Let L > 0, T_1 > 0, t_1 ≥ 0, T(t) = T_1+L(t−t_1). Then 𝒬(t) := −(1/(2q))(d/dt)log B(t,T(t)) satisfies
 0 ≤ 𝒬(t) ≤ (1−e^{−2T_1})^{−1/L}𝒬(t_1) for all t ≥ t_1.

**Extensions.** Theorems A, B, C also hold for functions with values in a real or complex Hilbert space ((e^{−tΔ}f)² is replaced by |e^{−tΔ}f|², f·Δf by the real part of the scalar product), with the same kind of constants.

**Not claimed.** The rate c_pd for any p > 2; anything new for p > 4; that the factor log is necessary.

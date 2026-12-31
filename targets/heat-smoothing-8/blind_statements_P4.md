# Curated by Paata Ivanisvili

# N213, Task P4: statements without proofs (for independent re-derivation), 15:16 PT, 30 December 2026

Setting: {−1,1}^n, uniform measure, E = mean, w_S = Π_{j∈S}x_j, N w_S = |S|w_S, P_t = e^{−tN}; T_d = functions with f^(S) = 0 for |S| < d; functions real, complex or Hilbert-space valued. D_jf(x) = f(x)−f(x with x_j → −x_j), Γ(f) = ¼Σ_j|D_jf|².

**S1.** (Local Bochner inequality.) With Γ_2(f) = (1/16)Σ_{i≠j}|D_iD_jf|²+¼Σ_j|D_jf|²: for every f, every point x, every s > 0
 (P_sΓ(f))² ≤ P_s(|f|²)·P_s[Γ_2(f)+Γ(f)/(e^{2s}−1)].

**S2.** For f ∈ T_d, r > 0, C > 0
 4E[Γ(f)P_r|f|²]+(2+C)E[|f|²N P_r|f|²] ≥ 4d(1−e^{−r})^{2/C}E[|f|²P_r|f|²].

**S3.** For f ∈ T_d, C > 0, τ > 0: ‖P_{(1+C/2)τ}f‖_4 ≤ exp(−d∫_0^τ(1−e^{−Cs})^{2/C}ds)‖f‖_4.

**S4.** For f ∈ T_d: ‖P_tf‖_4 ≤ exp(−(3/20)d t/(2+log(1/t)))‖f‖_4 for 0 < t ≤ 1, ‖P_tf‖_4 ≤ exp(−(3/80)d t)‖f‖_4 for t ≥ 1.

Constants do not depend on n, d. Not claimed: the rate exp(−c d t) for small t.

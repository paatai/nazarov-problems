Curated by Paata Ivanisvili

# Blind statements: averages over single coordinates on the discrete cube

**Setting.** {−1,1}ⁿ with the uniform probability measure, p ≥ 2, f : {−1,1}ⁿ → ℂ, f = Σ_S f̂(S)w_S with the Walsh functions w_S = ∏_{j∈S}x_j. N is the linear operator with Nw_S = |S|w_S, E_j is the average over the variable x_j. T_d(n) is the space of all f with f̂(S) = 0 for |S| < d. ‖·‖ is the norm of L^p, f* = |f|^{p−2}f, and ⟨u,v⟩ = Re(ū v).
For σ ∈ [0,1] let A be a random subset of {1,…,n} that contains each j independently with probability σ; E_A = ∏_{j∈A}E_j and F_f(σ) = 𝔼_A‖E_Af‖^p.
For c > 0 let (S_c) on T_d(n) be the statement: Σ_{j=1}^n‖E_jf‖^p ≤ (n−cd)‖f‖^p for all f ∈ T_d(n).

**Prove or disprove each of the following.**

**S1.** For every f: E⟨f*,Nf⟩ ≤ Σ_j(‖f‖^p−‖E_jf‖^p) ≤ p·E⟨f*,Nf⟩.

**S2.** (S_c) on T_d(n) implies ‖e^{−tN}f‖ ≤ e^{−cdt/p}‖f‖ for all f ∈ T_d(n), t ≥ 0.

**S3.** If f is homogeneous of degree m (f̂(S) = 0 for |S| ≠ m), then Σ_j‖E_jf‖^p ≤ (n−m)‖f‖^p, with equality if f takes only the values 1 and −1.

**S4.** For fixed n, d, c: (S_c) on T_d(n) holds if and only if F_f(σ) ≤ (1−σ)^{cd}‖f‖^p for all f ∈ T_d(n) and all σ ∈ [0,1].

**S5.** If there are constants C, c > 0 with F_f(σ) ≤ C(1−σ)^{cd}‖f‖^p for all n, d, all f ∈ T_d(n) and all σ ∈ [0,1], then the same inequality holds with C = 1.

**S6.** Let 2 < p < q ≤ ∞ and 1/p = (1−θ)/2+θ/q. Suppose that there is a constant K such that for all n, d and all f ∈ T_d(n) the norm of f in the complex interpolation space [(T_d(n),‖·‖_{L²}), (T_d(n),‖·‖_{L^q})]_θ is at most K‖f‖_{L^p}. Then (S_c) holds for all n and d with c = (q−p)/(q−2) (c = 1 if q = ∞).

**S7.** For every p ≥ 2 and σ ∈ (0,1) there is γ > 0, depending only on p and σ, with F_f(σ) ≤ e^{−γd}‖f‖^p for all n, d and all f ∈ T_d(n).

**S8.** For n = 2 and every f with mean zero: ‖E_1f‖^p+‖E_2f‖^p ≤ ‖f‖^p.

Curated by Paata Ivanisvili

# N131, part B: statements only for ASSEMBLY_3_B.md (version 4)

δ(S,Σ) = 1−‖P_SP_Σ‖², E = log(1/δ), |S| = 1, |Σ| = T, finite unions of intervals, S_h = S+(−h/2,h/2), h-clusters = parts of S in the components of S_h, content(K) = log(∫_K|f|²/δ), f extremal. (N): E ≤ C_0T+C. (FC): E ≤ (π+ε)T+C(M,N,ε) for unions of at most M, N intervals.

**S1 (accounting).** n steps; in step k a family of ≥ c_1N_k disjoint cells such that removing any part 𝒦′ costs ≤ ρN_kT·max_{𝒦′}|K|+D_1. Then 𝒦′ with ≥ (c_1/2)N_k cells can be chosen in each step with total cost ≤ 40(ρ/c_1)log₂(n+2)T+nD_1.

**S2 (localization).** Range of scales ≤ e^R. At a cost ≤ εT+CR²log T one reaches a pair with |S_l| ≤ M_0N_Σ(T/l) and N_Σ(T/l) ≤ M_0|S_l| for all dyadic l in [e^{−2R},e^{2R}] at once, M_0 = (C/ε)(log(R+2))², N_Σ(g) = number of cells of length g that meet Σ.

**S3 (flux count).** S in finitely many blocks of lengths ≤ β, distances ≥ h, s_k = 2^kh, β < s_{n+1}; any two blocks of length ≥ s_k have distance ≥ t_ks_k (t_ks_k nondecreasing, between h and s_k). t̃_k = min_{i≥k}2^{(i−k)/4}t_i, k_0 = ⌈log₂(1/min t_k)⌉, Θ = Σ_{k≥k_0}t̃_k. For f ∈ L²(S) and every block I: log(∫_I|f|²/∫_{ℝ∖Σ}|f^|²) ≤ C_0|S∩I||Σ+(−a,a)|(1+Ce^{−cΘ}(1+β/h))+Cℓ⁴/min t_k, a = Cℓ⁶/(h min t_k), ℓ = logarithm of the numbers of pieces and of the ratios of lengths.

**S4 (typical clusters).** N = |S_h|/h ≥ C. There are absolute η, c_7 > 0 such that all h-clusters K with hull ≤ 20h, except some of total length ≤ 4|S_h|N^{−η}, satisfy content(K) ≤ C|S∩K||Σ+(−a,a)|N^{1−c_7}+C(log T)⁴N^{3η}, a = C(log T)⁶N^{3η}/h.

**S5 (duality).** If for all scales h with |S_h| ≥ N_0h the h-clusters with hull ≤ 20h have total length < |S_h|/20, the same for Σ, and S2 holds, then S lies in ≤ 4N_0 intervals of length ≤ (M_0N_0)^C and Σ in ≤ 4N_0 intervals of length ≤ T(M_0N_0)^C.

**S6 (cleaning).** Σ in N intervals of length ≤ QT, lengths and gaps of S ≥ T^{−2/5}. At a cost ≤ ε′T+C log T one gets S′ ⊂ S with |S′_h| ≤ 1+2c for h ≤ ε′c/(C(2+C/c)^NQ).

**Theorem A.** (FC) implies: for every ε there is C(ε) with C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for all pairs of finite unions whose lengths, gaps and hulls (|S| = 1, |Σ| = T) lie in [T^{−2/5},T^{2/5}] for S and in T·[T^{−2/5},T^{2/5}] for Σ.

**S7 (windows).** (S,Σ) satisfies S2 with a constant M_0 ≤ T^{ε_4/10}; hT^{1/2} ≤ D ≤ hT^{1−6η}; f extremal, δ its leak; N_S(h) = |S_h|/h. For all h-clusters K with hull ≤ hT^{ηε'}, except some of total length ≤ CT^{−ηε'/2}|S_h|: the removal of ANY family 𝒦' of them costs ≤ max_{𝒦'}D_K+C log T, D_K = C M_0T·N_S(D)(T^{ε'}+min(D/h,N_S(h))^{1−c})|S∩K|+T^{6η}. (η, c > 0 absolute, ε', ε_4 small absolute.) Nothing is assumed on Σ except S2.

**Theorem 9.** (FC) implies: there is an absolute c_* > 0 such that for every ε there is C(ε) with C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for all pairs of finite unions of intervals whose lengths, gaps and hulls (|S| = 1, |Σ| = T) lie in [e^{−R},e^R] for S and in T·[e^{−R},e^R] for Σ, R ≤ T^{c_*}.

*Not claimed:* R > T^{c_*}; all measurable sets; (FC).

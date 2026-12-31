Curated by Paata Ivanisvili

# N131, all measurable sets: input for a blind reader, part 3 (level 1, statements only)

**Notation.** S, Σ ⊂ ℝ of finite positive measure; f^(ξ) = ∫f(x)e^{−2πixξ}dx; δ(S,Σ) = inf{∫_{ℝ∖Σ}|f^|² : f ∈ L²(S), ‖f‖ = 1}, E = log(1/δ). S_h = S+(−h/2,h/2), N(h) = |S_h|/h, n_S(h) = number of components of S_h; h-clusters of S = the parts of S in the components of S_h, hull K = the shortest interval that contains K. The same for Σ. C, C_0, c absolute.
**Maximizers.** κ > π. Fix two finite grids of intervals (in x and in ξ) and T_1 > 0; in the finite class of all pairs of unions of cells of these grids with |S||Σ| ≤ T_1 let (S,Σ) maximize E(S,Σ)−κ|S||Σ|, and let E(S,Σ) ≥ κ|S||Σ|. Normalization |S| = 1, |Σ| = T, T large. f ∈ L²(S) extremal, ‖f‖ = 1, δ = ∫_{ℝ∖Σ}|f^|².

**May be used without proof.**
(N) E(S,Σ) ≤ C_0|S||Σ|+C_0 for all measurable S, Σ of finite measure.
(M) 𝒦 ⊂ S a union of grid cells, a = ∫_𝒦|f|² ≤ ½: κT|𝒦| ≤ log(1+a/δ)+1. ω ⊂ Σ a union of grid cells, b = ∫_ω|f^|² ≤ ½: κ|ω| ≤ log(1+b/δ)+1.
(T4) With k = ⌈C_2T⌉, 𝖬 = C(log T)^4: N(l) ≤ 𝖬|Σ_{k/l}|/T and N_Σ(l) ≤ 𝖬|S_{k/l}| for all l > 0.
(Count) There are absolute c, η ∈ (0,1/100) with the following property. Put k_1 = T(log T)^{10}. Let (log T)^{20}h ≤ D ≤ hT^{1/2}, Σ′ ⊂ Σ a finite union of intervals, g ∈ L²(S), Λ_0 = ∫_{ℝ∖Σ′}|g^|²+e^{−2C_0T}‖g‖². For an h-cluster K let V be the cell of a fixed grid of length D that contains the centre of K, and n_K := |(S∩3V)_h|/h. There are numbers Λ_K ≥ 0 with ΣΛ_K ≤ T²Λ_0 such that for all K with hull ≤ hn_K^η, except some whose number in each V is ≤ Cn_K^{1−η/2}, and for every union Z of cells of the grid of length k_1/h in ξ
 log(∫_K|g|²/Λ_K) ≤ C|S∩K|{|Z|+|Σ′_{k_1/D}∖Z|·n_K^{1−c}}+C(log T)².
The exceptional clusters depend only on S, h, D. The same with S and Σ exchanged (g ∈ L²(Σ), h-clusters of Σ, and so on).

**Block lemma.** There are an absolute y_0 ∈ (0,½) and for every θ_0 ∈ (0,y_0/256] a number T_0 = T_0(θ_0,κ) such that for every maximizer with T ≥ T_0 and every h > 0 with n_S(h) ≥ T^{−θ_0}N(h) there is h′ ∈ [hT^{y_0},hT] with N(h′) ≥ n_S(h)(h/h′)^{1/16}. The same with S and Σ exchanged.

**Task.** Prove the block lemma (also with a smaller y_0, or with θ_0 only below some absolute number), or show that it is false or needs a further hypothesis.

Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction, level 1, file O2 (reflection theorem with a weight)

Continuation of file R (n131_R_blind_statements.md). R4 and R5 may be used in the form in which you have proved them.

Setting: S, Σ, T, T′ finite unions of disjoint bounded closed intervals; PW_{tΣ} = {F ∈ L²(ℝ) : F^ = 0 off tΣ}; δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}; A(S,Σ) = limsup_{t→∞}(1/2πt)log(1/δ(S,tΣ)). u_S = Martin function: harmonic in ℂ∖(ℝ∖S), 0 on ℝ∖S, |Im z|+O(1) at ∞; m(S) = max u_S ≤ |S|/2; d(T) = 1−2m(T) for |T| = 1. A_x(S,Σ) ≤ B means: for every ε there is C with |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖S}|F|² for all t ≥ 1, F ∈ PW_{tΣ}. E_x φ(X_τ) = bounded harmonic extension of φ into ℂ∖(ℝ∖G) (exit from G).

**S4 (Theorem Rw).** N components Σ_j of Σ, F = ΣF_j, 𝐅 = (F_1,…,F_N). ℓ ≥ 0 a step function on ℝ∖S with bounded support, ‖F‖_s² = ∫_{ℝ∖S_s}|F|²e^{−2πtℓ_s}, S_s = S+[−s,s], ℓ_s(x) = max_{|x′−x|≤s}ℓ(x′), p_{s,x}(v) = sup{|Σv_jF_j(x)| : ‖F‖_s ≤ 1}. If (2c−S)∩(−∞,c) ⊂ S and ℓ(2c−x) ≤ ℓ(x) for x < c, x ∉ S, then for every sequence t → ∞ there are a subsequence and s(t) ∈ [s_0,2s_0] with p_{s,2c−x}(v) ≤ e^{o(t)}p_{s,x}(v) for x ≤ c, v ∈ ℂ^N.

**S5 (Theorem W, Corollaries).** Let [a,b] be a component of S, l = b−a, e_R, e_L the reaches of S beyond b, a, g_R, g_L the distances from [a,b] to the next components. Assume e_R+½e_L ≤ ½l, e_L+½e_R ≤ ½l, 3e_R ≤ l+2g_R if e_R > 0, 3e_L ≤ l+2g_L if e_L > 0. If ℓ(x) = L(dist(x,[a,b])), L nonincreasing, and ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1, F ∈ PW_{tΣ}, then sup_S|F| ≤ exp(πt(max_{[a,b]}[|Σ|u_S(x)+E_xℓ(X_τ)]+o(1))), exit from S. In particular (ℓ = 0) A(S,Σ) ≤ |Σ|m(S) for every Σ. If T = T_0∪K, T_0 (consecutive components) satisfies these conditions, β_i ≤ ½ are universal bounds for the components of K, and L ≥ β_i at all distances ≤ the largest distance of K_i from [a,b] (L = max β_i up to the reach of T_0), then max_{[a,b]}[u_{T_0}(x)+E_xL(dist(X_τ,[a,b]))] ≤ ½ (exit from [a,b]) implies that T is good.

(Universal bound β_i for the component K_i of T: A_y(T,T′) ≤ β_i for all y ∈ K_i and all finite unions T′ with |T′| = 1. T is good if A(T,T′) ≤ ½ for all these T′.)

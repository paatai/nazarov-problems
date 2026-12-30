Curated by Paata Ivanisvili

# Blind statements, N132, constructor A (folder 5)

**Setting.** 𝕋 = ℝ/ℤ with Haar probability measure μ, e_k(x) = e^{2πikx}, ‖·‖ = norm of L²(𝕋). For Λ ⊂ ℤ let L²_Λ = {f ∈ L²(𝕋) : f̂(k) = 0 for k ∉ Λ}, R(Λ) = sup_{r≠0}#{(λ,λ') ∈ Λ² : λ−λ' = r}, 𝒵_R = {Λ ⊂ ℤ : R(Λ) ≤ R}.
C(E,Λ) is the least C with ‖f‖² ≤ C∫_E|f|²dμ for all f ∈ L²_Λ.
A non-empty family 𝓜 of subsets of ℤ is called *uniform* if for every m ∈ (0,1] the number c_𝓜(m) = inf{∫_E|f|²dμ : Γ ∈ 𝓜, f ∈ L²_Γ, ‖f‖ = 1, E measurable, μ(E) ≥ m} is positive.

**S1.** Let 𝓜 be uniform and J, T ∈ ℕ. Let 𝓛(𝓜,J,T) be the family of all Λ ⊂ ℤ that are disjoint unions Λ = Λ^{(1)} ∪ … ∪ Λ^{(J)} (empty sets allowed) such that for every j ≤ J there is Γ_j ∈ 𝓜 which contains 0 and all k ≠ 0 that have, for some i ≤ j, more than T representations k = λ'−λ with λ' ∈ Λ^{(j)}, λ ∈ Λ^{(i)}. Then 𝓛(𝓜,J,T) is uniform.

**S2.** 𝒵_R is uniform for every R ∈ ℕ.

**S3.** Let Λ_1, Λ_2 ∈ 𝒵_R, M(k) = #{(a,b) ∈ Λ_1×Λ_2 : a−b = k}, T ≥ 1, 𝒦_T = {k ≠ 0 : M(k) > T}, R(𝒦_T) ≤ R'. Then C(E,Λ_1∪Λ_2) ≤ Φ(μ(E)) for all measurable E with μ(E) > 0, where Φ < ∞ depends only on R, T, R'. The same holds (with Φ depending on R, T, 𝓜) if {0} ∪ 𝒦_T is contained in a member of a uniform family 𝓜.

**S4.** Let r_v (v ∈ V) be distinct non-zero integers such that r_a+r_b+r_c+r_d = r_{a'}+r_{b'}+r_{c'}+r_{d'} only if the two index quadruples agree up to order (repetitions allowed). Let 𝒢 = (V,ℰ) be a finite or infinite simple graph without 4-cycles, Λ_1 = {r_u+r_v : uv ∈ ℰ}, Λ_2 = {r_v : v ∈ V}. Then C(E,Λ_1∪Λ_2) ≤ Φ(μ(E)) for all E with μ(E) > 0, with one absolute function Φ < ∞ on (0,1].

**S5.** For T ≥ 1 let ∂_TΛ = {0} ∪ {r ≠ 0 : r has more than T representations λ−λ', λ,λ' ∈ Λ}. If ∂_{T_s}⋯∂_{T_1}Λ = {0}, then C(E,Λ) ≤ Φ(μ(E)) for all E with μ(E) > 0, where Φ < ∞ depends only on T_1,…,T_s.

**S6.** Let Λ_1^{(n)}, Λ_2^{(n)} ∈ 𝒵_R, μ(E_n) ≥ m > 0 and C(E_n,Λ_1^{(n)}∪Λ_2^{(n)}) → ∞. Then for every T ≥ 1 the sets 𝒦_T^{(n)} (defined as in S3) satisfy R(𝒦_T^{(n)}) → ∞.

**S7 (addendum).** Let 𝓜 be uniform and K ∈ ℕ. Let 𝓒(𝓜,K) be the family of all Λ ⊂ ℤ that are disjoint unions of (finitely or infinitely many) sets C_α such that every C_α is contained in a translate of a member of 𝓜, and every r ≠ 0 has at most K representations r = λ−λ' with λ, λ' in two different sets C_α. Then 𝓒(𝓜,K) is uniform.

**S8 (addendum).** If 𝓜 is uniform and n ∈ ℕ, then {Λ∪F : Λ ∈ 𝓜, F ⊂ ℤ, #F ≤ n} is uniform.

**S9 (second addendum; the strongest claim).** Let J, R, T, d ∈ ℕ and let Λ = Λ^{(1)}∪…∪Λ^{(J)} ⊂ ℤ be a disjoint union with R(Λ^{(j)}) ≤ R for all j. A mixed pair is a set {λ,λ'} with λ ∈ Λ^{(i)}, λ' ∈ Λ^{(j)}, i ≠ j. Suppose that there is a set 𝒫 of mixed pairs such that
(a) every finite set A ⊂ Λ contains at most d·#A pairs from 𝒫;
(b) for all i ≠ j and all r ∈ ℤ there are at most T pairs (λ,λ') ∈ Λ^{(i)}×Λ^{(j)} with λ−λ' = r and {λ,λ'} ∉ 𝒫.
Then C(E,Λ) ≤ Φ(μ(E)) for all measurable E with μ(E) > 0, where Φ < ∞ depends only on J, R, T, d.

**S10.** Let Λ_1, Λ_2 ∈ 𝒵_R and M(k) = #{(a,b) ∈ Λ_1×Λ_2 : a−b = k}. If every a ∈ Λ_1 has at most d partners b ∈ Λ_2 with M(a−b) > T, then C(E,Λ_1∪Λ_2) ≤ Φ(μ(E)) for all E with μ(E) > 0, where Φ depends only on R, T, d.

**S11.** Let J, R ∈ ℕ. For every m ∈ (0,1) there is η_0 > 0, and for every L ∈ ℕ there is N_0, such that: if Λ ⊂ ℤ is finite and a union of J disjoint sets from 𝒵_R, γ_1,…,γ_N ∈ L²_Λ are orthonormal, N ≥ N_0, μ(E) ≥ m, ϱ = N^{-1}Σ_l|γ_l|², ∫_Eϱ dμ ≤ η_0, then Σ_{r∉S∪{0}}|ϱ̂(r)|² ≥ η_0² for every S ⊂ ℤ∖{0} with #S ≤ L.

**S12 (third addendum; contains S9).** Let 𝓜 be a uniform family, J, R, T, d ∈ ℕ. Let 𝓛_* be the family of all disjoint unions Λ = Λ^{(1)}∪…∪Λ^{(J)} ⊂ ℤ with R(Λ^{(j)}) ≤ R for which there are a set 𝒫 of mixed pairs satisfying (a) of S9 and a set Γ ∈ 𝓜 such that for all i ≠ j and all r ∉ Γ there are at most T pairs (λ,λ') ∈ Λ^{(i)}×Λ^{(j)} with λ−λ' = r and {λ,λ'} ∉ 𝒫. Then 𝓛_* is uniform. For J = 2 it is enough to require the last condition for (i,j) = (1,2).

**S13 (fourth addendum).** Let Λ_1, Λ_2 ⊂ ℤ be disjoint with R(Λ_j) ≤ R, M(k) = #{(a,b) ∈ Λ_1×Λ_2 : a−b = k}, T ∈ ℕ, and let G be the graph on Λ_1∪Λ_2 whose edges are the pairs {a,b}, (a,b) ∈ Λ_1×Λ_2, with M(a−b) > T. If the vertex set of every connected component of G is contained in a translate of a member of a uniform family 𝓜, then C(E,Λ_1∪Λ_2) ≤ Φ(μ(E)) for all measurable E with μ(E) > 0, where Φ < ∞ depends only on R, T, 𝓜.

**S14 (fourth addendum).** Let Λ_1 = ⊔_{c∈I}A_c and Λ_2 = ⊔_{c∈I}B_c (I arbitrary) be disjoint sets with R(Λ_j) ≤ R such that (i) M(a−b) ≤ T for a ∈ A_c, b ∈ B_{c'}, c ≠ c', and (ii) every k has at most T' representations k = a−b with a ∈ A_c, b ∈ B_c, for every c. Then C(E,Λ_1∪Λ_2) ≤ Φ(μ(E)) for all E with μ(E) > 0, where Φ < ∞ depends only on R, T, T'.

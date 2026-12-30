Curated by Paata Ivanisvili

# N132, constructor A (folder 5): popular differences — a transfer theorem for all sets E of positive measure

Status (30 December, one author, not yet checked by others): complete proofs of all claims in Sections 1, 5, 6, 7 and 8. **The strongest results are Theorem 9 / Corollary 10 (Section 6) and Theorem 13 (Section 7)**; they need only Lemmas 1 and 2 and Corollary 2. The full question (all pairs, μ(E) ≤ ½) is NOT solved here.

## 0. Notation
𝕋 = ℝ/ℤ, μ = Haar probability measure, e_k(x) = e^{2πikx}, ‖·‖ = norm of L²(𝕋). For Λ ⊂ ℤ: L²_Λ = {f ∈ L²(𝕋) : f̂(k) = 0 for k ∉ Λ}, P_Λ = orthogonal projection onto L²_Λ,
R(Λ) = sup_{r≠0}#{(λ,λ') ∈ Λ² : λ−λ' = r}, 𝒵_R = {Λ : R(Λ) ≤ R}. Condition (3.1) is R(Λ) < ∞.
**Definition.** A non-empty family 𝓜 of subsets of ℤ is *uniform* if for every m ∈ (0,1]
 c_𝓜(m) := inf{∫_E|f|²dμ : Γ ∈ 𝓜, f ∈ L²_Γ, ‖f‖ = 1, E measurable, μ(E) ≥ m} > 0.
So "𝓜 uniform" means C(E,Γ) ≤ 1/c_𝓜(μ(E)) for all Γ ∈ 𝓜 and all E of positive measure. The family {{0}} is uniform with c(m) = m. Subsets of members may always be added to 𝓜.

## 1. Claims
**Theorem 1 (transfer).** Let 𝓜 be uniform and J, T ∈ ℕ. Let 𝓛(𝓜,J,T) be the family of all Λ ⊂ ℤ that are disjoint unions Λ = Λ^{(1)} ∪ … ∪ Λ^{(J)} (empty sets allowed) with the following property:
for every j ≤ J there is Γ_j ∈ 𝓜 that contains 0 and all k ≠ 0 which, for some i ≤ j, have more than T representations k = λ'−λ, λ' ∈ Λ^{(j)}, λ ∈ Λ^{(i)}.
Then 𝓛(𝓜,J,T) is uniform.

**Corollary 2 (one spectrum; Nazarov's theorem).** 𝒵_R is uniform for every R.

**Corollary 3 (two spectra).** Let Λ_1, Λ_2 ∈ 𝒵_R, M(k) = #{(a,b) ∈ Λ_1×Λ_2 : a−b = k}, T ≥ 1 and 𝒦_T = {k ≠ 0 : M(k) > T}. If R(𝒦_T) ≤ R', then C(E,Λ_1∪Λ_2) ≤ Φ(μ(E)) for ALL measurable E with μ(E) > 0, where Φ depends only on R, T, R'.
More generally it is enough that {0} ∪ 𝒦_T is contained in a member of a given uniform family. There is no condition on the size of M(k), on the signs of the k ∈ 𝒦_T, or on the number of dyadic intervals which they meet.

**Corollary 4 (graphs without 4-cycles on arbitrary B_4-sets).** Let r_v, v ∈ V, be distinct non-zero integers such that r_a+r_b+r_c+r_d = r_{a'}+r_{b'}+r_{c'}+r_{d'} only if the two index quadruples agree up to order (repetitions allowed). Let 𝒢 = (V,ℰ) be a finite or infinite simple graph without 4-cycles,
Λ_1 = {r_u+r_v : uv ∈ ℰ}, Λ_2 = {r_v : v ∈ V}. Then C(E,Λ_1∪Λ_2) ≤ Φ(μ(E)) with one absolute function Φ, for all E with μ(E) > 0. No growth condition on (r_v), no condition on signs.

**Corollary 5 (iteration).** For T ≥ 1 let ∂_TΛ = {0} ∪ {r ≠ 0 : r has more than T representations λ−λ', λ,λ' ∈ Λ}. If ∂_{T_s}⋯∂_{T_1}Λ = {0}, then C(E,Λ) ≤ Φ_{T_1,…,T_s}(μ(E)) for all E with μ(E) > 0.

**Corollary 6 (what a counterexample needs).** Let Λ_1^{(n)}, Λ_2^{(n)} ∈ 𝒵_R, μ(E_n) ≥ m > 0 and C(E_n,Λ_1^{(n)}∪Λ_2^{(n)}) → ∞. Then for every T: R(𝒦_T^{(n)}) → ∞; and for no uniform family 𝓜 are there infinitely many n such that {0}∪𝒦_T^{(n)} is contained in a member of 𝓜.

New compared with the sheet: Theorem 1 and Corollaries 3–6. Corollary 4 is an analogue of the first statement of item (xv), with B_4-sets instead of numbers that grow by factors ≥ 3 (neither hypothesis implies the other; Theorem 9 below contains both). Corollary 2 is Nazarov's theorem (here with a short proof).

## 2. From many functions to one function
**Lemma 1.** Let 𝓛 be a non-empty family of subsets of ℤ. Suppose that for every m ∈ (0,1) there are N = N(m) ∈ ℕ and ε = ε(m) > 0 with
(2.1) N^{-1}Σ_{l≤N}∫_E|γ_l|²dμ > ε for all Λ ∈ 𝓛, all E with μ(E) ≥ m and all orthonormal γ_1,…,γ_N ∈ L²_Λ.
Then 𝓛 is uniform.

*Proof.* For m ∈ (0,1) let d(m) be the largest integer d ≥ 0 such that for every ε' > 0 there are Λ ∈ 𝓛, E with μ(E) ≥ m and a d-dimensional subspace V ⊂ L²_Λ with ∫_E|v|² ≤ ε'‖v‖² for all v ∈ V. By (2.1) d(m) ≤ N(m)−1 < ∞. The function d is non-increasing. If d(m) = 0, then c_𝓛(m) > 0. As c_𝓛(1) = 1, we have to show d ≡ 0 on (0,1).

*Step 1: d(m) = 0 for m near 1.* Otherwise there are Λ_n ∈ 𝓛, f_n ∈ L²_{Λ_n}, ‖f_n‖ = 1, and E_n with σ_n := μ(F_n) → 0, F_n = 𝕋∖E_n, and ∫_{E_n}|f_n|² ≤ 1/n. Let N = N(½) and ψ_n(s) = ∫_{F_n−s}|f_n|²dμ, where F−s = {x : x+s ∈ F}. By Fubini ∫ψ_n(s)ds = σ_n, so μ{ψ_n > σ_n^{1/2}} ≤ σ_n^{1/2}.
If N²σ_n^{1/2} < 1, there are t_1,…,t_N ∈ 𝕋 with ψ_n(t_i−t_j) ≤ σ_n^{1/2} for all i ≠ j (take independent uniformly distributed t_i). Put f_{n,j}(x) = f_n(x+t_j) ∈ L²_{Λ_n}. Then ∫_{E_n−t_j}|f_{n,j}|² = ∫_{E_n}|f_n|² ≤ 1/n, and for i ≠ j, splitting 𝕋 = (E_n−t_i) ∪ (F_n−t_i),
 |⟨f_{n,i},f_{n,j}⟩| ≤ n^{-1/2} + (∫_{F_n−t_i}|f_n(x+t_j)|²dx)^{1/2} = n^{-1/2} + ψ_n(t_i−t_j)^{1/2} ≤ n^{-1/2}+σ_n^{1/4} → 0.
So the Gram matrix of f_{n,1},…,f_{n,N} tends to the unit matrix. Orthonormalization gives, for large n, orthonormal γ_1,…,γ_N ∈ L²_{Λ_n} with Σ_l∫_{E*}|γ_l|² ≤ 2N/n on E* = ∩_j(E_n−t_j), μ(E*) ≥ 1−Nσ_n ≥ ½. This contradicts (2.1) with m = ½.

*Step 2.* Suppose d ≢ 0 on (0,1) and put b = sup{m ∈ (0,1) : d(m) ≥ 1}. By Step 1, 0 < b < 1. So d = 0 on (b,1) and d ≥ 1 on (0,b); since d is integer valued and monotone, there is a ∈ (0,b) with d ≡ d_0 ≥ 1 on (a,b). Let c = (a+b)/2 and δ = min{(b−a)/4,(b−b²)/2} > 0.
Choose m_n ↑ b, m_n ∈ (a,b), Λ_n ∈ 𝓛, E_n with μ(E_n) ≥ m_n and V_n ⊂ L²_{Λ_n}, dim V_n = d_0, ∫_{E_n}|v|² ≤ n^{-1}‖v‖² on V_n. Then μ(E_n) → b, because μ(E_n) ≥ b+κ for infinitely many n and some κ > 0 (b+κ < 1) would give d(b+κ) ≥ 1.
*Shift.* The function t ↦ μ(E_n∩(E_n−t)) is continuous on the connected group 𝕋, equals μ(E_n) at t = 0 and has mean μ(E_n)². For large n, δ < μ(E_n)−μ(E_n)². So there is t_n with μ(E_n') = μ(E_n)−δ, E_n' := E_n∩(E_n−t_n); for large n, μ(E_n') ≥ c. Let V_n' = {v(·+t_n) : v ∈ V_n} ⊂ L²_{Λ_n}; then ∫_{E_n−t_n}|w|² ≤ n^{-1}‖w‖² on V_n'.
*V_n' is close to V_n.* Let κ_n = max{dist(w,V_n) : w ∈ V_n', ‖w‖ = 1}. If κ_n ≥ κ > 0 for infinitely many n, take w_n ∈ V_n', ‖w_n‖ = 1, dist(w_n,V_n) ≥ κ. For u = v+zw_n, v ∈ V_n, z ∈ ℂ: |z|κ ≤ ‖u‖ and ‖v‖ ≤ (1+1/κ)‖u‖, so (∫_{E_n'}|u|²)^{1/2} ≤ n^{-1/2}(‖v‖+|z|) ≤ n^{-1/2}(1+2/κ)‖u‖. Hence d(c) ≥ d_0+1 with c ∈ (a,b), a contradiction. So κ_n → 0.
*Gain.* For large n, κ_n < 1, and the orthogonal projection onto V_n maps V_n' injectively, hence onto V_n (equal dimensions), with ‖Pr w‖ ≥ (1−κ_n)‖w‖. So every v ∈ V_n, ‖v‖ = 1, is Pr w with w ∈ V_n', ‖w‖ ≤ 1/(1−κ_n), ‖v−w‖ ≤ κ_n/(1−κ_n), and (∫_{E_n−t_n}|v|²)^{1/2} ≤ (κ_n+n^{-1/2})/(1−κ_n) → 0, uniformly in v. Thus V_n is uniformly small on E_n∪(E_n−t_n), whose measure is μ(E_n)+δ ≥ b+δ/2 for large n. So d(b+δ/2) ≥ d_0 ≥ 1 with b < b+δ/2 < 1: contradiction. ∎

*Credit.* The scheme of Lemma 1 (only boundedly many bad directions, then enlargement of E by a shift) is that of Nazarov's proof of [N93, Theorem 3.6]; here it is used in a non-quantitative form.

*Remark 1.* If 𝓛 contains with Λ all finite subsets of Λ, it is enough to prove (2.1) for finite Λ (then it holds with ε(m)/2 in general): replace γ_l by P_{Λ'}γ_l, Λ' ⊂ Λ finite and large, and orthonormalize; the Gram matrix tends to the unit matrix as Λ' ↑ Λ.

## 3. Proof of Theorem 1
**Lemma 2.** Let 𝓜 be uniform, Γ ∈ 𝓜, A ∈ L²_Γ, 0 < m ≤ 1, μ(E) ≥ m and ∫_E|A|dμ ≤ σ. Then ‖A‖ ≤ (2σ/m)·c_𝓜(m/2)^{-1/2}.
*Proof.* We may assume σ > 0. Let E' = {x ∈ E : |A(x)| ≤ 2σ/m}. By Chebyshev's inequality μ(E∖E') ≤ m/2, so μ(E') ≥ m/2 and c_𝓜(m/2)‖A‖² ≤ ∫_{E'}|A|² ≤ 4σ²/m². ∎

The family 𝓛 = 𝓛(𝓜,J,T) is closed under passing to subsets (restrict the sets Λ^{(i)}; numbers of representations do not increase). By Lemma 1 and Remark 1 it is enough to prove (2.1) for finite Λ ∈ 𝓛. Fix m ∈ (0,1), a finite Λ ∈ 𝓛 with sets Λ^{(j)}, Γ_j as in Theorem 1, E with μ(E) ≥ m, and orthonormal γ_1,…,γ_N ∈ L²_Λ. Put
 ε = N^{-1}Σ_l∫_E|γ_l|²dμ, ρ(λ,λ') = N^{-1}Σ_lγ̂_l(λ)·conj γ̂_l(λ').
The matrix ρ is N^{-1} times (the transpose of) an orthogonal projection of rank N, so Σ_{λ,λ'}|ρ(λ,λ')|² = 1/N. Let P_j = P_{Λ^{(j)}}, S_j = P_1+…+P_j, p_j = N^{-1}Σ_l‖P_jγ_l‖²; so p_1+…+p_J = 1. Consider the trigonometric polynomials
 H_j = N^{-1}Σ_l P_jγ_l·conj(S_jγ_l), Ĥ_j(k) = Σ_{i≤j} Σ_{λ'∈Λ^{(j)}, λ∈Λ^{(i)}, λ'−λ=k} ρ(λ',λ).
The sets Λ^{(i)} are disjoint, so Ĥ_j(0) = p_j. Write H_j = A_j+B_j, where A_j contains the frequencies k ∈ Γ_j and B_j the others. If k ∉ Γ_j, then the sum for Ĥ_j(k) has at most jT terms, so |Ĥ_j(k)|² ≤ jT·Σ|ρ(λ',λ)|² over these terms; summation over k gives
(3.a) ‖B_j‖² ≤ JT/N. Moreover A_j ∈ L²_{Γ_j} and Â_j(0) = p_j because 0 ∈ Γ_j.
*Smallness on E.* Since γ_l = S_Jγ_l, S_jγ_l = γ_l−Σ_{i>j}P_iγ_l. By the triangle inequality in L²(E;ℂ^N) and Cauchy–Schwarz
 ∫_E|H_j|dμ ≤ p_j^{1/2}·(N^{-1}Σ_l∫_E|S_jγ_l|²)^{1/2} ≤ ε^{1/2}+Σ_{i>j}p_i^{1/2}.
With s := ε^{1/2}+(JT/N)^{1/2} and (3.a): ∫_E|A_j|dμ ≤ s+Σ_{i>j}p_i^{1/2}. By Lemma 2, with K := (2/m)c_𝓜(m/2)^{-1/2},
(3.b) p_j = |Â_j(0)| ≤ ‖A_j‖ ≤ K(s+Σ_{i>j}p_i^{1/2}), j = J, J−1, …, 1.
Define ω_J(s) = Ks and ω_j(s) = K(s+Σ_{i>j}ω_i(s)^{1/2}). Then p_j ≤ ω_j(s), and ω_j(s) → 0 as s → 0; the functions ω_j depend only on K and J. Choose s_* = s_*(K,J) > 0 with Σ_jω_j(s_*) < 1. Since Σp_j = 1, s > s_*. So if N = N(m) is so large that (JT/N)^{1/2} ≤ s_*/2, then ε > s_*²/4 =: ε(m).
This is (2.1). N(m) and ε(m) depend only on J, T, m, c_𝓜(m/2). By Lemma 1 𝓛 is uniform. ∎

*Remark 2 (dependence of the bound).* For a function c > 0 on (0,1] let 𝓜_c be the family of all Γ with ∫_E|f|² ≥ c(μ(E))‖f‖² (f ∈ L²_Γ, all E). For a uniform family 𝓜 all its members lie in 𝓜_c with c = c_𝓜, and 𝓜_c is uniform with c_{𝓜_c}(m) ≥ inf_{m'≥m}c(m') = c_𝓜(m). So c_𝓛 has a positive lower bound that depends only on J, T and the function c_𝓜.

## 4. Proofs of the corollaries
**Corollary 2.** Take J = 1, T = R, 𝓜 = {{0}}, c_𝓜(m) = m. If R(Λ) ≤ R, no k ≠ 0 has more than R representations, and Γ_1 = {0} works. ∎

**Corollary 3.** Replacing Λ_2 by Λ_2∖Λ_1 we may assume Λ_1∩Λ_2 = ∅ (the numbers M(k) do not increase, and subsets of 𝒦_T keep R ≤ R'). Let T' = max(T,R), Λ^{(1)} = Λ_2, Λ^{(2)} = Λ_1, J = 2. For i = j the numbers of representations are ≤ R ≤ T'. For i = 1, j = 2 the number of representations k = λ'−λ, λ' ∈ Λ_1, λ ∈ Λ_2, is M(k), so all exceptional k lie in 𝒦_T. Hence Γ_1 = {0} and Γ_2 = {0}∪𝒦_T can be used, if these sets lie in one uniform family. If R(𝒦_T) ≤ R', then R({0}∪𝒦_T) ≤ R'+2, because 0 takes part in at most the two representations r = r−0 = 0−(−r). By Corollary 2 the family 𝒵_{R'+2} is uniform. ∎
In the general form (𝒦_T ∪ {0} contained in a member of a uniform family 𝓜) use 𝓜 ∪ {{0}}.

**Corollary 4.** *R(Λ_1) ≤ 1.* Let e = ab, f = cd, e' = a'b', f' = c'd' be edges with (r_a+r_b)−(r_c+r_d) = (r_{a'}+r_{b'})−(r_{c'}+r_{d'}) ≠ 0. By hypothesis {a,b,c',d'} = {a',b',c,d} as multisets. If e∩f = ∅, then a,b ∈ e', so e = e' and then f = f'. By symmetry the same holds if e'∩f' = ∅. Otherwise write e = ab, f = cb, e' = a'b', f' = c'b' with a ≠ c, a' ≠ c'; then r_a−r_c = r_{a'}−r_{c'}, so {a,c'} = {a',c} (add two equal terms on both sides and use the hypothesis), and a = a', c = c'. Both b and b' are common neighbours of a and c; as 𝒢 has no 4-cycle, b = b'.
*R(Λ_2) ≤ 1*, because r_a−r_b = r_c−r_d ≠ 0 gives {a,d} = {b,c}, so a = c, b = d.
*Large multiplicities.* Let k = (r_a+r_b)−r_v = (r_{a'}+r_{b'})−r_{v'}, ab, a'b' ∈ ℰ. Then {a,b,v'} = {a',b',v}. If v ∉ {a,b}, then a,b ∈ {a',b'}, so {a,b} = {a',b'} and v = v'. So M(k) ≤ 1 unless k = (r_a+r_b)−r_a = r_b for an edge ab; that is, 𝒦_1 ⊂ {r_v : v ∈ V}, and R(𝒦_1) ≤ 1. Corollary 3 with R = T = R' = 1 applies. ∎

**Corollary 5.** Let Λ_0 = Λ, Λ_i = ∂_{T_i}Λ_{i−1}; so Λ_s = {0}. Put 𝓜_s = {{0}} and 𝓜_{i−1} = 𝓛(𝓜_i,1,T_i), i = s,…,1. By Theorem 1 all 𝓜_i are uniform. Λ_s ∈ 𝓜_s, and if Λ_i ∈ 𝓜_i, then Λ_{i−1} ∈ 𝓜_{i−1} with Γ_1 = Λ_i = ∂_{T_i}Λ_{i−1}. So Λ ∈ 𝓜_0. ∎

**Corollary 6.** Both statements are the contraposition of Corollary 3, applied to infinitely many n. ∎

## 5. Addendum (30 December, 00:17 PT): clusters. Sections 0–4 are unchanged.
**Theorem 7 (clusters).** Let 𝓜 be a uniform family and K ∈ ℕ. Let 𝓒(𝓜,K) be the family of all Λ ⊂ ℤ that are disjoint unions Λ = ⊔_{α∈I}C_α, I an arbitrary index set, such that
(a) every C_α is contained in a translate s_α+Γ_α with Γ_α ∈ 𝓜, s_α ∈ ℤ;
(b) every r ≠ 0 has at most K representations r = λ−λ' with λ, λ' ∈ Λ in two different sets C_α.
Then 𝓒(𝓜,K) is uniform.

*Proof.* 𝓒(𝓜,K) is closed under passing to subsets. By Lemma 1 and Remark 1 it is enough to prove (2.1) for finite Λ. Let m ∈ (0,1), μ(E) ≥ m, γ_1,…,γ_N ∈ L²_Λ orthonormal, ρ as in Section 3, P_α = P_{C_α}. Then
 N^{-1}Σ_l|γ_l|² = D+W, D = N^{-1}Σ_lΣ_α|P_αγ_l|², Ŵ(r) = Σρ(λ,λ') over all pairs with λ−λ' = r and λ, λ' in different sets C_α.
Ŵ(0) = 0, because the sets are disjoint. For r ≠ 0, |Ŵ(r)|² ≤ KΣ|ρ(λ,λ')|² over these pairs; hence ‖W‖² ≤ KΣ|ρ|² = K/N. The function e_{−s_α}P_αγ_l lies in L²_{Γ_α} and has the same modulus as P_αγ_l, so ∫_E|P_αγ_l|² ≥ c_𝓜(m)‖P_αγ_l‖². Since Σ_α‖P_αγ_l‖² = 1,
 N^{-1}Σ_l∫_E|γ_l|²dμ ≥ ∫_ED dμ−‖W‖ ≥ c_𝓜(m)−(K/N)^{1/2} ≥ c_𝓜(m)/2 if N ≥ 4K/c_𝓜(m)².
This is (2.1) with ε(m) = c_𝓜(m)/3. ∎

**Corollary 8.** (a) *(Translates, item (ii) of the sheet.)* If Γ ∈ 𝒵_R and Λ ⊂ ⋃_{j≤J}(Γ+s_j), then C(E,Λ) ≤ F_{R,J}(μ(E)).
(b) *(Anchored unions, item (iii).)* Let Λ_1, Λ_2 ∈ 𝒵_R be disjoint, φ : Λ_2 → Λ_1 and #{(λ,λ') ∈ Λ_1×Λ_2 : λ−λ' = r, φ(λ') ≠ λ} ≤ K_0 for all r. Then C(E,Λ_1∪Λ_2) ≤ G_{R,K_0}(μ(E)).
(c) *(Adding points.)* If 𝓜 is uniform and n ∈ ℕ, then {Λ∪F : Λ ∈ 𝓜, F ⊂ ℤ, #F ≤ n} is uniform.
(d) *(Many copies.)* If 𝓜 is uniform, Λ_α ∈ 𝓜, and the translates h_α+Λ_α (α ∈ I, I infinite allowed) are disjoint and satisfy (b) of Theorem 7 with a constant K, then their union is uniform with constants depending on 𝓜 and K only. This applies to all sets from Corollaries 3–5.
*Proof.* (a) For λ ∈ Λ choose j(λ) with γ(λ) := λ−s_{j(λ)} ∈ Γ and let C_γ = {λ : γ(λ) = γ}. C_γ has at most J elements, so R(C_γ) ≤ J², and 𝒵_{J²} is uniform by Corollary 2. If λ−λ' = r with γ(λ) ≠ γ(λ'), j(λ) = i, j(λ') = j, then γ(λ)−γ(λ') = r−s_i+s_j ≠ 0 has at most R representations in Γ. So K = J²R works.
(b) Let C_λ = {λ}∪φ^{-1}(λ), λ ∈ Λ_1. Then R(C_λ) ≤ R+2. Pairs in different clusters with both elements in Λ_1, or both in Λ_2, give at most R+R representations of r; mixed pairs give at most 2K_0. So K = 2R+2K_0.
(c) Clusters Λ∖F and {f}, f ∈ F; at most 2n+n² representations by different clusters; use 𝓜∪{{0}}. (d) is Theorem 7. ∎

*Comment.* (a) and (b) are known (sheet), with Turán's lemma for the clusters; here they follow from Corollary 2 alone. New: clusters may be arbitrary members of a uniform family, for example sets from Theorem 1, for which R = ∞ is possible. Theorems 1 and 7 can be iterated in any order.

## 6. Second addendum (30 December, 00:20 PT): few special pairs. Sections 0–5 are unchanged.
Notation for this section: Λ = Λ^{(1)}∪…∪Λ^{(J)} is a disjoint union, Λ^{(j)} ∈ 𝒵_R. A *mixed pair* is a set {λ,λ'} with λ ∈ Λ^{(i)}, λ' ∈ Λ^{(j)}, i ≠ j.

**Theorem 9 (few special pairs).** Let J, R, T, d ∈ ℕ. Suppose that there is a set 𝒫 of mixed pairs (the special pairs) such that
(a) every finite set A ⊂ Λ contains at most d·#A pairs from 𝒫;
(b) for all i ≠ j and all r ∈ ℤ there are at most T pairs (λ,λ') ∈ Λ^{(i)}×Λ^{(j)} with λ−λ' = r and {λ,λ'} ∉ 𝒫.
Then C(E,Λ) ≤ Φ(μ(E)) for ALL measurable E with μ(E) > 0, where Φ < ∞ depends only on J, R, T, d (the proof gives no explicit Φ).
**Corollary 10 (two spectra).** Let Λ_1, Λ_2 ∈ 𝒵_R, M as in Corollary 3. If every a ∈ Λ_1 has at most d partners b ∈ Λ_2 with M(a−b) > T, then C(E,Λ_1∪Λ_2) ≤ Φ_{R,T,d}(μ(E)) for all E with μ(E) > 0. There is no condition on the number of such partners of the points b, on the size of M, or on the set of the k with M(k) > T. By symmetry the condition may be imposed on the points of Λ_2 instead.
**Corollary 11 (what a counterexample needs).** In a counterexample as in Corollary 6, for all T and d there are, for all large n, finite sets A ⊂ Λ_1^{(n)}∪Λ_2^{(n)} which contain more than d·#A pairs (a,b) with M^{(n)}(a−b) > T.
*Known cases contained in Theorem 9.* Item (ii), Λ ⊂ ⋃_{j≤J}(Γ+s_j): 𝒫 = pairs γ+s_i, γ+s_j with the same γ; d = J, T = R. Item (iii), anchored unions: 𝒫 = {{φ(λ'),λ'}}, d = 1, T = K_0. The unions in item (x), also with growth factors ≥ 3 (first statement of (xv)), and Corollary 4: 𝒫 = {{r_u+r_v,r_v}, {r_u+r_v,r_u} : uv ∈ ℰ}, d = 2, T = 1; for growth factors ≥ 3 a sum Σk_vr_v with k_v ∈ {−1,0,1} determines the k_v, so r_u+r_v−r_w, w ∉ {u,v}, determines uv and w. For growth factors ≥ 3 also R(Λ_1), R(Λ_2) ≤ 1: a difference of two edge sums has the coefficients 1_e−1_f ∈ {−1,0,1}^V, so it determines e∖f and f∖e. If e∩f = ∅, these sets are e and f. Otherwise they are {a} and {c}, and the common vertex is a common neighbour of a and c, which is unique because 𝒢 has no 4-cycle. For r_a−r_b the claim is clear. (The second statement of (xv), several sets of numbers ±N_i±N_j, is not claimed to be contained in Theorem 9.)

The proof has two parts.
**Proposition 12 (the density is not a sum of few exponentials).** For m ∈ (0,1) let c = c_{𝒵_{J²}}(m/2) > 0 (Corollary 2) and η_0 = cm/128. For every L ∈ ℕ there is N_0 = N_0(J,R,m,L) such that: if Λ is finite, γ_1,…,γ_N ∈ L²_Λ are orthonormal, N ≥ N_0, μ(E) ≥ m, ϱ = N^{-1}Σ_l|γ_l|² and ∫_Eϱ dμ ≤ η_0, then Σ_{r∉S∪{0}}|ϱ̂(r)|² ≥ η_0² for every S ⊂ ℤ∖{0} with #S ≤ L.

*Proof.* Suppose that S violates this. We may replace S by S∪(−S), #S ≤ 2L. Let h = 1+Σ_{r∈S}ϱ̂(r)e_r. As ϱ is real, h is real; ‖ϱ−h‖ < η_0, and |h| ≤ M := 1+2L because |ϱ̂(r)| ≤ ∫ϱ = 1.
Let t = c/16 and ψ_0(s) = max(0,1−|s|/t). By Weierstrass' theorem there is a real polynomial ψ, depending only on c and M, with |ψ−ψ_0| ≤ c/64 on [−M,M]. Put φ = ψ(h)+c/64. Then ψ_0(h) ≤ φ ≤ ψ_0(h)+c/32 ≤ 2, and φ is a trigonometric polynomial with spectrum in S' = {sums of at most deg ψ elements of S}∪{0}; S' = −S', #S' ≤ L' := (2L+1)^{deg ψ}.
(1) *Upper bound.* Where ψ_0(h) > 0 we have |h| < t, so ϱ ≤ t+|ϱ−h|. Hence ∫φϱ ≤ t+η_0+c/32 = 3c/32+η_0.
(2) *φ is large on E.* ∫_E|h| ≤ ∫_Eϱ+‖ϱ−h‖ ≤ 2η_0. So E'' = {x ∈ E : |h(x)| ≤ t/2} has μ(E∖E'') ≤ 4η_0/t = 64η_0/c = m/2, that is μ(E'') ≥ m/2, and φ ≥ ψ_0(h) ≥ ½ on E''.
(3) *Clusters.* Let S^{(J)} be the set of all sums of at most J elements of S', #S^{(J)} ≤ (L'+1)^J. Remove from Λ all points of all pairs λ ≠ λ' which lie in the same Λ^{(j)} and satisfy λ−λ' ∈ S^{(J)}. These are at most q_0 := 2JR(L'+1)^J points; let Λ° be the rest. Join two points of Λ° if their difference is in S'. Then every connected component has at most J points: otherwise it contains a connected set of J+1 points; two of them lie in the same Λ^{(j)}, and they are joined by a path of at most J steps inside this set, so their difference is in S^{(J)}∖{0}, a contradiction.
Write γ_l = γ_l°+γ_l^q (frequencies in Λ°, and removed frequencies), and γ_{l,C} for the part of γ_l° in a component C. If λ, λ' lie in different components, φ̂(λ'−λ) = 0. So ∫φ|γ_l°|² = Σ_C∫φ|γ_{l,C}|² ≥ ½Σ_C∫_{E''}|γ_{l,C}|² ≥ (c/2)‖γ_l°‖², since R(C) ≤ J².
Moreover Σ_l|γ̂_l(λ)|² ≤ 1 for each λ, so N^{-1}Σ_l‖γ_l^q‖² ≤ q_0/N. With |u+v|² ≥ ½|u|²−|v|² and 0 ≤ φ ≤ 2:
 ∫φϱ = N^{-1}Σ_l∫φ|γ_l|² ≥ (c/4)(1−q_0/N)−2q_0/N ≥ c/4−3q_0/N.
(4) Together: c/4−3q_0/N ≤ 3c/32+η_0 ≤ 3c/32+c/128. For N ≥ N_0 := 96q_0/c the left side is ≥ 7c/32, a contradiction. ∎

*Proof of Theorem 9.* The family of all Λ with the property in Theorem 9 (J, R, T, d fixed) is closed under passing to subsets (restrict 𝒫). By Lemma 1 and Remark 1 it is enough to prove (2.1) for finite Λ. Fix m ∈ (0,1), E with μ(E) ≥ m, orthonormal γ_1,…,γ_N ∈ L²_Λ, ρ(λ,λ') as in Section 3, ϱ = N^{-1}Σ|γ_l|², and let η_0 = η_0(J,m) be as in Proposition 12. Put ρ_λ = ρ(λ,λ). Then
 ϱ̂(r) = Σ_{λ−λ'=r}ρ(λ,λ'), Σ_λρ_λ = 1, 0 ≤ ρ_λ ≤ 1/N, |ρ(λ,λ')|² ≤ ρ_λρ_λ', Σ|ρ(λ,λ')|² = 1/N.
We show that ∫_Eϱ > η_0 if N ≥ N(m), with N(m) depending only on J, R, T, d, m. This is (2.1).
*Orientation.* Every special pair can be assigned to one of its two points such that every point receives at most d pairs. (Hall's theorem for the bipartite graph between the pairs and d copies of every point: any set of special pairs with point set A has at most d·#A elements, by (a).)
*Splitting of ϱ̂.* For r ≠ 0 write ϱ̂(r) = u(r)+v(r)+w(r): u(r) is the sum of ρ(λ,λ') over the pairs λ−λ' = r inside one Λ^{(j)}; v(r) over the mixed pairs which are not special; w(r) over the special pairs. By Cauchy–Schwarz (at most JR, respectively, by (b), at most J²T terms)
(6.a) Σ_r|u(r)|² ≤ JR/N, Σ_r|v(r)|² ≤ J²T/N.
*Large points.* For r ≠ 0 and j ≤ J let Y_r^j = {λ' ∈ Λ : λ'+r ∈ Λ^{(j)}} and ρ(Y) = Σ_{λ∈Y}ρ_λ. If r ≠ r', then #(Y_r^j∩Y_{r'}^j) ≤ R, because λ' in the intersection gives the representation r−r' = (λ'+r)−(λ'+r') in Λ^{(j)}. Let 0 < ε_1 < 1, I = ⌈2/ε_1⌉, N ≥ I²R. Then
(6.b) for every j there are fewer than I numbers r with ρ(Y_r^j) > ε_1.
Otherwise take I of them; by Bonferroni's inequality 1 ≥ ρ(⋃Y_r^j) ≥ Iε_1−½I²·R/N ≥ 2−½, a contradiction.
Let S be the set of all r ≠ 0 with ρ(Y_r^j) > ε_1 or ρ(Y_{−r}^j) > ε_1 for some j. So #S ≤ L := 2J⌈2/ε_1⌉.
*Small points.* Let r ∉ S∪{0}. Split the special pairs λ−λ' = r according to the assigned point and to the set Λ^{(j)} that contains it. If the assigned point is λ ∈ Λ^{(j)}, then λ' ∈ Y_r^j; if it is λ' ∈ Λ^{(j)}, then λ ∈ Y_{−r}^j. For each of the 2J classes, Cauchy–Schwarz and |ρ(λ,λ')| ≤ (ρ_λρ_λ')^{1/2} give for its part of w(r) the bound (o·ε_1)^{1/2}, where o is the sum of ρ over the assigned points of the pairs in the class. Hence |w(r)|² ≤ 2J·ε_1·o(r), o(r) = sum of ρ_{assigned point} over all special pairs with λ−λ' = r. Every special pair occurs for two values ±r, and every point is assigned at most d times. So Σ_ro(r) ≤ 2dΣ_λρ_λ = 2d and
(6.c) Σ_{r∉S∪{0}}|w(r)|² ≤ 4Jdε_1.
*Conclusion.* By (6.a), (6.c): (Σ_{r∉S∪{0}}|ϱ̂(r)|²)^{1/2} ≤ (JR/N)^{1/2}+J(T/N)^{1/2}+2(Jdε_1)^{1/2}. Choose ε_1 = η_0²/(64Jd). Then the last term is η_0/4. If N is so large that N ≥ I²R, the first two terms are ≤ η_0/4 each, and N ≥ N_0(J,R,m,L), then the left side is < η_0 while #S ≤ L. By Proposition 12, ∫_Eϱ > η_0. ∎

*Proof of Corollary 10.* Replace Λ_2 by Λ_2∖Λ_1. Let 𝒫 be the set of all pairs (a,b) ∈ Λ_1×Λ_2 with M(a−b) > T. A finite set A contains at most d·#(A∩Λ_1) of them, and (b) holds because a pair outside 𝒫 has M(a−b) ≤ T. Theorem 9 with J = 2. ∎ *Corollary 11* is the contraposition of Theorem 9 with the same 𝒫. ∎

## 7. Third addendum (30 December, 00:29 PT): special pairs and a uniform set of popular differences together. Sections 0–6 are unchanged.
**Theorem 13.** Let 𝓜 be a uniform family and J, R, T, d ∈ ℕ. Let 𝓛_* be the family of all Λ ⊂ ℤ that are disjoint unions Λ = Λ^{(1)}∪…∪Λ^{(J)}, Λ^{(j)} ∈ 𝒵_R, for which there are a set 𝒫 of mixed pairs and a set Γ ∈ 𝓜 such that
(a) every finite set A ⊂ Λ contains at most d·#A pairs from 𝒫;
(b*) for all i ≠ j and all r ∉ Γ there are at most T pairs (λ,λ') ∈ Λ^{(i)}×Λ^{(j)} with λ−λ' = r and {λ,λ'} ∉ 𝒫.
Then 𝓛_* is uniform.
(𝓜 = {{0}} gives Theorem 9. Note that (b*) forces Γ to contain with k also −k, if k is exceptional.)
**Addition for two spectra.** For J = 2, Λ^{(1)} = Λ_1, Λ^{(2)} = Λ_2, it is enough that (b*) holds for (i,j) = (1,2), that is, Γ has to contain only the exceptional numbers k = a−b, a ∈ Λ_1, b ∈ Λ_2, and not −k. For 𝒫 = ∅ this is Corollary 3, even without the number 0 in the general form.
**Corollary 14 (counterexamples).** In a counterexample as in Corollary 6 the following holds for every uniform family 𝓜 and all T, d, for all large n: if 𝒫 is any set of pairs (a,b) ∈ Λ_1^{(n)}×Λ_2^{(n)} with (a), then the k which have more than T representations k = a−b by pairs outside 𝒫 are not contained in a member of 𝓜.

*Proof of Theorem 13.* 𝓛_* is closed under passing to subsets. By Lemma 1 and Remark 1 we may take Λ finite. Fix m ∈ (0,1) and let E, γ_1,…,γ_N, ρ, ρ_λ, ϱ be as in the proof of Theorem 9, ε := ∫_Eϱ dμ, η_0 = η_0(J,m) from Proposition 12. We show: there are N(m) and ε(m) > 0, depending only on J, R, T, d, m, 𝓜, such that ε > ε(m) if N ≥ N(m).
*Splitting.* Let 𝒦 be the set of all r ≠ 0 which for some i ≠ j have more than T representations as in (b*). Then 𝒦 = −𝒦 ⊂ Γ. For r ≠ 0 write ϱ̂(r) = u(r)+v(r)+w(r)+g(r): u for pairs in one Λ^{(j)}; w for special pairs; the mixed pairs that are not special give v(r) if r ∉ 𝒦 and g(r) if r ∈ 𝒦. As in (6.a), Σ|u|² ≤ JR/N and Σ|v|² ≤ J²T/N. As in Section 6, for 0 < ε_1 < 1 and N ≥ ⌈2/ε_1⌉²R there is a set S = −S ⊂ ℤ∖{0}, #S ≤ L := 2J⌈2/ε_1⌉, with Σ_{r∉S∪{0}}|w(r)|² ≤ 4Jdε_1; the same estimate with ρ(Y) ≤ 1 in place of ε_1 gives Σ_{r≠0}|w(r)|² ≤ 4Jd. Put
 h = 1+Σ_{r∈S}w(r)e_r, W = Σ_{r∈𝒦}g(r)e_r ∈ L²_Γ, ϱ = h+W+e.
Then ‖h‖ ≤ B := 1+(4Jd)^{1/2}, and ‖e‖ ≤ σ_1 := (JR/N)^{1/2}+J(T/N)^{1/2}+2(Jdε_1)^{1/2}.
*Translations that almost fix h.* For a function f let f_t(x) = f(x+t). Let q ∈ ℕ. Divide 𝕋 into at most q^L sets according to the integer parts of q·{rt}, r ∈ S, and let 𝔹 be one of them with μ(𝔹) ≥ q^{−L}. For t, t' ∈ 𝔹 and r ∈ S, |e(rt)−e(rt')| ≤ 2π/q. Hence ‖h_t−h_{t'}‖ ≤ 2πB/q for t, t' ∈ 𝔹.
Let E−t = {x : x+t ∈ E}. The mean of μ((E−t)∩(E−t')) over (t,t') ∈ 𝔹×𝔹 is ∫(μ(𝔹)^{-1}∫_𝔹1_E(x+t)dt)²dx ≥ μ(E)² ≥ m². So the set of the pairs (t,t') with μ((E−t)∩(E−t')) ≥ m²/2 has relative measure ≥ m²/2 in 𝔹×𝔹, and there is t* ∈ 𝔹 such that
 𝔹' := {t ∈ 𝔹 : μ((E−t)∩(E−t*)) ≥ m²/2} has measure μ(𝔹') ≥ (m²/2)q^{−L}.
*Use of the uniform family.* Let t ∈ 𝔹' and E_t = (E−t)∩(E−t*). There ϱ_t and ϱ_{t*} are small: ∫_{E_t}|ϱ_t−ϱ_{t*}| ≤ 2ε. As W_t−W_{t*} = (ϱ_t−ϱ_{t*})−(h_t−h_{t*})−(e_t−e_{t*}),
 ∫_{E_t}|W_t−W_{t*}|dμ ≤ σ_2 := 2ε+2πB/q+2σ_1.
The function W_t−W_{t*} belongs to L²_Γ. By Lemma 2 with m²/2 in place of m:
 ‖W_t−W_{t*}‖ ≤ ζ := (4σ_2/m²)·c_𝓜(m²/4)^{-1/2} for all t ∈ 𝔹'.
*W has few essential frequencies.* Let χ(k) = μ(𝔹')^{-1}∫_{𝔹'}e(kt)dt. Averaging over t ∈ 𝔹' gives Σ_k|g(k)|²|χ(k)−e(kt*)|² ≤ ζ². If |χ(k)| ≤ ½, then |χ(k)−e(kt*)| ≥ ½. So Σ_{k:|χ(k)|≤½}|g(k)|² ≤ 4ζ². By Parseval Σ_k|χ(k)|² = 1/μ(𝔹'), so S_2 := {k ≠ 0 : |χ(k)| > ½} has at most L_2 := 8q^L/m² elements.
*Conclusion.* For S_3 = S∪S_2, #S_3 ≤ L+L_2, we get (Σ_{r∉S_3∪{0}}|ϱ̂(r)|²)^{1/2} ≤ ‖e‖+2ζ ≤ σ_1+2ζ. [The frequencies r ∉ S_3∪{0} of ϱ are those of e and of W.] First choose ε_1 and 1/q so small, depending on J, d, m, c_𝓜(m²/4), that the parts of σ_1+2ζ which contain them are < η_0/2; then L and L_2 are fixed. Then choose N(m) ≥ max{N_0(J,R,m,L+L_2), ⌈2/ε_1⌉²R} so large and ε(m) ≤ η_0 so small that for N ≥ N(m), ε ≤ ε(m) the remaining parts are < η_0/2. If ε ≤ ε(m) and N ≥ N(m), this contradicts Proposition 12. ∎
*Proof of the addition for two spectra.* Let g_{12} = N^{-1}Σ_lP_1γ_l·conj(P_2γ_l) and H = N^{-1}Σ_lP_1γ_l·conj γ_l = N^{-1}Σ_l|P_1γ_l|²+g_{12}. By Cauchy–Schwarz ∫_E|H|dμ ≤ ε^{1/2}. We repeat the proof with H in place of ϱ: for r ≠ 0, Ĥ(r) = u(r)+v(r)+w(r)+g(r), where u comes from pairs in Λ_1, and v, w, g from the pairs (a,b) ∈ Λ_1×Λ_2 with a−b = r that are not special with r ∉ 𝒦_+, special, not special with r ∈ 𝒦_+; 𝒦_+ ⊂ Γ is the set of exceptional a−b. All estimates for u, v, w hold as before (the sums are parts of the earlier ones). The constant term of h is now p_1 = N^{-1}Σ‖P_1γ_l‖² ≤ 1, W = Σ_{r∈𝒦_+}g(r)e_r ∈ L²_Γ, and 2ε is replaced by 2ε^{1/2}. The proof gives a set S_3 with a bounded number of elements such that (Σ_{r∉S_3∪{0}}|Ĥ(r)|²)^{1/2} ≤ σ_1+2ζ. Finally ϱ̂(r) = ĝ_{12}(r)+conj ĝ_{12}(−r)+u'(r) for r ≠ 0, where u' comes from pairs inside Λ_1 or inside Λ_2 and Σ|u'|² ≤ 2R/N; also ĝ_{12}(r) = Ĥ(r)−u(r). So the part of ϱ outside S_3∪(−S_3)∪{0} has norm ≤ 2(σ_1+2ζ)+4(R/N)^{1/2}, and this is < η_0 for a suitable choice of the parameters in the same order. Proposition 12 gives the contradiction. ∎
*Corollary 14* is the contraposition of the addition for two spectra (after replacing Λ_2 by Λ_2∖Λ_1). ∎

## 8. Fourth addendum (30 December, 04:43 PT): components of the popular graph. Sections 0–7 are unchanged.
Notation. Λ_1, Λ_2 ⊂ ℤ disjoint, M(k) = #{(a,b) ∈ Λ_1×Λ_2 : a−b = k}. For T ∈ ℕ the *T-popular graph* G_T(Λ_1,Λ_2) has the vertex set Λ_1∪Λ_2 and the edges {a,b}, (a,b) ∈ Λ_1×Λ_2, M(a−b) > T. A *component* is the vertex set of a connected component (isolated points included). For a set C let C_j = C∩Λ_j and M_C(k) = #{(a,b) ∈ C_1×C_2 : a−b = k}.

**Theorem 15 (components).** Let 𝓜 be a uniform family, R, T ∈ ℕ, Λ_1, Λ_2 ∈ 𝒵_R disjoint, and suppose that every component of G_T(Λ_1,Λ_2) is contained in a translate of a member of 𝓜. Then C(E,Λ_1∪Λ_2) ≤ 1/c(μ(E)) for all measurable E with μ(E) > 0, where c > 0 depends only on R, T and the function c_𝓜. More precisely Λ_1∪Λ_2 ∈ 𝓒(𝓜∪{{0}}, 2R+2T) (Theorem 7).
*Proof.* Let λ, λ' lie in different components, λ−λ' = r ≠ 0. If λ, λ' ∈ Λ_j, there are at most R such ordered pairs for each j. If λ ∈ Λ_1, λ' ∈ Λ_2, then {λ,λ'} is not an edge, so M(r) ≤ T, and all ordered pairs (λ,λ') ∈ Λ_1×Λ_2 with λ−λ' = r are at most M(r) ≤ T. If λ ∈ Λ_2, λ' ∈ Λ_1, then in the same way M(−r) ≤ T, and there are at most T such pairs. So every r ≠ 0 has at most 2R+2T representations by points of different components. Theorem 7 with the clusters = components and K = 2R+2T. ∎

**Corollary 16 (rank).** Let R ∈ ℕ, T_1, T_2, … ∈ ℕ, and let 𝓜_0 be a uniform family. For s ≥ 0 let 𝓜_{s+1} consist of 𝓜_s and of all sets C = C_1 ⊔ C_2 with C_j ∈ 𝒵_R such that every component of G_{T_{s+1}}(C_1,C_2) (multiplicities M_C of the pair C_1, C_2) is contained in a translate of a member of 𝓜_s. Then every 𝓜_s is uniform.
*Proof.* Induction on s with Theorem 15. ∎
Natural choice: 𝓜_0 = all sets covered by Theorems 1, 9, 13 or by Theorem 5 of folder 6. **So a counterexample needs, for every T, a component of G_T that is itself bad, and so on at every level (infinite rank).**

**Corollary 17 (class systems).** Let Λ_1 = ⊔_{c∈I}A_c, Λ_2 = ⊔_{c∈I}B_c (I an arbitrary index set), Λ_1, Λ_2 ∈ 𝒵_R, T, T' ∈ ℕ, and suppose
(i) M(a−b) ≤ T for all a ∈ A_c, b ∈ B_{c'}, c ≠ c';
(ii) #{(a,b) ∈ A_c×B_c : a−b = k} ≤ T' for all c and k.
Then C(E,Λ_1∪Λ_2) ≤ Φ(μ(E)) for all E with μ(E) > 0, Φ depending only on R, T, T'. There is no condition on the number of classes that share a difference: M(k) may be as large as #I.
*Proof.* By (i) every edge of G_T lies inside one class, so every component C lies inside one class. Then R(C_j) ≤ R and M_C ≤ T', so C belongs to the uniform family 𝓛 of Theorem 1 with J = 2, T'' = max(R,T'), Γ_1 = Γ_2 = {0} (Corollary 3 with 𝒦_{T''} = ∅). Theorem 15. ∎

**Examples.** (a) *𝔽_p³ classes, item (xix) of the sheet.* V_c = {(s,cs,cs²)}, U_c = {(−t,ct,ct²)}, read in ℤ³ with representatives in {0,…,p−1}³, moved by translations h_c, and mapped to ℤ by a linear map ψ with ψ(λ)−ψ(λ') = ψ(μ)−ψ(μ') only if λ−λ' = μ−μ' (λ,λ',μ,μ' ∈ Λ_1∪Λ_2). Inside a class (V_c,U_c) ↦ v−u is a bijection onto {(x,y,xy)}, and the integer difference determines the residue: (ii) holds with T' = 1. So the pair is bounded for all E for EVERY placement of the classes for which Λ_1, Λ_2 ∈ 𝒵_R and (i) hold (for instance h_c far apart along a Sidon set; then T = 2).
(b) *The pairs of the audit of Section 6 ("reguli", n132_A5_audit_hostile.md, Section 5)* with labels r_x, s_L, t_M whose union is a B_4-set (sums of four labels distinct up to order). By B_4, a−b = r_x+s_L−r_y−t_M has a second representation only if x = y; so the popular pairs are exactly ((x,L),(x,M)), M(s_L−t_M) = |L∩M| = p, the components are the points x, and inside a component M_C ≤ 1 (again by B_4). Also R(Λ_1), R(Λ_2) ≤ 1 (B_4 and: two points lie in at most one coset of each family). So these pairs are bounded for all E, without growth conditions and with interlacing sets.

---
*Notes of the integrator, 30 December 2026 (PT); the constructor's text (md5 a2962d7f17aff928328d2bfcd4b19590) ends above this line. Sections 0–7 are in `targets/union-two-spectra-5` and in `paper/zygmund-union-transfer`; Section 8 is identical with the audited text (md5 1d4207b103442ced3d9f48f25cb1a1a6). Issue numbers: `audit_hostile_A.md`, Section 5.*
1. (Fix 1.) "Natural choice": 𝓜_0 = all sets covered by Theorems 1, 9, 13 *with fixed values of the parameters and a fixed uniform family*. Without this the family is not uniform.
2. (Fix 2.) After Corollary 16: for every T the family of all components of the graphs G_T of the pairs of a counterexample sequence is not uniform. If G_T is connected, this says nothing. The exact form is in Section 7 of `paper/zygmund-union-lambda-q`.
3. (Fix 3.) Corollary 17 is a direct case of Theorem 7 with the clusters A_c ∪ B_c, and in (i) it is enough to count the representations by elements of different classes.
4. (Fix 4.) Example (a): 0 lies in V_c and in U_c, so the two sets are not disjoint as written. Remove 0 from U_c, or translate all V_c by one more common vector.
5. Theorem 15 is contained in Theorem 1.4 and Corollary 1.5 of `paper/zygmund-union-lambda-q`; there special pairs of bounded density are allowed, too (found by the hostile auditor).

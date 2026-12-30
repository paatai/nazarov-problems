Curated by Paata Ivanisvili

# N132, constructor B, second file (after the frozen version md5 69b058e1… of constructor_B.md)
Started Wednesday 30 December 2026, 02:41 AM PT. Status: WORKING. Nothing below is audited. Notation of constructor_B.md, Section 3.

## 0. Results (checked only by the constructor)
1. **Theorem 5** [proved, Section 2; main result]: if Λ_1 is a B_3-set (sums of three elements unique) and Λ_2∈𝒵_R (any R), then C(E,Λ_1∪Λ_2)≤F_R(μ(E)) for ALL measurable E with μ(E)>0. More generally for unions of J−1 B_3-sets and one set from 𝒵_R. This answers items (2) and (3) of the task, with B_3 instead of B_{2h}, h→∞.
2. **Proposition 6** [proved]: for such pairs (1/N)Σa_l·conj b_l is close in L² to a sum of boundedly many exponentials.
3. Item (1) of the task (both spectra only B_2): open; see Section 3.

## 1. Key step (Wednesday 30 December 2026, 02:41 AM PT) [found; to be checked and written out]
**Claim.** Let Λ_1 be a B_3-set (sums of three elements unique), Λ_2∈𝒵_R, disjoint, γ_1..γ_N orthonormal in L²_{Λ_1∪Λ_2}. Let A_v, B_u∈ℂ^N be the vector coefficients, s_k=Σ_{v∈Λ_1, v−k∈Λ_2}|A_v|², S_τ={k: s_k≥τ} (|S_τ|≤2/τ for large N). Then Σ_{k∉S_τ}|ĝ(k)|² ≤ (R(τ+2N^{-1/2}))^{1/3}+1/N.
So g is close to a sum of BOUNDEDLY many exponentials; bad families do not have this property (few-frequencies proposition). Hence C(E,Λ_1∪Λ_2) is bounded for ALL E with μ(E)>0.
Idea: ε=Σ_{k∉S}|ĝ(k)|²=⟨hb,b⟩, b_u=|B_u|, h≥0 a matrix on Λ_2×Λ_2, h_{uu'}=γ_{u+k,u}·conj γ_{u'+k,u'} with the only k such that u+k,u'+k∈Λ_1. So ε³≤tr h³. A 3-cycle u_1,u_2,u_3 gives v_12+v_23+v_31=v_21+v_32+v_13, so by B_3 one of two degenerate types: (II) all k equal: ≤Rτ; (I) reflection u_i=s−v_i: ≤RN^{-1/2}.

## 2. Theorem 5: one B_3-set and one arbitrary set from 𝒵_R, all sets E of positive measure
**Definitions.** B_h-set: every integer has at most one representation as a sum of h elements (repetitions allowed), up to order. 𝒵_R: every r≠0 has at most R representations λ−λ'. A B_3-set is a B_2-set (add a common element), i.e. in 𝒵_1. A family 𝓛 of sets is *uniform* if sup{C(E,Λ): Λ∈𝓛, μ(E)≥m}<∞ for every m∈(0,1].
**Theorem 5.** Let J,R∈ℕ. The family of all Λ=Λ^{(1)}∪…∪Λ^{(J)} such that Λ^{(1)},…,Λ^{(J−1)} are B_3-sets and Λ^{(J)}∈𝒵_R is uniform. In particular there are functions F_R:(0,1]→[1,∞) with
 ∫_𝕋|f|²dμ ≤ F_R(μ(E))∫_E|f|²dμ for all f∈L²(𝕋), spec f⊂Λ_1∪Λ_2, whenever Λ_1 is a B_3-set, R(Λ_2)≤R and μ(E)>0.
**Known facts that are used** (paper "Zygmund's inequality for unions of spectra: transfer", folder paper/zygmund-union-transfer; its lemmas have complete proofs there).
(K1) Reduction lemma: a hereditary family 𝓛 (closed under subsets) is uniform, if for every m∈(0,1) there are N and ε'>0 with (1/N)Σ_{l≤N}∫_E|γ_l|²>ε' for all finite Λ∈𝓛, all E with μ(E)≥m and all orthonormal γ_1,…,γ_N∈L²_Λ.
(K2) Density proposition: for J∈ℕ, m∈(0,1) there is η_0=η_0(J,m)>0, and for all R,L there is N_0=N_0(J,R,m,L), such that: if Λ is a union of J finite sets from 𝒵_R, γ_1,…,γ_N∈L²_Λ are orthonormal, N≥N_0, μ(E)≥m, and ϱ=(1/N)Σ|γ_l|² satisfies ∫_Eϱ≤η_0, then Σ_{r∉S∪{0}}|ϱ̂(r)|²≥η_0² for every S⊂ℤ∖{0} with #S≤L.
**Notation.** Λ finite, γ_1,…,γ_N∈L²_Λ orthonormal, ρ(λ,λ')=(1/N)Σ_lγ̂_l(λ)·conj γ̂_l(λ'), ρ_λ=ρ(λ,λ). The matrix ρ is 1/N times a projection of rank N, so ρ²=ρ/N and
 (2.1) Σ_λρ_λ=1, 0≤ρ_λ≤1/N, |ρ(λ,λ')|²≤ρ_λρ_λ', Σ_λ|ρ(λ,λ')|²=ρ_λ'/N, Σ_{λ,λ'}|ρ(λ,λ')|²=1/N.
**Proposition 6 (few frequencies).** Let A,B⊂Λ be disjoint, A a B_3-set, B∈𝒵_R, w(k)=Σ_{a∈A,b∈B,a−b=k}ρ(a,b) (the Fourier coefficients of (1/N)Σ_lP_Aγ_l·conj P_Bγ_l). For 0<τ≤1 let S_τ be the set of all k with s_k:=Σ{ρ_a: a∈A, a−k∈B}≥τ. Then
 (a) #S_τ<⌈2/τ⌉ if N≥R⌈2/τ⌉²; (b) Σ_{k∉S_τ}|w(k)|² ≤ (R(τ+2N^{−1/2}))^{1/3}+1/N.
*Proof of Proposition 6.* Let T_k={a∈A: a−k∈B}, so s_k=Σ_{a∈T_k}ρ_a.
(a) If k≠l and a∈T_k∩T_l, then (a−k)−(a−l)=l−k, so #(T_k∩T_l)≤R. If S_τ had I=⌈2/τ⌉ elements, Bonferroni's inequality and ρ_a≤1/N would give 1 ≥ Iτ−(I²/2)(R/N) ≥ 2−1/2.
(b) Let ε be the left side; we may assume ε>1/N. **The matrix h.** Let B'={b∈B: ρ_b>0} and γ_{ab}=ρ(a,b)ρ_b^{−1/2} for a∈A, b∈B'. (If ρ_b=0, then ρ(a,b)=0 for all a.) By (2.1)
 (2.2) |γ_{ab}|² ≤ ρ_a, Σ_{a∈A}|γ_{ab}|² ≤ 1/N.
For b,b'∈B' let h(b,b')=Σγ_{b+k,b}·conj γ_{b'+k,b'}, the sum over all k∉S_τ with b+k∈A, b'+k∈A. This is a sum of matrices z_kz_k*, so h≥0. With β_b=ρ_b^{1/2}, Σβ_b²≤1, we have Σ_{b,b'}h(b,b')β_bβ_b'=Σ_{k∉S_τ}|w(k)|²=ε. By (2.2) 0≤h(b,b)≤1/N. Let h_0 be h with the diagonal replaced by 0. Then h_0 is Hermitian, h_0≥−1/N, and its largest eigenvalue is ≥ε−1/N>0.
For b≠b' there is at most one k with b+k,b'+k∈A, because A is a B_2-set and (b+k)−(b'+k)=b−b'. So h_0(b,b')=γ_{b+k,b}·conj γ_{b'+k,b'} with this k=k(b,b')=k(b',b), if it exists and k∉S_τ, and h_0(b,b')=0 otherwise. The pair (a,a')=(b+k,b'+k) satisfies a−a'=b−b'≠0, so it comes from at most R pairs (b,b'). By (2.2)
 (2.3) Σ|h_0(b,b')|² ≤ RΣ_{a,a'}ρ_aρ_a' ≤ R.
If λ_i are the eigenvalues of h_0, then
 (2.4) tr h_0³=Σλ_i³ ≥ (ε−1/N)³−(1/N)Σλ_i² ≥ (ε−1/N)³−R/N.
**Upper bound for tr h_0³=Σh_0(b_1,b_2)h_0(b_2,b_3)h_0(b_3,b_1).** Consider a term ≠0. Then b_1,b_2,b_3 are different. Let k_ij=k(b_i,b_j)∉S_τ and a_ij=b_i+k_ij∈A (i≠j). So a_ij−a_ji=b_i−b_j≠0 and
 a_12+a_23+a_31 = a_21+a_32+a_13.
A is a B_3-set, so the two sides have the same multiset of summands. As a_12≠a_21, a_23≠a_32, a_31≠a_13, there are only two cases.
*Case 1:* a_12=a_13, a_23=a_21, a_31=a_32. Then k_12=k_13, k_23=k_21, so all three numbers are equal to one k∉S_τ, and a_i:=b_i+k∈T_k are different. The modulus of the term is Π|γ_{a_i b_i}|² ≤ ρ_{a_1}ρ_{a_2}ρ_{a_3}. For given a_1≠a_2 there are at most R numbers k with a_1,a_2∈T_k (a_1−k,a_2−k∈B). So these terms have a sum of moduli ≤ Σ_{k∉S_τ}Σ_{a_1≠a_2∈T_k}ρ_{a_1}ρ_{a_2}s_k ≤ Rτ.
*Case 2:* p:=a_12=a_32, q:=a_23=a_13, r:=a_31=a_21. These are different, and b_1−b_2=p−r, b_2−b_3=q−p, so b_1+r=b_2+p=b_3+q=:s. For s∈ℤ let T^s={a∈A: s−a∈B'}, and for a≠a' in T^s let Z_s(a,a')=|γ_{a,s−a'}||γ_{a',s−a}|, Z_s(a,a)=0. The modulus of the term is |γ_{p b_1}γ_{r b_2}|·|γ_{q b_2}γ_{p b_3}|·|γ_{r b_3}γ_{q b_1}|=Z_s(p,r)Z_s(p,q)Z_s(q,r), as b_1=s−r, b_2=s−p, b_3=s−q. So the sum of the moduli is ≤Σ_s tr Z_s³ ≤ Σ_s‖Z_s‖³ (Hilbert–Schmidt norms). By (2.2) ‖Z_s‖² ≤ Σ_{a'}ρ_{a'}Σ_a|γ_{a,s−a'}|² ≤ 1/N, and Σ_s‖Z_s‖² ≤ Σ_{a≠a'}ρ_aρ_a'·#{s: s−a,s−a'∈B} ≤ R. So this sum is ≤RN^{−1/2}.
Together with (2.4): (ε−1/N)³ ≤ Rτ+RN^{−1/2}+R/N ≤ R(τ+2N^{−1/2}). ∎
*Proof of Theorem 5.* The family is hereditary, since subsets of B_3-sets and of sets from 𝒵_R are of the same kind. Let Λ be a finite member. Replacing Λ^{(j)} by Λ^{(j)}∖(Λ^{(1)}∪…∪Λ^{(j−1)}) we may assume that the sets are disjoint; all of them belong to 𝒵_R. Let m∈(0,1), η_0=η_0(J,m) as in (K2), μ(E)≥m, γ_1,…,γ_N∈L²_Λ orthonormal, ϱ=(1/N)Σ|γ_l|². We show ∫_Eϱ>η_0 for some N that depends only on J,R,m; then (K1) proves the theorem. Suppose ∫_Eϱ≤η_0.
Let g_ij=(1/N)Σ_lP_iγ_l·conj P_jγ_l, P_i the projection onto L²_{Λ^{(i)}}. Then g_ji=conj g_ij and ϱ=Σ_jg_jj+Σ_{i<j}(g_ij+conj g_ij). For r≠0 the coefficient ĝ_jj(r) is a sum of at most R numbers ρ(λ,λ'), so Σ_{r≠0}|ĝ_jj(r)|² ≤ R/N by the Cauchy–Schwarz inequality and (2.1). For i<j the set Λ^{(i)} is a B_3-set, and Proposition 6 applies to A=Λ^{(i)}, B=Λ^{(j)}; let S^{ij} be the set S_τ for this pair, and S=∪_{i<j}(S^{ij}∪(−S^{ij}))∖{0}. For N≥R⌈2/τ⌉² we have #S≤L:=J²⌈2/τ⌉, and
 (Σ_{r∉S∪{0}}|ϱ̂(r)|²)^{1/2} ≤ J(R/N)^{1/2}+J²[(R(τ+2N^{−1/2}))^{1/3}+1/N]^{1/2}.
First choose τ=τ(J,R,m) with J²(2Rτ)^{1/6}<η_0/2, and then N so large that 2N^{−1/2}≤τ, that the remaining terms are <η_0/2 in total, and that N≥N_0(J,R,m,L) and N≥R⌈2/τ⌉². Then the right side is <η_0. This contradicts (K2). ∎
**Remarks.** (1) *What the theorem says about Nazarov's question:* it has a positive answer for all E with μ(E)>0 if one of the two spectra (or all but one of finitely many) is a B_3-set. There is no condition on the number, the size or the position of the popular differences. B_3-sets can have about n^{1/3} elements in {1,…,n}, the other set about n^{1/2}. Theorem 4 of constructor_B.md (B_4 and B_2, μ(E)≥m_0) is contained in Theorem 5.
(2) *Torsion.* Proposition 6 holds in every abelian group. Connectedness of 𝕋 enters only through (K1), (K2): on 𝕋×ℤ/2 the pair Γ×{0}, Γ×{1} has one popular difference, and g is an exponential.
(3) *B_2 is not enough for Proposition 6:* for the B_2-sets from F_p³ (sheet, (xix); folder 6, 2.4) g is diffuse and ‖g‖≥1/6. There a_12+a_23+a_31=a_21+a_32+a_13 has many other solutions: three points of a parabola are not determined by Σs_i and Σs_i².

---
*Notes of the integrator, 30 December 2026 (PT); the audited text ends above this line.*
1. (Audit, issue 1.) The quoted paper is "Zygmund's inequality for unions of spectra: uniform families and a transfer principle" (`paper/zygmund-union-transfer`, final); (K1) = Lemma 2.1, (K2) = Proposition 5.1 there.
2. (Audit, issue 5; blind reader.) In Proposition 6(b) the term 2N^{-1/2} can be replaced by 2/N; this version is printed in `paper/zygmund-union-three-sums`, Proposition 3.1.
3. (Audit, 3.2.) For J = 2 the density proposition (K2) is not needed; see Section 4.2 of that paper.

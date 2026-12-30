Curated by Paata Ivanisvili

# N132, constructor B, statements of constructor_B3.md without proofs (for a blind reader)
Conventions: μ normalised Lebesgue measure on 𝕋. 𝒵_R: sets Λ⊂ℤ in which every r≠0 has at most R representations λ−λ'. C(E,Λ): best constant in ‖f‖_2²≤C∫_E|f|², spec f⊂Λ. A family 𝓛 of sets is uniform if sup{C(E,Λ): Λ∈𝓛, μ(E)≥m}<∞ for every m∈(0,1]. Λ(q)-set with constant C: ‖f‖_q≤C‖f‖_2 for all trigonometric polynomials with spec f⊂Λ.
Known facts that may be used: (K1) reduction lemma, (K2) density proposition (paper/zygmund-union-transfer, Lemma "red" and Proposition "density").

**Theorem 8 (main result).** Let J,R∈ℕ, q>6, C<∞. The family of all unions Λ^{(1)}∪…∪Λ^{(J)}, where Λ^{(1)},…,Λ^{(J−1)}∈𝒵_R are Λ(q)-sets with constant C and Λ^{(J)}∈𝒵_R is arbitrary, is uniform.
**Proposition 12.** A,B∈𝒵_R finite, disjoint, A a Λ(q)-set with constant C, q>6; γ_1,…,γ_N orthonormal in L²_Λ, A,B⊂Λ; ρ(λ,λ')=(1/N)Σ_lγ̂_l(λ)·conj γ̂_l(λ'), w(k)=Σ_{a−b=k}ρ(a,b), S_τ={k: Σ{ρ(a,a): a∈A, a−k∈B}≥τ}. For every η>0 there are τ>0 and N_1 (depending on η,R,q,C only) with Σ_{k∉S_τ}|w(k)|²≤η for N≥N_1.
**Lemma 13.** ζ,ζ' jointly circular complex Gaussian, variances 1, correlation of modulus r; P_t(r)=ℙ(|ζ|²≥t,|ζ'|²≥t). P_t is nondecreasing in r, e^{−2t}≤P_t(r)≤e^{−2t}+r²e^{−t}, and e^{2t}P_t(δ)→∞ (t→∞) for every δ∈(0,1).
**Theorem 7.** A a B_2-set, B a set. For b≠b' in B write b∼b' if b−b'=a−a' with a,a'∈A. A triangle b_1∼b_2∼b_3∼b_1, b_i−b_j=a_ij−a_ji, is proper if {a_12,a_23,a_31}∩{a_21,a_32,a_13}=∅. For R,H∈ℕ the family of all Λ_1∪Λ_2, Λ_1 a B_2-set, Λ_2∈𝒵_R, such that every pair in Λ_2 lies in at most H proper triangles (A=Λ_1, B=Λ_2), is uniform.
**Corollary 11.** The hypothesis on proper triangles holds (with 4H) for all Λ_2∈𝒵_R if for every ordered pair a≠a' in Λ_1 there are at most H relations a+x+y=a'+z+w, x,y,z,w∈Λ_1, {a,x,y}∩{a',z,w}=∅.
Hints for a reconstruction: compress the matrix function (1/N)α(ξ)α(ξ)* to functions on B with values in ℂ^N; third moment of its off-diagonal part; compare the triangle sum with ∫(F−∫F)³ for a function F≥0 with nonnegative Fourier coefficients built from thresholded Gaussian vectors.

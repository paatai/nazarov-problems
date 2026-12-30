Curated by Paata Ivanisvili

# N132, blind statements (constructor B, folder union-two-spectra-6), level 1: statements only
**Notation.** 𝕋=ℝ/ℤ with normalised measure μ, e_k(x)=e^{2πikx}. For R∈ℕ let 𝒵_R be the class of all Λ⊂ℤ such that every nonzero integer has at most R representations λ−λ' with λ,λ'∈Λ. L²_Λ = functions in L²(𝕋) with spectrum in Λ. C(E,Λ) = best constant C in ‖f‖_2² ≤ C∫_E|f|²dμ for all f∈L²_Λ. For Λ_1,Λ_2⊂ℤ let M(k)=#{(a,b)∈Λ_1×Λ_2: a−b=k}.
Known (may be used): (a) Lemma 3.1(b) and Lemma 3.2 with the remark after it in the fourth paper of the sheet ("reduction to few almost vanishing functions", for families of spectra that are closed under subsets). (b) For Λ∈𝒵_R and a bounded function φ, the operator P_Λ(φ−∫φ)P_Λ on L² is Hilbert–Schmidt with norm² ≤ R‖φ‖_2².

**Theorem 1.** For R∈ℕ let c(R) be the infimum of ‖α−wβ‖_2 over all disjoint Λ_1,Λ_2∈𝒵_R, all α∈L²_{Λ_1}, β∈L²_{Λ_2} with ‖α‖_2=‖β‖_2=1, and all measurable w:𝕋→{1,−1}. The following are equivalent: (i) sup{C(E,Λ_1∪Λ_2): Λ_1,Λ_2∈𝒵_R, μ(E)≥1/2}<∞; (ii) there is m_0<1/2 with sup{C(E,Λ_1∪Λ_2): Λ_1,Λ_2∈𝒵_R, μ(E)≥m_0}<∞; (iii) c(R)>0.

**Lemma U.** Let 𝕂 be a compact connected metrizable abelian group with normalised Haar measure and dual group G (written additively). Let Λ_1,Λ_2⊂G be disjoint, and suppose that every element r≠0 of G has at most R representations λ−λ' with λ,λ'∈Λ_j (j=1,2). If f∈L²(𝕂) has its spectrum in Λ_1∪Λ_2 and f=0 on a set of positive measure, then f=0.

**Proposition 2.** Let Λ_1^{(n)},Λ_2^{(n)}∈𝒵_1 be disjoint (n=1,2,…), α_n∈L²_{Λ_1^{(n)}}, β_n∈L²_{Λ_2^{(n)}}, ‖α_n‖_2=‖β_n‖_2=1, w_n:𝕋→{1,−1} measurable, ‖α_n−w_nβ_n‖_2→0. Then max_λ|α̂_n(λ)|→0 and max_λ|β̂_n(λ)|→0.

**Theorem 3.** For q≥2 and S⊂{1,…,q−1} let Z(q,S) be the largest number of j∈{0,…,q−1} with 1+Σ_{r∈S}c_re^{2πijr/q}=0, over all complex c_r. (For prime q, Z(q,S)≤|S|.) Let R,T∈ℕ, ℓ≥0, q_1,…,q_ℓ≥2, S_i⊂{1,…,q_i−1}, Q_0=1, Q_i=q_1⋯q_i, and θ=1−Π_{i=1}^ℓ(1−Z(q_i,S_i)/q_i). Let 𝒞 be the class of all pairs of disjoint Λ_1,Λ_2∈𝒵_R such that for every k with M(k)>T: (A) for i=1,…,ℓ: if Q_{i−1} divides k and Q_i does not, then k/Q_{i−1} mod q_i lies in S_i; (B) all these k that are divisible by Q_ℓ have the same sign. Then for every m>θ: sup{C(E,Λ_1∪Λ_2): (Λ_1,Λ_2)∈𝒞, μ(E)≥m}<∞.
Special case: q prime, no k with M(k)>T is divisible by q, and all these k lie in s residue classes mod q; then the bound holds for μ(E)>s/q.

**Theorem 4.** A set Λ⊂ℤ is a B_h-set if every integer has at most one representation as a sum of h (not necessarily different) elements of Λ, up to order. There are absolute constants m_0<1/2 and C_0<∞ such that for every B_4-set Λ_1⊂ℤ, every B_2-set Λ_2⊂ℤ and every measurable E⊂𝕋 with μ(E)≥m_0: C(E,Λ_1∪Λ_2)≤C_0. (Allowed tools: Theorem 1 and Proposition 2 above.)

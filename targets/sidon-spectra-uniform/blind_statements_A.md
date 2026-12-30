Curated by Paata Ivanisvili

# Statements for the blind reconstruction (Zygmund's theorem for Sidon sets; exponent 8 log 2; large spaces)

For each claim: prove it completely on your own, or refute it, or repair it. Parts A–C are independent of each other. No proof is given here. Published papers may be used (quote theorem numbers); files of this repository about these claims may not be opened (see your instructions).

## Part A
G is a compact connected abelian group with normalized Haar measure μ, Γ its (torsion-free) dual group. For Λ ⊂ Γ let L²_Λ be the space of all f ∈ L²(G) whose spectrum lies in Λ. The *Sidon constant* of Λ is the least S with Σ_{γ}|f̂(γ)| ≤ S‖f‖_∞ for all trigonometric polynomials f with spectrum in Λ. R(Λ) is the supremum over all r ≠ 0 of the number of pairs (v,u) ∈ Λ×Λ with v−u = r. For φ ∈ L² with φ = Σφ̂(r)e_r put H_φ = Σ_r|φ̂(r)|e_r.
**A1.** For every S there is a function F_S: (0,1] → (0,∞) such that ∫_G|f|²dμ ≤ F_S(μ(E))·∫_E|f|²dμ for every compact connected abelian group G, every Λ ⊂ Γ with Sidon constant at most S, every f ∈ L²_Λ and every measurable E ⊂ G with μ(E) > 0.
**A2.** The same for unions of k sets with Sidon constants at most S; F then depends on S and k.
**A3.** Let A = A(η,q) be a function, and let 𝓔(A) be the class of all measurable E ⊂ G such that for every η > 0 and every even integer q there is a trigonometric polynomial φ with ‖1_E−φ‖_q ≤ η and ‖H_φ‖_q ≤ A(η,q). Then there is F, depending only on k, R, A and μ(E), such that ∫_G|f|² ≤ F·∫_E|f|² for all E ∈ 𝓔(A) of positive measure, all Λ = Λ_1∪…∪Λ_k with R(Λ_j) ≤ R and all f ∈ L²_Λ.
**A4 (consequence).** For every β ∈ (0,1] there is F_β: (0,1] → (0,∞) such that ∫_{𝕋^t}|Q|² ≤ F_β(|E|)∫_E|Q|² for all t ∈ ℕ, all measurable E ⊂ 𝕋^t of positive measure, all finite M ⊂ ℤ^t with rank Y ≥ β·#Y for every Y ⊂ M, and all Q(y) = Σ_{v∈M}c_ve^{2πi⟨v,y⟩}.
**A5 (example).** Connectedness of G cannot be replaced by "Γ has no elements of small order": for primes q → ∞ and G = 𝔽_q² there are sets Λ ⊂ Γ with R(Λ) ≤ 2 and f ∈ L²_Λ, f ≠ 0, that vanish on a set of measure at least ½−o(1).
(You may use: Rudin's inequality for Sidon sets; J. Bourgain, *Sidon sets and Riesz products*, Ann. Inst. Fourier 35 (1985), 137–148; Nazarov's version of Turán's lemma: ∫_E|P|² ≥ c_n(μ(E))‖P‖₂² for polynomials with n terms on a compact connected abelian group; ultraproducts.)

## Part B
**B1.** Let f(t) = Σ_{j=0}^Nc_je^{2πim_jt} with integers m_0 < … < m_N, and let F ⊂ 𝕋 be measurable with |F| = m > 0. Then Σ_j|c_j| ≤ 2^{N/m}·exp(m^{−1}∫_Flog|f|).
**B2.** For every δ > 0 there is A_δ with ∫_ℝ|f|² ≤ A_δe^{(8 log 2+δ)|E||Σ|}(∫_{ℝ∖E}|f|²+∫_{ℝ∖Σ}|f̂|²) for all f ∈ L²(ℝ) and all measurable E, Σ ⊂ ℝ of finite measure, f̂(ξ) = ∫f(x)e^{−2πixξ}dx.
(You may use: S. Akhtari, J. D. Vaaler, *Lower bounds for Mahler measure that depend on the number of monomials*, Int. J. Number Theory 15 (2019), Theorem 1.1: |c_j| ≤ C(N,j)·exp∫_𝕋log|f|.)

## Part C
Let (T,μ) be a probability space, {ψ_j}_{j≥1} an orthonormal system in L²(T), X a Banach space continuously embedded in L²(T) with ‖f‖₂ ≤ ‖f‖_X. Suppose there is C < ∞ such that for every finite set J of indices and all positive (a_j)_{j∈J} some F ∈ X with ‖F‖_X ≤ C(Σ_{j∈J}a_j²)^{1/2} satisfies |(F,ψ_j)| ≥ a_j for j ∈ J.
**C1.** For all a_j > 0 with |a|₂ = (Σa_j²)^{1/2} < ∞ and all ε ∈ (0,1) there are F, F′ ∈ X with ‖F‖_X ≤ (1+ε)C|a|₂+ε, ‖F′‖_X ≤ ε and max(|(F,ψ_j)|, |(F′,ψ_j)|) ≥ a_j for all j.

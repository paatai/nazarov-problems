Curated by Paata Ivanisvili

# N213, general reversible chains: input for a blind reader (level 1, statements only)

**Notation.** Finite reversible chain: finite set X, π(x) > 0, rates w(x,y) = w(y,x) ≥ 0, Nu(x) = π(x)^{−1}Σ_yw(x,y)(u(x)−u(y)), E u = Σπ(x)u(x) (π need not be a probability measure), norms in L^p(π), a_p = |a|^{p−2}a. Spec_N[d,∞) = the span of the eigenfunctions of N with eigenvalues ≥ d.

**N1 (negative theorem).** Let p > 2 and c > 0. There are a finite reversible chain, a number d > 0 and a real f ≠ 0 in Spec_N[d,∞) with E f_pNf < c·d·E|f|^p. Consequently for no c > 0, C ≥ 0 the inequality E f_pNf+C E|f|^{p/2}N|f|^{p/2} ≥ c d E|f|^p holds for all finite reversible chains, all d > 0 and all f ∈ Spec_N[d,∞); and for no c > 0 one has ‖e^{−tN}f‖_p ≤ e^{−cdt}‖f‖_p for all of them and all t ≥ 0.

**N2 (narrow band).** The same with f in Spec_N[d,(1+δ)d], for every fixed δ > 0.

**N3 (transfer between p and p′).** Let p > 2, q = p/(p−1), u ∈ Spec_N[d,∞) real, a = ‖Nu‖_q/‖u‖_q on an irreducible finite reversible chain X. There are a finite reversible chain N̂ on X×{1,−1} and f ∈ Spec_{N̂}[d+a,∞) with E f_pN̂f ≤ C_p·a·E|f|^p, C_p depending on p only. (So a failure of the linear rate for one exponent q < 2 on some chains gives a failure for p > 2 on other chains.) The same with the roles of p and q exchanged.

**N4 (duality).** Fix p > 2, C ≥ 0, c > 0, numbers λ_1 < … < λ_L in [d,∞), d > 0. Φ(a,b) = (a−b)(a_p−b_p)+C(|a|^{p/2}−|b|^{p/2})². Equivalent are: (U) for every finite reversible chain and all real f_i with Nf_i = λ_if_i, f = Σf_i: E f_pNf+C E|f|^{p/2}N|f|^{p/2} ≥ c d E|f|^p; (F) there is g: ℝ^L → ℝ^L with ⟨z−z′,g(z)−g(z′)⟩ ≤ Φ(Σz_i,Σz′_i) for all z, z′ and Σλ_iz_ig_i(z) ≥ c d|Σz_i|^p for all z.

**N5 (smooth coordinate laws).** (May be used: for polynomials F on ℝⁿ without Hermite components of degree < d, ‖e^{−tN}F‖_p ≤ e^{−2dt/p}‖F‖_p, p ≥ 2, N the Ornstein–Uhlenbeck number operator of the standard Gaussian measure.) Let ψ: ℝ → [−1,1] be odd and increasing with e^{−tN}ψ ≥ e^{−Ct}ψ on (0,∞) for all t > 0; μ = the law of ψ(g), g standard Gaussian; f(y) = Σ_{|S|≥d}a_SΠ_{i∈S}y_i on ℝⁿ. Then ‖f(e^{−s}y)‖_{L^p(μⁿ)} ≤ e^{−2ds/(Cp)}‖f‖_{L^p(μⁿ)} for p ≥ 2, s ≥ 0.

**N6 (cube, weights that are sums of squares).** On {−1,1}ⁿ with N = the number operator and Γ(R) = ¼Σ_k(R−R∘σ_k)², σ_k = the change of the k-th sign: let f be complex valued with f̂(S) = 0 for |S| < d, R_1,…,R_m real polynomials of degree ≤ r < d. Then (d−r)E ΣR_i²|f|² ≤ Re E ΣR_i²f̄Nf+E|f|²ΣΓ(R_i).

**N7 (few levels).** For every finite reversible chain and real f = Σ_{i≤L}f_i, Nf_i = λ_if_i, d = min λ_i > 0: ‖e^{−(5L/d)N}f‖_r ≤ ½‖f‖_r for 1 ≤ r ≤ ∞, and E f_pNf ≥ c_p(d/L)E|f|^p for 2 ≤ p < ∞ with c_p > 0 depending on p only.

**Task.** Prove N1, N3, N4, N5, N6, N7, N2 (in this order), or show that a statement is false or needs a further hypothesis.

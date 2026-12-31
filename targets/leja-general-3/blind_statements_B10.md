Curated by Paata Ivanisvili

# N162, part B10: statements only

**Setting.** K ⊂ ℂ is compact and infinite. A *Leja sequence* of K is a sequence x_0, x_1, … ∈ K, x_0 arbitrary, with |w_t(x_t)| = max_K|w_t| for all t ≥ 1, w_t(z) = ∏_{l<t}(z−x_l). ‖·‖_K is the maximum norm on K, Λ_n the Lebesgue constant of polynomial interpolation at x_0, …, x_{n−1} on K. A *continuum* is a compact connected set with more than one point.

**Claim 1.** For every A ≥ 1 there are a continuum K with connected complement (a closed Jordan domain with analytic boundary and finitely many analytic arcs attached to it), a point x_0 ∈ K and a number n ≥ A such that every Leja sequence of K with the first point x_0 satisfies min_{k<n}|w_n′(x_k)| ≤ n^{−A}‖w_n‖_K.

**Claim 2.** There are a continuum K with connected complement and a point x_0 ∈ K such that for every Leja sequence of K with the first point x_0 and every A > 0 there are infinitely many n with min_{k<n}|w_n′(x_k)| ≤ n^{−A}‖w_n‖_K and Λ_n ≥ n^A/diam K.

**Claim 3 (lemma, comb with infinitely many teeth).** Let σ ⊂ ℤ, E = ℤ∖σ, 𝓏_l = 2πil. Let V be harmonic in ℂ∖{𝓏_l: l ∈ σ}, V−log|𝓏−𝓏_l| harmonic near 𝓏_l with a value V_l ≥ 0 at 𝓏_l (l ∈ σ), and V ≥ −C_0 outside the discs |𝓏−𝓏_l| < 1, l ∈ σ. Let a ≥ a_1(C_0) and suppose that u = V−log|e^𝓏−1| is ≥ 0 on the half-plane Re 𝓏 ≤ −a and on the segments [𝓏_l−a,𝓏_l) (l ∈ ℤ). If σ and E both contain a number l with |2πl−y_0| ≤ a², then u > 0 at all points of the line Re 𝓏 = −a with |Im 𝓏−y_0| ≤ 1 and at all points 𝓏_j−s, 0 < s ≤ a, |2πj−y_0| ≤ 2π.

**Claim 4 (kernels on ℤ).** Let κ(m) = −log(2π|m|) (m ≠ 0), κ(0) = 0, and for s ≥ 2 κ_s = κ except κ_s(0) = −log(1−e^{−s}). There are positive probability weights ρ on ℤ∖{0} and π_s on ℤ and a constant Λ > 0 such that Σ_jρ(j)κ(j−l) = κ(l)−Λ^{−1}1_{l=0} and Σ_jπ_s(j)κ_s(j−l) = −½log(s²+4π²l²) for all l ∈ ℤ.

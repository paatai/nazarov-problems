Curated by Paata Ivanisvili

# N162, part B9: statements only

**Setting.** K ⊂ ℂ is compact and infinite, 0 < τ ≤ 1. A finite or infinite sequence x_0, x_1, … of points of K is a *τ-Leja sequence* of K if |w_t(x_t)| ≥ τ·max_K|w_t| for all t ≥ 1 for which x_t is defined, where w_t(z) = ∏_{l<t}(z−x_l). ‖·‖_K is the maximum norm on K. Λ_n is the Lebesgue constant of polynomial interpolation at x_0, …, x_{n−1} on K, Λ_n = max_{z∈K}Σ_{k<n}|w_n(z)|/(|z−x_k||w_n′(x_k)|). A *continuum* is a compact connected set with more than one point.

**Claim 1.** There is an absolute constant τ_0 ∈ (0,1) (τ_0 = e^{−6} is possible) such that for every A ≥ 1 there are a closed Jordan domain K with analytic boundary, a number n ≥ A and a finite τ_0-Leja sequence x_0, …, x_n of K, all of whose points lie on ∂K, with
 min_{0≤k<n}|w_n′(x_k)| ≤ n^{−A}‖w_n‖_K.

**Claim 2.** There are a continuum K ⊂ ℂ with connected complement and one infinite τ_0-Leja sequence x_0, x_1, … of K such that for every A > 0 there are infinitely many n with
 min_{0≤k<n}|w_n′(x_k)| ≤ n^{−A}‖w_n‖_K and Λ_n ≥ τ_0·n^A/diam K.

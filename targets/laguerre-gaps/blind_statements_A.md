Curated by Paata Ivanisvili

# Statements for a blind check (laguerre-gaps, part A)

**Definitions.** L_m (m = 0,1,2,…) are the Laguerre polynomials, L_m(s) = Σ_{j=0}^m C(m,j)(−s)^j/j!; they are orthonormal in L²((0,∞),e^{−s}ds) and L_m(0) = 1. For a ≥ 0 and real polynomials f, g let
⟨f,g⟩_a = ∫_a^∞ f(s)g(s)e^{−(s−a)}ds and ‖f‖_a = ⟨f,f⟩_a^{1/2}.

**Statement 1.** Let a ≥ 0, let k ≥ 0 be an integer, let J be any subset of {0,1,…,k−1} (the empty set is allowed), and let r = L_k − Σ_{j∈J}c_jL_j, where the real numbers c_j are chosen such that ⟨r,L_j⟩_a = 0 for all j ∈ J. Then

  r(a)² ≤ ‖r‖_a² .

If a > 0 and J ≠ {0,1,…,k−1}, then r(a)² < ‖r‖_a².

**Statement 1′ (special case).** Let 0 < k_1 < … < k_n be integers, a ≥ 0, and let q_0,q_1,…,q_n be the Gram–Schmidt orthonormalization of L_0,L_{k_1},…,L_{k_n} (in this order) with respect to ⟨·,·⟩_a. Then |q_i(a)| ≤ 1 for i = 0,1,…,n.

**Statement 2.** Let a ≥ 0 and let c_0,…,c_n be real numbers. Then

  ∫_{−a}^∞ ( Σ_{m=0}^n c_m L_{m+1}(s)/L_{m+1}(−a) )² e^{−s}ds ≤ ∫_{−a}^∞ ( Σ_{m=0}^n c_m L_m(s)/L_m(−a) )² e^{−s}ds .

(Note that L_m(−a) ≥ 1.) If a > 0 and (c_0,…,c_n) ≠ 0, the inequality is strict.

**Statement 3.** For a finite positive measure μ on the unit circle 𝕋 = {|z| = 1} with Fourier coefficients μ̂(q) = ∫z̄^q dμ(z), let δ_μ be the formal power series δ_μ(z) = exp(−2Σ_{q≥1}μ̂(q)z^q). For a finite set K of positive integers let

  cost_μ(K) = min{ (Σ_{i≥0}|v_i|²)^{1/2} : v(z) = Σ_{i≥0}v_iz^i, v_0 = 1, and the coefficient of z^k in δ_μ(z)v(z) is 0 for every k ∈ K }.

Let μ = Mδ_ζ be a point mass, M ≥ 0, |ζ| = 1, and let n be the number of elements of K. Then

  cost_μ(K)² ≤ Σ_{q=0}^n E_q², where E_q is the coefficient of z^q in exp(2Mz/(1−z)).

If M > 0, equality holds only for K = {1,2,…,n}.

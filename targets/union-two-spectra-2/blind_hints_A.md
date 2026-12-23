Curated by Paata Ivanisvili

# Level-2 hints for the statements of union-two-spectra-2 (N132), 22 December 2026
Key lemmas, stated without proofs. Open only after a level-1 attempt.

H1 (for S1). If N_{j+1} ≥ QN_j with Q > 2B+1, then k ↦ Σk_jN_j is injective on integer vectors with |k_j| ≤ B. For a vertex v and every
neighbour u of v, r_v = (r_u+r_v) − r_u; so each edge uv gives one pair with difference r_v and one with difference r_u.

H2 (one variable, for S2). For D ∈ ℕ there are b > 0 and γ > 0 such that every real trigonometric polynomial u of degree ≤ D with mean zero satisfies
|∫_0^1e^{itu(θ)}dθ| ≤ (1+bt²‖u‖_2²)^{−γ} for all t ∈ ℝ. (Small t: Taylor; large t: van der Corput and a sublevel estimate for u′; middle range: compactness.)

H3 (for S2). Let p_j(z) = Σ_{1≤|κ|≤D}a_{j,κ}z^κ with coefficients in a finite-dimensional complex Hilbert space, z_j, z′_j independent uniform on the
circle, X = Σ_j(p_j(z_j)−p_j(z′_j)). Then P(‖X‖ ≤ ε) ≤ C(ε/(E‖X‖²)^{1/2})^{γ_1} with C, γ_1 depending only on D. (Reduce to scalar sums with an
independent Gaussian vector; use H2 and a Fourier-analytic concentration inequality.)

H4 (for S2). The same estimate, with constants depending on d and D only, for multilinear forms Σa w_{j_1,κ_1}⋯w_{j_d,κ_d}, j_i ∈ B_i with disjoint blocks
B_1,…,B_d, w_{j,κ} = z_j^κ − (z′_j)^κ, by induction on d with coefficients in larger Hilbert spaces.

H5 (for S2). For independent copies z, z′ of a vector with independent coordinates, a partition into d blocks, and Y^S (S ⊂ [d]) with the coordinates of z′
in the blocks of S and of z elsewhere: E Π_SF(Y^S) ≥ (E F(z))^{2^d} for F ≥ 0. The alternating sum Σ_S(−1)^{|S|}f(Y^S) keeps only the frequencies that meet
every block. Then induct on d (frequencies with exactly d nonzero coordinates against the rest).

H6 (for S3, S4). Let x be uniform on 𝕋, h_j uniform on [0,1/N_j), independent, η_j = Σ_{i>j}h_i, θ_j = N_j(x−η_j) mod 1. Then θ_1,…,θ_n are independent and
uniform, and for every J so are x−η_J, θ_{J+1},…,θ_n. If N_{j+1} ≥ QN_j with Q ≥ 2D+2, replacing e(Σk_jN_jx) by e(Σk_jθ_j) in a function with
spectrum in Σ_{d,D}(N) changes it in L² by at most 2πdD/(Q−1) times its norm.

H7 (for S4). Replace only the digits with index ≥ J. The function is then, for fixed low digits, of the type of S2 with norm² V(x′), and V is the square norm of
a Hilbert-valued exponential sum with at most (2DJ)^d terms, to which Nazarov's form of Turán's lemma applies. Choose J before ε.

H8 (for S5). Incidence graphs of projective planes; S1 and S4 with d = 2, D = 1.

H9 (for S4, S7). For every J ≥ 2, δ ∈ (0,1], ε > 0 and every f with finite spectrum in Σ_{d,D}(N) and ‖f‖ = 1:
μ{|f| ≤ ε} ≤ C_1δ^{1/(4M_J)} + C(2ε/δ^{1/2})^c + (2πdDρ_J)²ε^{−2}, where M_J = (2DJ)^d, ρ_J = max_{j≥J−1}Σ_{i>j}N_j/N_i, C_1 is absolute and C, c are the
constants of S2.

Curated by Paata Ivanisvili

# Statements only (N162, second attack, constructor A2)

For a blind reconstructor. No hint of the proof is given here. Do not open `constructor_A2.md`, `SKETCH_A2.md` or `code_A2/`.
Background that may be used: V. Andrievskii, F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real line*, arXiv:2111.04607 (quoted as [AN]).

## Definitions

- **Convex arc of turning at most θ** (0 ≤ θ < π/2): a set Γ = M({t + ih(t): t ∈ J}), where M is a rigid motion of ℂ, J ⊂ ℝ is a compact interval with more than one point, h: J → ℝ is convex, and all chord slopes (h(v) − h(u))/(v − u), u < v in J, lie in an interval [σ_1, σ_2] with arctan σ_2 − arctan σ_1 ≤ θ. (Corners are allowed.)
- θ_0 := arctan(1/6).
- For q ≥ 1, 0 < τ ≤ 1 and x_0, …, x_q ∈ ℂ with x_j ≠ x_0 for 1 ≤ j ≤ q (this is [AN, (3.1)]),
  I_τ(x_0, …, x_q) := min over all 0 = n_0 < n_1 < … < n_m = q of
  τ^{−m} · ∏_{l=0}^{m−1} ∏_{n_l ≤ j < n_{l+1}} |x_{n_{l+1}} − x_j| / ∏_{j=1}^{q} |x_0 − x_j|.
- K ⊂ ℂ compact and infinite. (x_j)_{j≥0} ⊂ K is **τ-Leja** for K (0 < τ ≤ 1) if |w_j(x_j)| ≥ τ‖w_j‖_K for all j ≥ 1, where w_j(z) = ∏_{i<j}(z − x_i); x_0 ∈ K is arbitrary. L_{k,n} are the fundamental Lagrange polynomials of the nodes x_0, …, x_{n−1}; Λ_n is the Lebesgue constant of interpolation at these nodes on C(K).
- For regular K, g is the Green function of the unbounded component of ℂ∖K with pole at ∞, extended by 0 to the rest of ℂ, and G(δ) := max{g(z): dist(z, K) ≤ 2δ}.

## Theorem A
There is an absolute constant C_0 such that the following holds. Let Γ be a convex arc of turning at most θ_0, 0 < τ ≤ 1, q ≥ 1, x_0, …, x_q ∈ Γ, x_q ≠ x_0, 0 < Δ ≤ D, |x_j − x_0| ≤ D for 1 ≤ j ≤ q, and |x_j − x_0| ≥ Δ for 1 ≤ j ≤ q−1. Then

I_τ(x_0, …, x_q) ≤ C_0 τ^{−3} (D/Δ)^{C_0 + 15 log(1/τ)}.

## Theorem B
Let K be an infinite, regular, compact subset of a convex arc of turning at most θ_0, and let (x_j) be a τ-Leja sequence of K. For n ≥ 1 and δ > 0 put D := diam K and B := C_0 τ^{−3} (D e^{nG(δ)}/(τδ))^{C_0 + 15 log(1/τ)} if D e^{nG(δ)} ≥ τδ, and B := C_0 τ^{−3} otherwise. Then
1. ‖L_{k,n}‖_K ≤ B for 0 ≤ k < n, and Λ_n ≤ nB;
2. |w_n′(x_k)| ≥ ‖w_n‖_K/(D B) for 0 ≤ k < n.
If moreover g(z) ≤ A dist(z, K)^b whenever dist(z, K) ≤ δ_1 (for some A, b, δ_1 > 0; this holds for every uniformly perfect K), then Λ_n ≤ C n^C and |w_n′(x_k)| ≥ C^{−1} n^{−C} ‖w_n‖_K for all n ≥ 1 and 0 ≤ k < n, with C = C(K, τ).

## Corollary (examples)
Polynomial growth of Λ_n for all τ-Leja sequences (all 0 < τ ≤ 1, all starting points) on:
(a) [e^{iβ}, 0] ∪ [0, 1] with π − θ_0 ≤ β ≤ π;
(b) 𝒞 ∪ e^{iβ}𝒞, 𝒞 the middle-third Cantor set, β as in (a);
(c) uniformly perfect compact subsets of polygonal convex arcs of turning ≤ θ_0, and of the graph of h(t) = ε Σ_{k≥1} 2^{−k}|t − r_k| on a compact interval J, (r_k) dense in J, 0 < ε ≤ tan(θ_0/2);
(d) unions of a uniformly perfect subset of [0,1] and one of {2 + te^{iφ}: 0 ≤ t ≤ 1}, 0 < φ ≤ θ_0.

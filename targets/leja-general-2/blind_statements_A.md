Curated by Paata Ivanisvili

# N162: Lebesgue constants of Leja sequences in the plane: Setting and Claims (for a blind reconstruction)

## Setting

**Sets.** K ⊂ ℂ is an infinite compact set, Ω the unbounded component of ℂ∖K, and ∂Ω is the *outer boundary* of K. ‖p‖_K = max_K|p|. cap(K) is the logarithmic capacity. K is *regular* if the Green function g of Ω with pole at ∞ extends continuously by 0 to ℂ∖Ω; then g ≥ 0 denotes the extended function on ℂ. For d > 0 put
 G(d) := max{g(z): dist(z,K) ≤ 2d}.
A compact set F with more than one point is *uniformly perfect* if there is c > 0 such that F ∩ {z: cr ≤ |z−a| ≤ r} ≠ ∅ for all a ∈ F and 0 < r ≤ diam F. (Known, may be used: if the outer boundary of K is uniformly perfect, then K is regular and g(z) ≤ A dist(z,K)^b for dist(z,K) ≤ 1, with constants A ≥ 1, b ∈ (0,1].)

**Sequences.** For a sequence of pairwise different points x_0, x_1, … of K put w_0 = 1, w_m(z) = ∏_{j<m}(z−x_j). Let 0 < τ ≤ 1. The sequence is a *τ-Leja sequence of K* if
 |w_j(x_j)| ≥ τ‖w_j‖_K for all j ≥ 1;
the point x_0 ∈ K is arbitrary. For τ = 1 this is a Leja sequence; then x_j ∈ ∂Ω for all j ≥ 1 by the maximum principle.

**Lebesgue constants.** Λ_n := max_{z∈K} Σ_{k<n}|w_n(z)/((z−x_k)w_n′(x_k))| is the norm of the Lagrange interpolation at x_0,…,x_{n−1} as an operator on C(K).

**Class (P).** The outer boundary Γ of K is the union of finitely many pairwise disjoint sets, each of which is either the boundary of a convex polygon (with interior points), or a polygonal Jordan arc (a simple, non-closed arc consisting of finitely many segments).

**Piecewise C^{1,1} curves.** A *piecewise C^{1,1} Jordan curve* (Jordan arc) is a Jordan curve (a simple, non-closed arc) that consists of finitely many arcs ("sides"), each with an arc-length parametrization whose derivative is Lipschitz continuous up to the end points. Two consecutive sides that do not continue each other in a C^{1,1} way meet in a *corner*; let ω be the angle between the two unit tangent vectors at the corner that point into the two sides. *Without cusps* means 0 < ω < π at every corner. A corner of a Jordan curve is *convex* if its interior angle is ω, i.e. less than π.

## Claims

In all claims n ≥ 2 and 0 ≤ k < n. The constants C may be large; no explicit value and no explicit exponent is claimed.

**Theorem 1.** Let K satisfy (P), 0 < τ ≤ 1. There is a constant C, depending only on K and τ, such that for every τ-Leja sequence of K with x_j ∈ Γ for all j ≥ 1 and for all n ≥ 2:

1. |w_n(z)| ≥ C^{-1}(n^{-1}·min(1,dist(z,{x_0,…,x_{n−1}})))^C‖w_n‖_K for all z ∈ Γ;
2. |w_n′(x_k)| ≥ C^{-1}n^{-C}‖w_n‖_K for 0 ≤ k < n;
3. Λ_n ≤ Cn^C and ‖w_n‖_K ≤ Cn^C cap(K)^n.

**Theorem 1′.** For K with (P), statements 1, 2, 3 of Theorem 1 hold for every τ-Leja sequence of K, 0 < τ ≤ 1; the condition x_j ∈ Γ is not needed (nodes in the interiors of the polygons are allowed, if these belong to K).

**Corollary 2.** Leja sequences with any starting point satisfy Λ_n ≤ Cn^C on: the boundary of a square and the closed square; every convex polygon and its boundary; every bent segment [e^{iβ},0] ∪ [0,1], 0 < β < π; every simple polygonal arc; every finite disjoint union of such sets (closed polygonal regions outside each other).

**Theorem 3.** Statements 1, 2, 3 of Theorem 1 hold (τ-Leja sequences with x_j ∈ Γ for j ≥ 1, C depending only on K and τ) for all K whose outer boundary Γ is a finite union of pairwise disjoint piecewise C^{1,1} Jordan curves with only convex corners and piecewise C^{1,1} Jordan arcs without cusps (for arcs the corners may have any angle ω ∈ (0,π)).

**Theorem 6.** Let Γ be a finite union of pairwise disjoint piecewise C^{1,1} Jordan curves and Jordan arcs without cusps. Let K be compact, let its outer boundary F be contained in Γ, and let g(z) ≤ A dist(z,K)^b for dist(z,K) ≤ 1, with some A ≥ 1, 0 < b ≤ 1 (this holds if F is uniformly perfect). Suppose that every closed curve among the components of Γ that is contained in F has only convex corners. Then there is C, depending only on K, Γ and τ, such that every τ-Leja sequence of K with x_j ∈ F for all j ≥ 1 (automatic for τ = 1) satisfies for n ≥ 2, k < n

- |w_n(z)| ≥ C^{-1}n^{-C}·min(1,dist(z,{x_0,…,x_{n−1}}))·‖w_n‖_K for z ∈ K,
- |w_n′(x_k)| ≥ C^{-1}n^{-C}‖w_n‖_K,
- Λ_n ≤ Cn^C and ‖w_n‖_K ≤ Cn^C cap(K)^n.

(Examples: every uniformly perfect compact subset of the boundary of a convex polygon, of a polygonal arc, of an ellipse.)

**Theorem 4.** For every τ ∈ (0,1] there is a constant C = C(τ), which does not depend on K, with the following property. Let K be a regular compact set with diam K = 1, (x_j) any τ-Leja sequence of K (nodes anywhere in K), n ≥ 2, 0 < d ≤ 1 and nG(d) ≤ 1, and put l := log(en/d). Then

1. |w_n′(x_k)| ≥ e^{−Cl⁸}‖w_n‖_K for all k < n;
2. |w_n(z)| ≥ e^{−Cl⁸}·min(1,dist(z,{x_0,…,x_{n−1}}))·‖w_n‖_K for all z ∈ K;
3. Λ_n ≤ e^{Cl⁸}.

**Corollary 5.** If diam K = 1 and the outer boundary of K is uniformly perfect (or, more generally, g(z) ≤ A dist(z,K)^b for dist(z,K) ≤ 1), then for every τ-Leja sequence of K, n ≥ 3 and k < n
 Λ_n ≤ exp(C log⁸n) and |w_n′(x_k)| ≥ ‖w_n‖_K exp(−C log⁸n),
with C depending only on A, b and τ.

Curated by Paata Ivanisvili

# Statements for the blind reconstruction (centres of convex bodies; domains of revolution; positivity set of eigenfunctions)

For each claim: prove it completely on your own, or refute it, or repair it. Parts A–C are independent of each other. No proof is given here. Published papers may be used (quote theorem numbers); files of this repository about these claims may not be opened (see your instructions).

## Part A
For a convex body K ⊂ ℝ^d (interior not empty) let s(K) be the Steiner point, c(K) the centroid, w̄(K) the mean width, R(K) the circumradius, o(K) the centre of the circumscribed ball. γ_d is the mean width of a segment of length 1 in ℝ^d (γ_2 = 2/π, γ_3 = ½).
**A1.** For every convex body K ⊂ ℝ^d, d ≥ 2: |s(K)−c(K)| < C_d·w̄(K) with C_d = (d−1)/(2(d+1)γ_d), and C_d is best possible.
**A2.** Let d = 2, q(α) = (cos α+(α/2)sin α)/(2+π−2α+4 sin(α/2)) and C = max_{0≤α≤π/2}q(α) = q(α₀) = 0.194512…, α₀ = 0.293771…. For every planar convex body |s(K)−o(K)| ≤ C·w̄(K), with equality exactly for the bodies similar to conv({(±1,0)}∪{(cos θ,sin θ): α₀ ≤ θ ≤ π−α₀}).
**A3.** For every planar convex body |s(K)−c(K)| < (1/6)·diam K, hence |s(K)−c(K)| < R(K)/3, and both constants are best possible.

## Part B
Let d ≥ 3, and let G ⊂ (0,∞)×ℝ be a planar Lipschitz domain (any Lipschitz constant), Ω = {(x′,z) ∈ ℝ^{d−1}×ℝ: (|x′|,z) ∈ G}, Γ an open arc of ∂G whose closure does not meet the axis {ρ = 0}, U = {(x′,z): (|x′|,z) ∈ Γ} ⊂ ∂Ω.
**B1.** Let h be bounded and harmonic in Ω, h = 0 on U (nontangential boundary values; or h continuous up to U), and let ∇h have the nontangential limit 0 at every point of a set E ⊂ U of positive surface measure. Then h = 0. (h need not be invariant under rotations.)

## Part C
Let (Mⁿ,g) be a closed smooth Riemannian manifold, n ≥ 3, f_λ an eigenfunction, Δf_λ+λf_λ = 0, λ ≥ 2. D denotes geodesic balls, ½D the concentric ball with half the radius. The constants depend only on (M,g).
**C1.** Vol({f_λ > 0}∩D) ≥ aλ^{−(3n−4)/8}Vol(D) for all geodesic balls D with {f_λ > 0}∩½D ≠ ∅.
**C2.** Vol({f_λ > 0}∩D) ≥ a(log λ)^{−C}λ^{−(n−2)/4}Vol(D) for the same balls.
(You may use: C. D. Sogge, *Concerning the L^p norm of spectral clusters for second-order elliptic operators on compact manifolds*, J. Funct. Anal. 77 (1988), 123–138; the reduction of eigenfunctions on small balls to solutions of elliptic equations, and the doubling estimate of Donnelly and Fefferman: the doubling index of f_λ on balls is at most C√λ. Known before: λ^{−(n−1)/2}, D. Mangoubi, *Local asymmetry and the inner radius of nodal domains*, Comm. PDE 33 (2008).)

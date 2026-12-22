Curated by Paata Ivanisvili

# Blind statements A — target `skeleton-sphere-pendant` (problem N069)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Part I. An inequality and a Neumann problem on the sphere
Notation: 𝔻 = {|η| < 1}, 𝕋 = ∂𝔻, dA = area measure on ℂ; S² = unit sphere in ℝ³, identified with ℂ ∪ {∞} by stereographic projection, with metric 4|dz|²/(1+|z|²)², area 4π, gradient ∇_S and Laplacian Δ_S.

**Theorem 1.** Let ψ be a nonconstant meromorphic function in 𝔻 (injectivity is not assumed), ρ = |ψ′|²/(1+|ψ|²)² its squared spherical derivative (extended continuously over the poles), and suppose that ∫_𝔻 ρ dA ≤ π/2, i.e. the spherical area of the image, counted with multiplicity, is at most half of the area of the sphere. Then
  |∫_𝔻 (1/η + η̄) ρ(η) dA(η)| < 2 ∫_𝔻 ρ dA.

**Theorem 2.** Let D ⊂ S² be a simply connected domain with |D| ≤ 2π (area at most half of the sphere; nothing else is assumed), Φ : 𝔻 → D a conformal bijection, s_0 ∈ 𝕋, k > 0. Let ϱ dA be the pull-back under Φ of the area measure of S².
(i) There is a real V ∈ C^∞(D), unique up to an additive constant, such that v = V∘Φ belongs to W^{1,1}(𝔻) and
  ∫_𝔻 ∇v·∇ϕ dA = k ∫_𝔻 ϕ ϱ dA − k|D| ϕ(s_0) for all ϕ ∈ C¹(𝔻̄);
it satisfies Δ_S V = −k in D. (Weak form of: Δ_S V = −k, zero normal derivative on ∂D, and a point sink at the prime end s_0 that absorbs the whole flux k|D|.)
(ii) ∇_S V has no zero in D.

**Theorem 2′ (classical form).** Let D ⊂ S² be a Jordan domain with |D| ≤ 2π and a_0 ∈ ∂D; assume that every b ∈ ∂D∖{a_0} has a neighbourhood in which D is, in a smooth chart, the set above the graph of a C^{1,α} function, α = α(b) ∈ (0,1). Let V ∈ C²(D) ∩ C¹(D̄∖{a_0}) be real, Δ_S V = −k in D with a constant k > 0, ∂_n V = 0 on ∂D∖{a_0}, |V(x)| ≤ C(1+|log|x−a_0||) in D. Then ∇_S V has no zero in D.

**Remark (some bound on the area is needed).** For a spherical cap D with |D| > 3π and a_0 ∈ ∂D the solution V has a critical point in D.

## Part II. Skeletons of N points on the sphere
A = {a_1,…,a_N} ⊂ S², N ≥ 2 distinct points, U(x) = Σ_i log|x − a_i|. Then Δ_S U = −N/2 on S²∖A. *Gradient curves* are the trajectories of −∇_S U. A is *Morse–Smale* if all critical points of U are nondegenerate (hence local maxima or saddles) and no gradient curve joins two saddles. For such A: each saddle s has two descending separatrices δ_1(s), δ_2(s), which end at points of A, and two ascending separatrices, which come from local maxima m_1(s), m_2(s). The *skeleton* K_A is the graph embedded in S² whose vertices are the local maxima and whose edges are e_s = (the two ascending separatrices of s) ∪ {s}, joining m_1(s) and m_2(s). It is connected and its faces are the N basins (sets of points whose gradient curve ends at a given a_i). A *loop saddle* is a saddle s whose two descending separatrices end at the same point a; then J_s = δ_1(s) ∪ δ_2(s) ∪ {s,a} is a Jordan curve. deg(m) is the number of ascending separatrices that come from m.

**Theorem 3.** Let N ≥ 2 and let A be Morse–Smale. (a) If s is a loop saddle, each of the two components of S²∖J_s contains a point of A. (b) Every vertex of K_A has degree at least 2.

**Corollary 4 (three points).** Let N = 3. Accept the following facts (proved elsewhere): e_s is an isthmus of K_A if and only if s is a loop saddle; the skeleton of a Morse–Smale configuration of three points is one of the following six maps on the sphere: (1) the figure-eight, one vertex with two loops; (2) the theta graph, two vertices joined by three edges; (3) a digon (two vertices, two parallel edges) with a loop at one of the vertices; (4) the dumbbell, two vertices joined by an edge, with a loop at each; (5), (6) the figure-eight with a pendant edge, inside the face bounded by both loops or inside a face bounded by one loop; and the dumbbell (4) does not occur. Then no skeleton of three points has an isthmus, maps (5) and (6) do not occur, and every skeleton is one of (1), (2), (3).

## What may be used
Carathéodory's theorem and the Kellogg–Warschawski theorem on boundary behaviour of conformal maps; the stable manifold theorem, continuous dependence of trajectories; standard facts on Hardy spaces of the disc (outer functions). All other published theorems with exact hypotheses.

## Not claimed
Nothing for |D| > 2π except the Remark, no optimality of the number 2π; nothing on critical points on ∂D; no statement whether map (3) occurs for three points; no classification for N ≥ 4; no statement on isthmuses for N ≥ 4 beyond Theorem 3(a).

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg (2007), Question 12.6: choose N independent uniform points on the sphere; "Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." Say what Theorem 3 and Corollary 4 contribute, and whether any of the statements is in print.

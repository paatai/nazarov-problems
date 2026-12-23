Curated by Paata Ivanisvili

# Blind statements B — target `skeleton-sphere-general` (problem N069): plane cacti as zero graphs

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone. Do not open any other file of this folder.

## Setting
S² ⊂ ℝ³ is the unit sphere, identified with ℂ ∪ {∞} by stereographic projection; |x−y| is the distance in ℝ³. A *weighted configuration* consists of k ≥ 1 distinct points a_1,…,a_k ∈ S² and integers n_1,…,n_k ≥ 1; N = Σn_j. Its potential is

U(x) = Σ_j n_j log|x−a_j|; in the chart z: U = Σ_{a_j≠∞} n_j log|z−a_j| − (N/2) log(1+|z|²) + const.

If all n_j = 1 (so k = N), we call it a *configuration of N points*.

*Trajectories* are integral curves of −∇U on S²∖{a_1,…,a_k} (the metric does not matter). Off the points a_j, U has negative Laplacian; so its nondegenerate critical points are local maxima or saddles. A saddle s has two *descending separatrices* (trajectories that leave s) and two *ascending separatrices* (trajectories that converge to s for time → +∞). A *saddle connection* is a trajectory that leaves one saddle and converges to a saddle. The weighted configuration is *Morse–Smale* (MS) if all critical points are nondegenerate and there is no saddle connection.

Let it be MS. Then every ascending separatrix comes from a local maximum and every descending separatrix ends at one of the points a_j. The *zero graph* G has the points a_j as vertices and, for every saddle s, the edge formed by s and its two descending separatrices. The *skeleton* K has the local maxima as vertices and, for every saddle s, the edge formed by s and its two ascending separatrices. Both are finite graphs drawn on S². Graphs on S² are *equivalent* if an orientation-preserving homeomorphism of S² maps one onto the other. T_N is the set of the equivalence classes of the skeletons of MS configurations of N points.

A *plane cactus with empty cycles* is a finite connected graph 𝒞 drawn in the plane, without loops, with n ≥ 1 vertices, such that

- the boundary of every bounded face of 𝒞 is a simple closed curve formed by at least three edges of 𝒞, and
- no two different bounded faces have a common edge.

f(𝒞) is the number of its bounded faces. (Examples: a single point; every plane tree, f = 0; a polygon with at least three sides and trees attached outside, f = 1; two triangles with one common vertex, f = 2.) By ℂ ⊂ S² such a graph is also a graph on S².

## Claims

**Claim 1.** Let 𝒞 be a plane cactus with empty cycles with N ≥ 2 vertices. There is an MS configuration of N points (all weights 1) whose zero graph is equivalent to 𝒞. It has exactly 1+f(𝒞) local maxima. Moreover 0 ≤ f(𝒞) ≤ (N−1)/2, and every integer in this range occurs for some 𝒞; so for every integer f with 0 ≤ f ≤ (N−1)/2 the set T_N contains a graph with exactly 1+f vertices.

**Claim 2 (points can be replaced by cacti).** Let (a_j,n_j), 1 ≤ j ≤ k, be an MS weighted configuration with M_0 local maxima and zero graph G_0. For every j with n_j ≥ 2 let 𝒞_j be a plane cactus with empty cycles with n_j vertices. Let ε > 0, and let D_j be the closed disc of radius ε around a_j. Let ε be so small that these discs are disjoint, that they contain no critical point of U, and that every trajectory which meets a circle ∂D_j crosses it there from outside to inside. (This is true for all small ε. So an edge of G_0 meets D_j only if it ends at a_j, and then it enters D_j once for every such end.) Then there is an MS configuration A of N points (all weights 1) such that:

(a) A consists of the points a_j with n_j = 1 and, for every j with n_j ≥ 2, of n_j points in D_j;
(b) A has exactly M_0 + Σ_{n_j≥2} f(𝒞_j) local maxima;
(c) the zero graph of A arises from G_0 by replacing every a_j with n_j ≥ 2 by 𝒞_j. Precisely: the points of A in D_j and the edges of G_A that lie in D_j form a graph which an orientation-preserving homeomorphism of D_j onto a closed disc in the plane maps onto a copy of 𝒞_j in its interior. The other edges of G_A correspond one to one to the edges of G_0; outside the discs D_j each of them lies within distance ε of the corresponding edge of G_0. An edge of G_A that corresponds to an edge of G_0 with an end at a_j ends at a point of A in D_j and reaches it through the unbounded face of 𝒞_j (if n_j ≥ 2); the cyclic order in which these ends enter D_j is that of the ends at a_j.

(It is not claimed at which vertices of 𝒞_j these edges end.)

## What may be used
For MS configurations of N points with M maxima and S saddles (Theorem 1.4 and Propositions 1.5, 1.6 of the project's paper *Skeletons of gravitational allocation for random points on the sphere*; they hold in the same way for weighted configurations, with the number k of the points in place of N in the first formula): S = N+M−2; K and G are connected and are dual to each other, in particular every face of G contains exactly one local maximum; the set of MS configurations is open, and the equivalence classes of K and G are locally constant on it; almost every configuration has only nondegenerate critical points. The stable manifold theorem and its smooth dependence on parameters, the implicit function theorem, the uniformization theorem and the classification of surfaces.

The special case of Claims 1 and 2 in which all 𝒞_j are trees is a verified result of the project and may be used. A proof that does not use it is welcome.

## Not claimed
Nothing about cycles of length two, about cycles with vertices or edges in their interior, or about graphs in which two bounded faces have a common edge; no restriction on the set T_N; no statement on the size of the clusters.

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg (2007), Question 12.6: "Choose N independent points a_1,…,a_N uniformly distributed on the Riemann sphere and consider the gradient flow of the random spherical potential V(z) = Σ_i log|z−a_i| − (N/2) log(1+|z|²). Describe all possible skeletons of the gradient flow on the sphere of the potential V that are realized with positive probability." The claims are partial results on this question. Say whether any of the statements is in print.

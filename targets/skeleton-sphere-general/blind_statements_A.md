Curated by Paata Ivanisvili

# Blind statements A — target `skeleton-sphere-general` (problem N069)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting
S² ⊂ ℝ³ is the unit sphere, identified with ℂ ∪ {∞} by stereographic projection; |x−y| is the distance in ℝ³. A *configuration* is a set A = {a_1,…,a_N} of N ≥ 1 distinct points of S². Its potential is

U(x) = U_A(x) = Σ_i log|x−a_i|; in the chart z: U = Σ_{a_i≠∞} log|z−a_i| − (N/2) log(1+|z|²) + const.

*Trajectories* are integral curves of −∇U on S²∖A (the metric does not matter). Critical points of U that are nondegenerate are local maxima or saddles. A saddle s has two *descending separatrices* (trajectories that leave s) and two *ascending separatrices* (trajectories that converge to s for time → +∞). A *saddle connection* is a trajectory that leaves one saddle and converges to a saddle. A is *Morse–Smale* (MS) if all critical points are nondegenerate and there is no saddle connection.

Let A be MS. Then every ascending separatrix comes from a local maximum and every descending separatrix ends at a point of A. The *skeleton* K_A is the graph drawn on S² with the local maxima as vertices and, for every saddle s, the edge formed by s and its two ascending separatrices. The *zero graph* G_A has the points of A as vertices and, for every saddle s, the edge formed by s and its two descending separatrices. A *map* is a connected finite graph drawn on S² (loops and multiple edges allowed) up to homeomorphisms of S². T_N is the set of maps K_A, where A runs through the MS configurations of N points.

A *plane tree* is a finite tree drawn in the plane, up to orientation-preserving homeomorphisms of the plane; equivalently, a finite tree together with a cyclic order of the edges at every vertex.

**Facts that may be used** (Theorem 1.4, Propositions 1.5, 1.6 and Theorem 1.7 of the project's paper *Skeletons of gravitational allocation for random points on the sphere*, and two companion results): for MS configurations with M maxima and S saddles, S = N+M−2; K_A and G_A are connected and are dual maps (each face of K_A contains exactly one point of A, each face of G_A contains exactly one maximum, each edge of K_A crosses exactly one edge of G_A, at the common saddle); each face of K_A has area 4π/N; the set of MS configurations is open, and the map K_A is locally constant on it; M ≤ 2N−4 for N ≥ 3; every vertex of K_A has degree at least two; T_3 consists of the figure-eight (one vertex, two loops) and the theta graph (two vertices, three edges). Peixoto's theorem on structural stability, the stable manifold theorem and its real-analytic dependence on parameters may be used.

It is *not* known whether almost every configuration of N ≥ 4 points is MS; claims 5 and 6 are therefore formulated without this property.

## Claims

**Theorem 1 (replacing points by trees).** Let a_1,…,a_k be distinct points of S² and n_1,…,n_k positive integers, N = Σ n_j, such that U_0(x) = Σ_j n_j log|x−a_j| is MS (definitions as above, with a_1,…,a_k as the only sinks), with M_0 maxima and zero graph G_0. For every j with n_j ≥ 2 let q_j be a complex polynomial of degree n_j with n_j simple zeros and n_j−1 distinct critical points, none of them a zero, whose critical values have pairwise different arguments modulo 2π. Then the descending trajectories of log|q_j| that start at its critical points form, together with the zeros, a plane tree T(q_j) with n_j vertices. Let A_t be the configuration obtained from (a_j,n_j)_j by replacing each a_j with n_j ≥ 2 by the points t·e^{iφ_j}·b, b a zero of q_j, in the stereographic chart centred at a_j. For all (φ_j) outside a finite union of hyperplanes φ_j = const and all sufficiently small t > 0, the configuration A_t is MS, it has M_0 maxima, and its zero graph is obtained from G_0 by replacing each vertex a_j with n_j ≥ 2 by the tree T(q_j).

**Theorem 2 (one maximum).** For every N ≥ 2 the maps in T_N with exactly one vertex are exactly the duals of the plane trees with N vertices. In particular every plane tree with N vertices is the zero graph of an MS configuration. Consequently |T_N| grows exponentially: for N ≥ 3, C_{N−1}/(4(N−1)) ≤ |T_N| ≤ 12^{3N}, where C_m is the m-th Catalan number.

**Theorem 3 (two maxima).** Let k ≥ 3 and L, R ≥ 0. Let G be a connected plane graph with exactly one cycle Z, where Z has k vertices, and suppose that at every vertex of Z the trees attached to it inside Z have L vertices in total and the trees attached to it outside Z have R vertices in total. Then N = k(L+R+1) and the dual of G belongs to T_N.

**Theorem 4 (two saddles between the same two points).** For every N ≥ 4 there is an MS configuration A of N points such that G_A has two edges joining the same two different points and K_A has a vertex of degree exactly two. Consequently: G_A is a simple graph for every MS configuration of N points if and only if N ≤ 3; and T_N equals the set of duals of the connected simple maps with N vertices if and only if N ≤ 3.

**Theorem 5 (loop saddles).** (a) For every odd N ≥ 13 there is a nonempty open set of configurations A of N points for which U_A has a nondegenerate saddle s whose two descending separatrices end at the same point a of A, and the Jordan curve formed by s, a and these separatrices has exactly (N−1)/2 points of A on each side. (b) There is N_0 such that for every N ≥ N_0 (odd or even) there is a nonempty open set of configurations of N points for which U_A has a nondegenerate saddle whose two descending separatrices end at the same point of A. (If such a configuration is MS, the edge of K_A through s is an isthmus.) For N ≤ 3 no MS configuration has such a saddle.

**Theorem 6 (no restriction on subgraphs).** Let Γ be a finite graph drawn in the plane with piecewise C¹ edges (loops, multiple edges, isolated vertices and disconnected graphs allowed) and m ≥ 0 an integer. There is N_0 such that for every N ≥ N_0 there is a nonempty open set of configurations A of N points for which U_A has nondegenerate local maxima and nondegenerate saddles such that all ascending separatrices of these saddles come from these maxima and the graph formed by them is the image of Γ under a homeomorphism of the plane onto S² minus a point, each face of this graph containing at least m points of A.

**Conclusion on necessary and sufficient conditions.** Known necessary conditions for a map K to be in T_N, N ≥ 3: K has exactly N faces; K has at most 2N−4 vertices; every vertex of K has degree at least two. These conditions, even together with "K has no isthmus", are not sufficient: for N = 3 the map with two vertices joined by two edges and with a loop at one of the two vertices satisfies all of them and is not in T_3. (The equality of the areas of the faces is no additional restriction on the map.) On the other hand "no isthmus" cannot be proved to be necessary for all N by any argument that applies to all configurations with nondegenerate saddles (Theorem 5).

## What may be used for Theorems 5(b) and 6
Companion results in the plane. (P1) There is an entire function g such that log|g| − ½|z|² has a nondegenerate saddle whose two descending separatrices end at the same simple zero of g. (P2) For every Γ and m as in Theorem 6 there are an entire function g and ϱ, η > 0 such that for every entire function f with sup_{|z|≤ϱ}|f−g| < η the function log|f| − ½|z|² has in |z| < ϱ nondegenerate local maxima and nondegenerate saddles, the ascending separatrices of these saddles all come from these maxima, the graph formed by them is equivalent to Γ under an orientation-preserving homeomorphism of the plane, and each of its bounded faces contains at least m zeros of f.

## Not claimed
No complete description of T_N for N ≥ 4; nothing about the density of MS configurations; no smallest N for Theorem 5; no statement about the maps in T_N with M = 2N−4. Numerical evidence for N = 4 is reported in the constructor's file and is not part of the claims.

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg (2007), Question 12.6: "Choose N independent points a_1,…,a_N uniformly distributed on the Riemann sphere and consider the gradient flow of the random spherical potential V(z) = Σ_i log|z−a_i| − (N/2) log(1+|z|²). Describe all possible skeletons of the gradient flow on the sphere of the potential V that are realized with positive probability." The companion paper asks (Question 10.3): "For which N ≥ 3 is the zero graph G_A simple for every Morse–Smale configuration of N points? For which N is T_N equal to the set of duals of connected simple maps on N vertices?" Say which parts are answered, and whether any of the statements is in print.

Curated by Paata Ivanisvili

# Constructor A — target `skeleton-sphere-general` (problem N069): which skeletons occur for N points on the sphere

Started 01:00 PT, finished 02:21 PT, December 22, 2026. Status: claimed, audit pending.

## 1. Result box

Notation as in `blind_statements_A.md` (configurations A of N points, potential U_A, Morse–Smale = MS, skeleton K_A, zero graph G_A, set of types T_N).

> **Theorem 1 (replacing points by trees).** If a configuration of points a_j with positive integer weights n_j, Σn_j = N, is MS, then every point a_j with n_j ≥ 2 can be replaced by a small cluster of n_j points, the zeros of a scaled and rotated polynomial q_j, so that the new configuration of N points is MS, has the same number of maxima, and its zero graph arises from the old one by replacing a_j by the plane tree T(q_j).
>
> **Theorem 2 (one maximum: complete answer for every N).** The one-vertex maps in T_N are exactly the duals of the plane trees with N vertices.
>
> **Theorem 3 (two maxima).** Every plane graph with one cycle Z, |Z| = k ≥ 3, whose cycle vertices all carry the same number L of vertices inside and the same number R of vertices outside, is the zero graph of an MS configuration of N = k(L+R+1) points.
>
> **Theorem 4 (answer to Question 10.3 of the sphere paper).** For every N ≥ 4 there is an MS configuration with two saddles joining the same two points of A and with a vertex of degree exactly two in the skeleton. Hence the zero graph is simple for every MS configuration of N points if and only if N ≤ 3, and T_N is the set of duals of connected simple maps with N vertices if and only if N ≤ 3.
>
> **Theorem 5 (loop saddles).** For every odd N ≥ 13, and for all sufficiently large N, there is a nonempty open set of configurations with a nondegenerate saddle both of whose descending separatrices end at the same point of A. For N ≤ 3 there is none among MS configurations.
>
> **Theorem 6 (no restriction on subgraphs).** Every finite plane multigraph occurs as a subgraph of the skeleton, with at least m points of A in every face, for all N ≥ N_0(Γ,m), on a nonempty open set of configurations.
>
> **Conclusion.** The natural necessary conditions — N faces, at most 2N−4 vertices, all degrees at least two — are not sufficient, even together with "no isthmus": the digon with a loop fails for N = 3. And "no isthmus", "3-edge-connected" are not necessary for large N (respectively for every N ≥ 4). So the conjecture "the listed conditions are also sufficient" is false as stated, and no list of T_N by these local conditions is possible.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorem 1 | [proved], §4 |
| Theorem 2 | [proved] from Theorem 1 and Lemma 5.1, §5 |
| Theorem 3 | [proved], §6 |
| Theorem 4 | [proved], §7; the case N ≤ 3 uses the companion target `skeleton-sphere-three` |
| Theorem 5(a) | [proved], §8 |
| Theorem 5(b), Theorem 6 | [proved] from planar companion results (targets `skeleton-topology-2`, Theorem 3(b), and `skeleton-configurations`, Theorem 3), §9 |
| Necessary conditions, failure of sufficiency at N = 3 | [proved] in companion targets, collected in §10 |
| List of 14 types seen for N = 4 | [numerical], §11 |
| Loop saddle for some even N with explicit size; MS property in Theorem 5 | not claimed |
| Description of T_N for N ≥ 4 | open, §13 |

Facts used from the paper `paper/sphere-skeletons` (verified): Theorem 1.4 (structure, duality), Proposition 1.6 (openness, local constancy), the real-analytic splitting function of the proof of Corollary 3.2. Facts used from companion targets under review: degree ≥ 2 (`skeleton-sphere-pendant`, Theorem 3; used only in §10); T_3 (`skeleton-sphere-three`; used only for N = 3). Theorems 1, 2, 3, 5(a) and the part N ≥ 4 of Theorem 4 (two parallel edges and a vertex of degree exactly two) do not depend on them.

## 3. Conventions and standard facts

**3.1. Weighted configurations.** Let a_1,…,a_k ∈ S² be distinct, n_1,…,n_k > 0 real, n = Σn_j. Put U(x) = Σ_j n_j log|x−a_j|. In the chart z, U = Σ_{a_j≠∞} n_j log|z−a_j| − (n/2)log(1+|z|²) + const. Trajectories do not depend on the conformal metric, so we use the Euclidean metric of the chart. We call "descending flow" the flow of −∇U and "ascending flow" the flow of ∇U. Off the points,

(3.1) ΔU = −2n/(1+|z|²)² < 0 in the chart.

So there is no local minimum, a nondegenerate critical point is a maximum or a saddle, and if at a critical point U_{ee} ≥ 0 for a unit vector e, then the second derivative in the orthogonal direction is negative. Near a_j, in the stereographic chart centred at a_j, U = n_j log|z| + h with h real-analytic near 0. If φ = Π_j|x−a_j|², then −φ∇U extends to a real-analytic vector field on S², for which the a_j are hyperbolic sinks with linear part a negative multiple of the identity; it depends real-analytically on the positions a_j as well. The definitions of MS, G and "descending/ascending separatrix" (of a saddle: the trajectories of −∇U that leave it, respectively converge to it) are as for weights 1. An MS weighted configuration has finitely many critical points, each descending separatrix ends at some a_j, each ascending separatrix comes from a maximum. Multiplying all weights by a constant changes nothing.

**3.2. Directions at a point.** In the chart centred at a_j write z = re^{iθ}. Along a descending trajectory near 0,

(3.2) dθ/dr = (h_θ/r)/(n_j + r h_r),

and h_θ/r = −h_x sinθ + h_y cosθ. The right side is real-analytic in (r,θ) up to r = 0 and bounded by a constant C. Hence for each direction θ_0 exactly one descending trajectory arrives at a_j with direction θ_0, all trajectories near a_j are of this kind, and the angle at radius r differs from θ_0 by at most Cr. The *arrival direction* depends continuously on the trajectory and on parameters.

**3.3. Stability.** Let U_t → U_0 be such that the vector fields −φ_t∇U_t converge in C¹ on S² (or on the compact set under consideration). (S1) If a descending trajectory of U_0 from x_0 ends at a_j, then descending trajectories of U_t from points near x_0 end at the point of A_t near a_j, for t near 0; if an ascending trajectory of U_0 from x_0 converges to a nondegenerate maximum, the same holds for U_t with the maximum of U_t near it. (S2) A nondegenerate critical point has a unique continuation, and its local separatrices depend continuously (real-analytically if the data do) on t. This is the persistence of hyperbolic sinks, sources and saddles.

**3.4. Flux.** Let D be a component of the complement of a Jordan curve J which consists of finitely many critical points, points a_j and trajectories joining them. Let α_j ∈ [0,2π] be the angle of D at a_j ∈ J. Then

(3.3) (n/2)·Area(D) = 2π Σ_{a_j∈D} n_j + Σ_{a_j∈J} n_j α_j.

*Proof.* On S², Δ_S U = −n/2 off the points. Apply Green's formula on D minus discs of radius r → 0 around the points a_j; the normal derivative of U vanishes along trajectories, and the outward flux of ∇U through a circular arc of angle α around a_j is n_jα + O(r). ∎

**3.5. A degenerate saddle.** Let V be real-analytic near 0 ∈ ℝ², ∇V(0) = 0, V_xx(0) < 0, V_xy(0) = V_yy(0) = 0, and suppose that on a centre manifold x = ξ(y) of the ascending flow the reduced flow is y' = ay³+O(y⁴) with a > 0. By the reduction principle (Pliss; Shoshitaishvili) the ascending flow near 0 is topologically conjugate to x' = −x, y' = y³. So, in a small neighbourhood of 0, the points whose ascending trajectory stays there and converges to 0 form one curve W^{ss}; this is the strong stable manifold, a real-analytic curve tangent to the x-axis. The points whose descending trajectory stays there and converges to 0 form one curve W^c, which consists of 0 and two trajectories and is tangent to the y-axis.

## 4. Theorem 1

**4.1. Polynomials.** Let q be a polynomial of degree n ≥ 2 with

(T) n simple zeros; n−1 distinct critical points w, none a zero; the numbers arg q(w) mod 2π pairwise different.

We may take q monic (rotate and scale the variable; this changes neither (T) nor the conclusions). Along a trajectory of log|q| the argument of q is constant and |q| is strictly monotone. The critical points of log|q| off the zeros are the critical points w of q; they are simple since there are n−1 of them, so they are nondegenerate saddles.

**Lemma 4.1.** (a) The descending separatrices of w are the two lifts, starting at w, of the segment from q(w) to 0; they end at zeros of q. The ascending separatrices are the two lifts of the ray {sq(w): s ≥ 1}; they tend to ∞ with asymptotic directions φ satisfying nφ ≡ arg q(w) (mod 2π). The set D(q) of all these directions has exactly 2(n−1) elements. (b) For φ ∉ D(q) there is exactly one descending trajectory which comes from ∞ with asymptotic direction φ; it ends at a zero v_q(φ) of q, and v_q is locally constant on the complement of D(q). (c) The zeros and the descending separatrices form a plane tree T(q) with n vertices. (d) Let b be a zero with edges e_1,…,e_d at b in counterclockwise order, let w_i be the critical point on e_i and θ_i = arg q(w_i). Then θ_1,…,θ_d are different and in counterclockwise order on the circle. The complement of D(q) in ℝ/2πℤ consists of 2(n−1) arcs, which correspond to the corners of T(q) (pairs of consecutive edges at a vertex); v_q equals b on the arc of the corner (e_i,e_{i+1}) at b, and the length of this arc is (θ_{i+1}−θ_i mod 2π)/n, with 2π instead of θ_{i+1}−θ_i if d = 1. The counterclockwise order of the arcs is the order in which the corners are met when one goes around the tree counterclockwise.

*Proof.* (a) A lift of the half-open segment starting at w cannot meet another critical point w', because then arg q(w') = arg q(w); so it can be continued and converges to a zero, where q is a local homeomorphism. Similarly the lifts of the ray do not meet critical points and leave every compact set, since q is proper. For |z| large q(z) = z^n(1+O(1/|z|)), so arg z tends to a limit φ with nφ ≡ arg q(w). In a neighbourhood of ∞, q is an n-fold covering of a neighbourhood of ∞, whose n sheets over a ray are distinguished by the asymptotic direction. So the two ascending separatrices of w, being different, have different directions, and separatrices of different w have different directions because the arguments differ. (b) is proved in the same way: the lift of the ray of argument nφ with asymptotic direction φ does not meet a critical point, because a critical point w on it would make it coincide near ∞ with an ascending separatrix of w. Local constancy is (S1). (d) Near b, q is an orientation-preserving homeomorphism, and e_i starts as the lift of the ray of argument θ_i; this gives the first statement. The branch g_b of q^{−1} with g_b(0) = b extends along every ray {se^{iθ}} as long as no critical point is met; the first critical point met on such a lift lies on an edge at b. So g_b is defined and univalent on ℂ minus the d slits {sq(w_i): s ≥ 1}, and its image is the basin of b for the descending flow of log|q|. Near ∞ this slit plane consists of d sectors of openings θ_{i+1}−θ_i, and g_b maps them to neighbourhoods of ∞ in sectors of openings (θ_{i+1}−θ_i)/n, bounded by ascending separatrices of w_i and w_{i+1}. The image of the i-th sector lies between the edges e_i and e_{i+1} at b. (c) The two descending separatrices of w are lifts of the same segment, so they end at different zeros, because q is injective near a zero. So the n−1 edges and n vertices form a plane graph without loops. If it contained a cycle with bounded side D, then (3.3) for the harmonic function log|q| would read 0 = 2π#(zeros in D) + Σ(angles of D at the zeros on the cycle); but these angles are positive, since different edges at b have different directions at b. So the graph is a forest with n vertices and n−1 edges, a tree. The order statement in (d) follows, since the sector at ∞ belonging to a corner is joined to the corner inside the basin, and these connections for different corners are disjoint and do not meet the tree. ∎

**4.2. The configurations A_t.** Let (a_j,n_j) be an MS weighted configuration with integer weights, U_0 its potential, Θ_j the finite set of arrival directions at a_j of the descending separatrices of U_0. For n_j ≥ 2 let q_j satisfy (T). For φ_j ∈ ℝ/2πℤ such that

(4.1) (φ_j + D(q_j)) ∩ Θ_j = ∅,

which excludes finitely many φ_j, let A_t be as in the statement. In the chart centred at a_j,

(4.2) U_{A_t}(z) = log|q_j(e^{−iφ_j}z/t)| + h_t(z) + const,

where h_t is real-analytic in |z| ≤ 2r_0 and converges in C² to h_0, the function h of 3.1 for a_j (h_t collects the other points and −(N/2)log(1+|z|²)).

**Lemma 4.2 (critical points).** For small t all critical points of U_{A_t} are nondegenerate. They are: one near each critical point of U_0, of the same type; and n_j−1 saddles in the disc of radius O(t) around each a_j with n_j ≥ 2, one near each point te^{iφ_j}w, w a critical point of q_j.

*Proof.* Outside the discs |z| < r_0 around the a_j, U_{A_t} → U_0 in C²; this gives the first kind. Choose r_0 so small that these discs with radius 2r_0 are disjoint, contain no critical point of U_0, and |z||∇h_t| < n_j/4 there, and R so large that |wq_j'(w)/q_j(w) − n_j| < n_j/4 for |w| ≥ R. Then for Rt ≤ |z| ≤ 2r_0

(4.3) |z|∂_{|z|}U_{A_t} ≥ n_j/2 > 0,

so there is no critical point in this annulus and descending trajectories cross its circles inward. In |z| ≤ Rt put w = e^{−iφ_j}z/t; then U_{A_t} = log|q_j(w)| + h_t(te^{iφ_j}w) + const, and the second summand has w-derivatives of order ≤ 2 of size O(t). So −|q_j|²∇_wU converges in C¹(|w| ≤ R) to −|q_j|²∇log|q_j|, whose zeros are n_j hyperbolic sinks and the n_j−1 nondegenerate saddles, all in |w| < R. ∎

**Lemma 4.3 (the annulus).** Let R' ≥ R, r_1 ≤ r_0. If a trajectory of U_{A_t} crosses the annulus R't ≤ |z| ≤ r_1, its argument changes in between by at most C(1/R'+r_1), where C does not depend on t, R', r_1.

*Proof.* With z = re^{iθ}, |∂_θU_{A_t}| ≤ C(t/r + r), because ∂_θlog|q_j(w)| = −Im(wq_j'(w)/q_j(w)) = O(1/|w|) and ∂_θh_t = O(r). With (4.3), |dθ/dr| = |U_θ|/(r·rU_r) ≤ (2C/n_j)(t/r²+1). Integrate over [R't, r_1]. ∎

**4.3. Proof of Theorem 1.** We follow all separatrices of U_{A_t} for small t.

(i) *Descending separatrices of the new saddles.* In the w-plane they converge to those of log|q_j|, which end at zeros of q_j inside |w| < R. By (S1) and (S2) they end at the corresponding points of the cluster, for small t. So the n_j points and these n_j−1 saddles form a copy of T(q_j).

(ii) *Ascending separatrices of the new saddles.* Let φ ∈ D(q_j) be the asymptotic direction of such a separatrix for log|q_j|, and φ* = φ_j+φ, which is not in Θ_j. Let I be a closed arc of directions with φ* in its interior and I ∩ Θ_j = ∅. By 3.2 each θ ∈ I is the arrival direction of one trajectory γ_θ of U_0. Followed backward (ascending), γ_θ converges to a critical point of U_0, and this is not a saddle since θ ∉ Θ_j; so it is a maximum. If r_1 is small, the set P of the points of |z| = r_1 on the γ_θ, θ ∈ I, contains all points of |z| = r_1 whose argument differs from φ* by at most δ, for some δ > 0 that does not depend on r_1. Choose R' large and r_1 small with C(1/R'+r_1) < δ/2, and such that the separatrix of log|q_j| in question crosses |w| = R' at an argument within δ/4 of φ. For small t the separatrix of U_{A_t} crosses |w| = R' within δ/2 of that argument (S2), then crosses the annulus, and by Lemma 4.3 it reaches |z| = r_1 at a point of P. On |z| ≥ r_1 and outside the other discs U_{A_t} → U_0 in C²; ascending trajectories do not enter the discs |z| < r_1 around the a_i, by (4.3) (for n_i = 1 the same inequality holds trivially near a_i). P is compact, so by (S1) for all small t the ascending trajectories of U_{A_t} from points of P converge to maxima.

(iii) *Ascending separatrices of the old saddles* come from maxima for U_0; they do not enter the discs, so this persists by (S1).

(iv) *Descending separatrices of the old saddles.* Let such a separatrix for U_0 arrive at a_j with direction θ ∈ Θ_j. If n_j = 1, (S1) applies. Let n_j ≥ 2. By (4.1), θ−φ_j ∉ D(q_j); let I' be a closed arc in the complement of D(q_j) with θ−φ_j in its interior. For R' large, the points of |w| = R' whose argument is within δ' of θ−φ_j, for a suitable δ' > 0, lie on descending trajectories of log|q_j| with asymptotic directions in I', which end at b = v_{q_j}(θ−φ_j). For small r_1 and small t the separatrix of U_{A_t} reaches |z| = r_1 within Cr_1+δ'/4 of the argument θ; by Lemma 4.3 it reaches |w| = R' within δ' of the argument θ−φ_j (R' large, r_1 small); by compactness and (S1) it ends at te^{iφ_j}b for small t.

By (i)–(iv) every ascending separatrix comes from a maximum, so there is no saddle connection, and A_t is MS by Lemma 4.2. The number of maxima is that of U_0. By (i) and (iv) the zero graph is obtained from G_0 by replacing a_j by T(q_j): an edge that arrives at a_j in the direction θ is attached to the vertex v_{q_j}(θ−φ_j) in the corner of T(q_j) that belongs to the arc of the complement of D(q_j) containing θ−φ_j (Lemma 4.1(d)); edges attached to the same corner keep their order. ∎

## 5. Theorem 2: all plane trees

**Lemma 5.1.** Let T be a plane tree with n ≥ 2 vertices. To every edge e let ρ_e > 0 and θ_e ∈ ℝ/2πℤ be given such that the θ_e are pairwise different and, at every vertex, the counterclockwise order of the edges is the counterclockwise order of their arguments θ_e on the circle. Then there is a polynomial q of degree n with property (T) and an orientation-preserving homeomorphism of the plane which maps T onto T(q), such that q(w_e) = ρ_e e^{iθ_e} for the critical point w_e on the image of e.

*Proof.* For every vertex v take a copy ℂ_v of ℂ, slit along the closed rays L_e = {sρ_ee^{iθ_e}: s ≥ 1} for the edges e at v; they are disjoint and do not contain 0. For every edge e = vv' glue the left side of L_e in ℂ_v to the right side of L_e in ℂ_{v'} and the right side to the left side, identifying points with the same value. The result X is a connected surface with a continuous map π: X → ℂ, the value; near the end point of L_e it is a two-sheeted branched covering, elsewhere a local homeomorphism; π is proper and n-to-one off the branch points. We use the complex structure that makes π holomorphic.

X is homeomorphic to the plane, by induction on n: for n = 1 this is clear. Let v be a leaf of T, e = vv' its edge, and X' the surface for T without v. The plane, cut open along a properly embedded closed ray, is a closed half-plane, whose boundary line consists of the two sides of the ray. X arises by glueing X' cut open along L_e ⊂ ℂ_{v'} with ℂ_v cut open along L_e along their boundary lines, and two closed half-planes glued along their boundaries form a plane.

So X has one end, and E = π^{−1}({|p| > ϱ}), ϱ > max ρ_e, is a connected n-fold covering of {|p| > ϱ}, hence conformally a punctured disc. Adding a point we get a compact Riemann surface homeomorphic to the sphere; so X is conformally ℂ, and π becomes a polynomial q of degree n. Its zeros are the n points b_v = 0 ∈ ℂ_v, all simple. Its critical points are the n−1 end points w_e of the slits, all simple, with values ρ_ee^{iθ_e}. So (T) holds. The descending separatrices of log|q| at w_e are the segments from ρ_ee^{iθ_e} to 0 in ℂ_v and in ℂ_{v'}, which do not meet the other slits as the arguments are different. So T(q) has exactly the edges b_vb_{v'}, e = vv' ∈ E(T), and their cyclic order at b_v is that of the arguments θ_e, since q is an orientation-preserving local homeomorphism at b_v. Two plane trees with an isomorphism that preserves the cyclic orders at the vertices are equivalent under an orientation-preserving homeomorphism of the plane. ∎

Arguments as in the lemma exist for every plane tree: choose them for the edges at a root, then successively for the edges at the other vertices v, where the argument of the edge towards the root is already given and the others are chosen in the prescribed cyclic order, avoiding the finitely many values used before.

**Proof of Theorem 2.** Let T be a plane tree with N ≥ 2 vertices. The potential U_0 = N log|x−a_1| of a single point with weight N has, in the chart centred at a_1, |z|∂_{|z|}U_0 = N/(1+|z|²) > 0, and near ∞, with ζ = 1/z, U_0 = −(N/2)log(1+|ζ|²)+const. So its only critical point is a nondegenerate maximum, and it is MS; its zero graph is one vertex. With q from Lemma 5.1 for T, Theorem 1 gives an MS configuration of N points with one maximum and zero graph T. Its skeleton is the dual of T.

Conversely let A be MS with one maximum. Then S = N−1, and G_A is a connected graph with N vertices and N−1 edges, that is, a tree. A tree drawn on S² has one face; removing a point of this face we may regard it as a plane tree. ∎

*Number of types.* Plane trees with N vertices and a distinguished edge end (rooted plane trees) are counted by the Catalan number C_{N−1}; a plane tree has at most 2(N−1) edge ends, and a homeomorphism of the sphere may reverse the orientation. So for N ≥ 3 there are at least C_{N−1}/(4(N−1)) types with one vertex. On the other hand a type is a map with S ≤ 3N−6 edges, and the number of maps with S edges and a distinguished oriented edge (and orientation) is 2·3^S(2S)!/(S!(S+2)!) ≤ 12^S (Tutte). So |T_N| ≤ Σ_{S≤3N−6}12^S ≤ 12^{3N}.

For N = 4 the plane trees are the path and the star; these two are Theorem 1.9(c),(d) of the sphere paper. For N ≥ 5 there are others, for example the tree with degrees 3,2,1,1,1 for N = 5.

## 6. Theorem 3: two maxima

**6.1. The base.** Let k ≥ 3, m ≥ 1, N = km, r > 0, and put weights m at the points a_j = re^{2πij/k}, j = 0,…,k−1:

U_0 = m log|z^k−r^k| − (N/2)log(1+|z|²).

A point z ≠ 0, ∞, a_j with |z| = ρ is critical iff mkz^k/(z^k−r^k) = Nρ²/(1+ρ²), that is, z^k = −ρ²r^k, that is, ρ = ρ_0 := r^{k/(k−2)} and z^k = −ρ^k. So there are exactly k such points s_j = ρ_0e^{iπ(2j+1)/k}. The points 0 and ∞ are nondegenerate maxima, since U_0 = const − (N/2)|z|² + O(|z|³) near 0 (k ≥ 3), and the reflection z ↦ 1/z̄ changes r to 1/r. On the ray through s_j,

(6.1) ρ∂_ρU_0 = N(ρ^k/(ρ^k+r^k) − ρ²/(1+ρ²)) = Nρ²(ρ^{k−2}−r^k)/((ρ^k+r^k)(1+ρ²)).

So ∂_ρ²U_0(s_j) > 0. The mixed derivative vanishes by reflection symmetry in the ray, and the tangential second derivative is negative by (3.1). So s_j is a nondegenerate saddle; its ascending separatrices run along the ray to 0 and to ∞ (which means: they come from these maxima). Its descending separatrix that starts counterclockwise stays in the open sector between the invariant rays through s_j and a_{j+1}; the only possible limit points in the closed sector are a_{j+1} and s_j, and s_j is excluded because U_0 decreases. So it ends at a_{j+1}; similarly the other one ends at a_j. Hence U_0 is MS with two maxima, and its zero graph is a cycle J through a_0,…,a_{k−1}, which separates 0 from ∞, since it meets the ray through s_0 only at s_0, transversally.

**6.2. The angles.** Let D be the side of J that contains 0. By the symmetries, D has the same angle 2πx at every a_j, x = x(r) ∈ [0,1], and the two arrival directions at a_j are symmetric with respect to the ray through a_j. By (3.3), (N/2)Area(D) = km·2πx, so Area(D) = 4πx, and 0 < x < 1. x(r) is continuous (3.2). For r < 1 and |z| = r, z ≠ a_j, we have Re(z^k/(z^k−r^k)) = 1/2, so |z|∂_{|z|}U_0 = N(1/2 − r²/(1+r²)) > 0; as ρ_0 < r, the descending separatrices of the s_j stay in |z| ≤ r; so D ⊂ {|z| < r} and x ≤ r²/(1+r²). Hence x(r) → 0 as r → 0, and x(1/r) = 1−x(r) → 1. So *x(r) takes every value in (0,1)*.

**6.3. Proof of Theorem 3.** Let G, Z, L, R be as in the theorem, m = L+R+1, N = km. If m = 1, G is the cycle and 6.1 with m = 1 gives the claim. Let m ≥ 2. Choose r with L < x(r)m < L+1. Let v_0,…,v_{k−1} be the vertices of Z in counterclockwise order and T_j the plane tree formed by v_j and the trees attached to it; it has m vertices. The two edges of Z at v_j lie in corners c, c' of T_j at v_j (possibly c = c'). Seen from v_j, they divide the directions into an inner side, on which L vertices of T_j hang, and an outer side with R vertices.

We choose the lengths of the arcs at infinity of a polynomial q_j with T(q_j) = T_j (Lemma 4.1(d)). At a vertex different from v_j give the corners arbitrary positive lengths with sum 2π/m. At v_j, the two edges of Z cut the corners into *parts*; the parts on the inner side get positive lengths with sum α = 2π(xm−L)/m, the parts on the outer side get positive lengths with sum α' = 2π(L+1−xm)/m. Then α, α' > 0, α+α' = 2π/m. The length of a corner is the sum of the lengths of its parts. Multiplying all lengths by m we get openings of the corners with sum 2π at every vertex, which determine arguments θ_e of the edges of T_j up to a common additive constant, with the right cyclic order at each vertex. They are pairwise different for a generic choice: for two edges e ≠ e' consider the first vertex u on the path in T_j from e to e' (u is an end of e); θ_{e'}−θ_e is a sum of contributions of the vertices on the path, and that of u is the sum of the lengths, times m, of the corners between e and the next edge of the path. If u ≠ v_j, these corners are a nonempty proper subset of all corners at u, so this contribution is not constant. If u = v_j, then the edges e and the next edge g both start at v_j. If both are on the inner side, the parts between them are a nonempty proper subset of the inner parts (the parts next to the edges of Z are on both ends), or its complement together with all outer parts; if e is inner and g outer, the inner parts between them on one side are a nonempty proper subset of the inner parts. In all cases (also with "inner" and "outer" exchanged) the contribution is a nonconstant affine function of the lengths. So for each pair e ≠ e' equality of arguments holds only on a closed set without interior points in the (open) set of admissible lengths, and a generic choice avoids all of them.

Lemma 5.1 gives q_j with T(q_j) = T_j and these arguments. On the circle at infinity, start at the point of the arc of c that divides it into its inner and outer part according to the position of the first edge of Z, and go around on the inner side until the corresponding point of the arc of c'. On the way we pass the inner parts at v_j, of total length α, and all arcs of the L inner vertices, each vertex with total length 2π/m. So the length of this way is α+2πL/m = 2πx. This is the angle of D at a_j. Therefore there is φ_j such that rotation by φ_j moves these two points, which are interior points of arcs of the complement of D(q_j), to the two arrival directions at a_j, the inner side corresponding to D. So (4.1) holds, and Theorem 1 gives an MS configuration of N points whose zero graph is obtained from the cycle J by replacing each a_j by T_j, with the edges of the cycle attached to v_j in the corners c, c'. This is G. ∎

*Remark.* For L = R = 0 this is the dipole of the sphere paper. The hypothesis on L and R is an area condition: each side of Z must have the area that belongs to its vertices, up to the parts of the basins of the cycle vertices. Every plane graph with one cycle of length at least three is contained in a graph G as in the theorem with the same cycle (attach further vertices of degree one). For cycles of length 3 with other distributions, for example a triangle with one pendant edge (N = 4), the base has to be replaced by a less symmetric one; that map was seen numerically (§11).

## 7. Theorem 4: two saddles between the same two points

**7.1. The family.** Let N ≥ 4, k = ⌊N/4⌋, w = (N−4k)/k ∈ [0,3], n = 4+w = N/k ∈ [4,7]. For ν ∈ ℝ, κ ∈ ℂ∖{0} let

p(z) = 1 − 2νz² + κz⁴, V = V_{κ,ν} = log|p(z)| − (n/2)log(1+|z|²).

If p has four different zeros, V is the potential of weights 1 at these zeros and weight w at ∞ (no point at ∞ if w = 0). We first construct an MS configuration with these weights near V_{κ_0,n/4}; all weights are then multiplied by k and Theorem 1 is applied. V(−z) = V(z), and V(z̄) = V(z) for real κ. In §7 only 4 ≤ n < 8 is used.

**7.2. The base: ν = n/4, κ = κ_0 > 0 large.** Put ρ = |z|² and

f(ρ) = (n−4)κ_0ρ² − (4κ_0+n(n−2)/2)ρ + 2n.

On the real axis P(ρ) := p(x) = 1−(n/2)ρ+κ_0ρ², ρ = x², and on the imaginary axis p(iy) = 1+(n/2)ρ+κ_0ρ² with ρ = y². From x∂_xV = Re(zp'/p) − nρ/(1+ρ) one computes

(7.1) xV_x(x,0) = −ρf(ρ)/(P(ρ)(1+ρ)), yV_y(0,y) = ρ²(4κ_0 − n(n−2)/2 − (n−4)κ_0ρ)/(p(iy)(1+ρ)).

*Assumptions on κ_0:* κ_0 > (n−2)²/4, and, if n > 4, the larger zero ρ_3 of f satisfies ρ_3 > 8/n. The second one holds for all large κ_0: f(κ_0^{−1/2}) = 3n−4−4√κ_0−n(n−2)/(2√κ_0) < 0 (put √κ_0 = (n−2)σ/2, σ > 1: this equals 3n−4−2(n−2)σ−n/σ, which is 0 for σ = 1 and has derivative −2(n−2)+n/σ² < 4−n ≤ 0). Since f(0) = 2n > 0, f has exactly one zero ρ_1 in (0,κ_0^{−1/2}), and, for n > 4, exactly one zero ρ_3 > κ_0^{−1/2}; no other zeros. Dividing f(ρ_3) = 0 by κ_0ρ_3 and using κ_0ρ_3 > √κ_0 we get ρ_3 → 4/(n−4) as κ_0 → ∞, and 4/(n−4) > 8/n because n < 8.

As (n−2)/2 ≥ n/4, we have κ_0 > n²/16, so P > 0, and the zeros of p are ±z_0, ±z̄_0 with z_0 = κ_0^{−1/4}e^{iϕ_0/2}, cos ϕ_0 = n/(4√κ_0) ∈ (0,1); z_0 lies in the open first quadrant 𝒬.

**Lemma 7.1.** (a) The critical points of V in ℂ are 0, ±x_1, and for n > 4 also ±x_3 and ±iy_4, where x_1 = √ρ_1, x_3 = √ρ_3 and y_4² = (4κ_0−n(n−2)/2)/((n−4)κ_0). The points ±x_1, ±x_3 are nondegenerate saddles, with ascending directions ±1 at ±x_1 and ±i at ±x_3; ±iy_4 are nondegenerate maxima. For n = 4, ∞ is a nondegenerate maximum. (b) V decreases on (0,x_1), increases on (x_1,x_3) and decreases on (x_3,∞) (n > 4), respectively increases on (x_1,∞) (n = 4). V increases on {iy: 0 < y < y_4} (n > 4), respectively on {iy: y > 0} (n = 4). (c) The descending separatrix of x_1 that starts into 𝒬 ends at z_0, the other one at z̄_0. (d) For n > 4: the ascending separatrices of x_3 come from iy_4 and −iy_4; its descending separatrices are the intervals (x_1,x_3), which converges to x_1, and (x_3,∞), which ends at ∞.

*Proof.* (a) Let z ≠ 0 be critical, u = z² = ρe^{iϕ}. The equation zp'/p = nρ/(1+ρ) reads, after division by u,

(4κ_0u − n)(1+ρ) = n(e^{−iϕ} − (n/2)ρ + κ_0ρu).

Suppose sin ϕ ≠ 0. The imaginary part gives κ_0ρ((n−4)ρ−4) = n. This is impossible for n = 4. For n > 4 it gives ρ > 4/(n−4). The real part, in which 4κ_0ρ−(n−4)κ_0ρ² = −n is used, gives cos ϕ = −1/2+(n−2)ρ/4 > −1/2+(n−2)/(n−4) = 1/2+2/(n−4) > 1, as n < 8; impossible. So z lies on one of the axes, and (7.1) gives the list (for n = 4 the second formula has no zero, as κ_0 > 1; for n > 4 note 4κ_0 > (n−2)² ≥ n(n−2)/2). The simple zeros of f and the signs in (7.1) give (b) and V_xx(x_1) > 0, V_xx(x_3) < 0, V_yy(iy_4) < 0; the mixed derivatives vanish at these points by symmetry. By (3.1) V_yy(x_1) < 0. At a critical point z = |z|e^{iθ} the second derivative orthogonal to the radius is |z|^{−2}∂_θ²V. With g(u) = uP'(u)/P(u) we have ∂_θV = −2 Im g(u), u = z², hence for real u

(7.2) ∂_θ²V = −4ug'(u) = 8u(νκ_0u² − 2κ_0u + ν)/P(u)², ν = n/4.

At x_3 (u = ρ_3) this is positive, because ρ_3+1/(κ_0ρ_3) > 8/n = 2/ν; at iy_4 (u < 0) it is negative. This gives the types. For n = 4 put ζ = 1/z: V = log κ_0 − (2/κ_0)Re ζ² − 2|ζ|² + O(|ζ|⁴), a nondegenerate maximum as κ_0 > 1.

(c) On |z| = κ_0^{−1/4} we have (κ_0u−1/u) ∈ iℝ and P(u)/u ∈ ℝ, and g(u) = 1+(κ_0u−1/u)/(P(u)/u), so Re(zp'/p) = 2 and |z|∂_{|z|}V = 2−nρ/(1+ρ) > 0, because ρ = κ_0^{−1/2} < 2/(n−2). So the disc |z| ≤ κ_0^{−1/4} is invariant under the descending flow; it contains x_1. The axes are invariant, so the separatrix in question stays in 𝒬 and in this disc. It converges to a saddle, to 0 or to a zero of p. Its limit is not ±x_1 or 0, since V < V(x_1) < V(0) on it, and ±x_3 lies outside the disc. So it is z_0. The other one is its mirror image.

(d) The statements on the descending separatrices follow from (b). The ascending trajectory which starts at x_3 into 𝒬 stays in 𝒬 and converges to a critical point in the closure of 𝒬: not to x_1 (V(x_1) < V(x_3)); not to 0, because by Lemma 7.3(b) below the points near 0 whose ascending trajectory converges to 0 lie on the real axis; not to ∞, where V = −∞. So it converges to iy_4. ∎

**7.3. Near the origin.** Put η = n/4−ν. The Taylor expansion at 0 is

(7.3) V = −(n−2η)x² − 2ηy² + H_4(x,y) + O(|z|⁶), H_4 = Re((κ−2ν²)z⁴) + (n/4)|z|⁴,

and V is even. On x = 0 the quartic term is c_4y⁴ with c_4 = Re κ − 2ν² + n/4. At the base c_4 = κ_0−n(n−2)/8 > 0, since κ_0 > (n−2)²/4 ≥ n(n−2)/8. Choose r > 0 and a neighbourhood 𝒫 of the base parameter (κ_0,n/4) such that for parameters in 𝒫 and on the square Q = {|x| ≤ r, |y| ≤ r}

(7.4) V_xx ≤ −n, |V_xy| ≤ n/16, |V_yy| ≤ n/8, c_4 ≥ c_* > 0,

and Q contains no critical point at the base except 0, and none of ±z_0,±z̄_0. We shrink r and 𝒫 finitely often below.

**Lemma 7.2.** For parameters in 𝒫: (a) V_x = 0 in Q exactly on a curve x = X(y), X odd, |X'| ≤ 1/8, X = O(|y|³); V_x < 0 to the right of it and V_x > 0 to the left. (b) If η = 0, 0 is the only critical point in Q. If η > 0 is small, there are exactly three: 0, a nondegenerate maximum, and two nondegenerate saddles q = (X(y_q),y_q) and −q, y_q > 0, and y_q → 0 as η → 0. (c) For the descending flow the cone |dy| ≤ |dx|/2 of velocities is forward invariant in Q, for the ascending flow the cone |dx| ≤ |dy|/2. (d) If η > 0 is small, each descending separatrix of ±q leaves Q through a vertical side and is up to there a graph over the x-axis with slope at most 1/2. One ascending separatrix of q comes from 0; the other one, followed upwards (ascending), leaves Q through the upper side and is up to there a graph over the y-axis with slope at most 1/2. The same holds for −q with the lower side.

*Proof.* (a) V_xx ≤ −n and |X'| = |V_xy/V_xx| ≤ 1/16. X is odd because V is even. V_x(0,y) = O(|y|³) by (7.3), so X = O(|y|³), uniformly. (b) Critical points in Q are the points (X(y),y) with ψ'(y) = 0, ψ(y) = V(X(y),y). As V(X(y),y) = V(0,y)+O(X(y)²), ψ(y) = −2ηy²+c_4y⁴+O(y⁶), and ψ is even and real-analytic, uniformly in the parameters. So ψ'(y)/y = −4η+4c_4Y+O(Y²), Y = y², is strictly increasing in Y ∈ [0,r²] for small r. This gives the count. The Hessian determinant at such a point is V_xxψ'', and V_xx < 0; ψ''(0) = −4η < 0, ψ''(y_q) > 0. (c) The velocity ξ of a trajectory of −∇V satisfies ξ' = −Hess V·ξ, so m = ξ_y/ξ_x satisfies m' = −V_xy+(V_xx−V_yy)m+V_xym². For |m| = 1/2, d|m|/dt ≤ (n/16)(5/4) − (7n/8)(1/2) < 0. For the ascending flow m̃ = ξ_x/ξ_y satisfies m̃' = V_xy+(V_xx−V_yy)m̃−V_xym̃², and the same estimate holds. (d) The descending separatrices of q start in the direction of the eigenvector of the lowest eigenvalue λ ≤ V_xx, for which |ξ_y/ξ_x| = |V_xy|/(V_yy−λ) ≤ 1/8. So by (c) they are graphs with slope ≤ 1/2 as long as they are in Q, and x is strictly monotone on them. Such a separatrix cannot converge to a critical point q' in Q: we would have q' ≠ q and |y(q')−y(q)| ≤ |x(q')−x(q)|/2 = |X(y(q'))−X(y(q))|/2 ≤ |y(q')−y(q)|/16. So it leaves Q, through a vertical side because |y| ≤ y_q+(r+|X(y_q)|)/2 < r. The upper ascending separatrix of q starts within the cone |dx| ≤ |dy|/2 (same computation), y increases on it, there is no critical point with larger y in Q, so it leaves Q; not through a vertical side, since |x| ≤ |X(y_q)|+r/2 < r. For the lower one consider the set R_1 = {(x,y) ∈ Q: |y| < y_q, V(x,y) > V(q)}. For |y| < y_q we have ψ(y) > ψ(y_q) = V(q), and V(·,y) is strictly concave with maximum ψ(y); so R_1 is open and connected, it contains 0, and by V ≤ ψ(y)−(n/2)(x−X(y))² it lies in a small neighbourhood of {0}×[−y_q,y_q] if η is small. On its boundary V = V(q) (for |y| = y_q the only boundary points are ±q). So R_1 is invariant under the ascending flow, and 0 is the only critical point in R_1. The lower ascending separatrix starts at q into the sector {V > V(q), y < y_q}, that is into R_1, and converges to 0. ∎

**Lemma 7.3 (η = 0).** (a) The strong stable curve W^{ss} of 0 for the ascending flow (3.5) is, in Q, a graph y = g(x), |x| ≤ r, |g'| ≤ 1/2, g odd, g(0) = 0; W^c is, in Q, a graph x = ξ(y), |y| ≤ r, |ξ'| ≤ 1/2, consisting of 0 and two trajectories that move away from 0 under the ascending flow. Both depend continuously on κ. (b) If the ascending trajectory of a point z ∈ Q stays in Q, then z ∈ W^{ss}. If the descending trajectory of a point z ∈ Q stays in Q, then z ∈ W^c. (c) For real κ, W^{ss} and W^c are the intervals of the real and of the imaginary axis. For κ = κ_0+iε with 0 < ε < ε_0 we have g(x) > 0 for 0 < x ≤ r.

*Proof.* The reduced flow on a centre manifold x = ξ(y): by (7.3) with η = 0, invariance ξ'V_y = V_x and V_x = −2nξ+O(|y|³) on it (as ξ = O(y²)), V_y = O(|y|³), we get ξ = O(|y|³) and y' = V_y(ξ(y),y) = V_y(0,y)+O(y²|ξ|) = 4c_4y³+O(y⁵). So 3.5 applies, in a neighbourhood of 0. (a) The trajectories on W^{ss} leave 0 under the descending flow with horizontal tangent; by Lemma 7.2(c) and the argument of (d) they are graphs with slope ≤ 1/2 up to the vertical sides. W^{ss} is unique and V is even, so g is odd. The same argument with the ascending flow gives W^c. (b) An ascending trajectory which stays in Q converges to a critical point, that is to 0; so it is finally on W^{ss} near 0; following it backwards inside Q we stay on the graph. The same for W^c. Continuity in κ: a limit of the graphs g_{κ_i}, κ_i → κ, is a Lipschitz graph through 0 which is invariant and consists of points whose ascending trajectories stay in Q; so it is g_κ by (b). (c) The first statement is clear by symmetry. Let κ = κ_0+iε. For real x

(7.5) V_y(x,0) = −Im(p'(x)/p(x)) = −4εx³(1−νx²)/|p(x)|².

(Indeed Im(p'(x)·conj p(x)) = 4εx³(1−2νx²+κ_0x⁴) − εx⁴(−4νx+4κ_0x³) = 4εx³−4ενx⁵.) So on I = (0,2/√n) we have V_y(x,0) < 0: *the ascending flow crosses I×{0} downwards, the descending flow upwards.* We take r < 2/√n. Write g(x) = g_3x³+O(x⁵) (g is odd and g'(0) = 0). Invariance, V_y(x,g(x)) = g'(x)V_x(x,g(x)), gives −4εx³ = −6ng_3x³ to third order, since V_yy(x,0) = O(x²). So g_3 = 2ε/(3n) > 0, and g > 0 for small x > 0 (depending on ε). The branch of W^{ss} over (0,r] is a descending trajectory with increasing x; it crosses the axis only upwards; so it stays above the axis. ∎

**7.4. The step ε > 0.** Let ν = n/4, κ = κ_0+iε, ε > 0 small. Outside Q all critical points are nondegenerate and near those of the base: s_ε near x_1, −s_ε, and for n > 4 also ±t_ε near ±x_3 and ±m_ε near ±iy_4; for n = 4 the maximum ∞. The zeros of p are ±z_+, ±z_−, z_+ near z_0 and z_− near z̄_0. Let σ_ε be the ascending separatrix of s_ε which for ε = 0 is the interval (0,x_1), and let δ_ε be the branch of W^{ss} in x > 0.

**Lemma 7.4.** For small ε > 0: (a) δ_ε ends, under the descending flow, at z_+; so the branch −δ_ε in x < 0 ends at −z_+. (b) σ_ε comes from the maximum −m_ε (n > 4) or ∞ (n = 4); by symmetry −σ_ε comes from m_ε or ∞. (c) The two trajectories of W^c∖{0} come from ±m_ε (n > 4) or from ∞ (n = 4). (d) The descending separatrices of ±s_ε end at zeros of p; for n > 4 the ascending separatrices of ±t_ε come from ±m_ε, and the descending separatrix of ±t_ε that starts outwards ends at ∞.

*Proof.* (d) and (c) follow from Lemmas 7.1, 7.3 and (S1). For (a) and (b) let B = {|x−x_1| ≤ ϱ, |y| ≤ ϱ} be a small box in which V_xx ≥ c > 0, V_yy ≤ −c, |V_xy| ≤ Cϱ for all small ε (at the base V_xy(x_1) = 0). Near the axis V_y(x,·) is strictly decreasing in B and V_y(x,0) < 0; so s_ε, where V_y = 0, lies *below* the real axis (x_1 ∈ I, because x_1² < κ_0^{−1/2} < 2/(n−2) ≤ 4/n). In B the ascending separatrices of s_ε form a graph y = h_ε(x), and the descending ones a graph x = k_ε(y), with h_ε → 0, k_ε−x_1 → 0 as ε → 0.

Let Σ = {x = r/2, |y| ≤ r/4}. The curve σ_ε starts at s_ε below the axis. For small ε it runs close to the interval [r/2,x_1] until it meets Σ; by (7.5) it cannot cross the axis upwards on this way; so it meets Σ below the axis. The curve δ_ε meets Σ above the axis (Lemma 7.3(c)). From Σ to the left side of B it is close to the interval as well, and it stays above σ_ε. So δ_ε enters B at height above h_ε. In B put Δ = y−h_ε(x). Along the descending flow Δ' = [−V_y+h_ε'V_x](x,y) − [the same at (x,h_ε(x))] ≥ (c/2)Δ, if ϱ is small, and Δ' ≤ CΔ. The descending flow enters B through the vertical sides. So δ_ε leaves B through the upper side, after a time which tends to ∞ as ε → 0, because Δ → 0 at the entrance. During this time x−k_ε(y) decays exponentially (same computation with the roles of x and y exchanged). Therefore the exit point tends, as ε → 0, to the exit point of the upper descending separatrix of x_1 at the base. The latter ends at z_0 (Lemma 7.1(c)), so by (S1) δ_ε ends at z_+ for small ε. This proves (a).

(b) Follow σ_ε under the ascending flow from Σ into Q' = {|x| ≤ r/2, |y| ≤ r/4}. The ascending flow enters Q' through the vertical sides (Lemma 7.2(a)). σ_ε does not stay in Q', since otherwise it would be on W^{ss} (Lemma 7.3(b)), which lies above it on Σ. It cannot cross W^{ss}, which divides Q' into an upper and a lower part. So it leaves Q' through the lower side y = −r/4, at a point e_ε. Let e be a limit point of e_ε as ε → 0. The entrance points tend to (r/2,0), whose ascending trajectory at the base stays in Q' for ever; so the time spent in Q' tends to ∞, and the descending trajectory of e at the base stays in Q' for ever. By Lemma 7.3(b),(c) e is on the imaginary axis, e = −ir/4. At the base the ascending trajectory of −ir/4 converges to −iy_4 or ∞ (Lemma 7.1(b)). By (S1) the claim follows for small ε. ∎

Fix now ε > 0 such that all this holds.

**7.5. The step η > 0.** Let ν = n/4−η, η > 0 small, ε fixed. By Lemma 7.2(b) there are in Q the maximum 0 and the saddles ±q.

**Lemma 7.5.** For small η > 0 (depending on ε): (a) q has one descending separatrix that ends at z_+ and one that ends at −z_+, and the same holds for −q. At z_+ the arrival directions of these two separatrices (one of q, one of −q) differ by an angle that tends to 0 as η → 0; similarly at −z_+. (b) The ascending separatrices of ±q come from 0 and from ±m (n > 4) or from 0 and from ∞ (n = 4), and the statements (b) and (d) of Lemma 7.4 remain true. (c) The four descending separatrices of ±q together with ±q, ±z_+ form a Jordan curve J, one side D' of which contains exactly one critical point, the maximum 0, and no zero of p.

*Proof.* (a) By Lemma 7.2(d) the right descending separatrix of q is a graph over an interval up to x = r with slope ≤ 1/2, starting near 0. As η → 0 these graphs converge to the branch g of W^{ss} over [0,r]: every limit of a subsequence is a graph over [0,r] through 0 all of whose points have ascending trajectories (for η = 0) that stay on this graph, so Lemma 7.3(b) applies. Hence they leave Q near (r,g(r)), a point of δ_ε, which ends at z_+; by (S1) and 3.2 the first two statements for q follow; for −q and for the left sides argue in the same way (or by symmetry). (b) For the ascending separatrices of ±q this is Lemma 7.2(d) for the ones that come from 0; the others leave Q through the upper (lower) side, and as η → 0 they converge there to W^c by the same argument, so Lemma 7.4(c) and (S1) give the claim. The remaining statements are open conditions, as σ_ε at η = 0 does not come near 0 along its whole way (it is a trajectory that converges to a nondegenerate maximum). (c) The two pairs of separatrices end at two different points, so J is a Jordan curve. As η → 0, J converges to the arc 𝒜 = δ_ε ∪ (−δ_ε) ∪ {0,±z_+}. The complement of a small neighbourhood 𝒰 of 𝒜 is connected (an arc does not separate the sphere; take for 𝒰 a small closed topological disc) and for small η it does not meet J. So one side D' of J is contained in 𝒰. If 𝒰 is small, it contains no zeros of p except ±z_+, which lie on J, and for small η no critical points except 0, ±q; and ±q lie on J. In Q the curve J consists of two graphs over the x-axis with slopes ≤ 1/2, one through q and one through −q. At x = 0 the first one is above and the second one below 0, because |X(y_q)| ≤ y_q/8. The point (0,r) is not in 𝒰, so it is not in D'; going down from it along x = 0 we cross J once before we reach 0. So 0 ∈ D'. ∎

**7.6. An MS configuration with weights (1,1,1,1,w).** *Case n = 4.* All critical points of V are nondegenerate for the parameters of 7.5: the maxima 0 and ∞ and the saddles ±q, ±s. All eight descending separatrices end at zeros of p. So V is MS. (The zero graph is a path with four vertices whose middle edge is doubled.)

*Case 4 < n < 8.* Now the critical points are 0, ±m (maxima) and ±q, ±s, ±t (saddles). The descending separatrix of t which starts towards s and the ascending separatrix of s which leads towards t coincide for ε = η = 0 and may still coincide. We use perturbations of all five points. Let 𝒩 be a small ball around the base configuration A_{00} = (z_0,−z_0,z̄_0,−z̄_0,∞) in (S²)⁵, and U_A for A ∈ 𝒩 the potential with weights 1,1,1,1,w. The critical points outside Q are nondegenerate and depend analytically on A; call them s_±(A), t_±(A), m_±(A), near ±x_1, ±x_3, ±iy_4. Let Δ_+(A) be the splitting function of the descending separatrix of t_+ that starts towards s_+ and the ascending separatrix of s_+ which leads towards t_+: the signed distance of their crossing points with a transversal through the midpoint of [x_1,x_3], as in the proof of Corollary 3.2 of the sphere paper. It is real-analytic on 𝒩 (for 𝒩 small), and the two separatrices coincide iff Δ_+(A) = 0. Define Δ_− in the same way for s_−, t_−.

*Δ_± is not identically zero.* Move only the fifth point, a_5 = 1/(iτ), τ > 0 small. This adds w log|1−iτz| = (w/2)log((1+τy)²+τ²x²) to V, whose y-derivative on the real axis is wτ/(1+τ²x²) > 0. As V_y(x,0) = 0 at the base, the ascending flow now crosses the whole real axis upwards, the descending flow downwards. Near x_1 the second derivative U_yy is negative, so the zero s_+ of U_y lies above the axis; near x_3 it is positive, so t_+ lies below the axis. Hence near [x_1,x_3] the ascending separatrix of s_+ stays above and the descending separatrix of t_+ stays below the axis, and Δ_+ ≠ 0. The same holds for Δ_−.

*The set 𝒪.* Let 𝒪 be the set of A ∈ 𝒩 such that: U_A has in Q exactly three critical points, a nondegenerate maximum m_0 and two nondegenerate saddles q_1, q_2; the descending separatrices of q_1, q_2 end at the points a_1, a_2 of A near z_0, −z_0, one of each saddle at each point; at a_1 and at a_2 the two arrival directions differ by less than π/k; the Jordan curve J formed by them has a side D' which contains exactly one critical point, m_0, and no point of A, and whose angles at a_1, a_2 are less than π/k; the ascending separatrices of q_1, q_2, of t_± and the ascending separatrix of s_± that leads towards Q come from maxima; the descending separatrices of s_± and those of t_± that start outwards end at points of A. By (S1), (S2), 3.2 this set is open, and by Lemma 7.5 (and 7.4) it is not empty: it contains the configurations of 7.5 for small ε and small η < η_0(ε).

*Conclusion.* Δ_+ and Δ_− are real-analytic and not identically zero on the ball 𝒩, so there is A_* ∈ 𝒪 with Δ_+(A_*) ≠ 0 ≠ Δ_−(A_*). We claim that A_* is MS, if 𝒩 was small enough. All critical points are nondegenerate. In a saddle connection, the upper saddle has a descending separatrix which does not end at a point of A, so it is t_+ or t_− with the separatrix that starts inwards; and the lower saddle has an ascending separatrix which does not come from a maximum, so it is s_+ or s_− with the ascending separatrix that leads towards t_±. The latter, for A ∈ 𝒩 near the base, runs near [x_1,x_3] (for s_+) to a small box around t_+ and either converges to t_+ or leaves the box near one of the ascending separatrices of t_+ (as in the proof of Lemma 7.4) and then comes from m_+ or m_−. So s_+ can only be connected with t_+, and s_− only with t_−. Both connections are excluded by Δ_±(A_*) ≠ 0. ∎

For n = 4 let A_* be the configuration of 7.5 with η so small that the angles in Lemma 7.5(a) are less than π/k. So in both cases A_* is MS with weights (1,1,1,1,w), and its zero graph has two edges, through q_1 and q_2, joining a_1 and a_2 and bounding D'.

**7.7. End of the proof of Theorem 4.** Multiply the weights by k; they are now k,k,k,k,N−4k, integers with sum N, and A_* is still MS with the same trajectories. If all weights are 1 (N = 4, 5), A_* is the desired configuration. Otherwise apply Theorem 1, with arbitrary trees T(q_j) with (T), for example paths. If k ≥ 2, then T(q_1) has a leaf b; the arc of the complement of D(q_1) that belongs to b has length 2π/k (Lemma 4.1(d) with d = 1). We choose φ_1 such that both arrival directions at a_1 of the edges through q_1, q_2, which differ by less than π/k, minus φ_1 lie in this arc, and (4.1) holds; the possible φ_1 form an open set minus finitely many points. In the same way we choose φ_2. If k = 1 nothing is done at a_1 and a_2. By Theorem 1, A_t is MS, and the edges through the saddles q_1(t), q_2(t) near q_1, q_2 join the same two different points b, b' of A_t. So G_{A_t} is not simple.

*A vertex of degree two.* The Jordan curve J_t formed by these two edges converges to J as t → 0. Let D'_t be its side close to D'. By (3.3) for A_*, (N/2)Area(D') = k(α_1+α_2) < 2π, where α_1, α_2 < π/k are the angles of D' at a_1, a_2. So for small t (N/2)Area(D'_t) < 2π, and by (3.3) D'_t contains no point of A_t. A critical point in D'_t is near m_0 or it is one of the new saddles at a_1 or a_2; in the latter case both its descending separatrices stay in D'_t (they do not cross J_t) and in the cluster, so they end at the same point b (or b'), which is impossible because T(q_1), T(q_2) have no loops. So D'_t contains exactly one critical point, a maximum m, and no point of A_t; D'_t is a face of G_{A_t} bounded by two edges, and m is a vertex of degree two of K_{A_t}: the edges of K_{A_t} at m leave D'_t through the saddles on its boundary, and by duality the degree of m is the number of edges on the boundary of the face, that is two.

*Consequences.* For N ≤ 3 the zero graphs of MS configurations are: a point (N = 1); one edge with two different ends (N = 2); a path or a triangle (N = 3, by T_3 = {figure-eight, theta}). They are simple, and they are all connected simple maps with at most three vertices. For N ≥ 4, T_N contains the dual of a map with a double edge. ∎

## 8. Theorem 5(a): loop saddles for odd N ≥ 13

**8.1. A polynomial.** Let n ≥ 6, let P_j be the Legendre polynomials (P_j(1) = 1, ∫_{−1}^1P_iP_j = 2δ_{ij}/(2j+1)), and

K(x) = Σ (2j+1)P_j(x), sum over 0 ≤ j ≤ n, j ≡ n (mod 2); Λ = Σ(2j+1) (same sum) = (n+1)(n+2)/2.

Then K(1) = Λ, K is even or odd, and ∫_0^1K² = ½∫_{−1}^1K² = Λ. For β > 0 put F(x) = ∫_0^x(K(s)²+β)ds. F is an odd polynomial of degree 2n+1, F' > 0, and F'(1)/F(1) = (Λ²+β)/(Λ+β) → Λ as β → 0. Since (n+1)(n+2)/2 > 4n+2 for n ≥ 6 (n²−5n−2 > 0), we can fix β with

(8.1) F'(1)/F(1) > 4n+2.

F(x)/x is a polynomial in x² of degree n which is positive on [0,1] (its value at 0 is F'(0) > 0). So F(x) = xT(1−2x²) with a real polynomial T of degree n, T > 0 on [−1,1].

**8.2. The configuration.** z^nT((z+1/z)/2) is a polynomial of degree 2n with real coefficients, invariant under z ↦ 1/z (up to the factor z^{2n}), without zeros on |z| = 1 and at 0. So its zeros are β_1,…,β_n with 0 < |β_j| < 1 and 1/β_1,…,1/β_n, and {β_j} is closed under conjugation (with multiplicities). For |z| = 1 we have |z−β_j| = |1−β̄_jz| = |β_j||z−1/β̄_j|, hence T(Re z) = C Π_j|1−β̄_jz|² with C > 0. Let A_0 be the following set of N = 2n+1 points, counted with multiplicities:

A_0 = {1} ∪ {β_1,…,β_n} ∪ {1/β̄_1,…,1/β̄_n}, U_0 = Σ_{a∈A_0} log|z−a| − (N/2)log(1+|z|²).

On |z| = 1, z = e^{iθ}, with x = |sin(θ/2)|, we have |1−z| = 2x, Re z = 1−2x², and so

(8.2) U_0(e^{iθ}) = log|1−z| + 2Σ_j log|1−β̄_jz| + const = log(xT(1−2x²)) + const = log F(|sin(θ/2)|) + const.

A_0 is invariant under the reflection z ↦ 1/z̄ of the sphere, so ∇U_0 is tangent to the unit circle on the unit circle. By (8.2) and F' > 0, U_0 increases strictly from −∞ to its maximum as θ goes from 0 to π, and as θ goes from 0 to −π, with nonzero derivative for 0 < |θ| < π. So −1 is a critical point, and there

∂_θ²U_0 = −¼F'(1)/F(1) < 0, and, since ΔU_0 = −2N/(1+1)² = −N/2 and ∂_rU_0 = 0, ∂_r²U_0 = −N/2+¼F'(1)/F(1) > 0

by (8.1) (4n+2 = 2N). So −1 is a nondegenerate saddle, and its descending separatrices are the two open arcs of the unit circle between −1 and 1. Both end at the point 1, which is a simple point of A_0. The unit circle separates the β_j from the 1/β̄_j.

**8.3. Conclusion.** The multiset A_0 may have multiple points β_j. For all configurations A (of different points) sufficiently close to A_0 as multisets, U_A is C²-close to U_0 on compact sets without points of A_0. By (S1) and (S2) U_A has a nondegenerate saddle near −1, whose descending separatrices are close to the arcs up to a small disc around 1 and both end at the point of A near 1. The Jordan curve formed by them is close to the unit circle and separates the n points near the β_j from the n points near the 1/β̄_j. These configurations form a nonempty open set. ∎

*Remark.* Within this symmetric construction n ≥ 6 is also necessary: for even polynomials F' ≥ 0 of degree 2n one has F'(1) ≤ Λ∫_0^1F' (write F' = K_1²+(1−x²)K_2² with K_1 of degree ≤ n and of the parity of n, and use the reproducing kernel), and Λ ≤ 4n+2 for n ≤ 5. We make no claim about the smallest N for general configurations. If the configurations near A_0 were known to contain an MS one, then T_N would contain a map with an isthmus for every odd N ≥ 13. The open set of configurations in 8.3 is very small: in the direction transversal to the unit circle a deviation grows along the descending separatrix by the factor exp∫(N/2+∂_θ²U_0)dt, a very large number in the examples; see §12.

## 9. Theorems 5(b) and 6: transfer from the plane

**9.1. Input.** (P2) is Theorem 3 of `skeleton-configurations`. (P1) follows from Theorem 3(b) of `skeleton-topology-2`: with positive probability the potential of the Gaussian entire function has a loop saddle; almost surely all zeros are simple and all critical points nondegenerate; take for g one such sample.

**Lemma 9.1.** Let g be an entire function, g ≢ 0, and ϱ, η' > 0. There are d and N_1 such that for every N ≥ N_1 there is a nonempty open set of configurations A of N points for which, with a constant C_A,

U_A(z/√N) − C_A = log|f(z)| − ½|z|² + e(z) for |z| ≤ ϱ,

where f is a polynomial of degree d with sup_{|z|≤2ϱ}|f−g| < η' and ‖e‖_{C²(|z|≤ϱ)} < η'.

*Proof.* Let f_0 be a polynomial with only simple zeros b_1,…,b_d and sup_{|z|≤2ϱ}|f_0−g| < η'/2 (a Taylor polynomial of g, slightly changed). For N ≥ d let A consist of the points b_i/√N and of N−d points c_l with |c_l| ≥ R_N. Then U_A(z/√N) = log|f_0(z)| − (N/2)log(1+|z|²/N) + Σ_l log|1−z/(√N c_l)| + const, and e(z) = ½|z|²−(N/2)log(1+|z|²/N)+Σ_l log|1−z/(√Nc_l)| tends to 0 in C²(|z| ≤ ϱ) as N → ∞, if R_N grows fast enough. For fixed N the estimates persist under small changes of all points. ∎

**9.2. Proof of Theorem 6.** Take g, ϱ, η from (P2) for Γ and m. For f = g we get finitely many nondegenerate maxima and saddles in |z| < ϱ; their union 𝒢 with the ascending separatrices of the saddles is a compact subset of |z| < ϱ without zeros of g, and as a plane graph it is equivalent to Γ. If a potential is C²-close to log|g|−½|z|² on a compact neighbourhood of 𝒢 without zeros of g, then by (S1), (S2) the maxima and saddles persist, the ascending separatrices of the saddles come from the corresponding maxima and are uniformly close to the old ones, and they cross small circles around the maxima in the same cyclic order; so they form an equivalent plane graph. By Hurwitz' theorem the bounded faces contain at least as many zeros of f as of g inside a compact part of the face, so at least m. By Lemma 9.1 this applies to all A in a nonempty open set of configurations of N points, for all large N. All points of A except at most d lie in the face that contains ∞; this face has at least N−d ≥ m points. ∎

**9.3. Proof of Theorem 5(b).** The same argument with g from (P1): the two descending separatrices of the saddle s end at the simple zero b of g; by (S1), (S2) this persists. For N = 1 there is no saddle; for N = 2, G_A is an edge with two different ends; for N = 3 see `skeleton-sphere-three`. ∎

## 10. Necessary conditions, and why they are not sufficient

For K ∈ T_N, N ≥ 3:

- (C1) K is a connected map on S² with exactly N faces (Theorem 1.4 of the sphere paper).
- (C2) K has at most 2N−4 vertices; equivalently the average degree is at least 3 (Theorem 1.7 there).
- (C3) Every vertex has degree at least two (`skeleton-sphere-pendant`, Theorem 3). Equivalently: K has no vertex of degree one, and then for every isthmus e both components of K∖e contain a cycle, that is, both sides of a loop of G_A contain points of A.
- The condition that all faces have the same area 4π/N is no restriction on the map: every connected map with N faces can be drawn on S² with faces of equal area.

*Complete lists.* T_1, T_2 have one element each, T_3 has two. For N = 3 the maps with (C1)–(C3) are: the figure-eight, the theta graph, the digon with a loop, and the dumbbell (two loops joined by an isthmus). The last two do not occur. The digon with a loop has no isthmus. So **(C1)–(C3) together with "no isthmus" are not sufficient**, and the answer to the question "is every plane map without isthmus and pendant edge that satisfies the area condition realised?" is *no* already for N = 3. No degree or moment argument that uses only these conditions can prove realisability.

*What is not necessary.* By Theorem 4 the further properties "every vertex has degree at least three", "no two parallel edges in G_A", "K is 3-edge-connected" are not necessary for any N ≥ 4. By Theorem 5, no argument that uses only the nondegeneracy of the saddle can show that isthmuses are impossible for large N.

*What is always possible.* One vertex: all maps (Theorem 2; for M = 1 condition (C1) alone is necessary and sufficient, since every map with one vertex is the dual of a plane tree). Two vertices: the family of Theorem 3. Subgraphs: everything, for large N (Theorem 6).

A correct general statement would have to contain, for N = 3, the reason why the digon with a loop fails. That reason (in `skeleton-sphere-three`: descending separatrices end at the two nearest points) is special to N = 3: it fails for N = 4.

## 11. N = 4: what the numerics show

*Candidates.* For N = 4 the conditions (C1)–(C3) leave maps with four faces and at most four vertices, without vertices of degree one. `code_A/enum_maps.py` lists them: 115 maps (2, 9, 28, 76 with M = 1, 2, 3, 4), of which 62 have no isthmus (2, 7, 16, 37).

*Observed.* Two programs classify configurations: `code_A/types.cpp` (random walks in the space of configurations, started from random ones and from configurations near a degenerate critical point; 2.4 million configurations) and `code_A/cuspscan.cpp` (configurations whose reciprocals 1/z_i are the roots of b⁴−(2−δ/2)b²−(s/3)b+e_4; for δ = 0 the point 0 is then a degenerate saddle as in §7; 236 000 configurations). A configuration is accepted only if S−M = 2, all separatrices end at points of A, and the zero graph has M faces. No loop was seen. Fourteen types occurred:

| M | zero graph G | degrees of G | degrees of K |
|---|---|---|---|
| 1 | path; star | 1,1,2,2; 1,1,1,3 | 6; 6 |
| 2 | 4-cycle | 2,2,2,2 | 4,4 |
| 2 | triangle with a pendant edge | 1,2,2,3 | 3,5 |
| 2 | double edge ab, one pendant edge at a and one at b, on the same side | 1,1,3,3 | 2,6 |
| 2 | the same, on different sides | 1,1,3,3 | 4,4 |
| 2 | double edge ab, two pendant edges at a on the same side | 1,1,2,4 | 2,6 |
| 2 | double edge ab, a path with two edges attached at a | 1,2,2,3 | 2,6 |
| 3 | K_4 without an edge | 2,2,3,3 | 3,3,4 |
| 3 | triangle with one doubled edge and a pendant edge | 1,2,3,4 | 2,3,5 |
| 3 | triple edge ab, pendant edges at a and at b on the same side | 1,1,4,4 | 2,2,6 |
| 3 | the same, on different sides | 1,1,4,4 | 2,4,4 |
| 3 | triple edge ab, two pendant edges at a on the same side | 1,1,3,5 | 2,2,6 |
| 4 | K_4 | 3,3,3,3 | 3,3,3,3 |

Proved to occur: path, star, 4-cycle, K_4 (sphere paper) and the fifth graph of the table (Theorem 4 for N = 4). The other nine are numerical. The companion paper saw only the six simple graphs, because it sampled uniform and clustered configurations; the configurations with double edges fill a very small part of the space (parameters η ≈ 10^{−3} in §7). So the list above should not be regarded as complete. Not seen among the maps with M = 2 and without isthmus: the double edge ab with two pendant edges at a on different sides.

## 12. Edge cases and numerical checks

Floating point, evidence only; code in `code_A/`.

1. *§7* (`check_parallel.py`): for n = 4, 4.25, 4.5, 4.6, 5, 5.5, 6, 7 with κ_0 between 3 and 9, ε between 0.5 and 2 and η = 5·10^{−4} (3·10^{−4} for n = 4) all critical points of V were computed and all separatrices followed. In every case S−M = 2 (n = 4) or 3 (n > 4); the two small saddles ±q each have one descending separatrix that ends at z_+ and one that ends at −z_+, one ascending separatrix from 0 and one from another maximum; s_ε has the descending ends z_+, z_−; and there is no saddle connection. If η is not small compared with the height of σ_ε over the axis, for example κ = 3+0.5i, η = 0.01, n = 4, then σ_ε ends at 0 and the zero graph is a 4-cycle; so the order of the limits (first ε, then η) matters.
2. *§7, N = 4 and N = 5 with the general classifier* (`types.cpp`): N = 4, κ = 3+0.5i, η = 3·10^{−4}: M = 2, S = 4, degrees of K 2 and 6; N = 5, κ = 4+2i, η = 2·10^{−3}: M = 3, S = 6, degrees of K 2, 5, 5, one double edge.
3. *§8* (`loop_saddle.py`): for n = 6, 7, 8 and β = 10^{−2} the roots β_j lie in the unit disc, ∂_θU_0 > 0 on the upper half of the circle, ∂_rU_0 = 0 on the circle up to 3·10^{−9}, and at −1 (∂_r²U_0, ∂_θ²U_0) = (0.498, −6.998), (1.498, −8.998), (2.748, −11.248). For n = 5 ∂_r²U_0 = −0.252: no saddle. The loop itself cannot be seen by integrating the two-dimensional flow in double precision: along the circle deviations grow by the factor exp∫(N/2+∂_θ²U_0)dt, which is between e^{25} and e^{250} in the examples tried, so discretisation and rounding errors throw the numerical trajectory off the circle. The proof uses only the exact symmetry of A_0 and the openness of the condition "a descending separatrix ends at the point a".

*Edge cases.* Theorem 1 with k = 1 and a single point of weight N is allowed (used for Theorem 2). In Theorem 2, N = 2 gives the map with one vertex and one loop. In Theorem 3, k = 2 is impossible for this base: for two points of equal weight at ±r, r ≠ 1, the only critical points are 0 and ∞ (z² = −ρ²r² has no solution); cycles of length two need Theorem 4. In Theorem 4 the parameters n = 4 (N divisible by 4) and n > 4 behave differently: for n = 4 the point ∞ is a maximum, for n > 4 it is a point of the configuration, and two more maxima and two more saddles appear. The restriction n < 8 is used for the position of the critical points (Lemma 7.1(a)); it is satisfied because n = N/⌊N/4⌋ ≤ 7. In Theorem 5(a) for n = 5 (N = 11) the point −1 is a maximum, not a saddle, for all parameters.

## 13. Match with the sheet, and what stays open

*Question on the sheet* (Nazarov–Sodin–Volberg, Question 12.6): "Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." By Proposition 1.6 of the sphere paper, every type of an MS configuration is realised with positive probability. So the present results give, for every N, all skeletons with one vertex; a family with two vertices; the existence of vertices of degree two and of parallel boundary arcs of basins for every N ≥ 4; and, for large N, every finite plane multigraph as a part of a skeleton. *Question 10.3 of the sphere paper is answered completely*: the zero graph is simple for every MS configuration iff N ≤ 3, and T_N is the set of duals of connected simple maps iff N ≤ 3.

*The question of the coordinator.* "A complete list of necessary conditions, with the conjecture that they are also sufficient; is every plane map without isthmus and pendant edge that satisfies the area condition realised?" Answer: the list (C1)–(C3) of §10 contains all necessary conditions we know for general N; they are not sufficient (N = 3), and "no isthmus" should not be expected to be necessary for large N.

*Open.* (1) The list T_N for N ≥ 4; for N = 4 at least the 14 types of §11 seem to occur. (2) Whether almost every configuration of N ≥ 4 points is MS (Conjecture 3.1 of the sphere paper). If this is so for some odd N ≥ 13 or for some large N, then by Theorem 5 T_N contains a map with an isthmus. (3) The smallest N for a loop saddle. (4) For which N the bound M = 2N−4 is attained (Question 10.4 there). A description of T_N for all N would contain the answer to (4), so no simple list should be expected.

## 14. Literature

- Lemma 4.1(c) and Lemma 5.1 are known in substance. The trajectories of log|q| are those of the Newton flow z' = −q/q'; that all plane trees occur as "Newtonian graphs" of polynomials was asked by S. Smale and proved by A. Marin (*Les arbres de Shub–Smale*, Publ. Dép. Math. Lyon, 1987) and by M. Shub, D. Tischler and R. F. Williams (*The Newtonian graph of a complex polynomial*, SIAM J. Math. Anal. 19 (1988), 246–256); see also N. A'Campo (EMS Surv. Math. Sci. 9 (2022), 389–414), who gives a version for rooted trees. The control of the arguments in Lemma 5.1, needed for Theorem 3, comes from the glueing construction; I have not seen it stated in this form, but it is routine.
- For the sphere, the path and the star (nested bouquet, bouquet of petals), the dipole and the three Platonic types are in the project's sphere paper; the dipole is due to Tyurin. I found no source for Theorems 1–6 (searches: "gravitational allocation", "skeleton of the gradient flow", "Weinstein skeleton", "special Bohr–Sommerfeld geometry", "point vortices on the sphere, streamline topology", "Newtonian graph", "logarithmic potential on the sphere, critical points"). A. O. Prishlyak and coauthors classify Morse flows with one sink on the sphere by plane trees (arXiv:2305.01347); there the flow is arbitrary, not given by a logarithmic potential.
- The extremal argument in §8.1 is the standard reproducing kernel for Legendre polynomials. The reduction principle in 3.5 is due to Pliss and Shoshitaishvili.

Verdict: Theorems 1–6 appear to be new; Theorem 2 combines a known fact on polynomials with a perturbation argument.

## 15. Where an auditor should attack

1. §7.4–7.5: the order of the limits (first ε small and fixed, then η → 0), the passage of δ_ε by s_ε (Lemma 7.4(a)) and of σ_ε by the degenerate saddle 0 (Lemma 7.4(b)), and the sign computations (7.5) and g_3 = 2ε/(3n) > 0, on which the breaking of the connection between 0 and x_1 depends.
2. §7.6, case n > 4: that 𝒪 is open and not empty, that Δ_± are analytic on a ball 𝒩 around the base (the critical points t_±, s_± are nondegenerate there, although 0 is degenerate), and that no other saddle connections are possible for A ∈ 𝒪.
3. Lemma 7.1(a): the exclusion of critical points off the axes for 4 ≤ n < 8 and the types of ±x_3 and ±iy_4.
4. Theorem 1: uniformity in the annulus (Lemma 4.3) and the choice of R', r_1, t in 4.3 (ii), (iv).
5. §6.3: the matching of angles, in particular when both edges of Z lie in the same corner (L = 0 or R = 0), and the genericity of the arguments.
6. §8: identity (8.2) and the inequality n²−5n−2 > 0.

## 16. Proposed text for the sheet

```latex
\textbf{General $N$ (third pass; claimed, audit pending).} Notation: $T_N$ is the set of skeletons of Morse--Smale
configurations of $N$ points; the \emph{zero graph} $G$ is the dual graph, with the points $a_i$ as vertices and one edge
for every saddle.
(1) The skeletons with exactly one vertex are exactly the duals of the plane trees with $N$ vertices; every plane tree occurs.
More generally, in a Morse--Smale configuration with integer weights every point of weight $n$ can be replaced by a cluster of
$n$ points whose zero graph is a prescribed plane tree with $n$ vertices.
(2) For every $N\ge4$ there is a skeleton with a vertex of degree two; the zero graph then has two parallel edges. Hence the zero
graph is simple for all Morse--Smale configurations of $N$ points if and only if $N\le3$.
(3) For every odd $N\ge13$ and for all large $N$ there is, with positive probability, a saddle both of whose descending
separatrices end at the same $a_i$.
(4) Every finite plane multigraph occurs, for all large $N$ and with positive probability, as a part of the skeleton.
(5) The known necessary conditions ($N$ faces, at most $2N-4$ vertices, all degrees at least two) are not sufficient, even
together with the absence of isthmuses: for $N=3$ the digon with a loop does not occur.
\emph{Still open:} the list $T_N$ for $N\ge4$; whether almost every configuration of $N\ge4$ points is Morse--Smale.
```

## 17. Errata after the audit (22 December 2026, 03:29 PT)

Audited version: md5 28ba8b93590145c048b225b4c5ef2ce2. No step of a proof changes. Sources: `audit_hostile_A.md` (F1–F6), `blind_reconstruction_A.md` (Sections 2.3, 6.3, 11, 13).

- **E1 (statement of Theorem 1).** The rule by which the edges of G_0 are attached belongs to the statement: *an edge of G_0 that arrives at a_j in the direction θ is attached to the vertex v_(q_j)(θ−φ_j) of T(q_j), in the corner that contains the trajectory of −∇log|q_j| coming from infinity in the direction θ−φ_j.* It is proved at the end of 4.3 and used in §6 and §7.7.
- **E2 (result box, "Conclusion").** That "no isthmus" is not necessary for maps in T_N does not follow from Theorem 5, because the configurations there are not known to be Morse–Smale. The statement is nevertheless true for all sufficiently large N. Two independent proofs: `audit_hostile_A.md`, Section 7 (S1(a)), and `blind_reconstruction_A.md`, Section 13 (Theorem 13).
- **E3 (Theorem 6 in the result box).** For the configurations of Theorem 6 as proved here the skeleton K_A is not defined, since they are not known to be Morse–Smale; the correct wording is that of `blind_statements_A.md`. The stronger statement "for all large N some K ∈ T_N contains Γ as a subgraph, with at least m points of A in every face" is proved in `audit_hostile_A.md`, S1(b), and `blind_reconstruction_A.md`, Theorem 14.
- **E4.** "Not sufficient" and "no list of T_N by these local conditions is possible" are proved for N = 3 only.
- **E5 (Theorem 5).** Loop saddles occur on open sets for *every* N ≥ 13, odd or even, and (P1) is not needed: `blind_reconstruction_A.md`, 6.3; another construction for even N: `targets/skeleton-sphere-pendant/audit_hostile_A.md`, S3. A weaker form of Theorem 4 (without the property Morse–Smale) is S2 there.
- **E6.** "Question 10.3" is the number in version 2.1 of `paper/sphere-skeletons`.
- **E7 (literature).** Add B. Fiedler, Japan J. Indust. Appl. Math. 42 (2025), no. 4, 1499–1561, DOI 10.1007/s13160-025-00749-8, Theorem 2.3 (all finite connected multigraphs on the sphere for the flows ẇ = P/Q), and H. Th. Jongen, P. Jonker, F. Twilt, J. Combin. Theory Ser. B 51 (1991), 256–270 (graphs of structurally stable rational Newton flows). Marin's paper: Publ. Dép. Math. (Lyon) 1987, no. 4B, 1–7.
- **E8.** The text in §16 is replaced by that on the sheet N069.
- **E9 (§11, numerics; added 03:39 PT).** Only 12 of the 14 types are confirmed. The programs read the arrival angle of a separatrix at a small but finite distance from the point, so two edges that arrive at almost the same angle can be put in the wrong order. The example printed for the type "double edge ab, one pendant edge at a and one at b, on different sides" (s = 0.3716, p4 = −6.5011+2.4363i, dl = 0.008786) has the pendant edge at 9·10⁻⁵ rad from the double edge; with angles read much closer to the points it is of the type "on the same side" (degrees of K 2,6). That type (16 of 2.6 million configurations) and the type "triple edge, pendant edges on different sides" (16 configurations, no example on file, not found in 2.7 million own configurations of the auditor) are therefore to be deleted from the table. The other 12 types were confirmed with accurate angles. No proof uses the table.

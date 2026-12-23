Curated by Paata Ivanisvili

# Blind statements A — target `skeleton-sphere-three` (problem N069, three points)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting
A = {a_1,a_2,a_3} are three distinct points of the unit sphere S² ⊂ ℝ³, U(x) = Σ_i log|x − a_i|. *Gradient curves* are the trajectories of X = −∇_S U on S²∖A (spherical gradient). Δ_S U = −3/2 off A, so nondegenerate critical points are local maxima or saddles. A saddle s has two *descending separatrices* (gradient curves that leave s) and two *ascending separatrices* (gradient curves that converge to s). A is *Morse–Smale* if all critical points are nondegenerate and no gradient curve joins two saddles; then descending separatrices end at points of A and ascending ones come from local maxima. The *skeleton* K_A is the graph embedded in S² with the local maxima as vertices and one edge e_s = {s} ∪ (the two ascending separatrices of s) for every saddle s. Types of skeletons are taken up to homeomorphisms of the sphere.

## Claims
**Theorem 1.** Suppose that the three mutual distances |a_1−a_2|, |a_2−a_3|, |a_3−a_1| are different, that A is not contained in a great circle, and that all critical points of U are nondegenerate. Let s be a saddle of U. Then the three distances |s−a_1|, |s−a_2|, |s−a_3| are different, and the two descending separatrices of s end at the two points of A that are nearest to s, one at each of them. In particular A is Morse–Smale.

**Theorem 2 (three points, complete list).** The skeleton of a Morse–Smale configuration of three points is the figure-eight (one vertex with two loops, each of which bounds a disc without the other) if U has one local maximum, and the theta graph (two vertices joined by three edges) if U has two; there are no other cases. For three independent uniform points on the sphere both occur with positive probability, and no other skeleton occurs with positive probability. In particular the digon with a loop (two vertices, two parallel edges and a loop at one of the vertices) does not occur.

**Lemma (one-way lines).** Let A be any three distinct points, p ∉ A a critical point of U, k ∈ {1,2,3}, {i,j} the other two indices, a_k ≠ −p. Let x(t) = p cos t + e sin t, −π < t ≤ π, be the great circle through p and a_k, e the unit tangent vector at p towards a_k, n a unit vector orthogonal to p and e, γ = cot(½∠(p,a_k)). Then for all t with x(t) ∉ A the number n·X(x(t)) has the sign of
  (n·a_i)·(|p−a_i| − |p−a_j|)·T·(T + 2/γ), T = tan(t/2)
(for t = π read T(T+2/γ) as positive), if n·a_i ≠ 0; and n·X(x(t)) = 0 for all t if n·a_i = 0.

## What may be used
From the project's paper on skeletons of gravitational allocation on the sphere (verified; it may be accepted for Theorem 2): for N = 3 a Morse–Smale configuration has at most two local maxima; #saddles = 1 + #maxima; K_A is connected, its faces are the three basins; the graph with vertex set A and one edge for each saddle (joining the end points of its descending separatrices) is connected and is the dual of K_A; the type of a Morse–Smale configuration does not change under small perturbations; the figure-eight and the theta graph occur with positive probability. Moreover the following normal form: let ζ_k = e^{2πi(k−1)/3} and let μ be the Möbius map with μ(ζ_k) = a_k. After relabelling the points and applying a reflection, every A with three different mutual distances that is not contained in a great circle can be put in the position where the critical points of U∘μ are: one local maximum in {|w| > 1, 0 < arg w < π/3}, one saddle in {|w| < 1, 5π/6 < arg w < π}, one saddle in {|w| < 1, 5π/3 < arg w < 2π}, and, if U has two local maxima and nondegenerate critical points, one local maximum and one saddle in {|w| < 1, 0 < arg w < π/3}, and no others.
Standard facts on gradient flows (stable manifold theorem, continuous dependence).

## Not claimed
Nothing for N ≥ 4. Theorem 1 is not claimed for triangles with two equal sides (there a saddle connection may exist), nor for points on a great circle.

## Question on the sheet (for the match)
Nazarov–Sodin–Volberg (2007), Question 12.6: "Choose N independent points a_1,…,a_N uniformly distributed on the Riemann sphere and consider the gradient flow of the random spherical potential V(z) = Σ_i log|z−a_i| − (N/2) log(1+|z|²). Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." Say what the theorems give for N = 3 and whether they are in print.

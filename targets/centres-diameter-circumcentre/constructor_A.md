Curated by Paata Ivanisvili

# N121: centroid, circumcentre and diameter in dimension d >= 4. Part 1: the component orthogonal to the contact points (all d)

Problem: N121, `problems/N121-other-size-functionals-and-other-pairs-of-center/problem.tex`, entry "c(K), o, diam K" of the table (open for d >= 4). Target `centres-diameter-circumcentre`. Started Wednesday 30 December 2026, 02:22 PT; Part 1 written from 07:10 PT.

**Status: Theorems 1 and 2, Corollaries 3 and 4: PROVED** (complete proofs below, by hand; Corollary 3 (a) cites two results of the sheet). **NOT proved:** the exact value of Delta_d for any d >= 4. Section 6 says what is missing; Sections 7 and 8 are numerical and heuristic.

## 1. Claims

Notation. K is a convex body in R^d, g its centroid, B(o,R) the smallest ball that contains K, D = diam K; |.| is the Euclidean norm. A *contact point* is a point of K on the sphere of B(o,R); o lies in the convex hull of the contact points. Delta_d = sup |g-o|/diam K over all convex bodies in R^d. c_d is the sharp constant in |g-o| < c_d R (sheet, equation for c_d).
For m >= 1 let Delta^m = {w in R^{m+1} : w_j >= 0, sum w_j = 1} be the standard simplex with Lebesgue measure dw, and

  q_m(w) = sum_{0<=i<j<=m} w_i w_j = (1 - sum_j w_j^2)/2.

Let T_m be the set of all concave functions T: Delta^m -> [0,infinity), not identically 0, with T^2 <= q_m. For 1 <= m <= d-1 let

  **h_{m,d} = (d-m)/(d-m+1) * sup_{T in T_m} ( int T^{d-m+1} dw / int T^{d-m} dw ),   h*_d = max_{1<=m<=d-1} h_{m,d}.**

> **Theorem 1.** Let K be a convex body in R^d, d >= 2, and let p_0,...,p_n be contact points with o in their convex hull. If v is a unit vector with <p_j - o, v> = 0 for all j, then
>
>   <g - o, v> <= h*_d * diam K.
>
> In particular |g-o| <= h*_d diam K if g-o is orthogonal to p_j - o for all j; and in general |g-o| cos(phi) <= h*_d diam K, where phi is the angle between g-o and the orthogonal complement of the span of the vectors p_j - o (if this complement is not {0}).
> If the p_j are affinely independent with o in the relative interior of their hull, then h*_d can be replaced by the maximum of h_{m,d} over 1 <= m <= n.

> **Theorem 2.** The constant in Theorem 1 cannot be replaced by a smaller one: for 1 <= m <= d-1 and T in T_m there are convex bodies K_eps (0 < eps <= pi/4) with o = 0, R = 1, diam K_eps = D_m := (2+2/m)^{1/2}, contact points p_0,...,p_m that are the vertices of a regular simplex with centre 0, and a unit vector e orthogonal to them with <g(K_eps),e> -> D_m (d-m)/(d-m+1) int T^{d-m+1}/int T^{d-m} as eps -> 0. Consequently **Delta_d >= h*_d** for every d >= 2.

> **Corollary 3.** (a) h_{1,d} = c_d/2. (b) h_{m,d} >= (d-m)/(d-m+1) * (m/(2(m+2)))^{1/2}, with strict inequality. (c) h_{m,d} <= (d-m)/(d-m+1) * (m/(2(m+1)))^{1/2}.

> **Corollary 4 (explicit bodies).** For c >= 0 let T_c(w) = min{ q_m(w)^{1/2}, min_j w_j/c } (T_0 = q_m^{1/2}). Then T_c is in T_m. The bodies K_eps for T = T_c are: the part of the unit ball that lies in the pyramid with the base P (regular m-simplex with its vertices on the unit sphere) and the apex at the height D_m/((m+1)c) above the centre of P, thin in the remaining directions. So Delta_d >= (d-m)/(d-m+1) max_c int T_c^{d-m+1}/int T_c^{d-m}.

> **Conjecture.** Delta_d = h*_d for every d >= 2, and h*_d = h_{m,d} with m = max{1, floor((d-1)/2)}.

For d = 2 (Eggleston) and d = 3 (sheet) the first statement is known: h*_d = c_d/2 there (Section 5).

## 2. Proof of Theorem 1

Let o = 0 and R = 1 (translation and scaling).

**Step 1 (the simplex).** By Caratheodory's theorem there are affinely independent points among the p_j, again called p_0,...,p_n, and numbers mu_j > 0 with sum mu_j = 1 and sum mu_j p_j = 0. As |p_j| = 1, n >= 1. Let P = conv{p_0,...,p_n} and E = span P. As 0 is in the relative interior of P, E is the affine hull of P, and dim E = n. As v is orthogonal to E, n <= d-1.

**Step 2 (decomposition).** Let pi(xi) be the point of P nearest to xi in E. A *face* of P is the hull G of a nonempty subset of the vertices (also G = P); m = dim G, and G has m+1 vertices. Let L_G be the linear space parallel to the affine hull of G. For a point p in the relative interior of G, {xi in E : pi(xi) = p} = p + N_G, where

  N_G = {u in E : <u,p'-p> <= 0 for all p' in P}

is a closed convex cone in L_G^perp that does not depend on the choice of p in the relative interior of G. Let C_G = N_G + E^perp, a closed convex cone in L_G^perp, dim L_G^perp = d-m. The sets A_G = {p+c : p in relint G, c in C_G} are pairwise disjoint and cover R^d, and (p,c) -> p+c preserves the measure (the product of the Lebesgue measures of aff G and L_G^perp), because C_G is orthogonal to L_G.

*(2.1) If p in G, c in C_G and p+c in K, then |c|^2 <= 1-|p|^2.* Let c = u+y, u in N_G, y in E^perp. For p in relint G the definition of N_G with p' = 0 in P gives <u,p> >= 0; by continuity this holds for all p in G. As y is orthogonal to p, <p,c> = <p,u> >= 0. Hence 1 >= |p+c|^2 = |p|^2+2<p,c>+|c|^2 >= |p|^2+|c|^2.

*(2.2) Let G be the hull of the points p_j, j in J, |J| = m+1, and p = sum_J w_j p_j with w in Delta^m. Then 1-|p|^2 = sum_{i<j} w_i w_j |p_i-p_j|^2 <= D^2 q_m(w).* Indeed |p|^2 = sum_j w_j |p_j|^2 - sum_{i<j} w_i w_j |p_i-p_j|^2 (expand both sides, sum w_j = 1), |p_j| = 1 and |p_i-p_j| <= D.

**Step 3 (one face, one direction).** Let M = D max_{1<=m<=n} h_{m,d}. We show that for every face G

(2.3)  int_{K cap A_G} (<x,v> - M) dx <= 0.

If m = 0, then |p| = 1 and (2.1) gives c = 0; so K cap A_G is one point. Let m >= 1 and N = d-m >= 1. For a unit vector omega in C_G and p in G let T_omega(p) = max{tau >= 0 : p+tau omega in K}; the maximum exists, because p in K and K is compact. As K is convex, 0 <= tau <= T_omega(p) implies p+tau omega in K, and T_omega is a concave function on G: if x = p+T_omega(p)omega and x' = p'+T_omega(p')omega, then (1-theta)x+theta x' in K. In polar coordinates c = tau omega of L_G^perp (for N = 1 the unit sphere consists of two points), and with <p+tau omega,v> = tau <omega,v> <= tau,

  int_{K cap A_G} (<x,v>-M)dx = int domega int_G dp int_0^{T_omega(p)} (tau<omega,v>-M) tau^{N-1} dtau <= int domega int_G ( T_omega^{N+1}/(N+1) - M T_omega^N/N ) dp,

where omega runs through the unit vectors of C_G. Fix omega and use barycentric coordinates in G; dp is a constant multiple of dw. By (2.1) and (2.2) T' = T_omega/D, as a function of w, is concave, nonnegative and T'^2 <= q_m. If T' = 0, the inner integral is 0. Otherwise T' is in T_m, and the inner integral is a positive multiple of

  D N/(N+1) int T'^{N+1}dw - M int T'^N dw <= (D h_{m,d} - M) int T'^N dw <= 0.

This is (2.3).

**Step 4.** Summation over all faces G gives int_K (<x,v>-M)dx <= 0, that is, <g,v> <= M <= D h*_d. This proves the first and the last claim. If g is orthogonal to all p_j and g is not 0, take v = g/|g|. In general let g' be the orthogonal projection of g to the orthogonal complement of span{p_j}; if g' is not 0, take v = g'/|g'|, so <g,v> = |g'| = |g| cos(phi). This proves Theorem 1. []

*Remark.* The regions A_G with G different from P are not a loss: by (2.3) their contribution is bounded with the numbers h_{m,d} of lower dimensional simplices. This is why no information about the position of K relative to P x E^perp is needed.

## 3. Proof of Theorem 2

Let p_0,...,p_m be the vertices of a regular simplex P with centre 0 inscribed in the unit sphere of R^m; <p_i,p_j> = -1/m for i different from j, so |p_i-p_j|^2 = 2+2/m = D_m^2. Let N = d-m, T in T_m, T(p) := T(w) for p = sum w_j p_j, let e be a unit vector of R^N, 0 < eps <= pi/4, and

  K_eps = { (p,y) in P x R^N : |y| <= D_m T(p), <y,e> >= |y| cos(eps) }.

*Convex body.* {(p,y) : |y| <= D_m T(p)} is convex, because T is concave; {<y,e> >= |y|cos eps} is a convex cone. T > 0 in the interior of P, because T is concave, nonnegative and not 0; so K_eps has interior points. We replace T by its upper semicontinuous version (this changes T only on the boundary of P); then K_eps is compact.
*Circumscribed ball.* By (2.2), D_m^2 T^2 <= D_m^2 q_m = 1-|p|^2; so K_eps is contained in the unit ball. It contains the unit vectors (p_j,0), whose mean is 0. A ball B(a,r) that contains them satisfies r^2 >= mean of |p_j-a|^2 = 1+|a|^2; hence o = 0 and R = 1.
*Diameter.* For x = (p,y), x' = (p',y') in K_eps we have <p,p'> >= -1/m, because <p,p'> is a convex combination of the numbers <p_i,p_j>, and <y,y'> >= 0, because the angle between y and y' is at most 2eps <= pi/2. So |x-x'|^2 <= 2-2<p,p'>-2<y,y'> <= 2+2/m, with equality for x = (p_0,0), x' = (p_1,0).
*Centroid.* In polar coordinates in R^N, |y| and y/|y| are independent for a random point of K_eps, so

  <g(K_eps),e> >= cos(eps) E|y| = cos(eps) int_P int_0^{D_m T} tau^N dtau dp / int_P int_0^{D_m T} tau^{N-1} dtau dp = cos(eps) D_m N/(N+1) int T^{N+1}/int T^N.

Also <g(K_eps),e> <= E|y|. This proves the first part of Theorem 2; as |g| >= <g,e>, dividing by diam K_eps = D_m and taking the supremum over T and m gives Delta_d >= h*_d. The unit vector e is orthogonal to the contact points (p_j,0), so the constant in Theorem 1 is optimal. []

## 4. Proofs of Corollaries 3 and 4

**Corollary 3.** (a) Let m = 1. The regular 1-simplex is the segment with the end points +-1, D_1 = 2. By Theorem 2 there are bodies with diameter 2R and |g-o|/R arbitrarily close to 2h_{1,d} from below or larger; by the theorem on bodies with diam K = 2R (sheet, Theorem "centroid and circumcentre" (a); d = 2: Dutkevich, Scott) |g-o| <= c_d R, so h_{1,d} <= c_d/2. On the other hand the bodies E5 of the sheet are the bodies K_eps of Theorem 2 for d >= 2, m = 1 and the function T given by the upper boundary of the convex hull F of [-1,1] x {0} and {x^2+y^2 <= 1, y >= (d+1)c_d/d}; for them |g| -> c_d. Their centroid lies on the axis of symmetry in the limit, so 2h_{1,d} >= c_d. (b) Take T = q_m^{1/2}; it is concave, because D_m q_m^{1/2} = (1-|p|^2)^{1/2} on P. Let X = q_m, let IE be the mean over Delta^m, N = d-m. By Jensen's inequality IE X^{(N+1)/2} >= (IE X^{N/2})^{(N+1)/N}, strictly, because X is not constant. So int T^{N+1}/int T^N > (IE X^{N/2})^{1/N} >= (IE X)^{1/2} if N >= 2. For N = 1, IE X/IE X^{1/2} > (IE X)^{1/2}. As IE w_iw_j = 1/((m+1)(m+2)) for i different from j, IE X = m/(2(m+2)). (c) int T^{N+1} <= (max q_m)^{1/2} int T^N, and max q_m = (1-1/(m+1))/2. []

**Corollary 4.** T_c is a minimum of concave functions, nonnegative, positive at the centre, and T_c^2 <= q_m. The condition tau <= D_m T_c(w) means tau^2 <= 1-|p|^2 (p+tau e in the unit ball) and w_j >= c tau/D_m for all j. The m+1 half-spaces w_j >= c tau/D_m of R^m x R contain the facets of P in their boundaries, and these boundaries meet in the point over the centre with 1/(m+1) = c tau/D_m. The rest is Theorem 2. []

## 5. Small dimensions, and what was known

* d = 2: h*_2 = h_{1,2} = c_2/2, Eggleston's constant.
* d = 3: h_{2,3} <= (1/2)(1/3)^{1/2} < 0.2887 by Corollary 3 (c), and c_3/2 = 0.29854...; so h*_3 = c_3/2 = Delta_3 (sheet, Theorem (e)).
* d = 4: h_{3,4} <= (1/2)(3/8)^{1/2} < 0.3063 and c_4/2 = 0.34482...; [numerical] h_{2,4} = 0.3433, so h*_4 = c_4/2. (A rigorous bound h_{2,4} < 0.3447 is a by-product of the certificates of Part 2.)
* d >= 5: h*_d > c_d/2 (known; Corollary 3 (b) with m = 2 and the sheet).
* For all d the sheet has the lower bounds of Corollary 3 (b) and Delta_d = (1/sqrt 2)(1-4/d)+O(d^{-3/2}). By Corollary 3 (b), (c), h*_d has the same asymptotics.

[numerical] Values of h_{m,d} (for m >= 3 only the bodies of Corollary 4, so these are lower bounds up to numerical errors):

| d | c_d/2 | m = 2 | m = 3 | m = 4 | m = 5 | best m |
|---|---|---|---|---|---|---|
| 4 | .34482 | .34327 | - | - | - | 1 |
| 5 | .37406 | .39247 | .374 | - | - | 2 |
| 6 | .39420 | .4250 | .4196 | - | - | 2 |
| 7 | .40890 | .44768 | .44984 | - | - | 3 |
| 8 | - | .465 | .47256 | .46839 | - | 3 |
| 9 | - | - | .490 | .48981 | - | 3 or 4 |
| 10 | - | - | - | .50648 | .50349 | 4 |

The optimal T for m = 2 is found numerically (`code/shape2b.py`): F = {0 <= tau <= D_2 T} is the convex hull of P and the cap {tau >= (d+1)gamma/d} of the unit ball, gamma = D_2 h_{2,d}, cut by three planes through the edges of P. The height (d+1)gamma/d of the cap follows from the first variation along the rays from the vertices.

## 6. What is missing for the conjecture: the tilted case

Let v = g/|g| (o = 0, R = 1) and s_j = <p_j,v>, sum mu_j s_j = 0. Theorem 1 settles the case that all s_j vanish. For the general case the following identity removes the shape of the contact simplex, but I cannot finish the argument.

**Lemma 5 (proved).** Suppose that v is not in E = span{p_j}, write x = xt+Xv with xt in v^perp, let pt_j = p_j-s_jv, and let l be the linear function on v^perp with l(pt_j) = s_j that vanishes on the orthogonal complement of span{pt_j}. Then for all real C and M

  |K| (|g|-M) = int_K ( X-(1-C) l(xt)-M ) dx.

*For a face G of conv{pt_j} with m+1 vertices, w in Delta^m, p(w) = sum_J w_j p_j, and a unit vector omega = omegat+omega_v v with omegat in the normal cone of G (in v^perp), let T(w) = max{tau >= 0 : p(w)+tau omega in K}. Then T is concave, and*

  T^2+2T( omega_v l(w)+<pt(w),omegat> ) <= D^2 q_m(w),  l(w) = sum_J w_j s_j,  <pt(w),omegat> >= 0.

*Proof.* v and the pt_j: sum mu_j pt_j = 0, and the pt_j are affinely independent, because v is not in E; so l exists. int_K xt dx = 0, because g is a multiple of v; hence int_K l(xt)dx = 0. This gives the identity. The inequality is |p(w)+tau omega|^2 <= 1 together with (2.2), <p(w),omega> = <pt(w),omegat>+omega_v l(w), and 0 in conv{pt_j}. []

So for a given number C only the heights s_j (and D) enter. If all s_j = 0 this is the proof of Theorem 1. *Why it does not finish.* (i) [heuristic] The ball is invariant under rotations; therefore a rotation of the upper part of an extremal body against its base changes |g| only through the small volume near the base. In the family of Corollary 4 the second variation in the tilt vanishes at the orders 1 and 1/n as n = m -> infinity with (d-m)/m bounded. So the tilt inequality needs exact information on the optimal T, as in the case m = 1, where the sheet uses numbers. (ii) [heuristic] For large d also positions far from s = 0 (v in the span of a regular simplex, pointing away from the centre of a face with m+1 of n+1 vertices, n-m small) have the same value up to relative order d^{-2}. So for large d the maximum is decided by terms of order d^{-3}, and the conjecture is not supported by the present asymptotics; it is supported by the numerics of Section 7.

## 7. Numerical evidence for the conjecture (not used)

* Regular contact triangle (m = 2), direction v tilted by the angle phi against the normal of the triangle, all bodies in the unit ball that contain it (`code/tilt2.py`): the largest value of <g,v> is (1-0.066 phi^2), (1-0.063 phi^2), (1-0.054 phi^2) times the value for phi = 0, for d = 4, 5, 7 and phi <= 0.4, the same in all directions.
* Regular m-simplices, m = 1,...,8, d-m-1 in {m-1,m,m+1}, tilts 0.15 and 0.3 towards and away from a vertex, bodies as in Corollary 4 with one free parameter for the distinguished facet (`code/tilt_large_n2.py`): always a decrease, between 0.02 phi^2 and 0.48 phi^2.
* d = 4: contact triangles that are not regular give smaller quotients (0.975 of the value of the regular one at the angles 1.0, 1.0; older computation on the sheet's target `centroid-circumcentre-diameter`).
* For d >= 5 the constraints |x-p_j| <= D are not active for the optimal body over a regular triangle (`code/tri_opt.py`).

## 8. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T1 | <g-o,v> <= h*_d D for v orthogonal to contact points with o in their hull | [proved] |
| T2 | sharpness, Delta_d >= h*_d | [proved] |
| C3 (a) | h_{1,d} = c_d/2 | [proved], cites the sheet (|g-o| < c_d R; bodies E5) |
| C3 (b), (c), C4 | bounds for h_{m,d}, explicit bodies | [proved] |
| L5 | reduction of the tilted case to the heights | [proved], no consequence drawn |
| Conj | Delta_d = h*_d | [numerical evidence], open for every d >= 4 |
| Table in 5, Section 7 | | [numerical] |

## 9. Literature and credit

The lower bounds of Corollary 3 (b), the asymptotic formula and the case m = 1 are on the sheet of N121 (own earlier work of the project). Polar coordinates about the span of the contact points are used there for one contact pair. New here as far as I can tell: the decomposition by the faces of the contact simplex, the identity (2.2) in this context (it is the standard formula for the squared distance in barycentric coordinates; it reduces every contact simplex to the regular one), the numbers h_{m,d}, Theorem 1 with its sharpness, and the conjecture. I made no literature search for this part; the question itself is from Nazarov, Ryabogin and Yaskin, arXiv:2305.15646.

## 10. Where an auditor should attack

1. (2.1): <p,c> >= 0 uses 0 in P and u in N_G; for G = P the cone N_G is {0}.
2. (2.2) for faces G that do not contain 0: only |p_j| = 1 and |p_i-p_j| <= D are used.
3. Step 3 for N = 1 and for directions omega with <omega,v> < 0.
4. The definition of T_m contains no symmetry; the supremum may be attained by a function that is not symmetric (then |g| would even be larger than <g,e> in Theorem 2; the statements are not affected).
5. Theorem 2: the diameter is exactly D_m, and the cone condition gives <y,y'> >= 0.
6. Corollary 3 (a): which results of the sheet are cited.

## 11. Proposed text for the sheet (LaTeX)

\begin{theorem}\label{t:orth}
For $1\le m\le d-1$ let $h_{m,d}=\frac{d-m}{d-m+1}\sup_T\int T^{d-m+1}/\int T^{d-m}$, where $T$ runs through the concave functions $T\ge0$ on the simplex $\{w\in\mathbb R^{m+1}:w_j\ge0,\sum w_j=1\}$ with $T^2\le\sum_{i<j}w_iw_j$, and let $h^*_d=\max_mh_{m,d}$. If $v$ is a unit vector orthogonal to $p_j-o$ for contact points $p_j$ whose convex hull contains $o$, then $\langle g-o,v\rangle\le h^*_d\operatorname{diam}K$, and the constant is optimal. In particular $\Delta_d\ge h^*_d$. We have $h_{1,d}=\frac12c_d$.
\end{theorem}
\noindent So $\Delta_d=h^*_d$ would follow if the distance could not be increased by tilting $g-o$ against the contact simplex; numerically this is so, and the maximum is attained for $m=\max\{1,\lfloor(d-1)/2\rfloor\}$.

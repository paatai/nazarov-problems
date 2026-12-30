Curated by Paata Ivanisvili

# N121: centroid, circumcentre and diameter in dimension 4. Part 3: bodies of diameter close to 2R

Problem N121, entry "c(K), o, diam K" of the table (open for d >= 4). Target `centres-diameter-circumcentre`. Text begun Wednesday 30 December 2026, 08:42 PT. Part 1: `constructor_A.md`, Part 2: `constructor_A_part2.md`.

**Status: complete, with ledger (Section 7). The exact value of Delta_4 is NOT claimed; eps_0 is not explicit.**

## 1. Claims

K convex body in R^4, g centroid, B(o,R) smallest ball that contains K, D = diam K. c_4 = 0.68964... is the best constant in |g-o| < c_4 R (Theorem (a) of the sheet; target `centroid-circumcentre`, constructor_A3.md, called [A3] here). Delta_4 >= c_4/2 is known. Always o = 0 and R = 1 in the proofs, h = (5/4)c_4 = 0.862...

> **Theorem 13.** There is a number eps_0 > 0 such that |g-o| < (c_4/2) diam K for every convex body K in R^4 with diam K >= (2-eps_0)R.

> **Corollary 14.** If Delta_4 > c_4/2, then the supremum Delta_4 is attained by a generalized body (a Hausdorff limit K_0 of convex bodies K_n together with the weak limit of the uniform probability measures on K_n) with 2.8 R^2 <= D^2 <= (2-eps_0)^2 R^2.

So with Theorem 12 of Part 2 the question "Delta_4 = c_4/2 ?" is a compact problem: the bodies near the known extremal ones (D = 2R) are settled, although equality is approached there, and what remains is a strict inequality on a compact set. The number eps_0 is not computed; the proof of Lemma 15 uses compactness.

*Proof of Corollary 14.* Let K_n be convex bodies with R = 1, o = 0 and |g_n|/D_n -> Delta_4 > c_4/2. By Theorems 12 and 13, 2.8 < D_n^2 < (2-eps_0)^2 for large n. A subsequence converges as described; R, o, D and the centroid are continuous. []

**Idea.** Near D = 2R the contact points lie near two antipodal points e, -e, or they are high (in the direction v = g/|g|). We cut K by half-planes that begin at a chord whose end points are near e and -e. If the chord can be chosen a little below o, then every half-plane gives a negative contribution to int_K (<x,v>-M)dx, M = (c_4/2)D. If not, the contact points near e or -e have a horizontal spread b > 0; then only half-planes within the angle O(b) of v can contribute positively, in total O(b^3)F, while by a theorem of K. Ball the other half-planes contribute at most -const b^3 log(1/b) F.

## 2. Stability of the inequality |g-o| < c_4 R

Let N_* be the plane set in {(x,y): y >= 0} that is the union of the segments [0,(cos chi,sin chi)], chi_* <= chi <= pi/2, and of the triangle conv{0,(1,0),(cos chi_*,sin chi_*)}, where sin chi_* = h. For orthogonal unit vectors e, v let

  E(e,v) = {xe+yv : (|x|,y) in N_*} = conv({e,-e} u {unit vectors x in span(e,v) : <x,v> >= h}).

**Lemma 15.** Let K_n be convex bodies in R^4 with o = 0, R = 1, v = g_n/|g_n| the same vector for all n, and |g_n| -> c_4. Then there are unit vectors e_n orthogonal to v with d_H(K_n,E(e_n,v)) -> 0.

*Proof.* We use the notation of [A3]: gamma = c_4, eps = 4(1-h) = 4-5c_4 (so 0 < eps < h), kappa, conditions (C), Proposition 11. For a compact convex set M in the unit half-disc {y >= 0} that contains [0,1]x{0} let Phi(M) = int_M (sx+tau y-gamma)y^2 dxdy, m(M) = int_M y^2 dxdy.

*Step 1: low points.* There is eps' < eps such that <y,v> >= -eps' for all y in K_n and all large n. Otherwise there are y_n in K_n (for a subsequence) with liminf <y_n,v> <= -eps. In polar coordinates about y_n the mean of <x,v> over a segment [y_n,z], with the density r^3, is (<y_n,v>+4<z,v>)/5. So |g_n| = (<y_n,v>+4 E<z,v>)/5, where E is the mean over the end points z in the boundary of K_n with respect to the cone measure. As |g_n| -> c_4 = (4-eps)/5, <y_n,v> -> -eps and E<z,v> -> 1. So the uniform measures on K_n concentrate near a segment [y,v], <y,v> = -eps. By Remark (2.1) below K_n -> [y,v]. But K_n has contact points with 0 in their convex hull, and the limits of contact points are unit vectors in [y,v] with 0 in their convex hull; hence -v is in [y,v], a contradiction.

(2.1) If x_n in K_n, x_n -> x, and rho <= 1, then K_n n B(x,rho) contains x_n+(rho/4)(K_n-x_n) for large n and has at least the fraction (rho/4)^4 of the volume of K_n. So a closed set near which the uniform measures concentrate contains every limit point of the K_n.

*Step 2: compactness.* **Claim.** For every eta > 0 there is c(eta) > 0 with Phi(M) <= -c(eta)m(M) for all (s,tau,M) that satisfy the hypotheses of Proposition 11 and s >= -eps', unless |s|+|tau-1| <= eta and d_H(M,N_*) <= eta.
If this fails, there are such (s_n,tau_n,M_n), all outside of the exceptional set, with limsup Phi(M_n)/m(M_n) >= 0, and we may assume (s_n,tau_n,M_n) -> (s,tau,M).
(i) M has no interior points. Then M lies in {y = 0}, so Phi(M_n)/m(M_n) = s x_n-gamma+o(1), where x_n is the mean of x over M_n with the density y^2. By Lemma B of [A] (applied to thin bodies in R^4 with the profile M_n; (0,0) and (1,0) are in M_n) -3/5 <= x_n <= 4/5. As s <= kappa^{-1/2} < h and s >= -eps > -h, we get s x_n <= (4/5)max(s,|s|) < (4/5)h = gamma with a fixed distance: a contradiction.
(ii) M has interior points. Then Phi(M) >= 0. If l(u) = s cos chi+tau sin chi <= h for all directions u of M, then Phi(M) < 0 by (5.1) of [A3]. Otherwise the inequality in (C) passes to the limit for the directions chi in the interior of the interval of directions of M with l(u_chi) > h (these are directions of M_n for large n), and by continuity (C) holds for M. The proof of Proposition 11 uses only that M contains [0,1]x{0} (not that it is all of M n {y = 0}) and works for -eps < s <= kappa^{-1/2}. So Phi(M) < 0 if (s,tau) is not (0,1). Let (s,tau) = (0,1) and Phi(M) = 0. Then all inequalities in the proof of Lemma H and in Section 6 (b) of [A3] are equalities: M = M° = M'' (closed convex sets with interior points that differ by null sets), V(chi_1,chi_2) = 0, hence X_2 = 0, i.e. chi_2 = pi/2 (the integrand of (6.1) is positive on (0,X_2) otherwise), chi_2 = chi_m (V increases strictly if chi_2 is lowered from chi_m), and w(psi) = 0 for psi = pi/2-chi_1. As w'(psi) = cos^2 psi (1-sin psi)(cos psi-h) and w(arccos h) = 0, this means cos psi = h. So M = N_*, a contradiction.

*Step 3.* Let P_n be a finite set of contact points of K_n with 0 in conv P_n. By (4.3) of [A3] the integral of <x,v>-gamma over K_n is the sum over at most 5 contact points p_j in P_n (Lemma G; the convex combinations in its proof can be taken with at most 5 points) of the integrals over directions omega orthogonal to p_j of Phi(M_{j,omega}); the volume is the same with m in place of Phi. The integral is |K_n|(|g_n|-c_4) >= -o(1)|K_n|. By Step 2 the part of the volume in the slices M_{j,omega} that are not eta-good (|s_j|+|<omega,v>-1| <= eta, d_H(M_{j,omega},N_*) <= eta) tends to 0 for every eta > 0. Pass to a subsequence such that K_n -> K_0, the number of the p_j is constant, the p_j converge, and for every j and every integer k >= 1 the fraction of the volume of K_n in the (1/k)-good slices at p_j converges, to a number a_j(k). Then sum_j a_j(k) = 1 for every k, and a_j(k) decreases with k. Let Q be the set of the limits of those p_j with lim_k a_j(k) > 0; for these j the numbers a_j(k) add up to 1 for every k. Q consists of at most 5 unit vectors orthogonal to v and is not empty. For p in Q let N(p) = {xp+yv : (x,y) in N_*}. Good slices lie in K_n, so N(p) is contained in K_0; and by (2.1) K_0 is contained in the union of the N(p), p in Q. So K_0 is this union. K_0 n v^perp is the union of the segments [0,p], p in Q, and convex. As Q is finite, Q is {e} or {e,-e}. In the first case the unit vectors in K_0 = N(e) are e and vectors with <x,v> >= h; 0 is not in their convex hull, but it is in the convex hull of the limits of the P_n, a contradiction. So K_0 = E(e,v). As every subsequence has such a subsequence, the lemma follows. []

(The proof works for every d >= 3, with y^{d-2} in place of y^2.)

## 3. A plane lemma

Let 𝔻 be the closed unit disc in the (a,r)-plane. For |mu| <= 1/50 and 0 <= sigma <= 1/50 let S(mu,sigma) be the class of the compact convex sets S with interior points in 𝔻 n {r >= mu} that contain [-(1-sigma),1-sigma]x{mu}. For nu = (nu_1,nu_2) let [S,nu]_mu be the mean of nu_1 a+nu_2 r over S with the density (r-mu)^2.

**Lemma 16.** There is an absolute constant C_1 >= 1 such that for S in S(mu,sigma) and |nu| <= 1:
(a) if nu_2 >= 0, then [S,nu]_mu <= c_4|nu|+C_1(|mu|+sigma);
(b) if mu < 0, |nu_1| <= 1/200 and nu_2 >= 1-1/200, then [S,nu]_mu <= c_4|nu|-|mu|/10+sigma;
(c) if nu_2 < 0, then [S,nu]_mu <= |nu_1|+|mu|.

*Proof.* (0) *Let mu = sigma = 0. Then [S,nu]_0 <= c_4|nu|, and 5[S,(0,1)]_0 <= 4 max_S r.* Take orthonormal vectors e, v_0, z_1, z_2 in R^4 and K' = {ae+rv_0+z : (a,r) in S, z in span(z_1,z_2), |z| <= eps r}. This is a convex body, e and -e are in K', and K' is contained in the ball of radius (1+eps^2)^{1/2} about 0. The volume of the slice over (a,r) is pi eps^2 r^2. The smallest ball B(o',R') containing K' has R'^2 >= 1+|o'|^2 (because of e and -e) and R'^2 <= 1+eps^2, so |o'| <= eps. |g-o'| < c_4R' and eps -> 0 give the first claim. The second one is Lemma B of [A] for the point e: 5<g,v_0> <= 4h_{K'}(v_0)+<e,v_0>.

(a) Let eta = max_S(r-mu) > 0. *If eta <= 1/20:* by Lemma B (as in (0), with the point ∓(1-sigma)e) the mean of ±a is at most (4-(1-sigma))/5 <= 0.61, and r <= mu+eta <= 0.07 on S. So [S,nu]_mu <= 0.61|nu_1|+0.07 nu_2 <= 0.62|nu| < c_4|nu|. *If eta > 1/20:* let S' = conv(S u {(1,0),(-1,0)}) n {r >= 0}. The points (±1,0) have distance at most |mu|+sigma from S. So S' differs from S by a set of area at most C(|mu|+sigma), the densities r^2 and (r-mu)^2 differ by at most 3|mu|, and the integral of (r-mu)^2 over S is at least the one over a triangle with the base 2(1-sigma) and the height eta, which is (1-sigma)eta^3/6 >= c > 0. Hence [S,nu]_mu <= [S',nu]_0+C(|mu|+sigma), and (0) applies to S'.

(b) Let theta = |mu|. The map (a,r) -> (a',r') = ((1+theta)^{-1/2}a,(r+theta)/(1+theta)) maps 𝔻 n {r >= -theta} into 𝔻 n {r' >= 0}: with r = (1+theta)r'-theta we have 1-r^2 = (1-r)(1+r) = (1+theta)(1-r')·(1+r'-theta(1-r')) <= (1+theta)(1-r'^2), so a'^2 <= 1-r'^2. The density (r+theta)^2 becomes a multiple of r'^2. Let S' be the image of S. It contains [-(1-sigma'),1-sigma']x{0}, sigma' <= sigma+theta/2 <= 0.03. If a'_0, r'_0 are the means of a', r' over S' with the density r'^2, then

(3.1)  [S,nu]_mu = nu_1(1+theta)^{1/2}a'_0+nu_2((1+theta)r'_0-theta) <= [S',nu]_0+|nu_1|theta-nu_2 theta(1-r'_0).

*If [S',nu]_0 <= c_4|nu|-0.005,* then [S,nu]_mu <= c_4|nu|-0.005+theta/200 <= c_4|nu|-theta/10, because theta <= 1/50. *Let [S',nu]_0 > c_4|nu|-0.005.* Then nu_2r'_0 >= c_4 nu_2-0.01, r'_0 >= 0.679. By (0), (mean of r') <= (4/5)max r' (apply Lemma B with a point of the base), so eta' = max_{S'}r' >= 0.848, and the integral m of r'^2 over S' is at least (1-sigma')eta'^3/6 >= 0.098. Let S'' = conv(S' u {(1,0),(-1,0)}). A point of S'' at the height r has the form t_0y+t_1(1,0)+t_2(-1,0) with y in S', t_0+t_1+t_2 = 1 and t_0 >= r/eta' >= r. The point t_0y+t_1(1-sigma',0)+t_2(-(1-sigma'),0) is in S' and has the horizontal distance |t_1-t_2|sigma' <= (1-r)sigma' from it. So at the height r the section of S'' is longer than the one of S' by at most 2sigma'(1-r). With (0) for S'':
 m([S',nu]_0-c_4|nu|) <= int_{S''\S'} (c_4|nu|-nu_1a-nu_2r)r^2 <= 2sigma' int_0^1 (1-r)(c_4+0.005-0.995r)^+ r^2 dr <= 0.0230 sigma'
(the zero of the bracket is z = 0.6982 and the integral is 0.995(z^4/12-z^5/20) = 0.01145). So [S',nu]_0 <= c_4|nu|+0.235sigma'. In particular nu_2r'_0 <= c_4+0.005+0.0071, r'_0 <= 0.706. Now (3.1) gives
 [S,nu]_mu <= c_4|nu|+0.235(sigma+theta/2)+0.005theta-0.995·0.294theta <= c_4|nu|+0.235sigma-0.169theta.

(c) r >= mu >= -|mu| on S. []

(The true coefficient of mu at mu = 0 is 0.285 [numerical, code/chord_heights.py]; 1/10 is enough.)

## 4. Half-planes through a chord

Let K be a convex body in the unit ball of R^4 (o = 0, R = 1), v a unit vector and M > 0. Let P, Q be two different points of K, e' = (P-Q)/|P-Q|, and let m be the component of P orthogonal to e'; it is also the one of Q. So P = m+a_Pe', Q = m-a_Qe'. Suppose

(4.1)  a_P, a_Q >= 1-sigma, and |m|, sigma, |<v,e'>| <= 1/200.

Write v = v_ee'+|v'|v_1 with a unit vector v_1 orthogonal to e'. For a unit vector omega orthogonal to e' (they form a 2-sphere Omega) let psi be the angle between omega and v_1, mu = <m,omega>, K_omega = {(a,r) : r >= 0, m+ae'+r omega in K} and f(omega) = int_{K_omega} r^2 da dr. Then |K| = int_Omega f, and

(4.2)  int_K (<x,v>-M)dx = int_Omega f(omega)E(omega)d omega,

where E(omega) is the mean of <m+ae'+r omega,v>-M over K_omega with the density r^2.

**Lemma 17.** With the constant C_1 of Lemma 16,
(i) E(omega) <= c_4-(3/10)sin^2 psi+|m|sin psi+C_1(|mu|+sigma)-M if psi <= pi/2;
(ii) E(omega) <= c_4-(3/10)sin^2 psi+|m|sin psi-|mu|/10+sigma-M if psi <= 1/20 and mu < 0;
(iii) E(omega) <= 1/50-M if psi > pi/2.

*Proof.* |m+ae'+r omega|^2 = |m|^2+a^2+r^2+2r mu <= 1 and |mu| <= |m| give a^2+(r+mu)^2 <= 1. So S = K_omega+(0,mu) lies in 𝔻 n {r >= mu} and belongs to S(mu,sigma) (if f(omega) > 0). With the new coordinate r+mu, called r again,
 <x,v> = <m,v>-mu<omega,v>+a v_e+r<omega,v>, <omega,v> = |v'|cos psi.
Here <m,v>-mu<omega,v> = |v'|<m,v_1-cos psi omega> <= |m|sin psi. So E(omega) <= |m|sin psi+[S,nu]_mu-M, nu = (v_e,|v'|cos psi), |nu|^2 = 1-|v'|^2 sin^2 psi, |nu| <= 1-0.49 sin^2 psi, and 0.49c_4 > 3/10. Now use Lemma 16; in (ii) |nu_1| <= 1/200 and nu_2 >= |v'|cos(1/20) > 0.995. []

**Lemma 18 (K. Ball).** The set G = {r omega : omega in Omega, 0 <= r^3 <= f(omega)} is convex.
*Proof.* f(omega) = int_0^infty L(r omega)r^2dr, where L(y) is the length of the intersection of K with the line m+y+Re'. L is concave on the projection of K by the Brunn-Minkowski inequality, hence log-concave. For log-concave L the function y -> (int_0^infty L(ry)r^2dr)^{-1/3} is convex and positively homogeneous of degree 1 (K. Ball, Studia Math. 88 (1988), Theorem 5; the proof of the triangle inequality does not use that L is even). []

## 5. Proof of Theorem 13

Suppose that the theorem is false. Then there are convex bodies K_n with o = 0, R = 1, D_n -> 2 and |g_n| >= (c_4/2)D_n. As |g_n| < c_4, we have D_n < 2 and |g_n| -> c_4. Let v = g_n/|g_n| be the same vector for all n and M_n = (c_4/2)D_n. By Lemma 15 we may assume that K_n -> E(e,v) with a fixed unit vector e orthogonal to v (apply rotations that fix v). We omit the index n; "for large n" is always understood. The constants C_1, C_2, ... are absolute. Let

  K_1 = 20(1+C_1)+100,  r_0 = min(10^{-4}/K_1, m_0),

where m_0 in (0,1/200] is an absolute constant that is chosen in Case 1.

Let P_n = {p_j} be a finite set of contact points with sum lambda_jp_j = 0, lambda_j > 0, sum lambda_j = 1. Unit vectors in E(e,v) are e, -e and vectors with <x,v> >= h. So for large n every p_j belongs to one of the sets

  A : |p_j-e| <= r_0;  B : |p_j+e| <= r_0;  F : <p_j,v> >= 0.8.

We have int_K(<x,v>-M)dx = |K|(|g|-M) >= 0. We derive a contradiction.

**Case 1: there are p in P_n n A and q in P_n n B with <p+q,v> <= -(K_1/2)|p+q|^2.** Take P = p, Q = q in Section 4. Then m = (p+q)/2 (because |p| = |q|), a_P = a_Q = (1-|m|^2)^{1/2}, sigma = |m|^2, <m,v> <= -K_1|m|^2, and |m| <= r_0 <= m_0. m is not 0, because D < 2. M >= (c_4/2)|p-q| = c_4(1-|m|^2)^{1/2} >= c_4-c_4|m|^2. Let H = -<m,v_1> = -<m,v>/|v'| >= K_1|m|^2. Then

(5.1)  mu = <m,omega> = -H cos psi+<m,omega-cos psi v_1>, |<m,omega-cos psi v_1>| <= |m|sin psi.

*psi <= 1/20, mu < 0.* |mu| >= 0.9H-|m|sin psi, so by Lemma 17 (ii)
 E <= -(3/10)sin^2 psi+1.1|m|sin psi-0.09K_1|m|^2+2|m|^2 <= (1.21/1.2+2-0.09K_1)|m|^2 < 0.
*psi <= 1/20, mu >= 0.* By (5.1) 0 <= mu <= |m|sin psi and |m|sin psi >= 0.9H >= 0.9K_1|m|^2, so |m| <= sin psi/(0.9K_1). By Lemma 17 (i)
 E <= -(3/10)sin^2 psi+(1+C_1)|m|sin psi+(1+C_1)|m|^2 <= sin^2 psi(-3/10+(1+C_1)/(0.9K_1)+(1+C_1)/(0.9K_1)^2) < 0.
*1/20 < psi <= pi/2.* E <= -(3/10)sin^2(1/20)+(1+2C_1)|m|+(1+C_1)|m|^2 < 0 if |m| <= m_0. *psi > pi/2.* E <= 1/50-M < 0.
So the integral (4.2) is negative, a contradiction.

**Case 2: <p+q,v> > -(K_1/2)|p+q|^2 for all p in P_n n A, q in P_n n B.** Let Lambda_A, Lambda_B, Lambda_F be the sums of the lambda_j over the three sets and Z = sum_F lambda_jp_j. So |Z| <= Lambda_F and <Z,v> >= 0.8Lambda_F.

*Masses.* |<p,v>| <= r_0 on A u B, so 0 = sum lambda_j<p_j,v> >= -r_0+0.8Lambda_F and Lambda_F <= 2r_0. The components in the direction e give |Lambda_A-Lambda_B| <= r_0+Lambda_F. So Lambda_A, Lambda_B are between 0.45 and 0.55. Let P and Q be the means of p over A and of q over B with the weights lambda_j/Lambda_A and lambda_j/Lambda_B, and IE_A, IE_B the corresponding expectations. P and Q are in K. Let

  b^2 = (1-|P|^2)+(1-|Q|^2) = IE_A|p-P|^2+IE_B|q-Q|^2.

b <= 3r_0, and b -> 0 as n -> infinity, because the contact points of A and B converge to e and -e.

*Barycentre.* Lambda_AP+Lambda_BQ+Z = 0. Hence |Lambda_A|P|-Lambda_B|Q|| <= Lambda_F, and with 1-|P|, 1-|Q| <= b^2 we get |Lambda_A-Lambda_B| <= Lambda_F+b^2. As Lambda_A(P+Q) = -Z-(Lambda_B-Lambda_A)Q and |<Q,v>| <= r_0,

(5.2)  |P+Q| <= 5(Lambda_F+b^2),  <P+Q,v> <= -1.4Lambda_F+0.05b^2.

We average the assumption of Case 2 over p and q (independently). IE|p+q|^2 = |P+Q|^2+b^2, so
 -1.4Lambda_F+0.05b^2 >= -(K_1/2)(50Lambda_F^2+50b^4+b^2).
As 25K_1Lambda_F <= 0.01 and 25K_1b^2 <= 0.01, this gives 1.39Lambda_F <= (0.06+K_1/2)b^2. So

(5.3)  Lambda_F <= K_1b^2,  |P+Q| <= 6K_1b^2.

b > 0: if b = 0, then |P| = |Q| = 1 and P = -Q, so D = 2, which is excluded.

*The contact points of A and B have almost no vertical spread.* Fix p in A and average over q only: <p+Q,v> >= -(K_1/2)(|p+Q|^2+b^2) and |p+Q|^2 <= 2|p-P|^2+2|P+Q|^2. With <P+Q,v> <= 0.05b^2 and |P+Q|^2 <= 36K_1^2b^4 <= 0.1b^2 we get for z_p = <p-P,v>
 z_p = <p+Q,v>-<P+Q,v> >= -K_1|p-P|^2-K_1b^2.
IE_Az_p = 0, so IE_A|z_p| = 2IE_Az_p^- <= 4K_1b^2; and |z_p| <= 2r_0. So IE_Az_p^2 <= 8K_1r_0b^2 <= 10^{-3}b^2. The same is true for B.

*A contact point with a large horizontal distance.* By symmetry (e and -e) let IE_A|p-P|^2 >= b^2/2. Let e', m, v_e, v', v_1 belong to the chord [P,Q] as in Section 4. For p in A write p-P = alpha_pe'+beta_pv_1+h_p with h_p orthogonal to e' and v_1. For unit vectors p near e' the number <p,e'> = (1-|y|^2)^{1/2} is a function of the component y of p orthogonal to e' with a Lipschitz constant at most 5r_0. So IE_Aalpha_p^2 <= 25r_0^2b^2. Since beta_p = (z_p-alpha_pv_e)/|v'|, IE_Abeta_p^2 <= 3·10^{-3}b^2. Hence IE_A(|h_p|^2-beta_p^2) >= 0.48b^2, and there is a p in A with |h_p|^2-beta_p^2 >= 0.48b^2. We fix it and put w = beta_pv_1+h_p, the component of p-P orthogonal to e'. Then |w| >= b/2, and the angle alpha between w and v_1 is in (pi/4,3pi/4).

*The half-planes through the chord [P,Q].* m is the component of (P+Q)/2 orthogonal to e', so |m| <= 3K_1b^2. a_P = (|P|^2-|m|^2)^{1/2} >= 1-b^2-|m|^2 >= 1-2b^2, the same for a_Q; so sigma = 2b^2. D^2 is at least the average of |p-q|^2 over A and B, which is |P-Q|^2+b^2 = 4-b^2-|P+Q|^2 >= 4-2b^2; so M = (c_4/2)D >= c_4-b^2. By Lemma 17 (i), (iii)

(5.4)  E(omega) <= -(3/10)sin^2 psi+C_2b^2 for psi <= pi/2, E(omega) <= -1/2 for psi > pi/2,

C_2 = 3K_1+C_1(3K_1+2)+1. Let C_3 = 5C_2^{1/2} and W = {omega : psi <= C_3b}. For C_3b <= psi <= pi/2 we have sin psi >= 2psi/pi, (3/10)sin^2 psi >= 0.12psi^2 >= 3C_2b^2 and so E(omega) <= -(2/10)sin^2 psi <= -0.08psi^2. Hence

(5.5)  0 <= int_Omega fE <= C_2b^2 int_W f - 0.08 int_{C_3b <= psi <= 1} psi^2 f - (a multiple > 0 of int_{psi > 1} f).

*Lower bound for f outside of W.* conv{P,Q,p} is in K; so in the direction w/|w| we have f >= (a_P+a_Q)|w|^3/12 >= |w|^3/8, and w_0 = w/2 is in the convex set G of Lemma 18; |w_0| >= b/4. Let (chi,y) be polar coordinates on Omega about w/|w|: chi in [0,pi] is the angle to w, y in [0,2pi) the azimuth, d omega = sin chi d chi dy. For a given y let F(y) be the maximum of f over the points of W with the azimuth y (0 if there are none; f^{1/3} is the radial function of G, so f is upper semicontinuous and the maximum is attained). f <= 1. The points of W with the azimuth y form an arc of length at most 2C_3b, so

(5.6)  int_W f <= 2C_3b int F(y)dy.

Let F(y) > 0, let omega_y in W be a point with f(omega_y) = F(y), and chi_y its angle to w; |chi_y-alpha| <= C_3b, so sin chi_y >= 0.7. For 2C_3b <= zeta <= 1/4 let omega be the point with the azimuth y and the angle chi_y-zeta > 0. The triangle with the vertices 0, w_0, F(y)^{1/3}omega_y is in G and contains rho omega with
 1/rho = (sin(chi_y-zeta)F(y)^{-1/3}+sin zeta/|w_0|)/sin chi_y <= (F(y)^{-1/3}+4zeta/b)/0.7 <= F(y)^{-1/3}·5zeta/(0.7b)
(F <= 1, zeta >= b). So f(omega) >= rho^3 >= 10^{-3}F(y)b^3/zeta^3. The angle psi of omega satisfies C_3b <= zeta/2 <= zeta-C_3b <= psi <= zeta+C_3b <= 1, and sin(chi_y-zeta) >= 1/2. So

(5.7)  int_{C_3b <= psi <= 1} psi^2 f >= int F(y) int_{2C_3b}^{1/4} (zeta^2/4)·10^{-3}(b/zeta)^3·(1/2) d zeta dy >= 10^{-4} b^3 log(1/(8C_3b)) int F(y)dy.

(5.5), (5.6) and (5.7) give 0 <= (2C_2C_3-8·10^{-6} log(1/(8C_3b))) b^3 int F(y)dy - (a term >= 0 that vanishes only if f = 0 almost everywhere outside of W). For small b the bracket is negative. So int F = 0, f = 0 almost everywhere on W and then, by (5.5), almost everywhere on Omega, and |K| = 0. This is a contradiction. [][]

## 6. Remarks

1. *Where d = 4 is used.* In dimension d the half-planes through a chord have the density r^{d-2} and omega runs through S^{d-2}. Sections 2-4 and Case 1 are the same. In Case 2 the positive part is O(b^3)·int F, and the other part contains int zeta^2(b/zeta)^{d-1}d zeta over (Cb,1/4): this is of order b^2 for d = 3, b^3 log(1/b) for d = 4, and b^3 for d >= 5. So the proof also works for d = 3 (where the global statement is known), and it gives nothing for d >= 5. For d >= 5 the statement is not needed for the value of Delta_d, since Delta_d >= h*_d > c_d/2 and |g-o| < c_dR.
2. *What is missing for Delta_4 = c_4/2.* The strict inequality |g| < (c_4/2)D for 2.8 <= D^2 <= (2-eps_0)^2 (R = 1), a compact set. [numerical] The smallest reserve is at D^2 = 3 (regular contact triangle): .34327 against .34482. An explicit eps_0 could be extracted if Lemma 15 is made quantitative; the constants of Section 5 are explicit up to m_0 and C_1.

## 7. Ledger

| # | Claim | Tag |
|---|---|---|
| T13 | |g-o| < (c_4/2)D for D >= (2-eps_0)R, d = 4 | [proved]; uses Lemma G and Proposition 11 of [A3] (own earlier theorem, there with rigorous computations for the facts (F0)-(F7)), K. Ball's theorem; eps_0 not explicit |
| C14 | if Delta_4 > c_4/2, a maximizer (generalized body) exists with 2.8R^2 <= D^2 <= (2-eps_0)^2R^2 | [proved], with Theorem 12 of Part 2 |
| L15 | stability of |g-o| < c_4R | [proved] by compactness from [A3] |
| L16, L17 | plane lemma, half-planes through a chord | [proved] by hand; L16 (b) also tested numerically (`code/check_lemma16.py`) |
| L18 | convexity of G | K. Ball 1988 |
| Remark 1 | the method for d = 3 and d >= 5 | remark, no claim is based on it |
| Delta_4 = c_4/2 | | OPEN |

## 8. Points for the auditor

1. Lemma 15, Step 2 (ii): the condition (C) in the limit, and that the proof of Proposition 11 in [A3] uses only M n {y = 0} ⊇ [0,1]x{0}; the case of equality for (s,tau) = (0,1).
2. Lemma 15, Step 3: at most 5 contact points are needed in Lemma G; Q is finite, therefore K_0 lies in one plane.
3. Lemma 16 (b): the affine map and the constant 0.0230.
4. Section 5, Case 2: (5.2), (5.3) (the far contact points have heights >= 0.8, so their weight is O(b^2)); the choice of p with |h_p| > |beta_p|.
5. (5.7): the logarithm; the azimuth y is the same in (5.6) and (5.7).

## 9. Proposed text for the sheet

"For d = 4 there is eps_0 > 0 such that |g-o| < (c_4/2) diam K whenever diam K >= (2-eps_0)R; so the known extremal bodies are isolated maxima, and Delta_4 = c_4/2 unless the quotient |g-o|/diam K is greater than c_4/2 for some body with 2.8R^2 < (diam K)^2 < (2-eps_0)^2R^2. (Near D = 2R one cuts K by half-planes that begin at a chord near the diameter; if the contact points do not lie exactly in one plane with the direction of g-o, K. Ball's theorem gives a loss of the order b^3 log(1/b), b = horizontal spread of the contact points, against a possible gain of the order b^3.)"

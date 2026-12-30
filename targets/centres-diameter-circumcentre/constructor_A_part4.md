Curated by Paata Ivanisvili

# N121: centroid, circumcentre and diameter in dimension 4. Part 4: at most three contact points

Problem N121, entry "c(K), o, diam K" of the table (open for d >= 4). Target `centres-diameter-circumcentre`. Text begun Wednesday 30 December 2026, 10:09 PT. Parts 1-3: `constructor_A.md`, `constructor_A_part2.md`, `constructor_A_part3.md`.

**Status: complete, with ledger (Section 8). Delta_4 = c_4/2 is NOT claimed: four or five contact points remain.**

## 1. Claim

K convex body in R^4, g centroid, B(o,R) smallest ball that contains K. Contact points are the points of K on the boundary of this ball; o is always in the convex hull of at most five contact points.

> **Theorem 19.** If o is in the convex hull of at most three contact points of K in R^4, then |g-o| < (c_4/2) diam K.

The constant is optimal in this class: the bodies E5 of the sheet have two antipodal contact points (diam K = 2R), and their quotients |g-o|/diam K tend to c_4/2. The class contains the bodies over a regular contact triangle (diam K = 3^{1/2}R), which are the numerically most dangerous ones besides the extremal bodies: .34327 against c_4/2 = .34482. What remains for Delta_4 = c_4/2 are the bodies for which four or five contact points are needed.

The proof has a part by hand (Sections 2-5) and a rigorous computation (Section 6): a covering of the shapes of the contact triangle by finitely many cells, and for each cell finitely many explicit polynomial identities as in Part 2, Section 3.

Always o = 0, R = 1, v = g/|g|, c_4 = 0.689641...

## 2. Set-up

*Two contact points.* If o is on the segment between two contact points, then diam K = 2, and the claim is the theorem |g-o| < c_4R of the sheet. So let p_1, p_2, p_3 be contact points with 0 in the interior (relative to their plane E) of their convex hull P; P is an acute triangle inscribed in the unit circle of E. Let A be its largest angle and u(t) = (cos t,sin t) in suitable orthonormal coordinates of E. We can number the points and choose the coordinates such that

(2.1)  p_1 = u(eta), p_2 = u(pi-A), p_3 = u(-(pi-A)), pi/3 <= A < pi/2, 0 <= eta <= 3A-pi.

(The angle at p_1 is A. The other angles are A_2 = (pi-A+eta)/2 at p_2 and A_3 = (pi-A-eta)/2 at p_3; A_3 <= A_2 <= A.) So diam K >= |p_2-p_3| = 2 sin A, and it is enough to show

(2.2)  <g,v> < c_4 sin A.

*Reduction to half-spaces of R^3.* Let 𝔹 = {x = (x_1,x_2,x_3) : |x| <= 1, x_3 >= 0}. For a finite set Q in 𝔹 n {x_3 = 0} and nu in R^3 let V(Q;nu) be the supremum of the means of <nu,x> over S with the density x_3, where S runs through the compact convex sets with interior points in 𝔹 that contain Q.

**Lemma 20.** (a) V(Q;nu) is convex and positively homogeneous of degree 1 in nu, and nondecreasing in nu_3. V(Q;nu) <= V(Q';nu) if Q' is contained in conv Q. (b) If p_1,p_2,p_3 are in K and in E = R^2, then <g,v> <= V({p_1,p_2,p_3};nu) for nu = (v_E,|v-v_E|), v_E the projection of v to E.
*Proof.* (a) V is a supremum of linear functions of nu, x_3 >= 0 on S, and a set that contains Q contains conv Q. (b) For a unit vector omega orthogonal to E let K_omega = {(y,r) : y in E, r >= 0, y+r omega in K}. This is a convex subset of 𝔹 that contains the p_j. In polar coordinates of the plane E^perp, int_K <x,v>dx = int d omega int_{K_omega} (<y,v_E>+r<omega,v>) r dy dr, and <omega,v> <= |v-v_E|. []

**Lemma 21 (certificates).** Let Q = {q_1,q_2,q_3}. Let S_0 and psi_1,psi_2,psi_3 be polynomials on R^3 that are nonnegative on 𝔹 and suppose that M-<nu,x> = S_0(x)+sum_k (4psi_k(x)+<grad psi_k(x),x-q_k>)+rho(x) with |rho| <= rho_0 on 𝔹. Then V(Q;nu) <= M+rho_0.
*Proof.* The field x_3psi_k(x)(x-q_k) has the divergence x_3(4psi_k+<grad psi_k,x-q_k>), because x-q_k has the third component x_3. Its flux through the boundary of a convex set S that contains q_k is >= 0. []

## 3. Plane estimates

𝔻 is the unit disc of the (a,r)-plane; for a compact convex set S with interior points in 𝔻 n {r >= mu} and nu = (nu_1,nu_2) let [S,nu]_mu be the mean of nu_1a+nu_2r over S with the density (r-mu)^2 (as in Part 3, Section 3). From Part 3, Lemma 16 (0), we use:

(3.1) if mu = 0 and (1,0), (-1,0) are in S, then [S,nu]_0 <= c_4|nu|;
(3.2) (Lemma B of `targets/centroid-circumcentre/constructor_A.md`) if q is in S and has the second coordinate mu, then 5[S,(±1,0)]_mu <= 4 max_S(±a)+(±a(q)) and 5([S,(0,1)]_mu-mu) <= 4 max_S(r-mu).

Let J(z) = int_0^z (1-r)(z-r)r^2dr = z^4/12-z^5/20 for 0 <= z <= 1, and for t >= 0

  z_t = c_4(1+t^2)^{1/2}+t,  h_t = (5/4)(c_4(1+t^2)^{1/2}-0.61t).

**Lemma 22.** Let nu_2 > 0, t = |nu_1|/nu_2, z_t <= 1, and let S be in 𝔻 n {r >= 0}.
(a) If S contains [-(1-sigma),1-sigma]x{0}, 0 <= sigma <= 0.0105, then [S,nu]_0 <= c_4|nu|+2sigma nu_2 C(t), C(t) = 6J(z_t)/(0.9895 h_t^3). The means a_0, r_0 of a and r over S with the density r^2 satisfy |a_0| <= 0.61 and r_0 <= 0.6927.
(b) If S contains (-1,0) and (1-sigma,0), 0 <= sigma <= 10^{-3}, then [S,nu]_0 <= c_4|nu|+sigma nu_2 C'(t), C'(t) = 12J(z_t)/(1.999 h_t^3).
Numerical values: C(0) < 0.105, C(0.1021) < 0.2155, C(0.1133) < 0.2323, C(0.2) < 0.402; C'(0.075) < 0.178, C'(0.15) < 0.293; C and C' are increasing.

*Proof.* By (3.2) 5|a_0| <= 4-(1-sigma), so |a_0| <= 0.61 in both cases. Let S'' be the convex hull of S and (1,0), (-1,0). (3.1) gives int_{S''}(<nu,x>-c_4|nu|)r^2 <= 0. A point of S'' at the height r is t_0y+t_1(1,0)+t_2(-1,0) with y in S, t_0 >= r; so its horizontal distance from S is at most (1-r)sigma, and the section of S'' at the height r is longer than the one of S by at most 2(1-r)sigma in (a) and (1-r)sigma in (b). On S'' we have c_4|nu|-<nu,x> <= nu_2(z_t-r). Hence the integral of (<nu,x>-c_4|nu|)r^2 over S is at most 2sigma nu_2J(z_t) in (a) and sigma nu_2J(z_t) in (b). It remains to bound the integral m of r^2 over S from below, and we may assume that [S,nu]_0 >= c_4|nu|. Then nu_2r_0 >= c_4|nu|-0.61|nu_1|, that is r_0 >= (4/5)h_t, and max_S r >= h_t by (3.2). S contains a triangle with this height whose base is the given segment; so m >= (base) h_t^3/12, which is (1-sigma)h_t^3/6 in (a) and at least 1.999h_t^3/12 in (b). The bound for r_0 is (a) for nu = (0,1): 0.68965+2·0.0105·0.105 < 0.6927. []

## 4. A chord below the centre

**Lemma 23.** Let p, q be contact points of K with |p-q| = 2cos xi, 0 < xi <= 0.02, m = (p+q)/2, n = -m/|m|, e' = (p-q)/|p-q|. Let v be a unit vector, v = v_ee'+|v'|v_1 with a unit vector v_1 orthogonal to e', and suppose that |v_e| <= |v'|/10 and that the angle chi between v_1 and n is at most 62 degrees. Then <g,v> < c_4cos xi.

*Proof.* We use Section 4 of Part 3 with P = p, Q = q. Here |m| = sin xi <= 0.02, a_P = a_Q = cos xi, sigma = 1-cos xi <= 0.51|m|^2. Let M = c_4cos xi >= c_4-0.3518|m|^2. For a unit vector omega orthogonal to e' let psi be its angle to v_1 and mu = <m,omega> = -|m|<n,omega>. As in the proof of Lemma 17,

(4.1)  E(omega) <= |m|sin psi+[S,nu]_mu-M,  nu = (v_e,|v'|cos psi), |nu|^2 = 1-|v'|^2sin^2 psi,

where S is in 𝔻 n {r >= mu} and contains [-cos xi,cos xi]x{mu}. As |v'|^2 >= 1/1.01, c_4|nu| <= c_4-0.3413 sin^2 psi. We show E(omega) < 0 for all omega; then int_K(<x,v>-M)dx < 0, which is the claim.
*Two maps.* If mu = -theta < 0, the map r' = (r+theta)/(1+theta), a' = (1+theta)^{-1/2}a of Part 3, Lemma 16 (b), gives a set S' in 𝔻 n {r' >= 0} that contains [-(1-sigma'),1-sigma']x{0}, sigma' <= sigma+theta/2 <= 0.0105, and with (3.1) there and Lemma 22 (a)

(4.2)  [S,nu]_mu <= [S',nu]_0+0.305|nu_1|theta-nu_2theta(1-r'_0) <= c_4|nu|+2nu_2C(t)sigma-nu_2theta G(t),  G(t) = 0.3073-C(t)-0.305t,

t = |nu_1|/nu_2. (|a'_0| <= 0.61 and (1+theta)^{1/2}-1 <= theta/2.) If mu >= 0, the map r' = (r-mu)/(1-mu), a' = a sends 𝔻 n {r >= mu} into 𝔻 n {r' >= 0}, since 1-r^2 = (1-mu)(1-r')(1+mu+(1-mu)r') <= (1-r')(1+r'); hence

(4.3)  [S,nu]_mu = nu_1a'_0+nu_2(mu+(1-mu)r'_0) <= c_4|nu|+2nu_2C(t)sigma+mu.

*0 <= psi <= 0.2.* <n,omega> >= cos(chi+psi) > 0, so mu < 0 and theta >= |m|(cos chi cos psi-sin psi). t <= 0.1/cos psi <= 0.1021, G(t) >= 0.0606, nu_2 >= 0.995cos psi, cos chi >= 0.4694. So
 E <= -0.3413 sin^2 psi+1.0606|m|sin psi-0.0283|m|cos^2 psi+(0.4310·0.51+0.3518)|m|^2.
Since -0.3413s^2+1.0606|m|s+0.0283|m|s^2 <= -0.3407s^2+1.0606|m|s <= 0.8255|m|^2, E <= 1.3974|m|^2-0.0283|m| < 0 for |m| <= 0.02.
*0.2 <= psi <= 28 degrees.* chi+psi <= 90 degrees, so mu <= 0; t <= 0.1133 and G(t) > 0. E <= -0.3413sin^2 psi+0.02 sin psi+0.6|m|^2 < 0, because sin psi >= 0.198.
*28 <= psi <= 60 degrees.* t <= 0.2, |mu| <= |m|. In both cases (4.2), (4.3) give [S,nu]_mu <= c_4|nu|+0.804·0.51|m|^2+|m| (in (4.2) -G(0.2) <= 0.156 < 1). E <= -0.3413sin^2 psi+0.02 sin psi+0.02+0.8|m|^2 < 0, because sin^2 psi >= 0.22.
*60 <= psi <= 90 degrees.* nu_2 <= 1/2 and r <= 1 on S, so [S,nu]_mu <= 0.1+0.5 and E <= 0.02+0.6-0.689 < 0. *psi > 90 degrees.* nu_2 < 0, r >= mu >= -0.02 on S, [S,nu]_mu <= 0.1+0.02, E < 0. []

## 5. Thin triangles: A_3 < 0.02

Put xi_1 = pi/2-A and xi_2 = pi/2-A_2. Then 0 < xi_1 <= xi_2 and xi_1+xi_2 = A_3 < 0.02; so xi_1 <= 0.01 and xi_1xi_2 <= 10^{-4}. Let e = -p_3 and let f be the unit vector of E orthogonal to e on the side of p_1. Then

  p_1 = cos 2xi_2 e+sin 2xi_2 f,  p_2 = cos 2xi_1 e-sin 2xi_1 f.

The segment p_1p_2 contains te, t = cos(xi_1+xi_2)/cos(xi_2-xi_1), 1-t = 2sin xi_1 sin xi_2/cos(xi_2-xi_1) <= 2.001 xi_1xi_2. So -e and te are in K. Write v = v_ee+|v'|v_1, v_1 a unit vector orthogonal to e, and let chi_0 be the angle between v_1 and f. We have to show <g,v> < c_4cos xi_1 (= c_4 sin A).

**Lemma 24.** If K contains ±(1-3·10^{-4})e and |v_e| >= 0.075|v'|, then <g,v> < c_4cos(0.01).
*Proof.* Apply Lemma 20 (b) with the plane spanned by e and a unit vector orthogonal to e and v_1: <g,v> <= V({±(1-3·10^{-4})(0,1)};(0,|v_e|,|v'|)). The right hand side is convex in nu; it is bounded with Lemma 21 at finitely many nu = (0,sin phi,cos phi) (program `code/lemma24.cpp`, `verify24.py`; Section 6), and between two of them by the linear interpolation. []

**Lemma 25.** If |v_e| <= 0.075|v'| and 60.8 <= chi_0 <= 119.2 (degrees), then <g,v> < c_4cos xi_1.
*Proof.* We use Section 4 of Part 3 with P = te, Q = -e. Then e' = e, m = 0, and with M = c_4cos xi_1 >= c_4-0.345xi_1^2 we have int_K(<x,v>-M)dx = int f(omega)E(omega)d omega, E(omega) = [S,nu]_0-M, nu = (v_e,|v'|cos psi), psi the angle between omega and v_1, and S contains (-1,0) and (t,0). We claim

(5.1)  E(omega) <= E_0-0.34 sin^2 psi for psi <= 60 degrees, E(omega) <= -0.29 for psi > 60 degrees;  E_0 = 0.357xi_1xi_2+0.345xi_1^2.

For psi <= 60 degrees Lemma 22 (b) applies with the ratio t_psi <= 0.075/cos psi <= 0.15, and C'(s) <= 0.178+2(s-0.075) on [0.075,0.15]. With |nu| <= 1-0.4972sin^2 psi (|v'|^2 >= 1/1.005625) we get E <= -0.3428sin^2 psi+0.345xi_1^2+(0.178+0.15(1/cos psi-1))·2.001xi_1xi_2, and 1/cos psi-1 <= 1.34sin^2 psi; so the last term is at most 0.357xi_1xi_2+10^{-4}sin^2 psi. For 60 < psi <= 90 degrees [S,nu]_0 <= 0.61·0.075+0.6927/2 < 0.393, for psi > 90 degrees [S,nu]_0 <= 0.61·0.075. This proves (5.1).

*Points of G.* Let G be the convex set of Lemma 18. The triangle conv{-e,te,p_1} is in K, so f(f) >= (1+t)sin^3(2xi_2)/12, and G contains 1.1xi_2 f. In the same way G contains -1.1xi_1 f. Moreover f(omega) <= int_{𝔻, r >= 0} r^2 = pi/8, so the radial function rho = f^{1/3} of G is at most 0.7324.

*One half-plane.* Let (chi,y) be polar coordinates on the sphere of the omega about the pole f (chi = angle to f, y = azimuth; d omega = sin chi d chi dy). psi >= |chi-chi_0|, so (5.1) gives

(5.2)  E <= E_0-0.34sin^2(chi-chi_0) if |chi-chi_0| <= pi/4, and E < 0 if |chi-chi_0| >= pi/4.

Let w = arcsin((E_0/0.34)^{1/2}); E_0 <= 0.702·10^{-4}, so w < 0.0144 and w <= 1.0001(E_0/0.34)^{1/2}. E can be positive only if |chi-chi_0| < w. Fix the azimuth y, and let rho_1 = rho(chi_1) be the maximum of rho on |chi-chi_0| <= w. If rho_1 = 0, then int_0^pi rho^3E sin chi d chi <= 0. Let rho_1 > 0 and delta = chi_1-chi_0. The part |chi-chi_0| <= w of the integral is at most

(5.3)  rho_1^3 int_{-w}^w (E_0-0.34sin^2 s)ds <= rho_1^3(4/3)(1+w^2)E_0w.

For 0 <= zeta <= 1/2 the triangle with the vertices 0, 1.1xi_2 f and the point (chi_1,rho_1) of the half-plane is in G; hence

(5.4)  rho(chi_1-zeta) >= rho_1 sin chi_1/(sin(chi_1-zeta)+(rho_1/(1.1xi_2))sin zeta) >= rho_1 sin chi_1 (1+zeta/(1.5xi_2))^{-1},

because 0.7324/1.1 < 1/1.5; similarly rho(chi_1+zeta) >= rho_1 sin chi_1(1+zeta/(1.5xi_1))^{-1}. We use this for s = |chi-chi_0| in [w,0.48], where sin^2 s >= 0.923s^2 and 0.34·0.923 >= 0.3138. On the side of f, zeta = s+delta, on the other side zeta = s-delta. sin chi_1 >= sin(60.8 degrees-0.0144) >= 0.8658; and for zeta <= 1/2 one of the numbers sin(chi_1-zeta), sin(chi_1+zeta) is >= 0.8658 and the other one is >= 0.5199. With s = xi_2x, r = xi_1/xi_2 in (0,1], delta = xi_2 dl, E_0 = eps xi_2^2, eps = 0.357r+0.345r^2, w_0 = 1.0001(eps/0.34)^{1/2} (so |dl| <= w_0) and 0.48/xi_2 >= 24(1+r) =: X, the negative part of the integral is therefore at least rho_1^3xi_2^3 times

(5.5)  b I(3/2,dl)+b'I(3r/2,-dl),  {b,b'} = {0.3374, 0.5619} in one of the two orders,
  I(a,d) = int_{(eps/0.3138)^{1/2}}^X (1+(x+d)/a)^{-3}(0.3138x^2-eps)dx.

(The lower limit is greater than w/xi_2; the integrand that is left out is >= 0.) By (5.3) the integral over the half-plane is negative if

(5.6)  b I(3/2,dl)+b'I(3r/2,-dl) > (4/3)·1.001 eps w_0 for both orders of b, b', all r in (0,1] and |dl| <= w_0.

I is an elementary function, increasing in a and X and decreasing in d and eps. So (5.6) can be checked on finitely many boxes; `code/lemma25.py` does this in ball arithmetic (4800 boxes; the smallest quotient of the two sides is 1.26; for r <= 1/2 the first term with b = 0.3374 is enough).
So the integral of fE over almost every half-plane with rho_1 > 0 is negative, and over the others it is <= 0; it is negative in total, because otherwise f = 0 almost everywhere. []

**Conclusion for A_3 < 0.02.** (2.2) holds. *Proof.* If |v_e| >= 0.075|v'|, use Lemma 24 (1-t <= 2.001·10^{-4}, xi_1 <= 0.01). Let |v_e| < 0.075|v'|. If 60.8 <= chi_0 <= 119.2, use Lemma 25. If chi_0 < 60.8 degrees, we use Lemma 23 for p = p_2, q = p_3. Here |p-q| = 2cos xi_1, e' = cos xi_1e-sin xi_1f, n = sin xi_1e+cos xi_1f. So |<v,e'>| <= |v_e|+0.02|v'| <= 0.095 and the component of v orthogonal to e' has a length in [0.995,1]; the cosine of its angle to n is at least cos xi_1|v'|cos chi_0-0.02|v_e| >= 0.4849 > cos 62 degrees. If chi_0 > 119.2 degrees, use Lemma 23 for p = p_1, q = p_3: |p-q| = 2cos xi_2, e' = cos xi_2e+sin xi_2f, n = sin xi_2e-cos xi_2f, with the same estimates (xi_2 <= 0.02); it gives <g,v> < c_4cos xi_2 <= c_4cos xi_1. []

## 6. The other triangles: A_3 >= 0.02

**Cells.** The set of all (A,eta) with pi/3 <= A <= pi/2, 0 <= eta <= 3A-pi and A_3 = (pi-A-eta)/2 >= 0.02 is covered by 285 rectangles (cells)

  Z = {A in [a_0,a_1]pi/24576, eta in [e_0,e_1]pi/24576},  a_0, a_1, e_0, e_1 integers.

For each cell the file `certificates/cells_part4.txt` contains a triangle Q = {q_1,q_2,q_3} that lies in conv{p_1,p_2,p_3} for all (A,eta) in Z. By Lemma 20 (a), V({p_1,p_2,p_3};nu) <= V(Q;nu) for all these shapes. Let T_Z = 0.68964 sin(a_0pi/24576) < c_4 sin A.

**Directions.** The half space {nu_3 >= 0} is divided into the four cones over the triangles with the vertices ±(1,0,0), ±(0,1,0), (0,0,1), and these cones are divided further by bisection: the cone over (a,b,c) is replaced by the cones over (a,(a+b)/2,c) and ((a+b)/2,b,c). A cone over (a,b,c) is *settled* for the cell Z if (i) or (ii) holds.

(i) There are certificates (Lemma 21) with V(Q;a) <= M_a, V(Q;b) <= M_b, V(Q;c) <= M_c, and the solution w of <w,a> = M_a, <w,b> = M_b, <w,c> = M_c satisfies |w| < T_Z. Then V(Q;nu) <= <w,nu> <= |w||nu| < T_Z|nu| for all nu in the cone, because V is convex and homogeneous.

(ii) The cone lies in one of the following two sets.
 * {0 <= nu_3 <= 1.7320508nu_1, |nu_2| <= nu_1/10}; allowed if pi/2-A <= 0.02 on Z.
 * {0 <= nu_3 <= 1.7x, |y| <= 0.09x}, x = <nu_E,n_Z>, y the other coordinate of nu_E, n_Z = -u((eta-pi+A)/2) at the centre of Z; allowed if (A-eta)/2 <= 0.02 on Z and (a_1-a_0)+(e_1-e_0) <= 250.
 In the first case Lemma 23 for p_2,p_3 gives <g,v> < c_4cos(pi/2-A) = c_4sin A for the bodies K with a contact triangle in Z and nu = (v_E,|v-v_E|) in the cone: here n = (1,0,0), xi = pi/2-A, the angle chi is at most 60 degrees and |v_e| <= |v'|/10. In the second case we use Lemma 23 for p_1,p_3: xi = pi/2-A_2 = (A-eta)/2 <= 0.02, and the normal n = -u((eta-pi+A)/2) of the chord p_1p_3 differs from n_Z by an angle at most 0.008; so |v_e| <= 0.0982|v'|, chi <= 60 degrees; the bound is c_4sin A_2 <= c_4sin A.

**Proposition 26.** All cones of all cells are settled. Hence (2.2) holds if A_3 >= 0.02.

*Proof (computation).* The polynomials S_0, psi_k of Lemma 21 are taken in the form Sigma_1+(1-|x|^2)Sigma_2+x_3Sigma_3+x_3(1-|x|^2)Sigma_4 with sums of squares Sigma_i of degree 4, 2, 2, 0 or 6, 4, 4, 2, that is, they are given by positive definite Gram matrices. The matrices are computed by `code/store3.cpp` (an interior point method, `code/sos.hpp`) from the list of the cells; this part needs no proof. The verification is a separate program, `code/verify3.py`, which reads the matrices. For each direction it
 1. proves that all Gram matrices are positive definite: the Cholesky factorization of A-cI, c = 2(n+2)2^{-53}tr A·1.01, in floating point arithmetic does not break down (this implies A > 0; S. M. Rump, Verification of positive definiteness, BIT 46 (2006));
 2. computes the coefficients of the remainder rho in Lemma 21 in double precision and adds the a priori bound 4·10^4·2^{-53}·(sum of the absolute values of all terms) for the rounding errors (each coefficient is a sum of fewer than 10^4 products); rho_0 is the sum of the absolute values of the coefficients, since |x_i| <= 1 on 𝔹;
 3. repeats the subdivision of the cones and checks (i) or (ii).
`code/cover_check.py` proves in ball arithmetic that Q lies in conv{p_1,p_2,p_3} on the whole cell, and that the cells cover the set above. The same class of certificates and the same check are used for Lemma 24 (`code/lemma24.cpp`, `code/verify24.py`: 19 directions, |w| <= 0.99991·0.68964cos(0.01)).
Results: 285 cells, 31032 certificates, 51967 settled cones, everything verified; |w| < (1-10^{-9})T_Z in every case (i) (the subdivision stops as soon as |w| < T_Z, so quotients close to 1 are normal); protocol `certificates/verify_part4.txt`. []

*Proof of Theorem 19.* Two contact points: Section 2. Three contact points: (2.2) for A_3 < 0.02 is Section 5, for A_3 >= 0.02 it is Proposition 26. []

## 7. What remains for Delta_4 = c_4/2

Bodies for which o is not in the hull of three contact points; then o is in the interior (relative to the span) of the hull of four or five contact points. For these bodies the following reduction holds.

**Lemma 27 (grouping).** Let 0 = sum lambda_jp_j with contact points p_j, lambda_j > 0, sum lambda_j = 1, divided into three groups with the weights Lambda_i and the means r_i = Lambda_i^{-1} sum_{group i} lambda_jp_j. Then r_i in K, 0 = sum Lambda_ir_i, and (diam K)^2 >= 2-2 min_{i != j}<r_i,r_j>. Hence |g| <= sup_nu V({r_1,r_2,r_3};nu), the supremum over the unit vectors nu with nu_3 >= 0.
*Proof.* For p in group i and q in group j the mean of |p-q|^2 with the weights is |r_i-r_j|^2+(1-|r_i|^2)+(1-|r_j|^2) = 2-2<r_i,r_j>. []

**Lemma 28 (from five to four contact points).** Let K be a convex body in R^4 with o = 0, R = 1, g = |g|v, |v| = 1, and let -av, a >= 0, be the last point of the ray {-tv : t >= 0} in the convex hull of the contact points. Then -av = sum mu_jp_j with at most four affinely independent contact points. The affine map
  Phi(x) = (1+a)^{-1/2}(x-<x,v>v)+((<x,v>+a)/(1+a))v
maps the unit ball into itself. The body K' = Phi(K) has the centroid g' = Phi(g) = |g'|v, contains the points p_j' = Phi(p_j), and 0 = sum mu_jp_j'. Moreover
  |g| = (1+a)|g'|-a <= |g'|,  |p_j'|^2 = 1-a(1-<p_j,v>)^2/(1+a)^2,  |p_i-p_j|^2 >= (1+a)|p_i'-p_j'|^2.
*Proof.* Let H be the convex hull of the contact points (a compact set that contains 0) and F the face of H that contains -av in its relative interior. The affine hull of F does not contain a line of the direction v, because otherwise -(a+eps)v would be in H for small eps > 0. So dim F <= 3, the projection along v is injective on F, and Caratheodory's theorem in F gives the representation. For |x| = 1 and s = <x,v> one computes |Phi(x)|^2 = (1-s^2)/(1+a)+(s+a)^2/(1+a)^2 = 1-a(1-s)^2/(1+a)^2; so Phi maps the sphere and hence the ball into the ball. Affine maps preserve centroids, Phi(-av) = 0, and |x-y|^2 = (1+a)|x_h'-y_h'|^2+(1+a)^2(x_v'-y_v')^2. []

So it would be enough to treat four points p_j' in the unit ball with 0 in their convex hull and with the loss a(1-|g'|) at hand.

[numerical] For 460 random contact sets with four or five points this lemma (with the best grouping) or the certificates of Part 2 (with the largest eigenvalue of N in place of delta) give a bound below (c_4/2)diam K, except for contact sets with (diam K)^2 between about 3 and 3.3 and largest eigenvalue between .46 and .58, where the quotient is up to 1.03; for these sets certificates that use four contact points have a reserve of 5 to 15 per cent. So a proof of Delta_4 = c_4/2 along these lines is a finite computation, but a large one (the shapes have five to nine parameters), and it needs an explicit form of Theorem 13.

## 8. Ledger

| # | Claim | Tag |
|---|---|---|
| T19 | |g-o| < (c_4/2)diam K in R^4 if o is in the hull of at most three contact points | [proved]; by hand for A_3 < 0.02 (with two small rigorous computations, Lemma 24 and (5.6)); rigorous computation for A_3 >= 0.02 |
| L20, L21 | reduction to half-spaces of R^3, certificates | [proved] by hand |
| L22, L23 | plane estimates; chord below the centre | [proved] by hand |
| L24 | direction tilted along the chord | [proved] with 19 certificates |
| L25 | thin contact triangles | [proved] by hand up to the elementary inequality (5.6), which is checked in ball arithmetic |
| P26 | covering | [proved], rigorous computation |
| L27, L28 | grouping of contact points; from five to four contact points | [proved] |
| Section 7, last paragraph | | [numerical] |
| Delta_4 = c_4/2 | | OPEN (four or five contact points) |

Results of the project that are used: |g-o| < c_4R (sheet, Theorem (a); constructor_A3.md of `targets/centroid-circumcentre`), Lemma B there, and Section 4 of Part 3 with K. Ball's theorem.

## 9. Points for the auditor

1. Section 2: numbering of the triangle, (2.1); the angle at p_1 is the largest one.
2. Lemma 20 (b): nu_3 = |v-v_E| for all omega; V is nondecreasing in nu_3.
3. Lemma 22: horizontal distance of S'' from S; the lower bound for m; |a_0| <= 0.61.
4. Lemma 23: the five ranges of psi; the sign of mu.
5. Lemma 25: (5.1); the inequality psi >= |chi-chi_0|; the choice of rho_1 as a maximum over |chi-chi_0| <= w; the shift by delta in (5.5); monotonicity of I.
6. Section 6: the skipped cones (ii) and the conditions of Lemma 23; `verify3.py` (independent of the C++ code) and `cover_check.py`. `code/soundness4.py` tests the identities by direct evaluation at random points.
7. The covering has to contain all shapes with A_3 >= 0.02 up to A = pi/2.

## 10. Proposed text for the sheet

"For d = 4 the inequality |g-o| < (c_4/2) diam K holds for every body K for which o is in the convex hull of at most three contact points. (Rigorous computation; for almost degenerate contact triangles a proof by hand.) So Delta_4 = c_4/2 could only fail for a body that needs four or five contact points and satisfies 2.8R^2 < (diam K)^2 < (2-eps_0)^2R^2."

Curated by Paata Ivanisvili

# Hostile reading of PARTB_SOURCE, part 2: Section B3 (Theorem B3, near pieces)

**Texts.** PARTB_SOURCE.md, md5 739fbbfb1f02b7d5e62b6f668d9ad94b, and the later version PARTB_SOURCE_2.md, md5 80a42e37072ee6b981bf8c63ccf6b0c2. I compared the two: Section B3 is the same, letter for letter. Facts used without proof: N131_smalldefects_level1.md, md5 6bf8944c3e9e8ee2267cb731defe83c2.

**State of this report.** Final version (three passes over Section B3 with pencil, and numerical tests).

**Verdict in one line.** I could not break Theorem B3. The proof is correct once five short additions are inserted (issues 1 to 5; each is a few lines, no exponent changes). No induction hypothesis and no bound for the numbers of components is used. The constant c is absolute; my count gives c = 1/8.

## Table

| Step | Verdict | What I checked |
|---|---|---|
| Conventions | correct | delta is the L2 norm, so "F =< phi" means exponent phi in A_y, and 2A = 2 max phi. g must be the integral over the filled set S (not S_0), as written: only S has the form K u S' that (P1) to (P3) need, and off T the function g is minus the integral of F over R minus S, with norm <= delta. Types: F has type pi t(1+2r), g the same in zeta. L2 to pointwise: kernel sin(2 pi Bx)/(pi x) times a high power of a sinc function, bandwidth Ct/eps, size e^{-Ct} at distances > eps; a priori bound from (N). u_{E+[-eps,eps]} - u_E is bounded and harmonic in Om_E with small boundary values, so the limit is uniform for a fixed E. Phragmen-Lindeloef: log abs F - pi t(1+2r)u_{S_0} is bounded above at infinity for each t, and only the boundary constant enters the result, so it is uniform in t. See remark (a) |
| (P0) | correct | Kernel (1/2 pi) sin b_1/(cosh(b_2-b_2') - cos b_1); at the centre 1/(2 pi cosh b_2'), and cosh b_2' = 2 abs(zeta) <= 1+2r on T'. So e(T) <= (1+2r)M_T. Sharp: T = [-1/2,1/2+m] gives e_+ = m exactly |
| (P1) | correct | All signs of the comparison; at a negative minimum on E_1 the half-Laplacian would be negative; points of E_1 at distance exactly l/2 are covered by psi = 1. E arbitrary, constant absolute |
| (P2) | correct | (P1) with l = s/2: the disc does not meet K' and lies in the disc of radius 24R around 1/2. Absorption is allowed, because the supremum over [C_8M_T,1/4] is finite. For R < C_8M_T: monotone. (P0) is used, no circle |
| (P3) | correct | For s >= 4M_T a component with farthest distance >= s lies at distances >= 3s/4, so the double sum over the shells is geometric; each point is counted a bounded number of times. No number of components enters |
| (P4) | correct | Kernel = (1/2 pi) Re cot(b/2) = (1/pi) Re(1/b)+O(b_1); the other edge gives O(b_1). By the symmetry of the two sides of the slit the relative error is even O(Lambda^{-2}) |
| Lemma Q | correct | For abs z = 2 the angle of [-1,1] has tangent (4/3) sin(theta), maximum of the measure .2952. Half-disc kernel <= 7.7 (y/R) sin(theta). Slit version: abs(x-z) >= abs(x)/2. The gaps of S_0 do not matter: inside abs z <= 2 only u_{S_0} and the maximum principle are used |
| Jumps | correct, too short | Issue 1: complete text |
| Step 1 | correct with fix | All inequalities recomputed: classes, slit values, jump 2N_i+(1+2s_i)abs(y), y_i <= rho_i/4, P >= 2N_i (harmonic measure >= .7), lambda. One bound is used but not proved (issue 2) |
| Step 2 | correct | Duality identity (also numerically, error 10^{-15}), exponents of (a) to (d), end term E(z). The path lies in abs(zeta) <= 1, so the majorant of g (valid for abs(zeta) <= rho_0/4) is available. Both signs of nu. Direct tests below |
| Step 3 | correct with fix | Bound of h, the term ((X_+ - X_-)/2)(-Im z), lambda, factor 2. The assumption of Step 1 has to be verified here (issue 3) |
| Step 4 | correct with fix | Position of the mass, fill, measures, scaling, final inequality (issues 4 and 5) |
| Theorem B3 | **correct** (with issues 1 to 5 inserted) | no (H), no number of components, no lower bound for gaps, c absolute |

## Issues and complete fixes

**1. "Jumps": the argument is right, but the text is too short.** The function Psi is not subharmonic across a circle, and a comparison on both sides is needed; the overlap gives it. Insert: *Let G_j be the regions and Psi = f_j on G_j, where f_j is analytic in G_j^+ = the points of the domain at distances < tau from G_j, and f_i-f_j =< H+om(tau) on the overlaps (H and the exponent of the jump are continuous), om(tau) -> 0. Fix t. Let e_j = (pi t)^{-1}log(|f_j|/delta)-H on G_j^+, a = max_j sup_{G_j} e_j (finite by the a priori bound), J = om(tau)+eps+(log C_eps)/(pi t). A boundary point of G_j^+ off the slits lies in some G_i, so e_j <= max(a,J)+(log 2)/(pi t) there; on the slits e_j <= J. Let th = th(tau) < 1 be the largest harmonic measure, seen from points of G_j, of the boundary of G_j^+ without the slits. As e_j is subharmonic, a <= th(max(a,J)+(log 2)/(pi t))+(1-th)J, so a <= J+(log 2)/((1-th)pi t). So Psi is <= C_eps 2^{1/(1-th)} delta e^{pi t(H+om(tau)+eps)}, for all t >= 1; tau and eps are arbitrary.* In the unbounded region Phragmen-Lindeloef applies, because F_{i_1+1} has type pi t and H >= |y|. The slit values of P are step functions, so P is not continuous: replace them by larger continuous values on slightly longer intervals (lambda changes by a constant factor).

**2. Step 1, last bracket ("for |x| > rho_{i_1}: N <= max u_T").** What is needed is max_{T'} u_T <= C M_T^{1/2}. (P2) alone gives C r^{1/2}, and then only lambda <= C(r M_T)^{1/2}, which is not <= C M_T. The bound is true. Insert: *Let I be a component of T' with farthest distance s. If s <= 4M_T, then u_T <= C M_T^{1/2} on I by (P2). If s > 4M_T, then N(s') >= max_I u_T for all s' <= s, so (P3) gives 2s^{1/2} max_I u_T <= C M_T, hence max_I u_T <= C M_T^{1/2}. So the slit values on |x| > rho_{i_1} contribute at most C M_T^{1/2}/rho_{i_1} <= C M_T to lambda.* Also say: if M_T = 0, then i_1 is not defined, but F =< u_{S_0} is trivial; the same for g if M_S = 0.

**3. Step 3: the assumption "int u_{S_0}dx >= 1/4" of Step 1 is used, but not verified.** Insert after the bound of h: *int u_{S_0}dx >= int u_K dx - int h dx >= pi/8 - C(fill+d(S_0)) >= 1/4.* No circle: the bound of h uses only m(S_0) > 2/5 and Harnack. For the majorant of g: int u_T dx >= int u_{K'}dx = pi/8.

**4. Step 4: x_0 must lie in K_0.** This is needed to apply (Position of the mass) with q = D_1G <= 1/2, and for K_0 in K. Insert: *At points of S_0 outside K_0: u_{S_0} <= u_{hull S_0} <= C r_5^{1/2} < m(K_0) <= m(S_0). So x_0 is in K_0, and for G > 0 only points outside K_0 count in Q(G): Q(G) <= r_5/|S_0| < 1/2. Also d(S_0) = |S_0|-2m(S_0) <= |S_0|-|K_0| <= r_5.*

**5. Step 4: order of symmetry and scaling.** "d(T_0) <= d(S_0)" is assumed before S_0, T_0 are scaled by 1/|K|, 1/|K'|; after the scaling only d(T_0) <= 5d(S_0) follows. This is harmless, but it is simpler to *make both fillings first (they do not use the order), scale, and then exchange the names so that d(T_0) <= d(S_0).* Going back multiplies by |K||K'|, and |K||K'|(d(S_0)/|K|+d(T_0)/|K'|) >= (d(S_0)+d(T_0))/2. The bracket "(|K'| below is the length before scaling)" refers to nothing. State r = 4r_5: the other components have distance <= r_5 and length <= r_5, and the scaling factor is <= 2; the filling makes the distances to K smaller.

**Remarks (no effect on the proof).** (a) The notation allows a factor e^{pi t eps(1+|z|)}. On the real line it must be read without growth in |x| (a boundary bound eps|x| on a half-line has no finite harmonic majorant). This is true here, because all bounds on R come from L2 norms or from integrals over T' and are uniform in x; one line should say it. (b) Step 2 (b), bracket "v <= C e(T)rho": true for s >= -eps/4, not near the landing point; there v <= max u_T <= C r^{1/2} is used, and this is enough. (c) "r <= r(eps)" in Step 2 is a real condition: A/rho must be small. For eps = .2 the path fails numerically at rho = 8 and is right at rho = 25.

## Recomputation of the critical points

**Step 2.** z = x-iy, sin(nu) = -x/rho. R = 1/(2 sin b_0) = rho e^{-i nu}(1+O(rho^{-2})), and R(b-b_0)^2/2 = s^2/(8 rho) on the path (real: direction of steepest descent). Re(1/b_0) = 2y(1+O(rho^{-2})), so v(b_0) = 2e_+y to first order.
(a) 160e_+^2rho^3 is the exact maximum of 8e_+rho s-s^2/(10 rho), and e_+rho^2 <= C r rho^2 = C/(16 Lambda^2). (b) The loss eps^2/(160 rho) against v <= C r^{1/2} = C/(4 Lambda rho): Lambda >= C/eps^2 is enough; Y u_T <= C_eps r/rho is small for r <= r(eps). Vertical piece: the loss at the real end is (1/(8 rho))[A^2 cos nu cos^2(nu/2)-cos nu sin^2 nu-2A sin^2 nu cos(nu/2)]; for A = 16/eps its minimum over nu and eps is 2.08 times the number in the text. (c) y b >= 4 there, so the constant is >= .077 >= .07. (d) The landing point has the distance tan^2(nu/2)Lambda^2 r from the edge, and tan^2(nu/2) <= (1-eps)/(1+eps); so a gain of eps y/(8 rho^2) >= eps^2/(8 rho) is left, more than C r^{1/2} and 2ry = y/(8 Lambda^2rho^2). E(z): (1+2r)y <= u_K(z) as soon as Lambda > 1+1/(2 rho).
**Step 3.** In the lower half-plane H_0 >= u_{S_0}+X_+y, in the upper one H_0 >= u_{S_0}+X_-|y| (because u_{S_0} >= |y|), and on R H_0 = (1+(X_+ + X_-)/2)u_{S_0}. For h: h(x_0) <= m(S)-m(S_0) <= (fill+d(S_0))/2; since 2/5 < u_{S_0}(x_0) <= ((1/2+r)^2-x_0^2)^{1/2}, we have |x_0| <= .3+2r, so x_0+-1 is at a distance >= .19 from the hull and u_{S_0} <= C|y| near these two points; so the part of the circle |z-x_0| = 1 far from R has a harmonic measure >= c. In Lemma Q the small arcs give int_{sin theta < eps} M_T sin^2(theta)dtheta = O(eps^3M_T). Order of the constants: eps, Lambda, r; C_12 and c_11 do not depend on them. Factor 2: S = K, T = [-1/2,1/2+m] gives F =< (1+m)u_K, 2A = 1+m = |S||T|, as it must be.
**Step 4** (after scaling, d = d(S_0) >= d(T_0), L = log(32D_1)): 2A <= |S_0||T_0|-d(|T_0|-|S_0|[2th+eps'(16L+2)]). With D_1 = 430, eps' = 1/1000 the bracket [..] is .178+.155, so 2A <= |S_0||T_0|-d/2, and c = 1/8 before scaling. If d(S_0) = d(T_0) = 0, both sets are intervals and the claim is (One interval).

## Numerical tests (own programs; tests, not proofs)

**1. Lemma P.** 6789 random sets (up to 11 components outside K', scales 10^{-10} to 10^{-2}): e(T) <= .72(1+2r)M_T, constant in (P3) <= 1.39. 1783 random sets: constant in (P1) <= 1.00, in (P2) <= 1.00. 4000 random sets: max of u_T on T' <= .70M_T^{1/2} (issue 2), the sum for lambda <= .91M_T. (The first state of this report gave 2.1 for (P1). That number came from a quadrature that was too coarse near the edges of K'; it is withdrawn.) h(-i) <= .30(fill+d(S_0)) for 351 random sets S_0 = K minus gaps.

**2. Path of Step 2:** maximum over the path of [exponent - u_K(z)]/(2e_+y), seven angles up to +-1.3. T' = [1/2+.3r,1/2+r]: 1.069 (Lambda = 5), 1.0042 (Lambda = 20), 1.00026 (Lambda = 80); 60 random two-sided T with 3 to 13 components, Lambda = 25: at most 1.0032. All other parts of the path stay below u_K(z).

**3. Direct test of the growth of F** (exact supremum of |F(z)|^2 divided by the integral of |F|^2 off S, up to 1400 bits), exponent for (S,T) minus exponent for (K,K'); r = .02; "saddle" = saddle value of u_T(zeta)-2Im(zeta z).

| S, T | z | measured, t = 60 | t = 110 or 120 | (saddle - u_K)+(u_S-u_K) |
|---|---|---|---|---|
| K, K u [.505,.52] | -.35i | .00261 | .00249 | .00234 |
| K, K u [.505,.52] | -.6i | .00354 | .00345 | .00323 |
| K, K u [.505,.52] | +.6i | .00052 | .00048 | .00046 |
| both K u [.505,.52] | -.6i | .00451 | .00434 | .00406 |
| both K u [.505,.52] | .47-.37i | .00418 | .00395 | .00371 |
| K minus (.4,.401), K u [.505,.52] | -.6i | -.01433 | -.01345 | -.01340 |

The differences to the last column decrease with t. So the contour shift gives the true exponent, the upper edge acts only in the lower half-plane, and S' and T' do not interact to first order: this is what Steps 2 and 3 claim.

**4. Eigenvalue test of the conclusion** (200 to 1200 bits; D(t) = (1/pi)log(delta(K,tK')/delta(S,tT)) with delta as in the definitions, D(t)/t -> 2A(S,T)-1).

| S | T | 2m(S)2m(T)-1 | D(t)/t, t = 100 to 120 | 2m(S)meas(T)-1 (bound of Step 3) | meas(S)meas(T)-1 |
|---|---|---|---|---|---|
| K u [.51,.52] | the same | .0017 | .0018 | .0109 | .0201 |
| K u [.55,.6] | the same | .0080 | .0083 | .0542 | .1025 |
| K u [.52,.57] | the same | .0148 | .0151 | .0577 | .1025 |
| K u +-[.52,.57] | the same | .0297 | .0285 | .1162 | .2100 |
| K u [.6,.7] | the same | .0151 | .0148 | .1083 | .2100 |
| K u [.505,.525] | the same | .0077 | .0082 | .0239 | .0404 |
| K u [.51,.52] u [.53,.54] u [.55,.56] | the same | .0030 | .0032 | .0315 | .0609 |
| K u [.51,.53] | K u [-.54,-.51] | .0076 | .0072 | .0327 | .0506 |
| K minus (.4,.41) | K u [.52,.57] | -.0699 | -.0708 | -.0306 | .0395 |
| K minus (.4,.401) | K u [.51,.53] | -.0526 | -.0531 | -.0363 | .0190 |
| K minus (.45,.46) | the same | -.0830 | -.0836 | -.0520 | -.0199 |

The bound of Step 3 holds in all examples with a large margin, and the exponent is close to 2m(S)2m(T).

## What I did not check
The proofs of the allowed facts (N), (One interval), (Position of the mass). (Step 4 depends on the last one, so I only tested it: 2468 random sets with up to 6 components, smallest value of d(S)log(32q/G)/q = 1.76, claimed >= .29.) Sections B1, B2, B4, B5, B6 and the way they use Theorem B3. A numerical value of r_5 (it is absolute, but very small: the text needs Lambda >= C/eps^2 and r << Lambda^{-2}). The numerical tests use sets with r between .02 and .2 for the eigenvalues, which is outside the range r <= r_5; they support the statement, they do not prove it.

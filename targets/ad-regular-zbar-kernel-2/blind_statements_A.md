Curated by Paata Ivanisvili

# N053, second attack: statements only (for a blind reconstruction)

## Definitions

K(z) = conj(z)/z^2 for z in C \ {0}. dA is area measure, d = d/dz and dbar = d/d(conj z) are the Wirtinger derivatives, H^1 is length. Discs B(x,r) are open.

**AD-regular.** A locally finite Borel measure mu on C with support E is *AD-regular* if there is C_0 with C_0^{-1} r <= mu(B(x,r)) <= C_0 r for all x in E and 0 < r <= diam E, r < infinity.
**T_K is bounded on L^2(mu)** if there is C_1 with || int_{|x-y|>eps} K(x-y) f(y) dmu(y) ||_{L^2(mu)} <= C_1 ||f||_{L^2(mu)} for all eps > 0 and all f in L^2(mu) with bounded support.

**Fields.** Let nu be AD-regular with unbounded support. Put
C_nu(z) = int [ 1/(z-w) + 1_{|w|>1}/w ] dnu(w),   u_nu(z) = int [ K(z-w) + 1_{|w|>1} conj(w)/w^2 ] dnu(w).
These integrals converge absolutely for dA-almost every z and define functions in L^p_loc(dA) for every p < infinity; dbar C_nu = pi nu and dbar u_nu = - d C_nu as distributions.
nu is *reflectionless* if there is a number lambda such that u = u_nu - lambda satisfies

    (1)   dbar( u C_nu ) + (1/2) d( C_nu^2 ) = 0        (distributions on C).

lambda is then unique, and (1) does not change if a constant is added to C_nu. (For measures for which the principal value of T_K 1 exists this says that it is constant almost everywhere.)
A reflectionless nu has *constant h* if there is a number h_0 such that, with the same u,

    (2)   dbar( u C_nu^2 ) + (1/3) d( C_nu^3 ) = - (2 pi^3/3) h_0 nu.

By (1), (2) does not change if a constant is added to C_nu.

**Blow-up limits.** W(mu) is the set of all weak limits (tested against continuous functions with compact support) of measures mu_{x_i,s_i}, mu_{x,s}(A) = s^{-1} mu(x + sA), with x_i in supp mu, s_i > 0 and s_i/diam(supp mu) -> 0. (If the support is unbounded the last condition is void.)

**Uniformly rectifiable** (UR) is meant in the sense of David and Semmes, for 1-dimensional AD-regular measures in the plane.

## Statements

**Theorem A (a compact AD-regular reflectionless measure).** Let x = (3 - sqrt 5)/2 and let mu_* be the sum of H^1 restricted to the circles {|z| = x^i}, i = 0,1,2,... Then mu_* is AD-regular with compact support, T_K is bounded on L^2(mu_*), and the principal value of int K(z-w) dmu_*(w) is 0 for mu_*-almost every z.
More generally, let r_0 > r_1 > ... -> 0 and m_i > 0 with sum m_i < infinity, and let mu be the sum of the uniform measures of mass m_i on the circles |z| = r_i. If the r_i satisfy r_{i+1} <= q r_i for some q < 1, then the principal value of K*mu vanishes on every circle if and only if (1/2) m_i r_i^2 = sum_{j>i} m_j (r_i^2 - 2 r_j^2) for all i.

**Theorem B (conservation law).** Let nu be AD-regular with unbounded support and reflectionless, u as in (1).
(a) There is a function h in L^infinity(nu), |h| <= C(C_0), with dbar(u C_nu^2) + (1/3) d(C_nu^3) = - (2 pi^3/3) h nu.
(b) If U is open and the support of nu in U is a C^1 arc Gamma, then nu = theta H^1 on U with theta bounded above and below on compact parts of Gamma, and h = theta^2 e^{-4 i alpha} nu-almost everywhere in U, alpha(z) being the angle of the tangent of Gamma at z.
(c) Suppose in addition that nu is invariant under z -> z+1, is supported in a strip |Im z| <= H, and has mass D per period. Then the integral of h over one period is D^3. In particular, if nu = theta H^1 on a set that is a locally finite union of C^1 arcs, then the mean of theta^2 e^{-4 i alpha} over a period (with respect to nu) is D^2, and ess sup theta >= D.

**Theorem C (main theorem).** Let mu be AD-regular and let T_K be bounded on L^2(mu). If mu is not uniformly rectifiable, then W(mu) contains a reflectionless measure nu with constant h whose support is not contained in a line.
Equivalently: if T_K is bounded on L^2(mu) and every reflectionless measure in W(mu) with constant h is supported by a line, then mu is uniformly rectifiable.

**Theorem D (piecewise smooth measures).** Let nu be AD-regular with unbounded support, reflectionless, with constant h_0. Suppose there is a closed discrete set X such that every point of supp nu \ X has a neighbourhood in which supp nu is a C^1 arc. Then nu = D H^1 restricted to a line of direction e^{i alpha}, and h_0 = D^2 e^{-4 i alpha}.

**Corollary E.** Let mu be AD-regular. Suppose that every nu in W(mu) has the property of Theorem D: its support is locally a C^1 arc off a closed discrete set. If T_K is bounded on L^2(mu), then mu is uniformly rectifiable. In particular, no set of this kind is both purely unrectifiable and such that T_K is bounded on L^2. The hypothesis on W(mu) holds for Huovinen's set (Proc. Amer. Math. Soc. 129 (2001), 3345-3351, Theorem 3.1), which is AD-regular and purely unrectifiable: I_0 = {[0,1]}; for odd n replace every segment J of I_{n-1} by J and J + i|J|/m_n; for even n replace every J = [x, x+|J|] of I_{n-1} by the m_n segments x + |J| [ (2l-1)/(2m_n), 2l/(2m_n) ], l = 1,...,m_n; the integers m_n grow very fast; E is the limit of the unions of the segments of I_n, with the natural measure. So T_K is unbounded on L^2 of this measure.

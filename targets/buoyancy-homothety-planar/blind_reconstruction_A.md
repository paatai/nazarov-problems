Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `buoyancy-homothety-planar`

Monday 21 December 2026. Read: the brief, `targets/ROLES.md`, the sheet N123, third-party literature in /tmp. Nothing else in the target folder was opened.

| Claim | Verdict | Where |
|---|---|---|
| **P1** (K = -K, one delta, lambda > 0) | **VALID**, complete own proof | Sections 1-5 |
| **P2** (centroid 0, one delta, real lambda != 0) | **VALID**, complete own proof | Sections 1-5 |
| **P3** (corollary) | **VALID** | Section 6 |
| **P4** (literature) | see Section 8 | Section 8 |

No correction of the statements is needed. The only imported theorem is the planar Blaschke-Santalo inequality, and it is used only through |E| >= |K| (Section 4).

**Route.** Parametrize the boundary by the area. For n on the boundary of the polar body put Mom(n) = (first moment of the cap of area delta in direction n) = delta h_B(n)/h_K(n).
Two sharp inequalities hold for every smooth K with centroid 0:
(I) the average of Mom over the cone measure of K is >= the value for the ellipse E with |E| = pi (|K|/|K^o|)^{1/2};
(II) the average of Mom over the cone measure of K^o is <= the same value, with equality only for ellipses.
If B_delta(K) = lambda K with lambda > 0, then Mom is constant, both averages agree, and K is an ellipse.

## 1. Regularity and notation

[a,b] = det(a,b), e = (cos phi, sin phi), e' = (-sin phi, cos phi), so [e,e'] = 1.

**1.1 (metacentre formula, every convex body K).** Let G(phi) = int_{C(phi)} y dy = delta g(phi), and let l(phi) > 0 be the length of the chord K cap {<x,e> = t(phi)}. This line meets int K because 0 < delta < |K|.
Hence t is continuous, and so are the end points of the chord and l. For small eps the chords for phi and phi+eps cut off the same area, so they cross inside K, at a point that tends to the midpoint of the chord as eps -> 0
(the two wedges have the areas eps a^2/2 + o(eps) and eps b^2/2 + o(eps), a + b = l + o(1)). Integration of y over the two wedges gives G'(phi) = (l^3/12) e'(phi), with a continuous right-hand side. So h_B(phi) = <g(phi),e(phi)> satisfies
h_B' = <g,e'>, h_B in C^2 and h_B + h_B'' = l^3/(12 delta) > 0.

**1.2.** If B_delta(K) = lambda K with lambda != 0, then h_B(phi) = lambda h_K(phi) (lambda > 0) or |lambda| h_K(phi + pi) (lambda < 0). By 1.1 h_K is C^2 and R = h_K + h_K'' > 0.
So below **K has a C^2 support function h with R > 0, and 0 is in int K** (the centroid is an interior point).

**1.3 (area parameter).** x(phi) = h e + h' e' is the boundary point with outer normal e, dx = R e' dphi. Let dv = [x,dx] = h R dphi; v runs over a circle of length Pi = 2|K|. With ' = d/dv:

    x' = n := e'/h,   [x,n] = 1,   n' = -k x,   k = 1/(h^3 R) > 0 continuous.

[y,n] <= 1 for y in K, with equality only at y = x. (n is the point of the rotated polar body that corresponds to x.) Put dv° = k dv = h^{-2} dphi; its total mass is Pi° = 2|K^o|. Averages:
A[f] = (1/Pi) int f dv (cone measure of K), A°[f] = (1/Pi°) int f k dv (cone measure of K^o). Put kappa = Pi°/Pi = |K^o|/|K| and |E| = pi kappa^{-1/2} = pi (|K|/|K^o|)^{1/2}.

**1.4 (coordinates).** For fixed v_0 write x_0, n_0, k_0 and y = m x_0 + s n_0, i.e. m = [y,n_0], s = [x_0,y]; dy = dm ds. On K the maximum of m is 1, attained only at x_0.
If the line m = const meets int K, then it cuts K in a chord with s_p <= s <= s_q; let w = s_q - s_p > 0 be its length and let q, p be its end points. As v_0 varies, q and p are C^1 functions of v_0 (the line is transversal to the boundary) as long as m = m(v_0) is C^1 and the line meets int K.
The parameter v_q lies in (v_0, v_0+Pi) and depends continuously and periodically on v_0. So v_0 -> v_q has degree one and

    int_0^Pi [q,q'] dv_0 = Pi,  and likewise for p.                                  (1)

**1.5 (caps).** For 0 < delta < |K| let r = r(v_0,delta) be the level with |{y in K: m >= r}| = delta, C = {m >= r}, Mom(v_0,delta) = int_C m dy. Since C is the cap in the direction e(phi_0) and m = <y,e>/h,

    Mom(v_0,delta) = delta h_B(phi_0)/h_K(phi_0).                                    (2)

For fixed v_0: d(delta) = -w dr and dMom = -r w dr, so d Mom/d delta = r. Also (bathtub principle), for every real rho,

    Mom(v_0,delta) <= delta rho + int_K (m - rho)_+ dy.                              (3)

**1.6 (three derivatives in v_0, delta fixed).** At fixed y we have dm/dv_0 = [y,-k_0 x_0] = k_0 s. The area of the cap is constant, so int_{s_p}^{s_q} (k_0 s - r') ds = 0, that is

    r' = k_0 (s_p + s_q)/2.                                                          (4)

Then (int_C y dy)' = int_{s_p}^{s_q} (r x_0 + s n_0)(k_0 s - r') ds = k_0 (w^3/12) n_0. Also int_C y dy = Mom x_0 + S n_0 with S = int_C s dy, and the n_0-component of its derivative is Mom + S'. Hence Mom + S' = k_0 w^3/12 and

    A[Mom] = (1/12) A[k w^3].                                                        (5)

## 2. Two identities

**Lemma 1 (constant level).** Let 0 <= m < 1 be constant. Then A°[s_q^2] = A°[s_p^2] = (1 - m^2)/kappa.
*Proof.* The line meets int K because m x_0 is in int K. From q = m x_0 + s_q n_0 we get q' = m n_0 + s_q' n_0 - s_q k_0 x_0, so [q,q'] = m^2 + m s_q' + k_0 s_q^2.
Integrate and use (1): Pi = m^2 Pi + int k s_q^2 dv_0. The same for p. []

**Lemma 2 (level r of the delta-cap).** For every delta in (0,|K|): 1 = A[r^2] + (1/4) A[k w^2] - A[r'^2/k].
*Proof.* q = r x_0 + s_q n_0 gives q' = r' x_0 + (r + s_q') n_0 - s_q k_0 x_0 and [q,q'] = r^2 + r s_q' - r' s_q + k_0 s_q^2. Integrate by parts and use (1): Pi = int (r^2 - 2 r' s_q + k s_q^2) dv_0. The same holds for p.
The half-sum is Pi = int (r^2 - r'(s_q+s_p) + k (s_q^2+s_p^2)/2) dv_0. By (4) r'(s_q+s_p) = k (s_q+s_p)^2/2, so the integrand is r^2 - k s_q s_p, and -s_q s_p = w^2/4 - (s_q+s_p)^2/4 = w^2/4 - r'^2/k^2. []

**Lemma 3 (Poincare inequality = Minkowski's inequality in the plane).** For f in C^1(R/Pi Z): A[f^2] - A[f]^2 <= A[f'^2/k].
*Proof.* For v let v^ be the parameter with n(v^) = -theta n(v), theta > 0 (the opposite normal). f(v) - f(v^) changes its sign when v is replaced by v^, so there is v_1 with f(v_1) = f(v_1^) =: c.
Let eta(v) = [n(v_1),n(v)]. It is positive on (v_1,v_1^), negative on (v_1^,v_1+Pi), with simple zeros at v_1, v_1^; and eta' = -k [n(v_1),x], (eta'/k)' = -[n(v_1),n] = -eta.
On each arc write f - c = eta g. Then f'^2/k - (f-c)^2 = eta^2 g'^2/k + (eta eta' g^2/k)', and eta eta' g^2 = (f-c)^2 eta'/eta tends to 0 at the end points because f - c = O(dist) and eta ~ dist.
So int f'^2/k >= int (f-c)^2 >= int (f - A[f])^2. []

## 3. Inequality (I)

Let M(delta) = A[Mom(.,delta)], 0 < delta < |K|. By 1.5 M is C^1 and concave with M' = A[r]; M(0+) = 0, and M(|K|-) = 0 because the centroid of K is 0; M > 0 inside.
Lemma 2 and Lemma 3 (f = r) give 1 <= A[r]^2 + (1/4) A[k w^2]. Hoelder's inequality and (5) give A[k w^2] <= A[k w^3]^{2/3} A[k]^{1/3} = (12 M)^{2/3} kappa^{1/3}. Hence

    M'^2 >= 1 - c M^{2/3},   c = (1/4) 12^{2/3} kappa^{1/3},   0 < delta < |K|.       (6)

**The disc.** For the disc of area |E| (where k = kappa) Mom does not depend on v_0. With r = cos th, th in (0,pi): w = 2 sin th/kappa^{1/2}, delta = (th - sin th cos th)/kappa^{1/2}, and
M_*(delta) = kappa w^3/12 = 2 sin^3 th/(3 kappa^{1/2}). So c M_*^{2/3} = sin^2 th, i.e. (6) is an equality. M_* increases on [0,|E|/2] from 0 to y_* = c^{-3/2}, and
P(M_*(delta)) = delta there, where P(y) = int_0^y (1 - c u^{2/3})^{-1/2} du, 0 <= y <= y_*, P(y_*) = |E|/2. (M_* is the function of the ellipses with centre 0 and area |E| as well.)

**Proposition I.** Let the centroid of K be 0, 0 < delta < |K|, d = min(delta,|K|-delta) and d <= |E|/2. Then M(delta) >= M_*(d).
*Proof.* If M(delta) >= y_*, this is clear. Let M(delta) < y_*. By (6) M'(delta) != 0. If M'(delta) > 0, then by concavity M' > 0 and M < y_* on (0,delta], and (6) gives (P(M))' >= 1 there. So P(M(delta)) >= delta; hence delta <= |E|/2 and M(delta) >= M_*(delta) >= M_*(d).
If M'(delta) < 0, the same argument on [delta,|K|) from the right end gives P(M(delta)) >= |K| - delta and M(delta) >= M_*(|K|-delta) >= M_*(d). []

## 4. Inequality (II)

**Proposition II.** Let 0 in int K and 0 < delta <= |E|/2. Then A°[Mom(.,delta)] <= M_*(delta). Equality holds only if K is an ellipse with centre 0.
*Proof.* Let r_* = cos th_* in [0,1) belong to the disc of area |E| and this delta. Use (3) with rho = r_* for every v_0 and average:
A°[Mom] <= delta r_* + int_{r_*}^1 (m - r_*) W(m) dm, W(m) = A°[s_q - s_p] at the constant level m. By Lemma 1 and the Cauchy-Schwarz inequality W(m) <= A°[s_q^2]^{1/2} + A°[s_p^2]^{1/2} = 2((1-m^2)/kappa)^{1/2} = W_*(m),
the chord length of the disc at the level m. For the disc (3) is an equality with rho = r_*, so the right-hand side is <= M_*(delta).
In the case of equality W = W_* for almost every, hence (continuity) for every m in (r_*,1). So s_q = -s_p = ((1-m^2)/kappa)^{1/2} for every v_0: near x_0 the boundary of K is the arc of the ellipse m^2 + kappa s^2 = 1 (in the coordinates of x_0). On this ellipse k is the constant kappa.
So k = kappa everywhere, x'' = -kappa x, x(v) = a cos(kappa^{1/2} v) + b sin(kappa^{1/2} v), and K is an ellipse with centre 0. []

**Imported theorem (Blaschke 1917 in the plane; Santalo 1949).** If K is a convex body in R^2 whose centroid is 0 (in particular if K = -K), then |K||K^o| <= pi^2. (For general K the inequality holds with the Santalo point as the origin.
If 0 is the centroid of K, then 0 is the Santalo point of K^o, and the inequality for K^o is the stated one.) Consequence: |E| = pi (|K|/|K^o|)^{1/2} >= |K|. So delta <= |K|/2 implies delta <= |E|/2.

## 5. Proof of P1 and P2

P1 is contained in P2, since the centroid of K = -K is 0. Let the centroid of K be 0 and B_delta(K) = lambda K, lambda != 0. By 1.2 all of Sections 1-4 applies.

**Reduction to delta <= |K|/2.** The caps C_delta(phi) and C_{|K|-delta}(phi+pi) are complementary, and int_K y dy = 0. So delta g_delta(phi) = -(|K|-delta) g_{|K|-delta}(phi+pi), and B_{|K|-delta}(K) = -(delta lambda/(|K|-delta)) K. So we may assume delta <= |K|/2 (lambda may change its sign). Then delta <= |E|/2.

**Case lambda > 0.** By (2) Mom(.,delta) = delta lambda is constant. Propositions I and II: M_*(delta) <= M(delta) = delta lambda = A°[Mom] <= M_*(delta). So equality holds in Proposition II, and K is an ellipse with centre 0.

**Case lambda < 0.** Now h_B(phi) = |lambda| h(phi+pi), so by (2) Mom(.,delta) = delta |lambda| xi, xi(phi) = h(phi+pi)/h(phi).
(a) A°[xi] = int h(phi+pi) h(phi)^{-3} dphi / int h^{-2} dphi >= 1, by Hoelder's inequality: int h(phi)^{-2} <= (int h(phi+pi) h(phi)^{-3})^{2/3} (int h(phi+pi)^{-2})^{1/3}. So delta |lambda| <= A°[Mom(.,delta)] <= M_*(delta).
(b) The complement of the cap of area |K|-delta in the direction e(phi) is the cap of area delta in the direction e(phi+pi). Since int_K y dy = 0, Mom(phi,|K|-delta) = delta h_B(phi+pi)/h(phi) = delta |lambda|. This is constant, so Proposition I for |K|-delta gives delta |lambda| = M(|K|-delta) >= M_*(delta).
By (a) and (b) equality holds in Proposition II, and K is an ellipse with centre 0. [] (A posteriori K = -K, so lambda may then also be taken positive.)

*Where the hypotheses enter.* Centroid 0: M(|K|) = 0, the complement formulas, and |E| >= |K|. One value of delta is enough. No smallness, no closeness to the disc.

## 6. Proof of P3

B_delta commutes with affine maps: B_delta(TK) = T B_delta(K) with delta replaced by |det T| delta. Translate so that the centroid of K is 0; then B_delta(K) = lambda K + a (with a new a).
* delta = |K|/2: g(phi+pi) = -g(phi), so B = -B, and lambda K + a = -lambda K - a. So K is symmetric about -a/lambda. The centre of symmetry is the centroid 0, so a = 0, and P2 applies.
* TK = K for an affine T with exactly one fixed point: |det T| = 1 and T fixes the centroid 0, so T is linear and has no fixed vector != 0. B_delta(K) = B_delta(TK) = T B_delta(K) gives lambda K + a = lambda K + Ta, so Ta = a, a = 0, and P2 applies. []

## 7. Checks on special cases
* Ellipses: equality in (6), in (I) and in (II); lambda = 2 sin^3 th/(3(th - sin th cos th)).
* delta = |K|/2, K = -K: r = 0, Lemma 2 reads A[k w^2] = 4, and Proposition II is Cauchy-Schwarz. This is the planar centroid body case.
* Bodies with segments or corners in the boundary cannot be solutions by 1.1; for polygons (I) and (II) hold strictly in the tests.
* Linearization at the disc: the mode n >= 3 of B_delta(K)/lambda has the multiplier P_n = C^{(2)}_{n-2}(cos th)/C^{(2)}_{n-2}(1), |P_n| < 1, for every th in (0,pi); n = 2 has P_2 = 1 (linear images). Consistent with rigidity for every delta.
* Numerics (evidence only): `code_blind_A/test_G.py`, `code_blind_A/test_G3.py` (random polygons, delta/|K| from 0.03 to 0.8).

## 8. Literature (P4)
In progress.

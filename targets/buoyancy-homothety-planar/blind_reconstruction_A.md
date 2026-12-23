Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `buoyancy-homothety-planar`

Monday 21 December 2026. Read: the brief, `targets/ROLES.md`, the sheet N123, third-party literature in /tmp. Nothing else in the target folder was opened.

| Claim | Verdict | Where |
|---|---|---|
| **P1** (K = -K, one delta, lambda > 0) | **VALID**, complete own proof | Sections 1-5 |
| **P2** (centroid 0, one delta, real lambda != 0) | **VALID**, complete own proof | Sections 1-5 |
| **P3** (corollary) | **VALID**; the extra hypotheses are not needed | Section 5 (and a direct proof in Section 6) |
| **P4** (literature) | **VALID as far as I can tell** | Section 8 |

**The statements are correct, but the hypotheses can be weakened.** The proof below gives more than P1-P3:

> **Theorem.** Let K be a convex body in R^2, 0 < delta < |K|, and B_delta(K) = lambda K + a for some real lambda != 0 and some vector a. Then K is an ellipse. Its centre is the fixed point of x -> lambda x + a.

So the centroid condition in P2, the condition "delta = |K|/2 or an affine symmetry" in P3, and the symmetry in P1 are superfluous. This would be a complete positive answer to Question 2 of Zawalski for n = 2. This stronger statement was not in my brief, so it needs its own audit. No theorem is imported (Blaschke-Santalo is not used).

**Route.** Parametrize the boundary by the area. For n on the boundary of the polar body put Mom(n) = delta h_B(n)/h_K(n), the first moment of the cap of area delta in the direction n. Compare K with the disc of area |E| = pi (|K|/|K^o|)^{1/2}:
(I) the average of Mom over the cone measure of K is at least the value of the disc (a differential inequality in delta);
(II) the average of Mom over the cone measure of K^o is at most the value of the disc (Cauchy-Schwarz on chords of constant level), with equality only for ellipses.
If B_delta(K) = lambda K with lambda > 0, then Mom is constant, so both averages agree and equality holds in (II).

## 1. Preparation

[a,b] = det(a,b), e = (cos phi, sin phi), e' = (-sin phi, cos phi), so [e,e'] = 1.

**1.1 (metacentre formula, every convex body K).** Let G(phi) = int_{C(phi)} y dy = delta g(phi), and let l(phi) > 0 be the length of the chord K cap {<y,e> = t(phi)}. This line meets int K because 0 < delta < |K|.
Hence t, the end points of the chord and l are continuous. The chords for phi and phi+eps cut off the same area, so they cross inside K. The two wedges between them have the areas eps a^2/2 + o(eps) and eps b^2/2 + o(eps), a + b = l + o(1), so the crossing point tends to the midpoint of the chord.
(If they did not cross in int K, one cap would contain the other, and the areas would differ.) With the crossing point c_eps, the wedges contribute c_eps times the difference of their areas, which is 0, plus eps e'(phi) (a^3 + b^3)/3 + o(eps), and a, b -> l/2. So G'(phi) = (l^3/12) e'(phi), a continuous function. So h_B(phi) = <g(phi),e(phi)> satisfies h_B' = <g,e'>, h_B is C^2, and h_B + h_B'' = l^3/(12 delta) > 0.

**1.2 (choice of the origin, regularity).** Let B_delta(K) = lambda K + a, lambda != 0. The points g(phi) are centroids of caps, hence interior points of K, so B_delta(K) lies in int K. Therefore |lambda| < 1, the map f(x) = lambda x + a sends K into B_delta(K), a subset of int K, and its fixed point z satisfies z = f(z) in B_delta(K), so z in int K.
B_delta commutes with translations. Replace K by K - z: then **0 is in int K and B_delta(K) = lambda K**. (If a = 0, then z = 0 and nothing changes.) With h = h_K we get h_B(phi) = lambda h(phi) for lambda > 0 and h_B(phi) = |lambda| h(phi+pi) for lambda < 0.
By 1.1 h is C^2 and R = h + h'' > 0. In Sections 1.3-4 K is **any** convex body with 0 in int K, h in C^2 and R > 0, and delta is any number in (0,|K|).

**1.3 (area parameter).** x(phi) = h e + h' e' is the boundary point with the outer normal e, and dx = R e' dphi. Let dv = [x,dx] = h R dphi; v runs over a circle of length Pi = 2|K|. With ' = d/dv:

    x' = n := e'/h,   [x,n] = 1,   n' = -k x,   k = 1/(h^3 R) > 0, continuous.

[y,n] = <y,e>/h <= 1 for y in K, with equality only at y = x. (n runs over the boundary of the rotated polar body.) k dv = h^{-2} dphi has the total mass Pi° = 2|K^o|. Averages:
A[f] = (1/Pi) int f dv (cone measure of K), A°[f] = (1/Pi°) int f k dv (cone measure of K^o). Let kappa = A[k] = Pi°/Pi = |K^o|/|K| and |E| = pi kappa^{-1/2}. Note A[n] = (1/Pi) int x' dv = 0.

**1.4 (coordinates).** For fixed v_0 write x_0, n_0, k_0 and y = m x_0 + s n_0, i.e. m = [y,n_0], s = [x_0,y]; dy = dm ds. On K the maximum of m is 1, attained only at x_0.
A line m = const that meets int K cuts K in a chord s_p <= s <= s_q; w = s_q - s_p > 0, and q, p are its end points. If the level m = m(v_0) is C^1 (or constant) and the line meets int K for every v_0, then q and p are C^1 functions of v_0, since the line is transversal to the boundary.
Since q != x_0, the parameter v_q lies in (v_0,v_0+Pi), and it is continuous with v_q(v_0+Pi) = v_q(v_0) + Pi. The same holds for p. So

    int_0^Pi [q,q'] dv_0 = int dv_q = Pi,   int_0^Pi [p,p'] dv_0 = Pi.                (1)

**1.5 (caps).** Let r = r(v_0,delta) be the level with |{y in K: m >= r}| = delta, C = {m >= r} (the cap in the direction e(phi_0)), and Mom(v_0,delta) = int_C m dy. Since m = <y,e(phi_0)>/h(phi_0),

    Mom(v_0,delta) = delta h_B(phi_0)/h(phi_0).                                      (2)

For fixed v_0: d delta = -w dr and d Mom = -r w dr, so (d/d delta) Mom = r. For every real rho, int_C m = delta rho + int_C (m-rho), so

    Mom(v_0,delta) <= delta rho + int_K (m - rho)_+ dy,  with equality for rho = r.  (3)

**1.6 (derivatives in v_0, delta fixed).** At fixed y, dm/dv_0 = [y,-k_0 x_0] = k_0 s. The area of the cap is constant, so r is C^1 and int_{s_p}^{s_q} (k_0 s - r') ds = 0, that is

    r' = k_0 (s_p + s_q)/2.                                                          (4)

Then (int_C y dy)' = int_{s_p}^{s_q} (r x_0 + s n_0)(k_0 s - r') ds = k_0 (w^3/12) n_0. On the other hand int_C y dy = Mom x_0 + S n_0 with S = int_C s dy, and the n_0-component of its derivative is Mom + S'. Hence Mom + S' = k_0 w^3/12 and

    A[Mom] = (1/12) A[k w^3].                                                        (5)

## 2. Three lemmas

**Lemma 1 (constant level).** Let 0 <= m < 1 be constant. Then A°[s_q^2] = A°[s_p^2] = (1 - m^2)/kappa.
*Proof.* The line meets int K, because m x_0 is in int K. From q = m x_0 + s_q n_0 we get q' = (m + s_q') n_0 - s_q k_0 x_0 and [q,q'] = m^2 + m s_q' + k_0 s_q^2. Integrate and use (1): Pi = m^2 Pi + int k s_q^2 dv_0. The same for p. []

**Lemma 2 (level r of the cap of area delta).** 1 = A[r^2] + (1/4) A[k w^2] - A[r'^2/k].
*Proof.* q = r x_0 + s_q n_0 gives q' = (r' - s_q k_0) x_0 + (r + s_q') n_0 and [q,q'] = r^2 + r s_q' - r' s_q + k_0 s_q^2. By (1) and partial integration Pi = int (r^2 - 2 r' s_q + k s_q^2) dv_0, and the same with s_p.
The half-sum is Pi = int (r^2 - r'(s_q+s_p) + k (s_q^2+s_p^2)/2) dv_0. By (4) r'(s_q+s_p) = k (s_q+s_p)^2/2. So the integrand is r^2 - k s_q s_p, and -s_q s_p = w^2/4 - (s_q+s_p)^2/4 = w^2/4 - r'^2/k^2. []

**Lemma 3 (Poincare inequality; it is Minkowski's inequality in the plane).** For f in C^1(R/Pi Z): A[f^2] - A[f]^2 <= A[f'^2/k].
*Proof.* For v let v^ be the parameter with n(v^) = -theta n(v), theta > 0 (opposite normal). f(v) - f(v^) changes its sign when v is replaced by v^, so there is v_1 with f(v_1) = f(v_1^) =: c.
Let eta(v) = [n(v_1),n(v)]. It is positive on (v_1,v_1^), negative on (v_1^,v_1+Pi), and has simple zeros at v_1, v_1^. Also eta' = -k [n(v_1),x] and (eta'/k)' = -[n(v_1),n] = -eta.
On each arc write f - c = eta g. Then f'^2/k - (f-c)^2 = eta^2 g'^2/k + (eta eta' g^2/k)'. Here eta eta' g^2 = (f-c)^2 eta'/eta tends to 0 at the ends of the arc, because f - c = O(dist) and eta ~ dist.
So int f'^2/k dv >= int (f-c)^2 dv >= int (f - A[f])^2 dv. []

## 3. The disc, and inequality (I)

**The disc.** For the disc with centre 0 and area |E| we have k = kappa, and Mom does not depend on v_0; call it M_*(delta). With r = cos th: w = 2 sin th/kappa^{1/2}, delta = (th - sin th cos th)/kappa^{1/2}, M_*(delta) = kappa w^3/12 = 2 sin^3 th/(3 kappa^{1/2}).
Put c = (1/4) 12^{2/3} kappa^{1/3} and y_* = c^{-3/2}. Then c M_*^{2/3} = sin^2 th = 1 - M_*'^2. So M_* increases from 0 to y_* on [0,|E|/2], and P(M_*(delta)) = delta there, where P(y) = int_0^y (1 - c u^{2/3})^{-1/2} du for 0 <= y <= y_*; P(y_*) = |E|/2.

**The function M(delta) = A[Mom(.,delta)], 0 < delta < |K|.** By 1.5 it is C^1 with M' = A[r], and it is strictly concave since r decreases in delta. M(0+) = 0. Also M(|K|-) = A[ [int_K y dy, n] ] = [int_K y dy, A[n]] = 0 (for every origin). So M > 0.
Lemma 2 and Lemma 3 with f = r give 1 <= A[r]^2 + (1/4) A[k w^2]. By Hoelder's inequality and (5), A[k w^2] <= A[k w^3]^{2/3} A[k]^{1/3} = (12 M)^{2/3} kappa^{1/3}. Hence

    M'^2 >= 1 - c M^{2/3}   on (0,|K|).                                              (6)

**Proposition I.** Let 0 < delta < |K| and d = min(delta, |K|-delta, |E|/2). Then A[Mom(.,delta)] = M(delta) >= M_*(d).
*Proof.* If M(delta) >= y_*, this is clear. Let M(delta) < y_*. By (6) M'(delta) != 0. If M'(delta) > 0, then by concavity M' > 0 and M < y_* on (0,delta], and (6) gives (P(M))' >= 1 there, so P(M(delta)) >= delta.
If M'(delta) < 0, then M' < 0 and M < y_* on [delta,|K|), (P(M))' <= -1 there, and P(M(delta)) >= |K|-delta. In both cases P(M(delta)) >= d, that is M(delta) >= M_*(d). []

## 4. Inequality (II)

**Proposition II.** Let 0 < delta < |K| and d = min(delta, |E|/2). Then A°[Mom(.,delta)] <= M_*(d). Equality holds only if K is an ellipse with centre 0.
*Proof.* Let r_* = cos th_* in [0,1) be the level of the cap of area d of the disc; r_* = 0 if delta >= |E|/2. So delta r_* = d r_*. Use (3) with rho = r_* for every v_0 and average:
A°[Mom] <= d r_* + int_{r_*}^1 (m - r_*) W(m) dm, where W(m) = A°[s_q - s_p] at the constant level m. By Lemma 1 and the Cauchy-Schwarz inequality

    W(m) <= A°[s_q^2]^{1/2} + A°[s_p^2]^{1/2} = 2((1-m^2)/kappa)^{1/2} =: W_*(m),

which is the chord of the disc at the level m. For the disc (3) is an equality with rho = r_*, so d r_* + int_{r_*}^1 (m-r_*) W_*(m) dm = M_*(d).
In the case of equality W = W_* on (r_*,1) (both are continuous), so s_q = -s_p = ((1-m^2)/kappa)^{1/2} for every v_0 and every m in (r_*,1). So near x_0 the boundary of K is an arc of the ellipse m^2 + kappa s^2 = 1 (coordinates of x_0), an area preserving linear image of the disc of area |E|. Hence k_0 = kappa.
This holds for every v_0, so x'' = -kappa x, x(v) = a_1 cos(kappa^{1/2} v) + a_2 sin(kappa^{1/2} v), and K is an ellipse with centre 0. []

## 5. Proof of the Theorem, of P1, P2 and P3

**Reduction to delta <= |K|/2.** C_delta(phi) and C_{|K|-delta}(phi+pi) are complementary, so delta g_delta(phi) + (|K|-delta) g_{|K|-delta}(phi+pi) = int_K y dy. Hence B_{|K|-delta}(K) = -(delta/(|K|-delta)) B_delta(K) + const, which is again lambda' K + a' with lambda' != 0. So let delta <= |K|/2; the sign of lambda is arbitrary. Choose the origin as in 1.2. Put d = min(delta,|E|/2). This is the number d of Proposition II for delta, and also the number d of Proposition I for delta and for |K|-delta.

**Case lambda > 0.** By (2) Mom(.,delta) = delta lambda is constant. Propositions I and II give M_*(d) <= A[Mom] = delta lambda = A°[Mom] <= M_*(d). So equality holds in Proposition II.

**Case lambda < 0.** Now h_B(phi) = |lambda| h(phi+pi), and by (2) Mom(.,delta) = delta |lambda| xi with xi(phi) = h(phi+pi)/h(phi).
(a) A°[xi] = int h(phi+pi) h(phi)^{-3} dphi / int h^{-2} dphi >= 1, because int h(phi)^{-2} <= (int h(phi+pi) h(phi)^{-3})^{2/3} (int h(phi+pi)^{-2})^{1/3} (Hoelder). So delta |lambda| <= A°[Mom(.,delta)] <= M_*(d).
(b) The cap of area |K|-delta in the direction e(phi) is the complement of the cap of area delta in the direction e(phi+pi). So Mom(phi,|K|-delta) = [int_K y dy, n(phi)] + delta h_B(phi+pi)/h(phi) = [int_K y dy, n(phi)] + delta |lambda|. Since A[n] = 0, M(|K|-delta) = delta |lambda|, and Proposition I gives delta |lambda| >= M_*(d).
By (a) and (b) equality holds in Proposition II.

In both cases K is an ellipse whose centre is the chosen origin. Let z be the centre of K in the original coordinates and return to the original delta, lambda, a. Then K is symmetric about z, so B_delta(K) is symmetric about z too, and lambda z + a = z: the centre is the fixed point of x -> lambda x + a. **This proves the Theorem.** []

* **P1, P2:** a = 0, the fixed point is 0, so K is an ellipse with centre 0.
* **P3:** a special case of the Theorem. The centre of an ellipse is its centroid.

## 6. P3 directly from P2 (as the claim suggests)
Translate so that the centroid of K is 0.
* delta = |K|/2: g(phi+pi) = -g(phi), so B = -B and K is symmetric about -a/lambda. The centre of symmetry is the centroid 0, so a = 0.
* TK = K, T affine with exactly one fixed point: T is area preserving and fixes the centroid 0, so T is linear without fixed vectors != 0. lambda K + a = B_delta(TK) = T B_delta(K) = lambda K + Ta, so Ta = a and a = 0.
In both cases P2 applies.

## 7. Tests
* Ellipses: equality in (6), (I) and (II); lambda = 2 sin^3 th/(3(th - sin th cos th)). The claim is not vacuous.
* delta = |K|/2, K = -K: r = 0 and Lemma 2 reads A[k w^2] = 4 (centroid body case).
* delta near 0: (I) and (II) become Jensen's inequality for k^{1/3} with the weights 1 and k.
* Polygons and bodies with segments or corners: never solutions, by 1.1. In the polygon tests the average of h_B/h_K over the cone measure of K was always strictly larger than the average over the cone measure of K^o (this is the consequence of (I) and (II) that excludes them). The polygon tests did not compare the averages with the disc of area |E|; `test_smooth.py` does this for smooth bodies.
* Linearization at the disc: B_delta(K)/lambda acts on the mode n >= 3 by P_n = C^{(2)}_{n-2}(cos th)/C^{(2)}_{n-2}(1), and |P_n| < 1 for every th in (0,pi); P_2 = 1. So there is no bifurcation at any delta, also without symmetry, in contrast to flotation bodies.
* Numerics (evidence only), `code_blind_A/`: `test_smooth.py` checks Lemmas 1-3, (5), (6), (I), (II) for smooth non-symmetric bodies, delta/|K| = 0.05,...,0.9, origin at the centroid and at shifted points: the identities hold to about 6 digits and all inequalities hold. `test_G.py`, `test_G3.py`: random polygons.

## 8. Literature (P4)
* Zawalski, arXiv:2507.11850, Question 2: "Let K in R^n be a convex body, and let delta in (0,vol_n(K)) be such that the body of buoyancy B_delta(K) and K are homothetic. Is K an ellipsoid?" (read in the source). "Homothetic" there means a dilation with some centre. For K = -K the body B_delta(K) is symmetric, so P1 answers this question for n = 2, K = -K; the Theorem above answers it for n = 2.
* delta = |K|/2, K = -K: planar case of Problem 8 of Busemann and Petty. Zawalski reports that they announced the positive answer without a published proof, and cites Balestro, Martini, Shonoda, Expo. Math. 37 (2019), 347-381, Theorem 6.2 (arXiv:1702.01449; statement checked: a normed plane whose unit circle has constant Minkowski curvature is Euclidean).
* Near the disc: thesis of V. Shaw (2026), DOI 10.14288/1.0452427. By its abstract: for fixed delta in (0,|K|/2) there is eps(delta) > 0 such that (1-eps)B in K in (1+eps)B and B_delta(K) homothetic to K imply that K is an ellipse. No symmetry is assumed. (Abstract only; full text not read.)
* Related: volume product inequality for flotation bodies with small delta (Stancu, Canad. Math. Bull. 52 (2009)); Ulam floating bodies = bodies of buoyancy (Huang, Slomka, Werner, arXiv:1803.08224).
* Searches (21 December 2026; arXiv, OpenAlex, web): body of buoyancy, homothety conjecture, Ulam floating body, metronoid, centroid body homothetic. No global result for a single delta != |K|/2 was found. A 2024 survey on flotation by Alfonseca, Ryabogin, Stancu and Yaskin (listed as submitted) was not available. Verdict: P4 is correct as far as I can tell.

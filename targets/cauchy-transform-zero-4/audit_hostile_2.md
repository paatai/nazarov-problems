Curated by Paata Ivanisvili

# Hostile audit, part 2: N054, target cauchy-transform-zero-4 (Line 1, finite unions of arcs), Sections 5 and 7, then the supplement

Started 01:09 PT, finished 01:34 PT, December 30, 2026. Frozen copy of the audited text: `EX/n054_4_audit_version_part2.md`, md5 4c0c32cb6c5018e3ad6bfb941d04e545.
Frozen copy of the supplement: `EX/n054_4_audit_version_supplement.md`, md5 04b4a975becdf4f28e99907fdb1d1344.
Theorems 1 to 4 of the text are used as given (another auditor checks them); results (A), (B), (C), (E) of the sheet are used as given.

## Verdicts

| Claim | Verdict |
|---|---|
| Theorem 6 (a), (b) (approximation) | VALID (two cosmetic fixes F1, F2) |
| Theorem 6 (c) (negative part) | VALID |
| Theorem 2(e) (Section 5: unique, or preimage of intervals) | VALID WITH FIXES (F3, one paragraph) |
| Corollary 5 | VALID |
| Theorem 7 (rigidity on analytic arcs), Lemmas 7.1-7.4 | VALID (cosmetic additions F4-F6) |
| Corollary 8 | VALID |
| Proposition 9 | VALID |
| Supplement: Lemma S1 | VALID |
| Supplement: Theorem 10 (decorated plane trees) | VALID WITH FIXES (G1: uniqueness in (a) is false as stated, the levels of the vertices and the orientation are missing; G2, G3 one step each) |
| Supplement: Corollary 11 | VALID |

## 0. Scope

The task says "Sections 5 and 7" and describes them as Theorem 6 (approximation) and Theorem 7, Corollary 8 (rigidity). In the text Theorem 6 stands in Section 6, and Section 5 is the proof of Theorem 2(e) with Corollary 5. I audited all three: Section 6, Section 5, Section 7 (with Lemmas 7.1-7.4 and Proposition 9), then the supplement.

## 1a. Theorem 6 (Section 6 of the text), line by line

| Step | What I checked | Result |
|---|---|---|
| (a), "elementary = fills disjoint arcs" | nu_P with P not 0 has the density (i/pi)P tau/rho_+, zero at finitely many points, so it fills its arcs; conversely Theorem 1(b) gives nu' = nu_Q, deg Q <= k-1, k = number of the arcs. | ok |
| (a), nu' = 0 | Part (B) of the sheet allows nu' = 0 (P = 0 or no arcs), and 0 is not in TT_a. For d >= \|\|nu\|\| part (B) may return nu' = 0. | cosmetic, fix F1 |
| (a), the motions | S is a homeomorphism, so S_*nu' is a Borel measure; no measurability is hidden. The convergence is in total variation after the motion, so in particular weak; nothing weaker is claimed. | ok |
| (b), first statement | Proof of (A)(a) with a sequence nu_n in TT, sum \|\|nu_n-nu\|\| < oo. Weak type (1,1) on every one of the countably many edges and Borel-Cantelli give C(nu_n) -> C(nu) ds-a.e. on every edge; nu is absolutely continuous on the union of the edges, nu({x}) = lim nu_n({x}) = 0; for a.e. x with g(x) not 0 the densities g_n(x) are not 0 for large n (subsequence). Disjointness of the edges is not used. | ok |
| (b), second statement | (C)(c) of the sheet: the approximants have l_j in the closed gaps, so they fill their intervals; a path by Theorem 4(d). | ok |
| (c), claim nu'(S) = 0 | nu'(S) > 0 gives an edge e with H^1(e n S) > 0. e is analytic up to its end points (Theorem 2(d)), so \|z\|^2-1 = 0 on e. A = z^2(Cc nu')^2 is rational; on e -A dtheta^2 = (Cc nu')^2dz^2 = -pi^2g^2dtheta^2, so A >= 0 on e, A(z) = conj A(1/conj z) everywhere, A(0) = conj A(oo) = nu'(C)^2 > 0. So (Cc nu')^2 = Q^2/prod_{P*}(z-c) has a double pole at 0. The c are distinct, so all poles are simple. Contradiction. Also right if 0 is in E. | ok |
| (c), end | (E)(b) gives a solution nu not 0 on countably many circles S_i; nu'(union S_i) = 0 for all nu' in TT, so nu and nu' are mutually singular and \|\|nu'-nu\|\| = nu'(C)+nu(C). | ok |

**F1 (cosmetic, complete text).** In (a), "only if": "Apply (B) with d' = min(d, nu(C)/2). Then \|\|S_*nu'\|\| > nu(C)-d' > 0, so nu' is not 0; and a motion of size d' is a motion of size d."

**F2 (cosmetic).** The sentence after the theorem speaks of the closure of TT, while (a) is stated for TT_a. Both closures are the same: let nu' in TT and \|\|S_*nu'-nu\|\| < d; by (a), applied to the solution nu', there are nu'' in TT_a and a motion S' of size d with \|\|S'_*nu''-nu'\|\| < d. Then \|\|(S o S')_*nu''-nu\|\| < 2d, and S o S' is a motion of size d+d(1+d) <= 3d.

*What (a) is worth.* (a) is part (B) of the sheet in the words of Theorem 1; it is not a new approximation theorem. New is (c), and its proof is short and complete. (c) rests on (E)(b) of the sheet, which I used as given.

**Verdict: Theorem 6 (a), (b), (c): VALID** (F1, F2 are cosmetic).

## 1. Section 5 (Theorem 2(e), Corollary 5), line by line

Setting: a finite graph E, a positive solution nu_1 that fills E, dim V(E) >= 2; T, D, O, H, Psi, tau of Section 4 for nu_1.

| Step | What I checked | Result |
|---|---|---|
| Choice of r, group R | R_r is finite for r not constant: r^ is a power series in e^{-W/m}, and \|R_r\| <= ord_oo(r-r(oo)) <= deg r <= k-1. If R_r differed from R for every non-constant r in RR, then RR would be the union of the finitely many proper subspaces {r : G in R_r}, \|G\| <= k-1, G not in R; a real vector space is no such union. | ok |
| Step 1, (5.1) | Chart (2): s <-> H+iv, omega = conj w; its mirror -w on the other side is W = W(s')+w. So r^(H+i theta-iv+w) = conj r^(H+iv+conj w). r may have poles on E (even zeros of Q_1); (5.1) is an identity of meromorphic functions, so this is harmless. Two numbers theta, theta' give r^(W+i(theta-theta')) = r^(W) for all r in RR. | ok |
| Step 2 | sin(qv/m) is well defined on R/2 pi m Z because q is an integer, and changes its sign under v -> theta-v, q theta/m in 2 pi Z. The part of the walk between the two passages of a point is mapped into itself by tau (the tree is plane). So cos(qv/m) = cos(qv'/m), v' = +-v mod R. | ok |
| Step 3 | If H(v+t) > H(v) on an interval, replace t by -t; so the case in the text is general. r* is meromorphic in {v in I, u > H'}, real on u = H_0 (values of r on E) and on u = H'; two reflections give the period 2(H''-H_0) > 0, so r* = r(oo). | ok |
| Step 4 | Correct for two-sided points. **Slits with only one side are not covered**, see F3. | fix F3 |
| Step 5 | The two sets of limits agree as multisets: v -> v' is a bijection of the symbols (v,-), v in v_0+R, onto the (v',+), v' in v_0'+R. On E the map t -> theta_t-v_0-t is injective because tau is. e_j is bounded near the finitely many exceptional points: G_t(z) stays in {U <= const}. e_j is invariant under b -> b e^{2 pi i/q} and O(\|b\|^j), so constant for j < q. (5.2) follows by inserting X = z. E = p^{-1}(p(E)) first for all but finitely many x in E, then for all x by continuity of the roots. | ok |
| Step 6 | v_0' = -v_0: both limits are conj p(z_0). v_0' = v_0, 2v_0 not in R: the symbols (.,+) of v_0+R are used up, so those of -v_0+R are identified among themselves, and P^ has equal limits at (-v_0)+-. D^-alpha p is a polynomial of degree < q in b^q-invariant form, so constant. Fixed points of an anti-holomorphic affine map: a point, a line or nothing; here infinitely many. | ok |
| Step 7 | M = (1/q) p_*U is subharmonic and continuous, M o p = U, nu_0(C) = m/q, nu_1 = p^*nu_0; nu_0 is absolutely continuous because p is locally bi-Lipschitz off finitely many points of E. r_1 = r_0 o p with r_0 = (1/q) trace of r_1. Signs of rho_0 on R rechecked: i(-1)^j from the right. K-1 sign changes in K-1 disjoint closed gaps, deg Q_0 <= K-1: one simple zero in each. | ok |
| Corollary 5 | (b) is the contrapositive of (e). (a) p^{-1}([alpha_i,beta_i]) is one component of E, an arc; so B_i is a disc, chi(B_i) = 1 = q-(q-1)-c_i, c_i = 0 for i = 1, 2, the q-1 critical points lie in two disjoint sets, q = 1. | ok |

**F3 (to be fixed, one paragraph; the argument is the one of Section 7(ii)).** Step 4 assumes H(v_0+-y) < u_0 for small y > 0 *with both signs*, but Step 5 uses its claim at all points of D, also at a vertical edge at a jump of H, where only (v_0,-) exists. Add to Step 4: "Let H(v_0-y) < u_0 < H(v_0+y) for small y > 0 (the other case is the mirror image). By Step 3 the same holds at all v in v_0+R. So no symbol (v',+) with v' in v_0+R exists at the level u_0, and by Step 2 every (v,-), v in v_0+R, is identified with some (v',+), v' in -v_0+R. So the claim holds with v' = -v mod R, and 2v_0 is not in R." In Step 6 this is the case v_0' = -v_0 mod R. Nothing else changes.

*Example that this case occurs:* T is the path with the edges horizontal, vertical, horizontal (two intervals of R with different levels, the zero l_1 of Q at an end point of the upper one). The walk gives H = 0, then a jump up at v = l, H = L on an interval, and a jump down at v = -l; at the levels 0 < u < L only the symbols (l,-) and (-l,+) exist, and they are identified. Here dim V(E) = 2, so this nu_1 is admitted in Section 5.

**Verdict: Theorem 2(e): VALID WITH FIXES (F3). Corollary 5: VALID.**

## 2. Section 7 (Theorem 7, Corollary 8, Proposition 9), line by line

### 2.1 Lemma 7.1, Lemma 7.2, the comb, the group R

| Step | What I checked | Result |
|---|---|---|
| L7.1, N is analytic | z'(t)/(z(t)-z(s)) = 1/(t-s)+A(t,s), A analytic near the compact parameter square (z is injective, z' not 0), so Im(...) = Im A is bounded and extends holomorphically in t, uniformly in s. Hence \|x-y\| > eps may be let to 0 absolutely: N(x) = Im(tau C(nu)(x)) wherever C(nu)(x) exists. {N = 0} n G_j is closed with nu-measure nu(G_j) > 0; no atoms, so it is infinite; N = 0 on the longer arc. The end points of G_j are inner points of the longer arc: no end point problem. | ok |
| L7.1(a) | d_n log\|x-y\| = -Im(tau/(x-y)), n = i tau. So d_nH_0 = -N = 0 on G_j, and H_0-H_0 o S_j has zero Cauchy data. | ok |
| L7.1(b) | By Lemma 2(ii) tau F_+- = tau C(nu) -+ pi i g a.e.; for g > 0 C(nu) = 0, for g = 0 Im(tau C(nu)) = N = 0. F_+- is not 0 a.e. by Lusin-Privalov, W_0 = C\E is connected. | ok |
| L7.1(c) | The boundary value of the integral part is +-pi nu(phi(w) > X), continuous because nu has no atoms; H_1 is constant on the arc. | ok |
| L7.2(a) | The limit set Y is a continuum in E u Z. The branch of V near I may change by a period of V from one passage to the next one (cosmetic, F5); the oscillation of V on I^+- is still 0, nu(I) = 0, and then the flow is regular at all but discretely many points of I. For infinite descending paths a zero y of F in W_0 is no limit point: near y a path that comes close goes below the level U(y). | ok |
| L7.2(b), the claim | With B on the right V is constant on paths and non-decreasing on both sides of E; the total change over all boundary curves is -int_{dB} d_nU ds = 0. So V is constant on every boundary curve. If V is not constant, {V = M-s} is compact in B for all but finitely many small s, and for a regular value int d_nV < 0 on it, but int d_nV = +-int dU = 0. | ok |
| L7.2(b), the count | Edges: 2s+l+mu; vertices n+s+mu; a cycle of the contracted graph gives a Jordan curve in E u paths, whose inside contains a bounded component. So s+l <= n-1. Zeros of higher order have at least 2 descending lines, so multiplicity is harmless. | ok |
| Comb | H upper semicontinuous since lines depend continuously on the initial point; O u {oo} is star-shaped, so W_1 is a disc and E u D is connected. E u D is a finite union of arcs, so Caratheodory applies. V^ is monotone of degree 1, dV^ = pi nu on each side of E. | ok |
| (7.1), (7.2) | S_j maps Psi(u+iv) near x in e_a to the point with the same U and with V = theta_a-v; this point is not on D, because x is no end point of a line of D. Points of C\(E u D) are determined by (U,V mod 2 pi m). The identity goes up along the two half-lines because r^ is holomorphic in O. | ok |
| R finite, theta_a in R | as in Section 5, Step 1. | ok |
| (7.3) | r^2 real on a piece, so on the whole half-line (r^ is holomorphic in O: all poles of r are in Z, which lies on D). Then r^(W+2iv_0)^2 = r^(W)^2; the sign is + since r^(oo) = nu'(C)/m > 0. The piece may depend on nu'. | ok |
| (7.4) | Step 2 of Section 5 with dV^ in place of dv. | ok |

### 2.2 Lemma 7.3, Lemma 7.4

| Step | What I checked | Result |
|---|---|---|
| L7.3 | The image of dv is 2 pi nu_1, so a ds-null set of bad x is a dv-null set of v. q(z-x) with z-x = i tau s e^{i alpha} is pi g s e^{i alpha}: the direction is right. Rouche: the image of the cone contains the truncated sector; its points lie in O because the cone does not meet D. (h, v'), h > H(v)+\|v'-v\|tan e, is in the sector, so (T). r = F'/F_1 tends to a quotient of (real or imaginary, not 0) by (imaginary, not 0), so r^2 has a finite real limit, not 0. | ok |
| L7.4(a)(1) | H(v)+iv, v in A, is an inner point of O_t; r_t has there a finite real limit, so no pole. {Im r_t = 0}: r_t is not constant on the connected set O_t, so this is a countable union of arcs; each segment v = const has one point of the graph of H over A at most, so only countably many v are lost. At density points (T) from the right gives a' <= 0, from the left a' >= 0. a' is analytic and 0 on a set of positive length, so a is constant. *Only sets of positive measure are used, no interior points.* | ok |
| L7.4(a)(2) | {v = v_1, H(v_1+t) < u < b(v_1)} is symmetric about H_0 and lies in O_t. The limit at the lower end is finite and real by L7.3 at v_1+t. (T) at v_0+t has now the opposite sign for b, which gives b' = 0 again. | ok |
| L7.4(a)(3) | r_t(W) = conj r_t(X), X = 2H_0-conj W, and X also lies in (H',H''); so r_t(W) = r_t(W+2(H''-H_0)) near a segment, then for all u > H'; u -> oo. The contradiction is with nu_2. | ok |
| "Also H(-v) = H(v)" | for a.e. v: v and theta_a-v end at the same x, and U o S_j = U. | ok |
| L7.4(b), B_0 | B_0+R = B_0 = -B_0, so the one-sided inequality for all v_0 off B_0 gives equality. | ok |
| L7.4(b), approach | H(v) < u' near v_0 (upper semicontinuity), H(v+t) = H(v) a.e.; v_n exist. The half-strip {\|v-v_0\| < d, u > u'} is in O, so RR is defined there, and the constant in U'+iV' = RR+const is the same for all n (F6). V^(z_n(u)) = v_n+t -> w_0, u+iw_0 not in O, so all limit points lie in l. | ok |
| L7.4(b), critical points in the gap | "At most one critical point": right, but the reason in the text covers only two maxima. Inflection points and higher order: see F4. | cosmetic |
| L7.4(b), Case 1 | r^2 has non-tangential real limits at a.e. point of the gap even if nu' has mass there: this is the reason for the square. | ok |
| L7.4(b), Case 2 | If not all z_n(u), u in [u_1,u_2], were uniformly close to {a',b'}, a subsequence would give an inner point y of the gap, not c, with U(y) in [u_1,u_2]: Case 1. By connectedness one end point is chosen for each n. V' is continuous at this end point from this side, because nu' charges the arc and has no atoms. U may be discontinuous there; this is allowed for and not used. | ok |

### 2.3 End of the proof of Theorem 7, Corollary 8, Proposition 9

| Step | What I checked | Result |
|---|---|---|
| (i) | Fatou: G_t is defined and bounded in a half-disc at x^+, since H(v+t) = H(v) for all v near v_0 (B_1 is finite). G_t(z) tends to l_t: if u_k+i(v_k+t) had a limit in O, then u_oo > H(v_0+t) = H(v_0) and z_k would not leave compact sets; *this uses Lemma 7.4(b) at the single angle v_0, not only a.e.* The limits at x^- are S_{j'}(y_t) = y_t; t -> s(t) is injective. Points x in the infinitely many gaps with angle off B_1 are covered. | ok |
| (ii) | For v_0-d < v < v_0 off finitely many levels the half-strip is in O, also at all v_0+t and mirrored at -v_0+t; one-sided slits are included here. The boundary piece {v = v_1^-} is mapped into (V^)^{-1}(v_1), which consists of finitely many sides of D and of gaps; critical points in these gaps are finitely many (F4). Both cases of the claim at once give f_+(w) = conj f_-(conj w): with D by continuation, with a gap because the continued f_- is real a.e. on the segment. | ok |
| (iii) | e_j is bounded near E, so (H1)-(H3) are trivial and Lemma 2(iv) is only needed for bounded functions (Morera). | ok |
| (iv) | conj p(x) is the limit of D^ at every x in every e_a, by S_j. Continuity across Y: as in Section 5, Step 6. | ok |
| (v) | M' = (1/q)(potential of the image measure p_*nu')+const, so nu_0 = (1/q)p_*nu' >= 0 at once. C minus p^{-1}(p(E)) is connected; p^{-1}(R) has area 0. nu' = p^*nu_0; bad points x form a nu'-null set, so for nu_0-a.e. t no point of p^{-1}(t) is bad. | ok |
| Theorem 7, n = 1 | One arc: s+l <= 0, so D is empty, and z -> Psi(conj Phi(z)) extends to an anti-conformal map of C that fixes E: an analytic arc that carries a positive solution is a segment. Agrees with the sheet, item (4). | ok |
| Corollary 8(a) | p^*(arcsine measure of I'), I' in I closed, is carried by p^{-1}(I') in E; different I' give different supports. | ok |
| Corollary 8(b) | Theorem 7 is applied to the union E' of the charged arcs only. nu_1(C minus E') = 0 gives p^{-1}(t) in E' for nu_0-a.e. t, a set of positive length. p is real-analytic and not constant on each closed arc, so the number of points of p^{-1}(t) in E' is constant on the finitely many intervals between critical values and values at end points. It equals q on a whole interval. | ok |
| Proposition 9 | (a) L7.1. (b) L7.1(a) uses only N = 0; (7.2) for r = Cc nu'/Cc nu_1; a power series in e^{-W/m} with an infinite group of periods is constant. | ok |

### 2.4 Fixes for Section 7 (all cosmetic; complete text)

**F4 (critical points in a gap; used in Lemma 7.4(b), in (ii), and in the supplement S4(1), (5)).** "Let c be a critical point of U in an open gap of nu_1 at which no line of D ends. By U o S_j = U there is a conformal coordinate zeta at c, real on the gap, with U-U(c) = sigma Re zeta^kappa, kappa >= 2, sigma = +-1. If (kappa,sigma) is not (2,-1), then U decreases along the ray arg zeta = pi/kappa (sigma = 1) or arg zeta = 2 pi/kappa (sigma = -1, kappa >= 3). This ray is in the open upper half-plane, so it is a line of W_0 with the upper end c, and it belongs to D: excluded. So kappa = 2, sigma = -1: c is a strict maximum of U along the gap, and exactly two lines go down from c, both in the gap. Between two such points there would be a minimum. So there is at most one." The text gives this argument only for two maxima.

**F5 (Lemma 7.2(a)).** "Near I let V be the single-valued branch on the one-sided neighbourhood. On the k-th passage it is a constant v_k (the v_k may differ by periods of V). The passages converge uniformly to I^+-, and V is continuous up to I^+-; so sup_I \|V-v_k\| -> 0, and V is constant on I^+-."

**F6 (Lemma 7.4(b)).** "For small d the half-strip S = {\|v-v_0\| < d, u > u'} lies in O and is simply connected; r^ is holomorphic in O, because the poles of r are points of Z, and Z is in D. For large u (U'+iV')(Psi(W+it)) = RR(W)+const on S, with one constant; by continuation down the half-lines v = v_n this holds at z_n(u) with the same constant for all n." (For w_0 = -v_0+t with conj RR(W) in place of RR(W).)

**F7 (wording, last paragraph of Section 7, item (2)).** "If the support has finitely many gaps, it is found by Theorem 2, applied to subarcs" is not a finite test: the number and the end points of the subarcs are unknown. Say: "for every given number of gaps it is a solution of finitely many equations for the end points". 

**Verdict: Theorem 7: VALID (F4-F6 are cosmetic). Corollary 8: VALID. Proposition 9: VALID.**

## 3. Supplement (Theorem 10, Lemma S1, Corollary 11), line by line

Version: md5 04b4a975becdf4f28e99907fdb1d1344 (complete version of 01:12 PT; unchanged when I finished). [C] = constructor.md.

### 3.1 Lemma S1 (condition (H2) and the density)

| Step | What I checked | Result |
|---|---|---|
| v = Im G continuous, monotone | The segments {v = v_1} are crosscuts of N. If the cluster set of v at x in (-1,1) contained an interval, all these crosscuts would end at x, and the part of the lower boundary over the interval would have harmonic measure 0; it is not polar. | ok |
| (1), the set A | S_k(v) = sup over \|v'-v\| < 1/k of h(v')-\|v'-v\| is lower semicontinuous, h upper semicontinuous, so {S_k <= h} is Borel; v(B) is analytic, so measurable. A compact, \|A\| > 0. | ok |
| (1), comparison domain | h <= h_1 on I since \|v-v'\| <= diam A < 1/k; h_1 = h on A; N_1 is a Jordan domain in N with rectifiable boundary; F. and M. Riesz gives c > 0. G_1(rs) -> h(v)+iv is a boundary point of N, not on the top or on the sides; so f(rs) -> the one point of v^{-1}(v), which is in B. omega(f(.),B_2,D+) has radial limit 1 there; the mean value gives >= c for every open B_2 containing A'. So \|A'\| > 0. | ok |
| (2) | Im(G - int log(z-s)dmu) is constant on (-1,1); so G' = Cauchy integral of g + a function that is real on (-1,1), limits T-pi i g a.e. mu(v^{-1}(null set)) = 0, so (H2) holds at v(x) for a.e. x with g(x) > 0. Angular limit P by boundedness of G' in cones; P = h(v_0)+iv_0 by Lehto-Virtanen for the normal function G along {v = v_0}. *This step is needed: the curve may be tangential.* | ok |
| (3) | iq = pi g+iT. The union of the two sectors has the opening pi+\|b\|-2e > pi. The direction b/2 lies in the image of the cone, \|b/2-b\| < pi/4, and G is injective, so Y <= 2s/\|q\| there; the comparison function gives Y >= c s^{pi/alpha}, pi/alpha < 1. | ok |

**Lemma S1: VALID.** It is a second proof of the converse in the sheet's (C)(b), for one-sided neighbourhoods.

### 3.2 Theorem 10(a): from the tree to the solution

| Step | What I checked | Result |
|---|---|---|
| Leaves, m > 0 | By (T1), (T2) every leaf is a tip, so there is a folded edge. | ok |
| O and its prime ends | Runs go up, then down (T1); they begin and end at limsup H from the left and right (H1); over a tip there is one prime end. For u > limsup_{v -> v_i-}H(v) the points (u,v_i-) are accessible, below not. So L is the walk; pairs do not cross; X is a sphere (finitely many pairs of boundary arcs of a disc are glued, with reversed orientation). | ok |
| Chart on a folded edge | f on N, conj f o (reflection) on N*; changes of charts are real on the interval, so conformal by reflection. No property of H_e beyond semicontinuity is used. Slits inside e are allowed: then a piece of the interval is a gap. | ok |
| Angles | Give a folded edge the weight pi/2, an up-edge 0, a down-edge pi; the corner is the sum of the weights of its two edges. So one side of e_1 u e_2 has the angle pi(1+2d), d = number of the down-edges there. Up-edges do not count, and (S) rightly does not mention them. | ok |
| Vertex with two folded edges | N+, N- are sectors of equal angle with the same two sides; the reflection takes e_1 to e_1 and e_2 to e_2 and agrees with both gluings. Without (S) there is no such reflection. | ok |
| Vertex with one folded edge, tips | f o j = -conj f, f^2 is a chart, e is a segment that ends at 0. Works also for the level -oo. So E is analytic up to and beyond its end points. | ok |
| The measure, no atoms at vertices | flux through small circles = total change of the developed V~ on N+-, which tends to 0 because V~ is continuous at the prime end x. | ok |
| Solution | Lemma S1 on one side, the mirror image on the other side: opposite limits of Cc nu a.e. where g > 0; Lemma 2(ii) of [C]. | ok |
| Uniqueness in (a) | **False as stated**: the listed properties do not contain the levels of the vertices, nor the orientation. See G1. | fix G1 |

### 3.3 Theorem 10(b) and Corollary 11

| Step | What I checked | Result |
|---|---|---|
| Use of [C], Section 7 | Only Lemmas 7.1, 7.2, (7.1) and the part (T) of Lemma 7.3 for one solution; none of them needs a second solution. The arcs of E have end points in K = supp nu, so nu charges each arc. | ok |
| Gaps | K has no isolated point, so two closed gaps are disjoint, no gap ends at an end point of an arc, and removing gaps leaves no arc that is a point. | ok |
| S4(1), a good E | In C minus E_0 no line ends at a non-critical point of a gap (there the only line is the gap itself). So the lines of the new domain are the old ones and the pieces of the removed gaps, D(E) = D(E_0) u (removed gaps). Critical points of a removed gap: those that are no strict maxima along the gap are upper ends of lines of D(E_0), so finitely many, and the maxima alternate with minima. | ok |
| S4(2), H_e on the two passages | Needed for every t, not only a.e.; see G2. | fix G2 |
| S4(2), levels, (H1) | Two consecutive vertical edges are neighbouring parts of one run, so U has one limit at x along both. If g is next to e, V leaves v_i at once on e, so the run ends at the level limsup H_e. On a side without vertical edges the run is missing, so the limsups of the two folded edges agree. Going around x gives one level. | ok |
| S4(2), (T1)-(T3), (S) | A point of Z(E) has at least two lines downwards, all in D(E). S_j maps the lines with the upper end x in E on one side to those on the other side; for up-edges this may fail (one may go to oo), and (S) does not claim it. | ok |
| S4(3), (T4) | In the path only two down-edges can meet ((T1), (T3)). At x_1 the angle is pi or 3pi and P is the bisector, so it is fixed pointwise by the reflection at e_1: e_1 u P is analytic at x_1; at c (angle 4pi) the two lines are opposite. x_1, x_2 are ends of different arcs, because E u D(E) is a tree. The new set is good and has one arc less. | ok |
| S4(5), first step | Right; shorter with F4: g and g' are gaps of good sets, so from a common critical point c exactly two lines go down, and both are in g and in g'; so g = g'. The case "c is no maximum" cannot occur. | ok |
| S4(5), second step | K accumulates at a' from the side opposite to g, so the arcs of E and E' through a' have infinitely many common points near a' and are parts of one analytic arc there. | ok |
| S4(5), third step | The conclusion "q is in D(E)" needs both ends of q in E u Z(E); one sentence is missing, see G3. | fix G3 |
| Corollary 11, tree | (T1)-(T4), (S) hold (y_1, y_2 have degree 3, no down-edges at y_i). H_e is upper semicontinuous, (H2) by Borel-Cantelli. Every t_k is a gap, K is perfect and nowhere dense in E, \|K\| > 0. | ok |
| Corollary 11, angles | theta_1 = 2b_1, theta_2 = 4b_1+2a_1, theta_3 = 4l_1+2b_2, theta_4 = 4l_1+4b_2+2a_2 recomputed. (theta_2-theta_1)/(2 pi m) = l_1/(l_1+l_2) is irrational. | ok |
| Corollary 11, no segment, no p^{-1}(I) | conj Psi(W) = Psi(conj W+i theta) goes up along the half-lines, so two reflections in one line give theta_1 = theta_2. One analytic arc that carries a positive solution is a segment: rechecked, see 2.3. | ok |

## 4. Issues (fatal / to be fixed / cosmetic) with the complete text of each fix

**No fatal issue was found.** List: F1, F2 (Section 6, cosmetic), **F3 (Section 5, to be fixed)**, F4-F7 (Section 7, cosmetic): text above. For the supplement:

**G1 (to be fixed; the statement of Theorem 10(a) and one step of its proof).** *Uniqueness is false as stated.* Let T, T~ be the tree of Corollary 11 with H_e = -1 on all four folded edges, and u(c) = 0 for T, u(c) = 1 for T~. The properties listed in (a) do not mention u(c); so nu_{T~} has all the properties listed for T, but by (b) it is no image of nu_T under a map z -> az+b. In the same way the image of nu_T under z -> conj z has all listed properties, because (a) does not ask that the homeomorphism respects the orientation.
*New text of (a), from "with a homeomorphism":* "with a homeomorphism of T onto a closed set E u D in C, compatible with the orientation of the plane, such that E, ... [as before] ...; and with a constant u_0 such that U tends to u(x)+u_0 along every vertical edge that ends at x, for every vertex x that is not a tip, and such that the line of steepest descent of U from oo that ends on e, on either side, at the distance t ends at the level H_e(t)+u_0, for all 0 < t < l_e."
*Insert in S3, last paragraph:* "Let nu', E', D' have these properties. The vertical edges are complete lines of C minus E'. A vertex off E' has at least two down-edges, so it is a critical point; hence D' is contained in D(E'). The leaves of the finite tree E' u D(E') are in E', because at least two lines of D(E') go down from every point of Z(E'). E' u D' is connected and contains E', and a connected part of a finite tree that contains all leaves is the whole tree. So D' = D(E'), and the lines from oo fill C minus (E' u D'). Because of the orientation the walk around E' u D' is the walk around T, and because of the levels the function H of nu' is that of T plus u_0 at every angle, also at the angles v_i." The construction in S3 gives a measure with the stronger properties, and S4(4) uses exactly them; so (b) is not touched.

**G2 (one sentence, S4(2)).** The functions of the two passages must agree for *every* t. "Let v be in an open passage of e = e_a. By (6.1) l = (V^)^{-1}(v) is a compact part of one side of the open arc e. Near l S_j maps Psi(u+iv') to Psi(u+i(theta_a-v')). As u decreases to H(v), Psi(u+iv) tends to l; so (u,theta_a-v) is in O for all u > H(v) close to H(v), and H(theta_a-v) <= H(v). By symmetry there is equality."

**G3 (S4(5), third step).** After "q does not meet E" insert: "[If q met E in p, then p would be in a gap g_1 of E, since q is in C minus K; p is no critical point, so q would run in g_1, and its end on the closure of g would be on the closures of g_1 and g; so g_1 = g and q in g, which is excluded.] Since E' is good, no end of q is on a closed gap of E'. So an end of q that is in E' is in K, hence in E; an end in Z(E') is a critical point, so it is in E or in Z(E). So q is a complete line of C minus E with both ends in E u Z(E), and it belongs to D(E)."

**G4 (cosmetic, wording).** (i) After Theorem 10: the solutions of [C], Theorem 4, on arcs without corners are the trees whose H_e are constant *off finitely many points, on finitely many intervals*; with constant H_e one gets only those without gaps of the kind (T4). (ii) S6, remark 1: "that belong to positive solutions" should read "that belong to positive solutions on finitely many disjoint real-analytic arcs"; without (S) there are further solutions, as the next sentence of the text says.

**G5 (credit).** See Section 6.

*Numerics.* I ran the scripts preimages.py and four_arcs.py of the constructor again; the quoted kernel dimensions (2, 1, 2 and 2, 1, 1, 2) are reproduced. In the four-arc case all angles are rational and the heights are different: the kernel has dimension 1, as Theorem 2(e) and Lemma 7.4 require. The verdicts do not depend on numerics.

## 5. The points that decide the validity, with my own derivation

**P1. Why H is R-periodic a.e. (Lemma 7.4(a)).** Let s = (r^)^2 for r = Cc nu_2/Cc nu_1, not constant, and s_t(W) = s(W+it) on O_t = {u > H(v+t)}, t in R. For large u s_t = s; so s_t = s near {v} x (max(H(v),H(v+t)),oo) for every v. If the claim fails, H(v+t) < H(v) on a set A of positive measure (or with -t). For a.e. v in A s(u+iv) has a finite real limit as u -> H(v), and H(v)+iv is an inner point of O_t; so s_t is real there. The set {Im s_t = 0} is one-dimensional, so H agrees on some A_1 in A, \|A_1\| > 0, with a real-analytic function a. The condition (T) is one-sided: at a density point it gives a' <= 0 from the right and a' >= 0 from the left. So a = H_0 is constant, and s_t is real on a horizontal segment at the level H_0. Reflection in it carries the real limit at the lower end H(v+t) to the point 2H_0-H(v+t) > H_0 in O_t; the same argument gives a second real segment at the level H'' > H_0. Two reflections in horizontal lines are a translation by 2(H''-H_0) upwards; s_t has this period on a half-line and a limit at oo, so it is constant. Order of the choices: nu_2, t, A, A_1, A_2, v_1; no constants. *A may be a nowhere dense set; intervals enter only through the analytic functions a and b~.*

**P2. Why one needs every angle, and why it is true (Lemma 7.4(b)).** The slits of O over a null set of angles can have positive capacity in the plane, so P1 alone does not allow to continue e_j across them. Let H(v_0) < u' < u'' < H(w_0), w_0 = v_0+t. By P1 there are v_n -> v_0 with {v_n+t} x [u',u''] in O. The curves z_n(u) = Psi(u+i(v_n+t)) run into l = (V^)^{-1}(w_0), one point or one side of a gap. For every nu' in SS r(z_n(u)) = r^(u+iv_n) -> r^(u+iv_0) uniformly. Either z_n(u) tends, for u in some interval, to a non-critical piece of the gap; there r^2 is real a.e. Or z_n(u) tends to one point x for all u in an interval; then for u_1 < u_2 in it Im int_{u_1}^{u_2} r^(u+iv_n) du = V'(z_n(u_2))-V'(z_n(u_1)) -> 0, because V', the conjugate of the potential of nu', is continuous at x from this side (nu' has no atom at x and charges the arc). So r^ is real on this piece of the line v_0. In both cases (r^)^2 is real on {v = v_0} for all nu' in SS, so 2v_0 is in R: a finite set of exceptions.

**P3. Gluing across E.** For a.e. x in E with angle v_0 off B_1 the q branches G_t(z), z -> x^+, tend to points y_t of E. If S is the reflection at the arc through x and S' the one through y_t, then S' o G_t = G_s o S near x with s = theta_b-theta_a-t; so the limits at x^- are the same points, permuted. All theta_a are in R; this is where the second solution enters. Hence e_1,...,e_q are entire, and p is a polynomial.

**P4. Circles, a cross-check of Theorem 6(c).** The reflection S_j at a charged arc satisfies S_j(Psi(W)) = Psi(conj W+i theta_a) near the arc. Along the half-lines of O it continues to a neighbourhood of oo and fixes oo. The inversion in a circle takes oo to the centre. So no charged arc lies on a circle, for every solution carried by finitely many disjoint analytic arcs, with any number of gaps. This agrees with the claim in the proof of Theorem 6(c), which has an independent proof.

**P5. The angle rule (S) (Theorem 10).** Let x be a vertex with two folded edges e_1, e_2. Give every edge at x a weight: folded pi/2, down pi, up 0; the corner of O between two consecutive edges is the sum of their weights (six cases checked; up-up would be 0 and is excluded by (T1)). So the angle of the surface on one side of e_1 u e_2 is pi/2+pi/2+2 pi d = pi(1+2d), d the number of the down-edges on this side. The curve e_1 u e_2 is analytic at x if and only if there is an anti-conformal map of one side onto the other side that is the gluing on e_1 and on e_2. In the developed coordinate this map preserves u and the distance to the ends, so it is the reflection between two sectors of the angles pi(1+2d_+) and pi(1+2d_-); it exists if d_+ = d_-. Conversely, for a solution on analytic arcs S_j maps lines with the upper end x to such lines, and all of them are edges, so d_+ = d_-. At a vertex with one folded edge the sector is folded onto itself about its bisector, for every d; no condition. The functions H_e enter only through the equality of the two sides and through (H1), which says that e_1, e_2 and the runs of the walk at x start at the same level.

**P6. Lemma S1(3), why the tangential part vanishes.** If the angular derivative of G at x is q with iq = pi g+iT, T not 0, then N contains near P = G(x) the half-plane sector about the direction arg(iq) (conformality) and the one about the direction 0 (condition (H2)), together a sector of opening alpha > pi. A positive harmonic function that vanishes on the boundary of N is there >= c s^{pi/alpha} at the distance s from P, much more than s. But Im G^{-1} is comparable with s along every direction inside the image of the cone. Contradiction. This is the only place where (H2) is used with its full strength (limsup <= 0); the absolute continuity in (1) needs only limsup < oo.

**P7. Why the set E, and so the tree, is unique.** K = supp nu has no isolated points, so near an end point a' of a gap the carrier E' of any other representation is the continuation of the same analytic arc on the side of K. On the side of the gap g there are only two possibilities: E' contains g, or E' ends at a' and g consists of lines of C minus E'. If g is not in E', then g is a path of one or two lines in the tree of E' between two folded edges, and (T4) for E' forces a further line that ends on the closure of g. This line is seen also in C minus E, so E is not good. Hence "no line ends on the closure of a gap that is in E" together with "every gap on which no line ends is in E" determines E.

## 6. Closing paragraphs (does it answer the question of the sheet; novelty and credit)

**Does it answer the question of the sheet?** The sheet asks for a description of the positive solutions off a line by free data, and names as the first open case: a finite union of disjoint real-analytic arcs, a condition on the arcs that decides whether they carry a non-zero positive solution, together with these solutions. *Answered:* (1) for the solutions that fill the arcs, by Theorem 2 (kernel of one explicit matrix); (2) which measures there are on such unions, by free data, with infinitely many gaps allowed (Theorem 10): this is the analogue of (C)(b) on the sheet for compact supports; (3) how many solutions given arcs can carry: infinitely many exactly if E contains p^{-1}(I), otherwise at most one for each set of charged arcs (Theorem 7, Corollary 8). *Still open:* a test for *given* arcs that contain no p^{-1}(I) when the solution may live on a part with infinitely many gaps and all theta_a-theta_b are rational multiples of 2 pi m (Proposition 9 gives the only candidate in the other case, but these angles are known only after nu is known); arcs that are only C^infinity; solutions that need infinitely many arcs, such as those in (E)(b); atoms. Theorem 6(a) adds nothing to (B) of the sheet; Theorem 6(c) shows that the motions in (B) cannot be omitted.

**Novelty and credit (short search, 30 December 2026).** I found no earlier statement of Theorem 2(e), Theorem 6(c), Theorem 7 or Theorem 10. *Missing in the credit list (G5):* if E is connected and all levels are equal, then nu/nu(C) is the harmonic measure of E from oo, and C(nu) = 0 says that both sides of every edge have equal harmonic measure. With equal edges these are the conformally balanced ("true") trees: Ph. Biane, Shabat polynomials and harmonic measure, Lecture Notes in Math. 1979 (2009), 147-151; C. J. Bishop, True trees are dense, Invent. Math. 197 (2014), 433-452, Lemma 2.5 and Corollary 2.6 (existence and uniqueness up to linear maps, by gluing and removability of analytic edges, as in Theorem 4). For gluing along general laminations see P. Lin and S. Rohde, Conformal welding of dendrites (preprint, 2018). So this special case of Theorem 4 is known in substance; new are free lengths together with different levels, and in Theorem 10 the functions H_e with (H2). For rational (Cc mu)^2 the text already cites Baryshnikov and Shapiro; add Shapiro, Takemura and Tater, Comm. Math. Phys. 311 (2012), Theorems 4 and 5 (at most one positive measure for a given rational function), which the sheet quotes. In Lemma S1(2) one can also cite Pommerenke, Boundary Behaviour of Conformal Maps (1992), Section 2.5, for the step from a limit along a curve to the angular limit.


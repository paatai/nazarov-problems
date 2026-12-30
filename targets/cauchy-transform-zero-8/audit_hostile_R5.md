Curated by Paata Ivanisvili

# Hostile audit, part R5, of n054_C1_audit_version/constructor_1.md (N054): Sections 5.2-5.5, first page, Section 6

Started: 30 Dec 2026 12:02 PST.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 4 (b), 5.2 | **VALID WITH FIXES** (F1: "holomorphic map into S^2"; regularity) |
| Theorem 4 (c), 5.3 | **VALID WITH FIXES** (F2: "a.e. orbit leaves P" had no reason, a small gap, repaired with (N); two more lines) |
| 5.4: folded polygons are solutions, masses, F^2, star of arcs, uniqueness | **VALID** (confirmed on explicit examples, for regular m-gons by an exact computation without Theorem 1) |
| 5.4: every solution with rational square has a surface of this kind, with arbitrary branch | **VALID WITH FIXES** (true; no proof in the text, proof in Step 7, F3) |
| 5.4: "for three arcs ... genus 2" | **WRONG** as worded (triangle: three arcs, genus 1); right for rational F^2 and three disjoint arcs (F4) |
| 5.5 (real measures) | **VALID WITH FIXES** (F5: the foldings preserve the LEVELS: proof missing, supplied) |
| First page | **VALID WITH FIXES**, three statements **WRONG** as worded: "finitely many polygons give all solutions with rational F^2" (F9), "three arcs correspond to ... genus 2" (F9), "What is free. The surface" (F8); (N) is missing in the list (F7) |
| Section 6 | **VALID WITH FIXES** (list of black boxes incomplete; "Theorem 3 independent of Sections 1 to 3" is not exact, F6) |

No gap remains in 5.2-5.5 after the fixes; nothing in Theorems 1-3 depends on them. The statements of (b), (c) are true as they stand, apart from the word "function".

## 1. Log of the audit (appended step by step)

### Step 1. What was read; first observations

Target md5 e88b76388b3f6f3800eb357dadef4e21 (agrees). Read completely: first page, Section 0, 1.1-1.6, Section 2, 3.1-3.12 (for what is used later), 5.1-5.5, Section 6. Sections 3 and 4 are the parts of other readers; I only check how they are quoted.

First points to be settled (each is treated below):
- (b) says "injective holomorphic function"; the values are in S^2, so a pole is possible. Regularity of W^{1,2} maps with f_t = i f_s is used without a word.
- (c): "a.e. orbit leaves P" has no reason in the text.
- 5.4: "For three arcs the surfaces M are the compact translation surfaces of genus 2". A triangle folded at the midpoints is also a solution on three arcs (a star), and there M is a torus. So it must be "three disjoint arcs".
- First page, Tests (i): "finitely many polygons give all solutions with rational F^2" contradicts 5.4, where the branch is arbitrary (for example a sign change on the boundary of a smooth domain).
- First page: "Every item gives a solution (Theorem 1)", but the list of the "three things" does not contain (N), which is a hypothesis of Theorem 1.
- First page: "What is free. The surface, ...": nothing in the text says that a given surface has a branch of finite variation.
- 12:09: step 1 saved

### Step 2. Explicit examples, by hand: regular m-gons folded at the midpoints (square, triangle, pentagon)

Regular polygon P with m sides, centre w_0 -> oo, vertices -> 0. The rotation of P is a Moebius map with the fixed points 0, oo, so the tips can be put at the m-th roots of unity om^k, the arcs are the segments [0,om^k] (reflections), and
   F^2 = z^{m-4}/(z^m-1)   (square: 1/(z^4-1); triangle: 1/(z^4-z); pentagon: z/(z^5-1)).
Poles: the m tips (angle pi); order m-4 at 0 (angle of all vertices together (m-2)pi): simple pole for m = 3, regular for m = 4, simple zero for m = 5; F ~ z^{-2} at oo. This agrees with the rule in 5.4.
*Measure.* On the left side of [0,1] F = -i x^{(m-4)/2}(1-x^m)^{-1/2}; dnu = (i/pi)F dz = (1/pi)x^{(m-4)/2}(1-x^m)^{-1/2}dx. F(om z) = om^{-2}F(z), so nu(om B) = om^{-1}nu(B): the arc k has the mass m_0 om^{-k}, sum 0. With s = side vector (counterclockwise) nu(arc) = (i/2pi)s = -(1/2pi i)s: the rule in 5.4 with the sign "-".
Square: m_0 = (1/pi)int_0^1 dx/(1-x^4)^{1/2} = 1.311028777/pi, side 2.622057554 (lemniscate constant), area 6.87519. Triangle: m_0 = (1/pi)(1/3)B(1/6,1/2) = 2.428650648/pi, side 4.857301.
*Principal value on [0,1]* (exact): sum_k om^{-k}/(x-om^k t) = m t x^{m-2}/(x^m-t^m); with s = t^m, X = x^m
   C(nu)(x) = (m x^{m-2}/pi) pv int_0^1 t^{(m-2)/2}(1-t^m)^{-1/2}(x^m-t^m)^{-1}dt = (x^{m-2}/pi) pv int_0^1 ds/((X-s)(s(1-s))^{1/2}) = 0 for 0 < X < 1 (airfoil equation). By symmetry the same on all arcs.
So the square, the triangle and all regular m-gons are solutions, by a computation that does not use Theorem 1.

### Step 3. Explicit examples, numerically: polygons of arbitrary shape (`folded_polygons.py`)

Triangle v_0v_1v_2: X = C/(Lambda, half-turns), Lambda = <s_1,s_2>, Z = 1/(P(w-v_0)-E), E = P(w_0-v_0) (Weierstrass P), so F^2 = 1/(4z prod_k((E-e_k)z+1)). Quadrilateral: the four half-turns about the midpoints generate the same kind of group (Varignon), Lambda = <2(m_1-m_0),2(m_3-m_0)>, same formula with m_0 in place of v_0.
Tested: square, equilateral triangle, triangle 0, 3, 0.7+1.9i, quadrilaterals 0, 3, 3.4+1.7i, 0.5+2.2i and 0, 3, 1+0.8i, 0.4+2.5i (not convex). In every case: the vertices have one common image; Z(m_j+a) = Z(m_j-a); F^2 is the rational function above (relative error < 1e-14);
the measure nu = image of (i/pi)dw on the half sides satisfies Cc nu = F at 6 interior points (error < 3e-8); on every arc, at three points x, |C_r nu(x)|/|F(x)| tends to 0 linearly in r (r/d(x) = .5, .05, .005, .0005 gives for example 1.7e-1, 1.6e-2, 1.6e-3, 1.6e-4), d(x) = distance to the other arcs and the ends.
- 12:13: steps 2, 3 saved

### Step 4. More examples (`more_examples.py`, `real_example.py`; outputs in `outputs.txt`)

- *Two different sides glued by a half-turn.* The square and the quadrilateral 0, 3, 3.4+1.7i, 0.5+2.2i cut along the diagonal v_0v_2, the sheet of one triangle exchanged (that triangle turned by a half-turn). Then nu' must have the mass (i/2pi)(d+d) on the diagonal arc, the old density on the sides of one triangle and minus the old one on the others.
  Found: total mass 0, Cc nu' = +F in one triangle, -F in the other (error < 1e-8), |C_r nu'|/|F| -> 0 linearly on the diagonal arc and on the other arcs. So the mass formula of 5.4 is right for pairs of different sides, too. This is also the simplest example of a solution with rational square whose branch is not constant on the first polygon.
- *Regular m-gons, m = 3, 4, 5, 7:* (Cc nu)^2 = z^{m-4}/(z^m-1) up to 1e-15 for the measure of Step 2.
- *A real solution with four levels:* F^2 = (z+2.5)(z-2)/((z+5)(z+4)(z+1.5)(z-1)(z-4)(z-5)), cuts [-5,-4], [-2.5,-1.5], [1,2], [4,5]; nu is real, masses -.0985, -.0349, .0319, .1015 (sum 0). U is constant on each interval (.3802, .1874, -.1515, -.3835); eight lines of phi were followed from the positive to the negative intervals, the length L is H_+-H_- up to 1e-5 (.33886, .76376). This agrees with 5.5.

### Step 5. Theorem 4 (b), Section 5.2

| Step | What I checked | Result |
|---|---|---|
| U in Z_1(M) up to a null set | F holomorphic, not 0 identically in U, so F != 0 a.e.; (Z_1,eps) is an isomorphism of M onto {F != 0} x {1,-1} with |F|^2dA ((1.6), 1.3) | correct |
| no jumps over U | D_phi gives 2pi Re nu, D_psi gives 2pi Im nu; at b and iota b the jumps of 1_{M_+} have the same sign; different jump points mod iota have different images (1.3, for ALL points of typical orbits) | correct |
| phi_s is W -> W+s | on a typical orbit in the sheet 1 z(s) is absolutely continuous with z' = 1/F(z), F holomorphic | correct |
| f in W^{1,2}, f_t = i f_s | (E1), (E2) with h = 1 for Z_2 | correct |
| "so it is a holomorphic map" | a W^{1,2} map into S^2 need not be continuous; regularity is needed (as in Lemma 1, Step 2) | to be added (F1) |
| isolated zeros of F | f is injective and holomorphic in a punctured disc, so the point is removable (value in S^2) | correct |
| injective | injective a.e. and open; not constant since Z_{2,phi} != 0 a.e. | correct |
| wording | f may take the value oo in U: "holomorphic map into S^2", not "holomorphic function" | to be fixed (F1) |

*(b) can be sharpened, and then it does not depend on the branch (own remark):* **(b')** f agrees a.e. with an injective holomorphic map into S^2 on every connected open set U on which (Cc nu)^2 agrees a.e. with a holomorphic function q, not identically 0; U may meet supp nu.
Proof. Let U_0 be a disc in U with q != 0 on its closure, h a branch of q^{1/2} there, sig = F/h on U_0, sig = 1 elsewhere, eps' = sig(Z_1)eps. For a.e. orbit, as long as it is over U_0, W = int h dz satisfies dW/ds = eps' in {1,-1}; z(s) is injective on small intervals (1.3 and Lemma 0), so W is monotone and eps' constant. So eps' has new jumps only on the boundary of U_0, of finite variation for almost every radius.
So (M,iota,eps',Z_1) is an item with (N), its solution has the transform h in U_0, and (b) applies to it. Zeros of q are isolated: as before. QED
- 12:17: steps 4, 5 saved

### Step 6. Theorem 4 (c), Section 5.3

| Step | What I checked | Result |
|---|---|---|
| tangents, cones | Gam closed, connected, locally finite length: every y in Gam has H^1(Gam n B(y,d)) >= d for small d, so the measure theoretic tangent is a tangent in the strong sense H^1-a.e. | correct |
| limits q^+- = C(nu)(x) -+ i pi g/tau | for g(x) = 0 it needs the EXISTENCE of C(nu)(x) H^1-a.e. on Gam (Mattila-Melnikov, any finite measure on a rectifiable set) and |nu|(B(x,rho)) = o(rho); [D7] 3.1 quotes it, the present text and Section 6 do not | correct; black box to be named (F6) |
| Lusin-Privalov | L^1 blow-ups give uniform limits in smaller cones; Lipschitz sawtooth domain over a compact subset of positive length | correct |
| G_0 empty | at a jump of 1_{G_0}: q = 0 on one side; if g != 0 both q^+- = -+i pi g/tau != 0; so g = 0 and q^+ = q^- = 0; countably many components | correct |
| f in SBV_loc | bounded, gradient in L^2 off Gam, H^1(Gam) locally finite (Ambrosio-Fusco-Pallara, Prop. 4.4) | correct |
| no jump, g != 0 | Lemma 1 holds at EVERY time of a typical orbit, for Z_1 and Z_2 with the same windows. To pass from "most w" to "most z" one needs that images of small sets are small: |z^r(A)| <= int_A|d_s z^r|^2 <= 2|A|+o(1) by (E2), (1.4) | correct; one line missing (F2) |
| no jump, g = 0: rectangle | 1/q or i/q has an angle >= 45 degrees with the tangent, so the two sides orthogonal to it lie in the cones | correct |
| flux through the lateral sides | F is only in L^1 there. Banach: int dc (flux of the orbits that cross {Im(qz) = c} in P) = int_P|Im(q/F)||F|^2dA = int_P|Im(q conj F)|dA <= |q|int_P|F-q|dA = o(rho^2) | correct for a.e. position (F2) |
| "a.e. orbit leaves P" | NO reason is given. It is true: the flow is conservative because of (N), see F2 | gap, repaired |
| W_j = 1 near x | {u_j <= -L_j/2} covered by discs with sum of radii <= 2^{-j}: Borel-Cantelli for H^1; u upper semicontinuous with u(x) = limit of means, so approximately continuous where finite | correct |
| o(rho) for |grad W_j||F|, |F|^2 1_{W_j>0}, |f'|^2 | for sig in L^1: H^1{limsup sig(B(x,rho))/rho > t} <= (C/t)int over that set, so it is 0 | correct |
| final estimate | |Z_{2,phi}| = |f'|/|F|, ds dv = |F|^2dA in one sheet, Cauchy-Schwarz: o(rho)^{1/2}o(rho)^{1/2} | correct |
| end | f in W^{1,2}_loc, f_y = i f_x: smooth (same regularity as in F1), injective, so Moebius | correct |

Test for consistency (own): (c) must fail to apply where embeddings are not unique. Let P be a square, C a Cantor set of length 0 and positive logarithmic capacity in one side, fold every complementary interval of C and the other three sides at their midpoints. X is simply connected and hyperbolic, so for every full continuum N there is a conformal Z_N : X -> S^2 minus N; all conditions of Theorem 1 hold with eps = 1 on P (finite area, jumps of total length = perimeter). F = 0 on N.
If supp nu_N were contained in a set Gam as in (c), the argument "G_0 is empty" would give F != 0 a.e.; so the arcs must have infinite total length near N. No contradiction, and the hypothesis of (c) is really used. (This example also shows that the embedding is free for total mass 0; the text gives no example of this.)
- 12:17: step 6 saved

### Step 7. Section 5.4, sentence by sentence

| Sentence | Result |
|---|---|
| gluing by w -> +-w+c, result a sphere, eps = 1 on the polygons, Z conformal, oo not on a side: an item, so a solution | VALID. M = two copies, finite area, so (N) with A_k = M; (S) is the remark in Definition 1 (a.e. orbit segment has a flat strip without singular points around it); there must be a side glued by a half-turn, because sum(k_i-2) = -4 forces odd points; oo inside a polygon is harmless: F ~ c/z^2 |
| nu lives on the sides glued by half-turns, mass +-(1/2 pi i)(sum of the two vectors) | VALID; the sign is always "-" if all sides are run through counterclockwise: dnu = (i/pi)F dz on the left side. Then nu(C) = 0 is visible (pairs glued by translations cancel). Checked on 7 examples |
| F^2 rational; order k-2 at a point of total angle k pi | VALID (dw^2 = zeta^{k-2}dzeta^2); checked |
| by (c) Z is unique up to Moebius maps | VALID: the union of the images of all sides is connected (its complement consists of discs) and has finite length |
| every closed polygon with all sides folded is a solution on a star of arcs, all vertices become one point | VALID for polygons in the sense of the text (flat discs, also immersed ones); "closed polygon" must not be read as "closed polygonal curve" (a curve like the figure 8 bounds no flat disc) |
| for every solution with rational square M is a surface of this kind, with an arbitrary branch | VALID, but no proof is given. Proof: below and F3 |
| for three arcs the surfaces M are the compact translation surfaces of genus 2 | **WRONG as worded.** Counterexample: the triangle folded at the midpoints is a solution on three arcs, F^2 = 1/(z^4-z), and M is a torus. Right for rational F^2 and three DISJOINT arcs (F4). The star of the pentagon (five arcs) gives genus 2, too |

*Proof for rational squares.* Let q = F^2 a.e. be rational, z_0 a pole of order k >= 2. Near z_0 F = sig h with local branches h of q^{1/2}, sig = +-1; dbar sig = pi nu/h is a measure and sig is real, so sig is in BV with a jump set J, and |nu| = |F|H^1|_J/pi.
If n(r) is the number of points of J on |z-z_0| = r, then int n(r)r^{-k/2}dr <= C|nu|(B) < oo. k odd: n(r) >= 1 for a.e. r, impossible for k >= 3. k >= 4: F is not in L^1_loc. k = 2: n(r) = 0 outside of a set R with int_R dr/r < oo; on the other circles sig is constant, and it changes only finitely often, since between two circles with different signs J meets every ray, which costs |nu| >= c > 0;
so nu(B(z_0,r)) = (1/2 pi i)oint F dz -> +-residue, not 0: an atom. At oo: the mean of |F| on R < |z| < 2R is O(1/R), so q = O(z^{-2}), and the case q ~ c^2/z^2 gives nu(C) = +-c, not 0, in the same way. So q dz^2 has at most simple poles on S^2. The metric |q||dz|^2 is a compact flat metric with cone angles k pi; it has a triangulation by geodesic triangles with the cone points as vertices. These triangles are the polygons, and M = {(z,w) : w^2 = q} by Lemma 9. QED

*Three disjoint arcs.* Let F^2 be rational and let supp nu be the union of three disjoint arcs. (Rationality is an assumption here. That the support is a union of arcs does not give it in the text: g may vanish on a part of positive length without interior points, and nothing is said about F^2 near such points.) At an end point the number of the ends of arcs that carry mass is odd, so the order of q is odd there, and even elsewhere: q = P^2/prod_{j=1}^3(z-a_j)(z-b_j), and nu(C) = 0 gives deg P <= 1. So there are exactly six odd points (one of them is a simple zero if P(a_j) = 0) and M has genus 2.
Conversely, on a compact translation surface of genus 2 the hyperelliptic involution J satisfies J^*omega = -omega, M/J = S^2, and three disjoint arcs of finite length that join the six branch points in pairs give a branch.
- 12:18: step 7 saved

### Step 8. Section 5.5 (real measures)

| Statement | What I checked | Result |
|---|---|---|
| F = 2 dU/dz, lines of phi = gradient lines of U with speed 1 | F dz = dU+i(U_x dy-U_y dx); dz/ds = 1/F = grad U/|grad U|^2 | correct |
| theta = 0 is allowed for phi | the elementary measures e^{i theta_n}nu_n converge to nu in total variation and are generic; for the limit only Re g != 0 is used for the lines of phi (K is chosen with c_0 <= |Re g|; |Im g| >= c_0 is needed only for the lines of psi, which have no ends here) | correct; one line to add (F5) |
| the set Y of 3.7 is a null set | dp_1 = 1_Y Im(F dz), dU = Re(F dz), dp_1 ^ dU = -1_Y|F|^2 dx^dy; W~_j arctan U is in W^{1,2} since F is in L^2 on {W~_j > 0} | correct |
| lines run from g > 0 to g < 0 | U is low near positive charges, grad U points away from them | correct; example with four levels in Step 4 |
| sheet 1 = strips H_- < u < H_+ | along a line dU/ds = 1 and U o Z(.,v) is absolutely continuous (Fuglede) | correct |
| H_- o sig = H_-, H_+ o tau = H_+ | the bracket "two lines start at every point" gives only that sig and tau exist and preserve dv. That the two lines start at the same LEVEL is not proved: U is not continuous in general | true; proof missing, see F5 |
| chains are the orbits of phi | 3.8 | correct |
| nu >= 0: folded comb | belongs to constructor_2.md, not proved here | announcement |

*Proof of the level statement.* Let y_j = W~_j arctan U in W^{1,2}(C) with compact support (precise representative). By Fuglede's theorem, used as in 3.10 for W_j, y_j o Z is absolutely continuous along a.e. orbit of phi. For |nu|-a.e. x W_j(x) > 9/10 for some j (Lemma 2(b)), and W_j o Z is continuous along the orbit, so W~_j = 1 near the time at which the orbit passes x.
Hence U o Z is continuous there. The orbit comes in on the line of one side of x and leaves on the line of the other side; so both lines have the same limit of U at x. QED (The same argument shows that U(Z(phi_s x)) is continuous for all s: it grows in the sheet 1 and falls in the sheet -1 with speed 1.)
- 12:19: step 8 saved

### Step 9. The first page, sentence by sentence

| Sentence | In the text? | Result |
|---|---|---|
| F changes its sign across the set that carries nu | 3.1, 1.6 | yes |
| "every finite system of orbits on M/iota is a plane graph" | Definition 4 says: for ALMOST every choice of points, orbit segments | to be fixed (F10) |
| compact flat surfaces are examples | remark in Definition 1 (clear) | yes |
| "in general singularities may be dense" | no example anywhere in the text | true, example to be added (F10) |
| (2) branch, (3) embedding, nu = jumps transported by Z, transform eps/Z_phi | Definitions 2, 3, Theorem 1 | yes |
| "An item consists of three things ... Every item gives a solution (Theorem 1)" | Theorem 1 needs (N), which is not among the three things (it appears only in the last paragraph) | to be fixed (F7) |
| every solution is given by exactly one item, for all but countably many directions | Theorem 2 (up to isomorphism, nu not 0) | yes |
| every connected planar flat surface has an embedding | Theorem 3 | yes |
| "What is free. The surface, the branch and the embedding (Theorem 4)" | Theorem 4 says nothing about the surface. **Not every planar flat surface with (N) belongs to a solution** (example below). That the embedding is really free for total mass 0 is not shown either | WRONG for the surface as worded; to be fixed (F8) |
| F^2 fixes surface and embedding, all branches occur, the carrier can be changed almost freely | Theorem 4 (a), example in 5.1 | yes |
| two embeddings differ by a map that is conformal off the support; unique up to Moebius maps on closed connected sets of locally finite length | Theorem 4 (b), (c) | yes (where F is not identically 0) |
| "What is not given" | honest; "which surfaces have a branch of finite variation" is missing in the list; "a compact component needs the whole sphere" is true (its image is open and compact), no proof in the text | to be completed (F8) |
| (i) every closed polygon folded at the midpoints is a solution on a star of arcs | 5.4 | yes |
| (i) "finitely many polygons give all solutions with rational F^2" | 5.4 says something else: all SURFACES; the branch is arbitrary. A sign change on the boundary of a smooth domain gives a solution with the same rational square whose carrier is not made of images of straight sides | **WRONG as worded** (F9) |
| (i) three arcs correspond to genus 2 | see Step 7 | **WRONG as worded** (F9) |
| (ii) real measures | 5.5 with F5 | yes |
| (iii) positive measures, (T*) | not in this text (constructor_2.md) | announcement; say so (F9) |
| why no condition refers to nu | Definitions 1-4 | yes |

*Example: a connected planar flat surface with (S), (P), (N) and finite area that has no branch of finite variation (own; not checked by anybody else).* Fold the four sides of a unit square Q at their midpoints. Choose disjoint squares B_j in Q with sides 2^{-j-1}, j >= 1, divide B_j into 4^j cells of side 2^{-2j-1}, make a horizontal cut of length 4a_j = 2^{-2j-3} in the middle of every cell, and fold each of the two sides of each cut at its midpoint.
Around the midpoint p of a side the half circles of radius r < 2a_j are closed curves along which the sheets are exchanged; so every branch jumps on almost every one of them, and its variation near p is at least 2a_j. Sum: 2*4^j points in B_j, so at least 4*4^j a_j = 1/8 for every j: infinite.
(P): finitely many orbit segments meet finitely many cuts a.s., and with finitely many cuts the surface is a sphere. (N): finite area. (S): the flux through the boundaries of the B_j has the finite sum C sum 2^{-j}; so a.e. orbit meets finitely many B_j in bounded times, and by Lebesgue's theorem (for the l^1-valued function n_j(x) = 1 if phi_{(-l,l)}x meets B_j) the neighbours in the r-strip that meet other B_j have the measure o(r).
- 12:20: step 9 saved

### Step 10. Section 6

- *Black boxes of Theorem 4:* incomplete. Missing: existence of C(nu) H^1-a.e. on rectifiable sets for every finite measure (Mattila-Melnikov), used in 5.3; regularity of W^{1,2} maps with f_t = i f_s (Helein), used in 5.2 and at the end of 5.3; Ambrosio-Fusco-Pallara, Prop. 4.4; in 5.4 geodesic triangulations of flat surfaces and the hyperelliptic involution; in 5.5 Fuglede's theorem (F6).
- *"Theorem 3: ... independent of Sections 1 to 3":* not exactly. 4.1, proof of (a), uses (1.2) ("are different, by (1.2)"). 1.2 is self-contained, so this is harmless, but the sentence must be corrected (F6).
- *Points to attack (10)* (points with g = 0): attacked in Step 6; the argument is right.
- *What is not claimed:* correct, but shorter than the list on the first page; the two lists should agree.
- The status sentences (who has read what) are the author's; I cannot check them.
- 12:20: step 10 saved

### Step 11. Fixes, with exact text

**F1 (5.2 and Theorem 4 (b)).** In the theorem: "... that agrees a.e. with an injective holomorphic map into S^2 (it may take the value oo) on every connected open set ...". In 5.2 replace the last sentence by: "So f is a W^{1,2} map into S^2 in R^3 with f_t = f x f_s; hence Lap f = -2 f_s x f_t weakly, and f is smooth (Helein, as in Lemma 1, Step 2), that is, a holomorphic map into S^2.
Z_2 is injective on X up to a null set (1.3; an embedding in S^2 is an embedding in C, because a.e. orbit avoids oo), and f is not constant, since Z_{2,phi} is not 0 a.e.; as f is open, it is injective. Therefore the isolated zeros of F are removable singularities."

**F2 (5.3), three insertions.** (i) After "No jump where g is not 0 ... in measure": "The image under z^r of a set A in U_r has an area <= int_A|d_sz^r|^2 <= 2|A|+o(1) by (E2) and (1.4), and z^r(U_r) covers B(0,N) up to o(1); so 'for most w' becomes 'for most z near x'."
(ii) Instead of "those that cross one of the two sides ... for good positions of these sides": "by Banach's formula the flux of the orbits that cross the line {Im(qz) = c} in P has an integral over c that is at most int_P|Im(q/F)||F|^2dA <= |q|int_P|F-q|dA = o(rho^2); so for good positions of these two sides it is o(rho)".
(iii) Instead of "and a.e. orbit leaves P": "A.e. orbit that enters P through the first side leaves P again. Otherwise there is a set Y of such orbits with a flux c > 0. Let A_k be the sets in (N). As mu(A_k) < oo, a.e. orbit of Y is outside of A_k at arbitrarily large times, and as 1_{A_k} -> 1 a.e., for large k orbits of Y with a flux > c/2 meet A_k in the first unit of time after they have entered P. So each of them has a jump of 1_{A_k} later on, and Var_phi(1_{A_k}) >= c/2 for all large k, in contradiction to (N)."

**F3 (5.4, rational squares).** After "with an arbitrary branch of finite variation" insert the proof in Step 7 ("Proof for rational squares"). Before it write "nu(arc) = -(1/2 pi i) times the sum of the two side vectors, if all polygons are run through counterclockwise" in place of "+-(1/2 pi i)".

**F4 (5.4, last sentence).** Replace by: "Let F^2 be rational and let supp nu be the union of three disjoint arcs. Then F^2 = P^2/prod_{j=1}^3(z-a_j)(z-b_j) with deg P <= 1, there are six points of odd order, and M is a compact translation surface of genus 2; every compact translation surface of genus 2 occurs (the hyperelliptic involution is the half-turn, and three disjoint arcs that join the six branch points in pairs give a branch). The number of arcs of a star is something else: a triangle gives a torus, a pentagon a surface of genus 2."

**F5 (5.5), two insertions.** After "(... generic for them)": "for nu itself only Re g not 0 is used for the lines of phi; the lines of psi have no ends, since Im g = 0". After "(two lines end at every point where g < 0)": "[The levels agree: W~_j arctan U is in W^{1,2}, so by Fuglede's theorem U(Z(phi_s x)) is continuous along a.e. orbit, also at the points of E, where W~_j = 1 for some j; and the orbit comes to a point of E on the line of one side and leaves it on the line of the other side.]"

**F6 (Section 6).** "Theorem 3: Hersch, uniformization; of Sections 1 to 3 only 1.2 is used. Theorem 4: Sections 1 to 3; existence of C(nu) H^1-a.e. on rectifiable sets (Mattila-Melnikov); SBV functions (Ambrosio-Fusco-Pallara, Prop. 4.4); Lusin-Privalov; regularity of weakly holomorphic W^{1,2} maps into S^2 (Helein); in 5.4 geodesic triangulations of compact flat surfaces and the hyperelliptic involution in genus 2; in 5.5 Fuglede's theorem."

**F7 (first page, list).** "An item of the list consists of three things and satisfies one condition: (N) M is exhausted by sets of finite area with small boundary (the surface has no ends)."

**F8 (first page, "What is free").** "*What is free.* The branch and the embedding (Theorem 4), and the surface as far as it has (N) and at least one branch of finite variation; not every connected planar flat surface has one, even if its area is finite." In "What is not given" add: "a test on the surface for the existence of a branch of finite variation". For the embedding add an example, for instance: "Let P be a square and C a Cantor set of length 0 and positive logarithmic capacity in one side that contains the ends of this side. Fold the complementary intervals of C and the other three sides at their midpoints. The surface X is simply connected and hyperbolic, so it has a conformal map onto the complement of every continuum N in S^2 with connected complement; all of them are embeddings, and they give solutions nu_N with nu_N(C) = 0."

**F9 (first page, Tests).** "(i) Polygons: every polygon in the plane (a flat closed disc), with each side folded at its midpoint, is a complex solution on a star of arcs; finitely many polygons give all surfaces and embeddings with rational F^2, and the branch is then arbitrary; the solutions with rational F^2 on three disjoint arcs belong to the translation surfaces of genus 2, and all of these occur (5.4)." In (iii) add "(announced; proof in constructor_2.md, not here)".

**F10 (first page, small).** "such that almost every finite system of orbit segments on M/iota is a plane graph". After "singularities may be dense": "(for example a square with countably many disjoint cuts of finite total length and dense union, both sides of each cut folded at the midpoint)".

**F11 (recommended).** Add (b') of Step 5 to Theorem 4: "f is holomorphic on every connected open set on which F^2 agrees a.e. with a holomorphic function, not identically 0." This is stronger than (b), it does not depend on the branch, and it says in terms of the surface where an embedding is rigid. (Own proof, not checked by anybody else.)

### Step 12. What was not checked

Theorems 1, 2, 3, Theorem 4 (a), Lemma 2 and Section 3 were read and used as stated (other readers); I checked that they are quoted correctly in 5.2-5.5. Not checked: constructor_2.md; the examples of Steps 6 and 9 and (b') are my own and need a second reader before they are used. The numerics test five polygons, one changed branch, regular m-gons and one real solution on the line; they say nothing about infinite surfaces.
- 12:21: steps 11, 12 saved

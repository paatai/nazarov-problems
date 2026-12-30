Curated by Paata Ivanisvili

# N054_4 (finite unions of arcs): hostile audit no. 1, Sections 1–4 and 6

Audited text: `EX/targets/cauchy-transform-zero-4/constructor.md`, md5 4c0c32cb6c5018e3ad6bfb941d04e545; frozen copy `EX/n054_4_audit_version.md` (same md5).
Started 01:10 PT, December 30, 2026. I did not read any other report on this target. (Sections 5 and 7 belong to another auditor; Theorem 2(e) is proved in Section 5, so I do not give a verdict on its proof.)

STATUS: complete, 01:59 PT, December 30, 2026.

## 0. Verdicts

| claim | verdict |
|---|---|
| Lemma 1 (root) | VALID (second proof in 8.1) |
| Lemma 2 (i)-(iv) (class H(E)) | VALID (C1, C9 cosmetic) |
| Theorem 1 (a), (b) (formula on finite unions of C^1 arcs) | VALID |
| Theorem 2 (a), (b), (c), (d), (f), (g) (decision, one arc, two arcs) | VALID (C2 is wording) |
| Theorem 2 (e) (unique, or preimage of intervals) | statement tested, no contradiction; the proof is in Section 5 (other auditor); I read it once and found one missing case, with an easy fix (F4) |
| Proposition 3 (vertices, forests) | VALID (C3: one missing line) |
| Theorem 4 (a), (c), (d), Lemma 4 (bijection with marked plane trees) | VALID |
| Theorem 4 (b), (e) | VALID WITH FIXES: F1 (uniqueness in the sense of the statement), F2 (E determines T in the generic case); both fixes are written out in Section 7 |
| Theorem 6 (a), (b), (c) | VALID, given parts (A), (B), (C), (E) of the sheet |
| Credit | TO BE FIXED: Theorem 4 for connected E is known (F3); Lemma 2(iv) is close to a theorem of Salimov (C10) |

No counterexample to any statement was found. No issue is fatal.

## 1. Section 1 (Lemma 1, Lemma 2, Theorem 1)

| step | what I checked | result |
|---|---|---|
| Setting | arcs are never closed curves; two edges may share both end points (circle = 2 edges, all degrees 2, P* empty, k = 0: no solution fills a circle, correct); cusps at vertices are allowed | ok |
| Lemma 1, paths | Sard gives transversal lines; corners of the polygon must avoid E (generic); regular value + compactness: finitely many crossings | ok |
| Lemma 1, parity | moving a point along an edge from p' to p'' the index of s changes by a sum of signs, one for each strand of s that is crossed; so N_e(s) = ind(p')+ind(p'') mod 2, and the sum over the edges is sum d(p)ind(p) = sum over P* | ok, also for several strands at one point |
| Lemma 1, uniqueness | quotient is +-1, no jump on open edges, C\P connected, value 1 at infinity | ok; also for disconnected C\E |
| Lemma 2(i) | needs one common box for F and G | cosmetic, issue C1 |
| Lemma 2(ii), sign | Plemelj: int g dw/(z-w) = -2 pi i (Cauchy integral); left value C(nu) - pi i g, right value C(nu) + pi i g | ok |
| (H1) | int_B dA/\|z-w\| <= 2(pi\|B\|)^{1/2}; min(2 pi, 2 pi d/\|w-p\|) is an integrable majorant; limit 2 pi\|nu\|({p}) = 0 | ok |
| (H2), (2.1) | dist(z,graph) >= 0.97\|eta\|, \|z-w(x)\| <= 2.25\|eta\|, \|z-w(t)\| >= (3/4)\|x-t\| for \|x-t\| > 4\|eta\|: the comparison with T_* and M holds | ok |
| (H3), cut-offs | {\|w(x)-w(t)\| < eps} has to be compared with {\|x-t\| < eps(1+phi'(x)^2)^{-1/2}} (not with \|x-t\| < eps); the difference lies in a shell of width o(eps), so it is o(1) at Lebesgue points | ok (wording) |
| Lemma 2(iv) | {F^* > t} is open (enlarge \|eta\| a little), so K_t is closed in (-a,a); for l_t < a-a_1 the component of the complement of K_t at \|x\| < a_1 has its ends in K_t, so s_t <= l_t; \|F\| <= t on L_s; s_t' = 0 a.e. on K_t; Green with the orientation left to right and factor 1/(2i) for the upper side; error O(t l_t) -> 0 | ok, this is the heart of the proof and it is correct |
| Lemma 2(iv), vertices | cut-off with gradient C/d, (H1) | ok, no condition on the angles at a vertex |
| Theorem 1(b) | structure theorem: nu << length, so density in L^1(ds); F_- = -F_+; rho is bounded on bounded sets with continuous one-sided values; rho F entire, O(\|z\|^{k-1}); g = (i/pi)F_+ since 1/(-pi i) = i/pi | ok |
| Theorem 1(a) | at vertices of even degree rho is not 0, F bounded; at odd ones \|z-p\|^{-1/2}; jump 2F_+ = -2 pi i g; difference entire and -> 0; principal value at every point of E\P by the two half-circles (tangent exists) | ok |

Orientation: changing the direction of an edge changes dw and rho_+ both by the factor -1. ok.
Principal values at the vertices are not claimed; P is a null set for a measure without atoms. ok.

**Section 1: Lemma 1, Lemma 2, Theorem 1 are VALID** (one cosmetic remark, C1).

## 2. Section 2 (Theorem 2)

| step | what I checked | result |
|---|---|---|
| (a) | Theorem 1 both ways; g = 0 only at zeros of Q, so nu_Q fills E as soon as Q is not 0 | ok |
| (b) | Im((x+iy)h) = x Im h + y Re h; quadratic form = int (Im g)^2 \|rho\| ds, positive semidefinite, so kernel = null set of the form; \|h_j\|^2\|rho\| <= C/\|rho\| is integrable; Im g continuous on E\P | ok |
| (c) | nu real: grad U = conj F, tangential derivative Re(tau F_+-) = Re(-+pi i g) = 0; U continuous (\|g\| <= C\|w-p\|^{-1/2}); \|F\|^2 <= C/\|z-p\| is locally integrable, U continuous, so Green is allowed; int \|F\|^2 = O(R^{-2}) - 2 pi sum H_i nu(E_i) | ok; also right for signed solutions on graphs with cycles |
| (d) | r+2 >= 1, (int F)^2 is single valued near x_0; an edge minus x_0 is connected, so it stays on one ray; at an inner point two different rays, opposite by the tangent (so r is even there) | ok. Wording (C2): where Q has a zero on E an edge is a union of finitely many trajectories and zeros, not one trajectory |
| (f) | V(E) not 0 gives c = nu(E) real; r = -1 at a; the ray {zeta < 0} depends only on a, b; analytic continuation along the arc | ok |
| (g) | (z-z_0)h_0 = g/m gives z_0 = z + (pi g/m) i rho_+/tau; i rho_+/tau does not depend on the orientation; two points z_0, z_0' give (z-z_0)/(z_0'-z_0) real on E | ok; example z^2-i in [-1,1] checked by hand and numerically |
| (e) | proof in Section 5 (other auditor). Statement tested: z^2 in [-1,1] u [2,3] (a cross and 2 segments, 6 edges): dim V = 2; z^2 in [-3,-2] u [0,1] (3 disjoint arcs, the critical value is an end point of E_0): dim V = 2, V = span(1, z^2) = {2Q_0(z^2)} | statement agrees |

Kernels computed with my own program (`n054_4_audit1_code/test_thm2.py`): segment 1; arc of a circle 0; two segments on a line 2; two parallel segments 0; cross 1 (Q = z); fork z^3 in [0,1] 1 (Q = z); straight fork with lengths 1, 0.6, 1 and T-shape with right angles 0 (the edges of an unsymmetric fork must be curved); ellipse with the foci -1, 1 together with [-1,1]: 1, and this solution is signed (masses 2, -1), as Proposition 3 demands.

**Theorem 2 (a), (b), (c), (d), (f), (g): VALID** (C2 is wording).

## 3. Section 3 (Proposition 3)

| step | what I checked | result |
|---|---|---|
| C\E connected | the maximum principle has to be used in the domain D^ = complement of the closure of the unbounded component of C\closure(D), because D may have holes with other components E_j; the boundary of D^ is connected, lies in one E_i, and U is subharmonic in D^ | ok, one line is missing (C3) |
| normal derivative | direction i tau: Re(i tau F_+) = pi g > 0; direction -i tau: Re(-i tau F_-) = pi g > 0 | ok, both sides |
| k >= N | every tree with an edge has 2 leaves, leaves have odd degree | ok (false for signed solutions: ellipse + segment has k = 1, N = 2) |
| parity, angles | between two neighbouring edges U-U(p) = Re of one branch of zeta^{(r+2)/2}, signs alternate, + at both ends, so the number of small sectors is odd; the sum is r+2 | ok, also for d(p) = 1 |
| inner points of a C^1 edge | l = (r+2)/2 is odd, r = 2 ord Q, so ord Q is even | ok; at a corner (degree 2, angles pi/2 and 3 pi/2) Q has a simple zero |

**Proposition 3: VALID** (C3 is one missing line).

## 4. Section 4 (Theorem 4)

### 4.1 From the tree to the solution

| step | what I checked | result |
|---|---|---|
| rules | (T1)+(T2): every leaf is the end of a horizontal edge. Degree 2: only (h,up), (h,down), (down,down) remain | ok |
| comb | walk with T on the left and O on the right (dv > 0 means direction +i, right side u > H): never down-then-up; at v_i the walk goes up, then down; H(v_i) = the maximum, H upper semicontinuous, O open; m > 0 since leaves are horizontal | ok |
| corners | turning angles in the W-plane, O on the right: (h,up) pi/2, (h,h) pi, (up,down) pi, (h,down) 3pi/2, (down,down) 2pi, (up,up) 0 | ok |
| cone angle | an even number of changes h/v, each gives an odd multiple of pi/2; the sum is positive, so (r+2)pi with r >= -1; Gauss-Bonnet check: sum of r_x = -2 in all my test trees | ok |
| charts (2), (3) | (2): omega = W-W(s) in the right, -(W-W(s')) in the left half-disc, on the seam i(v-v(s)) = -i(v'-v(s')); (3): lower and upper half-disc, seam u = u | ok, oriented correctly |
| chart (4) | omega continued around x is multiplied by exp(i pi (r+2)), so omega^{2/(r+2)} is single valued and injective (total angle 2 pi) | ok |
| charts at oo | exp(-W/m), dW^2 = m^2 dt^2/t^2 | ok |
| uniformization | X is compact, homeomorphic to S (closed disc with the same identifications as S), finite atlas | ok |
| measure | U_1 = const+\|Re omega\| on open horizontal edges gives (1/pi)\|d omega\|; U_1 is subharmonic off a finite set and continuous, so subharmonic on C and without atoms (the text says only "no point masses"; one word is missing: a finite set is removable for bounded subharmonic functions) | ok (C4) |
| solution | F_+ = -F_- on open edges, Lemma 2(ii) | ok |

### 4.2 From the solution to the tree

| step | what I checked | result |
|---|---|---|
| lines at a regular point | flow box: common length of life near a point where F is finite and not 0 | ok |
| lines at E\P' | F_+- analytic up to the edge, not 0; half-disc chart; a point of E\P' is the lower end of exactly two lines (one from each side) and never an upper end | ok |
| lines at Z u P' | a passage from \|zeta\| = delta to delta/2 costs a fixed amount of u, so the line stays; Im W = 0 in its sector; r+2 rays | ok, also for r = 0, -1 |
| Psi | Im int F dz mod 2 pi m; coordinate b = exp(W/m) at oo; every point of C\(E u Z) is on exactly one line; image = C\T | ok |
| tree | complement of T in the sphere is a disc (star-shaped in b^{-1}), so T is connected and has no cycle | ok |
| (T1) | in the open sector S between two consecutive up-edges the signs on the rays zeta^{r+2} > 0 alternate, so a descending ray lies in S and belongs to D | ok |
| (T2), (T3) | x in Z has r >= 2 even, (r+2)/2 >= 2 descending rays; a point of degree 2 of type (up,down) never occurs among Z u P' | ok |
| merging | an inner zero of Q on an edge has r >= 4 (Proposition 3) and a descending ray on each side, so it is never merged; a corner has a descending ray in its large sector, so it is never merged; only points with r = 0 and no line are merged, and there E is analytic | ok |
| nu = nu_T | the extension of Psi to the boundary circle; conformal off a finite set and continuous | ok |

### 4.3 Uniqueness, (b), (c), (d), (e)

| step | what I checked | result |
|---|---|---|
| (c), uniqueness | a maximum of u on a slit is an end of a horizontal edge or a vertex with two consecutive down-edges; if all edges at x are vertical with a up- and b down-edges, then a <= b, the corners are 2a times pi and (b-a) times 2 pi, sum 2 pi b, so r = 2b-2; b = 1 contradicts (T2) or (T3); so x is in Z and the half-lines of O are complete lines | ok |
| (b) | the text proves only that the *constructed* measure is unique up to z -> az+b. If (b) is read as "every positive solution with the properties listed in (a) for T is an image of nu_T", an argument is missing: one has to exclude another set D for the same nu | to be fixed, issue F1 (short complete fix in Section 7) |
| (2.3) | an isomorphism keeps cyclic orders, types, directions, lengths; so it induces W -> W+const between the combs | ok |
| (d), E on a line => T a path | U'' < 0 on gaps, one maximum l_i in each closed gap; deg Q = k-1 = number of the gaps, so there are no other zeros; at l_i = b_i: r = 1, one descending ray; so D = union of the closed gaps | ok |
| (d), T a path => E on a line | the mirror image has the same marks and, at degree <= 2, the same cyclic orders; so conj(x) = ax+b on E u D, an infinite fixed set of an anti-conformal similarity is a line | ok |
| (e), count | vertices 2N+(N-1)+(2N-2) = 5N-3; edges: 3N-2 horizontal, 2N-2 vertical. Independent count: 2N end points and N-1 zeros modulo similarity are 6N-6 real numbers; the conditions Re int F dz = 0 along the N arcs are N-1 independent ones (the sum is fixed by the real residue at oo): 5N-5 | ok |
| (e), "5N-5 for the set E" | needs that E determines T up to a factor in the generic case, i.e. dim V(E) = 1; true, but not proved in the text | to be fixed, issue F2 (fix in Section 7) |
| Remark 1 | "exactly one solution" of the period equations is true only among the solutions whose arcs realise the pattern T; the equations alone have others (for a fork with three given lengths the mirror image) | wording, C5 |
| Remark 2 | the feet have to be different, or on different sides of the arc; otherwise (T1) fails | wording, C6 |

**Lemma 4, Theorem 4 (a), (c), (d): VALID. Theorem 4 (b), (e): VALID WITH FIXES** (F1, F2, both short).

## 5. Section 6 (Theorem 6)

| step | what I checked | result |
|---|---|---|
| (a) | sheet (B) plus Theorem 1: elementary positive = fills finitely many disjoint C^1 arcs if P is not 0. The elementary measure 0 is not in TT_a; so for large d apply (B) with min(d, nu(C)) | ok (wording, C7) |
| (b), first part | I read the proof of (A)(a), "if" (targets/pv-cauchy-measures-3, Section 4): it uses only nu_n << length on C^1 arcs, C(nu_n) = 0 a.e. on the arcs of nu_n, the weak type inequality on every C^1 arc and a fast subsequence; so arcs that meet are allowed | ok |
| (b), second part | sheet (C)(c): the approximating measures fill k disjoint intervals; T is a path by Theorem 4(d) | ok |
| (c), claim | nu'(S) > 0 gives infinitely many points of one closed analytic edge on S, so the edge lies on S; on it dz^2 = -z^2 d theta^2, A = z^2(Cc nu')^2 = pi^2 g^2 real; A(z) = conj A(1/conj z); A(oo) = nu'(C)^2 > 0, so (Cc nu')^2 has a double pole at 0, but its poles are simple | ok |
| (c), conclusion | the measure of (E)(b) is carried by countably many circles with the centre 0; each has nu'-measure 0 | ok |

**Theorem 6 (a), (b), (c): VALID** (given parts (A), (B), (C), (E) of the sheet).

## 6. Numerical tests (own programs, folder `n054_4_audit1_code/`)

1. `test_thm1.py`: Lemma 1 and Theorem 1(a) with random complex Q on six graphs: a C^1 arc that is not C^2, a corner (degree 2), a fork, a cross, a closed curve with a tail and an arc inside, three arcs. rho comes from the explicit product in 8.1, not from the text. |C(nu_Q)|/(pi|g|) <= 3e-7 at 4 points of every edge, Cc nu_Q = Q/rho up to 4e-11, rho_- = -rho_+ up to the error of an extrapolation.
2. `test_thm2.py`: kernels of M(E), see Section 2.
3. `test_thm4.py` (6 patterns, 3 sets of random lengths), `test_thm4_layout.py` (5 patterns, 2 sets): one arc; fork; path h v v h; right-angled corner (h,h,down); two arcs in general position; Q = 0 at an end point; foot with (h,up,h,up); line from saddle to saddle; monkey saddle; (h,down,h,down) with r = 4 inside an arc; fork + arc. The orders r_x are computed from the corner angles, F^2 = m^2 prod (z-z_x)^{r_x}, the period equations are solved from 40 to 100 starts, and a solution counts only if tracing gives the right types, lengths, cyclic order and corner angles.
   *Result:* never two different solutions with the pattern (up to z -> az+b). In 26 of the 28 cases the starts lead to one. In the other two (third set: path, two arcs) no start did, and continuation in the lengths from the tree with all lengths 1 gives the solution for exactly these lengths, with the right pattern at all 40 steps (`continuation_seed3.py`). For the path all vertices are real, as Theorem 4(d) says. For the fork the mirror image also solves the equations, but has the wrong cyclic order.
   *An error of mine:* the first version of the solver found no solution for three further trees. For the corner the reason is known: a quadrature with 60 nodes did not resolve two vertices at a distance of about 1e-4 (the true residual was 1e-3, not 4e-13 as displayed); with a graded quadrature the solution exists (`corner_continuation.py`). For the other two (foot, (h,down,h,down)) I did not isolate the reason; continuation gives the solutions (`continuation.py`), and the corrected program finds them from the starts, too. All numbers here are from the corrected program.
4. `test_loop_4_to_2.py`: for 5 of these trees (fork, corner, two arcs, (h,down,h,down), fork + arc) the horizontal edges are traced, and rho and M(E) are computed from the traced curves alone. dim V(E) = 1; the kernel is the Q of the tree up to a real factor (4e-9); g > 0 at all test points of all edges; the masses are length/pi (1e-8). So the angle rules also give the right signs.
5. `test_onesided_and_orders.py`: 3000 random marked plane trees with (T1)-(T3): sum r_x = -2, r_x+2 >= d, equal parity, k >= N in all of them.

These tests prove nothing; they would have shown a wrong angle, sign or orientation.

## 7. List of issues with fixes

No issue is fatal. F = to be fixed, C = cosmetic.

**F1 (Theorem 4(b), uniqueness).** The proof shows only that the measure constructed in the first part is unique up to z -> az+b. The statement, read after (a), says more: every positive solution that has the properties of (a) for T is an image of nu_T. *Text to add after "This proves the existence in (c)":*

> *Let nu be a positive solution that fills a finite graph E, and let D and h: T -> E u D have the properties in (a) for a marked plane tree T. Then T is the tree T_nu of the second part; so nu is an image of the constructed measure under a map z -> az+b.*
> Let Z, P', D_0, D_nu be as in the second part. An open vertical edge of T is mapped into C\E, since h is injective and maps the closed horizontal edges onto E. (i) *Every vertex x of T is mapped into E u Z.* If no horizontal edge ends at x, then by (T1)-(T3) at least two down-edges end at x (see the uniqueness in (c)). Through a point of C\(E u Z) there is only one line, and only one half of it goes down. So h(x) is in Z. (ii) So the image of a vertical edge is a chain of complete lines, joined at points of Z. The upper end of each of them is in E u Z, hence in Z u P' by Lemma 4(b), so the line belongs to D_0. Hence D is contained in D_nu. (iii) E u D is connected and contains E, and E contains all vertices of degree 1 of the tree T_nu = E u D_nu, by (T1), (T2). Every point of a finite tree lies on a path between two vertices of degree 1. So E u D = T_nu. (iv) By (T3) the vertices of T are exactly the points of T_nu where the number of branches is not 2, or the type changes, or two down-edges meet. So T = T_nu with all marks, and the second part gives nu = nu_T. QED

(This also gives the uniqueness in (c) at once.)

**F2 (Theorem 4(e), "5N-5 [parameters] for the set E").** One needs that in the generic case E determines T up to a common factor of the lengths. *Text to add (it uses Theorem 2(e)):*

> *In the generic case dim V(E) = 1, so E determines nu up to a factor and T up to a factor.* For N = 1 this is Theorem 2(f). Suppose that N >= 2 and dim V(E) >= 2. By Theorem 2(e) E = p^{-1}(E_0), nu = p^*nu_0 and F = p' F_0(p), where Q_0 has a zero l in the gap [b,a'] between two intervals of E_0. At a point of multiplicity e over b the order of F^2 is 2(e-1)+e if l = b, and 2(e-1)-e = e-2 if l is not b. If l = b (or a'), F^2 vanishes at points of E: excluded, since no zero of Q is on E. Let b < l < a' and p(w) = l; so w is in Z. A line goes down from w over [b,l]. By assumption it ends on E and at no other zero, so at a point w' over b that is not an end point of E; so e >= 2 at w', and e = 2, since Q(w') is not 0. Then the lifts of [b,l] at w' leave E on both sides, and each of them leads up to a zero of F (a point over l or a critical point of p). So two lines from Z end at w', which is excluded. QED

**F3 (credit for Theorem 4, connected E).** Section 8 says that no description of the solutions by plane trees with free lengths was found in print. For *connected* E (all edges horizontal, D empty) it is in print. Such an E is the continuum of minimal capacity through its end points, and P. M. Tamrazov (Cent. Eur. J. Math. 3 (2005), 591-605; Erratum 7 (2009), 568-570) and J. Ortega-Cerda and B. Pridhnani ("The Polya-Tchebotarov problem", arXiv:0809.2483, Section 2, Definition 1, Theorem 3, Remark 2) parametrize these continua one-to-one by finite plane trees with positive edge lengths. For equal lengths they are the preimages p^{-1}([-1,1]) for polynomials with two critical values, see C. Bishop, "True trees are dense" (Corollary 2.6). *Text for Section 8:* "For connected E Theorem 4 is known [Tamrazov; Ortega-Cerda and Pridhnani]. New is the case of several components: the vertical edges, their free heights and the rules (T1)-(T3)."

**F4 (Section 5, Step 4; belongs to the other auditor, but Theorem 2(e) needs it).** Step 4 assumes H(v_0-y) < u_0 *and* H(v_0+y) < u_0. Step 5 uses the claim also for points with O on one side of v_0 only. This occurs as soon as two arcs have different levels: for [0,1] u [1.5,3] and l = 1.2 the slit has the heights 0.124 and 0.223 on its two sides. *Text to add:* "Let H(v_0-y) < u_0 < H(v_0+y) for small y > 0 (the other case is symmetric). By Step 3 this holds at all v in v_0+R; so no symbol (v',+) with v' in v_0+R exists at the level u_0, and by Step 2 every (v,-), v in v_0+R, is identified with a symbol (v',+), v' = -v mod R. So the claim holds here, too."
With this addition I found no gap when I read Section 5 once (this is not a full audit of Section 5).

**Cosmetic.**
- C1 (Lemma 2(i)): take the tangent of E at z_0 as the x-axis of the box. Then two boxes at z_0 differ only in a, and F^* does not increase if a decreases; so F and G have a common box.
- C2 (Theorem 2(d)): "is a trajectory" should be "consists of finitely many trajectories and zeros of Q" (example: z^2 in [-3,-2] u [0,1] with l = 0; Q = z^2 has a double zero inside the arc [-1,1]).
- C3 (Proposition 3): "U <= H_i in D, because U is subharmonic" should be: "Let V be the unbounded component of C\closure(D), and let D^ be the complement of closure(V). D^ is a bounded open set that contains D, and its boundary is contained in the outer boundary of D, where U = H_i. U is subharmonic in D^; so U <= H_i in D^."
- C4 (Theorem 4(a)): add "U_1 is continuous on C and subharmonic off a finite set, hence subharmonic on C".
- C5 (Remark 1 after Theorem 4): "they have exactly one solution" should be "they have exactly one solution for which the arcs form the plane tree T".
- C6 (Remark 2): add "the feet are different, or they lie on different sides of the arc" (else (T1) fails).
- C7 (Theorem 6(a)): for d >= nu(C) part (B) could give nu' = 0, which is not in TT_a; apply (B) with min(d, nu(C)).
- C8 (folded comb): "H and T determine each other" should be "(H,tau) and T determine each other".
- C10 (credit for Lemma 2(iv)): the condition |{F^* > t}| = o(1/t) is the hypothesis of T. S. Salimov, "The A-integral and boundary values of analytic functions", Math. USSR-Sb. 64 (1989), no. 1: for a domain bounded by a rectifiable Jordan curve it implies that F has non-tangential boundary values a.e. and is the Cauchy A-integral of them (abstract read, not the proof); earlier results for integrals of Cauchy type by P. L. Ulyanov (1956-1961), for the disc by A. B. Aleksandrov (1981). Name this next to the remark after Lemma 2. The proof in the text is complete without it.
- C9 (Lemma 2(ii), last bracket): compare |w(x)-w(t)| < eps with |x-t| < eps(1+phi'(x)^2)^{-1/2}.
## 8. The decisive points, own derivations

**8.1 The root, a second proof of Lemma 1.** For an edge e from a_e to b_e let L_e(z) = int_e dw/(w-z). L_e is holomorphic off e, L_e(oo) = 0, exp(L_e) = (z-b_e)/(z-a_e), and L_e jumps by 2 pi i across the open edge (left minus right). Let in(p), out(p) be the numbers of the edges that end, start at p, and n(p) = (1_{P*}(p)-in(p)+out(p))/2, an integer because in(p)+out(p) = d(p). Then
 rho(z) = prod_e exp(L_e(z)/2) prod_p (z-p)^{n(p)}
is holomorphic off E (a factor (z-p)^{n(p)} with n(p) < 0 has its pole on E), changes its sign across every open edge, and rho^2 = prod_p (z-p)^{in-out+2n} = prod_{P*}(z-c). Since sum(in-out) = 0, sum n(p) = k and rho ~ z^k. No Sard theorem, no index. My programs use this formula, so they test Lemma 1 independently.

**8.2 Uniqueness in the class H(E) (Lemma 2(iv), so Theorem 1(b)).** This is the only place where "density only in L^1" matters. In a box let l(t) = |{F^* > t}|, t l(t) -> 0. Above E take the graph L_t of phi+s_t, s_t = dist(.,{F^* <= t}). On and above L_t (in the box) |F| <= t. L_t is a Lipschitz curve that coincides with E over {F^* <= t}, and over the rest its length is <= C l(t). So int F psi dz over L_t is int_{F^*<=t} F_+ psi dz + O(t l(t)); the same below with F_-. As F_+ = F_- a.e., the two integrals cancel up to O(t l(t)) -> 0, and the region between the two curves has an area O(l(t)^2), where F is integrable. So dbar F = 0 in the box. At a vertex only (1/d) int_{B(p,d)}|F| dA -> 0 is used. The little o is necessary (1/z, E = [-1,1]), and it is available: for g in L^1 split g = g_1+(g-g_1), g_1 smooth, ||g-g_1|| < eps. I see no gap. The mechanism is known from A-integrals (see C10).

**8.3 The angles.** Turn along the walk around T: a corner with the angle a turns the direction by pi-a, and on the cylinder J x R the closed boundary curve of O (freely homotopic to J) has total turning 0. There are 2(V-1) corners (V = number of the vertices), so the sum of all corner angles is 2(V-1)pi = sum_x (r_x+2)pi, and sum_x r_x = -2. This is what F^2 = m^2 prod (z-z_x)^{r_x} ~ m^2/z^2 needs. So the rules (T1)-(T3) and the table of the angles fit the double pole at oo for every tree, and not only in examples.

**8.4 One tree for one measure.** E = supp nu is given by nu. D consists of lines with the upper end in Z u P'; (T1)-(T3) force every admissible D into this set, and leaves lie on E; so D is unique (fix F1). Flat pieces of H at the same level are separated by a slit or by a common vertex, points with r = 0 without a line are not vertices, and at all other points of degree 2 the type changes or r >= 1. So no choice is left, and lengths are masses (times pi) or differences of levels.

## 9. Does it answer the question? Novelty and credit

**(1) The question of the sheet.** The first open case there is: for a finite union of disjoint real-analytic arcs a condition that decides whether they *carry* a non-zero positive solution without atoms, together with these solutions. Sections 1 to 4 settle it completely for solutions that *fill* the arcs: a finite linear criterion with an explicit matrix for given arcs, and free data (plane trees with arbitrary positive lengths) for all of them together. They do not settle "carry", since a solution can live on a part of the arcs with infinitely many gaps; that is the subject of Section 7 (not audited here), and the text says itself that one case stays undecided there. For positive solutions in general Theorem 6(a) is part (B) of the sheet in the new language; it is not a description by free data of the solutions with infinitely many gaps. New in Section 6 is (c): approximation in total variation by solutions on finite graphs is impossible in general. The wording of the text ("fills", "carried by") is correct and should be kept in every summary.

**(2) Novelty and credit (short search, December 30, 2026).** Theorem 1 is classical for Hoelder densities (as the text says); for densities in L^1 the key lemma is close to Salimov's theorem on A-integrals, see C10. Theorem 2(d), (f) are close to Martinez-Finkelshtein and Rakhmanov (Theorem 5.1); the decision by the kernel of M(E) and the condition on the rays I did not find. Theorem 4: known for connected E, see F3 (Tamrazov 2005; Ortega-Cerda and Pridhnani, arXiv:0809.2483; Bishop for equal lengths); existence of quadratic differentials with a given weighted critical graph: Strebel, Solynin 2009 and arXiv:2011.03855, as the text says. For several components, with vertical edges and free heights, I found nothing in print. Baryshnikov and Shapiro (arXiv:1611.09494, Theorems 2 and 3) are quoted correctly: they characterize real measures with (Cc mu)^2 = R by the Strebel property and prove that at most one is positive, but they do not parametrize them. Theorem 6(c): not found.

**Not checked.** Sections 5 and 7 (Section 5 was read once, see F4), the supplement, the constructor's programs, and the quoted parts (A), (B), (C), (E) of the sheet, except the proof of "if" in (A)(a).

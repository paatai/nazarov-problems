Curated by Paata Ivanisvili

# N054, Theorem B (every folded comb with (T) belongs to a positive solution): hostile audit

Audited text: `n054_5B_audit_version.md` (md5 8fd53d502bbcc51ab45acafc0bf2a7d9, checked); definitions `n054_5_DEFINITIONS.md`; Lemmas 1, 2 of `n054_5A_audit_version.md`, Section 1.
Started: Wednesday 30 December 2026, 03:54 PT. Finished: Wednesday 30 December 2026, 04:16 PT.

## Verdict

| part | verdict |
|---|---|
| Section 1: finite combs give spheres and embeddings | VALID |
| Section 2: approximation of a comb with (T0) | VALID |
| Section 3: compactness, (B1) | **VALID** |
| Section 4 and the quoted Lemmas 1, 2 of text A | VALID |
| Section 5: blow-up, no collapse | VALID |
| Section 6: (B2), with (G)(b) of the sheet | **VALID** |
| **Theorem B** | **VALID** |

I found no gap. All corrections in Section 9 are cosmetic. (B2) as written uses one earlier result of the project, item (G)(b) of the sheet. With the shorter end of the proof in 7.4 it needs instead Tolsa's published structure theorem and item (1) of the sheet for positive measures; I have read the proof of the latter completely and found it correct. So nothing in the chain rests on an unchecked statement of the project.

## 0. What I read and what I did not read
* Read: the audited text; the definitions; text A, notation and Section 1 with all proofs (a part of its Sections 2 and 3 was shown together with it; not used and not audited); the sheet N054; `targets/cauchy-transform-zero-2/constructor_A.md`, Sections 1-6 (proof of (G)(b)); `paper/cauchy-pv-zero-density/main.tex`, Sections 2-5 for positive measures (proof of item (1)); the constructor's program.
* Not opened: `n054_5B_blind_reconstruction.md`, all reports on Theorem A, all other audit and blind reports on N054, text C.
* The code of this audit is in `n054_5B_audit_hostile_code/`.

## 1. Finite combs (text Section 1): VALID

| step | what I checked | result |
|---|---|---|
| Lemma 4 | the block of consecutive arcs exists (smallest gap); removing it lowers the number of classes by r-1; q >= 1 arcs with one point allowed | correct |
| gluing | right/left sides by (1), lower side by (2) or (3), upper side = lower side of the next node (H_a <= h_{i-1} < h_i for a in a node of index i-1); each side is used exactly once; maps W -> +-W + const, so X is an oriented surface; the point oo is one point, because S is one class above h_k | correct |
| partition of a node K | blocks: the classes K_j of the level below, and the pairs {a,a*} with H_a = h_i. These are all intervals of K, each once (H_a <= h_i since J_aa = H_a < u). Non-crossing: K_j/K_l by (C5), pair/pair by (C3), pair/K_j by (C4) and J >= H | correct |
| Euler characteristic | V-E = (q+1-l-p/2)-(q-p/2) = 1-l per node; vertical sides and open rectangles cancel (q each); the numbers l(i,K) count every node except (k,S) once; so chi = 1 + 1 = 2 | correct |
| normalization | w = e^{W/m} is a coordinate at oo because \|S\| = 2 pi m; Phi = w + O(1/w) fixes the Moebius map | correct |
| (E1), (E2), (E4), (E5) | (E2): for u not a level the class with closed gaps is a closed analytic curve without vertices, dZ = i Z_u dv; (E4) is gluing (3) | exact |
| (E3) | equality for finite combs, because Phi is a bijection and the sides have area 0. In general only the inequality is claimed and used | correct |
| (1.1) | area theorem and \|b_0\| = 0: omitted values in \|z\| <= 2R | correct |

## 2. Approximation by finite combs (Lemma 6): VALID

| step | what I checked | result |
|---|---|---|
| classes | transitivity of J(v,w) < t from (C2) for a.e. triple; classes are equal or disjoint up to null sets; positive length and countably many by (T0); invariant under tau | correct |
| Step 1 | H is finite, so \|{H < t_0}\| < d is possible; (ii) can be reached by adding finitely many classes; (2.1) in both variables, strict lower bound | correct |
| Step 2, (2.2), (2.3) | p_ab = p_ba (tau preserves length and types); (2.3) uses (C4) on a set of positive measure of triples | correct |
| Step 3 | order of the parts of I_a (far partners left, near partners right, rest at the right end) makes pairs with a common interval nested; (C2)-(C5) hold *exactly*, case by case (bad intervals get the top value t_k) | correct |
| Step 4 | H_n, J_n within d off a set of measure O(d); transport argument for tau_n -> tau in measure; Lusin map S -> S exists | correct |
| kept in the limit | (C1)-(C5) are not needed for the limit: they hold for (H,tau,J) by hypothesis. Only convergence in measure is used in Section 3 | - |

**Tests for Sections 1, 2** (exact; code in `n054_5B_audit_hostile_code/`).
* *Exhaustive test of Lemma 5* for N = 2, 4, 6, 8 intervals: all pairings, all ultrametric J with up to 4, 4, 4, 3 levels. All 7707 combs give chi = 2. All other data (one of (C3), (C4), (C5) violated; 66261 cases) give chi <= 0. So (C3)-(C5) are exactly the condition for a sphere, and none of them is superfluous; for (C5) alone take a a' c c' b b' d d' with the classes {a,b}, {c,d} below the top level: (C3), (C4) hold, chi = 0. (The constructor's random test puts every lower class as one consecutive block between the pairs of the upper level; it never sees a class that is split by such pairs, for example x c c y d d. The exhaustive test contains these cases.)
* *Lemma 6, Steps 1-3,* implemented with rational numbers: 1560 runs (260 random combs with arbitrary lengths and levels, d = 1/3 and 1/10, grids N = 3, 8, 20): the output always satisfies (C1)-(C5) exactly, also for grids that are much too coarse. If the parts of an interval are put in the wrong order, the test finds violations of (C3).

## 3. Compactness, (B1) (text Section 3): VALID

| step | what I checked | result |
|---|---|---|
| bounds | (1.1) is uniform in n because max J_n <= B+1 < c; energy on {-L < u < c} bounded; no concentration near the ends in the direction u: int over an interval of length s is <= (s int \|q_n\|^2)^{1/2} | correct |
| limit for u > B+1 | Z_n - e^{W/m} is holomorphic in w = e^{W/m}, 0 at oo, bounded on \|w\| = e^{c/m}: locally uniform convergence, (E5) | correct |
| (3.1) | weak convergence on *every* level line u <= c (integrate q_n against 1_{(u,c)}(s) psi(v)) | correct |
| (E1) | q = 0 a.e. on {u < H}, since 1_{u<H_n} -> 1_{u<H} a.e.; Z(.,v) is constant below H(v) | correct |
| (E4) | the relation e_n o tau_n = e_n is *linear* in e_n: int f_n psi = int f_n (psi o tau_n), and psi o tau_n -> psi o tau boundedly a.e. So weak convergence of e_n is enough; levels -L with \|{H = -L}\| = 0 | correct |
| (E2) | product of a boundedly and a.e. convergent kernel with weakly convergent Z_n, q_n; X_n -> X a.e. because u = J(v,w) is a null set in (u,v,w) | correct |
| strong convergence | averages over A_n(u,v), a part of the class of v near v: error (2s int \|q_n\|^2)^{1/2} by (E2) for the short arc; a_n -> a by (3.1); positive length of A(u,v) by (T0). Only on Omega, which is what is needed | correct |
| (E3) | phi(Z_n)^{1/2} q_n converges weakly, lower semicontinuity. Injectivity is not needed separately: "at most one preimage a.e." is (E3) and the area formula. Equality can be lost, it is never used | correct |

## 4. Every embedding (text Section 4): VALID

| step | what I checked | result |
|---|---|---|
| Lemma 7(i) | holomorphic and injective for large u; Z_u = 0 a.e. where Z is outside of K and u < c (area already used up); lines stay in K | correct |
| Lemma 7(ii) | g(t) = 1/(t log(1/t)) is in L^2(dA) and not integrable along a line that reaches z_0; the largest u with Z = z_0 exists, end included | correct: no atoms for *every* embedding |
| Lemma 7(iii) | approximate partial derivative i Z_u in v from (E2) at a density point of the class; [Fe] 3.1.4, 3.1.8 (checked in the literature: B. White, J. AMS 11 (1998), Theorem 4.1) | correct |

[A1], [A2] (Lemmas 1, 2 of text A; I read the proofs line by line): (1.2) from the closed level curves; dbar G_L = pi nu_L with the right signs; U o Z absolutely continuous on a.e. line (Fuglede); psi_i = potential of nu_i - omega_i, psi_i psi_k = 0, theta_i in {0,1} constant on components of {U < u}; so J = J_U. They use only (T0) and (E1)-(E5), and Lemma 2 needs Z_u not 0 a.e. as an input. No circle with Section 5. Correct.

## 5. Blow-up (text Section 5): VALID

| step | what I checked | result |
|---|---|---|
| Lemma 8 | k has integer density <= 1 and mass < 4 pi on a small disc, so it is 0 on a set P of positive area; at a.e. p in P k(B(p,t)) = o(t^2), l(B(p,t)) = O(t^2); f(G) in L^1, cut-off error t^{-2} o(t) O(t) -> 0, so f(G) is holomorphic. No Wente, no theorem on harmonic maps. Injectivity from (5.1), hence Moebius or constant | correct |
| Lemma 9(b) | pairs with \|H(v)-H(w)\| > 2cr have measure <= 12 c r^2 in B(r)^2; h_r is almost constant along r, r/2, ...; 9cr < r | correct |
| Lemma 9(c) | non-separation holds for *all* pairs of D (continuity on D_2 and density points); squeezing t-o(t) <= t' <= t+o(t) from "tau preserves length" on both sides | correct |
| windows | in case 2 the left half is v_0'-ry with u = H_0+r\|x\|: W = const - r zeta, so the orientation is right and G_y = I_G G_x also for x < 0 | correct |
| Lemma 10, compactness | (5.4): v_0+ry, y in Y_j, lie in the class of v_0 at the levels H_0+r\|x\|, \|x\| > c; integral over (y_1,y_2) without the gaps of the class; averages over \|y'-y\| < b give strong L^2 convergence, \|G\| = 1 | correct |
| Lemma 10, traces | \|G_j(+-x) - s(M_j(e(w)))\|^2 <= (x+c_j)E: both sides are compared with the *same* point e(w) = e(tau(w)); the lines w and tau(w) are different, so the energies add up to <= 4 pi; y -> y' preserves length and is uniformly close to y | correct |
| Lemma 11, Step 1 | Hersch point for the image of the area of the unit disc: no atoms by Lemma 7(ii) for the extended Z (below H(v) Z = e(v), also different from z_0 for a.e. v). The limit has mean 0, so it is not constant | correct |
| Step 2 | three points; T_{r,t} -> identity uniformly on the sphere and in t | correct |
| Step 3 | see 7.3 | correct |
| Step 4 | M_r^{-1}(W) = a_r + b_r W/(1-W/p_r), p_r -> oo; comparison of r and tr; sum of \|a_{r/2^k}-a_{r/2^{k+1}}\| = o(\|b_r\|); x_0 = e(v_0) by approximate continuity of e | correct |
| Lemma 12 | weak convergence of Y_x plus the *area bound* pi(R+a)^2 gives (5.7), (5.8); no equality in (E3) is needed | correct |
| Lemma 13 | (5.7) with R = 1, a = 1/8: 0.835 < 3.14; W_0 is a density point of {Z_u = 0} of case 1 | correct: Z_u is not 0 a.e. for *every* embedding of a comb with (T0) |

**Where (T) is used** (only at v_0 and tau(v_0)): (i) in the set Y_j of case 2: for every fixed c > 0 almost all lines \|y\| < R are in the class of v_0 at the level H_0 + c r; (ii) in Lemma 9(b): the ends lie on the level H_0 + o(r); (iii) in Lemma 12: almost the whole window belongs to Omega. (T0) alone suffices for case 1, hence for Lemma 13 and [A2].
**Is o(r) enough in both variables?** Yes. All limits are in measure or in L^2. In v the exceptional lines have measure o(1) in the window. In u one needs the levels H_0 + eps r for each fixed eps; the strip \|x\| < c has area O(c) and energy <= 4 pi, and the traces are controlled by (x+c_j)E. No cone condition for every w and no rate is needed.

## 6. End of the proof of (B2) (text Section 6): VALID

| step | what I checked | result |
|---|---|---|
| Step 1 | V^r(Y^r(W)) = \|x\| by (6.1) for a.e. W in A_r (null sets are mapped to null sets, Lemma 7(iii)); the points Y^r(W) fill B(0,R) up to pi(2Ra+a^2)+o(1) by (5.8) | correct |
| Step 2 | V^r <= 3f(3r) on \|w\| < 2 since \|b_{3r}\| >= 2\|b_r\|; mean value over a disc of area pi, bad part of area <= 1/4: f(r) <= 3 + (3/(4 pi)) f(3r) <= 3 + f(3r)/4 | correct |
| Step 3 | compactness and Hartogs; the limit is \|Re w\| by Step 1 | correct |
| Step 4 | K = {\|Re w\| <= 1-2a, \|w\| <= R} is connected, contains 0 and lies in {V^r < 1}; E_r has almost no area in {\|Re w\| > 1+a}; d_r -> 1; all levels t = H_0+r, r -> 0, are covered, not only a sequence | correct, this is (S) |
| Step 5 | e(F_k) compact, nu(union) = nu(C); [G] is applied with exactly its hypotheses: finite nu >= 0, no atoms, (S) at nu-a.e. point | correct |
| [G] | sheet, item (G)(b): *no* hypothesis on nu (no density bound, no rectifiability). I read the proof of the direction used (Theorem 2(a), "<=", of cauchy-transform-zero-2): Steps A-E are consistent; it ends with Tolsa's structure theorem and item (1) of the sheet | nu need *not* be rectifiable in advance; rectifiability is a conclusion |

## 7. Decisive points, own derivations

### 7.1 The conditions (C3)-(C5) are exactly the sphere condition
For a node K let PP be the partition of its intervals into the lower classes and the folded pairs of its level. The lower circle of the annulus of K is glued along PP. If PP is non-crossing, V-E = 1-l (Lemma 4) and chi(X) = 2. If PP is crossing, the q points fall into fewer than q+1-|PP| classes, so V is smaller and chi(X) < 2. A crossing of two pairs contradicts (C3), of a pair and a class (C4), of two classes (C5), and conversely. The exhaustive test (Section 1) confirms this for all data with N <= 8.

### 7.2 Why weak convergence is enough for (E4) and not for (E3)
(E4) and (E2) are linear in (Z,q) with coefficients that converge a.e.; (E3) is nonlinear in Z. So Z_n must converge a.e. on Omega. This is where (T0) enters: the average of Z_n over a piece of the *class* of v is compact in n, and it differs from Z_n(u,v) by at most (2s int|q_n(u,.)|^2)^{1/2}. The average over an interval of S would not do, because Z_n jumps between different classes.

### 7.3 No finite pole (Lemma 11, Step 3)
p_r = M_r(oo) satisfies p_{r/2} = T_r(2p_r) with T_r -> identity. So along r = 2^{-k}r_1 a pole with |p_r| >= 1 moves away geometrically and never comes back. A pole with |p_r| < 1 for infinitely many k has |p_r| < 1 for all large k. Then K_r, the image of {|z| > R_0}, is a disc about p_r (it contains no disc of radius 1/8), and its radius satisfies a_{r/2} >= (15/8)a_r, which is impossible for a_r <= 1/8. So p_r -> oo; the argument for K_r in place of p_r gives the claim for all r. The input is only |Z| <= R_0 (Lemma 7(i)) and M_r o Z^r -> W in measure.

### 7.4 The last step without (S) and without (G)(b)
This makes the end of (B2) independent of the longest quoted proof. Let x = x_0 = e(v_0) as in the text, V^r -> |Re w| in L^1_loc (Step 3), Theta(x,rho) = nu(B(x,rho))/rho, C_rho(x) = int_{|x-xi|>rho} dnu(xi)/(x-xi).
(a) nu^r(E) = nu(x+b_rE)/r satisfies Delta V^r = 2 pi nu^r, and Delta|Re w| = 2 H^1 on the line i R. So nu^r -> (1/pi)H^1|_{iR} vaguely, and nu(B(x,|b_r|)) = r(2/pi+o(1)).
(b) For |w| < 1 write V^r = P^r + h^r, P^r(w) = int_{|w'|<=1} log|w-w'| dnu^r(w'). P^r converges in L^1(|w|<1) to P(w) = (1/pi) int_{-1}^1 log|w-is|ds, so the harmonic functions h^r converge to h = |Re w| - P, which is harmonic and *even*. Hence grad h(0) = 0 and grad h^r(0) -> 0. But 2 d_w h^r(0) = (b_r/r) C_{|b_r|}(x). So |b_r| |C_{|b_r|}(x)| = o(r) = o(nu(B(x,|b_r|))), that is, C_rho(x) = o(Theta(x,rho)) for rho = |b_r|.
(c) All radii: b_{tr}/b_r -> t uniformly for 1/2 <= t <= 1, so for every small rho there is r with |b_r| = rho(1+o(1)), and the charge between the two circles is o(nu(B(x,rho))).
So C_rho(x) = o(Theta(x,rho)) at nu-a.e. x. By Tolsa (GAFA 17 (2007), 605-643; the theorem has exactly this hypothesis, for finite positive measures) nu = (rectifiable part with finite density) + nu_0, where nu has zero linear density at nu_0-a.e. point; there are no atoms. At nu_0-a.e. x we get C_rho(x) -> 0, so nu_0 = 0 by item (1) of the sheet (points of zero linear density with C(nu) = 0 are a null set). At all other points Theta is bounded, so C_rho(x) -> 0. Hence C(nu) = 0 nu-a.e. QED
So (B2) needs only the blow-up of this text, Tolsa's theorem and item (1) of the sheet. It also shows that rectifiability of nu is a result, not an assumption; as a consequence the density pi^{-1} lim r/|b_r| exists at nu-a.e. point.
*Item (1) for positive measures* (paper cauchy-pv-zero-density, Lemma 3.1, Lemmas 4.1, 4.2, Proposition 5.1), checked: the identity div(L grad W) with k|grad W| = Delta W - <D^2W n,n> and the coarea formula give int log|grad W| dlambda >= a log a - a + b - min W, because every component of {W < t} is a Jordan domain and contributes 2 pi; smearing each point at the scale of half its distance to the good compact set K keeps |C| bounded everywhere and makes it tend to 0 on a set of mass >= mu(K); so the left side would tend to -oo.

## 8. Test cases

| case | result |
|---|---|
| circle, tau = id, H = J = 0 | no comb (C1). e^W satisfies (E1)-(E5), nu is uniform on the circle, C(nu)(z) = 1/(2z) is not 0. The proof stops at Lemma 9 (tau(v) not v): there is no second half-plane |
| circle, tau(v) = v + pi m (antipodal), H = J = 0 | violates (C3); Lemma 9(c) shows that (C3) forces tau to be a reflection to first order a.e. |
| segment: tau(v) = -v, H = J = 0, m = 1 | Z = 2cosh W; energy up to level 2 = 171.467606767 = area of the ellipse (equality in (E3)); (Z^r-x_0)/b_r - W is 4*10^{-7} for r = 10^{-6}, b_r = 2i r sin v_0; density r/(pi\|b_r\|) = arcsine density |
| two segments, critical level h: J = 0 inside, J = h between | Z = (3+2cosh 2W)^{1/2}; (E2) with closed gaps at a level below h: error 10^{-31}; (E4) correct |
| (T0) without (T): H = k\|v\|, J = k max(\|v\|,\|w\|), tau(v) = -v | the embedding exists and has this comb; F = (z-b)^{al/pi-1}(z-a)^{-al/pi}, tan(al) = 1/k. The set in (T) has length about r(1-eps/k), not o(r); the two half-planes are glued along the slanted line x = ky. nu is no solution: p.v. C(nu)(0.3) = -0.51365 (k = 1/2), -1.16619 (k = 2), 0 (k = 0); the numerical integral and the formula -\|F\|cos(al) agree to 8 digits. So (B2) fails exactly where the proof uses (T) |
| tau with infinitely many complementary intervals (Cantor set), H = J = 0 | (C1)-(C5), (T) hold trivially; Lemma 6 run exactly for depth 6 on 9, 27, 81 grid intervals: finite combs with 16, 42, 112 intervals, no violation. Theorem B applies; the embedding need not be unique, and this is not claimed |
| shrinking classes K_n, \|K_n\| = 2^{-n}, H = -n on K_n, J = 0 between them | (T) holds (a.e. v is an inner point of its class). Lemma 6 puts the small classes into the error set and recovers them (share of wrong H: 0.36, 0.22, 0.10). No bubble is lost in the limit comb: Z_u is not 0 a.e. on each class (Lemma 13) |
| classes that disappear along a *sequence* of combs | the limit comb does not see them; area can be lost, so (E3) may become a strict inequality. Nothing in the proof uses equality |
| classes of length 0: tau(v) = -v, H = 0, J = 1 for a.e. (v,w) | (C1)-(C5) hold, (T0) fails. Z = e^W+e^{2-W} for u > 1, Z(u,v) = Z(1,v) for u < 1 satisfies (E1)-(E5), but Z_u = 0 for 0 < u < 1 and nu has the comb H = J = 1. So (T0) cannot be dropped in Lemma 13 and [A2], and the text does not drop it |

## 9. Issues
**Fatal: none. To be fixed: none.** Cosmetic points, with the text of each change:
**9.1** *[He].* Hersch's paper treats conformal metrics; for all measures without atoms cite also Douglas-Earle (Acta Math. 157 (1986), conformal barycenter) or add: "For p in the open unit ball let M_p be the conformal automorphism of the ball with M_p(p) = 0, and phi(p) = int M_p dmu. If p -> zeta in S^2, then M_p(q) -> -zeta for all q not zeta; since mu has no atoms, phi(p) -> -zeta. So phi extends continuously to the closed ball by the antipodal map of S^2. If phi had no zero, phi/|phi| would extend the antipodal map to a map of the ball into S^2, which is impossible (degree -1)."
**9.2** *Lemma 7(i):* write "for large c_1 < c_2, c_1 > B" (above B there is one class only).
**9.3** *Section 6, Step 2:* write "choose r_2 so small that also |b_{tr}/b_r - t| <= 1/8 for 0 < r <= 3r_2, 1/2 <= t <= 1"; then |b_t| is bounded on (r_2,3r_2].
**9.4** *Lemma 6, Step 3:* "divide every non-empty rest".
**9.5** *Numerical check in Section 7:* the random combs do not contain a lower class that is split by pairs of the upper level; replace or complement it by the exhaustive test of this audit.
**9.6** *Optional:* Section 6, Steps 4, 5 can be replaced by 7.4 (shorter chain of quotations).

## 10. What the theorem gives, novelty

**For the question of the sheet.** N054 asks for a characterization of all finite measures with C(nu) = 0 nu-a.e. Theorem B is the existence half of a description of the *positive* solutions *without atoms* and with *compact support*: every comb with (T) occurs, and every embedding of it gives a solution. Together with Theorem A (each solution has one comb, not audited here) this makes the combs with (T) a complete list of invariants up to the choice of the embedding. It does not say which embeddings a comb has, nor when there is only one; atoms, complex measures and unbounded supports are not covered. Condition (T) cannot be weakened to (T0) (example in Section 8).

**Novelty and credit** (short search, 30 December 2026). No earlier statement of Theorem B was found. Related: on a line, comb-like domains (Melnikov-Poltoratski-Volberg 2008; Eremenko-Yuditskii 2012); for finitely many arcs, Strebel's theory and trees with given lengths, finite balanced trees (Bishop); for H = J = 0 the question is a conformal welding of a lamination, where Lin and Rohde ("Conformal welding of dendrites") obtain a true dendrite under regularity assumptions. Theorem B needs no regularity, but e(tau(v)) = e(v) holds only almost everywhere; so it does not contradict or contain their result. The approximation by finite combs with a transport of length, the averages over classes, the proof of Lemma 8 and the no-collapse argument are new as far as I can tell.

**Not checked.** Theorem A beyond Lemmas 1 and 2; Theorem C; item (1) of the sheet for complex measures and the project's own proofs of item (2) (for positive measures (2) is Tolsa's theorem); the original papers of Hersch, Hoermander and Fuglede (standard statements).

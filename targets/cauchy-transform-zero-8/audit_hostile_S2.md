Curated by Paata Ivanisvili

# Hostile audit of N054 (atoms and total mass), part S2: Section 2 and Sections 3.1 to 3.3 of constructor_2.md

Text audited: EX/n054_C2_audit_version/constructor_2.md, md5 b62dbb134cd60395c3675406ce3101e9 (checked). [1] = constructor_1_v2.md (md5 45a090fd4bb1753b67e9638a69c1e58e, state of 12:42 PT) was read in Sections 2.1-3.10, 3.13.
Started: Wednesday 30 December 2026, 12:42 PT. Finished: 12:54 PT. No other report on constructor_2.md was read. Programs: folder n054_C2_S2_audit_code/.

## 0. Verdict: VALID WITH FIXES (no lemma is false, no fatal point, no alarm; one formula in 3.3 is wrong by the factor 2, H4, without consequences)

| statement | verdict |
|---|---|
| Lemma 12 (approximation without the equations at the atoms) | VALID |
| Lemma 13 (discs, radii, one-sided charges, infinitely many atoms) | VALID |
| 3.1 (Sections 2, 3 of [1] for nu^Om), (3.1) | VALID WITH FIXES H1 (bundles), H2 (Lam_n); precisions H5-H8 |
| 3.2 (flows, shrinking of the discs) | VALID |
| 3.3 ((S), (P), embedding, branch) | VALID WITH FIXES H3 ([1], 3.13 is needed for (P); choice of i), H4 (factor 2) |

**H1 is an error in my own repair G1 of the report R2; it is now in constructor_1_v2, 3.3, and has to be corrected there, too (text below).**

## 1. Step - what I checked - result

| step | what I checked | result |
|---|---|---|
| Lemma 12, Steps 1-3 | against [M3], Section 5: C(nu) = 0 is used on K only; Lam(phi) = -int Cc phi d eta contains the atoms x_1..x_{J'} without an equation there | ok |
| Lemma 12, Step 4 | W convex and circled; test masses 3eps del_a give 3eps sup|Cc phi|; sup finite and not 0 ((T2) in [M3]); phi bounded; <e,phi> = Lam(phi) by (3.1) in [M3] | ok |
| Lemma 12, Steps 5-7 | no matrix; masses m_j Pi(x_j) -> m_j, not 0; K' empty; increasing K_n without atoms | ok |
| Lemma 13, radii | mean over radii <= C I_j; one choice for all n: sum_n (n+1)^{-2}; sum_j b_{n,j} <= (n+2)2^{-n} | ok |
| Lemma 13, formula | dbar(F 1_Omega), sign of (1/2 pi i)F dz, finitely many discs (a.e. radii, traces by Fubini), N -> oo in variation, nu^Om(C) = 0 | ok, also numerically |
| Lemma 13, limits | content of the points where the discs do not have density 0: <= C_eta sum_{j>N}rho_j; F on c_j by |nu|(c_j) = 0 and Mattila-Melnikov | ok |
| 3.1 (1)-(4) | see Section 2 | ok (H6, H7) |
| 3.1 (5), (6) | see Section 2 | H1, H2, H5, H8 |
| (3.1) | divergence with V on circles; stream functions; all i, both directions, one subsequence | ok |
| 3.2 | partial maps and recurrence; extension; length-area estimate; sum over j | ok |
| 3.3 | which i for given x_0, l; first and last lines end at circles later than l; (S), Lemma 8, (P) | H3, H4 |

## 2. Every place of 2.1-3.7 of the first text where "no atoms, two-sided limits" was used

| place in [1] | what was used | for nu^Om |
|---|---|---|
| 2.1 (b) | compact K with bounded density, |nu|(C\K) small, nu(C) = 0 | true: circles are C^1, density F tau/2 pi i, sum_j|kap|(c_j) < oo |
| 2.2 | limits of solutions | replaced by Lemmas 12, 13; nu_n^Om -> nu^Om in variation; nu^Om is not a solution [C(nu^Om) = F/2 on c_j], and this is not needed |
| 2.3 | q_n with simple poles, S_n compact | double poles removed; closed orbits around x_j only for Re(e^{i theta}m_j^n) = 0, excluded |
| 2.4 | F_n^+ = -F_n^-: both sides carry half of the flux; |q_n| locally integrable | true at E; on c_j the outer side carries 2 pi|Re kap_n|; the poles are cut out (H7) |
| 3.1 | F^{+-} = -+i pi g/tau from C(nu) = 0 | true at E n Omega; on c_j F and 0, by Lemma 13 |
| (3.1) in 3.1 | weak type estimate for nu_n-nu on Gam | true for nu_n^Om-nu^Om; Gam contains arcs of circles (H8) |
| 3.2, boxes | flux through s^+ and s^- | on c_j all through s^+, 2 pi|Re nu^Om|(Q_b); other discs that meet Q_b carry <= om|nu^Om|(Q_b), because x_b is a density point of K |
| 3.2, bridges | K^n in gam^n | not needed on c_j, but see H2 |
| Lemma 4 | count of fluxes | true, with 2 pi 2^{-n} for oo |
| 3.3 | lines leave through both sides | FALSE on c_j: H1 |
| 3.4 | F_n in L^2_loc, W_{j,n} on closed lines, dv = flux | true (Fuglede; ends on circles are points of the closed line) |
| 3.5, (3.3) | Lam_n, displacement along E | H2, H5 |
| 3.6 | Omega has density 1 at z_0; lines that end near z_0 | true: lines that end at small discs in D^_n are counted in |nu_n^Om|(D^_n) |
| 3.7 | divergence of the field of lines | true: 2 pi(Re nu^Om)^{+-} is dv on V, V^- including the circles |
| 3.8 | side and sheet change everywhere | only at E; on circles the orbits stop: 3.2 |
Omega may have no inner points (dense atoms). This does no harm: the lines are pieces of the analytic F_n-lines, a.e. of them meets finitely many circles, and all other statements are statements about area.

## 3. Issues (fatal / gap / to be fixed / cosmetic), exact text of the fixes

**Fatal: none.** Two small gaps (H1, H2) and one missing reference with a short argument (H3), all repaired here.

**H1 (3.1 (6), "bundles"; [1], 3.3). THIS IS AN ERROR IN MY OWN REPAIR G1 (report R2), which is now in constructor_1_v2, 3.3.** There: "So the exit side changes at most twice between s^+ and s^- ... We cut the class at these at most four places." This is not enough if no good line leaves through s^-. For a box on a circle c_j that is always so. *Example* (`wrap_test.py`): nu = del_{3i}+0.1 del_0-1.1 del_{-3i}, a small disc about 0, one box on the top cap of its circle.
 All lines from the cap end on the same circle about -3i; those from the right half run around the disc on the right, those from the left half on the left. In the order of the class the exit point jumps from the right end of s^+ over both vertical sides and s^- to the left end of s^+. The exit side never changes, so the whole class would be one "bundle", and for a line e on the right and e' on the left D(e,e') is not the domain between them above s^+. (For boxes on E the same can happen if all lines through s^- are bad.) The statements that use bundles (3.4-3.6, 3.9, 3.11) are not affected once the cuts are at the right places.
 *Exact text for [1], 3.3* (replaces the sentences from "So the exit side changes" to "belongs to the bundle"): "Good lines do not meet the vertical sides of the boxes. So each of the two vertical sides of Q_b is passed at most once by the exit points, between two consecutive lines of the class, and each of the two vertical sides of Q_{b'} at most once by the entrance points. We cut the class at these at most four places; the pieces are the *bundles*; there are at most N_k = 15|BB| of them.
 For e, e' in one bundle the arcs of bd Q_b and bd Q_{b'} in the boundary of D(e,e') contain no vertical side; so each of them is the part of one side s^+ or s^- between the exits (entrances), and every k-good line that leaves Q_b there belongs to the bundle."

**H2 (3.1 (5), (6); Lam_n in [1], 3.5).** "There are no bridges on c_j" is right, but then Lam_n, as defined in [1], does not control Cauchy's theorem in D^_n(v,v'): the integral of F_n dz over the part of c_j\K^n between the two starting points has a real part, which the flux of the bad lines does not bound. *Addition to (5):* "For a box on c_j we put Gam_b^n = c_j n Q_b; no line in Omega crosses it. In the definition of Lam_n the length of the bridges is replaced for these boxes by
 int|F_n^Om||dz| = 2 pi|nu_n^Om| over the part of c_j\K^n between the two starting points (end points); the parts of c_j in other discs contribute 0. The sum over all boxes is <= 2 pi|nu_n^Om|(C\K^n) <= C om, so Lemma 5 and (3.3) hold with the same proofs."

**H3 (3.3, (P)).** In constructor_1_v2 (P) contains that the segments are mapped injectively, and its proof (3.10) needs [1], 3.13 (no closed orbits) and one more countable set of directions. This is not mentioned here. *Addition to 3.3:* "3.13 of [1] holds for M: theta is excluded if |Y_theta| > 0 for some Omega_i, one of the two directions and some choice of the subsequence; by 3.1 these are countably many. For the other theta every subsequence of the n has a further one with phi^{n,theta}_s -> phi^theta_s in measure on sets of finite measure (3.2), and by 3.5 the limit is always the same
 [3.5 uses (S) and (E1)-(E3), not (P)]. In the step 'Strips' we fix P and consider only points x for which the orbit pieces phi_{[-l-1,l+1]}x, psi_{[-l-1,l+1]}x, l = 2P+2, lie over Omega_i; by the claim in 3.2 these are all points of a given set of finite measure up to a small part, if i is large; there Lemma 5 and (3.3) for Omega_i are used. The rest is the same."
 *The same restriction is needed in 3.9 of [1], "The indices n":* "First x_0 and l, then i such that the pieces phi_{[-l-1,l+1]}x_0, psi_{[-l-1,l+1]}x_0 lie over Omega_i, then k, r, n. The sets B are subsets of the set of the x with this property for Omega_i; for other x the orbits leave Omega_i and are not covered by k-good lines."

**To be made precise.**
H4 (3.3): "Var_phi(eps) = 2 int_E 2 pi|Re g|ds" is too large by the factor 2: at a point of E two orbits of phi change the sheet, each with the flux pi|Re g|ds. Correct (as in constructor_1_v2, 3.10): Var_phi(eps) = 2 pi int_E|Re g|ds, Var_psi(eps) = 2 pi int_E|Im g|ds.
H5 (3.1 (6)): "up to the sign" can be dropped: lam_v = Re(F(x)tau_x)/Im(F(x)tau_x) in the convention of (3.3), for circles and for E (there it is -Im g/Re g). Derived from Cauchy's theorem and confirmed numerically.
H6 (3.1 (2)): "Re, Im of e^{i theta}m_j^n are not 0" for j <= J_n only (m_j^n = 0 for j > J_n). The common subsequence is for all i and for both directions theta, theta-pi/2 ([1], 3.7, last bracket).
H7 (3.1 (3)): add "A.e. line in Omega has two ends and a finite length, or it starts or ends at oo: |F_n^Om|^2 is locally integrable, since the poles are cut out, so a line without an end would be recurrent and closed ([1], 2.4). Between two consecutive crossings of circles an F_n-line is completely in Omega or completely in the union of the B_j."
H8 (3.1 (5)): add "The compact part of E n Omega and the compact parts of c_j\union_{l not j}B_l, j <= N, are pairwise disjoint; Gam consists of disjoint arcs of the C^1 arcs and of the circles around them. On c_j the density is F tau/2 pi i, so |g| = |F|/2 pi and |F^+| = 2 pi|g|. The boxes on c_j are small compared with rho_j [c_j lies below its tangent, at a distance <= rho_b^2/rho_j], and their centres are points at which the other discs have density 0 and |nu^Om|(B(x,rho)\K) = o(rho), uniformly on K'."

**Cosmetic.** Section 2, line 2: "for a measure L_*nu^" with L^{-1}(oo) not an atom of nu^. 2.1: E is chosen disjoint from the atoms (they have length 0), so the K_n contain no atoms. 3.2: L(v) > 0 a.e., because Z(0,v) and T(v) carry different signs (needed for Poincare's theorem); the domains of the partial flows converge in measure, since L_n -> L and {L(v)-a = s} is a null set.

## 4. The points that decide, own derivation

**E1 (uncovered part for two directions).** With dv = |Im(F dz)| on the circles, int_V f(T(v))-f(Z(0,v))dv = -2 pi int f dRe(e^{i theta}nu^Om) for f in C^1_c, and int grad f . conj(e^{i theta}F^Om)dA has the same value. So 1_Y conj(e^{i theta}F^Om) is divergence free in the whole plane, also across the discs, where it is 0. The stream functions p_1, p_2 are in W^{1,1}_loc(C), and the cut-offs W_j, W~_j of Lemma 2 (b) for nu^Om do not depend on theta. The wedge product argument of [1], 3.7 gives |Y_1 n Y_2| = 0 for every Omega_i. Countably many i, two directions: the exceptional set of theta is countable.

**E2 (boxes on circles that meet other discs).** K n c_j is a compact part of c_j\union_{l not j}B_l, a set that may contain no arc. At its centres x_b the other discs have density 0 (Lemma 13) and |nu^Om|(B(x_b,rho)\K) = o(rho). Lines in Omega that start or end in Q_b at another circle or at E have a flux <= 2 pi|nu_n^Om|(Q_b\K^n), and the arc c_j n Q_b is not crossed by any line in Omega, also not where it lies in other discs. So Lemma 4 holds. B_j minus the boxes on c_j is connected; it lies in one component of S^2\(Q_b u Q_{b'} u e u e'). Cauchy's theorem is applied to F_n^Om, which is 0 there.

**E3 (limit i -> oo).** (endpoint, time before the end) -> M is injective and preserves the measure; so mu(Y_{j,i}) <= l del and del Lam <= (del l)^{1/2}(2 int_R|z-x_j|^{-2}dA)^{1/2} = (4 pi del l Lam)^{1/2}. The estimate is sharp: for F = m/(z-x), m real, an orbit needs the time |m|Lam, and both sheets together carry 4 pi|m| = 4 pi l/Lam for l = |m|Lam. Only sum|m_j| < oo is used for infinitely many atoms (dominated convergence).
Order: radii (for all i, before theta), theta, one subsequence of n for all i, n -> oo for fixed i, then i -> oo. For given x_0, l: i, then k, r, n. There is no circle. No flux is lost at the atoms in finite time; what happens for infinite time is 3.4 (part S3).

## 5. Tests on explicit solutions with atoms

`atoms_test.py`: F = (z^2-1)^{-1/2} sum_j m_j rho(x_j)/(z-x_j), six atoms with complex masses, one arc, nu(C) = 0, no equation at the atoms. Six discs: one meets E, one crosses the circle of another one, one lies inside of another one. Lines of phi and psi in Omega for theta = 0.3 and 1.0:
 int_Omega|F|^2dA = 35.486; int L dv = 35.481, 35.528, 35.486, 35.476 (ratios 0.9999, 1.0012, 1.0000, 0.9997; grid error); flux of the starts = flux of the ends up to 2e-3, 2 pi Re nu^Om(C) = 0 up to 2e-3; all lines end. This confirms the formula for nu^Om, (3), (4) and (3.1).
 Shear for starts on circles: (Z(s_0,v_0+b)-Z(s_0,v_0))F/b = lam+i with lam = Re(F tau)/Im(F tau) to 4 digits (four cases).
`wrap_test.py`: the example in H1.

*Not checked here:* Section 1 (S1), 3.4-3.6 and Section 4 (other readers); Mattila-Melnikov, Fuglede, [M3] Lemma 3.2 as cited.

Curated by Paata Ivanisvili

# N054, Theorem B2 (constructor_B2.md): hostile audit

Audited file: `n054_B2_audit_version/constructor_B2.md` (md5 b1cb3115fb81cbd70a5406cdacf1de0d). Taken as given (audited by others): the statements of `constructor_B1.md` (md5 bf22a024...) and Definition 1, Lemma 1 (windows), 1.3, (1.6) of `n054_C1_audit_version/constructor_1.md` (md5 e88b7638...). Audit 30 December 2026, 12:16 to 12:34 PT. No blind reconstruction was read.

## 0. Verdict table

All verdicts are relative to the statements of [B1] and [A8] that are taken as given.

| Statement | Verdict | Remarks |
|---|---|---|
| **Theorem B2** ((a) <=> (b) <=> (c) <=> (d); (d) for every embedding; otherwise uncountably many inequivalent embeddings) | **VALID** | finite or infinite area; one explanatory sentence is missing in 3.3 (issue 2) |
| Lemma 3, Lemma 4, 2.1, 2.2: (b) <=> (c) | VALID | 3.1, 3.2 below |
| 2.3, 2.4: (b) <=> (d), for every embedding | VALID | 3.3 |
| 2.5: (b) => (a) | VALID | 3.3 |
| 3.1 (crossing numbers are winding numbers) | VALID | 3.4 |
| 3.2 (small polygons) | VALID | cosmetic issue 3 |
| 3.3 (canonical embeddings for a.e. pair) | VALID WITH FIXES | issue 2, one sentence |
| 3.4 (zero and pole), 3.5 (orthogonality) | VALID | 3.5, 3.6 |
| 4.1 (omitted area, Beltrami), 4.2, 4.3 | VALID | 3.6, 3.7 |
| Corollary (i), (ii) | VALID WITH FIXES | issue 1: fix a direction theta |
| Examples (1), (3) | VALID | (3): (S), (P) for that comb checked directly, issue 6 |
| Example (2) | VALID WITH FIXES | issue 4: "M connected" |
| "For positive measures this is the criterion P = Q" | NOT DECIDED | depends on constructor_2.md, issue 6 |
| Section 5, items 1, 2, 5, 6 | VALID | remarks |
| Section 5, items 3, 4 (ends, atoms) | NOT DECIDED | depend on constructor_2.md; the computation in item 4 is right if (6.1) there is "the mean over r in (rho,2rho) of int_{\|w-x\|>r}dnu(w)/(x-w) tends to 0 at every atom x" |

**No fatal issue, no gap.**

## 1. Step log

**12:23 PT. First reading, Sections 0, 1, 2 (every formula derived again).**

| Step | What I checked | Result |
|---|---|---|
| 1.1 | null sets pull back to null sets ((0.1) with h = 1_N and Z_phi not 0); Lusin-Souslin for W = w o Z^{-1}; om_w well defined under iota; (1.1): both sides = int h(Z)\|Z_phi\|^2 with h = <om_v,om_w>, resp. om_v ^ om_w | OK |
| 1.2 | limit in W_j(Z(phi_s x))-W_j(Z(x)) = int_0^s: left side a.e., right side in L^2(M) for fixed s | OK |
| 1.3 | derivative of w-w_k is w_phi 1_{\|w\|>k}; product rule for bounded functions | OK |
| Lemma 3 | see 3.1 below | OK |
| 1.4 | [v,w] = -<dv,*dw>, ** = -1, EE closed by Lemma 3 | OK |
| Lemma 4 | see 3.2 below; signs: dv = (-g_2,g_1) = *g, -*dv = g | OK |
| 2.1 | a_psi = -b_phi, b_psi = a_phi, [a,b] = D(a) = D(b) | OK |
| 2.2 | *EE not in EE' = the orthogonal complement of EE; EE' in *EE closed, so *EE n EE is not 0; g = a-ib: g_psi = b_phi+ia_phi = ig_phi | OK |
| 2.3 | dV ^ dW has integral 0 on S^2 by density of smooth functions | OK |
| 2.4 | full area: the forms dbeta are all smooth 2-forms with integral 0; int W dbeta = -int om ^ beta is dW = om; Poincare for truncations | OK |
| 2.5 | (2.1), Courant-Lebesgue, degree; see 3.3 below | OK |

**12:26 PT. Sections 3 and 4 (every formula derived again).**

| Step | What I checked | Result |
|---|---|---|
| Winding numbers, (3.1) | ind_c(p,p') = I_c(p')-I_c(p); Stokes with the orientation of S^2; the constant in I_c does not matter, because dbeta has integral 0; \|DI_c\|(S^2) <= length(c) and Sobolev-Poincare for BV | OK |
| 3.1 | side points have a bounded integrable density, so int length(Z(Lam(x)))dx < oo; g_1 = beta(Z_psi), g_2 = -beta(Z_phi) are odd and in L^2; dJ = 1_{Z(M)}om_m, so J is in W^{1,2}(S^2) and D(J o Z-m) = 0; sign tested on a circle; see 3.4 below | OK |
| 3.2 | four crossings by (S1) with 3r; uniform closeness of z^r on most lines; the same b_r for both flows; counterclockwise order; positive measure in M^4 by (S2) (8 parameters, 4 injective measure preserving maps) | OK (issue 3: reason for "the same b_r") |
| 3.3 | polygons are chosen after x_1; null sets do not depend on this choice; Jordan polygon inside a closed path; what [B1] Sections 3 to 5 use of (x_1,x_2) | OK with one more sentence (issue 2) |
| 3.4 | n = -1, increment 2 pi; Fatou on Lam(x); a.e. orbit avoids {Z = 0}, {Z = oo}; ind(p',p) = 1, so L(Z_0(x_1)) = 0: this agrees with U_n = 0 at x_1, an independent test of all signs | OK |
| 3.5 | M_n, L_n-M_n -> oo from full area; equality of the norms 2 pi int theta; strong convergence; test function w chi(U_n') has traces 0; error term by convergence in L^1 | OK |
| 4.1 | totally disconnected K; Beltrami equation; Z_t satisfies (E1), (E2), (E3); identity theorem on S^2\K; the coefficient of 1/z; the estimate holds for \|s\|, \|t\| <= 1/6 | OK |
| 4.2 | outer measure; pairs B with dependent differentials are a null set for fixed A; xi = f_A grad lam_A+f_B grad lam_B; dW = om on S^2 | OK |
| 4.3 | contraposition of (a) => (b) | OK |

## 2. Issues, with the complete text of every fix

No fatal issue and no gap. No statement of Theorem B2 changes.

**1. To be fixed (Corollary): the direction theta.** Theorem 2 of [A8] gives an item for e^{i theta}nu only for theta outside of a countable set, and the surface depends on theta. *Replace* "By [A8] a solution nu not 0 without atoms and with nu(C) = 0 is an item (M,iota,eps,Z): surface, branch, embedding." *by:*
> "Let nu not 0 be a solution without atoms and with nu(C) = 0. By Theorem 2 of [A8] e^{i theta}nu is an item (M,iota,eps,Z) with (S), (P), (N), for all theta in [0,2 pi) outside of a countable set: surface, branch, embedding. We fix such a theta and write nu for e^{i theta}nu; the statements below do not change, because L_* commutes with the multiplication by constants. (N) is a condition on (M,iota) alone, and a.e. orbit avoids {Z = oo}; so by Theorem 1 of [A8] every embedding of (M,iota) in S^2 gives a solution with the branch eps."

**2. To be fixed (3.3, one sentence): the polygons are chosen after the points.** In [B1], 3.1 the family of polygons is fixed before the typical pair (x_1,x_2); here it depends on x_1. The bracket in 3.3 settles this only for (3.2). *Add after* "the same number for all x.":
> "The null sets of pairs that are excluded in [B1], Sections 3 to 5, do not depend on this choice. There are only countably many descriptions D of closed polygons in the graphs G^l(x), x in M^n (l, n = 1, 2, ...). For each of them [B1], 2.3, 2.4, 3.2 and 4.1 hold for the family Lam_D(x), x in Om_D n B_i^n (B_i a fixed sequence of sets of finite measure with union M), and the null sets found there are good for all measurable subsets Om of Om_D n B_i^n and all bounded eta at the same time. So Om, the polygons and eta may be chosen after the pair (x_1,x_2)."

**3. Cosmetic (3.2).** (a) That U_r = {(s,t) in Q_20 : rt in T, |z^r| < 10} may be taken is in Step 4 of the proof of Lemma 1, not in its statement; say so. (b) The reason for the same b_r can be replaced by a simpler one that needs only (S1). *Replace* "the number b_r can be taken to be the same, because ... (proof of Lemma 1, Step 2)." *by:*
> "the numbers b_r' of the lemma for this order of the flows satisfy b_r'/b_r -> 1: at the crossing points P_ij below both descriptions hold, so b_r(s_i+it_j+o(1)) = Z(P_ij)-z_0 = b_r'(s_i+it_j+o(1)), and |s_i+it_j| >= 1. So we can take b_r' = b_r."

**4. To be fixed (Example (2)).** Theorem B2 needs a connected surface. *Replace* "If supp nu is contained" *by* "If M is connected and supp nu is contained".

**5. Cosmetic (definitions).** (a) Connectedness is used in Lemma 3, 2.1 and 3.1 for sets that are invariant only up to null sets, for each fixed time. *Add in Section 0:* "Connected means: every measurable set A with mu(phi_s A /\ A) = mu(psi_s A /\ A) = 0 for every s and mu(iota A /\ A) = 0 is a null set or has a null complement; mu(M) > 0." [For mu(M) = 0 (a), (b), (c) are true and (d) is false.] (b) The corrections of [B1] asked for in its audit ((S3) is used in 1.1; order of the quantifiers in (P); no periodic orbits) do not touch this text: B2 assumes all of (S) and uses (P) only through [B1] and for countably many l. (c) Section 5, item 1: "(b) <=> (c) uses only [B1], Section 2" should read "only [B1], Sections 1 and 2" (Lemma 3 uses 1.1 and 1.4).

**6. To be fixed (Section 0, one clause).** "For positive measures with compact support this is the criterion P = Q ..." depends on constructor_2.md, as Section 5, item 3 says. *Replace* "For positive measures with compact support this is" *by* "For positive measures with compact support this is, if the statements on ends in constructor_2.md are correct (Section 5, item 3),". Example (3) does not need this: for the comb in (M)(c) the surface M is a cylinder R x (R/2 pi Z), cut along the circle u = 0 and glued by translations of the complementary intervals; in a direction that is neither horizontal nor vertical every orbit crosses the circle exactly once, a.e. orbit in the interior of an interval. So (S) and (P) hold with full sets T, Sig.

**7. Credit (Section 0, "Classical case").** *Add:* "For plane domains (a) <=> (c) and the statement on the area are in Ahlfors-Beurling (Acta Math. 83, 1950) and in Ahlfors-Sario, Riemann Surfaces, Ch. IV, 2B-2D ("rigidly imbedded"); the argument in 4.1 is the classical proof that a set of positive area is not removable for injective functions. For surfaces glued from polygons with infinitely many identifications a sufficient condition for a unique conformal structure is due to de Carvalho and Hall (Geom. Topol. 16, 2012; arXiv:1110.4011)."

## 3. The points that decide the validity, with my own derivation

Notation as in the text. *g = (-g_2,g_1), so <*g,*g'> = <g,g'>.

**3.1. Lemma 3 (convergence after subtraction of constants, ergodic step).** Let sum_j D(w_{j+1}-w_j)^{1/2} < oo and a_j(y) = (int_{-1}^1 |(w_{j+1}-w_j)_phi(phi_s y)|^2 ds)^{1/2}. By Minkowski's inequality ||sum_j a_j||_{L^2(M)} <= sum_j 2^{1/2}||(w_{j+1}-w_j)_phi|| < oo, so sum_j a_j(y) < oo for a.e. y.
- *Values on the H-segment.* For a.e. y and a.e. s the value at s of the continuous version of w_j along H_y is w_j(phi_s y), and it is also the value at t = 0 of the continuous version of t -> w_j(psi_t phi_s y): the set N of the points x for which w_j(psi_t x) = w_j(x)+int_0^t (w_j)_psi(psi_b x)db fails for a set of t of positive measure is a null set, and phi_s y is not in N for a.e. (y,s). So w_j-c_j converges uniformly in s on H_y.
- *Values on B_0.* w_j(psi_t phi_s y)-c_j = [w_j(phi_s y)-c_j]+int_0^t. The second term converges in L^2(ds dt), because (s,b) -> psi_b phi_s y is injective and measure preserving on (S_i n I) x (-2^{-i},2^{-i}). So w_j-c_j is a Cauchy sequence in measure on B_0, and mu(B_0) > 0.
- *Largest set.* The class of the sets B such that w_j-c_j is a Cauchy sequence in measure on every subset of finite measure of B is closed under subsets and countable unions. So it has a largest element B_1. For fixed s w_j o phi_s-w_j converges in L^2(M), because its derivative data converge: |int_0^s (w_j-w_j')_phi(phi_a x)da|^2 has the integral <= s^2 ||(w_j-w_j')_phi||^2. So phi_s B_1 = B_1 up to a null set for every s; the same for psi_t; and iota B_1 = B_1. By connectedness (for sets that are invariant up to null sets, see issue 5) B_1 = M.
- *Limit.* A subsequence converges a.e.; for fixed s the formula w_j(phi_s x)-w_j(x) = int_0^s passes to the limit. So the limit is in WW. *Infinite area* does no harm: only sets of finite measure and L^2-norms of derivatives occur. **Correct.** Hence EE is closed.

**3.2. Lemma 4 (orthogonal complement).** Let g be orthogonal to EE. For every description D of closed polygons, l and n, let Om_D be the set of x in B^n for which D occurs in G^l(x); there are countably many D. m = int_{Om_D} eta(x)n_x(y_0,.)dx is in WW ([B1], 2.4), so by (2.1) int eta(x) (int_{Lam_D(x)} g_1 dt-g_2 ds)dx = 0 for every bounded eta. So the circulation is 0 for a.e. x, for all D, l, n at the same time.
- *Path independence.* Fix a typical y_0. For a.e. (y,z,z') the point (y_0,y,z,z') is typical. If gam in G(y_0,y,z) and gam' in G(y_0,y,z') join y_0 with y, then gam-gam' is a closed polygon in G(y_0,y,z,z') (y_0 and y are crossings of H and V, so they are vertices). So the integrals over gam and gam' agree. By [B1], 2.2 (h empty) a.e. y can be joined.
- *Measurability.* Let z_1, z_2, ... be independent random points of the spaces M^n (laws equivalent to the measure). For a.e. y the set of good z has positive measure, so almost surely some z_k is good, for a.e. y. "The first k and the first D that join" is a countable measurable case distinction, and on each piece v is an integral along an explicitly given polygon. So v is measurable, finite a.e.
- *Derivatives.* For a.e. (y,s) and small (a,t) put z = psi_t phi_a y. (y,z) and (phi_s y,z) are typical pairs ([B1], 1.1(i)). Computing v(z) with y -> phi_a y -> z and with phi_s y -> phi_a y -> z gives v(phi_s y)-v(y) = -int_0^s g_2(phi_b y)db. In the same way v_psi = g_1. So dv = *g and g = -*dv = *d(-v). **Correct.** (P) is needed here: on a surface of higher genus the functions n_x do not exist, and harmonic fields are orthogonal to EE without being in *EE.
- *(b) <=> (c).* EE' = the orthogonal complement of EE is in *EE. (b) says *EE in EE', so (b) <=> *EE = EE' <=> *EE n EE = 0 <=> (c).

**3.3. 2.4 and 2.5 ((b) => (d), (a)).**
- *(f o Z)w is in WW for bounded w.* f o Z is bounded and in WW (1.2), so 1.3 applies: d((f o Z)w) = (f o Z)dw+w d(f o Z) = Z^*(f om+W df) is in L^2. For *unbounded* w this could fail (w df o Z is in L^2 only if w|Z_phi| is), so the truncation in the text is needed, and it is made.
- *Distributions.* S^2 is in R^3, so every smooth 1-form is beta = sum_{i<=3} f_i dh_i. (b) with (1.1) and full area gives int W dbeta = -int om ^ beta for all smooth beta. For smooth W Stokes gives int W dbeta = -int dW ^ beta. As om, W are in L^2(S^2), W is in W^{1,2}(S^2) and dW = om. The passage to unbounded W: |{|W| <= R}| > 0 for some R; there |W_k| <= R, so the means of the W_k are bounded by Poincare's inequality, and W_k is bounded in W^{1,2}(S^2).
- *Is df o i = i o df with f in W^{1,2} enough?* Yes, but it needs an argument: the equation can be written in a chart of the image only where f stays in one chart, so continuity comes first (or one quotes the regularity of weakly harmonic maps of surfaces, Helein). The text proves continuity: on good circles dB(p,r) f is absolutely continuous with a length < del, so f(dB) is in a disc K of radius del. For beta with support off K int_B f^*(dbeta) = int_{dB} f^*beta = 0; f^*(b dA) = b(f)|f'|^2 dA (conformal, orientation preserving), so by (2.1) int_{f(B)} dbeta = 0. Hence 1_{f(B)} is constant a.e. on the connected open set S^2\K, and it is 0, because |f(B)| = int_B|f'|^2 dA is small. So f(z) is in K for a.e. z in B: the set {z in B : f(z) not in K} has as preimage under Z_1 the set Z_2^{-1}(f(B)\K) up to a null set, and this is a null set. So the essential oscillation at every point is 0, f has a continuous version, and Weyl's lemma applies.
- *Degree.* f is a rational map and not constant ((2.1) with B = S^2). If its degree is >= 2, there are two disjoint small discs D_1, D_2 that f maps homeomorphically onto the same disc D. If f is injective on E, |S^2\E| = 0, then f(E n D_1) and f(E n D_2) are disjoint and both of full measure in D, a contradiction. f is injective on a set of full measure because Z_2 = f o Z_1 and Z_2 is injective a.e. on X. **Correct.**

**3.4. Crossing numbers are winding numbers (3.1).** I_c is the winding number plus a constant. int_{S^2} I_c dbeta = int_c beta gives |DI_c|(S^2) <= length(c), so ||I_c||_{L^2} <= C length(c). Let J = int eta I_{Z(Lam(x))}dx. With g_1 = beta(Z_psi), g_2 = -beta(Z_phi) the integral of beta along Z(Lam) is int_Lam g_1 dt-g_2 ds. So
 int J dbeta = int eta int_Lam (g_1 dt-g_2 ds) dx = -int_X (g_1 m_phi+g_2 m_psi) = -int_X (m_phi beta(Z_psi)-m_psi beta(Z_phi)) = -int_{Z(M)} om_m ^ beta,
that is, dJ = 1_{Z(M)}om_m, which is in L^2. Hence J is in W^{1,2}(S^2), J o Z is in WW with d(J o Z) = dm, and J o Z-m is constant. (dJ = 0 off Z(M) is right: for a.e. x almost every point of the curve Z(Lam(x)) is the image of a typical point, so it lies in Z(M).) *Test of the sign:* plane, Lam a circle, counterclockwise, y_0 outside: m = 1 inside, and int g . grad m = -int_{circle} g . (outer normal) = -int g_1 dy-g_2 dx = -int g_1 dt-g_2 ds; so (2.1) and (3.2) have the same orientation, and n_x(outside,inside) = 1. A second, independent test: in 3.4 of the text the signs give L(Z_0(x_1)) = 0, as it must be, because U_n = 0 on h_1. **Correct.**

**3.5. Existence of the canonical embeddings for almost every pair, zero and pole (3.2 to 3.4).**
- *The same b_r for both flows.* Let b_r and b_r' be the numbers of Lemma 1 for phi_{rs}psi_{rt}x_1 and psi_{rt}phi_{rs}x_1. On most lines h_j and k_i the quotients are uniformly close to s+it. At a crossing point P_ij both descriptions hold: b_r(s_i+it_j+o(1)) = Z(P_ij)-z_0 = b_r'(s_i+it_j+o(1)), and |s_i+it_j| >= 1. So b_r'/b_r -> 1. This uses only (S1).
- *The rectangle.* Its corners are s_i+it_j with |s_i|, |t_j| in (1,1.1), so Z(Lam) is in B(z_0,2|b_r|), has a distance >= (1-o(1))|b_r| from z_0 and the winding number 1 about z_0. The map (s,t_1,s',t_2,t,s_1,t',s_2) -> (a,b,c,d) is a product of four injective measure preserving maps ((S2)), so (a,b,c,d) runs through a set of positive measure.
- *Order of the choices.* The polygons are chosen after x_1. This is allowed: all null sets come from the countably many families {Lam_D(x) : x in Om_D} of all polygons with one description, before Om and eta are chosen (issue 2). For a typical pair with Z_*(x_1) not Z_*(x_2) this gives n_x(x_1,x_2) = ind(Z_*(x_1),Z_*(x_2)) = 0-1 = -1 on a set of positive measure, which is all that [B1], 3.1 needs after passing to a Jordan polygon (a closed walk in a plane graph is a sum of simple cycles and of edges that are run through in both directions; the numbers n_x add up; so one simple cycle has n_x not 0, and then 0 <= m_0 <= 1).
- *Zero and pole.* On Lam(x) arg Z_n has the increment -2 pi n_x(x_1,x_2) = 2 pi for n >= n(x). int_Om int_{Lam(x)}|dZ_n|^2 is bounded, so by Fatou's lemma for a.e. x a subsequence (which depends on x) is bounded in W^{1,2} of the sides and converges uniformly on Lam(x) to the continuous version of Z; Z has a positive distance from 0 and oo on the compact curve Lam(x). So arg Z has the increment 2 pi. For Z = L o Z_0, p = L^{-1}(0), p' = L^{-1}(oo): I(p)-I(p') = 1 for the curve Z_0(Lam(x)) in B(Z_0(x_1),del). For p, p' outside of the disc this is 0. So one of them is in the disc for every del. No measurability of (x_1,x_2) -> Z_{x_1x_2} or of L is used. **Correct.**

**3.6. The heart: 3.5 and 4.2.** Let Z = Z_{x_1x_2} have full area.
- *Full area is used twice.* If M_n <= C on a subsequence, then |Z| >= e^{-C}, so a disc is omitted. So [-M_n,L_n-M_n] exhausts R. And the limit has the same energy as the approximations: int theta(U_n')|grad U_n|^2 = 2 pi int theta = int theta(U)|grad U|^2 ((4.3) of [B1] on the left, (0.1) with full area on the right). A weakly convergent sequence with convergent norms converges strongly. Without full area energy can disappear in the limit.
- *Euler equation without condition at x_1, x_2.* w chi(U_n') has the traces 0 on h_i^n, because chi vanishes near -M_n and near L_n-M_n. The error term is int w chi'(U_n')|grad U_n|^2 over {w not 0, |U_n'| > R+1}, a set whose indicator function tends to 0 a.e.; the densities theta(U_n')|grad U_n|^2 converge in L^1, so they are uniformly integrable. So int grad U . grad w = 0: U has *free* boundary values on the hidden part of the surface.
- *Countably many classes.* Then for one Z_0 = Z_j the set of pairs P_j = {(x_1,x_2) : Z_{x_1x_2} equivalent to Z_j} has positive outer measure. If AA = (Z_0 x Z_0)(P_j) were in a Borel null set N, then P_j would be in (Z_0 x Z_0)^{-1}(N), which is a null set (Fubini, twice (0.1)). So AA meets the complement of every null set.
- *Two directions.* d lam_A(z_0) = Re[((a_1-a_2)/((z_0-a_1)(z_0-a_2)))dz], not 0. For fixed A and b_2 the map b_1 -> 1/(z_0-b_1)-1/(z_0-b_2) is a Moebius map, so the b_1 for which it is a real multiple of the number of A form a circle, a null set. So AA contains A, B with independent differentials at z_0. With xi = f_A grad lam_A+f_B grad lam_B (4.1) gives int(W div xi+om(xi)) = 0 for every smooth xi with support near z_0, so dW = om near z_0. **Correct.** The points a_i, b_i depend on z_0; this does no harm, because "dW = om" is a local statement.
- *Consistency test.* Let X be the surface of the comb in (M)(c) of the sheet; it is conformally the unit disc without one point (the end at oo; one point has capacity 0 and does not matter for WW). Then (b) is false: for the conformal map g onto the disc v = Re g, w = Im g have [v,w] = area = pi. The free boundary condition makes Z_{x_1x_2} the map onto the complement of a slit on a line through 0. Let Z_0 be one of these maps, N its slit. By 3.5 Z_{x_1x_2} is equivalent to Z_0 only if lam_A has the normal derivative 0 on both sides of N, that is, only if a_1 and a_2 are on the circle that contains N. This is a set of dimension 2 in the 4-dimensional set of all pairs, so a null set. So there are uncountably many classes, as the theorem says, and the contradiction in 4.2 is reached exactly by "AA is not a null set".

**3.7. The Beltrami argument (4.1).** Let K be a compact totally disconnected set in C\Z(M), |K| > 0 (from a compact set of positive area take away open strips about the lines of a countable dense set of horizontal and vertical lines, with a small total area). S^2\K is connected, and Z(x) is in S^2\K for a.e. x. The *orbits may cross K* (in null sets of times); this does no harm, because f_t is in W^{1,2}(S^2;R^3) and 1.2 gives absolute continuity of f_t o Z along a.e. orbit.
- (E1): the derivatives of Z_t = f_t o Z are df_t(Z_phi), df_t(iZ_phi), and dbar f_t = 0 at Z(x) for a.e. x. (E2): int_M h(Z_t)|(Z_t)_phi|^2 = 2 int_{Z(M)} h(f_t)|f_t'|^2 dA = 2 int_{f_t(Z(M))} h dA. (E3): f_t is injective.
- Z_t = L o Z_s a.e. gives f_t = L o f_s on the set Z(M) of positive area, so on the connected open set S^2\K; at oo this gives L = id. Then the coefficients of 1/z agree, int_K dbar f_t = int_K dbar f_s.
- Let h_t = dbar f_t = t 1_K(1+S h_t), k = |K|^{1/2}. ||h_t|| <= |t|k/(1-|t|). For u = h_t-h_s: u-(t-s)1_K = (t-s)1_K S h_t+s 1_K S u, ||u|| <= |t-s|k/((1-|t|)(1-|s|)), so ||u-(t-s)1_K|| <= |t-s|k[|t|/(1-|t|)+|s|/((1-|t|)(1-|s|))] <= .44|t-s|k for |s|, |t| <= 1/6. Hence |int_K u-(t-s)|K|| <= .44|t-s||K|, and int_K u is not 0. So {Z_t : |t| <= 1/6} is an uncountable family of pairwise inequivalent embeddings. **Correct.**

**3.8. Infinite area.** mu(M) < oo is used nowhere in the text. WW is defined by the derivatives only; test functions m from [B1], 2.4 have derivatives in L^1 n L^oo; Lemma 3 works on sets of finite measure; (0.1) has the finite total mass |Z(M)|; the energies in 3.5 are finite. Test: X = C (M = two copies). WW = the functions with gradient in L^2(C); all of them are in W^{1,2}(S^2), since a point has capacity 0; Z = id is the only embedding up to Moebius maps. Test with a cylinder end: w = t^{2/5} on S^1 x (1,oo) is an unbounded element of WW, and W = (log 1/|z|)^{2/5} is in W^{1,2} of a disc. Both agree with (b), (d).

**3.9. Explicit test on a surface where (b) is false (`n054_B2_audit_code/disc_test.py`).** If X is conformally the unit disc (one point may be missing), the canonical embeddings are q(z) = (z-x_1)(1-conj(x_1)z)/((z-x_2)(1-conj(x_2)z)); on |z| = 1 q = |z-x_1|^2/|z-x_2|^2 > 0, so the image is the complement of a radial slit. Results: every random value has exactly one preimage; the integral in 3.5 vanishes (relative size 5e-9) for w that are *not* 0 on the boundary circle, so the free boundary condition is right; q_x o q_y^{-1} is no Moebius map for 200 random pairs of pairs (deviation of cross ratios >= .14), and it is one (7e-11) if q_y(x_1), q_y(x_2) are on the line that contains the slit. This is what 3.4, 3.5 and 4.2 predict.

## 4. What was not checked

- The statements of [B1] and of [A8] (Definition 1, Lemma 1, 1.3, (1.6), Theorems 1, 2, 4(c)) are taken as given. I read the audit of [B1]; its corrections do not change anything that is used here (issue 5(b)).
- constructor_2.md (ends, atoms) was not available; so Section 5, items 3 and 4, and the remark on P = Q are open.
- That (M)(c) of the sheet is right (used only for Example (3)).
- Standard theorems: measurable Riemann mapping theorem, Courant-Lebesgue, Weyl's lemma, Sobolev-Poincare inequality for BV.

## 5. Relation to the question of the sheet; novelty

**The question.** The sheet asks for a description of all finite measures nu with C(nu) = 0 nu-a.e. Theorem B2 is a theorem on surfaces; it answers one part: when do the surface and the branch determine a solution without atoms and with total mass 0 up to Moebius maps, if the surface is connected? Exactly if every holomorphic Dirichlet function on the surface is constant. This is the test that [A8] names as missing, and it needs no assumption on the support. Still open: a description of all embeddings if (b) fails; a geometric condition or a finite test for (b) (both (b) and (c) speak of a whole function space); surfaces with several components (embeddings with disjoint images); atoms and total mass not 0 (constructor_2.md). Whether complex measures count as "described" depends on Theorems 1 to 3 of [A8], not on B2.

**Novelty and credit.** Two short searches (30 December 2026). For plane domains the theorem is classical: Ahlfors-Beurling 1950; Ahlfors-Sario, Riemann Surfaces, IV.2B-2D (class O_AD, absolute area 0, "rigidly imbedded"); for (d) Vodopyanov-Goldstein 1977; surveys: Younsi, On removable sets for holomorphic functions (2015), Section 4; Perez Marco, arXiv:1405.5816, Theorem 2.16. For surfaces glued from polygons with infinitely many identifications de Carvalho and Hall (2012, 2014) give sufficient conditions for uniqueness of the conformal structure. I found no criterion for surfaces that are given only by a measure space with two flows. New, as far as I can tell: the statement in this generality, the formula "crossing number = winding number" without any topology (3.1), and the proof of (a) => (b) with canonical maps for almost every pair of points and two independent directions (3.5, 4.2), which replaces the span of the classical proof.

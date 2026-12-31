Curated by Paata Ivanisvili

# Hostile audit of n054_NB_audit_version/constructor_C1.md (N054: no Borel condition replaces the equation at the atoms)

Started: 30 Dec 2026 15:59 PST.

## 0. Verdicts

**Result: the text is correct. I found no gap, no wrong constant, no wrong sign and no counterexample. Three sentences have to be corrected (exact texts in Section 2); no proof changes.**

| Statement | Verdict |
|---|---|
| Lemma 1 (injective functions in annuli), (a), (b) | VALID |
| Section 2: numbers, (2.1)-(2.6), exceptional set | VALID |
| Section 3: field, Lemma 2, (3.4) | VALID |
| Section 4: measure, continuity of T -> nu_T, nu_T in U, (4.4), Lemma 3 | VALID |
| Proposition 4 (all embeddings are f o Z; the measure) | VALID WITH FIXES (Fix 1: one missing reference, (N_e) for f o Z) |
| Lemma 5 (equation at an atom, isolated or not) | VALID |
| Section 7 = Theorem C1 (ii) | VALID WITH FIXES (Fix 2: reason for x_v != oo) |
| Lemma 6, Section 8 = Theorem C1 (i), all radii in 8.5 (2) | VALID |
| Corollary (no Borel condition on the measure) | VALID WITH FIXES (Fix 1: (N_e) in the definition for surfaces that are not connected; Fix 3: wording) |
| Theorem C2 (no Borel condition on the surface and the sign), Section 9 | VALID |
| Last sentence of the statement, Remark (5) | VALID WITH FIXES (Fix 3: what is not Borel is the existence of a balanced embedding, not the equation for a given measure) |

*Points of the attack list:* order of the constants: Step 2. Lemma 1, annuli: Step 3. Lemma 2, (3.4): Step 4. 5.1, 5.3, other embeddings: Step 5. Lemma 5(b): Step 6. 7.1, (7.2), (7.3): Step 7. 8.2, 8.3, 8.5 (2): Step 8. Section 9: Step 9. Attempts to refute the whole: Step 10. *Programs:* n054_NB_audit_hostile_code/ (three files).

## 1. Log of the audit (appended step by step)

### Step 1. Read; plan

Target md5 690810f0081bac97c5482e54b6c7d85b (agrees; ref1 8d8b7a37..., ref2 862b1fc0...). Read completely: constructor_C1.md. [1] and [2] are later versions of the texts that I audited as R5 and S4; I only check how they are quoted.
Order: Section 2 (constants), Section 1 (Lemma 1), Sections 3 and 4 (field, measure), 5, 6, 7, 8, 9, then the statements and the wording.

### Step 2. Section 2: the order of the constants and (2.1)-(2.6)

*Order.* kap (absolute) -> eps_u = kap 2^{-i} -> M(.) from Lemma 1 (a function of eta only) -> for c in the order of the enumeration: K_c = M(eps_c)/eps_c [only eps_c] -> mu_c [e_u, L_u of ALL earlier nodes; the parent v is earlier] -> r_c [eps_c, mu_c, K_c] -> h_c [z_v, r_c] -> rho_c [r_c, L_v; unique, because rho^2/(r^2-rho^2)^{3/2} increases from 0 to oo] -> d_c, z_c, L_c -> e_c -> n(c,k) for the ring cuts. Every number depends only on earlier ones, none on the forest. **Correct.**
*The absolute constants C, C_0, C_1* come from Lemma 1 (a) and from geometric series; none contains kap, Lam or M(.). So "C kap <= 1/100" is a finite list of conditions that can be fixed first. Correct.
| Claim | My derivation | Result |
|---|---|---|
| (2.1) | rho_c <= 2(L_v r_c^3)^{1/2}; L_v <= 1/mu_c gives rho_c/r_c <= 2(eps/K)^5 mu^4, d_c/r_c <= 2 eps(eps/K)^4 mu^4; 1/(r_cL_c) <= 4K^3 rho_c/r_c <= 8 eps^5/K^2 | correct |
| (2.2) | errors O(rho^2/r^2), O(1/K^2), and K >= 100/eps | correct |
| (2.3) | K r_c' <= mu^10; r_c' <= e_c^10 <= r_c^10, r_c <= M(eps_c)^{-10} | correct; siblings c' younger than c come later in the enumeration, as needed |
| (2.4)-(2.6) | rooms lie in {r_c/2 < |z-z_v| < 3r_c/2}; r_c' <= r_c/400 | correct |
| 2.3 | Koenig argument; the set of the limit points p_s has length 0 (sum of e_c^2 over one level tends to 0) | correct |
- 16:08: steps 1, 2 saved

### Step 3. Section 1: Lemma 1

| Point | My derivation | Result |
|---|---|---|
| normal family, limits | injective, value 0 and derivative 1 at one point: compact on every domain, also for domains that increase to the limit domain; the limit is injective (Hurwitz) | correct |
| "not inside out" passes to limits | winding number of f_n(gam) about f_n(p) is not 0; f(p) is not on f(gam), since f is injective | correct |
| (a), first inequality | s = 1, t_n -> oo; if f(oo) were finite, the outside of gam would be mapped INTO the inner domain of f(gam), and the inside out of it; so f has a simple pole at oo, c_1 != 0; |c_{-n}| <= sup_{|z|=2}|f| 2^n for all n at once | correct, uniform in n |
| (a), second inequality | t = 1, s -> 0; the same argument at 0: removable, f'(0) != 0; |c_n| <= sup_{|z|=1/2}|f| 2^n | correct |
| (b) | limit injective in C minus {0,1}; bounded near 0 and 1, because f_n maps the points inside of |z| = 1/2 (|z-1| = 1/2) into the inner domain of a curve that stays bounded; so entire and injective, f(z) = z-i; the three coefficients are integrals over |z| = 1/2, |z| = 2, |z-1| = 1/2 | correct |
| "(b) near the boundary of the annuli" | not needed: a Laurent coefficient is the same for every circle of the annulus; the circles used lie in the middle | no problem |
| use of (b) | all annuli AA, RR, HH in 7.2 have a common circle with the annuli in (b): |z-z_v| = r_c/3 and 3r_c, |z-h_c| = r_c/3; |z-h_c| = 3d_c and d_c/3, |z-z_c| = d_c/5 | correct |
**Lemma 1: VALID.**
- 16:08: step 3 saved

### Step 4. Sections 3 and 4: field, measure, Lemmas 2 and 3

| Point | My derivation | Result |
|---|---|---|
| A_u, P_c, (3.1)-(3.3) | psi-1 = -3/(X+4), psi-1/4 = 3X/(4(X+4)), X = (zet/s_k)^n; psi < 0 exactly for X in (-4,-1); n even: no cut meets R; (3.3) by the maximum principle for zet log P_c | correct |
| Lemma 2, chains of any length | prod |A_{v_k}| telescopes to w_v/|z-z_v| up to exp(C sum eps_u), sum eps_u <= kap; the other factors are <= 1+eps_u by (2.6) | correct, uniform |
| (3.4) | lengths <= C rho_c, C d_c; |A_c| <= 2 on N_c | correct |
| (4.1), (4.2), 4.2, 4.3 | Cauchy's formula; the closed hole carries nothing because the integrals over |zet_c| = sig_k tend to 0 (factor 2^{1-k}); one more node changes nu by <= C eps_c in norm; so the limit exists and T -> nu_T is continuous (agreement on u_1,...,u_n gives distance <= C kap 2^{-n}) | correct |
| 4.4 | C(nu)(x) = (F_+ + F_-)/2 = 0 at every inner point of a cut; end points of cuts and the limit points p_s have no mass | correct |
| (4.4) | boundary values of P_c on N_c are +-i 2^{1-k}|psi_k|^{1/2}(1+O(e_c)); dz = (rho_c/2)(2i sin(th)+O(e_c))dsig; the other factors are real up to O(e_c), since |Im z| <= rho_c e_c | correct |
| Lemma 3 | the terms of b_v: own chain and other nodes, number of earlier nodes <= 1/eps_v | correct |

**Test (toy_field.py; two roots, one child, up to 6 rings with up to 10594 cuts, toy sizes):** |Cc nu-F| <= 6e-11 |F| at six points (outside, next to the atoms, between the hole and z_c), so (4.1) is right with its signs and nothing is lost at the hole; |nu|(cuts of ring k) halves with k; |Re nu|/|nu| on the ring cuts is 0.071, 0.038, 0.019 for ring parameter 0.2, 0.1, 0.05: linear, as (4.4) says.
**Sections 3, 4: VALID.**
- 16:12: step 4 saved

### Step 5. Section 5: orbits, all embeddings (Proposition 4)

| Point | My derivation | Result |
|---|---|---|
| (5.2) | in W = int F dz the flows are straight with speed 1; the W-area swept by gam in time tau is <= 2 tau int_gam|F||dz|; (E2) with h = |F|^2 1_A and |Z_phi| = 1/|F| gives mu(Z^{-1}(A)) <= 2 int_A|F|^2; about 2l/tau+2 time steps, then tau -> 0 | correct |
| uncountably many branches | O_q is a countable union of pieces; every p_s is in B(h_c,3d_c) for infinitely many c on the branch, so in O_q for every q; the sum over the pieces is countable, <= C 2^{-q} sum eps+C sum_{i>q} eps -> 0; no union over branches is taken | no gap |
| a point z not in E is in O_q only for finitely many q | pieces contain points of E, diameters tend to 0, and {|zet_c| < sig_q} shrinks to H_c | correct |
| z_v in E | countably many points; avoided by a.e. orbit by [1], first lines of the proof of Lemma 1 | correct |
| 5.2 | (E2) for f o Z: change of variables w = f(z), f injective | correct |
| 5.3 | F^2 is meromorphic in C minus E, also across the cuts. Near an inner point of a cut a local root h of F^2 gives W = int h dz; dW/ds = +-e^{-i th} with a sign that could change only at the cut; a change would mean that the orbit runs back on itself, which (P) and the injectivity of Z on M/iota exclude. So phi, psi are straight in W and Z_2 is a function of W with Z_2,psi = i Z_2,phi, that is, holomorphic. U is connected, since E is on a line. Isolated singularities of injective maps into S^2 are removable | correct |
| other embeddings | (E1)-(E3) are all that is used of Z_2; so there is no embedding in the sense of the definitions that is not f o Z a.e. | correct |
| 5.4 | needs that (N_e) holds for f o Z, too; [2], 5.1 gives this for connected M; the connectedness is proved only in 9.2 (4) (from 5.1 and 5.3, so no circle) | true, one reference is missing: Fix 1 |
| "balanced iff C_r(x_v) -> 0 for all v" | needs x_v != x_w for v != w (otherwise two masses could cancel): [2], Lemma 10, "disjoint ends have different end points" | correct |
**Section 5: VALID WITH FIXES (one missing reference).**
- 16:16: step 5 saved

### Step 6. Section 6 (Lemma 5)

| Point | My derivation | Result |
|---|---|---|
| 6.1 | the annuli AA_{v,i} are in C minus E by (2.4); ratio of the radii >= M_0 by (2.3); bet_{v,i} != 0 by Lemma 1(a) | correct |
| (a) | residue of F/(f-x_v) at z_v; F = m_v(1/zet+b_v+...), 1/(f-x_v) = (1/(f' zet))(1-(f''/2f')zet+...) | correct |
| (b), F on |zet| = t | |Y-1| <= r'^2; log G has a bounded variation in |zet| < r/3, so |b^{(i)}| <= C/r and |b^{(i)}|t <= C eta^{1/2}, since t/r = eta^{1/2} | correct |
| (b), f on |zet| = t | Lemma 1(a) with s = 2r', radius r/2: coefficient of zet^2 <= C/r, so |B|t <= C eta^{1/2}; the terms n >= 3: t^3/r^2 = t eta; the terms n <= -1: r'^2/t = t eta | correct |
| (b), x_v | x_v is in the closed inner domain of f(|zet| = 8r'), so |D|/t <= C r'/t = C eta^{1/2} | correct |
| (b), the integral | product of the three factors: the terms bB t^2, BD, bD, D^2/t^2 are O(eta), and |zet|^{-2} integrated over |zet| = t gives O(eta/t) | correct |
| eta/t -> 0 | eta/t = r'^{1/2}r^{-3/2}, r' <= r^{10}: this is the place where r_{c'} <= r_c^{10} is necessary | correct |
| (5.3) for this r | nu_f has no mass near S (no cut, no atom in t/2 < |zet| < 2t, and no x_u: they are limits of f from outside of this annulus) | correct |
| -D/zet in the integral | the coefficient of zet^{-1} in the integrand is (m/bet)(b-B); the terms zet^{-2}, zet^{-3} integrate to 0 | correct |
**Section 6: VALID.** Test (signs_and_balance.py; three children, f = G o f_y with a nonlinear G, 200 digits): the contour integral and (m/bet)(b-bet'/bet) agree up to 2e-54.
- 16:17: step 6 saved

### Step 7. Section 7: a balanced embedding gives an infinite branch

| Point | My derivation | Result |
|---|---|---|
| 7.1, which copy does not see oo | f(bd D_1), f(bd D_2) are disjoint Jordan curves (f is holomorphic and injective near bd D_j, also across the cuts); f(V) is one component of the complement of both; so Del_1, Del_2 are disjoint closed discs, and oo is in at most one of them. No assumption on f(oo) is used; oo may be a value f(z), a limit point x_v, or not in the closure of f(S^2 minus E) | correct |
| f in UU(D_j minus E) | the points outside of gam form a connected set (E is on a line); its image lies in the component of S^2 minus f(gam) that contains oo | correct |
| "All x_v are different from oo (Lemma 5)" | true, but Lemma 5(b) needs the bounds (7.1), which come later. Reason that is available here: x_v is a limit of values of f in D_j minus E, so it is in the closed set Del_j | Fix 2 |
| 7.2 (1), (2) | hypotheses of Lemma 1(b): 2d_c <= r_c/M; 4r_{c'} <= r_c/M; Mr_c <= e_u^{10}; rho_c = eps_c d_c/M; Md_c <= r_c/2; e_c^2 <= d_c/M. All follow from 2.1, 2.2. The discs around a' contain exactly the part of E that belongs to c | correct |
| (7.1) | each c gives at most the factors (1+eps_c)^2, sum eps_c <= kap; the constant is uniform over all nodes, for every depth | correct |
| (7.2) | (z-z_v)^{-3} = (r_c+w)^{-3}; a_{-1} = -rho_c^2 y_c/4; a_{-2} = O(rho_c^3); the part of the descendants of c is O(r_{c'}^2/r_c^3) | correct, sign correct |
| (7.3) | outer circle |w| = r_v/4: a_2+3d_v a_3+... = O(1/r_v) = O(eps_v L_v); inner circle: (w-d_v)^{-3} = -d_v^{-3}(1+3w/d_v+...) gives +L_v y_v, and it is subtracted | correct, sign correct |
| (7.4) | b_v bet_{v,i} = -L_v(y_v+O(eps_v))+L_v sum_{i'<=i}(y_{c_{i'}}+O(eps))+o(1), |b_v bet| <= 4/r_v <= 4 eps_v L_v | correct; only the radii tau_i are used |
| (7.5) | Lam(1+O(kap)) = O(1)+Lam sum (y+O(eps)) | correct |
| 7.5 | induction over the well-founded relation; |partial sums| <= sum_c |y_c|; the total error is <= 2C_1 kap < 1 | correct |
| constants | C_1 comes from C_0, M_0 only; kap is fixed after C_1; M(.) may depend on nothing else: no circle | correct |

**Test (signs_and_balance.py; root with 3 children, one grandchild, 200 digits, f = f_y and f = G o f_y, G nonlinear with complex coefficients):** (7.2) holds with errors <= 2e-28, (7.3) with the error 2e-17 (= G''/L_v), with the signs of the text.
**Section 7, hence (ii): VALID (one sentence to be replaced, Fix 2).**
- 16:18: step 7 saved

### Step 8. Section 8: an infinite branch gives a balanced embedding

| Point | My derivation | Result |
|---|---|---|
| g_u, g_u', g_u''/2 | from z-h = (rho/2)(zet+1/zet), S = (rho/2)(zet-1/zet) | correct |
| Lemma 6 | the discs B'_u are disjoint, so at most one g_u' is large, and it has Re > -1/2; y <= 3/2 gives Re f' >= 1/4-(3/2)kap >= 1/8 in the half-plane, which is convex; Im g_u >= 0 there; symmetry; f in UU because f(oo) = oo | correct |
| signs in 8.2 | S_c(z_v) < 0 for a child c: g_c''/2 = +L_v exactly; S_v(z_v) > 0: g_v''/2 = -L_v exactly | correct |
| (8.4) | three cases; the number of nodes before v is <= C/eps_v; C/(eps_v mu_v) <= eps_v/r_v, since r_v <= (eps_v mu_v)^{10} | correct |
| (8.5) | -b_v f' > 0 is of the size 1/r_v and larger than |X_v|, so q_v > 0; 1/(r_v L_v) <= eps_v | correct |
| (8.6) <=> (8.8) | f''/2 = L_v(sum_c y_c-y_v)+X_v for v in T*, = Lam sum_c y_c+X_v at the roots | correct |
| Psi and the fixed point | all sums converge absolutely (sum eps_u <= kap); Psi maps the complete space YY (sup norm) into itself, Lipschitz constant C kap. The fixed point satisfies (8.6): I checked v off the branch, v on the branch with n >= 1, and the roots | correct |
| (8.7) | at most one child of v is on the branch, the others have sum q <= 3 kap | correct |
| 8.5 (1) | the g_u of the younger children do not contribute to bet_{v,i}, bet'_{v,i} (holomorphic outside, zero at oo) | correct |
| 8.5 (2), all radii | -int_S g dnu with g = 1/(f-x_v): sign correct; S consists of points that belong to c = c_i or its descendants; first part <= C w_v e_c/r_c^2; the ring cuts: S' is symmetric, so the integral is real and equals int(Re g dRe nu-Im g dIm nu); |Im f| <= 2rho_c e_c+y_c rho_c; bound C L_v(2e_c+y_c) -> 0, because y_c -> 0 for fixed v. The symmetry is really necessary: without it the bound is |nu|(N_c)/r_c, about w_v rho_c/r_c^2 -> oo | correct |

**Tests.** (constants_and_equations.py, 14000 digits, two roots and 5 more nodes) b_v r_v+1, the signs in 8.2, (8.4): as claimed; for a tree without a branch all equations of the non-roots are solvable, with y <= 8e-12, and the root equation then fails completely (f''/2 is 0.0 times b f'); if the equation at the last node of a branch is dropped, then y = 1.0 along this branch, y < 1e-86 elsewhere, and (8.8) holds at all other nodes with relative errors <= 1e-4811. (toy_field.py) in 8.5 (2) sup_r|int| is 3.1e-3 for y_c = 1 and proportional to e_c for y_c = 0, below the bound in the text, while |nu|(N_c)/r_c = 0.10.
**Section 8, hence (i): VALID.**
- 16:19: step 8 saved

### Step 9. Section 9 (Theorem C2) and the Corollary

| Point | My derivation | Result |
|---|---|---|
| space SS | rho and the flows are elements of spaces of measurable maps with convergence in measure on bounded sets: Polish. A class of maps has a version that is jointly Borel in (class, point), so the conditions in 9.1 (flow, invariance of the measure, iota) are Borel conditions by Kechris 17.25, and SS is a standard Borel space. "Borel" has the usual meaning | correct |
| every surface has a copy in SS | {eps = 1} is standard, sigma-finite, without atoms; rho > 0 with the right total mass exists | correct |
| (1) | a node in exactly one of T_n^, T^ has a large index; its things lie in a small disc that contains a point of Sig_T; so they leave every compact K | correct |
| (2) W_l is open | continuity of solutions of differential equations in a compact neighbourhood of the two trajectories; the sheet del at time s is determined by the continuation of the root and by F_{T_n} at a point that is not on a cut; cuts near K agree | correct |
| "only finitely many points on cuts" | a trajectory is analytic; if it contains an arc of a cut, it contains the whole open cut; there are countably many cuts, so these trajectories form a null set; end points of cuts are in Sig_T | correct |
| (3) | W_l open, sections of full measure: Borel (Kechris 17.25); a.e. convergence for bounded (x,s) gives convergence in measure | correct |
| (4) | Pi = (Z,eps) is an isomorphism; Sig_T minus E_T is countable; connectedness: F_T^2 has simple zeros, so the double cover of C minus Sig_T is connected, too, if one does not ask for invariance under iota | correct |
| quantifier over th | only (T,th) with th not in Th(nu_T) are used; Th(nu_T) is countable and need not be a Borel function of T, because "X_T has positive length" ignores it | correct |
| isomorphism | "has a balanced embedding" is invariant under isomorphism; BB itself need not be invariant | correct |
| Corollary | T -> nu_T is continuous for the norm, so preimages of norm Borel sets are Borel; weak-* Borel sets are norm Borel; the set of the trees with an infinite branch is complete analytic (Kechris 27.1); both versions of the quantifier over th are covered by (i), (ii) | correct |

*What is a Borel condition and what is not.* For ONE measure nu the property "nu is a solution" is Borel: (nu,x,r) -> int_{|w-x|>r}dnu(w)/(x-w) is Borel and right-continuous in r, so {(nu,x): the limit r -> 0 is 0} is Borel, and Kechris 17.25 applies to |nu|. What is not Borel is the EXISTENCE of a balanced embedding of the surface with the sign. The last sentence of Section 0 should say this (Fix 3).
**Section 9, Theorem C2, Corollary: VALID (wording: Fix 3).**
- 16:19: step 9 saved

### Step 10. Checks of the whole statement (attempts to refute it)

1. **Conflict with the uniqueness theorem [1], 4(c)?** There, a support in a closed connected set of locally finite length allows only Moebius maps. Here ring k has n(k) cuts of zet-length about (log 4)/n(k); so the cuts of every ring have together a length about (2/pi)(log 4)rho_c, and N_c contains cuts of infinite total length. No conflict. With finite total length f would have to be a Moebius map and the holes would be useless; so the infinitely many rings are necessary.
2. **T = {()}.** E is empty, so f is a Moebius map, and the balance points are a_j = z_j+1/b_j, close to z_j, so a_1 != a_2. No balanced embedding, as (ii) says. With one copy only, the Moebius map with the pole a_1 would be balanced: the second copy is really needed.
3. **Finitely branching trees.** Then an infinite branch exists if and only if T is infinite, a Borel condition; no conflict. The construction gets its complexity from the nodes with infinitely many children, that is, from atoms that are limits of holes.
4. **Direct test of the mechanism** (toy_field.py, (4); one hole, f = G o f_y). The balance at x_v, summed over the image measure (up to 38928 ring cuts with 60 nodes each), tends to (m_v/f')(b_v-f''/(2f')): for y = 0.5 the differences are 6.3e-3, 1.6e-3, 4.0e-4 with 2, 4, 6 rings, that is, proportional to 2^{-(number of rings)}, the size of F on the hole; for the y with f''/2 = b_v f' the sum is 2.2e-2, 5.5e-3, 1.4e-3 -> 0. For y = 0 both agree in all digits. So the equation, its sign, Proposition 4(b), and the necessity of infinitely many rings are confirmed independently of the text.
5. **Could the sign be changed?** eps is a part of the data in (i), (ii), C2; other branches are not allowed. **Could f fail to be continuous at a hole or at p_s?** This is allowed and never used.
6. **Is Th(nu_T) a problem?** No: in (ii) no theta outside of it is used in the proof except to have the item; f does not depend on theta.
7. **Constants.** kap depends on C_0, M_0, C_1 only; K_c on eps_c; r_c on K_c and on the earlier nodes; rho_c on r_c, L_v; then d_c, L_c, e_c. No circle; no number depends on the tree.
No counterexample and no contradiction found.
- 16:23: step 10 saved

## 2. Points to correct (no gap; exact texts)

**Fix 1 ((N_e) for the new embedding).** Theorem 5(a) of [2] needs (N_e) for f o Z; [2], 5.1 gives it only for connected M, and this is not quoted.
- Section 0, replace "If Z' is another embedding of (M,iota), then" by: "If Z' is another embedding of (M,iota) and (N_e) holds for Z' [this is automatic if M is connected, by [2], 5.1; the surfaces of the measures nu_T are connected, 9.2 (4)], then".
- 5.4, insert at the beginning: "M is connected (9.2 (4); the proof there uses 5.1 and 5.3 only). So (N_e) holds for every embedding f o Z ([2], 5.1), and (M,iota,eps,f o Z) gives a finite measure ([2], Theorem 5(a))."
- Section 10, "Used from other texts": add "[2], 5.1 and (0.1)".

**Fix 2 (7.1, last sentence; circular reference).** Replace "All x_v are different from oo (Lemma 5), so" by: "All x_v are different from oo: x_v is a limit of values of f at points of D_j\E (along an orbit that tends to z_v), so it lies in the closed set Del_j, which does not contain oo. So".

**Fix 3 (what is not Borel).** For a given nu the equation at its atoms IS a Borel condition (Step 9). Section 0, replace the sentence "So the equation at the atoms cannot be replaced by ..." by: "So there is no Borel condition that decides which surfaces with a sign carry a solution, neither a condition on the surface and the sign nor a condition on one measure nu in U with this surface. (For a given measure the equation at its atoms is a Borel condition; what is not Borel is the existence of an embedding that satisfies it.)" Section 10, Remark (5), replace "in particular not to a Borel condition on the surface and its sign" by "and, by Theorem C2, not to a Borel condition on the surface and its sign" [this does not follow from the Corollary alone].

**Fix 4 (cosmetic).** "Idea": "one for every node u of T" -> "one for every node u of T^ that is not a root". 9.1, optional: "SS is a standard Borel space, so 'Borel' has its usual meaning."
- 16:23: list of fixes saved

## 3. What the result decides, and what it does not

- *Decided (complex measures with atoms).* [2], Theorem 5 lists all solutions by surfaces with a sign and embeddings, with one equation at each atom. Theorems C1, C2 show that this last equation cannot be eliminated by a Borel criterion for the surface and the sign: the set of the surfaces with a sign that carry a solution is not Borel, already inside of the class of surfaces that belong to solutions off their atoms. It is honest to call this a negative answer, in the sense of descriptive set theory, to the question which surfaces with a sign have a balanced embedding.
- *Not decided.* (a) Positive or real measures: nu_T is neither (the ring cuts need imaginary densities), so the sentence of the sheet on combs with atoms stays open. (b) Criteria that are not Borel are not excluded; "there is an injective holomorphic f with (0.2)" is itself such a description. (c) Criteria for smaller classes are not excluded.
- *Remark (my sketch, not needed, not audited): where the complexity comes from.* Let all atoms z_v be outside of the closed set E. Up to Moebius maps the injective holomorphic f on S^2\E form a compact family; a balanced embedding exists if and only if for some f in this family and some a in S^2 every v satisfies f(z_v) = a or a_v(f) = a (balance point). For each v this is a closed condition on (f,a), so for given data existence is a question about a compact set, and such sets of data are Borel (projection of a Borel set with compact sections, Kechris 18.18). So atoms that are limits of E are necessary for an example of this kind; compare Step 10, item 3.
- *Wording for the sheet.* Good: "no Borel condition on the surface and the sign decides whether it carries a solution". Not good: "the equation at the atoms is not a Borel condition".

## 4. Not checked

The quoted theorems of [1] and [2] beyond their statements ([1], Lemma 1; [2], Theorem 5(a), (b), Lemma 10, 5.1); I audited [1], 5.2-5.5 and [2], Section 4, earlier. Classical theorems (Koebe, Hurwitz, Plemelj, Lusin-Sierpinski, Kechris 17.25 and 27.1) are used as known. The numerical tests use toy sizes or a stand-in for M(eta); they test signs and formulas, not the constants.
- 16:24: sections 3, 4 saved
- 16:24: verdict table filled in
- 16:25: proofread, finished

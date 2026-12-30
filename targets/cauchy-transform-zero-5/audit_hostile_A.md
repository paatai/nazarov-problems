Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-5, Theorem A (text "5A"): hostile audit

Text audited: n054_5A_audit_version.md, md5 ddae63bf7067d5c3c1f43934db78ed23. Definitions: n054_5_DEFINITIONS.md. Started 03:54 PT, finished 04:10 PT, December 30, 2026.
Not read: any other report on 5A, the texts 5B and 5C.

# Verdicts (final)
| section | verdict |
|---|---|
| Section 0, quoted facts | VALID WITH FIXES: (Q4) needs the lines in G1; (Q1)-(Q3) correct |
| Section 1 (1.1-1.4, Lemmas 1, 2) | VALID, also for the use in Theorem B (hypothesis (T0), no solution property is used) |
| Section 2 (2.1, 2.2, Lemma 3, Proposition 4) | VALID |
| Section 3 (boxes, Lemma 4, no alternation) | VALID |
| Section 4 (limit: e, J, Z, (E1)-(E5), (T0)) | VALID WITH FIXES (G2, one lower bound) |
| Section 5 (Lemmas 5, 6, two lines, tau, (C3)-(C5), (T)) | VALID |
| Section 6 (remarks) | VALID WITH FIXES: Remarks 2 (line case) and 3 (last sentence) are false as written, F1, F2; item 5: all nine points attacked, none breaks |
| **Theorem A** | **VALID WITH FIXES** (two small gaps, G1 and G2, closed below; F1, F2 concern remarks only) |

# Issues (fatal / gap closed by the auditor / to be fixed / cosmetic)
**G1 (small gap, closed; (Q4)).** Sheet item (3) says that the *gradients* converge: grad U(x+rho y) -> +-pi g(x) n(x) in L^1 of bounded sets, on the two sides of the tangent line. (Q4) claims convergence of rho^{-1}(U(x+rho y)-U(x)), normalized by the value of U *at x*. So a constant c(rho) has to be controlled. *Closing:* by Jensen's formula the mean of U over |z-x| = r is U(x)+int_0^r nu(B(x,s))ds/s; at a point of density g(x) nu(B(x,s)) = 2g(x)s+o(s), so U(x) is finite and rho^{-1}(mean over |z-x| = rho of U - U(x)) -> 2g(x), which is the mean of pi g(x)dist(y,l) over |y| = 1. The convergence of the gradients gives rho^{-1}(U(x+rho y)-U(x))-c(rho) -> pi g(x)dist(y,l) in W^{1,1}_loc, traces on circles converge in L^1, so c(rho) -> 0. Add these lines to (Q4).

**G2 (small gap, closed; 4.3, proof of (T0)).** "|{w : J_n(v,w) < t'}| >= |A^n_b| >= c > 0, where c does not depend on n (Lemma 4)". In 3.5 the sets A^n_lambda were *reduced*: all sets L^n_{lambda'} of all boxes were removed. The sum of the removed measures is <= C eps_k, but for one small box b this can be more than |A^n_b|, so Lemma 4 gives no lower bound for the reduced set. *Closing:* use here the unreduced sets of 3.4: 4.2(a) needs only that e_n(v), e_n(w) are in rectangles of b, and for them Lemma 4 gives |A^n_b| >= sum_i 2(a(xi_{i+1}-xi_i)-10 delta')rho_b >= a_b rho_b > 0, independent of n.
**F1 (to be fixed; Section 6, Remark 2, line case).** "J(v,w) is the *essential* supremum of H between |v| and |w| if H is taken upper semicontinuous" is false. Two intervals [-b,-a], [a,b] with their symmetric solution: H = h for a.e. v, and the slit over the critical point 0 is H(+-pi m/2) = s > h, a null set of v; the essential supremum is h, but J(v,w) = s if e(v), e(w) are in different intervals. *Fix:* "J(v,w) is the supremum (not the essential one) over [|v|,|w|] of the upper semicontinuous function H of the comb-like domain". [On R {U < t} meets R in intervals, since U(x+iy) >= U(x), so J_U(x,y) = max of U on [x,y].]
**F2 (to be fixed; Section 6, Remark 3).** "For typical solutions the support is C (target -6, Theorem 2); also these have a comb by Theorem A" is false: Theorem A assumes compact support. *Fix:* "For typical solutions with charges in a disc B (target -6, Theorem 2(b)) the support is cl B; also these have a comb by Theorem A."
**C1 (cosmetic; 3.4).** The number N of nodes should not depend on n: fix target nodes with the distance 3 omega/4 and choose xi_i at a distance <= omega/8 from them.

# Step table
| step | what I checked | result |
|---|---|---|
| 1.1 | for u > B one class, so Z_v = iZ_u weakly, holomorphic; (E3) with test functions off K_c forces Z_u = 0 there for u <= c, so the curves stay in K_c; injectivity on {u > B} from (E3) and openness | correct |
| 1.2 | rho in L^2 with infinite integral on the family; Cauchy-Schwarz with (E3); constant curves are never in a family of modulus 0; level curves the same | correct |
| 1.3 | (E2) for (v1,v2) and (v2,v1): the level curve closes; classes have positive length by (T0) | correct |
| 1.4 | approximate partial derivative iZ_u in v because a.e. v is a density point of its class [(T0)] and a Lebesgue point; Jacobian abs(Z_u)^2; (E3): multiplicity <= 1 | correct |
| Lemma 1 | dbar G_L = pi nu_L with signs; Green outside K_c; L -> oo in total variation; (1.3): derivative of U_L along a line is 1 where Z_u is not 0; first L > abs(u), then (1.3) | correct; uses (T0), NOT (T); without (T0) it is false (see T1 below) |
| Lemma 2, Step 1, 2 | psi_i in W^{1,2}, value -(u-max(u',-L))^+ on the lines of C_i, 0 on the others; products psi_i psi_k have gradient 0 | correct |
| Lemma 2, Step 3 | 1/Y locally bounded because Y is u.s.c. and < 0; theta_i^2 = theta_i forces a constant | correct |
| Lemma 2, Step 4 | null sets: for each good level u for a.e. v; then Fubini in (v,w,u); level curve of a good level u' in a countable dense set | correct |
| 2.1 | S_d has density 1 at v and tau(v); invariance of (v,tau v) and (w,tau w) for a.e. w; exchange of the two end pieces gives h' = h+o(h) | correct |
| 2.2 | d(v,w) = abs{x in [v,w] : tau(x) not in [v,w]}; triangle inequality, d(v,tau v) = 0 by (C3), derivative 0 on {H <= -L}; d(v,w) = 0 only for w = v, tau(v) | correct |
| Lemma 3 | chi(tau v) = -chi(v); sign change of int chi phi(e) under tau gives curl k = 0; q constant along lines, also along the lines of another system (null sets by (L3) for that system) | correct |
| Prop 4 (i)-(iii) | S_3 invariant under tau, e^(v) in e(S_3) for a.e. v because nu = e^_* = e_*; H^ = U o e^ | correct |
| Prop 4 (iv) | Jordan curve from two lines with the same levels; no other line enters; (L3) gives F = 0 a.e. inside, U constant there and on the boundary by non-thinness: contradiction | correct |
| Prop 4 (v), (vi) | closed set of levels, continuity, sup of the levels of difference | correct |
| 3.1, 3.2 | lines of p_n, (e_n)_*(dv/2pi) = nu_n, flux = int abs(d_nU_n), cyclic order on lemniscates, (3.1) with orientation | correct |
| 3.3, 3.4 | W^{1,1} convergence and Hartogs for u - a abs(eta); choice of good segments by Fubini; order eps -> x -> delta(eps,a) -> rho -> n | correct (C1) |
| Lemma 4 | entries <= exits+1, exits have integral <= 4 delta' rho; (a abs(I)-10 delta')rho and 11 delta' rho | correct |
| 3.5, 3.6 | labels disjoint; sum of the removed sets <= C eps_k; no abab; cyclic words have length <= 2N-2 | correct |
| 4.1 | L^1 modulus of e_n: 2C eps_k + 2 abs(Lambda_k) 2r; Kolmogorov-Riesz | correct |
| 4.2 | (b): U_n >= h_b - delta' rho_b on the boundary of R_i traps the component of e_n(v); (c) needs e(v) in b for v in J_lambda, by (4.1) and Fatou | correct |
| 4.3 | 1_{J_n<t} is Cauchy in L^1(S x S) for t in Q0 [finitely many relations b ~ b' for each k; abs{abs(H-t) <= 3eps_k} -> 0]; J >= H; (T0) | correct with G2 |
| 4.4 | compactness: average over abs(w-v) < r of abs(Z_n(u,v)-Z_n(u,w)) <= 4r int abs(d_uZ_n); the bad triples have measure r(alpha(r)+o(1)), alpha(r) -> 0 by (T0); jump at u = H(v) harmless for u-translations | correct |
| 4.5 | (E2) by weak times strong convergence; common subsequence for a.e. finite tuple by Fatou on the product; uniform on [-oo,c] by 4.2(b) | correct |
| 5.1, (5.1) | coarea along lines with (L3): int abs(Z_u) 1_D(Z) = int_D abs(F) dA; uniform e_x on G by Egorov (dyadic rho is enough) | correct |
| Lemma 5(a) | a line that passes y in G and ends elsewhere has a piece of length >= K rho in D_j = {U < U(y_j)+theta rho} n B(y_j,(K+1)rho); int_{D_j} abs(F) = o(rho^2) uniformly; C/rho balls; so the set of these v is null | correct |
| Lemma 5(b), gaps | every gap G_i of the arc has an end x_i in G because x0 is in G; lines meeting G_i cross all circles abs(z-x_i) = t, abs(G_i) < t < 2abs(G_i): measure <= C abs(G_i); sum = o(rho) by H^1-density of G | correct; this is the point where lines could slip through, and it is closed |
| 5.2, Lemma 6 | disjoint connected sets from oo to the two sides of Gamma'; conformal map of the complement of the arc Gamma'; upper side run through with f decreasing, lower side with f increasing (counterclockwise) | correct |
| 5.3 Claim 1 | last entry into the domain between Gamma and the segments cannot be through Gamma (definition of S_B); both sides <= 2a rho+o(rho), sum = 4a rho+o(rho) | correct |
| 5.3 Claims 2, 3 | S_B^+ n e^{-1}(B') in S_{B'}^+; k_x(S_B^+-) = theta/(2a) <= 1/2; k_x(Q_j) -> 0 a.e.; at most one point of each of the two sets over x | correct |
| 5.4 | tau from the second atom of k_x; length preserving because k_x has equal weights | correct |
| 5.5 | for a.e. tuple e(w) is not on g_v (Lemma 5(a)); common subsequence also for tau(v) since tau preserves length; discs B(x,r) closed up; P compact, r -> 0 | correct |
| 5.6 (T) | h >= int theta_B^+ between x and e(w) by monotonicity; e(w) -> x; U <= U(x)+o(r) on Gamma n B(x,r), which joins x and e(w) | correct |
| 4.6 | Lemma 1 needs only (C2) without tau, J <= B, (T0), (E1)-(E3), (E5); (1.3) at u = H(v) := U(e(v)) gives abs{Z_u = 0} = 0 | correct, the key step |

# Derivations and test cases

**T1. Lemma 1 is false without (T0).** m = 1, H = 0, tau(v) = -v, J = 1 a.e. (C1)-(C5) hold, (T0) fails: for 0 < u < 1 all classes are null sets, so (E2) is empty there. Z(u,v) = e^{u+iv} for u >= 1, Z(u,v) = e cos v + i e u sin v for 0 < u < 1. (E1), (E4), (E5) are clear; (E3) holds with equality, since abs(Z_u)^2 = e^2 sin^2 v is the Jacobian of (u,v) -> Z and Z is injective on 0 < u < 1. So Z is an "embedding", nu is the arcsine measure of [-e,e], F = (z^2-e^2)^{-1/2}, but 1/Z_u = -i/(e sin v) is not F(Z). So (T0) (or (T)) must stay in the hypothesis of Lemmas 1, 2; DEFINITIONS.md has it.

**T2. Two levels, random zeros (random_zeros.py).** nu on [-2,-1/2] u [1,2] with F = (z-0.1)/((z+2)(z+1/2)(z-1)(z-2))^{1/2}: levels 0.0507 and -0.2304, saddle 0.3207. p_n has n independent random zeros with the law nu, moved off the line by about 1/n. Mean of |e_n-e| over 300 lines: 0.095, 0.121, 0.036 for n = 50, 200, 800; lines that end at the wrong interval: 2.0, 2.7, 0.7 per cent. So the convergence e_n -> e does not need a good choice of the zeros, as 4.1 says.
**T3. Infinitely many arcs around a hidden disc (hidden_disc_lines.py).** nu_N of target -6, N = disc of radius 0.35, gluing along a Cantor set of ratio 1/4 (positive capacity, length 0; 31 arcs, charge 2^-5 left on N). Exact e(v) by welding. Mean of |e_n-e| for n = 100, 400, 1600 random zeros: 0.089, 0.071, 0.041; median 0.040, 0.047, 0.024.

**T4. The test cases of the task.** *Circle.* The uniform measure on a circle is no solution (C(nu)(x) = m/2x). The blow-up of U is m eta^+ (coordinates as in 3.3, eta > 0 outside), not a abs(eta); from outside one line ends at every point, k_x = delta_p, there is no tau. So (Q4) is used where it must be. *Circle plus a solution inside, at a positive distance:* on the circle F_- = -F_+, so U increases from the circle into the disc. By Section 5 a line from oo would have to end on the inner side; it would have to cross the circle, but near the circle U is C^1 up to both sides and increases away from it. So Theorem A says: no such solution. This agrees with the sheet, (E) ("a charged circle needs other charges near it"). *Segment:* H = J = log(length/4), tau(v) = -v. *Two arcs:* J = the common level on an arc, J = the saddle level between them. *Tripod* {z^3 in [0,1]}: at the centre three lines end, one in each sector; the centre is a null set; tau exchanges the two sides of each leg, (C3) holds. *Infinitely many components of the complement:* (i) holes N_j with U = u_j constant inside (target -6, Theorem 3(b), repeated with summable errors): F = 0 in N_j, no line enters, and (L3) says only that lines cover {F not 0} up to a null set; J_U(x,y) = u_j on bd N_j is consistent; (ii) components cut off by an uncharged curve in supp nu on which small arcs accumulate: lines of the system cross this curve, which (L1) allows; "lines in the complement of the support" would stop there. So the levels and inner components are handled correctly.

**T5. Energy balance (independent check of (L3)).** Testing Laplace U = 2 pi nu with (c-max(U,-L))^+ and L -> oo: int_{U<c} |F|^2 dA = 2 pi int (c-U)dnu. By (L2) this is int_S (c-H(v))dv = |{(u,v) in Omega : u < c}|, as (L3) says for phi = 1_{U<c}. So nothing of {F not 0} can be missed by the lines, whatever the support is.

**D1. The key step 4.6 in my words.** The limit Z could lose area: lines of p_n could stop moving on sets of levels in the limit (Z_u = 0), and then the lines would not cover {F not 0}. This is excluded by one identity. (E1)-(E3), (E5), (T0) give dbar(1/Z_u on the image, 0 elsewhere) = pi e_*(dv/2pi) = pi nu, so the limit field IS F. Hence along a line U grows exactly on the levels with Z_u not 0: U(e(v)) = c-|{u in (H(v),c) : Z_u not 0}|. But H(v) was *defined* as U(e(v)); so |{Z_u = 0}| = 0 on a.e. line. The two places where this could fail are Z(H(v),v) = e(v) = lim e_n(v) (it holds by the traps R_i, 4.2(b)) and (T0) (it holds because all lines ending in one flat box merge at the level h_b+eps_k, 4.2(a)).
**D2. Why no line slips through a charged arc.** Lemma 5(a): below a point y of G all levels are <= U(y), but near y this set has area o(rho^2); a line that goes on needs length rho there, so flux o(rho) per ball, o(1) in total. Lemma 5(b): through a gap of length l at most C l of flux can pass, because the flux through circles of radius l about an end point in G is O(l); the gaps have total length o(rho). So of the flux 4a rho that ends near x0 all but o(rho) stays on its side, and each side gets at most 2a rho.
**D3. Independence of the choice.** Every subsequence of every admissible sequence p_n has a further subsequence whose limit is a system of lines with a comb. By Proposition 4 it is always the same one. So for every choice of p_n the whole sequence converges: e_n -> e in L^1(S), Z_n -> Z in L^1_loc, J_n -> J in measure.
**D4. Order of the choices.** k -> eps_k -> x -> a(x) -> delta(eps_k,a) -> rho(x) -> finite family B_k -> n_k -> (n: heights, nodes) -> subsequence for e_n and the arcs (diagonal in k) -> Q0 (no critical value of any U_n, |{H = t}| = 0; H is known now) -> subsequence for J_n -> subsequence for Z_n -> for a.e. finite tuple v_1,...,v_q a further subsequence. No circle: H depends on e only, Q0 on H and on the p_n.

# Section 6, item 5: the nine points
(1) 1.2/Fuglede: correct, (E3) is exactly what is needed; U_L is its own quasicontinuous representative, also at the end e(v). (2) Lemma 2, Steps 2, 3: correct. (3) k is curl-free: correct, uses tau length preserving and chi(tau v) = -chi(v). (4) Proposition 4(iv): correct. (5) 3.4-3.6: correct (C1). (6) 4.3, (T0): correct with G2. (7) gaps: correct, D2. (8) Lemma 6: correct; orientation checked. (9) Claims 1-3: correct.

# By-product for target -6, (N1): the comb of Theorem A is "natural"
(N1) of target -6 says that naturalness has to be checked for the comb used in target -5. With the relation (+) of my report on -6 (O1: nu(N) = nu'(N') = 0, U = u_0 on N, U >= u_0 near N, the same for nu', N'; h : C\N -> C\N' conformal, h(z) = az+O(1), h_*nu = nu', U' o h = U+kappa) it is true. (Proof by the auditor; needs a second reader.)
*Proof.* (i) *Almost no line meets N.* A line meets N only at the level u_0. Let A be the set of these v, chi a test function near N, chi = 1 near N, psi_q = (1-(U-u_0)/q)^+. Testing Laplace U = 2 pi nu with chi psi_q and using (L3): (1/q) int int_{u_0<u<u_0+q} chi(Z)du dv = 2 pi int chi psi_q dnu + o(1), so |A| <= 2 pi int_{U=u_0} chi dnu, and chi -> 1_N gives |A| <= 2 pi nu(N) = 0. (ii) So Z'(u+kappa,v+alpha) = h(Z(u,v)), alpha = m arg a, satisfies (L1)-(L3) for nu' [F'(h)h' = F off N; F' = 0 a.e. on N', where U' is constant; e' = h o e]. By Proposition 4 it is THE system of lines of nu'. So H' = H+kappa and tau' = tau up to the rotation. (iii) J' = J+kappa: for t <= u_0 {U < t} does not meet N; for t > u_0 N lies in one component D of {U < t}, D\N is connected because N does not separate the plane, and N' lies in the component that contains h(D\N). So components correspond. QED
So Theorem 5(a) of target -6 applies to the comb of Theorem A: in every open set of solutions there are solutions with the same comb that are not similar.

# 1. Does this answer the question of the sheet? What stays open
It answers one half for positive solutions without atoms and with compact support: every such solution has canonical data, a comb with (T) and an embedding, and they determine it. Together with Theorem B (not audited here) this is a description by a comb and an embedding, not by the comb alone (target -6, Theorem 3). *Open:* solutions without compact support (typical solutions in the whole plane have support C; there are no lines from oo in this sense), atoms, and a description of all embeddings of a given comb.

# 2. Novelty and credit (short search, December 30, 2026)
I found no statement of this kind for general solutions of C(nu) = 0. Related: Nazarov, Sodin and Volberg, Transportation to random zeroes by the gradient flow, GAFA 17 (2007): gradient lines of log|f| and basins of zeros (the discrete picture of Section 3); measured trajectories of quadratic differentials (Strebel) for finitely many arcs; laminations of the circle coded by functions (Aldous, Le Gall, Duquesne) and their conformal realization (Lin and Rohde): (H,tau,J) is a measurable version of such a coding; Melnikov, Poltoratski and Volberg for the line. These should be cited.

# What I did not check
Sheet items (2), (3) (taken as checked), Theorem B, Theorem C, target -6 beyond my own audit of it. The programs in n054_5A_audit_code/ decide nothing; they would have shown an error in Section 4.

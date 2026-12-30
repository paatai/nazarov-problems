Curated by Paata Ivanisvili

# N054, constructor_1.md: hostile audit, part R1 (first page, Section 0, Section 1 = Theorem 1)

Audited text: `EX/n054_C1_audit_version/constructor_1.md`, md5 e88b76388b3f6f3800eb357dadef4e21. Audit started 30 December 2026, 12:02 PT; skeleton saved 12:02 PT; finished 12:26 PT.
No other report on this target was read.

## Result

**Theorem 1 is VALID WITH FIXES.** No fatal error, no counterexample; every step of Section 1 was derived again. Three places in the proof need additional text, which is written out completely in part D:
1. Lemma 1, Step 2: Z is compared at the crossings of (S1), which may lie in a null set where Z has two values. Repaired in two ways: a one-line addition to (S1) (which 3.9 already proves), or without any change of the definition by Lemma R below, which shows that (S2), (S3) alone give such crossings outside of every null set.
2. 1.5: the bound |z^r| < 8 on the vertical orbits does not follow from (1.4); supplement (1.4').
3. 1.5: J' must consist of jumps of one direction.
**Section 0:** consistent, not empty, satisfied by the simple solutions with total mass 0; (N) excludes exactly what it should. No condition mentions nu, but the equation C(nu) = 0 is precisely (S) at the jumps of eps (example A.2: for g dx with real g in C^1_c(R) of mean 0 all other conditions hold). This should be said on the first page.

## Verdict per statement (VALID / VALID WITH FIXES / GAP / WRONG)

| Statement | Verdict | Time (PT) |
|---|---|---|
| Section 0: Definitions 1 to 4, (N) (consistent, not empty, natural, no hidden equation) | VALID WITH FIXES (Issue 1: (S1) and null sets; Issues 4, 5: wording) | 12:19 |
| 1.1 (jumps, integration by parts) | VALID | 12:21 |
| 1.2 (1.2), Lemma 0 | VALID | 12:21 |
| Lemma 1, Step 0 (orbits avoid points, finite values) and Step 1 | VALID | 12:21 |
| Lemma 1, Step 2 (compactness, equation Y_t = iY_s, regularity) | VALID WITH FIXES (Issue 1: crossing points in null sets) | 12:21 |
| Lemma 1, Step 3 (the pole) | VALID | 12:21 |
| Lemma 1, Step 4 (strong convergence, Z_phi not 0) | VALID | 12:21 |
| 1.3 (injectivity, (1.6)) | VALID | 12:21 |
| 1.4 (F = Cc nu, nu(C) = 0) | VALID | 12:21 |
| 1.5 (mass near a jump) | VALID WITH FIXES (Issue 2: vertical lines; Issue 3: choice of J') | 12:21 |
| 1.6 (C(nu) = 0) | VALID | 12:21 |
| Theorem 1 | VALID WITH FIXES (Issues 1 to 3; wording Issue 4) | 12:25 |

## A. First page and Section 0: definitions tested on simple solutions

**A.1 Simple solutions.**
| Example | Definitions | Theorem 1 |
|---|---|---|
| Two arcs, F = c/((z-e_1)(z-e_2)(z-e_3)(z-e_4))^{1/2}, nu(C) = 0 | M = flat torus, X = M/iota sphere with four points of angle pi, A_k = M; (S), (N), (E1)-(E3), (P) hold | gives nu = (i/pi)F_+dz on the arcs; signs checked: for an arc element dz with F_+ on its left side (1/2pi)D_phi = -(1/pi)Im(F_+dz), (1/2pi)D_psi = (1/pi)Re(F_+dz), together (i/pi)F_+dz |
| One arc, F = ((z-a)(z-b))^{-1/2}, nu(C) = 1 | M = infinite cylinder, (S), (P), (E1)-(E3) hold, eps has Var_phi = 2 pi; (N) FAILS: a set of finite measure has at least 2 jumps on almost every line that it meets in positive length, so Var_phi(1_{A_k}) >= 4 pi - o(1) | rightly excluded: (N) is what gives nu(C) = 0 |
| M = C x {1,-1}, Z(z,.) = z, no jumps | all conditions but (N) | F = +-1 is no Cauchy transform; (N) is needed for F = Cc nu, too |
| F^2 rational with zeros (compact X of genus 0) | holds; angles k pi at zeros of order k-2 | holds |
| Closed polygon, all sides folded at the midpoints | compact X | holds; mass of an arc = side vector/(2 pi i) up to sign, sum 0 because the polygon is closed |
| Change of the branch: F = (1-2 1_G)F_0, bd G smooth and off supp nu_0 | same surface, eps' = (1-2 1_G(Z))eps, Var finite | holds; nu is a sum of two mutually singular pieces, on supp nu_0 and on bd G, that are NOT solutions separately |
So the definitions are consistent and not empty, and they contain the known finite solutions with total mass 0.

**A.2 Does a condition hide the equation?** Yes and no, and this should be said openly in the text. Let g be real, in C^1_c(R), with integral 0, and h(x) = p.v. int g(t)dt/(x-t) not 0 a.e. where g is not 0. Then F = Cc(g dx) has the boundary values h -+ i pi g, which are
conjugate. On M = {F not 0} x {1,-1} let phi pass from one side of R to the other with a change of the sheet (flux pi|g|dx) and psi WITHOUT a change of the sheet (flux |h|dx). Both are measure preserving flows with iota phi_s = phi_{-s}iota, iota psi_t = psi_{-t}iota, Z is continuous along
all orbits, Z_psi = iZ_phi, (E2), (E3), (N) hold, eps has finite variation, and (0.1) gives back nu = g dx, although C(nu) = h is not 0. Only (S) fails: at a jump of eps the orbits are bent, psi-orbits that start just before the jump leave H, so (S3) is false. So **the equation C(nu) = 0 is
exactly the straightness (S) at the jumps of eps.** (S) speaks about the two flows only and not about nu, so the theorem is not circular; but the sentence "no condition refers to nu" should be followed by this remark.

**A.3 Remarks on the definitions.** (N) does not contain eps; it is a condition on (M,iota). The last sentence of (S3) (small flux) and (P) are not used in Theorem 1. (S1) is not invariant under changes of the flows on null sets: see Issue 1.

## B. Line by line: step - what I checked - result

| Step | What I checked | Result |
|---|---|---|
| 1.1 | mean over the orbit piece, no jump at the times 0, 1 for a.e. x, 1_B w in L^1 so the boundary terms cancel | correct |
| 1.2 | approximate continuity of y -> G_{i,j}(phi_. y) along psi for countably many i, j, l at once; equality G(phi_{a+b}x_0) = G(phi_b x_0') for all b, then j -> oo | correct; insensitive to null sets |
| Lemma 0 | reduction to A = {iota x = phi_a x}; the pairs (t', t'') with t'' near -t' not t' and phi_{a''}psi_{t''}x = phi_{a'}psi_{t'}x contradict (S2) on an interval of length del about a; "most t'" because (s,t) -> (s',t') preserves the measure | correct; only (S2), (S3) are used |
| Lemma 1, beginning | log log function has finite energy; components of {Z not z_1} are empty or R; continuity of h_t -> h_0 in C([-l,l],S^2) | correct; so every z_0 = Z(phi_{s_0}x_0) is finite |
| Step 1 | windows of size C r about phi_{s_0}x_0 for EVERY s_0: \|(-l,l)\Sig\| <= om r is small compared with r, so Sig has full measure in each window; (S2) with del > 2Nr | correct; this is where the strong form "<= om r on the whole of (-l,l)" is needed |
| Step 2, bounds | horizontal differences: energy; vertical differences: path h_t, k_s, h_{t+a} through two crossing points of (S1) | correct IF Z has the same value at the crossing point along both orbits: **Issue 1** |
| Step 2, two orders of the flows | Theta_r = R_r^{-1}o R~_r exists by (S3), preserves the measure by (S2), \|Theta_r - id\| <= om: int (G o Theta_r)chi - int G chi -> 0 for G bounded in L^2; d_tY~^r = Y~^r x (g_r o R~_r), strong times weak convergence gives Y_t = Y x Y_s | correct |
| Step 2, equation and regularity | Y_s = -Y x Y_t, so Lap Y = -2Y_s x Y_t = -Y\|grad Y\|^2 weakly: weakly harmonic, W^{1,2}, right side a Jacobian: smooth by Wente / Helein; then conformal, i.e. holomorphic | correct |
| Step 2, injectivity of Y | int h(Y)\|Y_s\|^2 <= int h dA with the factor 1 needs that the window and its image under iota are disjoint (Lemma 0); then a.e. value at most once, open mapping, Moebius | correct (Lemma 0 should be quoted here, Issue 4) |
| Step 2, whole family | the set of Moebius maps with barycentre 0 on Q_1 is compact, so one correction M_r -> A_r^{-1}M_r works for all r | correct |
| Step 3 | p_{eta r} = p_r/eta + o(1) on S^2, uniformly in eta: 0 repelling, oo attracting, so p_r -> 0 or p_r -> oo for the whole family; p_r -> 0 gives c_{eta r} = c_r/eta(1+o(1)), but Z o R_r -> z_0 forces c_r -> 0 | correct; own derivation in C.2 |
| Step 3, end | a_{eta r}-a_r = o(\|b_r\|), geometric summation | correct |
| Step 4 | \|\|d_sz^r 1_{U_r}\|\|^2 <= pi N^2 (E2 and Lemma 0), weak limit 1_{B(0,N)} by cut-offs, hence strong; covering of B(0,N) | correct |
| Step 4, Z_phi not 0 | density theorem for the windows phi_{rs}psi_{rt}x_0 (first along phi, then along psi) | correct |
| 1.3 | equal discs rho = \|b_r\| = \|b'_{r'}\|(1+o(1)): possible because b_{eta r}/b_r -> eta uniformly; energies 2 x pi rho^2 fill the bound 2 pi rho^2, so W' meets W or iota W in a set of positive measure with t, t' in T_0 | correct |
| (1.6) | image of \|Z_phi\|^2mu has density <= 2 (E2) and = 2 at Z(x) for a.e. x (1.4) | correct; Z(M) must be read as the set where the density is 2 (Issue 4) |
| 1.4 | (d_phi + i d_psi)(f o Z) = 2(dbar f)(Z)conj(Z_phi); Var(1_{B_k}) finite; \|\|nu_k-nu\|\| -> 0 by (N) and dominated convergence; F_k - Cc nu_k entire with means O(1/R); F_k in L^2 forces nu_k(C) = 0 | correct, for measures without compact support, too |
| 1.5, cases (a), (b), (c) | in window coordinates: the set {eps(h_t(s)) = 1} has area >= 1/16 in case (a); its preimage under Theta_r has area >= 1/16-o(1) and lies over a t-interval of length 1/2+o(1), so its projection to the s-axis has length >= 1/8-o(1) >= 1/20; (c): the remaining t have measure >= 1/2-1/4-o(1) >= 1/5 | correct |
| 1.5, value at t = 0 | eps(k_s(0)) = eps(phi_s x_0) = -1 for s just before s_0, and t = 0 is no jump of eps on k_s for a.e. s | correct |
| 1.5, transversal measure | D_psi 1_{M_+} may be computed with orbit pieces of length h < r instead of 1 (invariance of mu); with (S2) this gives ds | correct |
| 1.5, lines stay in \|z^r\| < 8 | horizontal pieces: (1.4). Vertical pieces: (1.4) says nothing about d_tz along k_s, in particular not at the points of k_s outside of H | the claim is true, an argument is missing: **Issue 2** |
| 1.5, last lines | 1.3 for jump points psi_t(y), y = phi_s x_0 typical for a.e. s; at iota b the function 1_{M_+} jumps in the same direction | correct if J' contains only jumps of one direction: **Issue 3** |
| 1.6, points z_0 | \|nu\| <= (1/2pi)Z_*(\|D_phi 1_{M_+}\|+\|D_psi 1_{M_+}\|), so \|nu\|-a.e. point is Z(b) with b as in 1.5 on a typical phi- or psi-orbit; Lebesgue points of f (Besicovitch) | correct |
| 1.6, c_rho | slowly varying: c_{eta rho}/c_rho -> 1 uniformly, so c_{R rho} <= 2R^{1/2}c_rho and c_rho >= rho^{1/4} | correct (own computation) |
| (1.8) | (b_r/r)F(z_0+b_r zeta) = eps/d_sz^r at zeta = z^r(w); convergence in measure in w passes to zeta because \|d_sz^r\|^2 dw is equi-integrable and its image fills B(0,N) | correct |
| (C) | growth R^{3/2} in place of R: the part \|w\| > R is a constant plus O(R'R^{-1/2}); boundedness in measure on B(0,1) bounds the constants; Lebesgue point of f gives dbar F_oo = pi f(z_0)lam | correct |
| (A) | \|sig_{rho_k}\|(B(0,R)) = R Theta(R rho_k) <= R S(rho_k)c_{R rho_k} <= 4R^{3/2}t_k; for R rho_k > rho_0 the bound \|\|nu\|\|/rho_k is smaller because t_k >= c_{rho_k} >= rho_k^{1/4} | correct; excludes atoms, too |
| (B) | grad 1_P = kap lam, lam >= 0, constant direction: half plane; lam = (1/pi)H^1 on l; (1.7) at all scales puts 0 on l | correct |
| (C') and (1.9) | mean of 1/(y-w) over the disc; F_oo odd, lam even with respect to 0; lam(bd B(0,1)) = 0; Theta(rho)/c_rho -> 2/pi | correct |
| Conclusion | paper `pv-cauchy-structure`, Theorem 2: it treats the set X(nu) of the z with \|C_r nu(z)\| <= M + o(\|nu\|(B(z,r))/r), which contains all points with (1.9); part (a) gives finite upper density, part (b) the decomposition. Paper `cauchy-pv-zero-density`, Theorem 1 (h = 0): mu_0 = 0. | quoted correctly, hypotheses satisfied |

## C. Points that decide the validity, with my own derivation

**C.1 The two orders of the flows (Step 2).** Let G_r = g_r o R_r (bounded in L^2(Q_{2N})) and R~_r = R_r o Theta_r off a set V_r with |V_r| = o(1). Theta_r is injective and preserves the measure, as R_r and R~_r do. For chi in C_c(Q_N)
int (G_r o Theta_r)chi = int_{Theta_r(..)} G_r (chi o Theta_r^{-1}), and chi o Theta_r^{-1} -> chi uniformly, |V_r|^{1/2}||G_r||_2 -> 0. So both sequences have the same weak limit Y_s. As d_tY~^r = Y~^r x (g_r o R~_r) with Y~^r -> Y in L^2 and bounded, the products
converge weakly in L^1 to Y x Y_s. This needs (S2), (S3) only. What (S3) alone does NOT give is the strong convergence Y^r -> Y. Model: Theta = rotation by 90 degrees in every square of a grid of mesh om, Y^r = a function of t that oscillates with period om; then Y^r has no horizontal and
Y^r o Theta has no vertical derivative, but there is no strong limit. So crossings are essential, and one has to be able to compare the values of Z at them. ((S3) at one point x_0 and one scale does not give them; (S3) at a.e. point and all small scales does: Lemma R in Issue 1.)

**C.2 The pole (Step 3).** T_r := M_{r/2}M_r^{-1} -> (w -> 2w) as Moebius maps, so p_{r/2} = 2p_r + e_r in the spherical metric, e_r -> 0, and the same for r/eta, eta in [1/2,1]. Let U_0, U_oo be small discs about 0, oo. If p_{r_1} is not in U_0 for some r_1 with e_r < e(U_0,U_oo) for r <= r_1,
then after a bounded number of halvings p is in U_oo and stays there; by the statement for eta the same holds for all small r. So p_r -> oo, or p_r is in U_0 for all small r, for every U_0. In the second case M_r^{-1}(w) = a_r + c_r/(w-p_r) with finite a_r, and
Z o R_r(w) - Z o R_r(w') = c_r(1/w-1/w')(1+o(1)) on most of 1/4 < |w|, |w'| < 4. The left side tends to 0, because Z o R_r -> z_0 in C (here z_0 finite is used, that is, that typical orbits avoid oo), so c_r -> 0. But the comparison of the scales r and r/2 gives c_{r/2} = 2c_r(1+o(1)). Contradiction.

**C.3 The vertical lines in 1.5.** Notation of Lemma 1; R~_r(s,t) = psi_{rt}phi_{s_0+rs}x_0, z~^r = (Z o R~_r-z_0)/b_r, U~_r = {(s,t) in Q_{2N} : s in Sig, |z~^r| < N}. *Claim:* z~^r -> s+it in measure on Q_{2N}, and int int_{U~_r}|d_tz~^r-i|^2 ds dt -> 0.   (1.4')
*Proof.* Off a set V of measure o(1) z~^r = z^r o Theta_r and d_tz~^r = i(d_sz^r) o Theta_r, by (S3) and Z_psi = iZ_phi. So the first claim holds, and the integral over the part of U~_r where moreover Theta_r is in U_r is at most int int_{U_r}|d_sz^r-1|^2 -> 0. Let V' be the rest of U~_r; |V'| = o(1). Let
W = R_r(U_r). By (1.4) int_W|Z_phi|^2dmu = (pi N^2+o(1))|b_r|^2, the same for iota W, which is disjoint from W, and by (E2) int |Z_phi|^2 over all points with |Z-z_0| < N|b_r| is at most 2 pi N^2|b_r|^2. So the points outside of W and iota W contribute o(|b_r|^2). The set R~_r(V') has the measure
o(r^2), and on W and iota W the density |Z_phi|^2r^2/|b_r|^2 is equi-integrable (it tends to 1 in L^1). So int int_{V'}|d_tz~^r|^2 -> 0. QED
Hence for most s in (-1,1): z~^r(s,.) is within o(1) of s+it at some t_1 in (0,2), and as long as |z~^r| < 10 = N it differs from s+it by o(1); so |z~^r| < 4 on the whole piece 0 <= t <= 2. The same argument with (1.4) for the horizontal pieces.

## D. Issues with the text of every fix

**Issue 1 (to be fixed; Lemma 1, Step 2, and Definition 1, (S1)).** *Place:* "If s is in Sig, k_s meets h_t and h_{t+a} for most t ... so by (1.5) and Cauchy-Schwarz". At a common point y of h_t and k_s the value of Z is read along h_t and along k_s. By (E1) these are the values of two
different continuous functions; they agree for mu-a.e. y, but (S1) gives for a pair (s,t) only single points y, and the set of all these points may be a null set. This is not only a formality: if sig is a bijection of a null set of M (the identity elsewhere), then phi'_s = sig phi_s sig^{-1} is a flow with
phi'_s = phi_s a.e. for every s, all a.e. conditions are the same, but common points of orbits can be created in this way. So (S1), as written, depends on the choice of the flows on null sets, and "isomorphic" in the sense of Section 0 does not respect it.

*Fix A (short; enough if Section 3.9 is adapted).* Add to (S1): "For every null set N of M the common points psi_{t'}phi_s x = phi_{s'}psi_t x can be chosen outside of N (T, Sig, r_0 may depend on N)." In Step 2 add: "(S1) is used with the null set N of the y for which the continuous functions s -> Z(phi_s y) and
t -> Z(psi_t y) have different values at 0." In 3.9 nothing new has to be proved: in Lemma 8 let N(x,y) count only the (s,t) with s outside of a null set S_x that contains {s : phi_s x in N} and the s that are in no window of (S2) at a typical point of the orbit; so int h(y)N(x,y)dmu(y) =
int int h(psi_{-t}phi_s x)ds dt is true for this N (also a point that is needed there: for the full count it is not clear on null sets), the proof gives N_n -> N in L^1, and the crossings found for M are outside of the null set. (The same reading is needed in (P), where points of intersection are counted.)

*Fix B (the definition is not changed).* **Lemma R.** *Let (S2), (S3) hold at a.e. x, and let N be a null set. For a.e. x_0 and every l, as r -> 0, uniformly in |s_0| < l: for all (s,t) in (s_0-r,s_0+r) x (-r,r) but a set of area o(r^2) there are s', t', |s'-s|+|t'-t| = o(r), with psi_{t'}phi_s x_0 = phi_{s'}psi_t x_0 not in N.* So Step 2 is correct
as it stands if Lemma R is quoted instead of (S1), and (S1) is not needed for Theorem 1.

*Proof.* Fix om small; C are absolute constants. x_t = psi_t x_0, h_t, k_s as in Section 1; t is called the label of h_t. (S) can be used at x with T, Sig diminished by null sets: by (S2) the union of the h_t over a null set of labels is a null set, and (s,t) -> k_s(t) preserves the measure.
(0) *If B is a set of labels, then after removal of a null set from B mu(U_{a in B} h_a(J)) <= |J||B| for every interval J in (-l,l).* For a.e. a in B (S2) at x_a says that this is an equality for subsets of a+T(x_a,rho) and short J, for all small rho; by Vitali's theorem disjoint intervals (a_i-rho_i,a_i+rho_i) cover almost all of B with
sum 2rho_i <= |B|+eps, and all of B but a part of measure <= om(|B|+eps) is in the union of the a_i+T(x_{a_i},rho_i). Repeat this with the rest.
(1) Let G be a set of points at which (S) holds with l+1, om for all scales < r_*, such that x_0 is in G and 0 is a point of density of {t : x_t in G}; for a.e. x_0 there is such a G. Let 8r < r_*, 16r < del(x_0,l+1), r so small that x_t is in G for all |t| < 8r but a set of measure om r. Let T_0, Sig_0 belong to x_0 and the scale 8r,
J' = (s_0-8r,s_0+8r), B = (-8r,8r)\T_0 (diminished as in (0)), Y = U_{a in B}h_a(J'); so mu(Y) <= C om r^2. For s in Sig_0, |s-s_0| < r, and |v| < 8r but a set of measure 8om r: k_s(v) = h_t(s') with t = t(s,v) in T_0, |t-v|, |s'-s| <= 8om r; t and s' are unique by (S2), and (s,v) -> (s',t) preserves the measure.
(2) For every label t in T_0 with x_t in G use (S) at x_t with the scales r_j = 2^{-j}4r, j >= 0; the sets T_j(t) are diminished such that t+T_j(t) is in T_0 u B. Let Sig_*(t) be the intersection of the Sig_j(t); its complement in (-l,l) has a measure <= sum om r_j = 8om r.
(3) *Good v.* For s as in (1) let U(s) be the set of the |v| < r such that (i) t_1 = t(s,v), s_1 = s'(s,v) exist, x_{t_1} is in G and s_1 is in Sig_*(t_1); (ii) k_s(v) is not in N; (iii) for every rho <= 4r the set of the v' with |v'-v| < rho for which k_s(v') is in Y or t(s,v') does not exist has a measure <= om^{1/2}rho.
The set of the (s,v), |s-s_0| < r, |v| < r, with v not in U(s) has an area <= C om^{1/2}r^2: for (i) because (s,v) -> (s',t) preserves the measure, for (iii) by the maximal theorem in v. So |(-r,r)\U(s)| <= om^{1/4}r for all s but a set of measure C om^{1/4}r.
(4) *Let v in U(s), 0 < rho <= 2r. Then |t(s,v+tau)-t(s,v)-tau| <= 2om rho for all |tau| < rho but a set of measure 4om^{1/2}rho.* Choose j with rho <= r_j < 2rho. By (S3) at x_{t_1}, for all these tau but a set of measure om r_j, k_s(v+tau) = psi_tau phi_{s_1}x_{t_1} = h_a(s'') with a = t_1+tau', tau' in T_j(t_1), |tau'-tau|, |s''-s_1| <= om r_j. By (iii) for most
tau this point is not in Y, and it has a label t(s,v+tau) in T_0. So a is not in B, hence a is in T_0, and by (S2) at x_0 a = t(s,v+tau).
(5) Let v_1, v_2 be in U(s), rho = |v_1-v_2|. By (4) some v between them satisfies the inequality of (4) for v_1 and for v_2; so |t(s,v_2)-t(s,v_1)-(v_2-v_1)| <= 4om rho. Hence t(s,.) is bi-Lipschitz on U(s) with constants 1+-4om, and |t(s,U(s))| >= (1-4om)|U(s)|. As t(s,U(s)) is in (-r-8om r,r+8om r), it contains all |t| < r but a set of measure C om^{1/4}r. For t = t(s,v),
v in U(s), the point k_s(v) = h_t(s') is not in N, and |v-t|, |s'-s| <= 8om r. Now let om -> 0. QED
(Measurability of the sets G: they are projections of Borel sets up to complements, hence universally measurable.)

**Issue 2 (to be fixed; 1.5, "|z^r| < 8 on the parts that we used").** (1.4) controls d_sz^r on H; the vertical pieces in the cases (a), (b) are orbits k_s, which are not contained in H. *Text:* add to Lemma 1 the statement (1.4') of C.3 above with its proof: "for R~_r(s,t) = psi_{rt}phi_{s_0+rs}x_0 and z~^r = (Z o R~_r-z_0)/b_r also z~^r -> s+it in measure and
int int |d_tz~^r-i|^2 -> 0 over {s in Sig, |z~^r| < N}", and in 1.5 write "by (1.4) and (1.4') with N = 10".

**Issue 3 (to be fixed; 1.5, the set J').** For |nu|(Z(J')) >= (1/2pi)|D 1_{M_+}(J')| one needs that the jumps in the fibres over Z(J'), that is J' and iota J', do not cancel; if J' contains jumps of both directions, D(J' u iota J') = 2D(J')-D(J' n iota J'), and J' n iota J' is known to be empty only for points of H (Lemma 0). *Text:* "On each of the lines used take ONE
jump, the first one that has the direction of the total jump; let J' be the set of these points. So D_psi 1_{M_+} (or D_phi 1_{M_+}) has one sign on J' and, since 1_{M_+} jumps at iota b in the same direction as at b, on J' u iota J'; hence 2pi|nu|(Z(J')) >= |D(J' u iota J')| >= |D(J')| >= r/20-o(r)."

**Issue 4 (cosmetic, but needed for a precise statement).** (a) "Item" is used in all theorems and never defined. *Text after Definition 4:* "An *item* is a quadruple (M,iota,eps,Z): (M,iota) a flat surface with a half-turn that satisfies (N) and (P), eps a branch, Z an embedding in C. (Theorem 1 does not use (P).)" (b) Theorem 1: (N) is a condition
on (M,iota), not on eps: "Let (M,iota) be a flat surface with a half-turn that satisfies (N), eps a branch, Z an embedding in C." (c) (0.1), "a.e. off Z(M)": Z may map a null set of M onto a set of positive area. *Text:* "Z(M) is the set, unique up to area 0, on which the image of |Z_phi|^2mu has the density 2, see (1.6)."
(d) Step 2, before "int h(Y)|Y_s|^2 <= int h dA": write "By (E2), Lemma 0 (the window and its image under iota are disjoint and contribute equally; this gives the factor 1 in place of 2) and lower semicontinuity". Without Lemma 0 only Y at most 2-to-1 would follow. (e) 1.6: "item (2) of the sheet, in the form for points with (1.9)" is
Theorem 2 of the paper `pv-cauchy-structure` with the set X(nu), M = 0; quote it.

**Issue 5 (first page).** (a) "Compact flat surfaces, glued from polygons by translations and half-turns, are examples" of *planar* surfaces only if they are spheres; write "Compact flat surfaces of genus 0". (b) The list of the three things omits (N); without it Theorem 1 is false (M = C x {1,-1}, or the cylinder of one arc, where nu(C) = 1). Add
"(4) *no ends*: M is exhausted by sets of finite area with small boundary". (c) After "Why no condition refers to nu" add: "The equation C(nu) = 0 is the condition that the orbits are straight also where eps jumps. For g dx on the line with real g in C^1_c(R) of mean 0 all other conditions hold, with orbits of phi that are bent at the line."

## E. Statements quoted from other parts; black boxes

*Black boxes of Theorem 1.* Hersch's lemma (measures on S^2 without atoms) and the regularity of W^{1,2} maps with Lap Y = -2Y_s x Y_t: used correctly. [Q] = targets/cauchy-transform-zero-3, Section 3: I compared the text; the changes (growth R^{3/2}, t_k = c_{rho_k}, no hypothesis that F has no approximate limit, because (1.7) replaces it) are
carried out correctly in 1.6. Items (1), (2) of the sheet: statements checked in the papers `cauchy-pv-zero-density` (Theorem 1) and `pv-cauchy-structure` (Theorem 2, set X(nu)); their proofs were not checked here.
*Section 1 uses nothing from Sections 2 to 5.* (P) and the last sentence of (S3) are not used.
*Quotations of Section 1 in other parts, statement only:* 3.12 and Lemma 9 quote (1.6), 1.3 and Lemma 0 correctly; 5.2 "without cancellation (1.3)" is correct (at b and iota b the jumps have the same direction, and other points with the same image do not exist); 5.3 uses Lemma 1 for two embeddings with the same maps R_r: correct, since R_r
does not depend on Z. 3.9 proves (S1) by counting typical pairs, which gives the stronger form in Issue 1, Fix A.
*Not checked:* Sections 2 to 5 (other readers), the proofs of the black boxes.
*Numerical test* (12:19 PT): two straight arcs with complex end points, F = c/rho: |nu(C)| = 10^{-8}, |Cc nu - F| < 5*10^{-8} off the arcs, C_r nu(x) -> 0 at points of the arcs; with the sign of F changed in a disc the formula holds again, C(nu') = 0 on the circle, while the part of nu' on the circle alone has |C| = |F| there.

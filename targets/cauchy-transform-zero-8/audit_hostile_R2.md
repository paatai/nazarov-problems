Curated by Paata Ivanisvili

# Hostile audit of N054 (complex measures), part R2: Sections 2.1 to 3.7 of constructor_1.md

Text audited: EX/n054_C1_audit_version/constructor_1.md, md5 e88b76388b3f6f3800eb357dadef4e21 (checked).
Started: Wednesday 30 December 2026, 12:02 PT. Finished: Wednesday 30 December 2026, 12:16 PT. No other report on this text was read (not COMMENTS_FROM_B.md either).
Sources read: sheet N054 (version of 30 December, 12:00 PT), [M3] Sections 1, 3, 5, [Q] Sections 1 and 3. Programs: folder n054_C1_R2_audit_code/ (lines_test.py, shear_test.py, outputs).

## 0. Verdict: VALID WITH FIXES (no statement of 2.1 to 3.7 is false; two small gaps, both repaired in Section 2 with exact text)

| statement | verdict |
|---|---|
| 2.1 Lemma 2 (a) sweeping, (b), (c) | VALID |
| 2.2 Lemma 3 (approximation in total variation, increasing sets) | VALID |
| 2.3 directions, 2.4 lines of F_n | VALID (wrong cross reference) |
| 3.1 good points, (3.1) for all rho | VALID |
| 3.2 boxes, bridges; Lemma 4 | VALID, precision F4 |
| 3.3 parallel lines, bundles | VALID WITH FIXES (G1: bundles have to be cut into intervals; |BB| >= 3) |
| 3.4 Proposition 1 (T_n, L_n, Z_n, (3.2)) | VALID (with the bundles of G1) |
| 3.5 Lemma 5, (3.3) | VALID WITH FIXES (G2: v itself is k-good for infinitely many n) |
| 3.6 Lemma 6, (3.4), rho~ in {0,1} | VALID WITH FIXES (G2, precisions F1, F2, F3) |
| 3.7 all but countably many directions | VALID, precision F5 (one subsequence for phi and psi) |

What depends on G1, G2: 3.4-3.6, then 3.8-3.11. With the exact texts below nothing else has to be changed in 2.1-3.7. For R3: in 3.9 and 3.11 the lines v_0,...,v_p and v_1, v_2 have to be k-good for the same infinitely many n (G2, last lines).

## 1. Step - what I checked - result

(Every line of 2.1 to 3.7 was re-derived; two passes. The numbers G, F refer to Section 2.)

| step | what I checked | result |
|---|---|---|
| Lemma 2 (a) | support and mass of lam_L, energy identity, kernel bound, sweeping out of O = {u < -5L/2} (O open because u is usc; irregular boundary points are polar; potentials agree q.e. off O, so gradients agree a.e. off O, also on the part of bd O of positive area), energy of the swept measure | ok |
| Lemma 2 (b) | choice of K, R, L; {W_j <= 9/10}; W~_j = 1 on {W_j > 0} (constant log 32 <= 2L); W_j -> 1 a.e. by the choice of L_j | ok |
| Lemma 2 (c) | all four limits | ok |
| Lemma 3 | against [M3], Section 5, Steps 1-7 with J = 0; increasing sets | ok |
| 2.3, 2.4 | countable exceptions; Poincare recurrence and Poincare-Bendixson; flux 2 pi (Re nu_n)^{+-}; behaviour at oo | ok (wrong cross reference: 3.7, not 3.5) |
| 3.1 | blow-ups, Egorov, weak type estimate, (3.1) for all rho | ok |
| 3.2 | boxes, fluxes through the sides, lenses and bridges | ok |
| Lemma 4 | five exceptional sets of flux C om | ok |
| 3.3 | equivalence relation, 3|BB|-6, bundles as intervals | small gap (G1), repaired |
| Prop. 1 | T_n (finitely many bundles, limits of end points), L_n (Cauchy, W_{j,n}, c_j), Z_n (lines of psi^n between neighbours), (3.2) | ok |
| Lemma 5, (3.3) | Helly, maximal theorem, Cauchy's theorem with signs | small gap (G2), repaired |
| Lemma 6 | good and other lines, exit from G, injectivity | ok, with F1, F2, F3 |
| 3.7 | divergence-free fields, wedge product, countability, common subsequence for phi and psi | ok, with F5 |

## 2. Issues (gap / to be fixed / cosmetic), exact text of the fixes

**Fatal: none. No statement of 2.1-3.7 is false.** Two small gaps (G1, G2), both repaired here; F1-F5 are precisions; the rest is cosmetic.

**G1 (3.3, bundles are intervals; used in 3.4, 3.5, 3.11).** "We divide the classes further according to the sides ... a bundle has an interval of starting points" is not correct as written: lines of one class can leave s^+ near its left end and near its right end, run around the box on both sides and enter the same side of Q_{b'}, while the lines in the middle of s^+ go to another box. Then "class + sides" is not an interval, and the domain between two such lines contains boxes. *Exact text (replaces the end of 3.3 from "So the lines of one class"):*
 "The boxes are taken so small that |BB| >= 3. Consider finitely many lines of one class in their cyclic order on bd Q_b, and the regions of S^2 minus (Q_b, Q_{b'} and these lines). At most one region contains a box, since two lines that separate two such regions would not be parallel; as |BB| >= 3, exactly one does. So the class has a natural linear order, and for e < e'' in it D(e,e'') contains exactly those k-good lines e' that belong to the class and satisfy e < e' < e''.
 Along this order the exit points run through bd Q_b, and the entrance points through bd Q_{b'}, by less than one turn. So the exit side changes at most twice between s^+ and s^-, and so does the entrance side. We cut the class at these at most four places; the pieces are the *bundles*, N_k <= 15|BB|. For e, e' in one bundle D(e,e') meets bd Q_b and bd Q_{b'} only in the parts of one side between the exits (entrances), and every k-good line that leaves Q_b there belongs to the bundle. With the order of Lemma 4 a bundle has an interval of starting points on one side of Gam_b^n and an interval of end points."
 (|BB| >= 3 is possible: |nu| has no atoms.) All later uses of the bundles need just this.

**G2 (Lemma 5; used in "Transport", 3.6, 3.9, 3.11).** In (3.3) and in Lemma 6 the line e_n(v) itself must be k-good. Lemma 5 says this only for most v' near v, and since the exceptional sets for different n converge only weakly, it does not follow for a fixed v and all large n. *Exact addition to Lemma 5:* "Moreover, for a.e. v and k >= k(v), v is k-good for infinitely many n of the subsequence. *Proof.* The set of the v that are k-good only for finitely many n is the lower limit of the sets N_{k,n} of the v that are not k-good for n; by Fatou's lemma its measure is <= liminf |N_{k,n}| <= C om. As sum_k 2^{-k} < oo, the claim follows. In what follows n runs through these n." This is enough, since (3.4) and all later conclusions are statements on limits.
 For several lines at once (v_0,...,v_p in 3.9, v_1, v_2 in 3.11) apply the same argument to the union of the exceptional sets of the point x_0 (for bounded p). *R3 should check that 3.9 and 3.11 use only infinitely many n.*

**F1 (Lemma 6, "Lebesgue point of Z_s in L^2(ds dv)").** Z_s is square integrable only in the spherical metric (lines near (s_0,v_0) may run far away), so this is not defined as it stands. *Exact text:* "Let z_0 = Z(s_0,v_0) be finite, F(z_0) not 0, and let Z and Z_s = 1/F(Z) be approximately continuous at (s_0,v_0). By (3.2) int int_{Z in G}|Z_s|^2ds dv <= area(G), and the same holds for Z_n. For fixed r the functions d_sZ_n 1_{Z_n in G} are bounded in L^2 and converge in measure, so the integral of |1/F_n(Z_n)-1/F(z_0)| over {|s-s_0| < Cr, |v-v_0| < 2r, Z_n in G} has an upper limit
 <= int int_{Z in closure of G}|Z_s-1/F(z_0)|ds dv <= del C r^2+(o(r^2))^{1/2}(C area(G))^{1/2}+o(r^2) for every del > 0, that is, o(r^2)."
**F2 (Lemma 6, the set N).** The bad lines have to be counted with multiplicity, because a line that is not good may pass D^_n(v_0,v_0+2r) several times. *Addition:* "Every piece of an F_n-line in D^_n(v_0,v_0+2r) that is not part of a k-good line starts on K^n between the two lines (not k-good), or at a charge in D^_n, or enters through a bridge; so these pieces have together a flux <= C Lam_n <= C om'r. A line k_a that reaches the other side cuts D^_n into two parts, and F_n-lines cross it only in one direction; so a piece meets it at most once, and since da = ds along the piece, it spends at most the time 2r in the union of these k_a, |a| < r."
**F3 (Lemma 6, last step).** |F|^2 is not locally integrable, so Lebesgue points of rho~|F|^2 make no sense at once, and "the lines that stay in A_j" depend on n. *Addition:* "Let th_j(v) in [0,1] be a weak limit of the indicator functions of the lines that stay in A_{j,n}; int(1-th_j)dv <= C e_j, and by the proof of (3.2) Z_*(th_j ds dv) <= |F|^2 1_{A_j}dA, which is in L^1. If two typical points had the same image z_0, choose j with th_j > 3/4 at both and z_0 a Lebesgue point of |F|^2 1_{A_j}; by (3.4) the images of two disjoint neighbourhoods have together the density >= (3/2)|F(z_0)|^2(1-o(1)) at z_0, a contradiction. In the same way rho~ >= th_j(v_0) for all j, so rho~ = 1 at a.e. image point."
**F4 (3.2, "if K fills Gam_b well enough").** *Addition:* "The centres x_b are taken in a compact set K' in K, |nu|(K\K') <= om, on which |nu|(B(x,rho)) = 2|g(x)|rho+o(rho) and H^1(Gam n B(x,rho)\K) = o(rho) uniformly, and rho is small depending on k, M, c_0 [so that the total length of the gaps is <= c om c_0^2 M^{-2} rho] and, for 3.4, on the integrals of |F|^2 over the sets {W_i > 0} of Lemma 2(b), i <= k." Then n is taken large depending on the boxes (lambda small).
**F5 (3.7, phi and psi).** The psi-lines for theta are the phi-lines for theta-pi/2, and both must be used with the same subsequence of n. *Addition:* "For every theta in [0,pi/2) outside of the first countable set choose one subsequence for both directions theta, theta-pi/2, and define Y_theta, Y_{theta-pi/2} with it. The proof shows |Y_1 n Y_2| = 0 for any two different directions mod pi and any choice of the subsequences; so at most countably many of all these sets have positive measure."

**Cosmetic.** 2.2: q_n has *at most* simple poles at the end points (P_n may vanish there). 2.3: "A second countable set is excluded in 3.5" should be 3.7. 3.4: in "up to C om and a set of measure C om" the set has measure C(om+e_{j(k)}), j(k) -> oo. 3.5: Lam_n(v,.) is defined at the k-good points and extended as a monotone function; v+-r in Lemma 5 means the nearest k-good points outside. (3.3): lam_v = -Im g(x)/Re g(x) on both sides (checked by Cauchy's theorem and numerically). 3.4: lines that end at oo (flux 2 pi|Re m_n| -> 0) have no T_n.

## 3. The points that decide, own derivation

**D1 (Lemma 2(a), sweeping).** O = {u < -5L/2} is open (u is upper semicontinuous) and lies in B(0,5R). v = pot(sig_2)-pot(sig_2') = -int G_O(w,.)dsig_2(w) vanishes at every point of C\O except irregular boundary points of O, a polar set. v is in W^{1,p}_loc, p < 2, so grad v = 0 a.e. on {v = 0}, hence Cc sig_2 = Cc sig_2' a.e. on C\O, *also on bd O, which can have positive area* (sig with dense atoms), and {u > -2L} is in C\O. On bd O u >= -5L/2, and pot(lam') >= pot(|sig_2|) >= pot(|sig|) there, so int(-u_{lam'})dlam' <= (5L/2)||sig||.
 With int_{B(0,10R)}dA/(|z-w||z-w'|) <= C(1+log(16R/|w-w'|)) this is the bound C L||sig||. The rest is Green's formula for u_L = max(u,-2L) and Cauchy-Schwarz on {-2L <= u <= -L}. Correct, with absolute constants.

**D2 (3.1-3.4, order of the choices).** For every k: (1) K(k), Gam, M, c_0 and uniform limits (Egorov, Lusin); (2) K' (F4); (3) box sizes, small depending on k, M, c_0, on |BB| >= 3 and on int |F|^2 over sets of small area in {W_i > 0}, i <= k; (4) the finitely many boxes and good positions of their sides; (5) n large: ||F_n-F|| in L^1 of the sides, lambda, K^n, bridges. Then for j = 1,2,...: the level c_j in (1/4,3/4) and a subsequence; then the diagonal subsequence over j, k; then the limits of the finitely many end points of the bundles of level k. No circle: the boxes do not depend on c_j (use {W_i > 0}, not A_i), and all constants C depend only on ||nu||.
 Fluxes that are thrown away at level k: starts or ends outside of the boxes or off K^n (<= 2 pi(om+om+lambda+2^{-n})+C om), lines to or from oo (2 pi|Re m_n|), wrong direction through s^+- (<= om^2c_0rho_b per box), vertical sides (<= 8 kap rho_b pi M <= C om c_0rho_b), bridges (<= C om|nu|(Q_b)); as |nu|(Q_b) >= c c_0rho_b, the sum is <= C om. This is Lemma 4.

**D3 (3.3).** S^2 minus (two disjoint discs and two disjoint arcs between them) has exactly two components. For three lines with the regions D_12, D_23, D_31 the relation "one of the two sides contains no box" is transitive. Euler: a plane graph on |BB| >= 3 vertices without loops and without faces of degree 2 has at most 3|BB|-6 edges, also if it is not connected. Loops do not occur, since good lines run from a source to a sink. With G1 the bundles are intervals.

**D4 (Lemma 6).** On D^_n(v_0,v_0+2r) (a,t) and (s,v) are two systems of flat coordinates, ds dv = da dt = |F_n|^2dA. (a,t) -> k_a(t) is injective for 0 < t < 3r/2 because k_a stays to the left of e_n(v_0). Good points: L^1-convergence of d_sZ_n (F1). Bad points N: |N| <= C om'r^2 (F2), area(image of N) <= 4|N|/|F(z_0)|^2+o(r^2) because the image lies in G and F_n is close to F(z_0) in G off a set of area o(r^2); Cauchy-Schwarz gives int_N|F_n|^{-1} <= (C om'+o(1))r^2. So (3.4) holds; the choice of C_2 (> 5/|F(z_0)|) is not circular, since the bound for int|1/F_n-1/F(z_0)| up to the exit does not depend on whether there is an exit.

**D5 (3.7).** div conj(G) = 2 Re dbar G for G = e^{i theta}F, so the fields of all lines and of the limit lines have the same divergence -2 pi Re(e^{i theta}nu) tested against f; the difference 1_Y conj(G) is divergence free in L^1_loc and has a stream function p with |grad p| = 1_Y|F|. W_j arctan p_1 and W~_j arctan p_2 are in W^{1,2} because |F| is in L^2({W_j > 0}), L^2({W~_j > 0}); the wedge product has integral 0; on {W_j > 0} dW~_j = 0 a.e. The only remaining term is <= (pi/2)int|grad W_j||F| <= C e_j. With W_j -> 1 a.e. and Fatou |Y_1 n Y_2| = 0. The W_j do not depend on theta. Pairwise a.e. disjoint sets of positive area are countably many. Correct and complete; with F5 also for the pair phi, psi.

## 4. Tests on explicit solutions

(a) *Real solutions with total mass 0:* F = 2 sinh((b_1-b_2)/2), b_i = int_{E_i}dw/(z-w), |E_1| = |E_2|, E_i in R; nu = +-(2/pi)cosh(pv b/2)dx on E_1 (+), E_2 (-). Generation j of a fat Cantor set: 2^{j+1} intervals, F^2 rational; j = 0 is the case of two arcs. Lines of e^{i theta}F by integration (`n054_C1_R2_audit_code/lines_test.py`), theta = 0.35 and 1.10:
 all lines start on E_1 and end on E_2; int L_n dv / int|F_n|^2dA = 1.0000 (+-1e-4) for j = 0,...,5 (values 112.81, 59.02, 44.04, 38.30, 35.78, 34.59), so the lines cover {F not 0} without loss, uniformly in j; max L_n stays bounded (5.35; 11.1); the end points have the flux distribution of E_2 (Kolmogorov distance <= 0.002, the grid error). This confirms 2.4, "T preserves the measure", L_n -> L without loss of mass, and 3.7. For theta = pi/2 Re(e^{i theta}nu) = 0, there are no lines and Y_theta = {F not 0}: exceptional directions do occur, so "all but countably many" cannot be replaced by "all".
(b) *(3.3), (3.4):* `shear_test.py`, generation 2: (Z(s_0,v_0+b)-Z(s_0,v_0))F/b = lam+i with lam = -tan theta to 3 digits, on both sides of E, at two times. So lam = -Im g/Re g with the convention "v_0+b to the left".
(c) *Change of the sign in a domain G* (F' = sig F, sig = -1 in G, G disjoint from supp nu): the lines of F' are the lines of F, cut at bd G and reversed in G; all statements of 2.4-3.7 hold with the same exceptional directions, except for countably many theta with Re(e^{i theta}g') = 0 on a part of bd G. (This is the simplest solution with several pieces.)
(d) *Peaks at a point:* sig with atoms in Lemma 2(a): sig = del_0, {u > -2L} = {|z| > 16R e^{-2L}}, int|z|^{-2} = 2 pi(2L-log 8): the bound C_1L is sharp in its order.

## 5. Statements quoted from other parts and black boxes used here

Sheet item (2) (nu = g H^1|_E, E countably rectifiable): quoted correctly. [Q], Section 3, last step: the blow-ups F_r -> -+i pi g/tau in L^1_loc are proved there (part "=>" of Theorem 1(a)); correct. [M3], Section 5, Steps 1-7 with J = 0: K in K' = finitely many arcs, nu_3 on K' and short segments, ||nu_3-nu|| <= 14 eps, no atoms; correct, and the sets K can be increased as described (compact sets at positive distance, shortened arcs). (T1) (Mattila-Melnikov, for arbitrary complex measures on finite unions of C^1 arcs): correct. Fuglede: the exceptional families of modulus 0 have flux 0, since flux <= ||rho||_2||F_n||_{L^2(B)} for admissible rho, and F_n is in L^2_loc; W_{j,n} is defined by potentials, that is, precisely represented at every point, so the values at the end points of the lines are the right ones.
First page and Section 0: what is said about lines, flux and "all but countably many directions" agrees with what 2.1-3.7 prove. Used later: 3.8, 3.10 (N) use 2.1(b), 3.4, 3.6, 3.7 as stated; 3.9 and 3.11 use Lemma 5 and (3.3) for several lines at once (see G2); 5.3 uses the choice of L_j in 2.1(b) as stated.


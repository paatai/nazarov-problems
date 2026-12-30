Curated by Paata Ivanisvili

# N054, constructor_1: hostile audit, part R3 (Sections 3.8 to 3.12 and 5.1)

Text audited: EX/n054_C1_audit_version/constructor_1.md, md5 e88b76388b3f6f3800eb357dadef4e21 (checked).
Started 12:03 PT, 30 December 2026. Statements of Sections 2 to 3.7 are used as given (reader R2). No other report on this text was opened.

## Verdict table (updated as the work goes on)

| statement | place | verdict |
|---|---|---|
| surface M of a solution, Lemma 7 | 3.8 | VALID WITH FIXES (issue 1) |
| condition (S) for the limit surface, Lemma 8 | 3.9 | GAP in (S2) (issue 2) and small gap in the counting formula of Lemma 8 (issue 12), both repaired; flux part of (S3) must be restated (issue 10); then VALID WITH FIXES (2 to 5, 10, 12) |
| embedding, branch | 3.10 | VALID (a factor 2 in Var is wrong, harmless) |
| (N) | 3.10 | VALID WITH FIXES (issue 7) |
| (P), in the form "for all l, m, for a.e. (x_1,...,x_m)" | 3.10 | VALID WITH FIXES (quantifiers in Def. 4; issue 8: periodic orbits; issue 12: what a crossing is) |
| Lemma 9: the flows are determined by F², (a) to (e) | 3.11 | (a), (b), (d), (e) VALID; (c) VALID WITH FIXES (issue 9) |
| uniqueness | 3.12 | VALID |
| Theorem 4 (a) | 5.1 | VALID WITH FIXES (issue 11: the direction in the last sentence) |

## Log
- 12:03 PT, 30 December 2026: skeleton.
- 12:33 PT: whole text read once; Section 3.8 checked and saved below. 3.9 not yet checked.
- 12:37 to 12:45 PT: 3.9, 3.10, 3.11, 3.12, 5.1 saved one after the other.
- 12:55 PT: second pass over my own repairs: proof in issue 10 corrected, issue 12 (what a crossing is) added.
- 12:58 PT: tests, deciding points, issue list and closing paragraphs saved. Audit finished.

---
## 3.8 The surface M of a solution, Lemma 7

| step | what I checked | result |
|---|---|---|
| M, mu, iota | mu = |F|² dA is sigma-finite (F finite a.e.), without atoms; iota has no fixed points | ok |
| L(v) > 0 a.e. | needed for "lengths do not tend to 0". Z(.,v) is continuous, Z(0,v) = x with Re g(x) > 0, Z(L,v) = y with Re g(y) < 0; so x ≠ y and L(v) > 0. Not said in the text | ok (add the sentence) |
| return map | sigma T^{-1} sigma' T (sigma, sigma' = change of the side on V, V^-; dv = pi|Re g|ds is the same on both sides) is a measure preserving bijection of V, |V| < oo; recurrence to {L > 1/k} gives infinite total length in both time directions | ok |
| phi is a flow, preserves mu | special flow over the return map with roof L(v)+L(v'), mu = ds dv in the coordinates of 3.7 | ok |
| iota phi_s = phi_{-s} iota | checked at the ends, too: (v,1) goes to (v',-1), and in the inverse direction (v,-1) comes from (v',1) | ok |
| S_n | F_n^+ = -F_n^- on gam^n; a line that arrives at y from above on the sheet + continues below on the sheet -, backwards on the F_n-line that ends at y from below: the same rule as in M | ok |
| Lemma 7, Z_n^{-1} -> Z^{-1} | **imprecise as written, see issue 1** | fix below |
| Lemma 7, compositions | g_n o f_n -> g o f in measure: the images of mu_n under f_n have uniformly integrable densities on A_{j,n} | ok |
| Lemma 7, uniform in s | Fatou for the integrals of |d_s Z_n|² over bounded s, then Hoelder; subsequence depends on x, as stated | ok |

**Issue 1 (to be fixed, not fatal).** In the proof of Lemma 7 the index j is fixed, and "the other lines" (those that do not stay in A_{j,n}) have a flux <= C e_j. This does not tend to 0 for fixed j, and the measure of {Z_n in A_{j,n}} on them is not shown to be small: A_j grows with j, so e_j small does not help by itself. *Exact fix (two indices):* fix j, let j' > j. On the lines that stay in A_{j',n} one has G(Z_n) -> G(Z) in measure and 1_{A_{j,n}}(Z_n) -> 1_{A_j}(Z) in measure [W_{j,n} -> W_j in L^1, |{W_j = c_j}| = 0, uniformly integrable densities]. The total measure of {Z_n in A_{j,n}} is int_{A_{j,n}}|F_n|²dA -> int_{A_j}|F|²dA = |{Z in A_j}| by 3.7. Hence the measure of the part of {Z_n in A_{j,n}} on the lines that do not stay in A_{j',n} has a limsup at most |{(s,v): Z(s,v) in A_j, v in N_{j'}}| with |N_{j'}| <= C e_{j'}. For fixed j this tends to 0 as j' -> oo, because |{Z in A_j}| is finite. 3.7 is used here in an essential way (it excludes long lines of small flux).

**Verdict 3.8 and Lemma 7: VALID WITH FIXES** (issue 1; the sentence on L(v) > 0).

---
## 3.9 Condition (S) for the limit surface (saved 12:37 PT)

**Order of quantifiers** (Definition 1: a.e. x; all l, om; then r_0(x,l,om); then for every r < r_0 sets T, Sig with (S1)-(S3); del depends on x, l only). In 3.9: x_0, l, om_1 -> k with C(p+1)om_k^{1/2} < om_1 -> r small -> n -> oo at fixed r. T, Sig may depend on r. del < min L(v_i), i <= p, depends on x_0, l only. The order is the right one, for all three parts and for both roles.

| step | what I checked | result |
|---|---|---|
| near y_i | a.e. y is in K(k) for all large k and a density point (Borel-Cantelli in k); for fixed r and n -> oo the means of F_n - F tend to 0; bridges: (M/th)*(length of Gam in B(y_i,Cr) outside K^n) = o(r); -F^- = F^+ | ok |
| slits | F_n-length of an arc of gam^n is pi|nu_n|(arc), as C(nu_n) = 0; so slits in the strips have length <= C Lam_n | ok |
| T_n, Sig_n | needs that x_0 itself is on a k-good line and not blocked at the scale r, for infinitely many n. **Not said** | issue 3 |
| (S1), (S3) in S_n | Cauchy; along k_s the phi-flux is dt, so t -> t' preserves the measure for each s: sections are controlled for every s in Sig_n, not only on average | ok, with issue 5 |
| (S2) in S_n | I meets at most two consecutive lines, which are in different sheets | ok |
| (S2) in M, "R is injective" | **gap, issue 2** | repaired |
| (S3) in M | Theta_n -> Theta through the joint limit law of ((s,t),Theta_n(s,t)), which lives on {R~(s,t) = R(s',t')}; Fatou for the sections | ok after issue 2 |
| Lemma 8 | needs (S2) of M (proved before, no circle); the L^1 convergence has to be done jointly in (x,y) | issue 4 |
| (S1) in M | reverse Fatou for T = limsup T_n, Fatou along the n with t in T_n; limits of crossing parameters | ok |

**Issue 2 (GAP, repaired).** The text concludes from (3.3) that for t != t' in T the lines v_i(t), v_i(t') are different. In the limit n -> oo (3.3) gives the flux distance at the time b only for a.e. b: for fixed t the n with t in T_n and those with t' in T_n may be different infinite sets. "For every t, for a.e. t'" does not give injectivity (T could be paired by a map t -> t'(t)). The same for R~ on (I n Sig) x (-r,r).
*Repair.* (a) Let chi be a weak limit of 1_{T_n} on (-r,r); int(1-chi) <= om_1 r. In S_n t -> v_0^n(t) is injective on T_n and maps dt to dv_n. As v_0^n(t) -> v_0(t) in measure, int chi h(v_0(t))dt <= int h dv for h >= 0. (b) Put T' = {chi > 1/2}; |(-r,r)\T'| <= 2om_1 r, and a.e. t in T' lies in T_n for infinitely many n. (c) By (3.3) at all scales t -> v_0(t) has the approximate derivative +-1 at a.e. t in T' (this needs only a.e. b). The area formula for approximately differentiable functions gives (v_0)_*(dt on T') = m(v)dv, m(v) = number of the t in T' (minus a null set) with v_0(t) = v. By (a), m <= 1/chi < 2, so m <= 1 a.e. (d) If h_t and h_{t'} have a point with parameters in I in common, they agree on an interval of parameters; so the t in T' that have a partner form a null set, and we remove it. So R is injective on I x T', exactly, and preserves the measure. For i >= 1 v_0 -> v_i is a bijection. The same proof works for R~, with Sig' = {chi_Sig > 1/2}, |(-l,l)\Sig'| <= 2om_1 r, the lines of psi, and k_s in place of h_t in (d).
(For R~ use (a) in two dimensions: R~_n is injective on (I n Sig_n) x (-r,r), because in the strip k_s^n crosses h_0^n always from the right to the left, hence once; so (R~)_*(chi_Sig ds dt) <= mu.)

**Issue 3 (to be fixed): the base point x_0** (12:38 PT). |(-r,r)\T_n| <= om_1 r is false for those n for which x_0 lies on a line that is not k-good, or for which psi^n_t x_0, |t| < 2r, meets a slit. *Fix.* Fix k, l and r_j = 2^{-j}. Let G_n be the set of the x in M whose orbits under phi^n, psi^n run through k-good lines for |s|,|t| <= l, and X_{n,j} the set of the x for which one of these orbits meets a slit (charge outside K^n, bridge) at a time <= 2r_j. Then limsup_n mu(B\G_n) <= del_k(B) -> 0 as k -> oo for mu(B) < oo [bad lines have a flux <= C om; their measure in A_{j,n} is small by 3.7 as in issue 1; add l times the flux], and mu(X_{n,j}) <= C om r_j. Let chi, e_j be weak limits of the indicator functions of G_n, X_{n,j} (diagonal subsequence). Then int_B(1-chi) <= del_k(B) and sum_j int e_j < oo, so e_j -> 0 a.e. Hence for a.e. x_0 with chi(x_0) > 0 there is j(x_0) such that for every j >= j(x_0) x_0 is in G_n\X_{n,j} for infinitely many n. For a.e. x_0 this holds for infinitely many k. In 3.9 n has to run through this set of indices, which may depend on r; nothing else changes. (Separate statements "good for infinitely many n" and "not blocked for infinitely many n" would not be enough.)

**Issue 4 (to be fixed): Lemma 8.** For a fixed x the map of S_n need not be injective up to a small part for all large n (issue 3), so a common subsequence for a.e. (x,y) does not follow as written. *Fix:* prove N_n -> N in L^1(Y x Y') for sets of finite measure. Divide [-l,l]^2 into windows B of size r x del'. For n large, N_n^B(x,.) <= 1 outside of a set of measure C om'r del' in y, for all x outside of a set of measure C om r (for this window). Summed over the C l²/(r del') windows both errors are <= C_l om', and om' -> 0 with k. By Lemma 7 N_n^B -> N^B weakly on Y x Y', and N^B is an indicator function up to the same errors; a weak limit of indicator functions that is an indicator function is a strong limit. So N_n -> N in measure on Y x Y', and a subsequence converges a.e. The parameters converge because r, del' are arbitrarily small.

**Issue 5 (cosmetic):** the extreme orbits of the strip should be taken with r < |t| < (1+om_1)r (Lemma 5 for 2r), so that k_s(t), |t| < r, stays between them; otherwise the flux bound mu(phi_{(0,1)}(P\H)) <= om r is not justified near t = +-r.

**Question of R1: crossing points outside of a given null set.** *Confirmed; 3.9 proves it, but the sentence is missing (and N(x,y) has to be read as in issue 12 below: crossings outside of a fixed null set O_*).* Let O be a null set of M. In Lemma 8 count only the (s,t) with phi_s x not in O: N^O(x,y). Then int h(y)N^O(x,y)dmu(y) = int int h(psi_{-t}phi_s x)1{phi_s x not in O}ds dt = int h N(x,.)dmu for a.e. x, because phi_s x is not in O for a.e. s. So N^O = N for a.e. (x,y): for a.e. pair *all* crossing points in the given time avoid O. As (psi_t x_0,phi_s x_0) is a typical pair for a.e. (x_0,s,t), the crossing points in (S1) can be taken outside of O, for most s (t), with the same sets T, Sig up to null sets. *Exact text to add to (S1):* "and for a given null set O these crossing points can be chosen outside of O (r_0, T, Sig may depend on O only through null sets of x, t, s)."

**Verdict 3.9: (S1), (S2), (S3) hold for M, for both roles, with the quantifiers of Definition 1, the flux part of (S3) in the corrected form of issue 10. VALID WITH FIXES 2 to 5, 10 and 12.**

---
## 3.10 Embedding, branch, (N), (P) (saved 12:41 PT)

| step | what I checked | result |
|---|---|---|
| (E1) | Z(.,v) absolutely continuous up to its ends (Prop. 1), continuous at the passages (both lines end at the point y), locally finitely many passages because the flux of the ends is finite; in the sheet -1 the line is run backwards, so Z_phi = eps/F(Z), Z_psi = i eps/F(Z) | ok |
| (E2), (E3), (0.1) | int_M h(Z)|Z_phi|²dmu = 2 int_{F not 0} h dA | ok |
| branch | jumps = passages; flux 2pi|Re g|ds at a point of E (two sides, one sheet each time). So Var_phi(eps) = 2pi int_E |Re g|ds; the text has a factor 2 too much. This also fits nu = (1/2pi)(D_phi+iD_psi)1_{M_+} | cosmetic (issue 6) |
| (N) | mu(A_j) = 2 int_{W_j > c_j}|F|² < oo, iota-invariant, 1_{A_j} -> 1; **absolute continuity of W_j(Z(.,v)): the argument with Fuglede's theorem is incomplete** | issue 7, repaired |
| (P), pairs | (x_i,x_j), (x_i, iota x_j) typical for i != j; (x_i,x_i), (x_i, iota x_i) through x_i = phi_a x' as in the text; different psi-segments cross a phi-segment at different parameters, so the order is kept for large n | ok |
| (P), quantifiers | see below | the corrected form is proved |
| (P), periodic orbits | not treated | issue 8, repaired |

**Issue 7 (small gap, repaired).** Fuglede gives a Borel function rho in L²(C) with int_gam rho|dz| = oo for every curve gam on which W_j is not absolutely continuous. For the lines of F one only knows int rho(Z)|Z_s|1_{W~_j(Z)>0} ds < oo for a.e. v, because F is in L² only on {W~_j > 0}. The part of a line outside of {W~_j > 0} may carry int rho = oo; one would have to exclude that W_j(Z(.,v)) jumps between 0 and {W_j > 0} without passing through {0 < W_j < W~_j}, and {W~_j > 0} is not open. *Repair (no Fuglede for the limit lines).* For F_n there is no problem: |F_n|² = |q_n| is locally integrable (simple poles). So with A~_{j,n} = {W_{j,n} > c} x {1,-1}: int_0^1[Var_{phi^n}+Var_{psi^n}](1_{A~_{j,n}})dc <= 4 int|grad W_{j,n}||F_n|dA, limsup <= 8e_j; by Fatou there is c_j in (1/4,3/4), |{W_j = c_j}| = 0, with Var_{phi^n}+Var_{psi^n} <= C e_j along a subsequence (diagonal in j). For tau > 0, by Lemma 7 and |F_n|²1_{A_{j,n}} -> |F|²1_{A_j} in L^1,
 int_M|1_{A_j}(phi_tau x)-1_{A_j}(x)|dmu = lim_n int|1_{A~_{j,n}}(phi^n_tau x)-1_{A~_{j,n}}(x)|dmu_n <= C e_j tau.
For a measure preserving flow this means Var_phi(1_{A_j}) <= C e_j (s -> 1_{A_j}(phi_s x) agrees for a.e. s with a function with locally finitely many jumps). The same for psi. So (N) holds.

**(P): which order of quantifiers.** Lemma 8 is used for a fixed l. So 3.10 proves: *for every l and m, for almost all (x_1,...,x_m)*, the corrected form. The form of Definition 4 ("for almost every choice of points and every l") is false in general: if phi_s x_1 = psi_t x_2, then for l = |s| the crossing is not an inner point. What also follows (take a larger l_0 in Lemma 8): for almost all points the statement holds for all l except for a locally finite set of l that depends on the points. *Exact text for Definition 4:* "For all l > 0 and m and for almost every (x_1,...,x_m) in M^m ...".

**Issue 8 (to be fixed): periodic orbits.** S_n has no closed orbits, but M may have them (2.3 excludes them only for S_n), e.g. for rational F² in a cylinder direction. If phi_p x_i = x_i with p < 2l, the graph of M has a closed curve where that of S_n has a spiral; so "the same graph" is not correct, and Definition 4 has to say that a segment longer than the period counts as the closed orbit (4.1 uses it in this sense). *Fix:* let c be a crossing on the closed orbit with a psi-segment k (without a crossing the curve is a circle component, harmless). In S_n keep of the phi^n-segment only the arc of time p from the crossing c_n with k^n to the next crossing c_n' near it, and contract the piece of k^n between c_n and c_n' (its length tends to 0 and for large n it contains no other crossing with the arcs that are kept). The merged vertex has the order east, north, west, south. So the graph of M arises from a plane graph by deletions and contractions, and its genus is 0. The same for psi.

**Verdict 3.10: embedding VALID; branch VALID (constant); (N) VALID WITH FIXES (7); (P) VALID WITH FIXES (quantifiers, 8, 12).**

---
## 3.11 Lemma 9: the flows are determined by F² (saved 12:44 PT)

| step | what I checked | result |
|---|---|---|
| (a) covering | sum |g(y_i)|d_i <= C|nu|(J)+d by |nu|(B(y,rho)) ~ 2|g(y)|rho, uniform on J; int_{B(y_i,2d_i)}|F|dA <= C|g(y_i)|d_i² by the uniform limits of 3.1 | ok |
| (a) counting | |z'| = 1/|F|, int_M|F|^{-1}1_B dmu = 2 int_B|F|dA. m visits a_1 < ... < a_m: between two of them z is somewhere at a distance >= delta from the next visit (z' != 0 a.e.), so for d < delta/4 there are m different entrances; Fatou. Summed over disjoint J: finite, also for infinitely many J | ok |
| (b) | z' = +-1/F, d/da Im int F_n dz = +-Im((F_n-F)/F), as Im 1 = 0; Banach's indicatrix counts all a with z(a) on e_n(v_1); time on gam^n is 0; int_{A_{j,n}}|F_n-F||F| -> 0 by Lemma 2(c) | ok |
| (c) negation of the claim | the text needs a* = first time at which z is at an end point or v changes; then "false" gives eta, a_1 as stated. The word "a*" in the claim allows this | ok (say it) |
| (c) G, B | fix one pair (s_0,l_1) (rational) and take density points in v only; B has width r/2 and fixed length 2l_1 | ok |
| (c) phi' stays over D | the boundary of D consists of e_n(v_1), e_n(v_2) and two arcs within Cr of Z(0,v_0), T(v_0); crossings with e_n(v_i) go to 0 for fixed r, n -> oo, v_i = v_i(n) | ok |
| (c) k-good lines in D | they do not cross bridges, so they start on the arc between x_1 and x_2; hence v_n in (v_1,v_2) | ok |
| (c) not k-good lines over D | additive in the interval; total measure -> 0 with k (needs the two indices of issue 1); Helly and the maximal theorem as in Lemma 5 | ok with issue 1 |
| (c) orbits of phi' that leave A_{j,n} | **same defect as issue 7** | issue 9, replaced |
| (d) injectivity | 1.3 with x_0 = x_0' = x gives phi_s x = phi_{s'}x or iota x = phi_{s+s'}x; the second is excluded by the set A in Lemma 0. A period < L(v) contradicts the change of the sheet at the end of the line. Same for phi' with its own (S) | ok |
| (d) speed | s(a) is monotone; both arc length functions are absolutely continuous with positive derivatives, so their inverses are, too, and the chain rule holds a.e.; |s'| = 1, s' = eps(phi'_a x), density of the sheet 1 at typical x | ok |
| (e) | intervals = whole lines (backward part from the inverse flow); ends are visits in E, finite by (a), so no accumulation. After T(v) = (y,side): sheet 1 impossible as Re g(y) < 0; v itself would give iota x = phi'_{2a*}x, excluded by Lemma 0 for phi'; so the line at (y,other side) | ok |

**Issue 9 (small gap, replaced by a simpler argument).** The bound int_0^1 Var_{phi'}(1_{W_{j,n}(Z)>c})dc <= 2 int|grad W_{j,n}||F|dA needs absolute continuity of W_{j,n} along the orbits of phi', and F is not locally in L² (issue 7); for phi' there are no approximating flows. *It is not needed.* One only needs that phi'_a x is in A_{j,n} for most pairs (x,a) in B x (0,a_1). *Exact text:* "Let Y be a set of finite measure that contains G and all B. As 1_{A_j} -> 1 a.e. and phi'_a preserves mu, int_0^{a_1}mu{x in Y : phi'_a x not in A_j}da = eta_j -> 0 (dominated convergence). By the maximal theorem in v, for all v_0 outside of a set of measure C eta_j^{1/2} and small r the set of the pairs (x,a) in B x (0,a_1) with phi'_a x not in A_j has a measure <= eta_j^{1/2}l_1 r; for fixed r and n -> oo the same holds for A_{j,n}, since 1_{A_{j,n}} -> 1_{A_j} in measure and |F|²1_{A_j} is integrable." Then the set of the pairs with phi'_a x over D and |v(phi'_a x)-v_0| >= r has a measure <= [2a_1(del_k+o(1))+eta_j^{1/2}l_1+o(1)]r, small compared with a_1 mu(B) = a_1 l_1 r, and the contradiction in (c) follows as in the text.

*Attempts to refute.* (1) Reflection at E (turn back on the same line in the other sheet): Z is continuous and dZ = 1/q, but iota x = phi'_{2a*}x for all x; (S) fails by Lemma 0. (2) phi' that changes the sheet on a line: then s' = eps changes sign and z runs back, against injectivity. (3) phi' that leaves a line at an inner point: excluded by (b), (c) only through the n-lines; the area argument is needed, continuity of Z is not enough.

**Verdict 3.11: VALID WITH FIXES** (issue 9; issue 1 is used again). Nothing about the sheets of phi' is assumed; I confirm this claim.

---
## 3.9, addition (12:45 PT; corrected and extended 12:55 PT): null sets of points

A null set of points of M can meet a positive flux of orbits; convergence in measure, Fubini and Fatou do not see this. Two statements of 3.9 are affected.

**Issue 12 (small gap in Lemma 8; also (S1), (P); repaired by a convention).** Lemma 8 counts the exact solutions (s,t) of phi_s x = psi_t y. (S2) gives the formula int h(y)N(x,y)dmu(y) = int int h(psi_{-t}phi_s x)ds dt only if the s outside of the sets Sig are left out. This is a null set of s, but the psi-orbits through its points may have a positive flux.
*Example: exact counts and the exact form of (P) change if psi is changed on a null set.* Let B, B' be disjoint flat unit squares in M, K, K' Cantor sets of measure 0, kap : K -> [0,1], p : [0,1] -> K' Borel bijections, and let Y exchange the points (s,t) of B, t in K, with (p(s),kap(t)) in B'. Then Y psi Y^{-1} = psi at a.e. time on a.e. orbit, but each of its orbits through B meets every orbit of phi through B', in a wild order.
*Repair.* By (3.3) at all scales 2^{-j} (in the limit, for a.e. time) and Borel-Cantelli there is a null set O_* = iota O_* such that every z outside of O_* has a rho(z) > 0 with: for a.e. |s| < rho(z) the flux distance of the psi-lines of z and phi_s z is between |s|/2 and 2|s|; the same with phi, psi exchanged. Then
 (C) *for every x and every null set K of times with phi_K x outside of O_*: mu(psi_{(-l,l)}phi_K x) = 0; the same with phi, psi exchanged.*
Proof: K is a countable union of sets K_j of diameter < 2^{-j} with rho(phi_s x) > 2^{-j} on K_j. For s_1 < s_2 in K_j a.e. s' between them can be compared with both, so the psi-lines of phi_{s_1}x and phi_{s_2}x have a flux distance <= 2|s_1-s_2|. This map is Lipschitz, so the lines that meet phi_{K_j}x have the flux 0. QED
Let N(x,y) count only crossings outside of O_*. By (S2) (a.e. s is in Sig for some scale 2^{-j}) and (C) the formula holds for a.e. x, and the rest of the proof of Lemma 8 is correct. If O is a null set that contains O_*, then {s : phi_s x in O\O_*} is a null set for a.e. x; by (C) a.e. pair (x,y) has the same crossings outside of O and outside of O_*. *So the answer to R1 above is correct with N in this sense.*
*Exact text (after Definition 1; for (S1), Definition 4, Lemma 8):* "Flows are given up to null sets. We fix a null set O_* = iota O_* with (C). A *crossing* of two orbits is a common point outside of O_*. For a.e. pair of orbits the crossings do not change if O_* is replaced by a larger null set." (Or: replace O_* by two copies, one for phi and one for psi; then no orbits cross in O_*.) For abstract surfaces: (C) follows from (S2) if Sig is measurable in (x,s) [G = {(x,s) : s in Sig(x,l,1,2^{-j}) for some j}, O_* = {z : (phi_{-s}z,s) not in G for a set of s of positive measure}; Fubini over the base points phi_a x], or it can be a part of Definition 1.

**Issue 10 (to be fixed in Definition 1 and 3.9): the flux part of (S3).** mu(phi_{(0,1)}(P\H)) <= om r is a statement on the exact set P\H. (i) For each s a null set of t may be bad; the union over all s in Sig can meet a large flux, and "convergence in measure and Fatou" does not exclude it. (ii) End effect: a small charge in the strip shifts the lines, k_s(t) = h_t(s+d) above it, d <= om_1 r; if Sig has points in (l-d,l), P\H meets all h_t above the charge, a flux of order r. So T, Sig must keep a distance 2om_1 r from +-r, +-l (this includes issue 5).
*Exact text for (S3), second part:* "There are sets E, E' in M, mu(E), mu(E') <= om r, such that for a.e. s in Sig almost all points of phi_{(0,1)}(k_s((-r,r))\(H u O_*)) are in E, and for a.e. t in T almost all points of psi_{(0,1)}(h_t((-l,l))\(P u O_*)) are in E'."
*Proof in 3.9.* In S_n the exact statement holds: E_n = phi^n_{(0,1)}(P_n\H_n), mu_n(E_n) <= C_l om_1 r. Let chi, b be weak limits of 1_{Sig_n}, 1_{E_n}; Sig = {chi > 1/2} without the ends, T as in issue 2, E'' = phi_{(-l,l+1)}({psi_t x_0 : |t| < r, t not in T}\O_*); mu(E'') <= C_l om_1 r by the Lipschitz bound above. Let x' = phi_a y, 0 < a < 1, y = k_s(t) not in H u O_*. For a.e. such (x',s) Lemma 8 gives y_n = phi^n_{-a_n}x' = k^n_s(t_n) for all large n, (a_n,t_n) -> (a,t). If s is in Sig_n, then x' is in E_n, or y_n = phi^n_{s_n'}psi^n_{t_n'}x_0 with t_n' in T_n, |s_n'-s|, |t_n'-t_n| <= om_1 r. If the latter happens for infinitely many n, Lemma 8 for (x_0,x') gives y = phi_{s'}psi_{t'}x_0, |s'| < l; as y is not in H, t' is not in T, and x' is in E''. So for a.e. pair with x' outside of E'' we have 1_{Sig_n}(s) <= 1_{E_n}(x') for all large n, hence 1/2 < chi(s) <= b(x'). Put E = E'' u {b > 1/2}. QED (My first version used s in Sig_n for all large n; this is not known.)
*Uses.* Lemma 0, Lemma 1 and 1.5 use only the first part of (S3); B1 states that it does not use (S3); if its auditor uses all three parts, he should use the flux part only in the form above. 4.1 (b), (c): it is enough that no horizontal grid line meets a vertical *grid* line k_s, s in Sig, outside of H. If the vertical lines go through points y_1,...,y_N independent of the x_i (I recommend this change: the two lines of one x_i are not an independent pair), a horizontal line that violates this spends a.s. a time >= 1 in E, and the expected number of these lines is <= Lam_n mu(E), the bound of the text. 4.2 needs the flux through one rung; this follows from the first part of (S3) for a.e. s.

---
## 3.12 Uniqueness, and 5.1 (Theorem 4 (a)) (saved 12:45 PT)

| step | what I checked | result |
|---|---|---|
| 3.12: measure | (1.6) with h|F|² and |Z'_phi| = 1/|F(Z')| gives int h(Z')dmu' = 2 int h|F|²dA; F = 0 a.e. off Z'(M') by (0.1) | ok |
| 3.12: isomorphism | Z' is injective on M'/iota' up to a null set (1.3), eps' separates x and iota'x; each sheet gets the measure |F|²dA by iota'-symmetry; standard spaces | ok |
| 3.12: Lemma 9 | d_{phi'}Z = eps'/F = 1/q, d_{psi'}Z = i/q by (0.1), (E1); (S) for M' is part of Definition 1; (P), (N) of M' are not needed | ok |
| 5.1: same space | F' = +-F a.e.; {(z,q): q² = F², q != 0} with |F|²dA per sheet is the space of 3.8 for both; both flows move with dz/ds = 1/q, dz/dt = i/q; (S) and the embedding property for the flows of nu' come from 3.9, 3.10 for nu' (theta outside both countable sets) | ok |
| 5.1: converse | F² = Z_phi^{-2} = F'² on Z(M), both 0 elsewhere | ok |
| 5.1: "the solutions with a given square are ..." | sig(Z)eps is odd under iota; (N) does not contain eps; Theorem 1 gives sig F = Cc nu'. **The direction theta is missing** | issue 11 |
| 5.1: example | dbar(-2F 1_G)/pi = +-F dz/(pi i) on the boundary of G, total mass nu(C)-2nu(G)+2nu(G) = 0 | ok |

**Issue 11 (to be fixed, statement of Theorem 4 (a)).** "sig any measurable function for which eps' = sig(Z)eps has finite variation" depends on the directions of the flows. *Exact text:* "... for which eps' has finite variation along phi, psi for **some** direction theta outside of the countable set of nu." (If it holds for one such theta, Theorem 1 gives a solution; conversely, for a given nu' take theta outside of the sets of nu and of nu'. That all theta outside of the set of nu are equivalent is not shown.)

**Verdict 3.12: VALID. Verdict 5.1: VALID WITH FIXES (11).**

---
## First page, Section 0, and tests on explicit solutions (saved 12:56 PT)

*Quotations.* The first page and Theorems 2, 4 (a) agree with what 3.8 to 3.12 and 5.1 prove, with these exceptions:
- Theorem 4 (a): the direction theta in the last sentence (issue 11). On the first page "all branches of finite variation occur" has the same meaning.
- Definition 4: order of the quantifiers; closed orbits; what a crossing is (3.10, issues 8, 12).
- Definition 1: null sets in (S1), flux part of (S3) (issues 10, 12). "Isomorphic" is defined a.e., so every condition must be stable under changes on null sets; the exact forms of (P) and of the flux part are not.
- Definition 2: "locally finitely many jumps" must mean: after a change on a null set of times (issue 13, cosmetic; for (N) it is needed in this sense).
- 2.3 says "a second countable set is excluded in 3.5"; it is 3.7 (issue 13, cosmetic).
What my sections use from other parts (Lemma 0, 1.3, (1.6), Lemmas 1, 2, 5, (3.3), 3.6, 3.7) is quoted correctly.

*Tests.*
1. One arc: nu = (i/pi)dw/rho_+ has total mass not 0, F ~ c/z, int|F|²dA = oo at infinity: not a case of this text (constructor_2). No contradiction.
2. Two arcs, total mass 0: F = ((z²-1)(z²-4))^{-1/2}, carrier [-2,-1] u [1,2]. Numerically (400 nodes): |F_+ + F_-|/2 < 2e-10 on the carrier, masses +-0.34322011, F = Cc nu at a test point up to 1.5e-8. M is the torus q² = F², iota has the four branch points as fixed points (a null set), phi and psi are linear flows; (S), (P), Lemma 9 and 3.12 are clear here. The flux of phi through both sides of the carrier is 4.31303111, 3.29878814, 1.39435796 for theta = 0, 0.7, 1.9, equal to 2pi int_E|Re g|ds in all digits. *This confirms issue 6: Var_phi(eps) = 2pi int_E|Re g|ds, half of the value in 3.10.*
3. The same nu in a direction in which the torus has closed orbits: there are countably many, and 2.3 excludes them for S_n, not for M; (P) as written ("inner points", "segments") has no meaning for orbits that close up. So issue 8 is a real case, not only a formality, for Theorem 3 and for surfaces M that are limits.
4. The same square, other branch: nu' = dbar(sig F)/pi, sig = -1 on a disc G away from the carrier: nu' = nu +- F dz/(pi i) on the boundary of G, F' = sig F = Cc nu'; C(nu') = (F'_+ + F'_-)/2 = 0 there. The torus and its flows are the same, eps' = sig(Z)eps has more jumps. This is Theorem 4 (a) in the simplest case.
5. Several components: 3.8 to 3.12 and 5.1 never use that M is connected. Lemma 9 is applied orbit by orbit.
6. Rational F² with zeros: the points over the zeros (cone points) are a null set, and a.e. orbit avoids them; r_0(x) in (S) tends to 0 near the orbits that end there. The order of quantifiers in Definition 1 (r_0 depends on x) is necessary.

---
## The points that decide the validity (own derivations; saved 12:58 PT)

**A. Orbits of M through different points of T are different (S2).** S_n is an honest flat surface, so R_n(s,t) = phi^n_s psi^n_t x_0 is injective on I x T_n and (R_n)_*(1_{T_n}ds dt) <= mu_n. Lemma 7 gives in the limit R_*(chi ds dt) <= mu with the weak limit chi of 1_{T_n}. Where chi > 1/2, the multiplicity of R is an integer < 2, so it is 1 a.e.; the group property makes a coincidence at one point a coincidence on an interval of times, so after removing a null set of t R is injective at every point. This replaces the argument of the text, which needs (3.3) for every b (issue 2).

**B. M has the crossings of S_n and no others (Lemma 8).** For N = number of the crossings outside of O_*: int_Y N(x,y)dmu(y) = |{(s,t) : psi_{-t}phi_s x in Y}|, and the same for N_n; by Lemma 7 the right sides converge. On small boxes N is an indicator function; the indicator functions of the images of the boxes in S_n converge weakly to it, hence strongly. So liminf N_n >= N, the integrals converge, N_n -> N in L^1(Y x Y'), and integers that converge are equal in the end. Without the convention on O_* the first formula is false in general (example in issue 12). With it (S1) and (P) follow for a.e. choice of points, and the crossings avoid any given null set.

**C. A flow phi' with d_{phi'}Z = 1/q cannot leave the lines of phi (Lemma 9).** The flux function of F_n changes along an orbit of phi' by int Im(F_n/q)da, q = +-F, and Im(F_n/q) = Im((F_n-F)/q). As phi' preserves mu, the mean of its absolute value over the points over A_j is <= 2 int_{A_j}|F_n-F||F|dA -> 0 for n -> oo. So for fixed r and large n most orbits that start in a box of width r/2 around a line v_0 do not reach two fixed k-good lines of F_n at the distances about +-r before a time a_1 < a*: they stay in the region D between them. In D all but a part of measure o(r) (k -> oo) consists of k-good lines at a flux distance <= r from v_0, which converge to Z(.,v_0) as r -> 0. Hence z(a) stays on the curve Z(.,v_0); 1.3 (injectivity of Z on typical orbits) and |z'| = 1/|F| give z(a) = Z(s_0+a,v_0). The sign cannot change inside of a line (s'(a) = eps is constant by monotonicity), and at an end the only continuation that is not a reflection is the rule of 3.8. Here (S) for phi' is used only through 1.3 and Lemma 0. *Order of the constants:* a_1 and the set G, then j (eta_j), then k (del_k), then the density point v_0, then r, then n.

## Issue list

| no. | place | mark | content | what depends on it |
|---|---|---|---|---|
| 1 | 3.8, Lemma 7 | to be fixed | two indices j < j'; the sentence L(v) > 0 | 3.9, 3.10, 3.11 (c) |
| 2 | 3.9, (S2) | **GAP, repaired** | R, R~ injective, by weak limits and multiplicity < 2 | (S), Lemma 8, (P), Theorem 2 |
| 3 | 3.9 | to be fixed | x_0 must be good and not blocked for the same infinitely many n | (S) |
| 4 | 3.9, Lemma 8 | to be fixed | L^1 convergence jointly in (x,y) | (S1), (P) |
| 5 | 3.9 | cosmetic | extreme orbits; now part of 10 | (S3) |
| 6 | 3.10 | cosmetic | Var_phi(eps) = 2pi int_E|Re g|ds (factor 2) | nothing |
| 7 | 3.10, (N) | small gap, repaired | variation for phi^n, then lower semicontinuity, instead of Fuglede for F | (N) in Theorem 2 |
| 8 | Def. 4, 3.10 | to be fixed | "for all l, m, for a.e. (x_1,...,x_m)"; closed orbits | Theorems 2, 3 |
| 9 | 3.11 (c) | small gap, replaced | dominated convergence instead of Var_{phi'} | Lemma 9, uniqueness, Theorem 4 (a) |
| 10 | Def. 1, 3.9 | to be fixed | flux part of (S3), new text | only 4.1, 4.2 |
| 11 | Theorem 4 (a), 5.1 | to be fixed | "for some direction theta outside of the countable set" | nothing else |
| 12 | Def. 1, Def. 4, Lemma 8 | small gap, repaired | crossings are counted outside of a fixed null set O_* with (C) | (S1), (P), 4.1 |
| 13 | 2.3, Def. 2 | cosmetic | "3.5" must be 3.7; jumps after a change on a null set of times | nothing |

None is fatal. Every repair is written out above. *Not checked here (used as given):* Sections 1 to 3.7, in particular 1.3, (1.6), Lemmas 0 to 6, (3.3), 3.7; and Sections 4, 5.2 to 5.5.

---
## Closing paragraphs

**1. Does the theorem answer the question, and what is open?** The sheet (after Jaye-Nazarov 2018 and Melnikov-Poltoratski-Volberg 2008) asks to characterize the finite measures, positive or complex, with C(nu) = 0 |nu|-a.e., and reads this as a list: objects that can be chosen, and a rule that makes measures from them. For complex measures without atoms and with total mass 0 the text gives such a list. Every item (surface, branch, embedding) gives a solution; every solution comes from exactly one item, for each direction theta outside of a countable set; no condition mentions nu or its Cauchy transform, so the description is not circular. My part of this (3.8 to 3.12, 5.1) is correct after the fixes above, if Sections 1 to 3.7 are. Two reservations should be said openly. (a) The list is less explicit than the combs of the positive case: (S) and (P) are conditions on all finite systems of orbits, and only surfaces from finitely many polygons can be written down. A critical reader may call this a structure theorem. (b) The second question of the sheet (which conditions on nu force nu = 0?) gets no new answer in the sections that I read. Open, as the text itself says: all embeddings of a given surface and a test for uniqueness on the surface; which surfaces with several components have embeddings with disjoint images; which sets carry solutions. Atoms and total mass not 0 are in another text, which I did not read.

**2. Novelty and credit (short search on 30 December 2026: five queries and the bibliography of the sheet; this is no proof of novelty).** Known are: the double cover q² = F² with dW = F dz and its trajectories for rational F², with real measures and Strebel differentials (Shapiro-Takemura-Tater, Comm. Math. Phys. 311 (2012); Baryshnikov-Shapiro, J. Anal. Math. 144 (2021); Bogvad-Shapiro, Enseign. Math. 62 (2016)) and for critical measures (Martinez-Finkelshtein-Rakhmanov, Comm. Math. Phys. 302 (2011)); the combs for positive measures on a line (Melnikov-Poltoratski-Volberg 2008; Eremenko-Yuditskii 2012). Theorem 4 (a) has a model there: for a Strebel differential Shapiro-Takemura-Tater count the real measures with a given square and carrier in the critical graph (Theorem 4 (2) of their paper: 2^{d-1}). These papers should be cited next to Theorems 2 and 4; the text cites none of them (the sheet cites all of them except Bogvad-Shapiro). Flat surfaces of infinite type with wild singularities are a known subject (Bowman-Valdez, arXiv:1110.1350; Delecroix-Hubert-Valdez, arXiv:2403.05424), but there the surface is a manifold with a flat atlas. A measure space with two flows and condition (S), without any open rectangle, I did not find. Lemma 9 is a uniqueness theorem for the flow of a non-smooth field, dz/ds = 1/q. The closest general theorem that I found is Alberti-Bianchini-Crippa, J. Eur. Math. Soc. 16 (2014), 201-234: for bounded autonomous divergence-free fields in the plane uniqueness is equivalent to a weak Sard property of the potential. It does not contain Lemma 9 (here the field is unbounded, lives on a double cover, and (S) is assumed), but it should be cited for comparison. I did not find Theorem 2, Lemma 9 or the general form of Theorem 4 (a) in the literature.

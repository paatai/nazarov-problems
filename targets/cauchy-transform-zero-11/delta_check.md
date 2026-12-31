Curated by Paata Ivanisvili

# Delta check: constructor_C2_v2.md against earlier_versions/constructor_C2_v1.md (N054, target cauchy-transform-zero-11)

Started: 31 December 2026, 02:33 UTC. Read: v1 (md5 80352f50a797b595aa2b6a8f94ecd247), v2 (md5 f609c79bcd932b61f751161eb2aa6834), CHANGES.md (md5 f221150ccf93e292350a4c5fe6677ddd), audit_hostile_1.md, audit_hostile_2.md. Saved step by step; finished 02:42 UTC.

## 1. Is every difference in the list, and is every listed change made?

By a program: the 17 old texts occur in v1 exactly once each, the 17 new texts in v2 exactly once each. v1 with the 17 replacements is v2, byte for byte; v2 with the 17 replacements undone is v1, byte for byte. The lines that differ are 5, 11, 21, 37, 49, 50, 51, 57 (changes 8, 9), 126, 133, 150 (changes 12, 13), 151, 155, 156 (changes 16, 17). **Yes to both questions: there is no other difference, and no listed change is missing.**

## 2. Are the corrections of the two auditors carried out?

The texts in quotation marks in the two reports were searched in v2 by a program.

| report | point | change | carried out? |
|---|---|---|---|
| audit 1 | 1 (Section 0 "up to an additive constant for H and J"; "the same in 9.2") | 2, 14 | yes; Section 0 word by word, 9.2 in an equivalent form |
| audit 1 | 2 (kappa_t instead of q_t in Section 1) | 3 | yes, word by word |
| audit 1 | 3 (definition of b_s) | 4 | yes, word by word |
| audit 1 | 4 (optional; Z_0 is a system of lines) | 5, 16 | yes, word by word |
| audit 1 | 5 (coordinate at the centres of the folds) | 7 | yes, word by word |
| audit 1 | 6 (f is bounded near J) | 8, 9 | yes, word by word; the old sentence on f(oo) is moved, as asked |
| audit 1 | 7 (9.1, two sentences) | 12, 13 | yes; first sentence in the words of audit 2 (same estimate (2.3)), second one word by word with an addition of the author, the sentence on the arcs of the atoms in the words of audit 2 |
| audit 1 | 8 (tau_T on the intervals of the atoms) | 6 | yes, word by word |
| audit 2 | F1, two sentences | 12, 13 | yes, word by word |
| audit 2 | cosmetic (a), (b), (c), (d) | 10, 11, 15, 13 | yes, equivalent |

**Yes.** I looked through both reports for other requests (tables, Sections 3 to 6): there is none. The table "Where every point of the reports is" in CHANGES.md is right.

## 3. The changed sentences at their place

[Co] = paper/cauchy-combs, read for this check: Definitions 1.1 to 1.3, Theorems 1.4 to 1.6, Proposition 1.8, Lemma 10.1, Section 11.

**Change 1 (status).** The numbers agree with the reports: audit 1 = statement, Parts 0 to 3, 6, 9.1; audit 2 = Parts 4, 5, 7, 8, 9; reader 1 = S1, S2, S6, S10; reader 2 = S3, S4, S5, S7, S8, S9; no gap in either report. The audited file is v1 (same md5). The file "CHANGES_C2_v2.md" is called CHANGES.md in this folder (see W5). **VALID.**

**Change 2 (Section 0, Theorem C2).** Let c+k be c with the constant k added to H and J. If Z is a balanced embedding of c, the measure of Z is a solution, and after a constant is added to H, J, u it has the comb c ([Co], Theorem 1.5 (b)). Conversely let c+k be the comb of a solution with the lines Z. By Theorem 1.4 (b), (c) Z is a balanced embedding of c+k. Then Z'(u,v) = Z(u+k,v), u > H(v), is an embedding of c: classes of the level u become classes of the level u+k, the end map is the same, (E5) holds with K-k; the balance contains the end map only. So the new sentence is true, also for combs without atoms, and a rotation of the circle need not be mentioned, because a rotated comb of a measure is again a comb of it. **VALID.**

**Change 3 (kappa_t).** Only the name. With kappa_t: r_t^(1/8) M = (2^(-n(t)-C_0) kappa_t)^125 M <= 2^(-125(n(t)+C_0)) kappa_t^25, since every factor of M is <= 1/kappa_t; this is (1.1). Order of the choices: K_t is absolute, kappa_t contains K_t and the numbers of earlier nodes only, then r_t, then rho_t, d_t, L_t, beta_t, e_t. No q_t is left in Section 1; from Section 2 on q_t is the number in [0.6,0.7] everywhere. No clash: kappa_t occurs in this sentence only; kap, kap_1 (5.2, 8.2) are error terms, dkap_I (7.1) is a measure of a hole I. **VALID.**

**Change 4 (2.2, b_s).** (z-x_s)F_T = [(z-x_s)Q_s] P_s R prod_(t not s) P_t Q_t, so the list of the factors is complete, and each of them is analytic and not 0 at x_s. For a child t of s P_t is even about x_s and not 0 there, so its logarithmic derivative at x_s is 0: the exception changes no value, it only avoids a limit that need not exist. Absolute convergence: (a) finitely many nodes with n(t) < n(s); (c) |(log P_t)'|, |(log Q_t)'| at x_s are <= 2^(-n(t)) by (2.1), (1.1); (d) |(log Q_t)'| <= C e_t/r_t^2 <= 2^(-n(t)) for the children. If s has only finitely many children, a neighbourhood of x_s contains no other zero or charge, the product converges uniformly there, and the sum is the derivative of the logarithm. The proof below uses exactly this sum: own factor (1/e_s)(1-1/q_s+32/63) = (95/63-1/q_s)/e_s, B_s = the rest. The same sense is used in 2.5 (b_u = g_1'(0) + the contributions of the other clusters without the P_(t')) and in 5.2 (isolated atoms: the P_(t_i) are even; limits of holes: the tail sum_(i>j) e_i/r_i^2 is contained in kap_1). For * the factors are zR and P_t, Q_t with the exception of P_o; (log zR)'(0) = 5/3-2/3 = 1. *Own numerical test* (6 nodes, mild constants, 400 digits): sum and derivative of the logarithm agree up to 7*10^(-79) relatively at all six atoms, the P_t of the children contribute 0. **VALID.**

**Change 5 (Section 3, [Co], Definition 1.3).** W = U_T+iV_T, W' = F_T, Z_0 = W^-1. (L1): U_T(Z_0(u,v)) = u, dZ_0/du = 1/W' = 1/F_T(Z_0); for -v by conjugation. (L2): on the upper side dV_T = Im F_T dx = -|F_T|dx = -pi dnu0_T, and V_T(x+i0) = pi nu0_T((x,oo)) drops by pi nu0_T({x}) at an atom; so {v > 0 : e(v) in S} has the length pi nu0_T(S), both sides together 2 pi nu0_T(S), and dv/2pi has the image nu0_T; the lengths add up to 2 pi, so no v is forgotten; U_T = H_0(v) at e(v) (the constant value on an interval, -oo at an atom). (L3): |W'|^2dA = du dv, and the real line has area 0. (L4): the components of {U_T < t} meet the real line in intervals, so J_U(e(v),e(w)) = max of U_T between e(v) and e(w) = J_0(v,w). For (E2) the text refers to 3.4 (a). The Proposition there is for phi in UX, and phi = id is in UD but not in UX (it does not respect the new identifications). But the proof of (E2) there uses only that phi is holomorphic in D_T, (2.2) and the form of the components, so it is valid for phi = id; it uses nothing from the first lines of Section 3 that depends on [Co], so there is no circle. **VALID** (one word more would help, W2).

**Change 6 (3.1, tau_T on the atoms).** This is the convention of Section 0 (tau(v) := v where H = -oo). Nothing else is affected: (C1), (C3), (C4), (T) ask nothing of tau on A; X_T (3.2) uses tau_T on the holes only; (E4) in 3.4 (a) and the argument in 3.4 (b) use tau_T(v) = -v on the intervals that are not holes only; 9.1 says the same. **VALID.**

**Change 7 (3.2, centres).** Let v_0 be in a component (a,b), v_0* = a+b-v_0, W_0 = H_0+iv_0, W_0* = H_0+iv_0*. The two half-neighbourhoods {Re W >= H_0} are glued by v -> a+b-v; W-W_0 on the first and -(W-W_0*) on the second one agree on the common line (i(v-v_0) = -i((a+b-v)-v_0*)), and together they fill a disc. For v_0 = (a+b)/2 one half-disc is folded onto itself by v-v_0 -> -(v-v_0), and (W-W_0)^2 maps it injectively onto a disc. So the new sentence is right, and the old one was wrong at the centres only. The points of C_I are not in X_T. **VALID** (W_0 is the value of W at the centre; W3).

**Change 8 (3.4 (b), f is bounded).** Mass 1, so (E5) is u <= log(1+|Z|)+K, that is |Z| >= e^(u-K)-1. w = Z_1(u,v) = phi_1(Z_0(u,v)) -> oo means Z_0(u,v) -> oo, that is u = U_T(Z_0(u,v)) -> oo; so f(w) = Z(u,v) -> oo. Near oo f is holomorphic and injective (the support of nu_1 is compact), so oo is a simple pole, and {|w| > R} is mapped onto a set that contains {|w'| > R'}. If |f| > R' on a set S of positive area in G n {|w| <= R}, then f(S) has positive area (f is holomorphic, not constant on the at most two components) and is covered by f({|w| > R}), against the injectivity a.e. So |f| <= R' on G n {|w| <= R}. J lies there, and on both sides of J the integral of |f'|^2 is the area of the image, <= pi R'^2; so f is in W^(1,2) on both sides, the traces agree along almost all lines v, -v, and Weyl's lemma applies. This closes the gap that audit 1 has found. **VALID** (W4: the reason for u -> oo).

**Change 9 (the old sentence on f(oo) is deleted).** f(oo) = oo is now proved before it is used; phi = f o phi_1 has phi(oo) = oo and is in UD. Singularities at the end points of J and at isolated atoms: "removable or poles" is still true (now they are removable). **VALID.**

**Change 10 (7.3).** (1.3) says L_u/L_t <= 2^(-n(t)-C_0)beta_t < 1 for the parent u of t. **VALID.**

**Change 11 (8.2, C_s).** The dependence on s, T and eta is real: a and int dsig/|x-x_s|^3 contain eta, and the term y_(t_i)/r_i of the one child t_i on the branch B is a constant that depends on T. Every estimate with C_s is used for fixed s, T, eta and j -> oo (s_j -> 0, K_t^(1/2)r_t^(1/8) -> 0 by (1.1)), and no estimate uses that C_s is the same for different s. In the part "The other radii" the bounds do not depend on r either. **VALID.**

**Change 12 (9.1, the ends of the intervals of the atoms).** Let s be in S. By (1.5) the charges in 0 < x-x_s < e_s/100 lie in the discs D_t of the children t of s. So y_k can be chosen with a positive distance from all possible charges, for example y_k = x_s+(r_(t_k)r_(t_(k+1)))^(1/2), and T -> nu0_T((y_k,oo)) is continuous (weak convergence, no mass at y_k). 0 <= nu0_T((x_s,oo))-nu0_T((y_k,oo)) = sum nu0_T(D_t) over the children t in T with D_t to the left of y_k; by (2.3), which passes to nu0_T because the charges of D_t lie in the interior, this is <= sum 2^(-n(t)) over a tail, uniformly in T. So nu0_T((x_s,oo)) is continuous on the open and closed set {T : s in T}, and with the discs D'_t nu0_T((-oo,x_s)) is continuous, too; these are the two ends of the interval of x_s. For x_* there is nothing to prove, because it has only one possible child. **VALID.**

**Change 13 (9.1, J_0; contains the half sentence of the author).** *The upper limit.* Let P be the set of the points p_sig. Near p in P, psi >= N in a neighbourhood for every N (p is in the interior of the discs {|z-x_t| <= 4d_t} for all initial pieces t of sig), psi has bounded support, and the L^2 norm of grad psi is <= sum_t 2^(-n(t)) <= 1 (3.4 (a) and Minkowski's inequality; also for the sum over all t in S). min(psi,N)/N is 1 near P and has a Dirichlet integral <= N^(-2); so P has capacity 0. A set of capacity 0 is thin at every point, the real line is not thin at p, and a union of two thin sets is thin; so R\P is not thin at p, and U_T(p) = lim sup of U_T(x), x -> p, x in R\P. So the half sentence of the author is right, and it is needed: the points x of the countable set are not in P, and the continuity of U_T is known only at points that are not in P; an upper limit along points of P would not be enough. *The supremum.* Let x_0 be a maximum point of U_T between I and I'. It is not an atom. If U_T is continuous at x_0, points of the countable set near x_0 have values close to U_T(x_0); if x_0 = p in P, take first x in R\P near p with U_T(x) close to U_T(p), then a point of the countable set near x. So the supremum over the countable set is the maximum, and J_0 is a supremum of countably many functions that are continuous in T. *Atoms.* U_T(x_s) = -oo, so for v in the interval of x_s the maximum is taken at a point different from x_s, and the same argument works with x_s in the place of I; for v, w in the interval of the same atom H_0 = -oo between |v| and |w|, so J_0 = -oo. These v have positive measure; so the sentence is necessary. The last sentence agrees with Section 0 and with change 6. **VALID.**

**Change 14 (9.2).** This is change 2 with the same change of u, Z'(u,v) = Z(u+k,v). **VALID.**

**Change 15 (9.3 (4)).** True: Theorems C1 and C2 of the target -10. They say nothing on positive measures; the sentence says "for complex measures". **VALID.**

**Change 16 (9.4, quotations).** Definition 1.3 is used in change 5, the two facts on thin sets in change 13. **VALID.**

**Change 17 (9.4, status).** True when it was written; with this report the second half is out of date (W5). **VALID.**

CHANGES.md itself: the description "not from the reports, but mine" (1, 17, 16, half a sentence in 13) is right; 14 and 15 are the author's words for requests of the auditors. "No constant and no estimate is changed": right.

## 4. Section 0 of v2 and Theorem 3(b) on the sheet

Compared with `sheet/problem_neutral.tex`, md5 85556ddab8c1115e68d29714dd1fdc49.

| | v2, Section 0 | sheet, Theorem 3(b) | same? |
|---|---|---|---|
| space | K: triples of mass 1, convergence in measure, tau(v) := v where H = -oo | space (iii): the combs of mass 1, tau(v) = v for v in A, convergence in measure | yes; (iii) is a subspace of K, and its Borel sets are the traces of the Borel sets of K |
| combs | folded combs with (T) ([Co], Definition 1.1) | combs with (T*), (C1) to (C6) | yes, the same conditions |
| statement | no Borel set B with: c in B iff c has a balanced embedding | the same | yes |
| second form | iff c is, up to an additive constant for H and J, the comb of a solution | iff c is, up to equivalence, the comb of a positive solution | yes; equivalence is rotation and constant, and a rotated comb of a measure is again a comb of it |
| balanced, embedding | [Co], Definition 1.2, (E1) to (E5) | (E1) to (E4) with the absolute continuity in the text before | yes, the same conditions with other numbers |
| compact support | "All combs c_T belong to measures of mass 1 with compact support" | true also if only combs with J bounded from above are considered | yes: J_0 <= the maximum of U_T on [-3,3] for all c_T, so the proof in 9.2 gives this form word by word (W6) |

**The statements agree.** The sentences on the checks in the audit record of the sheet are true; after this report the words "were read by the editor of the folder only" are out of date (W5).

## 5. Better wordings (none of them is necessary for the validity)

**W1 (Section 0, second sentence, and 3.4 (c), first line; noticed by the author, not changed).** After change 2 these two quotations of [Co], Theorem 1.5 (b), do not agree literally with the theorem: the measure of an embedding has the comb only after a constant is added. Nothing depends on it (dZ/du, the end map and the measure do not change). Section 0: replace "gives a solution off its atoms with this comb, and this measure is a solution" by "gives a solution off its atoms, which has this comb after a constant is added to H, J and u, and this measure is a solution". 3.4 (c): replace "nu_Z is a solution off its atoms with the comb c_T and Z is a system of lines of it, so" by "nu_Z is a solution off its atoms, and after a constant is added to H_0, J_0 and u it has the comb c_T and Z is a system of lines of it; so".

**W2 (Section 3, (L4)).** Replace "(L4) is (E2) for phi = id, which is proved in 3.4 (a).]" by "(L4) is (E2) for phi = id; the proof of (E2) in 3.4 (a) uses only that phi is holomorphic in D_T.]"

**W3 (3.2).** Replace "where (W-W_0)^2 is a coordinate;" by "where (W-W_0)^2 is a coordinate, W_0 the value of W there;"

**W4 (3.4 (b)).** Replace "By (E5) |Z(u,v)| >= e^(u-K)-1; so f(w) -> oo as w -> oo," by "If w = Z_1(u,v) -> oo, then Z_0(u,v) -> oo and u -> oo, and |Z(u,v)| >= e^(u-K)-1 by (E5); so f(w) -> oo as w -> oo,"

**W5 (status and names; can be said in AUDIT.md, then v2 and its md5 stay as they are).** (i) CHANGES_C2_v2.md in v2 (lines 5 and 156) is CHANGES.md in this folder. (ii) AUDIT.md, last column: "compared and read by the editor, and by one more reader (delta_check.md): VALID". (iii) Sheet, audit record of Theorem 3(b): replace `were read by the editor of the folder only` by `were compared with the reports and read in their place by one more reader`.

**W6 (Section 0).** Replace "All combs c_T belong to measures of mass 1 with compact support." by "All combs c_T belong to measures of mass 1 with compact support, so J is bounded from above for them ([Co], Proposition 1.8 (a)), and the theorem is also true if only combs with this property are considered."

## 6. Not checked

The proof outside of the paragraphs around the changes (this is the subject of the two audits and of the reconstructions); [Co] beyond the places named in Section 3. The facts on thin sets are used as known.

## Verdict

| change | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| in the list, made | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| correct at its place | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID | VALID |

**constructor_C2_v2.md: VALID.** No fix is necessary; W1 to W6 are optional.

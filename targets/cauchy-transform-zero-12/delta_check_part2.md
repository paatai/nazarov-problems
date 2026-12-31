Curated by Paata Ivanisvili

# N054, isolated ends, second part: checks of the corrected versions

30 December 2026, from 21:12 PT. *Saved step by step; a text without a verdict is not finished.*

| text | verdict |
|---|---|
| A. constructor_B_ends_v2.md (md5 4baf5c8b156d4fe09affa46ece17d7bb) | **VALID WITH FIXES** (one sentence, one reference, one outdated line; no mathematics) |
| B. constructor_A_ends2_final.md (md5 ba9d6ec598872de0074fc4eaddb4750c) | **VALID WITH FIXES** (E5: one reason replaced, three formal points; the Remark on the space (i) needs two more conditions; wordings) |
| C. constructor_B_components_v2.md (md5 d8a62bb1575d3c0e02d58d66c3ffebd4) | **VALID WITH FIXES** (one wording in 4.6; no mathematics) |

# A. constructor_B_ends_v2.md against constructor_B_ends.md (md5 059e6b8f86ce2e7f75ecca06f162887e, the audited text)

## A1. The list against the differences (program)

* parts_B/replacements.py has 25 pairs; each old text occurs exactly once in the audited text; replaced by the new texts they give v2 letter by letter, and undone they give the audited text back.
* Comparison word by word without the list: 34 places; all belong to the 25 pairs. Every change described in CHANGES_B_ends_v2.md is made.
* Changes that are made but not described there (all harmless): "X' (without C and the corners)" and "(zeta is bounded)" in place of "after a Moebius map" in Lemma 8; the sentence on the tests by the auditor in Section 7; the status lines. And the sentence "No statement of F1, F3, F5, F6 changes" is not exact: F2 and F3 use the setting 0.1, which now has a hypothesis more, and F5 has the new "Consequence for surfaces".

## A2. The requests of the audits

| Request | Result |
|---|---|
| 3, Issue 0, (N_e) for finitely many ends | done, word by word |
| 3, Issue 10, plain words | done, both sentences |
| 3, Issue 1, elimination of J, z, y | done, word by word; the sentence on 6.1 is covered by "As in 0.3 ... (after multiplication with powers of ...)" there |
| 3, Issues 2, 3, 4 with the references in Section 8 | done |
| 3, Issue 5, the two meanings of J | done in F2 (c) and 4.3; not in Section 9 ("combs with J not bounded from above"), where the meaning is clear |
| 3, Issues 6, 7, 8, 9 | done |
| 4, F1, flows near the Cantor set | done; the words "so the end of the trajectory has a finite length and converges" are left out, and they are not needed (A3) |
| 4, F2, Supplement and Consequence | done; one sentence of the auditor is left out and should come back: Fix 1 |
| 4, F3, on what H may depend | done, word by word |
| 4, F4, first line of the proof of F5 (a) | done in part: "([2], Theorem 5(d)), and OO in [A] is the space of the odd W^{1,2} functions on the double cover" is missing: Fix 2 |
| 4, F5, credit; cosmetic (a), (b) | done. Cosmetic (c) (Lemma 10 (b): only the existence of k is used) is a remark; nothing was asked for |

## A3. The changed sentences at their places

**(N_e), 0.1. Right.** The example is right: F dz = (1+1/z)dz has a pole of order 2 at oo; there the flat surface is an infinite plane, no loops close, so 0 is the only end (q_0 = z e^z), and t = 1/z-1 = 1/q_0+O(q_0) would satisfy the empty condition (A) in Lemma 1. With (N_e) in 0.1 Lemma 1 and F2 are correct. For combs (N_e) is [A2], Lemma 14; F1 has no surface; F3 does not need (N_e). The new reference in Lemma 1 ([2], 5.1) says what is used: for a connected surface (N_e) does not depend on the embedding.

**Lemma 8, flows. Right; derived again.** C' = C with the four corners [(0,y) ~ (0,1-y), (1,y) ~ (1,1-y), (x,1) ~ (1-x,1), so all corners are one point with the ends of C]. H^1(C') = 0 and C' is compact, so the finite cover exists. X' is the complement of C' in the compact space P/~; so zeta(z) goes to the circle for z -> C', and R is bounded near C' and, as no y_j is on a fold, on dP.
(1) *Flux.* Trajectories that cross a curve in dt or ds have at most the flux int|R|^{1/2}|dz|. Each disc of radius rho has a circle of length 2 pi rho and meets dP in a set of length <= 8 rho. So the flux into B is <= C_1 del, for a trajectory that comes through a fold as well.
(2) *A trajectory that stops at a finite time t_0 and not in a zero or simple pole has a limit point in C'.* P/~ is compact. A limit point outside of C' would be a regular point, a zero, a simple pole, or a y_j. A neighbourhood of a y_j is an infinite cylinder; around the other points every passage through a small neighbourhood takes at least a fixed time, so there are only finitely many passages, and the trajectory stays there: it can be continued, or it ends in the zero or simple pole. This is the step in which the finite time is used; the convergence of the end of the trajectory is not needed.
(3) *Measure.* A point outside of B whose trajectory gets into B before the time l lies on one of the entering trajectories at a distance < l: measure <= l C_1 del. The others are in B. Both bounds go to 0 with del. Right.
(4) *(N_e)*: 1_{A^k} for A^k = M without the part over B and without |q_j| < r has only these jumps; variation <= 2C_1 del and const|m_j|, the second part at points near y_j. This is the definition in [2]. Right.
(5) "zeta is bounded": all end points are in D, so [2], Theorem 5 (a), gives nu on C with nu(C) = 0. Right.

**Supplement. Right; derived again.** F^2 = RG. The prescribed square is known up to O((zeta-y_j)^{n-1}), G is holomorphic and not 0 at y_j; so T exists (Laurent coefficients of the orders -2 to n-2). R-T = (kap-T)A BB/(1+A BB) has at y_j the order -2+(n+1) = n-1. All zeros of 1+A BB are near the y_j, n+1 at each, simple for large |A|; T is large there, so they are poles of R. A is avoided if A = -1/BB(zeta) for a zeta on a fold: a null set. R/kap -> 1 on the circle, so R has as many zeros as poles in D, and the number of the points of odd order is even. A program (two ends, n = 4, random numbers g_{j,k}) confirms: relative error of F^2 of the order 5 = n+1 at both ends, winding number 0, 14 simple zeros and 10 new simple poles.
**Consequence for surfaces. Right.** dq_j/q_j = F dzeta/m_j. With g_{0,k} = 0 for k <= 2N+2 q_0 = zeta+O(zeta^{2N+4}), so for n, k <= N the principal parts and the coefficients at 0 are the same. [g]_{1,2} = g''(r)/2-c g'(r), so K_{1,2} becomes K_{1,2}-conj(c)K_{1,1}: all numbers are polynomials in c, conj(c), d_N(r). "Solvable with D_1 = 0" is a formula with quantifiers, and (b) allows them. So no finite part is sufficient for all surfaces.

**The others.** *4.1:* right: W(s_0+a) = W(s_0-a), so by [1], 1.3, the two points agree, which means phi_{2a}y = y for all small a, or phi_{s_0+a}x = iota phi_{s_0-a}x, that is, phi_{2s_0}x = iota x, excluded by [1], Lemma 0. *4.3, 0.3, F2 (b), (c), F4, F6 (c), 6.5:* right. *F5 (a), new lines:* right: q^{-1/2} = (z-r)^{-1/2}-(c^*/2)(z-r)^{1/2}+..., so P and Q are the same functions, and p+p' changes by -c^*. *Section 7:* the new numbers are nested as they must be: -2.7608, -2.6809, -2.6686, -2.6667. *Credit:* right as far as I can compare; the formula agrees with the one quoted by the auditor (12 digits, r = 0.2, 0.45, 0.8). I have not seen the papers.

## A4. Fixes

**Fix 1 (one sentence; end of the Supplement).** The Consequence uses the natural coordinates, the Supplement speaks of F only. After "at y_j.*" add: "*So the natural coordinates q_j [dq_j/q_j = F dzeta/m_j] can have arbitrary Taylor polynomials (zeta-y_j)+... of the order n+1.*"
**Fix 2 (reference; first line of the proof of F5 (a)).** After "its embeddings are the injective holomorphic maps of D" add: " ([2], Theorem 5 (d)), and OO in [A] is the space of the odd W^{1,2} functions on the double cover, because almost all orbits run in D".
**Fix 3 (outdated line; Section 9, point (13)).** "W is Lipschitz up to the Cantor set" belongs to the old proof. Replace by: "the flux into a small neighbourhood of the Cantor set, also through the folds".
**Fix 4 (cosmetic; first lines).** Names of the published files, as in constructor_A_ends_final.md: "[B1], [B2] = constructor_B1.md, constructor_B2.md (target -9)", and without "I read the parts of [A2] in parts_A2".
**Fix 5 (cosmetic; CHANGES_B_ends_v2.md).** Add the points of A1 that are not described, and write "No statement of F1, F5 (a), (b) and F6 changes, except ...; F2 and F3 have the hypothesis (1)".

**Verdict: VALID WITH FIXES.** All 25 changes are correct at their places; the two new pieces of proof (flows near the Cantor set, Supplement) are complete.

# B. constructor_A_ends2_final.md (md5 ba9d6ec598872de0074fc4eaddb4750c) against constructor_A_ends2.md (md5 8b515a07d0629d0427ae4e7ab666f529, the audited text)

## B1. The list against the differences (program)

* The 32 old texts of Section 14 occur exactly once in the audited text; replaced by the new texts they give the final version (without Section 14) letter by letter, and undone they give the audited text back (up to one empty line). So every difference is in the list, and every listed change is made.

## B2. The requests of the audits

| Request | Changes | Result |
|---|---|---|
| 1, Issue 1 (T1, a_0) | 6, 7, 8 | done; the last sentence of T1 ("For a finite set I in (b2) one may add x_1 to I") is left out, it is clear |
| 1, Issue 2 (T2, border line) | 11 | done, with a useful addition on (b1) |
| 1, Issue 3 (T3, new proof of E5) | 9, first lines, (i) to (vii) | done and completed; see B3 |
| 1, Issue 4 (T4a, T4b) | 9, (2) and (iii) | done; see B3 |
| 1, Issue 5 (a), (b), (c) | 12, 5, 13 | done; (b) with an own argument that is simpler |
| 1, Issue 6 (T6) | 15 | done |
| 1, Issue 7 (T7, the space (i)) | 14 | done; the text of the auditor has a gap: B3 |
| 1, Issue 8 (a), (b) | 10, 16 | done |
| 2, Issues 1, 2, 3 | 18 to 20; 21, 22; 17 | done, word by word up to the notation |
| 2, Issues 4, 5, 6, remark to 12.5 (1) | 26; 24; 23, 24; 25 | done |

No request is missing.

## B3. The new proof of Theorem E5 (change 9), step by step

*Frame.* SS_1 in AA_1, SS_2 in AA_2, disjoint analytic sets, Lusin: BB contains AA_1 and does not meet AA_2, so for sig in SS "sig in BB" means "balanced embedding". That AA_1, AA_2 contain other sig does no harm. **Right.**
*(i)* **Right.** The law of (x,s) is absolutely continuous, so Phi_k -> phi in measure gives Phi_k(x,s) -> phi(x,s) in measure; Phi_k can be chosen from a countable dense set by a Borel rule. "Has a density" does not depend on sig, because rho > 0.
*(ii)* **Right.** f(phi_s x)-f(x) = int_0^s f_phi(phi_a x)da for a.e. (x,s); so it holds a.e. on Om at (x_i,a_i), (x_i,b_i), and the sum telescopes at the vertices. The polygons of [B1]: for fixed x and a null set N of times only a null set of points y has a psi-orbit that meets phi_N x (last sentence of (S2)). If both orbits belong to one point x: with x' = phi_a x, a random, the time is s-a; given the crossing point p the time s-a is still spread out, and p has a density by [1], Remark (1). Right.
*(iii)* Right with one constant: Fix 4.
*(iv)* **The conclusion is right, one reason is not: Fix 1.** "Z is injective off a null set" is [1], 1.3, and its proof uses (S), which is not assumed here. Without (S) it is false [two copies of a surface, each with one half of its measure, and the same Z: (E1), (E2), (E3) hold]. What is needed is true, because on an exact cylinder (E2) is an equality. The count of the jumps is right: a half-orbit in V'' has a finite time in A^k and starts in it, so 1_{A^k} jumps in V''.
*(v)* (0): Fix 3. (1) right; the space of the f_phi need not be complete without (S): Fix 5.
*(2)* **Right, with Fix 1.** Recomputed: Koebe on |q_1| < rho_1/2 gives the radius rho_1/8, so 64 pi/rho_1^2; off the disc 2|h_phi|^2+2|S_phi|^2; in the disc, with D = sum d_nq^n, pi sum n|d_n|^2(rho_1/2)^{2n} <= pi m^2 max n(4/9)^n = (4 pi/9)m^2 (n = 1).
*(3)* **Right**: countable quantifiers; for sig in SS_2 the negation of E4' for all k contains the one for rational k.
*(vi)* **Right.** Balance points and the equations (B1), (B2) are statements on power series at the ends, so (S) is not needed. (1-1/m)k can be approximated within the bound C. k_m -> k a.e. by (0) and the normalization at x_1; the integrals in (10.6) converge, because S+k_m has the pole of h at x_1 and the derivatives converge in L^2 off it.
*(vii)* **Right.**
*Second proof* (blind reader 4): the two sentences describe his Section 1 correctly.
**Remark on the space (i) (change 14): a gap, Fix 2.** "They determine sig up to isomorphism" is false as it stands: replace mu by mu/2 and keep the flows and Z_0. All conditions of the Remark hold ((E2) has "<="), and the new surface is not isomorphic to the old one. In [1], 3.12, the isomorphism of M' and M comes from the injectivity of Z' and from equality in (1.6), and both use (S). With these two conditions among the data the rest is right: I went through Lemma 9 of [1] and 3.5 of [2]; (S) of the second pair of flows is used only in (d) and (e), and there the injectivity of the curves replaces it. Nothing else depends on this Remark.

## B4. The other changes at their places

* **1 to 4, 10, 12, 13, 15, 16:** right. 13 and 15 agree with E3 (b), E4' and E4 (iii). **11:** right; one word: Fix 6.
* **5** (10.8): **right**, and simpler than the text of the auditor: the energies of the maps h_n themselves are bounded by (10.6); h is finite a.e., because the k_n are bounded in measure; the convex combinations of the tails converge a.e. to the same limit, so k is this limit. The next sentence of the old text ("Then h satisfies (E1)") fits.
* **6, 7, 8** (a_0): right: for L(z) = z/(1-z/a) the second coefficient of L o Z at x_0 is 0 if and only if a = -c_0/kap_0. It is the sign of [E], Proposition 11.
* **17 to 20** (Lemma 14): **right, recomputed.** Along phi: |s'-s| <= 2dr and |t'-t| <= 6dr; s in Sig gives |s'| < l-2dr; |t'| < r-10dr and w(t') in P give t' in T; for t in T |t'| < r-4dr; |sig_0+s| > 6dr and |s| < l-6dr give s' in Sig. The rest are lines and levels of a flux O(dr). Along psi: |t_1-t| <= del_r, so t_1 is in Sig or ||t_1|-l| <= 2del_r. The sets that are cut off have a measure O(dr), O(del_r), as (S) allows.
* **21, 22, 23, 25:** right. **26** (additive constant): right: U_a(a(z-x_1))-U(z) = int(log a-log^+(a|w-x_1|)+log^+|w|)dnu, increasing in a, with the limits -oo and oo.
* **24, Lemma 16':** **right, derived again:** k_0 = int min(0,log|w|)dnu over the other charges, |w| >= e^{b/m_1}/4, so -K <= k_0 <= 0; u+k_0 <= m log(1+|Z|); for u > K+m e^{(u-K)/m} > e > 2, so |Z| >= (1/2)e^{(u-K)/m}. *Second proof of E6 (c):* right, one reference is missing: Fix 7.
* **27:** the second proof is shortened too much: Fix 8. **28:** right. **29:** right, the identity is r_{A_y}(w) = h'(y)/(w-h(y)), its derivative in x is -h'(x)h'(y)/(h(x)-h(y))^2; one restriction: Fix 9. **30 to 32:** right at the time of writing; Fix 10. All numbers quoted from [Co] exist in the published version 1.2.

## B5. Fixes

**Fix 1 (to be fixed; Section 11, (iv) and (2)).** In (iv) replace "Z maps the cylinder of an isolated end onto a punctured neighbourhood of the end point, and Z is injective off a null set. So if x' has the end point of an x_j of the list, both have the same cylinder near the end; if not, small cylinders of x' and x_j are disjoint." by: "Z maps the cylinder V of an isolated end onto a punctured neighbourhood of the end point, and by the form of mu and q int_V h(Z)|Z_phi|^2dmu = 2 int_{Z(V)}h dA. So by (E2) Z_phi = 0 a.e. on the set of the x not in V with Z(x) in Z(V). [(S) is not assumed, so Z need not be injective on X.] On cylinders Z_phi is not 0. So disjoint cylinders have disjoint images and different end points; if x' has the end point of an x_j of the list, both have the same cylinder near the end; if not, small cylinders of x' and x_j are disjoint." In (2), after "by Koebe's theorem |h-c| <= 8/rho_1 off {|q_1| < rho_1/2}", add: ", up to a set on which h_phi = 0 [by the remark in (iv), which also gives that h has not the value c on |q_1| < rho_1]".
**Fix 2 (to be fixed, or delete the Remark; Section 11, the space (i)).** After "(0.1) for e^{i th}nu, such that" insert: "Z_0 is injective on X outside of a null set, (E2) is an equality for all h that are 0 where Cc nu = 0, and". After "([1], 1.3, and (P))" write "([1], 1.3 with (1.6), and (P))". After "They determine sig up to isomorphism" add: "[x -> (Z_0(x),eps(x)) is an isomorphism onto the surface of e^{i th}nu, as in [1], 3.12]".
**Fix 3 (small; (v), (0)).** The number of the sides may depend on (y,y'). Write: "A partition of Om = M x M x [0,1] into countably many sets, and on each of them a random polygon from y to y'; Om has a finite measure ...".
**Fix 4 (small; (iii)).** A jump of the rest can also lie in {|q_j| < 1/i}, so the bound C_j is not exact there. After "because sum_{j > i}C_j -> 0" add: "; after passing to a subsequence this variation is <= 2^{-i}, and C_j is replaced by C_j+2^{-j}".
**Fix 5 (small; (1)).** "because an f in HH that is orthogonal to all f_i is orthogonal to a dense subspace of LL" by "because an element of the closure of {f_phi : f in HH} that is orthogonal to all (f_i)_phi is orthogonal to a dense subspace of LL".
**Fix 6 (wording; 8.3).** "(b1) decides whether there is a solution with x_0 at oo" by "(b1) reduces the question whether there is a solution with x_0 at oo to finite sets of ends".
**Fix 7 (reference; 12.4, second proof of (c)).** Lemma 5.1 of [Co] gives (E1), (E2), (E3), (E5) for the limit, not (E4). After "Lemma 5.1" add ", with (E4) for the limit as in [Co], Section 8.4,"; and "the longest atom" by "the longest atom (the first one, if there are several)".
**Fix 8 (wording; 8.1, bracket).** The last clause is proved by the blind reader only if M has a branch with (N_e). After "has density 1 at an end point" add: " (proved there if M has a branch with (N_e); otherwise it is read off from the definition of an end)".
**Fix 9 (wording; 10.7 (5)).** "so h is injective there and h' is not 0" by "so h is injective on the union of the components on which it is not constant, and h' is not 0 there; that there are no others follows as in Step 6".
**Fix 10 (status; 13.4, first lines).** Blind reader 3 has finished (21:15 PT): all parts proved, no statement corrected. The proof of Theorem E5, Lemma 16', the second proof of (c) and 12.5 (4) were read and derived by one more reader (this file). In the published folder the first part is called constructor_A_ends.md, and its md5 is no longer 6272b5fd...; in the first lines quote it as "constructor_A_ends.md, final version".

**Verdict: VALID WITH FIXES.** Theorems E3, E4', E5, E6 and all statements are unchanged and right; the new proof of Theorem E5 is complete with Fix 1 (one false reason, replaced by one line) and Fixes 3 to 5 (formal). Only the Remark on the space (i) has a gap in its claim; Fix 2 closes it.

*Addition, 21:46 PT.* Version 2 of this text (constructor_A_ends2_final_v2.md, md5 6384ff4763033618cf24f38f34121a76) has a reason in Section 11, (iv), of its own: by (E2) almost every value has at most one preimage in the union of all cylinders. This is right, it covers cylinders that overlap as well, and it replaces Fix 1. The Remark on the space (i) is withdrawn; this settles Fix 2. The published copy (md5 9a26760be36cb6038c0e8564971cd222) is this version with Fixes 3 to 10; all of them are entered correctly (comparison by a program).

# C. constructor_B_components_v2.md (md5 d8a62bb1575d3c0e02d58d66c3ffebd4) against constructor_B_components.md (md5 c9865cfa948e963976ec28ad6c018bfc, the audited text)

30 December 2026, 21:41 to 21:50 PT. The published copy is version 2 (same md5).

## C1. The list against the differences (program)

* parts_B2/replacements.py: 22 pairs; each old text occurs exactly once in the audited text; replaced they give version 2 letter by letter, undone they give the audited text back. The comparison word by word shows 35 places, all inside of the 22 pairs. CHANGES_B_components_v2.md describes all of them, except the two status lines.

## C2. The requests of the two audits

| Request | Result |
|---|---|
| 1, F1, F2, F3, F4, F6 | done, word by word |
| 1, F5 (Corollary, second sentence) with the example 3.5 | done; the example is Section 5.4, shortened (C3) |
| 1, C1 to C4 (cosmetic) | done |
| 2, Issue 1 (H3 (c): there has to be an end; (d); 3.1) | done, word by word |
| 2, Issues 2, 3, 4, 5 | done, word by word |
| 2, Issue 6 (optional: the R_c cannot be omitted) | done, new Section 4.6 and one sentence in Theorem H6 |
| 2, Issue 7 (credit) | done |

No request is missing.

## C3. The changed sentences and the two new pieces of proof

* **H3 (c), (d). Right.** For an end x_0 balance leaves only Z = a/t+b, so the free disc of t is at 0; without an end every Moebius map is allowed, and its pole is the free number w_0. The example: t = 1/zeta-c+O(zeta), so 1/(t-w_0) = zeta+(c+w_0)zeta^2+..., bounded by 1/del, and Pick's inequality gives |c+w_0| <= 2(1-del); w_0 = 0 would give |c| < 2. The sentence after H3 (which part is used for (1) and (2)) is right; del = 1/m is enough, because a smaller del is a weaker condition.
* **4.6 (the R_c cannot be omitted). Right; derived again.** gam = 0, del = 1, so y_0 is at oo, and b_{1,2} = 0 is the only equation. i = 0: J(T_0) is a polynomial in 1/zeta, and so is S_J^0+s_0 with the same principal part; so LS_0 = 0. On X_1 the constant term cancels (y_1 = y_{e(1)}), the other coefficients of J(bet p) are O(bet). i = 1: w_1 = bet/(bet p) = 1/omega-c_1^*, a polynomial in 1/omega, so LS_1 = 0; on X_0 w_1 = bet/T_0 = bet zeta/(1-c_0^*zeta) = O(bet) with the value 0 at y_0. The right side of (4.1) is >= const(N)|J|^2|y|^2, since J -> (s_n) is triangular and the kernels are independent. So the quotient of the two sides is O(bet^2). *Own program* (c_0^*, c_1^* = 2, 2.5i and 3, 3; N = 1, ..., 5): the largest quotient is proportional to bet^2 for every N (for example N = 3, c = 3: 715, 6.89, 0.0687, 0.000686 for bet = 0.1, ..., 0.0001). By H5 (a) there is no balanced embedding. One wording: Fix C1.
* **5.4 (example for F5). Right; derived again.** (1) S without I is a disc, the folded open arcs do not change this; E is closed and has positive length, so a set of orbits of positive measure crosses E, and a value there cannot be in O, because Z_0 is a homeomorphism from X\E onto O and the orbit leaves every compact part of X\E; one point is not enough, since a.e. orbit avoids a given point. So O is a disc. (2) v_n = inf_{k > n}chi_k has the Dirichlet integral <= 2^{-n}; u_n = hv_n is 0 at the gaps that are not folded in X_n, and h is continuous along the orbits through E; so u_n is in W^{1,2}(X_n). On a closed surface the integrals of |d u|^2 and |dbar u|^2 agree (the integral of the Jacobian is 0); dbar u_n = h dbar v_n -> 0, so v_nh' -> 0 in L^2, and v_n -> 1 a.e. by Borel and Cantelli. So h' = 0. The remark at the end is right also if other components have ends: the image of another a.e. open component contains a disc, and a surface without ends whose embedding leaves a disc free has a bounded one.
* **0.1, (N_e), converse: right:** in {|q_j| < 1/n} there is the part j (if j <= J_n) and a rest r_{n,j}, and the sum over n and j of the r_{n,j} is finite. This is the exact form of what I asked for in Fix 4 of part B. **An isolated end lies in one component: right.**
* **Corollary, second sentence; 1 (a); 2.2, 2.3; 3.1 (c); 4.4; 4.5 (c = 0); 5.2; 5.3; 0.2; Section 6:** right at their places. 4.4: L_2 has the determinant -eta before the division, |gam del| = 0, and S_1^2 = 1/zeta because c^* = 0. 5.2: del_j <= rho_j/2 keeps the circles inside of B_j.
* No sentence that was not changed contradicts a changed one.

## C4. Fixes

**Fix C1 (wording; 4.6).** The coordinate at y_0 is q_0 = zeta+c_0^*zeta^2+..., not zeta; in q_0 J(T_0) has a regular part. Replace "For i = 0 J(T_0) has no regular part except the constant, and" by "Let y_0, y_1 be the only points y_i. For i = 0 J(T_0) and S_J^0 are polynomials in 1/zeta with the same principal part at y_0, so J(T_0) = S_J^0+s_0 and LS_0 = 0, and", and "so J(w_1) has no regular part except the constant, and on X_0" by "so in the same way LS_1 = 0, and on X_0".
**Fix C2 (published folder).** blind_statements_components.md still has H3 (c) without the hypothesis (it is the text that the readers had). Add one line at its top: "Theorem H3 (c) needs at least one end; see constructor_B_components.md."
**Fix C3 (optional; sheet, Theorem 4 (g)).** After 4.6 the sentence "In the second criterion they cannot be omitted." can become "They cannot be omitted."

**Verdict: VALID WITH FIXES.** All 22 changes are correct at their places; 4.6 and 5.4 are complete proofs.

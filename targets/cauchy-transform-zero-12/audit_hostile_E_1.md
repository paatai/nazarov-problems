Curated by Paata Ivanisvili

# N054, constructor_A_ends.md: hostile audit, part 1 (Sections 0, 1, 2, 3, 5)

Audited text: `EX/n054_ends_audit_version/constructor_A_ends.md`, md5 f95fd880e47cbc43fec74b9a98d15fd6. Audit started 30 December 2026, 19:43 PT; skeleton saved 19:44 PT; finished 19:57 PT.
Sections 4 and 6 are checked by another auditor; I did not read his report.

*Addition 20:09 PT: the version of 19:44 PT (md5 c1b9a18a...) settles Issues 1 and 2; see Section G. The verdicts below are for the version f95fd880....*

## Result

**Sections 1, 2, 3 are VALID, line by line. Theorem E1 is VALID WITH FIXES (one definition), Theorem E2 is VALID WITH FIXES, one of them essential.**
1. *Theorem E2 is false as stated:* "x_1 isolated" is defined for the surface only, and the sign may have jumps that accumulate at x_1. Then (ii) can hold and (i) fail (explicit counterexample, Issue 1). With the hypothesis "eps has no jumps near x_1" the theorem and its proof are correct. For every sign (i) => (ii) stays true (proof in C.3).
2. In 0.2 and E1 "end" is used without a sign (Issue 2); that (ii) contains only the surface needs two sentences more: X^ defined by crossing numbers, and the change of q by a factor (Issue 3).
3. No other gap: the double cover does not depend on the embedding, also for x_2 not isolated; OO is complete; the slit maps have full area; signs and the factor 2 pi in (3.1), (0.3), (5.1) are right (own derivation and own numerical test).
What E1 (a) and E2 take from Section 4 is not covered by this report.

## Verdict per statement (VALID / VALID WITH FIXES / GAP / WRONG)

| Statement | Verdict | Time (PT) |
|---|---|---|
| 0.1, Lemma 1 (isolated end, natural coordinate, residue, (0.1)) | VALID | 19:53 |
| 0.2 (setting, EMB, normalization), Theorem E1 as stated | VALID WITH FIXES (Issue 2: end without a sign); (a), (c) second sentence depend on Section 4 | 19:53 |
| 1.1, Lemma 2 (double cover independent of the embedding) | VALID | 19:53 |
| 1.2, 1.3 (connected, area) | VALID | 19:53 |
| Lemma 3 (completeness) | VALID | 19:53 |
| 1.4, Lemma 4 (parity, conjugate function) | VALID | 19:53 |
| Proposition 5 | VALID | 19:53 |
| Proposition 6 (slit map, full area, Z_th(x_2) = oo) | VALID | 19:53 |
| Proposition 7, 3.1 (area identity, signs, disc) | VALID | 19:53 |
| Theorem E2 (criterion), Section 5 | VALID WITH FIXES (Issue 1, essential: one hypothesis on the sign is missing; false as stated) | 19:53 |

## A. Tests on explicit examples

Own programs (19:51 PT), nothing of code_A was used. X = unit disc, x_1 = 0, x_2 = p = 0.45, q = z (a plane domain with a free boundary, so there are many embeddings). P from P' = -(1/2)z^{-3/2}(1-2gz+z^2)((1-z/p)(1-pz))^{-1/2} with P(p) = 0 and no constant term at 0, which determines g = 0.23136; Q^2 = 1/z-(p+1/p)+z.
| Test | Result |
|---|---|
| (0.3): R = p-p' against (1/2pi)int_{X^}\|(P-Q)_phi\|^2 | 0.462719 and 0.462706 |
| p-p' real, >= 0 | yes; c_* = 2.20950 |
| (3.1) for Z_b = 1/(1/z+bz-(1/p+bp)), b = 0, 0.7e^{0.9i}, -0.8, 0.5i, th = 0, 0.6, pi/2 | both sides agree to 5 digits in all 12 cases (example: 2.10878 and 2.10874, a(Z) = 0.36704) |
| c(Z_b) in the disc | yes, \|c-c_*\|/R between 0.03 and 0.75 |
| (5.1): area omitted by zet_lam, lam = 0, 0.5, 0.5i, -0.7+0.4i, e^{0.8i} | equal to pi del(1-\|lam\|^2) to 6 digits; 0 for \|lam\| = 1 |
| the author's program slitdisc.py for the same domain (w = z/(1-z/p), so c_w = c_z-1/p) | his disc: centre -0.0127194, radius 0.4627194; mine, shifted: -0.0127194, 0.4627194 |
| Im P, Re Q on the boundary | constant (10^{-15}): horizontal and vertical slits |
| Theorem E2 for the surface of m/z with a sign that jumps on small circles near 0 | (ii) holds, (i) fails: Issue 1 |

## B. Line by line: step - what I checked - result

| Step | What I checked | Result |
|---|---|---|
| 0.1, isolated end | mu = \|dW\|^2 for W = m log q; q unique up to a factor (a function invariant under the local translations of a cylinder is constant); an isolated end is an end in the sense of [2], Definition 5, with t_0 + ia_0 = -+2 pi m; Re m, Im m are not 0 by (P) | correct |
| Lemma 1 (a) | F holomorphic near x_1 without x_1, simple pole; no jumps of eps over the disc (no cancellation, [1], 1.3), so the orbits are those of dz/ds = 1/F | correct |
| Lemma 1 (b) | g in W^{1,2}, Cauchy-Riemann, injective by (E2) (the two sheets have half of the weight each), removable singularity | correct |
| (0.1) | q = y-cy^2+..., F dz = m d log q = [m/(z-z_1) - mc/A + O(z-z_1)]dz; C(nu)(z_1) = constant term | correct, sign and factor 1/A; needs eps = 1 on V_+ (it is assumed there, but not in E2: **Issue 1**) |
| 0.2, EMB | embedding exists ([B1]); maps with 0 -> 0, oo -> oo are z -> lam z | correct; "end" is used without a sign: **Issue 2** |
| 1.1 | lift t exp((1/2)int_0^s Z_phi/Z): measurable, group law, commutes with j and iota | correct |
| Lemma 2 | (3.2) of [B2] for Z and Z' at the same time; for typical x the points y near x_1 and y' near x_2 with (3.2) have positive measure (Lemma 10 of [2] for both embeddings); so arg(Z'/Z) has the increment 0 along a.e. closed polygon; path independence and measurability as in [B1], 2.2, 4.2 | correct, also if x_2 is not isolated; even log(Z'/Z) is a function on X |
| 1.2 | the part of M^ over V_+ is one punctured disc in tau, j maps it to itself | correct |
| (1.1) | zet = Z^{-1/2}, \|zet_phi\|^2 = \|Z\|^{-3}\|Z_phi\|^2/4, dA(z) = 4\|zeta\|^{-6}dA(zeta) | correct |
| Lemma 3 | sum of \|w_{n+1}-w_n\| is even, so [B2], Lemma 3 applies on M; c_N bounded by Poincare on the disc at x_1; logarithmic cut-off after truncation | correct |
| 1.4 | grad u . grad w_2 is odd and integrable (w vanishes near x_1) | correct |
| Lemma 4 | k well defined on X^ (signs under iota and j cancel), k in L^2_loc, div k = 0 by 1.4, ik = grad Phi, Phi odd; v_phi = -u_psi, v_psi = u_phi | correct |
| Proposition 5 | functional bounded by Poincare; u harmonic near x_1 (all test functions by 1.4); w_A = Re(bet tau+...); P_A-A/tau odd, so no constant; uniqueness by the density in Lemma 3 | correct |
| (2.2) | Green's formula at \|tau\| = e with the inner normal: e int(x_A d_rw_A - w_A d_rx_A)da = 2 pi Re(A bet) | correct |
| (2.3) | P_i = iQ, e^{i th}cos th = (e^{2i th}+1)/2, i e^{i th}sin th = (e^{2i th}-1)/2 | correct |
| Proposition 6, (2.4) | test function H(P), H_a = h, cut off near the pole; grad u . grad H(P) = h(P)\|P_phi\|^2; the part \|P\| > 2N of U_N gives -int h dA; large values of P away from x_1 are allowed, since H is bounded with bounded derivatives | correct; so P_A covers a.e. point of C exactly once. Neumann condition for Re P_A = slits, and full area is proved, not assumed |
| Z_th in EMB | (E2) with equality (int_M = int_{X^} for even functions, zeta -> zeta^{-2} is 2 to 1); (E3) by [B1], 5.4; c = -2b(th) | correct |
| Z_th(x_2) = oo | most loops of x_2 are small for Z_th and for Z_0 at the same time; Z_0(c) has the winding number +-1 about 0, so the lift ends at (x,-t); the disc about z_2 without 0, oo has two disjoint preimages under zeta^{-2} | correct, x_2 need not be isolated |
| Proposition 7, (i) | area inside zet(\|tau\| = e) is pi(e^{-2}-\|b_Z\|^2e^2-...); so a(Z) is finite | correct |
| Proposition 7, (ii), (iii) | -e int x d_ru da = pi e^{-2}+pi Re(A^2(b_Z-b(th)))+o(1), A^2 = e^{-2i th} | correct, sign and factor 2 pi; numerically confirmed (A) |
| 3.1 | \|del\| <= Re del; disc; equality only for Z_th; (d) with a(Z_{pi/2}) = 0 | correct |
| E2, (i) <=> (ii) | [2], Theorem 5 (a), (b); affine normalisation; 0 in the disc | correct if eps has no jumps near x_1; **false as stated without this: Issue 1** |
| E2, (ii) <=> (iii) <=> (v), (iv) | \|p+p'\|^2-(p-p')^2 = 4Re(p conj p'); (2.2) with bet(A) = e^{-i th}b(th); C(nu_Z)(0)/m = -c(Z), c(Z') = c(Z)+f''(0)/2 | correct |
| (5.1) | int\|K_phi\|^2 = (1/4)2 pi R = pi del; 2 pi del(1-Re lam) = pi del\|1-lam\|^2+a | correct; numerically confirmed |
| uncountably many | normalized variation g, coefficients -(1/pi)int mu w^{-3}, w^{-4}; w^{-3}, w^{-4} independent on H; implicit function theorem | correct; f_mu o Z is an embedding for every mu that lives off Z(M), as in [B2], 4.1 |

## C. Points that decide the validity, with my own derivation

**C.1 One double cover (Lemma 2).** Let c be the curve Z(Lam(x)) for a typical closed polygon; it avoids 0 and oo. For y near x_1, y' near x_2 (sets of positive measure, by Lemma 10 of [2] for Z and for Z') Z(y) is in the component of 0 and Z(y') in that of oo of S^2\c, so by (3.2) in [B2]
 n_x(y,y') = ind_c(0,oo) = -(1/2 pi)(increment of arg Z along Lam(x)).
The left side belongs to the surface. So arg Z and arg Z' have the same increment, and Z^{1/2} changes its sign along Lam(x) if and only if n_x(y,y') is odd. This is a definition of X^ by the surface alone (Issue 3). No Riemann surface and no isolated x_2 is needed.

**C.2 The disc without Section 4.** With A = e^{-i th}: D(Re A(zet-P_th)) = int|zet_phi|^2+int|(P_th)_phi|^2-2 int grad Re(A zet) . grad Re(AP_th) over |tau| > e, and the three terms are pi e^{-2}-a(Z), pi e^{-2}, 2 pi e^{-2}+2 pi Re(A^2(b_Z-b(th))). The first uses only that zet is injective, the second the full area (2.4), the third only the weak equation of P_th with the test function
k Re(A zet). Hence (3.1), and Re(e^{-2i th}(b_Z-b_*)) <= del for all th.

**C.3 The equation at x_1 and the sign.** Let x_1 be an isolated end of (M,iota), eps ANY branch for which x_1 is an end, Z in EMB, nu = nu_Z. Near 0 F = Cc nu = sig F_0, F_0 = m/z-mc(Z)+O(z), sig = +-1, and on the jump set J of sig |nu| = |F_0||dz|/pi. So the number n(rho) of the points of J on |z| = rho satisfies int n(rho)d rho/rho <= C|nu|(B(0,r)) < oo.
Hence there are arbitrarily small rho with n(rho) = 0; there sig = 1 on the whole circle, since almost all half-orbits of the end cross it with eps = 1. For these rho
 (*)  int_{|w| > rho}dnu(w)/(0-w) = (1/2 pi i)oint_{|z| = rho}F(z)dz/z = constant term of F_0 = -mc(Z)
[the inner charges give 1/w-1/w = 0, the atom gives 0]. *So for every sign: nu is a solution at x_1 if and only if c(Z) = 0 AND the limit in (0.2) exists.* If eps has no jumps near x_1, or more generally if |nu|(B(0,r)\{0}) = o(r), the limit exists. [In the second case H^1(J n {r < |z| < 2r}) = o(r^2), so (r,2r) contains some rho with n(rho) = 0, and
for r < rho' < 2r the integral differs from (*) by at most r^{-1}|nu|(B(0,2r)\{0}) = o(1).] So (i) => (ii) in Theorem E2 is true for every sign; (ii) => (i) is not (Issue 1).

**C.4 Which solutions does Theorem E2 cover (with the fix of Issue 1)?**
| | |
|---|---|
| Covered | finite complex measures nu with C(nu) = 0 \|nu\|-a.e., exactly one atom, the atom isolated in supp nu, nu(C) not 0, connected surface M (of e^{i theta}nu, theta generic). The masses m and nu(C) are arbitrary (they are the residues m_1, -m_2). The support is arbitrary away from the atom; it may be unbounded, x_2 = oo need not be isolated |
| The sign | enters only through "exactly two ends" and "no jumps near x_1"; (ii) itself is a condition on (M,iota) with two marked ends. So on a given surface either all such signs have a solution of this kind or none |
| Not covered | an atom that is a limit of charges (then (ii) is necessary, not sufficient); two atoms with nu(C) = 0 (Section 6, case (C)); three or more ends; surfaces that are not connected; the comb itself: (P) excludes the direction theta = 0 of positive measures, so for nu >= 0 the criterion is one for M(e^{i theta}nu), not for (H,tau,J) |
| Trivial cases | one end: always solvable ([2], Theorem 5 (c)); a surface with only one embedding: R = 0, and (ii) says p = p' = 0, that is, c = 0 |

## D. Issues with the text of every fix

**Issue 1 (essential; Theorem E2 is false as stated; the hypothesis on the sign near x_1 is missing).** "Isolated end" is defined in 0.1 for (M,iota), without the sign, and E2 only says "x_1 isolated". Then eps may have jumps that accumulate at x_1. Section 5 uses Lemma 1 (b), which assumes eps = 1 on V_+ ("the limit exists, since x_1 is isolated").
*Counterexample.* M = (C\{0}) x {1,-1} with dW = m dz/z, Re m, Im m not 0. It is connected, satisfies (S) and (P), has the two ends 0 and oo, 0 is an isolated end with q = z, and EMB = {z}. So P = Q = 1/tau, p = p' = 0 and (ii), (iii), (v) hold. Let sig = -1 over the discs G_k with centre r_k = 2^{-k} and radius r_k^2, k >= 3, sig = 1 elsewhere,
eps' = sig eps. eps' has finite variation (the flux through bd G_k is <= C|m|r_k); a.e. half-orbit meets only finitely many G_k, most small loops meet none, and (N_e) holds with A^k = {1/k < |z| < k}. So (M,iota,eps') has exactly the two ends 0 (residue m) and oo. The only candidate for (i) is nu' = m del_0+charges on the circles bd G_k, and
|int_{|w| > r_k}dnu'(w)/(0-w)| -> 2|m|/pi (computed: 0.6886 for |m| = 1.0817), while this integral is 0 for the circles that miss the discs. The limit in (0.2) does not exist, nu' is not a solution, (i) is false.
*Fix.* In 0.1 add: "Let eps be a branch. x_1 is called an isolated end *of (M,iota,eps)* if V can be chosen such that eps = 1 on V_+; that is, eps has no jumps near x_1, or: x_1 is an isolated point of supp nu_Z for one, and then for every, Z in EMB. An isolated end of (M,iota) can be a limit of jumps of eps." In Theorem E2 replace "x_1 isolated" by "x_1 an isolated end of (M,iota,eps)". In Section 5
replace "(the limit exists, since x_1 is isolated)" by "(the limit exists, since eps = 1 near x_1)".
*Addition, if wanted (proof in C.3):* "For an arbitrary branch for which x_1 is an end, (i) implies (ii), and (i) holds if and only if the limit in (0.2) exists for some Z in EMB with c(Z) = 0. It exists for all Z in EMB if the variation of eps over {|q| < r} is o(r) for r -> 0; in this case E2 holds as it stands."

**Issue 2 (to be fixed; 0.2 and Theorem E1).** [2], Definition 5 defines ends only for a sign (A in M_+), but E1 has no sign. *Text* (0.2, after "isolated or not"): "An *end of (M,iota)* is an end in the sense of [2], Definition 5, for some measurable eps_0 : M -> {1,-1} with eps_0 o iota = -eps_0; we fix such an eps_0 for x_1 and x_2. Lemma 10 and 1.2, 1.3 in [2] use the sign only in this way: the loops and
half-orbits lie in {eps_0 = 1}, so no point of them is the image under iota of another one. EMB, P, Q, c_*, R do not depend on eps_0." (E1 needs only two ends; the surface may have more.)

**Issue 3 (to be added; "only (M,iota), the two ends and the natural coordinate occur").** X^ is defined with an embedding, and q only up to a factor. *Text* (after Lemma 2): "By the proof X^ is the double cover of X in which a closed polygon Lam(x) lifts to a closed polygon if and only if the crossing number n_x(y,y') is even for y near x_1 and y' near x_2; so it is defined by the surface and the two ends." *Text* (after Theorem E2): "If q is replaced by
lam q, EMB is replaced by lam EMB and c by c/lam; so c_* becomes c_*/lam and R becomes R/|lam|, and (ii) does not depend on the choice of q."

**Issue 4 (wording; plain words in Section 0).** A *solution* has C(nu)(0) = 0, and three restrictions are missing. *Text* for the first two sentences: "Let nu be a finite complex measure with one atom x_1 = 0 of mass m, which is isolated in supp nu, with nu(C) not 0, with C(nu) = 0 a.e. off the atom, and with a connected surface. The surface then has exactly two ends: the atom x_1 and the point x_2 = oo. All measures with the same surface and the
same sign and with x_2 at oo are, up to maps z -> az+b, obtained from nu by the maps f ..."

**Issue 5 (cosmetic).** (a) Bracket after E1: zeta^{-2} maps horizontal and vertical lines to arcs of cardioids; confocal are the parabolas zeta^2. Write "onto the sphere without arcs which in the coordinate 1/z are arcs of parabolas with the focus 0, opening to the right for P and to the left for Q". (b) Lemma 1 (a): add "eps has no jumps over the disc, since nu is the image of the jumps without cancellation ([1], 1.3)". (c) The published
files are constructor_B1.md and constructor_B2.md in target -9 (md5 7e19e7e9..., 183e1bb1...); the numbers quoted here agree with them, and Lemma 13.4 (b), Proposition 13.8 in [Co] are right.

## E. Quotations, black boxes, what was not checked

*Quotations, compared with the published copies (branch of 30 December 2026, 19:40 PT):* [2], Definition 5, Lemma 10, 1.2, 1.3, Theorem 5 (a), (b); [1], Lemma 1 and 1.3; [B1], 1.4, 2.2, 2.3, 4.2, 5.4 and Theorem B1; [B2], (0.1), 1.2, Lemma 3, (3.2), 4.1; [Co], Lemma 13.4 (b), Proposition 13.8. All exist with these numbers and say what is used; the hypotheses (connected, (S), (P)) are those of 0.2.
[B2], Lemma 3 is used for even functions on M only, as it must be. [B2], 4.1 is stated for one special dilatation; its proof of (E1) to (E3) works for every f_mu that is conformal off a compact set outside of Z(M).
*Classical facts used:* Poincare, Weyl, Gronwall's area formula, measurable Riemann mapping theorem with holomorphic dependence, implicit functions: correctly.
*Not checked:* Sections 4 and 6 (other auditor); so the statement "every number of the disc is attained", E1 (c), second sentence, and in E2 the direction (ii) => (i) for |c_*| < R rest on Section 4. For |c_*| = R Sections 1 to 3 suffice. The programs in code_A were read and run (19:57 PT): test_disc1, test_disc1b, test_fill agree with the claims (all random maps inside the disc; omitted area of S equal to pi del to 6 digits); test_disc2 did not finish within my limit of 60 seconds. The proofs in [1], [2], [B1], [B2] were not checked again.

## F. Does Theorem E2 give what reader G of the panel asked for (two ends)?

**Yes for the case that reader G names first, and only for that case** (with the fix of Issue 1, and if Section 4 is valid). In Section 4 of his report he asks for "a condition on the surface and the sign (on the comb) that holds if and only if a balanced embedding exists", for connected surfaces whose ends are all isolated and for combs with isolated atoms, and he names as first case "two ends, one at oo; the
values that the field at the other one takes over all embeddings, suitably normalized, fill a disc given by two slit maps". This is Theorem E1: the values C(nu_Z)(0) = -mc(Z) fill the closed disc with the centre m(p+p') and the radius |m|(p-p'), and p, p' are the coefficients of two slit maps; the slit maps live on the double cover branched at the two ends, not on the surface itself. Theorem E2 (ii),
|p+p'| <= p-p', is then a necessary and sufficient condition, it contains only the surface with its two ends, and the sign enters only through the hypotheses. It is slightly more than he asked for, since the end at oo need not be isolated. It does not give the rest of his item: two atoms with nu(C) = 0 (there the range is in general not a disc, Section 6), three or more ends, surfaces that are not
connected, and combs with isolated atoms (positive measures in the direction theta = 0, which (P) excludes). He also connects the criterion with the question where a Borel condition can exist; the text does not discuss whether (ii) is a Borel condition on the data of the surface. So E2 settles his first case and leaves his item open as a whole.

## G. The 19:44 version

File `constructor_A_ends_1944.md`, md5 c1b9a18a943cc2d64242030c282077c2, compared word by word with the version audited above (md5 f95fd880...). Changed: title and status lines, one sentence on the factor e^{i th}, plain words, 0.2, hypothesis of Theorem E2, first lines of Section 6 and Proposition 11 (b), new Section 7. Sections 1, 2, 3 and 5 and all proofs are unchanged, so parts A to E apply.

| Issue | 19:44 version | Status |
|---|---|---|
| 1, sign near x_1 (essential) | E2: "let x_1 be isolated and eps constant on V_+" | **settled.** Two small texts stay, G1. My addition for arbitrary signs is not taken over; it is optional |
| 2, "end" without a sign | 0.2: "an isolated end, or any end in the sense of [2], Definition 5, for some branch" | **settled**; one clause to add, G2 |
| 3, (ii) contains only the surface | - | stays: X^ by crossing numbers; change of q by a factor (texts in D) |
| 4, plain words | "and with x_2 at oo", "up to z -> az" added | partly settled. Stays: a *solution* has C(nu)(0) = 0; "atom isolated in supp nu" and "connected surface" are missing |
| 5, cosmetic | - | stays: (a) confocal parabolas in the coordinate 1/z, (b) half a sentence in Lemma 1 (a), (c) names of the published files |

**G1 (E2 and Section 5).** "Constant" allows eps = -1 on V_+. Then the mass of the atom is -m, C(nu_Z)(0)/m = +c(Z), and (iv) has the wrong sign. *Text* in E2: "let x_1 be isolated and eps constant on V_+; we name the two halves of V such that eps = 1 on V_+, so m is the mass of the atom". In Section 5: "(the limit exists, since x_1 is isolated and eps = 1 near x_1)". (i), (ii), (iii), (v) are not touched.

**G2 (0.2).** Lemma 10 of [2] compares two ends for one sign; now x_2 may be an end for another branch. *Text* after "([2], Lemma 10)": "[if x_2 is an end for a branch for which x_1 is none: if both end points were equal, a.e. half-orbit of x_2 would enter V, because Z is injective on X ([1], 1.3); but its set A is invariant and disjoint from V]".

**New text.** The sentence on e^{i th} is correct. Section 7 lists the quoted facts correctly (add Poincare's inequality and Gronwall's area formula). "Tested for one, two and three discs": the independent injective maps cover one and two discs, for three discs there are only slitdisc.py and test_fill.py. Section 6 was not my part.

**Verdict for this version (Sections 0, 1, 2, 3, 5): Theorem E1 VALID, Theorem E2 VALID WITH FIXES (only G1, wording), both with what they take from Section 4. No open mathematical point in my part.**

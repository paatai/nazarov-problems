Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-11` (N213; general reversible chains, few levels, equivalent forms; 31 December 2026, PT)

**Subject.** The heat smoothing conjecture of Mendel and Naor for p > 2: ‖e^{−tΔ}f‖_p ≤ e^{−c_p dt}‖f‖_p for functions f on the cube without Walsh terms of degree less than d. These texts ask what is true for general reversible Markov chains, and which other forms the question for the cube has.

## Verdict: VERIFIED (two hostile audits: VALID or VALID WITH FIXES, no gap; three blind reconstructions: all statements PROVED at level 1). N213 stays PARTIAL.
**The conjecture for the cube and a fixed p > 2 stays open. The negative theorem is no counterexample for the cube, and no rate on the cube is improved.**

## Claims and checks
Hostile 1 = `audit_hostile_1.md` (00:02–00:28 PT), hostile 2 = `audit_hostile_2.md` (00:03–00:25 PT). Blind N = `blind_reconstruction_negative.md` (00:13–00:18 PT), blind S1 = `blind_reconstruction_speeds_1.md` (00:09–00:15 PT), blind S2 = `blind_reconstruction_speeds_2.md` (00:03–00:10 PT).

| Claim | Text | Hostile audit | Blind reconstruction | Sheet |
|---|---|---|---|---|
| For every p > 2 the linear rate is false on general reversible chains, also for spectra in [d,(1+δ)d] | COUNTEREXAMPLE_GENERAL, Theorem 1; P4, Theorem 2; NOTES_T6, Sections 1, 2 | 1: VALID; 2: VALID WITH FIXES (I1, I2); 1: VALID (Fix 7) | N: PROVED (N1, N2), with a shorter proof | (xix)(a) |
| c_p(L log eL)^{−(1−2/p)} ≤ c(L) ≤ C_p(log eL)^{−2} for L levels | NO_FIELD, Theorem 1 | 1: VALID | S1: PROVED; lower bound without the logarithm | (xix)(b) |
| the same failure with curvature ≥ 1 (Gaussian measure on [0,x_1]) | NO_FIELD, Theorem 2; COUNTEREXAMPLE_GENERAL, Theorem 2 | 1: VALID; VALID WITH FIXES (Fix 1) | S1: PROVED | (xix)(c) |
| the cigar; the tree of degree 3 | NOTES_T6, Sections 3, 4 | 1: VALID; VALID WITH FIXES (Fix 3) | not in the statements | (xix)(c), **two readers** |
| L levels: the rate c_p d/L on every chain | FINITE_LEVELS, Theorem F | 2: VALID (I6) | N: PROVED (N7), for 1 < p < ∞ | (xx) |
| cube: the tail functions can be removed | NO_FIELD, Theorem 7 | 1: VALID | S2: PROVED (S8); the L² form was not in the statements | (xxi)(a); L² form **two readers** |
| arbitrary speeds in Gauss space and on the cube | NO_FIELD, Theorems 3, 4 | 1: VALID | S1: PROVED (S3, S4) | (xxi)(b) |
| stable semigroups on the torus | NO_FIELD, Theorem 5 | 1: VALID | S2: PROVED (S5) | (xxi)(c) |
| transfer between p and p′ | NOTES_Z7, Section 1 | 2: VALID (I8) | N: PROVED (N3), constant 2^{1+p−q} | (xxii)(a) |
| duality with vector fields | P4, Theorem 1 | 2: VALID (I5) | N: PROVED (N4) | (xxii)(b) |
| the energy at time 0: Gauss space; f > 0 on every chain | NO_FIELD, Theorem 6 and 8.2 | 1: VALID (Fix 5: printed numbers) | S2: PROVED (S6 in a stronger form, S7) | (xxii)(c) |
| smooth coordinate laws | P4, Theorem 4 | 2: VALID (I7) | N: PROVED (N5); the simple condition −ψ″+xψ′ ≤ Cψ was not in the statements | (xxii)(d); the condition with ψ″ **two readers** |
| weights that are sums of squares | P4, Theorem 3 | 2: VALID; its corollary VALID WITH FIXES (I3, I4) | N: PROVED (N6) | not on the sheet |
| monotone fields; two levels, p = 4, constant .32 | FINITE_LEVELS, Lemma 1, Theorem 2 | 2: VALID | not in the statements | not on the sheet |

**Third reading (integrator).** I read all texts and all proofs of the blind readers, derived the negative theorem, the lower bound in (xix)(b), the transfer, the L² form, the cigar and the tree again, and found no gap. `code_integrator/check_X.py`: no violation.

## Fixes and where they are
Hostile 1: Fix 1, 2, 4, 6 in COUNTEREXAMPLE_GENERAL.md; Fix 3, 7 in NOTES_T6.md; Fix 5, 6 in NO_FIELD_AND_SPEEDS.md. Hostile 2: I1 to I5, I7 in P4_duality_and_trees.md; I6 in FINITE_LEVELS.md; I8 in NOTES_Z7_chains.md. The texts of the fixes are copied from the reports. Marks: [Fix …], [B] = taken over from a blind report, [I] = integrator.
**Corrected statements on numbers:** the values for Gauss space at the end of NO_FIELD, Section 8 (too small); the table for the binary tree in P4, Remark (a) (upper bounds, not minima); the sentence there that the quotient tends to 0 for a fixed tree is wrong and was replaced: for a fixed tree it stays positive.
**Taken over from the blind readers:** the short proof of the negative theorem (a cycle, odd functions), now on the sheet; the lower bound c(L) ≥ c_pL^{−(1−2/p)} (written in NO_FIELD, Section 3b; readers: the blind reader and the integrator); the constants in (xx) and (xxii)(a); the first bound in (xxii)(c).

## Not part of this record
NOTES_T6, Sections 5 to 7, and NOTES_Z7, Sections 2 to 4: not audited, removed from the final versions. One paragraph of NO_FIELD on other working files: removed. A sharper form of Theorem 6 (hostile 1, Section 3.6: C = p−1 in Gauss space): one reader, not used. The hypothesis (V) of P4, Corollary to Theorem 3, is said to be false in working texts that were not audited; the corollary is not used. Numbers marked [numerical] and statements marked [heuristic] or [by hand] have no proof value.

## Credits
S. Heilman, E. Mossel, K. Oleszkiewicz (all symmetric Markov semigroups with a spectral gap for d = gap, and functions with values in {−1,0,1}); S. Heilman and P. Ivanisvili, arXiv:2612.36345, preprint (p < 2 on the cube; used in the transfer); B. Cortooms, Hexagon preprint 2612.03357 (best rate on the cube for all p ≥ 2; no rate above (2/p+o(1))d); A. Eskenazis and P. Ivanisvili (few levels on the cube, Theorem 10); P.-A. Meyer, M. Mendel, A. Naor (formula (105)); P. Turán; V. Liskevich and M. Perelmuter; for the dependence of the L^p spectrum on p: Clerc and Stein, Davies, Simon and Taylor, Taylor, Cowling, Meda and Setti; for two-point inequalities of this kind: A. Carbonaro and O. Dragičević. The consequence for heat smoothing was not found in print (short searches of both auditors).

## Files
| File | md5 of the final version | md5 of the audited text |
|---|---|---|
| `COUNTEREXAMPLE_GENERAL.md` | 1b90f6243c477b32d7e07999679ca175 | ce627a41008e7d033601f6919e24841c |
| `NO_FIELD_AND_SPEEDS.md` | ab357d4fae1b46fe0dc6805c2a797011 (since 31 December 2026, 19:18 PT; before: f1f7eccce759e4f464f936217d10bf79) | bcede345826e46e463d9980fb46d922f |
| `NOTES_T6.md` | 2a9b6ec85a8e7f3d2bc323091611e4b9 | cbc8e59918b5ffaf3fe90fdfc98225a3 |
| `NOTES_Z7_chains.md` | 4adffaa8cfc8bc79f265b8c192b42d60 | d1e5ffda57a3330aaeace2ef41bd0a52 |
| `P4_duality_and_trees.md` | 17a3ba5fd8e3dbb0836e553091902de4 | 2058ad401a73b85d066fdbfd4e6ebadb |
| `FINITE_LEVELS.md` | feaa56e85f6904941fbd9299004bd3e0 | 0777ef4933482fea289b128e9407ae19 |

| Report or input | md5 |
|---|---|
| `audit_hostile_1.md` | 3dc5b521878d74f2d99170455f764503 |
| `audit_hostile_2.md` | b0bff8c950c8776e134c47ffdd72cf3e |
| `blind_reconstruction_negative.md` | a916c7dc3289aeb977015e7a83d1d22b |
| `blind_reconstruction_speeds_1.md` | b2a5096eb8b81d13ec8c6e4be4b71e1c |
| `blind_reconstruction_speeds_2.md` | 756fc69603d219a4d130ecfedce55186 |
| `blind_statements_negative.md` | d5e2d9a05217685b54dc3833c68cb0f0 |
| `blind_statements_speeds.md` | 2d3df4ca2b8c1d2fecf3d07643173396 |

`code/`: programs of the authors that the texts name. `code_audit_1/`, `code_audit_2/`: programs of the two hostile auditors. `code_integrator/`: check of the integrator. No proof uses a program.

All checks were made by automated readers, not by human referees.

## Recorded
31 December 2026, 01:05 PT. Published at 01:00 PT in commit 49509fc91, with the sheet N213 (tex and pdf, 31 pages). Entered: `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; the literature status stays PARTIALLY SOLVED; no count changed.

**Added on 2026-12-31, 03:14 PT.** Paper: `paper/heat-smoothing-reversible-chains`, version 1.0 (final, two paper audits); it contains the claims of the sheet items (xix), (xx), (xxi)(a), (b) and (xxii), except for the parts named on the sheet. The sharper form of Theorem 6 (constant p−1 in Gauss space) is Theorem 7.4 there and has been read by both paper auditors. Published at 02:59 PT in commit 2d69dc26a. The lower bound for L levels is better there, too (exponent ω = (2/π)·arcsin(1−2/p) < 1−2/p, Theorem 1.3), and has been read by both paper auditors.

**Added on 2026-12-31, 04:08 PT.** Sheet item (xxi)(c) and `NO_FIELD_AND_SPEEDS.md`, Theorem 5: for p > 2 the statement (H_α) on tori for one α < 1 implies the conjecture on the cube. By `targets/heat-smoothing-12/THEOREM_T7_equivalence.md`, (c), the converse is true, too: with the constant c_0 on the cube, (H_α) holds with c_0/4 for all 0 < α ≤ 2. So for every α < 1 the two statements are equivalent. Nothing in this folder becomes wrong. See also `targets/heat-smoothing-12/AUDIT.md`: the full rate on the cube is equivalent to the full rate on all products of probability spaces. This does not contradict P4_duality_and_trees.md, Theorem 4 (smooth coordinate laws), because that theorem treats only functions of degree at most one in each variable.

**Added on 2026-12-31, 19:18 PT: numbers in `NO_FIELD_AND_SPEEDS.md`, end of Section 4.** Fix 8 of the first hostile report had not been entered, and the list of the fixes above did not say so. It concerns the table .660, .573, .491, .427, .356 for L = 15, 29, 57, 113, 225 levels (p = 4, chains with constant drift), which the text calls the minimum over the drift. These values are not the minimum. I ran both programs again. (1) `code_audit_1/cL.py`, which varies the drift q and the number of removed modes, gives the numbers of the report: .618, .521, .447, .386 for L = 7, 15, 29, 57. (2) `code/scan.py` with 30 percent of the modes removed (`scan.py 4 .3 20,40,80 2,3,4,5,6,8,10,13,16,20` and `scan.py 4 .3 160,320 2,2.25,3,4,5,6,8`; these runs have L = 15, 29, 57, 113, 225 levels) gives .565, .480, .411, .347, .293, each at q = 3 or q = 4. So the printed values are not the minimum for this share of the modes either; they occur for q between 2.1 and 2.3. All these numbers come from a local search, so each of them is an upper bound for c(L), up to rounding. They still fit a decay like (log L)^(-2). No theorem and no proof uses them; the sheet and the paper do not contain them. A sentence with the lower values is now in the text.

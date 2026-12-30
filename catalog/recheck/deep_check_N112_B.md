Curated by Paata Ivanisvili

# Second reader's check: N112 (fifth Busemann–Petty problem, all dimensions) and arXiv:2612.41854v1

**FINAL VERDICT (30 December 2026, 05:10 PT): CONFIRMED for every n ≥ 3.** Every convex body in the sense of N112 is an ellipsoid. I vouch for the project's own computer-assisted proof, not for the printed proof of the preprint. It uses no certificate and no program of the author. Nothing is missing on which this verdict depends. No journal has refereed any part.

**Credit.** The theorem was first claimed, and the plan of the proof for large n was given, by Shihao Shao, *Central sections, polarity, and the fifth problem of Busemann and Petty*, arXiv:2612.41854v1 (25 December 2026, 84 pages, unrefereed, computer-assisted, automated assistance disclosed by the author). His Theorem 1.1 is true. His printed proof is not complete as it stands: one formula is wrong (below, repaired), and most of its finite tests cannot be repeated, because the data are not public.

Paths: B = `code_deep_check_N112_B/` (mine), A = `code_deep_check_N112_A/` (first reader and helpers).

## Which dimensions I proved and which I only read

| n | proof | my part |
|---|---|---|
| 3 | A `n003_n004/PROOF_n3_n4.md`, Part 1 | **only read**, every step derived again; both programs run; own test of the 23 certificates |
| 4 | B `n4/` | **proved** (29 December, without knowledge of A) |
| 5–13 | older proofs of this project | **only read**, the reductions derived again; I ran the first verifier again (all 1,448 certificates accepted) |
| 14–24 | B `n14_24/` | **proved** (29 December) |
| 25–64 | A `n014_n064/PROOF_n14_n64.pdf` | **only read**, completely, every inequality derived again; the complete final run of both programs was made by a helper, I ran both programs for n = 41 |
| 65–76 | A `n065_n076/PROOF_strip.md` | **proved, but jointly**: the text, the link of the two positions and the certificates for 72–76 are mine; it stands on A's text `SYSTEM.md` and on the programs of A and of the author of the second checker; certificates for 65–71 by two helpers |
| 77–104 | A `SYSTEM.md` | **only read**, completely; A's program run again by me: all 28 dimensions VERIFIED (504 intervals, 2,695 multiplier vectors, largest score 0.999996 at n = 77) |
| ≥ 105 | B `METHOD_large_n.md` | **proved** (29 December) |

On 29 December, without knowledge of A, my verdict was: confirmed for n = 4, 14–24 and n ≥ 105; open for n = 3 and 25–104, where I had found no gap in the reductions but could not repeat the finite tests.

## What I have read of reader A's proofs

| text | what I did | result |
|---|---|---|
| `PROOF_n3_n4.md`, Part 1 (n = 3) | derived again: the two polar charts (F4) with the Jacobian and both special cases, shortest direction (F5), marginals (F6), Proposition 1.3 with completion of squares and tail, local estimate 1.5 with all numbers (.17271 > .11857) | right |
| `PROOF_n3_n4.md`, Part 2 and Appendix A | read; n = 4 has my own proof | no objection |
| `PROOF_n14_n64` (version of 04:04 PT), Sections 2–10 | derived again line by line, with all constants: radii, differential inequalities, kernels, a priori bounds, parallel bodies, the entropy bound, the constant B, both transport inequalities, the Stein kernel with 5.36 and 24.48, all terms of S_j and Ω, the ball box, the root rectangle, large C | right, nothing to correct |
| the same, Appendix C (Letwin's theorem) | derived again line by line; the regularity theorem used there compared with its source (Klartag, arXiv:1309.2767, (1), (2) and Theorem 1.1) | right |
| `SYSTEM.md` (interior position, used for 65–123) | read completely; derived again: Sections 2.1, 2.2, 3, 4 (with the corrected parity test), 5.1, 5.8, 6, 11, 12.1, 13. Not derived in every detail: the constants in 2.3 and 7.2, the contraction algebra of 8 and 9, the radial rows of 10. For 65–76 these parts are confirmed by the second program | right |
| programs | `prove.py`, `caps.py`, `even.py` line by line. The two covariance checkers: used, tested with altered certificates, not read line by line. `slices.py`, `tail.py`, `algebra.py`, second half of `model.py`: not read line by line | no error found |
| `n124_up/PROOFS.md` | not read; my own proof covers n ≥ 105 | – |

**Own runs on 30 December** (from copies of the deposited files): 

- n = 3, 4: both programs accept all 23 + 13 certificates and both covers. For n = 3 I also wrote `test_n3_text.py` from the text alone (I looked into the verifiers only to see that they do not use the field `nu`): all conditions hold for 23 of 23 certificates at all test points, and Σt_j and the tail agree with the printed table.
- n = 5–13: `verify.cpp`, `verify6.cpp`: 1,211 + 237 certificates, all verified. The covers I did not repeat.
- n = 41: both final covariance programs on the original archive: accepted.
- n = 65–76: 70 and 72–76 with the checker of the package; n = 74 also with the second interior program; n = 76 once more in the layout planned for the repository, with the commands of its README. The final runs of all twelve dimensions were made by a helper and by the hostile reader.
- n = 77–104: as in the table.
- Statements that do not depend on certificates: entropy bound (1.2296), V ≤ 2.895 Δ, V ≤ 3.2 Δ and the four lines V ≤ αΔ + βn, B ≥ 1 − .35e, the constants 5.36 and 24.48 (three programs, one of them mine), exclusion of large C for n = 25, 26. All proved.

**Deposit.** My verdict for 41–64 refers to the original archives (md5 in `FINAL_RUN_14_64.md`). The repository gets the same certificates rounded to fewer digits. Other helpers ran both final programs on all 24 rounded files: all accepted (`certs_compact/RUN_*.md`, complete at 05:05 PT; I compared the md5 of the files with these logs).

## What I still regard as weak

1. **Letwin's theorem** (arXiv:2607.24164, Theorem 1.2: Var⟨MX,X⟩ ≤ 8 tr M² for isotropic log-concave X), an unrefereed preprint of 2026. I read his proof on 29 December and the shorter one in Appendix C on 30 December; both are right. The second one uses only published results. Everything for n ≥ 24 depends on this theorem. If it were wrong, the result would still stand for 3 ≤ n ≤ 23, because my certificates for 14 ≤ n ≤ 23 do not use it.
2. **One program only** for 77 ≤ n ≤ 104 and for n = 13. For 77–104 the program is, up to grids and step types, the one that a second, independently written program confirms for 65–76. To extend the second program to 77–104 would be useful; the verdict does not depend on it.
3. **Viana's theorem** on isoperimetric regions of real projective space (J. Differential Geom. 2023), used for closed windows with 65 ≤ n ≤ 79. It is published; its statement was compared, its proof not read.
4. The regularity theory of the Brenier map (n ≥ 19), taken from the literature.
5. All finite parts trust python-flint or the directed rounding of the processor. All readers so far are automated readers of this project.

# The preprint itself (check of 29 December 2026)

Section numbers are those of the PDF, line numbers those of `main.tex`. Programs: `code_deep_check_N112_B/`, with a README.

## The wrong formula (Section 24.1, lines 2721–2738)

The text claims 2sp − (1+H/λ)s² − γλ(p−s)² ≤ p²(1−γH)/(1+H/λ+γλ). The maximum over s is p²(1+γλ−γH)/(1+H/λ+γλ). For H = λ = γ = p = 1 this is 1/3, and the text's bound is 0. So the printed test does not prove the constant K_e that is taken from it. That constant is too small: at n = 90 it is 2.7852 instead of 2.8259 (1.5 %), at n = 116 it is 3.0485 instead of 3.0822. Final margins of the text in this range are as small as 10⁻⁵, so the error cannot be ignored.

**Repair.** The proof uses p² ≤ 2b₁, which comes from Var(YᵀDY) ≤ 8‖D‖². The law of Y has density e^(−V) on a convex set with V″ ≥ γ. Keep the term with V″ in the proof of the variance theorem. Then

Var(YᵀDY) ≤ 4η Tr(|D|Σ|D|Σ), where η + γλ_min η² = 2, Σ = Cov Y, λ_min = its least eigenvalue.

So p² ≤ ηb₁ with η < 2. Since λ_min ≥ 0.640 (n = 90), …, 0.741 (n = 164), the corrected constant is below the printed one for every n = 90, …, 164 (`sec24_parity_error.py`). For n ≥ 165 the text uses the weaker test of line 2719, which is right.

## Other inaccuracies, all harmless

- Line 2575: "a − H_f = n log b − δ − m E_μ log t" must have log b instead of n log b. Only −m E_μ log t ≤ a − H_f + δ is used.
- Lines 502–503: the last pivot is a concave quadratic, not affine. Positivity at both ends is still enough.
- Sections 18 and 19 do not mention the entropy bound (20.1). Without it, the certificates described there seem not to suffice for n = 14 and 15 at two points I tried, for instance C = 1.0, s = 1.25, c = 1.15 (numerical observation). With the bound these points lie outside the region.
- Section 25, n = 116–123: from the printed description I get scores of 1.13–1.20 at n = 116, where the text has 0.99999. So the author's program uses more than is printed. My joint comparison proves these dimensions in another way.

## What was re-derived, read, recomputed

**Re-derived by hand, no further gap:** Sections 2–6 with Theorem 1.2; Sections 7–11 (area identity, curvature identities of a polar pair, Gram inequality, Lemmas 9.1 and 10.1, elimination steps); Sections 13–17; the general statements of Sections 18–21; Sections 22–26.
**Only read:** the lists of cases in Finite tests 10.2, 11.1, 19.2, 20.1, 21.1, 26.1, the branch tests for n = 26 and 40–43, and the angular certificates of Section 21.4.

| finite check | result |
|---|---|
| Prop. 13.2 (1.2296), Prop. 13.3 (2.92), Section 23 (2.895) | reproduced rigorously |
| Prop. 14.1 (28.223 n) | reproduced rigorously, own dual certificate (28.22293) |
| Section 16 (interior maximizer); scalar comparisons and entry constants of Section 22 | reproduced rigorously |
| Section 24: radial tests, D_W | reproduced rigorously; parity test wrong, repaired |
| Section 25: kernels, multipliers, convexity | reproduced rigorously; trace identities only numerically (10⁻¹⁴) |
| Finite test 25.1 | n ≥ 136 reproduced rigorously; n = 116–135 not reproduced as printed, conclusion proved in another way |
| Section 26.6, moments of order 6, 8, 10 | reproduced rigorously, even on a larger range |
| Finite test 26.1 (n = 90–115) | not reproduced as printed; conclusion proved in another way for n ≥ 105 |
| Section 21.3: C < 1.32 (90–247), < 1.35 (41–89), < 1.39 (27–40) | reproduced rigorously for every n |
| Section 21.6: B ≥ 1−.35e | proved rigorously with four own terms in place of the 22 in the archive; it gives me C ≥ .9380 for 38 ≤ n ≤ 89 (text .93933, perhaps from its cubic variant, which I did not check) |
| Sections 19–21: C_* > .85 and > .848, S_26 < 1.159, S_27 < 1.16, radius comparisons, constant .476 | reproduced rigorously |
| Finite tests 18.1 and 19.2, n = 14–24 | not reproduced as printed; conclusion proved in another way (own certificates) |
| Finite tests 19.2 (n > 24), 20.1, 21.1 | not reproduced |
| Finite test 6.1, n = 4 | reproduced rigorously with 184 own certificates, two independent verifiers, complete cover |
| Prop. 7.2 (n = 3, near the ball) and the constants of Sections 9–11 | reproduced rigorously |
| Finite tests 10.2, 11.1 (n = 3) | not reproduced; own partial result (`n3/`): everything excluded except a thin region next to the ball. The proof of reader A closes n = 3 in another way |

## Answers to the points of attack

- **(a) Positions.** The covariance and the balanced position are both used for 6 ≤ n ≤ 89. For n ≤ 5 it is only the covariance position; for n ≥ 90 only the balanced one, with C < 1.32 taken over from the covariance position. Only the linear invariants c/A and a pass from one position to the other. The quantity p depends on the position, but both sides of the final comparison belong to the same body in the same position. Lemmas 2.1 and 2.2 are right.
- **(b) Weak inequalities.** They are always tested against Lipschitz functions of the right sign. The multipliers of the section transform and their signs are right.
- **(c) Gaussian transport.** Mean position, spectral gap of order three, constants and the passage to nonsmooth bodies are right.
- **(d) Parallel body and support excess.** Right. Also tested on 72 bodies of revolution (n = 4–200).
- **(e) n ≥ 248.** Every bound is constant or decreasing in N/248. Repeated rigorously.
- **(f) n = 3.** The curvature identities and the cofactor argument are right (test on smooth bodies far from the ball: error 10⁻¹¹). I could not repeat the finite test behind "more than 68 % in degree six".
- **(g) External theorems.** Two recent unrefereed preprints carry the text: Kipp–Milman, arXiv:2611.41211v1, and Letwin, arXiv:2607.24164v1, Theorem 1.2: Var⟨MX,X⟩ ≤ 8‖M‖² for isotropic log-concave X. I read the proofs of the statements that are used and re-derived them. Both are right. The classical theorems (Caffarelli, Prékopa, Lévy, Schur, Reilly and others) are used in their standard form; I did not look up the sources.

General inequalities were tested on cube, cross-polytope, l_p balls, cylinders, bodies of revolution and smooth perturbations of the ball: no violation.

## Own proofs, in short

- **n ≥ 136:** the text's route, own iteration, corrected constant.
- **105 ≤ n ≤ 135:** all moment, slice, heat, tail and determinant inequalities in one semidefinite program. The solver only proposes multipliers; the bound is recomputed from them in ball arithmetic. For n ≤ 114 also: near a set of long rays z is small, so by isoperimetry this set is tiny; the gain improves the other bounds and is iterated. Details: `METHOD_large_n.md`. Test: on 8 bodies of revolution (n = 104, 120) all matrix inequalities of the program without the support function hold at the true values.
- **14 ≤ n ≤ 24:** quadratic forms as in Section 18, with the means of f and z over latitude spheres as additional pointwise variables. From n = 19 on also the entropy bound (20.1), for n = 24 also the variance theorem of Letwin.
- **n = 4:** Finite test 6.1 with own certificates; the local theorem of Section 4 is not needed.

I checked the inequalities of all own proofs by hand. The certificates for n = 4 and 14–24 and the partial result for n = 3 were made by helper programs of this check. Another helper program, which had not seen my proof for large n, reviewed it line by line. It found one error in my program: a constant used where it is not proved, only for n ≤ 114; my numerical tests had not shown it. It also found some formal points. All are corrected, and every run concerned was repeated with the corrected program.

What the own proofs take from the two unrefereed preprints of (g): nothing for n = 4 and 14–18; the transport method for n ≥ 19 (entropy bound; for n ≥ 105 also the final comparison); the variance theorem for n = 24 and n ≥ 105.

## Scores of my own proofs for large n

| n | method | worst score |
|---|---|---|
| ≥ 248 | the text's finite test, own program, all n at once, 38 cells | 0.8402 (text 0.9070) |
| 136–247 | the text's comparison, own scalar version with the corrected constant, every n | 0.9999986 (n = 136) |
| 115–135 | own joint comparison (semidefinite program, verified in ball arithmetic), every n | 0.99993 (n = 116) |
| 105–114 | the same with long rays restricted by isoperimetry, every n | 0.9986 (n = 109) |

The score is the right-hand side of the necessary inequality 1 ≤ Ψ(p/a) with the proved upper bound of p/a. A dimension is excluded when every cell has score < 1.

## Comparison with N112

Same problem: K = −K convex in Rⁿ, h_K(u)·vol(K ∩ u^⊥) constant, no smoothness assumed, conclusion "ellipsoid centred at the origin". So N112 is solved for every n ≥ 3.

## Search

arXiv on 30 December 2026, 04:27 PT: only version 1, no withdrawal. DOI 10.5281/zenodo.25622421 (the author's archive): not found (404, same time).

First version 29 December 2026, 23:18 PT, written without knowledge of the first reader's report; final version 30 December 2026. Written by an automated reader of this project.

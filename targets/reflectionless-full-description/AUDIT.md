Curated by Paata Ivanisvili

# AUDIT: target `reflectionless-full-description` (problem N060; 29 and 30 December 2026, PT)

**Subject.** Jaye, Nazarov, Reguera and Tolsa (Mem. Amer. Math. Soc. 266 (2020), no. 1293, arXiv:1602.02821, Section 5) call a full description of the reflectionless measures of the s-Riesz transform, d−1 < s < d, "an interesting open problem". Six texts; part 1 of this record treats the first three, part 2 (at the end) the other three:
- **R2** (`constructor_R2.md`): complete description of the reflectionless measures that are invariant under the translations parallel to a hyperplane. After the reduction to one variable: for every mass structure (which masses are atoms, in which order, how much non-atomic mass between them) there is exactly one k-reflectionless measure on the line, up to increasing affine maps, k(t) = sign(t)|t|^{−β}, β = s−d+1.
- **R** (`constructor_R.md`): for every s ∈ (d−1,d) there are reflectionless measures on periodically undulated layers near the equally spaced hyperplanes of the source; they are not products, and for d = 2 they have no continuous symmetry.
- **R3** (`constructor_R3.md`): the same for every even number L of layers per period with masses near 1: families with L+1 parameters; no countable list of families with a bounded number of parameters contains them all (Corollary D′).
- **R4** (`constructor_R4.md`): the reflectionless measures that are invariant under a connected group of isometries with an orbit of dimension d−1 (hyperplanes, spheres, cylinders) are described by their ordered masses.
- **R5** (`constructor_R5.md`): the local minimizers of the renormalized energy are only c·m_d and the half-space measures.
- **R6** (`constructor_R6.md`): for every d ≥ 2 and every s there are reflectionless measures without any one-parameter symmetry group; they form an infinite-dimensional set, and the ordered masses do not determine them.

# Part 1: R2, R, R3

## Verdict

**30 December 2026, 00:52 PT. R2, R and R3: VERIFIED. Each text passed a hostile audit and a blind reconstruction of level 1, made by two different readers.** Blind verdicts: T1–T5 PROVED (R2); S1 ("every reflectionless measure is a product or rotation-invariant") DISPROVED with two examples, S2, S3 PROVED (R); U1, U2 PROVED (R3). The two papers are final since 30 December 2026 (two independent paper audits each).

| Claim | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| R2, Theorem B(a) | VALID | quoted (Theorem F of the earlier paper); half-line support bounded: in the proof of Proposition 4 |
| R2, Theorem B(b), mass axis (0,∞) (type R; L by reflection) | VALID | T2 PROVED; existence: Lemma 6 of the report |
| R2, Theorem B(b), mass axis R (type Z) | VALID | T3 (existence) PROVED, T4 (uniqueness, without "light") PROVED |
| R2, Lemmas 1–3, Theorem C, the two inequalities | VALID | T1 PROVED, own proof with other averages; also for a trap (θ+a(y) in place of a(y)); **counterexamples** show that the bound a(y) ≤ C N(y)y^{−1−β} and the balance N ≤ CN⁺ fail for y outside the support. R2 claims them only at points of the support |
| R2, Theorem C, last sentence; Proposition 5 | VALID WITH FIXES (I1), carried out | Lemma 6 of the report, in a general form |
| R2, Lemmas 6–9, Propositions 10, 11 | VALID | not asked; the report uses squeezing and relaxation as well, but a different end of the proof (a convex map between two half-line measures is affine) |
| R2, Theorem 12 (rigidity of convex rearrangements) | VALID | T5 PROVED, own proof |
| R2, Corollaries 1, 2, 4 | VALID | not asked |
| R, Theorem A (all d ≥ 2, all s) | VALID | S2 computed, S3 PROVED for d = 2, lifted to all d ≥ 2 (S1 DISPROVED) |
| Crossing hyperplanes: m ≥ 2 hyperplanes through a common (d−2)-plane with equal angles, density dist^a, for every s | not in the texts R, R2, R3 | found and proved by the blind reader (Theorem 1 for m = 2, by-product for m ≥ 2); proof read line by line by the integrator: correct |
| R3, Theorem D(a), (b) | VALID | U1 computed (matrix, determinant, kernel of dimension 1), U2 PROVED: for every w near (1,…,1) a branch of non-products, a real-analytic family with the L+1 parameters (w,ε). **More than R3:** near the bifurcation point there are no other solutions, and μ_{w,−ε} is a translate of μ_{w,ε} |
| R3, Theorem D(c) (at most 4L congruent ones) | VALID | asked only in the form "dimension L+1": the measure determines (w,ε) if vertical translations are fixed. The count modulo rigid motions was not asked; read by the integrator: correct |
| R3, Corollary D′ (exact form of "no finite list") | proof written by the auditor (issue 3); read by the integrator: correct | not asked; it uses only the family of Theorem D and an elementary argument on Hausdorff dimension |

*Consequence, in the words of the blind reader of R2:* up to increasing affine maps, the nonzero k-reflectionless measures are the single atoms and exactly one measure for each mass structure of type R, L or Z. This agrees with Theorem B as confirmed by the hostile audit; the mass c of a single atom c δ_0 is a datum as well.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_R2.md` | c8cb280b… (audited text: 647f2c47…) | after the fixes I1–I7 |
| `constructor_R.md` | 771dfea1… (audited text: ba69e4fd…) | after the fixes 1, 2, 4–9 |
| `constructor_R3.md` | a98b50b7… (audited text: 2120a0fa…) | after the fixes 2, 3, 4, 6–8 |
| `audit_hostile_R2.md` | 69a07718… | hostile audit of R2, 29 December 23:47 to 30 December 00:02 PT |
| `audit_hostile_R.md` | bd67e61e… | hostile audit of R and R3, 29 December 23:47 to 30 December 00:01 PT |
| `blind_statements_R.md`, `_R2.md`, `_R3.md` | 04856545…, b0cf3d41…, cc24b4aa… | statements given to the blind readers |
| `blind_reconstruction_R2.md` | 1c8360a0… | T1–T5, finished 30 December, 00:17 PT |
| `blind_reconstruction_R.md` | 6d20d4b0… | Part A: S1–S3; Part B: U1, U2 (R3), finished 30 December, 00:33 PT |
| `code_R/`, `code_audit_R2/` | | programs; no proof depends on them |

## Fixes required by the audits, and where they were carried out

| Audit, issue | What | Text | Paper, sheet |
|---|---|---|---|
| R2, I1 | last sentence of Theorem C more general than Proposition 5 | sentence restricted; Section 5b with the general form | paper `reflectionless-mass-structures`: only the general form, with proof |
| R2, I2, I8 | number of the sheet item; outdated sentences of the sheet | Section 15: (36) | sheet: items (31), (32), (36), summary, "Still open" |
| R2, I3 | all atoms are isolated, not only the one at 0 | Section 5 | paper: used from the start |
| R2, I4 | definition of the mass structure | Section 1 | paper: definition with [s,s'] = closure of {Q = x} |
| R2, I5 | 1 ≤ l ≤ K−3 | Section 7 | paper |
| R2, I6, I7 | version of the earlier paper; one credit | Sections 1, 13 | paper |
| R, 1 | item (34) of the sheet was ignored | R: status, Section 10 | paper `reflectionless-undulated-layers`, introduction; sheet (37) |
| R, 2 | numbers on the sheet | (37) for R and R3 together | sheet |
| R, 3 | exact form of "no finite list" | R3: status, Corollary D′ with proof | paper, sheet |
| R, 4, 6 | positivity; meaning of analytic dependence | Theorems A, D | paper |
| R, 5 | "C^{1,η} surfaces" | R, Section 10 | paper |
| R, 7 | values of k (off by 2.2·10⁻⁵) | R, Section 9; R3, Section 6 | not in the paper |
| R, 8 | closest known constructions | R, Section 11; R3, Section 8 | paper (data checked again by the integrator) |
| R, 9 | L_k as a Fourier multiplier | R, Section 5 | paper |

## Checks

- **Hostile audit of R2** (one reader): every step of Sections 4–10 derived again; quoted statements compared with the earlier paper (version 18) and with `targets/reflectionless-growth-3/`; own program: 2507 checks of Lemma 2(a), 646 random blocks for Lemmas 6, 7, 9 (1754 further cases were discarded because a solver did not converge), 8 runs on two-sided uniqueness; no violation.
- **Hostile audit of R and R3** (another reader): every formula derived again; own program (Ewald summation, Gauss–Jacobi quadrature): linearization to 6 decimals, zeros of E, nonlinear solutions for L = 1 (antiphase), 2 and 4.
- **Blind reconstruction of R2** (level 1, statements only, 29 December 23:47 to 30 December 00:17 PT): T1–T5 PROVED with own proofs; no hint was asked.
- **Blind reconstruction of R, Part A** (level 1, the same time): S1 disproved with two different examples for every d ≥ 2 and every s, S2 computed, S3 proved.
- **Blind reconstruction of R3, Part B** (level 1, the same reader, 30 December 00:20 to 00:33 PT): U1 computed, U2 proved ("true"). The matrix (4.1) of the report agrees with the matrix of R3: there P, S, R stand for the coefficients T/ξ, O, E up to normalization, and the determinant is ET+ξO² up to sign.
- **Integrator:** wrote the hostile audit of R2, so this reader is not an independent third reader of R2, but is one for R and R3.
- All checks were made by automated readers.

## The papers and the audited texts

Paper P1 = `paper/reflectionless-mass-structures` (17 pages; version 2, final since 30 December 2026, two independent paper audits), P2 = `paper/reflectionless-undulated-layers` (11 pages; version 1.1, final since 30 December 2026, two independent paper audits). Both contain complete proofs. Where the papers differ from the audited texts:

| Paper | Audited text | Difference |
|---|---|---|
| P1, Lemmas 4.1-4.3, Proposition 5.1, Theorem 5.2 | R2, Lemmas 1-3, Propositions 4, 5 | stated for equilibria in a trap as well (theta/beta is added to a(y)); so existence follows for all three mass axes at once, and the existence theorems of `reflectionless-growth-3` are not used. The blind report of R2 (Lemma 6 and the remark on 1-equilibria) has the same idea independently |
| P1, Lemma 6.4 | R2, Lemma 9(c), Proposition 10, Steps 2, 3 | the strength of the trap tends to 0 by compactness, without the estimates of R2 |
| P1, Lemmas 3.2-3.5 | R2, Lemmas 6, 7 | one identity for the response of the gaps, one lemma on monotone systems |
| P1, Theorem 6.6, S empty | R2 | quoted from the earlier paper (Corollary V*) |
| P1, Theorem 8.1, Step 3 | R2, Theorem 12, (14) | simpler estimate of the slopes |
| P1, Remarks 4.4, 6.7 | not in R2 | from the blind report of R2: counterexamples off the support; second proof on a half-line |
| P2, Lemma 2.1 | R, Section 3 | windows D_J and cut-off in the plane; serves both theorems |
| P2, Sections 3-5 | R, Sections 4-8; R3, Sections 3-5 | one proof for all w and L; the amplitude is divided out before the implicit function theorem is applied |
| P2, Corollary 1.2 | R3, Corollary D' | Brouwer's theorem instead of a local diffeomorphism |
| P2, Theorem 1.3 | in no constructor text | from the blind report of R (Theorem 1 and by-product), checked by the integrator and by both paper auditors, 30 December 2026: VALID |
| P2, Remark 8.2 | not in R3 | from the blind report, Theorem 5: no other solutions near the bifurcation point |

## What R2 uses from earlier work of this project

`paper/reflectionless-products` (version 18, final): finite measures are single atoms; (H1) holds for every k-reflectionless measure; pointwise criterion; vague limits; atoms are isolated, no singular continuous part, gaps, full support; good windows; discrete window problems. `targets/reflectionless-growth-3` (sheet items (30)–(32)): finite equilibria, monotone response of the gaps, existence for locally finite half-line sequences, every mass structure on a half-line. All these statements allow accumulating atoms and non-atomic parts where this is needed (audit of R2, table for Section 3).

## Known and new

The reduction to one variable, the structure of the one-dimensional measures and items (30)–(32) are earlier results of this project. New as far as we can tell: Theorem B, the two inequalities of Theorem C, the comparison with a trap (Lemma 9), the rigidity of convex rearrangements (Theorem 12); Theorems A and D and Corollary D′ for the undulated layers. The method of R and R3 (bifurcation from a simple eigenvalue for a nonlocal equation in Hölder spaces) is known: Cabré, Fall, Solà-Morales and Weth; Cabré, Fall and Weth; for infinitely many parallel slabs Minlend, Niang and Thiam. For equal particles and summable forces: Georgakopoulos and Kolountzakis; Ferudun.

# Part 2: R4, R5, R6

## Verdict

**30 December 2026, 02:45 PT. R4, R5 and R6: VERIFIED. Each text passed a hostile audit and a blind reconstruction of level 1, made by different readers.** The paper P3 = `paper/reflectionless-symmetry` with complete proofs of all three is final (version 1.1, 30 December 2026): two independent paper audits, both ACCEPT WITH FIXES, no error in a proof, all fixes applied (`paper/reflectionless-symmetry/STATUS.md`).

| Claim | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| R4, Theorem E(a), infinite mass | VALID | PROVED (Lemma 4(c) of the report) |
| R4, Theorem E(b), existence for every mass structure | VALID | V2 PROVED ("true"), other proof: minimization over radius functions, no partitions |
| R4, Theorem E(b), uniqueness | VALID | V3 PROVED ("true"), other proof: comparison principle and barriers |
| R4, Corollary 1, concentric spheres | VALID | V1 ANSWERED, PROVED: exactly the sequences of infinite sum; radii unique up to a factor |
| R4, Theorem E′, spheres and cylinders | VALID | V4 PROVED (Theorem 4, classes C_n) |
| R4, Theorem E′, products | VALID, given Theorem B of R2 | V4: reduction PROVED; the description by mass structures quotes T2–T4 (these were proved in the blind report of R2) |
| R4, Proposition 2; Proposition 4 | VALID WITH FIXES (issues 1, 2) | not needed in the other proof |
| R4, Proposition 10 (gaps); "atoms are isolated" | VALID; Lemma 11 added by the auditor (issue 4) | not asked |
| R5, Theorem M, (i) ⇔ (ii) | VALID | M1 PROVED ("true"), with equality everywhere on the support |
| R5, Theorem M, (ii) ⇔ (iii) | VALID | M2 ANSWERED, PROVED: the same two families; other end of the proof (boundary Harnack principle) |
| R5, Corollary (hyperplanes, spheres are no minimizers) | VALID | M3 PROVED: no, in all three cases |
| R5, "critical points under displacements" | VALID WITH FIXES (issue 1: condition ∫X dμ = 0, proof added) | remark in the report, for continuous V |
| R6, Theorem F(a), (b) | VALID | W1 PROVED, for every d and s, by two different families (Theorems A, B of the report) |
| R6, Theorem F(c) | VALID | (2) in the proof of Theorem C of the report |
| R6, Corollary: not a countable union of finite-dimensional sets | VALID WITH FIXES (issue 1: quotient not Hausdorff; exact form of "no finite list") | W2 REFUTED (the statement "it is a countable union"): the set contains a closed Hilbert cube |
| R6, ordered masses do not determine the measure | VALID | W3: yes, there can be such measures |

The integrator read all three texts, all six reports and both proofs of R4 and R5 line by line. No contradiction was found. The integrator wrote the hostile audit of R6 (and of R2); for R4 and R5 he is an independent third reader.

## Files of part 2

| File | md5 | Content |
|---|---|---|
| `constructor_R4.md` | a2c97d02… | as audited; the fixes are in the reports and in P3 |
| `constructor_R5.md` | ea428db8… | as audited |
| `constructor_R6.md` | ceb2faf4… | as audited |
| `audit_hostile_R4.md`, `_R5.md`, `_R6.md` | fe1cda66 3de1b6e2 b83b3948  | 30 December, 00:51–01:08, 01:03–01:08, 01:04–01:14 PT |
| `blind_statements_R4.md`, `_R5.md`, `_R6.md` | 6eff97e1 69af7d38 b1a126bd  | statements given to the blind readers |
| `blind_reconstruction_R4.md`, `_R5.md`, `_R6.md` | b2901975 fec85629 594ec2c6  | 30 December, 01:25–01:56, 01:47–01:56, 01:04–01:26 PT |
| `FINAL_FORM.md` | 221092db | the constructor's summary, corrected by the integrator as the audits require |
| `code_R/halfspace.py`, `light.py`, `radial.py`, `radial2.py`, `code_audit_R6/`, `code_blind_R6/` | | programs; no proof depends on them |

## Fixes required by the audits of part 2, and where they were carried out

| Audit, issue | What | Paper P3, sheet |
|---|---|---|
| R4, 1 | Proposition 2: extension of the formulas to all test functions | not needed: P3 proves the cut identity for every cut directly (Lemma 3.3), as the blind reader did |
| R4, 2 | partitions in Proposition 4 | not needed: no partitions in P3 |
| R4, 3 | proof that the spheres and cylinders are not products | Theorem 1.4, last part of the proof; sheet (38) |
| R4, 4 | proof that atoms are isolated | Proposition 1.3(a), with the auditor's proof in the notation of P3 |
| R4, 5 | "connected Lie group" | Theorem 1.4, sheet (38) |
| R4, 6 | hypotheses in (K2), Lemma 3(b) | Lemma 3.1(d), Lemma 4.1(b) |
| R4, 7; R5, 2 | item numbers | sheet: (36) products, (37) undulated layers and crossing hyperplanes, (38) R4, (39) R5, (40) R6 |
| R5, 1 | critical points: condition and proof | Proposition 1.5 with proof in Section 8.1; sheet (39) |
| R5, 3 | "nonzero diffuse", "finite energy" | Definition 1.6, Theorem 1.7; sheet (39) |
| R5, 4, 5 | two wordings | not in P3 |
| R6, 1 | corollary: exact form and proof | Corollary 1.9(a), (b) with proofs; sheet (40)(b), (c) |
| R6, 2, 3 | n ≥ 2 in the criterion; transversality | Lemmas 9.5, 10.5 |
| R6, 4 | wordings; FINAL_FORM.md | corrected |

## The paper P3 and the audited texts

The brief asks for the shorter or cleaner proof where the blind report has one. P3 follows the blind reports in most places; every step was derived again by the integrator.

| Paper P3 | Audited text | Source of the proof in P3 |
|---|---|---|
| Lemmas 3.1–3.3, 4.2 | R4, (K1)–(K5), Proposition 2 | blind report of R4, Lemmas 1–3, 5; the cut identity holds at every cut, not only almost everywhere |
| Lemma 4.1 | R4, Lemma 3 | R4 (averages over cuts), in the notation of the blind report |
| Section 5, existence | R4, Proposition 4, Lemma 5 | blind report of R4, Theorem 2 (minimization over radius functions) |
| Section 6, uniqueness | R4, Lemmas 1, 6, 7, Propositions 8, 9 (window problems, squeezing, trap) | blind report of R4, Lemmas 6, 7, Theorem 1 (comparison principle, barriers). Simplified by the integrator: one sharp cut-off near 0 in place of an average over many |
| Proposition 1.3 | R4, Proposition 10, Lemma 11 of the audit | the same, with the block identity (6.6) |
| Section 7 | R4, Section 10 | blind report, Lemmas 8, 9 |
| Section 8.2, 8.3 | R5, Sections 3, 4 | R5; continuity of the potential added first (continuity principle), so that all test functions are continuous |
| Lemma 8.2 | R5, Lemma 1 | blind report of R5, Step 3 (one mollified second difference) |
| Theorem 1.7, end | R5, Lemma 2, Section 6 (power gain; theorem of Caffarelli, Ros-Oton and Serra) | density as in R5; then Lemmas 25.2, 25.4–25.6 of `reflectionless-products` (boundary Harnack principle), as in the blind report, Step 4. No power gain is needed |
| Sections 9, 10 | R6, Sections 3–5 (Hölder spaces, weights) | blind report of R6: absolutely convergent Fourier series, energy space for the heights, sums over the layers; masses with sum of the deviations equal to minus the light mass |
| Theorem 1.8(c), Corollary 1.9 | R6, Theorem F(c), corollary | audit of R6 (a), blind report (b) |
| Theorem 1.10, equal layers in every dimension | not in R6 | blind report of R6, Theorem A; the sign facts are quoted from P2, Proposition 4.2, and proved again in version 1.1. Checked line by line by both paper auditors, 30 December 2026: VALID; tested numerically for d = 3 |

## Known and new (part 2)

Known: obstacle problems for minimizers of interaction energies; convexity by the extension; classification of global solutions; bifurcation from a simple eigenvalue for nonlocal equations; localized modes at defects of layered media; equilibria of finitely many shells for attractive-repulsive forces. New as far as we can tell: Theorem E and its proofs, Theorem M for measures of infinite mass under restricted growth alone, Theorem F with its corollary. The searches are described in the reports.

## Status of N060

Not decided by this record. The arguments for and against counting the printed problem as answered are in INTEGRATION.md. The label stays partial unless a panel decides otherwise.

## Recorded: paper final

30 December 2026, 04:27 PT. `paper/reflectionless-symmetry`, version 1.1, was published in commit 8b2c0a37b (03:46 PT), with the changes on the sheet. Entered: `problems.yaml` (N060: state of the paper, equal layers in every dimension, one reference), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N060 stays **partial**; no count changed.

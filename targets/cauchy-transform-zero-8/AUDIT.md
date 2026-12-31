Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-8 (problem N054, all finite complex measures: Theorems 1 to 5)

**What is claimed** (exact definitions and statements: Section 0 of `constructor_1.md` and of `constructor_2.md`). A finite complex measure ν in the plane is a *solution* if C(ν) = 0 at |ν|-almost every point, and a *solution off its atoms* if C(ν) = 0 at |ν|-almost every point without mass. The data are a *planar flat surface with a half-turn* (a measure space with an eastward and a northward flow and an involution; conditions (S), (P), (N) or (N_e)), a *branch* (a sign of finite variation that changes under the half-turn) and an *embedding* (a map into the sphere that is conformal and injective in a weak sense). *Theorem 1, Theorem 5(a):* all data give measures, with 𝒞ν = ε/Z_φ; without ends these are solutions without atoms and with ν(ℂ) = 0; with ends, solutions off their atoms, whose atoms are the end points. *Theorem 2, Theorem 5(b):* every solution off its atoms is given in this way after a rotation e^{iθ}, for all θ outside of a countable set, by data that are unique up to isomorphism. *Theorem 3:* every connected surface with (P) has an embedding. *Theorem 4:* the branch is free; two embeddings differ by a map that is conformal off the support; uniqueness up to Möbius maps if the support lies on a closed connected set of locally finite length. *Theorem 5(c), (d):* at every atom one equation remains, (0.2), the balance; in general it cannot be read off from the surface and the branch. *Corollary:* the solutions without atoms are given exactly by the data with no end, or with one end, which lies at ∞; no equation remains.

On the sheet these theorems are Theorem 2 (a) to (d), (e), and the first part of (f). (The criterion for a unique embedding and the statement on typical solutions in (f) are in target `cauchy-transform-zero-9`.)

## Verdicts, claim by claim

| claim | hostile audit of version 1 | independent reconstruction | second round on version 2 |
|---|---|---|---|
| Theorem 1 | R1: VALID WITH FIXES | 1a: PROVED, level 1 | R1: OK |
| Theorem 2, existence | R2 (2.1 to 3.7), R3 (3.8 to 3.12): VALID WITH FIXES | 1b: PROVED, level 1 (without "almost no orbit is closed", see the note of 31 December below) | R2: OK (one wrong reference); R3: FIX (two small gaps in 3.9, texts given; 3.13, 3.14, new in version 2: OK, one bracket) |
| Theorem 2, uniqueness | R3: VALID WITH FIXES | 1c: PROVED, **level 2**; and 2b, Lemma 4: PROVED, level 1 (see below) | R3: OK |
| Theorem 3 | R4: VALID WITH FIXES (one gap, repaired) | B1 in target -9: PROVED, level 1 (same statement) | R4: FIX (one small gap in 4.1, text given) |
| Theorem 4(a) | R3: VALID WITH FIXES | 1c: PROVED, **level 2** | R3: OK |
| Theorem 4(b), (c) | R5: VALID WITH FIXES | 1c: PROVED, **level 2** | R5: OK (one missing reason, text given) |
| 5.4 (rational squares, polygons), 5.5 (real measures) | R5: VALID WITH FIXES | **none** | R5: OK |
| Lemma 10, Lemma 11, Theorem 5(a) | S1: VALID WITH FIXES | 2a: PROVED, level 1 | R1: OK |
| Theorem 5(b) | S2 (Section 2, 3.1 to 3.3), S3 (3.4 to 3.6): VALID WITH FIXES | 2b: PROVED, level 1 | R2: OK; R4: OK, one false sentence that is not used (text given) |
| Theorem 5(c), (d), with the examples in 4.1 and 4.4 | S4: VALID WITH FIXES | 2c: PROVED, level 1 | R5: OK |
| Corollary (measures without atoms) | S4 | follows from 2a, 2b and the reconstruction of Theorem 3 | R1, R5: OK |

No fatal error was found in any round. *Level 1:* the reader had only the statements. *Level 2:* the reader had, after a first attempt, a list of the key lemmas without proofs (`blind_statements_1c_level2.md`). The reader of 1b had a second file ready (`blind_statements_1b_level2.md`) and did not need it.

**The uniqueness in Theorem 2 at level 1.** The reader of 2b had the case without atoms as a black box. His proof of the uniqueness (his Sections 3 and 9.3) does not use this box: his Lemma 4 is on any two flat surfaces over the same function, with (S2), injective orbits and an exhaustion by sets of finite measure, and without discs it is the uniqueness for measures without atoms. The editor read Lemmas 3 and 4 for this point.

## What the readers of the reconstructions knew

* 1a, 1b, 1c: only their statement files (1c declares that he had no earlier contact with the subject).
* 2a: his own reconstruction of Theorem B1 (target -9), which he used. 2c: his own reconstruction of Theorem B2 (not used). 2b: only the statement file.
* The statement files belong to version 1. Differences to the published text: (P) was printed with "for all l" in the files 1b, 1c and 2b, 2c and is to be read with "for almost every l" (on a flat torus "all l" is false); in 1a to 2c the flux part of (S3) has an older, stronger form; the sentence "no exceptional crossings" in (S2) was not there. See `errata_2.md`, Section 2, and `delta_check_B1.md`, Section 2. The surfaces of solutions satisfy both forms; for Theorem 1 and Theorem 5(a) the change of (S3) was checked by R1 (his Section 3). (Added on 31 December 2026: "for all l" stands also in 1a and 2a, whose readers do not use (P). For Theorem 3 see the note on the statement files of B1 and B2 in `../cauchy-transform-zero-9/AUDIT.md`.)
* *Closed orbits* (note added on 31 December 2026). The files 1a, 1b and 1c do not have the condition in (P) that almost no orbit is closed, and the reader of 1b allows closed orbits (his 7.6, 8.5 and 9.7). So his reconstruction does not cover this part of Theorem 2. Its proof, 3.13 of `constructor_1.md`, is new in version 2. It was checked by R3 and, as Proposition 11.2 of `paper/cauchy-planar-flat-surfaces`, by the two auditors of that paper. The auditor of Theorem B1 has a different proof, which he wrote before he opened 3.13; he knew version 1 of `constructor_1.md` and uses lemmas from it, and no second reader of this proof is recorded (2.4 in Part 2 of `../cauchy-transform-zero-9/audit_hostile_B1.md`). The reader of 2b had the condition among the facts given to him.

## Corrections

*From version 1 to version 2:* all corrections of R1 to R5, S1 to S4 and of the audit of Theorem B1. The tables "issue → place of the repair" are `earlier_versions/repairs_constructor_1.txt` and `repairs_constructor_2.txt`, the complete list for constructor_2 is `errata_2.md`. The larger ones:

| found by | what was wrong or missing in version 1 | place in the published text |
|---|---|---|
| R1 | values of Z at crossing points; vertical lines in the estimate of the jumps; one sign for the jumps | (S2), last sentence; Lemma 1, (1.4'); 1.5 |
| R2, S2 | bundles of parallel lines (the first repair was wrong, too; S2 corrected it) | 3.3 |
| R3 | injectivity of the limit in (S2); (N) without a wrong use of Fuglede's theorem; quantifiers in (P); flux part of (S3) | 3.9, 3.10, 3.14; Definition 1 |
| R4 | orientation of the limit in the proof of Theorem 3 | 4.5 |
| R5, S4 | three sentences on the first page of constructor_1 and one on that of constructor_2 were wrong as worded (examples; "if and only if" for the balance) | first pages; 4.1, examples |
| author, S1 | Z is injective also for a point of an orbit of φ and a point of an orbit of ψ | [1], 1.3, "Mixed pairs" |
| S3 | recurrent orbits in the description of the ends | [2], 3.4 (B) |
| audit of B1 | exceptional crossings: a null set of times can carry flux; Theorem 3 is false without this condition | (S2), last sentence; 3.9 |

*From version 2 to the published texts:* `CHANGES.md` (34 and 14 changes, all from the second round). No statement of a theorem changed.

**What has only one or two readers.** The texts that the readers of the second round wrote for the published copies have not been given to another auditor. The editor of this folder read them and followed the derivations line by line: the Addition to Lemma 8 and the new text on small flux (R3), (4.0) and the end of the proof of (c) in 4.1 (R4; the genus in "Ladders" was computed again with a program of his own), the chain rule in 1.1 (R5), the two examples in 5.2 (iii) of constructor_2 (R5; computed again), the new (F) in 3.4 (R4). He found no error. R3 and the auditor of B1 found the gap that the Addition closes independently of each other, with nearly the same repair. The rest of the texts was read by the editor for the statements and the structure only. Special cases (5.4, 5.5): one hostile audit, no reconstruction.

## What it means for the problem

*Given:* a list that contains every finite complex measure with C(ν) = 0 |ν|-almost everywhere, positive or not, with or without atoms, of any total mass. *Without atoms* the list is complete: the data without ends, or with one end at ∞, give exactly these measures, and no equation is left. *With atoms* one equation is left at every atom, C(ν)(x_j) = 0 itself, and Theorem 5(d) shows that in general it is not a condition on the surface and the branch (it is one if the embedding is unique up to Möbius maps). For purely atomic measures the theorem adds nothing to the definition.
*It is a parametrization, not a test, and the embedding contains the measure.* One can choose the surface and the branch, not the embedding. (S) and (P) are conditions on almost all finite systems of orbits; only surfaces that are glued from polygons can be written down completely. The auditor R3 wrote: "A critical reader may call this a structure theorem."
*Not decided:* which surfaces have a branch of finite variation; which surfaces with ends have a balanced embedding, and when the limits in (0.2) exist; all embeddings if there are several (a criterion for one: target -9); whether the components of a surface have embeddings with disjoint images; the countable set of excluded directions θ (for real ν it contains θ = 0). *Not answered by these theorems, but on the sheet:* which sets carry solutions, and when the equation forces ν = 0 ((4), (I)(d)); a test for a given measure ((I)(a)). For positive measures the folded comb (Theorem 1 of the sheet) is not derived from Theorem 5; it corresponds to the excluded direction θ = 0.
The auditor R5 was asked whether the two first pages answer the question of the sheet for every finite complex measure; his answer, with this list, is Step 5 of `delta_check_R5.md`.

## Files

| file | md5 | what |
|---|---|---|
| constructor_1.md, constructor_2.md | 8d8b7a37bc6e637a8a4947edc374d9c8, 862b1fc061e9109676bd9a9fd50a7d6a | proofs, published texts; changes against version 2 in CHANGES.md |
| earlier_versions/constructor_1_v1.md, earlier_versions/constructor_2_v1.md | e88b76388b3f6f3800eb357dadef4e21, b62dbb134cd60395c3675406ce3101e9 | version 1, as audited by R1 to R5 and S1 to S4; frozen 30 December 2026, 12:01 and 12:40 PT |
| earlier_versions/constructor_1_v2.md, earlier_versions/constructor_2_v2.md | 5ae0c8649b7487d615d47b7d670e9b02, d909d652002483d80f1b98ce6a993c88 | version 2, as read in the second round; frozen 13:01 and 13:08 PT |
| errata_2.md, earlier_versions/repairs_constructor_1.txt, earlier_versions/repairs_constructor_2.txt | 52b155a4e7dd890dc583118b35719eb7, 2466f684cc3fcc8ee8491084b8fc5ff3, 11e3874c139f7f5cd0be0d686138f5d1 | from version 1 to version 2 |
| audit_hostile_R1.md, audit_hostile_R2.md, audit_hostile_R3.md, audit_hostile_R4.md, audit_hostile_R5.md | af9eb8cb6476e5b056427f106fb67fa9, e973b76cc1f0f85cc5738cdc84221203, 818cab8c1d751c8c7e87980f6ba1da1b, 35eba5e56512fdf5e1152e58f9d69a99, 5749643b7f9f6bd65dabacc202281d93 | hostile audits of constructor_1, 12:02 to 12:59 PT; programs in code_audit_R2/, code_audit_R5/ |
| audit_hostile_S1.md, audit_hostile_S2.md, audit_hostile_S3.md, audit_hostile_S4.md | 8d3fe64536256de8613c54ce34137959, 77da5f4dc2db079c294aad5c255e0871, 87c7bed4edb19bf47b7a7da72e4aa8a2, de8234c1876b781b1035b99be64a362c | hostile audits of constructor_2, 12:42 to 13:03 PT; programs in code_audit_S2/, code_audit_S4/ |
| blind_statements_1a.md, blind_statements_1b.md, blind_statements_1b_level2.md, blind_statements_1c.md, blind_statements_1c_level2.md, blind_statements_2a.md, blind_statements_2b.md, blind_statements_2c.md | 0fe7914b2fec371b4793361077b9a627, 7b57a12698a29835e702734ca79b2a5a, e1635f094fc16dc4e75505264ef02177, 85d21148a47ebc8e1682955819cb88e7, d856a5e830d8125e81893ec39c586d8c, 9cb7c6c846ee29cf72e3a98e6f265945, 74fa61eecac82bb72b2733ed8a1c1543, ef0c57e4d8a37d793938e7b0359dce3e | input of the readers of the reconstructions |
| blind_reconstruction_1a.md, blind_reconstruction_1b.md, blind_reconstruction_1c.md, blind_reconstruction_2a.md, blind_reconstruction_2b.md, blind_reconstruction_2c.md | 6b9205ff1fe420145970ec670611cbee, f7f07f0cea41bc8213c1969b97383d21, ce48e57acebd12ab1312f452b753759f, 1b59d3f58b813a8e099ae6b416844f9d, 18280a8b1fa0ec84250ae933eaf7c9c2, fc19e7cf0290a0e08f3867076d2a3588 | reconstructions; finished at 13:19 (1a), 13:16 (1b), 13:02 (1c), 13:02 (2a), 14:19 (2b), 12:56 PT (2c) |
| delta_check_R1.md, delta_check_R2.md, delta_check_R3.md, delta_check_R4.md, delta_check_R5.md | 8e8ea85cbad2d1e532531983a2eef0e5, a30d0c231b303b95f2246b7156e9814b, baeb2dc111aa1bfd2b46457e963ce151, 208471761ec2c7f775d2c93a6919e3b6, f18a1e67e9c3f76532c4ab77400f7598 | second round, by the auditors of the first round, 14:01 to 14:16 PT |
| check_sheet.md | 0e6f9f40d8dc98eaa0607dfe25ab961f | an independent reader compared Theorem 2 on the sheet with the texts of -8 and -9 (statements only), 14:27 to 14:42 PT: OK AFTER FIXES; his 2 errors and 12 inexact places are corrected on the sheet |
| check_sheet_2.md | 924e0fa200ab1eb21d49d85de4bfc200 | second look of the same reader at the changed places of the sheet, 15:17 to 15:22 PT: OK AFTER FIXES; 1 error and 4 inexact places, corrected with his texts word for word |

The reports are printed as they were written. The names of the files in them belong to the shared folder of the working group: `n054_C1_R1_audit_hostile.md` is `audit_hostile_R1.md` here, `n054_C2_S1_audit_hostile.md` is `audit_hostile_S1.md`, `n054_C1a_blind_reconstruction.md` is `blind_reconstruction_1a.md`, `n054_v2_delta_R1.md` is `delta_check_R1.md`, and so on.

## Literature

Short searches by the constructor, the auditors and the editor; no earlier statement of the theorems was found. This is no proof of novelty. What is close: the double cover and the trajectories of a quadratic differential for rational (𝒞ν)² (Martínez-Finkelshtein and Rakhmanov; Shapiro, Takemura and Tater; Bøgvad and Shapiro; Baryshnikov and Shapiro); Strebel (double poles and cylinders); Hilbert and Courant (minimum problem for conformal maps of planar surfaces); Rajala (metric surfaces); de Carvalho and Hall (surfaces folded from paper); Alberti, Bianchini and Crippa (uniqueness of flows of plane fields). See the credits for Theorem 2 on the sheet.

## Vote and record

Three readers voted 3 to 0 for “partial” (`catalog/recheck/panel_N054_v4_A.md`, `_B.md`, `_C.md`; about 75:25, 70:30 and 60:40; first opinions: partial 65:35, partial 60:40, solved 60:40). They read the statements and the record of the checks, not the proofs. *Common reason:* the problem on the sheet includes measures with atoms, and at every atom Theorem 2(d) of the sheet (Theorem 5(a), (0.2), in target -8) keeps the equation itself. For the measures without atoms all three call the theorem a characterization, and for this class alone they would vote “solved”. *What they miss:* a condition on the surface and the sign alone (for positive measures: on the comb) that holds if and only if some embedding satisfies the equation at all atoms, or a proof that there is no such condition in a precise sense.

*Which copy they read.* A copy of the sheet without a label, built at 14:27 PT (tex md5 981a7a03e1ede2577b229b7f2ec0aaea; two of them name it), between 14:36 and 14:46 PT on 30 December 2026. An independent reader compared Theorem 2 in the same copy with the proofs (`check_sheet.md` in target -8: 2 errors, 12 inexact places, 8 optional remarks). His corrections of the first two kinds were entered after the votes, and so were the wishes of the three voters for the sheet. The same reader then read the changed places again (`check_sheet_2.md`: 1 error, 4 inexact places); his texts for them were entered word for word, and after that only the editor has read them in their places. Two of the voters had found one of the errors themselves ("exactly the surfaces with at most one end occur" on page 1). The statement on the atoms, on which the votes rest, was only made more exact: at every atom the equation itself remains, as before.

2026-12-30 15:27 PT. Published in commit 79be4b4e5. Entered: `problems.yaml` (N054; its target is `cauchy-transform-zero-8`), `catalog/openness/B_riesz.md` (P097-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **partial**; the literature status stays STILL OPEN; no count changed.

**Added on 2026-12-30, 19:47 PT.** The question of this file which surfaces with ends have a balanced embedding is answered in the negative, in the following sense: there is no Borel set of surfaces with a branch (in the space of densities and flows), and no Borel set of measures, that decides it for all connected surfaces (Theorem 3(a) of the sheet N054; `targets/cauchy-transform-zero-10/AUDIT.md`; for the folded combs of positive measures `targets/cauchy-transform-zero-11/AUDIT.md`). For a given measure the equations are a Borel condition; the proofs use infinitely many atoms, for surfaces and combs some of them limits of others. Missing is a condition for connected surfaces whose ends are all isolated, and for combs with isolated atoms; the first case is two ends. The target of N054 in `problems.yaml` is `cauchy-transform-zero-10` now. For the label of N054 see the end of `targets/cauchy-transform-zero-10/AUDIT.md`.

**Added on 2026-12-30, 22:17 PT.** The question of this file which surfaces with ends have a balanced embedding is answered for connected surfaces whose ends are all isolated: there is a criterion on the surface and the branch, for two ends one inequality between two numbers (Theorem 4 of the sheet N054; `targets/cauchy-transform-zero-12/AUDIT.md`). In general no Borel condition decides it (Theorem 3 of the sheet). The question of this file whether the components of a surface have embeddings with disjoint images has an answer, too, if all ends are isolated or there are no ends: criteria on all components together, and simpler ones on each component if they are open almost everywhere and at most one of them has infinitely many ends (Theorem 4(g) of the sheet). The target of N054 in `problems.yaml` is `cauchy-transform-zero-12` now. For the label of N054 see the end of `targets/cauchy-transform-zero-12/AUDIT.md`.

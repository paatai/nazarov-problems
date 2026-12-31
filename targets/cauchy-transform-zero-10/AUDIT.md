Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-10 (problem N054, measures with atoms: no Borel condition decides whether a balanced embedding exists)

**What is claimed** (exact statements: Section 0 of `constructor_C1_v2.md`, `constructor_C4_v2.md` and `constructor_C5_positive_line.md`, Section 1 of `constructor_C3.md`; surfaces, signs, ends, embeddings: target `cauchy-transform-zero-8`). By Theorem 5 of target -8 a finite complex measure that satisfies C(ν) = 0 off its atoms is given by a planar flat surface with a half-turn, a sign and an embedding, and it is a solution if and only if the embedding is *balanced*: one equation at every atom. *Theorem C1:* there is a map T ↦ ν_T from the trees on the natural numbers to these measures, continuous in total variation, such that the surface of e^{iθ}ν_T with its sign has a balanced embedding if and only if T has an infinite branch, for every allowed θ. *Corollary, Theorem C2:* so no Borel set of measures, and no Borel set of surfaces with a sign, decides whether there is a balanced embedding, already for connected surfaces. *Theorem C3:* the set of the measures whose surface has a balanced embedding (for almost every θ) is a complete analytic set. *Theorem C4:* the sequences of different points that are exactly the atoms of a purely atomic solution, with complex masses of finite sum, form a complete analytic set; the same for bounded sequences of real isolated points with real masses. *Theorem C5:* the compact sets on the real line that are the support of a finite positive solution (atoms are allowed) form a complete analytic set. *Theorem C6:* the sequences of different real points that are exactly the atoms of a purely atomic solution with positive masses form a complete analytic set; the same for points of the plane.

On the sheet: Theorem 3(a) (C1, C2 and the Corollary), the remark after (e) (C3), Theorem 3(c) (C4), 3(d) (C5), 3(e) (C6). The folded combs of positive measures are in target `cauchy-transform-zero-11`, Theorem 3(b).

## Verdicts

| claim | hostile audit | independent reconstruction | second reading of the corrected text |
|---|---|---|---|
| Theorem C1, Corollary | two: VALID WITH FIXES (a definition, a reference, wordings), VALID WITH FIXES (one sentence, a definition) | PROVED, level 1, with another construction | VALID |
| Theorem C2 | the same two: VALID; VALID WITH FIXES (wording) | PROVED, level 1 | VALID |
| Theorem C3, upper bound (the set is analytic) | one: VALID WITH FIXES (definition of "balanced", two references) | **none** | VALID |
| Theorem C3, lower bound | contained in Theorem C1 | contained in Theorem C1 | – |
| Theorem C4 | one: VALID | PROVED, level 1 | VALID |
| Theorems C5, C6 | one: VALID, nothing to correct | PROVED, level 1, with another construction (one for both theorems) | not needed, the text is not changed |
| remarks on point charges in `constructor_C3.md`, Section 2 | VALID WITH FIXES | none | VALID |

No fatal error and no gap was found. *Level 1:* the reader had only the statements and the facts that may be used (`blind_statements_C1_C2.md`, `blind_statements_C4.md`, `blind_statements_C5_C6.md`). For C1, C2 there was a file with key steps; it was opened after the proof was complete (Section 11 of the report). For C4, C5, C6 there was none; the reader of C5, C6 had written the reconstruction of C4 before.

*The statement file for C1, C2* has the definition of the surfaces from version 1 of target -8; for the surfaces of solutions both versions are fulfilled (see AUDIT.md there). (Added on 31 December 2026: (P) is printed there "for all n and l > 0" and is to be read "for almost every l > 0". Apart from the facts quoted from target -8 the reader uses of (P) only that almost all orbits are injective, in his 9.2 (i).)

## What is excluded, and what is not

* *Excluded:* every Borel condition on the surface and the sign, or on a measure that satisfies the equation off its atoms, that decides for all connected surfaces whether there is a balanced embedding; for point charges, with complex, real or positive masses, every Borel condition on the positions that is valid for all sequences; every Borel condition that decides for all compact sets on the real line whether they are the support of a positive solution. A criterion for a smaller class is not excluded by this.
* *The equations themselves are a Borel condition:* for a given measure they can be tested, and the set of all solutions is a Borel set. What is not Borel is the existence of an embedding that satisfies them, or of the charges if only the points or the support are given.
* *Infinitely many atoms.* The examples for C1, C2 have atoms that are limits of other atoms. For connected surfaces whose ends are all isolated the second auditor of C1 sketches a compactness argument which says that there is a Borel condition (`audit_hostile_C1_2.md`, Section 5); two readers in the vote give the same argument, but it has no audit, and it gives no explicit criterion. An explicit criterion is known if the embedding is unique up to Möbius maps: there is a balanced one if and only if one point is the balance point of all ends, except of an end that lies at this point, and the limits exist after this point has been sent to ∞. For finitely many point charges the question is linear algebra.
* *The measures ν_T are neither positive nor real.* For the combs of positive measures see target -11; for the surfaces of positive or real measures nothing is proved.
* *C5: "support" cannot be replaced by "carries"*, because a point mass is a solution on every set. Without atoms the question is easy on a line (the sets of positive length carry positive solutions) and not a Borel question in the plane, part (E)(a) of the sheet.
* *Theorems C4, C5, C6 are on positions and supports, not on surfaces or combs.* Whether a theorem like C1 holds for the surfaces of purely atomic measures is not known; if the closure of the set of atoms is countable, there is a criterion (`constructor_C3.md`, Section 2).
* *Not excluded:* criteria that are not Borel, and other lists of the solutions with atoms.

## Corrections

`CHANGES.md` has all changes with the old and the new texts. `delta_check.md` is the comparison of the corrected texts with the audited ones. *The sheet:* an independent reader compared page 1 and Theorem 3 with the texts of the targets -8 to -11, first in the copy that the six readers of the vote had (`check_sheet.md`), then in the version after the vote (`check_sheet_2.md`); each time OK AFTER FIXES, and all corrections are entered in the published sheet.

## Files

| file | md5 | what |
|---|---|---|
| constructor_C1_v2.md, constructor_C4_v2.md, constructor_C3.md, constructor_C5_positive_line.md | 918ae8ae89fe9de053aa1e8d6dbdb469, 873c6fe36049e91302da6ac4a4dc6512, c44b016512a627d668bb80004016284a, 70226357eceead78434d9386cf5b84f6 | proofs, published texts |
| earlier_versions/constructor_C1.md, earlier_versions/constructor_C4_point_charges.md, earlier_versions/constructor_C1_addendum.md | 690810f0081bac97c5482e54b6c7d85b, 337037921e0294d7529595b49df0ad58, 9753884d1cb8b215686c96f7c1484e4b | the audited texts |
| earlier_versions/constructor_C1_addendum_v2.md, earlier_versions/errata_C1.md, earlier_versions/CHANGES_C1_v2.md, earlier_versions/CHANGES_C4_v2.md | fdb87063ede77a8f46113a5cb58f0d42, 58825cef301acb954c2e0fc0860caa7a, 6bc3831845441b0511336f65bbc85618, f7a3fc9b910c3dd31e527984b8b80ae2 | version 2 of the addendum; errata of the author; lists of changes |
| audit_hostile_C1_1.md, audit_hostile_C1_2.md | f3dfba93b0ceb97d2bd5691e9e2baff4, 3761016554f5b2dd78c234ca5adf4212 | two independent hostile audits of C1, C2, from 15:59 PT, 30 December 2026; programs of the first one in code_audit_1/ |
| audit_hostile_C3_C4.md | b0963bd87b0b4901ff0f8afe421e2614 | hostile audit of C4 and C3, from 16:29 PT; programs in code_audit_C4/ |
| audit_hostile_C5_C6.md | 65ea7f74bc5aed5a4f25171d94cae1b3 | hostile audit of C5 and C6, 18:18 to 18:28 PT; programs in code_audit_C5/ |
| delta_check.md | 664c3d1aaba486351f92940edd0bd778 | second reading of the three corrected texts, 18:17 PT |
| check_sheet.md, check_sheet_2.md | f2b74cd7b6d19c6e829decc1bb74d730, 906cafa3ffbccb028e1f40d0cf2d0374 | comparison of page 1 and Theorem 3 of the sheet with the proofs of the targets -10 and -11: first the copy without a label, then the changes after the six votes |
| blind_statements_C1_C2.md, blind_statements_C1_C2_level2.md, blind_statements_C4.md, blind_statements_C5_C6.md | eb23da798d348c75d5f2285a2fd75346, 126eead87292927b129adeb12ca1e454, 5a4c53617e62f303f753e9a133bc516b, ff09d143ed8e600a2c84bf350ec5ecc2 | input of the readers of the reconstructions |
| blind_reconstruction_C1_C2.md, blind_reconstruction_C4.md, blind_reconstruction_C5_C6.md | 4aff0d8874a3fe9ee04eab7459849bd0, 880dd6601befeb4fd70e94a232d2b00d, a2366afbbc6be1af95c8ee3d0f0cca4a | reconstructions: C1, C2 from 15:59 to 16:29 PT, programs in code_blind_C1/; C4 from 16:29 PT; C5, C6 from 18:17 to 18:52 PT |
| code/ | | numerical tests of the author |

Names in the reports: `n054_NB_audit_hostile.md` is `audit_hostile_C1_1.md` here, `n054_NB_audit_hostile_2.md` is `audit_hostile_C1_2.md`, `n054_C4_audit_hostile.md` is `audit_hostile_C3_C4.md`, `n054_atoms_delta.md` is `delta_check.md`, `n054_NB_blind_reconstruction.md` is `blind_reconstruction_C1_C2.md`, `n054_C5_audit_hostile.md` is `audit_hostile_C5_C6.md`, `n054_C5_blind_reconstruction.md` is `blind_reconstruction_C5_C6.md`. "Theorem C2" means in this folder the theorem on surfaces; in target -11 the same name is used for the theorem on folded combs.

## Literature

Short searches by the auditors and the editor (for C5, C6 by the editor, 30 December 2026, 19:18 PT); no earlier statement was found, and this is no proof of novelty. The method, a Borel map from the space of the trees, is standard (Kechris, Classical Descriptive Set Theory, 27.1). Nearest results: Bishop (EMS Surv. Math. Sci. 2026), the conformally removable compact sets are not a Borel set; part (E)(a) of the sheet; for finitely many point charges Newton and Ostrovskyi (Nonlinearity 25, 2012), linear algebra.

## Vote and record

Six readers read a copy of the sheet with Theorem 3(a) to (c) and without a label (the statements and the record of the checks, not the proofs; tex md5 85556ddab8c1115e68d29714dd1fdc49); (d) and (e) were in their checks then and were not counted. A, B and C, readers of the first three rounds, voted 3 to 0 for “solved”, each with about 65:35 (`catalog/recheck/panel_N054_v5_A.md`, `_B.md`, `_C.md`). G, H and I, the readers of the fourth round, who had voted for “partial” because of the atoms, voted 2 to 1 for “solved”: H and I for “solved” (about 65:35 and 62:38), G for “partial” (about 65:35) (`panel_N054_v5_G.md`, `_H.md`, `_I.md`). Together 5 to 1 for “solved”. *The strongest objection*, the reason of reader G and named by others, too: Theorem 3 is on surfaces and combs, the data of our own parametrization, and not on the measures, for the solutions themselves form a Borel set (two readers of 22 December had rejected (E)(a) as an answer for this reason); and its proof for them needs atoms that are limits of other atoms, so for a few atoms with a density a criterion is neither given nor excluded. The vote of G would change with a criterion for surfaces and combs with isolated atoms, or with a list of the solutions with atoms by free data. C, H and I add that an error in Theorem 3 would bring their votes back to “partial”. *Reason of the label:* Missing is, for connected surfaces whose ends are all isolated, and for combs with isolated atoms, a condition on the surface and the sign (on the comb) that holds if and only if a balanced embedding exists; the first case is two ends. Of six readers five voted for “solved” and one for “partial”; for a change of the label all six votes are needed here, so it stays partial.

30 December 2026, 19:47 PT. Published at 19:40 PT in commit c8250e3c6. Entered: `problems.yaml` (N054; its target is `cauchy-transform-zero-10`), `catalog/openness/B_riesz.md` (P097-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **partial**; the literature status stays STILL OPEN; no count changed.

**Added on 2026-12-30, 22:17 PT.** The remark of this file on isolated ends is settled: if all ends of a connected surface are isolated, there is a criterion for a balanced embedding, and it is a Borel condition (Theorem 4 of the sheet N054; `targets/cauchy-transform-zero-12/AUDIT.md`, Theorems E4', E5 there). Ends that are limits of other charges are therefore necessary in the examples for Theorems C1 and C2. The target of N054 in `problems.yaml` is `cauchy-transform-zero-12` now. For the label of N054 see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. Correction to the paragraph on the vote in this file: the final report of reader I says 60 to 40; 62 to 38 was an earlier state of it.

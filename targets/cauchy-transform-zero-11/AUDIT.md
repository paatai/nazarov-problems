Curated by Paata Ivanisvili

# AUDIT: target cauchy-transform-zero-11 (problem N054, positive measures with atoms: no Borel condition on the folded comb decides whether a balanced embedding exists)

**What is claimed** (exact statement: Section 0 of `constructor_C2_v2.md`; folded combs, the condition (T), embeddings, balance: paper `cauchy-combs`, version 1.2, and Theorem 1 of the sheet, where (T) is called (T*)). By that paper a folded comb with (T) belongs to a positive solution if and only if it has a *balanced* embedding: one equation at every atom. *Theorem C2:* there is a Borel map T ↦ c_T from the trees on the natural numbers to the folded combs of mass 1 with (T) such that c_T has a balanced embedding if and only if T has an infinite branch. So there is no Borel set B in the space of the combs (convergence in measure) such that for all combs c with (T): c is in B if and only if c has a balanced embedding, that is, if and only if c is, up to an additive constant for the levels, the comb of a solution. All c_T belong to measures with compact support.

On the sheet: Theorem 3(b). In some reports the theorem is called C⁺, because target -10 has a Theorem C2 on surfaces.

## Verdicts

| part | hostile audit | independent reconstruction | corrected text |
|---|---|---|---|
| statement; Parts 0 to 3 and 6 (constants, measure on the line, comb, all embeddings, map of the folded surface); use of the paper `cauchy-combs` | auditor 1: VALID WITH FIXES (one wording of the statement, one definition, single sentences) | reader 1: claims S1, S2, S6, S10 and how the ten claims give the theorem: PROVED, level 2 | VALID |
| Parts 4, 5, 7, 8 (functions in annuli; balanced ⇒ infinite branch; explicit functions; limit at the atoms for all radii) | auditor 2: VALID | reader 2: claims S3, S4, S5, S7, S8, S9: PROVED, level 2 | VALID |
| Part 9 (the map is Borel, end of the proof) | auditor 1: VALID WITH FIXES (two sentences); auditor 2: VALID WITH FIX (two sentences) | reader 1: S10, even continuous | VALID |

No fatal error and no gap was found. *Corrected text:* 17 changes of single sentences, mostly texts of the auditors; a reader who is neither the author nor an auditor of this proof compared each of them with the reports and read it in its place (`delta_check.md`). *Every part except Part 9 has one hostile auditor;* auditor 1 also derived the displayed formulas of 4.1 to 5.3, 7.1 to 8.2 again and read the other half for the logic.
*Level 2:* after a first attempt with the statement alone (30 minutes) the readers had ten single claims without reasons (`blind_statements_level2.md`); they show the construction. *Level 1:* before that, both readers had written down constructions of their own with the same mechanism. Reader 1 has a complete argument whose routine estimates are only indicated (his Section 1); reader 2 proved both directions for an abstract base measure and only sketched the base measure (his Sections 0 to 10).

## What is excluded, and what is not

* *Excluded:* every Borel condition on (H, τ, J) that decides for all combs with (T) whether there is a balanced embedding; the same for all combs with (T) of measures with compact support.
* *Not excluded:* a criterion for finitely many atoms, for atoms that are isolated points of the support, or for special classes of combs; criteria that are not Borel conditions; other lists. In the example infinitely many atoms are limits of other atoms. *Isolated atoms:* auditor 1 proves in a remark (`audit_hostile_1.md`, Section 4) that for combs with J bounded from above whose atoms are all isolated the existence of a balanced embedding is a Borel condition; one reader in the vote followed the argument and finds it right, but it has no audit, and it gives no explicit criterion. For combs of finitely many intervals the embedding is unique, and the balance is one complex equation for every atom (paper `cauchy-combs`).
* For a given comb *with* a given embedding the balance is a Borel condition; what is not Borel is the existence of the embedding.
* *The theorem is on combs,* where the point ∞ is fixed, not on the surfaces of target -8 that belong to positive measures; for the surfaces of positive or real measures nothing is proved.
* Positive point charges without a density are not treated here; for them see Theorem C6 in target `cauchy-transform-zero-10`.

## Files

| file | md5 | what |
|---|---|---|
| constructor_C2_v2.md, CHANGES.md | f609c79bcd932b61f751161eb2aa6834, f221150ccf93e292350a4c5fe6677ddd | proof, published text; all changes against the audited text |
| earlier_versions/constructor_C2_v1.md | 80352f50a797b595aa2b6a8f94ecd247 | the audited text |
| audit_hostile_1.md, audit_hostile_2.md | 47046e548aaf64ecaf27baa47d511c67, cd0e62093d688923b5c151713c3e43be | hostile audits, from 16:24 PT, 30 December 2026; programs of the first one in code_audit_1/ |
| blind_statements.md, blind_statements_level2.md | f59ffb5027785bb50b92ad9146f82c36, e8db20c6c7cda09ed3287e595ad9a87d | input of the readers of the reconstructions: the theorem; the ten claims |
| blind_reconstruction_1.md, blind_reconstruction_2.md | 9ed8d95880081d6726fdae3164712483, 54a0f896748b503569c105d9195dbccc | reconstructions, 16:24 to 17:19 PT |
| delta_check.md | 1a8c1bbccc611d879052f99763e70214 | second reading of the corrected text |
| code/ | | numerical tests of the author |

Names in the reports: `n054_C2P_audit_hostile_1.md` is `audit_hostile_1.md` here, `n054_C2P_blind_1.md` is `blind_reconstruction_1.md`, and so on. The text calls the list of changes CHANGES_C2_v2.md; it is `CHANGES.md` here. The reader of the changes suggests six better wordings (W1 to W6, end of `delta_check.md`); none is necessary for the proof, and they are not carried out, so that the text is the one that was read.

## Literature

One short search by the first auditor and one by the editor; no result of this kind on combs, or on equilibria of infinitely many charges, was found, and this is no proof of novelty. The method is standard (Kechris, 27.1); nearest results: Bishop (EMS Surv. Math. Sci. 2026) and part (E)(a) of the sheet.

## Vote and record

Six readers read a copy of the sheet with Theorem 3(a) to (c) and without a label (the statements and the record of the checks, not the proofs; tex md5 85556ddab8c1115e68d29714dd1fdc49); (d) and (e) were in their checks then and were not counted. A, B and C, readers of the first three rounds, voted 3 to 0 for “solved”, each with about 65:35 (`catalog/recheck/panel_N054_v5_A.md`, `_B.md`, `_C.md`). G, H and I, the readers of the fourth round, who had voted for “partial” because of the atoms, voted 2 to 1 for “solved”: H and I for “solved” (about 65:35 and 62:38), G for “partial” (about 65:35) (`panel_N054_v5_G.md`, `_H.md`, `_I.md`). Together 5 to 1 for “solved”. *The strongest objection*, the reason of reader G and named by others, too: Theorem 3 is on surfaces and combs, the data of our own parametrization, and not on the measures, for the solutions themselves form a Borel set (two readers of 22 December had rejected (E)(a) as an answer for this reason); and its proof for them needs atoms that are limits of other atoms, so for a few atoms with a density a criterion is neither given nor excluded. The vote of G would change with a criterion for surfaces and combs with isolated atoms, or with a list of the solutions with atoms by free data. C, H and I add that an error in Theorem 3 would bring their votes back to “partial”. *Reason of the label:* Missing is, for connected surfaces whose ends are all isolated, and for combs with isolated atoms, a condition on the surface and the sign (on the comb) that holds if and only if a balanced embedding exists; the first case is two ends. Of six readers five voted for “solved” and one for “partial”; for a change of the label all six votes are needed here, so it stays partial.

30 December 2026, 19:47 PT. Published at 19:40 PT in commit c8250e3c6. Entered: `problems.yaml` (N054; its target is `cauchy-transform-zero-10`), `catalog/openness/B_riesz.md` (P097-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N054 stays **partial**; the literature status stays STILL OPEN; no count changed.

**Added on 2026-12-30, 22:17 PT.** The remark of auditor 1 on isolated atoms is contained in a theorem now, also for supports that are not compact: for folded combs with (T) whose atoms are all isolated there is a criterion for a balanced embedding, and it is a Borel condition (Theorem 4 of the sheet N054; `targets/cauchy-transform-zero-12/AUDIT.md`, Theorem E6 there). For the label of N054 see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. Correction to the paragraph on the vote in this file: the final report of reader I says 60 to 40; 62 to 38 was an earlier state of it.

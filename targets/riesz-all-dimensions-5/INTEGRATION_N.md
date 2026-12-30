Curated by Paata Ivanisvili

# INTEGRATION of Part 4 of `riesz-all-dimensions-5` (Theorem N, Theorem E1; N041, N045, N050)

30 December 2026, 06:30 PT. Base: the working branch, commit f804dd44f (fetched 06:26 PT; the sheets and `INTEGRATION.md` are the same as at 0bb7173c5). **All labels stay partial; no new pair (s,d).** `INTEGRATION.md` (Parts 1-3) does not change.

## (a) `problems.yaml`
No change. The two results are tools; they change neither the range of a theorem nor what is open. The titles, papers and labels of N041, N045, N050 stay.

## (b) `catalog/openness/B_riesz.md`
Three Old/New pairs (blocks P053-Q1, P075-Q1 / P092-Q1, P086-Q1): file `openness_pairs.md` of the package, with the md5 of the file before and after.

## (c) `catalog/recheck/LOG.md`, `PROGRESS.md`
`LOG.md`, new entry:
- 2026-12-30, 06:30 PT: **N041, N045, N050 stay partial: two results for measures without comparable balls.** No label, no count and no field changed.
  *Theorem N* (s > 1 not an integer, every d): the energy of a reflectionless measure at distances at most r is at most C·r^z on every ball, z = z(s, d) > 0, without any bound for small balls; weak limits of reflectionless measures with bounded energies and uniformly small tails are reflectionless. One remark of the first text was wrong (bounded tails are not enough); the auditor gave an example and the correct statement.
  *Theorem E1* (model result): kernels z|z|^(−s−a) with a near 0 or 2; the Riesz kernel a = 1 is not covered.
  *Checks:* two hostile audits VALID (one and seven small fixes, built in), two blind reconstructions PROVED at level 1. `targets/riesz-all-dimensions-5/AUDIT.md`, Part 4.

`PROGRESS.md`, new line:
- 2026-12-30 06:30 PT — **N041, N045, N050 (stay partial): the energy of reflectionless measures does not concentrate at small distances.** For non-integer s > 1 in every dimension the interaction energy of the pairs at distance at most r is at most C·r^z on every ball, with z > 0 depending only on s and d. No bound for the masses of small balls is assumed. So one of the two hypotheses in the compactness theorem of Jaye and Nazarov for reflectionless measures is automatic. This is a tool for measures without comparable balls; no new pair (s, d) is settled. A model result for other kernels: near the end points a = 0 and a = 2 of the family z|z|^(−s−a) there are no random reflectionless measures that are invariant under dilations and change of the base point. Two hostile audits and two blind reconstructions are positive.

`STATE.md`: no change of the counts.

## (d) Files
| File | State |
|---|---|
| `problems/N041-…/problem.tex`, `.pdf` (12 pp.) | new paragraphs "Energy at small distances" (theorem) and "Kernels near the end points"; one record |
| `problems/N045-…/problem.tex`, `.pdf` (7 pp.) | new paragraph "Energy at small distances"; one record |
| `problems/N050-…/problem.tex`, `.pdf` (7 pp.) | new paragraph "Kernels near the end points"; one record |
| `targets/riesz-all-dimensions-5/AUDIT.md` | Part 4 added; everything else, with "Recorded", unchanged |
| same folder, new files | `theorem_N.md`, `theorem_E1.md` (final texts), `constructor_N.md`, `constructor_E1.md`, `blind_statements_*`, `audit_hostile_*`, `blind_reconstruction_*`, `code_audit_N/`, `code_audit_E1/`, this file |

## (e) Remarks
1. The exchange folder of these texts is `riesz-all-dimensions-4`. There is no such folder on the branch, so they are Part 4 of `riesz-all-dimensions-5`.
2. On the sheet N041 the theorem is stated for reflectionless measures (Theorem N with Lemma A). Lemma A, Corollary C and the example are texts of the hostile auditor; they were not among the blind statements. The integrator derived them again and found no error.
3. The paper `riesz-comparable-balls` does not change now; a note for its next version is in `REVISIONS.md` of the package.
4. There is no PDF of the blind reports, so none is delivered.
5. On the three sheets and in `AUDIT.md` one comment line "RESERVED" (not visible in the PDF) marks the place of the next addition.

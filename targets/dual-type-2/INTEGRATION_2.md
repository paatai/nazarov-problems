Curated by Paata Ivanisvili

# INTEGRATION, second part: package `integration/n142T2b` (N141, N142; target `dual-type-2`), 30 December 2026

Base: the working branch at commit ca58843e7. The first part (`integration/n142T2`, commit bbf0e40f6) is already on the branch. **Both problems stay OPEN, both labels stay `partial`, no count changes.** The paper `coefficient-problem-type-2` is with two paper auditors and is not changed here; the addition for it is in the exchange, `merge/coefficient-problem-type-2/THEOREM7_ADDITION.md`.

**What is new.** The second blind file says PROVED at level 1 for Statements 2, 3, 6, 7, 8. So every statement of the target has passed both checks. For Statement 6 the blind reader has a stronger form with a proof of ten lines.

## (a) `problems.yaml`

`problems_yaml_N141.yaml`: complete new entry, only `our_status` is changed, in one sentence. The old sentence said that bodies whose dual norm has type 2 contain an ellipsoid for which the dual condition still holds, and "not all bodies do". As it stands this is false: every body with d(K) > 0 contains some ellipsoid with the dual condition; what fails in general is a constant that does not depend on the dimension. N142: no change. `recorded` and `recorded_commit` of N141 need not be changed, because the main result is the same.

## (b) `catalog/openness/E1_uncertainty.md`

New last line of the block **P014-Q3** (N141); P014-Q4: nothing new.

```
- 2026-12-30 (12:06 PT; project result, `targets/dual-type-2/AUDIT.md`): status word unchanged, STILL OPEN. The second half of the blind check is finished: all statements of the target are PROVED at level 1. Correction to the line of 11:33 PT: if the dual norm of K has type 2, K contains an ellipsoid for which the dual condition holds with a constant that does not depend on the dimension; for the coefficient bodies of bounded functions no ellipsoid has this property with a constant independent of the dimension. New on the sheet, elementary: the functionals that separate a multiple of K from the solutions can be scaled by factors in [0,1] so that they lie in one box and touch each of its facets (item (xxvii)). For a proof of the finite-dimensional question one would have to combine them for all coordinates at the same time; this is open.
```

## (c) `catalog/recheck/LOG.md`, new line

```
- 2026-12-30, 12:06 PT: **N141, N142 (stay partial; literature: still open): second part of the target `dual-type-2`.** No label and no count changed.
  *Checks:* second blind file finished (Statements 2, 3, 6, 7, 8 PROVED, level 1). All statements of the target have now passed both checks.
  *Stronger form:* Statement 6 ("one coordinate at a time") holds with numbers that do not depend on the signs, with one point mass and with the constant 1; statement and proof are due to the blind reader. It is elementary; novelty is not claimed.
  *Sheets:* N141: new item (xxvii), one sentence in item (xxv) corrected. N142: one reference.
  *Corrected:* "not all bodies contain such ellipsoids" was false as written (found by the first paper auditor); what fails in general is a constant independent of the dimension. The same wording is in the PROGRESS line and in the openness line of 11:33 PT.
  *Paper:* not changed; the addition (Section 7.2, Proposition 7.1) waits for the merge of the two paper audits.
  *Files:* the text of the constructor, the hostile audit and the programs, which were held back during the blind check, are in the target folder now.
```

## (d) `PROGRESS.md`, new line

```
- 2026-12-30 12:06 PT — **N141, N142 (stay partial): the checks of the type 2 theorem are complete.** The second half of the blind reconstruction confirms all remaining statements. For one of them the reader found a stronger and much simpler form: the functionals that show that a body has no good solution can be scaled so that they fit into one box and touch each of its sides. Correction to the entry of 11:33 PT: every body with the dual condition contains some ellipsoid with the dual condition, but in general not with a constant independent of the dimension; for type 2 one has such a constant, and for Nazarov's bodies of bounded functions one has not. The finite-dimensional question stays open. `targets/dual-type-2/AUDIT.md`.
```

## (e) `STATE.md`, new line

```
- 2026-12-30 12:06 PT: N141, N142: target `dual-type-2` complete (both checks for all statements; package `integration/n142T2b`). Next: merge of the two paper audits of `paper/coefficient-problem-type-2`, with the addition THEOREM7_ADDITION.md; after it the paper line on the sheets N141 ("items (xxv) and (xxvi)" becomes "items (xxv)--(xxvii)", version, pages) and N142.
```

## (f) Files

Copy `problems/` and `targets/` over the folders of the same name. Not for the repository: `PROGRESS_integrator.md`, `DONE.txt`, `problems_yaml_N141.yaml`.

- `problems/N141-…/problem.tex`, `.pdf` (26 pages; base md5 of the tex file 5e7283525b74df89ec0c4c1cb16809a2)
- `problems/N142-…/problem.tex`, `.pdf` (14 pages; base md5 1c9d57c768891d860020654a69de8a88)
- `targets/dual-type-2/`: new `AUDIT.md` (base md5 4cc33317dc67f71a6bfb165d84c713f9), `blind_statements_2.md`, `blind_reconstruction_2.md`, `INTEGRATION_2.md` (this file); held back before: `constructor_A.md` (two notes more than in the first package), `audit_hostile.md`, `log.md`, `remarks_other_line.md`, `blind_statements_all.md`, `code/check_E4.py`, `code/check_single.py` with outputs; new: `code/check_balance.py` with output. The files of the first part that are not named here stay as they are.

## (g) What only one reader has seen

1. The stronger form of Statement 6 has one proof, by the blind reader; the integrator has read it and tested the statement. The hostile auditor has not seen it.
2. In THEOREM7_ADDITION.md the paragraph on the meaning for L(K) is by the integrator; the merging auditor should check it.
3. `remarks_other_line.md` is not audited.

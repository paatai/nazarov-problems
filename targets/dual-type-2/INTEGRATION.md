Curated by Paata Ivanisvili

# INTEGRATION: package `integration/n142T2` (N141, N142: the dual norm has type 2), 30 December 2026

Target `dual-type-2` (constructor's folder in the exchange: `targets/fdq3-proof`). Base: the working branch of the project at commit b7457d953 (the sheets and the two entries are the same as at 5076e0d02). **Both problems stay OPEN, both labels stay `partial`, no count changes. FD-Q3 for general bodies is open.**

**State of the blind reconstruction.** First file (Statements 1, 4, 5): PROVED at level 1. These are the statements on which the sheets and the paper rest. Second file (Statements 2, 3, 6, 7, 8 of `blind_statements_all.md`): not finished when this was written. Statement 6 ("one coordinate at a time") is therefore not on the sheets and not in the paper; the texts are prepared.

## (a) `problems.yaml`

Complete new entries (checked with a yaml parser): `problems_yaml_N141.yaml`, `problems_yaml_N142.yaml`. `recorded` and `recorded_commit` are for the coordinator.

- N141, changed: `our_status` (two insertions), `short_title` (+ "for spaces whose dual has type 2"), `papers` (+ `coefficient-problem-type-2`), `keywords` (+ type 2, ellipsoids).
- N142, changed: `our_status` (new case (8)), `papers` (+ the new paper), `keywords` (+ type 2).
- `target` is unchanged in both entries. For N141 `dual-type-2` would also be possible.

## (b) `catalog/openness/E1_uncertainty.md`

New last line of the block **P014-Q3** (N141):

```
- 2026-12-30 (11:23 PT; project result, `targets/dual-type-2/AUDIT.md`): status word unchanged, STILL OPEN. The conjecture is true without a loss for all real and complex Banach spaces X whose dual has type 2 and all Bessel systems, finite or infinite. (The draft paper proves it also if only the closed span of the ψ_j in X* has type 2; for infinite systems only one reader has seen this extension.) In finite dimension L(K) ≤ C τ d(K)⁻⁴, where τ is the type 2 constant of the dual norm of K; such a body contains an ellipsoid for which the dual condition still holds, and Bang's choice of signs applies. In general such an ellipsoid does not exist with a constant that is independent of the dimension (example: coefficients of bounded functions). [Corrected 30 December 2026: the first version said that not all bodies with the dual condition contain such ellipsoids; as it stands this is false.] Credits: a matrix lemma of the first proof is Theorem 8 of K. Ball, Invent. Math. 104 (1991); W. B. Johnson's remark (MathOverflow 22587) has the opposite hypothesis, type 2 of X. Hostile audit VALID WITH FIXES (credits only), blind reconstruction PROVED at level 1 with a shorter proof; new as far as we can tell (one short search). Open: the finite-dimensional question for general K. Paper `paper/coefficient-problem-type-2` (draft).
```

New last line of the block **P014-Q4** (N142):

```
- 2026-12-30 (11:23 PT; project result, `targets/dual-type-2/AUDIT.md`): status word unchanged, STILL OPEN. The answer is yes for all real and complex spaces X whose dual has type 2; the closed span of the ψ_j in X* need not be reflexive, so the case is not contained in the reflexive one. It is also yes, for every X, if some bounded linear operator from this span into a Hilbert space is bounded from below on the ψ_j (a case of the criterion in the final paper `coefficient-problem-u`). Checks and paper as in the last line of P014-Q3.
```

## (c) `catalog/recheck/LOG.md`, new line

```
- 2026-12-30, 11:23 PT: **N141, N142 (stay partial; literature: still open): spaces whose dual has type 2**. No label and no count changed. Text with hostile audit (VALID WITH FIXES: credits and comparisons only) and blind reconstruction (first file PROVED, level 1; second file, on side results, pending), `targets/dual-type-2/AUDIT.md`. Sheet N141: new items (xxv) (type 2, ellipsoids) and (xxvi) (maps with bounded influences). Sheet N142: type 2 in item (xii), operators into a Hilbert space in item (vii). New paper `paper/coefficient-problem-type-2` (10 pages, draft, paper audits pending). Open: FD-Q3 for general K.
```

## (d) `PROGRESS.md`, new line

```
- 2026-12-30 11:23 PT — **N141 (stays partial), N142 (stays partial): spaces whose dual has type 2.** The conjecture that Nazarov recalled is true for all Bessel systems in all Banach spaces whose dual has type 2, real or complex, finite or infinite, with a solution in the space itself and with a bound that is linear in the type 2 constant. The reason is geometric: a convex body whose dual norm has type 2 contains an ellipsoid that still satisfies the dual condition, and for ellipsoids Bang's choice of signs gives the solution. The bodies that belong to bounded functions, Nazarov's own case, contain no ellipsoids with this property and a constant that is independent of the dimension, so the two classes are different. [Corrected 30 December 2026, as in (b).] For all bodies there is a partial result on maps from the cube with bounded influences. The finite-dimensional question for general bodies stays open. `targets/dual-type-2/AUDIT.md`; paper `coefficient-problem-type-2` (draft).
```

## (e) `STATE.md`, new line

```
- 2026-12-30 11:23 PT: N141, N142: target `dual-type-2` integrated (package `integration/n142T2`: two sheets, target, new paper). Next: two paper audits of `paper/coefficient-problem-type-2` (points to attack in its STATUS.md; first of all Proposition 4.1 for infinite systems, which only the integrator has read); the second file of the blind reconstruction, and then the result "one coordinate at a time" for sheet N141 and the paper. Two statements of another constructor on FD-Q3 are in `targets/dual-type-2/remarks_other_line.md`, not audited.
```

## (f) Files; which paper, and why

Copy `problems/`, `paper/` and `targets/` over the folders of the same name. Not for the repository: `PROGRESS_integrator.md`, `DONE.txt`, `SHEET_READY.txt`, `problems_yaml_*.yaml`.

- `problems/N141-…/problem.tex`, `.pdf` (26 pages; base md5 of the tex file 20862f6ab678bb3c06fc45965cd65a69)
- `problems/N142-…/problem.tex`, `.pdf` (14 pages; base md5 a68442145a4313cacb50cd48a272e6bc)
- `paper/coefficient-problem-type-2/`: `main.tex`, `main.pdf` (10 pages), `STATUS.md`, `code/`
- `targets/dual-type-2/`: `constructor_A.md` (eleven dated notes), statements, `audit_hostile.md`, `blind_reconstruction_1.md`, `remarks_other_line.md`, `log.md`, `MAIN_READY.txt`, `code/`, `AUDIT.md`, `INTEGRATION.md`

New md5 of all files and all base md5: `DONE.txt`.

**A separate new paper**, because all papers on N141 and N142 are final and the result is one theorem with a short, complete proof.

## (g) Proposed dated notes in final papers (not carried out; no theorem changes)

1. `paper/coefficient-problem-martingales`, Section 1.3: the conjecture is also true if Z has type 2; for the norms of L^p, p >= 2, in the dual the order p^2 can be replaced by p^(1/2).
2. `paper/coefficient-problem-finite-subsystems`, Section 1.6 or the section on known cases: the question has a positive answer if the closed span of the functionals has type 2.

## (h) What was not done, and what only one reader has seen

1. **Proposition 4.1 of the paper for infinite systems** is by the integrator, and nobody else has read it. It is stronger than the checked statement: only the closed span Z of the functionals must have type 2, not all of X*. The texts (a) to (e) above therefore speak only of spaces X whose dual has type 2, which both checks cover. The sheets state the stronger form and say in the audit records what was checked.
2. Also seen by the integrator only: Corollary 2, Theorem 3(a) and Proposition 5 in the form for ellipsoids, Remarks 1.1 and 6.2, the constant 72.
3. The proofs in the paper are those of the blind reader. They were not the object of the hostile audit, which checked the constructor's proofs; the integrator read them line by line.
4. Literature: one short search by the hostile auditor. He recommends to ask a specialist for operator ideals before novelty is claimed.
5. The two statements in `remarks_other_line.md` are not audited. They are not on the sheets and not in the paper.
6. The result "one coordinate at a time" (Theorem 6 of the text) waits for the second blind file. The integrator has read its proof and found no error.

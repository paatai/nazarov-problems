Curated by Paata Ivanisvili

# INTEGRATION: package `integration/n142F3` (N142, and N141 where it is touched), 30 December 2026

Target `finite-subsystems-3`, Theorems A to G. Base: the working branch of the project at commit 0e44ba754. **Both problems stay OPEN, both labels stay `partial`, no count changes.**

## (a) `problems.yaml`

Complete new entries (checked with a yaml parser): `problems_yaml_N142.yaml`, `problems_yaml_N141.yaml`. `recorded` and `recorded_commit` are for the coordinator.

- N142, changed: `our_status`, `short_title`, `papers` (+ `coefficient-problem-finite-subsystems`), `target` (now `finite-subsystems-3`), `keywords` (+ unions of large systems, one-sided sections). `status_refs` unchanged.
- N141, changed: `our_status` (two sentences), `papers` (+ the new paper), `keywords` (+ twisted sums).

New `short_title` of N142:

> A finitely large system in a Banach space always splits into two large systems; finite subsystems decide Nazarov's coefficient problem up to a power of a logarithm, and without loss with two functions in place of one and in many classes; a positive answer would follow from each of two finite-dimensional statements; open in general

## (b) `catalog/openness/E1_uncertainty.md`

New last line of the block **P014-Q4** (N142):

```
- 2026-12-30 (05:33 PT; project result, `targets/finite-subsystems-3/AUDIT.md`): status word unchanged, STILL OPEN. For every Banach space: (1) a finitely large system is the union of two large systems, whose index sets do not depend on the target; (2) a positive answer would follow from each of two finite-dimensional statements that are formally weaker than the finite-dimensional question of P014-Q3 (union of two large systems with a bound independent of the dimension; stability of finite largeness under small perturbations); both are open; (3) one-sided sections of the closed coefficient body along a sequence of cuts are enough, so the answer is yes if the finite subsystems are solvable with every constant C > 1; (4) solvability of the finite subsystems for one right side is not enough. Hostile audit VALID (texts corrected), blind reconstruction PROVED at level 1; new as far as we can tell (one short search). Paper `paper/coefficient-problem-finite-subsystems` (draft).
```

New last line of the block **P014-Q3** (N141):

```
- 2026-12-30 (05:33 PT; project result, `targets/finite-subsystems-3/AUDIT.md`): status word unchanged, STILL OPEN. Bang's choice of signs works also with a map that is only almost linear and almost symmetric, and positive on two complementary sets of coordinates separately; so the finite-dimensional question has a positive answer for bodies that come from twisted sums of two Hilbert spaces with one scale of nonlinearity (real scalars). Hostile audit VALID, blind reconstruction PROVED at level 1. Open: many scales, and the question itself.
```

## (c) `catalog/recheck/LOG.md`, new line

```
- 2026-12-30, 05:33 PT: **N142, N141 (stay partial; literature: still open): finite subsystems and unions of two large systems**. No label and no count changed. Text F3 (Theorems A to G) with hostile audit (VALID WITH FIXES, texts only) and blind reconstruction (all PROVED, level 1), `targets/finite-subsystems-3/AUDIT.md`. Sheet N142: statements (FD-U), (FD-S), item (iv) stronger, new items (xvi) to (xviii), new list of what a counterexample must look like. Sheet N141: new item (xxiv). New paper `paper/coefficient-problem-finite-subsystems` (14 pages, draft, paper audits pending).
```

## (d) `PROGRESS.md`, new line

```
- 2026-12-30 05:33 PT — **N142 (stays partial), N141 (stays partial): finite subsystems and the whole system.** If all finite subsystems can be solved with one bound in a Banach space X, the indices can be divided into two sets, once and for all, such that the infinite system can be solved for each of the two sets. So the question is whether two such solutions can be replaced by one. It would be enough to prove one of two finite-dimensional statements, which are weaker than the finite-dimensional form of N141; both are open. The answer is yes if the constant for the finite subsystems is 1 or as close to 1 as one likes. One right side alone does not decide: there is a space in which all finite subsystems for one sequence can be solved with one bound, but not the whole system. For N141: bodies from twisted sums of two Hilbert spaces with one scale are no counterexamples. `targets/finite-subsystems-3/AUDIT.md`; paper `coefficient-problem-finite-subsystems` (draft).
```

## (e) `STATE.md`, new line

```
- 2026-12-30 05:33 PT: N142, N141: target `finite-subsystems-3` integrated (package `integration/n142F3`: two sheets, target, new paper). Next: two paper audits of `paper/coefficient-problem-finite-subsystems` (points to attack in its STATUS.md); dated notes in three final papers, see INTEGRATION.md (g). Next step in mathematics: (FD-U) or (FD-S), or twisted sums with many scales.
```

## (f) Files; which paper, and why

Copy `problems/`, `paper/` and `targets/` over the folders of the same name. Not for the repository: `PROGRESS_integrator.md`, `SHEET_READY.txt`, `DONE.txt`, `problems_yaml_*.yaml`.

- `problems/N142-…/problem.tex`, `.pdf` (14 pages; base md5 of the tex file 285e6dc32d14e12cb25a69ba32d1696a)
- `problems/N141-…/problem.tex`, `.pdf` (24 pages; base md5 e3dd281a23683c2d26a0deb0e13ff465)
- `paper/coefficient-problem-finite-subsystems/`: `main.tex`, `main.pdf` (14 pages), `STATUS.md`, `code/`
- `targets/finite-subsystems-3/`: `constructor_A.md` (eight dated notes), `blind_statements_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `log.md`, `MAIN_READY.txt`, `code_audit/`, `AUDIT.md`, `INTEGRATION.md`

New md5 of all files, and all base md5: `DONE.txt`.

**A new paper**, not a new version of an old one: the existing papers on the coefficient problem are final, and those on general spaces treat mainly N141. The new results are about N142, have one method, need about 14 pages and use only definitions from the older papers.

## (g) Proposed dated notes in final papers (not carried out; no theorem changes)

*Added on 31 December 2026: all three notes were carried out on 30 December 2026, 06:21 PT (commit f804dd44f).*

1. `paper/large-spaces` (md5 0a53a1ed89705ba7784e039bd3d14de2), after the proof of Theorem 5.3, where it says "We do not know whether it suffices to assume that the sections of 𝒦 by the initial intervals {1,…,q} are uniformly large": add `(Note added on 30 December 2026: it suffices, even for infinitely many $q$ only; see the companion preprint "Finite subsystems and large Banach spaces in the coefficient problem", Theorem 4(a).)` Corollary 5.4 then holds with the projections for infinitely many q.
2. `paper/coefficient-problem-reduction` (md5 966c8229b2be512d222864a747692dc4), Section 1.6: add that for the second question two formally weaker finite-dimensional statements are enough (Theorems 2 and 3 of the new paper).
3. `paper/coefficient-problem-banach` (md5 3e6e5e26a1d84cc8346894cb712eda07), Remark 8.2: add that two index sets A and B which do not depend on the numbers a_j are enough, with one element for each of them; then both norms can be of the size C|a|, while Proposition 8.1 gives ‖F′‖ ≤ ε (Theorem 1(a) of the new paper).

## (h) What was not done, and what only one reader has seen

1. **The proofs printed in the paper for Theorems 1 to 4, 6 and 7, Corollary 5 and Lemma 6.1 were not audited by a hostile auditor.** They are those of the blind reconstruction, because they are shorter; only the integrator has read them line by line. The hostile audit was about the constructor's proofs of the same statements (`constructor_A.md`). So the first paper audit should check these proofs in full. Theorem 8 and Corollary 9 have the constructor's proof, which was audited.
2. Seen by the integrator only: Theorem 7 for every non-summable sequence (both checks were for one sequence; the proof is the same), Remarks 8.1 and 8.2, the case C = 1 in Section 10 (1), the wording of Sections 1 and 10, the program `check_constants.py`. The yaml, openness and log texts above use only the checked form of Theorem 7.
3. Two remarks of the text F3 were not checked by the auditor (the numerical remark in its Section 9, item 4, and the remark on Kalton–Peck spaces). Neither the sheets nor the paper use them as statements.
4. Literature: one short search by the hostile auditor. The integrator compared bibliographic data with Crossref, but made no search. Two references were not opened, see `STATUS.md`.
5. The notes in (g) are proposals; the older papers were not changed. (Later they were carried out, see (g).)
6. A correction to the older sheet N142: its item (iv) had the constants 8M and 16M₁C. The final paper `large-spaces` already had every M′ > M and 2M₁C. The new item (iv) gives every M′ > M and every M′ > M₁C, under weaker hypotheses.

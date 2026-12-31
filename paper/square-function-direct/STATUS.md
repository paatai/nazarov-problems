Curated by Paata Ivanisvili

# STATUS: paper/square-function-direct

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**2026-12-30, 00:56 PT: a dated note at the end of Section 8 ("The case s > 1"); the paper stays FINAL.** N058 was labelled “solved in the sense of the source” from 29 to 31 December 2026; since 31 December, 05:33 PT, it is partial again (`targets/riesz-implications-2/AUDIT.md`, last line; paper `paper/square-function-sio-averages`): for non-integer s > 15 with d−s > 15, d ≥ 63, the proof goes through a quantity that is comparable to the Wolff energy. The note in the paper points to the proof for all pairs, which is by compactness; it is correct as it stands. No theorem, proof or number changed. 15 pages. `main.tex` md5 before: `9f276f10134c521d265dbf98b37691e7`, `main.pdf`: `8bb779497ba77f0421618e6dd282030c`; the new values are in the table below. Exact text: `REVISIONS.md`. The note was not read by the paper auditors.

- **Title:** From a square function to singular integrals: a direct proof for kernels of dimension at most one. **Pages:** 15, 28 references, `amsart`. **Date:** 22 December 2026, 05:53 PT.
- **Problem:** N058 (question of Jaye, Nazarov and Tolsa, 2018, arXiv:1612.04754, p. 6), partial: answered for 0 < s ≤ 1.
- **Target:** `targets/square-function-sio-direct/` (part 1; see `AUDIT.md` there).
- **Paper audits:** `AUDIT_paper_1.md` a22cc1655ac900cdd5d9690ab8b8fcec (final version of 05:53 PT; 0 fatal, 0 major, 10 minor; its Section 8: ACCEPT for the merged version); `AUDIT_paper_2.md` 6e75598899181f5510ed6c9cbf39487f (0 fatal, 0 major, 8 minor). Both read draft 1 (14 pages, `main.tex` md5 c1622ab8d073ffb257bb3296e0a6b90c) line by line, independently. Both found no gap and no error.
- **Changes against draft 1:** `REVISIONS.md`.

## Files

| File | md5 |
|---|---|
| `main.tex` (770 lines) | 8769482bb2deb591159ae1dd8000bbb0 |
| `main.pdf` (15 pages) | 9bb23080c483b43136be78f4e49549b4 |
| `code_audit1/fixes.diff` | 6d47cabe84d2c476de4464674661484d |
| `code_audit2/fixes.diff` | 6edab659b5dc04904419ee858c8ecc29 |
| source: `constructor_A.md` | 2a324db27e595aea3e5e5bb5518179c6 |
| source: `audit_hostile_A.md` | 2a44c26cbf3bb28371443baea74c8c32 |
| source: `blind_reconstruction_A.md` | 9e851169d26e81d038c8041572481c2f |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no warnings, no undefined references, no overfull or underfull boxes. No proof uses a computation. No git command that writes was run.

## Applied fixes

All 18 points of the two audits. Title, one sentence of the abstract, exact statement of the theorem and of the question of the source, credits with four new references, neutral text on s > 1, and three small additions in the proofs (the adjoint operator in 2.3, b > 1 in Lemma 2.3, a reason in the proof of Proposition 6.1). No theorem, constant or number of a statement changed.

## Deviations from the audits

1. Where both audits repair the same place, one text is used; `REVISIONS.md` says which one. For regular measures (1-M5, 2-m6) the two texts are joined in a new paragraph of Section 1.4.
2. Not applied, because they are optional and were not part of the order: `code_audit1/optional_1.diff` (remark on smooth densities; checked during the merge, correct) and `code_audit2/optional.diff` (Theorem 1.2 with a norm bound; one reader only).

## Statements and checks

| Statement | Checks |
|---|---|
| Theorem 1.1 (0 < s ≤ 1: growth, testing on cubes, all odd kernels), Theorem 1.2 (s = 1: the Riesz transform alone), Theorem 1.3 (the inequalities) | hostile audit and blind reconstruction (level 1) of the target; both paper audits |
| Lemma 2.2 (growth, 0 < s < d, also for the Riesz kernel) | blind reconstruction (square function, every s > 0); both paper audits |
| 2.3: reduction to finite measures, hypotheses of the T1 theorem | both paper audits; compared with [Tol01, Theorem 1.3] and [Tol05, Theorem 4] |
| Proposition 4.3, lower bound (simplified against the source) | both paper audits |
| Lemma 5.3 (b), decomposition (new in the paper) | both paper audits; numerically |
| Proposition 6.1 (new proof in the paper: product rule on the line, interpolation between collinear triangles) | both paper audits; numerically |
| Proposition 6.2 (Step 2 and the case m ≤ 3 changed against the source) | both paper audits; numerically |
| (1.3) for s < 1 (known, [MPV05]) | proof in the text, both paper audits |
| all other steps | hostile audit of the target, both paper audits |

The paper goes beyond the sheet N058 at two points only: φ may be any bounded Borel function with bounded support and φ ≥ 1 on [0,1), and Lemma 2.2 is stated for 0 < s < d.

## Which proofs are printed

The first proof (constructor), with the changes named in the table; Lemma 2.2 is from the blind reconstruction. Not in the paper: the second proof (reconstruction), the remark on homogeneous kernels, everything on s > 1 (`constructor_A2.md`, `constructor_A3.md`, `constructor_A4.md`). When a part for s > 1 is recorded, a reference can be added in Section 8; the present text stays true in any case.

## Sources

Statements quoted from [JNT18], [AT15], [MPV05], [JN19], [GS19], [CPT16], [MV09a], [MV09b], [CMT20], [Tol01], [Tol04], [Tol05], [Tol17], [CGLT16], [JNRT20], [DT26] were compared with the sources by at least one auditor. [Dav91], [DS91], [MMV96] are cited as in [JNT18] and [Tol04]; these three and [CMPT12], [Far99] (opened by the writer of draft 1), [MP95], [Mel95], [MeV95], [NTV97], [NTV03], [Pra04], [SW71] were not opened by the auditors. Bibliographic data of all 28 entries: compared with public databases.

## Notes

- The merge was done by the second paper auditor.
- Searches of 22 December 2026 (both audits): no other direct proof, and no reference for Theorem 1.2 for general measures and d ≥ 3.

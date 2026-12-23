Curated by Paata Ivanisvili

# STATUS — paper/local-tb-unbuffered

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

22 December 2026, 04:45 PT.

**Note, 22 December 2026, 05:37 PT.** The independent reconstruction of the negative part is finished and positive (`targets/local-tb-unbuffered/blind_reconstruction_B.md`, `blind_reconstruction_C.md`; summary in `AUDIT.md` there). Problem N049 is recorded as solved. The last column of the table of checks and the paragraph after it are updated. `main.tex` and `main.pdf` say nothing about the checks and are unchanged.

**Note, 22 December 2026, 06:18 PT.** The final version of report C (`targets/local-tb-unbuffered/blind_reconstruction_C.md`, md5 edaf373caa6a019765c1ce4b09cb19d4, 06:07 PT) contains, in Section 11, an independent proof of both parts of Theorem 1 in the whole range (1.5), and for all exponents if d <= 2, given the theorem of Hytönen and Nazarov for maximal truncations. It was compared with the proof of Theorem 1(b) in the paper and with the one in `constructor_A2.md`; all three are correct (`AUDIT.md` there). So the entry "for 1/p + 1/q <= 1 only" in the table of checks is outdated and is replaced. `main.tex` and `main.pdf` are unchanged: Theorem 1(b) is printed in the whole range, without any remark on the checks. Test functions on all cubes: see the paragraph after the table.

- Title: "The local Tb theorem without buffer: the sharp range of exponents". 27 pages, `amsart`, 2 figures, 3 tables, 12 references.
- Target: `targets/local-tb-unbuffered` (problem N049, question of Hytönen and Nazarov: arXiv:1206.0907, version 1, Remark 2.10, p. 3; version 2, Remark 2.11, p. 4).

| File | md5 |
|---|---|
| `main.tex` (1293 lines) | d4b8d7fb00d88f927ebb1017b9476d89 |
| `main.pdf` (27 pages) | 299f5bea5695e1d4393ea3c67717e97b |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 6, optional 3) | 874a90ad9a7cc27c64b4f98a1d579c77 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 5) | 497b503e3973de69a031c40314a84bfa |
| `SECOND_CHECK_optional.md` | 9fec96f460f1bb721a35102ce5ee4414 |

Both audits read draft 1 (`main.tex` a12033bbc04bead1b050fea041228a8f, 26 pages). All changes: `REVISIONS.md`.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Applied fixes

- Audit 1: issues 1-6. Audit 2: issues 1-5. (Issues 2 and 3 of audit 1 are issues 2 and 1 of audit 2; the wording of audit 2 is used.)
- Optional additions of audit 1: O1, O2, O3, after a complete second check (`SECOND_CHECK_optional.md`).
- Section 1.5 is now called "What we do not treat".

**Deviations from the audits.** None in the content. The wording of O3 is more precise than proposed: the paper says that C depends also on u, and u >= max{p',q'} is fixed before all other parameters.

## Results and state of the checks

| Statement in the paper | Hostile audit | Paper audits 1, 2 (line by line) | Independent reconstruction |
|---|---|---|---|
| Theorem 1(a): no buffer needed for d <= 2, and for d >= 3 if 1/p + 1/q <= d/(d-1) | A: VALID | correct, correct | A (level 1): VALID, own proof; this proof is used in the paper. C (Section 11): own proof |
| Theorem 1(b): the same for truncations, uniformly | A: VALID | correct, correct | C (Section 11): VALID, own proof in the whole range. B: own proof for 1/p + 1/q <= 1 |
| Theorem 2, dyadic cubes, p, q < 2 (Sections 3-6) | B: VALID | correct, correct | B and C (level 2): VALID, own proofs |
| Theorem 2, dyadic cubes, all p, q (Section 7) | B: VALID | correct, correct | C (level 2): VALID, own proof |
| Theorem 2, all cubes, p, q < 2 (Section 8) | B: VALID WITH FIXES (included) | correct, correct | C (Section 10): VALID, by a different construction |
| Corollary 3 (complete answer) | B: VALID | correct, correct | follows from Theorems 1 and 2 |
| Corollary 4 (one operator) | proof in audit B, Section 7, item 3 | correct, correct | B, Proposition 3: own proof for dyadic cubes, given Theorem 2 |
| Theorem 5 ((s,s)-systems, s < 2) | B: checked as a by-product | correct, correct | B, Corollary in Section 2: VALID, own proof, all cubes |
| The sentences O1 and O3 (all (s,s)-systems are buffered; stronger testing conditions on Q) | - | proposed by audit 1, checked by the merger | - |

Reader C also gives a proof of Theorem 2 with test functions on all cubes for all p, q (his Theorem C, Section 10). For p, q < 2 this is the second part of Theorem 2, which is printed and has all checks. For max(p,q) >= 2 it is case (iii) of Section 1.5 ("What we do not treat"), so it is stronger than the paper. This part has been read once, by the author of the hostile audits, without finding an error; it needs a second check before it is used. (Second reading, VALID, no correction: `catalog/recheck/status_audit_3.md`, N049, 06:26 PT. There is still no independent reconstruction. Added 21:50 PT.) If it is confirmed, it can be added in a later version; no statement of the present version changes.

## Sources (md5)

- `constructor_A.md` cdf8877ea580b37123f5d97253779aa7, `constructor_A2.md` 007022e6a748b0c914a58fe91845d3ba (truncations; literature)
- `blind_reconstruction_A.md` 4b6edbdc6081495ea58dc784b9ca9d44 (proof of Theorem 1(a); Sections 4-6: the counterexample)
- `audit_hostile_A.md` 03d97d99536834e0e3c827c2f67aed86, `audit_hostile_B.md` 46bde2dcb3656f3f00f129a3f5e641d9

**Fixes of audit B (its Section 9).** 1 (o(1) uniform in Q): Section 8.4, "Verification". 2 (lower faces): after (8.5). 3 (parents; arcs one after another): Lemma 5.2. 4 (every alpha): after Theorem 2. 5 (truncations, example Q_0): Section 9.2. 6 (limits of the result): Section 1.5.

## Differences between the paper and the reports

1. One family of exponents kappa < (d-1)/p, kappa' < (d-1)/q, kappa + kappa' > d for all balls of a chain; the report uses different exponents for the balls in a cell and on the curve. The hypothesis on p, q enters only there.
2. Ordinary links are given by an explicit formula with two terms, (5.11). In the exit links the third function is the test function itself, cut at the exit; so Lemma 7.3 differs from Lemma 5.3 only by the new balls.
3. Lemma 5.2: the crossing point with the boundary of R_j is chosen outside the closure of R_(j-1); this is not said in the report and is needed. Both paper audits confirm the step.
4. Section 8: explicit arcs with directions omega_I orthogonal to the diagonal, with a proof that they are disjoint. Both paper audits confirm it.
5. The test functions of S on all cubes are separated from the rest (Lemma 8.1); this gives Theorem 5 for all cubes.
6. Names: S, Z for T_0, T_1; cells I for the cubes P of the report; mu for pi; "reset visits" for "one-sided visits".
7. Example, figure and tables for the random walk are new; so is the remark on the qualitative L^2 bound in Section 2.

Not in the paper: the second proof of Theorem 1 (Cotlar inequality without buffer) and Proposition 4 of `constructor_A2.md`.

Numerical tests (evidence only; no statement depends on them): `code_audit1/`.

## Corrections for other files

Problem sheet N049, "A withdrawn claim": "withdrawn by the authors" should be "withdrawn" (the archive record names the first author); the second direct proof for 1/p + 1/q <= 1 (Lacey and Vähäkangas, Proc. Edinb. Math. Soc. (2) 59 (2016), 193-222) was missing there. Both are corrected on the sheet together with the link to this paper.

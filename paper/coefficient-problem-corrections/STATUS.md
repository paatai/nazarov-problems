Curated by Paata Ivanisvili

# STATUS: "The method of successive corrections in the coefficient problem", version 1.1

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.1, 30 December 2026, 04:15 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 10, `amsart`, 10 references |
| md5 | `main.tex` dc3ecd117910ef1ee2612185c4377e5c (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Audits | `AUDIT_paper_1.md` (md5 26dfdd6734cac1711808f7d1832a3ae5, programs in `code_audit1/`), `AUDIT_paper_2.md` (md5 ba7622783eac658b13d181a0ed2c0d3c, programs in `code_audit2/`); both read version 1.0, md5 f1b4f29cc23fbd0a0829a866453f55f4 |
| Sources | `targets/duality-coefficient-problem-9/`: constructor_A.md (md5 42115041ffc12b02d50d15c92ea325c5), blind_reconstruction_A.md, audit_hostile_A.md; `targets/duality-coefficient-problem-8/audit_hostile_E.md` (Theorem E⁺), `second_reading_E_2.md` (joint form) |

## Who read what

Both auditors derived every proof again, with all constants, and found no gap. This holds also for Theorem 3 (Section 4), which only the integrator had read before.

| Statement | In the target | Proof taken from |
|---|---|---|
| Theorem 1(a), Corollary 2 | Theorem A | blind reconstruction, 2.5 (exponent 30ε in place of 550ε; one potential, a strategy in the game) |
| Theorem 1(b) | Theorem B | blind reconstruction, 2.4 (same exponent η²/24) |
| Theorem 3 | Theorem E⁺ of the audit for target 8, joint form of the second reader | joined by the integrator; exponents 33ε and 66ε in place of 170ε and 340ε; no blind reconstruction |
| Theorem 4 | Theorem C | blind reconstruction, 2.2 (k ≤ log*(m)+1) |
| Proposition 5 | Proposition 5 | blind reconstruction, 2.3 |
| Proposition 6 | Proposition 7 | both texts; hypothesis of (b) corrected in version 1.1 |

Proposition 6 of the target (linear noise) is not in the paper.

## Changes from version 1.0 to 1.1 (old and new texts: `REVISIONS.md`)

A1 = audit 1, A2 = audit 2. No number of a theorem, lemma or equation has changed. The merger was auditor 1.

| No. | Source | Place |
|---|---|---|
| F1 | A1 item 1 | abstract |
| F2 | A1 item 2, A2 issue 3 | abstract |
| F3 | A1 item 3, A2 issue 3 | abstract |
| F4 | A2 issue 4 | abstract |
| F5 | A2 issue 5 | Section 1.1, definition of L(V) |
| F5b | A2 issue 5 | Section 1.1, definition of L(V) |
| F6 | A1 item 4, A2 issue 2(1); optional: A2 no. 1 | Section 1.2, after Corollary 2 |
| F6b | A2 issue 2(1), A1 item 4; optional: A1 O3 | Section 1.2, end |
| F7 | A1 item 5, A2 issue 1 | Proposition 6(b) |
| F7b | A1 item 5b (A2 issue 1(2) has a shorter text) | after Proposition 6 |
| F7c | A1 item 5c, A2 issue 1(3) | Section 7, proof of (b) |
| F8 | A2 issue 2(2) | Section 1.5 |
| F9 | A1 item 6 | Section 1.5 |
| O1 | optional: A1 O1 | Theorem 1(b) |
| O1b | optional: A1 O1b | Section 3, first lines |
| O2 | optional: A1 O2 | after Theorem 3 |
| O3 | optional: A2 no. 2 | end of Section 4 |
| O4 | optional: A2 no. 3 | after Theorem 4 |
| O5 | optional: A2 no. 5 | Section 3.4(a) |
| O6 | optional: A2 no. 6 | Section 1.5, credits |
| O6b | optional: A2 no. 6 | references |

Two hypotheses have changed, both in the direction of a stronger statement: Proposition 6(b) (infinitely many n in place of all n) and Theorem 1(b) (one opponent for all strategies, real or complex scalars). Nothing else in the theorems has changed.

**Not applied:** A2, optional no. 4 (Theorem 1(b) for multiples su with |s| ≤ 1): only a heuristic argument, no proof. The paper says that this case is not covered. **Different texts for one place:** in F6 and F6b the longer text of A2 was taken, in F7b the text of A1.

`code/test_fine_step.py` is a random test of (2.1) and (2.2), no violation; it is evidence only, as are the programs of the audits.

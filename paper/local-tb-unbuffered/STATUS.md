Curated by Paata Ivanisvili

# STATUS — paper/local-tb-unbuffered

**Status: draft 1, before the paper audits.** (22 December 2026, 03:26 PT)

**The negative part (Sections 3–9: Theorems 2 and 5, Corollaries 3 and 4) waits for the independent reconstruction.** It has passed one check only (hostile audit B). Do not record or publish it before the second check is positive. Section 2 (Theorem 1) does not depend on it.

- Title: "The local Tb theorem without buffer: the sharp range of exponents". 26 pages, `amsart`, 2 figures, 3 tables.
- Target: `targets/local-tb-unbuffered` (problem N049, question of Hytönen and Nazarov: arXiv:1206.0907, version 1, Remark 2.10, p. 3; version 2, Remark 2.11, p. 4).

| File | md5 |
|---|---|
| `main.tex` (1292 lines) | a12033bbc04bead1b050fea041228a8f |
| `main.pdf` (26 pages) | 30b9fdfaf08a540a7287c4514b750abc |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Results and state of the checks

| Statement in the paper | Hostile audit | Independent reconstruction |
|---|---|---|
| Theorem 1(a): no buffer needed for d <= 2, and for d >= 3 if 1/p + 1/q <= d/(d-1) | A: VALID | A (level 1): VALID, own proof; this proof is used in the paper |
| Theorem 1(b): the same for truncations, uniformly | A: VALID | **not covered**; reader B proved only the case 1/p + 1/q <= 1. Complete proof in Section 2.3 |
| Theorem 2, dyadic cubes, p, q < 2 (Sections 3–6) | B: VALID | **pending** |
| Theorem 2, dyadic cubes, all p, q (Section 7) | B: VALID | **pending** |
| Theorem 2, all cubes, p, q < 2 (Section 8) | B: VALID WITH FIXES (fixes included) | **pending** |
| Corollary 3 (complete answer) | B: VALID | **pending** (follows from Theorems 1 and 2) |
| Corollary 4 (one operator; "question E") | proof in audit B, Section 7, item 3 | reader B, Proposition 3: proved for dyadic cubes, conditional on Theorem 2. The case of all cubes: audit B only |
| Theorem 5 ((s,s)-systems, s < 2; "question F") | B: checked as a by-product | **pending** (it is the first step of Theorem 2) |

If the reconstruction finds an error that cannot be repaired: remove Sections 3–9, Theorems 2 and 5, Corollaries 3 and 4 and the corresponding parts of the introduction. Theorem 1 alone is a short paper of about 6 pages.

## Sources (md5)
- `constructor_A.md` cdf8877ea580b37123f5d97253779aa7, `constructor_A2.md` 007022e6a748b0c914a58fe91845d3ba (truncations; literature)
- `blind_reconstruction_A.md` 4b6edbdc6081495ea58dc784b9ca9d44 (proof of Theorem 1(a); Sections 4–6: the counterexample)
- `audit_hostile_A.md` 03d97d99536834e0e3c827c2f67aed86, `audit_hostile_B.md` 46bde2dcb3656f3f00f129a3f5e641d9

**Fixes of audit B (its Section 9).** 1 (o(1) uniform in Q): Section 8.4, "Verification". 2 (lower faces): after (8.5). 3 (parents; arcs one after another): Lemma 5.2. 4 (every alpha): after Theorem 2. 5 (truncations, example Q_0): Section 9.2. 6 (limits of the result): Section 1.5.

## Deviations from the reports
1. One family of exponents kappa < (d-1)/p, kappa' < (d-1)/q, kappa + kappa' > d for all balls of a chain; the report uses different exponents for the balls in a cell and on the curve. The hypothesis on p, q enters only there.
2. Ordinary links are given by an explicit formula with two terms, (5.11). In the exit links the third function is the test function itself, cut at the exit; so Lemma 7.3 differs from Lemma 5.3 only by the new balls.
3. Lemma 5.2: the crossing point with the boundary of R_j is chosen outside the closure of R_(j-1); this is not said in the report and is needed.
4. Section 8: explicit arcs with directions omega_I orthogonal to the diagonal, with a proof that they are disjoint.
5. The test functions of S on all cubes are separated from the rest (Lemma 8.1); this gives Theorem 5 for all cubes.
6. Names: S, Z for T_0, T_1; cells I for the cubes P of the report; mu for pi; "reset visits" for "one-sided visits".
7. Example, figure and tables for the random walk are new; so is the remark on the qualitative L^2 bound in Section 2.

Not in the paper: the second proof of Theorem 1 (Cotlar inequality without buffer) and Proposition 4 of `constructor_A2.md`.

Own checks of the formulas as they are printed (evidence only, scripts not kept in the repository): Table 2 against exact enumeration of Table 1; the exit, exchange, zone and connecting kernels in a finite model. No statement depends on them.

## What a referee should check first
1. Lemma 3.1, in particular Step 3 (start in the middle of a visit) and the independence of N.
2. Lemma 4.1(b), (c) and Lemma 4.2: the start values A_0(P) for cubes Q between two scales.
3. The compatibility conditions in Lemmas 5.3 and 7.3, and the exit indices of nested cubes (Lemma 5.2, (5.6)).
4. Table 3: nothing depends on a later choice; all constants C are independent of N.
5. Lemma 7.1: the powers of mu in one period, and (7.4).
6. Section 8.3 (signs of the three kinds of terms) and Lemma 8.3 (irregular cells).
7. Theorem 1(b): the use of Theorem 2.13 of Hytönen and Nazarov.

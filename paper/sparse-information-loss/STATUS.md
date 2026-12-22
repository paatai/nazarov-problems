Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss

**Status: draft 1, before the paper audits** (22 December 2026, 03:21 PT).

- Title: *On the information lost when Calderón–Zygmund operators are replaced by sparse operators*. Problem N028.
- 22 pages, 35 references. Target: `targets/sparse-information-loss/` (see `AUDIT.md` there).

| file | md5 |
|---|---|
| `main.tex` | 62fd607aba36de1232a82e97d5b93fe9 |
| `main.pdf` | c380526622e92ec11476529051c4000d |

Build: pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: 0 errors, 0 warnings, no undefined references, no overfull boxes; auxiliary files removed. `code/`: numerical checks in dimension 1 (evidence only, not mentioned in the paper).

## Sources (read only)

| file | md5 |
|---|---|
| `constructor_A.md` (C) | ea8ec15795b608a01266e93ad3c1cf7a |
| `audit_hostile_A.md` (H) | 88b5f78341da7899306b22d02a92228d |
| `blind_reconstruction_A.md` (B) | afa05aa723c9f2a4c6a915b650ac0e54 |
| `second_check_supplements.md` (S) | 4096ec9cf6d1788cc2284ec77d77eb84 |
| `second_check_section5.md` | 415fdaca2453703988c2903e8d562a05 |

The writer is also the hostile auditor, the recorder of N028, the author of Supplements A and B in H, and the checker of Theorem S. So the writing is not an independent check.

## Map: statements, sources, checks

| paper | source | checks of the statement |
|---|---|---|
| Theorem 1, Proposition 1.1, Remark 3.3 | C Theorem 1, Proposition 1; B 3.4 | hostile audit and blind reconstruction |
| Theorem 2, Proposition 1.2 | C Theorems 2, 3, Proposition 4 | both |
| Theorem 3 (a), (b) | C Theorem 4 | both |
| Theorem 3 (c) | H, Supplement A | one proof, one independent line-by-line check |
| Theorem 4 (a) for martingale transforms, (b) | C Theorem 5 | both |
| **Theorem 4 (a) for the class 𝒦₀, Theorem 5** | C Theorem 5 (a), Theorem 6 | **hostile audit only; the statements were not in the file of the blind reconstruction** |
| Theorem 6 | S, Section 5 (Theorem S), with (B1)–(B3) of H, Section 5 | one proof, one independent line-by-line check |

## Deviations from the reports (new combinations, to be checked first)

1. **One construction and one estimate for all examples** (Sections 4, 5). The cells have the side 2^{−r}·(distance to the centre), as in Supplement A, but around the centre of the cube, as in B. The proof of Proposition 5.1 is that of B, 5.2, with these changes: the convolution with θ is replaced by an operator that is bounded by Schur's test (Lemma 5.2; suggested in S, Section 2, "A second derivation"); there are no cells near F(R) (Lemma 5.3); no Hardy type inequality is needed (Lemma 5.4); the sum of the averages is estimated by Kε = 1 instead of Carleson embedding.
2. **Theorem 2 (c)** has a new short proof: T_𝒮 = T₀ + Π_b + Π_b^* and part (a).
3. **Theorem 4 (b):** the weight is slightly different (no halves of F(R)); the bound of the A₂ constant is written for the new cells.
4. **Theorem 4 (a):** sorting lemma (Lemma 7.1) with the principal cubes as hypothesis; it is applied to both classes.
5. **Theorem 6:** the estimates (B1)–(B3) and Lemma S2 are merged into Proposition 9.2, with one proof for γ and ρ in each case.
6. In Theorem 3 (b), (c) the family satisfies (i) with r + 3 (sheet: r + 2) and in Proposition 1.2 the constant is c_n (sheet: 1/12), because of the new cells.
7. Not in the paper: Theorem 1′ of C (measures in place of weights).

## What a referee should check first

- Lemma 5.2, in particular (5.2) and (5.3); Step 3 in the proof of Proposition 5.1 and (5.7).
- Section 8 (Lemmas 8.1, 8.2), because of the bold line in the map above.
- Proposition 9.2: the claim on the sums of h_Q, (9.7), and the use of Lemma 9.1 with the integral over I only.
- Section 1.4: credits. N. Fujii's paper was not accessible; it is quoted through Tsutsui, Remark 2.3.

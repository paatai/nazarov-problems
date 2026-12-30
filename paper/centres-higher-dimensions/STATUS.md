Curated by Paata Ivanisvili

# STATUS: paper/centres-higher-dimensions

**Status: DRAFT, paper audit pending**

"Sharp bounds for the distances between centres of a convex body in higher dimensions". Version 0.1, 30 December 2026, 03:39 PT. Problem N121, dimensions d ≥ 3.

| | |
|---|---|
| Pages | 72 |
| `main.tex` | md5 `ca0748e54733ba67020b91bb4e8008cb` |
| `main.pdf` | md5 `5d2311ca665e4bdf78064ed3596f60cf` |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes above 5 pt |

## Sources

| Section | Source (md5) | Audit | Blind reconstruction |
|---|---|---|---|
| 3 (Theorem 1, d ≥ 5) | `targets/centres-all-dimensions/constructor_A.md`, Section 1 (110c46b3469b8ddb76b5571d6a56e3fc) | VALID | PROVED (d ≥ 6 without a computer, d = 5 with a covering in two parameters) |
| 4 (Theorem 1, d = 4) | the same, Section 2 | VALID, with an independent program | PROVED (covering in two parameters) |
| 5 (Theorem 1, d = 3) | `targets/centres-table-complete/HIGHER_1.md`, version 3, Part A (ece8fbcb26feeb6bd1ee303f00ad5d7a) | VALID, with an independent program | PROVED (level 1, final 30 December, 03:21 PT; another method; the last step is a covering in three parameters with interval arithmetic, `targets/centres-table-complete/code_higher_blind/s1_cover.cpp`; the integrator ran it again completely: 14389 boxes, no failure) |
| 6 (Theorem 3) | `targets/centres-table-complete/HIGHER_2.md`, Sections 1, 2 (e144cb0bacad8f89b16e67189dcc2f27) | VALID | PROVED |
| 7 (Theorem 2) | the same, Sections 3 to 12 | VALID | PROVED |
| 8 (Theorems 4 and 5) | `constructor_A.md`, Section 3; Section 8.3 and the proof of Theorem 5(b) follow `targets/centres-table-complete/higher_blind_reconstruction.md`, Section 5, which is shorter | VALID (Part 3); the inequality in one variable was proved again in two ways | PROVED twice, by two readers (`targets/centres-all-dimensions/thm34_blind_reconstruction.md`, and (b) also in `targets/centres-table-complete/higher_blind_reconstruction.md`, Section 5); in both proofs only explicit numbers are compared |
| 9 (Theorem 6) | `constructor_A.md`, Section 4, with two better constants from the audit and from the blind reconstruction | VALID (Part 5); (d) with a small fix (an error term), the constant in (b) for R improved by the auditor | PROVED (`targets/centres-all-dimensions/thm34_blind_reconstruction.md`); the constant 0.91 in (b) improved to a number less than 1/√2 |

## What differs from the sources

- *Section 3 (d ≥ 5).* Some last digits are corrected (ϱ̄ ≤ 0.640718, slope 0.565885, limit 0.288146 of Case 2); every printed inequality was checked again. The remarks of the audit are carried out (signs of κ′ and c_*, credit of Lemma 3.1).
- *Section 4 (d = 4).* The part of the computer is stated as Proposition 4.2; closed forms of the constants.
- *Section 5 (d = 3).* Only the notation is changed; the list of renamings and small changes is in `notes/section_5.md`. In Statement (C) the condition (E2) has a tolerance of 10⁻⁹, because the program tests it in ordinary arithmetic; the exclusion of these boxes in the text has much more room.
- *Sections 6 and 7.* Notation (lists in `notes/section_6.md`, `notes/section_7.md`); credits of Linhart 1977 and Böröczky and Hug 2020 (audit 3, issue 5). In Section 7 the statement that is taken from the fourth program (Lemma 7.13) is formulated as the program proves it; the source had a slightly different sentence at this place (`notes/section_7.md`, 3 a–c). No number changes.
- *Section 8.* Theorem 4 (Steiner point against any point) is a theorem of its own; it confirms Conjecture 4.23 in S. Durocher's thesis (the integrator read Theorem 4.22, Conjecture 4.23 and the open question in the last chapter in the full text). The proof of Theorem 5(b) is the shorter one of `targets/centres-table-complete/higher_blind_reconstruction.md`, Section 5: a lemma on bodies between two hyperplanes and a comparison of explicit numbers.
- *Section 9.* The remarks of the audit are carried out: the error term of the area of ∂K_ε, an explicit bound for the centroids, the better constant for s, o and R (Theorem 6(a), found in the audit), the mean width in Theorem 6(b). The inequality R²+|s−o|² < (w̄/(2γ_d))² in Theorem 6(a) is due to the blind reader; it replaces the constant 0.91 of the source and its proof. The first inequality of Theorem 6(b) and the case s, g of Theorem 6(c) are credited to the earlier paper on five centres.

## Points for the auditor

1. *Section 3.2:* Chebyshev's inequality, the signs of κ′ and c_*, Lemma 3.1 for random directions. *Section 3.3:* (3.7) for oblique bodies.
2. *Section 4:* the bounds on a box against the two programs; the cover of all pairs (ϱ, σ); the uniform bound (4.8).
3. *Section 5:* the lemmas on the function q, the table for the supremum 𝖤⁺, the conditions that the program checks, the cover of the range of (m, a, T, z), and the range m ≤ 10⁻⁵ by hand.
4. *Section 6:* the lower bound for J (Lemma on J(χ) ≥ 1+0.17 sin²χ), the numbers for d = 12 and d ≥ 13.
5. *Section 7:* the formulation of Lemma 7.13 against `partA_ends.cpp`; the choice of γ_L, γ_R before the ends are estimated.
6. *Section 8:* monotonicity in τ in Lemma 8.1; both cases C ≥ S and C < S in Lemma 8.3; Steinhagen's constants; the direction of the rounding in Table 3.
7. *Section 9:* the two-line proof of the inequality for R²+|s−o|² (new in this form); the limits k → ∞, ε → 0, m → ∞ in 9.2 (v) are taken in this order.
8. Quotations: Durocher (thesis), Steinhagen, Linhart, Böröczky–Hug (Theorem 1.4), Schneider's book (sections), the theorem numbers in the companion papers.

## Runs of the programs for this draft

All programs in `code/` were run on 30 December 2026 on the computer of the integrator (one processor), with these results: `thm1_numbers.py` (all True); `thm2_region1.cpp` 102822 boxes and `thm2_region2.cpp` 2190796 boxes, no box left; `theorem2_own.cpp` 122511 and 2232116 boxes, no failure; `partA_radius.py`, `partA_small.py`, `partA_main.cpp` (5091 boxes), `partA_ends.cpp` (218082 boxes): proved; `own_h2_BC.cpp` 4832 and 263574 boxes: proved; `cert_N121_d3_sb_iv.cpp` 743945 boxes in 17 parts, no box open, the same numbers as in the output file of the author; `cert_N121_d3_sb_iv_log.cpp` 729232 boxes, no box open, and `check_N121_d3_sb_boxes.cpp`: Statement (C) confirmed; `d3_constants.py` 34 inequalities; `thm5_values.py`: verified.

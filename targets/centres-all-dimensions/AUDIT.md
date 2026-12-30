Curated by Paata Ivanisvili

# AUDIT: target `centres-all-dimensions` (problem N121, dimensions d ≥ 3; 30 December 2026, times PT)

**Subject.** `constructor_A.md`: sharp constants and bounds for the distances between the centres of a convex body in ℝ^d, d ≥ 3. Notation: g = c(K) centroid, b = c(∂K) boundary centroid, s Steiner point, i incentre, o circumcentre, R circumradius, w̄ mean width, γ_d the mean width of a unit segment; 𝓔_m, 𝓔′_m as on the sheet (Theorem G).

## Claims and verdicts

| Claim | Statement | Hostile audit (`audit_hostile.md`) | Blind reconstruction |
|---|---|---|---|
| Theorem 1 | d ≥ 5: \|s−b\| < ((d−2)/(2dγ_d)) w̄(K), sharp; by hand | VALID (Part 1) | PROVED (d ≥ 6 without a computer, d = 5 with a covering in two parameters) |
| Theorem 2 | d = 4: \|s−b\| < (3π/16) w̄(K), sharp; computer-assisted | VALID (Part 2); the final inequality was proved again by an independent program | PROVED (covering in two parameters) |
| Theorem 3 | s and i relative to R and to diam K: sharp for 3 ≤ d ≤ 7, two-sided bounds for all d ≥ 3; one inequality in one variable by computer | VALID (Part 3); the inequality in one variable was proved again in two ways | PROVED twice, by two readers (`thm34_blind_reconstruction.md`, and (b) also in `../centres-table-complete/higher_blind_reconstruction.md`, Section 5); in both proofs only explicit numbers are compared |
| Theorem 4 | bounds better than the trivial ones for s, g; s, b; s, i; s, o; b, o in every dimension; the limits for d → ∞; by hand | VALID (Part 5); (d) with a small fix (an error term), the constant in (b) for R improved by the auditor | PROVED (`thm34_blind_reconstruction.md`); the constant 0.91 in (b) improved to a number less than 1/√2 |
| Theorem 5 | s and i for every d ≥ 8 | see `../centres-steiner-incentre-all-dimensions/AUDIT.md` | see there |
| Theorem 6 (text T67) | d = 10, 11: \|b−o\| < ((d−2)/(2dγ_d)) w̄(K), sharp; so with Theorem B of `../centres-table-complete/HIGHER_2.md` for all d ≥ 10; computer-assisted | VALID (`audit_hostile_T67_BO2.md`, Section 3; two printed numbers corrected; the certificates were replaced by independent ones and verified in exact integer and interval arithmetic) | PROVED, level 1 (`blind_reconstruction_T67_BO2.md`, Section 5; another method; exact rational and interval arithmetic) |
| Theorem 7 (text T67) | thin cones are not optimal: sup \|s−g\|/diam > (d−1)/(2(d+1)) for d ≥ 7, sup \|s−g\|/R > (d−1)/(d+1) for d ≥ 9, sup \|s−b\|/diam > (d−2)/(2d) for d ≥ 8, sup \|s−b\|/R > (d−2)/d for d ≥ 10 | VALID WITH FIXES (Section 4 there; one missing step, F5 in `ERRATA.md`) | PROVED, level 1 (Section 4 there; two polygons, exact rational arithmetic) |
| Theorem 8 (text A9) | s and o: the constants α_d = sup \|s−o\|/R increase strictly with d and tend to 1; α_d is attained, and an extremal set contains a neighbourhood of the direction of s in the sphere; for d ≥ 3 the constants for w̄ and the diameter are larger than the values of the optimal planar bodies | VALID (`audit_hostile_A9.md`, Sections 1, 2) | PROVED, level 1 (Section 1) |
| Theorem 9 (text A9) | \|b−o\| < ((d−2)/(2dγ_d)) w̄(K) for every d ≥ 8, sharp; new for d = 8, 9; one proof for all d ≥ 8, computer-assisted (four real variables) | VALID (Sections 3 to 7 there); the computation was replaced by an independent one with outward rounding (11 725 and 4 541 boxes) | PROVED, level 1, for all d ≥ 8: d ≥ 12 and d = 10, 11 in his earlier reports; d = 8, 9 in Sections 2 and 3 of `blind_reconstruction_A9.md` (another proof, with computations in interval arithmetic) |
| Theorem 10 (text T10) | \|b−o\| < (5/(14γ_7)) w̄(K) in dimension d = 7, sharp; so the statement of Theorem 9 holds for every d ≥ 7; computer-assisted (five real variables) | VALID (`audit_hostile_T10_DO2.md`, part (A); the computation was replaced by an independent one with directed rounding, 61 442 boxes, none open) | PROVED, level 2 (`blind_reconstruction_T10_DO2.md`, 30 December 2026, 10:51 PT). From the statement alone he proved Lemma 11.2, the sharpness and partial bounds; then he got an outline of the steps (`blind_statements_T2_level2.md`). All proofs, one upper bound for \|b\|, the program (183 204 and 29 444 boxes, none open) and the case t ≥ 0.99, μ ≤ 0.08 are his own |

With Theorem A of `../centres-table-complete/HIGHER_1.md` (d = 3) Theorems 1 and 2 settle the entry s, b relative to the mean width for every d ≥ 3. On the sheet these results are Theorem F(a), Theorem G and Theorem H.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | f197edd3a14480687f5e822f74113752 | the text (T10, 08:23 PT). Section 11 is new and audited, Sections 9.6 and 10 are new and not audited. Sections 1 to 9.5 are the same as in the version 48054fffaff5c2bbb653c78f2adf1c61 (A9, 05:53 PT), except that the remarks on d = 7 in 9.5 are updated. Sections 1 to 7 are the same as in the version a7a76fe910c1b47d078285c6f003de56 (T67, 04:28 PT); Sections 8 and 9 are new. Sections 1 to 5 are the same as in the version 98236fe787e3c3e0dee80ed09ffac719 (compared line by line by the auditor and by the integrator); Sections 6 and 7 were new in the version T67. Theorems 1 and 2 are the same as in the audited version 210f01a83d02651a7319c37bd56b54f2, Theorem 3 as in the audited version 85a3d84f85a0d7c4b728606bafe0049c; Theorem 4 was new in the version 98236fe7… |
| `blind_statements_A.md` | 1c2170fa18d66ede8b04525f2aa6c6e6 | the statements in the words of the author (Statements 1 to 7) |
| `ERRATA.md` | e2c8c550fce2adffe583dc2aa5030bea | corrections to Sections 6 to 9 and 11 of `constructor_A.md` |
| `blind_statements_T10_DO2.md` | 575f47639dd832a52f0282a1a270158e | input of the blind reader for Theorem 10 and for `../centres-diameter-circumcentre/constructor_A_part2.md` (no hint) |
| `audit_hostile_T10_DO2.md` | 86a3d9197df25e7ce45739d6e41f5149 | hostile audit of Section 11 of `constructor_A.md` and of `../centres-diameter-circumcentre/constructor_A_part2.md`; programs in `code_audit_T10_DO2/` |
| `blind_reconstruction_T10_DO2.md` | 20f54bf11a4cdda39ba0f4451fe17f61 | blind reconstruction of the same statements; programs and certificates in `code_blind_T10_DO2/` |
| `blind_statements_T2_level2.md` | 9dc6df53ce37c94997046a08895b25c1 | outline of the steps for Theorem 10, given to the blind reader at 10:20 PT, after his work from the statement alone |
| `blind_statements_A9.md` | b03839b3e7eeec1790821231bcecabf2 | input of the blind reader for Theorems 8 and 9 (no hint) |
| `audit_hostile_A9.md` | e01c36a165d1caf4cc063f10bbdffd22 | hostile audit of Sections 8 and 9; programs with outputs in `code_audit_A9/` |
| `blind_reconstruction_A9.md` | c0eecd5923caf2769adc433e6a79ec87 | blind reconstruction of Theorems 8 and 9; programs in `code_blind_A9/` |
| `audit_hostile_T67_BO2.md` | d894bbbf31c43b56016d7a54c06831f0 | hostile audit of Sections 6, 7 of `constructor_A.md` and of the text BO2; programs in `code_audit_T67_BO2/` |
| `blind_reconstruction_T67_BO2.md` | 3d3afa4d5621e20ecebc5a8ecbe69fdf | blind reconstruction, level 1, of the same statements; programs with outputs in `code_blind_T67_BO2/`. Its input were the Statements 6 and 7 in `blind_statements_A.md` and `../centres-boundary-circumcentre/blind_statements_A2.md` |
| `audit_hostile.md` | 233484b1dcbd671fc6ab7de2017cd6b1 | hostile audit of Theorems 1 to 4 and, in Part 4, of `../centres-table-complete/HIGHER_1.md`, Theorem A; final 30 December, 02:57 PT; programs in `code_audit/` |
| `thm34_blind_reconstruction.md` | ee887a8c64e131248bac6f3e3de39838 | blind reconstruction of Theorems 3 and 4, level 1 (from the statements only), final 30 December, 02:47 PT: all parts PROVED; program with output in `code_thm34_blind/` |
| `thm34_blind_statements.md` | 7a23d141c89e19604b550fbc4227886e | the input of this blind reader |
| `../centres-table-complete/higher_blind_reconstruction.md` | 5fee10f373414902258be315abaf843a | blind reconstruction of Theorems 1 and 2 and of Theorem 3(b), by another reader |
| `HIGHER_1_repair.md` | f95e4c857a8c9d1119267cc635c21942 | passages of `HIGHER_1.md` (version 3) that change because d = 4, 5 are settled, and a second program for d = 3 |
| `code/` | | programs of the author with outputs; for Theorem 2: `thm2_region1.cpp`, `thm2_region2.cpp`, `nu_table.py`; for Theorem 3: `thm3_check.py`; second program for d = 3: `cert_N121_d3_sb_iv_log.cpp`, `check_N121_d3_sb_boxes.cpp`. The lists of boxes (about 2.3 million) are not kept; the programs make them again in about one minute |

The file `code/cert_N121_d3_sb_iv.cpp` of the author's folder was not copied: it is an older repaired copy of the program with the same name in `../centres-table-complete/code/`, which is the final one.

## Corrections required by the audit

None that concerns a proof. *Theorem 3:* (1) credit: Durocher proved in dimension three only the lower bound 𝓔₃ and conjectured equality (thesis, Theorem 4.22 and Conjecture 4.23; read by the integrator in the full text); Lemma 3.1 proves the conjecture. (2) In the check of (3.3) a sentence on cells with a negative bracket is missing; the printed table is right. (3) Reference for Steinhagen's theorem. *Theorem 4:* (4) in (d) the error of the area of ∂K_ε is O(ε), not O(ε²); the conclusion does not change; (5) improvement of the auditor in (b): |s−o| ≤ 𝓔̂_d R with 𝓔̂_d = max over 0 ≤ α ≤ π/2 of 𝓔′_d(α), 𝓔̂_3 = (3+√5)/8, in place of σ_d. The blind reader of Theorem 4 improved the constant 0.91 in (b), too: the contact points and McMullen's bound for |s−x| give R²+|s−o|² < (w̄/(2γ_d))², hence |s−o| < w̄/(2√2γ_d). (6) the bound for b, o relative to the mean width should be stated in (c). All of this is carried out in the paper; the two improvements are also on the sheet (Theorem H(a)); the integrator derived both again. The sheet has the credit; the paper has (1) and (3) (it proves Theorem 3(b) in the shorter way of the blind reconstruction, where (2) is not needed). *Theorems 1 and 2,* cosmetic: credit of Lemma 1.1 (it is the case of a lowest point in Theorem 5(a) of the paper `centres-of-convex-bodies`; Sz.-Nagy 1949 for d = 2, 3; Minkowski and Radon for the centroid); a word on the signs of κ′ and c_*; closed forms of the constants for d = 4; the value f ≥ 0.9597. All of them are carried out in the paper `centres-higher-dimensions`. While writing that paper the integrator corrected some last digits in the case d = 5: ϱ̄ ≤ 0.640718 (not 0.640717), slope 0.565885 (not 0.565884), and the limit of Case 2 is 0.288146; every printed inequality was checked again. The first inequality of Theorem 4(c) is also in the paper `centres-of-convex-bodies`, Section 10, and Theorem 4(d) for s, g is Remark 9.4 there.

## Later result

Section 5 of `constructor_A.md` (Theorem 5: s and i relative to R and to the diameter for every d ≥ 8) has passed both checks on 30 December 2026; the records are in `../centres-steiner-incentre-all-dimensions/AUDIT.md`. With it the entries s, i are complete for every d ≥ 3.

## Theorems 6 and 7 (text T67, both checks finished on 30 December 2026: hostile audit 05:19 PT, blind reconstruction 06:00 PT)

- *Theorem 6 closes the entry b, o relative to the mean width for d = 10 and d = 11.* (Theorem 9 contains it; see below. After Theorem 6 alone the entry was open for 3 ≤ d ≤ 9.) For d = 3 the constant is larger than the value 1/3 of thin cones; for 4 ≤ d ≤ 9 no counterexample to the value (d−2)/(2dγ_d) is known. The proof of the constructor uses a point of K without a loss and duality functions found by linear programming. The proof of the blind reader sharpens the one for d ≥ 12 and has only a computation in two parameters (about 20 seconds for each d). The integrator ran the programs of the blind reader and the verifier of the auditor again (see "Runs").
- *Theorem 7 gives no constant.* It shows that the values of thin cones are not the constants in the dimensions named. For smaller d no better bodies are known (numerical search of the constructor and of the auditor).
- All corrections of the audit are in `ERRATA.md`; the text itself is not changed.
- The two reports also treat the second text on b, o and R (BO2); see `../centres-boundary-circumcentre/AUDIT.md`.
- The certificate files of the auditor (`cert10.txt.gz`, `cert11.txt.gz`, 1.2 MB; md5 of the unpacked files 21d9e96f6923c49c487f10e05fea36e8, e57aa2ae83c00380e9b48fa2e62c402a) are not copied. `code_audit_T67_BO2/gen_T6.py` makes them again.

*Runs (integrator, 30 December 2026, 06:16 to 06:20 PT, one processor).* `code_blind_T67_BO2`: `s7_exact.py` and `s6_dual_exact.py`, all assertions hold; `s6_psi_iv.cpp`, 597 cells, no exception; `s6_profile_iv.cpp`, d = 10: 30566 cells, smallest accepted lower bound 1.82·10⁻⁵, d = 11: 30200 cells, 0.0276, no exception, about 20 seconds each. `code_audit_T67_BO2/verify_T6.cpp` with the certificate files: d = 10: 828 rectangles, d = 11: 182 rectangles, all verified, region covered. All results are the same as in the reports.

## Theorems 8 and 9 (text A9)

- *Theorem 9 closes the entry b, o relative to the mean width for d = 8 and d = 9*, and it gives one proof for all d ≥ 8, independent of Theorem 6 and of the proof for d ≥ 12 in `../centres-table-complete/HIGHER_2.md`. After Theorem 9 the entry is open for 3 ≤ d ≤ 7 (for d = 7 see Theorem 10); for d = 3 the constant is larger than the value of thin cones.
- *The computation in Theorem 9* (an inequality in four real variables for d = 8) was made three times by three authors: `code/thm9_check.cpp` (constructor; double precision, margin 10⁻⁷; 73 320 and 21 033 boxes), `code_audit_A9/verify_T9.cpp` (auditor; outward rounding, trapezoidal rule), and `paper/centres-circumcentre-high-dimensions/code/four_variables.cpp` (integrator; outward rounding, Riemann sums; 81 593 and 42 782 boxes). No box is left open.
- *The blind reader's proof for d = 8, 9 is different.* It extends his proof for d = 10, 11 (Theorem 6) by a mean width lemma whose duality functions depend on the height of the contact point, and it does not use the inequality in four variables. It needs three computations in interval arithmetic. The integrator ran them again with the same results (94, 88 and 44 cells; 30 438 cells for d = 8 and 30 200 cells for d = 9; no exception).
- *Theorem 8 gives no constant.* The numbers α_3 ≥ .406 and .278 for the mean width in dimension three are numerical (constructor and auditor), not proved.
- The integrator derived the proof of Theorem 9 again line by line, tested Proposition 9.2 on 400 random contact sets, and took the proof of Theorem 8 for the paper from the blind reconstruction, because it is shorter and gives the size of the spherical cap: all points of the sphere whose angle φ < π/2 with the direction of s satisfies tan φ < (d∫₀^{π/2} sin^d ψ dψ)^(−1).

## Theorem 10 (text T10, d = 7)

- *Theorem 10 closes the entry b, o relative to the mean width for d = 7; it stays open for 3 ≤ d ≤ 6.* It uses the method of Theorem 9 and three estimates that hold in every dimension: a second upper bound for |b| (Lemma 11.1), the thickness lemma (Lemma 11.2), and the largest eigenvalue of the matrix of second moments.
- *The computation* (an inequality in five real variables) was made by three authors: `code/thm10_check.cpp` (constructor; double precision, margin 10⁻⁷), `code_audit_T10_DO2/t10_interval/own_t10.cpp` (auditor; interval arithmetic, other formulas) and `code_blind_T10_DO2/t2_l8_branch_and_bound.c` (blind reader; double precision, margin 2·10⁻³, with his own upper bound for |b|). The integrator ran all three again on 30 December 2026: no box is left open.
- *Not audited:* Section 9.6 (Proposition 9.3, bounds for 4 ≤ d ≤ 7) and Section 10 (a partial result on s, g and the diameter for d = 3) of `constructor_A.md`. They are not on the sheet.
- The copy of `blind_reconstruction_A9.md` is now the final version of 08:11 PT; compared with the older copy it has one more remark in Lemma 2.2 and a section on tests.

## What is not claimed

The sharp constants for the entries marked "open" in Table 2 of the sheet; in particular b, o relative to the mean width for 3 ≤ d ≤ 6, and s, o.

## Credits

Croft, Falconer and Guy (Problem A25); Nazarov, Ryabogin and Yaskin 2025 (question on other centres and sizes); Durocher and Kirkpatrick 2006 (𝓔₂ and the optimal bodies in the plane), Durocher 2006 (the lower bound 𝓔₃, the optimal bodies and the conjecture in dimension three); Steinhagen 1922; Jung; Linhart 1977; McMullen 1984 (|s−x| ≤ w̄/(2γ_d) for all points x of K).

## Recorded

30 December 2026, 04:26 PT. Published in the commits 7f73a7c4b (paper `centres-planar-table`, final) and 06f8a084b (sheet version 2, the four targets, draft `centres-higher-dimensions`). Entered: `problems.yaml` (N121; its target is this folder now), `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and the correction on Conjecture 4.23 in `../centroid-circumcentre-2/AUDIT.md`. N121 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

**Added on 30 December 2026, 06:15 PT.** The papers `centres-higher-dimensions` (commit 6f516f5e0) and `centres-two-distances` (commit b7b440997) are final, version 1.0 each, after two independent paper audits each.

30 December 2026, 06:41 PT. Version 4 of the sheet, part 1, was published in commit 588de7cc8 (06:35 PT). Entered: `problems.yaml` (N121, `our_status`), `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**; no count changed.

30 December 2026, 08:48 PT. The version of this folder with Theorems 8 and 9 was published in commit 8685fcdce (08:43 PT). Entered: `problems.yaml` (N121, `our_status` and `papers`), `catalog/openness/D_convex.md` (P139-Q3; commit 2ad84ba5f), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

30 December 2026, 12:08 PT. Theorem 10 (d = 7), version 5 of the sheet: published in commit ca58843e7 (12:05 PT). Entered: `problems.yaml` (N121, `our_status`), `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

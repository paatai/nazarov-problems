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

With Theorem A of `../centres-table-complete/HIGHER_1.md` (d = 3) Theorems 1 and 2 settle the entry s, b relative to the mean width for every d ≥ 3. On the sheet these results are Theorem F(a), Theorem G and Theorem H.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 98236fe787e3c3e0dee80ed09ffac719 | the text (02:15 PT). Theorems 1 and 2 are the same as in the audited version 210f01a83d02651a7319c37bd56b54f2, Theorem 3 as in the audited version 85a3d84f85a0d7c4b728606bafe0049c; Theorem 4 is new in this version |
| `blind_statements_A.md` | b94d66ce733984e4285411d0af24c0ce | the statements in the words of the author |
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

## What is not claimed (in Theorems 1 to 4)

The sharp constants for the entries marked "open" in Table 2 of the sheet; in particular s, i for d ≥ 8, b, o relative to the mean width for 3 ≤ d ≤ 11, and s, o.

## Credits

Croft, Falconer and Guy (Problem A25); Nazarov, Ryabogin and Yaskin 2025 (question on other centres and sizes); Durocher and Kirkpatrick 2006 (𝓔₂ and the optimal bodies in the plane), Durocher 2006 (the lower bound 𝓔₃, the optimal bodies and the conjecture in dimension three); Steinhagen 1922; Jung; Linhart 1977; McMullen 1984 (|s−x| ≤ w̄/(2γ_d) for all points x of K).

## Recorded

30 December 2026, 04:26 PT. Published in the commits 7f73a7c4b (paper `centres-planar-table`, final) and 06f8a084b (sheet version 2, the four targets, draft `centres-higher-dimensions`). Entered: `problems.yaml` (N121; its target is this folder now), `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and the correction on Conjecture 4.23 in `../centroid-circumcentre-2/AUDIT.md`. N121 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

**Added on 30 December 2026, 06:15 PT.** The papers `centres-higher-dimensions` (commit 6f516f5e0) and `centres-two-distances` (commit b7b440997) are final, version 1.0 each, after two independent paper audits each.

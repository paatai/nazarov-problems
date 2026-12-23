Curated by Paata Ivanisvili
# AUDIT — target `centroid-circumcentre-3` (N121; 22 December 2026, PT)

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` (constructor bc-63bd641b, 09:43 PT) | ce254b296b0a04e425d33c7863548684 | audited version 7314ff625bcba3144b23208711109015; only "Errata after the audit" was added |
| `constructor_A2.md` (same constructor, 10:03 PT) | d5cefa68f2bcd1b437d5fdc52adb1e03 | audited version d1b580681a92a4bb545fad06889c0859; only errata added |
| `blind_statements_A.md`, `blind_statements_A2.md` | 410f471e235b7939943288f428500994, 302ffa306fe35e4eaa2022c7e5e62fbf | statements for the blind readers |
| `audit_hostile_A.md`, `audit_hostile_A2.md` (bc-3c41b338) | 048b57b26edf054ad481176cf9ef3fdd, c6f2ea53899b92ad3652d0b65e591ee4 | final 10:32 PT |
| `blind_reconstruction_A.md` (bc-f8afb62e) | 302cfd98371bd49273e87d40208fd9c9 | level 1, final 11:09 PT |
| `blind_reconstruction_A2.md` (bc-0b761883) | 3334b871830cb59d6b2289f762c14049 | level 1, all proofs on file 10:24 PT, last change 11:04 PT |

The blind readers did not open the hints files.

## Verdict (11:50 PT): VERIFIED, a further partial answer to N121
1. **Theorem 1.** Boundary centroid and incentre, all four sizes, every d ≥ 2: the same statement as Theorem 6 of `../centroid-circumcentre-2/constructor_A_part3.md`, found independently.
2. **Theorem 2.** |s(K)−x| < w̄(K)/(2γ_d) for every convex body K ⊂ ℝ^d, d ≥ 2, and every x ∈ K; the constant is sharp, also for incentres.
3. **Theorem 3.** (a) d = 2: |⟨s(K)−i,u⟩| < ½w_K(u), |s(K)−i| < ½diam K, |s(K)−i| < R, all sharp. (b) d = 2: |⟨s(K)−o,u⟩| < ½w_K(u), sharp; |s(K)−o| ≤ diam K/(2π) ≤ R/π, equality for half-discs (only for these: Theorem 9 of `../centroid-circumcentre-2/constructor_A_part4.md`). (c) d ≥ 3: the trivial bound |⟨s(K)−o,u⟩| < w_K(u) is sharp.
4. **Proposition 4.** Let Δ_d = sup|g−o|/diam K. Then Δ_d < 1/√2, Δ_d → 1/√2 as d → ∞, and Δ_d > c_d/2 for every d ≥ 5.
5. **Theorem 5.** Centroid and circumcentre relative to the mean width: (a) d ≥ 4, diam K = 2R; (b) all K if d ≥ d_0; (c) optimality; (d) false for d = 2. Parts (a), (c) were found independently in part 5 of `../centroid-circumcentre-2`; (b) with d_0 = 20 is Theorem 11 there. The blind reader has d_0 = 7. (Updated 12:32 PT: the inequality is verified for every d ≥ 4, see Part 6 there.)
6. **Proposition 6.** Dimension-free stability of Linhart's inequality, linear in ε. The blind reader has it with the constant 1/6 (`blind_reconstruction_A2.md`, Section 3).

* **Hostile audits (10:32 PT): VALID**, all claims, line by line; no required fix.
* **Blind reconstructions, level 1: VALID**, all claims, no correction of a statement, complete own proofs. Among them: a proof of Theorem 2 on half a page (a quotient of support functions is monotone); Proposition 4 (iii) by hand for every d ≥ 5; Theorem 5 (b) and Proposition 6 with explicit constants.
* **Independence of the two authors** (checked by the recorder in the logs of both runs): this author opened from the folder `centroid-circumcentre-2` only the file `MAIN_READY.txt`, at 08:54 PT, before parts 3–5 existed; the other author never opened this folder. The other author also found the statements (ii), (iii) of Proposition 4 (message of 09:20 PT, floating point for (iii)); that message did not reach this author before both texts were finished.
* **Third reader.** The recorder read the constructor files, and the proofs in the two blind reports that are described on the sheet line by line: Theorem 2, Theorem 3 (a), Proposition 4 (all numbers of its table recomputed), Theorem A and Theorem 5 of the second report. No error found. Section 4 of `constructor_A2.md` (the first proof of Proposition 6) I did not check in detail.

## What depends on a computation
Nothing in Theorems 1–3 and in Proposition 4: for (iii) the constructor and the auditor used ball arithmetic, the blind reader has a proof by hand. Theorem 5 (a) for d = 4 uses |g−o| < c_4R for diam K = 2R (verified, with a computation); for d = 5 the constructor uses c_5 in the same way, the blind reader has a proof by hand.

## Known and new
* Known: Jung's theorem, so Proposition 4 (i); for d = 2 Δ_2 = c_2/2 (Eggleston 1969); w̄(K) ≥ 2γ_dR (Linhart 1977) and its stability with constants that depend on d (Böröczky, Hug 2020); in the plane max_{x∈K}|x−s(K)| ≤ 1.1153…R (Durocher, Kirkpatrick 2006).
* New as far as we can tell: Theorems 1, 2, 3, 5, Proposition 4 (ii), (iii), and Proposition 6 in this form.

## The sheet
The sheet describes the ideas of the proofs only. Theorem 2 is Theorem C (b) there (proof of the blind reader); Theorem 3 is in the table (for the incentre the monotonicity of the sections is shown with a shift of the disc, an argument of the recorder); Proposition 4 is contained in Theorem B (c); Theorem 5 (a), (c), (d) is contained in Theorem B (b). (Corrected at 12:32 PT: the letters given here before did not fit the final sheet.) Proposition 6 is not on the sheet.

## Open
The value of Δ_d for every fixed d ≥ 3; the Steiner point and an incentre relative to the diameter and to R for d ≥ 3; the Steiner point and the circumcentre relative to the mean width, and to the diameter and R for d ≥ 3.
The asymptotic formula for Δ_d is recorded in `../centroid-circumcentre-diameter-large-d/AUDIT.md` (Theorem B (c), (d) of the sheet; 12:32 PT). (Note of 14:45 PT: d = 3 is settled, Δ_3 = c_3/2; see `../centroid-circumcentre-diameter/AUDIT.md`.)

## Recorded
Sheet N121 (stays partial), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 11:50 PT.

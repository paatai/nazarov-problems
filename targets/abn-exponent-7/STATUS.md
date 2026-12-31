Curated by Paata Ivanisvili

# STATUS: target `abn-exponent-7` (problem N131)

State: 31 December 2026. Continuation of `targets/abn-exponent-4` to `targets/abn-exponent-6`; continued in `targets/abn-exponent-8` (determinants; one interval). Record of the checks: `AUDIT.md`. N131 stays **partial**: the exponent π for all pairs of finite unions of intervals, question (A) of the sheet, is open.

| Part | Text | Content | Checks |
|---|---|---|---|
| A | `A_all_sets/ALL_SETS_FINAL_C.md` | **the best exponent for all measurable sets is the best exponent for finite unions of intervals, with one constant C(ε)** (Theorem K); this answers question (B) of the older versions of the sheet | both |
| A | `A_all_sets/ASSEMBLY_FINAL_B.md` | the part of the proof for sets without structure at scales below exp(−T^c): Theorems A, 9, 10 | hostile audits of all parts; blind reconstruction of Theorem 10 (level 1), Theorem 9 (level 2, from Theorem A, two statements quoted), Theorem A (level 2, two readers; reports in `targets/abn-exponent-8`, part A) |
| C | `C_classes/CLASSES_v2.md` | measurable sets with one constant: bounded hulls; one long interval and any small set against every set | both |
| F | `F_folding/FOLDING_v2.md` | folding the line modulo L: a bound for sets in I+Lℤ that uses more about the second set than its measure; exact folding maps for one interval | both; Theorem B hostile audit |
| S | `S_small_defects/ONE_SMALL_DEFECT_WITHOUT_H_v2.md` | **(A) is true for all pairs of finite unions in which one set is close to an interval, by an absolute amount** | hostile audit; second proof by the blind reader, with a hostile audit |
| K | `K_short_clusters/SHORT_CLUSTERS_v2.md` | contents of short clusters between long ones | hostile audit only |

**Order of reading.** `ALL_SETS_FINAL_C.md`, Part 0 (results and order of the proof), Parts 3 to 5, then Parts 1, 2; for the quoted Theorem 10: `ASSEMBLY_FINAL_B.md`, Parts III, II, I. The blind reports in `A_all_sets/reports/` contain second proofs of Theorems 4, 5, 12, Lemma G, the block lemma and the last step. Part C can be read alone.

**Programs.** None is needed for the proofs. `F_folding/code/` and `C_classes/reports/check_C.py` are numerical tests.

**Open:** (A) κ(E,Σ) ≤ π|E||Σ| for all other pairs of finite unions with at least three components each. The exact statement is in Section 3.2 of the sheet.

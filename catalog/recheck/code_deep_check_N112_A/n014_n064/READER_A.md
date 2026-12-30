Curated by Paata Ivanisvili

# Reader A on the final checkers (30 December 2026, 03:38 PT)

**Verdict: confirmed, no objection.** I compared all 14 files with the versions of 02:09 PT (own `diff`). The changes are exactly P1–P4 and P6–P8 of the README. Every change adds a test or refuses a record; no formula, constant or rounding is changed. So whatever these versions accept, the old versions accepted too, except for the errors that are repaired.

md5 read: checker1 check_cover c002ea50…, check_parallel 66e07535…, local 947c5635…, rig c864fe4e…, verify_cov 87cdafd2…, vlemma 2dc75d26…, vlines.json de3df8f0…; checker2 verify2_cov f8b93793…, verify2_par f84addc7…, vlines2 4bdba94b…, vlines.json de3df8f0…

| change | checked |
|---|---|
| P1, P6 (`admissible`, `axes_ok`) | B > 0, 0 < L_r < 1, orders are integers ≥ 1: these are the hypotheses of Lemma 9.3 of the text. B enters by its square, so B < 0 was indeed accepted before (error in my program; no record has it). In `ax` a missing L_r is replaced by 1/100, inside the range |
| P2, P3 | 0 < ξ < 1, 0 < b₁ ≤ 3: hypotheses of (5.1) and of the use of C(min(b₁ + d, 3)) |
| P4 | the four lines are compared with `vlines.json` and proved in the same process; the precision is restored also after an error (`finally`) |
| P7 | 0 < L < 1 < H: hypothesis of Proposition 9.1; checker 1 returns the ratio 9 (refused) |
| P8 | `mu`, `mm` refused in leaves, passes and auxiliary records |

**Audit of all inputs.** Because P1–P3 and P6 had escaped me, I went once more through both programs and wrote down for every field where its range is tested. Result for all other fields: tested, or free by the mathematics (multipliers of identities, `i0`), or an impossible value stops the program. Two formal points remain. Neither concerns an existing record, and neither needs a new version now:

1. Checker 2 does not test x₀ > 0 (first knot). Its Taylor bounds on a segment [a, b] assume a > 0. In all records x₀ ≥ .4437.
2. Both programs still know inequalities that are not in the proof text: `phi`, `zl`, `l-`, `l+`, `g-`, `g+`; checker 2 also `ext`, `eid`, `Be`, `Bphi`, `ph` (names of the self-test). No record contains them.

**Scan of all records** (`scan_fields.py`, output `scan_fields.txt`; 17,227 records, n = 14–64, leaves and auxiliary certificates): the only field names are those of Appendix A of the text (and `id`, a number); .4437 ≤ x₀ ≤ .8820, .10 ≤ ξ ≤ .72, .362 ≤ b₁ ≤ 1.720, .7975 ≤ B ≤ .9566, y₀ ≤ 1, y* > x_k with a ratio between 1.011 and 1.149, every interval of ι in the right order.

If the programs are changed once more for another reason: add `kn[0] > 0` to the test 'grid' in both, and refuse the fields of point 2.

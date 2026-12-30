Curated by Paata Ivanisvili

# AUDIT: target `centres-table-complete` (problem N121; 29 and 30 December 2026, times PT)

**Subject.** The last three open entries of the planar table (`PLANE_1.md`), and new entries for the mean width in higher dimensions (`HIGHER_1.md`, `HIGHER_2.md`). Notation: c(K) centroid, c(∂K) boundary centroid, s(K) Steiner point, o circumcentre, R circumradius, w̄ mean width, γ_d the mean width of a unit segment.

## Part 1. The plane: verified

| Claim | Statement | Hostile audit 2 | Second proof |
|---|---|---|---|
| Theorem A (case 1) | \|c(K)−o\| ≤ C_* w̄(K), C_* = 0.26349020013107…, equality only for the bodies similar to K_* | VALID (computer-assisted) | `../centres-planar-mean-width/constructor_1.md`: other author, other method, own programs; the same constant and the same body |
| Theorem B (case 5) | \|s(K)−c(∂K)\| ≤ C_D diam K, C_D = 0.04057788123…, equality only for the bodies similar to K_D | VALID (small computer part) | `../centres-planar-table/constructor_A_part3.md`: other author, other method, own programs |
| Theorem B (case 7) | \|s(K)−c(∂K)\| ≤ 2C_D R, the same bodies | VALID | the same text |

On the sheet these are Theorem B(f) and Theorem E(c).

*How independent are the second proofs?* The author of `constructor_1.md` had not read `PLANE_1.md`; the numerical value of the constant was known to him. The author of `constructor_A_part3.md` knew the constant and the optimal body of the first proof, not the proof. Neither second text was audited line by line. There was no blind reconstruction of the three claims in the strict sense (a reader who has only the statement); the second proofs take its place. `case1_comparison.md` compares the two proofs of case 1.

*Computer part.* Every statement that `PLANE_1.md` takes from a program was proved again in audit 2 by programs with other formulas and another subdivision (`code_audit_2/`).

*The paper.* The three claims are Theorem 2(b), (c) and Theorem 3 of `paper/centres-planar-table`, version 1.0, FINAL; two independent paper audits: ACCEPT WITH FIXES, all fixes applied.

## Part 2. Higher dimensions, mean width

| Claim | Statement | Hostile audit 3 | Blind reconstruction |
|---|---|---|---|
| `HIGHER_1.md` (version 3), Theorem A | d = 3: \|s(K)−c(∂K)\| < w̄(K)/3, sharp (computer-assisted) | VALID (first version: VALID WITH FIXES; both fixes are in version 3, addendum H) | PROVED (level 1, final 30 December, 03:21 PT; another method; the last step is a covering in three parameters with interval arithmetic, `code_higher_blind/s1_cover.cpp`; the integrator ran it again completely: 14389 boxes, no failure; on 30 December, 03:44 PT, the blind reader added his own complete run with outward rounding, 15 minutes, with the same number of boxes) |
| `HIGHER_1.md`, Theorem B | d ≥ 6: \|s(K)−c(∂K)\| < ((d−2)/(2dγ_d)) w̄(K), sharp | VALID | PROVED (level 1) |
| `HIGHER_2.md`, Theorem A | d = 3: \|c(K)−o\| < w̄(K)/2, sharp (computer-assisted) | VALID; all program statements proved again with own programs | PROVED, with another finite covering; it uses \|c(K)−o\| < c₃R from the paper `centres-of-convex-bodies` |
| `HIGHER_2.md`, Theorem B | d ≥ 12: \|c(∂K)−o\| < ((d−2)/(2dγ_d)) w̄(K), sharp | VALID | PROVED (level 1) |

Theorem A of `HIGHER_1.md`, version 3, was audited a second time (`../centres-all-dimensions/audit_hostile.md`, Part 4, final 30 December, 02:57 PT): VALID. This audit goes through the function `LBI` line by line, compares it with a direct evaluation on 40164 random boxes, checks the cover of the parameters, and repeats 5 of the 17 parts of the computation. A second, independent program for Statement (C) is in `../centres-all-dimensions/code/`; it confirms the statement. For the paper both programs were run again completely, with the same numbers of boxes. Theorem B of `HIGHER_1.md` has a shorter proof in `../centres-all-dimensions/constructor_A.md` (Theorem 1, d ≥ 5). The dimensions 4 and 5 are treated there.

## Files

| File | md5 | Content |
|---|---|---|
| `PLANE_1.md` | d6e70995600d6f2d70e639b883dd6bd7 | the audited text (23:01 PT) |
| `HIGHER_1.md` | ece8fbcb26feeb6bd1ee303f00ad5d7a | mean width, s and c(∂K), d = 3 and d ≥ 6; version 3, 30 December, 01:46 PT |
| `HIGHER_2.md` | e144cb0bacad8f89b16e67189dcc2f27 | mean width, c(K) and o for d = 3; c(∂K) and o for d ≥ 12 |
| `audit_hostile_2.md` | 34c850f5e1e98e723f8d756c3c78f92a | hostile audit 2, final 23:08 PT; programs in `code_audit_2/` |
| `case1_comparison.md` | 3077df63c70f0ddad6bdcf9d31a07478 | comparison of the two proofs of case 1 (23:10 PT) |
| `audit_hostile_3.md` | b4495000ab682b815d629e8156575cee | hostile audit 3, final 30 December (addendum H: 01:58 PT); programs in `code_audit_3/` |
| `higher_blind_reconstruction.md` | 5fee10f373414902258be315abaf843a | blind reconstruction for d ≥ 3; programs in `code_higher_blind/`; all statements proved |
| `../centres-planar-mean-width/constructor_1.md` | fb2f5e1ab9b1ee76a2faf735e8b90691 | second proof of case 1 (22:28 PT) |
| `errata.md` | 352afa01bdb1cbd0cea7ce8b6b45e805 | two remarks of the authors (no effect on proofs) |
| `code/` | | programs of the authors |

## Corrections required by audit 2

1. The box program started a tiny bit too high (floating point); repaired in the final program. 2. One rounding (0.2979 in place of 0.298); repaired. 3. The status line of the text should name the audits: done here, the text itself was not changed.

## Corrections required by audit 3

1. The program for Theorem A of `HIGHER_1.md` could divide boxes without end; repaired by one line (version 3 of the text, `code/cert_N121_d3_sb_iv.cpp`, complete run: 743945 boxes, 0 open). 2. Section 3 of `HIGHER_1.md` (description of the computation) was missing; it is complete in version 3. 3. Credits for the inequality in Section 1.3 of `HIGHER_2.md`: Linhart 1977, Böröczky and Hug 2020 (Theorem 1.4); carried out on the sheet and in the paper `centres-higher-dimensions`. The other remarks are cosmetic; they are carried out in that paper.

## Credits

Croft, Falconer and Guy (Problem A25); Eggleston 1969, Dutkevich 1976, Scott 1989 (centroid and circumcentre in the plane); Nazarov, Ryabogin and Yaskin 2025, Myroshnychenko, Ryabogin, Tatarko and Yaskin 2026 (the two centroids); Linhart 1977 (mean width and circumradius). A search on 29 December 2026 found no earlier result on the claims above.

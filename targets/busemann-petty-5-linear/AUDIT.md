Curated by Paata Ivanisvili

# AUDIT: target `busemann-petty-5-linear` (N112, the fifth Busemann–Petty problem in fixed dimensions; 22 December 2026, PT)

**On record:** Theorem (computer-assisted). For the dimensions n in the table "Dimensions" every convex body K = −K ⊂ ℝⁿ for which h_K(u)·|K∩u^⊥| does not depend on the unit vector u is an ellipsoid. No smoothness, further symmetry or closeness to an ellipsoid is assumed. N112 stays **partial**: with the result for n ≥ n₀ (`targets/volume-product-global/AUDIT.md`) the problem is open for the other n with 3 ≤ n < n₀.

## 1. Dimensions

This table is the only place in this file with the list of the settled dimensions.

| n | part | certificates | audit | second proof | on the sheet |
|---|---|---|---|---|---|
| 5 | A3 | 150 | VALID | VALID (level 2) | yes, 16:36 PT |
| 6 | A2 | 124 | VALID | VALID (level 2) | yes, 15:36 PT |
| 7 | A3 | 152 | VALID | VALID (level 1) | yes, 16:36 PT |
| 8 | A3 | 204 | VALID | VALID (level 1) | yes, 16:36 PT |
| 9 | A4 | 226 | VALID | VALID (level 2) | yes, 16:36 PT |
| 10 | A4 | 113 | VALID | VALID (level 2) | yes, 16:36 PT |
| 11 | A4 | 114 | VALID | VALID (level 2) | yes, 16:36 PT |
| 12 | A5 | 128 | VALID | VALID (level 2) | yes, 16:36 PT |
| 13 | A6 | 237 | VALID | VALID (level 2) | yes, 17:15 PT |

*Other parts of the target.*
- Part A (`constructor_A.md`): a second proof of the theorem for n ≥ n₀, with Propositions 2 and 3. Audit: VALID, text fixes (`audit_hostile_A.md`, 11:59 PT). Blind reconstruction, level 1: Propositions 2 and 3 VALID; Theorem 1 was optional there and was not reconstructed (`blind_reconstruction_A.md`, 12:22 PT). So this second proof is audited, but not verified in the sense of the project. The sheet does not use it; the theorem for n ≥ n₀ is on record from the other target.

## 2. Files of part A2

| file | md5 |
|---|---|
| `constructor_A2.md` | audited ee9d4c6e8a2413e950cd8a688840c312; with errata 1d45eb4e1aa551db9445ea9df0eb0f07 |
| `audit_hostile_A2.md` | 5a6a1658a3f0772726dc05f301ce2311 |
| `blind_statements_A2.md` | 994535086a28d2c640e75083fa1f2c86 (as in `MAIN_READY_A2.txt`) |
| `blind_hints_A2.md` | a3240ef64e51fb8af8fa993ed5b0ac30 (as in `MAIN_READY_A2.txt`) |
| `blind_reconstruction_A2.md` | 34da8e50412c5142f87518fd1d132159 |
| `code_A2/verify.cpp`, `check_cover.py`, `certs_n6.txt` | f55877a7287528b789c760a4075684f6, 049521a4eef99166c81136905b740dfe, 90db2d099478b997b4049d5ce9018000 |
| `code_audit_A2/verify_certs.py`, `verify_cover.py` | 29f9ac27f841e850bde8caed9c50c7a3, 0923d3ef31e3dd8e52dc8177de762891 |
| `code_blind_A2/verify.py`, `verify_near.py`, `cover.py`, `ival.py` | 8e740d277eb77e3020b60093cc7a0ad5, 5795051c5033e97827ab2c8ec9128c49, 5166a49415e54715196f564370dfbb49, c859a868f01a88b6f939613b1fb87ef3 |
| `code_blind_A2/certs_n6.json`, `near_n6.json`, `strips_n6.json` | e54a867d05f497be0706ad2e9380c81b, 44d9bdaef3d3c0c33b24978a55e2e802, 1355522953580e36aa16aceac2865692 |

## 3. Verdicts

| Check | Time (PT) | Theorem 1 (n = 6) | Proposition 2 | Proposition 3 |
|---|---|---|---|---|
| hostile audit | 14:17–15:04 | VALID | VALID | VALID |
| blind reconstruction | 14:17–15:25 | VALID, **level 2** (hints opened 14:42:49), own certificates | VALID, level 1 | not a statement of its own there; own criterion (Lemma 3.1) |

**Two sets of certificates, four programs.**

| certificates | program | boxes for the pointwise inequality | parameters |
|---|---|---|---|
| author, 124 | `code_A2/verify.cpp` (interval arithmetic, directed rounding), `check_cover.py` | 57 695 | 156 062 cells, all covered |
| the same 124 | `code_audit_A2/verify_certs.py` (exact rational polynomials in the degree, ball arithmetic, Bernstein and Taylor bounds), `verify_cover.py` | 15 822 | 26 764 boxes, all covered |
| blind reconstruction: 287 boxes, 5 strips, 1 corner | `code_blind_A2/verify.py`, `verify_near.py`, `cover.py` (interval arithmetic, mean value form; the matrices up to degree 40 in rational arithmetic) | 475 887 | 1276 cells in (c,w₀), all covered |

**The two proofs.** The same structure: isotropic position, three parameters (c and the means of ρⁿ and ρ^{n+2}), the inequalities ⟨∇log ρ,∇log h⟩ ≥ 1−ρ/h, |∇log ρ|² ≤ ρ²/r²−1 and the bound of h by ρ, r, R, Proposition 2, and multipliers for quadratic forms in several powers of ρ. The blind reconstruction took the last idea and the bound of h from the hints. It has other powers of ρ, uses the bound (3) of the sheet N112, item (xii), for a smaller range of the parameters, keeps the exact values of the two means in the multipliers, and treats the neighbourhood of the ball with one-sided certificates and Taylor's formula.

**Third reading.** The recorder is the hostile auditor. He opened the blind report only after his own report was final. He then read Sections 1–5 of it line by line, compared the four programs with the text and ran them again in a copy (same output, except the times). No gap was found. Remarks:
1. Section 3.1 says "β, γ ≤ 0". In 60 of the 287 certificates β > 0. This does not matter: the sign of β is not used, and the test for high degrees (3.5) uses |β|. γ < 0 in all 287 certificates, as needed for (3.2).
2. If r ≥ 1 on a box, only the ball is possible; the program counts such boxes as excluded, which is correct, because the ball lies in the corner.
3. The blind reader discloses that he displayed `blind_statements_A3.md` at 15:16 PT, before his report on part A2 was written. His criterion, search and verifiers for n = 6 existed at that time. The recorder sees no influence on the result.

## 4. Fixes

| Fix (audit) | Where applied |
|---|---|
| the reason given for n = 2 is wrong; Radon curves are solutions, so there is no certificate for them | errata 2; sheet |
| one rounding step in `check_cover.py` is not directed; with the change the output is the same | errata 3 |
| say "computer-assisted" in the theorem | errata 1; sheet |
| no working files as references | errata 4; sheet |

## 4a. Part A3 (n = 5, 7, 8)

| file | md5 |
|---|---|
| `constructor_A3.md` | audited 24c481799e82734fc66de18c7af5d82f; with errata b9daa8087ce445219e63d587df4ca795 |
| `audit_hostile_A3.md` | a4fb65a52a0c2c0e771282902f5c2174 |
| `blind_statements_A3.md` | 2fdddf543332c1cb11167e49143590e6; `blind_hints_A3.md` 18ac5a0b0b84d19ac05838ecdc87e95e |
| `blind_reconstruction_A3.md` | 7e2dfc8bd197c2a7c91f6eda5b13ba97 |
| `code_A3/verify3.cpp`; `certs_n5.txt`, `certs_n7.txt`, `certs_n8.txt` | 5080d01d189daf6e0e4bd055f8fb9480; 3f18fb04f415495b63560bf715fd2ac5, d1f0f35e754067a34098eb956e3a01a5, 838b73b118aad952441340deb7618c83 |
| `code_audit_A3/verify_certs3.py` | 03d4f28b2eb84b479a29fe33c3e052dd |

| Check | Time (PT) | Theorem | Lemma 1 | Propositions 2 and 3 |
|---|---|---|---|---|
| hostile audit | 14:44–15:20 | VALID for n = 5, 7, 8 | VALID | VALID |
| blind reconstruction | 15:16–16:24 | VALID; n = 7, 8: level 1 (with part A2, for which hints had been used); n = 5: level 2 (hints opened 15:39:03) | VALID, level 1 | Proposition 2: VALID, level 1; Proposition 3 is not a statement there (own version near the ball, Section 3.5) |

*What is new against part A2:* Lemma 1, that is the convexity of 1/ρ tested with ρ^aD^k, D = 1−ρ/h. With it one type of certificate works for n = 5 (where the numbers λ_l|ν_l| are unbounded) and for n = 7, 8.

| n | author: certificates, boxes, cells | audit, same certificates: boxes, boxes in the covering | blind reconstruction: own certificates |
|---|---|---|---|
| 5 | 150, 585 271, 124 518 | 246 973, 20 979 | 567 |
| 7 | 152, 72 222, 220 071 | 22 929, 31 482 | 406 |
| 8 | 204, 102 073, 295 964 | 26 832, 39 218 | 905 |

*Fixes:* text only; errata of `constructor_A3.md`.

*Third reading of the blind report:* The statements that the blind reader received agree with `constructor_A3.md` (Lemma 1, Proposition 2, Theorem 1′), and those of parts A4 and A5 with `constructor_A4.md` and `constructor_A5.md`: the same class of bodies (K = −K, compact, convex, with interior points; Lemma 1 for all convex bodies with 0 in the interior), the same normalization (∫_Kx⊗x dx is a multiple of the identity, the mean of ρ^{n−1} is 1), the same conclusion (K is an ellipsoid). The recorder read Sections 1–5 line by line and compared them with the programs `verify3.py` and `bands.py`: the matrix of degree 0 for slabs, bands, strips and the corner is tested with only the index of ρ^{n−1} removed, as it must be, because the mean of ρ^{n+2} is not known there; the constants for w₀ and v₀, the bordered matrix of the bands, the Hessian test near the ball and the monotonicity in 3.2 are correct. All verifications and coverings were run again in a copy, with the same results. No gap was found.
1. The second proof is not a copy of the first one: other sets of parameters (slabs and bands in c, v₀, w₀/v₀³ in place of intervals for c with r and R), other multipliers, another treatment of the ball for n = 5 (one interval Hessian in three variables). For n = 7, 8 it does not use Lemma 1.
2. Disclosures of the blind reader: he read the statements of part A3 at 15:16 PT, before his report on part A2 was written; he read the heads of `verify3.cpp` and `verify4.cpp` and the numbers for n = 5, which the statements allow; no given number is used.

## 4b. Part A4 (n = 9, 10, 11)

| file | md5 |
|---|---|
| `constructor_A4.md` | audited 131109257012d2b8af9584d3fd33230b; with errata abfead45df903f5014fa30eb9448ded1 |
| `audit_hostile_A4.md` | 66d83187e191dc4f0531a7ea819d7ce3 |
| `blind_statements_A4.md` | 0f28b995a778034e77cb085797948354 |
| `blind_reconstruction_A4.md` | 77093bd516fad25b8523231fa35f72bd |
| `code_A4/verify4.cpp`; `certs_n9.txt`, `certs_n10.txt`, `certs_n11.txt` | 5723086a9c3c30d2dfbb80a8496ecd47; 36926e2576c95f3f43c77f86450ac2a5, dbd90475fce1e8f2315a0efad1ad9768, 96e038e9b50420ef75dff25573b00f42 |
| `code_audit_A4/verify_certs4.py` | 2bc3408c9ab6d02ab282dbc89c7c0073 |

| Check | Time (PT) | Theorem | Lemma 1 | Propositions 2 and 3 |
|---|---|---|---|---|
| hostile audit | 15:37–15:52 | VALID for n = 9, 10, 11 | (from A3) | (from A3) |
| blind reconstruction | 15:37–16:33 | VALID, level 2 (the hints of part A3 had been opened) | (from A3) | (from A3) |

*What is new against part A3:* the numbers, and a sharper test of condition (S) for the high degrees. Section 3 of `constructor_A4.md` (where the method stops) is numerical evidence and is not on record.

| n | author: certificates, boxes, cells | audit, same certificates: boxes, boxes in the covering | blind reconstruction: own certificates |
|---|---|---|---|
| 9 | 226, 192 830, 396 316 | 37 004, 40 732 | 243 |
| 10 | 113, 94 613, 431 748 | 23 499, 36 520 | 253 |
| 11 | 114, 159 430, 507 982 | 29 499, 47 542 | 268 |

*Fixes:* text only; errata of `constructor_A4.md`.

*Third reading of the blind report:* The recorder read Sections 1–3 line by line. New against the report on part A3 are the use of |∇log h|² ≤ R²/h²−1 (1.1) and an upper bound for the mean of ρ^{n+2} (1.2), which is used only in the coverings for n = 11, 12; he derived (1.2), its monotonicity in r and R, the resulting bound for w₀/v₀³ and the supplement 1.3 (upper bound for R on a cell, with ½ ≤ q ≤ g_n) again and compared them with `bands.py`. The programs are those of part A3 (unchanged). All verifications and coverings were run again in a copy, with the same results. No gap was found.
1. Disclosure of the blind reader: at 16:20 PT he displayed the parameters (c₁,c₂,r,R) of the author's certificates for n = 12, not the multipliers; this led him to (1.2). No given number is used.

## 4c. Part A5 (n = 12)

| file | md5 |
|---|---|
| `constructor_A5.md` | audited 8c44184913a7e5593639cd4a8cc2593b; with errata 9d100fa1a571369ea4cf24e3a6cb7c13 |
| `audit_hostile_A5.md` | 6af37b1d5dfadc55f8246204c2d536ee |
| `blind_statements_A5.md` | e9cbb17786e8806014d668d8a010dcaf |
| `blind_reconstruction_A4.md` | 77093bd516fad25b8523231fa35f72bd |
| `code_A4/verify4.cpp`; `certs_n12.txt` | 5723086a9c3c30d2dfbb80a8496ecd47; 0a5eea65fff48f763726d399cffc3e79 |
| `code_audit_A4/verify_certs4.py` | 2bc3408c9ab6d02ab282dbc89c7c0073 |

| Check | Time (PT) | Theorem | Lemma 1 | Propositions 2 and 3 |
|---|---|---|---|---|
| hostile audit | 15:49–15:52 | VALID for n = 12 | (from A3) | (from A3) |
| blind reconstruction | 15:50–16:33 | VALID, level 2 (the hints of part A3 had been opened) | (from A3) | (from A3) |

*What is new against part A4:* only the numbers. The covering program is `code_A5/check_cover5.py`, that is `code_A2/check_cover.py` with the rounding step corrected.

| n | author: certificates, boxes, cells | audit, same certificates: boxes, boxes in the covering | blind reconstruction: own certificates |
|---|---|---|---|
| 12 | 128, 303 366, 586 863 | 47 771, 51 300 | 352 |

*Fixes:* text only; errata of `constructor_A5.md`.

*Third reading of the blind report:* see part A4; the report on part A4 contains n = 12 as well.

## 4d. Part A6 (n = 13)

| file | md5 |
|---|---|
| `constructor_A6.md` | audited 95985a7c76dc94fd19f52dfe8077a87a; with errata c4155fac0df2fdce14d15c45a5296aef |
| `audit_hostile_A6.md` | 0eaf68135740306fbe669dc8bbd50cd8 |
| `blind_statements_A6.md` | 915e97f34ba54f984a48b6c61e95ee53; `blind_hints_A6.md` 05656b9aba3e3f4c7484e83caf631a79 (as in `MAIN_READY_A6.txt`) |
| `blind_reconstruction_A6.md` | fb9934dd7bfc6ddd04e4f82fb84295f2 |
| `code_A6/verify6.cpp`, `check_cover6.py`, `certs_n13.txt` | 1372347507c5a7a3d33e549c98f04bf7, d5f5e55710341200dff120dd989ea746, 21f9b73122d277e51bb97901e922826a |
| `code_audit_A6/verify_certs6.py`, `verify_cover6.py` | 51ed3755aba507f7732f8ca93c30dcb8, 504b2b1e8d3e948a32869df8cc55aabb |

| Check | Time (PT) | Theorem 1⁗ (n = 13) | Lemma 2 | Proposition 2′ |
|---|---|---|---|---|
| hostile audit | 16:40–16:51 | VALID | VALID | VALID |
| blind reconstruction | 16:40–17:04 | VALID, level 2 (the hints of part A3 had been opened, those of part A6 not) | VALID, level 1 | not used there (own criterion, as for part A4) |

*What is new against part A5:* the means of ρⁿ and ρ^{n+2} are kept as parameters, and Lemma 2: means of ρ^{n−1}−r^{n−1} over spheres of every radius are nonnegative. Without the 111 certificates that use Lemma 2 the covering fails. Section 4 of `constructor_A6.md` (n ≥ 14) is evidence and is not on record.

| n | author: certificates, boxes, cells | audit, same certificates: boxes, boxes in the covering | blind reconstruction: own certificates |
|---|---|---|---|
| 13 | 237, 682 684, 789 609 | 96 586, 75 516 | 194 |

*Fixes:* errata of `constructor_A6.md`. One of them concerns a program: eight numbers were not read back exactly; with the exact numbers the output of the covering is the same.

*Third reading of the blind report:* The statements that the blind reader received agree with `constructor_A6.md` (Theorem 1⁗ and Lemma 2: the same class of bodies, the same normalization, the same conclusion). The recorder read Sections 1–4 line by line, derived the bound (2.1) for the mean of ρ^{n+2} again, and compared it with `bands.py` (functions `wmax_up`, `mend`) and the new function `cells_ad` of `verify3.py` with the text. The verification and the covering were run again in a copy, with the same results: 1 corner, 1 strip and 192 bands verified (2 144 133 cells for the bands), 1587 cells in the covering, none uncovered. No gap was found.
1. The two proofs for n = 13 differ more than those for n ≤ 12. The second one does not use Lemma 2 and does not use the numbers m₃, m₅, κ₀; it uses the sharper bound (2.1) in the covering. So the theorem for n = 13 does not depend on Lemma 2.
2. In 4 of 429 cases `mend` returns the upper end of the range of w₀/v₀³ rounded to a floating-point number. With the exact number the covering is complete as well (tested by the recorder).

## 5. Known and new

- *Known:* the local theorem (Alfonseca, Nazarov, Ryabogin and Yaskin 2021; not used); bounds of the section function in isotropic position (Hensley 1980 in substance); the multipliers of the spherical Radon transform. The inequality ⟨∇log ρ,∇log h⟩ ≥ 1−ρ/h is a direct consequence of polarity.
- *New as far as we can tell:* the theorem for each dimension of the table, and the method. Proposition 2 is a short consequence of convexity and may be known; no source was found. Searches: `audit_hostile_A.md`, Section 6 (11:54 PT), `audit_hostile_A2.md`, Section 5 (14:29 PT), and `blind_reconstruction_A3.md`, Section 6 (16:21 PT).

## 6. What stays open

Problem 5 for the n with 3 ≤ n < n₀ that are not in the table, for bodies without the symmetries and outside the neighbourhood of the ellipsoids described on the sheet N112. The hand-written part of the proof holds for every n ≥ 3; for a new dimension certificates have to be found. In the plane there are none, because Radon curves are solutions.

## 7. Record

- 22 December 2026, 15:36 PT: n = 6 on the sheet N112 (first subsection of "Our progress", 19 pages); `our_status`, `short_title`, `keywords` in the index; literature status (STILL OPEN), progress and result (partial) unchanged. On the sheet the list of the settled dimensions is defined by two LaTeX commands in the preamble; the table in the outline of the proof has one line for each dimension.
- 22 December 2026, 16:36 PT: n = 5, 7, 8, 9, 10, 11, 12 added on the sheet N112 (two commands in the preamble, table, one more inequality in the outline of the proof) and in the index; status unchanged (partial). The table on the sheet was compared with the outputs of the programs and with both sets of certificate files (`code_record/check_sheet_table.py`, output `check_sheet_table.txt`: all entries agree). The sentence on Problem 8 in item (viii) of the sheet was brought up to date (3 ≤ n ≤ 6).
- 22 December 2026, 17:15 PT: n = 13 added on the sheet N112 (two commands in the preamble, one line of the table, a paragraph "Two more facts for n = 13", two sentences on the second proof) and in the index; status unchanged (partial). The table on the sheet was compared again with the outputs and the certificate files (`code_record/check_sheet_table.txt`: all entries agree). The papers `busemann-petty-5`, `busemann-petty-8`, `busemann-petty-revolution`, `busemann-petty-high-dimensions` and `busemann-petty-5-certificates` now say that n = 13 is settled and refer to the sheet; none of them contains the proof for n = 13.

## Dated note, 2026-12-30 05:37 PT
Problem 5 of Busemann and Petty is solved in the literature for every n ≥ 3: S. Shao, arXiv:2612.41854v1 (submitted on 24 December 2026, 23:00 PT; unrefereed; computer-assisted), Theorem 1.1. Two readers of this project checked the proof independently, repaired one wrong constant (90 ≤ n ≤ 164) and, because the data of the computer tests are not public, the project proved n = 3, 4 and n ≥ 14 again with own certificates (`catalog/recheck/deep_check_N112_A.md`, `catalog/recheck/deep_check_N112_B.md`, `catalog/recheck/code_deep_check_N112_A/`). The theorem of this record (5 ≤ n ≤ 13, 22 December) is earlier, with another proof, and stays valid; it is still the proof with public data for these dimensions. The dimensions that it leaves open (n = 3, 4 and 14 ≤ n < n₀) are settled there. N112 is now listed as solved in the literature.

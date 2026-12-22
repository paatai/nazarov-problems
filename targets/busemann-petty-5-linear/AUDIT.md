Curated by Paata Ivanisvili

# AUDIT: target `busemann-petty-5-linear` (N112, the fifth Busemann–Petty problem in fixed dimensions; 22 December 2026, PT)

**On record:** Theorem (computer-assisted). For the dimensions n in the table "Dimensions" every convex body K = −K ⊂ ℝⁿ for which h_K(u)·|K∩u^⊥| does not depend on the unit vector u is an ellipsoid. No smoothness, further symmetry or closeness to an ellipsoid is assumed. N112 stays **partial**: with the result for n ≥ n₀ (`targets/volume-product-global/AUDIT.md`) the problem is open for the other n with 3 ≤ n < n₀.

## 1. Dimensions

This table is the only place in this file with the list of the settled dimensions.

| n | part | certificates | audit | second proof | on the sheet |
|---|---|---|---|---|---|
| 6 | A2 | 124 | VALID | VALID (level 2) | yes, 15:36 PT |

*Other parts of the target.*
- Part A (`constructor_A.md`): a second proof of the theorem for n ≥ n₀, with Propositions 2 and 3. Audit: VALID, text fixes (`audit_hostile_A.md`, 11:59 PT). Blind reconstruction, level 1: Propositions 2 and 3 VALID; Theorem 1 was optional there and was not reconstructed (`blind_reconstruction_A.md`, 12:22 PT). So this second proof is audited, but not verified in the sense of the project. The sheet does not use it; the theorem for n ≥ n₀ is on record from the other target.
- Part A3 (more dimensions): audit VALID (`audit_hostile_A3.md`, 15:20 PT); the blind reconstruction is not finished. Not on record yet.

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

## 5. Known and new

- *Known:* the local theorem (Alfonseca, Nazarov, Ryabogin and Yaskin 2021; not used); bounds of the section function in isotropic position (Hensley 1980 in substance); the multipliers of the spherical Radon transform. The inequality ⟨∇log ρ,∇log h⟩ ≥ 1−ρ/h is a direct consequence of polarity.
- *New as far as we can tell:* the theorem for each dimension of the table, and the method. Proposition 2 is a short consequence of convexity and may be known; no source was found. Searches: `audit_hostile_A.md`, Section 6 (11:54 PT), and `audit_hostile_A2.md`, Section 5 (14:29 PT).

## 6. What stays open

Problem 5 for the n with 3 ≤ n < n₀ that are not in the table, for bodies without the symmetries and outside the neighbourhood of the ellipsoids described on the sheet N112. The hand-written part of the proof holds for every n ≥ 3; for a new dimension certificates have to be found. In the plane there are none, because Radon curves are solutions.

## 7. Record

- 22 December 2026, 15:36 PT: n = 6 on the sheet N112 (first subsection of "Our progress", 19 pages); `our_status`, `short_title`, `keywords` in the index; literature status (STILL OPEN), progress and result (partial) unchanged. On the sheet the list of the settled dimensions is defined by two LaTeX commands in the preamble; the table in the outline of the proof has one line for each dimension.

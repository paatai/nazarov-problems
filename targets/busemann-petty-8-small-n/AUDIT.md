Curated by Paata Ivanisvili

# AUDIT: target `busemann-petty-8-small-n` (N113, the eighth Busemann–Petty problem in ℝ⁴; 22 December 2026, PT)

**Result on record.** Problem 8 of Busemann and Petty has a positive answer in ℝ⁴: every origin-symmetric convex body K ⊂ ℝ⁴ whose surface area measure has the density C·|K∩u^⊥|⁵ is an ellipsoid. No smoothness, no closeness to an ellipsoid. It follows from the affine isoperimetric inequality and from a new inequality for all bodies in isotropic position:

S(K)⁴(∫A_K⁴)⁵ ≥ 256π⁴|K|³(∫A_K⁵)⁴, with equality only for balls.

The proof of the inequality is computer-assisted (inequalities between explicit functions of one variable, proved in interval arithmetic). With `targets/volume-product-intersection-body` (n = 3) Problem 8 is answered completely in dimensions 3 and 4. N113 stays **partial**: open for n ≥ 5, for bodies without symmetries.

## 1. Files

| file | md5 |
|---|---|
| `constructor_A.md` | audited f05faaf7c57d12653b9513a79c62e834; with errata 8f197c9706f7af576f3c37f874a44ecb |
| `blind_statements_A.md` | 662b46981b4144406f7fd9837f4cdf35 |
| `audit_hostile_A.md` | e9e576651633293adc0df1bc5b78ecfa |
| `blind_reconstruction_A.md` | final version, 12:17 PT: 02850a7242cf0ec2025a4d74536b8689; read by the recorder in the version of 12:00 PT, adcda253ae2069e5faaf23d2cfdfd73c, and compared with the final one: only layout, tests, literature and Section 9 were changed or added |
| `code_A/p8_n4.py`, `verify_n4.py`, `p8_n4_certificates.json` | b1e26310df06b54ad71a7f3aa8b02382, 762ca61baf2c87ecccb73434782a3934, 41d92b433351bce90df4748396765a5a |
| `code_audit_A/verify.cpp`, `verify.txt` | a95c7bc092dd1e0768e97cd50341136d, e730ab479907e4660a2f9b84f573f1cc |
| `code_blind_A/verify_certificate.py`, `certificate_short.json` | a1832c59717b5d94a120824665751de1, b91ef29560b5a1c391b64256e1d2054f |
| `code_record/check_sheet.cpp`, `sheet_tables.py`, `check_sheet.txt` | 3585a49d24aaccad0a5e464cd94fc665, 2509d32e370d97ea784e8af66577e9b7, 777c40da12d9fec57b8392032d9d5f02 |
| `code_record/sheet_steps4.py`, `sheet_steps4.txt` | 75bf53d9b069c5a4f3aba5d51e0ce1f6, 995937e865e4995636f6d73666c7ba7a |

`SKETCH.md`, `MAIN_READY.txt` and `code_A2/` are plans and work in progress; nothing of them is on record.

## 2. Verdicts

| Check | Time (PT) | Verdict |
|---|---|---|
| hostile audit A | 11:35–12:05 | Proposition 1, Lemmas 1–5 and the reduction (all n ≥ 3), Proposition 6, Theorem B and Theorem A (n = 4) VALID; no gap. Five fixes: two credits, three of wording |
| blind reconstruction A, level 1 | 11:35–12:17 | Proposition 1, Theorem B and Theorem A VALID, with an own proof of Theorem B and own certificates |

**The two proofs of Theorem B.** Both use isotropic position (ρ⁶ has no part of degree 2), the lower bound of the surface area by the Dirichlet integral of a function of ρ with the spectral gap 24, and the factors ±1/(k+1) of the mean over great spheres; both reduce the inequality to the law of ρ.
- *Constructor:* J ≤ C·E(a−1)² with one constant, and the moments of ρ up to order 44, which are bounded because the marginals have concave cube roots; 25 cells in λ.
- *Blind reconstruction:* only the two moment conditions Eρ³ = 1, Eρ⁶ = λEρ⁴, but a sharper bound for J by two-point laws; 20 cells; all numbers are printed as short decimals.

**Computations.** Every program below proves all inequalities on whole intervals, not only on grids, and the cells cover the whole range of λ.

| certificates | program | intervals |
|---|---|---|
| constructor | `code_A/p8_n4.py` (ball arithmetic, Taylor forms) | 10010 |
| | `code_A/verify_n4.py` (other arithmetic, no Taylor forms) | 290391 |
| | `code_audit_A/verify.cpp` (own code of the audit) | 2948 |
| blind reconstruction | `code_blind_A/verify_certificate.py` (ball arithmetic) | 48903 |
| | `code_record/check_tables.cpp` (own code of the recorder; reads the tables printed in the report) | 4085 |
| tables on the sheet | `code_record/check_sheet.cpp` (reads the tables from the LaTeX source of the sheet) | 4073 |

**Fixes.** All five are listed in the section "Errata after the audit" at the end of `constructor_A.md` and are met by the text of the sheet.

## 3. What is on the sheet N113

Theorems 1 and 2 are now stated for n = 3 and n = 4 together. The proof of Theorem 1 from Theorem 2 is written for every n. The proof of Theorem 2 for n = 3 is unchanged. For n = 4 the sheet has a complete proof with two tables of 20 rows. It is the proof of the blind reconstruction with these changes by the recorder: the bound J ≤ j(z)E(Z−1)² is taken from `constructor_A.md`, Lemma 5 (shorter); the numbers z, T and κ (on the sheet τ) are defined by formulas and not rounded, so three columns are not needed; the smallest values of F are not printed.

*Third reading (recorder; also the author of the hostile audit).* Every step of the proof on the sheet was derived again, and the printed tables were proved by own code. `code_record/sheet_steps4.py` evaluates each formula (13)–(17) of the sheet for 120 bodies in isotropic position and for 484 random laws in all cells, and tests Step 4 with 20000 random distributions: no failure (floating point, evidence only).

## 4. Known and new

- *Known:* the affine isoperimetric inequality (Proposition 1); the isotropic position in this problem (Alfonseca, Nazarov, Ryabogin and Yaskin 2021); bounds of the section function in isotropic position (Hensley 1980 in substance); the local theorem for Problem 8 (2021).
- *New as far as we can tell:* Problem 8 in ℝ⁴ and the inequality. Search: `../volume-product-intersection-body/AUDIT.md`, Section 5 (same day, all dimensions), and `audit_hostile_A.md`, Section 4.

## 5. What stays open

1. Problem 8 for n ≥ 5, for bodies without symmetries. For a given n it is enough to prove S(K)ⁿ(∫A_Kⁿ)^{n+1} ≥ n^{n+1}κ_n²|K|^{n−1}(∫A_K^{n+1})ⁿ in isotropic position, with equality only for balls. The proof for n = 4 does not extend to n = 5 as it stands (far points of ρ; floating point).
2. Problem 5 for n ≥ 3; the method gives nothing for it.

## 6. Record

- 22 December 2026, 12:11 PT: n = 4 on the sheet N113 (11 pages); `our_status`, `short_title` and `target` in the index; progress and result unchanged (partial); literature status unchanged (STILL OPEN).

## 7. Later results

- 22 December 2026, 12:29 PT: Problem 8 is answered also for all n ≥ n₀, with an absolute constant n₀ that is not computed (`targets/volume-product-global/AUDIT.md`, Section 9; Theorem 3 on the sheet N113). In this file "open for n ≥ 5" is to be read as "open for 5 ≤ n < n₀".

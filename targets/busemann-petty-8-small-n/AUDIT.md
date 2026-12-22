Curated by Paata Ivanisvili

# AUDIT: target `busemann-petty-8-small-n` (N113, the eighth Busemann–Petty problem in ℝ⁴ and ℝ⁵; 22 December 2026, PT)

**Results on record.** Part A2 (Section 8): Problem 8 of Busemann and Petty has a positive answer in ℝ⁵. Part A (Sections 1–6): it has a positive answer in ℝ⁴: every origin-symmetric convex body K ⊂ ℝ⁴ whose surface area measure has the density C·|K∩u^⊥|⁵ is an ellipsoid. No smoothness, no closeness to an ellipsoid. It follows from the affine isoperimetric inequality and from a new inequality for all bodies in isotropic position:

S(K)⁴(∫A_K⁴)⁵ ≥ 256π⁴|K|³(∫A_K⁵)⁴, with equality only for balls.

The proof of the inequality is computer-assisted (inequalities between explicit functions of one variable, proved in interval arithmetic). With `targets/volume-product-intersection-body` (n = 3) Problem 8 is answered completely in dimensions 3 and 4. N113 stays **partial**: open for 6 ≤ n < n₀, for bodies without symmetries (n ≥ n₀: Section 7).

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

`SKETCH.md`, `MAIN_READY*.txt` and `code_A3/` are plans and work in progress; nothing of them is on record.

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

## 8. Part A2: the eighth problem in ℝ⁵

**Theorem A₅.** Every origin-symmetric convex body K ⊂ ℝ⁵ whose surface area measure has the density C·|K∩u^⊥|⁶ is an ellipsoid. No smoothness, no closeness to an ellipsoid.
**Theorem B₅.** For every isotropic origin-symmetric convex body K ⊂ ℝ⁵ with Eρ⁴ = 1: V/v−1 ≥ E Γ(a,h/N^{1/5}), with equality only for the ball. **Proposition 2.** For solutions the opposite inequality holds, in every dimension n ≥ 3 and in every position. (Notation: `constructor_A2.md`, Section 1.)

### 8.1. Files

| file | md5 |
|---|---|
| `constructor_A2.md` | audited 58cf19c72d809974d9a1db47a2c362f4; with errata 40676a8040e244cf8e757c2d3b7e1b64 |
| `blind_statements_A2.md` | 4cd1620964c36154a53a09f23c1eb2f3 |
| `audit_hostile_A2.md` | d4a0dcac7277d0283205418b07445a7f |
| `blind_reconstruction_A2.md` (final version, 14:18 PT) | 485341d6f96a7f74ef94c6a53792c5e9 |
| `code_A2/p8_n.py`, `verify_n5.py`, `p8_n5_certificates.json` | 7dac88ae13d726f94cde91e817e1ac77, de1d52f75ed9a4d8d2d502238acd8e49, b4985e84ab4342300f3ec0798110c95a |
| `code_audit_A2/verify5.cpp`, `convert5.py`, `verify5.txt` | c32e1b0a55df56392e301c9da34ac856, 60064ff3af68156ad0bec525dca4fa11, 0ae8890df893e51a99d7f0228da84cf5 |
| `code_blind_A2/verify5.cpp`, `verify5.py`, `certificate5.json` | 527a5171a3daf333a484dbd3fecf91ac, 8faedf140be659d69c66a8434a6afebc, 01d3da94fcac47f944c47bcac71b9502 |

### 8.2. Verdicts

| Check | Time (PT) | Verdict |
|---|---|---|
| hostile audit A2 | 13:33–13:49 | Proposition 2, Lemmas 6–8, Sections 5, 6, the computation, Theorems B₅ and A₅ VALID; no gap. Six fixes of wording |
| blind reconstruction A2, level 1 | 13:32–14:18 | Proposition 2, Theorem B₅ and Theorem A₅ PROVED, with another proof of Proposition 2 and of Theorem B₅ and an own certificate |

**The two proofs of Theorem B₅.** In both a large central section forces a large support function in the same direction (comparison with truncated cones), the surface area is bounded from below by a Dirichlet integral with the spectral gap 28, and everything is reduced to the law of ρ in cells.
- *Constructor:* parameters λ, N; many moments of ρ; near the ball a splitting of ρ at 3/2 with the Faber–Krahn inequality; one region and 203 cells.
- *Blind reconstruction:* parameters λ, N and the inradius r₀; a slab lemma for small r₀; no Faber–Krahn inequality, no moments except Eρ⁴, Eρ⁵, Eρ⁷; 464 cells.

**Computations** (every program proves its inequalities on whole intervals and checks the covering).

| certificate | program | remark |
|---|---|---|
| constructor | `code_A2/p8_n.py` | ball arithmetic; (4.1) in double precision with margins |
| | `code_A2/verify_n5.py` | numpy interval arithmetic; (4.1) in double precision with margins |
| | `code_audit_A2/verify5.cpp` | own code of the audit; everything in interval arithmetic, (4.1) for all a and x; 235 of 235 entries |
| blind reconstruction | `code_blind_A2/verify5.cpp` | own interval arithmetic, 577718 boxes |
| | `code_blind_A2/verify5.py` | other method: polynomials in (r_a+x)^{1/2}, ball arithmetic |

*Third reading.* The recorder (author of the audits A and A2) read the blind reconstruction completely, checked its Sections 1 and 3–7 step by step, and compared the final version with the first one. He did not write a program for its certificate. The outline on the sheet was written by him from `constructor_A2.md`; the proof of (B) there is that of Proposition 2.

### 8.3. Known and new

New as far as we can tell: Theorems A₅, B₅ and Proposition 2 (searches: `audit_hostile_A2.md`, Section 5; `blind_reconstruction_A2.md`, Section 11). Known: the local theorem for all n ≥ 3 (Alfonseca, Nazarov, Ryabogin, Yaskin 2021).

### 8.4. What stays open

Problem 8 for 6 ≤ n < n₀, for bodies without symmetries. The method does not close for n = 6 as it stands (floating point). In all tests E Γ is negative for isotropic bodies, except for tiny values near the ball; so the inequality itself has much room.
A further proof for n = 3, 4, 5 is in `../busemann-petty-8-dim-n`; it has not been checked at the time of this record.

### 8.5. Record

22 December 2026, 14:20 PT. Sheet N113 (14 pages): Theorem 1 is now stated for n = 3, 4, 5; new subsection "Dimension five" (Theorem 4, proof of Theorem 1 for n = 5, outline of the proof of Theorem 4, how it was checked); head, credits, "Still open" and the note on the paper brought up to date. Sheet N112: one sentence in item (viii). `catalog/openness/D_convex.md` (one line), `/tmp/coord/log/N113.md`, `/tmp/coord/progress/N113.md`, `/tmp/coord/yaml/N113.yaml`. Progress and result unchanged (partial); literature status unchanged.

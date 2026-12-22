Curated by Paata Ivanisvili

# AUDIT — target `nodal-large-components` (N091; third run; 22 December 2026, PT)

**Question.** F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, ICM 2010, Question 6.2: estimate the mean number of nodal components of the Gaussian spherical harmonic f_n whose diameter is much bigger than 1/n, for instance comparable to n^{−α}, 0 < α < 1. The planar form is Question 3 of M. Sodin's lecture notes (2016), Section 1.5.

## Verdict (22 December 2026, 01:40 PT): VERIFIED — partial answer: a power saving over the bound from the nodal length
**Theorem 1.** (E N_R(f_n;u)²)^{1/2} ≤ C n²R^{−1−c} for all n ≥ 1, 1 ≤ R ≤ πn and all levels u; C and c > 0 absolute. So the mean number of nodal components of diameter ≥ n^{−α} is ≤ C n^{1+α−c(1−α)}.
**Theorem 2.** For isotropic planar Gaussian fields with spectral measure in an annulus {a ≤ |ω| ≤ b}, a > 0 (random plane wave included), at every level: E M_R² ≤ C R^{2−2c}, M_R the largest number of non-overlapping level arcs of span R that start in the disc of radius R.
**Corollary 3** (components, short arcs, unbounded components) and **Proposition 4** (dichotomy; what a lower bound needs).
Both checks have passed, with two different proofs. N091 is **partial**; literature status STILL OPEN.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | efbfffb5bbfb4a27d8b4d9835ca02b25 (audited); 6fba941d597d2fa3b827698840f44862 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 78a48aa0a5e779570c72242cf122f8fe | hostile audit |
| `blind_statements_A.md` | 8f7bde4773eaf3a5ab4d1553f14fd542 | statements given to the blind reconstruction |
| `blind_reconstruction_A.md` | b107b82315c31ee4194760a8a8ca033c | blind reconstruction, level 1, final version (01:11 PT) |
| `lead_variance.md` | 3552d88138d15edde0dda1b37d649452 | audited on 22 December: `audit_lead_variance.md`; see "Lead" |

`code_audit_A/`, `code_record/`: numerical tests, not used in any proof.

## Checks
- **Hostile audit A** (00:13–00:57 PT). Theorems 1, 2, Corollary 3, Proposition 4 and all lemmas VALID; no gap. Fixes F1–F7 concern novelty, credit and wording. F1: at a fixed level u ≠ 0 a power gain was known in substance (Muirhead 2023, Example 3.9).
- **Blind reconstruction A** (level 1, from the statements only; route on file 01:00 PT, complete proofs 01:11 PT). All statements VALID, complete proofs, no correction.
- **Third reading** (01:26–01:37 PT) by the recorder, who is the author of the hostile audit and opened the blind report after his verdict was final. The blind proofs were read line by line; no gap. They are independent of the first proof: 7-word sequences common to both texts are standard phrases only, and every technical step is different (next table). Tests: `code_record/check_blind_facts.py` (Legendre estimates (a), (b); the operator norm of Lemma 2.2 on the sphere and in the plane, norm·ℓ/M ≤ 2; the final recursion).

| Step | `constructor_A.md` | `blind_reconstruction_A.md` |
|---|---|---|
| Decorrelation of averages | trigonometric polynomials and Nikolskii's inequality, spectral measure of the observable | norm of an averaged projection in one variable (Lemmas 2.1, 2.2) |
| Gain | second moments, dichotomy over k scales, "efficient" arcs | density Λ_r and second moment A_r, two coupled recursions |
| Isotropy | piercing lemma (Helly), sum over directions | arcs with separated directions are disjoint after cutting the ends |
| Sphere | comparison with the plane up to n^{1/400} wavelengths, exponent c/400 | directly, with estimates for Legendre functions, same method as in the plane |
| Proposition 4 | two separating curves of opposite signs | a component of the nodal set separates; c_0 = 1 |

## What was checked twice and what once
| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorems 1, 2, Corollary 3 (a), (c) | VALID | VALID, own proof | (1), (2) |
| Corollary 3 (b) (short arcs) | VALID | VALID | no (used for (c)) |
| Proposition 4 with an absolute c_0 | VALID | VALID | (3) |
| Proposition 4 with c_0 = 1 | checked in the third reading | proved | (3) |
| Theorem 2 for arcs on the sphere, 1 ≤ R ≤ κ_0n | checked in the third reading | proved | no |
| Fixed u ≠ 0: density ≤ C_{u,ε}R^{−3/2+ε} for the plane wave | derived in the audit, Section 3, from Muirhead's Example 3.9 | not covered | "Previous results" |
| Remark 10.4 of `constructor_A.md` (fields without a spectral gap) | not proved | not covered | no |

## Fixes
F1–F6 of `audit_hostile_A.md`: listed as errata at the end of `constructor_A.md`; applied on the sheet. F7 (a sentence on Vernotte's theorem on the old sheet): applied.

## Known and new
- New as far as we can tell: Theorems 1 and 2 and Corollary 3 for the nodal set (u = 0) and uniformly in u. Searches of 21–22 December 2026: arXiv listings, works citing the main sources, web, HAL, Zenodo and DataCite.
- Known: the length bound (Nazarov–Sodin 2010); fixed levels u ≠ 0 (Muirhead 2023; Muirhead–Wigman 2025); one-arm bounds for positively correlated fields with fast decay (Beffara–Gayet 2017); superlinear length of long nodal lines, in probability, for fields with fast decay (Vernotte 2024); the principle "no straight runs, dimension > 1" (Aizenman–Burchard 1999); the order 1/ℓ of the variance of averages of one fixed observable (Gass–Peccati–Stecconi 2026, Beliaev–Hegde 2026).

## Open
The order of M_α(n) (conjecturally n^{2α+o(1)}); every nontrivial lower bound; a realistic exponent; boundedness of the nodal lines of the random plane wave (N225, Question 5).

## Lead (audited; recorded in `targets/nodal-variance-cubic/AUDIT.md`)
`lead_variance.md`: the decorrelation lemma, applied scale by scale, gives for the number of level components Var ≤ CR³ for the random plane wave and Var ≤ Cn³ on the sphere at every level, Var ≤ Cn^{8/3} for nodal components on the sphere, and the exact asymptotics (8/3)(ℓμ′(ℓ))²R³ in the plane. Audit (`audit_lead_variance.md`, 22 December 2026): all four claims VALID, the last one after a fix of two lines (it is Theorem 1 (c) of `targets/level-count-clt`). For nodal components the exponent has been improved to 5/2, on the sphere and in the plane, with two independent proofs; on the sheets N096, N225, N088 and N094 since 02:59 PT.
Theorem 2 of this target, and on the sphere its form (7.3) in `blind_reconstruction_A.md`, enter there once: they lower the exponent 5/2 to 5/2 − c.

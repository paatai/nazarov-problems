Curated by Paata Ivanisvili

# AUDIT — target `a1-weak-type-exact` (problem N027, source (b); version 2, 30 December 2026, 01:01 PT; version 1: 29 December 2026, 21:49 PT)

**Subject.** Nazarov, Reznikov, Vasyunin and Volberg (Anal. PDE 11 (2018), arXiv:1612.03958, §3.2) want "to find the function 𝐁, as it was done in the unweighted case, and then to find the constant we are interested in: C(Q)", and write: "for now this task is too difficult for us". Known before in this project: a supersolution of the sharp size and C(Q)/(Q log Q) → 4/(8−e) (target `weak-type-supersolution`).

## Verdict (hostile audits and blind reconstructions finished)

| Claim of the target | Hostile audit | Blind reconstruction | Theorem of the sheet / paper |
|---|---|---|---|
| 1. Values on a part of the domain | auditor 1: VALID | reader 1: PROVED | 2 / 1.5 |
| 2(a) C(Q) > 2Q; 2(b), (c) Q → 1, K_d²/6, the limit F* | auditor 2: VALID | reader 2: PROVED (upper bounds written before the level 2 hints were opened, his Section 2.10) | 3(a), (b) / 1.6(a), (b), 7.1 |
| 3. All finite trees: r, U*, C* = lim r | auditor 1: VALID WITH FIXES (Issue 1) | reader 1: PROVED | 1 / 1.1, 1.2 |
| 4. Size of C*(Q) | auditor 1: VALID | reader 1: PROVED | 1 / 1.3 |
| 5. d → ∞, strict inequality | auditor 1: VALID | reader 1: PROVED in a stronger form | 1(v) / 1.4 |
| 6. Reduction to two variables | auditor 1: last statement FALSE (Issue 2), corrected | reader 1: PROVED with the same correction | 4 / 2.7 |
| 7. Boundary value problem | auditor 2: VALID WITH FIXES (Issue 4) | reader 2: PROVED, with the constant 1/6 | 9 / 1.11 |
| 8. Q → ∞ for d ≥ 2 | auditor 2: VALID | reader 2: PROVED | 3(c) / 1.6(c) |
| 9(a), (b). Second-order term, not definable | auditor 2: VALID | reader 2: PROVED | 10(a), (b) / 1.12(a), (b) |
| 9(c), sentence on formulas | auditor 2: VALID WITH FIXES (Issues 1 to 3) | reader 2: PROVED, remark on the wording | 10(c) and the text after it / 1.12(c) |
| R1–R6. Least solution ordered by the slope, recursion | auditor 3: VALID; wording and Proposition 13(a) corrected (Issues 1 to 4) | reader 3: PROVED | 5 / 1.7 |
| C(Q) for every given Q (`a1-weak-type-constant/constructor_A.md`, Theorem 1, Corollaries 2 to 4) | auditor of the constant: VALID (all d, both classes) | reader of the constant: PROVED, other method; Theorem 5(b) taken as given | 6 / 1.8 |
| Finite certificates, d = 1 (`constructor_D.md`, D1) | auditor of D and F: VALID | reader of D and F: PROVED | 7(a), (b) / 1.9(a), (b) |
| Bounds from one concave function, d = 1 (`constructor_F.md`, F1, F2) and table | auditor of D and F: VALID; table for Q = 1.05, 1.1 VALID WITH FIXES (Issue 2) | reader of D and F: PROVED (the table is not a claim for him) | 7(c) and table / 1.9(c), (d), Section 11 |
| Theorem E, characterization of C(Q) by one concave function (`n027_DF_audit_hostile.md`, Section 4) | auditor of E (constructor D of this target): VALID WITH FIXES; uniqueness is his own proof | reader of E: PROVED, level 1 (existence, formula, converse; own methods) (md5 4a991b1ae125daaab10c71e106d00e60) (uniqueness is not a claim for him) | 8 / 1.10 |

md5: `constructor_A.md` 0c3d8e5800be88e3bac03ccf0780caea; `constructor_A_recursion_v1.md` 84b318aac41d232d4d925b9244436b10 (the version that audit 3 and blind reader 3 read; the later `constructor_A_recursion.md` 163c86f4e60fcff6930bf70b7c695b35 has in addition Theorems 15 to 18, of which the auditor of the constant checked 15, 17(b), 18(b)); audits 1, 2, 3: cea5246a9b2c73904745c725a0809de9, 2508433d79d6cac953a05797c261261a, 8e40dc14d358722d26d69370d8dfd92f; blind reports 1, 2, 3: f23e679238cd06189eeb964fac9273da, 339124a77872f381e92b6b5bb1938268 (final), da78a078ac6414498580c85a627982b2.

Target `a1-weak-type-constant`: `constructor_A.md` e282ed41e5acb640212ced75abb872c3, `constructor_A_errata.md` 44337d6fa4771276d483718796e1b20a, `constructor_D.md` 0e8132abe69f0212b3bb00c60b8b11d2, `constructor_F.md` f1662a559766170d818ee1737033aa76; `n027_constant_audit_hostile.md` d12929f9d18c7475c3ea4a372321d58b, `n027_constant_blind_reconstruction.md` 74a432810e65c44126e2e7aab0ae9026, `n027_DF_audit_hostile.md` c3f9c93e4af60ec870e4886371fb20bb, `n027_DF_blind_reconstruction.md` 1dd290329c4c91145f0f7b78062d9fb9, `n027_E_audit_hostile.md` c3ac22abe0461fd0a4966a2d1507fc9f, `blind_reconstruction_E.md` (copy of `n027_E_blind_reconstruction.md`) 4a991b1ae125daaab10c71e106d00e60.

## Corrections and where they are carried out

| Correction | Sheet | Paper |
|---|---|---|
| Audit 1, Issue 1: the minimum in the formula for U* (convexity in t) | not needed there | proof of Proposition 4.12, by a direct computation of blind reader 1 |
| Audit 1, Issue 2 = blind reader 1, 21.3, 21.4: condition g(b,b) ≥ 0 for b ≥ 2 | Proposition 4 | Proposition 2.7 |
| Audit 1, Issue 3: arbitrary weights | – | Remark 2.2 |
| Audit 1, Issue 4: x₃ = \|x₁\|x₅ | Theorem 2(c) | Theorem 1.5(c) |
| Audit 1, Issue 5: digits of C*(Q) | new values | Section 11 |
| Audit 1, Issue 7: the commented-out lemma in the source file | credit | Section 1.9 |
| Audit 2, Issue 1: integrals and solutions with parameters are not covered | text after Theorem 10 | text after Theorem 1.12 |
| Audit 2, Issue 2: "infinitely many pieces" | text after Theorem 10 | text after Theorem 1.12 |
| Audit 2, Issue 3: 𝐁* is not given by such formulas either | Theorem 10(c) | Theorem 1.12(c), with proof |
| Audit 2, Issue 4: link with the function on Ω | Theorem 9 | Lemma 9.2 |
| Audit 2, Issues 5, 6 | – | 5 not needed (other proof); 6: Remark 2.2, Sections 7.5 and 8.1 |
| Audit 2, Issue 7: credit for dyadic against continuous problems | credits | Section 1.9 |
| Audit 3, Issue 1: the order alone does not determine the family | after Theorem 5 | Remark 2.9 |
| Audit 3, Issues 2, 3: Proposition 13(a), Corollary 12 | not used | not used |
| Audit 3, Issue 4: K steps | Theorem 5(b) | Theorem 1.7(b), other proof |
| Constant: nothing is claimed about the best power (errata); "can be computed" is a statement about functions on the plane (blind reader) | after Theorem 6 | after Theorem 1.8 |
| Equality of the two classes of multipliers for d = 1 (N026) | after Theorem 7 | after Theorem 1.9 |
| D and F, Issue 1: moving b₊ | – | proof of Theorem 1.9(a), (iii) |
| D and F, Issue 2: Q = 1.05 and 1.1 | text after the table | Section 11 |
| D and F, Issues 3, 4, 5: F1 is a criterion; condition only where the slope changes; why finite data prove C(Q) > c | Theorem 7(c), text after it | after Theorem 1.9 |
| E, Issues 1, 5, 6: admissible slopes; negative coordinates; θ < 1 | – | Section 2.10, Steps 1, 3, 4 |
| E, Issues 2, 3: derivative of λ; uniqueness of φ | outline | Section 2.10, Steps 6, 7 |
| E, Issue 7: the formula alone is an identity | comment after the theorem | end of Section 2.10 |

## Proofs in the paper that are not those of the constructor

- From blind reader 1: Theorem 1.3 (Section 5), Lemmas 4.2 and 4.3 (comparison, boundedness of r), strict inequality in Theorem 1.5(b), monotonicity of μ in Proposition 4.12, convexity of r (Lemma 6.1), Theorem 1.4(b) (Sections 6.3 to 6.5, except Lemma 6.7).
- From blind reader 2: Theorem 1.12(a), (b) (Section 10). The statement on U^loc after Theorem 1.12 uses the constructor's estimate (9.3).
- From auditor 2: Theorem 1.12(c); the link in Lemma 9.2.
- Theorem 1.8: barrier proof of the constructor with the shorter Step 3 of the auditor (his Section 3.1); Lemma 2.11 from Section 5 of the reader. Theorem 1.9: constructors D and F. Section 2.10: auditor of D and F; the line on λ′ and the uniqueness: auditor of E.
- By the integrator: Lemma 6.7; Proposition 2.7 for all d and both classes; K steps in Theorem 1.7(b); the common form of Section 8 for all d ≥ 1; the use of Lemmas 2.4 and 2.5 (one jump) in Sections 6 and 10. Nobody else has read these parts. The list is also in `paper/a1-weak-type-exact/STATUS.md`.

## What is still missing in the checks

1. Nothing for the theorems of the sheet; a second proof for the four small points named in Section 3.3 of the sheet.
2. A paper audit.
3. The integrator was hostile auditor 1 (Claims 1, 3, 4, 5, 6). He read the blind reports 1 (Sections 2, 8, 10 to 12, 16 to 19) and 2 (Section 1), the recursion file (Sections 2 and 3) and Sections 8.1 to 8.8 of the constructor's text while writing, and found no error in them. For Claims 1, 3, 4, 5, 6 he is not an independent third reader.

4. Sections 2.7 to 2.10 of the paper, as written, were read by nobody but the integrator.
5. The lattice values behind the table come from one program, except for Q = 2, where the auditor of D and F has an independent one.
6. The uniqueness of φ was proved by the auditor of E and checked by the integrator only.

## What the integrator checked for version 2

Theorem 6: both proofs, line by line. Theorem 7 and Theorem E (existence, converse, uniqueness): with the authors' texts open, while writing Sections 2.8 to 2.10; no gap found beyond the issues of the audits. Table: hypotheses of 7(c) with an own exact program for all seven files (`work/num/own_check_F2.py`), rerun of `lowcert.cpp` for Q = 2. Not checked: formula (11), `constructor_A_finite.md`, `constructor_D2.md`, `constructor_D3.md`, `constructor_E.md`, `constructor_G.md`.

## Known and new

Known: the unweighted function (the source; Osękowski independently); the order Q log Q of C(Q) (Lerner, Ombrosi and Pérez; Osękowski; Ivanisvili and Volberg); that dyadic and continuous extremal problems can have different Bellman functions (Slavin and Vasyunin for BMO; Nazarov, Vasyunin and Volberg, arXiv:2204.01336, for the dyadic square function, with jumps of the derivative at a dense set); iteration for quasi-variational inequalities in impulse control (Bensoussan and Lions; Hanouzet and Joly). The TeX file of arXiv:1612.03958 contains, commented out, the values for x₃ = |x₁|x₅ and the upper bound in Theorem 1.5(a). The limit 4/(8−e) is of 22 December 2026 (this project).
New as far as we can tell: all other statements. The searches of the constructor and of the auditors found nothing; they were short.

## Status of N027

Decided by a status panel and not by this record. The reasons on both sides are in `SHEET_READY.txt`.

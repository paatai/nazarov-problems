Curated by Paata Ivanisvili

# AUDIT — target `a1-weak-type-exact` (problem N027, source (b); version 3, 30 December 2026, 05:16 PT; version 2: 30 December, 01:01 PT; version 1: 29 December, 21:49 PT)

**Subject.** Nazarov, Reznikov, Vasyunin and Volberg (Anal. PDE 11 (2018), arXiv:1612.03958, §3.2) want "to find the function 𝐁, as it was done in the unweighted case, and then to find the constant we are interested in: C(Q)", and write: "for now this task is too difficult for us". Known before in this project: a supersolution of the sharp size and C(Q)/(Q log Q) → 4/(8−e) (target `weak-type-supersolution`).

## Verdict (hostile audits and blind reconstructions finished)

| Claim of the target | Hostile audit | Blind reconstruction | Theorem of the sheet / paper |
|---|---|---|---|
| 1. Values on a part of the domain | auditor 1: VALID | reader 1: PROVED | 2 / 1.5 |
| 2(a) C(Q) > 2Q; 2(b), (c) Q → 1, K_d²/6, the limit F* | auditor 2: VALID | reader 2: PROVED (upper bounds written before the level 2 hints were opened, his Section 2.10) | 3(a), (b) / 1.6(a), (b), 8.1 |
| 3. All finite trees: r, U*, C* = lim r | auditor 1: VALID WITH FIXES (Issue 1) | reader 1: PROVED | 1 / 1.1, 1.2 |
| 4. Size of C*(Q) | auditor 1: VALID | reader 1: PROVED | 1 / 1.3 |
| 5. d → ∞, strict inequality | auditor 1: VALID | reader 1: PROVED in a stronger form | 1(v) / 1.4 |
| 6. Reduction to two variables | auditor 1: last statement FALSE (Issue 2), corrected | reader 1: PROVED with the same correction | 4 / 2.7 |
| 7. Boundary value problem | auditor 2: VALID WITH FIXES (Issue 4) | reader 2: PROVED, with the constant 1/6 | 10 / 1.12 |
| 8. Q → ∞ for d ≥ 2 | auditor 2: VALID | reader 2: PROVED | 3(c) / 1.6(c) |
| 9(a), (b). Second-order term, not definable | auditor 2: VALID | reader 2: PROVED | 11(a), (b) / 1.13(a), (b) |
| 9(c), sentence on formulas | auditor 2: VALID WITH FIXES (Issues 1 to 3) | reader 2: PROVED, remark on the wording | 11(c) and the text after it / 1.13(c) |
| R1–R6. Least solution ordered by the slope, recursion | auditor 3: VALID; wording and Proposition 13(a) corrected (Issues 1 to 4) | reader 3: PROVED | 5 / 1.7 |
| C(Q) for every given Q (`a1-weak-type-constant/constructor_A.md`, Theorem 1, Corollaries 2 to 4) | auditor of the constant: VALID (all d, both classes) | reader of the constant: PROVED, other method; Theorem 5(b) taken as given | 6 / 1.8 |
| Finite certificates, d = 1 (`constructor_D.md`, D1) | auditor of D and F: VALID | reader of D and F: PROVED | 7(a), (b) / 1.9(a), (b) |
| Bounds from one concave function, d = 1 (`constructor_F.md`, F1, F2) and table | auditor of D and F: VALID; table for Q = 1.05, 1.1 VALID WITH FIXES (Issue 2) | reader of D and F: PROVED (the table is not a claim for him) | 7(c) and table / 1.9(c), (d), Section 12 |
| Theorem E, characterization of C(Q) by one concave function (`n027_DF_audit_hostile.md`, Section 4) | auditor of E (constructor D of this target): VALID WITH FIXES; uniqueness is his own proof | reader of E: PROVED, level 1 (existence, formula, converse; own methods) (md5 4a991b1ae125daaab10c71e106d00e60) (uniqueness is not a claim for him) | 8 for d = 1 / 1.10 for d = 1 |
| S2, Theorem 1 (levels), every d (`n027_S2_audit_version.md`) | auditor S: VALID for the recursion with y = g_{n-1}(z₊); VALID WITH FIXES as a statement on all weights (Issue I1; Lemma A and its proof are his) | reader S: PROVED for the recursion, level 1, also with κ²/66 | 9(a) / 1.11(a), Lemma 3.2 (= Lemma A), Propositions 3.5, 3.6 |
| S2, Theorem 2 (corner), every d | auditor S: VALID | reader S: PROVED, level 1, other method | 9(b) / 1.11(b), Section 3.3 |
| S2, Proposition 3.1 (φ is a transform of the values of g on b = C) | auditor S: d = 1, VALID WITH FIXES (Issue I4) | reader S: PROVED for every d ≥ 1, level 1, with existence and uniqueness of φ | 8(a), (b) / 1.10(a), (b), Section 3.4 |
| Conversion lemma for finite certificates (`constructor_E.md`, Lemma 3) | auditor E2: VALID WITH FIXES (Issue 2) | reader of E1, E2: PROVED, also for the midpoint inequality | used in words only / Section 12 |
| Upper bounds C(3/2) ≤ 3.251067, C(2) ≤ 4.612177, C(3) ≤ 7.711651 | auditor E2: VALID (own program with ball arithmetic; the constructor's program in rational arithmetic) | **no**: the reader did not reproduce them | table after Theorem 7, with this remark / Section 12, "not proved in this paper" |

md5: `constructor_A.md` 0c3d8e5800be88e3bac03ccf0780caea; `constructor_A_recursion_v1.md` 84b318aac41d232d4d925b9244436b10 (the version that audit 3 and blind reader 3 read; the later `constructor_A_recursion.md` 163c86f4e60fcff6930bf70b7c695b35 has in addition Theorems 15 to 18, of which the auditor of the constant checked 15, 17(b), 18(b)); audits 1, 2, 3: cea5246a9b2c73904745c725a0809de9, 2508433d79d6cac953a05797c261261a, 8e40dc14d358722d26d69370d8dfd92f; blind reports 1, 2, 3: f23e679238cd06189eeb964fac9273da, 339124a77872f381e92b6b5bb1938268 (final), da78a078ac6414498580c85a627982b2.

Target `a1-weak-type-constant`: `constructor_A.md` e282ed41e5acb640212ced75abb872c3, `constructor_A_errata.md` 44337d6fa4771276d483718796e1b20a, `constructor_D.md` 0e8132abe69f0212b3bb00c60b8b11d2, `constructor_F.md` f1662a559766170d818ee1737033aa76; `n027_constant_audit_hostile.md` d12929f9d18c7475c3ea4a372321d58b, `n027_constant_blind_reconstruction.md` 74a432810e65c44126e2e7aab0ae9026, `n027_DF_audit_hostile.md` c3f9c93e4af60ec870e4886371fb20bb, `n027_DF_blind_reconstruction.md` 1dd290329c4c91145f0f7b78062d9fb9, `n027_E_audit_hostile.md` c3ac22abe0461fd0a4966a2d1507fc9f, `blind_reconstruction_E.md` (copy of `n027_E_blind_reconstruction.md`) 4a991b1ae125daaab10c71e106d00e60.

New in version 3: `n027_S2_audit_version.md` 985f87ba522633464f595b6261626cb2, `n027_S2_changes.md` b4f7b8e5bdb6b2502a1b0c67bc67c786, `n027_S_audit_hostile.md` 8d1f51836c7f724b28f2c5729c4ac1b7, `n027_S_blind_reconstruction.md` c7c2e129efce394d688ee0f9de53d48e, `n027_E2_audit_version.md` 54617a4c045d660a0a830b0d9a871d81, `n027_E2_audit_hostile.md` e6d76aeb3ca9b8d3dc6408abbe9bfbd6, `n027_E_cert_blind_reconstruction.md` f4dba3f2e5d8837ac7d7ceae24c55ed6.

## Corrections and where they are carried out

| Correction | Sheet | Paper |
|---|---|---|
| Audit 1, Issue 1: the minimum in the formula for U* (convexity in t) | not needed there | proof of Proposition 5.12, by a direct computation of blind reader 1 |
| Audit 1, Issue 2 = blind reader 1, 21.3, 21.4: condition g(b,b) ≥ 0 for b ≥ 2 | Proposition 4 | Proposition 2.7 |
| Audit 1, Issue 3: arbitrary weights | – | Remark 2.2 |
| Audit 1, Issue 4: x₃ = \|x₁\|x₅ | Theorem 2(c) | Theorem 1.5(c) |
| Audit 1, Issue 5: digits of C*(Q) | new values | Section 12 |
| Audit 1, Issue 7: the commented-out lemma in the source file | credit | Section 1.9 |
| Audit 2, Issue 1: integrals and solutions with parameters are not covered | text after Theorem 11 | text after Theorem 1.13 |
| Audit 2, Issue 2: "infinitely many pieces" | text after Theorem 11 | text after Theorem 1.13 |
| Audit 2, Issue 3: 𝐁* is not given by such formulas either | Theorem 11(c) | Theorem 1.13(c), with proof |
| Audit 2, Issue 4: link with the function on Ω | Theorem 10 | Lemma 10.2 |
| Audit 2, Issues 5, 6 | – | 5 not needed (other proof); 6: Remark 2.2, Sections 8.5 and 9.1 |
| Audit 2, Issue 7: credit for dyadic against continuous problems | credits | Section 1.9 |
| Audit 3, Issue 1: the order alone does not determine the family | after Theorem 5 | Remark 2.9 |
| Audit 3, Issues 2, 3: Proposition 13(a), Corollary 12 | not used | not used |
| Audit 3, Issue 4: K steps | Theorem 5(b) | Theorem 1.7(b), other proof |
| Constant: nothing is claimed about the best power (errata); "can be computed" is a statement about functions on the plane (blind reader) | after Theorem 6 | after Theorem 1.8 |
| Equality of the two classes of multipliers for d = 1 (N026) | after Theorem 7 | after Theorem 1.9 |
| D and F, Issue 1: moving b₊ | – | proof of Theorem 1.9(a), (iii) |
| D and F, Issue 2: Q = 1.05 and 1.1 | text after the table | Section 12 |
| D and F, Issues 3, 4, 5: F1 is a criterion; condition only where the slope changes; why finite data prove C(Q) > c | Theorem 7(c), text after it | after Theorem 1.9 |
| E, Issues 1, 2: admissible slopes; derivative of λ | outline | Section 2.10 |
| E, Issues 3, 5, 6: uniqueness of φ; negative coordinates; θ < 1 | outline | no longer needed: existence and uniqueness have the new proof of reader S, Section 3.4 (the old proof is in version 2) |
| E, Issue 7: the formula alone is an identity | comment after the theorem | comment after Theorem 1.10 |
| S, Issue I1: g_n is not the value for all weights with at most n increases of the infimum | Theorem 9(a) is stated for all step weights | Section 3.2: data of order ≤ n, Lemma 3.2 |
| S, Issues I2, I3, and the answer to question (c): numbers of Section 3.2 of S2; "no closed system" | not used; the sheet says that 9(a) does not decide whether C(Q) has a formula | the same, after Theorem 1.11 and in Section 12 |
| S, Issue I4: contact for b > C | not needed there | Lemma 3.12 |
| Blind reader of E: "averages" has three readings | Section 1, (e), formula (3): the midpoint inequality | Section 12 |

## Proofs in the paper that are not those of the constructor

- From blind reader 1: Theorem 1.3 (Section 6), Lemmas 5.2 and 5.3 (comparison, boundedness of r), strict inequality in Theorem 1.5(b), monotonicity of μ in Proposition 5.12, convexity of r (Lemma 7.1), Theorem 1.4(b) (Sections 7.3 to 7.5, except Lemma 7.7).
- From blind reader 2: Theorem 1.13(a), (b) (Section 11). The statement on U^loc after Theorem 1.13 uses the constructor's estimate (10.3).
- From auditor 2: Theorem 1.13(c); the link in Lemma 10.2.
- Theorem 1.8: barrier proof of the constructor with the shorter Step 3 of the auditor (his Section 3.1); Lemma 2.11 from Section 5 of the reader. Theorem 1.9: constructors D and F. Section 2.10: auditor of D and F; the line on λ′: auditor of E.
- Section 3 (Theorem 1.11 and the rest of Theorem 1.10): blind reader S, his Sections 1 to 5; Lemma 3.2 for n < ∞ from Lemma A of auditor S, with the iteration of reader S. By the integrator: the common form of Lemma 3.2 for n ≤ ∞ (the least function among all separately concave functions, for the true class of weights), the comparison C_{n−1} ≤ C_[n] ≤ C_n for step weights in Lemma 3.3(b) (stated by auditor S), and the remark that the converse part of Theorem 1.10 holds for every d with the proof for d = 1.
- By the integrator: Remark 2.15 (C(Q) is computable for rational Q); Lemma 7.7; Proposition 2.7 for all d and both classes; K steps in Theorem 1.7(b); the common form of Section 9 for all d ≥ 1; the use of Lemmas 2.4 and 2.5 (one jump) in Sections 7 and 11. Nobody else has read these parts. The list is also in `paper/a1-weak-type-exact/STATUS.md`.

## What is still missing in the checks

1. A second proof for the points named in Section 3.3 of the sheet: Theorem 11(c), Proposition 4 for d ≥ 2 or |ε| ≤ 1, the number K of steps in Theorem 5(b), Theorem 8 for d ≥ 2, the step from the recursion to all step weights in Theorem 9(a). A blind proof of the three upper bounds in the table. An audit of the remark on rational Q after Theorem 7.
2. A paper audit.
3. The integrator was hostile auditor 1 (Claims 1, 3, 4, 5, 6). He read the blind reports 1 (Sections 2, 8, 10 to 12, 16 to 19) and 2 (Section 1), the recursion file (Sections 2 and 3) and Sections 8.1 to 8.8 of the constructor's text while writing, and found no error in them. For Claims 1, 3, 4, 5, 6 he is not an independent third reader.

4. Sections 2.7 to 2.10 and Section 3 of the paper, as written, were read by nobody but the integrator.
5. The lattice values behind the table come from one program, except for Q = 2, where the auditor of D and F has an independent one.
6. The uniqueness of φ for d = 1 now has two proofs (auditor of E; blind reader S).

## What the integrator checked for version 2

Theorem 6: both proofs, line by line. Theorem 7 and Theorem E (existence, converse, uniqueness): with the authors' texts open, while writing Sections 2.8 to 2.10; no gap found beyond the issues of the audits. Table: hypotheses of 7(c) with an own exact program for all seven files (`work/num/own_check_F2.py`), rerun of `lowcert.cpp` for Q = 2. Not checked: formula (11), `constructor_A_finite.md`, `constructor_D2.md`, `constructor_D3.md`.

## What the integrator checked for version 3

Lemma A of auditor S (every d), the whole blind report S (Sections 1 to 5) and the converse part of Theorem E for every d: derived again line by line with the authors' texts open, while writing Section 3 of the paper; no gap found. The number 66 in place of 486 was recomputed. The conversion lemma of constructor E: read and derived again. The three upper bounds: only the audit report was read, no program was run. S2 itself: Sections 0, 1 were read; its proofs are not the ones in the paper. `constructor_G.md`: Sections 5, 6 and the verdicts of its audit were read, the proofs were not checked; G is not used.

## Known and new

Known: the unweighted function (the source; Osękowski independently); the order Q log Q of C(Q) (Lerner, Ombrosi and Pérez; Osękowski; Ivanisvili and Volberg); that dyadic and continuous extremal problems can have different Bellman functions (Slavin and Vasyunin for BMO; Nazarov, Vasyunin and Volberg, arXiv:2204.01336, for the dyadic square function, with jumps of the derivative at a dense set); iteration for quasi-variational inequalities in impulse control (Bensoussan and Lions; Hanouzet and Joly). The TeX file of arXiv:1612.03958 contains, commented out, the values for x₃ = |x₁|x₅ and the upper bound in Theorem 1.5(a). The limit 4/(8−e) is of 22 December 2026 (this project).
New as far as we can tell: all other statements. The searches of the constructor and of the auditors found nothing; they were short.

## Status of N027

Decided by a status panel and not by this record. Panel on version 3, 30 December 2026 (`panel_A_N027.md`, `panel_B_N027.md`, `panel_C_N027.md`): three times "stays half", about 65:35, 70:30, 60:40. The three members noticed no error; they did not check the proofs. Each of them would vote for "solved" if one of two statements were proved for d = 1: an equation or a recursion for C(Q) with functions of one variable and without 𝐁_Q, or that Q ↦ C(Q) is not definable in any o-minimal expansion of the real field (target `a1-weak-type-definability`). Both are in Section 3.7 of the sheet.

Source (b): the passage with the two tasks is in the arXiv version (2016, §3.2, p. 16) only and not in the printed article (2018). Found by member C; the integrator compared the two texts.

## Recorded

30 December 2026, 06:15 PT. Version 3 was published in the commits 951d48056 (05:55 PT) and 7bd5b954a. Entered: `problems.yaml` (N027), `catalog/openness/A2_weights.md` (P109-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. The three votes on version 3 are in `catalog/recheck/panel_N027_A.md`, `panel_N027_B.md`, `panel_N027_C.md`. N027 stays **partial**; no count changed.

30 December 2026, 07:26 PT. The paper `a1-weak-type-exact` is final (version 1.0, commit d4e1f33bf, 07:18 PT). Both paper auditors derived again: Section 3 of the paper, Section 2.10, Lemma 7.7, Remark 2.15 and the step to all step weights in Theorem 1.11(a), where the proof gives the constant 66 in place of 486; both also checked the certificate theorem for the three upper bounds and read `verify.cpp` line by line. Entered: `problems.yaml` (N027), `catalog/openness/A2_weights.md` (P109-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`.

30 December 2026, 20:52 PT. Version 4 of the sheet was published at 20:48 PT in commit ee4f65703; its new part is in `targets/a1-weak-type-definability` (`AUDIT.md` there): for d = 1 the function Q ↦ C(Q) is not definable in any o-minimal expansion of the real field, on no interval (1, 1+ε). This is one of the two statements that the three votes on version 3 had named. A fourth vote was again 3 to 0 for partial, closely (`catalog/recheck/panel_N027_v4_A.md`, `panel_N027_v4_B.md`, `panel_N027_v4_C.md`). The paper `a1-weak-type-exact` has a dated note on it (version 1.01, Section 12). N027 stays **partial**; no count changed.

31 December 2026, 13:35 PT. Added: `code_A/` (programs for Section 9 of `constructor_A.md`) and `code_recursion/` (programs for Section 6 of `constructor_A_recursion.md`), with their outputs. They are numerical tests and illustrations; no proof depends on them. `IDEAS_recursion.md`, which the README of `code_recursion/` and `constructor_A_errata.md` name, is a working note of the constructor; it was not audited, no proof uses it, and it is not stored here. No theorem, no label and no count changed.

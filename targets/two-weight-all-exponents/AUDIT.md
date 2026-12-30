Curated by Paata Ivanisvili

# AUDIT — target `two-weight-all-exponents` (problem N017; 30 December 2026, 10:32 PT)

**Subject.** Four texts. *A:* for all n, all 1 < p < ∞ and all pairs of locally finite measures (common point masses allowed) the quadratic A_p condition and the quadratic tests on indicators of cubes bound every smooth Calderón–Zygmund operator; if |k(x,y)| ≥ c|x−y|^(−n), then the tests alone are necessary and sufficient. *B:* for p = 2 one Riesz transform, and every kernel that is a polynomial times a kernel without zeros, is characterized by tests on polynomials times indicators. The tests are global (output on the whole space). *B2:* if one of the two measures is doubling and the other one is arbitrary, then the quadratic tests on indicators characterize boundedness for all n and p and for every smooth kernel that is non-degenerate in one direction at every point and scale, for example every homogeneous kernel Ω ≢ 0; a variant for one Riesz transform and p = 2 with a moment condition; a counterexample in a dyadic model. *CS:* the condition of Cotlar and Sadosky, written with "certificates", for one multiplier operator, the vector of Riesz transforms, systems in the plane, and Haar multipliers: certificates exist only for trivial pairs of weights (for the systems in the plane: only if v is bounded on bounded sets).

## Verdicts
| Claim | Hostile audit | Blind reconstruction | Where |
|---|---|---|---|
| A, Theorem 2 (non-degenerate kernels: quadratic tests on indicators) | VALID | PROVED, level 2 (reader 2) | paper 1.1; sheet Theorem 5(i) |
| A, Theorem 1 (all smooth kernels: quadratic A_p and tests); p = 2: A₂ and two tests | VALID | all p: PROVED, level 2 (reader 2; for smooth kernels, without the count of the derivatives); p = 2: PROVED, level 1 (reader 1) and level 2 (reader 2) | paper 1.2, 1.3; sheet Theorem 5(ii), (iii) |
| A, Theorem 3 (core), Section 5.0 (dyadic model) | VALID | model: PROVED, level 1 (reader 1); Theorem 3 not among the statements | paper 6.4, 6.1 |
| B, Theorem B1(i), (ii) | VALID | PROVED, level 1 | paper 1.4 |
| B, Corollary B2 (one Riesz transform) | VALID | PROVED, level 1 | paper 1.5; sheet Theorem 6(i), (ii) |
| B, Corollary B3 | VALID; for n = 2 one word added (C1) | PROVED, level 1 | paper 1.6 |
| Indicators are not enough for one Riesz transform, n ≥ 2, not even with 𝒜_P < ∞ | not in the audited text | found there (Section 5.2), with proof | paper 12.4, 12.5; sheet Theorem 6(iii) |
| B2, Theorem B4, Corollary B5 (one doubling measure) | VALID | PROVED, level 1 (homogeneous kernels) | paper II 1.1, 1.2; sheet Theorem 7 |
| B2, Proposition B6 (one Riesz transform, p = 2, moment condition) | VALID; stronger form R2 | PROVED, level 1 (form of the text) | paper II 1.3 (form R2); sheet after Theorem 7 |
| B2, Proposition B7 (dyadic model) | VALID; it concerns the model only (C1) | PROVED, level 1, for every β > 0 | paper II 3.1 (every β > 0) |
| CS, Theorem C1 (one operator, n ≥ 2) | VALID; also for complex operators (F3) | PROVED, level 1 | paper II 1.5, Remark 5.1; sheet Theorem 8(i) |
| CS, Theorem C2 (vector of Riesz transforms) | VALID; complete list of the annihilators (F5) | PROVED, level 1, with the complete list | paper II 1.6; sheet Theorem 8(ii) |
| CS, Theorem C3 (analytic systems, n = 2) | VALID | not among the statements | paper II 1.7 |
| CS, Theorem C4 (Haar multipliers) | VALID | PROVED, level 1 | paper II 1.8; sheet Theorem 8(iii) |
| CS, Corollary C5 (certificates are not necessary) | VALID | PROVED, level 1 | paper II 1.9; sheet after Theorem 8 |
| Headline "for n ≥ 2 there is no criterion of this kind" | **NOT JUSTIFIED in general** (F2, F4): for all R_jR_k in ℝ³ there are certificates that are not trivial | – | restricted everywhere to the operators of C1 to C4 |
| All R_jR_k in ℝ³, u = v = \|x\|^(−a): certificate for −3 < a < 1, none for 1 ≤ a < 3 | found there (Steps 5, 8) | – | paper II 6.1; sheet after Theorem 8 |

In B Theorem 1 of `two-weight-general-kernels/constructor_S.md` (matrix measures) was taken as given by both readers; it has its own hostile audit (VALID) and blind reconstruction (PROVED). *Third reading by the integrator* (30 December, 07:55–08:25 PT): all steps of A, of B and of Section 5.2 of the blind report derived again; no error found. The last row was also derived again by both paper auditors (VALID, VALID); the complete proof for one pair of measures with N = ∞ is from audit 2.

*Blind reconstruction of A, two readers.* Reader 1 (`blind_reconstruction_A.md`, without the key lemmas): S4, the dyadic model, proved at 08:59 PT, S3, the case p = 2 for all smooth kernels, proved at 10:26 PT; he had not treated S1 and S2 when the report was copied. Reader 2 (`blind_reconstruction_A_2.md`; the statements of the lemmas L1 to L15 in `level2_statements.md` were given to him, without proofs): S3, S2 and S1 proved, and all the lemmas; complete at 10:28 PT. The blind statements are for C^∞ kernels; for p = 2 reader 2 uses n+1 derivatives, as the paper does, for p ≠ 2 he does not count them. The number M(n,p) in the paper was checked by the hostile auditor and by both paper auditors.

*Paper audits* (30 December, 08:45–09:28 PT): `AUDIT_paper_1.md` and `AUDIT_paper_2.md` in `paper/two-weight-indicator-tests`, both ACCEPT WITH FIXES, no fatal or major issue; every step of every proof was derived again. The paper is final (version 1.0).

*Second paper* (paper II, `paper/two-weight-doubling-cotlar-sadosky`: B2 and CS). Final since 11:37 PT on 30 December 2026 (version 1.0; two independent paper audits, ACCEPT WITH FIXES each). The integrator derived again all steps of B2 and CS, of R2, and of both parts about the operators R_jR_k (09:50–10:20 PT); no error found.

## Fixes and where they are carried out
| Item | Class | Paper | Sheet |
|---|---|---|---|
| A: I1 (Section 3 of arXiv:2612.32079: rearrangement, regular cubes) | credit | 1.6 | credits for Theorems 5, 6 |
| A: I2 (Conjecture 1.17 of arXiv:0807.0246v8; "general T1 conjecture") | credit | 1.5 | after Theorem 5 |
| A: I3 (global tests; A_p condition written out) | statement | 1.2, 1.3 | Theorem 5 |
| A: I4 (corrigendum for doubling measures) | credit | 1.5 | was there |
| A: I5 (p = 2: n+1 derivatives) | improvement | (1.1), 4.3, 6.2 | Theorem 5, M |
| A: I6 (constants and χ; closed cubes; σ_t > 0; null sets; letters; "only for p = 2") | cosmetic | 10.3; Remark 1.7 with 2.1(b) and Lemma 2.2 (complete only in version 1.0); (2.2), 5.1, everywhere, 1.7 | – |
| B: C1 (at least one zero), C2 (factor for vector kernels) | to be fixed | after 1.6; 12.4 | after Theorem 6 |
| B: C3 (LaTeX text for the sheet) | to be fixed | – | Theorem 6, open items |
| B: C4, C5, C6 | cosmetic | 12.4; 12.3, Remark 12.1; A.3 | – |
| B: R1 (Borel functions instead of polynomials) | optional | Remark 12.2 | – |
| B: R2, R3 (additions of the auditor, not audited) | optional | not used | – |
| B2: C1 (the model, not Theorem 3 of A), C2 (Hytönen's condition is one-sided), C3 (two earlier papers with one doubling measure) | to be fixed | II 3, 1.2, 1.2 | credits for Theorem 7 |
| B2: C4 to C6 | cosmetic | II 1.2, 2.2, 3 | – |
| B2: R1 (one half of the hypothesis is enough), R2 (cubes centred on the support) | improvements | II 1.2; 1.3 and 2.4 | after Theorem 7 |
| B2: R3 (symbols of higher order) | optional | not used | – |
| CS: F1 (class of h), F2, F4 (headline; systems with R_jR_k) | to be fixed | II 1.3, 4.1, 4.2; abstract, 1.3, 6.3 | Theorem 8, its proof, status line |
| CS: F3 (complex operators), F5 (complete list), F6 (auxiliary operators) | improvements | II Remark 5.1; 1.6, 5.2; 1.7 | Theorem 8(ii) |
| CS: F7 (growth condition) | cosmetic | not used | – |
| CS: F8 and the literature check (`literature_check_CS.md`) | credit | II, end of 1.3 | credits for Theorem 8; Section 2 |

The audited texts stay frozen. In `constructor_A.md`, Section 10, the sentence "by the examples on the sheet no condition of the form 'A_p and tests' or 'tests' can be necessary and sufficient for all of them" is proved only for p = 2 (I6(f)).

## Known and new
- *Known:* the vector of the Riesz transforms (arXiv:2612.32079 for p = 2; arXiv:2612.37913 for all p; both unrefereed, with local tests); n = 1 (real kernels, p = 2: arXiv:2612.37913, Corollary 5.5; all p: `two-weight-general-kernels-lp`); tests on polynomials for general kernels, p = 2 (arXiv:2612.32079, Theorem 3.1); quadratic tests (Hytönen and Vuorinen); one weight on each side (Maurey; Rubio de Francia; here first in arXiv:2612.37913).
- *New as far as we can tell* (searches of both auditors, 30 December 2026): A for n ≥ 2 and kernels other than the Riesz vector, already for p = 2; the induction over the degree; B; the counterexample for indicators.
- *B2, known:* both measures doubling (Sawyer; Alexis, Sawyer, Uriarte-Tuero; Sawyer and Wick); one doubling measure: necessity of the A_p condition on one scale (Cruz-Uribe and MacLellan 2021), maximal truncations with other tests (Lacey, Sawyer, Uriarte-Tuero 2012). *New as far as we can tell:* the characterization by tests on indicators with one doubling and one arbitrary measure.
- *CS, known:* the theorem for the Hilbert transform (Cotlar and Sadosky 1979); a remark of Sadosky (2008) that the method fails in ℝⁿ; for one weight Garnett and Jones (1978); the case of the off-diagonal entry alone (lower bounds for commutators, Janson and Uchiyama 1978); Rellich identities. *New as far as we can tell:* C1 to C5 and the result on all R_jR_k in ℝ³. The auditor calls C1 to C5 "new observations with short proofs, not deep theorems".

## Files
| File | md5 |
|---|---|
| `constructor_A.md` | b27c3016fc2c19a5d4e824c12681b69d |
| `constructor_B.md` | 668714fa8d1afb66b802aff6c2a573bc |
| `blind_statements_A.md` | d19991f0e201ede87efe97a4190e9f3c |
| `blind_statements_B.md` | 872f29c5545f75fe7a62d9219bac5fcd |
| `level2_statements.md` | 250c341ea80b8d0a3befeb6baf6b597b |
| `audit_hostile_A.md` | 5075b512ae18a2eda4141f7908f4f7e3 |
| `audit_hostile_B.md` | acb1c8ee11643ae6f1cc349516d76ced |
| `blind_reconstruction_A.md` | 419089b47ea3327344adb0ae6d3cf1c7 |
| `blind_reconstruction_A_2.md` | ad1918e837b1125b10fb869c57579899 |
| `blind_reconstruction_B.md` | f83f5502fb43c322966f9639b8f08dac |
| `constructor_B2.md` | d7fbb12a9f569eb9fb9da5818aa438b8 |
| `constructor_CS.md` | f95d4be2857daac9ea8d5b975650037e |
| `blind_statements_B2.md` | 164ba9f744679416e07e34384559f7dc |
| `blind_statements_CS.md` | 3202a62767eb0e530ec94c8e58f835ff |
| `audit_hostile_B2.md` | 8ce1dfe2abf88ac67c5f6480993e5ac8 |
| `audit_hostile_CS.md` | 9dc79f56e19340115cb7b2b3abfed3bc |
| `blind_reconstruction_B2.md` | 0c665f02f05348ac0467d010437a780e |
| `blind_reconstruction_CS.md` | 1f90d661f48cc1d2f0f19039e06377c9 |
| `literature_check_CS.md` | 31bdf103daddca67deb0609939b7a2e9 |
| `which_operators_are_answered.md` | 4d8c0e6ea9d6c112206c3f9f37aadb7c |
| `QUESTION.md` | 66f29228545e039ba7d31bef41a25c97 |
| `code_audit_A/`, `code_audit_B/`, `code_blind_B/` | numerical tests, evidence only (in the reports: `n017_A_audit_hostile_code`, `n017_B_audit_code`, `n017_B_blind_reconstruction_code`; only blanks around the matrix product were added) |
| `code_audit_B2/`, `code_blind_B2/`, `code_audit_CS/` | the same (`n017_B2_audit_code`, `n017_B2_blind_reconstruction_code`, `n017_CS_audit_hostile_code`) |

*Times (PT):* A frozen 07:04, hostile audit 07:12–07:56, blind reconstruction 07:29–10:28; B frozen 07:25, hostile audit 07:27–07:55, blind reconstruction 07:26–08:18; B2 frozen 09:42, hostile audit 09:42–09:59, blind reconstruction 09:42–09:52; CS frozen 09:47, hostile audit 09:47–10:14, blind reconstruction 09:47–09:53.

## Status of N017
Not decided here. `QUESTION.md` compares the printed questions with the results. All checks were made by automated readers.

## Recorded

30 December 2026, 10:59 PT. Published in commit 5e4da5c36 (10:42 PT). Entered: `problems.yaml` (N017; its target is this folder now), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Added at 11:41 PT: the second paper is final since commit c515c254e (11:37 PT). Two phrases on the condition of Cotlar and Sadosky are corrected on the sheet, in `problems.yaml` and, with a date, in `catalog/openness/A1_bellman.md`: the symbol must not be constant, and the Haar multipliers are those with coefficients ±1 whose signs change infinitely often at almost every point.

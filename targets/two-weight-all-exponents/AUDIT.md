Curated by Paata Ivanisvili

# AUDIT — target `two-weight-all-exponents` (problem N017; 30 December 2026, 15:29 PT)

**Subject.** Eleven texts (B4, B5, CS2 were added with the package n017v6, B6, B7, B8 with the package n017v7, B11 with the block B11 of n017v7). *A:* for all n, all 1 < p < ∞ and all pairs of locally finite measures (common point masses allowed) the quadratic A_p condition and the quadratic tests on indicators of cubes bound every smooth Calderón–Zygmund operator; if |k(x,y)| ≥ c|x−y|^(−n), then the tests alone are necessary and sufficient. *B:* for p = 2 one Riesz transform, and every kernel that is a polynomial times a kernel without zeros, is characterized by tests on polynomials times indicators. The tests are global (output on the whole space). *B2:* if one of the two measures is doubling and the other one is arbitrary, then the quadratic tests on indicators characterize boundedness for all n and p and for every smooth kernel that is non-degenerate in one direction at every point and scale, for example every homogeneous kernel Ω ≢ 0; a variant for one Riesz transform and p = 2 with a moment condition; a counterexample in a dyadic model. *CS:* the condition of Cotlar and Sadosky, written with "certificates", for one multiplier operator, the vector of Riesz transforms, systems in the plane, and Haar multipliers: certificates exist only for trivial pairs of weights (for the systems in the plane: only if v is bounded on bounded sets). *B4:* for one Riesz transform and p ≠ 2 tests on polynomials of any fixed degree times indicators of cubes are not sufficient; for p = 2 tests on indicators are not sufficient, so linear functions are needed. *B5:* for which homogeneous kernels and which p such tests decide: not for regular zeros of infinite order, not for zeros of order m if m(p−1) or m/(p−1) is not an integer; two dichotomies. *CS2:* no condition of Cotlar–Sadosky type with a finite number of auxiliary operators is a criterion for an operator on ℝⁿ, n ≥ 2, with a smooth homogeneous symbol that is not constant; for one Riesz transform no local expression in (f,Tf), for every p. *B6:* for p ≠ 2 a reduction to p = 2 with an auxiliary weight (principle of Maurey and Rubio de Francia); it is not a characterization. *B7:* in the results of text A on all smooth kernels the tests can be local, that is, the output of T𝟏_Q is measured on Q only. *B8:* for kernels without zeros the local quadratic tests on indicators of cubes alone characterize boundedness, for all n and all 1 < p < ∞. The checked statements of B7 and B8 are for pairs of measures without common point masses. *B11:* the statements of B7 and B8 for all pairs of locally finite measures, common point masses included.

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
| B4, Theorem B10 (one Riesz transform, p ≠ 2: tests on polynomials of any degree are not enough) | VALID (I1: name of condition (b)) | confirmed, level 1 | paper P 1.4 with 1.5; sheet Theorem 9(iii) |
| B4, Proposition B11 (p = 2: linear functions cannot be omitted) | VALID | confirmed, level 1 (for tests on indicators) | paper P 1.6; sheet Theorem 6(iii) |
| B5, Theorem B12 (regular zeros of infinite order, all p) | VALID | PROVED, level 1, for p = 2 | paper P 1.3; sheet Theorem 9(ii) |
| B5, Theorem B13 (zeros of order m) | VALID | PROVED, level 1, for real-analytic Ω and irrational p | paper P 1.4; sheet Theorem 9(i) |
| B5, Corollary B14 (two dichotomies) | VALID; one word missing in the remark on o-minimal structures (I2) | (b) PROVED, level 1; (a) for two examples, level 1 | paper P 1.7, 5.1; sheet Theorem 9(iv) |
| CS2, Theorem C6 (any finite number of auxiliary operators) | VALID | confirmed, level 1, for T = R₁, any auxiliary operators, u = v = \|x\|^(−a) | paper C 1.2, 1.3; sheet Theorem 8(iv) |
| CS2, Theorem C7 (one operator, every p, every local expression) | VALID | confirmed, level 1, for T = R₁, 1 < p < ∞ | paper C 1.5; sheet Theorem 8(v) |
| R1: the L^p form of the certificates, p > 2, is excluded, too | found there, with proof | – | paper C 1.6; sheet after Theorem 8 |
| Riesz transforms of every order: tests on polynomials decide if and only if p = 2 | – (integrator; zero of order 1 by Hopf's lemma) | – | paper P 1.5; not on the sheet |
| B6, Theorem B15 (p ≠ 2: reduction to p = 2 with an auxiliary weight) | VALID; it is a reduction and not a characterization of the pairs of measures (J1 to J3) | PROVED, level 1 | sheet, "What remains open", (1) |
| B7, Theorem B16 (every smooth kernel: quadratic A_p condition and local quadratic tests), no common point masses | VALID | PROVED, level 1 | sheet Theorem 10(iii) |
| B7, Corollary B17 (kernels without zeros; p = 2: the two local tests alone), no common point masses | VALID | PROVED, level 1 | sheet Theorem 10(ii) |
| B8, Theorem B19 (kernels without zeros, all n and p: local quadratic tests alone), no common point masses | VALID; one clause was missing in Lemma 1 (K1) and is added | PROVED, level 1, with a different proof of the size conditions | sheet Theorem 10(i) |
| B7, Section B7.2a (B16 and B17 with common point masses) | the proof is from the hostile auditor (R1); it was read again completely in the hostile audit of B11: correct | kernels without zeros: S1 of B11, PROVED, level 1; all kernels: Theorem L′ in the blind report of B11, together with the proof of Lemma 1.2 of A | sheet Theorem 10(ii), (iii) |
| B11, Theorem B22 (kernels without zeros, all n and p, all pairs of measures: local quadratic tests alone) | VALID WITH FIXES (F1: the estimate at the largest scale for p ≠ 2, repaired; F2: one more family of sets in the choice of a weight); both are in the third version | PROVED, level 1 | sheet Theorem 10(i) |

In B Theorem 1 of `two-weight-general-kernels/constructor_S.md` (matrix measures) was taken as given by both readers; it has its own hostile audit (VALID) and blind reconstruction (PROVED). *Third reading by the integrator* (30 December, 07:55–08:25 PT): all steps of A, of B and of Section 5.2 of the blind report derived again; no error found. The last row was also derived again by both paper auditors (VALID, VALID); the complete proof for one pair of measures with N = ∞ is from audit 2.

*Blind reconstruction of A, two readers.* Reader 1 (`blind_reconstruction_A.md`, without the key lemmas): S4, the dyadic model, proved at 08:59 PT, S3, the case p = 2 for all smooth kernels, proved at 10:26 PT; he had not treated S1 and S2 when the report was copied. Reader 2 (`blind_reconstruction_A_2.md`; the statements of the lemmas L1 to L15 in `level2_statements.md` were given to him, without proofs): S3, S2 and S1 proved, and all the lemmas; complete at 10:28 PT. The blind statements are for C^∞ kernels; for p = 2 reader 2 uses n+1 derivatives, as the paper does, for p ≠ 2 he does not count them. The number M(n,p) in the paper was checked by the hostile auditor and by both paper auditors.

*B11.* The audited text has the md5 bbb7dd75b371d719f6ebaec2fdb6d7b5; `constructor_B11_v3.md` contains all fixes of the audit. The blind reader used his own reports on A and on B7, B8. The integrator derived again all steps of B11 and of Section B7.2a of B7 (14:54–14:58 PT); the missing clause F2 had escaped him. In F1 the auditor takes a larger number B′; the old one is large enough, because θ = 1/(p−1).

*Paper audits* (30 December, 08:45–09:28 PT): `AUDIT_paper_1.md` and `AUDIT_paper_2.md` in `paper/two-weight-indicator-tests`, both ACCEPT WITH FIXES, no fatal or major issue; every step of every proof was derived again. The paper is final (version 1.0).

*Second paper* (paper II, `paper/two-weight-doubling-cotlar-sadosky`: B2 and CS). Final since 11:37 PT on 30 December 2026 (version 1.0; two independent paper audits, ACCEPT WITH FIXES each). The integrator derived again all steps of B2 and CS, of R2, and of both parts about the operators R_jR_k (09:50–10:20 PT); no error found.

*Reading aid.* In the blind reports of B4 and CS2 "REFUTED" means that the question in the statement file ("prove or disprove") is answered in the negative, as the constructor claims. The blind reader of B4 found a different example (measures with power densities on two half-lines, no point masses).

*Third and fourth paper.* Paper P, `paper/two-weight-polynomial-tests` (B4 and B5), and paper C, `paper/two-weight-no-finite-certificate` (CS2, R1 to R3): final, version 1.0 each (two independent paper audits each, ACCEPT WITH FIXES, no fatal or major issue). Every step of every proof was derived again, also Corollary 1.5 and Lemma 5.1 of P and Theorem 1.6 of C, which had fewer readers before. The integrator derived again all steps of B4, B5, CS2 and of R1 to R3 (11:33–11:56 PT); one inaccurate phrase was found (E1), no error in a proof.

*B7 and B8.* One blind reader had the statements of both texts without hints (`blind_reconstruction_B7_B8.md`). He proves the size conditions with alternating sums of cubes and iteration, without the compactness argument of B8, Lemma 1; the short proof of necessity on the sheet is his. The integrator derived again all steps of B7 (for pairs without common point masses) and of B8 (14:44–14:49 PT); no error in a proof was found, one wrong number in a reference (E2). `constructor_B7_v2.md` is given here without its part on one Riesz transform (Theorem B18, Section B7.4), which rests on a text whose checks are not finished; the complete file has the md5 b6c09afe0e8062d77e1b0dc288395aaf.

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
| B4: I1 (name of a condition); B5: I2 (o-minimal structures: exp and arctan), I3 (reference for Ω without zeros) | to be fixed | P 1.4, 2.4; 5.1; 5 | credits, Theorem 9 |
| CS2: I4 (scope: symbols smooth near a common direction; growth of Φ), I5 (Beurling–Ahlfors is not a real operator) | to be fixed | C 1.2, 1.5, 1.4(b) | Theorem 8(iv), (v) |
| B4, B5: I6; CS2: E1 (integrator) | cosmetic | P 3, 2.3; C 3.1 | – |
| CS2: R1 (L^p form), R2 (integrability of N), R3 (complex operators), example H₁H₂ | additions of the auditor; derived again by the integrator | C 1.6, 2.1, 1.4 | after Theorem 8 (R1); open items (H₁H₂) |
| B6: J1 to J4 (what the theorem is and what it is not; quantifiers; sources) | to be fixed | text `constructor_B6_v2.md` | "What remains open", (1), after J5 |
| B7: I1 (credit for the step from global to local tests), I2 (where text A uses global tests) | to be fixed | text `constructor_B7_v2.md` | credits for Theorem 10 |
| B7: I3, I4; B8: K3, K4 | cosmetic | texts, second versions | – |
| B7: R1 (common point masses), an addition of the auditor | improvement; checked together with B11 | text `constructor_B7_v2.md`, B7.2a | Theorem 10(ii), (iii) |
| B8: K1 (one clause in the approximation by rational cubes, Lemma 1(i)) | small gap, closed | text `constructor_B8_v2.md` | – |
| B8: K2 (comparison with B7), K5 (credit) | to be fixed | text `constructor_B8_v2.md` | Theorem 10, credits |
| B7: E2 (integrator): the surgery lemma of Lacey and Wick, arXiv:1312.6163, is Lemma 8.5 in all versions, not 8.8 | credit | corrected in the copy of B7 here | credits for Theorem 10 |
| B11: F1 (the estimate (1.2) at the largest scale, p ≠ 2: the first version used there a statement that is false with common point masses) | wrong step, repaired by the auditor; the constructor checked the repair, and the integrator found the same gap and the same repair before he read the audit | text `constructor_B11_v3.md`, (1.2) | – |
| B11: F2 (one more family of sets in the choice of the weight v) | missing clause | text `constructor_B11_v3.md`, B11.3 | – |
| B11: F3 (credit), F4 (text for the sheet) | to be fixed | text `constructor_B11_v3.md` | Theorem 10, credits |
| B11: C1 to C6 | cosmetic | text `constructor_B11_v3.md` | – |

The audited texts stay frozen; the corrections of B4, B5 and CS2 with old and new text are in `errata_B4_B5_CS2.md`. In `constructor_A.md`, Section 10, the sentence "by the examples on the sheet no condition of the form 'A_p and tests' or 'tests' can be necessary and sufficient for all of them" is proved only for p = 2 (I6(f)).

## Known and new
- *Known:* the vector of the Riesz transforms (arXiv:2612.32079 for p = 2; arXiv:2612.37913 for all p; both unrefereed, with local tests); n = 1 (real kernels, p = 2: arXiv:2612.37913, Corollary 5.5; all p: `two-weight-general-kernels-lp`); tests on polynomials for general kernels, p = 2 (arXiv:2612.32079, Theorem 3.1); quadratic tests (Hytönen and Vuorinen); one weight on each side (Maurey; Rubio de Francia; here first in arXiv:2612.37913).
- *New as far as we can tell* (searches of both auditors, 30 December 2026): A for n ≥ 2 and kernels other than the Riesz vector, already for p = 2; the induction over the degree; B; the counterexample for indicators.
- *B2, known:* both measures doubling (Sawyer; Alexis, Sawyer, Uriarte-Tuero; Sawyer and Wick); one doubling measure: necessity of the A_p condition on one scale (Cruz-Uribe and MacLellan 2021), maximal truncations with other tests (Lacey, Sawyer, Uriarte-Tuero 2012). *New as far as we can tell:* the characterization by tests on indicators with one doubling and one arbitrary measure.
- *CS, known:* the theorem for the Hilbert transform (Cotlar and Sadosky 1979); a remark of Sadosky (2008) that the method fails in ℝⁿ; for one weight Garnett and Jones (1978); the case of the off-diagonal entry alone (lower bounds for commutators, Janson and Uchiyama 1978); Rellich identities. *New as far as we can tell:* C1 to C5 and the result on all R_jR_k in ℝ³. The auditor calls C1 to C5 "new observations with short proofs, not deep theorems".
- *B4, B5, known:* for p ≠ 2 tests on one cube at a time fail (Alexis, Luna-Garcia, Sawyer, Uriarte-Tuero; arXiv:2308.15739 for one Riesz transform and doubling measures); here the *quadratic* tests hold and T is unbounded. A smooth kernel, not homogeneous, for which no tests on polynomials suffice, p = 2: `two-weight-general-kernels`. *New as far as we can tell* (searches of the auditor): B10 to B14.
- *B11:* for the Hilbert transform and the vector of the Riesz transforms known for all pairs of measures (Hytönen; arXiv:2612.32079, arXiv:2612.37913). The method for the tails at common point masses is that of arXiv:2612.32079 (Lemma 2.1) and arXiv:2612.37913 (Section 2.3). *New as far as we can tell:* the statement for the other kernels, n ≥ 2.
- *CS2, known:* Nazarov, Treil and Volberg (arXiv:math/9711209, Section 8) write that "it seems impossible to provide in their frame", that is, in the frame of Cotlar and Sadosky, "the treatment of general Calderón-Zygmund operator between two weighted spaces". *New as far as we can tell:* C6, C7, R1, which make this precise for quadratic conditions with finitely many operators.
- *B6:* known in principle (Maurey 1974; Rubio de Francia 1987; García-Cuerva 1990, Theorem 3.14(a) for families of operators); no novelty is claimed.
- *B7, B8, known with local tests:* the Hilbert transform, p = 2 (Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytönen); the vector of the Riesz transforms (arXiv:2612.32079 for p = 2, arXiv:2612.37913 for all p; unrefereed), for all pairs of measures; n = 1 (`two-weight-general-kernels-lp`); general kernels, p = 2, under additional energy conditions (Sawyer, Shen, Uriarte-Tuero, arXiv:1505.07816); the step from global to local tests (surgery of Nazarov, Treil and Volberg; for two weights and p = 2 Lacey and Wick, arXiv:1312.6163, Lemma 8.5). *New as far as we can tell* (searches of the auditor): B16, B17 and B19 for n ≥ 2 and kernels other than the vector of the Riesz transforms, for example the Beurling–Ahlfors transform.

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
| `constructor_B4.md` | 222c5c42556ec90f5f89048dfadb6e36 |
| `constructor_B5.md` | 0b49557c400ec1790b2324b41d70d37e |
| `constructor_CS2.md` | 39ff3a4dc1e9da0aa4c2f15cab1f851a |
| `errata_B4_B5_CS2.md` | 97924a752fb02e8036442b269bb94661 |
| `blind_statements_B4.md` | 9b54f939f0667621e5fd73ba733d069a |
| `blind_statements_B5.md` | 0e231d5e887035280c675d3bc310ae91 |
| `blind_statements_CS2.md` | 4de908ab38255db1ec5536e18fd6b533 |
| `audit_hostile_B4_B5_CS2.md` | ccb43320ae6c5051811fa142579e7d3e |
| `blind_reconstruction_B4.md` | 741bb1adffa6c8c93132a86c24ddef5a |
| `blind_reconstruction_B5.md` | 5c0611fe53dc7f1dcd03b325d7c7063f |
| `blind_reconstruction_CS2.md` | f365b884ff937cb8ca4ec60ccbe0acf5 |
| `constructor_B6_v2.md` | 3ec71e0a26a1a49fe9d1883169c28024 |
| `constructor_B7_v2.md` | 718cffb1a5fed7ed36b440077f6d1a6e |
| `constructor_B8_v2.md` | 820ed24d1c8e08e2684c49f5f543e04b |
| `blind_statements_B6.md` | b1570e6b090dcb0cfd7cb621c9b18b54 |
| `blind_statements_B7.md` | 4670125af5efbf80504c5384698297d2 |
| `blind_statements_B8.md` | 845d8623290d19c2018d153d798a1679 |
| `audit_hostile_B6.md` | 3c53a3571eee8c56806d3d3149ff0a87 |
| `audit_hostile_B7.md` | 0043ef23ef7868d6544d374bff2bb12a |
| `audit_hostile_B8.md` | ceaf5c068233b9a57c2c19740135a540 |
| `blind_reconstruction_B6.md` | 46a3a8573ea0f9ea995763beef4a6b81 |
| `blind_reconstruction_B7_B8.md` | fb300626f0e7fb21a1260331173e7dfb |
| `constructor_B11_v3.md` | 7b04c9fdabb2b19f1090767567cc0067 |
| `blind_statements_B11.md` | d49021b01257405f002e35d3e10ff7de |
| `audit_hostile_B11.md` | 3cb28a137d84042086abfb31a90ea309 |
| `blind_reconstruction_B11.md` | 2150f26b6776653aa1d2727c94ee40e1 |
| `which_operators_are_answered.md` | ce50bf3eef713052c3178e960a24bc7d |
| `QUESTION.md` | 67b9132c7d60ab42ee8db04f01f24d74 |
| `code_audit_A/`, `code_audit_B/`, `code_blind_B/` | numerical tests, evidence only (in the reports: `n017_A_audit_hostile_code`, `n017_B_audit_code`, `n017_B_blind_reconstruction_code`; only blanks around the matrix product were added) |
| `code_audit_B2/`, `code_blind_B2/`, `code_audit_CS/` | the same (`n017_B2_audit_code`, `n017_B2_blind_reconstruction_code`, `n017_CS_audit_hostile_code`) |
| `code_audit_B4_B5_CS2/` | the same (`n017_B45_audit_code`) |
| `code_audit_B6/`, `code_audit_B7/`, `code_audit_B8/` | the same (`n017_B6_audit_code`, `n017_B7_audit_code`, `n017_B8_audit_code`) |
| `code_audit_B11/` | the same, for these texts |

*Times (PT):* A frozen 07:04, hostile audit 07:12–07:56, blind reconstruction 07:29–10:28; B frozen 07:25, hostile audit 07:27–07:55, blind reconstruction 07:26–08:18; B2 frozen 09:42, hostile audit 09:42–09:59, blind reconstruction 09:42–09:52; CS frozen 09:47, hostile audit 09:47–10:14, blind reconstruction 09:47–09:53; B4, B5, CS2 frozen 11:11, 11:30, 11:37, hostile audit of all three 11:41–11:53, blind reconstructions finished 11:56, 11:50, 11:55; B6 frozen 11:51, hostile audit 12:00–12:07, blind reconstruction finished 12:02; B7 frozen 12:14, hostile audit 12:15–12:32; B8 frozen 12:23, hostile audit 12:26–12:36; blind reconstruction of B7 and B8 12:26–14:26; B11 frozen 14:40, hostile audit 14:44–15:17, blind reconstruction 14:44–14:52.

## Status of N017
Not decided here. `QUESTION.md` compares the printed questions with the results. All checks were made by automated readers.

## Recorded

30 December 2026, 10:59 PT. Published in commit 5e4da5c36 (10:42 PT). Entered: `problems.yaml` (N017; its target is this folder now), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Added at 11:41 PT: the second paper is final since commit c515c254e (11:37 PT). Two phrases on the condition of Cotlar and Sadosky are corrected on the sheet, in `problems.yaml` and, with a date, in `catalog/openness/A1_bellman.md`: the symbol must not be constant, and the Haar multipliers are those with coefficients ±1 whose signs change infinitely often at almost every point.

Added at 12:20 PT: the texts B4, B5 and CS2 were published in commit e2b602d21 (12:12 PT), with the draft papers `two-weight-polynomial-tests` and `two-weight-no-finite-certificate`. Entered: `problems.yaml` (N017), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**; no count changed.

Added at 12:49 PT: the papers `two-weight-polynomial-tests` and `two-weight-no-finite-certificate` are final since commit 902a7a6a9 (12:46 PT). Entered: `problems.yaml` (N017, one hypothesis in item (g)), `catalog/openness/A1_bellman.md` (P043-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**; no count changed.

Added at 15:55 PT: the texts B6, B7, B8 and B11 (local tests, Theorem 10 of the sheet) were published at 15:50 PT in commit d0b920d7c. Entered: `problems.yaml` (N017), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md` and `PROGRESS.md` (two entries each), `STATE.md`. N017 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

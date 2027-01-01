Curated by Paata Ivanisvili

# AUDIT — target `two-weight-all-exponents` (problem N017; 30 December 2026, 20:03 PT)

**Subject.** Seventeen texts (B4, B5, CS2 were added with the package n017v6, B6, B7, B8 with the package n017v7, B11 with the block B11 of n017v7, B12, B13, B14 with the package n017v8, B10 with the block B10 of n017v8, B3 and B9 with the package n017B3). *A:* for all n, all 1 < p < ∞ and all pairs of locally finite measures (common point masses allowed) the quadratic A_p condition and the quadratic tests on indicators of cubes bound every smooth Calderón–Zygmund operator; if |k(x,y)| ≥ c|x−y|^(−n), then the tests alone are necessary and sufficient. *B:* for p = 2 one Riesz transform, and every kernel that is a polynomial times a kernel without zeros, is characterized by tests on polynomials times indicators. The tests are global (output on the whole space). *B2:* if one of the two measures is doubling and the other one is arbitrary, then the quadratic tests on indicators characterize boundedness for all n and p and for every smooth kernel that is non-degenerate in one direction at every point and scale, for example every homogeneous kernel Ω ≢ 0; a variant for one Riesz transform and p = 2 with a moment condition; a counterexample in a dyadic model. *CS:* the condition of Cotlar and Sadosky, written with "certificates", for one multiplier operator, the vector of Riesz transforms, systems in the plane, and Haar multipliers: certificates exist only for trivial pairs of weights (for the systems in the plane: only if v is bounded on bounded sets). *B4:* for one Riesz transform and p ≠ 2 tests on polynomials of any fixed degree times indicators of cubes are not sufficient; for p = 2 tests on indicators are not sufficient, so linear functions are needed. *B5:* for which homogeneous kernels and which p such tests decide: not for regular zeros of infinite order, not for zeros of order m if m(p−1) or m/(p−1) is not an integer; two dichotomies. *CS2:* no condition of Cotlar–Sadosky type with a finite number of auxiliary operators is a criterion for an operator on ℝⁿ, n ≥ 2, with a smooth homogeneous symbol that is not constant; for one Riesz transform no local expression in (f,Tf), for every p. *B6:* for p ≠ 2 a reduction to p = 2 with an auxiliary weight (principle of Maurey and Rubio de Francia); it is not a characterization. *B7:* in the results of text A on all smooth kernels the tests can be local, that is, the output of T𝟏_Q is measured on Q only. *B8:* for kernels without zeros the local quadratic tests on indicators of cubes alone characterize boundedness, for all n and all 1 < p < ∞. The checked statements of B7 and B8 are for pairs of measures without common point masses. *B11:* the statements of B7 and B8 for all pairs of locally finite measures, common point masses included. *B12, B13, B14:* homogeneous kernels that do not change their sign. If Ω ≥ 0 has only zeros of power type, for example |θ−θ_i|^(m_i), then for all 1 < p < ∞ and all pairs of measures boundedness is characterized by tests of single cubes on 𝟏_Q and on powers of linear functions times 𝟏_Q; one-sided zeros and different orders at θ and −θ are allowed. For the kernel |x_i−y_i||x−y|^(−n−1) local tests are enough. For p = 2 tests on |q|𝟏_Q, q polynomials, are enough for further zero sets, and there is a dichotomy for isolated zeros. Consequence for one Riesz transform and every p: the same tests for the pairs of measures for which the sign of the kernel changes only finitely often. *B10:* for one Riesz transform and p ≠ 2 the tests on 𝟏_Q and on the functions |x_i−c|^(p′−2)(x_i−c)𝟏_Q (for the adjoint: with p in place of p′), which are necessary and were the natural candidates, do not suffice. *B3:* for one Riesz transform, p = 2 and all pairs of locally finite measures the tests on the functions (α+βx_i)𝟏_Q characterize boundedness; the same for the kernels (x_i−y_i)K(x,y) with a positive K whose derivatives are controlled by K. *B9:* the same with local tests, and no other condition is needed.

## Verdicts
| Claim | Hostile audit | Blind reconstruction | Where |
|---|---|---|---|
| A, Theorem 2 (non-degenerate kernels: quadratic tests on indicators) | VALID | PROVED, level 1 (reader 1) and level 2 (reader 2) | paper 1.1; sheet Theorem 5(i) |
| A, Theorem 1 (all smooth kernels: quadratic A_p and tests); p = 2: A₂ and two tests | VALID | all p: PROVED, level 1 (reader 1) and level 2 (reader 2), for smooth kernels, without the count of the derivatives; p = 2: PROVED, level 1 (reader 1) and level 2 (reader 2) | paper 1.2, 1.3; sheet Theorem 5(ii), (iii) |
| A, Theorem 3 (core), Section 5.0 (dyadic model) | VALID | model: PROVED, level 1 (reader 1); Theorem 3 not among the statements | paper 6.4, 6.1 |
| B, Theorem B1(i), (ii) | VALID | PROVED, level 1 | paper 1.4 |
| B, Corollary B2 (one Riesz transform) | VALID | PROVED, level 1 | paper 1.5; sheet Theorem 6(i), (ii) |
| B, Corollary B3 | VALID; for n = 2 one word added (C1) | PROVED, level 1 | paper 1.6 |
| Indicators are not enough for one Riesz transform, n ≥ 2, not even with 𝒜_P < ∞ | not in the audited text | found there (Section 5.2), with proof | paper 12.4, 12.5; sheet Theorem 6(iii) |
| B3, Theorem B8 (one Riesz transform, p = 2, all measures, tests on (α+βx_i)𝟏_Q) | VALID | PROVED, level 2b (S2) and level 1 (the step from S2) | paper III 1.1; sheet Theorem 6(iv) |
| B3, Theorem B9 (the estimate for kernels (x_1−y_1)K, K > 0) | VALID WITH FIXES: in 7.4 (U) a sum over nested cubes was estimated by a wrong argument; short repair (F1) | PROVED, level 2b, also with local tests and the size condition on one scale only | paper III 1.2; the repair is in Section 8.4 |
| B3, Theorem 3.1 and Proposition 5.2 (class of operators, induction), key estimate S3 | VALID WITH FIXES (F1) | S3: PROVED, level 2, in a stronger form; Theorem 3.1, Proposition 5.2: PROVED, level 2b, with two technical changes of the class | paper III 4.2, 6.2, 7.1, 8.1; sheet, proof of Theorem 6(iv) in brief |
| B7, Theorem B18 (Theorem B8 with local tests and the constant 𝒜_P) | VALID, given B3 | contained in the next row | – |
| B9, Theorem B20 (one Riesz transform, p = 2: the two local tests alone) | VALID, VALID (two independent auditors), given B3 | PROVED for the Riesz transform, level 1 given S2 | sheet Theorem 6(iv) |
| B2, Theorem B4, Corollary B5 (one doubling measure) | VALID | PROVED, level 1 (homogeneous kernels) | paper II 1.1, 1.2; sheet Theorem 7 |
| B2, Proposition B6 (one Riesz transform, p = 2, moment condition) | VALID; stronger form R2 | PROVED, level 1 (form of the text) | paper II 1.3 (form R2); on the sheet until 30 December 2026, now contained in Theorem 6(iv) |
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
| B10, Theorem B21 and Corollary (one Riesz transform, p ≠ 2: the natural test functions do not suffice) | VALID; one condition added in the definition of the measure w (I1), explanations corrected (I2, I3) | the statement that these tests suffice is DISPROVED, level 2: this confirms the Corollary for all n ≥ 2 and p ≠ 2 (for p < 2 also with all functions φ(x_i)𝟏_Q for the adjoint); other exponents α than 0 and p′−1 were not among his statements | sheet Theorem 9(v) |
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
| B12, Proposition 1 (positive dyadic operators with shifted subcubes, p = 2) | VALID | PROVED, level 1, for all p | contained in B13, Lemma 2 |
| B12, Theorem B23 and Corollary (p = 2, constant sign, zeros of a polynomial, one-sided zeros allowed: tests on \|q\|𝟏_Q) | VALID, given Corollary B3 of B | Corollary: PROVED, level 1 | sheet Theorem 11(iii) |
| B13, Proposition 1 (the dyadic theorem with the factor \|X−Y\|^m, all p) | VALID | PROVED, level 1, with a different proof (Theorems P and Q, for vectors P′ and Q′) | sheet, proof of Theorem 11 in brief |
| B13, Theorem B24 and Corollary (zeros of order m_i along linear subspaces, all p and all pairs of measures; kernel \|x_i−y_i\|\|x−y\|^(−n−1)) | VALID | PROVED, level 1: the Corollary for all n, and n = 2; the general case as part of S1 of B14 | sheet Theorem 11(i) |
| B14, Theorem B25(a) (all zeros of power type, all p) | VALID | PROVED, level 1 | sheet Theorem 11(i) |
| B14, Theorem B25(b) (a regular zero of infinite order: polynomials do not decide) | VALID, given Theorem B12 of B5 | see the row of B5, Theorem B12 | sheet Theorem 9(ii) |
| B14, Corollary B26 (isolated zeros, n ≥ 3: constant sign; smooth Ω, p = 2: tests on polynomials) | VALID | PROVED, level 1 (zeros of power type) | sheet Theorem 11(i) and the dichotomy after it |
| B14, Theorem B27 (finitely many changes of sign) | VALID in the first form (sign blocks E_i×F_j, constant d²) | PROVED, level 1, for one measure on N hyperplanes, with the constant N^(1/p) | sheet Theorem 12(i), in the simpler form of the second version (constant d^(1/p)) |
| B14, Corollary B28 (one Riesz transform, all p, one measure on finitely many hyperplanes {x_i = ξ_j}) | VALID; for one hyperplane it follows from a theorem of Sawyer (K2) | PROVED, level 1 | sheet Theorem 12(ii) |
| B14, Proposition B29 (p = 2, smooth isolated zeros of finite type) | found there (R2), with proof | PROVED, level 1 | sheet Theorem 11(iii), last sentence |
| B14, Proposition B30 (local tests for one linear map) | – (added after the audit) | PROVED, level 1, with his own proof | sheet Theorem 11(ii) |

In B Theorem 1 of `two-weight-general-kernels/constructor_S.md` (matrix measures) was taken as given by both readers; it has its own hostile audit (VALID) and blind reconstruction (PROVED). *Third reading by the integrator* (30 December, 07:55–08:25 PT): all steps of A, of B and of Section 5.2 of the blind report derived again; no error found. The last row was also derived again by both paper auditors (VALID, VALID); the complete proof for one pair of measures with N = ∞ is from audit 2.

*Blind reconstruction of A, two readers.* Reader 1 (`blind_reconstruction_A.md`, without the key lemmas): S4, the dyadic model, proved at 08:59 PT, S3, the case p = 2 for all smooth kernels, proved at 10:26 PT, S2, all p, and S1, the tests alone, proved at 10:38 PT, by another way than the constructor and reader 2: Maurey's factorization and weights of the type of Rubio de Francia turn the quadratic conditions into weighted conditions for p = 2, and the proof for p = 2 is repeated with weights (Steps 11 and 12); for S1 the quadratic A_p condition follows from the tests by pairs of Whitney cubes (Step 13). *Correction of 31 December 2026:* until then this folder had an earlier state of his report (md5 419089b47ea3327344adb0ae6d3cf1c7) without S1 and S2, and this record named only reader 2 for them. The integrator derived Steps 11 and 13 again on 31 December and found no error; Step 12, a list of the changes in Steps 6 to 9, he read once. This second proof has no hostile audit of its own; the verdict does not depend on it. Reader 2 (`blind_reconstruction_A_2.md`; the statements of the lemmas L1 to L15 in `level2_statements.md` were given to him, without proofs): S3, S2 and S1 proved, and all the lemmas; complete at 10:28 PT (final version of the report 10:31 PT). The blind statements are for C^∞ kernels; for p = 2 reader 2 uses n+1 derivatives, as the paper does, for p ≠ 2 he does not count them. The number M(n,p) in the paper was checked by the hostile auditor and by both paper auditors.

*B11.* The audited text has the md5 bbb7dd75b371d719f6ebaec2fdb6d7b5; `constructor_B11_v3.md` contains all fixes of the audit. The blind reader used his own reports on A and on B7, B8. The integrator derived again all steps of B11 and of Section B7.2a of B7 (14:54–14:58 PT); the missing clause F2 had escaped him. In F1 the auditor takes a larger number B′; the old one is large enough, because θ = 1/(p−1).

*B12, B13, B14.* The audited first versions have the md5 d4d6b6443dc6ae9bc88f176330d5a7a3, 1fe613d12ba2ef6f2ccb0456b42b76d9, c2e7e4a84109ab1a2cf77caffd651139. The integrator compared the second versions with them word by word: in B12 and B13 only the corrections J1, J2, I1 to I3, the remark R1 of the auditor and references to B14 were added; the proofs are the same. In B14 the title, the credits and the open cases are corrected, Theorem B27 has a simpler form with a better constant, and Propositions B29 and B30 are new. B30 and the final form of B27 had no separate hostile audit. The integrator derived again all steps of the three texts (16:28–16:50 PT), also of B27, B29, B30 and of the remark R1 (one point c for each cube); no error was found. One blind reader treated B12 and B13 and then B14, without hints. The texts B13 and B14 name `constructor_B9_v3.md` and `constructor_B10_v3.md` (B13: `constructor_B10.md`), which were entered later and are in this folder now; no proof depends on them.

*B10.* The audited first version has the md5 a47902fb8733d3bc4eeeaf815d8f7971; `constructor_B10_v3.md` contains the added condition (I1), corrected explanations (I2, I3) and a remark on the scope (I5). The blind reader had at level 1 only the statement and expected that the tests suffice; after the two key steps in `level2_statements_B10.md` he found a complete proof of the opposite, with independent digits and without the restriction of the constructor on the digits. The integrator derived again all steps of `constructor_B10_v3.md` (16:50–16:51 PT); no error was found.

*Paper audits* (30 December, 08:45–09:28 PT): `AUDIT_paper_1.md` and `AUDIT_paper_2.md` in `paper/two-weight-indicator-tests`, both ACCEPT WITH FIXES, no fatal or major issue; every step of every proof was derived again. The paper is final (version 1.0).

*Second paper* (paper II, `paper/two-weight-doubling-cotlar-sadosky`: B2 and CS). Final since 11:37 PT on 30 December 2026 (version 1.0; two independent paper audits, ACCEPT WITH FIXES each). The integrator derived again all steps of B2 and CS, of R2, and of both parts about the operators R_jR_k (09:50–10:20 PT); no error found.

*Reading aid.* In the blind reports of B4 and CS2 "REFUTED" means that the question in the statement file ("prove or disprove") is answered in the negative, as the constructor claims. The blind reader of B4 found a different example (measures with power densities on two half-lines, no point masses).

*Third and fourth paper.* Paper P, `paper/two-weight-polynomial-tests` (B4 and B5), and paper C, `paper/two-weight-no-finite-certificate` (CS2, R1 to R3): final, version 1.0 each (two independent paper audits each, ACCEPT WITH FIXES, no fatal or major issue). Every step of every proof was derived again, also Corollary 1.5 and Lemma 5.1 of P and Theorem 1.6 of C, which had fewer readers before. The integrator derived again all steps of B4, B5, CS2 and of R1 to R3 (11:33–11:56 PT); one inaccurate phrase was found (E1), no error in a proof.

*B7 and B8.* One blind reader had the statements of both texts without hints (`blind_reconstruction_B7_B8.md`). He proves the size conditions with alternating sums of cubes and iteration, without the compactness argument of B8, Lemma 1; the short proof of necessity on the sheet is his. The integrator derived again all steps of B7 (for pairs without common point masses) and of B8 (14:44–14:49 PT); no error in a proof was found, one wrong number in a reference (E2). `constructor_B7_v2.md` contains now also its part on one Riesz transform (Theorem B18, Section B7.4), which rests on B3; the file as audited has the md5 b6c09afe0e8062d77e1b0dc288395aaf (one number in a reference is corrected here).

*What the blind proofs rest on (added on 31 December 2026).* Some of the blind readers use their own earlier reports on this target, as they say in the reports; a gap there would carry over. *B7 and B8:* the report of reader 1 on A (`blind_reconstruction_A.md`: Steps 6 to 9 with Theorems A and C, the weights in Steps 11 and 12, an estimate in Step 13). *B11:* the same reader, with this report and the one on B7 and B8. So for Theorem 10 of the sheet the report of reader 1 on A is a part of the blind check; the sentence "the verdict does not depend on it" above is about text A. The hostile audits of B7, B8 and B11 do not use a blind report. *B14* (S1, S2, S4, S5): its reader's own report on B12 and B13. One inequality of the blind report on B, (2.4) there, is used by the same reader in B2 (S2) and in B3 (S1; not for the form with local tests). In B2 the positive theorem of text A was given to the reader as known ("Theorem A" in the statement file). In B10 the last step, from many pairs of measures to one pair, uses an argument of the reader's report on B4.

*Paper III* (`paper/one-riesz-transform-two-functions`: B3). Two independent paper audits, both merged; the paper is final (version 1.0). It treats tests whose output is measured on ℝⁿ; the local form is in the texts B7 (Theorem B18) and B9, and a dated note in Section 1.5 says so (version 1.01). The integrator derived again all steps of B3 before writing (10:44–10:52 PT, F1 was found independently) and of B9 (15:00 PT).

*B3 and B9, blind reconstruction* (`blind_reconstruction_B3_B9.md`, 10:37–19:10 PT; one reader). Level 1: the step from S2 to S1, the reduction to the main sum, the case of parallel fields. Level 2: with the statement of the key estimate (`level2_statements_B3.md`) he proved it. Level 2b: with the statements of the class of operators, of Theorem 3.1, of Proposition 5.2 and of the two steps of the induction (`level2b_statements_B3.md`) he proved all of them, and so S2, S1 and the form with local tests. No proof was given to him. His proofs of the key estimate, of the case m = D (stopping cubes for the determinant of the matrix averages) and of the size condition (Section 11.1) are different from those of the texts; for the local tests he uses two independent grids. *Two technical changes of the class:* an additional condition (K0) for pairs of cubes that are not "inside", and a parameter γ_m in this notion that grows with m; he also takes a larger degree N₀. *This is not a gap in B3 or in the paper:* there the pairs that are not inside are treated in Lemma 5.1(ii) (paper III, Lemma 6.1(ii)) by the position of the good cubes J, which is contained in the weights of W_S, and γ is small against γ′; this lemma was not among the statements that he had been given. The integrator derived the lemma once more after the report (19:43 PT): correct, no change is needed.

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
| B12: J1 (Ω_m ≢ 0, m ≥ 1; the cases Ω ≍ 1 and U = ∅), J2 (relation to B13) | cosmetic | text `constructor_B12_v2.md` | Theorem 11(iii) |
| B13: I1 (the sentence that B13 contains Theorem B23 is false for n ≥ 3, because zero sets of polynomials can be curved) | to be fixed | text `constructor_B13_v2.md`, first paragraph | Theorem 11(i) and (iii) are separate statements |
| B13: I2 (credit: Sawyer 1988, Theorems 1 and 2; Sawyer, Wheeden, Zhao 1996) | credit | text `constructor_B13_v2.md`, B13.3 | credits for Theorems 11 and 12 |
| B13: I3 (cubes of measure 0; half-open cubes) | cosmetic | text `constructor_B13_v2.md`, (1.4), B13.2 | – |
| B14: K1 (title and list of open cases: there are isolated zeros that are neither of power type nor regular of infinite order) | to be fixed | text `constructor_B14_v2.md`, title, B14.3 | dichotomy after Theorem 11; open case (1d) |
| B14: K2 (credit: one hyperplane is a case of Sawyer's theorem on the Poisson integral) | credit | text `constructor_B14_v2.md`, after B28 | credits for Theorems 11 and 12 |
| B14: K3 (better constant in B27) | improvement | text `constructor_B14_v2.md`, B27: d^(1/p), with a weaker hypothesis | Theorem 12(i) |
| B12 to B14: R1 (one point c for each cube; the tests on 𝟏_Q follow from the others if there is a zero), R2 (Proposition B29) | additions of the auditor; derived again by the integrator, R2 also by the blind reader | texts B13 (after B13.2), B14 (B29) | after Theorem 11; Theorem 11(iii) |
| B10: I1 (words of measure 0 in the definition of w) | one condition added | text `constructor_B10_v3.md`, B10.1 | – |
| B10: I2, I3 (explanations in B10.4), I5 (the measures do not satisfy the A_p condition) | to be fixed | text `constructor_B10_v3.md`, B10.4 | Theorem 9(v), last sentence |
| B3: F1 (nested cubes; W_S ≤ 4w_S), F2 (all places where K > 0 is used), F3 (constants) | to be fixed | III 4.1, 7.3, 8.1, 8.4; 1.4; 4.1, 7.2; text `constructor_B3_v2.md` | proof in brief of Theorem 6 |
| B3: F4 (LaTeX text for the sheet) | to be fixed | – | Theorem 6(iv) |
| B9: F1, F2, F3 of the second audit (mean with respect to the right measure; text for the sheet; credit) | to be fixed | text `constructor_B9_v3.md` | Theorem 6(iv) |
| B9, second version: a wrong letter in a parenthesis in B9.0 (hostile audit of B11, Section 10) | cosmetic | text `constructor_B9_v3.md` | – |
| B8: K3, K4 (two explanations) [row added 31 December 2026] | cosmetic | text `constructor_B8_v2.md`, B8.4 and Lemma 1(ii) | – |
| B6: J6; B9: M1, M2 of the first audit and C2, C4 of the second (the same two places); B10: I4 (explanations, sharper constants) [row added 31 December 2026] | cosmetic | **not entered in the texts**; they stand in the reports only | – |

The audited texts stay frozen; the corrections of B4, B5 and CS2 with old and new text are in `errata_B4_B5_CS2.md`. In `constructor_A.md`, Section 10, the sentence "by the examples on the sheet no condition of the form 'A_p and tests' or 'tests' can be necessary and sufficient for all of them" is proved only for p = 2 (I6(f)).

## Known and new
- *Known:* the vector of the Riesz transforms (arXiv:2612.32079 for p = 2; arXiv:2612.37913 for all p; both unrefereed, with local tests); n = 1 (real kernels, p = 2: arXiv:2612.37913, Corollary 5.5; all p: `two-weight-general-kernels-lp`); tests on polynomials for general kernels, p = 2 (arXiv:2612.32079, Theorem 3.1); quadratic tests (Hytönen and Vuorinen); one weight on each side (Maurey; Rubio de Francia; here first in arXiv:2612.37913).
- *New as far as we can tell* (searches of both auditors, 30 December 2026): A for n ≥ 2 and kernels other than the Riesz vector, already for p = 2; the induction over the degree; B; the counterexample for indicators.
- *B2, known:* both measures doubling (Sawyer; Alexis, Sawyer, Uriarte-Tuero; Sawyer and Wick); one doubling measure: necessity of the A_p condition on one scale (Cruz-Uribe and MacLellan 2021), maximal truncations with other tests (Lacey, Sawyer, Uriarte-Tuero 2012). *New as far as we can tell:* the characterization by tests on indicators with one doubling and one arbitrary measure.
- *CS, known:* the theorem for the Hilbert transform (Cotlar and Sadosky 1979); a remark of Sadosky (2008) that the method fails in ℝⁿ; for one weight Garnett and Jones (1978); the case of the off-diagonal entry alone (lower bounds for commutators, Janson and Uchiyama 1978); Rellich identities. *New as far as we can tell:* C1 to C5 and the result on all R_jR_k in ℝ³. The auditor calls C1 to C5 "new observations with short proofs, not deep theorems".
- *B4, B5, known:* for p ≠ 2 tests on one cube at a time fail (Alexis, Luna-Garcia, Sawyer, Uriarte-Tuero; arXiv:2308.15739 for one Riesz transform and doubling measures); here the *quadratic* tests hold and T is unbounded. A smooth kernel, not homogeneous, for which no tests on polynomials suffice, p = 2: `two-weight-general-kernels`. *New as far as we can tell* (searches of the auditor): B10 to B14.
- *B11:* for the Hilbert transform and the vector of the Riesz transforms known for all pairs of measures (Hytönen; arXiv:2612.32079, arXiv:2612.37913). The method for the tails at common point masses is that of arXiv:2612.32079 (Lemma 2.1) and arXiv:2612.37913 (Section 2.3). *New as far as we can tell:* the statement for the other kernels, n ≥ 2.
- *B12, B13, B14, known:* tests on one cube at a time for positive operators (Sawyer, Trans. Amer. Math. Soc. 308 (1988): Theorem 1, kernels without zeros and no common point masses; Theorem 2, the Poisson integral, which is the case of one measure on one hyperplane {x_i = ξ}); operators of potential type (Sawyer, Wheeden, Zhao 1996; their growth condition excludes zeros); positive dyadic operators (Nazarov, Treil, Volberg; Lacey, Sawyer, Uriarte-Tuero, arXiv:0911.3437). *New as far as we can tell* (searches of the auditor): kernels with zeros and two measures in the whole space (B23, B24, B25(a), B29, B30), and B27. The auditor calls B24 "a natural and complete extension of Sawyer's Poisson theorem".
- *B10:* before, the functions 𝟏_Q and |x_i−c|^(p′−2)(x_i−c)𝟏_Q were named on the sheet as natural candidates; for the Poisson integral a dual test function of this kind is known from Sawyer (1988). *New as far as we can tell:* the counterexample.
- *B3, B9:* before, for one Riesz transform, p = 2 and arbitrary measures: tests on polynomials of degree at most n+2 (text B); tests on (α+βx_i)𝟏_Q only if one of the measures satisfies a moment condition (text B2). *New as far as we can tell* (searches of the hostile auditors): B8, B9 of B3 and B20.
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
| `blind_reconstruction_A.md` | 314ebbdc8070905c30ebd0a78dae3df1 |
| `blind_reconstruction_A_2.md` | bd3c6590387853ecf67cbaa28e83dd69 |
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
| `constructor_B7_v2.md` | fdb86cf1a733386632fd450ab3d8599f |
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
| `constructor_B12_v2.md` | 03d9580553ad6083b7ddb4b3577e4d4f |
| `constructor_B13_v2.md` | 427aff57a45ab52ba44a89440181fb37 |
| `constructor_B14_v2.md` | 984a420a07fba2494d88c05e86c0896b |
| `blind_statements_B12.md` | 5b0d3b3e5c7cac57be43a82ef62d694d |
| `blind_statements_B13.md` | db53e1a10ab6448b96a84304b32aace5 |
| `blind_statements_B14.md` | dc74da0151c7d298f88445b578996e4f |
| `audit_hostile_B12_B13_B14.md` | bd281d0b1db9fb2445c6daf395f0fd15 |
| `blind_reconstruction_B12_B13.md` | b1884c885679002113728b01511d7898 |
| `blind_reconstruction_B14.md` | e413a4e5ac2765551907e958b5eb4171 |
| `constructor_B10_v3.md` | 8c18d878461bbfb0ac08419cc4aebc30 |
| `blind_statements_B10.md` | 1a8bbd0a31256b4c82ffc36ea76e592c |
| `level2_statements_B10.md` | ea9842642300f23e86442f173055dcc6 |
| `audit_hostile_B10.md` | c34c6605846081222064c86265f81816 |
| `blind_reconstruction_B10.md` | 80cfaaecb64c7681c064e493e7b7c159 |
| `constructor_B3.md` | ba96cab106bd577b1826d75c7fc3b234 |
| `constructor_B3_v2.md` | 1d14db3f0aeeed5567fdd23cb5956489 |
| `blind_statements_B3.md` | df306d9f46ec6a327b9b699456a8d672 |
| `audit_hostile_B3.md` | 8751f8ff310cbbd3a6fe6dba7ab3df59 |
| `level2_statements_B3.md` | 44c22840d8240a2ddd0541a9df09786e |
| `level2b_statements_B3.md` | edad5e836c78cbde64192419c318356b |
| `blind_reconstruction_B3_B9.md` | 521ae58ad493c609aa67ce982d239905 |
| `constructor_B9_v3.md` | d0a4f1c58cbc3c81b078cd22ec08737c |
| `blind_statements_B9.md` | a40d2e1b6cca9878ac18fe9ee3d7fc04 |
| `audit_hostile_B9.md` | db7ddf13594b496fd75a94b0bf2860e0 |
| `audit_hostile_B9_2.md` | a41895a596d65a71660aa0931690ec1d |
| `which_operators_are_answered.md` | 9458c196798bcef26c91462c0e8dbdaf |
| `QUESTION.md` | 0055288d99994e9db21c5097c7437865 |
| `code_audit_A/`, `code_audit_B/`, `code_blind_B/` | numerical tests, evidence only (in the reports: `n017_A_audit_hostile_code`, `n017_B_audit_code`, `n017_B_blind_reconstruction_code`; only blanks around the matrix product were added) |
| `code_audit_B2/`, `code_blind_B2/`, `code_audit_CS/` | the same (`n017_B2_audit_code`, `n017_B2_blind_reconstruction_code`, `n017_CS_audit_hostile_code`) |
| `code_audit_B4_B5_CS2/` | the same (`n017_B45_audit_code`) |
| `code_audit_B6/`, `code_audit_B7/`, `code_audit_B8/` | the same (`n017_B6_audit_code`, `n017_B7_audit_code`, `n017_B8_audit_code`) |
| `code_audit_B11/` | the same, for these texts |
| `code_audit_B12_B13_B14/` | the same (`n017_B1213_audit_code`) |
| `code_audit_B10/` | the same, for these texts |
| `code_audit_B3/`, `code_audit_B9/`, `code_audit_B9_2/`, `code_blind_B3_B9/` | the same, for these texts |

*Times (PT):* A frozen 07:04, hostile audit 07:12–07:56, blind reconstructions 07:29–10:38 (reader 1) and until 10:31 (reader 2); B frozen 07:25, hostile audit 07:27–07:55, blind reconstruction 07:26–08:18; B2 frozen 09:42, hostile audit 09:42–09:59, blind reconstruction 09:42–09:52; CS frozen 09:47, hostile audit 09:47–10:14, blind reconstruction 09:47–09:53; B4, B5, CS2 frozen 11:11, 11:30, 11:37, hostile audit of all three 11:41–11:53, blind reconstructions finished 11:56, 11:50, 11:55; B6 frozen 11:51, hostile audit 12:00–12:07, blind reconstruction finished 12:02; B7 frozen 12:14, hostile audit 12:15–12:32; B8 frozen 12:23, hostile audit 12:26–12:36; blind reconstruction of B7 and B8 12:26–14:26; B11 frozen 14:40, hostile audit 14:44–15:17, blind reconstruction 14:44–14:52; B12 frozen 14:35, B13 14:42, B14 15:57, hostile audit of all three 15:54–16:21, second versions 16:22, blind reconstruction of B12 and B13 15:54–16:09, of B14 16:26–16:29; B3 frozen 10:36, hostile audit 10:37–11:05, blind reconstruction of B3 and B9 10:37–19:10 (level 2 since 12:00, level 2b since 18:20); B9 frozen 12:25, hostile audits 12:31–13:06 and 12:36–12:39; B10 frozen 13:48, hostile audit 14:44–15:10, blind reconstruction finished 16:05.

## Status of N017
Not decided here. `QUESTION.md` compares the printed questions with the results. All checks were made by automated readers.

## Recorded

30 December 2026, 10:59 PT. Published in commit 5e4da5c36 (10:42 PT). Entered: `problems.yaml` (N017; its target is this folder now), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Added at 11:41 PT: the second paper is final since commit c515c254e (11:37 PT). Two phrases on the condition of Cotlar and Sadosky are corrected on the sheet, in `problems.yaml` and, with a date, in `catalog/openness/A1_bellman.md`: the symbol must not be constant, and the Haar multipliers are those with coefficients ±1 whose signs change infinitely often at almost every point.

Added at 12:20 PT: the texts B4, B5 and CS2 were published in commit e2b602d21 (12:12 PT), with the draft papers `two-weight-polynomial-tests` and `two-weight-no-finite-certificate`. Entered: `problems.yaml` (N017), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**; no count changed.

Added at 12:49 PT: the papers `two-weight-polynomial-tests` and `two-weight-no-finite-certificate` are final since commit 902a7a6a9 (12:46 PT). Entered: `problems.yaml` (N017, one hypothesis in item (g)), `catalog/openness/A1_bellman.md` (P043-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**; no count changed.

Added at 15:55 PT: the texts B6, B7, B8 and B11 (local tests, Theorem 10 of the sheet) were published at 15:50 PT in commit d0b920d7c. Entered: `problems.yaml` (N017), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md` and `PROGRESS.md` (two entries each), `STATE.md`. N017 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Added at 18:23 PT: the texts B12, B13 and B14 (Theorems 11 and 12 of the sheet, new list of open cases) were published at 17:57 PT in commit e457ba50a. Entered: `problems.yaml` (N017), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Added at 18:23 PT: the text B10 (Theorem 9(v) of the sheet) was published at 18:12 PT in commit ca6bf39ab. Entered: `problems.yaml` (N017), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**, literature status PARTIALLY SOLVED; no count changed.

Added at 20:37 PT: the texts B3 and B9 (Theorem 6(iv) of the sheet) and the paper `one-riesz-transform-two-functions` were published at 20:10 PT in commit 803f4f8a3. Entered: `problems.yaml` (N017), `catalog/openness/A1_bellman.md` (P043-Q1, P077-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N017 stays **partial**, literature status PARTIALLY SOLVED; no count of problems changed.

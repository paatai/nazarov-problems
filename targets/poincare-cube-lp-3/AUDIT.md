Curated by Paata Ivanisvili

# AUDIT: target `poincare-cube-lp-3` (problem N207; upper bounds for c_p and T_p from Gauss space; 30 December 2026, PT)

**Subject.** c_p and T_p are the best constants in c_p(E|f|^p − |Ef|^p) ≤ E|∇f|^p and T_p E|f − Ef|^p ≤ E|∇f|^p on the discrete cube, for all dimensions and all real f, 1 ≤ p < 2 (Ivanisvili, Nazarov, Volberg 2018, (41), (42)). Known on the sheet: both are 1 on [4/3,2]; (2/π)^((4−3p)/2) ≤ c_p ≤ T_p ≤ 1 on [1,4/3]. This target treats upper bounds for 1 < p < 4/3. Λ(p) = the best constant for odd functions of one Gaussian variable, that is the infimum of ∫|φ'|^p dγ / ∫|φ|^p dγ.

## Status: VERIFIED as listed below. N207 stays PARTIAL, no label and no count changes
**No value of c_p or T_p for 1 < p < 4/3 is determined.** New: T_p ≤ Λ(p), and Λ(p) is the first eigenvalue of a nonlinear problem in one variable; so T_p < 1 for every p below one threshold p_* = 1.11557…; the behaviour of Λ(p) near p = 1.

| Statement | Hostile audit (12:45–13:07 PT) | Blind reconstruction (12:49–12:56 PT), level 1 | Second reading (14:09–14:29 PT) | Sheet N207 |
|---|---|---|---|---|
| Theorem 1 (transfer from Gauss space, corners allowed) | VALID | PROVED | used as given | (4)(a) |
| Theorems 2, 2' (T_p < 1 for p ≤ 1.1155, 1.115575; computer-assisted) | VALID, programs re-run, own certificate | PROVED, own certificate (one interval in p) | – | (4)(b) |
| Proposition 3 (upper bound for T_p near p = 1) | VALID | PROVED | – | contained in (4)(c) |
| Proposition 3' (lower bound for Λ(p) near p = 1) | VALID, true for all odd functions | PROVED, with 2.26 in place of 2.72 and no log log term | – | contained in (4)(c) |
| Theorem 5 (Λ(p) = first eigenvalue of the shooting problem) | VALID WITH FIXES (P and Z are not empty) | PROVED | used as given | (4)(a) |
| Remark 5 (two-point inequalities cannot give the constant 1) | VALID, known (Proposition E of `paper/poincare-cube-lp`) | – | – | – |
| Remark 6 / claim 6 (kernel formula) | Gauss space VALID; **cube INVALID as written: a factor x_j is missing** | Gauss space PROVED; **cube REFUTED as stated, PROVED with the factor x_j** | – | not used (the sheet has the formula at the point (1,…,1)) |
| Lemma A (exactly one p_* in (1,2) with Λ(p_*) = 1) | **found and proved by the auditor** | – | VALID | (4)(b) |
| Proposition B, formula (E) | **found and proved by the auditor** | – | VALID | (4)(c), (E) |
| Section 3.3 (d) (Λ(p) is the constant for all functions, if the best constant c is subtracted) | **auditor, sketch** | – | VALID WITH FIXES, complete proof | (4)(d) |
| Proposition C (Gaussian constant in (42) near p = 1, all functions) | **auditor** | – | VALID WITH FIXES | (4)(d) |
| p_* ≤ 1.11558 (computer-assisted) | **auditor, supersolution** | – | program read and re-run | (4)(b); second program by the integrator |

**Fewer readers.** Lemma A, Propositions B and C and 3.3 were found by the hostile auditor. They have his proof, the second reading and the reading of the integrator, but no blind reconstruction. The sheet says so.

## Corrections and where they are carried out (`constructor_A_v2.md`; made by `apply_fixes.py`)
| Issue of the audit | Carried out |
|---|---|
| 1 (factor x_j in the cube formula) | claim 6 and Remark 6, with the short proof |
| 2 ("equals" → "is at most") | Remark 6 |
| 3 (one threshold: Λ(2) = 1, too) | claims, Section 4, Section 7 (Lemma A) |
| 4 (P and Z are not empty) | Theorem 5, step (iii) |
| 5 (conjecture near p = 1 with Λ in place of G) | Section 3 |
| 6 (all odd functions) | Proposition 3' |
| 7, 8 (wording) | Theorems 1, 5, claims |
| supplements 3.1 to 3.4 | Section 7 (text of the auditor); the additions of the second reader are in `second_reading_supplements.md` (Fixes 1 to 6) |

## Certificates for the two sides of the threshold
| Claim | Programs |
|---|---|
| ratio of an explicit odd function < 1 at p = 1.115575 (and for all p ≤ 1.115575), so p_* > 1.115575 | `code/certify_gauss3.py` (constructor, balls, complex integrator), `code_audit_A/own_certificate.py` (auditor, real intervals), `code_blind_A/check_claims_2.py` (blind reader, Taylor panels) |
| Λ(1.11558) ≥ 1, so p_* ≤ 1.11558 | `code_audit_A/supersolution.py` (auditor), `code_integrator/certify_threshold.py` (integrator) |
| both sides at once: Λ(1.115577) < 1 ≤ Λ(1.1155773) | `code_integrator/certify_threshold.py`: ψ = φ/φ' solves ψ' = 1 + (ψ^p − xψ)/(p−1), ψ(0) = 0; by Theorem 5 Λ(p) ≥ 1 holds exactly if ψ does not become infinite. One program, so this sharper bracket is not on the sheet |

## Third reading
The integrator read the constructor's text and all reports line by line, and derived Lemma A, Propositions B and C, and 3.3 (a) to (d) again; no error was found.

## Files (md5)

| File | md5 |
|---|---|
| `apply_fixes.py` | 53ea0354895501e065bd413d3427fa00 |
| `audit_hostile_A.md` | e3d628ec2a91c9e4e63a1914a8192e8f |
| `blind_reconstruction_A.md` | 8d767876d3bc9f5b9170adcf75840fa4 |
| `blind_statements_A.md` | f43f6db6839f7b2498880340f814511f |
| `code_audit_A/checks.py` | 0fccebfb204a381a9dd8ac61a5e8ab9d |
| `code_audit_A/outputs.txt` | 0644f585e9c006cc7d9942b1e57fc09c |
| `code_audit_A/own_certificate.py` | f67d489909f662727333ff42a416d51e |
| `code_audit_A/supersolution.py` | 39c93ed4a0b5768de850e1acf8bb7899 |
| `code_audit_A/two_sided_bound.py` | 38c6ced8d78a6073e1c1877565e0e45a |
| `code_blind_A/check_claims_2.log` | c382263a0db132a9d7bd9c37aec16316 |
| `code_blind_A/check_claims_2.py` | c87a4198aa496d0ac7c55e7058508f39 |
| `code/certify_gauss3_output.txt` | 93be57fe3e46d1b3009c03a84b894bd7 |
| `code/certify_gauss3.py` | 508b998eb4b68304273c53eb36737952 |
| `code/certify_gauss_output.txt` | 52ebd4091a611710364f9f97b36651f8 |
| `code/certify_gauss.py` | e407cafdfe56e81f97f80723f0555d6a |
| `code/cube_symmetric_output.txt` | b0dbc00c2c641d8a46ad161aee7ea381 |
| `code/cube_symmetric.py` | 9bf7937d7a0286b31009ba03b913525f |
| `code/family3.py` | d57552e651c67d5bddb2a2fc5536895e |
| `code/family_output.txt` | acbb8624be8dd8b0809ad9ad329257a8 |
| `code/family.py` | 3679942e44e6693a7383606f86ef4564 |
| `code/gauss_direct2.py` | 46e79b53f34df367aa3f1224f5c433eb |
| `code/gauss_direct.py` | 7a704301ff58ed1dd594cc01473eb35b |
| `code/gauss_oddness_output.txt` | 9eef55ea90781988baf97a7ab9e39715 |
| `code/gauss_oddness.py` | 7df813f2ab866381d9a20c805bef3ab9 |
| `code/gauss_shoot_output.txt` | 82c04ad049b4463e139ede449d3ed0b9 |
| `code/gauss_shoot.py` | 888e5f07b5fa67e4760f15b1f42a993b |
| `code_integrator/certify_threshold.py` | 2c2ac6a638cdf2241a2a7cf45e94d217 |
| `code_integrator/certify_threshold.txt` | 9765e483a229722070a0327fd517b239 |
| `code/mixed_test_output.txt` | 53ede54f9468734bb6334f94542bff13 |
| `code/mixed_test.py` | 2c8c8b02cc2fe318c1e7e7573c66ed64 |
| `code/pstar_output.txt` | 001c19d729f50eed7b933e5a40225613 |
| `code/pstar.py` | 7d46bfd86114ef34619916821b08f8ba |
| `code_second_reading/constants_C.py` | 66423db2cb2209b475c7fde76cf4ca9f |
| `code_second_reading/lam.py` | 85d2babcd47e0ed26dd94814cad737a5 |
| `code_second_reading/refine.py` | d1aab108abff2b91f240a2f5fddd0c10 |
| `code_second_reading/tests_AB.py` | 7a563e5e93f0c0c5d756ea581ea7d1a5 |
| `code_second_reading/tests_C.py` | 7e20d00415a053350cf4be5db5e9ae39 |
| `code_second_reading/tests_D.py` | aff106aeeb081fe5d00cda19257d37af |
| `constructor_A.md` | 4d6fc94962720fbcf6cbe87ea599ddc3 |
| `constructor_A_v2.md` | af9cc5d4830e424219e34b50ca43b077 |
| `INTEGRATION.md` | 42386ef373bb43de2c8c6162a02a318d |
| `log.md` | e57f13aba45dd26d266feaf20bcfc564 |
| `second_reading_supplements.md` (final version, 14:29 PT; outputs of its programs in `code_second_reading/outputs.txt`) | 8010a8e9b1ec0f191ce9e11af2b0c14c |

*Checksums (added 31 December 2026, 13:36 PT).* In three programs only blanks around the sign for the matrix product were added after the table was made. Their md5 now: `code_audit_A/checks.py` 0e03db9cfc0527d976ca7af80a990693, `code_audit_A/two_sided_bound.py` e171e4eb284d7a0a9f4776e3e8595c95, `code/mixed_test.py` 48af0621d24f925b277cd151579c98ac.

## Recorded

30 December 2026, 14:47 PT. This folder was published in commit 88e51ab61 (14:37 PT). Entered: `problems.yaml` (N207, N205), `catalog/openness/G_prob_comb.md` (P120-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, a dated note in `paper/cube-poincare-duality/STATUS.md`. N207 stays **partial**, the label of N205 does not change; no count changed.

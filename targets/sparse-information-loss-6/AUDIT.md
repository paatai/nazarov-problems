Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss-6` (N028: further parts of the two constructors; 30 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14: "How much information will be lost on this way?" This folder continues `targets/sparse-information-loss-5` (one weight, texts A) and `targets/sparse-information-loss-5B` (different weights, texts B). N028 is solved (panel 3:0, 29 December 2026); nothing here changes the label.

## Verdict (30 December 2026, 10:47 PT)

| Text | Content | Hostile audit | Blind reconstruction | Label |
|---|---|---|---|---|
| B2 | different weights, all components: exponent of [w⃗] | VALID | PROVED, level 1 | verified |
| B3 | different weights, all components: best power of the norm | VALID (n = 1, p_min > 2: computer-assisted) | PROVED, level 1 (same lemma for n = 1) | verified |
| A5 | one weight, p < 2, all n, m: only big jumps of σ are an obstacle; flat weights | VALID | PROVED, level 1 | verified |
| A4 (in the folder `-5`) | one weight, p < 2, n = m = 2, all sparse families | VALID, computer-assisted | **none**. A second proof from A6 in `note_descent.md` (half a page; not yet read by a second reader) | **claimed** |
| A6 | one weight, p < 2, n = 3, m = 2, all sparse families | VALID, computer-assisted | PROVED, level 2, computer-assisted with an own certificate | verified |
| Errata B | no error; Lemma 14 of `constructor_B.md` now with interval arithmetic | not audited; the integrator ran the programs once more: verified | not needed | supplement |

**What is proved now** (q_1 ≤ … ≤ q_{m+1} are p′, p_1, …, p_m in increasing order, p_min = q_1, S_k = 1/q_1+…+1/q_k, ε_k = m+1−k+(k−S_k)/min(S_k,½), κ_k = m−k+k·max(2,1/S_k); N_2 = largest norm of all components R_j^{(i)}):

1. *Exponent of [w⃗], all n ≥ 1, p > 1.* 1/(p·min_{k≤m}ε_k) ≤ γ_2 ≤ 1/(p·min(ε_1,…,ε_{m−1},2m−2+2/q_{m+1})). Equal for all m ≥ 5; for m = 3 if and only if q_1 ≤ 2+2/q_4; for m = 4 if and only if q_1 ≤ 3+2/q_5 or 1/q_1+1/q_2 ≥ (2+1/q_5)^{−1}; never for m = 2.
2. *Best power of N_2.* 1+1/(m+1) if p_min ≤ 2, so for all p ≥ 2, all n ≥ 1, m ≥ 2; 1+1/min_{k≤m−1}κ_k for m ≥ 3 and all p > 1; for m = 2, p_min > 2 between 1+1/(1+p_min) and 4/3, and equal to the first number for n = 1.
3. *One weight, p < 2, all n, m.* If σ = w^{−1/(mp−1)} is flat (neighbouring cubes have almost the same σ-measure), then ‖A‖ ≤ C[w]^γN_2 and ‖A‖ ≤ CN_2^β with γ = max(1/(mp+p′),1/(2mp+p−2)), β = 1+max(1/(m−1+p′),1/(2m)). Theorem 7 of A5: an m-linear L log L inequality in all dimensions with an additional term over the places where σ jumps.
4. *One weight, p < 2, n = 3, m = 2, all Λ-Carleson families (A6; computer-assisted).* ‖A‖ ≤ C[w]^γN_2 and ‖A‖ ≤ CN_2^β with γ = max(1/(2p+p′),1/(5p−2)), β = 1+max(1/(1+p′),1/4); neither can be lowered. Theorem 9(a) of A6: a bilinear L log L theorem on the cubes of ℝ³. *Claimed only:* the same for n = m = 2 (A4).

**What stays open:** the exponent of [w⃗] for m = 2, n ≥ 2 (for p = 2, p_1 = p_2 = 4 between 1/6 and 1/5), and for m = 3, 4 outside of the conditions in 1; the power of the norm for m = 2, n ≥ 2, p_min > 2; one weight, p < 2, mp < 2+p′, for n ≥ 4 and for n = 2, 3, m ≥ 3 (for n = m = 2 the answer is claimed, A4); the logarithms; p ≤ 1; matrix weights.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_B2.md` | b2c0f17bf570f437b55d4d0e0a337d05 | corrected text; audited version fc2e30835ea9d282f16297bebf7309fe |
| `constructor_B3.md` | aa02d8659882d99b036384bdcce2d323 | corrected text; audited version 7a4c5fadaa9c080f79bb0adaa8eed595 |
| `constructor_B_errata.md` | 2d7ab1e48b0df8bb23ac2e8cf103a02d | unchanged; its programs are in `code_B/` |
| `constructor_A5.md` | d67caf04756fadf49754e8841317084e | corrected text; audited version 5a517ae309fca61ad262e8c5000c6013 |
| `constructor_A6.md` | 1c3bad94af90d4e2620b498dc7d530f7 | corrected text; audited version eaf192d38fb2209898dfd44195138c69; programs and certificate in `code_A/` |
| `erratum_A4.md` | 1e1a1f4f38e39b37fc315c8566c90cb0 | erratum to `../sparse-information-loss-5/constructor_A4.md` (2f073ecb34863606d61ea7bc2b927392) |
| `note_descent.md` | 07dc094bd94709fa80a307d3564e0f83 | by the integrator: the L log L inequality for (n+1,m) implies the one for (n,m); so A6 implies Theorems 5, 6 and Corollary 2 of A4. Not yet read by a second reader |
| `audit_hostile.md` (= `EX/n028_more_audit_hostile.md`) | 1ee54cf2d28e31a5f73acd1e241e40a6 | hostile audit of B2, B3, A4, A5, A6, finished 09:38 PT; programs in `audit_code/` |
| `blind_statements_B2B3.md`, `blind_statements_A5A6.md` | eceae46b06db55c29976f06804436bf2, a57a6034baa4c2b9ab095d2d721641b5 | statements given to the blind reader |
| `blind_statements_A6_level2.md` | b73a1a2acefa105be33f0a09da5f526a | level 2 for A6: the functional with its coefficients and the statements of the key lemmas, without proofs and without the certificate |
| `blind_reconstruction.md` (= `EX/n028_more_blind_reconstruction.md`) | f7366157f72834186a839265cd057d4a | final version, 11:54 PT; all claims of B2, B3, A5 PROVED at level 1, all claims of A6 at level 2 (Sections 18–20) |
| `code_blind/` (= `EX/n028_more_blind_code/`; the report uses the name `n028_more_blind_code`) | | programs of the blind reader; Section 19 is a computer-assisted proof (`README.md` there, part A). Its file `nodes.npz` (7 MB) is not stored; `search.py` makes it again in a few minutes |
| `code_B/` | | programs of `constructor_B_errata.md` (`verify_iv.py`, `verify_iv.c`, `iv_table.txt`, `cert_i1.json`, `verify_iv.log`); since 31 December also the programs of the numerical remarks in Section 5 of `constructor_B3.md`, see the last note of this file |
| `code_integrator/` | | exact test of the exponents; logs of the repeated runs of all certificates (`certificates.log`, `blind_certificate.log`, `errata_B.log`); control of `note_descent.md` |

## Verdicts, claim by claim

| Claim | sheet | paper (Part II) | hostile audit | blind reconstruction |
|---|---|---|---|---|
| B2, Theorem 4(a), upper bound | Theorem 13(d) | Theorem 1(a) | VALID, with (log)^m | PROVED, with one logarithm (Sections 1–3) |
| B2, Theorem 4(b), examples for every k | Theorem 13(d) | Theorem 1(b) | VALID, with (log)^(−2) | PROVED, with (log)^(−3/2) (Section 4) |
| B2, Corollary 1 | Theorem 13(d) | Corollary 2 | VALID; exact condition for m = 4 found | PROVED, for m = 4 with 1/q_1+1/q_2 ≥ ½ (Section 5) |
| B3, Theorem 5(a), upper bound | Theorem 13(e) | Theorem 3(a) | VALID, with (log)^(m+1) | PROVED, with (log)² (Section 6) |
| B3, Theorem 5(b), (c) | Theorem 13(e) | Theorem 3(b), Corollary 4 | VALID | PROVED (Sections 4, 7) |
| B3, Theorem 5(d), n = 1 | Theorem 13(e) | Theorem 3(c) | VALID, relative to [B, Lemma 14] | PROVED, relative to the same lemma in the form of Part I, Lemma 6.3 (Section 7) |
| A5, Theorem 7 | open list (in words) | — | VALID | PROVED (Sections 9–12) |
| A5, Theorem 8 | Theorem 11(d) | — | VALID | PROVED (Section 13) |
| A4, Theorems 5, 6, Corollary 2, Proposition 5 | remark after Theorem 11, marked as claimed | — | VALID | none; Theorems 5, 6 and Corollary 2 also by `note_descent.md` |
| A6, Theorem 9(a) | Theorem 12(b) | — | VALID | PROVED at level 2: own proofs of Lemmas 1–3, own certificate for (3.2) with δ = 0.005 (1025 nodes, ball arithmetic at and between the nodes), own passage to L log L (Sections 18, 19, 20.1, 20.2) |
| A6, Theorem 9(b), (c) | Theorem 11(e) | — | VALID | PROVED: (a) ⟹ (b) ⟹ (c) at level 1 (Sections 13(b), 15, 16), with (a) at level 2 |
| A6, Proposition 10 (criterion for all n, m) | — | — | VALID | PROVED at level 2 (Sections 18, 20.1, 20.2, 16) |

## Issues of the hostile audit and where they are carried out

No fatal issue, nothing "to be fixed". The six remarks:

| No. | Remark | Carried out |
|---|---|---|
| 1 | B2, m = 4: the condition can be made exact | `constructor_B2.md`, Corollary 1(ii) and Section 4; paper, Corollary 2 and Section 6.2; sheet, Theorem 13(d) |
| 2 | B2: ε_m does not occur in 𝔢, so the bounds differ outside of the condition | `constructor_B2.md`, Theorem 4(a), Corollary 1(iii); paper, Corollary 2; sheet |
| 3 | B3, Theorem 5(d): "computer-assisted" belongs into the statement | `constructor_B3.md`; paper, Theorem 3(c), Corollary 4(c) and Remark 5.6; sheet, Theorem 13(e) |
| 4 | A6, Lemma 4: the certificate is the corrected one | `constructor_A6.md`, Lemma 4 |
| 5 | A4, Section 9: remark on n = 4, 5, 7 not reliable | `erratum_A4.md`; `constructor_A6.md`, Section 5 |
| 6 | credit: Lerner, arXiv:1910.07245, Lemma 2.4 (m = 1). *The integrator read the statement at the source* | `constructor_A5.md`, `constructor_A6.md`, `erratum_A4.md`; sheet, credit paragraph and list of references |

## What the integrator has checked

* **Different weights.** The proofs of the blind reader were derived again line by line while the paper was written. No gap was found. Both paper auditors derived them again, too: VALID. The exponents were tested in exact arithmetic for 6000 random exponent vectors and all index sets (`code_integrator/exponents.py`): e(I) ≥ 𝔢, κ(I) ≥ 𝔫, the equivalences for m = 2, 3, 4 and all m ≥ 5, and the table for p_1 = … = p_m = p′.
* **A6, A4.** The constructor's program for the certificate of A6 and the auditor's programs for A4 and A6 were run once more on another machine, with the result "verified" (`code_integrator/certificates.log`). The certificate of the blind reader was computed again with his programs and passed his check (`code_integrator/blind_certificate.log`). So the inequality (3.2) for n = 3, m = 2 has two different certificates and three checking programs. The texts A4, A5 and A6 were *not* derived again by the integrator; of the blind report he read Sections 13(b) and 15–20.
* **Errata of constructor B.** The programs in `code_B/` were run once more: same table, "verified" (`code_integrator/errata_B.log`).

## Where the results are recorded

* Sheet N028: B2, B3 and A5 in Theorems 11(d), 13(d), (e); A6 in Theorems 11(e) and 12(b), marked "computer-assisted"; A4 in a remark after Theorem 11, marked "claimed, not verified".
* Paper: B2 and B3 are in `paper/sparse-information-loss-different-weights-2` ("Part II", 15 pages, final, passed two independent paper audits on 30 December 2026). The existing papers are not changed. A5 and A6 are in no paper. Together with `note_descent.md` they are material for one separate paper on L log L theorems in higher dimensions, a continuation of `paper/multilinear-llogl`; not started.

## Recorded

30 December 2026, 11:08 PT. Published in commit 5076e0d02 (10:49 PT). Entered: `problems.yaml` (N028; its target stays `sparse-information-loss-5B`), `catalog/openness/A2_weights.md` (P103-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N028 stays **solved**; no count changed. The texts A4 and A6 were not entered as results then.

Added at 12:20 PT: the text A6 is a theorem of the sheet now (version 4 of the integration, commit b14a8a216, 12:16 PT). Entered: `problems.yaml` (N028), `catalog/openness/A2_weights.md` (P103-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and a note in `paper/multilinear-llogl/STATUS.md`. The text A4 stays marked as claimed.

31 December 2026, 05:27 PT: N028 is **partial** again (it was "solved" from 29 to 31 December). No theorem of this folder changes. Two new readers applied the strict rule of 30 December, 75:25 and 85:15 (`catalog/recheck/strict_1231_2.md`, `strict_1231_6.md`): the question on the sheet names classes that are not covered, above all the most usual bilinear case (all components together, different weights, m = 2, n ≥ 2), and also target exponents p ≤ 1, weak-type and endpoint bounds, and matrix weights.

31 December 2026, 15:03 PT: **Programs of the numerical remarks in Section 5 of `constructor_B3.md`.** The text names `lp_n2.py`, `nf_lp.py`, `ratio_test.py`, `ratio_test2.py`, `minpot2.py`, `minpot_n2.py`, `minpot_chk.py` and the output `o1_tests.log`; they were not in the repository. They are in `code_B/` now, unchanged, together with `club_test.py` (its output is in the same log) and with `fock_socp.py`, `kappa.py`, `minpot.py`, which the others import. They are search programs in ordinary floating-point numbers. No theorem depends on them: the text marks these remarks as numerical and says that they are not used anywhere, and the hostile audit has them in its list "not checked", with the same remark.
* Run once more today: `ratio_test2.py 7`, `minpot_chk.py`, `minpot_n2.py 3`, `club_test.py 1`: all numbers of `o1_tests.log` again. `minpot2.py 1`: the largest value is .953 (text: 0.95 for n = 1). `ratio_test.py 1`: 1.037 and 1.023, larger than 1 as the text says. `lp_n2.py 8 .85` and `nf_lp.py .5 6 1 2 0 40 20`: both linear programmes have a solution with a margin (.386 and .335), as in the notes of the constructor.
* A help for reading the log: in the output of `minpot_chk.py` the first value, 1.0759, belongs to the coarse grid N = 20. For the same function the grids N = 40 and N = 64 give .264 and .226. So it is an effect of the grid, not an example against statement (b) of the text.

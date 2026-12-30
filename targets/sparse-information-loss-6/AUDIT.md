Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss-6` (N028: further parts of the two constructors; 30 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14: "How much information will be lost on this way?" This folder continues `targets/sparse-information-loss-5` (one weight, texts A) and `targets/sparse-information-loss-5B` (different weights, texts B). N028 is solved (panel 3:0, 29 December 2026); nothing here changes the label.

## Verdict (30 December 2026, 10:47 PT)

| Text | Content | Hostile audit | Blind reconstruction | Label |
|---|---|---|---|---|
| B2 | different weights, all components: exponent of [w⃗] | VALID | PROVED, level 1 | verified |
| B3 | different weights, all components: best power of the norm | VALID (n = 1, p_min > 2: computer-assisted) | PROVED, level 1 (same lemma for n = 1) | verified |
| A5 | one weight, p < 2, all n, m: only big jumps of σ are an obstacle; flat weights | VALID | PROVED, level 1 | verified |
| A4 (in the folder `-5`) | one weight, p < 2, n = m = 2, all sparse families | VALID, computer-assisted | **none** | claimed, blind reconstruction pending |
| A6 | one weight, p < 2, n = 3, m = 2, all sparse families | VALID, computer-assisted | **not finished** (see below) | claimed, blind reconstruction pending |
| Errata B | no error; Lemma 14 of `constructor_B.md` now with interval arithmetic | not audited | not needed | supplement |

**What is proved now** (q_1 ≤ … ≤ q_{m+1} are p′, p_1, …, p_m in increasing order, p_min = q_1, S_k = 1/q_1+…+1/q_k, ε_k = m+1−k+(k−S_k)/min(S_k,½), κ_k = m−k+k·max(2,1/S_k); N_2 = largest norm of all components R_j^{(i)}):

1. *Exponent of [w⃗], all n ≥ 1, p > 1.* 1/(p·min_{k≤m}ε_k) ≤ γ_2 ≤ 1/(p·min(ε_1,…,ε_{m−1},2m−2+2/q_{m+1})). Equal for all m ≥ 5; for m = 3 if and only if q_1 ≤ 2+2/q_4; for m = 4 if and only if q_1 ≤ 3+2/q_5 or 1/q_1+1/q_2 ≥ (2+1/q_5)^{−1}; never for m = 2.
2. *Best power of N_2.* 1+1/(m+1) if p_min ≤ 2, so for all p ≥ 2, all n ≥ 1, m ≥ 2; 1+1/min_{k≤m−1}κ_k for m ≥ 3 and all p > 1; for m = 2, p_min > 2 between 1+1/(1+p_min) and 4/3, and equal to the first number for n = 1.
3. *One weight, p < 2, all n, m.* If σ = w^{−1/(mp−1)} is flat (neighbouring cubes have almost the same σ-measure), then ‖A‖ ≤ C[w]^γN_2 and ‖A‖ ≤ CN_2^β with γ = max(1/(mp+p′),1/(2mp+p−2)), β = 1+max(1/(m−1+p′),1/(2m)). Theorem 7 of A5: an m-linear L log L inequality in all dimensions with an additional term over the places where σ jumps.

**What stays open:** the exponent of [w⃗] for m = 2, n ≥ 2 (for p = 2, p_1 = p_2 = 4 between 1/6 and 1/5), and for m = 3, 4 outside of the conditions in 1; the power of the norm for m = 2, n ≥ 2, p_min > 2; one weight, p < 2, mp < 2+p′, for n ≥ 4 and for n = 2, 3, m ≥ 3 (and, until A4 and A6 have a blind reconstruction, also n = 2, 3, m = 2); the logarithms; p ≤ 1; matrix weights.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_B2.md` | b2c0f17bf570f437b55d4d0e0a337d05 | corrected text; audited version fc2e30835ea9d282f16297bebf7309fe |
| `constructor_B3.md` | aa02d8659882d99b036384bdcce2d323 | corrected text; audited version 7a4c5fadaa9c080f79bb0adaa8eed595 |
| `constructor_B_errata.md` | 2d7ab1e48b0df8bb23ac2e8cf103a02d | unchanged. Its programs (`code_B/verify_iv.py`, `verify_iv.c`, `iv_table.txt`, `verify_iv.log`) have not reached the integrator |
| `constructor_A5.md` | d67caf04756fadf49754e8841317084e | corrected text; audited version 5a517ae309fca61ad262e8c5000c6013 |
| `constructor_A6.md` | 83891358287ace185ac43c4e4f2e484d | corrected text; audited version eaf192d38fb2209898dfd44195138c69; programs and certificate in `code_A/` |
| `erratum_A4.md` | 764556671e00c4f5a9b53892876d56f6 | erratum to `../sparse-information-loss-5/constructor_A4.md` (2f073ecb34863606d61ea7bc2b927392) |
| `audit_hostile.md` (= `EX/n028_more_audit_hostile.md`) | 1ee54cf2d28e31a5f73acd1e241e40a6 | hostile audit of B2, B3, A4, A5, A6, finished 09:38 PT; programs in `audit_code/` |
| `blind_statements_B2B3.md`, `blind_statements_A5A6.md` | eceae46b06db55c29976f06804436bf2, a57a6034baa4c2b9ab095d2d721641b5 | statements given to the blind reader |
| `blind_reconstruction.md` (= `EX/n028_more_blind_reconstruction.md`) | e506845a0cab701bd51fb610863c2693 | **state of 10:37 PT**; Part I (B2, B3) and A5 are finished, A6 is in work. The final version has to be copied here |
| `code_integrator/` | | exact test of the exponents; logs of the repeated certificate runs |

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
| A4, Theorems 5, 6, Corollary 2, Proposition 5 | not yet | — | VALID | none |
| A6, Theorem 9, Proposition 10 | not yet | — | VALID | in work: the steps from (a) to (b) and (c) are proved (Section 16), (a) is not |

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
* **A6, A4.** The constructor's program for the certificate of A6 and the auditor's programs for A4 and A6 were run once more on another machine, with the result "verified" (`code_integrator/certificates.log`). The texts A4, A5 and A6 were *not* derived again by the integrator.
* **Not checked:** the errata program (not received).

## Where the results are recorded

* Sheet N028: short items for B2, B3 and A5 (pairs in the integration package; group "now"). For A4 and A6 a second group of pairs is ready; it may be used only when a blind reconstruction of **both** texts says PROVED.
* Paper: B2 and B3 are in `paper/sparse-information-loss-different-weights-2` ("Part II", 15 pages, final, passed two independent paper audits on 30 December 2026). The existing papers are not changed. A5 is in no paper; if A4 and A6 are confirmed, A4–A6 together are material for a separate paper on L log L theorems in higher dimensions.

## Recorded

30 December 2026, 11:08 PT. Published in commit 5076e0d02 (10:49 PT). Entered: `problems.yaml` (N028; its target stays `sparse-information-loss-5B`), `catalog/openness/A2_weights.md` (P103-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N028 stays **solved**; no count changed. The texts A4 and A6 are not entered as results.

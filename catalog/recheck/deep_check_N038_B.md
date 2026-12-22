Curated by Paata Ivanisvili

# N038: second deep reading (reader B) of a claimed solution

First version 2026-12-22, 00:15 Pacific time. **Work in progress: the verdict is provisional.**
Reader A works independently; I have not opened `deep_check_N038_A.md`.

## 1. Table statement (provisional)

| item | state |
|---|---|
| Claim | Fav(K_n) ~ C log n / n with an explicit C = 4.9016..., hence c log n/n <= Fav(K_n) <= B log n/n for n >= 2 |
| Source | Y. Peng, H. Tang, Z. Zheng, preprint 2612.01998v2, 14 December 2026, 28 pp. |
| Fits the question of the sheet | yes, completely (same normalisation, all n >= 2, explicit comparison function log n/n) |
| Provisional verdict | no error found so far; one proposition (Prop. "compact", Section 8) is **not** proved in the text: it rests on a large finite certificate which is not printed. I am replacing it by an own argument with an own program. Until that is finished the verdict cannot be better than "open at one place" |

## 2. What has been read so far (backwards from the final theorem)

| part of the paper | state |
|---|---|
| Theorem 1.1, Corollary 1.2 from Proposition "three" (Section 2) | checked line by line, correct |
| exchange of n -> infinity with the sum over the exceptional directions s_j = 4^{-j}/2 | checked, correct: domination by C 8^{-j} for j <= n/2, trivial hull bound for j > n/2 |
| coefficient C | checked by hand and numerically (4.90167) |
| Section 7, proof of (n/log n) int_c^1 L_n -> 0 from Prop. compact and Lemma cubic | checked, correct |
| Section 7, Lemma cubic | to do |
| Section 8, Prop. compact | analytic part being checked; certificate: see 3 |
| Section 6 (Laplace functional, blocks), Section 5 (covariance, third moments), Section 4 (stopping lemma), Section 3 (local law) | read once, line-by-line check to do |

## 3. The finite certificate

Prop. compact says: for 1/2 < c < 1 there are B_c and W_c in L^1([c,1]) with E_j/D_k <= B_c(1 + j + W_c(t)) for k >= j.
The paper splits [c,1] into eight rows. The witnesses are not in the text; three rows (around t = 3/4 and the last two rows up to t = 1) are only outlined.
The formal proof does not count here. Plan: rows away from t = 3/4 and t = 1 by an inverse-square test with own rational test functions and interval arithmetic; a window around 3/4 and a window [0.996, 1] by a shorter argument of my own (change of the digit law for a block of digits, plain L^2 decay after the block). First floating-point experiments say that this closes with a margin of about 8 % near t = 1 and about 20 % near t = 3/4.

What depends on the certificate: only the statement (n/log n) int_c^1 L_n -> 0, and only qualitatively. The constant C does not depend on it.

## 4. Own numerics (double precision, exact sorting of the intervals, stratified quadrature)

| n | Fav(K_n) | n Fav(K_n) | n Fav(K_n)/log n |
|---|---|---|---|
| 2 | 0.92790 | 1.8558 | 2.677 |
| 3 | 0.84359 | 2.5308 | 2.304 |
| 4 | 0.77866 | 3.1146 | 2.247 |
| 5 | 0.72606 | 3.6303 | 2.256 |
| 6 | 0.68221 | 4.0932 | 2.285 |
| 7 | 0.64493 | 4.5145 | 2.320 |
| 8 | 0.61272 | 4.9018 | 2.357 |
| 9 | 0.58451 | 5.2606 | 2.394 |
| 10 | 0.55952 | 5.5952 | 2.430 |

The quotient grows slowly after n = 4; this is consistent with the claimed limit 4.90 and with the lower bound c log n/n, but it is no evidence for the value of the constant.

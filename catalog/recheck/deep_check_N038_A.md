Curated by Paata Ivanisvili

# First deep reading (A) of a claimed solution of N038: Fav(K_n) ~ C log n / n

FIRST VERSION, Monday 21 December 2026, 23:56 PT. Work started 23:41 PT. **No verdict yet.** Third-party sources only in /tmp.

Source: Y. Peng, H. Tang, Z. Zheng, *The exact asymptotic for the Favard length of the four-corner Cantor set*, Hexagon preprint 2612.01998v2 (14 December 2026, 28 pp.). PDF md5 1dc620ac1d02d62e36db3531f2af8f50, TeX md5 (zip) aa31de2e886621b0f47a08d024c38ae5. Version 2 is the latest; the file of version 1 is no longer offered. The certificates are not in the TeX source; they are only in the formal files of a public repository.

## State of the reading

| Part | State |
|---|---|
| Section 2 (reduction, two changes of scale, angular coefficient) | read, every formula recomputed: correct |
| Lemma 3.1 (localized second moment) | read line by line: correct |
| Lemma 4.1 (stopping estimate), estimates (4.6) = "near", (2.3) = "rough" near t = 1/2 | read line by line: correct, **no certificate is used** |
| Section 5 (third moment), Section 6 (Laplace transform), Section 7 (cubic exterior estimate) | not finished |
| Proposition 4.2 (integrable bound for E_j/D_k on [c,1], c > 1/2) | **depends on finite certificates**; not checked |

## What is already clear

1. With Lemma 4.1 and (2.3) the part of the integral of |C_n + tC_n| over 1/2 <= t <= 1/2 + b is O(log n/n) without any computation. The logarithm comes from t = 1/2 + h, 1/n < h < b (projection onto an interval at t = 1/2).
2. For the order of magnitude (this is all that the sheet asks) only one more estimate is needed: int_c^1 E_r/D dt <= C r with r ~ log n. It is contained in Proposition 4.2.
3. Such an estimate cannot be avoided: P_n >= 1/E_n by Cauchy-Schwarz, so the upper bound B log n/n implies int_c^1 n/E_n dt <= C log n.

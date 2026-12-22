Curated by Paata Ivanisvili

# Blind reconstruction A — target `jlm-constants-2` (problem N076)

Level 1: only the hypotheses and the claims were seen. FIRST VERSION (saved early; numerics and literature still to come).

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Formula Z_p = \|∫_p^q x log x dx\|, Z_0 = e²/4 | VALID | §1 |
| Theorem 1: both one-sided limits equal −(2/3)δ³, all 1 < α < 2, all δ > 0 | VALID | §2–§6 |
| Theorem 1: two-sided L(α,δ) = −(2/3)δ³ | VALID | §6 |
| Theorem 2: tails with constant −Z_p for p ∈ [0,1) and p > 1 | VALID | §2–§5, §7 |
| Theorem 2: L(2,δ) | VALID; moreover the minimum is always Z_{1+δ} | §1(e), §7 |

The proofs are self-contained (Jensen's formula, Jensen's inequality, Rouché, Gaussian density, Stirling). The two theorems of Ghosh and Nishry are not used.

## Route in a few lines

R = r², b_k² = R^k/k!, U(t) = mean of log|F| on |z| = t.
1. {n(r) ≥ N} (N > R) or {n(r) ≤ N} (N < R) forces, by Jensen's formula between the radii r and √N, U(r) ≤ U(√N) + (N/2)log(R/N); and U(√N) ≤ N/2 + O(log r) outside an event of probability exp(−r^6/2). So U(r) ≤ (R/2)(1 − ψ(N/R)) + O(log r).
2. E exp(−(2−η)mU(r)) is at most E ∏_{j<m}|F(re^{2πij/m})|^{−(2−η)} (convexity of exp and rotation invariance, no net), and this is explicit: the covariance matrix is circulant with determinant ≥ ∏_{k∈W} m b_k² for any window W of m consecutive integers. Chernoff with W = {k : ψ(k/R) < ψ(N/R)} gives exp(−R² Z_{N/R} + O(m log r)).
3. Converse: make the N-th Taylor term dominate on |z| = r, but suppress only the coefficients with b_k² ≥ r^{−20} b_N²; Rouché gives n(r) = N at cost R² Z_{N/R} + O(m log r).
4. For N − R = ±δr^α one has m = O(r^α) and R² Z_{N/R} ~ (2/3)δ³ r^{3α−2}, and r^α log r = o(r^{3α−2}) exactly when α > 1.

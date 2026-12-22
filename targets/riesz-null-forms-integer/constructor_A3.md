Curated by Paata Ivanisvili

# Small codimension and large order: d−s ≤ 12 for s ≤ 100, d−s ≤ 10 for s ≤ 200, d−s ≤ 8 for s ≤ 400

Constructor A. Tuesday 22 December 2026. DRAFT, not frozen (rows for larger s are being computed). New results after `constructor_A.md` ([A]) and `constructor_A2.md`. Notation of [A]. [I] = `targets/riesz-square-function/constructor_A.md`.

**Status of the rows of Table 4 marked "verified": PROVED** (to be audited), by Proposition 2.6 and Theorem 3 of [A] and an exact finite computation, `code_A3/verify_strip.py` (standard library; about 2.5 minutes for the three rows on a loaded machine).

---

# 1. Claims

> **Theorem 7.** Every pair (s₁,d₁) of Table 4 is positive. Consequently (s,d) is positive
>  (i) for every real s with 1 < s ≤ s₁−1 and every integer d with s < d ≤ s+(d₁−s₁); (ii) for s = s₁ and every integer d with s₁ < d ≤ d₁.
> For all these pairs the consequences of Theorem 2 of [A] hold.

**Table 4**

| s₁ | d₁ | d₁−s₁ | l₀ | null forms | status | range given by (i) |
|---|---|---|---|---|---|---|
| 101 | 113 | 12 | 6 | 30 | verified | 1 < s ≤ 100, d−s ≤ 12 |
| 201 | 211 | 10 | 6 | 42 | verified | 1 < s ≤ 200, d−s ≤ 10 |
| 401 | 409 | 8 | 7 | 50 | verified | 1 < s ≤ 400, d−s ≤ 8 |

**For the problems.** For integers n: if E ⊂ ℝ^d is n-AD-regular (N046), or 0 < H^n(E) < ∞ (N050), or more generally for the criteria of N037, the statements of [A], Theorem 2(iii), hold for all n ≤ 400 with d−n ≤ 8, all n ≤ 200 with d−n ≤ 10, and all n ≤ 100 with d−n ≤ 12. For non-integer s: N041 and N045 in the same ranges. Before, for d ≥ 51 this was known only for d−n ≤ 3, for s ≤ 13, and in the rectangles of Table 2 of [A] (s ≤ 49).

---

# 2. The forms

For s₁ = 2H−1 the form is B = VL with L = L₀+Σ_tκ_tL_t. L₀ is the function of [I] (β(H,0) = 1, β(1,0) = −1). For a triple t = (p,q,r) of integers 0 ≤ p < q < r with p+q+r = H, L_t has β(q,p) = β(r,q) = 1, β(r,p) = −1, i.e. L_t is the antisymmetrization of P^{p−H}Q^{q−H}R^{r−H} multiplied by R. So VL_t is a null form (its vertex sum is 0), all exponents are non-negative, u+v ≤ H, and Σ_uβ(u,0) = 0 (for p = 0 the contributions of (q,0) and (r,0) cancel). So L satisfies the hypotheses of Proposition 2.6 of [A], and its multipliers are positive factors times
  𝒫(X_l,e), 𝒫(X,e) = Σ_{u+v≥2}β(u,v)r(u+v)∏_{j<v}|a_j|²·η^{−1}Im∏_{j=v}^{u−1}a_j, (2.10) of [A].
The triples have p ≤ 4 and q in a sparse set that grows geometrically (ratio 1.25 to 1.4), so their number grows only like log H.

**Criterion.** Let k ≥ 0 and c > 0 be integers. If all coefficients of (X′+e+c)^k𝒫(X_{l₀}+X′,e) as a polynomial in X′ and e are ≥ 0 and its constant term is > 0, then 𝒫(X_l,e) > 0 for all l ≥ l₀ and e ≥ 0, because X_l is increasing in l ≥ 0. For l < l₀ it is enough that all coefficients of (e+c)^k𝒫(X_l,e) are ≥ 0 and the constant term is > 0.

**Proof of Theorem 7.** `code_A3/verify_strip.py` reads (s₁, d₁, l₀, k, c, κ_t) from `code_A3/certificates_strip.json` and checks, with integers and rational numbers only: the conditions on β; the vertex sum VL = 2(s₁−1)p_{s₁} as an identity between Laurent polynomials; and the criterion. By Proposition 2.6 of [A], (s₁,d₁) is positive. (i) and (ii) are Theorem 3 of [A] with j = s₁−s ≥ 1, j ≤ d₁−d. ∎

---

# 3. Checks, and what the numerics say about larger s

1. The verifier recomputes the known pair (49,57) of Table 2 of [A] with 22 null forms.
2. [numerical] With this family and this criterion (linear programming), the largest codimension that works decreases slowly with s: 12 at s = 101 (14 fails), 10 at s = 201 (12 fails), at least 8 at s = 401 (10 fails). It is not known whether the true width of the strip of positive pairs tends to a positive limit as s → ∞. The dual certificates of `constructor_A2.md` show that it is at most 35 for s ≥ 62; numerically the width is below 30 for s = 10001.
3. [numerical] Forms with a fixed finite set of null-form indices (independent of s) appear to fail for d−s = 4, 5 when s → ∞; for d−s = 5 the largest index that is needed roughly doubled when s was multiplied by 4 (growth like s^{1/2}). A proof for all s at a fixed codimension therefore seems to need an asymptotic analysis, not one more certificate.
4. [numerical] For all dimensions at once the largest order is between 13 and 15: for s = 15 the best margin of linear programming in the class (K1), (K2) with K ≤ 7 tends to about −4·10⁻⁴ (−4.0·10⁻⁴ for K = 6, −3.8·10⁻⁴ for K = 7).

---

# 4. Proposed text for the sheets (LaTeX)

To be written when Table 4 is final.

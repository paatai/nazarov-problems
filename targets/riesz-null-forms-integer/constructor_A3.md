Curated by Paata Ivanisvili

# Small codimension and large order: d−s ≤ 11 for s ≤ 400, d−s ≤ 13 for s ≤ 200, d−s ≤ 14 for s ≤ 100

Constructor A. Tuesday 22 December 2026. New results after `constructor_A.md` ([A]) and `constructor_A2.md` ([A2]). Notation of [A]. [I] = `targets/riesz-square-function/constructor_A.md`.

**Status: PROVED** (to be audited), by Proposition 2.6 and Theorem 3 of [A] and an exact finite computation, `code_A3/verify_strip.py` (standard library).

**What is new:** for codimension d−s between 4 and 16 the pairs were known only for d ≤ 50, for s ≤ 13, and in the rectangles of Table 2 of [A] (s ≤ 48). They are now positive for all real s up to 48, 60, 100, 200 or 400, depending on the codimension. A sparse family of null forms (about 25 to 90 coefficients) and a stronger positivity criterion make these large orders accessible.

---

# 1. Claims

> **Theorem 7.** Every pair (s₁,d₁) of Table 4 is positive. Consequently (s,d) is positive
>  (i) for every real s with 1 < s ≤ s₁−1 and every integer d with s < d ≤ s+(d₁−s₁); (ii) for s = s₁ and every integer d with s₁ < d ≤ d₁.
> For all these pairs the consequences of Theorem 2 of [A] hold.

**Table 4** (l₀, k: parameters of the criterion in Section 2)

| s₁ | d₁ | d₁−s₁ | l₀ | k | null forms | range given by (i) |
|---|---|---|---|---|---|---|
| 49 | 65 | 16 | 5 | 60 | 25 | 1 < s ≤ 48, d−s ≤ 16 |
| 61 | 76 | 15 | 6 | 60 | 35 | 1 < s ≤ 60, d−s ≤ 15 |
| 101 | 115 | 14 | 7 | 60 | 50 | 1 < s ≤ 100, d−s ≤ 14 |
| 201 | 214 | 13 | 8 | 90 | 87 | 1 < s ≤ 200, d−s ≤ 13 |
| 401 | 412 | 11 | 8 | 40 | 85 | 1 < s ≤ 400, d−s ≤ 11 |

**All ranges together** (Theorem 1 of [A] and Theorem 7): for a codimension bound m, all pairs with d−s ≤ m and s ≤ S(m) (s real) are positive, where

| m | ≤ 3 | ≤ 11 | ≤ 13 | ≤ 14 | ≤ 15 | ≤ 16 | ≤ 18 | ≤ 20 | ≤ 22 | ≤ 24 | ≤ 26 | ≤ 28 | ≤ 30 | ≤ 32 | ≤ 37 | ≤ 39 | ≤ 41 | any |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S(m) | ∞ | 400 | 200 | 100 | 60 | 48 | 34 | 32 | 30 | 28 | 26 | 24 | 22 | 20 | 18 | 16 | 14 | 13 |

and all pairs with d ≤ 50. (The columns m ≥ 17 come from Table 2 of [A], the last one from Theorem 1(a) of [A].) On the other side, [A2] shows that no pair with s ≥ 62, d−s ≥ 36, or with s ≥ 32, d−s ≥ 60, is positive.

**For the problems.** For integers n: if E ⊂ ℝ^d and E or a measure on it is as in N046 (n-AD-regular), N050 (0 < H^n(E) < ∞) or N037, the conclusions of [A], Theorem 2(iii), hold in all these ranges; for example for all n ≤ 400 with d−n ≤ 11. For non-integer s, N041, N045 and N056 have the answers of [A], Theorem 2(i), (ii), in the same ranges.

---

# 2. The forms and the criterion

For s₁ = 2H−1 the form is B = VL with L = L₀+Σ_tκ_tL_t. L₀ is the function of [I] (β(H,0) = 1, β(1,0) = −1). For a triple t = (p,q,r) of integers 0 ≤ p < q < r with p+q+r = H, L_t has β(q,p) = β(r,q) = 1, β(r,p) = −1, i.e. L_t is R times the antisymmetrization of P^{p−H}Q^{q−H}R^{r−H}. So VL_t is a null form (its vertex sum is 0), v ≥ 0 and u+v ≤ H for all pairs, and Σ_uβ(u,0) = 0 (for p = 0 the contributions of (q,0) and (r,0) cancel). So L satisfies the hypotheses of Proposition 2.6 of [A], and its multipliers are positive factors times 𝒫(X_l,e),
  𝒫(X,e) = Σ_{u+v≥2}β(u,v)r(u+v)∏_{j<v}|a_j|²·η^{−1}Im∏_{j=v}^{u−1}a_j, a_j = X+e+j(d/2−j)+iη(d/2−2j), (2.10) of [A].
The triples have p ≤ 5 and q in a sparse set that grows geometrically (ratio 1.2 to 1.25), so their number grows only like log H.

**Criterion.** Let k ≥ 0 and c > 0 be integers. If all coefficients of (X′+e+c)^k𝒫(X_{l₀}+X′,e) as a polynomial in X′ and e are ≥ 0 and its constant term is > 0, then 𝒫(X_l,e) > 0 for all l ≥ l₀ and e ≥ 0, because X_l is increasing in l ≥ 0. For l < l₀ it is enough that all coefficients of (e+c)^k𝒫(X_l,e) are ≥ 0 and the constant term is > 0.

**Proof of Theorem 7.** `code_A3/verify_strip.py` reads (s₁, d₁, l₀, k, c, κ_t) from `code_A3/certificates_strip.json` and checks, with integers and rational numbers only: the conditions on β; that the vertex sum of VL is 2(s₁−1)p_{s₁} (identity of Laurent polynomials); and the criterion. By Proposition 2.6 of [A], (s₁,d₁) is positive. (i) and (ii) are Theorem 3 of [A]: in (i), j = s₁−s ≥ 1, d < d₁ and j ≤ d₁−d. ∎

*How the coefficients were found (not part of the proof).* The conditions of the criterion are linear in κ. The coefficients of 𝒫 were computed exactly, every row was divided by its largest entry, and the smallest coefficient was maximized by linear programming; the solution was rounded to 8 to 10 significant digits.

---

# 3. Checks, and what the numerics say about larger s

1. The formula (2.10) of [A] for the forms of Table 4 was compared with the Gamma-function formula of the multipliers at several (l,τ), for (101,113) and (201,211) (earlier certificates of the same type): agreement to more than 70 digits [numerical].
2. [numerical] With this family and this criterion the largest codimension that worked is 16 at s = 49 (17 fails), 15 at s = 61 (16 fails), 14 at s = 101 (15 fails with fewer null forms), 13 at s = 201, and 11 at s = 401 (12 fails with fewer null forms). It decreases slowly as s grows; it is not known whether the width of the strip of positive pairs stays above 3 as s → ∞. By [A2] it is at most 35 for s ≥ 62.
3. [numerical] Forms with a fixed finite set of null-form indices (independent of s) appear to fail for d−s = 4, 5 when s → ∞; the largest index that is needed grows roughly like s^{1/2}, and the size of the coefficients grows. A proof for all s at a fixed codimension d−s ≥ 4 therefore seems to need an asymptotic analysis on the scale s^{1/2}, not one more certificate.
4. [numerical] For all dimensions at once the largest order is probably between 13 and 15: for s = 15 the best margin of linear programming in the class (K1), (K2) of [A] with K = 6, 7 is about −4·10⁻⁴.

---

# 4. What an auditor should attack hardest

1. Section 2: that the coefficient conditions imply 𝒫 > 0 at all lattice points, and that the kernels satisfy the hypotheses of Proposition 2.6 of [A] (in particular Σ_uβ(u,0) = 0 and the vertex sum).
2. The program: write an independent program from (2.10) of [A] and read only the κ_t, l₀, k, c. The polynomials have degree about H (up to 201 for s = 401); coefficients with several thousand digits occur.
3. Theorem 7(i): the use of Theorem 3(ii) of [A] with real j = s₁−s ≥ 1.

---

# 5. Proposed text for the sheets (LaTeX)

```latex
\newcommand{\provedrange}{if $s\le13$ (in every dimension $d>s$), if $d\le50$, if $d-s\le3$, if $d-s\le11$ and $s\le400$, if $d-s\le13$ and $s\le200$, and if $d-s\le14$ and $s\le100$}
\newcommand{\openrange}{the remaining pairs with $d\ge51$, $s>13$, $d-s>3$ (some of them are also settled; for $s\ge62$, $d-s\ge36$ and for $s\ge32$, $d-s\ge60$ the method used here cannot work)}
```
These definitions replace the ones proposed in Section 12 of [A]; the other sheet texts of [A] and [A2] stay as they are.

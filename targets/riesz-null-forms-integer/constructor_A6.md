Curated by Paata Ivanisvili

# All integer pairs with d ≤ 59, all real s for d ≤ 57 (N037, N041, N045, N046, N050, N056)

Constructor A. Tuesday 22 December 2026. New results after `constructor_A5.md`. [A] = `constructor_A.md`, [A3], [A4], [A5] = `constructor_A3.md`, `constructor_A4.md`, `constructor_A5.md` of this folder. Notation of [A].

**Status: PROVED** (to be audited): Theorem 13, by Proposition 1 (a small extension of [A], Proposition 2.6), Theorem 8 of [A4], and an exact finite computation (`code_A6/verify_fd.py`, rational arithmetic, standard library; one to five minutes).

**What is new.** Known before: all integers s for d ≤ 53 and all real s for d ≤ 51. In [A] the forms in a fixed dimension had K = 0 (no powers of D/(PQR)). With K = 2 and with the duality s ↔ d−s, seven forms in dimension 60 are enough for all integer pairs with d ≤ 59. Numerically this is close to the limit of the method near s = d/2 (Section 4).

---

# 1. Claims

> **Theorem 13.** (i) The pairs (s₁,60) are positive for all fourteen odd integers s₁ = 17, 19, …, 43.
> (ii) (n,d) is positive for all integers 1 < n < d ≤ 59.
> (iii) (s,d) is positive for all real s and all integers d with 1 < s < d ≤ 57.

With Theorem 12 of [A5]: (s,d) is positive if min(s,d−s) ≤ 14, and for all d in (ii), (iii). The consequences of Theorem 2 of [A] hold for all these pairs. The first integer pairs that remain open are d = 60, n = 18, 20, 22, …, 42.

| Item | Content | Tag |
|---|---|---|
| Proposition 1 | criterion in a fixed dimension, K ≥ 0 | [proved] |
| Proposition 2 | seven forms of order 17, 19, 21, 23, 25, 27, 31 in dimension 60 | [proved], exact computation `code_A6/verify_fd.py` |
| Theorem 13 | | [proved] |
| Section 4 | what linear programming says | [numerical], not used |

---

# 2. The criterion

Let d be an integer, h = d/2, Δ = h+1, s = 2H−1 < d, X_l = (l−1)(l+d−1)/4. For L as in (2.1) of [A] with coefficients β(u,v), v ≥ −K, u+v < Δ, put, with e = η²,

  a_j = X+e+j(h−j)+iη(h−2j) (j any integer), r(n) = [Γ(Δ−n)/Γ(n−1)]·[Γ(H−1)/Γ(Δ−H)],
  𝒫(X,e) = Σ_{u+v≥2}β(u,v)r(u+v)∏_{−K≤j<v}|a_j|²·η^{−1}Im∏_{j=v}^{u−1}a_j. (2.1)

𝒫 is a polynomial in X and e. For K = 0 it is the polynomial (2.10) of [A].

**Proposition 1.** *Let L satisfy (K1) and (K2) of [A] with some K ≥ 0, and u+v < Δ for all pairs with β(u,v) ≠ 0. If 𝒫(X_l,e) > 0 for all integers l ≥ 0 and all e ≥ 0, then B = VL satisfies (A3)_d, and (s,d) is positive.*
*Proof.* (A1) is (K1); (A2) is Lemma 2.1 of [A]. Let x = x_l = (l−1)/2 and G_u = Γ(x+u+iη)/Γ(x+Δ−u−iη). Then G_{j+1} = (x+j+iη)(x+Δ−j−1−iη)G_j, and (x+j+iη)(x+Δ−j−1−iη) = x(x+h)+j(h−j)+η²+iη(h−2j) = a_j at X = x(x+h) = X_l, for every integer j. So conj(G_v)G_u = |G_{−K}|²∏_{−K≤j<v}|a_j|²∏_{j=v}^{u−1}a_j, and (2.9) of [A] gives for τ ≠ 0
  b̂_l^{(d)}(τ) = 2π^{h}[Γ(Δ−H)/Γ(H−1)]·τη·|Γ(x_l−K+iη)|²|Γ(x_l+Δ+K−iη)|^{−2}·𝒫(X_l,e) > 0. (2.2)
𝒫(X_l,·) is a polynomial that is positive on [0,∞), so it is ≥ c_l > 0. For |τ| ≥ 1 the Gamma factor is ≥ c|τ|^{−N} by Stirling's formula. As τ → 0, |Γ(x_l+Δ+K−iη)|^{−2} has a positive limit, and |Γ(x_l−K+iη)|² has a positive limit or, if x_l−K ∈ {0,−1,−2,…}, is ≥ cη^{−2}; the latter holds for l = 1. So b̂_l ≥ c_lτ² for |τ| ≤ 1 and b̂_1 ≥ c > 0. ∎

---

# 3. The forms in dimension 60, and the proof of Theorem 13

**Proposition 2.** *For s = 17, 19, 21, 23, 25, 27, 31 there is L of order s with rational coefficients, c_B = 2(s−1), that satisfies the hypotheses of Proposition 1 with d = 60 and K = 2.*
*Proof.* (A second program with other formulas and another algorithm, `code_A6/crosscheck.py`, confirms the vertex sums, the formula for 𝒫 against (2.9) of [A], and the positivity for l ≤ 80.) The coefficients β(u,v) (63 to 131 numbers) and the polynomials W_0, W_1, W_2 of (K2) are in `code_A6/certificates_fd6.json`. `code_A6/verify_fd.py` checks for each form, in exact rational arithmetic (output `verify_fd.out`): u+v < 31; (K1) as an identity of Laurent polynomials; (K2) as an identity, with W_k symmetric, homogeneous of degree H−1+k, W_k(1,0,1) = 0; it computes 𝒫 (degree 12 to 19 in e) and proves 𝒫(X_l,e) > 0 for e ≥ 0
 – for l = 0,…,59 by Sturm sequences; – for l ≥ 60 all coefficients of 𝒫(X_{60}+X′,e) (for s = 19: of (X′+e+400)⁴𝒫(X_{60}+X′,e)) are ≥ 0 and the constant term is positive, and X_l ≥ X_{60}. ∎

**Proof of Theorem 13.** (i) For s₁ = 17, 19, 21, 23, 25, 27, 31 this is Propositions 1 and 2. For s₁ < 30 Theorem 8(b) of [A4] and for s₁ = 31 Theorem 8(a) of [A4] (2·31−60 ≥ 1) show that (60−s₁,60) is positive: 43, 41, 39, 37, 35, 33 and 29.
(ii) If n ≤ 14 or d−n ≤ 14, use Theorem 12 of [A5]. The pairs (15,76) and (16,65) are positive ([A4], Theorem 10), so n = 15 and n = 16 are settled for d ≤ 65. The pairs (61,76) and (49,65) are positive ([A3]), and by Theorem 3(ii) of [A] this settles d−n = 15 and d−n = 16 for n ≤ 48. There remain 17 ≤ n ≤ d−17 ≤ 42. If n is odd, then (n,60) is positive by (i), and (n,d) by restriction (Theorem 3(i) of [A]). If n is even, let s₁ = n+1 ≤ 43. (s₁,60) is positive, and Theorem 3(ii) of [A] with j = 1 applies, because 60−d ≥ 1.
(iii) If s ≤ 14 or d−s ≤ 14, use Theorem 12. If s > 42, then d−s < 15, and (61,76) with Theorem 3(ii) of [A] settles (s,d). If 14 < s ≤ 42, there is an odd s₁ ∈ {17,…,43} with s₁−3 ≤ s ≤ s₁−1. Put j = s₁−s ∈ [1,3]. Since 60−d ≥ 3 ≥ j, Theorem 3(ii) of [A] applies to (s₁,60). ∎

(`code_A6/ranges6.py` repeats this bookkeeping.)

---

# 4. How far this can go [numerical, not used]

Linear programming on grids in the class (K1), (K2), d fixed. Near s = d/2 the largest feasible dimension is about 60: for (31,61) the optimal margin is negative and the same for K = 2 and K = 3 (about −5·10⁻⁴; for (31,60) it is +6·10⁻³ with K = 2, +2·10⁻³ with K = 1), and it is negative for (29,61) and (27,62) with K = 3 (about −2·10⁻³). Away from the diagonal more is possible: (17,72), (19,72), (21,70), (27,61) are feasible with K = 2 on a coarse grid, (21,80) is not with K = 3.
So with kernels of this kind one could add single pairs with d ≥ 60, for example some even n for d = 60, but probably not n = 28, 30, 32 for d = 60; and for large d only min(n,d−n) ≤ 14 seems to remain ([A5], Section 7). Together with Theorem 11 of [A4] (no pair with s ≥ 61, d−s ≥ 32) this suggests that the three-point method is now almost exhausted. This is no evidence against the statements of the problems for the remaining pairs.

---

# 5. Match with the sheets

"Proved range" now: **min(s,d−s) ≤ 14 in every dimension; d ≤ 59 for integers s; d ≤ 57 for real s**; and the further pairs of [A], [A3], [A4]. Open: s > 14, d−s > 14 and d ≥ 60 (integers) or d ≥ 58 (real s), minus the further pairs.

```latex
% N050, N037
\newcommand{\provedrange}{if $d\le59$, and for $d\ge60$ if $n\le14$ or $d-n\le14$ (and for some further pairs)}
\newcommand{\openrange}{$d\ge60$, $n\ge15$ and $d-n\ge15$ (some of these pairs are also settled; the first open ones are $d=60$, $n=18,20,\dots,42$)}
% N041, N045, N056
\newcommand{\provedrange}{if $\min(s,d-s)\le14$, in every dimension $d$, and if $d\le57$}
\newcommand{\openrange}{$s>14$, $d-s>14$ and $d\ge58$; some of these pairs are also settled}
```

---

# 6. What an auditor should attack

1. Proposition 1: the recursion G_{j+1} = a_jG_j for negative j, and the behaviour as τ → 0 for l ≤ 2K+1.
2. The program: an independent program needs only the numbers β(u,v) from `certificates_fd6.json`; compute 𝒫 from (2.1) (or directly from the Gamma function formula (2.9) of [A] at sample points) and test positivity. The structure (K2) can be checked instead by the bounds in (A2) near the two types of degenerate triangles.
3. The use of Theorem 8 of [A4] in (i).

No literature search was made for this file. Credits as in [A], [A4], [A5].

---

# Errata after the audit (22 December 2026, 09:29 PT)

From `audit_hostile_A6.md`, Section 6, and `blind_reconstruction_A6.md`. No proof changes.
1. *Proof of Theorem 13(ii), (iii).* The pairs of [A3] had no audit before; their certificates were verified for this record with two further programs (`code_audit_A6/aud2_a3pairs.py`, `aud7_cross.py`). (49,65) with its dual (16,65) is enough: for s > 42 and d ≤ 57 use (49,65) if s ≤ 48, and d−s ≤ 13 if s > 48. The pairs (61,76), (15,76) and Theorem 12 are not needed for (ii) and (iii).
2. *Title, Section 5.* Add N058 (non-integer s as for N041, integers as for N050). N056 is settled by `targets/homogeneous-kernels-all-pairs`.
3. *Section 5, macros.* The sheets keep their form of the range; the change was made together with that of [A5].
4. *Proposition 1.* Add the hypothesis "H ≥ 2 an integer".
5. *Section 4.* "The method is almost exhausted" is an impression. Undecided are, for example, all orders from 15 to 30 for large d. The numerical remarks concern integer exponents.
6. *Own certificates of the second reader* (`blind_reconstruction_A6.md`): in dimension 60 forms with K = 0 are enough for s = 17, 19, 21, 35, 37, and with K = 1 for s = 31, 33 (25 to 105 coefficients). Part (i) follows from these seven forms too.

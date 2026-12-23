Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of Theorem 13: all integer pairs with d ≤ 59, all real s with d ≤ 57, and (s₁,60)

- Statements: `blind_statements_A6.md`, md5 7d8aac817ccd991be0ac4457ee7e0026. Level 1 only. Not opened: `blind_hints_A6.md`, `constructor_A6.md`, `code_A6/`, audit files, and the data file `certificates_fd6.json`. **All certificates used here are my own.**
- Read before, for the preceding task (allowed there): `blind_statements_A.md`, `_A2.md`, `_A4.md`, `constructor_A.md` ([A]), `constructor_A4.md`. My own report `blind_reconstruction_A5.md` is quoted as [B5].
- 22 December 2026, Pacific time. Start 08:57 (after the computation for the preceding task), certificates verified 09:14, final 09:21. Code: `code_blind_A6/` (`verify60.py`, output `output.txt`; `tests60.py`, output `tests60.txt`; seven files `cert_s.json`).

## 0. Verdict

| Claim | Verdict |
|---|---|
| Theorem 13 (i): (s₁,60) positive for all odd s₁, 17 ≤ s₁ ≤ 43 | **VALID**; own certificates for s₁ = 17, 19, 21, 31, 33, 35, 37, the other seven by duality |
| Theorem 13 (ii): (n,d) positive for all integers 1 < n < d ≤ 59 | **VALID**, from (i), Theorem 12 and (15,76), (61,76) |
| Theorem 13 (iii): (s,d) positive for all real 1 < s < d ≤ 57 | **VALID**, in the same way |

The whole range is covered by my own certificates. The finite computation uses exact rational arithmetic only. No correction of the statement is needed.

## 1. Reduction to seven pairs

"Theorem 12" is the black box "s ≤ 14 or d−s ≤ 14" (I proved it independently in [B5]). Suppose that (s,60) is positive for s = 17, 19, 21, 31, 33, 35, 37, with kernels of the class 𝓛 of `blind_statements_A4.md`.

*(i)* For s = 31, 33, 35, 37: 60−s > 1 and 2s−60 ≥ 2 ≥ 1, so duality (Theorem 8(a)) gives (29,60), (27,60), (25,60), (23,60). For s = 17, 19, 21, odd and with kernels in 𝓛, Theorem 8(b) gives (43,60), (41,60), (39,60). Together these are all odd numbers from 17 to 43.

*(ii)* Let 1 < n < d ≤ 59 be integers. If n ≤ 14 or d−n ≤ 14, use Theorem 12. Otherwise 15 ≤ n ≤ d−15 ≤ 44.
 – n odd, 17 ≤ n ≤ 43: (n,60) and Theorem 3(i).
 – n even, 16 ≤ n ≤ 42: (n+1,60) and Theorem 3(ii) with j = 1 ≤ 60−d.
 – n = 15: (15,76) and Theorem 3(i).
 – n = 44: then d = 59; (61,76) and Theorem 3(ii) with j = 17 = 76−59.

*(iii)* Let s be real, d ≤ 57, 1 < s < d. If s ≤ 14 or d−s ≤ 14, use Theorem 12. Otherwise 14 < s < d−14 ≤ 43.
 – s ≤ 42: let s₁ be the smallest odd integer ≥ s+1. As 15 < s+1 ≤ 43, 17 ≤ s₁ ≤ 43, and j = s₁−s satisfies 1 ≤ j < 3 ≤ 60−d. Theorem 3(ii) for (s₁,60) gives (s,d).
 – 42 < s < 43: then d = 57, and j = 61−s ∈ (18,19), 19 = 76−57. Theorem 3(ii) for (61,76) gives (s,57).
(`tests60.py`, T3, repeats this bookkeeping by machine.) ∎

It remains to prove that the seven pairs are positive.

## 2. The kernels and their multipliers in dimension d

Notation of [A]: P,Q,R squared distances, C = P+Q−R, D = C²−4PQ, V = P∂_P−Q∂_Q+(P−Q)∂_R, η = τ/2, e = η², x_l = (l−1)/2, Δ = d/2+1. Let s = 2H−1 be odd, e(u,v) = (P^{u−H}Q^{v−H}−P^{v−H}Q^{u−H})R^{1−u−v} for integers u > v, and

 L = Σ_{k=0}^{K}(D/(PQ))^k Σβ_k(u,v)e(u,v), u > v ≥ 0, u+v ≤ H+k, Σ_uβ_k(u,0) = 0 for each k, B = VL, (2.1)

such that B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = 2(s−1)p_s. This is the class 𝓛: with W_k = Σβ_k(u,v)[(P^uQ^v−P^vQ^u)/(P−Q)]R^{H+k−u−v}, a symmetric polynomial of degree H+k−1 with W_k(1,0,1) = Σ_uβ_k(u,0) = 0, one has L = (P−Q)(PQ)^{−H}R^{1−H}Σ_k(D/(PQR))^kW_k. So (A1) and (A2) hold. (Also by [B5], Lemma 1: near R = 0, D has weight 1 in the classes used there, so terms with u+v ≤ H+k are allowed with the factor D^k; near P = 0 nothing changes.) Hence (s,d) is positive with the kernel B as soon as the multipliers b̂_l in dimension d satisfy the lower bounds in (A3).

Since D/(PQ)·e(u,v) = e(u+1,v−1)+e(u−1,v+1)+e(u−1,v−1)−2e(u,v)−2e(u−1,v)−2e(u,v−1), with e(v,u) = −e(u,v), L is also a finite sum Σβ′(u,v)e(u,v) over integers u > v ≥ −K, u+v ≤ M₀ := H+K, with rational β′.

**Lemma 1.** *Let M₀ < Δ. For all l ≥ 0 and τ ≠ 0*
 b̂_l(τ) = 2π^{d/2}·[Γ(Δ−M₀)/Γ(M₀−1)]·τη·|G_{−K}|²·𝒫(X_l,e), G_j = Γ(x_l+j+iη)/Γ(x_l+Δ−j−iη), X_l = (l−1)(l+d−1)/4, (2.2)
 𝒫(X,e) = Σ_{u+v≥2}β′(u,v)r(u+v)∏_{−K≤j<v}|a_j|²·η^{−1}Im∏_{j=v}^{u−1}a_j, a_j = X+e+j(d/2−j)+iη(d/2−2j), r(n) = ∏_{i=n}^{M₀−1}(d/2−i)(i−1).
*𝒫 is a polynomial in X and e with rational coefficients.*

*Proof.* On the curve P = e^t, Q = e^{−t}, R = 2cosh t−C (C fixed) V is d/dt and D/(PQ) = C²−4. With x = e^{−t}, t > 0, B = ∂_tℓ, ℓ = Σ_k(C²−4)^kΣβ_k(u,v)[x^{2v−1}−x^{2u−1}](1−Cx+x²)^{1−u−v}. The terms x^{−1} cancel, so ℓ is analytic in (x,C) near |x| ≤ 1/e, |C| ≤ 2, and B = −x∂_xℓ = O(e^{−|t|}) there; for |t| ≤ 1, |C| ≤ 2θ < 2 use |R| ≥ 2−2θ.
*Coefficient of C^n.* Its Fourier transform in t is m_n(τ) = (τ/n!)Σβ′(u,v)Im[Γ(x_n+v−iη)Γ(x_n+u+iη)]/Γ(u+v−1), where x_n = (n−1)/2 and 1/Γ(k) = 0 for k ≤ 0 ([A], Lemma 2.3, or [B5], Lemma 3: Beta integrals after insertion of (2cosh t)^{−ζ} and analytic continuation to ζ = 0; only the decay of the whole sum is used, so negative v are allowed).
*Dimension d.* By the Funk–Hecke formula, with the kernel at θC and θ → 1 (dominated convergence, (A2) and s−1 < d), b̂_l(τ) = lim_{θ→1}Σ_{k≥0}θ^{l+2k}[2π^{d/2}(l+2k)!/(k!Γ(l+k+d/2))]m_{l+2k}(τ). As x_{l+2k} = x_l+k, one has to sum Γ(a+k)Γ(b+k)/(k!Γ(c+k)) with a = x_l+v−iη, b = x_l+u+iη, c = l+d/2. c−a−b = Δ−u−v > 0, so the series converges absolutely and Gauss' formula gives Γ(a)Γ(b)Γ(Δ−u−v)/(Γ(c−a)Γ(c−b)) with c−a = x_l+Δ−v+iη, c−b = x_l+Δ−u−iη. Hence (Abel's theorem)
 b̂_l(τ) = 2π^{d/2}τΣβ′(u,v)[Γ(Δ−u−v)/Γ(u+v−1)]Im(Ḡ_vG_u).
Finally G_{j+1} = (x_l+j+iη)(x_l+Δ−j−1−iη)G_j = a_jG_j at X = X_l, because x_l²+x_ld/2 = X_l; so G_u = G_{−K}∏_{−K≤j<u}a_j. ∎

**Lemma 2.** *If 𝒫(X_l,e) > 0 for all integers l ≥ 0 and all real e ≥ 0, then (A3) holds in dimension d, and (s,d) is positive.*

*Proof.* 𝒫(X_l,·) is a polynomial, positive on [0,∞), so it is ≥ c_l > 0. τη|G_{−K}|² = 2η²|Γ(x_l−K+iη)|²/|Γ(x_l+Δ+K−iη)|² is positive for τ ≠ 0, ≥ c|τ|^{−N} for |τ| ≥ 1 by Stirling's formula, and ≥ cτ² for |τ| ≤ 1. For l = 1, x_1−K = −K is a pole of Γ, so it is ≥ c > 0 for |τ| ≤ 1. b̂_l is continuous, bounded and even by (A2). ∎

## 3. The seven certificates

**Proposition 3.** *For d = 60 and s = 17, 19, 21, 35, 37 (K = 0) and s = 31, 33 (K = 1) there are rational numbers β_k(u,v) that satisfy (2.1), the condition on the vertex sum, and 𝒫(X_l,e) > 0 for all integers l ≥ 0 and all real e ≥ 0.* The numbers are in `cert_s.json` (25, 30, 35, 90, 100, 96, 105 of them; the free ones have three or four decimals, the others are computed exactly from the linear conditions).

*Verification* (`verify60.py`; rational arithmetic only, no floating point in any decision).
1. The ranges of k,u,v and Σ_uβ_k(u,0) = 0 for each k.
2. The expansion Σβ′(u,v)e(u,v), then VL as a sum of monomials, its symmetry in P,Q, and the vertex sum, which is compared with 2(s−1)p_s monomial by monomial.
3. 𝒫(X,e) as a polynomial in two variables (degree H−1+2K in total; 45 to 190 terms). Here M₀ ≤ 18 < 31 = Δ.
4. *Large l.* For an integer l₀, all coefficients of 𝒫(X_{l₀}+X′,e) in X′ and e are ≥ 0, and the constant term is > 0. As X_l ≥ X_{l₀} for l ≥ l₀, 𝒫(X_l,e) > 0 for all l ≥ l₀, e ≥ 0.
5. *Each l < l₀.* For the polynomial p(e) = 𝒫(X_l,e): a number E = 2^i such that p(E+y) has only coefficients ≥ 0 and p(E) > 0; and a partition of [0,E] into intervals on each of which all Bernstein coefficients of p are positive. So p > 0 on [0,∞).

| s | H | K | degree of 𝒫 | l₀ | intervals for l < l₀ |
|---|---|---|---|---|---|
| 17 | 9 | 0 | 8 | 28 | 278 |
| 19 | 10 | 0 | 9 | 36 | 202 |
| 21 | 11 | 0 | 10 | 36 | 250 |
| 31 | 16 | 1 | 17 | 76 | 672 |
| 33 | 17 | 1 | 18 | 70 | 576 |
| 35 | 18 | 0 | 17 | 35 | 428 |
| 37 | 19 | 0 | 18 | 59 | 496 |

All checks passed (`output.txt`, a few seconds). With Lemma 2 the seven pairs (s,60) are positive, and Section 1 gives Theorem 13. ∎

## 4. Independent checks
- *T1, exact.* For l = 0,…,99 and all seven forms, 𝒫(X_l,0) > 0 and Sturm's theorem gives no zero of 𝒫(X_l,·) in [0,∞). This is a second exact proof of step 5 (l₀ ≤ 76 in all cases).
- *T2, floating point.* The multipliers of the explicit kernels were computed from the definition, by two-dimensional quadrature in (t,ω·ω′) in dimension 60, and compared with (2.2): relative difference ≤ 3·10^{−6} for the forms of order 17, 19, 21 (five triples (s,l,τ)). For the orders 31 to 37 the coefficients are large (up to 6·10⁸) and double precision is not sufficient for the complete forms; (2.2) is linear in β, so there it was tested on nine simple elements of the class with H = 16, …, 19, K = 0, 1, for (l,τ) = (0,1), (3,4): relative difference ≤ 2·10^{−7}. In particular the terms with v = −1 (K = 1) are tested.
- *The exact check is needed.* A first set of coefficients for s = 31, positive on a grid with 260 values of e between 6 and 10⁴, was negative for l = 4 and 263.4 < e < 270.5; `verify60.py` found this. The final coefficients come from a grid that is between four and five times finer, and only the exact check counts.
- *Degenerate cases.* l = 0 (X₀ = −59/4), l = 1 (X₁ = 0, pole of Γ) and e = 0 are included in step 5. For K = 1 and l = 3 the factor |a_{−1}|² vanishes at e = 0, and 𝒫(X₃,0) > 0 comes from the terms with v = −1. b_3(0) > 0 is possible, because planes contain only harmonics of even degree.
- *Edge pairs.* (15,59), (44,59): both from dimension 76. (16,59) from (17,60) with j = 1; (42,59) from (43,60). (s,57) with s = 16: j = 1 from (17,60); s slightly larger than 16: j slightly less than 3 from (19,60), and 60−57 = 3.
- *Sharpness of the bookkeeping.* For d = 58 real s are not covered in this way, for example (14.5,58): j = 2.5 > 60−58. This agrees with "not claimed".

## 5. How the coefficients were found (not part of the proof)
The β with (2.1) and the given vertex sum form an affine space. Positivity on a grid in (l,e) is a linear programme; it was solved in an orthonormal basis of this space, with weights adapted to the size of 𝒫, and refined where the solution was negative on a finer grid. The free coefficients were then rounded.
[numerical, not used] In dimension 60 the class K = 0 seems to contain no positive form for the orders 23 to 33; for the dual orders 35, 37, … it does. K = 1 is sufficient for 31 and 33. For the orders 29, 31, 33 and K ≤ 2 the margins become negative between d = 60 and d = 62, so with integer exponents d = 60 seems to be close to the end for the middle orders. For s = 14 half-integer exponents helped in [B5]; I did not try them here.

## 6. Literature and disclosures
No literature search was made for this task; one query was made for [B5] after its proof was written (nothing related found, nothing from a copy of this repository). The names of the files in the target folder were seen in a listing before the task was given. No forbidden file was opened. The black boxes used are Theorem 12, (15,76), (61,76), Theorem 3, Theorem 8, and the textbook facts named in the statements.

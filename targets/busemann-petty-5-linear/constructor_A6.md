Curated by Paata Ivanisvili

# Problem 5 of Busemann and Petty in dimension 13 (problem N112), part A6

Constructor A, target `busemann-petty-5-linear`. Tuesday 22 December 2026, 15:52–16:37 PT. Continuation of `constructor_A3.md`, `constructor_A4.md`, `constructor_A5.md` (all frozen). Notation, Lemma 1, Propositions 2, 3 and the conditions (S), (P), (P″) are those of A3; the position and the parameters c, v₀, w are those of A2, Section 1.

**Status: PROVED WITH COMPUTER ASSISTANCE (interval arithmetic) for n = 13. Not yet audited. Section 4 is numerical evidence and heuristics; nothing there is claimed.**

> **Theorem 1⁗.** Let K = −K ⊂ ℝ¹³ be a convex body such that h_K(u)·|K∩u^⊥| does not depend on u ∈ S¹². Then K is an ellipsoid.

With the inequalities of A2–A5 the search fails for n = 13 (at c ≈ 1.18–1.4, for wide pieces). Two more exact relations repair this. The second one is the important one.

# 1. Two more relations

**(a) The parameters v₀ and E_W := (1+w)v₀³ are kept.** For a solution Eρⁿ = v₀ and Eρ^{n+2} = E_W. So for numbers m₃, m₅, κ₀ with m₃v₀+m₅E_W ≤ κ₀ we have E[κ₀−m₃ρⁿ−m₅ρ^{n+2}] ≥ 0.

**(b) Positivity on spheres of every radius.** For θ ∈ (0,π) let T_θf(v) be the mean of f over {u ∈ S: ⟨u,v⟩ = cos θ}. T_θ multiplies the harmonics of degree l by P_l(cos θ), where P_l is the Gegenbauer polynomial of S^{n−1} with P_l(1) = 1 (Funk–Hecke).

**Lemma 2.** *Let 0 < r ≤ min ρ, a > 0, Eρ^{n−1} = 1. With g = ρ^a−1, p = ρ^{n−1} and the parts g_l, p_l of degree l*
 (1−r^{n−1})·E[ρ^a−r^a] + Σ_{l≥2, even}P_l(cos θ)·E[g_lp_l] ≥ 0.
*Proof.* ρ^a−r^a ≥ 0 and T_θ(p−r^{n−1}) ≥ 0, so 0 ≤ E[(ρ^a−r^a)·T_θ(p−r^{n−1})]. The part of degree 0 of T_θ(p−r^{n−1}) is 1−r^{n−1}; odd degrees vanish because ρ is even. ∎

*Why it helps.* The pseudo-solutions that survive in A4 have spikes: p is very large on less than one percent of the sphere, and p−1 has only the degrees 6 and 8. At θ ≈ 0.9 P₆ and P₈ are not positive, and such a p would have to be negative at the distance θ from its spikes.

# 2. Certificates

A certificate has, in addition to the data of A3, Section 2, numbers m₃, m₅, κ₀ and finitely many triples (i,t,q), i ∈ {0,…,3} with a_i > 0, t ∈ (−1,1), q ≥ 0. Φ and M_l (l ≥ 2) are replaced by

 Φ + κ₀ − m₃ρⁿ − m₅ρ^{n+2} + Σq(1−r^{n−1})(ρ^{a_i}−r^{a_i}), M_l − Σ(q/2)P_l(t)(e e_iᵀ+e_i eᵀ)

(e = e₀, e₀,…,e₃ the unit vectors of ℝ⁴; sums over the triples (i,t,q)). K_y, K_s and the condition on T⁰ do not change.

**Proposition 2′.** *If (S) and (P) hold with these Φ, M_l, there is no solution in the normalization of A2, Section 1, with c ∈ [c₁,c₂], r ≤ h ≤ R and m₃v₀+m₅E_W ≤ κ₀.*
*Proof.* As for A3, Proposition 2; only EΨ ≥ 0 has to be checked again. The new terms have the mean κ₀−m₃v₀−m₅E_W+Σq(1−r^{n−1})E[ρ^{a_i}−r^{a_i}] ≥ −Σq Σ_{l≥2}P_l(t)E[(g_i)_lp_l] by (a) and Lemma 2 (r ≤ min h = min ρ). This is exactly the contribution of the new terms of M_l. In degree 2 the terms with i = 1 vanish, because (ρ^{n+2})₂ = 0. ∎

Near the ball (c₁ = 1) only certificates without the new terms are used; Proposition 3 of A3 applies to them.

# 3. Verification and result

`code_A6/verify6.cpp` is `code_A4/verify4.cpp` with the new terms (it also verifies the certificates of A5, with zeros added). New points:
- *P_l(t) for l ≤ L.* P_l(cos θ) is the mean of cos((l−2k)θ), k = 0,…,l, with the positive weights a_ka_{l−k}, a_k = (α)_k/k!, α = (n−2)/2 (generating function of the Gegenbauer polynomials). cos(mθ), sin(mθ) are computed by bisection of m, in interval arithmetic.
- *l > L.* By the Laplace integral P_l(cos θ) = ∫(cos θ+ix sin θ)^l dμ(x), with the probability density proportional to (1−x²)^{(n−4)/2} on [−1,1], |P_l(cos θ)| ≤ ∫(cos²θ+x²sin²θ)^{l/2}dμ(x) =: B_l. B_l decreases in l, and for l = 2m it is Σ_{k=0}^m C(m,k)(cos θ)^{2m−2k}(sin θ)^{2k}(1/2)_k/((n−1)/2)_k. In the test of A4, Section 1 (b), the new terms belong to A_l, with P_l(t) replaced by [−B_L,B_L].
- *The covering.* `code_A6/check_cover6.py` is `code_A5/check_cover5.py`; a certificate is used for a cell [v,v′]×[w,w′] only if m₃v₀+m₅E ≤ κ₀ for all v₀ ∈ [v,v′], E ∈ [(1+w)v³,(1+w′)v′³] (interval arithmetic).

| n | exponents a₀,…,a₃ | certificates | with c₁ = 1 | with terms (i,t,q) | boxes | largest upper bound in (P) | cells of the (c,v₀,w)-region | of these empty by the rule of Descartes | bound for R/r and c |
|---|---|---|---|---|---|---|---|---|---|
| 13 | 12, 15, 6, 21 | 237 | 2, for 1 ≤ c ≤ 1.004 | 111, all for c ≥ 1.18 | 682684 | -2e-09 | 789609 | 402855 | 1.927084 |

All certificates are verified and all cells are covered. So a solution in the normalization of A2, Section 1, is the unit ball, and Theorem 1⁗ follows. ∎

*Commands, in `code_A6/`:* `g++ -O2 -frounding-math -ffp-contract=off -o verify6 verify6.cpp; ./verify6 < certs_n13.txt > verify_n13.txt; python3 check_cover6.py verify_n13.txt > cover_n13.txt`. The search (`search6.py`) is heuristic and not part of the proof.

*Independent floating-point check* (`check6.py`, written from the text, evidence only): smallest scaled eigenvalue in (S) 1.97e-09; largest Ψ at random points -9.69e-06; largest Ψ/((ρ−1)²+(b−1)²+(c−1)²) for c₁ = 1 -8.09e-02; smallest EΨ for six bodies of revolution that are not solutions 1.5e-08 (here the terms of Lemma 2 are computed by quadrature). The signs are as they must be. The enclosures of P_l and the bound B_l were compared with 60-digit values for l ≤ 256: no violation.

# 4. n ≥ 14 and n → ∞ (evidence and heuristics, nothing is claimed)

**4.1. n = 14, 15, 16** (single pieces of width 0.01–0.02 in c and 0.01 in r, all v₀, w; relations of Sections 1 and 2).

| n | result of the semidefinite programme |
|---|---|
| 14 | solutions at c ≈ 1.05 and 1.60; none at c ≈ 1.15, 1.25, 1.40 for such pieces (margins about −10⁻⁴ to −2·10⁻⁴; for n = 13 they were about +5·10⁻⁴). But at five single points (c,v₀,w) with c = 1.155, 1.255, 1.41 there are solutions, with margins 7·10⁻⁵ to 7·10⁻⁴ |
| 15 | solution at c ≈ 1.05; none at c ≈ 1.15, 1.25, 1.40, 1.60, also none at two single points with c = 1.255 |
| 16 | none at c ≈ 1.20, 1.40 |

Further exact relations that were tried at a few of these points, with little or no gain: Lemma 2 for all pairs of powers (ρ^{a_i}−r^{a_i})·T_θ(ρ^{a_j}−r^{a_j}) and with the functions (ρ−t)₊, which live only on the spikes (n = 14: from −1.8·10⁻⁴ to −1.2·10⁻⁴); the mean over spheres of h(u) ≥ ρ(v)⟨u,v⟩, of ρ(u) ≤ h(v)/⟨u,v⟩ and of the upper bound for h(u) by h(v); Lévy's inequality for the sets {ρ ≥ x}; convexity of h (the gauge of K°) tested with functions of h or ρ; Blaschke–Santaló for bⁿ; the first, fourth and sixth moments of the marginals. *Another position:* if ρ^{n−1} had no part of degree 2 and the bounds r, R were the same, the margins for n = 16 would grow by a factor 2–3 at c = 1.01, but at c = 1.2 the programme would still fail. *The polar body:* the equation says IK = const·K°. It is not symmetric in K and K°, there is no equation for I(K°); so K° gives only the convexity of h.

**4.2. The limit n → ∞.** Put ρ = 1+r/n, h = 1+H/n with bounded r. In the limit b = Rp is constant up to O(1/n), so H is constant, and 0 ≤ H−r ≤ ⟨∇r,∇H⟩ becomes r = H. So the limit problem has only the constant solution, and its certificate is trivial. The quantitative form is the local theorem (`volume-product-global/constructor_A4.md`, Theorem 6): in the position without a part of degree 2 in p it is enough that max p/min p ≤ 1+n²/140, for every n ≥ 7. But a perturbation argument does not give all n ≥ N₁: a priori p ranges over [r^{n−1},R^{n−1}], and R/r may be 1.93 for n = 13 and tends to √6. This is exponential in n, while the window is polynomial. *Missing statement:* an explicit bound that brings every solution into the window, for instance a good explicit constant in Σ_lλ_lν_l²‖p_l‖² → 0 (A4, 3.4), a thin shell type estimate. So no N₁ is claimed.

**4.3. For a successor.** (i) n = 14 seems to be within reach of the present programs with much smaller pieces (width in v₀ about 0.02), i.e. with some thousand certificates: if there is a strict certificate at every parameter point, then finitely many are enough by compactness. (ii) For n ≥ 15 one more relation is needed. (iii) The statement in A4, 3.1, that the search fails for n = 13 refers to wide pieces; at single parameter points with v₀, w known the old relations were sufficient at nearly all points tested, but with margins that would need thousands of pieces.

# Errata after the audit (22 December 2026, 17:15 PT)

The text above is unchanged (md5 95985a7c76dc94fd19f52dfe8077a87a). No step of the proof changes.

1. The theorem is computer-assisted; read "Theorem 1⁗ (computer-assisted)".
2. `code_A6/verify6.cpp` prints m₃, m₅, κ₀ while the rounding mode is "upward". So 8 of these 711 numbers are read by `check_cover6.py` with an error of one unit in the last place. The covering has to use the numbers of `certs_n13.txt`. With these numbers its output is the same (`audit_hostile_A6.md`, Section 3).
3. Section 3, table: 112 certificates have m₃, m₅ ≠ 0.

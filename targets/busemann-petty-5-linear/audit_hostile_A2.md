Curated by Paata Ivanisvili

# Hostile audit A2 — `targets/busemann-petty-5-linear/constructor_A2.md` (problem N112, dimension six)

**Status: first version, 14:37 PT, 22 December 2026. The dimensions n ≥ 7 (`constructor_A3.md`) are added when they are frozen.**
**Audited version:** md5 `ee9d4c6e8a2413e950cd8a688840c312`, equal to `MAIN_READY_A2.txt`; the md5 values of the programs, certificates and outputs were checked as well.
**Not read:** any `blind_*` file, `targets/volume-product-global/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1** (n = 6: every solution is an ellipsoid; computer-assisted) | **VALID.** The hand-written part has no gap. The computation was repeated with an independent verifier and an independent covering; both succeed |
| **Proposition 2** (every convex body with 0 in the interior, n ≥ 2) | **VALID** |
| **Proposition 3** (certificates exclude solutions; near the ball only the ball remains) | **VALID** for every n for which certificates exist |
| Lemma 2.1, (2.1), (1.4), (3.1)–(3.3), Lemma 4.1 | VALID |

Fixes: text only (Section 6).

## 2. The hand-written part

**Section 1.** The isotropic position exists for every K and keeps the equation; the dilation Eρ^{n−1} = 1 fixes the scale, so c, v₀, w are numbers of one and the same body. (1.2) and (1.3) follow from polar coordinates. (1.4): v₀ ≥ 1 (Jensen), w ≥ 0 (Hölder with exponents 2/3, 1/3), v₀ ≤ cⁿ (Blaschke–Santaló and Jensen for bⁿ), c ≥ 1, min h = min ρ ≤ 1, max h ≥ c. All correct.

**Lemma 2.1 and (2.1).** Both comparison arguments are correct (one sign change; for V_♭ from − to +), and so is the monotonicity in I (monotone likelihood ratio). With f_u(0)h(u) = χ one gets I = 1/(2χ) and V = τ²/h(u)², so (2.1) holds for every u. V_♯ is needed at the largest I of a cell and V_♭ at the smallest one; this is what the program does.

**(3.1)–(3.3) without smoothness.** Only differentiability of h and ‖·‖_K at almost every point is used. (3.2): ξ = N/h(N) and |ξ| ≤ 1/r. (3.3): K lies in RB ∩ {⟨x,N⟩ ≤ d}, r ≤ d ≤ ρ, and R cos(ϑ−α) is largest at d = r. The proofs use only r ≤ min h and R ≥ max h. So a certificate for (r,R) covers all bodies with r ≤ h ≤ R, and no monotonicity in r, R is needed.

**Proposition 2.** Δq+(n−1)q ≥ 0 for q = 1/ρ in the sense of distributions, tested with the Lipschitz function (t−ρ)₊ ≥ 0. On {ρ = t} we have ∇ρ = 0 almost everywhere, so it does not matter whether the set is counted. In (P) both one-sided values are checked.

**Lemma 4.1 and (S).** All functions are Lipschitz, so the sums over l converge absolutely. Degree 0: the component of g₀ vanishes and b−1 has mean 0, so only T⁰ without row and column 0 matters. Degree 2: the component of g₁ vanishes because of the isotropic position, and E(g₀−α_jg₁+κ_j)² ≥ ‖p₂‖² for the same reason. Correct.

**Proposition 3, first part.** (i) and (ii) are correct. θ may depend on the point. The terms with μ₁, μ₂ have mean 0 because c is a constant of the body.

**Section 6 (near the ball).** For c > 1 the inequality in N is strict, so there is no solution. For c = 1 equality forces ρ = 1 and D = 0 almost everywhere, so K is the unit ball. The case c = 1 is treated correctly. (P′) needs μ₁(1) = μ₂(1) = 0, κ_j = 0, T¹ = 0 and t_j ≤ 1−δ; all four hold exactly for the two certificates.

## 3. The computer part

**Reproduction.** `verify.cpp` and `check_cover.py` reproduce `verify_n6.txt` and `cover_n6.txt` byte by byte. I read both programs. Correct: interval operations, directed rounding, mean value theorem, one-sided values at the nodes, the tail l > L (with Λ = 3 for n = 6), and the direction of the monotonicity for whole cells. One rounding step in `check_cover.py` is not directed: `vmax=float((C2**n).b)` rounds to nearest, and for 21 of the 24 end points c₂ the result is smaller than c₂ⁿ by at most one unit in the last place. Strictly speaking the cells then miss a sliver of width 10⁻¹⁶ in v₀. This is harmless: with `vmax*(1+1e-14)` the program gives the same result (156 062 cells, all covered), and my covering does not have this step.

**Independent verifier (`verify_certs.py`).** It shares no code and no arithmetic with `verify.cpp`.
- *(S):* exact rational arithmetic, no truncation in l. After multiplication of row and column 0 by (l+1)(l+3)…(l+n−3) the leading minors are polynomials in l. For l ≥ L₀ all their coefficients in l−L₀ are nonnegative; the finitely many smaller l are checked exactly.
- *(P):* variables ρ, x = ρ/h, c, and θ = 2bϑ with ϑ constant on each box. Then the two functions are polynomials of degree (2,2) in (x,c). Upper bounds come from Bernstein coefficients in (x,c) and a Taylor expansion of order 5 in ρ with remainder, in ball arithmetic.
- *(P′):* exact division of Φ|_{D=0} by (ρ−1)², (ρ−1)(c−1), (c−1)², and a sign check of the resulting quadratic form.

**Independent covering (`verify_cover.py`).** It starts from the region 1 ≤ c ≤ ((n+1)(n+2)/6)^{1/2}, 1 ≤ v₀ ≤ ((n+2)/3)^{1/2}, 0 ≤ w ≤ (n−1)/3, which contains all solutions, and subdivides adaptively. The moment inequality is proved again for each polynomial by exact division: (x−ξ)²(R−x)S(x) with S having nonnegative coefficients.

| n | certificates verified | boxes | boxes in the covering | result |
|---|---|---|---|---|
| 6 | 124 of 124 | 15 822 | 26 764 | all covered (119 certificates needed) |

**Tests of my verifier.** The polynomial forms agree with the definitions of the text at 1484 random points (`check_translation.py`). Changed certificates (sign of σ or τ, T⁰·0.9, τ·1.25, Z·1.3, larger R, smaller r, …) are rejected, and the covering fails if one of the certificates 0, 1, 5, 60, 118 is removed (`check_mutations.py`).

## 4. Floating-point tests of the hand-written part (evidence only)

- `check_direct.py`: the exact supremum of Ψ over all admissible (y,z,s), without θ, at 1.5·10⁶ points: at most −2·10⁻⁶ for c₁ > 1, and at most −0.02((ρ−1)²+(b−1)²+(c−1)²) near the ball.
- `check_analysis.py`: Lemma 2.1 for random concave functions; (2.1) with all constants for 9 bodies of revolution in dimensions 3, 6, 8 and all directions; (1.3); (3.1)–(3.3) for random linear images of ℓ_p balls; Proposition 2 for 5 bodies in dimensions 3, 6, 9 (equality for the ball with two caps cut off); EΨ > 0 for 9 isotropic bodies of revolution and all certificates.

## 5. Novelty

New as far as I can tell. No source that I found settles Problem 5 in any fixed dimension n ≥ 3 without symmetry or closeness assumptions (searches of today, 11:54 PT and 14:29 PT).

## 6. Fixes (text only)

1. Section 8, item 2 (n = 2): "the term −Zλ_lν_l² is not compatible with (S)" is not correct as a statement; T¹ can compensate it. Correct: Radon curves are solutions, so by Proposition 3 no certificate can exist for their parameters.

2. `check_cover.py`: replace `vmax=float((C2**n).b)` by `vmax=float((C2**n).b)*(1+1e-14)` (see Section 3). The result does not change.
3. Section 9: the reference to a file in /tmp must not go to the sheet or to a paper.
4. Say in the theorem itself (not only in the status line) that the proof is computer-assisted.

## 7. Wording that I accept for the sheet (dimension six)

> **Theorem (computer-assisted).** Every origin-symmetric convex body K ⊂ ℝ⁶ satisfying (1) is an ellipsoid. No smoothness, further symmetry or closeness to an ellipsoid is assumed.
>
> The proof reduces the problem by hand to finitely many inequalities for functions of three variables. They are verified in interval arithmetic with 124 sets of multipliers. A second program, written independently, with different arithmetic and a different covering, confirms the verification.
>
> **Proposition.** Let K ⊂ ℝⁿ, n ≥ 2, be a convex body with 0 in its interior, ϱ its radial function and σ the rotation invariant probability measure on S^{n−1}. Then (n−1)∫(t−ϱ)₊/ϱ dσ ≥ ∫_{ϱ<t}|∇log ϱ|² dσ for every t > 0.

The problem as stated (all n ≥ 3) stays open; the status line must list the settled dimensions.

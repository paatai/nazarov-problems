Curated by Paata Ivanisvili

# Hostile audit A3: the eighth Busemann–Petty problem in ℝ⁶ (N113)

Audited file: `constructor_A3.md`, md5 4ecdb1df347fccd8f0dc783a60d84775 (frozen 15:20 PT), with the files of `MAIN_READY_A3.txt`. 22 December 2026, 14:59–15:34 PT. No `blind_*` file on A3 was opened. The auditor also audited [A] (n = 4) and [A2] (n = 5) and wrote their record.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Proposition 3 (master inequality, all n ≥ 3, every position) | **VALID** |
| Lemma 10 (effective inradius), Lemma 11 (parts of degree 2), Lemma 12 (broad effect) and (4.1) | **VALID** |
| Section 5: tables and (H), steps (i)–(vi) | **VALID** |
| Computation, 1.003 ≤ λ ≤ 8/3 (55 intervals for λ, 313 cells) | **VALID**; all 368 records proved again by an own program, covering complete |
| Section 6, 1 ≤ λ ≤ 1.003 | **VALID**; proved again by an own program |
| **Theorem A₆** | **VALID** |
| Section 11 (proposed sheet text) | VALID WITH FIXES (F1) |

No gap was found. All fixes concern wording or remarks on the programs. Section 8 (n ≥ 7) is not covered. Novelty: Section 7.

## 1. Proposition 3

Checked again for every n ≥ 3 and without isotropy. A = E a^{n+1}, dS_K = nκ_nV(a^{n+1}/A)dσ, so X = E[x a^{n+1}] = vA/V.
- *(i)* min over x of bx + x⁻ⁿ/n is ((n+1)/n)b^{n/(n+1)}, and E x⁻ⁿ ≤ 1. So X ≥ ((n+1)/n)E aⁿ − 1/n ≥ 1.
- *(ii)* X ≤ A is V ≥ v.
- *(iii)* The mean of (H) contains (1−E x⁻ⁿ)/n ≥ 0 on the left; it may be dropped. e₀ = A(1+π)−X ≥ 0 is needed for e₀/X ≤ e₀, and it holds because π ≥ 0 and X ≤ A.
- *(iv)* Here the density of S_K is used, and (1.2) holds for every convex body. V(1+π) = 1+E Ψ because Eρ^{n−1} = 1.

(H) is used only through its mean, so it is needed for almost every u, with a = a(u), x = x(u). E Ψ ≥ 0, hence 1+E M−E γ ≥ 1/v > 0.

## 2. (H) from the tables: all pairs (a,x) that can occur

For an isotropic body of the cell a ∈ [Y₆/s_max, M₆·min(1,N₁/√λ_a)] by (F5), and x ≥ Ĥ(a) by (F6); Ĥ uses the smallest q, the largest s₀ and the smallest s of the cell. Nothing else about a and x is used, in particular not that K is a solution.
- x ≥ 1.02: P = 0, and γ(x) = γ_j belongs to the step below x. 1 ≤ x < 1.02: P = 0, γ = γ₀, the case j = 0. x < 1: this is the definition of P. For x ≥ 2.2 γ is constant.
- P ≥ 0 is possible because of the case j = 0; P is made nonincreasing by a running minimum, which keeps (H). P is large near x = r₀/s_b (up to 15.4), because only a ≈ Y₆/s is possible there.

*Independent test* (`test_H.py`; no table, exact inverse function χ, random λ, N in the cell): five cells (λ ≈ 1.003, 1.06, 1.28, 1.70, 2.10), 4 million random pairs each, and all pairs on x = h_min(a), at the steps of γ and of P. (H) holds; the smallest slack in the five cells is between 1.4·10⁻⁷ and 6·10⁻⁵. If P is raised by 2·10⁻³, (H) fails in all five cells; if γ is raised by 10⁻⁴ to 10⁻³, in four of them. So the test is sensitive.

## 3. Lemmas 10–12 and Section 5

**Lemma 10.** |∇ω(ρ)|² = k(ρ)ρ^{n−1}(s²−1) with s = sec α, and 1 ≤ s ≤ ρ/r because h(ν) ≥ min h ≥ r. P(ρ/(s₀s)) ≥ P(ρ/(s_as)) since s_a ≤ s₀. Every r₁ > 0 is allowed.
**Lemma 11.** The kernel of H₂ gives |f| ≤ d₂^{1/2}‖f‖; d₂ = 20 for n = 6. ‖f‖² = 2E[gf]−E f². The iteration is right: each S is a proved bound for the same function g, and L_S increases with S. I checked that c, k and c', k' are the same in S, D₁, T and F.
**Lemma 12.** Every u at an angle ≤ θ from a point of {ρ > X} lies in {h ≥ y}. ∂Λ/∂μ = (cos θ+sin θ cot β)^{n−2} decreases and is 0 at β+θ = π, so Λ(·,θ) is concave on [0,1]; with Λ(0,θ) ≥ 0 this gives Λ(μ,θ) ≥ (μ/μ̄)Λ(μ̄,θ) for μ ≤ μ̄. (4.1): E γ(h/s₀) ≥ γ₀+Σδ_iσ{h ≥ s_by_i}, then one lower bound for each j with the weights w_ij; right.
**Section 5.** (i) (z−b)(z−b') ≤ 0 for z = −Eω. (iv) γ nondecreasing, h ≥ ρ, s₀ ≤ s_b. (v) D ≥ D₁ and D ≤ D_T. (vi) chord on [D₁,D_T], which contains D; ϑ > 0; tangents of the logarithm from above; all signs in (5.3) are right. The bounds D₁ and T use only that K is isotropic. So in every cell the opposite strict inequality of Proposition 3 holds for *all* isotropic bodies of the cell.
**Section 6.** I went through Section 6 of [A2] again for n = 6: p = 2, first zero of J_{3/2} > 4.4934, Λ ≥ (4.4934/β)²−10/3, c₆ = 9π/32, d₂ = 20, vol(x) = (5x⁶−6x⁵+1)/6.
**Both ends.** Section 6 ends and Section 5 begins at the same number (the double 1.003). The last interval ends 3·10⁻¹⁶ above 8/3. λ ≥ 1 and λ ≤ (n+2)/3 are (F3).

## 4. The computation

`code_audit_A3/verify6.cpp` (md5 105c48a38628732a0f0d056a3d82fbbf) is my own program; from `p8_n6_certificates.json` it reads only cells, parameters and multipliers. Double precision, every operation moved outward by at least one unit in the last place; Taylor forms of second order and bisection.

| λ | cells | D₁ > D_T | E F > 0 | empty | result |
|---|---|---|---|---|---|
| 1.003–2.4305… | 313 | 204 | 106 (smallest bound 2.2·10⁻⁴) | 3 | all proved |
| 2.4305…–8/3 | – | – | – | 4 intervals, no body | all proved |

51 records give the range of N; N is covered without a gap in every interval, λ from 1.003 to 8/3. One minute of computing time. (In two cells with a certificate F my bounds give D₁ > D_T already.)
`region6_check.cpp` (Section 6): F ≥ (x−1)²/4 on [0.61237,1.87363] proved, also without γ for x ≤ x₀; the table (4.1) of [A2] for all a and all x; B_Q ≤ 0.00467, B_y ≤ 0.00101, B_σ ≤ 0.00147, Λ ≥ 127.6, κ_f ≤ 0.00648, ϑ ≥ 0.9939.
`mutate6.py`: 25 of 26 damaged certificates are rejected (C″, δ, β, c, c', multipliers, weights, N₀, w₀, ϑ, ends of cells, a negative multiplier); the remaining one (C″ −3 per cent in one cell) is still true. Three removed cells or intervals are found as gaps.

**Does the verification contain every inequality of the proof?** Yes, in both programs:

| Inequality | `verify_n6.py` | `verify6.cpp` |
|---|---|---|
| (F2)–(F5), c_p, A_p+l_ps, χ_* | yes | yes |
| N₁, range of N, b, b', S_ω, S_y (all iterations), μ̄_j | yes | yes |
| M ≥ Γ on x ≥ Ĥ(a), γ_j, P ≥ 0, P nonincreasing: (H) | yes (double, margin 10⁻¹²) | yes (intervals) |
| Λ(μ̄,θ), Σ_jw_ij ≤ δ_i | yes (sums of δ_i) | yes (sums of δ_i) |
| g of Lemma 10, D₁, T, D_T, α₀ on both ends of the chord, F | yes | yes |
| signs η_j, w_ij, δ, C″ ≥ 0, ϑ > 0 | yes | yes |
| covering in λ and N | yes | yes, without tolerance |

The weights are used in a slightly more general form than in (4.1): only γ ≥ g₀+Σ_i(Σ_jw_ij)1{x ≥ y_i} is needed, and this is what both programs check.

**Rounding in `verify_n6.py`.** I read the program line by line and ran a copy: the same result as in `verify_n6.txt` (368 of 368), and `verify_region_n6.py` also gives the stored result. Its rounding is right up to three places where it is not strictly outward: the index of the step of γ is computed with +10⁻⁹ (`gplain`); indicator functions are compared with X_j(1±10⁻¹⁵); the coefficients 32(b+b') are rounded to nearest. The steps are nodes of the grid, and margins of 10⁻¹² to 10⁻¹³ are subtracted elsewhere, so this has no effect. `verify6.cpp` has none of these places.

## 5. Numerical attack (evidence only)

- `attack6.py`: 400 ellipsoids in random positions with random M, γ, P satisfying (H): Proposition 3 and X ≥ 1 hold; V(1+π) computed by dS_K and by (1.2) agrees up to 5·10⁻⁷.
- 240 isotropic bodies with the symmetry O(5), among them balls with a spike or a ridge, λ ≤ 1.0434: (F2)–(F8), Lemmas 10–12, (H), the bounds b, b', S_ω, S_y, D₁, T, D_T of the cell and the opposite of Proposition 3 hold; no body lies in an empty cell or outside of the cells.
- `polytopes6.py`: |x_i| ≤ 1, Σ|x_i| ≤ c, from the cross-polytope to the cube, λ from 1.034 to 1.174: the same. In log scale the two sides differ by 0.19 to 2.75; for the cube E Ψ = 14.6, because its faces have the smallest possible distance √3q and P is large there.

## 6. Findings (all minor)

- **F1.** Section 11: (a) the lower bound of the left side is a Dirichlet energy *plus* E ρ^{n−1}g(ρ), and g may be negative; (b) the measure on the sheet is not normalised: use the mean E; (c) say that the inequality with M, γ, P is assumed for almost all u. Text: Section 8.
- **F2.** Section 5, Result: "For λ ≥ 2.4305 there is no body": the certificates begin at 2.43054…; write 2.4306.
- **F3.** Section 5 (vi): add that 1+E M−E γ > 0 by Proposition 3, so the logarithm is defined; E M−E γ may be negative.
- **F4.** Section 7: mention the three places of `verify_n6.py` above, or refer to `code_audit_A3/verify6.cpp`. In the programs for Section 6 the table (4.1) is in double precision with margins, and κ_f is computed without error bounds in `verify_region_n6.py`; for a proof refer to `region6_check.cpp`.
- **F5.** Proposition 3: M, P, γ Borel measurable. Lemma 10: write inf instead of min (P is a step function).
- **F6.** STATUS (2): r₁ is 0.8 or 0.9 times a lower bound of the radius of the ball of the same volume.

## 7. Literature and novelty

Two web searches (15:28 PT: Problem 8 in dimension six and newer global results; characterisations of ellipsoids by the surface area measure and sections), after those of 13:45 and 14:28 PT. Known for all n ≥ 3: the local theorem (Alfonseca, Nazarov, Ryabogin, Yaskin, Adv. Math. 390 (2021)). I found no global result for any n ≥ 3 outside this project, and nothing like Proposition 3. *Verdict:* Theorem A₆ and Proposition 3 NEW AS FAR AS WE CAN TELL. Problem 8 stays open for 7 ≤ n < n₀.

## 8. Accepted sheet text (N113)

```latex
\emph{Dimension six.} \emph{Every origin-symmetric convex body $K\subset\R^6$ that satisfies (2) is an ellipsoid.} No smoothness and no closeness to an ellipsoid is assumed; the proof is computer-assisted.

\emph{Outline.} Let $n\ge3$, let $K\subset\R^n$ satisfy (2) and $\E\rho_K^{n-1}=1$; put $a=A_K/\kappa_{n-1}$, $N=|K|/\kappa_n$, $x=h_KN^{-1/n}$, and let $\alpha(w)$ be the angle between $w$ and the outer normal of $K$ at
$\rho_K(w)w$. Let $M$, $\gamma$ and $P\ge0$ be bounded functions such that $a^{n+1}(1-x+P(x))+\frac1n(1-x^{-n})\le M(a)-\gamma(x)$ for almost all directions. Then the Blaschke--Santal\'o and the isoperimetric inequality give
\[
\E\Bigl[\rho_K^{n-1}\sec\alpha\,\bigl(1+P(\rho_KN^{-1/n}\cos\alpha)\bigr)\Bigr]\le N^{(n-1)/n}\bigl(1+\E M(a)-\E\gamma(x)\bigr).
\]
For $n=6$ and $K$ in isotropic position, but not a ball, one finds $M$, $\gamma$, $P$ for which the opposite strict inequality holds. In this position a large section forces a large width, so $M$ can be a quadratic polynomial
with small coefficients, and its linear term does not matter because $\E a=1$. The function $P$ is large where the boundary is steep; so the left side is at least the Dirichlet energy of an explicit function of $\rho_K$ plus the mean
of another one. The parts of degree $2$ are controlled by the isotropy, and a large value of $\rho_K$ on a small set forces $h_K$ to be large on a much larger set (L\'evy's isoperimetric inequality on the sphere). What remains are
inequalities between explicit functions of one variable: $313$ cells for two parameters of $K$ and a neighbourhood of the ball, proved in interval arithmetic.
```

## 9. Files

`code_audit_A3/`: `verify6.cpp`, `convert6.py`, `verify6.txt`; `region6_check.cpp`, `convert_region.py`, `region6_check.txt`; `test_H.py`, `.txt`; `mutate6.py`, `.txt`; `attack6.py`, `.txt`; `polytopes6.py`, `.txt`.

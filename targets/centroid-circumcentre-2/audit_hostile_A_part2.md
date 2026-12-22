Curated by Paata Ivanisvili

# Hostile audit of `constructor_A_part2.md` (N121, Theorem 4: |g−o| < c_dR for every convex body, 3 ≤ d ≤ 9)

**Object:** `constructor_A_part2.md`, md5 cf7009906170d4430ecc6682d08633e7; `code_A/oc_common.py` 7c76ba9db59644557c1235c7a88e37c2, `code_A/oc_near.py` 84e3b10e3ba8f3780af4d410704dcf13, `code_A/oc_far.py` a803d4d212c613b6cdd649759df85a7d. Started 22 December 2026, 08:55 PT; verdict 09:20 PT; final 09:29 PT.
*Disclosure.* I opened `blind_statements_A_part2.md` (it contains only the statement) and no other `blind_*` file. I am also the auditor of `centroid-circumcentre/constructor_A3.md` (Theorem 10, all d ≥ 3); so the two audits come from one person.

## 1. Verdict

**Theorem 4: VALID.** For 3 ≤ d ≤ 9 and every convex body K ⊂ R^d: |g−o| < c_dR, and c_d is optimal. No fatal, major or minor error in the proof. Four remarks on the wording (Section 7).

* *Reduction to three real variables (Sections 3–9 of the text):* every line re-derived; correct.
* *Computation:* verified twice. The constructor's programs were read line by line and rerun. An own program, in another language, with another arithmetic and other formulas, proves the conditions (A1), (A2), (B1), (B2), (C1) for every 3 ≤ d ≤ 9.
* *Role:* it is an independent proof of Theorem 10 for 3 ≤ d ≤ 9 (Section 6).

## 2. The proof, line by line

| Place | What was checked | Result |
|---|---|---|
| Lemma 0, constant | (1.1) is equation (2.1) of `constructor_A3.md`, already compared with the definition on the sheet; E′ > 0; δ < η, 1/k < c < η. Enclosures of c_d with 13 digits agree with the table | correct |
| (3.3), (3.4) | radial integral, monotonicity of h_θ, sign for Y ≤ η | correct |
| (4.1), (4.2) | M_θ does not depend on e; χ_e(θ) and σ are linear in e; so F_e is affine in e and Σλ_jF_{p_j} = h_θ. Also tested: difference below 10⁻¹⁵ | correct |
| Prop. A ⟹ Theorem | one low contact point is enough in (ii); otherwise (i) for all j | correct |
| Easy ranges | σ ≤ −δ: Minkowski–Radon with the equality case; σ ≥ 1/k: both end values of the affine function are ≤ 0; strictness near e, also if σ ≥ η | correct |
| Lemma 1 | the point ω′+tan u·e′ moves on a line parallel to e′; linear independence if a < 1 | correct |
| Lemma 2 | sign of the flux ((x−e)·ν ≥ 0, zero on r = 0); the point 0; divergence with the weight r^m; d·h_σ+σ = (d+1)c; polar integration up to ρ*; upward jumps as limits of steep slopes; strictness | correct |
| (6.1), (6.2) | the maximum of y(η−y)/(h_σ/(d−1)−y/d); an equivalent form is (η/(√α+√(α−η/d)))² | correct |
| Lemma 3 | all cases. In (c): the quotient (h_σ−ρY)/(ρ(ρY−c)) decreases, so Φ−F has its minimum at an end point; ρ* is constant for ρ ≥ h_σ/Y. Also tested on 1600 half-planes with a weight from a numerical solution of the differential equation: min(Φ−F) ≥ −10⁻¹⁶ | correct |
| Section 7, case A | (7.1), (7.2); Lemma 4 with the auxiliary function z*; continuity at u_1 and u_R; the only jump is at u_2 | correct |
| Section 7, cases B, C | edges (7.3); (7.4), (7.5); Lemma 5; the constant piece on [u_m,u_2′]; the simplification (see R1) | correct |
| Lemma 6 | a = 1 only for two ω, a null set because d ≥ 3; strictness if ρ(u_2) = 0 | correct |
| Lemma 7 | both first-order cancellations recomputed by hand; they hold exactly for k = ((d−1)κ+1)/η. Interval enclosures of the values and first derivatives at (0,1) contain 0 with radius below 10⁻⁹ | correct |
| Lemma 8 | Y_1 < Y_0, Y_1 < Y_2, Y_3 < Y_2 because T decreases; h_σ < Y_3 < Y_c by (I.5); ŵ(u_a) = W_c(Y_3/Y_2)^d < W_c; then w < W_c up to u_2 | correct |
| Section 11 | optimality | correct (also verified before) |

## 3. The constructor's programs

* **What they prove.** `oc_near.py`: (I.1)–(I.5) on 𝒩. `oc_far.py`: (A1), (A2) for 0 ≤ σ ≤ 1/k; (B1), (B2) for −σ_1 ≤ σ ≤ 0; (C1) for −δ ≤ σ ≤ −σ_1; always for all a ∈ [η,1]; boxes inside 𝒩 are left out, and in 𝒩 the conditions (A2), (B2) are checked for u ≤ u_c. With Lemmas 7 and 8 this is everything that Lemma 6 needs.
* **Coverage near the equality case.** A box is skipped only if all its points satisfy |σ| ≤ s_0−10⁻¹² and a ≥ a_0; the corner that is tested is the unfavourable one in each part. Neighbouring boxes have identical floating-point corners; the outer ranges are enlarged by 10⁻¹². No gap.
* **Reading.** Every sufficient inequality for cells was derived again. The mean value forms `dP`, `dL` use the ball u−u_0, so they contain all intermediate points. Comparisons are accepted only if they hold for the whole balls; undefined values are never accepted.
* **Rerun** (09:01–09:08 PT): all parts verified, the same numbers of boxes as in the output files.

## 4. Own verification: `code_audit_A_part2/own_rays.cpp`

C++, double precision, every operation widened outwards (one unit in the last place; four for sin, cos, asin, acos, exp, log). Differences to the constructor's programs:
* W = 1+(s_0b cosψ+c_0 sinψ)/√(b+a²sin²ψ), b = 1−a², ψ = u−u_0, s_0 = sin u_0, c_0 = cos u_0 (no cancellation near Y = 1); 𝒦 in the form of Section 2.
* On the left half (u ≤ u_0) three shorter sufficient conditions, with C_m(u) = ∫cos^m and l(u) = ∫du/cos u:
 σ ≥ 0: (C_m(u)−C_m(u_1))𝒦 ≤ Y cos^{d−1}u; σ < 0, Y ≥ h_σ: (l(u)−l(u_1))(𝒦+(d−1)|σ|) ≤ Y; σ < 0, Y ≤ h_σ: (l(u)−l(u_1))𝒦 ≤ Y e^{−I(u)}.
* Upper bounds of w_I on a cell from its value at the centre and a bound for w_I′.
* Near (0,1): own second-order differentiation rules with interval coefficients; five steps of the iteration Y_{i+1} = T(Y_i) in place of three (Lemma 8 holds for every odd number of steps).

| d | ½∂_σ²M at a = 1: σ ≥ 0, σ ≤ 0 | ∂_aM: σ ≥ 0, σ ≤ 0 | boxes (A; B, a ≤ h_σ; B, a ≥ h_σ; C) |
|---|---|---|---|
| 3 | ≥ 2.770, 0.752 | ≤ −9.56, −10.10 | 588; 50; 20706; 2864 |
| 4 | ≥ 3.528, 0.975 | ≤ −13.58, −14.42 | 474; 54; 20226; 2770 |
| 5 | ≥ 4.179, 1.058 | ≤ −17.49, −18.70 | 522; 70; 22620; 2782 |
| 6 | ≥ 4.749, 1.029 | ≤ −21.20, −22.87 | 482; 100; 26578; 2114 |
| 7 | ≥ 5.253, 0.900 | ≤ −24.67, −26.86 | 514; 128; 31392; 1840 |
| 8 | ≥ 5.698, 0.676 | ≤ −27.83, −30.61 | 504; 166; 40740; 1488 |
| 9 (σ_1 = .27, s_0 = .03) | ≥ 6.245, 1.450 | ≤ −32.93, −36.01 | 714; 62; 20766; 5110 |

All conditions are verified for d = 3, …, 9 (about 25 seconds in total). *The program can fail:* for d = 10 (as the text says), for k multiplied by 0.96, 1.01 or 1.05, and for η−0.003 in place of η it reports a failure. (For the factor 1.01 only the test of Lemma 7 at (0,1) fails; the final program contains this test.)
*A mistake of mine, found in my own check and repaired before the final runs:* in the first version the mean value term used the ball of ψ in place of u−u_0. The constructor's programs do not have this mistake.

## 5. Attacks that failed

1. **Global maximum of the planar functional, without any weight** (`planar_dp.cpp`): for given (d,σ,a) the quotient ∫F(u,ρ(u))cos^m u du / ∫ρ(u)^d cos^m u du is maximized over *all* convex sets with vertices on a polar grid, by dynamic programming. 576 half-planes for d = 3, 4, 6, 9: always negative; for a → 1 the maximum behaves like −const·σ² and tends to 0 only at σ = 0. At (0,1) the maximizer is the extremal figure of Section 11, with the angle π/2−θ_0.
2. **Whole bodies** (`body_check.py`): 400 polytopes in R³ and 120 in R⁴, also thin ones, all contact points separately. Largest value of ∫F_e/∫ρ^d: −0.026 and −0.056. (On a coarse grid one thin body gave +0.054. On a grid that reproduces the exactly known integral ∫_K(y−c)dx the value of this body is −0.028. It was a quadrature error.)
3. **Borderline choices:** σ = −σ_1 is covered by (i) and by (ii); a = h_σ by both parts of case B; σ = 0 by case A.

## 6. Is it an independent proof of Theorem 10 for d ≤ 9?

Yes. The two proofs share only the definition of c_d, the known optimality, polar coordinates and the inequality of Minkowski and Radon for low contact points.

| | `constructor_A3.md` | `constructor_A_part2.md` |
|---|---|---|
| Idea | the body is cut by cones that belong to an indefinite quadratic form | the body is not cut; the *integrand* is a sum over the contact points |
| Contact points | selected by an extremal problem | all of them, no selection |
| Planar step | explicit extremal sets | divergence theorem with a weight, no extremal sets |
| Last step | one function of one variable | inequalities between functions of three variables |
| Range | every d ≥ 3 | 3 ≤ d ≤ 9 |

No formula and no program of the first text is used in the second one. The verdict does not depend on the question whether the author knew the first text; the coordinator was asked to put this question to the author (08:58 PT), and the answer belongs into the record.

## 7. Remarks (wording; no correction of a statement)

* **R1.** Section 7, "Simplification": (B2) for w_I on all of [u_1′,u_2′] cannot hold literally where w_I′ < 0. Read: "w_I ≤ W or (w_I−W)𝒦 ≤ Y cos u·w_I′ at each point of [u_1′,u_2′]". This is what the argument needs at u_m and what the program checks.
* **R2.** Section 10, (B2), item (3): the bound w_I ≤ b(Y−η) uses cos t ≤ cos u for u_1 ≤ t ≤ u ≤ u_0. This is true because u_0 < 0 for σ < 0; so C = cos u_1. The text should say so.
* **R3.** Section 13 (b): w̄(K) ≥ 2γ_dR is a theorem of J. Linhart (Arch. Math. 29 (1977), 558–560). Give the credit; the short proof is correct.
* **R4.** Status sentences ("for d ≥ 10 item (1) stays open", "we have no example …", Sections 13, 14, 17) are outdated as soon as Theorem 10 is on record.

## 8. Novelty and accepted wording

As a statement Theorem 4 is a special case of Theorem 10 of this project (06:14 PT the same day). In the literature I know no result for d ≥ 3 on this pair for general bodies (searches of 22 December 2026, 06:50–06:56 PT, see `centroid-circumcentre/audit_hostile_A3.md`, Section 8). The method (a functional that is affine in the contact point, and the divergence theorem with an angular weight) was not found in this context.

If Theorem 10 is on the sheet, I accept this sentence:

```latex
For $3\le d\le9$ there is a second proof of the inequality, by a different method: the integrand of $\int_K(\langle x,v\rangle-c_d)\,dx$ in polar
coordinates is written as a sum over the contact points, and each summand is estimated by the divergence theorem with a weight. The final
inequalities, between explicit functions of three real variables, were verified in ball arithmetic and, with a second program written
independently, in interval arithmetic.
```

If Theorem 10 is not recorded, the theorem in Section 17 of the text is acceptable as it stands, with "open for d ≥ 10".

## 9. Files

`code_audit_A_part2/`: `own_rays.cpp`, `own_rays_output.txt` (Section 4); `planar_dp.cpp`, `ray_check.py`, `body_check.py` with outputs (tests; no proof uses them); `rerun_constructor_programs.txt`.

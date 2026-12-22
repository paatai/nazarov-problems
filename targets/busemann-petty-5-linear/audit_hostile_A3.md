Curated by Paata Ivanisvili

# Hostile audit A3 — `targets/busemann-petty-5-linear/constructor_A3.md` (problem N112, dimensions 5, 7, 8)

**Status: final, 15:20 PT, 22 December 2026.** Later dimensions (folder `code_A4/`), if any, are appended as a table only.
**Audited version:** md5 `24c481799e82734fc66de18c7af5d82f`, equal to `MAIN_READY_A3.txt`; the md5 values of all programs, certificates and outputs listed there were checked as well. Part A2 (Sections 1–4 are used here) was audited before: `audit_hostile_A2.md`.
**Not read:** any `blind_*` file, `targets/volume-product-global/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1′** (n = 5, 7, 8: every solution is an ellipsoid; computer-assisted) | **VALID.** The hand-written part has no gap; all certificates and the covering are confirmed by independent programs |
| **Lemma 1** (every convex body with 0 in the interior, n ≥ 2) | **VALID** |
| **Proposition 2** (certificates with (S), (P) exclude solutions) | **VALID** for every n ≥ 3 |
| **Proposition 3** (certificates with (S), (P″) leave only the ball) | **VALID** for every n ≥ 3 |

Fixes: text only (Section 6).

## 2. The hand-written part

**Lemma 1.** F = ρ^aD^k is Lipschitz, because ρ and h are Lipschitz and bounded below, and k ≥ 1. F ≥ 0, because ρ ≤ h. With φ = log ρ, ψ = log h: 1−D = e^{φ−ψ}, so ∇D = (1−D)(∇ψ−∇φ), and ∇(1/ρ) = −ρ^{−1}∇φ. Hence −⟨∇F,∇(1/ρ)⟩ = ρ^{a−1}[aD^ky+kD^{k−1}(1−D)(s−y)]. All signs are right. For k = 1 the factor D^{k−1} is 1, also where D = 0. Symmetry and smoothness of K are not used. The ball with disjoint caps cut off is an equality case for all a, k (F vanishes outside of the caps), which is a good test of the constants (Section 4).

**(2).** X = h(v+∇ψ) ∈ K ⊂ RB, so h²(1+z) ≤ R². Correct.

**Proposition 2.** θ(s−D) ≥ 0 and θ₂(B²−z) ≥ 0 are added; then (K_s+θ)s ≤ y(K_s+θ)²/(4(Zb²+θ₂))+(Zb²+θ₂)z. The upper bound is affine in y ∈ [0,A²], and (P) is the condition at both ends. θ and θ₂ may depend on the point. EΨ ≥ 0 needs w_j ≥ 0, which the program checks. Correct.

**(P″) and Proposition 3.** In N: no term with k_j is active (t_j ≤ 1−δ). The first condition removes y, the second one gives Φ−θD ≤ Φ|_{D=0} with equality only for D = 0. The terms with w_j vanish at D = 0, because k_j′ ≥ 1. Φ|_{D=0} and its gradient vanish at ρ = c = 1, because μ₁(1) = μ₂(1) = 0 and κ_j = 0; N is convex and contains this point, so the Hessian condition gives Φ|_{D=0} < 0 elsewhere. For c > 1 there is no solution, for c = 1 only the ball. One constant θ for the whole box is enough. Correct.

**4.1, the tail.** For even l > L: 0 < 1/λ_l ≤ 1/λ_L, |ν_l| ≤ |ν_L|, 0 ≤ ν_l² ≤ ν_L², because |ν_{l+2}/ν_l| = (l+1)/(l+n−1) < 1 for n ≥ 3. The products ν_l/λ_l and ν_l²/λ_l lie in the products of the intervals. Elimination in interval arithmetic with positive pivots proves positive definiteness of every symmetric matrix in the interval matrix. So the replacement is legitimate, and boundedness of λ_l|ν_l| is not needed any more. The interval matrix contains T¹ itself, so T¹ is positive definite, as the text says.

**What A3 takes from A2.** Sections 1–4 of A2 hold for all n ≥ 3; nothing there uses n = 6.

## 3. The computer part

**Reproduction.** `verify3.cpp` reproduces `verify_n5.txt`, `verify_n7.txt`, `verify_n8.txt` byte by byte. I read the program. Correct: the terms with w_j in Φ, K_y, K_s; the function V₂ with θ₂((R(1−D)/ρ)²−1); the search for θ in N (any θ ≥ 0 is allowed, the three conditions are then tested in intervals); the structure test (w_j ≥ 0, k_j′ ≥ 1, κ_j = 0, μ₁(1) = μ₂(1) = 0 for c₁ = 1); the tail test at L = 64, 128, ….

**Independent verifier (`verify_certs3.py`).** No common code and no common arithmetic with `verify3.cpp`.
- *(S), n = 8:* exact rational polynomials in l, all degrees at once (as for n = 6). *n = 5, 7:* every l ≤ 400 in ball arithmetic; then blocks L₁ < l ≤ 1.01·L₁ with intervals for ν_l and λ_l, for both signs of ν_l; then one box for all larger l. In the blocks |ν_l| = Γ((l+1)/2)Γ((n−1)/2)/(Γ(1/2)Γ((l+n−1)/2)) is used.
- *(P):* θ = 2bϑ and θ₂ = Zb²ζ with ϑ, ζ constant on each box. Then b cancels in (K_s+θ)²/(4(Zb²+θ₂)), and V₂ and c²V₁ are polynomials in (D,c) whose coefficients are Laurent polynomials in ρ. Upper bounds: Bernstein coefficients in (D,c), Taylor expansion of order 5 in ρ with remainder.
- *(P″):* exact division of Φ|_{D=0} by (ρ−1)², (ρ−1)(c−1), (c−1)²; the other two conditions in ball arithmetic with one constant θ.

**Independent covering (`../code_audit_A2/verify_cover.py`).** Adaptive subdivision of a region that contains all solutions; only certificates that my verifier has accepted are used.

| n | certificates verified | with c₁ = 1 | boxes for (P) | boxes in the covering | certificates needed | result |
|---|---|---|---|---|---|---|
| 5 | 150 of 150 | 2 | 246 973 | 20 979 | 146 | all covered |
| 7 | 152 of 152 | 3 | 22 929 | 31 482 | 146 | all covered |
| 8 | 204 of 204 | 3 | 26 832 | 39 218 | 168 | all covered |

(For n = 6 see `audit_hostile_A2.md`: 124 of 124, all covered.)

**One rounding step.** `check_cover.py` is the program of A2 with `vmax=float((C2**n).b)`, which is rounded to nearest. My covering does not have this step; with `vmax*(1+1e-14)` the author's program gives identical outputs for n = 5, 7, 8 (124 518, 220 071 and 295 964 cells, all covered).

**Tests of my verifier.** The polynomial forms agree with the definitions of the text at 6058 random points, a third of them with θ₂ > 0 (`check_translation3.py`). For n = 5, nine certificates were changed in 13 ways (`check_mutations3.py`). A wrong sign of σ or τ, Z·1.3 and T¹·0.5 are always rejected; R·1.08 and r·0.92 are rejected in 8 of 9 cases. In particular some certificates become wrong if the terms w_j or the terms k_j are removed: both Lemma 1 and Proposition 2 of A2 are needed.

## 4. Floating-point tests of the hand-written part (evidence only)

- *Lemma 1* (`check_A3.py`): 8 bodies of revolution, n = 3, 5, 8, a = −10,…,10, k = 1, 2, 3, 5. The inequality holds with room to spare; for the ball with two caps cut off, where equality is expected, the relative values lie between −4·10⁻⁸ and 2.5·10⁻³ if the grid points next to the edges of the caps are left out.
- *Pointwise inequality:* the exact supremum of Ψ over all (y,z,s) with s ≥ D, s² ≤ yz, y ≤ A², z ≤ B², without θ and θ₂, at 10⁴ random points per certificate: for c₁ > 1 at most −1.0·10⁻⁶, −4.9·10⁻⁶, −2.7·10⁻⁶ (n = 5, 7, 8); near the ball at most −0.0147, −0.074, −0.069 times (ρ−1)²+(b−1)²+(c−1)².
- *EΨ ≥ 0:* for 7 isotropic bodies of revolution that are not solutions (D and s from the true support function, b = Rρ^{n−1}) and all certificates; smallest values 2.3·10⁻⁵, 8.0·10⁻⁶, 1.8·10⁻⁷.

## 5. Remarks

1. *Section 5, remark 1* ("this works for every n ≥ 3 if [r,R] is short") has no proof in the text. I checked the infinitesimal version, and it is true. Write q₀ = ġᵀT⁰ġ, t = ġᵀT¹ġ, σ̃ = σᵀġ, κ̃ = τᵀġ at ρ = 1. With one term k′ = 1 of weight w and m_l = (n−1)ν_l one needs, to second order at the ball,
   q₀−2σ̃+η < 0, (nw−2κ̃)₊² ≤ 4Z(w−t), and q₀+λ_lt+2m_l(σ̃+λ_lκ̃)+m_l²(η−Zλ_l) > 0 for even l ≥ 4.
   The choice q₀ = σ̃ = 1, η = 0.9, κ̃ = nw/2, t = w/2, Z = w² with a small w satisfies all three, because (n−1)|ν₆| = 15/((n+1)(n+3)) ≤ 0.625 < 1.
2. The statements about n = 4 are numerical evidence and are labelled so.

## 6. Fixes (text only)

1. Section 5, remark 1: add "(to second order at the ball; not used)", or delete the sentence "This works for every n ≥ 3 if [r,R] is short".
2. `check_cover.py`: directed rounding of `vmax`, as in the audit of A2, fix 2. The results do not change.
3. Section 5, item 4, and Section 6 mention files of another target; this is fine in the working file, but must not go to the sheet or to a paper.

## 7. Novelty

New as far as I can tell. The searches of today (reports A and A2) gave no result for Problem 5 in any fixed dimension n ≥ 3 without symmetry or closeness assumptions.

## 8. Wording that I accept for the sheet

> **Theorem (computer-assisted).** Let n ∈ {5, 6, 7, 8}. Every origin-symmetric convex body K ⊂ ℝⁿ satisfying (1) is an ellipsoid. No smoothness, further symmetry or closeness to an ellipsoid is assumed.
>
> The proof reduces the problem by hand to finitely many inequalities for explicit functions of three variables. They are verified in interval arithmetic with 150, 124, 152 and 204 sets of multipliers. A second verification with programs that were written independently confirms this.

With the theorem for n ≥ n₀ the problem is open for n = 3, 4 and for 9 ≤ n < n₀. The status of the problem as stated (all n ≥ 3) stays "partial".

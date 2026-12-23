Curated by Paata Ivanisvili

# Second check of two additions to version 3

22 December 2026, 04:02–04:11 PT. The reader is the writer of the paper; he is not the author of either proof.

| Addition | Author of the proof | Verdict | Used in the paper |
|---|---|---|---|
| A. A Morse–Smale configuration of four points with a vertex of degree two (`AUDIT_paper_2_v3.md`, Section 4, O2; `code_audit2_v3/optional_2.diff`) | paper auditor 2 | **VALID**, no correction | yes, Remark 9.1 |
| B. Loop saddles for N = 12 (`targets/skeleton-sphere-pendant/second_check_S.md`, Section 5) | the second reader of S1–S3 | **VALID**, no correction | **no** (it was not part of the task for the merge) |

## A. Four points

*Setting.* N = 4, so B = 1, b = 4/√3, F = 1−(2−η)z²+bz³−z⁴. Section 9.3 gives for small η > 0: 0 is a maximum of degree two, s^± are saddles whose descending separatrices end at x_±, and there are no other critical points in Σ∪D_+∪D_−. To show: no saddle connection.

| Step | Check |
|---|---|
| Critical points for η = 0 are the zeros of E | 4E = 4z̄F−(1+\|z\|²)F′ (computer algebra). At a zero of F, E = −(1+\|z\|²)F′/4 ≠ 0, since the zeros of F are simple: F′ = 0 only at 0 and at (√3±i)/2, where F = 1 and F = ½∓i/(2√3). The point ∞ is not critical, because the sum of the zeros of F is b ≠ 0 |
| E = 𝖺z+𝖻 with real 𝖺, 𝖻 | computer algebra: difference 0 |
| Real zeros | E(x) = x(x³−3x+2√3)/√3; the cubic has the values 1.46, 5.46, 1.46 at −2, −1, 1, so its only real zero is x₀ = −2.1478 |
| Other zeros | z and 1 are independent over ℝ, so 𝖺 = 𝖻 = 0. Inserting gives 4x²/ρ−2ρ = 0, then ρ(1±√6) = 3±√6; the lower sign gives ρ = −0.38. ρ = 1.57980, y² = ρ−ρ²/2 = 0.3319 > 0; 𝖺(t^±) = 𝖻(t^±) = 0 exactly |
| Nondegenerate | E = (1−z²+z³/√3)(z̄−R), and the first factor does not vanish at a critical point (Lemma 5.1(a)); so "regular zero of E" is \|R′\| ≠ 1. At x₀ the derivatives √3x₀(x₀²−1) (real) and 2i(x₀²−2) (imaginary) are independent; at t^± the Jacobian is −8−4√6 (exact) |
| Small η > 0 | near x₀, t^± the implicit function theorem; near the zeros of F and near ∞ there is no critical point, uniformly in η; in Σ only 0 and s^±. So there are six critical points. Theorem 1.4(a) needs only nondegeneracy: S = M+2, M+S = 6, hence M = 2, S = 4. The points near t^± are of the same kind by symmetry; so they are saddles, and the point near x₀ is a maximum |
| Values | U(t^±) = log(\|1−ρ+(√2ρ−√3)t^±\|/(1+ρ)) = −2.186 for η = 0; the bound in the text is right, since (√2ρ−√3)√ρ < 0.64. U(s^±) → U(0) = 0 |
| No saddle connection | the descending separatrices of s^± end at zeros of F; from the other two saddles, where U has the same value, a connection would have to lead to a saddle with a smaller value, and there is none |

*Own numerical test* (all critical points, ends of all separatrices; η = 0.05, 0.02, 0.005, and two perturbations of size 10⁻⁴ of the four points for η = 0.02): always two maxima of degrees 2 and 6 and four saddles; the two saddles near 0 are joined to the same two zeros.

The statement also follows from the target `skeleton-sphere-general` (claim 4, checked twice, other proofs).

## B. Twelve points (not in the paper)

| Step | Check |
|---|---|
| The example with a double point | exact arithmetic (Sturm's theorem, own script): the coefficients of w¹¹, w¹⁰ in P are 0 and −121/20; x−a divides (1+x²)P′−12xP, and the quotient is the printed polynomial M; M and T have no real zeros, M(0) = 39/125, T(0) = 9/25; gcd(T,T′) = 1. So the real axis is a loop at the double point |
| First variation | derived again: (U₀′η)′ = −κU₀′η−v′, because ∂_y²U₀ = −24/(1+x²)²−U₀″ on ℝ; κ = 24(x−a)T/((1+x²)M) is smooth with the sign of x−a; x³U₀′ → 24.1, so E = O(\|x\|^(24/24.1)) |
| Corner | the unstable manifold at s is Im(1/w) = O(ε)(Re 1/w)², so η is bounded near ±∞ and E·U₀′·η → 0. Integration and U₀′ ≈ 2/(x−a) give θ^+ = −½∫E′v < 0 and θ^− = ½∫E′v > 0. Quadrature: −5.0016651·10⁹ and 3.4191567·10¹⁰, as in the report. The angle ϑ is a smooth function of r up to r = 0 (Lemma 2.3(b)), so the first order in ε decides for small ε |
| Splitting | the sum of the squares of the zeros becomes 12.1−2δ² > 12; ∂_ϑ log\|(w−a)²+δ²\| = −2δ²r² sin 2ϑ/\|(w−a)²+δ²\|², so the flow turns ϑ towards −π/2; the remaining part of the potential changes ϑ by O(r₀). In the variable (w−a)/δ the lower half-plane is invariant for log\|ζ²+1\| and contains no critical point; the saddle 0 attracts only the real axis. So both separatrices end at a−iδ |
| Openness | as in Section 9.4 |

So for N = 12 there are now one proof and one complete independent check. A text for the paper (about one page, Section 9.5, with an exact script) is ready; it would change "N ≥ 13" to "N ≥ 12" in Theorem 1.13(b) and in the abstract. Until this is decided, Section 13 of the paper only says that the case 4 ≤ N ≤ 12 is not treated.

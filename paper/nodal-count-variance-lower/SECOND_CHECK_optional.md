Curated by Paata Ivanisvili

# Second check of the optional additions

22 December 2026, 04:15–04:25 PT, by the writer of the paper, who also made the merge. Object: `code_audit1/optional.diff` (md5 0e5b20bf7ca37a9ec31f91c79e0eb9f8), three additions proposed by paper audit 1.

| Addition | Place in the final text | Verdict |
|---|---|---|
| 1. Ellipsoids and parallelepipeds in Theorem 4 | paragraph after Theorem 4 | **VALID**, used (without the condition on the centre) |
| 2. Squares in Theorem 2 | Remark 6.1, one sentence after Theorem 2 | **VALID**, used |
| 3. Dimension one in Corollary 5 | – | **VALID**, but classical; the text cites Slud's theorem instead |

## 1. Ellipsoids and parallelepipeds

1. *Centre.* F is stationary, so the law of the count in RD + z does not depend on z. Hence the centre may be 0.
2. *Reduction.* Every open ellipsoid with centre 0 is T(ball), every open parallelepiped with centre 0 is T(cube), T linear and invertible.
3. *The field F∘T.* Its paths are C². E F(Tx)F(Ty) = ∫cos(ξ·T(x−y))dμ(ξ) = ∫cos(Tᵗξ·(x−y))dμ(ξ), so its spectral measure is the image of μ under Tᵗ. The image of the absolutely continuous part of μ under a linear isomorphism is absolutely continuous and not zero.
4. *Components.* T is a homeomorphism, T({F∘T = ℓ}) = {F = ℓ}, the same for excursion sets, and T(RD₀) = RD. So the components contained in RD₀ and in RD correspond to each other, and Theorem 4 for F∘T and D₀ is the claim.
5. *Use after Corollary 5.* Let F satisfy the hypotheses of Theorem 3 of Beliaev, McAuley and Muirhead (2025), with integrable covariance K, and let D be a rectangle, D = TD₀ with a square D₀. Then F∘T has C³ paths, K∘T is integrable, its derivatives of order at most 2 tend to 0, and the spectral measure has a continuous density that is not zero, so its support contains an open set. The theorem and Corollary 5 apply to F∘T: the variance in RD is asymptotic to a positive constant times R². This is what the text says about Conjecture 2.21 of the paper of 2022. (That the constant is proportional to the area of D is not claimed.)

## 2. Squares for the random plane wave

Let 𝕏 be the open square of side L. It is RD of case (E) in Section 2.1 with R = L and D the cube, d = 2, ℓ = 0, level sets. Lemmas 2.2–2.5 and Propositions 3.2, 3.3 are proved for balls and cubes. The domain enters the proof of case (P) in Section 6 only here:

1. *Q_L.* sup_x ∫_𝕏 K(x−y)²dy ≤ ∫_{|z|<√2L}K² ≤ ∫_{|z|<2L}K², the integral in the remark. For the plane wave this is at most CL.
2. *The set J*, now with D(p,10/s₀) ⊂ 𝕏. In (J1), D(p,2r₁) ⊂ 𝕏 because 2r₁ ≤ 1/5 < 10/s₀. In (J2) the loop lies in D(p,8/s₀) ⊂ 𝕏. The other properties do not involve 𝕏.
3. *Lemma 6.6.* The admitted points p form a square of side L − 20/s₀, with area at least cL² for large L. The upper bounds use only that the area of 𝕏 is at most CL². There are four sides of length L; on each side E ψ_S ≤ C, because (h, ∇_S h) has a bounded density; so E αΣ_S∫_S ψ_S dS ≤ CαL.
4. Lemmas 6.2–6.4 do not involve the domain, and the conclusion is the same: Var ≥ c₄αL² = c₄ε₀L²/(1+Q_L).

## 3. Dimension one

1. An interval component of {F ≥ ℓ} inside the domain has two end points on {F = ℓ}; at most one further point of {F = ℓ} belongs to each end of the domain. So 0 ≤ N_LS − 2N_ES ≤ 2, and the two limiting variances have the ratio 4.
2. I recomputed the regression. With K = K(x−y), F(y) = ℓ and F′(y) = √τ s: E[F(x)²−1 | ·] = (ℓ²−1)K² + (s²−1)K′²/τ − 2ℓsKK′/√τ, and E[F′(x)²/τ − 1 | ·] = (ℓ²−1)K′²/τ + (s²−1)K″²/τ² − 2ℓsK′K″/τ^{3/2}. Since E|s| = E|s|(s²−1) = (2/π)^{1/2}, this gives the stated E NZ; and E Z² = 2I_R. The mark Z in the Kac–Rice formula is not bounded; use Z⁺ and Z⁻, which is possible because E N|Z| < ∞.
3. K, K′, K″ are square integrable since ρ is bounded and ∫ξ⁴ρ < ∞. By Plancherel I_R/R → 2π∫ρ²(ℓ²−1+ξ²/τ)²dξ, which is positive since the bracket vanishes at two points at most.
4. Numerical test for K(t) = e^{−t²/2} and four levels: the conditional means agree with the formula to 10⁻⁹, both sides of Plancherel's formula to all digits printed.

*Why it is not printed.* The auditor asked to look for a reference. The result is a theorem of E. V. Slud (Ann. Probab. 22 (1994), 1355–1380, Theorem 3.1): for a stationary Gaussian process with a spectral measure without atoms, a twice differentiable covariance r and a finite variance of the number of crossings, the central limit theorem holds at every level with a **positive** variance, if r is square integrable (level 0) or integrable (other levels). I read it in the form of Theorem 2.25 of the survey of M. F. Kratz (Probab. Surv. 3 (2006), 230–288; arXiv:math/0612577); the original paper was not accessible to me. All hypotheses hold in the situation of Corollary 5 with d = 1. The limit σ² of the normalized variances is at least the variance of the limit law; so σ² > 0.

## 4. Two sentences added by the merger

- "For the components of bounded size more is known" (Section 1.3): Theorem 1.3 (c) of the companion paper `paper/nodal-count-variance-upper`. I read its proof completely in paper audit 1 of that paper; it is complete and correct.
- "for the random plane wave in discs and squares of size R the variance lies between cR and CR^{5/2}" (Section 1.3): Theorem 2 and Remark 6.1 with Theorem 1.1 (b) of the companion paper, which holds in RΩ for every bounded convex open set Ω.

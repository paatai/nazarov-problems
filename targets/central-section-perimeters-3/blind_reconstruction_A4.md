Curated by Paata Ivanisvili

# Blind reconstruction of `blind_statements_A4.md` (N114, global theorem)

Statements file: md5 94a0a05d0d1672342c83fc1cb11e44db. Tuesday 22 December 2026, started 11:42 PT. Level 1 until 12:02 PT, then level 2: `blind_hints_A4.md` (md5 9fc4c6ab0b2eabd2b1d00bc1477f7183) opened at 12:02 PT.

## 1. Verdicts (first version, 13:10 PT; updated during the work)

| Part | Verdict |
|---|---|
| Reduction (two equations, pairing with R^{−1}(ρ−1), free identities) | reconstructed; all identities derived and checked numerically |
| Planar upper bound | reconstructed; rigorous program finished |
| Planar lower bound | reconstructed; rigorous program running (most cells verified) |
| Final inequalities | own multipliers found (positive margin); rigorous verification in preparation |
| **Theorem A4** | not yet complete |

## 2. Level 1 (without hints)

Normalize per_K ≡ 2π; N = ‖·‖_K = 1/ρ, w = log N, P = |∇w|, D = ∫P²dσ; R is the great-circle transform.
*Idea.* The measure η = R^{−1}ρ is nonnegative for every origin-symmetric convex K ⊂ ℝ³ (K is an intersection body). Pairing η with (1−Δ_u)per_K gives an integral of local quantities over S² and over the circle S²∩x^⊥, and at second order near the ball a contradiction with the margin ¼D if only η ≥ 0 and Rη = ρ are used. Numerically T₂(K) = ∫(η−η̄)(per_K−Δ_u per_K)du ≥ 0.92·D for all convex bodies tried. T₂(K) > 0 for all K ≠ B would prove the theorem. But the local lower bound that uses only η ≥ 0 is negative for bodies near polytopes. So level 1 gave no complete proof.

*Four test measures.* With ν = 𝒞^{−1}N, m = −A_u″(0)/(8π²) = (1+Δ⨍_{C_u}log N)/(4π) ≥ 0 (Brunn) and η, the pairings of per_K with −ν, m, η and (1−Δ)η (constants removed) were positive for all 60 convex bodies tried: at least 0.53·D, 0.05·D, 0.04·D and 0.80·D. A proof of one of these four signs is enough. At small scales only the first and the last have local main terms.

*Planar numbers* (floating point, 12000 symmetric M with per(M) = 2π, 0.577 ≤ ρ ≤ π/2). Let r = ⨍ρ, n = ⨍N, d = ⨍w_τ². Then 0.36d ≤ 1−r ≤ 0.511d and 0.51d ≤ n−1 ≤ 0.763d. In this notation the exact identity of `NOTE_B_general.md` is π∫(1−r)dν = ∫(n−1−d)du, and the right side is ≤ −0.23∫d du.

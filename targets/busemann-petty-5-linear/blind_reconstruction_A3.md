Curated by Paata Ivanisvili

# Blind reconstruction A3: target `busemann-petty-5-linear`, part A3 (Problem 5 of Busemann and Petty in dimensions 5, 7 and 8)

**First version, 22 December 2026, 16:10 PT. Work on n = 5 is still running; see the table.**

**Log (Pacific time, 22 December 2026).** 15:16 `blind_statements_A3.md` read (md5 2fdddf543332c1cb11167e49143590e6), before the report on part A2 was written; this was disclosed there. 15:26 part A2 finished. 15:38 n = 7 complete. **15:39:03 `blind_hints_A3.md` opened (md5 18ac5a0b0b84d19ac05838ecdc87e95e), because my own search for n = 5 had failed near the ball: Theorem 1′ is at level 2 for n = 5.** 15:41 heads of `verify3.cpp`, `verify4.cpp` and the numbers `code_A3/certs_n5.txt` read, in order to compare one given certificate near the ball with my own search. No given number is used below. 16:07 n = 8 complete. `constructor_A3.md`, the rest of the programs in `code_A3/`, `code_A4/` and the audits were not opened.

## 0. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| **Lemma 1** | **VALID: proved** (Section 1) | 1 |
| **Proposition 2** | **VALID: proved** (Section 2) | 1 |
| **Theorem 1′**, n = 7 and n = 8 | **VALID: proved**, computer-assisted, own certificates | 1 (found before the hints were opened for n = 7; same method for n = 8) |
| **Theorem 1′**, n = 5 | open in this version: certificates found, covering not yet checked | 2 |

| Dimension | Own certificates | Own verification | Covering | Complete at |
|---|---|---|---|---|
| 7 | yes: 1 corner, 5 strips, 400 boxes | yes, interval arithmetic | exact, no uncovered cell | 15:38 PT |
| 8 | yes: 1 corner, 5 strips, 899 boxes | yes, interval arithmetic | exact, no uncovered cell | 16:07 PT |
| 5 | yes, about 270 so far | yes for each of them | not yet checked | – |

## 1. Lemma 1

*Proof.* Let g = 1/ρ. The gauge of K is convex and homogeneous of degree 1, so (n−1)E[ψg] ≥ E⟨∇ψ,∇g⟩ for every Lipschitz function ψ ≥ 0 on S ((1.1) in the report on part A2; no symmetry is used). Take ψ = ρ^aD^k. It is ≥ 0, because 0 ≤ D < 1, and Lipschitz, because ρ and h are Lipschitz and lie between positive numbers. Put φ = log ρ and χ = log h. From 1−D = ρ/h we get ∇D = −(1−D)(∇φ−∇χ), and ∇g = −ρ^{−1}∇φ. So almost everywhere
 −⟨∇ψ,∇g⟩ = ρ^{−1}⟨aρ^aD^k∇φ−kρ^aD^{k−1}(1−D)(∇φ−∇χ),∇φ⟩ = ρ^{a−1}[(aD^k−kD^{k−1}(1−D))y+kD^{k−1}(1−D)s].
Since ψg = ρ^{a−1}D^k, the inequality (n−1)E[ψg]−E⟨∇ψ,∇g⟩ ≥ 0 is the assertion. ∎

## 2. Proposition 2

*Proof.* Suppose that K is a normalized solution with c ∈ [c₁,c₂] and r ≤ h ≤ R. Then also r ≤ ρ ≤ R, and by (2.5) of the report on part A2, at almost every point: s ≥ D, s² ≤ yz, 0 ≤ y ≤ A², h ≤ H(ρ). Moreover z ≤ B²: h(v)(v+∇χ(v)) is a point of ∂K for almost every v, so h²(1+z) ≤ R². Consider J = Φ+K_yy+K_ss−Zb²z.

*(i) The mean of J is ≥ 0.* The functions g_i, b and ρ are even and Lipschitz. As ∇g_i = ġ_i∇φ, ∇b = −b∇χ and (b−1)_l = ν_l(g₀)_l for l ≥ 2, integration by parts on each space of harmonics gives, for the part of J that comes from T⁰, T¹, σ, τ, η and Z, the mean Σ_l E[G_lᵀM_lG_l], where G_l is the vector of the parts (g_i)_l of degree l. (Indeed E[yġ_iġ_j] = E⟨∇g_i,∇g_j⟩ = Σλ_lE[(g_i)_l(g_j)_l], −2E[b s ġ_i] = 2E⟨∇b,∇g_i⟩ and E[b²z] = E|∇b|².) For l ≥ 4 the terms are ≥ 0 by (S). For l = 0: (g₀)₀ = 0 and (b−1)₀ = 0, so only T⁰ without row and column 0 occurs, and it is positive. For l = 2: (g₁)₂ = 0, because the body is isotropic. Here the squares help: with F_j = g₀−α_jg₁+κ_j we have (F_j)₂ = (g₀)₂, so ω_jE F_j² ≥ ω_jE[(g₀)₂²]. Hence the terms of degree 2 and the squares together are at least E[G₂ᵀ(M₂+(Σω_j)eeᵀ)G₂] ≥ 0 by (S). The terms with μ₁(c), μ₂(c) have mean 0. The terms with k_j have mean ≥ 0 by Proposition 2 of part A2, those with w_j by Lemma 1.

*(ii) J < 0 almost everywhere.* Let θ, θ₂ ≥ 0 be the numbers of (P) at the point (ρ,h,c). By s ≥ D and z ≤ B², J ≤ Φ−θD+θ₂B²+K_yy+(K_s+θ)s−(Zb²+θ₂)z. If y > 0, then z ≥ s²/y, and the maximum over s of (K_s+θ)s−(Zb²+θ₂)s²/y is y(K_s+θ)²/(4(Zb²+θ₂)); if y = 0, then s = 0. So J ≤ Φ−θD+θ₂B²+y(K_y+(K_s+θ)²/(4(Zb²+θ₂))). This is affine in y ∈ [0,A²] and negative at both ends by (P). The set where ρ = t_j needs both one-sided values only on a set of measure 0 or where ∇φ = 0; there y = 0 and the first inequality of (P) is enough.

(i) and (ii) contradict each other. ∎

## 3. The criterion used for Theorem 1′

To be completed in the final version. In short: the identity (3.1) and Lemma 3.1 of the report on part A2, with the terms of Lemma 1 added, a free number σ ≥ 0 also near the ball, and for n = 5 certificates for the sets c₁ ≤ c ≤ c₂, v₁ ≤ v₀ ≤ v₂, o₁ ≤ w₀/v₀³ ≤ o₂.

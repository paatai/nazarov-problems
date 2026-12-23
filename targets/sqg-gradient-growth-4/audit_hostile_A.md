Curated by Paata Ivanisvili

# Hostile audit A (fourth folder): gradient growth in critical SQG, G(M) ≥ c_α M^α for every α < 2/3 (N165)

Audited: `proof_A.tex` (md5 24a8c78163f9b2cc7f594879b2e3d167), all sections; `proof_A.pdf` (md5 cfcc901f7f19afc5c91af7a8f86a6b95), which has the same text as a fresh build of the source; `constructor_A.md` (md5 ec5f9fdb1d0544f0ae35fce822c92f82), claims, bearing and sheet text. For the plane: Theorem 2 of `paper/sqg-gradient-growth/main_v2.tex`, read before.
Started 22 December 2026, 09:08 PT. First version: 09:21 PT. Final: 09:23 PT. No `blind_*` file of this folder was opened. (I audited part 3 before. So Sections 3 and 7, which repeat its argument, are not seen here with fresh eyes; I went through them again with the new exponents.)

## 1. Verdict

| Statement | Verdict |
|---|---|
| **Theorem 1** (G_𝕋(M), G_ℝ(M) ≥ c_αM^α for every α < 2/3) | **VALID** |
| **Theorem 2** (viscosity κ, gradient ≥ cκ^{−2/3+10ε} before the time log(1/κ), 0 < ε ≤ 1/500) | **VALID** |
| Lemma 4.1 (steady state with a plateau ±b) | VALID |
| Lemma 5.2 (two bad modes, constant 0.179) and Proposition 5.4 (stability) | VALID |
| Lemma 6.2 (first bound for the plateau), Lemmas 6.3, 6.4 | VALID |

I found no gap. No proof needs a change; Section 5 lists changes of wording. "2/3 is the limit of the construction" is a heuristic statement and must be marked as such.

**Novelty:** new as far as I can tell (Section 6). N165 stays partial.

## 2. The new parts, step by step

**2.1 Class and frequencies (4.1).** f(x,−y) = −f and f(−x,2π−y) = f are preserved by the equation (determinants −1 and +1). The basis is right: the part odd in x consists of sin(jax)sin(ky), the even part of cos(jax)sin(ky/2) with k odd. 16·(frequency)² is 9j²+16k² or 9j²+4k². The values below 25 are 4 and 13 only; 25 occurs only for e; the next value is 36. So there are exactly two bad modes. The mode sin y, which was bad in part 3, is not in the class.

**2.2 Steady state (Lemma 4.1).** The projection on e gives μ, the projection on e^⊥ gives a compact continuous map of a small ball into itself, because the other frequencies have a distance ≥ 1/4 from 5/4 and |g| ≤ s. Schauder's theorem suffices: no uniqueness and no Lipschitz dependence on b is claimed, and none is used later (b is fixed when κ is fixed; all bounds are uniform in b ≤ b₀(s)). I checked in detail:
- ψ^e = O(b): g(ψ)^e lives where |e| ≤ Cs, so it is absorbed, and the even part has no frequency near 5/4.
- f(ψ) = 0 within the distance s/5 of the grid, although ψ itself is only log-Lipschitz at y ∈ 2πℤ.
- (c): the formula for ∂_yζ^o, the convergence of ∫|ξ₁|^{5/4}|ξ|^{−3}, and both kinds of strips.
- Θ_b is a weak steady state: it is a function of ψ in each strip, and ψ = 0 on y ∈ 2πℤ.

**2.3 The flow near the grid (4.3).** Directions and rates are right: the fluid goes from (±π/a,0) and (±π/a,2π) to (±π/a,π), then along y = π to O″ = (0,π), then down to O. O″ is a fixed point by symmetry, and the plateau is constant there. (4.6)–(4.12) follow from the parities of ψ^o and Ψ^e.

**2.4 Functional (Lemma 5.1).** (i) recomputed. (ii) The pairs of points on different sides of the jump of σ cost κ∫min{|ξ|,1}min{|ξ|/κ,1}|ξ|^{−3}dξ ≤ Cκℒ. (iii) is true also at t = 0, because Θ₀−bσ = b(q−σ) on 𝒩_{s/5}. So the error E1 of part 3 does not occur here.

**2.5 Two bad modes (Lemma 5.2).** I derived again the six factors of L, both Jacobians, q₁′, n₁′ and P′. The formulas for q₁′, n₁′ and P′ also agree with a direct computation on a grid for random fields of the class (errors 3·10^{−14} and 2·10^{−16}). The terms with q₁n₁ cancel because of the weight 3/ν. The Cauchy–Schwarz step gives (1/8)(5.2964·0.3868)^{1/2} = 0.17892 < 0.179. Only an upper bound for E is needed. For comparison: κ^{1/2}e^{gat} ≤ b at the time T needs about g ≤ 1/4, so 0.179 leaves some room.

**2.6 Bootstrap (Lemma 5.3, Proposition 5.4).**
- The barrier needs only M ≤ κ^{3/10}; it gives the factor M^{2/3} ≤ Cκ^{1/5} per step, and 40 steps suffice.
- The gain is in ℓ(t): ℓ′ ≤ C(b²+M²)(M+bℒ)+Cκℒ² is cubic in the small quantities, because (iii) bounds ∫|Θ−bσ| quadratically. 𝒢(Θ₀) = ℓ(0) holds exactly, since q−σ has the sign of −σ.
- Closing: √E₊ ≤ κ^{0.04}M_*+Cs^{1/2}M, then M ≤ C(√P+κ^{0.04}M_*), then Gronwall with 0.1795 < 0.18. The constants in front of s and s^{1/2} are absolute; s is chosen after them and depends on ε only. The second pass gives M ≤ κ^{0.488}e^{0.18at} ≤ κ^{0.36} ≤ b. No circle: M_* is an auxiliary function, and M(0) ≤ Cκ^{1/2} is far below it.

**2.7 First plateau bound (Lemma 6.2).** I checked the sign of every term of D_tχ, including the products with 1−χ_j:
- χ_out, χ₁: the moving widths beat |D_tψ| ≤ Cbℒ. χ₂: rate (1+ε)λ₀ against (1+ε/2)λ₀.
- χ₃, first factor: for t ≤ t₁ it is multiplied by 1−χ₂ = 0; for t ≥ t₁ x₁(t) moves faster than the fluid.
- χ₃, second factor: where χ₁ ≠ 1 one has d₁(x) ≤ Ca₀/r₁ < X, so x is near 0 and the fluid moves to y ∈ 2πℤ.
- χ₄: the only term with the wrong sign lies in r₁ ≤ y ≤ 2r₁, where χ₃ = 1.
- x₁(T₁) ≤ κ^{27ε}: the exponent is (86/3)ε+O(ε²). This is where b³ ≪ κ enters.

**2.8 Velocity and sharp plateau (Lemmas 6.3, 6.4).** The strain λ(t) is now defined with the fixed length r₁, since the plateau is intact in a fixed square. B drops out by parity in x′. The largest terms in E are ρ² and b³ρ^{−3} (exponents 2/5 against 1/3+ε). In 6.4 the backward trajectories stay at a distance ≥ κ^{1/3−18ε} ≫ b from y = π; the contribution of Θ_c is ≤ C|x₀|d(y₀) ≤ Cbℒ³ by oddness in x₀ and about y₀ = 0, π; the source from |y′| ≤ Y/8 is Cy₀^{−7/2}𝗆_i. The critical term is κbℒ³ ≪ κω.

**2.9 Sections 3 and 7.** The identity with 𝔅, the transport formula, Lemma 3.3, the folding and Schur's test in I₃, and the recursion were computed again. H_* of part 3 is now κω. The three identities for the sizes and the feedback factor κ^{8/15−16ε} are right.

**2.10 Scaling and plane (8).** 8π is a common multiple of 8π/3 and 4π; Θ(4z,4t) solves the equation with the same κ on (ℝ/2πℤ)². The datum has mean zero, so Theorem 2 of the paper applies.

**2.11 Order of the constants.** Absolute constants → s(ε) → r₁, b₀(s), C₂ → N(ε) → the constant in (7.5) → κ₀(ε). The hypothesis (H) is made on [0, log(1/κ)] from the beginning.

## 3. Exponents
`code_audit_A/exponents.py`: my own list of 66 comparisons as polynomials in ε, checked in exact arithmetic on the whole interval (0,1/500] (not on a sample). No failure. The comparisons whose margin vanishes as ε → 0 are those that force 2/3: b³ ≪ κ, b ≪ ω, x₁(T₁) ≪ 1, (6.12), and the sizes in Section 7.

## 4. Attempts to break the proof
1. *Another steady state.* When I solved (4.4) by iteration without enforcing the symmetries, rounding errors in cos(ax)sin y (a translate of e, frequency 5/4, not in the class) grew, and the iteration ended at a steady state with |φ| ≈ 1. With the symmetries it converges with |φ| ≈ 1.1s and |ψ^e| ≈ 3.4b. So Lemma 4.1 is a statement inside the class, as it says. The equation preserves the class exactly, so this does not affect the proof. A simulation has to enforce the symmetries.
2. *A fast route for the fluid of the jump.* If a field of size b may be added to the velocity, the shortest way from the height b above the jump to |x| ≤ 0.1 still takes about 2a^{−1}log(1/b) (computed quotient a·time/log(1/b): 2.81, 2.56, 2.42, 2.34, 2.28 for b = 10^{−2},…,10^{−6}, consistent with a slow convergence to 2; one family of controls was tried).
3. *Growth of the bad modes.* The supremum of the growth quotient over the six coefficients with E = 0 is 0.1785 (random search), so the bound 0.179 cannot be improved much by this argument. The truncated linearization has no growing mode in my truncations (6×12, 10×20, 14×28).
4. *The datum near the jump.* ∫_{𝒩_{s/5}}|Θ₀−bσ|/b tends to 0 with the width of the front (computed), as Lemma 5.1(iii) needs.

## 5. Wording
- **W1.** Sheet, (iii): "Then ∂_tp+u·∇p+κΛp ≤ … pointwise" holds if θ takes values between inf B and sup B everywhere. In the proof this is so only in a box; write: "In a box around O, up to an error from outside the box, …" (Proposition 3.1 is correct with its last term).
- **W2.** Sheet, last paragraph: "The construction does not give an exponent above 2/3" → "A heuristic count suggests that this construction does not give an exponent above 2/3."
- **W3.** Sheet, credits (as for part 3): the wave activity p (Killworth–McIntyre 1985; McIntyre–Shepherd 1987, (7.11); Dritschel 1988), energy–Casimir functionals (Arnold), front compression at a hyperbolic point (Constantin–Majda–Tabak 1994; He–Kiselev 2021 for smooth inviscid solutions, which includes SQG itself), stability in a symmetry class through conserved quantities (Kiselev–Nazarov; Drivas–Elgindi–Jeong).
- **W4.** `proof_A.tex`: C₂ has two meanings (Lemma 6.2, Section 7.3), and t₁ too (Lemmas 6.2 and 6.4). The date line says "Not yet checked by anyone but the constructor".

**Accepted wording:** the theorem and the paragraph "Mechanism" as proposed; "Proof in brief" with W1; "What remains open" with W2; credits W3; status "partial".

## 6. Novelty
Three more web searches on 22 December 2026 (stability of cellular steady states of SQG; lower bounds for the Lipschitz norm in critical SQG with small dissipation), after the seven for part 3: no lower bound for G(M) with a rate except those of this project, and no steady state of SQG with a built-in plateau. For the Euler equation the stability of sin x sin y in invariant subspaces has been studied recently (arXiv:2404.17957, arXiv:2601.23040); this may be cited as context, it is not used.

## 7. Correction to my report on part 3
In `../sqg-gradient-growth-3/audit_hostile_A.md`, Section 7, item (5), I wrote that ∫_{N_{s/5}}|θ₀−b sgn(sin y)| "stays ≥ 0.6b as h₀ → 0". This was an extrapolation from 0.86, 0.76, 0.64 (h₀ = 0.2, 0.05, 0.01), and it is wrong: the limit is 0.54b (s = 0.05; `check_second_proof.py`, item (5), in the code folder of part 3). It was numerical evidence for E1 only. E1 itself (the integral is ≥ cb) and the verdicts there do not change.

## 8. Not checked
The numerical illustrations of the constructor (`steady_front.py`, `spectrum.py`); his spectra show small growth rates that decrease with the resolution, mine show none, and neither is used. The cited books and papers.

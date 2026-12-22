Curated by Paata Ivanisvili

# Second check: the constant 2π in Theorem 1.12(b) is sharp (Question 13.4 of the draft of version 3)

**Verdict: VALID.** Checked: `AUDIT_paper_1_v3.md`, Section 4 (md5 9dcbfe820e7c876c066b559c5f9a402b), and `code_audit1_v3/optional_sharp_area.diff`. The answer to Question 13.4 is α = 2π; the constants 2π in Theorem 1.12(b) and π/2 in Proposition 8.1 are best possible. The diff can be applied as it is; no correction is necessary, two optional improvements are in Section 4. The statement now has two complete proofs, by different persons and with different domains (Section 1 here, Section 4 of the audit).

22 December 2026, started 03:49 PT, final 04:06 PT. Draft read: `main.tex`, md5 10a062aca26d7f8357bb91f1690e4d29 (Question 13.4, Theorem 1.12, Section 8.1 and Lemma 8.2 only).

## 1. My own proof (on file at 03:56 PT, before `AUDIT_paper_1_v3.md`, Section 4, and the diff were opened)

**Claim.** For every ε > 0 there are a simply connected domain D ⊂ S² with 2π < Area(D) < 2π+ε and a boundary point for which the function V of Theorem 1.12 has a critical point in D. So α = 2π.

*Construction.* On the upper half-plane ℍ put s = log(t/i) = σ+iτ, |τ| < π/2 (strip S), and for small κ, δ > 0

 ψ(t) = (i/t)^{1+δ} exp(κ i/(t+i)) = e^{w(s)}, w(s) = −(1+δ)s+κg(s), g(s) = 1/(1+e^s), D = ψ(ℍ).

D is a slightly deformed hemisphere with a corner of angle π(1+δ) at p = ψ(∞) = 0. The sink is at t = 0.

1. *Univalent.* 4|cosh²(s/2)| = 2(cosh σ+cos τ) ≥ 2, so |g′| ≤ ½ and Re w′ < 0: w is injective on the convex set S. Re g ∈ (0,1), |Im g| ≤ ½, so |Im w| < π and exp is injective on w(S). The area is ∫_S q dσdτ, q = |w′|²sech²(Re w), and tends to ∫_S sech²σ = 2π as κ, δ → 0.
2. *The solution on the axis.* Let μ be the pull-back of the area measure. After a Möbius map 𝔻 → ℍ the kernel of the paper gives V(t) = −(k/2π)∫(log|t−t′|+log|t−t̄′|)dμ(t′)+(k/π)Area(D)log|t|+const. For t = iy this is
 V(iy) = c−(k/2π)∫log|1+t′²/y²| dμ(t′).
 V(iy) → −∞ for y → 0. The density of μ is O(|t|^{−4−2δ}) at ∞, so ∫|t|²dμ < ∞, and for y → ∞: V(iy) = c−(k/2π) m y^{−2}+o(y^{−2}), m = ∫Re(t²)dμ.
3. *If m < 0, there is a critical point.* Then V(iy) > c for large y, V(iy) → c for y → ∞ and → −∞ for y → 0; so V has a maximum on the axis at some iy_*. The map t ↦ −t̄ preserves μ and V, so the derivative across the axis vanishes as well.
4. *m < 0 for suitable small κ, δ.* We have t² = −e^{2s}, m(δ,κ) = −∫_S e^{2σ}cos 2τ q dσdτ. For κ = 0, q depends on σ only and m = 0. For σ ≥ 0, g and g′ are O(e^{−σ}); so e^{2σ}(q_{δ,κ}−q_{δ,0}) = O(κe^{−|σ|}) uniformly in δ, and m(δ,κ) → m_0(κ) for δ → 0, m_0(κ) = κI+O(κ²). With a(σ) = ∫_{−π/2}^{π/2}cos 2τ Re g dτ and one integration by parts
 I = ∫e^{2σ}sech²σ(2a′−2a tanh σ)dσ = −2∫a(σ)W(σ)dσ, W(σ) = e^{2σ}sech²σ(2−tanh σ).
 Re g = ½−½ sinh σ/(cosh σ+cos τ), so a(σ) = −½ sinh σ ∫cos 2τ/(cosh σ+cos τ)dτ. On (0,π/2) cos 2τ decreases and has mean zero, 1/(cosh σ+cos τ) increases; so the integral is negative. Hence a is odd and positive for σ > 0. Moreover W(σ) > W(−σ) for σ > 0, because log((2+T)/(2−T)) < 2 artanh T = 2σ < 4σ for T = tanh σ. So I < 0. Choose κ small with m_0(κ) < 0, then δ small with m(δ,κ) < 0. ∎

*Consequence for Proposition 8.1.* Let Φ : 𝔻 → D be conformal, Φ(0) the critical point. ∇V(Φ(0)) = 0 means ∫(1/η+η̄)ρ_Φ dA = 2s̄_0∫ρ_Φ dA. So the strict inequality (8.2) fails for ψ = Φ, although ∫ρ_Φ dA = Area(D)/4 is as close to π/2 as we like. So π/2 is sharp, even for univalent functions.

*Why a reflex corner.* At a corner of angle π(1+δ) the first symmetric term of V is d·r^{2/(1+δ)}cos(2φ/(1+δ)), and it dominates −(k/4)r² for small r; at a smooth boundary point both have the order r², and d must be larger than a fixed positive number.

*Numerical test (`own2.py`, not in the repository).* Area/(2π) = 1.0500, 1.0628, 1.1018, 1.0226, 1.0075, 1.0045 for (δ,κ) = (.05,0), (.05,.05), (.05,.2), (.01,.05), (.005,.01), (.002,.01); m = 0, −0.0661, −0.2704, −0.0762, −0.01544, −0.01561; κI with I = −1.570796 (so apparently I = −π/2): 0, −0.0785, −0.3142, −0.0785, −0.0157, −0.0157.

*Added at 04:05 PT: the critical point itself.* (V(iy)−V(p))·y² must tend to −m > 0 and be negative for smaller y; the predicted correction is a multiple of y^(−2δ). Computed at y = e^η: (δ,κ) = (.05,.2): −2.04, −0.58, −0.013, 0.038, 0.155, 0.228 for η = 10, 20, 31, 33, 40, 50, limit 0.2704; (.2,.3): −0.318, −0.003, 0.139, 0.238 for η = 6, 8, 10, 15, limit 0.2538; (.4,.5): −0.363, −0.018, 0.129, 0.222 for η = 3, 4, 5, 7, limit 0.2450. So V has its maximum on the axis at a finite point, which is extremely close to the corner if the area is close to 2π. (In "Why a reflex corner" the angle φ is measured from the bisector.)

## 2. Section 4 of the audit, line by line

The mechanism is the same as in Section 1 (a boundary corner of angle slightly larger than π, and a small change that destroys the symmetry). The domain, a sector with a shifted vertex, is simpler than mine.

| Step | Result |
|---|---|
| Coordinate u = (1+ζ)/(1−ζ), kernel | ζ−w = 2(u−u′)/((u+1)(u′+1)), 1−w̄ζ = 2(u+ū′)/((u+1)(ū′+1)), ζ−1 = −2/(u+1); all constants and the terms log\|1+u\| cancel. Correct (also 1000 random pairs, error 6·10⁻¹⁶). The term log\|1+u′\| is integrable against ϱ_τ, so it is a constant in v |
| D_τ, density and its bound | u ↦ u^a−τ is injective on H because aπ/2 < π; bound uniform in τ ≤ 1, from \|u^a−τ\| ≥ ½\|u\|^a for \|u\|^a ≥ 2. Correct |
| Formula for v′(x) | \|x+ū\| = \|x+u\| for real x; Re(1/(x−u)+1/(x+u)) = 2x Re(1/(x²−u²)); differentiation under the integral is allowed since ϱ_τ is smooth near x. Correct |
| Estimates in and outside the disc \|u−x\| < x/2 | \|x+u\|² ≥ x²+\|u\|²; in the disc \|x²−u²\| ≥ x\|x−u\| and ∫dA/(x\|x−u\|) = π; outside \|x−u\| ≥ ¼max(x,\|u\|), in the cases \|u\| ≤ 2x and \|u\| > 2x. Correct |
| Both limits | x → ∞: dominated by 4ϱ_τ, the disc contributes O(x^(−2a)). x → 0: dominated by 4\|u\|^(−2)ϱ_τ, integrable at 0 exactly because a > 1; the disc contributes O(x^(2a−2)). Signs correct |
| I(0) = 0, I′(0) > 0 | ∂_τϱ_τ recomputed; its modulus is at most 16a²\|u\|^(2a−2)(1+\|u^a−τ\|²)^(−5/2), so the dominated bound holds; exponent 3a−3 correct; ∫cos 2φ cos aφ = sin(aπ/2)(1/(2−a)−1/(2+a)). Correct |
| Conclusion | intermediate value theorem and the symmetry u ↦ ū. Area(D_τ) → 2aπ for τ → 0. Area(D_τ) > 2π follows from (b). Correct |
| π/2 in Proposition 8.1 | at a critical point the bracket in (8.8) vanishes, so \|∫(1/w+w̄)ρ\| ≥ 2∫ρ for an injective ψ with ∫ρ = Area(D)/4. Correct |
| Remark (i), analytic boundary | v′ for Φ(r·) converges to v′ at fixed points of the axis (convergence of the densities in L¹ and locally uniformly). Correct |

*Own numerics (other quadrature).* a = 1.2, τ = 0.5: area 3.18309π, I = 3.544450, v′ changes its sign between x = 0.25 and 0.254; a = 1.5, τ = 0.2: I = 1.867360 as in `check_sharp_area.txt`; I′(0) = 6.46782, 6.90010, 8.88577 for a = 1.1, 1.2, 1.5, difference quotients 6.46781, 6.90009, 8.88575; x v′(x)·π/Area → −1.

## 3. The new part (c) for spherical caps

The diff also proves that for caps the conclusions of (b) hold up to the area 3π. Recomputed: Area = 2π(1−β); 1+c²|ζ|² = (1+c²)(1+2βx+|u|²)/|1+u|²; v = k(2β log|1+u|−log(1+2βx+|u|²)); the formula for ∂v/∂x (computer algebra: difference 0). For x > 0 it is negative for all y if β ≥ −½, and it vanishes at x = −1−2β ∈ (0,1), y = 0 if β < −½. The geodesics that end at u = ∞ are the half-lines y = const. **Correct.**

## 4. The diff

Applied in a copy to `main.tex` (md5 10a062aca26d7f8357bb91f1690e4d29) after `fixes.diff`: both apply without rejects; 43 pages, no overfull boxes, no undefined references (also with O1). No other place cites Theorem 1.12(c) or the removed question. The new sentences in the abstract, after Theorem 1.12 and in Section 8.2 are exact.

*Necessary corrections:* none.
*Optional:*
- **O1** (Section 8.2, part (d); one missing reason). Replace
  `So the disc $\{|u-x|<\frac x2\}$ contributes at most $C'\min(x^{2\alpha-2},x^{-2\alpha-2})$ to the last integral, and outside`
  by
  `In the disc $\{|u-x|<\frac x2\}$ we have $|x^2-u^2|\ge x|x-u|$, and the integral of $1/(x|x-u|)$ over this disc is $\pi$; so it contributes at most $C'\min(x^{2\alpha-2},x^{-2\alpha-2})$ to the last integral. Outside`
- **O2** (`STATUS.md`, line 43). Delete "the best area in Theorem 1.12(b)" from the list of open questions, and record there that part (d) was checked twice: proof in `AUDIT_paper_1_v3.md`, Section 4; this report.

## 5. Sheet N069

The result belongs on the sheet, as one remark. In the paragraph "No vertex of degree one", part (1) of the proof, replace

`The area must be restricted: for spherical caps of area larger than $3\pi$ the statement is false.)`

by

`The bound $2\pi$ is best possible: for every $\varepsilon>0$ there are a simply connected domain of area less than $2\pi+\varepsilon$ and a boundary point for which $V$ has a critical point in $D$, for example the sector $\{|\arg(z+\tau)|<\alpha\pi/2\}$ in the stereographic chart with the sink at $\infty$, if $\alpha>1$ is close to $1$ and $\tau>0$ is small. For spherical caps the statement is true exactly up to the area $3\pi$.)`

It changes neither the status nor the statements on skeletons, which use the theorem only for areas at most 2π.

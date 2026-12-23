Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `burkholder-heat-flow`, remark on sheet N016)

Written: 22:56 PT, 21 December 2026. Files read: `constructor_A.md` (md5 fb90e8f61985905c58d2bd1f7043cf24), `blind_statements_A.md` (md5 0c64c856f6deac57f71dfaae5d8ee71c), sheet N016 (Section "Our progress"). Not read before this verdict: `blind_reconstruction_A.md`.
Sources opened: [AAB] = arXiv:2609.28311v2 (complete); [BMS] = arXiv:math/9709215 (Sections 1, 4, 6). Notation: A z = a₊z + a₋z̄, x = |a₊|, y = |a₋|, τ = 4t, g = ∂f_t, h = ∂̄f_t.

## Verdict

**VALID WITH FIXES.** I found no gap. All steps are correct, for 2 < p < ∞ and for 1 < p < 2. The four fixes (F1–F4 below) concern the presentation and the interpretation, not the mathematics.
Claim proved: for each p ∈ (1,∞), p ≠ 2, there is a continuous f (depending on p through α) with Df ∈ L^p ∩ L² and I(0) = 0, I(t) > 0 for all large t, I(t) → 0. So I is not monotone.

## Step by step

1. **The function f.** The discs |z ∓ ½| < ½ are disjoint and lie in the unit disc; the pieces of f agree on all circles; f is continuous because α < ½; f is piecewise smooth, so its distributional derivatives are the pointwise ones. In a disc, with w = z ∓ c and
   ρ = |w/r|^{−2α}: ∂f = (1−α)ρ, ∂̄f = −α(w/w̄)ρ. In the rest of the unit disc ∂f = 1, ∂̄f = 0; outside ∂f = 0, ∂̄f = −1/z̄². Hence Df ∈ L^q if and only if 1 < q < 1/α. So α < min{½, 1/p} gives L^p and also L², which is needed below. **Correct.**
2. **I(0) = 0.** p > 2: outside +π, rest of the disc −(π − 2πr²), each small disc (pα−1)·πr²/(1−αp) = −πr². p < 2: −π/(p−1), (π − 2πr²)/(p−1), and πr²/(p−1) for each small disc. Both sums are 0 (also checked symbolically). The citation is right: [BMS, §6], the packed discs after Theorem 1
   (observation of Iwaniec reported there); for p ≥ 2 equality is stated there for the complex conjugate, which is the same as I(0) = 0 for B_p in the present form. **Correct.**
3. **Potential and moments.** f − (1/(πz̄))∗μ is antiholomorphic in ℂ and tends to 0 at ∞, so it is 0. In a small disc μ − 1 has mean zero, so ∫μ = π and ∫ω²μ = ∫_{|ω|<1}ω² = 0. The angular mean of ω²|ω|² on |ω ∓ c| = s is c⁴ + 3c²s², which gives ∫ω²|ω|²μ = −3παc²r⁴/(2−α) = −κ.
   Symbolically and by quadrature (α = 0.23: −0.0191357603). **Correct.**
4. **Formulas for g, h.** The heat extension of 1/(πz̄) is (1−e^{−|z|²/τ})/(πz̄); its ∂ is e^{−|z|²/τ}/(πτ) and its ∂̄ is −k(z/√τ)/(πτ). Checked symbolically; the formula for h was compared with an independent construction (radial pieces about their own centres): difference 1.3·10⁻¹⁴. E(ρ) = ½ − ρ/3 + ρ²/8 − …. **Correct.**
5. **Limit τ → ∞.** All derivatives of e^{−|ζ|²} and of k are bounded and ω/√τ → 0 uniformly on the support of μ; so the convergence is uniform with all derivatives. e^{−ρ} + ρE(ρ) = (1−e^{−ρ})/ρ = ∫₀¹e^{−ρs}ds is strictly decreasing with value 1 at 0. For fixed t, g and h tend to 0 at ∞, so the maximum of |g|+|h|
   exists; by uniform convergence all maximum points satisfy |ζ| ≤ ε for τ ≥ τ(ε). **Correct.**
6. **∂h near 0, and h(0).** f is odd, so f_t is odd and h is even. ∂_ζk = ζ(2E + ρE′) = ζ(1 + O(ρ)). The difference between ∂_ζ(τh(√τζ)) and −∂_ζk is odd and its first derivatives tend to 0 uniformly, so it is at most o(1)|ζ|. This gives the bound ½|ζ| for |ζ| ≤ ε. Next,
   τh(0) = −(1/π)∫(ω²/τ)(½ − |ω|²/(3τ) + O(τ⁻²))μ = −κ/(3πτ²) + O(τ⁻³): the first term vanishes by ∫ω²μ = 0 and the second does not. Numerically −3πτ³h(0)/κ = 0.903, 0.975, 0.994 at t = 1, 4, 16. **Correct.**
7. **h ≠ 0 at every maximum point of |g|+|h| (t large).** If h(z₀) = 0, then |h(z₀+v)|+|h(z₀−v)| ≤ 2g(z₀) − g(z₀+v) − g(z₀−v) = O(|v|²), because g > 0 is smooth. So Dh(z₀) = 0. By step 6 this is possible only for z₀ = 0, but h(0) ≠ 0. **Correct.** (See F3 for the wording.)
8. **J(s) ≥ 0.** [AAB, Theorem 1] is stated for smooth periodic perturbations. With A = 0 it gives ∫_ℂL(Dψ) ≥ 0 for ψ ∈ C_c^∞ by dilation into one cell. The passage to Df_t/s ∈ L² uses |L(A) − L(B)| ≤ C(|A|+|B|)|A−B| (the gradient of L is at most 2|A| on both sides of |A| = 1) and the density of the gradients of C_c^∞ functions
   in the gradients of the homogeneous Sobolev space (logarithmic cut-off). So J(s) ≥ 0 for every s > 0. **Correct**, to be said (F2).
9. **∫det Df_t = 0.** ∂f_t and ∂̄f_t are in L² and have Fourier transforms of the same modulus. **Correct.** (Numerically 10⁻¹⁵.)
10. **Formula for J(s).** (L − det)(A) = 0 for x+y ≤ 1 and = 2x − 1 − x² + y² = (1−(x−y))(x+y−1) for x+y > 1. With step 9 this is the displayed formula, for every p. In particular J(s) = 0 for s ≥ m. **Correct.**
11. **Mellin formula.** With N = x+y:
    - p > 2: ∫₀^∞ s^{p−1}(L−det)(A/s) ds = 2/(p(p−1)(p−2)) · B_p(A). With L in place of L − det the integral diverges at s = ∞ if det A ≠ 0 and p ≥ 2.
    - 1 < p < 2: ∫₀^∞ s^{p−1}L(A/s) ds = 2/(p(2−p)) · B_p(A). With L − det the integral diverges at s = 0 if det A ≠ 0.
    In both cases the integral of the absolute value is at most C_p|A|^p, and Df_t ∈ L^p, so Fubini's theorem applies: I(t) = c_p∫₀^∞s^{p−1}J(s)ds with c_p > 0. For p > 2 this uses step 9 before the integration in s. I checked both formulas by hand and numerically (p = 1.1, 1.5, 1.9, 2.2, 3, 4, 7.5).
    **Correct** as stated in the text, but the two cases need one sentence (F1).
12. **J(s) > 0 for s slightly below m.** The set K of maximum points is compact and |h| ≥ 2δ > 0 on K. For s < m close to m, {|g|+|h| > s} is a non-empty open set contained in a neighbourhood of K where |h| > δ; there |g|−|h| = (|g|+|h|) − 2|h| ≤ m − 2δ < s. So the integrand is positive. With step 8, I(t) > 0. **Correct.**
13. **I(t) → 0.** |B_p(A)| ≤ C|A|^p and |Df_t(z)| ≤ Cτ⁻¹(1+|z|²/τ)⁻¹, so I(t) = O(τ^{1−p}). **Correct**; not proved in the text (F4).
14. **Conclusion.** I(0) = 0 < I(t₀) and I(∞) = 0. Since Df_t → Df in L^p as t → 0, I is continuous at 0; so I is not monotone on (0,∞) either.

Hidden assumptions looked for and not found: p close to 1 (α < ½ is used only for L²), p close to 2 (the constants blow up but stay positive), large p (α < 1/p), several maximum points, zeros of h away from the maximum (harmless). The value p = 2 is excluded and must be: B₂ = −det, I ≡ 0.

## Numerics (own program; not copied from the constructor)

Radial pieces convolved about their own centres, polar grid, exact tail of the integral; error estimates below 10⁻¹¹; ∫det Df_t = 0 to 10⁻¹⁵. Two discs, c = r = ½, α = 0.23:

| t | p = 4 | p = 3 | p = 1.5 | p = 1.2 |
|---|---|---|---|---|
| 0.001 | 3.71e−5 | 9.26e−6 | 1.16e−6 | 1.48e−6 |
| 0.01 | 1.089e−3 | 2.710e−4 | 3.388e−5 | 4.342e−5 |
| 0.03 | 1.774e−3 | 4.591e−4 | 6.117e−5 | 7.947e−5 |
| 0.1 | 1.497e−4 | 4.785e−5 | 8.960e−6 | 1.251e−5 |
| 1 | 4.78e−10 | 7.32e−10 | 1.52e−9 | 3.46e−9 |

One disc (the example of the sheet, p = 4): 4.287e−4, 6.706e−4, 4.625e−5 at t = 0.01, 0.03, 0.1. **The three numbers on the sheet are confirmed.** In all computed cases I(t) > 0 for every t > 0, not only for large t.
Second, independent test: a formal second variation about the point source gives I(t) ≈ C_p κ² τ^{−p−3} with an explicit C_p > 0 (for p > 2 and p < 2). Computed I(t) divided by this: 0.644, 0.802, 0.895, 0.946, 0.973 (p = 4, t = 1, 2, 4, 8, 16), extrapolated 0.997–1.000; similarly for p = 3, 2.5, 1.5, 1.2 and for α = 0.1.
So the positivity for large t is confirmed without the black box.

## Required fixes (all minor)

- **F1 (Mellin formula).** Replace "I(t) is a positive multiple of ∫₀^∞s^{p−1}J(s)ds. Since ∫det Df_t = 0, J(s) = …" by: first ∫det Df_t = 0 and the formula for J(s); then "By Fubini's theorem I(t) = c_p∫₀^∞s^{p−1}J(s)ds, c_p > 0. For p > 2 this follows from the pointwise formula for L − det, with 1/c_p = 2/(p(p−1)(p−2)),
  and for 1 < p < 2 from the one for L, with 1/c_p = 2/(p(2−p))."
- **F2 (use of the black box).** Say once that [AAB, Theorem 1] is used with A = 0, after dilation and density, for maps with Df ∈ L².
- **F3 (maximum points).** "so all first derivatives of h vanish at z₀; hence z₀ = 0, which contradicts h(0) ≠ 0." (At z₀ = 0 the first derivatives do vanish; the contradiction is h(0) ≠ 0.)
- **F4 (interpretation).** The sentence "A Bellman function proof of (1) with the function b would need that this integral is nondecreasing" claims too much: other flows, additional terms or a dual form are not excluded. Accepted: "So (1) cannot be proved by showing that this integral is monotone in t." Also give the one-line reason for I(t) → 0 (step 13).

Optional: (a) by [AAB], I ≥ 0, so with I(0) = I(∞) = 0 the function I is monotone if and only if I ≡ 0; the claim says exactly that an extremal function need not stay extremal under the heat flow. (b) The radial extremal functions f = u(|z|)z of [BMS, Theorem 1] do stay extremal: u(|z|) solves the radial heat equation in ℝ⁴ and stays decreasing,
and ∂f ≥ 0 is preserved; so for them I ≡ 0. This explains why a non-radial example is needed.

## Novelty

**NEW AS FAR AS I CAN TELL; a remark, not a theorem of independent weight.** Searches (arXiv full texts and listings to 21 December 2026, citations of the sources, web): no statement on the behaviour of ∫B_p(Df_t) along the heat flow was found. Not in [AAB] (no heat flow), not in Guerra (arXiv:2608.23388), not in the survey of Bañuelos (arXiv:1012.4850).
Closest: **Bruno–Pasqualotto, arXiv:2608.06367v1 (6 August 2026), Lemma 3**: quasiconvexity of the quartic functions |A|⁴ − 2γ|A|²det A, |γ| ≤ 2/√3, is proved there by monotonicity of the integral along the componentwise heat flow (the same argument, periodic, in Gammer, arXiv:2610.35216). The remark shows that this method cannot work for B_p, p ≠ 2, already at A = 0.
This paper **should be cited on the sheet**; it is the best reason to record the remark. Domelevo–Petermichl (arXiv:2609.13573v2, Section 5) estimate the dissipation of Burkholder's function along heat martingales, for one second order Riesz transform on the lattice; no conflict.
Known ingredients: the extremal functions ([BMS, §6], Iwaniec), the Mellin formula ([BMS]), the black box ([AAB]).

## Accepted wording for the sheet

"Let 1 < p < ∞, p ≠ 2. There is a continuous f with Df ∈ L^p such that I(t) = ∫B_p(Df_t) dA satisfies I(0) = 0, I(t) > 0 for all large t and I(t) → 0. So I, which is nonnegative by [AAB], is not monotone. Hence (1) cannot be proved by showing that this integral is monotone along the heat flow, the method used for quartic functions in [Bruno–Pasqualotto]."
The status of N016 does not change.

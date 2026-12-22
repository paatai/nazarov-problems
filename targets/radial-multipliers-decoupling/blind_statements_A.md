Curated by Paata Ivanisvili

# Blind statements A: radial Fourier multipliers (target `radial-multipliers-decoupling`)

This file contains definitions and claims only. It gives no hints about proofs.

## Definitions

* `d ≥ 2` is the dimension. `f̂(ξ) = ∫_{ℝ^d} f(x) e^{-2πi⟨x,ξ⟩} dx`, `F^{-1}` is the inverse transform. `‖·‖_p` is the norm of `L^p(ℝ^d)`; `1/p + 1/p' = 1`.
* For a bounded measurable function `m` on `ℝ^d` put `T_m f = F^{-1}[m f̂]` for Schwartz functions `f`, and `‖T_m‖_{p→p} = sup{‖T_m f‖_p : f Schwartz, ‖f‖_p ≤ 1} ∈ [0,∞]`.
* `m` is radial if `m(ξ) = m_0(|ξ|)` for almost every `ξ`. A function `K ∈ L^p(ℝ^d)` is radial if `K(x) = k(|x|)` almost everywhere. The support of `K̂` is meant in the sense of distributions.
* `(Ann_p)` is the following statement for a fixed annulus `{a ≤ |ξ| ≤ b}`, `0 < a < b < ∞`: there is a constant `A` such that `‖K∗f‖_p ≤ A ‖K‖_p ‖f‖_p` for every radial `K ∈ L^p(ℝ^d)` with `supp K̂ ⊂ {a ≤ |ξ| ≤ b}` and every Schwartz function `f`.

## Claims

**Theorem U.** Let `d ≥ 3` and `1 < p < 2(d+1)/(d+3)`.

1. *(Fixed annulus.)* For all `0 < a < b < ∞` the statement `(Ann_p)` holds, with `A` depending only on `d, p, a, b`. Consequently, for every bounded radial `m` supported in `{a ≤ |ξ| ≤ b}`: `T_m` is bounded on `L^p(ℝ^d)` if and only if `F^{-1}m ∈ L^p(ℝ^d)`, and `C^{-1}‖F^{-1}m‖_p ≤ ‖T_m‖_{p→p} ≤ C‖F^{-1}m‖_p` with `C = C(d,p,a,b)`.
2. *(All bounded radial multipliers.)* For every Schwartz function `η ≢ 0` there is `C = C(d,p,η)` such that for every bounded measurable radial `m`

   `C^{-1} sup_{t>0} t^{d/p} ‖T_m[η(t·)]‖_p ≤ ‖T_m‖_{p→p} ≤ C sup_{t>0} t^{d/p} ‖T_m[η(t·)]‖_p`.

   (Both sides may be infinite. Equivalently the supremum is `sup_{t>0} ‖F^{-1}[m(t·) η̂]‖_p`.)

**Theorem G.** Let `d ≥ 2` and `1 < p_2 < 2d/(d+1)`. Assume that `(Ann_{p_2})` holds for one annulus `{a ≤ |ξ| ≤ b}`, `0 < a < b < ∞`. Then for every `p` with `1 < p < p_2` and every Schwartz function `η ≢ 0` the two-sided estimate of Theorem U, part 2, holds for every bounded measurable radial `m`, with a constant depending only on `d, p, p_2, a, b, η` and the constant `A` of `(Ann_{p_2})`.

**Theorem S (dimension at least four, arbitrary coefficients).** Let `d ≥ 4` and `1 ≤ p < 2(d+1)/(d+3)`. Let `σ_r` be the surface measure of the sphere `{|x| = r}` in `ℝ^d` (total mass `|S^{d-1}| r^{d-1}`), and let `ψ` be a radial Schwartz function on `ℝ^d` with `∂^γ ψ̂(0) = 0` for all multi-indices `|γ| < d`. Then there is `C = C(d,p,ψ)` with

`‖ ∫_1^∞ ∫_{ℝ^d} h(y,r) (ψ∗σ_r)(·−y) dy dr ‖_{L^p(ℝ^d)} ≤ C ( ∫_1^∞ ∫_{ℝ^d} |h(y,r)|^p dy r^{d-1} dr )^{1/p}`

for every measurable `h` for which the right side is finite. (With the function `ψ` fixed in [HNS2] this is Hypothesis Sph(p,d), problem N160.)

**Corollary W (dimension at least four).** Let `d ≥ 4`.

1. *(N159(b).)* Let `1 < p < 2(d+1)/(d+3)`, `λ = d(1/p−1/2)−1/2` and `ρ_λ(ξ,τ) = (1−|ξ|²/τ²)_+^λ` on `ℝ^d×ℝ`. Then `f ↦ F^{-1}[ρ_λ f̂]` is bounded from `L^p(ℝ^{d+1})` to `L^{p,∞}(ℝ^{d+1})`.
2. *(N219.)* Let `2(d+1)/(d−1) < q < ∞` and `σ = d(1/2−1/q)−1/2`. Then `(∫_1^2 ‖e^{it√(−Δ)} f‖_{L^q(ℝ^d)}^q dt)^{1/q} ≤ C ‖(I−Δ)^{σ/2} f‖_{L^q(ℝ^d)}`.

For `d = 3` no consequence for N159(b), N160 or N219 is claimed.

## Published results that may be used as black boxes

* **[BD]** J. Bourgain, C. Demeter, *The proof of the ℓ² decoupling conjecture*, Ann. of Math. (2) 182 (2015), 351–389; arXiv:1403.5335v3. **Theorem 1.2:** let `C^{n-1} = {(ξ_1,…,ξ_{n-1}, (ξ_1²+…+ξ_{n-1}²)^{1/2}) : 1 ≤ ξ_1²+…+ξ_{n-1}² ≤ 2} ⊂ ℝ^n`, let `N_δ(C^{n-1})` be its `δ`-neighbourhood and `P_δ(C^{n-1})` the partition of `N_δ(C^{n-1})` associated with a given partition of `S^{n-2}` into `δ^{1/2}`-caps. If `supp f̂ ⊂ N_δ(C^{n-1})`, then for each `ε > 0`
  `‖f‖_p ≲_ε δ^{-(n-2)/4 + n/(2p) - ε} (Σ_{θ∈P_δ} ‖f_θ‖_p²)^{1/2}` if `p ≥ 2n/(n-2)`, and `‖f‖_p ≲_ε δ^{-ε}(Σ_θ ‖f_θ‖_p²)^{1/2}` if `2 ≤ p ≤ 2n/(n-2)`, where `f_θ` is the Fourier restriction of `f` to `θ`. (The paper prints `S^{n-1}` for the sphere that is partitioned.)
* **[HNS]** Y. Heo, F. Nazarov, A. Seeger, *Radial Fourier multipliers in high dimensions*, Acta Math. 206 (2011), 55–92; arXiv:0902.0943: Lemma 2.2 (dyadic interpolation), Lemma 7.1 and the arguments of Sections 7 and 8.
* **[HNS2]** Y. Heo, F. Nazarov, A. Seeger, *On radial and conical Fourier multipliers*, J. Geom. Anal. 21 (2011), 96–117; arXiv:1001.2789: Corollary 1.3 (only for Corollary W, part 1). For Corollary W, part 2: [HNS], Section 10 (Lemma 10.2, Proposition 10.3 and the proof of Theorem 10.1), where the range of the exponent enters only through [HNS, Lemma 6.2].
* Textbook facts: Riesz–Thorin and the three lines theorem, Young, Plancherel, stationary phase, the vector-valued maximal inequality of Fefferman–Stein, Peetre's maximal inequality for band-limited functions, Littlewood–Paley theory, Vitali and Whitney coverings.

Not allowed: any unrefereed text, in particular the manuscript of problem N158 and everything that depends on it.

## The question of the sheet N157, for comparison

"Does the same characterization hold for every `d ≥ 2` and every `1 < p < 2d/(d+1)`? In particular, for radial `m` supported in `{1/2 < |ξ| < 2}`, is `T_m` bounded on `L^p(ℝ^d)` iff `m̂ ∈ L^p(ℝ^d)`, for all `d ≥ 2` and `1 < p < 2d/(d+1)`?" ("The same characterization" is the two-sided estimate of Theorem U, part 2.)

**What is answered.** Theorem U answers both questions affirmatively for `d ≥ 3` in the range `1 < p < 2(d+1)/(d+3)`. Known before from refereed work: `d ≥ 4`, `1 < p < (2d-2)/(d+1)` [HNS]; for `d = 4` and `m` supported in an annulus `1 < p < 36/29`, and for `d = 3` a restricted strong type estimate for `1 < p < 13/12` (Cladek, Anal. PDE 11 (2018)). **What is not answered:** `d ≥ 3` and `2(d+1)/(d+3) ≤ p < 2d/(d+1)`; `d = 2`. Theorem G reduces the first question to the second one in every dimension.

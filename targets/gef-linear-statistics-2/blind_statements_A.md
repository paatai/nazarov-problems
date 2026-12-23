Curated by Paata Ivanisvili

# Blind statements A — target `gef-linear-statistics-2` (problem N078)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting and normalizations
- ζ_0, ζ_1, … are independent standard complex Gaussian variables (E|ζ_k|² = 1); F(z) = Σ_{k≥0} ζ_k z^k/√(k!) is the Gaussian entire function (GEF), 𝒵 its zero set; dA is area measure on ℂ. The mean density of 𝒵 is 1/π.
- For a real continuous function h ≢ 0 with compact support and r > 0: n(r,h) = Σ_{a∈𝒵} h(a/r), E n(r,h) = (r²/π)∫h dA, n̄(r,h) = n(r,h) − E n(r,h). Put c_*(h) = +∞ if max h > 0, and c_*(h) = (1/π)∫|h|dA if h ≤ 0 everywhere.
- 𝒰 is the set of all subharmonic functions u : ℂ → [−∞,∞) with u(w) ≤ ½|w|² for all w ∈ ℂ, u(w) = ½|w|² for all w outside some disc (depending on u), and u ∈ W^{1,2}_loc(ℂ). For u ∈ 𝒰 let ν_u = (1/2π)Δu (Laplacian in the sense of distributions; a positive Radon measure, equal to dA/π outside a disc), and

  ℰ(u) = (1/2π) ∫_ℂ |∇(u − ½|w|²)|² dA + (2/π) ∫_ℂ (½|w|² − u) dA ∈ [0,∞).

- For c > 0 let J_h(c) = inf{ ℰ(u) : u ∈ 𝒰, ∫h dν_u − (1/π)∫h dA ≥ c } (inf ∅ = ∞). (For h ∈ C²: ∫h dν_u − (1/π)∫h dA = (1/2π)∫(u − ½|w|²)Δh dA.)

## Claims
**Theorem 1.** Let h be real, continuous, compactly supported, h ≢ 0.
(a) On (0, c_*(h)) the function J_h is finite, positive, convex, continuous and strictly increasing, and J_h(c) → 0 as c ↓ 0.
(b) For every c ∈ (0, c_*(h)):

  lim_{r→∞} r^{−4} log P{ n̄(r,h) > c r² } = lim_{r→∞} r^{−4} log P{ n̄(r,h) ≥ c r² } = − J_h(c).

(c) If c_*(h) < ∞ (that is, h ≤ 0) and c ≥ c_*(h), then P{ n̄(r,h) > c r² } = 0 for every r > 0.

**Corollary 2 (both signs; normalization of the source).** Let h be as in Theorem 1 and c > 0. The limits lim_{r→∞} r^{−4} log P{ r n̄(r,h) > c r³ } and lim_{r→∞} r^{−4} log P{ r n̄(r,h) < −c r³ } exist in [−∞,0); they equal −J_h(c) and −J_{−h}(c) for c < c_*(h) and c < c_*(−h) respectively, and they are −∞ for c ≥ c_*(h) and c ≥ c_*(−h) respectively.

(Consistency check that a reader may use: replacing h by the indicator of the unit disc and the constraint by ν_u(𝔻) = 0, the infimum of ℰ is e²/4, the constant in the hole probability P{no zeros in {|z| < r}} = exp(−(e²/4+o(1))r⁴).)

## What may be used
- The large deviation principle for zeros of Weyl polynomials: let μ_n be the empirical probability measure of the zeros of Σ_{k=0}^n ζ_k (√n z)^k/√(k!). Then (μ_n) satisfies a large deviation principle in the space M₁(ℂ) of probability measures with the weak topology, with speed n² and good rate function I_W − min I_W, where I_W(μ) = 2 sup_{z∈ℂ}(∫log|z−w|dμ(w) − ½|z|²) − ∬log|z−w|dμ(z)dμ(w) when ∫log(1+|z|²)dμ < ∞ (and the natural extension otherwise). Sources: R. Butez, thesis, Université Paris-Dauphine, 2017, Theorem 5.2, after O. Zeitouni, S. Zelditch, Int. Math. Res. Not. IMRN 2010, no. 20, 3935–3992; also stated as Theorem 2.3 of S. Ghosh, A. Nishry, Constr. Approx. 48 (2018) 101–136, arXiv:1810.03268. The minimizer of I_W is the uniform distribution on the unit disc.
- M. Krishnapur, J. Stat. Phys. 124 (2006) 1399–1423 (overcrowding estimates); any other published theorem quoted with exact hypotheses. Textbook potential theory and probability.

## Not claimed
Nothing for the regimes |n̄| ≍ 1 (large deviations at t ≍ r in the source) or 1 ≪ |n̄| ≪ r²; no error terms, no uniformity in c or h; no explicit solution of the variational problem and no statement about its minimizers; nothing for discontinuous h.

## Question on the sheet (for the match)
F. Nazarov, M. Sodin, ICM 2010, Section 1.4.4: "To the best of our knowledge, until now, there have been no results about large or huge deviations for smooth linear statistics of random complex zeroes when t is comparable or much larger than r" (t is the threshold for r n̄(r,h) in units of σ‖Δh‖_{L²}). The sheet asks for the order of magnitude and ideally the exact asymptotics for t ≍ r and for t/r → ∞, and names as open "the existence and value of the limit of r^{−4} log P{±r n̄(r,h) > cr³} for fixed c". Say whether Theorem 1 and Corollary 2 settle this item, and whether they are in print.

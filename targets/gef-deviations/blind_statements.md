# Blind reconstruction — statements only (target gef-deviations, problem N078)

Setting, notation and the fixed normalization: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, or
`code_A/`). In particular: F(z) = Σ ζ_n zⁿ/√(n!) (Gaussian entire function), zero set 𝒵; h ∈ C²₀(ℂ) real, h ≢ 0; n(r,h) = Σ_{a∈𝒵} h(a/r),
n̄(r,h) = n(r,h) − E n(r,h); A₊ = max(−Δh), A₋ = max(Δh), ‖Δh‖_∞ = max(A₊, A₋); the identity 2πr² n̄(r,h) = ∫ Δh(z/r)(u(z) + γ/2) dm(z), u = log|F|e^{−|z|²/2}.

Tools you may use without proof (with precise references): Jensen's formula, Gaussian and Poisson tail bounds, Cameron–Martin / changes of
measure for Gaussian vectors, properties of the Fock space and its reproducing kernel, Seip–Wallstén (Riesz sequences / interpolation in Fock
space) — state precisely which version you use and its hypotheses —, Sodin–Tsirelson asymptotic normality, and the known results listed in
`NOTE.md` §3.

## Claims to reconstruct (prove or refute each, with your own proof)

**G1 (t ≍ r: order r²).** For every κ > 0 and each sign: 0 < liminf_{r→∞} r^{−2}(−log P{±r n̄(r,h) > κr}) ≤ limsup_{r→∞} r^{−2}(−log P{±r n̄(r,h) > κr}) < ∞.
Moreover the limsup is ≤ 4κ/A_± for every κ, and the liminf is ≥ c(h) κ²/log(1/κ) for small κ.

**G2 (r ≪ t ≪ r³: sharp asymptotics).** If t/r → ∞ and t/r³ → 0, then log P{±r n̄(r,h) > t} = −(1 + o(1)) 4rt/A_±; hence
log P{r|n̄(r,h)| > t} = −(1 + o(1)) 4rt/‖Δh‖_∞. (Say which inputs the sharp constant needs; the claim is that the upper bound on probabilities with
the sharp constant uses a Seip–Wallstén-type theorem, and without it the constant is obtained within a factor 0.991.)

**G3 (exponential moments at speed r²).** Λ_r(θ) = log E e^{θr² n̄(r,h)} satisfies Λ_r(θ) = O((r+1)²) for θ < 4/A₊ (or at least for θ < 4π/(3.17A₊)
unconditionally), and Λ_r(θ) ≥ c r⁴ for θ > 4/A₊ and large r. Consequently, in the normalization P{r n̄ > tσ‖Δh‖₂} with σ² = ζ(3)/(16π), the Gaussian
asymptotics −(½ + o(1))t² fail along t = Kr for every K > 8σ‖Δh‖₂/A₊.

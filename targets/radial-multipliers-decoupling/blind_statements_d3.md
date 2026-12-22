Curated by Paata Ivanisvili

# Blind statements: dimension three, arbitrary coefficients (N159(b), N160, N219)

Definitions and claims only; no hints about proofs. Notation and definitions: `blind_statements_A.md` of this folder (allowed).

**Theorem D3.** Let d = 3.
(a) Hypothesis Sph(p,3) holds for 1 ≤ p < 4/3. That is: the inequality of Theorem S in `blind_statements_A.md` (σ_r the surface measure of the sphere of radius r, ψ a radial Schwartz function whose Fourier transform vanishes to order d at 0, *arbitrary* measurable h(y,r) for which the right side is finite) holds for d = 3 and 1 ≤ p < 4/3.
(b) For 1 < p < 4/3 and λ = 3(1/p − 1/2) − 1/2 the cone multiplier (1 − |ξ|²/τ²)_+^λ maps L^p(ℝ⁴) to L^{p,∞}(ℝ⁴).
(c) For 4 < q < ∞ and σ = 3(1/2 − 1/q) − 1/2: (∫_1^2 ‖e^{it√(−Δ)}f‖_{L^q(ℝ³)}^q dt)^{1/q} ≤ C‖(I − Δ)^{σ/2}f‖_{L^q(ℝ³)}.
(d) If the two estimates (LS)_3 and (RS)_3 of `constructor_B.md` are taken as black boxes, then (a), (b), (c) hold for 1 ≤ p < 3/2, 1 < p < 3/2, 3 < q < ∞.

**Discrete form that is enough.** F_P, P = (y,r), are the smoothed spheres of `constructor_B.md` or `constructor_A.md` (your choice of the smoothing). For every finite 1-separated set 𝒫 ⊂ ℝ³×[1,∞) and all complex c_P: ‖Σ c_P F_P‖_p^p ≤ C_p Σ |c_P|^p r², 1 < p < 4/3 (under the black boxes of (d): 1 < p < 3/2).

## Allowed
* `blind_statements_A.md`, `blind_statements_B.md`, `constructor_A.md`, `constructor_B.md` of this folder. Both constructor files passed two audits; every result in them may be used as a black box, and they show which step fails for d = 3 if h is not a product f(y)k(r).
* The published theorems listed in `blind_statements_A.md`; textbook facts.

## Forbidden
`blind_reconstruction_A.md`, every `audit_*` file, `AUDIT.md`, `sph_d3_notes.md`, `blind_hints_d3.md` (level 2; only if your task allows it), the sheets N159, N160, N219 (last version), the reports `catalog/recheck/*N157*`.

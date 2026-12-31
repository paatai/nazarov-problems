Curated by Paata Ivanisvili

# Check of the formal proof of the bound of B. Cortooms for small times (30 December 2026, 16:25–16:27 PT)

**What was checked.** The theorem `smallTimeBound` in the formal project that accompanies B. Cortooms, *Almost linear heat smoothing on the Hamming cube for exponents at least two* (Hexagon preprint 2612.03357, version 2; address of the project: see the preprint, Section 8), at the commit 11a0561 of 17 December 2026.

**How.** Lean 4.37.0; the libraries at the versions fixed by the project; only the module `HeatSmoothing.SmallTime` and what it imports were built, from the source, in a folder outside this repository. Before the build the source was searched for constructs that could hide a gap (`sorry`, `axiom`, `unsafe`, `native_decide`, and others): none in the modules that are used.

**Result.** The build is complete without errors, and

    'HeatCube.smallTimeBound' depends on axioms: [propext, Classical.choice, Quot.sound]

These are the three standard axioms. The statement, as printed by the system:

    ∀ (n d : ℕ) (p t : ℝ) (f : Point n → ℝ), 1 ≤ d → 2 ≤ p → 0 < t → tail d f →
      have m := min (↑(Nat.log 2 d) + 1) (1 + max 0 (Real.log (1 / t) / Real.log 2));
      moment p (heat t f) ≤ Real.exp (-((p - 1) * ↑d * t / (65536 * p * m ^ 2))) * moment p f

**Meaning of the words** (definitions in `ExpectedHeat.lean`, read by the integrator): `Point n` = functions from n indices to the two truth values; `mean` = average over all points; `walsh S x` = product over S of −1 or 1; `coeff f S` = mean of f times `walsh S`; `tail d f` = `coeff f S` = 0 for |S| < d; `moment p f` = mean of |f|^p; `heat t f` = Σ_S e^{−t|S|} `coeff f S` `walsh S`. So for real f without Walsh terms of degree < d, all p ≥ 2 and t > 0:

‖e^{−tΔ}f‖_p ≤ exp(−(p−1)dt/(65536p²m²))·‖f‖_p,   m = min(1+⌊log₂d⌋, 1+max(0, log₂(1/t))).

The written proof of this theorem (a note of the author that is not part of the preprint) was not available to us.

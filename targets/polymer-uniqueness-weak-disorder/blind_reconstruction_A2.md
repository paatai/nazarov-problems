Curated by Paata Ivanisvili

# Blind reconstruction, level 2: continuations A2–A5 (whole L² region, every β < β_c, lattice, Poissonian forcing)

First version, 22 December 2026, Pacific time (skeleton; the complete write-up follows part by part). Read for this work: the common rules file, `blind_statements_A.md`, `blind_statements_A2.md`, `blind_statements_A3.md`, `blind_statements_A4.md`, `blind_statements_A5.md` and my own `blind_reconstruction_A.md` ("report A"). No other file of the target folder. No literature search so far for this report.

## Verdict table (preliminary)

| File | Claim | Verdict | Status |
|---|---|---|---|
| A3 | Theorem A (p* ≥ 1+2/d; > for β < β_c) | VALID (preliminary) | route complete, details being written |
| A3 | Theorem B (W1)–(W3) | VALID (preliminary) | route complete |
| A3 | Theorem C, including "(W1)–(W3) imply (0)–(vii)" | VALID (preliminary) | route complete |
| A2 | Theorem (0)–(vii), β² < β²_{L²} | VALID (preliminary) | special case of A3 |
| A4 | Theorem (0), (i)–(vi), lattice | open, expected VALID | to be done after A3 |
| A5 | Theorem (0), (i)–(vi), Poisson | open, expected VALID | to be done last |

## Route for A3

1. **p* ≥ 1+2/d.** If the endpoint measure ν has no unit ball of mass > κ, then P(sup_t Z_t(ν) ≥ B) → 0 as κ → 0 (uniform integrability + second moments on finite time). So the tail exponent of sup Z is governed by times at which a unit ball carries a fixed proportion of the mass. Restarting from such balls makes the time needed to reach the level u of order log u at an arbitrarily small loss in the exponent. Under the size-biased measure the environment seen from the spine has independent blocks, so for p < 1+2/d the spine meets within time u^{p−1+o(1)} a region that multiplies the mass by u; it contributes at least u·(u^{p−1+o(1)})^{−d/2} → ∞ to Z_∞, which contradicts uniform integrability.
2. **p* > 1+2/d for β < β_c.** Z_T(β) = T_ρZ_T(β'), ρ = β/β', and Nelson's hypercontractivity: p*(β)−1 ≥ (β'/β)²(p*(β')−1).
3. **(W1), (W2).** For 1+2/d < p ≤ 2, Burkholder's inequality and subadditivity of x ↦ x^{p/2} bound the effect of the noise in the middle of the time interval by Σ_k k^{−d(p−1)/2}, which is summable with a polynomial rate.
4. **(W3).** Reverse hypercontractivity gives a small negative moment, hence a lower bound for E ln Z; its derivative in β is −β times the mean overlap; Gaussian isoperimetry then gives all negative moments.
5. **All velocities at once.** One block of length T is bad for a given point with probability T^{−θ} only. Use n = 1/η blocks with lengths T^{(1+η)^{−i}}: a point for which at least a quarter of the blocks is bad has probability ≤ T^{−cθ/η}, an arbitrarily large power. For every point some block contracts the oscillation of Z^{y₁,t₁}_{x,s}/Z^{y₂,t₂}_{x,s} by a fixed factor; iterate over T → T^{e}→ ….

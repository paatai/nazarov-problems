Curated by Paata Ivanisvili

# AUDIT — target `natural-upper-tail-tube` (N095; natural-speed attack, constructor D, white-noise fields with kernels holomorphic in a tube, ℝ^m, m ≥ 2)

Origin: `targets/NATURAL_SPEED_BRIEF.md` (coordinator's plan, unverified). Target statement: P{N_S(R) > (ν + ε)vol(RS)} ≤ Ce^{−cR²}, natural for m = 2.

## Constructor A (bc-6b7143ec; delivered 14:15 PT)
`constructor_A.md` md5 c71ebba5300e75de06215c4a565ad891, 529 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor). Not verified yet.

**Hypotheses.** F = q∗W on ℝ^m, m ≥ 2; (H) q holomorphic in a tube with decay of order β > m; (L) ∫e^{−b|ξ|}|q̂(ξ)|^{−2}dξ < ∞ for some b. Bargmann–Fock is not covered.
**Theorems.** 1: joint tails for nodal domains in separated small cells of every dimension. 2: joint one-box tails. 3: P{N_S(R; F−ℓ) > (ν(ℓ)+ε)vol(RS)} ≤ Ce^{−cR²} at every level; natural for m = 2.
4: components of diameter ≥ δ at speed R^{min(m, 2m/(m−1))}, natural for m = 3. Corollary 5: two-sided. Proposition 6: lower bound e^{−CR^m} for the upper tail. 7: algebraic zeros of q̂ allowed.
Open: speed R^m for the full count when m ≥ 3.

**Launched 14:19 PT:** hostile audit A (bc-182dc78b), due 15:40 PT; blind A at level 1 (bc-97ee0b1c; claims P1–P8 in `blind_statements_A.md`), due 15:45 PT.

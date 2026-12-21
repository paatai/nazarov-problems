Curated by Paata Ivanisvili

# AUDIT — target `natural-upper-tail-bf` (N095; natural-speed attack, constructor A, Bargmann–Fock on ℝ^m, m ≥ 2)

Origin: `targets/NATURAL_SPEED_BRIEF.md` (coordinator's plan, unverified). Target statement: P{N_S(R) > (ν + ε)vol(RS)} ≤ Ce^{−cR²}, natural for m = 2.

## Constructor A (bc-6fff0d9f; delivered 14:20 PT)
`constructor_A.md` md5 6ee07822840c33c0065d0b92de78137b, 588 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor). Not verified yet.

**Theorems.** 1 (m = 2): joint exponential tails (OBT), hence P{N_S(R) > (ν+ε)vol(RS)} ≤ Ce^{−cR²}. 2: core estimate, C^{|𝒞|}exp(−c(Σκ_a)^{2/m}) for every finite set of unit cells, no separation needed. 3: the upper tail at speed R² for
every m ≥ 2. 4: one-box tail C exp(−cκ^{2/m} log κ). 5: every level and every spectral density between two Gaussians. 6: lower bound ¼e^{−CR^m}, so R² is exact for m = 2. 7: components of diameter ≥ δ at speed R^{2m/(m−1)}, natural
for m = 3. Corollary 8: two-sided for m = 2 (with sheet item (16)).
Open: speed R^m for the full count when m ≥ 3.
**A remark on the plan:** for m ≥ 3 the bulk parts of the earlier verified files have face terms at speed R^{m/k}, 2 ≤ k ≤ m−1, only, so the plan's sentence that every other term runs at the speed of the volume is false for m ≥ 3; the report
truncates the face counts together with the cell counts. The audit is asked whether any verified statement is affected.

**Launched 14:25 PT:** hostile audit A (bc-e5f75880), due 15:50 PT; blind A at level 1 (bc-dae673fc; claims P1–P9 in `blind_statements_A.md`), due 15:55 PT.

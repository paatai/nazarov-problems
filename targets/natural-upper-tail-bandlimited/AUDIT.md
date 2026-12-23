Curated by Paata Ivanisvili

# AUDIT — target `natural-upper-tail-bandlimited` (N095; natural-speed attack, constructor B, band-limited ensembles on 𝕋^m and 𝕊^m, m ≥ 2)

Origin: `targets/NATURAL_SPEED_BRIEF.md` (coordinator's plan, unverified). Target statement: P{N(f_T) > (ν_α vol + ε)T^m} ≤ Ce^{−cT²}, natural for m = 2.

## Constructor A (bc-99ca1e52; delivered 14:18 PT)
`constructor_A.md` md5 44227920d6ccebdb442fa9b33c5e6baa, 453 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor). Verified later, see the closing note.

**Theorems.** 1 (torus): P{N(f_T) ≥ EN(f_T) + εT^m} ≤ Ce^{−cT²} for bounded coefficient variances supported in |k| ≤ Λ_0T and bounded below on one ball of frequencies of radius δ_0T. Corollary 1: around (ν+ε)vol·T^m for cube, ball, annulus and
for profiles g(k/T). 2 (sphere): the same for variances depending on the degree, bounded below for α_1T ≤ ℓ ≤ α_2T. 3 (ℝ^m): speed R² for bounded, compactly supported spectral densities bounded below on some ball. 4: core estimate for peaks at
speed V^{2/m}; for m = 2 joint exponential tails for all families of unit cells. With sheet items (13) and (19): two-sided at the natural speed T² for m = 2.
Not claimed: speed T^m for m ≥ 3, lower bounds for the upper tail, other manifolds, V ≠ 0, nonzero levels.

**Launched 14:25 PT:** hostile audit A (bc-d88e212e), due 15:50 PT; blind A at level 1 (bc-9548e850; claims P1–P7 in `blind_statements_A.md`), due 15:55 PT.

## Verdicts and closing note (15:36 PT)
- **Hostile audit A** (`audit_hostile_A.md`, md5 ea94cbfcafd12fd7ec717eb7a19412ac): PASS; sheet text `code_audit_A/n095_text.tex` (md5 e984b8a553c90dba54fc4180e4c9c20b).
- **Blind reconstruction A** (`blind_reconstruction_A.md`, md5 2d64d94a19b9e62d3f8d5be4d2e620a9): P1–P7 VALID. The two-sided statement is restricted to the ensembles covered on both sides: cube, ball and annulus on the torus, bands 0 ≤ α < 1 on the round sphere, V = 0. The sheet states it in this form.

**STATUS: VERIFIED** (hostile audit and level-1 blind reconstruction). Recorded as item (28) of the N095 sheet.

## Levels and joint tails (L1–L3): coordinator's verdict (2026-12-21 17:50 PT): VERIFIED

Statements: for the trigonometric and band-limited ensembles on T^m and S^m (general coefficients) the upper tail at speed T² and the lower tail at speed T^m at every level; joint tails at every level for sets with bounded overlap, also for Kostlan's ensemble.

- Source: `paper/nodal-upper-tail-ensembles`, Theorems 1.1, 1.2, 1.4 (items N2, N9, N11 of its STATUS.md, which were new in the paper). Both paper audits went through these proofs and found them valid.
- Blind reconstruction L, level 1 (`blind_reconstruction_L.md`, md5 007adc6c628fa9c3371a937703694316 at the time of the verdict): L1, L2, L3 VALID with complete proofs.
- Recorded on the sheet N095, items (27), (28). Not recorded (one check only): Proposition M of the reconstruction (limit constant ν(ℓ) of the means at levels ℓ ≠ 0 for the flat ensembles).

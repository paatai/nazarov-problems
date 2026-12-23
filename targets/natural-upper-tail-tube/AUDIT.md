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

## Hostile audit A (bc-182dc78b; final 14:59 PT): VALID WITH FIXES
`audit_hostile_A.md` md5 fee8e041be851ed762dd63811d923918. No gap and no false step. Theorems 1, 2, 3, 7, Corollary 5 and Proposition 6 VALID; Theorem 4 VALID with one missing half-sentence (F1: the almost sure regularity is needed on the
grid h₁ℤ^m, not only on h₀ℤ^m). F2–F4: credit and wording (McAuley's arm-decay hypothesis for m ≥ 3; Basu–Dembo–Feldheim–Zeitouni for m = 1 and for the determinant route; Blaschke products of a strip, Cauchy's determinant;
Tonelli-Cueto–Tsigaridas for the zeros of random polynomial systems in a cube). Added and proved in §6: S1 (lower bound e^(−CR^m) whenever q̂ ≠ 0 a.e.), S2 (the same for components of diameter ≥ δ), S3 (Lemma U for m = 2).

## Blind reconstruction A, level 1 (bc-97ee0b1c; final 14:51 PT, addendum 14:56 PT): P1–P8 VALID, S2 and S3 VALID
`blind_reconstruction_A.md` md5 f22517c806ea8a649df296014caa4100. Own complete proofs of all claims by a partly different route: tanh factors with the exponent 2(m+1) as claimed; the peaks are chosen by a weighted random selection; the tiles by finite-range
truncation and Hoeffding's inequality instead of Gaussian isoperimetry. Remark 8.1 proves S1 for every m ≥ 2. The addendum proves S2 (every m ≥ 2, every δ > 0) and S3 from the statements only. Corrections to the statements: the earlier upper tail for this
class is in sheet items (9) and (12) only; P2 and P5 hold with outer probability; the density exponent for P7 is (deg Q + 2)(m + 1).

## STATUS: **VERIFIED** (hostile audit and blind reconstruction both passed), 15:03 PT
Recorded as item (25) of the N095 sheet, with S1–S3. For m = 2 part (a) of the problem holds for this class, at every level. Open for this class: speed R^m when m ≥ 3. The citation of Tonelli-Cueto–Tsigaridas (Theorem 1.1) was checked in the PDF by the coordinator.

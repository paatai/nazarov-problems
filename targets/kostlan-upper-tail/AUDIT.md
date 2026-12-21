# AUDIT — kostlan-upper-tail (N095(b), the upper tail for Kostlan's ensemble on 𝕊^m)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 03:36 PT)
`constructor_A.md` (md5 16cc21d1…, 681 lines, final save 03:36 PT) and `code_A/`, by bc-af724f07 (seventh pass, rank 2).
STATUS: PARTIAL.

**Claims** (ν = ν_BF, V_n = vol(𝕊^m) n^{m/2}, N^{≥δ} = components of geodesic diameter ≥ δ/√n):
- Theorem A₊ (m = 2): P{N(f_n) > (ν+ε)4πn} ≤ Ce^{−c√n}; with sheet item (8), two-sided concentration at speed √n.
- Theorem B′_K (m = 2, full speed): P{N^{≥δ}(f_n) > (ν+ε)4πn} ≤ Ce^{−cn}.
- Theorem C (every m ≥ 2): P{N(f_n) > (ν+ε)V_n} ≤ Ce^{−c√n} (written as changes to the m = 2 proof).
- Theorem B″ (m ≥ 3, reduced speed): P{N^{≥δ}(f_n) > (ν+ε)V_n} ≤ C exp(−c n^{m/(2(m−1))}) (written as changes).
- Conditional, not claimed: large components at full speed n^{m/2} for m ≥ 3, on Lemma U_K^{(k)} (exponential joint tails of
  component counts of the k-dimensional Kostlan ensemble in separated O(n^{−1/2})-boxes); for m = 3 this is the same lemma that
  would give speed n for all components when m = 2, the Kostlan analogue of the open Lemma U.

**Route:** the mechanism of the verified Bargmann–Fock Theorems B and B′ (`targets/nodal-concentration-bf/constructor_B.md`),
with the cells, charts and finite-range cut-off of the verified Kostlan lower tail (`targets/kostlan-lower-tail/`). New
Kostlan-specific inputs replace stationarity: Lemma K (complexified kernel in centred gnomonic charts, uniform in n), Lemma N
(uniform complex suprema, joint densities), Propositions E_K, J_K, J_K^mix and Lemma 9.7; the means come from the global NS16
mean plus a frame bound. For m ≥ 3: Lemma T_k (Jordan–Brouwer plus refined Bézout), a face recursion and Lemma H_a.

**Novelty:** new as far as the constructor can tell (about ten searches); the rarefaction results of Gayet–Welschinger,
Diatta–Lerario and Ancona concern counts of the order of the maximal count, and Aguirre–Nguyen–Wang treat m = 1.

**Numerics (evidence only):** Lemma K's ratio ≤ 0.319 over 2·10⁵ trials; (N3) with a factor ≥ 8 to spare; the covariance formula
matches the coefficient law to 3·10⁻¹⁴; mean number of arc zeros 0.3177 against the exact 1/π.

**Checks launched (2026-12-21 about 03:41 PT):**
- hostile audit A (bc-d9ad4f6d), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-7c0f4b39), level 1, from `blind_statements_A.md` (claims U1–U5), writing
  `blind_reconstruction_A.md` and `code_blind_A/`.

# AUDIT — target `rm-upper-tail` (problem N095(a): the upper tail in dimensions m ≥ 3)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 05:57 PT)
`constructor_A.md` (md5 57cfd6d7…, 490 lines) and `code_A/face_counts.py` (face combinatorics for m ≤ 5, with output), by
bc-5f99e869. STATUS: PROVED. The proofs run the verified planar upper tails in ℝ^m: Bargmann–Fock (`targets/nodal-concentration-bf/
constructor_B.md`, Theorems B, B′) and the analytic class (`targets/analytic-upper-tail/`, Theorems AU, AL). They use the face
recursion of the verified Kostlan upper tail (`targets/kostlan-upper-tail/` §12) and the ℝ^m toolkit of the Kostlan lower tail
(`targets/kostlan-lower-tail/` §9).

**Setting:** F = q*W on ℝ^m, m ≥ 3 (m = 2 reduces to verified results). The class 𝒜_m: q is real, q ≢ 0, and holomorphic in
the tube T_τ = {|Im z| < τ}, with |q(x + iy)| ≤ A(1 + |x|)^{−β} there and β > m. Bargmann–Fock belongs to 𝒜_m for every τ and β,
and so does (1 + |x|²)^{−γ}, γ > m/2, whose covariance decays only polynomially. ν > 0 is the Nazarov–Sodin constant, and S is
a bounded open convex set containing 0.

**Claims (all tagged [proved] unless noted):**
- **Theorem U:** P{N_S(R;F) > (ν + ε)vol(RS)} ≤ Ce^{−cR}, for every q ∈ 𝒜_m. The speed R comes from the m-dimensional cells:
  tails e^{−cκ^{1/m}} (Bézout (d − 1)^m), summed over ≍ R^m tiles.
- **Theorem L:** for components of diameter ≥ δ, P{N^{≥δ}_S(R;F) > (ν + ε)vol(RS)} ≤ Ce^{−cR^{m/(m−1)}}. The speed is lost on the
  facets: large components are detected by a codimension-one skeleton, whose faces carry Bézout bounds (d − 1)^{m−1}.
- **Proposition 4.3 (the key new step):** for 2 ≤ k ≤ m, the counts of components on separated k-faces of a fine cubical
  complex have joint tails ∏ Ce^{−cκ^{1/k}}. The proof uses the degree-d Taylor polynomial of the restriction, Cauchy estimates
  for the complexified field on polydiscs inside the tube, and Lemma T_k (the inputs are listed in Remark 4.6).
- Supporting results: Lemmas 2.1–2.10 (field inputs in ℝ^m; Lemma 2.8: 0 is a regular value on every rational coordinate
  plane), Lemmas 3.1–3.2 (face recursion; C_m = (m−1)!(m−1)2^{m−2}), Proposition 4.1 (zeros on segments), Corollaries 4.4–4.5.
  β₀(m) = m suffices (Remark 2.11); necessity is not claimed.
- **Corollary 2S(a):** two-sided concentration at speed R for Bargmann–Fock, and for every q ∈ 𝒜_m with |K(x)| ≤ Ce^{−b|x|^α},
  α ≥ m/(m − 1). The lower half is Beliaev–Muirhead–Rivera's Corollary 1.6 (arXiv:1811.08169), with hypotheses checked
  (two-point nondegeneracy: Lemma 7.1).
- **Conditional:**
  - Corollary 2S(b) (every q ∈ 𝒜_m) assumes a lower tail at speed ≥ R.
  - Speed R^m for Theorem U (resp. L) assumes (OBT_k), joint exponential tails of k-face counts, for 2 ≤ k ≤ m (resp. m − 1).
  - (MEP_k) ⇒ (OBT_k) is [proved] (Proposition 7.3).

**Literature, by the constructor:** new as far as we can tell. McAuley (arXiv:2601.04002) gives variance asymptotics, so only
O(R^{−m}) tails by Chebyshev. His super-polynomial bounds need an arm-decay hypothesis, which fails at level 0 in d ≥ 3 because
the critical level is positive there (Duminil-Copin–Rivera–Rodriguez–Vanneuville, arXiv:2108.08008). Beliaev–Muirhead–Rivera
give lower tails only. Proposed sheet item: `constructor_A.md` §9. Its number must not clash with the `rm-lower-tail` proposal,
which also uses (11).

**Next:** a hostile audit (`audit_hostile_A.md`) and a blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims V1–V5).

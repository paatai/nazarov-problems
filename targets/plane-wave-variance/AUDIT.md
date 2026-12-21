# AUDIT — target `plane-wave-variance` (problem N225, Q2 for the random plane wave)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-20 23:33 PT)
`constructor_A.md` (md5 3c7a8e4f…, 573 lines) and `code_A/` (check_constants.py; all 36 numerical checks OK).

**Setting:** the random plane wave F on ℝ², with E F(x)F(y) = J_0(|x − y|). N(R) is the number of components of Z(F)
contained in the open disc D(R), and m_R is a median of N(R).

**Claims:**
- **Theorem C′:** for every integer m ≥ 3, P(|N(R) − m_R| > εR²) ≤ C′_m exp(−c_m ε^{3+6/m} R / log⁵(e/ε)), so
  c(ε) = c_γ ε^{3+γ} at rate R. The best published exponent is Priya's ε^{16} (AIHP 62 (2026), Theorem 1.6).
- **Corollary V:** Var N(R) ≤ C_γ R^{10/3+γ} for every γ > 0. This improves R^{7/2} (Beliaev–McAuley–Muirhead, AIHP 61 (2025),
  Corollary 2) at the nodal level.
- **Method:** a transplant of the verified N087 Theorem C (`targets/nodal-concentration/`) from S² to discs D(R). The planar
  replacements are:
  - Gaussian isoperimetry on the Fourier–Bessel coefficient space, whose Cameron–Martin space is ℓ²;
  - the Agmon–Hörmander bound ∫_{D(x,ρ)} h² ≤ 7ρ‖h‖²_CM;
  - Lemma G: zeros on the unit grid lines in D(R) are ≤ CR², off an event of probability e^{−R}. This uses Jensen's formula
    and the exponential-type bound through the harmonic lift u(x)e^{x_3};
  - Lemma B: the boundary layer of D(R) holds ≤ CR^{3/2} components;
  - planar versions of N087's Lemmas 2, 3, 4, 7–10 and Propositions 5 and 11.
- **Caveats, by the constructor:**
  - Without the multiplicity lemma the method gives only ε⁹, i.e. R^{34/9}.
  - Beating R^{7/2} needs the small-ball exponent m ≥ 7.
  - The constants are not effective as γ → 0.
  - Exponent 3 is the limit of the method [heuristic].

**Literature, by the constructor:**
- Priya's concentration integrates only to R^{4−1/8}.
- No improvement of R^{7/2} for the random plane wave was found:
  - McAuley 2026;
  - the works citing BMM25 and Priya;
  - arXiv and web searches.
- An unrefereed AI-assisted working paper treats the mean density only, so it is not a solution claim for Q2.

**Sheet:** no change until verification. The proposed edits are in §11.3 of the report.

**Next:** a hostile audit (`audit_hostile_A.md`) and a blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims W1–W6).

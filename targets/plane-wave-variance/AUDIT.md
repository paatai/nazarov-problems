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

## Hostile audit A (2026-12-21 00:25 PT)
`audit_hostile_A.md` (md5 c5a13f94…, 316 lines) and `code_audit_A/` (check_framework, check_arith, mc_nodal; all ALL OK),
by bc-5bbd016f. The auditor re-derived every step and did not read the blind.

**Verdicts:**
- **Theorem C′: VALID WITH FIXES (M1 only).** M1 is a measurability wording fix with two parts:
  - (i) State that E_sing is Borel, as the preimage of a closed set under the Borel map ζ ↦ u_ζ|_{D̄(n)}.
  - (ii) In the F_+ branch, replace "{N(R) > m_R}" by the Borel set U_+ := {ζ ∈ Ω_0∖E_sing : N(R; u_ζ) > m_R} ∪ E_sing,
    of probability ≤ ½.

  No mathematical step fails. The exponent ε^{3+6/m}/log⁵(e/ε) at rate R stands for every m ≥ 3, so c(ε) = c_γ ε^{3+γ} for
  every γ > 0. As γ → 0, c_γ → 0 super-exponentially, so the constants are not effective.
- **Corollary V: VALID** (given C′). Var N(R) ≤ C_γ R^{10/3+γ} for every γ > 0 and all R ≥ 1, for discs and for boxes (the
  box transfer was checked).
  - This improves BMM25's R^{7/2} at the nodal level for every γ < 1/6, i.e. m ≥ 7.
  - BMM25 remains the best bound at levels ℓ ≠ 0.
- **Literature:** the constructor's readings of Priya (ε^{16} at rate R; R^{4−1/8} after integration) and of BMM25
  (R^{(3d+1)/2}) were confirmed in the arXiv sources. No bound below R^{7/2} and no exponent better than ε^{16} was found.
- **Novelty:** new as far as we can tell. The method is a credited transplant of the verified N087 argument into Priya's
  planar Gaussian framework. The planar ingredients (Lemma G, Lemma B, the Agmon–Hörmander bound) are elementary.

**Status:** passes, with M1 to be applied in the recorded statement. The verdict waits for blind A.

## Blind reconstruction A (2026-12-21 00:50 PT)
`blind_reconstruction_A.md` (md5 873d6e81…, 692 lines) and `code_blind_A/` (constants, rpw_sim), by bc-0443e231, from the
brief `blind_statements_A.md` (claims W1–W6). Its reading stayed within the brief: the sheet, the verified N087 material and
the literature.

**Verdicts:** all VALID, each with its own complete proof.
- W1 (concentration exp(−c_γ ε^{3+γ}R), all R ≥ 1, ε ∈ (0,1), any median): Theorem 5.3.
- W2 (Var N(R) ≤ C_γ R^{10/3+γ}): Corollary 5.4.
- W3 (grid zeros ≤ 36R² off an e^{−R} event): Proposition 2.4.
- W4 (boundary layer ≤ CR^{3/2}): Proposition 2.6.
- W5(a): Proposition 2.7, with one event covering every P.
- W5(b) (multiplicity): Proposition 3.6.
- W6 (exceptional set): Proposition 4.1, for all R ≥ 1.

**Answers to the brief's questions:**
- Gaussian isoperimetry on the infinite product space is derived from the finite-dimensional inequality, with the
  Cameron–Martin space identified.
- N(R) is measurable (Lemma 1.9), and all exceptional sets are measurable. This independently covers hostile fix M1.
- The missing nodal-length bound is replaced by the grid-zero count W3.
- The multiplicity bound W5(b) is what beats R^{7/2}. With W5(a) only, the tail is exp(−cε⁹R/log²(e/ε)), i.e.
  R^{34/9}(log R)^{4/9}.
- No exponent better than ε^{16}, and no variance bound below R^{7/2}, is in print (search not exhaustive).

**Weak points, by its own account:**
- The flow-box lemma and N087 Lemmas 7.1–7.2 were re-checked but not rewritten.
- Faber–Krahn and the Jordan-curve topology are standard but only sketched.
- The constants are non-effective.

**Numerics** (evidence only):
- grid zeros per R² ≈ 1.39–1.42 (Rice predicts √2);
- N(R)/R² rises from 0.006 to 0.012 for R = 10–80;
- the boundary layer averages ≈ 1–1.5 at R = 80.

## Coordinator verdict (2026-12-21 00:50 PT): VERIFIED — N225 red → half
Both checks pass. The hostile audit A passed Theorem C′ (fix M1, measurability wording) and Corollary V, and blind A proved
W1–W6 independently.

**Recorded on the N225 sheet (Q2, random plane wave, nodal level):**
- for every γ > 0, P(|N(R) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ}R), for all R ≥ 1 and ε ∈ (0,1);
- hence Var N(R) ≤ C_γ R^{10/3+γ}.

This improves ε^{16} (Priya, AIHP 62 (2026), Theorem 1.6) and R^{7/2} (BMM25, Corollary 2) at the nodal level.

**Credit:**
- Nazarov–Sodin 2009 (the architecture);
- Priya (the planar Gaussian framework);
- this project's verified N087 (local stability, Hessian truncation, the multiplicity lemma) and N096 (the tail integration);
- BMM25 (the benchmark).

**Open:**
- the order of Var N(R) (conjecturally ≍ R³ or R²);
- levels ℓ ≠ 0, where BMM25 remains the best bound;
- Q5.

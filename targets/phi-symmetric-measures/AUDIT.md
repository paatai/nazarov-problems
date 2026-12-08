# AUDIT — phi-symmetric-measures (P110-Q4 / N059)

## Claims under audit (constructor A, finished 2026-12-08 05:04 PT; `constructor_A.md`)
- Theorem 1: for every φ ∈ 𝔉 (in particular every admissible φ and χ_{[0,1)}) the φ-symmetric measures on ℝ are exactly cδ_p, c·m_1 and Σ w_nδ_{p+nh}
  with w_{n+2} = w_n > 0 (no growth hypothesis): Q(1, φ) TRUE; weakenings §1.6 (exceptional sets; complete small-scale classification; large scales open).
- Proposition H: the honeycomb and the triangular lattice with unequal weights on the three cosets of an index-3 sublattice are φ-symmetric for every φ
  (threefold rotational symmetry about every support point) but not in 𝒥_2: the JNT expectation Q(d, φ) is FALSE for every d ≥ 2 and every admissible φ;
  products with ℤ^{d−2} and (non-discrete) with ℋ^{d−2} for d ≥ 3. (Coordinator's check of the honeycomb: 2y − x for x, y in different sublattices lies in the
  missing coset; the weighted triangular lattice would need equal coset weights.)
- Lemma T / Corollaries T.1–T.2 (for discrete measures φ-symmetry = Mattila symmetry, independent of φ); Lemma 1.5 (open pieces carry c·m_d); Lemma 2.2
  (bounded support ⇒ point mass); Proposition D (growth exponent s < 2 ⇒ 𝒥_d; sharp by the honeycomb); Corollary D′; Lemma 2.5; Lemmas 2.6–2.7.
- Theorem P: planar φ-symmetric measures with Gaussian growth are Mattila-symmetric; Corollary P (non-atomic planar ⇒ 𝒥_2) [conditional on Mattila 1995].

## Launched (2026-12-08 05:07 PT)
- Hostile audit (all claims + literature, incl. whether honeycomb-type symmetric measures are known): bc-943fcc10… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (A1 = Theorem 1 + 𝒥_1, A2 = Lemma T + Cor. T.2, A3 = Proposition H + higher dimensions, A4 = Lemma 2.2): bc-b222d590… →
  `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (B1 = Lemma 1.5, B2 = Lemmas 2.6–2.7, B3 = Proposition D, B4 = Theorem P): bc-6049c6e9… → `blind_reconstruction_B.md`.

# AUDIT — whitenoise-variance-lower (N225, Q2: volume-order variance of component counts for white-noise fields without a sign condition)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 04:22 PT)
`constructor_A.md` (md5 851696da…, 634 lines, final 04:22 PT) and `code_A/`, by bc-a860b72b (seventh pass, rank 3).
STATUS: PROVED (constructor's claim); Corollary B is conditional only on BMM25 Theorem 3 as published.

**Claims** (F = q*W on ℝ^d, d ≥ 2, W white noise; q ∈ C³, q ≢ 0, |∂^α q(x)| ≤ A(1 + |x|)^{−β} for |α| ≤ 3, some β > d; no
condition on ∫q):
- Theorem A: for every level ℓ and both counts (components of {F = ℓ}, resp. {F ≥ ℓ}, contained in the open cube (−R, R)^d, the
  convention of BMM24/BMM25), Var N(R) ≥ cR^d for R ≥ R₀. Constants are ineffective; only first moments (Kac–Rice) are used.
- Corollary B: with the decay bound for |α| ≤ 4, σ²_⋆(ℓ) > 0 in BMM25 Theorem 3 for every ℓ and both counts, so Question 1 of BMM25
  has a positive answer for this class, whatever the sign of ∫q.
- Side claim: for ∫q > 0 the threshold of the positivity proof of BMM24 (Theorem 1.3) is lowered from β > 5d/2 to β > d.
- Not claimed: balls (§12, conditional on ball versions of BMM25 Lemmas 2 and 12), long-range fields (K ∉ L¹, e.g. the random
  plane wave), the order of the variance when β ≤ d.

**Route:** BMM24's scheme (a first-order Hoeffding projection over independent local pieces of the white noise, and a large local
perturbation that destroys the components in a box), in the form of the verified N094 lower bound (`targets/kostlan-variance-lower/`).
New ingredients claimed:
- a plane-wave bump φ_j = a_L 1_{Q_j} cos(ω·(y − c_j)) with q̂(ω) ≠ 0, which exists for every q ≢ 0 and replaces the level shift
  that needs ∫q ≠ 0;
- a tangency count in place of the critical-point count: every compact level or excursion component has a level-ℓ point whose
  normal is parallel to a fixed v ⊥ ω (Lemmas 5.1, 5.2), and such points are exponentially rare in M for the bumped field;
- a box accounting inequality with a multi-point jump lemma (Lemma 5.4, Proposition 5.5), assembled from BMM25 Lemmas 2 and 12,
  with strong non-degeneracy at the vertices (BMM25's proof of Lemma 2 at boundary points needs ∇g ≠ 0);
- the gain from the Gaussian support theorem instead of NS16, which covers every level and excursion sets;
- a two-layer far field whose cost is o(L^d) for every β > d.

**Novelty (constructor):** new as far as its searches show; BMM22 needs ∫K > 0, BMM24 needs ∫q > 0, Hirsch–Lachièze-Rey need
∫q ≠ 0, and McAuley 2026 defers to them. The scheme is credited to BMM24, with McAuley–Muirhead 2025 (Proposition 5.1, the
Gaussian free field on ℤ^d) as its discrete prototype.

**Numerics (evidence only):** d = 2, q = Δe^{−|x|²/2} (∫q = 0): Var/area stays bounded away from 0 for R from 5 to 60, and a
plane-wave bump on a box of side 32 lowers the mean count by much more than 1.

**Checks launched (2026-12-21 about 04:24 PT):**
- hostile audit A (bc-f66ed789), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-2d359117), level 1, from `blind_statements_A.md` (claims P1–P3), writing
  `blind_reconstruction_A.md` and `code_blind_A/`.

# AUDIT — kostlan-variance-lower (N094, lower bound for Kostlan's ensemble on 𝕊^m)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 03:26 PT)
`constructor_A.md` (md5 9687cdbf…, 737 lines, final save 03:26 PT) and `code_A/`, by bc-3bdd1a35 (seventh pass, rank 1).
STATUS: PROVED.

**Claims** (m ≥ 2):
- Theorem 1: Var N(f_n) ≥ c_m n^{m/2} for n ≥ n_0(m); with the verified upper bound (sheet item (1)), Var N(f_n) ≍ n^{m/2}, and the
  same for nodal domains (= N + 1, Alexander duality).
- Theorem 2 (big-bump lemma): with a = 1/2 and Cov φ = I − a²|K_c⟩⟨K_c|, Ψ(t) = E N(φ + atK_c) ≤ E N(f_n) − 1 for t ∈ [t_1, t_1 + 1],
  n ≥ n_0(m), uniformly in the centre c.
- Theorem 3 (deterministic accounting inequality on closed manifolds, with or without a free involution) and Proposition 4 (a
  stand-alone first-moment big-bump criterion).
- §10 (not claimed): m = 1 sanity check, Bargmann–Fock box version (sketch; known from BMM24), failure for spherical harmonics.

**Route:**
- (i) Gershgorin decomposition: J ≍ n^{m/2} separated projective centres, Gram norm ≤ 2, f_n =_d g + ½ Σ_j ξ_j K_{c_j}.
- (ii) Hoeffding projection: Var N ≥ Σ_j Var Ψ(ξ_j), and Ψ ≤ E N − 1 on [t_1, t_1 + 1] gives Var Ψ(ξ) ≥ P(ξ ∈ [t_1, t_1 + 1]).
- (iii) Big-bump lemma: cut the bump off outside two antipodal caps of chart radius R' + 1 (R'² ≈ 2 log t), switch it back on along
  a path; three Kac–Rice terms of order R'^{m−1} (far-field discriminant crossings, critical points in the caps, boundary terms)
  against the gain ν ω_m R'^m (NS16 Theorem 1 and the verified Bargmann–Fock coupling of `targets/kostlan-lower-tail/`). The
  jump lemma is transplanted from the verified `targets/kostlan-variance/` (Lemma 3.5′).

**Novelty:** new as far as the constructor can tell; the core heuristic (a large local perturbation kills volume-many
components) is credited to BMM24's positivity proof, which needs ∫q > 0, stabilisation and third moments.

**Numerics (𝕊², n ≤ 1600; evidence only):** E[N | f_n(c) = y] − E N is negative and grows like log y (−10.0 ± 0.4 at cap radius
12, n = 900); the gain term rises towards the bulk count (ratio 0.42 → 0.80 as the cap radius goes 3 → 16).

**Checks launched (2026-12-21 03:34 PT):**
- hostile audit A (bc-bcece81a), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-e62fdc82), level 1, from `blind_statements_A.md` (claims L1–L3), writing
  `blind_reconstruction_A.md` and `code_blind_A/`.

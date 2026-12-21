Curated by Paata Ivanisvili

# Audit record — target `longrange-lower-tail` (N095: the speed of the lower tail for long-range white-noise fields)

## Constructor A (bc-7fb583b9; tenth pass, rank 4; final 2026-12-21 08:52 PT)
`constructor_A.md` (md5 2069a995…, 843 lines); code in `code_A/` (`tilesum.py` and its output). STATUS: PROVED.

**Setting:** F = q*W on ℝ^m, m ≥ 1, with q ∈ C³, q ≢ 0 and |∂^α q| ≤ A(1 + |x|)^{−β} for |α| ≤ 3, m/2 < β ≤ m (hypothesis (H_β)): the
kernel and the covariance need not be integrable. Ψ_β(R) = R^{2β−m} for β < m and R^m/log²R for β = m. Item (11) covers β > m (speed
R^m); its Proposition D gives P{N = 0} ≥ ¼ exp(−C R^{2β−m} log R) for q_β = (1 + |x|²)^{−β/2}.

**Claims:**
- Theorem 1: P{N_S(R; F − ℓ) < κ vol(RS)} ≤ ½ exp(−c Ψ_β(R)) for every level ℓ, every κ < ν(ℓ) and every bounded open convex S ∋ 0,
  with 0 < ν(ℓ) < ∞ (for m ≥ 2 via Theorem C(a) of the verified `targets/rm-lower-tail/`, whose proof uses no decay).
  - Route: Gaussian isoperimetry on finitely many white-noise coordinates (n → ∞ at fixed R, so no Cameron–Martin space of a
    restriction is needed) and witness counts on tiles.
  - The decay of q enters in one place only, the tile-sum bound (Lemma 5.2), which is sharp.
- Theorem 2: the same for the components of {F ≥ ℓ} and {F ≤ ℓ}.
- Theorem 3: if moreover q ≥ a(1 + |x|)^{−β}, then P{N_S(R; F − ℓ) < κ vol(RS)} ≥ ¼ exp(−C Ψ_β(R)) at every level and every κ > 0
  (a one-dimensional Cameron–Martin inequality, a Kac–Rice inequality for non-degenerate zeros, Sard for the Gauss map).
- Corollary 4: the speed is exactly Ψ_β(R), with no logarithmic gap, for such q.
- Theorem 5: the same for spectral densities p ≍ |λ|^{2β−2m} near 0.
- Proposition 10.2: persistence at every level costs at most Ψ_β(R) log R; the cost of the event {N = 0} stays open between Ψ_β(R)
  and Ψ_β(R) log R.
- Side remark R10.1 (conditional on rm-A Remark 8.5(a)): the BMW nodal lower concentration property for every such q, m ≥ 2.

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL (no lower-tail bound at any speed for fields with non-integrable covariance).
- The constructor uses the ideas of `targets/ns09-lower-tail/` (under audit) but re-proves every step it uses.
- The proposed sheet text is §13 ("item (N)"). The constructor's attack list is §12.

**Launched 08:59 PT:**
- hostile audit A: bc-05f985ee;
- blind reconstruction A (level 1, brief `blind_statements_A.md`, claims Q1–Q8): bc-42464854.

## Hostile audit A (bc-05f985ee; final 2026-12-21 09:39 PT)
`audit_hostile_A.md` (md5 bd96b5ee…, 495 lines) and `code_audit_A/`. `constructor_A.md` unchanged during the audit (md5 2069a995…).

**Verdict: VALID WITH FIXES.** Theorems 1, 2, 3, 5, Corollary 4 and Proposition 10.2 are proved; no gap in the isoperimetric transfer,
the tile-sum lemma, the witness lemmas, the Kac–Rice/Sard argument or the shift. Imports from `rm-lower-tail` use no decay or
integrability (checked one by one, §4); nothing is taken from `ns09-lower-tail` without proof.
- F1 (literature): "no lower-tail bound at any speed for non-integrable covariance" is false as stated. Pri26 Theorems 1.6 and 1.8
  (planar monochromatic waves, covariance J_0, speed R, sharp) and BDFZ20 Proposition 1.3 (m = 1, bounded continuous spectral density,
  which includes non-integrable oscillating covariances). Novelty holds for a spectral singularity at the origin (positive covariance
  ≍ |x|^{−α}, 0 < α < m), the class of the theorems.
- F2: positivity of ν⁺(ℓ) for m = 1 needs its own three-line argument (rm-A is stated for m ≥ 2).
- F3: item (11) is stated for m ≥ 2 only; m = 1 comparisons go through Remark 6.2 or FFM26 Theorem 5.
- F4: FFM26's persistence asymptotics are proved at level 0 on balls; ℓ ≥ 0 and convex S follow by monotonicity.
- F5: credit wording (cubes of a fixed side; "no decorrelation, mixing or independence estimate is used"; the scheme is NS09's
  lower-deviation step, as in (13) and (15)).
- Optional R1–R9, including R6/R10.1: the BMW sentence stays off the sheet (rm-A Remark 8.5(a) was not recorded); R9: the speed is the
  capacity order of RS.
- Numerics (evidence only): constructor's code rerun identical; own checks of the tile-sum bound (both directions, log² at β = m), the
  capacity of the shift, and the F1 example.
- Sheet text: §7.

**Open:** blind A (bc-42464854).

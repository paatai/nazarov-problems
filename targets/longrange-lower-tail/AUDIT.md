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

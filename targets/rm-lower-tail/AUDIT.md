# AUDIT — target `rm-lower-tail` (problem N095(a): the lower tail in every dimension m ≥ 2 and at every level)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 05:43 PT)
`constructor_A.md` (md5 50d3a4f9…, 739 lines) and `code_A/check_elementary.py` (sanity checks of elementary inequalities, all
pass), by bc-b8c20a3b. STATUS: PROVED. The proof is the verified planar proof of N095 item (1)
(`paper/nodal-concentration-bf/`), run in ℝ^m with the dimension-free toolkit of the verified Kostlan lower tail
(`targets/kostlan-lower-tail/constructor_A.md` §9).

**Setting:** F = q*W with W white noise on ℝ^m, m ≥ 2. The hypotheses are:
- (W1_m): q ∈ C³ and ∂^αq ∈ L² for |α| ≤ 3;
- (W2_m): |q(x)| ≤ A(1 + |x|)^{−β} with β > m;
- (W3): q ≢ 0.

S is a bounded open convex set containing 0, and N_S(R; F − ℓ) is the number of components of {F = ℓ} contained in RS.
ν(ℓ) := lim_t t^{−m} E N(F − ℓ; open cube of side t).

**Claims (all tagged [proved]):**
- **Theorem A:** P{N_S(R;F) < (ν − ε)vol(RS)} ≤ 2e^{−c vol(RS)} for R ≥ R_0, in every m ≥ 2. The decay hypothesis is used only in
  the variance row sum (Lemma 5.1); no extra smoothness is needed in higher dimensions.
- **Theorem B (Bargmann–Fock on ℝ^m, every level):** P{N_S(R;F − ℓ) = 0} ≥ p_0^{(1+√m/(r_SR))^m vol(RS)}, with
  p_0 = P{min_{[0,1]^m}F > 0} > 0 (positive association: Pitt, Esary–Proschan–Walkup). So the speed R^m is optimal.
- **Theorem C (every level ℓ):**
  - (a) ν(ℓ) exists, equals sup_t t^{−m}E N(F − ℓ; cube of side t) by superadditivity, and 0 < ν(ℓ) ≤ C(q) uniformly in ℓ
    (NS16 Lemma 11 with a scaling; NS16 Lemmas 8, 10 and §5.8 at level ℓ);
  - (b) the lower tail at speed R^m at level ℓ;
  - (c) a.s. liminf N_S/vol(RS) ≥ ν(ℓ), and the L¹ law of large numbers in cubes;
  - (d) if q ∈ C⁵ with five L² derivatives: ν(ℓ) is McAuley's constant (arXiv:2601.04002, Theorem 2.2; hypotheses checked),
    with convergence a.s. and in L².
- **Proposition D (β > m is sharp):** for q_β = (1 + |x|²)^{−β/2} with m/2 < β ≤ m, P{N_S(R;F) = 0} ≥ ¼exp(−CR^{2β−m}log R)
  (β < m) and ≥ ¼exp(−CR^m/log R) (β = m). So Theorem A fails for these kernels, and β > 2 in sheet item (1) cannot be relaxed
  to β ≥ 2.
- **Remark 8.5(a) [proved]:** the "nodal lower concentration property" of Beliaev–Muirhead–Wigman (arXiv:1901.09000),
  with an exponential bound. Remark 8.5(b) is conditional on BMW19, Theorem 1.5(b).
- **Planner's note:** for ℓ = 0 it is confirmed with the correction β > 2 → β > m. For ℓ ≠ 0 it is confirmed in outcome but
  not as a corollary: ν(ℓ), its positivity and finiteness, and Bulinskaya's lemma at level ℓ are extra inputs, all proved.

**Literature, by the constructor:** new as far as we can tell for m ≥ 3, and for ℓ ≠ 0 in every m ≥ 2. The previous best
lower tails for these fields are Beliaev–Muirhead–Rivera's (arXiv:1811.08169, Corollary 1.6): speed R^{2m/(m+2)} for
Bargmann–Fock, polynomial for power-law covariances. McAuley's super-polynomial bounds need covariance decay faster than every
power and, for level sets in m ≥ 3, an arm-decay hypothesis unavailable at ℓ = 0. Proposed sheet item (11): `constructor_A.md` §13.

**Next:** a hostile audit (`audit_hostile_A.md`) and a blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims T1–T7).

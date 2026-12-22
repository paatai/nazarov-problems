# AUDIT — conditional-gauge-proof (N174)

## First pass (constructor A; `constructor_A.md`)
Claims: Lemma R and Corollary 2.2 (renewal identity; small means harmless once the conditional gauge is bounded); Theorem K′ (conditional Kato
smallness M < 1 ⇒ (S) with C = (1−M)^{-1}; on ℝ^n θ < 2^{2−n} suffices); §2.4 (qualitative (S) from the conditional gauge theorem); Theorem 3.1 and
Corollary 3.2 (Kelvin: on ℝ^n (S) ⇔ FNV's unconditioned bound, ‖T‖ invariant); Lemma 4.1, Corollary 4.2 (spherical means of the conditional gauge
≤ 1/(1−θ)), Proposition 4.3 (reduction of (S_θ) on ℝ^n to ML1, the boundary conditional gauge of the unit ball from its centre); §5 (Schur-test and
energy readings of ‖T‖ < 1); §6 (M/θ ≥ 1.26 numerically in ℝ³; half-space example with θ_H ≤ A_n b and M_H = ∞).
- Hostile audit A (bc-2a0a0b69…, `audit_hostile_A.md`), finished 05:04 PT: **no fatal error.** Items 1 (Lemma R, Cor. 2.2), 6 (§5), 7 (§6) VALID;
  items 2 (K′ and 3G), 3 (§2.4), 4 (Kelvin), 5 (§4) VALID WITH FIXES (12 minor: Zhao 1983 mis-cited as a conditional gauge theorem; 'gauge theorem'
  should be the spectral criterion, Chung–Zhao Thm 4.19; Newton's formula in Cor. 4.2 has min for max; an unproved continuity claim in Prop. 4.3,
  fix given; others). **Serious (novelty):** Corollary 3.2 (the Kelvin equivalence) is already in FNV §3, through the modifier G(·,y). Novelty:
  nothing substantive is new; Proposition 4.3 and Example 6.2 are new but elementary.

## Coordinator's note (05:04 PT)
Constructor A's statements hold (with the fixes) but give no substantive new result: no probabilistic proof of (S) beyond the known
Khasminskii/3G range, and the Kelvin equivalence is FNV's. No status change: **N174 stays 'no progress'** unless constructor B proves ML1
(which would give a probabilistic proof of (S) on ℝ^n for every θ < 1, via Proposition 4.3 with its continuity fix). The blind reconstruction is
deferred until constructor B reports, and will cover the combined claims.

## Constructor B (ML1; `constructor_B.md`, written at 07:53 PT after a timeout, by the same agent from its notes)
ML1 not proved [failed]. Proved (unaudited): a Duhamel identity for the boundary conditional gauge; a bound for potentials vanishing near the
exit point; summable scale masses at the exit point; a return bound P^w_z(T_r < τ) ≤ (|z−w|/r)^n; ML1 is equivalent to a density bound for the
elliptic measure of ∇·(g²∇) (g the gauge); an admissible potential makes every scale-by-scale sphere bound infinite. Conditional: (S) on ℝ^n for
all θ < 1 follows from MLB, a probabilistic proof of Harnack's inequality for the diffusion with generator g^{−2}∇·(g²∇) (only Moser's analytic
proof is known).

## Coordinator's decision (07:53 PT)
Neither pass produced a substantive new result (constructor A: valid but not new in substance, per hostile audit A; constructor B: reformulations
and an obstruction, unaudited). No further audit is commissioned for this target in the time remaining. **N174 stays 'no progress';** the target
files are kept as a record of the attempt (all of constructor B is unaudited). Smallest missing lemma: MLB (a probabilistic Harnack inequality for
g^{−2}∇·(g²∇)) or ML1.

**Superseded (21 December 2026).** N174 is answered in `targets/reverse-jensen/` (hostile audit and blind reconstruction passed): an explicit supermartingale of the conditioned process.

# AUDIT — nodal-concentration-bf (P100-Q3 / N095)

## Claims under audit (constructor A, finished 2026-12-08 09:34 PT; `constructor_A.md`)
Theorem 1: for F = q∗W on ℝ² with (W1)–(W3) (incl. Bargmann–Fock), P{N_S(R;F) < (ν−ε)vol S(R)} ≤ 2e^{−c vol S(R)} — lower tail at speed R² (previously
e^{−c₀R} / e^{−γR} for every γ for Bargmann–Fock). Proposition 5: speed R² optimal for Bargmann–Fock (P{N_S = 0} ≥ e^{−CR²}). Proposition 6: for finite-range
fields an upper tail at speed R² forces an exponential one-box tail. Theorem 2 (upper tail) conditional on Lemma U (joint exponential moments of unit-box counts).

## Launched (2026-12-08 09:35 PT)
- Hostile audit (all claims + literature): bc-7fdc70af… → `audit_hostile.md`.
- Blind reconstruction, level 1 (L1 = Thm 1, L2 = Prop. 5, L3 = Prop. 6): bc-48699b97… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-48699b97…, `blind_reconstruction.md`), finished 2026-12-08 09:54 PT — recorded by the coordinator
All three claims **VALID** with complete own proofs; no statement changed. L1 (Theorem 1): VALID (order of choices: δ before the truncation radius r, legitimate
because the instability bound is uniform in r; only the sup norm of the remainder is needed; β > 2 is used once, in the Borell–TIS step bounding the number of
boxes where the remainder is large). L2 (Proposition 5): VALID (Pitt's association + a Steiner-formula count; p₀ ≈ 0.204 numerically; "speed R² optimal"
needs ε < ν). L3 (Proposition 6): VALID (components contained in the box; the hypothesis is needed for one ε only).
Status: blind passed.

## Hostile audit (bc-7fdc70af…, `audit_hostile.md`), finished 2026-12-08 09:56 PT — recorded by the coordinator
**Overall VALID WITH FIXES** (minor; none changes a statement). Lemma 2 (tube/stability) VALID (injectivity, hypotheses (a)/(b), containment); Lemma 4 VALID — no
independence is used or needed: Borell–TIS for a single Gaussian supremum, using only summable covariance decay (β > 2); Lemma 1 needs a fix (the gradient bound
applies a Sobolev fact to a function only C¹ under (W1); repaired by Morrey's W^{1,4} inequality); Theorem 1 VALID WITH FIXES (Lemma 1; one measurability line) —
no hidden dependence between tiles, no mismatch with the NS constant (ν(F_r) never used); Proposition 5 VALID (Pitt's hypothesis holds; Cameron–Martin
correct); Proposition 6 VALID WITH FIX; Theorem 2 correctly labelled conditional. Novelty: NEW AS FAR AS WE CAN TELL; credit Basu–Dembo–Feldheim–Zeitouni: the
mechanism is their one-dimensional lower-tail argument transferred to the plane.

## Coordinator's verdict (2026-12-08 09:56 PT)
**VERIFIED (hostile audit + blind reconstruction): Theorem 1** (lower tail at speed R² for the planar nodal component count of F = q∗W with (W1)–(W3), incl.
Bargmann–Fock; with the Lemma 1 repair), **Proposition 5** (speed R² optimal for Bargmann–Fock, ε < ν), **Proposition 6** (finite-range fields: an upper tail at
speed R² forces an exponential one-box tail). Theorem 2 (upper tail) conditional on Lemma U. Credit Basu–Dembo–Feldheim–Zeitouni for the mechanism. **N095 PARTIAL**:
the upper tail (Lemma U) and the tame non-eigenfunction ensembles on manifolds remain open.


# AUDIT — target maximal-lower-bound (P089-Q2 / P107-Q2)

Claims (constructor_A.md): (M1) c_1(p) = p/(p−1) for 1 < p < ∞ (Lerner's constant (p/(p−1))^{1/p} is sharp for the uncentered maximal
function on R); (M2) c_2(p) = p/(p−1) for the strong maximal function on R² (diagonal strips over the 1D set; reduction to a 1D
trapezoid-kernel operator T); consequence c_n ≤ (p/(p−1))^{⌈n/2⌉} (Corollary II.9).

## Hostile audit
- Agent: fresh subagent, 2026-12-06 01:25 PT. File: `audit_hostile.md` (scratch code in /tmp).
- M1: **VALID**. M2: **VALID**. M_S of an infinite diagonal strip set equals T exactly for every rectangle aspect ratio (exhaustive
  pixel-grid brute force matches the discrete T exactly; continuous search with independent polygon areas matches to six digits);
  localization: off-slab mass o(n), 2D ratio → ||Tg||_p^p/||g||_p^p at rate O(1/n); both density lemmas correct and attained; on the hull
  observed max T/M ≈ 1 + 0.37 ln m/m (below the proven bound); off the hull the 3/2 bound suffices (M's mass there ≤
  O(1/(m+1) + d_K^{p−1})|E|); limits: n → ∞ for fixed E, then m → ∞ with K = m²; no interchanged limits; indicators admissible.
  Corollary II.9 VALID. Non-blocking fixes: one sentence in the proof of Lemma II.6(b) (negative exponent case); retag A12 (n ≥ 3) as
  conditional (its hull lemma is only sketched).

## Blind reconstruction (level 1)
- Pending (`blind_reconstruction.md`).

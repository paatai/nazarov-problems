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
- Agent: fresh subagent, 2026-12-06 01:26 PT. File: `blind_reconstruction.md` (code in `blind_code/`).
- M1: VALID (A's hierarchical-set proof checked step by step; shorter than the blind proof; explicit rate).
- M2: VALID — proved blind by a different construction (2D "Swiss cheese" with diagonal holes in every cell, so every horizontal and
  vertical line loses the same fraction); all of A's lemmas incl. localization checked; common idea: every axis-parallel line meets the
  set in a 1D near-extremal pattern. The Swiss-cheese construction appears to extend to all n (sketch only).

## Conclusion
M1 and M2: hostile VALID + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 03:10 PT:
c_1(p) = c_2(p) = p/(p−1) — Lerner's constant (p/(p−1))^{1/p} is sharp on R and for axis-parallel rectangles in R² (answers the
question of Ivanisvili–Jaye–Nazarov for n = 1, 2). Corollary c_n ≤ (p/(p−1))^{⌈n/2⌉} verified (hostile VALID; blind did not object).
n ≥ 3: conditional / sketched (round-2 constructor launched).

---

# Claim C (constructor_C.md): c_n(p) = p/(p−1) for all n ≥ 1
## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 03:46 PT. File: `blind_reconstruction_C.md`.
- Phase 1: proved c_n(p) = p/(p−1) for every n independently (level-by-level construction removing, in each surviving cube, subcubes
  with index sum a_1+…+a_n ≡ 0 (mod m); every axis-parallel line sees exactly the 1D Cantor structure, so thin boxes gain nothing).
- Phase 2: route (i) VALID (in substance the same construction and proof); route (ii) VALID (new parts check; relies on A's audited 1D
  lemmas, re-checked). Non-attainment (C10) not assessed.
- Verdict: **VALID** (routes (i) and (ii)).

## Hostile audit
- Agent: fresh subagent, 2026-12-06 03:46 PT. File: `audit_hostile_C.md`.
- Route (i): **VALID**. Route (ii): **VALID**. No fixes needed. Lemma 4.1 is a per-line bound integrated by Fubini in any direction (box
  shape irrelevant); boundaries cost ≤ two partial cells per line per level; the hierarchy enters only through λ_i/g_i ≤ 4ρ/N; no
  n-dimensional rising-sun argument used; parameters chosen in order; route (ii)'s new lemmas hold. Numerics: exact M_S on 3D sets up to
  512³, exhaustive per-line test of Lemma 4.1 (15 configurations): no violation (totals at feasible sizes stay above p/(p−1); convergence
  rests on the proof). Non-blocking: C's M_S code fails within 1e-9 of grid planes; two table entries low.

## Conclusion (claim C)
Hostile VALID + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 04:50 PT: c_n(p) = p/(p−1) for
every n ≥ 1 and 1 < p < ∞ — the constant (p/(p−1))^{1/p} in the lower bound ||M f||_p ≥ (p/(p−1))^{1/p}||f||_p for the uncentered maximal
operator over parallelepipeds (Lerner; Ivanisvili–Jaye–Nazarov) is sharp in every dimension. Non-attainment (C10) not verified.

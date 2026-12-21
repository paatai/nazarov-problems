Curated by Paata Ivanisvili

# Audit record — target `algebraic-upper-tail` (N095(b), eleventh pass, rank 1)

## Constructor A (bc-c32d90b9; eleventh pass, rank 1; final 2026-12-21 10:12 PT)
`constructor_A.md` (md5 998463fa…, 739 lines); `code_A/kernel_check.py` (md5 d4da8d29…, 113 lines) with
`code_A/kernel_check_output.txt` (md5 e7ef881f…, 46 lines).
STATUS: PROVED (constructor's claim) for Theorem U_X (a)–(d), every m ≥ 2, and (e) for m = 1.

**Setting:** as in N095 item (15): random real sections s_d of L^d over a real projective manifold X; N_d the number of components
of the real zero set, N^{≥δ}_d those of diameter ≥ δd^{−1/2}; V_d = vol(ℝX)d^{m/2}; ν the Nazarov–Sodin constant of Bargmann–Fock.

**Claims:**
- (a), Theorems A_X (m = 2) and C_X (every m ≥ 2): P{N_d > (ν + ε)V_d} ≤ Ce^{−c√d}.
- (b), large components: speed d for m = 2 (Theorem B′_X, the natural speed) and d^{m/(2(m−1))} for m ≥ 3 (Theorem B″_X); the
  natural speed d^{m/2} for m ≥ 3 is conditional on an unproved algebraic Lemma U_X^{(k)} (13.10) and is not claimed.
- (c), the double cover at the same speeds; (d), with item (15), two-sided concentration at speed √d, all m ≥ 2.
- (e), m = 1: P{N_d > (1/π + ε)·length·√d} ≤ Ce^{−c√d}; with item (15) two-sided at the optimal speed √d.
- The route: the verified Kostlan proof [KU] (`targets/kostlan-upper-tail/`, item (10)) with one new analytic input, Lemma K_X
  (exponential off-diagonal decay of the complexified kernel in real holomorphic charts with frames normalised to second order at a
  real centre, from Ma–Marinescu's Theorem 0.1 (k = 0) at complex points near ℝX). All 13 uses of Gaussian decay in [KU] are sums
  over d^{−1/2}-separated families and survive exponential decay (Lemma N_X, table 5.5). The sphere's symmetries are replaced by
  cells covering ℝX chart by chart (seams and O(d^{(m−1)/2}) boundary cells absorbed deterministically), the one-cell estimates and
  mean of item (15) ([KoL] = `targets/kodaira-lower-tail/`), and, for m ≥ 3, a.s. transversality on affine slices (Lemma 3.4).
- Numerics (evidence only, §18): on ℂP¹ with Fubini–Study and two other real toric metrics, d = 50–800, the normalisation and the
  off-diagonal decay of Lemma K_X behave as claimed.
- Literature (§15): NEW AS FAR AS WE CAN TELL for m ≥ 2 outside Kostlan's ensemble and for m = 1 on general real curves; no new
  probabilistic method. Gayet–Welschinger 2011's closing question asks for this; Ancona 2021 gives superpolynomial rates and calls the
  exponential bound work in progress; Ancona–Nishry–Wigman 2025 Theorem 2.9 gives the m = 1 Kostlan case up to a logarithm (credited).

**Not claimed:** the natural speed d^{m/2} for (a), m ≥ 2, or for (b), m ≥ 3.

**Other notes:** the attack list is §16; the proposed sheet text is §17 (N095 item (N) and a replacement "Still open" sentence).

**Launched 10:15 PT:** hostile audit A (bc-1124f72b) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A, level 1
(bc-8e112792), brief `blind_statements_A.md` (claims P1–P6) → `blind_reconstruction_A.md`, `code_blind_A/`. Both due about 12:10 PT.

**Open:** hostile audit A (bc-1124f72b); blind A (bc-8e112792).

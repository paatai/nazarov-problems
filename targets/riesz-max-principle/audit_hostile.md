STATUS: hostile audit (with literature check) of constructor_A.md (version of 2026-12-07 23:57 UTC) — IN PROGRESS
(partial save ~01:05 UTC: all [proved] claims read line by line; constants and Thm 4.7 checked numerically; literature
and final verdict table pending).

# Hostile audit — target `riesz-max-principle` (N047)

Audited version: `constructor_A.md`, status line "first pass, COMPLETE draft (2026-12-07 23:57 UTC)", and NOTE §6 ledger
of the same time. Constructor code: only the outputs of `code_A/check_extension.*`, `check_planar_sharp.*`,
`check_line_d2.*` were read; all numerics below are my own (`code_audit/`), written without reusing constructor code.

## Interim findings (to be consolidated)

* Prop. 1.2 (L1): every step re-derived; C_1 = 2·4^s + 2^s + 8·4^d max(1,s) + C_K(s+1) correct; C_1(3,1) = 530 correct.
* Lemma 1.3 (L2), Cor. 1.4 (L3), Lemma 1.5 (L4), Prop. 2.1 (L5): re-derived, correct.
* Lemma 2.2, Thm 2.3 (L6, L7): re-derived; Fourier sign κ > 0 checked; c_N(s) = √πΓ(s/2+1)/Γ((s+1)/2) correct.
* Thm 2.6 (L19): (2.6.2) re-derived by Gaussian subordination; (2.6.1) re-derived in both cases (log case by a
  distributional integration by parts that needs only u ∈ C¹); J_{−1}/J_1 = (m−s)/(m−1); cJ_1 = ρ_m(s). Correct.
* Thm 4.5 (L14, L17): shell representation, κ bounds, analytic continuation (pole cancellation) and the m = 1 Beta
  computation re-derived. Independent shell-by-shell quadrature (`code_audit/audit_constants.py`) reproduces
  c_m(s), c′_m(s), ρ_m(s) to 12 digits for m = 1 (s = 0.25, 0.5, 0.75, 0.9), m = 2 (s = 1, 1.25, 1.5, 1.75, 1.9),
  m = 3 (s = 1.5, 2, 2.5, 2.9).
* Thm 4.7 (L20): Steps 0–5 re-derived. Direct ℝ³ computation at s = 1 (`code_audit/audit_curvature_s1.py`, exact
  elementary ring fields): ratio of the actual measure bσ + ν_ε = 1.862025 at n = 8, ε = 1.1·10^{−9}; predicted
  (β+N_n)/(β²+a_n²)^{1/2} = 1.862025; limit (1+π²/4)^{1/2} = 1.862096. Off-support and on-support values converge to
  β+N_n and (β²+a_n²)^{1/2} as ε → 0 for every n tested.
* Thm 4.1 (L12), Lemma 4.2/Prop. 4.3 (L13), Prop. 5.1 (L15): re-derived, correct.

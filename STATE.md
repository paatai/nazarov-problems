# STATE (resume point for a follow-up run)

Last updated: 2026-12-06 11:30 PT (= 19:30 UTC; hour ~15.5 of 72; deadline Tue 2026-12-08 20:00 PT = 2026-12-09 04:00 UTC).
Pacific time in December is PST = UTC−8 (see the erratum at the top of PROGRESS.md: stamps before 04:00 PT on Dec 6 ran up to ~1 h fast).

## Phases
- Catalogue: DONE (144 papers + Nazarov's own page W001 + 26 attributed problems). `CATALOG.md` via `scripts/build_catalog.py`.
- Openness: DONE (`catalog/openness/*.md` → `OPEN_STATUS.md` via `scripts/build_open_status.py`).
- Problem collection: `problems.yaml` (237 entries N001–N237), 195 problem PDFs, README index (`scripts/build.sh [ids]` rebuilds PDFs + index).
  Every problem with verified results has a filled header + "Our progress" section (paper final / in preparation). Cleanup pass from
  `problems/REVIEW_NOTES.md` still TO DO.
- Attack: target folders in `targets/` (NOTE.md ledger + AUDIT.md each). Protocol `targets/ROLES.md`; launch template `targets/LAUNCH_TEMPLATE.md`.

## Final papers (passed two independent paper audits; `paper/<slug>/STATUS.md`) — 25
abn-constant (7 pp.), backward-uniqueness v2 (21), basin-tails (13), beckner-cube (13), burgers-continuity (14), chemotaxis-bound (13), cww-constant (17), energy-chain (23),
five-conditions (15), flotation-continuum (12), gef-basins (23), gef-normality (18), jlm-constants (16), lp-boundary (21), lp-consensus (14), lpp-weights (21),
maximal-lower-bound (12), mini-observations (9), mps-inequality (10), nazarov-q9 (19), nazarov-q11 (14), nodal-variance (12), nonsmooth-decay (19),
nry-constant (14), smooth-backward-uniqueness (16).

## Papers in progress
- beckner-cube: paper FINAL (14:46 PT).
- gradient-curve-tail (P037-Q2): Theorem 1′ P(ℓ_z > R) ≤ C R⁴ e^{−4R}, Lemma I, E ℓ_0 = π/4 VERIFIED (11:25 PT); paper written (12 pp.);
  paper audits 1, 2 running (bc-97bb028e…, bc-1fcf428e…).

## Fourth wave (launched 09:10 PT)
- salem-lp (W001-Q4): found SOLVED in the literature (Bonami–Révész 2009). Closed.
- beckner-cube: VERIFIED (see above).
- nonsmooth-decay: core VERIFIED (see above).
- gradient-curve-tail (P037-Q2): VERIFIED through rate 4 (see Papers in progress).
- turan-constant (P004-Q5): VERIFIED partial: TC1, Theorem A / Cor A1 (lim_{κ→0} A_∞(κ) = 4), A′, Theorem B, Prop 6.1 (corrected), Prop H (EC
  false for n ≥ 3, h < 0.0065). Paper written (14 pp.); paper audits 1, 2 running (bc-5896408b…, bc-151ea5d2…). Also consider N234 (W001-Q6) with Theorem A′.
- nodal-concentration (P040-Q1): VERIFIED (14:08 PT): Theorem C c(ε) = c_γ ε^{3+γ}, Var N ≤ n^{10/3+γ} (Lemma 7 blind-checked). Paper writer
  running (bc-88792aac…).
- five-conditions (P011-Q2): N005 ANSWERED; paper FINAL (14:15 PT).
- saw-maximal-paths (P121-Q1): unaudited partial results (reduction to (Sat) in d = 2, dominant top); PAUSED.

## Fifth wave (launched 10:52 PT)
- small-order-argument (P031-Q1 / N061): SOLVED (12:43 PT): κ*(ρ) ≥ 1 − 86ρ (NS04 conjecture true) and κ*(ρ) < 1 VERIFIED; paper written (12 pp.);
  paper audits 1, 2 running (bc-233517cb…, bc-c4e079c9…).
- triangle-dissection (W001-Q2 / N230): no new admissible n; certified finite impossibility results (side 7, 11; heptiamonds); PAUSED.
- large-spaces (P014-Q3, P014-Q4 / N141, N142): reduction Q3 ⟺ FD-Q3 + Q4 and partial positive results (unaudited); hostile (bc-ef1228bb…) and
  blind (bc-26ed1971…) running.
- burgers-continuity (P046-Q4 / N171): SOLVED; paper FINAL (14:55 PT).

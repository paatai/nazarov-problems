STATUS (2026-12-08 10:40 UTC): hostile audit B of `constructor_B.md` — DRAFT (line-by-line checks and numerics done;
literature section in progress). Preliminary verdict: no fatal error found; all audited claims VALID or VALID WITH FIXES.

# Hostile audit B — constructor B, second pass (target semi-one-sided, N134, P005-Q5)

Author: Curated by Paata Ivanisvili.

Audited version: `constructor_B.md` as of 2026-12-08 09:49 UTC (status line "09:55 UTC, pass 1, DONE"), with `code_B/check_weights.py`.
Reference for the verified reduction: `paper/semi-one-sided/main.tex` (Lemmas `lem:period`, `lem:reduction`, Proposition `prop:Lstar`(c)),
and `constructor_A.md` Lemma 1.1, Lemma 1.4, Proposition 6.3(c). My code: `code_auditB/` (single-threaded; outputs `out_*.txt`).

(Sections below are being completed.)

## Draft findings (to be expanded)
- Lemma 2.1: every step checked (Cauchy estimate on a t-disc of radius κs, coefficient bound e_{d-i} ≤ C(d,i)K^{d-i}, i! ≤ d^i,
  e^δ−1 ≤ 1.0652δ, pseudo-hyperbolic distance ≤ 0.3652, Harnack factor 2.1546). VALID. Numerically ||T|| ≤ 0.141 × bound.
- Proposition 3.1: grouping, invariant, multiplier lower bound, Cauchy step checked. VALID. Exact best constant X computed for
  444 (weight, head) pairs with the Theorem 1 weight and 120 random polynomial weights: X ≤ e^{−0.51} × (bound) in all cases.
- Theorem 1: boundary identity, bounds on/off the comb, |Φ'| ≤ λM, Re Φ ≤ −λ/16 on |z| ≤ 2^{-1/M}, final arithmetic. VALID.
- Corollary 4.3: Fejér weight bounds, (m²−1)/(6m), Re Ψ ≥ 1/(12m), arithmetic. VALID.
- Theorem 2: modulation leaves E (hence F) unchanged; F ⊃ T∖π(ωE) is ≤ q arcs of total length ≥ 1/2. VALID.
- Corollary 5.2: VALID (needs "f ∈ L²(R)" in the statement).
- Proposition 6.1: VALID WITH FIX (ρ > 0); can be strengthened to "F contains no arc up to a null set".

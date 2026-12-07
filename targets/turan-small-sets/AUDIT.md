# AUDIT — target turan-small-sets (W001-Q6; problem N234)

Claims (constructor_A.md, unaudited; Q6 itself is not settled): T1, C1 (local window bound; Q6 on {Λ ≤ K(n−1)} with B_K(x) = 7.2 max{√x, (Kx)^{1/3}},
ε_n = 0); T2 (sharp rate L(x) = log((1+√x)/(1−√x)) as κ → 0 in the regime Λ ≤ κ(n−1)); PV, CC, P6, P7, S, W, RF; Theorem M (any fixed number of
polynomial-like clusters at arbitrary positions, B_m(0+) = 0, ε_n = O_m(1)); P8 (lattice-centred clusters with bounded slow Lipschitz ratio); P9
(any number of bounded-size clusters on a lattice, every D; B = O(x^{1/6}), ε_n = ½ log n + O(1)); P10 (the same at arbitrary real positions with
comparable gaps; condensed write-up); E (sup form ⇔ L² concentration form, given Erdélyi's Nikolskii inequality); L0 (geometric-mean form).
Conditional: P3 (periodic case, on Nazarov's theorem on the circle, OTAA 2000), P4/P5 (E of small diameter / boundedly many intervals, on an
unrefereed 2026 preprint). Numerics (n ≤ 8): worst ratios found at most 1.151 times the polynomial value.

## Hostile audit (+ literature)
- Launched 2026-12-06 17:41 PT (bc-59013287…, `audit_hostile.md`): all [proved] claims, the conditional deductions, novelty. Pending.

## Blind reconstructions (level 1)
- Blind A, launched 17:41 PT (bc-0548e987…, `blind_A.md`): A1 = C1 (absolute constant; 7.2 claimed), A2 = T2 (lower bound and the limit L(x)),
  A3 = E (both directions). Finished 18:01 PT: **all VALID (level 1)**; code in `code_blindA/`.
  A1 VALID: factorization P = Ce^{βz}QR around the maximum point with window 2(n−1)/Λ, sharp Remez for Q on [t₀ − δ, t₀ + δ] ∩ I with
  δ = x/(1.1u²), plus the variation of the zero-free factor; constant C = 5.9371 (interval-certified), so 7.2 holds a fortiori (≈ 5.35 as u → 0).
  A2 VALID: lower bound by Lemma poly applied to T_{n−1}(2t/(1−x) − 1), E = (1−x, 1]; upper bound by the same factorization centred at 1/2 with
  θ = √κ; the constants 6.32 and 1.17 check out exactly. A3 VALID: (b) by a level-set argument; (a) needs the WHOLE-interval Nikolskii inequality
  sup_I|P| ≤ (πn/2)‖P‖_{L²(I)} of Erdélyi, Sb. Math. 208 (2017) (arXiv:1602.02315), Theorem 2.3, resting on Denisov, Proc. AMS 144 (2016) —
  the Borwein–Erdélyi 2006 inequality for shift-invariant spaces is interior-only and does not suffice (with only Kós 2008 one gets log(2n)).
  Citation fix for Proposition E: cite Erdélyi 2017, Theorem 2.3 (and Denisov 2016).
- Blind B, launched 17:41 PT (bc-33e6a9d8…, `blind_B.md`): B1 = Theorem M, B2 = P9, B3 = P10 (optional). Pending.

# AUDIT — packing-cantor-sums (P058-Q4 / N191)

## Claims under audit (constructor A, finished 2026-12-08 05:13 PT; `constructor_A.md`)
- Proposition 2.1: P^s_0(C_a+C_b) ≤ 4·8^s (finiteness). Proposition 3.1: s = 1 ⇒ P^1(C_a+C_b) = 0 for every pair (Eroğlu 2007 Thm 2.13; P^1 ≤ Lebesgue =
  ℋ^1 on ℝ), so the printed question (d_a + d_b ≤ 1) is negative on the critical line. Proposition 3.2: rational ratio ⇒ P^s = 0 [conditional on Peres–Shmerkin
  2009 + Falconer 1989].
- Lemmas 4.1, 4.2: finite liminf of r^{−s}C_ν(r) (or tightness of overlap counts) ⇒ P^s > 0.
- **Theorem A / Corollary A**: for every a and Lebesgue-a.e. b with d_a + d_b < 1 (hence a.e. pair), P^{d_a+d_b}(C_a+C_b) > 0 (C_a + b^m C_b ⊂ C_a + C_b is
  transversal in b for every digit sequence).
- §6: exact reduction of the fixed-pair problem to a weighted shrinking-target sum along the rotation by α = log a/log b (Lemma 6.1); very Liouville α ⇒
  sup_n E(a^n) = ∞ (Prop. 6.4); missing lemma ML (liminf_n a^{−ns}C_ν(a^n) < ∞) / ML-E.

## Launched (2026-12-08 05:15 PT)
- Hostile audit (all claims + literature): bc-d4c42855… → `audit_hostile.md`.
- Blind reconstruction, level 1 (V1 = 2.1, V2 = 3.1, V3 = 4.1, V4 = Theorem A + Corollary A, V5 = Prop. 6.4): bc-4d4edaef… → `blind_reconstruction.md`.
- Constructor B (fixed pair: badly approximable / Diophantine α): bc-d994035a… → `constructor_B.md`.

## Hostile audit (bc-d4c42855…, `audit_hostile.md`), finished 2026-12-08 05:48 PT — recorded by the coordinator
No fatal error; **overall VALID WITH FIXES**. VALID: Propositions 2.1, 3.1 (Eroğlu's Thm 2.13 has no dimension or irrationality hypothesis), 3.2, Lemmas 4.1, 4.2,
**Theorem A** (every constant in (5.1), the measurability steps and the inclusion C_a + b^m C_b ⊂ C_a + C_b checked; independent numerics put the b-average near
107, far below C_A ≈ 1.25·10⁷), **Corollary A**, Lemmas 6.1, 6.2 and the ML/ML-E reduction. VALID WITH FIXES: Proposition 6.3 must require k ≥ 0 in N(r)
(j = 0, k = −1 occurs, e.g. a = 0.1, b = 0.499); Proposition 6.4 must assume α irrational and take j₁ ≥ 1. Novelty: Theorem A and Corollary A NEW AS FAR AS WE
CAN TELL but routine — they combine the transversality method of Peres–Solomyak 1998 with Peres–Simon–Solomyak 2000 (self-similar sets of zero Hausdorff and
positive packing measure); the write-up must cite both and Orponen 2013. Propositions 2.1–3.2 and Lemmas 4.1–4.2 standard; §6 new but elementary. The fixed
irrational pair remains open.
Status: hostile passed; blind reconstruction (bc-4d4edaef…) and constructor B (bc-d994035a…) running.


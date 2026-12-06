# AUDIT — target beckner-cube (P117-Q1)

Claims (constructor_A.md): Theorem 1 — M_p satisfies the cube two-point inequality P117 (8) for all p ∈ (1,2), hence the improved Beckner
inequality E M_p(f,|∇f|) ≤ (E f)^p holds on the Hamming cube for all p ∈ (1,2) (answering P117-Q1 in the strong reading); Lemma 2 (stochastic
criterion: Hessian condition + M_y ≤ 0 + convexity of τ ↦ M(x,√τ) ⇒ (8)); Proposition 5 (the exact dual of M_p violates P117 (11) for p < 3/2);
Corollary (a cube Beckner inequality).

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md` (independent numerics: two-point tests, fourth-order null directions, cubes up to n = 5,
  20–60 digits; no violation).
- Lemma 2 **VALID** (new as far as we can tell for b ≠ 0; b = 0 is Barthe–Maurey; the 3/2 paper says b ≠ 0 'creates difficulty'). Lemma 3
  **VALID** (known in substance: the Turán inequality is [Ivanisvili–Volberg] Lemma 2). §4 conditions (i)–(iii) **VALID** ((iii) new but
  immediate). Theorem 1(a),(b) **VALID**, NEW AS FAR AS WE CAN TELL for p ≠ 3/2. Corollary 4 **VALID** (weakest form not new). Proposition 5
  **VALID**, new (explanatory). Remark 7.3 **VALID WITH FIXES** (its coercivity claim fails only at p = 3/2; gives a second proof for
  p ∈ (3/2,2) via P117's duality theorem). Remark 6 **VALID**.
- Lemma 2 also reproves the p = 3/2 theorem without a computer. Suggested addition: a cube Poincaré inequality with constant H_k'(R_k)^{p−1}.

## Blind reconstruction (level 1)
- Launched 2026-12-06 09:40 PT; finished 10:49 PT (`blind_reconstruction.md`). (T1-2pt) M_p satisfies P117 (8) for all x ± a ≥ 0,
  y, b ∈ ℝ^N, N ≥ 1, p ∈ (1,2): **VALID** (independent complete reconstruction, agreeing with Lemma 2 + §4). (T1) E M_p(f,|∇f|) ≤ (E f)^p
  for all n, f ≥ 0, p ∈ (1,2): **VALID** (P117 Theorem 1.4).

## Verdict (2026-12-06 10:58 PT)
- **VERIFIED (hostile + blind):** Theorem 1 (a),(b) — the improved Beckner inequality E M_p(f,|∇f|) ≤ (E f)^p on the Hamming cube for all
  p ∈ (1,2), via the two-point inequality; Lemma 2 (stochastic criterion), Lemma 3, §4 (i)–(iii), Corollary 4. Proposition 5 and Remark 6:
  hostile VALID (explanatory; not reconstructed blind). Remark 7.3 (second proof for p ∈ [3/2,2) via duality): sketch completed by the
  auditor (§5.3), not independently checked — may be mentioned only as a remark without claim.
- Required fixes affecting validity: none.

## Blind check of the statements added in the paper (level 1), finished 2026-12-06 12:14 PT (`blind_reconstruction_2.md`)
- Q1 (paper Corollary 1.2(b): H_k'(R_k)^{p−1}(E f^p − (E f)^p) ≤ E|∇f|^p for f ≥ 0, via M_p(x,y) ≥ x^p − H_k'(R_k)^{1−p}y^p, sharp constant) and
  Remark 5.3 (edge-isoperimetric consequence; the value 2 − √2 at p = 3/2, μ = 1/2): **VALID**.
- Q2 (paper Corollary 1.4: p = 3/2 for real-valued f via the criterion on J = ℝ): **VALID** (A_M rank-one ⪯ 0, M_y < 0, τ-convexity on ℝ×(0,∞)).
- Q3 (paper Proposition 6.2: the exact dual U_k violates the main inequality near every point for p < 3/2): **VALID** (a⁴-coefficient
  (c/6)(k+1)k(k−1)(k−2)s^{k−3}H_{k−3}(P/s); sign = sign(k − 2)).
- Caveat for the paper's wording: for indicator functions at μ = 1/2 the set bound from Corollary 1.2(b) (≈ 0.586 at p = 3/2) is weaker than
  what the real-valued Poincaré inequality of [INV17] with s_{p'}^p ≈ 0.773 gives; the paper's comparison of constants must be qualified.
## Verdict update (12:15 PT): every statement claimed in the beckner-cube paper is now VERIFIED (hostile + blind).

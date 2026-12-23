# AUDIT — target energy-chain (W001-Q7) — partial results

Claims: (A0, constructor_A.md) global existence and uniqueness in ℓ^∞, positivity; (B1, constructor_B.md) sup_j u_j(t) ≤ 1 + t (from
√(1+𝒮(t)) ≤ √(1+𝒮(0)) + t for the windowed excess 𝒮); (B2) sup_j u_j(t) ≤ 3/4 + √(9/16 + 1.122 t) (growth rate of Ψ at maximal windows
≤ c* = 1.1219). The uniform bound asked by Nazarov remains open (missing lemma ML-Ψ).

## Hostile audit
- Agent: fresh subagent, 2026-12-06 03:08 PT. File: `audit_hostile.md`.
- A0: **VALID WITH FIXES** — replace "well-posedness" by "existence and uniqueness" (or add the one-line Lipschitz-dependence estimate).
- B1: **VALID**. B2: **VALID** — both identities re-derive exactly; the supremum over windows is handled correctly (at the later time);
  the j = 0 window and infinite windows cause no problem; c* = 1.1218706108… certified by exact root isolation + interval arithmetic
  (not attained: true supremum ≈ 1.106, verified ≥ 1.0986 — constructor B's "1.0526 lower bound" statement is wrong, irrelevant to B2);
  truncated-chain simulations show no violation.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 03:08 PT. File: `blind_reconstruction.md`.
- A0 VALID (same local theory; wording fix: the uniqueness step must use the larger of the two solutions' bounds as Lipschitz constant).
  B1 VALID (the invariant √(1+𝒮) ≤ 1+t found independently). B2 VALID (c* = 1.1218706 ≤ 1.122 re-checked to 30 digits; an alternative end
  correction −½u_j gives 1.0918; neither functional can go below growth rate 1).

## Conclusion
A0 (existence and uniqueness; wording fixes), B1, B2: hostile + blind VALID ⇒ **verified (passed hostile audit and blind
reconstruction)**, 2026-12-06 03:50 PT. Partial results only: sup_j u_j(t) ≤ min{1 + t, 3/4 + √(9/16 + 1.122 t)}; the uniform bound asked by
Nazarov remains open (missing lemma ML-Ψ; round-3 constructor running).

---

# Claims C1–C4 (constructor_C.md)
## Blind reconstruction (level 1)
- Agent: fresh subagent, launched 2026-12-06 03:41 PT. File: `blind_reconstruction_C.md`.
- C2 VALID — independent proof (weighted energy anchored at 1/√2 with geometric weights), even slightly sharper:
  u_k ≤ 1/√2 + √((e/2)(k + 5/3)) (so u_k ≤ 100 for k ≤ 7252); constructor's proof checks line by line.
- C3 VALID — the rate e^{−ct} holds exactly; the pointwise convergence needs the margin j ≤ (1−δ)ct/ln 2 (stated correctly by the
  constructor).
- C4 VALID — the weighted distance is non-increasing for any common forcing (not only constant).
- No fixes needed.

- Scope: C2, C3, C4 blind; the C1 identity re-derived blindly for geometric weights (identity (M)), general-weight form checked in
  Phase 2. C5 (dam regress), C6 (no orthant comparison principle), C2′ (localized form), C4(c)(d), ML-T were outside this task.

## Hostile audit
- Agent: fresh subagent, launched 2026-12-06 03:41 PT. File: `audit_hostile_C.md` (audited md5 058fe46a…, unchanged during the audit).
- C1 **VALID** (sympy residual 0; all three dissipation terms ≥ 0 for θ ∈ [1/2, 1] using only u_{k+1} ≥ 0; termwise differentiation and
  summation by parts justified; independent exact partial-sum identity with O(χ_N) remainder).
- C2 **VALID** (all parts (a)–(d) and C2′; W* is the exact threshold; constants 1.2, 5, 6800 checked with margin; re-optimized table
  slightly better: k ≤ 7244).
- C3 **VALID WITH FIXES** — F1 (required, wording): §10 claimed exponential relaxation at all sites j < ct/ln 2; only |u_j − c| ≤ √2 m is
  proved near the cone edge. Correct statement: uniformly exponential convergence on every cone j ≤ vt, v < c/ln 2. **Applied** to
  `constructor_C.md` §10 (and the "cleanest test case" line), 2026-12-06 04:01 PT. The theorem as stated in §4 was already correct.
- C4 **VALID** (contraction needs only u_{k+1} + v_{k+1} ≥ 0; holds for any common forcing). C5 **VALID**. C6 **VALID** (simpler
  one-coordinate proof available, E4). ML-T **VALID**. C7: computations correct but route analyses, retagged [heuristic] (E5, applied).
- Truncation: with the copy closure u_{N+1} := u_N every inequality of C1–C4 holds exactly on the truncated chain; the zero closure
  u_{N+1} := 0 fakes growth and breaks C3.
- Non-blocking edits E1–E7 (E2, E5 applied; E1, E3, E4, E6, E7 to be carried into the paper).

## Conclusion (C1–C4)
C1 (geometric weights; general non-increasing weights with ratios in [1/2, 1] hostile-VALID and Phase-2-checked), C2, C3 (with F1
wording), C4(a)(b): hostile + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 04:01 PT.
C5, C6, C2′, C4(c)(d), ML-T: hostile VALID only — blind reconstruction launched before they may be called verified.
The uniform bound asked by Nazarov remains open.

## Blind reconstruction of C2′, C4(c), C4(d), C5, C6, ML-T (level 1)
- Agent: fresh subagent, launched 2026-12-06 04:05 PT. File: `blind_reconstruction_C2.md` (Phase 1 written before opening target files).
- C2′ **VALID** — missing steps: extend the rescaled forcing past τ = QT (e.g. by 0) before applying C2 (stated for all t ≥ 0); k must be
  an integer in the consequence.
- C4(c) **VALID** — write out the boundary term at k = K of the truncated weight; it is absorbed because σ_{K+1} ≥ σ_{K−1}/2.
- C4(d) **VALID** — say that u_k′ is C¹ under constant forcing and justify termwise differentiation of the series.
- C5 **VALID** — no fix (the records constant can be improved from U²/16 to U²/8; not audited, not used).
- C6 **VALID** — the C¹ assumption on φ_j can be dropped (the order reduces to a sign orthant); give explicit data in [0,1]^ℕ (blind §5).
- ML-T **VALID** — no fix.

## Conclusion (all round-3 items), 2026-12-06 04:26 PT
C1, C2 (incl. C2′), C3 (with F1), C4(a)–(d), C5, C6, ML-T: hostile + blind VALID ⇒ **verified (passed hostile audit and blind
reconstruction)**. The paper must incorporate F1, E1, E3, E4, E6, E7 and the blind's missing steps above. The uniform bound remains open.

## Update (22 December 2026)
The uniform bound that is called open above is proved in the second pass, with an absolute constant: `targets/energy-chain-2/AUDIT.md`. The explicit bounds of this target stay valid and stay on the sheet N235.

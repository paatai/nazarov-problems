# AUDIT — target gef-basins

## Theorem A (constructor_A.md; independent second proof in constructor_A2.md)
Statement: for the GEF potential U = log|f| − |z|²/2: (A1) a.s. no saddle–saddle connection; (A2) E S(a_0) = 8/3 (descending saddle
separatrices ending at the sink of the basin of the origin, with multiplicity) and Palm E deg(max) = 8; (A3) intensities: saddles 4/(3π),
maxima 1/(3π), zeros 1/π.

### Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-05 22:42 PT. File: `blind_reconstruction_A.md`.
- Phase 1: all three parts proved independently: (A1) first-variation (Melnikov) formula for the splitting of a connection under
  polynomial perturbations, convergent because the unstable eigenvalue exceeds div X = 2; Walsh's theorem gives a polynomial making it
  non-zero; bad coefficient set Lebesgue-null. (A2) mass transport + NSV area-π theorem. (A3) Kac–Rice for (T_w f)′(0): conditional
  Jacobian 2Y − X ⇒ 4/(3π), 1/(3π).
- Phase 2: constructor_A.md proves the same statements with the same constants; organized differently (level-set transversal and
  one-parameter isolation). Side claims confirmed: NSV Lemma 7.1 has a missing square; Abreu 2022's remark after Thm 1 has a factor-π
  slip; Melnikov numerics reproduce.
- Verdict: **VALID**.

### Hostile audit
- Agent: fresh subagent, 2026-12-05 22:42 PT. File: `audit_hostile_A.md`.
- Checked: localization/types and countability; C¹ dependence in t; the Melnikov identity (re-derived independently; converges at both
  ends since λ_u > 2; numerically confirmed to 2.3e-7 on curved connections); Mergelyan step; Fubini + Cameron–Martin; boundedness of
  ascending separatrices; mass transport and Palm identification; Rice formula hypotheses; independent Monte Carlo reproduces 4/(3π) and
  1/(3π); Abreu's normalization agrees with A3.
- Verdict: **VALID WITH FIXES** — F1 (Lemma 3.1(ii) for all f, h), F2 (explicit suspension / centre–unstable argument for the C¹
  dependence of the local stable/unstable graphs, Kelley 1967), F3 (first captures among admissible types only in Lemma 6.2(a)),
  F4 (monotone convergence for unbounded test functions in §6.1). All local, fully specified, none changes a statement or constant;
  applied verbatim in constructor_A.md ("Post-audit fixes").

### Conclusion for Theorem A
Hostile audit VALID WITH FIXES (applied) + blind reconstruction VALID ⇒ **verified (passed hostile audit and blind reconstruction)**,
2026-12-06 00:45 PT. Scope: a partial result towards NSV Question 12.3 (rigorous E S(a_0) = 8/3 counted with multiplicity, Palm E deg = 8,
no saddle connections a.s.); the question for N_z itself is Theorem B.

## Theorem B (constructor_B.md)
Statement: (i) robust double edge near g_D(z) = (z² − 41/20)e^{z⁴/5}; (ii) robust bridge (skeleton loop) near g_B(z) = z e^z; (iii) support
lemma for the GEF; (iv) N ≤ S (strict at a double edge), M ≤ deg (M ≤ deg − 1 at a bridge on the a.s. event) ⇒ E N_0 < 8/3 and Palm
E M < 8 (given Theorem A).

### Hostile audit
- Agent: fresh subagent, 2026-12-06 01:42 PT. File: `audit_hostile_B.md` (own code in `scratch_audit_B/`).
- (i) VALID, (ii) VALID: Props D and B re-certified from scratch in two interval libraries (python-flint arb and mpmath.iv) with exact
  wall normals and exact geometry; every condition holds for every f in the 1e-7 ball; D still passes at ε = 3e-4, B at 1e-3; negative
  controls fail as they should; constructor's scripts pass on rerun. (iii) VALID.
- (iv) and the deduction: VALID WITH FIXES — F1: measurability of N_0 and M was assumed; it follows from Theorem A's Lemma 6.2 by writing
  N and M as counts over saddle–zero and saddle–maximum incidences. Caveat: deg ≥ 3 and M ≤ deg − 1 at the bridge hold on the a.s. event
  (generic f), not for every f in the ball (g_B itself has deg 2) — state accordingly. Three floating-point shortcuts in the constructor's
  scripts do not block the result (independent certification done).
- Overall verdict: **VALID WITH FIXES**.

### Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:42 PT. File: `blind_reconstruction_B.md` (code in `blind_code_B/`).
- Phase 1: N ≤ S and M ≤ deg with strict inequality in both configurations, certified robustly with 128-bit interval arithmetic for
  independent functions g_N = (z² − d²)(z⁴ + r⁴) (double edge) and g_M = (z − 3/10)((2z/5)^{12} − 1) (skeleton loop); support lemma,
  stationarity and Palm calculus ⇒ E N_0 < 8/3 and Palm E M < 8.
- Phase 2: constructor's proof has the same structure with different functions and certification; its verifiers pass on a /tmp copy;
  floating-point traces confirm both configurations; no gaps. Minor remarks: geometric checks in double precision with margins; explicit
  constant 3π depends on λ_max; measurability rests on Theorem A's Lemma 6.2 (checked in the hostile audit, F1).
- Verdict: **VALID** (conditional on Theorem A — verified — and NSV's results).

### Conclusion for Theorem B
Hostile audit VALID WITH FIXES (F1 applied) + blind reconstruction VALID ⇒ **verified (passed hostile audit and blind reconstruction)**,
2026-12-06 03:35 PT: E N_0 < 8/3 and Palm E M < 8 — NSV Question 12.3 ("prove E N_z = 8/3") has a NEGATIVE answer as literally stated (the
correct identity is E S = 8/3 with multiplicity, Theorem A), and NSV's expectation E M = 8 fails likewise (the correct identity is
Palm E deg = 8).

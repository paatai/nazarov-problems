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

## Theorem B (constructor_B.md) — pending

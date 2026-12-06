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
- Pending (`audit_hostile_A.md`).

## Theorem B (constructor_B.md) — pending

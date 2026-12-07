# AUDIT — haar-lp-two-weight (N004 / P011-Q1)

## Hostile audit with literature-novelty duty (2026-12-07)

Curated by Paata Ivanisvili

Audited: `constructor_A.md` and `NOTE.md` as of 2026-12-07 09:51 UTC. Full report: `audit_hostile.md`.

| Item | Verdict | Novelty |
|---|---|---|
| C1 Lemma 1.1 | VALID | routine |
| C2 Lemmas 1.2–1.3, Rem. 1.4 | VALID WITH FIXES | routine |
| C3 Theorem B | VALID | NEW AS FAR AS WE CAN TELL |
| C4 Theorem A | VALID | PARTLY KNOWN (p = 2 is NTV's reduction; the $L^p$ statement was not found) |
| C5 Theorem C | VALID | NEW AS FAR AS WE CAN TELL (ingredients: [Vu17], [LT], [Tr12]) |
| C6 Cor. C.1 (Q_p ⟺ M1 ∧ M2) | VALID | NEW AS FAR AS WE CAN TELL |
| C7 | VALID WITH FIX | trivial |
| C8 | VALID | known example ([Vu17] §6) |
| C10 | VALID | new model computation |

Fixes (all minor):
1. C2:
   - In Lemma 1.3(i), $\varepsilon_k=+1$.
   - In Rem. 1.4 and NOTE ambiguity 2, the dual conditions need $C^{\subseteq}_{B3}\le2^{p'/2}(C^{\subsetneq}_{B3}+2^{p'}C_{B1}^{p'-1})$. The extra term is $\le4^pC_{B1}w(J)$ for (B4) and $\le4^{p'}C_{B1}^{p'-1}v(J)$ for (B5).
2. C7: cite Burkholder's martingale-transform inequality (constant $p^*-1$), not (T1). Alternatively, use $\beta_p^2$.
3. NOTE:
   - The M2 ledger row should read "(b_p) ⇒ (LT_p)", as in Cor. C.1.
   - Add [Vu17] Theorem `two weight shift` (κ = 0; $\mathcal R$-bounded form, quadratic testing) as the closest known characterization. Note that [Vu17]'s corollary on "all (0,0) shifts" covers a larger family, because it allows non-cancellative Haar functions.

Additions from the audit (proved in the report):
- For $p>2$, $[w,v]_{p,p}\approx_pC_{MQ}^{(p-2)/(2p)}$, where $C_{MQ}$ is the Sawyer testing constant of $\psi\mapsto\sup_Q\langle w\rangle_Q\langle\psi v\rangle_Q\chi_Q$ from $L^{p/(p-2)}(v)$ to $L^{p/(p-2)}(w)$. So Theorem C becomes a fully scalar testing characterization, and M1 becomes a scalar dual-testing statement parallel to M2.
- (B1)+(B2) imply the whole-line form of the testing condition (A1).
- C10 strengthened: (B4) also stays bounded, so (B1)+(B2)+(B4) ⇏ (LT_p).

Evidence on M1 and M2: no counterexample found.
- Families searched, at p = 3 and 4:
  - spines (analytic up to N = 128; fully optimized up to N = 24);
  - general dyadic trees with every node optimized, depth ≤ 7.
- M2′ (LT ratio normalized by (B1) and (B3) only): the maximum is about 1.1 at p = 3 and 0.55 at p = 4, with no growth.
- M1-type ratios never exceed their trivial value 1. These objectives are flat at 1, so this is weaker evidence.
- Every tested mechanism that inflates $C_{LT}$ or $C_{MQ}$ inflates (B3) at a comparable rate.
- The evidence favors M1 and M2′, i.e. a positive answer to Q_p. Both remain OPEN.
- Literature: no prior resolution of P011-Q1 was found.

## Blind reconstruction, level 1 (bc-1568c9c0…, `blind_reconstruction.md`), finished 2026-12-07 03:06 PT — recorded by the coordinator
**Theorem B VALID, Theorem C VALID (p < 2 by duality), Corollary (reduction) VALID**, no missing step, explicit p-dependent constants. Mechanism:
for Theorem B, T_σ(χ_J w) splits into a v-adapted Haar sum, the positive operator T₀ and a bounded ancestor term; Burkholder + Khintchine give
(A1) ⟺ (B1)+(B2)+(B4) and, by the swap (v,w,p) ↔ (w,v,p′), (A2) ⟺ (B1)+(B3)+(B5). For Theorem C, the L^p form of the NTV splitting
T = Σ₁+Σ₂+Σ₃+Σ₄: Σ₁ by [w,v]_{p,p}; Σ₂ reduced by Jensen to a positive operator on L^{p/2} whose testing constants are (B2) and C_LT (Treil's
theorem); Σ₃ a stopping-time embedding at p′ < 2 needing only (B3); Σ₄ by (B4), (B5). Lower bounds: R-boundedness of Haar projections gives
[w,v]_{p,p}; for C_LT the inequality χ_I ≤ 2|ε^v_I|² + ½p_I²χ_I with T₀ absorbing the error and a Carleson-embedding necessity argument.

## Coordinator's conclusion (2026-12-07 03:06 PT)
- **VERIFIED (passed hostile audit and blind reconstruction), partial result for N004:** Theorem B (the two copied lists (a_p), (b_p) coincide for
  every p and are necessary), Theorem C (for p > 2: the uniform estimate ⟺ (b_p) + quadratic A_p + the Lai–Treil adjoint testing condition (LT_p);
  dual for p < 2) and the reduction (the copied list suffices iff the missing lemmas M1, M2 hold). Theorem A is hostile-checked (partly known).
- Open: M1, M2 (constructor B running). Novelty: Theorems B, C and the reduction new as far as we can tell.

## Blind reconstruction B (M1), level 1 (bc-d5c5334a…, `blind_reconstruction_B.md`), finished 2026-12-07 04:08 PT — recorded by the coordinator
**VALID.** For p > 2: [w,v]_{p,p} ≤ √p·C_{B1}^{1/(2(p−1))}·Λ^{(p−2)/(2(p−1))} ≤ √p·Λ with Λ = C_{B1}^{1/p} + p(p−1)C_{B3}^{1/p′} + C_{B5}^{1/p′}/4.
Mechanism: L^{p/2}-duality reduces [w,v]² to the norm of h ↦ sup_Q⟨w⟩_Q⟨hv⟩_Q from L^{p/(p−2)}(v) to L^{p/(p−2)}(w); a Sawyer-type argument (proved
in full) reduces it to a testing condition; (B1) reduces that to ∫_J (M^J v)^{p′} w ≤ C v(J), obtained from the Doob decomposition of v's
Lebesgue martingale under w dx/w(J) (drift ⟨v⟩_I p_I q_I/4 controlled by (B5); increments ≤ |Δ_I v| controlled by (B3) via Doob and
Burkholder; the start ⟨v⟩_J by (B1)). Numerics (evidence) agree, including on Vuorinen's separating example. Coordinator's comparison: the
same architecture as constructor B's Theorems 1–3 (duality + Sawyer testing for the maximal operator + maximal testing from (B1), (B3), (B5)).
Hostile audit B pending.


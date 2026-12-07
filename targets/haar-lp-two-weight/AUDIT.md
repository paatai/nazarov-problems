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

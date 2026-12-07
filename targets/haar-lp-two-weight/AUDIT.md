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


## Hostile audit B with literature-novelty duty (2026-12-07)

Curated by Paata Ivanisvili

Audited: `constructor_B.md` as of 2026-12-07 11:51 UTC, with `code_B/`. Full report: `audit_hostile_B.md`; scratch code: `code_auditB/`.

| Item | Verdict | Novelty |
|---|---|---|
| Theorem 1 (quadratic $A_p$ = maximal testing, $p>2$) with Lemma 1.2 | VALID | PARTLY KNOWN (routine; $[w,v]_{p,p}$ already has a vector-valued $L^\infty$-testing characterization via Hänninen, arXiv 1404.6933, Thm 1.3) |
| Theorem 2, Lemma 2.1, Cor. 2.2 (uniform estimate ⇒ two-weight dyadic maximal bound, all $p$) | VALID | NEW AS FAR AS WE CAN TELL (Lemma 2.1 routine) |
| Theorem 3 = M1 | VALID | NEW AS FAR AS WE CAN TELL |
| Cor. 3.1 (for $p>2$: (b_p) suffices iff M2) | VALID WITH FIX (wording) | new reduction |
| Cor. 4.5 ($RH_1^d$/entropy case of M2) | VALID | PARTLY KNOWN (Carleson step = Buckley's inequality; consequence new) |
| Cor. 4.10 | VALID, but weaker than the trivial $C_{LT}\le(4n)^{r'}C_{MT}$ | trivial |
| Prop. 7.1 | VALID WITH FIX | routine use of Dubins' inequality |
| Prop. 7.2 (and the $K_{2/(p-2)}$ endpoint) | VALID | new reduction to (P$_a$) |
| Refutation of the penalized route (Rem. 4.6) | VALID WITH FIX | new model computation |
| Prop. 4.1, 4.4, 4.7, Lemmas 4.2, 4.3, 4.8, 4.9 | VALID | new partial results |

Fixes (all minor):
1. Prop. 7.1: $D_a\le U_a+\mathbf 1[M_0>a]$, not $\mathbf 1[M_0\ge\sqrt2a]$ (it fails when $a<M_0<\sqrt2a$). The additive constant becomes 4, so $A_t\to A_t+1$ ($A_1\le35$). Prop. 7.2 is unchanged up to this constant.
2. Rem. 4.6: the spine pair vanishes off $S$. Use $(v+\varepsilon,w+\varepsilon)$ with $\varepsilon\le10^{-3}\min(a,b)2^{-m}$; the conclusions are unchanged (checked numerically). The same applies to the first remark after Prop. 4.7.
3. Cor. 3.1: state the normalization $\mathfrak N\approx_pC_{B1}^{1/p}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'}+C_{LT}^{(p-2)/(2p)}$. This uses the linear form of M1 added by this audit: $[w,v]_{p,p}\lesssim_pC_{B1}^{1/p}+C_{B3}^{1/p'}+C_{B5}^{1/p'}$.

Numerics remark: `code_B/conds.py::testing_max` and `verify_thm.py` skip leaf-level intervals, so the reported $C_{MT}$ values are underestimates. No proof is affected.

Killer duty on (P$_a$), M2, M2′: no counterexample.
- Concentrated plateaus, including the nested-plateau route to "(LT) fails while (MT) holds", are excluded by (B3).
- Small jumps lower $C_{LT}$ faster than $C_{B3}$.
- A self-similar plateau family keeps $K_a/C_{B3}$ bounded.
- An independent constrained search gives normalized $K_a\le2.8$.
- The evidence favors (P$_a$) for $a\in[\frac1{p-1},\frac2{p-2})$ and M2. Both remain OPEN.

## Coordinator's conclusion on constructor B (2026-12-07 04:29 PT)
- **M1 VERIFIED (passed hostile audit and blind reconstruction):** for p > 2 the copied list implies the quadratic A_p condition, with
  [w,v]_{p,p} bounded explicitly by C_{B1}, C_{B3}, C_{B5} (Theorems 1–3; blind: [w,v]_{p,p} ≤ √p·Λ). With Theorem C: (b_p) ⇒ (E_p) iff M2.
- Hostile-checked only: Theorem 2, Lemma 2.1, Cor. 2.2 (VALID), Cor. 4.5 (M2 for entropy-A∞ w), Cor. 4.10, Props. 7.1 (with fix), 7.2, the
  refutation of the penalized-corona route (with fix).
- Constructor C (`constructor_C.md`, unaudited) claims the packing condition (P_a) and hence M2 — a positive answer to N004; under audit.

## Hostile audit C with literature-novelty and killer duties (2026-12-07)

Curated by Paata Ivanisvili

Audited: `constructor_C.md` as of 2026-12-07 12:27 UTC, with `code_C/`. Full report: `audit_hostile_C.md`; scratch code: `code_auditC/`.

| Item | Verdict | Novelty |
|---|---|---|
| Lemma 1 (packing (P$_a$) for $a>\frac1{p-1}$) with Corollary 2 | VALID | NEW AS FAR AS WE CAN TELL |
| §2–§3 chain: Prop. 2.1, Lemma 3.1, Props. 3.2, 3.3 (corrected Dubins count), 3.4 | VALID WITH FIXES (F1, cosmetic) | routine techniques, new combination |
| M2 (Theorem 3: (B1)+(B3)+(B5) ⇒ (LT_p)) | VALID | NEW AS FAR AS WE CAN TELL |
| Theorem 4 (copied list ⇔ uniform estimate, all $1<p<\infty$; duality for $p<2$) | VALID, conditional only on Theorem C (VERIFIED) and M1 (VERIFIED) | NEW AS FAR AS WE CAN TELL |
| Threshold claim (Remark 3) | VALID | new model computation |

Fix F1 (minor): in Prop. 2.1 step 1 replace $I_\pm$ by $I_\mp$ in both formulas ($P(I_-\mid I)=\frac12(1+\frac{q_I}2)$, increment
$+\frac12\Delta_Iv$ on $I_-$). The drift $\frac14\Delta_Iv\,q_I$ and everything downstream are unchanged.

Literature conflict: Theorem 4 contradicts no proved statement found. It contradicts, read literally, the unproved sentence [NTV, p. 911]
and its relay [AST, Remark 2]. Nazarov's example (as stated in Vuorinen 2016, §4) concerns a single multiplier with single-operator
testing; [AST] concerns the Hilbert transform; Lai–Treil §3 a free-symbol paraproduct. The AST mechanism transplanted to the family
violates (B3) and maximal testing.

Killer duty: no counterexample. AST transplant, Lai–Treil §3, the explicit square-function counterexample of a 2019 note
(arXiv 1711.07114, §5.2; it violates (B3), (B5) and (MS) while (B1), (B2), (B4) stay bounded), free-depth spines and adversarial searches
(8 values of $p$, depths 8–12) all fail. In the searches $C_{LT}^{(p-2)/(2p)}/(C_{B1}^{1/p}+C_{B3}^{1/p'}+C_{B5}^{1/p'})\le1.26$, with no growth in depth.

Novelty: the $p=2$ case [NTV] and the two-weight dyadic square function for $p\ne2$ (Lai–Treil; Vuorinen 2017) are KNOWN. No
characterization of the uniform family for $p\ne2$ by the copied list was found. Theorem C is PARTLY KNOWN (assembled from published
theorems). Theorem 4 is NEW AS FAR AS WE CAN TELL and runs against the 1999 expectation; an expert's independent reading is recommended
before any public claim.

## Blind reconstruction C (M2), level 1 (bc-19420486…, `blind_reconstruction_C.md`), finished 2026-12-07 04:58 PT — recorded by the coordinator
**VALID**: C_LT ≤ Φ_p(C_B1, C_B3, C_B5) for every p > 2, with Φ_p explicit, by an independent route (r = p/(p−2)): (1) maximal testing
∫_J (M_J v)^{p′} w ≲ v(J) from (B1), (B3), (B5) (under the w-measure, (B5) bounds the drift of ⟨v⟩_I and (B3) its martingale part, by Doob and
Burkholder); (2) a Carleson estimate with the potential ⟨v⟩^{1+2/p}⟨w⟩^{2−2/p} ≤ C_B1^{2/p}⟨v⟩, bounding Σ_{I⊆J} q_I²⟨v⟩_I^{1+2/p}⟨w⟩_I^{2−2/p}|I| ≲ v(J)
(the negative mixed term by Hölder between (B5) and step 1); (3) a bootstrap: expanding the r-th power and Hölder give C_LT ≤ ((r/4)K)^r.
Numerics (evidence): no violation. Coordinator's comparison: a different route from constructor C (packing via Y-coronas and Dubins), sharing
the maximal-testing step with constructor B and the blind reconstruction of M1.

## Coordinator's conclusion (2026-12-07 04:58 PT)
- **M2 VERIFIED** (hostile C VALID; blind C VALID). With Theorem C and M1 (VERIFIED): **N004 SOLVED — answer YES**: for every 1 < p < ∞ the uniform
  two-weight estimate sup_σ ‖T_σ(·w)‖_{L^p(w)→L^p(v)} < ∞ for the Haar multiplier family is equivalent to the copied list — joint A_p, the two
  square-function testing conditions and the two T₀ testing conditions (equivalently, the Sawyer-type testing conditions (a_p)), with
  𝔑 ≈_p C_{B1}^{1/p} + C_{B2}^{1/p} + C_{B3}^{1/p′} + C_{B4}^{1/p} + C_{B5}^{1/p′} (p < 2 by duality).
- This contradicts the unproved sentence of NTV (1999, p. 911), repeated without proof in AST (2025); the published counterexamples concern a
  single multiplier (Nazarov, via Vuorinen 2016), the Hilbert transform (AST) or paraproducts (Lai–Treil), not the uniform family. Novelty: new as
  far as we can tell. The hostile auditor recommends an expert reading before any public claim; the final report will say so.


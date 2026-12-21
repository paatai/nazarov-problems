# AUDIT — factory-moments (P047-Q2 / N186)

## Claims under audit (constructor A, finished 2026-12-08 07:37 PT; `constructor_A.md`)
Uniform version (U_α) in HNP's model vs the Besov condition (B_α) Σ k^{2α−1}E_k(f) < ∞ (the openness block's suggested characterisation). Theorem A:
(B_α) ⇒ (U_α) with an explicit uniform tail (modest; in Taylor's convention it follows from his construction). Theorem B: for every α > 0 a sum of separated
bumps has (U_α) and E_k ≍ k^{−2α}, so (B_α) is not necessary. Proposition C (0 < α < 1): the cusp ½ + c|x−½|^{2α} has E_k ≍ k^{−2α} but is not in (U_α)
(via Lorentz's inequality). Corollary C1: (U_α) is not characterised by any monotone or ≍-invariant condition on (E_k(f)). Conjecture D (a local
characterisation) open; the cusp for α ≥ 1 open.

## Launched (2026-12-08 07:38 PT)
- Hostile audit (all claims + literature): bc-9d4779be… → `audit_hostile.md`.
- Blind reconstruction, level 1 (I1 = Thm A, I2 = Thm B, I3 = Prop. C, I4 = Cor. C1): bc-f48238bb… → `blind_reconstruction.md`.

## Hostile audit (bc-9d4779be…, `audit_hostile.md`), finished 2026-12-08 08:18 PT — recorded by the coordinator
**Overall VALID WITH FIXES** (eight minor, fully specified fixes; none changes a statement). VALID: the [BF] toolbox, Lemma 0.1, Proposition A0, Lemma A1,
**Theorem A**, **Theorem B (a), (b)**, **Proposition C (a)–(c)** (HNP Result 11 applied correctly; a short elementary replacement, checked by LP, needing the
tail bound only near ½, is given in the report), **Corollary C1**. VALID WITH FIXES: §1 reformulation (one-line monotonicity remark); Lemma B1 (one symbol
used for two families of constants); remarks on Theorems A and B (Theorem A's novelty statement and a missing citation); §6 (wording); §7 (the weight exponent
in (L_α) and Conjecture D fixed at 2q+2). Novelty: Theorem A follows routinely from Taylor's mixture construction (in his counting and in HNP's); Theorem B,
Proposition C(b)/(c) and Corollary C1 appear NEW (nothing on α-th moments found in works citing HNP or Nacu–Peres, arXiv, web).
Status: hostile passed.

## Blind reconstruction, level 1 (bc-f48238bb…, `blind_reconstruction.md`), finished 2026-12-08 08:24 PT — recorded by the coordinator
All four claims **VALID** with complete own proofs; no statement changed: I1 (Theorem A; via a new bound on Bernstein coefficients at degree n ≥ 4m² and
constant gaps at dyadic degrees), I2 (Theorem B; explicit sum of separated polynomial bumps of height ≍ w^{2α} at degree ≍ w^{−2}, "dilated-max" majorants,
inverse estimate E_k ≳ k^{−2α}), I3 (Proposition C; the obstruction h_n″ ≲ n^{1−α} at the cusp forces P_{1/2}(N > n) ≳ n^{−α}; two proofs of the key lemma, one via
Lorentz's inequality, one elementary), I4 (Corollary C1; even at k = 0).

## Coordinator's verdict (2026-12-08 08:24 PT)
**VERIFIED (hostile audit + blind reconstruction): Theorem A** ((B_α) ⇒ (U_α); routine from Taylor's construction), **Theorem B** (a sum of separated bumps is in
(U_α) with E_k ≍ k^{−2α}: (B_α) is not necessary), **Proposition C** (0 < α < 1: the cusp ½ + c|x−½|^{2α} has E_k ≍ k^{−2α} but is not in (U_α)), **Corollary C1**
((U_α) is not characterised by any monotone or ≍-invariant condition on (E_k(f))). Fixes: the eight minor fixes of the hostile audit. **N186 PARTIAL**: Conjecture D
(a local characterisation) and the cusp for α ≥ 1 open.


## Continuation run (2026-12-20/21): constructor B (tilt inequality), `constructor_B.md`
Claims (coordinator, 2026-12-20 ~19:30 PT): Lemma 1 (positive pieces), Lemma 2 (Jensen in the logistic tilt), **Theorem 3 (tilt
inequality)** |∫f(x_v)dμ(v) − f(x0)| ≤ P_{x0}(N > n) + (σ²/8)E_{x0}[N; N ≤ n] for every factory, x0, n and mean-zero μ of variance σ²
(x_v the logistic shift), Corollary 4 (local linear approximation error ≤ 6B), Corollaries 5–6 (pointwise and uniform necessary
conditions for 0 < α < 1), Corollary 7 (the even and odd cusps fail (P_α), 0 < α < 1), Corollary 8, Corollary 9 (the "only if" half of
Conjecture D on compact subintervals, 0 < α < 1), Corollary 10 (sup_p E_p N = K < ∞ ⇒ |Δ²_vΦ| ≤ Kv²/4 and Φ ∈ C^{1,1} in the
logistic variable), Remark (the kink is critical at α = 1/2).

### Blind reconstruction B, level 1 (bc-ed386823, `blind_reconstruction_B.md`), finished 2026-12-20 19:48 PT
All six statements given (I1 = Theorem 3, I2 = Corollary 4, I3 = dyadic sum (Corollaries 5–6), I4 = Corollary 7 (both cusps),
I5 = Corollary 9 (a), (b), I6 = Corollary 10) **VALID** with independent proofs (I1 in the sharper form E_{x0}[1 − e^{−Nσ²/8}]); no statement
changed; numerics 0 violations. Blindness respected (did not open constructor_B, the hostile audit or its code).

### Hostile audit B (bc-d2dec446, `audit_hostile_B.md`), finished 2026-12-20 20:01 PT
**Overall VALID WITH FIXES; no mathematical error.** VALID: Lemmas 1–2, Theorem 3, Corollaries 4, 5, 6, 8. VALID WITH FIXES: Corollary 7
(wording: it settles whether the cusp satisfies (P_α), not the characterization; say why f_0 is a factory function (Keane–O'Brien);
credit [L], [TT]); Corollary 9 ((a), (b) true; full proof supplied in §8 of the audit; only Δ_{2^l}(p) ≤ σ_l is needed; bookkeeping slip
in (iii); endpoints not covered); Corollary 10 (the C^{1,1} step needs the semiconvexity argument, as in blind B Lemma 6.1; comparison
wording with HNP and Nacu–Peres); Remark (HNP Theorem 8 needs f Lipschitz on [0,1] with values in (0,1); the factory depends on α).
Numerics: 20,900 exact cases on 19 factories, 0 failures.
**Novelty: largely anticipated.** [L] = C. D. Long, "Stopping-time moments of Bernoulli factories", Hexagon preprint 2612.01357v1
(12 Dec 2026; the record declares primarily AI-generated text, human understanding of some parts, independent review pending;
unrefereed). It responds to this project's 8 Dec manuscript and claims: Thm 2.1 (pointwise necessary condition for every α > 0;
cusp fails at every non-integer α, including the kink and α ≥ 1), Prop 2.4 (necessity half of Conjecture D for α < 1 on the closed
interval), Thm 2.2 (necessity fails for α ≥ 1), Thm 2.5 / Prop 2.7 (sufficiency fails for every α > 0), Prop 2.8 (f_0/f_1 separation for
every α > 0), and in its abstract a characterization of the attainable moment budgets "through inequalities on finitely many target
values". [TT] (Lean archive, Oct 2026) contains Corollary 7 for 2α ∉ ℕ. Not anticipated: Theorem 3, Corollary 4, Lemma 2 in its general
mean-zero form, and the explicit second-difference inequality of Corollary 10.

## Coordinator's verdict (2026-12-20 20:09 PT)
**VERIFIED (hostile audit + blind reconstruction), with the audit's fixes:** Theorem 3 (tilt inequality) and Corollary 4; Corollaries
5–9 for 0 < α < 1 (pointwise necessary condition; uniform version; both cusps fail (P_α) at 1/2, which answers the sheet's item
"(P) for the cusp with 0 < α < 1"; (P) not characterized by the numbers E_k; the "only if" half of Conjecture D on [δ, 1−δ]);
Corollary 10 (|Φ(θ+v) + Φ(θ−v) − 2Φ(θ)| ≤ v²E_xN/4; sup_p E_pN = K ⇒ Lip(Φ′) ≤ K/4); the kink Remark.
**Credit:** Corollaries 5–9, the kink Remark and the qualitative part of Corollary 10 are anticipated, in stronger forms, by the claims
of [L] (12 Dec 2026), and Corollary 7 for 2α ≠ 1 by [TT]; our proofs are independent. New as far as we can tell: the tilt inequality
(Theorem 3, Corollary 4) and the explicit second-difference bound.
**Status consequences.** Literature status of N186: PARTIALLY SOLVED → UNCLEAR ([L] claims the remaining items and a
characterization; AI-generated, unrefereed; policy of 2026-12-05). Disk stays half (our verified partial results). Under the policy
the attack on N186 stops: constructors C (bc-1e268f7f, [TT] general-order proof) and D (bc-34046d64, sufficiency) were told at
20:09 PT to write up what they have and stop; their files are recorded as unaudited. Issue #1: verdict unchanged (`ISSUE1_VERDICT.md`).

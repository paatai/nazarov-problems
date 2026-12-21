# AUDIT — nodal-concentration-bf (P100-Q3 / N095)

## Claims under audit (constructor A, finished 2026-12-08 09:34 PT; `constructor_A.md`)
Theorem 1: for F = q∗W on ℝ² with (W1)–(W3) (incl. Bargmann–Fock), P{N_S(R;F) < (ν−ε)vol S(R)} ≤ 2e^{−c vol S(R)} — lower tail at speed R² (previously
e^{−c₀R} / e^{−γR} for every γ for Bargmann–Fock). Proposition 5: speed R² optimal for Bargmann–Fock (P{N_S = 0} ≥ e^{−CR²}). Proposition 6: for finite-range
fields an upper tail at speed R² forces an exponential one-box tail. Theorem 2 (upper tail) conditional on Lemma U (joint exponential moments of unit-box counts).

## Launched (2026-12-08 09:35 PT)
- Hostile audit (all claims + literature): bc-7fdc70af… → `audit_hostile.md`.
- Blind reconstruction, level 1 (L1 = Thm 1, L2 = Prop. 5, L3 = Prop. 6): bc-48699b97… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-48699b97…, `blind_reconstruction.md`), finished 2026-12-08 09:54 PT — recorded by the coordinator
All three claims **VALID** with complete own proofs; no statement changed. L1 (Theorem 1): VALID (order of choices: δ before the truncation radius r, legitimate
because the instability bound is uniform in r; only the sup norm of the remainder is needed; β > 2 is used once, in the Borell–TIS step bounding the number of
boxes where the remainder is large). L2 (Proposition 5): VALID (Pitt's association + a Steiner-formula count; p₀ ≈ 0.204 numerically; "speed R² optimal"
needs ε < ν). L3 (Proposition 6): VALID (components contained in the box; the hypothesis is needed for one ε only).
Status: blind passed.

## Hostile audit (bc-7fdc70af…, `audit_hostile.md`), finished 2026-12-08 09:56 PT — recorded by the coordinator
**Overall VALID WITH FIXES** (minor; none changes a statement). Lemma 2 (tube/stability) VALID (injectivity, hypotheses (a)/(b), containment); Lemma 4 VALID — no
independence is used or needed: Borell–TIS for a single Gaussian supremum, using only summable covariance decay (β > 2); Lemma 1 needs a fix (the gradient bound
applies a Sobolev fact to a function only C¹ under (W1); repaired by Morrey's W^{1,4} inequality); Theorem 1 VALID WITH FIXES (Lemma 1; one measurability line) —
no hidden dependence between tiles, no mismatch with the NS constant (ν(F_r) never used); Proposition 5 VALID (Pitt's hypothesis holds; Cameron–Martin
correct); Proposition 6 VALID WITH FIX; Theorem 2 correctly labelled conditional. Novelty: NEW AS FAR AS WE CAN TELL; credit Basu–Dembo–Feldheim–Zeitouni: the
mechanism is their one-dimensional lower-tail argument transferred to the plane.

## Coordinator's verdict (2026-12-08 09:56 PT)
**VERIFIED (hostile audit + blind reconstruction): Theorem 1** (lower tail at speed R² for the planar nodal component count of F = q∗W with (W1)–(W3), incl.
Bargmann–Fock; with the Lemma 1 repair), **Proposition 5** (speed R² optimal for Bargmann–Fock, ε < ν), **Proposition 6** (finite-range fields: an upper tail at
speed R² forces an exponential one-box tail). Theorem 2 (upper tail) conditional on Lemma U. Credit Basu–Dembo–Feldheim–Zeitouni for the mechanism. **N095 PARTIAL**:
the upper tail (Lemma U) and the tame non-eigenfunction ensembles on manifolds remain open.


## Hostile audit B of constructor B (2026-12-20 22:39 PT)
Auditor: `audit_hostile_B.md`, independent code in `code_hostile_B/` (7 checks pass). Audited `constructor_B.md` at d2e3d5ae
(md5 2df879f5…, 454 lines).

**Verdict: no counterexample, no fatal gap.**
- VALID WITH FIXES (bookkeeping and wording only):
  - Theorem B: speed-R upper tail for the Bargmann–Fock component count (F3, F4, F5).
  - Corollary B1: two-sided concentration at speed R (F6).
  - Theorem B′: speed-R² upper tail for components of diameter ≥ δ (F2, F3, F4, F8).
- VALID: (B1)–(B10), Proposition 3.1 ((LB2) refuted), Lemma T, Propositions E and J, Corollary E′, Lemmas C, H, H′ and S,
  Corollary B′1, Proposition 10.1, Theorem 10.2, Proposition 10.3, (E1).
- INCORRECT AS STATED, though no proof is affected (F1). The §10 ordering of the missing statements is wrong. By Theorem
  10.2 the chain is (U-flat) ⇒ (MEP_joint) ⇒ (OBT) ⇒ (U). So (OBT) is the weakest sufficient missing statement, not
  (MEP_joint).
- NEEDS CREDIT (F7): Basu–Dembo–Feldheim–Zeitouni (Proposition E mechanism); the Kostlan rarefaction literature (Lemma T,
  Proposition J).
- F2: Theorem B′ bounds P{N^{≥δ} > (ν+ε)vol} with ν the constant of all components. It is not concentration of N^{≥δ} about
  its own mean.

**Novelty.**
- Theorem B appears new: no exponential or stretched-exponential upper tail at any speed was known for this field. The best
  prior result is McAuley 2026, Corollary 2.5 (superpolynomial).
- Corollary B1 appears to be the first two-sided speed-R concentration for a planar non-eigenfunction field.
- Theorem B′ appears new.

**Sheet:** N095 stays half: (a) asks for speed R² in both tails. Suggested wording is in the auditor's report.

Fixes F1–F9 were sent to constructor B for version 2. The blind reconstruction of B is in flight.

## Blind reconstruction B (2026-12-20 22:44 PT)
Blind reconstructor: `blind_reconstruction_B.md` (743 lines), code in `code_blind_B/`. The verdicts rest on independent proofs.
- **R1 VALID:** (LB2) is false, already for polynomials. The blind proves a corrected substitute:
  N(u; int U) ≤ E_η(u;U) + 2(d+1)², with d ≤ C(1 + log⁺(M₂/η)).
- **R2 VALID:** upper tail at speed R for the Bargmann–Fock field, unconditional. The blind's own route uses joint
  stretched-exponential tails of T_i on separated boxes and exponential moments of the edge zeros. A large-deviation cost
  e^{−c√t}, with t of order R², limits the speed to R.
- **R3 VALID:** two-sided concentration at speed R.
- **R4 VALID:** components of diameter ≥ δ, at speed R².
- **R5 VALID:** (MEP_joint(c₁)) ⇒ the upper tail at speed R².

Literature: nothing proves R2–R4 or any exponential upper tail for the planar Bargmann–Fock field.

## Coordinator's verdict on constructor B (2026-12-20 22:44 PT)
**VERIFIED (hostile audit B + blind reconstruction B):**
- Theorem B: P{N_S(R;F) > (ν+ε)vol S(R)} ≤ Ce^{−cR} for the Bargmann–Fock field, unconditionally.
- Corollary B1: two-sided concentration at speed R.
- Theorem B′: P{N^{≥δ}_S(R;F) > (ν+ε)vol S(R)} ≤ Ce^{−c vol S(R)}. Here ν is the constant of ALL components, so this is
  not concentration of N^{≥δ} about its own mean (audit F2).
- Proposition 3.1: (LB2) false.
- The conditional statement (MEP_joint) ⇒ speed-R² upper tail.

New as far as we can tell (both checks). The best previous upper bound was super-polynomial (McAuley 2026, Corollary 2.5).

**N095 stays half (stronger).** Part (a) asks for speed R² in both tails; the upper tail at speed R² remains open. Sheet
items (5)–(7) added, with the credits of audit F6–F7. Constructor B version 2 (wording, credits, the F1 order of the
missing statements) is in progress; the sheet uses only statements verified by both checks.

## Constructor B version 2 confirmed (2026-12-20 23:10 PT)
The auditor appended §15 "Confirmation of version 2" to `audit_hostile_B.md` (md5 c2a5ffb0…, 472 lines).

- **CONFIRMED for the mathematics.**
  - F1–F9 are applied correctly. F4 goes further than asked: outer probability is used for C and E_η too.
  - The parameter order and the conditions M ≥ max(ηs², M_0) and |J+| ≥ p_1²/(ηs²) of §8 check out, as do §9 and Theorem 10.2.
- **Two citation errors in the credit text.** Both come from the audit's own F7 wording; neither changes any verdict.
  - E1: Diatta–Lerario's Theorem 8 is proved by projecting onto polynomials of degree L = (α/c)^{1/n}d, not of degree
    O(√(d log d)); the latter is their Theorem A.
  - E2: the low-degree mechanism is Diatta–Lerario's Theorem 8 and Ancona's Theorem 1.5. Gayet–Welschinger's Theorem 1, the
    first exponential rarefaction result, uses laminar currents, and Ancona stresses after his Theorem 1.3 that his
    techniques differ.
  - The coordinator checked both against the arXiv sources: arXiv:1812.10137, the `thm` counter gives Theorem 8; arXiv:2009.11951,
    Theorems 1.3 and 1.5.
- **The N095 sheet sentence was corrected accordingly** ("follows the mechanism of Diatta–Lerario [Theorem 8 of the arXiv
  version] and Ancona [Theorem 1.5] … which began with Gayet–Welschinger [Theorem 1] (proved by other means)") and the PDF was
  rebuilt.

# AUDIT — heat-smoothing-real (P125-Q2 / N213, Mendel–Naor heat smoothing, real case)

Curated by Paata Ivanisvili.

## Claims under audit (constructor A, finished 2026-12-09 11:18 PT; `constructor_A.md`, 505 lines)
Constant-one form NOT proved. [proved]: Theorem 0.3 ((W) ⟹ (C2) via sectoriality: ‖Δf‖_p ≥ a‖f‖_p on a Δ-invariant V gives ‖e^(−tΔ)f‖_p ≤ C_p e^(−κ_p a t)‖f‖_p);
Lemma 3.1 (reflection f = w_[n] g: tails of level n−k ↔ degree ≤ k, Δ ↔ n − Δ); Lemma 3.8 (Clarkson splitting ‖Δg‖_p^r + ‖(n−Δ)g‖_p^r ≤ n^r‖g‖_p^r,
r = max(p, p′)); Theorem 3.9 ((W) ⟹ constant-one form with λ = n − (n^r − a^r)^(1/r)); Corollary 3.10 (for d ≥ θn: (W) ⟺ (C1) ⟺ (C2) ⟺ ‖Δg‖_p ≤ (1−c)n‖g‖_p
on degree ≤ (1−θ)n); Theorems 3.2–3.4 (top tails: K_p^(n−d) e^(−dt); (C1) with c = 1/2 for n − d ≤ (n/20)^(1/α_p); any Banach space 2^(n−d) e^(−dt) and
n − d ≤ √(n/2)); Remark 3.4′ (L^∞ Bernstein constant ≥ n − 1/4 − o(1) for k ≈ (π/2)√n); Theorem 3.5 (narrow spectrum, any Banach space, T_m(3) e^(−dt/2));
Prop. 2.1 / Cor. 2.2 / Prop. 2.3 (large time; β_p ≤ K_p; the L^p → L² barrier); Corollaries 3.6 (juntas), 3.7 (conditional on linear Bernstein–Markov).
[numerical]: no counterexample for n ≤ 12; symmetric worst case d ≍ n, W_6/d ≈ 0.367 at n = 1600. Missing lemma (L1): ‖Δg‖_p ≤ (1−c)n‖g‖_p for deg g ≤ εn.

## Launched (2026-12-09 11:20 PT)
- Hostile audit A: bc-25f27528… → `audit_hostile_A.md`.
- Blind reconstruction A, level 1 (R1 = Thm 0.3, R2 = Lemma 3.8, R3 = Thm 3.9 / Cor. 3.10, R4 = Thm 3.2, R5 = Thm 3.3, R6 = Thm 3.4, R7 = Thm 3.5,
  R8 = Remark 3.4′, R9 = the L^p → L² barrier): bc-3f3261ea… → `blind_reconstruction_A.md`.

## Blind reconstruction A (bc-3f3261ea…), finished 2026-12-09 11:44 PT — recorded by the coordinator
R1–R9 reconstructed, none false; R1–R7 and R9 proved as stated. R1: the claimed κ_p and C_p come out exactly with Stein's sector angle
π·min(1/p, 1/p′) (Stein 1970, Ch. III, Thm 1); the sharper Liskevich–Perelmuter angle gives better constants; a real V needs a complexification step.
R3: (W) with c′ gives (C1) with c = θ^(−1)[1 − (1 − (c′θ)^r)^(1/r)] ≥ c′^r θ^(r−1)/r; all four statements equivalent. R8: true in a stronger form — the
L^∞ Bernstein supremum on degree ≤ k equals n once k ≥ π/(2 arcsin n^(−1/2)) (< (π/2)√n); the literal "(1+o(1))" reading with a negative o(1) is supported
only numerically (exact LP: the supremum equals n already for k ≥ ≈1.31√n at n = 8100). R9 holds for every ρ > √(p−1).

## Hostile audit A (bc-25f27528…), finished 2026-12-09 11:49 PT — recorded by the coordinator
No fatal, no serious finding. VALID: Lemmas 3.1, 3.8; Theorems 3.2–3.5, 3.9; Remark 3.10(5); §2; Corollaries 3.6–3.7. VALID WITH FIXES (minor):
- M1 (Thm 0.3): (W) is assumed for real f but the resolvent argument needs complex u ∈ V_ℂ — transfer by averaging |Re(e^(−iφ)w)|^p (exact fix given);
  simpler alternative proof: Stein's sector + Cauchy's formula on the disc of radius t·sin ω_p give ‖tΔe^(−tΔ)‖ ≤ 1/sin ω_p, so (W) on real functions gives
  ‖e^(−tΔ)|_V‖ ≤ 1/2 at t = 2/(a sin ω_p), hence (C2) with C = 2, c = (ln 2/2)(sin ω_p) c′ (p = 6: 0.173c′, better than 0.129c′).
- M2: rename the Stein angle ω_p (notation clash with EI's θ_p and with θ in Cor. 3.10).
- M3 (Cor. 3.10): the intermediate inequality λ ≥ (c′θn)^r/(rn^(r−1)) ≥ c′^r θ^(r−1) d/r is false when d > θn; the stated constant holds via
  λ ≥ (c′d)^r/(rn^(r−1)) = (c′^r/r)(d/n)^(r−1) d ≥ (c′^r θ^(r−1)/r) d.
- M4 (Cor. 3.10): "inside juntas" — apply with n replaced by m and w_[n] by w_J (w_[n] does not preserve juntas); symmetric functions are fine.
- M5 (Remark 3.4′): add the small-k half of "≍ min(k², n)" (Δg(1) ≥ (2/3)k² for k ≤ √n); tag the L^p sentence as numerical and the strategy sentence as heuristic.
- M6 (§5, §7): wording of "certified" and of an unjustified error bound; row (400, 128) prints 0.39774 (rounded up).
Upgrade (rigorous, exact rational arithmetic, `code_hostile_A/exact_p6_check.py`, `exact_p6_poincare.py`): for p = 6, symmetric tail functions give
W_6(n,d)/d ≤ 0.367219 at (1600, 512), so **no c′ > 0.3673 works in (W) at p = 6**; and E[(ΔF)F⁵]/(d E F⁶) = 0.361404 < 10/26 at (800, 128), so **(C1) with the
Heilman–Mossel–Oleszkiewicz degree-one rate 10/26 fails at p = 6**. The p = 1.25 bounds stay numerical.
Novelty: Thm 0.3 KNOWN IN SUBSTANCE (sectorial operators with bounded inverse: Pazy Thms 2.5.2, 2.6.13); Lemma 3.1 KNOWN; Lemma 3.8, Thm 3.9, Cor. 3.10,
Remark 3.10(5), Remark 3.4′ NEW AS FAR AS WE CAN TELL (elementary); Thms 3.2–3.4 new as statements (immediate from IN Cor. 1.3 / EI + Lemma 3.1); Thm 3.5
statement new, technique EI's; §2 KNOWN / KNOWN IN SUBSTANCE; p = 6 certificates new.

## Coordinator's verdict (2026-12-09 11:51 PT)
**VERIFIED (hostile audit + blind reconstruction, level 1):**
- the weak form and the semigroup form of the conjecture are equivalent (Thm 0.3; KNOWN IN SUBSTANCE — analytic semigroup theory; state it with the
  hostile's real-function proof (C = 2) or with the complexification fix M1);
- the splitting inequality (Lemma 3.8) and, through the reflection f = w_[n] g, Theorem 3.9 and Corollary 3.10: for tails of level d ≥ θn, the weak form, the
  constant-one form, the semigroup form and the dimension-dependent Bernstein inequality ‖Δg‖_p ≤ (1−c)n‖g‖_p on degree ≤ (1−θ)n are equivalent, with
  c ≥ c′^r θ^(r−1)/r (fix M3; juntas per M4; symmetric functions included) — NEW AS FAR AS WE CAN TELL, elementary;
- top tails (Thms 3.2–3.4): sharp rate e^(−dt) with C = K_p^(n−d); constant one for n − d ≤ (n/20)^(1/α_p); any Banach space with 2^(n−d), and constant one for
  n − d ≤ √(n/2); in L^∞ the Bernstein constant on degree ≤ k equals n for k ≥ π/(2 arcsin n^(−1/2)) (blind's form of Remark 3.4′), so this route stops at
  n − d ≍ √n;
- narrow spectrum in any Banach space, T_m(3) e^(−dt/2) (Thm 3.5; statement new, technique EI's);
- certified (exact rational arithmetic, hostile audit; a finite computation, not blind-reconstructed): at p = 6 the best constant in the weak form is ≤ 0.3673,
  and the constant-one form fails with the degree-one rate 10/26.
Apply M1–M6. **N213 → PARTIAL (modest).** The conjecture, its weak form and the constant-one form remain open for every p ≠ 2; the smallest missing lemma is
‖Δg‖_p ≤ (1−c)n‖g‖_p for deg g ≤ εn (equivalent to the conjecture for d ≥ (1−ε)n). Paper: `paper/heat-smoothing-real/` (version 1).

## Second pass (constructor B, finished 2026-12-10 04:04 PT; `constructor_B.md`, 356 lines, md5 b4609873e896a6004eb96dfd06a7b693) — UNAUDITED
Claims: **Theorem 2.3 (power trick)**: for p = 2m, m odd, every real or complex g of degree ≤ k on {−1,1}^n: Σ_i‖D_ig‖_p^p ≤ min{mk, n}‖g‖_p^p (Lemma 2.1
|a^m − b^m| ≥ 2^{1−m}|a − b|^m and deg g^m ≤ mk); **Corollary 2.4: Problem prob:L1 (hence prob:sym) at p ∈ {6, 10, 14, …}**, any ε < 2/p, c = 1 − (pε/2)^{1/p};
Corollary 3.1: (W), (C1), (C2) for real tails of level d > (1 − 2/p)n at these p; **Proposition 3.2 (transfer)**: prob:L1 / prob:sym at q ⟹ at mq for every odd m
(Clarkson), so (1, 3] suffices; Lemma 7.1 (localization of the L^p mass of degree-k polynomials to |Σx_i| ≲ √(kn)); Proposition 4.2 (Conjecture 4.1 ⟹ (W), (C1)).
[numerical] Conjecture 4.1 (Σ_i‖D_ig‖_p^p ≤ k‖g‖_p^p, p ≥ 2); symmetric ratios scale as 0.61√(k/n). Open: the local discrete Freud inequality (L2)_p for p ∈ (1, 3].
Novelty only checked by two quick searches (closest: the L^∞ version of Filmus–Hatami–Keller–Lifshitz 2016).

## Launched (2026-12-10 04:10 PT)
- Hostile audit B (bc-9a06dd92…) → `audit_hostile_B.md` (code in `code_hostile_B/`).
- Blind reconstruction B, level 1 (`blind_statements_B.md`: R1 power trick, R2 prob:L1 at p ∈ 4ℕ+2, R3 top tails, R4 transfer, R5 localization; bc-eecd1b9a…)
  → `blind_reconstruction_B.md` (code in `code_blind_B/`).

## Blind reconstruction B (bc-eecd1b9a…, `blind_reconstruction_B.md`), finished 2026-12-10 04:21 PT — recorded by the coordinator
**R1–R5 all PROVED at level 1, no extra hypotheses, exactly the stated constants; no discrepancy.** R1 (power trick): |D_i(g^m)| ≥ |D_ig|^m pointwise for odd m (the
only use of m odd), deg g^m ≤ mk, so Σ_i‖D_ig‖_p^p ≤ Σ_S|S|\hat{(g^m)}(S)² ≤ min{mk, n}‖g‖_p^p; complex g by rotation averaging; the Δ bound by the triangle inequality
and Hölder. R2 (prob:L1 at p ∈ 4ℕ+2) immediate, c = 1 − (mε)^{1/p}. R4 (transfer): Clarkson one coordinate at a time, Jensen, Σ_iE_ih = nh − Δh, applied to h = g^m
(the hypothesis is needed only for that h). R3 (top tails): R1 plus the reflection f = w_[n]g. R5 (localization): Hölder, Bonami, Hoeffding (interpolation L^p–L^4 for
p < 2; the factor 2 improves to √2 for p ≥ 2). Numerics: n ≤ 10, p = 6, 10, real and complex g: nothing exceeds min{mk, n}; the largest ratio is exactly k
(characters), also at p = 3, 4, 8, so mk looks non-sharp (consistent with the constructor's Conjecture 4.1). Awaiting hostile B before the verdict.

## Hostile audit B (bc-9a06dd92…, `audit_hostile_B.md`), finished 2026-12-10 04:39 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal or serious finding; one moderate finding (literature).** VALID: Lemmas 2.1, 2.2, (2.1), **Theorem 2.3** (real and complex),
**Corollary 2.4**, Proposition 4.2, the second variation, §6, Lemma 7.1, (L2) ⟹ prob:sym. Corollary 3.1 VALID WITH FIXES (the summaries say (W), (C1) hold for all
tails of level d > (1 − 2/p)n, but the constant tends to 0 there; what is proved: for each θ > 1 − 2/p, on d ≥ θn). Proposition 3.2 VALID WITH FIXES (Remark (iv)
cites step (c), not (b)). Minor: Lemma 2.1's equality case also a = b; Lemma 7.1 is informative only for ε < b_p/(2a_p); 'r_Δ/n ≤ 0.80' → '≤ 0.802'. Numerics:
exact enumerations (up to 43 million vectors) and adversarial searches up to n = 10: no counterexample; Conjecture 4.1's maximum is exactly 1, at characters;
symmetric tables reproduced to 3–4 digits. Novelty: Theorem 2.3 NEW AS FAR AS WE CAN TELL on the cube (the device g ↦ g^{p/2} appears for continuous product
spaces in Kosov, arXiv:2606.13575, 2026); Corollaries 2.4, 3.1 and Proposition 3.2 NEW AFAWCT, modest. Literature (moderate): Heilman–Ivanisvili, 'Markov–Bernstein
inequalities and heat smoothing below L²' (note of 18 Nov 2026, not journal-refereed, proofs not checked) claims that for 1 < p < 2 the dimension-free
Markov–Bernstein inequalities and the conjecture fail on the cube (examples with d/n → 0), even for real functions; prob:L1, prob:sym and the classes d ≥ θn are
not affected, but 'open for every p ≠ 2' in NOTE.md and the paper must be revisited.

## Coordinator's verdict, second pass (2026-12-10 04:42 PT)
**VERIFIED (hostile audit B: VALID WITH FIXES; blind reconstruction B, level 1: R1–R5 proved with the stated constants).** Verified: **Theorem 2.3 (power trick)**:
for p = 2m, m odd, and every real or complex g of degree ≤ k, Σ_i‖D_ig‖_p^p ≤ min{mk, n}‖g‖_p^p; **Corollary 2.4: Problem prob:L1 (hence prob:sym) at
p ∈ {6, 10, 14, …}** for every ε < 2/p with c = 1 − (pε/2)^{1/p}; **Corollary 3.1 (corrected scope): (W), (C1), (C2) on tails of level d ≥ θn for every θ > 1 − 2/p**;
**Proposition 3.2 (transfer q → mq for odd m; so p ∈ (1, 3] decides prob:L1 / prob:sym for all p)**; Lemma 7.1 (localization); Proposition 4.2 (Conjecture 4.1
implies (W), (C1)). Fixes as listed above. Literature: the Heilman–Ivanisvili claim for 1 < p < 2 is recorded (unrefereed, unchecked); literature status stays STILL
OPEN (p > 2 open; the claim concerns 1 < p < 2 only and is not refereed). **N213 stays PARTIAL (stronger).** Paper version 2 writer launched.

## Third pass (constructor C, finished 2026-12-10 06:17 PT; `constructor_C.md`, md5 c30298c951493d5fbd98e1862128806a) — UNAUDITED; no audit commissioned
Target: Problem prob:L1 at p = 4 (and other p > 2 not reached by the power trick); fallback prob:sym. **Not proved.** Claimed [proved]: where the power trick breaks
(|D_i(g^m)| ≥ m|E_ig|^{m−1}|D_ig| for every m; for odd m the pure term (D_ig)^m also appears; for even m, D_i(g^m) vanishes where g∘σ_i = −g); the exact L⁴ identity
‖g‖₄⁴ = ‖E_ig‖₄⁴ + ‖D_ig‖₄⁴ + (3/2)‖D_i(g²)‖₂²; an antipodal reformulation for even p (prob:L1 ⟺ (AML_p): E[|g|^p N_τ] ≤ (1 − c)n E|g|^p, N_τ = number of nearly
reversing directions); prob:L1 for 'flat' g (bounded ratios of consecutive L^q norms), every p > 2; the unweighted version is false (symmetric alternating
polynomials of degree O(√n)); prob:sym reduces to a weighted Bernstein inequality for the continuous binomial weight with any constant θ < 1. [conditional] for
2 < p < 6, prob:L1 from near-optimal L²/L⁶ splittings into low-degree pieces (open). [numerical] weighted Bernstein constant ≤ 0.11 (n ≤ 200, k/n ≤ 0.2); the sharp
E[g³Δg] ≤ k E g⁴ fails for k ≥ 2. Missing lemma (AML₄) (equivalent to prob:L1 at p = 4). (The constructor removed a bytecode cache it wrote into code_B.)
Coordinator's decision (2026-12-10 06:21 PT, owner directive): modest results that do not change the status of N213 (PARTIAL (stronger)); recorded unaudited, no
audit commissioned now.

## Fourth pass (constructor D, continuation run; finished 2026-12-20 PT; `constructor_D.md`, md5 2739dd515fcc3e17ae91098b99dee4ba) — UNAUDITED; stopped by policy
Target: Problem prob:L1 at p = 4 (or any p > 2 outside {2} ∪ (4ℕ+2)). **Not proved**, no counterexample. Claimed: [numerical] for n ≤ 14 the p = 4
influence ratio never exceeds k/n; [proved] a barrier theorem (pointwise two-point inequalities plus the known Bernstein inequalities, applied to
polynomials of g, cannot prove prob:L1 at any p ∈ (2, 6)), realised by high-degree functions on cubes, and a two-block modification that also
satisfies L² Bernstein inequalities for Δ^ℓ, ℓ ≤ L. Coordinator's decision (2026-12-20 20:35 PT): the literature re-check (batch H2) moved
N213 to UNCLEAR (an AI-produced note claims failure for 1 < p < 2; a primarily AI-generated preprint claims an almost linear rate for p ≥ 2), so
under the project's policy the attack stopped and the constructor wrote up; recorded unaudited, no audit commissioned. The disk stays half (our
verified partial results of the first and second passes are unchanged).

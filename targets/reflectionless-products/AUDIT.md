# AUDIT — reflectionless-products (P111-Q2 / N060)

Framing (from NOTE §1): JNRT (TeX l. 514) list examples (m_d, one hyperplane, equally spaced hyperplanes with equal weights) and call a full description
"an interesting open problem"; they do not conjecture completeness. The "conjectural list" in `catalog/papers/P111.md` and `catalog/openness/B_riesz.md`
(P111-Q2) is the catalogue's inference, refuted below (to be corrected in the catalogue wording once verified).

## Claims under audit (constructor A, finished 2026-12-08 07:29 PT; `constructor_A.md`)
Theorem R (reduction of product measures m_{d−1} ⊗ ν to 1D reflectionless measures for k(t) = sign(t)|t|^{−β}, β = s−d+1); toolbox (pointwise criterion,
equilibrium equations for discrete ν, weak limits); Proposition 3.1 / Corollary 3.2 (two-weight lattices of hyperplanes are reflectionless); Theorem 3.3
(explicit non-equally-spaced 3-periodic family); Theorem 3.4 (N-periodic reflectionless configurations near the lattice form (N+1)-dimensional real-analytic
families: no finite list even among product measures); Proposition 4.1 (finite ν with ∫|t|^{1−β}dν < ∞ ⇒ single atom; product measures in a slab are a single
hyperplane); Proposition 5.1 (zero field on the support but not reflectionless); Proposition 6.3 (periodic with constant field a.e. ⇒ Lebesgue); numerical:
mixed slab + hyperplane configurations (Prop. 6.2). Open: one-sided support ⇒ single atom; full support ⇒ Lebesgue in general; gap structure.

## Launched (2026-12-08 07:31 PT)
- Hostile audit (all claims + framing + literature): bc-bedde563… → `audit_hostile.md`.
- Blind reconstruction, level 1 (H1 = Theorem R, H2 = Prop. 3.1/Cor. 3.2, H3 = Thm 3.3, H4 = Thm 3.4, H5 = Prop. 4.1, H6 = Prop. 5.1, H7 = Prop. 6.3):
  bc-9067f3a7… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-9067f3a7…, `blind_reconstruction.md`), finished 2026-12-08 07:55 PT — recorded by the coordinator
All seven claims **VALID** with complete own proofs (numerics evidence only): H1 (Theorem R; c_{d,s} correct; the other components vanish, including
interactions within one hyperplane when ν has atoms); H2 (Prop. 3.1 / Cor. 3.2); H3 (Thm 3.3); H4 (Thm 3.4; the Jacobian in the position variables has full
rank N−1; for N ≥ 3 the equally spaced members form a subspace of dimension ≤ N−1); H5 (Prop. 4.1) VALID and stronger — the hypothesis ∫|t|^{1−β}dν < ∞ is not
needed (test with bounded clamps of t; the integrand has a fixed sign); H6 (Prop. 5.1; ℓ_ν(g) = Θg(0) for every admissible g); H7 (Prop. 6.3; the extra
integrability holds automatically). Nothing corrected.
Status: blind passed.

## Hostile audit (bc-bedde563…, `audit_hostile.md`), finished 2026-12-08 08:09 PT — recorded by the coordinator
Nothing invalid; **overall VALID WITH FIXES** (wording/citation only). VALID: Lemmas 1.0–1.1′, Prop. 1.2, **Theorem R**; Lemmas 2.0–2.5, Cor. 2.3; Prop. 3.1,
Cor. 3.2; **Theorems 3.3–3.4** and Lemma 3.5 (confirmed numerically); **Props. 4.1, 5.1** (Θ matched by brute force); Lemma 6.1. VALID WITH FIXES: Cor. 3.6
(state "no finite list" precisely), Lemma 6.4 (Getoor citation correct), Prop. 6.3. Prop. 6.2 numerical only (its open statement (P) follows from Dyda 2012).
Framing: accurate if it says the catalogue's list is incomplete (JNRT conjectured nothing). Novelty: the unequal-gap periodic families are new in this
literature but elementary (a Riesz-gas convexity argument even makes Theorem 3.4 global); two-weight lattices are folklore; Props. 4.1 and 5.1 need attribution
to Jaye–Nazarov II. Note: the auditor saw the coordinator's summary of the blind reconstruction in this file only after writing its verdicts (stated in its
report).

## Coordinator's verdict (2026-12-08 08:09 PT)
**VERIFIED (hostile audit + blind reconstruction):** Theorem R (reduction of product measures to 1D reflectionless measures for sign(t)|t|^{−β}), Prop. 3.1 /
Cor. 3.2 (two-weight lattices of hyperplanes — folklore), Theorem 3.3 (explicit non-equally-spaced 3-periodic family), Theorem 3.4 + Cor. 3.6 ((N+1)-parameter
families of N-periodic configurations; no finite list even among product measures), Prop. 4.1 (finite 1D-reflectionless ν is a single atom — by the blind
reconstruction even without the moment condition; attribute the mechanism to JN II), Prop. 5.1 (zero field on the support but not reflectionless), Prop. 6.3.
The catalogue wording ("conjectural list") corrected in `catalog/papers/P111.md` and `catalog/openness/B_riesz.md`. **N060 PARTIAL (modest).**


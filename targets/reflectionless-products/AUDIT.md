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

## Second pass (constructor B, finished 2026-12-08 22:34 PT; `constructor_B.md`, md5 d28618d92f3f1b4e0d7ad4d74e733811, commit 337d10e1)
Target: Problems `prob:halfline`, `prob:mixed`, `prob:full` of the final paper. Claims: **B1** — t_+^{β/2}dt is k-reflectionless, so
(x_d)_+^{(s−d+1)/2}dm_d is reflectionless for R^s and `prob:halfline` has a negative answer (B1u: β/2 is the only reflectionless exponent among
t_+^γ); **B2** — δ_{−1} + c_β t_+^{β/2}(1/(1+t) + (2−β)/(2β))dt (c_β = sin(πβ/2)/π) is reflectionless, so `prob:mixed` has a positive answer;
**B3** — a k-reflectionless ν ≠ 0 on [0, ∞) with ∫^∞ τ^{−β}dν < ∞ is a single atom; **B4** — for every λ > 1 some κ ∈ [β, 1+β) makes the atomic
measure Σ_j λ^{−jκ}δ_{λ^{−j}} reflectionless (in ℝ^d: parallel hyperplanes accumulating at a hyperplane); **B7** — a locally finite ν of restricted
growth whose field is constant Lebesgue-a.e. is c·m_1 (Fall 2016, Thm 1.1). Conjecture B6: half-line growth o(R^{1+β/2}) forces a single atom.
- Blind reconstruction B, level 2 (bc-159c4c59…, `blind_reconstruction_B.md`, md5 20d44a6dd85403d3a85a895ef3c3211d), finished 23:05 PT, from
  `blind_statements_B.md`: R1–R5 all proved analytically, none false. The field of t_+^{β/2} is −2/(2−β) on (0, ∞); β/2 is the only reflectionless
  exponent in (−1, β); the coefficient (2−β)/(2β) in B2 is the only one that works; B3 holds without (H1); in B4, κ ∈ (β, 1+β) (κ = β never works;
  at κ = β/2 the field is constant on the atoms but B3 excludes it); B7 by Fall's theorem and by a Fourier argument. Numerics agree to 20–30 digits.
- Hostile audit B (bc-9eae1533…, `audit_hostile_B.md`, md5 3593ec3520e5049f4a0c2917b94af08a), finished 23:13 PT: no fatal error. B1 VALID (the
  passage to ℝ^d via the paper's Theorem A holds for these growing measures); B2 VALID; B3 VALID WITH FIXES (the summary overclaims that it
  "contains Theorem F"); B4 VALID (intermediate value theorem, continuity and admissibility checked; the direct pairing ≈ 10⁻²³ at κ*); B7 VALID
  (Fall's Thm 1.1 within its hypotheses); B1u, Lemma 5.0, R7b, N4 minor fixes; Prop 5.1 correctly tagged as a sketch. **Serious, attribution
  only:** the identity behind B1 is the classical fact that x_+^σ is σ-harmonic on the half-line (Bucur–Valdinoci, §2.4; Abatangelo–Valdinoci,
  (2.15), with the blow-up proof); it must be credited; the reflectionless reading appears new. No conflict with JNRT (the examples violate
  s-growth), Theorem F or Proposition G.

## Coordinator's verdict, second pass (23:15 PT)
**VERIFIED (hostile audit + blind reconstruction):** **B1** — t_+^{β/2}dt is k-reflectionless; hence the half-space measure (x_d)_+^{(s−d+1)/2}dm_d is
reflectionless for R^s, s ∈ (d−1, d), and a reflectionless product measure supported in a half-space need not be a single hyperplane (the
underlying identity is the classical σ-harmonicity of x_+^σ, to be credited; its reading as a reflectionless measure is new as far as we can
tell); **B2** — an atom plus an explicit density is reflectionless (mixed measures exist); **B3** — half-line + ∫^∞τ^{−β}dν < ∞ ⇒ a single atom;
**B4** — purely atomic half-line examples, i.e. families of parallel hyperplanes with geometric weights accumulating at a hyperplane;
**B7** — a field that is constant Lebesgue-a.e. forces ν = c·m_1. Apply the hostile's fixes (B3 summary; minor items). NEW AS FAR AS WE CAN TELL
apart from the credited identity. **N060 stays PARTIAL (stronger):** the full description (e.g. growth between R^β and R^{1+β/2} on a half-line;
non-product measures) remains open. Paper: version 2 of `paper/reflectionless-products/`.

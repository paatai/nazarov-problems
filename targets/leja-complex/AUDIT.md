# AUDIT — target leja-complex (P129-Q1, problem N162)

## Claims under audit (constructor A, finished 2026-12-07 11:19 PT; `constructor_A.md`)
- Lemma 1 (Möbius covariance of the AN ratio with one-signed exponents), Lemma 2 (antipodal transfer: I_τ(y) ≤ I_τ(φy) for the antipodal Cayley map).
- Theorem A: AN bound with the real exponent κ for antipode-free regular compact subsets of circles; Corollary A2: arcs of angle < π give
  Λ_n = O(n^{1+2κ}), O(n^{13/4}) for Leja (O(n^{2.261}) conditional on Pouchol's unrefereed exponent).
- Proposition 4.1 (separated complex Key Lemma on circles) and Theorem B: polynomial Λ_n (exponent 2κ, AN form) for every regular compact subset of a
  circle, including τ-Leja on 𝕋.
- Theorem C: Leja sequences on 𝕋 ⊂ K ⊂ closed disc with x_0 = a ∈ 𝔻 have polynomial Λ_n (exponent A(a)).
- Proposition 7.4: the AN-form Key Lemma fails in ℂ (Sudler-product identity [proved]; growth I_1 ≈ q^{0.9} [numerical]).
- Open: the separated complex Key Lemma CKL_sep beyond lines and circles (would give (P) for every regular K).

## Launched (2026-12-07 11:19 PT)
- Hostile audit (all claims + literature): bc-8ceab67e… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: L1 = Lemmas 1–2, L2 = Thm A + Cor. A2, L3 = Prop. 4.1 + Thm B, L4 = Thm C, L5 = Prop. 7.4
  identity): bc-f127e80c… → `blind_reconstruction.md`.

## Hostile audit (all claims + literature; bc-8ceab67e…, `audit_hostile.md`), finished 2026-12-07 11:49 PT — recorded by the coordinator
**No fatal error.** 15 claims VALID, 6 VALID WITH FIXES, 0 INVALID; every proof step and constant checked (2.6, 50π, 17π, Theorem C's exponent);
numerics re-run independently and reproduced exactly; nothing numerical is used as proof. VALID: (R1), (R2) in ℂ, KL_ℝ(κ_AN), Lemmas 1–3,
Theorem A, Corollaries A1, A2 (W2: non-degenerate arcs), Theorem B, Corollaries B1, B3, Theorem C (1)–(3), Propositions 7.3, 7.4 (Sudler
identity). Fixes: F1 — Proposition 4.1 is false for q = 1 (Δ unconstrained): add q ≥ 2 (Theorem B unaffected); F2 — Corollary B2 and Proposition
7.1 need the citation Carleson–Totik 2004, Thm 1.7 and pp. 562–563 (valid in ℂ) for "uniformly perfect ⇒ Hölder Green function"; F3 — cite
Pouchol arXiv:2607.01836v2, Lemma 1.1 and Remark 1.1 (every use correctly tagged conditional); F4 — Proposition 7.2 "equivalent" only up to
(A, C) ↦ (3A, 9^A C); F5 — Proposition 7.4: "the AN form fails" is [numerical] (only the identity is proved); F6 — `NOTE.md` C2 and the
constructor's §0/§9 overclaim "polynomial for every regular K" (it is for regular compact subsets of a circle). Literature: polynomial bounds
for τ-Leja on 𝕋, circular arcs, unions of arcs, Cantor subsets of circles, and the disc with x_0 ∈ 𝔻 ∖ {0} are new as far as we can tell (only
subexponential results: Taylor–Totik, Andrievskii, Totik 2023); the Möbius distance identity is classical, its one-signed use for the AN ratio
new as far as we can tell.

## Blind reconstruction, level 1 (bc-f127e80c…, `blind_reconstruction.md`), finished 2026-12-07 11:52 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3 and [AN] only, own proofs. **L1, L2, L4 VALID; L3 VALID WITH FIXES; L5 identity VALID**:
- L1 (Lemmas 1–2): the Möbius distortion identity and a count of how often each point serves as reference give e_i ≥ 0, Σe_i = q − 1; the
  antipodal transfer follows.
- L2 (Theorem A, Corollary A2): pole at the antipode of y_0, then the real Key Lemma; own proof of G(δ) ≤ √(6δ/r)/sin(Θ/4) for arcs.
- L3 (Proposition 4.1, Theorem B): false as written for q = 1 (needs q ≥ 2, as hostile F1); the pole is chosen by a Voronoi argument; constants
  improve to (2/τ²)(32r²/Δ²)^κ and (2/τ²)(√65·D²/Δ²)^κ.
- L4 (Theorem C): VALID, with a sharper exponent (1 + |a|)/(1 − |a|).
- L5 (Proposition 7.4): the Sudler identity VALID (q = 1 needs the empty composition); moreover I_1 is UNBOUNDED for the golden-ratio α, proved
  modulo one cited computer-assisted Sudler-product bound (Hauke, arXiv:2111.12974, v1; numbers not re-verified); numerically I_1 ≈ q^{0.91}.

## Coordinator's conclusion (2026-12-07 11:52 PT)
- **VERIFIED (hostile + blind):** Lemmas 1–2 (Möbius transfer); Theorem A and Corollary A2 (antipode-free subsets of circles: AN bound with the real
  exponent κ; arcs of angle < π: Λ_n = O(n^{1+2κ}), O(n^{13/4}) for Leja); Proposition 4.1 (with q ≥ 2) and Theorem B (polynomial Λ_n, AN form with
  exponent 2κ, for τ-Leja sequences on every regular compact subset of a circle, incl. τ-Leja on 𝕋, unions of arcs, uniformly perfect Cantor
  subsets — with the Carleson–Totik citation); Theorem C (Leja on 𝕋 ⊂ K ⊂ closed disc with x_0 ∈ 𝔻: polynomial Λ_n); the Sudler identity of
  Proposition 7.4. The failure of the AN-form complex Key Lemma: conditional on Hauke's computer-assisted bound (blind), numerical otherwise.
  Hostile-only: Corollaries A1, B1–B3, Propositions 7.1–7.3 (with fixes F2–F4).
- New as far as we can tell (hostile literature check): polynomial bounds for τ-Leja on 𝕋, circular arcs, unions of arcs, Cantor subsets of circles,
  and the disc with x_0 ∈ 𝔻 ∖ {0}.
- **N162: PARTIAL** — open: polynomial growth for general uniformly perfect K ⊂ ℂ (reduced to CKL_sep; next cases: two circles, analytic curves,
  τ-Leja on the disc).

## Literature correction (paper audit 2 of `paper/leja-complex`, bc-10c3727b…; recorded 2026-12-07 13:06 PT)
Irigoyen, Ann. Polon. Math. 119 (2017) 23–47 (arXiv:1411.5527), Theorem 1.3 and Corollary 1.4: Λ_N = O(N^{1+2A/ln 2}) for the images Φ(η_j) of a
disc Leja sequence (started on 𝕋) under the exterior conformal map Φ onto ℂ̄ ∖ K, where ∂K is an Alper-smooth Jordan curve. These points are in
general not Leja sequences of K, so Theorems A–C remain new as far as we can tell, but novelty statements must be restricted to Leja and τ-Leja
sequences (missed by the openness check and the hostile audit). The N162 sheet's "Previous results" is corrected.


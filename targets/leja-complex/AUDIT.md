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

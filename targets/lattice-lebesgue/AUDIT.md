# AUDIT — target lattice-lebesgue (ATT-nazarov-lebesgue-constants-ball-lower-bound, problem N223)

## Claims under audit (constructor A, finished 2026-12-07 06:14 PT; `constructor_A.md`; conjecture left open)
- Theorem 1 + Corollary 1.1: (C) for all bounded W ⊃ ball ⟺ the lattice statement (Q*_n); if (Q*_n) fails, W = [0,1)ⁿ ∪ Z (Z ⊂ ℚⁿ countable) is a
  counterexample; (C) in dimension n ⇒ (C) in dimension n − 1.
- Lemma 2 (coset restriction); Proposition 3 / Corollary 3.1 (Yudin's theorem re-proved, constant depending only on n and the inradius).
- Theorem 4 + Corollary 4.1: n = 2, fat extreme (H) ⇒ L_λ ≥ (C₀²/(48γ)) ln² λ; covers sets star-shaped w.r.t. a disc, Lipschitz domains, polygons,
  polynomial cusps. Theorem 4′: n ≥ 2, locally convex extreme ⇒ c lnⁿ λ.
- Theorem 5 + Corollary 5.1: protrusions on ≤ N^{1−ε} hyperplanes are removable.
- Open: (Q*_2); smallest open case a square with four exponentially thin polygonal cusps (fibre/coset methods give ln N · ln ln N).

## Launched (2026-12-07 06:14 PT)
- Hostile audit (all claims + literature): bc-c711b807… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (`blind_statements_A.md`: A1 = Thm 1, A2 = Cor. 1.1, A3 = Lemma 2, A4 = Thm 5 + Cor. 5.1): bc-71e7a647… →
  `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: B1 = Thm 4, B2 = Cor. 4.1, B3 = Thm 4′): bc-16ec5805… → `blind_reconstruction_B.md`.

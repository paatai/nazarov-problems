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

## Blind reconstruction A, level 1 (bc-71e7a647…, `blind_reconstruction_A.md`), finished 2026-12-07 06:28 PT — recorded by the coordinator
From `blind_statements_A.md` only. **A1 (Theorem 1) VALID** ((b)⇒(a′): the ball contains a translate of Q_N with N ≍ λ; converse by
Bertrand primes p_j and W = [0,1)ⁿ ∪ ⋃ p_j⁻¹(R_j \ Q_{p_j}), coprimality giving only O_C(1) extra points at scale p_j). **A2 (Corollary 1.1)
VALID** (product with {0,…,N−1}). **A3 (Lemma 2) VALID** (characters of the annihilator; dilation x ↦ qx measure preserving). **A4 (Theorem 5 +
Corollary 5.1) VALID** (a hyperplane meets ≤ q^{n−1} residue classes; q > p leaves a free coset; Bertrand q ≤ 2p_N; a translation-uniform
convex-body bound proved by induction from Hanson's inequality, Yudin not needed). Minor caveats: read ε ≤ 1 in Corollary 5.1; in the
example, the subsets of lines must be bounded (W bounded).

## Blind reconstruction B, level 1 (bc-16ec5805…, `blind_reconstruction_B.md`), finished 2026-12-07 06:33 PT — recorded by the coordinator
From `blind_statements_B.md` only. **B1 (Theorem 4) VALID**: GL₂(ℤ) change of coordinates making π the first coordinate, Hanson level by
level, (H) gives the point counts, MPS needs only those; constant C₀²/(48γ) for λ ≥ max((|π|(2/s₀)^γ/κ)², e^{6γ}). **B2(a)–(c) (Corollary 4.1)
VALID** with γ = 1 in every direction ((a) cone from any point to the disc; (b), (c) an open sector at a minimising boundary point).
**B2(d): the ln² conclusion VALID, but the wording "in every lattice direction" is false for (d)** — counterexample: a cusp plus a zero-width
spike fails (H) in direction (−1, 0); (d) satisfies (H) in its own direction π, which is all Theorem 4 needs. **Required fix (C4.1):** state
(H) "in every lattice direction" only for (a)–(c), and "in the direction π" for (d). **B3 (Theorem 4′) VALID** with c = C₀ⁿ/(2ⁿ·6ⁿ⁻¹·n!):
Hanson in direction π, slices near the extreme contain balls of radius ∝ λs, a translation-uniform convex-body bound proved by induction
from MPS and Hanson (Yudin not needed).

## Hostile audit (all claims + literature; bc-c711b807…, `audit_hostile.md`), finished 2026-12-07 06:51 PT — recorded by the coordinator
**No fatal error.** VALID: Theorem 1, Corollary 1.1, Lemma 2, Proposition 3, Corollary 3.1, Corollary 4.1(a), Theorem 4′ (constant a_n/2),
Corollary 5.1, §8. VALID WITH FIXES (all minor): Theorem 4 (F1: λ₀ = max{(2^γ|π|/(κs₀^γ))², 9^γ}; F2: allow open segments), Corollary 4.1(b)
(F2, F3: constants; a one-line cone at the boundary point), 4.1(c) (F4, wording), 4.1(d) (F5, wording; with blind B: (H) in the direction π
only), Theorem 5 (F6: discard hyperplanes containing no lattice points), §7 (F7, three wording fixes). Ledger remarks L1–L4 (L2: withdraw
"the uniformity statement may be new" — DEKL 2017, (1.10)). Computer checks of the Theorem 1 set identity, Lemma 2, the Theorem 5 residue
count, (F6) and the Example O numbers.
Literature: nothing found settles (C). Known: Proposition 3 / Corollary 3.1 (Yudin 1979, same proof; uniform version in DEKL 2017),
Corollary 4.1(c) (polygons: Nazarov–Podkorytov 1995 §0 item 1), as known; Travaglini, Colloq. Math. 65 (1993), Thm 1). Partly known:
Theorem 4′ (Yudin's method; localisation at a vertex in Travaglini 1993; statement not found). Standard: Lemma 2. New as far as we can tell:
Theorem 1, Corollary 1.1, Theorem 4, Corollary 4.1(a), (b), (d), Theorem 5, Corollary 5.1.

## Coordinator's conclusion (2026-12-07 06:51 PT)
- **N223 VERIFIED partial (hostile + blind A + blind B; conjecture open):** (C) ⟺ (Q*_n), with a counterexample W = [0,1)ⁿ ∪ Z (Z ⊂ ℚⁿ countable)
  if (Q*_n) fails; (C) in dimension n ⇒ dimension n − 1; n = 2: L_λ(W) ≥ (C₀²/(48γ)) ln² λ under a fat extreme (H) in one lattice direction —
  sets star-shaped w.r.t. a disc, Lipschitz domains (Ω ⊂ W ⊂ Ω̄), polygons (known), polynomial cusps (in their own direction); n ≥ 2: locally
  convex extreme ⇒ c lnⁿ λ; protrusions covered by ≤ N^{1−ε} hyperplanes are removable (e.g. a disc ∪ bounded subsets of finitely many lines).
- Fixes to apply in a paper: F1–F7, L1–L2 (hostile); ε ≤ 1 and bounded line subsets in Corollary 5.1 (blind A); (H) for 4.1(d) only in
  the direction π (blind B).
- Open: (Q*_2); smallest open case a square with four exponentially thin polygonal cusps (fibre/coset methods give ln N · ln ln N).


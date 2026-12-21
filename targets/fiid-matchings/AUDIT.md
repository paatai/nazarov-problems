# AUDIT — fiid-matchings (N196, P061-Q4: which Cayley graphs have an FIID perfect matching?)

## Continuation run, 2026-12-20/21 — constructor A (`constructor_A.md`)
Claims: Proposition 1 (if Cay(Γ,S) contains a sub-Cayley graph Cay(⟨T⟩,T), T ⊆ S symmetric, with an ⟨T⟩-FIID perfect matching,
then Cay(Γ,S) has a Γ-FIID perfect matching: glue over the left cosets of ⟨T⟩); Corollary 2 (every Cayley graph of Z^d, d ≥ 2,
including the triangular lattice); Corollary 3 (a bipartite sub-Cayley graph outside the Bowen–Kun–Sabok exceptional class
suffices; finite ⟨T⟩ by Kőnig–Hall); the kagome lattice Cay(⟨a,b | a³ = b³ = (ab)³ = 1⟩, {a^±1, b^±1}) is not covered.

- Blind reconstruction A (bc-04d42338, level 1, `blind_reconstruction_A.md`): J1 VALID, J2 VALID, J3 VALID once T ≠ ∅ (false
  for T = ∅: it would give an FIID perfect matching of Cay(Z, ±1)), J4 VALID (the group is p3, virtually Z², one-ended, and its
  Cayley graph is the kagome lattice).
- Hostile audit A (bc-aca1ab91, `audit_hostile_A.md`): **VALID WITH FIXES, NOT NEW.** F1: Timár's arXiv preprint 0909.1090 has no
  nearest-neighbour perfect matching theorem; F2: T ≠ ∅; F3: symmetric T and finite-case details. Novelty: Corollary 2 is a special
  case of F. Weilacher, Borel edge colorings for finite-dimensional groups, Israel J. Math. 263 (2024), 737–780, arXiv:2104.14646,
  Theorem 2(3) (free rank ≥ 2, every generating set, Borel edge-chromatic number |S|, so each colour class is a Borel perfect
  matching), which BKS cite in their introduction; Proposition 1 and Corollary 3 are folklore-level reductions.

## Coordinator's verdict (2026-12-20, 19:50 PT)
The claims are correct with the fixes, but nothing is new: **no status change; N196 stays red ("No progress yet").**
The audit exposed an error in our own sheet: its "What remains open" bullet named the triangular lattice (as a Cayley graph of
Z²) as open, although Weilacher's theorem covers all abelian groups. Recorded as a **literature correction**, citing Weilacher
and Bencs–Hrušková–Tóth (Discrete Math. 347 (2024), 114056): sheet `problems/N196-*/problem.tex` (Previous results; What remains
open, now with the kagome lattice as the example), `problems.yaml` (status_refs), `catalog/openness/G_prob_comb.md`,
`catalog/openness/ATT_attributed.md`, `catalog/attributed/lyons-nazarov-factor-iid-perfect-matchings.md`.
Also recorded: for Z × Δ with |Δ| odd no Cayley graph has an FIID perfect matching (Weilacher Prop. 1 plus mixing), so the
literal question (a) fails for non-bipartite graphs too (e.g. Cay(Z, {±1, ±2})).

Constructor B (bc-f0a8bb23, `constructor_B.md`) was redirected to the genuinely open case: an FIID perfect matching of the kagome
lattice (and of other Cayley graphs of virtually abelian or polynomial-growth one-ended groups), after checking whether
Weilacher-type methods already give it.

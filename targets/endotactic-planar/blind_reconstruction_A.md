Curated by Paata Ivanisvili

**STOPPED on request, 2026-12-21 22:35 PT.** Reason: a complete proof for all endotactic networks, without restriction on the dimension, was reported found in the literature and read by a first independent reader (not checked here).
Proved up to then: Theorems 1, 2 and 3, all as stated. I had worked out the arguments in full, but only the outline below was written down, so nobody else has checked them; the full version announced below will not follow. The Consequences agree with the definitions and conjectures of the 2013 paper for dim S ≤ 2; that paper was opened only after the outline had been saved.
No error was found in the statements. The numerical test of the polygons (Theorem 1 only) finished 4 of 7 planned examples, all with positive margins, and was then ended.

# Blind reconstruction A — endotactic systems with a planar stoichiometric subspace, and the siphon criterion

Level 1 (only the statements file was read). EARLY DRAFT, 2026-12-21 22:25 PT. The proofs below are still in outline form; the full version replaces this file.

| Statement | Verdict (draft) |
|---|---|
| Theorem 1 (dim S = 2: invariant polygons, uniform absorbing compact set) | VALID (own proof, outline below) |
| Theorem 2 (dim S = 1) | VALID (own proof, outline below) |
| Theorem 3 (siphon criterion for bounded solutions) | VALID (own proof, outline below) |
| Consequences (conjectures for dim S ≤ 2) | to be compared with the wording of the source |

## Outline of the route

1. **Dominance lemma.** Write log x = −(m w + m′ w′) + O(1) with m large, m′ ≥ 0, w not orthogonal to S. If ⟨w, P_r − P_s⟩ > 0 always implies ⟨w′, P_r − P_s⟩ ≥ 0, then the endotactic condition *for the single vector w* gives ⟨w, x′⟩ > 0 for all rates in [η,1/η]. Reactions orthogonal to w do not matter, because the normal of the barrier line is exactly w restricted to S.
2. **Geometry.** For x in a planar class, log x stays within O(1) of a two-dimensional fan in ℝ^d. Its rays are 1_{Z_e} (edges e), 1_{Z_v} (vertices v), −1_{A_τ} (unbounded directions τ) and −1_A (centre of a two-dimensional recession cone).
3. **Polygons.** Cut every sector of the fan at its finitely many critical directions w_j. The polygon Q_M is given by the inequalities ⟨w_j, x⟩ ≥ c_j(M) with explicit exponential sums c_j(M), chosen such that the face with normal w_j contains only points whose log-direction lies strictly between w_{j−1} and w_{j+1}. The lemma of step 1 applies on every face.
4. **Absorption.** The normals do not depend on M, and all c_j(M) decrease strictly in M. Hence solutions pass through the family Q_M inwards with a speed that is bounded below on compact sets.
5. **Theorem 3.** Take a limit point whose zero set Z is maximal. Z is a critical siphon, and near this point the coordinates in Z follow a variable-rate system for the projected network. If dim π_Z(S) ≤ 2, the vertex part of the polygon keeps the solution away from 0. If dim π_Z(S) ≥ 3, the entropy Σ_{i∈Z} x_i(log x_i − 1) is strictly decreasing near 0 by a tier argument, and the hypothesis on minimal sets supplies the strictly dissipating reaction.

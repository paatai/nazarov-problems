Curated by Paata Ivanisvili

# Blind reconstruction A — perfect matchings in graphings of subexponential growth (N196)

Level 1 (statements only). FIRST SAVED VERSION, 21 December 2026, 22:17 PT. To be refined.

| Claim | Verdict | Status of the proof here |
|---|---|---|
| Theorem 1 | VALID | complete proof found, being written out |
| Corollary 2, non-bipartite part | VALID | follows from Theorem 1 |
| Corollary 2, bipartite part | VALID given black box 5 | source of black box 5 to be checked |

## Skeleton of the proof of Theorem 1 (details to follow)

Let d be the degree of G; one-ended implies d ≥ 3.

1. Edge cuts. Every finite nonempty K has |∂K| ≥ d. Either V(G) is partitioned into d-cliques, each vertex having exactly one neighbour outside its clique (then the external edges are a canonical perfect matching), or |∂K| ≥ d+1 for every finite K with |K| ≥ 2. By compactness and one-endedness the same bound d+1 holds locally, inside a ball of fixed radius, also for large or infinite connected K.
2. Exponential growth of the Gallai–Edmonds set A. If F ⊂ V(G) is finite with Gallai–Edmonds sets D, A, C, and a ∈ A lies deep inside F, then |A ∩ B_{r+s}(a)| ≥ (1+c)|A ∩ B_r(a)| with constants s, c depending only on G. Non-bipartiteness is used here. With subexponential growth: every a ∈ A is within a constant distance ρ of the complement of F.
3. Consequence: for every matching M of G and every finite connected Y ⊂ V(G), M can be changed inside B_{ρ+1}(Y) only, without uncovering a covered vertex, so that at most one vertex of Y stays uncovered.
4. One-ended implies |S_n| → ∞, so |B_n|/n → ∞. Hence uncovered vertices of density ε can be joined, inside large finite tiles of a hyperfinite exhaustion, by connected sets Y of total density O(r/|B_{r/2}| + rε), which is as small as we like. Iteration with summable costs and Borel–Cantelli give the limit matching.

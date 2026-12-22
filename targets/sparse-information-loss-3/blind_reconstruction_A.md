Curated by Paata Ivanisvili

# N028, part 3: blind reconstruction A (level 1). FIRST VERSION (routes; proofs are being written)

Statements file: `blind_statements_A.md` (md5 816e5abcf51b808fb5d32ab8c7c9aa4d), read 06:32 PT, 22 December 2026. Also read: `targets/sparse-information-loss-2/blind_statements_A.md` (statements only). Hints not opened. No literature search.

| Statement | Status 07:39 PT |
|---|---|
| 1 (a), (b) | proof found |
| 2 | example found; norm bound to be written |
| 3 | proof found |
| 4 (a), (b) | follow from 1–3 and F1–F3 |
| 5 (a) | sparse operators: proof found; maximal function: to be written |
| 5 (b), (c) | route found, not complete |
| 6 | not treated yet |

Notation: N = N_p(w), a_R = ⟨w⟩_R⟨σ⟩_R^{p−1}, A = ‖A_S‖.

1. Two-cube bound: w(R+v)σ(R)^{p−1} ≤ CN^p|R|^p for v ∈ C(T).
2. Carleson constants X (of w), Y (of σ) for cubes deep inside a cube: X, Y ≤ CN² for every family (two cubes and the ℓ²-valued extension); X, Y ≤ CN under (J) (H¹ theorem).
3. Mixed bound for a family with a_R ≤ a: A ≤ Ca^{1/p}(X^{1/p'}+Y^{1/p}); random lattices remove the cubes near the boundary. This gives Statement 1.
4. Heavy cubes a_R ≥ CN^p, |Z| = 0, (J): lower bound for Σ_j∫_G|T_j^t w| on a region G near R with w(G) ≤ C(N^p/a)w(R), by compactness; so X_{≥a} ≤ C(N^{2p}/a)^{1/(p−1)}, Y_{≥a} ≤ CN^{2p}/a, and each dyadic level a contributes ≤ CN². Summation over the levels gives Statement 3 and Statement 5(a).
5. Examples for Statement 2: w ~ N^{−1}|x|^{−n} on N scales plus a core; σ concentrated near points −s_iu, u ∈ Z.

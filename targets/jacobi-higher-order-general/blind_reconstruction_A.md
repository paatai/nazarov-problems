Curated by Paata Ivanisvili

# Blind reconstruction A of `targets/jacobi-higher-order-general` (problem N149), level 1

Statements file: `blind_statements_A.md`, md5 5a4305cd118e1656778d878b86a71ca5. Tuesday 22 December 2026, start 08:55 PT, first version 09:01 PT. Of this folder I opened only that file (level 1; the hints were not opened). WORK IN PROGRESS: route found for every claim, the details are being written out and tested.

## 0. Verdicts (first version)

| Claim | Verdict | State |
|---|---|---|
| Theorem A | VALID | proof found |
| Theorem B | VALID | proof found, from Theorem A and Facts 1, 2 |
| Corollary, m = 2 | VALID | special case of Theorem B |
| Corollary, one-sided | VALID | comparison of the weights |

## Route
1. K = G²−2, K_0 = G_0²−2, R = K−K_0. Then Φ(G) = Ψ(K)−8/3 with Ψ(y) = y³/6+y²/2−y, and the terms of first and second order in R and A_iA_{i+1}−I give *exactly* ½M(G). So F = ½M+C_3+(fourth order), C_3 cubic in k_i, h_i, μ_i.
2. Orders: A_i−I, B_i ∈ ℓ⁶, first differences of (−1)^i(A_i−I), (−1)^iB_i and k, h, μ ∈ ℓ³, second differences and X, Y, Z ∈ ℓ², all with p-th powers bounded by C(M+Σ). Tool: ‖f'‖_3² ≤ C‖f‖_6‖f''‖_2.
3. Up to O(η^{1/2})(M+Σ), C_3 = (1/16)Σtr(q_iq_i*)³+(3/4)Σ|N_iq_i|² with the complex matrices q_i = B_i±2i(A_i−I), N_i = (h_i−h_{i−1})+i·sym(μ_i). Both terms are ≥ 0. This gives Theorem A.
4. Theorem B: Φ_A = Φ∘T_m for A = mT_m⁴U_m², gauge transformation by orthogonal blocks, cut-off J(N), Theorem A, Facts 1 and 2.

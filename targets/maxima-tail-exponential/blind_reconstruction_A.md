Curated by Paata Ivanisvili

# Blind reconstruction A — target `maxima-tail-exponential` (problem N067, part (b))

FIRST VERSION, 22 December 2026, 04:42 PT. The final version replaces it (planned 07:00 PT).

Read: only `blind_statements_A.md` (md5 a325c5b2716367d99668469131bbd891) and the rules. Level 1.

| Claim | Verdict now | State |
|---|---|---|
| Theorem 3 | route found, no obstruction seen; details being written | construction below |
| Theorem 2 | follows from Theorem 3 and facts 1, 3, 5, 6 | proof complete, given Theorem 3 |
| Theorem 1 | follows from Theorem 2 and facts 1, 3 | proof complete, given Theorem 3 |

## Route for Theorem 3

1. *Shape.* S is a thin neighbourhood of a planar binary tree (right-angled H-tree, ratio ρ of consecutive lengths with 1/2 < ρ < 1/√2, depth K, 2^K ≍ a). The local maximum p sits at the root. The total length of the tree is ≍ 2^K ≍ a and is dominated by the last generations.
2. *Edges.* Along an edge U = −y² − (small slope), that is F = e^{z²/2 + …}. The slopes on an edge of length L are ≥ c/L², so the tolerance is ε ≍ L^{−2}, and Σ_k 2^k L_k (log L_k)^{3/2} ≤ Ca because 2ρ > 1.
3. *Vertices.* At each vertex U loses a fixed amount c. If U_scaled is a local model, then w²U_scaled(z/w) is one too; so c = C₀w² is as small as we like. U is ≍ cK at the root and O(1) at the leaves. The cost Σ_k 2^k L_k e^{2c(K−k)} is ≤ Ca as soon as e^{2c} < 2ρ. This is the point where the factor log m disappears: every path from the root has only O(log a) vertices.
4. *Local model.* With λ(z) = log(1+e^z): incoming strip −λ(−z), outgoing strips e^{−iθ}[2λ(ζ−ℓ) − λ(ζ−2ℓ)], ζ = e^{−iθ}z, |θ| ≤ π/3, and slopes −c₁/(z²+b²), all inserted in ∂_z(U + |z|²/2). The signs of the gradient follow from 0 < arg(1+e^z) < Im z.
5. *Global function.* Glue the local functions e^G with cut-offs and correct with Hörmander's theorem, weight |z|² + 2ψ, where ψ is much lower on the tree than at distance ≍ w from it (potential of the arc length on the tree) and decays away from the tree.

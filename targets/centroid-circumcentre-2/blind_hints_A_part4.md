Curated by Paata Ivanisvili

# N121, second target, part 4: hints for a blind reconstruction (use only if blocked)

Notation as in `blind_statements_A_part4.md`; o = 0, R = 1; p_j ∈ K, |p_j| = 1, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0; N = Σλ_jp_j⊗p_j; b = h_K(u).

**Hint 1.** N has trace 1 and maps K into the convex hull of the p_j. (Theorem 8 (a): use the divergence theorem for (b−⟨x,u⟩)(x−Nx).)

**Hint 2 (Theorem 7, d ≥ 3).** Let K be a polytope. On each facet use the divergence theorem for the tangential part of (b−⟨x,u⟩)(x−Nx), and add over all facets. Compare the result with the desired inequality with the help of the divergence theorem in K for the fields x−Nx, (b−⟨x,u⟩)u and (b−⟨x,u⟩)Nu. With the outer normal ν the quantity (1+⟨u,ν⟩)(d−1+⟨Nu,u⟩)−⟨N(u+ν),u+ν⟩ appears; what is its sign?

**Hint 3 (Theorem 7, d = 2).** Let a = h_K(−u). If b ≤ 3a, a general inequality for the boundary centroid is enough. If b > 3a, compare the part of ∂K above the level (a+b)/2 with the corresponding part of the unit circle, and bound the part below this level with two contact points near the horizontal line through o.

**Hint 4 (Steiner point, plane).** Write s(K) as an integral of the support function. Use h_K ≤ 1 for the upper directions and two contact points for the lower directions.

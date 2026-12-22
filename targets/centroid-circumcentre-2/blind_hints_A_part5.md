Curated by Paata Ivanisvili

# N121, second target, part 5: hints for a blind reconstruction (use only if blocked)

Notation as in `blind_statements_A_part5.md`; o = 0, R = 1; p_j ∈ K, |p_j| = 1, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0; V(L) = w̄(L)/γ_d.

**Hint 1.** V is monotone under inclusion, V of a segment is its length, V of a plane convex set is half of its perimeter. The theorem says V(K) > 2(d+1)|g|/(d−1). Always V(K) > 2.

**Hint 2 (points in K).** With x also ((d+1)g−x)/d is in K. If ±p ∈ K, |p| = 1, consider the trapezoid with the vertices ±p and ((d+1)g±p)/d. This gives (b).

**Hint 3 (general contact points).** Let N = Σλ_jp_j⊗p_j have the largest eigenvalue 1−η with the unit eigenvector p. Then ±(1−η)p ∈ conv{p_j}. If η is small, use the trapezoid of Hint 2 with ±(1−η)p. If η is not small, V(conv{p_j}) alone is large enough: compare the integral of the support function over the half-spheres ±⟨u,p⟩ > 0 with the one for two points, or use ⟨Nu,u⟩ ≤ max⟨p_j,u⟩·max⟨−p_j,u⟩.

**Hint 4.** If |g| > (d−1)/(d+1), then no contact point is too close to −g/|g|, because ((d+1)g−p_j)/d is in the unit ball. So p is not too close to ±g/|g|.

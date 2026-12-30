Curated by Paata Ivanisvili

# N223, addendum A2 to constructor_A.md: fuzzy rows made of residue classes of one modulus

Status: Theorem 7 and Example 8 [proved, short; not audited]. Notation, (T) and 1(c) as in constructor_A.md, Section 7.

## Claims

**Theorem 7 (rows of arbitrary density, one modulus).** Let ε, κ ∈ (0,1]. There are c > 0 and X₀ (depending on ε, κ) such that for all integers X, Y ≥ X₀ the following holds. Let A ⊂ Z × {0,…,Y−1}, let every row A_y lie in a window W_y of X consecutive integers, let 1 ≤ Q ≤ X^{1−ε} be an integer, and let 𝒢 be a set of heights such that A_y = W_y ∩ (S_y+QZ) for y ∈ 𝒢, with arbitrary S_y ⊂ {0,…,Q−1}. Suppose Σ_{y∈𝒢}|S_y|/Q ≥ κY, and that at most (XY)^{1−ε} points of A lie on rows y ∉ 𝒢. Then ‖A‖ ≥ c log X log Y.

The densities |S_y|/Q of the rows may be anything between 0 and 1, in any order. So this is a class with "fuzzy" boundaries: Theorem 4 does not apply (rows of intermediate size), and Theorem 1 gives nothing if intermediate rows dominate near the top.

**Example 8 (gradual ramps cost log²).** Let 1 ≤ m_y ≤ N, m_y a power of 2 (N < |y| ≤ 2N), c_y ∈ Z, and R = [0,N)² ∪ {(x,y) : N ≤ y < 2N or −N ≤ y < 0, 0 ≤ x < N, x ≡ c_y mod m_y}, for example with m_y growing gradually from 1 to N, so that the density of the rows decreases gradually from 1 to 1/N on both sides. Then ‖R‖ ≥ c log²N with an absolute constant. More generally: all m_y divide one number Q ≤ N^{1−ε}, apart from rows with at most N^{1−ε} points.

*Numerics (support only).* For the ramp on both sides (c_y = 0, m_y = 2^{⌊log₂N·(y−N)/N⌋}) ‖R‖ = 6.74, 9.36, 12.58, 16.61, 21.38 for N = 16, …, 256, against 4.45, 5.71, 7.13, 8.70, 10.29 for the square and 5.01, …, 10.85 for the full rectangle [0,N)×[0,2N). So a gradual ramp costs more than a sharp edge; the growth looks like C log²N with C about 5 times that of the square (log³N is not excluded by these values). [numerical]

## Proof of Theorem 7

Let Q₁ = Q⌈X^{1−ε/4}/Q⌉; since Q ≤ X^{1−ε}, X^{1−ε/4} ≤ Q₁ ≤ 2X^{1−ε/4}, so M₁ := X/Q₁ ∈ [½X^{ε/4}, X^{ε/4}]. Let Q₂ = ⌊Y^{1−ε/4}⌋, M₂ := Y/Q₂ ∈ [Y^{ε/4}, 2Y^{ε/4}]. Choose (x₀,y₀) uniformly in {0,…,Q₁−1}×{0,…,Q₂−1}, and let A^{x₀y₀} = {(u,v) : (x₀+Q₁u, y₀+Q₂v) ∈ A}. By 1(c), ‖A‖ ≥ ‖A^{x₀y₀}‖.
(a) At most (XY)^{1−ε} of the Q₁Q₂ ≥ ½(XY)^{1−ε/4} classes contain a point on a row y ∉ 𝒢; this has probability ≤ 2(XY)^{−3ε/4}.
(b) Let y ∈ 𝒢. As Q divides Q₁, x₀+Q₁Z ⊂ x₀+QZ. So A_y∩(x₀+Q₁Z) is W_y∩(x₀+Q₁Z), with at least ⌊X/Q₁⌋ ≥ M₁/2 points, if x₀ mod Q ∈ S_y, and it is empty otherwise. *Every row of 𝒢 is full or empty in the class.*
(c) Let J = #{y ∈ 𝒢 : y ≡ y₀ mod Q₂, x₀ mod Q ∈ S_y}. Since x₀ mod Q is uniformly distributed, E J = Σ_{y∈𝒢}|S_y|/(QQ₂) ≥ κM₂, and J ≤ Y/Q₂+1 ≤ 2M₂. So P(J ≥ κM₂/2) ≥ κ/4.
(d) For X, Y ≥ X₀ we have 2(XY)^{−3ε/4} < κ/4. So there is a class with J ≥ κM₂/2 without points on rows y ∉ 𝒢. Its nonempty rows are exactly J rows with at least M₁/2 points each, and (T), with the second coordinate taken first, gives
‖A^{x₀y₀}‖ ≥ C₀² Σ_{k≤J} (1/k) log(M₁/2) ≥ C₀² log(M₁/2) log(κM₂/2) ≥ c log X log Y. ∎

*Example 8.* Theorem 7 with ε = 1/5, X = N, Y = 3N (heights shifted by N), Q = 2^{⌊½log₂N⌋} ≤ X^{4/5}. The rows with m_y ≤ Q, and the square, belong to 𝒢 (window [0,N), S_y = {c_y mod m_y} + m_yZ mod Q, or everything for the square, whose rows have |S_y|/Q = 1). The rows with m_y > Q have at most N/Q+1 ≤ 3N^{1/2} points each, together at most 6N^{3/2} ≤ (XY)^{4/5} for large N. κ = 1/3, because of the N rows of the square. For the general statement with Q ≤ N^{1−ε} use Theorem 7 with ε/3: the rows with at most N^{1−ε} points have together at most 2N^{2−ε} ≤ (XY)^{1−ε/3} points. ∎ (In the same way in the other coordinate direction, or in any lattice direction after a transformation of SL₂(Z), as in Corollary 5.)

## What remains

Fuzzy rows whose structure has no common modulus Q ≤ X^{1−ε}: rows that are progressions with many different steps (for example different primes), Bohr sets {x : {xθ_y} < φ_y} with frequencies θ_y that vary with y (fixed frequencies are items (vii), (xiii) of the sheet), or random-like rows (for these ‖A_y‖ itself is large).

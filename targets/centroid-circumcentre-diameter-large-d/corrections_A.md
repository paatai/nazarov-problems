Curated by Paata Ivanisvili

# Corrections and additions to `constructor_A.md` (md5 e85b252ea6b14bf968e639c4a0e2d6ce)

22 December 2026. Found in a complete re-reading after the file was frozen. No statement of Section 1 and no step of a proof changes.

1. **Section 6, second item: too strong.** "For d ≥ 5 the bodies of Section 3 are not optimal" must read "For d = 5 and d = 6 the bodies of Section 3 are not optimal, according to numerical values". The comparison was made only for these two dimensions: 0.3924 and 0.4247 (table in Section 6 of `centroid-circumcentre-3/constructor_A.md`) against 0.3895 and 0.4193 (formula (3.1), k = 3, quadrature; the file says "about 0.389 and 0.419").
2. **Section 6, second item: opinion.** "A closed formula for all d is not to be expected" is an opinion, not a result.
3. **Section 6, table.** The values in the row "Theorem 1 (a)" are rounded down.
4. **Section 6, third item: reason.** For fixed k and d → ∞ the right side of (3.1) tends to max X^{1/2} = 1, because X = 1−|ξ|² is continuous on P with the maximum 1 at ξ = 0. For k = 2 the bodies have two antipodal contact points and |g−o|/R → 1; so c_d → 1.
5. **Section 5, second relation: small terms that the file does not list.** Eℓ_j = 0 gives E e = 0.
 * Left side: 2E[uW_δ] ≤ 2E[ua]+4δE[u|e|]+2δ²E u = O(d^{−3}), since E[ua] ≤ (E u²)^{1/2}(E b⁴)^{1/2} ≤ Cd^{−3}. Also 2δE a = O(d^{−3}) in the sum with (c_j+ℓ_j)(ℓ_j+δ)².
 * Left side, last sum: 2E[u(e+Λδ)] = 2δE u+o(d^{−2}), since E[u|e|] ≤ (E u²)^{1/2}(E e²)^{1/2} = o(d^{−2}) and 1−Λ = o(1). The term −2δΣ_Jλ_jc_j·E u is ≥ 0, because Σ_Jλ_jc_j ≤ 0; it is omitted. The term with δe is o(d^{−3}).
 * Right side: 2dδE[u|e|] = o(d^{−2}).
6. **Section 5, higher moments: the set S.** S = {b ≤ s}, s = 2(E b²)^{1/2}, is meant as a subset of R^d, and tS = {b ≤ ts} is its dilate about g. The inclusion is the triangle inequality: if x, y ∈ K, b(x) > ts and b(y) ≤ s, then z = (2x+(t−1)y)/(t+1) has b(z) ≥ (2b(x)−(t−1)b(y))/(t+1) > s. The conclusion is Borell's lemma.

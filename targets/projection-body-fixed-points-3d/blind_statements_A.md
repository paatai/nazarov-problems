Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): solutions of Π²K = cK in R³ that are not strictly convex

Only definitions, hypotheses and claims. Please prove or refute from this file alone.

## Definitions

* A *convex body* K ⊂ R^d is a compact convex set with non-empty interior; |·| is the volume (of the dimension in question), h_K(u) = max_{x∈K} x·u the support function, S_K the surface area measure on the unit sphere S^{d−1} (for a Borel set ω, S_K(ω) is the area of the set of boundary points with an outer unit normal in ω).
* ΠK is the projection body: h_{ΠK}(u) = |K|u^⊥| for unit vectors u, where K|u^⊥ is the orthogonal projection. Equivalently h_{ΠK}(u) = ½∫|u·v|dS_K(v). Π²K = Π(ΠK).
* K is *strictly convex* if its boundary contains no segment. K is *smooth* if every boundary point has exactly one outer unit normal.
* A *prism* is an image A(C×[−1,1]) of a product under a linear map A ∈ GL(3), where C ⊂ R² is a convex body with C = −C.
* An *atom* of a measure is a point of positive mass. S_K has an atom at u exactly if K has a two-dimensional face with outer normal u.
* A *line* in S² means a great circle; opposite points are identified. H denotes the Shannon entropy H(ξ) = −Σ P(ξ=x) log P(ξ=x) of a discrete random variable.

## Claims

**Theorem 1.** Let K ⊂ R³ be a convex body and c > 0 with Π²K = cK. Then exactly one of the following holds.
(a) K is a prism.
(b) K and ΠK are both strictly convex and smooth; the measures S_K and S_{ΠK} vanish on every great circle, and their supports are the whole sphere.
In particular, every solution of Π²K = cK in R³ that is not strictly convex is a prism.

**Corollary 2.** The same dichotomy holds for the convex bodies K ⊂ R³ with ΠK = TK for some T ∈ GL(3).

**Theorem 3.** Let w_1, w_2, … be finitely or countably many pairwise non-parallel unit vectors in R³, not all in one plane, and let b_j > 0 with Σb_j < ∞. Let (X,Y,Z) be a random triple of indices with P(X=x,Y=y,Z=z) proportional to b_x b_y b_z |det(w_x,w_y,w_z)|. Let *side* be the plane spanned by w_X and w_Y. If H(X) < ∞, then
 H(side) ≥ H(X),
and equality holds if and only if all vectors w_j except one lie in one plane.

**Proposition 4 (normal form, every d ≥ 2).** Let K ⊂ R^d be a convex body and T ∈ GL(d) with ΠK = TK. Then there are S ∈ GL(d), λ > 0 and an orthogonal matrix V such that K' = SK satisfies
 ΠK' = λVK' and V²K' = K'.

**Corollary 5.** Let K ⊂ R³ be a convex body with ΠK = TK for some T ∈ GL(3), and suppose that K is neither an ellipsoid nor a prism. Then a linear image K' of K is strictly convex and smooth and satisfies, for some λ > 0, one of
 (i) ΠK' = λK';
 (ii) ΠK' = λR_{π/n}K', where n ≥ 1 is an integer, R_φ is the rotation by the angle φ about a fixed axis, and R_{2π/n}K' = K'.
(For Corollary 5 one may use the following known fact: a convex body of revolution in R³ with Π²K = cK is an ellipsoid or a circular cylinder.)

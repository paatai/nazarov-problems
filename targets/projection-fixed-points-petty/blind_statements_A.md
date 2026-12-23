Curated by Paata Ivanisvili

# Blind reconstruction, target `projection-fixed-points-petty` (N108, d = 3): statements only

For a convex body K ⊂ R³ let ΠK be the origin-symmetric convex body with h_{ΠK}(u) = |K|u^⊥| (area of the orthogonal projection), u ∈ S², and Π²K = Π(ΠK). Convex bodies have interior points. A *solution* is a convex body K with Π²K = cK for some c > 0. The Banach–Mazur distance of origin-symmetric bodies is
d(K,L) = inf{λ ≥ 1: L ⊂ TK ⊂ λL, T ∈ GL(3)}. A *prism* is a body A(C×[−1,1]), A ∈ GL(3), C = −C ⊂ R² a convex body. You may use that every solution is an origin-symmetric zonoid.

**C1.** Let C = −C ⊂ R² be a convex body that is not a parallelogram. Then there is ε > 0 such that every solution K with d(K, C×[−1,1]) < 1+ε is a prism.
**C2.** For every zonoid K = −K ⊂ R³ with generating measure N on S² (h_K(x) = ∫|x·v|dN(v)): |K| = (4/3)∭|det(v₁,v₂,v₃)|dN³, h_{Π²K}(x) = 8∫⁴|x·((v₁×v₂)×(v₃×v₄))|dN⁴, and 8|K|h_K(x)−h_{Π²K}(x) = (16/3)∫⁴m dN⁴, where q₁ = (x·v₁)det(v₂,v₃,v₄), q₂ = −(x·v₂)det(v₁,v₃,v₄), q₃ = (x·v₃)det(v₁,v₂,v₄), q₄ = −(x·v₄)det(v₁,v₂,v₃), m = min|q_i| if two of the q_i are positive and two are negative, and m = 0 otherwise.
**C3.** For every convex body K = −K ⊂ R³ and x ∈ S²: h_{Π²K}(x) = 4V₂(∫K_x(t)dt), where K_x(t) ⊂ x^⊥ is the section of K by {y·x = t}, translated by −tx, and the integral is the Minkowski integral.
**C4.** Let 𝒳 be the space of zonoids in R³ modulo GL(3) with the distance d. Suppose that every strictly convex solution K has a neighbourhood in 𝒳 all of whose points converge to K under the iteration of Π². Then every strictly convex solution is an ellipsoid.
(For C4 you may use: P(K) = |ΠK|/|K|² ≤ 8 for zonoids, with equality only for sums of at most five segments and sums of a prism and a segment; every solution that is not strictly convex is a prism.)

Say for each claim: PROVED (with a complete proof), FALSE (with a counterexample) or OPEN. Is C1 true for parallelograms? Do not open `constructor_A.md`, `NOTE.md`, `SKETCH.md` or `code_A/` of this folder. Report: `blind_reconstruction_A.md`.

Curated by Paata Ivanisvili

# Statements only (problem N109, Bonnesen's uniqueness question)

## Definitions

* For a convex body K in R^d (compact, convex, non-empty interior) and u in S^{d-1}:
  M_K(u) = max over t in R of vol_{d-1}( K ∩ (u^⊥ + t u) ) (maximal section function),
  P_K(u) = vol_{d-1}( K | u^⊥ ) (volume of the orthogonal projection on u^⊥).
  Both are invariant under translations of K and under K -> -K.
* An isometry of R^d is a map x -> R x + z with R in O(d), z in R^d.
* K is a body of revolution about the axis R e (e a unit vector) if it is invariant under all rotations that fix e.
* The support function of K is h_K(v) = max_{x in K} <x,v>, v in S^{d-1}.
* For d = 3 and odd functions a, b in C^1(S^2), with C_u = S^2 ∩ u^⊥ and arc length on C_u,
  B(a,b)(u) = ∫_{C_u} ∂_u a ∂_u b − (1/2π) ∫_{C_u} ∂_u a · ∫_{C_u} ∂_u b ,
  where ∂_u a(θ) = <∇a(θ),u> for θ in C_u. H_1 is the space of restrictions of linear functions to S^2.

## Theorem 1

Let d ≥ 3 and d ≠ 4. For every neighbourhood W of the constant function 1 in C^∞(S^{d-1}) there are two convex bodies of revolution K_1, K_2 in R^d
(about the same axis) such that

1. h_{K_1}, h_{K_2} belong to W (in particular both bodies have C^∞ boundaries with positive Gauss curvature and are as close to the unit ball as we wish);
2. M_{K_1}(u) = M_{K_2}(u) and P_{K_1}(u) = P_{K_2}(u) for every u in S^{d-1};
3. K_2 is not the image of K_1 under any isometry of R^d.

Moreover, K_1 can be chosen with h_{K_1}(v) = 1 + (odd polynomial of degree 9 in <v,e>), and for this K_1 there is a family of bodies K_2(c), 0 < |c| < c_0, pairwise
different, with properties 1–3, whose support functions tend to h_{K_1} in C^∞ as c -> 0.

## Corollary

The question of Bonnesen (is a convex body in R^3 determined by M_K and P_K, up to isometries?) has a negative answer, and the same holds in R^d for every odd d ≥ 3.

## Theorem 2

Let d = 3. There are an odd polynomial a of degree 9 in <θ,e> and an odd function b in C^∞(S^2), b = b(<θ,e>), which vanishes on a neighbourhood of the equator
{<θ,e> = 0} and is not identically zero, such that B(a,b)(u) = 0 for every u in S^2. (Neither a nor b belongs to H_1.)

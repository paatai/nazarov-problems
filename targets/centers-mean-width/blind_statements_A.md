# Blind reconstruction A — statements only (target centers-mean-width, problem N121)

Setting and notation: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, `code_A/`, or
`blind_statements_B.md`). A convex body K ⊂ ℝ^d (d ≥ 2) is compact convex with nonempty interior; σ is the normalized rotation-invariant
probability on S^{d−1}; h_K the support function; c(K) the centroid; c(∂K) the boundary centroid (surface measure); s(K) = d∫_{S^{d−1}} h_K(u) u dσ(u)
the Steiner point; w_K(u) = h_K(u) + h_K(−u) the width in direction u. Constants: S_d := sup_{K,u} ⟨s(K) − c(K), u⟩/w_K(u) and
B_d := sup_{K,u} ⟨s(K) − c(∂K), u⟩/w_K(u).

Tools you may use without proof (with precise references): standard convex geometry (Brunn–Minkowski, Brunn's concavity principle, mixed
volumes, the Steiner point's Minkowski additivity and its characterization), integral geometry on spheres.

## Claims to reconstruct (prove or refute each, with your own proof)

**A1 (planar case).** For every planar convex body K and unit vector u: |⟨s(K) − c(K), u⟩| < w_K(u)/2 and |⟨s(K) − c(∂K), u⟩| < w_K(u)/2, and both
constants 1/2 are sharp: S_2 = B_2 = 1/2.

**A2 (the sharp Steiner–centroid constant).** For every d ≥ 2, S_d = (d − 1)/d, and the supremum is not attained. (Wedges/cones over lower-dimensional
faces are claimed to be the extremal sequences. A refined form is claimed: if K projects onto [0,1] along u (after translating and scaling so that
w_K(u) = 1) and T is the largest "peak time" of the widths of the sections K_t = K ∩ {⟨x,u⟩ = t}, then ⟨s(K),u⟩ ≤ (1 + T)/2 and ⟨c(K),u⟩ ≥ T/d.)

**A3 (bounds for the boundary centroid).** For d ≥ 3: (2d − 3)/(2d − 2) ≤ B_d ≤ 1.

**A4 (bodies of revolution).** If K ⊂ ℝ^d is a body of revolution about an axis parallel to u, then |⟨s(K) − c(K), u⟩| ≤ w_K(u)/2 in every dimension,
and 1/2 is the supremum over such bodies.

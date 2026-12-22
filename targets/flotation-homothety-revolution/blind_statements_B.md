Curated by Paata Ivanisvili.

# Blind reconstruction B — statements-only brief (target `flotation-homothety-revolution`, problem N123, the plane)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusion only. Prove or refute the claim
below independently, with your own complete proof.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet `problems/N123-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/flotation-homothety-revolution/` (constructor report, code, audits, other briefs, other reconstructions, `AUDIT.md`); every other folder under `targets/`;
`STATE.md`, `PROGRESS.md`, planning notes; the git history of this target.

## Setting
K ⊂ ℝ² is a convex body with K = −K, |K| its area, 0 < δ < |K|/2, and t_δ(θ) is the number with |K ∩ {⟨x,θ⟩ ≥ t_δ(θ)}| = δ (θ a unit vector).
*Body of flotation* (convex floating body): K_δ = ⋂_θ{x : ⟨x,θ⟩ ≤ t_δ(θ)} (on the sheet: K^D with D = δ/|K|).

## Claim
**Q1 (main claim).** Let K ⊂ ℝ² be a convex body with K = −K. If K_δ = λK for **one** δ ∈ (0,|K|/2) and some λ > 0, then K is an ellipse.
No smoothness, no closeness to the disc or to an ellipse, no axis of symmetry, no restriction on δ or λ is assumed.

Partial success is useful. Say exactly what you prove, for example: the statement for smooth strictly convex K; for K with an axis of symmetry; for a range of λ.

**Q2 (literature).** Q1 is not in print. Known before for one fixed density: symmetric bodies near the disc (Alfonseca, Nazarov, Ryabogin, Stancu, Yaskin), small δ depending on K (Schütt–Werner, Stancu, Werner–Ye), limit cases. Check this yourself, also in the literature on outer (dual) billiards:
∂K is an invariant curve of the outer billiard map about λK, so the claim says that an origin-symmetric table which is homothetic to one of its invariant curves is an ellipse. Say also whether Q1 answers the Question on the sheet N123.

## Known facts that you may use after checking their hypotheses
- (Meyer–Reisner, *A geometric property of the boundary of symmetric convex bodies and convexity of flotation surfaces*, Geom. Dedicata 37 (1991), Theorem 3) For a symmetric convex body K and 0 < δ < |K|/2 the convex floating body K_δ is strictly convex, and every line that cuts off area δ supports K_δ exactly at the midpoint of its chord. Open the source and state it exactly before you use it.

## What to deliver
- Verdict for Q1: VALID (with your own complete proof), INVALID (with a counterexample), or NOT RECONSTRUCTED (with the precise missing step and what is proved).
- Every regularity step must be justified from the equation K_δ = λK alone. Every degenerate configuration (intervals of constancy, corners, segments in the boundary) must be treated.
- Constants are not to be chased. Numerics are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).

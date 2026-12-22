Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `buoyancy-homothety-planar`; Question 2 of Zawalski, arXiv:2507.11850, in the plane; belongs to the sheet N123)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the sheet `problems/N123-*/problem.tex`; the literature (third-party sources only in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/buoyancy-homothety-planar/`; everything in `targets/flotation-homothety-revolution/`, `targets/homothety-*`, `paper/flotation-homothety*`; `/tmp/work/flot/`; `STATE.md`, `PROGRESS.md`; the git history.

**Write only** `targets/buoyancy-homothety-planar/blind_reconstruction_A.md` and code in `targets/buoyancy-homothety-planar/code_blind_A/`.

## Setting
K ⊂ ℝ² is a convex body (compact, convex, with interior points), |·| is the area, e(φ) = (cos φ, sin φ), 0 < δ < |K|. For every φ let t(φ) be the number with |{x ∈ K : ⟨x,e(φ)⟩ ≥ t(φ)}| = δ, and let g(φ) be the centroid of the cap C(φ) = {x ∈ K : ⟨x,e(φ)⟩ ≥ t(φ)}. The **body of buoyancy** B_δ(K) is the convex body with the support function φ ↦ ⟨g(φ),e(φ)⟩ = max_{ψ} ⟨g(ψ),e(φ)⟩; its boundary consists of the points g(φ). An ellipse is the image of the closed unit disc under an invertible linear map (so its centre is 0), or a translate where this is said.

## Claims
**P1 (main claim).** Let K = −K. If B_δ(K) = λK for ONE δ ∈ (0,|K|) and some λ > 0, then K is an ellipse. (No smoothness, no closeness to a disc, no axis of symmetry other than the centre, no restriction on δ or λ.)
**P2 (no symmetry).** Let the centroid of K be 0. If B_δ(K) = λK for one δ ∈ (0,|K|) and some real λ ≠ 0, then K is an ellipse with centre 0.
**P3 (corollary).** Let B_δ(K) = λK + a for one δ ∈ (0,|K|), a real λ ≠ 0 and a vector a. If δ = |K|/2, or if K is mapped to itself by an affine map with exactly one fixed point, then K is an ellipse (with centre at the centroid of K).
**P4 (literature).** P1 for δ ≠ |K|/2 and P2 are not in print. Known: P1 for δ = |K|/2 (centroid body; planar case of the eighth problem of Busemann and Petty); bodies close to the disc (thesis, DOI 10.14288/1.0452427). P1 answers Question 2 of Zawalski for n = 2 and K = −K.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (failing step or counterexample), or NOT RECONSTRUCTED (with the precise missing step). P1 has priority, then P2.
- If a hypothesis has to be changed, give the corrected statement.
- State every imported result with its exact hypotheses, and check them. Pay attention to regularity: K is a general convex body.
- Numerics are evidence only (at most 1 core, `nice -n 10`).

**Times (Pacific, 21 December 2026).** First version with a verdict table by 17:25; report due 17:45; hard limit 17:55. If you are done earlier, finish earlier.

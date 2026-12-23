Curated by Paata Ivanisvili.

# Blind reconstruction B (level 2) — statements and key lemmas (target `buoyancy-homothety-planar`, on problem N123)

Level 2: you get the claimed theorem and the statements of the key lemmas, without proofs. You prove the lemmas and the theorem yourself.

**Allowed reading:** this brief; `targets/ROLES.md`; `/tmp/work/supp/RULES_SUPP.md`; the sheet `problems/N123-*/problem.tex`; the literature (third-party sources only in /tmp, in a folder with a unique name).
**Forbidden:** every other file in `targets/buoyancy-homothety-planar/`; every other folder under `targets/`; `paper/`; `STATE.md`, `PROGRESS.md`; the git history.
**Write only** `targets/buoyancy-homothety-planar/blind_reconstruction_B.md` and code in `code_blind_B/` there.

## Setting
K ⊂ ℝ² is a convex body (compact, convex, non-empty interior), |K| its area, e(φ) = (cos φ, sin φ), e′(φ) = (−sin φ, cos φ). For 0 < δ < |K| and every φ let {y ∈ K : ⟨y, e(φ)⟩ ≥ t(φ)} be the cap of area δ, and let g(φ) be its centroid. B_δ(K) is the convex body bounded by the curve g ("body of buoyancy").

## Theorem
**P2.** Let the centroid of K be 0 and let B_δ(K) = λK for one δ ∈ (0, |K|) and some real λ ≠ 0. Then K is an ellipse (centred at 0). No smoothness, no symmetry is assumed.
**P1** (special case): K = −K.

## Key lemmas (statements only)
Reduce to λ > 0. Then K is strictly convex with a boundary that is regular enough for what follows (prove what you need); X(φ) is the boundary point with outer normal e(φ), and λX(φ) = g(φ). For a quadratic form Q on ℝ² with bilinear form Q(·,·) put G_Q(φ) = Q(X(φ), e′(φ)); up to a positive factor this is half the derivative of Q along ∂K.
- **L1 (two identities).** Let A ⊂ ∂K be the arc of the cap at φ (positively oriented), w(y) = ⟨y, e(φ)⟩ − t(φ) the height above the chord, v(y) = the coordinate along e′(φ) measured from the midpoint of the chord. Then 2λδ·G_Q(φ) = ∫_A w dQ and 2λδ·G_Q′(φ) = ∫_A v dQ (up to the sign convention, which you fix). Moreover ∫_{∂K} L dQ = 0 for every affine function L.
- **L2.** If K is not an ellipse, the forms Q ≠ 0 that are constant on some arc of ∂K are, up to factors, countably many.
- **L3.** If Q is constant on no arc of ∂K and G_Q has at most four sign changes on ∂K, then no φ satisfies G_Q(φ) = G_Q′(φ) = 0; so G_Q has exactly four zeros, all simple.
- **L4.** For every φ there is, up to a factor, exactly one form Q ≠ 0 with G_Q(φ) = G_Q′(φ) = 0.
- **L5 (conclusion).** From L2–L4 and a path argument in the sphere of forms, starting at Q(y) = ⟨y, e(0)⟩², K is an ellipse.

## What to deliver
VALID (complete proof), INVALID (failing step or counterexample) or NOT RECONSTRUCTED (precise missing step) for each of L1–L5, P1, P2. If a lemma is false as stated but a corrected form suffices, say so. Any other complete proof of P2 is equally good. Also state (with proof or reference) what is known for δ = |K|/2.

Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `flotation-homothety-revolution`, problem(s) N123)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N123-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/flotation-homothety-revolution/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/flotation-homothety-revolution/blind_reconstruction_A.md` and code in `targets/flotation-homothety-revolution/code_blind_A/`.

## Setting
K ⊂ ℝⁿ is a convex body with K = −K, 0 < δ < |K|, and t_δ(θ) is the number with |K ∩ {⟨x,θ⟩ ≥ t_δ(θ)}| = δ (θ a unit vector).
*Body of flotation* (convex floating body), for δ < |K|/2: K_δ = ⋂_θ{x : ⟨x,θ⟩ ≤ t_δ(θ)} (on the sheet: K^D with D = δ/|K|).
*Body of buoyancy:* the convex body B_δ(K) with the support function h(θ) = (1/δ)∫_{K∩{⟨x,θ⟩ ≥ t_δ(θ)}}⟨x,θ⟩dx (it is the convex hull of the centroids of the parts of volume δ that are cut off by hyperplanes).
The group O(p)×O(q) acts on ℝ^p×ℝ^q by (y,z) ↦ (Uy,Vz); p, q ≥ 1. An ellipsoid is a linear image of the unit ball (centred at 0).

## Claims
**P1 (main claim).** Let p, q ≥ 1, n = p+q, and let K ⊂ ℝⁿ = ℝ^p×ℝ^q be a convex body invariant under O(p)×O(q). If K_δ = λK for **one** δ ∈ (0,|K|/2) and some λ > 0, then K is an ellipsoid. No smoothness, no closeness to the ball or to an ellipsoid, no restriction on δ or λ is assumed.
(If you cannot get the general case, the cases n = 2 (p = q = 1) and q = 1 (bodies of revolution) are already useful; say what you prove.)
**P2 (special cases).** P1 contains: (a) every origin-symmetric planar convex body with an axis of symmetry, and every origin-symmetric planar convex body K with SK = K for some linear S with S² = Id, S ≠ ±Id; (b) every origin-symmetric convex body of revolution in ℝⁿ, n ≥ 2.
**P3 (body of buoyancy).** Let K be as in P1. If B_δ(K) = λK for one δ ∈ (0,|K|) and some λ > 0, then K is an ellipsoid.
**P4 (literature; relation to the sheet).** P1 and P3 are not in print; before, for one fixed density only bodies near ellipses (planar), small δ depending on K, and limit cases were known. Check this (Schütt–Werner; Werner–Ye; Stancu; Meyer–Reisner; Bárány–Larman; Zawalski 2025; Angst and coauthors; Florentin–Ryabogin–Schütt–Werner and other works of 2024–2026 on
floating bodies, bodies of flotation and buoyancy; Ulam's problem 19). Say also which part of the Question on the sheet N123 is answered.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).

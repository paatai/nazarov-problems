Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `busemann-petty-8-revolution`, problem(s) N113, N112, N108)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N113-*/problem.tex`, `problems/N112-*/problem.tex`, `problems/N108-*/problem.tex`; the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/busemann-petty-8-revolution/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/busemann-petty-8-revolution/blind_reconstruction_A.md` and code in `targets/busemann-petty-8-revolution/code_blind_A/`.

## Setting
σ is the surface measure on S^{n−1}. For an origin-symmetric convex body K in ℝ^n (n ≥ 2): h_K, ρ_K are its support and radial functions, S_K its surface area measure, A_K(θ) = |K ∩ θ^⊥|_{n−1}, IK the intersection body (ρ_{IK} = A_K), ΠK the
projection body, h_{ΠK}(u) = |K|u^⊥|_{n−1}, K° the polar body. A body of revolution is a convex body invariant under all rotations about a line through the origin.
- (P8) S_K = C A_K^{n+1}σ for some C > 0 (as measures; no regularity is assumed). This is Problem 8 of Busemann and Petty.
- (P5) h_KA_K = C on S^{n−1} for some C > 0. This is Problem 5.
- (P2) Π²K = cK for some c > 0.
All three are invariant under GL(n) (up to the constants).

## Claims
**P1.** For every n ≥ 3, every origin-symmetric convex body of revolution in ℝ^n that satisfies (P8) is an ellipsoid. No smoothness or closeness to the ball is assumed.

**P2.** For every n ≥ 3, every origin-symmetric convex body of revolution in ℝ^n that satisfies (P5) is an ellipsoid, again without further assumptions. (For even n this is on the N112 sheet; new for odd n, including n = 3.)

**P3.** For every n ≥ 2 and every origin-symmetric convex body K satisfying (P8): |IK||(IK)°| ≤ |K||K°|, with equality if and only if K is an ellipsoid.

**P4.** Let p, q ≥ 1, n = p+q ≥ 3, and let K ⊂ ℝ^p × ℝ^q be a convex body invariant under O(p)×O(q). (a) If K satisfies (P8), it is an ellipsoid. (b) If p, q ≥ 2, K satisfies (P5), and ∂K is C² with positive Gauss curvature, then K is an ellipsoid.

**P5.** Let n ≥ 3 and let K ⊂ ℝ^n be a strictly convex body of revolution satisfying (P2). Then K is an ellipsoid. Consequently the convex bodies of revolution in ℝ³ satisfying (P2), in particular those with ΠK = TK for some T ∈ GL(3), are exactly the centred ellipsoids of
revolution and the centred circular cylinders.

**P6 (literature).** P1, P2 for odd n, P3, P4 and P5 are not in print. Check this (Petty; Lutwak; Alfonseca–Nazarov–Ryabogin–Yaskin; Saroglou–Zvavitch; Milman–Shabelman–Yehudayoff; Weil; Schneider; anything of 2023–2026).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1, P5, P2, P3, P4, P6.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).

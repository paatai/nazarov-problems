# AUDIT — central-section-perimeters (N114; also N115)

## First pass (constructor A; `constructor_A.md`, md5 83e93521d40c4f05a2b22e4e1c22343f, commit faa4f09d)
Claims: §1 exact formulas (per = 2π + Rf + N(f), N ≥ 0; integration by parts along great circles: per_{ρ1} − per_{ρ2} = Rg + I[Vg] with no
derivative on g = ρ1 − ρ2); **Lemma X** (the X-ray transform on SS² ≅ SO(3) gains half a derivative: ‖IF‖_{H^{1/2}} ≤ C_X(‖F‖ + ‖∂_ψF‖),
C_X = 14.57); Lemma 3.2 (the weight); **Theorem A** (C²-local uniqueness: even ρ1, ρ2 with ‖∇ρ_i‖_∞, ‖∇²ρ_i‖_∞ ≤ 0.1 min ρ and equal section
perimeters coincide; stability estimate); **Corollary A.1** (a star body with ‖ρ/r − 1‖_{C²} ≤ 0.09 and constant perimeters c is (c/2π)B);
§4 (C²-continuous families through the ball are trivial; analytic case known, Rusu 2008); §5 (finite-dimensional theorem); **Theorem B**
(bodies of revolution: C¹, or convex with no smoothness, with constant perimeters are balls; zone-local form) and Theorem B′; **Theorem C**
(non-convex Lipschitz star bodies of revolution arbitrarily close to the ball with constant perimeters); §8 polytopes (conditional);
§10 numerics.
- Hostile audit A (bc-a2fb6543…, `audit_hostile_A.md`, md5 83dd53ed524383b062f037e11231f22e), finished 07:24 PT: **no fatal or serious error.**
  VALID: §1 formulas, Lemma X, §4, §5, §10 numerics. VALID WITH FIXES: Theorem A (notation only; the closing margin 0.9847 < 1 is rigorous),
  Theorems B, B′ ("Lipschitz" must read "locally Lipschitz": a double cone's profile has unbounded slope at the pole), Theorem C (write out the
  local existence and the a priori bound; reproduced independently numerically). §8 correctly labelled conditional. Novelty: Theorems A and C
  NEW AS FAR AS WE CAN TELL; Lemma X: method standard (the numerically sharp constant is 2π, not 14.57); Theorem B: the C¹ case is KNOWN (HNRZ,
  unpublished, as reported in the RYZ survey), the convex non-smooth case and the zone-local form new as far as we can tell.
- Blind reconstruction A, level 1 (bc-4f7e10d9…, `blind_reconstruction_A.md`, md5 7e329bc8b925f85fc20dfd0b400e3f23), finished 07:27 PT, from
  `blind_statements_A.md`: R1 (Lemma X; sharp constant 2π√K with coth(π/2) ≤ K ≤ 1.103, so C_X ≤ 6.60), R2 (Theorem A with 0.1 — the Hessian is
  the covariant Hessian on S²; closes with a wide margin, also with C_X = 14.57: 4.54 < 5.01; stability constant ≤ 0.2772), R3 (families, by
  connectedness from the corollary), R4 (bodies of revolution, both cases; C¹ away from the poles suffices), R5 (explicit non-convex
  construction; perimeters confirmed numerically) — all **proved** independently. The blind found that the coordinator's paraphrase in
  `blind_statements_A.md` ("is rB") was misworded (e.g. ρ ≡ 1.05, r = 1); the correct statement, as in the constructor's Corollary A.1, is that
  K is the ball (c/2π)B.

## Coordinator's verdict (07:28 PT)
**VERIFIED (hostile audit + blind reconstruction), with the fixes of `audit_hostile_A.md`:** **Theorem A — C²-local uniqueness for perimeters
of central sections: two origin-symmetric star bodies whose radial functions satisfy ‖∇ρ_i‖_∞, ‖∇²ρ_i‖_∞ ≤ 0.1 min ρ and whose central sections
have equal perimeters coincide, with a stability estimate**; Corollary A.1 — **constant section perimeters force a ball in a C²-neighbourhood of
the ball** (‖ρ/r − 1‖_{C²} ≤ 0.09); C²-continuous families through the ball are trivial; Lemma X (the smoothing estimate on SS²; method
standard); Theorem B — every origin-symmetric convex body of revolution (no smoothness) and every C¹ one with constant section perimeters is a
ball (C¹ case known from HNRZ); **Theorem C — without convexity the answer is negative: non-convex Lipschitz star bodies of revolution
arbitrarily close to the ball have constant section perimeters.** New as far as we can tell: Theorems A, C and the convex case of B. Open: the
Hausdorff-local problem for convex bodies (missing: curvature control for convex near-solutions) and the global questions.
**N114: PARTIAL (modest-to-stronger: it settles the near-ball question in C²).** **N115** (the uniqueness version, whose local case is listed as
open in ANRY23 §7): **PARTIAL (modest)** by Theorem A (local uniqueness for bodies C²-close to the ball). Paper: `paper/central-section-perimeters/`.

## Later (22 December 2026)
The global uniqueness question N115 has the answer NO: `targets/central-section-perimeters-2/AUDIT.md`. The results of this file are not affected (Theorem A concerns bodies C²-close to the ball); N114 stays open.

Curated by Paata Ivanisvili.

# Blind reconstruction U — statements-only brief (target `flotation-homothety-revolution`, problem N123)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusion only. Prove or refute it with your own complete proof.

**Allowed reading:** this brief; `targets/ROLES.md`; `/tmp/work/supp/RULES_SUPP.md`; the problem sheet `problems/N123-*/problem.tex`; the literature (third-party sources only in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/flotation-homothety-revolution/`; every other folder under `targets/`; `paper/`; `STATE.md`, `PROGRESS.md`; the git history.

**Write only** `targets/flotation-homothety-revolution/blind_reconstruction_U.md` and code in `targets/flotation-homothety-revolution/code_blind_U/`.

## Setting
K ⊂ ℝⁿ is a convex body, 0 < δ < |K|, and for a unit vector u let t(u) be the number with |K ∩ {⟨x,u⟩ ≥ t(u)}| = δ. The *body of buoyancy* B_δ(K) is the convex body with the support function h(u) = (1/δ)∫_{K∩{⟨x,u⟩ ≥ t(u)}}⟨x,u⟩dx.
K is *unconditional* if it is invariant under the reflections in all coordinate hyperplanes. An ellipsoid is a linear image of the unit ball (centred at 0).

## Claim
**U1.** Let n ≥ 2, and let K ⊂ ℝⁿ be a convex body that is unconditional, or a linear image of such a body. If B_δ(K) = λK for **one** δ ∈ (0,|K|) and some λ > 0, then K is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed.
(The sheet has this for bodies invariant under O(p)×O(q). For δ = |K|/2, when B_δ(K) is the centroid body, U1 is in an unrefereed preprint cited on the sheet. If you cannot get all δ, or only n = 3, say what you prove.)
**U2 (literature).** For δ ≠ |K|/2 the claim U1 is not in print. Check this.

## What to deliver
VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step).

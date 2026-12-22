Curated by Paata Ivanisvili

# AUDIT — target `dilation-transport-2` (N105, dimension at least two; eighteenth pass; 22 December 2026, PT)

**Question of the source** (Bobkov–Nazarov 2007, §1, p. 56): "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one." Dimension one was answered in the second pass of the target `dilation-transport`. This target treats the two problems on dimension n ≥ 2 that the project's paper left open.

**Condition (I).** T maps C into the closure of K and pushes the normalized restriction of μ to C onto μ; B = K∖A has at most the proportion δ of every initial piece [x,y], y ∈ [x,T(x)], for every x ∈ C.

## Verdict (22 December 2026, 01:08 PT): VERIFIED — partial result for N105

| Statement | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| Theorem 1: Knothe map, K = (0,1)^n, every n ≥ 2, every δ: compact C with μ(C) → 1 and B with (I) and μ(B) ≥ (δ + c·min(δ,1−δ))(1−μ(C)), c > 0 absolute | VALID (F1) | VALID, own proof, c = 1/96 |
| Theorem 2: the same for the Brenier map, K = disc (n = 2) or disc × (0,1)^{n−2} | VALID (F2) | VALID, own proof, c = 1/96 |
| Corollary 3: (I) does not imply μ(A) ≥ φ_{κ,δ}(μ(C)) | VALID (F3) | VALID |
| Addition: Theorem 2 for K = (0,1)^n | not in the audited file | Theorem 2′ (Section 7); read line by line by the recorder, no gap |

The two proofs are different. Constructor: the layer K∖C lies at the boundary of K and its inner boundary has ripples whose wave length is comparable to the thickness; for the disc the Brenier map is explicit (holomorphic functions). Blind reconstruction: a model with one triangular hole and the map (X,Z) ↦ (X+1, Z−V(X)), many small copies of it, compactness for the perturbation; for the Brenier map a glued convex potential with constant Jacobian. Both use the same principle: (I) restricts only initial pieces, so mass may be moved from the first to the second half of the segments, and this is a gain where the segments spread out.

*Independence.* The audit was finished (01:01 PT) before the auditor opened the reconstruction. The recorder is the same reader as the auditor. After the audit this reader checked Sections 2–7 of the reconstruction line by line and found no gap. So the addition (Brenier map on the cube) has one author and one check; the sheet says so.

## Files
- `constructor_A.md`: audited version md5 329c37156c1a0f1fa22194b15d56dd92 (21 December 2026, 23:44 PT); with the new Section 13 (errata F1–F6, addition) md5 6a568b03a75d77cf75af53d074edf62b.
- `audit_hostile_A.md`: md5 b2d8c1e2048555634700a06021ca7b78, 01:01 PT.
- `blind_statements_A.md`: md5 8ea2fa037bff82d0787fbe42c11758b4; `blind_reconstruction_A.md`: md5 b0e211712d7c40b381990285b2c80b68, 00:49 PT.
- `code_A/`: evidence only.

## Fixes
F1–F6 are applied as errata (Section 13 of `constructor_A.md`) and in the text of the sheet. All are minor; no argument changes. F5 is about wording: the map for the cost |x−y| is a localization argument and is not counted.

## What is settled
1. Paper, Problem `prob:highdim`: **no**, for the Knothe map and for the Brenier map, every n ≥ 2, every δ ∈ (0,1), every κ ≤ 1/n.
2. Paper, Problem `prob:K2` (Proposition K2 without the monotonicity hypothesis (b)): the statement asked for is **false**, for every δ and every κ ≤ 1/2. This also closes the "missing lemma" of the second and third passes in `targets/dilation-transport/AUDIT.md`: it does not hold.
3. Paper, Problem `prob:other-kappa`: the second half is answered (whole segments are not enough for the Knothe map of the uniform measure on a cube, n ≥ 2, κ ≤ 1/n). The half on the line, κ ≠ 0, is open.

## What stays open (N105 stays PARTIAL)
For n ≥ 2: whether the sharp inequality has a proof by transport. Not excluded are proofs through the Knothe or the Brenier map that use the δ-property on other segments, and proofs through other maps (adapted to C, or maps from a model measure). In the examples C is not contained in A_δ; by the theorem of Bobkov and Nazarov it cannot be.

## Known and new
Theorems 1, 2 and Corollary 3, and the addition: new as far as we can tell (two independent searches on 22 December 2026; none of the works citing the source studies which maps carry enough information). Known: the parametrization of the planar solutions of det D²ψ = const by holomorphic functions; the needle argument for the cost |x−y| (Klartag, Tsuji).

## Statements in `paper/dilation-transport/main.tex` (version 2, final) that are now outdated; not changed here
Lines 93 ("other values of κ are open"), 128 (list of further results), 156 and 799 ("remains open", with a reference to the problem that is now answered), 547 ("We have not tried to extend …"), 879–881 (`prob:highdim`), 883–885 (`prob:K2`), 887–889 (`prob:other-kappa`, second half).

Recorded on the sheet N105 at 01:08 PT (Theorem 1 there is the result of this target).

Curated by Paata Ivanisvili

# AUDIT — target `basins-at-maximum-order` (problem N067, part (b); 22 December 2026, PT)

**Claims.** f, U, M(p), A(p), P⁰ as in `../maxima-tail-exponential/AUDIT.md`.
1. (Theorem 1) P⁰{M ≥ m} ≥ e^{−Cm} for all integers m ≥ 1, with an absolute constant C.
2. (Corollary 2) With the upper bound of `../basin-counts-chains`: e^{−Cm} ≤ P⁰{M ≥ m} ≤ Ce^{−cm} for m ≥ 1 and e^{−Ca} ≤ P⁰{|A(p)| ≥ a} ≤ Ce^{−ca} for a ≥ 1.
3. (Theorem 3, cheap branching; deterministic) For all h ∈ [1,3] and δ > 0 there are an integer n and a real polynomial p such that J(z) = e^{z²/2} + e^{−h−z²/2} + p(z²) and u = log|J| − ½|z|² satisfy |u(x)| + |u′(x)| ≤ δe^{−x²/4} for real x, while u(iy) = (1/n) log(e^{−ny²} + e^{−nh}) + O(δe^{−y²/4}). So a side crest whose level is lower by h can be attached to a flat crest with a disturbance as small as one likes.

Claims 1 and 2 are the same as in `../maxima-tail-exponential` (found earlier on the same day, by another construction). New here: claim 3 and a third construction of the tree.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 0f41c78235e45abe14f20192d973329c (09167745e3bca5f7e22db5261fed9ebb before the errata; this is the audited version) | statements and proofs |
| `audit_hostile_A.md` | 9e58f45bde15b02abe85b789186dac2f | hostile audit |
| `blind_reconstruction_A.md` | 5772a50cdc1744b52fbe03fd81aff3ca | blind reconstruction, level 1 |
| `blind_statements_A.md` | 1fde65a89d15407a77d7e61112bc33cb | the statements given to the blind reader |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerics (evidence only) |

## Verdicts: VERIFIED
- **Hostile audit A** (verdict 22 December 2026, 05:22 PT; final 05:30 PT): Theorem 3 VALID; Theorem 1 VALID WITH FIXES (W1, W2: two sentences of definition; no estimate changes); Corollary 2 VALID. Two complete readings with all inequalities derived again; numerical tests of the lemmas with the parameter relations of the proof, and of trees with up to two generations of branches (softer parameters).
- **Blind reconstruction A** (level 1, from `blind_statements_A.md`; first complete version 22 December 2026, 05:03 PT, final version 05:36 PT): the three statements VALID, own complete proofs, no correction. The reader discloses that he had seen Statement 3 before he solved Statement 1.
- *Third reading.* The recorder (who is the hostile auditor) opened the blind reconstruction after his own verdict was on file and checked its Sections 1–6 line by line in the version of 05:02 PT: no error; one justification was too short (the bound [J_0] ≥ 1/50 in Section 5.4) and is repaired in the final version. He also read all later changes: notation, a self-contained proof of Šidák's inequality by the Brunn–Minkowski inequality, and Section 7 (remarks, numerics, literature).

**The two proofs** use the same function at a branching point, T(z) = (e^{nz²/2} + e^{−nh−nz²/2})^{1/n}, corrected by a polynomial in z² (Hahn–Banach on a strip). They differ in the rest:
| | constructor | blind reader |
|---|---|---|
| tree | two side crests start at each branching point, on both sides; levels are kept together by a choice of h from a finite set | a side crest crosses the main crest at its centre; fixed heights e^{2i}; h follows |
| slopes | exponential profiles, θ near a branching point against θ/n² on the side crest; an odd density makes the action of the main crest second order | smooth steps κ and κ^{3/2} (normal distribution functions) |
| invariant set | strips, wider near the foot of a side crest | strips joined by the hyperbolic crosses \|xy\| < β |

## Fixes
W1, W2 and the remarks O1, O2 of the audit: in `constructor_A.md`, "Errata after the audit".

## Known / new
New as far as we can tell; searches and credits as in `../maxima-tail-exponential/AUDIT.md`; the blind reader searched on his own after his proofs were written (05:07–05:10 PT), with the same result. Classical: density of polynomials for the weight e^{−c|x|} (Bernstein's problem).

## Status
N067 is solved, already by `../maxima-tail-exponential`. This target adds a third proof of the lower bound and Theorem 3 to the sheet.

Recorded on the sheet N067, 22 December 2026.

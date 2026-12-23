Curated by Paata Ivanisvili

# Audit record: `reflectionless-positive-pairs` (N051; N052, part (b))

Target: is every n-AD-regular measure on ℝ^d that is reflectionless for the n-Riesz transform a multiple of 𝓗ⁿ on an n-plane (2 ≤ n ≤ d−2)? Earlier parts: `targets/constant-potential-flat/AUDIT.md`, `targets/reflectionless-higher-codimension/AUDIT.md`; paper `paper/reflectionless-higher-codimension` = [P].

## Verdict (22 December 2026, 09:10 PT): VERIFIED — partial
The general case 2 ≤ n ≤ d−2 is open. N051 and N052 stay partial.

Notation: Σ = support (G on the sheets), S = singular set (closed), u = potential, V = ϖ𝓗ⁿ⌞Σ with a weight ϖ between two positive constants, δV = its first variation. *Good pairs:* d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12.

| Statement of `constructor_A.md` | Hostile audit A (22 December, 08:55 PT) | Blind reconstruction A (level 1; 22 December, 08:59 PT) |
|---|---|---|
| Theorem 1: in the family 𝖪_{α,β} all multipliers are nonnegative only for nonnegative multiples of the kernel 𝖡 of [P], and, except for 0, only for good pairs (all real 1 < s < d) | VALID; its use as answer to question (1) needs a clause (F1) | VALID (Statement 1), own complete proof, with an own proof of the criterion |
| Theorem 2: if (n−1,d−1) is good, a conical measure that is not flat has S = {0} | VALID | VALID (Statement 2), own complete proof |
| Theorem 3 (all pairs): (a), (b) flat if V, or its part on a set of positive measure where u is constant, is stationary; (c) \|δV\|(B(x,r)) ≥ c r^{n−1} for x ∈ S; (d) flat if \|δV\|(B(0,R)) = o(R^{n−1}) | VALID | VALID (Statement 3), own complete proof |
| Theorem 4 (all pairs): if \|δV\|(U) < ∞, then 𝓗^{n−1}(S∩U) = 0 and \|δV\|(S∩U) = 0 | VALID | VALID (Statement 4(a)), own complete proof, different |
| Corollary 5 (all pairs): no boundary part; S∩U = ∅ if the mean curvature is in Lⁿ_loc; flat if it is in Lⁿ | VALID | VALID (Statement 4(b)) |
| Proposition 6 (good pairs): behaviour of the truncated quadratic form in the scale | VALID | VALID (Statement 5) |

The two checks are independent. The auditor printed the first 300 bytes of the blind report (title, date, clock times) by mistake and disclosed it; no mathematics was seen. The recorder is the hostile auditor.

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | a5387290b5be1f99da2ec438b918231d | audited version 988bae9dc82278f83e37d746a6601d49; after that only Section 13 (errata) was added |
| `audit_hostile_A.md` | 0f11c69a4ea31febcb6c36446683a578 | final |
| `blind_statements_A.md` | d0fb618cdb617aee82ed0a2beeb22f27 | level 1: definitions and statements only |
| `blind_reconstruction_A.md` | 5d14bcd0afaab0a23fb99d66df663214 | version 2, final; no correction of a statement was necessary |
| `SKETCH.md` | 67d5920e36b6e3f45a0490519a858f7f | order of the ideas |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerical checks; no proof depends on them |

A first ready note of 08:03 PT (md5 842a58515c12cc9162abac2d1f3e534f) was withdrawn by its author at 08:06 PT and counts for nothing.

## Black boxes
- [P] (final, two paper audits), Sections 2, 3.1, 3.2 for Theorem 3; for Theorem 4 also (F3), (F4), (F5); Lemma 5.3 and Theorem 3(i) for the good pair (n−1,d−1) in Theorem 2; Section 5 for Proposition 6.
- `targets/riesz-square-function` for Theorem 1 (the blind reconstruction does not need it).
- Classical: monotonicity formula and compactness for varifolds (Allard 1972), differentiation of Radon measures.
No circular use. Theorems 3 and 4 use no positivity of a quadratic form.

## How the two proofs differ
1. *Theorem 3(a).* First proof: Green's formula on G×(0,∞) for ũ−τ and s|X|^{−n−1}, with cut-offs. Second proof: two monotone averages of s·ũ over balls in ℝ^{d+1}. Both give the same scale invariant integral, and then a flat blow-down.
2. *Theorem 4.* First proof: density bounds for |δV| on a part of S, averages at one scale, second blow-up at a Lebesgue point; the limit is a union of half-planes, excluded by Stiemke's lemma together with Theorem 3(b) or the lemma on touching balls. Second proof: the singular set of the limit is the whole carrier of δV; averages over many scales and over large balls; a growth argument shows that the direction of δV is orthogonal to the edge; the boundedness of the truncated Riesz transforms at a point of the edge produces a stationary weight, so that Theorem 3(b) is enough.
3. *Theorem 1.* The second proof contains a new proof of the criterion for good pairs (convolution with a kernel that does not increase the number of sign changes).
4. *Theorem 2.* The same idea. In the second proof the potential of the cross-section is constant on its support, not only affine.

## Third reading (recorder, 22 December 2026, 09:02–09:10 PT)
`blind_reconstruction_A.md`, Sections 3–5: product lemma; identities (4.5), (4.6); passage to the blow-down; compactness; class of limits, averages over scales, structure of the limit, weight from (F3). **No gap and no error.** The auditor had read the proofs of `constructor_A.md` line by line twice.

## Fixes required by the audit (its Section 8)
| No. | Fix | Where it is done |
|---|---|---|
| F1 | Theorem 1 concerns real densities; the method needs nonnegative ones | errata E1; on the sheet N051 the sentence says "on all real densities" |
| F2 | *Remark* in the proposed sheet text says too much | errata E2; replaced on N051 |
| F3 | clarity in 6.2 | errata E3 |

All fixes are applied.

## Statements with one check only
*On the sheets* (short consequences; hostile audit only):
1. The list of the pairs that are new in Theorem 2: (4,d) for d ≥ 16, (5,13), (5,14), (5,15), (5,16), (6,12), (6,13), (8,13), (12,16) (by hand and by program for d ≤ 120).
2. Flatness if one component of Σ∖S is a closed C² minimal submanifold, and for locally finite unions of convex polyhedra. *Update (22 December 2026, 23:18 PT):* items 1 and 2 have been checked since then. They are the list (1.6) and Remarks 6.2 and 6.3 of `paper/reflectionless-first-variation`; both paper audits found them correct (in Remark 6.2 two reasons were added). Items 3–6 still have one check only.

*Not on the sheets:*
3. "Addition to Theorem 1" (forms on nonnegative densities, s ≥ 2); written by the auditor, read by nobody else.
4. Good pairs: flat if u(y) ≥ ℓ(y)−C(1+|y|)^{1−δ} on Σ with an affine function ℓ and δ > 0 (auditor; follows at once from Proposition 6(c)).
5. All pairs: flat if u is constant on a Borel set A ⊂ Σ∖S with limsup R^{−n}𝓗ⁿ(A∩B_R) > 0 whose first variation satisfies ∫(1+|x|)^{1−n}d|δ_A| < ∞ (auditor).
6. Identity (9.1) for cones over C² links (author and auditor, with numerical checks).

## Known and new
- *New as far as we can tell:* Theorems 2–4, Corollary 5, Proposition 6 (new content only for 2 ≤ n ≤ d−2; for n = d−1 all these measures are flat). Theorem 1 as a statement about this family; it is of interest for the method only.
- *Known tools:* Green's formula; first variation, monotonicity and tangent varifolds (Allard); dimension reduction (Federer); trace of the Hessian of |x−y|^{1−n} on (n+1)-planes (Choe and others, see [P]); blow-ups at typical points of the boundary part of a first variation for varifolds with a free boundary (De Masi 2021).
- Searches by the author, the auditor and the blind reader (22 December 2026, 08:18–08:59 PT), all short: no result on supports of reflectionless measures and their first variation.

## Open
- *Good pairs, 2 ≤ n ≤ d−2:* only measures with S ≠ ∅, dim(S∩B) ≥ n−1+α and infinite first variation in every ball B centred on S are left.
- *All other pairs,* that is min(n,d−n) = 4 and d ≥ 16, min(n,d−n) = 5 and d ≥ 13, min(n,d−n) ≥ 6: open even for Lipschitz graphs, for C¹ submanifolds and for conical measures (for the pairs in item 1 above only cones with S = {0}).
- The author stopped at 08:55 PT; no way to the open case was found.

## Sentence on Proposition 8.5 of Jaye–Nazarov (2014), sheets N051 and N052
Checked in arXiv:1307.1156 (Definitions 3.2, 3.3, Proposition 8.5) and arXiv:1409.8556 (Lemma 7.1). Proposition 8.5 is stated for *good* measures, that is, with a bound for the regularized Cauchy transforms on L²(μ). Lemma 7.1 holds for every 0 < s < d: for a reflectionless measure with μ(B(x,r)) ≤ Λr^s the regularized transforms of 1, renormalized at infinity, are bounded by a constant. For an AD-regular measure the T(1) theorem then gives the bound on L²(μ). So for d = 2 the condition "if the Cauchy transform is bounded" is no restriction. Both sheets now say this. `paper/flat-reflectionless-measures/main.tex`, l. 117, and `paper/reflectionless-higher-codimension/main.tex`, l. 77, mention the assumption; this is correct, and nothing has to be changed.

## Outdated in earlier files (not changed)
`paper/reflectionless-higher-codimension/main.tex`, l. 194 (end of the introduction: pairs that are not good, "we do not even know whether … if it is conical") and Section 8, l. 909 and last paragraph: not wrong, but Theorems 1–4 now give partial answers.

## Recorded
22 December 2026, 09:14 PT: sheets N051 (Theorems 6 and 7, outline of the proofs, definition of good pairs, list of the open pairs) and N052 (Theorem 5, the same list), status partial on both; one dated line each in `catalog/openness/B_riesz.md` (P091-Q1; P092-Q2/P104-Q1).

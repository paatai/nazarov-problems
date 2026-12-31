Curated by Paata Ivanisvili

# Strict re-reading of green disks, reader 6 (N028, N034, N084, N133)

Thursday 31 December 2026, started 05:13 PT, finished 05:18 PT. Repository state: commit 15d3af6b5 (05:07 PT). The other files `strict_*.md` were not opened. Proofs were not checked again; I noticed no error.

| problem | vote | confidence | class or part that is not covered (quotation) | wording to change |
|---|---|---|---|---|
| N028 | **BACK TO HALF** | 85:15 | "all components of the m-linear Riesz transforms together, with different weights on the functions, if m = 2 and n ≥ 2 (the most usual bilinear case …)"; "target exponents p ≤ 1, and matrix weights"; "a finite family of m-linear Calderón–Zygmund operators" in general | first sentence of the label (text below) |
| N034 | **STAYS GREEN** | 87:13 | none | none needed; one optional sentence |
| N084 | **BACK TO HALF** | 70:30 | "For a closed smooth Riemannian manifold … find the optimal lower bound, in terms of λ" (sheet, problem (b)) | first sentence of the label (text below) |
| N133 | **STAYS GREEN** | 93:7 | none | none needed; two small optional changes |

## N028: back to half

**Question.** Lerner and Nazarov, Section 14: "How much information will be lost on this way?" Open-ended, about an amount; no operators and no target are named. The setting is named: "weighted norm inequalities", "sparse operators A_{S,m}" for all m, and Theorem 17.1 with a weight on every function, all p_i > 1 and "p > 0". So p ≤ 1 is included; the source notes that Li, Moen and Sun had needed "the extra assumption p ≥ 1".

| class | named in | covered? |
|---|---|---|
| all operators together | source | yes, all m, all p (Theorem 1 of the sheet; known in substance) |
| R_1^{(1)},…,R_1^{(m)}, one or different weights, p > 1, n ≥ 2 | sheet, question (b) | yes, exact exponent |
| all components, different weights | sheet, (b): "With which power of the joint characteristic of the weights?" | **no** for m = 2, n ≥ 2 (example: between 1/6 and 1/5) and for some p_i if m = 3, 4 |
| all components, one weight, n ≥ 2, p < 2, mp < 2 + p′ | sheet, (b) | **no**, except n = 3, m = 2 |
| "a finite family of m-linear Calderón–Zygmund operators" | sheet, (b) | **only** these two families, if all functions carry weights; "other families of kernels" are on the open list |
| p ≤ 1 against given operators | sheet, (b): "1 < p_1,…,p_m < ∞"; source, Theorem 17.1 | **no** |
| "matrix weights"; "endpoint" p = 1 for one operator on one weight | sheet, question (a) | **no** |

These classes stand in the question on the sheet, not only in the list of further questions.

**Earlier objections.** Panel 12 asked for the exponents with different weights. The sheet admits: "It is not removed for all components and different weights if m = 2 and n ≥ 2". Panel member C: "What is left of (M2) is the old reason, not a new one. I think that it is too small now to carry the label." That is outvoted, not removed by a theorem (rule 9). All three members also raised p ≤ 1; not removed. Panel 2 had named matrix weights and the pairs of weights that are good for all operators with cancellation; both are still on the open list. (Later panels set these two aside because the source does not ask for them; but the sheet's question (a) does name "cancellation" and "matrix weights".) The results found after the vote do not touch any of these points.

**Would a specialist call it answered?** Largely, but not completely: the label says "solved" and at once names "the most usual bilinear case" among what is not decided. The catalogue (`A2_weights.md`) still calls the question "programmatic; there are many partial answers but no precise target".

**Label (half).** "partial: an open-ended question. Against all Calderón–Zygmund operators together nothing is lost (known in substance). Against the m-linear Riesz transforms a power of the characteristic of the weights is lost; for p > 1 the exact exponent is found in many cases. Not decided: all components together with different weights for m = 2, n ≥ 2 (the most usual bilinear case), some cases with m = 3, 4 or p < 2, target exponents p ≤ 1, other families of operators, matrix weights."

## N034: stays green

**Question.** A remark that names its case: "we know B exactly for x ≤ 1, know it up to an absolute constant factor for x ≥ √3 and do not have any clear idea about what B may be between 1 and √3" (p. 4). Catalogue: "what is 𝔹 on (1,√3)?", "give a formula, or say which splittings τ are extremal". Sheet: "Determine 𝔹(x) for 1 < x < √3: give a formula, or describe the extremal splittings".

**Named class: every x in (1,√3).** Points of an arc: exactly one extremal splitting, and 𝔹 as a maximum over it (Theorem (ii), (iii)). Points outside the arcs, about 96 % of the interval (numerically): it is proved that they have no extremal splitting, and 𝔹 is determined by density and continuity, with error at most C·16^(−n) (Theorem (i), (ii), (iv)). The constant c, which the sheet names too, comes out of the same theorem. Nothing is left out.

**Target.** The source gives it: on [0,1] the function "is calculated exactly", and what it has there is a recursion on the dyadic numbers, continued by continuity. The theorem has the same form. A closed formula is missing, but the source has none on [0,1] either.

**Earlier objections, all removed by the theorem.** "between the points it is open, so the sheet stays partial" (log); no "rigorous description of the extremal splittings" (old sheet); part (C) depended on the computer-assisted identity on [0,1] (not used now). "No formula" is answered by the second form of the question.

**Strongest objection.** At most points 𝔹(x) is reached only as a limit, the ends of the arcs are known only numerically, C is not computed, the proof needs a computer. The label and the list "Not known" say this openly. *Optional sentence for part (iv):* "Finitely many labels also give an upper bound without the constant C, because the maxima for a fixed slope are concave in s" (own tests of panel members B and C; to be proved in the paper first).

## N084: back to half

**Question** (Section 7.4). (b) "It would be interesting to extend Theorem 1.4 and to explore the local asymmetry of the sign distribution for eigenfunctions on higher-dimensional manifolds." (a) "This problem has the following counterpart for harmonic functions … What is the optimal bound for Vol({u > 0}) in terms of its doubling exponent". The metrics of the source are C^∞.

| class | named in | covered? |
|---|---|---|
| (a) harmonic functions, n ≥ 3 | source, sheet, title in the catalogue | yes, (log β)^(1−n): theorem of Z. Wang (preprint), later proof here |
| (b) real-analytic metrics | sheet | yes, sharp order |
| (b) "extend Theorem 1.4", smooth metrics | source | yes, negatively, for every n ≥ 3 |
| (b) "For a closed smooth Riemannian manifold (Mⁿ,g), n ≥ 3, find the optimal lower bound, in terms of λ" | sheet, problem (b) | **no**: 0 < c(n) ≤ α_n ≤ (n−2)/4, c(n) "extremely small and was not computed" |
| (b) "all metric balls D", also much larger than the wavelength | sheet, problem (b); source, p. 3: "on all scales" | **not** for smooth metrics; on the open list |

**Earlier objections.** On 22 December reader 3 named as missing the bound (log λ)^(1−n) for smooth metrics "or the true order". The bound is settled (it is false). Panel member A on the rest: "The true order: **no**, the exponent is open." The panel answered with an argument (the word "optimal" is printed only for harmonic functions), not with a theorem; the catalogue says so itself: "a decision on the printed text, no new theorem" (`C2_nodal.md`, 29 December, 20:50 PT). After Theorem 3, at 19:04 PT, the problem had still been partial. The source calls (a) the "counterpart" of "this problem", and the sheet itself prints "optimal" in (b); by rule 8 the sheet counts.

**Also:** the one sentence with a question mark, (a), was answered first by another author. What this project adds is (b), and there the open remainder lies.

**For green:** a wish to extend a theorem is settled when one knows where it extends and that it fails elsewhere, and a power instead of a logarithm is a failure in substance. If (b) on the sheet had asked only "does Theorem 1.4 extend to n ≥ 3?", I would say green. I do not propose to change the question after the answer.

**Label (half).** "partial: (a) harmonic functions: the optimal bound is (log β)^(1−n) (Z. Wang, preprint 2026; a later proof here). (b) Eigenfunctions, n ≥ 3: for real-analytic metrics Theorem 1.4 extends, with the optimal order (log λ)^(1−n); for smooth metrics it does not extend, a power of λ can be lost. Open: the optimal bound for smooth metrics; its exponent lies between a very small c(n) > 0 and (n−2)/4."

## N133: stays green

**Question.** The source has no question, only a remark on "the sharpness of Theorem 3.6": the constant is at most exp{B/μ(E)^(2+ε)}, and for some spectra not less than exp{B/μ(E)^(1−ε)}. The question for the exact power is ours: "Determine β*; in particular, is β* = 1?" and "what is the optimal power s in the uniform log^s(1+1/|f|)-summability of Corollary 3.7?"

**Named classes.** "for every R", "all Λ with R(Λ) ≤ R", "all measurable E", μ(E) > 0: Theorem 1 covers all of them, with an absolute constant; so β* ≤ 1. Lower bound: R = 1 and arcs; so β* = 1. Second question: every s < 1 uniformly (Theorem 2(a)); s = 1 fails for one smooth f with R = 1 (Theorem 2(b), problem N128). Both printed bounds of the source, 2 + ε and ½ − ε, are replaced by the best possible powers. The logarithm that remains does not matter, because β* is defined as an infimum and the source itself works with ε.

**Earlier objection** (`reverse_audit_2.md`): "Missing. C(E,Λ) ≤ exp(B(R)/μ(E)^β) for one β < 2 and all sets E … Only the value of β* would be 'solved'." Removed by Theorem 1: the value is found. The older results were only for special sets and spectra; this restriction is gone, too.

**Notes.** (1) No panel has voted on N133. The log of 29 December calls N013 and N149, but not N133, "a judgement call"; I agree, since the question has a definite answer. (2) Own small check of the lower bound (60 digits, p = 5, 7, 11, 13): R(S_p) = 1, and the function on the sheet gives log C(J_p,S_p) ≥ 29.5, 41.1, 63.5, 74.4, each more than 2p. (3) *Optional wording:* the first lines of the sheet have log^20, the catalogue has log^17; use log^17 in both. And add to the first lines: "The source only remarks on the sharpness of its bound; the question for the exact power is our formulation."

Curated by Paata Ivanisvili

# AUDIT — target `neighbour-tail-lower` (problem N066; follow-up of `basin-tails` and `basin-counts-chains`; December 2026, PT)

**Claims.** f is the Gaussian entire function, U = log|f| − ½|z|², and the basins are those of the gradient flow of U towards the zeros. N_z is the number of basins that are neighbours of the basin of z.
1. (Theorem 1) There is an absolute constant C with P{N_z ≥ N} ≥ exp(−CN^{7/5}) for all N ≥ 1 and all z ∈ ℂ.
2. (Theorem 2, deterministic) For every n ≥ 1 and N = 2^n − 1 there is an entire function F with a zero a and N saddles, each joined by its two descending separatrices to a and to a zero b_k, the b_k different; this survives all perturbations of a class that has probability at least exp(−CN^{7/5}).
3. (Proposition 3) Properties of the vertex model M(ω) = e^ω(1+2e^{3ω}cos(rω+iλ)), 0.9 ≤ r ≤ 1.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 70989434fde921c331ade4e5b2ed5fa3 | statements and proofs (the audited version; no errata were necessary) |
| `audit_hostile_A.md` | 3aa6259a2e26ad295f50c826e0e9524c | hostile audit |
| `blind_reconstruction_A.md` | e118fcf8d19db3fda14ad4312a5a290d | blind reconstruction, level 1 |
| `blind_statements_A.md` | 2995fa9e8d9c4dd9f46fe11bcbbe12d8 | the statements given to the blind reader |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerics (evidence only) |

## Verdicts: VERIFIED
- **Hostile audit A** (finished 22 December 2026, 04:51 PT): Theorems 1, 2 and Proposition 3 VALID; no mathematical fix. Every line read; own computation in 33-digit arithmetic for n = 2 (three forks, non-symmetric): all connections found, stable under perturbations of relative size 10^{−23}; for larger perturbations they break one after the other, in agreement with the predicted precision e^{−2t}.
- **Blind reconstruction A** (level 1, from `blind_statements_A.md`; finished 22 December 2026, 04:58 PT): all three claims VALID, complete own proofs; no correction of the statements. In Theorem 2(i) it even gets ‖F‖² ≤ CN. Own numerics for N = 3 and N = 7 (all connections found) and for the lay-out of the tree.
- *Third reading.* The recorder (who is the hostile auditor) opened the blind reconstruction after his own verdict was on file and read its proofs completely: no error found.

**The two constructions are different.** Common: a binary tree in a region of area O(N), slopes growing like (number of leaves above)^{1/10}, a fork with a zero on the axis, the theorem of Poincaré–Miranda, Šidák's inequality and the shift of the Gaussian measure.
| | constructor | blind reader |
|---|---|---|
| crests | integrals of coherent states over segments; U is exactly gx − y² along an edge | chains of single coherent states ("cells"); the stream passes from cell to cell through the gap between two zeros |
| parameters | one real parameter for each fork | the relative phases at all crossings, two at each fork |
| tuning | ascending curves from a, which contract; at λ* no curve is modified | descending separatrices, edge by edge, each arriving at a prescribed small offset |
| stability | the angle at a as coordinate ("label"), \|∇ϑ\| = \|∇U\|e^{2t} | offsets at the forks and a recursion for them |

## Fixes
None required. The remarks on wording in Section 5 of the audit are taken over on the sheet: the constant C is very large and not explicit, so the older explicit bound stays on the sheet; the bound also holds for the number of saddles joined to a.

## Known / new
- *Known:* a single crest with a small slope, and the balance between its depth and the contraction of the flow along it (Nazarov–Sodin–Volberg 2007, Section 9.2; there the exponent 8/5 of the distance to the sink, Theorem 1.5).
- *New as far as we can tell:* claims 1–3. No result on the tail of N_z was found (auditor: arXiv, Crossref, zbMATH, HAL, DataCite, OpenAlex citations of the source, two preprint collections, 22 December 2026; blind reader: a short search on arXiv, 22 December 2026).

## Status word and what stays open
The sheet stays **partial**. With the upper bound of `../basin-counts-chains/AUDIT.md`: cN − C ≤ −log P{N_z ≥ N} ≤ CN^{7/5} for all N ≥ 1. Open is the order asked for in Question 12.4: a superlinear lower bound for −log P{N_z ≥ N}, or a cheaper construction. That 7/5 is optimal for constructions of this kind is only a heuristic computation.

*An older heuristic is withdrawn.* `catalog/openness/C1_random_zeros.md` (P037-Q4) mentioned a possible lower bound exp(−CN(log N)^{3/2}) from one long basin with about R neighbours along its tentacle. This does not work without further work: along a crest without forks a tentacle has only two neighbours, and each further neighbour needs its own saddle joined to a.

Recorded on the sheet N066, 22 December 2026.

## Outdated sentences in earlier texts (true, but no longer the best bound; not changed)
- `paper/basin-tails/main.tex` (version 1.1): lines 47–52 (abstract), 88–113 (introduction), 514–516 and 533 (Section "The remaining gap"): γ(N) ≤ ½N² log N + 4N². Now γ(N) ≤ CN^{7/5}. Line 533 asks whether configurations in which the zeros of the neighbours spread over a large region can be cheaper than the flower: yes, they are, for large N. *(Done on 22 December 2026, 19:35 PT: version 1.2 of that paper.)*
- `paper/gef-basins/main.tex` (version 1.1), line 907, dated note on the tail of N_0: the same bound. *(Done on 22 December 2026, 19:35 PT: version 1.2 of that paper.)*
- `targets/basin-counts-chains/AUDIT.md`, line 47: "Even the power of N is not known." Still true; the power now lies between 1 and 7/5.

Curated by Paata Ivanisvili

# INTEGRATION — target `cantor-sums-liouville` (N189, N190)

Proposals for the coordinator, written on 29 December 2026 (PT). No central file was edited. Base: commit 59a98587f. Both problems keep `literature_status: PARTIALLY SOLVED`, `progress: partial`, `result: partial`; `short_title`, `target` and `papers` stay as they are.

## (a) `problems.yaml`

The complete new fields are also in `yaml_changes.yaml` (integration folder, checked with a YAML parser). Two kinds of changes: one or two new sentences on pairs with rational log b/log a, and the words on the papers. **The present fields still call `cantor-sums-algebraic` a draft with pending audits; its STATUS.md and both sheets say that it is final.**

**N189, `our_status`:**

> verified (passed hostile audit and blind reconstruction) — partial: the answer is yes for every pair of algebraic numbers to which the question applies. Let 0 < a, b < 1/2 be algebraic, d_a + d_b > 1 and log b/log a irrational. Then the convolution of μ_a with the λ-dilate of μ_b has a density in L^t for some t > 2, for every real algebraic λ ≠ 0, in particular for λ = 1. If 1/a or 1/b is neither an integer nor a Pisot number nor a Salem number (for example, if it is not an algebraic integer), this holds for every real λ ≠ 0. Examples: (1/a, 1/b) = (5/2, 5), (7/3, 9), (3 + √2, 3) for every real λ ≠ 0, and (2 + √3, 3), (1 + √2, q) with 5 ≤ q ≤ 25 for every algebraic λ ≠ 0. The method is that of an unrefereed preprint of S. Hokanson (22 December 2026), who proved the case of two integers, that is (a, b) = (1/3, 1/4), (1/3, 1/5), (1/3, 1/6), at every real algebraic λ ≠ 0 (proof checked independently twice by this project); the case in which 1/a and 1/b have powers in the integers but are not both integers, for example (√10, 3), at every real λ ≠ 0 is in his second preprint. New as far as we can tell: all other pairs of algebraic numbers. By a theorem of Shmerkin (Geom. Funct. Anal. 24 (2014)) the answer is also yes if a or b lies outside an exceptional set E of dimension 0, which is not explicit; and for every pair with d_a + d_b > 1 there is absolute continuity for all λ outside a set of Hausdorff dimension 0 (Shmerkin and Solomyak 2016). So the question is open only for pairs with a and b in E of which at least one is transcendental; no explicit pair of this kind is known to us. The condition that log b/log a is irrational is needed: for every positive rational value of log b/log a there are pairs with d_a + d_b > 1 for which C_a + C_b has measure zero, so that μ_a ∗ μ_b is singular (Solomyak 1997). For integers and Pisot numbers 1/a, 1/b the convolution is singular for a dense set of λ (Nazarov, Peres and Shmerkin); if d_a + d_b > 1, all these λ are transcendental by the new theorem. Earlier partial results: (A) an algorithm computes a number a* between 0.4608 and 0.4832 outside E, so for every λ ≠ 0 the convolution of μ_{a*} with the λ-dilate of μ_b has a density in L², for example for b = 1/3 and b = 1/4; (B) for the three pairs of integers an algorithm computes in every interval with positive rational end points a good λ* (both use a principle of Schnorr on effective null sets, (A) also the counting argument of Erdős and Kahane); (C) for every pair with log b/log a irrational the convolution is either absolutely continuous for every λ ≠ 0 or singular for a dense G_δ set of λ (zero–one law, proof under N190). Papers (both final): cantor-sums-algebraic for the theorem on algebraic numbers; cantor-sums for (A) to (C)

**N190, `our_status`:**

> verified (passed hostile audit and blind reconstruction) — partial. Part (a): the answer is yes for every pair of algebraic numbers to which the question applies. If 0 < a, b < 1/2 are algebraic, d_a + d_b > 1 and log b/log a is irrational, then C_a + λC_b has positive measure for every real algebraic λ ≠ 0, in particular for λ = 1; and for every real λ ≠ 0 if 1/a or 1/b is neither an integer nor a Pisot number nor a Salem number (proof under N189). For two integers 1/a, 1/b this is due to S. Hokanson (unrefereed preprint, 22 December 2026; proof checked independently twice by this project), whose method is used; for pairs with a or b outside an exceptional set E of dimension 0 it follows from a theorem of Shmerkin (2014). So part (a) is open only for pairs with a and b in E of which at least one is transcendental and for which Newhouse's thickness condition fails. The condition that log b/log a is irrational is needed: for every positive rational value of log b/log a there are pairs with d_a + d_b > 1 for which C_a + C_b has measure zero (Solomyak 1997; the reason is that two pieces of the sum are equal, which is folklore). Further examples outside Solomyak's range, for example (a, b) = (φ^(−2), φ^(−4)) and (φ^(−2), φ^(−5)) with the golden ratio φ, follow from an exact count of the pieces (method of Lalley 1997; new as far as we can tell are only the examples; proof on the sheet). Part (b): the answer depends on the pair of Pisot numbers. For a Pisot number θ with minimal polynomial P let Λ(θ) be the sum of the absolute values of the Laurent coefficients of 1/P on the unit circle (Λ(N) = 1/(N − 1) for integers). If 1/a and 1/b are Pisot numbers, log b/log a is irrational and Λ(1/a) + Λ(1/b) < 1, then C_a + λC_b has measure zero for a dense G_δ set of λ; if d_a + d_b > 1, all these λ are transcendental by the result on part (a). This gives infinitely many pairs that are not both integers, also pairs without an integer, with d_a + d_b > 1, for example (3, α) with α the root > 1 of x^D − 5x^(D−1) ± 1, and ((3 + √13)/2, 2 + √5) (new as far as we can tell; for integers known from unrefereed preprints). If (1/a − 2)(1/b − 2) ≤ 1, then C_a + λC_b contains an interval for every λ ≠ 0 (Newhouse, Astels), for example for 1 + √2 and (3 + √5)/2, so the answer to (b) is negative for such pairs. It is also negative for infinitely many Pisot pairs with (1/a − 2)(1/b − 2) > 1, for example for 1/a = (3 + √17)/2 and 1/b = 2.6589… (the real root of x³ − 2x² − x − 2): there too C_a + λC_b contains an interval for every λ ≠ 0 (computer-assisted, exact arithmetic; proof in the paper, checked by both paper audits with own programs, no separate blind reconstruction). For every pair with log b/log a irrational the set of all λ ≠ 0 for which C_a + λC_b has measure zero is either empty or a dense G_δ set (a zero–one law; it combines known arguments of Pourbarat and of Peres, Schlag and Solomyak, and the statement was not found in the literature). So positive measure for all λ in one interval gives it for every λ ≠ 0; and for pairs with such a λ, for example for all multiplicatively independent integers 1/a, 1/b ≥ 3, C_a and a rescaled translate of C_b never have stable intersection. Intervals: for a = 0.2826 and b = 0.3755 the thickness condition fails, but C_a + C_b contains [0.0002, 1.9998], and C_a + λC_b contains an interval for every λ ≠ 0 (computer-assisted, exact arithmetic; of a kind known from a theorem of Pourbarat (2015)). Open: part (a) for the pairs named above; part (b) for the Pisot pairs covered by neither criterion, for example (1 + √2, q) with q = 5, 6, 7. Papers (both final): cantor-sums-algebraic for part (a); cantor-sums for the other results, except the examples with rational log b/log a

**`status_refs`**, one new entry for both problems (keep all present ones):

```yaml
  - label: B. Solomyak, Indag. Math. (N.S.) 8 (1997), 133–141; for every positive rational value of log b/log a there are pairs with d_a + d_b > 1 for which C_a + C_b has measure zero, so the condition that log b/log a is irrational is needed; for every a, positive measure of C_a + C_b for almost every b with d_a + d_b > 1
    url: https://doi.org/10.1016/S0019-3577(97)83357-5
    locator: Theorem 1; Remark 2
```

**`keywords`**, N190: add `expansions with deleted digits`, `exact overlaps`.

## (b) `catalog/openness/G_prob_comb.md` (one line for each block; the coordinator sets the time)

Block of N189, after the line of 2026-12-29 (21:09 PT):

> - 2026-12-29 (PT): literature item on sheet N189; literature status and own status unchanged. The condition log b/log a ∉ ℚ is needed: by B. Solomyak, Indag. Math. 8 (1997), 133–141, Remark 2, there are for every positive rational value of log b/log a pairs with d_a + d_b > 1 and Leb(C_a + C_b) = 0, so that μ_a ∗ μ_b is singular. An attempt to get a counterexample with irrational log b/log a as a limit of such pairs failed (`targets/cantor-sums-liouville/AUDIT.md`). Open as before: pairs in E × E of which at least one number is transcendental.

Block of N190, after the line of 2026-12-29 (21:09 PT):

> - 2026-12-29 (PT): sheet N190, additions (`targets/cantor-sums-liouville/AUDIT.md`; hostile audit and blind reconstruction VALID after one correction); literature status and own status unchanged. (1) Known: for every positive rational value of log b/log a there are pairs with d_a + d_b > 1 and Leb(C_a + C_b) = 0 (B. Solomyak 1997, Remark 2; the coincidence behind it is folklore). (2) Further examples outside his range, by an exact count of the pieces (method of S. P. Lalley 1997), for example (a, b) = (φ^(−2), φ^(−4)) with the golden ratio φ (Proposition F). (3) Remark: gaps modulo 1, the method of Theorem B(i), cannot give a null set at λ = 1 if log b/log a ∉ ℚ (Salem; Senge and Straus). Open as before: (a) for pairs in E × E below the thickness line with at least one transcendental number; (b) for the Pisot pairs covered by neither criterion, for example (1 + √2, q), q = 5, 6, 7.

## (c) Changed passages of the sheets

Everything else is unchanged. No result was removed.

| Sheet, place | Before | Now |
|---|---|---|
| N190, Section 2, new item after "When is the sum a full interval?" | no statement on other rational values than a = b | "The condition log b/log a ∉ ℚ is needed (refereed)": Solomyak's Remark 2 with a short proof, folklore credit |
| N190, Section 2, "Part (a) beyond the thickness range" | Solomyak's theorem "for almost every pair … (as quoted in [Tak])" | quoted directly: for every a and almost every b |
| N190, Section 3, overview | – | one sentence on Proposition F |
| N190, 3.B, Remark (4) | decay for algebraic λ from Nguyen only | λ = 1: Senge and Straus; not Pisot: Salem; so the method of (i) cannot give a null set at λ = 1, i.e. in part (a) |
| N190, 3.D, consequence (3) | only a = b, without credit | "well known", with a pointer to Section 2 and Subsection F |
| N190, new Subsection 3.F | – | Proposition F (four examples), proof, credits |
| N190, records and bibliography | – | audit record; [KSS], [Lal], [NW], [Jia], [Pou16], [SS]; note at [Sol97] |
| N189, Section 2, new item after "Fourier decay at λ = 1" | – | the condition is needed (Solomyak), pointer to N190 |
| N189, bibliography | – | [PS], [Sol97]; second paper of Senge and Straus added to [SS] |

The sentence "every known proof …" was only in the constructor's text and not on the sheets; it is corrected in the appendix there (C5).

## (d) Papers (both final; nothing was changed)

No sentence of `cantor-sums-algebraic` or `cantor-sums` is made false by these facts. Two additions are recommended for the next version:

1. `paper/cantor-sums-algebraic`, after Theorem 1.1: "The condition $\log b/\log a\notin\Q$ cannot be replaced by $a\neq b$: for every positive rational value of $\log b/\log a$ there are pairs, also of algebraic numbers, with $d_a+d_b>1$ and $|C_a+C_b|=0$ \cite[Remark~2]{Sol}." with the entry "B.~Solomyak, \emph{On the measure of arithmetic sums of Cantor sets}, Indag.\ Math.\ (N.S.) \textbf{8} (1997), no.~1, 133--141."
2. `paper/cantor-sums`, remark on the condition log b/log a ∉ ℚ (label `r:rational`): the null sums for a = b stand there without credit. Add after "So $\lambda=1$ is a null scaling.": "(This is well known; null sums for every other positive rational value of $\log b/\log a$ are given in \cite[Remark~2]{Sol}.)" The entry [Sol] is already in the bibliography.

## (e) For a fresh reader, and what was not done

- The integrator was also the hostile auditor. A fresh reader should check the new passages of the table above, first of all Proposition F and the new item of Section 2 of N190.
- **Please compare once with the printed page:** Remark 2 of Solomyak (1997) was read only in an indexed copy with garbled formulas (see AUDIT.md, "Sources").
- Proposition 4 (these null pairs lie locally on finitely many curves b = a^{q/p}, so limits of them have a rational log-ratio) is proved in the target folder but is not on the sheets; it says only that one plan for a counterexample fails.
- Noticed, not changed, because it is not caused by these facts: N190, Section 2, item "Part (b) for integers", says that part (a) for two integers "is a case of this question that remains open". A later item of the same section (Hokanson) answers it. Proposal: replace "that remains open" by "; for λ = 1 it has been answered since, see the item on part (a) for integers below".

## (f) Files

`problems/N189-…/problem.tex`, `problem.pdf`; `problems/N190-…/problem.tex`, `problem.pdf`; new folder `targets/cantor-sums-liouville/` (AUDIT.md, INTEGRATION.md, constructor_L_final.md, constructor_L.md, audit_hostile_L.md, blind_statements_L.md, blind_reconstruction_L.md, MAIN_READY.txt, code_L/, code_audit_L/, code_blind_L/).

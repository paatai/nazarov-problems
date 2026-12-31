Curated by Paata Ivanisvili

# STATUS: paper/abn-exponent-near-interval

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied).**

"The exponent in the Amrein–Berthier–Nazarov inequality if one of the two sets is close to an interval". **Version 1.0**, 06:01 PT, 31 December 2026. Problem N131 (stays PARTIAL: the paper proves the exponent π for all pairs of finite unions of intervals in which one of the two sets is close to an interval; the question for all pairs is open). Target `targets/abn-exponent-7`, part S ((ii) and (iii) in the theorem on special pairs of the sheet).

| | |
|---|---|
| Pages | 27, `amsart` |
| `main.tex` | md5 `28cb18742b1a8a206124075e38ffd1a1` |
| `main.pdf` | md5 `f10165079eba06080dd984d299243998` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `a8784301fa357b3b1cfeb1b14d223cd3` (programs in `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `35d1ce9032d1abcb4da8a7bd9797c545` (programs in `code_audit2/`) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes. No proof uses a computer.

## The two paper audits
Both auditors read version 0.2 (md5 b0adb38e5dfeb59d186fffa5177ec68e) completely, one from the beginning and one from the end, and derived every step again.

| | Audit 1 | Audit 2 |
|---|---|---|
| Verdict | ACCEPT WITH FIXES: 0 fatal, 0 major, 3 minor and 4 cosmetic points, 7 optional ones. Two helpers read the sections a second time. Check of all changed places of version 1.0 (05:59 PT): ACCEPT, nothing more to change. | ACCEPT WITH FIXES: 0 fatal, 0 major, 3 minor and 7 cosmetic points, 5 optional ones. Two helpers read the sections a second time. Check of all changed places of version 1.0 (05:57 PT): ACCEPT, nothing has to be changed. |

## Fixes since version 0.2
A1, A2 = the two paper audits (numbers of their issues; "o" = optional point), I = internal reading of Sections 7 and 8 that was finished after version 0.2.

| Place | Fix | Source |
|---|---|---|
| Section 7.3, item 6; Section 7.4, Step 3 | the number of chains: an interval with components of both sets is counted twice, so 2ν₀+1 numbers ϑ_i are used and not ν₀+1. As printed, this step could fail; Theorem 1.3 and its constants do not change | A1: 1; A2: 1; I |
| Lemma 7.3 | the statement says that every component lies in one of the intervals (this is what the proof gives) | A1: 7 |
| Section 6.1 | hypotheses of Lemma 6.1 (closures of the intervals disjoint; arcs analytic up to their end points); wording of the paragraph on step functions | A1: 2, 3; A2: 4, 5 |
| Section 6.3 | N_i = β if a class is empty; V_i is a subset of Ω | A1: 5; A2: 5 |
| Section 1.1 | credit for one interval ([Iv]); the problem sheet lists the theorems with sketches of proofs | A1: 4, o2; A2: 3, 7 |
| Section 1.4 | the proof in [TwI] has a small computer-assisted part, and it is not used here | A1: o3 |
| Section 8.1 | introduction (the larger sets have small defects only under the assumption that the claim is false); q ≥ 200G; the lengths of the windows | I; A2: 10; A1: o5 |
| Section 8.3 | how the proof differs from the one in the quoted paper | A1: 6; A2: 6 |
| Remark 9.2, Question 9.4 | wording; three intervals of nearly equal lengths are settled | A2: 2, 8; A1: o7 |
| Proposition 4.3; Lemma 7.2; Section 7.4, Step 1 and Case I | "for large t"; the constant 13·C(ϱ); the bound for the length of K; ν = ν₀ | A1: o4, o6; I |
| Sections 7.3, 7.4 | the number K₁ is called B₁ (K₁ is an interval in Section 6) | A1: o1; A2: 9; I |


## Results
1. Theorem 1.1: there is an absolute d_* > 0 with κ(E,Σ) ≤ π|E||Σ| for all finite unions E, Σ of intervals with d(E) ≤ d_*|E| or d(Σ) ≤ d_*|Σ|. Here d(E) = |E| − 2·max u_E is the defect of E, u_E is the Martin function; d(E) ≤ |E| − |K| for every component K of E.
2. Corollary 1.2: for a fixed finite union Σ with d(Σ) < d_*|Σ| the exponent is π+ε for every measurable set E, with a constant C(Σ,ε).
3. Theorem 1.3: if both sets have a component of length 1 and small other parts, then κ(E,Σ) ≤ π|E||Σ| − c_*(d(E)+d(Σ)+g), where g is the measure of the components that are not close to the long ones.
4. Theorem 1.4: for |E| = |Σ| = 1 and d(E) ≤ c·d(Σ)³ even κ(E,Σ) ≤ π(1 − d(Σ)/2).

## Sources of the proofs
`targets/abn-exponent-7/S_small_defects/SECOND_PROOF_v2.md` (the second proof, found by the blind reader of a weaker form, with three hostile readings), `ONE_SMALL_DEFECT_v2.md`, `ONE_SMALL_DEFECT_WITHOUT_H_v2.md` (first proof), `targets/abn-exponent-6/X_extremal_pairs/NEAR_PAIRS_WITHOUT_H_v2.md` (removal, decoupling), `targets/abn-exponent-4/E_two_intervals/near_intervals.md`, Lemma 18 (position of the mass). Quoted from `paper/abn-short-intervals` (final): Lemmas 2.1, 2.2, 5.1(b), 6.1, Theorems 1.3(c), 1.5, formula (5.1); Nazarov's inequality.

**Where the paper differs from the sources.** Decoupling with powers of the sine quotient; a new proof for the position of the mass; a barrier for the local bound; the measure of the outer components is at most 2d(E); far components are removed outside of confocal ellipses, and a neighbourhood of the end points is treated as a part of the boundary; all far components are treated together in one main estimate; a bounded number of short intervals is reached in one step.

## Checks before the paper audits
The writer derived every estimate again. Two internal hostile readings (Sections 5 and 6; Sections 4, 6, 7 and 8): no gap; the fixes for Sections 4 to 6 are in version 0.2, the ones for Sections 7 and 8 in version 1.0. The integrator read all sections. Numerical checks of the single lemmas and of seven complete examples are in `code/` (tests, not proofs).

## What stays open
κ(E,Σ) ≤ π|E||Σ| for all pairs of finite unions; by this paper and `paper/abn-exponent-two-intervals` a counterexample has two sets with at least three components that are both far from an interval. A constant in Corollary 1.2 that does not depend on Σ.

## Not checked
The numbers d_*, η_*, ϱ_* are not computed. The quoted theorems of the final paper `abn-short-intervals` were not read again. The auditors did not read the original texts of Nazarov (1993), Fuchs (1964) and Ransford's book; these are used as quoted.

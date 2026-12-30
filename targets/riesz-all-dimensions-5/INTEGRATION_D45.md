Curated by Paata Ivanisvili

# INTEGRATION of Parts 5 and 6 of `riesz-all-dimensions-5` (texts D4, D5; N041, N045, N050; one text for N052)

30 December 2026, 06:50 PT. Base: the working branch, commit 307060f30. **All labels stay partial; no new pair (s,d) or (n,d); no count changes.** D4 and D5 go into the sheets together, because D5 contains for N045 most of what D4 gives, and D4 alone gives nothing for N050.

## (a), (b) `problems.yaml`, `catalog/openness/B_riesz.md`
Old/New pairs in `pairs.md` of the package: one insertion in `our_status` of N041, N045, N050, N052; four dated lines in `B_riesz.md`.

## (c) `catalog/recheck/LOG.md`, `PROGRESS.md`
`LOG.md`, new entry:
- 2026-12-30, 06:50 PT: **N041, N045, N050 stay partial: measures without comparable balls.** No label and no count changed.
  *N041:* the Wolff energy is controlled by the Riesz transform and by the inhomogeneous local density peaks (Theorem 14\*). The first form of this theorem was correct, but its explanation was not; the auditor repaired it. Two proofs.
  *N045, N050:* one weak limit of rescaled measures with comparable balls at almost every point is enough (Theorems 15, 17). New tool: flat balls have rectifiable parts of almost full mass, in every codimension (Theorem 16; in codimension one the rectifiability is known).
  *N052:* a reflectionless measure with growth in a half-space that touches the boundary lies in the boundary (Theorem 9); the blind reader removed a hypothesis.
  *Checks:* hostile audits VALID, blind reconstructions PROVED at level 1 (for N041 of the first, weaker form; Theorem 14\* itself comes from the hostile audit and was checked by the constructor and the integrator); `targets/riesz-all-dimensions-5/AUDIT.md`, Parts 5, 6.

`PROGRESS.md`, new line:
- 2026-12-30 06:50 PT — **N045, N050, N041 (stay partial): one sequence of scales is enough.** Let μ be a finite measure without atoms with a bounded Riesz transform. For s > 1 not an integer, at almost every point no nonzero limit of the rescaled measures r^(−s)μ(x + r·), r → 0, has balls of comparable mass; for integers n ≥ 2 the same is true at almost every point of the purely unrectifiable part. So a set E with 0 < ℋⁿ(E) < ∞ and bounded transform is n-rectifiable if at almost every point one such limit has comparable balls, in every codimension (for n = d − 1 this is known without the hypothesis); before, comparable balls were needed at all small scales. Tool: a ball in which a measure is close to a flat one and its Riesz transform is almost constant has a rectifiable part of almost full mass, without a lower density bound. For the inequality of Mateu, Prat and Verdera only the local density peaks near which light and heavy balls of the same radius lie together are left. No new pair (s, d) is settled.

## (d) Text for the sheet N052, for its next version
*Half-spaces* (30~December 2026). Let $1<s<d$ be real, and let $\mu$ be a reflectionless measure with $\mu(B(x,r))\le\Lambda r^s$ for all balls. If $\operatorname{supp}\mu$ lies in a closed half-space and contains a point of its boundary, then $\operatorname{supp}\mu$ lies in the boundary hyperplane. No lower mass bound is assumed. So, if (a) fails for some non-integer $s$, then a counterexample in the smallest possible dimension does not lie on one side of a hyperplane that touches its support. (\texttt{targets/riesz-all-dimensions-5}, Part~5, Theorem~9; the hypothesis on lower dimensions in the first proof was removed in the blind reconstruction.)

## (e) Files
| File | State |
|---|---|
| `problems/N041-…/` (13 pp.) | new paragraph "Density peaks" (Theorem 14\*); one record |
| `problems/N045-…/` (7 pp.) | new paragraphs "A counterexample at almost every point", "Half-spaces"; one sentence in the line "Our progress"; one record |
| `problems/N050-…/` (8 pp.) | new paragraph "Tangent measures and flat balls"; one sentence in "Our progress"; one record; one reference |
| `targets/riesz-all-dimensions-5/AUDIT.md` | Parts 5 and 6 added; "Recorded" unchanged |
| same folder, new | `theorem_14star.md`; for D4 and D5: `constructor_*`, `constructor_*_fixes.md`, `blind_statements_*`, `audit_hostile_*`, `blind_reconstruction_*`; this file |

## (f) Remarks
1. **Theorem 14\*, second proof.** The blind reader proved the original form. The integrator changed one lemma (Lemma 4.1\* in `theorem_14star.md`) and so got Theorem 14\* again, for every C₁ ≥ 1 and without the term Λ²μ(ℝ^d). Nobody else has read this lemma. The sheets state only the form with the auditor's proof, which the constructor and the integrator have checked. **Theorem 14\* in its final form has had no blind reconstruction**; the records on N041 and N045 say so.
2. Theorem 9 is stated on the sheet N045 without the hypothesis on lower dimensions; this rests on the blind reader's proof, which the integrator derived again. Corollary 10 (holes) is not on the sheets: it still needs a hypothesis in general.
3. Theorems 15 and 17 are stated in the sharper form of Fix 5 of the audit.
4. The hostile audit of D5 has a second round (final 06:41 PT) with the same verdicts, a comparison with the known results, and a stronger Theorem 16′ (weaker hypotheses on the ball). Theorem 16′ has one proof, by the auditor; the integrator checked it. It is in `AUDIT.md` only; for the sheet N050 it needs a blind check.
5. Lemma 1.1 is credited to Jaye and Nazarov (Part I, Lemma 6.4; compared with the source).
6. The paper `riesz-comparable-balls` does not change. Theorems 14\*, 15-17 and 9 could later form a second paper together with Theorem N; this is a proposal only.
7. One comment line "RESERVED" (invisible) is on each sheet for the next addition.

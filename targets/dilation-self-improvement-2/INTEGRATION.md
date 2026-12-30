Curated by Paata Ivanisvili

# INTEGRATION: N104, target `dilation-self-improvement-2`

Written 02:15 PT, 30 December 2026. The status (partial or solved) is not decided here. All texts exist in two variants that differ only in the label and in one sentence on what is open. Literature status in both variants: UNCLEAR (a question about a method), unchanged.

Contents: (a) `problems.yaml`, two variants; (b) `catalog/openness`; (c) how to switch the header; (d) files; (e) deviations and open points.

Note after the paper audits (30 December 2026): the rest of this file is the record of 02:15 PT and is unchanged. Out of date are in both variants of `our_status` the points (1), (2), "Not covered" and "Open", the short titles, the line for `D_convex.md`, and points 2, 3 and 5 of (e). The sentence "This contains the step that works for the Brunn–Minkowski inequality" is wrong: Theorem B is about families that are fixed before A. The current texts are in `problems.yaml`, in `catalog/openness/D_convex.md` and on the sheet.

## (a) `problems.yaml`: complete new entry

Changed fields: `our_status`, `short_title`, `status_refs` (one new), `papers` (one new), `target`, `progress`, `result`, `keywords` (one new). `recorded` and `recorded_commit` have the old values; the coordinator enters the new ones. The same texts are in `problems_yaml_N104_partial.yaml` and `problems_yaml_N104_solved.yaml`; both were parsed without errors.

### Variant "partial"

```yaml
- id: N104
  slug: deriving-the-sharp-dimensional-dilation-inequali
  title: deriving the sharp dimensional dilation inequality from the dimension-free one
  area: Convex and geometric analysis
  catalog_ids:
  - P051-Q1
  source: Bobkov–Nazarov, Sharp dilation-type inequalities with a fixed parameter of convexity, Journal of Mathematical Sciences (New York) 152, no. 6, 826-839 (2008)
  source_short: Bobkov–Nazarov
  year: 2008
  literature_status: UNCLEAR
  solution_citation: ''
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: for n = 1 the answer is yes; for n ≥ 2 it is no for a precise class of derivations, and derivations outside of this class are not excluded. Let A_δ be the set of the points x of A such that A has density at least 1 − δ on every segment of K that contains x. The dimension-free inequality is μ(A) ≥ μ(A_δ)^δ for log-concave probability measures μ on K (for the volume |A| ≥ |A_δ|^δ|K|^{1−δ}), the sharp one is |A|^{1/n} ≥ δ|A_δ|^{1/n} + (1−δ)|K|^{1/n}. Both are theorems; the question is about a method: can the second be derived from the first, for example by a change of scale, as for the Brunn–Minkowski inequality? For n = 1 a change of scale works. For n ≥ 2 take a sector K of a ball, a smaller sector C and all sets A with C ⊂ A_δ. One may apply the dimension-free inequality to all convex sets and log-concave measures in all dimensions, to preimages of A under affine maps, with sets added outside of K, and with other values of δ; the definition of A_δ may be used to find core points that serve for all these A. (1) Finitely many such applications never give the sharp inequality for this pair, even if several affine copies of A are used in one application. This contains the step that works for the Brunn–Minkowski inequality, one application to other bodies. (2) Infinitely many applications with one copy of A do not give it either, unless some of them look, on a given ball, like measures near a segment, or use values of δ close to 0 and leave out a part of the outside of K: one explicit set satisfies the conclusions of all others and violates the sharp inequality. (3) Applications to segments are enough; this is in essence the known proof by localization. Not covered: cores that are chosen after A (there the method fails, with an example), sets that are built from A in other ways (unions of preimages, preimages under maps that are not affine), infinite families with several copies of A. New as far as we can tell: (1) and (2). Earlier results, also verified: the formal properties of A ↦ A_δ alone (affine invariance, monotonicity, restrictions, liftings) do not suffice, because a larger operation A ↦ A^♯ has them and violates the sharp inequality; with one more property, the extension property on intervals, the implication holds for a whole class of operations, whose largest member is A ↦ A_δ, with a proof by localization; special classes of derivations (averages, certificates on one gap). Open: for n ≥ 2, derivations of the kinds that are not covered; for κ < 0, a conjecture on level splittings'
  openness_file: catalog/openness/D_convex.md
  status_refs:
  - label: M. Fradelizi, O. Guédon, Discrete Comput. Geom. 31 (2004), 327–335; the localization theorem used in the proof
    url: https://doi.org/10.1007/s00454-003-2868-y
  - label: M. Fradelizi, Electron. J. Probab. 14 (2009), 2068–2090; independent proof of the sharp inequalities for s-concave measures
    url: https://doi.org/10.1214/EJP.v14-695
  - label: R. Kannan, L. Lovász, M. Simonovits, Discrete Comput. Geom. 13 (1995), 541–559; the localization lemma used in the second proof
    url: https://doi.org/10.1007/BF02574061
  - label: B. Klartag, Mem. Amer. Math. Soc. 249 (2017), no. 1180; needle decompositions, used in the proof for n ≥ 2
    url: https://doi.org/10.1090/memo/1180
  papers:
  - dilation-only-segments
  - dilation-lifting
  - dilation-from-dimension-free
  target: dilation-self-improvement-2
  progress: partial
  result: partial
  short_title: 'Deriving the sharp dilation inequality from the dimension-free one: for n ≥ 2 applications to other bodies do not suffice (a class of derivations)'
  keywords:
  - dilation inequalities
  - log-concave measures
  - kappa-concave measures
  - Bobkov–Nazarov inequality
  - Brunn–Minkowski inequality
  - localization
  - needle decomposition
  - Beta distribution
  - extension property
  - Borell liftings
  - gamma mixtures
  - core operations
  recorded: '2026-12-29 21:36 PT'
  recorded_commit: 'b4f333d8'
```

### Variant "solved"

```yaml
- id: N104
  slug: deriving-the-sharp-dimensional-dilation-inequali
  title: deriving the sharp dimensional dilation inequality from the dimension-free one
  area: Convex and geometric analysis
  catalog_ids:
  - P051-Q1
  source: Bobkov–Nazarov, Sharp dilation-type inequalities with a fixed parameter of convexity, Journal of Mathematical Sciences (New York) 152, no. 6, 826-839 (2008)
  source_short: Bobkov–Nazarov
  year: 2008
  literature_status: UNCLEAR
  solution_citation: ''
  our_status: 'verified (passed hostile audit and blind reconstruction) — solved for derivations that apply the dimension-free inequality to other bodies, sets and measures: for n = 1 the answer is yes; for n ≥ 2 it is no. Derivations outside of the class described here are not excluded. Let A_δ be the set of the points x of A such that A has density at least 1 − δ on every segment of K that contains x. The dimension-free inequality is μ(A) ≥ μ(A_δ)^δ for log-concave probability measures μ on K (for the volume |A| ≥ |A_δ|^δ|K|^{1−δ}), the sharp one is |A|^{1/n} ≥ δ|A_δ|^{1/n} + (1−δ)|K|^{1/n}. Both are theorems; the question is about a method: can the second be derived from the first, for example by a change of scale, as for the Brunn–Minkowski inequality? For n = 1 a change of scale works. For n ≥ 2 take a sector K of a ball, a smaller sector C and all sets A with C ⊂ A_δ. One may apply the dimension-free inequality to all convex sets and log-concave measures in all dimensions, to preimages of A under affine maps, with sets added outside of K, and with other values of δ; the definition of A_δ may be used to find core points that serve for all these A. (1) Finitely many such applications never give the sharp inequality for this pair, even if several affine copies of A are used in one application. This contains the step that works for the Brunn–Minkowski inequality, one application to other bodies. (2) Infinitely many applications with one copy of A do not give it either, unless some of them look, on a given ball, like measures near a segment, or use values of δ close to 0 and leave out a part of the outside of K: one explicit set satisfies the conclusions of all others and violates the sharp inequality. (3) Applications to segments are enough; this is in essence the known proof by localization. Not covered: cores that are chosen after A (there the method fails, with an example), sets that are built from A in other ways (unions of preimages, preimages under maps that are not affine), infinite families with several copies of A. New as far as we can tell: (1) and (2). Earlier results, also verified: the formal properties of A ↦ A_δ alone (affine invariance, monotonicity, restrictions, liftings) do not suffice, because a larger operation A ↦ A^♯ has them and violates the sharp inequality; with one more property, the extension property on intervals, the implication holds for a whole class of operations, whose largest member is A ↦ A_δ, with a proof by localization; special classes of derivations (averages, certificates on one gap). Not decided: for n ≥ 2, derivations of the kinds that are not covered; for κ < 0, a conjecture on level splittings'
  openness_file: catalog/openness/D_convex.md
  status_refs:
  - label: M. Fradelizi, O. Guédon, Discrete Comput. Geom. 31 (2004), 327–335; the localization theorem used in the proof
    url: https://doi.org/10.1007/s00454-003-2868-y
  - label: M. Fradelizi, Electron. J. Probab. 14 (2009), 2068–2090; independent proof of the sharp inequalities for s-concave measures
    url: https://doi.org/10.1214/EJP.v14-695
  - label: R. Kannan, L. Lovász, M. Simonovits, Discrete Comput. Geom. 13 (1995), 541–559; the localization lemma used in the second proof
    url: https://doi.org/10.1007/BF02574061
  - label: B. Klartag, Mem. Amer. Math. Soc. 249 (2017), no. 1180; needle decompositions, used in the proof for n ≥ 2
    url: https://doi.org/10.1090/memo/1180
  papers:
  - dilation-only-segments
  - dilation-lifting
  - dilation-from-dimension-free
  target: dilation-self-improvement-2
  progress: full
  result: solved
  short_title: 'Deriving the sharp dilation inequality from the dimension-free one: possible for n = 1, not possible by applications to other bodies for n ≥ 2'
  keywords:
  - dilation inequalities
  - log-concave measures
  - kappa-concave measures
  - Bobkov–Nazarov inequality
  - Brunn–Minkowski inequality
  - localization
  - needle decomposition
  - Beta distribution
  - extension property
  - Borell liftings
  - gamma mixtures
  - core operations
  recorded: '2026-12-29 21:36 PT'
  recorded_commit: 'b4f333d8'
```

## (b) `catalog/openness/D_convex.md`, block P051-Q1, one new line

Variant "partial":

- Update 2026-12-30 (project result, N104): literature status unchanged, UNCLEAR (a question about a method). For n ≥ 2 the sharp inequality does not follow from finitely many applications of the dimension-free one to other bodies, log-concave measures (all dimensions), affine preimages of A and values of δ, also with several copies of A, if the core points used are known for all A with C ⊂ A_δ; infinitely many applications with one copy of A suffice only if some of them look on a given ball like measures near a segment (or δ′ → 0 and a part of the outside is left out). Not covered: cores that depend on A, sets built from A in other ways, infinite families with several copies (sheet N104, Theorems A and B; `targets/dilation-self-improvement-2/AUDIT.md`). Our progress: partial.

Variant "solved": the same line with the last sentence "Our progress: solved for derivations that apply the dimension-free inequality to other bodies, sets and measures (n = 1 yes, n ≥ 2 no); derivations outside of this class are not excluded."

## (c) Header

`problem.tex` in the package has the header "partial" and is identical with `problem_P.tex`. For the variant "solved" take `problem_S.tex`: it differs in two places, the first sentence of "Our progress" (`header_partial.tex`, `header_solved.tex`) and the first item of "What remains open". The sheet calls the new results Theorem A and Theorem B, so the numbers 1 to 4 of the old theorems are unchanged. Nothing was removed from the sheet except the sentences that said that the question is open for n ≥ 2 without restriction.

## (d) Files in `integration/n104S/` (paths as in the repository)

| File | State |
|---|---|
| `paper/dilation-only-segments/main.tex` (md5 78b2502391b93af9e69b40a7f7e67d79), `main.pdf` (11 pages), `STATUS.md`, `code/test_three_intervals.py` | new; draft, paper audit pending |
| `problems/N104-deriving-the-sharp-dimensional-dilation-inequali/problem.tex` (md5 4845e1f2aec00ea9be477237ceedc805), `problem.pdf` | replaces the present sheet; base: branch cursor/nazarov-48h-hunt-3ca5, commit 5e85821a6 |
| `header_partial.tex`, `header_solved.tex` (same folder) | the two headers; not needed in the repository |
| `targets/dilation-self-improvement-2/`: `AUDIT.md`, `INTEGRATION.md`, `constructor_S.md`, `constructor_S_additions.md`, `blind_statements_S*.md`, `blind_reconstruction_S.md`, `audit_hostile_S.md`, `audit_code_S/` | new folder; the texts of the constructor and of the auditor are unchanged copies |
| `panels_input/N104_v2/problem_P.tex`, `problem_S.tex` | also in `exchange/panels_input/N104_v2/` |
| `problems_yaml_N104_partial.yaml`, `problems_yaml_N104_solved.yaml` | see (a) |

Not touched: `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`, `catalog/openness/*`. No git write commands were used.

## (e) Deviations and open points

1. The statements are those of the audited text (its Theorems 1 and 2 are Theorems 1.2 and 1.4 of the paper and Theorems A and B of the sheet). The proofs in Sections 4.1 and 4.2 of the paper are shorter than in both checked texts and were **not** in them (see `AUDIT.md`, "Which proofs were taken"). They need the paper audit. The audited proofs remain in the target folder.
2. The integrator is the blind reader of this target. Two other readers should do the paper audit.
3. Theorem 3 of `constructor_S_additions.md` (infinite families with a bounded number of copies) and Section 7 of the hostile audit (maps that are not affine, finite families) were not checked by a second reader. They are not used; the paper and the sheet name these classes as not covered.
4. Small strengthening (paper, Remark 4.2(b)): for instances that are not full it is enough that max(δ′, 1−μ′(C′)^{δ′}) ≥ w.
5. The headers use the label "verified (passed hostile audit and blind reconstruction)". It refers to the theorems. The sheet says that the paper is a draft with the paper audit pending.

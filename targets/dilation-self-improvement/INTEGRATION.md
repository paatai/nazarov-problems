Curated by Paata Ivanisvili

# INTEGRATION: target `dilation-self-improvement` (problem N104), 21:37 PT, 29 December 2026

Checked by a hostile audit (all statements VALID, wording to be changed) and a blind reconstruction (level 1, another proof). The integrator is the blind reader, so there was no third independent reading. Two versions of the yaml text are given; the status panel decides which one is used.

Contents: (a) `problems.yaml`; (b) line for `catalog/openness`; (c) files; (d) changes that are needed only if the panel decides "solved"; (e) what was not done.

## (a) `problems.yaml`, entry N104

Unchanged: `id`, `slug`, `title`, `area`, `catalog_ids`, `source`, `source_short`, `year`, `literature_status: UNCLEAR`, `solution_citation: ''`, `openness_file`, `papers`, `short_title`.

`target`: `dilation-self-improvement` (the sheet names all three targets). `status_refs` keeps its two entries; one is added at the end:

```yaml
  - label: R. Kannan, L. Lovász, M. Simonovits, Discrete Comput. Geom. 13 (1995), 541–559; the localization lemma used in the second proof
    url: https://doi.org/10.1007/BF02574061
```

`keywords`: add `core operations`.

**Version "partial"** (`progress: partial`, `result: partial`):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: for a class of operations that contains A ↦ A_δ the dimension-free inequality implies the sharp one in every dimension; for A ↦ A_δ itself both are theorems, and for n ≥ 2 a passage from one to the other by a change of scale, as for the Brunn–Minkowski inequality, stays open. Let A_δ be the set of the points x of A such that A has density at least 1 − δ on every segment of K that contains x. The dimension-free inequality is |A| ≥ |A_δ|^δ|K|^{1−δ}, the sharp one is |A|^{1/n} ≥ δ|A_δ|^{1/n} + (1−δ)|K|^{1/n}, and (LC) is ν(A) ≥ ν(A_δ)^δ for all log-concave probability measures ν in all dimensions. (1) For all u in (0,1) and ε > 0 there are sets D ⊂ A in the unit cube of ℝⁿ with |D| = u and |A| ≤ u^δ + ε such that ν(A) ≥ ν(D)^δ for every log-concave ν; so (LC) for one pair of sets gives no better volume bound than the dimension-free one, in any dimension. (2) There is an operation A ↦ A^♯, with A_δ ⊂ A^♯ ⊂ A, that shares the formal properties of A ↦ A_δ (affine invariance, monotonicity, restrictions, liftings) and satisfies (LC), but violates the sharp inequality in every dimension. So these properties alone are not enough; this excludes a class of arguments and is not a negative answer. (3) One more property is enough, the extension property on intervals (points of the set stay in it when the interval is prolonged by points of A): every operation with the formal properties and the extension property that satisfies the dimension-free inequality on intervals satisfies the sharp inequality in every dimension. None of these assumptions can be dropped, and A ↦ A_δ is the largest operation of this kind. As a statement this follows from A^♭ ⊂ A_δ and the theorem of Bobkov and Nazarov; there is now a proof that does not quote this theorem. It uses localization, as in Fradelizi 2009. For A ↦ A_δ itself both inequalities are theorems, and for n ≥ 2 the proof in (3) is then the known proof of the sharp inequality by localization, in which the dimension-free inequality plays no role. (4) For A ↦ A_δ and n = 1 a change of scale derives the sharp inequality from the dimension-free one; for n = 1 the sharp inequality also follows directly from the definition. New as far as we can tell: (1), (2), and in (3) the class of operations, the proof and the necessity of the assumptions. Earlier results on special classes of derivations (averages, certificates on one gap) stay on the sheet. Open: for A ↦ A_δ and n ≥ 2, a derivation that applies the dimension-free inequality to other bodies, sets or measures and does not repeat a known proof of the sharp one, for example by a change of scale as for the Brunn–Minkowski inequality; for κ < 0, a conjecture on level splittings.'
```

**Version "solved"** (`progress: full`, `result: solved`; complete the three places in square brackets):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — solved, in the following formal sense: the dimension-free inequality implies the sharp one in every dimension for every operation that has the formal properties of A ↦ A_δ and one further property of it, on the prolongation of intervals. For A ↦ A_δ itself both inequalities are theorems, and for n ≥ 2 the proof is then the known one by localization, in which the dimension-free inequality plays no role; not known is, for this operation and n ≥ 2, a passage by a change of scale, as for the Brunn–Minkowski inequality. The label was decided by three fresh readers, [VOTES] ([DATE]; [PANEL FILES]); it is a judgement call, because the source makes a remark and states no precise question. Let A_δ be the set of the points x of A such that A has density at least 1 − δ on every segment of K that contains x. The dimension-free inequality is |A| ≥ |A_δ|^δ|K|^{1−δ}, the sharp one is |A|^{1/n} ≥ δ|A_δ|^{1/n} + (1−δ)|K|^{1/n}, and (LC) is ν(A) ≥ ν(A_δ)^δ for all log-concave probability measures ν in all dimensions. (1) For all u in (0,1) and ε > 0 there are sets D ⊂ A in the unit cube of ℝⁿ with |D| = u and |A| ≤ u^δ + ε such that ν(A) ≥ ν(D)^δ for every log-concave ν; so (LC) for one pair of sets gives no better volume bound than the dimension-free one, in any dimension. (2) There is an operation A ↦ A^♯, with A_δ ⊂ A^♯ ⊂ A, that shares the formal properties of A ↦ A_δ (affine invariance, monotonicity, restrictions, liftings) and satisfies (LC), but violates the sharp inequality in every dimension. So these properties alone are not enough; this excludes a class of arguments and is not a negative answer. (3) One more property is enough, the extension property on intervals (points of the set stay in it when the interval is prolonged by points of A): every operation with the formal properties and the extension property that satisfies the dimension-free inequality on intervals satisfies the sharp inequality in every dimension. None of these assumptions can be dropped, and A ↦ A_δ is the largest operation of this kind. As a statement this follows from A^♭ ⊂ A_δ and the theorem of Bobkov and Nazarov; there is now a proof that does not quote this theorem. It uses localization, as in Fradelizi 2009. (4) For A ↦ A_δ and n = 1 a change of scale derives the sharp inequality from the dimension-free one; for n = 1 the sharp inequality also follows directly from the definition. New as far as we can tell: (1), (2), and in (3) the class of operations, the proof and the necessity of the assumptions. Earlier results on special classes of derivations (averages, certificates on one gap) stay on the sheet. Not known: for A ↦ A_δ and n ≥ 2, a derivation that applies the dimension-free inequality to other bodies, sets or measures and does not repeat a known proof of the sharp one, for example by a change of scale as for the Brunn–Minkowski inequality; for κ < 0, a conjecture on level splittings.'
```

Both texts were read back with a yaml parser. The second sentence (what the theorem says about A ↦ A_δ itself) should not be cut off in short versions, in either case.

## (b) `catalog/openness/D_convex.md`, block P051-Q1: one line at the end

- Update 2026-12-29 (project result, N104): literature status unchanged, UNCLEAR (a question about a method). For every operation A ↦ A^♭ that is monotone, compatible with affine maps and stable under the prolongation of intervals, the dimension-free inequality, even only on intervals, implies the sharp inequality in every dimension; no assumption can be dropped; the proof uses localization and does not quote the sharp inequality (sheet N104, Theorem 4; `targets/dilation-self-improvement/AUDIT.md`). As a statement this follows from the results of 22 December and the theorem of Bobkov and Nazarov. For A ↦ A_δ itself both inequalities are theorems, and for n ≥ 2 a passage between them by a change of scale, as for the Brunn–Minkowski inequality, is not known. Our progress: [partial / solved, by the panel]. A short search on 29 December 2026 found no paper that derives (1.3) from (1.1).

## (c) Files (paths of the repository; here in `integration/n104/`)

| File | State | md5 |
|---|---|---|
| `problems/N104-deriving-the-sharp-dimensional-dilation-inequali/problem.tex` | changed, header "partial", 8 pages (base: 722bb52ea15929613d358665b357447c, commit e23ed82f7) | 136aa62c4e2e9e9c40bfda7cdcde4856 |
| `problems/N104-deriving-the-sharp-dimensional-dilation-inequali/problem.pdf` | changed | 904171dc5ed7010b140ca383950cd38a |
| `header_solved.tex` | second header (not for the repository) | 2fdacc1f39df11c8c083563fc8d9a511 |
| `paper/dilation-from-dimension-free/main.tex` | version 1.1, draft, 12 pages (version 1.0: f161e92aab79110cdac5b593064abed9) | d40664d063a7a4eba59505930c5a2699 |
| `paper/dilation-from-dimension-free/main.pdf` | changed | f279b504eb3a54b1ae48fbb631365ec9 |
| `paper/dilation-from-dimension-free/STATUS.md`, `REVISIONS.md` | changed | |
| `targets/dilation-self-improvement/AUDIT.md`, `INTEGRATION.md` | new | |

To be copied by the coordinator into `targets/dilation-self-improvement/`: `EX/targets/dilation-self-improvement/constructor_S.md`, `blind_statements_S.md`, `MAIN_READY.txt`; `EX/n104_audit_hostile.md` as `audit_hostile_S.md`; `EX/n104_audit_code/` as `code_audit_S/`; `EX/n104_blind_reconstruction.md` as `blind_reconstruction_S.md`.

The older files `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/`, `code_audit2/` of the paper stay; they belong to version 1.0.

## (d) Needed only if the panel decides "solved"

1. Sheet: the header block and the first sentence of Section 3; both texts are in `header_solved.tex`. The rest of the sheet is true with either header.
2. Paper, abstract: "We give two partial results." becomes "We give two results."
3. Paper, Section 1.1, last paragraph: "We do not answer it. We give two partial results: an obstruction, ..." becomes "For the operation $A\mapsto A_\delta$ and $n\ge2$ we do not find such a way. We give two results on all operations with the formal properties of $A\mapsto A_\delta$: an obstruction, ...".
4. Paper, `STATUS.md`: "The paper presents a PARTIAL result." and the following sentence.
Section 1.4 of the paper ("What is proved and what remains open") stays true and needs no change.

## (e) What was not done

1. The paper audit of version 1.1 (only Section 7 and the sentences that refer to it are new). The points for the auditor are in `paper/dilation-from-dimension-free/STATUS.md`.
2. A third independent reading of the proof.
3. No new literature search by the integrator. The statement on the search of 29 December 2026 is taken from the audit, Section 7.
4. The constructor's remark on kappa-concave measures was not taken over (audit, C5).
5. `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md` and `catalog/openness/*` were not edited.

## Decision (29 December 2026, 9:55 PM PT)

The version "partial" is used (panel: 3 to 0). Part (d) is not used.

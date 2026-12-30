Curated by Paata Ivanisvili

# STATUS: `paper/reflectionless-higher-codimension`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**30 December 2026, 07:07 PT: note on a later paper.** Dated note in Section 1.7: for n = d − 1 the question of Tolsa has a positive answer without a lower mass bound (`paper/reflectionless-codimension-one-growth`, version 1.0, draft of 30 December 2026). One reference added; no theorem and no proof changed. `main.tex` md5 cb9e27a2ab0aed3bb60154bb7195e9fa (before: 543aca92d8183357627d76eb866551e1), `main.pdf` 22 pages.

**30 December 2026, 05:47 PT: note on later papers.** Dated note in Section 1.5: the maximum principle for the s-dimensional Riesz transform is proved for s = 1 (`paper/riesz-max-principle`, final) and for many integers s ≥ 2 (`paper/riesz-max-principle-integers`, draft of 30 December 2026). Two references added; no theorem and no proof changed. `main.tex` md5 543aca92d8183357627d76eb866551e1 (before: e11aa522f815d3ee2e01cee239c16bd4), `main.pdf` 22 pages.

## Version 1.1 (20:49 PT, 22 December 2026): a note on later partial results; the paper stays FINAL

A dated note at the end of Section 1.7 states the partial results of the later paper `paper/reflectionless-first-variation` for all pairs 2 ≤ n < d: stationary supports, locally finite unions of convex polyhedra, closed C² submanifolds with mean curvature in Lⁿ, infinite first variation near singular points, conical measures. The question of Jaye and Nazarov stays open for 2 ≤ n ≤ d−2; N051 and N052 stay partial.
No theorem, proof or number of a statement changed. The author line is unchanged. The first page carries no version line. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
22 pages. `main.tex` md5 `e11aa522f815d3ee2e01cee239c16bd4`, `main.pdf` md5 `7057acd1bbd7b7c95b1b185a1687b263`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `6c44dd35d8df12f56497da89d95ffb22`, `main.pdf` md5 `90ac4dd5044b7ff20e9e5ac77a18d5b2`; its record follows.

Tuesday 22 December 2026, 06:37 PT.

- **Title:** Ahlfors–David regular reflectionless measures in codimension at least two. 22 pages, `amsart`, 36 references.
- **Problems:** N051 and N052(b); both stay partial. The question (is every n-AD-regular reflectionless measure flat?) stays open for 2 ≤ n ≤ d−2; the paper says so in the abstract and in Sections 1.1 and 1.7.
- **Targets:** `targets/reflectionless-higher-codimension` (parts 1–3) and `targets/constant-potential-flat` (second part: uniform measures, pinching, conical measures).

| File | md5 |
|---|---|
| `main.tex` (1032 lines) | 6c44dd35d8df12f56497da89d95ffb22 |
| `main.pdf` (22 pages) | 90ac4dd5044b7ff20e9e5ac77a18d5b2 |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 8) | 7944a50c049e0e7405ebd16ec3916e3b |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 3; with a note added in the merge) | 91c3654855384dcb7f4d0ef20c22fd06 |

Both audits read draft 1 (`main.tex` 3b7e3393ba3e3d3abb1ca33a76d35c85) line by line. Both find all five theorems correct as printed and completely proved.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. No proof uses a computation, so there is no folder `code/`.

## Applied fixes

- **Audit 1:** 1–8. **Audit 2:** 1–3. Credits, references and wording, and one clause of a lemma. Exact places: `REVISIONS.md`.
- **The only change that a proof needs** (audit 1, item 8): in Lemma 3.2 the chain σ is carried by Ā∩∂B, not only by Σ∩∂B. The proof of Theorem 2(iii) uses this. The proof of the lemma gave it already; statement and proof now say it. Checked line by line in the merge, with all three uses of the lemma.
- No theorem changed.

## Deviations from the audits (wording only)

- Audit 1, item 3: "Together with Lemma 2.2 this implies H^n(S) = 0 and, since the constants are uniform, also the bound for the Minkowski dimension", because both facts need Lemma 2.2.
- Audit 1, item 5, and audit 2, item 2, are the same point; the wording of audit 2 is used.
- Audit 2, item 1: the last two sentences are joined.

## Not in the paper: a stronger form of Theorem 1 (one reader so far)

`code_audit2/optional_theorem1.md`, for all pairs 2 ≤ n < d: μ in the class is flat if for almost every x in some nonempty open piece of the support the quotient μ(B(x,r))/r^n is for every r > 0 at most its limit as r → 0; and there is a version with a factor 1+κ₁ on the whole support, which contains Theorem 1. Complete proof, found and written by the second paper auditor. **It waits for a second reader and is not used anywhere.** `code_audit2/optional_theorem1.diff` puts it into this version (24 pages, no warnings).

## Results and their checks

| Statement | Checks |
|---|---|
| Theorem 1 (pinching, uniform measures; all pairs) | hostile audit and blind reconstruction (`constant-potential-flat`); both paper audits |
| Theorem 2(i), (iii); 2(ii) if H^n(Y∩Σ) = 0; Propositions 3.4, 3.5 | hostile audit and blind reconstruction; both paper audits |
| Theorem 2(ii) for every Y | blind reconstruction; both paper audits, line by line |
| Theorem 3 (all four cases) | hostile audit and blind reconstruction; both paper audits |
| Theorem 4(i), (iv), (v), (vi) | the same |
| Theorem 4(ii) in the uniform form (every x ∈ S, every r) | both paper audits, line by line; the statement at infinity: hostile audit and blind reconstruction |
| Theorem 4(iii) (curves) | blind reconstruction; both paper audits, line by line |
| Theorem 5(i)–(iv) | hostile audit and blind reconstruction; both paper audits. (iv) is not on the sheets |
| Section 8 (pairs that are not good) | blind reconstruction; both paper audits, also for Theorem 5(i), (ii), (iv) |
| List of the good pairs after (1.6) | `riesz-square-function`, Corollary 1.3; compared with (1.6) for all d < 400 (`code_audit2/good_pairs.py`) and d ≤ 60 (`code_audit1/identities_check.py`) |

## Notes

- *The merge* was done by the second paper auditor.
- *Range of the pairs.* The good pairs contain more than d ≤ 11 or min(n,d−n) ≤ 3, namely also min(n,d−n) = 4, d ≤ 15 and min(n,d−n) = 5, d = 12. The sheet N051 called the question open for these pairs even for Lipschitz graphs. This is corrected on the sheet (and requested for `our_status`).
- *Companion papers.* Theorem numbers are quoted from `paper/flat-reflectionless-measures/main.tex` (78e1248686ea3304008118bb7c45750e) and `paper/riesz-square-function/main.tex` (b8ca2dae8913cc8caa06d9163398a2be). If one of them is revised, compare (F1)–(F7), Proposition 5.1 and Sections 1.5, 5 and 8 again.
- *Cited unrefereed preprints* (marked as such in the text): Chen–Liu–Liu, Balka–Orgoványi–Rutar, and [33] (DOI 10.83295/x64v-efgw). Only their statements were compared. No proof in the paper uses them.
- *Not opened in the paper audits:* Federer 1969, Mattila's book, Petrosyan–Shahgholian–Uraltseva 2012 (the number Theorem 2.9 is taken from arXiv:2506.13473, which quotes it), Preiss 1987, Kowalski–Preiss 1987, and the following works, which are cited only as credits: Mattila 1995, Mattila–Preiss, Tolsa 2008, Bishop–Jones, David 2004, David–Semmes.
- *Not in the paper, on purpose:* Proposition 13 of part 3 (auxiliary); the statements of the blind reconstructions with one check (robust form of Theorem 3(i), contact set, products, ξ = 0 for all pairs); the larger range of pairs of `targets/riesz-null-forms-integer` (Section 8 of the paper says why it does not apply directly).
- *Sources of draft 1:* in `targets/reflectionless-higher-codimension/`: `constructor_A.md` f3e1193f4bb7ba8812ba954b2bc41eb6, `constructor_A2.md` 5a130abf40dcb313fb4053147b4c9cbf, `constructor_A3.md` bf7083f3473bd26e261346e047b244c6, `blind_reconstruction_A.md` 3b515c8de2fe4e03f2dd819b9acf6901, `blind_reconstruction_A2.md` 336421e2729f75ee770f61780a81d327; in `targets/constant-potential-flat/`: `constructor_A2.md` 8a74776d2369ea1cc04f96e28458adc6, `blind_reconstruction_A2.md` 407290e9a9331c3a0cd817faa7b60161.

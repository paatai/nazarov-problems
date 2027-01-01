Curated by Paata Ivanisvili

# STATUS: `paper/reflectionless-middle-range`

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**31 December 2026, 16:10 PT: one number in a numerical remark; the paper stays FINAL.** Section 1.6, end of the fourth sentence: the kernels with one weight and one function H are not positive any more for s larger than about **1.5**; fix F8 had made 1.55 of it. The number 1.55 comes from a numerical table of 30 December, 09:47 PT; two hours later the constructors found that its values near s = 1.5 are too large (`targets/riesz-reflectionless-middle-range/AUDIT.md`, note at the end). Draft 1 had 1.5, and report 1 had accepted it. The remark is not used in a proof; no theorem and no proof changed. **The paper auditors have not read this change.** Old and new PDF compared word by word: only this number differs. 14 pages, three runs of pdflatex, no errors, no undefined references, no overfull boxes. md5 values: table below.

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Question 1.2(a) of Jaye and Nazarov has a positive answer, and the maximum principle of Eiderman and Nazarov holds, for 1 < s ≤ 1.4012 in every dimension d ≥ 3 (`paper/reflectionless-every-dimension`) and for d = 3 for 1 < s ≤ 1.471 (for s > 1.4012 only in `targets/riesz-reflectionless-middle-range`, not in a paper); computer-assisted for s > 4/3; sheets N047 and N052. Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: `REVISIONS.md`, section "Note on later results". 14 pages. md5 values: table below. Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

**30 December 2026, 19:47 PT: note on later results; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** Question 1.2(a) of Jaye and Nazarov is now answered with yes in every dimension d ≥ 3 for all 1 < s ≤ 1.4012 and slightly beyond (`targets/riesz-reflectionless-all-dimensions/AUDIT.md`; sheet N052, Theorem VII), and for d = 3 for all 1 < s < 1.471 + ε₀, where ε₀ = 0.0005 is possible (`targets/riesz-reflectionless-middle-range/AUDIT.md`, Part III; Theorem VI). For s > 4/3 the proofs are computer-assisted; they have passed hostile audits and blind reconstructions, and they are not in a paper yet, except for d = 3 and s ≤ 7/5. (Added at 23:05 PT: the part s ≤ 1.4012, for every d ≥ 3, is in the final paper `reflectionless-every-dimension` now. Credit, found in the audit of that paper: Section 1.4 names Mateu, Prat and Verdera for the positivity of the symmetrization with 0 < s < 1; it was proved before by L. Prat, Potential theory of signed Riesz kernels: capacity and Hausdorff measure, Int. Math. Res. Not. 2004, no. 19, 937–981.) So the maximum principle of Eiderman and Nazarov holds for these s (sheet N047). The lists of the open s in Section 1.6 are shorter now: for d = 3 open is 1.471 + ε₀ ≤ s ≤ 2 − η(3); for d ≥ 4 the open non-integer s begin at 1.4012 + η′_d, with some η′_d > 0 that is not computed, in place of a number slightly larger than 4/3.

"No reflectionless measures in the middle range: Riesz transforms of dimension 1 < s ≤ 7/5 in ℝ³". **Version 1.1**, built 30 December 2026, 15:32 PT (audited draft: draft 1, 30 December 2026, 13:44 PT). This file: 30 December 2026, 15:34 PT. Problems N052, part (a), and N047; **both stay partial.** Open for d = 3: 7/5 + ε₁ ≤ s ≤ 2 − η(3); for d ≥ 4 nothing new. Section 1.6 says so.

| | |
|---|---|
| Pages | 14, 20 references (draft: 13 pages, 18 references), `amsart` |
| `main.tex` | md5 `c0b6bb7079ab7b1c465871e518587331` (before the change of 31 December 2026, 16:10 PT: `ea99ca754b882c4eccb15785a2664762`; before the note of 31 December 2026, 08:25 PT: `c59423f84711670ea51cb2f2ca32b41c`; draft: `f735696bfdb7ccae0b642996da8e1246`) |
| `main.pdf` | md5 `a3fc1e86679ab7e145c40fa0ddc496c2` (before the change of 31 December 2026, 16:10 PT: `7c27db54bb2484f8c8f4a77e4f09ee65`; before the note of 31 December 2026, 08:25 PT: `80ef4386f4d8270e83039dd7ccaeeb46`; changes with every build) |
| `AUDIT_paper_1.md` | md5 `f431322d377d8091340307893eccecbb`; ACCEPT WITH FIXES (1 minor, 3 cosmetic, one of them on the sheet N052); programs in `code_audit1/` (in the report: `n047_AUDIT_paper_MR_1_code`) |
| `AUDIT_paper_2.md` | md5 `82f3aa56da934c7f4380408fa1657802`; ACCEPT WITH FIXES (2 minor, 6 cosmetic, 3 corresponding places on the sheet N052); programs in `code_audit2/` (in the report: `n047_AUDIT_paper_MR_2_code`) |
| Target | `targets/riesz-reflectionless-middle-range/`, texts R10 and R11, with their audits and blind reconstructions |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes |

## What is proved, and with what help

- Theorem 1.3 and Theorem 1.4 are proved, given (a) quoted theorems of two final papers of this collection: `reflectionless-cubic-identity` (Theorems 1 and 5, Proposition 7.3, Lemma 2.2) and `riesz-max-principle` (Theorem E); (b) Proposition 6.4, which is **computer-assisted** and assumes that the processor follows the standard for floating point numbers and that the library functions are accurate.
- Both paper auditors derived all proofs of Sections 2 to 5 and 7 again and found no gap. This includes the conditions (4.5) and (5.5), which only the integrator had read before.
- Both auditors ran the three programs for Proposition 6.4 completely, also the third one for s in [1.4, 1.401]: 0 failures, the numbers of the paper. Each of them compared the function that `verify_S.cpp` computes with an own evaluation of the matrix from the text (auditor 1 also for the other two programs, and on whole cells, the end cells at **x**, 0 and ∞ included).
- For the quoted theorems both auditors checked that the hypotheses hold; they did not audit the proofs again. All readers and auditors were automated.

## Fixes (exact texts in `REVISIONS.md`)

| Fix | Where | Report |
|---|---|---|
| F1: identities of Pohozaev type for the extension; two new references | Section 1.5, references [1], [2] | 1, issue 1; 2, M1 |
| F2: exponents are compared by a computer in exact arithmetic, too | abstract, Section 1.5 | 2, M2a, M2b |
| F3: the factor near **x** and near 0 | Section 6.4 | 1, issue 2; 2, C3 |
| F4: orders of the Taylor expansions | Section 6.4 | 1, issue 3; 2, C2 |
| F5: where the matrix fails at s = 1.402 | Section 6.4, last sentence | 2, C1 |
| F6: "the following bounds" | proof of Lemma 4.9 | 2, C4 |
| F7: nonnegative, and positive for s < 1 | Section 1.4 | 2, C5 |
| F8: about 1.55 in place of 1.5 (taken back on 31 December 2026, see above) | Section 1.6 | 2, C6 |
| O1: neutral sentence on the largest interval | Section 1.6 | 2, O1; 1, option 1 |
| O2: the other two exponents | end of the proof of Lemma 4.9 | 2, O2 |
| README: arguments of two programs | `code/README.md` | 2, Section 5 |
| Sheet N052 (five places), sheet N047 (one place) | pairs in the delivery note of the merge | 1, issues 1 and 4; 2, S1 to S3 |

**Where the reports differ.** F1 joins both texts: the two papers with such identities (report 1), the correct description of the paper of Ros-Oton and Serra (report 2). F3 and F4 have the text of report 1. F8: report 1 had accepted the number 1.5; the record named in report 2 has positive margins at s = 1.5 and negative ones from s = 1.6 on, and 1.55 is the weaker claim. F5 was tested again by the merger with another program (`code_audit1/fail1402.py`): negative eigenvalues at |p| = 2.2, 8 and 8.3, none from |p| = 8.5 on.

**Not applied:** three options of report 1. Option 2 (H > 0 is contained in the positivity of M(p)) would change the wording of Theorem 5.14 without need. Option 3 (title) is a matter of taste. Option 4 is about another paper (`riesz-max-principle`, paragraph on the scope).

After the fixes all changed places were read again in the PDF, with the text before and after them.

## Statements and sources

| Paper | Source | Comment |
|---|---|---|
| Theorem 1.3 | R11, Theorem 3 | for 1 < s ≤ 4/3 quoted from `reflectionless-cubic-identity` |
| Theorem 1.4 | R11, Corollary | argument of Eiderman and Nazarov |
| Theorem 3.5 (certificate ⇒ μ = 0) | Theorem R of `reduction_R9_S3.md` | only the two kinds of terms that are needed |
| Remark 5.9 (exact square) | R10, (3.4); blind reconstruction (B1) | |
| Theorem 5.14 (pointwise criterion) | R10, Theorem 2 | under weaker and shorter conditions, see points 2 and 3 below |
| Proposition 6.4 (matrix inequality) | R11, Section 3 | **computer-assisted** |

## What differs from the audited texts of the target (record of draft 1)

1. Lemma 2.6 (the Riesz transform is constant on μ) has the direct proof of the hostile auditor of R10. So no truncated transforms are needed.
2. The bounds (M) of the kernel (Lemma 4.9) follow the blind reconstruction of R10, Section 3.5, but for general numbers s′, ℓ, j₀, m. The conditions (4.5) are an extraction by the integrator from the two proofs; they are weaker than (H2) of the text.
3. The identity in Section 5.2 is proved in one step, with one vector field, as in the blind reconstruction. The flux conditions (5.5) are formulated by the integrator in place of the list (4.1) of the text; the list implies them. Proposition 5.7 is stated with a lower bound λ(p)c² of the integrand, where λ may be negative at some points; this paper uses only λ ≥ 0.
4. Notation: ℓ for the weight e of the text, **x** for the pole, 𝔮 for the integrand.
5. The remark at the end of Section 6.4 (ε₁ = 0.001 is possible) is a by-product of the hostile audit of R11, Step 9. One program was applied, by the hostile auditor, by the integrator and by both paper auditors. The theorems do not use it.

## Data and programs (folder `code/`, described in `code/README.md`)

Only `code/README.md` has changed (md5 `96da1a9dbadf12492b67eafa5634b4e8`, before `c3553dc7b3e2c8526f98e5bb8fb8c954`).

| File | md5 | Written by | Result of the complete run |
|---|---|---|---|
| `cert_S_1333_1400.txt` (data) | `ed21dca5ab694abe6e090a1bb18dadc4` | constructor | |
| `verify_S.cpp` (Section 6.4) | `68fe6ce17cac053748a4f063e3c7d4da` | constructor | 25,494 cells, 212,792 after divisions, 18,393,115 boxes, **0 failures**; 17 minutes |
| `second_program/cert11.cpp` | `3ffbdbb3d045727f9d183bb748737822` | blind reader, from the statement and the data only | 68,666 boxes and 116 strips, **0 failures**; 2.5 minutes |
| `third_program/indep_verify_S.cpp` | `d3839628af55bddcc551e6c85d8fa183` | hostile auditor, from (5.12) and (6.2) | 6,653 cells, 147,987 after divisions, 4,682,625 boxes, **0 failures**; 4 minutes. For s in [1.4, 1.401]: 436,081 boxes, 0 failures |
| `check_matrix.py` | `d0b29805041bdb63964579c8e2d8cd1c` | integrator | part (a), exact: (4.1), (4.4), (4.5), (5.5) hold for all s in [1.333, 1.4]; part (b), numerical |
| `check_identity.py` | `a4b88270ec97b7ac43dfd4bede5b79b6` | integrator | numerical test of the identity in Step 1 of Proposition 5.7, relative error 10⁻⁴⁰ |

Complete runs: the integrator, paper auditor 1 and paper auditor 2, always with the same numbers. `verify_S.cpp` differs in one line from the audited version in the target folder (md5 `d959c0cbc6ea4d46d84a07c46da202ef`): Fix 1 of the hostile audit of R11, the square of the half-length of the interval of s is now an interval and not a rounded number.

## References

The data of all journal articles were compared with Crossref by both auditors (the two new ones by auditor 1). Opened: see the reports. Not opened: [CS07], [Mel95], [MPV05], [NTV03], [Vih96]; no proof needs them, because Lemma 5.3 proves what is used of [CS07].

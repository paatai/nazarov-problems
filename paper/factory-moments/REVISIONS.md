# Revisions: factory-moments (P047-Q2, problem N186)

## Revision 1 (2026-12-08 10:15 PT)

- Audited version: `main.tex` md5 `d7664c69673134439cd2e4ec64d5e8df`, `main.pdf` md5
  `486e39e7a9869f47c0602cbccaa877f8` (18 pages).
- Revised version: `main.tex` md5 `9ea6c89d47e929bfbb3892bbfb89e915` (788 lines), `main.pdf` md5
  `6412808d4fa19d5398e09af09c14db3b` (18 pages).
- Line numbers below refer to the revised `main.tex`. No line was added or removed, so they are also
  the line numbers of the audited version. For Fix 1, audit 1 gives lines 383, 384 and 108; in the
  file these sentences are on lines 384, 385 and 109. All replacements were applied by exact string
  match, with the auditors' texts.
- No statement, proof or constant was changed.

### Required changes

1. Audit 1, Fix 1(a). Line 384, title of Remark 3.1: `[Taylor's construction]` became
   `[Taylor's construction; a sketch]`.
2. Audit 1, Fix 1(b). Line 385, first sentence of Remark 3.1:
   "Theorem A is a routine consequence of Taylor's construction [Ta, Section 3]." became
   "We sketch how Theorem A also follows from Taylor's construction [Ta, Section 3]. The sketch is
   not used elsewhere in this paper; Theorem A is proved in full above."
3. Audit 1, Fix 1(c). Line 109, paragraph after Theorem A: "(Remark 3.1)" became
   "(sketched in Remark 3.1)".
4. Audit 1, Fix 2. Line 647, Section 6, last sentence of the paragraph on Proposition C(b):
   "...; for M=16 the computed range does not show the limit." became "... . They do not show the
   limit as J -> infinity: at the largest J computed every value is still decreasing, by about 1% per
   step for M=1, by about 3% and 6% per step for M=4 and alpha=1/2 and 1/4, and by about 30% per step
   for M=16." The percentages were re-checked against the shipped outputs in `code/`: -1.0% and -0.9%
   (M=1), -2.8% and -5.9% (M=4), -29% (M=16).
5. Audit 2, R1. Line 151, Section 1, "Context": "In his counting ... His necessity part" became
   "In Taylor's counting ... Taylor's necessity part".
6. Audit 2, R2(a). Line 53, last sentence of the abstract: "the cusp for alpha >= 1" became
   "the cusp for alpha >= 1 with 2 alpha not in 2N".
7. Audit 2, R2(b). Line 144, Section 1, end of the paragraph after Corollary C1: "For alpha >= 1 we
   do not know whether the cusp satisfies (U_alpha), and nothing proved here" became "For alpha >= 1
   with 2 alpha not in 2N we do not know whether the cusp satisfies (U_alpha) (for 2 alpha in 2N it is
   a polynomial and satisfies (U_alpha) by Theorem A), and nothing proved here". This is the auditor's
   exact text, including its parenthesis; the rest of the sentence is unchanged.

### Optional changes applied (pure wording, improving accuracy)

8. Audit 1, R2. Line 625, Remark 5.2: "is of the largest order permitted for f_0 by
   [Ta, Theorem 1.1]" became "decays at the fastest power rate permitted for f_0 by
   [Ta, Theorem 1.1]".
9. Audit 1, R3. Line 641, Section 6: "for n in {4,16,64,256,1024} and all k" became
   "for n in {4,16,64,256,1024} (for Step 2(a), n >= 16) and all k". Checked:
   `check_lemma_4_1_barriers.py` tests Step 2(a) for n in {16, 64, 256, 1024} only.
10. Audit 2, O1. Line 53, abstract: "whose tails are O(n^-alpha) uniformly near 1/2" became "whose
    tails are O(n^-alpha) uniformly for p in [1/8, 7/8]". This is exactly the hypothesis of
    Proposition C(b).
11. Audit 2, O2. Line 641, Section 6: "holds with minimal relative margins 0.079, 0.145, 0.231,
    0.363 and 0.608 for" became "holds with minimal margins 0.079, 0.145, 0.231, 0.363 and 0.608,
    measured as (left side minus right side) divided by K((x-xi) sqrt(2n)/c_0), for". Checked: the
    script divides by this quantity.

### Optional change declined

- Audit 1, R1 (Remark 3.1, the number of rounds). It replaces the sentence on fair tosses by a new
  argument: unused tosses are kept for later use, so the number of rounds is at most the number of
  p-tosses plus the number of fair tosses. The argument is correct, but it changes the content of the
  sketch and not just its wording, so it is not applied. Remark 3.1 is now labelled a sketch, and
  nothing in the paper uses it.

### Unchanged by the auditors' own assessment

- Audit 1, "Notes needing no change". In the proof of Proposition 7.2(b) the extra factor 2^alpha
  makes the stated bound larger, and it remains correct. "Exact rational arithmetic" in Section 6
  refers to the Bernstein coefficients.

### Build

- pdflatex, four passes, run in a scratch directory; only `main.pdf` was copied here.
- The log has no warnings, no undefined references or citations and no overfull or underfull boxes.
- 18 pages. PDF metadata is unchanged: the title, Author "Curated by Paata Ivanisvili", and empty
  Creator and Producer.
- No auxiliary files are in this directory. The author line and the acknowledgment are unchanged.

### STATUS.md

- Updated: the md5 values, the audit record and the status line.
- Also corrected, as audit 2 (section F) noted:
  - the Scope list now reads "the cusp for alpha >= 1 with 2 alpha not in 2N";
  - the Theorem A row now reads "in Taylor's counting";
  - the source of the [DL] chapter check is stated precisely;
  - the numerics note is updated.

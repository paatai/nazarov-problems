Curated by Paata Ivanisvili

# STATUS: "The centroids, the Steiner point and the circumcentre of a convex body in high dimensions", version 1.0

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 12:02 PT: dated notes.** Section 1.2 and Section 7: Theorem 1 is true for d = 7, too (sheet N121, Theorem F(b)). Section 7: Δ_d ≤ 1.05 h*_d for every d ≥ 4, and the results for d = 4 (sheet N121, Theorem K). No theorem and no proof was changed; version number and status stay. `main.tex` md5 be919c5199a2d3fe10b20bc554e5e42f (before: 68df73994c1b061f99e6b1229b46f719), `main.pdf` 16 pages.

**30 December 2026, 17:43 PT: dated note, extended.** Section 7, last question: for d = 4 the bound |g−o| < (c_4/2)·diam K is proved also if o is in the convex hull of at most three contact points (sheet N121, Theorem K(e); computer-assisted, not in this paper). No theorem and no proof was changed; version number and status stay. `main.tex` md5 c15830a667f5facf8ca19e69ee9b8ba6 (before: be919c5199a2d3fe10b20bc554e5e42f), `main.pdf` 16 pages.

Version 1.0, 30 December 2026, 09:50 PT. Problem N121 (stays PARTIAL), dimensions d ≥ 3 (Theorem 5: d ≥ 2).

| | |
|---|---|
| Pages | 16 |
| `main.tex` | md5 `68df73994c1b061f99e6b1229b46f719` |
| `main.pdf` | md5 `94e65e3ad035553f2bdf42ba0b0c727b` (contains a time stamp) |
| `main.tex` of version 0.2, the object of both audits | md5 `40d86333bbaf6ce66f8358b6258b800a` |
| `AUDIT_paper_1.md` | md5 `6a6c637e3d5d7c8d8a8e79d3f9ad1b7c`; 8 minor and 4 cosmetic corrections, 7 optional; programs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `e04e7d9951ba42baf723bdeac7f011ff`; 7 minor and 3 cosmetic corrections, 6 optional; programs in `code_audit2/` |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, one overfull box of 3.5 pt |

Both auditors derived every step of every proof again. All five theorems are true. One statement was printed wrongly: Theorem 3(a) needs the condition φ < π/2.

## Fixes of the paper audits (version 0.2 to version 1.0)

A1 = audit 1, A2 = audit 2. Exact old and new texts: `REVISIONS.md`. The pages are those of version 1.0.

| no. | source | class | place | change |
|---|---|---|---|---|
| 1 | A1.9, A2.10 | cosmetic | PDF information (line 8) | the title of an older version |
| 2 | A1.12, A2 (Section 7) | cosmetic | title page (p. 1) | fixed date and version |
| 3 | A1.8, A2.12 | minor | abstract, result (5) (p. 1) | the constant is the value of an extremal problem, not a number |
| 4 | A1.3, A2.5 | minor | Section 1.2, before Theorem 2 (p. 2) | thin cylinders give only values close to c_{d−1}; the strict inequality comes from other bodies |
| 5 | A1.1, A2.1 | minor (the printed statement was false for obtuse angles) | Theorem 3(a) (p. 2) | the condition φ < π/2 was missing |
| 6 | A1.4, A2.4 | minor | Section 1.2, after Theorem 3 (p. 2) | references for the planar values |
| 7 | A2 optional O2, A1 optional O2 | optional | Section 1.2, after Theorem 5 (p. 3) | pointer to the new Remark 6.1 |
| 8 | A1.5, A2 optional O3 | minor | Section 1.3, idea of Theorem 2 (p. 3) | pointer to the new Remark 3.2 |
| 9 | A1 optional O5, A2 optional O4 | optional | Section 2.1 (p. 4) | reference for Linhart's inequality and its case of equality |
| 10 | A2.6, A1 optional O7 | minor | Proposition 2.2 (p. 5) | θ = 0 < t does not occur |
| 11 | A1.6, A2.6 | minor | Section 2.3 (first paragraph, Lemma 2.3) and proof of Lemma 2.4 (p. 6) | the slice y = 0 < t is not covered by the program and is not needed |
| 12 | A1.7, A2.7, A2 optional O6 | minor | Section 2.5, before (2.18) (p. 8) | the quoted lemmas stand under other assumptions; empty sections; two uses of the letter ϱ |
| 13 | A1.10, A2 optional O5 | cosmetic | Section 2.5, Steps 1 and 3 (p. 8) | the number k is exactly 8/5 for d = 8 |
| 14 | A2.7, A1.7 | minor | Section 2.5, Step 3 (p. 8) | use of [High, Lemma 6.11]; the trivial case |
| 15 | A2.3 | minor | Section 3.2, first sentences (p. 9) | a body that is nearly optimal is enough; the existence of an optimal one was proved with a computation |
| 16 | A1.5, A2 optional O3 | minor | new Remark 3.2 after Lemma 3.1 (p. 10) | the constant √3 is sharp; this was claimed without a proof |
| 17 | A2.3 | minor | Section 3.4, last lines (p. 11) | the same as in Section 3.2 |
| 18 | A1 optional O6 | optional | proof of Lemma 4.1 (p. 12) | the case ψ_0 = π/2 |
| 19 | A1.1, A2.1 | minor | proof of Theorem 3(a) (p. 12) | the condition φ < π/2 was missing |
| 20 | A1.2, A2.2 | minor | Section 5, definition of f (p. 13) | "largest" had to be "smallest"; the new text is an explicit formula |
| 21 | A2 optional O2, A1 optional O2 | optional | new Remark 6.1 after the proof of Theorem 5(b) (p. 15) | symmetric maximizers; h*_d is also sharp for |g−o| itself |
| 22 | A1 optional O1, A2 optional O1 | optional (both auditors found this proof independently) | Section 6.3, the case m = 1 (p. 15) | a shorter proof of h_{1,d} = c_d/2 without symmetrization and polar coordinates; the older proof was correct |
| 23 | A1 optional O4 | optional | Section 7, last item (p. 16) | the gap d = 9 in the list |

Also a comment in `code/four_variables.cpp` (A1.11, A2.11). Not applied: A1, optional O3 (margins of the computation; the two reports give different numbers).

## Results and sources

| Result | Source of the proof in the paper (md5) | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem 1 (b, o; mean width; d ≥ 8) | constructor, text A9, Section 9 (48054fffaff5c2bbb653c78f2adf1c61), with own program | VALID | PROVED, level 1, for all d ≥ 8 (for d ≥ 12, for d = 10, 11 and for d = 8, 9 in three reports; other proofs) |
| Theorem 2 (second term of β_d) | text BO2 (9a4303f6282060001a975897736a12bc), Theorem 6, combined with the blind reader's estimate for large values of u | VALID | PROVED, level 1 (another proof) |
| Theorem 3 (s, o) | blind reader of A9, Section 1 | VALID (for the constructor's proof) | PROVED, level 1 (this proof) |
| Theorem 4 (thin cones) | blind reader of T67, Section 4 (two polygons) | VALID WITH FIXES (for the constructor's proof; one missing step, supplied) | PROVED, level 1 |
| Theorem 5 (g, o; diameter; orthogonal component) | (a), (b): constructor, text DO, Part 1 (b80cf7a92a68a500dd57653ad87c1edf); bounds in (c): blind reader; h_{1,d} = c_d/2: shorter proof, found by both paper auditors independently; Remark 6.1: paper auditor 2 (also in the hostile audit of DO, Lemma S) | VALID | PROVED, level 1 |

All texts and reports: `targets/centres-all-dimensions/` (A9, T67), `targets/centres-boundary-circumcentre/` (BO2), `targets/centres-diameter-circumcentre/` (DO).

**The computation for Theorem 1** (Lemma 2.3 and (2.13)) was made by four authors with four programs: the constructor (double precision with a margin), the hostile auditor, the integrator (`code/four_variables.cpp`) and paper auditor 1 (`code_audit1/own_four_variables.cpp`), the last three with outward rounding. No box was left open.

**Quoted:** `paper/centres-higher-dimensions` 1.0 (Theorems 1, 3, 4, 6; Lemmas 6.4, 6.5, 6.6, 6.9, 6.10, 6.11, 9.1; Sections 6.3 to 6.12; Table 2), `paper/centres-two-distances` 1.0 (Theorem 2, Lemma 3.1, Section 4.1), `paper/centres-of-convex-bodies` 2 (Theorems 2, 4, 6, 7; Proposition 5.3; Sections 6.1, 10; Remark 9.4), and for remarks only Eggleston's theorem and the case d = 3 (folder `targets/centroid-circumcentre-diameter`). If a number changes there, change it here too.

## Later results, not in this version

Theorem 1 for d = 7 (text T10) and two-sided bounds for Δ_d in every dimension (text DO, Part 2) were in checks when this version was made. They could be version 1.1, with two new sections.

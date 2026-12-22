Curated by Paata Ivanisvili

# STATUS — paper/nodal-count-near-round-metrics

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

22 December 2026, 07:00 PT.

- Title: *Eigenfunctions with few nodal domains for generic metrics close to the round sphere*. 25 pages, 40 references, `amsart`.
- Problem N092 (Nazarov and Sodin, ICM 2010, Section 6.5), recorded as disproved for individual eigenfunctions. Target `targets/nodal-count-perturbed-metrics`: hostile audit A and blind reconstruction A, both positive (`AUDIT.md`). Section 1.3 of the paper says what remains open.
- Companion paper: `paper/nodal-count-small-potentials` ("[Iv]" below; potentials in place of metrics). Its version 1.1 has dated notes that point to this paper; they agree with the final version.

| File | md5 |
|---|---|
| `main.tex` (1119 lines) | 5ccb609f54ce48cb7bd6eff52a43581c |
| `main.pdf` (25 pages) | 09643840a6c7393d3dd59f55c4c90b77 |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 6) | 27cc99093f013f4603595bf4b16d13a4 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 6) | 2520978baceb799f0cc08a455cdf0de0 |
| `code/near_round_metric.py` | 9d8c3a520515b001147872ec9c302d25 |
| `code/output.txt` | 36392378b5b51ca68eaa7eb9af3df9bd |
| source C: `constructor_A.md` (with the errata) | 047dcf55f565c494e24f02ceaf5fcb28 |
| source H: `audit_hostile_A.md` | 8d9954f3bcba79ccb166ad579eb0c533 |
| source B: `blind_reconstruction_A.md` | 801964876d0ee796274cfabb928de1a3 |
| [Iv]: `paper/nodal-count-small-potentials/main.tex` (version 1.1) | 1587a6b2e9f5d54b7e6596d2380a5f2d |

Both audits read draft 1 (`main.tex` a77b6c234999fbcabdb24e6df5b2b2c0). All changes: `REVISIONS.md`. No theorem and no constant changed. In the proofs three explanations were added or made precise (Propositions 4.2 and 5.1) and the range of one parameter is stated (Section 6.1); the other changes are credits and wording.

Build: three runs of `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The new PDF was read once completely.

## Paper audits

- Both auditors derived every proof again, also the statements that the two checks of the result do not cover or cover in another form (Corollaries 3, 4; Theorem 7; Lemma 3.2; Propositions 5.1, 5.2; Section 6; Lemmas 7.1–7.3, 8.1; the remarks): all complete and correct.
- Both ran `code/near_round_metric.py` again; the output is the same. Own programs: `code_audit1/` (density of the projected tori; direct comparison of computed eigenfunctions with two plane waves), `code_audit2/` (formulas of Sections 2, 3, 7, 9 and Remark 10.3).

## Deviations from the audits

1. Credit for generic metrics with a symmetry: both audits asked for it; the text of audit 1 is used (it also names Stern and Lewy).
2. The entry for Cianci, Judge, Lin and Sutton is printed in the form "IMRN **2024**, no. 3".
3. The optional remarks in Section 7 of audit 1 are not used.

## Statements: source, checks, printed proof

"Both" = hostile audit and blind reconstruction.

| Paper | Source | Statement checked by | Printed proof |
|---|---|---|---|
| Theorem 1 (almost every ε) | C Theorem 1 | both | Section 9.2, with the polynomials b_p of C 9.2 |
| Theorem 2 (open set; residual subset) | C Theorem 2 | both | Section 9.2; part (b) as in B Section 9 |
| Corollary 3 (the expected law is false) | C Corollary 6 | hostile audit; short consequence of Theorems 1, 2 | C |
| Corollary 4 (random metrics) | C Corollary 7, Gaussian case only | hostile audit; short consequence of Theorem 2(a) | C; measurability by Lemma 8.1 |
| Theorem 5 (degree four) | C Theorem 3 | both | C 9.3; uses [Iv, Lemmas 8.1(b), 8.5, 8.6] (B has another proof with explicit formulas) |
| Theorem 6 (pairs of tori) | C Theorem 5 | both | B 7.3, 7.4; general form: Proposition 6.3 |
| Theorem 7 (criterion) | C Theorem 4 | hostile audit; B proves its own criterion of the same kind (Theorem A) | see the next lines |
| Lemma 3.1 | C Lemma 4.1, B 4.1 | both | B, without the symmetry under time reversal, which is not needed |
| Lemma 3.2 | B 4.2 | B; read again by H for the record | B (C has another argument, C Lemma 4.4) |
| Lemmas 3.3, 3.4 | C Lemma 4.2, (C5) | both | C |
| Proposition 4.1 | B Proposition 1; C Proposition 4.6 | both, in two forms | B; the period 2π/m by comparison of mean actions (C 3.0(b)) |
| Proposition 4.2, Lemma 4.3 | B Lemma 2, Corollary 3; C Lemmas 3.2, 3.3, (C3), (C4) | both, in two forms | B with other exponents, because the small divisor estimate (Lemma 2.1) is proved in the paper |
| Lemma 4.4 | C (C5), (C7); B 4.5, 8.1 | both | both |
| Proposition 5.1 | C Fact F; H Section 2 | H (smooth case) | **written for the paper**: gluing with numbers κ(h), no Maslov indices |
| Proposition 5.2, Lemma 5.3 | C Proposition 5.1, Lemma 5.2; B Proposition 4 | both, in two forms | **combination**: one operator for all tori (C), change of t of size h as a term of first order (B) |
| Lemmas 6.1, 6.2, Section 6.1 | B Section 7 | B; read again by H for the record | B, **with one parameter h = 1/R_n for every energy window and dilated tori sT**; separation h⁵, quasimode error h⁷ |
| Lemma 7.1 | C Lemma 8.1; [Iv, Lemma 7.1] | both | for wave vectors of any length |
| Lemma 7.2 | B 8.4 | B | complete proof added; it gives C₀ = 2 |
| Lemma 7.3 | C Proposition 8.2, Lemma 8.3 | hostile audit; B 8.2 has another form, with a rate | C |
| Proposition 7.4 | B 8.4; C Proposition 8.4 | both, in two forms | B, which is simpler |
| Lemma 8.1 | B Section 9 | B; read again by H | B |
| Lemma 9.1 | [Iv, Lemmas 2.1, 8.2, 8.3] | paper audits of [Iv] | repeated |
| Remark 10.1 (potentials) | C Remark 2 | hostile audit only | short reason |
| Remark 10.2 | C Section 10 | – | corrected: see "Deviations", 3 |
| Remark 10.3 (Liouville metrics) | C Remark 1 | hostile audit only | complete proof; the sentences on ellipsoids are new |
| Remark 10.4 (numerics) | new computation | – | program and output in `code/`; evidence only |

## Fixes of the hostile audit
F1: [HS] is cited with Theorem 2.4 and Propositions 2.1, 2.2. F2: Asch–Knauf, Shnirelman, Lazutkin, Thomas–Wassell are credited in Section 1.5; the counting argument is not claimed as new. F3: the unrefereed manuscript on ellipsoids is mentioned; its proof was not checked. F4: the word "explicit" is not used for f.

## Deviations from the reports on the result
1. Theorem 2(b) is stated with "residual subset" in place of "dense G_δ subset", because δ is a number in the paper.
2. The separation of the quasi-eigenvalues is that of B (all of them, for almost every t), not that of C (most of them). C Section 6 is not used.
3. C and an earlier version of the sheet said that "almost all" great circles have to meet the level set in four points. This can never hold for almost all circles ([Iv, Remark 9.3]). The paper says "except for a set of small area". The two sentences on the sheet N092 were corrected at 05:53 PT (`problem.tex` md5 c8dc7ddba080720a74dea01d245b4605).
4. References added to those of the audit: Berry 1977, Percival 1973 (abstracts and Berry's Section 3 read), Arnold 1963 (named in C).

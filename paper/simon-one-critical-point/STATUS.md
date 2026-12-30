Curated by Paata Ivanisvili

# STATUS: `paper/simon-one-critical-point/` (problem N149, third paper)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 1.1 (21:44 PT, 29 December 2026): an exact condition for every weight is known; the paper stays FINAL.** A note at the end of Section 1.6: the case A = (2 − y)⁴ of question (2) is settled, and an exact, in general not explicit, condition is known for every weight on the line and on the circle, in `paper/szego-all-weights` (draft, paper audits pending; problem N149, `targets/szego-all-weights/AUDIT.md`: hostile audit and two blind reconstructions passed). Question (3) is not concerned. A pointer to the note after Proposition 11.2; new reference [IV]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `cc54c157f0b1e55b2be677b0d1e1c846`, `main.pdf` md5 `c738f4f18691b9e235366797b36a92a0`, 30 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `3fa2ad1cc8bad5cd1e640fe75a91a37f`, `main.pdf` md5 `507b8bbd4037af863713f535b9e7005b`.

**Version 1, final**, 29 December 2026, 05:53 PM PT. "Simon's higher-order Szegő conjecture for one critical point of any order, and its Jacobi counterpart at the ends of the spectrum". 30 pages, 27 references, `amsart`. Target: `targets/simon-one-critical-point/` (record of the checks: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | cc54c157f0b1e55b2be677b0d1e1c846 (version 1: 3fa2ad1cc8bad5cd1e640fe75a91a37f) |
| `main.pdf` (contains a time stamp, changes with every build) | c738f4f18691b9e235366797b36a92a0 (version 1: 507b8bbd4037af863713f535b9e7005b) |
| draft that both auditors read (29 pages, 23 references) | 17a60f4e9055729e758b1bad5843afb2 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

**Paper audits.** Both read the whole draft and worked independently of each other. No fatal and no major issue; every statement is correct and every proof is complete.

| Audit | Verdict | Fixes | md5 | Programs |
|---|---|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES | 1 required, 8 recommended, 6 optional | 04bccce56c92c57212ec3d594f267e1d | `code_audit1/` (in the report: `n149_code_audit1/`) |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES | 3 minor, 7 cosmetic, 1 optional | e8285fded8c10ce8597ac15a6bd941bd | `code_audit2/` (in the report: `n149_code_audit2/`), with its fixes as a tested patch |

The merger is the author of audit 1. Every changed place was read again in the final PDF, with the pages before and after it; the numbers of all 125 labels of the draft were compared by a program.

## 0. The fixes, and where they were made

A1-n is fix n of audit 1, A2-n is issue n of audit 2. No number of a theorem, lemma or formula of the draft has changed; new are only Remark 8.5 and formula (8.6) at the end of Section 8, and four references.

| | Place | Content | Source |
|---|---|---|---|
| 1 | end of Section 8: Remark 8.5, (8.6) | the limit energy on the line is a sum of two conserved energies of the Korteweg–de Vries equation: exact formula and proof. The draft asserted this and proved only an inequality; no theorem depends on it | A1-1 (required), A2-1. Statement, constant and frame of A2; the relation between the two transmission coefficients is proved as in A1 (three lines instead of a limit argument) |
| 2 | 1.4, One critical point | "under each of the following additional assumptions"; the case α ∈ ℓ⁶ added (paper II; Du, Theorem 5.9) | A1-2, A2-6; text of A1 |
| 3 | 1.4, end of the second paragraph | the withdrawn preprint arXiv:2601.12332 | A1-3, A2-3; text of A2 |
| 4 | 1.4, after (1.8) | the counterexample is stated for m ≥ 3, 3 ≤ k ≤ m | A1-4, A2-5; text of A2 |
| 5 | 1.4, Several critical points | Lukic had pointed out the possibility of new exceptional points | A1-5, A2-2; text of A2 |
| 6 | 2.4, before Lemma 2.6; references [2], [5] | the matrix K and the sum P_n are known from Delsarte and Genin | A1-6 |
| 7 | 1.5, item 3; reference [21] | reflectionless potentials: Breimesser, Pearson, Remling | A1-7 |
| 8 | proof of Lemma 4.6, Step 1 | "If tn is outside the supports of all ζ_l, then G_n = I" (the old sentence was false if waves cancel; harmless) | A1-8 |
| 9 | 1.1, before Theorem 1.1 | one point and two opposite points are regarded as regular polygons | A1-9 |
| 10 | 11.1 | Ω is not empty | A2-4 |
| 11 | 11.2, Step 1 | Λημ is large; eigenvalues in (−∞, −2−δ/3]; why the test functions do not interact | A1-10, A2-8; combined |
| 12 | 1.2 | A(J_0) acts on sequences on ℤ | A1-11 |
| 13 | 1.4, Jacobi matrices | the case dj ∈ ℓ⁴ (paper I, Theorem 1(a)) | A1-12 |
| 14 | 3.2, after (V6); reference [25] | available storage and required supply (Willems) | A1-13, A2-10; text of A2, next to the other remark on the literature |
| 15 | 1.4, Several critical points | Du, Theorem 5.12 | A1-14 |
| 16 | subject classification | 35Q53 added | A1-15 |
| 17 | Remark 11.3 | the letter ϱ instead of Θ; which numbers are invariant under scaling | A2-7 (also a remark of A1) |
| 18 | (W2) in Section 8.3 | spurious blank removed | A2-9 |
| 19 | Remark 3.2 | the assumption (R) cannot be omitted: example ∫(u″+2u³)² | A2-11 (optional; the proof is complete in A2 and was derived again by the author of A1) |

**Not applied:** nothing. Two remarks of audit 1 on notation, for which it proposes no text (Λ is the functional and in Proposition 11.2 also a number of sites; j in "dj ∈ ℓ^{j+1}"), were left as they are.

## 1. Sources (md5 when the paper was written)

| File | md5 |
|---|---|
| `targets/simon-one-critical-point/constructor_A.md` | b3f1553dd0c0452291a3b92a82da1425 |
| … `audit_hostile_A.md` | 99a706341c119e8cfa5d788cb68b7cac |
| … `blind_reconstruction_A.md` | 180fc9a6fb63d01e0ad39f5dea48e2aa |
| … `blind_statements_A.md` | e3fc23562ad32ca65996c0f5c00e2f91 |

## 2. Statements, and how often they were checked

The last column lists the checks before the paper audits. Both paper audits have derived all statements of the draft again (all rows except the last three).

| Paper | Target | Checked by |
|---|---|---|
| Theorem 1.1 (circle, regular N-gon, equal multiplicity m; N = 1: Simon's conjecture for one critical point) | Theorem A | hostile audit; blind reconstruction |
| Theorem 1.2 (zeros of A in [−2,2] exactly ±2, both of multiplicity 2k) | Theorem B | hostile audit; blind reconstruction |
| Corollary 1.3 (spectrum in [−2,2]) | Corollary | both; the convention for even m is a fix of both |
| Theorem 1.4 (A = (y(4−y²))^{2k}, k ≥ 2: not sufficient) | Theorem C | both |
| Theorem 1.5 (two-sided estimates) | Proposition (coercivity) | both, by two different proofs |
| Proposition 11.1 (equal multiplicities m ≥ 3: only regular polygons) | Remark (c) | hostile audit, writer; not in the blind statements. **Both paper audits: correct** (every step derived again, amplitude of the third wave confirmed numerically) |
| Proposition 11.2 (a zero of multiplicity ≥ 6 at one end only) | Remark (b), k ≥ 3 | proof by the hostile auditor, checked by the writer; not in the blind statements. **Both paper audits: correct** (every step derived again, number of eigenvalues confirmed numerically) |
| Lemma 2.3, Step 2 (finite sections), and Lemma 2.6 (two-sided Geronimus relations) | proofs of the writer | writer. **Both paper audits: correct** (12 digits numerically) |
| Remark 8.5 (E is a sum of two Korteweg–de Vries energies; not used) | – | found by both paper audits, two proofs; exact formula checked on three potentials (audit 2), on solitons for m = 1, 2, 3 and on the image of the Miura map (audit 1) |
| Remark 3.2, the example | – | audit 2; derived again by the merger |
| Remark 11.3 (second proof of Theorem 1.5) | proof of the constructor | hostile audit; only the idea is described, and the paper audits did not check more |

## 3. Which proof was taken, and what is new in the presentation

- Sections 3–6, 8, 10: blind reconstruction, Sections 1–4, 7, 9.
- **Lemma 2.3 (two-sided sum rule, one measure for all A): hostile audit, Lemma 1 (this is F2).** Step 2 (perturbation determinant by finite sections) was written out by the writer. It replaces Lemma 6.1 of the blind reconstruction.
- **Lemma 2.6 (Geronimus relations, two-sided): proof of the writer.** K² − 2 with K = Jacobi matrix with zero diagonal and off-diagonal entries ((1−α_{n−1})(1+α_n))^{1/2}. Paper II has another proof by the half-line sum rule. Checked numerically: `targets/simon-one-critical-point/code_integration/check_sumrule_geronimus.py`.
- Lemma 2.2 (truncation on the circle), Lemma 2.5 (truncation on the line): as in paper II, Lemmas 2.1 and 5.1, repeated so that the paper is self-contained.
- Proposition 11.1: the normal form argument of the hostile audit, with the coefficient of the third wave computed by summation by parts.
- Proposition 11.2: hostile audit, Section 9(b), with all error terms written out.
- Quoted without proof: Szegő–Geronimus theory of Schur functions, Rakhmanov's and Denisov's theorems, the sum rule and semicontinuity of Nazarov–Peherstorfer–Volberg–Yuditskii (Theorem 1.4, (10), Corollary 2.3, Lemma 6.8), the Geronimus relations for half-line matrices (Corollary 1.3 only), Wiener's lemma.

## 4. Points for the paper auditors

The draft version of this file listed twelve points to attack. Both reports go through all of them. No argument was changed; one sentence in the proof of Lemma 4.6 and one in the proof of Proposition 11.2 were made precise (fixes 8 and 11).

## 5. Checks by the writer (29 December 2026)

- All steps were derived again by hand while the paper was written. One more reading of the whole final text, with all computations, was finished on 29 December 2026, 04:19 PM PT (of the draft, md5 17a60f4e…); no error was found and nothing was changed.
- Lemmas 2.3 and 2.6: `check_sumrule_geronimus.py` (10 digits; four weights, matrices with up to four eigenvalues outside [−2,2]).
- The counterexample to Proposition 8.4 of arXiv:2605.06722: by hand and with `preprint_prop_8_4.py`.
- The normalization of the energies after Propositions 5.2 and 8.4: `check_energies.py` (scattering side against the local densities; 5 digits).
- Proposition 11.1, Step 2: `check_third_wave.py` (the amplitude of the third wave for three pairs of points, among them 0, π/2 and an equilateral pair; convergence to the predicted limit).
- Proposition 11.2, Step 1: `check_one_edge.py` (shift of the lower edge η²μ²/32, number of eigenvalues proportional to Λημ).

The programs and their outputs are in `targets/simon-one-critical-point/code_integration/`. They are evidence only; no proof depends on them.

## 6. Literature: what was opened

- Opened at the statements used: Nazarov–Peherstorfer–Volberg–Yuditskii (arXiv version 3: Sections 1–3, 6.3), Kupin 2005 (journal version: introduction, Sections 3, 6.1, 6.2), Kupin 2004 (Theorem 0.1), Yan 2018 (arXiv: Theorem 4, Lemmas 4–6), Lukic 2013 and 2016 (introductions), Simon–Zlatoš 2005 (Theorems 1.2–1.4), Golinskii–Zlatoš 2007 (introduction), Breuer–Simon–Zeitouni 2018 (Theorems 2.5, 7.1), Du 2023 (Theorem 4.52), Piao 2026 (arXiv:2605.06722, Sections 1, 3, 8; arXiv:2604.23032, Section 5), Yan 2026 (abstract), Laurens 2023 ((1.10), (2.7)).
- Bibliographic data of the new entries (Kupin 2005, Koch–Tataru, Laurens, Molchanov–Novitskii–Vainberg) from Crossref; the other entries are those of paper II.
- Denisov–Kupin 2006 in the arXiv version math/0404506 (introduction, Theorem 2.3).
- Opened in addition by the paper audits: Killip–Simon 2003 (Theorem 1), Laptev–Naboko–Safronov 2003 (Theorem 1.2), Denisov 2004 (statement), Koch–Tataru 2018 (introduction), Du 2023 (Theorems 5.9, 5.12), Laurens 2023 ((1.1), (1.5), (2.7)), Derevyagin–Vinet–Zhedanov 2012 (Section 4), Remling 2011 (introduction). Bibliographic data compared with Crossref.
- Not opened: Simon's two books (as in papers I and II), Molchanov–Novitskii–Vainberg 2001 (quoted after Kupin 2005), Delsarte–Genin 1986 (quoted after Derevyagin–Vinet–Zhedanov), Willems 1972 (data from Crossref).
- Search for newer work on 29 December 2026 (arXiv: "higher-order Szegő", "Lukic conjecture", "Verblunsky coefficients", "Killip–Simon"): nothing that contains the theorems.

## 7. Open points of the paper (Section 1.6 there)

(1) Interior zeros of multiplicity ≥ 6 without dj ∈ ℓ⁶. (2) Zeros at ±2 together with other zeros, different multiplicities at 2 and −2, a zero of multiplicity ≥ 4 at one end only; simplest case A = (2−y)⁴. (3) Kupin's conditions for the weights (4−y²)^{j−1/2} with even j and general J. (4) On the circle: several critical points with some multiplicity ≥ 3 that are not as in Theorem 1.1, for α ∉ ℓ⁶.

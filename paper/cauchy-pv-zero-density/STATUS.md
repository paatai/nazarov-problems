Curated by Paata Ivanisvili

**30 December 2026, 23:23 PT: notes on later papers.** Dated notes in the abstract, in Section 1.1 and in Section 11.2: that no full characterization is known was the state when the paper was written. Since then all solutions are parametrized, the positive ones by folded combs (`paper/cauchy-combs`, Theorem 1.6), all finite complex ones by planar flat surfaces (`paper/cauchy-planar-flat-surfaces`, Theorems 1.1 and 1.2); both papers are final. With atoms the equation itself remains at every atom; this is added to the note of 07:16 PT in Section 11.3, too. One reference added, [28]; the later references have moved by one. `paper/cauchy-combs` is cited as version 1.2 now (Theorem 1.6 has the same number). No theorem, no proof and no number of a statement changed; the paper stays final. The new sentences were not read by the paper auditors; one more reader compared them with the cited theorems. `main.tex` md5 be7d3329af7e7e33c3bc6faf9c65d214 (before: 6970d4baeaab718e3e74b2cddaeb1b50), `main.pdf` md5 72e137f5fbaf9d3acb6e3be3dfb514a1, 20 pages.

**30 December 2026, 07:16 PT: note on a later paper.** Dated note in Section 11.3: all positive solutions are described by folded combs and conformal embeddings of them; this is not a condition on a given set and a given weight (`paper/cauchy-combs`, Theorem 1.6, version 1.1, final). One reference added; no theorem and no proof changed. `main.tex` md5 6970d4baeaab718e3e74b2cddaeb1b50 (before: e37e78b21a82ef271b2b0ce6d8f4d45c), `main.pdf` 20 pages.

**22 December 2026, 19:35 PT: outdated status sentences corrected.** Sections 1.4 and 11.2 now say, in dated notes, that the structure theorem holds for all complex measures without atoms (`paper/pv-cauchy-structure`, Theorem 1 and Corollary 1.1(a)). New reference [16]; the later references have moved by one. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `e37e78b21a82ef271b2b0ce6d8f4d45c`, `main.pdf` md5 `8b2404a567f3cd9a1286c8162f35c049`, 20 pages. The text before (commit 807d3bcb): `main.tex` md5 `53e35a025eb21bfa4fbf6594fbcc3894`, `main.pdf` md5 `9218e9526fd998a2cfe0b38429ce876a`. Other md5 sums and page numbers in this file are older.

# STATUS — paper/cauchy-pv-zero-density

**Status: FINAL** (main theorem for all finite complex measures; both paper audits passed, all fixes applied; the second independent check of the extension passed; 21 December 2026, 16:38 PT).

- Title: "Measures in the plane with vanishing principal-value Cauchy transform". 20 pages, `amsart`.
- Target: `targets/cauchy-pv-zero-density` (problem N054, question recorded by Jaye and Nazarov, J. Anal. Math. 135 (2018), Section 1.2).
- Verification of the results: `targets/cauchy-pv-zero-density/AUDIT.md` (hostile audit A: VALID WITH FIXES; blind reconstruction A, level 1: C1–C6 VALID;
  coordinator's verdict of 14:42 PT: VERIFIED). The extension to complex measures: see below.
- Files and md5 sums:

| File | md5 |
|---|---|
| `main.tex` (888 lines) | 53e35a025eb21bfa4fbf6594fbcc3894 |
| `main.pdf` (20 pages) | 9218e9526fd998a2cfe0b38429ce876a |
| `main.tex`, draft 1 (the version read by both auditors) | 3051fd27282b360789a4cde68758951c |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull
  boxes. Auxiliary files removed.

## Paper audits

| Audit | Report (md5) | Verdict on draft 1 |
|---|---|---|
| 1 | `AUDIT_paper_1.md` (4714b99f7cf6d4292b05cd2c1e3e9a3c) | ACCEPT WITH FIXES: fatal 0, major 0, minor 11. The extension to complex measures (R, A, B): VALID |
| 2 | `AUDIT_paper_2.md` (fa1f8d3a034d8f9957ae121220f091a7) | ACCEPT WITH FIXES: fatal 0, major 2, minor 10. The extension (R, A): checked line by line, no gap |

**Applied fixes.** Audit 1: M1–M11. Audit 2: M1 and m1–m10; M2 (the complex case) is the extension described below. In short: credits (Tolsa's survey of 2006, Section 5, Problem 4; Tolsa–Verdera, p. 480;
Melnikov–Poltoratski–Volberg, p. 291; Martínez-Finkelshtein–Rakhmanov, Conjecture 5.13, Remark 5.11 and Proposition 5.23; Borcea–Bøgvad; Baryshnikov–Shapiro; Carleson's proof
in the paper of Jones and Wolff; the unrefereed preprint on Conjecture 5.13), "solution" and the curvature are defined, the points a_k are distinct, compact support in the
sketch of the method, the coarea formula is applied to both parts of k, a reason for the formula for N(t), order at infinity "at least" two, the solutions on the real line.

**Overlaps and small differences from the audits.**
- Conjecture 5.13: both audits add it, in different places. It is stated once, in Section 1.1, together with the preprint (audit 2); Section 11.3 points back to it. The class of
  measures in the source is "positive, compact support", so "with compact support" was added and "without atoms" dropped (finite energy excludes atoms).
- Audit 2, m8: "with compact support" was added, because Proposition 5.23 is stated for such measures.
- Audit 2, m10: for the absolute continuity on the line the last remark in Section 5 of Melnikov–Poltoratski–Volberg is cited besides the structure theorem; it is already there.
- Tolsa's survey was read in the author's version: item 4 of Section 5, "Vanishing Cauchy transforms", asks for a complex Borel measure ν whose principal value exists and vanishes
  |ν|-a.e. whether ν is atomic, and notes the decomposition for positive ν.

## The extension to complex measures

Theorem 1 is stated for all finite complex measures. State of the verification:

- Statement and proof: `targets/cauchy-pv-zero-density/blind_reconstruction_A.md` (md5 8ed37cb036b5c8bd60058cfc335adf70), Sections 9.1 (Theorem R) and 9.2 (Theorem A).
- Hostile audit: paper audit 1, Section 2: VALID. Paper audit 2, Section 5: checked line by line, no gap.
- Second independent check: `targets/cauchy-pv-zero-density/blind_reconstruction_B.md` (md5 75a291a8d6d666be2ecc5756c33c8da3): R, A and B VALID with own complete proofs, nothing found in print.
- The text of Section 6 and of the proof of Theorem 5 (Section 7) in its present form was read line by line once more after the merge; no gap was found.

**Choice between the two proofs** (`code_audit1/insert_complex.diff`, `code_audit2/complex_case.diff`). Both are the proof of Section 9 of the blind report; they differ in the organization.

| Step | Audit 1 | Audit 2 | In the paper |
|---|---|---|---|
| Organization | localized Radó theorem on an open set, proved through an auxiliary lemma with a weight β; then Theorem 1 | equivalence (A) ⇔ (B) (Proposition 10.1), then (B) in three steps, then Theorem 1 | three steps, without the auxiliary lemma (its generality is needed only for the structure theorem of audit 1) and without the equivalence |
| The dual measure does not charge E | density from (2.7) | density from a cut-off function | (2.7), which is shorter |
| Duality; bounded test functions | with β | with \|f\| | with \|f\| |
| General h | inside the smearing step | reduction to h = 0 by a complex measure on a circle | reduction to h = 0 |
| Smearing with δ = 0 | condensed | proof of Proposition 10.1 | text of the proof of Proposition 10.1, unchanged |

**Included after the merge:** the structure theorem of audit 1 (its Theorem 8, Theorem B of the blind report: rectifiability for complex measures of finite upper density) as Theorem 5, with its proof in Section 7. The later theorems move up by one number: the table below uses the numbers without it.

**Consequences in the text:** Corollary 1.1 (every solution is carried by a set of σ-finite length; this answers the question in Melnikov–Poltoratski–Volberg, p. 291, for complex measures); the last assertion of
the theorem on locally holomorphic phase is dropped, since Corollary 1.1 (b) contains it; Proposition 10.1 of draft 1 is replaced by the proof of Theorem 1; one more reference on duality (audit 1; its data
were checked, not its text) and one on a variant of Radó's theorem (Gong–Rosay, Proposition C; read in the arXiv version). By a remark in the second check the text says that Radó's theorem itself is not a special case of Theorem 2.

## Source versions

C = `constructor_A.md` (md5 32fdf1b942c64ac393d86deef7dde046); H = `audit_hostile_A.md` (md5 642deb08adfc64c5052d9ea81507506a); B = `blind_reconstruction_A.md` (Sections 1–8: verdict version, md5
107307c0c015efc8c5e070b59448898d; Section 9: current version, see above).

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1 | B 9.2 (Theorem A); for positive measures C Theorem 1 and B C1 |
| Corollary 1.1 (a) | audit 2, `complex_case.diff`, last paragraph (Mattila, Theorem 6.9) |
| Corollary 1.1 (b) | B 9.2, "In particular"; the examples: C Corollary (a) |
| Theorem 2 (localized Radó theorem) | B 9.1 (Theorem R) |
| Theorem 3, Corollary 1.2 | C Theorem 2 and Corollary (b); B C2 |
| Theorem 4 and the text after it | C Theorem 2'; B C3; H 2.5 |
| Theorem 5 and the example after it | C Corollary 2; B C4 |
| Theorem 6 and the text after it | C Theorem 3 and Section 8; B C5 and Section 7; H Section 5; audit 2, m4 and m8 |
| Section 1.5 (method, history, novelty) | H F1–F4 and Section 5; C Section 8; B Section 7 and 1.4; audit 1, M8 and M9 |
| Lemma 2.1, (2.6)–(2.8) | B (7) and 3.2; C (7.3) |
| Lemma 3.1 (entropy inequality), Remark 3.2 | B Lemma 1 and Section 9, item 4; C Lemma 1, Claims A–C; H R2; audit 1, M10; audit 2, m6 |
| Corollary 3.3 | C Lemma 1, (3.3); H R3 |
| Lemmas 4.1, 4.2, (4.4), (4.5) | B Lemma 2 and 1.3 |
| Proposition 5.1 (positive measures), Remark 5.2 | B 1.3; H F5; Remark 5.2 contains the first part of Section 10.2 of draft 1 |
| Section 6 | see the table above |
| Theorem A (Tolsa) | Tolsa, GAFA 2007, Theorem 1.1, read in the author's version |
| Lemma 7.1 | C and B, proofs of Theorem 2 / C2 |
| Lemma 8.1 and the text after the proof of Theorem 4 | B Lemma 3, (8), (9) |
| Section 9 | B Section 5; C proof of Corollary 2 |
| Theorem B (De Giorgi) | Ambrosio–Fusco–Pallara, Theorem 3.59; B 3.2; C Section 6bis |
| Sections 10.1–10.4 | B 3.1–3.3; C Section 6bis |
| Remarks 10.1, 10.2 | H R1; C Section 6bis |
| Section 11.1 | B C6 and Section 9, item 2; H R3, R4 |
| Section 11.3 | C Section 7, "Open", (b); the solutions on the line: audit 2, m10 (`code_audit2/check_line.py`) |

## Deviations from the sources

1. Lemma 3.1 assumes W = a log|z| + b + o(1) at infinity and W harmonic outside a compact set; the proof integrates over the sublevel sets {W < T} instead of discs.
2. Lemma 4.1 is stated for complex measures and also for δ = 0; both are needed in the proof of Theorem 1.
3. The localization for positive measures is the gluing of B. The sweeping, the transversality argument and the Poincaré–Hopf count of C are not used.
4. Theorem 6: the proofs are those of B; the description of the support is quoted from Martínez-Finkelshtein–Rakhmanov, Lemma 5.5. Part (d) keeps the verified hypothesis "compactly supported"; Remark 10.1 shows that it is automatic.
5. Not mentioned: numerics; the recent papers that H and B list as having no overlap.
6. Melnikov–Poltoratski–Volberg, Theorem 5.4: the arXiv version omits the hypothesis that the harmonic measure is absolutely continuous; the paper quotes the published version.

## Bibliography

All 35 entries are cited. New against draft 1: Tolsa's survey of 2006, Borcea–Bøgvad, Baryshnikov–Shapiro, the preprint of December 2026, Khavinson, Gong–Rosay. Their data were checked on 21 December 2026 against the publishers' records or the title pages.
The data of the other entries were checked for draft 1 and by both audits; no error. Not opened by the writers and auditors: Stahl, Gonchar–Rakhmanov,
Léger (journal version), Mattila 1995 (quoted through Tolsa and Jones–Poltoratski), Král, Radó, Volberg, Evans–Gariepy, Khavinson.

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 4df800e18896fa328d0441dc85f63d47). Verdict: **CONFIRMED WITH CORRECTIONS**. Corrections applied: the density θ_μ in Section 1.1 is now defined with the factor 1/(2r), as in the source; the same correction was made on the sheet N054. No theorem or proof was changed.

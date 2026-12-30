Curated by Paata Ivanisvili

**30 December 2026, 05:42 PT: later preprints.** Section "What remains open": dated note that Problems 5 and 8 (S. Shao, arXiv:2612.41854 and arXiv:2612.41857) are answered positively in every dimension n ≥ 3 by unrefereed preprints (sheets N112, N113). Two references added; no theorem and no proof changed. `main.tex` md5 123cba7add22a78601a88569b6000f19 (before: 111f634be3e7ab930eebe5541af8c084), `main.pdf` 21 pages (before: 20).

**29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public.** The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2], [Vaz3], [Vaz4], [Vaz5] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `111f634be3e7ab930eebe5541af8c084`, `main.pdf` md5 `a4502c7e83552669140f848006a8f20d`, 20 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `bba3dfa450e71c317bd8eedab99a6444`, `main.pdf` md5 `97f6f7d8581bc419fe970c4dbfd1cc0d`. Other md5 sums in this file are older.

**28 December 2026, 13:43 PT: a second proof for n = 3, by others.** Section 1.4 (both paragraphs on the problems, and the sentence on what is new); one new reference [RTYZ]: D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, arXiv:2612.37716v1 (submitted on 22 December 2026, 10:52 PT; unrefereed; proof read by two automated readers of this project, no gap found), Theorem 3, prove that Problem 8 has a positive answer in ℝ³. The method is different. Our proof for n = 3 was recorded on the same day at 11:12 PT, before that preprint was public. Nothing is claimed there for n ≥ 4. No theorem, proof or number of a statement changed; not read by the paper auditors. Old and new text: `REVISIONS.md`, last section. `main.tex` md5 bba3dfa450e71c317bd8eedab99a6444, `main.pdf` md5 97f6f7d8581bc419fe970c4dbfd1cc0d (before: e2d8c41275749608eacfc823b76259ee, 3a51ab9611e1444ad29845636ff089d3), 20 pages.

**22 December 2026, 17:16 PT: dimension 13.** Preamble (macros `\settledfive`, `\openfive`); Section 1.6; new reference [N112]. Problem 5 is settled for 5 ≤ n ≤ 13 and for n ≥ n₀, open for n = 3, 4 and 14 ≤ n < n₀; for n = 13 the paper refers to the sheet N112 (`targets/busemann-petty-5-linear/AUDIT.md`, part A6). No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 e2d8c41275749608eacfc823b76259ee, `main.pdf` md5 3a51ab9611e1444ad29845636ff089d3, 20 pages (other md5 sums in this file are older).

**22 December 2026, 16:51 PT: credits to earlier texts, and the present dimensions.** Abstract (one sentence); Section 1.4 (both paragraphs on the problems); Section 1.6. The answers for all sufficiently large n and the results on bodies with symmetries, which this paper quotes from its companion papers, had been stated before in unrefereed texts of A. Vázquez (14 December 2026; not checked by this project). Problem 8 is settled for 3 ≤ n ≤ 6 and open for 7 ≤ n < n₀; Problem 5 is settled for 5 ≤ n ≤ 12 and open for n = 3, 4 and 13 ≤ n < n₀ (macros in the preamble). New references [Iv4], [Iv5], [Vaz1]–[Vaz5]; [N113] is no longer cited. The theorems of this paper (n = 3, n = 4 and the inequality near the ellipsoids) are not touched. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 ed1a2eae34c22715477cf2d6f09486ef, `main.pdf` md5 97e34b06a0ccbf19dd94fc4f2624dc26, 20 pages (other md5 sums in this file belong to earlier versions).

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Sections 1.4 and 1.6 (Problem 8 is settled for n = 5 and open for 6 ≤ n < n₀, also in the list "Open" of this file); reference [N113]. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 249c3cb604490790ecef0b73d5bd3153, `main.pdf` md5 945acffa89bc8055d82b84b30dc569a5, 20 pages (other md5 sums in this file are older).

# STATUS: paper/busemann-petty-8

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *The eighth Busemann–Petty problem in dimensions three and four*. Problems N113 (Problem 8) and N112 (Problem 5, near the ellipsoids). Version 1, 20 pages, 29 references, 22 December 2026, 13:43 PT.
- **Scope of the paper audits.** Both audits read draft 1 (n = 3 and the local theorem; `main.tex` a96e3dd03765a8202146db65e6e583cf). Section 4 (n = 4), Section 5.6 and the sentences on n ≥ n₀ were added after them. Section 4 was read line by line by the merger, who is also auditor 2: every step was derived again, no error was found, and all 91 inequalities of Proposition 4.4 were tested on fine grids with an own program written from the text (evidence; the proof is `code/dimension_four.py`, which was run again with the same output). Section 5.6 has two readers.
- Paper audits: `AUDIT_paper_1.md` be947333246801cd2d579482da1dffec (0 fatal, 1 major, 3 minor), `AUDIT_paper_2.md` 92c8ed77a7e53017e2309b1db2d68f81 (0 fatal, 1 major, 6 minor). The major point is the same: one sentence of the abstract.
- Changes against draft 1: `REVISIONS.md` 29d70146307fc18c59cd88036f0b04bf.
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.
- Open: Problem 8 for 7 ≤ n < n₀, Problem 5 for n = 3, 4 and 14 ≤ n < n₀, both except near the ellipsoids and for bodies with symmetries; the number n₀ of the companion paper is not computed. The paper says so in Section 1.6.

| File | md5 |
|---|---|
| `main.tex` | 2f287a7e6b0b5581afcb470ac0aa6b8f |
| `main.pdf` | e0a4a4d12c3c3f67bd4f78453e0ecbf3 (changes with every build) |
| `code/check_table.py`, `.txt` | c74cfb8149a9762e5f41008a7fe2cf29, 484291b2c660c8989b5512197106993f |
| `code/borderline.py`, `.txt` | 6756c78ed1a10ce02b8a51f77011f461, 11f48e48f98a039dcf63d00faccabc68 |
| `code/dimension_four.py`, `.json`, `.txt` | c51d206443664496eb571443ddce4ba7, 53d1fdccb0202700e3e865adc05d603a, 8eeb959b7d9ecabfa4b6241cda2eb38b |

## Deviations from the audits

1. *Abstract (audit 1, F1; audit 2, M1).* The text of audit 1 is used, but "For a body with this property" is replaced by "If the condition on the curvature holds, then": in the abstract "this property" could be read as "a large group of symmetries".
2. Audit 1, F4 and audit 2, m5 are the same point; one text is used.
3. The optional proposition of audit 2 is included by order of the coordinator.
4. The sentence of draft 1 "We did not succeed in proving it for n ≥ 4 …" (Section 1.6) is replaced by a neutral one.

## Statements, sources and checks

"Audit" is the hostile audit, "blind" the blind reconstruction (level 1). R is the blind report of part A, R2 the one of part A2.

| paper | source of the proof | audit | blind |
|---|---|---|---|
| Theorem 1 for n = 3 (Problem 8 in ℝ³) | Theorem 2 and Section 2 | VALID | VALID |
| Theorem 2 for n = 3 (inequality in isotropic position) | R, Section 3, with the rounder constants of the sheet N113 | VALID (longer proof of `constructor_A.md`) | VALID (this proof) |
| Theorem 3 (local theorem, c > (3/(n+1))², and no c < (3/(n+1))²) | `constructor_A2.md`, Section 6, shortened, see "Deviations", 2 | VALID | VALID (other proof) |
| Corollaries 4 and 5 | `constructor_A2.md`, Section 8; R2, Section 9 | VALID | VALID |
| Proposition 5.9 (c = (3/(n+1))² is excluded) | own example, see "Deviations", 3 | exact computation for 3 ≤ n ≤ 40 | exact computation for all n |
| Proposition 2.1, first statement; Remark 2.2 | `constructor_A.md`, Proposition 1; credit as demanded in fix 1 of audit A | VALID | VALID |
| Proposition 2.1, second statement (C₁ < C₂) | R, Section 6 (n = 3); the same four lines for all n | not a statement there | proved there |
| Lemma 2.3, Proposition 2.4 | R; [ANRY21] | VALID | VALID |
| Lemma 2.6 | R, Section 3 (n = 3); `constructor_A2.md` and R2 for (c); here for all n | VALID for n = 3 | VALID for n = 3 |
| Lemmas 3.1–3.5 | R, Section 3 | see Theorem 2 | VALID |
| Remark 3.6 (approximate solutions) | R, Section 6 | no verdict; both paper audits: correct | proved there |
| Remark 3.7 (long cylinders) | R, remarks in Section 6; computed again here | another example (a flat box) | proved there |
| Lemma 5.1 | R2, Lemma 1; `constructor_A2.md`, (4.2), (4.3) | VALID | VALID |
| Lemma 5.3 | `constructor_A2.md`, Lemma 2 | VALID | proved in another way (R2, Lemma 2) |
| Lemma 5.4 | `constructor_A2.md`, Lemma 3 (here with the tangent line in place of the arc) | VALID | another estimate with the same purpose (R2, Lemma 4) |
| Lemma 5.5 | `constructor_A2.md`, Section 6, Step 4 for (a), Step 2 for (b) | VALID | proved in another form (R2, Lemmas 3 and 4) |
| Lemma 5.6 | R2, Lemma 6 (isotropic position) | another position (`constructor_A2.md`, Lemma 4) | proved there |
| Lemma 5.7 | `constructor_A2.md`, Section 6, Step 1 | VALID | R2, Lemma 5 |
| **Theorems 1 and 2 for n = 4** | `targets/busemann-petty-8-small-n/constructor_A.md`, audited as f05faaf7c57d12653b9513a79c62e834 | VALID, with an own verifier (`audit_hostile_A.md`; five fixes of credit and wording, all met) | VALID, level 1, another proof with own certificates |
| Lemma 4.1(a), (b) | there, Lemma 2(b), (c), (e) | VALID | proved there |
| Lemma 4.1(c) | there, Lemma 2(d); here by Berwald's inequality | VALID (direct proof) | not used there |
| Lemmas 4.2, 4.3 | there, Lemmas 3–5 | VALID | proved there in similar form |
| Proposition 4.4 | there, Proposition 6, the same certificates; `code/dimension_four.py` is a new program | VALID | another computation |
| **Proposition 5.10** (criterion near the ball) | paper audit 2, Section 5 | second reader: the writer of draft 1 | — |
| Section 1.6, n ≥ n₀ | quoted from the companion paper `paper/busemann-petty-high-dimensions`; `targets/volume-product-global/AUDIT.md` | recorded there | recorded there |

Lemma 2.6 for all n, Lemma 5.6, Proposition 5.9 for all n and Remarks 2.5, 3.6, 5.8 had fewer than two checks in draft 1. Both paper audits derived them again and found them correct; γ_n in Proposition 5.9 was confirmed by two more programs (exact for 3 ≤ n ≤ 90; quadrature with 70 digits for seven values of n up to 100).

## Corrections from the checks that are included
- Audit A: (1) Proposition 2.1 is credited as the affine isoperimetric inequality (Remark 2.2, Section 1.2); (2) isotropic position and the missing harmonics of degree 2 of ρ^{n+2} are credited to [ANRY21]; (3) concerns a table that the paper does not use; (4) the criticized numerical remarks are not in the paper.
- Audit A2: (F1) "for every c > …, for no c < …", and the case of equality separately; (F2) the criticized numerical remarks are not in the paper; (F3) Corollary 5(b) contains the equality case, and 𝓡1 = 1, K' = κ_{n−1}^{−1}IK; (F4) credits: the implicit L² estimate in [ANRY21], the preprints [Mel26] and [Spe26], the curvature image [Lut86], [Iva20], and [FNRZ11, Section 2] for the linearization, the bound 3/(n+1) and the position without harmonics of degree 2.

## Deviations from the reports
1. *Dimension three.* The proof of R, Section 3. The constants are 7/20 and 10 and the interval is [1/2, 37/20], as on the sheet N113. Lemma 2.6 is stated for all n.
2. *Local theorem.* The compactness proof of `constructor_A2.md`, Section 6, with the isotropic position of R2 (Lemma 6), which is already used in Section 3, in place of the minimization over SL(n). The pointwise Lemma 5.4 is proved on the line u + tν instead of the great circle. The two cases f ≠ 0 and f = 0 are treated together with the number d₀ in Section 5.4. The proof was chosen instead of the one in R2 because it is shorter and does not need the maximal theorem. The definition of ε-round needs ε ≤ 1/10, so some statements hold "for large j".
3. *Borderline case.* The example is log ρ = t x⁴ + βt² x⁶ in place of zonal harmonics.
4. *Corollary 4* is stated with both constants C₁ ≤ C₂ for Problems 5 and 8 together.

## Adding another dimension

Sections 2 and 4.1–4.3 hold for all n ≥ 3. If the same method gives another dimension, only Section 4.4 has to be repeated. Then change: title, abstract (two places), Theorems 1 and 2 and the sentences around them, Section 1.5 ("Dimension four"), the first sentences of Section 1.6.

## Literature
- Opened and compared for this paper: [BP56] (scan; both problems are quoted from pp. 91 and 92), [ANRY21], [FNRZ11], [MSY25], [Spe26], [Iva20], [Fei26], [OMN26], [ARSY25], and the companion papers [Iv1] = `paper/busemann-petty-5`, [Iv2] = `paper/busemann-petty-revolution`.
- **[ARSY25] is the paper that `AUDIT.md`, Section 5, lists under "to be read before a publication"** (Acta Math. Sci. Ser. B 45 (2025), 280–290). A copy is on the web page of one of its authors. It was read at 11:19 PT: it treats floating bodies, surfaces of centers and, in its Section 4, an infinitesimal version of Problem 5 with sections near the boundary. It does not treat Problem 8 or central sections. No conflict with Theorem 1.
- Quoted from the audits, the sheets or the companion papers and not opened here: [ANRY23], [BMS19], [Bör10], [Bus49], [Day47], [FMZ23], [Fra99], [Hen80], [Kol05], [Lut86], [Mel26], [Pet55], [Pet85], [Sch14] (section numbers from the companion papers).
- Opened by the two paper auditors in addition: [BMS19] (Theorem 6.2), [FMZ23] (Theorem 1), [Mel26] (abstract). Berwald's inequality is [Ber47, Satz 7] according to Alonso-Gutiérrez, Bernués and González Merino, arXiv:1908.01154; Berwald's paper itself was not opened.

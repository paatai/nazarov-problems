Curated by Paata Ivanisvili

# STATUS — paper/semi-one-sided-sharp

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**29 December 2026, 23:38 PT: note on two half-lines.** In the open question on conditions on two half-lines: with exp(exp(Cab)) the answer is yes (new paper `paper/one-sided-uncertainty-distribution`, final since 30 December 2026). One reference added; no theorem and no proof changed. `main.tex` md5 4f2d2d9c0922016c3a1549749d9813ab (before: 49a5bf9f5f5d913eb96088ebe04b8cbf).

"The logarithm in Nazarov's semi-one-sided uniqueness theorem is superfluous". Version 1.0, final text of 29 December 2026, 18:55 PT. Problem N134; target `targets/semi-one-sided-7`; source: F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, end of § 2.3 (Theorem 2.4 and the remark after it).

| | |
|---|---|
| Pages | 23 (as the audited draft), 31 references (draft: 27), `amsart` |
| `main.tex` | md5 `4f2d2d9c0922016c3a1549749d9813ab` (audited draft: `1c8a8db3cb182b5216c5d73ffab73f48`) |
| `main.pdf` | md5 `ea2c3314ad23776ae7706168a4f7c21f` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `6f111ac51459c48210841df3d8513da8`: ACCEPT WITH FIXES (0 fatal, 0 major, 6 minor, 6 cosmetic) |
| Audit 2 | `AUDIT_paper_2.md`, md5 `d298db407cb7e0c14eabb5c30b1ae1d7`: ACCEPT WITH FIXES (0 fatal, 2 major, 6 minor, 3 cosmetic); programs in `code_audit2/` (in the report: `n134_code_audit2/`) |
| Changes | `code_audit2/merged_fixes.diff` (audited draft against the final text) |

Both auditors derived every step of all proofs again, independently of each other, also the main proof of Theorem A, which no hostile auditor had read before. No theorem, no proof and no constant was wrong. The two major issues of audit 2 concern claims: a known inequality for sums of few characters was missing, and a consequence of Proposition 5.2 was advertised that is trivial.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes. No number of a theorem, lemma, equation or section changed (all 106 labels compared).

## Fixes of the two paper audits

| Place | Audit 1 | Audit 2 | What was done |
|---|---|---|---|
| Abstract | optional 3 | c3 | what the bound for the prediction contains; "functions … that vanish on a large set" |
| 1.1 | 12 | – | z = e^{ix} on the circle |
| 1.2, after Corollary D | 1 | M2, m2 | "error" is the square root of the mean square error; the trivial bound (∫w)^{1/2} is named; the claim on the times of the missing observations is removed |
| 1.3, two-sided results | – | c2 | [Na2] is for L^q, 0 ≤ q ≤ 2 |
| 1.3, half-lines | – | m6 | "no analogue of Theorem 2.4 is known" (see below) |
| 1.3, circle | – | M1 | inequality of Dobrowolski–Smyth and Akhtari–Vaaler (and Mahler); why log⁺ is needed in Theorem A |
| 1.3, circle | 2 | m1 | the theorem with e^{−δ√q} is by H. S. Shapiro; text of audit 1, "see the introduction of [Sh]" |
| 1.3, sparse frequencies | optional 2 | optional 3 | Kozma and Olevskii report that Nazarov considered their problem |
| 1.3, prediction theory | 4 | M2 | credit to Pourahmadi (1994); Bondon 2005; precise form of "we have not found" |
| 1.4; 7 | 3 | m3 | n ≥ 1 in the inequality with C^nρ^ϑ |
| 2.3 | 8 | m5 | the segment y_0 ≤ y ≤ Y |
| 3.3 | optional 5 | – | "It has to be large" in place of "The only condition on it is that it is large" |
| 4.3 | – | c1 | "in absolute value" |
| Lemma 4.2, Step 3 | 7 | – | the two lower corners |
| Remark 4.3 | – | m4 | only bounds of the form C(1 + ∫log⁺\|f\|) are excluded |
| 5.2, before Proposition 5.1 | 11 | – | meaning of the hat for δv |
| 5.2, proof of Corollary D | 10 | – | why the convex set is not empty |
| 5.2, before Proposition 5.2 | 1 | m2 | definition of the error; σ and σ_K; text of audit 1 |
| 5.2, after Proposition 5.2 | – | M2 | what is new in the bound |
| 7, sets of measure one half | 9 | – | "a block of n positions next to N" |
| References | 2 | M1, M2, m1 | new: [AV], [Bo2], [DS], [Shp]; [Bo] is now printed as [Bo1] |
| Sheet N134 | 5, 6 | S1, S2 | size of the constant for both proofs; explicit constants in the outline, with 8C'c_2 ≤ 1 used where it is needed; credit to Dobrowolski–Smyth and Akhtari–Vaaler; paper final (two places) |

**Where the final text differs from the text proposed in a report.**
- *Audit 2, m6.* The proposed words "no uniqueness theorem with a condition on the rate of decrease is known" are too strong: special cases are in [OSM] and in items (iii), (iv) of the sheet N130. The paper says "no analogue of Theorem 2.4 is known".
- *Audit 2, M1.* The factor is printed as 2^{N−1}, as in Theorem 1 of [DS] (2^{k−2} for k = N+1 ≥ 2 terms), not as 2^N. The last sentence but one of the proposed text repeated the end of the paragraph before; it is replaced by "We did not find an inequality like Theorem A for functions with infinitely many positive frequencies, apart from the results named above".
- *Audit 2, M2, and audit 1, no. 4.* [Bo] gives the difference between a term and its prediction, Pourahmadi its mean square; both reports are combined. Of [Bo2] only the abstract could be read, also at the merge; the paper says so.
- *Audit 2, c2.* "in L^q(𝕋)" in place of "in the norm of L^q(𝕋)", because q < 1 is allowed.
- *Audit 1, optional 5.* The remark is right: the number 256 in Lemma 4.2 also bounds q from above (log(896q²) + log 3 + 2 < 153.6). Instead of this condition the paper only drops the word "only".
- *Sheet, S1.* The coefficient c_n is explained.

**Not applied (all optional).** Audit 1: 1 (wording of the printed Russian original, "most likely even the logarithmic factor is superfluous"; only auditor 1 has seen it) and 4 (sizes of the constant after Theorem C; Section 7 has the smaller one). Audit 2: 1, 2, 4, 5, 6 (each in one report only) and 7 (address of the repository; it would contain the name of a company).

**Checks at the merge** (by paper auditor 2). The patch `merged_fixes.diff` turns the audited draft into the final text; nothing else was changed. All changed places were read in the compiled PDF with the text around them (pages 1–12, 15, 22, 23; sheet, pages 1, 3–6, 21–23). Opened again for the new citations: Dobrowolski–Smyth (arXiv version 2, Theorem 1), Akhtari–Vaaler (arXiv version 1, Theorem 1.1, Corollary 1.1), Kozma–Olevskii (end of § 4). Not opened: H. S. Shapiro 1966 (the credit is from the introduction of [Sh] and from Bourhim, El-Fallah, Kellay, Indiana Univ. Math. J. 53 (2004), p. 348). The new sentences in Sections 1.2, 1.3 and 5.2 were written or combined at the merge; they had no second reader. All programs of `code_audit2/` were run again (`outputs.txt`).

---

## Record of the draft (29 December 2026, 17:50 PT; `main.tex` md5 `1c8a8db3cb182b5216c5d73ffab73f48`)

### Sources (folder `targets/semi-one-sided-7/`)

| File | md5 |
|---|---|
| `constructor_A.md` | `9caeda4cb7d8e2bb286d7161f1771861` |
| `audit_hostile_A.md` (all claims VALID; I1–I5) | `eee2c9af959d8a6fba2ae6c218d6a873` (final version, 17:45 PT) |
| `blind_reconstruction_A.md` (all claims proved, level 1) | `ea4101009672fa100f249eae2d82c730` |
| `blind_statements_A.md` | `02574dcd19a35e633eb6e520b88ef1a9` |

### Contents, and who had checked what before the paper audits

Section 1: question, Theorem A, Corollary B, Theorem C, Corollaries C.1, D, E, literature, older papers of the project. Sections 2–4: main proof of Theorem A. Section 5: Corollaries B, D (with linear prediction), E. Section 6: Theorem C, Corollary C.1. Section 7: open questions. Appendix A: second proof of Theorem A.

| Statement | Source | Read by |
|---|---|---|
| Theorem A, main proof (Prop. 4.1, Lemma 4.2) | blind reconstruction, Section 1; constants slightly changed | its author, the integrator |
| Theorem A, second proof (Appendix A) | constructor, Sections 4–8 | hostile auditor, integrator |
| Corollary B, Lemma 6.1 | both sources | hostile auditor, blind reader, integrator |
| Theorem C with C > 32C_A² (Lemma 6.2, Prop. 6.3) | blind reconstruction, Section 3 | its author, the integrator (the hostile auditor: another proof, with 128C_A²) |
| Corollary C.1 | constructor, Section 11, there without proof | integrator |
| Corollary D | blind reconstruction, Section 4 | its author, the integrator (the hostile auditor: another proof) |
| Prop. 5.1, Prop. 5.2, Remarks 4.3, 4.4, 4.5, 5.3 | added by the integrator | integrator |
| Corollary E in the general form | constructor, Section 9, with fix I1 of the hostile audit | hostile auditor, integrator |

Since the two paper audits every statement of the table has at least two independent readers besides its author.

### Literature opened for the draft

*Full text or the quoted passage:* Nazarov's paper in the author's file (archived copy, md5 347f6f8b717c4c5e0c658726c2e49bb3): Theorems 1.4, 2.2, 2.4, Corollary 2.3, Lemma 2.5, §§ 2.1–2.5; Kulikov–Nazarov–Sodin; Jaming; Malman (Theorem A); Demange § 1.6; Aleksandrov (introduction); Douglas–Shapiro–Shields (Theorem 2.5.1); Kozma–Olevskii (end of § 4); Olevskii–Ulanovskii (introduction, Section 6); Bondon 2002 (Theorem 3.1); Pourahmadi–Inoue–Kasahara (Section 1); Beauzamy 1992 (Lemma 3.2) and 1995; Volberg–Jöricke (Theorem 1); Shamoyan (first two pages). *Only data, abstracts or reviews:* Amrein–Berthier, Benedicks, Morgan, Nazarov 2000, Volberg 1982, Beauzamy–Enflo, Jöricke, Garnett. What the two auditors opened is in their reports.

### Not in the paper

The better exponent in Theorem C (every C > 8C_A²; remark in the blind reconstruction, 3.3); the numerical tests (no proof uses them).

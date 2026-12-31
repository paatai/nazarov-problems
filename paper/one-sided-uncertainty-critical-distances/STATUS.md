Curated by Paata Ivanisvili

# STATUS: `paper/one-sided-uncertainty-critical-distances/` (problem N130, fifth paper)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.0, 30 December 2026, 12:29 PT. "A one-sided uncertainty principle for decay in distribution, III: critical distances at many scales". 23 pages, 10 references. Targets: `targets/one-sided-distribution-5/` and `targets/one-sided-distribution-3/`. This is the one paper for all five texts of the first target, without Corollary G. It replaces the unpublished draft 0.9.

| File | md5 |
|---|---|
| `main.tex` | 9ebc6e5ab2a8eacb1e9fea889a7c9bc4 (with the dated note of 30 December 2026, 15:33 PT, new text 16:13 PT; before: ffce5178643146165f9a26e3972b42e4; version 1.0 before it: 8fdbb9a4186fd1c9c815a611ea9b9da1) |
| `main.pdf` (contains a time stamp) | f69b454e79d04adbb2fa7e3d978f9679 (new text of the note; before: bde22dfe4db6834e35d4af05cf4ec355; version 1.0 without the note: 1685deaebc6cb4c13dc2b078521d8d89) |
| `AUDIT_paper_1.md` | 59f1d4d4b4c7fed26838949cc9900e4b: 0 fatal, 0 major, 1 minor, 6 cosmetic |
| `AUDIT_paper_2.md` | fe7a38eb4f7762b4b77347b98a424525: 0 fatal, 0 major, 2 minor, 6 cosmetic |
| audited version 0.96 | 60f1a98e70b57309708b5712b4015df0 |

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, four runs; no undefined references, no overfull or underfull boxes.

**30 December 2026, 15:33 PT: dated note.** At the end of the open questions in Section 9 a note says that the three questions are still open and that critical distances at all scales are harmless in two regular cases: clusters near a lattice (Corollary U of the sheet N130) and small separated clusters at arbitrary places (Theorem W there; `targets/one-sided-distribution-5/AUDIT.md`, Section 10). A pointer to the note stands in Section 1.5. The note says that these two statements are not proved in the paper. No theorem, no proof and no number was changed; version number and status stay; 23 pages as before. The new sentences were not read by the auditors of this paper. Exact text: `REVISIONS.md`.

**16:13 PT: new text of the dated note.** The sheet has stronger statements now (Corollary Z1, model sets, Theorem Y; `targets/one-sided-distribution-5/AUDIT.md`, Section 11): near a lattice (Q1) is true up to a power of log M and (Q3) has the answer yes, for clusters of any structure. The note says this, and it says what remains open of (Q3). The new theorems were found after both paper audits, so they are not in this paper; they would need a paper of their own. No theorem, no proof and no number was changed; version number and status stay; 23 pages. The note was not read by the auditors of this paper.

## Fixes (exact texts in `REVISIONS.md`)

| No. | Audit | Class | Place and reason |
|---|---|---|---|
| 1 | 1-1 and 2-1 | minor | Section 1.7, second and third sentence: (Q1) is asked for all exceptional sets, the quoted theorems are for measures that tend to infinity; the general case for a condition on the whole line is Lemma 6.5 (both reports) |
| 2 | 2-2 | minor | Section 1.6, third paragraph: x and xi were exchanged: the next sentences explain the bound (4.1) for xi near -r and all x |
| 3 | 1-2 | cosmetic | Section 1.1, before (1.1): (1.1) is Theorem 2.2 of [5]; Corollary 2.3 is its form for majorants |
| 4 | 1-3 | cosmetic | Section 1.7: Morgan treats decay for x -> +-infinity, not on half-lines; one condition in [6] is in distribution |
| 5 | 1-5 and 2-7 | cosmetic | Section 1.3, after Corollary 1.3: English |
| 6 | 1-6 and 2-8 | cosmetic | reference [3]: the article is accepted under a longer title; text of audit 2 (the entry of part I) |
| 7 | 1-7 | cosmetic | preamble: macro that is not used |
| 8 | 2-3 | cosmetic | Section 1.5: "(ii)" was ambiguous after Theorem 1.4 |
| 9 | 2-4 (and 1, optional O1) | cosmetic | Remark 9.1: factor 1/n; without it the sum over n of the squared norms diverges |
| 10 | 2-5 | cosmetic | Section 1.6, fourth paragraph: credit: the main tool of [9] is Theorem A |
| 11 | 2-6 | cosmetic | proof of Proposition 5.2, end of Step 5: wording: what is needed about the factor l^2 |
| 12 | 2-7 | cosmetic | Section 1.5: English |
| 13 | 2-7 | cosmetic | Section 1.6, first paragraph: English |
| 14 | 2-7 | cosmetic | Section 1.6, end of the first paragraph: English |
| 15 | 1, optional O3 | optional | Section 1.6, third paragraph: near 0 the function need not be small outside of Sigma (Step 2 of Proposition 4.1: only for xi < -1.2r) |
| 16 | 1, optional O2 | optional | Section 1.1: the question of the source in its own words, as in part II |
| 17 | 2, optional 1 | optional | Section 1.2, last paragraph: a word on the trivial range |
| 18 | 2, optional 2 | optional | Section 1.1, before (Q1): (Q1) is slightly stronger here than in [8] |
| 19 | 2, optional 4 | optional | Theorem 1.2 (i): J is the number of elements of the union |

Numbers 17 to 19 are optional items of audit 2; the merger (auditor 1) checked them. Numbers 15 and 16 are optional items of audit 1; the report of audit 2 does not speak about them. They change no mathematical statement: 15 makes a sentence of the outline precise, 16 is the quotation that part II has, too.

**Not applied.** Audit 1, item 4 (Section 1.6, the kernel "vanishes for |y| >= C_0 M/(8r)"): the printed sentence is right. The proof has the smaller constant C_5 <= C_0, so the kernel vanishes there, too. Audit 2, optional item 3 (two meanings of the letters κ and λ): only one reading asks for it, and each letter is defined where it is used.

## Results, sources, checks

| Paper | Source | Checks of the source | Both paper audits |
|---|---|---|---|
| Theorem 1.1 (removal of far parts, additive loss) | Theorem P of `constructor_5_v2.md`; the proof is the second proof in `blind_reconstruction_5.md` with the lemmas of `blind_reconstruction_3.md` | hostile VALID, blind PROVED | VALID, every step derived |
| Theorem 1.2 (uniqueness) | Theorem Q of `constructor_5_v2.md` | hostile VALID, blind PROVED with Step T as a black box | VALID |
| Corollary 1.3 | R+ in `audit_hostile_5.md`, Section 4; for s = 0 Corollary R | Corollary R: both checks; R+: auditor and integrator | VALID |
| Theorem 1.4, Corollary 1.5 (long intervals) | Theorems H, I of `constructor_2_v2.md`; the proof is that of `blind_reconstruction_2.md` | both checks | VALID |
| Theorem 6.1 (removal of a group of scales, "Step T") | Step T of `constructor_5_v2.md`, Sections 4 to 6 of `../one-sided-distribution-3/constructor_A.md`; Lemma 6.5 from the blind proof of that target | hostile audits only | VALID; auditor 1 derived it from the paper alone, auditor 2 derived it and compared it with the sources |
| Proposition 7.1 (last step) | Section 7 of `../one-sided-distribution-3/constructor_A.md` | hostile audit; another proof in the blind report of that target | VALID |

*(Note of 30 December 2026, 12:50 PT, after version 1.0; `main.tex` and `main.pdf` are unchanged.)* Theorem 6.1 has now an independent second proof with J^(2/3) in place of J^(1/3) in the loss L (`targets/one-sided-distribution-5/checks/n130_stepT_blind_reconstruction.md`; Section 9.3 of `AUDIT.md` there). In its finer form T'' it is enough for Theorem 1.2 if J <= C(n+1)^2, and for Corollary 1.3 if s <= theta/4. Theorem 6.1 as printed, with J^(1/3), rests on one proof, which passed hostile audits and both paper audits. It is needed for Theorem 1.2 with larger J and for Corollary 1.3 with s > theta/4.

**What the paper has beyond the audited sources** (first read by the paper auditors; both found it correct):
1. no condition on the tails of f and its transform (Propositions 4.1, 5.2);
2. the window ends at C_0 M (sources: M^3), and r_0 >= C_0 M;
3. the constants of Section 5: gain e^(-40N) against the loss e^(28N);
4. Theorem 6.1 with Y >= M (sources: m^3);
5. log^4 in Theorem 1.2 (sources: log^5); Proposition 7.1 needs only weak convergence;
6. the bookkeeping of the groups in Section 7.2;
7. Remarks 7.2, 9.1 and 9.3 are explanations or sketches.

**Quoted from companion papers:** Corollary B and Theorems A, C of `paper/semi-one-sided-sharp`; Theorem 1.2 of `paper/one-sided-uncertainty-square-root`; `paper/distributional-uncertainty-tail`, `paper/one-sided-morgan-distribution`. All of them are final.

**Not claimed:** questions (Q1), (Q2), (Q3) for all exceptional sets. No statement on explicit constants.

**Not opened by the paper auditors:** Nazarov's article of 1993 (the archive did not answer). The quotations agree with those in the companion papers; the question and Corollary 2.3 were confirmed from the article by auditor 2 of part I on 29 December 2026.

`code_audit1/`, `code_audit2/`: small programs of the two auditors with their outputs (tests of constants and of Remark 9.1). No proof uses them. The merger is auditor 1.

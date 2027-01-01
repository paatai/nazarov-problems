Curated by Paata Ivanisvili

**31 December 2026, 21:15 PT: the label of N058; nothing in the paper changed.** N058 was labelled “solved in the sense of the source” from 29 to 31 December 2026; since 31 December, 05:33 PT, it is partial again (`targets/riesz-implications-2/AUDIT.md`, last note): for non-integer s > 15 with d−s > 15, d ≥ 63, the proof goes through a quantity that is comparable to the Wolff energy. The paper itself says this in its introduction.

**30 December 2026, 21:37 PT: a dated note on the range; the paper stays FINAL.** Dated note in Section "What stays open": the orders between 14 and 15 are settled in every dimension (computer-assisted), and so are all d ≤ 62 (integers: d ≤ 64); the sheet N041 has the present list of pairs. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Added text: see `main.tex`, "Note added on 30 December 2026". `main.tex` md5 `fd5349fb94190d54d296e6fe1f8c2f96` (before: `588301cfb84c65203d5ecd6f1ca54108`), `main.pdf` md5 `650c7d0bb9c6274756c967df8cb06c53` (changes with every build), 23 pages. Source: `targets/riesz-null-forms-integer/AUDIT.md`, Part 3 and Part 4.

# STATUS: paper/square-function-sio-averages

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** From a square function to singular integrals: averages with cancellation in place of energies. Version 2.2, 30 December 2026, 00:11 PT, 23 pages, 19 references, `amsart`.
- **Problem:** N058 (question of Jaye, Nazarov and Tolsa, 2018, arXiv:1612.04754, p. 6): a proof of (iii) => (ii) or (ii) => (i) that does not go through the energies (iv). Here for all pairs 0 < s < d, by compactness.
- **Target:** `targets/riesz-implications-2/` (`AUDIT.md` there: two hostile audits VALID WITH FIXES, all fixes built in; two blind reconstructions PROVED, each with a proof of its own; the frame of no. 1 is used here).
- **main.tex:** md5 588301cfb84c65203d5ecd6f1ca54108 (the audited version 2.1: md5 1c992c659ecf0761087f0bf0b2aa7ec9). No proof uses a computation.
- **Paper audits:** `AUDIT_paper_1.md` (md5 7844f6c8c836a764b34cbf9e7d0d3ad8; 2 minor, 5 cosmetic issues) and `AUDIT_paper_2.md` (md5 d5fcbf55306d02a09156482fbc2d6fbf; 4 minor, 5 cosmetic issues). No fatal and no major issue. Both readers worked independently, read all proofs line by line and derived the key steps again. Programs of audit 1 with outputs: `code_audit1/` (checks of the algebra in Section 7 only). The programs of audit 2 were not stored.
- **Build:** `pdflatex`, four runs, no undefined reference, no overfull box. The numbers of all sections, statements and equations are those of version 2.1; reference numbers from [8] on went down by one, because one entry was deleted.

## Fixes of the paper audits (version 2.1 to version 2.2)
A1 = audit 1, A2 = audit 2; the number is the number of the issue. All changes as a diff: `code_audit1/merged_fixes.diff`.
| Fix | Place (page of version 2.2) | Change |
|---|---|---|
| A1.1, A2.3 (minor) | Section 1.1 (p. 1); Section 1.3 (p. 3) | [JNT18] assumes d >= 2. This is said now; one sentence says why the case d = 1 follows (the line in the plane) |
| A2.2 (minor) | Section 1.1 (p. 2) | (ii) contains no uniform bound; the closed graph theorem gives bounds that are uniform in the random signs |
| A2.1 (minor, credit) | end of Section 1.2 (p. 3) | novelty of Theorem 1.1 for integers s restricted: for s > 1, the pairs covered by [SFR] and large N, inequality (1.5) with the additional term Lambda^2 nu(R^d) follows from [SFR, Lemma 7.2 and the proof of Theorem 1.5] |
| A2.4 (minor) | end of Section 8 (p. 19) | why the sums over the scales may be taken out of the integral |
| A1.2 (minor) | proof of Corollary 1.3 (p. 21) | why the bound is linear in the norm of the square function (scaling) |
| A1.7 | Lemma 6.4, Step 2 (p. 13) | lower semicontinuity first on smaller balls |
| A2.9 | proof of Lemma 6.3 (p. 13) | the factors zeta in lambda_j cost again O(alpha_j^2) |
| A1.6, A2.8 | first sentence of Section 10 (p. 21) | which earlier parts Section 10 uses (text of A1) |
| A1.4, A2.5 | Section 1.5 (p. 4) | "cylinder blow-up argument", the words of the source |
| A1.3, A2.6 | heading of Section 10 | PDF bookmark: Proposition 1.5, not 1.4 |
| A1.5, A2.7 | references, preamble | entry that was never cited deleted (19 references); three unused macros deleted |
| A2, optional 1 | end of Section 1.2 (p. 3) | Theorem 1.2 for non-integer s follows from known results together with (1.10) |
| A2, optional 2 | Remark 9.2 (p. 21) | what [SFR] assumes on the function phi (needed there, because phi_1 is not monotone; both readers checked it) |

The sentence of A2.4 stands one sentence later than proposed (after the one on the C^{k_4} norms), so that "these functions" in that sentence stays clear.

**Not applied** (optional remarks of one reader; nothing depends on them): A1, optional 1 to 6: the name of the cut-off function in Section 8, the arXiv number of [Tol01], "among the measures with linear growth" for [Tol17], the formula number (2.3) of [JNT18], one half-sentence on two notations for the density, a line for old LaTeX installations.

**Read again in the PDF after the changes:** pages 1, 2, 3, 4, 13, 19, 21, 22, 23.

## Why a new paper and not a new version of an old one
There are two older final papers on N058: `square-function-direct` (0 < s <= 1, 15 pages) and `square-function-riesz-all-odd-kernels` (s > 1, positive pairs, 30 pages with certificates; three readings). Their subject is a direct proof without compactness, and the Riesz transform alone. The new result has another method (weak limits), another main statement (averages with radial cancellation), it covers all pairs (also d = 1) in one proof, and it says nothing about the Riesz transform alone. Of the old papers it needs only five pages (Sections 8 and 9 of the second one), which are repeated here in a slightly different setting. Both old papers stay correct as they are; `targets/riesz-implications-2/INTEGRATION.md` proposes a dated note for each of them.

## Statements, sources, checks
H1, H2 = hostile audits, B1 = blind reconstruction no. 1 of the target; P1, P2 = the two paper audits. P1 and P2 found every statement of the paper valid, with the fixes above; the last column says what had been checked before.
| Paper | Source | Checks before P1 and P2 |
|---|---|---|
| Theorem 1.1 | statement without the term Lambda^2 nu(R^d): B1; with the term: `constructor_A.md`, Theorem 1 | H1, H2 (with the term), B1 |
| Theorem 1.4 (local inequality) | B1, Proposition 5 (there with the weights (1+abs(i))^{-2}) | B1 and the integrator |
| Section 3 | integrator, from B1 (local inequality) and the constructor (bounds at all scales) | one reader; now also P1, P2 |
| Sections 4, 5 | `constructor_A.md`, Sections 4, 5, shortened by H1, Issue 7 | H1, H2; other proofs in B1 |
| Section 6 | `constructor_A.md`, Section 6; new: the factor 2^i in (6.2) and (6.6) | H1, H2; another proof in B1; the factor 2^i now also P1, P2 |
| Theorem 1.2, s > 1; Sections 7, 8 | `constructor_A.md`, Section 2; text from `square-function-riesz-all-odd-kernels`, Sections 8, 9 | H1, H2, B1; the text also by the paper audits there (for positive pairs) |
| Theorem 1.2, s <= 1; Lemma 9.1 | H2, fix F2 | author of H2 (= integrator) and the three members of the status panel |
| Remark 9.2 (the older results for s <= 1 from those for s + 1) | panel, member C, remark 4 | member C and the integrator; no proof in the text, not used |
| Corollary 1.3; Lemma 9.3 | `constructor_A.md`, Corollary 3; `square-function-direct`, Lemma 2.2 | H1, H2, B1; T1 theorem quoted |
| Proposition 1.5, Section 10 | H1, Lemma A | H1 and the integrator |

The seven points that version 2.1 of this file named for the paper auditors (the absorption in Section 3.1; the constants in Sections 3.2 and 6; Section 9.1; the interchange of sums and integrals in Sections 7 and 8; Lemma 6.2; Section 10; the comparison with the literature) were all answered in the reports: correct, up to the fixes above.

## Version history
Version 1 (29 December 2026, 23:17 PT, md5 014ec3720b6d8cf2a2cc67388275aab9): random zooms, Theorem 1.1 with the additional term. Version 2: the local inequality of the blind reconstruction as Theorem 1.4, Theorem 1.1 without the additional term, no probability theory; the rest unchanged.
Version 2.1 (29 December 2026, 23:36 PT, md5 1c992c659ecf0761087f0bf0b2aa7ec9): Section 1.4 (2) sharper (what is different from (iv) for integers s; after the reports of the status panel), Remark 9.2. No theorem or proof changed. This version was audited.
Version 2.2 (30 December 2026, 00:11 PT, md5 588301cfb84c65203d5ecd6f1ca54108): all fixes of the two paper audits. No statement of a theorem changed.

Curated by Paata Ivanisvili

# STATUS: `paper/matrix-two-weight-cauchy` (problem N013)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 1, final**, 29 December 2026, 11:58 PM PT. "A two-weight theorem for the Cauchy transform with matrix measures, and commutators of finite rank". 23 pages, 27 references, `amsart`. Problem N013; target `targets/almost-intertwiners-testing/`; source: Nazarov–Volberg, J. Anal. Math. 87 (2002), Section 7, item 1.

| File | md5 |
|---|---|
| `main.tex` | `6320848067ec2818a5cd0ad667dc7949` (before the note of 31 December 2026: `c026885cb9e6bb07efe64ca0de813d61`; audited draft, version 0.2: `f0b8bfeeb7510e6a809d64aba66c24d4`) |
| `main.pdf` | `fe7a023c4c695237db6b1ec9de4006d7` (contains a time stamp, changes with every build; before the note: `445c9fde0be1ca8fb82aff476ce7dcca`) |
| `AUDIT_paper_1.md` | `1730fe99b93ad7826dde55e53abbc34b`: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 2 cosmetic); programs with outputs in `code_audit1/` |
| `AUDIT_paper_2.md` | `2912543dc25b72273c46633681805551`: ACCEPT WITH FIXES (0 fatal, 0 major, 6 minor, 3 cosmetic); programs in `code_audit2/`, outputs from runs of the merger |
| `code_audit1/merged_fixes.diff` | audited draft against the final text |

Both auditors read all proofs line by line and recomputed the constants, exponents and index ranges, without knowledge of the other report. No statement, constant or exponent was wrong. The fixes concern credits, one sentence about novelty that was too strong, one quotation, and wording. All 98 numbers of sections, theorems, lemmas, remarks and equations are unchanged. The numbers of the references have changed (three new ones). Merged by paper auditor 1, who has written no part of the paper.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no undefined references, no overfull boxes.

**31 December 2026, 21:33 PT: one note on a later result; the paper stays FINAL.** Section 12.4, question (2) (compact commutators of infinite rank) is answered in part since 31 December, 05:50 PT: `targets/almost-intertwiners-compact/AUDIT.md`, Part E of the sheet N013. Added at the end of the question: "(\emph{Note added on 31 December 2026.} For a partial answer see Part~E on the problem sheet N013 of this project. A criterion in terms of the spectral measures is still not known.)" To keep 23 pages, the last page was made one line longer. No theorem, no proof and no number changed, and the version number and the date stay. **The new sentences were not read by the paper auditors.** The old and the new PDF were compared word by word; there is no other difference. Build: four runs of pdflatex; no undefined reference, no overfull box.

## What is checked

| Statement | State |
|---|---|
| Theorems 1.1 and 1.2 (tests on 1_I e with constant vectors e) | two paper audits VALID. No blind reconstruction: auditor 2 first worked from the statements alone and found a strategy with three open estimates. The weaker form with polynomials of degree at most one has two hostile audits and a blind reconstruction with another proof |
| Proposition 1.3 (the A₂ condition follows from the tests) | two proofs by two earlier readers; two paper audits VALID |
| Theorem 1.4, Proposition 11.1 (growth log r; trace class commutators) | two paper audits VALID. Auditor 2 had first found another proof from the statement alone; both proofs use (11.1), a theorem of Goldberg and of Nazarov, Pisier, Treil and Volberg. Auditor 2 checked the proof of Goldberg |
| all lemmas, Remarks 9.2 and 9.3, Sections 12.1 and 12.2 | two paper audits VALID |
| Section 12.3 | remark without proof, not used in the paper |
| Section 12.4 (1), the powers r and r⁴ | remark, not a theorem of the paper. Both auditors derived it independently from (5.5) of arXiv:2612.22148 (unrefereed). The proof of (5.5) there was read by auditor 2 and by the merger |

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 1, issue 1 (minor) = audit 2, issue 7 (cosmetic) | Section 1.4, "Matrix weights and matrix measures" | the upper bound log r is credited to Katz and to [NTV97], with a pointer to the remarks of Goldberg; new reference Katz |
| Audit 1, issue 2 (minor) = audit 2, issue 1 (minor) | Section 1.5, first paragraph | text of audit 2, which is more complete: b_{S,Q} is e_{S,Q} there; the vectors V_{j,i}, the scalar sums M_Q and both tail estimates are in arXiv:2612.32079, too; "in dimension one" |
| Audit 2, issue 2 (minor) | Section 1.5, second paragraph | the separation of the arcs in the scalar case is credited to the same paper |
| Audit 2, issue 3 (minor) | Section 1.4, end of "Matrix weights and matrix measures" | "no earlier two-weight theorem" was too strong: sufficient conditions of Kerr and of Cruz-Uribe, Isralowitz and Moen are named; now "no earlier characterization"; two new references |
| Audit 2, issue 4 (minor) | Section 1.2, after the definition of 𝒜; Section 1.4, "Commutators" | the joint Poisson A₂ condition for matrix measures is credited to Liaw and Treil |
| Audit 2, issue 5 (minor) | Section 1.1 | the words with the misprint "critirea" are no longer quoted; "we quote the preprint version" |
| Audit 2, issue 6 (minor) | after Theorem 1.4 | why the tests are necessary for Hilbert–Schmidt A and B |
| Audit 1, issue 3 (cosmetic) | Section 11, after (11.1) | the case of small r |
| Audit 1, issue 4 (cosmetic) | Lemma 4.3 (i) | "since t ≤ |P|/2" |
| Audit 2, issue 8 (cosmetic) | end of Section 10 | "for all z with |z| < 1" (z = 0 is the case t = 1) |
| Audit 2, issue 9 (cosmetic) | Lemma 6.2, main term; preamble | N′ in place of the letter m, which had two other meanings; two unused definitions removed |

**Optional items that were applied** (both readings support them): the remark on the powers r and r⁴ in Section 12.4 (1) (audit 1, Section 7, no. 1; audit 2, O1); Theorems 1.1 and 1.2 are unchanged. "This remark is not used in the paper" in Section 12.3 (audit 2, O3).

**Optional items that were not applied:** audit 1, no. 2 (Theorem 1.4 for polynomials: the paper says it after the theorem and in Proposition 11.1); audit 1, nos. 3 and 4, and audit 1, no. 5 = audit 2, O2 (explanations that no proof needs); audit 2, O4 (only one reader, and it needs a transfer to the circle); audit 2, O5 (only one reader; the preprint is not used).

Layout: `\enlargethispage{2\baselineskip}` on the last page.

**Read by the merger at the sources before the texts were taken over:** Li–Shen–Volberg–Wick, Sections 1.4, 3.1–3.4 and the beginning of 3.5; Liaw–Treil, Sections 6.1–6.4; Kerr, Theorem 6.4; Cruz-Uribe–Isralowitz–Moen, Theorem 1.14 (arXiv version); Chen, Sections 5.1–5.3; Goldberg (author's version, complete). **Opened by nobody:** the journal version of [NV02], [NPTV], [NTV97], Katz, and most of the older references (lists in both reports). No proof depends on them.

## Older records

- Version 0.2 (29 December 2026, 21:55 PT, 23 pages, main.tex md5 `f0b8bfeeb7510e6a809d64aba66c24d4`): the audited draft. Theorems 1.1, 1.2 and 1.4 as printed had been read by nobody except the writer.
- Version 0.1 (21:19 PT, 18 pages; tests on polynomials of degree one; the proof of the blind reconstruction): EX/integration/n013/work/paper_v1/.
- Sources of the text: `blind_reconstruction.md` (md5 164e42cf1d7e2a7ca8d4492e910040e7): Sections 3–5, 7, 8, with the changes listed in `constant_tests.md`; `constructor_S.md` (md5 2de598d17cc224bfc84319bb083f2712): Section 2; `audit_hostile_1.md`, Supplement (md5 699d2259dff7d4e686ac2977cd49808d): Section 10, Steps 2 and 3; `second_reader_Diii.md`: Section 10, Step 1; an own remark of member C of the status panel (`catalog/recheck/panel_N013_C.md`): the idea of Section 11.
- Lemma 6.1 is known: it is a discrete form of Proposition 5.2 of J. Chen, arXiv:2612.22148 (14 December 2026, unrefereed), with a worse constant. The paper says so and gives its own proof.

Curated by Paata Ivanisvili

# STATUS: paper/busemann-k-intersection-full

Status: FINAL up to the blind reading of part 2 (both paper audits: ACCEPT WITH FIXES, all fixes applied except no. 6 of audit 1, which is an error of that report; see "Deviations")

- Title: *A sharp Hausdorff–Young inequality for homogeneous functions and Busemann's inequality for k-intersection bodies*. Problem N118. 16 pages, 32 references. 22 December 2026, 09:33 PT.
- Target: `targets/busemann-k-intersection-52/` (part 1: `constructor_A.md`; part 2: `constructor_A2.md`).
- **Still open:** the blind reading of part 2 (first version of `blind_reconstruction_A2.md` on file, not finished). It concerns the statements marked "pending" below. Until it is finished, these statements have three checks (hostile audit of part 2 and both paper audits, all line by line), but no blind reconstruction.
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | 3833b2b58c979d03fa1cfe116936e742 |
| `main.pdf` | 0be5199cb3bc4ed11f4e7b5ddaaea8ca (changes with every build) |
| `AUDIT_paper_1.md` (version of 09:28 PT: 1 major, 18 minor) | 8037524f554e20661a114cd1a169d866 |
| `AUDIT_paper_2.md` (1 major, 9 minor) | 8c4a1b9fb00b3ddeb2a573a184210ed7 |
| `code_audit1/fixes.diff` (version of 09:26 PT) | be458750753889a18d17208066035001 |
| `code_audit2/fixes.diff` | 2e4f3a9838c1cb86908a30394226c249 |
| `REVISIONS.md` | 8f1493b123887fb7082d51b66a7b6bfc |
| draft 1, `main.tex` (audited version) | 62d63a03b7229bed42e7a0de28627910 |
| source `constructor_A.md` (part 1) | 29ba841028e9985446702696125483c2 |
| source `constructor_A2.md` (part 2) | 13dedf124fcd7836998ff0d7336de095 |
| `audit_hostile_A.md`, `blind_reconstruction_A.md` (part 1) | 39ee51eece1a056db01ad5e80161c5db, f7e09c168a6259c7b56903a511918dcc |
| `audit_hostile_A2.md` (part 2) | 2fd2345e11c62f18b32e55a7983c3262 |

## Statements, sources and checks
Both paper audits went through all proofs of the paper line by line and found no gap.

| paper | source | hostile audit | blind reconstruction |
|---|---|---|---|
| Theorem 1, inequality and "if" part | part 1, Sections 4.1–4.5 (last step shorter) | VALID | VALID, level 1, other proof |
| Theorem 1, "only if" part: statement | part 1, Section 4.5, with Lieb's theorem | VALID | VALID |
| Theorem 1, "only if" part: proof of the paper without Lieb's theorem (Lemma 4.2) | part 2, Lemma 2 and Proposition 1 | VALID | pending |
| Corollaries 2, 3 | part 1, Corollaries 2–4 | VALID | VALID |
| Lemma 5.1 | part 1, Lemma D (other proof of the formula on subspaces) | VALID with fix R2 (applied) | not a separate statement there, but proved as a step (its Lemmas 3–5), in another way |
| Remark 5.2 | part 1, Corollary 5 | VALID with fix R3 (applied) | not among the blind statements; it is Theorem 1 combined with formula (5.1) |
| Theorem 4, Proposition 6.1 | part 2, Theorem 2, Proposition S; uses Theorem 4(a) of the paper `busemann-k-intersection-local` | VALID | pending |
| Theorem 5 | part 2, Theorem 3 | VALID | pending |
| Theorem 6 | part 2, Corollary 4 | VALID | pending |
| Corollary 7 | part 2, Corollary 5 | VALID | pending |

Independence: the blind reconstruction of part 1, paper audit 2 and this merge were done by one and the same auditor; the hostile audits, paper audit 1 and the blind reading of part 2 by others.

## Deviations from the audits
1. **Not applied: audit 1, no. 6** ("Yaskin's Question 1 has no absolute values in the integrals"). The question has them: arXiv:2208.03882v1, formulas (6), (7) and (11), seen in the PDF; extraction of the text drops the bars.
2. **Changed: the optional patch of audit 1 on complex L_p-intersection bodies.** The ratio printed in Corollary E of Ellmeyer and Hofstätter (arXiv:2304.00794v3) is invariant under dilations only for p = −1. The paper states the inequality for bodies of given volume, where the exponent plays no role. The deduction (their Theorem D and Theorem 5 in ℝ^(2n)) was checked by audit 1 and at the merge.
3. **Theorem 4 for n = 2:** the hostile audit of part 2 (F1) calls it Carlen's theorem. Carlen states his theorem for dimensions at least 3; so the paper says, as audit 1 does, that it follows from the theorem of Chen, Frank and Weth by his argument.
4. **Added at the merge, not in the patches:** the sentence of [APPS24], p. 9 of the published version, that asks for non-integer n/|p| (recommended by audit 1, compared with the published text); in Section 1.6 (3) that the constant cannot be uniform in k (optional remark of the hostile audit of part 2); in Section 1.5 that both companion papers still call the case k ∤ n open.

All changes with old and new text: `REVISIONS.md`.

## If the blind reading finds an error in part 2
Theorem 1, Corollaries 2 and 3, Lemma 5.1 and Remark 5.2 stay. If Lemma 4.2 fails, the equality cases follow from Lieb's theorem as in `constructor_A.md`, Section 4.5. The places that use part 2 are listed in Section 4 of `AUDIT_paper_1.md` (line numbers of draft 1): two sentences of the abstract, three keywords, Section 1.2 from "The inequality for k < n/2 is stable", Section 1.3, the last paragraph of Section 1.4, parts of Sections 1.5 and 1.6, the case −2 < k ≤ 0 in Sections 3 and 4, and Sections 6–8. If it finds no error, only the status line, the item "Still open" and the word "pending" in this file change, and one sentence on the sheet N118.

## Relation to the two companion papers
`paper/busemann-k-intersection/` (case k | n, several bodies, exponents below 1) and `paper/busemann-k-intersection-local/` (quadratic estimate near ellipsoids, iteration) are cited and were not changed. Section 1.5 says which of their results are now special cases and which give more. Both still call the case k ∤ n open; the lines are listed in `targets/busemann-k-intersection-52/AUDIT.md`. If the three papers are distributed together, one sentence in each of them should point to this paper.

## Sources that were not opened
Babenko, Beckner 1975 and 1993, Carlen–Loss 1992, Yaskin–Yaskina 2006 (seen in Yaskin 2024), Lieb 1983 and 1990, Burchard, Busemann, Petty, Oberlin–Stein, the books of Gardner and Koldobsky. All others were opened at the statements used, by the author of the draft or by an auditor; theorem numbers are those of the arXiv versions where the bibliography says so. "To appear in Math. Ann." for [LMZ26]: list of publications on the home page of one of its authors.

## Consistency check of the constant
For k = 1 the constant of Corollary 7 agrees with the known sharp constant of the Radon transform, (|S^(d-1)|^d / (2|S^d|^(d-1)))^(1/(d+1)) for the probability measure on the directions (Christ, Drouot); checked for d = 2,…,8 with 30 digits, and by hand for all d.

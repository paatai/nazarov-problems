Curated by Paata Ivanisvili

# STATUS: paper/busemann-k-intersection-full

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied except no. 6 of audit 1, which is an error of that report; see "Deviations")

- Title: *A sharp Hausdorff–Young inequality for homogeneous functions and Busemann's inequality for k-intersection bodies*. Problem N118. 16 pages, 32 references. Version of 22 December 2026, 09:31 PT; this file updated at 11:06 PT (result of the blind reading of part 2; the paper did not change).
- Target: `targets/busemann-k-intersection-52/` (part 1: `constructor_A.md`; part 2: `constructor_A2.md`).
- **Checks:** Theorems 1, 4, 5, 6, Corollaries 2, 3, 7 and Proposition 6.1 have a positive hostile audit and a positive blind reconstruction of level 1 (the statements and, in part 2, the facts that may be used; no hints); the table gives the details. The blind reading of part 2 (`blind_reconstruction_A2.md`, final version 09:43 PT; recorded in `AUDIT.md` of the target, 09:48 PT) needed no correction of a statement.
- **One proof without a blind check:** the paper derives the equality cases of Theorem 1 without Lieb's theorem, by the deficit (4.3) and Lemma 4.2. This was not among the statements of the blind reader of part 2, so there is no verdict on it. It has the hostile audit of part 2 and both paper audits. The equality cases themselves have both checks (part 1); see the row in the table.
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
| `audit_hostile_A2.md`, `blind_reconstruction_A2.md` (part 2) | 2fd2345e11c62f18b32e55a7983c3262, 7dc81a0e92582c480abd4ac731ef09fc |

## Statements, sources and checks
Both paper audits went through all proofs of the paper line by line and found no gap.

| paper | source | hostile audit | blind reconstruction |
|---|---|---|---|
| Theorem 1, inequality and "if" part | part 1, Sections 4.1–4.5 (last step shorter) | VALID | VALID, level 1, other proof |
| Theorem 1, "only if" part: statement | part 1, Section 4.5, with Lieb's theorem | VALID | VALID, level 1, without Lieb's theorem, by another argument |
| Theorem 1, "only if" part: proof of the paper without Lieb's theorem ((4.3) and Lemma 4.2) | part 2, Lemma 2 and Proposition 1 | VALID | **no verdict:** not among the blind statements. The statement of Lemma 4.2 is proved in the last step of the blind reconstruction of part 1 (its Section 4, "The phases are constant" and "The gauge is quadratic"; under the hypotheses of the lemma the density there has integral 1, because the absolute values of f(0) and g(0) are 1). Not reconstructed: the step from equality to g = G_F almost everywhere |
| Corollaries 2, 3 | part 1, Corollaries 2–4 | VALID | VALID, level 1 |
| Lemma 5.1 | part 1, Lemma D (other proof of the formula on subspaces) | VALID with fix R2 (applied) | not a separate statement there, but proved as a step (its Lemmas 3–5), in another way |
| Remark 5.2 | part 1, Corollary 5 | VALID with fix R3 (applied) | not among the blind statements; it is Theorem 1 combined with formula (5.1) |
| Theorem 4, and the reversed form for integers k > n/2 after it | part 2, Theorem 2; uses Theorem 4(a) of the paper `busemann-k-intersection-local` | VALID | PROVED, level 1, given Theorem 1 and the same local theorem; different proof |
| Proposition 6.1 | part 2, Proposition S | VALID | PROVED as a step (its Proposition 3), level 1; different proof |
| Theorem 5 | part 2, Theorem 3 | VALID | PROVED, level 1, given Theorem 1 (used only for −1 < p < 0); different proof for 0 ≤ p < 2 |
| Theorem 6 (a), (b) | part 2, Corollary 4 | VALID | PROVED, level 1, given Theorem 1 and, for (b), the affine inequality of Haddad and Ludwig |
| Corollary 7 | part 2, Corollary 5 | VALID | PROVED, level 1, given Theorem 1 |

The statements in the paper were compared with `blind_statements_A2.md`: same hypotheses, same ranges of the parameters, same equality cases. "Given" means that these results were among the facts the reader was allowed to use. The paper rests on the same facts, except that its proof of Theorem 5 uses the convex functional from the proof of Theorem 1 and not Theorem 1 itself.

Independence: the blind reconstruction of part 1, paper audit 2 and this merge were done by one and the same auditor; the hostile audits, paper audit 1 and the blind reading of part 2 by others. Limits: the blind reader of part 2 did not have the exact wording of Theorem 1 and used it for even functions, with the constant that gives equality for |x|^(−n+k), which is a special case. He had read the paper `busemann-k-intersection-local` (allowed); its Remark 7.5 contains the central projection, the main idea of Corollary 7.

## Deviations from the audits
1. **Not applied: audit 1, no. 6** ("Yaskin's Question 1 has no absolute values in the integrals"). The question has them: arXiv:2208.03882v1, formulas (6), (7) and (11), seen in the PDF; extraction of the text drops the bars.
2. **Changed: the optional patch of audit 1 on complex L_p-intersection bodies.** The ratio printed in Corollary E of Ellmeyer and Hofstätter (arXiv:2304.00794v3) is invariant under dilations only for p = −1. The paper states the inequality for bodies of given volume, where the exponent plays no role. The deduction (their Theorem D and Theorem 5 in ℝ^(2n)) was checked by audit 1 and at the merge.
3. **Theorem 4 for n = 2:** the hostile audit of part 2 (F1) calls it Carlen's theorem. Carlen states his theorem for dimensions at least 3; so the paper says, as audit 1 does, that it follows from the theorem of Chen, Frank and Weth by his argument.
4. **Added at the merge, not in the patches:** the sentence of [APPS24], p. 9 of the published version, that asks for non-integer n/|p| (recommended by audit 1, compared with the published text); in Section 1.6 (3) that the constant cannot be uniform in k (optional remark of the hostile audit of part 2); in Section 1.5 that both companion papers still call the case k ∤ n open.

All changes with old and new text: `REVISIONS.md`.

## Result of the blind reading of part 2
It found no error, so nothing had to be taken out and the text of the paper is unchanged. The paper contained no sentence about the open reading.

## Relation to the two companion papers
`paper/busemann-k-intersection/` (case k | n, several bodies, exponents below 1) and `paper/busemann-k-intersection-local/` (quadratic estimate near ellipsoids, iteration) are cited and were not changed. Section 1.5 says which of their results are now special cases and which give more. Both still call the case k ∤ n open; the lines are listed in `targets/busemann-k-intersection-52/AUDIT.md`. If the three papers are distributed together, one sentence in each of them should point to this paper.

## Sources that were not opened
Babenko, Beckner 1975 and 1993, Carlen–Loss 1992, Yaskin–Yaskina 2006 (seen in Yaskin 2024), Lieb 1983 and 1990, Burchard, Busemann, Petty, Oberlin–Stein, the books of Gardner and Koldobsky. All others were opened at the statements used, by the author of the draft or by an auditor; theorem numbers are those of the arXiv versions where the bibliography says so. "To appear in Math. Ann." for [LMZ26]: list of publications on the home page of one of its authors.

## Consistency check of the constant
For k = 1 the constant of Corollary 7 agrees with the known sharp constant of the Radon transform, (|S^(d-1)|^d / (2|S^d|^(d-1)))^(1/(d+1)) for the probability measure on the directions (Christ, Drouot); checked for d = 2,…,8 with 30 digits, and by hand for all d.

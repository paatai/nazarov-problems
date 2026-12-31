Curated by Paata Ivanisvili

# STATUS: paper/sparse-loss-one-weight

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**29 December 2026, 20:18 PT: a dated note in Section 14, item 6; the paper stays FINAL.** The item said, for m = 2 and one function without weight, that the order (log[w])^(1/2) of the loss is attained for n ≥ 2. This is proved for p = 2 only (`targets/sparse-information-loss-4`, Theorem 2(b)); the upper bound is proved for all p > 1. The note says so. It also names the later paper `sparse-information-loss-multilinear` (final) for the best exponents if all functions carry the same weight; new reference [MSW]. The item is a remark on m ≥ 2; the theorems of this paper concern m = 1 and are not affected. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `d159529ce0aebef7dd215198f4ae29e9`, `main.pdf` md5 `d76c5608edea0494c5b5ab45b0b5f378`, 39 pages. 32 references. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `e14eb6fa5f0f08f6e488d3eaa4bee674`, `main.pdf` md5 `2f15a6b22d2a8cd1d9c1728fcef0a69a`.

**What the two paper audits have read.** Both read draft 1 (26 pages). At the merge the results of part 3 of the target were added with complete proofs. **No paper auditor has seen the text of these new parts:** Sections 2.5, 3, 10–13, Lemma 4.4, the statements of Theorems 1(a), (d), 2(c), 6, 7 and Corollary 3(a), (e), and the new passages of Section 1. Their statements passed the hostile audit and the blind reconstruction of part 3, with one exception (next paragraph). The text itself was read line by line by the merger and by two further independent readers (`CHECK_new_sections.md`: fatal 0, major 0; all minor points applied). A formal paper audit of these parts is recommended. Theorems 1(a)–(c), 2(a), (b), 4 and 5 do not depend on Sections 10–13, except for the example in Theorem 4(c), which uses a short computation in Section 11.4.

**One statement with a mark.** Theorem 6 (n = 2, real-analytic kernels) for the *exceptional* families, formula (12.2): the blind reconstruction does not contain this case. The proof (Section 12.4) is by the author of part 3; it was checked by the hostile audit and by one reader of the new text, but there is no second independent proof. The paper says so after Theorem 6. For all other families Theorem 6 has two independent proofs.

- **Title:** Sparse operators and one family of singular integrals on a weighted space. **Pages:** 39, 32 references (31 before the note). **Date:** 22 December 2026, note of 29 December 2026.
- **Problem:** N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14), labelled partial since 31 December 2026 (open-ended question; from 29 to 31 December 2026 the label was "solved"). This paper treats m = 1 and one weight.
- **Targets:** `targets/sparse-information-loss-2/` and `targets/sparse-information-loss-3/` (see `AUDIT.md` in both folders). Part 4 (m-linear operators, `targets/sparse-information-loss-4/`) does not fit into this paper; it is one remark with a reference (Section 14, item 6).
- **Paper audits:** `AUDIT_paper_1.md` af59318e02b3b9eb2f78418610dca293 (fatal 0, major 0, minor 4); `AUDIT_paper_2.md` 94ccfb8319e5437d5260f055fce85e09 (fatal 0, major 2, minor 7; the major points: a withdrawn preprint was cited, and Theorem 5 was out of date).
- **Changes against draft 1:** `REVISIONS.md`.

## Files

| file | md5 |
|---|---|
| `main.tex` | d159529ce0aebef7dd215198f4ae29e9 (before the note of 29 December 2026: e14eb6fa5f0f08f6e488d3eaa4bee674) |
| `main.pdf` | d76c5608edea0494c5b5ab45b0b5f378 (changes with every build) |
| `main.tex` of draft 1 (audited) | 6fde1591d44f68f7a12b6b63d0d28cae |

Build: pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No proof uses a computation.

## Statements, sources and checks

C2, H2, B2 and C3, H3, B3: `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` of parts 2 and 3. P: both paper audits (draft 1). R: readers of the new text. "Two proofs" means two independent proofs.

| paper | source of the proof | checks |
|---|---|---|
| Theorem 1 (a), every family | C3, Lemmas 2, 3 (Section 3) | H3, B2, B3 (own proofs), R; for families with (ND) also P |
| Theorem 1 (b), (c) | C2 | H2, B2, P |
| Theorem 1 (d) | C3, Sections 4–6 (Sections 11, 12) | H3, B3 (own proof), R |
| Theorem 2 (a), (b); Proposition 7.1 | C2; 7.1 (iii) by the writer of draft 1 | H2, B2, P |
| Theorem 2 (c); Proposition 10.1 | C3, Section 3 | H3, B3 (own construction), R; two more constructions: H2, A4, and `code_audit1/optional2.diff` |
| Corollary 3 | (b), (c), (d), (f): C2; (a), (e): C3 | H2, B2, P; H3, B3, R |
| Theorem 4 (a) | short proof as in B2 (Lemma 3.2) | H2, B2, P, R |
| Theorem 4 (b), (c), without logarithms, one common zero | H2, A2, with `code_audit2/optional_B.diff` | two proofs (B2, Section 9); checked in audit 2 and again at the merge |
| Theorem 5, without the logarithm | H2, A3, with `code_audit2/optional_A.diff` | two proofs (B2, 10.4); checked in audit 2 |
| Theorem 6, families that are not exceptional | C3, Section 6 | H3, B3 (own proof), R |
| Theorem 6, exceptional families | C3, Lemma 11, Steps 3–5 (Section 12.4) | H3, R; **no second proof** |
| Theorem 7 (a), (b), (c) | C3, 2.3 and Section 7 | H3, B3 (own proofs), R |
| Remark 4.3, Remark 9.2, Remark 9.3 | H2, F2; H2, A3; H2, A1 | P; Remark 9.3: one proof, checked in both paper audits. The case of Theorems 1 (d) and 6 in Remark 9.3 was added at the merge (same argument) |

Not in the paper, because only one reader has checked them: the bound without the logarithm for real-analytic kernels with (J) (H2, A5; mentioned as such in Section 14, item 3), and the additions B1, B2 of H3 (when boundedness forces w ∈ A_p; the sharp power of the norm that bounds [w]_{A_p} for p ≠ 2).

## Deviations from the audits

None in substance. (1) `code_audit1/optional2.diff` (exponent μ_p as a lower bound, and as an upper bound for special families, up to a logarithm) is not used, because Theorems 1(d) and 2(c) contain more. (2) Issue 1 of audit 1 (= m1 of audit 2) concerned an open question that is now answered; the sentence is gone. (3) The rotation argument and Lemmas 3.1–3.3 of draft 1 are replaced by Section 3 of the new text, which needs no condition on the family.

## Consequences for other files

- Sheet N028: the sentence that links this paper was added at the merge.
- `paper/sparse-information-loss/main.tex`, note of version 1.1 in Section 10: "up to a logarithm" is out of date. The theorem numbers cited there (Theorems 1, 2, 4, 5, Corollary 3, Section 1.5) are still right. A tested patch: `/tmp/coord/N028_companion_note_v1.2.diff` (not applied). *(Done on 22 December 2026, 19:35 PT: version 1.2 of that paper.)*

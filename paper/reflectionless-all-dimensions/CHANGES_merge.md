Curated by Paata Ivanisvili

# Merge of the two paper audits: `paper/reflectionless-all-dimensions` (N041, N045, N050, N055, N060)

Base: audited draft, `main.tex` md5 cf87ff32ddaf8a6b7f750aca744bbc0c, unchanged on the branch up to commit b4f333d8f. Merged by paper auditor 1, 29 December 2026, 22:03 PT. A1.n, A2.n = issue n of `AUDIT_paper_1.md`, `AUDIT_paper_2.md`.

## Every issue

| Issue | Class | Place | What was done |
|---|---|---|---|
| A1.5 = A2.2 | cosmetic / minor | abstract | done: "although for s > 7 the same quadratic form is indefinite ..." (for s = 7 the form is positive on signed measures, too) |
| A1.1 | minor | Section 1.1; Section 7.4 | done: there is no nice reflectionless measure for d-1 < s < d [JN19] and for 1 < s <= 4/3 [RM, Theorem 1]; "in general an open question" |
| A1.2 = A2.3a, 3c | minor | Section 1.3; Section 10 (1) | done: the known cases of Question 10.4 for all large R ([RM, Corollary 4(a)], [Gr, Theorem 1]); one text from both reports; Section 10 (1): text of audit 2 |
| A1.3, A2.3b | minor | Section 1.3 | done: [Gr, Theorem 3(i)] contains s <= 5 and assumes s < d-1, so Theorem 1.2 is new only for s > 5 (s < d-1); exponent (2/3)*ceil(s) of [RM, Theorem 3]; one text from both reports |
| A1.4 | minor | Section 1.4 | done: positivity in Theorem 1.3(a) with constants depending on d is known, [Gr, Lemma 14.4(a), Proposition 14.9] |
| A1.6 = A2.4 | cosmetic | after (1.7) | done: d <= 58; [JNRT20] proves the conjecture, not (1.7) (audit 1); numbers of the theorems in [SF], [SFR] (audit 2) |
| A1.7 | minor | Section 1.3, references | done: Chen, Liu, Liu, arXiv:2609.32179, Theorem 1.1 |
| A1.8 | cosmetic | Section 7.2, references | done: uniform measures with a flat blow-down, Preiss 1987, Corollary 3.16; what is new in Pigati's version |
| A2.1 | minor | after Theorem 1.7; Section 1.3; references | done: Jaye, Nazarov, Volberg, arXiv:1204.2135, Proposition 3.1 (I compared the text with the source). Small changes of the proposed text: "the set of all x ... has a mu-measure of at most", and "For integers s Theorem 1.7 is false", because "the theorem" had become ambiguous |
| A2.5 | cosmetic | abstract; after Theorem 1.5 | done: what Theorem 1.5 says about the light parts |
| A2.6 | cosmetic | after (1.14) | done: Mecke's theorem with its hypotheses (compared with [LTh, Section 2]) |
| A2.7 | cosmetic | proof of Lemma 9.4 | done: one sentence on Fubini's theorem |
| A2.8 | cosmetic | after the proof of Theorem 1.3(b) | done: the statement on a constant independent of s, which had no proof or reference, is removed |
| A1.9 = A2.9 | minor / cosmetic | sheet N041 | in the list for the sheets, N041-1 (text of audit 1, it names the range s >= 9) |
| A2.1d, 1e | minor | sheets N041, N045 | in the list for the sheets, N041-2, N045-1 |

No issue was declined.

## Optional improvements

| Item | Content | Decision |
|---|---|---|
| A1, O1 | Remark 3.2: a word on the step to the form | declined: proposed by one report only; the remark quotes [Eil] and [Gr, Section 14] for the exact statement |
| A1, O2 | Section 10: "For large lambda the kernel k is negative" | done: the sentence was not correct for small lambda |
| A1, O3 | flat homogeneous AD-regular measures (companion paper on higher codimension, Theorem 3(ii)) | declined: proposed by one report only, needs a further reference; "we do not know" in the paper concerns nice measures in general and is correct |
| A1, O4 | range d <= 58 on the sheets N041, N045 | decided: d <= 58, see below; list N041-4 to 8, N045-2 to 4 |
| A1, O5 | note for [Gr], Remark 14.22(b) | in the list, Gr-1 to Gr-4 |
| A2, 1 | Question 10.4: special interest of the case eps = s/2 | done: I read the source; one sentence in Section 1.3 |
| A2, 2 | number of the theorem in Vihtila's article | declined: neither auditor could open the article |
| A2, 3 | Remark 9.6: delta depends on the metric | done |
| A2, 4 | Lemma 9.3 is sharp | declined: the report has numerical evidence only, no proof |
| A2, 5 | STATUS.md, "What is new" | done |

## Decision: d <= 57 or d <= 58

**d <= 58**, for all real s in (1,d). Reasons:
- `paper/square-function-riesz-all-odd-kernels` (final), Theorem 1.2(b), states it, and Theorem 1.8(a) there is the inequality (1.7) for these pairs.
- Proof for d = 58 (Section 4.3 there): the pairs (m,60), m odd, 15 <= m <= 45, are positive. Lowering the dimension by 2 gives all s in [m-2,m-1], that is, all s that do not lie strictly between 2i and 2i+1. If 2i < s < 2i+1, then 58-s is covered, and the duality s <-> d-s gives s. The duality is needed for kernels that are not finite sums of monomials; this is Theorem 1.3 there (regular kernels).
- Checks on record: audit 1 of that paper, its merger (also by a program), and a third reader (`AUDIT_paper_3.md`), who derived the chain for regular kernels again. I followed the argument for d = 58 once more.
- "d <= 57" on the sheets comes from the older record `targets/riesz-null-forms-integer/AUDIT.md`, where the duality is proved only for finite sums of monomials.

The paper now says d <= 58. For the sheets N041, N045 (and, optional, N056, N058) and `problems.yaml` see `other_files/CORRECTIONS.md`. For integers s the range d <= 59 on sheet N050 is right (Theorem 1.2(c) there).

## Changed sentences of the paper outside proofs

1. Abstract: "for s > 7"; the light parts are concentrated near affine subspaces of dimension at most s+1.
2. Section 1.1: cases without a nice reflectionless measure.
3. Section 1.2, after (1.7): what is known, d <= 58.
4. Section 1.2, after Theorem 1.5: meaning of the theorem.
5. Section 1.2, after Theorem 1.7: Jaye, Nazarov, Volberg; the constants are not explicit; "Theorem 1.7 is false" for integers.
6. Section 1.2, after (1.14): Mecke's theorem.
7. Section 1.3, second paragraph: Question 10.4, known cases, what is new in Theorem 1.2.
8. Section 1.3, third paragraph: Chen, Liu, Liu.
9. Section 1.3, fifth paragraph: the proof of [JNV, Proposition 3.1].
10. Section 1.4: positivity known from [Gr].
11. After the proof of Theorem 1.3(b): one sentence shorter.
12. Section 7.2: Preiss and Pigati.
13. Section 7.4: open question "in general".
14. Remark 9.6: delta depends on the metric.
15. Section 10 (1): which s are open; Section 10, last paragraph: "For large lambda".
16. References: three new items (28 instead of 25). Bookmark of Section 9.4 without mathematics (not visible in the text).

## Not mentioned, as you asked

The case s = 2 along a sequence of radii: nothing new is said about it. The sentences of the audited draft ("only s = 2, d >= 4, remains", Section 1.3; item (2) of Section 10) are unchanged. If the separate check succeeds, these two places have to be changed.

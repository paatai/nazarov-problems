Curated by Paata Ivanisvili

# REVISIONS: "Bump conditions for arbitrary measures in the two-weight problem"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (03:15 PT, 22 December 2026, 18 pages) | `0defab31ca602c30a0960071da03ed80` | read completely by both paper auditors |
| version 1.0, final (04:16 PT, 22 December 2026, 18 pages) | `b724827c6644ea992aa2a9e69a3372ae` | parts A–C below; the numbers there are those of version 1.0 |
| **version 1.1, final** (20:32 PT, 22 December 2026, 18 pages) | `8867853816293eb81a11d83783806604` | this version: part D |

## A. Fixes of the two paper audits

A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md` (version of 04:09 PT). All fixes are applied. They concern the description of the literature and the wording; no statement and no proof of draft 1 was changed.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract | "classical" in place of "known" bump conditions | 4 | C1 (major) | same |
| Section 1.1 | the relation to v^{1/2}Tw^{1/2} holds "at least formally" | 5 | – | A1 |
| Section 1.1 | "not sufficient": reference to Theorem 1.1(b) | – | W1 | A2 |
| Section 1.2 | "almost all" x outside the support | 6 | – | A1 |
| Section 1.2 | for densities the boundedness of T_μ implies that of v^{1/2}Tw^{1/2}; reason added | 5 | – | A1 |
| Section 1.4, Orlicz bumps | Zhou also outlined the general case | 2 | C4 | A1, "proof" in place of "argument" |
| Section 1.4, Orlicz bumps | Wu's theorem: the *estimate* fails for the sum | 3 | W2 | A2 (same) |
| Section 1.4, General measures | Li, Shen, Volberg, Wick (19 December 2026): testing characterization for the Riesz vector | 1 | C2a, C2d (major) | A2 |
| Section 1.4, General measures | the MathOverflow post itself mentions bump conditions | – | M3 (C2a) | A2 |
| Section 1.4, Doubling measures | "were known before" | – | C2b (major) | A2 |
| Section 1.4, Doubling measures | Kakaroumpas and Treil extended an unpublished result of Nazarov | 7 | – | A1 |
| Section 1.4, What is new | the sufficiency of bumps by the averages | 8 | W7 | A2 |
| Section 1.5, references | numbers of theorems refer to the arXiv versions; said once | – | W3, W3b, W3c | A2 |
| Remark 3.2 | entropy bumps are infinite for singular parts | – | W8 | A2 |
| Remark 6.4 | dilations of measures defined | 9 | W4a, W4b | A2 |
| Section 7 | the question of the source on bumping one weight; example with densities; companion paper [4] | – | C3a–C3c | A2 |
| Corollary 8.2 | the converse uses Proposition 8.1 | – | W5 | A2 |
| Section 8.2 | common atoms: Liaw–Treil, Section 3.3, and the Riesz vector | – | M4, C2c (major) | A2 |
| Section 8.3 (1) | "without common atoms" | 10 | W6 | A2 |
| Section 8.3 (1) | Treil and Volberg on necessary and sufficient conditions | 11 | – | own wording, see `STATUS.md` |
| References | two new entries [4], [20]; second version of Zhou's preprint | 1, 2 | C2d, C3c | both |

The new citations were compared with the originals before they were used (Li–Shen–Volberg–Wick, Theorem 1.1; Zhou, version 2, Section 8; Kakaroumpas–Treil, Section 1.4; Liaw–Treil, Section 3.3; Treil–Volberg, Section 1; the source, Section 5.1; the post on MathOverflow).

## B. New mathematics

- **Proposition 7.2 for all 1 < p < ∞** (draft 1: p = 2) and **Remark 7.4**, from `code_audit2/optional_1.diff`; second check: `SECOND_CHECK_optional.md`, VALID. Open point (2) of draft 1 is answered and deleted.

## C. Changes that follow from B

- Section 1.3, after Theorem 1.1: both statements of Section 7 have versions for all 1 < p < ∞.
- Section 7, first paragraph, and the paragraph after Proposition 7.2.
- Section 8.3 (1) begins with "Let p = 2", because condition (7.2) now contains p.
- The former Remark 7.4 is now Remark 7.5; the former open point (3) is (2).

## D. Version 1.1 (22 December 2026, 20:32 PT): the exact condition as a theorem in the introduction

Recommended in both paper audits; done by decision of the coordinator. The text is `optional_main_theorem.diff`, applied without any change. No new mathematics; no proof was changed.

- New Theorem 1.2 in Section 1.3. Part (a) is Proposition 7.1(b) for p = 2, part (b) is Proposition 7.2 for p = 2. The abstract states both in one sentence.
- The old Theorems 1.2, 1.3, 1.4 are now 1.3, 1.4, 1.5, and the formulas (1.5)–(1.9) are now (1.6)–(1.10). The numbers in Sections 2–8 did not change. The audit reports, `SECOND_CHECK_optional.md` and parts A–C of this file use the numbers of their versions.
- Section 1.4 ("What is new"), the last paragraph but one of Section 1.5, the first paragraph of Section 7, the paragraph on bumping one weight in Section 7, and Section 8.3 (1) refer to the new theorem. The sentence on θ(t) = (1 + log⁺t)^(1+ε) moved from Section 7 to Section 1.3.

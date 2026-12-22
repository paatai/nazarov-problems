Curated by Paata Ivanisvili

# Revisions — paper/fiid-two-phase-colourings

Draft 1: `main.tex` md5 d5da459501dd2bca76713a83376aa5f6, 15 pages. Final version of 22 December 2026: `main.tex` md5 2427a0379b62cf3be4ccb3639ed6ea81, 16 pages.
Sources of the changes: `AUDIT_paper_1.md` (A1, B1–B7), `AUDIT_paper_2.md` (M1, M2, m1–m6), `NOTE_STATUS.md` (agreed text on the literature), `NOTES_FROM_AUDIT_A2.md`.
No theorem and no proof changed. New is one remark (Remark 3.3).

| Place | Change | Source |
|---|---|---|
| Abstract | the number is (1+o(1)) d/log d for large d, by theorems of Bernshteyn and of Rahman and Virág; exact values were known only for d = 3, 4, 6; the numbers for F₂ and F₃ (companion paper) and Thornton's question | A1, M1 |
| Section 1.1, last paragraph | Problem 6.61 of Kechris and Marks also asks for the approximate version; Thornton's Problem 4.1 (quoted); Problems 1.1 and 1.2 of the AIM list; the answers for F₂ and F₃ with their sources; the answer to Thornton's question is yes | B2, M1 |
| Section 1.2, "Large degree" | text of `NOTE_STATUS.md`: which theorem gives which half of the asymptotic answer, for Aut(T_d) and for the groups Γ, with theorem numbers | A1, M1 |
| Section 1.2, "Small degree" | χ(T_3) = 3 is due to Conley, Marks and Tucker-Drob; Thornton's colourings of T_4 and T_6 | B1, M1 |
| Section 1.2, "Random regular graphs" | for d = 7 no explicit statement is known; the details are in question (2) | B7, m4 |
| Section 1.3, after Corollary 1.2 | table (1.3) of all exact values, d = 3, 4, 6, 7, 10, with sources; open for d = 5, 8, 9 and for all d ≥ 11; the numbers for F₂, F₃, F₅ | M1 |
| Section 1.4 | density 0.31068 (before: 0.3106) | m5 |
| Section 1.5, question (1) | exact value; all d ≥ 11 | B6, M1 |
| Section 1.5, question (2) | random 7-regular graphs: prediction of the cavity method; theorem of Chen, Wang and Zhang | B7, m4 |
| **Remark 3.3 (new)** | the criterion of the companion paper is the special case of Theorem 3.2 without a first phase; this gives the upper bounds for d = 4 and d = 6 | M1 (shortened, see `STATUS.md`) |
| Section 5, after Table 2 | density 0.24959… for d = 10 (before: 0.2496…) | B5, m2 |
| **Section 5, after Table 2, new paragraph** | the printed thresholds are meant for the infinite tree; in a simulation on a finite graph they have to be adapted in every round | M2 |
| Section 5.2 | interval arithmetic overestimates the growth of errors | m6 |
| Table 3 | largest component of the vectors: 47.2 (before: 47.3) | B4, m3 |
| Section 5.4 | largest spectral radius about 0.944 and 0.976 (before: at most about 0.945 and 0.973) | B3, m1 |
| Bibliography | new: American Institute of Mathematics; Bernshteyn 2022; Chen, Wang and Zhang 2026; Krząkała, Pagnani and Weigt 2004; Thornton 2024. 21 entries | A1, B1, B2, B7, M1 |
| Preamble | second font encoding for one letter in the bibliography | merge |

The programs in `code/` did not change. Both paper auditors ran them again with the same results.

Curated by Paata Ivanisvili

**30 December 2026, 14:17 PT: two words; the paper stays FINAL.** In reference [7] the words `in preparation` are deleted: the cited paper `lp-consensus` is final (version 1.2, 22 December 2026). The version line on the first page is not changed. No theorem, proof or number changed. `main.tex` md5 `c2f9f01f74cf39977e80fdd88578398a` (before: `77aa7385efa57c0fd7ce2f9cc1431353`), `main.pdf` md5 `e82336474fcf729fa7aec504ceed1703` (changes with every build), 22 pages as before.

## Version 1.2 (02:59 PT, 22 December 2026): the first proof of the conjecture is due to Z. He; the paper stays FINAL

The conjecture of Amir, Nazarov and Peres was proved first by Z. He (preprint of 21 December 2026, unrefereed; proof read twice by this project), about one day before our independent proof (`paper/p-harmonic-relaxation-times`). Changed: the last sentence of the abstract; the last sentence of Section 1.3; the note at the end of Section 9 (who proved what; the bound with the diameter asked for by Gan, Peres and Zuo is false for every p > 2, by He); references [He] and [Ivb] in place of the sheet N218.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
22 pages. `main.tex` md5 `77aa7385efa57c0fd7ce2f9cc1431353`, `main.pdf` md5 `ae744c24cb6f6f875bc4cb3a84c4234f`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `25c06182048f8d2f20ce0ee9391edf4c`, `main.pdf` md5 `258fceedae4c4dadf5d2ee47624d4974`; its record follows.

## Version 1.1 (01:34 PT, 22 December 2026): the conjecture and all open problems of the paper are answered; the paper stays FINAL

The conjecture of Amir, Nazarov and Peres is true, and Problem 6.1 and the four problems of Section 9 are answered (sheet N218, `targets/p-harmonic-relaxation-2/AUDIT.md`). Changed: the sentences that called them open (abstract, Sections 1.3, 5, 6 and 7.6); an opening sentence and a dated note with the results in Section 9; reference [N218] added. The answer to Problem 6.1 is not stated on the sheet; it is read off from the last step of the proof there, which bounds the expected time for halving the error. The two lines of the old record below that called the conjecture and Problem 6.1 open are corrected.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
21 pages. `main.tex` md5 `25c06182048f8d2f20ce0ee9391edf4c`, `main.pdf` md5 `258fceedae4c4dadf5d2ee47624d4974`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `1bb748269633af926da1e29fb53061e3`, `main.pdf` md5 `38d462b8d0490df70fa7800067e753e6`; its record follows.

# Status — paper/lp-boundary

- Paper: main.tex / main.pdf, 21 pp. (three pdflatex passes; no warnings, no undefined references; `latexmk -c` done).
  Title: "Asynchronous ℓ^p-relaxation with boundary values: logarithm-free bounds in the linear regime and a joint lower bound".
  Author: Curated by Paata Ivanisvili.
- Problem: Amir–Nazarov–Peres, arXiv:2508.19411, Section 6, p. 41, eq. (133), Question 6.2 and the conjecture after it
  (quoted verbatim in §1.1; reading in Remark 1.1).
- Results (all verified; targets/lp-boundary/AUDIT.md, conclusion of 2026-12-06 05:37 PT):
  - Theorem A: at p=2, E τ_2(ε) ≤ 2n Tr(𝒢)⌈log₂(1/ε)⌉ ≤ 2n⁴⌈log₂(1/ε)⌉; lower bound (1−ε)n⁴/16 on a lollipop.
  - Theorem B: if every interior vertex has degree ≤ 2, the dynamics coincide for all p ∈ (1,∞], and E τ_p(ε) ≤ 2n³⌈log₂(1/ε)⌉.
  - Theorem C: on the cycle with one boundary vertex, a joint lower bound (n³/13)log(1/(2ε)) − 1 holds for every p.
    By Corollary 5.2, the conjectured form is optimal for p ≥ 3.
  - Theorem D: reduction to single-scale times. The single-scale question (Problem 6.1) was open when version 1 was written; the answer is yes (sheet N218; see the entry on version 1.1 above).
  - Section 7: Theorem 7.8 (T2), Theorem 7.12 (T4) and Corollary 7.13 (F3).
- Numerics: §7.6 and §8, labelled as evidence only. code/ holds the scripts, the commands (run_all.sh) and the outputs (out_*.txt).
- Version 1 said in the abstract, §1.3 and §9 that the conjecture of Amir–Nazarov–Peres remains open for every p > 2. It has been proved since (sheet N218), and version 1.1 says so.
- Paper audit 1 (AUDIT_paper_1.md): PASS WITH MINOR REVISIONS (2 required, 5 optional).
- Paper audit 2 (AUDIT_paper_2.md): PASS WITH MINOR REVISIONS (4 required, 6 optional).
- Revisions: REVISIONS.md. All required items are applied, together with all of audit 1's optional items and audit 2's O1, O3, O5, O6.
- Paper audit 1 re-review: **PASS** (2026-12-06 07:08 PT; optional wording note at l. 163). Paper audit 2 re-review: **PASS** (2026-12-06 07:21 PT; optional phrasing notes at l. 163, 432).
- Status: **FINAL** (passed two independent paper audits).

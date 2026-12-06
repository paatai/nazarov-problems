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
  - Theorem D: reduction to single-scale times. The single-scale question (Problem 6.1) is open.
  - Section 7: Theorem 7.8 (T2), Theorem 7.12 (T4) and Corollary 7.13 (F3).
- Numerics: §7.6 and §8, labelled as evidence only. code/ holds the scripts, the commands (run_all.sh) and the outputs (out_*.txt).
- The conjecture of Amir–Nazarov–Peres remains open for every p > 2 (stated in the abstract, §1.3 and §9).
- Paper audit 1 (AUDIT_paper_1.md): PASS WITH MINOR REVISIONS (2 required, 5 optional).
- Paper audit 2 (AUDIT_paper_2.md): PASS WITH MINOR REVISIONS (4 required, 6 optional).
- Revisions: REVISIONS.md. All required items are applied, together with all of audit 1's optional items and audit 2's O1, O3, O5, O6.
- Status: **revisions applied, awaiting confirmation by both auditors.**
- Paper audit 1 re-review: **PASS** (2026-12-06 07:08 PT; optional wording note at l. 163). Paper audit 2 re-review: **PASS** (2026-12-06 07:21 PT; optional phrasing notes at l. 163, 432).
- Status: **FINAL** (passed two independent paper audits).

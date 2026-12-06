# Status — paper/lp-boundary

- Paper: main.tex / main.pdf (21 pp.; pdflatex, two passes, no warnings), "Asynchronous ℓ^p-relaxation with boundary values:
  logarithm-free bounds in the linear regime and a joint lower bound", author Paata Ivanisvili.
- Problem: Amir–Nazarov–Peres, arXiv:2508.19411, Section 6, p. 41, eq. (133), Question 6.2 and the conjecture after it
  (quoted verbatim in §1.1; reading in Remark 1.1).
- Main body (verified results, targets/lp-boundary/AUDIT.md):
  - Theorem A: at p=2, E τ_2(ε) ≤ 2n Tr(𝒢)⌈log₂(1/ε)⌉ ≤ 2n⁴⌈log₂(1/ε)⌉; lower bound (1−ε)n⁴/16 on a lollipop.
  - Theorem B: if every interior vertex has degree ≤ 2, the dynamics coincide for all p ∈ (1,∞], and E τ_p(ε) ≤ 2n³⌈log₂(1/ε)⌉.
  - Theorem C: on the cycle with one boundary vertex, a joint lower bound (n³/13)log(1/(2ε)) − 1 holds for every p.
    By Corollary 5.2, the conjectured form is optimal for p ≥ 3.
  - Theorem D: reduction to single-scale times. The single-scale question (Problem 6.1) is open.
- Section 7 (pending): T2 = Theorem 7.8, T4 = Theorem 7.12, F3 = Corollary 7.13. The section sits between the comments
  "% --- begin of Section 7" and "% --- end of Section 7 ---". To remove it, also delete the delimited abstract sentence and the
  delimited sentence in §1.5; nothing else refers to it.
- Numerics: §8 and §7.6, labelled as evidence only. code/ holds the scripts, the commands (run_all.sh) and the outputs (out_*.txt).
  The two-terminal clique–path graph is described as having Tr(𝒢), t_B of order n², i.e. not an n⁴ instance.
- The conjecture of Amir–Nazarov–Peres remains open for every p > 2 (stated in the abstract, §1.3 and §9).
- Status: Section 7 (T2, T4, F3) verified by the level-2 blind reconstruction (targets/lp-boundary/AUDIT.md); two independent paper audits running.
  (targets/lp-boundary/blind_reconstruction_2.md reports T2, T4 (level 2) and F3a, F3b (level 1) VALID; AUDIT.md does not record
  this yet.)
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 06:22 PT; l. 437 and l. 48: the bound 4n³D·LK and the removal of the log in GPZ Thm 1.3(b)
  come from Theorem A plus the trace bound of Corollary 7.13, not from Theorem A alone or 'the energy method'). Paper audit 2: running.

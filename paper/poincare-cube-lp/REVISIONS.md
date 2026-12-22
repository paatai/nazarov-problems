# Revisions — paper/poincare-cube-lp

## Version 1, revision 1 (2026-12-09 07:31 PT, coordinator)
Merged the required fixes of `AUDIT_paper_1.md` (R1–R2) and `AUDIT_paper_2.md` (R1–R4), with their exact texts:
- Table 2, row p = 1: 0.31830 (= 1/π rounded down) in the column 2^{−1/p}·2/π (audit 1 R1 = audit 2 R1).
- §5.3: the free levels of the certificate function described exactly (audit 1 R2).
- §1.2: Davis' lower estimate for stopping times with ‖τ^{1/2}‖_q < ∞ (audit 2 R2).
- §7.1: 0.11877… (audit 2 R3).
- After Theorem B: 'the infimum of the admissible p_n depends on n' (audit 2 R4).
No other change. Clean build, 14 pp.

(Version 2 and its revision 1, 10 December 2026, are described in `STATUS.md`.)

## Version 2.1 (22:45 PT, 21 December 2026): status of the case p = 1

Reason: the paper called κ₁ = √(2/π) a widely believed equality and said that the sharp constant at p = 1 for real-valued f is not known. It is known since October 2026, and the proof has been checked
independently by two readers of this project, without a gap (sheet N206; `catalog/recheck/sweep2_G.md`, block N206; `catalog/recheck/second_check_N206.md`). Four places of `main.tex` differ from version 2.

1. §1.2, "Upper bounds".
   - Old: "so $\frac2\pi\le\kappa_1\le\sqrt{2/\pi}$, and it is widely believed that $\kappa_1=\sqrt{2/\pi}$ \cite[\S3.5.1]{INV18}."
   - New: "so $\frac2\pi\le\kappa_1\le\sqrt{2/\pi}$, and it was widely believed that $\kappa_1=\sqrt{2/\pi}$ \cite[\S3.5.1]{INV18}. This has been proved since, in two preprints of 2026, by Tomar \cite{Tom26} and, independently, by Han and Wang \cite[Corollary~6.1]{HW26}."
2. §1.2, "Boolean functions", last sentence.
   - Old: "for real-valued $f$ the sharp constant at $p=1$ is not known."
   - New: "for real-valued $f$ the sharp constant at $p=1$ is $\sqrt{2/\pi}$ (see above)."
3. Bibliography: new entries [HW26] and [Tom26], in the form used in `paper/cube-poincare-duality`.
4. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed. The lower bound κ₁ = T₁ ≥ 2/π in (1.3) and in Table 2 stays correct.
Not changed: the paper still states Problem 1.10 as open (abstract, §1.6, §9). It has been answered since by Theorem 1 of `paper/cube-poincare-duality`, which says so.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references; the eight underfull lines in the file list of §10 are those of version 2. 21 pages, metadata unchanged.
md5: `main.tex` cf47b0ab7aee2e222db0730f8a9303c8, `main.pdf` 7b46b3aeaecbc64b7099f16166f6e102.

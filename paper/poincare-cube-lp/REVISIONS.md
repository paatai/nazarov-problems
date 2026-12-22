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

## Version 2.2 (23:08 PT, 21 December 2026): Problem 1.10 has been answered

Reason: Problem 1.10 (is $\sup_np_n<2$?) is answered by Theorem 1 of `paper/cube-poincare-duality` (N205, N207): yes, with $p_0=\frac43$. So the answers to (Q1) and (Q2) are negative. Places of `main.tex` that differ from version 2.1:

1. Abstract.
   - Old: "Whether $\kappa_p=1$ for $p$ near $2$, uniformly in the dimension, remains open; it would show that $s_{p'}$ is not sharp near $p=2$, not even to first order."
   - New: "Whether $\kappa_p=1$ for $p$ near $2$, uniformly in the dimension, is left open here. A companion paper has proved since that $\kappa_p=1$ for $\frac43\le p\le2$; so $s_{p'}$ is not sharp near $p=2$, not even to first order (see the note in \S\ref{sec:open-intro})."
2. §1.6: new paragraph "Note added in version 2.2" at the end (Problem 1.10, (Q1), (Q2), $\kappa_p>s_{p'}$ for every $p\in(1,2)$; open: $1<p<\frac43$).
3. §9: new paragraph "Note added in version 2.2" at the beginning (the discussion is that of version 2; for Problem 9.1 now $p_G\le\frac43$ and $p_G\le\frac87$).
4. Bibliography: new entries [CPD26] (the companion paper) and [N205] (problem sheet, item (viii)).

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references; the eight underfull lines in the file list of §10 are those of version 2. 22 pages, metadata unchanged.
md5: `main.tex` 77307757927cd193647b7a3a2926a38d, `main.pdf` 93c6bb43e6381ff7fc12255327690ece.

Curated by Paata Ivanisvili

# Revisions — paper/cube-poincare-duality

Version 1 (FINAL since 16:27 PT, 21 December 2026) and the fixes of its two paper audits are described in `STATUS.md`.

## Version 1.1 (22:45 PT, 21 December 2026): status of the case p = 1

Reason: the paper said that T₁ = √(2/π) is claimed in two unrefereed preprints. The proof has been checked since, independently by two readers of this project, without a gap
(sheet N206; `catalog/recheck/sweep2_G.md`, block N206; `catalog/recheck/second_check_N206.md`). Two places of `main.tex` differ from version 1.

1. §1.2, paragraph on p = 1.
   - Old: "Two unrefereed preprints of 2026 claim $T_1=\sqrt{2/\pi}$ \cite{HW,Tom}."
   - New: "In two preprints of 2026, Tomar \cite{Tom} and, independently, Han and Wang \cite{HW} proved that $T_1=\sqrt{2/\pi}$."
2. Remark 7.2, last paragraph.
   - Old: "The unrefereed preprint \cite[Theorem~2.4 and Corollary~6.1]{HW} claims that $\sqrt{\pi/2}$ is the best constant that does not depend on $n$. With this constant the proof of part~(b) would give $c_p\ge(2/\pi)^{(4-3p)/2}$."
   - New: "The best constant that does not depend on $n$ is $\sqrt{\pi/2}$; this is proved in the preprints \cite[Appendix~A of version~4]{Tom} and \cite[Theorem~2.4 and Corollary~6.1]{HW}. With this constant the proof of part~(b) gives $c_p\ge(2/\pi)^{(4-3p)/2}$."

No theorem, proof or number changed. The bibliography is unchanged, because it already had both preprints. Proposition 1.3(b), $c_p\ge(2/\pi)^{4-3p}$, stays as it is: it does not use the preprints.
All other sentences on p = 1 stay correct. Opened for this version: Appendix A of [Tom] (version 4, 28 November 2026), Theorem 2.4 and Corollary 6.1 of [HW].
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no over- or underfull boxes, no undefined references. 18 pages, metadata unchanged.
md5: `main.tex` 86074e1c28e175bbfbba13ecfbab112a, `main.pdf` 8e1dddab3ad93f8a41ccfc5f9b4c77f0.

# Revisions — paper/polymer-tails

## Round 1 (2026-12-07 10:56 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/pt_before_rev.tex (md5 76e179850c66a64cc521dd50045157db); after: `main.tex` md5
b0efa6cd8d493dcb0d84bb5a74190dd0, `main.pdf` md5 c53398fd180bec042ff5278feba535e1 (16 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 = audit 2 R1 (required) | Remark 4.3, first sentence | "Suppose that $\xi$ is non-degenerate, that $\la e^{\beta'\xi}\ra<\infty$ for all $\beta'\ge0$, as in \cite{JL25}, and that weak disorder holds." (for constant ξ, p* = ∞) |
| Audit 1 R2 ⊇ audit 2 R2 (required) | Remark 5.7, first sentence | audit 1's sentence verbatim: "Apart from the boundedness of the coordinates required by Lemma~\ref{lem:T}, the lower bound $w\ge e^{-D}$ is used only in the spreading step of Lemma~\ref{lem:spread} and in the short-horizon case of the proof of Theorem~\ref{thm:upper}, and it cannot be dropped." (contains audit 2's insertion) |
| Audit 1 O3 = audit 2 O4 (optional) | Lemma 5.5 | "process with deterministic initial value $\Delta_{t_0}$ and independent increments" |
| Audit 1 O5, O6, O10 (optional) | §1.6; §1.4; Remark 3.3 | "from time $m$ on"; "For finite horizons $T\to\infty$,"; "which is $O(\beta^{-1-d/2})$" |
| Audit 2 O7 (optional) | §1.4 | "\cite[Corollary~1(ii)]{BA09}" |
| Audit 1 O11 | `STATUS.md` | the seven citations marked "not re-read" are now checked by both paper audits |

Not applied (optional): audit 1 O1 = audit 2 O3 (renaming κ), O2, O4 (abstract), O7, O8, O9; audit 2 O1, O2 (string not found verbatim), O5, O6.
Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 16 pp.; metadata unchanged.

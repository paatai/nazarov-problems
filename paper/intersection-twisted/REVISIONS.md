# Revisions — paper/intersection-twisted

## Round 1 (2026-12-07 13:48 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/it_before_rev.tex (md5 da5cab24dce18c56687516e10a87f974); after: `main.tex` md5
05e1ad4a885cb1689849e60426471ca5, `main.pdf` md5 7029196e8948cb6dff99e65a435322b5 (17 pp.).

| Request | Location | Change |
|---|---|---|
| R1 (both audits; required) | bibliography [FNRZ10] | arXiv title "The behavior of iterations of the intersection body operator in a small neighborhood of the unit ball" |
| Audit 1 R2 (required) | Remark 3.3, "The chain" | "the paragraph on null sets gives" |
| Audit 1 R3 + audit 2 R2 (required; merged) | §1.3; `STATUS.md` Prop. 4.1 row | Lin's Thm 1.2 covers T = c·Id for every period (applied to I^{2m}K = c′K); for general T it is the first step of the proof of Theorem A |
| Audit 2 R3 (required) | §1.3 | "Before \cite{Lin26} appeared, Spektor wrote that"; "In view of \cite{Lin26} and \cite{MSY25}, Theorem~A should nevertheless be regarded as a short consequence of known results." |
| Audit 2 R4 (= audit 1 R4; required; audit 2's grid-robust text) | §8.2 | the distances: below 2.3 from j = 9 (first orbit) and from j = 11 (second orbit), still above 5 at j = 9, 10 |
| Audit 2 R5 (required) | §8.2 | discretization caveat for r = 0.03 (24000-colatitude grid: second orbit, j ≥ 7, β up to 1.6%, d_BM up to 8.3%) |
| Audit 1 R5 (required) | abstract | "We observe that it does, also without the symmetry assumption, so that the class of the ball is the only fixed and the only periodic point, …" |
| Audit 2 R6 (required) | abstract | "that $I^2K=cRK$ with $c>0$ and $R$ orthogonal forces $RK=K$, in every dimension $n\ge2$" |
| Optional: audit 2 O1 (= audit 1 O2), O2, O4, O5; audit 1 O3, O5; audit 1 O6 + audit 2 O3 (merged) | abstract; §8.1; §1.3; after Prop. 4.1; §1; proof of Prop. 4.3(b); after Lemma 2.9 | "the $\GL(n)$-invariant quantity"; "three smooth bumps"; [LZ97, Prop. 2.7]; I²K = cRK wording; "its first nine iterates"; the converse in (a) applies to every A′; FNRZ's decay order k^{−(d−2)/2} and why it does not affect FNRZ's Theorem 1 |

Not applied (optional): audit 1 O1 / audit 2 O6 (pdfsuppressptexinfo), audit 1 O4 ("is open." matched twice), audit 2 O7 (grid-size parameter in
the script). Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 17 pp.; metadata unchanged.

## Round 2 (2026-12-07 14:06 PT), after the round-1 re-reviews (both auditors: the same single remaining change, then PASS)
`main.tex` md5 9ff3bba6f201b48f6cffbd5fca9c375e, `main.pdf` md5 923ff9a453333b5b4c845c3a9c8cdacd (17 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 and audit 2 re-reviews (identical, required) | §1.3 | "applied to $I^{2m}K=c'K$" → "applied to $I^{2r}K=c'K$" (m is also Lin's index n − 1; r is the period of the previous paragraph) |


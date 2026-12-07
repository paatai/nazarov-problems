# Revisions — paper/convex-body-domination

## Round 1 (2026-12-07 09:27 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/cbdp_main_before_rev.tex; after: `main.tex` md5 7399bcb54493054971371d3d35ab56a2, `main.pdf` md5
02aa9a1c64d0e201aea9bad835a2ab74 (17 pp.). Line numbers refer to the audited version.

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 + audit 2 R2 (required) | Remark 4.11, l. 556 | "some functions $f_k,g_k\colon\R\to\{-1,0,1\}$, vanishing outside $[0,1)$, with (S1)--(S4)" |
| Audit 1 R2 + audit 2 R4 + audit 2 O1 (required) | abstract l. 51; l. 157; §6.2(3) l. 788 | scope r, s ∈ [1,2]: abstract "For $(r,s)$ sparse forms with $1/r+1/s>1$ … $O(n^{1+1/r+1/s})$" and "Hence, for such $r,s$, the exponent … convex body $(r,s)$ sparse forms is at least $1$"; l. 157 "for $r,s\in[1,2]$ with $1/r+1/s>1$, any implication …; in particular, for these $r,s$ the exponent"; l. 788 "the known loss is at most of order $n^{1+1/r+1/s}$ [LL, Thm A], and for $r,s\in[1,2]$ a loss of order at least $n$ is necessary …; for $r>2$ or $s>2$ we have no lower bound" |
| Audit 2 R1 (required) | §1.3 item 1, l. 119 | "the factor $Cd^2$ in the penultimate display of that proof" |
| Audit 2 R3 (required; option (b)) + O2 | §1.3 item 3, l. 121 | "answered (Q-form) in the affirmative for $1/r+1/s>1$"; "In our notation, for $T\in\{\Sib,H\}$ this gives $\gamma^{r,s}_n(T)\lesssim_{d,r,s}n^{1+1/r+1/s}$ (Remark …)" (the claim for general real forms removed) |
| Audit 2 O3 | l. 67, l. 107 | "The quoted passage leaves open whether …"; "In this language the quoted passage leads to the following questions." |
| Audit 2 O4 | §5.3, l. 726 | "(as in the proof of [Ler16, Theorem 3.1])" |
| Audit 2 O5 | §5.4, l. 745 | justification of exchanging the sums over $\mathcal P_i$ with the integral (disjoint supports; $\sum\|T(f1_{3P})\|_2^2\le3^d\|T\|^2\|f\|_\infty^2\|R\|$) |
| Audit 2 O6 | §1.3 item 2, l. 120 | Hytönen's hypothesis: "required for every disjoint family of cubes covering the exceptional cubes" |
| Audit 1 O7 | Remark 4.10 | the two parity parts are bounded on $L^2$ with norm $\le\frac12$ (the $T_K$ act on mutually orthogonal spaces) |
| Audit 1 O1 = audit 2 O8 | `code/check_constants.py` docstring | "Theorems 1.6 and 1.7" (output unchanged) |
| Audit 2 O7 | `STATUS.md` | "penultimate display" (two places); the exponent range: lower bound 1 only for r, s ∈ [1,2] |

Not applied (optional): audit 1 O2 (covered by audit 2 O1), O3 (covered by audit 2 O3), O4 (covered by audit 2 O6), O5 (not needed after R3(b)),
O6 (cosmetic), O8 (Cotlar positive part). Build: three pdflatex passes, 0 warnings, no over/underfull boxes; metadata unchanged.

# Revisions — paper/rough-burgers

## Round 1 (2026-12-07 08:11 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/rbp_main_before_rev.tex; after: `main.tex` md5 87c6befd1bd1d5ab6cb8d255850fbe0d, `main.pdf` md5
a551343778518a9202aa30bf12eb61cb (18 pp.). Line numbers refer to the audited version.

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 + audit 2 R2 (required) | §1.4, l. 221 | "a heuristic computation (Remark~\ref{rem:heuristic}) indicates that a stationary jump discontinuity must have infinite one-sided limits, and by Theorem~\ref{thm:stationary} non-constant stationary solutions in $L^2$ are unbounded" |
| Audit 1 R2 (required; = audit 2 O2) | §1.1, l. 56 | journal numbering: "(79), (85) and (95)--(97) … are numbered (80), (86) and (96)--(98)" |
| Audit 2 R1 (required; = audit 1 O3) | Remark 4.2(i), l. 505 | "All members $u^{t_0}$ with $t_0>0$ are excluded … They are also excluded by the energy class" (u⁰ = u_KNS lies in 𝒲^b_p and ℰ) |
| Audit 1 O2 | §1.4, l. 219 | "they checked the equation formally for $x\ne0$ [JD, Section V]" |
| Audit 1 O4 | §8, l. 706 | "the conditional uniqueness theorem stated in Section …" |
| Audit 1 O5 = audit 2 O6 | preamble | `\pdfsuppressptexinfo=-1` as the first line |
| Audit 2 O1 | abstract | "within uniform distance less than $2$ of a function of time" |
| Audit 2 O3 | bibliography [JD08] | "(equation and section numbers cited from the arXiv version)" |
| Audit 2 O4 + O9 | Remark 8.2, l. 695 | "Here $\|v(t)\|_\infty\le\|v\|_{L^\infty(\T\times(0,T))}$ for every $t$, by the continuity of $v$ in $L^1$. Lemma M assumes continuity in $L^1$, which we cannot derive from the definition for bounded distributional solutions (the definition gives weak continuity in $L^2$ after correction on a null set of times); …" |
| Audit 2 O5 | after Corollary 6.2, l. 602 | "since $\osc S(t)u_0\le\delta_0$ by (P4) and every sequence …" |
| Audit 2 O7 | abstract | "$U(x)=\frac2\pi\log\tan\frac{\pi x}2$, $0<x<1$, which appears at a formal level in flame-front theory, lies in every …" |
| Audit 2 O8 | §1.4, l. 221; §8, l. 706 | "For $\lambda>1$ bounded weak solutions are unique [DGV] (see the introduction of [AA])" (twice) |

Not applied: audit 1 O1 (mean-zero remark in the abstract; the introduction already says it). Code unchanged. Build: three pdflatex passes,
0 warnings, no over/underfull boxes; metadata unchanged.

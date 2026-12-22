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

## Round 2 (2026-12-07 09:45 PT), after re-review round 1 (audit 1 RR1, audit 2 RR1)
Source before the round saved as /tmp/cbdp_main_before_rr1.tex (md5 7399bcb54493054971371d3d35ab56a2); after: `main.tex` md5
938d226945c3044f04b535c8f7ddae98, `main.pdf` md5 de5e44374794e3e5aaf6cf968269f818 (17 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 RR1, option (a) (required) | Remark 4.12, end | the "Third, …" paragraph proposed by audit 1, verbatim: the bound of [LL, Theorem A] holds for every real form (four real pairs, Lemma 2.2, [LoN, (2.1)], then the second part of the remark), giving $\gamma^{r,s}_n(\Lambda)\lesssim_{d,r,s}n^{1+1/r+1/s}\gamma^{r,s}_1(\Lambda)$ |
| Audit 1 RR1(a) + audit 2 RR1 (required; merged) | §1.3 item 3, l. 121 | "In our notation this gives $\gamma^{r,s}_n(\Lambda)\lesssim_{d,r,s}n^{1+1/r+1/s}\gamma^{r,s}_1(\Lambda)$ for every real form $\Lambda$, and $\gamma^{r,s}_n(T)\lesssim_{r,s}n^{1+1/r+1/s}$ for $T\in\{\Sib,H\}$, the sibling Haar shift and the Hilbert transform of Theorem~\ref{t:intro-forms} below (Remark~\ref{r:complex})." (audit 1's general statement; audit 2's naming of 𝖲 and H before first use and its subscript $r,s$ for these operators on ℝ) |

With RR1(a), the abstract (l. 51) and §6.2(3) (l. 788) are justified as written (audit 1). Correction to Round 1: the note "O5 (not needed
after R3(b))" was wrong; the real-form issue is now settled by RR1(a). Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 17 pp.;
metadata unchanged (Author "Curated by Paata Ivanisvili", empty Creator/Producer).

Re-reviews round 2 (2026-12-07 09:51 PT): audit 1 PASS, audit 2 PASS. Change-log fix (audit 2): the sparse-sum lemma used in the Round 2 paragraph is Lemma 2.2 (was written "Lemma 2.4" above; corrected).

## Version 1.1 (23:08 PT, 21 December 2026): the pointwise question has been answered

Reason: version 2 of the preprint of Laukkarinen and Lorist (arXiv:2608.24802v2, 10 December 2026) answers (Q-pw) and gives a linear dependence on n (sheet N032; `catalog/recheck/second_check_N032.md`; `targets/scalar-to-convex-body/AUDIT.md`). Places of `main.tex` that differ from version 1 (the final text of 7 December 2026):

1. Abstract.
   - Old: "... was proved by Laukkarinen and Lorist with a constant $O(n^{1+1/r+1/s})$. We study"; "... grow like $n$ up to a logarithm."
   - New: "... with a constant $O(n^{1+1/r+1/s})$; after this paper was written they proved it for these forms and pointwise with constants $O(n)$, which answers the question. We study"; "... grow like $n$ up to a logarithm; by the later result the logarithm is not needed."
2. §1.3, end.
   - Old: "As far as we know, (Q-pw) is open, and the growth rates in (Q-rate) have not been determined."
   - New: "When this paper was written, (Q-pw) was open as far as we knew, and the growth rates in (Q-rate) had not been determined.", followed by the new paragraph "Note added in version 1.1" (what version 2 of the preprint proves; still not settled: the order of $\gamma^{\rm pw}_n(H)$ between $\sqrt n$ and $n$). The subsection has a label now.
3. §6.1, first sentence.
   - Old: "Question (Q-pw) remains open. The proof of Theorem~\ref{t:intro-czo-pw} isolates what is needed."
   - New: "Question (Q-pw) was open when this paper was written; it has been answered since in the affirmative \cite[version~2, Theorem~A]{LL}, by a different method (see the note in \S\ref{ss:known}). The proof of Theorem~\ref{t:intro-czo-pw} isolates what is needed for the approach of this paper."
4. §6.2: to the question "Is the logarithm necessary?" the answer "(No, by version~2 of \cite{LL}; see the note in \S\ref{ss:known}.)" is added; to "Is the optimal exponent equal to $1$?" the answer "(Yes, by version~2 of \cite{LL}, Theorem~A(i) and Remark~4.6, for each fixed sparseness parameter.)".
5. Bibliography: [LL26] names both versions; the numbers of statements refer to version 1, unless version 2 is named.
6. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references. 17 pages, metadata unchanged.
md5: `main.tex` db902b9f2f096aa937f5e114800db33b, `main.pdf` b9e04681fd1534a71e0aeafcf34d5258.

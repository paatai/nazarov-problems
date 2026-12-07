# Revisions — paper/haar-lp-two-weight

## Round 1 (2026-12-07 06:16 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round: md5 94153950… (saved as /tmp/hlp_main_before_rev.tex); after: `main.tex` md5 4ba251285e303b0e294b368172d04d6a,
`main.pdf` md5 427405a6f1a2b0f6c857443b26f1221b (16 pp.). Line numbers refer to the audited version.

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 = audit 2 R4 (required) | bibliography [NTV97], l. 765 | title without the leading "The" (arXiv title) |
| Audit 1 R2 (required; = audit 2 O6) | §1.1, l. 66 | "(Section~10, ``Concluding remarks'', item~1, p.~35 of arXiv:math/9711209v1) they wrote:" |
| Audit 2 R1 (required; hostile C fix F1) | proof of Lemma 7.1, l. 546 | $W_{I_\pm}=W_I(1\mp\frac12r^w_I)$, $V_{I_\pm}-V_I=\mp\frac12\Delta_Iv$, $P(I_\pm\,\|\,I)=\frac12(1\mp\frac12r^w_I)$ (convention $\Delta_If=\langle f\rangle_{I_-}-\langle f\rangle_{I_+}$) |
| Audit 2 R2 (required) | proof of Lemma 8.2, l. 642 | $V_{I_\pm}=V_I(1\mp x_I)$, $W_{I_\pm}=W_I(1\mp y_I)$ |
| Audit 2 R3 (required) | abstract, l. 47 | "with two estimates, new as far as we can tell, showing that …" |
| Audit 1 O1 | Remark 2.1, l. 193 | "Conversely, if $\sigma',\sigma''$ agree with $\sigma$ on $\cA$ and equal $+1$ and $-1$, respectively, on $\cD\setminus\cA$, the identity …" |
| Audit 1 O2 | l. 106 | "(B1) is condition~(1) of [NTV97, Theorem 0.2], and (B2)–(B5) are the remaining conditions of [NTV97, Theorems 0.2 and 0.3] multiplied by \|J\|" |
| Audit 1 O3 | §9, l. 694 | "This is a quantitative form of …" |
| Audit 1 O4 | l. 239 | "for general $t$ it was proved in [LSU]" |
| Audit 1 O5 | §10, question 4, l. 722 | "scalar testing is reported not to suffice (Nazarov's unpublished example, as reported in [Vu16])" |
| Audit 2 O1 | §1.4(a), l. 171 | "which the introduction of [NTV99] (p. 911) calls the main result of the paper"; "write that they are ``quite sure that in general the answer is negative''" |
| Audit 2 O2 | §1.4(a), l. 171; §10, question 2, l. 720 | "unbounded or not bounded away from $0$" (twice) |
| Audit 2 O3 | Remark 10.1, l. 701 | "(there with untruncated operators; see Remark~\ref{r:trunc})" |
| Audit 2 O4 | Remark 8.4, l. 674 | "a packing estimate for the stopping intervals from (B1) and (MS)" |
| Audit 2 O5 | Remark 10.2 | bounds of a written $0<m\le a_I\le M<\infty$; conclusion $\NN^a\le\frac{C(p)}{c(p)}\frac Mm((C^a_{A1})^{1/p}+(C^a_{A2})^{1/p'})$ with $c(p),C(p)$ as in Theorem 1.1; "bounded above and bounded away from $0$ … depending on $p$ and $M/m$" |

Not applied (optional, low priority): audit 1 O6 (Σ₂ constant 4√2 → 2 via Lemma 7.2 with t = 2; the stated constant is correct), audit 1 O7
(additional citation of [Vu17, Corollary 5.3]).
Code unchanged (`code/check_lemmas.py`). Build: three pdflatex passes, 0 warnings; metadata unchanged.

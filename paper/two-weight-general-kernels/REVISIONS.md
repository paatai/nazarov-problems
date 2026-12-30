Curated by Paata Ivanisvili

# Revisions of paper/two-weight-general-kernels

**Version 1.01, 30 December 2026, 09:40 PT.** One dated note before the Acknowledgments and one bibliography item, [IT]; nothing else has changed. `main.tex` md5 5b88cbd2829e6d1ded0ae97af5cac4ec.

**Version 1.0 (final), 30 December 2026, 02:42 PT.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). `main.tex` md5 8c037c5ac39458a3b2780195da5dcbbd. All theorems, lemmas and propositions are unchanged, and so are all numbers of statements and equations (139 labels compared). One formula was false and is corrected: the first inequality in (1.6) needs the factor 1/2 (changes 3 and 14); it is used only up to constants. The other changes are credits, short additions and one new reference, [Sa22].

**Version 0.91 (draft), 30 December 2026, 00:12 PT.** Credits and one reference, [QL]. `main.tex` md5 3cba0d8b09abbad214d9b5705bc10694, 27 pages. Object of both audits.

**Version 0.9 (draft), 29 December 2026, 22:39 PT.** First version. `main.tex` md5 2efc7f0cb94f2cdb70c06e4a1a21fe4c.

## Where the two reports differ

1. *(1.6) (changes 3 and 14).* Audit 2 calls all statements true as printed; audit 1 has a counterexample to the first inequality. It was checked again in the merge, by hand and with `code_audit1/check_constant_1_6.py`.
2. *The word "independent" (changes 1 and 4).* Both reports object; the texts of audit 2 are used, because they say what is taken over and what is different.
3. *Section 1.7, general kernels (changes 5 and 6).* The two sentences of audit 2 on the preprints, then the sentence of audit 1 on [RSW]. On the T1 theorems for doubling measures the text of audit 2, which contains what audit 1 asks for.
4. *Section 1.7, Muckenhoupt conditions (changes 7 and 8).* One change of each report; they do not overlap.

Written by the merger: in change 6 the theorem number of [Sa22] (compared with arXiv:1906.05602v10) and the last words of the paragraph (audit 2, optional 1, gives no text); in change 10 the words "of the main part of" (the first case of the proof is as in [LSVW]); the sentences of changes 12 and 15 (audit 2, optional 4 and 3, gives no text). The places in [LSVW], [LSSW], [Sa19], [Sa22], [Sa26] and [RSW] that the new sentences quote were opened again.

**Not applied:** audit 1, optional O2, a remark that Theorem 1.2 also holds for sharp truncations. It is an additional statement, and only auditor 1 derived it.

## All changes of main.tex, old and new text

**1. Abstract, line 55; page 1 of version 1.0** (audit 1, change 4; audit 2, change 1; minor). Reason: "independent" contradicts Section 1.8 (text of audit 2). Old:
```latex
Our proof is independent of theirs.
```
New:
```latex
We give another complete proof; it takes several ideas from theirs, but it treats the large cubes and the common point masses in a different way.
```

**2. Section 1.1, line 66; page 1 of version 1.0** (audit 1, optional O1; optional (credit)). Reason: the general T1 conjecture is named. Old:
```latex
call it the ``original (still open) question about two weight estimates for the singular integral operators''. In this paper
```
New:
```latex
call it the ``original (still open) question about two weight estimates for the singular integral operators''. Lacey, Sawyer and Uriarte-Tuero conjectured in \cite[Conjecture~1.17]{LSU} that for all standard singular integral operators and all $1<p<\infty$ the boundedness is equivalent to an $A_p$ condition together with the two tests on indicators of cubes; for $p\ne2$ this is false \cite{AST25}, and for one Riesz transform the $A_2$ condition is not necessary \cite[Remark~1]{SSU14}. In this paper
```

**3. Section 1.2, (1.6), line 95; page 2 of version 1.0** (audit 1, change 1; minor (constant)). Reason: the first inequality was false without the factor 1/2: the suprema over (a,b) are separate in 𝔗 and joint in 𝓑₀ (counterexample in audit 1). Old:
```latex
\fT\le\cB_0\le\cB_d\le(1+\sqrt m)\,\fN .
```
New:
```latex
\tfrac12\fT\le\cB_0\le\cB_d\le(1+\sqrt m)\,\fN .
```

**4. Section 1.3, after Theorem 1.1, line 107; page 2 of version 1.0** (audit 2, change 1; minor). Reason: as 1. Old:
```latex
We give a different proof, which does not use that paper; see Section~\ref{ss:ideas}.
```
New:
```latex
We give a different and complete proof. It does not rely on results of that paper, but it takes several ideas from it; see Section~\ref{ss:ideas}.
```

**5. Section 1.7, general kernels, line 179; page 4 of version 1.0** (audit 2, change 5; audit 1, change 2a; minor and cosmetic (credit)). Reason: credits: second preprint, fractional Riesz transforms, earlier proposal of tests on polynomials. Old:
```latex
Its consequences for kernels other than the Riesz transforms are not stated there. On the line,
```
New:
```latex
The same theorem is \cite[Theorem~5.1]{LSSW2}. Consequences for kernels other than the Riesz transforms and their fractional versions are not stated in these papers, except for \cite[Corollary~5.5]{LSSW2}; see below. Tests on polynomials, with the norm of $p\one_Q$ on the right-hand side, were proposed earlier by Rahm, Sawyer and Wick, who conjectured for $n=1$ that such tests, with the output restricted to $Q$, together with an $A_2$ condition and an energy condition of higher order imply the boundedness \cite[Conjecture~16]{RSW}. On the line,
```

**6. Section 1.7, general kernels, line 179; page 4 of version 1.0** (audit 1, change 3; audit 2, change 3 and optional 1; minor and optional (credit)). Reason: credits: two earlier T1 theorems for doubling measures; what is new in Theorem 1.2(c). Old:
```latex
The passage from polynomials to indicators for doubling measures is due to Sawyer \cite{S19}. As far as we know, Theorem~\ref{thm:char}(a), part (b) without $A_2$ conditions for kernels that are not gradient elliptic, and the proof of (c) are new.
```
New:
```latex
Under additional assumptions such $T1$ theorems are due to Sawyer: for doubling measures of which one is an $A_\infty$ weight, if the operator is bounded on $L^2(dx)$ \cite[Theorem~6]{S19}, and for comparable doubling measures with a bilinear test in addition to the tests on cubes \cite[Theorem~7]{S22}. The passage from polynomials to indicators for doubling measures is also due to him \cite[Theorem~3]{S19}. As far as we know, Theorem~\ref{thm:char}(a), part (b) without $A_2$ conditions for kernels that are not gradient elliptic, and the proof of (c) without the additional assumptions in \cite{S19,S22} are new.
```

**7. Section 1.7, Muckenhoupt conditions, line 181; page 4 of version 1.0** (audit 1, optional O3; optional (credit)). Reason: what the sources prove; one source more. Old:
```latex
see also \cite[Lemma~37]{SW2} and \cite[Theorem~4]{ALS} for global tests and doubling measures.
```
New:
```latex
for doubling measures see also \cite[Lemma~37]{SW2} (global tests), \cite[Lemma~10]{AST23} (norm inequality) and \cite[Theorem~4]{ALS} (global tests on Haar functions, gradient elliptic kernels).
```

**8. Section 1.7, Muckenhoupt conditions, line 181; page 4 of version 1.0** (audit 2, change 6; cosmetic (credit)). Reason: reason for the restriction to n ≥ 2. Old:
```latex
New, as far as we know, are Theorem~\ref{thm:local}(i) for general non-degenerate kernels in dimension $n\ge2$,
```
New:
```latex
For $n=1$ and real-valued non-degenerate kernels the proof of \cite[Lemma~3]{S26} applies as well, since it uses only the size and the constant sign of the kernel on each side of the diagonal. New, as far as we know, are Theorem~\ref{thm:local}(i) for general non-degenerate kernels in dimension $n\ge2$,
```

**9. Section 1.8, line 188; page 5 of version 1.0** (audit 1, change 2b; minor (credit)). Reason: credit. Old:
```latex
This has two consequences, which were observed in \cite{LSVW}: the tails
```
New:
```latex
This has two consequences, which were observed in \cite{LSVW}, the second one already in \cite[Section~4]{RSW}: the tails
```

**10. Section 2, line 204; page 5–6 of version 1.0** (audit 2, change 2; minor (credit)). Reason: credit. Old:
```latex
In this section $\sigma$ and $w$ are positive locally finite measures, $\cA$ is defined by \eqref{eq:A2}, and $C$ depends only on $n$. For a cube $Q$ let
```
New:
```latex
In this section $\sigma$ and $w$ are positive locally finite measures, $\cA$ is defined by \eqref{eq:A2}, and $C$ depends only on $n$. Lemma~\ref{lem:pairs}(a), Lemma~\ref{lem:onescale} and Lemma~\ref{lem:hardy} are in \cite[(2.1), (2.2) and Lemma~2.2]{LSVW}. We give complete proofs; those of Lemma~\ref{lem:pairs}(a) and of the main part of Lemma~\ref{lem:hardy} are different from the ones there. For a cube $Q$ let
```

**11. Section 4.2, line 411; page 10 of version 1.0** (audit 1, optional O4; cosmetic). Reason: continuous functions that vanish outside K₀ need not be dense if μ(∂K₀) > 0. Old:
```latex
for a continuous $f$ compare with the function that is $f(c_P)$ on $P^\mu$ and $f(t)$ on $\{t\}$; and these $f$ are dense.
```
New:
```latex
for a continuous $f$ with compact support in $\{\dist(x,K_0)<\frac L8\}$ compare with the function that is $f(c_P)$ on $P^\mu$ and $f(t)$ on $\{t\}$; every $f$ that vanishes outside $K_0$ is a limit of such functions.
```

**12. Section 5.2, after the proof of Lemma 5.1, line 561; page 13 of version 1.0** (audit 2, optional 4; optional). Reason: sharpness; derived by auditor 2 and again by the merger. Old:
```latex
The next fact is a device of Culiuc and Treil \cite{CT}.
```
New:
```latex
The constant $1$ in Lemma~\ref{lem:square} is sharp: if $P_0=X_0$ and $\varphi=\one_{X_0}p_c$, then $g_P=c$ for all $P$, and the sum is $\hat m_{X_0}[c]=\norm\varphi_\mu^2$. The next fact is a device of Culiuc and Treil \cite{CT}.
```

**13. Section 7.1, heading, line 780; page 17 of version 1.0** (audit 1, optional O5; cosmetic). Reason: PDF bookmark. Old:
```latex
\subsection{Proof of \eqref{eq:goal}}
```
New:
```latex
\subsection{Proof of \texorpdfstring{\eqref{eq:goal}}{(4.1)}}
```

**14. Section 8, line 815; page 18 of version 1.0** (audit 1, change 1; minor (constant)). Reason: as 3. Old:
```latex
The upper bounds $\fT\le\cB_n\le(1+\sqrt m)\fN$ are contained in \eqref{eq:trivial}.
```
New:
```latex
The upper bounds $\frac12\fT\le\cB_n\le(1+\sqrt m)\fN$ are contained in \eqref{eq:trivial}.
```

**15. Section 9.2, before Lemma 9.3, line 1026; page 23 of version 1.0** (audit 2, optional 3; optional (credit)). Reason: credit. Old:
```latex
\begin{lemma}\label{lem:half}
```
New:
```latex
The passage to a subcube of half the side in the next lemma and its iteration in Proposition~\ref{prop:offdiag} also occur in \cite[Section~11.1]{LSVW} for the fractional Riesz transforms and $p=2$, with a different proof.

\begin{lemma}\label{lem:half}
```

**16. Section 9.3, (9.13), line 1079; page 24 of version 1.0** (audit 2, optional 2; optional). Reason: e_i = 0 on (−ℓ/2, ℓ/2], so |u_i| ≤ 1; derived by auditor 2 and again by the merger. Old:
```latex
\prod_iu_i(y_i)=\one_Q(y)+E(y),\qquad|E|\le2^n,\quad
```
New:
```latex
\prod_iu_i(y_i)=\one_Q(y)+E(y),\qquad|E|\le1,\quad
```

**17. Section 9.3, end of the proof of Theorem 1.3(i), line 1095; page 24 of version 1.0** (audit 2, change 4; minor (credit)). Reason: credit. Old:
```latex
Let $i_0=0$ and, as long as it exists, let $i_{q+1}$ be the least $i>i_q$ with $\sigma(Q_i)>2\sigma(Q_{i_q})$.
```
New:
```latex
We group the cubes $Q_i$ by the growth of $\sigma(Q_i)$, as in the proof of \cite[Lemma~2.1]{LSVW}. Let $i_0=0$ and, as long as it exists, let $i_{q+1}$ be the least $i>i_q$ with $\sigma(Q_i)>2\sigma(Q_{i_q})$.
```

**18. References, new entry before [Sa26]; page 27 of version 1.0** (audit 2, change 3; minor (credit)). Reason: new reference (data compared with Crossref and arXiv). Old:
```latex
\bibitem[Sa26]{S26}
```
New:
```latex
\bibitem[Sa22]{S22} E.~T. Sawyer, \emph{A $T1$ theorem for general Calder\'on--Zygmund operators with comparable doubling weights, and optimal cancellation conditions}, J. Anal. Math. \textbf{146} (2022), no.~1, 205--297, \doi{10.1007/s11854-022-0198-3}; arXiv:1906.05602v10 (theorem number as there).
\bibitem[Sa26]{S26}
```

**19. References, [SW25], line 1193; page 27 of version 1.0** (audit 1, optional O6; cosmetic). Reason: missing DOI. Old:
```latex
J. Geom. Anal. \textbf{35} (2025), 44; arXiv:2211.01920
```
New:
```latex
J. Geom. Anal. \textbf{35} (2025), 44, \doi{10.1007/s12220-024-01858-5}; arXiv:2211.01920
```

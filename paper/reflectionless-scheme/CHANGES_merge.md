Curated by Paata Ivanisvili

# Merge of the paper audits: reflectionless-scheme, version 1 (N051), 29 December 2026, 22:05 PT

Base: main.tex md5 5ccfaf8744e4fdb460d28be019e99a95 (branch, commit 217e6758b; still the newest version there at 21:58 PT). Result: md5 193efd048e95ab6dcb1426d00c5c78b6, 11 pages, no undefined reference, no overfull box.

## 1. Report 1

| Issue | Decision |
|---|---|
| 1 (minor): dependence of θ, M on the constants | DONE with the text of report 2, issue 4. Fix A (new Remark 6.3, gluing argument) DECLINED: the merge rules admit an optional strengthening only if both readings support it; report 2 has only a sketch, and nobody except the author of report 1 (who is also the merger) has checked the full text. Fix B DECLINED: it says something about a book that nobody opened |
| 2 (minor): semicontinuity in Section 6.4 | DONE, text of report 1 (it says that the infimum is r b_μ(x,r)) |
| 3 (minor): Section 1.2 | DONE: (a), (c) with the text of report 1, (b) with that of report 2 |
| 4 (minor): "almost flat at infinity" | DONE, contained in the text of report 2, issue 1; sheet: S3 below |
| 5 (minor): range in the companion paper | DONE |
| 6 (minor): quotation and claim | DONE: line 70 with the text of report 1, line 74 with that of report 2 |
| 7 (cosmetic): letter F | DONE, B_0 at 9 places |
| Optional 1: published version of Jaye–Nazarov 2019 | CHECKED: it has no sentence that weaker statements would suffice; no change |
| Optional 2: no explicit constants | DONE, same as report 2, C5 |
| Optional 3: Lemma 2.2 "for all large j" | DECLINED: not needed; Lemma 5.1 uses the lemma after dropping finitely many j |

## 2. Report 2

| Issue | Decision |
|---|---|
| 1 (minor): Tolsa's theorem, credits | DONE, three places. The merger compared arXiv:1310.0658 again (Theorems 1.1, 1.2, 2.4(b), Lemma 3.1, Section 3.1, Section 4): report 2 is right, report 1 had missed this |
| 2 (minor): Farag 2000 | DONE, three places. The merger read Theorem 4 in the article (AD-regular 1-sets in ℝⁿ, every equivalent metric) |
| 3 (minor): n = 1, d ≥ 3 | DONE, with one word changed: "Tolsa states the same as known" (not "the answer"), because no question precedes in the paragraph |
| 4 (minor): criterion of David and Semmes | DONE. The merger checked the remark on closed balls, but not Theorem 7.3 of the preprint (download refused) |
| 5 (minor): semicontinuity | DONE with the text of report 1, issue 2 |
| 6 (minor): title | DONE in the paper; sheet: S5 below. On the branch the old title occurs outside the paper folder only in the sheet N051 |
| 7 (minor): claim after the quotation | DONE |
| C1 to C5 (cosmetic) | DONE, all five; C3 was recomputed |
| S-1 to S-3 (sheet) | see Section 4: S1 to S4 |
| Optional 1: (F1) follows also from Theorem 1 | DECLINED: not needed; it would need the T(1) theorem and one more reference. The sheet says it already |
| Optional 2: constants from the qualitative criterion | DECLINED, see report 1, issue 1 |
| Optional 3: b_μ ≤ 2 | covered: "f(P,x,r) ≤ 2r for every plane P through x" in Section 6.4 |

## 3. One change that is in neither report

Section 1.5, line 120. Old: `The proof does not use the proofs in \cite{MMV96}, \cite{NToV14} or \cite{UR26}.` New: `The proof does not use the proofs of Theorem~\ref{th:DS} in \cite{MMV96,Far00,NToV14,UR26}; from \cite{UR26} we quote only a form of the criterion of David and Semmes, in Section~\ref{ss:end}.` Reason: after the fixes 2-2 and 2-4 the old sentence was incomplete and no longer exact.

## 4. Texts for the sheet N051

File `problems/N051-flatness-of-ad-regular-reflectionless-measures-f/problem.tex`, md5 4ea981d093847ec16e81c61394d5b2c8. The sheet itself was not changed in the shared folder. On a private copy each old text occurs exactly once; with all six changes the sheet builds with 21 pages, no undefined reference and no overfull box (md5 of the changed problem.tex: bd7b5153e5591cdda1e6074404658b67). The label "partial" and the header stay as they are.

**S1. line 106 (audit 2, issue 2 and S-1)**

Old:
```latex
It is due to Mattila, Melnikov and Verdera \cite{MMV96} for $n=1$, $d=2$ and to Nazarov, Tolsa and Volberg \cite{NToV14} for $n=d-1$,
```
New:
```latex
It is due to Mattila, Melnikov and Verdera \cite{MMV96} for $n=1$, $d=2$, to Farag \cite[Theorem~4]{Far00} for $n=1$ and all $d$, and to Nazarov, Tolsa and Volberg \cite{NToV14} for $n=d-1$,
```

**S2. line 114, end of the item (audit 1, issue 1; audit 2, issue 4 and S-3)**

Old:
```latex
For sets of finite diameter the criterion is stated in this form in \cite[Definitions~1.0.1--1.0.3 and Theorem~1.0.4]{BHS23}.
```
New:
```latex
For sets of finite diameter the criterion is stated in this form in \cite[Definitions~1.0.1--1.0.3 and Theorem~1.0.4]{BHS23}. The dependence of $\theta$ and $M$ on the constants is stated in \cite[Theorem~7.3]{UR26}.
```

**S3. line 120 (audit 1, issue 4; audit 2, issue 1 and S-2)**

Old:
```latex
is that of Tolsa's theorem on uniform measures \cite[Sections~3 and~4]{Tol15}. There a theorem of Preiss, that a uniform measure is flat if it is flat at infinity, has the role of (F2).
```
New:
```latex
is that of Tolsa's proof that the weak constant density condition implies uniform rectifiability \cite[Section~4]{Tol15}. There the classification of the uniform measures, which David and Semmes had used for $n=1$, $2$ and $d-1$, is replaced for all $n$ by two weaker properties: flat balls in every ball \cite[Lemma~3.1]{Tol15}, and a theorem of Preiss, that a uniform measure is flat if it is almost flat at infinity.
```

**S4. line 121 (audit 2, issue 1 and S-3)**

Old:
```latex
\item (F1) is the argument with touching balls of Vihtil\"a \cite{Vih96} and of Nazarov, Tolsa and Volberg \cite[Sections~10 and~15]{NToV14}.
```
New:
```latex
\item (F1) is the argument with touching balls of Vihtil\"a \cite{Vih96} and of Nazarov, Tolsa and Volberg \cite[Sections~10 and~15]{NToV14}; for every codimension see Tolsa \cite[Section~3.1]{Tol15} (for uniform measures) and \cite[Lemma~2.4]{UR26}.
```

**S5. lines 351-352 (audit 2, issue 6; state of the paper)**

Old:
```latex
\emph{Reflectionless measures and the David--Semmes theorem in all dimensions}
(\texttt{paper/\allowbreak reflectionless-scheme/\allowbreak main.pdf}; draft, paper audit pending).
```
New:
```latex
\emph{Reflectionless measures and the David--Semmes problem in all dimensions}
(\texttt{paper/\allowbreak reflectionless-scheme/\allowbreak main.pdf}, 11~pp.; paper final, passed two independent paper audits).
```

**S6. bibliography, before the entry of Tolsa 2015, line 392 (needed for S1)**

Old:
```latex
\bibitem{Tol15} X.~Tolsa,
```
New:
```latex
\bibitem{Far00} H.~M.~Farag, \emph{Curvatures of the Melnikov type, Hausdorff dimension, rectifiability, and singular integrals on $\mathbf R^n$}, Pacific J.\ Math.\ \textbf{196} (2000), no.~2, 317--339. DOI~10.2140/pjm.2000.196.317.
\bibitem{Tol15} X.~Tolsa,
```

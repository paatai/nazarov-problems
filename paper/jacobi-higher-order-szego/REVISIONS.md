Curated by Paata Ivanisvili

# Revisions — paper/jacobi-higher-order-szego

## Version 1.1 (22 December 2026, 12:44 PT): a dated note; the paper stays FINAL

Before: `main.tex` md5 46313e319d855798f3564dbb7a6d77b7, `main.pdf` md5 59e01906d6eb45dfa09426f14efbb9ca, 24 pages, 24 references. After: `main.tex` md5 5ad688826e5865fda66e0f1215e7e064, `main.pdf` md5 3a31bde3d6722fc857a0c41b6ee82f12, 24 pages, 25 references. The exact change is `note_v1.1.diff`; `patch -R -p1 < note_v1.1.diff` restores the old `main.tex` (tested).
No theorem, no proof, no number of a statement and no older sentence was changed. The new sentences were not read by the paper auditors.

| Outdated place | Reason | Change |
|---|---|---|
| Section 1.6 ("This is open even for one zero of multiplicity 4 at a point x_0 ≠ 0") | known now if A(±2) ≠ 0: for all J if the zeros in (−2,2) have multiplicity at most 4; for dj ∈ ℓ⁶ if they have arbitrary multiplicities | note at the end of the section |
| Section 10, items 1 and 2 (general coefficients; whether (1.10) is right for all α → 0; a formulation in p_n and q_n; eigenvalues outside [−2,2]) | the same results; for one zero of multiplicity 4 in (−2,2) the condition is written out in p_n and q_n | note at the beginning of the section |
| References | | new entry [II] |

Section 10, items 3 and 4, and the sentence on multiplicities larger than 6 in item 2 are not affected (for α ∉ ℓ⁶).

Text of the notes:

> \emph{Note added in version~1.1 (22 December 2026).} For $A(\pm2)\ne0$ the problem has been solved in part since: an exact condition is known for all $J\in\cJ$ if all zeros of $A$ in $(-2,2)$ have multiplicity at most $4$ \cite[Theorem~2]{II}, and for all $J$ with $\ddj\in\ell^6$ if these zeros have arbitrary multiplicities \cite[Section~1.7]{II}.

> \emph{Note added in version~1.1 (22 December 2026).} Items~1 and~2 have been answered in part since, see the note in Section~\ref{ss:open}; in particular, if $A$ has only one zero in $[-2,2]$, which is in $(-2,2)$ and has multiplicity $4$, then the condition is known for all $J\in\cJ$, in terms of $p_n$ and $q_n$ \cite[Corollary~1.1]{II}.

> Curated by Paata Ivanisvili, \emph{A Jacobi counterpart of Simon's higher-order Szeg\H{o} conjecture, II}, companion paper, 2026 (\path{paper/jacobi-higher-order-szego-2/main.pdf} in the same repository).

Sources: `paper/jacobi-higher-order-szego-2` (version 1, final): Theorem 2, Corollary 1.1, Section 1.7. The statement on dj ∈ ℓ⁶ is Theorem 15 of the sheet N149 (hostile audit and blind reconstruction, both VALID; `targets/jacobi-higher-order-general/AUDIT.md`). It is cited by the section and not by a theorem number, because version 2 of the second paper will contain it as a theorem. Version 2 should keep the numbers Theorem 2, Corollary 1.1 and Section 1.7.

## Version 1.2 (21:44 PT, 29 December 2026): an exact condition for every weight is known; the paper stays FINAL

1. `main.tex`, line 47 (version line; changed)
   - Old:
```
\date{Version 1.1, 22 December 2026}
```
   - New:
```
\date{Version 1.2, 29 December 2026}
```
2. `main.tex`, line 217 (end of Section 1.6; inserted)
```
\emph{Note added in version~1.2 (29 December 2026).} An exact condition for $\Lambda_A(J)<\infty$ is now known for every $A$ and all $J\in\cJ$: the pairs $(q_n,p_{n+1})$ satisfy a certain recursion up to an error in $\ell^2$, and if $A(2)A(-2)=0$, one more series converges \cite[Theorem~1.2]{IV}. The linear part of the recursion is \eqref{eq:r2}. For many weights this condition is not explicit. All $A$ for which ``\eqref{eq:r2} and $\ddj\in\ell^r$'' is an exact condition are listed in \cite[Theorem~1.5]{IV}.
```
3. `main.tex`, line 1085 (beginning of Section 10; inserted)
```
\emph{Note added in version~1.2 (29 December 2026).} For items~1, 3 and~4 see also the note in Section~\ref{ss:open}. The question at the end of item~3 has the answer yes for $N=1$ \cite[Theorem~1.2]{III} and no for $N\ge2$ \cite[Theorem~1.5]{IV}. In item~4 the condition for one zero at $2$ or $-2$ of multiplicity $4$ is \eqref{eq:r2} and $\ddj\in\ell^6$ \cite[Theorem~1.6]{IV}.
```
4. `main.tex`, line 1100 (references, new entries [III] and [IV]; inserted)
```
\bibitem{III}
Curated by Paata Ivanisvili, \emph{Simon's higher-order Szeg\H{o} conjecture for one critical point of any order, and its Jacobi counterpart at the ends of the spectrum}, companion paper, 2026 (\path{paper/simon-one-critical-point/main.pdf} in the same repository).

\bibitem{IV}
Curated by Paata Ivanisvili, \emph{An exact higher-order Szeg\H{o} condition for every polynomial weight}, companion paper, 2026 (\path{paper/szego-all-weights/main.pdf} in the same repository).
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `5cffdf1fd0f510ed57b3d7b3253a3c56`, `main.pdf` md5 `680f2fb0242a9cf9ebafeefe6dd054aa`, 24 pages. The text before: `main.tex` md5 `5ad688826e5865fda66e0f1215e7e064`, `main.pdf` md5 `3a31bde3d6722fc857a0c41b6ee82f12`.

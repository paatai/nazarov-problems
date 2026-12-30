Curated by Paata Ivanisvili

# REVISIONS — paper/leja-doubling

The changes between the audited draft and the final version of 22 December 2026 are in `STATUS.md`, `code_audit1/fixes.diff` and `code_audit2/fixes.diff`.

## Notes of 29 December 2026, 19:40 PT: both open questions are answered in a later paper; the paper stays FINAL

1. `main.tex`, line 38 (abstract, last sentence; changed)
   - Old:
```
Polynomial growth of $\Lambda_n$, which is known for uniformly perfect sets on the line, remains open for the boundary of a square.
```
   - New:
```
Polynomial growth of $\Lambda_n$, which is known for uniformly perfect sets on the line, was open for the boundary of a square when this paper was written; it is proved in a later companion paper, see the note in Section~1.5.
```
2. `main.tex`, line 113 (Section 1.5; inserted)
```
(Note added on 29 December 2026: both questions are answered in \cite{PPS}. For the Leja sequences of the boundary of a square, of every convex polygon and of every polygonal Jordan arc $\Lambda_n$ grows at most polynomially, and $\Lambda_n\le\exp(C\log^4n)$ for all $\tau$-Leja sequences of all uniformly perfect $K\subset\C$.)
```
3. `main.tex`, line 469 (Remark 7.3 (the letter T); inserted)
```
 (Note added on 29 December 2026: now it is $\exp(C\log^4n)$, by \cite[Corollary~5]{PPS}.)
```
4. `main.tex`, line 494 (Section 8.2, last sentence; inserted)
```
 (Note added on 29 December 2026: this is done in \cite{PPS} with a third part of the reference measure, a fixed measure on the outer boundary that is built from harmonic measures.)
```
5. `main.tex`, line 515 (bibliography; inserted)
```
\bibitem{PPS} Curated by Paata Ivanisvili, \emph{Lebesgue constants of Leja points in the plane: sets with corners and uniformly perfect sets}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `ad83b73da2f0121706ca38fa6e14ccf1`, `main.pdf` md5 `e526f5d46ec0d8bebeb3aa1cb8314634`, 11 pages.

## Dated notes (10:09 PT, 30 December 2026): the general question is answered; the paper stays FINAL

1. `main.tex`, line 60 of the old text (Section 1.1)
   - Old:
```
For general uniformly perfect sets $K\subset\C$ polynomial growth of $\Lambda_n$ is an open question.
```
   - New:
```
For general uniformly perfect sets $K\subset\C$ polynomial growth of $\Lambda_n$ was an open question when this paper was written; it is false for some of them, see the note in Section~1.5.
```
2. `main.tex`, line 113 of the old text (Section 1.5)
   - Old:
```
and $\Lambda_n\le\exp(C\log^4n)$ for all $\tau$-Leja sequences of all uniformly perfect $K\subset\C$.)
```
   - New:
```
and $\Lambda_n\le\exp(C\log^4n)$ for all $\tau$-Leja sequences of all uniformly perfect $K\subset\C$. Added on 30 December 2026: a polynomial bound is false for some uniformly perfect $K\subset\C$; see the Main Theorem on the sheet of problem N162 in the repository of this project.)
```

No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. `main.tex` md5 605fd11b42ba527d4630677e3b9571d1 (before: ad83b73da2f0121706ca38fa6e14ccf1), `main.pdf` 11 pages.

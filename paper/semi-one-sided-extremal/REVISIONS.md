Curated by Paata Ivanisvili

# REVISIONS — paper/semi-one-sided-extremal

## Version 1.3 (19:40 PT, 29 December 2026): the abstract says that the question is answered; the paper stays FINAL

1. `main.tex`, line 40 (version line; changed)
   - Old:
```
\date{Version 1.2, 29 December 2026}
```
   - New:
```
\date{Version 1.3, 29 December 2026}
```
2. `main.tex`, line 46 (abstract; changed)
   - Old:
```
and he remarked that the logarithm might be superfluous; this is open. We reduce it to one inequality
```
   - New:
```
and he remarked that the logarithm might be superfluous. This was open when the paper was written; in the meantime it has been proved in a companion paper, see the note in Section~1.1. We reduce the question to one inequality
```

No theorem, proof or number of a statement changed. `main.tex` md5 `26d136c94557047773b48da28cb17803`, `main.pdf` md5 `96f813d7d63506ba0d1f043e4b2d4bf1`, 14 pages.

## Version 1.2 (18:40 PT, 29 December 2026): the question of Nazarov is answered in a later paper; the paper stays FINAL

1. `main.tex`, line 40 (version line; changed)
   - Old:
```
\date{Version 1.1, 22 December 2026}
```
   - New:
```
\date{Version 1.2, 29 December 2026}
```
2. `main.tex`, line 64 (Section 1.1; inserted)
```
 (Note added on 29 December 2026: the answer is yes \cite[Theorem~C]{SHARP}, and \eqref{eq:main} holds for all measures $\mu$ with $A=B=C_A$ and $c_0=e^{C_A}$, where $C_A$ is absolute \cite[Corollary~D]{SHARP}; Conjecture~\ref{conj} remains open.)
```
3. `main.tex`, line 637 (bibliography; inserted)
```
\bibitem[SHARP]{SHARP}
Curated by Paata Ivanisvili, \emph{The logarithm in Nazarov's semi-one-sided uniqueness theorem is superfluous}, companion paper, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `0474791c0641d48d39053b7c0b2b54c4`, `main.pdf` md5 `6a47e95cd65c0e11885d9211b54dfd4f`, 14 pages.

## Version 1.1 (20:58 PT, 22 December 2026): the conjecture holds for all point masses

1. First page, version line.
   - Old: `\date{Version 1, 22 December 2026}`
   - New: `\date{Version 1.1, 22 December 2026}`
2. Section 1.5, after Theorem 5.
   - Old: `L_k^{(-1)}(x)^2\le x^2\sum_{i=0}^{k-1}L_i^{(-1)}(x)^2\qquad(k\ge1,\ x\ge0).
\]
\end{theorem}`
   - New: `L_k^{(-1)}(x)^2\le x^2\sum_{i=0}^{k-1}L_i^{(-1)}(x)^2\qquad(k\ge1,\ x\ge0).
\]
\end{theorem}
\noindent\emph{Added in version~1.1.} The condition $|q_i^a(a)|\le1$ is satisfied for all $K$, $i$ and $a\ge0$. So Conjecture~\ref{conj} holds for all point masses $\mu$ and all $K$, and also if $\mu$ has equal masses at the points $\zeta$ with $\zeta^d=w$, $|w|=1$ \cite[items~(12) and~(13)]{N134}.`
3. References, new entry.
   - Old: `\bibitem[Na]{Na}`
   - New: `\bibitem[N134]{N134}
Curated by Paata Ivanisvili, \emph{Semi-one-sided uniqueness without the logarithmic factor}, problem sheet N134 (with proofs) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[Na]{Na}`

No theorem, proof or number of a statement changed.

md5: `main.tex` 496247710b3171df65d0d2bcb4c2a644, `main.pdf` d115c678ab8481fdf1d29d4e753e3b9e. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. 14 pages.

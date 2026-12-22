Curated by Paata Ivanisvili

# Revisions — paper/nodal-count-small-potentials

## Version 1.1 (05:52 PT, 22 December 2026): the question for metrics has been answered; the paper stays FINAL

Reason: problem N092 is now recorded as disproved for individual eigenfunctions, for metrics too (`targets/nodal-count-perturbed-metrics/AUDIT.md`; hostile audit and blind reconstruction positive). The abstract, the list in Section 1.3 and Remark 9.5 of the final version called the question for metrics open. Dated notes were added. They cite the companion paper `paper/nodal-count-near-round-metrics`, which is a first draft at this moment and waits for its paper audits. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors of this paper.**

| | `main.tex` (md5) | `main.pdf` (md5) |
|---|---|---|
| final version, 00:42 PT | `255b518a4a01e2043cfe8b0f23fe9cff` | `bffb3f33c15b7ce1b4ced1625c4c6717` |
| version 1.1 | `1587a6b2e9f5d54b7e6596d2380a5f2d` | `ee4745e6ef6d506e229609c5e157a853` |

1. Version line on the first page.
   - Old:

```latex
\author{\NoCaseChange{Curated by Paata Ivanisvili}}
```

   - New:

```latex
\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}
```

2. Abstract, last sentence.
   - Old:

```latex
The question for perturbations of the metric remains open.
```

   - New:

```latex
(For perturbations of the metric the question has been answered since, also in the negative; see the note in Section~\ref{ss:decided}.)
```

3. Section 1.3, item "Metrics" (line 119 of the final version).
   - Old:

```latex
We prove nothing about metrics.
```

   - New:

```latex
We prove nothing about metrics. \emph{Note added in version~1.1 (22 December 2026).} The version for metrics has been answered since, also in the negative \cite{IvM}: for every $\delta\in(0,1)$ there is an open set of smooth metrics on $\sph$, with the round metric in its closure, such that for all metrics in a residual subset of this set and for arbitrarily large $X$ at least a $(1-\delta)$-portion of the eigenfunctions with eigenvalues $\lambda\le X$ have at most $\delta\lambda$ nodal domains.
```

4. Remark 9.5 (Metrics), end.
   - Old:

```latex
To prove this one would have to exclude resonances between quasimodes that belong to different tori.
```

   - New:

```latex
To prove this one would have to exclude resonances between quasimodes that belong to different tori. \emph{Note added in version~1.1 (22 December 2026).} For metrics close to the round one this is done in \cite{IvM}. There the resonances are excluded for almost every value of a parameter. Metrics close to that of a given ellipsoid which is not close to the round sphere are not treated there.
```

5. Bibliography, new entry.
   - Old:

```latex
(no entry)
```

   - New:

```latex
\bibitem{IvM} Curated by Paata Ivanisvili, \emph{Eigenfunctions with few nodal domains for generic metrics close to the round sphere}, companion preprint, 2026.
```

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; 18 pages, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. Files changed: `main.tex`, `main.pdf`, `STATUS.md`; new: this file. `code/` and the audit files are unchanged.

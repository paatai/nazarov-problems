Curated by Paata Ivanisvili

# REVISIONS: paper/reflectionless-below-codimension-one

## Version 1.1 (30 December 2026, 02:43 PT): merge of the two paper audits

Base: version 1, md5 7be9fc73a92255816a0c5f6ca268e3ec. The only change in a statement is the word "essential" in Theorem 3 (F3); in proofs there are only the half sentence O4 and the new letter O5. No constant and no number of a statement or formula changed. The references [5] to [14] of version 1 are now [6] to [15], because [5] is new. F = fix, O = optional item. Each old text occurs exactly once in version 1.

### F1. Section 1.1, last sentence

Reason: missing credit: another recent partial answer to the question of Tolsa (report 1, items 2a, 2b; report 2, issue 1). The text is that of report 2, with exact places. Added here: "with a density that is bounded from above and from below", because Theorem 1.2 of the preprint assumes it.

Old:

```latex
Theorem~\ref{thm:max} is a partial answer for $n=d-1$.
```

New:

```latex
Theorem~\ref{thm:max} is a partial answer for $n=d-1$. Another partial answer, for all $1\le n<d$, is due to Chen, Liu and Liu \cite[Theorems~1.2 and~1.3]{CLL26} (unrefereed preprint): suppose in addition that $\mu(B(x_0,r))\ge cr^n$ for one point $x_0$ and all large $r$; then $\mu$ is flat if it coincides with a multiple of $\cH^n$ on an $n$-plane outside a ball, or if it is carried by a Lipschitz graph with a density that is bounded from above and from below, and the graph and the density satisfy certain integrability conditions at infinity.
```

### F1. References, new item [5]

Reason: missing credit: another recent partial answer to the question of Tolsa (report 1, items 2a, 2b; report 2, issue 1). The text is that of report 2, with exact places. Added here: "with a density that is bounded from above and from below", because Theorem 1.2 of the preprint assumes it.

Old:

```latex
\bibitem{EN18}
```

New:

```latex
\bibitem{CLL26}
L.~Chen, H.~Liu and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, preprint, 2026, arXiv:2609.32179.

\bibitem{EN18}
```

### F2. Section 1.2, first paragraph

Reason: known case that was not mentioned (report 2, issue 2). Two pronouns of the proposed text are replaced ("the answer is", "the question is").

Old:

```latex
and for $d-1<s<d$ \cite[Proposition~3.3]{JN19}. So for $d=3$ and $s>1$ it is open now only for
```

New:

```latex
and for $d-1<s<d$ \cite[Proposition~3.3]{JN19}. If one assumes in addition that $\mu(B(x,r))\ge cr^s$ for $x\in\supp\mu$ and $r>0$, then the answer is positive for all non-integer $s\in(0,d)$: the truncated Riesz transforms are bounded \cite[Lemma~7.1]{JN18}, and a theorem of Vihtil\"a \cite[Theorem~5]{Vih96} excludes $\mu\ne0$. Without this assumption the question is open now, for $d=3$ and $s>1$, only for
```

### F3. Theorem 3

Reason: F is defined only almost everywhere on the support (report 1, item 3; report 2, issue 3). The text is that of report 2.

Old:

```latex
If $|F|$ attains its supremum over $\R^d$ at a point of $\R^d\setminus\supp\mu$,
```

New:

```latex
If $|F|$ attains its essential supremum over $\R^d$ at a point of $\R^d\setminus\supp\mu$,
```

### F4. Remark 10.2

Reason: the first claim had no reason, the second one is not proved (report 2, issue 4). Theorem B of [4] applies, because the ratio there is larger than 1 for all 0 < s < d-1.

Old:

```latex
The strong maximum principle for $|F|$ fails, and there is no analogue of Theorem~\ref{thm:max}.
```

New:

```latex
The strong maximum principle for $|F|$ fails for every $s<d-1$ by \cite[Theorem~B]{MP}, and we have no analogue of Theorem~\ref{thm:max}.
```

### O1. Section 1.2, first paragraph

Reason: optional in both reports: the source treats smooth densities; continuous ones are in Section 2, (K2), of [4].

Old:

```latex
(for $0<s<1$ see \cite{EN18}, for $d-1<s<d$ see \cite{ENV14})
```

New:

```latex
(for $0<s<1$ see \cite{EN18}; for $d-1<s<d$ see \cite{ENV14} for smooth densities and \cite[Section~2]{MP} for continuous ones)
```

### O2. Remark 10.3

Reason: optional (report 2, no. 2; the places were also checked for report 1).

Old:

```latex
In the plane Jaye and Nazarov \cite{JN14} worked with the resolvent identity for the Cauchy transform, which contains the same information as this equation, and with balls that touch the support.
```

New:

```latex
In the plane Jaye and Nazarov worked with the resolvent identity for the Cauchy transform \cite[Lemma~9.2]{JN14}, which contains the same information as this equation, and with balls that touch the support \cite[Lemma~10.1]{JN14}.
```

### O2. References, [JN14]

Reason: optional (report 2, no. 2; the places were also checked for report 1).

Old:

```latex
Springer, Cham, 2014, 199--229; arXiv:1307.1156.
```

New:

```latex
Springer, Cham, 2014, 199--229; arXiv:1307.1156. (Lemma numbers refer to the arXiv version.)
```

### O3. References, [Ser24]

Reason: optional (report 1, O2): the lectures have appeared; data checked with Crossref and the publisher.

Old:

```latex
S.~Serfaty, \emph{Lectures on Coulomb and Riesz gases}, preprint, arXiv:2407.21194 (2024).
```

New:

```latex
S.~Serfaty, \emph{Lectures on Coulomb and Riesz gases}, Amer. Math. Soc. Colloq. Publ. \textbf{70}, Amer. Math. Soc., Providence, RI, 2026; arXiv:2407.21194. (The section number refers to the arXiv version.)
```

### O4. proof of Lemma 8.2, Step 2

Reason: optional (report 1, O4): shows that (8.1) applies.

Old:

```latex
and let $z\in G_j$ be a nearest point. By the last statement
```

New:

```latex
and let $z\in G_j$ be a nearest point; $\varrho$ and $|z|$ are at most $CY_j$, because $z_j\to0$. By the last statement
```

### O6. preamble, unused macro

Reason: optional (report 1, O3): the macro was never used.

Old:

```latex
\newcommand{\cX}{X}
```

New:

```latex
(delete the line)
```

### O5. Proof of Lemma 7.1, part (b)

Reason: optional (report 2, no. 3): the radius r_j had the same name as the function r_j of Section 8. All eight occurrences of `r_j` in part (b) are now `t_j`.

### F5. Folder of the paper

The ten files `p1.tex` to `p10.tex`, fragments of an old draft, are to be deleted (report 1, item 1; report 2, issue 5).

## Version 1 (30 December 2026, 02:12 PT)

First complete text, from `targets/riesz-random-zoom/constructor_Z2.md`.

## Note on later results (31 December 2026, 08:25 PT)

1. Section 1.2, after the sentence on the open cases, added: "(\emph{Note added on 31 December 2026.} The answer is now known to be yes also for $1<s\le1.4012$ in every dimension $d\ge3$, and for $d=3$ for $1<s\le1.471$ (computer-assisted for $s>\frac43$); see the problem sheet N052 of this project.)"

No theorem, proof or number changed. The new text was not read by the paper auditors. 11 pages. `main.tex` md5 `95b142fcdb84b15acca7fd8ed81296b3` (before: `8afdd3d8dd97cb975d194266fb279572`), `main.pdf` md5 `bb7f1a8d71121ec40089eefdba61b8d8` (before: `7cb1d5b80dcb10fcb9c99bd30168a466`).

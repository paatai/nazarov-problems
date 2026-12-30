Curated by Paata Ivanisvili

# Revisions — paper/local-asymmetry-sharp

The history of version 1 (draft, two audits, merge, third reader) is in `STATUS.md`. This file starts with version 1.1.

## Version 1.1 (22:32 PT, 21 December 2026): status of [KX]

Reason: the proof of Kukavica and Xu, arXiv:2611.33801v1, Theorem 4, was checked independently twice in this project; no gap was found (sheet N097; `catalog/recheck/second_check_N097.md`).
One sentence of `main.tex` differs from version 1. No theorem or proof changed.

1. §1.6 ("Related work and credits"), first paragraph.
   - Old: "An unrefereed preprint of Kukavica and Xu \cite{KX} claims that the factor $\sqrt{\log|x|}$ is necessary there."
   - New: "Kukavica and Xu \cite{KX} (preprint) show that the factor $\sqrt{\log|x|}$ cannot be removed there."

The next sentence ("This does not conflict with our results …") and the bibliography entry [KX] ("preprint, 2026") stay correct.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no over- or underfull boxes, no undefined references. 21 pages, metadata unchanged.
md5: `main.tex` c82d6375421ffbdd0b65290ab0ac7e92, `main.pdf` 9fae0f1f5c3d1b495a899ddb20aae9cd.

## Version 1.2 (04:17 PT, 22 December 2026): the preprint of Wang has been read; the paper stays FINAL

Reason: sheet N227 (22 December 2026): two readers of this project have read the preprint of Z. Wang, arXiv:2609.11444v2, completely; the proofs of the bound and of its sharpness (Theorem 1.6 there) were read line by line by both.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.2, 22 December 2026}`
2. Section 1.7 (what remains open), "Higher dimensions", sentence on the preprint of Wang.
   - Old: `This bound and its sharpness were first claimed in an unrefereed preprint of Wang \cite{Wa}; the proofs in \cite{Iv2} use no statement of that preprint.`
   - New: `This bound and its sharpness are due to Wang \cite{Wa} (preprint, not refereed; two readers of this project have read the proofs of both statements completely \cite{N227}). The proofs in \cite{Iv2} are later and use no statement of that preprint.`
3. Bibliography, new entry.
   - Old: `\bibitem[NPS]{NPS}`
   - New: `\bibitem[N227]{N227}
Curated by Paata Ivanisvili, \emph{The positivity set of a harmonic polynomial in $\R^3$ is not polynomially small}, problem sheet N227 of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NPS]{NPS}`
4. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 88e95a2c2febe8351644252d0f6c3d37, `main.pdf` 7abfab07cca73e6073660c627562ae77. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.3 (19:40 PT, 29 December 2026): smooth metrics in higher dimensions; the paper stays FINAL

1. `main.tex`, line 46 (version line; changed)
   - Old:
```
\date{Version 1.2, 22 December 2026}
```
   - New:
```
\date{Version 1.3, 29 December 2026}
```
2. `main.tex`, line 187 (Section 1.7, paragraph "Higher dimensions"; inserted)
```
(Note added on 29 December 2026: for smooth metrics the answer is not logarithmic. For every $n\ge3$ there are smooth metrics on the $n$-dimensional sphere, eigenfunctions with $\lambda\to\infty$ and balls of radius comparable to $\lambda^{-1/2}$ centred at their zeros for which the ratio is at most $\lambda^{-c}$, where $c=c(n)>0$ \cite[Theorem~1.1]{Iv3}. The optimal power of $\lambda$ is open.)
```
3. `main.tex`, line 995 (bibliography; inserted)
```
\bibitem[Iv3]{Iv3}
Curated by Paata Ivanisvili, \emph{Power-law local asymmetry of {L}aplace eigenfunctions on smooth manifolds of dimension at least three}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `6e10d01449ca4da05e6661bdfa8aeb43`, `main.pdf` md5 `423a218cd32f2fbe88246cf3f7bb4fc0`, 22 pages.

## Version 1.4 (20:50 PT, 29 December 2026): the bi-Lipschitz factorization exists; the paper stays FINAL

1. `main.tex`, line 46 (version line; changed)
   - Old:
```
\date{Version 1.3, 29 December 2026}
```
   - New:
```
\date{Version 1.4, 29 December 2026}
```
2. `main.tex`, line 151 (Section 1.3, last sentence; inserted)
```
 (Note added on 29 December 2026: for $u=F/\varphi$ with a solution $\varphi$ that is given before $F$ there is in general none whose constants do not depend on $F$. But $F=\varphi_1\cdot(U\circ h)$ holds with a $C^1$ diffeomorphism $h$ close to the identity, if the positive function $\varphi_1$ may depend on $F$; see the note in Section~\ref{ss:open}.)
```
3. `main.tex`, line 185 (Section 1.7, paragraph "Bi-Lipschitz factorization"; inserted)
```
 (Note added on 29 December 2026: the answer is yes. There are absolute constants $\eps_0>0$ and $C$ such that for $\|q\|_\infty\le\eps_0$ every solution $F\not\equiv0$ has such a factorization with a $C^1$ diffeomorphism $h$ of $\D$ onto $\D$, where $\|dh-I\|\le C\|q\|_\infty$ and $|\varphi-1|\le C\|q\|_\infty$ \cite[Theorem~P]{N082}. Here $\varphi$ depends on $F$ and is in general not a solution of the equation. If $\varphi$ is a positive solution that is given before $F$, the answer is no.)
```
4. `main.tex`, line 187 (Section 1.7, paragraph "Higher dimensions"; changed)
   - Old:
```
For metrics that are smooth but not real-analytic the question is open, as far as we know. The best lower bound known to us in this case is due to Mangoubi \cite{Ma}; it is
```
   - New:
```
For metrics that are smooth but not real-analytic the question was open, as far as we knew, when this paper was written. The best lower bound known to us in this case was due to Mangoubi \cite{Ma}; it is
```
5. `main.tex`, line 1022 (bibliography, new entry [N082]; inserted)
```
\bibitem[N082]{N082}
Curated by Paata Ivanisvili, \emph{Can the quasiconformal map in $F=\varphi\,(U\circ h)$ be chosen bi-Lipschitz with controlled differential?}, problem sheet N082 of a collection of open problems found in the papers of F.~Nazarov, December 2026.
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `a58b40c571be72935c27b73f50ae1220`, `main.pdf` md5 `3a31030b719b950514b686211310e46c`, 22 pages.

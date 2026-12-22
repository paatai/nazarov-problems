# Revisions — paper/uncentered-maximal-dimension

Versions 1–5 and their revisions are described in `STATUS.md`.

## Version 5.1 (23:08 PT, 21 December 2026): the centered inequality below the fixed-point range

Reason: the centered inequality $\|f\|_p\le C\|M_0f-f\|_p$ has been proved for $n\ge3$, $1<p<\frac n{n-2}$ and every symmetric convex body (sheet N023; `targets/centered-lerner-inequality/AUDIT.md`). Places of `main.tex` that differ from version 5:

1. §1.2, after "... and in every dimension for $p$ close to $1$ \cite[\S1]{IZ}).": added "(Note added in version~5.1: the centered inequality has been proved since for every $n\ge3$, every $1<p<\frac n{n-2}$ and every symmetric convex body, with a constant that does not depend on the body \cite{N023}.)"
2. End of Section 11 (question (b)), last sentence.
   - Old: "Below the fixed-point range, $p\le\frac n{n-2}$, a lower bound uniform in $\lambda$ would follow from the centered inequality $\eps^*_\ball(n,p,0)>0$, which, as far as we know, is known only for $p$ close to $1$ \cite[\S1]{IZ} (Remark~\ref{rem:thresholds})."
   - New: "Below the fixed-point range, a lower bound uniform in $\lambda$ follows from the centered inequality $\eps^*(n,p,0)>0$, because $M_\lambda\ge M_0$. When version~5 of this paper was written, this inequality was known for $n\ge3$ only for $p$ close to $1$ \cite[\S1]{IZ} (Remark~\ref{rem:thresholds}). It has been proved since for every $1<p<\frac n{n-2}$ and every symmetric convex body \cite{N023}; so for $n\ge3$ and these $p$ we have $\eps^*(n,p,\lambda)\ge\eps^*(n,p,0)\ge c(n,p)>0$ for all $\lambda\in[0,1]$. For balls and $p=\frac n{n-2}$ the centered inequality fails \cite{N023}."
3. Section 12, open problem 4.
   - Old: "This is implied by the centered inequality, which is open for most of this range;"
   - New: "This is implied by the centered inequality, which was open for most of this range when version~5 was written. (Note added in version~5.1: for $1<p<\frac n{n-2}$ the answer is yes, for every symmetric convex body, since the centered inequality holds there \cite{N023}; for balls and $p=\frac n{n-2}$ the centered inequality fails \cite{N023}.)"
4. Bibliography: new entry [N023], in the form used in `paper/mini-observations`.
5. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references. 42 pages, metadata unchanged.
md5: `main.tex` ac9d610cf84a235e88771040b0fb43d6, `main.pdf` 01d1b08bbde71f32658c3e4bebcc4289.

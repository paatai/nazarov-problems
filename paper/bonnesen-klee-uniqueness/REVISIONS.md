Curated by Paata Ivanisvili

# Revisions — paper/bonnesen-klee-uniqueness

## Version 1, revision 1 (2026-12-09 08:42 PT, coordinator)
Applied `AUDIT_paper_1.md` R1–R5 with their exact texts (audit 2: PASS, no required fixes):
- Abstract and §1.4: second-order uniqueness is equivalent to the absence of zero divisors of B on smooth odd functions mod linear functions (open); 'the first missing step'.
- §1.4 and Remark 6.2: Lemma U_m (C^m class) in place of Lemma U for families smooth only into C^m; Lemma U suffices for families smooth into every C^k.
- §6.1: 'heuristically is not elliptic'.
No other change. Clean build, 15 pp.

## Version 1.1 (03:27 PT, 22 December 2026): the question is answered in a companion paper; status sentences only; the paper stays FINAL

Reason: Bonnesen's question has a negative answer in every odd dimension (sheet N109, recorded as disproved on 22 December 2026, commit 42fdc4de; `targets/constant-sections-projections/AUDIT.md`; paper `paper/bonnesen-counterexample`, draft 1, before its paper audits). So the sentences of this paper that call the question, Lemma U, Lemma U$_m$ or the case of smooth zonal data open are outdated.

**Sentences that called something open** (lines of `main.tex` version 1): 59 (abstract, twice), 145, 152 and 154 (Section 1.4), 478, 480, 514, 527. Statements that depended on them: 113, 158, 161, 499, 552, 565. All are corrected below. Still open, and unchanged: the question for constant functions (line 96), and the last question in Remark 5.4(2) (line 472).

Every change, with the exact old and new text:

1. Version line on the first page. (l. 53)
   - Old:
```
\author{\NoCaseChange{Curated by Paata Ivanisvili}}
```
   - New:
```
\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}
```
2. Abstract, second sentence (called the question open). (l. 59)
   - Old:
```
in odd dimensions it is open, even near the ball.
```
   - New:
```
in odd dimensions it was open when this paper was written, and a companion paper now answers it negatively in every odd dimension, also near the ball. The results below concern special classes of bodies and are not affected.
```
3. Abstract, last sentence (called uniqueness at second order open). (l. 59)
   - Old:
```
modulo linear functions, which is open; numerically there are near zero divisors, so the polynomial result is quantitatively weak.
```
   - New:
```
modulo linear functions. By the companion paper such zero divisors exist, so uniqueness at second order fails for smooth functions. Numerically there are near zero divisors among polynomials, so the polynomial result is quantitatively weak.
```
4. Section 1.1, first line (layout only: page 1 is one line longer). (l. 66)
   - Old:
```
\subsection{The question}
```
   - New:
```
\subsection{The question}\enlargethispage{\baselineskip}
```
5. Section 1.1, dated note after Question 1.1. (l. 84)
   - Old:
```
is $K_2=\vartheta K_1+x$ for some $\vartheta\in O(d)$ and $x\in\R^d$?
\end{question}
```
   - New:
```
is $K_2=\vartheta K_1+x$ for some $\vartheta\in O(d)$ and $x\in\R^d$?
\end{question}

\emph{Note added in version~1.1 (December 2026).} The answer is no in every dimension $d\ge3$. For even $d\ge4$ this is a theorem of Nazarov, Ryabogin and Zvavitch (see \S\ref{sec:known}). When the first version of this paper was written, the question was open in all odd dimensions. It is answered in the companion paper \cite{BQ}: if $d\ge3$ and $d\ne4$, then every $C^\infty$-neighbourhood of the unit ball contains two convex bodies of revolution with smooth boundaries of positive curvature that have the same functions $M_K$ and $P_K$ and are not images of each other under an isometry \cite[Theorem~1]{BQ}. The theorems of the present paper are uniqueness results for special classes of bodies. They remain true, and they show where such examples cannot be found.
```
6. Section 1.3, before Theorem A. (l. 113)
   - Old:
```
this is the question whether $B$ has zero divisors on odd functions modulo $H_1$.
```
   - New:
```
this is the question whether $B$ has zero divisors on odd functions modulo $H_1$. Among smooth functions there are zero divisors \cite[Theorem~2]{BQ}. Among polynomials there are none:
```
7. Section 1.3, after Theorem D (called the question for coaxial bodies of revolution open). (l. 145)
   - Old:
```
In even dimensions non-congruent such pairs exist \cite[Thm.~2]{NRZ13}; in odd dimensions the question for such pairs is open.
```
   - New:
```
Non-congruent pairs of this kind exist in every dimension $d\ge3$, by \cite[Thm.~2]{NRZ13} for even $d$ and by \cite[Theorem~1]{BQ} for odd $d$.
```
8. Section 1.4, title, first paragraph and label of Lemma U (called Lemma U open). (l. 151)
   - Old:
```
\subsection{What is missing}
Theorems~\ref{thmA} and~\ref{thmB} are restricted to spherical polynomials. For smooth bodies near the ball, the first missing step, uniqueness at second order, is the following statement.

\begin{lemmaU}[open]
```
   - New:
```
\subsection{Smooth bodies near the ball}
Theorems~\ref{thmA} and~\ref{thmB} are restricted to spherical polynomials. For smooth bodies near the ball, uniqueness at second order is the following statement. The first version of this paper left it open, and it is false: by \cite[Theorem~2]{BQ} there are an odd polynomial $a$ of degree $9$ in $\langle\theta,e\rangle$ and an odd function $b\in C^\infty(\Sp)$ of $\langle\theta,e\rangle$, which vanishes near the equator $\{\langle\theta,e\rangle=0\}$ but not identically, with $B(a,b)\equiv0$. We keep the name of the statement.

\begin{lemmaU}[false; see \cite{BQ}]
```
9. Section 1.4, paragraph after Lemma U, second sentence. (l. 158)
   - Old:
```
Lemma~U itself suffices for families that are smooth into $C^k(\Sp)$ for every $k$. We also prove
```
   - New:
```
Lemma~U itself suffices for families that are smooth into $C^k(\Sp)$ for every $k$. Since Lemmas~U and~U$_m$ are false, only the statement on families with polynomial Taylor coefficients has content. We also prove
```
10. Section 1.4, same paragraph, last part. (l. 158)
   - Old:
```
Theorem~\ref{thmA} does not seem to extend to smooth functions by compactness: numerically, there are
```
   - New:
```
Theorem~\ref{thmA} does not extend to smooth functions, and the numerical experiments of the first version pointed to this: there are
```
11. Section 1.5, scope of Theorems A and B. (l. 161)
   - Old:
```
they are limited to spherical polynomials of bounded degree, $\eps_L$ is not explicit,
```
   - New:
```
they are limited to spherical polynomials of bounded degree and, by \cite{BQ}, cannot be extended to all smooth bodies, $\eps_L$ is not explicit,
```
12. Section 1.5, Theorem D. (l. 161)
   - Old:
```
in even dimensions this is consistent with \cite[Thm.~2]{NRZ13}, whose bodies are coaxial.
```
   - New:
```
this is consistent with \cite[Thm.~2]{NRZ13} and \cite[Theorem~1]{BQ}, where the bodies are coaxial.
```
13. Section 6, title. (l. 475)
   - Old:
```
\section{What is missing}\label{sec:missing}
```
   - New:
```
\section{Lemma U and smooth bodies near the ball}\label{sec:missing}
```
14. Section 6.1, first paragraph, third sentence. (l. 478)
   - Old:
```
A smooth zero divisor, i.e.\ odd $a,b\in C^\infty(\Sp)\setminus H_1$ with $B(a,b)\equiv0$, would give
```
   - New:
```
In general it is false \cite[Theorem~2]{BQ}. A smooth zero divisor, i.e.\ odd $a,b\in C^\infty(\Sp)\setminus H_1$ with $B(a,b)\equiv0$, gives
```
15. Section 6.1, first paragraph (``we do not know whether this is possible''). (l. 478)
   - Old:
```
which heuristically is not elliptic (\S\ref{sec:numerics}); we do not know whether this is possible.
```
   - New:
```
which heuristically is not elliptic (\S\ref{sec:numerics}). The exact pairs of \cite[Theorem~1]{BQ} are found in another way: the support function of $K_1$ is $1+\eps a$ with a fixed small $\eps$ and a polynomial $a$ in $\langle\theta,e\rangle$, and $K_2$ is a small perturbation of $K_1$.
```
16. Section 6.1, label of Lemma U_m (called open). (l. 480)
   - Old:
```
\begin{lemmaUm}[open]
```
   - New:
```
\begin{lemmaUm}[false; see \cite{BQ}]
```
17. Section 6.1, after Proposition 6.1. (l. 499)
   - Old:
```
So the statement is conditional on Lemma~R in case (a), and on Lemmas~R and U$_m$ in case (b).
```
   - New:
```
So the statement is conditional on Lemma~R in case (a), and on Lemmas~R and U$_m$ in case (b). As Lemma~U$_m$ is false, case (b) has no content; we keep it because the two cases have the same proof.
```
18. Remark 6.2 (called Lemma U with one polynomial factor open). (l. 514)
   - Old:
```
Even Lemma~U with one polynomial factor is open.
```
   - New:
```
Lemma~U is false even with one polynomial factor \cite[Theorem~2]{BQ}.
```
19. Section 6.2, last sentences after Remark 6.3 (called the case of smooth zonal data open). (l. 527)
   - Old:
```
but not globally, and found none (\S\ref{sec:code}). The case of smooth but non-analytic zonal data, in which $G_-$ or $G_+$ may have no non-constant Taylor terms at $0$ without being constant, is open.
```
   - New:
```
but not globally, and found none, because only simple zeros of an auxiliary function were examined (\S\ref{sec:code}). For zonal data that are smooth but not analytic the conclusion of (b) fails: in the example of \cite[Theorem~2]{BQ} one of the functions $G_-$, $G_+$ is a non-constant polynomial, and the other one vanishes near $0$ but not identically.
```
20. Section 6.3, end of the reading of the table. (l. 552)
   - Old:
```
appears to hold uniformly in $L$; if this is so, Lemma~U cannot be obtained from Theorem~\ref{thmA} by compactness and polynomial approximation.
```
   - New:
```
appears to hold uniformly in $L$. This is correct: $c_L\to0$ as $L\to\infty$ \cite[\S1.4]{BQ}.
```
21. Section 7, item on the zonal scripts, first sentences. (l. 565)
   - Old:
```
Exploratory tests of the flat zonal case left open after Remark~\ref{rem:zonal}: zonal $a,b$ with $(g_a)'$ constant near $0$ and $(g_b)'$ a polynomial. A continuous solution would have to start at a zero of an auxiliary function at which a certain ratio of derivatives lies in $(\frac23,1)$.
```
   - New:
```
Exploratory tests of the flat zonal case discussed after Remark~\ref{rem:zonal}: zonal $a,b$ with $(g_a)'$ constant near $0$ and $(g_b)'$ a polynomial. A continuous solution that starts like a power at a simple zero of an auxiliary function requires that a certain ratio of derivatives at this zero lies in $(\frac23,1)$.
```
22. Section 7, same item, end. (l. 565)
   - Old:
```
and a targeted search in degree at most $10$ found none.
```
   - New:
```
and a targeted search in degree at most $10$ found none. The solutions of \cite[Theorem~2]{BQ} start at a double zero, where this ratio is equal to $1$, and they are flat there; double zeros were not examined.
```
23. Acknowledgments (the sentence prescribed for new versions). (l. 573)
   - Old:
```
This work was done with ... (the earlier sentence)
```
   - New:
```
The proofs in this paper were generated using Grok Bot using Grok Build.
```
24. Bibliography, new entry. (l. 583)
   - Old:
```
\bibitem[CS]{CS} Curated
```
   - New:
```
\bibitem[BQ]{BQ} Curated by Paata Ivanisvili, \emph{A negative answer to Bonnesen's question on maximal sections and projections}, companion paper, 2026.

\bibitem[CS]{CS} Curated
```

No theorem, proof, number or label changed. Theorems A, B and D, Corollary C, Proposition E, Lemma 3.1, Remark 6.3 and case (a) of Proposition 6.1 remain true; case (b) of Proposition 6.1 is void, because Lemma U$_m$ is false. The text on the zonal scripts in Section 7 was corrected: the scan had examined simple zeros only, and the zero divisors of the companion paper start at a double zero. **The new sentences were not read by the paper auditors.**

md5: `main.tex` 32bca46edada5e2fe81374f9f0c687d7, `main.pdf` 12ccbcf0f34c919d8529a8ef19eaad00. 16 pages (15 before). Version 1 (revision 1): `main.tex` 4131ea2519c36036bb48df451ad5ba76, `main.pdf` 68760f41230fdc450ed38a993d5412a6. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.1, one reference updated (04:55 PT, 22 December 2026)

Reason: at the merge of its two paper audits the companion paper `paper/bonnesen-counterexample` got a new title (audit 1 of that paper, point m8). The version number stays 1.1.

1. Bibliography, entry [BQ]. (l. 586)
   - Old: `\emph{A negative answer to Bonnesen's question on maximal sections and projections}`
   - New: `\emph{A negative answer to Bonnesen's uniqueness question for maximal sections and projections}`

md5: `main.tex` 7149d44e35441fc9b539800573f48d48, `main.pdf` b9eed533bc6773872cfd5f1a6f984bbd (before: 32bca46edada5e2fe81374f9f0c687d7, 12ccbcf0f34c919d8529a8ef19eaad00). 16 pages.

**30 December 2026, 14:17 PT: the legend of the marks.** Section 1.5 said that the statements marked ‡ "await audit". Both paper audits checked all statements with this mark (audit 1, Section 2, with one correction, R5, which is in the text; audit 2, Section 5), and since then no new one was added. Only one sentence of Remark 6.2 is later: since 22 December 2026 it refers to Theorem 2 of the final paper `bonnesen-counterexample` ([BQ]); the new legend says so. Old: `Statements marked \newinpaper{} are new in this write-up and await audit;` New: `Statements marked \newinpaper{} are new in this write-up (they were checked by the audits of this paper; only the reference to \cite{BQ} in Remark~\ref{rem:onepoly} is later);` No other change. `main.tex` md5 `f6b35b4d17be63dbfabe73acbc3f551c` (before: `7149d44e35441fc9b539800573f48d48`), `main.pdf` md5 `898c0bf8d416081ff0c2c33bcf99c486` (changes with every build), 16 pages as before.

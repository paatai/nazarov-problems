Curated by Paata Ivanisvili

# N060, paper audit 2: "Reflectionless measures on the line and their ordered masses"

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. All proofs are correct. The necessary changes are: one formal point in the statements for the mass axis (-inf,0) (item 1, also on the sheet), one credit (item 2), one wrong reference (item 3), one inexact sentence about what is quoted (item 4), and three cosmetic points.

- Paper: `paper/reflectionless-mass-structures`, version 1; `main.tex` md5 fd2245209ad895a0a1ac661899c19f79, `main.pdf` md5 5ab4ad6fe17f0a869fc2c2396ef0e20d (17 pages); read in the checkout at commit aeb7eb4b7, the two files are unchanged at 4a882a8ac.
- Report finished: 30 Dec 2026, 01:34 PT. The report of the other auditor was not opened. Nothing in the repository was changed.

## 1. Statements

Every proof was derived again by hand, line by line; Sections 2 and 3 were done twice.

| Statement | Verdict | Remarks |
|---|---|---|
| Definitions 1.1, 1.2, 2.2 | VALID WITH FIX | Def. 1.2: item 1 |
| Theorem 1.3 (a) | VALID | quoted, [RP, Theorem F] |
| Theorem 1.3 (b) | VALID WITH FIX | item 1 (axis (-inf,0), highest atom) |
| Corollary 1.4 | VALID | wording: item 6 |
| Corollary 1.5 | VALID | b = 1 because Q is unbounded at both ends |
| Theorem 1.6 | VALID | C = C_3, kappa from Lemma 4.3 (b) |
| Proposition 2.1 | VALID | quoted; every part compared with the source |
| Lemma 2.3 | VALID | in the proof of [RP, Lemma 23.1] the equation is used once, with g_n = g - c_n h; -theta_n int g_n x dnu_n -> 0 |
| Lemma 3.1 | VALID | dilation: theta changes by b^(-1-beta) |
| Lemma 3.2, (3.1), (3.2) | VALID | all signs and the terms of both exteriors recomputed |
| Lemma 3.3 | VALID | the system for d_i recomputed; the brackets contain only l >= i+2 and l <= i-1 |
| Lemma 3.4 | VALID | K_i = R_i + (1+beta) tau; limit is a 1-equilibrium |
| Lemma 3.5 | VALID | L_0 replaced by L_0 + beta e/g_0 |
| Lemma 4.1 | VALID | |
| Lemma 4.2 | VALID | constant 2^(8+beta)/(beta(1-beta)) correct; y = d by right-continuity |
| Lemma 4.3 | VALID | |
| Remark 4.4 | VALID | |
| Corollary 4.5 | VALID | |
| (5.1) to (5.3) | VALID | s^- < s (strict) is needed and is what the text says |
| Proposition 5.1 | VALID | Steps 1 to 4, theta_n -> 0 is a conclusion |
| Theorem 5.2 | VALID WITH FIX | item 1 |
| Lemma 6.1 | VALID | |
| Lemma 6.2 | VALID | (6.1), (6.2) recomputed |
| Lemmas 6.3, 6.4 | VALID | the bound for b_k uses n(s) <= v - alpha |
| Proposition 6.5 | VALID | q_0 -> 0 checked in the case without atom at 0 |
| Theorem 6.6 | VALID | S empty: exponent beta/2 checked independently |
| Remark 6.7 | VALID | |
| Proposition 7.1 | VALID | direction of the inequality checked |
| Theorem 8.1 | VALID | Steps 0 to 4; in (8.5) the slope between x >= 0 and x' >= X is at least r(x') >= r(X) |
| Section 9 | VALID | the case S empty on R is the last sentence of Prop. 2.1 (ii) |
| Remarks 10.1, 10.3 | VALID | |
| Remark 10.2 | not checked | a report on other proofs, given without proof and without reference (optional 5); nothing depends on it |

The six places named in `STATUS.md` (existence directly from finite equilibria; Lemma 6.4 by compactness; the identity for the gaps; the empty structure on a half-line; the slope estimate (8.5); Lemma 2.3 with theta_n) are all correct.

## 2. Necessary changes (old text, new text)

Each old text occurs exactly once. All changes together were built in /tmp: 17 pages, no undefined references, no overfull boxes; the sheet with item 8 builds as well.

**1a. (minor) Section 1.2, sentence after Definition 1.2.** The label interval of a highest atom on the axis (-inf,0) is (s,0], and this is not contained in (-inf,0). With the text as it is, the mirror images of all half-line measures that begin with an atom (for instance equal atoms on a half-line) are missing from Theorem 1.3 (b), and the sentence after the theorem ("the k-reflectionless measures are exactly ...") is formally false. Only the open interval has to lie in I; for the axes (0,inf) and R nothing changes, and all proofs stay the same (the axis (-inf,0) is always treated by reflection).

Old:

```latex
Every family of pairwise disjoint bounded intervals $(s,s']\subset I$ is the mass structure of some measure with the mass axis $I$.
```

New:

```latex
Every family of pairwise disjoint bounded intervals $(s,s']$ with $(s,s')\subset I$ is the mass structure of some measure with the mass axis $I$; on the axis $(-\infty,0)$ the interval of a highest atom is $(s,0]$.
```

**1b. (minor) Theorem 1.3 (b).** Same point as 1a.

Old:

```latex
let $S$ be any family of pairwise disjoint bounded intervals $(s,s']\subset I$. There is
```

New:

```latex
let $S$ be any family of pairwise disjoint bounded intervals $(s,s']$ with $(s,s')\subset I$. There is
```

**1c. (minor) Section 5, first paragraph.** Same point as 1a; here it concerns the last atom of a finite system on I' = (alpha,omega).

Old:

```latex
a family of pairwise disjoint intervals $(s,s']\subset I'$.
```

New:

```latex
a family of pairwise disjoint intervals $(s,s']$ with $(s,s')\subset I'$.
```

**1d. (minor) Theorem 5.2.** Same point as 1a.

Old:

```latex
every family $S$ of pairwise disjoint bounded intervals $(s,s']\subset I$ there is
```

New:

```latex
every family $S$ of pairwise disjoint bounded intervals $(s,s']$ with $(s,s')\subset I$ there is
```

**2. (minor, credit) Section 1.3, second paragraph.** The question is due to I. Benjamini. [GK] say so themselves (Problem 1: "the following question asked by I. Benjamini"), and so does [Fe].

Old:

```latex
For equal atoms on the whole line and forces that are summable, Georgakopoulos and Kolountzakis \cite{GK} asked whether all equilibria are arithmetic progressions, and proved it if some gap has the largest or the smallest length.
```

New:

```latex
For equal atoms on the whole line and forces that are summable, Benjamini asked whether all equilibria are arithmetic progressions; see \cite[Problem~1]{GK}. Georgakopoulos and Kolountzakis \cite{GK} proved it if some gap has the largest or the smallest length.
```

**3a. (minor, wrong reference) Bibliography, [PR].** The cited article does not contain the parametrization by a point and a sign in each gap. It treats the singular part of reflectionless measures and logarithmic potentials (published abstract; in the arXiv text the word "gap" does not occur). The parametrization is in Section 2 of another article of the same authors (Proposition 2.4, formula (2.8), Proposition 2.5).

Old:

```latex
\bibitem{PR} A.~Poltoratski and C.~Remling, \emph{Reflectionless Herglotz functions and Jacobi matrices}, Comm. Math. Phys. \textbf{288} (2009), no.~3, 1007--1021; arXiv:0805.4439.
```

New:

```latex
\bibitem{PR} A.~Poltoratski and C.~Remling, \emph{Approximation results for reflectionless Jacobi matrices}, Int. Math. Res. Not. IMRN (2011), no.~16, 3575--3617; arXiv:1005.2149.
```

**3b. (minor) Section 1.3, first paragraph.** The parametrization by points and signs alone needs a condition on the spectrum: in general a singular part on the spectrum gives a further parameter (the function g in the article above); Craig also has geometric conditions.

Old:

```latex
There one prescribes the spectrum, a closed set, and parametrizes the reflectionless operators with this spectrum by a point, and a sign, in each of its gaps; see Craig \cite{Cr} and Poltoratski and Remling \cite{PR}.
```

New:

```latex
There one prescribes the spectrum, a closed set, and, if this set is sufficiently regular, parametrizes the reflectionless operators with this spectrum by a point, and a sign, in each of its gaps; see Craig \cite{Cr} and Poltoratski and Remling \cite[\S2]{PR}.
```

**4. (minor) Section 1.3, last paragraph.** Not exact: Theorem A, Theorem I, Proposition B, Corollary V*, Lemma 23.1 of [RP] are also used without proof (Corollary 1.4, Theorem 5.2, Theorem 6.6, Lemma 2.3), and they are not in the list of Section 2.

Old:

```latex
We use these facts, which are listed in Section~\ref{sec:facts}, and give complete proofs of everything else.
```

New:

```latex
We use these facts, which are listed in Section~\ref{sec:facts}, and a few other results of \cite{RP}, which are quoted where they are needed: the reduction to the line (Theorem~A there), vague limits (Lemma~23.1), and the measures without atoms (Theorem~I, Proposition~B and Corollary~V$^*$). Everything else is proved here.
```

**5. (cosmetic) Section 1.2, after (1.1).** The identity is exact, because both integrals converge absolutely; the proof of Lemma 4.1 uses it.

Old:

```latex
this integral converges absolutely, and formally $W_\nu(x)-W_\nu(x')=\int[k(x-t)-k(x'-t)]\,d\nu(t)$.
```

New:

```latex
this integral converges absolutely, and $W_\nu(x)-W_\nu(x')=\int[k(x-t)-k(x'-t)]\,d\nu(t)$ for any two such points $x$, $x'$.
```

**6. (cosmetic) Corollary 1.4.** The last clause does not say which measures are meant.

Old:

```latex
exactly the measures $c\,m_{d-1}\otimes\delta_0$ and $m_{d-1}\otimes\nu_S$, with $\nu_S$ and its images under increasing affine maps as in Theorem~\ref{thm:main}.
```

New:

```latex
exactly the measures $c\,m_{d-1}\otimes\delta_0$, $c>0$, and $m_{d-1}\otimes\nu$, where $\nu$ is one of the measures $\nu_S$ of Theorem~\ref{thm:main} or its image under an increasing affine map.
```

**7. (cosmetic) source, before Section 10.** Internal working note in a public source file.

Old:

```latex
% RESERVED for a section "Measures with (d-1)-dimensional symmetry": text R4, Theorems E and E'. In its checks; not included.
```

New:

```latex
(delete the line)
```

**8a. (minor) sheet N060, item (36), first paragraph.** Same formal point as 1a.

Old:

```latex
An atom of mass $w$ is an interval $(s,s']\subset I$ of length $w$ on which $Q$ is constant.
```

New:

```latex
An atom of mass $w$ is an interval $(s,s')\subset I$ of length $w$ on which $Q$ is constant; we write it as $(s,s']$.
```

**8b. (minor) sheet N060, item (36), Theorem.** Same point as 1a.

Old:

```latex
each family $S$ of pairwise disjoint bounded intervals $(s,s']\subset I$, without any restriction,
```

New:

```latex
each family $S$ of pairwise disjoint bounded intervals $(s,s']$ with $(s,s')\subset I$, without any restriction,
```

## 3. Optional improvements

1. Section 1.3: [GK, Section 1] says that Ulam observed equilibria with different masses that are not equally spaced (S. Ulam, Problems in Modern Mathematics, Chapter VII, Section 4; not opened by me). A half sentence would fit before "Theorem 1.3 treats arbitrary masses".
2. Section 1.3: "minimizes a confined interaction energy in every window": in [RP, Theorem 19.4] the end points of the window have to be good points.
3. Section 1.3: "the support cannot be prescribed": besides [RP, Theorem X] one can cite [RP, Theorem T*(iii)], which needs no further hypothesis.
4. Section 1.3, McCann: the potential here is convex only on each half-line; the references for this case are in [RP], at the end of Section 18.
5. Remark 10.2: add "(we omit the proofs)", or give a reference.
6. Proposition 5.1, Step 4: r_n > 0 by (5.1); one could say so before r_n^(-beta) is written.
7. The macros \Z, \N, \cH, \tN are defined and never used.

## 4. Quotations and credits

- **[RP]** (version 18, main.tex md5 4e33c81b0af091a42b4030821cf279ae; a copy was built to get the printed numbers). Compared word by word with their use: Theorems A, F, I, X, IP*, T*(iii), 19.13; Propositions B, 19.5, WI (the constant c); Corollaries M*, V*, 21.7; Lemmas 3.4, 19.1, 23.1; Remarks 2.9, 3.8. All numbers and hypotheses are correct.
- **[JNRT]** (arXiv version): the quotation from Section 5 is literally correct, the three examples and the definitions of Sections 3.2 and 3.5 as well.
- **[GK]**, **[Fe]** (arXiv versions): theorems quoted correctly; the question is Benjamini's (item 2).
- **[Cr]** (abstract and introduction): supports the sentence, under conditions on the spectrum. **[PR]**: wrong article (item 3); arXiv:1005.2149 was read in Section 2.
- **[RAD]** (Theorem 1.6 (b)) and **[UL]** (both main theorems): quoted correctly.
- Bibliographic data of [Cr], [GK], [JNRT], [Mc], [PR] and of the new reference were checked with Crossref. **Not opened:** [Mc]; the publisher's versions of [GK], [JNRT], [PR].

## 5. Sheet N060, item (36) (problem.tex md5 e42e949d7ea23245e6203898e20e97c0)

The theorem, the consequences and the header ("Described completely ...", "Further facts (a)", "Still open (c)") agree with Theorem 1.3 and Corollaries 1.4 and 1.5. Only item 8 is needed. The outline takes existence on the whole line from half-lines, the paper takes it directly from finite equilibria; both are correct. The line "draft, not yet audited as a paper" has to be updated when the paper is final.

## 6. Numerical tests (own programs, a few minutes; they are only a control)

1. Lemmas 3.4 and 3.5: random weights and exteriors, beta = 0.1, 0.5, 0.9, 3 to 26 points; 77 of 96 runs converged (all runs for beta = 0.5 and 0.9; for beta = 0.1 my solver failed in 19 of 32 runs, probably because of the very different scales). In all of them the ratios of the gaps are monotone in the stated direction (relaxation: the 29 runs with F_1 >= F_0).
2. Lemmas 4.2 and 4.3: equilibria of 25 points in a trap, weights exp(sN(0,1)), s up to 7: a(y)y^(1+beta)/N^+(y) <= 22.6 and a(y)y^(1+beta)/N(y) >= 0.29 at all points of the support, without growth in s.
3. Theorem 1.3 on R: random masses, and masses 2^j to the right with 1 to the left; symmetric and asymmetric truncations up to 1001 masses. The normalized positions of the central atoms approach one limit.

## 7. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is correct; no names of technology companies or products elsewhere; no e-mail addresses; no undefined references; all nine references are cited; my build of main.tex gives the same text as the PDF in the folder.

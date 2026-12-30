Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: paper/coefficient-problem-finite-subsystems/main.tex, md5 6cb9cadeb665feb75040de9daa7dd47f (commit babe29bbb), and main.pdf, 14 pages; sheets N142, md5 c30f06a53a0abade1ea2371e5fbc7ede, and N141, md5 9b5893c5b05198810a7ecdbb86ce34ff. Auditor 1. Started 2026-12-30 06:01 PT, finished 2026-12-30 06:21 PT. The report of auditor 2 was not opened.

All theorems, corollaries, lemmas and remarks are true as printed, and the proofs are complete; I derived every step twice. No fatal and no major issue. Four minor issues: a missing credit (Corollary 5), the union question of Section 1.2 is not covered by the uniform form in Theorem 2(b) although this is easy, the relation to the setting of the source is not stated, and the remark on Bang's argument describes a trivial case. Three cosmetic ones. All replacement texts are written out; each old text occurs exactly once; paper (15 pages, with and without the optional remark) and sheet compile with them, no number of a statement or an equation changes.

# N142 (and N141), paper audit 1 of 2: "Finite subsystems and large Banach spaces in the coefficient problem"

## 1. Statements

| statement | verdict | what I checked |
|---|---|---|
| Lemma 2.1 | VALID | grid delta = eta/(2 sqrt q); (b): error min(delta, zeta n_0^(-1/2)) |
| Lemma 2.2, weights (2.3), (2.4) | VALID | choice from block n down to 1; right side of (2.2) has norm <= R_k; diagonal subsequence in finite sets, tails uniform in n |
| Theorem 1(a) | VALID | order of the q_k; the condition for block k only concerns q_(k-1) and earlier ones; A and B do not depend on b |
| Theorem 1(b) | VALID | n_k, sum of the n_i, probability 1/6, complex scalars; a larger h is allowed |
| Theorem 2(a) | VALID | norm of z(u), operator L, (1+e)C norm(L) < 1/8, 12C^2, compactness of T, constant psi/C |
| Theorem 2(b) | VALID | both directions; see issue 2 |
| Prop. 1.1, Lemma 6.1, Remark 6.2 | VALID | constants 1/(sqrt2 C), 1/(2C+1), factor 2 |
| Theorem 3 | VALID | (6.2), (6.3), y'-y, Z is C_1-large, the compact set does not depend on n |
| Theorem 4, Lemmas 5.1-5.3 | VALID | (b): n_(k+1) = 4M e_k, sum of the delta_l; (c): Ramsey, Lemma 5.3 with 2p < s_0 |
| Corollary 5 | VALID, (a) for real scalars NOT NEW | issue 1 |
| Theorem 6(a), (b) | VALID | three terms, each <= delta; R; norm limit in (a), weak limit in (b) |
| Theorem 7, Remarks 8.1, 8.2 | VALID | all non-summable a; norms 1; Ball's theorem for sequences |
| Theorem 8, Remark 9.1 | VALID | gain 24 eps, error 16 eps, increase of P >= 16 eps, end in 18CK; also tested (Section 5) |
| Corollary 9 | VALID | (9.1)-(9.3), C_1 = 72C^6, eps_1 = 24C^4 eps, c_0 = 1/(8C^2), 41472 C^8 |
| Section 10 (1)-(3) | VALID | psi(1) = sqrt2; (S) for C = 1 and Lambda(c) for c near 1; list for a counterexample |

## 2. The four points of special care

**Uniform finite form.** (U), (S), (Q) are uniform in the dimension, and Theorem 2(b) is correct. It is stated with a bound C' for all X at once. The question printed at the end of Section 1.2 has no such bound. The audited target text proves that this makes no difference (l^2-sum of bad bodies); the paper lost this. Issue 2 brings it back.

**Limits.** No ultraproduct is used. All places:

| place | limit | why it is correct |
|---|---|---|
| 1.1 | weak* limit in X** | only a remark; it says that the limit need not be in X |
| 1.4, Lemma 5.2, Cor. 5(a) | weak limit point in l^2 of elements of a multiple of the closed body | the body is weakly compact; only coordinates are used; the result is an element of the closed body, not of X, and the text says so |
| Lemma 2.2, Theorem 1 | n to infinity, finite sets | finally constant along a subsequence, norm limit in X |
| Theorem 2(a) | f_n in (kappa+2)^(-1) T(ball) | T compact, Z reflexive, so the set is norm-compact and does not depend on n |
| Theorem 3 | g_n in the set of sums of c_l h_l | norm-compact, does not depend on n, although Z does |
| Theorem 6(a) | finite sets | norm limit |
| Theorem 6(b) | W f_n | W is weakly compact (norm limit of weakly compact operators), so the weak limit is in X |

**Splitting and bounded spill.** Theorem 1: h is fixed before A, b and C' are chosen, so A and B depend only on the system. Theorem 6: the first terms use the sum of d_i^2 and the bound B, the other two only the choice of q_k (r_k, i_k); B need not be small; no condition on d^i_j for large j is needed.

**What is answered.** The paper says in the abstract, in 1.1 and in Section 10 that the question is open and not answered, and it does not claim more. Two things are missing: that completeness is an assumption (the source does not mention it, and without it the answer is no), and that functionals with (1.1) are not more general than the orthonormal systems of the source (issue 3). I compared the quotation with the full English text of the author (a copy on the server eclass.uoa.gr, course MATH121): it is exact; the remark "large without a bound implies large with a bound" is proved there, too.

## 3. Issues in the paper

**Issue 1 (minor, credit). Section 1.4, after Corollary 5, and Section 1.7.** Corollary 5(a) for real scalars is in [CPB], Section 1.3, after Theorem 8 ("if X is finitely C-large for every C > 1, then nothing is lost for K = R ..."), there even from the dual condition. Corollary 5(b) improves [LS, Corollary 5.4] (projections bounded for all q, constant 2M_1C), which is not named.

Old (1a):

```latex
In (a) and (b) of Theorem~\ref{t:sections} the solutions have no spill at all to the other side of a cut.
```

New (1a):

```latex
For real scalars part (a) is not new: it is in \cite[Section~1.3]{CPB}, after Theorem~8 there, even under the dual condition with every constant smaller than $1$, and it follows from \cite[Theorem~5.3]{LS}, because the solutions $v$ in the proof below vanish outside of the support of $b$. Part (b) was known with $2M_1C$ in place of $M_1C$ if the projections map $\cK$ into $M_1\cK$ for all $q$ \cite[Corollary~5.4]{LS}.

In (a) and (b) of Theorem~\ref{t:sections} the solutions have no spill at all to the other side of a cut.
```

Old (1b):

```latex
As far as we know, the theorems of this paper are new; the fact that
```

New (1b):

```latex
As far as we know, the theorems of this paper are new (on Corollary~\ref{c:sections} see the remark after it); the fact that
```

**Issue 2 (minor, uniform form). Section 1.2, last sentence; Section 1.3, after Theorem 2.** See Section 2 above. Also "it would be enough to answer" should say "a positive answer". Proof of the new paragraph: if f in the l^2-sum solves the bad right side of the n-th block, then its n-th component does, and has a norm not larger than that of f.

Old (2a):

```latex
So it would be enough to answer the following question on the union of two large systems: \emph{let
```

New (2a):

```latex
So a positive answer to the following question on the union of two large systems would be enough: \emph{let
```

Old (2b):

```latex
\begin{theorem}\label{t:stable}
```

New (2b):

```latex
In (b) the uniform bound is automatic. If (U) is false for some $C$, then for every $n$ there is a body $K_n\subset B^{m_n}$ that is $C$-large on $A_n$ and on $B_n$, $A_n\cup B_n=\{1,\dots,m_n\}$, but not $n$-large on $\{1,\dots,m_n\}$. The $\ell^2$-sum of the spaces with the unit balls $K_n$, with all coordinates as functionals, satisfies \eqref{eq:B}. It is $C$-large for the union of the sets $A_n$ and for the union of the sets $B_n$, but it is not large. So (U) is true if and only if the question at the end of Section~\ref{ssec:split} has a positive answer for every $C$. In the same way one sees that a positive answer to the question of Section~\ref{ssec:question} would give a bound for the constant of largeness that depends only on $C$.

\begin{theorem}\label{t:stable}
```

**Issue 3 (minor, scope). Section 1.1.** The relation to the setting of the source. ([LS, Lemma 2.4] is the realization in L^2[0,1]; [LS, Proposition 3.7] is the incomplete example.)

Old (3a):

```latex
In the main example $X$ is a space of functions in $L^2$ of a probability space with $\|f\|_{L^2}\le\|f\|$, and $x_j(f)=(f,\psi_j)$ for an orthonormal system $\{\psi_j\}$. We write
```

New (3a):

```latex
In the main example, the setting of \cite{Na}, $X$ is a space of functions in $L^2$ of a probability space with $\|f\|_{L^2}\le\|f\|$, and $x_j(f)=(f,\psi_j)$ for an orthonormal system $\{\psi_j\}$. The general case is not more general: if $(e_j)$ is an orthonormal sequence in $L^2[0,1]$, then the functions $\sum_jx_j(f)e_j$, $f\in X$, with the quotient norm of $X/\bigcap_j\ker x_j$, form such a space, and it has the same constants of largeness (defined below) as $X$, up to an arbitrarily small increase. We write
```

Old (3b):

```latex
The question is open, and we do not answer it. The difficulty is a lack of compactness.
```

New (3b):

```latex
(He does not say that the space of functions is complete. We assume this; without completeness the answer is no \cite[Proposition~3.7]{LS}.) The question is open, and we do not answer it: Theorems~\ref{t:union} and~\ref{t:stable} reduce it to finite-dimensional statements that are open, too, and Theorems~\ref{t:sections} and~\ref{t:spill} give a positive answer under additional hypotheses. The difficulty is a lack of compactness.
```

**Issue 4 (minor). Section 1.6.** With B empty, (1.6) says that V >= c_0 on the whole space. If V is also linear and symmetric, then V is onto, K contains a ball of radius c_0/C, and the theorem is trivial; this is not Bang's argument. For linear symmetric V Bang's argument needs (1.6) only for unit vectors (change of one sign: y_j V(y)_j >= a_j^2 V_jj at a maximum). Two lines before, "solves all right sides" needs a lower bound for the norms of the x_j.

Old (4a):

```latex
Let $K$ be the coefficient body of vectors $x_1,\dots,x_m$ in a Hilbert space. Then
```

New (4a):

```latex
Let $K$ be the coefficient body of vectors $x_1,\dots,x_m$ in a Hilbert space, with $\|x_j\|\ge c>0$ for all $j$. Then
```

Old (4b):

```latex
For $B=\emptyset$, a linear symmetric positive $V$ and $\eps\to0$ this is Bang's argument.
```

New (4b):

```latex
For a linear symmetric $V$ and $\eps\to0$ this is Bang's argument; there \eqref{eq:V4} is needed only for the unit vectors $y$, because the signs can be changed one after another.
```

**Issue 5 (cosmetic). Section 1.7.** A UMD space is reflexive, so "or a UMD space" adds nothing; what [MM] has in addition is X = C(T;Y).

Old (5):

```latex
if the closed linear span of the $x_j$ in $X^*$ is reflexive \cite{MM} or a UMD space \cite{MM},
```

New (5):

```latex
if the closed linear span of the $x_j$ in $X^*$ is reflexive \cite{MM}, for $X=C(T;Y)$ with a UMD space $Y$ \cite{MM},
```

**Issue 6 (cosmetic). Abstract.** For complex scalars the bodies are in C^m, and I do not know whether the real form of (U) implies the complex one.

Old (6):

```latex
We deduce that a positive answer would follow from a statement on convex bodies in $\R^m$ with constants that do not depend on $m$:
```

New (6):

```latex
We deduce that a positive answer would follow from a statement on convex bodies in $\R^m$ (in $\C^m$ for complex scalars) with constants that do not depend on $m$:
```

**Issue 7 (cosmetic). Section 3.2.** Two terms of size R_k/8 each, plus R_k/8, would give more than R_k/3; meant is the sum.

Old (7):

```latex
and the other terms are at most $\frac18R_k$ if $q_{k-1}$ is large enough
```

New (7):

```latex
and the sum of the other terms is at most $\frac18R_k$ if $q_{k-1}$ is large enough
```

## 4. Sheets

N142 and N141 agree with the paper. The changes on N142:

**S1, S2 (minor, credit).** The same as issue 1.

Old (S1):

```latex
Consequences: if $X$ is finitely $C$-large for every $C>1$, then it is $C$-large for every $C>1$. If
```

New (S1):

```latex
Consequences: if $X$ is finitely $C$-large for every $C>1$, then it is $C$-large for every $C>1$ (for real scalars this is already in the paper \texttt{coefficient-problem-banach}, Section~1.3, of 29~December 2026). If
```

Old (S2):

```latex
(Before, this was known to us only if the sections on \emph{all} intervals
```

New (S2):

```latex
(Before, (a) was known to us only if the sections on \emph{all} intervals
```

**S3, S4 (cosmetic).** The constant of the paper, the automatic bound (issue 2), and the proof of (FD-S) => N142, which is not the one in the paper.

Old (S3):

```latex
under (FD-U) a finitely $C$-large $X$ is $C'$-large with $C'=\psi(128C^2)/C$. Moreover (FD-U) is equivalent to its infinite form: if $X$ is $C$-large for $A$ and for $B$, then it is $C'(C)$-large for $A\cup B$.
```

New (S3):

```latex
under (FD-U) a finitely $C$-large $X$ is $C'$-large with $C'=\psi(12C^2)/C$. Moreover (FD-U) is equivalent to its infinite form: if $X$ is $C$-large for $A$ and for $B$, then it is $C'(C)$-large for $A\cup B$. (It is enough that such an $X$ is always large for $A\cup B$; with $\ell^2$-sums one sees that the bound is then automatic.)
```

Old (S4):

```latex
is mapped back to the space by $S^{**}$.
```

New (S4):

```latex
is mapped back to the space by $S^{**}$. (The paper named below has a shorter proof with averages in $X$ itself, without $\ell^1$ and without the bidual.)
```

At the merge: "draft, paper audit pending" on both sheets, version and number of pages.

## 5. Tests and formal points

- `code/check_constants.py`: all checks passed, output as printed.
- Own test (`n142_AUDIT_paper_fs_1_code/twisted.py`): the process of Section 9.1 with a map V that is really not linear (Kalton-Peck map, n = 5, 40, 300, two values of eps, 360 runs): every printed inequality holds. This is a test, not a proof.
- Build: three runs, 14 pages, same text as main.pdf, no undefined references, no overfull boxes; no label twice, no uncited entry. Author line and acknowledgment in order, no e-mail address, no other names of products.
- Quotations of [LS], [CPU], [CPB], [CPR], [MM] compared with the final versions; versions correct. Ball, Bang, Enflo-Lindenstrauss-Pisier, Kalton-Peck compared with Crossref. Not opened: de Leeuw-Katznelson-Kahane.

## 6. Optional

**O1.** The sentence "We have not checked whether the finite-dimensional parts of their spaces satisfy (T1)-(T3)" can be replaced by a proof (new Remark 9.2, my own, read by nobody else). It shows that Corollary 9 treats norms that are not uniformly Hilbertian.

Old (O1a):

```latex
see also Kalton and Peck \cite{KP}. We have not checked whether the finite-dimensional parts of their spaces satisfy (T1)--(T3).)
```

New (O1a):

```latex
see also Kalton and Peck \cite{KP}. The finite-dimensional parts of the space of Kalton and Peck satisfy (T1)--(T3) in suitable coordinates, see Remark~\ref{r:KP}.)
```

Old (O1b):

```latex
By Theorem~\ref{t:bang} $K$ is $C'$-large with $C'=72C_1/c_0=72\cdot72\cdot8\,C^8$. \qed
```

New (O1b):

```latex
By Theorem~\ref{t:bang} $K$ is $C'$-large with $C'=72C_1/c_0=72\cdot72\cdot8\,C^8$. \qed

\begin{remark}\label{r:KP}
Let $A$ and $B$ be two copies of $\{1,\dots,n\}$, let $\kappa(\beta)_j=\beta_j\ln(|\beta|/|\beta_j|)$ for $\beta\in\R^n$ (and $\kappa(\beta)_j=0$ if $\beta_j=0$), $0<\eps\le(1+\ln n)^{-1}$, and let $K$ be the convex hull of all vectors $\frac13(\beta+\eps\kappa(\beta),\beta)$ with $|\beta|\le1$ and $\frac13(\alpha,0)$ with $|\alpha|\le\eps$. Then (T1)--(T3) hold with $C=3$. Indeed, $|\kappa(\beta)|\le(1+\ln n)|\beta|$, so $K\subset B^{2n}$. For $|\beta|=|y|=1$ we have
\[
|\ip{\kappa(\beta)}y-\ip\beta{\kappa(y)}|=\Bigl|\sum_j\beta_jy_j\ln\frac{|y_j|}{|\beta_j|}\Bigr|\le\frac1e\sum_j\max(\beta_j^2,y_j^2)\le\frac2e,
\]
because $\ln t\le t/e$ for $t\ge1$. As in the proof of \eqref{eq:zadd} this implies $|\kappa(\sum_i\beta_i)-\sum_i\kappa(\beta_i)|\le\frac4e\sum_i|\beta_i|$, and the first part of (T2) follows. The second part and (T1) are clear, and for (T3) one takes $\beta=y/|y|$, because $\ip{\kappa(\beta)}\beta\ge0$. In the coordinates $((v_A-v_B)/\eps,v_B)$ the norm with the unit ball $K$ is equivalent, with constants that do not depend on $n$ and $\eps$, to $|w-\kappa(\beta)|+|\beta|$ for $(w,\beta)\in\R^n\times\R^n$. This is the quasi-norm of the $n$-dimensional part of the space of Kalton and Peck \cite{KP}, which is not isomorphic to a Hilbert space. So these norms are not uniformly equivalent to Hilbert norms.
\end{remark}
```

**O2.** Section 1.7: for C close to 1 a small power of the logarithm is enough (paper `coefficient-problem-corrections`, Theorem 3(b), final). One sentence and one reference.

**O3.** (1.3) and (1.6) imply N(y) >= (c_0/C) abs(y) for y supported in A or in B. So Theorem 8 belongs to the situation of Section 10 (3), where even equations are solvable on A and on B; one could say this.

## Log
- 06:01 PT: rules, STATUS.md read; checkout of babe29bbb.
- 06:06 PT: whole paper read; first derivation of Lemmas 2.1, 2.2, Theorems 1-4, 6-8, Corollaries 5, 9, Prop. 1.1, Section 10(1): correct. Candidate issue: Corollary 5(a) is not new for real scalars (stated in [CPB] after Theorem 8, from [LS, Theorem 5.3]).
- 06:07 PT: companions compared: [LS, Theorem 5.3, Corollary 5.4, Question 1.4], [CPB, Prop. 8.1, Section 5, text after Theorem 8], [CPR, Theorem 2, Corollary 6], [CPU] (homogeneous spaces), [MM] (reflexive span). Found: [LS, Corollary 5.4] (projections bounded for all q, 2 M_1 C) is not named at Corollary 5(b). Records of the target read. Sheet N142 read (diff).
- 06:10 PT: build in order (three runs, same text, no missing labels or citations, no names of companies). Sheet N141 (diff) read. Compared with the audited text: (UP) => (FD-U) is there proved without a uniform constant (l^2-sum); the paper keeps only the uniform form. Bibliographic data checked for Ball, Bang, Enflo-Lindenstrauss-Pisier, Kalton-Peck.
- 06:11 PT: second reading of Sections 2, 3, 4 (each inequality and each limit again): correct. Cosmetic: 3.2 "the other terms are at most 1/8 R_k" should be "the sum of the other terms". To propose: non-uniform form of Theorem 2(b).
- 06:12 PT: second reading of Sections 5 and 6: correct (weak limit points in Lemma 5.2 and Corollary 5(a) only use coordinates and the closedness of the multiple of the body; the compact set at the end of Section 6.1 does not depend on n).
- 06:13 PT: second reading of Sections 7, 8, 9 (splitting of the sums, bounded spill, one right side, choice of signs with errors, twisted sums), all constants again: correct. No ultraproduct is used anywhere.
- 06:13 PT: [LS] is written for real scalars only, [CPR, Theorem 2] for both; [CPR, Corollary 6] is the case of eigenvectors (quoted correctly). To check: 1.7 "or a UMD space" (a UMD space is reflexive), complex C(T) in [CPU].
- 06:15 PT: sheets N142, N141 compared with the paper: statements agree; on N142 the date and the credit of "finitely C-large for every C > 1" have to be corrected (real scalars: paper coefficient-problem-banach, 29 December). [MM]: UMD spaces are reflexive, and X = C(T;Y) is missing in Section 1.7. Next: programs.
- 06:16 PT: program of the paper: all checks passed, output as printed. Own test (code folder, twisted.py): Theorem 8 with the non-linear map of Kalton and Peck, n <= 300: every inequality of Section 9.1 holds. By the way: these bodies satisfy (T1)-(T3) with C = 3 (short proof found; optional remark).
- 06:17 PT: place of the older statement found: [CPB, Section 1.3, after Theorem 8], real scalars, under the dual condition with every constant < 1. Pages of [Na] as in the final companion papers. A web search gave no later result on the question. Texts for the report are being written.
- 06:17 PT: full text of the source found (copy of the author's English text on the server eclass.uoa.gr, course MATH121, file "24. coe.pdf"). Compared: the quotation in Section 1.1 is exact; "large without a bound implies large with a bound" is proved there; the setting is: real functions, orthonormal system, "some other space of functions" (completeness not mentioned).
- 06:19 PT: one more wording found: Section 1.6 "For B = empty set, a linear symmetric positive V ... this is Bang's argument": with B empty (1.6) says V >= c_0 on the whole space, and then the theorem is trivial; for linear V Bang needs (1.6) for unit vectors only.
- 06:20 PT: all replacement texts written (code folder, replacements.py: 13 places in the paper, 2 optional ones included, 4 on the sheet N142); every old text occurs exactly once; paper (15 pages) and sheet (14 pages) compile, no undefined references, no number of a statement or equation changes.
- 06:21 PT: report final.

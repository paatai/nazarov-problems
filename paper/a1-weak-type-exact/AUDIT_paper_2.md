Curated by Paata Ivanisvili

# N027, paper audit 2: paper/a1-weak-type-exact (version 3, 60 pages)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 3, cosmetic 0. All theorems, propositions and lemmas are VALID as written. The three fixes concern one sentence in Section 12 and two sentences on the literature in Section 1.9.

- main.tex md5 c64aac485a3e6ef1573ce55bab8fcb91, main.pdf md5 60d3523af8b28afd433236ee440d7a64, sheet N027 (problem.tex) md5 c8ad5d773f8ed4fe2bcbd96e328d9c29; commit babe29bbb.
- Started 30 December 2026, 06:01 PT; finished 30 December 2026, 06:56 PT.
- The report of auditor 1 was not opened. No git command that writes was used; nothing in the paper was changed.

## 1. What was done

1. Every proof of the paper was derived by hand from the text. The parts that only the integrator had read (Sections 2.6 to 2.10, Remark 2.15, Section 3, Lemma 7.7) were derived twice. All thirteen points that STATUS.md names for the auditors were checked; no error was found there.
2. The certificate theorem behind the three upper bounds of Section 12 was derived (n027_E2_audit_version.md, Sections 2 to 4), and verify.cpp was compared with it line by line. The large runs were not repeated.
3. Small own programs: C*(Q) from (1.6); exact check of the seven lower-bound certificates; a lattice version of the recursion of Theorem 1.7(b).
4. The literature was compared with the sources (Section 7), the sheet with the paper (Section 8).

## 2. The points that only the integrator had read

**Section 3 (Theorems 8 and 9 of the sheet are Theorems 1.10 and 1.11 of the paper): VALID.**
- *All step weights (Lemma 3.2(b), Step 3).* The class "data of order <= n" is the right one. If a child has m_i > 1, its data have order <= n-1. Children with T_i <= p s_i can be taken with m_i = 1. The rest is a linear program on a simplex; its best vertex has the largest quotient q = T_j/s_j, and qQ <= hat g_(n-1)(z_j), so (3.5) applies. The induction hypothesis is used with q in place of p, and this is allowed, since (3.6) is claimed for all p in [0,1]. Lemma 3.3(b), C_(n-1) <= C_[n] <= C_n, then gives Theorem 1.11(a) for all step weights.
- *Lemma 3.2(b), Step 2.* The iterates are ray-convex also where y(t) <= 0, because there y(t) <= h(t z_+) and X_(y/Q)[h] = h.
- *Lemma 3.4.* The four pieces in b, the corner at c_1 and the corner at the diagonal are correct; Step 3 uses only that no triple with positive y starts in R.
- *Lemma 3.9.* The constants in (3.12) fit exactly: eta + kappa Q eta = Q eta.
- *Propositions 3.10, 3.11.* The numbers are correct: 22v <= 6C; epsilon >= 1/(2C+6) against 1/(2C+7); 1 + 0.758 kappa against 1 + 0.248 kappa.
- *Theorem 1.10 for every d.* The sequence of points in Lemma 3.12 is finite; the case q = 0 is correct (theta_A(b) <= AQ/b). Existence in the case b_infinity = C gives rho = 0 near 0, then p(C+v) <= K_2 v, against Proposition 3.11. "T(c) is empty for c different from C" (Section 2.10) uses nothing that needs d = 1.

**Remark 2.15 (C(Q) is computable for rational Q, d = 1): VALID.** Upper bounds: a rational table is checked in finitely many steps, and Theorem 1.9(b) gives rational tables. Lower bounds: with the tree, the signs, the set S and one leaf with weight 1 fixed, the conditions define polyhedra with rational data, and rational points are dense in them; E[omega 1_S] is a lower bound for the gain. Both lists can be enumerated.

**The other places where the text differs from the audited sources** (list in STATUS.md, numbers 1 to 12): all VALID, in particular Lemma 7.7 (both cases), Lemma 7.4 with Proposition 7.5, Theorem 1.7(b) with exactly K steps, Lemma 9.7, Lemma 10.2, Theorem 1.13(c).

## 3. The certificate theorem for the upper bounds in Section 12

**The logic is correct, and the program checks what the theorem needs.**
- *Theorem 2 of the text (U <= F + delta s).* Derived: concavity of W_k on every line, with the slopes at the grid lines, at the diagonal and at the side of the square ((K1)-(K3); on the side b = B one needs D_n >= O_(n-1), and this follows from O <= C <= 2D_n - O); order and convexity in p (K5); F/s nondecreasing; one jump over w = Qm, affine in w, by (K6); obstacle (K4); induction over the depth.
- *Section 3 of the text.* Derived: reduction of (K6) to pairs of vertices, the error of the extension outside the square, the inequality sqrt(R_0) + sqrt(R_1) >= sqrt(E) on a strip, the case of a sign change of g(z_+), and the contact rule.
- *Lemma 3 of the text*, C <= c_1/(1 - eta/(Q theta)): derived; it is the comparison with a scaled copy, as in Lemma 3.9 of the paper.
- *verify.cpp.* I followed every quantity: contact levels, lower hull in p, the numbers C_k(j) (they stay between O_k and the two bounds of (K2) after the minimum and the hull), the outer nodes and their error, the zero T with g(z_+) <= 0, the terms of E, the choice of theta and k. In the exact mode all inequalities are checked with rational numbers. The logs give 0 failures and the three printed bounds.
- *One point of the wording in the paper is wrong:* Issue 1.
- *Own test.* Lower approximations from my lattice program (d = 1, Q = 2, mesh 1/32, 512 levels): U(2,2,2) >= 0.67325; the certificate has U(2,2,2) <= 0.67439. This agrees with 4.571677 <= C(2) <= 4.612177.

## 4. All statements

| Statement | Verdict |
|---|---|
| Theorems 1.1, 1.2 (function r, formula for U*, C* = lim r) | VALID |
| Theorem 1.3 (size of C*) | VALID |
| Theorem 1.4 (all dimensions, strict inequality) | VALID |
| Theorem 1.5 (values on a part of the domain) | VALID |
| Theorem 1.6 (Q to 1, Q to infinity) | VALID; for signs and d = 1 part (c) uses [MTS] |
| Theorem 1.7 (least solution, recursion) | VALID |
| Theorem 1.8 (the constant for every given Q) | VALID |
| Theorem 1.9 (certificates), (a)-(d) | VALID; for multipliers in [-1,1] it uses [MTS] |
| Theorem 1.10 (characterization of the constant), every d | VALID |
| Theorem 1.11 (bounded number of jumps; exponents), every d | VALID (the proof gives 66 in place of 486) |
| Theorem 1.12 (differential form) | VALID |
| Theorem 1.13 (definability), (a)-(c) | VALID |
| Lemma 2.1, Remark 2.2, Lemmas 2.3-2.6, Proposition 2.7, Lemma 2.8, Remark 2.9, Lemmas 2.10-2.14, Remark 2.15 | VALID |
| Lemmas 3.1-3.4, Propositions 3.5, 3.6, Lemmas 3.7-3.9, Propositions 3.10, 3.11, Lemma 3.12 | VALID |
| Section 4 (all steps) | VALID |
| Lemmas 5.1-5.7, Remark 5.8, Lemma 5.9, Proposition 5.10, Lemma 5.11, Proposition 5.12, Remark 5.13 | VALID |
| Lemmas 6.1-6.3 | VALID |
| Lemmas 7.1-7.4, Proposition 7.5, Lemmas 7.6, 7.7 | VALID |
| Theorem 8.1, Lemmas 8.2-8.6, conditions (A), (B), (C) | VALID |
| Lemmas 9.1-9.7 | VALID |
| Lemmas 10.1, 10.2, Proposition 10.3, Sections 10.3, 10.4 | VALID |
| Lemmas 11.1-11.6, statements after Theorem 1.13 | VALID |
| Section 12: values of C*, lower bounds, upper bounds | numbers correct; wording of one sentence: Issue 1 |

Remark 2.2 was checked by reading only.

## 5. Issues

### Issue 1 (minor). Section 12, "Upper bounds in decimals": the error of the certificate

The paper says that F satisfies the main inequality "up to a small known error". A reader must then ask whether the error is added in every generation of the tree; with an error in the main inequality the bound would not follow without a further argument. The certificate is better than that: for starting points in the square the main inequality holds exactly, and the error delta occurs only in the comparison with the values at the leaves. So U <= F + delta s. The sentence with eta also mixes the bound for F with the bound for U.

Old (main.tex, line 2638):

```latex
The certificate is a function $F(z,s)=\min_k(W_k(z)+p_ks)$, piecewise bilinear in $z$, which satisfies the main inequality of dyadic trees (two children with the weights $\frac12,\frac12$) up to a small known error, and $F(z,s)\le\frac sQ\eta-\theta|x|$ for $\max(a,b)\ge c_1$. As in the proof of Lemma~\ref{lem:rescaled}, a bound of this form for $U$ gives $C(Q)\le c_1\bigl(1-\frac\eta{Q\theta}\bigr)^{-1}$.
```

New:

```latex
The certificate is a function $F(z,s)=\min_k(W_k(z)+p_ks)$, piecewise bilinear in $z$ on a square $[0,B]^2$. If the starting point $z$ is in this square, $F$ satisfies the main inequality of dyadic trees (two children with the weights $\frac12,\frac12$) without error; at the leaves $F$ is at least the value of the leaf up to a small known error $\delta$. This error enters only once, not in every generation, so $U(z,s)\le F(z,s)+\delta s$. For one level $k$ we have $W_k(z)\le-\theta|x|$ for $\max(a,b)\ge c_1$. Hence $U(z,s)\le\frac sQ\eta-\theta|x|$ there, with $\eta=Q(p_k+\delta)$. As in the proof of Lemma~\ref{lem:rescaled}, this gives $C(Q)\le c_1\bigl(1-\frac\eta{Q\theta}\bigr)^{-1}$.
```

### Issue 2 (minor). Section 1.9: what is proved in [Os17]

The paper says that Osekowski proved the bound "for general martingale transforms by predictable multipliers". This is not in the article. Theorem 1.2 there is for the Brownian filtration (all martingales have continuous paths). Theorem 5.3 is for beta-regular trees, that is, every child has relative measure between 2^(-beta) and 1 - 2^(-beta), and the bound is c 2^beta [w](1 + log(2^beta [w])). For dyadic cubes beta = d. So general filtrations are not covered, and the constant depends on the dimension. The difference matters here, because the paper is about the dimension-free constant.

Old (main.tex, line 370):

```latex
Os\k{e}kowski \cite{Os17} proved it for general martingale transforms by predictable multipliers with explicit special functions for a dual $L^p$ estimate and extrapolation.
```

New:

```latex
Os\k{e}kowski \cite{Os17} proved it with explicit special functions for a dual $L^p$ estimate and extrapolation, for stochastic integrals in the Brownian filtration and for transforms by predictable multipliers on regular trees; for dyadic cubes in $\R^d$ the constant in his bound contains the factor $2^d$ (Theorem~5.3 there).
```

### Issue 3 (minor). Section 1.9: credit for the lower bound of order Q log Q

The abstract of [IV17] begins: "Following the ideas of [12]", and [12] is Lerner, Nazarov, Ombrosi, On the sharp upper bound related to the weak Muckenhoupt-Wheeden conjecture, where the order Q log Q is proved for the Hilbert transform. This article is not cited.

Old (main.tex, line 370):

```latex
the order $Q\log Q$ in \cite{IV17}, and $\liminf
```

New:

```latex
the order $Q\log Q$ in \cite{IV17}, by the method of Lerner, Nazarov and Ombrosi \cite{LNO} for the Hilbert transform, and $\liminf
```

Old (main.tex, line 2661):

```latex
\bibitem[LOP]{LOP} A.~K. Lerner,
```

New:

```latex
\bibitem[LNO]{LNO} A.~K. Lerner, F.~Nazarov, and S.~Ombrosi, \emph{On the sharp upper bound related to the weak Muckenhoupt--Wheeden conjecture}, Anal. PDE \textbf{13} (2020), no.~6, 1939--1954, \href{https://doi.org/10.2140/apde.2020.13.1939}{doi:10.2140/apde.2020.13.1939}; arXiv:1710.07700.
\bibitem[LOP]{LOP} A.~K. Lerner,
```

## 6. Optional improvements

**O1.** Theorem 1.11(a) with 66 in place of 486; the proof gives it (Proposition 3.6).

Old (main.tex, line 303):

```latex
C-C_{[n]}>2Q\Bigl(\frac{\kappa^2}{486}\Bigr)^{n+1}\qquad(n=0,1,2,\dots).
```

New:

```latex
C-C_{[n]}>2Q\Bigl(\frac{\kappa^2}{66}\Bigr)^{n+1}\qquad(n=0,1,2,\dots).
```

Old (main.tex, line 1050):

```latex
Hence $C-C_{[n]}\ge C_{n+1}-C_n$, and this is more than the claim (with $66$ in place of $486$).
```

New:

```latex
Hence $C-C_{[n]}\ge C_{n+1}-C_n$, and this gives the claim.
```

On the sheet: 486 occurs in Theorem 9(a) and in the outline of its proof.

**O2.** [LOP] is the only article with a DOI that is printed without one.

Old (main.tex, line 2661):

```latex
Math. Res. Lett. \textbf{16} (2009), no.~1, 149--156.
```

New:

```latex
Math. Res. Lett. \textbf{16} (2009), no.~1, 149--156, \href{https://doi.org/10.4310/MRL.2009.v16.n1.a14}{doi:10.4310/MRL.2009.v16.n1.a14}.
```

**O3.** The macros \N and \conv are defined and never used; delete the two lines (lines 22 and 34).

**O4.** The abstract has about 2500 characters; arXiv allows 1920. A version with 1689 characters:

```latex
Nazarov, Reznikov, Vasyunin and Volberg asked for the Bellman function $B_Q$ of the weak-type $(1,1)$ inequality for dyadic martingale transforms with weights of $A_1$ characteristic at most $Q$, and for the best constant $C(Q)$. We solve the problem for arbitrary finite filtrations: for every $Q>1$ the function is explicit in terms of one function of one variable, which is defined by a recursive integral equation; the best constant $C^*(Q)$ is the limit of this function at the end point, and $C^*(Q)=2Q\log Q+o(Q)$ as $Q\to\infty$. This is also the limit for dyadic cubes in $R^d$ as $d\to\infty$. For fixed $d$ the function is the least solution of a system of obstacle problems in the plane that is ordered by one parameter. A recursion converges to it with an explicit error and gives lower and upper bounds that converge to the best constant; we do not know a formula for the constant. We characterize it as the only number $c$ for which a concave function on $[0,c]$ fits over the Bellman function in a certain way. Weights with boundedly many nested jumps never give the constant. The constant is continuous in $Q$ and strictly smaller than $C^*(Q)$. For dyadic intervals $C(Q)=2Q+(1/6+o(1))(Q-1)^2\log_2^2(1/(Q-1))$ as $Q\to1$ and $C(Q)=(4/(8-e)+o(1))Q\log Q$ as $Q\to\infty$. We prove two negative results for every $Q>1$, also in $R^d$: the main inequality in differential form, with the known boundary values, has a least solution that is different from $B_Q$; and $B_Q$ is not definable in any o-minimal expansion of the real field, so it is not given by finitely many formulas with algebraic functions, powers, $\exp$, $\log$ and real-analytic functions on compact boxes.
```

**O5.** One more sentence in Section 1.9 would help a reader who thinks of general filtrations: Domelevo and Petermichl, Continuous-time sparse domination, arXiv:1607.06319, treat differentially subordinate martingales with jumps for 1 < p < infinity; the weak-type bound with A_1 weights is not stated there (I read the introduction only).

**O6.** The logs in code_E contain sharper verified runs: C(2) <= 4.599202 (same method, exact), and with another method (folder wedge) C(1.5) <= 3.224356 (exact), C(2) <= 4.576400 and C(3) <= 7.526565 (80-bit). The wedge method has no audit that I know of. I would keep the three printed numbers until it has one.

All replacements (Issues 1-3, O1-O3) were built together in a copy: 60 pages, no undefined references, no overfull boxes.

## 7. Quoted results and literature

| Item | What I compared | Result |
|---|---|---|
| [NRVV18], arXiv version | TeX file and PDF (25 pages) | quotation of Section 3.2, p. 16, exact; Theorem 2.4, Remark 2.5, Lemma 3.1, seven properties, 1/515 for Q >= 4: correct; the two commented-out lemmas are there, the first one without proof, and agree with Theorem 1.5 |
| [NRVV18], printed article | PDF of the publisher | both quotations on p. 2095 exact; the passage "too difficult" is not there |
| [NRVV15] | arXiv text | quoted correctly (also the sentence on the sheet) |
| [Os17] | author's copy | misquoted: Issue 2 |
| [Os21] | author's copy, Theorem 1.1 | 1/432 for signs: correct |
| [IV17] | arXiv, abstract and introduction | order Q log Q: correct; Issue 3 |
| [SlV], [NVV22], [CCRS], [KaRu] | arXiv, abstracts and introductions | quoted correctly |
| [BL] | record and first page at Math-Net | correct |
| [MTS] | paper/weak-type-multipliers in this repository | its theorem on the Bellman functions is what is used |
| all items with a DOI | Crossref | authors, titles, volumes, pages correct |

Not opened: [Bu84], [ClM], [CLR], [Dr], [DrM], [HJ], [LiS], [LOP], [Spei]. The facts used from [Dr], [DrM], [LiS] (a definable function of one variable is C^1 off a finite set; it is real-analytic off a finite set in R_an,exp and in its Pfaffian closure) are standard. All 20 references are cited.

A short search (30 December 2026) found no result on the exact constant or on the limit of C(Q)/(Q log Q).

## 8. The sheet N027

I compared all statements, tables and outlines (530 lines) with the paper: they agree. Theorem 8 is Theorem 1.10, Theorem 9 is Theorem 1.11. The sheet quotes [Os17] correctly. Proposed changes after the paper audits:

1. Section 2, first item. Old: `$C(Q)\gtrsim Q\log Q$ (\cite{IV17}, preprint; one of its authors is the curator of this collection)`. New: `$C(Q)\gtrsim Q\log Q$ (\cite{IV17}, preprint, by the method of \cite{LNO} for the Hilbert transform; one of its authors is the curator of this collection)`, with the bibliography item of Issue 3.
2. "State of the checks". Old: `The remark on rational $Q$ after Theorem~\ref{t:cert} is new and has not been audited.` New: `The remark on rational $Q$ after Theorem~\ref{t:cert} was checked in the paper audit only.`
3. The same place, after `The first and the last of these proofs were found by auditors.` add: `In the paper audit all of these points were derived again line by line.`
4. After the table of numbers. Old: `They passed one hostile audit; an independent second proof does not exist.` New: `They passed one hostile audit, and a second reader checked the proof of the certificate theorem and the program; an independent second proof does not exist.` Then also at the end of "State of the checks": `and the three upper bounds passed one hostile audit only` becomes `and the three upper bounds passed one hostile audit and a second check of the logic`.
5. If O1 is accepted: 66 in place of 486 (two places).

I did not check Sections "Question (a)" and "The leading term" of the sheet again, except that the statements agree with Theorem 1.6(c).

## 9. Formal points

- Own build (three runs): 60 pages, no undefined references, no overfull boxes; the text agrees with main.pdf of the folder. Two underfull boxes in the bibliography. The titles of Sections 2.7, 8.1 and 9.2 give harmless hyperref warnings (mathematics in a title without texorpdfstring).
- First line, author line and pdfauthor "Curated by Paata Ivanisvili"; the sentence "The proofs in this paper were generated using Grok Bot using Grok Build." is in the Acknowledgments. No other product names, no e-mail addresses, no comments in the source except the first line. No duplicate labels.

## 10. Numerical tests

- C*(Q) from (1.6), own program with extrapolation: 4.36344 (Q = 1.5), 6.76626 (Q = 2), 24.152 (Q = 5). Section 12 has 4.3634, 6.7663, 24.152.
- Theorem 1.9(c), exact check of the hypotheses for the seven files certF_Q*.json (the lower bounds of U at the nodes are taken from the files): valid; c = 2.1077845, 2.2220957, 2.4605235, 3.2181909, 4.5716772, 7.5034133, 10.6505049; 144, 149, 155, 136, 104, 91, 86 nodes. The printed digits are correct, also after the step from Q' to Q for Q = 1.05 and 1.1.
- Own lattice program (recursion of Theorem 1.7(b), lower approximations): at all nodes of the files for Q = 1.5, 2, 3 my values are below the stored values, by at most 0.0004, 0.0006 and 0.0018 (for Q = 2: 0.0036, 0.0021, 0.0006 for the meshes 1/8, 1/16, 1/32). So the stored values are plausible; this is a test, not a proof.

Curated by Paata Ivanisvili

# N054, paper audit 2 of paper/pv-cauchy-arcs (version 1, 20 pages)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major point. All theorems and all proofs are correct. Necessary: 5 minor points (items 1–5; items 3b, 5b and 5c go with 3 and 5), 4 cosmetic ones (items 6–9), and 2 changes of the credits on the sheet N054 (S1, S2) with one cosmetic one (S3).

main.tex: md5 686b5fb0dac4b7ab88ca74353dcc474b (the same file is on the branch at 09695f6c1). Finished: 30 December 2026, 03:13 PT. The report of the first auditor was not opened. Nothing in the paper or on the sheet was changed. All replacement texts below were applied to a copy: it compiles without warnings (21 pages), and every old text occurs exactly once.

## 1. The statements

Every proof was derived again line by line. "VALID" means: statement and proof are correct as printed, up to the numbered items in Section 3.

| Statement | Result | What was checked |
|---|---|---|
| Lemma 2.1 (root) | VALID | \(\rho_-=-\rho_+\) (simple zero of \(\prod(z-c)\) at an odd vertex), growth \(z^k\), sign fixed by the connected set \(\mathbb C\setminus P\) |
| Lemma 2.2 (class \(K(E)\)) | VALID | (i), (iii); (ii): \(\int_B\frac{dA}{|z-w|}\le2\sqrt{\pi|B|}\), the bounds \(2\pi\) and \(2\pi\delta/|w-p|\), the cone inequality, weak type \((1,1)\) and density of smooth functions give the small \(o\), sign in the Plemelj formula; (iv): choice of the radii, Green's formula with orientation, errors \(O(t\lambda_t)\) and \(O(\lambda_t^2)\) |
| Theorem 1.1 (formula) | VALID | both directions; principal value at every \(x\in E\setminus P\), not only almost everywhere |
| Theorem 1.2 (decision) | VALID | (a)–(f); (c) with Green's formula; (e) with \(\zeta=z+\rho\); (f) \(z_0=z+ai\rho_+/\tau\), \(a\ge0\) |
| Lemmas 3.1, 3.2, Proposition 3.3 | VALID | count \(\sum d(p)=r+2\) over odd numbers, maximum principle for bounded components, vertices of degree 1 |
| **Theorem 1.3 (when unique)** | VALID | all seven steps of Section 4 on paper, and numerically (Section 2) |
| Lemma 5.1, Lemma 5.2, Remark 5.3 | VALID | weights \(\pi/2,0,\pi\) of the corners, angle sum \((r+2)\pi\), \(r+2=d_h+2b\) |
| Theorem 1.5 (trees) | VALID WITH FIX | (a): items 4, 5; (c): item 3; (b), (d), (e) as printed; last sentence of (e) with the orders \(e-2\) and \(3e-2\) |
| Theorem 1.6 (circles) | VALID | \(z^2F^2\) is real on infinitely many points of the circle, double pole at 0 |
| Lemma 7.1, 7.2, 7.3, 7.4, 7.5 | VALID | count \(2s+l+\mu\le n+s+\mu-1\); the group \(R\); cone image and Rouché; Laurent series in 7.5(b), both cases |
| Theorem 1.7 (rigid) | VALID | Section 7.5, Steps 1–5; wording of Step 4: item 6 |
| Corollaries 1.8, 1.9, Proposition 1.10 | VALID | |
| Abstract | VALID WITH FIX | two sentences: items 1, 2 |

### Theorem 1.3 in detail (only its author and the integrator had read it)

I derived every step twice, on paper, before and after the numerical test.

1. *Step 1.* \(K\) is a field because \(E\) has no isolated points; \(K\cap\mathbb C=\mathbb R\), so \(Q/Q_1\) is not constant for some \(Q\). \(K+iK=\mathbb C(s)\) by Lüroth. The conjugation \(A\) maps \(\mathbb C(s)\) onto itself, so \(A(s)=M(s)\) with a Möbius map; \(\overline x=M(x)\) at infinitely many values of \(s\) on \(E\), and an anti-conformal Möbius map with three fixed points is a reflection. Hence \(p=L(s)\in K\) and \(K=\mathbb R(p)\). Correct.
2. *Step 2.* \(\tau p'\) is real and \(\tau F_{1,+}\) is imaginary, so \((F_1/p')^2\le0\) on \(E\) and belongs to \(K\). Order formula correct, also at infinity: \(-2\).
3. *Step 3.* \(e(\operatorname{ord}+2)=0\) exactly at \(\infty\); so \(p^{-1}(p(\infty))=\{\infty\}\). The case \(p(\infty)\notin\mathbb R\cup\{\infty\}\) is excluded by the conjugate point. Correct.
4. *Step 4.* Non-real points of odd order: ramification at least \(q\) against \(\deg p'=q-1\). Correct. \(c>0\), \(Q_0\) is a polynomial, \(\deg R_0=2\deg Q_0+2\). Correct.
5. *Step 5.* \(\mathbb C\setminus p^{-1}(E_0)\) is connected, \(F_1=F_0(p)p'\), and \(F_1\) jumps at all but finitely many points of \(p^{-1}(E_0)\). Correct.
6. *Steps 6, 7.* The bijection \(\widetilde Q\mapsto p^*\nu_{\widetilde Q}\), \(\dim V(E)=n_0\), the sign \(i/\rho_{0,+}=(-1)^{n_0-i}/|\rho_0|\), and one zero in each \([\beta_i,\alpha_{i+1}]\). Correct.

The other proofs with few readers were also read twice: Theorem 1.2(d), (e), Proposition 3.3, Theorem 1.5(b) and the last sentence of (e), Proposition 1.10. I found no gap.

## 2. Numerical tests (programs and output: n054_AUDIT_paper_arcs_2_code/)

- `matrix.py`, Theorems 1.2(b), (c) and 1.3: null space of \(M(E)\) for \(E=p^{-1}(E_0)\). Found dimensions 4 (four real intervals; here \(K=\mathbb R(z)\)), 1 (cross), 1 (\(z^3\), one interval), 2 (\(z^3\), two intervals), 3 (general cubic, three intervals), and 0 for a set that is no such preimage. All as the theorem says.
- `two_arcs.py`, `two_arcs_2.py`: a generic example with two arcs, \(\mathcal C\nu=(z-z_0)/\rho\), end points \(-1.7-0.25i\), \(-0.35+0.55i\), \(0.45-0.5i\), \(1.8+0.3i\), \(z_0\approx0.0321+0.0295i\). The arcs were computed as trajectories (error \(2\cdot10^{-14}\) at the end points). All rays of Theorem 1.2(f) meet in \(z_0\) (error \(10^{-15}\)); \(\dim V(E)=1\); \(\nu\in N(E)\). Two descents go from \(z_0\) to inner points of the two arcs. So the tree has \(6=5\cdot2-4\) edges, with the lengths 1.2253, 0.3186, 0.3320, 1.2657 (sum \(\pi\)) and 0.1464, 0.1755. The dimension of \(N(E)\) cannot be seen numerically, because the kernel is analytic.
- Independent count for Theorem 1.5(e): \(2N\) end points, \(N-1\) zeros and the mass are \(6N-1\) real parameters; minus 4 (affine maps), minus \(N-1\) (real masses of the arcs) gives \(5N-4\).

## 3. Necessary changes in the paper

### Item 1 (minor): abstract (line 44)

False as printed: the positive multiples of one solution are infinitely many measures. Corollary 1.8 is correct ("no two of which are proportional").

Old:

```latex
Such arcs carry infinitely many positive measures of this kind if and only if they contain the full preimage of an interval under a polynomial.
```

New:

```latex
Such arcs carry infinitely many pairwise non-proportional positive measures of this kind if and only if they contain the full preimage of an interval under a polynomial.
```

### Item 2 (minor): abstract (line 44)

The null space of \(M(E)\) decides only about real measures; Theorem 1.2(a) needs the sign of the density as well.

Old:

```latex
A finite linear system decides whether given arcs carry a positive measure of this kind, and this measure is unique
```

New:

```latex
A finite linear system and a sign condition decide whether given arcs carry a positive measure of this kind, and this measure is unique
```

### Item 3 (minor): Theorem 1.5(c) (line 132)

\(\nu_T\) is fixed only up to maps \(z\mapsto az+b\), by (b). So a given solution need not be \(\nu_T\) itself. The proof (Step 1) says it correctly. The sentence at the end of Section 5.4 is adapted in 3b.

Old:

```latex
\item[(c)] Every positive solution that fills a finite graph is $\nu_T$ for exactly one marked plane tree $T$.
```

New:

```latex
\item[(c)] Every positive solution that fills a finite graph is the image of $\nu_T$ under a map $z\mapsto az+b$, $a\ne0$, for exactly one marked plane tree $T$.
```

### Item 3b (minor): Section 5.4, Conclusion (line 468)

Goes with item 3.

Old:

```latex
If $\nu$ is $\nu_T$ and also $\nu_{T'}$, then $T=T_\nu=T'$ by Step 2.
```

New:

```latex
If $\nu$ is the image of $\nu_T$ and also of $\nu_{T'}$ under maps $z\mapsto az+b$, then it has the properties in (a) for both trees, and $T=T_\nu=T'$ by Step 2.
```

### Item 4 (minor): Theorem 1.5(a) (line 130)

\(D\) is introduced only as "a closed set". With \(D'=D\cup E\) in place of \(D\) all properties in (a) hold, too, so the claims \(D'=D\) and \(D'\subset D\) in Section 5.4, Step 2, are not true as printed. The tree is not affected. Moreover Step 2(ii) uses that \(U\) is strictly increasing along a vertical edge, not only that its values at the ends differ by the length. Both points are settled if (a) says it.

Old:

```latex
Every vertical edge is mapped onto an arc along which $\nabla U$ is tangential, and $U$ grows on it by the length of the edge, from the lower to the upper end.
```

New:

```latex
The vertical edges are mapped onto arcs whose union is $D$. Along each of these arcs $\nabla U$ is tangential, and $U$ is strictly increasing from the lower to the upper end and grows by the length of the edge.
```

### Item 5 (minor (credit)): Section 1.8, "Quadratic differentials" (line 188)

[MFR] is quoted for Theorem 5.1 only. It contains much more that belongs here: its critical measures satisfy \(C(\nu)=0\) at the regular points of the support (Lemma 5.10), positive ones have a support with connected complement (Proposition 5.21; here Proposition 3.3(b)), positive measures with a rational \((\mathcal C\nu)^2\) are critical (Proposition 5.23), so by Theorem 1.1 the measures of Theorem 1.5 are exactly the positive critical measures for finite sets; for three points they are all described (Theorem 8.16), and for more points a description by cells with the masses of the arcs as coordinates is stated (Section 9.2). Also, [STT] and [BS] give a criterion for the existence of a positive measure, not only its uniqueness (the sheet says so, the paper does not). I read all these passages in the arXiv versions.

Old:

```latex
see Mart\'inez-Finkelshtein and Rakhmanov \cite[Theorem~5.1]{MFR}. Shapiro, Takemura and Tater \cite{STT} and Baryshnikov and Shapiro \cite{BS} characterize the rational functions $R$ for which there is a real measure with $(\cC\nu)^2=R$, and they show that at most one such measure is positive.
```

New:

```latex
see Mart\'inez-Finkelshtein and Rakhmanov \cite[Theorem~5.1]{MFR} (we quote the arXiv version). They study the measures that are critical for the logarithmic energy with respect to all smooth variations of the plane that fix a finite set $A$. For such a measure $C(\nu)=0$ at all regular points of the support \cite[Lemma~5.10]{MFR}, and if it is positive, the complement of the support is connected \cite[Proposition~5.21]{MFR}. Conversely, a positive measure with a rational $(\cC\nu)^2$ is critical with respect to the set of the poles \cite[Proposition~5.23]{MFR}; by Theorem~\ref{thm:formula} this applies to every positive solution that fills a finite graph. So these solutions are the positive measures that are critical with respect to some finite set. If $A$ has three points, all of them are described in \cite[Theorem~8.16]{MFR}; for larger $A$ a description by finitely many cells, with the masses of the arcs as coordinates, is stated in \cite[Section~9.2]{MFR}, and a part of it is proved there. In these results the set $A$ is given. In Theorem~\ref{thm:decision} the arcs are given, and in Theorem~\ref{thm:trees} neither of them is. Shapiro, Takemura and Tater \cite{STT} and Baryshnikov and Shapiro \cite{BS} characterize the rational functions $R$ for which there is a real measure with $(\cC\nu)^2=R$. They show that at most one such measure is positive, and they decide by the critical graph of $-R\,dz^2$ whether there is a positive one; see \cite[Section~2]{STT} and \cite[Section~6]{BS}, again in the arXiv versions.
```

### Item 5b (minor (credit)): Section 1.8, "Connected graphs" (line 190)

Goes with item 5: for a given set \(A\) several components are treated in [MFR], too; new is the parametrization.

Old:

```latex
New is the case of several components, that is, the vertical edges with their free lengths and the rules (T1)--(T3).
```

New:

```latex
New, as far as we know, is the parametrization by free data for several components, that is, the vertical edges with their free lengths and the rules (T1)--(T3).
```

### Item 5c (cosmetic): bibliography, [STT]

Goes with item 5.

Old:

```latex
Comm. Math. Phys. \textbf{311} (2012), no.~2, 277--300.
```

New:

```latex
Comm. Math. Phys. \textbf{311} (2012), no.~2, 277--300; arXiv:0904.0650.
```

### Item 6 (cosmetic): Section 7.5, Step 4 (line 650)

The equation is shown only for \(x\) with \(\widehat V(x^\pm)\notin B_1\). The exceptions are finitely many points and gaps; one sentence is missing.

Old:

```latex
On $E$ we get $\overline{p(x)}=\alpha p(x)+\gamma$.
```

New:

```latex
Hence $\overline{p(x)}=\alpha p(x)+\gamma$ for these $x$. On every arc $G_j$ they form a non-empty open set, because $\nu_1(G_j)>0$, and $p$ is real-analytic on $G_j$. So the equation holds on $E$.
```

### Item 7 (cosmetic): Section 1.2, after Theorem 1.1 (line 80)

A statement without proof or reference. It is part (E)(c) of the sheet with \(p(z)=z\).

Old:

```latex
every compact set of positive length in $[0,1]$ carries a positive solution.
```

New:

```latex
every compact set of positive length in $[0,1]$ carries a positive solution \cite[part~(E)(c)]{N054}.
```

### Item 8 (cosmetic): Section 1.1 (line 58)

The quotation is on page 4 of the arXiv version; the journal pages are 599--638.

Old:

```latex
\cite[p.~4]{JN}
```

New:

```latex
\cite[p.~4 of the arXiv version]{JN}
```

### Item 9 (cosmetic): Section 1.8, "Preimages of intervals" (line 192)

Part (E)(d) of the sheet assumes a compact support, and the full preimage is that of a set of positive length, up to length zero.

Old:

```latex
On a real-algebraic curve already one positive solution forces the curve to contain a full preimage \cite[part~(E)(d)]{N054};
```

New:

```latex
On a real-algebraic curve already one positive solution with compact support forces the curve to contain, up to a set of length zero, the full preimage of a set of positive length on the line \cite[part~(E)(d)]{N054};
```

## 4. The sheet N054

I compared (J)(a)–(e) and (L)(a)–(d) with Theorems 1.1–1.3, 1.5–1.7, Corollaries 1.8, 1.9 and Proposition 1.10, sentence by sentence. They agree. Where the paper is imprecise (items 1–3), the sheet is correct: (L)(c) says "no two of them proportional", (J)(b) has the sign condition, (J)(d) says "up to maps \(z\mapsto az+b\)". The rules (R1)–(R3) are (T1)–(T3). (L)(e) is announced only; the paper does not claim it. The two lists at the end of *Our progress* and the parts (A), (B), (C)(b), (C)(c), (E)(b), (E)(d) that the paper quotes say what the paper says of them (for (E)(d) see item 9). The audit line and the entry of the paper are to be updated by the merger (version, 21 pages, audits).

### S1 (necessary (credit)): item "Novelty and credit for (J), (L) and (E)(d)" (line 282)

The same credit as in item 5.

Old:

```latex
for the existence and the uniqueness of a positive measure with a given rational $(\mathcal C\nu)^2$ see \cite{STT12,BaSh21}.
```

New:

```latex
for the existence and the uniqueness of a positive measure with a given rational $(\mathcal C\nu)^2$ see \cite{STT12,BaSh21}. By (J)(a) and \cite[Theorem~5.1, Lemma~5.10, Proposition~5.23]{MFR11} the positive measures in (J) are exactly the positive measures that are critical with respect to some finite set $A$. If $A$ is given and has three points, all of them are described in \cite[Theorem~8.16]{MFR11}; for larger given $A$ a description by finitely many cells, with the masses of the arcs as coordinates, is stated in \cite[Section~9.2]{MFR11}, and a part of it is proved there. In (J)(b) the arcs are given instead, and in (J)(d) neither $A$ nor the arcs.
```

### S2 (necessary (credit)): same item (line 282)

Goes with S1.

Old:

```latex
New is the case of several components: the vertical edges, their free heights, and the rules (R1)--(R3).
```

New:

```latex
New, as far as we know, is the parametrization by free data for several components: the vertical edges, their free heights, and the rules (R1)--(R3).
```

### S3 (cosmetic): entry of this paper (line 392)

The paper quotes the existence of the measures on circles in (J)(e) from (E)(b).

Old:

```latex
Paper with the complete proofs of (J) and of (L)(a)--(d):
```

New:

```latex
Paper with the complete proofs of (J) and of (L)(a)--(d) (for (J)(e) it quotes the measures on circles from (E)(b)):
```

## 5. References and credits

| Reference | Data | Content |
|---|---|---|
| [JN] | correct | opened (arXiv); quotation literal, p. 4 of the arXiv version (item 8); "measure" means non-negative there, as the paper says |
| [MPV] | correct | opened, published version: p. 290 "remains an open problem", p. 306 the question on comb-like domains |
| [MFR] | correct | opened (arXiv): Theorem 5.1 correct; more to credit (item 5) |
| [STT], [BS] | correct | opened (arXiv 0904.0650, 1611.09494): existence, uniqueness, and a criterion for positivity (item 5) |
| [OP], [Ta] | correct | [OP] opened: Theorem 3, Remark 2 correct; it confirms the statement on [Ta]; of [Ta] I read the abstract and the erratum |
| [CER] | correct | opened: Section 2, Stahl's theorem, preimages (Schiefermayr) |
| [EY] | correct | opened (arXiv) |
| [Sa], [Ali] | correct | abstracts read; [Sa] is as described (condition \(o(\lambda^{-1})\), Cauchy \(A\)-integral) |
| [Al], [Bi], [B], [Ca], [CMM], [So], [Str] | correct | not opened; data compared with Crossref |
| [Mu] | correct | not opened; the chapter "Inversion formulae for arcs" exists (pp. 249–260) |
| [Ste] | correct | Section I.7.3, Corollary 2 (p. 36) is the weak type (1,1) of the truncated maximal operator |
| [S], [L], [N054] | correct | on the branch: [S, Corollary 1.1(a)] is as quoted |

Searches for earlier statements of Theorems 1.2, 1.3, 1.6, 1.7 found nothing. The sentence "We do not know an earlier statement ..." can stay.

## 6. Formal points

Build from a clean copy: 20 pages, no warning, no overfull box. First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgment sentence is the prescribed one; no other product or company name, no e-mail address, no undefined reference.

## 7. Optional improvements (tested together with Section 3: 21 pages, no warning)

**O1**, after Theorem 1.5: a second way to count the parameters. Old:

```latex
In the generic case of $N$ disjoint arcs there are $5N-4$ free parameters: $5N-5$ for the set $E$ up to maps $z\mapsto az+b$, and the total mass.
```

New:

```latex
In the generic case of $N$ disjoint arcs there are $5N-4$ free parameters: $5N-5$ for the set $E$ up to maps $z\mapsto az+b$, and the total mass. The formula $\cC\nu=Q/\rho$ gives the same number: the $2N$ end points, the $N-1$ zeros and the mass are $6N-1$ real numbers, the maps $z\mapsto az+b$ take away $4$, and the condition that the arcs have real masses takes away $N-1$.
```

**O2**, after Theorem 1.3: the polynomial need not be the one that comes to mind. Old:

```latex
\subsection{All positive solutions that fill finite graphs}
```

New:

```latex
For example, let $E=\{z:z^2\in[1,2]\cup[3,4]\}$. This set consists of four intervals of the real line. So $n_0=4$, and the polynomial of the theorem is $z$, not $z^2$.

\subsection{All positive solutions that fill finite graphs}
```

**O3**, end of Section 1.7: the question of [MFR] on critical measures (goes with item 5). Old:

```latex
Measures with atoms are not treated here.
```

New:

```latex
Measures with atoms are not treated here. By Section~\ref{ss:literature} the solutions of Theorem~\ref{thm:trees} are critical with respect to finite sets. In general a positive solution of finite energy need not be critical with respect to any compact set of capacity zero. So the answer to the question in \cite[Conjecture~5.13]{MFR} is negative if the exceptional set has to be compact; see the section on previous results in \cite{N054}.
```

**O4**, a figure (the paper has none): the example of Section 2 with its tree. Text: `n054_AUDIT_paper_arcs_2_code/figure_block.tex`, to be put before "\emph{The folded comb.}" in Section 1.4; the package `tikz` is needed.

**O5**, notation: \(R\) is a rational function in Section 1.8, a polynomial in Section 4 and a group in Section 7. The group could be called \(\mathcal R\).

**O6**, header of the sheet. Old: "For given arcs a finite linear criterion decides whether a positive solution fills them." New: "For given arcs a finite linear system and a sign condition decide whether a positive solution fills them."

DONE

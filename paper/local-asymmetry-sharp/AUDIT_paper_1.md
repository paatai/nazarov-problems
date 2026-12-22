Curated by Paata Ivanisvili

# Paper audit 1 — `paper/local-asymmetry-sharp` (N081, N083)

- **Audited version:** `main.tex`, md5 `49ae6c610f3512c3ea1f46b71236440a`, at the start (15:31 PT, 21 December 2026) and at the end (16:00 PT). The file did not change.
- **Context read:** `targets/ROLES.md`, `STATUS.md` of the paper; in the target folder `AUDIT.md`, `audit_hostile_B.md`, `blind_statements_B.md`, `blind_reconstruction_B.md`; the statements of `paper/quasisymmetry-scale`. I did not open the other auditor's report or folder.
- **Method:** every numbered statement was re-derived by hand from the printed text. Scripts in `code_audit1/` recompute the constants and test some lemmas; they are evidence only. The paper has no computer-assisted step.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 3, MINOR 6.**

*No mathematical error was found in the printed text.* Theorems A, B, C, Corollary D, all lemmas and both proofs of Theorem B are correct and complete (m2 only adds a convention, and m5 excludes finitely many small eigenvalues for which $C/\log\lambda_i$ makes no sense). The three MAJOR items are omissions, not errors: the printed version is older than the verification of the two extensions. It does **not** contain
the theorem for measurable coefficients, it has a single logarithm in Theorem C, and it has neither the lemma on forests of cells nor the citation of Balister et al. The replacements below add all of this. With them the paper compiles without warnings (21 pages instead of 19).

### Are the fixes and the citation in the draft?

| item | in the draft? | here |
|---|---|---|
| F1–F3 of `audit_hostile_B.md` (general $K$: exponent $K$ in (7.2), $\theta=1-32^{-K}$ and $d_0=128^{-K}$ in Lemma 7.3, factor $K$ in Step 7 of Lemma 7.4) | **yes** (Section 7 is written for every $K\ge1$) | — |
| Theorem for $K$-quasiregular maps | no; the lemmas are there, the conclusion is not drawn | M2 |
| F4 (reduction of $\operatorname{div}(A\nabla u)=0$, $A$ not symmetric, formula for $K(\Lambda)$, continuity of $u+iv$) | no | M2 |
| F5 (zero-order term, positive solution for measurable $A$) | no | M2 |
| $\log^2$ in Theorem C, with F6 (new threshold), F7 (superfluous condition dropped), F8 (all $\lambda\ge3$) | no | M1 |
| geometric lemma for forests of cells | no | M1 |
| Balister et al., PNAS 2018, Theorem 4 | no | M3 |

## 2. Issues

The exact old and new texts are in the appendix; all of them together are `code_audit1/fixes.diff`.

**M1 (MAJOR, omission). Theorem C is weaker than what is verified.** The bound with $\log^2$ is proved (hostile audit B and blind reconstruction B). Replacements M1a–M1l change (in the numbering of the draft) the abstract, Theorem C, Corollary D(i) (bound $e^{\sqrt{C/b}}$), Sections 1.5 and 1.7, the opening of Section 6.1 and (6.1), the proofs of Theorem C and Corollary D(i) in Sections 6.4 and 6.5, and Remark 6.6, and they replace
Lemma 6.4 and Proposition 6.5 by a new Section 6.3 (forest of cells, duality, geometric lemma) and a new Section 6.4 (counting step). I use the forest lemma of the blind reconstruction, not the windows of the hostile audit, because it isolates the geometric fact that must be credited. The theorem now holds for all $\lambda\ge3$, so "for large $\lambda$" disappears.

**M2 (MAJOR, omission). The theorem for measurable coefficients is missing.** M2a–M2h add Theorem E: (i) $K$-quasiregular maps, constant $c(K)$; (ii) $\operatorname{div}(A\nabla u)=0$ with $A$ bounded, measurable, elliptic, not necessarily symmetric, constant $c(\Lambda)$; (iii) $\operatorname{div}(A\nabla F)+qF=0$ with $A$ symmetric and
$\|q\|_\infty\le\frac2{3\Lambda}$. The proof of (i) is the printed end of Section 7 with general $K$, and the second proof of Theorem B becomes its case $K=2$. (ii) and (iii) are proved in a new Section 7.5.

**M3 (MAJOR, credit).** With M1 the paper uses a fact that is known on the square grid. M3a–M3c add the citation of Balister et al., Theorem 4, the credit in Section 1.6, a reference for the reduction with non-symmetric $A$ (Alessandrini–Nesi, §1.3), the two bibliography entries, and Theorem E in the list of new results.

**m1 (MINOR).** Theorem C is certainly not sharp for fixed R on analytic surfaces (the quoted theorem of Donnelly and Fefferman); the paper should say so.

**m2 (MINOR).** $\beta^*(F)$ can be infinite (for example for unbounded $F$), and (1.4) needs a convention.

**m3 (MINOR).** Finiteness of $\nu$ is the remark after Lemma 7.2, applied to a smaller disc, not the lemma for the disc of radius r itself.

**m4 (MINOR).** The sentence can be read as if one harmonic worked for all caps, which is impossible (for fixed $f$ the ratio tends to $\frac12$ as the radius tends to $0$); in the companion paper $f$ depends on the radius.

**m5 (MINOR).** Corollary D(i): $C/\log\lambda_i$ is undefined or negative for $\lambda_i\le1$, so the hypothesis should be required for large $i$ only (this is all that is used, also in (ii)).

**m6 (MINOR).** Abstract: "the same authors" follows a sentence about Nazarov and Sodin and is ambiguous.

## 3. The printed statements, re-derived

| statement | result and the points checked |
|---|---|
| (1.1)–(1.4), Section 1.3 | correct; $r^2\asymp1/\log\log\beta$ and $c/r$ discs give $(\log\log\beta)^{-1/2}$; (1.4) from (1.3) with three discs, $\log(4\beta^*)\le3\log\beta^*$ for $\beta^*\ge3$ |
| Lemma 2.1 | correct; both $\bar\partial$-identities recomputed; residual $3\cdot10^{-9}$ in a numerical test with $\lvert\nabla\log\varphi\rvert=\frac12$ |
| Lemma 2.2 | correct; $\lvert s\rvert\le\frac1\pi\cdot\frac14\cdot2\pi$; the mollified integration by parts and the limit are justified ($s_\varepsilon\to s$ locally uniformly, $\bar\partial s_\varepsilon\to b_1$ in $L^1$) |
| (2.3)–(2.5), unique continuation | correct; $\frac\pi3+\frac12<\frac\pi2$ |
| Lemma 2.3 | correct; normalization of $\tilde\varphi,\tilde v$, Caccioppoli, Poincaré, mean value on $\mathbb D(z,\frac18)$; $\mu=-\bar v$ is allowed |
| Lemma 3.1 | correct; also for several zeros on one circle; the full circle is allowed in $\omega$ |
| Lemma 3.2 | correct; $m\ge M/16\pi$, $X+\sqrt{X/\pi}<0.016\gamma<\gamma/8\pi$ for all $\gamma\le\frac\pi2$; the intervals $(\varrho_{j-1},\varrho_j)$ may be empty |
| Lemma 3.3 | correct; $\frac{16}{19}$, $N\le6\beta_G$, Harnack factors $2$ and $5$, $80+24\pi\le160$ |
| Lemma 3.4 | correct |
| Lemma 4.1, Proposition 4.2 | correct; $\Omega(r_0)\ge2\pi$ needs $G(0)=0$, which holds |
| Lemma 4.3 | correct; $\nabla\Gamma$ recomputed; $\frac1{31}$, $\frac8{31}$, $\frac4{15}$ |
| Theorem B, first proof | correct; the constant is absolute |
| (F1)–(F4), (5.1), (5.2) | correct; (F2) is NPS (1.6), Theorem 4.1, see below; (F4): $4\sqrt2<6$, $j_{0,1}^2/16<\frac12$, sign of Green's formula |
| Lemma 5.1, Theorem A | correct; $q\le R_1^2\le\frac1{16}$, four doublings; in Case 2 the condition on $\frac12D$ is not used |
| (6.1)–(6.3), Lemma 6.1 | correct; $r_1-r_0>\frac3{32}$, $\sqrt2s_a=\frac1{32}\le\frac{r_0}2$, $\frac{3\sqrt2}5<1$, six doublings |
| Lemma 6.2 | correct; $\frac34\cdot2^{11}=1536$, $\frac{\pi+1}3\le\frac32$, three circles with $\alpha=\log\frac43/\log18$, $26t<\frac1{64}$, $\frac34+34t<1$, $\sqrt2(\frac34+8t)<2$ |
| (6.7), (6.8), Lemma 6.3 | correct; the loss $1$ in $\ell(p(Q))\ge\ell(Q)-1$ is absorbed by $\frac{c_0}{4\mathsf a_Q}\ge2$; overlap at most $25C_g/c_g$ |
| Lemma 6.4, Proposition 6.5, Theorem C (single $\log$) | correct; $\log\frac\kappa{64}\ge\frac17\log\kappa$ with equality at $\kappa=128$; superseded by M1 |
| Corollary D, Remark 6.6 | correct; Theorem B$_k$ and Corollary C of the companion paper say what is used ($r\in(0,c/n]$, $c<j_{k,1}$, zero at the pole, $8.1k/\log\lambda_n$) |
| (7.1), (Q1)–(Q3), (7.2) | correct; $K_0=(\frac{16}{15})^2<2$; Mori's constant $16$ holds for every $K$; in (7.2) the constant is $16^{-K}$ |
| Lemmas 7.1–7.3 | correct for every $K$ (7.1 and 7.2 also tested on random polynomials, `check_valence.py`); $L(\xi)\ge\log^+\lvert\xi\rvert-2$; the point $\zeta_1$ does not depend on the level $y$; $l\le p$ uses that $0$ is a level on the imaginary axis |
| Lemma 7.4 | correct; generic level by Rouché, disjoint stars, only rays without critical values, absolute continuity on almost every line of the open set $\Sigma_i$; Lemma 7.3 in $\mathbb D(P,4\rho)\subset\mathbb D(z_0,r+5\rho)$; areas are never transported by $h$ |
| Lemma 7.5, second proof of Theorem B | correct; $c_2l^2/\mathsf a=l/(20\rho)$, $m\ge4$; constants depend on $K$ only |

**Use of distortion theorems.** Astala's theorem is used only in Section 1.3, to explain the loss. The proofs use Mori's theorem (Lemmas 7.2, 7.3) and $\lvert\partial_x\Phi\rvert^2\le KJ_\Phi$ (Lemma 7.4), so $K$ enters only through constants.

**Doubling estimate.** I read the proof in NPS, §4 (convexity of $\log\|h\|^2$ for $\ddot h=L(t)h$, three circles, chain of discs) and found it correct. It is written for coordinate discs. Metric discs follow by a bounded number of applications, and radii beyond one chart by their Lemma 4.14; so (F2) holds as printed, with $a_1=a_1(g)$.

**Sharpness.** I read the proofs of NPS, Theorems 6.1 and 1.5, and found them correct: for $G(z)=E(z+R)-E(R)$ the set $\{\operatorname{Re}G>-1\}$ lies in $\lvert\operatorname{Im}z\rvert\le\frac\pi2$, the Taylor polynomial of degree $N$ is accurate on $\lvert z\rvert\le c\log N$, so the area is at most $C/\log N$ after rescaling, while $\beta\le CN$. So the order in (1.3) is attained for harmonic functions, and in Theorem E for every $K$ and $\Lambda$.

## 4. The replacements, checked

Numbers in this section are those of the merged text.

- **Counts (N1), (N2), Lemma 6.4 (duality).** $\sum\delta\,\mathsf n=\sum_Q(\ell(Q_{m+1})-\ell(Q_0))\le\ell_{\max}\#\mathcal Q$; the last cell $Q_{m+1}$ is outside $\mathcal Q$ but contains a zero, so $\ell(Q_{m+1})\le\ell_{\max}$ is available.
- **Lemma 6.5 (forests).** The exit index $e_{\rho'}$ exists because the path leaves $B(x,\frac R2)\supset B(p(Q),\rho'\lambda^{-1/2})$; $e_\rho-e_{\rho/2}>\frac\rho2-1\ge\frac\rho4$ needs $\rho\ge4$; in type (B) the cells $Q_{e_\rho+k}$, $k\le\rho$, stay in $B(x,\frac R2)$ because $2\rho\lambda^{-1/2}\le\frac R4$, i.e. $\rho\le\frac\kappa8$;
  for $\kappa\ge64$ there are $\lfloor\log_2\kappa\rfloor-4\ge2$ scales. No scale is counted twice.
- **Proposition 6.6.** $\log^2\kappa\le\kappa$ for $\kappa\ge64$, so the first case needs no extra condition on $\lambda$ (F7).
- **Theorem C for all $\lambda\ge3$.** For $\lambda<\lambda_*$ the factor is at most $1+(\log\log\lambda_*)^2$ and Theorem A suffices (F8).
- **Theorem E(ii).** $J_\Psi=\langle A\nabla u,\nabla u\rangle$ and $2(\lvert\partial\Psi\rvert^2+\lvert\bar\partial\Psi\rvert^2)\le(\Lambda+\Lambda^3)(\lvert\partial\Psi\rvert^2-\lvert\bar\partial\Psi\rvert^2)$ is equivalent to $\lvert\bar\partial\Psi\rvert\le\frac{K-1}{K+1}\lvert\partial\Psi\rvert$ with $K+K^{-1}=\Lambda+\Lambda^3$. Symmetry is not used. In a test with random matrices (`check_dilatation.py`) the bound held and was nearly attained.
- **Theorem E(iii).** The bound $\|T_Ah\|_\infty\le\frac\Lambda2\|h\|_\infty$ is proved by level sets with a constant depending on $\Lambda$ only. The symmetry of $A$ is used once, for $\langle A\nabla\varphi,\nabla F\rangle=\langle A\nabla F,\nabla\varphi\rangle$. Both earlier reports show that symmetry can be dropped with a second multiplier and Meyers' estimate; I left this out to keep the paper short.
- **Numerics** (`check_forest.py`): on $k\times k$ grids, $16\le k\le512$, the quotient $\sum\sqrt{\mathsf n}/(k^2\log k)$ lies between $0.59$ and $2.42$ for lines, uniform forests and the recursive tree of Balister et al.; the duality inequality held in every test. `check_forest_steps.py` executes the proof of Lemma 6.5 step by step on these forests; no intermediate claim failed.

**Cold reads of the merged text.** Two fresh readers, who saw only the merged TeX file, tried to break the new parts. The first one read the text from Section 6.2 to the end and the statements in Section 1.2, re-derived every step and found no gap in the mathematics; it raised nine points of wording and scope, all MINOR, which are settled in the replacements (three of them concern the printed text: m4, m5, m6).
The second one read Sections 6.3–6.6 and 7.4–7.5 and found no error; the wording corrections of the first reader were entered after this read.

## 5. Citations

*Bibliographic data.* The 16 entries with a DOI were compared with Crossref: authors, title, volume, issue, pages and year agree (Crossref dates AIM 31 December 2008; the book has 2009). NS and Ve were compared with zbMATH, the arXiv numbers with arXiv. New entries: Bal with Crossref (Proc. Natl. Acad. Sci. USA 115 (2018), no. 26, 6548–6553), AN with zbMATH (Ann. Acad. Sci. Fenn. Math. 34 (2009), no. 1, 47–67).

| source opened | what the paper uses | result |
|---|---|---|
| NPS, arXiv v2 | (1.6), Theorems 1.4, 1.5, 2.2, 3.2, 4.1, 6.1, Lemma 3.3, §§1, 5, 7.1, 7.2, 7.4, footnote on p. 3, both quotations | correct, numbering and wording agree |
| NS, arXiv | Theorem 1.5 (linear in the opening), $\Omega$ in §§2–3 | correct |
| Be | §10 is "Similarity principle" | correct |
| KSW, arXiv v2 | §2: $\varphi^2v+i\tilde v$, (2.10)–(2.19), $V\ge0$ | correct |
| LMNN, arXiv v1 | Theorem 1.1 | correct |
| KX | abstract: solution with $\lvert u\rvert\le\exp(-c\lvert x\rvert\sqrt{\log\lvert x\rvert})$, $\lvert V\rvert\le1$ | correct |
| LM §3.7; MW §1.1 | the remarks quoted in Section 1.6 | correct; in MW the work of Logunov and Nazarov is "to appear" |
| Ma, arXiv | Theorem 1.2: exponent $-(n-1)/2$ | correct |
| Wa, v2 | $c(\log(1+N))^{1-n}$, order optimal | correct |
| lecture abstract, 16 April 2024 | seminar page | correct |
| Balister et al. (full text) | Theorem 4 with $d=2$, $\gamma=\frac12$: $\Theta(n^2\log n)$; the lower bound is proved for forests rooted at the boundary | supports M3 |
| Alessandrini–Nesi, arXiv | §1.3, (1.15)–(1.19): non-symmetric case | supports M3 |

*Not opened:* the books Ahl, AIM, Ha, Ve and the papers As, Br, DF, DKW, Gr, JN, Na. Their statements are standard or were compared with the way NPS, LM and the earlier reports quote them.

*Earlier work.* My searches (web and arXiv, short) found no paper that contains Theorems A, C or E. The list of works citing NPS could not be repeated, because the citation index was not available; the hostile audit B read all 52 titles today. The announced work of Logunov and Nazarov is mentioned in the paper with the right reservation.

## 6. Writing and format

Author line, acknowledgment sentence and PDF metadata are as prescribed; no other names of tools, no e-mail addresses. The printed version compiles without warnings and without overfull lines. All symbols are defined before use. Abstract and introduction claim nothing beyond the theorems; with the replacements this remains true.

*Remark outside this paper.* The abstract and the introduction of `paper/quasisymmetry-scale` still say that the slowest admissible rate is unknown. Corollary D answers this for spherical harmonics, so that paper needs one sentence when this one is final.

## 7. Limits of this audit

The proof of Theorem B$_k$ in the companion paper was not re-derived. Theorem C with $\log^2$ is not claimed to be sharp. The replacements restate results that were verified twice, but the wording is new; the second paper audit should read Sections 6.3 and 7.5 of the merged text.

## 8. Files

`code_audit1/`: `fixes.diff` (use `patch -p1` in the paper folder), `fixes.py` (the same replacements; checks that every old text occurs exactly once), `check_constants.py`, `check_forest.py`, `check_forest_steps.py`, `check_sector.py`, `check_valence.py`, `check_dilatation.py` with outputs `out_*.txt`.

Test of the diff on a copy: `patch` applies without offsets, three runs of `pdflatex` give no warning, no undefined reference and no overfull or underfull box; 21 pages.

---

## Appendix. Exact replacements

Every old text occurs exactly once in `main.tex`. For M1g the old text is long; its first and last lines are given, and the block in full is in `fixes.diff` and `fixes.py`.

### M1a (MAJOR): abstract: $\log^2$, all $\lambda\ge3$; Theorem E announced

*Old text:*

```latex
uses a length--area argument. On discs of radius $R\ge\lambda^{-1/2}$, for large $\lambda$, the lower bound improves to $\frac b{\log\lambda}\bigl(1+\log\min(R\sqrt\lambda,\log\lambda)\bigr)$ with $b>0$ depending only on the metric.
```

*New text:*

```latex
uses a length--area argument. It gives a bound of the same logarithmic order for the real part $u$ of every nonconstant quasiregular map of the disc into the plane with $u(0)=0$, and hence for the nonconstant solutions of $\dv(A\nabla u)=0$ with $u(0)=0$ and bounded measurable coefficients, with a constant that depends only on the ellipticity. On discs of radius $R\ge\lambda^{-1/2}$ the lower bound for eigenfunctions improves to $\frac b{\log\lambda}\bigl(1+\log^2\min(R\sqrt\lambda,\log\lambda)\bigr)$ with $b>0$ depending only on the metric.
```

### M1b (MAJOR): Theorem C

*Old text:*

```latex
There are $\lambda_*\ge3$ and $b>0$, depending only on $g$, such that
\[
\ratio(f,D)\ge\frac b{\log\lambda}\Bigl(1+\log\min\bigl(R\sqrt\lambda,\ \log\lambda\bigr)\Bigr)
\]
for every $\lambda\ge\lambda_*$, every eigenfunction
```

*New text:*

```latex
There is $b>0$, depending only on $g$, such that
\[
\ratio(f,D)\ge\frac b{\log\lambda}\Bigl(1+\log^2\min\bigl(R\sqrt\lambda,\ \log\lambda\bigr)\Bigr)
\]
for every $\lambda\ge3$, every eigenfunction
```

### M1c (MAJOR): Corollary D(i)

*Old text:*

```latex
\limsup_{i\to\infty}r_i\sqrt{\lambda_i}\le e^{C/b} .
```

*New text:*

```latex
\limsup_{i\to\infty}r_i\sqrt{\lambda_i}\le e^{\sqrt{C/b}} .
```

### M1d (MAJOR): Section 1.5: outline of the new proof

*Old text:*

```latex
All doubling exponents are at most $C\sqrt\lambda$. So along a chain of $m$ steps the areas satisfy $\sum1/\sa\le C\log\lambda$, and at least half of the steps have $\sa\ge cm/\log\lambda$. This is better than Theorem~\ref{thm:A} by the factor $m$. Counting such steps in disjoint discs, on all scales between the wavelength and the smaller of $R$ and $(\log\lambda)^{1/3}\lambda^{-1/2}$, gives the logarithmic gain.
```

*New text:*

```latex
All doubling exponents are at most $C\sqrt\lambda$, where here and below $c$ and $C$ depend only on $g$. So along every chain the areas satisfy $\sum1/\sa\le C\log\lambda$.

We divide a disc of radius $\kappa\lambda^{-1/2}$ into about $\kappa^2$ cells of the size of the wavelength and draw an arrow from each cell to the cell in which its chain continues. This makes the cells a forest. Let $\mathsf n(Q)$ be the number of cells, $Q$ included, from which the cell $Q$ is reached along the arrows. Summing over all chains and using the Cauchy--Schwarz inequality we find that the areas in all cells have sum at least $c\bigl(\sum_Q\sqrt{\mathsf n(Q)}\bigr)^2/(\kappa^2\log\lambda)$ (Lemma~\ref{lem:duality}), and a geometric lemma shows that $\sum_Q\sqrt{\mathsf n(Q)}\ge c\,\kappa^2\log\kappa$ for every such forest (Lemma~\ref{lem:forest}). For $\kappa\le(\log\lambda)^{1/3}$ this gives the factor $\log^2\kappa$, and larger discs contain many disjoint discs with $\kappa=(\log\lambda)^{1/3}$.
```

### M1e (MAJOR): Section 1.7: the lower bound on caps of radius $c/n$

*Old text:*

```latex
lies between $b'(1+\log c)/\log\lambda_n$ and $C(1+c)/\log\lambda_n$
```

*New text:*

```latex
lies between $b'(1+\log^2c)/\log\lambda_n$ and $C(1+c)/\log\lambda_n$
```

### M1f (MAJOR): threshold in (6.1)

*Old text:*

```latex
\quad\lambda\ge\lambda_g,\quad(\log\lambda)^{1/3}\ge128,\quad
```

*New text:*

```latex
\quad\lambda\ge\lambda_g,\quad(\log\lambda)^{1/3}\ge64,\quad
```

### M1l (MAJOR): Section 6.1: scope of the condition $\lambda\ge\lambda_*$ (Theorem C is now stated for all $\lambda\ge3$)

*Old text:*

```latex
In this section $f$ is an eigenfunction with eigenvalue $\lambda\ge\lambda_*$, and
```

*New text:*

```latex
In Sections~\ref{ss:growth}--\ref{ss:counting} $f$ is an eigenfunction with eigenvalue $\lambda\ge\lambda_*$, and
```

### M1g (MAJOR): Lemma 6.4 and Proposition 6.5: replaced by the forest of cells (duality, geometric lemma, $\log^2$)

*Old text:* the block of 46 lines that begins with

```latex
We now iterate Lemma~\ref{lem:cells}(a).
```

and ends with the end of the proof of Proposition 6.5, whose last sentence is

```latex
since $\log\frac\kappa{64}\ge\frac17\log\kappa$ for $\kappa\ge128$. The discs $B(p(Q),\sigma)$, $Q\in\cQ$, are contained in $B(x,\frac R2+\sigma)\subset B(x,R)$. As $\sigma^2\kappa^2=\frac1{16}R^2$, Lemma~\ref{lem:cells}(b) completes the proof.
\end{proof}
```

*New text:*

```latex
\subsection{The forest of cells}\label{ss:forest}
Let $\kappa\ge64$, $R=\kappa\lambda^{-1/2}<\inj(S)$ and $x\in S$. Let $\cQ$ be the set of all cells $Q$ that contain a zero of $f$ and have $p(Q)\in B(x,\frac R2)$, and let $\cQ_{\mathrm{in}}$ be the set of all $Q\in\cQ$ with $p(Q)\in B(x,\frac R4)$. We need two counts.
\begin{enumerate}
\item[(N1)] \emph{For $y\in S$ and $\rho\ge1$ there are at most $C_g\rho^2$ cells $Q$ that contain a zero and have $p(Q)\in B(y,\rho\lambda^{-1/2})$.} Indeed, the discs $B(y_Q,\frac\sigma2)$ of these cells are pairwise disjoint and contained in $B(y,2\rho\lambda^{-1/2})$, and (F3) applies.
\item[(N2)] \emph{$\#\cQ_{\mathrm{in}}\ge c_g\kappa^2$.} Indeed, let $\{x_i\}$ be a maximal set of points of $B(x,\frac R8)$ with pairwise distances at least $14\lambda^{-1/2}$. By (F3) it has at least $c_g\kappa^2$ elements. By (F4) there is a zero of $f$ in $B(x_i,6\lambda^{-1/2})$. Its cell $Q$ satisfies $d(p(Q),x_i)<7\lambda^{-1/2}\le\frac R8$, because $\diam Q\le2\sigma=\frac12\lambda^{-1/2}$. So these cells belong to $\cQ_{\mathrm{in}}$, and they are pairwise different.
\end{enumerate}

\emph{In the rest of this subsection we assume that $\sa_Q\le\sa_*$ for every $Q\in\cQ$.} For every $Q\in\cQ$ we fix a cell $Q^+$ as in Lemma~\ref{lem:cells}(a). It contains a zero, but it need not belong to $\cQ$. Let $Q\in\cQ$. Put $Q_0=Q$ and $Q_{i+1}=Q_i^+$ as long as $Q_i\in\cQ$. The numbers $\ell(Q_i)$ increase strictly, so no cell is repeated. Since $\cQ$ is finite, there is an index $m=m(Q)\ge0$ such that $Q_0,\dots,Q_m\in\cQ$ and $Q_{m+1}\notin\cQ$. We call $P(Q)=\{Q_0,\dots,Q_m\}$ the \emph{path} of $Q$ and put
\[
\mathsf n(Q')=\#\{Q\in\cQ:Q'\in P(Q)\}\ge1\qquad(Q'\in\cQ) .
\]
So the arrows $Q\to Q^+$ make $\cQ$ a forest, and $\mathsf n(Q')$ is the number of cells of $\cQ$ from which $Q'$ is reached. The function $\mathsf n$ is nondecreasing along every path, because a path that contains $Q'$ also contains $Q'^+$ if $Q'^+\in\cQ$.

\begin{lemma}[duality]\label{lem:duality}
$\displaystyle\sum_{Q\in\cQ}\sa_Q\ge\frac{c_g}{\kappa^2\log\lambda}\Bigl(\sum_{Q\in\cQ}\sqrt{\mathsf n(Q)}\Bigr)^2$.
\end{lemma}

\begin{proof}
Put $\delta(Q)=\ell(Q^+)-\ell(Q)\ge c_0/(4\sa_Q)$ for $Q\in\cQ$. We interchange two summations and use \eqref{eq:lmax} and (N1):
\[
\sum_{Q'\in\cQ}\delta(Q')\,\mathsf n(Q')=\sum_{Q\in\cQ}\ \sum_{Q'\in P(Q)}\delta(Q')=\sum_{Q\in\cQ}\bigl(\ell(Q_{m+1})-\ell(Q_0)\bigr)\le\ell_{\max}\cdot\#\cQ\le C_g\kappa^2\log\lambda .
\]
By the Cauchy--Schwarz inequality $\bigl(\sum\sqrt{\mathsf n}\bigr)^2\le\sum\delta\,\mathsf n\cdot\sum\delta^{-1}$, and $\delta(Q)^{-1}\le4\sa_Q/c_0$.
\end{proof}

\begin{lemma}[forests of cells]\label{lem:forest}
$\displaystyle\sum_{Q\in\cQ}\sqrt{\mathsf n(Q)}\ge c_g\,\kappa^2\log\kappa$.
\end{lemma}

\begin{proof}
We consider the integers $j$ for which $\rho=2^j$ satisfies $4\le\rho\le\frac\kappa8$. Since $\kappa\ge64$, there are at least $c\log\kappa$ of them. Let $Q\in\cQ_{\mathrm{in}}$, and let $Q_0,\dots,Q_{m+1}$ be as above. For $2\le\rho'\le\frac\kappa8$ let $e_{\rho'}=e_{\rho'}(Q)$ be the largest index $i\le m$ such that $d(p(Q_h),p(Q))<\rho'\lambda^{-1/2}$ for all $h\le i$. As $B(p(Q),\rho'\lambda^{-1/2})\subset B(x,\frac R2)$ and $p(Q_{m+1})\notin B(x,\frac R2)$, we have $d(p(Q_{e_{\rho'}+1}),p(Q))\ge\rho'\lambda^{-1/2}$. Consecutive points $p(Q_i)$ have distance at most $\lambda^{-1/2}$. Hence $e_\rho+1-e_{\rho/2}>\frac\rho2$, and
\begin{equation}\label{eq:exit}
e_\rho-e_{\rho/2}>\tfrac\rho2-1\ge\tfrac\rho4 .
\end{equation}
Put $\mathsf n_\rho(Q)=\mathsf n(Q_{e_\rho})$, so that $\mathsf n(Q_i)\le\mathsf n_\rho(Q)$ for $i\le e_\rho$. We say that $j$ is of type (A) if $\mathsf n_\rho(Q)\le\rho^2$ for at least half of the cells $Q\in\cQ_{\mathrm{in}}$, and of type (B) otherwise. Let $N_A$ and $N_B$ be the numbers of integers $j$ of the two types.

\emph{Type \textup{(A)}.} For fixed $Q$ the intervals $(e_{\rho/2},e_\rho]$ that belong to different $\rho=2^j$ are disjoint. By \eqref{eq:exit} and (N2),
\begin{align*}
\sum_{Q'\in\cQ}\sqrt{\mathsf n(Q')}&=\sum_{Q\in\cQ}\ \sum_{Q'\in P(Q)}\frac1{\sqrt{\mathsf n(Q')}}\ge\sum_{j\text{ of type (A)}}\ \sum_{\substack{Q\in\cQ_{\mathrm{in}}\\\mathsf n_\rho(Q)\le\rho^2}}\ \sum_{i=e_{\rho/2}+1}^{e_\rho}\frac1{\sqrt{\mathsf n(Q_i)}}\\
&\ge\sum_{j\text{ of type (A)}}\frac{\#\cQ_{\mathrm{in}}}2\cdot\frac\rho4\cdot\frac1\rho=\tfrac18N_A\cdot\#\cQ_{\mathrm{in}}\ge c_g\kappa^2N_A .
\end{align*}

\emph{Type \textup{(B)}.} Let $j$ be of type (B). Among the cells $Q\in\cQ_{\mathrm{in}}$ with $\mathsf n_\rho(Q)>\rho^2$ we choose a maximal set $\mathcal T$ whose points $p(Q)$ have pairwise distances at least $4\rho\lambda^{-1/2}$. By (N1) and (N2), $\#\mathcal T\ge c_g\kappa^2/\rho^2$. Let $Q\in\mathcal T$, and consider the cells $Q_{e_\rho+k}$, $0\le k\le\rho$. The distance of $p(Q_{e_\rho+k})$ from $p(Q)$ is less than $(\rho+k)\lambda^{-1/2}\le2\rho\lambda^{-1/2}\le\frac R4$, so by induction on $k$ these cells exist and belong to $\cQ$. They are pairwise different, and $\mathsf n(Q_{e_\rho+k})\ge\mathsf n_\rho(Q)>\rho^2$. For different $Q\in\mathcal T$ the discs $B(p(Q),2\rho\lambda^{-1/2})$ are disjoint, so the cells obtained from different $Q$ are different. Hence $\#\{Q'\in\cQ:\sqrt{\mathsf n(Q')}>\rho\}\ge\rho\cdot\#\mathcal T\ge c_g\kappa^2/\rho$. Integrating the distribution function over the disjoint intervals $(2^{j-1},2^j)$ we obtain
\[
\sum_{Q'\in\cQ}\sqrt{\mathsf n(Q')}=\int_0^\infty\#\bigl\{Q'\in\cQ:\sqrt{\mathsf n(Q')}>\tau\bigr\}\,d\tau\ge\sum_{j\text{ of type (B)}}2^{j-1}\cdot c_g\kappa^22^{-j}=c_g\kappa^2N_B .
\]
Since $N_A+N_B\ge c\log\kappa$, one of the two estimates proves the lemma.
\end{proof}

For spanning trees and forests of the square grid Lemma~\ref{lem:forest} is contained in the proof of a theorem of Balister et al.\ \cite[Theorem~4]{Bal}, which also shows that the order $\kappa^2\log\kappa$ is attained there. So Lemma~\ref{lem:forest} cannot be improved for general forests.

\subsection{The counting step}\label{ss:counting}

\begin{proposition}\label{prop:count}
There is $b_1=b_1(g)>0$ such that for $64\le\kappa\le(\log\lambda)^{1/3}$, $R=\kappa\lambda^{-1/2}$ and every $x\in S$
\[
\Area\bigl(\{f>0\}\cap B(x,R)\bigr)\ge b_1\frac{\log^2\kappa}{\log\lambda}R^2 .
\]
\end{proposition}

\begin{proof}
Note that $R<\inj(S)$ by \eqref{eq:lambda0}. Let $\cQ$ be as in Section~\ref{ss:forest}. The discs $B(p(Q),\sigma)$, $Q\in\cQ$, are contained in $B(x,\frac R2+\sigma)\subset B(x,R)$, and $\sigma^2\kappa^2=\frac1{16}R^2$. Suppose first that $\sa_Q>\sa_*$ for some $Q\in\cQ$. By Lemma~\ref{lem:cells}(b), applied to this cell alone, the area in question is at least
\[
c_g\sigma^2\sa_*=\frac{c_g\,\sa_*}{16\,\kappa^2}R^2\ge c_g(\log\lambda)^{-2/3}R^2\ge c_g\frac{\log^2\kappa}{\log\lambda}R^2 ,
\]
since $\log^2\kappa\le\kappa\le(\log\lambda)^{1/3}$ for $\kappa\ge64$. Suppose now that $\sa_Q\le\sa_*$ for every $Q\in\cQ$. Then Lemmas~\ref{lem:duality} and~\ref{lem:forest} give
\[
\sum_{Q\in\cQ}\sa_Q\ge c_g\frac{(\kappa^2\log\kappa)^2}{\kappa^2\log\lambda}=c_g\frac{\kappa^2\log^2\kappa}{\log\lambda} ,
\]
and Lemma~\ref{lem:cells}(b) completes the proof.
\end{proof}
```

### M1h (MAJOR): Section 6.4: end of the proof of Theorem C

*Old text:*

```latex
Let $\lambda\ge\lambda_*$, let $D=B(x,R)$ be as in Theorem~\ref{thm:C}, and let $\kappa=R\sqrt\lambda\ge1$. If $\kappa<128$, then the claim follows from Theorem~\ref{thm:A}, because $1+\log128<6$. Let $\kappa\ge128$, and put $\kappa_*=\min\{\kappa,(\log\lambda)^{1/3}\}\ge128$ and $R_*=\kappa_*\lambda^{-1/2}\le R$.
```

*New text:*

```latex
Let $\lambda\ge3$, let $f$ and $D=B(x,R)$ be as in Theorem~\ref{thm:C}, and let $\kappa=R\sqrt\lambda\ge1$ and $\mu=\min(\kappa,\log\lambda)\ge1$. If $\lambda<\lambda_*$ or $\kappa<64$, then $\log^2\mu\le C_g$, and the claim follows from Theorem~\ref{thm:A}. Let $\lambda\ge\lambda_*$ and $\kappa\ge64$, and put $\kappa_*=\min\{\kappa,(\log\lambda)^{1/3}\}\ge64$ and $R_*=\kappa_*\lambda^{-1/2}\le R$.
```

### M1i (MAJOR): Section 6.4: last estimate

*Old text:*

```latex
\Area(\{f>0\}\cap D)\ge c_g\frac{\log\kappa_*}{\log\lambda}R^2 .
\]
Finally, $\log\kappa_*\ge\frac13\log\min(\kappa,\log\lambda)$ and $\log\kappa_*\ge1$, so $\log\kappa_*\ge\frac16\bigl(1+\log\min(\kappa,\log\lambda)\bigr)$.
```

*New text:*

```latex
\Area(\{f>0\}\cap D)\ge c_g\frac{\log^2\kappa_*}{\log\lambda}R^2 .
\]
Finally, $\log\kappa_*\ge\frac13\log\mu$ and $\log\kappa_*\ge1$, so $\log^2\kappa_*\ge\frac1{18}(1+\log^2\mu)$.
```

### M1j (MAJOR): proof of Corollary D(i)

*Old text:*

```latex
applies to $D_i$ if $r_i\sqrt{\lambda_i}\ge1$ and $\lambda_i\ge\lambda_*$. In this case it gives $1+\log\min(r_i\sqrt{\lambda_i},\log\lambda_i)\le C/b$. As $\log\lambda_i\to\infty$, for all large $i$ the minimum is $r_i\sqrt{\lambda_i}$, and $r_i\sqrt{\lambda_i}\le e^{C/b}$.
```

*New text:*

```latex
applies to $D_i$ if $r_i\sqrt{\lambda_i}\ge1$ and $\lambda_i\ge3$. In this case it gives $1+\log^2\min(r_i\sqrt{\lambda_i},\log\lambda_i)\le C/b$. As $\log\lambda_i\to\infty$, for all large $i$ the minimum is $r_i\sqrt{\lambda_i}$, and $r_i\sqrt{\lambda_i}\le e^{\sqrt{C/b}}$.
```

### M1k (MAJOR): Remark 6.6

*Old text:*

```latex
\ratio(f,B(x,c/n))\ge\frac{b'(1+\log^+c)}{\log\lambda_n}
```

*New text:*

```latex
\ratio(f,B(x,c/n))\ge\frac{b'\bigl(1+(\log^+c)^2\bigr)}{\log\lambda_n}
```

### M2a (MAJOR): Theorem E (measurable coefficients), to be inserted after Corollary D

*Old text:*

```latex
So the answer to the question quoted above is that the slowest possible rate is $r_i\sim\lambda_i^{-1/2}$.
```

*New text:*

```latex
So the answer to the question quoted above is that the slowest possible rate is $r_i\sim\lambda_i^{-1/2}$.

The second proof of Theorem~\ref{thm:B} uses the equation only through the quasiregular map that belongs to it. It gives a bound of the same order for equations with measurable coefficients. The definition of a $K$-quasiregular map is recalled in Section~\ref{ss:qr}.

\begin{lthm}{E}\label{thm:E}
\textup{(i)} For every $K\ge1$ there is $c(K)>0$ such that every nonconstant $K$-quasiregular map $\Psi=u+iv\colon\D\to\C$ with $u(0)=0$ satisfies
\begin{equation}\label{eq:thmE}
\bigl|\{z:|z|<\tfrac14,\ u(z)>0\}\bigr|\ge\frac{c(K)}{\log(3+\beta_u)},\qquad\text{where}\quad\beta_u=\log\frac{\max_{|z|\le3/4}|u|}{\max_{|z|\le1/8}|u|} .
\end{equation}

\textup{(ii)} Let $\Lambda\ge1$, and let $A\colon\D\to\R^{2\times2}$ be measurable, not necessarily symmetric, with $\langle A(z)\xi,\xi\rangle\ge\Lambda^{-1}|\xi|^2$ and $|A(z)\xi|\le\Lambda|\xi|$ for almost every $z\in\D$ and all $\xi\in\R^2$. Every real, continuous, nonconstant weak solution $u\in W^{1,2}_{\mathrm{loc}}(\D)$ of $\dv(A\nabla u)=0$ with $u(0)=0$ satisfies \eqref{eq:thmE} with a constant $c(\Lambda)>0$ that depends only on $\Lambda$ in place of $c(K)$.

\textup{(iii)} Let $A$ be as in \textup{(ii)} and symmetric, let $q\in L^\infty(\D)$ be real with $\|q\|_\infty\le\frac2{3\Lambda}$, and let $F\in W^{1,2}_{\mathrm{loc}}(\D)$, $F\not\equiv0$, be a real continuous weak solution of $\dv(A\nabla F)+qF=0$ with $F(0)=0$. Then \eqref{eq:thmE} holds for $F$ in place of $u$, with a constant that depends only on $\Lambda$.
\end{lthm}

For $\Lambda=1$, that is, $A=I$, part (iii) contains Theorem~\ref{thm:B}. The order $1/\log\beta_u$ is best possible already for harmonic functions \cite[Theorem~6.1]{NPS}. The quasiconformal change of variables described in Section~\ref{ss:loss} gives only the bound $c(K)\,(\log(3+\beta_u))^{-K}$.
```

### M2b (MAJOR): Section 1.4: pointer to Theorem E

*Old text:*

```latex
The dilatation enters only through the constants. The two proofs have in common only
```

*New text:*

```latex
The dilatation enters only through the constants, and this is why the argument also proves Theorem~\ref{thm:E}. The two proofs have in common only
```

### M2c (MAJOR): Section 1.8

*Old text:*

```latex
Section~\ref{s:second} gives the second proof of Theorem~\ref{thm:B}.
```

*New text:*

```latex
Section~\ref{s:second} contains the proof of Theorem~\ref{thm:E} and the second proof of Theorem~\ref{thm:B}.
```

### M2d (MAJOR): title of Section 7

*Old text:*

```latex
\section{A second proof of Theorem~\ref{thm:B}}\label{s:second}
```

*New text:*

```latex
\section{Quasiregular maps: Theorem~\ref{thm:E} and a second proof of Theorem~\ref{thm:B}}\label{s:second}
```

### M2e (MAJOR): opening of Section 7

*Old text:*

```latex
In this section we work with the map
\[
```

*New text:*

```latex
The second proof of Theorem~\ref{thm:B} works with the map
\[
```

### M2f (MAJOR): the role of $K$

*Old text:*

```latex
For Theorem~\ref{thm:B} only the case $K=2$ is needed. We keep $K$ arbitrary because its value plays no role in the argument.
```

*New text:*

```latex
For Theorem~\ref{thm:B} only the case $K=2$ is needed, and the general case gives Theorem~\ref{thm:E}.
```

### M2g (MAJOR): title of Section 7.4

*Old text:*

```latex
\subsection{Iteration and end of the proof}\label{ss:iteration}
```

*New text:*

```latex
\subsection{Iteration and end of the proofs}\label{ss:iteration}
```

### M2h (MAJOR): proof of Theorem E, and the second proof of Theorem B as its case $K=2$

*Old text:*

```latex
\begin{proof}[Second proof of Theorem~\textup{\ref{thm:B}}]
By \eqref{eq:PsiK}, $\Psi=u+iv$ is $2$-quasiregular in $\D$, and it is not constant because $u(0)=0$ and $u\not\equiv0$. We use the lemmas of this section with $K=2$. Let $\sa$ be the measure of $\{|z|<\frac14,\ F>0\}=\{|z|<\frac14,\ u>0\}$. Since $u(0)=0$, $\cN(\D(0,\frac18))\ge1$. Lemma~\ref{lem:iteration} with $z_0=0$ and $r=l=\frac18$ gives
\[
\cN(\D(0,\tfrac14))\ge2^{c_2/(64\sa)-1} .
\]
Lemma~\ref{lem:val-growth} with $z_0=0$, $R=\frac34$ and $\tau=\frac16$ gives $\cN(\D(0,\frac14))\le\cN(\D(0,\frac58))\le C(1+\beta_u)$, where $\beta_u=\log(M_u(\frac34)/M_u(\frac18))$. Hence $\frac{c_2}{64\sa}\le1+\log_2\bigl(C(1+\beta_u)\bigr)\le C\log(3+\beta_u)$. By \eqref{eq:betau} this is \eqref{eq:thmB}.
\end{proof}
```

*New text:*

```latex
\begin{proof}[Proof of Theorem~\textup{\ref{thm:E}(i)}]
Let $\sa=|\{|z|<\frac14,\ u>0\}|$. Since $u(0)=0$, $\cN(\D(0,\frac18))\ge1$. Lemma~\ref{lem:iteration} with $z_0=0$ and $r=l=\frac18$ gives
\[
\cN(\D(0,\tfrac14))\ge2^{c_2/(64\sa)-1} .
\]
Lemma~\ref{lem:val-growth} with $z_0=0$, $R=\frac34$ and $\tau=\frac16$ gives $\cN(\D(0,\frac14))\le\cN(\D(0,\frac58))\le C(1+\beta_u)$. Hence $\frac{c_2}{64\sa}\le1+\log_2\bigl(C(1+\beta_u)\bigr)\le C\log(3+\beta_u)$.
\end{proof}

\begin{proof}[Second proof of Theorem~\textup{\ref{thm:B}}]
By \eqref{eq:PsiK}, $\Psi=u+iv$ is $2$-quasiregular in $\D$, and it is not constant because $u(0)=0$ and $u\not\equiv0$. As $\{u>0\}=\{F>0\}$, Theorem~\ref{thm:E}(i) with $K=2$ and \eqref{eq:betau} give \eqref{eq:thmB}.
\end{proof}

\subsection{Measurable coefficients}\label{ss:measurable}

\begin{proof}[Proof of Theorem~\textup{\ref{thm:E}(ii)}]
The field $P=A\nabla u\in L^2_{\mathrm{loc}}(\D)$ is divergence free in the sense of distributions. By mollification, as in the proof of Lemma~\ref{lem:conj} but with potentials of mean value $0$ over $\D(0,\frac12)$ and with the Poincar\'e inequality, we obtain a real function $v\in W^{1,2}_{\mathrm{loc}}(\D)$ with $\nabla v=(-P_2,P_1)$. Let $\Psi=u+iv$. Almost everywhere
\[
J_\Psi=u_xv_y-u_yv_x=\langle A\nabla u,\nabla u\rangle\ge\Lambda^{-1}|\nabla u|^2,\qquad|\nabla u|^2+|\nabla v|^2\le(1+\Lambda^2)|\nabla u|^2\le(\Lambda+\Lambda^3)J_\Psi .
\]
Let $K\ge1$ be the number with $K+K^{-1}=\Lambda+\Lambda^3$. Since $|\nabla u|^2+|\nabla v|^2=2(|\partial\Psi|^2+|\dbar\Psi|^2)$ and $J_\Psi=|\partial\Psi|^2-|\dbar\Psi|^2$, the last inequality says that $|\dbar\Psi|\le\frac{K-1}{K+1}|\partial\Psi|$. A function in $W^{1,2}_{\mathrm{loc}}(\D)$ with this property has a continuous representative \cite[\S5.5]{AIM}. So, after a change of $v$ on a null set, $\Psi$ is $K$-quasiregular. It is not constant, and (i) gives the claim.
\end{proof}

\begin{proof}[Proof of Theorem~\textup{\ref{thm:E}(iii)}]
\emph{A positive solution.} For $h\in L^\infty(\D)$ let $T_Ah\in W^{1,2}_0(\D)$ be the solution of $\int_\D\langle A\nabla(T_Ah),\nabla\eta\rangle\,dA=\int_\D h\eta\,dA$ for all $\eta\in W^{1,2}_0(\D)$, which is given by the Lax--Milgram lemma. We claim that $\|T_Ah\|_\infty\le\frac\Lambda2\|h\|_\infty$. Let $|h|\le1$ and $\psi=T_Ah$. For $k\ge0$ put $\eta_k=(\psi-k)^+$, $m(k)=|\{\psi>k\}|$ and $I(k)=\int\eta_k\,dA=\int_k^\infty m$. Testing with $\eta_k$ we get $\Lambda^{-1}\|\nabla\eta_k\|_2^2\le I(k)$. By the Sobolev inequality in its isoperimetric form, $\|\eta_k\|_2\le\frac1{2\sqrt\pi}\|\nabla\eta_k\|_1\le\frac1{2\sqrt\pi}m(k)^{1/2}\|\nabla\eta_k\|_2$. Hence
\[
I(k)^2\le m(k)\|\eta_k\|_2^2\le\frac{m(k)^2}{4\pi}\|\nabla\eta_k\|_2^2\le\frac{\Lambda\,m(k)^2}{4\pi}I(k) .
\]
So $I(0)\le\frac\Lambda{4\pi}\pi^2$ and $-(\sqrt I)'=m/(2\sqrt I)\ge\sqrt{\pi/\Lambda}$ at almost every $k$ with $I(k)>0$. It follows that $I(k)=0$ for $k\ge\frac\Lambda2$, that is, $\psi\le\frac\Lambda2$. The same holds for $-\psi$, and the claim is proved. By the claim, the operator $T_{A,q}\colon h\mapsto T_A(qh)$ has norm at most $\frac13$ on $L^\infty(\D)$. Therefore $\varphi=\sum_{i\ge0}T_{A,q}^i1$ satisfies $\varphi=1+T_A(q\varphi)$ and $|\varphi-1|\le\frac12$, so that $\varphi\in W^{1,2}(\D)$ and $\dv(A\nabla\varphi)+q\varphi=0$ in the weak sense.

\emph{Reduction to \textup{(ii)}.} Put $u=F/\varphi\in W^{1,2}_{\mathrm{loc}}(\D)$. Then $\varphi^2A\nabla u=\varphi A\nabla F-FA\nabla\varphi$. For $\eta\in C_c^\infty(\D)$ the functions $\varphi\eta$ and $F\eta$ are bounded, belong to $W^{1,2}_0(\D)$ and have compact support. So they are admissible test functions, and since $A$ is symmetric, we get
\[
\int_\D\langle\varphi^2A\nabla u,\nabla\eta\rangle\,dA=\int_\D\langle A\nabla F,\nabla(\varphi\eta)\rangle\,dA-\int_\D\langle A\nabla\varphi,\nabla(F\eta)\rangle\,dA=\int_\D(qF\varphi\eta-q\varphi F\eta)\,dA=0 .
\]
Thus $\dv(\varphi^2A\nabla u)=0$, and $\varphi^2A$ satisfies the hypotheses of (ii) with $4\Lambda$ in place of $\Lambda$. By the proof of (ii), $u$ has a continuous representative. The inequalities $\frac23|F|\le|u|\le2|F|$ hold almost everywhere, hence everywhere for this representative. So $u(0)=0$, $u$ is not constant, the sets $\{u>0\}$ and $\{F>0\}$ differ by a null set, and $\beta_u\le\beta_F+\log3$, where $\beta_F$ is the exponent in \eqref{eq:thmE} for $F$. Since $\log(3+\beta_F+\log3)\le2\log(3+\beta_F)$, the claim follows from (ii).
\end{proof}
```

### M3a (MAJOR): Section 1.6: credit for the forest lemma and for the reduction with measurable coefficients

*Old text:*

```latex
goes back to Gross \cite{Gr}, and the length--area method is standard.
```

*New text:*

```latex
goes back to Gross \cite{Gr}, and the length--area method is standard. That the solutions of $\dv(A\nabla u)=0$ are real parts of quasiregular maps is classical; for matrices that are not symmetric see Alessandrini and Nesi \cite[\S1.3]{AN}.

The sum $\sum_Q\sqrt{\mathsf n(Q)}$ of Section~\ref{ss:larger-intro} is known as the energy, with exponent $\frac12$, of a channel network in models of river basins. Balister et al.\ \cite[Theorem~4]{Bal} proved that its minimum over all spanning trees of the grid $\{1,\dots,n\}^2$, with edges between points at $\ell^\infty$-distance $1$, is of order $n^2\log n$. Their proof of the lower bound treats forests rooted at the boundary. Lemma~\ref{lem:forest} is the corresponding statement for cells on a surface; we give a different proof.
```

### M3b (MAJOR): bibliography: two entries

*Old text:*

```latex
\bibitem[Be]{Be}
L.~Bers,
```

*New text:*

```latex
\bibitem[AN]{AN}
G.~Alessandrini and V.~Nesi, \emph{Beltrami operators, non-symmetric elliptic equations and quantitative {J}acobian bounds}, Ann. Acad. Sci. Fenn. Math. \textbf{34} (2009), no.~1, 47--67; arXiv:0707.0727.

\bibitem[Bal]{Bal}
P.~Balister, J.~Balogh, E.~Bertuzzo, B.~Bollob\'as, G.~Caldarelli, A.~Maritan, R.~Mastrandrea, R.~Morris and A.~Rinaldo, \emph{River landscapes and optimal channel networks}, Proc. Natl. Acad. Sci. USA \textbf{115} (2018), no.~26, 6548--6553, \href{https://doi.org/10.1073/pnas.1804484115}{doi:10.1073/pnas.1804484115}.

\bibitem[Be]{Be}
L.~Bers,
```

### M3c (MAJOR): Section 1.6: list of new results

*Old text:*

```latex
As far as we can tell, Theorems~\ref{thm:A} and~\ref{thm:C}, Theorem~\ref{thm:B} for $q\not\equiv0$ and the necessity in Corollary~\ref{cor:D} are new.
```

*New text:*

```latex
As far as we can tell, Theorems~\ref{thm:A} and~\ref{thm:C}, Theorem~\ref{thm:B} for $q\not\equiv0$, the necessity in Corollary~\ref{cor:D} and, except for harmonic functions, Theorem~\ref{thm:E} are new.
```

### m1 (MINOR): Theorem C is certainly not sharp for fixed R on analytic surfaces (the quoted theorem of Donnelly and Fefferman); the paper should say so

*Old text:*

```latex
We do not know whether Theorem~\ref{thm:C} is sharp when $R\sqrt\lambda\to\infty$.
```

*New text:*

```latex
We do not know whether Theorem~\ref{thm:C} is sharp when $R\sqrt\lambda\to\infty$ and $R\to0$. For fixed $R$ and real-analytic metrics it is not, by the theorem of Donnelly and Fefferman quoted in Section~\ref{ss:problem}.
```

### m2 (MINOR): $\beta^*(F)$ can be infinite (for example for unbounded $F$), and (1.4) needs a convention

*Old text:*

```latex
with an absolute constant $c'>0$ (Section~\ref{ss:proofB}).
```

*New text:*

```latex
with an absolute constant $c'>0$ (Section~\ref{ss:proofB}); the right-hand side is $0$ if $\beta^*(F)=\infty$.
```

### m3 (MINOR): finiteness of $\nu$ is the remark after Lemma 7.2, applied to a smaller disc, not the lemma for the disc of radius r itself

*Old text:*

```latex
By Lemma~\ref{lem:val-growth}, $\nu<\infty$.
```

*New text:*

```latex
By the remark after Lemma~\ref{lem:val-growth}, $\nu<\infty$.
```

### m4 (MINOR): the sentence can be read as if one harmonic worked for all caps, which is impossible (for fixed $f$ the ratio tends to $\frac12$ as the radius tends to $0$); in the companion paper $f$ depends on the radius

*Old text:*

```latex
which constructs, for every $c>0$ and all large $n$, spherical harmonics of degree $n$ with this asymmetry on all caps of radius at most $c/n$ about a point.
```

*New text:*

```latex
which constructs, for every $c>0$, all large $n$ and every $r\in(0,c/n]$, a spherical harmonic of degree $n$, depending on $r$, that vanishes at the north pole and has this asymmetry on the cap of radius $r$ about it.
```

### m5 (MINOR): Corollary D(i): $C/\log\lambda_i$ is undefined or negative for $\lambda_i\le1$, so the hypothesis should be required for large $i$ only (this is all that is used, also in (ii))

*Old text:*

```latex
If $\ratio(f_i,D_i)\le C/\log\lambda_i$ for all $i$, with a constant $C$, then
```

*New text:*

```latex
If $\ratio(f_i,D_i)\le C/\log\lambda_i$ for all large $i$, with a constant $C$, then
```

### m6 (MINOR): abstract: "the same authors" follows a sentence about Nazarov and Sodin and is ambiguous

*Old text:*

```latex
this answers a question of the same authors about the scale:
```

*New text:*

```latex
this answers a question of Nazarov, Polterovich and Sodin about the scale:
```

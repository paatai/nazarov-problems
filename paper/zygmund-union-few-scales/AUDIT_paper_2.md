Curated by Paata Ivanisvili

# Paper audit 2: paper/zygmund-union-few-scales (problem N132) and sheet N132, items (xvi)-(xix)

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 3 (issues 1, 2, 4). Cosmetic: 2 (issues 3, 5). In the paper only two sentences change (issues 1, 3); issues 2, 4, 5 concern the sheet.
All theorems, propositions, lemmas and corollaries are correct as stated, including Proposition 8.3 and Proposition 8.4, which only the writer had read. Remark 8.2 needs one condition in its last sentence.

Text read: `main.tex` md5 d7171b6b8df315721cd0922f6f9964e3, commit 801b507b2; sheet of the same commit. Started Tuesday 29 December 2026, 20:44 PT; finished Tuesday 29 December 2026, 20:57 PT.

Not read: n132_AUDIT_paper_1.md. (An earlier report with the name of this file, on paper/sidon-spectra-uniform, md5 3b41b02b..., is archived as paper/sidon-spectra-uniform/AUDIT_paper_2.md; I compared the two files, they were identical.)

## 1. Quoted results (compared with the sources)

| Quotation | Source opened | Result |
|---|---|---|
| Nazarov 1993, question after Cor. 3.7 | verbatim text of the sheet | agrees word for word |
| [Iv1, Thms 1.2, 1.3, 1.5, 1.7], [Iv2, Thms 1, 3, 4], [Iv3, Thms 1.1, 1.2, Cor. 1.5] | main.tex of the three papers, numbers from the built files | statements and numbers agree; [Iv2, Thm 3] is stated for finite graphs only (issue 3) |
| Fournier 1973, Theorem 6 | full text of the article from an online copy, except one gap in the scan: the words after "K depending" in Theorem 6. The PDF of the publisher and of the repository were refused (403) | the description is correct. Remark 6 of the article gives the inequality: $\|F\|_2\le C\bigl(\int_E\lvert P+F\rvert\bigr)/\lvert E\rvert$ under $\|P\|_2\le\|F\|_2$, with $C$ depending on $\delta$; for the hypothesis $\|P\|\le B\|F\|$ "with the same constant $C$", but with a larger $K$. So the dependence on the set $E$ itself sits in $K$ only. Optional improvement O1 |
| Hare 1988 | full text | correct: Theorem A (uniformizable $\Lambda(2)$-sets in $\Z$; all $\Lambda(p)$-sets, $p>2$, belong to this class), Theorem B (other groups, with a condition on finite subgroups) |
| Mikheev 1975 | not opened; as quoted by Hare, p. 367 | correct |
| Saucedo, Tikhonov 2026 | abstract and Theorem 1.4 of the preprint | correct |
| Fan 1951 | registry data only | the inequality is proved in the paper anyway |

## 2. Statements of the paper

I read every proof line by line in main.tex and derived all estimates again. Numbers are those of the built PDF.

| Statement | Result | What I recomputed |
|---|---|---|
| Lemma 2.1 | VALID | $\int\lvert f_\nu\rvert^4\le(1+R)\|f_\nu\|^4$; $\mu^{1/2}J(1+R)^{1/2}\le\frac12$ iff $\mu\le1/(4J^2(1+R))$ |
| Lemma 2.2 | VALID | $d$ finite, nonincreasing; $c\in(a,b)$ and $\mu(E_n)-\delta>c$ because $\delta\le\frac{b-a}4$; $\delta<\mu-\mu^2$ for large $n$ because $2\delta\le b-b^2$; $\dim=d_0+1$ on a set of measure $>c$ contradicts $d(c)=d_0$; $b+\frac\delta2<1$ |
| Remark 2.3 | VALID | the lemma with $m'$ in place of $m_0$; (i) with $\max(m_1,\frac{1+m'}2)$ |
| Lemmas 3.1, 3.2 | VALID | $\rho$ is $\frac1N$ times a projection; $\|g_{A,A}\|\le J\cdot J\cdot2$; $\lvert g+\frac12\rvert^2\le\frac12F+\frac14X^2$ expanded |
| Lemma 4.1 | VALID | $\mu\{\lvert S_x\rvert\ge\frac m2\}\ge\frac{3m}4$; losses $\frac m8$ and $\sigma\le\frac m8$; exponents $2+\frac kW\ge0$; both Poisson bounds; $\frac{4\sigma}m\le\frac12$; constant $16(1+Y^2)B/m$ |
| Lemma 4.2, Remark 4.3 | VALID | $\eta<1$; $H'$ has at most $D-1$ negative intervals, also if $H$ has none; order (4.3) not circular; $\hat\chi$ decays |
| Proposition 5.1, Theorem 1.1 | VALID | orientation $k=\lambda'-\lambda$, $\lambda'\in A=\Lambda^{(j)}$, agrees with (3.3) and (1.3); $JR$ representations, $JD$ intervals; $s_j\le\frac14s_{j-1}$, $\beta_j\le\frac14s_{j-1}$; the case $j=1$ |
| Corollary 1.2 | VALID | (a) both orientations; (c) at most $\log_2\frac1\delta+2$ intervals; (d) $J+1$ terms against $c(\lambda)\le J$, count $4R$ |
| Example 5.2 | VALID (issue 3) | by hand, and 200 random graphs |
| Remark 5.3 | VALID | the two segments meet in an integer; rational weights |
| Proposition 6.1, Theorem 1.3, Remark 6.2 | VALID | $\Psi(-\frac12)=1$; (6.2)-(6.4); constants $\frac83+\frac83=\frac{16}3\le6$ and $\frac83+6\le9$; $\frac13+\frac29=\frac59$; $\T\times\Z/3$ |
| Proposition 7.1 | VALID | $\eta^2$; $\|C\|\le1$; $\|a-\alpha\|\le(R/N)^{1/2}$; factor $2^{-1/2}$ |
| Proposition 7.2 | VALID | $c(m)$ depends on $m$ only and is fixed before $R,\delta,Y$; $\|P\|\le2$, $2+e^{2\pi}\le3e^{2\pi}$; contradiction with (7.1) |
| Theorem 8.1 | VALID | all four steps; $\lvert(\operatorname{Re}\mathcal T(g))^\wedge(k)\rvert\le\frac1{2p}+q$; Fan's inequality; $\frac1{32}-\frac1{140}>0$; own exact program for $p\le13$ |
| **Remark 8.2** (writer only) | VALID WITH FIX (issue 1, minor) | order of the two spectra from $Z>\max B_i$ |
| **Proposition 8.3** (writer only) | VALID | see Section 3 |
| **Proposition 8.4** (writer only in this form) | VALID, sharp | see Section 3 |
| Proposition 8.5 | VALID | $2q\le\frac1{2C}$ iff $N\ge16C^2R$; $\delta=\frac1{2Cm}\le\frac12$; $\T\times\Z/2$ |

## 3. The three statements that only the writer had read

**Remark 8.2.** The order holds: $\min\Lambda_1\ge Z=2^{p+3}T$, $\max\Lambda_2\le2^{p-1}T+w<Z$. So Corollary 1.2(b) applies with $R=1$, and the first two sentences are correct. The last sentence is false as printed: the constant $-\frac12$ is a function without negative frequencies. The missing condition is $\int g\,d\mu=0$ (issue 1).

**Proposition 8.3: VALID.** Theorem 8.1(b) is used with $2M$. $\Phi_1$ has values in $[m-\omega,m+\omega]\subset[0,1]$, mean value $m$, other coefficients $\le\frac\omega{2M}$. Constants do not contribute, since $\Lambda_1\cap\Lambda_2=\emptyset$; the singular values are multiplied by $\omega$. The real and the imaginary part of $\one\cdot a_j(k)$ lie in intervals of length $\le\frac1n$; Hoeffding with deviation $t/\sqrt2$ gives $2\cdot2e^{-nt^2}$. The mean value is off by $\le\frac1n\sup\lvert\Phi_1'\rvert\le t$ for large $n$. The $4Mn+1$ events have total probability $\le(4Mn+1)4e^{-nt^2}\to0$. For $\lvert k\rvert>2Mn$: $\frac n{\pi\lvert k\rvert}<\frac1{2\pi M}$. The change to measure exactly $m$ costs $\le2t$ in every coefficient, so $\frac1{2M}+4t\le\frac1M$, and $\frac1{2M}+2t$ for $\lvert k\rvert>2Mn$. Weyl's inequality with the Hilbert-Schmidt norm $4t(\#\Lambda_1\#\Lambda_2)^{1/2}$; $t$ is fixed before $n$ and depends only on $\Lambda_1,\Lambda_2,M,m$. The order of the choices is correct.

**Proposition 8.4 without the condition $\#V_i=\#U_i$: VALID.** $\min\cK=\min V_i-\max U_i$ because all differences $v-u$ occur. If $\kappa_1=v-u$ with $v\ne v_i$ and $u\ne u_i$, then $v-u_i\in\cK$ lies strictly between $\kappa_0$ and $\kappa_1$. So $d=\kappa_1-\kappa_0$ is $v-v_i$ or $u_i-u$. Three indices give two with the same alternative, and $(v,v')\ne(v_i,v_j)$ because $d>0$. The equality of cardinalities is not used. **The bound $N\le2$ is attained for every $\cK$:** $V_1=\cK$, $U_1=\{0\}$, $V_2=\{0\}$, $U_2=-\cK$ satisfy (1) and (2). An exhaustive search over all $\cK\subset\{0,\dots,10\}$, $0\in\cK$, with 2, 3, 4, 6 or 8 elements found $N=2$, never $N=3$.

## 4. Programs (own code, folder /tmp of my machine; evidence, not proof)

- Theorem 8.1, Steps 1-3, exact integers, $p=3,5,7,11,13$: all $V_i-U_i=\cK$ bijectively, $R(\Lambda_1)=R(\Lambda_2)=1$, sets disjoint and ordered, $\max\lvert\hat g\rvert=\frac1{2p}$, $\|g\|^2=0.194,\ 0.160,\ 0.146,\ 0.125,\ 0.112$ ($\ge\frac1{32}=0.031$), all frequencies positive. The program in `code/` runs and gives the same numbers.
- Theorem 8.1, Step 4, floating point, model with $\psi$ replaced by the identity of $\Z^3$ and only the diagonal blocks: number of singular values $\ge\frac1{140}$ for $p=3,5,7$: 4, 12, 34.
- Example 5.2: 200 random graphs without 4-cycles, growth factor $\ge10$: $M(k)\le1$ for $k<0$, $R\le1$, $M(r_v)=\deg v$.

## 5. Issues

No fatal and no major issue. No theorem, proposition or corollary has to be changed.

**Issue 1 (minor). Remark 8.2, last sentence, main.tex line 557.** False as printed for $g=-\frac12$; the mean value $0$ is missing, and the uniformity is not mentioned. Replace the last sentence by (Lemma 4.2 with $D=0$ for $\frac12+g$, $B=\frac32$, $\beta=\frac14$)
```latex
By Lemma~\ref{lem:few} a function $g$ with mean value $0$, $\|g\|\le1$ and no negative frequencies cannot be close to $-\frac12$ on a set of given measure.
```

**Issue 2 (minor). Sheet, item (xix).** The heading names Propositions 8.4 and 8.5, but the text describes only Theorem 8.1 and Proposition 8.5. Proposition 8.4 (torsion-free groups) and Proposition 8.3 (indicator functions, the form that matters for Nazarov's question) are missing. Heading:
```latex
(Theorem~8.1, Propositions~8.3--8.5)
```
and after "other arithmetic statements are not excluded." insert
```latex
The multiplier $\Phi$ can be replaced by the indicator function of a set $E$ of any given measure $m\in(0,1)$, again with $|\hat\chi_E(r)|\le\frac1M$ for all $r\ne0$; then at least $M$ singular values are $\ge\frac1{150}\min\{m,1-m\}$ (Proposition~8.3). The pairs come from an exact structure in $\mathbb F_p^3$ (see the ideas below), a family of $p-1$ pairs $V_\lambda,U_\lambda$ with the same differences. In torsion-free groups such an exact family has at most two members (Proposition~8.4).
```

**Issue 3 (cosmetic). Section 1.2, graph example, main.tex line 96.** [Iv2, Theorem 3] is stated for finite graphs. By Lemma 2.1(a) nothing is lost with
```latex
let $\cG=(V,\mathcal E)$ be a finite graph without $4$-cycles,
```

**Issue 4 (minor). Sheet, "Outline of the proofs. Reduction."** "this condition" refers to nothing in the text before it. Replace the first sentence by
```latex
In the proof of the theorem on sets of measure larger than $1-\frac1J$ the condition $\mu(E)>1-\frac1J$ is used only in Step~2.
```

**Issue 5 (cosmetic). Sheet, item (xvi)(c).** The range of $\delta$ is missing. Replace "if for some $L\ge1$ all" by
```latex
if for some $L\ge1$ and $0<\delta\le1$ all
```

All replacement texts were compiled in copies: no errors, no undefined references, no overfull boxes; the paper keeps 14 pages, the sheet 15 pages.

## 6. Answers to the "points to attack" in STATUS.md

1. Lemma 2.2: correct. The spaces $V_n\oplus\C w_n$ live on sets of measure $>c$ with $c\in(a,b)$, where $d=d_0$; so dimension $d_0+1$ is excluded. $b\le m_1<1$ is used for $b-b^2>0$ and for $b'<1$. Infinite spectra are covered by Lemma 2.1(a) and heredity.
2. Lemma 4.1: correct for real $W\ge1$. $W$ enters only through $S_x$ and $N(x)$, whose averages do not depend on $W$; of $E$ only $\mu(E)\ge m$ is used.
3. Lemma 4.2: the order (4.3) is $\tau_0$, then $Y$, then $\tau_*$, and it is not circular. The interval $(-2W,-W]$ is removed, so $D$ drops by one; without negative frequencies $W=1$ and $0\le D-1$.
4. Proposition 5.1: correct. $\beta_j$ depends on $s_{j-1}$, and $s_j$ on $\beta_j$; $N$ is chosen last. The $k>0$ enter only through $\|G_j\|\le2J^2$.
5. Where $\lvert g\rvert>\frac12$: (6.3) with $t=X_+$ is correct. Theorem 1.3: only $\hat g(k^*)$ is small, the other factor is bounded by $\|g\|\le\frac32$; this is enough.
6. Proposition 7.2: $c(m)$ is fixed by (7.1) alone, before $R$, $\delta$, $Y$.
7. Theorem 8.1, Steps 2-4: correct (Sections 2 and 4 of this report).
8. See Section 3: all three hold; one sentence of Remark 8.2 needs a condition.
9. Fournier's Theorem 6 is described correctly (Section 1). Four web searches (uniform bounds for separated spectra; strictly 2-associated sets; Riesz sets $\Z^-\cup E$; recent papers on Nazarov's question) found no older bound that depends on $E$ only through $\mu(E)$. The nearest results: Fournier 1973 ($K$ depends on $E$); on the whole circle $\|F\|_2\le C\|P+F\|_1$ (quoted by Fournier in his Section 3). A search does not prove novelty; "as far as we can tell" on the sheet is the right wording.

## 7. Introduction, sheet, formal points

- Abstract and introduction claim nothing beyond the theorems. "In general none of these results applies" (Section 1.3) is correct: the pairs of Theorem 8.1, translated so that $\Lambda_1\subset\N$, $\Lambda_2\subset-\N$, are witnesses. Some $M(k)\ge\frac N8(1-\frac1p)$ remains for every anchoring; $M(k)\ge cN$ on about $p^2$ values $k$ excludes boundedly many translates; $p$ elements of $A_i$ in an interval of length $O(p^3)$ exclude bounded Sidon constants, $\Lambda(q)$-constants $O(q)$, and boundedly many digits.
- Sheet: (xvi)-(xix), the header, the outline and the open part agree with the paper, except issues 2, 4, 5. $\|g\|\ge\frac16$ follows from $\|g\|^2\ge\frac1{32}$. The question stays open for $\mu(E)\le\frac12$, and the sheet says so. The record "Fourth paper: draft, paper audit pending" has to be updated after the audits.
- First page, pdfauthor, acknowledgments sentence: exact. No other product or company names, no e-mail addresses. 14 pages, 10 references, all cited; no undefined references. MSC codes exist and fit.

## 8. Optional improvements (not conditions)

- O1. Section 1.3, Fournier: write the inequality, $\|F\|\le\frac{C_\delta}{\mu(E)}\int_E|P+F|\,d\mu$ for $k\ge K(\delta,E)$. Then the reader sees that only $K$ depends on the set $E$ itself. (The words on $K$ in Theorem 6 are missing in the scan that I read; the form of the inequality is from Remark 6. Compare with the printed article.)
- O2. (1.3): say that $D$ is counted for each pair $(i,j)$ separately. The proof uses this reading ($JD$ intervals).
- O3. After Proposition 8.4: the number 2 is attained for every $\cK$: $V_1=\cK$, $U_1=\{0\}$, $V_2=\{0\}$, $U_2=-\cK$.
- O4. Section 1.3, last sentence of the first paragraph: add "for example not to the pairs of Theorem 8.1, after a translation".
- O5. Proposition 7.1: state it with $2^{-1/2}\eta$, which is what the proof gives.
- O6. Proof of Lemma 4.1: the function $q(z)$ has the same letter as $q=(R/N)^{1/2}$ in Sections 3, 6, 7, 8.

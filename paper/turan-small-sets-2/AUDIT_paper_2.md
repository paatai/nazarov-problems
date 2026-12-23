Curated by Paata Ivanisvili

# Paper audit 2: *Turán's lemma with small exceptional sets, II: exceptional sets with small neighbourhoods* (N234)

Audited file: `main.tex`, md5 `097497b32b5975c1dbdb662133514ea2` (576 lines, 12 pages). Tuesday 22 December 2026, 05:33–05:45 PT.
I was given the md5 `d14f929eab940034c932378400585a60`. The file was replaced at 05:33:18 PT, while I read it. I read the first version once and then the current version completely. The changes that I noticed (abstract, a parenthesis after Corollary 1.4, the credit sentence at the end of Section 1.3, the last sentences of the proof of Corollary 1.4) are correct.

I did not open the report of the other paper audit. While I looked for copies of the cited papers, I listed the folder `/tmp/pa_tss2/lit`, which is probably scratch space of the other auditor. I saw file names and the text of third-party papers, nothing of the audit, and I did not use the folder again.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 5 (all in `code_audit2/fixes.diff`, tested: three runs of pdflatex, no warnings, 12 pages).

All statements are correct as printed, and all proofs are complete and correct. One optional strengthening of Corollary 1.6 is in `code_audit2/optional_spread.diff` (Section 5); it needs a second check before it is used.

## 2. Statements and proofs, line by line

Every step below was derived again independently of the text.

| Statement | Result |
|---|---|
| Proposition 1.1 (central version) | correct. Direct part: $\lvert X\rvert\le\lvert E\rvert^{1/2}$, $B_c$ non-decreasing, window $[s-r,s+r]\subset I$. Converse for all $\lvert X\rvert\le1$: $B_c$ is non-decreasing because $B\le1$ on $(0,x_0)$; for $\lvert X\rvert\ge2x_0$ Lemma 2.5(i) is enough |
| Theorem 1.2 | correct, from (4.3) with $\rho=r$ and Lemma 3.1 ($n^{3/2}\cdot n^2$) |
| Corollary 1.3 and (1.7) | correct. $\lvert E_\delta\rvert\ge2\delta$ for $E\ne\emptyset$; both inequalities in (1.7) checked, with the factor $\sqrt3\le2$. The class statement needs only $\theta(E)\le\omega(\lvert E\rvert)$ |
| Example after (1.7) | correct. $E_\delta\subset G_{2\delta}$, $\lvert E\rvert/\delta\le\delta^{1/2}$, and $\lvert G_{2\delta}\rvert\to\lvert G\rvert=0$ because $G$ is compact |
| Corollary 1.4 | correct, $\delta=(m\lvert E\rvert)^{2/3}/m$; the cases $m\lvert E\rvert=0$ and $>1$ are treated; $B\le C$ on $(0,x_0)$ |
| Local use of Halász's theorem after Corollary 1.4 | correct; for equally spaced intervals $\varrho=\lvert E\rvert/(1-\lvert E\rvert)$, and $\theta(E)\ge c$ if their number exceeds $\lvert E\rvert^{-1}$ |
| Theorem 1.5, Corollary 1.6 | correct. All powers of 2 and of $r$ were recomputed: $K_*\le2^{12}$; $\lvert S_\delta\rvert\le\frac{7r}{256}$; $\eta^3r=2^{27}r^{11/2}$; last term $2^{-14}\tau r^{-11/2}\le2^{-14}\tau^{1/12}$ |
| Theorem 1.7 | correct for all $n\ge n_0(c_0)$. Exponents: (a) $\frac14+\frac14$, (b) $\frac14+\frac38$, (c) $q>\frac r{128L\lvert E\rvert}$. $\sup_{I\setminus E}\lvert P\rvert>0$ follows from the strict inequality (1.10) |
| Lemma 2.5 | correct; (ii): $\frac{\pi^2n^2}4\lvert E\rvert\le\frac12$ |
| Proposition 2.6 (lattice inequality) | correct. $d\ge3n$ also for coinciding $w_j$; $\deg R\le N$; $m\ge\frac27$; $\frac27-\frac18=\frac9{56}\ge\frac18$; $16n\cdot\frac8n=128$ |
| Lemma 3.1 | correct, $a\le\frac r{1-2r}\le2r\le\frac12$ |
| Lemma 4.1 (window estimate) | correct. (i) at most $\frac79Ny$ integers $k$, each with $\frac1k\le\frac1{Ny}$; (ii) $\lvert\sigma-y\rvert<2\varepsilon$, probability $\le\frac14$; (iii) $\frac14+\frac12<1$ |
| Remark 4.2 | correct; $2\varepsilon w=\frac{32}{65}\lvert M\rvert<\frac12\lvert M\rvert$ |
| Proposition 4.3 | correct, (4.2) and (4.3). Three cases for (4.3); in the last one $(n\rho/\delta)^{1/2}<\frac\pi2n^{3/2}$ |
| Remark 4.4 | correct. $g\ge\lvert E\rvert$ from $(m+2)\lvert E\rvert\le1$; $m(m+2)\le4m^2$ |
| Lemma 5.1 | correct; the measure $2h$ in (ii) includes the two ends, where the centre of $K_t$ is constant |
| Remark 6.1 | correct; $\frac CL\le\frac{\eta c_0}{16}\le\frac{c_0}8$ |
| Section 7.1, example; Section 7.2 (2), reduction to finite unions | correct; $\lvert P\rvert^2$ is real analytic |

**Statements with only one check so far, or new in the paper** (items N1–N6 of `STATUS.md`, Remark 4.2 with $n^{1/2}$, the converse in Proposition 1.1): for each of them the proof is complete and correct.

**Numerical checks** (evidence only; `code_audit2/checks.py`, output `checks.txt`):
1. Proposition 2.6, best constant by linear algebra with 50 digits, 160 random configurations with $n\le5$, real, complex and clustered exponents, $\#J\le6$: no violation; the bound is never closer than a factor $e^{6.1}$.
2. Lemma 4.1, exact rational computation for 393 random sets: the mean number of holes with $k\ge3$ is at most $0.32\cdot4N\lvert F\rvert$; the bound for the outermost indices is attained but not exceeded.
3. Remark 4.4, the inequality for the exponents, 200000 random configurations: at most $0.87$ of the bound.

## 3. Sources, credit, novelty

- **Halász 1983, Theorem 1:** page image of p. 259. Same statement, constants and range $0<a\le1$, $\mathrm{Re}\,\lambda_j\ge0$.
- **Nazarov 1993, Theorems 1.4 and 1.5:** Russian original, pp. 14–15. The proof gives exactly $(16e/(\pi\mu(E)))^{n-1}$, and Theorem 1.5 has $A=316$.
- **Erdélyi:** Theorem 2.3 of arXiv:1602.02315, same constant $\frac{\pi n}2$, for all purely imaginary exponents.
- **[Iv1]:** Sections 1.1, 1.5, 1.6 and 10.2, Lemmas 1.1 and 2.11, Theorems A and B, Corollary 3.2, Propositions 10.2 and 10.3: numbers and contents agree. **[Iv2]** (sheet N234, item (vii)): title, inequality and the factor $n$ agree.
- **Zhang:** title, version and statement of the abstract agree. **Crossref:** data of [BE00], [Er], [FY] agree. The other entries are identical to those of the first paper. I did not open [LR], [BE00], [Na00] and [FY] again; they are used only for history, not in proofs.
- **Search:** two web searches on small exceptional sets, robust Turán inequalities and sparse Fourier sums with missing or corrupted samples. I found nothing that contains Theorems 1.2, 1.5 or 1.7. The claim of novelty is worded carefully and is fair.
- The abstract and the introduction claim nothing beyond the theorems. The open question is called open in the abstract, in Section 1.3 and in Section 7.

**House style:** author line, pdfauthor, the one disclosure sentence and the other formal rules are respected.

## 4. MINOR issues (all in `fixes.diff`)

1. **Section 1.2.** “Limits of sums in $\mathcal E_n$ with frequencies tending to $0$ are polynomials” is not what the argument needs, and such limits need not exist. New text: “Every polynomial of degree less than $n$ is a uniform limit on $I$ of sums in $\mathcal E_n$ whose frequencies tend to $0$”.
2. **Proof of Corollary 1.3.** In $r=\max\{32\lvert E_\delta\rvert,\delta\}$ the maximum is always the first number, because $\lvert E_\delta\rvert\ge2\delta$. New: $r=32\lvert E_\delta\rvert$ and $6\sqrt{2r}=48\lvert E_\delta\rvert^{1/2}$. This is shorter.
3. **Section 7.1.** The letter $\theta$ for a density clashes with the number $\theta(E)$ of the introduction. New letter: $\alpha$.
4. **Remark 4.4.** The equation number (4.5) is never used. Removed.
5. **Preamble.** The macro `\Z` is never used. Removed.

## 5. Optional: a stronger Corollary 1.6 (`optional_spread.diff`, to be applied after `fixes.diff`)

*Let $\psi\colon(0,1]\to[0,\infty)$ with $\psi(x)\to0$ as $x\to0$, and $\varphi(n)=o(n)$. Then Problem Q holds on the class of pairs with $\Lambda(P)\lvert E\rvert^2\le\psi(\lvert E\rvert)\,n+\varphi(n)$, with $B(x)=C(x^{1/6}+\psi(x)^{1/12})$.*

*Proof.* For these pairs $\tau\le\psi(\lvert E\rvert)+\varphi(n)/n$, so $\tau^{1/12}\le\psi(\lvert E\rvert)^{1/12}+(\varphi(n)/n)^{1/12}$. Insert this into (1.9), with $\varepsilon_n=\log(Cn^{7/2})+C(\varphi(n)/n)^{1/12}n=o(n)$. $\square$

This uses Theorem 1.5 fully. For example, for every fixed $a<2$ it gives Problem Q on the class $\Lambda(P)\le\lvert E\rvert^{-a}n$. The printed corollary does not contain this: for fixed small $\lvert E\rvert$ and $n\to\infty$, $\Lambda(P)\lvert E\rvert^2=\lvert E\rvert^{2-a}n$ is not $o(n)$. The diff changes the corollary, the lines before and after it, and one sentence of the abstract. **It needs a second check before it is used.**

## 6. For the merge
- The blind reconstruction of the target was not finished when this report was written. Section 2 covers the statements that depend on it.
- `STATUS.md` must be updated: md5 of `main.tex` and `main.pdf`, verdicts of the audits.

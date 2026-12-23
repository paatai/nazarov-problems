Curated by Paata Ivanisvili

# Paper audit 2: *Tail estimates for the basins of the gradient flow of a Gaussian entire function* (N066 and N067)

Audited file: `main.tex`, md5 `0cfba75866969c84a1928b02ec931fb8` (1339 lines, 29 pages), the same md5 at the start and at the end. Tuesday 22 December 2026, 06:58–07:33 PT. I did not open the report or the folder of the other paper audit.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 9 (all in `code_audit2/fixes.diff`; tested with `patch -p1` and three runs of pdflatex: no warnings, no overfull lines, 29 pages; with `\farfalse` in line 11 also without warnings, 25 pages).

All four theorems are correct as printed. One of the nine issues is a small gap in Section 5: Lemmas 5.3(b) and 5.9 are stated for a range of heights that is too small for their use in Section 5.7. The printed proof covers the larger range, so only the range in the two statements and one sentence of the proof change (issue 1). No other step of a proof has to be changed.

## 2. The points that the checks of the targets do not cover

**Lemma 2.1 (closeness to a given function). Proof complete and correct.** The relative density of the law of $\xi-F$ is $\exp(-\|F\|^2-2\mathrm{Re}\sum\xi_k\overline{F_k})$, the set $\mathcal B$ is symmetric, and $\cosh\ge1$. With $K=\lceil8e\varrho^2\rceil$ the terms $k\le K$ give $\frac\varepsilon2$ by Cauchy–Schwarz, the other ones at most $2^{-K}\le2^{-8e\varrho^2}\le\frac12e^{-\varrho^2}\le\frac\varepsilon2$. Šidák's theorem holds for every covariance matrix, also a singular one (Theorem 1 of the 1967 paper, seen in the original), so the dependence between the coefficients at different centres does no harm. The passage to infinitely many conditions is monotone. For $k\le K$ a condition costs $c\varepsilon^2/(K+1)\ge e^{-C\varrho^2}$, because $\varepsilon\ge e^{-\varrho^2}$; there are at most $C\varrho^2$ such $k$; the product over $k>K$ converges. This gives $e^{-C\varrho^4}$ for each disc.

**Lemma 2.3 (second moment of the number of local maxima). Proof complete and correct.** $f^\sharp$ has the covariance $|1-r^2|e^{-r^2/2}<1$ for $r>0$, and $1-(1-r^2)^2e^{-r^2}=3r^2+O(r^4)$, so the last factor is at most $Cr^{-2}$ for $0<r\le\sqrt2$. The Rice formula for the second factorial moment needs only that $f^\sharp$ is smooth, that $(f^\sharp(z),f^\sharp(w))$ is nondegenerate for $z\ne w$, and that almost surely all zeros are nondegenerate; all three hold. If $g(z)=g(w)=0$, then $|\partial_eg(z)|\le rS$ by Taylor's formula, so $|J(z)J(w)|\le r^2S^4$ (at a zero of $g$ the weight $e^{-|z|^2/2}$ enters $J$ only as a factor $\le1$). The step with the conditional law is right: $f$ is the sum of a field with the conditional law and an independent centred field, and $S$ is a seminorm, so Jensen's inequality gives $\mathbb E[S^4\,|\,\cdot]\le\mathbb ES^4<\infty$. A simulation agrees: the two-point intensity stays bounded as $r\to0$ (0.068 at $r=0.02$) and tends to $(5/(3\pi))^2=0.281$ for large $r$.

**The sum in Section 4.8. Correct.** $\varrho_i\ge1$ and $\varrho_i^2\ge\log(1/\varepsilon_i')$. Each $\mathcal N_e$ is covered by $C(R)\ell_i$ discs of radius $\varrho_i$, there are $b^{k-i}$ edges of generation $i$, and $\varrho_i^4\le C(R)(1+\log(4\ell_i/c_*))^2\le C(1+i)^2$ with a constant that depends on the parameters. As $\ell_i=X\rho^{i+1}$, the sum is at most $Cb^k\sum_i(\rho/b)^i(1+i)^2\le Cb^k$, uniformly in $k$, because $\rho/b\le\frac12$.

**The simplifications in Sections 3–6. All correct.**
- *Section 3.* $[0,1]^2$ is contained in the $R$-cell of 0 (since $R\ge101$), so $0\in\mathcal U$ by (K1), and no union over positions is needed. The remark at the end of the section is right: Steps 2 and 3 do not use (K2), and a set that meets $m$ unit cells meets at least $m/R^2$ of the $R$-cells.
- *Section 4.* (4.14) holds without the factor 2: for $|\mathrm{Im}\,\zeta|\le1$ the real part of $e^{\pm\zeta}$ is positive, so $|1+e^{\pm\zeta}|\ge\max(1,e^{\pm\mathrm{Re}\,\zeta})$.
- *Section 5.* The fixed ratio $r=2^{-1/10}$ is consistent everywhere ($g_{j-1}=rg_j$; $3r\ge2$ and $\frac12(3-u)^2+0.9u\ge2.295$ in the proof of Lemma 5.7(a); $L_j\le H_j\le5\mu2^{j/2}$). The new names for the children and for the separatrices are used consistently.
- *Section 6.* With (2.4) the off-diagonal row sums in Step 3 of the proof of Lemma 6.1 are at most $2(a^2+1)5^{a^2}\sum_{i\ge1}e^{-100a^2i^2}$, which is far below $\frac12$ for $a\ge1$.

## 3. All other statements

I derived every step again.

| Statement | Result |
|---|---|
| Lemma 2.2, facts (E1)–(E4) | correct; $\mathrm{div}\,\nabla U=-2$; polar coordinates at a simple zero give $J\to1$. (E3) and (E4) are Lemmas 7.3 and 7.4 of [Iva1], as quoted |
| Theorem 3.1, Lemmas 3.2–3.5, Remark 3.6, upper bounds in Theorems 1 and 2 | correct. Checked: packing number $(2k+3)^2$; Hölder with 100 classes and $200\lambda_1\le1$; $5=1+\frac2\pi\cdot2\pi$; Lemma 3.5 for both sizes of $\mathcal J$; in Step 2 a crossing arc meets at least $\lceil R/2\rceil$ unit cells, and $16\log R/\varepsilon=R/4$; in Step 3 both brackets tend to 0 as $R\to\infty$ ($P\approx R/2$ and $P_1\approx R/1600$ are both of order $R$, but the base of the power $P_1$ tends to 0); $2\cdot2^ne^{-1000n_1}\le2e^{-9n}$ against $e^{5n}$ sets |
| Lemma 4.1, Proposition 4.2, deduction of the lower bound in Theorem 1 | correct |
| Lemma 4.3 | correct. $\delta_h$ is analytic and decays in the strip; the measure of a functional on $Y$ integrates $e^{\lvert w\rvert/8}$, so $H$ is analytic near $\mathbb R$ and Fubini's theorem applies; compactness in $h$ |
| Order of the parameters, Lemma 4.4, (4.3)–(4.5), norm (4.8), remote terms (4.9) | correct. $\sigma_i\ge\frac12$ because $(\frac14-\kappa)+\kappa'+\frac14\le\frac12$; $(q+1)s_i\le\ell_i$ |
| Proposition 4.5, Steps 1–7 | correct. Junctions: signs in (4.16) and (4.17); outer normal in Step 6; Case I: the term $\kappa e^{-x^2/10}$ beats $\kappa^4e^{-x^2}$; Case II: $\kappa'$ beats $\kappa^2n$ |
| Theorem 5.1, Lemma 5.2 | correct; $x_s=1.4397$, $x_b=1.6869$, $\nu=16.59$, $y'(0)=-4.195$ |
| Lemma 5.3, Lemma 5.9 | correct as printed, but the range $\lvert y\rvert\le\frac14\lambda_0$ is too small for Section 5.7: **issue 1**; see also issue 2 |
| Lemmas 5.4–5.6, constants (5.6) | correct; $L_j,H_j$ and the choice of $\mu$ after $G$ |
| Lemma 5.7 | correct; all five contributions in (a), the trunk, and (b), (c) recomputed |
| Lemmas 5.8, 5.10 | correct; $1+\mathrm{Re}\,\omega>0$ along the curves in Lemma 5.10 |
| Lemma 5.11, Proposition 5.12 | correct with issue 1 repaired. $\lvert Y_v\rvert\le\frac18\lambda_0<\frac12\lambda_0$ gives the signs on the faces; at the common zero no path is modified (Claim 2) |
| Proposition 5.13 | correct. The recursion for $\beta_v$ closes because $\sum_jg_j^{-2}\le8G^{-2}$; the induction gives $\beta_v\le A_0\prod(1+q_k)$ |
| Proposition 5.14 | correct. Precision $e^{-3\max(E_1,D_j)}$, labels, $2Ee^{-3E}\le2^{-n-5}$, area in Step 5 |
| Section 5.10 | correct; $\|F\|^2\le C2^{1.03n}$, the sum is dominated by $2^nE_1\approx2^{7n/5}$ and by $j=n$ |
| Lemmas 6.1, 6.2 | correct for all $D\ge C_0\log R$; $\frac D{200}+9a^2=\frac{11D}{400}\le\frac D{36}$, $\frac D{36}-\frac{0.99D}8\le-\frac D{12}$ |
| Theorem 3 | correct at both ends of the range of $T$. Upper bound: $t_0\le\frac32T$, $R^2/(6T)>2D$. Lower bound: flux $\frac\pi2$, $\lvert X\rvert\le2R+2s+2$, area $\ge0.67e^{-T/3.6}\ge e^{-T}$, $D_1\le CR^2/T$ |
| Remark 6.3, Theorem 4 | correct; $R^4T^{-3/2}=\frac1{256}N^{7/5}$ |
| Abstract, Sections 1.1–1.5 | no claim beyond the theorems; the open part of Question 12.4 is called open. Wording: issues 4, 5, 8 |

## 4. Issues (all MINOR, all in `fixes.diff`)

**1. Range of the heights in Lemmas 5.3(b) and 5.9 (gap in the printed text, repaired).** In Section 5.7 the exit point at the height $\tilde y_v$ is defined, for every $\lambda\in\mathcal Q$, as a limit of exit points of curves that enter at heights $y\to\tilde y_v$, and Lemma 5.11 uses its continuity. But $|\tilde y_v|$ can be close to $5\lambda_0$: numerically $\tilde y\approx-4.19\lambda$, so $|\tilde y|>\frac14\lambda_0$ as soon as $|\lambda|>0.06\lambda_0$. For these $\lambda$ the printed statements, with $|y|\le\frac14\lambda_0$, say nothing near $\tilde y$. The proof of Lemma 5.3 works for $|y|\le6\lambda_0$: by Step 3 the height $y_0$ at $x=-2$ satisfies $|y_0|\le6\lambda_0+0.05(|y_0|+\lambda_0)+o(1)$, hence $|y_0|\le7\lambda_0\le\lambda_2$, and Steps 1 and 2 apply. I checked the repaired statements and every place where they are used (Lemmas 5.9 and 5.11, Propositions 5.12–5.14). Numerically, for ten pairs $(\lambda,g)$ no curve with $|y|\le6\lambda_0$ leaves on the wrong side. The source `targets/neighbour-tail-lower/constructor_A.md` (Lemmas 4.1(b) and 6.2) has the same range.
- Lemma 5.3(b), old: `$|y|\le\frac14\la_0$, $y\ne\tilde y$, leaves $\fB$` new: `$|y|\le6\la_0$, $y\ne\tilde y$, leaves $\fB$`
- Proof, last paragraph, old: `with $|y|\le\frac14\la_0$ is at $x=-2$ at a height $\le\la_0$, so Steps~1 and~2 apply to it.` new: `with $|y|\le6\la_0$ is at $x=-2$ at a height $\le7\la_0\le\la_2$, so Steps~1 and~2 apply to it. As $|\tilde y|\le5\la_0$, there are such curves on both sides of the inner separatrix, for all $\la$.`
- Lemma 5.9, old: `with $\tilde y_v<y\le\frac14\la_0$ and $y\ge-\frac14\la_0$ leaves it` new: `with $\tilde y_v<y\le6\la_0$ leaves it`; old: `The same holds for $|y|\le\frac14\la_0$, $y<\tilde y_v$ and the child` new: `The same holds for $-6\la_0\le y<\tilde y_v$ and the child`

**2. Proof of Lemma 5.3, Step 1.** The outer separatrix runs along $[x_s,x_b]$, which is not contained in $\mathcal K$, so $\hat\eta$ has to be small there, too.
- old: `and $|\hat\eta|\le\la_2$ near $\cK$ the following holds.` new: `and $|\hat\eta|\le\la_2$ in a fixed neighbourhood of $\cK\cup[x_s,x_b]$ the following holds.`

**3. Section 2.5, credit to Gass and Stecconi.** "All moments are finite by a general theorem" is not what the paper [GS24] gives directly. Its Theorem 1.1, for the number of zeros of a Gaussian field $F$, asks for the $p$-th moment that $(\partial^\alpha F)_{|\alpha|\le p-1}$ is nondegenerate at every point. The critical points of $U$ are the zeros of $F=f'-\bar zf$. For $p=2$ the condition holds (at 0 the three complex variables are $\xi_1$, $\sqrt2\,\xi_2$, $-\xi_0$). For $p\ge3$ it fails, because $\partial_{\bar z}^2F=0$. Theorem 1.2 there concerns critical points of the Gaussian field itself, not of $\log|f|-\frac12|z|^2$, and the general Theorem 1.13 needs an interpolation space that would have to be constructed for this field. Also "its second moment" (of the point process) is not precise.
- old: `We need its second moment. (All moments are finite by a general theorem of Gass and Stecconi \cite{GS24}; for the second one there is a short proof.)`
- new: `We also need that the number of local maxima in a square has a finite second moment. This is a case of a theorem of Gass and Stecconi \cite[Theorem~1.1]{GS24}, applied to the Gaussian field $f'-\bar zf$. We give a short direct proof.`

**4. Paragraph after Theorem 4.** The first sentence is wrong for $N_z$: the event $N_z\ge N$ does not require separate places. In [Iva2] the $N$ other zeros lie near one circle of radius $\frac12$.
- old: `Both $N_z\ge N$ and $X_z\ge N$ require that $B_z$ reaches about $N$ separate places. Theorem~\ref{t:X} shows that the construction behind the lower bound of Theorem~\ref{t:N} is optimal for sample points.`
- new: `If $X_z\ge N$, then $B_z$ meets at least $N$ of the squares $m+[0,1)^2$. In the construction behind the lower bound of Theorem~\ref{t:N} the basin also reaches $N$ separate places, and Theorem~\ref{t:X} shows that this construction is optimal for sample points.`

**5. Section 1.3, "Tails".** In [Iva2] the $N$ other zeros lie near the circle of radius $\frac12$, not necessarily inside.
- old: `are crowded in a disc of radius $\frac12$; here` new: `are crowded in a disc of radius about $\frac12$; here`

**6. Sentence after Lemma 6.1.** [NSV07, Theorem 4.3] is stated for curves and for $\log^2\varrho\le M\le\varrho^2$, in a disc of radius $\varrho^4$; so an upper limit for $D$ is missing, and no covering argument is needed.
- old: `For $D\ge(\log R)^2$ and $L$ of order $R$ this is, up to a covering argument, \cite[Theorem~4.3]{NSV07}.`
- new: `For $(\log R)^2\le D\le R^2$ and $L$ of order $R$ this is contained in \cite[Theorem~4.3]{NSV07}, which is stated for curves.`

**7. Section 1.1, reference [5] of the quotation.** The paper is named but not cited, and the source stresses that the mean numbers are proved there for another model.
- old: `Here [5] is a paper of Douglas, Shiffman and Zelditch, which contains the mean number of critical points per zero.`
- new: `Here [5] is the paper \cite{DSZ04} of Douglas, Shiffman and Zelditch. It contains the mean number of critical points per zero for a closely related model of Gaussian polynomials.` and the entry [DSZ04] in the bibliography (Comm. Math. Phys. **252** (2004), 325–358, arXiv:math/0402326; there Corollary 5: $\frac{4(N-1)^2}{3N-2}$ saddles and $\frac{N^2}{3N-2}$ local maxima for the degree $N$).

**8. Sentence after Theorem 2.** It is not proved that there is an exponent.
- old: `This is a partial answer to Question~12.4: the exponent lies between $1$ and $\frac75$, but we do not know it.`
- new: `This is a partial answer to Question~12.4: the order of $-\log\PP\{N_z>N\}$ lies between $N$ and $N^{7/5}$, but we do not know it.`

**9. Preamble.** The macros `\cH` and `\cov` are not used; removed.

*Remark, no fix needed.* As the source of Section 6 has been verified, the switch `\iffar` is no longer necessary. It does no harm.

## 5. Sources and credits

- **Nazarov–Sodin–Volberg 2007** (arXiv v3). Theorems 1.2–1.6 and 4.3, Lemmas 2.4–2.6, 3.1 and 7.2, Claim 5.3, Sections 6, 8.2 and 9.2: numbers, hypotheses and contents agree with their use. The quotation from Section 12.3 is verbatim. The credits in Sections 1.3 and 1.4 (small gradient along long curves, crests, balance for one curve) are fair. See issues 6 and 7.
- **Gass–Stecconi 2024** (arXiv v2): issue 3.
- **Royen.** The paper neither uses nor cites the Gaussian correlation inequality, and it does not need it: all conditions in the proof of Lemma 2.1 are symmetric slabs, for which Šidák's theorem of 1967 is enough. The credit to Šidák is right.
- **Chatterjee–Peled–Peres–Romik 2010b**, Theorem 1.2: as quoted, with explicit functions $f_d$ for $d\ge3$.
- **The books that the writer could not open.** Ransford: Theorem 5.3.2 (capacity of a continuum $\ge$ diameter/4) and Theorem 3.3.4 (Frostman) are quoted with these numbers and statements in independent texts (for example S. Liesipohja's thesis on logarithmic capacity; for Theorem 3.3.4 also arXiv:2604.03036). Nadler: Theorem 5.4 is quoted as the boundary bumping theorem by Darji and Marcone, Fund. Math. 182 (2004). Koosis, Chapter VI (weighted polynomial approximation, Bernstein's problem) and Palis–de Melo, Chapter 2 (hyperbolic singularities, local stability): confirmed by the tables of contents. All these results are standard, and the paper uses them in their usual form.
- **Azaïs–Wschebor**, Theorem 6.3 (Rice formula for factorial moments of fields $\mathbb R^d\to\mathbb R^d$): number confirmed through [GS24].
- **Bibliographic data** of [Abr22], [CPPR10a], [CPPR10b], [GS24], [Kul97], [NSV07], [Sid67] and of the new entry [DSZ04] agree with library data.
- **Companion papers** [Iva1] (Lemmas 7.3 and 7.4, Theorem A, last section), [Iva2] (the two bounds in Section 1.3), [Iva3]: statements and titles agree.
- **Search.** Two web searches found no other work on the tails of $N_z$ or $M$, or on the area far from the zero in this uniform form. "As far as we know … new" is fair.

## 6. Numerical checks (evidence only)

In `code_audit2/`, each script with its output:
1. `model_checks.py`: the constants of Lemma 5.2.
2. `vertex_flow.py`: Lemma 5.3 for $|y|\le6\lambda_0$, $\lambda_0=0.01$, ten pairs $(\lambda,g)$, 31 curves each: no wrong exit; the time minus $\frac16\log\frac1{|y-\tilde y|}$ stays below 11.8.
3. `second_moment.py`: two-point intensity in Lemma 2.3.
4. `cross_check.py`, `cross_check2.py`: Section 4.7, Steps 5–7, main terms only, $\kappa=10^{-3},\dots,10^{-6}$, $h=1,2,3$: no critical point in the crosses, $\nabla U$ points inwards at the hyperbolas, $\sup(1+|z|)|W|\le2.5\kappa$.
5. `sec5_check.py`: the identity of Lemma 5.4 (60 digits) and the estimates (1)–(4) in the proof of Lemma 5.7(a).
6. `sec6_check.py`: the coefficients in Lemma 2.1, the inequalities of Section 6.3 for 200000 random $(R,T)$, and the constants of Lemma 6.2: no violation.

## 7. Form

The author line, the pdf author and the Acknowledgments are as required. No other names of project members, no internal terms. The text is neutral, self-contained and short enough for the material. I looked at all pages: both figures are correct and readable.

md5 of `code_audit2/fixes.diff`: `bf64e9185af44aa70e2c8614db3fc8ac`. The fixed `main.tex` has the md5 `1138ad93b5e08f931af1653673501992`.

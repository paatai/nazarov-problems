# Paper audit 2: `paper/beckner-cube/` (independent)

Audited version: `main.tex` (sha256 prefix `4bc30a508d2b382d`, last modified 2026-12-06 19:42 UTC, commit `953be4d`) and `main.pdf` (sha256 prefix `b4549b7bb494a092`, 12 pages). I did not read any other paper audit or `targets/beckner-cube/blind_reconstruction_2.md`. All scratch work is in `/tmp/bc_paper_audit2_9c48/`, and every computation was pinned to two cores (`taskset -c 0,1`, at most two worker processes). The only file written in the repository is this report.

## Summary

The paper answers the question in the first paragraph of Section 4 of Ivanisvili–Nazarov–Volberg (C. R. Math. 355 (2017), p. 1075): for every $1<p<2$ the Ivanisvili–Volberg function $M_p(x,y)=x^pF_{1/(p-1)}(y/x)$ satisfies the two-point inequality (1.6), hence $\mathbb E M_p(f,|\nabla f|)\le(\mathbb E f)^p$ on $\{-1,1\}^n$ for all $f\ge0$ (Theorem 1.1). The key tool is Theorem 1.3, a Barthe–Maurey-type criterion that allows $b\neq0$ by adding a correlated drift $(b/a)B_t$ to the second coordinate. Its Itô correction is nonpositive by $M_y\le0$. Further results: Corollary 1.2 (improved cube Beckner inequality, and $H_k'(R_k)^{p-1}(\mathbb E f^p-(\mathbb E f)^p)\le\mathbb E|\nabla f|^p$), Corollary 1.4 (the known case $p=3/2$ for real $f$), and Section 6 (the exact dual $U_k$ fails the main inequality for $p<3/2$; a sketch of failure for $2<p<9/4$).

**Mathematics: correct.** I re-derived every proof in Sections 2–6 by hand: Steps 1–5 of Theorem 1.3, Lemmas 3.1–3.4 and 4.1, Propositions 4.2, 4.3 and 6.2, Lemmas 5.1, 5.2 and 6.1, Corollaries 1.2 and 1.4, and Remarks 2.1, 5.3 and 6.4. I found no error.

**Independent numerics: no counterexample anywhere.** I wrote my own evaluator, sharing no code with `bc_lib.py`. It matches the defining integral (1.4) to $\le3\cdot10^{-34}$, including order 500 near the largest zero, and reproduces every entry of Table 1. Results:
- 6 720 two-point tests over 21 exponents $p\in[1.002,1.999]$, with $N\le5$, $b\ne0$, and $x-a$ equal to 0 or in $(0,10^{-14}]$.
- 6 735 cube functions with $n\le5$, plus adversarial searches.
- Further checks, all consistent with the paper: Corollary 1.2(b), Remark 5.3 over all subsets with $n\le4$, Corollary 1.4 with $x\pm a\in\mathbb R$, Proposition 6.2, Remark 6.4.

**Code, build, metadata, writing rule.**
- All 9 scripts in `code/` rerun with exit status 0; every output is byte-identical to the stored `.txt` file.
- The build is clean: 12 pages, no warnings.
- PDF metadata is correct: Author is exactly `Curated by Paata Ivanisvili`; Creator and Producer are empty.
- The writing rule is respected.

**Bibliography.** All citations, page numbers and the quotation are accurate, with one exception: an omitted 2023 reference that bears directly on Corollary 1.4 (Nayar–Rutkowski). Its abstract and title describe a "short direct proof" of exactly the inequality of Corollary 1.4. The paper lists only the computer-assisted and duality proofs, and its abstract claims "a short direct proof of the known case $p=3/2$". This is an attribution omission. It does not affect the main results for $p\ne3/2$.

## FINAL VERDICT: PASS WITH MINOR REVISIONS

## Required changes

**R1. Cite Nayar–Rutkowski (2023) as an earlier direct proof of Corollary 1.4, and reword the "direct proof" claims.**

The reference: P. Nayar and J. Rutkowski, *A short direct proof of the Ivanisvili–Volberg inequality*, Geometric Aspects of Functional Analysis (Israel Seminar 2020–2022), Lecture Notes in Math. 2327 (2023), 291–296, doi:10.1007/978-3-031-26300-2_10; Zbl 1548.42048. Its abstract states the inequality $\operatorname{Re}\mathbb E(f+i|\nabla f|)^{3/2}\le\operatorname{Re}(\mathbb E f)^{3/2}$ for all $f\colon\{-1,1\}^n\to\mathbb R$ and says "We provide a short and direct proof of this inequality." Its reference list is Beckner 1989, [IV20] and [INV18]. It cites [IV20] and [INV18], so it falls within the citing works that the novelty paragraph says were examined.

Exact edits:
1. Abstract: replace "and a short direct proof of the known case $p=3/2$ for real-valued $f$" with "and a new short proof of the known case $p=3/2$ for real-valued $f$".
2. Line 55: replace "A second proof, by a duality method, was given by Ivanisvili, Nazarov and Volberg~\cite{INV17,INV18}." with "A second proof, by a duality method, was given by Ivanisvili, Nazarov and Volberg~\cite{INV17,INV18}, and a short direct proof by Nayar and Rutkowski~\cite{NR23}."
3. Line 137: `\begin{corollary}[\cite{IV20,INV17}]` becomes `\begin{corollary}[\cite{IV20,INV17,NR23}]`.
4. Line 145: replace "it was proved in \cite{IV20} with computer assistance, and in \cite{INV17,INV18} by the duality method. Theorem~\ref{thm:criterion} gives a direct proof, without duality and without computer assistance:" with "it was proved in \cite{IV20} with computer assistance, in \cite{INV17,INV18} by the duality method, and by a short direct argument in \cite{NR23}. Theorem~\ref{thm:criterion} gives another proof, without duality and without computer assistance:".
5. Bibliography: add the entry below after `MRT49`. Per the writing rule, do not add the publisher's name.
   ```
   \bibitem[NR23]{NR23}
   P.~Nayar and J.~Rutkowski, \emph{A short direct proof of the Ivanisvili--Volberg inequality}, in: Geometric Aspects of Functional Analysis, Israel Seminar (GAFA) 2020--2022, Lecture Notes in Math. \textbf{2327} (2023), 291--296, doi:10.1007/978-3-031-26300-2\_10.
   ```
6. Novelty paragraph (line 152), "Theorem~\ref{thm:criterion} is new for $b\ne0$": I could not obtain the text of NR23; it is not open access, and only the abstract and references are public. Before resubmission the authors must check its method. If it contains no stochastic or criterion-type argument for the two-point inequality with $b\ne0$, the sentence can stay. Otherwise, replace it with "Theorem~\ref{thm:criterion} is new for $b\ne0$ as a general criterion (for $\re(x+iy)^{3/2}$ compare \cite{NR23})".

Transparency note: I found NR23 independently, through the citing-works lists of [IV20] and [INV18] in an open citation index (Section 4 below). At the very end of the audit, a file-name search for "Nayar" also printed a one-line entry of `STATUS.md` reporting that paper audit 1 raised the same point. I did not open that audit.

**R2. Line 264 misdescribes [IV17, Lemma 7].** That lemma, taken from [EM99, Theorem 3.1], states the number of real zeros of $H_k$ and that each zero increases with $k$; it does not describe interlacing. Replace "Part (c) is consistent with the interlacing of zeros described in \cite[Lemma~7]{IV17}, which is based on \cite{EM99};" with "Part (c) is consistent with the monotonicity in $k$ of the zeros of $H_k$ stated in \cite[Lemma~7]{IV17}, which is taken from \cite[Theorem~3.1]{EM99};".

## Optional suggestions

- **O1 (line 135 and Remark 2.1(a)).** Condition (ii) is necessary already for $N=1$. Taking $a=0$ in (2.1) makes $y\mapsto M(x,|y|)$ midpoint concave and even on $\mathbb R$, hence nonincreasing on $[0,\infty)$; compare [INV18, footnote 1, p. 8]. Suggested wording: "Condition (ii) is necessary for (2.1) (take $a=0$; cf. \cite[p.~8, footnote~1]{INV18})."
- **O2 (Section 6, first paragraph).** In INV17, (11) is the main inequality itself, while coercivity is (10) and the concavity/convexity assumptions are stated after (11). "[INV17, (10)–(12) and Theorem 2.3]" would point more precisely than "[INV17, (11) and Theorem 2.3]".
- **O3 (Table 1 caption).** I confirmed that the ratio $H_k'(R_k)^{p-1}/s_{p'}^{\,p}$ is strictly decreasing on a 100-point grid in $[1.01,1.999]$. It is 99.4 at $p=1.01$, 1.0241 at $p=1.97$, and 1.00008 at $p=1.9999$, so it tends to 1 as $p\to2$ but stays above 1. The caption could say "decreases (on a fine grid) and tends to $1$ as $p\to2$".
- **O4 (`code/bc_lib.py`, `H_pcfd`).** `exp(x*x/4)*pcfd(nu,x)` is computed at the working precision. The rounding of $x^2/4$ then costs about $2\log_{10}x$ digits, so $F_k(t)$ at small $t$ is only good to about $(k/t)^2\cdot10^{-\mathrm{dps}}$. For example, at 30 digits and $p=1.05$ the error is $10^{-19}$ at $t=10^{-6}$ and $10^{-15}$ at $t=10^{-8}$. This is harmless for the reported results. Rerunning `check_cube.py` with five plus $2\log_{10}|x|$ guard digits changes only the fourth digit of the reported maximum ($-2.307\cdot10^{-20}\to-2.309\cdot10^{-20}$). A two-line fix (`with mp.workdps(mp.mp.dps + 5 + 2*int(mp.log10(abs(x)))): ...`) would remove the issue.
- **O5.** Optionally mention that [IV17, (14)] and [INV17] already mark $p=3/2$ as the only known cube case. The introduction does this implicitly; one sentence in the novelty paragraph would make the literature status explicit.

## 1. Independent re-derivation (all correct)

- **Theorem 1.3.**
  - Step 1: $y'=\frac12(\|y+b\|+\|y-b\|)\ge\|y\|$ and $y'\pm b'=\|y\pm b\|$; monotonicity in $y$ follows from (ii).
  - Step 3: I recomputed $\partial_rY=\beta u/Y$, $\partial_r^2Y=\beta^2(s_0+t)/Y^3$ and $\partial_tY=1/(2Y)$. With $\xi=(1,\beta u/Y)$ this gives exactly (2.4): $\partial_tg+\frac12\partial_r^2g=\frac12\langle A_M\xi,\xi\rangle+\beta^2(s_0+t)M_y/(2Y^3)\le0$. Throughout, $(X,Y)\in J^\circ\times[\sqrt{s_0},\infty)$.
  - Step 4: $\mathbb P(\tau>j)\le\rho^j$, $\mathbb E\tau=a^2$; the domination uses $Y^2\le(y+|b|)^2+s_0+\tau$.
  - Step 5: $(\tau,B_\tau)\overset d=(\tau,-B_\tau)$, and Jensen's inequality applies to the convex translates $\varphi_\pm$.
  - Remark 2.1(a): the Taylor expansion gives $-\langle Av,v\rangle$. Remark 2.1(b): for $b=0$ this is [INV18, Lemma A.4], whose hypotheses are $V_{pp}+V_q/q\le0$ and convexity of $t\mapsto V(p,\sqrt t)$, as stated.
- **Section 3.**
  - Lemma 3.1: recurrences by Gaussian integration by parts; asymptotic coefficients $\nu(\nu-1)/2$ and $\nu(\nu-1)(\nu-2)(\nu-3)/8$; the Gamma integral; Wronskian uniqueness.
  - Lemma 3.2: $w'=-(k-1)xe^{-x^2/2}H_k$, $\phi'=-\nu e^{-x^2/2}H_\nu$, $H_{k+1}(R_k)=-H_k'(R_k)$.
  - Lemmas 3.3 and 3.4: $t'=-kT_k/H_k^2$ and $(\log\psi)'=(k-1)T_{k-1}/(H_kH_{k-1})$.
  - Lemma 3.3 (Turán) is correctly attributed to [IV17, Lemma 8] (arXiv Lemma 2) after [MRT49], and the second identity is [IV17, (29)]. All checked against the published APDE text.
- **Section 4.**
  - $F_k'=-pH_k^{-1/k}$ and $F_k\sim-\kappa_pt^p$.
  - $\det D\Psi=C^2k^2s^{2k-2}(H_{k-1}^2+(k-1)T_{k-1})$, and the Legendre relations follow by Euler homogeneity.
  - $A_{M_p}$ is rank one with $M_y/y=1/U_{PP}$.
  - (iii) reduces to $\psi\uparrow$.
- **Section 5.**
  - Tensorization (Lemma 5.1) as in [INV17, Theorem 1.4].
  - Lemma 5.2(a): $\phi_a'=pH_k^{-1/k}(\psi^{-1}-1)>0$.
  - Lemma 5.2(b): $\phi_b'=pH_k^{-1/k}\big((H_k'(z)/H_k'(R_k))^{1/k}-1\big)>0$, since $(H_k')'=k(k-1)H_{k-2}>0$ on $[R_k,\infty)$. This is exactly the pointwise inequality $M_p(x,y)\ge x^p-\kappa_py^p$ used for Corollary 1.2(b), with equality at $x=0$.
  - Corollary 1.2(b) then has the constant $\kappa_p^{-1}=H_k'(R_k)^{p-1}$.
  - Remark 5.3: $|\nabla\mathbf 1_A|^2=w_A/4$ gives $\sum w_A^{p/2}\ge2^pH_k'(R_k)^{p-1}(\mu-\mu^p)2^n$. At $p=3/2$, $\mu=\frac12$: $2^{3/2}\sqrt2(\frac12-2^{-3/2})=2-\sqrt2$, matching [IV17, Section 1.2].
  - Corollary 1.4: $M_x=\frac32u$, $M_y=-\frac32v$, $M_{xx}=-M_{yy}=3u/(4r)$, $M_{xy}=3v/(4r)$, $A=-\frac3{4ur}(v,-u)^{\mathsf T}(v,-u)$, and $\frac d{d\tau}M(x,\sqrt\tau)=-\frac38(2/(\sqrt{x^2+\tau}+x))^{1/2}$ is increasing. The hypotheses hold with $J=\mathbb R$; the statement equals [INV17, Theorem 1.2].
- **Section 6.**
  - Lemma 6.1 coefficients: $\frac18-\frac14+\frac1{24}=-\frac1{12}$, hence $+\frac{a^4}6\partial_P^4V$.
  - Proposition 6.2: $\partial_P^4U_k=-Ck(k-1)(k-2)s^{k-3}H_{k-3}(P/s)<0$ for $k>2$ by Lemma 3.2(c). Remark 6.3 makes no claim.
  - Remark 6.4: I confirmed by hand the expansion coefficients $-7(k^2-1)/8$, $p(p-1)^2(2-p)/8$ and $p(p-1)(p-2)(9-4p)/12$, and the concavity for $0<k<1$ (where $T_{k-1}>0$ on $\mathbb R$). Labelled as a sketch; fine.
- **Verification record.** This is consistent with `targets/beckner-cube/AUDIT.md`, which records the proof as valid with no validity fixes.

## 2. Independent high-precision numerics (`/tmp/bc_paper_audit2_9c48/`)

**Evaluator** (`indep_lib.py`, written from (1.4)–(1.6)):
- $H_\nu=e^{x^2/4}D_\nu$ with guard digits.
- My own largest-zero finder: a downward march followed by bisection.
- $z(t)$ by the Illinois method in $\log(z-R_k)$.
- $M_p(0,y)=-\kappa_py^p$.

**Validation:**
- Against direct quadrature of (1.4): $\le1.8\cdot10^{-34}$ at 60 random $(\nu,x)$, and $\le3\cdot10^{-39}$ for $\nu=100,200,500$ near $R_\nu$.
- Recurrences: $2\cdot10^{-41}$. Gamma integral: $2\cdot10^{-41}$.
- Closed forms $R_2,\dots,R_5$, $\kappa_{3/2}$, $\kappa_{4/3}$: exact to working precision.
- $F_2=\operatorname{Re}(1+it)^{3/2}$: $2\cdot10^{-33}$ on $[10^{-4},10^8]$.
- $F_k$ agrees with its fourth-order Taylor series to $10^{-30}$ down to $t=10^{-20}$.

**Two-point inequality (1.6)** (40 digits): 21 exponents $p\in\{1.002, 1.005, 1.01, 1.03, 1.07, 1.15, 1.25, 1.35, 1.45, 1.49, 1.5, 1.51, 1.55, 1.65, 1.75, 1.85, 1.93, 1.97, 1.99, 1.995, 1.999\}$, 320 tests each.
- Test design: random $x$ (often 1); $x-a\in(0,10^{-14}]$ or $x-a=0$; tiny $a$; $N\in\{1,2,3,5\}$; $|y|,|b|$ from $10^{-4}$ to $10^{3}$; $y=0$ with $b\ne0$; $b\perp y$ and $b\parallel y$.
- Result: **6 720 tests, 0 violations.** The smallest relative deficit is $4\cdot10^{-15}$ (positive).
- Null direction of $A_{M_p}$ at $(1,y_0)$, $y_0\in[10^{-3},10^2]$: one eigenvalue is $\le10^{-35}$ (rank one, as in Proposition 4.3), and $D(\varepsilon v)/\varepsilon^4>0$ is stable to 4–6 digits for $\varepsilon=10^{-2},3\cdot10^{-3},10^{-3}$. For example, at $p=1.002$, $y_0=10^{-3}$ the ratio is $1.664\cdot10^{-3}$; at $p=1.999$, $y_0=100$ it is $3.3\cdot10^{-8}$.
- Nelder–Mead minimization of the relative deficit: all minima are $\ge0$; the tiny ones are at $a\to0$.

**Cubes** (50 digits; a violation means excess $>10^{-40}$): 11 exponents from 1.005 to 1.995, $n=1,\dots,5$.
- Families: uniform and lognormal values, functions with zeros, Boolean functions, Hamming balls, subcubes, products $\prod(1+c_jx_j)$ including $c_j=\pm1$, $|$linear$|$, near-linear and near-constant functions.
- Result: **6 735 functions, 0 violations**; every maximal excess is negative.
- Adversarial maximization: $n=1$ reaches only the $10^{-50}$ noise floor (constants give equality); $n=2,3$ give negative maxima.
- Corollary 1.2(a): both ratios $\le1$.
- Corollary 1.2(b): $\max H_k'(R_k)^{p-1}(\mathbb E f^p-(\mathbb E f)^p)/\mathbb E|\nabla f|^p<1$ in all cases. For $p\ge1.4$ the maximum is attained by the one-coordinate indicator, with value $H_k'(R_k)^{p-1}(2^{p-1}-1)$; for example $2-\sqrt2$ at $p=3/2$.
- Remark 5.3, all subsets with $n\le4$: the minimum of $\sum w_A^{p/2}/(2^pH'^{p-1}(\mu-\mu^p)2^n)$ is 2.999, 1.707 and 1.108 at $p=1.1,1.5,1.9$. At $p=3/2$, $\mu=\frac12$, the minimum of $\sum w_A^{3/4}/2^n$ is $1\ge2-\sqrt2$.

**Table 1:** every entry reproduced to all printed digits, including $s_{p'}^{\,p}$ computed from ${}_1F_1$. Ratio behavior: see O3.

**Proposition 6.2 / Lemma 6.1** ($p=1.1,1.3,1.45,1.5,1.55,1.7,1.9$; three points of $\Omega$ each):
- The closed form for $\partial_P^4U_k$ equals finite differences to 10 digits.
- $D(a)/a^4\to\frac16\partial_P^4U_k$ (seven digits at $a=10^{-3}$).
- The sign is negative for $p<3/2$, zero for $p=3/2$ (within $10^{-28}$), and positive for $p>3/2$.
- The heat-equation residual is 0.

**Remark 6.4:** $G(a)/a^4$ at $a=0.01$ is 0.0071736, 0.011547, 0.0087953, 0.0022171 and $-0.014954$ for $p=2.05,2.1,2.2,2.24,2.3$, against the coefficients 0.007175, 0.01155, 0.0088, 0.002222, $-0.01495$. $\tau\mapsto M_p(1,\sqrt\tau)$ is concave for $p>2$.

**Corollary 1.4:** 3 000 two-point tests for $\operatorname{Re}(x+iy)^{3/2}$ with $x,a\in\mathbb R$ ($x\pm a<0$ allowed) and $N\le3$, plus 600 real-valued cube functions with $n\le4$: no violation.

## 3. Citations, quotation, bibliography

**Quotation.** The quotation (Section 4 "Questions", first paragraph, p. 1075; "[6]"=IV17) is verbatim against `data/pdf/P117.txt`.

**INV17.** These cited items match the source:
- Thm 1.1: $s_{p'}$ is the smallest zero of ${}_1F_1(-\frac q2;\frac12;\frac{x^2}2)$; the left-hand side is the same for $f\ge0$, so Table 1 compares like with like.
- Thm 1.2 = Corollary 1.4.
- (8) two-point; Thm 1.4 tensorization.
- (11) main inequality; (12); Thm 2.3.
- (16) cubic dual: $U_2=-\frac4{27}(P^3-3Ps^2)$, and its main-inequality deficit is identically 0.

**INV18** (= arXiv:1706.01930, Discrete Anal. 2018:1, DOI 10.19086/da.3113). These items match:
- Cor 2.3 (the reduction to $N=1$); (33); (34)–(35) parametric form.
- Lemma A.4 (Barthe–Maurey).
- Section 2.1 (history: Davis, Barthe–Maurey).

**IV17** (published APDE 10 (2017) 929–942, checked against the journal PDF). These items match: (2), (6), (14), (17), Proposition 2, Corollary 3, Lemma 7, Lemma 8, (29), Section 1.2 (the $2-\sqrt2$ isoperimetric remark). The exception is R2: Lemma 7 states zero counts and monotonicity in $k$, not interlacing.

**IV20.** The quoted sentence about the Brownian approach "only for a particular case $b=0$" is verbatim from arXiv:1608.04021, and "computer assisted" is correct.

**Har26** (arXiv:2604.12462): "an improvement of Beckner's inequality under the Gaussian measure when $4/3\le p<2$" by a stochastic method, as described.

**Bibliographic data** were verified against DOI metadata for:
- BM00: AIHP 36(4) 419–434.
- Bec89: PAMS 105(2) 397–400.
- Dav76: Duke 43(4) 697–704.
- EM99: PRSE A 129(1) 57–75.
- INV17: 355(10) 1072–1076, doi 10.1016/j.crma.2017.09.013.
- IV17: 10(4) 929–942.
- IV20: RMI 36(1) 79–97, doi 10.4171/rmi/1122.
- MRT49: Proc. Indian Acad. Sci. A 29, 391–393.

All 10 entries are cited in the text.

**Attribution.** These are handled correctly:
- the cube Beckner inequality (no novelty claim);
- the Turán inequality, attributed to [IV17, Lemma 8] after [MRT49];
- the $b=0$ case, attributed to Davis, Barthe–Maurey and [INV18, Lemma A.4].

The only problem is the missing NR23 (R1).

## 4. Novelty (literature search)

Sources searched:
- arXiv full-text API queries on Hamming cube + Beckner / two-point / martingales / Poincaré, "improved Beckner", Beckner + Hermite / discrete cube / hypercube / Boolean / Bellman;
- the citing-works lists of INV17, INV18, IV17 and IV20 in two open citation indexes;
- zbMATH Open;
- a general web search.

No work states Theorem 1.1, Corollary 1.2(b) for $p\ne3/2$, or a Barthe–Maurey criterion with $b\ne0$. The 2026 items found concern different inequalities:
- Hariya: Gauss space, already cited;
- Duggal–Malliaris–Melbourne–Roberto: local inequalities in diffusion semigroups;
- Domelevo–Ivanisvili–Petermichl–Volberg: Riesz transforms on the cube via a two-point inequality, no exit-time argument;
- Huang–Ivanisvili: Weissler's conjecture, flow argument;
- Lei–Li–Wu et al.: Latała–Oleszkiewicz-type monotonicity.

The one relevant omission is NR23, which covers only the case $p=3/2$; see R1. The novelty claims for $p\ne3/2$ stand.

## 5. Code

I copied `code/` to `/tmp` and ran each script as `python3 -B name.py > name.txt` under `taskset -c 0,1`. All 9 scripts (`check_hermite`, `check_conditions`, `check_two_point`, `check_cube`, `check_three_halves`, `check_duality`, `check_p_gt_2`, `ito_drift`, `compare_constants`) exit with status 0 and empty stderr, and every output is **byte-identical** to the stored `.txt` file. Runtimes are 0–43 s on two cores. The Section 7 descriptions match the outputs: 11 275 two-point evaluations; maximum cube excess $-2.307\cdot10^{-20}$ over 2 200 functions; seven-digit agreement in `check_duality`; $G/a^4=0.01155$ at $p=2.1$; Table 1. See O4 for the precision remark.

## 6. Build, metadata, writing rule

- **Build.** Three `pdflatex` passes in `/tmp`, each with exit status 0. `main.log` contains no warnings or errors of any kind: no undefined references, no overfull or underfull boxes, no font warnings.
- **Pages.** 12, matching `STATUS.md`.
- **Committed PDF.** Its text (`pdftotext`) is identical to my fresh build.
- **Metadata** (fresh and committed): Author `Curated by Paata Ivanisvili` exactly; Creator and Producer empty; no custom metadata (`\pdfsuppressptexinfo=-1`); Title set.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no affiliation, address, e-mail or thanks. The running heads carry the same string.
- **Writing rule.** I scanned `main.tex`, `STATUS.md`, `code/*.py`, `code/*.txt` and the PDF text for company and AI-lab names. The only occurrences of the two tool names are in the single acknowledgment line, and no other company names appear (the keyword "Bellman" was a false positive for the substring "llm"). When adding NR23 (R1), omit the publisher's name from the entry.

## Re-review

**Re-reviewed version.**
- Files: `main.tex` (sha256 prefix `7b557bab46ef26f9`, 617 lines, commit `16b775c`) and `main.pdf` (sha256 prefix `bfb65a0d31781e66`, 13 pages), together with `REVISIONS.md`.
- Method: I compared the revision with the audited version using `git diff 953be4d` (read-only).
- Independence: I still did not read `AUDIT_paper_1.md` or any other audit. I read only the writer's `REVISIONS.md`.
- Scratch work: `/tmp/bc_paper_audit2_9c48/rereview/`, pinned to two cores.

### FINAL VERDICT (re-review): PASS

Both of my required changes have been made, and the new wording is accurate. I found no new error in any changed passage. The build is clean, the metadata are correct, and all scripts reproduce their stored outputs byte for byte. The suggestions below are optional.

### My required changes

**R1 (Nayar–Rutkowski): done, and the wording is accurate.**
- *Edits.* All of the requested edits are in place:
  - the abstract now reads "a short proof, via the criterion, of the known case $p=3/2$";
  - §1.1 adds "and a short direct proof by Nayar and Rutkowski [NR23]";
  - §1.3 now says "another proof";
  - the header of Corollary 1.4 is [IV20, INV17, NR23];
  - the paragraph after Corollary 1.4 lists [NR23] and describes it correctly.
- *Bibliography entry.* It agrees with the DOI registry (title, authors, Lecture Notes in Math. 2327, 2023, pp. 291–296) and with the editors printed on p. 291 ("R. Eldan et al. (eds.)"). The publisher's name is omitted.
- *What [NR23] contains.* I downloaded the publisher's free two-page preview (pp. 291–292) myself; it is byte-identical to the writer's copy. It contains:
  - "Lemma 1 (Main Inequality) For any real numbers $x, y, a, b$, we have $2M(x,y)\ge M(x+a,\sqrt{a^2+(y+b)^2})+M(x-a,\sqrt{a^2+(y-b)^2})$", with $M=\operatorname{Re}(x+iy)^{3/2}$;
  - "The proof of (2) given in [2] relies on the following four point inequality", where [2] is [IV20];
  - "Here we give a short and direct proof of Lemma 1";
  - Lemma 2: (3) together with monotonicity in $t$ implies (2), that is, tensorization.

  So [NR23, Lemma 1] is exactly the case $N=1$ of (1.11) for this $M$, with arbitrary $b$. The paper's description ("its case $N=1$, for all real $x,a,y,b$, is [NR23, Lemma 1], where it is proved directly for this particular function") is accurate.
- *Judgement on "Theorem 1.3 is new as a general criterion for $b\ne0$".* The wording is accurate and suitably hedged:
  - [NR23] is a six-page note about one function.
  - Its readable pages and its three references (Beckner, [IV20], [INV18]) show no general criterion and no stochastic argument.
  - The proof pages (292–296) are inaccessible to me as well, so "as far as we can tell" is the right hedge.
- *Consistency with the rest of the paper.* The related passages now agree with this claim:
  - §1.3, "the new point is the case $b\ne0$", is relative to Barthe–Maurey;
  - §1.4, "this was the obstacle for $p\ne3/2$", and the [IV20] quotation concern the Brownian-motion route;
  - Remark 2.1(b), "new ingredients", is relative to Davis and Barthe–Maurey.

  Nothing in the paper now suggests that the two-point inequality with $b\ne0$ for $\operatorname{Re}(x+iy)^{3/2}$ was open.

**R2 ([IV17, Lemma 7]): done, and the wording is accurate.**
- The new sentence matches the published text of [IV17, Lemma 7]: positivity for $k\le0$, $n+1$ real zeros for $n<k\le n+1$, "Each zero is increasing function of $k$", and a proof that is [EM99, Theorem 3.1].
- Its paraphrase of Lemma 3.2(c), "$H_{k-1}$, $H_{k-2}$ and, for $k>2$, $H_{k-3}$ have no zeros in $[R_k,\infty)$", is correct; (c) states positivity there.

### Other changed passages: all correct

1. **Comparison paragraph after Corollary 1.2 (new).**
   - [INV17, Theorem 1.1] is restated correctly (for $1<p\le2$ and real $f$, with $s_q$ as defined there; checked in `data/pdf/P117.txt`).
   - "Same form for $f\ge0$" and "$H_k'(R_k)^{p-1}>s_{p'}^p$, at least numerically" are both correct.
   - The half-cube example is correct. For $p=3/2$, applying [INV17] to $2\mathbf 1_A-1$ gives $\mathbb E|\nabla\mathbf 1_A|^{3/2}\ge2^{-3/2}\cdot0.7731990662=0.27337$, while (1.9) applied to $\mathbf 1_A$ gives $\sqrt2(\frac12-2^{-3/2})=0.20711$.
2. **Remark 5.3(a).**
   - The identity $|\nabla(2\mathbf 1_A-1)|^2=w_A$ and the bound $s_{p'}^p(1-|1-2\mu|^p)2^n$ are correct.
   - "Better at $\mu=\frac12$ for $p\in\{1.01,\dots,1.99\}$": my own evaluator gives a maximum of (Remark 5.3 bound)/([INV17] bound) of $0.99939<1$ over this grid, attained at the added point $p=1.999$.
   - The values $0.7731990662$ and $0.5857864376$ at $p=3/2$ are correct.
   - $\mu_*=0.2502624$ (the paper gives $\approx0.2503$, and §7 gives $0.25026$).
   - "Exactly when $\mu<\mu_*$" is correct. Let $D$ be the Remark 5.3 bound minus the [INV17] bound. Then $D(0)=0$ and $D'(0)>0$. $D$ is concave on $(0,1/(2+s_3^3))=(0,0.38494)$ and convex after that, and $D(0.38494)=-0.1034<0$. Hence $D$ has exactly one zero in $(0,\frac12]$; a 20 000-point grid shows one sign change.
   - The crossover points and slope ratios for all tabulated $p$ agree with Part 3 of `compare_constants.txt` to every printed digit.
3. **Remark 5.3(b).**
   - *Theorem statements.* I checked them in the arXiv versions:
     - [BIM, Theorem 1.1] is stated for $\beta_0=\log_2(3/2)$ and all $A$, with $\mu^*$. It adds "in particular" the bound for $\mu\le\frac12$ and all $\beta\ge\log_2(3/2)$, with equality for subcubes.
     - [DIR, Theorem 1.1] covers $\beta\ge0.50057$ and $|A|\le\frac12$, with equality for subcubes.
     - [DIRX, Theorem 1.1] covers $\beta=\frac12$ and $|A|\le\frac12$, with equality for subcubes.
     - The definition of $h_A$ agrees with the paper's.
   - *Identity and consequence.* $\sum_xw_A^\beta=2^n(\mathbb E h_A^\beta+\mathbb E h_{A^c}^\beta)$ is correct. The consequence at $\mu=\frac12$ (that $\sum_xw_A^{p/2}\ge2^n$, with equality for half-cubes) is also correct, including the step $h_A^{p/2}\ge h_A^{1/2}$ for integer-valued $h_A$.
   - *Bibliographic data.* All three entries are correct:
     - [BIM27], Trans. Amer. Math. Soc. 380 (2027), no. 1, 533–552, is confirmed by zbMATH Open; the DOI registry lists only online publication on 2026-08-20.
     - [DIR26], Adv. Math. 503 (2026), 111264, with its DOI, is confirmed by the DOI registry and the arXiv record.
     - [DIRX26] is arXiv:2602.20462 (February 2026), with no journal reference.
   - *"It is weaker than known results."* This is true, but it needs more than the remark quotes. I combined the quoted bounds with the published bounds for sets of measure $>\frac12$:
     - [BIM, (1.9)];
     - [DIR, §1.3, (1.5)] for $\beta\in[0.50057,1]$;
     - [DIRX, (2.5)–(2.6)] at $\beta=\frac12$;
     - Talagrand's bound.

     Together they exceed the Remark 5.3 bound for every $\mu\in(0,\frac12]$, down to $10^{-4000}$, at all 19 tested values $p\in[1.0005,1.999]$. The minimum ratio is $1.001$ (at $p=1.999$, $\mu=\frac12$); at $p=1.0005$ it is $1.06$ (at $\mu\approx10^{-1091}$). Without these complement bounds the claim fails to follow: for $p$ near 1 and tiny $\mu$, the quoted bound for $A$ alone (plus Talagrand for $A^c$) is smaller than the Remark 5.3 bound. See S1.
4. **Remark 2.1(a): (ii) is necessary already for $N=1$.** The argument is correct: $y\mapsto M(x,|y|)$ is continuous, even and midpoint concave, hence concave and nonincreasing on $[0,\infty)$. The pointer to [INV18, p. 8, footnote 1] is right, and the sentence in §1.3 is consistent with it.
5. **Remark 6.4.** The added justification is correct. [IV17, Lemma 7] gives positivity on $\mathbb R$ for $k\le0$. [IV17, Lemma 8] gives Turán's inequality for $x\ge L_k$, with $L_k=-\infty$ for $k\le0$. Both match the published text.
6. **Novelty paragraph.**
   - "On the cube, $p=3/2$ was the only exponent …" is supported by the quotation.
   - "In Corollary 1.2(b) the new point is the constant" is accurate.
7. **Table 1 caption.**
   - I recomputed the grid $1.01,\dots,1.99,1.995,1.999$ independently. The ratio is $>1$ and strictly decreasing, from $99.407$ to $1.00078$.
   - "Both constants tend to 1" is correct, since $H_1'(R_1)=1$ and $s_2=1$.
8. **Smaller edits.** All of these are correct:
   - the rename $Y\to Q$ in Step 3, (2.3) and Remark 2.1(b), with no stray $Y$ left in §2;
   - the ellipsis in the [IV20] quotation;
   - `\texorpdfstring` in two section titles;
   - the parenthetical in Remark 2.1(c);
   - "[INV17, (10)–(12) and Theorem 2.3]" in §6;
   - "guard digits" and the new item 9 in §7.

### Build, code, writing rule

- **Build.**
  - Two `pdflatex` runs in a fresh directory both exit with status 0.
  - The second-run log has no warnings, no undefined references, no overfull or underfull boxes, and no rerun request.
  - The two `.aux` files differ only in the position of one `\citation{INV17}` line (no label data), and a third run reproduces the second `.aux` exactly.
  - The document has 13 pages, and its text (`pdftotext`) is identical to the committed `main.pdf`.
- **Metadata.** Author is exactly `Curated by Paata Ivanisvili`; Creator and Producer are empty; there are no XMP or PTEX keys.
- **Writing rule.**
  - The two tool names occur only in the acknowledgment line.
  - The new entries name journals only, with no publisher.
  - There is no affiliation or e-mail address.
  - `REVISIONS.md` is also clean.
- **Code.**
  - Changed files: `bc_lib.py` (the guard digits of my O4) and `compare_constants.py` (Parts 2–3).
  - Because `bc_lib.py` is used everywhere, I reran all nine scripts. All exit with status 0, print nothing to stderr, and produce output byte-identical to the committed `.txt` files.
  - The statements in §7 still hold. For example, the eigenvalue ratio is at most $1.2\cdot10^{-18}<10^{-17}$, the $F_2$ check gives $1.6\cdot10^{-35}<10^{-34}$, and the cube excess is $-2.309\cdot10^{-20}$.

### Optional suggestions (none required)

- **S1. Remark 5.3, first paragraph.** "It is weaker than known results, in two ways" is true, but the remark shows it only at $\mu=\frac12$. For $\mu<\frac12$ the complement has measure $>\frac12$, which is outside the quoted Theorems 1.1. Possible wording:
  - replace the phrase with "it is weaker than known results; we illustrate this in two ways";
  - append to (b): "For $\mu<\frac12$ one also needs lower bounds for sets of measure larger than $\frac12$, such as \cite[Theorem~1.1, (1.9)]{BIM} and \cite[Section~1.3]{DIR}."
- **S2. Novelty sentence.** It is accurate as written. Optionally write "new as a general criterion for $b\ne0$ stated in terms of $M$ itself". This avoids a reading that no sufficient condition for $b\ne0$ existed, since [INV17, Theorem 2.3] gives one via a dual function $U$, as §6 explains.
- **S3. `REVISIONS.md` only (the paper is unaffected).** It calls the outputs of `check_hermite` and `check_conditions` "Unchanged". Relative to `953be4d`, both changed at noise level:
  - the Kummer formula vs $e^{x^2/4}D_\nu$: $2.29\cdot10^{-41}\to0.0$;
  - the $F_2$ check: $9.99\cdot10^{-35}\to1.57\cdot10^{-35}$;
  - the Hessian column at $p=1.02$: $1.97\cdot10^{-12}\to7.09\cdot10^{-18}$.
- **S4. Cosmetic.**
  - In Part 3 of `compare_constants.txt`, the column headed "sign changes of ours-inv" holds the crossover points $\mu_*$, not a count.
  - The `\clearpage` before §3 leaves about 13 blank lines at the bottom of p. 5.

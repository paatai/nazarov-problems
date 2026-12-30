Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (four minor issues, no fatal and no major one; issue 4 was found during the merge, see there). Read: `main.tex`, md5 7f04450f9572b70cfc7dd9add2f27a54 (commit 089e8096a), 867 lines, completely. Auditor 1; finished 30 December 2026, 07:02 PT. The report of auditor 2 was not opened before this time.

# Audit 1 of the paper reflectionless-codimension-one-growth (N051, N052, N047)

## Table of the statements

| Statement | Result | What I did |
|---|---|---|
| (1.2), formal identity after it | VALID | sign recomputed: it is -int f (K*mu) dmu |
| Lemma 2.1 (limits) | VALID | energy identity recomputed; strong convergence follows |
| Lemma 2.2 (localized equation) | VALID | (2.3) also by an own program for a smooth density in the plane: both sides 0.220124; sign, factor 1/2, limit delta->0 (also for r<delta) recomputed; boundary of B plays no role because supp X is compact in B |
| (2.5), Lemma 2.3 | VALID | I_N, c_N, the limit of the brackets and the splitting over B x B recomputed; quoted: boundedness of the field [JN18, Cor. 7.2] |
| Proof of Theorem 1 and Corollary 2 from Theorem 3 | VALID | density 2m H^{d-1}/omega_d; restriction to an (n+1)-plane |
| Lemma 2.4 (one variable) | VALID | |
| Case d=2 | VALID | Cauchy-Riemann equations for (F_1-iF_2)^2 recomputed |
| Lemma 2.5 (representation) | VALID | mean of V over B(0,R) is O(log R) |
| Lemma 2.6 (no dust) | VALID | induction, radii 3t_i=r/2 for i=0, order Lambda then delta_0, k-2d=-d-1, covering number 6^{di} against 6^{-2di} |
| Corollary 2.7 (i)-(iii) | VALID | inclusions B(z,2 Lambda rho) in B(x,3 Lambda rho), B(z,6 rho) in B(x,7 rho) |
| (2.13)-(2.17) (components) | VALID | all entries of T-T_{b,e}, both first-order equations (2.15), then (2.16), and (2.17) for b=1 recomputed |
| Proposition 3.1 | VALID | Step 1 strong maximum principle on B^+; Step 2: means of K over spheres, sign of K(z-y), integrability of the negative part, blow-up in a hyperplane, jump condition T^- omega=T^+ omega gives e'=0, a=-2 e.omega; Step 3; Step 4: test with xi(h) phi(y), |g''|<=C g, uniqueness |
| (4.1)-(4.4), continuity of kappa | VALID | factor (t/t')^{d+1}; trace (1-d/2)b^2 needs d>=3 |
| Lemma 4.1 | VALID | compactness; Corollary 2.7(iii) used twice; no density needed |
| Lemma 4.2, identity (4.5), (4.6) | VALID | own program (u=\|V\|, V of degree 3); by hand: trace over e^perp is k g-(k-1)|F_perp|^2, minus k g; so exactly -(k-1)|F_perp|^2 |
| Lemma 5.1 | VALID | (5.1) and the formula for bw recomputed; 2(1+1/2)a^2=3a^2; iteration with 3 eps_1<=2^{-d-2} |
| Proposition 5.2 | VALID | Step 1 (dyadic comparison up and down); Step 2 (Lemma 4.1 at (0,2R+2), 3/4(2R+2)>=R+1); Step 3: covering 5 tau/16<tau/2, number tau^{-(d-1)}, sum tau^{1-alpha}; Step 4 with tau/2; Step 5: P_i/kappa_i->0, Delta g=0, Delta m independent of h; Step 6: |f_i|<=1+o(kappa_i), b_i'>=1/2 |
| Proposition 6.1 | VALID | (6.1), (6.2) recomputed; Step 2 with balls of radius lambda/4 around y+lambda e (h>=3 lambda/4>3 tau/2) and tau/2; q<=1-F_e^2<=2g for F_e>=0; Step 3: pi''=measure, so no mass on {h=0}; int g_i psi(./lambda)=lambda^d M(lambda R_i)<=lambda^{d-p}M_i |
| Lemma 7.1 | VALID | S_i>i with d_z>1/16; exponent d+1+alpha=beta; (7.3): 2 l(z_i)+4 eps R^2 t_i^2; quotient of the rho's: sqrt(2)<=2 and (4R^2 eps t_i)^{1/2} eta<=2R gamma t_i^{1/2}; N_1, A(R) independent of delta |
| Proposition 7.2 | VALID | s(z)<=(q/eta)^{1/(d+1)}; sum of the steps 2.42 (eps_0/eps)^{1/2}<=4(...); D lies in |z|<7/16; (7.5); (7.6); hypothesis (a) for R>=2 and (b) with 4/3+2<=4; kappa^1 at (z_*,s_*) is >=eta; Step 2 |
| Lemma 8.1 | VALID | Step 1 (Hoelder 1/2); Step 2: 1/75+1/20<=1/10, Lipschitz 1/9, |z|<=0.252 t_1, |x-z|<=1.002 sigma, 0.3+1.2/8=0.45; Step 4: (8.4) with 4/3<=2; angles 11.5+2.9 degrees against 6.4 degrees; Step 5 |
| Section 8.2, Step 1 and (8.5) | VALID | dist(x_j',G)=1; Corollary 2.7(i) gives mu_v != 0; Proposition 3.1; Corollary 2.7(iii) gives b=0 |
| Section 8.2, Step 2, Case A | VALID | kappa(z_j,t)<=C_5(t/R)^{1/2}, R->infinity |
| Section 8.2, Case B (i)-(iii) | VALID | b_j(tau_j)->1 because kappa^1_{v_j}(0,tau_j)=kappa^1_u(z_j,r_j); 0 in G_v; |grad V|^2 subharmonic with maximum 1 at 0; contradiction with (8.6) |
| **Theorem 1, Corollary 2, Theorem 3** | **VALID** | complete proof; the only quoted fact is the boundedness of the field in Lemma 2.3 |
| Remark 9.1 | VALID | jump, density 3 rho^{1/2}, (u_1-iu_2)^2=(9/4)(x_1+ix_2), mass c r^{d-1/2} recomputed |
| Remark 9.2 | VALID | |
| Remark 9.3 (first two sentences) | VALID | Delta |v|^{1-n}=(1-n)(d-1-n)|v|^{-n-1}, zero only for n=d-1 (n>=2) |
| Lemma 9.4, (9.1) | VALID | own program for u=\|x_1x_2\| in R^3 with u(z)!=0 (measure on two crossing planes): agreement to 2e-5 relative; both boundary identities, cancellation of the F_e^2 terms and Y=F_perp.nu-psi/rho recomputed |
| Text after Lemma 9.4 | VALID | own computation: W_z'(rho)=2rho^{-d}int Y^2+2rho^{-d-1}M(rho), so W_z is nondecreasing if u(z)=min_G u; then the blow-ups are homogeneous, W_z(0+)=0 and W_z>=0 |

## Quoted results (sources opened on 30 December 2026 unless marked)

| Source | Use in the paper | Result |
|---|---|---|
| Tolsa, arXiv:2607.16457, Question 4.10 and the paragraph before it | quotation in 1.1, the two inline quotations, definition of reflectionless, "known only for n=1" | verbatim; number confirmed by counting in the source |
| Jaye-Nazarov I, arXiv:1409.8556, Cor. 6.5, 6.6, 7.2, 8.5 | 1.3, Lemma 2.3 | correct; 7.2 needs only mu(B(x,r))<=Lambda r^s and reflectionless; 8.5 is for uniformly diffuse sequences with uniform growth |
| Jaye-Nazarov II, arXiv:1507.08329, Sec. 2.3, Question 1.2(b), Prop. 3.1 | 1.1, 1.3 | correct |
| Jaye-Nazarov 2014, arXiv:1307.1156, Prop. 8.5, Lemma 9.2 | 1.3, case d=2 | correct (Prop. 8.5 is for AD-regular measures in the plane, as said) |
| Tolsa, arXiv:2512.14534, Cor. 1.4 and the remark before it | 1.3 | correct |
| Chen-Liu-Liu, arXiv:2609.32179, Thm. 1.2, 1.3 | 1.3 | Thm. 1.2 also assumes 0<c_0<=a<=C_0 for the density a on the graph; see issue 1 |
| Rodiac, arXiv:1504.07457, Thm. 1.1 | 1.3 | correct |
| Melnikov-Poltoratski-Volberg, arXiv:0704.0621, Thm. 2.2 | case d=2 | as quoted in Jaye-Nazarov 2014 |
| Companion papers Flat (Thm. 1, 3, 4, Sec. 5, 8.2, "What stays open") and Below (Thm. 3, Lemma 2.1, Sec. 3) | 1.2, 1.3, 2.3, 2.4, 3, 9 | contents correct; two numbers of theorems of Flat are wrong in the paper: issue 4 |
| Huovinen's kernel z^3/|z|^4, three lines with angles pi/3 | 1.3 | checked by hand: for x=a on one line the sum over the two other lines is odd about t=a/2 |
| Not opened: Nazarov-Tolsa-Volberg (2), Prat-Puliatti-Tolsa, Dabrowski-Tolsa, Mattila, Mattila-Preiss, Simon-Wickramasekera, Cheng-Wang, Tavares-Terracini, Weiss | 1.3, 9.2 (background only; no proof uses them) | statements agree with what I know |

Bibliographic data: 15 entries compared with Crossref (volume, number, pages, year): all correct. Search on arXiv on 30 December 2026 ("reflectionless" with "Riesz", "reflectionless measures"): nothing newer than arXiv:2609.32179 on this question.

## Sheets, target folder, formal points

| Item | Result |
|---|---|
| Sheet N052: Theorem 1′ and the text after it, outline, credit, "Two proofs", item (1), "What remains open" | agrees with the paper; correct. The sheet does not name the paper: issue 3 |
| Sheet N051: "The lower mass bound is not needed", "Novelty", last paragraph on measures without a lower bound | agrees with the paper; correct. The sheet does not name the paper: issue 3 |
| Sheet N047 | says nothing about this theorem; what it says about s=d-1 and about `reflectionless-below-codimension-one` agrees with the use of [Below] in the paper; no change |
| `AUDIT.md`, `INTEGRATION.md`, `audit_hostile_X.md` (Section 3, items 1 to 7), `blind_reconstruction_X2.md` | the statements in the paper are those that were checked. Items 4, 5, 7 are in the paper; items 1 to 3 concern steps that the paper does not use; item 6 concerns `paper/flat-reflectionless-measures` (two outdated sentences there, main.tex lines 114 and 133), not this paper |
| STATUS.md, list "New in the paper" | every entry read with special care: Lemma 2.1, 2.2, 2.3, 2.5, Corollary 2.7(iii), jump condition in Proposition 3.1, constants in 8.1, Case B (ii): all VALID |
| Build | three runs: 18 pages, no undefined reference, no warning, no overfull box; the text of my PDF is identical with the text of the PDF in the repository |
| First page, pdfauthor, sentence in the acknowledgments | correct; no other company or product name, no e-mail address |
| `code/check_identities.py` | run again: "all checks passed", differences of the size of rounding errors |
| Own program (`audit_checks.py`, 53 seconds) | (2.3), (4.5), (9.1) and W_z' confirmed |

## Issues

**Fatal: none. Major: none. Minor: four.**

**1. [minor] Section 1.3, main.tex line 104, Chen-Liu-Liu.** Their Theorem 1.2 (graphs) also assumes that the density on the graph lies between two positive constants (their hypothesis 0<c_0<=a<=C_0). So in this case the measure is Ahlfors regular. The paper omits this, in a paragraph on measures without a lower bound. Old text: "or if it is carried by a Lipschitz graph and certain integrability conditions at infinity hold." New text:

```latex
or if it is carried by a Lipschitz graph, with a density that lies between two positive constants, and certain integrability conditions at infinity hold (in the second case $\mu$ is Ahlfors regular).
```

**2. [minor] "Known" for Ahlfors regular measures: abstract (line 50), Section 1.2 (line 82), Section 1.3 (line 104).** Section 1.1 quotes Tolsa: not known "even in the n-Ahlfors regular case with n=d-1". The abstract says "it was known". The source is a companion paper of this project that is not refereed. The reader must see this. Replace:

(a) abstract, "For Ahlfors--David regular measures it was known; here no lower bound" by

```latex
For Ahlfors--David regular measures this was proved in a companion paper; here no lower bound
```

(b) Section 1.2, "For Ahlfors regular measures the theorem is known \cite[Theorem~1]{Flat}, and" by

```latex
For Ahlfors regular measures the theorem is proved in the companion paper \cite[Theorem~1]{Flat}, and
```

(c) Section 1.3, "Three partial results were known in this case." by

```latex
There are three partial results in this case.
```

**3. [minor, sheets] N051 and N052 do not name the paper.** Add to the list "Papers" at the end of the sheet. N052 (N051 the same with "of the statement without a lower mass bound" in place of "of Theorem~1$'$"):

```latex
Curated by Paata Ivanisvili, \emph{Reflectionless measures of codimension one without a lower mass bound}
(\texttt{paper/\allowbreak reflectionless-codimension-one-growth/\allowbreak main.pdf}, 18~pp.; paper final, passed two independent paper audits). It contains a complete proof of Theorem~1$'$ (Theorem~1 there; it is the second of the two proofs).\\
```

**4. [minor; found during the merge, 30 December 2026, 07:07 PT, after both reports were finished] Section 1.3, line 108, and Remark 9.3, line 765: numbers of two theorems of the companion paper [Flat].** In the PDF of `paper/flat-reflectionless-measures` the main statements are Theorem 1, Corollary 2, Theorem 3 (one flat blow-down is enough) and Theorem 4 (the infimum is attained). The paper cites the last two as Theorem 2 and Theorem 3. My first version of the table of quoted results did not see this, because I had counted the theorems in the source; the report of auditor 2 has the same oversight. Replace in line 765 `\cite[Theorem~2]{Flat}` by

```latex
\cite[Theorem~3]{Flat}
```

and in line 108 `\cite[Theorem~3]{Flat}` by

```latex
\cite[Theorem~4]{Flat}
```

After this I compared all other cited numbers with compiled PDFs (arXiv PDFs of the eight papers, PDFs of the two companion papers): correct.

## Optional improvements

1. Section 1.3, line 106: "Weak limits of reflectionless measures are reflectionless, if the growth constants are uniform \cite[Corollary~8.5]{JN18}."
2. Proposition 6.1, Step 2, line 575: "The mean value property on balls of radius $\frac\lambda4$ and $\frac\tau2$ and \eqref{eq:gi} give for $|y|<\frac\lambda4$".
3. Lemma 7.1, line 619: "Moreover $S_i<\infty$, because $t\ge2s$ on $D$ and therefore $\kappa_{u_i}/\rho\le\gamma t^{-d-1-\alpha}\le\gamma(2s)^{-d-1-\alpha}$ by \eqref{eq:hypsup}."
4. Section 9.2, line 795: "the third one because $W_z$ is nondecreasing and $W_z(0+)=0$" in place of "the third one by the monotonicity of the Weiss energy".

# Referee report (Paper Auditor 2)

**Paper:** "Asymptotic normality of linear statistics of random complex zeroes for rough test functions", Paata Ivanisvili,
`paper/gef-normality/main.tex` (909 lines, commit e7dc6cc, identical to the working tree) and `main.pdf` (18 pp.).
**Date:** 2026-12-06.

## Verdict: PASS WITH MINOR REVISIONS

I found no mathematical gap. Every proof was checked line by line. Every cited statement that a proof relies on was checked against
its source: NS11, NS12 and NS10 in `data/src/`; KY26, ZG26, HKPV09, Janson 1988 and Azaïs–Wschebor Theorem 6.4 from the original texts or
published records. Three textbook facts are standard and were not re-checked against the books: equivalence of Besov norms [BCD11],
Gaussian hypercontractivity [Jan97], and the "see also" reference [AT07]. Numerics support the two quantitative claims I could test:
the convergence \(R^{-s}\sigma(R,h_s)\to c_s\in(0,\infty)\) and a non-Gaussian limit for \(h_s\).

### Required revisions (line numbers refer to `main.tex`)

1. **Line 154 (misattribution).** The text reads: "the Hölder argument of [NS12, Claim 4.4] gives the bound in terms of \(L^k\) norms".
   NS12 Claim 4.4 (`data/src/P063/main.tex`, lines 1290–1316) proves \(|s_k(h)|\le C_k\|h\|_\infty^k\,A(\operatorname{spt}h)\). Its proof
   uses only \(\|h\|_\infty\) and integrates \(\rho^T\) in all but one variable. It has no Hölder step and no \(L^k\) norm. The Hölder step
   in the base point, after the substitution \(t_k=y_k-y_1\) (Lemma 3.6, lines 494–507), is the paper's own refinement.
   Suggested replacement: "Hölder's inequality in the base point (Lemma 3.6) replaces the \(L^\infty\) bound of [NS12, Claim 4.4] by a
   bound in terms of \(L^k\) norms."
2. **Lines 829–830 (a sketch presented as a proof).** The subsection title is "A proof of Theorem 1.1 through sum rules", and line 830
   says "An independent argument proves Theorem 1.1 without mixed configurations. We sketch it." Section 7.1 only sketches the argument:
   - Step 1 (Gaussian decay of the cumulants \(K_k\) of \(\bar U\)) is asserted with a one-sentence justification.
   - Step 2 passes from \(C^2_c\) test functions to Borel \(\Psi\) of polynomial growth without the approximation argument.
   - Step 3 gives the final bound after "one obtains", without working out the terms \(l\ge1\), including the critical case \(l=1\).

   The argument is plausible, and nothing else in the paper depends on it, but it should not be labelled a proof. Suggested fix: retitle it
   "A second route to Theorem 1.1 through sum rules (sketch)", and replace the first sentence with "We sketch an independent argument for
   Theorem 1.1 that avoids mixed configurations; it is not used elsewhere, and we do not give full details." Line 155 already says
   "sketches", so this is consistent.

No other revision is required. Optional remarks are collected in §9.

### Note on theorem numbering (not a paper revision)
The audit brief, and the verified record `targets/gef-normality/AUDIT.md` (lines 47–49), use numbers one lower than the compiled paper:

| Brief / AUDIT.md | Compiled paper | Content |
|---|---|---|
| Theorem 1.5 | Theorem 1.6 | mixed cumulant bound |
| Theorem 1.3(a)–(c) | Theorem 1.4(a)–(c) | \(L^p\), weak \(L^p\), and the sharpness example |
| Theorem 1.4 | Theorem 1.5 | Besov counterexample |

The paper's Theorem 1.3 is the Lipschitz theorem (Q1). This report uses the paper's numbering. The record keeper should align
AUDIT.md.

---

## 1. Independent outline (written from the statements only, before reading the proofs)

The headers below give the paper's numbers. The content is unchanged from my pre-reading notes. It has been lightly reformatted, and my
exponent \(\theta\) is renamed \(\theta'\) to avoid a clash with the paper's \(\theta\).

**Mixed bound (paper Theorem 1.6).**

- Multilinearity: \(\kappa_k(A_g+N_\phi)=\sum_j\binom kj\kappa(A_g^{(j)},N_\phi^{(k-j)})\).
- (i) Mixed correlation functions \(\rho_{j,m}(y;x)=\mathbb E[\prod_i\bar U(y_i)\prod_l|F'(x_l)|^2\mid F(x)=0]\,p_{F(x)}(0)\), via a weighted
  Kac–Rice formula. Logarithmic weights need truncation \(\max(-M,\min(M,\bar U))\) and dominated or monotone convergence, which needs
  \(\mathbb E|\bar U|^q\) bounds under the Palm measure.
- (ii) Moments are sums over partitions of the zero indices of integrals of \(\rho_{j,|\pi|}\). Define mixed Ursell functions by Möbius
  inversion over partitions of {potential points} ⊔ {merged zero points}. A bijection \((\pi,\tau)\leftrightarrow(\sigma,\text{partitions inside blocks})\)
  gives the cumulant as \(\sum_\pi\int\rho^T_{j,|\pi|}\cdots\), provided each term is absolutely integrable.
- (iii) Local bound: \(|\rho_{j,m}|\le C\cdot\) a product or sum of \((1+|\log|y_i-x_l||)\). Zero–zero coincidences are bounded,
  potential–potential coincidences are harmless, and a potential–zero coincidence gives a log singularity (conditioned on \(F(x)=0\),
  \(F(y)=(y-x)G(y)\)).
- (iv) Clustering: if the configuration splits into two groups at distance \(r\), then
  \(\rho(Z)-\rho(Z')\rho(Z'')=O(\text{majorant}\cdot e^{-cr^2})\). This needs decoupling on separated sets that also covers the log functionals
  at potential points. Hence \(|\rho^T(Z)|\le C\cdot\text{majorant}\cdot e^{-c\,\mathrm{diam}^2}\), integrable in all variables but one,
  uniformly in the fixed one.
- (v) Hölder / AM–GM:
  \(\prod_B|\phi(x_B)|^{|B|}\prod_i|g(y_i)|\le\sum_B\frac{|B|}k|\phi(x_B)|^k+\sum_i\frac1k|g(y_i)|^k\). Integrating against the kernel bound gives
  \(C_k(\|g\|_k^k+\|\phi\|_k^k)\). \(C_k\) does not depend on the supports, because the kernel bound is translation invariant and
  \(\sup_{z_1}\int K\,dz_2\cdots dz_n<\infty\).

**Theorem 1.1 from Theorem 1.6.**

- Split \(h=h_L+h_H\) with \(h_L=h*\chi_R\). By Edelman–Kostlan, \(\bar n(R,h_L)=A_g\) with \(g=(2\pi R^2)^{-1}(\Delta h_L)(\cdot/R)\), and
  \(n(R,h_H)=N_\phi\) with \(\phi=h_H(\cdot/R)\).
- Sup bounds: \(\|h_H\|_\infty\lesssim[h]_\alpha R^{-\alpha}\) and \(\|\Delta h_L\|_\infty\lesssim[h]_\alpha R^{2-\alpha}\) (since
  \(\int\Delta\chi=0\)). The case \(\alpha=0\) works verbatim with \([h]_0=2\|h\|_\infty\).
- Interpolate with \(\|f\|_k^k\le\|f\|_\infty^{k-2}\|f\|_2^2\). One needs \(R^2\|h_H\|_2^2+R^{-2}\|\Delta h_L\|_2^2\lesssim\sigma^2\), which follows from
  the variance formula and \(M\asymp\min(|\mu|^4,1)\) **two-sided**. The low-frequency lower bound is needed, together with
  \(|1-\hat\chi(\mu)|\lesssim|\mu|^2\) and \(|\mu|^4|\hat\chi|^2\lesssim1\).
- Exponent check: \((2-\alpha)(k-2)+2-2k=-2-\alpha(k-2)\).

**Theorem 1.4.**

- (a) Truncate at \(T=\varepsilon_RR^{2/p}\).
  - Remainder: \(R^2\|h1_{|h|>T}\|_2^2\le R^2T^{2-p}\delta(T)\) with \(\delta(T)=\int_{|h|>T}|h|^p\to0\). This is where \(L^p\), rather than
    weak \(L^p\), is used.
  - Main part: \(|\kappa_k|\le C_kR^2T^{k-p}\|h\|_p^p\), which is \(o(\sigma^k)\) only for \(k>p\). So Janson's criterion is needed:
    \(\mathbb EX\to0\), \(\operatorname{Var}X\to1\), \(\kappa_j\to0\) for all \(j\ge m\ge3\), and finite moments.
  - Apply it to the bounded truncation, then use Slutsky.
- (b) Layer cake: \(\int_{|h|\le T}|h|^k\le\frac k{k-p}T^{k-p}w\) and \(\int_{|h|>T}|h|^2\le\frac p{p-2}T^{2-p}w\). With \(T=R^{2/p}\), both
  normalised errors tend to zero when \(R^{-2/p}\sigma\to\infty\).
- (c) Variance: \(\hat h_s(\lambda)\sim C_s|\lambda|^{s-2}\), so \(\sigma^2\sim R^{2s}C_s^2\int|\mu|^{2s-4}M(\mu)\,dA\), which converges because
  \(M\sim|\mu|^4\) at 0 and \(s<1\).
- (c) Non-normality: the limit is \(W-\mathbb EW+Z\), where \(W=\sum|a|^{-s}\psi(a)\notin L^{2/s}\) and \(Z\) has all moments.

**Theorem 1.5.**

- Bumps \(A\cos(Nx_1)\omega(R_kx)\) with \(A=N^{|\alpha|}\) and \(N=R_k^{\theta'}\), \(1<\theta'<1/|\alpha|\), on super-lacunary scales.
- Add a term keeping \(\sigma(R,h)>R^{|\alpha|+\varepsilon}\) at every scale.
- Membership in \(B^\alpha_{\infty,\infty}\) via the heat kernel characterisation.
- Variance at \(R_k\) from (V3). Other bumps are controlled by (V1) and (V2).
- Atom: on the hole event \(\{F\ne0\text{ on }\operatorname{spt}\omega\}\), which has positive probability, the bump statistic equals 0. By
  portmanteau, every subsequential limit has an atom at 0.

**Comparison with the paper.**

- *Theorem 1.6.* The paper follows the outline in substance and handles the three points I expected to be delicate, in each case more
  cleanly than I proposed:
  - (iii) The log majorant comes from a quantitative Fock-space lower bound on the conditional variance (Lemma 2.4), not from a
    factorisation.
  - (iv) Decoupling is done for the Gaussian density of the whole vector \(G_Y\), with values at potential points included. The log
    weights are integrated afterwards, so they never need to be decoupled.
  - (v) The paper uses Hölder in the base point, which is equivalent to my AM–GM step.
- *Theorem 1.4(a).* The paper uses \(T=R^{2/p}\) and a \(\delta\)-split instead of \(\varepsilon_R\). Both work.
- *Theorem 1.4(c).* The paper gets the limit from an \(L^2\)-Cauchy argument rather than Fourier asymptotics. I checked the Fourier
  version numerically (§8).
- *Theorem 1.5.* The paper's line singularity \(v(x_1)|x_2|^{-b}\eta(x_2)\) for the variance floor is simpler than what I had in mind.

---

## 2. Item 1: Theorem 1.6, the mixed cumulant bound (lines 139–145, proof lines 300–518)

**Set-up (lines 302–331).**

- \(G_Y=(V_Y,W_Y)\) is nondegenerate for distinct points (Lemma 2.1, Hermite interpolation; correct).
- \(\mu,\nu\) are defined through the joint density at \(W=0\). The identities \(\mu(;z)=\rho_m\) (by (2.5), which is HKPV09 Corollary 3.4.2,
  checked) and \(\mu(x;)=\mathbb E\prod\bar U(x_i)\) hold.
- Continuity of \(\mu,\nu\) on \(\mathcal O_{j,m}\) follows by dominated convergence, since the covariance is continuous and nonsingular.
- \(\mathcal N\) is supermultiplicative: each potential point lies in one block, and its factor only shrinks when zero points are
  removed. \(\mathcal N\) is locally integrable on \(\mathbb C^j\times\mathbb C^m\): in each monomial every \(x_i\) appears in one factor.

**Lemma 3.1, the logarithmic majorant (lines 335–359).**

- Hölder with exponents \(2,2j,\dots,2j\) is correct (\(\frac12+\frac j{2j}=1\)).
- Hypercontractivity (H): \(\|P\|_4\le3^{D/2}\|P\|_2\) together with \(\|P\|_2\le\|P\|_1^{1/3}\|P\|_4^{2/3}\) gives \(\|P\|_2\le3^D\|P\|_1\). With
  \(D=2m\) this is \(9^m\), and it applies under the centred Gaussian conditional law. Then \(p_W(0)\mathbb E_cP=\rho_m\le C_m\) by NS12
  Theorem 1.3 (checked).
- Potential factor: \(G(w)=F(w+x_i)e^{-w\bar x_i-|x_i|^2/2}\) is a GEF by (F1). We have \(G(0)=F^*(x_i)\), and \(G(z_l-x_i)\) is a nonzero
  multiple of \(F(z_l)\). So conditioning on \(W_Y\) is the same as conditioning on the values \(G(z_l-x_i)\).
- Lemma 2.4 (Fock space): the conditional variance is the squared distance from \(K_0\) to \(\operatorname{span}\{K_{w_l}\}\). The test
  polynomial \(p\) has \(|p(0)|=\prod\min(1,|w_l|)\) and \(\|p\|_{\mathcal F}\le2^m\sqrt{m!}\). This gives \(\ge\prod\min(1,|w_l|^2)/(4^mm!)\).
  Correct.
- Hence \(\|1+|\bar U(x_i)|\|_{L^{2j}(\mathbb P_c)}\le a_{j,m}(1+\sum_l\log^-|x_i-z_l|)\), with \(a_{j,m}\) as stated (using
  \(\tilde s_i\le1\)).
- Coinciding potential and zero points are therefore controlled by \(\log^-\), as claimed.

**Lemma 3.2, the weighted Kac–Rice formula with logarithmic weights (lines 363–400).**

- (AW) is stated correctly. I compared it with Theorem 6.4 ("Expected number of weighted roots") in the authors' draft of [AW09].
  The hypotheses are the four conditions of their Theorem 6.2, plus jointly Gaussian weights and a bounded \(g\) that is continuous in
  \((t,y)\). The paper's special case, with \(W\) a point and \(Y\in\mathbb R^{2j}\), is covered.
- Hypotheses in Step 1:
  - analytic paths;
  - \(Z(t)\) is nondegenerate on \(U_m\) (Lemma 2.1);
  - \(\det Z'(t)=\prod|F'(t_l)|^2\), with the real \(2\times2\) blocks representing multiplication by \(F'\);
  - no zero with singular \(Z'\), by Lemma 2.2. The proof of Lemma 2.2 (an \(O(M^4\delta^6)\) cover argument) is correct.
- Truncation: \(G_{T,i}=\max(-T,\min(T,\ell_i))\) is bounded and continuous on \(\mathbb C\) (equal to \(-T\) near \(w=0\)). So
  \(g=\Phi(t)\prod G_{T,i}(y_i)\) is admissible.
- The joint-density representation is used only for \(t\notin\{x_i\}\), a null set. The paper says so ("for almost every \(t\)").
- Dominated convergence as \(T\to\infty\):
  - Left side: dominated by \(\|\Phi\|_\infty n_F(K)^m\prod|\bar U(x_i)|\), which is integrable by (F2), (F4) and Hölder. Pointwise
    convergence holds because \(F(x_i)\ne0\) a.s.
  - Right side: \(|G_{T,i}|\le|\ell_i|\le1+|\ell_i|\), so the inner integrand is dominated by \(\widetilde\Psi p\). The outer integrand is dominated by
    \(\nu\le K_{j,m}\mathcal N\), which is integrable over \(K^m\) in \(t\) for fixed distinct \(x\).
  - Both are correct.
- Extension to Borel sets (Step 3): two finite signed measures on \(U_m\cap K^m\) agree on \(C_c(V)\), hence on Borel subsets of \(V\) by
  uniqueness in the Riesz representation, then on \(U_m\) by exhaustion. Correct.
- Fubini in \(x\) (Step 4) is justified by Hölder and (F2). Correct.

**(D) and NS12 Claim 3.3 (lines 264–271; `data/src/P063/main.tex` lines 893–909).**

- The quotation is exact. The claim is stated for the G.E.F. (Section 3 of NS12 opens "Let \(F\) be a G.E.F."), for arbitrary points
  \(z_1,\dots,z_k\in\mathbb C\), for any partition with separation \(\ge\Delta(k)\), and for arbitrary functionals
  \(\sum[\alpha_if(z_i)+\beta_if'(z_i)]\).
- Potential points enter \(G_Y\) only through values \(F(x_i)\), that is \(\beta_i=0\). Zero points enter through values and first
  derivatives. So **the hypotheses cover mixed configurations**.
- The optimisation over \(t\) giving (2.7) is correct (AM–GM).

**Lemma 3.3, decoupling (lines 408–447).**

- \(r\le\frac14<2C^*_n\) forces \(d>\Delta^*_n\ge\Delta_n\), hence \(r_n(d)\le r\).
- The covariance sandwich \((1-r)\Gamma_0\le\Gamma\le(1+r)\Gamma_0\) holds, since \(|2\operatorname{Re}a^*\Gamma_{IJ}b|\le r(a^*\Gamma_{II}a+b^*\Gamma_{JJ}b)\).
- The eigenvalue bounds hold: \(|\det A^{-1}-1|\le Nr(4/3)^{N+1}\), \(w^*A^{-1}w\ge\frac45|w|^2\), and the error is at most \(\frac43r|w|^2\).
- \(\frac43 r|w|^2e^{-\frac45|w|^2}\le\frac{40}{9e}re^{-|w|^2/2}\), using \(\sup_tte^{-3t/10}=\frac{10}{3e}\), and \(\frac{40}{9e}\approx1.64\le2\).
- The density identities give \(|p_\Gamma-p_{\Gamma_0}|\le D_Nrp_{2\Gamma_0}\) with \(D_N=2^N(N(4/3)^{N+1}+2)\), and \(D_N\) is increasing in \(N\).
- Factorisation: \(\Psi_Y=\Psi_{Y_I}\Psi_{Y_J}\) and \(p_{\Gamma_0}=p_{\Gamma_{II}}\otimes p_{\Gamma_{JJ}}\).
- Doubling: the Jacobian \(2^{j+m}\), the density factor \(2^{-N}\) and \(|\Psi(\sqrt2v)|\le2^m\widetilde\Psi(v)\) (since \(\frac12\log2<1\))
  cancel exactly. Correct.

**Lemma 3.4, Ursell bounds (lines 449–468).**

- (a) follows from supermultiplicativity.
- (b) uses graph splitting at threshold \(D/(n-1)\), so a component is at distance \(\ge D/(n-1)\).
- The product function \(\tilde\mu\) has Ursell function \(w\), which vanishes at \(Y\) by uniqueness of Möbius inversion. This is a neat
  and correct device.
- Telescoping: each term has exactly one factor \(\mu-\tilde\mu\), which is nonzero only for blocks meeting both groups, at
  separation \(\ge d\).
- Monotonicity \(r^*_{|B_0|}(d')\le r^*_n(d)\) holds because the maxima are taken over \(k\le n\).
- The products of \(\mathcal N\) are taken over the blocks of a partition, so they are \(\le\mathcal N(Y)\).
- The case \(r^*>\frac14\) follows from (a).
- \((a-b)_+^2\ge\frac12a^2-b^2\) holds in both cases, giving \(c_n=1/(4(n-1)^2)\). Correct.

**Lemma 3.5, cumulant expansion (lines 473–490).**

- Grouping equal indices and applying Lemma 3.2 gives (3.6).
- The map \((\sigma,(\pi_C))\mapsto(\pi,\tau)\) with \(T_C=C_{\mathcal P}\sqcup\pi_C\) is a bijection. Blocks are nonempty, and the inverse is as
  stated.
- Absolute convergence follows from Lemma 3.4(a), supermultiplicativity and the local integrability of \(\mathcal N\).
- Uniqueness in (2.1) then identifies \(\Lambda\) with the joint cumulant. Correct.

**Lemma 3.6, the Hölder step (lines 494–507).**

- After \(y_k=y_1+t_k\), Hölder in \(y_1\) with \(\sum1/p_k=1\) gives \(\prod\|f_k(\cdot+t_k)\|_{p_k}=\prod\|f_k\|_{p_k}\).
- \(\Theta\in L^1(\mathbb C^{n-1})\):
  - \(\mathrm{diam}^2\ge\frac1{n-1}\sum|t_k|^2\);
  - expand \(\mathcal N\) and integrate each \(x_i\) carrying a logarithm first, using \(\int\log^-|w|\,dA=\pi/2\) (checked:
    \(2\pi\int_0^1r\log(1/r)\,dr=\pi/2\));
  - at most one \(\log^-|t_k|\) remains, and it is integrable against a Gaussian. Correct.

**Proof of Theorem 1.6 (lines 509–518).**

- Exponents \(q=k\) for \(g\) and \(k/|B|\) for \(\phi^{|B|}\) sum to \((j+m)/k=1\), and \(\|\phi^{|B|}\|_{k/|B|}=\|\phi\|_k^{|B|}\).
- Young gives \(\|g\|_k^j\|\phi\|_k^{m}\le\|g\|_k^k+\|\phi\|_k^k\).
- \(B_1=1/\pi\) covers single-point configurations.
- **\(C_k\) is independent of the supports.** Every constant (\(K_{j,m}\), \(K'_n\), \(\|\Theta\|_1\), \(B_n\)) depends only on the numbers of
  points, by translation invariance of all kernel bounds and the Hölder step in the base point. Verified.

## 3. Item 2: the reduction (Theorem 1.1, Corollary 1.2, Theorem 1.3; lines 520–599)

- **Cited NS statements, checked exactly in `data/src/P064/main.tex`.** NS11 uses `\numberwithin{theorem}{section}`, so the numbers
  match the paper's citations.
  - Theorem 1.1 (variance formula, line 293): matches Theorem 2.3 including \(M(\lambda)=\pi^3|\lambda|^4\sum_jj^{-3}e^{-\pi^2|\lambda|^2/j}\).
  - Lemmas 2.1 and 2.2 (lines 473, 509): \(c_0=-\gamma/2\), and the covariance \(\frac14\sum\rho^{2\alpha}/\alpha^2\) gives \(K\) and
    \(\|K\|_1=\pi\zeta(3)/4\).
  - Remark 2.4 (line 634): \(\operatorname{Var}\int gU\,dA\lesssim\|g\|_2^2\), which (V4) makes explicit with \(C_V^2=\|K\|_1\).
  - Corollary 2.5 (line 647): \(\sigma^2\lesssim R^2\|h\|_2^2\) and \(\sigma^2=o(R^2)\) (hyperuniformity, cited at line 71 of the paper). On the
    same line, the attribution of the \(C^2_0\) and indicator asymptotics to FH99 matches NS11 lines 273–281, including the constant
    \(\zeta(3)/16\pi\) used for \(s_h\) in Proposition 4.3.
  - Lemmas 4.1 and 4.2 (lines 1053, 1091): the sup and \(L^2\) bounds for \(h_H\) and \(g=\Delta h_L\). These are stated with
    \(\|h\|_{C^\alpha}\), and the paper re-proves them with the seminorm in its Lemma 4.1.
  - Proposition 5.2 (line 1763): \(R^\alpha\sigma\to\) a positive limit and non-normality.
  - Footnote 1 (line 318).
  - All correct.
- **Constants in (2.6).** Numerically \(c_M\approx0.318\approx1/\pi\) and \(C_M\approx37.27=\pi^3\zeta(3)\) (§8). The facts \(R^4M(\lambda/R)\uparrow\pi^3\zeta(3)|\lambda|^4\),
  (V1)–(V3), and (V4) with \(C_V^2=\pi\zeta(3)/4\) are all correct.
- **Lemma 4.1.**
  - \(C_\chi<\infty\) because \(\hat\chi(0)=1\) and \(\nabla\hat\chi(0)=0\) (\(\chi\) radial). \(C'_\chi<\infty\) because \(\hat\chi\) is Schwartz.
  - The sup bounds for \(\alpha>0\) use \(\int\Delta\chi_R=0\). For \(\alpha=0\): \(\|h_H\|_\infty\le2\|h\|_\infty=[h]_0\le c_1[h]_0\) and
    \(\|\Delta h_L\|_\infty\le\frac12[h]_0R^2\|\Delta\chi\|_1\le c_2[h]_0R^2\).
  - The \(L^2\) bounds follow from Plancherel and the **lower** bound in (2.6), with constants \(C_\chi/c_M\) and \(16\pi^4C'_\chi/c_M\).
    Correct.
- **Proof of Theorem 1.1.**
  - \(\bar n(R,h)=A_{g_R}+N_{\phi_R}-\mathbb EN_{\phi_R}\) by (2.4), applied to \(h_L(\cdot/R)\in C^\infty_c\).
  - \(\|g_R\|_k^k=(2\pi)^{-k}R^{2-2k}\|\Delta h_L\|_k^k\).
  - Exponent identity \(2-2k+(2-\alpha)(k-2)+2=-\alpha(k-2)\). Correct.
  - This is the "hyperuniformity enters every \(k\)" mechanism: the \(L^2\) factors are \(\lesssim\sigma^2\).
- **Corollary 1.2** follows from (MM). (MM) is valid: moments are polynomials in cumulants, and the normal law is moment-determinate.
- **Lemma 4.2** follows from monotone convergence.
- **Proposition 4.3.**
  - \(R^2\sigma^2\uparrow\pi^3\zeta(3)\int|\lambda|^4|\hat h|^2=s_h^2=\frac{\zeta(3)}{16\pi}\|\Delta h\|_2^2\), using \(\widehat{\Delta h}=-4\pi^2|\lambda|^2\hat h\).
  - The representation \(\bar n=A_{g_R}\) holds a.s., as the \(L^2(\mathbb P)\) limit by (V1) and (V4).
  - Truncation at \(T=\log R\) gives \(|\kappa_k(A_{g'_R}/\sigma)|\lesssim(\log R)^{k-2}R^{2-k}\to0\), and the remainder is
    \(\lesssim\|b_{\log R}\|_2\to0\) relative to \(\sigma\). Correct.
- **Theorem 1.3** follows from the two cases.
- **Remark 4.4.** \(\Delta|x|=|x|^{-1}\) and \(\hat h=C|\lambda|^{-3}+O(|\lambda|^{-\infty})\), so \(R^2\sigma^2\asymp\log R\). Correct.

## 4. Item 3: Theorem 1.4 (lines 601–669)

- **(a) Why \(\liminf>0\) suffices.** With \(T=R^{2/p}\), the \(L^p\) tail \(\varepsilon(T)=\int_{|h|>T}|h|^p\to0\) supplies the \(o(1)\) in both places.
  - Remainder: \(\operatorname{Var}n(R,h^>)\le C_MR^{4/p}\varepsilon(R^{2/p})=o(\sigma^2)\).
  - Cumulants of order \(k>p\): \(\|h^{\le}\|_k^k\le(\delta T)^{k-p}\|h\|_p^p+T^{k-p}\varepsilon(\delta T)\) and \(R^2T^{k-p}=R^{2k/p}\), so the
    normalised cumulant is \(\le C_kc^{-k}(\delta^{k-p}\|h\|_p^p+\varepsilon(\delta R^{2/p}))\to0\).
  - In weak \(L^p\) only \(O(1)\) is available, which is why (b) needs \(R^{-2/p}\sigma\to\infty\).
  - Cumulants of order \(3\le k\le p\) are not controlled. This is exactly what Janson's criterion handles.
- **Janson's exact hypotheses.** I checked them against a published review of [Jan88]: \(\kappa_1(X_n)\to\mu\), \(\kappa_2(X_n)\to\sigma^2>0\),
  \(\kappa_j(X_n)\to0\) for every \(j\ge m\) with \(m\ge3\) fixed, and \(\mathbb E|X_n|^j<\infty\). Nothing is required of \(\kappa_3,\dots,\kappa_{m-1}\).
  - The paper's (J) (line 188, with finite moments assumed at line 185) matches.
  - It is applied with \(m=\lfloor p\rfloor+1\ge3\) to \((X_R-\mathbb EX_R)/\sigma(R,h)\). This variable has mean 0, variance \(\to1\) (by
    Minkowski) and all moments (bounded \(\phi_R\)).
  - Slutsky finishes. Correct.
- **(b)** The layer-cake constants \(\frac p{p-2}\) and \(\frac k{k-p}\) are correct, and \(h\in L^1\cap L^2\) since \(p>2\).
- **(c)**
  - \(h_s\in L^{2/s,\infty}\setminus L^{2/s}\).
  - Scaling: \(n(R,h_s)=R^sn(1,G_R)\).
  - \(m_R\in C^\infty_c\) vanishes on \(D(0,\frac12)\).
  - The \(\Delta(|x|^{-s}u)\) formula is correct (\(\Delta|x|^{-s}=s^2|x|^{-s-2}\) in \(\mathbb R^2\)).
  - \(C_\psi\) is correct, using \(R^{-1}\le\varrho/|x|\) on the support of \(\nabla\psi(\cdot/R)\).
  - Cauchy property via (V2) at \(R=1\): the tail \(\int_{|x|\ge r}|x|^{-2s-4}\to0\).
  - \(Y_\infty\in\bigcap_qL^q\) by Minkowski, (F2) and Fatou.
  - Heavy tail: \((\sum G_1(a))^q\ge\sum G_1(a)^q\) and \(\mathbb E\sum G_1^q=\frac1\pi\int G_1^q=\infty\) for \(q\ge2/s\). So
    \(X_\infty\notin L^{2/s}\), hence \(X_\infty\ne0\) and \(X_\infty\) is not Gaussian.
  - \(c_s=\|X_\infty\|_2\in(0,\infty)\), and \(\bar n/\sigma\to X_\infty/c_s\) in \(L^2\). Correct.
  - Independently, \(c_s^2=C_s^2\int|\mu|^{2s-4}M(\mu)\,dA(\mu)\) with \(C_s=\pi^{s-1}\Gamma(1-\frac s2)/\Gamma(\frac s2)\). It depends only on \(s\),
    consistent with \(X_\infty\) not depending on \(\psi\). Numerically confirmed (§8).
- The text after the theorem (line 121) is correct: for \(s<2/p\), \(h_s\in L^p\) and \(\sigma\asymp R^s\), yet \(h_s\) is not normal, so the
  exponent \(2/p\) in (a) cannot be lowered.

## 5. Item 4: Theorem 1.5, the Besov counterexample (lines 671–825)

- **Parameters (lines 690–698).**
  - The interval for \(b\) is nonempty since \(a<1\). \(\theta=\frac12+b\in(\max(a,\frac12),1)\).
  - \(\beta\in(\theta/a,1/a)\) gives \(\beta>1\) and \(\theta<\beta a<1\).
  - \(Q=\max(2,\beta(2+a))\) gives super-lacunarity and \(N_{k+1}\ge2N_k\). All verified.
- **Besov norm.**
  - Lorentz–Hölder: \(\|\vartheta_j\|_{L^{p',1}}\propto2^{2j/p}\) by scaling, so \(L^{p,\infty}\) and \(L^p\) with compact support embed in
    \(B^{-2/p}_{\infty,\infty}\).
  - Lemma 6.1: \(P_jf=G_j*(f*\mathcal G_{2^{-j}})\) with \(G_j\) the dilates of one Schwartz \(G\).
  - Lemma 6.2: the subordination formula gives \(c_b=\pi^{b-1/2}\Gamma(\frac{1-b}2)/\Gamma(\frac b2)\), and \(\hat w=O(\tau^{-2})\) away from 0.
  - All correct.
- **Membership (Lemma 6.3).**
  - Line part: \(|u*g_t|\le(1+\frac2{1-b})t^{-b}\) and \(b<a\).
  - Bumps: substitute \(\lambda=\pm\nu_k+R_k\zeta\) and split at \(|\zeta|=\Lambda_k/4\pi\), where \(|\lambda|\ge N_k/4\pi\).
  - \(t^aA_k=(tN_k)^a\). The lacunary sums are bounded since each dyadic interval holds at most one \(tN_k\).
  - \(\sum A_k\Lambda_k^{-J}<\infty\) for \(J>\beta a/(\beta-1)\). Correct.
- **Variance floor at every scale (Lemma 6.4).**
  - \(\|\hat h_0\|^2_{L^2(\Omega_R)}\ge c'R^{2b-1}\).
  - On \(\Omega_R\): \(|\lambda\mp\nu_k|\ge|\lambda_2|\) and \(\ge N_k/4\pi\).
  - Bump contribution \(\le C'_JR_k^{\beta a+\beta-2-J(\beta-1)}R^{-1/2}\). I recomputed the constant \(2C_J(4\pi)^{J-1}\) and the exponent.
  - This is summable for large \(J\), so \(\sigma\ge c_0R^\theta\) with \(\theta>a\). Correct.
- **Dominance at \(R_k\) (Lemma 6.5).**
  - (i): the \(\cos^2\) average is \(\frac12\|\omega\|_2^2+O(\Lambda_k^{-J})\), and \(|\lambda\mp\nu_k|/R_k\ge\Lambda_k/4\pi\) for \(|\lambda|<R_k\) because
    \(\Lambda_k\ge4\pi\).
  - (ii) line part: \(\le CR_k^\theta=o(A_k)\).
  - (ii) later bumps: \(\le CR_k^{1-Q(1-\beta a)}=o(R_k^{\beta a})\) since \(Q>1\).
  - (ii) earlier bumps: \(\|\Delta h_{k'}\|_2\le2\|\omega\|_WN_{k'}^{2+a}\), and (V2) with \(Q\ge\beta(2+a)\) gives \(O(1)\).
  - (iii): \(\mathbb E n(R_k,h_k)\) is the real part of \(\hat\omega\) at frequency \(\Lambda_k/2\pi\), which is \(O(A_k\Lambda_k^{-J})\).
  - All correct.
- **Atom at 0.**
  - Lemma 6.6: on \(E_2\cap\{|\zeta_0|>1\}\), \(|F|>\frac12\) on \(\overline{D(0,r)}\). \(\mathbb P(E_2)=\prod(1-e^{-c_j^2})>0\) since \(\sum e^{-c_j^2}<\infty\).
  - On the hole event, \(n(R_k,h_k)=A_k\sum\cos(\Lambda_k\operatorname{Re}a)\omega(a)=0\).
  - \(|V_k|\le2C_J\Lambda_k^{-J}/c_1\to0\) and \(\|W_k\|_2\to0\).
  - Tightness, then portmanteau on the closed set \(\{|z|\le2\delta\}\), then \(\delta\downarrow0\), gives \(\mathbb P\{Z=0\}\ge p_{\rm hole}(1)>0\). Correct.
- **Remark (lines 823–825).**
  - \(h\) must be unbounded and outside \(L^{2/a,\infty}\), by Corollary 1.2(b) and Theorem 1.4(b).
  - \(h_0\in L^q\) for \(q<1/b\). For \(q\in(4/(1+2b),1/b)\), which is nonempty since \(b<\frac12\), we have \(q>2\) and \(2/q<\theta\), so \(h_0\) is
    normal by Theorem 1.4(a). Correct.

## 6. Item 5: quotations, attributions, literature, bibliography

| Citation in the paper | Source checked | Result |
|---|---|---|
| NS11 §1.4 questions quoted at lines 77–80; Q1–Q3 | `data/src/P064` line 369 ff.; `catalog/papers/P064.md` (P064-Q1/Q2/Q3) | verbatim |
| NS11 Theorem 1.2 quoted at line 73, Corollary 1.3 (line 75) | P064 lines 346, 359 | exact |
| NS11 Theorem 1.1, Lemmas 2.1, 2.2, Remark 2.4, §1.2, footnote 1, §4 and Lemmas 4.1–4.2, Proposition 5.2 | P064 | exact (see §3) |
| NS12 Theorems 1.3, 1.5; Claims 3.3, 4.1–4.3; §4 Möbius inversion | `data/src/P063` | exact |
| **NS12 Claim 4.4 "Hölder argument" (line 154)** | P063 lines 1290–1316 | **inaccurate: no Hölder step (revision 1)** |
| NS12 Claim 4.4 "area order \(O_k(R^2)\)" (line 861) | same | correct |
| NS10 §1.3.3 (the same questions) | `data/src/P067/ICM2010-final.tex` | exact |
| KY26: Assumption 4.2, Theorem 4.5 with \(\operatorname{Var}\ge CL^{-2\alpha+\varepsilon}\); the quotation at line 159; "[47] is NS11" | arXiv:2411.08848v2 | quotation verbatim; [47] = NS11; hypotheses as stated |
| ZG26: proves the marginal identities for GEF zeros, pointwise, and answers the marginal-identity part of the KY26 question (lines 159, 854) | arXiv:2610.23697 (v2, 2026-11-01), Zhu and Guo | accurate. ZG26 proves no CLT, so the sentence "These results keep the margin" refers in effect to KY26 Theorem 4.5 combined with ZG26, which is fair |
| HKPV09 §2.4 (Edelman–Kostlan, distributional \(\Delta\log\lvert f\rvert\)) and Corollary 3.4.2 (density formula) | authors' public copy of the book | correct |
| AW09 Theorem 6.4 | authors' draft of the book | correct (see §2) |
| Janson 1988 | published review | correct (see §4) |
| FH99 (asymptotics for \(C^2_0\)) | DOI metadata | bibliographic data correct |

- **Bibliographic data** were checked against DOI metadata:
  - NS11: IMRN 2011, no. 24, 5720–5759;
  - NS12: Comm. Math. Phys. 310 (2012), no. 1, 75–98;
  - ST04: Israel J. Math. 144 (2004), 125–149;
  - FH99: J. Phys. A 32 (1999), 2961–2981;
  - Jan88: Ann. Probab. 16 (1988), no. 1, 305–312;
  - KY26: Indian J. Pure Appl. Math., published online 2026-11-17, doi 10.1007/s13226-026-01080-9.

  All correct. NS10 (ICM 2010, Vol. III, 1450–1484) agrees with `catalog/papers/P067.md`. Publisher names are omitted throughout. This is
  consistent with the project's writing rule and is not a defect.
- **Literature up to Dec 2026.** Searches turned up no prior or concurrent answer to Q1–Q3. The closest works are KY26 (keeps the
  \(\varepsilon\)-margin) and ZG26 (sum rules only, no CLT). An unrelated 2026 preprint by the same two authors treats annulus counts
  for a Gaussian Laurent series. This agrees with the paper's claim at line 159 and with `catalog/openness/C1_random_zeros.md`.

## 7. Item 6: writing rules and compilation

- The sole author is Paata Ivanisvili (line 45; PDF metadata Author = Paata Ivanisvili; creator and producer fields empty).
- A search for company or product names (technology companies, AI labs, products, email domains) in `main.tex` and in the PDF text
  finds exactly one occurrence. It is the acknowledgement sentence at line 864, which is the final line of the main text before the
  bibliography and is the mandated line.
- Compiled a copy in `/tmp/audit2/build/` (pdflatex, three passes): 18 pages, **no warnings, no undefined references**. The extracted text
  is identical to the committed `main.pdf`.

## 8. Numerical evidence

The code is in `/tmp/audit2/num/` (outside the repository): `variance.py`, `mc_zeros.py`, `analyze.py`. Here
\(\psi\) is a smooth radial cut-off with \(\psi=1\) on \(D(0,\frac12)\) and \(\operatorname{spt}\psi\subset D(0,1)\).

**N1. Variance formula (Theorem 2.3) for \(h_s\).**

- The multiplier satisfies (2.6) with \(\inf M/\min(|\lambda|^4,1)\approx0.318\) and \(\sup\approx37.27=\pi^3\zeta(3)\).
- \(\hat h_s(\rho)\to C_s\rho^{s-2}\): the relative error is \(<10^{-5}\) at \(\rho=40\).
- \(R^{-2s}\sigma(R,h_s)^2\) against the predicted limit \(c_s^2=C_s^2\int|\mu|^{2s-4}M(\mu)\,dA\):

| \(R\) | 1 | 2 | 4 | 8 | 16 | 32 | limit \(c_s^2\) |
|---|---|---|---|---|---|---|---|
| \(s=0.5\) | 0.8298 | 0.5630 | 0.3700 | 0.2989 | 0.2710 | 0.2654 | 0.2645 |
| \(s=0.8\) | 3.2333 | 2.6180 | 2.3893 | 2.3583 | 2.3487 | 2.3475 | 2.3474 |

So \(R^{-s}\sigma(R,h_s)\to c_s\in(0,\infty)\), with \(c_{0.5}\approx0.514\) and \(c_{0.8}\approx1.532\), as Theorem 1.4(c) states.

**N2. Monte Carlo of the GEF zeros.**

- Method: 40,000 samples. The series is truncated at degree 148. Roots come from the companion matrix and are polished by 4 Newton
  steps (final step \(<10^{-15}\)). On 200 samples, the root counts in discs of radius 3.3, 5.7 and 6.2 agree with the argument
  principle in all cases.
- Validation: the mean count in \(D(0,R)\) equals \(R^2\) to within 0.2% (for example 36.013 at \(R=6\)), consistent with sampling error. The
  empirical variances agree with Theorem 2.3 within 95% bootstrap intervals for \(s=0.3\) and \(s=0.5\) at every \(R\), and within about one
  standard error for the smooth control:
  - \(s=0.5\), \(R=6\): 1.975 [1.880, 2.082] against 1.947;
  - control \(\psi\), \(R=4\): 0.3643 against 0.3616.
- In the table, \(X=(n-\mathbb En)/\sigma_{\rm formula}\). The Gaussian reference values are \(P(X>3)=0.0013\), \(P(X>4)=0.00003\), \(P(X<-2)=0.0228\).

| statistic | \(R=2\) | \(R=3\) | \(R=4\) | \(R=5\) | \(R=6\) |
|---|---|---|---|---|---|
| \(s=0.8\): skewness | 8.5 | 9.8 | 10.1 | 10.1 | 10.2 |
| \(s=0.8\): \(P(X>4)\) | 0.0061 | 0.0065 | 0.0066 | 0.0066 | 0.0065 |
| \(s=0.8\): \(P(X<-2)\) | 0 | 0 | 0 | 0 | 0 |
| \(s=0.8\): \(R^{-s}\cdot\)sd\(_{\rm emp}\) | 1.49 | 1.42 | 1.41 | 1.41 | 1.41 |
| \(s=0.5\): skewness | 1.38 | 2.16 | 2.63 | 2.90 | 3.13 |
| \(s=0.5\): \(P(X<-2)\) | 0.0076 | 0.0047 | 0.0029 | 0.0014 | 0.0006 |
| \(s=0.3\): excess kurtosis | 0.32 | 0.55 | 0.90 | 1.12 | 1.40 |
| control \(\psi\): skewness | 0.12 | 0.06 | 0.03 | 0.03 | −0.01 |
| control \(\psi\): \(P(X<-2)\) | 0.022 | 0.021 | 0.023 | 0.023 | 0.023 |

- For \(h_s\), the deviation from Gaussianity is stable or growing in \(R\): a heavy right tail and a thin left tail, which is empty for
  \(s=0.8\). The smooth control is Gaussian, consistent with Sodin–Tsirelson.
- This matches the predicted limit \(X_\infty/c_s\), a renormalised Riesz sum. Its right tail is of order \(t^{-2/s}\) as \(t\to\infty\), coming from
  zeros near the origin.
- For \(s=0.8\) the fourth moment is infinite, so the sample variance (34.7 at \(R=6\), against 41.7 from the formula) underestimates
  systematically. The population variance contains \(\approx R^{2s}\varepsilon^{2-2s}/(1-s)\) from zeros within \(\varepsilon\) of the origin, and
  \(4\cdot10^4\) samples resolve only \(\varepsilon\gtrsim0.005\). The near-constancy of \(R^{-s}\cdot\)sd in \(R\) is the meaningful signal here.

## 9. Optional remarks (not required)

- O1. Theorem 1.4(c) could record the explicit constant
  \(c_s^2=C_s^2\int|\mu|^{2s-4}M(\mu)\,dA(\mu)\), with \(C_s=\pi^{s-1}\Gamma(1-\frac s2)/\Gamma(\frac s2)\). It follows from Theorem 2.3 by dominated
  convergence, since \(|\hat h_s(\lambda)|\le C(1+|\lambda|)^{s-2}\). It also shows directly that \(c_s\) does not depend on \(\psi\).
- O2. Line 147: "Nazarov and Sodin showed …" is accurate, but NS11 Lemma 4.1 is stated with the full norm \(\|h\|_{C^\alpha}\) and proved there
  only for \(\alpha>1\) ("the other case is very similar"). The pointer "re-proved with the seminorm in Lemma 4.1" could be added.
- O3. Record keeping: align the theorem numbers in `targets/gef-normality/AUDIT.md` with the compiled paper (see the numbering note above).

## Re-review of the revision

**Date:** 2026-12-06. **Revised files:** `main.tex` (910 lines, md5 `025cc9aab9de4b61b1ba08b9df1b79fd`) and `main.pdf` (18 pp., md5
`754a2fbeb22d4bb97e49931d28f3e8b6`). Both md5s match `REVISIONS.md`. I did not read `AUDIT_paper_1.md`.

### Final verdict: PASS

Both required revisions were made as requested and are correct. I checked every other changed passage and found no new error. A
fresh build is clean. Two cosmetic remarks remain (O4 and O5 below); neither is required.

### Method
- The audited version was recovered read-only from commit e7dc6cc. Its md5 `921e95abd7687171b12a868d31942b52` matches the log.
- `diff` of the old and new `main.tex` gives 17 hunks, at new l.71, 104, 147, 154, 156, 159, 169, 190, 458, 466, 468, 699, 761, 813,
  817, 830–831 and 843. Each is listed in `REVISIONS.md`, and there is no other change.
- Line numbers below refer to the revised `main.tex`. Each changed passage was read in context and checked against its source:
  `data/src/P063` (NS12), `data/src/P064` (NS11) and the text of the ZG26 preprint.

### The two required revisions
1. **Credit for the \(L^k\) bound (l.154 and l.156). Fixed.**
   - l.154 now reads "Hölder's inequality in a base point (Lemma 3.6) gives the bound in terms of \(L^k\) norms."
   - Every claim in the new paragraph at l.156 is accurate. NS12 (`P063/main.tex`, l.1164–1316) numbers its claims with the
     theorem counter within sections, and no other numbered item precedes Claim 4.1 in §4. There:
     - Claim 4.1 is the decay of \(\rho^T_k\);
     - Claim 4.2 is \(\sup_{z_k}\int_{\mathbb C^{k-1}}|\rho^T_k|<\infty\);
     - Claim 4.3 is the cumulant expansion;
     - the proof of Claim 4.4 bounds \(|h|^{p_j}\) by \(\|h\|_\infty^{p_j}\mathbf 1_G\) and then applies Claim 4.2, with no Hölder step.

     So "Lemmas 3.4 and 3.5 correspond to Claims 4.1 and 4.3" is correct, and so are the descriptions of Claims 4.2 and 4.4.
   - The quantitative sentence is also correct.
     - In the proof of Theorem 1.4(a) (l.607–611), \(\phi_R=h^{\le}(\cdot/R)\) with \(T=R^{2/p}\). The bound of Claim 4.4 is therefore at
       most \(C_k|\operatorname{spt}h|R^{2+2k/p}\).
     - Under the hypothesis \(\sigma\ge cR^{2/p}\), this is \(O(R^2\sigma^k)\), and that is all it gives when \(\sigma\asymp R^{2/p}\).
     - This case occurs. The line part \(h_0\) of §6 lies in \(L^p\) for \(p=4/(1+2b)\), and \(\sigma(R,h_0)\asymp R^{1/2+b}=R^{2/p}\) by the
       proofs of Lemmas 6.4 and 6.5(ii).
     - Lowering the truncation height to \(\delta R^{2/p}\) does not help, because the factor \(R^2\) remains. The \(L^k\) refinement is
       therefore genuinely needed.
2. **Section 7.1 (l.830–831 and l.156). Fixed.**
   - The title is now "A second route to Theorem 1.1 through sum rules (sketch)".
   - The opening now reads "We sketch an independent argument for Theorem 1.1 that avoids mixed configurations. It is not used
     elsewhere in the paper, and we do not give full details."
   - l.156 now says "sketches a second route".

### Other changed passages
- **Lemma 3.4 (l.458, 466 and 468). Correct.** I re-derived the bookkeeping.
  - The bound \(|\mu^T|\le K^\circ_n\mathcal N\) follows from (3.1), Lemma 3.1 and (3.2). For \(n=1\), part (b) is part (a), since
    \(\operatorname{diam}Y=0\).
  - If \(r^*_n(d)>\frac14\), then \(K^\circ_n\le4K^\circ_nr^*_n(d)\). This replaces the old appeal to part (a), whose constant was still
    being defined at that point.
  - The definition at l.406 is \(r^*_n(d)=2C^*_n\exp(-\frac12((d-\Delta^*_n)_+)^2)\). Together with \((a-b)_+^2\ge\frac12a^2-b^2\) and
    \(d\ge D/(n-1)\), it gives \(r^*_n(d)\le2C^*_ne^{(\Delta^*_n)^2/2}e^{-d^2/4}\le2C^*_ne^{(\Delta^*_n)^2/2}e^{-c_nD^2}\).
  - Both cases then give (b) with \(K'_n=2C^*_ne^{(\Delta^*_n)^2/2}\max(K''_n,4K^\circ_n)\).
  - By definition (l.404), \(C^*_n\ge1\), so \(K'_n\ge8K^\circ_n\). One constant therefore serves both (a) and (b), as the unchanged
    statement (l.450–455) says, and Lemma 3.6 (l.503) uses this \(K'_n\).
  - A random-sample check of both inequalities (\(10^6\) points) found no violation; the ratio approaches 1 at \(a=2b\).
- **The constant \(c_5\) (l.761, 813 and 817). Consistent.**
  - From \(\sigma(R_k,h_k)\ge c_5A_k\) the proof gets \(\sigma(R_k,h)\ge\frac12c_5A_k\), and then
    \(|V_k|\le C_JA_k\Lambda_k^{-J}/(\frac12c_5A_k)=2C_J\Lambda_k^{-J}/c_5\).
  - The named constants are now \(c_0\) (Lemma 6.4), \(c_1,c_2\) (Lemma 4.1), \(c_3,c_4\) (proof of Theorem 1.1) and \(c_5\) (§6). None is reused.
- **The removed exponent \(\eta\) (l.699). Correct.**
  - "Every negative power of \(R_k\) is summable in \(k\)" holds because \(R_k=R_1^{Q^{k-1}}\).
  - It covers every use: Lemma 6.3 (\(A_k\Lambda_k^{-J}=R_k^{\beta a-J(\beta-1)}\)), l.705 (\(R_k^{\beta a-1}\) and \(R_k^{\beta a-2}\)), Lemma 6.4
    (\(R_k^{-1}\)) and Lemma 6.5(ii) (\(R_{k'}^{\beta a-1}\)). In Lemma 6.5(ii), bounding the tail by its first term uses the super-geometric
    growth of \(R_k\), as before.
  - \(\eta\) now denotes only the cut-off (l.701 and 715).
- **The cut-off in §7.1 (l.843). Correct.** The \(\psi\) of Theorem 1.4(c) (l.117) is smooth, compactly supported, and equal to 1 on
  \(D(0,\frac12)\). Hence \(\Delta(q\psi_T)=q\Delta\psi_T+2\nabla q\cdot\nabla\psi_T=O(1/T)\), and it is supported in
  \(\{T/2\le|x_1|\le\varrho T\}\).
- **Janson's theorem along sequences (l.190). Correct.** Convergence in distribution as \(R\to\infty\) is equivalent to convergence along
  every sequence \(R_j\to\infty\), and the hypotheses of (J) hold along each such sequence.
- **The ZG26 sentence (l.159). Accurate.** I checked it against the preprint text.
  - Its results are Theorem 1.1 (the pointwise marginal identity), Corollary 1.2, and Theorem 1.3 (a criterion for simple point
    processes). It contains no central limit theorem.
  - Its introduction says Theorem 1.1 verifies the marginal hypothesis "subject to the remaining hypotheses of [KY26, Theorems 4.3
    and 4.5]", and KY26 Theorem 4.5 keeps the margin. The revision rightly does not assert the combined central limit theorem.
  - The mention of ZG26 in §7.1 (l.855) is unchanged and correct.
- **l.71. Correct.** It matches NS11 footnote 1 (`P064/main.tex`, l.318–324), which says that with the variance estimate "one readily
  extends this result to the functions \(h\) in the Sobolev space \(W_2^2\)".
- **l.147 (my O2). Correct.** NS11 Lemma 4.1 (`P064/main.tex`, l.1053–1062) uses \(\|h\|_{C^\alpha}\), with \(g=\Delta h_L\) (l.1051). The
  paper's Lemma 4.1 (l.530–534) uses \([h]_\alpha\).
- **l.104 (Theorem 1.3). Correct.**
  - By l.69, \(C^1_0\) is the class of compactly supported Lipschitz functions, so the old second sentence only repeated the first.
  - The new wording is a genuine special case and matches Q1.
  - Bookkeeping note: this is a wording change inside a theorem statement, whereas `REVISIONS.md` says no statement was changed. The
    mathematical content is unchanged.
- **l.169. Correct.** \(\Pi(\emptyset)=\{\emptyset\}\) gives \(\mu(Y_\emptyset)=1\) (an empty product), which the definition of
  \(\tilde\mu\) in Lemma 3.4 uses.

### Compilation and writing rules
- A fresh copy was compiled in `/tmp/audit2/rebuild/` with three pdflatex passes, all with exit code 0.
  - The final log has no warnings, no undefined references or citations, and no overfull or underfull boxes.
  - The PDF has 18 pages. Its author field is Paata Ivanisvili, and the creator and producer fields are empty.
- The `pdftotext` output of the fresh build is identical to that of the committed `main.pdf`.
- Pages 3, 10 and 17, which contain the changed passages, were rendered and inspected. The new symbols \(K^\circ_n\) and \(\psi_T\) display
  correctly.
- The sole author is unchanged. The only company or product name is still in the acknowledgement sentence (now l.865), and there are
  no publisher names.
- The numerics of §8 are unaffected, because nothing they test was changed.

### Remaining remarks (optional, not required)
- O4. The symbol \(c_5\) is also the \(j=5\) member of the family \(c_j=2^{-j-1}\sqrt{j!}\,r^{-j}\) in the proof of Lemma 6.6 (l.809), and that
  proof sits between Lemma 6.5 and the proof of Theorem 1.5.
  - It is also the \(n=5\) member of \(c_n\) in Lemma 3.4(b).
  - This is harmless in context, and the old \(c_1\) had the same overlap.
  - Renaming the family in Lemma 6.6 (e.g. to \(t_j\)) would remove it.
- O5. l.156 says the \(L^k\) refinement "is what makes Theorem 1.4(a) work". It is also needed in Theorem 1.4(b) and for the
  high-frequency part of Theorem 1.1, so "is needed, for instance, in Theorem 1.4(a)" would be more precise. The sentence is not wrong.
- O1 was declined with a stated reason, which I accept.

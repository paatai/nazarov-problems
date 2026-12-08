STATUS (2026-12-08, hostile auditor, COMPLETE, save 2): audit of `constructor_A.md` (version of 2026-12-08 00:36, 361 lines). Overall verdict **VALID**. No fatal error, no gap, and no required fix; five optional editorial remarks in §6. Literature: P067-Q7 is not answered in any source found, so the result is NEW AS FAR AS WE CAN TELL. The interpolation technique is classical, but its application to GEF zeros appears new.

# Hostile audit (with literature check): N077 = P067-Q7, constructor A

Audited claims (constructor_A.md §0):
- **Theorem 1**: \(|\log\mathbb Ee^{\lambda X_r}/(\frac{\lambda^2}2V_r)-1|\le\eta\) for \(r\ge r_1(h,\eta)\), \(0<|\lambda|\le\lambda_1(h,\eta)\), with no relation between \(\lambda\) and \(r\).
- **Theorem 2**: the Gaussian MDP for \(\pm r\bar n(r,h)>t\sigma\|\Delta h\|_2\) for every \(t(r)>0\) with \(t/r\to0\).
- **Corollary 3**: \(c_\pm(\kappa)/\kappa^2,\ C_\pm(\kappa)/\kappa^2\to\frac12\) as \(\kappa\to0\) in the standardized units.
- **Rate remark (T4)**: the error is \(C_h(\lambda^{1/8}+r^{-1}\log^{3/2}r)\).

Method of the audit:
- Every displayed inequality and constant of §§1–6 was re-derived by hand, twice; the second pass was independent of the first.
- Every cited fact was checked against its source: the gef-deviations Lemmas 2.1, 2.2, 2.4, 3.1, 3.2 and 3.4; the Nazarov–Sodin covariance lemma (`data/src/P064/main.tex` l. 509–530); Talagrand's Lemma 1.3.1; Kolmogorov–Rozanov; Dembo–Zeitouni Theorem 2.3.6.
- The quantifiers of every limit were traced.
- I tried to break the intermediate inequalities numerically (§4).
- I did not read `blind_reconstruction.md` or the other roles' files, to keep the audit independent.

## 1. Verdict table

| Item | Verdict | Notes |
|---|---|---|
| (F1)–(F10) cited facts | VALID | Hypotheses match the uses. (F3): \(\int k=\pi\zeta(3)/4\) to 12 digits. (F5): \(\varepsilon_\ell e^{\ell^2/2}\le4.0445\) for \(\ell\ge3\). (F8): the maximal linear correlation of \((\Re,\Im)\hat F(z)\) and \((\Re,\Im)\hat F(w)\) is exactly \(|K|\). |
| Lemma 1 (one-site facts) | VALID | Constants: (a) \(1.913\le2\), (b) \(4.867\le5\), (c) \(2.0634\le2.07\). Numerically the bounds hold with ratio \(\le0.95\); they are asymptotically sharp in the \(\log\) term. |
| Lemma 2 (Jensen over a lattice cell) | VALID | This is gef-deviations Lemma 3.1 with a general integrand. Measurability and the countable exceptional set are handled. |
| Lemma 3 (a-priori exponential moments) | VALID | (a) is quadratic in \(\theta\) up to terms \(O(\varepsilon_\ell N)\), and extensive (\(\propto N_\ell(A)\)) for \(|\theta|\ell^2M\le\frac12\), uniformly in the set. (b) is linear in \(|\theta|\) but carries \(\varepsilon^2\log\frac1\varepsilon\), which suffices. Both signs of \(\theta\) are covered. |
| Lemma 4 (variances) | VALID | \(\frac{5\pi}2=7.854\le8\). |
| Lemma 5 (decoupling by interpolation) | VALID | The interpolation formula, the cross-block-only covariance difference, the deterministic \(1/(2\varepsilon)\) bound (no tilted negative moments), the Schur bound, uniform integrability, and the Riemann-sum limit are all correct. The real covariances have absolute sum \(|\Re K|+|\Im K|\le\sqrt2|K|\), so the stated \(2|K|\) is valid but loose. Exact two-point tests: worst ratio 0.12. |
| Lemma 6 (block geometry) | VALID | Exact cross-block integrals are 3–7% of the bound. The lattice counts hold (worst 0.86 of the bound). |
| Lemma 7 (cubic Taylor) | VALID | \(8(4/e)^3/6=4.2485\le4.3\). The adversarial search found worst ratio 0.032. |
| Hölder splitting (4.1) | VALID | Both directions; \(p/q=\delta\), \(q/p=1/\delta\), \(\delta/2\le1/q\) (sympy). The leading constant is kept: factor \(p\) above and \(1/p\) below, with \(p=1+\lambda^{1/8}\to1\). |
| (E1)–(E5), \(\eta_1,\dots,\eta_6\) | VALID | Every constant recomputed and matching. |
| (4.2), Regime I | VALID | Uniform in \(r\). The variable \(r\) enters only through the factors \(n_B\le C_1r^2/L^2\), \(N_\ell(\cdot)\le C_1r^2/\ell^2\) or \(16C_1r^2/(L\ell)\), and \(m(A_C)\le2C_1r^2w/L\), and through the conditions \(r\ge\max(r_0,L)\). Here \(r_0\) depends on \(h\) only. |
| (4.3), Regime II | VALID | Lemma 3(a) on the whole support with spacing \(\sqrt{6\log r}\), then Lemma 7 with \(a=1/(2r\ell')\) and \(\lambda<r^{-2}\le a/4\). |
| Theorem 1 | **VALID** | The two regimes cover all \(r\ge r_1\), \(0<|\lambda|\le\lambda_1\); negative \(\lambda\) is handled by \(h\to-h\). |
| Theorem 2 (S1) | **VALID** | Subsequence argument, CLT case (Curtiss and Pólya), Gärtner–Ellis at speed \(t_n^2\) with \(\lambda_n=\theta t_n/(s_hr_n)\to0\). The uniform form also follows. |
| Corollary 3 | **VALID** | Chernoff for the upper bound and exponential tilting for the lower bound; the algebra was checked with sympy. The conversion to gef-deviations units is correct (\(s_h=2\pi\sigma\|\Delta h\|_2\)). |
| Rate remark (T4) | VALID | Gives \(C_h(\lambda^{1/8}+r^{-1}\log^{3/2}r)\) for \(0<|\lambda|\le\lambda_0\), \(r\ge r_0'\). The constants are effective but astronomically large (§4.3). |
| "Answers gef-deviations Problems 7.2 and 7.4" | VALID | Problem 7.4 (\(r/\log^2r\lesssim t\ll r\)) is covered by Theorem 2, and Problem 7.2 (\(c_\pm\sim C_\pm\sim\kappa^2/(2\sigma^2\|\Delta h\|_2^2)\)) by Corollary 3. |

**Overall: VALID.** I found no fatal error and no gap that needs a fix. The remarks in §6 are editorial.

## 2. The argument as audited (for the record)

The parameters are \(\varepsilon=\lambda\), lattice spacing \(\ell=\sqrt{6\log\frac1\lambda}\), corridor width \(w=2\ell\), block side \(L=\lambda^{-1/2}\), and Hölder exponents \(p=1+\lambda^{1/8}\), \(q=p/(p-1)\).

The decomposition is \(X_r=\mathcal A+\mathcal R\):
- \(\mathcal A=\sum_kX^\varepsilon_k\) is the sum of the regularized block functionals \(\int_{Q'_k}g(\psi_\varepsilon(\hat F)+\frac\gamma2)\) over squares \(Q'_k\) of side \(L-w\) at mutual distance \(\ge w\).
- \(\mathcal R=X_C+R_B\) consists of the corridor integral \(X_C\) and the regularization error \(R_B=-\frac12\int_{\cup Q'_k}g\rho_\varepsilon(\hat F)\).

The proof then has four steps:
1. Hölder separates \(\mathcal A\) and \(\mathcal R\) at a relative cost of \(\lambda^{1/8}\).
2. \(\mathcal R\) is negligible in exponential moments at the scale \(q\lambda\) by the lattice-Jensen bounds (Lemma 3). They are extensive in the number of lattice points, \(\asymp r^2/(L\ell)\) for the corridors.
3. The blocks of \(\mathcal A\) are decoupled by Gaussian interpolation (Lemma 5) at a cost \(\lambda^2r^2\cdot\lambda^{10}\).
4. Each block cumulant generating function (CGF) is expanded to second order with a cubic remainder (Lemma 7). The means and variances are reassembled into \(\frac{\lambda^2}2V_r\) with corridor errors of relative size \(O(\lambda^{1/4}\log^{1/4}\frac1\lambda)\).

The routes forbidden in NOTE.md are all avoided:
- No cumulant bounds and no diagrams are used.
- No tilted negative moments are used, because the interpolation derivative is bounded pointwise.
- No entropy or coupling decoupling is used.
- No pointwise comparison of logarithms is made.
- Lattice-Jensen is used only for remainders, never for the main term.

## 3. Detailed checks

### 3.1 Cited facts
- **(F1)** \(\int\Delta h(z/r)\log|\hat F|\,dm=2\pi r^2n(r,h)-2r^4\int h=2\pi r^2(n-\mathbb En)\), and \(\int\Delta h=0\) removes \(\gamma/2\). This matches gef-deviations Lemma 2.2.
- **(F3)/(F4)** \(\mathrm{Cov}(\bar u(z),\bar u(w))=\frac14\mathrm{Li}_2(|K|^2)\). Also \(\mathrm{Li}_2(x)\le x\,\mathrm{Li}_2(1)\) (numerically, max ratio 1 at \(x=1\)). The formula for \(V_r\) follows by the substitution \(z=rx\), \(w=z+y\), and the dominated convergence argument is correct. My simulation confirms \(V_r/r^2\) (§4.4).
- **(F5)/(F6)**
  - The Gershgorin row sum is \(\le\sum_{m\ne0}e^{-\ell^2|m|^2/2}=\varepsilon_\ell\).
  - The density bound gives \(\mathbb E\prod f_j(V_j)\le(\nu_+/\nu_-)^N\prod\mathbb Ef_j(\sqrt{\nu_+}\zeta)\).
  - \(\log\frac{1+x}{1-x}\le3x\) holds for \(x\le0.045\).
- **(F7)** This is Talagrand, *Mean field models for spin glasses I*, Lemma 1.3.1, for \(Y_s=\sqrt sY^1+\sqrt{1-s}Y^0\) with independent \(Y^0,Y^1\). The integrand \(\prod_p(|y_p|^2+\varepsilon^2)^{\lambda w_p/2}\) and its derivatives have polynomial growth, so the lemma applies.
- **(F8)** For a circular pair, \(\mathbb EX_pX_q=\mathbb EY_pY_q=\frac12\Re K\) and \(\mathbb EY_pX_q=-\mathbb EX_pY_q=\frac12\Im K\). The normalized cross-covariance is \(|K|\) times a rotation, so both canonical correlations equal \(|K|\). Gebelein / Kolmogorov–Rozanov then gives the stated covariance bound.
- **(F9)/(F10)** The Gärtner–Ellis hypotheses hold because the limit \(\theta^2/2\) is finite everywhere and differentiable. \(\phi\le\zeta(2)x^2\) holds on \(|x|\le\frac12\) with max ratio 0.69.

### 3.2 Lemmas 1–7
- **Lemma 1.**
  - (a) \(\varepsilon^2E_1(\varepsilon^2)+\varepsilon^2(1+\log2)\) with \(E_1(1)=0.2194\) gives \(\varepsilon^2(2\log\frac1\varepsilon+1.913)\).
  - (b) \(\varepsilon^2(1+\log^22+2\log2+2)=4.867\varepsilon^2\).
  - (c) \(-0.875+0.11+2\sqrt2=2.0634\). The split at \(X=a\) and the bound \(e^{-a}\le1-0.875a\) for \(a\le\frac14\) are correct.
  - (d) The bound is attained at \(|x|=\varepsilon\).
  - (e) is correct.
  - Asymptotics: the true \(c_\varepsilon=\varepsilon^2(2\log\frac1\varepsilon+1-\gamma)+o(\varepsilon^2)\), so the bound in (a) has room \(1.58\varepsilon^2\). In (c) the true value at \(a=10^{-9}\) is \(a(\frac12\log\frac1a+0.90)\), against the constant \(2.07\).
- **Lemma 2.** The proof is correct.
- **Lemma 3.**
  - (a) The per-site factor is \(e^{\phi(\beta_j/2)}\nu_+^{\beta_j/2}\) with \(|\beta_j|\le\frac12\), so \(\phi(\beta_j/2)\le\frac{\zeta(2)}4\beta_j^2\). The constant term \(3\varepsilon_\ell N\) is \(O(\lambda^3r^2/\ell^2)=o(\lambda^2r^2)\); this is the reason for \(\ell^2=6\log\frac1\lambda\) (constructor §7.4).
  - (b) Convexity of \(b\mapsto\log\mathbb Ee^{b\rho}\) on \([0,\frac12]\), with \(a=\varepsilon^2/\nu_+\le\frac14<e^{-1}\) and monotonicity of \(a\log\frac1a\), gives \(2b\varepsilon^2(\log\frac1\varepsilon+2.07)\). For \(b_j\le0\) the factor is \(\le1\).
  - The answer to the task's question ("quadratic in \(\lambda\) and extensive in area, uniformly?") is yes: for (a) without restriction, and for (b) in the form needed, since \(|\theta|\varepsilon^2\log\frac1\varepsilon=O(q\lambda^3\log\frac1\lambda)\).
- **Lemma 4.**
  - (a) is (F3).
  - (b) \(\frac14\cdot5\varepsilon^2\cdot2\pi\).
  - (c) \(R^\varepsilon_f=-\frac12\int f\rho_\varepsilon\), so \(\mathbb ER=-\frac{c_\varepsilon}2\int f\) and \(m_k=+\frac{c_\varepsilon}2\int_{Q'_k}g\). The signs are correct.
- **Lemma 5.** Each item asked for in the task:
  - *Interpolation formula*: (F7) with \(Y^0\) built from independent copies per block; \(C^1-C^0\) is supported on cross-block coordinate pairs.
  - *Derivatives*: the constructor uses real coordinates rather than Wirtinger derivatives, which is equivalent. For \(p\ne q\), \(\partial_a\partial_bf=f\lambda^2w_pw_q\partial_a\psi_\varepsilon(y_p)\partial_b\psi_\varepsilon(y_q)\) contains no second derivative of \(\psi_\varepsilon\), and \(|\partial\psi_\varepsilon|\le1/(2\varepsilon)\) pointwise.
  - *Tilted expectations*: since \(f>0\), \(|\mathbb E\partial_a\partial_bf(Y_s)|\le\frac{\lambda^2|w_pw_q|}{4\varepsilon^2}\mathbb Ef(Y_s)\). Dividing by \(\mathbb Ef(Y_s)\) bounds \(\frac d{ds}\log\mathbb Ef(Y_s)\) with no moment of the tilted law at all. This is exactly what avoids the NOTE's forbidden route.
  - *The constant*: per unordered pair the true factor is \((|\Re K|+|\Im K|)\frac{\lambda^2|w_pw_q|}{4\varepsilon^2}\le\sqrt2|K|\cdots\). The constructor's \(2|K|\cdot\frac{\lambda^2|w_pw_q|}{4\varepsilon^2}\), summed over ordered pairs, is larger, hence valid.
  - *Discretization*: the centre-to-corner distance of a cell is \(\eta/\sqrt2<\eta\), so the Schur domination by \(\int e^{-(|y|-\eta)_+^2/2}=\pi\eta^2+2\pi(1+\eta\sqrt{\pi/2})\le9\) at \(\eta\le0.3\) is right (8.93).
  - *Uniform integrability*: \(\mathbb E\exp(b\sum a_p|\hat F(z_p)|^2)=\prod(1-b\mu_j)^{-1}\le e^{2b\,m}\) for \(b\le\frac1{16}\), uniformly in \(\eta\). Only the endpoints \(s=0,1\) are passed to the limit, so no uniform integrability along the path is needed.
  - The Riemann sums of the right side converge to \(\sum_{k\ne k'}\iint|f_kf_{k'}|e^{-|z-w|^2/2}\le M^2I\).
- **Lemma 6.**
  - The segment argument gives \(|z-w'|\ge d(z)+\frac w2\).
  - The distribution of \(d\) on \(Q'_k\) has density \(4(L-2x)\le4L\).
  - The Mills ratio bound is used correctly.
  - The frame and inner-square counts are correct for \(\ell\le L\).
- **Lemma 7.**
  - \(|\Lambda'''|\le8\mathbb E_\mu|Y|^3\).
  - \(\sup x^3e^{-3ax/4}=(4/(ae))^3\).
  - \(\mathbb Ee^{\mu Y}\ge c^{-1/4}\) by Jensen twice, using \(|\mu|\le a/4\).
  - Lagrange's form of the remainder applies.

### 3.3 §4, Regime I
- **Parameters and (V1)–(V5).** All left sides tend to 0. For the test function of §4.3 (normalized to \(G=1\)) they hold for every \(\lambda\le\lambda_0=5.6\cdot10^{-5}\); (V4) is the binding condition. Also \(\varepsilon_\ell\le4.05\lambda^3\) and \(e^{-w^2/2}=\lambda^{12}\).
- **(4.1).** The upper inequality is Hölder for \(\mathcal A+\mathcal R\). The lower one is Hölder applied to \(e^{\mu\mathcal A}=e^{\mu X_r}e^{-\mu\mathcal R}\) with \(\mu=\lambda/p\). All exponential moments involved are finite by Lemma 3, at \(|\theta|\le2q\lambda\) with \((V1)\).
- **The Hölder step keeps the leading constant.** The main terms carry \(p\) and \(1/p\), and \(p\to1\). The price is that \(\mathcal R\) is tested at \(q\lambda\approx\lambda^{7/8}\). By Lemma 3 this costs \(\frac1q\cdot N\cdot\zeta(2)q^2\lambda^2\ell^4G^2\propto q\lambda^{1/2}\ell^3\cdot\lambda^2r^2\), which is \(\eta_1=O(\lambda^{3/8}\log^{3/2}\frac1\lambda)\to0\). In the lower bound, \(\delta\log\mathbb Ee^{-(\lambda/\delta)\mathcal R}\) uses \(2\lambda/\delta\le2q\lambda\) and \(\delta/2=1/(2(q-1))\le1/q\) (sympy).
- **(E1).** All three terms of \(\eta_1\) and both terms of \(\eta_2\) recomputed. In \(\eta_2\) the factor \(q\) cancels.
- **(E2).** \(\frac1p\cdot\frac{p^2\lambda^2G^2}{4\lambda^2}\cdot\frac{8\pi C_1r^2\lambda^{12}}{Lw}\le\lambda^2r^2\cdot4\pi G^2C_1\lambda^{10}/(Lw)\).
- **(E3).**
  - With \(2a=1/(L\ell)\), Lemma 3(a) gives \(12\varepsilon_\ell L^2/\ell^2+\zeta(2)G^2+2\varepsilon_\ell LG/\ell\) and Lemma 3(b) gives \(12\varepsilon_\ell L^2/\ell^2+4LG\lambda^2(\log\frac1\lambda+2.1)/\ell\). Hence \(c_4=2e^{(\zeta(2)G^2+1)/2}\).
  - The condition \(|\mu|\le2\lambda\le a/4\) is (V4).
  - The sum \(4.3\cdot4\cdot8\cdot C_1c_4^{5/4}\lambda^{1/2}\ell^3=137.6\,C_1c_4^{5/4}\lambda^{1/2}\ell^3\) matches \(\eta_4\) (stated as 138).
- **(E4).** \(\sum m_k=-\frac{c_\varepsilon}2\int_{A_C}g\) uses \(\int g=r^2\int\Delta h=0\). This is correct for compactly supported \(C^2\) functions \(h\).
- **(E5).**
  - \(|V_r-\mathrm{Var}X_{\mathcal B}|\) is controlled by the corridor variance.
  - The off-diagonal block covariances use \(k\le\frac{\pi^2}{24}e^{-|y|^2}\) together with Lemma 6.
  - \(|v_k-\mathrm{Var}X_k|\le2\sqrt{8}\sigma_X\lambda G^2L^2+8\lambda^2G^2L^2\), with \(2\sqrt8=5.66\le6\).
- **Assembly.** Upper and lower bounds re-derived; dividing by \(\frac{\lambda^2}2V_r\ge\frac{\lambda^2}4s_h^2r^2\) gives (4.2) with the factor \(8/s_h^2\).
- **Corridors and boundary blocks** (task question).
  - Every square \(Q_k\) meeting \(D(0,R_0r)\) is a full block. Where it sticks out of the support, \(g=0\), and Lemma 5 allows any continuous \(f_k\) with \(|f_k|\le M\), so boundary blocks need no special treatment.
  - The corridors \(A_C\) (frames of all blocks, including those parts outside the support) enter only through \(X_C\) (Lemma 3(a) with \(N_\ell(A_C)\le16C_1r^2/(L\ell)\)), through \(\sum m_k\) (E4), and through the variance comparison (E5).
  - Their relative weight is \(w/L=2\ell\lambda^{1/2}\to0\), independently of \(r\).
- **Uniformity in r** (task question and constructor's §7.1). Traced every occurrence of \(r\); it enters only as described in the verdict table. **(4.2) holds uniformly in \(r\ge\max(r_0,\lambda^{-1/2})\).**

### 3.4 Regime II, conclusion, rate
- In (4.3): \(N\le C_1r^2/\ell'^2\) (since \(\ell'\le r\)), \(\mathbb Ee^{\pm X_r/(2r\ell')}\le(\mathbb Ee^{\pm X_r/(r\ell')})^{1/2}\), and the constants \(c_5\) and \(4.3\cdot8\cdot4=137.6\) are right.
- The conditions defining \(r_0'\) hold at every tested \(r\in\{10^2,10^3,10^4,10^6,10^8,10^{10}\}\) for the test function.
- The split \(r\ge\lambda^{-1/2}\) versus \(r<\lambda^{-1/2}\) covers everything, and the conclusion of §4.3 follows.
- The rate remark: in Regime I every \(\eta_i\le C\lambda^{1/8}\) for \(\lambda\le\lambda_0\), and in Regime II, \(\lambda r\ell'^3<r^{-1}(6\log r)^{3/2}\).

### 3.5 §5, Theorem 2
- **Case \(t_\infty<\infty\).** Theorem 1 at \(\lambda=\theta/(s_hr)\to0\) gives \(\log\mathbb Ee^{\theta Z_r}\to\theta^2/2\) for every \(\theta\). Then Curtiss, then Pólya, then \(\log\mathbb P-\log\bar\Phi\to0\) with \(|\log\bar\Phi(t_n)|\ge\log2\). This includes \(t_n\to0\).
- **Case \(t_\infty=\infty\).** Speed \(t_n^2\) and \(\lambda_n=\theta t_n/(s_hr_n)\to0\), which is exactly where \(t/r\to0\) is used. Theorem 1 needs no relation between \(\lambda_n\) and \(r_n\). Gärtner–Ellis applies (with \(\Lambda(\theta)=\theta^2/2\)). The closed-set upper bound and open-set lower bound for \([1,\infty)\) and \((1,\infty)\) both give \(-\frac12\).
- **Subsequence argument and uniform form.** Both are correct. A counterexample sequence \(t_n\le r_n/n\) with \(r_n\ge n\) would contradict the subsequence statement.
- **Both tails.** These follow by \(h\to-h\), since \(s_h\), \(G\), \(R_0\), \(V_r\), \(\lambda_0\) and \(r_0'\) are invariant (stated at the start of §4).

### 3.6 §6, Corollary 3
- **Upper bound for the probability.** Chernoff at \(\lambda=\kappa/s_h\le\lambda_1\).
- **Lower bound.** Tilting with \(\tau=4\sqrt{\eta'}\), as checked by sympy:
  - \(E_1=-\frac{\tau^2}2+\frac{\eta'}2(1+(1+\tau)^2)\le-\frac{\tau^2}2+\frac52\eta'=-\frac{11}2\eta'\).
  - \(E_2=-\frac32\tau^2+\frac{\eta'}2((1+2\tau)^2+(1+\tau)^2)\le-\frac{35}2\eta'\).
  - \(E_3=\frac12+3\tau+\frac52\tau^2+\frac{\eta'}2(1+\tau)^2\le\frac12+12\sqrt{\eta'}+42\eta'\).
  - All three hold on \(\tau\le4\sqrt{3\cdot10^{-4}}\).
- **The tilted law.** \(\mathbb Q\{a<X\le b\}\ge\frac12\) for large \(r\) at fixed \(\kappa\) and \(\eta'\). The condition \((1+2\tau)\kappa\le s_h\lambda_1\) keeps \(\lambda\pm\mu\) in the range of (6.1).
- **Units.**
  - \(\sigma_X^2=4\pi^2\sigma^2\) gives \(s_h=2\pi\sigma\|\Delta h\|_2\) and \(Z_r=r\bar n/(\sigma\|\Delta h\|_2)\).
  - Hence \(c^{\rm gd}_\pm(\kappa)=c_\pm(\kappa/(\sigma\|\Delta h\|_2))\sim\kappa^2/(2\sigma^2\|\Delta h\|_2^2)=8\pi\kappa^2/(\zeta(3)\|\Delta h\|_2^2)\).
  - This is Problem 7.2 of gef-deviations (TeX l. 738–740), answered affirmatively.
- **Consistency with gef-deviations.** I checked Theorem 1.1(a)–(c), Theorem 1.3, Corollary 1.4 and Remark 3.8 there. The small-\(\kappa\) asymptotic \(\kappa^2/2\) is compatible with \(c_h\kappa^2/\log(e/\kappa)\le c_\pm\le C_\pm\le C_h\kappa^2\), and with the failure at large \(K\) (\(4K\sigma\|\Delta h\|_2/A_+<K^2/2\)). There is no contradiction.

### 3.7 The constructor's §7 "points for the auditor"
1. **Uniformity in r.** Confirmed (§3.3).
2. **Regularization before decoupling.** Confirmed. The interpolation derivative is bounded by \(1/(4\varepsilon^2)\) pointwise. The price is \(e^{-w^2/2}/\varepsilon^2=\lambda^{10}\), and the regularization error has relative size \(\lambda\log\frac1\lambda\) (in \(\eta_2\)).
3. **Signs in Lemma 3.** Both signs of \(\theta\) are proved.
4. **(F6) for many points.** The cost \(3\varepsilon_\ell N\lesssim12\lambda^3r^2/\ell^2\) appears as the terms \(12.15\lambda^{3/2}/\ell\) in \(\eta_1\) and \(6.1\lambda/\ell^2\) in \(\eta_2\).
5. **Discretization in Lemma 5.** Confirmed (§3.2).
6. **Mean shift.** Confirmed: it is a corridor integral, \(\eta_5=O(\lambda^{3/2}\log^{3/2}\frac1\lambda)\).
7. **Where Tsirelson loses \(\log^2r\).** This is a plausible explanation and is not needed for correctness.
8. **Cumulant bounds and complex analyticity.** These are not proved and not needed. The result is real-\(\lambda\) only, which suffices for Gärtner–Ellis and for tilting.
9. **Literature.** Done here (§5).

### 3.8 What I tried in order to break it
- **Hidden \(r\)-dependence.** None found: there is no \(\log r\) in Regime I, no dependence of \(\lambda_0\) on \(r\), and \(r_0\) and \(r_0'\) depend on \(h\) only.
- **Exponent blow-up in Hölder.**
  - \(q\sim\lambda^{-1/8}\) is admissible in Lemma 3 by (V1).
  - The lower-bound exponent \(-\lambda/\delta=-\lambda^{7/8}\) is admissible too.
  - The corridor term \(\eta_1\propto q\) still tends to 0.
  - An exponent \(\delta=\lambda^{\alpha}\) works for \(0<\alpha<\frac12\), since \(\eta_1\propto\lambda^{1/2-\alpha}\ell^3\); the constructor's \(\frac18\) is not optimized, as stated.
- **The constant \(c_4^{5/4}=e^{O(G^2)}\) in Lemma 7.** Harmless. The ratio in Theorem 1 for \(ch\) at \(\lambda\) equals that for \(h\) at \(c\lambda\), so one may take \(G=1\).
- **Lemma 5 outside its stated range.** The interpolation bound holds for arbitrary real weights; only uniform integrability uses \(|\lambda|M\le\frac1{16}\). The exact two-point stress tests at \(|\lambda w|=4\), with \(\varepsilon\) from 2 down to 0.01 and \(|K|\) up to 0.99, found no violation (§4.2).
- **Lemma 7 on adversarial discrete laws.** Including near-degenerate two-point laws with tiny weights: worst ratio 0.03.
- **Degenerate cases.** For \(h\) with small \(s_h\) relative to \(G\), the constants worsen polynomially and nothing breaks. For \(\lambda\) between \(r^{-2}\) and \(r^{-1}\), where the CLT holds, Regime I applies with \(r\ge\lambda^{-1/2}\). For \(t_n\to0\), see the CLT case.
- **Measure theory.**
  - Joint measurability in Lemma 2 follows from the continuity of \(\hat F\).
  - The exceptional set of \(y\) is countable, because the zeros are countable.
  - The integrals converge absolutely a.s.
  - The Riemann sums converge a.s., because \(f_k\psi_\varepsilon(\hat F)\) is continuous for \(\varepsilon>0\).
- **Sanity check against a Gaussian model.** If \(\bar u\) were replaced by a Gaussian field with covariance \(k\), Theorem 1 would be an identity. The proof's structure (remainders that are extensive in \(r^2\) with coefficients \(o_\lambda(1)\)) is consistent with this.

## 4. Independent numerics (evidence only; `code_audit/`, single-threaded, outputs in `*.out`)

### 4.1 `check_lemmas.py`: constants, Lemma 6, Lemma 7
- **Lemma 1.** Worst ratio of the true value to the bound over \(\varepsilon\in[10^{-6},\frac12]\) and \(a\in[10^{-9},\frac14]\): (a) 0.947, (b) 0.658, (c) 0.906. All are \(\le1\), and the ratios in (a) and (c) tend to 1 slowly as \(\varepsilon,a\to0\) because the logarithmic terms are sharp.
- **Constants.**
  - \(\varepsilon_\ell e^{\ell^2/2}\): 4.0444 at \(\ell=3\), 4.0001 at \(\ell=5\).
  - \(\max\phi/(\zeta(2)x^2)=0.690\).
  - The Schur integral is 8.93 at \(\eta=0.3\).
  - \(\int k=0.944093284041=\pi\zeta(3)/4\).
- **Lemma 7.** Over 20000 random discrete laws times 8 values of \(\mu\), \(\max\) error/bound \(=0.032\); over the two-point family \(\{0,x\}\), 0.026.
- **Lemma 6.** Exact cross-block integrals, using the factorization of the Gaussian kernel over coordinates and closed forms via erf: ratio 0.030–0.073 for \((L,w)\in\{(4,2),(8,3),(10,4),(6,1),(20,6)\}\). The lattice counts reach at most 0.856 of the bounds over 400 random \((L,w,\ell)\) times 169 translates.

### 4.2 `lemma5_check.py`: the decoupling inequality
- **Two points, exact.** \((|V_p|^2,|V_q|^2)\) has the Kibble bivariate exponential law, so I used 2D quadrature in log coordinates; the total mass is 1 to 10 digits.
  - Grid: \(\rho\in\{0.05,0.3,0.6,0.9,0.99\}\), \(\varepsilon\in\{2,1,0.5,0.3,0.1,0.01\}\), and weights \((\lambda w_p,\lambda w_q)\) up to \(\pm4\), that is, 64 times outside the lemma's range.
  - \(\max|{\rm gap}|/{\rm RHS}=0.119\) for the constructor's right side and \(0.238\) for the sharp \((|\Re K|+|\Im K|)\) version.
  - The gap has the sign of \(w_pw_q\): positive for same-sign weights and negative for opposite-sign weights, as positive association of \(|V_p|^2,|V_q|^2\) predicts. For example, \(-0.288\) against a bound of \(4500\) at \(\rho=0.9\), \(\varepsilon=0.01\), \(\lambda w=(1,-1)\).
- **Two GEF blocks, Monte Carlo.** Side 2, \(4\times4\) points each, \(\lambda M=\frac1{16}\), \(4\cdot10^5\) samples with common random numbers.
  - The gap matches \(\lambda^2\mathrm{Cov}(T_1,T_2)\): \(3.38\cdot10^{-4}\) vs \(3.40\cdot10^{-4}\) at separation 0.25 and \(\varepsilon=0.5\).
  - The gap is at most 2.1% of the Lemma 5 bound.

### 4.3 `eta_budget.py`: the explicit error budget, and sympy
- **Test function.** \(h=(1-|z|^2)_+^3/12\), so \(\Delta h=(1-s)(3s-1)\), \(G=1\), \(\|\Delta h\|_2^2=2\pi/15\), \(s_h^2=0.3955\), \(R_0=1.01\), \(C_1=18.46\), \(c_4=7.51\), \(c_5=147\).
- **\(r_0\) and \(\lambda_0\).**
  - \(V_r/r^2\) (exact quadrature) is 0.139, 0.232, 0.319, 0.373 at \(r=2,3,5,10\), giving \(V_r\ge\frac12s_h^2r^2\) from \(r\approx3\).
  - \(\lambda_0=5.6\cdot10^{-5}\).
- **\(\eta_I(\lambda)\).** 1.75 at \(10^{-20}\), 0.030 at \(10^{-25}\), \(7.3\cdot10^{-4}\) at \(10^{-30}\), and \(\approx\lambda^{1/8}\) below \(10^{-40}\). It is dominated by the corridor term \(\eta_1\) and the Hölder loss.
- **\(\eta_{II}(r)\).** 2.07 at \(r=10^8\) and 0.029 at \(r=10^{10}\).
- So the written constants certify 3% accuracy only for \(\lambda\le10^{-25}\) and \(r\ge10^{10}\). This is effective but astronomically small. No claim of the constructor depends on these values: Theorems 1 and 2 and Corollary 3 are qualitative.
- **sympy.** The Hölder identities hold. \(E_1,E_2,E_3\) expand as in §3.6. The bounds at \(\tau=4\sqrt{\eta'}\) give \(-\frac{11}2\eta'\) and \(-\frac{35}2\eta'\). The unit conversion is correct.

### 4.4 `gef_sim.py`: direct simulation of \(X_r\) for the same \(h\)
Setup: truncated Taylor series and the midpoint rule with spacing 0.1. \(N=10^5\) samples at \(r=2,3\); \(4\cdot10^4\) at \(r=5\); \(3\cdot10^4\) at \(r=8\); \(1.2\cdot10^4\) at \(r=10\).

| \(r\) | \(\mathrm{Var}/r^2\) (exact \(V_r/r^2\)) | \(\kappa_3/r^2\) | ratio \(\Lambda/(\frac{\lambda^2}2\mathrm{Var})\) at \(\lambda=0.1\) |
|---|---|---|---|
| 2 | 0.1388 (0.1388) | 0.021 | 1.0049 |
| 3 | 0.2333 (0.2324) | 0.072 | 1.0105 |
| 5 | 0.3188 (0.3190) | 0.167 | 1.0183 |
| 8 | 0.3652 (n/a) | 0.255 ± 0.020 | 1.0249 |
| 10 | 0.3667 ± 0.005 (0.3726) | 0.257 ± 0.056 | 1.0263 |

- \(\kappa_3/r^2\) saturates, so the third cumulant is extensive.
- The ratio minus 1 tracks \(\lambda\kappa_3/(3\mathrm{Var})\) and saturates in \(r\) at fixed \(\lambda\).
- This is consistent with a linear response that is uniform in \(r\) with an \(O(\lambda)\) error. It cannot test the asymptotic regime.

## 5. Literature (P067-Q7, 2019–2026, and the interpolation technique)

**Sources read in full text (in the repository):**
- The Nazarov–Sodin ICM 2010 survey (`data/src/P067`, Theorem 1.4 and the question).
- Nazarov–Sodin, *Fluctuations in random complex zeroes* (IMRN 2011, arXiv:1003.4251, `data/src/P064`). It contains the covariance lemma; its almost-independence theorem is a coupling; Bernstein blocks are used only for the CLT.
- `paper/gef-deviations`, the project's own paper, which lists the question as its open Problem 7.4.

**Sources checked at the level of title, abstract, and the statements quoted in the above** (arXiv API or OpenAlex):
- Tsirelson, arXiv:0801.1050, and *Linear response and moderate deviations: hierarchical approach* I–V (V = arXiv:1909.03238, the source of the \(\log^2r\) condition, as quoted in NOTE.md and in gef-deviations §1.3).
- Sodin–Tsirelson I–III (math/0210090, math/0309449, math/0312258).
- Nazarov–Sodin–Volberg, JLM law (0707.3863).
- Nazarov–Sodin, strong clustering (1005.4113).
- Ghosh–Nishry (1609.00084 and 1810.03268).
- Nishry–Wennman (2009.08774).
- Buckley–Nishry–Peled–Sodin (1602.03076).
- Kiro–Nishry (1811.10053, rigidity; 1911.13051, variance of zero counts for Gaussian Taylor series).
- Buckley–Nishry (2104.12598, non-normal limits on the disc).
- Feldheim (2012–13, translation-invariant GAFs).
- Ghosh–Lebowitz, hyperuniformity survey (2017).
- Feldheim–Haimi–Koliander–Romero (2406.20003, 2024): their "moderate deviations" for spectrogram zero counts is a concentration statement, not the sharp Gaussian constant.
- Zhu–Guo (2610.23697, 2026): sum rules for truncated correlations, not deviations.
- None of these addresses the Gaussian MDP for smooth statistics at \(r/\log^2r\lesssim t\ll r\).

**Searches:**
- arXiv API, sorted by date, for these queries: "random complex zeroes"; "Gaussian entire function" with moderate; "smooth linear statistics"; Tsirelson with zeroes; "Gaussian analytic function" with deviations; "moderate deviations" with zeros and Gaussian; "linear statistics" with "Gaussian entire"; "Gaussian interpolation" with zeros.
- OpenAlex citers of the ICM survey (W2158396684; filters "deviation", "moderate", "large deviations"; 16 hits).
- OpenAlex citers of Tsirelson's papers. The only post-2019 citers are Nazarov–Sodin-related, a 2017 increment-of-argument paper, a 2025 lecture-notes chapter, and unrelated works.

**Findings:**
- **P067-Q7 itself:** no work found that removes \(\log^2r\) from Tsirelson's theorem, proves the MDP under \(t/r\to0\), or proves \(c_\pm(\kappa)\sim\kappa^2/(2\sigma^2\|\Delta h\|_2^2)\). The most recent statement of the question as open is gef-deviations (Problem 7.4). Verdict: **NEW AS FAR AS WE CAN TELL**, for Theorems 1 and 2 and Corollary 3.
- **Gaussian interpolation decoupling for \(\log|\hat F|\): PARTLY KNOWN.**
  - The technique is classical: Slepian and Kahane (1986); the smart path of Guerra and Talagrand.
  - Interpolation-based quasi-independence for smooth Gaussian fields is known for nodal sets: Piterbarg's formula as used by Beffara–Gayet (2017), and Rivera–Vanneuville (2019).
  - In the GEF literature, decoupling is done by the Nazarov–Sodin–Volberg / Nazarov–Sodin almost-independence coupling, or by the cumulant/diagram method (Sodin–Tsirelson).
  - I found no prior application of interpolation to exponential moments of a regularized \(\log|\hat F|\), with the \(1/\varepsilon^2\) loss paid for by the Gaussian decay across corridors. That application appears new.
- **Lemma 3** (lattice Jensen plus the density bound) is gef-deviations Lemmas 3.1–3.4 with logarithmic spacing: KNOWN ingredients, new bookkeeping.

## 6. Fixes

**Required fixes: none.** The proofs are complete as written.

Optional editorial remarks, none affecting correctness:
1. **Lemma 5 proof.** "absolute sum \(\le2|K|\)" can be sharpened to \(|\Re K|+|\Im K|\le\sqrt2|K|\). This improves \(\eta_3\) by \(\sqrt2\), which is irrelevant.
2. **§4 parameters.** State explicitly that any Hölder exponent \(\delta=\lambda^\alpha\) with \(0<\alpha<\frac12\) works (\(\eta_1\propto\lambda^{1/2-\alpha}\ell^3\)), so \(\frac18\) is a choice, not a constraint. The rate remark's explanation is slightly off: balancing \(\delta\) against \(\eta_1\) gives \(\alpha=\frac14\), not \(\frac18\), and then a rate \(O(\lambda^{1/4}\log^{3/2}\frac1\lambda)\) in Regime I (\(\eta_6\) is also \(O(\lambda^{1/4}\log^{1/4})\)). The remark already says "not optimized", so this is not an error. Note also the scale covariance (\(h\to ch\), \(\lambda\to\lambda/c\)), which explains why \(c_4=e^{O(G^2)}\) is harmless.
3. **Rate remark (T4).** Add that the constants are effective but huge. For \(h=(1-|z|^2)_+^3/12\) the written budget gives 3% accuracy only for \(\lambda\le10^{-25}\) and \(r\ge10^{10}\) (§4.3). This prevents a reader from taking T4 as a practical bound.
4. **(V1)–(V5) rates.** The first term of (V5) is \(O(\lambda^2/\log\frac1\lambda)\); the stated \(O(\lambda^{3/2}\log^{1/2})\) refers to the second term. This is cosmetic.
5. **§7.9 and the claim tags.** Replace "literature check pending" by a pointer to this audit (§5). Keep "audit pending" until the blind reconstruction is in, as `ROLES.md` requires both verdicts.

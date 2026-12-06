# Hostile audit (with literature duty) — target gef-normality, `constructor_A.md`

- Role: hostile auditor (`targets/ROLES.md`), plus the literature duty. Date: 2026-12-06.
- Version audited: `targets/gef-normality/constructor_A.md` as in the working tree on 2026-12-06 (660 lines, 60 858 bytes), with
  `code_A/kappa4_check.py` and `code_A/kappa4_check.out`. Line numbers below ("l.") refer to that file unless a source is named.
- Sources checked: P064 (`data/src/P064/main.tex`), P063 (`data/src/P063/main.tex`), Sodin–Tsirelson Part I (arXiv math/0210090),
  Krishnapur–Yogeshwaran (arXiv 2411.08848v2), Zhu–Guo (arXiv 2610.23697v2). Third-party sources and audit scripts were kept in /tmp.
- The task restricted writing to this file, so it stands in for the append to `AUDIT.md` prescribed by ROLES.md.

## 0. Verdicts

| Claim (constructor_A section) | Verdict | Reason in one line |
|---|---|---|
| **Lemma M** (M1–M6, §1) | **VALID** | Both flagged weak points hold (§1, §2 below). The other steps check line by line (§3). |
| **Splitting lemma + Theorem C**, $0\le\alpha\le1$ (§2.1–2.2) | **VALID** | The exponents, constants and the $\alpha=0$ case all check (§4). |
| **Cor C2**: Q2 YES for $0<\alpha\le1$; $\alpha=0$ (bounded $h$, $\sigma\to\infty$); sharpness | **VALID** | The method of moments is applied correctly. Sharpness is NS Prop. [thm-abnormal]. |
| **Lemma C4, Prop C3 ($W^2_2$), Cor C1** (Q1 YES) | **VALID** | §5, §6. |
| **Theorem L** (reading (L), $\epsilon=0$) | **VALID** | Janson's theorem is applied correctly; only orders $>p$ are needed. |
| **Theorem wL** (reading (wL)) | **VALID** | §5. |
| **Prop S** (sharpness of wL) | **VALID** | §7. |
| **Theorem Z** (reading (Z) is false) | **VALID** | The parameter constraints are consistent and all of Lemmas Z1–Z5 check. The verdict concerns reading (Z) as fixed in NOTE §2; see the caveat in §8.5. |
| **N** (numerics, §5) | reproduced exactly | Evidence only; not used in any proof. |

**I found no fatal error, and no fix is needed for correctness.** Five optional editorial suggestions are in §9.
**Literature** (§10): Q1, Q2 (including $\alpha=0$), Q3 in readings (L), (wL) and (Z), and Lemma M are all NEW AS FAR AS WE CAN TELL. Two
sub-results are KNOWN or near-known: the $W^2_2$ part of Q1 (Sodin–Tsirelson plus the NS footnote), and the zeros-only case $g=0$ of Lemma M
(a minor variant of P063 Claim 4.4). Under ROLES.md, the [proved] tags still need a blind reconstruction before promotion.

---

## 1. Weak point (a): weighted Kac–Rice with logarithmic weights (M1, l. 142–188)

1. **Cited theorem.** [AW] Thm 6.4 is quoted with hypotheses at l. 82–92. I could not consult the book. The quoted statement is the
   standard Rice formula for weighted roots, and the same identity follows from other standard formulations (e.g. the expectation
   meta-theorem with marks, Adler–Taylor, *Random Fields and Geometry*, Springer 2007, Ch. 11). The proof therefore does not hinge on
   this one citation.
2. **Hypotheses of the application** (Step 1, l. 150–158). All verified:
   - $U_m$ is open and $d=2m$.
   - (iii) holds by Hermite interpolation (l. 120–122): functionals that annihilate all monomials vanish.
   - $\det Z'(t)=\prod_l|F'(t_l)|^2$. This is the real Jacobian of a holomorphic map, block diagonal in $t$.
   - (iv) follows from [S]. I re-derived the Bulinskaya argument (l. 93–98): $|F'(t_c)|\le M\delta$ and $|F(t_c)|\le M\delta^2$ by Taylor
     expansion on $E_M$. The bounded density gives probability $\le CM^4\delta^6$ per disc, and summing over $O(\delta^{-2})$ discs gives
     $O(M^4\delta^4)\to0$.
   - The weight $g(t,y)=\Phi(t)\prod_iG_{M,i}(y_i)$ is bounded and continuous, because $G_{M,i}\equiv-M$ in a neighbourhood of $w=0$.
   - $Y^t(i)=F(x_i)$ is continuous and jointly Gaussian with $Z$.
3. **Removing the truncation** (Step 2, l. 162–172).
   - *Left side.* Since $|\mathrm{clamp}_M(u)|\le|u|$, the integrand is dominated by $\|\Phi\|_\infty N(K)^m\prod|\bar U(x_i)|$. This is
     integrable by Hölder: $\mathbb EN(K)^{2m}<\infty$ because $\rho_k\le C_k$ (P063 Thm 1.3), and $\bar U(x_i)\overset d=\log|\zeta|+\gamma/2$
     has all moments.
   - *Right side.* For $t_l\notin\{x_i\}$ the conditional law of $F(x_i)$ is nondegenerate (M3 Step 2), so the clamp converges
     conditionally a.s. The conditional dominating function is controlled by $\nu(x;t)\le K_{j,m}\mathcal N(x;t)$.
   - For fixed distinct $x$, the only singularities in $t$ are factors $\log^-|x_i-t_l|$. Products of such factors in one variable $t_l$,
     singular at distinct points $x_i$, are locally integrable.
   - There is no circularity: M3 uses only Gaussian regression, [KR], [ρ], [H] and the Fock-space RKHS, never M1 or M2.
4. **Extension to bounded Borel test functions** (Step 3). The two sides are locally finite signed Radon measures on $U_m$ that agree on
   $C_c(U_m)$, so they are equal (Riesz uniqueness). The diagonals and the sets $\{t_l=x_i\}$ are Lebesgue-null and a.s. carry no zeros.
   Correct.
5. **Integration in $x$** (Step 4). Fubini is justified by $\mathbb E[N(K)^m\int\prod|g_i||\bar U|]<\infty$. Correct.
6. **Independent test of M1 at $(j,m)=(1,1)$.** I derived a closed form by Gaussian regression, with $r=|x-z|$:
   - Given $F(z)=0$: $\operatorname{Var}F^*(x)=1-e^{-r^2}$. After normalization, $\operatorname{Var}F'(z)=1$ and the squared covariance is $r^2$.
   - For a jointly proper Gaussian pair, $\mathbb E[|B|^2(\log|A|+\gamma/2)]=\tfrac b2\log a+\tfrac{|c|^2}{2a}$.
   - Together these give $\mu(x;z)=\frac1{2\pi}\big[\log(1-e^{-r^2})+\frac{r^2}{e^{r^2}-1}\big]$.

   M1 combined with [EK] predicts $\frac1{2\pi}\Delta_x\mu=\rho_2(x,z)-\pi^{-2}$ for $x\ne z$, plus a point mass $\frac1\pi\delta$. So the
   coefficient of $\log r$ as $r\to0$ must equal $\rho_1=1/\pi$. I computed $\rho_2$ independently from the Kac–Rice permanent/determinant
   formula. Results:
   - Agreement to 40 digits at $r=0.3,0.7,1,1.5,2,3$.
   - Log coefficient $0.3183098862=1/\pi$.
   - A Monte Carlo of the conditional law ($4\cdot10^6$ samples) gives $\mu(0.8)=-0.00568$, against $-0.00563$ from the closed form.

   This also shows the $\log$ singularity of $\mu$ is real, so a log majorant such as $\mathcal N$ is unavoidable, and that it is integrable.

**Conclusion (a): no gap.**

## 2. Weak point (b): P063 Claim 3.3 applied to mixed configurations (M4, l. 243–275)

- **Exact statement** (P063 [claim-key], l. 893–909). There is $\Delta=\Delta(k)$ such that the following holds.
  - Let $z_1,\dots,z_k\in\mathbb C$ be any points (distinctness is not assumed), and let $\{1,\dots,k\}=I\sqcup J$ with both parts
    non-empty and $d(Z_I,Z_J)\ge\Delta$.
  - Then for **any** functionals $L^If=\sum_{i\in I}[\alpha_if(z_i)+\beta_if'(z_i)]$ and $L^J$ of the same form,
    $|\mathbb E\,L^IF\,\overline{L^JF}|\le C(k)e^{-(d-\Delta)^2/2}(\mathbb E|L^IF|^2+\mathbb E|L^JF|^2)$.
  - The constants depend on $k$ only.
- **Dependencies.**
  - The proof (l. 911–998) uses the geometric Claim [claim-geom] (l. 869–891) and Claim [claim-intermed] (l. 830–840).
  - [claim-intermed] uses the two-sided bound of Claim [claim-B] (l. 583–590). That bound holds for **every functional of rank
    $\le d$** with points in a compact set.
  - Its lower bound is a compactness argument over $R_d(K)$ (l. 600–631). The class $R_d(K)$ is closed under coalescing points and under
    vanishing coefficients.
  - A values-only term has rank 1, so a mixed functional with $n=j+m$ points has rank $\le2n$. Such a functional has values at the $x_i$,
    and values and derivatives at the $z_l$.
  - The GEF is $d$-nondegenerate for every $d$ (l. 580). The projective shift (footnote, l. 937–946) maps value-only terms to value-only
    terms.
  - **Hence Claim 3.3 applies verbatim with $k=n$ and $\beta_i=0$ at potential points.** Using $\Delta^*_n,C^*_n$ (maxima over $k\le n$)
    is legitimate.
- **(D').** Apply Claim 3.3 to $tL^I$ and $t^{-1}L^J$, then optimize over $t>0$. This gives $|\mathbb E L^I\overline{L^J}|\le2C(k)e^{-(d-\Delta)^2/2}\|L^I\|_2\|L^J\|_2$. Correct.
- **Step 1.** $a^*\Gamma_{IJ}b=\mathbb E[L^IF\,\overline{L^JF}]$, where $L^I$ has coefficients $\bar a$. Cauchy–Schwarz and AM–GM give
  $(1-r)\Gamma_0\le\Gamma\le(1+r)\Gamma_0$. If $r\le1/4$ then $d>\Delta^*_n$, since $C^*_n\ge1$. Correct.
- **Step 2, re-derived.**
  - The eigenvalues of $A^{-1}$ lie in $[\frac1{1+r},\frac1{1-r}]$, and $|\det A^{-1}-1|\le Nr(1-r)^{-N-1}$.
  - $|e^{-w^*A^{-1}w}-e^{-|w|^2}|\le\frac43r|w|^2e^{-\frac45|w|^2}\le\frac{40}{9e}re^{-|w|^2/2}$, with $\frac{40}{9e}\approx1.64\le2$.
  - Hence $D_N=2^N(N(4/3)^{N+1}+2)$. Correct.
- **Steps 3–4.**
  - At $W=0$, $p_{\Gamma_0}=p_{\Gamma_{II}}\otimes p_{\Gamma_{JJ}}$ and $\Psi_Y=\Psi_{Y_I}\Psi_{Y_J}$.
  - In the doubling, the Jacobian $2^{j_\star+m_\star}$, the density factor $2^{-(j_\star+2m_\star)}$, and $|\Psi(\sqrt2v)|\le2^{m_\star}\widetilde\Psi(v)$
    (since $\frac12\log2<1$) combine to a net factor of 1. Correct.

**Conclusion (b): no gap.** Claim 3.3 has no hypothesis that zero-only configurations satisfy and mixed ones fail.

## 3. The rest of Lemma M

- **M2** (l. 190–213). The bijection $(\sigma,(\pi_C))\leftrightarrow(\pi,\tau)$ and the uniqueness argument are correct. Small cases check:
  - $(j,m)=(1,1)$ gives $\operatorname{Cov}(A_g,N_\phi)=\iint g\phi\mu$, using $\mu(x;)=0$.
  - $(0,2)$ gives $\frac1\pi\int\phi_1\phi_2+\iint\phi_1\phi_2\rho_2^T$.
  - $(2,0)$ gives $\iint g_1g_2K$.
- **M3** (l. 215–241).
  - The Hölder exponents are $(2,2j,\dots,2j)$.
  - (H') $\|P\|_2\le3^D\|P\|_1$ follows from $\|P\|_4\le3^{D/2}\|P\|_2$, with $D=2m$.
  - RKHS step: $|p(0)|=\prod\min(1,|w_l|)$ and $\|p\|_{\mathcal F}\le\sum|c_k|\sqrt{k!}\le2^m\sqrt{m!}$.
  - The conditional law is a proper complex Gaussian, because regression preserves properness. This justifies $F^*(x_i)\overset d=\tilde s_i\zeta$.
  - *Numerical check* (200-digit arithmetic, 400 random and clustered configurations, $m\le4$, cluster spread $10^{-3}$): the minimum of
    $\operatorname{Var}(F(0)\mid F(w_l)=0)\big/[\prod\min(1,|w_l|^2)/(4^mm!)]$ is $2.56\ge1$.
- **M5** (l. 277–297).
  - Split: the graph at threshold $D/(n-1)$ is disconnected. Möbius uniqueness gives $\tilde\mu^T=w$, hence $\tilde\mu^T(Y)=0$.
  - Telescoping: M4 is used only on blocks meeting both $I$ and $J$, whose two parts are at distance $\ge d$. Also $r^*_{|B_0|}\le r^*_n$
    and $D_{2|B_0|}\le D_{2n}$.
  - Supermultiplicativity of $\mathcal N$ also survives splitting blocks into $B\cap I$ and $B\cap J$.
  - $(a-b)_+^2\ge a^2/2-b^2$ gives $c_n=1/(4(n-1)^2)$.
  - Consistency: at $(1,1)$ the closed form decays like $r^2e^{-r^2}$, and $K(d)\le\frac{\pi^2}{24}e^{-d^2}$. Both are faster than $e^{-c_nd^2}$.
- **M6** (l. 299–312).
  - After expanding $\mathcal N$, each $x_i$ appears in exactly one log factor, and $\int\log^-|w|\,dA=\pi/2$.
  - $e^{-c\,\mathrm{diam}^2}\le\prod_{k\ge2}e^{-c|y_k-y_1|^2/(n-1)}$, so $\psi\in L^1(\mathbb C^{n-1})$.
  - The constant does **not** depend on the supports of the test functions. This is essential for Theorem C, where the supports grow like $R$, and it holds.
- **Assembly** (l. 314–319).
  - $q'_B=k/|B|$ and $\|\phi^{|B|}\|_{k/|B|}=\|\phi\|_k^{|B|}$, followed by Young's inequality.
  - One-point terms: $\mu^T(x;)=0$ and $\mu^T(;z)=1/\pi$.

## 4. Splitting lemma and Theorem C (l. 329–363)

- **Splitting lemma, items 1–4, re-derived.**
  - Item 1 uses $\int\chi_R=1$. Item 2 uses $\int\Delta\chi_R=0$, with scaling $R^{2-\alpha}$.
  - Items 3–4 use Plancherel with $c_M\min(|\xi|^4,1)\le M(\xi)$.
  - $C_\chi,C'_\chi<\infty$ because $\hat\chi(0)=1$, $\nabla\hat\chi(0)=0$ and $\hat\chi$ is Schwartz.
  - These are NS's own estimates (P064 l. 1040–1110) with the constants made explicit.
- **Exponents.** Low part: $2-2k+(2-\alpha)(k-2)+2=-\alpha(k-2)$. High part: $R^2\cdot R^{-\alpha(k-2)}\cdot R^{-2}$. Correct.
- **Decomposition.** [EK] applies to $h_L(\cdot/R)\in C^\infty_c$. Cumulants of order $\ge2$ ignore constants. Lemma M is used with **both**
  $g_R\neq0$ and $\phi_R\neq0$, which is exactly why the mixed version is needed.
- **$\alpha=0$.** $[h]_0=2\|h\|_\infty$ gives $\|h_H\|_\infty\le[h]_0$ and $\|\Delta h_L\|_\infty\le\|h\|_\infty R^2\|\Delta\chi\|_1$. Correct.
- **Plausibility tests** (all passed):
  - Disc indicator, $\sigma^2\asymp R$: Theorem C gives $\kappa_k=O(R)$, i.e. perimeter scaling. This does not conflict with the
    large-deviation exponents of Nazarov–Sodin–Volberg (CMP 2008), since $C_k$ may grow with $k$.
  - NS's abnormal $|x|^\alpha\psi$: the normalized cumulants stay $O(1)$, as they must.
  - Modulated bumps $A\cos(2\pi\nu x_1)\phi(Rx)$ with Hölder seminorm $\le1$ force $A\lesssim R^{-\alpha}$, so they cannot produce a
    counterexample when $R^\alpha\sigma\to\infty$.

## 5. From cumulants to normality

- **Theorem C / Cor C2.** All moments are finite (bounded compactly supported test function, $\rho_k\le C_k$). With $\kappa_1=0$,
  $\kappa_2=1$ and $\kappa_k\to0$ for every $k\ge3$, the moments converge to Gaussian moments. The Gaussian law is determined by its
  moments, so the limit is $N(0,1)$. This works along any sequence with $R^\alpha\sigma\to\infty$. Correct.
- **Theorems L and wL** use Janson (Ann. Probab. 1988) Thm 1 with $m=\lfloor p\rfloor+1\ge3$. Cumulants of orders $3,\dots,\lfloor p\rfloor$
  need not vanish. P063 uses the same theorem the same way (P063 l. 1333).
  - Theorem L: the tail estimate $\|h^>\|_2^2\le T^{2-p}\varepsilon(T)$ and the bound $\|h^{\le}\|_k^k\le(\delta T)^{k-p}\|h\|_p^p+T^{k-p}\varepsilon(\delta T)$ check.
  - Theorem wL: the layer-cake bounds $\frac p{p-2}wT^{2-p}$ and $\frac k{k-p}wT^{k-p}$ check.
  - $R^2T^{k-p}=R^{2k/p}$ at $T=R^{2/p}$. The variance tends to 1 by Minkowski; then Slutsky. Correct.
- **Prop C3** (l. 378–400). The monotone limit $R^4M(\lambda/R)\uparrow\pi^3\zeta(3)|\lambda|^4$ checks. The representation $\bar n=A_{g_R}$
  follows by mollification with [V1] and [V3]. Then truncation at $T=\log R$, giving normalized cumulants $\lesssim(\log R)^{k-2}R^{2-k}$,
  followed by [MM] and Slutsky. Correct.
- **Lemma C4** (monotone convergence) and **Cor C1** (case split between $h\notin W^2_2$ and $h\in W^2_2$) are correct.
- **Theorem Z(ii).** The contradiction argument uses uniform integrability of $\bar S_k^4$, which follows from $\sup_k\mathbb E\bar S_k^6<\infty$ (Lemma Z4). Correct.

## 6. Variance formulas used for $\sigma$

- **[V]** NS Thm 1.1 (P064 l. 293–302) holds for every $h\in L^1\cap L^2$. All test functions used are in $L^1\cap L^2$: $h_L$, $h_H$,
  $h^{\le}$, $h^>$, $h_s$, $m_R$, $h_0$, $h_k$, and Theorem Z's $h$.
- **Constants.** Only $c_M>0$ and $C_M<\infty$ are used.
  - $c_M=\min_r M(r)/\min(r^4,1)=M(1)=0.31798$, attained at $r=1$, matching §5 of the constructor.
  - "$M\le1/\pi$" is false ($\max\pi M\approx1.039$) and is not used.
  - $M(\infty)=1/\pi$ follows from $\sum_aa^{-3}e^{-c/a}\sim c^{-2}$.
- **[V3]** is fully proved via $K\in L^1$, with $\|K\|_1=\frac\pi4\zeta(3)$. Correct.
- **Cross-check of the normalization of $M$.** Prop C3 gives $R^2\sigma^2\to\frac{\zeta(3)}{16\pi}\|\Delta h\|_2^2$. This is the
  Forrester–Honner/Sodin–Tsirelson constant quoted in P064 l. 273–282.

## 7. Sharpness examples

- **Q2.** NS Prop. [thm-abnormal] (P064 l. 1763–1775): for $h=|x|^\alpha\psi$, $R^\alpha\bar n\to c_\alpha\xi$ with $\xi$ non-Gaussian, and
  $R^\alpha\sigma$ tends to a positive constant. So "$\to\infty$" cannot be weakened to "$\ge c$". Correctly cited.
- **Prop S** (l. 445–469).
  - The scaling identity $n(R,h_s)=R^sn(1,G_R)$ holds.
  - $m_R\in C^\infty_c$, and $|\Delta m_R|\le C|x|^{-s-2}$ on $|x|\ge\frac12$ uniformly in $R$. The term $x\cdot\nabla\psi(x/R)/R$ is
    controlled using $|x|\le\varrho R$.
  - Cauchy in $L^2$ by [V2]. $Y_\infty\in\bigcap_qL^q$ by Minkowski's integral inequality and stationarity.
  - Heavy tail: $G_1\ge0$ and $\mathbb E\sum G_1(a)^q=\pi^{-1}\int G_1^q=\infty$ for $q\ge2/s$. Hence $X_\infty\notin L^{2/s}$, so $X_\infty$
    is non-Gaussian and non-zero.
  - $h_s\in L^{p,\infty}\setminus L^p$.
  - Correct. It is consistent with Theorems L and wL, since $h_s\notin L^p$ and $R^{-2/p}\sigma\not\to\infty$.

## 8. The Besov counterexample (Theorem Z, §4)

### 8.1 Parameters
- (P1): the interval for $\beta$ is non-empty for every $\alpha\in(-1,0)$, and $a<\frac12-\beta<1$.
- (P2): the interval for $\theta$ is non-empty because $a<1$ and $\frac12-\beta<1$.
- (P6) forces $N\ge\theta(3+a+\beta)/(\theta-1)>3+a+\beta>2$. This is needed for the high-range integral in Z1 (remark 9.3).
- The growth conditions (G1)–(G3) are inductive lower bounds on $R_k$ and are legitimate.

### 8.2 Lemma Z1
- Resonant range: (B1). Low range: (B2) with $|\lambda\mp\nu_ke_1|\ge\nu_k/2$. High range: $|\lambda\mp\nu_ke_1|\ge|\lambda|/2$.
- The off-resonant exponent satisfies $\theta(2+a-N)+N-2\le-1$ under (P6).
- The resonant windows $(\nu_k/4,4\nu_k)$ are disjoint because $\nu_{k+1}\ge16^\theta\nu_k$. The case $j=0$ is covered by $\nu_k\ge4$.
- Background $h_0$: for $\beta>0$ use (B3); for $\beta<0$, (F1) gives $\|\Delta_jh_0\|_\infty\lesssim2^{-j\beta}$.
- The interchange $\Delta_j\sum h_k=\sum\Delta_jh_k$ holds via $\|\Delta_jf\|_\infty\le\|\hat\varphi_j\|_2\|f\|_2$. Correct.

### 8.3 Fourier facts (F1)–(F2)
- $\hat c_\beta=2(2\pi)^{-1-\beta}\Gamma(1+\beta)\cos(\frac{\pi(1+\beta)}2)$ is the standard constant. It vanishes on $(-1,1)$ only at $\beta=0$, which is excluded.
- For the tail $v=|t|^\beta(1-\psi_2)$, $v^{(N)}\in L^1$ for $N\ge2$ since $\beta-N<-1$. Correct.

### 8.4 Lemmas Z2–Z5 and the proof of (ii)
- **Z2.** The off-resonant ratio has exponent $\le-4\theta-4$, stronger than the $-2$ needed. $M(\lambda/R)\ge c_M$ on $\Omega_R$.
- **Z3.** Change of variables, then dominated convergence.
- **Z4.**
  - The factorial-moment expansion and Riemann–Lebesgue are correct.
  - $m_1=m_3=0$, $m_2=\frac12$, $m_4=\frac38$.
  - $\mu_4=\frac3{8\pi}\int\phi^4+\frac34\iint\phi^2\phi^2\rho_2$, and $\mu_4-3\mu_2^2=\kappa^\infty(\phi)$; all checked by hand.
- **Z5.** $\min(|\lambda|^4/R^4,1)\le\min(2\lambda_1^4/R^4,1)+\min(2\lambda_2^4/R^4,1)$ holds. The integrals give $R^{1-2\beta}$, using
  $1+2\beta>0$ and $3-2\beta>0$.
- **Proof of (ii).**
  - $\|\bar E_k\|_2=O(R_k^{1/2-\beta})+O(1)=o(A_k)$, because $\theta a>\frac12-\beta$.
  - (G3) makes the $j<k$ terms (via [V2]) and the $j>k$ terms (via [V1]) each $O(1)$.
  - $n(R_k,h_k)=A_kS_{\tau_k}$ with $\tau_k=R_k^{\theta-1}\to\infty$.
  - The pointwise sum $h=h_0+\sum h_k$ is fine a.e. The value at $0$ is irrelevant because $F(0)\ne0$ a.s.
- **Numerics.** The constructor's $\kappa^\infty$ table reproduces exactly when rerun. For the Gaussian profile, Lemma Z3's large-$L$
  value $-\frac3{16}L^2$ gives $-3.0$ at $L=4$; the table has $-2.987$.

### 8.5 Interpretive caveat (not an error)
NS do not define $C^\alpha$ for $\alpha<0$ (P064 l. 374–376). Theorem Z refutes the literal Hölder–Zygmund reading (Z) fixed in NOTE §2,
which is the standard meaning of $C^\alpha$ for $\alpha<0$. It says nothing about readings that impose integrability. In readings (L) and
(wL) the conjecture is *proved* (Theorems L and wL), sharply (Prop S). Any write-up must state all three readings and present Theorem Z
as "the conjecture fails in the Hölder–Zygmund sense". constructor_A.md already does this (l. 498–504, 645–653).

## 9. Editorial suggestions (optional; none affects validity)

1. **M1.** Add a second standard reference for the weighted Rice formula, e.g. the expectation meta-theorem with marks in Adler–Taylor,
   *Random Fields and Geometry*, Ch. 11. Then the step does not rest on a single book that a referee may not have at hand.
2. **M3, Step 3.** Say explicitly that the conditional law of $F(x_i)$ given $W=0$ is a *proper* complex Gaussian, inherited from the
   GEF through regression. This is what gives $F^*(x_i)\overset d=\tilde s_i\zeta$.
3. **(P6).** State $N>2$ explicitly. It follows from (P6), but $\int_{|\lambda|\ge2\nu_k}|\lambda|^{-N}$ diverges at $N=2$.
4. **Theorem C.** Record that $C_k$ does not depend on $\mathrm{spt}\,h$. This comes from the translation-invariant $L^1$ kernel in M6,
   and matters because $\mathrm{spt}\,g_R$ and $\mathrm{spt}\,\phi_R$ grow like $R$.
5. **Cor C2, $\alpha=0$.** Phrase it as "for GEF zeros this removes the power-growth hypothesis $\sigma\ge R^\delta$ of P063 Thm 1.5".
   P063's theorem concerns general clustering processes.

## 10. Literature: are Q1/Q2/Q3 (or Lemma M) already known?

All queries were run on 2026-12-06.

**OpenAlex `filter=cites:W1792499074`** (NS IMRN 2011): 63 citing works, all titles screened. Those touching GAF/GEF fluctuations:
- Buckley (IMRN 2015), hyperbolic GAF.
- Buckley–Sodin (2017), increment of the argument.
- Kiro–Nishry (2021), Gaussian Taylor series, counts in discs.
- Buckley–Nishry (2022), "Gaussian complex zeroes are not always normal: limit theorems on the disc".
- Sodin–Wennman–Yakir (2023), random Weierstrass zeta.
- 2026 preprints: Hardy–Szegő window-count FCLT; Gaussian Weyl–Heisenberg zeros (variance only); CLTs for common zeros on compact Kähler
  manifolds ($C^3$ forms, $C^2$ domains); estimating the hyperuniformity exponent.
- Krishnapur–Yogeshwaran (2026).

None treats Q1/Q2 at the threshold, or negative regularity (Q3), for GEF zeros.

**OpenAlex `filter=cites:W2158396684`** (NS ICM 2010): 38 works. Relevant: Ghosh–Lebowitz survey (2017), Kiro–Nishry (2021), a 2026 paper on
zero correlations of orthonormal Gaussian functions. Nothing on Q1–Q3.

**OpenAlex `filter=cites:W2076424421`** (P063, CMP 2012): 53 works. Relevant: Krishnapur–Yogeshwaran (2026); Ancona–Letendre (2023,
cumulants for real zeros); CLTs for random polynomials and line bundles with smooth tests; Buckley–Nishry; Kiro–Nishry. Nothing on Q1–Q3,
and nothing on mixed potential/zero cumulants.

**Full text, Krishnapur–Yogeshwaran** (arXiv 2411.08848v2; Indian J. Pure Appl. Math. 2026).
- Their Theorem "CLT for Hölder continuous statistics" (TeX l. 1181–1194) **assumes $\operatorname{Var}[\mathcal X_L(f)]\ge CL^{-2\alpha+\varepsilon}$**,
  i.e. NS's $\epsilon$-margin.
- For GEF zeros they also need an integral identity they could not verify: "we cannot yet claim that Theorem … is a generalization of
  [NS11, Theorem 1.2]" (l. 1196).
- Their Sobolev CLT for the GEF ($k=2$) is likewise left unverified (Remark, item 4, l. 1170).

**Full text, Zhu–Guo** (arXiv 2610.23697v2).
- They prove the marginal sum rules for GEF zeros "subject to the remaining hypotheses of [KY, Theorems 4.3 and 4.5]" (l. 108–111).
- Their "mixed-cumulant estimate" (Lemma lem:mixed-cumulant, l. 385–416) is a zeros-only Cauchy–Schwarz bound
  $|\mathrm{cum}(X(h_1),\dots,X(v))|\le C\sqrt{\operatorname{Var}X(v)}$, unrelated to Lemma M. There is no CLT for rough $h$.
- Even combined, Krishnapur–Yogeshwaran and Zhu–Guo would at best reproduce NS Thm 1.2 with its power margin. They reach neither
  $R^\alpha\sigma\to\infty$ (Q2), nor the $|x|\psi$ case of Q1 (where $\sigma^2\asymp R^{-2}\log R$), nor $\alpha<0$ (Q3).

**Sodin–Tsirelson Part I** (Israel J. Math. 2004; arXiv math/0210090). The Main Theorem covers $C^2$ test functions with compact support
(flat model). P064 l. 312–335 lists the known extensions:
- to $W^2_2$ (NS footnote);
- to indicators of bounded piecewise-smooth domains, "after some modification";
- to Krishnapur's $\mathbb 1_G*\mathbb 1_G$;
- Tsirelson's moderate-deviation proof for $C^2_0$.

So Sodin–Tsirelson covers $C^2_0$, $W^2_2$ and piecewise-smooth indicators. It does not cover $C^1_0\setminus W^2_2$, the threshold regime of
Q2, or $\alpha<0$.

**Web searches** (5 queries):
1. "asymptotic normality linear statistics zeros Gaussian entire function Hölder test function R^alpha sigma tends to infinity Nazarov Sodin question answered"
2. "central limit theorem zeros Gaussian entire function Lipschitz test functions cumulants variance bound "linear statistics" 2025 2026 arXiv"
3. ""random complex zeroes" OR "Gaussian entire function" negative smoothness test function L^p unbounded linear statistics asymptotic normality"
4. "zeros Gaussian entire function cumulants bounded by variance central limit theorem variance tends to infinity bounded test function hyperuniform point process"
5. "joint cumulants logarithm |F| zeros Gaussian entire function mixed correlation Kac-Rice logarithmic weight clustering potential log|F*|"

The hits were only NS 2011, the NS ICM 2010 survey, P063, Sodin–Tsirelson Part I, the Sodin–Tsirelson survey on GAF zeros, the Ghosh–Lebowitz
survey, Zhu–Guo, and 2025–2026 preprints on common zeros and on divisors over non-compact manifolds. None answers Q1–Q3.

**Repository catalog** `catalog/openness/C1_random_zeros.md`, blocks P064-Q1/Q2/Q3: STILL OPEN. Consistent with the above.

**Verdicts:**

| Result | Verdict |
|---|---|
| Q1 YES (Cor C1) | NEW AS FAR AS WE CAN TELL. The $W^2_2$ sub-case is KNOWN (Sodin–Tsirelson plus the NS footnote, P064 l. 318–323). |
| Q2 YES for $0<\alpha\le1$ (Theorem C, Cor C2) | NEW AS FAR AS WE CAN TELL |
| $\alpha=0$: bounded $h$ with $\sigma\to\infty$ is normal (GEF zeros) | NEW AS FAR AS WE CAN TELL. It improves P063 Thm 1.5 for the GEF; the Krishnapur–Yogeshwaran Hölder CLT needs a power margin. |
| Lemma M (mixed potential–zero cumulant bound) | NEW AS FAR AS WE CAN TELL. The zeros-only case $g=0$ is a minor variant of P063 Claim 4.4 and should not be claimed as new. |
| Theorem L, Theorem wL, Prop S (Q3 in readings (L), (wL), with sharpness) | NEW AS FAR AS WE CAN TELL |
| Theorem Z (Q3 false in reading (Z)) | NEW AS FAR AS WE CAN TELL |

## 11. Not done; residual risk

- I did not re-read the Azaïs–Wschebor book or Janson 1988 from the source. Their statements as quoted are the standard ones, and
  P063 uses Janson the same way. I judge the residual risk negligible.
- The blind reconstruction required by ROLES.md has not yet been done.

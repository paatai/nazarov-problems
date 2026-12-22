Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of the statements in `blind_statements_A.md`

Statements file: md5 83cf1be02ee86efe359810d882f2dd80. No other file of the target folder, no catalogue sheet and no related folder was opened. Times are Pacific times of Tuesday 22 December 2026: start 00:12, this version 01:55.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 ($d=3$) | VALID | Sections 1–8 |
| Theorem 2 ($d\ge4$) | VALID | Section 9 |
| Corollary 3, bound $\sup_{\Omega_f\cap B_r}\lvert h\rvert\le C_Kr^K$ | VALID | Section 10 |
| Corollary 3 (a), negative answer to the question on $\sup N_h(x_0,r)$ | VALID | Section 10; source of the question: Section 13 |
| Corollary 3 (b), failure of strong unique continuation at the boundary | VALID | Section 10 |

No hypothesis is missing and no correction of the statements is needed. The proof gives slightly more: $\int_{B_{3r/2}}h^2/\int_{B_r}h^2\to\infty$ (this is what makes Theorem 2 a two-line consequence), and slopes at most $C/b$ on the scales where the order of vanishing is between $b$ and $b+1$.

**Route.** In the variable $t=\log(1/|y|)$ the domain is a slowly varying family of cones over spherical caps $D_a$ (latitude $>a$). For $a=0$ the exponents of homogeneous solutions are the integers. When $a$ grows from $0$ to about $C/b$, an exponent that starts at $b$ meets an exponent that starts at $b+1$ (Lemma 2, Sturm comparison). We follow the $p$-th exponent, $p=b(b+1)/2$, up to the meeting point and the $(p+1)$-st exponent back to $a=0$. Along this path eigenvalues of different azimuthal type cross many times; at each place the leading term is turned inside the (nearly) degenerate eigenspace by a small non-axisymmetric perturbation of the boundary (Lemmas 6 and 7). Each small move is inserted into the given domain at a very small scale; the finitely many conditions "all lower coefficients vanish and the leading vector is the prescribed one" are solved by linear algebra and Brouwer's theorem (Lemma 9). Infinitely many moves give Theorem 1.

**What the statements file told me.** The list of admitted facts (Dirichlet Laplacian on a spherical cap, associated Legendre equation, Brouwer) and the folder name suggest circular cones and a fixed point argument. This influenced the choice of caps in Lemma 2; my first version used cross-sections close to lunes. The mechanism (crossing of the $p$-th and $(p+1)$-st exponents, turning inside the eigenspace, count of free parameters) is not indicated there. In earlier tasks and in a file status listing I saw names of other folders of the repository, not their contents.

## 1. Conventions and standard facts

$d=3$ in Sections 1–8. Write $y=r(\cos\psi\cos\varphi,\cos\psi\sin\varphi,\sin\psi)$ with $r=|y|$, latitude $\psi\in[-\pi/2,\pi/2]$, and $t=\log(1/r)$. $D_a=\{\omega\in S^2:\psi(\omega)>a\}$. $\Delta_S$ is the Laplacian of $S^2$. A function given on a subset of $\bar B_1$ is extended by $0$. Put
$$H_h(r)=\int_{B_r}h^2,\qquad\text{so}\qquad N_h(0,r)=\log\frac{H_h(2r)}{H_h(r)}\ \ge\ \log\frac{H_h(3r/2)}{H_h(r)}.\tag{1.1}$$

**Standard facts.**

* (F1) In a bounded Lipschitz domain $G$ the Dirichlet problem with data in $C(\partial G)$ has a unique solution in $C(\bar G)$; if the data are the trace of a function in $H^1(G)\cap C(\bar G)$ it is the variational solution. Maximum principle in every bounded open set for functions continuous up to the boundary.
* (F2) Lax–Milgram for $\Delta w=F$, $w\in H^1_0(G)$. Caccioppoli's inequality up to a part of the boundary where the (continuous) solution vanishes.
* (F3) If $h\in C(\bar B_\rho)$ vanishes outside an open set $G$ and is harmonic in $G$, then $|h|$ is subharmonic in $B_\rho$; hence $\sup_{B(x,s)}|h|^2\le Cs^{-3}\int_{B(x,2s)}h^2$ for $B(x,2s)\subset B_\rho$.
* (F4) For $0\le a\le1/8$ and $w\in H^1_0(D_a)$ with $\Delta_Sw\in L^2$: $w\in H^2(D_a)$ and $\|w\|_{H^2(D_a)}\le C\|\Delta_Sw\|_{L^2(D_a)}$ with an absolute constant. (For smooth $w$: $\int(\Delta_S w)^2=\int|\nabla^2w|^2+\int|\nabla w|^2+\tan a\int_{\partial D_a}(\partial_nw)^2$, because the Gauss curvature is $1$ and the boundary circle has geodesic curvature $\tan a\ge0$; and $\|w\|\le\frac12\|\Delta_Sw\|$ because the first eigenvalue is $\ge2$.)
* (F5) $H^2((s,s+1)\times D_a)\subset C^0$ with a constant independent of $s$ and of $a\in[0,1/8]$ (dimension 3).
* (F6) Brouwer's theorem for a closed ball.

**Caps.** Let $0\le a\le1/8$. Separation of variables gives an orthonormal basis of $L^2(D_a)$ of Dirichlet eigenfunctions $\varphi^a_\ell=\Theta^a_{m,k}(\psi)\cos m\varphi$ or $\Theta^a_{m,k}(\psi)\sin m\varphi$, with labels $\ell=(m,k,\cdot)$, $m\ge0$, $k\ge1$ (two labels for $m\ge1$, one for $m=0$). The eigenvalue is written $\nu_\ell(\nu_\ell+1)$ with the exponent $\nu_\ell=\nu_{m,k}(a)>0$; $r^{\nu_\ell}\varphi_\ell$ and $r^{-\nu_\ell-1}\varphi_\ell$ are harmonic in the cone over $D_a$. For fixed $m$ we have $\nu_{m,1}<\nu_{m,2}<\dots$, the function $\Theta^a_{m,k}$ has exactly $k-1$ zeros in $(a,\pi/2)$, and $\partial_\psi\Theta^a_{m,k}(a)\ne0$. $\Sigma(a)$ is the set of exponents, and $\mu_1(a)\le\mu_2(a)\le\dots$ is the list of the $\nu_\ell(a)$ with multiplicity.

* (C1) $\nu_{m,k}(0)=m+2k-1$ (spherical harmonics odd in $y_3$: $P_n^m$ with $n-m$ odd). So the exponent $n$ has multiplicity $n$ on the half-space, and $n(n+1)/2$ labels have $\nu_\ell(0)\le n$.
* (C2) $\nu_{m,k}(a)$ is continuous and strictly increasing in $a$, and $\varphi^a_\ell$ depends continuously on $a$ together with its derivatives of order $\le2$ up to the boundary. (The solution of the associated Legendre equation that is regular at the pole is analytic in the variable and in $\nu$; its $k$-th zero is simple and strictly decreasing in $\nu$.)
* (C3) By (C1), (C2) $\nu_\ell(a)\ge m+2k-1\ge1$. Hence for each $M$ only finitely many labels satisfy $\nu_\ell(a)\le M$ for some $a\in[0,1/8]$; all $\mu_i(a)$ are continuous and nondecreasing.
* (C4) Let $h$ be bounded and harmonic in $\{0<|y|<\rho,\ \psi>a\}$, continuous up to $\{\psi=a,0<|y|<\rho\}$ and zero there. Then $h=\sum_\ell c_\ell r^{\nu_\ell}\varphi^a_\ell$, and $H_h(r)=\sum_\ell c_\ell^2r^{2\nu_\ell+3}/(2\nu_\ell+3)$ for $r<\rho$. If $c_\ell=0$ whenever $\nu_\ell<\nu$, then $H_h(\lambda r)\ge\lambda^{2\nu+3}H_h(r)$ for $\lambda>1$, $\lambda r\le\rho$, and $|h(y)|\le C|y|^\nu$ for $|y|\le\rho/2$.

*Proof of (C4).* Let $h_\ell(r)=\int_{D_a}h(r\omega)\varphi_\ell(\omega)d\omega$ and $\phi\in C_c^\infty(0,\rho)$. By Caccioppoli $h\in H^1$ on $\{\rho_1<|y|<\rho_2\}$ for $0<\rho_1<\rho_2<\rho$, and $\phi(r)\varphi_\ell(\omega)$ is an admissible test function. This gives $\int(r^2h_\ell'\phi'+\nu_\ell(\nu_\ell+1)h_\ell\phi)dr=0$, so $h_\ell=c_\ell r^{\nu_\ell}+c'_\ell r^{-\nu_\ell-1}$, and $c'_\ell=0$ by boundedness. Parseval gives the formula for $H_h$; the last claims follow from it and (F3). ∎

## 2. The domains

For $\alpha\in C^\infty(\mathbb R\times S^1)$, $\alpha=\alpha(t,\varphi)$, let $\Omega[\alpha]=\{y\ne0:\ \psi(y)>\alpha(\log(1/|y|),\varphi(y))\}$; the positive $y_3$-axis belongs to it, the negative one does not. $\Omega_1[\alpha]=\Omega[\alpha]\cap B_1$, $S[\alpha]=\{0\}\cup\{0<|y|\le1,\psi=\alpha\}$. Clearly $e^{s}\,\Omega[\alpha]=\Omega[\alpha(\cdot+s,\cdot)]$.

**Lemma 1.** Let $|\alpha|,|\alpha_t|,|\alpha_\varphi|\le1/4$. There is a unique $f:\mathbb R^2\to\mathbb R$, $f(0)=0$, with $\Omega[\alpha]=\{y_3>f(y')\}$. Moreover:
(i) $f\in C^\infty(\mathbb R^2\setminus\{0\})$ is Lipschitz, and $|\nabla f(y')|\le2(|\alpha|+|\alpha_t|+|\alpha_\varphi|)$ at $t=\log(1/|y|)$, $y=(y',f(y'))$, where $|y'|\le|y|\le1.04|y'|$.
(ii) If $\alpha,\alpha_t,\alpha_\varphi\to0$ uniformly in $\varphi$ as $t\to\infty$, then $f\in C^1(\mathbb R^2)$ and $\nabla f(0)=0$.
(iii) If $\alpha=0$ for $t\le t_0$, then $f(y')=0$ for $|y'|\ge e^{-t_0}$.
(iv) $\Omega_1[\alpha]$ is connected; if $\alpha=0$ for $t\le1$ it is a bounded Lipschitz domain.

*Proof.* Let $g(y)=\psi-\alpha(\log(1/r),\varphi)$ for $y'\ne0$. Then $\partial_3g=(\cos\psi+\alpha_t\sin\psi)/r$, $\partial_\rho g=(-\sin\psi+\alpha_t\cos\psi)/r$ ($\rho=|y'|$), and $\rho^{-1}\partial_\varphi g=-\alpha_\varphi/(r\cos\psi)$. On a vertical line $\psi$ increases from $-\pi/2$ to $\pi/2$; $g<0$ for $\psi<-1/4$, $g>0$ for $\psi>1/4$, and $\partial_3g\ge(\cos\frac12-\frac14\sin\frac12)/r>0$ for $|\psi|\le1/2$. So $g$ has exactly one zero $y_3=f(y')$ on the line and $g>0$ exactly above it. The implicit function theorem gives smoothness, and at the zero ($\psi=\alpha$)
$$|\nabla f|=\frac{|\nabla'g|}{\partial_3g}\le\frac{|\alpha|+|\alpha_t|+|\alpha_\varphi|/\cos\frac14}{\cos\frac14-\frac14\sin\frac14}\le2(|\alpha|+|\alpha_t|+|\alpha_\varphi|).$$
Also $|y'|=|y|\cos\alpha$ and $|f(y')|=|y'|\tan|\alpha|$. This gives (i) and (ii). For (iii): the point $(y',0)$ has $\psi=0=\alpha$. (iv) If $y\in\Omega_1[\alpha]$, the arc of the meridian from $y$ to $(0,0,|y|)$ stays in $\Omega_1[\alpha]$, and so does the segment $\{(0,0,s):0<s<1\}$. Near $\partial B_1$ the set is a half-ball if $\alpha=0$ for $t\le1$; elsewhere it is bounded by a Lipschitz graph. ∎

## 3. The crossing

**Lemma 2.** Let $b\ge200$ and $p=b(b+1)/2$. Then $\mu_p(0)=b$, $\mu_{p+1}(0)=b+1$, and there is $a_b^*\in(0,22/b]\subset(0,1/8)$ with $\mu_p(a_b^*)=\mu_{p+1}(a_b^*)$.

*Proof.* The first claims are (C1). In the variable $\theta=\pi/2-\psi$ the function $v=(\sin\theta)^{1/2}\Theta$ satisfies
$$v''+\Big[(\nu+\tfrac12)^2+\frac{1/4-m^2}{\sin^2\theta}\Big]v=0,\qquad v\sim\text{const}\cdot\theta^{m+1/2}\ (\theta\to0).\tag{3.1}$$
*Sturm comparison.* Let $v_i''+Q_iv_i=0$ on $(0,\theta_0)$, both regular in the sense of (3.1) with the same $m$, and $Q_2>Q_1$ on $(0,\theta_0)$. If $v_1$ has its $k$-th zero at $x_k\le\theta_0$, then $v_2$ has at least $k$ zeros in $(0,x_k)$. Indeed $W=v_1'v_2-v_1v_2'$ has $W'=(Q_2-Q_1)v_1v_2$ and $W(0+)=0$ (the leading terms cancel); if $v_1,v_2>0$ on $(0,x_1)$, then $0<W(x_1)=v_1'(x_1)v_2(x_1)\le0$, a contradiction. The same computation on $(x_j,x_{j+1})$ gives a zero of $v_2$ in each of these intervals.

*An elementary inequality.* Let $0<a<\pi/4$, $\theta_0=\pi/2-a$, $q=(\pi/2)/\theta_0>1$, $g(\theta)=q^2/\sin^2(q\theta)-1/\sin^2\theta$. Since $1/\sin^2x=x^{-2}+\frac13+\sum_{j\ge1}d_jx^{2j}$ with $d_j>0$, we get $g(\theta)=\frac{q^2-1}3+\sum d_j(q^{2j+2}-1)\theta^{2j}$, which is increasing, and $g(\theta_0)=q^2-1/\cos^2a\le q^2-1$. So
$$\tfrac13(q^2-1)\le g(\theta)\le q^2-1\qquad(0<\theta\le\theta_0).\tag{3.2}$$

*Lower bound.* Let $m_0\in\{0,1\}$, $m_0\equiv b-1$ (mod 2), and $k_0=(b+1-m_0)/2$, so $\nu_{m_0,k_0}(0)=b$. Let $v^0$ be the regular solution of (3.1) for $\nu=b$, $m=m_0$; its $k_0$-th zero is $\pi/2$. Then $w(\theta)=v^0(q\theta)$ is regular, has its $k_0$-th zero at $\theta_0$, and solves $w''+q^2[(b+\frac12)^2+(\frac14-m_0^2)/\sin^2(q\theta)]w=0$. The regular solution for $\nu=\nu_{m_0,k_0}(a)$ also has its $k_0$-th zero at $\theta_0$. By the comparison the potential of $w$ cannot be larger at all points, so by (3.2), for $m_0=0$ and for $m_0=1$,
$$(\nu_{m_0,k_0}(a)+\tfrac12)^2\ \ge\ q^2(b+\tfrac12)^2-\tfrac34(q^2-1)=(b+\tfrac12)^2+(q^2-1)\big[(b+\tfrac12)^2-\tfrac34\big].$$
*Upper bound.* For $(m,k)=(b,1)$ we have $\nu_{b,1}(0)=b+1$. Comparing in the same way with $w(\theta)=v^0(q\theta)$, $v^0$ for $\nu=b+1$, $m=b$ (first zero $\pi/2$), the potential of the regular solution for $\nu_{b,1}(a)$ cannot be larger at all points than that of $w$. With the lower bound in (3.2),
$$(\nu_{b,1}(a)+\tfrac12)^2\ \le\ (b+\tfrac32)^2+(q^2-1)\big[(b+\tfrac32)^2-\tfrac13(b^2-\tfrac14)\big].$$
Hence $\nu_{m_0,k_0}(a)>\nu_{b,1}(a)$ as soon as $(q^2-1)\big[\frac{b^2}3-2b-\frac{17}6\big]>2b+2$. Take $q^2-1=27/b$. For $b\ge200$ the bracket is $\ge0.32\,b^2$, so the inequality holds. The corresponding $a=a_b$ is $\frac\pi2(1-\frac1q)\le\frac\pi2(q-1)\le\frac\pi4(q^2-1)\le22/b\le0.11$.

*Conclusion.* Suppose $\mu_p<\mu_{p+1}$ on $[0,a_b]$. A label is among the first $p$ ones at $a$ iff $\nu_\ell(a)<\frac12(\mu_p+\mu_{p+1})(a)$, and equality never holds; by continuity the set of the first $p$ labels does not depend on $a\in[0,a_b]$. At $a=0$ it contains $(m_0,k_0)$ and not $(b,1)$. So $\nu_{m_0,k_0}(a_b)\le\mu_p(a_b)<\mu_{p+1}(a_b)\le\nu_{b,1}(a_b)$, a contradiction. Hence $\mu_p=\mu_{p+1}$ somewhere in $(0,a_b]$. ∎

(Numerical sanity check, not used: for $b=20,40,60$ and cap $a_b$ the exponents are $\nu_{m_0,k_0}=30.92,51.91,72.35$ and $\nu_{b,1}=27.29,46.08,65.31$, in agreement with the two bounds; these two exponents cross at $a\approx2.5/b,\ 2.2/b,\ 2.0/b$. For $b=200$: $213.1053$ (lower bound $213.1052$) and $203.32$ (upper bound $209.94$), crossing at $1.79/b$.)

## 4. Linear theory on the logarithmic cylinder

Fix $a\in[0,1/8]$, $\mathcal C=\mathbb R\times D_a$. For $h$ on $\Omega[\alpha]$ let $v(t,\omega)=h(e^{-t}\omega)$, defined on $\mathcal C_\alpha=\{(t,\omega):\psi(\omega)>\alpha(t,\varphi(\omega))\}$. Then $r^2\Delta h=v_{tt}-v_t+\Delta_Sv$.

**Flattening.** Let $\chi_0\in C^\infty(\mathbb R)$, $\chi_0=1$ for $\psi\le1/2$, $\chi_0=0$ for $\psi\ge1$, $-4\le\chi_0'\le0$. Let $\zeta=\alpha-a$, $|\zeta|\le1/8$. The map $X_\alpha(t,\psi,\varphi)=(t,\psi+\chi_0(\psi)\zeta(t,\varphi),\varphi)$ is a diffeomorphism of $\bar{\mathcal C}$ onto $\bar{\mathcal C}_\alpha$ (its $\psi$-derivative is $\ge1/2$; it is the identity for $\psi\ge1$). For $\tilde v=v\circ X_\alpha$ let $L_\alpha\tilde v=((\partial_t^2-\partial_t+\Delta_S)v)\circ X_\alpha$, $L=L_a=\partial_t^2-\partial_t+\Delta_S$, $E_\alpha=L_\alpha-L$. With $J=1/(1+\chi_0'\zeta)$, $\Psi=\psi+\chi_0\zeta$,
$$L_\alpha=\mathsf T^2-\mathsf T+\mathsf P^2-\tan\Psi\,\mathsf P+\cos^{-2}\Psi\,\mathsf F^2,\quad \mathsf P=J\partial_\psi,\ \ \mathsf T=\partial_t-\chi_0\zeta_tJ\partial_\psi,\ \ \mathsf F=\partial_\varphi-\chi_0\zeta_\varphi J\partial_\psi\quad(\psi<1).\tag{4.1}$$
So $E_\alpha=\sum_{1\le|\beta|\le2}e_\beta\,\partial^\beta_{(t,\psi,\varphi)}$, the $e_\beta$ are supported in $\psi\le1$ and are smooth functions of $\psi$ and of $\zeta$ and its derivatives of order $\le2$ at $(t,\varphi)$; they vanish if these derivatives vanish. For $|\zeta|\le1/8$, $\|\zeta\|_{C^2},\|\zeta'\|_{C^2}\le1$, with absolute constants,
$$|e_\beta[\zeta]|\le C\|\zeta\|_{C^2},\qquad|e_\beta[\zeta]-e_\beta[\zeta']|\le C\|\zeta-\zeta'\|_{C^2}.\tag{4.2}$$
**Spaces.** $L^2_\kappa=\{g:e^{\kappa t}g\in L^2(\mathcal C)\}$, $\mathcal H_\kappa=\{v:e^{\kappa t}v\in H^2(\mathcal C),\ v=0\text{ on }\partial\mathcal C\}$ with the obvious norms. (A function of size $|y|^\kappa$ corresponds to $e^{-\kappa t}$.)

**Lemma 3.** For $M\ge1$ there is $C_M$, independent of $a\in[0,1/8]$, such that for $0<\kappa\le M$, $\kappa\notin\Sigma(a)$, the operator $L:\mathcal H_\kappa\to L^2_\kappa$ is bijective and $\|L^{-1}\|\le C_M/d$, $d=\min(1,\operatorname{dist}(\kappa,\Sigma(a)))$. If $[\kappa,\kappa']$ contains no exponent and $g\in L^2_\kappa\cap L^2_{\kappa'}$, the two solutions coincide. The same holds in the subspace of functions without components in a given set of labels, where only the other exponents count.

*Proof.* Let $w=e^{\kappa t}v$ and take the Fourier transform in $t$ and the components with respect to $\varphi^a_\ell$. On the component $\ell$ the operator $L=(\partial_t+\nu_\ell)(\partial_t-\nu_\ell-1)$ becomes multiplication by $(i\xi+\nu_\ell-\kappa)(i\xi-\kappa-\nu_\ell-1)$. The second factor is $\ge\frac12(1+\xi^2+\nu_\ell^2)^{1/2}$ in modulus. The first is $\ge\max(|\xi|,\nu_\ell/2)$ if $\nu_\ell\ge2M$ and $\ge\max(|\xi|,d)$ if $\nu_\ell<2M$; in both cases it is $\ge c_Md(1+\xi^2+\nu_\ell^2)^{1/2}$. By Plancherel $w,w_t,w_{tt},\nabla_Sw_t,\Delta_Sw$ are bounded in $L^2$ by $(C_M/d)\|e^{\kappa t}g\|_{L^2}$; use (F4). Consistency: the difference of the two solutions has components $Ae^{-\nu_\ell t}+Be^{(\nu_\ell+1)t}$; square integrability near $+\infty$ with weight $e^{\kappa t}$ gives $B=0$, and $A=0$ if $\nu_\ell\le\kappa$; near $-\infty$ with weight $e^{\kappa't}$ we get $A=0$ if $\nu_\ell\ge\kappa'$ (say $\kappa<\kappa'$). ∎

**Lemma 4.** For $M\ge1$ there are $\varepsilon_M\in(0,1/8]$ and $K_M\ge1$, independent of $a$, such that: if $\|\zeta\|_{C^2}\le\varepsilon_M$, $0<\kappa\le M$, $\kappa\notin\Sigma(a)$ and $\operatorname{dist}(\kappa,\Sigma(a))\ge K_M\|\zeta\|_{C^2}$, then $L_\alpha:\mathcal H_\kappa\to L^2_\kappa$ is bijective with $\|L_\alpha^{-1}\|\le2C_M/d$. For fixed $\kappa$ the map $\alpha\mapsto L_\alpha^{-1}$ is Lipschitz from this set with the $C^2$ norm to the operator norm, with a constant depending only on $M$ and $d$. If both $\kappa,\kappa'$ satisfy the condition and no exponent lies between them, the solutions coincide for $g\in L^2_\kappa\cap L^2_{\kappa'}$.

*Proof.* Since $e^{\kappa t}\partial_te^{-\kappa t}=\partial_t-\kappa$, (4.2) gives $\|E_\alpha\|_{\mathcal H_\kappa\to L^2_\kappa}\le C'_M\|\zeta\|_{C^2}$. Take $K_M=\max(1,2C_MC'_M)$ and $\varepsilon_M=1/(8K_M)$; then $\|E_\alpha L^{-1}\|\le1/2$ and $L_\alpha=(1+E_\alpha L^{-1})L$. Next, $L_\alpha^{-1}-L_{\alpha'}^{-1}=L_\alpha^{-1}(E_{\alpha'}-E_\alpha)L_{\alpha'}^{-1}$ and (4.2). The Neumann series has the same terms for $\kappa$ and $\kappa'$. ∎

**Lemma 5 (reading off expansions).** Let $\tilde v\in H^2_{loc}(\bar{\mathcal C})$, $\tilde v=0$ on $\partial\mathcal C$, let $\alpha\equiv a'\in[0,1/8]$ for $t>s$ (resp. $t<s$), $L_\alpha\tilde v=0$ there, and $e^{\kappa t}\tilde v\in L^2$ there, $\kappa>0$. Then
for $t>s$: $v=\sum_{\nu_\ell(a')>\kappa}c_\ell e^{-\nu_\ell(a')t}\varphi_\ell^{a'}$; resp. for $t<s$: $v=\sum_{\nu_\ell(a')<\kappa}c_\ell e^{-\nu_\ell(a')t}\varphi^{a'}_\ell+\sum_\ell c'_\ell e^{(\nu_\ell(a')+1)t}\varphi^{a'}_\ell$.
If $L_\alpha\tilde v=0$ on $\mathcal C$, then $h(y)=v(\log\frac1{|y|},\frac y{|y|})$ is harmonic in $\Omega[\alpha]$ and continuous up to the lateral boundary, where it vanishes; if $\tilde v\in\mathcal H_\kappa$, then $h(y)\to0$ as $y\to0$.

*Proof.* The components $v_\ell(t)=\int_{D_{a'}}v\varphi^{a'}_\ell$ satisfy $v_\ell''-v_\ell'-\nu_\ell(\nu_\ell+1)v_\ell=0$; use integrability at $\pm\infty$. The last part is (F5) on the pieces $(s,s+1)\times D_a$. ∎

## 5. Turning inside an eigenspace

A **base** is a pair $(a,\mu)$, $a\in[0,1/8]$, $\mu\in\Sigma(a)$. Attached to it are
$$J=\{\ell:\nu_\ell(a)=\mu\},\quad\mathcal L=\{\ell:\nu_\ell(a)<\mu\},\quad\gamma=\min(1,\operatorname{dist}(\mu,\Sigma(a)\setminus\{\mu\}))>0,\quad M=\mu+2.$$
For $c\in\mathbb R^J$ let $c\cdot\varphi^a=\sum_{j\in J}c_j\varphi_j^a$ and $D_c(\varphi)=\sum_{j\in J}c_j\,\partial_\psi\varphi^a_j(a,\varphi)$; $D_j$ denotes $D_c$ for the $j$-th basis vector. For each $m$ at most one $k$ satisfies $\nu_{m,k}(a)=\mu$, and $\partial_\psi\Theta^a_{m,k}(a)\ne0$. So $D_c$ is a trigonometric polynomial, and
$$c\ne0\ \Longrightarrow\ D_c\not\equiv0,\ \text{hence } D_c \text{ has only finitely many zeros.}\tag{5.1}$$
For $G\in C^\infty(S^1)$ let $B(G)$ be the symmetric matrix $B(G)_{ij}=\cos a\int_0^{2\pi}G\,D_iD_j\,d\varphi$, $i,j\in J$.

**Lemma 6.** Let $G\in C_c^\infty((0,1)\times S^1)$, $\alpha^\eta(t,\varphi)=a+\eta G(\eta t,\varphi)$, $u_1\in\mathbb R^J$, and let $u:\mathbb R\to\mathbb R^J$ solve
$$u'(\tau)=-\frac1{2\mu+1}B(G(\tau,\cdot))\,u(\tau),\qquad u=u_1\ \text{for }\tau\le0.\tag{5.2}$$
There are $\eta_0\in(0,1)$ and $C_1$, depending only on the base and on an upper bound for $\|G\|_{C^2}$, such that for $0<\eta\le\eta_0$ there is $\tilde v$ with $L_{\alpha^\eta}\tilde v=0$, $\tilde v-e^{-\mu t}u_1\cdot\varphi^a\in\mathcal H_{\mu-\gamma/2}$, and, with $\beta_j(t)=e^{\mu t}\int_{D_a}\tilde v\varphi_j^a$ and $v^\perp=\tilde v-e^{-\mu t}\beta\cdot\varphi^a$,
$$\sup_{t\in\mathbb R}|\beta(t)-u(\eta t)|\le C_1\eta^{1/2}|u_1|,\quad\|e^{\mu t}v^\perp\|_{H^2(\mathcal C)}\le C_1\eta^{1/2}|u_1|,\quad\beta(t)=\beta(1/\eta)\ \text{for }t\ge1/\eta.\tag{5.3}$$

*Proof.* $C$ denotes constants of the kind allowed for $C_1$; let $|u_1|=1$. Put $\zeta=\eta G(\eta t,\varphi)$, so $\|\zeta\|_{C^2}\le\eta\|G\|_{C^2}$, and $K=K_M\max(1,\|G\|_{C^2})$, $\kappa_-=\mu-K\eta$. For small $\eta$ Lemma 4 applies to every $\kappa\in[\mu-\gamma/2,\kappa_-]$, since the distance of $\kappa$ to $\Sigma(a)$ is at least $\min(\mu-\kappa,\gamma/2)\ge K\eta$. Define
$$\tilde v=e^{-\mu t}u_1\cdot\varphi^a+v_2,\qquad v_2=-L_\alpha^{-1}\big(E_\alpha(e^{-\mu t}u_1\cdot\varphi^a)\big).$$
The right side is supported in $0\le t\le1/\eta$, so it lies in all $L^2_\kappa$, and $v_2$ is the same function for all $\kappa\in[\mu-\gamma/2,\kappa_-]$. Clearly $L_\alpha\tilde v=0$.

*Step 1 (size).* In $L^2_{\kappa_-}$ the right side has norm $\le C\eta\cdot\eta^{-1/2}$, because $e^{\kappa_-t}e^{-\mu t}\le1$ for $t\ge0$ and the interval has length $1/\eta$. By Lemma 4 $\|v_2\|_{\mathcal H_{\kappa_-}}\le\frac{C}{K\eta}\eta^{1/2}\le C\eta^{-1/2}$. For $0\le t\le1/\eta$ we have $e^{\mu t}\le e^{K}e^{\kappa_-t}$. Therefore
$$\|e^{\mu t}\tilde v\|_{H^2((0,1/\eta)\times D_a)}\le C\eta^{-1/2}.\tag{5.4}$$

*Step 2 (equation for $\beta$).* From $L\tilde v=-E_\alpha\tilde v$ and $L(e^{-\mu t}\beta_j\varphi_j^a)=e^{-\mu t}(\beta_j''-(2\mu+1)\beta_j')\varphi^a_j$ we get
$$\beta''-(2\mu+1)\beta'=S,\qquad S_j=-e^{\mu t}\int_{D_a}(E_\alpha\tilde v)\varphi^a_j,\quad\operatorname{supp}S\subset[0,1/\eta],\quad\|S\|_{L^2}\le C\eta\cdot\eta^{-1/2}=C\eta^{1/2}.$$
For $t>1/\eta$, $\beta'$ is a multiple of $e^{(2\mu+1)t}$, and it is $0$ because $e^{\kappa_-t}v_2\in L^2$. So
$$\beta'(t)=-\int_0^\infty e^{-(2\mu+1)s}S(t+s)\,ds,\qquad\|\beta'\|_{L^2(\mathbb R)}\le C\eta^{1/2}.\tag{5.5}$$
For $t\le0$: $\beta'(t)=\beta'(0)e^{(2\mu+1)t}$, hence $|\beta'(0)|\le C\eta^{1/2}$; moreover $\beta(-\infty)=u_1$, because $e^{\kappa_-t}v_2\in L^2$ near $-\infty$ and $\kappa_-<\mu$. So $|\beta(t)-u_1|\le C\eta^{1/2}$ for $t\le0$.

*Step 3 (the other components).* $Lv^\perp=-(E_\alpha\tilde v)^\perp$, $v^\perp=v_2^\perp\in\mathcal H_{\kappa_-}$, and in the space without the components $J$ there is no exponent in $[\kappa_-,\mu]$. By Lemma 3 (consistency, weight $\mu$) and (5.4), $\|e^{\mu t}v^\perp\|_{H^2(\mathcal C)}\le C\gamma^{-1}\|e^{\mu t}E_\alpha\tilde v\|_{L^2}\le C\eta^{1/2}$.

*Step 4 (first order term).* In (4.1) each $t$-derivative of $\zeta$ carries an additional factor $\eta$. Hence $E_\alpha=\eta E^{(1)}[G(\eta t,\cdot)]+R$, where the coefficients of $R$ are $\le C\eta^2$ and $E^{(1)}[G]$ is the derivative at $\eta=0$ of the pull-back of $\Delta_S$ under $\psi\mapsto\psi+\eta\chi_0G$, that is $E^{(1)}[G]=[\Xi,\Delta_S]$ with the vector field $\Xi=\chi_0(\psi)G(\varphi)\partial_\psi$. (Pull-back: $(\Delta_S(w\circ Y_\eta^{-1}))\circ Y_\eta$, and $w\circ Y_\eta^{-1}=w-\eta\,\Xi w+O(\eta^2)$.) With $\Lambda=\mu(\mu+1)$ and Green's formula on $D_a$, whose outer normal derivative is $-\partial_\psi$,
$$\int_{D_a}(E^{(1)}[G]\varphi_i^a)\varphi_j^a=-\Lambda\int(\Xi\varphi_i^a)\varphi_j^a-\int\Delta_S(\Xi\varphi_i^a)\,\varphi_j^a=\int_{\partial D_a}(\Xi\varphi_i^a)\,\partial_n\varphi^a_j\,d\sigma=-B(G)_{ij}.$$
So $S=b+e_1$ with $b(t)=\eta B(G(\eta t,\cdot))\beta(t)$ and, by (5.4) and Step 3, $\|e_1\|_{L^2}\le C(\eta^2\eta^{-1/2}+\eta\,\eta^{1/2})\le C\eta^{3/2}$. Moreover $\|b'\|_{L^2}\le C(\eta^2\|\beta\|_{L^2(0,1/\eta)}+\eta\|\beta'\|_{L^2})\le C\eta^{3/2}$. Integrating by parts in (5.5),
$$\beta'(t)=-\frac{\eta}{2\mu+1}B(G(\eta t,\cdot))\beta(t)+e_2(t),\qquad\|e_2\|_{L^2(\mathbb R)}\le C\eta^{3/2},\qquad\int_0^{1/\eta}|e_2|\le C\eta .$$
Gronwall's inequality on $[0,1/\eta]$ for $\beta(t)-u(\eta t)$, whose value at $t=0$ is $O(\eta^{1/2})$, gives (5.3). ∎

**Lemma 6′ (every path can be followed).** Let $u:[0,1]\to\mathbb R^J\setminus\{0\}$ be smooth and $u'=0$ near $\tau=0,1$. For $u\neq0$ let $(Q_u)_{ij}=\cos a\int_0^{2\pi}D_u^2D_iD_j\,d\varphi$. Then $Q_u$ is positive definite, and $G(\tau,\varphi)=-D_{u(\tau)}(\varphi)D_{w(\tau)}(\varphi)$ with $w=(2\mu+1)Q_{u}^{-1}u'$ is in $C_c^\infty((0,1)\times S^1)$ and makes (5.2) true for this $u$.

*Proof.* $c\cdot Q_uc=\cos a\int D_u^2D_c^2>0$ for $c\ne0$ by (5.1). And $B(G)u=\cos a\,(\int GD_uD_i)_i=-Q_uw=-(2\mu+1)u'$. ∎

## 6. The transition lemma

**Lemma 7.** Let $(a,\mu)$ be a base with $a\le0.11$ and $0<\delta\le1/100$. There are $\varepsilon\in(0,\delta)$ and $T_*>0$ with the following properties. Let $a_1,a_2\in[0,1/8]$, $|a_i-a|\le\varepsilon$, and let $e_1,e_2\in\mathbb R^J$ be unit vectors ($e_2=e_1$ if $|J|=1$). Then

(i) $\nu_\ell(a_i)<\mu-\frac34\gamma$ for $\ell\in\mathcal L$, $|\nu_\ell(a_i)-\mu|<\frac18\gamma$ for $\ell\in J$, $\nu_\ell(a_i)>\mu+\frac34\gamma$ for all other labels;

and there is a family $\alpha_z\in C^\infty(\mathbb R\times S^1)$, $z\in\bar B:=\{z\in\mathbb R^J:|z|\le1/4\}$, with

(ii) $\alpha_z=a_1$ for $t\le\frac14T_*$, $\alpha_z=a_2$ for $t\ge T_*$, $\|\alpha_z-a\|_{C^2}\le\delta$, and $z\mapsto\alpha_z\in C^2$ is continuous;

(iii) for each $z$ there is exactly one function $V_z$, harmonic in $\Omega[\alpha_z]$, continuous on the closure, zero on the boundary, with
$$V_z=\sum_{j\in J}e_{1,j}r^{\nu_j(a_1)}\varphi_j^{a_1}+\sum_{i\in\mathcal L}q_i(z)r^{\nu_i(a_1)}\varphi_i^{a_1}+\sum_\ell c'_\ell r^{-\nu_\ell(a_1)-1}\varphi_\ell^{a_1}\quad(r>1),$$
$$V_z=\sum_{j\in J}U_j(z)r^{\nu_j(a_2)}\varphi_j^{a_2}+\sum_{\ell\notin J\cup\mathcal L}c_\ell r^{\nu_\ell(a_2)}\varphi_\ell^{a_2}\quad(r<e^{-T_*});$$

(iv) $|U(z)-e_2-z|\le1/8$ for all $z\in\bar B$;

(v) $H_{V_z}(3r/2)\ge(3/2)^{2\mu+1}H_{V_z}(r)$ for all $r>0$.

Here $\varepsilon,T_*$ depend only on the base and $\delta$, not on $a_1,a_2,e_1,e_2$.

*Proof.* *Step 1 (paths).* Let $\vartheta,\vartheta_2\in C^\infty(\mathbb R)$ be nondecreasing, $\vartheta=0$ for $\tau\le\frac14$, $\vartheta=1$ for $\tau\ge\frac12$, $\vartheta_2=0$ for $\tau\le\frac12$, $\vartheta_2=1$ for $\tau\ge\frac34$. If $|J|\ge2$ write $e_2=\cos\omega\,e_1+\sin\omega\,e'$ with $\omega\in[0,\pi]$ and a unit vector $e'\perp e_1$, and let $u_z(\tau)=\cos(\omega\vartheta(\tau))e_1+\sin(\omega\vartheta(\tau))e'+\vartheta_2(\tau)z$; if $|J|=1$ let $u_z=e_1+\vartheta_2z$. Then $\frac34\le|u_z|\le\frac54$, $u_z(0)=e_1$, $u_z(1)=e_2+z$. Let $G_z$ be given by Lemma 6′. It is smooth in $(\tau,\varphi,z)$, supported in $\frac14\le\tau\le\frac34$, and $\|G_z\|_{C^2}\le C_3$ with $C_3$ depending only on the base, because the derivatives of $u_z$ are bounded by absolute constants and $u\mapsto Q_u^{-1}$ is smooth on the compact shell. Put
$$\alpha_z(t,\varphi)=a+(1-\vartheta(\eta t))(a_1-a)+\vartheta(\eta t)(a_2-a)+\eta G_z(\eta t,\varphi),\qquad T_*=1/\eta .$$

*Step 2 (choice of $\eta$, equal caps).* Let first $a_1=a_2=a$; denote the objects by an upper index $0$. Lemma 6 with $G=G_z$, $u_1=e_1$ gives a function $V_z^0$; by Lemma 5 it has the expansions in (iii), with $U^0(z)=\beta(1/\eta)$, and $|U^0(z)-e_2-z|\le2C_1\eta^{1/2}$. In the flattened coordinates $d\omega$ becomes $(1+O(\eta))d\omega$, and $dy=e^{-3t}dt\,d\omega$, so with $s=\log(1/r)$
$$H_{V_z^0}(r)=(1+O(\eta))\int_s^\infty e^{-(2\mu+3)t}\big(|\beta(t)|^2+\|e^{\mu t}v^\perp(t,\cdot)\|^2_{L^2(D_a)}\big)dt=r^{2\mu+3}\Big(\frac{|u_z(\eta s)|^2}{2\mu+3}+O(\eta^{1/2})\Big)\tag{6.1}$$
uniformly in $s\in\mathbb R$ and $z,e_1,e_2$ (with $u_z=e_1$ for $\tau\le0$, $u_z=e_2+z$ for $\tau\ge1$); we used (5.3), $||u_z(\eta t)|^2-|u_z(\eta s)|^2|\le C\eta(t-s)$ and $\int_s^\infty e^{-(2\mu+3)(t-s)}\|e^{\mu t}v^\perp\|^2dt\le C\eta$. Since $|u_z|\ge3/4$, we can fix $\eta$, depending only on the base and $\delta$, so small that: $|U^0(z)-e_2-z|\le\frac1{16}$; $H_{V_z^0}(3r/2)\ge(3/2)^{2\mu+2}H_{V^0_z}(r)$ and $H_{V_z^0}(r)\ge cr^{2\mu+3}$ for all $r>0$, $c>0$; and $\eta C_3\le\delta_1$, where $\delta_1\le\delta/2$ is such that Lemma 4 applies with both weights $\kappa_0=\mu-\gamma/2$ and $\kappa_1=1/2$ whenever $\|\zeta\|_{C^2}\le2\delta_1$. (Note $\operatorname{dist}(\frac12,\Sigma(a))\ge\frac12$ by (C3).)

*Step 3 (choice of $\varepsilon$).* (i) holds for small $\varepsilon$ by (C2), (C3). (ii) holds if $C\varepsilon\le\delta_1$. Let $\chi_-\in C^\infty(\mathbb R)$, $\chi_-=1$ for $t\le-2$, $\chi_-=0$ for $t\ge-1$, let $P=\sum_je_{1,j}e^{-\nu_j(a_1)t}\varphi_j^{a_1}$ and
$$V_z=\chi_-P+W,\quad\tilde W=-L_{\alpha_z}^{-1}g\in\mathcal H_{\kappa_0},\quad g=L_{\alpha_z}((\chi_-P)\circ X_{\alpha_z})=\Big[\sum_je_{1,j}\big(\chi_-''-(2\nu_j(a_1)+1)\chi_-'\big)e^{-\nu_j(a_1)t}\varphi_j^{a_1}\Big]\circ X_{\alpha_z}.$$
$g$ is supported in $-2\le t\le-1$. By Lemma 5 and (i) ($\nu_i(a_1)<\kappa_0<\nu_j(a_1)$ for $i\in\mathcal L$, $j\in J$, and the same for $a_2$) $V_z$ has the two expansions in (iii); for $r>1$ they hold in the whole cone region because each component solves the same Euler equation there. *Uniqueness:* the difference $\Delta$ of two such functions is $O(r^{\max_{\mathcal L}\nu_i(a_1)})$ (or decays) at infinity and contains only exponents $>\kappa_0$ near $0$; by the $H^2$ estimate on unit pieces of the cylinder (interior and boundary estimates for a uniformly elliptic operator with smooth coefficients) $\tilde\Delta\in\mathcal H_{\kappa_0}$ and $L_{\alpha_z}\tilde\Delta=0$, so $\Delta=0$. In particular $V_z=V_z^0$ if $a_1=a_2=a$.

As $\varepsilon\to0$ we have, uniformly in $a_1,a_2,e_1,e_2,z$: $\|\alpha_z-\alpha_z^0\|_{C^2}\le C\varepsilon$, $g\to g^0$ in $L^2_{\kappa_0}$ by (C2), hence $\|\tilde W-\tilde W^0\|_{\mathcal H_{\kappa_0}}\to0$ by Lemma 4. Now $U_j(z)=\int_{T_*}^{T_*+1}e^{\nu_j(a_2)t}\int_{D_{a_2}}W\varphi_j^{a_2}d\omega dt\to U_j^0(z)$ uniformly, which gives (iv) for small $\varepsilon$.

(v): *Range $r\le\frac23e^{-T_*}$.* By (C4) and (i) the quotient is $\ge(3/2)^{2\mu-\gamma/4+3}\ge(3/2)^{2\mu+2}$. *Range $r\ge R_0$, $R_0$ large.* In $B_r$ the function $V_z$ differs from the function $P$ (extended to the whole cone over $D_{a_1}$) by a function with $L^2(B_r)$-norm $\le C(r^{\kappa_0+3/2}+1)$, because $\|\tilde W\|_{\mathcal H_{\kappa_0}}\le C$; while $\|P\|_{L^2(B_r)}\ge cr^{\mu-\gamma/8+3/2}$ for $r\ge1$ and $H_P(3r/2)\ge(3/2)^{2(\mu-\gamma/8)+3}H_P(r)$. Since $\kappa_0=\mu-\gamma/2$, the quotient for $V_z$ is $\ge(3/2)^{2\mu+1}$ for $r\ge R_0$, with $R_0$ independent of small $\varepsilon$ and of $a_i,e_i,z$. *Range $\frac23e^{-T_*}\le r\le R_0$.* Here $H_{V_z}(r)\to H_{V_z^0}(r)$ uniformly as $\varepsilon\to0$, and $H_{V^0_z}(r)$ is bounded below by a positive constant; so (v) follows from Step 2 for small $\varepsilon$. ∎

## 7. The insertion lemma

**Definition.** A *state* is $(\alpha,h,t_1,a_1,\nu)$, where
$\alpha\in C^\infty(\mathbb R\times S^1)$, $|\alpha|,|\alpha_t|,|\alpha_\varphi|\le1/4$, $\alpha=0$ for $t\le1$, $\alpha=a_1\in[0,1/8]$ for $t\ge t_1\ge1$; $h\in C(\overline{\Omega_1[\alpha]})$ is harmonic in $\Omega_1[\alpha]$ and zero on $S[\alpha]$; and for $|y|<e^{-t_1}$ we have $h=\sum_{\nu_\ell(a_1)\ge\nu}c_\ell r^{\nu_\ell(a_1)}\varphi^{a_1}_\ell$, where the vector $(c_\ell)_{\nu_\ell(a_1)=\nu}$ (the *leading vector*) is not zero. The number $\nu$ is the *leading exponent*.

**Lemma 8.** Let $\alpha$ be as in a state, $\kappa>0$, $\mathcal L=\{\ell:\nu_\ell(a_1)<\kappa\}$. For every $i\in\mathcal L$ there is $g_i\in C(\overline{\Omega_1[\alpha]})$, harmonic in $\Omega_1[\alpha]$, zero on $S[\alpha]$, with $g_i=r^{\nu_i(a_1)}\varphi_i^{a_1}+\sum_{\ell\notin\mathcal L}c_{i\ell}r^{\nu_\ell(a_1)}\varphi_\ell^{a_1}$ for $|y|<e^{-t_1}$.

*Proof.* Let $G=\Omega_1[\alpha]$, $\Gamma=\partial B_1\cap\Omega[\alpha]$ (an open half sphere), $\rho_1=e^{-t_1}$. For $g\in C_c^\infty(\Gamma)$ let $u$ be the harmonic function with boundary values $g$ on $\Gamma$ and $0$ on $S[\alpha]$, and $A_\ell(u)$ its coefficients near $0$. We show that $g\mapsto(A_i(u))_{i\in\mathcal L}$ is onto $\mathbb R^{\mathcal L}$. If not, there is $c\in\mathbb R^{\mathcal L}\setminus\{0\}$ with $\sum c_iA_i(u)=0$ for all $g$. Let $\xi(r)$ be a cut-off, $\xi=1$ for $r<\rho_1/3$, $\xi=0$ for $r>2\rho_1/3$, and
$$\mathcal S=\xi\,\sum_{i\in\mathcal L}\frac{c_i}{2\nu_i+1}r^{-\nu_i-1}\varphi_i^{a_1}+w,\qquad w\in H^1_0(G),\quad\Delta w=-\Delta\Big(\xi\sum_{i\in\mathcal L}\frac{c_i}{2\nu_i+1}r^{-\nu_i-1}\varphi_i^{a_1}\Big)\ \ (\text{bounded, compact support in }0<r<\rho_1).$$
$\mathcal S$ is harmonic in $G$, zero on $\partial G\setminus\{0\}$, and near $0$ it is $\sum\frac{c_i}{2\nu_i+1}r^{-\nu_i-1}\varphi_i+\sum_\ell W_\ell r^{\nu_\ell}\varphi_\ell$. Write $u=\hat g+u_0$, $\hat g\in C_c^\infty(\mathbb R^3)$ an extension of $g$ supported near $\operatorname{supp}g$, $u_0\in H_0^1(G)$. Let $\theta(r)$ be smooth, $\theta=0$ for $r<\rho/2$, $\theta=1$ for $r>\rho$, $\rho<\rho_1/3$. Since $\theta\mathcal S$ and $\theta u_0$ are in $H_0^1(G)$,
$$\int\nabla u\cdot\nabla(\theta\mathcal S)=0,\qquad\int\nabla\mathcal S\cdot\nabla(\theta u_0)=0,\qquad\int\nabla\mathcal S\cdot\nabla\hat g=\int_\Gamma g\,\partial_r\mathcal S\,d\sigma .$$
Adding the last two and subtracting the first, $\int(u\,\partial_r\mathcal S-\mathcal S\,\partial_ru)\theta'(r)\,dy=\int_\Gamma g\,\partial_r\mathcal S\,d\sigma$. By the expansions $r^2\int_{D_{a_1}}(u\,\partial_r\mathcal S-\mathcal S\,\partial_ru)d\omega=-\sum_{i\in\mathcal L}c_iA_i(u)$ for $r<\rho_1/3$. So $\int_\Gamma g\,\partial_r\mathcal S\,d\sigma=-\sum c_iA_i(u)=0$ for all $g$, and $\partial_r\mathcal S=0$ on $\Gamma$. Since also $\mathcal S=0$ on $\Gamma$, the extension of $\mathcal S$ by zero across $\Gamma$ is harmonic; so $\mathcal S$ vanishes near a point of $\Gamma$ and, $G$ being connected (Lemma 1), $\mathcal S\equiv0$. This contradicts the expansion near $0$. ∎

**Lemma 9 (insertion).** Let $(a,\mu)$ be a base with $a\le0.11$, $0<\delta\le1/100$, and $\varepsilon,T_*$ from Lemma 7. Let $(\alpha,h,t_1,a_1,\nu)$ be a state with $|a_1-a|\le\varepsilon$ and $\nu\in\{\nu_j(a_1):j\in J\}$. Let $a_2\in[0,1/8]$, $|a_2-a|\le\varepsilon$, $\ell_2\in J$. For all $\kappa'>0$ and $t_*\ge t_1$ there is a state $(\hat\alpha,\hat h,\hat t_1,a_2,\hat\nu)$ with $\hat\nu=\nu_{\ell_2}(a_2)$, whose leading vector is a multiple of the basis vector of $\ell_2$, and

(i) $\hat\alpha=\alpha$ for $t\le t_*$, and $|\hat\alpha-a|,|\hat\alpha_t|,|\hat\alpha_\varphi|\le\delta$ for $t\ge t_*$; $\hat t_1\ge t_*$;
(ii) $\sup_{B_1}|\hat h-h|\le\kappa'$;
(iii) $H_{\hat h}(3r/2)\ge(3/2)^{2\mu}H_{\hat h}(r)$ for $0<r\le\frac23e^{-t_1}$.

*Proof.* All claims are homogeneous in $(h,\hat h,\kappa')$, so we may multiply $h$ by a constant and assume that its leading vector is a unit vector. Extended by $0$ it is a vector $e_1\in\mathbb R^J$, because by Lemma 7(i) all labels with $\nu_\ell(a_1)=\nu$ are in $J$. Let $e_2\in\mathbb R^J$ be the basis vector of $\ell_2$, but $e_2=e_1$ if $|J|=1$. Take $\alpha_z,V_z$ from Lemma 7. Let $\lambda_i=\nu_i(a_1)$, $i\in\mathcal L$; then $\mathcal L=\{\ell:\nu_\ell(a_1)<\mu-\gamma/2\}$, and $g_i$ are the functions of Lemma 8. For $T\ge t_*+3$, $z\in\bar B$, $q\in\mathbb R^{\mathcal L}$ let
$$\hat\alpha_z(t,\varphi)=\alpha(t,\varphi)\ (t\le T),\quad\hat\alpha_z(t,\varphi)=\alpha_z(t-T,\varphi)\ (t\ge T);\qquad h_T^q=h+\sum_{i\in\mathcal L}q_ie^{-(\nu-\lambda_i)T}g_i\ \text{ on }\Omega_1[\alpha].$$
$\hat\alpha_z$ is smooth because $\alpha=a_1$ on $[t_1,T]$ and $\alpha_z=a_1$ on $(-\infty,T_*/4]$. Let $h^{q,z,T}\in C(\overline{\Omega_1[\hat\alpha_z]})$ be harmonic with boundary values $h_T^q$ on $|y|=1$ and $0$ on $S[\hat\alpha_z]$. Below $|q|\le Q$, where $Q$ is fixed in Step 3 and depends only on the family $V_z$; $C$ denotes constants that may depend on the state, on the base, on $T_*$ and $Q$, but not on $T,z,q$.

*Step 1 (bounds).* By (C4) $|h|\le C|y|^\nu$ and $|g_i|\le C|y|^{\lambda_i}$, so $|h_T^q|\le Ce^{-\nu T}$ for $|y|\le2e^{-T}$. For $e^{-T}\le|y|\le1$ the two domains coincide, and $w=h^{q,z,T}-h^q_T$ vanishes on the lateral boundary and on $|y|=1$. Let $m=\sup_{|y|=e^{-T}}|w|$. Comparison with the positive harmonic function $me^{-T}/|y|$ gives $|w|\le me^{-T}/|y|$. In particular $|h^{q,z,T}|\le\frac m2+Ce^{-\nu T}$ on $|y|=2e^{-T}$, hence by the maximum principle in $\Omega_1[\hat\alpha_z]\cap B_{2e^{-T}}$ also on $|y|\le2e^{-T}$; so $m\le\frac m2+2Ce^{-\nu T}$. We get
$$|h^{q,z,T}-h_T^q|\le Ce^{-\nu T}\frac{e^{-T}}{|y|}\ \ (e^{-T}\le|y|\le1),\qquad|h^{q,z,T}|\le Ce^{-\nu T}\ \ (|y|\le2e^{-T}).\tag{7.1}$$

*Step 2 (the limit $T\to\infty$).* Let $V^{q,z,T}(x)=e^{\nu T}h^{q,z,T}(e^{-T}x)$. For $|x|<e^{T-t_1}$ it lives on $\Omega[\alpha_z]$. Let $P^q=\sum_je_{1,j}r^{\nu_j(a_1)}\varphi_j^{a_1}+\sum_{i\in\mathcal L}q_ir^{\lambda_i}\varphi_i^{a_1}$ on the cone over $D_{a_1}$ and
$$V^{q,z}=\chi_-P^q+W^{q,z},\qquad\tilde W^{q,z}=-L_{\alpha_z}^{-1}\big(L_{\alpha_z}((\chi_-P^q)\circ X_{\alpha_z})\big)\in\mathcal H_{1/2}$$
(Lemma 4 with $\kappa_1=1/2$, see Step 2 of Lemma 7). $V^{q,z}$ is harmonic in $\Omega[\alpha_z]$, continuous on the closure, zero on the boundary, affine in $q$ and continuous in $z$ (locally uniformly in $x$). By Lemma 5 there is no exponent below $1/2$, so $V^{q,z}-P^q=\sum_\ell c'_\ell r^{-\nu_\ell-1}\varphi_\ell^{a_1}$ for $r>e^2$; this tends to $0$ at infinity by (F3), and the maximum principle gives $|V^{q,z}-P^q|\le C/|x|$ for $|x|\ge e^2$.

*Claim:* for every $R$, $\sup_{|x|\le R}|V^{q,z,T}-V^{q,z}|\to0$ as $T\to\infty$, uniformly in $z\in\bar B$, $|q|\le Q$. Indeed, for fixed $N\ge\max(R,e^2)$ and $|x|=N$, by (7.1),
$$|V^{q,z,T}-V^{q,z}|\le\frac CN+\big|e^{\nu T}h_T^q(e^{-T}x)-P^q(x)\big|+\frac CN .$$
For $T$ large the middle term consists of the terms $c_\ell e^{(\nu-\nu_\ell)T}|x|^{\nu_\ell}\varphi_\ell$ with $\nu_\ell>\nu$ and $q_ic_{i\ell}e^{(\lambda_i-\nu_\ell)T}|x|^{\nu_\ell}\varphi_\ell$ with $\ell\notin\mathcal L$, $\nu_\ell>\lambda_i$; it tends to $0$ uniformly on $|x|=N$. By the maximum principle in $\Omega[\alpha_z]\cap B_N$ the supremum over $|x|\le N$ is at most $2C/N+o(1)$. Let $T\to\infty$ and then $N\to\infty$.

*Continuity in $z$ for fixed $T$.* The graphs of $\hat\alpha_z$ differ only in the annulus $T\le t\le T+T_*$, where they are bounded in $C^2$; so in a neighbourhood of this annulus there is a uniform exterior ball condition with some radius $\varrho=\varrho(T)$. If $B(c,\varrho)$ is an exterior ball touching at the boundary point nearest to $y$, comparison with $2\varrho\,\sup|h^{q,z,T}|\,(\frac1\varrho-\frac1{|\cdot-c|})$ in $\Omega_1[\hat\alpha_z]\cap B(c,2\varrho)$ gives $|h^{q,z,T}(y)|\le C_T\operatorname{dist}(y,\partial\Omega_1[\hat\alpha_z])$. On the boundary of $\Omega_1[\hat\alpha_z]\cap\Omega_1[\hat\alpha_{z'}]$ the two solutions therefore differ by at most $C_T\|\alpha_z-\alpha_{z'}\|_{C^0}$, and by the maximum principle also inside.

*Step 3 (linear conditions).* For $\ell\in\mathcal L\cup J$ let $A^T_\ell(q,z)$ and $A_\ell(q,z)$ be the coefficients of $r^{\nu_\ell(a_2)}\varphi_\ell^{a_2}$ in the expansions of $V^{q,z,T}$ and $V^{q,z}$ in $|x|<e^{-T_*}$. They are affine in $q$, continuous in $(q,z)$, and $A^T_\ell\to A_\ell$ uniformly on $\{|q|\le Q\}\times\bar B$ by Step 2. Write $(A_i(q,z))_{i\in\mathcal L}=A^0(z)+\mathsf M(z)q$. The matrix $\mathsf M(z)$ is invertible: if $\mathsf M(z)q=0$, the solution with outer part $\sum q_ir^{\lambda_i}\varphi_i^{a_1}$ (that is $V^{q,z}-V^{0,z}$) has near $0$ only exponents $>\kappa_0=\mu-\gamma/2$ and at infinity only exponents $<\kappa_0$, so it is in the kernel of $L_{\alpha_z}$ on $\mathcal H_{\kappa_0}$, so it is $0$ and $q=0$. By continuity $|\mathsf M(z)^{-1}|$ is bounded on $\bar B$. Put $q(z)=-\mathsf M(z)^{-1}A^0(z)$. By the uniqueness in Lemma 7(iii), $V^{q(z),z}=V_z$, so $(A_j(q(z),z))_{j\in J}=U(z)$. Now fix $Q=1+\max_{\bar B}|q(z)|$. For $T$ large $\mathsf M^T(z)$ is invertible, $q^T(z)=-\mathsf M^T(z)^{-1}A^{0,T}(z)$ is continuous on $\bar B$, $q^T\to q$ uniformly, and
$$U^T(z):=(A_j^T(q^T(z),z))_{j\in J}\to U(z)\ \text{uniformly on }\bar B,\qquad |U^T(z)-e_2-z|\le\tfrac3{16}\ \ (T\ge T_0).$$

*Step 4 (Brouwer).* The map $z\mapsto z-(U^T(z)-e_2)$ is continuous from $\bar B$ to $\{|z|\le\frac3{16}\}\subset\bar B$. It has a fixed point $z^*$, and $U^T(z^*)=e_2$. Put $\hat\alpha=\hat\alpha_{z^*}$, $\hat h=h^{q^T(z^*),z^*,T}$, $\hat t_1=T+T_*$. For $|y|<e^{-\hat t_1}$ the expansion of $\hat h(y)=e^{-\nu T}V^{q^T(z^*),z^*,T}(e^Ty)$ has no component in $\mathcal L$, in $J$ only the component $\ell_2$ with a nonzero coefficient, and all other exponents are $>\mu+\frac34\gamma>\hat\nu$. So we have a state with the required leading exponent and leading vector. (i) follows from Lemma 7(ii) and $|a_1-a|\le\varepsilon<\delta$.

*Step 5 ((ii) and (iii)).* By (7.1), $|h|\le C|y|^\nu$ and boundedness of $g_i$: $\sup|\hat h-h|\le C(e^{-\nu T}+\max_ie^{-(\nu-\lambda_i)T})\to0$ as $T\to\infty$. For (iii) let $N\ge2$.
(a) $Ne^{-T}\le r\le\frac23e^{-t_1}$. By (7.1) and $|g_i|\le C|y|^{\lambda_i}$, for $Ne^{-T}\le\rho\le e^{-t_1}$
$$\|\hat h-h\|^2_{L^2(B_\rho)}\le C\Big[e^{-2(\nu+1)T}\rho+e^{-(2\nu+3)T}+\sum_ie^{-2(\nu-\lambda_i)T}\rho^{2\lambda_i+3}\Big]\le C\rho^{2\nu+3}\max_i\big(N^{-2(\nu-\lambda_i)}+N^{-2}\big),$$
while $H_h(\rho)\ge\rho^{2\nu+3}/(2\nu+3)$ and $H_h(3r/2)\ge(3/2)^{2\nu+3}H_h(r)$ by (C4). Since $2\nu+3\ge2\mu+2$, the quotient for $\hat h$ is $\ge(3/2)^{2\mu}$ if $N$ is large; fix such an $N$ (independent of $T$).
(b) $\frac23e^{-T-T_*}\le r\le Ne^{-T}$. By Step 2 and $q^T(z^*)-q(z^*)\to0$ the scaled function $V^{q^T(z^*),z^*,T}$ is uniformly close to $V_{z^*}$ on $|x|\le3N/2$ as $T\to\infty$, uniformly in the (unknown) value $z^*$. By (iv) of Lemma 7 $|U(z)|\ge\frac34-\frac18$, so $H_{V_z}(\rho)$ is bounded below by a positive constant for $\rho\ge\frac23e^{-T_*}$, uniformly in $z\in\bar B$. By Lemma 7(v) the quotient is $\ge(3/2)^{2\mu}$ for $T$ large.
(c) $r\le\frac23e^{-T-T_*}$. By (C4) the quotient is $\ge(3/2)^{2\hat\nu+3}\ge(3/2)^{2\mu+2}$. ∎

## 8. Climbing one level; proof of Theorem 1

**Lemma 10 (one level).** Let $b\ge200$ and $0<\delta\le1/100$. There are $n\in\mathbb N$, bases $(a^{(k)},\mu^{(k)})$, numbers $\sigma_0=0,\sigma_1,\dots,\sigma_n=0$ and labels $\ell^{(k)}$ ($1\le k\le n$) with $a^{(k)},\sigma_k\in[0,22/b]$, $\mu^{(k)}\ge b$, such that, starting from any state with $a_1=0$ and leading exponent $b$, Lemma 9 can be applied $n$ times, the $k$-th time with the base $(a^{(k)},\mu^{(k)})$, this $\delta$, $a_1=\sigma_{k-1}$, $a_2=\sigma_k$, $\ell_2=\ell^{(k)}$. The last state has $a_1=0$ and leading exponent $b+1$.

*Proof.* Let $p=b(b+1)/2$ and $a^*=a_b^*\le22/b$ from Lemma 2. For $a\in[0,a^*]$ let $\varepsilon^-(a)$, $\varepsilon^+(a)$ be the numbers $\varepsilon$ of Lemma 7 for the bases $(a,\mu_p(a))$, $(a,\mu_{p+1}(a))$ and this $\delta$. By compactness there are $0=\sigma_0<\sigma_1<\dots<\sigma_{n'}=a^*$ and $a^{(k)}\in[0,a^*]$ with $|\sigma_{k-1}-a^{(k)}|,|\sigma_k-a^{(k)}|\le\varepsilon^-(a^{(k)})$ for $k\le n'$. In the same way there are $a^*=\sigma_{n'}>\sigma_{n'+1}>\dots>\sigma_n=0$ and $a^{(k)}$ with $|\sigma_{k-1}-a^{(k)}|,|\sigma_k-a^{(k)}|\le\varepsilon^+(a^{(k)})$ for $n'<k\le n$. Put $\mu^{(k)}=\mu_p(a^{(k)})$ for $k\le n'$ and $\mu^{(k)}=\mu_{p+1}(a^{(k)})$ for $k>n'$. By monotonicity $\mu^{(k)}\ge\mu_p(0)=b$.

Let $k\le n'$, and let $J,\mathcal L$ belong to the base $(a^{(k)},\mu^{(k)})$. Then $|\mathcal L|<p\le|\mathcal L|+|J|$. By Lemma 7(i), for every $a'\in[0,1/8]$ with $|a'-a^{(k)}|\le\varepsilon^-(a^{(k)})$ the labels of $\mathcal L$ have smaller exponents, and the labels outside $\mathcal L\cup J$ larger exponents, than all labels of $J$. So $\mu_p(a')\in\{\nu_j(a'):j\in J\}$. We require that before the $k$-th step the leading exponent is $\mu_p(\sigma_{k-1})$ (true for $k=1$), and choose $\ell^{(k)}\in J$ with $\nu_{\ell^{(k)}}(\sigma_k)=\mu_p(\sigma_k)$; after the step the leading exponent is $\mu_p(\sigma_k)$. After $n'$ steps it is $\mu_p(a^*)=\mu_{p+1}(a^*)$. For $k>n'$ we argue in the same way with $p+1$ instead of $p$. At the end the leading exponent is $\mu_{p+1}(0)=b+1$. ∎

*Remark.* This is the only place where the crossing is used. The change from the lower to the upper branch needs no separate argument: the cluster $J$ at $a^*$ contains labels from both.

**Proof of Theorem 1.** Let $\epsilon>0$ be given. Fix $b_0\ge200$ with $50/b_0\le\epsilon$. For $b\ge b_0$ apply Lemma 10 with $\delta=\delta_b=1/(2b)$. Let $(a^j,\mu^j)$, $j=1,2,\dots$, be the bases for $b=b_0,b_0+1,b_0+2,\dots$ written one after another, and let $b(j)$ be the level to which step $j$ belongs. Each level has finitely many steps, so $b(j)\to\infty$.

*Initial state.* $\alpha_0=0$, $h_0=y_3\operatorname{Re}(y_1+iy_2)^{b_0-1}$, $t_0=1$, $a_1=0$, leading exponent $b_0$ ($h_0$ is a harmonic homogeneous polynomial of degree $b_0$ that vanishes for $y_3=0$).

*Step $j$.* Given the state number $j-1$, with data $\alpha_{j-1},h_{j-1},t_{j-1}$, put $r_{j-1}=\frac23e^{-t_{j-1}}$. Choose $\kappa_j\le2^{-j-2}\sup|h_0|$ so small that every function $\hat h$ on $B_1$ with $\sup|\hat h-h_{j-1}|\le\kappa_j$ satisfies
$$\frac{H_{\hat h}(3r/2)}{H_{\hat h}(r)}\ge(1-2^{-j-1})\frac{H_{h_{j-1}}(3r/2)}{H_{h_{j-1}}(r)}\qquad(r_{j-1}\le r\le\tfrac23).\tag{8.1}$$
This is possible since $H_{h_{j-1}}(r)\ge H_{h_{j-1}}(r_{j-1})>0$ and $|H_{\hat h}(r)^{1/2}-H_{h_{j-1}}(r)^{1/2}|\le C\kappa_j$. Lemma 9 with $t_*=t_{j-1}+1$ and $\kappa'=\kappa_j$ gives the state number $j$. Then $t_j\ge t_{j-1}+1$, $\alpha_j=\alpha_{j-1}$ for $t\le t_{j-1}+1$, and
$$H_{h_j}(3r/2)\ge(3/2)^{2b(j)}H_{h_j}(r)\qquad(0<r\le r_{j-1}).\tag{8.2}$$

*The domain.* $\alpha=\lim\alpha_j$ exists, is in $C^\infty(\mathbb R\times S^1)$, and $\alpha=\alpha_j$ for $t\le t_j+1$. For $t_{j-1}+1\le t\le t_j+1$ Lemma 9(i) and $a^j\le22/b(j)$ give $|\alpha|+|\alpha_t|+|\alpha_\varphi|\le22/b(j)+3\delta_{b(j)}\le25/b(j)$. So by Lemma 1 the function $f$ with $\Omega[\alpha]=\{y_3>f(y')\}$ is in $C^1(\mathbb R^2)\cap C^\infty(\mathbb R^2\setminus\{0\})$, $f(0)=0$, $\nabla f(0)=0$, $\sup|\nabla f|\le50/b_0\le\epsilon$. Since $\alpha=0$ for $t\le1$, $f(y')=0$ for $|y'|\ge e^{-1}$, in particular for $|y'|\ge1/2$.

*The function.* $\sum\kappa_j\le\frac14\sup|h_0|$, so the $h_j$ (extended by $0$, continuous on $\bar B_1$) converge uniformly to some $h\in C(\bar B_1)$ with $h\not\equiv0$. A point $y\ne0$ of $\bar B_1\setminus\Omega[\alpha]$ is outside $\Omega[\alpha_j]$ for all large $j$, so $h(y)=0$; also $h(0)=0$. A compact subset of $\Omega_f=\Omega_1[\alpha]$ has a positive distance to $0$ and is contained in $\Omega_1[\alpha_j]$ for large $j$; so $h$ is harmonic in $\Omega_f$.

*Doubling.* Let $r_j\le r\le r_{j-1}$. From (8.2) and (8.1) for the later steps, for $i\ge j$, $H_{h_i}(3r/2)\ge\prod_{k>j}(1-2^{-k-1})\,(3/2)^{2b(j)}H_{h_i}(r)$. The product is $\ge1/2$. For $i\to\infty$
$$H_h(3r/2)\ge\tfrac12(3/2)^{2b(j)}H_h(r)\qquad(r_j\le r\le r_{j-1}).\tag{8.3}$$
$H_h(r)>0$ for every $r>0$, because $h\not\equiv0$ is real analytic in the connected set $\Omega_f$. Since $r_j\to0$ and $b(j)\to\infty$, (8.3) and (1.1) give $\lim_{r\to0+}N_h(0,r)=+\infty$, and even $\lim_{r\to0+}H_h(3r/2)/H_h(r)=\infty$. ∎

## 9. Theorem 2 ($d\ge4$)

Let $f_3,h_3$ be the functions of Section 8 for $\epsilon$. Put $f(y_1,\dots,y_{d-1})=f_3(y_1,y_2)$ and $h(y)=h_3(y_1,y_2,y_d)$. Then $f\in C^1(\mathbb R^{d-1})$ is smooth outside $\{y_1=y_2=0\}$, $f(0)=0$, $\nabla f(0)=0$, $\sup|\nabla f|\le\epsilon$. If $y\in\overline{\Omega_f}$, then $x=(y_1,y_2,y_d)$ satisfies $|x|\le1$, $x_3\ge f_3(x')$, that is $x\in\overline{\Omega_{f_3}}$; so $h$ is continuous on $\overline{\Omega_f}$, harmonic in $\Omega_f$, not identically zero, and zero on $\overline{S_f}$. By Fubini, with $\omega$ the volume of the unit ball in $\mathbb R^{d-3}$,
$$\int_{B_r\cap\Omega_f}h^2=\omega\int_{B_r^{(3)}\cap\Omega_{f_3}}h_3(x)^2(r^2-|x|^2)^{(d-3)/2}dx .$$
The right side is $\le\omega r^{d-3}H_{h_3}(r)$. With $2r$ instead of $r$ it is $\ge\omega(\frac74r^2)^{(d-3)/2}H_{h_3}(\frac{3r}2)$, by restriction to $|x|\le3r/2$. Hence
$$N_h(0,r)\ge\log\frac{H_{h_3}(3r/2)}{H_{h_3}(r)}+\frac{d-3}2\log\frac74\ \longrightarrow\ +\infty.\ ∎$$
(The same holds at every point of $\{y_1=y_2=0\}\cap S_f$, because $h$ does not depend on $y_3,\dots,y_{d-1}$: in dimension $d$ the bad set can have dimension $d-3$.)

*Remark.* The statement of Theorem 1 alone (factor 2 instead of $3/2$) is not formally enough for this computation; (8.3) is used.

## 10. Corollary 3

Let $h$ be from Theorem 1 or 2 and $A>0$. There is $\rho_A\in(0,1/2)$ with $H_h(2r)\ge2^AH_h(r)$ for $r\le\rho_A$. Iteration gives $H_h(r)\le C_Ar^A$ for $0<r<1$. The function $|h|$, extended by zero, is subharmonic in $B_1$ (F3), so for $r\le1/2$
$$\sup_{B_r}|h|^2\le C_dr^{-d}H_h(2r)\le C\,r^{A-d}.$$
Take $A=2K+d$; for $\frac12<r<1$ use $\sup|h|<\infty$. So $\sup_{\Omega_f\cap B_r}|h|\le C_Kr^K$ for $0<r<1$.

(a) $x_0=0\in S_f\cap B_{1/4}$ and $\sup_{0<r<1/16}N_h(0,r)=\infty$, where $f\in C^1$ has Lipschitz constant $\le\epsilon$, $\epsilon$ arbitrary; for $d=3$ the function $f$ is smooth except at one point. So the supremum in the question is infinite.
(b) $h\not\equiv0$, $h=0$ on $S_f$, and $h$ vanishes at $0\in S_f$ of infinite order. ($\Omega_f$ itself has an edge at $|y|=1$, $y_d=f(y')$. If one wants a $C^1$ domain in the global sense, take a $C^1$ domain $\Omega'\subset\Omega_f$ with $\Omega'\cap B_{1/2}=\Omega_f\cap B_{1/2}$ and restrict $h$; it does not vanish identically there by analyticity, and it is zero on the open piece $S_f\cap B_{1/2}$ of $\partial\Omega'$.) ∎

## 11. Constants and order of choice

| Constant | depends on | uniform in |
|---|---|---|
| $22$ and $200$ in Lemma 2 | absolute | $b\ge200$ |
| $C_M,K_M,\varepsilon_M$ (Lemmas 3, 4) | $M$ | $a\in[0,1/8]$, $\kappa$ (dependence on $d$ explicit) |
| $\eta_0,C_1$ (Lemma 6) | base, bound for $\lVert G\rVert_{C^2}$ | $u_1$, $G$ in a bounded set |
| $C_3$ (bound for $\lVert G_z\rVert_{C^2}$) | base | $z\in\bar B$, unit vectors $e_1,e_2$ |
| $\eta=1/T_*$, then $\varepsilon$ and $R_0$ (Lemma 7) | base, $\delta$ | $a_1,a_2,e_1,e_2,z$, all $r>0$ |
| $Q$, $\sup\lvert\mathsf M(z)^{-1}\rvert$ (Lemma 9) | the fixed family $V_z$ | $z\in\bar B$ |
| $C$ in (7.1), $N$, $T_0$ (Lemma 9) | state, base, $T_*$, $Q$, $\kappa'$, $t_*$ | $z\in\bar B$, $\lvert q\rvert\le Q$; $C$ and $N$ do not depend on $T$ |
| $\varrho(T),C_T$ (continuity in $z$) | in addition $T$ | $z$; used only for continuity at fixed $T$ |
| $n$ (Lemma 10) | $b,\delta_b$ | – |
| $\kappa_j,T_j$ | everything chosen before step $j$ | – |

Order: $\epsilon\to b_0\to\delta_b\to$ for each level the function $\varepsilon^\pm(a)$ of the base, then the finite partition $\to$ for each step $e_1,e_2,V_z,Q\to\kappa_j\to N\to T_j$. No estimate is uniform in $b$ or $j$, and none is needed: a later step does not change the domain for $t\le t_{j-1}+1$, and it changes $h$ by less than $\kappa_j$, which is chosen after all earlier data. The only quantities that must be controlled for $j\to\infty$ are explicit: $a^j\le22/b(j)$, $\delta_{b(j)}$, $(3/2)^{2\mu^j}\ge(3/2)^{2b(j)}$, $\sum\kappa_j$ and $\prod(1-2^{-k-1})$.

## 12. Points where such a proof could break, and checks

1. *Count of conditions.* At the start of a move the coefficients of the exponents $\lambda_i$ below the cluster can be changed by $O(1)$ in scaled units at the cost $e^{-(\nu-\lambda_i)T}$ in $h$. Coefficients inside the cluster cannot be changed cheaply. After the move $|\mathcal L|+|J|$ coefficients are prescribed. The $|\mathcal L|$ first ones are solved with $q$ (the matrix $\mathsf M(z)$ is invertible because $\kappa_0$ is not an exponent), the $|J|$ others with the shape parameters $z$. If the shape had no parameters, already a splitting of a multiple exponent would destroy the argument; so the non-axisymmetric perturbation $G_z$ is essential.
2. *One-dimensional clusters.* For $|J|=1$ the leading coefficient cannot change its sign, and the lemma does not claim this ($e_2=e_1$).
3. *Infinite conical ends.* In Lemma 7 the outer cone is $D_{a_1}$, not $D_a$. An estimate uniform on the whole half-line needs a weight at a fixed distance from the cluster; therefore $\kappa_0=\mu-\gamma/2$ is used in Step 3, and the critical weight $\mu-K\eta$ only for equal caps in Lemma 6.
4. *All radii.* The lower bound for $H(3r/2)/H(r)$ is proved for every $r$, including the radii inside a transition (Lemma 7(v), Lemma 9(iii)); a bound only on a sequence of radii would give $\limsup$ instead of $\lim$.
5. *Consistency with positive results.* At level $b$ slopes of order $1/b$ are used, and $\sum1/b=\infty$. This leaves room for the known boundedness of the doubling index for $C^{1,Dini}$ boundaries: $\nabla f$ cannot have a Dini modulus here. The known almost monotonicity $N_h(0,r)\le(1+\varepsilon)N_h(0,2r)$, with $\varepsilon$ of the order of the Lipschitz constant (Section 13), allows with slopes $C/b$ and $N_h\sim b$ a growth of $N_h$ by a bounded amount per dyadic scale; the growth here is much slower. In $d=2$ the exponents $k\pi/(\pi-2a)$ of a sector are simple with fixed ratios, so there is no crossing; this agrees with the positive answer for $d=2$.
6. *Hadamard formula.* The sign in (5.2) plays no role, only that $G\mapsto B(G)u$ is onto for $u\ne0$. This is (5.1), which is elementary for caps.
7. *Unique continuation* is used only in the form: a harmonic function with zero Cauchy data on an open piece of a sphere vanishes (Lemma 8), and real analyticity.

## 13. Literature (after the proofs had been written and saved)

Sources: only arXiv pages, five arXiv source files and the arXiv listing interface, 01:49–01:52. No general web search was made, and no text of an older copy of this repository appeared.

* **The question in Corollary 3(a).** A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, *The sharp upper bound for the area of the nodal sets of Dirichlet Laplace eigenfunctions*, arXiv:2104.09012v1, Section 3.2. $H_h$ and $N_h$ are defined there exactly as in the statements file. After Lemma 4 ($N_h(x_0,r)\le(1+\varepsilon)N_h(x_0,2r)$ if the Lipschitz constant is small) the authors write: "Thus for $C^{1,Dini}$ domains, we know that the doubling index over balls centered on $\partial\Omega\cap B$ stays uniformly bounded. We do not know if this is still true for Lipschitz domains." So the reference in the statements file (remark after Lemma 4) is correct, and (a) answers it. I compared the arXiv version only, not the journal version.
* **The same question in the form of infinite order.** J. M. Gallegos, *Size of the zero set of solutions of elliptic PDEs near the boundary of Lipschitz domains with small Lipschitz constant*, arXiv:2201.12307v3 (Calc. Var., doi 10.1007/s00526-022-02426-x), "Further questions", last item: "Can there exist points with vanishing order $\infty$ in $\Sigma$ in the Lipschitz case?" Theorem 1 answers: yes, already for $C^1$ boundaries. This should be cited next to (b).
* D. Kriventsov, Z. Li, *Asymptotic expansions for harmonic functions at conical boundary points*, arXiv:2307.10517: at a boundary point with a tangent cone (Lipschitz graph) the doubling index has a limit in $[0,\infty]$, and the authors remark that infinite order is not excluded by their theorem. Theorem 1 shows that the value $\infty$ occurs with a half-space as tangent cone. (By their theorem $\limsup N_h=\infty$ would already give $\lim N_h=\infty$; the proof above does not use this.)
* **Compatibility.** Bounded doubling index for $C^{1,Dini}$ boundaries (Adolfsson–Escauriaza, Kukavica–Nyström, Kenig–Zhao, as quoted in the papers above): our $\nabla f$ has no Dini modulus. In the paper of Gallegos the order of vanishing is bounded outside a set of dimension $\le d-1-\epsilon$; our bad set is one point ($d=3$) or has dimension $d-3$ near $0$ ($d\ge4$).
* Different problems: the non-Dini examples of C. Kenig and Z. Zhao (arXiv:2212.01541) concern the size of the singular set (according to Kriventsov and Li the functions there still have unique blow-ups); G. Qin and W. Zhan (arXiv:2608.01683, abstract) treat the half-space without zero Dirichlet data.
* I found no paper that contains Theorem 1 (listing searches for: unique continuation at the boundary; boundary unique continuation; doubling index and boundary; vanishing order and boundary; nodal sets in Lipschitz domains; singular set and Dini). A search by words in titles and abstracts is of course no proof of novelty.

## 14. Suggestions for the statements (no corrections)

1. State the stronger conclusion $H_h(3r/2)/H_h(r)\to\infty$ (or $H_h(\lambda r)/H_h(r)\to\infty$ for the $\lambda$ one proves) in Theorem 1; then Theorem 2 follows by adding variables, while the statement with the factor 2 alone does not suffice formally.
2. In Theorem 2 one can add that $N_h(x,r)\to\infty$ at all points $x\in S_f$ with $x_1=x_2=0$.
3. Next to Corollary 3(b) cite the explicit question of Gallegos and the remark of Kriventsov and Li.
4. In Corollary 3(b) the word \"$C^1$ domain\" is meant locally, near the point $0$ (the set $\Omega_f$ has an edge on the unit sphere); see the remark in Section 10.

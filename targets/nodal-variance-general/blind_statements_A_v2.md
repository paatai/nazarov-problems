Curated by Paata Ivanisvili

# Statements for a blind reconstruction (target `nodal-variance-general`, problem N094), version 2

22 December 2026. Statements only. No proof, no hint. They replace `blind_statements_A.md` (version 1). Two groups, which can be given to different readers: Group I (Theorems 1–3, Corollaries 4–6) and Group II (Theorems 6–8, Corollaries 9–11, Theorem 12). In Group II Theorem 1 may be used.

## Definitions

$X$ is a closed $C^\infty$ Riemannian manifold of dimension $m\ge2$ (not necessarily connected), $d$ its distance ($d=\infty$ between different components), $V$ its volume measure, $\varrho_0=\frac12\operatorname{inj}(X)$. $L$ runs through an unbounded subset of $[1,\infty)$. For each $L$, $\ell_L\to X$ is a real line bundle with a metric and $f_L$ is a centred Gaussian random section of $\ell_L$ (for the trivial bundle: a random function). $N(f_L)$ is the number of connected components of the zero set $Z(f_L)$. The number of nodal domains is the number of components of $X\setminus Z(f_L)$.

For $p\in X$ choose a linear isometry $I_p:\mathbb R^m\to T_pX$ and a unit section $e_p$ of $\ell_L$ over the ball $B(p,\varrho_0)$; $E_p(v)=\exp_p(I_pv/L)$ and $F_{L,p}(v)=\langle f_L(E_pv),e_p(E_pv)\rangle$ for $|v|<\varrho_0L$ (*local fields*). $d_L=Ld$, $dV_L=L^mdV$, $U_L(p)=(F_{L,p}(0),\nabla F_{L,p}(0))\in\mathbb R^{m+1}$, $K_L(p,q)=\mathbb EF_{L,p}(0)F_{L,q}(0)$ (in frames; $|K_L|$ does not depend on them). $A,a>0$ are constants. A set $\mathcal P\subset X$ is *separated* if $d_L(p,q)\ge1$ for different $p,q\in\mathcal P$.

*Bessel constant.* $\mathcal H_L$ is the reproducing kernel space of $f_L$: the sections $h=\mathbb E[\zeta f_L]$, $\zeta$ in the closed linear span of the values of $f_L$, $\|h\|=(\mathbb E\zeta^2)^{1/2}$. $B_L$ is the smallest number with $\sum_{p\in\mathcal P}\sup_{d_L(p,q)\le1}|h(q)|^2\le B_L\|h\|^2$ for all $h\in\mathcal H_L$ and all separated $\mathcal P$.

- $(\mathrm S1)_k$: $|\partial_v^\alpha\partial_w^\beta\mathbb EF_{L,p}(v)F_{L,p}(w)|\le A^2$ for all $L,p$, $|v|,|w|\le1$, $|\alpha|,|\beta|\le k$ (continuous derivatives).
- $(\mathrm S2)$: $\operatorname{Cov}U_L(p)\ge a^2I$ and $\operatorname{Var}(\partial_v\partial_wF_{L,p}(0)|U_L(p))\ge a^2$ for all $L,p$ and all unit vectors $v,w$. $(\mathrm S2)_1$: only the first inequality.
- $(\mathrm S3)$: (i) $\sup_LB_L<\infty$; (ii) $\lim_{b\to\infty}\limsup_{L\to\infty}\sup_p\sup_{\mathcal P}\sum_{q\in\mathcal P,d_L(p,q)\ge b}\sup_{d_L(q,q')\le1}|K_L(p,q')|^2=0$.
- $(\mathrm S4)$: for almost every $p$ there is a function $k_p$ on $\mathbb R^m$ such that for suitable $I_p,e_p$ (depending on $L$) $\mathbb EF_{L,p}(v)F_{L,p}(w)\to k_p(v-w)$ for all $v,w$ as $L\to\infty$; $F_p$ is the stationary Gaussian field with covariance $k_p$, $\rho_p$ its spectral measure.
- $(\mathrm S5)$: for almost every $p$ there are $\varepsilon_p>0$ and a non-empty open set $O_p$ with $\rho_p\ge\varepsilon_p\mathbf 1_{O_p}d\xi$.

A *singular zero* is a common zero of a function and of its gradient. For a stationary Gaussian field $F$ on $\mathbb R^m$ with $C^3$ paths and non-degenerate $U=(F(0),\nabla F(0))$ let $G=F-\mathbb E[F(\cdot)U^T](\operatorname{Cov}U)^{-1}U$ ("$F$ conditioned to have a singular zero at $0$").

*Good functions.* Let $g\in C^3(\bar B_R)$, $g(0)=0$, $\nabla g(0)=0$. $g$ is *$R$-regular* if $D^2g(0)$ is invertible, $g$ has no other singular zero in $\bar B_R$, and $g|_{\partial B_R}$ has no singular zero. For small $r>0$, a function $p\in C^2(\bar B_R)$ with $p(0)>0$ and then small $\varepsilon>0$ let $a_R^\pm$ ($b_R^\pm$) be the number of the components of $\{g\pm\varepsilon p=0\}\cap\bar B_R$ that meet $\bar B_r$ and do not meet (do meet) $\partial B_R$; these numbers do not depend on small $r,\varepsilon$ and on $p$. $\mathsf{Good}_R$ is the set of the $R$-regular $g$ with $b_R^+\le1$, $b_R^-\le1$; $\mathsf j_R(g)=a_R^+-a_R^-$ on $\mathsf{Good}_R$.

## Group I

**Theorem 1.** Assume $(\mathrm S1)_3$ and $(\mathrm S2)$. There are $C$, $L_0$, depending only on $X,A,a$, such that for $L\ge L_0$: $\mathbb EN(f_L)^2<\infty$ and $\operatorname{Var}N(f_L)\le C\,B_L\,L^m$.

**Theorem 2.** Assume $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$, $(\mathrm S5)$. Then $L^{-m}\operatorname{Var}N(f_L)$ converges to a number $\sigma^2=\int_X\sigma^2(F_p)dV(p)\in(0,\infty)$, where $\sigma^2(F)$ depends only on the law of $F$, and $L^{-m/2}(N(f_L)-\mathbb EN(f_L))$ converges in law to $\mathcal N(0,\sigma^2)$. The same is true for the number of nodal domains. If $\pi:\tilde X\to X$ is a covering with $n_0<\infty$ sheets and $N_\pi$ is the number of components of $\pi^{-1}(Z(f_L))$, then the same is true for $N_\pi$ with $n_0^2\sigma^2$ in place of $\sigma^2$, and $\operatorname{Var}(n_0N(f_L)-N_\pi)=o(L^m)$. (The positivity of $\sigma^2$ is part of Group II.)

**Theorem 3.** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, whose spectral measure satisfies $\rho\ge\varepsilon\mathbf 1_Od\xi$ for some $\varepsilon>0$ and some non-empty open set $O$. Then $\mathbb P(G\in\mathsf{Good}_R)\to1$ as $R\to\infty$.

**Corollary 4.** (a) Let $f_n$ be Kostlan's ensemble of degree $n$ on $\mathbb S^m$, $m\ge2$ (covariance $(x\cdot y)^n$). Then $n^{-m/4}(N(f_n)-\mathbb EN(f_n))\Rightarrow\mathcal N(0,2|\mathbb S^m|\sigma^2_{BF}(m))$, where $\sigma_{BF}^2(m)$ is the constant $\sigma^2(F)$ of the field with covariance $e^{-|x|^2/2}$; for the number $N_n$ of the components in $\mathbb{RP}^m$: $n^{-m/4}(N_n-\mathbb EN_n)\Rightarrow\mathcal N(0,\frac12|\mathbb S^m|\sigma_{BF}^2(m))$. (b) The central limit theorem for the number of components $N_d$ of random real algebraic hypersurfaces $Z(s_d)\cap\mathbb R\mathcal X$ of a real projective manifold of complex dimension $m\ge2$ ($s_d$ the standard Gaussian vector of $\mathbb RH^0(\mathcal X,\mathcal L^d)$, $\mathcal L$ positive): $d^{-m/4}(N_d-\mathbb EN_d)\Rightarrow\mathcal N(0,\operatorname{vol}(\mathbb R\mathcal X)\sigma^2_{BF}(m))$, volume for the curvature metric.

**Corollary 5.** Let $(X,g)$ be closed and connected, $V_0\in C^\infty(X)$ real, $c=\max(1,1-\min V_0)$, $(-\Delta_g+V_0+c)\varphi_j=\tau_j^2\varphi_j$ a real orthonormal eigenbasis, and $\xi_j$ i.i.d. standard normal. Let $\chi_T:[0,\infty)\to\mathbb R$, $T\ge1$, vanish outside $[0,A]$, with $|\chi_T|\le A$ and total variation $\le A$, and let $\chi_T\to\chi$ almost everywhere, where $\chi$ is not $0$ almost everywhere. Let $f_T=\sum_j\chi_T(\tau_j/T)\xi_j\varphi_j$. Then $\operatorname{Var}N(f_T)\sim\sigma_\chi^2\operatorname{vol}(X)T^m$ with $\sigma_\chi^2>0$ depending only on $m,\chi$, and $T^{-m/2}(N(f_T)-\mathbb EN(f_T))\Rightarrow\mathcal N(0,\sigma_\chi^2\operatorname{vol}(X))$. In particular this holds for $f_T=\sum_{\alpha^2T^2\le\mu_j\le T^2}\xi_j\varphi_j$, $0\le\alpha<1$, $\mu_j=\tau_j^2-c$.

**Corollary 6.** Let $m\ge2$, $\chi:\mathbb R^m\to\mathbb R$ even, bounded, with compact support, continuous almost everywhere, not $0$ almost everywhere, and $f_L(x)=\sum_{k\in\mathbb Z^m}\chi(k/L)(\xi_k\cos k\cdot x+\eta_k\sin k\cdot x)$ on $\mathbb R^m/2\pi\mathbb Z^m$ with i.i.d. standard normal $\xi_k,\eta_k$. Then $\operatorname{Var}N(f_L)\sim\sigma^2L^m$ with $\sigma^2>0$ and $L^{-m/2}(N(f_L)-\mathbb EN(f_L))\Rightarrow\mathcal N(0,\sigma^2)$. In particular this holds for the frequencies in the cube $|k|_\infty\le L$ and in the ball $|k|\le L$.

## Group II

*Tame ensembles* (Nazarov–Sodin 2016): $f_L$ are functions with $\mathbb Ef_L^2=1$, the kernels are bounded in $C^{2,2}$ in the scale $1/L$, the covariance matrices of $L^{-1}\nabla f_L(x)$ are bounded below, and for almost every $x$ the scaled kernels have a translation invariant limit whose spectral measure has no atoms. Their theorem: $L^{-m}N(f_L)\to n_\infty(X)$ in $L^1$. $\nu(F)$ is the density of the nodal components of a stationary field $F$.

**Theorem 6.** (a) For a tame ensemble with $(\mathrm S1)_{2m+3}$, or with $(\mathrm S1)_{\lfloor m/2\rfloor+2}$ and $(\mathrm S2)$, $\operatorname{Var}N(f_L)=o(L^{2m})$. (b) For $m\ge2$ and every function $\varepsilon(L)\to0$ there is a tame ensemble $(f_L)_{L\in\mathbb N}$ on $\mathbb T^m$, with kernels bounded in $C^{k,k}$ for every $k$ in the scale $1/L$, with $n_\infty(\mathbb T^m)>0$ and $\operatorname{Var}N(f_L)\ge\varepsilon(L)L^{2m}$ for all large $L$. (c) For $m\ge4$ there is on every closed connected $X$ of dimension $m$ a tame ensemble with $\operatorname{Var}N(f_L)=\infty$ for all $L$.

**Theorem 7.** (a) Assume $(\mathrm S1)_3$, $(\mathrm S2)$ and $|K_L(p,q)|\le A(1+Ld(p,q))^{-\beta}$, $\beta>0$. Then for large $L$ $\operatorname{Var}N(f_L)\le CL^{2m-\beta}$ ($\beta<m$), $CL^m\log(2L)$ ($\beta=m$), $CL^m$ ($\beta>m$). (b) Let $f_T=\sum_{j\in W_T}\xi_j\varphi_j$ with $D_T$ orthonormal real eigenfunctions, $-\Delta\varphi_j=\lambda_j^2\varphi_j$, $\lambda_j\le AT$. If $D_T^{-1/2}f_T$ satisfies $(\mathrm S1)_3$, $(\mathrm S2)$ with $L=T$, then $\operatorname{Var}N(f_T)\le CT^{2m}/D_T$ for large $T$.

**Theorem 8.** Let $\kappa_L^0=\iint_{X\times X}K_L^2dVdV\to0$ and let $(f_L)$ be normalised ($K_L(p,p)=1$) with $(\mathrm S1)_4$, $(\mathrm S2)_1$, $(\mathrm S4)$. Suppose that for $p$ in a set of positive measure $\nu(F_p)>0$, $(F_p(0),\nabla F_p(0),F_p(x),\nabla F_p(x))$ is non-degenerate for every $x\ne0$, and $\liminf_{L\to\infty}\inf_{d_L(p,q)\ge r}\lambda_{\min}(\operatorname{Cov}(U_L(p),U_L(q)))>0$ for every $r>0$. Then there is $c>0$ with $\operatorname{Var}N(f_L)\ge c/\kappa_L^0$ for large $L$. The same holds for $N_\pi$ and for the number of nodal domains. Consequence: under $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$, $(\mathrm S5)$ $\operatorname{Var}N(f_L)\ge cL^m$ for large $L$.

**Lemma (existence of patterns).** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, a spectral measure without atoms, $(F(0),\nabla F(0),F(x),\nabla F(x))$ non-degenerate for $x\ne0$, and $\nu(F)>0$. Then there is $R$ with $\mathbb P(G\in\mathsf{Good}_R,\ \mathsf j_R(G)\ne0)>0$.

**Corollary 9.** Let $(X,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$. There is $w_*$ such that for $f_T=\sum_{T-w_T\le\lambda_j\le T}\xi_j\varphi_j$, $w_*\le w_T\le\frac12T$, and $T\ge T_0$: $c\,w_TT^{m-1}\le\operatorname{Var}N(f_T)\le C\,T^{m+1}/w_T$.

**Corollary 10.** For random spherical harmonics $f_n$ of degree $n$ on $\mathbb S^m$, $m\ge2$: $cn^{m-1}\le\operatorname{Var}N(f_n)\le Cn^{m+1}$ for large $n$.

**Corollary 11.** For arithmetic random waves on $\mathbb T^m$, $m\ge5$, with frequencies $|k|^2=n$, $T=\sqrt n$: $\operatorname{Var}N\le CT^{m+2}$ for large $n$.

**Theorem 12.** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, whose covariance tends to $0$ at infinity with its derivatives of order $\le2$, and whose spectral support contains an open set or a sphere about $0$. Let $N(R)$ be the number of the components of $\{F=\ell\}$ (or of $\{F\ge\ell\}$) that meet the cube $\Lambda_R$ of side $R$ but not its boundary. (The covariance formula of Beliaev, McAuley and Muirhead, Ann. Inst. H. Poincaré 61 (2025), Theorem 2, may be used.) (b) If the spectral measure has a density $\rho$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$, then $\operatorname{Var}N(R)\le CR^m$ for $R\ge1$. (c) If the spectral measure is $a(\omega)d\omega$ on the unit sphere with bounded $a$, then $\operatorname{Var}N(R)\le CR^{m+1}$.

## Group III (supplement; Theorem 3, Theorem 12 and the definitions above may be used)

Let $F$ be a centred stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, covariance $K$ and spectral measure $\mu$, $\mathcal H$ its reproducing kernel space. (B): there is $B_F<\infty$ with $\sum_{p\in\mathcal P}\sup_{|q-p|\le1}|h(q)|^2\le B_F\|h\|^2$ for all $h\in\mathcal H$ and all $\mathcal P\subset\mathbb R^m$ with mutual distances $\ge1$. (O): $\mu\ge\varepsilon_0\mathbf 1_Od\xi$ for some $\varepsilon_0>0$ and a non-empty open set $O$. (B) holds if $\mu$ has a density $\rho$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$, or if $\sup_{|y-x|\le1}|K(y)|$ is integrable.

For a level $\ell$ let $N_R$ be the number of components of $\{F=\ell\}$ (or of $\{F\ge\ell\}$) contained in the interior of $\Lambda_R=[-\frac R2,\frac R2]^m$, and $V_R=\operatorname{Var}\int_{\Lambda_R}F$. It is known that $\operatorname{Var}N_R\ge c'R^m$ for large $R$ (sheet N225, Theorem B); this may be used.

**Theorem 13.** Assume (B) and (O). There are $c\in\mathbb R$ and $\sigma_o^2\ge0$, depending on $F$, $\ell$ and the kind of the count, with $\operatorname{Var}N_R=c^2V_R+\sigma_o^2R^m+o(R^m)$, $V_R\le CR^m$, and $(N_R-\mathbb EN_R)/(\operatorname{Var}N_R)^{1/2}\Rightarrow\mathcal N(0,1)$ as $R\to\infty$. For the components of $\{F=0\}$ $c=0$. If $c=0$, or if $\rho$ has a limit at $\xi=0$, then $R^{-m}\operatorname{Var}N_R$ converges to a positive number.

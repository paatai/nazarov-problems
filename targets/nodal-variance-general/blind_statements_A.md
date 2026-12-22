Curated by Paata Ivanisvili

# Statements for a blind reconstruction (target `nodal-variance-general`, problem N094)

22 December 2026. Statements only. No proof, no hint. Two groups, which can be given to different readers: Group I (Theorems 1–3, Corollaries 4, 5) and Group II (Theorems 6–8, Corollaries 9–11). In Group II Theorem 1 may be used.

## Definitions

$X$ is a closed $C^\infty$ Riemannian manifold of dimension $m\ge2$ (not necessarily connected), $d$ its distance ($d=\infty$ between different components), $V$ its volume measure, $\varrho_0=\frac12\operatorname{inj}(X)$. $L$ runs through an unbounded subset of $[1,\infty)$. For each $L$, $\ell_L\to X$ is a real line bundle with a metric and $f_L$ is a centred Gaussian random section of $\ell_L$ (for the trivial bundle: a random function). $N(f_L)$ is the number of connected components of the zero set $Z(f_L)$. The number of nodal domains is the number of components of $X\setminus Z(f_L)$.

For $p\in X$ choose a linear isometry $I_p:\mathbb R^m\to T_pX$ and a unit section $e_p$ of $\ell_L$ over the ball $B(p,\varrho_0)$; $E_p(v)=\exp_p(I_pv/L)$ and $F_{L,p}(v)=\langle f_L(E_pv),e_p(E_pv)\rangle$ for $|v|<\varrho_0L$ (*local fields*). $d_L=Ld$, $dV_L=L^mdV$, $U_L(p)=(F_{L,p}(0),\nabla F_{L,p}(0))\in\mathbb R^{m+1}$, $J_L(p,q)=\mathbb EU_L(p)U_L(q)^T$, $K_L(p,q)=\mathbb EF_{L,p}(0)F_{L,q}(0)$, $|J_L|$ the Hilbert–Schmidt norm. $A,a>0$ are constants.

- $(\mathrm S1)_k$: $|\partial_v^\alpha\partial_w^\beta\mathbb EF_{L,p}(v)F_{L,p}(w)|\le A^2$ for all $L,p$, $|v|,|w|\le1$, $|\alpha|,|\beta|\le k$ (continuous derivatives).
- $(\mathrm S2)$: $\operatorname{Cov}U_L(p)\ge a^2I$ and $\operatorname{Var}(\partial_v\partial_wF_{L,p}(0)|U_L(p))\ge a^2$ for all $L,p$ and all unit vectors $v,w$. $(\mathrm S2)_1$: only the first inequality.
- $(\mathrm S3)$: $\lim_{b\to\infty}\limsup_{L\to\infty}\sup_p\int_{\{q:d_L(p,q)\ge b\}}|J_L(p,q)|dV_L(q)=0$.
- $(\mathrm S4)$: for almost every $p$ there is a function $k_p$ on $\mathbb R^m$ such that for suitable $I_p,e_p$ (depending on $L$) $\mathbb EF_{L,p}(v)F_{L,p}(w)\to k_p(v-w)$ for all $v,w$ as $L\to\infty$; $F_p$ is the stationary Gaussian field with covariance $k_p$.

A *singular zero* is a common zero of a function and of its gradient. For a stationary Gaussian field $F$ on $\mathbb R^m$ with $C^3$ paths and non-degenerate $U=(F(0),\nabla F(0))$ let $G=F-\mathbb E[F(\cdot)U^T](\operatorname{Cov}U)^{-1}U$ ("$F$ conditioned to have a singular zero at $0$").

*Good functions.* Let $g\in C^3(\bar B_R)$, $g(0)=0$, $\nabla g(0)=0$. $g$ is *$R$-regular* if $D^2g(0)$ is invertible, $g$ has no other singular zero in $\bar B_R$, and $g|_{\partial B_R}$ has no singular zero. For small $r>0$, a function $p\in C^2(\bar B_R)$ with $p(0)>0$ and then small $\varepsilon>0$ let $a_R^\pm$ ($b_R^\pm$) be the number of the components of $\{g\pm\varepsilon p=0\}\cap\bar B_R$ that meet $\bar B_r$ and do not meet (do meet) $\partial B_R$; these numbers do not depend on small $r,\varepsilon$ and on $p$. $\mathsf{Good}_R$ is the set of the $R$-regular $g$ with $b_R^+\le1$, $b_R^-\le1$; $\mathsf j_R(g)=a_R^+-a_R^-$ on $\mathsf{Good}_R$. $F$ has the property **(LU)** if $\mathbb P(G\in\mathsf{Good}_R)\to1$ as $R\to\infty$.

## Group I

**Theorem 1.** Assume $(\mathrm S1)_3$ and $(\mathrm S2)$. There are $C$, $L_0$, depending only on $X,A,a$, such that for $L\ge L_0$: $\mathbb EN(f_L)^2<\infty$ and
$$\operatorname{Var}N(f_L)\le C\iint_{X\times X}(|K_L|+|J_L|^2)\,dV_L\,dV_L\le C'L^{2m}\Big(\iint_{X\times X}|J_L|^2\,dV\,dV\Big)^{1/2}.$$

**Theorem 2.** Assume $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$ and that $F_p$ has the property (LU) for almost every $p$. Then $L^{-m}\operatorname{Var}N(f_L)$ converges to a number $\sigma^2=\int_X\sigma^2(F_p)dV(p)\in[0,\infty)$, where $\sigma^2(F)$ depends only on the law of $F$, and $L^{-m/2}(N(f_L)-\mathbb EN(f_L))$ converges in law to $\mathcal N(0,\sigma^2)$. The same is true for the number of nodal domains. If $\pi:\tilde X\to X$ is a covering with $n_0<\infty$ sheets and $N_\pi$ is the number of components of $\pi^{-1}(Z(f_L))$, then the same is true for $N_\pi$ with $n_0^2\sigma^2$ in place of $\sigma^2$, and $\operatorname{Var}(n_0N(f_L)-N_\pi)=o(L^m)$. If the covariance $k_p$ is a Schwartz function for almost every $p$, then $\sigma^2(F_p)$ is the limit of $R^{-m}\operatorname{Var}$ of the number of the components of $Z(F_p)$ contained in a cube of side $R$, and $\sigma^2>0$. (The existence and the positivity of the last limit for one stationary field with an integrable covariance may be used as known.)

**Theorem 3.** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with covariance $k$. $F$ has the property (LU) in each of the following cases. (a) $k\in C^8$, $k,\nabla k,\nabla^2k\in L^1$, $U$ is non-degenerate, $\int k>0$. (b) $F=\sum_{j\le J_0}q_j*W_j$ with independent white noises $W_j$ and real Schwartz functions $q_j$, not all $0$. (It is enough to treat $J_0=1$.)

**Corollary 4.** (a) Let $f_n$ be Kostlan's ensemble of degree $n$ on $\mathbb S^m$, $m\ge2$ (covariance $(x\cdot y)^n$). Then $n^{-m/4}(N(f_n)-\mathbb EN(f_n))\Rightarrow\mathcal N(0,2|\mathbb S^m|\sigma^2_{BF}(m))$, where $\sigma_{BF}^2(m)$ is the constant $\sigma^2(F)$ of the field with covariance $e^{-|x|^2/2}$; for the number $N_n$ of the components in $\mathbb{RP}^m$: $n^{-m/4}(N_n-\mathbb EN_n)\Rightarrow\mathcal N(0,\frac12|\mathbb S^m|\sigma_{BF}^2(m))$. (b) The central limit theorem for the number of components $N_d$ of random real algebraic hypersurfaces $Z(s_d)\cap\mathbb R\mathcal X$ of a real projective manifold of complex dimension $m\ge2$ ($s_d$ the standard Gaussian vector of $\mathbb RH^0(\mathcal X,\mathcal L^d)$, $\mathcal L$ positive): $d^{-m/4}(N_d-\mathbb EN_d)\Rightarrow\mathcal N(0,\operatorname{vol}(\mathbb R\mathcal X)\sigma^2_{BF}(m))$, volume for the curvature metric.

**Corollary 5.** Let $(X,g)$ be closed and connected, $V_0\in C^\infty(X)$ real, $V_0+c\ge1$, $(-\Delta_g+V_0+c)\varphi_j=\tau_j^2\varphi_j$ a real orthonormal eigenbasis, $\chi\in C_c^\infty(\mathbb R)$ even, $\chi\not\equiv0$, $f_T=\sum_j\chi(\tau_j/T)\xi_j\varphi_j$ with i.i.d. standard normal $\xi_j$. Then $\operatorname{Var}N(f_T)\sim\sigma_\chi^2\operatorname{vol}(X)T^m$ with $\sigma_\chi^2>0$, and $T^{-m/2}(N(f_T)-\mathbb EN(f_T))\Rightarrow\mathcal N(0,\sigma_\chi^2\operatorname{vol}(X))$.

## Group II

*Tame ensembles* (Nazarov–Sodin 2016): $f_L$ are functions with $\mathbb Ef_L^2=1$, the kernels are bounded in $C^{2,2}$ in the scale $1/L$, the covariance matrices of $L^{-1}\nabla f_L(x)$ are bounded below, and for almost every $x$ the scaled kernels have a translation invariant limit whose spectral measure has no atoms. Their theorem: $L^{-m}N(f_L)\to n_\infty(X)$ in $L^1$. $\nu(F)$ is the density of the nodal components of a stationary field $F$.

**Theorem 6.** (a) For a tame ensemble with $(\mathrm S1)_{2m+3}$, or with $(\mathrm S1)_3$ and $(\mathrm S2)$, $\operatorname{Var}N(f_L)=o(L^{2m})$. (b) For $m\ge2$ and every function $\varepsilon(L)\to0$ there is a tame ensemble $(f_L)_{L\in\mathbb N}$ on $\mathbb T^m$, with kernels bounded in $C^{k,k}$ for every $k$ in the scale $1/L$, with $n_\infty(\mathbb T^m)>0$ and $\operatorname{Var}N(f_L)\ge\varepsilon(L)L^{2m}$ for all large $L$. (c) For $m\ge4$ there is on every closed connected $X$ of dimension $m$ a tame ensemble with $\operatorname{Var}N(f_L)=\infty$ for all $L$.

**Theorem 7.** Assume $(\mathrm S1)_3$, $(\mathrm S2)$. (a) If $|J_L(p,q)|\le A(1+Ld(p,q))^{-\beta}$, $\beta>0$, then for large $L$ $\operatorname{Var}N(f_L)\le CL^{2m-\beta}$ ($\beta<m$), $CL^m\log(2L)$ ($\beta=m$), $CL^m$ ($\beta>m$). (b) Let $f_T=\sum_{j\in W_T}\xi_j\varphi_j$ with $D_T$ orthonormal real eigenfunctions, $-\Delta\varphi_j=\lambda_j^2\varphi_j$, $\lambda_j\le AT$. If $D_T^{-1/2}f_T$ satisfies the hypotheses with $L=T$, then $\operatorname{Var}N(f_T)\le CT^{2m}D_T^{-1/2}$.

**Theorem 8.** Let $\kappa_L^0=\iint_{X\times X}K_L^2dVdV\to0$ and let $(f_L)$ be normalised ($K_L(p,p)=1$) with $(\mathrm S1)_4$, $(\mathrm S2)_1$, $(\mathrm S4)$. Suppose that for $p$ in a set of positive measure $\nu(F_p)>0$, $(F_p(0),\nabla F_p(0),F_p(x),\nabla F_p(x))$ is non-degenerate for every $x\ne0$, and $\liminf_{L\to\infty}\inf_{d_L(p,q)\ge r}\lambda_{\min}(\operatorname{Cov}(U_L(p),U_L(q)))>0$ for every $r>0$. Then there is $c>0$ with $\operatorname{Var}N(f_L)\ge c/\kappa_L^0$ for large $L$. The same holds for $N_\pi$ and for the number of nodal domains. Consequence: under $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$ $\operatorname{Var}N(f_L)\ge cL^m$ for large $L$.

**Lemma (existence of patterns).** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, a spectral measure without atoms, $(F(0),\nabla F(0),F(x),\nabla F(x))$ non-degenerate for $x\ne0$, and $\nu(F)>0$. Then there is $R$ with $\mathbb P(G\in\mathsf{Good}_R,\ \mathsf j_R(G)\ne0)>0$.

**Corollary 9.** Let $(X,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$. There is $w_*$ such that for $f_T=\sum_{T-w_T\le\lambda_j\le T}\xi_j\varphi_j$, $w_*\le w_T\le\frac12T$, and $T\ge T_0$: $c\,w_TT^{m-1}\le\operatorname{Var}N(f_T)\le CT^{2m}(w_TT^{m-1})^{-1/2}$.

**Corollary 10.** For random spherical harmonics $f_n$ of degree $n$ on $\mathbb S^m$, $m\ge2$: $cn^{m-1}\le\operatorname{Var}N(f_n)\le Cn^{(3m+1)/2}$ for large $n$.

**Corollary 11.** For arithmetic random waves on $\mathbb T^m$, $m\ge5$, with frequencies $|k|^2=n$, $T=\sqrt n$: $\operatorname{Var}N\le CT^{(3m+2)/2}$ for large $n$.

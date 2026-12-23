Curated by Paata Ivanisvili

# Statements for a blind reconstruction: `constructor_A4.md` (target `nodal-variance-general`; sheet N225, Question 2)

22 December 2026. Hypotheses, claims, and the facts that may be used. No proof, no hint. The file is self-contained. A blind reader does not open other files of this folder. The claims are independent of the results of `constructor_A_v2.md` and `constructor_A2_v2.md`. Order of priority, if time is short: Claims 2, 8, 6, 7, 5, 4, 1, 3, 9.

## 1. Setting

$F$ is a centred stationary Gaussian field on $\mathbb R^m$, $m\ge2$, $K(x)=\mathbb EF(0)F(x)=\int e^{ix\cdot\xi}d\mu(\xi)$ its covariance, $\mu$ its spectral measure (finite and symmetric), $U=(F(0),\nabla F(0))$, $p_U$ the density of $U$. $F(x)=\int e^{ix\cdot\xi}dZ(\xi)$ with the spectral process $Z$, $\mathbb E|Z(E)|^2=\mu(E)$. $\mathcal H$ is the reproducing kernel space of $F$: the functions $h(q)=\mathbb E[\zeta F(q)]$, $\zeta$ in the closed linear span of the values of $F$ in $L^2(\mathbb P)$, with $\|h\|=(\mathbb E\zeta^2)^{1/2}$.

**(A)** $F$ has $C^3$ paths; $\partial^\alpha K(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le2$; for $x\ne0$ the vector $(F(0),\nabla F(0),F(x),\nabla F(x))$ is non-degenerate, and for every unit vector $v$ the vector $(F(0),\nabla F(0),\partial_v\nabla F(0),\partial_v^3F(0))$ is non-degenerate.

(The last two conditions hold if the support of $\mu$ contains a non-empty open set or a sphere about $0$, and also if $\mu$ is not singular with respect to Lebesgue measure. This may be used.)

*Windows.* $W$ is the cube $[-\frac12,\frac12]^m$ or the closed unit ball of $\mathbb R^m$, and $\Lambda_R=RW$, $R\ge1$. All claims are for both windows. $\mathsf C_R=[-\frac R2,\frac R2]^m$.

*Counts.* $\ell\in\mathbb R$ is a level, $\star\in\{\mathrm{LS},\mathrm{ES}\}$; $N_R=N_R(\ell)$ is the number of the connected components of $\{F=\ell\}$ ($\star=\mathrm{LS}$), respectively of $\{F\ge\ell\}$ ($\star=\mathrm{ES}$), that are contained in the interior of $\Lambda_R$. $V_R=\operatorname{Var}\int_{\Lambda_R}F\,dx$. "Nodal components" means $\star=\mathrm{LS}$, $\ell=0$.

*The constant $B(R)$, $R\ge1$,* is the smallest number with
$$\sum_{p\in\mathcal P}\ \sup_{q\in\mathsf C_R,\,|q-p|\le1}|h(q)|^2\le B(R)\|h\|^2\quad\text{for all }h\in\mathcal H\text{ and all }\mathcal P\subset\mathsf C_R\text{ with mutual distances}\ge1 .$$

*The jump.* Let $g\in C^2(\mathbb R^m)$ have a non-degenerate critical point at $0$ with $g(0)=0$ and no other critical point with the value $0$. For a bounded open set $\mathcal D\ni0$ let $\sigma^{\mathcal D}(g)$ be the number of the components of $\{g+\varepsilon p=0\}$ (for $\star=\mathrm{ES}$: of $\{g+\varepsilon p\ge0\}$) that are contained in $\mathcal D$ minus the same number for $g-\varepsilon p$; here $p\in C_c^\infty$ has its support in a small neighbourhood of $0$, $p\ge0$, $p(0)>0$, and $\varepsilon>0$ is small.

*Conditioned fields.* $G^\ell(y)=F(y)-\ell-\mathbb E[F(y)U^T](\operatorname{Cov}U)^{-1}(U-(\ell,0)^T)$: the field $F-\ell$ under the condition $F(0)=\ell$, $\nabla F(0)=0$.

## 2. Claims

**Claim 1 (stabilisation of the jump).** For $g$ as above there are $J_\infty(g)\in\{-1,0,1\}$ and $r<\infty$ such that $\sigma^{\mathcal D}(g)=J_\infty(g)$ for every bounded open set $\mathcal D$ that contains the closed ball of radius $r$ about $0$. Under (A) $G^\ell$ is almost surely such a function $g$. Put
$$c(\ell)=c_\star(\ell)=p_U(\ell,0)\,\mathbb E\big[J_\infty(G^\ell)\,|\det D^2G^\ell(0)|\big].$$

**Claim 2 (Theorem 15).** Assume (A); $\ell$ and $\star$ are arbitrary.
- (a) There is a real even function $\varphi\in L^2(\mu)$, which depends only on $\mu,\ell,\star$, such that with
$$Q_R=\iint\Big|\int_{\Lambda_R}e^{ix\cdot(\xi-\eta)}dx\Big|^2\varphi(\xi)^2\,d\mu(\xi)\,d\mu(\eta)$$
the projections $J_q$ to the Wiener chaos of order $q$ satisfy, as $R\to\infty$,
$$\mathbb E\Big|J_1(N_R)-c(\ell)\int_{\Lambda_R}F\,dx\Big|^2=o(B(R)R^m),\qquad\operatorname{Var}J_2(N_R)=\tfrac12Q_R+o(B(R)R^m).$$
Moreover $B(R)=o(R^m)$, and $\operatorname{Var}N_R$, $V_R$ and $Q_R$ are at most $CB(R)R^m$ for $R\ge1$. For every bounded even Borel function $b$, with $(M_bF)(x)=\int b(\xi)e^{ix\cdot\xi}dZ(\xi)$,
$$\int\varphi\,b\,d\mu=p_U(\ell,0)\,\mathbb E\big[J_\infty(F-\ell)\,|\det D^2F(0)|\,(M_bF)(0)\ \big|\ U=(\ell,0)\big];\qquad\text{in particular }\int\varphi\,d\mu=\ell\,c(\ell).$$
- (b) If $B(R)\to\infty$, then $\operatorname{Var}N_R=c(\ell)^2V_R+\tfrac12Q_R+o(B(R)R^m)$.
- (c) If $B(R)\to\infty$ and $\liminf_{R\to\infty}(c(\ell)^2V_R+\frac12Q_R)/(B(R)R^m)>0$, then $(N_R-\mathbb EN_R)/(\operatorname{Var}N_R)^{1/2}$ converges in law to $\mathcal N(0,1)$.

**Claim 3 (Proposition 16).** Under (A) $\nu_\star(\ell)=\lim_{R\to\infty}|\Lambda_R|^{-1}\mathbb EN_R(\ell)$ exists for every $\ell$ and is the same for both windows; $\nu_\star$ is Lipschitz continuous, $\nu_\star(\ell)\to0$ as $\ell\to\infty$, and $\nu_\star'(\ell)=-c_\star(\ell)$ for almost every $\ell$, and at every point of an interval on which $c_\star$ is continuous. $c_{\mathrm{LS}}(0)=0$.

**Claim 4 (Corollary 18).** Assume (A), $R^{-m}V_R\to\infty$, and $\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|\,du\le C_0R^{-m}V_R$ for large $R$. Then for every $\ell$ and both counts $\mathbb E|N_R-\mathbb EN_R-c(\ell)\int_{\Lambda_R}F\,dx|^2=o(V_R)$. This applies if $K(x)=(1+o(1))|x|^{-\alpha}L(|x|)$ as $|x|\to\infty$ with $0<\alpha<m$ and a positive slowly varying function $L$; then $R^{\alpha-2m}L(R)^{-1}\operatorname{Var}N_R\to c(\ell)^2\iint_{W\times W}|x-y|^{-\alpha}dxdy$.

**Claim 5 (Corollary 19).** Let $M\subset\mathbb R^m\setminus\{0\}$ be a compact $C^1$ submanifold of dimension $d_0\in\{1,\dots,m-1\}$, $M=-M$, $\sigma_M$ its surface measure, $a\ge0$ an even bounded Borel function on $M$, $\mu=\rho\,d\xi+a\,\sigma_M$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$ ($\rho=0$ is allowed). Assume (A). Then for every $\ell$ and both counts, with $\varphi$ from Claim 2,
$$\lim_{R\to\infty}\frac{\operatorname{Var}N_R(\ell)}{R^{2m-d_0}}=\mathfrak q:=\frac12\int_M\varphi(\omega)^2a(\omega)^2\,q(T_\omega M)\,d\sigma_M(\omega),\qquad q(V)=\int_V\Big|\int_We^{ix\cdot\zeta}dx\Big|^2d\zeta .$$
If $\mathfrak q>0$, then $N_R$ is asymptotically normal. If $\mu$ is the uniform probability measure on the unit sphere, then for every $\ell$
$$\operatorname{Var}N_R(\ell)=\tfrac12\,\ell^2c(\ell)^2\iint_{\Lambda_R\times\Lambda_R}K(x-y)^2dx\,dy+o(R^{m+1}),$$
the double integral has the exact order $R^{m+1}$, and $\ell c(\ell)\ne0$ for a set of levels of positive measure.

**Claim 6 (Theorem 20).**
- (a) Let $\mu_0,\mu_1$ be finite symmetric measures such that $\mu_s=(1-s)\mu_0+s\mu_1$ satisfies (A) for $0<s<1$. Fix $\ell$, $\star$, let $\varphi_s$ be the function $\varphi$ of Claim 2 for $\mu_s$, and $\nu(s)$ the number $\nu_\star(\ell)$ for $\mu_s$. Then $\nu(s_2)-\nu(s_1)=\frac12\int_{s_1}^{s_2}\int\varphi_s\,d(\mu_1-\mu_0)\,ds$ for $0<s_1<s_2<1$.
- (b) Let $M$ be as in Claim 5, $\mu_i=a_i\sigma_M$ with even bounded Borel functions $a_i\ge0$, and suppose that $\mu_s$ satisfies (A) for $0\le s\le1$ and $\nu(0)\ne\nu(1)$. Then the set of all $s\in(0,1)$ for which $R^{-(2m-d_0)}\operatorname{Var}N_R$ converges to a positive number and $N_R$ is asymptotically normal has positive Lebesgue measure.
- (c) Let $0<\lambda\ne1$, let $G_1$, $G_\lambda$ be independent fields whose spectral measures are the uniform probability measures on the spheres of radius $1$ and $\lambda$, with covariances $K_1$, $K_\lambda$, and $F_s=\sqrt{1-s}\,G_1+\sqrt s\,G_\lambda$. The density $\nu(s)$ of the nodal components of $F_s$ is continuous on $[0,1]$, locally Lipschitz on $(0,1)$, $\nu(1)=\lambda^m\nu(0)>0$, and for almost every $s\in(0,1)$ the nodal count satisfies
$$\operatorname{Var}N_R(F_s)=2s^2(1-s)^2\nu'(s)^2\iint_{\Lambda_R\times\Lambda_R}\big(K_1(x-y)^2+K_\lambda(x-y)^2\big)dx\,dy+o(R^{m+1}).$$
$\nu'(s)\ne0$ for a set of $s$ of positive measure, and for almost all these $s$ $N_R(F_s)$ is asymptotically normal.

*Two arms.* Let $B_\varrho$ be the open ball of radius $\varrho$ about $0$, $g\in C^2(\bar B_\varrho)$, $g(0)=0$, $\nabla g(0)=0$. $g$ is *$\varrho$-regular* if $D^2g(0)$ is invertible, $g$ has no critical point with the value $0$ in $\bar B_\varrho\setminus\{0\}$, and $0$ is not a critical value of $g|_{\partial B_\varrho}$. $\mathsf T_\varrho$ is the set of the $\varrho$-regular $g$ for which $D^2g(0)$ has exactly one positive eigenvalue and for which, for all small $\varepsilon>0$, the two components of $\{g>\varepsilon\}$ near $0$ lie in different components of $\{g>\varepsilon\}\cap\bar B_\varrho$, both of which meet $\partial B_\varrho$. $\mathsf G_\varrho$ is the set of the $\varrho$-regular $g$ with $g\notin\mathsf T_\varrho$ and $-g\notin\mathsf T_\varrho$.

**Claim 7 (Lemma 8.1 and Theorem 21).** (a) There are functions $\mathsf j_\varrho$ on $\mathsf G_\varrho$ with values in $\{-1,0,1\}$ such that $\sigma^{\mathcal D}(g)=\mathsf j_\varrho(g|_{\bar B_\varrho})$ for every $g\in C^2(\mathbb R^m)$ that has no critical point with the value $0$ except $0$ and whose restriction to $\bar B_\varrho$ belongs to $\mathsf G_\varrho$, and for every bounded open $\mathcal D\supset\bar B_\varrho$. (b) Let $F$ satisfy (A) (the decay of $K$ is not needed). For a ball $B$ of radius $\varrho\ge1$ let $\mathcal N_B$ be the number of the critical points $x\in B$ of $F$ with $F(x+\cdot)-F(x)\notin\mathsf G_\varrho$. Then
$$\mathbb E\mathcal N_B^2\le C\varrho^{2m-2},\qquad\int_{\mathbb R}p_U(\ell,0)\,\mathbb E\big[|\det D^2G^\ell(0)|;\ G^\ell\notin\mathsf G_\varrho\big]\,d\ell\le\frac C\varrho .$$

*The class $(\mathrm{SC})_\alpha$, $0<\alpha<m$.* $\mu$ has an even density $\rho\in C^\infty(\mathbb R^m\setminus\{0\})$, and there are $k>\frac m2+3$ and constants with
$$c'|\xi|^{\alpha-m}(1+|\xi|)^{m-\alpha-2k}\le\rho(\xi)\le C|\xi|^{\alpha-m}(1+|\xi|)^{m-\alpha-2k},\quad|\partial^\beta\rho(\xi)|\le C_\beta|\xi|^{-|\beta|}\rho(\xi)\ \text{ for all }\beta,\quad\lim_{\xi\to0}|\xi|^{m-\alpha}\rho(\xi)=c_0>0 .$$
Then (A) holds and $|x|^\alpha K(x)\to C_K>0$ as $|x|\to\infty$.

**Claim 8 (Theorem 22).** Let $0<\alpha<\min(2,m)$, let $F$ be a field of the class $(\mathrm{SC})_\alpha$, and $\star\in\{\mathrm{LS},\mathrm{ES}\}$.
- (a) For every $\varepsilon>0$, locally uniformly in $\ell$, $p_U(\ell,0)\,\mathbb E[|\det D^2G^\ell(0)|;G^\ell\notin\mathsf G_\varrho]\le C_\varepsilon\varrho^{-1+\frac\alpha2+\varepsilon}$ for $\varrho\ge1$. $\nu_\star\in C^1(\mathbb R)$, and $\nu_\star'=-c_\star$ everywhere.
- (b) Let $\alpha<1$. Then $\nu_\star\in C^2(\mathbb R)$, and for every $\ell$ and every $\delta<\min(\alpha,2-2\alpha)$
$$\mathbb E\Big|N_R-\mathbb EN_R+\nu_\star'(\ell)\int_{\Lambda_R}F\,dx-\tfrac12\nu_\star''(\ell)\int_{\Lambda_R}\big(F^2-K(0)\big)dx\Big|^2=O(R^{2m-2\alpha-\delta}).$$
- (c) Let $\alpha<1$, $\nu_\star'(\ell)=0\ne\nu_\star''(\ell)$. Then $R^{2\alpha-2m}\operatorname{Var}N_R\to\frac12\nu_\star''(\ell)^2C_K^2\iint_{W\times W}|x-y|^{-2\alpha}dxdy$, and $R^{\alpha-m}(N_R-\mathbb EN_R)$ converges in law to a random variable that is not Gaussian. ($\nu_{\mathrm{LS}}'(0)=0$, so this concerns the nodal components if $\nu_{\mathrm{LS}}''(0)\ne0$.)
- (d) For all $m\ge2$ and $0<\alpha<1$ there are fields of the class $(\mathrm{SC})_\alpha$ with $\nu_{\mathrm{LS}}''(0)\ne0$.
- (e) Let $1\le\alpha<2$. For every $\ell$ and $\varepsilon>0$ $\mathbb E|N_R-\mathbb EN_R+\nu_\star'(\ell)\int_{\Lambda_R}F\,dx|^2=O(R^{2m-2+\varepsilon})$. So for $m=2$ there are $c',C_\varepsilon,R_0>0$ with $c'R^2\le\operatorname{Var}N_R\le C_\varepsilon R^{2+\varepsilon}$, $R\ge R_0$, at every level with $\nu_\star'(\ell)=0$, in particular for the nodal components.

**Claim 9 (Theorem C of the sheet N225 without the hypothesis (O), and for balls).** Let $F$ have $C^3$ paths, $K(0)>0$, and $\sup_RB(R)<\infty$. Then for every $\ell$, both counts and both windows there is $\sigma_o^2\ge0$ with $\operatorname{Var}N_R=c(\ell)^2V_R+\sigma_o^2|\Lambda_R|+o(R^m)$, $\liminf_{R\to\infty}R^{-m}\operatorname{Var}N_R>0$, and $N_R$ is asymptotically normal. (Low priority: this has been proved and audited; for balls, and without (O), by one person. An independent confirmation is welcome.)

## 3. Facts that may be used

Textbook facts on Gaussian fields may be used: Kac–Rice formulas (also with marks), Bulinskaya's lemma, the Cameron–Martin theorem, Wiener chaos, the Ornstein–Uhlenbeck semigroup and its hypercontractivity, Malliavin calculus and Stein's method on the Gaussian space, ergodic theorems, Karamata's theorem, isotopy (Morse) lemmas for functions on boxes and balls. Besides these the following ones.

**Fact 1** (effect of a critical point; D. Beliaev, M. McAuley, S. Muirhead, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745, arXiv:2303.07823, Lemmas 1, 2; for balls `targets/nodal-variance-lower/constructor_A6.md`, Lemma 4.1, verified). Divide the cube $\Lambda_R$ into its open faces of the dimensions $0,\dots,m$, the ball into its interior and the sphere. For a function $f\in C^2$ let $N_R(f)$ be the number of the components of $\{f=\ell\}$, respectively $\{f\ge\ell\}$, in the interior of $\Lambda_R$. (i) If $f$ has no critical point with the value $\ell$ along any of these pieces (vertices count as critical points), then $N_R(f')=N_R(f)$ for all $f'$ in a $C^1$ neighbourhood of $f$. (ii) Let $x$ belong to a piece of dimension $\ge1$, let $f(x)=\ell$, let $x$ be a non-degenerate critical point of $f$ along this piece and not a critical point along a piece of higher dimension. Then there is $\sigma_x(f)\in\{-1,0,1\}$ such that $N_R(f+\delta h)-N_R(f-\delta h)=\sigma_x(f)$ for every $h\in C_c^2$ with $h(x)>0$ and support in a small neighbourhood of $x$ and all small $\delta>0$, provided there is no other such point. A passage of the value $\ell$ at a vertex does not change $N_R$.

**Fact 2** (A. Estrade, J. Fournier, Statist. Probab. Lett. 118 (2016), 94–99). For a stationary Gaussian field with $C^3$ paths and the non-degeneracy in (A), the number of the critical points of $F$ in a bounded domain, and of its restriction to a bounded piece of an affine subspace, has a finite second moment.

**Fact 3** (covariance formula and two-point bounds for cubes; the paper in Fact 1, Theorem 2, Propositions 2, 3; stated there if the support of $\mu$ contains an open set or a sphere about $0$; by their Remark 14 (A) suffices). Let $\Lambda_R=\mathsf C_R$, let $v$ be the sum of the Lebesgue measures on the open faces of dimension $\ge1$, $\nabla_x,\nabla_x^2$ the derivatives along the face of $x$, $F'$ an independent copy of $F$, $F^t=tF+(1-t^2)^{1/2}F'$. For $0\le t<1$ let $\mathcal A_{x,y}$ be the condition $F(x)=F^t(y)=\ell$, $\nabla_xF(x)=0$, $\nabla_yF^t(y)=0$, $\varphi_t(x,y)$ its density, and
$$I_t(x,y)=\varphi_t(x,y)\,\mathbb E\big[|\det\nabla_x^2F(x)||\det\nabla_y^2F^t(y)|\ \big|\ \mathcal A_{x,y}\big].$$
Then $t\mapsto\mathbb E[N_R(F)N_R(F^t)]$ is non-decreasing, convex and absolutely continuous on $[0,1]$, with the derivative
$$\Psi(t)=\iint_{\Lambda_R\times\Lambda_R}K(x-y)\,\varphi_t(x,y)\,\mathbb E\big[\sigma_x(F)\sigma_y(F^t)|\det\nabla_x^2F(x)||\det\nabla_y^2F^t(y)|\ \big|\ \mathcal A_{x,y}\big]\,dv(x)dv(y)$$
for almost every $t$; so $\operatorname{Var}N_R=\int_0^1\Psi(t)\,dt$. There is $C$, which does not depend on $R$, with $\sup_{x\in\Phi_1}\int_0^1\int_{y\in\Phi_2,|x-y|\le1}I_t(x,y)\,dv(y)\,dt\le C$ for all open faces $\Phi_1,\Phi_2$ of dimension $\ge1$, and $I_t(x,y)\le C$ for $|x-y|\ge1$. (For balls no such statement is given here.)

**Fact 4** (Theorem B of the sheet N225; verified). Let $F$ be a stationary centred Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths whose spectral measure is not singular with respect to Lebesgue measure. Then for every $\ell$, both counts and both windows there are $c'>0$ and $R_0<\infty$ with $\operatorname{Var}N_R\ge c'R^m$ for all $R\ge R_0$.

**Fact 5** (R. L. Dobrushin, P. Major 1979; M. S. Taqqu 1979). Let $0<2\alpha<m$, let $F$ have a spectral density $\rho$ with $|\xi|^{m-\alpha}\rho(\xi)\to c_0>0$ as $\xi\to0$, and let $\rho$ be bounded outside every neighbourhood of $0$. Then $R^{\alpha-m}\int_{\Lambda_R}(F^2-K(0))dx$ converges in law to a non-zero element of the second Wiener chaos of a white noise, and such a random variable is not Gaussian.

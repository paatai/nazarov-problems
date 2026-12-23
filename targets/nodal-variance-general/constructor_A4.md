Curated by Paata Ivanisvili

# The variance of the number of nodal components IV: all spectral measures, all levels, cubes and balls (N225, Question 2)

Constructor A, fourth file. Started 22 December 2026, 05:12 PT; first complete version 05:43 PT. This version (from 06:05 PT): all results for cubes and for balls; Theorem 22 for $0<\alpha<1$ instead of $0<\alpha<\frac23$, with a new proof, and with a bound for $1\le\alpha<2$; the proofs no longer use results that are under check. [I] = `constructor_A_v2.md`, [II] = `constructor_A2_v2.md`, [III] = `constructor_A3.md` (verified, Theorem C of the sheet N225), [IIIa] = `audit_hostile_A3.md`, Section 6. The results of [I], [II], [III] do not depend on this file.

**STATUS: PROVED** (audit and blind reconstruction pending).
- *Theorem 15.* Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, correlations that tend to $0$, and non-degenerate jets, and let $B(R)$ be the Bessel constant of $F$ on a cube of side $R$ (the largest mass of the spectral measure $\mu$ at the scale $1/R$, times $R^m$). If $B(R)\to\infty$, then at **every** level, the nodal level included, the first two Wiener chaoses give the variance of the number of components in a cube of side $R$, or in a ball of radius $R$, up to $o(B(R)R^m)$; $B(R)R^m$ is always an upper bound for its order. The first chaos is $c(\ell)\int F$ with $c=-\nu'$, $\nu$ the mean density of components; the second one is given by a function $\varphi\in L^2(\mu)$, the derivative of the mean density with respect to the spectral measure. If these two terms are not of lower order than $B(R)R^m$, the central limit theorem holds.
- *Corollary 17.* If $B(R)$ is bounded, Theorem C of the sheet applies.
- *Corollary 18.* Regularly varying covariances of index $\alpha\in(0,m)$: $\operatorname{Var}N_R\sim c(\ell)^2\operatorname{Var}\int F$, with a Gaussian limit, at every level with $c(\ell)\ne0$; $\operatorname{Var}N_R=o(\operatorname{Var}\int F)$ at the other levels, for instance for the nodal set.
- *Corollary 19.* Spectral measures with a part on a surface of dimension $d_0$: $R^{-(2m-d_0)}\operatorname{Var}N_R$ converges at every level, with an explicit limit. Isotropic monochromatic waves in every dimension: $\operatorname{Var}N_R=\frac12\ell^2c(\ell)^2\iint K^2+o(R^{m+1})$.
- *Theorem 20.* **Nodal components.** For the sum of two independent isotropic monochromatic waves with different wave numbers, in every dimension $m\ge2$, the number of nodal components in a cube of side $R$ or a ball of radius $R$ has a variance of exact order $R^{m+1}$, with an explicit constant and a central limit theorem, for a set of positive measure of the ratio of the two intensities. The same is true for many non-isotropic waves.
- *Theorem 21.* For every field the number of the saddles in a ball of radius $\varrho$ that join two components which both reach the distance $\varrho$ (at the level of the saddle, whatever it is) has a second moment of at most $C\varrho^{2m-2}$. (A count: when the level decreases, clusters that reach the boundary of a box are joined at most as often as there are local maxima on the boundary.)
- *Theorem 22.* Strongly correlated fields, $K(x)\sim C_K|x|^{-\alpha}$ with a regular spectral density. For $0<\alpha<1$ a two-term expansion of $N_R$ at every level: at levels with $\nu'(\ell)=0\ne\nu''(\ell)$, in particular for nodal components if $\nu''(0)\ne0$, the variance has the order $R^{2m-2\alpha}$ and the limit law is **not Gaussian**; such fields exist for every $m$ and $\alpha$. For $1\le\alpha<2$ the variance is at most $R^{2m-2+\varepsilon}$ at levels with $\nu'(\ell)=0$. **In the plane this settles the exponent for all $0<\alpha<2$** (for $\alpha<1$ if $\nu''(\ell)\ne0$): it is $4-\alpha$ if $\nu'(\ell)\ne0$, and $\max(4-2\alpha,2)$ if $\nu'(\ell)=0$, for instance for the nodal components.

So the volume order that is expected in Question 2 does not follow from assumptions like those of Theorem 1 in Sodin's lecture notes, not even for isotropic fields.

**Not claimed:** the order of the variance if the two leading terms are of lower order than $B(R)R^m$ and Theorem 22 does not apply (for instance the isotropic monochromatic wave at the level $0$); the exact order at levels with $\nu'(\ell)=0$ in dimension $m\ge3$ for $\alpha\ge1$; that $\nu''(0)\ne0$ for a given field.

---

## 0. Claims

**Setting.** $F$ is a centred stationary Gaussian field on $\mathbb R^m$, $m\ge2$, $K(x)=\mathbb EF(0)F(x)=\int e^{ix\cdot\xi}d\mu(\xi)$, $\mu$ its spectral measure, $U=(F(0),\nabla F(0))$, $p_U$ the density of $U$. We always assume

**(A)** $F$ has $C^3$ paths; $\partial^\alpha K(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le2$; for $x\ne0$ the vector $(F(0),\nabla F(0),F(x),\nabla F(x))$ is non-degenerate, and for every unit vector $v$ the vector $(F(0),\nabla F(0),\partial_v\nabla F(0),\partial_v^3F(0))$ is non-degenerate.

The last two conditions hold if the support of $\mu$ contains a non-empty open set or a sphere about $0$ [BMM25, Lemma 13], and also if $\mu$ is not singular with respect to Lebesgue measure (a non-zero exponential polynomial does not vanish on a set of positive measure).

*Windows.* $W$ is the cube $[-\frac12,\frac12]^m$ or the closed unit ball $\{|x|\le1\}$, and $\Lambda_R=RW$, $R\ge1$: a cube of side $R$ or a ball of radius $R$. $|\Lambda_R|=R^m|W|$. All statements hold for both windows; constants may depend on $W$. $\mathsf C_R=[-\frac R2,\frac R2]^m$ always denotes the cube.

*Counts.* $\ell\in\mathbb R$; $\star\in\{\mathrm{LS},\mathrm{ES}\}$; $N_R=N_R(\ell)$ is the number of the components of $\{F=\ell\}$ ($\star=\mathrm{LS}$), respectively $\{F\ge\ell\}$ ($\star=\mathrm{ES}$), contained in the interior of $\Lambda_R$; $V_R=\operatorname{Var}\int_{\Lambda_R}F\,dx$. $\mathcal H$ is the reproducing kernel space of $F$ and $B(R)$, $R\ge1$, the smallest number with
$$\sum_{p\in\mathcal P}\ \sup_{q\in\mathsf C_R,\,|q-p|\le1}|h(q)|^2\le B(R)\|h\|^2\quad\text{for all }h\in\mathcal H\text{ and all }\mathcal P\subset\mathsf C_R\text{ with mutual distances}\ge1 .$$

*The jump at infinity.* Let $g\in C^2(\mathbb R^m)$ have a non-degenerate critical point at $0$ with $g(0)=0$ and no other critical point with the value $0$. For a bounded open set $\mathcal D\ni0$ let $\sigma^{\mathcal D}(g)$ be the change of the number of the components of $\{g=0\}$, respectively $\{g\ge0\}$, that are contained in $\mathcal D$, when $g$ is increased near $0$: the number for $g+\varepsilon p$ minus the number for $g-\varepsilon p$, where $p\in C_c^\infty$ has its support near $0$, $p\ge0$, $p(0)>0$, and $\varepsilon>0$ is small. By Lemma 1.2 there are $J_\infty(g)\in\{-1,0,1\}$ and $r<\infty$ with $\sigma^{\mathcal D}(g)=J_\infty(g)$ for all bounded open $\mathcal D\supset\bar B_r$; let $r_\infty(g)$ be the infimum of these $r$. (A component is contained in all large domains or in none, according to whether it is bounded. If a saddle joins two unbounded components, the count in a bounded domain does not change.)

$G^\ell$ denotes $F-\ell$ under the condition $U=(\ell,0)$ (Gaussian regression), and
$$c(\ell)=c_\star(\ell)=p_U(\ell,0)\,\mathbb E\big[J_\infty(G^\ell)\,|\det D^2G^\ell(0)|\big].$$

> **Theorem 15 (the two leading chaoses).** Assume (A), and let $\ell\in\mathbb R$, $\star\in\{\mathrm{LS},\mathrm{ES}\}$ be arbitrary.
> (a) There is a real even function $\varphi=\varphi_{\ell,\star}\in L^2(\mu)$, which depends only on $\mu,\ell,\star$ (not on the window), such that with
> $$Q_R=\iint_{\Lambda_R\times\Lambda_R}K(x-y)\int\varphi(\xi)^2e^{i(x-y)\cdot\xi}d\mu(\xi)\,dx\,dy=\iint\Big|\int_{\Lambda_R}e^{ix\cdot(\xi-\eta)}dx\Big|^2\varphi(\xi)^2\,d\mu(\xi)\,d\mu(\eta)$$
> the projections $J_q$ to the Wiener chaoses satisfy, as $R\to\infty$,
> $$\mathbb E\Big|J_1(N_R)-c(\ell)\int_{\Lambda_R}F\,dx\Big|^2=o(B(R)R^m),\qquad\operatorname{Var}J_2(N_R)=\tfrac12Q_R+o(B(R)R^m).$$
> Moreover $B(R)=o(R^m)$, $V_R\le CB(R)R^m$, $Q_R\le CB(R)R^m$. For every bounded even Borel function $b$, with $(M_bF)(x)=\int b(\xi)e^{ix\cdot\xi}dZ(\xi)$, $Z$ the spectral process of $F$,
> $$\int\varphi\,b\,d\mu=p_U(\ell,0)\,\mathbb E\big[J_\infty(F-\ell)\,|\det D^2F(0)|\,(M_bF)(0)\ \big|\ U=(\ell,0)\big];\qquad\text{in particular }\int\varphi\,d\mu=\ell\,c(\ell).\tag{0.1}$$
> (b) If $B(R)\to\infty$, then $\sum_{q\ge3}\operatorname{Var}J_q(N_R)=o(B(R)R^m)$, so
> $$\operatorname{Var}N_R=c(\ell)^2V_R+\tfrac12Q_R+o(B(R)R^m).\tag{0.2}$$
> (c) If $B(R)\to\infty$ and $\liminf_{R\to\infty}(c(\ell)^2V_R+\frac12Q_R)/(B(R)R^m)>0$, then $(N_R-\mathbb EN_R)/(\operatorname{Var}N_R)^{1/2}\Rightarrow\mathcal N(0,1)$.

$B(R)$ is non-decreasing; so either $B(R)\to\infty$, or $B(R)$ is bounded, and then Corollary 17 applies.

> **Proposition 16 (mean density).** Under (A) $\nu_\star(\ell)=\lim_{R\to\infty}|\Lambda_R|^{-1}\mathbb EN_R(\ell)$ exists for every $\ell$ and is the same for cubes and balls. $\nu_\star$ is Lipschitz continuous, tends to $0$ as $\ell\to\infty$, and $\nu_\star'(\ell)=-c_\star(\ell)$ for almost every $\ell$. $c_{\mathrm{LS}}(0)=0$. If $c_\star$ is continuous on an interval, then $\nu_\star$ is continuously differentiable there and $\nu_\star'=-c_\star$ at every point.

> **Corollary 17 (bounded Bessel constant; Theorem C of the sheet N225).** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, $K(0)>0$ and $\sup_RB(R)<\infty$ (for instance: $\mu$ has a density $\rho$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$). Then (A) holds, and for every $\ell$, both counts and both windows there is $\sigma_o^2\ge0$ with
> $$\operatorname{Var}N_R=c(\ell)^2V_R+\sigma_o^2|\Lambda_R|+o(R^m),\qquad\liminf_{R\to\infty}R^{-m}\operatorname{Var}N_R>0,\qquad\frac{N_R-\mathbb EN_R}{(\operatorname{Var}N_R)^{1/2}}\Rightarrow\mathcal N(0,1),$$
> and $R^{-m}\operatorname{Var}N_R$ converges to a positive number if $c(\ell)=0$ (in particular for the nodal set), or if the spectral density has a limit at $\xi=0$.

> **Corollary 18 (long-range correlations).** Assume (A), $R^{-m}V_R\to\infty$, and $\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|\,du\le C_0R^{-m}V_R$ for large $R$. Then for every $\ell$ and both counts
> $$\mathbb E\Big|N_R-\mathbb EN_R-c(\ell)\int_{\Lambda_R}F\,dx\Big|^2=o(V_R).$$
> So $\operatorname{Var}N_R\sim c(\ell)^2V_R$ if $c(\ell)\ne0$, and then $N_R$ is asymptotically normal. The hypotheses on $K$ hold if $K(x)=(1+o(1))|x|^{-\alpha}L(|x|)$ as $|x|\to\infty$ with $0<\alpha<m$ and a positive slowly varying function $L$; then
> $$\frac{\operatorname{Var}N_R(\ell)}{R^{2m-\alpha}L(R)}\longrightarrow c(\ell)^2\iint_{W\times W}\frac{dx\,dy}{|x-y|^\alpha}.$$
> For the nodal set $c_{\mathrm{LS}}(0)=0$, and $\operatorname{Var}N_R=o(V_R)$.

> **Corollary 19 (parts of the spectral measure on surfaces).** Let $M\subset\mathbb R^m\setminus\{0\}$ be a compact $C^1$ submanifold of dimension $d_0\in\{1,\dots,m-1\}$ (it may have several components), $M=-M$, $\sigma_M$ its surface measure, $a$ an even bounded Borel function on $M$, $a\ge0$, and let $\mu=\rho\,d\xi+a\,\sigma_M$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$ ($\rho=0$ is allowed). Assume (A). Then for every $\ell$ and both counts
> $$\lim_{R\to\infty}\frac{\operatorname{Var}N_R(\ell)}{R^{2m-d_0}}=\mathfrak q:=\frac12\int_M\varphi(\omega)^2a(\omega)^2\,q(T_\omega M)\,d\sigma_M(\omega),\qquad q(V)=\int_V\Big|\int_We^{ix\cdot\zeta}dx\Big|^2d\zeta\tag{0.3}$$
> ($d_0$-dimensional Lebesgue measure on the subspace $V$; for the ball $q(V)$ depends only on $d_0$ and $m$). If $\mathfrak q>0$, then $N_R$ is asymptotically normal.
> *Isotropic monochromatic waves:* if $\mu$ is the uniform probability measure on the unit sphere, then for every $\ell$
> $$\operatorname{Var}N_R(\ell)=\tfrac12\,\ell^2c(\ell)^2\iint_{\Lambda_R\times\Lambda_R}K(x-y)^2dx\,dy+o(R^{m+1}),\qquad\iint_{\Lambda_R\times\Lambda_R}K(x-y)^2dxdy\sim c_{m,W}R^{m+1},\ c_{m,W}>0,$$
> and $N_R(\ell)$ is asymptotically normal if $\ell c(\ell)\ne0$, which is the case for a set of levels of positive measure. At the nodal level $\operatorname{Var}N_R=o(R^{m+1})$.

> **Theorem 20 (the spectral measure as a parameter; the nodal level).** (a) Let $\mu_0,\mu_1$ be finite symmetric measures such that $\mu_s=(1-s)\mu_0+s\mu_1$ satisfies (A) for $0<s<1$. Fix $\ell$, $\star$, let $\varphi_s$ be the function $\varphi$ of Theorem 15 for $\mu_s$, and $\nu(s)$ the mean density of components for $\mu_s$. Then
> $$\nu(s_2)-\nu(s_1)=\frac12\int_{s_1}^{s_2}\int\varphi_s\,d(\mu_1-\mu_0)\,ds\qquad(0<s_1<s_2<1).\tag{0.4}$$
> (b) Let $M$ be as in Corollary 19, $\mu_i=a_i\sigma_M$ with even bounded Borel functions $a_i\ge0$, $i=0,1$, and suppose that $\mu_s$ satisfies (A) for $0\le s\le1$ and $\nu(0)\ne\nu(1)$. Then the set of all $s\in(0,1)$ for which $R^{-(2m-d_0)}\operatorname{Var}N_R$ converges to a positive number and $N_R$ is asymptotically normal has positive Lebesgue measure.
> (c) (*Two isotropic waves, nodal components.*) Let $m\ge2$, $0<\lambda\ne1$, let $G_1$, $G_\lambda$ be independent isotropic monochromatic waves on $\mathbb R^m$ with the wave numbers $1$ and $\lambda$, that is with the uniform probability measures on the spheres of radius $1$ and $\lambda$ as spectral measures, with covariances $K_1$, $K_\lambda$, and
> $$F_s=\sqrt{1-s}\,G_1+\sqrt s\,G_\lambda,\qquad0\le s\le1 .$$
> Let $\star=\mathrm{LS}$, $\ell=0$. The mean density $\nu(s)$ of nodal components is continuous on $[0,1]$, locally Lipschitz on $(0,1)$, $\nu(1)=\lambda^m\nu(0)>0$, and for almost every $s\in(0,1)$
> $$\operatorname{Var}N_R(F_s)=2s^2(1-s)^2\nu'(s)^2\iint_{\Lambda_R\times\Lambda_R}\big(K_1(x-y)^2+K_\lambda(x-y)^2\big)dx\,dy+o(R^{m+1}).\tag{0.5}$$
> The double integral is of exact order $R^{m+1}$. $\nu'(s)\ne0$ for a set of $s$ of positive measure, and for almost all these $s$ $N_R(F_s)$ is asymptotically normal.

In (b), $M=\mathbb S^1\subset\mathbb R^2$ gives the plane waves $F_a$ of item (13) of the sheet N225: there the lower bound $cR^3$ for the nodal components in discs is known, and (b) adds the asymptotic formula and the central limit theorem.

Theorems 21 and 22 are stated in Sections 8 and 9.

### Claim ledger

| # | Claim | Where | Tag |
|---|---|---|---|
| 1 | Lemmas 1.1–1.6 (Bessel constant, jump at infinity, derivative of the smoothed count, two-point intensities, the functional $\Theta_s$) | §1 | [proved] from (A) |
| 2 | Proposition 16 | §2 | [proved] |
| 3 | Theorem 15 | §3 | [proved] |
| 4 | Corollary 17 | §4 | [proved] with [III, Section 4] (verified) and Theorem B of the sheet N225 (verified) |
| 5 | Corollaries 18, 19 | §5, §6 | [proved] |
| 6 | Theorem 20 | §7 | [proved] |
| 7 | Theorem 21 | §8 | [proved]; independent of the rest |
| 8 | Theorem 22 | §9 | [proved]; the lower bound in (e) is Theorem B of the sheet N225 (verified) |

*What is taken from elsewhere:* general facts on Gaussian fields (Bulinskaya's lemma, Kac–Rice formulas, the Cameron–Martin formula, chaos expansions, hypercontractivity); the effect of a critical point on the count in a cube [BMM25, Lemmas 1, 2]; the finite second moment of the number of critical points [EF16]; in Corollary 17 and Theorem 22(e) the two verified facts named in the table.

---

## 1. Preparations

$C,c'$ are positive constants that depend on $F$, $W$ and $\ell$, but not on $R\ge1$; they can be chosen uniformly for $\ell$ in a compact set. $C_s$ depends also on $s$.

*Strata.* If $\Lambda_R$ is a cube, its strata are the open faces of the dimensions $1,\dots,m$; if it is a ball, the open ball and the sphere. $v$ is the sum of the Lebesgue measures (surface measures) on the strata. For $x$ in a stratum $\nabla_xf$, $\nabla_x^2f$ are the gradient and the Hessian at $x$ of the restriction of $f$ to the stratum. (On the sphere $\nabla_x^2f$ is the restriction of $D^2f(x)$ to the tangent space minus $\frac1R\partial_nf(x)I$.) $\mathcal A_x(f)$ is the condition $f(x)=\ell$, $\nabla_xf(x)=0$; we say then that $f$ has an *event* at $x$. The event is non-degenerate if $\nabla_x^2f(x)$ is invertible and $x$ is not a critical point of $f$ along a stratum of higher dimension. If $f\in C^2$ has a non-degenerate event at $x$ and no other event, and $f\ne\ell$ at the vertices, let $\sigma_x(f)\in\{-1,0,1\}$ be the change of $N_R$ when $f$ is increased near $x$ (as in the definition of $\sigma^{\mathcal D}$; compare Lemma 1.3).

*Smoothing.* $0<s<1$, $s'=(1-s^2)^{1/2}$, $F'$ is an independent copy of $F$, $A=sF+s'F'$; $P_sX=\mathbb E[X(A)|F]$ for functionals $X$, and $S=P_sN_R$. $\langle Z\rangle_x$ is the density of $(A(x),\nabla_xA(x))$ at $(\ell,0)$ given $F$, times $\mathbb E[Z|F,\mathcal A_x(A)]$. The density is at most $C_s$; so by Jensen's inequality, for $q\ge1$,
$$\mathbb E|\langle Z\rangle_x|^q\le C_s^{q-1}\,\mathbb E\langle|Z|^q\rangle_x=C_s^{q-1}p_x\,\mathbb E\big[|Z|^q\,\big|\,\mathcal A_x(A)\big],\tag{1.1}$$
$p_x\le C$ the density of $(A(x),\nabla_xA(x))$ at $(\ell,0)$. Let
$$\theta_s(x)=\langle\sigma_x(A)\,|\det\nabla_x^2A(x)|\rangle_x ,\qquad \mathcal I[\phi]=\int\phi(x)K(x-\cdot)\,dv(x)\in\mathcal H\quad(\phi\in L^2(v)).$$
If $\phi$ is a function on $\operatorname{int}\Lambda_R$, it is extended by $0$ to the other strata. Note that $\langle\mathcal I[\phi],\mathcal I[\psi]\rangle=\iint K(x-y)\phi(x)\psi(y)dv(x)dv(y)$. Let $(Q_a)$ be a partition of $\mathbb R^m$ into cubes of diameter $\le\frac12$.

**Lemma 1.1.** (a) $B(R)\ge K(0)$, and $B(R)\le B(R')\le C(R'/R)^mB(R)$ for $1\le R\le R'$.
(b) $\|\mathcal I[\phi]\|^2\le CB(R)\sum_a(\int_{Q_a}|\phi|dv)^2\le CB(R)\int|\phi|^2dv$. The operator $T:g\mapsto\int g(\eta)e^{ix\cdot\eta}d\mu(\eta)$ from $L^2(\mu)$ to $L^2(\Lambda_R,dx)$ has a norm of at most $(CB(R))^{1/2}$.
(c) For fixed $b$: $\int_{[-R,R]^m}\sup_{|w|\le b}|K(u+w)|^2du\le C_bB(R)$ for $R\ge1$.
(d) $B(R)\le C\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|\,du$ for $R\ge3$. So $B(R)=o(R^m)$.
(e) Let $\mu=\rho\,d\xi+\mu_s$ with $\sum_z\sup_{z+[0,1]^m}\rho<\infty$ and $\mu_s$ compactly supported with $\mu_s(B(\xi,r))\le A_0r^{d_0}$ for all $\xi$ and $0<r\le1$, $0<d_0\le m$. Then $B(R)\le CR^{m-d_0}$.

*Proof.* (a) Take $h=K(x-\cdot)$, $\|h\|^2=K(0)$, $h(x)=K(0)$. Cover $\mathsf C_{R'}$ by $C(R'/R)^m$ translates of $\mathsf C_R$ and use stationarity. (b) $\Lambda_R\subset\mathsf C_{2R}$. If $\|h\|\le1$, then $|\int\phi h\,dv|\le\sum_a\sup_{Q_a\cap\Lambda_R}|h|\int_{Q_a}|\phi|dv\le(CB(2R))^{1/2}(\sum_a(\int_{Q_a}|\phi|dv)^2)^{1/2}$, because the $Q_a$ can be divided into $C$ families with distances $\ge1$; and $v(Q_a)\le C$. For $g$ with $g(-\eta)=\overline{g(\eta)}$ the function $h(x)=\int g(\eta)e^{ix\cdot\eta}d\mu$ belongs to $\mathcal H$ with $\|h\|=\|g\|$, and $\int_{\Lambda_R}h^2\le CB(R)\|h\|^2$. A general $g$ is $g_1+ig_2$ with such $g_1,g_2$. (c) Apply the definition of $B(R+2b+2)$ to $h=K(x-\cdot)$ for the $2^m$ vertices $x$ of the cube; the differences $q-x$ cover $[-R-b,R+b]^m$. Cover balls of radius $b$ by unit balls and use (a). (d) Let $|q_p-p|\le1$, $q_p\in\mathsf C_R$. By duality $\sum_p|h(q_p)|^2\le\|h\|^2\|(K(q_p-q_{p'}))_{p,p'}\|\le\|h\|^2\sup_p\sum_{p'}|K(q_p-q_{p'})|$, and $|K(q_p-q_{p'})|\le\sup_{|w|\le2}|K(u+w)|$ for all $u=q_p-y$ with $|y-p'|\le\frac12$; the balls $B(p',\frac12)$ are disjoint. As $K(u)\to0$, the integral is $o(R^m)$. (e) By duality $\sum_p|h(q_p)|^2\le\|h\|^2\sup_{|c|=1}\int|T_c|^2d\mu$ with $T_c(\xi)=\sum_pc_pe^{iq_p\cdot\xi}$. For all $z\in\mathbb R^m$ $\int_{z+[0,1]^m}|T_c|^2d\xi\le\int w_0(\xi-z)|T_c|^2d\xi\le\sup_p\sum_{p'}|\hat w_0(q_p-q_{p'})|\le C$ with a Schwartz function $w_0\ge\mathbf 1_{[0,1]^m}$ (Schur's test; a unit ball contains at most $C$ of the points $q_p$). So the part $\rho\,d\xi$ contributes at most $C$. Let $w$ be a Schwartz function on $\mathbb R^m$ with $\int e^{-iy\cdot\zeta}w(\zeta)d\zeta=1$ for $|y|_\infty\le3$, and $w_R(\zeta)=R^mw(R\zeta)$. $|T_c|^2$ is a trigonometric sum with the frequencies $q_p-q_{p'}\in[-R,R]^m$; so $|T_c|^2=|T_c|^2*w_R$ and $\int|T_c|^2d\mu_s\le\int|T_c(\zeta)|^2W_R(\zeta)d\zeta$ with $W_R(\zeta)=\int|w_R(\xi-\zeta)|d\mu_s(\xi)\le C_nR^m\sum_{k\ge0}2^{-kn}\mu_s(B(\zeta,2^k/R))$. This is at most $C_nR^{m-d_0}(1+\operatorname{dist}(\zeta,\operatorname{supp}\mu_s))^{-n}$ for every $n$. Sum over the cubes $z+[0,1]^m$. $\square$

**Lemma 1.2 (jump at infinity).** (a) Let $g\in C^2(\mathbb R^m)$ have a non-degenerate critical point at $0$, $g(0)=0$, and no other critical point with the value $0$. Then there are $J_\infty(g)\in\{-1,0,1\}$ and $r<\infty$ such that $\sigma^{\mathcal D}(g)=J_\infty(g)$ for every bounded open set $\mathcal D\supset\bar B_r$. (b) $J_\infty$ is invariant under linear isometries of $\mathbb R^m$, and $J_\infty^{\mathrm{LS}}(-g)=-J_\infty^{\mathrm{LS}}(g)$. (c) Assume (A). $G^\ell$ satisfies almost surely the hypotheses of (a), and
$$\epsilon_\varrho(\ell):=p_U(\ell,0)\,\mathbb E\big[(|\det D^2G^\ell(0)|+|\det D^2G^\ell(0)|^2);\ r_\infty(G^\ell)\ge\varrho\big]\to0\qquad(\varrho\to\infty).$$
(d) If $f\in C^2$ has a non-degenerate critical point $x$ with $f(x)=\ell$ and no other critical point with the value $\ell$, and $\bar B(x,\varrho)\subset\operatorname{int}\Lambda_R$ with $\varrho>r_\infty(f(x+\cdot)-\ell)$, then $\sigma_x(f)=J_\infty(f(x+\cdot)-\ell)$.

*Proof.* (a) (For boxes this is [BMM25, Lemma 3], in general [IIIa, S1].) Let $V$ be a small ball about $0$, $\partial V$ transversal to $\{g=0\}$, $\operatorname{supp}p\subset V$, and let $Z^\pm=\{g\pm\varepsilon p=0\}$, respectively $\{g\pm\varepsilon p\ge0\}$. Outside $V$ both sets coincide with $Z=\{g=0\}$, respectively $\{g\ge0\}$. An *arm* is a component of $Z\setminus V$ that meets $\partial V$. $Z\cap\partial V$ has finitely many components, so there are finitely many arms. Let $\bar B_r\supset\bar V$ be so large that all bounded arms lie in $B_r$. A compact component of $Z^+$ that does not meet $\bar V$ is a component of $Z^-$, and conversely. A component of $Z^\pm$ that meets $\bar V$ is the union of parts of $Z^\pm\cap\bar V$ and of arms; it is contained in $\mathcal D\supset\bar B_r$ if and only if all its arms are bounded, and this does not depend on $\mathcal D$. So $\sigma^{\mathcal D}(g)$ does not depend on $\mathcal D$. It does not depend on small $\varepsilon$ and on $p$ by the isotopy principle, and it belongs to $\{-1,0,1\}$ [BMM25, Lemma 2]. (b) is clear from the definition; $g\mapsto-g$ exchanges $Z^+$ and $Z^-$ for level sets. (c) $v\mapsto D^2G^\ell(0)v$, $v\in\mathbb S^{m-1}$, is a smooth Gaussian field with values in $\mathbb R^m$ that are non-degenerate by (A); as $m-1<m$, it has almost surely no zero (Bulinskaya's lemma), so $D^2G^\ell(0)$ is invertible. For $y\ne0$ $(G^\ell(y),\nabla G^\ell(y))$ is non-degenerate, so almost surely there is no other critical point with the value $0$. So $r_\infty(G^\ell)<\infty$ almost surely. The determinant has moments of all orders. (d) is the definition of $r_\infty$, with $\mathcal D=\operatorname{int}\Lambda_R-x$. $\square$

**Lemma 1.3 (derivative of the smoothed count).** Assume (A). (a) $N_R\in L^2$, $S\in\mathbb D^{1,2}$, and $DS=s\,\mathcal I[\theta_s]$. (b) For every centred $Y\in L^2(\sigma(F))$
$$\mathbb E|N_R-\mathbb EN_R-Y|^2=\int_0^1\mathbb E\big\|\mathcal I[\theta_{\sqrt t}]-t^{-1/2}D(P_{\sqrt t}Y)\big\|^2dt .\tag{1.2}$$
In particular $\operatorname{Var}N_R=\int_0^1\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2dt$, and $\mathbb E|N_R-S|^2\le\int_{s^2}^1\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2dt$.

*Proof.* (a) (For cubes this is [III, Lemma 4], for balls [IIIa, E1].) A component of $\{F=\ell\}$ in $\operatorname{int}\Lambda_R$ bounds a region that contains an extremum of $F$, different components different ones; a component of $\{F\ge\ell\}$ in $\operatorname{int}\Lambda_R$ contains a maximum. So $N_R$ is at most the number of the critical points of $F$ in $\mathsf C_{2R}$, whose second moment is finite [EF16]. So $N_R\in L^2$ and $S=P_sN_R\in\mathbb D^{1,2}$.
*The count along a path.* Let $f_u=f+uh$, $0\le u\le\varepsilon$, $f,h\in C^3$, and suppose that the zeros $(u,x)$ of $(f_u(x)-\ell,\nabla_xf_u(x))$, $x$ in the strata, are non-degenerate, belong to different times $u\in(0,\varepsilon)$, at which $f_u\neq\ell$ at the vertices, and are non-degenerate events. Then $N_R(f_u)$ is constant between these times and changes by $\sigma_x(f_u)\operatorname{sgn}h(x)$, $\sigma_x(f_u)\in\{-1,0,1\}$, at a zero $(u,x)$. For cubes this is [BMM25, Lemmas 1, 2]. For balls: between the times the pair $(\Lambda_R,\{f_u=\ell\})$ moves by an isotopy that preserves the sphere. If $x$ is an interior point, Morse theory describes the change. Let $x\in\partial\Lambda_R$. Then $\partial_nf_u(x)\ne0$, and near $x$ $\{f_u=\ell\}$ is a hypersurface which at this time touches the sphere at $x$ with a non-degenerate contact. If the contact is definite, a component that is contained in $\operatorname{int}\Lambda_R$ on one side of this time may touch or cross the sphere near $x$ on the other side; the number of the components in $\operatorname{int}\Lambda_R$ changes by at most $1$, and this does not depend on the speed. In all other cases the components that change near $x$ meet $\partial\Lambda_R$ before and after. (See also [NL6, Lemma 4.1].)
*The derivative.* Let $h\in\mathcal H$. By the Cameron–Martin theorem $S(F+\varepsilon h)-S(F)=\int_0^\varepsilon\langle DS(F+uh),h\rangle du$ almost surely. Now compute the left side given $F$, with $A_u=A+ush$ in place of $f_u$. By Bulinskaya's lemma and [AW, Proposition 6.5], given $F$, almost surely $A_u$ satisfies the assumptions above; one uses that $(F'(x),\nabla F'(x),F'(y),\nabla F'(y))$ is non-degenerate for $x\ne y$, and that a point of a stratum of dimension $k$ that is an event along a stratum of higher dimension satisfies at least $k+2$ equations, with the $k+1$ variables $u,x$. At a zero the Jacobian determinant of $(u,x)\mapsto(A_u(x)-\ell,\nabla_xA_u(x))$ is $\pm sh(x)\det\nabla_x^2A_u(x)$. By the Kac–Rice formula with marks
$$S(F+\varepsilon h)-S(F)=\int_0^\varepsilon s\int h(x)\,\theta_s(x;F+uh)\,dv(x)\,du .$$
Divide both formulas by $\varepsilon$ and let $\varepsilon\to0$. For $\Xi\in L^2$ $\Xi(F+uh)\to\Xi(F)$ in $L^1$ as $u\to0$. So $\langle DS,h\rangle=s\int h\,\theta_s\,dv=\langle s\mathcal I[\theta_s],h\rangle$ almost surely, for every $h$.
(b) Let $X=N_R-\mathbb EN_R-Y=\sum_{q\ge1}X_q$ be the chaos expansion. $P_{\sqrt t}X=\sum_qt^{q/2}X_q$ and $\mathbb E\|DP_{\sqrt t}X\|^2=\sum_qq\,t^q\,\mathbb EX_q^2$; so $\int_0^1t^{-1}\mathbb E\|DP_{\sqrt t}X\|^2dt=\mathbb EX^2$, and $DP_{\sqrt t}X=\sqrt t\,\mathcal I[\theta_{\sqrt t}]-DP_{\sqrt t}Y$ by (a). For the last claim use $(1-s^q)^2\le1-s^{2q}=\int_{s^2}^1qt^{q-1}dt$. $\square$

For $x,y$ in the strata and $0\le t\le1$ let $F^t=tF+(1-t^2)^{1/2}F'$, and let $I_t(x,y)$ be the density of $(F(x),\nabla_xF(x),F^t(y),\nabla_yF^t(y))$ at $(\ell,0,\ell,0)$ times $\mathbb E[|\det\nabla_x^2F(x)||\det\nabla_y^2F^t(y)|\,|\,\mathcal A_x(F),\mathcal A_y(F^t)]$.

**Lemma 1.4 (two-point intensities; [BMM25] for cubes, [IIIa, E1] in general).** Assume (A). (a) $I_t(x,y)\le C$ for $|x-y|\ge1$, $0\le t\le1$. For $0<|x-y|\le1$, $0\le t<1$
$$I_t(x,y)\le C(1-t)^{-1/2}\big(1-t+|x-y|^2\big)^{-k/2},$$
$k$ the smaller one of the dimensions of the strata of $x$ and $y$.
(b) For $R\ge1$, $0<t<1$: $\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2\le CB(R)\,R^m\,\mathsf g(t)$, $\mathsf g(t)=(1-t)^{-1/2}\log\frac e{1-t}$. So $\operatorname{Var}N_R\le CB(R)R^m$, and $\mathbb E|N_R-S|^2\le\delta(s)B(R)R^m$ with $\delta(s)=C\int_{s^2}^1\mathsf g\,dt\to0$ as $s\to1$.

*Proof.* (a) *$|x-y|\ge1$.* The covariance matrix of $(F(x),\nabla F(x),F^t(y),\nabla F^t(y))$ is a continuous function of $(t,x-y)$, it is invertible by (A), and it tends to an invertible matrix as $|x-y|\to\infty$. So its eigenvalues are bounded below, and the same is true for the vector with the gradients along the strata. This gives the bound.
*$0<|x-y|\le1$; the density.* Let $Y_1=(F(x),\nabla_xF(x))$, $Y_2=(F(y),\nabla_yF(y))$, $Y_2^t=(F^t(y),\nabla_yF^t(y))$, and let the stratum of $y$ have the dimension $k$ (the other case is symmetric). With the canonical correlations $1\ge\rho_1\ge\dots\ge\rho_{k+1}\ge0$ of $Y_1$ and $Y_2$, $\det\operatorname{Cov}(Y_1,Y_2^t)=\det\operatorname{Cov}Y_1\det\operatorname{Cov}Y_2\prod_{i=1}^{k+1}(1-t^2\rho_i^2)$. By Courant and Fischer $\rho_2^2$ is at most the maximum of $\operatorname{Var}\mathbb E[Z|Y_1]/\operatorname{Var}Z$ over the $k$-dimensional space of the variables $Z=w\cdot\nabla_yF(y)$. Moreover $\operatorname{Var}(Z|Y_1)\ge\operatorname{Var}(Z|F(x),\nabla F(x))\ge c'|w|^2|x-y|^2$: for small $|x-y|$ by Taylor's formula, because $F(0),\nabla F(0),\partial_v\nabla F(0)$ are linearly independent for every unit vector $v$; for the other $x,y$ because $F(x),\nabla F(x),F(y),\nabla F(y)$ are. So $1-\rho_i^2\ge c'|x-y|^2$ for $i\ge2$, and $\prod_i(1-t^2\rho_i^2)\ge(1-t^2)(1-t^2+c't^2|x-y|^2)^k\ge c'(1-t)(1-t+|x-y|^2)^k$.
*The conditional moments.* The entries of the Hessians have bounded variances. So it is enough to bound their conditional means given $Y=(Y_1,Y_2^t)=y_0:=(\ell,0,\ell,0)$. For a variable $Z$ in the Gaussian space $|\mathbb E[Z|Y=y_0]|\le(\operatorname{Var}Z)^{1/2}\mathsf q^{1/2}$, $\mathsf q=y_0^T(\operatorname{Cov}Y)^{-1}y_0$. $\mathsf q$ is the smallest variance of an element $Z'$ of the Gaussian space with $\mathbb E[Z'Y]=y_0$. So it does not decrease if the gradients along the strata are replaced by the full gradients, with the value $0$, and then it is equal to $\ell^2/v_t$ with
$$v_t=\operatorname{Var}\big[F(x)\,\big|\,F^t(y)-F(x),\nabla F(x),\nabla F^t(y)\big].$$
*Claim: $v_t\ge c'$ for $0\le t\le1$, $0<|x-y|\le1$.* Otherwise there are $t_j\to t$, $u_j\to u$, $0<|u_j|\le1$, numbers $a_j$ and vectors $b_j,d_j$ with $F(0)-a_j(F^{t_j}(u_j)-F(0))-b_j\cdot\nabla F(0)-d_j\cdot\nabla F^{t_j}(u_j)\to0$ in $L^2$. We separate the parts in $F'$ and in $F$ and use that $F(u_j),\nabla F(u_j)$ are uniformly non-degenerate:
$$(1-t_j^2)^{1/2}(|a_j|+|d_j|)\to0,\qquad F(0)-a_j\big(t_jF(u_j)-F(0)\big)-b_j\cdot\nabla F(0)-t_jd_j\cdot\nabla F(u_j)\to0 .$$
Suppose that $|a_j|+|d_j|$ is bounded along a subsequence. Then so is $b_j$, and for limits $a,b,d$ we get $(1+a)F(0)-b\cdot\nabla F(0)-t(aF(u)+d\cdot\nabla F(u))=0$ and $(1-t^2)^{1/2}(|a|+|d|)=0$. If $t<1$, then $a=d=0$ and $F(0)=b\cdot\nabla F(0)$; if $t=1$ and $u\ne0$, then $1+a=0=a$; if $t=1$ and $u=0$, then $F(0)=(b+d)\cdot\nabla F(0)$. All this is impossible. So $|a_j|+|d_j|\to\infty$. Then $1-t_j=o((|a_j|+|d_j|)^{-2})$, so $t_j$ can be replaced by $1$: $F(0)-a_j(F(u_j)-F(0))-b_j\cdot\nabla F(0)-d_j\cdot\nabla F(u_j)\to0$. If $u\ne0$, the coefficients would be bounded by the linear independence. So $u=0$; let $v$ be a limit of $u_j/|u_j|$. The variables $F(u_j)-F(0)$, $\nabla F(0)$, $\nabla F(u_j)$ span the same space as $\nabla F(0)$, $|u_j|^{-1}(\nabla F(u_j)-\nabla F(0))$, $|u_j|^{-3}(F(u_j)-F(0)-\frac12u_j\cdot(\nabla F(0)+\nabla F(u_j)))$, which converge in $L^2$ to $\nabla F(0)$, $\partial_v\nabla F(0)$, $-\frac1{12}\partial_v^3F(0)$. By (A) the limits are linearly independent and $F(0)$ is not in their span, a contradiction.
(b) $|\theta_{\sqrt t}(x)|\le\langle|\det\nabla_x^2A(x)|\rangle_x$ with $s=\sqrt t$. For two copies $F',F''$ of the noise the pair $(\sqrt tF+\sqrt{1-t}F',\sqrt tF+\sqrt{1-t}F'')$ has the law of $(F,F^t)$; so $\mathbb E|\theta_{\sqrt t}(x)\theta_{\sqrt t}(y)|\le I_t(x,y)$. By Lemma 1.1(b)
$$\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2\le CB(R)\sum_a\iint_{Q_a\times Q_a}I_t(x,y)\,dv(x)\,dv(y).$$
For strata of dimensions $k_1\le k_2$ the integral of $(1-t+|x-y|^2)^{-k_1/2}$ over the points $y$ of the second one with $|x-y|\le1$ is at most $C\log\frac e{1-t}$. So each term of the sum is at most $C\mathsf g(t)$, and there are at most $CR^m$ terms. The rest follows from Lemma 1.3(b). $\square$

**Lemma 1.5 (the stationary functional).** Let $\Theta_s(x)=\langle J_\infty(A(x+\cdot)-\ell)|\det D^2A(x)|\rangle_x$ (with the full gradient in $\mathcal A_x$), $x\in\mathbb R^m$, a stationary field with moments of all orders. Then $DS=s\,\mathcal I[\Theta_s\mathbf 1_{\operatorname{int}\Lambda_R}]+E_R$ with $\mathbb E\|E_R\|^2=o(B(R)R^m)$ as $R\to\infty$.

*Proof.* The strata of dimension $<m$ and the points $x$ with a distance $\le\varrho$ from $\partial\Lambda_R$ contribute at most $C_s\varrho R^{m-1}$ to $\int\mathbb E|\theta_s-\Theta_s\mathbf 1_{\operatorname{int}\Lambda_R}|^2dv$. For the other points, under $\mathcal A_x(A)$ (and averaged over $F$) $A(x+\cdot)-\ell$ has the law of $G^\ell$; so by Lemma 1.2(c), (d) and (1.1) $\mathbb E|\theta_s(x)-\Theta_s(x)|^2\le C_s\epsilon_\varrho(\ell)$. By Lemmas 1.1(b) and 1.3(a) $\mathbb E\|E_R\|^2\le C_sB(R)(\varrho R^{m-1}+\epsilon_\varrho(\ell)R^m)$. Let $R\to\infty$ and then $\varrho\to\infty$. $\square$

**Lemma 1.6.** Assume (A). (a) $\mathbb E\Theta_s(0)=c(\ell)$ for all $s$, and $P_{s_1}\Theta_s(0)=\Theta_{ss_1}(0)$ for $0<s,s_1<1$.
(b) There is a real even $\varphi\in L^2(\mu)$, independent of $s$, such that the projection of $\Theta_s(x)$ to the first chaos is $s\int\varphi(\xi)e^{ix\cdot\xi}dZ(\xi)$. It satisfies (0.1).
(c) $r_1(u)=\int\varphi(\xi)^2e^{iu\cdot\xi}d\mu(\xi)\to0$ as $|u|\to\infty$.
(d) If the law of $F$ is invariant under a linear isometry $O$, then $\varphi(O\xi)=\varphi(\xi)$ for $\mu$-almost every $\xi$. For $\star=\mathrm{LS}$, $\ell=0$: $c(0)=0$.

*Proof.* (a) $\mathbb E\langle Z\rangle_0$ is $p_U(\ell,0)$ times the conditional mean of $Z$ given $\mathcal A_0(A)$ (Fubini), and $A$ has the law of $F$. For the second claim: given $F$, $s(s_1F+(1-s_1^2)^{1/2}F'')+s'F'$ has the law of $ss_1F+(1-s^2s_1^2)^{1/2}F'$; use the disintegration formula again. (b) Let the first projection of $\Theta_s(0)$ be $\int\varphi_s\,dZ$, $\varphi_s\in L^2(\mu)$, $\varphi_s(-\xi)=\overline{\varphi_s(\xi)}$. By stationarity the projection of $\Theta_s(x)$ is $\int\varphi_se^{ix\cdot\xi}dZ$. By (a) $\varphi_{ss_1}=s_1\varphi_s$, so $\varphi:=\varphi_s/s$ does not depend on $s$. The reflection $F\mapsto F(-\cdot)$ preserves the law of $F$ and, by Lemma 1.2(b), the functional $\Theta_s(0;\cdot)$; so $\varphi_s$ is even, hence real. For (0.1): $s\int\varphi b\,d\mu=\mathbb E[\Theta_s(0)(M_bF)(0)]=\mathbb E\langle J_\infty(A-\ell)|\det D^2A(0)|(M_bF)(0)\rangle_0$. The conditional mean of $(M_bF)(0)$ given $A$ is $s(M_bA)(0)$, since both have the covariance $s\int be^{-iy\cdot\xi}d\mu$ with $A(y)$. As $A$ has the law of $F$, the right side is $s$ times the right side of (0.1). For $b=1$ $(M_1F)(0)=F(0)=\ell$ under the condition. (c) $\varphi^2\in L^1(\mu)$ is a limit in $L^1(\mu)$ of trigonometric polynomials, and $K(u+y)\to0$ as $|u|\to\infty$. (d) $\Theta_s(0;F\circ O)=\Theta_s(0;F)$. For level sets and $\ell=0$ $J_\infty(-g)=-J_\infty(g)$, so $\Theta_s(0;-F)=-\Theta_s(0;F)$. $\square$

---

## 2. The mean density: proof of Proposition 16

For $\ell_1<\ell_2$ that are not values of $F$ at a vertex of $\Lambda_R$ or at a critical point of $F$ along a stratum, by the description of the count along a path in the proof of Lemma 1.3
$$N_R(\ell_1)-N_R(\ell_2)=\sum_x\sigma_x(F),\tag{2.1}$$
the sum over the critical points $x$ of $F$ along the strata with $\ell_1<F(x)<\ell_2$; $\sigma_x(F)$ is the change of the count for the level $F(x)$ when $F$ increases near $x$ (as the level decreases, $F-\ell$ increases). By the Kac–Rice formula with marks $\mathbb EN_R(\ell_1)-\mathbb EN_R(\ell_2)=\int_{\ell_1}^{\ell_2}c_R(\ell)d\ell$, where $c_R(\ell)$ is the integral over $x$ with respect to $v$ of the density of $(F(x),\nabla_xF(x))$ at $(\ell,0)$ times $\mathbb E[\sigma_x(F)|\det\nabla_x^2F(x)|\,|\,F(x)=\ell,\nabla_xF(x)=0]$. The strata of dimension $<m$ and the points with a distance $\le\varrho$ from $\partial\Lambda_R$ contribute at most $C\varrho R^{m-1}$. By Lemma 1.2(c), (d), for every $\ell$, $|R^{-m}c_R(\ell)-|W|c(\ell)|\le C\varrho/R+C\epsilon_\varrho(\ell)$; so $R^{-m}c_R(\ell)\to|W|c(\ell)$. As $|R^{-m}c_R|\le C$, $|\Lambda_R|^{-1}(\mathbb EN_R(\ell_1)-\mathbb EN_R(\ell_2))\to\int_{\ell_1}^{\ell_2}c(\ell)d\ell$. If $\ell_2>\max_{\Lambda_R}F$, then $N_R(\ell_2)=0$; so $N_R(\ell)$ is at most the number of the critical points along the strata with a value $>\ell$, and $|\Lambda_R|^{-1}\mathbb EN_R(\ell)\le\varepsilon(\ell)$ with $\varepsilon(\ell)\to0$ as $\ell\to\infty$, uniformly in $R\ge1$. Hence $\nu_\star(\ell)=\lim|\Lambda_R|^{-1}\mathbb EN_R(\ell)$ exists for every $\ell$, does not depend on the window, tends to $0$ as $\ell\to\infty$, and $\nu_\star(\ell_1)-\nu_\star(\ell_2)=\int_{\ell_1}^{\ell_2}c$. As $|c|\le C$, $\nu_\star$ is Lipschitz and $\nu_\star'=-c$ almost everywhere, and at every point if $c$ is continuous. $c_{\mathrm{LS}}(0)=0$ is Lemma 1.6(d). $\square$

(If $\mu\ge\varepsilon_0\mathbf 1_Od\xi$ for a non-empty open set $O$, then $c_\star$ is continuous on $\mathbb R$ [IIIa, R1]; we do not use this.)

---

## 3. Proof of Theorem 15

*Conventions.* $F(x)=\int e^{ix\cdot\xi}dZ(\xi)$, $\mathbb E|Z(E)|^2=\mu(E)$. The real Hilbert space $\{g\in L^2(\mu):g(-\xi)=\overline{g(\xi)}\}$ is identified with $\mathcal H$ by $g\mapsto h$, $h(q)=\int g(\xi)e^{-iq\cdot\xi}d\mu$; $K(x-\cdot)$ corresponds to $e^{ix\cdot\xi}$ and $\mathcal I[\phi\mathbf 1_{\operatorname{int}\Lambda_R}]$ to $\int_{\Lambda_R}\phi(x)e^{ix\cdot\xi}dx$. $D$ is the Malliavin derivative with values in $\mathcal H$, $\Pi_q$ the projection to the $q$-th chaos for $\mathcal H$-valued variables; $DJ_q(S)=\Pi_{q-1}(DS)$, $\mathbb E\|DJ_q(S)\|^2=q\operatorname{Var}J_q(S)$, and $J_q(S)=s^qJ_q(N_R)$. $\kappa_R(\zeta)=\int_{\Lambda_R}e^{ix\cdot\zeta}dx$, a real even function; $\Lambda=\Lambda_R$, $\mathbf 1=\mathbf 1_{\operatorname{int}\Lambda}$, $\beta_R=B(R)R^m$, $\phi(x)=\int\varphi(\eta)e^{ix\cdot\eta}dZ(\eta)$. By Lemma 1.1(b)
$$V_R=\|\mathcal I[\mathbf 1]\|^2\le C\beta_R,\qquad Q_R=\mathbb E\|\mathcal I[\phi\mathbf 1]\|^2\le C\beta_R\int\varphi^2d\mu,\qquad\int\kappa_R(\xi+\eta)^2d\mu(\xi)\le C\beta_R\ \text{ for all }\eta.\tag{3.1}$$

**(a)** By Lemmas 1.5 and 1.6 $\mathbb EDS=s\,c(\ell)\,\mathcal I[\mathbf 1]+\mathbb EE_R$. So $J_1(S)=s\,c(\ell)\int_\Lambda F\,dx+Y$ with $\mathbb EY^2=\|\mathbb EE_R\|^2=o(\beta_R)$; divide by $s$. In the same way $DJ_2(S)=\Pi_1DS=s\,\mathcal I[s\phi\mathbf 1]+\Pi_1E_R$, and
$$2s^4\operatorname{Var}J_2(N_R)=2\operatorname{Var}J_2(S)=\mathbb E\|DJ_2(S)\|^2=s^4Q_R+o(\beta_R).$$
$B(R)=o(R^m)$ is Lemma 1.1(d), and (0.1) is Lemma 1.6(b).

**(b)** Let $B(R)\to\infty$. Let $\varepsilon>0$ and choose $v_1,\dots,v_n\in\mathbb R^m$ and $h\in C^\infty(\mathbb R^n)$ with bounded derivatives of all orders such that $\tilde\Theta(x)=h(F(x+v_1),\dots,F(x+v_n))$ satisfies $\mathbb E|\Theta_s(0)-\tilde\Theta(0)|^2\le\varepsilon$. The index $\ge2$ denotes the projection to the chaoses of order $\ge2$. We have $\Pi_{\ge2}DS=s\,\mathcal I[\Theta_{s,\ge2}\mathbf 1]+\Pi_{\ge2}E_R$, so by Lemma 1.1(b)
$$\sum_{q\ge3}\operatorname{Var}J_q(S)\le\tfrac13\mathbb E\|\Pi_{\ge2}DS\|^2\le C\varepsilon\beta_R+C\,\mathbb E\|\mathcal I[\tilde\Theta_{\ge2}\mathbf 1]\|^2+o(\beta_R).$$
The last expectation is $\iint_{\Lambda^2}K(x-y)\tilde r_{\ge2}(x-y)dxdy$, $\tilde r_{\ge2}(u)=\mathbb E\tilde\Theta_{\ge2}(0)\tilde\Theta_{\ge2}(u)$. *We have $|\tilde r_{\ge2}(u)|\le C_\varepsilon\tilde\rho(u)^2$ with $\tilde\rho(u)=\max_{i,j}|K(u+v_i-v_j)|$:* let $X=(F(v_i))_i$, and let $Y_\tau$ be a Gaussian vector with the law of $Y=(F(u+v_i))_i$ and $\operatorname{Cov}(X,Y_\tau)=\tau\operatorname{Cov}(X,Y)$, $0\le\tau\le1$. The function $\gamma(\tau)=\mathbb Eh(X)h(Y_\tau)$ is the power series $\sum_q\tau^q\,\mathbb E\tilde\Theta_q(0)\tilde\Theta_q(u)$, so $\tilde r_{\ge2}(u)=\gamma(1)-\gamma(0)-\gamma'(0)$, and by the heat equation $|\gamma''|\le C_\varepsilon\tilde\rho(u)^2$. Hence for $b\ge1$, with $\kappa(b)=\sup_{|u|\ge b}|K(u)|$ and Lemma 1.1(a), (c),
$$\Big|\iint_{\Lambda^2}K\,\tilde r_{\ge2}\Big|\le C_\varepsilon R^m\Big(\int_{|u|\le b}|K|\tilde\rho^2du+\kappa(b)\int_{[-2R,2R]^m}\tilde\rho^2du\Big)\le C_\varepsilon R^m\big(C_b+\kappa(b)B(R)\big).$$
Divide by $\beta_R$ and let $R\to\infty$, then $b\to\infty$, then $\varepsilon\to0$: $\sum_{q\ge3}\operatorname{Var}J_q(S)=o(\beta_R)$. By Lemma 1.4(b) $\sum_{q\ge3}\operatorname{Var}J_q(N_R)\le2\sum_{q\ge3}\operatorname{Var}J_q(S)+2\mathbb E|N_R-S|^2$ has, after division by $\beta_R$, an upper limit $\le2\delta(s)$, for every $s<1$. Let $s\to1$. With (a) this gives (0.2).

**(c)** Let $J_2(N_R)=\iint k_R(\xi,\eta)dZ(\xi)dZ(\eta)$ with a symmetric kernel $k_R\in L^2(\mu\otimes\mu)$. $DJ_2(N_R)$ corresponds to $2\int k_R(\xi,\eta)dZ(\eta)$, and $\mathcal I[\phi\mathbf 1]$ to $\int\varphi(\eta)\kappa_R(\xi+\eta)dZ(\eta)$; so by (a) $2k_R(\xi,\eta)=\varphi(\eta)\kappa_R(\xi+\eta)+o(\beta_R^{1/2})$ in $L^2(\mu\otimes\mu)$. Let $\varepsilon>0$, let $\tilde\varphi$ be a bounded real even function with $\int|\varphi-\tilde\varphi|^2d\mu\le\varepsilon$, and
$$\tilde k_R(\xi,\eta)=\tfrac14(\tilde\varphi(\xi)+\tilde\varphi(\eta))\,\kappa_R(\xi+\eta).$$
By the symmetry of $k_R$ and (3.1) $\|k_R-\tilde k_R\|^2_{L^2(\mu\otimes\mu)}\le C\varepsilon\beta_R+o(\beta_R)$ and $\|\tilde k_R\|_{L^2}^2\le C\beta_R$. The operator with the kernel $\kappa_R(\xi-\eta)$ on $L^2(\mu)$ is $T^*T$ with the operator $T$ of Lemma 1.1(b), so its norm is at most $CB(R)$, and the operator norm of $\tilde k_R$ is at most $C_\varepsilon B(R)$. Let $X=c(\ell)\int_\Lambda F\,dx=\int x_RdZ$, $x_R=c(\ell)\kappa_R$, and $Y=\iint\tilde k_RdZdZ$. For $W_R=X+Y$ and the generator $L$ of the Ornstein–Uhlenbeck semigroup, $\Gamma:=\langle DW_R,-DL^{-1}W_R\rangle=\|x_R\|^2+\frac32\langle x_R,DY\rangle+\frac12\|DY\|^2$, $\mathbb E\Gamma=\operatorname{Var}W_R$, and
$$\operatorname{Var}\Gamma\le C\big(\|\tilde k_Rx_R\|^2+\|\tilde k_R\circ\tilde k_R\|_{L^2}^2\big)\le C_\varepsilon B(R)^2\big(\|x_R\|^2+\|\tilde k_R\|_{L^2}^2\big)\le C_\varepsilon B(R)^2\beta_R=o(\beta_R^2),$$
because $B(R)=o(R^m)$. Let $\sigma_R^2=\operatorname{Var}N_R$; by assumption and (b) $\sigma_R^2\ge c'\beta_R$ for large $R$. By Stein's method on the Gaussian space [NP, Theorem 2.9.1], if $\operatorname{Var}W_R/\sigma_R^2\to w$ along a sequence $R\to\infty$, then $W_R/\sigma_R\Rightarrow\mathcal N(0,w)$ along this sequence. ($\mathbb E[W_R\phi(W_R/\sigma_R)]=\sigma_R^{-1}\mathbb E[\phi'(W_R/\sigma_R)\Gamma]$ for $\phi\in C_c^\infty(\mathbb R)$; divide by $\sigma_R$. The laws of $W_R/\sigma_R$ are tight, and a limit law $\pi$ satisfies $\int x\phi\,d\pi=w\int\phi'd\pi$ for all $\phi\in C_c^\infty$, which characterizes $\mathcal N(0,w)$.) By (a), (b) $\limsup_R\mathbb E|N_R-\mathbb EN_R-W_R|^2/\sigma_R^2\le C\varepsilon$; so $|w-1|\le C\varepsilon^{1/2}$. As $\varepsilon$ is arbitrary, $(N_R-\mathbb EN_R)/\sigma_R\Rightarrow\mathcal N(0,1)$. $\square$

---

## 4. Bounded Bessel constant: Corollary 17

This is Theorem C of the sheet N225, which was proved in [III, Theorem 13] for cubes and under a further hypothesis (O); that (O) and [I, Theorem 3] are superfluous and that balls can be treated was found in the audit [IIIa, S1, S2, E1]. We came to the first two points independently. Section 1 contains all that is needed: if $\sup_RB(R)<\infty$, then $\mu$ has a bounded density and $\partial^\alpha K\to0$ for $|\alpha|\le6$ [III, Lemma 1(b)]; so (A) holds. In [III, Section 4] replace [III, Lemmas 4, 5, 6] by Lemmas 1.3, 1.4, 1.5 and $\mathsf j_\infty$ by $J_\infty$. The proof there uses about the window only that $|\Lambda_R\triangle(\Lambda_R+u)|=o(R^m)$ for fixed $u$, the bounds for the operators with the kernels $K$, $K^{\le b}$, $K^{>b}$, the mean ergodic theorem, the lower bound $\operatorname{Var}N_R\ge c'R^m$ of Theorem B(a) of the sheet N225 (cubes and balls, $C^3$ paths, $\mu$ not singular), and, for the last claim, that $R^{-m}|\kappa_R|^2$ has the integral $(2\pi)^m|W|$ and concentrates at $0$. All this is true for both windows. $c_{\mathrm{LS}}(0)=0$ is Lemma 1.6(d). $\square$

*Remark.* On a closed manifold the situation is different: there every component of the zero set is counted, so a saddle that joins two components which are both large in the scale $1/L$ changes the count, and the local jump need not stabilise. So the property (LU) and [I, Theorem 3] are needed in [I], and also for the identification of the constants in [III, Theorem 13(d), Corollary 14].

---

## 5. Long-range correlations: proof of Corollary 18

By Lemma 1.1(d) and the hypothesis $B(R)R^m\le CV_R$, and $V_R\le CB(R)R^m$ by (3.1). So $B(R)\to\infty$, and $o(B(R)R^m)=o(V_R)$. By Lemma 1.6(c), for $b\ge1$,
$$0\le Q_R\le|\Lambda_R|\int_{[-2R,2R]^m}|K(u)||r_1(u)|du\le C_bR^m+C\sup_{|u|\ge b}|r_1(u)|\,R^m\int_{[-2R,2R]^m}|K|\,du\le C_bR^m+C\sup_{|u|\ge b}|r_1(u)|\,V_R ,$$
so $Q_R=o(V_R)$. Theorem 15(a), (b) gives the first claim; $\int_\Lambda F$ is Gaussian. If $K(x)=(1+o(1))|x|^{-\alpha}L(|x|)$, then by Karamata's theorem $\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|du\le CR^{m-\alpha}L(R)$ and $V_R\sim R^{2m-\alpha}L(R)\iint_{W\times W}|x-y|^{-\alpha}dxdy$. $\square$

---

## 6. Surfaces: proof of Corollary 19

$\mu_s=a\sigma_M$ satisfies $\mu_s(B(\xi,r))\le Cr^{d_0}$, so $B(R)\le CR^{m-d_0}$ by Lemma 1.1(e). Let
$$\Psi_R(\xi)=R^{-(2m-d_0)}\int\kappa_R(\xi-\eta)^2d\mu(\eta),\qquad\kappa_R(\zeta)^2=R^{2m}\kappa_1(R\zeta)^2 .$$
$\kappa_1(\zeta)^2\le\mathsf m(\zeta)$ with $\mathsf m(\zeta)=\prod_{i\le m}\min(1,4\zeta_i^{-2})$ for the cube and $\mathsf m(\zeta)=C(1+|\zeta|)^{-m-1}$ for the ball.

**Claim.** (i) $\Psi_R\le C$ on $\mathbb R^m$. (ii) $\Psi_R(\xi)\to0$ for $\xi\notin M$. (iii) $\Psi_R(\xi)\to a(\xi)\,q(T_\xi M)$ for $\sigma_M$-almost every $\xi\in M$.

*Proof.* The part $\rho\,d\eta$ of $\mu$ contributes at most $R^{-(2m-d_0)}\|\rho\|_\infty(2\pi)^m|\Lambda_R|\to0$. Cover $M$ by finitely many patches, each of which is the graph of a $C^1$ function with bounded gradient over a ball of a coordinate plane $\mathbb R^{I}$, $\#I=d_0$. On such a patch $\mathcal M$
$$R^{d_0}\int_{\mathcal M}\mathsf m(R(\xi-\eta))\,d\sigma_M(\eta)\le C .\tag{6.1}$$
For the cube the left side is at most $C\int_{\mathbb R^I}R^{d_0}\prod_{i\in I}\min(1,4R^{-2}(\xi_i-t_i)^{-2})dt$; for the ball use $\sigma_M(B(\xi,r))\le Cr^{d_0}$ and $d_0<m+1$. This proves (i). Let the distance of $\xi$ from $\mathcal M$ be at least $\delta>0$. For the ball the left side of (6.1) is at most $CR^{d_0}(R\delta)^{-m-1}$. For the cube, for every $\eta\in\mathcal M$ one of the factors is at most $C_\delta R^{-2}$; if its index is not in $I$, we gain the factor $C_\delta R^{-2}$ in (6.1), and if it is in $I$, the integral over $|\xi_i-t_i|\ge c_\delta$ gives the factor $C_\delta R^{-1}$. This proves (ii). (iii) Let $\xi\in M$ be a Lebesgue point of $a$ (with respect to $\sigma_M$). Take patches such that $\xi$ belongs to one patch $\mathcal M$ and has a positive distance from the closure of $M\setminus\mathcal M$; the latter part contributes $o(1)$. On $\mathcal M$ $|\eta-\xi|\le C|\eta_I-\xi_I|$; so the part $|\eta-\xi|\ge b/R$ of the integral in (6.1) is at most $C/b$. In the part $|\eta-\xi|<b/R$ put $\eta=\xi+\zeta/R$: the surfaces $R(M-\xi)$ converge to $T_\xi M$ in $C^1$ on bounded sets, $\kappa_1$ is continuous, and $a$ may be replaced by $a(\xi)$ because $\xi$ is a Lebesgue point. So this part tends to $a(\xi)\int_{T_\xi M,|\zeta|<b}\kappa_1^2d\zeta$. Let $b\to\infty$. $\square$

By the claim and dominated convergence with respect to the finite measure $\varphi^2d\mu$,
$$R^{-(2m-d_0)}Q_R=\int\Psi_R\varphi^2d\mu\to\int_M\varphi^2a^2q(T_\omega M)d\sigma_M=2\mathfrak q,\qquad R^{-(2m-d_0)}\iint_{\Lambda_R^2}K(x-y)^2dxdy\to\int_Ma^2q(T_\omega M)d\sigma_M ,\tag{6.2}$$
the second one with $\varphi$ replaced by $1$. Since $0\notin M$, $R^{-(2m-d_0)}V_R=\Psi_R(0)\to0$. If $a=0$ $\sigma_M$-almost everywhere, then $B(R)$ is bounded, $\mathfrak q=0$, and $\operatorname{Var}N_R=O(R^m)$ by Lemma 1.4(b). Otherwise the second limit in (6.2) is positive ($q(V)>0$ for every $V$), and by (3.1) with $\varphi=1$ $\iint_{\Lambda_R^2}K^2\le CB(R)R^m$; so $B(R)R^m\asymp R^{2m-d_0}$, $B(R)\to\infty$, and Theorem 15(b), (c) gives the claims.

*Monochromatic waves.* Here $\varphi$ is constant by Lemma 1.6(d), and $\varphi=\int\varphi d\mu=\ell c(\ell)$ by (0.1). So $\frac12Q_R=\frac12\ell^2c(\ell)^2\iint_{\Lambda_R^2}K(x-y)^2dxdy$. By Proposition 16 $c=-\nu_\star'$ almost everywhere. $\nu_\star$ is not constant: $\nu_\star(\ell)\to0$ as $\ell\to\infty$, and $\nu_\star(0)>0$, because $K\in\mathcal H$ is positive at $0$ and negative on some sphere about $0$ (a Bessel function), so that with positive probability $F$ is positive at $0$ and negative on this sphere, and then a component of $\{F\ge0\}$ and one of $\{F=0\}$ lie inside it. A Lipschitz function that is not constant has a derivative $\ne0$ on a set of positive measure. $\square$

---

## 7. The spectral measure as a parameter: proof of Theorem 20

In this section $\Lambda_R=\mathsf C_R$; $\nu$ does not depend on the window.

**(a)** Let $F_0$, $F_1$ be independent with the spectral measures $\mu_0$, $\mu_1$, and $A_t=\sqrt{1-t}\,F_0+\sqrt t\,F_1$, $0<t<1$, a field with the spectral measure $\mu_t$. ($F_0$ and $F_1$ have $C^3$ paths, because $\sqrt{1-t}\,F_0=\mathbb E[A_t|F_0]$, $\sqrt t\,F_1=\mathbb E[A_t|F_1]$, and the $C^3$ norm of $A_t$ on a ball has a finite mean.) Let $0<s_1<s_2<1$. As in the proof of Lemma 1.3, almost surely the zeros $(t,x)$ of $(A_t-\ell,\nabla_xA_t)(x)$, $s_1\le t\le s_2$, $x$ in the strata, are non-degenerate events, occur at different times $\ne s_1,s_2$, and
$$N_R(A_{s_2})-N_R(A_{s_1})=\sum_{(t,x)}\sigma_x(A_t)\operatorname{sgn}\partial_tA_t(x).$$
(The field $(t,x)\mapsto(A_t,\nabla_xA_t)(x)$ has $C^2$ paths, and for $x\ne y$ its values at $(t,x)$, $(t,y)$ are jointly non-degenerate by (A).) By the Kac–Rice formula with marks the mean of the right side is $\int_{s_1}^{s_2}\int p\,\mathbb E[\sigma_x(A_t)|\det\nabla_x^2A_t(x)|\,\partial_tA_t(x)|\mathcal A_x(A_t)]dv(x)dt$, $p$ the density of $(A_t,\nabla_xA_t)(x)$ at $(\ell,0)$. Now $\partial_tA_t=-\frac12(1-t)^{-1/2}F_0+\frac12t^{-1/2}F_1$ has with $A_t(y)$ the covariance $\frac12\int e^{i(x-y)\cdot\xi}d(\mu_1-\mu_0)$. Let $b_t=d(\mu_1-\mu_0)/d\mu_t$, a bounded even function, $|b_t|\le\max(\frac1t,\frac1{1-t})$. $\frac12(M_{b_t}A_t)(x)$ has the same covariance with $A_t(y)$; so it is the conditional mean of $\partial_tA_t(x)$ given $A_t$, and we may replace $\partial_tA_t$ by $\frac12M_{b_t}A_t$. As in Section 2, for each $t$ the inner integral divided by $R^m$ tends to
$$\tfrac12p_U(\ell,0)\,\mathbb E\big[J_\infty(A_t-\ell)|\det D^2A_t(0)|(M_{b_t}A_t)(0)\,\big|\,(A_t,\nabla A_t)(0)=(\ell,0)\big]=\tfrac12\int\varphi_tb_td\mu_t=\tfrac12\int\varphi_td(\mu_1-\mu_0)$$
by Lemma 1.2(c), (d), the Cauchy–Schwarz inequality and (0.1), and it is bounded uniformly in $R\ge1$ and $t\in[s_1,s_2]$. Dominated convergence gives (0.4) (in particular the right side is a measurable function of $t$).

**Lemma 7.1 (continuity of the density).** Let $\mathcal F$ be a family of fields with (A), $\mathbb E|\partial^\alpha F(0)|^2\le A_1$ for $|\alpha|\le3$ and $\operatorname{Cov}(F(0),\nabla F(0))\ge A_1^{-1}$. (a) $0\le\nu_\star(F)-R^{-m}\mathbb EN_R(F)\le C(A_1)/R$ for $R\ge1$, $F\in\mathcal F$ and all levels $\ell$. (b) If $F_j\in\mathcal F$ and the spectral measures of $F_j$ converge weakly to that of $F_\infty\in\mathcal F$, then $\nu_\star(F_j)\to\nu_\star(F_\infty)$.

*Proof.* (a) Divide $\Lambda_{kR}$ into $k^m$ translates of $\Lambda_R$. A component contained in the interior of $\Lambda_{kR}$ is contained in the interior of one of them or meets the boundary of one of them. The mean number of the components of $\{F=\ell\}$, respectively $\{F\ge\ell\}$, that meet $\partial\Lambda_R$ is at most $CR^{m-1}$: it is at most the number of the components of $\{F=\ell\}\cap\partial\Lambda_R$, respectively $\{F\ge\ell\}\cap\partial\Lambda_R$. A component of the second set contains a maximum of $F|_{\partial\Lambda_R}$ on it, that is a vertex or a critical point along a face. The number of the components of the first set is at most the number of the components of $\{F\ne\ell\}\cap\partial\Lambda_R$ (almost surely, because $\partial\Lambda_R$ is homeomorphic to a sphere, and for $m\ge3$ a closed hypersurface with $k$ components divides the sphere into $k+1$ parts), and each of these contains a vertex or a critical point along a face. So $R^{-m}\mathbb EN_R\le(kR)^{-m}\mathbb EN_{kR}\le R^{-m}\mathbb EN_R+C/R$; let $k\to\infty$. (b) For fixed $R$ $F_j\to F_\infty$ in law in $C^2(\Lambda_R)$, and $N_R(F_j)\to N_R(F_\infty)$ in law (almost surely $F_\infty$ has no event at the level $\ell$, and then the count is locally constant in $C^2$, [BMM25, Lemma 1]). By (2.1) $N_R(F_j)$ is at most the number $Y_j$ of the critical points of $F_j$ along the strata. $Y_j\to Y_\infty$ in law (these critical points are almost surely non-degenerate for $F_\infty$ and do not lie on the boundary of their face), and $\mathbb EY_j\to\mathbb EY_\infty$, since the integrand of the Kac–Rice formula depends continuously on the covariance matrix of the derivatives of order $\le2$ at one point. So the $Y_j$ are uniformly integrable, hence also the $N_R(F_j)$, and $\mathbb EN_R(F_j)\to\mathbb EN_R(F_\infty)$. With (a) the claim follows. $\square$

**(b)** By Lemma 7.1 $\nu$ is continuous on $[0,1]$; as $\nu(0)\ne\nu(1)$, it is not constant on $(0,1)$. By (0.4) the set of the $s\in(0,1)$ with $\int\varphi_sd(\mu_1-\mu_0)\ne0$ has positive measure. For these $s$ $\varphi_s\ne0$ on a subset of $\{a_0+a_1>0\}$ of positive $\sigma_M$-measure, so $\mathfrak q>0$ in Corollary 19 with $a=(1-s)a_0+sa_1$, $\rho=0$.

**(c)** Let $M=\mathbb S^{m-1}\cup\lambda\mathbb S^{m-1}$, and let $\mu_0,\mu_1$ be the uniform probability measures on the two spheres. $\mu_s$ satisfies (A) for $0\le s\le1$, since its support contains a sphere. Let $\varphi_s$ belong to $\star=\mathrm{LS}$, $\ell=0$. By Lemma 1.6(d) $\varphi_s$ is constant on each of the two spheres, with values $\varphi_s^{(0)}$, $\varphi_s^{(1)}$. By (0.1) with $b=1$ $(1-s)\varphi_s^{(0)}+s\varphi_s^{(1)}=0$. By (0.4) $\nu$ is locally Lipschitz on $(0,1)$ ($\int\varphi_s^2d\mu_s$ is bounded for $s$ in compact subsets of $(0,1)$), and $\nu'(s)=\frac12(\varphi_s^{(1)}-\varphi_s^{(0)})$ for almost every $s$. So for almost every $s$
$$\varphi_s^{(0)}=-2s\,\nu'(s),\qquad\varphi_s^{(1)}=2(1-s)\,\nu'(s).$$
Apply (6.2) to $\mu_s$, and to $\mu_0$, $\mu_1$ with $\varphi=1$. The function $a$ equals $(1-s)a_0$ on the first sphere and $sa_1$ on the second one, $a_i$ the constant density of $\mu_i$. So
$$\lim R^{-(m+1)}Q_R=(1-s)^2(\varphi_s^{(0)})^2\lim R^{-(m+1)}\!\iint_{\Lambda_R^2}K_1^2+s^2(\varphi_s^{(1)})^2\lim R^{-(m+1)}\!\iint_{\Lambda_R^2}K_\lambda^2=4s^2(1-s)^2\nu'(s)^2\lim R^{-(m+1)}\!\iint_{\Lambda_R^2}(K_1^2+K_\lambda^2)$$
for both windows, and Corollary 19 gives (0.5) and the asymptotic normality if $\nu'(s)\ne0$. $\nu(1)=\lambda^m\nu(0)$ because $G_\lambda$ has the law of $G_1(\lambda\,\cdot)$, and $\nu(0)>0$ (Section 6). As $\lambda\ne1$, $\nu$ is not constant, so $\nu'\ne0$ on a set of positive measure. $\square$

*Remarks.* (1) *Heuristics for (0.5).* The local intensities of the two waves fluctuate independently, $\frac1{|\Lambda_R|}\int_\Lambda G_i^2=1+e_i$; the count follows the density at the local ratio of the intensities, $\frac s{1-s}\cdot\frac{1+e_1}{1+e_0}$, so $N_R-\mathbb EN_R\approx|\Lambda_R|s(1-s)\nu'(s)(e_1-e_0)$, and $\operatorname{Var}\int_\Lambda(G_i^2-1)=2\iint K_i^2$. (2) An absolutely continuous part in place of the first wave does not change the picture: let $\mu_0=\mathbf 1_{\{|\xi|\le\lambda\}}d\xi$ and $\mu_1$ uniform on the unit sphere. Then $\int\varphi_sd\mu_1=2(1-s)\nu'(s)$ by the same computation, and $\nu(0)$ is a multiple of $\lambda^m$; so for all $\lambda$ except one the variance of the number of nodal components has the exact order $R^{m+1}$ for a set of $s$ of positive measure, although the spectral measure has an absolutely continuous part that is bounded below on a ball. (3) For the isotropic monochromatic wave itself $\varphi=\ell c(\ell)=0$ at $\ell=0$; two frequencies are needed.

---

## 8. Two arms: a count of saddles

*Regular functions.* Let $\varrho>0$. A function $g\in C^2(\bar B_\varrho)$ with $g(0)=0$, $\nabla g(0)=0$ is *$\varrho$-regular* if $D^2g(0)$ is invertible, $g$ has no critical point with the value $0$ in $\bar B_\varrho\setminus\{0\}$, and $0$ is not a critical value of $g|_{\partial B_\varrho}$. Let $n_+$ be the number of the positive eigenvalues of $D^2g(0)$. If $n_+=1$, then for small $\varepsilon>0$ the set $\{g>\varepsilon\}$ has two components $\mathsf D_1,\mathsf D_2$ near $0$. $\mathsf T_\varrho$ is the set of the $\varrho$-regular $g$ with $n_+=1$ for which $\mathsf D_1$ and $\mathsf D_2$ lie in different components of $\{g>\varepsilon\}\cap\bar B_\varrho$, both of which meet $\partial B_\varrho$ (for all small $\varepsilon$; there are no critical values in an interval $(0,\varepsilon_0]$, so the choice does not matter, and one may take $\{g-\varepsilon p>0\}$ instead, $p$ a bump function as in Section 0). $\mathsf G_\varrho$ is the set of the $\varrho$-regular $g$ with $g\notin\mathsf T_\varrho$ and $-g\notin\mathsf T_\varrho$. For $\varrho<\varrho'$ and functions that are regular for both radii
$$\mathsf T_{\varrho'}\subset\mathsf T_\varrho,\qquad\mathsf G_\varrho\subset\mathsf G_{\varrho'},\tag{8.1}$$
since a path from $\mathsf D_i$ to $\partial B_{\varrho'}$ meets $\partial B_\varrho$. $G^\ell$ is almost surely $\varrho$-regular for every fixed $\varrho$ (Bulinskaya's lemma).

**Lemma 8.1 (one short arm determines the jump; [III, Lemma 2]).** There is a function $\mathsf j_\varrho=\mathsf j_\varrho^\star$ on $\mathsf G_\varrho$ with values in $\{-1,0,1\}$ and the following property. Let $g\in C^2(\mathbb R^m)$ have no critical point with the value $0$ except $0$, let $g|_{\bar B_\varrho}\in\mathsf G_\varrho$, and let $\mathcal D\supset\bar B_\varrho$ be a bounded open set. Then $\sigma^{\mathcal D}(g)=\mathsf j_\varrho(g)$. So $J_\infty(g)=\mathsf j_\varrho(g)$ and $r_\infty(g)\le\varrho$.

*Proof.* Let $V,p,Z^\pm$ be as in the proof of Lemma 1.2.
*Excursion sets.* If $n_+=0$, a component is born near $0$; $\mathsf j=1$. If $n_+\ge2$, $\{g\pm\varepsilon p\ge0\}$ is connected and not empty near $0$ for both signs; $\mathsf j=0$. Let $n_+=1$. The passage joins $\mathsf D_1$ and $\mathsf D_2$. If they lie in one component of $\{g-\varepsilon p\ge0\}\cap\bar B_\varrho$, then $\mathsf j=0$. Otherwise one of the two components in $\bar B_\varrho$ does not meet $\partial B_\varrho$, since $g\notin\mathsf T_\varrho$. It is a component of the excursion set contained in $\mathcal D$, and it is joined to another one, which is contained in $\mathcal D$ if and only if the new one is; $\mathsf j=-1$.
*Level sets, $m\ge3$.* If $n_+=0$ or $m$, then $\mathsf j=1$ or $-1$. If $2\le n_+\le m-2$, then $Z^+$ and $Z^-$ are connected near $0$ and have the same arms; $\mathsf j=0$. Let $n_+=1$. Near $0$, $Z^-$ consists of two sheets, which bound $\mathsf D_1$ and $\mathsf D_2$, and $Z^+$ of a cylinder with the same boundary. Let $C_i$ be the component of $Z^-\cap\bar B_\varrho$ that contains the $i$-th sheet. If $C_1=C_2$, then $\mathsf j=0$. If $C_1\ne C_2$ and one of them does not meet $\partial B_\varrho$, it is a component contained in $\mathcal D$ and is joined to another one; $\mathsf j=-1$. The case that $C_1\ne C_2$ both meet $\partial B_\varrho$ does not occur: $C_1$ divides the ball $\bar B_\varrho$ into two parts. The set $\{g-\varepsilon p<0\}$ is connected near $0$ and touches both sheets, so it lies together with $\mathsf D_2$ on one side of $C_1$, and $\mathsf D_1$ on the other side. The component of $\{g-\varepsilon p>0\}\cap\bar B_\varrho$ that contains $\mathsf D_i$ contains a one-sided neighbourhood of $C_i$, so it meets $\partial B_\varrho$. Hence $g\in\mathsf T_\varrho$, a contradiction. For $n_+=m-1$ apply this to $-g$.
*Level sets, $m=2$.* The cases $n_+=0,2$ are as before. Let $n_+=1$. $\{g=0\}\cap\partial V$ consists of four points $1,2,3,4$ in cyclic order, $\mathsf D_1$ between $1$ and $2$, $\mathsf D_2$ between $3$ and $4$. Inside $V$, $Z^-$ joins $1$ with $2$ and $3$ with $4$, and $Z^+$ joins $2$ with $3$ and $4$ with $1$. The arcs of $\{g=0\}\cap(\bar B_\varrho\setminus V)$ that start at these points end on $\partial B_\varrho$ or at another one of these points, necessarily a neighbour. If all four end on $\partial B_\varrho$, then $g\in\mathsf T_\varrho$. So two neighbours are joined outside $V$, and $\mathsf j=-1$ if these are $1,2$ or $3,4$ and $\mathsf j=1$ if they are $2,3$ or $4,1$, whatever the other arcs do. $\square$

**Lemma 8.2 (deterministic).** Let $\mathfrak B$ be a box (a product of compact intervals) and $f$ a $C^3$ function near $\mathfrak B$. Suppose that the critical points of $f$ along the open faces of dimension $\ge1$ are non-degenerate and are not critical along a face of higher dimension, and that the values of $f$ at these points and at the vertices are pairwise different. Let $\mathcal T$ be the set of the critical points $x\in\operatorname{int}\mathfrak B$ of $f$ at which $D^2f(x)$ has exactly one positive eigenvalue and such that for small $\varepsilon>0$ the two components of $\{f>f(x)+\varepsilon\}$ near $x$ lie in different components of $\{f>f(x)+\varepsilon\}\cap\mathfrak B$, both of which meet $\partial\mathfrak B$. Then $\#\mathcal T$ is at most the number of the local maxima of $f|_{\partial\mathfrak B}$.

*Proof.* The *critical values* are the values of $f$ at the points named above. For $u$ that is not a critical value let $J(u)$ be the number of the components of $\{f>u\}\cap\mathfrak B$ that meet $\partial\mathfrak B$. For large $u$ $J(u)=0$, and $J$ is constant on intervals without critical values (isotopy principle). Let $u_0$ be a critical value and $\varepsilon>0$ small, $E^\pm=\{f>u_0\pm\varepsilon\}\cap\mathfrak B$, so $E^+\subset E^-$. A component of $\{f>u_0-\varepsilon\}\cap\partial\mathfrak B$ contains the point where $f|_{\partial\mathfrak B}$ attains its maximum on the component; the value there is larger than $u_0+\varepsilon$, unless the point is a local maximum of $f|_{\partial\mathfrak B}$ with the value $u_0$. There is at most one such point. So every component of $E^-$ that meets $\partial\mathfrak B$ contains a component of $E^+$ that meets $\partial\mathfrak B$, with at most one exception, and with no exception if $u_0$ is not the value of a local maximum of $f|_{\partial\mathfrak B}$. Hence $J(u_0-\varepsilon)\le J(u_0+\varepsilon)+1$ in the case of a local maximum of $f|_{\partial\mathfrak B}$ and $J(u_0-\varepsilon)\le J(u_0+\varepsilon)$ otherwise. If $u_0=f(x)$ with $x\in\mathcal T$, then two different components of $E^+$ that meet $\partial\mathfrak B$ lie in one component of $E^-$, so $J(u_0-\varepsilon)\le J(u_0+\varepsilon)-1$. As $J\ge0$, the claim follows. $\square$

> **Theorem 21.** Let $F$ be a stationary Gaussian field with (A) ($K\to0$ is not needed). For a ball $B$ of radius $\varrho\ge1$ let $\mathcal N_B$ be the number of the critical points $x\in B$ of $F$ with $F(x+\cdot)-F(x)\notin\mathsf G_\varrho$. Then
> $$\mathbb E\mathcal N_B^2\le C\varrho^{2m-2},\qquad\int_{\mathbb R}p_U(\ell,0)\,\mathbb E\big[|\det D^2G^\ell(0)|;\ G^\ell\notin\mathsf G_\varrho\big]\,d\ell\le\frac C\varrho .$$
> $C$ depends only on $m$ and on a bound for the second moments of the numbers of the critical points of $F$ along the faces of the dimensions $1,\dots,m-1$ of a unit cube. For almost every $\ell$ $\mathbb P(G^\ell\in\mathsf G_\varrho)\to1$ as $\varrho\to\infty$: at almost every level almost surely no saddle joins two unbounded components.

*Proof.* Cover $B$ by $C(m)$ boxes $\mathfrak B$ of diameter $\varrho$. By Bulinskaya's lemma and [AW, Proposition 6.5] $F$ satisfies almost surely the assumptions of Lemma 8.2 on each of them (critical values are different because $(F(x),\nabla F(x),F(y),\nabla F(y))$ is non-degenerate for $x\ne y$: one equation more than variables), and has no critical point on $\partial\mathfrak B$. Let $x\in\operatorname{int}\mathfrak B$ be a critical point of $F$ such that $g=F(x+\cdot)-F(x)\in\mathsf T_\varrho$. The two components $\mathsf D_1,\mathsf D_2$ of $\{g>\varepsilon\}$ near $0$ lie in different components of $\{g>\varepsilon\}\cap\bar B_\varrho$, both of which meet $\partial B_\varrho$. As $\mathfrak B\subset\bar B(x,\varrho)$, they lie in different components of $\{F>F(x)+\varepsilon\}\cap\mathfrak B$; and a path from $\mathsf D_i$ to $\partial B(x,\varrho)$ meets $\partial\mathfrak B$, because $\operatorname{int}\mathfrak B$ contains no point of $\partial B(x,\varrho)$. So $x\in\mathcal T$, and by Lemma 8.2 the number of these points is at most the number of the critical points of $F$ along the faces of the dimensions $1,\dots,m-1$ of $\mathfrak B$, plus $2^m$. These faces are covered by $C\varrho^{m-1}$ unit cubes of the same or lower dimension, and the number of the critical points along such a cube has a finite second moment [EF16]. So the second moment is at most $C\varrho^{2m-2}$. Since $-F$ has the law of $F$, the same holds for the points $x$ with $-g\in\mathsf T_\varrho$. This proves the first claim ($g$ is $\varrho$-regular for all critical points $x\in B$, almost surely). By the Kac–Rice formula with marks for the zeros of $\nabla F$, and disintegration with respect to $F(x)$, $|B|$ times the integral in the second claim is $\mathbb E\mathcal N_B\le C\varrho^{m-1}$. The last claim follows by (8.1), since the determinant is almost surely not $0$. $\square$

*Remarks.* (1) The proof uses neither the Gaussian law, beyond the regularity of the critical points, nor any decay of correlations. For Bernoulli percolation the same count says: if the edges are opened in the order of independent uniform labels, the number of the edges in a box that join two different clusters which both reach the boundary is at most the number of the boundary points. A numerical check of Lemma 8.2 (272 samples of four planar fields on grids of side $21$ to $84$: no violation; the number of these saddles divided by the area decreases like the inverse side) is in `code_A4/merge_count.py`. (2) The second moment has the order of the square of the bound for the first one. This is used in Section 9.

---

## 9. Strongly correlated fields

**The class $(\mathrm{SC})_\alpha$,** $0<\alpha<m$. $\mu$ has an even density $\rho\in C^\infty(\mathbb R^m\setminus\{0\})$, and there are $k>\frac m2+3$ and constants with
$$c'|\xi|^{\alpha-m}(1+|\xi|)^{m-\alpha-2k}\le\rho(\xi)\le C|\xi|^{\alpha-m}(1+|\xi|)^{m-\alpha-2k},\quad|\partial^\beta\rho(\xi)|\le C_\beta|\xi|^{-|\beta|}\rho(\xi)\ \text{ for all }\beta,\quad\lim_{\xi\to0}|\xi|^{m-\alpha}\rho(\xi)=c_0>0 .$$
Example: $\rho(\xi)=|\xi|^{\alpha-m}(1+|\xi|^2)^{(m-\alpha)/2-k}$. Then $K(x)\sim C_K|x|^{-\alpha}$, $C_K>0$, and (A) holds since $\mu$ has a density.

> **Theorem 22.** Let $m\ge2$, $0<\alpha<\min(2,m)$, and let $F$ be a field of the class $(\mathrm{SC})_\alpha$. Let $\star\in\{\mathrm{LS},\mathrm{ES}\}$, and $\kappa=1-\frac\alpha2>0$.
> (a) *Two arms at every level.* For every $\varepsilon>0$, locally uniformly in $\ell\in\mathbb R$, $p_U(\ell,0)\,\mathbb E[|\det D^2G^\ell(0)|;G^\ell\notin\mathsf G_\varrho]\le C_\varepsilon\varrho^{-\kappa+\varepsilon}$ for $\varrho\ge1$. $\nu_\star\in C^1(\mathbb R)$, and $\nu_\star'=-c_\star$ everywhere.
> (b) *Two terms at every level.* Let $\alpha<1$. Then $\nu_\star\in C^2(\mathbb R)$, and for every $\ell$ and every $\delta<\min(\alpha,2-2\alpha)$
> $$\mathbb E\Big|N_R-\mathbb EN_R+\nu_\star'(\ell)\int_{\Lambda_R}F\,dx-\tfrac12\nu_\star''(\ell)\int_{\Lambda_R}\big(F^2-K(0)\big)dx\Big|^2=O(R^{2m-2\alpha-\delta}).$$
> (c) Let $\alpha<1$, $\nu_\star'(\ell)=0$ and $\nu_\star''(\ell)\ne0$. Then
> $$\frac{\operatorname{Var}N_R}{R^{2m-2\alpha}}\longrightarrow\tfrac12\nu_\star''(\ell)^2C_K^2\iint_{W\times W}\frac{dx\,dy}{|x-y|^{2\alpha}},$$
> and $R^{\alpha-m}(N_R-\mathbb EN_R)$ converges in law to a random variable that is **not Gaussian** (a non-zero element of the second Wiener chaos, of Rosenblatt type). $\nu_{\mathrm{LS}}'(0)=0$; so this is the case of the nodal components whenever $\nu_{\mathrm{LS}}''(0)\ne0$.
> (d) For all $m\ge2$ and $0<\alpha<1$ there are fields of the class $(\mathrm{SC})_\alpha$ with $\nu_{\mathrm{LS}}''(0)\ne0$.
> (e) Let $1\le\alpha<2$. For every $\ell$ and every $\varepsilon>0$
> $$\mathbb E\Big|N_R-\mathbb EN_R+\nu_\star'(\ell)\int_{\Lambda_R}F\,dx\Big|^2=O(R^{2m-2+\varepsilon}).$$
> So in the plane $c'R^2\le\operatorname{Var}N_R\le C_\varepsilon R^{2+\varepsilon}$ for large $R$ at every level with $\nu_\star'(\ell)=0$, in particular for the nodal components.

So for strongly correlated fields with $\alpha<1$ the number of the nodal components has fluctuations of the order $R^{m-\alpha}$, larger than the square root of the volume and smaller than the order $R^{m-\alpha/2}$ at levels with $\nu_\star'(\ell)\ne0$ (Corollary 18), and there is no central limit theorem.

*Plan.* By Lemma 1.3(b) the left side of (b) is $\int_0^1\mathbb E\|\mathcal I[\theta_{\sqrt t}-c-\sqrt t\,bF]\|^2dt$, $b=\nu''(\ell)$. We decompose $\theta_{\sqrt t}$ by the size of the arms that decide the jump. Contributions of two distant points are expanded in the correlation (Lemma 9.2). For two points whose distance is smaller than the arms we need the second moment of the number of the saddles with long arms at the *fixed* level $\ell$; it comes from Theorem 21 by a shift of the level (Lemma 9.1).

### 9.1 The covariance and the reproducing kernel space
*(9.1)* $|\partial^\beta K(x)|\le C_\beta|x|^{-\alpha-|\beta|}$ for $|x|\ge1$ and all $\beta$, and $|x|^\alpha K(x)\to C_K>0$ as $|x|\to\infty$. (Split $\rho$ dyadically, $|\xi|\sim2^j$: the $j$-th part of $\partial^\beta K(x)$ is at most $C_n2^{j(m+|\beta|)}\sup_{|\xi|\sim2^j}\rho\cdot(1+2^j|x|)^{-n}$. Sum over $j$; for the limit replace $\xi$ by $\xi/|x|$.) $F$ has $C^3$ paths since $2k>m+6$. By Lemma 1.1(d) $B(R)\le CR^{m-\alpha}$.
*(9.2)* For a function $h$ with Fourier transform $\hat h$ we have $\|h\|_{\mathcal H}^2=(2\pi)^{-2m}\int|\hat h|^2\rho^{-1}d\xi$. So there is $n=n(m,k)$ such that for $g\in C_c^n(B_4)$, $L\ge1$: $\|g(\cdot/L)\|_{\mathcal H}\le C\|g\|_{C^n}L^{\alpha/2}$; and for $G\in C_c^n(B_4\times B_4)$, $L_1,L_2\ge1$: $\|G(\cdot/L_1,\cdot/L_2)\|_{\mathcal H\otimes\mathcal H}\le C\|G\|_{C^n}(L_1L_2)^{\alpha/2}$. ($\int L^{2m}|\hat g(L\xi)|^2\rho(\xi)^{-1}d\xi=L^m\int|\hat g(\zeta)|^2\rho(\zeta/L)^{-1}d\zeta$ and $\rho(\zeta/L)^{-1}\le CL^{\alpha-m}|\zeta|^{m-\alpha}(1+|\zeta|)^{2k}$.) In particular $\mathcal H$ contains all smooth functions with compact support. Let $\psi\in C_c^\infty(B_2)$, $\psi=1$ on $B_1$, $\psi_L=\psi(\cdot/L)$.

### 9.2 Two arms at a fixed level

For $x\in\mathbb R^m$, $\varrho\ge1$ let $\mathfrak m_\varrho(x)=\mathfrak m_\varrho(x;\ell,s)=\langle|\det D^2A(x)|\,\mathbf 1\{A(x+\cdot)-\ell\notin\mathsf G_\varrho\}\rangle_x$ (full gradient in $\mathcal A_x$). By (8.1) $\mathfrak m_{\varrho'}\le\mathfrak m_\varrho$ for $\varrho<\varrho'$ (almost surely, for given $x,\varrho,\varrho'$).

**Lemma 9.1.** Let $\mathcal I_0\subset\mathbb R$ be a compact interval and $\varepsilon>0$. There is $C$ such that for $R\ge2$, $1\le\varrho\le R$, $\ell\in\mathcal I_0$, $0<t\le1-R^{-4}$, $s=\sqrt t$, and every ball $B$ of radius $\varrho$
$$\mathbb E\Big(\int_B\mathfrak m_\varrho(x)\,dx\Big)^2\le CR^\varepsilon(1-t)^{-1}\varrho^{2m-2\kappa}.\tag{9.3}$$

*Proof.* For $\varrho\le2$ the left side is at most $\iint_{B\times B}I_t(x,y)dxdy\le C\mathsf g(t)\le C(1-t)^{-1}$ by Lemma 1.4(a) (with full gradients, $k=m$). Let $\varrho>2$, $B=B(x_0,\varrho)$, and $\psi_*=\psi((\cdot-x_0)/2\varrho)$. So $\psi_*=1$ on $\bar B(x,\varrho)$ for all $x\in B$, and $\|\psi_*\|\le C\varrho^{\alpha/2}$ by (9.2). Let $w=s'\varrho^{-\alpha/2}$, $s'=(1-t)^{1/2}$, and $|\zeta|\le w$.
*Shift of the level.* On $\bar B(x,\varrho)$ $A-(\ell+\zeta)=(sF+s'(F'-\frac\zeta{s'}\psi_*))-\ell$. By the Cameron–Martin formula the law of $F'-\frac\zeta{s'}\psi_*$ has with respect to the law of $F'$ the density $D_\zeta(F')=\exp(-\frac\zeta{s'}I'(\psi_*)-\frac{\zeta^2}{2s'^2}\|\psi_*\|^2)$, $I'$ the isonormal process of $F'$; here $\frac{|\zeta|}{s'}\|\psi_*\|\le C$. So for $x\in B$, by disintegration,
$$\mathfrak m_\varrho(x;\ell+\zeta,s)=\big\langle|\det D^2A(x)|\,\mathbf 1\{A(x+\cdot)-\ell\notin\mathsf G_\varrho\}\,D_\zeta(F')\big\rangle_x ,$$
$\langle\cdot\rangle_x$ with the level $\ell$. On the event $D_\zeta\ge R^{-\varepsilon}$ we estimate $D_\zeta$ from below:
$$\mathfrak m_\varrho(x;\ell,s)\le R^\varepsilon\,\mathfrak m_\varrho(x;\ell+\zeta,s)+\mathfrak r_\zeta(x),\qquad\mathfrak r_\zeta(x)=\big\langle|\det D^2A(x)|\,\mathbf 1\{D_\zeta(F')<R^{-\varepsilon}\}\big\rangle_x .\tag{9.4}$$
Under $\mathcal A_x(A)$ $\frac\zeta{s'}I'(\psi_*)$ is a Gaussian variable with a bounded variance and a bounded mean; so $\mathbb P(D_\zeta<R^{-\varepsilon}|\mathcal A_x(A))\le Ce^{-c'(\varepsilon\log R)^2}\le C_nR^{-n}$ for every $n$. In (1.1) $C_s\le C(s')^{-m-1}\le CR^{2(m+1)}$. So $\mathbb E\mathfrak r_\zeta(x)^2\le C_nR^{-n}$ for every $n$.
*Average over the shift.* Integrate (9.4) over $x\in B$ and take the mean over $|\zeta|\le w$. By the Kac–Rice formula with marks for the critical points of $A$, given $F$, and disintegration with respect to $A(x)$,
$$\int_B\mathfrak m_\varrho(x;\ell,s)dx\le\frac{R^\varepsilon}{2w}\int_{\mathbb R}\int_B\mathfrak m_\varrho(x;\ell',s)\,dx\,d\ell'+\mathfrak R=\frac{R^\varepsilon}{2w}\,\mathbb E[\mathcal N_B(A)|F]+\mathfrak R,\qquad\mathbb E\mathfrak R^2\le C_nR^{-n}.$$
$A$ has the law of $F$; by Theorem 21 and Jensen's inequality $\mathbb E(\mathbb E[\mathcal N_B(A)|F])^2\le C\varrho^{2m-2}$. So the left side of (9.3) is at most $CR^{2\varepsilon}w^{-2}\varrho^{2m-2}+C_nR^{-n}\le CR^{2\varepsilon}(1-t)^{-1}\varrho^{2m-2+\alpha}$, and $2m-2+\alpha=2m-2\kappa$. $\square$

*Proof of Theorem 22(a), first claim.* For $\varrho\ge2$ use (9.3) with $R=\varrho$, $t=\frac12$: $|B|\,p_U(\ell,0)\mathbb E[|\det D^2G^\ell(0)|;G^\ell\notin\mathsf G_\varrho]=\mathbb E\int_B\mathfrak m_\varrho dx\le C\varrho^{m-\kappa+\varepsilon}$. $\square$ By Hölder's inequality also, for every $q\ge1$ and $\varepsilon>0$, locally uniformly in $\ell$,
$$p_U(\ell,0)\,\mathbb E\big[|\det D^2G^\ell(0)|^q;\,G^\ell\notin\mathsf G_\varrho\big]\le C_{q,\varepsilon}\varrho^{-\kappa+\varepsilon}\qquad(\varrho\ge1).\tag{9.5}$$

### 9.3 Local functionals and distant points
$I(h)$, $h\in\mathcal H$, is the isonormal process of $F$: $\mathbb EI(h)F(y)=h(y)$. Fix $\ell$. An *$L$-functional*, $L\ge1$, is an expression $X=\delta(U_F-(\ell,0))\,\chi(F-\ell)$, where $\chi$ is a Borel function on $C^3(\bar B_L)$ with $|\chi(g)|\le C(1+|D^2g(0)|)^C$. This means: $\mathbb EX:=p_U(\ell,0)\mathbb E\chi(G^\ell)$, and for $0<s<1$ $P_sX$ is the variable $\langle\chi(A-\ell)\rangle_0$ of Section 1; so $\mathbb EP_sX=\mathbb EX$. For $1\le p\le2$ let $\mathsf n_p(X)=(p_U(\ell,0)\,\mathbb E|\chi(G^\ell)|^p)^{1/p}$; by (1.1) $\|P_sX\|_{L^p}\le C_s\mathsf n_p(X)$.
For $h\in\mathcal H$ let $X[h]=s^{-1}\mathbb E[P_sX\,I(h)]$. As in the proof of Lemma 1.6(b) this is $p_U(\ell,0)\,\mathbb E[\chi(F-\ell)I(h)|U=(\ell,0)]$; so it does not depend on $s$. By the Cameron–Martin theorem
$$\mathbb EX(F+\zeta h)=\mathbb E\big[P_sX\,\exp(\tfrac\zeta sI(h)-\tfrac{\zeta^2}{2s^2}\|h\|^2)\big]\tag{9.6}$$
for the same expression with $F+\zeta h$ in place of $F$; so $X[h]$ is its derivative at $\zeta=0$, and $X[h]$ depends only on the restriction of $h$ to $B_L$. For $p>1$, by Hölder's inequality with $s=2^{-1/2}$,
$$|X[h]|\le C_p\,\mathsf n_p(X)\,\|h\| .\tag{9.7}$$
Let $X^\sharp=X[\psi_L]$, the response to a constant. By (9.2) $|X^\sharp|\le C_pL^{\alpha/2}\mathsf n_p(X)$.
Let $A,B$ be jointly Gaussian fields with the law of $F$ and $\mathbb EA(y)B(y')=tK(y-y')$, $0\le t\le1$. For an $L_1$-functional $X$ and an $L_2$-functional $X'$ and $u\in\mathbb R^m$ let $(X,X')_{t,u}$ be the density of $(U_A(0),U_B(u))$ at $((\ell,0),(\ell,0))$ times $\mathbb E[\chi(A-\ell)\chi'(B(u+\cdot)-\ell)\,|\,U_A(0)=U_B(u)=(\ell,0)]$.

**Lemma 9.2.** Let $1<p\le2$. There are $C_2,C$ (which depend on $p$) such that for $n=|u|\ge C_2(L_1+L_2)$, $L_1,L_2\ge1$, $t\in[0,1]$ and $r=(L_1L_2)^{\alpha/2}n^{-\alpha}$
$$\big|(X,X')_{t,u}-\mathbb EX\,\mathbb EX'\big|\le C\,r\,\mathsf n_p(X)\mathsf n_p(X'),\qquad\big|(X,X')_{t,u}-\mathbb EX\,\mathbb EX'-tK(u)X^\sharp X'^\sharp\big|\le C\Big(r\,\frac{L_1+L_2}n+r^2\Big)\mathsf n_p(X)\mathsf n_p(X').$$
Moreover $|X[K(u-\cdot)]-K(u)X^\sharp|\le CL_1^{\alpha/2}n^{-\alpha}\frac{L_1}n\,\mathsf n_p(X)$ for $n\ge C_2L_1$.

*Proof.* Let $\mathcal G_1$, $\mathcal G_2$ be the Gaussian spaces spanned by $A(y)$, $|y|\le L_1$, and $B(u+y)$, $|y|\le L_2$; they are isometric to the closed spans $\mathcal H_{L_i}\subset\mathcal H$ of the functions $K(y-\cdot)$, $|y|\le L_i$. For $|y|\le L_1$, $|y'|\le L_2$ $\mathbb EA(y)B(u+y')=t\,\mathsf K(y,y')$ with $\mathsf K(y,y')=K(u+y'-y)\psi_{L_1}(y)\psi_{L_2}(y')$. By the reproducing property the covariance form on $\mathcal H_{L_1}\times\mathcal H_{L_2}$ is $(h,h')\mapsto t\langle\mathsf K,h\otimes h'\rangle$. By (9.1) and (9.2)
$$\|\mathsf K\|\le Cr,\qquad\|\mathsf K-K(u)\psi_{L_1}\otimes\psi_{L_2}\|\le Cr\,\frac{L_1+L_2}n .\tag{9.8}$$
So the covariance operator $\mathcal T:\mathcal G_2\to\mathcal G_1$ has a norm of at most $Cr\le CC_2^{-\alpha}$, which is small. Let $s=2^{-1/2}$. As $\|2\mathcal T\|\le1$, there are jointly Gaussian fields $\tilde A,\tilde B$ (on the two balls) with the laws of $A,B$ and with the covariance operator $2\mathcal T$, and with independent copies $A^\circ,B^\circ$ $(A,B)$ has the law of $(s\tilde A+s'A^\circ,s\tilde B+s'B^\circ)$. The two fields are independent given $(\tilde A,\tilde B)$; so
$$(X,X')_{t,u}=\mathbb E[P_sX(\tilde A)P_sX'(\tilde B)]=\sum_{q\ge0}\big\langle(P_sX)_q,(2\mathcal T)^{\otimes q}(P_sX')_q\big\rangle,$$
where the index $q$ denotes the chaos. By hypercontractivity and duality $\|\Upsilon_q\|_{L^2}\le(p-1)^{-q/2}\|\Upsilon\|_{L^p}$ for the $q$-th chaos component of $\Upsilon$. So the $q$-th term is at most $(2\|\mathcal T\|/(p-1))^q\,C\mathsf n_p(X)\mathsf n_p(X')$. If $C_2$ is large, then $2\|\mathcal T\|/(p-1)\le\frac12$, and the terms with $q\ge q_0$ are together at most $C(C_pr)^{q_0}\mathsf n_p(X)\mathsf n_p(X')$. The term $q=0$ is $\mathbb EX\,\mathbb EX'$. The term $q=1$ is $2t\langle\mathsf K,h\otimes h'\rangle$, where $h\in\mathcal H_{L_1}$, $h'\in\mathcal H_{L_2}$ represent $(P_sX)_1$, $(P_sX')_1$; $\langle h,\psi_{L_1}\rangle=\mathbb E[P_sX\,I(\psi_{L_1})]=sX^\sharp$, and $\|h\|\le C_p\mathsf n_p(X)$. Use (9.8). For the last claim $X[K(u-\cdot)]-K(u)X^\sharp=X[(K(u-\cdot)-K(u))\psi_{L_1}]$; use (9.7), (9.1) and (9.2). $\square$

### 9.4 Decomposition by the length of the arms
For $i\ge0$ let $X_i$ be the $2^i$-functional with
$$\chi_0(g)=|\det D^2g(0)|\,\mathsf j_1(g)\mathbf 1\{g\in\mathsf G_1\},\qquad\chi_i(g)=|\det D^2g(0)|\big(\mathsf j_{2^i}(g)\mathbf 1\{g\in\mathsf G_{2^i}\}-\mathsf j_{2^{i-1}}(g)\mathbf 1\{g\in\mathsf G_{2^{i-1}}\}\big)\ (i\ge1).$$
By (8.1) and Lemma 8.1, for functions that are regular for all radii $2^i$,
$$|\chi_i(g)|\le|\det D^2g(0)|\,\mathbf 1\{g\notin\mathsf G_{2^{i-1}}\}\ (i\ge1),\qquad\sum_{i\le i_0}\chi_i(g)=|\det D^2g(0)|\,\mathsf j_{2^{i_0}}(g)\,\mathbf 1\{g\in\mathsf G_{2^{i_0}}\}.\tag{9.9}$$
Write $X_i=X_i^{(\ell)}$ and $M_i(\ell)=\mathbb EX_i^{(\ell)}$. Let $\varepsilon>0$ be small. By (9.5) there is $p>1$ such that, locally uniformly in $\ell$,
$$\mathsf n_p(X_i)\le C2^{-i(\kappa-\varepsilon)},\qquad|M_i|\le C2^{-i(\kappa-\varepsilon)},\qquad|X_i^\sharp|\le C2^{-i(\kappa-\frac\alpha2-\varepsilon)}=C2^{-i(1-\alpha-\varepsilon)}.\tag{9.10}$$
By (9.9), Lemma 8.1 and (9.5) $c(\ell)=\sum_iM_i(\ell)$, locally uniformly. As $\mathbb EX_i^{(\ell)}(F+\zeta\psi_{2^i})=M_i(\ell-\zeta)$, (9.6) shows that $M_i$ is a smooth function with $M_i'(\ell)=-X_i^\sharp$. So $c$ is continuous, and by Proposition 16 $\nu_\star\in C^1(\mathbb R)$, $\nu_\star'=-c$ everywhere. **This completes the proof of (a).** If $\alpha<1$, choose $\varepsilon<1-\alpha$; then $\sum_iM_i'$ converges locally uniformly, so $c\in C^1(\mathbb R)$, $\nu_\star\in C^2(\mathbb R)$, and
$$\sum_iX_i^\sharp=-c'(\ell)=\nu_\star''(\ell).\tag{9.11}$$

### 9.5 Proof of (b) and (e)
Fix $\ell$ and a small $\varepsilon>0$, and $p$ as in (9.10). Let $b=\nu_\star''(\ell)$ if $\alpha<1$ and $b=0$ if $\alpha\ge1$. In Lemma 1.3(b) let $Y=c\int_\Lambda F+\frac b2\int_\Lambda(F^2-K(0))$, $c=c(\ell)$, $\Lambda=\Lambda_R$. As $P_{\sqrt t}Y=\sqrt t\,c\int_\Lambda F+\frac{tb}2\int_\Lambda(F^2-K(0))$, we have $t^{-1/2}D(P_{\sqrt t}Y)=\mathcal I[(c+\sqrt t\,bF)\mathbf 1_{\operatorname{int}\Lambda}]$, so
$$\mathbb E|N_R-\mathbb EN_R-Y|^2=\int_0^1\Delta_tdt,\qquad\Delta_t=\mathbb E\big\|\mathcal I[\theta_s-(c+sbF)\mathbf 1_{\operatorname{int}\Lambda}]\big\|^2,\quad s=\sqrt t .\tag{9.12}$$
We have to show $\int_0^1\Delta_tdt\le CR^{2m-2\alpha-\delta}$, respectively $CR^{2m-2+C\varepsilon}$. In the sequel $\log$ stands for a power of $\log(R+1)$, and $\mathbb E\langle\mathcal I[\phi],\mathcal I[\phi']\rangle=\iint K(x-y)\mathbb E\phi(x)\phi'(y)dvdv$.

*Times close to $1$.* By Lemma 1.4(b) $\int_{1-R^{-4}}^1\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2dt\le CR^{2m-\alpha}\int_{1-R^{-4}}^1\mathsf g\,dt\le CR^{2m-\alpha-2}\log$, and $\mathbb E\|\mathcal I[(c+sbF)\mathbf 1]\|^2\le C(V_R+\iint_{\Lambda^2}K^2)\le CR^{2m-\alpha}$ is multiplied by $R^{-4}$. Both are $O(R^{2m-2})$.

**From now on $0<t\le1-R^{-4}$.** Let $d_x=\operatorname{dist}(x,\partial\Lambda)$, $\Lambda^{(i)}=\{x\in\Lambda:d_x>2^i\}$, and let $\Lambda^\partial$ be the union of the strata of dimension $<m$ and $\{x\in\operatorname{int}\Lambda:d_x\le1\}$. For $d_x>1$ let $i(x)$ be the largest $i\ge0$ with $2^i<d_x$. Under $\mathcal A_x(A)$ the jump $\sigma_x(A)$ is $\mathsf j_{2^{i(x)}}(A(x+\cdot)-\ell)$ if $A(x+\cdot)-\ell\in\mathsf G_{2^{i(x)}}$ (Lemma 8.1). So by (9.9), with $\theta_{s,i}(x)=\langle\chi_i(A(x+\cdot)-\ell)\rangle_x$,
$$\theta_s(x)=\sum_{i\le i(x)}\theta_{s,i}(x)+\theta_s^>(x),\qquad|\theta_s^>(x)|\le\mathfrak m_{2^{i(x)}}(x),\qquad|\theta_{s,i}(x)|\le\mathfrak m_{2^{i-1}}(x)\ (i\ge1).$$
Let $Z_i(x)=\theta_{s,i}(x)-M_i-sX_i^\sharp F(x)$ (without the last term if $\alpha\ge1$), and $e_0(x)=c-\sum_{i\le i(x)}M_i$, $e_1(x)=b-\sum_{i\le i(x)}X_i^\sharp$ ($e_1=0$ if $\alpha\ge1$). Then
$$\theta_s-c-sbF=\sum_iZ_i\mathbf 1_{\Lambda^{(i)}}+\theta_s^>-e_0-se_1F\qquad\text{on }\{d_x>1\}.\tag{9.13}$$
There are at most $C\log(R+1)$ scales. So by the Cauchy–Schwarz inequality it is enough to estimate the following five expressions.

**(i) The boundary.** By Lemma 1.4(a), (9.1) and $v(\Lambda^\partial\cap B(x,n))\le Cn^{m-1}$ ($n\ge1$)
$$\mathbb E\|\mathcal I[(\theta_s-c-sbF)\mathbf 1_{\Lambda^\partial}]\|^2\le C\iint_{\Lambda^\partial\times\Lambda^\partial}|K(x-y)|(I_t(x,y)+1)dvdv\le C\mathsf g(t)R^{m-1}\Big(1+\int_1^{CR}n^{m-2-\alpha}dn\Big)\le C\mathsf g(t)R^{2m-2} .$$

**(ii) Long arms near the boundary: $\theta_s^>$.** For $\varrho=2^j$, $j\ge0$, let $L_\varrho=\{x\in\Lambda:\varrho<d_x\le2\varrho\}$; there $|\theta_s^>|\le\mathfrak m_\varrho$. Divide the pairs $(x,y)\in L_\varrho^2$ into the sets $|x-y|\le1$ ($n=1$) and $\frac n2<|x-y|\le n$, $n=2,4,\dots$; on them $|K(x-y)|\le Cn^{-\alpha}$. If $n\le\varrho$, cover $L_\varrho$ by $CR^{m-1}\varrho n^{-m}$ balls of radius $n$ and use $\mathfrak m_\varrho\le\mathfrak m_n$ and (9.3) with the radius $n$. If $n>\varrho$, cover $L_\varrho$ by $C(R/\varrho)^{m-1}$ balls of radius $\varrho$; each of them has a distance $\le n$ from at most $C(n/\varrho)^{m-1}$ others; use (9.3) with the radius $\varrho$. As $2\kappa=2-\alpha$, the contributions to $\iint|K|\mathbb E\mathfrak m_\varrho(x)\mathfrak m_\varrho(y)$ are at most $CR^\varepsilon(1-t)^{-1}$ times
$$n^{-\alpha}\,R^{m-1}\varrho\,n^{-m}\,n^{2m-2\kappa}=R^{m-1}\varrho\,n^{m-2}\ \ (n\le\varrho),\qquad n^{-\alpha}\,\frac{R^{m-1}n^{m-1}}{\varrho^{2m-2}}\,\varrho^{2m-2\kappa}=R^{m-1}n^{m-1-\alpha}\varrho^\alpha\ \ (n>\varrho).\tag{9.14}$$
Both are at most $CR^{2m-2}$ for $\varrho,n\le CR$. So $\mathbb E\|\mathcal I[\theta_s^>\mathbf 1_{\{d_x>1\}}]\|^2\le C(1-t)^{-1}R^{2m-2+\varepsilon}\log$.

**(iii) The deterministic remainders.** By (9.10) $|e_0|\le C\varrho^{-(\kappa-\varepsilon)}$ on $L_\varrho$. So $\int_B|e_0|\le Cn^{m-\kappa+\varepsilon}$ for balls $B$ of radius $n\le\varrho$, and the computation in (ii) gives $\|\mathcal I[e_0\mathbf 1_{\{d_x>1\}}]\|^2\le CR^{2m-2+2\varepsilon}\log$. Let $\alpha<1$. By (9.10) and (9.11) $|e_1|\le C\varrho^{-(1-\alpha-\varepsilon)}$ on $L_\varrho$. As $2\alpha<m$,
$$\mathbb E\|\mathcal I[e_1F\mathbf 1_{\{d_x>1\}}]\|^2\le\iint K(x-y)^2\,\tfrac12(e_1(x)^2+e_1(y)^2)\,dxdy\le CR^{m-2\alpha}\sum_{\varrho=2^j\le CR}R^{m-1}\varrho^{1-2(1-\alpha-\varepsilon)}\le C(R^{2m-2\alpha-1}+R^{2m-2+2\varepsilon})\log .$$

**(iv) $Z_i$: distant points.** Let $\lambda=2^i\le CR$ and $x,y\in\Lambda^{(i)}$, $u=y-x$, $n=|u|>C_3\lambda$ with $C_3=2C_2$. We have $\mathbb E\theta_{s,i}(x)\theta_{s,i}(y)=(X_i,X_i)_{t,u}$, and by the definition of $X[\cdot]$ $\mathbb E\theta_{s,i}(x)F(y)=sX_i[K(u-\cdot)]$, because $F(u)=I(K(u-\cdot))$. Let first $\alpha<1$. By Lemma 9.2, with $r=\lambda^\alpha n^{-\alpha}$ and $s^2=t$,
$$\mathbb EZ_i(x)Z_i(y)=\big(tKX_i^{\sharp2}+O((r\tfrac\lambda n+r^2)\mathsf n_p(X_i)^2)\big)-2s\cdot sKX_i^{\sharp2}+O\big(|X_i^\sharp|\lambda^{\alpha/2}n^{-\alpha}\tfrac\lambda n\mathsf n_p(X_i)\big)+s^2KX_i^{\sharp2}=O\big((r\tfrac\lambda n+r^2)\mathsf n_p(X_i)^2\big).$$
By (9.10) $\mathsf n_p(X_i)^2\le C\lambda^{-2+\alpha+2\varepsilon}$. So these pairs contribute to $\iint|K||\mathbb EZ_iZ_i|$ at most
$$CR^m\sum_{n=2^k,\ C_3\lambda\le n\le CR}\big(\lambda^{2\alpha-1+2\varepsilon}n^{m-2\alpha-1}+\lambda^{3\alpha-2+2\varepsilon}n^{m-3\alpha}\big)\le C\big(R^{2m-2\alpha-1}+R^{2m-3\alpha}+R^{2m-2+2\varepsilon}\big)\log ;\tag{9.15}$$
the terms are monomials in $\lambda$ and $n$, so they are largest at $(\lambda,n)=(1,CR)$, $(R,R)$ or $(1,1)$. If $\alpha\ge1$, then $\mathbb EZ_i(x)Z_i(y)=(X_i,X_i)_{t,u}-M_i^2=O(r\,\mathsf n_p(X_i)^2)$, and the pairs contribute at most $CR^m\sum_n\lambda^{2\alpha-2+2\varepsilon}n^{m-2\alpha}\le CR^{2m-2+2\varepsilon}\log$.

**(v) $Z_i$: close points,** $|x-y|\le C_3\lambda$. We expand $\mathbb EZ_i(x)Z_i(y)$ and estimate each part of $\iint K(x-y)\mathbb EZ_iZ_i$ over $x,y\in\Lambda^{(i)}$, $|x-y|\le C_3\lambda$.
- *$\theta_{s,i}(x)\theta_{s,i}(y)$.* For $i\ge1$ use $|\theta_{s,i}|\le\mathfrak m_{\lambda/2}$ and (9.3) as in (ii), now with $CR^mn^{-m}$ balls of radius $n\le\frac\lambda2$ (for $\frac\lambda2<n\le2C_3\lambda$ of radius $\frac\lambda2$): at most $CR^\varepsilon(1-t)^{-1}\sum_nn^{-\alpha}R^mn^{-m}n^{2m-2\kappa}=CR^{m+\varepsilon}(1-t)^{-1}\sum_{n\le2C_3\lambda}n^{m-2}\le C(1-t)^{-1}R^{2m-2+\varepsilon}\log$. For $i=0$ the bound is $CR^m\mathsf g(t)$ by Lemma 1.4(a).
- *$M_i^2$.* The part $-M_i\mathbb E\theta_{s,i}(x)-M_i\mathbb E\theta_{s,i}(y)+M_i^2=-M_i^2$ gives at most $CR^m\lambda^{m-\alpha}\lambda^{-2(\kappa-\varepsilon)}=CR^m\lambda^{m-2+2\varepsilon}$.
- *$s^2X_i^{\sharp2}K(x-y)$* ($\alpha<1$). At most $C\lambda^{-2(1-\alpha-\varepsilon)}R^m\lambda^{m-2\alpha}=CR^m\lambda^{m-2+2\varepsilon}$.
- *$-sX_i^\sharp(\mathbb E\theta_{s,i}(x)F(y)+\mathbb EF(x)\theta_{s,i}(y))$* ($\alpha<1$). For fixed $x$ let $h_x(z)=\int_{y\in\Lambda^{(i)},|y-x|\le C_3\lambda}K(x-y)K(y-z)dy$. Then $\int K(x-y)\mathbb E\theta_{s,i}(x)F(y)dy=\mathbb E\theta_{s,i}(x)I(h_x)=sX_i[h_x(x+\cdot)]$, and
$$\|h_x\|^2=\iint K(x-y)K(x-y')K(y-y')dydy'\le C\iint_{|y|,|y'|\le C_3\lambda}(|y||y'||y-y'|)^{-\alpha}dydy'\le C\lambda^{2m-3\alpha},$$
since $2\alpha<m$. By (9.7) and (9.10) this part is at most $CR^m|X_i^\sharp|\mathsf n_p(X_i)\lambda^{m-3\alpha/2}\le CR^m\lambda^{-(1-\alpha)-(1-\frac\alpha2)+m-\frac{3\alpha}2+2\varepsilon}=CR^m\lambda^{m-2+2\varepsilon}$.

All these are at most $C(1-t)^{-1}R^{2m-2+2\varepsilon}\log$.

*Conclusion.* As $\mathsf g(t)\le C(1-t)^{-1}$, for $0<t\le1-R^{-4}$
$$\Delta_t\le C(1-t)^{-1}\big(R^{2m-2\alpha-1}+R^{2m-3\alpha}+R^{2m-2+2\varepsilon}\big)\log\ \ (\alpha<1),\qquad\Delta_t\le C(1-t)^{-1}R^{2m-2+2\varepsilon}\log\ \ (\alpha\ge1),$$
and $\int_0^{1-R^{-4}}(1-t)^{-1}dt=4\log R$. As $\varepsilon$ is arbitrary, (9.12) gives (b) and the first claim of (e); recall $\nu_\star'=-c$. In the plane, at a level with $\nu_\star'(\ell)=0$, this is the upper bound in (e). The lower bound is Theorem B(a) of the sheet N225: $\operatorname{Var}N_R\ge c'R^m$ for every field with $C^3$ paths whose spectral measure is not singular. $\square$

*Remark.* The error terms $R^{2m-2+\varepsilon}$ come from the bound $C\varrho^{m-1}$ for the number of the clusters that reach the boundary of a box of side $\varrho$. For $m=2$ they are of the order of the volume, up to $R^\varepsilon$, and nothing is lost in the range $\alpha<2$. For $m\ge3$ a better bound for the saddles at the level $\ell$ that join two long arms would extend (b) to $\alpha<\frac m2$.

### 9.6 Proof of (c) and (d)
*(c)* By (b) $\operatorname{Var}N_R=\frac12b^2\iint_{\Lambda^2}K^2+o(R^{2m-2\alpha})$, and $\iint_{\Lambda^2}K^2\sim C_K^2R^{2m-2\alpha}\iint_{W^2}|x-y|^{-2\alpha}$ since $2\alpha<m$. $R^{\alpha-m}\int_{\Lambda_R}(F^2-K(0))dx$ converges in law to the double Wiener–Itô integral of $c_0\,\kappa_1(\xi+\eta)|\xi|^{(\alpha-m)/2}|\eta|^{(\alpha-m)/2}$, $\kappa_1(\zeta)=\int_We^{ix\cdot\zeta}dx$ (Dobrushin–Major, Taqqu [DM79, Ta79]; substitute $\xi\to\xi/R$ in the spectral representation, the kernels converge in $L^2$). A non-zero element of the second chaos is not Gaussian. $c_{\mathrm{LS}}(0)=0$ by Proposition 16.

*(d)* Let $\rho_0$ belong to $(\mathrm{SC})_\alpha$, let $\rho_1(\xi)=|\xi|^{\alpha-m}\chi_*(|\xi|)$ with $\chi_*\in C_c^\infty(\mathbb R)$, $0\le\chi_*\le1$, $\chi_*=1$ near $0$, let $F_1$ be a field with the spectral density $\rho_1$ and the covariance $K_1\in C^\infty$, $\rho_1^\epsilon(\xi)=\epsilon^{-m}\rho_1(\xi/\epsilon)$, $0<\epsilon\le1$, the spectral density of $F_1(\epsilon\,\cdot)$, and $\rho_\tau=\rho_0+\tau\rho_1^\epsilon$, $0\le\tau\le M$. $\rho_\tau$ belongs to $(\mathrm{SC})_\alpha$ (with constants that depend on $\epsilon$; only the bounds named below are used uniformly). Let $\nu(\epsilon,\tau)$ be the density of nodal components for $\rho_\tau$ and $\nu_0(\ell)$ the density of the components of the level set $\ell$ for $\rho_0$. As $\epsilon\to0$, $F_1(\epsilon\,\cdot)$ tends on every cube to a random constant $\zeta\sim\mathcal N(0,K_1(0))$; by Lemma 7.1(a) (its bound is uniform in $\epsilon$ and in the level) and the proof of Lemma 7.1(b) $\nu(\epsilon,\tau)\to\mathbb E\nu_0(\sqrt\tau\zeta)$ for every fixed $\tau>0$. $\nu_0(0)>0$, because $\mathcal H$ contains the smooth functions with compact support, so with positive probability the field for $\rho_0$ is positive at $0$ and negative on the unit sphere. $\nu_0$ is continuous, and $\nu_0(\ell)\to0$ as $|\ell|\to\infty$ (Proposition 16). So we can fix $M>\tau_0>0$ with $\mathbb E\nu_0(\sqrt M\zeta)\le\frac12\nu_0(0)$ and $\mathbb E\nu_0(\sqrt{\tau_0}\zeta)\ge\frac78\nu_0(0)$, and then $|\nu(\epsilon,M)-\nu(\epsilon,\tau_0)|\ge\frac14\nu_0(0)$ for small $\epsilon$. Apply (0.4) to the segment between the densities $\rho_{\tau_0}$ and $\rho_M$: $\nu(\epsilon,M)-\nu(\epsilon,\tau_0)=\frac12\int_{\tau_0}^M\int\varphi_\tau\rho_1^\epsilon d\xi d\tau$. So there are $\tau\in(\tau_0,M)$ with $|\int\varphi_\tau\rho_1^\epsilon d\xi|\ge c'$, $c'$ independent of $\epsilon$.
*Claim: $\int\varphi_\tau\rho_1^\epsilon d\xi=K_1(0)\,b_\tau+O(\epsilon^\gamma)$ uniformly in $\tau\in[\tau_0,M]$, with $\gamma=1-\alpha-\varepsilon>0$ and $b_\tau=\nu_{\mathrm{LS}}''(0)$ for the field with the density $\rho_\tau$.* The constants in (9.2), (9.3), (9.5), (9.7) and (9.10) are uniform in $\epsilon,\tau$ (at $\ell=0$, $\star=\mathrm{LS}$): they depend on upper bounds for the variances of the derivatives of order $\le3$ of the field, on lower bounds for covariances, which are inherited from the independent summand with the density $\rho_0$, and on $\|h\|_{\rho_\tau}\le\|h\|_{\rho_0}$. This holds also for the second moments in Theorem 21. By (0.1), with the bounded even function $\rho_1^\epsilon/\rho_\tau$ in place of $b$ there, and (9.9), $\int\varphi_\tau\rho_1^\epsilon d\xi=\sum_iX_i[h]$ with $h(y)=\int e^{iy\cdot\xi}\rho_1^\epsilon d\xi=K_1(\epsilon y)$, $\|h\|^2=\int(\rho_1^\epsilon)^2/\rho_\tau\,d\xi\le K_1(0)/\tau_0$. For $2^i>1/\epsilon$: $|X_i[h]|\le C2^{-i(\kappa-\varepsilon)}$ and $|X_i^\sharp|\le C2^{-i\gamma}$; the sums over these $i$ are $O(\epsilon^\gamma)$. For $2^i\le1/\epsilon$: $X_i[h]-K_1(0)X_i^\sharp=X_i[(h-K_1(0))\psi_{2^i}]$, and by (9.2) $\|(K_1(\epsilon\,\cdot)-K_1(0))\psi_{2^i}\|\le C\epsilon2^i2^{i\alpha/2}$; so by (9.7) and (9.10) the sum over these $i$ is at most $C\sum\epsilon2^{i(1-\gamma)}\le C\epsilon^\gamma$. This proves the claim. So for small $\epsilon$ there are $\tau$ with $b_\tau\ne0$. $\square$

*Remark.* For the clusters of the Gaussian free field on $\mathbb Z^d$, $d\ge3$ ($\alpha=d-2$), expansions of this kind and non-Gaussian limits at special levels for $d=3$ are due to McAuley and Muirhead [MM25], who use the decay of arm probabilities at non-critical levels. Here no such information is available or needed, and the critical levels are included.

---

## 10. Numerical tests (evidence only; no proof uses them)

All tests are for $m=2$, squares of side $R$, nodal level. Counted are the nodal domains that do not touch the boundary of the square; this is the number of the nodal components inside. Numbers in brackets are standard errors of the last digits.

**Theorem 20(c)**, $\lambda=4$: `code_A4/two_waves.py`, `code_A4/two_waves_regression.py` with outputs (grid of mesh $0.15$). Let $D(s)=s(1-s)\nu'(s)$, measured by a finite difference in $s$.
- *Two values of $s$.* At $s=0.2$ $D\approx0.038$, and $\operatorname{Var}N_R/R^2=0.26,\,0.44,\,0.74$ for $R=60,120,240$ (statistical errors $7$ to $12$ per cent). At $s=0.6$, where $D\approx0$, $\operatorname{Var}N_R/R^2=0.083,\,0.096,\,0.108$.
- *Regression.* By Theorems 15 and 20(c) $N_R-\mathbb EN_R=-D\int_{\Lambda_R}(G_1^2-1)+D\int_{\Lambda_R}(G_\lambda^2-1)+o(R^{3/2})$. The slopes of the regression of $N_R$ on the two integrals, compared with $D$:

| $s$ | $R$ | samples | $D$ | slope on $\int(G_1^2-1)$ | slope on $\int(G_\lambda^2-1)$ | residual variance$/R^2$ |
|---|---|---|---|---|---|---|
| $0.2$ | $60$ | $300$ | $0.0375(5)$ | $-0.0395(12)$ | $0.0378(25)$ | $0.053$ |
| $0.2$ | $120$ | $250$ | $0.0391(3)$ | $-0.0379(10)$ | $0.0359(19)$ | $0.048$ |
| $0.2$ | $240$ | $150$ | $0.0390(2)$ | $-0.0404(11)$ | $0.0395(21)$ | $0.059$ |
| $0.6$ | $120$ | $200$ | $0.0016(4)$ | $0.0002(15)$ | $-0.0016(28)$ | $0.104$ |

The slopes are $\mp D$ within the errors, and the residual variance is of the order $R^2$. (The generator of the waves was checked separately: the sample variance of $\int(G^2-1)$ divided by $2\iint K^2$ is $0.99(3)$, $1.02(3)$, $0.97(4)$ in three cases.)

**Theorem 22(b)**, $\alpha=\frac12$. The prediction is $N_R-\mathbb EN_R\approx\frac12\nu''(0)\int_{\Lambda_R}(F^2-1)$; $\nu''(0)$ is measured independently by shifting the level by $\pm z$.
- *Full field, first test: not conclusive at these sizes.* `code_A4/strong_correlation.py`, spectral density $|\xi|^{-3/2}e^{-|\xi|^2}$, mean spacing of the components about $13$. For $R=120,192,384$ ($400,300,200$ samples) the slope of the regression of $N_R$ on $\int(F^2-1)$ is $0.0005(3)$, $0.0001(3)$, $0.0002(2)$, much smaller than $\frac12\nu''(0)=0.0022(4)$, $0.0012(3)$, $0.0016(2)$. The slope is half of a mean value of $\varphi$ over all frequencies, and since $\int\varphi\,d\mu=0$ at the nodal level, $\varphi$ is negative at high frequencies. The weight of the frequencies below $\xi_0$ tends to $1$ only like $1-O(1/(\xi_0R))$.
- *Direct measurement of $\varphi$.* `code_A4/response.py`: by (0.4) an independent plane wave of wave length $w$ and variance $z^2$ changes the density of the components by $\frac12\varphi z^2+O(z^4)$, $|\xi|=2\pi/w$, and a shift of the level by $z$ changes it by $\frac12\nu''(0)z^2+O(z^4)$. With the same samples of $F$ for both ($R=192$, 300 and 600 samples):

| $w$ | $12$ | $24$ | $48$ | $96$ | $192$ | $384$ |
|---|---|---|---|---|---|---|
| $\frac12\varphi-\frac12\nu''(0)$, $z=0.35$ | $-0.0077(2)$ | $-0.0063(2)$ | $-0.0032(1)$ | $-0.0015(1)$ | $-0.0004(1)$ | |
| $\frac12\varphi-\frac12\nu''(0)$, $z=0.25$ | | | $-0.0037(1)$ | $-0.0014(1)$ | $-0.0008(1)$ | $-0.0005(1)$ |

  with $\frac12\nu''(0)=0.0007(2)$ and $0.0018(2)$. So $\varphi(\xi)$ increases from negative values to a value near $\nu''(0)$ as $\xi\to0$, as it must by (9.11), but only for wave lengths larger than about $10$ to $15$ mean spacings. (The last differences contain an error of the order $z^2$: the term of order $4$ in $z$ is $\frac32$ times larger for the wave than for the constant.) This explains the first test.
- *Low frequencies separated.* In the same samples of the full field, $F=F_l+F_h$ with $F_l$ the part with $|\xi|\le0.06$: the slopes on $\int(F_l^2-\mathbb EF_l^2)$ are $0.0016(4)$, $0.0009(3)$, $0.0006(2)$, those on $\int(F_h^2-\mathbb EF_h^2)$ are $-0.0018(5)$, $-0.0026(5)$, $-0.0025(7)$, and those on $\int F$ are $0$ within the errors.
- *A field with a strong slow part.* `code_A4/strong_correlation_split.py`: $F=\sqrt{0.7}\,\mathsf S+\sqrt{0.3}\,\mathsf W$, $\mathsf S$ with the spectral measure uniform on the ring $0.7\le|\xi|\le1$, $\mathsf W$ with the density $|\xi|^{-3/2}$ on $|\xi|\le q$. The slope on $0.3\int(\mathsf W^2-1)$ compared with $\frac12\nu''(0)$:

| $q$ | $R$ | samples | $\frac12\nu''(0)$ | slope | slope on $\int\mathsf W$ | $\operatorname{Var}N_R/R^2$ | part of the slow square |
|---|---|---|---|---|---|---|---|
| $0.30$ | $120$ | $500$ | $0.0090(3)$ | $0.0077(4)$ | $0.0001(2)$ | $0.0080$ | $0.0034$ |
| $0.12$ | $120$ | $400$ | $0.0067(4)$ | $0.0055(3)$ | $0.0000(2)$ | $0.0129$ | $0.0056$ |
| $0.12$ | $240$ | $150$ | $0.0060(4)$ | $0.0057(4)$ | $0.0001(2)$ | $0.0211$ | $0.0114$ |
| $0.06$ | $240$ | $250$ | $0.0054(4)$ | $0.0049(3)$ | $0.0001(2)$ | $0.0407$ | $0.0194$ |

  The ratios are $0.86(5)$, $0.82(6)$, $0.95(9)$, $0.92(9)$; the second chaos is about half of the variance here, and $\operatorname{Var}N_R/R^2$ grows with $R$.

---

## 11. Bearing on Question 2 and on the sheet N225

*The question* (Sodin's lecture notes, §1.5): "Find the asymptotics of the variance of $N(R;F)$ as $R\to\infty$. It is likely that under some assumptions, similar to those of Theorem 1, the variance of the random variable $N(R;F)$ also grows as $\operatorname{vol}B(R)$."
1. *Which assumption gives the volume order?* A finite Bessel constant, for instance a bounded spectral density with compact support: Theorem C of the sheet.
2. *Assumptions like those of Theorem 1 do not suffice,* not even for isotropic fields and nodal components: Theorem 20(c), and Theorem 22(c), (d) for fields with an absolutely continuous spectral measure.
3. *All other spectral measures (under (A)):* the two leading chaoses (Theorem 15). They determine the variance at the scale $B(R)R^m$, which is the largest possible one.
4. *Items under "What remains" on the sheet:* (i) "For the waves $F_a$ in (13), the order of the variance; it is at least $R^3$, and for squares at most $R^{7/2}$": $R^{-3}\operatorname{Var}N$ converges for every bounded density $a$ on the circle, in discs and squares (Corollary 19), and for the waves in (13) the limit is positive by the lower bound there; so the order is $R^3$. (For squares the limit is positive too: the change of law in the proof of (13) can be made on a disc that contains the square, and the mean count in squares is $\nu R^2+O(R)$ as well.) (ii) "For the fields of Theorem B that neither Theorem C nor [BMM25, Theorem 3] covers, for example those with an unbounded spectral density, the order of the variance": for regularly varying covariances of index $\alpha<d$ the exact order at every level with $\nu'(\ell)\ne0$ (Corollary 18); at the remaining levels, the nodal level of the level-set count included, in the class $(\mathrm{SC})_\alpha$: the exact order for $\alpha<1$ if $\nu''(\ell)\ne0$, and for $1\le\alpha<2$ the upper bound $R^{2d-2+\varepsilon}$, which for $d=2$ is sharp up to $R^\varepsilon$ (Theorem 22). The "good threshold" for the level is no longer needed.
5. *Open:* the order of the variance if the leading terms vanish, above all the isotropic monochromatic wave at the nodal level (between $cR$ and $CR^{5/2}$ in the plane); in $d\ge3$ regularly varying covariances with $1\le\alpha<\frac d2$ at levels with $\nu'(\ell)=0$, where the order $R^{2d-2\alpha}$ is to be expected; the asymptotics for $\alpha\ge1$ at these levels in the plane; spectral densities with a singularity at a frequency $\xi_0\ne0$.

## 12. Literature and credit

*Searches* (22 December 2026, arXiv by keyword, in addition to those listed in [I, Section 14]): "Gaussian field" with "long-range", "components" and "excursion"; "strongly correlated" with "Gaussian field" and "level sets"; "nodal" with "superposition" and "random waves"; "nodal domains" with "spectral measure"; "component count" with "Gaussian"; "excursion sets" with "non-central limit"; "Rosenblatt" with "nodal". No competing result was found.

*What was known.*
- *Isotropic plane wave:* Theorem A of the sheet N225 (`targets/level-count-clt/`): the statement of Corollary 19 for $m=2$ and the isotropic wave, in all convex domains. The second proof there (`blind_reconstruction_A.md` of that folder) has the same structure as our proof of Theorem 15: the gradient of the smoothed count is a measure on the critical points at the level, its norm is estimated by the $L^2$ restriction estimate for the circle, the density is replaced by a stationary one, and only its first chaos has spectral mass on the circle. This mechanism, also in the form of [I, Theorem 1] and [II, Theorem 12], should be credited to that file. New here is that it works for every spectral measure and in every dimension, with the function $\varphi$ in place of a constant.
- *The audit of [III]* [IIIa]: the treatment of balls (E1), with the identity $\frac d{dt}\mathbb E[N(F)N(F^t)]=\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2$ and the determinant estimate in Lemma 1.4(a); the remark that no statement on unbounded components is needed (S1), which we had also found; $\nu'=-c$ (R1).
- *Beliaev, McAuley, Muirhead:* the covariance formula, the bounds for the two-point intensities in boxes, and the stabilisation of the local jump [BMM25]; lower bounds for the variance at levels with $\nu'(\ell)\ne0$ for the plane wave and for planar fields with a singular spectral density at $0$ [BMM22]; the expectation that for regularly varying covariances the order is $R^{2m-\alpha}L(R)$ "for most levels, with the possibility of a finite number of anomalous levels", and "It is unclear whether a CLT holds in this case" [BMM25, Section 1.2.1]; differentiability of the densities in the plane, and its relation to infinite four-arm saddles [BMM20].
- *McAuley, Muirhead [MM25]:* clusters of the Gaussian free field on $\mathbb Z^d$, $d\ge3$: chaos expansion, suppressed fluctuations for the sign clusters, non-Gaussian limits for $d=3$ at special levels.
- *Kurlberg, Wigman [KW18]:* the mean density as a function of the spectral measure.
- *Alexander [Al95]:* for stationary labelled graphs with finite energy at most one infinite cluster at all levels simultaneously. Counts of merging clusters against boundary points go back to Aizenman, Kesten and Newman.

*New as far as we can tell:* Theorem 15 (beyond the isotropic plane wave), Corollaries 18, 19 (the asymptotic formulas), Theorems 20, 21, 22. For the isotropic plane wave Corollary 19 is not new.

## 13. Steps that an auditor should attack

1. Lemma 1.2 and Lemma 1.5: the count is about components contained in a bounded domain; the jump at infinity is $0$ if a saddle joins two unbounded components; so no uniqueness hypothesis is needed.
2. Lemma 1.3(a) for balls: events on the sphere. Lemma 1.4(a): the claim $v_t\ge c'$, for $t\to1$ and $x-y\to0$ simultaneously.
3. Theorem 15(b): the remainder is compared with $B(R)R^m$, and $\int_{[-2R,2R]^m}\tilde\rho^2\le CB(R)$ (Lemma 1.1(c)); the order of the limits.
4. Lemma 1.6(b): the conditional mean of $M_bF$ given $A$.
5. Corollary 19: slow decay of $\kappa_R$ along the axes for cubes; estimate (6.1).
6. Theorem 20(a): the derivative with respect to the spectral measure and the constant $\frac12$; (0.5), and the consistency with the heuristics and the numerical test.
7. Theorem 21: the second moment.
8. Lemma 9.1: the inequality (9.4), pointwise in $F$, with the noise $s'F'$ absorbing the shift; the average over the shift inside the square; the use for $t$ up to $1-R^{-4}$.
9. Lemma 9.2: the case $t$ close to $1$; the realisation of $(A,B)$ by $(\tilde A,\tilde B)$; $L^p$ norms with $p$ close to $1$. This is what gives $\alpha<1$ instead of $\alpha<\frac23$.
10. Section 9.5: (9.14), (9.15) and the four parts of (v). The exponents: $2\kappa+\alpha=2$ is used everywhere.
11. Section 9.6(d): uniformity in $\epsilon$.

## 14. Proposed text for the sheet N225

(Theorem C on the sheet stays. $D_R$ is as there: the open cube of side $R$ or the open ball of radius $R$.)

```latex
\begin{quote}
\textbf{Theorem D (Q2, unbounded densities and singular spectral measures, every level).} Let $F$ be a stationary centred Gaussian field on $\R^d$, $d\ge2$, with $C^3$
paths, spectral measure $\mu$ that is not singular or whose support contains an open set or a sphere about $0$, and covariance $K$ with $\partial^\gamma K(x)\to0$ as
$|x|\to\infty$, $|\gamma|\le2$. Let $D_R$ be the open cube of side $R$ or the open ball of radius $R$, and let $N_\star(R)$ and $\nu_\star(\ell)$ be as in Theorem~C;
$\nu_\star$ is Lipschitz continuous.
\begin{itemize}
\item[(a)] Let $B(R)$ be the smallest number with $\sum_{p\in\mathcal P}\sup_{|q-p|\le1}|h(q)|^2\le B(R)\|h\|^2$ for all $h$ in the reproducing kernel space
of $F$ and all sets $\mathcal P$ of points with mutual distances $\ge1$ in a cube of side $R$ ($q$ in the cube). Then $\operatorname{Var}N_\star(R)\le CB(R)R^d$. If $B(R)\to\infty$, there
are a number $c$ ($c=-\nu_\star'(\ell)$ for almost every $\ell$, $c=0$ for the nodal set) and an even function $\varphi\in L^2(\mu)$ with
\[
\operatorname{Var}N_\star(R)=c^2\operatorname{Var}\int_{D_R}F\,dx+\frac12\iint\Bigl|\int_{D_R}e^{ix\cdot(\xi-\eta)}dx\Bigr|^2\varphi(\xi)^2\,d\mu(\xi)\,d\mu(\eta)+o(B(R)R^d),
\]
and $N_\star(R)$ is asymptotically normal if the two leading terms are together at least of the order $B(R)R^d$. The function $\varphi$ is the derivative of the mean
density with respect to the spectral measure: $\frac d{ds}\nu_\star(\mu+s\beta)=\frac12\int\varphi\,d\beta$ in the integrated sense.
\item[(b)] If $K(x)\sim|x|^{-\alpha}L(|x|)$, $0<\alpha<d$, $L>0$ slowly varying, then $N_\star(R)-\E N_\star(R)=c\int_{D_R}F\,dx+o(\cdot)$ in $L^2$, relative to the
standard deviation of the integral. So $\operatorname{Var}N_\star(R)\sim c^2\operatorname{Var}\int_{D_R}F\asymp R^{2d-\alpha}L(R)$ with a central limit theorem if $c\ne0$.
\item[(c)] If $\mu$ is the sum of a bounded density with compact support and of $a\,\sigma_M$, $a$ bounded, $\sigma_M$ the surface measure of a compact $C^1$
submanifold $M=-M$ of dimension $k<d$ that does not contain $0$, then $R^{-(2d-k)}\operatorname{Var}N_\star(R)$ converges for every $\ell$. For the isotropic monochromatic
wave in $\R^d$, normalised by $K(0)=1$, $\operatorname{Var}N_\star(R)=\frac12\ell^2c^2\iint_{D_R\times D_R}K(x-y)^2dxdy+o(R^{d+1})$; for $\ell=0$ this is $o(R^{d+1})$.
\item[(d)] \emph{Nodal components: isotropic fields with a variance of order $R^{d+1}$.} Let $G_1$, $G_\lambda$ be independent isotropic monochromatic waves in $\R^d$
with wave numbers $1$ and $\lambda\ne1$, $F_s=\sqrt{1-s}\,G_1+\sqrt s\,G_\lambda$, and let $\nu(s)$ be the mean number of nodal components of $F_s$ per unit
volume. For almost every $s\in(0,1)$
\[
\operatorname{Var}N(R;F_s)=2s^2(1-s)^2\nu'(s)^2\iint_{D_R\times D_R}\bigl(K_1(x-y)^2+K_\lambda(x-y)^2\bigr)dx\,dy+o(R^{d+1}),
\]
with a central limit theorem if $\nu'(s)\ne0$. Since $\nu(1)=\lambda^d\nu(0)$, this is the case for a set of $s$ of positive measure. So assumptions like those of
Theorem~1 in \cite{Sod16} do not imply the volume order, not even for isotropic fields. For every plane wave $F_a$
$R^{-3}\operatorname{Var}N(R;F_a)$ converges; under the hypothesis of (13) the limit is positive, and $N(R;F_a)$ is asymptotically normal.
\end{itemize}
\end{quote}

\begin{quote}
\textbf{Theorem E (Q2, strongly correlated fields, every level).} Let $d\ge2$, $0<\alpha<\min(2,d)$, and let $F$ have a spectral density $\rho$ that is smooth off
$0$ with $|\partial^\beta\rho(\xi)|\le C_\beta|\xi|^{-|\beta|}\rho(\xi)$, comparable to $|\xi|^{\alpha-d}$ near $0$ and to $|\xi|^{-2k}$ near infinity, $2k>d+6$, and such that
$|\xi|^{d-\alpha}\rho(\xi)$ has a limit at $0$. So $K(x)\sim C_K|x|^{-\alpha}$. Let $D_R$, $N_\star(R)$, $\nu_\star$ be as before. Then $\nu_\star\in C^1(\R)$.
\begin{itemize}
\item[(a)] If $\alpha<1$, then $\nu_\star\in C^2(\R)$, and for every $\ell$ and some $\delta>0$
\[
\E\Bigl|N_\star(R)-\E N_\star(R)+\nu_\star'(\ell)\int_{D_R}F\,dx-\frac12\nu_\star''(\ell)\int_{D_R}\bigl(F^2-K(0)\bigr)dx\Bigr|^2=O(R^{2d-2\alpha-\delta}).
\]
If $\nu_\star'(\ell)=0\ne\nu_\star''(\ell)$, the variance has the exact order $R^{2d-2\alpha}$, and the limit law is not Gaussian. For the nodal set
$\nu_{\mathrm{LS}}'(0)=0$; there are such fields with $\nu_{\mathrm{LS}}''(0)\ne0$, for every $d$ and every $\alpha\in(0,1)$.
\item[(b)] If $1\le\alpha<2$, then $\E|N_\star(R)-\E N_\star(R)+\nu_\star'(\ell)\int_{D_R}F\,dx|^2=O(R^{2d-2+\varepsilon})$ for every $\ell$ and $\varepsilon>0$. So for $d=2$
the variance is between $cR^2$ and $C_\varepsilon R^{2+\varepsilon}$ at every level with $\nu_\star'(\ell)=0$, in particular for the nodal components.
\end{itemize}
\end{quote}
```

*Proof in brief.* The gradient of the count, smoothed by an independent copy of the field, is an integral over the critical points at the level, each weighted by the change of the count when the field is increased there. This change depends only on the field near the point, with probability close to $1$: a component is counted only if it is contained in the domain, so a saddle that joins two unbounded components changes nothing. So the gradient is, up to a small error, given by a stationary field $\Theta$. The square of its norm is a double integral of $K$ against the covariance of $\Theta$, and $B(R)$ bounds the corresponding operator. The part of $\Theta$ of order $0$ and $1$ in the chaos expansion gives the two leading terms. The part of order $\ge2$ has correlations of the order $K^2$, and $\int K^3$ is of lower order. The function $\varphi$ is the first chaos of $\Theta$; it is identified by adding an independent small field, which changes the mean count by $\frac12\int\varphi\,d\beta$, $\beta$ the added spectral measure. For Theorem E the local jump is needed with a rate. If the level is lowered, the number of saddles in a box at which two components are joined that both reach the boundary is at most the number of local maxima on the boundary. So the square of the number of the saddles in a ball of radius $\varrho$ with two arms of length $\varrho$, at any level, has mean at most $C\varrho^{2d-2}$. A shift of the level by $\varrho^{-\alpha/2}$ changes the law of the field in the ball only by a bounded factor, up to small probabilities; the average over such shifts gives, for each fixed level, a density of at most $\varrho^{-1+\alpha/2+\varepsilon}$, and a corresponding bound for pairs of such saddles. The contributions of pairs of distant points are expanded in powers of the correlation.

*Changes in other sentences of the sheet:* under "What remains" the item on the waves $F_a$ can be dropped (the order is $R^3$), and the item on unbounded densities can be shortened to number 5 of Section 11.

## 15. References

As in [I], [II], [III], and
- [BMM22] D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, Probab. Math. Phys. 3 (2022), no. 1, 105–144; arXiv:1908.10708.
- [MM25] M. McAuley, S. Muirhead, *Limit theorems for the number of sign and level-set clusters of the Gaussian free field*, arXiv:2501.14707 (v2, 2026).
- [KW18] P. Kurlberg, I. Wigman, *Variation of the Nazarov–Sodin constant for random plane waves and arithmetic random waves*, Adv. Math. 330 (2018), 516–552.
- [Al95] K. S. Alexander, *Simultaneous uniqueness of infinite clusters in stationary random labeled graphs*, Comm. Math. Phys. 168 (1995), no. 1, 39–55; erratum 172 (1995), 221.
- [DM79] R. L. Dobrushin, P. Major, *Non-central limit theorems for non-linear functional of Gaussian fields*, Z. Wahrsch. Verw. Gebiete 50 (1979), no. 1, 27–52.
- [EF16] A. Estrade, J. Fournier, *Number of critical points of a Gaussian random field: condition for a finite variance*, Statist. Probab. Lett. 118 (2016), 94–99.
- [Ta79] M. S. Taqqu, *Convergence of integrated processes of arbitrary Hermite rank*, Z. Wahrsch. Verw. Gebiete 50 (1979), no. 1, 53–83.
- [NL6] `targets/nodal-variance-lower/constructor_A6.md` (Theorem B of the sheet N225).
- [IIIa] `audit_hostile_A3.md` (this folder), Section 6.
- `targets/level-count-clt/` (Theorem A of the sheet N225).

## Errata after the audit (22 December 2026)

The hostile audit (`audit_hostile_A4.md`) and the blind reconstruction (`blind_reconstruction_A4.md`) found no error in a statement or proof; nothing above was changed.

- **F2** (audit). Theorem 20(c), "with an explicit constant": the constant is explicit in terms of $\nu'(s)$. The derivative $\nu'(s)$ is not computed, and no particular $s$ with $\nu'(s)\ne0$ is exhibited.
- **R1** (audit, Section 6, with proof). If $\mu$ is absolutely continuous and $B(R)\to\infty$, then $Q_R=o(B(R)R^m)$. So for the nodal set and such $\mu$ Theorem 15 gives only $\operatorname{Var}N_R=o(B(R)R^m)$. This limits Section 11, item 3.
- **R2.** The function $\varphi$ does not depend on the window. So in Corollary 19 the limit is positive for cubes if and only if it is positive for balls, and the argument in brackets in Section 11, item 4(i), is not needed.
- **R3.** In Theorem 22(d) the examples can be chosen isotropic. A shorter proof is in the reconstruction, Section 10.7: $\nu_{\mathrm{LS}}''(0)$ for $F+\sqrt\tau\,G(\lambda\,\cdot)$ tends to $2v'(\tau)$ as $\lambda\to0$, $v(\tau)=\mathbb E\,\nu_{\mathrm{LS},F}(\sqrt\tau Z)$.
- **Error term in Theorem 22(b).** Both proofs give $O(R^{2m-3\alpha+\varepsilon}+R^{2m-2+\varepsilon})$ for every $\varepsilon>0$; the term $R^{2m-2\alpha-1}$ in Section 9.5 is not larger, since $\alpha<1$. This is the form on the sheet.
- **Meaning of $B(R)$.** For $\mu$ with compact support $B(R)$ has the order of $R^m\sup_\theta\mu(B(\theta,\frac1R))$ (reconstruction, (7.1) and Section 11). The summary of this file uses it; the text proves only Lemma 1.1(e).
- **Section 10.** The first test for Theorem 22(b) (slope $0.0006(2)$ at $R=384$) was repeated in the audit with ten times more samples: $0.00100(7)$, with $\frac12\nu''(0)=0.00103(6)$ for the same samples. The slow convergence comes from $\varphi(\xi)-\nu''(0)$, which is still about $25$ per cent of $\nu''(0)$ at wave lengths of thirty mean spacings.
- **Section 14.** The text on the sheet differs from the proposal: $K_1$, $K_\lambda$ are defined, F2 and R1 are included, Theorem D(c) allows an angular factor in the covariance (a direct case of the first statement of Corollary 18), and the error term is as above.

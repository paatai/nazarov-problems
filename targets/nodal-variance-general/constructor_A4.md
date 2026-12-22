Curated by Paata Ivanisvili

# The variance of the number of nodal components IV: all spectral measures, all levels (N225, Question 2)

Constructor A, fourth file. Started 22 December 2026, 05:12 PT; this version from 05:25 PT. [I] = `constructor_A_v2.md`, [II] = `constructor_A2_v2.md`, [III] = `constructor_A3.md`. The results of [I], [II], [III] do not depend on this file.

**STATUS: PROVED** (audit and blind reconstruction pending; the file uses statements of [II] and [III] that are under check now, see the ledger).
- *Theorem 15.* Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, correlations that tend to $0$, and non-degenerate jets, and let $B(R)$ be the Bessel constant of $F$ on a cube of side $R$ (the largest mass of the spectral measure $\mu$ at the scale $1/R$, times $R^m$). If $B(R)\to\infty$, then at **every** level, the nodal level included, the first two Wiener chaoses give the variance of the number of components in the cube up to $o(B(R)R^m)$; $B(R)R^m$ is always an upper bound for its order. The first chaos is $c(\ell)\int F$ with $c=-\nu'$, $\nu$ the mean density of components; the second one is given by a function $\varphi\in L^2(\mu)$, the derivative of the mean density with respect to the spectral measure. If these two terms are not of lower order than $B(R)R^m$, the central limit theorem holds.
- *Corollary 17.* If $B(R)$ is bounded, the asymptotic formula and the central limit theorem of [III] hold without the hypothesis (O) of [III], and their proof does not need [I, Theorem 3].
- *Corollary 18.* Regularly varying covariances of index $\alpha\in(0,m)$: $\operatorname{Var}N_R\sim c(\ell)^2\operatorname{Var}\int F$, with a Gaussian limit, at every level with $c(\ell)\ne0$; $\operatorname{Var}N_R=o(\operatorname{Var}\int F)$ at the other levels, for instance for the nodal set.
- *Corollary 19.* Spectral measures with a part on a surface of dimension $d_0$: $R^{-(2m-d_0)}\operatorname{Var}N_R$ converges at every level, with an explicit limit. Isotropic monochromatic waves in every dimension: $\operatorname{Var}N_R=\frac12\ell^2c(\ell)^2\iint K^2+o(R^{m+1})$.
- *Theorem 20.* **Nodal components.** For the sum of two independent isotropic monochromatic waves with different wave numbers, in every dimension $m\ge2$, the number of nodal components in a cube of side $R$ has a variance of exact order $R^{m+1}$, with an explicit constant and a central limit theorem, for a set of positive measure of the ratio of the two intensities. The same is true for many non-isotropic waves.

So the volume order that is expected in Question 2 does not follow from assumptions like those of Theorem 1 in Sodin's lecture notes, not even for isotropic fields.

**Not claimed:** the order of the variance if the two leading terms are of lower order than $B(R)R^m$ (for instance the nodal set of a field with a regularly varying covariance, and the isotropic monochromatic wave at the level $0$); balls instead of cubes; rates.

---

## 0. Claims

**Setting.** $F$ is a centred stationary Gaussian field on $\mathbb R^m$, $m\ge2$, $K(x)=\mathbb EF(0)F(x)=\int e^{ix\cdot\xi}d\mu(\xi)$, $\mu$ its spectral measure, $U=(F(0),\nabla F(0))$, $p_U$ the density of $U$. We always assume

**(A)** $F$ has $C^3$ paths; $\partial^\alpha K(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le2$; for $x\ne0$ the vector $(F(0),\nabla F(0),F(x),\nabla F(x))$ is non-degenerate, and for every unit vector $v$ the vector $(F(0),\nabla F(0),\partial_v\nabla F(0),\partial_v^3F(0))$ is non-degenerate.

The last two conditions hold if the support of $\mu$ contains a non-empty open set or a sphere about $0$ [BMM25, Lemma 13], and also if $\mu$ is not singular with respect to Lebesgue measure (a non-zero exponential polynomial does not vanish on a set of positive measure). The results of [BMM25] that we use (Lemmas 1–3, Theorem 2, Propositions 2, 3) are stated there under the condition that the support contains an open set or a sphere about $0$; by [BMM25, Remark 14] only (A) is used.

$\Lambda_R=[-\frac R2,\frac R2]^m$; $\ell\in\mathbb R$; $\star\in\{\mathrm{LS},\mathrm{ES}\}$; $N_R=N_R(\ell)$ is the number of the components of $\{F=\ell\}$ ($\star=\mathrm{LS}$), respectively $\{F\ge\ell\}$ ($\star=\mathrm{ES}$), contained in the interior of $\Lambda_R$; $V_R=\operatorname{Var}\int_{\Lambda_R}F\,dx$. $\mathcal H$ is the reproducing kernel space of $F$ and $B(R)$, $R\ge1$, the smallest number with
$$\sum_{p\in\mathcal P}\ \sup_{q\in\Lambda_R,\,|q-p|\le1}|h(q)|^2\le B(R)\|h\|^2\quad\text{for all }h\in\mathcal H\text{ and all }\mathcal P\subset\Lambda_R\text{ with mutual distances}\ge1 .$$

*The jump at infinity.* Let $g\in C^2(\mathbb R^m)$ have a non-degenerate critical point at $0$ with $g(0)=0$. For a box $\mathfrak B$ (a product of compact intervals) with $0$ in its interior let $\sigma^{\mathfrak B}(g)\in\{-1,0,1\}$ be the change of the number of the components of $\{g=0\}$, respectively $\{g\ge0\}$, contained in the interior of $\mathfrak B$, when $g$ is increased near $0$. By [BMM25, Lemma 3] there are $J_\infty(g)\in\{-1,0,1\}$ and $r<\infty$ with $\sigma^{\mathfrak B}(g)=J_\infty(g)$ for all $\mathfrak B\supset\Lambda_r$; let $r_\infty(g)$ be the infimum of these $r$. (Let $p$ be a bump function supported near $0$, $p(0)>0$, $\varepsilon>0$ small, and $n^\pm$ the number of the *bounded* components of $\{g\pm\varepsilon p=0\}$, respectively $\{g\pm\varepsilon p\ge0\}$, that meet a small ball about $0$. A component is contained in the interior of a large box if and only if it is bounded; so $J_\infty=n^+-n^-$. If a saddle joins two unbounded components, the count in a box does not change.)

$G^\ell$ denotes $F-\ell$ under the condition $U=(\ell,0)$ (Gaussian regression), and
$$c(\ell)=c_\star(\ell)=p_U(\ell,0)\,\mathbb E\big[J_\infty(G^\ell)\,|\det D^2G^\ell(0)|\big].$$

> **Theorem 15 (the two leading chaoses).** Assume (A), and let $\ell\in\mathbb R$, $\star\in\{\mathrm{LS},\mathrm{ES}\}$ be arbitrary.
> (a) There is a real even function $\varphi=\varphi_{\ell,\star}\in L^2(\mu)$, which depends only on $\mu,\ell,\star$, such that with
> $$Q_R=\iint_{\Lambda_R\times\Lambda_R}K(x-y)\int\varphi(\xi)^2e^{i(x-y)\cdot\xi}d\mu(\xi)\,dx\,dy=\iint\Big|\int_{\Lambda_R}e^{ix\cdot(\xi-\eta)}dx\Big|^2\varphi(\xi)^2\,d\mu(\xi)\,d\mu(\eta)$$
> the projections $J_q$ to the Wiener chaoses satisfy, as $R\to\infty$,
> $$\mathbb E\Big|J_1(N_R)-c(\ell)\int_{\Lambda_R}F\,dx\Big|^2=o(B(R)R^m),\qquad\operatorname{Var}J_2(N_R)=\tfrac12Q_R+o(B(R)R^m).$$
> Moreover $B(R)=o(R^m)$, $V_R\le CB(R)R^m$, $Q_R\le CB(R)R^m$. For every bounded even Borel function $b$, with $(M_bF)(x)=\int b(\xi)e^{ix\cdot\xi}dZ(\xi)$, $Z$ the spectral process of $F$,
> $$\int\varphi\,b\,d\mu=p_U(\ell,0)\,\mathbb E\big[J_\infty(F-\ell)\,|\det D^2F(0)|\,(M_bF)(0)\ \big|\ U=(\ell,0)\big];\qquad\text{in particular }\int\varphi\,d\mu=\ell\,c(\ell).\tag{0.1}$$
> (b) If $B(R)\to\infty$, then $\sum_{q\ge3}\operatorname{Var}J_q(N_R)=o(B(R)R^m)$, so
> $$\operatorname{Var}N_R=c(\ell)^2V_R+\tfrac12Q_R+o(B(R)R^m).\tag{0.2}$$
> (c) If $B(R)\to\infty$ and $\liminf_{R\to\infty}(c(\ell)^2V_R+\frac12Q_R)/(B(R)R^m)>0$, then $(N_R-\mathbb EN_R)/(\operatorname{Var}N_R)^{1/2}\Rightarrow\mathcal N(0,1)$.

$B(R)$ is non-decreasing; so either $B(R)\to\infty$, or $B(R)$ is bounded, and then Corollary 17 applies.

> **Proposition 16 (mean density).** Under (A) $\nu_\star(\ell)=\lim_{R\to\infty}R^{-m}\mathbb EN_R(\ell)$ exists for every $\ell$. $\nu_\star$ is Lipschitz continuous, and $\nu_\star'(\ell)=-c_\star(\ell)$ for almost every $\ell$. $c_{\mathrm{LS}}(0)=0$. (If $\mu\ge\varepsilon_0\mathbf 1_Od\xi$ for some $\varepsilon_0>0$ and an open set $O\ne\emptyset$, then $\nu_\star\in C^1(\mathbb R)$ and $\nu_\star'=-c_\star$ everywhere.)

> **Corollary 17 (bounded spectral densities).** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths and $\sup_RB(R)<\infty$ (for instance: $\mu$ has a bounded density with compact support, or a density $\rho$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$, or the covariance is integrable in the sense of [III, Lemma 1(a)]). Then (A) holds, and for every $\ell$ and both counts the claims (a)–(c) of [III, Theorem 13] are true: there is $\sigma_o^2\ge0$ with
> $$\operatorname{Var}N_R=c(\ell)^2V_R+\sigma_o^2R^m+o(R^m),\qquad\liminf_{R\to\infty}R^{-m}\operatorname{Var}N_R>0,\qquad\frac{N_R-\mathbb EN_R}{(\operatorname{Var}N_R)^{1/2}}\Rightarrow\mathcal N(0,1),$$
> and $R^{-m}\operatorname{Var}N_R$ converges to a positive number if $c(\ell)=0$ (in particular for the nodal set), or if the spectral density has a limit at $\xi=0$.

> **Corollary 18 (long-range correlations).** Assume (A), $R^{-m}V_R\to\infty$, and $\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|\,du\le C_0R^{-m}V_R$ for large $R$. Then for every $\ell$ and both counts
> $$\mathbb E\Big|N_R-\mathbb EN_R-c(\ell)\int_{\Lambda_R}F\,dx\Big|^2=o(V_R).$$
> So $\operatorname{Var}N_R\sim c(\ell)^2V_R$ if $c(\ell)\ne0$, and then $N_R$ is asymptotically normal. The hypotheses on $K$ hold if $K(x)=(1+o(1))|x|^{-\alpha}L(|x|)$ as $|x|\to\infty$ with $0<\alpha<m$ and a positive slowly varying function $L$; then
> $$\frac{\operatorname{Var}N_R(\ell)}{R^{2m-\alpha}L(R)}\longrightarrow c(\ell)^2\iint_{\Lambda_1\times\Lambda_1}\frac{dx\,dy}{|x-y|^\alpha}.$$
> For the nodal set $c_{\mathrm{LS}}(0)=0$, and $\operatorname{Var}N_R=o(V_R)$.

> **Corollary 19 (parts of the spectral measure on surfaces).** Let $M\subset\mathbb R^m\setminus\{0\}$ be a compact $C^1$ submanifold of dimension $d_0\in\{1,\dots,m-1\}$ (it may have several components), $M=-M$, $\sigma_M$ its surface measure, $a$ an even bounded Borel function on $M$, $a\ge0$, and let $\mu=\rho\,d\xi+a\,\sigma_M$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$ ($\rho=0$ is allowed). Assume (A). Then for every $\ell$ and both counts
> $$\lim_{R\to\infty}\frac{\operatorname{Var}N_R(\ell)}{R^{2m-d_0}}=\mathfrak q:=\frac12\int_M\varphi(\omega)^2a(\omega)^2\,q(T_\omega M)\,d\sigma_M(\omega),\qquad q(V)=\int_V\Big|\int_{\Lambda_1}e^{ix\cdot\zeta}dx\Big|^2d\zeta\tag{0.3}$$
> ($d_0$-dimensional Lebesgue measure on the subspace $V$). If $\mathfrak q>0$, then $N_R$ is asymptotically normal.
> *Isotropic monochromatic waves:* if $\mu$ is the uniform probability measure on the unit sphere, then for every $\ell$
> $$\operatorname{Var}N_R(\ell)=\tfrac12\,\ell^2c(\ell)^2\iint_{\Lambda_R\times\Lambda_R}K(x-y)^2dx\,dy+o(R^{m+1}),\qquad\iint_{\Lambda_R\times\Lambda_R}K(x-y)^2dxdy\sim c_mR^{m+1},\ c_m>0,$$
> and $N_R(\ell)$ is asymptotically normal if $\ell c(\ell)\ne0$, which is the case for a set of levels of positive measure. At the nodal level $\operatorname{Var}N_R=o(R^{m+1})$.

> **Theorem 20 (the spectral measure as a parameter; the nodal level).** (a) Let $\mu_0,\mu_1$ be finite symmetric measures such that $\mu_s=(1-s)\mu_0+s\mu_1$ satisfies (A) for $0<s<1$. Fix $\ell$, $\star$, let $\varphi_s$ be the function $\varphi$ of Theorem 15 for $\mu_s$, and $\nu(s)$ the mean density of components for $\mu_s$. Then
> $$\nu(s_2)-\nu(s_1)=\frac12\int_{s_1}^{s_2}\int\varphi_s\,d(\mu_1-\mu_0)\,ds\qquad(0<s_1<s_2<1).\tag{0.4}$$
> (b) Let $M$ be as in Corollary 19, $\mu_i=a_i\sigma_M$ with even bounded Borel functions $a_i\ge0$, $i=0,1$, and suppose that $\mu_s$ satisfies (A) for $0\le s\le1$ and $\nu(0)\ne\nu(1)$. Then the set of all $s\in(0,1)$ for which $R^{-(2m-d_0)}\operatorname{Var}N_R$ converges to a positive number and $N_R$ is asymptotically normal has positive Lebesgue measure.
> (c) (*Two isotropic waves, nodal components.*) Let $m\ge2$, $0<\lambda\ne1$, let $G_1$, $G_\lambda$ be independent isotropic monochromatic waves on $\mathbb R^m$ with the wave numbers $1$ and $\lambda$, that is with the uniform probability measures on the spheres of radius $1$ and $\lambda$ as spectral measures, with covariances $K_1$, $K_\lambda$, and
> $$F_s=\sqrt{1-s}\,G_1+\sqrt s\,G_\lambda,\qquad0\le s\le1 .$$
> Let $\star=\mathrm{LS}$, $\ell=0$. The mean density $\nu(s)$ of nodal components is continuous on $[0,1]$, locally Lipschitz on $(0,1)$, $\nu(1)=\lambda^m\nu(0)>0$, and for almost every $s\in(0,1)$
> $$\operatorname{Var}N_R(F_s)=2s^2(1-s)^2\nu'(s)^2\iint_{\Lambda_R\times\Lambda_R}\big(K_1(x-y)^2+K_\lambda(x-y)^2\big)dx\,dy+o(R^{m+1}).\tag{0.5}$$
> The double integral is of exact order $R^{m+1}$. $\nu'(s)\ne0$ for a set of $s$ of positive measure, and for almost all these $s$ $N_R(F_s)$ is asymptotically normal.

In (b), $M=\mathbb S^1\subset\mathbb R^2$ gives the plane waves $F_a$ of item (13) of the sheet N225: there the lower bound $cR^3$ for the nodal components is known, and (b) adds the asymptotic formula and the central limit theorem in squares.

### Claim ledger

| # | Claim | Where | Tag |
|---|---|---|---|
| 1 | Lemmas 1.1–1.4 (Bessel constant, jump at infinity, smoothed count, the functional $\Theta_s$) | §1 | [proved]; uses [II, Section 10(a)] and [III, Lemma 4, (3.1), (3.2)] (under check), [BMM25] |
| 2 | Proposition 16 | §2 | [proved]; the sentence in brackets uses [III, Proposition 3] (under check) and is not used elsewhere |
| 3 | Theorem 15 | §3 | [proved] |
| 4 | Corollary 17 | §4 | [proved] with [III, Section 4] (under check) and Theorem B of the sheet N225 (verified) |
| 5 | Corollaries 18, 19 | §5, §6 | [proved] |
| 6 | Theorem 20 | §7 | [proved] |

---

## 1. Preparations

$C,c'$ are positive constants that depend on $F$ and $\ell$; $C_s$ also on $s$. $v$, $\nabla_x$, $\nabla_x^2$, $\mathcal A_x$, $\sigma_x$, $\langle\cdot\rangle_x$ and the smoothed count $S$ are as in [III, Section 3]: $v$ is the sum of the Lebesgue measures on the open faces of $\Lambda_R$ of dimension $\ge1$; $\nabla_x,\nabla_x^2$ are the gradient and the Hessian along the open face that contains $x$; $0<s<1$, $s'=(1-s^2)^{1/2}$, $A=sF+s'F'$ with an independent copy $F'$, $S=\mathbb E[N_R(A)|F]$; $\langle Z\rangle_x$ is the density of $(A(x),\nabla_xA(x))$ at $(\ell,0)$ given $F$, times the conditional mean of $Z$ given $F$ and $\mathcal A_x(A)=\{A(x)=\ell,\nabla_xA(x)=0\}$; $\sigma_x(A)\in\{-1,0,1\}$ is the change of $N_R$ when $A$ is increased near its critical point $x$; $\theta(x)=\langle\sigma_x(A)|\det\nabla_x^2A(x)|\rangle_x$. For $\phi\in L^2(v)$ let $\mathcal I[\phi]=\int\phi(x)K(x-\cdot)dv(x)\in\mathcal H$.

**Lemma 1.1.** (a) $B(R)\ge K(0)$, and $B(R)\le B(R')\le C(R'/R)^mB(R)$ for $1\le R\le R'$. $\sup_RB(R)$ is the constant $B_F$ of [III].
(b) $\|\mathcal I[\phi]\|^2\le CB(R)\int|\phi|^2dv$. The operator $T:g\mapsto\int g(\eta)e^{ix\cdot\eta}d\mu(\eta)$ from $L^2(\mu)$ to $L^2(\Lambda_R,dx)$ has a norm of at most $(CB(R))^{1/2}$.
(c) For fixed $b$: $\int_{[-R,R]^m}\sup_{|w|\le b}|K(u+w)|^2du\le C_bB(R)$ for $R\ge1$.
(d) $B(R)\le C\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|\,du$ for $R\ge3$. So $B(R)=o(R^m)$.
(e) Let $\mu=\rho\,d\xi+\mu_s$ with $\sum_z\sup_{z+[0,1]^m}\rho<\infty$ and $\mu_s$ compactly supported with $\mu_s(B(\xi,r))\le A_0r^{d_0}$ for all $\xi$ and $0<r\le1$, $0<d_0\le m$. Then $B(R)\le CR^{m-d_0}$.

*Proof.* (a) Take $h=K(x-\cdot)$, $\|h\|^2=K(0)$, $h(x)=K(0)$. Cover $\Lambda_{R'}$ by $C(R'/R)^m$ translates of $\Lambda_R$ and use stationarity. (b) The first claim is [III, (3.2)], whose proof uses only points of $\Lambda_R$. For $g$ with $g(-\eta)=\overline{g(\eta)}$ the function $h(x)=\int g(\eta)e^{ix\cdot\eta}d\mu$ belongs to $\mathcal H$ with $\|h\|=\|g\|$, and $\int_{\Lambda_R}h^2\le CB(R)\|h\|^2$ (unit cubes). A general $g$ is $g_1+ig_2$ with such $g_1,g_2$. (c) Apply the definition of $B(R+2b+2)$ to $h=K(x-\cdot)$ for the $2^m$ vertices $x$ of the cube; the differences $q-x$ cover $[-R-b,R+b]^m$. Cover balls of radius $b$ by unit balls and use (a). (d) Let $|q_p-p|\le1$, $q_p\in\Lambda_R$. By duality $\sum_p|h(q_p)|^2\le\|h\|^2\|(K(q_p-q_{p'}))_{p,p'}\|\le\|h\|^2\sup_p\sum_{p'}|K(q_p-q_{p'})|$, and $|K(q_p-q_{p'})|\le\sup_{|w|\le2}|K(u+w)|$ for all $u=q_p-y$ with $|y-p'|\le\frac12$; the balls $B(p',\frac12)$ are disjoint. As $K(u)\to0$, the integral is $o(R^m)$. (e) By duality $\sum_p|h(q_p)|^2\le\|h\|^2\sup_{|c|=1}\int|T_c|^2d\mu$ with $T_c(\xi)=\sum_pc_pe^{iq_p\cdot\xi}$, and $\int_{z+[0,1]^m}|T_c|^2d\xi\le C$ for all $z\in\mathbb R^m$ ([II, proof of Theorem 12(b)]). So the part $\rho\,d\xi$ contributes at most $C$. Let $w$ be a Schwartz function on $\mathbb R^m$ with $\int e^{-iy\cdot\zeta}w(\zeta)d\zeta=1$ for $|y|_\infty\le3$, and $w_R(\zeta)=R^mw(R\zeta)$. $|T_c|^2$ is a trigonometric sum with the frequencies $q_p-q_{p'}\in[-R,R]^m$; so $|T_c|^2=|T_c|^2*w_R$ and $\int|T_c|^2d\mu_s\le\int|T_c(\zeta)|^2W_R(\zeta)d\zeta$ with $W_R(\zeta)=\int|w_R(\xi-\zeta)|d\mu_s(\xi)\le C_nR^m\sum_{k\ge0}2^{-kn}\mu_s(B(\zeta,2^k/R))$. This is at most $C_nR^{m-d_0}(1+\operatorname{dist}(\zeta,\operatorname{supp}\mu_s))^{-n}$ for every $n$. Sum over the cubes $z+[0,1]^m$. $\square$

**Lemma 1.2 (jump at infinity).** (a) $J_\infty$ is invariant under linear isometries of $\mathbb R^m$, and $J_\infty^{\mathrm{LS}}(-g)=-J_\infty^{\mathrm{LS}}(g)$. (b) Assume (A). Almost surely $0$ is a non-degenerate critical point of $G^\ell$, so $r_\infty(G^\ell)<\infty$, and
$$\epsilon_\varrho(\ell):=p_U(\ell,0)\,\mathbb E\big[(|\det D^2G^\ell(0)|+|\det D^2G^\ell(0)|^2);\ r_\infty(G^\ell)\ge\varrho\big]\to0\qquad(\varrho\to\infty).$$
If $x+\Lambda_\varrho\subset\Lambda_R$, $x$ is a non-degenerate critical point of $f\in C^2$ with the value $\ell$, and $r_\infty(f(x+\cdot)-\ell)<\varrho$, then $\sigma_x(f)=J_\infty(f(x+\cdot)-\ell)$.

*Proof.* (a) follows from $J_\infty=n^+-n^-$; for level sets $n^\pm(-g)=n^\mp(g)$. (b) $v\mapsto D^2G^\ell(0)v$, $v\in\mathbb S^{m-1}$, is a smooth Gaussian field with values in $\mathbb R^m$ that are non-degenerate by (A); as $m-1<m$, it has almost surely no zero (Bulinskaya's lemma), so $D^2G^\ell(0)$ is invertible. The determinant has moments of all orders. The last claim is the definition of $r_\infty$. ($J_\infty(g)=\lim_k\sigma^{\Lambda_k}(g)$ is a Borel function of $g$.) $\square$

**Lemma 1.3 (smoothed count).** Assume (A). (a) $S\in\mathbb D^{1,2}$, $DS=s\,\mathcal I[\theta]$, and $\mathbb E|\theta(x)|^q\le C_{s,q}$ for all $q<\infty$.
(b) $\mathbb E|N_R-S|^2\le B(R)\big(\delta(s)R^m+CR^{m-1}\big)$ with $\delta(s)\to0$ as $s\to1$.
(c) Let $\Theta_s(x)=\langle J_\infty(A(x+\cdot)-\ell)|\det D^2A(x)|\rangle_x$ (with the full gradient in $\mathcal A_x$), $x\in\mathbb R^m$, a stationary field with moments of all orders. Then $DS=s\,\mathcal I[\Theta_s\mathbf 1_{\operatorname{int}\Lambda_R}]+E_R$ with $\mathbb E\|E_R\|^2=o(B(R)R^m)$ as $R\to\infty$.

*Proof.* (a) is [III, Lemma 4 and (3.1)]; that proof uses only (A). (b) As in [III, Lemma 5]: $\mathbb E|N_R-S|^2\le\int_s^1\Psi(t)dt$ with $\Psi$ as in [II, Section 10(a)], where it is shown that $\Psi(t)\le CB(R)\sum_a\iint_{Q_a\times Q_a}I_t\,dv\,dv$; the integral over $t\in(s,1)$ of the sum is at most $\delta(s)R^m+CR^{m-1}$ by [BMM25, Propositions 2, 3]. (c) The faces of dimension $<m$ and the points $x$ with $x+\Lambda_\varrho\not\subset\Lambda_R$ contribute at most $C_s\varrho R^{m-1}$ to $\int\mathbb E|\theta-\Theta_s\mathbf 1_{\operatorname{int}\Lambda_R}|^2dv$. For the other points, under $\mathcal A_x(A)$ (and averaged over $F$) $A(x+\cdot)-\ell$ has the law of $G^\ell$; so by Lemma 1.2(b) and [III, (3.1)] $\mathbb E|\theta(x)-\Theta_s(x)|^2\le C_s\epsilon_\varrho(\ell)$. By Lemma 1.1(b) $\mathbb E\|E_R\|^2\le C_sB(R)(\varrho R^{m-1}+\epsilon_\varrho(\ell)R^m)$. Let $R\to\infty$ and then $\varrho\to\infty$. $\square$

**Lemma 1.4.** Assume (A). (a) $\mathbb E\Theta_s(0)=c(\ell)$ for all $s$, and $\mathbb E[\Theta_s(0;s_1F+(1-s_1^2)^{1/2}F'')|F]=\Theta_{ss_1}(0;F)$ for $0<s,s_1<1$.
(b) There is a real even $\varphi\in L^2(\mu)$, independent of $s$, such that the projection of $\Theta_s(x)$ to the first chaos is $s\int\varphi(\xi)e^{ix\cdot\xi}dZ(\xi)$. It satisfies (0.1).
(c) $r_1(u)=\int\varphi(\xi)^2e^{iu\cdot\xi}d\mu(\xi)\to0$ as $|u|\to\infty$.
(d) If the law of $F$ is invariant under a linear isometry $O$, then $\varphi(O\xi)=\varphi(\xi)$ for $\mu$-almost every $\xi$. For $\star=\mathrm{LS}$, $\ell=0$: $c(0)=0$.

*Proof.* (a) $\mathbb E\langle Z\rangle_0$ is $p_U(\ell,0)$ times the conditional mean of $Z$ given $\mathcal A_0(A)$ (Fubini), and $A$ has the law of $F$. For the second claim: given $F$, $s(s_1F+(1-s_1^2)^{1/2}F'')+s'F'$ has the law of $ss_1F+(1-s^2s_1^2)^{1/2}F'$; use the disintegration formula again. (b) Let the first projection of $\Theta_s(0)$ be $\int\varphi_s\,dZ$, $\varphi_s\in L^2(\mu)$, $\varphi_s(-\xi)=\overline{\varphi_s(\xi)}$. By stationarity the projection of $\Theta_s(x)$ is $\int\varphi_se^{ix\cdot\xi}dZ$. By (a) $\varphi_{ss_1}=s_1\varphi_s$, so $\varphi:=\varphi_s/s$ does not depend on $s$. The reflection $F\mapsto F(-\cdot)$ preserves the law of $F$ and, by Lemma 1.2(a), the functional $\Theta_s(0;\cdot)$; so $\varphi_s$ is even, hence real. For (0.1): $s\int\varphi b\,d\mu=\mathbb E[\Theta_s(0)(M_bF)(0)]=\mathbb E\langle J_\infty(A-\ell)|\det D^2A(0)|(M_bF)(0)\rangle_0$. The conditional mean of $(M_bF)(0)$ given $A$ is $s(M_bA)(0)$, since both have the covariance $s\int be^{-iy\cdot\xi}d\mu$ with $A(y)$. As $A$ has the law of $F$, the right side is $s$ times the right side of (0.1). For $b=1$ $(M_1F)(0)=F(0)=\ell$ under the condition. (c) $\varphi^2\in L^1(\mu)$ is a limit in $L^1(\mu)$ of trigonometric polynomials, and $K(u+y)\to0$ as $|u|\to\infty$. (d) $\Theta_s(0;F\circ O)=\Theta_s(0;F)$. For level sets and $\ell=0$ $J_\infty(-g)=-J_\infty(g)$, so $\Theta_s(0;-F)=-\Theta_s(0;F)$. $\square$

---

## 2. The mean density: proof of Proposition 16

For $\ell_1<\ell_2$ that are not values of $F$ at a vertex of $\Lambda_R$ or at a critical point of $F$ along a face, by [BMM25, Lemmas 1, 2]
$$N_R(\ell_1)-N_R(\ell_2)=\sum_x\sigma_x(F),\tag{2.1}$$
the sum over the critical points $x$ of $F$ along the open faces of dimension $\ge1$ with $\ell_1<F(x)<\ell_2$; $\sigma_x(F)$ is the change of the count for the level $F(x)$ when $F$ increases near $x$ (as the level decreases, $F-\ell$ increases). By the Kac–Rice formula with marks $\mathbb EN_R(\ell_1)-\mathbb EN_R(\ell_2)=\int_{\ell_1}^{\ell_2}c_R(\ell)d\ell$, where $c_R(\ell)$ is the integral over $x$ with respect to $v$ of the density of $(F(x),\nabla_xF(x))$ at $(\ell,0)$ times $\mathbb E[\sigma_x(F)|\det\nabla_x^2F(x)|\,|\,F(x)=\ell,\nabla_xF(x)=0]$. The faces of dimension $<m$ and the points with $x+\Lambda_\varrho\not\subset\Lambda_R$ contribute at most $C\varrho R^{m-1}$. By Lemma 1.2(b), for every $\ell$, $|R^{-m}c_R(\ell)-c(\ell)|\le C\varrho/R+2\epsilon_\varrho(\ell)$; so $R^{-m}c_R(\ell)\to c(\ell)$. As $|R^{-m}c_R|\le C$, $R^{-m}(\mathbb EN_R(\ell_1)-\mathbb EN_R(\ell_2))\to\int_{\ell_1}^{\ell_2}c(\ell)d\ell$. If $\ell_2>\max_{\Lambda_R}F$, then $N_R(\ell_2)=0$; so $N_R(\ell)$ is at most the number of the critical points along the faces (vertices excluded) with a value $>\ell$, and $R^{-m}\mathbb EN_R(\ell)\le\varepsilon(\ell)$ with $\varepsilon(\ell)\to0$ as $\ell\to\infty$, uniformly in $R\ge1$. Hence $\nu_\star(\ell)=\lim R^{-m}\mathbb EN_R(\ell)$ exists for every $\ell$, and $\nu_\star(\ell_1)-\nu_\star(\ell_2)=\int_{\ell_1}^{\ell_2}c$. As $|c|\le C$, $\nu_\star$ is Lipschitz and $\nu_\star'=-c$ almost everywhere. $c_{\mathrm{LS}}(0)=0$ is Lemma 1.4(d).

*The sentence in brackets.* It is enough that $c$ is continuous. Let $\mathsf G_\varrho$, $\mathsf j_\varrho$ be as in [III, Section 2] and $e_\varrho(\ell)=p_U(\ell,0)\mathbb E[|\det D^2G^\ell(0)|;G^\ell\notin\mathsf G_\varrho]$. By [III, Proposition 3] $e_\varrho(\ell)\to0$ as $\varrho\to\infty$ for every $\ell$, and by [III, Lemma 2(b)] $J_\infty=\mathsf j_\varrho$ on $\mathsf G_\varrho$. $G^\ell=G^0+\ell g_0$ with a fixed $g_0\in C^3$ (regression). Fix $\varrho$ and $\ell_0$. $G^{\ell_0}$ is almost surely $\varrho$-regular, and $\mathsf G_\varrho$, its complement in the set of the $\varrho$-regular functions, and the sets on which $\mathsf j_\varrho$ is constant are open in the set of the $\varrho$-regular functions ($C^2$ topology). So almost surely $\mathbf 1\{G^\ell\in\mathsf G_\varrho\}$ and $\mathsf j_\varrho(G^\ell)$ do not change for $\ell$ close to $\ell_0$. By dominated convergence $e_\varrho(\ell)$ and $c_\varrho(\ell)=p_U(\ell,0)\mathbb E[\mathsf j_\varrho(G^\ell)|\det D^2G^\ell(0)|;G^\ell\in\mathsf G_\varrho]$ are continuous in $\ell$. For integers $\varrho$ $e_\varrho(\ell)$ decreases to $0$; by Dini's theorem uniformly on compact sets. As $|c-c_\varrho|\le e_\varrho$, $c$ is continuous. $\square$

---

## 3. Proof of Theorem 15

*Conventions.* $F(x)=\int e^{ix\cdot\xi}dZ(\xi)$, $\mathbb E|Z(E)|^2=\mu(E)$. The real Hilbert space $\{g\in L^2(\mu):g(-\xi)=\overline{g(\xi)}\}$ is identified with $\mathcal H$ by $g\mapsto h$, $h(q)=\int g(\xi)e^{-iq\cdot\xi}d\mu$; $K(x-\cdot)$ corresponds to $e^{ix\cdot\xi}$ and $\mathcal I[\phi\mathbf 1_{\operatorname{int}\Lambda_R}]$ to $\int_{\Lambda_R}\phi(x)e^{ix\cdot\xi}dx$. $D$ is the Malliavin derivative with values in $\mathcal H$, $\Pi_q$ the projection to the $q$-th chaos for $\mathcal H$-valued variables; $DJ_q(S)=\Pi_{q-1}(DS)$, $\mathbb E\|DJ_q(S)\|^2=q\operatorname{Var}J_q(S)$, and $J_q(S)=s^qJ_q(N_R)$. $\kappa_R(\zeta)=\int_{\Lambda_R}e^{ix\cdot\zeta}dx$, a real even function; $\Lambda=\Lambda_R$, $\mathbf 1=\mathbf 1_{\operatorname{int}\Lambda}$, $\beta_R=B(R)R^m$, $\phi(x)=\int\varphi(\eta)e^{ix\cdot\eta}dZ(\eta)$. By Lemma 1.1(b)
$$V_R=\|\mathcal I[\mathbf 1]\|^2\le C\beta_R,\qquad Q_R=\mathbb E\|\mathcal I[\phi\mathbf 1]\|^2\le C\beta_R\int\varphi^2d\mu,\qquad\int\kappa_R(\xi+\eta)^2d\mu(\xi)\le C\beta_R\ \text{ for all }\eta.\tag{3.1}$$

**(a)** By Lemmas 1.3(c) and 1.4 $\mathbb EDS=s\,c(\ell)\,\mathcal I[\mathbf 1]+\mathbb EE_R$. So $J_1(S)=s\,c(\ell)\int_\Lambda F\,dx+Y$ with $\mathbb EY^2=\|\mathbb EE_R\|^2=o(\beta_R)$; divide by $s$. In the same way $DJ_2(S)=\Pi_1DS=s\,\mathcal I[s\phi\mathbf 1]+\Pi_1E_R$, and
$$2s^4\operatorname{Var}J_2(N_R)=2\operatorname{Var}J_2(S)=\mathbb E\|DJ_2(S)\|^2=s^4Q_R+o(\beta_R).$$
$B(R)=o(R^m)$ is Lemma 1.1(d), and (0.1) is Lemma 1.4(b).

**(b)** Let $B(R)\to\infty$. Let $\varepsilon>0$ and choose $v_1,\dots,v_n\in\mathbb R^m$ and $h\in C^\infty(\mathbb R^n)$ with bounded derivatives of all orders such that $\tilde\Theta(x)=h(F(x+v_1),\dots,F(x+v_n))$ satisfies $\mathbb E|\Theta_s(0)-\tilde\Theta(0)|^2\le\varepsilon$. The index $\ge2$ denotes the projection to the chaoses of order $\ge2$. We have $\Pi_{\ge2}DS=s\,\mathcal I[\Theta_{s,\ge2}\mathbf 1]+\Pi_{\ge2}E_R$, so by Lemma 1.1(b)
$$\sum_{q\ge3}\operatorname{Var}J_q(S)\le\tfrac13\mathbb E\|\Pi_{\ge2}DS\|^2\le C\varepsilon\beta_R+C\,\mathbb E\|\mathcal I[\tilde\Theta_{\ge2}\mathbf 1]\|^2+o(\beta_R).$$
The last expectation is $\iint_{\Lambda^2}K(x-y)\tilde r_{\ge2}(x-y)dxdy$, $\tilde r_{\ge2}(u)=\mathbb E\tilde\Theta_{\ge2}(0)\tilde\Theta_{\ge2}(u)$. *We have $|\tilde r_{\ge2}(u)|\le C_\varepsilon\tilde\rho(u)^2$ with $\tilde\rho(u)=\max_{i,j}|K(u+v_i-v_j)|$:* let $X=(F(v_i))_i$, and let $Y_\tau$ be a Gaussian vector with the law of $Y=(F(u+v_i))_i$ and $\operatorname{Cov}(X,Y_\tau)=\tau\operatorname{Cov}(X,Y)$, $0\le\tau\le1$. The function $\gamma(\tau)=\mathbb Eh(X)h(Y_\tau)$ is the power series $\sum_q\tau^q\,\mathbb E\tilde\Theta_q(0)\tilde\Theta_q(u)$, so $\tilde r_{\ge2}(u)=\gamma(1)-\gamma(0)-\gamma'(0)$, and by the heat equation $|\gamma''|\le C_\varepsilon\tilde\rho(u)^2$. Hence for $b\ge1$, with $\kappa(b)=\sup_{|u|\ge b}|K(u)|$ and Lemma 1.1(c),
$$\Big|\iint_{\Lambda^2}K\,\tilde r_{\ge2}\Big|\le C_\varepsilon R^m\Big(\int_{|u|\le b}|K|\tilde\rho^2du+\kappa(b)\int_{[-R,R]^m}\tilde\rho^2du\Big)\le C_\varepsilon R^m\big(C_b+\kappa(b)B(R)\big).$$
Divide by $\beta_R$ and let $R\to\infty$, then $b\to\infty$, then $\varepsilon\to0$: $\sum_{q\ge3}\operatorname{Var}J_q(S)=o(\beta_R)$. By Lemma 1.3(b) $\sum_{q\ge3}\operatorname{Var}J_q(N_R)\le2\sum_{q\ge3}\operatorname{Var}J_q(S)+2\mathbb E|N_R-S|^2$ has, after division by $\beta_R$, an upper limit $\le2\delta(s)$, for every $s<1$. Let $s\to1$. With (a) this gives (0.2).

**(c)** Let $J_2(N_R)=\iint k_R(\xi,\eta)dZ(\xi)dZ(\eta)$ with a symmetric kernel $k_R\in L^2(\mu\otimes\mu)$. $DJ_2(N_R)$ corresponds to $2\int k_R(\xi,\eta)dZ(\eta)$, and $\mathcal I[\phi\mathbf 1]$ to $\int\varphi(\eta)\kappa_R(\xi+\eta)dZ(\eta)$; so by (a) $2k_R(\xi,\eta)=\varphi(\eta)\kappa_R(\xi+\eta)+o(\beta_R^{1/2})$ in $L^2(\mu\otimes\mu)$. Let $\varepsilon>0$, let $\tilde\varphi$ be a bounded real even function with $\int|\varphi-\tilde\varphi|^2d\mu\le\varepsilon$, and
$$\tilde k_R(\xi,\eta)=\tfrac14(\tilde\varphi(\xi)+\tilde\varphi(\eta))\,\kappa_R(\xi+\eta).$$
By the symmetry of $k_R$ and (3.1) $\|k_R-\tilde k_R\|^2_{L^2(\mu\otimes\mu)}\le C\varepsilon\beta_R+o(\beta_R)$ and $\|\tilde k_R\|_{L^2}^2\le C\beta_R$. The operator with the kernel $\kappa_R(\xi-\eta)$ on $L^2(\mu)$ is $T^*T$ with the operator $T$ of Lemma 1.1(b), so its norm is at most $CB(R)$, and the operator norm of $\tilde k_R$ is at most $C_\varepsilon B(R)$. Let $X=c(\ell)\int_\Lambda F\,dx=\int x_RdZ$, $x_R=c(\ell)\kappa_R$, and $Y=\iint\tilde k_RdZdZ$. For $W=X+Y$ and the generator $L$ of the Ornstein–Uhlenbeck semigroup, $\Gamma:=\langle DW,-DL^{-1}W\rangle=\|x_R\|^2+\frac32\langle x_R,DY\rangle+\frac12\|DY\|^2$, $\mathbb E\Gamma=\operatorname{Var}W$, and
$$\operatorname{Var}\Gamma\le C\big(\|\tilde k_Rx_R\|^2+\|\tilde k_R\circ\tilde k_R\|_{L^2}^2\big)\le C_\varepsilon B(R)^2\big(\|x_R\|^2+\|\tilde k_R\|_{L^2}^2\big)\le C_\varepsilon B(R)^2\beta_R=o(\beta_R^2),$$
because $B(R)=o(R^m)$. Let $\sigma_R^2=\operatorname{Var}N_R$; by assumption and (b) $\sigma_R^2\ge c'\beta_R$ for large $R$. By Stein's method ([NP, Theorem 2.9.1]; as at the end of the proof of [I, Proposition 10.1]), if $\operatorname{Var}W/\sigma_R^2\to w$ along a sequence $R\to\infty$, then $W/\sigma_R\Rightarrow\mathcal N(0,w)$ along this sequence. By (a), (b) $\limsup_R\mathbb E|N_R-\mathbb EN_R-W|^2/\sigma_R^2\le C\varepsilon$; so $|w-1|\le C\varepsilon^{1/2}$. As $\varepsilon$ is arbitrary, $(N_R-\mathbb EN_R)/\sigma_R\Rightarrow\mathcal N(0,1)$. $\square$

---

## 4. Bounded spectral densities: proof of Corollary 17

If $\sup_RB(R)=B_F<\infty$, then $\mu$ has a bounded density and $\partial^\alpha K\to0$ for $|\alpha|\le6$ [III, Lemma 1(b)]; so (A) holds. In [III, Sections 3, 4] the hypothesis (O) is used only in two places: for non-degeneracy, which is now part of (A), and in [III, Lemma 6], where the jump $\sigma_x(A)$ is replaced by a stationary functional. Lemma 1.3(c) does this without (O): $DS=s\,\mathcal I[\Theta_s\mathbf 1]+E_R$ with $\mathbb E\|E_R\|^2=o(R^m)$. With $J_\infty$ in place of $\mathsf j_\infty$ the proof of [III, Theorem 13(a)–(c)] in [III, Section 4] applies without any other change: it uses that $\Theta_s$ is a stationary functional of $F$ in $L^4$ with the mean $c$, the uniform bounds for the operators with the kernels $K$, $K^{\le b}$, $K^{>b}$, the square integrability of $\sup_{|y-x|\le1}|K(y)|$, the ergodicity of $F$ ($\mu$ has no atoms), and the lower bound $\operatorname{Var}N_R\ge c'R^m$ of Theorem B of the sheet N225, whose only hypotheses are $C^3$ paths and a spectral measure that is not singular. $c_{\mathrm{LS}}(0)=0$ is Lemma 1.4(d). $\square$

*Remark.* On a closed manifold the situation is different: there every component of the zero set is counted, so a saddle that joins two components which are both large in the scale $1/L$ changes the count, and the local jump need not stabilise. So the property (LU) and [I, Theorem 3] are needed in [I], and also for the identification of the constants in [III, Theorem 13(d), Corollary 14].

---

## 5. Long-range correlations: proof of Corollary 18

By Lemma 1.1(d) and the hypothesis $B(R)R^m\le CV_R$, and $V_R\le CB(R)R^m$ by (3.1). So $B(R)\to\infty$, and $o(B(R)R^m)=o(V_R)$. By Lemma 1.4(c), for $b\ge1$,
$$0\le Q_R\le R^m\int_{[-R,R]^m}|K(u)||r_1(u)|du\le C_bR^m+\sup_{|u|\ge b}|r_1(u)|\,R^m\int_{[-R,R]^m}|K|\,du\le C_bR^m+C\sup_{|u|\ge b}|r_1(u)|\,V_R ,$$
so $Q_R=o(V_R)$. Theorem 15(a), (b) gives the first claim; $\int_\Lambda F$ is Gaussian. If $K(x)=(1+o(1))|x|^{-\alpha}L(|x|)$, then by Karamata's theorem $\int_{[-2R,2R]^m}\sup_{|w|\le2}|K(u+w)|du\le CR^{m-\alpha}L(R)$ and $V_R\sim R^{2m-\alpha}L(R)\iint_{\Lambda_1^2}|x-y|^{-\alpha}dxdy$. $\square$

---

## 6. Surfaces: proof of Corollary 19

$\mu_s=a\sigma_M$ satisfies $\mu_s(B(\xi,r))\le Cr^{d_0}$, so $B(R)\le CR^{m-d_0}$ by Lemma 1.1(e). Let
$$\Psi_R(\xi)=R^{-(2m-d_0)}\int\kappa_R(\xi-\eta)^2d\mu(\eta),\qquad\kappa_R(\zeta)^2=R^{2m}\kappa_1(R\zeta)^2\le R^{2m}\prod_{i\le m}\min\Big(1,\frac4{R^2\zeta_i^2}\Big).$$

**Claim.** (i) $\Psi_R\le C$ on $\mathbb R^m$. (ii) $\Psi_R(\xi)\to0$ for $\xi\notin M$. (iii) $\Psi_R(\xi)\to a(\xi)\,q(T_\xi M)$ for $\sigma_M$-almost every $\xi\in M$.

*Proof.* The part $\rho\,d\eta$ of $\mu$ contributes at most $R^{-(2m-d_0)}\|\rho\|_\infty(2\pi)^mR^m\to0$. Cover $M$ by finitely many patches, each of which is the graph of a $C^1$ function with bounded gradient over a ball of a coordinate plane $\mathbb R^{I}$, $\#I=d_0$. On such a patch $\mathcal M$
$$R^{d_0}\int_{\mathcal M}\prod_{i\le m}\min\Big(1,\frac4{R^2(\xi_i-\eta_i)^2}\Big)d\sigma_M(\eta)\le C\int_{\mathbb R^{I}}R^{d_0}\prod_{i\in I}\min\Big(1,\frac4{R^2(\xi_i-t_i)^2}\Big)dt\le C .\tag{6.1}$$
This proves (i). If the distance of $\xi$ from $\mathcal M$ is at least $\delta>0$, then for every $\eta\in\mathcal M$ one of the factors on the left side is at most $C_\delta R^{-2}$; if its index is not in $I$, we gain the factor $C_\delta R^{-2}$ in (6.1), and if it is in $I$, the integral over $|\xi_i-t_i|\ge c_\delta$ gives the factor $C_\delta R^{-1}$. This proves (ii). (iii) Let $\xi\in M$ be a Lebesgue point of $a$ (with respect to $\sigma_M$). Take patches such that $\xi$ belongs to one patch $\mathcal M$ and has a positive distance from the closure of $M\setminus\mathcal M$; the latter part contributes $o(1)$. On $\mathcal M$ $|\eta-\xi|\le C|\eta_I-\xi_I|$; so the part $|\eta-\xi|\ge b/R$ contributes at most $C/b$ by (6.1). In the part $|\eta-\xi|<b/R$ put $\eta=\xi+\zeta/R$: the surfaces $R(M-\xi)$ converge to $T_\xi M$ in $C^1$ on bounded sets, $\kappa_1$ is continuous, and $a$ may be replaced by $a(\xi)$ because $\xi$ is a Lebesgue point. So this part tends to $a(\xi)\int_{T_\xi M,|\zeta|<b}\kappa_1^2d\zeta$. Let $b\to\infty$. $\square$

By the claim and dominated convergence with respect to the finite measure $\varphi^2d\mu$,
$$R^{-(2m-d_0)}Q_R=\int\Psi_R\varphi^2d\mu\to\int_M\varphi^2a^2q(T_\omega M)d\sigma_M=2\mathfrak q,\qquad R^{-(2m-d_0)}\iint_{\Lambda_R^2}K(x-y)^2dxdy\to\int_Ma^2q(T_\omega M)d\sigma_M ,\tag{6.2}$$
the second one with $\varphi$ replaced by $1$. Since $0\notin M$, $R^{-(2m-d_0)}V_R=\Psi_R(0)\to0$. If $a=0$ $\sigma_M$-almost everywhere, then $B(R)$ is bounded, $\mathfrak q=0$, and $\operatorname{Var}N_R=O(R^m)$ [II, Theorem 12(b)]. Otherwise the second limit in (6.2) is positive ($q(V)>0$ for every $V$), and by (3.1) with $\varphi=1$ $\iint_{\Lambda_R^2}K^2\le CB(R)R^m$; so $B(R)R^m\asymp R^{2m-d_0}$, $B(R)\to\infty$, and Theorem 15(b), (c) gives the claims.

*Monochromatic waves.* Here $\varphi$ is constant by Lemma 1.4(d), and $\varphi=\int\varphi d\mu=\ell c(\ell)$ by (0.1). So $\frac12Q_R=\frac12\ell^2c(\ell)^2\iint_{\Lambda_R^2}K(x-y)^2dxdy$. By Proposition 16 $c=-\nu_\star'$ almost everywhere. $\nu_\star$ is not constant: $\nu_\star(\ell)\to0$ as $\ell\to\infty$ by Section 2, and $\nu_\star(0)>0$, because $K\in\mathcal H$ is positive at $0$ and negative on some sphere about $0$ (a Bessel function), so that with positive probability $F$ is positive at $0$ and negative on this sphere, and then a component of $\{F\ge0\}$ and one of $\{F=0\}$ lie inside it. A Lipschitz function that is not constant has a derivative $\ne0$ on a set of positive measure. $\square$

---

## 7. The spectral measure as a parameter: proof of Theorem 20

**(a)** Let $F_0$, $F_1$ be independent with the spectral measures $\mu_0$, $\mu_1$, and $A_t=\sqrt{1-t}\,F_0+\sqrt t\,F_1$, $0<t<1$, a field with the spectral measure $\mu_t$. ($F_0$ and $F_1$ have $C^3$ paths, because $\sqrt{1-t}F_0=\mathbb E[A_t|F_0]$, $\sqrt tF_1=\mathbb E[A_t|F_1]$, and the $C^3$ norm of $A_t$ on a ball has a finite mean.) Let $0<s_1<s_2<1$. As in the proof of [III, Lemma 4], almost surely the zeros $(t,x)$ of $(A_t-\ell,\nabla_xA_t)(x)$, $s_1\le t\le s_2$, $x$ in an open face of $\Lambda_R$ of dimension $\ge1$, are non-degenerate, occur at different times $\ne s_1,s_2$, and are not critical along faces of higher dimension, and
$$N_R(A_{s_2})-N_R(A_{s_1})=\sum_{(t,x)}\sigma_x(A_t)\operatorname{sgn}\partial_tA_t(x).$$
(The field $(t,x)\mapsto(A_t,\nabla_xA_t)(x)$ has $C^2$ paths, and for $x\ne y$ its values at $(t,x)$, $(t,y)$ are jointly non-degenerate by (A).) By the Kac–Rice formula with marks the mean of the right side is $\int_{s_1}^{s_2}\int p\,\mathbb E[\sigma_x(A_t)|\det\nabla_x^2A_t(x)|\,\partial_tA_t(x)|\mathcal A_x(A_t)]dv(x)dt$, $p$ the density of $(A_t,\nabla_xA_t)(x)$ at $(\ell,0)$. Now $\partial_tA_t=-\frac12(1-t)^{-1/2}F_0+\frac12t^{-1/2}F_1$ has with $A_t(y)$ the covariance $\frac12\int e^{i(x-y)\cdot\xi}d(\mu_1-\mu_0)$. Let $b_t=d(\mu_1-\mu_0)/d\mu_t$, a bounded even function, $|b_t|\le\max(\frac1t,\frac1{1-t})$. $\frac12(M_{b_t}A_t)(x)$ has the same covariance with $A_t(y)$; so it is the conditional mean of $\partial_tA_t(x)$ given $A_t$, and we may replace $\partial_tA_t$ by $\frac12M_{b_t}A_t$. As in Section 2, for each $t$ the inner integral divided by $R^m$ tends to
$$\tfrac12p_U(\ell,0)\,\mathbb E\big[J_\infty(A_t-\ell)|\det D^2A_t(0)|(M_{b_t}A_t)(0)\,\big|\,(A_t,\nabla A_t)(0)=(\ell,0)\big]=\tfrac12\int\varphi_tb_td\mu_t=\tfrac12\int\varphi_td(\mu_1-\mu_0)$$
by Lemma 1.2(b), the Cauchy–Schwarz inequality and (0.1), and it is bounded uniformly in $R\ge1$ and $t\in[s_1,s_2]$. Dominated convergence gives (0.4) (in particular the right side is a measurable function of $t$).

**Lemma 7.1 (continuity of the density).** Let $\mathcal F$ be a family of fields with (A), $\mathbb E|\partial^\alpha F(0)|^2\le A_1$ for $|\alpha|\le3$ and $\operatorname{Cov}(F(0),\nabla F(0))\ge A_1^{-1}$. (a) $0\le\nu_\star(F)-R^{-m}\mathbb EN_R(F)\le C(A_1,\ell)/R$ for $R\ge1$, $F\in\mathcal F$. (b) If $F_j\in\mathcal F$ and the spectral measures of $F_j$ converge weakly to that of $F_\infty\in\mathcal F$, then $\nu_\star(F_j)\to\nu_\star(F_\infty)$.

*Proof.* (a) Divide $\Lambda_{kR}$ into $k^m$ translates of $\Lambda_R$. A component contained in the interior of $\Lambda_{kR}$ is contained in the interior of one of them or meets the boundary of one of them. The mean number of the components of $\{F=\ell\}$, respectively $\{F\ge\ell\}$, that meet $\partial\Lambda_R$ is at most $CR^{m-1}$: it is at most the number of the components of $\{F\ne\ell\}\cap\partial\Lambda_R$ plus $1$ ([II, Section 3, (ii)]), and each of these contains a vertex or a critical point along a face. So $R^{-m}\mathbb EN_R\le(kR)^{-m}\mathbb EN_{kR}\le R^{-m}\mathbb EN_R+C/R$; let $k\to\infty$. (b) For fixed $R$ $F_j\to F_\infty$ in law in $C^2(\Lambda_R)$, and $N_R(F_j)\to N_R(F_\infty)$ in law (almost surely $F_\infty$ has no critical point with the value $\ell$ along the faces, [BMM25, Lemma 1]). By (2.1) $N_R(F_j)$ is at most the number $Y_j$ of the critical points of $F_j$ along the open faces of dimension $\ge1$. $Y_j\to Y_\infty$ in law (these critical points are almost surely non-degenerate for $F_\infty$ and do not lie on the boundary of their face), and $\mathbb EY_j\to\mathbb EY_\infty$, since the integrand of the Kac–Rice formula depends continuously on the covariance matrix of the derivatives of order $\le2$ at one point. So the $Y_j$ are uniformly integrable, hence also the $N_R(F_j)$, and $\mathbb EN_R(F_j)\to\mathbb EN_R(F_\infty)$. With (a) the claim follows. $\square$

**(b)** By Lemma 7.1 $\nu$ is continuous on $[0,1]$; as $\nu(0)\ne\nu(1)$, it is not constant on $(0,1)$. By (0.4) the set of the $s\in(0,1)$ with $\int\varphi_sd(\mu_1-\mu_0)\ne0$ has positive measure. For these $s$ $\varphi_s\ne0$ on a subset of $\{a_0+a_1>0\}$ of positive $\sigma_M$-measure, so $\mathfrak q>0$ in Corollary 19 with $a=(1-s)a_0+sa_1$, $\rho=0$.

**(c)** Let $M=\mathbb S^{m-1}\cup\lambda\mathbb S^{m-1}$, and let $\mu_0,\mu_1$ be the uniform probability measures on the two spheres. $\mu_s$ satisfies (A) for $0\le s\le1$, since its support contains a sphere. Let $\varphi_s$ belong to $\star=\mathrm{LS}$, $\ell=0$. By Lemma 1.4(d) $\varphi_s$ is constant on each of the two spheres, with values $\varphi_s^{(0)}$, $\varphi_s^{(1)}$. By (0.1) with $b=1$ $(1-s)\varphi_s^{(0)}+s\varphi_s^{(1)}=0$. By (0.4) $\nu$ is locally Lipschitz on $(0,1)$ ($\int\varphi_s^2d\mu_s$ is bounded for $s$ in compact subsets of $(0,1)$), and $\nu'(s)=\frac12(\varphi_s^{(1)}-\varphi_s^{(0)})$ for almost every $s$. So for almost every $s$
$$\varphi_s^{(0)}=-2s\,\nu'(s),\qquad\varphi_s^{(1)}=2(1-s)\,\nu'(s).$$
Apply (6.2) to $\mu_s$, and to $\mu_0$, $\mu_1$ with $\varphi=1$. The function $a$ equals $(1-s)a_0$ on the first sphere and $sa_1$ on the second one, $a_i$ the constant density of $\mu_i$. So
$$\lim R^{-(m+1)}Q_R=(1-s)^2(\varphi_s^{(0)})^2\lim R^{-(m+1)}\!\iint_{\Lambda_R^2}K_1^2+s^2(\varphi_s^{(1)})^2\lim R^{-(m+1)}\!\iint_{\Lambda_R^2}K_\lambda^2=4s^2(1-s)^2\nu'(s)^2\lim R^{-(m+1)}\!\iint_{\Lambda_R^2}(K_1^2+K_\lambda^2),$$
and Corollary 19 gives (0.5) and the asymptotic normality if $\nu'(s)\ne0$. $\nu(1)=\lambda^m\nu(0)$ because $G_\lambda$ has the law of $G_1(\lambda\,\cdot)$, and $\nu(0)>0$ (Section 6). As $\lambda\ne1$, $\nu$ is not constant, so $\nu'\ne0$ on a set of positive measure. $\square$

*Remarks.* (1) *Heuristics for (0.5).* The local intensities of the two waves fluctuate independently, $\frac1{R^m}\int_\Lambda G_i^2=1+e_i$; the count follows the density at the local ratio of the intensities, $\frac s{1-s}\cdot\frac{1+e_1}{1+e_0}$, so $N_R-\mathbb EN_R\approx R^ms(1-s)\nu'(s)(e_1-e_0)$, and $\operatorname{Var}\int_\Lambda(G_i^2-1)=2\iint K_i^2$. (2) (O) in place of the first wave does not change the picture: let $\mu_0=\mathbf 1_{\{|\xi|\le\lambda\}}d\xi$ and $\mu_1$ uniform on the unit sphere. Then $\int\varphi_sd\mu_1=2(1-s)\nu'(s)$ by the same computation, and $\nu(0)$ is a multiple of $\lambda^m$; so for all $\lambda$ except one the variance of the number of nodal components has the exact order $R^{m+1}$ for a set of $s$ of positive measure, although the spectral measure has an absolutely continuous part that is bounded below on a ball. (3) For the isotropic monochromatic wave itself $\varphi=\ell c(\ell)=0$ at $\ell=0$; two frequencies are needed.


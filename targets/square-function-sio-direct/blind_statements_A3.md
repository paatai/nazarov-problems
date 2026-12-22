Curated by Paata Ivanisvili

# Blind statements for `square-function-sio-direct`, part 3 (s > 1, all odd kernels; constructor A, `constructor_A3.md`): statements only

**Setting.** $d\ge2$, $1<s<d$ real, $\mathsf K(u)=u|u|^{-s-1}$. *Measure*: non-negative Borel measure on $\mathbb R^d$, finite on bounded sets. $\nu$ has growth $\Lambda$ if $\nu(B(x,r))\le\Lambda r^s$ for all $x$, $r>0$. $T_{K,\delta}\nu(x)=\int_{|x-y|>\delta}K(x-y)d\nu(y)$, $R^s_\delta\nu=T_{\mathsf K,\delta}\nu$.
$\varphi:[0,\infty)\to[0,\infty)$ is bounded and Borel, has bounded support, and $\varphi\ge1$ on $[0,1)$; $S_\nu(x)^2=\int_0^\infty\big|\int\frac{x-y}{t^{s+1}}\varphi(\frac{|x-y|}t)d\nu(y)\big|^2\frac{dt}t$, and $\mathcal S_\mu f=S_{f\mu}$.
$\mathcal K(s,M)$: all odd $K\in C^M(\mathbb R^d\setminus\{0\})$ with $|\partial^\alpha K(u)|\le|u|^{-s-|\alpha|}$ for $|\alpha|\le M$.
For a triple of points: $p=|x-y|$, $q=|x-z|$, $r=|y-z|$, $\theta$ the angle at $x$. A *form* is a function $F(x;y,z)$ of $p,q,r$, symmetric in $y,z$; $\operatorname{Sym}F=F(x;y,z)+F(y;z,x)+F(z;x,y)$.

**Positive pairs.** As in `targets/riesz-null-forms-integer/blind_statements_A.md`, Section 1, (A1)–(A3): there is a continuous form $B$ with $\operatorname{Sym}B=c_B\operatorname{Sym}[\mathsf K(x-y)\cdot\mathsf K(x-z)]$, $c_B>0$, $|B|\le C\mathfrak M^{-s-1}\mathfrak m^{1-s}$ ($\mathfrak m,\mathfrak M$ the smallest and the largest side), and $\iint B\,\rho\rho=\sum_{l,m}\int b_l(\tau)|\int|y-x|^{-s-i\tau}Y_{lm}\rho|^2d\tau$ with continuous bounded even $b_l$,
$b_l(\tau)\ge c_l\tau^2(1+|\tau|)^{-N_l}$ for all $l$, and $b_1(\tau)\ge c_1(1+|\tau|)^{-N_1}$; $c_l,N_l>0$ are not assumed to be uniform in $l$.

**Theorem I.** Let $1<s<d$ and let $(s,d)$ be positive. There are $M=M(s,d)$ and $C$ (depending on $s,d$, in (b) also on $\varphi$) such that for every finite measure $\nu$ with growth $\Lambda$, every $\delta>0$ and every $K\in\mathcal K(s,M)$
(a) $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C\Big(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$;
(b) $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C\Big(\int S_\nu^2\,d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$.

**Corollary J.** Let $(s,d)$ be positive, $1<s<d$, and let $\mu$ be a measure without atoms. If $\mathcal S_\mu$ is bounded on $L^2(\mu)$ with norm $N$, or if $R^s_\mu$ is (all truncations, uniformly), then for all $K\in\mathcal K(s,M)$ the operators $f\mapsto T_{K,\delta}(f\mu)$ are bounded on $L^2(\mu)$ with norm $\le CN$, uniformly in $\delta>0$.

**Rules for a reconstruction.** Not allowed: the Wolff energy, the Jones energy, $\beta$-numbers, uniform rectifiability, corona decompositions, compactness arguments. Allowed: Plancherel's theorem, elementary geometry of triangles; the statement of Theorem 2 of `targets/riesz-square-function/` (the explicit kernel for all $1<s<d$, its multipliers $b_l(\tau)=c\,\tau\operatorname{Im}k_l(\tau)$, positive or not) and Stirling's formula; for Corollary J the non-homogeneous $T1$ theorem (Tolsa, Adv. Math. 164 (2001), Theorem 1.3).
*Level 2 (one more black box):* **Theorem A′** of `constructor_A2.md`: let $s>1$ and let $F=f(p,q,\cos\theta)$, $f\in C^\infty$ with support in $(a,b)^2\times[-1,1]$, $0<a<b$. If $\int F\,\mathrm{Area}^{s-3}dPdQdR=\int F\log(\mathrm{Area})\,\mathrm{Area}^{s-3}dPdQdR=0$ ($P=p^2$, $Q=q^2$, $R=r^2$), then $F=\sum_vF_v$, $v\in\{x,y,z\}$, where, with $\ell,\ell'$ the two sides and $\theta_v$ the angle at $v$,
$F_v=(\ell\ell')^{-s}\partial_u\partial_{u'}g_v(u,u',\cos\theta_v)$ at $u=\log\ell$, $u'=\log\ell'$, $g_v\in C^\infty(\mathbb R^2\times[-1,1])$, $|\partial^\alpha g_v|\le C_\alpha e^{-\kappa(|u|+|u'|)}$, $\kappa>0$, and $C_\alpha$ is bounded by a $C^{N'}$ norm of $f$, $N'=N'(\alpha)$.
A reconstruction of Theorem I(a) for one good pair, for instance $(s,d)=(2,3)$, is already useful.

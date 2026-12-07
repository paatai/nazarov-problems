# Constructor A — N137 / P006-Q3 (dirichlet-convex)

Author: Curated by Paata Ivanisvili. Version 2 (2026-12-07; adds §6A, Theorem G, and the numerics at an irrational orientation and for circular segments). Tags as in `targets/ROLES.md`: **[proved]** = complete proof written in
this file (not yet audited), **[conditional on X]**, **[numerical]** (evidence only), **[failed]**.

Notation of `NOTE.md`: $e(x)=e^{2\pi ix}$, $Q=[-\frac12,\frac12]^2$, $\mathcal D_\lambda(\xi)=\sum_{k\in\mathbb Z^2\cap\lambda W}e(k\cdot\xi)$,
$\widetilde{\mathcal D}_\lambda(\xi)=\int_{\lambda W}e(x\cdot\xi)\,dx=\lambda^2\widehat{\chi_W}(-\lambda\xi)$, $\widehat f(\eta)=\int f(x)e(-x\cdot\eta)\,dx$,
$L_\lambda=\int_Q|\mathcal D_\lambda|$, $\widetilde L_\lambda=\int_Q|\widetilde{\mathcal D}_\lambda|$. $h=h_W$ is the support function, $h(\eta)=\max_{x\in W}x\cdot\eta$.

## 0. Results

**Answer to (P): NO.** The upper inequality fails with every absolute $C$: for every $C$ there is an ellipse $E$ centred at $0$ (axis-parallel)
with $\lim_{\lambda\to\infty}L_\lambda(E)/\widetilde L_\lambda(E)>C$ (Corollary C). **[proved, §3–4]** The lower inequality holds with $c=1-o(1)$
for $C^\infty$ convex domains of positive curvature (Theorem E), for every convex $W$ whose boundary is a finite union of segments and $C^\infty$
arcs of positive curvature with at least one arc (Theorem G), and, conditionally, for convex polygons (Theorem A); for general convex $W$ it is open (§7).

| | statement | tag |
|---|---|---|
| A | convex polygon, $s$ sides, $d$ side directions, $s_{\rm irr}$ sides of irrational slope: $(1-o(1))\widetilde L_\lambda\le L_\lambda\le\widetilde L_\lambda+\frac{4s_{\rm irr}}{\pi^3}\log^2\lambda+O_W(\log\lambda)\le(1+\frac{2s_{\rm irr}}d+o(1))\widetilde L_\lambda\le(5+o(1))\widetilde L_\lambda$ | [conditional on Lemmas 1, 2′, 7′, 10 (with fix F1) and Prop. 12(a) of `targets/polygon-lebesgue/`] §2 |
| B | centred ellipse $E$ (any orientation), $A(\eta)=\frac{\lvert E\rvert}{\pi^2}h(\eta)^{-3/2}$: $\lambda^{-1/2}\widetilde L_\lambda\to\widetilde\Lambda=\frac2\pi\int_QA$, $\lambda^{-1/2}L_\lambda\to\Lambda=\int_Q\mathbb E\lvert\sum_{n\in\mathbb Z^2}A(\xi+n)\cos2\pi\theta_n\rvert d\xi$; $\Lambda>\widetilde\Lambda$; $\frac1{\sqrt6}\mathcal S\le\Lambda\le\frac1{\sqrt2}\mathcal S$, $\mathcal S=\int_Q(\sum_nA(\xi+n)^2)^{1/2}$ | [proved] §3 |
| C | $E_{a,b}=\{x_1^2/a^2+x_2^2/b^2\le1\}$, $a\ge b$: $\max\{1,\,0.0864\log\frac a{2b}\}\le\lim_\lambda L_\lambda/\widetilde L_\lambda\le3.12+0.434\log^+\frac a{2b}$ | [proved] §4 |
| D | every centred ellipse, semi-axes $a\ge b$: $1<\lim L_\lambda/\widetilde L_\lambda\le1.12+0.60\sqrt{a/b}$; if the minor axis has badly approximable slope, $\lim L_\lambda/\widetilde L_\lambda\ge c_v(a/b)^{1/4}$ | [proved] §5 |
| E | $W$ convex, $\partial W\in C^\infty$, curvature $>0$, radii of curvature in $[\rho_{\min},\rho_{\max}]$: $\liminf L_\lambda/\widetilde L_\lambda\ge1$, $\limsup L_\lambda/\widetilde L_\lambda\le1+(\rho_{\max}/(\pi\rho_{\min}))^{1/2}$ | [proved, using the classical asymptotics (F4)] §6 |
| F | every bounded measurable $W$, every $\lambda$: $\widetilde L_\lambda(W)\le\int_{[0,1)^2}L(\lambda W-\tau)\,d\tau$ | [proved] §7 |
| G | $W\in\mathcal K$: $\partial W$ = finitely many segments and $C^\infty$ arcs of curvature $>0$, at least one arc (corners allowed): $\widetilde L_\lambda\asymp_W\lambda^{1/2}$, $\liminf L_\lambda/\widetilde L_\lambda\ge1$ | [proved, using (F4) locally] §6A |

So the ratio $L_\lambda/\widetilde L_\lambda$ is controlled by the shape (curvature pinching, eccentricity) and by the arithmetic of the
orientation, not by an absolute constant: $\asymp1+\log\frac ab$ for axis-parallel ellipses, $\gtrsim(a/b)^{1/4}$ for badly approximable
orientations. Numerics (§8) confirm the limit formulas of Theorem B to about $0.5\%$, for axis-parallel ellipses and at an irrational
orientation. **[numerical]**

## 1. Cited facts (with hypotheses)

- **(F1) Poisson summation.** For $g\in C_c^\infty(\mathbb R^2)$ and $\xi\in\mathbb R^2$: $\sum_{k\in\mathbb Z^2}g(k)e(k\cdot\xi)=\sum_{n\in\mathbb Z^2}\widehat g(n-\xi)$, both sides absolutely convergent.
- **(F2) Bessel function** [Watson, *Bessel functions*, §7.21; Stein–Weiss, Ch. IV]. There is an absolute $C_J$ with: for $z\ge1$,
  $J_1(z)=\sqrt{2/(\pi z)}\,\big(\cos(z-\frac{3\pi}4)+r(z)\big)$, $|r(z)|\le C_J/z$; for $z>0$, $|J_1(z)|\le\min(z/2,\,C_Jz^{-1/2})$.
- **(F3) Ellipses.** If $E=\{x:x^{T}Mx\le1\}$, $M$ positive definite, then $h_E(\eta)=(\eta^TM^{-1}\eta)^{1/2}$ and
  $\widehat{\chi_E}(\eta)=\frac{|E|}{\pi}\,\frac{J_1(2\pi h_E(\eta))}{h_E(\eta)}$ (from $\widehat{\chi_B}(\eta)=J_1(2\pi|\eta|)/|\eta|$ for the unit disc $B$ and $E=M^{-1/2}B$).
- **(F4) Smooth convex domains** [Hlawka 1950; Herz, Ann. of Math. 75 (1962); Stein, *Harmonic Analysis* (1993), Ch. VIII §3]. Let $W$ be
  compact convex with $C^\infty$ boundary of positive curvature, $x(\omega)\in\partial W$ the point with outer normal $\omega\in S^1$, $\rho(\omega)$ the radius of
  curvature there. Then uniformly in $\omega$, for $r\ge1$:
  $\widehat{\chi_W}(r\omega)=\frac{r^{-3/2}}{2\pi}\big[\rho(\omega)^{1/2}e(\frac38-rh(\omega))-\rho(-\omega)^{1/2}e(\frac18+rh(-\omega))\big]+O_W(r^{-5/2})$, and $|\widehat{\chi_W}(\zeta)|\le C_W(1+|\zeta|)^{-3/2}$.
  (Derivation: $\widehat{\chi_W}(r\omega)=-\frac1{2\pi ir}\int_{\partial W}e(-rx\cdot\omega)\,\omega\cdot n\,d\sigma$ and stationary phase at $x(\pm\omega)$. Normalisation checked:
  for the unit disc the bracket is $2\cos(2\pi r-\frac{3\pi}4)$, giving $J_1(2\pi r)/r$ via (F2).) Also $h\in C^\infty(\mathbb R^2\setminus0)$, $\nabla h(\eta)=x(\eta/|\eta|)$,
  $D^2h(\eta)=\frac{\rho(\eta/|\eta|)}{|\eta|}\tau_\eta\otimes\tau_\eta$ with $\tau_\eta\perp\eta$ a unit vector, and $x:S^1\to\partial W$ is a bijection.
- **(F5) Van der Corput, second-derivative test** [Titchmarsh, *Theory of the Riemann zeta-function*, Thm. 5.9]. If $f$ is real, $C^2$ on $[\alpha,\beta]$
  and $r\le|f''|\le\kappa r$ there ($r>0$, $\kappa\ge1$), then $|\sum_{\alpha<m\le\beta}e(f(m))|\le C_0(\kappa(\beta-\alpha)r^{1/2}+r^{-1/2})$, $C_0$ absolute.
- **(F6) Erdős–Turán** [Kuipers–Niederreiter, Ch. 2, Thm. 2.5]. For reals $x_1,\dots,x_M$, an interval $I\subset[0,1)$ and $H\in\mathbb N$:
  $|\#\{m:\{x_m\}\in I\}-M|I||\le\frac{6M}{H+1}+\frac4\pi\sum_{h=1}^H\frac1h|\sum_me(hx_m)|$.
- **(F7) Real-analytic functions.** A real-analytic function on a connected open set that vanishes on a set of positive measure vanishes identically.

## 2. Theorem A: convex polygons [conditional on the polygon-lebesgue lemmas named below]

Setting and notation of `targets/polygon-lebesgue/constructor_A.md` §9.3: for a non-vertical side $\Gamma$ (slope $\alpha_\Gamma$, intercept $\nu_\Gamma$,
$x$-range $[a_\Gamma,b_\Gamma]$, sign $\varepsilon(\Gamma)$), $f_{\Gamma,\lambda}(t)=\sum_{a_\Gamma\lambda\le m\le b_\Gamma\lambda}\{\alpha_\Gamma m+\lambda\nu_\Gamma\}e(mt)$; $\mathcal G_\alpha$, $\mathcal M_\alpha$ as there.
Used results (statuses from `targets/polygon-lebesgue/AUDIT.md`): Lemma 1 (exact formula, $|w_k|=\frac1{2q|\sin(\pi k/q)|}$; VERIFIED),
Lemma 2′ (hostile-VALID), Lemma 7′ (= [NP] Prop. 2 I, with tail bound; hostile-VALID), Lemma 10 (decomposition
$\mathcal D_\lambda=\widetilde{\mathcal D}_\lambda-g_\lambda+R_\lambda$, $g_\lambda=\sum_\Gamma\varepsilon(\Gamma)e(\lambda\nu_\Gamma s)f_{\Gamma,\lambda}(t+\alpha_\Gamma s)$, $\iint_Q|R_\lambda|\le C_W\log\lambda$; VALID WITH FIXES, fix F1 = real $\lambda$),
Proposition 12(a) ($L_\lambda=\widetilde L_\lambda+\iint_Q|g^{\rm irr}_\lambda|+O_W(\log\lambda\log\log\lambda)$, sum over sides of irrational slope; hostile-VALID with F1).

**Theorem A.** Let $W$ be a convex polygon with $0\in\operatorname{int}W$, with $s$ sides, $d$ distinct side directions and $s_{\rm irr}$ sides of
irrational slope. Then, as $\lambda\to\infty$ (real),
$$(1-o(1))\,\widetilde L_\lambda\ \le\ L_\lambda\ \le\ \widetilde L_\lambda+\frac{4s_{\rm irr}}{\pi^3}\log^2\lambda+O_W(\log\lambda)\ \le\ \Big(1+\frac{2s_{\rm irr}}d+o(1)\Big)\widetilde L_\lambda\ \le\ (5+o(1))\,\widetilde L_\lambda .$$
If no two sides are parallel the constant $5$ improves to $3$. The lower constant $1$ is optimal (all slopes rational: $L_\lambda/\widetilde L_\lambda\to1$).

*Step 1 (weights).* For $q\ge2$, $\sum_{k\in K_q}|w_k|\le\frac1\pi\log q+0.28$. Indeed $|w_k|=\frac1{2\pi|k|}+\frac1{2q}\big(\frac1{\sin(\pi|k|/q)}-\frac{q}{\pi|k|}\big)$ and
$x\mapsto\frac1{\sin\pi x}-\frac1{\pi x}$ is increasing on $(0,\frac12]$ with value $1-\frac2\pi$ at $\frac12$; so the sum is $\le\frac1\pi H_{\lfloor q/2\rfloor}+\frac{q-1}{2q}(1-\frac2\pi)\le\frac1\pi(1+\log\frac q2)+0.182$.

*Step 2 (one side).* Let $N=\#\{m\}-1\le C_W\lambda$, $\Lambda_N=\|\sum_{v=0}^Ne(v\cdot)\|_{L^1(\mathbb T)}=\frac4{\pi^2}\log N+O(1)$. The formula in the proof of
Theorem 1′ (polygon file §9.2) gives, for a rational slope $p/q$ and any shift, $\|f_{p/q}\|_1\le(1+\sum_{K_q}|w_k|)\Lambda_N$. For a rational
slope of $\Gamma$ this is $O_W(\log\lambda)$. For an irrational slope take $q=q_n\le B<q_{n+1}$ with $B=\max(|M_1|,|M_2|)\le C_W\lambda$ and use Lemma 2′:
$\|f_{\Gamma,\lambda}\|_1\le(\frac1\pi\log\lambda+O_W(1))(\frac4{\pi^2}\log\lambda+O_W(1))+C\log\lambda=\frac4{\pi^3}\log^2\lambda+O_W(\log\lambda)$.

*Step 3 (upper bound).* By Lemma 10 and translation invariance in $t$, $L_\lambda\le\widetilde L_\lambda+\sum_\Gamma\|f_{\Gamma,\lambda}\|_{L^1(\mathbb T)}+C_W\log\lambda\le\widetilde L_\lambda+\frac{4s_{\rm irr}}{\pi^3}\log^2\lambda+O_W(\log\lambda)$.

*Step 4 ($\mathcal M_\alpha\ge\frac4\pi$).* A convex polygon has at most two sides of a given direction. One side: $\mathcal M_\alpha=\frac4\pi$. Two sides
(different intercepts $\nu_1\ne\nu_2$): $\mathcal G_\alpha=\varepsilon_1e(\nu_1s)c_1(t)+\varepsilon_2e(\nu_2s)c_2(t)$, $c_i(t)=e(b_it)-e(a_it)$. $|\mathcal G_\alpha|$ is uniformly almost
periodic, so its Bohr mean may be computed as the iterated mean, first in $s$: $\lim_T\frac1{2T}\int_{-T}^T|\mathcal G_\alpha|ds=\int_0^1|\varepsilon_1c_1(t)+\varepsilon_2c_2(t)e(x)|dx\ge|c_1(t)|$
(subharmonicity), and the mean of $|c_1|=2|\sin\pi(b_1-a_1)t|$ is $\frac4\pi$. Hence $\sum_j\mathcal M_{\alpha_j}\ge\frac{4d}\pi$ and, by Lemma 7′,
$\widetilde L_\lambda\ge(1-o(1))\frac{2d}{\pi^3}\log^2\lambda$. With $s_{\rm irr}\le s\le2d$ this gives the upper chain.

*Step 5 (lower bound).* Proposition 12(a): $L_\lambda\ge\widetilde L_\lambda-O_W(\log\lambda\log\log\lambda)=(1-o(1))\widetilde L_\lambda$ since $\widetilde L_\lambda\gtrsim\log^2\lambda$. Optimality: if all
slopes are rational every $\|f_{\Gamma,\lambda}\|_1=O_W(\log\lambda)$, so $L_\lambda=\widetilde L_\lambda+O_W(\log\lambda)$. $\square$

Remark. The constants do not depend on the number of sides or on the slopes; convexity is used only through "at most two sides per
direction" ($s\le2d$). Theorem A makes explicit the absolute constants of [NP §6] (whose Prop. 2 is proved only in outline there).

## 3. Smoothing, non-stationary phase, and Theorem B (centred ellipses)

**Lemma S (smoothing).** Let $W$ be compact convex, $\partial W\in C^2$ with curvature in $[\kappa_-,\kappa_+]$, $\kappa_->0$. Fix $\varphi\in C_c^\infty(\mathbb R^2)$ even, $\varphi\ge0$,
$\int\varphi=1$, $\operatorname{supp}\varphi\subset\{|x|\le1\}$; for $0<\varepsilon\le\frac18$ put $\varphi_\varepsilon=\varepsilon^{-2}\varphi(\cdot/\varepsilon)$, $g=\chi_{\lambda W}*\varphi_\varepsilon$, $P_\lambda(\xi)=\sum_kg(k)e(k\cdot\xi)$. Then
(a) $P_\lambda(\xi)=\sum_{n\in\mathbb Z^2}\widetilde{\mathcal D}_\lambda(\xi+n)\,\widehat\varphi(\varepsilon(\xi+n))$ (absolutely convergent); (b) for $\lambda\ge1$,
$\|\mathcal D_\lambda-P_\lambda\|_{L^1(Q)}\le\|\mathcal D_\lambda-P_\lambda\|_{L^2(Q)}\le C_W(\varepsilon\lambda+\lambda^{2/3})^{1/2}$. Also $|\widehat\varphi|\le1$, $\widehat\varphi$ is real and even, $\widehat\varphi(\eta)\ge1-C_\varphi|\eta|^2$.

*Proof.* (a) $g\in C_c^\infty$, $\widehat g(\eta)=\widehat{\chi_{\lambda W}}(\eta)\widehat\varphi(\varepsilon\eta)$ and $\widehat{\chi_{\lambda W}}(\eta)=\widetilde{\mathcal D}_\lambda(-\eta)$; apply (F1), substitute $n\to-n$, use that $\widehat\varphi$ is even.
(b) Parseval: $\|\mathcal D_\lambda-P_\lambda\|_{L^2(Q)}^2=\sum_k|\chi_{\lambda W}(k)-g(k)|^2\le N_\varepsilon(\lambda):=\#\{k:\operatorname{dist}(k,\partial(\lambda W))<\varepsilon\}$, because $0\le g\le1$ and if
$\operatorname{dist}(k,\partial(\lambda W))\ge\varepsilon$ the disc $B(k,\varepsilon)$ lies in $\operatorname{int}\lambda W$ or in its complement, so $g(k)=\chi_{\lambda W}(k)$. Split $\partial W$ into four arcs by the
outer normal $(\cos\psi,\sin\psi)$: $\psi\in[\frac\pi4,\frac{3\pi}4]$, $[\frac{5\pi}4,\frac{7\pi}4]$ (graphs $y=F(x)$ with $|F'|\le1$, $|F''|=\kappa(1+F'^2)^{3/2}\in[\kappa_-,2^{3/2}\kappa_+]$) and two
arcs that are graphs over the $y$-axis. For the arc $\lambda\Gamma=\{y=f(x)\}$, $f(x)=\lambda F(x/\lambda)$ on $[\lambda x_-,\lambda x_+]$: if $\operatorname{dist}((m,n),\lambda\Gamma)<\varepsilon$ with nearest
point $(x_0,f(x_0))$, then either $m\in[\lambda x_-,\lambda x_+]$ and $|n-f(m)|<\varepsilon+|m-x_0|<2\varepsilon$, or $m$ is one of $\le2$ integers within $\varepsilon$ of $\lambda x_\pm$ (each with $\le1$
admissible $n$). As $2\varepsilon<\frac12$, the count is $\le2+\#\{m\in[\lambda x_-,\lambda x_+]:\|f(m)\|<2\varepsilon\}$. With $M\le\lambda\operatorname{diam}W+1$ integers $m$, (F6) applied to the two
intervals $[0,2\varepsilon)$, $(1-2\varepsilon,1)$ and (F5) applied to $\ell f$, $\ell\in\mathbb N$ ($r=\ell\kappa_-/\lambda$, $\kappa=2^{3/2}\kappa_+/\kappa_-$), give
$\#\{\cdot\}\le4\varepsilon M+\frac{12M}{H+1}+C\sum_{\ell\le H}\frac1\ell\,C_W\lambda^{1/2}(\ell^{1/2}+\ell^{-1/2})\le4\varepsilon M+C_W(\lambda H^{-1}+\lambda^{1/2}H^{1/2})$. Take $H=\lceil\lambda^{1/3}\rceil$ and sum over the
four arcs: $N_\varepsilon(\lambda)\le C_W(\varepsilon\lambda+\lambda^{2/3})$. The facts on $\widehat\varphi$: $\varphi\ge0$ even with $\int\varphi=1$ and compact support. $\square$

**Lemma U (non-stationary phase; equidistribution).** Let $K\subset\mathbb R^2$ be compact, $U\supset K$ open.
(a) If $\Phi\in C^2(U)$ is real and $|\{\xi\in K:\nabla\Phi(\xi)=0\}|=0$, then $\int_Kf\,e(\lambda\Phi)\to0$ ($\lambda\to\infty$) for every $f\in L^1(K)$.
(b) Let $\Phi_1,\dots,\Phi_N\in C^2(U)$ be real, $F\in C(K\times\mathbb T^N)$, $\widehat F(\xi,c)=\int_{\mathbb T^N}F(\xi,\theta)e(-c\cdot\theta)d\theta$, and $\mathcal C=\{c\in\mathbb Z^N:\widehat F(\cdot,c)\not\equiv0\}$. If
$\Phi_c=\sum_jc_j\Phi_j$ satisfies the hypothesis of (a) for every $c\in\mathcal C\setminus\{0\}$, then $\int_KF(\xi,\lambda\Phi_1(\xi),\dots,\lambda\Phi_N(\xi))\,d\xi\to\int_K\widehat F(\xi,0)\,d\xi$.

*Proof.* (a) Let $\delta>0$. $Z_t=\{\xi\in K:|\nabla\Phi|\le t\}$ decreases to a null set as $t\downarrow0$; fix $t$ with $\int_{Z_t}|f|<\delta$. $V=\{\xi\in U:|\nabla\Phi|>t/2\}$ is open and
contains $K\setminus Z_t$; pick $g\in C_c^\infty(V)$ with $\|f\mathbb 1_{K\setminus Z_t}-g\|_1<\delta$. With $X=g\nabla\Phi/(2\pi i|\nabla\Phi|^2)\in C^1_c(V)$,
$\int g\,e(\lambda\Phi)=\lambda^{-1}\int X\cdot\nabla e(\lambda\Phi)=-\lambda^{-1}\int(\operatorname{div}X)e(\lambda\Phi)=O(\lambda^{-1})$. Hence $\limsup|\int_Kfe(\lambda\Phi)|\le2\delta$.
(b) The Fejér means $F_R(\xi,\theta)=\sum_{|c|_\infty\le R}\prod_j(1-\frac{|c_j|}{R+1})\widehat F(\xi,c)e(c\cdot\theta)$ converge to $F$ uniformly on $K\times\mathbb T^N$ ($F$ is uniformly continuous)
and involve only $c\in\mathcal C$. By (a), $\int_KF_R(\xi,\lambda\Phi(\xi))d\xi\to\int_K\widehat F(\xi,0)d\xi$ for each $R$. $\square$

From now on in §3–5, $E=\{x^TMx\le1\}$ is an ellipse centred at $0$ with semi-axes $a\ge b$, major-axis direction $u$, minor-axis direction $v$,
$h(\eta)=(a^2(\eta\cdot u)^2+b^2(\eta\cdot v)^2)^{1/2}$, $|E|=\pi ab$, $A(\eta)=\frac{ab}\pi h(\eta)^{-3/2}$. Note $h(\eta)\ge b|\eta|$.

**Lemma B0.** $\widetilde{\mathcal D}_\lambda(\xi)=\frac{\lambda|E|}\pi\frac{J_1(2\pi\lambda h(\xi))}{h(\xi)}$ (real). For all $\xi\ne0$: $|\widetilde{\mathcal D}_\lambda(\xi)|\le\min(\lambda^2|E|,\,C_1|E|\lambda^{1/2}h(\xi)^{-3/2})$. If $\lambda h(\xi)\ge1$:
$\widetilde{\mathcal D}_\lambda(\xi)=\lambda^{1/2}A(\xi)\cos(2\pi\lambda h(\xi)-\frac{3\pi}4)+R_\lambda(\xi)$, $|R_\lambda(\xi)|\le C_2|E|\lambda^{-1/2}h(\xi)^{-5/2}$.

*Proof.* $\widetilde{\mathcal D}_\lambda(\xi)=\lambda^2\widehat{\chi_E}(-\lambda\xi)$, $h$ is even and 1-homogeneous; insert (F3) and (F2): $\frac{\lambda|E|}{\pi h}\sqrt{\frac2{\pi\cdot2\pi\lambda h}}=\lambda^{1/2}\frac{|E|}{\pi^2}h^{-3/2}$. $\square$

**Lemma B3 (non-degeneracy).** For finite $S\subset\mathbb Z^2$ and $c\in\mathbb Z^S\setminus\{0\}$, $\Phi_c(\xi)=\sum_{n\in S}c_nh(\xi+n)$ is real-analytic on
$\Omega=\mathbb R^2\setminus\{-n:c_n\ne0\}$ and $|\{\xi\in\Omega:\nabla\Phi_c(\xi)=0\}|=0$.

*Proof.* $h$ is the square root of a positive definite quadratic form, real-analytic off $0$. If the critical set had positive measure,
$|\nabla\Phi_c|^2$ would vanish identically on the connected set $\Omega$ (F7), so $\Phi_c$ would be constant on $\Omega$. Take $n_0$ with $c_{n_0}\ne0$. Near $-n_0$,
$c_{n_0}h(\xi+n_0)=\Phi_c(\xi)-\sum_{n\ne n_0}c_nh(\xi+n)$ on a punctured neighbourhood, and the right side is real-analytic on the full neighbourhood.
So $h$ would be $C^1$ near $0$; but $h(t\eta)=|t|h(\eta)$ with $h(\eta)>0$ is not differentiable at $t=0$. $\square$

**Theorem B.** (i) $\lambda^{-1/2}\widetilde L_\lambda(E)\to\widetilde\Lambda(E):=\frac2\pi\int_QA$.
(ii) $\lambda^{-1/2}L_\lambda(E)\to\Lambda(E):=\int_Q\mathbb E\big|\sum_{n\in\mathbb Z^2}A(\xi+n)\cos2\pi\theta_n\big|\,d\xi$, $\theta_n$ i.i.d. uniform on $[0,1)$ (for $\xi\notin\mathbb Z^2$ the series
converges in $L^2(d\theta)$ since $\sum_nA(\xi+n)^2<\infty$).
(iii) $\Lambda(E)>\widetilde\Lambda(E)$, and $\frac1{\sqrt6}\mathcal S(E)\le\Lambda(E)\le\frac1{\sqrt2}\mathcal S(E)$ with $\mathcal S(E)=\int_Q\big(\sum_nA(\xi+n)^2\big)^{1/2}d\xi$.
Hence $\lim_{\lambda\to\infty}L_\lambda/\widetilde L_\lambda=\Lambda/\widetilde\Lambda\in(1,\infty)$ exists. **[proved]**

*Proof.* Put $Q_\eta=\{\xi\in Q:h(\xi)\ge\eta\}$ ($0<\eta<b/2$). For $\xi\in Q$ and $n\ne0$, $|\xi+n|\ge\frac12$, so $h(\xi+n)\ge b/2$; hence $h(\xi+n)\ge\eta$ for all
$n\in\mathbb Z^2$, $\xi\in Q_\eta$. Small set: $\int_{Q\setminus Q_\eta}h^{-3/2}\le\int_{h<\eta}h^{-3/2}=\frac1{ab}\int_{|\zeta|<\eta}|\zeta|^{-3/2}d\zeta=\frac{4\pi\eta^{1/2}}{ab}$.

(i) By Lemma B0, $\int_{Q\setminus Q_\eta}|\widetilde{\mathcal D}_\lambda|\le C_1|E|\lambda^{1/2}\frac{4\pi\eta^{1/2}}{ab}$, and for $\lambda\ge1/\eta$, uniformly on $Q_\eta$,
$\lambda^{-1/2}|\widetilde{\mathcal D}_\lambda(\xi)|=A(\xi)|\cos(2\pi\lambda h(\xi)-\frac{3\pi}4)|+O_\eta(\lambda^{-1})$. Since $\nabla h(\xi)\cdot\xi=h(\xi)>0$, Lemma U(b) ($N=1$, $F=A(\xi)|\cos(2\pi\theta-\frac{3\pi}4)|$) gives
$\int_{Q_\eta}\to\frac2\pi\int_{Q_\eta}A$. Let $\eta\to0$.

(ii) Fix $\varepsilon\in(0,\frac18]$, $N_0\ge2$, $\eta$, and $P_\lambda$ from Lemma S. *Truncation:* for $|n|>N_0$, $\xi\in Q$: $|\xi+n|\ge|n|/2$ and
$|\widetilde{\mathcal D}_\lambda(\xi+n)|\le C_1|E|\lambda^{1/2}(b|n|/2)^{-3/2}$, so $\sum_{|n|>N_0}|\widetilde{\mathcal D}_\lambda(\xi+n)\widehat\varphi(\varepsilon(\xi+n))|\le\lambda^{1/2}\tau(N_0)$ with
$\tau(N_0)=C_E\sum_{|n|>N_0}|n|^{-3/2}\sup_{|y|\ge|n|/2}|\widehat\varphi(\varepsilon y)|\to0$ ($N_0\to\infty$, $\varepsilon$ fixed). *Expansion:* for $\lambda\ge1/\eta$ and $\xi\in Q_\eta$, by Lemma B0,
$$\lambda^{-1/2}P_\lambda(\xi)=\sum_{|n|\le N_0}A(\xi+n)\widehat\varphi(\varepsilon(\xi+n))\cos\big(2\pi\lambda h(\xi+n)-\tfrac{3\pi}4\big)+O(\tau(N_0))+O_{\varepsilon,\eta}(\lambda^{-1}),$$
the last term because $\sum_n h(\xi+n)^{-5/2}|\widehat\varphi(\varepsilon(\xi+n))|\le C_{\varepsilon,\eta}$. *Equidistribution:* with $S=\{|n|\le N_0\}$, $\Phi_n(\xi)=h(\xi+n)$ (real-analytic near $Q_\eta$) and
$F(\xi,\theta)=|\sum_{n\in S}A(\xi+n)\widehat\varphi(\varepsilon(\xi+n))\cos(2\pi\theta_n-\frac{3\pi}4)|$, Lemmas U(b) and B3 give
$\int_{Q_\eta}F(\xi,\lambda\Phi(\xi))d\xi\to I(\varepsilon,\eta,N_0):=\int_{Q_\eta}\mathbb E|\sum_{n\in S}A(\xi+n)\widehat\varphi(\varepsilon(\xi+n))\cos2\pi\theta_n|\,d\xi$ (the law of $\theta$ is shift invariant).
*Combination:* $\big|\lambda^{-1/2}\int_{Q_\eta}|\mathcal D_\lambda|-\int_{Q_\eta}F(\xi,\lambda\Phi)\big|\le\lambda^{-1/2}\|\mathcal D_\lambda-P_\lambda\|_{L^1(Q)}+\tau(N_0)+O(\lambda^{-1})$, and by Lemma S(b) the first term
has $\limsup\le(C_E\varepsilon)^{1/2}$. On $Q\setminus Q_\eta$: $|P_\lambda(\xi)|\le|\widetilde{\mathcal D}_\lambda(\xi)|+\sum_{n\ne0}|\widetilde{\mathcal D}_\lambda(\xi+n)\widehat\varphi(\cdot)|\le C_1|E|\lambda^{1/2}h(\xi)^{-3/2}+C_{E,\varepsilon}\lambda^{1/2}$, so
$\lambda^{-1/2}\int_{Q\setminus Q_\eta}|\mathcal D_\lambda|\le(C_E\varepsilon)^{1/2}+o(1)+C_E\eta^{1/2}+C_{E,\varepsilon}|Q\setminus Q_\eta|$. *Limits of the model:* for $\xi\notin\mathbb Z^2$,
$|\mathbb E|X_1|-\mathbb E|X_2||\le(\mathbb E|X_1-X_2|^2)^{1/2}$ and $\mathbb E|\sum a_n\cos2\pi\theta_n|^2=\frac12\sum a_n^2$; hence $I(\varepsilon,\eta,N_0)\to I(\varepsilon)=\int_Q\mathbb E|\sum_nA(\xi+n)\widehat\varphi(\varepsilon(\xi+n))\cos2\pi\theta_n|$
as $N_0\to\infty,\eta\to0$, and $I(\varepsilon)\to\Lambda(E)$ as $\varepsilon\to0$ (dominated convergence, $|\widehat\varphi|\le1$, $\widehat\varphi(\varepsilon y)\to1$, dominating function
$(\frac12\sum_nA(\xi+n)^2)^{1/2}\le A(\xi)+C_E$, integrable on $Q$). Choosing $\varepsilon$, then $N_0$, then $\eta$ gives $\limsup_\lambda|\lambda^{-1/2}L_\lambda-\Lambda(E)|\le\delta$ for every $\delta>0$.

(iii) Let $X=\sum_na_n\cos2\pi\theta_n$, $a_n=A(\xi+n)$, $\xi\in Q\setminus\{0\}$. Conditional Jensen given $\theta_0$: $\mathbb E|X|\ge\mathbb E|a_0\cos2\pi\theta_0|=\frac2\pi a_0$, so $\Lambda\ge\widetilde\Lambda$.
Strict: $Y=X-a_0\cos2\pi\theta_0$ is symmetric, independent of $\theta_0$, and $P(Y>t)>0$ for every $t$ (as $\sum_{n\ne0}a_n=\infty$, choose a finite $S$ with $\sum_Sa_n>t$;
then $P(\cos2\pi\theta_n\approx1\ \forall n\in S,\ \sum_{n\notin S\cup\{0\}}a_n\cos2\pi\theta_n\ge0)>0$). Hence for every real $c$, $\mathbb E|c+Y|=\mathbb E\frac{|c+Y|+|c-Y|}2\ge\mathbb E\max(|c|,|Y|)>|c|$;
apply this with $c=a_0\cos2\pi\theta_0$ and integrate over $\theta_0$ and $\xi$.
Moments: $\mathbb EX^2=\frac12\sum a_n^2=:\sigma^2$, $\mathbb EX^4=\frac34(\sum a_n^2)^2-\frac38\sum a_n^4\le3\sigma^4$ (finite sums; infinite sums by Fatou). Hölder
$\mathbb EX^2\le(\mathbb E|X|)^{2/3}(\mathbb EX^4)^{1/3}$ gives $\mathbb E|X|\ge\sigma^3/(3\sigma^4)^{1/2}=\sigma/\sqrt3$, and $\mathbb E|X|\le\sigma$. $\square$

## 4. Corollary C: axis-parallel ellipses; (P+) fails [proved]

Here $u=(1,0)$, $v=(0,1)$, $h(\eta)=(a^2\eta_1^2+b^2\eta_2^2)^{1/2}$. Elementary lemma: if $f\ge0$ is even, integrable and non-increasing on $[0,\infty)$, then for
every $y_0$, $\int_{\mathbb R}f-f(0)\le\sum_{j\in\mathbb Z}f(y_0+j)\le\int_{\mathbb R}f+f(0)$ (compare each term with the integral over the adjacent unit interval on the side away from $0$;
the unit interval containing $0$ between two consecutive points is missed (lower bound) or bounded by $f(0)$ plus the smaller endpoint value (upper
bound)). For $f(y)=(\alpha^2+b^2y^2)^{-3/2}$: $\int f=\frac2{b\alpha^2}$, $f(0)=\alpha^{-3}$.

**Corollary C.** For $a\ge b$: $\ \max\{1,\ 0.0864\log\frac a{2b}\}\le\lim_\lambda\frac{L_\lambda(E_{a,b})}{\widetilde L_\lambda(E_{a,b})}\le3.12+0.434\log^+\frac a{2b}$.
In particular, for every $C$ the axis-parallel ellipse with $a/b>2e^{C/0.0864}$ violates $L_\lambda\le C\widetilde L_\lambda$ for all large $\lambda$: (P+) fails. **[proved]**

*Proof.* *$\widetilde\Lambda$.* Substituting $\zeta=(a\xi_1,b\xi_2)$: $\widetilde\Lambda=\frac2{\pi^2}\int_{R_{a,b}}|\zeta|^{-3/2}d\zeta$, $R_{a,b}=[-\frac a2,\frac a2]\times[-\frac b2,\frac b2]$. Upper:
$\int_{R_{a,b}}\le\int_{|\zeta_2|\le b/2}\int_{\mathbb R}(\zeta_1^2+\zeta_2^2)^{-3/4}=B(\frac12,\frac14)\int_{-b/2}^{b/2}|\zeta_2|^{-1/2}=2\sqrt{2b}\,B(\frac12,\frac14)$, $B(\frac12,\frac14)=5.2441$; so $\widetilde\Lambda\le3.0057\sqrt b$. Lower:
$R_{a,b}\supset\{|\zeta|\le\frac b2\}$, $\int_{|\zeta|\le b/2}|\zeta|^{-3/2}=2\sqrt2\pi\sqrt b$; so $\widetilde\Lambda\ge1.8006\sqrt b$ (this lower bound holds for every orientation, §5).
*Lower bound for $\mathcal S$.* For $\frac ba\le|\xi_1|\le\frac12$, using only $n=(0,j)$ and $\alpha=a|\xi_1|\ge b$:
$\sum_nA(\xi+n)^2\ge\frac{a^2b^2}{\pi^2}\big(\frac2{b\alpha^2}-\frac1{\alpha^3}\big)\ge\frac{a^2b^2}{\pi^2b\alpha^2}=\frac b{\pi^2\xi_1^2}$. Hence, for $a\ge2b$, $\mathcal S\ge\int_{b/a\le|\xi_1|\le1/2}\frac{\sqrt b}{\pi|\xi_1|}d\xi_1=\frac{2\sqrt b}\pi\log\frac a{2b}$
and $\Lambda\ge\frac{\mathcal S}{\sqrt6}\ge0.2599\sqrt b\log\frac a{2b}$; divided by $\widetilde\Lambda\le3.0057\sqrt b$: $\ge0.0864\log\frac a{2b}$. With Theorem B(iii) ($>1$) this is the lower bound.
*Upper bound.* $\mathcal S\le\int_QA+\int_Q(\sum_{n\ne0}A(\xi+n)^2)^{1/2}$ and $\int_QA=\frac\pi2\widetilde\Lambda$. For $\xi\in Q$: terms with $n_1\ne0$ have $\alpha=a|\xi_1+n_1|\ge a|n_1|/2$, so
$\sum_j\le\frac8{ba^2n_1^2}+\frac8{a^3|n_1|^3}\le\frac{16}{ba^2n_1^2}$, total $\le\frac{a^2b^2}{\pi^2}\cdot\frac{32\zeta(2)}{ba^2}=\frac{16b}3$. Terms with $n_1=0$, $j\ne0$: $\le\frac{a^2b^2}{\pi^2}\min\{\frac{16\zeta(3)}{b^3},\frac2{ba^2\xi_1^2}+\frac1{a^3|\xi_1|^3}\}$,
i.e. $\le1.949\frac{a^2}b$ always and $\le\frac{3b}{\pi^2\xi_1^2}$ if $|\xi_1|\ge\frac ba$. Integrating the square roots: $\int_Q(\sum_{n\ne0}A^2)^{1/2}\le\sqrt b\,(2.309+2.792+1.103\log^+\frac a{2b})$.
So $\Lambda\le\frac1{\sqrt2}(\frac\pi2\widetilde\Lambda+\sqrt b(5.101+1.103\log^+\frac a{2b}))$ and, with $\widetilde\Lambda\ge1.8006\sqrt b$, $\Lambda/\widetilde\Lambda\le1.111+2.003+0.434\log^+\frac a{2b}$. $\square$

Remark (expected true slope; not proved). In the region $|\xi_1|\gg b/a$ the largest amplitude is small compared with the total
($\max_nA^2/\sum_nA^2\lesssim\frac b{a|\xi_1|}$) and $\sum_nA(\xi+n)^2\approx\frac{2b}{\sin^2\pi\xi_1}$, so a quantitative central limit theorem should give
$\Lambda=\sqrt b\,(\frac{2\sqrt2}{\pi^{3/2}}\log\frac ab+O(1))$, i.e. $\lim L/\widetilde L\approx0.169\log\frac ab$. The numerics agree: $L/\sqrt Y\approx2.00+0.511\log\frac ab$, and $\frac{2\sqrt2}{\pi^{3/2}}=0.508$. **[numerical]**

## 5. Proposition D: all centred ellipses; dependence on the orientation [proved]

**Proposition D.** Let $E$ be a centred ellipse with semi-axes $a\ge b$. (a) $1<\lim_\lambda L_\lambda/\widetilde L_\lambda\le1.12+0.60\sqrt{a/b}$.
(b) If the minor-axis direction $v=(v_1,v_2)$ has $v_1\ne0$ and $\beta=v_2/v_1$ badly approximable, $\|q\beta\|\ge\gamma/q$ for all $q\in\mathbb N$, then
$\lim_\lambda L_\lambda/\widetilde L_\lambda\ge c_v(a/b)^{1/4}$ whenever $(a/b)^{1/2}\ge\max(4/|v_1|,1)$, with $c_v=\big(28\,(2C_v+2)^{3/2}\big)^{-1}$, $C_v=\frac3{\gamma|v_1|}$.

*Proof.* Let $T\xi=(a\,\xi\cdot u,\,b\,\xi\cdot v)$, so $h(\xi)=|T\xi|$, $\det T=ab$, and $\widetilde\Lambda=\frac2{\pi^2}\int_{T(Q)}|\zeta|^{-3/2}d\zeta$. Since the smallest singular value of $T$ is
$b$, $|T^{-1}\zeta|_\infty\le|\zeta|/b$, so $T(Q)\supset\{|\zeta|\le b/2\}$ and $\widetilde\Lambda\ge1.8006\sqrt b$. Since $|\xi\cdot v|\le|v|_1/2\le2^{-1/2}$ on $Q$, $T(Q)\subset\{|\zeta_2|\le b/\sqrt2\}$ and
$\widetilde\Lambda\le\frac2{\pi^2}4(b/\sqrt2)^{1/2}B(\frac12,\frac14)=3.575\sqrt b$.
(a) $\mathcal S\le\int_QA+(\int_Q\sum_{n\ne0}A(\xi+n)^2)^{1/2}=\frac\pi2\widetilde\Lambda+(\int_{\mathbb R^2\setminus Q}A^2)^{1/2}$ (Cauchy–Schwarz, $|Q|=1$). In the coordinates
$(\eta\cdot u,\eta\cdot v)$, $\{|\eta|\ge\frac12\}\subset\{|\eta\cdot u|\ge\frac1{2\sqrt2}\}\cup\{|\eta\cdot v|\ge\frac1{2\sqrt2}\}$, and $\int_{|y_1|\ge c}\int_{\mathbb R}(a^2y_1^2+b^2y_2^2)^{-3/2}=\frac4{ba^2c}$ (similarly with $a,b$
exchanged), so $\int_{\mathbb R^2\setminus Q}h^{-3}\le8\sqrt2(\frac1{ba^2}+\frac1{ab^2})\le\frac{16\sqrt2}{ab^2}$ and $\int_{\mathbb R^2\setminus Q}A^2\le\frac{16\sqrt2a}{\pi^2}$. Thus
$\Lambda\le\frac1{\sqrt2}(\frac\pi2\widetilde\Lambda+1.514\sqrt a)$ and $\Lambda/\widetilde\Lambda\le1.111+0.595\sqrt{a/b}$. Strictness of the lower bound: Theorem B(iii).
(b) *Dispersion.* For $J\ge1$ and any block of $J$ consecutive integers $j$, the points $j\beta$ are $\frac3{2\gamma J}$-dense mod 1: take $q_k\le J<q_{k+1}$ (convergents);
for $j=j_0+i$, $1\le i\le q_k$, $j\beta=j_0\beta+ip_k/q_k+i\gamma_k$ with $|i\gamma_k|<1/q_{k+1}$, and $\{ip_k/q_k\}$ runs over $\frac1{q_k}\mathbb Z/\mathbb Z$; so every point is within
$\frac1{2q_k}+\frac1{q_{k+1}}\le\frac3{2q_k}$, and $q_k>\gamma q_{k+1}>\gamma J$ because $\gamma/q_k\le\|q_k\beta\|<1/q_{k+1}$. *Consequence:* for $R\ge4/|v_1|$ and every $\xi\in\mathbb R^2$ there are
$n\in\mathbb Z^2$, $t\in[R,2R]$ with $|\xi+n-t\sigma v|\le C_v/R$, $\sigma=\operatorname{sgn}v_1$ (follow the line $t\sigma v$; it meets $\{x_1\in\mathbb Z\}$ at heights $j\beta$ (mod 1), at least $\lfloor R|v_1|\rfloor-1\ge R|v_1|/2$
consecutive $j$ with $t\in[R,2R]$; move along the line by less than $1/|v_1|$ to match $x_1$). *Amplitude:* take $R=(a/b)^{1/2}$ and $\zeta=\xi+n$: $|\zeta\cdot u|\le C_v/R$,
$|\zeta\cdot v|\le2R+C_v/R$, so $h(\zeta)\le C_v\sqrt{ab}+2\sqrt{ab}+C_vb^{3/2}a^{-1/2}\le(2C_v+2)\sqrt{ab}$ and $A(\zeta)\ge(ab)^{1/4}/(\pi(2C_v+2)^{3/2})$ for every $\xi\in Q$. Hence
$\Lambda\ge\mathcal S/\sqrt6\ge(ab)^{1/4}/(\sqrt6\pi(2C_v+2)^{3/2})$ and $\Lambda/\widetilde\Lambda\ge(a/b)^{1/4}/(3.575\sqrt6\pi(2C_v+2)^{3/2})$; $3.575\sqrt6\pi<28$. $\square$

So within centred ellipses the ratio is bounded in terms of $a/b$ alone, but its growth in $a/b$ ranges from logarithmic (rational orientation,
Corollary C) to at least $(a/b)^{1/4}$ (badly approximable orientation).

## 6. Theorem E: $C^\infty$ convex domains with positive curvature [proved, using (F4)]

**Theorem E.** Let $W$ be compact convex, $0\in\operatorname{int}W$, $\partial W\in C^\infty$ with curvature $>0$; radii of curvature in $[\rho_{\min},\rho_{\max}]$. Then
(a) $\liminf_\lambda\lambda^{-1/2}\widetilde L_\lambda\ge(2\rho_{\min})^{1/2}$ and $\limsup_\lambda\lambda^{-1/2}\widetilde L_\lambda<\infty$;
(b) $\liminf_\lambda\lambda^{-1/2}(L_\lambda-\widetilde L_\lambda)\ge0$, hence $\liminf L_\lambda/\widetilde L_\lambda\ge1$;
(c) $\limsup_\lambda\lambda^{-1/2}(L_\lambda-\widetilde L_\lambda)\le(2\rho_{\max}/\pi)^{1/2}$, hence $\limsup L_\lambda/\widetilde L_\lambda\le1+(\rho_{\max}/(\pi\rho_{\min}))^{1/2}$.

*Kernel.* From (F4) with $-\lambda\xi=r\omega$: for $\lambda|\xi|\ge1$, writing $\omega_\xi=\xi/|\xi|$,
$$\widetilde{\mathcal D}_\lambda(\xi)=\lambda^{1/2}M\big(\xi;\lambda h(\xi),\lambda h(-\xi)\big)+O_W(\lambda^{-1/2}|\xi|^{-5/2}),\qquad M(\xi;\theta_1,\theta_2)=c_+(\xi)e(\theta_1)+c_-(\xi)e(-\theta_2),$$
$c_+(\xi)=-\frac{\rho(\omega_\xi)^{1/2}e(1/8)}{2\pi|\xi|^{3/2}}$, $c_-(\xi)=\frac{\rho(-\omega_\xi)^{1/2}e(3/8)}{2\pi|\xi|^{3/2}}$; and $|\widetilde{\mathcal D}_\lambda(\xi)|\le C_W\lambda^{1/2}|\xi|^{-3/2}$. (For a centred ellipse this is Lemma B0, with
$\rho=a^2b^2h^{-3}$.) $|M|=|c_+e(\theta_1+\theta_2)+c_-|$ depends on $\theta_1+\theta_2$ only, and $w(\xi)=h(\xi)+h(-\xi)$ (the width) has $\nabla w(\xi)\cdot\xi=w(\xi)>0$.

*Proof of (a).* On $Q_\eta=\{\xi\in Q:|\xi|\ge\eta\}$, Lemma U(b) with the single phase $w$ gives $\lambda^{-1/2}\int_{Q_\eta}|\widetilde{\mathcal D}_\lambda|\to\int_{Q_\eta}\int_0^1|c_+e(\theta)+c_-|\,d\theta\,d\xi\ge\int_{Q_\eta}\max(|c_+|,|c_-|)$
(subharmonicity), and $\max(|c_+|,|c_-|)\ge\rho_{\min}^{1/2}/(2\pi|\xi|^{3/2})$; let $\eta\to0$ and use $\int_{|\xi|\le1/2}|\xi|^{-3/2}=2\sqrt2\pi$. The upper bound follows from $|\widetilde{\mathcal D}_\lambda|\le C_W\lambda^{1/2}|\xi|^{-3/2}$.

*Proof of (b).* Fix $\varepsilon,\eta,\delta>0$, $N_0$; $P_\lambda$, $\tau(N_0)$ as in §3 (Lemma S applies: curvature bounded above and below). Let
$\sigma(\xi)=\overline{\widetilde{\mathcal D}_\lambda(\xi)}/\max(|\widetilde{\mathcal D}_\lambda(\xi)|,\delta\lambda^{1/2})$ on $Q_\eta$ and $\sigma=0$ on $Q\setminus Q_\eta$; $|\sigma|\le1$. Then
$$L_\lambda\ge\Big|\int_Q\mathcal D_\lambda\sigma\Big|\ge\operatorname{Re}\int_{Q_\eta}\widetilde{\mathcal D}_\lambda(\xi)\widehat\varphi(\varepsilon\xi)\sigma\,d\xi-\sum_{0<|n|\le N_0}\Big|\int_{Q_\eta}T_n\sigma\Big|-\lambda^{1/2}\tau(N_0)-\|\mathcal D_\lambda-P_\lambda\|_{L^1(Q)},$$
$T_n(\xi)=\widetilde{\mathcal D}_\lambda(\xi+n)\widehat\varphi(\varepsilon(\xi+n))$. First term: $\widehat\varphi(\varepsilon\xi)\ge1-C\varepsilon^2$ and $|z|^2/\max(|z|,d)\ge|z|-d$, so it is $\ge(1-C\varepsilon^2)(\int_{Q_\eta}|\widetilde{\mathcal D}_\lambda|-\delta\lambda^{1/2})$.
Cross terms, $n\ne0$ fixed: on $Q_\eta$, $\lambda^{-1/2}T_n=\widehat\varphi(\varepsilon(\xi+n))M(\xi+n;\lambda h(\xi+n),\lambda h(-\xi-n))+O(\lambda^{-1})$ and, since $z\mapsto\bar z/\max(|z|,\delta)$ is
$\frac2\delta$-Lipschitz, $\sigma=G_\delta(\xi;\lambda h(\xi),\lambda h(-\xi))+O_{\eta,\delta}(\lambda^{-1})$ with $G_\delta=\overline M/\max(|M|,\delta)$ continuous on $Q_\eta\times\mathbb T^2$. So
$\lambda^{-1/2}\int_{Q_\eta}T_n\sigma=\int_{Q_\eta}F(\xi,\lambda\Phi(\xi))d\xi+o(1)$ with phases $\Phi=(h(\xi),h(-\xi),h(\xi+n),h(-\xi-n))$ and
$F=\widehat\varphi(\cdot)\,[c_+(\xi+n)e(\theta_3)+c_-(\xi+n)e(-\theta_4)]\,G_\delta(\xi;\theta_1,\theta_2)$. The frequencies of $F$ are $c=(k_1,k_2,1,0)$ and $(k_1,k_2,0,-1)$, $k\in\mathbb Z^2$, and
$\widehat F(\cdot,0)=0$. *Ray argument:* for such $c$, $\nabla\Phi_c(\xi)=k_1x(\omega_\xi)-k_2x(-\omega_\xi)+x(\pm\omega_{\xi+n})$ (sign $+$ for the first family, $-$ for the second). Along a ray
$\xi=r\omega$ ($r>0$, $\omega\not\parallel n$) the first two terms are constant, while $r\mapsto\omega_{r\omega+n}$ is injective (the point $r\omega+n$ runs along a line
missing $0$) and $x$ is injective; so $\nabla\Phi_c$ vanishes at most once on the ray, and the (closed) critical set is null (polar coordinates).
All phases are $C^\infty$ near $Q_\eta$, since $Q_\eta$ avoids $0$ and $-n$. Lemma U(b) gives $\lambda^{-1/2}\int_{Q_\eta}T_n\sigma\to0$. Collecting, with Lemma S(b) and
$\int_{Q\setminus Q_\eta}|\widetilde{\mathcal D}_\lambda|\le C_W\lambda^{1/2}\eta^{1/2}$:
$\liminf\lambda^{-1/2}(L_\lambda-\widetilde L_\lambda)\ge-[C\varepsilon^2\sup_\lambda\lambda^{-1/2}\widetilde L_\lambda+\delta+C_W\eta^{1/2}+\tau(N_0)+(C_W\varepsilon)^{1/2}]$; choose $\varepsilon$, then $N_0$, then $\eta,\delta$. With (a), (b) follows.

*Proof of (c).* $L_\lambda\le\|\mathcal D_\lambda-P_\lambda\|_1+\int_Q|T_0|+\lambda^{1/2}\tau(N_0)+\|\sum_{0<|n|\le N_0}T_n\|_{L^2(Q)}$ and $\int_Q|T_0|\le\widetilde L_\lambda$. For $n\ne0$ the kernel expansion holds on all
of $Q$ ($|\xi+n|\ge\frac12$). $\lambda^{-1}\int_QT_n\overline{T_m}$ is, up to $O(\lambda^{-1})$, a sum of four integrals $\int_Q\gamma(\xi)e(\lambda\Psi(\xi))d\xi$, $\Psi=\pm h(\pm(\xi+n))\pm h(\pm(\xi+m))$.
If $n\ne m$: $D^2\Psi=\pm\frac{\rho}{|\xi+n|}\tau_{\xi+n}^{\otimes2}\pm\frac{\rho}{|\xi+m|}\tau_{\xi+m}^{\otimes2}$ is non-singular off the line through $-n,-m$, so critical points are isolated there and
the critical set is null; these terms tend to $0$ (Lemma U(a)). If $n=m$ the phases are $0$ (coefficients $|c_+|^2,|c_-|^2$) and $\pm w(\xi+n)$ (non-degenerate). Hence
$\limsup\lambda^{-1}\|\sum_{0<|n|\le N_0}T_n\|_2^2\le\sum_{n\ne0}\int_Q(|c_+|^2+|c_-|^2)(\xi+n)\le\int_{|\zeta|\ge1/2}\frac{2\rho_{\max}}{4\pi^2|\zeta|^3}d\zeta=\frac{2\rho_{\max}}\pi$. Let $\varepsilon\to0$, $N_0\to\infty$; combine with (a). $\square$

Remarks. (1) Theorem E covers off-centre ellipses (where Theorem B's multi-phase formula does not apply: $h(\xi)-h(-\xi)=2x_0\cdot\xi$ is linear,
so the phases satisfy exact relations). (2) Combined with Corollary C: for $C^\infty$ positively curved domains (P) holds with constants depending
only on $\rho_{\max}/\rho_{\min}$, the lower constant can be taken $1-\varepsilon$, and no bound independent of $\rho_{\max}/\rho_{\min}$ exists. (3) The lower bound uses only
correlations between the $n=0$ term and one translate at a time, which is why the ray argument suffices; the exact limit (Theorem B) needs
joint equidistribution of all translates, which we have only for real-analytic $h$ (Lemma B3).

## 6A. Theorem G: boundaries made of segments and curved arcs [proved, using (F4) locally]

**Class $\mathcal K$.** $W$ compact convex, $0\in\operatorname{int}W$, $\partial W$ is the union of finitely many closed segments $S$ (length $\ell_S$, outer normal
$n_S$) and finitely many closed arcs, each $C^\infty$ up to its endpoints with curvature in $[\kappa_-,\kappa_+]\subset(0,\infty)$, at least one arc; corners are allowed.
$\Theta\subset S^1$ is the finite set of *transition directions*: the $n_S$ and the one-sided normals at the endpoints of all pieces. For $\delta'>0$,
$\Omega_{\delta'}=\{\omega\in S^1:\operatorname{dist}(\omega,\Theta\cup-\Theta)\ge\delta'\}$. For $\omega\in\Omega_{\delta'}$ the face $x(\omega)$ of $W$ in direction $\omega$ is a single point, either an interior point of an arc
(then $\rho(\omega)$ = radius of curvature there) or a corner with $\omega$ interior to its normal cone (then put $\rho(\omega)=0$); $h$ is $C^\infty$ near the cone over $\Omega_{\delta'}$, with $\nabla h(\eta)=x(\eta/|\eta|)$.
Examples: stadiums, circular segments, polygons with some corners rounded off by circular arcs.

**Lemma G1 (chord bound) [proved].** $W\subset\mathbb R^2$ compact convex, $\omega\in S^1$, $\ell_\omega(t)=$ length of $\{x\in W:x\cdot\omega=t\}$, $w(\omega)=h(\omega)+h(-\omega)$. For $r\ge2/w(\omega)$:
$|\widehat{\chi_W}(r\omega)|\le\frac3r\big[\ell_\omega(h(\omega)-\frac1r)+\ell_\omega(-h(-\omega)+\frac1r)\big]$.

*Proof.* $\widehat{\chi_W}(r\omega)=\int_\alpha^\beta f(t)e(-rt)\,dt$ with $f=\ell_\omega\ge0$ concave on $[\alpha,\beta]=[-h(-\omega),h(\omega)]$ (Brunn). Put $a=\alpha+\frac1r\le b=\beta-\frac1r$. For $t\in[\alpha,a]$,
concavity on $[t,\beta]$ gives $f(a)\ge\frac{\beta-a}{\beta-t}f(t)\ge(1-\frac1{r(\beta-\alpha)})f(t)\ge\frac12f(t)$; so $|\int_\alpha^a|\le\frac2rf(a)$, and likewise $|\int_b^\beta|\le\frac2rf(b)$. On $[a,b]$ integrate by parts:
boundary terms $\le\frac{f(a)+f(b)}{2\pi r}$, and $f'$ is monotone, so by the second mean value theorem $|\int_a^bf'e(-rt)dt|\le\frac{f'(a+)^++f'(b-)^-}{\pi r}$, where
$f'(a+)\le\frac{f(a)-f(\alpha)}{a-\alpha}\le rf(a)$ and $-f'(b-)\le rf(b)$. Total $\le(\frac2r+\frac1{2\pi r}+\frac1{2\pi^2r})(f(a)+f(b))$. $\square$ (Classical in this form; Podkorytov, Brandolini–Colzani–Travaglini.)

**Lemma G2 (caps; average decay) [proved].** Let $W\in\mathcal K$, $\rho_{\max}=1/\kappa_-$. For $\omega\in S^1$ and $0<\delta\le1$, with $\alpha_S(\omega)=\angle(n_S,\omega)$,
$$\ell_\omega(h(\omega)-\delta)\le2(\rho_{\max}+1)\delta^{1/2}+\sum_{S:\ \alpha_S(\omega)<\pi/2}\min\Big(\ell_S,\frac\delta{\sin\alpha_S(\omega)}\Big).$$
Consequently, for $T\ge2$ and every Borel $B\subset S^1$ (angular measure $|B|$): $\int_{|\eta|\le T,\ \eta/|\eta|\in B}|\widehat{\chi_W}(\eta)|\,d\eta\le C_W(1+|B|T^{1/2}+\log^2T)$.

*Proof.* Let $[p,q]$ be the chord at depth $\delta$ and $F=[f_1,f_2]$ the top face ($f_1=f_2$ allowed); orient $e\perp\omega$ so that $(q-p)\cdot e\ge0$. Then
$|p-q|\le H(\gamma_1)+|F|+H(\gamma_2)$, where $\gamma_1$ ($p\to f_1$), $\gamma_2$ ($f_2\to q$) are the boundary arcs of the cap and $H$ is the forward motion in the direction $e$
(resp. $-e$ on $\gamma_1$). On $\gamma_2$, with arc length $s$ and tangent $\cos\theta\,e-\sin\theta\,\omega$, $\theta(s)$ is non-decreasing from $\theta(0+)\ge0$, the drop is
$\int\sin\theta\,ds=\delta$, and $H(\gamma_2)=\int_{\theta<\pi/2}\cos\theta\,ds$. Put $\theta^*=\delta^{1/2}$. Where $\theta\ge\theta^*$: $\cos\theta\le\sin\theta/\tan\theta^*$, total $\le\delta/\theta^*=\delta^{1/2}$.
The part with $\theta<\theta^*$ is an initial piece of $\gamma_2$ with total turning $\le\theta^*$: its arc pieces have length $\le\rho_{\max}\theta^*$; a segment $S$ in it has tangent
angle $\theta_S=\alpha_S(\omega)$ and drop $\ell_S\sin\theta_S\le\delta$, so contributes $\le\min(\ell_S,\delta/\sin\alpha_S(\omega))$. Same for $\gamma_1$; $F$, if a segment, is the term with $\alpha_S=0$.
Each segment occurs at most once. For the consequence, use $|\widehat{\chi_W}|\le|W|$ for $|\eta|\le r_0=\max(1,2/\min w)$ and Lemma G1 (with $-\omega$ for the second chord) beyond:
$\int_{r_0}^T\ell_{\pm\omega}(h(\pm\omega)-\frac1r)dr\le4(\rho_{\max}+1)T^{1/2}+\sum_SJ_S(\pm\omega)$, $J_S(\omega)=\int_1^T\min(\ell_S,\frac1{r\sin\alpha_S(\omega)})dr\le\min\big(\ell_ST,\frac{1+\log^+(\ell_ST)}{\sin\alpha_S(\omega)}\big)$,
and $\int_{S^1}J_S\le C(1+\log^+(\ell_ST))^2$. $\square$

In terms of $\widetilde{\mathcal D}_\lambda(\zeta)=\lambda^2\widehat{\chi_W}(-\lambda\zeta)$, i.e. $\int_E|\widetilde{\mathcal D}_\lambda|=\int_{-\lambda E}|\widehat{\chi_W}|$, Lemma G2 gives for $W\in\mathcal K$:
(G2.i) $\widetilde L_\lambda\le C_W\lambda^{1/2}$; (G2.ii) $\int_{\{\xi\in Q:\ \omega_\xi\in B\}}|\widetilde{\mathcal D}_\lambda|\le C_W(1+|B|\lambda^{1/2}+\log^2\lambda)$; (G2.iii) $\int_{|\xi|\le\eta}|\widetilde{\mathcal D}_\lambda|\le C_W(1+(\lambda\eta)^{1/2}+\log^2\lambda)$;
(G2.iv) $\int_{R\le|\zeta|\le2R}|\widetilde{\mathcal D}_\lambda|\le C_W(1+(\lambda R)^{1/2}+\log^2(\lambda R))$; (G2.v) $\int_{\{|\zeta|\le R,\ \omega_\zeta\in B\}}|\widetilde{\mathcal D}_\lambda|\le C_W(1+|B|(\lambda R)^{1/2}+\log^2(\lambda R))$.

**Lemma G3 (smoothing for $\mathcal K$; this is (M1)) [proved].** Let $W\in\mathcal K$, $g,P_\lambda$ as in Lemma S. There are $\varepsilon_0(W)>0$ and $C_W$ such that for
$0<\varepsilon\le\varepsilon_0$: $\|\mathcal D_\lambda-P_\lambda\|_{L^1(Q)}\le(C_W\varepsilon\lambda)^{1/2}+o_\varepsilon(\lambda^{1/2})$ as $\lambda\to\infty$.

*Proof.* $\mathcal D_\lambda-P_\lambda=\sum_kb_ke(k\cdot\xi)$, $b_k=\chi_{\lambda W}(k)-g(k)\in[-1,1]$, supported on $\{\operatorname{dist}(k,\partial\lambda W)<\varepsilon\}$ (proof of Lemma S(b)). For a segment $S$ on the line
$\{x\cdot n_S=h_S\}$ ($h_S=h(n_S)>0$) put $c_1=1+\max_S2\operatorname{diam}W/h_S$, and call $k$ *$S$-middle* if $|k\cdot n_S-\lambda h_S|<\varepsilon$ and the projection of $k$ on the line of $\lambda S$ is at distance
$\ge(c_1+1)\varepsilon$ from the endpoints of $\lambda S$. For $S$-middle $k$, $B(k,\varepsilon)\cap\lambda W=B(k,\varepsilon)\cap H_S$, $H_S=\{x\cdot n_S\le\lambda h_S\}$: "$\subset$" is clear, and "$\supset$" because
$\operatorname{conv}(\lambda S\cup\{0\})\subset\lambda W$ has, at depth $t\le2\varepsilon$ below the line, a cross-section whose endpoints have moved by at most $t\operatorname{diam}W/h_S\le c_1\varepsilon$ along the line.
Hence $b_k=\chi_{H_S}(k)-G_S(k\cdot n_S-\lambda h_S)$ depends only on $k\cdot n_S$.
*Rational $S$*, direction $v_S\in\mathbb Z^2$ primitive: the lattice lines parallel to $S$ are $|v_S|^{-1}$ apart, so for $\varepsilon<\frac12|v_S|^{-1}$ the $S$-middle points lie on one lattice line,
form a progression $k_0+jv_S$ ($0\le j\le J\le C_W\lambda$) with constant $b_k=b^*$, and contribute $\le|b^*|\int_0^1|\sum_{j\le J}e(jt)|dt\le\frac4{\pi^2}\log\lambda+O_W(1)$ in $L^1(Q)$ ($\xi\mapsto v_S\cdot\xi$
pushes Lebesgue measure on $\mathbb T^2$ to Lebesgue measure on $\mathbb T$).
All remaining support points ($R$) are: within $\varepsilon$ of an arc, at most $C_W(\varepsilon\lambda+\lambda^{2/3})$ of them (the count in the proof of Lemma S(b) is local to each arc);
within $\varepsilon$ of an *irrational* segment, written as a graph $y=\alpha x+\lambda\nu$ with $|\alpha|\le1$ (or with the axes exchanged): at most $\#\{m\in I:\|\alpha m-\lambda\nu\|<\sqrt2\varepsilon\}\le2\sqrt2\varepsilon|I|+o(\lambda)$
($|I|\le C_W\lambda$; Weyl, with the discrepancy uniform in the shift); or in one of the boxes of size $O(\varepsilon)$ at the ends of segments, $O(1)$ points.
So $\|\sum_Rb_ke(k\cdot\xi)\|_{L^1}\le(\#R)^{1/2}\le(C_W\varepsilon\lambda+o(\lambda))^{1/2}$. $\square$

**Lemma G4 (kernel on good directions) [proved, using the local stationary phase of (F4)].** For $W\in\mathcal K$, $\delta'>0$, $\omega\in\Omega_{\delta'}$, $r\ge1$:
$\widehat{\chi_W}(r\omega)=\frac{r^{-3/2}}{2\pi}\big[\rho(\omega)^{1/2}e(\frac38-rh(\omega))-\rho(-\omega)^{1/2}e(\frac18+rh(-\omega))\big]+O_{W,\delta'}(r^{-2})$.
Hence for $\omega_\zeta\in\Omega_{\delta'}$, $|\zeta|\ge\eta$: $\widetilde{\mathcal D}_\lambda(\zeta)=\lambda^{1/2}M(\zeta;\lambda h(\zeta),\lambda h(-\zeta))+O_{W,\delta',\eta}(1)$, with $M$, $c_\pm$ as in §6 ($c_\pm=0$ on corner directions).

*Proof.* $\widehat{\chi_W}(r\omega)=-\frac1{2\pi ir}\int_{\partial W}e(-rx\cdot\omega)\,\omega\cdot n\,d\sigma$. Take a partition of unity $\psi_++\psi_-+\psi_0=1$ on $\partial W$, $\psi_\pm$ smooth, supported in
arc windows of length $c(W,\delta')$ around $x(\pm\omega)$ when these are arc points ($\psi_\pm=0$ otherwise). On $\operatorname{supp}\psi_\pm$: one non-degenerate stationary point, contribution as in (F4)
with error $O(r^{-3/2})$ in the boundary integral (Stein, Ch. VIII §1.3, uniformly in $\omega$). On $\operatorname{supp}\psi_0$ every tangent satisfies $|\tau\cdot\omega|\ge c(W,\delta')>0$ (also at corners, since $\omega$ is
$\delta'$-inside the normal cone, and on segments since $\omega$ is $\delta'$-away from $\pm n_S$); one integration by parts on each piece gives endpoint terms $O(r^{-1}/c)$ and an integral
with piecewise bounded amplitude, $O(r^{-1})$. Divide by $r$. $\square$

**Lemma U′.** Lemma U(a), (b) remain true if the hypothesis on $\nabla\Phi$ (resp. $\nabla\Phi_c$) is required only on $\{f\ne0\}$ (resp. $\{\xi\in K:\widehat F(\xi,c)\ne0\}$): in the proof
replace $Z_t$ by $Z_t\cap\{f\ne0\}$.

**Theorem G.** For $W\in\mathcal K$: (a) $0<\liminf_\lambda\lambda^{-1/2}\widetilde L_\lambda\le\limsup_\lambda\lambda^{-1/2}\widetilde L_\lambda<\infty$; (b) $\liminf_\lambda\lambda^{-1/2}(L_\lambda-\widetilde L_\lambda)\ge0$.
Hence $\liminf_\lambda L_\lambda/\widetilde L_\lambda\ge1$. **[proved, using (F4) locally]**

*Proof.* (a) Upper: (G2.i). Lower: on $K=\{\xi\in Q:|\xi|\ge\eta,\ \omega_\xi\in\Omega_{\delta'}\}$, Lemma G4 and Lemma U(b) with the single phase $w=h(\xi)+h(-\xi)$ ($\nabla w\cdot\xi=w>0$) give
$\lambda^{-1/2}\int_K|\widetilde{\mathcal D}_\lambda|\to\int_K\int_0^1|c_+e(\theta)+c_-|\,d\theta\,d\xi\ge\int_K\max(|c_+|,|c_-|)$, which is $>0$ for small $\eta,\delta'$ because the normals of an arc fill an interval.
(b) Repeat the proof of Theorem E(b) with $\sigma=\overline{\widetilde{\mathcal D}_\lambda}/\max(|\widetilde{\mathcal D}_\lambda|,\delta\lambda^{1/2})$ on $K$ and $\sigma=0$ elsewhere, with these changes. *Smoothing:* Lemma G3 instead of Lemma S.
*Outside $K$:* $\int_{Q\setminus K}|\widetilde{\mathcal D}_\lambda|\le C_W((\eta^{1/2}+|S^1\setminus\Omega_{\delta'}|)\lambda^{1/2}+\log^2\lambda)$ by (G2.ii), (G2.iii), and $|S^1\setminus\Omega_{\delta'}|\le4\#\Theta\,\delta'$.
*Tail:* $\int_Q\sum_{|n|>N_0}|T_n|\le\int_{|\zeta|\ge N_0-1}|\widetilde{\mathcal D}_\lambda(\zeta)\widehat\varphi(\varepsilon\zeta)|d\zeta\le\lambda^{1/2}\tau(N_0)+O_\varepsilon(\log^2\lambda)$ by (G2.iv) on dyadic shells, with
$\tau(N_0)=C_W\sum_{j\ge0}(2^{j+1}N_0)^{1/2}\sup_{|y|\ge2^j(N_0-1)}|\widehat\varphi(\varepsilon y)|\to0$. *Cross terms* $0<|n|\le N_0$: on $K_n^{\rm bad}=\{\xi\in K:\omega_{\xi+n}\notin\Omega_{\delta'}\}$,
$\int|T_n\sigma|\le C_W(|S^1\setminus\Omega_{\delta'}|(\lambda(N_0+1))^{1/2}+\log^2\lambda)$ by (G2.v). On the compact set $K_n^{\rm good}=K\setminus K_n^{\rm bad}$ all four phases $h(\pm\xi),h(\pm(\xi+n))$ are
$C^\infty$, Lemma G4 gives the expansion of both $T_n$ and $\sigma$, and the frequencies are as in §6. The coefficient of $(k_1,k_2,1,0)$ contains $c_+(\xi+n)$, which vanishes
when $x(\omega_{\xi+n})$ is a corner; where it does not vanish, $x(\omega_{\xi+n})$ is an arc point, and on each ray $\xi=r\omega$ the map $r\mapsto x(\omega_{r\omega+n})$ is injective on such $r$
(injectivity of $x$ on arc directions), while $k_1x(\omega)-k_2x(-\omega)$ is constant. Same for $(k_1,k_2,0,-1)$ with $-\omega_{\xi+n}$. Lemma U′(b) gives $\lambda^{-1/2}\int_{K_n^{\rm good}}T_n\sigma\to0$.
Collecting: $\liminf\lambda^{-1/2}(L_\lambda-\widetilde L_\lambda)\ge-\big[C\varepsilon^2\sup_\lambda\lambda^{-1/2}\widetilde L_\lambda+\delta+C_W(\eta^{1/2}+\delta')+\tau(N_0)+C_WN_0^{5/2}\delta'+(C_W\varepsilon)^{1/2}\big]$.
Choose $\varepsilon$, then $N_0$, then $\delta'$, then $\eta,\delta$. With (a), the ratio statement follows. $\square$

So (P−) holds with $c=1-o(1)$ for every convex $W$ whose boundary consists of finitely many segments and $C^\infty$ arcs of positive curvature:
unconditionally if there is at least one arc (Theorem G), conditionally on the polygon-lebesgue lemmas for polygons (Theorem A). Among polygons the
constant $1$ is optimal (rational slopes, Theorem A); whether it is attained in the limit by some $W\in\mathcal K$ is open (all computed examples have ratio $\ge1.08$).

## 7. Averaging remark, what is not proved, smallest missing lemma

**Remark F (average over translates) [proved].** For bounded measurable $W$, $\lambda>0$, $\tau\in\mathbb R^2$ let $\mathcal D^{(\tau)}(\xi)=\sum_{k\in\mathbb Z^2\cap(\lambda W-\tau)}e(k\cdot\xi)$ and
$L(\lambda W-\tau)=\int_Q|\mathcal D^{(\tau)}|$. Then $\int_{[0,1)^2}e(\tau\cdot\xi)\mathcal D^{(\tau)}(\xi)\,d\tau=\sum_k\int_{[0,1)^2}\chi_{\lambda W}(k+\tau)e((k+\tau)\cdot\xi)\,d\tau=\widetilde{\mathcal D}_\lambda(\xi)$, so
$\widetilde L_\lambda(W)\le\int_{[0,1)^2}L(\lambda W-\tau)\,d\tau$: the lower inequality holds with $c=1$ on average over lattice translates, for every $W$. (Elementary; likely folklore.)

**Not proved.** (P−) for convex $W$ outside $\mathcal K\cup\{\text{polygons}\}$. Two mechanisms are available: *separation* for polygons (the lattice
correction $g_\lambda$ lives near lines where $\widetilde{\mathcal D}_\lambda$ is small, Prop. 12(a)) and *decorrelation* for boundaries with curved arcs (Theorems E, G). Not covered:
(1) *degenerate curvature at finitely many points* (e.g. $x^4+y^4\le1$, or a $C^1$ boundary with curvature $\to\infty$ at a point). Here still $\widetilde L_\lambda\asymp\lambda^{1/2}$; the
arc count in Lemma G3 (van der Corput with $|f''|\ge r$) and Lemma G4 (non-degenerate stationary phase) fail only near the degenerate points, whose normal
directions can be cut out like $S^1\setminus\Omega_{\delta'}$ if an analogue of Lemma G2 holds there. We expect this to be routine (higher-derivative van der Corput, Lemma G1), but it is not written.
(2) *infinitely many sides or arcs, or curvature measure with a singular continuous part* (e.g. Podkorytov's domains with $L_\lambda\asymp\log^p\lambda$). Here $\widetilde L_\lambda$ may
lie anywhere between $\log^2\lambda$ and $\lambda^{1/2}$, so the smoothing error $(\varepsilon\lambda)^{1/2}$ of Lemmas S, G3 is not negligible, and $\widehat{\chi_W}$ has no usable asymptotics.

**Smallest missing lemma (case (2)).** A smoothing estimate measured against $\widetilde L_\lambda$ rather than $\lambda^{1/2}$: for every convex $W$ and $\delta>0$ there are
$\varepsilon>0$ and $\lambda_0$ with $\|\mathcal D_\lambda-P_\lambda\|_{L^1(Q)}\le\delta\widetilde L_\lambda$ for $\lambda\ge\lambda_0$, $P_\lambda$ as in Lemma S, possibly with an anisotropic, $\lambda$-dependent mollifier.
Together with the decorrelation of the translates $n\ne0$ against $\operatorname{sign}\widetilde{\mathcal D}_\lambda$ (which in Theorems E, G comes from the ray argument) this would give (P−) with
$c=1-o(1)$. The smallest concrete open case: a convex polygon with infinitely many vertices accumulating at one point.

Evidence: Theorems A, E, G, Remark F, and every computed example has $L_\lambda>\widetilde L_\lambda$, including stadiums with long flat sides (§8).
**Conjecture** (not claimed): $\liminf_\lambda L_\lambda/\widetilde L_\lambda\ge1$ for every convex $W$ with $0\in\operatorname{int}W$.

## 8. Numerical evidence [numerical]

Code in `code_A/`: `lebesgue.py` (rows of lattice points, FFT in one variable, Riemann sum on an oversampled grid; $\widetilde L$ for ellipses
through $\int_0^{2\pi}G(R(\theta))d\theta$ with $G(r)=\int_0^r|J_1(2\pi\rho)|d\rho$ and $R$ the radial function of the image of $Q$), `ellipse_scan.py`, `rotated.py`,
`limit_formula.py` (the limits of Theorem B: $\mathbb E|X|=\frac2\pi\int_0^\infty(1-\prod_nJ_0(a_nt))t^{-2}dt$ with the 48 largest amplitudes exact and the rest
Gaussianised), `limit_rot.py`, `stadium.py`, `segment.py`. Outputs `scan1.txt`, `scan2.txt`, `rot1.txt`, `limit_out.txt`, `limit_rot_out.txt`,
`rot_centred.txt`, `stadium_out.txt`, `segment_out.txt`. Oversampling 4 vs 8 agrees to $0.1\%$.

Axis-parallel centred ellipses, semi-axes $X+0.37$, $Y+0.37$ in lattice units ($X/Y=a/b$), normalised by $\sqrt Y$:

| $a/b$ | $\widetilde\Lambda$ (formula) | $\Lambda$ (formula) | $\Lambda/\widetilde\Lambda$ | direct $L/\widetilde L$ at $Y=50,100,400$ | direct $L/\sqrt Y$ at $Y=50,100,400$ |
|---|---|---|---|---|---|
| 1 | 1.9049 | 2.0735 | 1.0885 | 1.0935, 1.0906, 1.0877 | 2.0002, 2.0175, 2.0412 |
| 4 | 2.4343 | 2.7959 | 1.1485 | 1.1525, 1.1510, — | 2.7187, 2.7389, — |
| 16 | 2.7192 | 3.5068 | 1.2896 | 1.2974, 1.2948, — | 3.4322, 3.4509, — |
| 64 | 2.8624 | 4.2125 | 1.4717 | 1.4846, 1.4805, 1.4752 | 4.1418, 4.1588, 4.1815 |

Deviations of $L/\sqrt Y$ and $\widetilde L/\sqrt Y$ from the formulas are $\approx0.5\,Y^{-1/2}$, as expected from the next Bessel term. Larger eccentricities (direct only):
$L/\sqrt Y\approx2.00+0.511\log(a/b)$ up to $a/b=1024$ ($Y=200$, $a/b=1024$: $L=78.95$, $\widetilde L=41.45$, ratio $1.90$), while $\widetilde L/\sqrt Y\to\approx2.95$ (limit $3.006$).

Rotated ellipses, centre $(0.31,0.17)$ (off-centre: Theorem E applies, Theorem B does not), $Y=60$, ratio $L/\widetilde L$ for $a/b=1,4,16,64,256$:
angle $0$: $1.14,1.21,1.38,1.59,1.83$; angle $\arctan\frac12$: $1.14,1.23,1.47,1.76,2.10$; angle $\pi/4$: $1.14,1.20,1.33,1.51,1.72$; angle $0.618$:
$1.14,1.22,1.49,1.98,2.66$. Increments of $L/\sqrt Y$ per factor $4$ in $a/b$: angle $\pi/4$ (axes of slopes $\pm1$): $0.85,0.94,0.93,0.93$ (constant,
logarithmic growth as in Corollary C); angle $\arctan\frac12$ (slopes $\frac12,-2$): $0.89,1.07,1.12,1.17$; angle $0.618$ (irrational slopes $\tan0.618=0.7106\ldots$ and
$-1.407\ldots$, Diophantine type not checked): $0.88,1.26,1.79,2.36$, growing by $\approx\sqrt2$ per step, i.e. like $(a/b)^{1/4}$, as in Proposition D(b). The
axis-parallel off-centre slope is $0.565$ (complex-Gaussian value $0.563$) versus $0.511$ centred (real-Gaussian $0.508$).

Theorem B at an irrational orientation: centred ellipse, major axis at angle $0.618$, `code_A/limit_rot.py` (uniform $40\times80$ grid on half of $Q$;
at angle $0$ it reproduces the table above to $0.1\%$), output `limit_rot_out.txt`; direct values `rot_centred.txt` ($Y=30,60,120$), extrapolated
linearly in $Y^{-1/2}$ from $Y=60,120$. $a/b=4$: formula $\widetilde\Lambda=2.5074$, $\Lambda=2.9199$ (ratio $1.1645$), extrapolated $2.5077$, $2.9206$;
$a/b=16$: formula $2.9076$, $4.1421$ (ratio $1.4246$), extrapolated $2.9079$, $4.1518$ (ratio $1.428$). Same angle, axis-parallel comparison: $1.1485$, $1.2896$.

Mixed boundary (Theorem G applies to the dilations $\lambda W$; the computed family below differs from them by the bounded shift $0.37$ of the radius): stadium $\{|y|\le r,\ |x|\le\ell+\sqrt{r^2-y^2}\}$, $r=\lambda+0.37$, $\ell=\ell_0\lambda$ (two horizontal segments
of length $2\ell$, two half-disc caps), code `code_A/stadium.py`, output `stadium_out.txt` ($\widetilde L$ by Gauss–Legendre in the angle; checked against the
disc formula to $10^{-5}$ relative, oversampling $4$ vs $8$: $0.06\%$). $L/\widetilde L$ at $\lambda=20,40,80,160$: $\ell_0=0$ (disc): $1.096,1.092,1.091,1.090$;
$\ell_0=0.3$: $1.101,1.094,1.095,1.093$; $\ell_0=1$: $1.103,1.096,1.095,1.092$; $\ell_0=3$: $1.100,1.091,1.090,1.088$.
Circular segments $W_c=\{x^2+y^2\le1,\ y\ge-c\}$ (one rational chord, two corners; class $\mathcal K$), true dilations $\lambda W_c$, code `code_A/segment.py`, output
`segment_out.txt` ($\widetilde L$ checked against the disc formula as $c\to1$: $0.04\%$ at oversampling $4$, $0.001\%$ at $8$). $L/\widetilde L$ at $\lambda=20.3,40.3,80.3,160.3$:
$c=0.2$: $1.120,1.102,1.100,1.096$; $c=0.5$: $1.119,1.108,1.106,1.104$; $c=0.8$: $1.114,1.102,1.105,1.101$; $\widetilde L/\sqrt\lambda\approx1.63,1.71,1.80$ (disc: $1.905$).
In every computed case $L_\lambda>\widetilde L_\lambda$.

## Post-audit fixes (applied by the coordinator, 2026-12-07 00:16 PT; from `audit_hostile.md`)
- **A1 (Theorem A, tag).** The conditional tag of Theorem A also depends on the displayed bound from the proof of Theorem 1′ in
  `targets/polygon-lebesgue/` (§9.2 there; hostile-VALID): for a rational slope $p/q$ and any shift, $\|f_{p/q}\|_1\le(1+\sum_{K_q}|w_k|)\Lambda_N$
  (used in Step 2). Read the tag of Theorem A as: [conditional on Lemmas 1, 2′, 7′, 10 (with fix F1), Prop. 12(a) and the bound in the proof of
  Theorem 1′ of `targets/polygon-lebesgue/`].
- **L1 (literature).** Theorem B(ii) with $a=b$ shows that $\lim_{N\to\infty}N^{-1/2}\int_Q|\mathcal D_N|$ exists for circular partial sums; this is the
  case $m=2$, $\alpha=0$ of the problem of Babenko (1971) and Shapiro (1975), called open by Liflyand (2006, 2018). Any write-up must cite it, and
  cite Podkorytov (1977), Yudin–Yudin (1977) and Liflyand–Podkorytov–Skopina (2026) for the order of the upper bound in Corollary C and for
  $\widetilde L_\lambda\asymp(\lambda b)^{1/2}$ (exact references in `audit_hostile.md`).


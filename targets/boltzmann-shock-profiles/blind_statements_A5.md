Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N183, report A5)

Written 06:26 PT, 22 December 2026. Statements only; no proofs, no hints.

**Setting.** Hard spheres in $\mathbb R^3$: $v=(\xi,v_\perp)$, $Q^+(g_1,g_2)(v)=\iint|v-v_*|g_1(v')g_2(v_*')d\sigma dv_*$, $\nu(g_1)(v)=\int|v-v_*|g_1(v_*)dv_*$, $Q(f,f)=Q^+(f,f)-\nu(f)f$. $M_\pm$ are Maxwellians that satisfy the jump conditions, $u_->0$, $u_-^2>\frac53T_-$.

**May be assumed.** There is a mild solution $f>0$ of $\xi\partial_xf=Q(f,f)$ on $\mathbb R\times\mathbb R^3$, symmetric about the $\xi$-axis, with $\int\xi(1,\xi,|v|^2)f\,dv=\int\xi(1,\xi,|v|^2)M_\pm dv$ for all $x$, and there are $b_0,c,C>0$, independent of $x$, with
$$\int e^{b_0|v|^2}f(x,v)dv\le C,\qquad\nu(f(x,\cdot))(v)\ge c(1+|v|),\qquad f(x,\cdot)\to M_\pm\text{ in }L^1(\mathbb R^3)\ (x\to\pm\infty);$$
$x\mapsto f(x,\cdot)\in L^1(\mathbb R^3)$ is continuous. The standard facts on the linearized operator $L$ of hard spheres in $L^2(M^{-1}dv)$ (kernel estimates and compactness of $K$, spectral gap) may be quoted.

**Theorem 8.** $f\in C^\infty(\mathbb R\times\mathbb R^3)$, and for every $b<b_0$ there is $\delta>0$ such that for all $i\in\mathbb N_0$, $\beta\in\mathbb N_0^3$
$$|\partial_x^i\partial_v^\beta(f(x,v)-M_\pm(v))|\le C_{i,\beta,b}\,e^{-\delta|x|-b|v|^2}\qquad(\pm x\ge0,\ v\in\mathbb R^3).$$

**Main steps (statements).**

*Proposition 3.1.* For all $m\ge0$, $b<b_0$: $x\mapsto f(x,\cdot)$ is in $C_b^m(\mathbb R;L^1(e^{b|v|^2}dv))$, and $\sup_x\operatorname{ess\,sup}_\xi\int e^{b|v|^2}|\partial_x^mf(x,\xi,v_\perp)|dv_\perp<\infty$.

*Proposition 4.1 (Liouville theorem).* Let $M=M_+$ or $M_-$. There is $\delta_M>0$ such that for $0<\delta_0\le\delta_M$: if $h(x,v)$ is measurable, symmetric in $v$, $\sup_{x_0}\int_{\mathbb R}e^{-\delta_0|x-x_0|}\int(1+|v|)^4|h|dvdx<\infty$, $\xi\partial_xh=Lh$ on $\mathbb R\times\{\xi\ne0\}$ in the sense of distributions, and $\int\xi(1,\xi,|v|^2)h\,dv=0$ for almost every $x$, then $h=0$.

*Proposition 4.2.* For $b<b_0$, $m\ge0$ there are $C,\delta>0$ with $\|\partial_x^m(f(x,\cdot)-M_\pm)\|_{L^1(e^{b|v|^2}dv)}\le Ce^{-\delta|x|}$ for $\pm x\ge0$.

*Proposition 5.2.* For all $i\ge0$, $b<b_0$: $|\partial_x^if(x,v)|\le Ce^{-b|v|^2}$ for all $x$ and almost every $v$.

*Lemma 6.1.* $\|(1+|v|)^k\nabla_vQ^+(g_1,g_2)\|_{L^2}\le C_k\|(1+|v|)^{k+3}g_1\|_{L^2}\|(1+|v|)^{k+3}g_2\|_{L^2}$.

**Not claimed:** uniqueness, monotonicity, stability, the best rate, other kernels.

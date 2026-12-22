Curated by Paata Ivanisvili

# The hard-sphere shock profile is smooth and converges exponentially, at every Mach number (N183)

Constructor A, report 5. Started 06:20 PT, complete 06:25 PT, Tuesday 22 December 2026 (worked out before, from 05:35 PT on).

**Status: PROVED (audit and blind reconstruction pending); conditional on Theorem 2 of the paper draft `paper/boltzmann-shock-profiles/main.tex` (draft 1, md5 eaa968fa52acedb366a12fa7c5580f9f), i.e. on Theorem 7 of `../boltzmann-shock-profiles-2/constructor_A.md`.** Let $f$ be the shock profile for hard spheres found there. Then $f\in C^\infty(\mathbb R\times\mathbb R^3)$, and $f$ and all its derivatives converge to those of $M_\pm$ exponentially in $x$, with Gaussian weight in $v$. There is no smallness condition. For $T_+>2T_-$ this convergence cannot take place in $L^2(M_-^{-1}dv)$ (Proposition 11.1 of the draft); so it is not contained in the theorems of Pogan–Zumbrun and Nazarov–Zumbrun.
**Not claimed:** uniqueness, monotonicity, stability; the best rates; other kernels.

---

## 1. Claim

Hard spheres, notation of the draft: $v=(\xi,v_\perp)$, $g=|v-v_*|$, $d\sigma$ normalized, $Q^+(g_1,g_2)(v)=\iint|v-v_*|g_1(v')g_2(v_*')d\sigma dv_*$, $\nu(g_1)(v)=\int|v-v_*|g_1(v_*)dv_*$, $\langle v\rangle=(1+|v|^2)^{1/2}$. $M_\pm$ are Maxwellians that satisfy the jump conditions, $u_->0$, $u_-^2>\frac53T_-$.

> **Theorem 8.** Let $f$ be the profile of Theorem 2 of the draft and $b_0>0$ the number there, so that $\sup_x\int e^{b_0|v|^2}f(x,v)dv<\infty$. After a change on a null set $f\in C^\infty(\mathbb R\times\mathbb R^3)$. For every $b<b_0$ there is $\delta>0$ such that for all $i\in\mathbb N_0$, $\beta\in\mathbb N_0^3$
> $$\big|\partial_x^i\partial_v^\beta\big(f(x,v)-M_\pm(v)\big)\big|\le C_{i,\beta,b}\,e^{-\delta|x|-b|v|^2}\qquad(\pm x\ge0,\ v\in\mathbb R^3).$$

If one only knows that all moments of $f$ are bounded, then the same proof gives the theorem with $(1+|v|)^{-k}$, $k$ arbitrary, instead of $e^{-b|v|^2}$.

*What is used about $f$* (Theorems 1 and 2 of the draft): it is a mild solution, symmetric about the axis, with the fluxes $\int\xi(1,\xi,|v|^2)f\,dv=J$, and with constants that do not depend on $x$

(1.1) $\displaystyle\int e^{b_0|v|^2}f(x,v)\,dv\le C,\qquad c\langle v\rangle\le\nu(x,v):=\nu(f(x,\cdot))(v)\le C\langle v\rangle ,$

(1.2) $f(x,\cdot)\to M_\pm$ in $L^1(\mathbb R^3)$ as $x\to\pm\infty$, and $x\mapsto f(x,\cdot)\in L^1(\mathbb R^3)$ is continuous.

*Known facts on the linearized operator* (D. Hilbert, H. Grad). Let $M$ be a Maxwellian, $\nu_M=\nu(M)$, and
$$Kh=Q^+(h,M)+Q^+(M,h)-\nu(h)M,\qquad Lh=Kh-\nu_Mh .$$
$K$ is an integral operator, $Kh(v)=\int k(v,v_*)h(v_*)dv_*$, $|k(v,v_*)|\le C\big(\frac1{|v-v_*|}+|v-v_*|M(v)\big)$.
(G1) $\tilde k(v,v_*)=k(v,v_*)(M(v_*)/M(v))^{1/2}$ is symmetric, $\sup_v\int|\tilde k|dv_*<\infty$, $\int|\tilde k(v,v_*)|dv_*\to0$ as $|v|\to\infty$, and $\sup_v\int_{|v-v_*|<1/R\text{ or }|v-v_*|>R}|\tilde k|dv_*\to0$ as $R\to\infty$.
(G2) In $\mathsf H=L^2(M^{-1}dv)$: $-\langle Lh,h\rangle\ge c\,\|\nu_M^{1/2}(h-\Pi h)\|_{\mathsf H}^2$, where $\Pi$ is the orthogonal projection onto the span of $M,Mv_1,Mv_2,Mv_3,M|v|^2$. For symmetric $h$, $\Pi h$ is in the span of $M,M\xi,M|v|^2$.

## 2. Ledger and idea

| Claim | Tag |
|---|---|
| Proposition 3.1: $f\in C^\infty_b(\mathbb R;L^1(e^{b\lvert v\rvert^2}dv))$ | [proved] |
| Proposition 4.1 (Liouville theorem for the linearized equation in $L^1$) | [proved; uses (G1), (G2)] |
| Proposition 4.2: exponential convergence in $L^1$ | [proved] |
| Proposition 5.1: pointwise Gaussian bounds for $f$ and all $\partial_x^if$ | [proved] |
| Lemma 6.1 (gain of one derivative), Proposition 6.2, Theorem 8 | [proved] |

*Idea.* (i) The gain term of hard spheres has a bounded marginal in $\xi$, also at $\xi=0$. So the part $|\xi|<r$ of a difference quotient in $x$ is at most $Cr$ times the whole, and the part $|\xi|\ge r$ is bounded by the equation. This gives derivatives of all orders in $x$, in spite of the degeneracy at $\xi=0$. (ii) *Exponential convergence without a Maxwellian-weighted $L^2$ space.* If $f-M_+$ tends to $0$ in $L^1$, but not exponentially, there are arbitrarily distant positions near which it varies slower than any exponential. Normalize there and pass to the limit: we get a nonzero solution of the linearized equation on the whole line, with zero fluxes, which is bounded in a weak sense. On the whole line there are no boundary data, so a splitting $L=A+(L-A)$ with $A$ of finite rank type shows that such a solution is automatically in $L^2(M^{-1}dv)$; then the entropy identity shows that it is $0$. (iii) Finally $f^*(v)=\sup_xf(x,v)$ satisfies $f^*\le C\langle v\rangle^{-1}Q^+(f^*,f^*)$, which gives pointwise bounds, and the smoothing of $Q^+$ gives derivatives in $v$.

---

## 3. Smoothness in $x$

Let $0\le b<b_0$ and $w=w_b=e^{b|v|^2}$. Since $|v'|^2\le|v|^2+|v_*|^2$, $w(v')\le w(v)w(v_*)$. For functions $u$ on $\mathbb R^3$ let
$$\|u\|_{(b)}=\int w|u|\,dv,\qquad[u]_{(b)}=\operatorname*{ess\,sup}_{\xi}\int_{\mathbb R^2}w(\xi,v_\perp)|u(\xi,v_\perp)|\,dv_\perp .$$
Given $v,v_*$, $\xi'$ is uniformly distributed on an interval of length $|v-v_*|$. Hence for $g_1,g_2\ge0$

(3.1) $[Q^+(g_1,g_2)]_{(b)}\le\|g_1\|_{(b)}\|g_2\|_{(b)},\qquad\|Q^+(g_1,g_2)\|_{(b)}\le C\|\langle v\rangle g_1\|_{(b)}\|\langle v\rangle g_2\|_{(b)},\qquad|\nu(g_1)|\le C\langle v\rangle\|\langle v\rangle g_1\|_{(0)} .$

A factor $\langle v\rangle^k$ may always be absorbed by a slightly larger $b$.

*Representation.* For a function $u(x,v)$ let
$$\mathcal Tu(x,v)=\int_0^\infty u(x-\xi\tau,v)\exp\Big(-\int_0^\tau\nu(x-\xi\tau',v)d\tau'\Big)d\tau .$$
*If $\varphi$ is bounded in $x$ with values in $L^1(e^{b|v|^2}dv)$, $b>0$, and $\xi\partial_x\varphi+\nu\varphi=u$ for almost every $v$, then $\varphi=\mathcal Tu$.* Indeed $\varphi(x,v)=\varphi(x-\xi s,v)e^{-\int_0^s\nu}+\int_0^su(x-\xi\tau,v)e^{-\int_0^\tau\nu}d\tau$, and the first term is at most $e^{-cs}|\varphi(x-\xi s,v)|$. For a bounded interval $I$ $\int_I\int|\varphi(x-\xi s,v)|dvdx\le\int_{\mathbb R}\int\mathbf 1\{\operatorname{dist}(x',I)\le|\xi|s\}|\varphi(x',v)|dvdx'\le C_I(1+s)$, because of the weight $e^{b|v|^2}$. So $\int_0^\infty e^{-cs}|\varphi(x-\xi s,v)|ds<\infty$ for almost every $(x,v)$, and the first term tends to $0$ along a sequence $s\to\infty$. With $\nu\ge c$

(3.2) $\sup_x[\mathcal Tu(x)]_{(b)}\le C\sup_x[u(x)]_{(b)} .$

In particular $f=\mathcal Tq$ with $q=Q^+(f,f)$, and $\sup_x[f(x)]_{(b)}<\infty$ for all $b<b_0$.

**Proposition 3.1.** *For all $m\ge0$ and $b<b_0$ the function $x\mapsto f(x,\cdot)$ is in $C_b^m(\mathbb R;L^1(e^{b|v|^2}dv))$, and $\sup_x[\partial_x^mf(x)]_{(b)}<\infty$.*

*Proof.* *Step 1: $m=1$.* For $\delta\in(0,1]$ let $D_\delta u(x)=\delta^{-1}(u(x+\delta)-u(x))$. From $\xi\partial_xf+\nu f=q$ at $x$ and $x+\delta$ we get
$$\xi\partial_xD_\delta f+\nu D_\delta f=q_\delta:=Q^+(D_\delta f,f(x+\delta))+Q^+(f(x),D_\delta f)-\nu(D_\delta f)f(x+\delta).$$
Fix $b\in(0,b_0)$ and let $N=\sup_x\|D_\delta f(x)\|_{(b)}\le C/\delta<\infty$. By (3.1) and $\sup_x[\langle v\rangle f]_{(b)}<\infty$, $[q_\delta(x)]_{(b)}\le CN$, where $C$ does not depend on $\delta$. So $[D_\delta f(x)]_{(b)}\le CN$ by (3.2), and for $r\in(0,1]$ the part $|\xi|<r$ of $\|D_\delta f(x)\|_{(b)}$ is at most $2rCN$. For $|\xi|\ge r$ we have $|D_\delta f(x,v)|\le\frac1{r\delta}\int_x^{x+\delta}(q+\nu f)(x',v)dx'$, so this part is at most $C/r$. Hence $N\le2rCN+C/r$. With a small fixed $r$: $N\le C$, uniformly in $\delta$. So $f$ is Lipschitz continuous in $x$ with values in $L^1(e^{b|v|^2}dv)$, for every $b<b_0$, and then also $q$ and $\nu f$.
Let $\varphi_1=\xi^{-1}(q-\nu f)$ for $\xi\ne0$. For $|\xi|\ge r$, $D_\delta f(x)-\varphi_1(x)=\frac1\delta\int_x^{x+\delta}(\varphi_1(x')-\varphi_1(x))dx'$ has a $(b)$-norm at most $C\delta/r$. For $|\xi|<r$ the $(b)$-norms of $D_\delta f$ and (Fatou's lemma) of $\varphi_1$ are at most $Cr$. So $D_\delta f\to\varphi_1$ in $L^1(e^{b|v|^2}dv)$ as $\delta\to0$, uniformly in $x$. Therefore $\partial_xf=\varphi_1$ in this space, $\varphi_1$ is continuous and bounded, and $[\varphi_1]_{(b)}\le C$ by Fatou's lemma.

*Step 2: induction.* Let $m\ge1$, and suppose that the proposition holds for $m$; put $\varphi_i=\partial_x^if$. Differentiating $\xi\partial_xf=q-\nu f$ we get for almost every $v$
$$\xi\partial_x\varphi_m+\nu\varphi_m=Q^+(f,\varphi_m)+Q^+(\varphi_m,f)-\nu(\varphi_m)f+r_m,\qquad r_m=\sum_{i=1}^{m-1}\binom mi\big(Q^+(\varphi_i,\varphi_{m-i})-\nu(\varphi_i)\varphi_{m-i}\big).$$
Take the difference quotient. $D_\delta\varphi_m$ satisfies $\xi\partial_xD_\delta\varphi_m+\nu D_\delta\varphi_m=q_{m,\delta}$, where by (3.1) and the induction hypothesis $[q_{m,\delta}]_{(b)}\le C(\|D_\delta\varphi_m\|_{(b)}+1)$ (in $D_\delta r_m$ only $\varphi_i$, $i\le m$, occur; $\nu(D_\delta f)\varphi_m(x+\delta)$ is harmless). For $|\xi|\ge r$, $|D_\delta\varphi_m|\le\frac1{r\delta}\int_x^{x+\delta}|\xi\partial_x\varphi_m|dx'$. So as in Step 1 $\|D_\delta\varphi_m\|_{(b)}\le C$ uniformly in $\delta$ and $x$, and then $\varphi_m$ is continuously differentiable with $[\partial_x\varphi_m]_{(b)}\le C$. $\square$

---

## 4. Exponential convergence

We treat $x\to+\infty$; the case $x\to-\infty$ follows by $(x,\xi)\to(-x,-\xi)$. Let $M=M_+$, $h=f-M$, $\varphi=(1,\xi,|v|^2)$. Then $\int\xi\varphi h(x,v)dv=0$ for all $x$, $h$ and its $x$-derivatives are bounded in $L^1(e^{b|v|^2}dv)$, and $\|h(x)\|_k:=\int\langle v\rangle^k|h(x,v)|dv\to0$ as $x\to+\infty$ for every $k$ (interpolation between (1.1) and (1.2)). $C_M$ is a number with $|\xi|\le\langle v\rangle\le C_M\nu_M(v)$ and $\langle v\rangle\leq C_M\nu(x,v)$.

**4.1. A Liouville theorem.**

**Proposition 4.1.** *There is $\delta_M>0$, depending on $M$, such that for $0<\delta_0\le\delta_M$: if $h$ is a measurable function on $\mathbb R\times\mathbb R^3$, symmetric in $v$, with*

(4.1) $\displaystyle\sup_{x_0\in\mathbb R}\int_{\mathbb R}e^{-\delta_0|x-x_0|}\|h(x)\|_4\,dx<\infty ,$

*$\xi\partial_xh=Lh$ in the sense of distributions on $\mathbb R\times\{\xi\ne0\}$, and $\int\xi\varphi h(x,v)dv=0$ for almost every $x$, then $h=0$.*

*Proof.* Write $e_{x_0}(x)=e^{-\delta_0|x-x_0|}$.

*Step 1: splitting.* For $R\ge1$ let $A=A_R$ be the integral operator with the kernel $k(v,v_*)\mathbf 1\{|v|\le R,|v_*|\le R,|v-v_*|\ge\frac1R\}$, and $K_R=K-A$. *We can fix $R$ such that*

(4.2) $\|K_Ru\|_3\le\frac{19}{20}\,\|\nu_Mu\|_3,\qquad\|\nu_M^{-1/2}K_Ru\|_{\mathsf H}\le\frac14\|\nu_M^{1/2}u\|_{\mathsf H} .$

The second inequality follows from (G1) and Schur's test, since $\nu_M\ge c$: the kernel $|\tilde k|\mathbf 1\{|v|>R\text{ or }|v_*|>R\text{ or }|v-v_*|<\frac1R\}$ is symmetric and $\sup_v\int(\dots)dv_*\to0$ as $R\to\infty$ (for $|v|\le\frac R2$ use the parts $|v-v_*|>\frac R2$ and $|v-v_*|<\frac1R$, for $|v|>\frac R2$ use that $\int|\tilde k|dv_*\to0$). For the first one we need that $\int\langle v\rangle^3|k(v,v_*)|\mathbf 1\{\dots\}dv\le\frac{19}{20}\nu_M(v_*)\langle v_*\rangle^3$ for all $v_*$. For $h=\delta_{v_*}$ the two gain terms give
$$\int|v_1-v_*|M(v_1)\int(\langle v'\rangle^3+\langle v_*'\rangle^3)d\sigma\,dv_1\le\frac45\int|v_1-v_*|M(v_1)(\langle v_1\rangle^2+\langle v_*\rangle^2)^{3/2}dv_1,$$
because $\langle v'\rangle^2+\langle v_*'\rangle^2=\langle v_1\rangle^2+\langle v_*\rangle^2=:S_1$ and $\langle v'\rangle^2$ is uniformly distributed on an interval with centre $\frac{S_1}2$ in $[0,S_1]$ ($\frac4{s+2}=\frac45$ for $s=3$). This is at most $\frac9{10}\nu_M(v_*)\langle v_*\rangle^3$ for $|v_*|\ge R_1$, and $\int\langle v\rangle^3M(v)|v-v_*|dv\le C\langle v_*\rangle$. So the claim holds for $|v_*|\ge R_1$, with a larger $R_1$. For $|v_*|\le R_1$ the left side tends to $0$ uniformly as $R\to\infty$, by $|k|\le C(|v-v_*|^{-1}+|v-v_*|M(v))$ and $\int\langle v\rangle^4|k|dv\le C\langle v_*\rangle^5$.

*Step 2: two estimates for $\xi\partial_xz+\nu_Mz=u$.* Let $\delta_0C_M\le\frac1{40}$. If $z$ satisfies this equation and $\sup_{x_0}\int e_{x_0}\|\nu_Mz\|_3dx<\infty$, then

(4.3) $\displaystyle\int e_{x_0}\|\nu_Mz\|_3dx\le(1+2\delta_0C_M)\int e_{x_0}\|u\|_3dx,\qquad\int e_{x_0}\|\nu_M^{1/2}z\|_{\mathsf H}^2dx\le2\int e_{x_0}\|\nu_M^{-1/2}u\|_{\mathsf H}^2dx .$

Indeed, as in Section 3 $z(x,v)=\int_0^\infty u(x-\xi\tau,v)e^{-\nu_M\tau}d\tau=\int_0^\infty(\nu_M^{-1}u)(x-\xi\tau,v)\,\nu_Me^{-\nu_M\tau}d\tau$ (the boundary terms vanish because $\nu_M>\delta_0|\xi|$). This is a mean of $\nu_M^{-1}u$, $e_{x_0}(x)\le e_{x_0}(x-\xi\tau)e^{\delta_0|\xi|\tau}$, and $\int_0^\infty\nu_Me^{-(\nu_M-\delta_0|\xi|)\tau}d\tau\le(1-\delta_0C_M)^{-1}$. Use Jensen's inequality for $|\cdot|$ and $|\cdot|^2$, for fixed $v$. We write $z=\mathcal T_0u$ and
$$N_1(z)=\sup_{x_0}\int e_{x_0}\|\nu_Mz\|_3dx,\qquad N_2(z)=\Big(\sup_{x_0}\int e_{x_0}\|\nu_M^{1/2}z\|_{\mathsf H}^2dx\Big)^{1/2}.$$
By (4.2), (4.3) $N_1(\mathcal T_0K_Ru)\le\frac{399}{400}N_1(u)$ and $N_2(\mathcal T_0K_Ru)\le\frac12N_2(u)$. By the Cauchy–Schwarz inequality $N_1\le CN_2$.

*Step 3: $N_2(h)<\infty$.* By (4.1) $N_1(h)<\infty$, and $h=\mathcal T_0Kh$. *The function $a(x)=\int_{|v|\le R}|h(x,v)|dv$ is in $L^2_{loc}$, with $\sup_{x_0}\int e_{x_0}a^2dx<\infty$.* For the part $|\xi|\ge1$ note that $\int_{|\xi|\ge1}|h|dv$ is bounded, because $\xi\partial_xh=Lh$ and $\int_{x_0}^{x_0+1}(\|h\|_0+\|Lh\|_0)dx\le C$. The part $|\xi|<1$ is at most
$$\int_{|\xi|<1}\int_0^\infty\int_{\mathbb R^2}|Kh(x-\xi\tau,\xi,v_\perp)|dv_\perp\,e^{-c\tau}d\tau\,d\xi\le C\int_{\mathbb R}\|h(x-y)\|_1\,E_1(c|y|)\,dy,\qquad E_1(t)=\int_t^\infty e^{-s}\frac{ds}s ,$$
by (3.1) for $Kh$ and the substitution $y=\xi\tau$. As $E_1(c|\cdot|)$ has a logarithmic singularity and exponential decay, and $\|h\|_1$ is bounded in $L^1(x_0,x_0+1)$ uniformly in $x_0$, the convolution is bounded in $L^2(x_0,x_0+1)$ uniformly in $x_0$. Now $|Ah(x,v)|\le C_R\mathbf 1\{|v|\le R\}a(x)$, so $N_2(\mathcal T_0Ah)<\infty$ by (4.3). Hence $\tilde h=\sum_{n\ge0}(\mathcal T_0K_R)^n\mathcal T_0Ah$ converges with respect to $N_2$, and $\tilde h=\mathcal T_0(K_R\tilde h+Ah)$. Then $z=h-\tilde h$ has $N_1(z)<\infty$ and $z=\mathcal T_0K_Rz$, so $N_1(z)\le\frac{399}{400}N_1(z)$ and $z=0$. So $N_2(h)=N_2(\tilde h)<\infty$.

*Step 4: energy identity.* Let $\mathsf E(x)=\int\xi h(x,v)^2M(v)^{-1}dv$. By Step 3 and $\|\nu_M^{-1/2}Kh\|_{\mathsf H}\le C\|\nu_M^{1/2}h\|_{\mathsf H}$ the function $\mathsf E$ is locally absolutely continuous and $\mathsf E'=2\langle h,Lh\rangle\le-c\|\nu_M^{1/2}(h-\Pi h)\|_{\mathsf H}^2$. Write $\Pi h=M\,q\cdot\varphi$, $q=q(x)\in\mathbb R^3$. Then $\big(\int\xi\varphi\otimes\varphi M\,dv\big)q=\int\xi\varphi\,\Pi h\,dv=-\int\xi\varphi(h-\Pi h)dv$, and the matrix is invertible for $M=M_\pm$ (draft, proof of Proposition 6.3). So $\|\nu_M^{1/2}h\|_{\mathsf H}\le C\|\nu_M^{1/2}(h-\Pi h)\|_{\mathsf H}$, and with a constant $c_7=c_7(M)>0$, since $|\mathsf E|\le C_M\|\nu_M^{1/2}h\|_{\mathsf H}^2$,
$$\mathsf E'\le-c_7\|\nu_M^{1/2}h\|_{\mathsf H}^2\le-\frac{c_7}{C_M}\,|\mathsf E| .$$
Let $\delta_0<c_7/C_M$. If $\mathsf E(x_1)>0$, then $\mathsf E(x)\ge\mathsf E(x_1)e^{(c_7/C_M)(x_1-x)}$ for $x<x_1$; if $\mathsf E(x_1)<0$, then $|\mathsf E(x)|\ge|\mathsf E(x_1)|e^{(c_7/C_M)(x-x_1)}$ for $x>x_1$. Both contradict $\int e^{-\delta_0|x|}|\mathsf E|dx\le C_MN_2(h)^2<\infty$. So $\mathsf E\equiv0$, hence $\|\nu_M^{1/2}h\|_{\mathsf H}=0$ and $h=0$. Take $\delta_M=\min\big(\frac1{40C_M},\frac{c_7}{2C_M}\big)$. $\square$

**4.2. The convergence.**

**Proposition 4.2.** *There is $\delta_1>0$, and for every $b<b_0$ and $m\ge0$ there are $C,\delta>0$, with $\|\partial_x^mh(x)\|_{(b)}\le Ce^{-\delta x}$ for $x\ge0$. For $m=0$, $b=0$ one can take $\delta=\delta_1$.*

*Proof.* Fix $\delta_0\le\delta_M$ and let $Y(x)=\int_{\mathbb R}e^{-\delta_0|x-x'|}\|h(x')\|_4dx'$. This is a bounded continuous function, $Y(x)\to0$ as $x\to+\infty$, and $Y>0$, because $h(x)\to M_--M_+\ne0$ as $x\to-\infty$. *Claim: $Y(x)\le Ce^{-\delta x}$ for $x\ge0$ with some $\delta>0$.* Suppose not.

*Step 1: contact points.* *For every $m\in\mathbb N$ there is $x_m\ge m$ with $Y(x)\le e^{|x-x_m|/m}Y(x_m)$ for all $x\ge0$.* Let $U=-\log Y$, a continuous function with $U\to+\infty$ at $+\infty$, and for $x\ge0$ let $z\ge0$ be a minimum point of $U(\cdot)+\frac1m|x-\cdot|$ on $[0,\infty)$. Then $U(z')\ge U(z)-\frac1m|z'-z|$ for all $z'\ge0$ (otherwise $z'$ would be better than $z$), so $z$ has the desired property. If all these $z$ were at most $m$, then $U(x)\geq U(z)+\frac1m(x-z)\ge\min_{[0,m]}U+\frac1m(x-m)$ — because $U(x)=U(x)+\frac1m|x-x|\ge U(z)+\frac1m|x-z|$ — for all $x\ge m$, i.e. $Y$ would decay exponentially.
Put $\epsilon_m=Y(x_m)\to0$. As $Y(0)\le e^{x_m/m}\epsilon_m$, we have for *all* $x\in\mathbb R$

(4.4) $Y(x_m+x)\le C_*e^{|x|/m}\epsilon_m,\qquad C_*=\max\big(1,\tfrac{\sup Y}{Y(0)}\big),$

for $x\ge-x_m$ by the choice of $x_m$, and for $x<-x_m$ because $Y(x_m+x)\le\sup Y\le\frac{\sup Y}{Y(0)}e^{x_m/m}\epsilon_m$.

*Step 2: normalization.* Let $h_m(x,v)=\epsilon_m^{-1}h(x_m+x,v)$ and $h^{(m)}(x,v)=h(x_m+x,v)$. By (4.4) $\int_i^{i+1}\|h_m\|_4dx\le Ce^{|i|/m}$ for $i\in\mathbb Z$. So for $\delta>0$ and $m\ge\frac2\delta$

(4.5) $\displaystyle\int e^{-\delta|x|}\|h_m(x)\|_4dx\le C_\delta ,\qquad\int e^{-\delta_0|x|}\|h_m(x)\|_4dx=1 .$

Since $Q(f,f)-Q(M,M)=2B(M,h)+B(h,h)$ with the symmetric bilinear form $B$ of $Q$ and $2B(M,h)=Lh$,

(4.6) $\xi\partial_xh_m=Lh_m+E_m,\qquad E_m=\epsilon_m^{-1}B(h^{(m)},h^{(m)}),\qquad\|E_m(x)\|_0\le C\|h_m(x)\|_1\|h^{(m)}(x)\|_1 .$

$\|h^{(m)}(x)\|_1$ is bounded and tends to $0$ as $m\to\infty$, uniformly for bounded $x$. So $\int e^{-\delta|x|}\|E_m\|_0dx\to0$ for every $\delta>0$.

*Step 3: higher moments.* *For every $p>2$ there are $\delta_p,C_p>0$ with $\int e^{-\delta_p|x|}\|h_m\|_{p+1}dx\le C_p$ for large $m$.* With $F=f+M$ we have $\xi\partial_xh=Q(f,f)-Q(M,M)=B(h,F)$, and
$$\int\langle v\rangle^p\operatorname{sgn}(h)B(h,F)dv\le\tfrac12\iint g\,|h|F_*\Big\{\int(\langle v'\rangle^p+\langle v_*'\rangle^p)d\sigma-\langle v\rangle^p+\langle v_*\rangle^p\Big\}dvdv_*\le-c_p\|h\|_{p+1}+C_p\|h\|_1 ,$$
because $\int(\langle v'\rangle^p+\langle v_*'\rangle^p)d\sigma\le\frac4{p+2}(\langle v\rangle^2+\langle v_*\rangle^2)^{p/2}\le(1-c_p)\langle v\rangle^p+C_p\langle v_*\rangle^p$, $\int gF_*dv_*\ge c\langle v\rangle$ and $\int g\langle v_*\rangle^pF_*dv_*\le C_p\langle v\rangle$. The left side is $\frac d{dx}\int\xi|h|\langle v\rangle^pdv$ for almost every $x$. Multiply by $e^{-\delta_p|x-x_0|}$, $\delta_p=\frac12c_p$, integrate over $\mathbb R$ and use $|\int\xi|h|\langle v\rangle^pdv|\le\|h\|_{p+1}$: $\frac{c_p}2\int e^{-\delta_p|x-x_0|}\|h\|_{p+1}dx\le C_p\int e^{-\delta_p|x-x_0|}\|h\|_1dx$. Put $x_0=x_m$, divide by $\epsilon_m$ and use (4.5).

*Step 4: compactness.* *$(h_m)$ is relatively compact in $L^1((-S,S)\times\mathbb R^3)$ for every $S>0$.* Let $\delta>0$ be small ($\delta C_M\le\frac12$ and $\delta\le\delta_4$). All bounds are for large $m$, uniform in $m$. The tails in $v$ are controlled by Step 3.
(α) *Small $\xi$:* $\int_{-S}^S\int_{|\xi|<r}|h_m|dvdx\le C_Sr$. By (4.6) in the form $\xi\partial_xh_m+\nu(f^{(m)})h_m=G_m:=Q^+(h_m,f^{(m)})+Q^+(M,h_m)-\nu(h_m)M$, $f^{(m)}=f(x_m+\cdot)$, by the representation in Section 3 and (3.1) with $b=0$, the left side is at most
$$\int_{|\xi|<r}\int_0^\infty e^{-c\tau}\int_{-S}^S\int_{\mathbb R^2}|G_m(x-\xi\tau,\xi,v_\perp)|dv_\perp dx\,d\tau\,d\xi\le2r\int_0^\infty e^{-c\tau}\int_{|x|\le S+\tau}C\|h_m(x)\|_1dxd\tau\le C_Sr .$$
(β) *Translations in $x$:* for $|\xi|\ge r$ and $0<s\le1$, $|h_m(x+s,v)-h_m(x,v)|\le\frac1r\int_x^{x+s}|Lh_m+E_m|dx'$, so $\int_{-S}^S\int_{|\xi|\ge r}|h_m(x+s,v)-h_m(x,v)|dvdx\le C_Ss/r$.
(γ) *Translations in $v$:* let $\varsigma\in\mathbb R^3$, $|\varsigma|\le\frac r2\leq\frac12$, $u^\varsigma(x,v)=u(x,v+\varsigma)$ and $z=(h_m^\varsigma-h_m)\mathbf 1\{|\xi|\ge r\}$. By (4.6)
$$\xi\partial_xz+\nu_Mz=\mathbf 1\{|\xi|\ge r\}\Big[(Kh_m)^\varsigma-Kh_m+E_m^\varsigma-E_m-\varsigma_1\partial_xh_m^\varsigma-(\nu_M^\varsigma-\nu_M)h_m^\varsigma\Big].$$
Here $|\varsigma_1\partial_xh_m^\varsigma|\le\frac{2|\varsigma|}r|(Lh_m+E_m)^\varsigma|$ and $|\nu_M^\varsigma-\nu_M|\le C|\varsigma|$. As in (4.3), $\int e^{-\delta|x|}\|z\|_0dx\le C\int e^{-\delta|x|}\|[\dots]\|_0dx$. The function $v_*\mapsto k(\cdot,v_*)\in L^1(\mathbb R^3)$ is continuous and $\int|k(v,v_*)|dv\le C\langle v_*\rangle$, so $\|(Kh)^\varsigma-Kh\|_0\le\omega_B(\varsigma)\|h\|_0+\frac CB\|h\|_2$ with $\omega_B(\varsigma)\to0$ as $\varsigma\to0$, for every $B$. Together: $\int e^{-\delta|x|}\|z\|_0dx\le C\big(\omega_B(\varsigma)+\frac1B+\frac{|\varsigma|}r\big)+o(1)$ as $m\to\infty$.
Choose $r$ small, then $B$ large, then $s,|\varsigma|$ small, then $m$ large. The Fréchet–Kolmogorov criterion gives the compactness.

*Step 5: conclusion.* By Steps 3 and 4 a subsequence converges in $L^1((-S,S);L^1(\langle v\rangle^4dv))$ for every $S$ to some function $h_\infty$. By (4.5), (4.4) and $\int_i^{i+1}\|h_m\|_4\le Ce^{|i|/m}$ the tails of $\int e^{-\delta_0|x-x_0|}\|h_m\|_4dx$ are uniformly small, so
$$\int e^{-\delta_0|x|}\|h_\infty(x)\|_4dx=1,\qquad\sup_{x_0}\int e^{-\delta_0|x-x_0|}\|h_\infty(x)\|_4dx\le C_* .$$
By (4.6) $\xi\partial_xh_\infty=Lh_\infty$ in the sense of distributions, and $\int\xi\varphi h_\infty dv=0$ for almost every $x$, because $|\xi\varphi|\le\langle v\rangle^3$. By Proposition 4.1 $h_\infty=0$, a contradiction. This proves the claim: $Y(x)\le Ce^{-\delta x}$.

*Step 6: norms.* So $\int_x^{x+1}\|h\|_0dx'\le Ce^{-\delta x}$. Since $x\mapsto\|h(x)\|_0$ is Lipschitz continuous (Proposition 3.1), $\|h(x)\|_0\le Ce^{-\delta x/2}$. For $b<b'<b_0$, $\|h\|_{(b)}\le\|h\|_0^{1-b/b'}\|h\|_{(b')}^{b/b'}$. For derivatives use $\sup_{[x,\infty)}\|\partial_x^mh\|_{(b)}\le C\big(\sup_{[x,\infty)}\|h\|_{(b)}\big)^{1/2}\big(\sup_{[x,\infty)}\|\partial_x^{2m}h\|_{(b)}\big)^{1/2}$ (Landau–Kolmogorov) and Proposition 3.1. $\square$

---

## 5. Pointwise bounds

For functions $g_1,g_2\ge0$ on $\mathbb R^3$ let $\mathcal B(g_1,g_2)(v)=\iint g_1(v')g_2(v_*')\,d\sigma dv_*$.

**Lemma 5.1.** $\|\mathcal B(g_1,g_2)\|_1=\|g_1\|_1\|g_2\|_1$, $\ \|\mathcal B(g_1,g_2)\|_2\le C\min(\|g_1\|_1\|g_2\|_2,\|g_1\|_2\|g_2\|_1)$, $\ \|\mathcal B(g_1,g_2)\|_\infty\le C\|g_1\|_2\|g_2\|_2$.

*Proof.* The first formula is the invariance of $dvdv_*d\sigma$. For $\psi\ge0$, $\int\mathcal B(g_1,g_2)\psi\,dv=\iint g_1(v)g_2(v_*)\int\psi(v')d\sigma\,dv_*dv$. Fix $v$ and let $y=v_*-v$ and $\theta$ the angle between $\sigma$ and $-y$. Then $|v'-v|=|y|\sin\frac\theta2$, and for fixed $\theta$ the mean over the azimuth is a Markov operator on $S^2$ that commutes with rotations. So by Minkowski's inequality the $L^2(dv_*)$ norm of $\int\psi(v')d\sigma$ is at most $\frac12\int_0^\pi\sin\theta(\sin\frac\theta2)^{-3/2}d\theta\,\|\psi\|_2=C\|\psi\|_2$. This gives the first $L^2$ bound; the second one follows from $\sigma\to-\sigma$.
For the last bound let $\theta$ be the angle between $\sigma$ and $v-v_*$, $s=\sin\frac\theta2$, $c=\cos\frac\theta2$. By the Cauchy–Schwarz inequality
$$\mathcal B(g_1,g_2)(v)^2\le\iint g_1(v')^2\Big(\frac sc\Big)^{3/2}d\sigma dv_*\cdot\iint g_2(v_*')^2\Big(\frac cs\Big)^{3/2}d\sigma dv_* .$$
For fixed $\sigma$ the map $v_*\mapsto v'$ has the Jacobian $\frac18(1-\cos\theta)=\frac{s^2}4$, and $s$ is the cosine of the angle between $v'-v$ and $\sigma$ (since $v'-v=\frac12(y+|y|\sigma)$, $(v'-v)\cdot\sigma=|y|s^2$, $|v'-v|=|y|s$). So for fixed $v'$ $s$ is uniformly distributed in $(0,1)$ on the half sphere where it is positive, and the first integral is at most $\|g_1\|_2^2\int_0^14s^{-2}\big(\frac{s^2}{1-s^2}\big)^{3/4}ds=C\|g_1\|_2^2$. In the same way for the second one, with $v_*\mapsto v_*'$, Jacobian $\frac{c^2}4$. $\square$

**Proposition 5.2.** *For all $i\ge0$ and $b<b_0$ there is $C$ with $|\partial_x^if(x,v)|\le Ce^{-b|v|^2}$ for all $x$ and almost every $v$.*

*Proof.* Let $\varphi_i=\partial_x^if$, $\varphi_0=f$, and $\varphi_i^*(v)=\sup_x|\varphi_i(x,v)|$ (for the representatives that are continuous in $x$). By Proposition 4.2 for both signs $\int_{\mathbb R}\|\varphi_{i+1}(x)\|_{(b)}dx<\infty$, $f(x,\cdot)\to M_+$ and $\varphi_i(x,\cdot)\to0$, $i\ge1$, as $x\to\infty$. So $\varphi_0^*\le M_++\int_{\mathbb R}|\varphi_1|dx$ and $\varphi_i^*\le\int_{\mathbb R}|\varphi_{i+1}|dx$, $i\ge1$, hence

(5.1) $\|\varphi_i^*\|_{(b)}<\infty$ for all $i\ge0$, $b<b_0$.

*$i=0$.* From $f=\mathcal Tq$, $\nu\ge c\langle v\rangle$ and $q(x,\cdot)\le Q^+(f^*,f^*)$ we get $f^*\le C\langle v\rangle^{-1}Q^+(f^*,f^*)$. Let $F=e^{b|v|^2}f^*$. Since $e^{b|v|^2}=e^{b|v'|^2}e^{b|v_*'|^2}e^{-b|v_*|^2}$ and $|v-v_*|e^{-b|v_*|^2}\le C\langle v\rangle$ (let $b>0$),

(5.2) $F\le C_1\,\mathcal B(F,F),\qquad F\in L^1(\mathbb R^3).$

*$F\in L^2$:* let $F=G+H$ with $G=F\mathbf 1\{F\le\Lambda\}$. By Lemma 5.1 the operator $\mathcal Mu=C_1\mathcal B(H,u)$ has norm at most $C\|H\|_1$ on $L^1$ and on $L^2$, which is at most $\frac12$ for large $\Lambda$. $F\le G_0+\mathcal MF$ with $G_0=C_1\mathcal B(G,F)\in L^1\cap L^2$. Iterate: $F\le\sum_{j<n}\mathcal M^jG_0+\mathcal M^nF$, and $\|\mathcal M^nF\|_1\le2^{-n}\|F\|_1$. So $F\le\sum_j\mathcal M^jG_0\in L^2$. *$F\in L^\infty$* by (5.2) and the last bound in Lemma 5.1.
*$i\ge1$, by induction.* As in Section 3 $\varphi_i=\mathcal T(Q^+(f,\varphi_i)+Q^+(\varphi_i,f)-\nu(\varphi_i)f+r_i)$. So $\Phi_i=e^{b|v|^2}\varphi_i^*$ satisfies
$$\Phi_i\le C\Big[\mathcal B(\Phi_0,\Phi_i)+\mathcal B(\Phi_i,\Phi_0)+\Phi_0+\sum_{j=1}^{i-1}\big(\mathcal B(\Phi_j,\Phi_{i-j})+\Phi_{i-j}\big)\Big],$$
since $\nu(\varphi_i^*)\le C\langle v\rangle$. By (5.1) $\Phi_i\in L^1$, and $\Phi_0,\dots,\Phi_{i-1}\in L^1\cap L^\infty$. By Lemma 5.1 the right side is in $L^2$, so $\Phi_i\in L^2$; then it is in $L^\infty$. $\square$

---

## 6. Smoothness in $v$

**Lemma 6.1 (gain of one derivative).** *For every $k\in\mathbb N_0$: $\ \|\langle v\rangle^k\nabla_vQ^+(g_1,g_2)\|_2\le C_k\|\langle v\rangle^{k+3}g_1\|_2\|\langle v\rangle^{k+3}g_2\|_2$.*

*Proof.* (This is the smoothing property of the gain term: P.-L. Lions, B. Wennberg, F. Bouchut and L. Desvillettes. For hard spheres there is a short proof.) Let $\hat u(k)=\int e^{-ik\cdot v}u\,dv$ and $j_0(t)=\frac{\sin t}t$. As $\int e^{-it\sigma\cdot e}d\sigma=j_0(t)$ for unit vectors $e$, with $V=\frac{v+v_*}2$, $g=|v-v_*|$
$$\widehat{Q^+(g_1,g_2)}(k)=\iint g_1(v)g_2(v_*)\,g\,e^{-ik\cdot V}j_0\big(\tfrac{|k|g}2\big)dvdv_*=\int\Phi(k^+,k^-)d\sigma,\qquad k^\pm=\frac{k\pm|k|\sigma}2,$$
where $\Phi(\alpha,\beta)=\iint g_1(v)g_2(v_*)ge^{-i\alpha\cdot v-i\beta\cdot v_*}dvdv_*$, because also $j_0(\frac{|k|g}2)=\int e^{-i\frac{|k|}2\sigma\cdot(v-v_*)}d\sigma$. For fixed $k$ the point $\alpha=k^+$ is uniformly distributed on the sphere $\mathsf S_k$ with diameter $[0,k]$, of area $\pi|k|^2$, and $\beta=k-\alpha\perp\alpha$. So
$$\int|k|^2|\widehat{Q^+(g_1,g_2)}|^2dk\le\frac1\pi\int\int_{\mathsf S_k}|\Phi(\alpha,k-\alpha)|^2dS(\alpha)dk=\frac1\pi\int\int_{\beta\perp\alpha}|\Phi(\alpha,\beta)|^2\,\frac{|\alpha+\beta|}{|\alpha|}\,d\beta\,d\alpha .$$
(On $\mathsf S_k$: $\delta(|\alpha-\frac k2|-\frac{|k|}2)=|k|\,\delta(|\alpha|^2-\alpha\cdot k)=|k|\,\delta(\alpha\cdot\beta)$, a measure that is symmetric in $\alpha,\beta$.) In the part $|\alpha|\ge|\beta|$ the quotient is at most $\sqrt2$, and by the trace theorem on planes and Plancherel's formula
$$\int\int_{\beta\perp\alpha}|\Phi|^2d\beta d\alpha\le C\int\|\Phi(\alpha,\cdot)\|_{H^1(\mathbb R^3)}^2d\alpha\le C\iint(1+|v_*|^2)g^2g_1(v)^2g_2(v_*)^2dvdv_* .$$
The part $|\alpha|<|\beta|$ is symmetric. This proves the lemma for $k=0$, with $\langle v\rangle^2$ instead of $\langle v\rangle^3$.
For $k\ge1$ let $p$ be a monomial of degree at most $k$. $\widehat{pQ^+(g_1,g_2)}=p(i\nabla_k)\widehat{Q^+(g_1,g_2)}$. For $|k|\ge1$ the derivatives of $e^{-ik\cdot V}j_0(\frac{|k|g}2)$ are sums of terms $a(k)\,P(V,g)\,e^{-ik\cdot V}j_0^{(l)}(\frac{|k|g}2)$ with bounded functions $a$ and polynomials $P$ that contain the factor $g^l$, and $g^lj_0^{(l)}(\frac{|k|g}2)=\int(-i\sigma\cdot(v-v_*))^le^{-i\frac{|k|}2\sigma\cdot(v-v_*)}d\sigma$. So this part is estimated as before, with additional weights of degree at most $k$. For $|k|\le1$ use $|\widehat{pQ^+}|\le\|pQ^+(g_1,g_2)\|_1\le C\|\langle v\rangle^{k+1}g_1\|_1\|\langle v\rangle^{k+1}g_2\|_1$ and the Cauchy–Schwarz inequality. Finally $p\nabla Q^+=\nabla(pQ^+)-(\nabla p)Q^+$, and the last term is estimated by Lemma 5.1. $\square$

**Proposition 6.2.** *For all $i\in\mathbb N_0$, $\beta\in\mathbb N_0^3$ the distribution $\partial_x^i\partial_v^\beta f$ is a function, and there are $\delta_{i,\beta}>0$ and $G_{i,\beta}\ge0$ with $\int\langle v\rangle^kG_{i,\beta}^2dv<\infty$ for all $k$ such that $|\partial_v^\beta f(x,v)|\le G_{0,\beta}(v)$ and, for $i\ge1$, $|\partial_x^i\partial_v^\beta f(x,v)|\le e^{-\delta_{i,\beta}|x|}G_{i,\beta}(v)$.*

*Proof.* We call this statement for all $i\ge0$ and $|\beta|\le s$ $\mathsf P(s)$.
*$\mathsf P(0)$.* Let $i\ge1$, $x\ge0$. Then $|\partial_x^if(x,v)|\le\int_x^\infty|\partial_x^{i+1}f|dx'\le e^{-\delta x}\int_0^\infty e^{\delta x'}|\partial_x^{i+1}f(x',v)|dx'$. By Propositions 5.2 and 4.2 $\|\langle v\rangle^k\partial_x^{i+1}f(x')\|_2^2\le C\int\langle v\rangle^{2k}|\partial_x^{i+1}f(x',v)|dv\le Ce^{-4\delta x'}$ for small $\delta$. So the last integral is in $L^2(\langle v\rangle^{2k}dv)$ for every $k$ by Minkowski's inequality. For $x\le0$ integrate from $-\infty$. For $i=0$ use Proposition 5.2.
*$\mathsf P(s)$ implies $\mathsf P(s+1)$.* Let $|\beta|\le s+1$, $i\ge0$.
(1) *$q=Q^+(f,f)$.* By translation invariance $\partial_x^i\partial_v^\beta q$ is for $|\beta|\ge1$ a sum of terms $\partial_{v_l}Q^+(\partial_x^{i_1}\partial_v^{\beta_1}f,\partial_x^{i_2}\partial_v^{\beta_2}f)$ with $|\beta_1|+|\beta_2|\le s$ and $i_1+i_2=i$. By Lemma 6.1 and $\mathsf P(s)$ its norm in $L^2(\langle v\rangle^{2k}dv)$ is bounded for $i=0$ and at most $Ce^{-\delta|x|}$ for $i\ge1$. As in the proof of $\mathsf P(0)$ (integrate $\partial_x^{i+1}\partial_v^\beta q$ in $x$; for $i=0$ the limit at $+\infty$ is $\partial_v^\beta Q^+(M_+,M_+)$) we get bounds of the form stated in the proposition for $\partial_x^i\partial_v^\beta q$, $|\beta|\le s+1$.
(2) *$\nu=\nu(f)$.* $\partial_{v_l}\nu(x,v)=\int\frac{(v-v_*)_l}{|v-v_*|}f(x,v_*)dv_*$, and further derivatives can be put on $f$. So for $|\beta|\le s+1$ $|\partial_v^\beta\nu|\le C\langle v\rangle$ and $|\partial_x^i\partial_v^\beta\nu|\le Ce^{-\delta|x|}\langle v\rangle$, $i\ge1$.
(3) In $f(x,v)=\int_0^\infty q(x-\xi\tau,v)e^{-N(x,v,\tau)}d\tau$, $N=\int_0^\tau\nu(x-\xi\tau',v)d\tau'$, we differentiate under the integral. A derivative with respect to $\xi$ also falls on the first argument and gives a factor $-\tau$ or $-\tau'$ and a derivative with respect to $x$. So $\partial_x^i\partial_v^\beta f$ is a finite sum of integrals of $\partial_x^{i_0}\partial_v^{\beta_0}q(x-\xi\tau,v)$ times products of $\int_0^\tau\tau'^{l}\,\partial_x^{i_1}\partial_v^{\beta_1}\nu(x-\xi\tau',v)d\tau'$ times powers of $\tau$ times $e^{-N}$, with $|\beta_0|,|\beta_1|\le s+1$, and if $i\ge1$ at least one factor contains a derivative with respect to $x$. Since $e^{-N}\le e^{-c\langle v\rangle\tau}$ and $e^{-\delta|x-\xi\tau|}\le e^{-\delta|x|}e^{\delta|\xi|\tau}$, for $\delta\le\frac c2$ the sum is at most $C\langle v\rangle^{C}$ times a function $G$ as in the proposition, times $e^{-\delta|x|}$ if $i\ge1$. This formula holds in the sense of distributions, by approximation of $q$ and $\nu$ by smooth functions. $\square$

*Proof of Theorem 8.* By Proposition 6.2 all $\partial_x^i\partial_v^\beta f(x,\cdot)$ are bounded in $L^2(\langle v\rangle^kdv)$, uniformly in $x$. By Sobolev's inequality $f$ is, after a change on a null set, in $C^\infty(\mathbb R\times\mathbb R^3)$, and all its derivatives are bounded. Let $h=f-M_\pm$ for $\pm x\ge0$. Let $b<b_1<b_2<b_0$. By Proposition 5.2 $|h|\le Ce^{-b_2|v|^2}$. By Proposition 4.2 and $\|h(x)\|_\infty\le C\|h(x)\|_1^{1/4}\|h(x)\|_{C^1}^{3/4}$ we have $|h|\le Ce^{-\delta_2|x|}$ with some $\delta_2>0$. So $|h|\le Ce^{-\delta_1|x|-b_1|v|^2}$ with $\delta_1=(1-\frac{b_1}{b_2})\delta_2$. For derivatives use the interpolation inequality on the unit ball $B$ around $(x,v)$ (intersected with $\{\pm x\ge0\}$): $|\partial^\alpha h(x,v)|\le C\big(\sup_B|h|\big)^{1-|\alpha|/n}\big(\|h\|_{C^n(B)}\big)^{|\alpha|/n}$ for $n>|\alpha|$, where the last factor is replaced by $\|h\|_{C^n(B)}+\sup_B|h|$. For $n$ large, depending on $\alpha$, $b$ and $b_1$, the right side is at most $Ce^{-\frac12\delta_1|x|-b|v|^2}$. So $\delta=\frac12\delta_1$ works for all $\alpha$. $\blacksquare$

---

## 7. Remarks

1. *Relation to the known theorems.* A. Pogan and K. Zumbrun (arXiv:1607.03028) and F. Nazarov and K. Zumbrun (arXiv:2203.14862) prove exponential decay and smoothness in $x$ for solutions on a half-line that are close to $M$ in $L^2(M^{-1}dv)$ (up to a power of $\langle v\rangle$). For $T_+>2T_-$ (Mach number larger than $1.939$) the profile is not in $L^2(M_-^{-1}dv)$ at any $x$ (draft, Proposition 11.1). Theorem 8 shows that exponential decay and smoothness hold nevertheless. The reason is that on the whole line the solution has no boundary data: the fat upstream tails are carried by fast particles from the hot side, and they decay exponentially in $x$, too.
2. The set of $x$ where $f$ is close to $M_\pm$ is not needed in Sections 3, 5 and 6 except through Proposition 4.2, which is used to pass from bounds in $L^1(dv)$, uniform in $x$, to $\sup_x$ inside the integral.
3. The proof of Proposition 4.2 is by contradiction and gives no value for the rate $\delta$.
4. *Other kernels.* For $0<\gamma<1$ the marginal of the gain term in $\xi$ is not bounded, because $|v-v_*|^{\gamma-1}$ is singular; Section 3 does not apply as it stands.

## 8. Literature

Linearized operator for hard spheres: D. Hilbert; H. Grad, *Asymptotic theory of the Boltzmann equation II*, Rarefied Gas Dynamics (1963), 26–59; C. Cercignani, R. Illner, M. Pulvirenti, *The mathematical theory of dilute gases*, Chapter 7. Splitting $L=A+(L-A)$ to change the function space: C. Mouhot, Comm. Math. Phys. 261 (2006); M. P. Gualdani, S. Mischler, C. Mouhot, *Factorization of non-symmetric operators and exponential H-theorem*, Mém. Soc. Math. Fr. 153 (2017), for evolution problems. Smoothing of $Q^+$: P.-L. Lions, J. Math. Kyoto Univ. 34 (1994); B. Wennberg, Comm. Partial Differential Equations 19 (1994); F. Bouchut, L. Desvillettes, Rev. Mat. Iberoamericana 14 (1998), 47–61. $L^2\times L^2\to L^\infty$ bound: cf. R. Alonso, E. Carneiro, *Estimates for the Boltzmann collision operator via radial symmetry and Fourier transform*, Adv. Math. 223 (2010).
*Verdict.* Theorem 8: NEW AS FAR AS WE CAN TELL (for strong shocks; for weak shocks such statements are known, e.g. T.-P. Liu, S.-H. Yu; G. Métivier, K. Zumbrun).

## 9. Steps that an auditor should attack hardest

1. Proposition 3.1, Step 1: $[q_\delta]_{(b)}\le CN$ with $C$ independent of $\delta$, and the order of the choices ($r$ after $C$).
2. Proposition 4.1, Step 1: the constant $\frac45$, and Step 3: $a\in L^2_{loc}$ uniformly, the comparison of $h$ and $\tilde h$.
3. Proposition 4.2, Step 1 (contact points; the left half-line) and Step 4 (γ).
4. Proposition 5.2: $f^*\in L^1(e^{b|v|^2})$ and the iteration in $L^2$.
5. Lemma 6.1: the measure identity and the weights.
6. Proposition 6.2 (3): differentiation of the representation with respect to $\xi$ at $\xi=0$.

## 10. Proposed text for the paper or the sheet (LaTeX)

```latex
\begin{theorem}
Let $f$ be the shock profile for hard spheres in Theorems 1 and 2. After a change on a null set $f\in C^\infty(\mathbb R\times\mathbb R^3)$,
and for every $b<b_0$ there is $\delta>0$ such that for all $i\in\mathbb N_0$ and $\beta\in\mathbb N_0^3$
\[
|\partial_x^i\partial_v^\beta(f(x,v)-M_\pm(v))|\le C_{i,\beta,b}\,e^{-\delta|x|-b|v|^2}\qquad(\pm x\ge0,\ v\in\mathbb R^3).
\]
\end{theorem}

\emph{Idea of the proof.} The gain term of hard spheres has a bounded marginal in $v_1$; so the part $|v_1|<r$ of a difference
quotient in $x$ is at most $Cr$ times the whole, and the part $|v_1|\ge r$ is controlled by the equation. This gives all
derivatives in $x$. If $f-M_+$ did not decay exponentially, one could normalize it at suitable points $x_m\to\infty$ and would
find in the limit a nonzero solution of the linearized equation on the whole line with zero fluxes; such a solution is in
$L^2(M_+^{-1}dv)$, and the entropy identity shows that it vanishes. The function $\sup_xf(x,v)$ satisfies a closed inequality
that gives pointwise bounds, and the smoothing of the gain term gives the derivatives in $v$.
```

## Errata after the audit

*Added on 22 December 2026, 07:39 PT. The version that was audited and is quoted in the reports has the md5 a647a4b5f42e72ae7c30cf7bf1473820; nothing above this line was changed.*

The hostile audit (`audit_hostile_A5.md`, 06:43 PT) and the blind reconstruction of level 1 (`blind_reconstruction_A5.md`, 06:54 PT; other proofs of Propositions 3.1, 4.1, 4.2, 5.2 and Lemma 6.1) confirm Theorem 8. The theorem was stated as conditional on the Gaussian bound (1.1). This bound is Theorem 7(g) of `../boltzmann-shock-profiles-2/constructor_A.md`; it has now passed a hostile audit (07:09 PT) and a blind reconstruction (07:27 PT), so the condition is removed (W1): Theorem 8 is **verified**. F1, F2, W1–W4 are the numbers of the audit.

1. **F1 (proof of Proposition 6.2, (1); a case that is used in (3)).** Add: "For $\beta=0$: by $\mathsf P(0)$ $|\partial_x^iq(x,v)|\le Ce^{-\delta|x|\mathbf 1\{i\ge1\}}\sum_{i_1+i_2=i}Q^+(G_{i_1,0},G_{i_2,0})(v)$, and $Q^+(G,G')\in L^2(\langle v\rangle^kdv)$ for all $k$ by Lemma 5.1, since $|v-v_*|\le\langle v'\rangle+\langle v_*'\rangle$."
2. **F2 (remark after Theorem 8, polynomial weights).** In Section 5 put $F=\langle v\rangle^kf^*$, $k\ge1$, and use $\langle v\rangle^{k-1}|v-v_*|\le2(\langle v\rangle^2+\langle v_*\rangle^2)^{k/2}\le C_k(\langle v'\rangle^k+\langle v_*'\rangle^k)$; then $F\le C(\mathcal B(F,f^*)+\mathcal B(f^*,F))\le2C\,\mathcal B(F,F)$, which is (5.2). In Section 3 use $\langle v'\rangle\le\langle v\rangle\langle v_*\rangle$. The rest is unchanged.
3. **W2 (for which solutions).** The construction of $f$ is not used: Theorem 8 holds for every mild solution that is symmetric about the axis, has the fluxes $J$ and satisfies (1.1) and (1.2). By `../boltzmann-shock-profiles-2/blind_reconstruction_A.md`, 6.6, this is the case for every solution as in A2, Theorem 5(a)–(c), whose density is in $L^2_{loc}(\mathbb R)$.
4. **W3 (Section 8).** For weak shocks only the derivatives in $x$ are known (G. Métivier, K. Zumbrun, Theorem 1.1); we found no statement on derivatives in $v$.
5. **W4 (what remains open).** Uniqueness, monotonicity, stability, width, explicit rates; smoothness for $\gamma<1$.
6. *Addition of the blind reconstruction (its 9.1; one proof, not audited separately, not recorded):* one $\delta$ serves all $b<b_0$.

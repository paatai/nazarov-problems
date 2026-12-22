Curated by Paata Ivanisvili

# Varying the spectral measure: lower bounds for the variance of the nodal count from its mean (N225 Q2; N096, N088)

Constructor A, fourth file. Written 22 December 2026, 01:20–01:36 PT. It is independent of `constructor_A.md`, `constructor_A2.md` and `constructor_A3.md`.

**Status: PROVED (audit and blind reconstruction pending)** for Theorems D, E, F below. Theorem E contains a lower bound of order $R^2$ for the isotropic random plane wave **under a hypothesis that is open**; it is supported by numerical evidence (Section 9) and is not claimed.
**Not claimed:** any unconditional statement for the isotropic plane wave or for spherical harmonics beyond `constructor_A2.md`.

---

## 1. Claims

$N_\ell(R;u)$ is the number of connected components of $\{u=\ell\}$ that are contained in the open disc $B_R=\{|x|<R\}\subset\mathbb R^2$; $N(R;u)=N_0(R;u)$. $\xi(\theta)=(\cos\theta,\sin\theta)$. $\mathcal A$ is the set of all $a\in C^\infty(\mathbb R)$, $a>0$, with $a(\theta+\pi)=a(\theta)$. For $a\in\mathcal A$, $F_a$ is the centred stationary Gaussian random function on $\mathbb R^2$ with
$$\mathbb E F_a(x)F_a(y)=\frac1{2\pi}\int_0^{2\pi}a(\theta)\cos(\xi(\theta)\cdot(x-y))\,d\theta .$$
So $F_1$ is the random plane wave. $\nu(a)=\lim_{R\to\infty}\mathbb EN(R;F_a)/(\pi R^2)$ (it exists, Lemma 5.1).

> **Theorem D.** (i) $\inf_{b\in\mathcal A}\nu(b)=0<\nu(1)$. (ii) Let $a_0,b\in\mathcal A$ with $\nu(a_0)\ne\nu(b)$ (for instance $a_0=1$ and $\nu(b)<\nu(1)$), and $a_s=(1-s)a_0+sb$ for $s\in[0,1]$. Then the set of all $s\in(0,1)$ with $\liminf_{R\to\infty}R^{-3}\operatorname{Var}N(R;F_{a_s})>0$ contains a Lebesgue measurable set of positive measure.
>
> **Theorem E.** Let $b\in C^\infty(\mathbb R)$ be real with $b(\theta+\pi)=b(\theta)$. There are $C,R_0<\infty$ and $\varepsilon_0>0$, depending on $b$, such that for $R\ge R_0$ and $0<\varepsilon\le\varepsilon_0$
> $$R^2\,|\nu(1+\varepsilon b)-\nu(1)|\le CR+C\,e^{CR\varepsilon^2}\big(\operatorname{Var}N(R;F_1)\big)^{1/2}.\tag{1.1}$$
> Hence: if $\liminf_{\varepsilon\to0+}\varepsilon^{-2}|\nu(1+\varepsilon b)-\nu(1)|>0$ for some $b$, then $\operatorname{Var}N(R;F_1)\ge cR^2$ for all large $R$, $c>0$. If only the $\limsup$ is positive, this holds for a sequence $R=R_i\to\infty$.
>
> **Theorem F.** Let $\rho\ge0$ be an even function on $\mathbb R^2$, not a.e. $0$, such that the distribution $\xi\cdot\nabla\sqrt\rho$ is a function and
> $$\int_{\mathbb R^2}(1+|\xi|^{10})\big(\rho+(\xi\cdot\nabla\sqrt\rho)^2\big)\,d\xi<\infty .\tag{1.2}$$
> Let $F$ be the centred stationary Gaussian random function with spectral density $\rho$, $\mathbb EF(x)F(y)=\int\rho(\xi)\cos(\xi\cdot(x-y))d\xi$. For every $\ell\in\mathbb R$ there are $c>0$, $R_0$ with $\operatorname{Var}N_\ell(R;F)\ge cR^2$ for $R\ge R_0$.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Lemma 3.1 (Chapman–Robbins inequality for Hilbert–Schmidt perturbations) | [proved] |
| Lemmas 4.1, 4.2 (change of the count along a path of fields) | [proved] |
| Lemmas 5.1–5.4 (mean count of plane waves; comparison of $F_a$ and $F_{a'}$ in a disc) | [proved] |
| Theorems D, E (Section 6), Theorem F (Section 7) | [proved] |
| Hypothesis $\varepsilon^{-2}|\nu(1+\varepsilon b)-\nu(1)|\ge c$ | open; [numerical evidence], Section 9 |

*Idea.* If $P'$ is a second law for the field in $B_R$ with $\int(dP'/dP)^2dP\le C$, then the variance of the count under $P$ is at least $c\,|\mathbb E'N-\mathbb EN|^2$. So one needs laws $P'$ that are close to $P$ and for which the mean count is known to be different. The mean count is a quantity of the level of the law of large numbers: $\mathbb EN(R;F_a)=\nu(a)\pi R^2+O(R)$. A plane wave has about $R$ degrees of freedom in $B_R$. So its spectral density $a$ may be changed by a relative amount of order $R^{-1/2}$ at bounded cost.
- If the derivative of $\nu$ at $a$ in some direction is not $0$, the mean changes by $R^2\cdot R^{-1/2}=R^{3/2}$. This gives Theorem D: $\nu$ is a Lipschitz function on the path $a_s$ and not constant, so its derivative is not $0$ for a set of $s$ of positive measure.
- For the isotropic wave the first derivative of $\nu$ is $0$ by rotation invariance. A second derivative that is not $0$ changes the mean by $R^2\cdot R^{-1}=R$, the same order as the boundary term $O(R)$, but with a factor that can be made large. This is Theorem E.
- For a field with a spectral density, dilations are available: $F((1+\frac2R)\,\cdot)$ has in $B_R$ as many components as $F$ in $B_{R+2}$, on average at least $cR$ more than $F$ in $B_R$. If (1.2) holds, a small modification of this dilated field has a law in $B_R$ at bounded distance from the law of $F$. This is Theorem F.

---

## 3. Chapman–Robbins

Let $H$ be a real separable Hilbert space and $W$ an isonormal Gaussian process on $H$: $W(h)$, $h\in H$, are jointly centred Gaussian, linear in $h$, and $\mathbb EW(h)W(k)=\langle h,k\rangle$. For a bounded operator $B$ on $H$ let $W^B(h)=W((1+B)h)$.

**Lemma 3.1.** Let $B$ be a Hilbert–Schmidt operator with $\|B\|_{op}\le\frac18$. The law of the process $W^B$ is absolutely continuous with respect to the law of $W$. If $X=X(W)$ is a measurable functional with $\mathbb EX(W)^2<\infty$, then
$$|\mathbb EX(W^B)-\mathbb EX(W)|^2\le\operatorname{Var}X(W)\,\big(e^{5\|B\|_{HS}^2}-1\big).$$

*Proof.* $\mathbb EW^B(h)W^B(k)=\langle(1+S)h,k\rangle$ with $S=B+B^*+B^*B$. $S$ is self-adjoint and Hilbert–Schmidt, $\|S\|_{op}\le\frac14+\frac1{64}<\frac3{10}$ and $\|S\|_{HS}\le\frac{17}8\|B\|_{HS}$. Let $(e_i)$ be an orthonormal basis of eigenvectors, $Se_i=\sigma_ie_i$. The process $W$ is determined by the independent standard Gaussian variables $W(e_i)$, and the variables $W^B(e_i)$ are independent centred Gaussian with variances $1+\sigma_i$. The density of $N(0,1+\sigma)$ with respect to $N(0,1)$ is $L_\sigma(x)=(1+\sigma)^{-1/2}\exp\frac{\sigma x^2}{2(1+\sigma)}$, and for $|\sigma|<1$
$$\int L_\sigma^2\,dN(0,1)=\frac1{1+\sigma}\Big(1-\frac{2\sigma}{1+\sigma}\Big)^{-1/2}=(1-\sigma^2)^{-1/2}\le e^{\sigma^2}\qquad(\sigma^2\le\tfrac34).$$
As $\sum\sigma_i^2<\infty$, the products $\prod_{i\le m}L_{\sigma_i}$ are a martingale that is bounded in $L^2$; it converges in $L^2$ to the density $L$ of the law of $W^B$, and $\mathbb EL^2\le\exp(\sum\sigma_i^2)\le e^{5\|B\|_{HS}^2}$. Finally $\mathbb EX(W^B)-\mathbb EX(W)=\mathbb E[(X-\mathbb EX)(L-1)]$ and $\mathbb E(L-1)^2=\mathbb EL^2-1$. $\square$

---

## 4. The count along a path of fields

**Lemma 4.1 (deterministic).** Let $u_0,u_1\in C^3(\mathcal U)$, $\mathcal U$ a neighbourhood of $\overline{B_R}$, $\ell\in\mathbb R$, $u_t=(1-t)u_0+tu_1$. For $t\in[0,1]$ let $Y(t,x)=(u_t(x)-\ell,\nabla u_t(x))\in\mathbb R^3$, $x\in\overline{B_R}$, and $Y_\partial(t,x)=(u_t(x)-\ell,\partial_\tau u_t(x))\in\mathbb R^2$, $x\in\partial B_R$, where $\partial_\tau$ is the derivative with respect to arc length on $\partial B_R$. Assume that all zeros $(t,x)$ of $Y$ satisfy $0<t<1$, $|x|<R$, all zeros of $Y_\partial$ satisfy $0<t<1$, and that at every zero of $Y$ and of $Y_\partial$ the Jacobian determinant is not $0$. Then both sets of zeros are finite, and
$$|N_\ell(R;u_1)-N_\ell(R;u_0)|\le\#\{\text{zeros of }Y\}+\#\{\text{zeros of }Y_\partial\}.$$

*Proof.* The zeros are isolated and form compact sets, so there are finitely many. At a zero of $Y$ we have $\nabla u_t=0$, so the Jacobian is $\pm\,\partial_tu_t\det\nabla^2u_t$; at a zero of $Y_\partial$ we have $\partial_\tau u_t=0$, and the Jacobian is $\partial_tu_t\,\partial_\tau^2u_t$. Let $Z_t=\{u_t=\ell\}\cap\overline{B_R}$. If $t$ is not the first coordinate of a zero of $Y$ or $Y_\partial$ ("$t$ is regular"), then $Z_t$ is a compact one-dimensional manifold with boundary $Z_t\cap\partial B_R$, transversal to $\partial B_R$, and $N_\ell(R;u_t)$ is the number of the components of $Z_t$ that do not meet $\partial B_R$ (these are closed curves, and they are components of $\{u_t=\ell\}$).

*Step 1: regular times.* Let $I\subset[0,1]$ be a compact interval of regular times. There is a $C^1$ vector field $X(t,x)$ on $I\times\overline{B_R}$, tangent to $\partial B_R$ on $\partial B_R$, with $\partial_tu_t+X\cdot\nabla u_t=0$ on a neighbourhood of $\{(t,x):x\in Z_t\}$: near interior points of $Z_t$ take a multiple of $\nabla u_t$, near points of $Z_t\cap\partial B_R$ take $X$ tangential to the circles $|x|=\mathrm{const}$, which is possible because $\partial_\tau u_t\ne0$; use a partition of unity (the condition is affine in $X$). The flow of $X$ maps the sets $Z_t$, $t\in I$, onto each other and preserves $\partial B_R$. So $N_\ell(R;u_t)$ is constant on $I$.

*Step 2: a time $t_*$ that is not regular.* Let $p_1,\dots,p_k$ be the points $x$ for which $(t_*,x)$ is a zero of $Y$ or $Y_\partial$. No $p_i$ belongs to both kinds, because zeros of $Y$ have $|x|<R$. Let $D_1,\dots,D_k$ be small disjoint closed discs with centres $p_i$, contained in $B_R$ if $|p_i|<R$. If the discs are small and then $\tau_1>0$ is small, the following holds for $|t-t_*|\le\tau_1$. On $\overline{B_R}\setminus\bigcup\operatorname{int}D_i$ there are no zeros of $Y$ and $Y_\partial$, $Z_t$ is transversal to the circles $\partial D_i$, and $Z_t\cap\partial D_i\cap\partial B_R=\emptyset$; so by the argument of Step 1 (with $X$ tangent also to $\partial D_i$) the parts of $Z_t$ outside the discs are isotopic to each other for all these $t$. In the discs we have:

(a) *$|p_i|<R$, $\det\nabla^2u_{t_*}(p_i)>0$.* In $D_i$ the function $u_t$ is strictly convex or strictly concave with one critical point, whose critical value $c(t)$ satisfies $c(t_*)=\ell$, $c'(t_*)=\partial_tu_{t_*}(p_i)\ne0$. So $Z_t\cap D_i$ is empty on one side of $t_*$ and one closed curve on the other side.

(b) *$|p_i|<R$, $\det\nabla^2u_{t_*}(p_i)<0$.* By the Morse lemma with a parameter, $u_t=c(t)+y_1^2-y_2^2$ in suitable coordinates, $c(t_*)=\ell\ne c(t)$ for $t\ne t_*$. $Z_t$ meets $\partial D_i$ in four points, $Z_t\cap D_i$ consists of two arcs, and the two arcs join these points in one of two ways, according to the sign of $c(t)-\ell$.

(c) *$|p_i|=R$.* Then $\nabla u_{t_*}(p_i)\ne0$ is normal to $\partial B_R$. In $D_i$ the set $\{u_t=\ell\}$ is one arc, which is a graph over $\partial B_R$ in the coordinates (arc length $\sigma$, signed distance to $\partial B_R$), given by a function $g_t(\sigma)$ with $g_{t_*}(0)=g_{t_*}'(0)=0$, $g_{t_*}''(0)\ne0$ and $\partial_tg_t(0)\ne0$ at $t=t_*$; this is what the non-vanishing of $\partial_\tau^2u_t$ and $\partial_tu_t$ means. So on one side of $t_*$ the arc does not meet $\partial B_R$, and on the other side it meets $\partial B_R$ in two points. If the arc for $t_*$ lies outside $B_R$, then $Z_t\cap D_i$ is empty or an arc with both ends on $\partial B_R$; the components of $Z_t$ that do not meet $\partial B_R$ are not affected. If the arc for $t_*$ lies in $\overline{B_R}$, then $Z_t\cap D_i$ is on one side of $t_*$ an arc with both ends on $\partial D_i$, and on the other side two arcs, each with one end on $\partial D_i$ and one on $\partial B_R$; so at most one component stops, or starts, to be a component that does not meet $\partial B_R$.

We pass from $Z_{t_*-\tau_1}$ to $Z_{t_*+\tau_1}$ by changing the arcs in one disc after the other. In case (a) the number of components that do not meet $\partial B_R$ ("closed components") changes by $1$, in case (c) by at most $1$. In case (b) let $M$ be the union of the components that pass through $D_i$. Before the change $M$ consists of one or two components, and after the change as well. If there were two closed components, there is one afterwards (they are merged); by symmetry two closed components can arise only from one closed component. If $M$ contains a component that meets $\partial B_R$, then $M$ contains such a component also afterwards, because the points of $M\cap\partial B_R$ are not changed; so before and after the change there is at most one closed component in $M$. So the number of closed components changes by at most $1$ in all cases. $\square$

**Lemma 4.2 (random).** Let $m\ge1$ and $\ell\in\mathbb R$. There is $C=C(m,\ell)$ with the following property. Let $R\ge1$, $\kappa\ge0$, and let $(U_0,U_1)$ be jointly Gaussian centred random functions on a neighbourhood of $\overline{B_R}$ with $C^3$ paths such that for all $x\in\overline{B_R}$ and $t\in[0,1]$, with $U_t=(1-t)U_0+tU_1$,

(a) $\mathbb E|\partial^\alpha U_i(x)|^2\le m$ for $|\alpha|\le2$, $i=0,1$; (b) $\det\operatorname{Cov}(U_t(x),\nabla U_t(x))\ge\frac1m$; (c) $\mathbb E|U_1(x)-U_0(x)|^2\le\kappa^2$.

Then $\mathbb E|N_\ell(R;U_1)-N_\ell(R;U_0)|\le C\kappa R^2$ and $\mathbb EN_\ell(R;U_i)\le CR^2$.

*Proof.* Define $Y,Y_\partial$ as in Lemma 4.1 with $U_t$ in place of $u_t$. $Y$ is, for $(t,x)$ in a neighbourhood of $[0,1]\times\overline{B_R}$, a Gaussian field with values in $\mathbb R^3$ and with $C^2$ paths. By (a), (b) the covariance matrix of $Y(t,x)$ is bounded and has a determinant bounded from below; so its density is bounded by $C$. The same holds for $Y_\partial$: the covariance matrix of $(U_t,\partial_\tau U_t)(x)$ is a principal minor of that of $(U_t,\nabla U_t)(x)$ in a suitable basis, and its determinant is at least $\frac1{m\cdot m'}$ with $m'$ a bound for the remaining diagonal entry. Hence almost surely all zeros of $Y$ and of $Y_\partial$ have a non-vanishing Jacobian (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Proposition 6.5: a field $\mathbb R^d\to\mathbb R^d$ with $C^2$ paths and locally bounded densities has almost surely no degenerate zeros), and $Y$ has no zeros on the two-dimensional sets $\{0,1\}\times\overline{B_R}$ and $[0,1]\times\partial B_R$, $Y_\partial$ no zeros on the one-dimensional sets $\{0,1\}\times\partial B_R$ (Bulinskaya's lemma; Adler–Taylor, *Random Fields and Geometry*, Lemma 11.2.10). So Lemma 4.1 applies almost surely. By the Kac–Rice formula (Azaïs–Wschebor, Theorem 6.2)
$$\mathbb E\,\#\{\text{zeros of }Y\}=\int_0^1\!\!\int_{B_R}\mathbb E\big[|\partial_tU_t(x)|\,|\det\nabla^2U_t(x)|\ \big|\ U_t(x)=\ell,\nabla U_t(x)=0\big]\,p_{t,x}\,dx\,dt,$$
where $p_{t,x}\le C$ is the density of $(U_t,\nabla U_t)(x)$ at $(\ell,0)$. Here $\partial_tU_t=U_1-U_0=:V$. Given the condition, $V(x)$ is Gaussian with variance at most $\kappa^2$ and mean $\operatorname{Cov}(V,\mathcal Z)\operatorname{Cov}(\mathcal Z)^{-1}(\ell,0)^T$, $\mathcal Z=(U_t,\nabla U_t)(x)$, which is at most $C\kappa$ in modulus because $|\operatorname{Cov}(V,\mathcal Z)|\le C\kappa$. In the same way the conditional second moment of $\det\nabla^2U_t(x)$ is at most $C$. By the Cauchy–Schwarz inequality the integrand is at most $C\kappa$. In the same way $\mathbb E\#\{\text{zeros of }Y_\partial\}\le C\kappa R$; here the Jacobian is $V\,\partial_\tau^2U_t$. This proves the first claim. For the second one, let $\gamma$ be a component of $\{U_i=\ell\}$ that is contained in $B_R$, and let $x\in\gamma$ be a point with the largest second coordinate. Almost surely $\gamma$ is a regular closed curve, so $\partial_1U_i(x)=0$. Hence $N_\ell(R;U_i)$ is at most the number of zeros of $(U_i-\ell,\partial_1U_i)$ in $B_R$, and by the Kac–Rice formula the mean of this number is at most $CR^2$. $\square$

---

## 5. Plane waves

Let $H=\{h\in L^2([0,2\pi),\frac{d\theta}{2\pi};\mathbb C):h(\theta+\pi)=\overline{h(\theta)}\}$, a real Hilbert space with $\langle h,k\rangle=\frac1{2\pi}\int h\bar k\,d\theta$ (this is real on $H$), and $W$ an isonormal process on $H$. For a real function $c$ with $c(\theta+\pi)=c(\theta)$ let $h_x^c(\theta)=c(\theta)e^{-ix\cdot\xi(\theta)}$; then $h^c_x\in H$, because $\xi(\theta+\pi)=-\xi(\theta)$. For $a\in\mathcal A$ we realize $F_a$ as $F_a(x)=W(h_x^{\sqrt a})$. Multiplying $a$ by a positive constant does not change $N(R;F_a)$ and $\nu(a)$.

**Lemma 5.1 (mean count).** For $a\in\mathcal A$ the limit $\nu(a)$ exists, and $0\le\nu(a)\pi R^2-\mathbb EN(R;F_a)\le2R$ for all $R>0$. Moreover $N(R;F_a)\le R^2$ almost surely.

(The first statement with an absolute constant instead of $2$, for squares, is Proposition 1.1 of Kurlberg–Wigman, Adv. Math. 330 (2018).)

*Proof.* Let $\gamma$ be a component of $\{F_a=0\}$ contained in $B_R$. Almost surely $0$ is a regular value, so $\gamma$ is a smooth closed curve. The nodal domain that lies inside $\gamma$ and has $\gamma$ in its boundary has $\gamma$ as its outer boundary; different $\gamma$ have different such domains. Its first Dirichlet eigenvalue is $1$, because $\Delta F_a=-F_a$, so by the Faber–Krahn inequality its area is at least $\pi j^2>\pi$ ($j$ the first zero of $J_0$). So $N(R;F_a)\le R^2$.
For $x\in\mathbb R^2$ let $N(x,r)$ be the number of components contained in $B(x,r)$ and $N^*(x,r)$ the number of those components contained in $B_R$ that meet $B(x,r)$. For a curve $\gamma$ the set $\{x:\gamma\subset B(x,r)\}$ has area at most $\pi r^2$, and $\{x:\gamma\cap B(x,r)\ne\emptyset\}$ has area at least $\pi r^2$. Hence for $r<R$
$$\frac1{\pi r^2}\int_{B_{R-r}}N(x,r)\,dx\le N(R;F_a)\le\frac1{\pi r^2}\int_{B_{R+r}}N^*(x,r)\,dx .$$
A component that meets $B(x,r)$ and is not contained in it meets $\partial B(x,r)$. Let $g(\sigma)$ be $F_a$ on $\partial B(x,r)$ as a function of arc length. Its variance $v$ is constant, so $g(\sigma)$ and $g'(\sigma)$ are independent, and $\mathbb Eg'^2\le v$ since $|\xi|=1$. By Rice's formula the mean number of zeros of $g$ is $\frac1\pi\int(\mathbb Eg'^2/v)^{1/2}d\sigma\le2r$. So $\mathbb EN^*(x,r)\le\mathbb EN(x,r)+2r$. Let $G(r)=\mathbb EN(r;F_a)/(\pi r^2)$; by stationarity $\mathbb EN(x,r)=\pi r^2G(r)$, and
$$(1-\tfrac rR)^2G(r)\le G(R)\le(1+\tfrac rR)^2\Big(G(r)+\frac2{\pi r}\Big).$$
$G$ is bounded. For fixed $r$ and $R\to\infty$ we get $G(r)\le\liminf G\le\limsup G\le G(r)+\frac2{\pi r}$. With $r\to\infty$ the limit $\nu(a)$ of $G$ exists, and then $G(r)\le\nu(a)\le G(r)+\frac2{\pi r}$ for every $r$. $\square$

**Lemma 5.2 (Lipschitz continuity).** Let $m\ge1$. There is $C=C(m)$ with $|\nu(a)-\nu(a')|\le C\|\sqrt a-\sqrt{a'}\|_\infty$ for all $a,a'\in\mathcal A$ with values in $[\frac1m,m]$.

*Proof.* Apply Lemma 4.2 to $U_0=F_a$, $U_1=F_{a'}$ (with the same $W$), $\ell=0$. $U_t(x)=W(h_x^c)$ with $c=(1-t)\sqrt a+t\sqrt{a'}\in[m^{-1/2},m^{1/2}]$. So (a) holds with a constant that depends on $m$. $U_t(x)$ and $\nabla U_t(x)$ are uncorrelated by the symmetry $\theta\mapsto\theta+\pi$, and $\operatorname{Cov}\nabla U_t(x)=\frac1{2\pi}\int c^2\,\xi\otimes\xi\,d\theta\ge\frac1{2m}I$; this gives (b). (c) holds with $\kappa=\|\sqrt a-\sqrt{a'}\|_\infty$. So $|\mathbb EN(R;F_a)-\mathbb EN(R;F_{a'})|\le C\kappa R^2$. Divide by $\pi R^2$ and let $R\to\infty$. $\square$

**Lemma 5.3 (comparison in a disc).** Let $a\in\mathcal A$, let $\mathcal B$ be a set of real functions $\beta\in C^\infty(\mathbb R)$ with $\beta(\theta+\pi)=\beta(\theta)$, $\|\beta\|_\infty\le\frac18$, that is bounded in $C^k$ for every $k$. There is $C=C(a,\mathcal B)$ such that for all $\beta\in\mathcal B$, $a'=a(1+\beta)^2$ and $R\ge1$
$$|\mathbb EN(R;F_{a'})-\mathbb EN(R;F_a)|\le\big(\operatorname{Var}N(R;F_a)\big)^{1/2}\exp(50R\|\beta\|_\infty^2)+C .$$

*Proof.* Let $M$ be the smallest integer $\ge3R$, and let $P$ be the projection $\sum_kc_ke^{ik\theta}\mapsto\sum_{|k|\le M}c_ke^{ik\theta}$. The condition $h(\theta+\pi)=\overline{h(\theta)}$ means $(-1)^kc_k=\overline{c_{-k}}$, so $P$ maps $H$ to $H$. Multiplication by $\beta$ maps $H$ to $H$ as well. Let $Bh=P(\beta\,Ph)$. Then $\|B\|_{op}\le\frac18$. The complexification of $H$ is $L^2([0,2\pi);\mathbb C)$, so the Hilbert–Schmidt norm of $B$ on $H$ may be computed there: $\|B\|_{HS}^2\le\sum_{|k|\le M}\|\beta e^{ik\theta}\|^2\le(2M+1)\|\beta\|_\infty^2\le9R\|\beta\|_\infty^2$. Let
$$F'(x)=W((1+B)h_x^{\sqrt a}),\qquad F_{a'}(x)=W((1+\beta)h_x^{\sqrt a}).$$
(The second formula is the realization of $F_{a'}$ with $\sqrt{a'}=(1+\beta)\sqrt a$.) By Lemma 3.1 with $X=N(R;F_a)$, which is bounded by Lemma 5.1,
$$|\mathbb EN(R;F')-\mathbb EN(R;F_a)|\le(\operatorname{Var}N(R;F_a))^{1/2}e^{\frac52\cdot9R\|\beta\|_\infty^2}.\tag{5.1}$$
*$F'$ and $F_{a'}$ are almost equal in $B_R$.* We have $\beta h-P(\beta Ph)=(1-P)(\beta h)+P(\beta(1-P)h)$. So for $|x|\le R$ and $|\alpha|\le2$, $\mathbb E|\partial^\alpha(F_{a'}-F')(x)|^2$ is bounded by a sum of terms $2\|(1-P)(c\,e^{-ix\cdot\xi(\theta)})\|^2$, where $c$ runs through the functions $\beta\sqrt a\,(-i\xi)^\alpha$ and $\sqrt a\,(-i\xi)^\alpha$, which are bounded in $C^k$ for every $k$. The Fourier coefficient of $e^{-ix\cdot\xi(\theta)}$ of order $k$ has the modulus $|J_k(|x|)|\le\frac{(R/2)^{|k|}}{|k|!}\le(\frac{eR}{2|k|})^{|k|}\le(\frac e4)^{|k|}$ for $|k|\ge2R$. The Fourier coefficients of $c$ of order $k$ are at most $C|k|^{-6}$. A coefficient of the product of order $|k|>3R$ is a sum of products of two coefficients, one of order $\ge2R$ of the exponential or one of order $\ge R$ of $c$, hence it is at most $C|k|^{-5}$. So
$$\mathbb E|\partial^\alpha(F_{a'}-F')(x)|^2\le CR^{-9}\qquad(|x|\le R,\ |\alpha|\le2).$$
For $R\ge R_0$, $R_0$ depending on $a,\mathcal B$, Lemma 4.2 applies to $U_0=F'$, $U_1=F_{a'}$ with $\kappa=CR^{-4}$: (b) holds for $F_{a'}$, as in the proof of Lemma 5.2, hence for all $U_t$ if $R_0$ is large. ($F'$ has smooth paths, since its law is absolutely continuous with respect to that of $F_a$.) So $|\mathbb EN(R;F')-\mathbb EN(R;F_{a'})|\le C$. For $R\le R_0$ this holds because all counts are at most $R^2$ (also $F'$ satisfies $\Delta F'=-F'$, so the bound of Lemma 5.1 applies to it). Together with (5.1) this is the claim. $\square$

**Lemma 5.4.** $\nu(1)>0$, and $\inf_{b\in\mathcal A}\nu(b)=0$.

*Proof.* *$\nu(1)>0$* is due to Nazarov and Sodin. (Proof: by Lemma 5.1, $\nu(1)\ge\mathbb EN(3;F_1)/(9\pi)$. The function $J_0(|x|)$ belongs to the Cameron–Martin space of $F_1$, so $F_1$ is with positive probability $C^1$-close to it on $\overline{B_3}$. As $J_0(|x|)$ vanishes on the circle $|x|=j<3$ and has a non-zero gradient there, $N(3;F_1)\ge1$ in this case.)
*The infimum.* Let $b_i\in\mathcal A$ with $\frac1{2\pi}\int b_i=1$ converge weakly, as measures $b_i\frac{d\theta}{2\pi}$ on the circle, to $\frac12(\delta_0+\delta_\pi)$. On every disc the covariance functions of $F_{b_i}$ converge with all derivatives, uniformly, to $\cos(x_1-y_1)$, which is the covariance of $u=\zeta_1\cos x_1+\zeta_2\sin x_1$ with independent standard Gaussian $\zeta_1,\zeta_2$. So $F_{b_i}\to u$ in law in $C^1(\overline{B_r})$, for every $r$. Almost surely $u=A\cos(x_1+\varphi)$, $A>0$. If $w$ is a function with $\|w-u\|_{C^1(\overline{B_r})}\le\frac A{10}$, then at the zeros of $w$ in $B_r$ we have $|\cos(x_1+\varphi)|\le\frac1{10}$ and $|\partial_1w|\ge\frac{9A}{10}-\frac A{10}>0$; a smooth closed curve in $\{w=0\}$ would have a point with the largest second coordinate, and there $\partial_1w=0$. So $N(r;w)=0$. Hence $N(r;F_{b_i})\to0$ in probability as $i\to\infty$, and as $N(r;F_{b_i})\le r^2$, $\mathbb EN(r;F_{b_i})\to0$. By Lemma 5.1 $\limsup_i\nu(b_i)\le\frac2{\pi r}$, for every $r$. So $\nu(b_i)\to0$. $\square$

---

## 6. Proofs of Theorems D and E

**Theorem D.** (i) is Lemma 5.4. (ii) Let $n(s)=\nu(a_s)$, $s\in[0,1]$. The functions $a_s$ have values in a fixed interval $[\frac1m,m]$, and $\|\sqrt{a_s}-\sqrt{a_{s'}}\|_\infty\le C|s-s'|$. By Lemma 5.2 $n$ is Lipschitz continuous. So $n$ is differentiable almost everywhere and $\int_0^1n'(s)ds=\nu(b)-\nu(a_0)\ne0$. Therefore the set $\{s\in(0,1):n'(s)\text{ exists},\ n'(s)\ne0\}$, which is measurable, has positive measure. Fix an $s$ in this set. For $R\ge R_0$ let $\tau=R^{-1/2}$, $a=a_s$, $a'=a_{s+\tau}=a(1+\beta)^2$ with $\beta=(a_{s+\tau}/a_s)^{1/2}-1$. These functions $\beta$ are bounded in every $C^k$, and $\|\beta\|_\infty\le C\tau$; so for large $R$, $\|\beta\|_\infty\le\frac18$ and $R\|\beta\|_\infty^2\le C$. By Lemma 5.1
$$|\mathbb EN(R;F_{a'})-\mathbb EN(R;F_a)|\ge\pi R^2|n(s+\tau)-n(s)|-2R\ge\frac{\pi}2|n'(s)|R^{3/2}-2R$$
for large $R$, and by Lemma 5.3 the left side is at most $C(\operatorname{Var}N(R;F_{a_s}))^{1/2}+C$. So $\operatorname{Var}N(R;F_{a_s})\ge cR^3$ for large $R$. $\square$

**Theorem E.** Let $\varepsilon_0>0$ be so small that for $0<\varepsilon\le\varepsilon_0$ the function $1+\varepsilon b$ is at least $\frac12$ and $\beta_\varepsilon=(1+\varepsilon b)^{1/2}-1$ satisfies $\|\beta_\varepsilon\|_\infty\le\frac18$. The functions $\beta_\varepsilon$ are bounded in every $C^k$ and $\|\beta_\varepsilon\|_\infty\le C\varepsilon$. By Lemmas 5.1 and 5.3 with $a=1$
$$\pi R^2|\nu(1+\varepsilon b)-\nu(1)|\le2R+|\mathbb EN(R;F_{1+\varepsilon b})-\mathbb EN(R;F_1)|\le2R+C+e^{CR\varepsilon^2}(\operatorname{Var}N(R;F_1))^{1/2},$$
which is (1.1). *Consequence.* Suppose $|\nu(1+\varepsilon b)-\nu(1)|\ge c_*\varepsilon^2$ for $0<\varepsilon\le\varepsilon_1$, $c_*>0$. Let $C$ be the constant in (1.1), $K=(2C+1)/c_*$ and $\varepsilon=(K/R)^{1/2}$. For large $R$, $\varepsilon\le\min(\varepsilon_0,\varepsilon_1)$ and
$$C e^{CK}(\operatorname{Var}N(R;F_1))^{1/2}\ge c_*KR-CR\ge R .$$
If the inequality $|\nu(1+\varepsilon b)-\nu(1)|\ge c_*\varepsilon^2$ holds only for a sequence $\varepsilon_i\to0$, take $R_i=K\varepsilon_i^{-2}$. $\square$

---

## 7. Proof of Theorem F

*Setting.* Let $g=\sqrt\rho\ge0$, $Dg=\xi\cdot\nabla g$ and $\hat g=g+Dg$; by (1.2) $(1+|\xi|^5)g$ and $(1+|\xi|^5)\hat g$ belong to $L^2(\mathbb R^2)$. (The hat is only a name.) Let $H=\{h\in L^2(\mathbb R^2;\mathbb C):h(-\xi)=\overline{h(\xi)}\}$, a real Hilbert space with $\langle h,k\rangle=\int h\bar k\,d\xi$, and $W$ an isonormal process on $H$. Let $h_x(\xi)=g(\xi)e^{-i\xi\cdot x}$; then $h_x\in H$ and $F(x)=W(h_x)$ has the covariance $\int\rho\cos(\xi\cdot(x-y))d\xi$. By (1.2) $F$ has derivatives of order $\le5$ in $L^2(\mathbb P)$, locally bounded, so its paths are locally in the Sobolev space $H^5\subset C^3$. The constants $C,c$ depend on $\rho$ and $\ell$ only.

*Dilations.* For $\lambda>0$ and $f\in L^2(\mathbb R^2)$ let $f_\lambda(\xi)=\lambda^{-1}f(\xi/\lambda)$. This is a strongly continuous group of unitary operators (in $\log\lambda$), and for $f$ with $Df\in L^2$ one has $\frac{d}{d\lambda}f_\lambda=-\lambda^{-1}(f+Df)_\lambda$ in $L^2$. So
$$g_\lambda-g=-\int_1^\lambda\hat g_\mu\,\frac{d\mu}\mu .\tag{7.1}$$
On almost every ray $\{r\omega:r>0\}$ the function $g$ is locally absolutely continuous in $r$, and $Dg=r\partial_rg$. A function of this kind has the derivative $0$ almost everywhere on its zero set. Hence
$$\hat g=0\quad\text{almost everywhere on }\{g=0\}.\tag{7.2}$$

**Step 1 (the dilated field has more components).** *There is $c_1>0$ with $\mathbb EN_\ell(R+2;F)-\mathbb EN_\ell(R;F)\ge c_1R$ for $R\ge1$.*
Let $e=\mathbb EN_\ell(1;F)$. *$e>0$:* the Cameron–Martin space of $F$ consists of the functions $x\mapsto\int h\,g\,e^{i\xi\cdot x}d\xi$, $h\in H$. It is dense in $C^1(\overline{B_1})$: a continuous linear functional on $C^1(\overline{B_1})$ that vanishes on it is a distribution $\mathcal T$ with compact support, $\widehat{\mathcal T}\,g=0$ almost everywhere, so the real-analytic function $\widehat{\mathcal T}$ vanishes on a set of positive measure, and $\mathcal T=0$. So $F$ is with positive probability arbitrarily close in $C^1(\overline{B_1})$ to the function $\ell+|x|^2-\frac14$, and then $\{F=\ell\}$ has a component close to the circle $|x|=\frac12$. *Counting:* the annulus $\{R<|x|<R+2\}$ contains at least $cR$ disjoint open discs of radius $1$. A component contained in one of them is contained in $B_{R+2}$ and not in $B_R$. By stationarity the difference in question is at least $cRe$.

Let $\lambda=1+\frac2R$ and $\tilde F(x)=W(h_x^\lambda)$ with $h^\lambda_x=g_\lambda e^{-i\xi\cdot x}$. The covariance of $\tilde F$ is $\int\lambda^{-2}\rho(\xi/\lambda)\cos(\xi\cdot(x-y))d\xi$, which is the covariance of $x\mapsto F(\lambda x)$. The components of $\{F(\lambda\,\cdot)=\ell\}$ in $B_R$ correspond to those of $\{F=\ell\}$ in $B_{\lambda R}=B_{R+2}$. So
$$\mathbb EN_\ell(R;\tilde F)-\mathbb EN_\ell(R;F)\ge c_1R\qquad(R\ge1).\tag{7.3}$$

**Step 2 (a field with a law close to that of $F$).** For $L\ge1$ let $E_L=\{\xi:g(\xi)>\frac1L,\ |\hat g(\xi)|\le L,\ |\xi|\le L\}$ and $\mathfrak a_L=-\mathbf 1_{E_L}\hat g/g$. This is a real even function, $|\mathfrak a_L|\le L^2$, and $\mathfrak a_L\in L^2(\mathbb R^2)$. By (7.2) and dominated convergence
$$r_L:=\|\hat g+\mathfrak a_Lg\|_{L^2}=\|\mathbf 1_{E_L^c}\hat g\|_{L^2}\to0\qquad(L\to\infty).\tag{7.4}$$
Let $\phi\in C_c^\infty(\mathbb R^2)$ be real, $0\le\phi\le1$, $\phi=1$ on $B_2$. Let $T_R$ be the operator on $H$ that corresponds under the inverse Fourier transform to the multiplication by $\phi(y/R)$, and let
$$Bh=\tfrac2R\,T_R(\mathfrak a_Lh),\qquad F''(x)=W((1+B)h_x).$$
$B$ maps $H$ to $H$. $\|B\|_{op}\le\frac{2L^2}R\le\frac18$ for $R\ge16L^2$. The operator $T_R\mathfrak a_L$ is the composition of a convolution with an $L^2$ kernel and of a multiplication by an $L^2$ function, so $\|T_R\mathfrak a_L\|_{HS}^2=(2\pi)^{-2}\|\phi(\cdot/R)\|_{L^2}^2\|\mathfrak a_L\|_{L^2}^2=R^2C_L'$ and
$$\|B\|_{HS}^2=4C_L',\qquad C_L'=(2\pi)^{-2}\|\phi\|^2_{L^2}\|\mathfrak a_L\|_{L^2}^2,\quad\text{independent of }R.\tag{7.5}$$

**Step 3 ($\tilde F$ and $F''$ are close).** *$\sup_{|x|\le R}\|h_x^\lambda-(1+B)h_x\|\le\frac2R\,(r_L+\eta_L(R))$ with $\eta_L(R)\to0$ as $R\to\infty$, for every fixed $L$.*
By (7.1), with $\lambda-1=\frac2R$,
$$h_x^\lambda-(1+B)h_x=-\frac2R(\hat g+\mathfrak a_Lg)e^{-i\xi\cdot x}-\int_1^\lambda\big(\mu^{-1}\hat g_\mu-\hat g\big)d\mu\;e^{-i\xi\cdot x}-\frac2R(T_R-1)\big(\mathfrak a_Lg\,e^{-i\xi\cdot x}\big).$$
The first term has the norm $\frac2Rr_L$. The second one has a norm of at most $\frac2R\sup_{1\le\mu\le\lambda}\|\mu^{-1}\hat g_\mu-\hat g\|$, and the supremum tends to $0$ as $R\to\infty$ by strong continuity. For the third one let $k\in L^2(\mathbb R^2)$ be the inverse Fourier transform of $\mathfrak a_Lg$ (normalized to be unitary); the inverse Fourier transform of $\mathfrak a_Lg\,e^{-i\xi\cdot x}$ is $k(\cdot-x)$, and since $1-\phi(y/R)=0$ for $|y|\le2R$, for $|x|\le R$
$$\|(T_R-1)(\mathfrak a_Lg\,e^{-i\xi\cdot x})\|^2\le\int_{|y|\ge2R}|k(y-x)|^2dy\le\int_{|z|\ge R}|k(z)|^2dz\to0 .$$

**Step 4 (their mean counts are close).** *There are $C$ (independent of $L$) and $R_0(L)$ with $\mathbb E|N_\ell(R;\tilde F)-N_\ell(R;F'')|\le C(r_L+\eta_L(R))R$ for $R\ge R_0(L)$.*
We apply Lemma 4.2 to $U_0=F''$, $U_1=\tilde F$. *Paths:* $\tilde F$ has $C^3$ paths like $F$, and so does $F''$, because its law is absolutely continuous with respect to the law of $F$ (Lemma 3.1). *(a):* for $|\alpha|\le2$, $\mathbb E|\partial^\alpha\tilde F(x)|^2\le\|\,|\xi|^{|\alpha|}g_\lambda\|^2\le C$ and $\mathbb E|\partial^\alpha F''(x)|^2=\|(1+B)((-i\xi)^\alpha h_x)\|^2\le4\|\,|\xi|^{|\alpha|}g\|^2\le C$. *(b):* the covariance matrix of $(F,\nabla F)(x)$ is $\operatorname{diag}(\int\rho,\int\rho\,\xi\otimes\xi)$, which is positive definite, because $\rho$ is not supported on a line. The norms $\|(-i\xi)^\alpha(h_x^\lambda-h_x)\|$ and $\|B((-i\xi)^\alpha h_x)\|\le\|B\|_{op}C$, $|\alpha|\le1$, tend to $0$ as $R\to\infty$ for fixed $L$, uniformly in $x$. So (b) holds for all $U_t$ with a constant that depends on $\rho$ only, if $R\ge R_0(L)$. *(c)* holds with $\kappa=\frac2R(r_L+\eta_L(R))$ by Step 3. Lemma 4.2 gives the claim.

**Step 5 (conclusion).** Let $C$ be the constant of Step 4. Fix $L$ with $Cr_L\le\frac{c_1}4$; then $C(r_L+\eta_L(R))\le\frac{c_1}2$ for large $R$. By (7.3) and Step 4
$$\mathbb EN_\ell(R;F'')-\mathbb EN_\ell(R;F)\ge\tfrac{c_1}2R .$$
If $\operatorname{Var}N_\ell(R;F)=\infty$, there is nothing to prove. Otherwise Lemma 3.1, applied to the functional $X(W)=N_\ell(R;F)$, and (7.5) show that the left side is at most $(\operatorname{Var}N_\ell(R;F))^{1/2}e^{10C_L'}$. So $\operatorname{Var}N_\ell(R;F)\ge\frac{c_1^2}4e^{-20C_L'}R^2$ for all large $R$. $\square$

---

## 8. Remarks

1. *What was used of the count.* Lemma 3.1 holds for every functional. Theorem F uses only that the count increases with the domain, that a disc of radius $1$ contains a component with positive probability, and Lemma 4.2. It holds in the same way for the number of components of $\{F\ge\ell\}$ contained in $B_R$ (Lemma 4.1 for these components is proved in the same way).
2. *Comparison with the results on the sheet N225.* Items (3) and (8) there give the order $R^d$ for fields $F=q*W$ in every dimension $d\ge2$ under pointwise bounds for $q$ and its derivatives. For $F=q*W$ the density $\sqrt\rho$ is a constant times $|\hat q|$, and $|\xi\cdot\nabla|\hat q||\le|\xi\cdot\nabla\hat q|$, where $\xi\cdot\nabla\hat q$ is the Fourier transform of $-2q-x\cdot\nabla q$. So (1.2) holds if $\partial^\alpha q$ and $\partial^\alpha(x\cdot\nabla q)$ belong to $L^2(\mathbb R^2)$ for $|\alpha|\le5$. This is the case if $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for $|\alpha|\le6$ with $\beta>2$: in the plane Theorem F contains item (3), for discs and for kernels with six derivatives. It is also the case if $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta-|\alpha|}$ for $|\alpha|\le6$ with $\beta>1$, for instance for $q=(1+|x|^2)^{-\beta/2}$, $1<\beta\le2$; and (1.2) holds for the Cauchy covariances $(1+|x|^2)^{-a/2}$, $0<a<2$, where $\sqrt\rho$ behaves like $|\xi|^{(a-2)/2}$ at $0$. These are two of the examples given for item (8). The last example given there, $q=(1+|x|^2)^{-\beta/2}\sum_m\cos(\eta_m\cdot x)$ with $\beta\le2$, is *not* covered: $\sqrt\rho$ is singular at the points $\pm\eta_m\ne0$, and $\xi\cdot\nabla\sqrt\rho\notin L^2$. Theorem F needs no pointwise decay. For example $\rho(\xi)=\chi(|\xi|)\mathbf 1\{\xi_1\xi_2>0\}$, $\sqrt\chi$ smooth with compact support, satisfies (1.2), while $q$ decays only like $|x|^{-1}$ along the coordinate axes. On the other hand Theorem F is for $d=2$ only and needs more derivatives, and (1.2) excludes densities with a jump in the radial direction, such as the density of the uniform measure on an annulus.
3. *Isotropic plane wave.* If $\nu$ is differentiable at $a=1$, its derivative is a rotation invariant linear functional of $b$, hence a multiple of $\int b$, and it is $0$ because $\nu(ca)=\nu(a)$. So the argument for Theorem D cannot give more than $R^2$ for $a=1$. In terms of the Wiener chaos expansion Theorem D detects the component of order $2$ of $N(R;F_a)$, and Theorem E would detect components of order $\ge4$.
4. *A consequence in the other direction.* If $\operatorname{Var}N(R;F_1)\le CR^2$ were known, (1.1) with $\varepsilon=R^{-1/2}$ would give $|\nu(1+\varepsilon b)-\nu(1)|\le C\varepsilon^2$: the Nazarov–Sodin constant would be differentiable at the uniform measure, with a second order remainder. From $\operatorname{Var}N(R;F_1)\le C_\gamma R^{10/3+\gamma}$ (sheet N225, item (2)) one gets $|\nu(1+\varepsilon b)-\nu(1)|\le C_\gamma\varepsilon^{2/3-\gamma}$ only, which is weaker than Lemma 5.2.
5. *Spherical harmonics.* The same argument with covariance operators $1+B$ on the space of spherical harmonics of degree $n$, $\|B\|_{HS}\le C$, gives $\operatorname{Var}N(f_n)\ge c\,|\mathbb EN(f_n^B)-\mathbb EN(f_n)|^2$. To use it as in Theorem E one has to know the mean count on the sphere with an error $O(n)$ for slowly varying local spectral measures. I have not done this, and nothing is claimed.

## 9. Numerical evidence for the hypothesis in Theorem E (not used in any proof)

Monte Carlo, own code (`code_A4/aniso.py`, `code_A4/varR.py` with outputs): squares of side $404$, $14$ grid points per wavelength, $1400$ directions; counted are the components of $\{F_a>0\}$ and $\{F_a<0\}$ on the grid that do not touch the boundary of the square. The same random coefficients are used for all $a$, so that differences have small errors.

*Second variation.* $\Delta_a$ is the difference of the mean number per unit area to the case $a=1$, multiplied by $4\pi$. (For $a=1$ the same quantity is $0.0582$.)

| $a$ | samples | $\Delta_a$ | $\Delta_a/\varepsilon^2$ |
|---|---|---|---|
| $1+0.5\cos2\theta$ | 200 | $-0.0069\pm0.0002$ | $-0.027$ |
| $1+0.95\cos2\theta$ | 200 | $-0.0255\pm0.0002$ | $-0.028$ |
| $1+0.5\cos4\theta$ | 60 | $-0.0039\pm0.0003$ | $-0.016$ |
| $1+0.95\cos4\theta$ | 60 | $-0.0131\pm0.0003$ | $-0.0145$ |
| $1+0.95\cos6\theta$ | 60 | $+0.0055\pm0.0004$ | $+0.006$ |

For $b=\cos2\theta$ and for $b=\cos4\theta$ the two quotients agree within the errors. This is what one expects if $\nu(1+\varepsilon b)-\nu(1)\approx c_b\varepsilon^2$ with $c_b<0$, and it supports the hypothesis in Theorem E. It is evidence only: values of $\varepsilon$ much smaller than $0.5$ are not resolved.

*Variance.* Sample variance of the count in squares of side $S$, divided by $S^2$ (bootstrap errors):

| $a$ | $S=101$ | $S=202$ | $S=404$ |
|---|---|---|---|
| $1$ | $0.0037\pm0.0001$ | $0.0046\pm0.0002$ | $0.0050\pm0.0006$ |
| $1+0.5\cos2\theta$ | $0.0043\pm0.0001$ | $0.0063\pm0.0003$ | $0.0100\pm0.0010$ |
| $1+0.95\cos2\theta$ | $0.0032\pm0.0001$ | $0.0049\pm0.0003$ | $0.0084\pm0.0008$ |

For the two anisotropic densities the quotient more than doubles from $S=101$ to $S=404$, as a contribution of order $S^3$ would require; for $a=1$ it grows much less.


## 10. Sanity checks and edge cases

1. *Theorem D and two waves.* For the limit measures with two or four atoms the count is of lower order, and nothing is claimed there: all $a_s$ in Theorem D are smooth and positive.
2. *Why $R^3$ and not more.* For $a\in\mathcal A$ a relative change of $a$ by $\tau$ costs $\exp(CR\tau^2)$, because about $R$ Fourier modes are seen in $B_R$. A Lipschitz function $\nu$ changes by at most $C\tau$. So the method gives at most $(R^2\cdot R^{-1/2})^2=R^3$. The upper bound $R^{7/2}$ of Beliaev–McAuley–Muirhead for the isotropic plane wave is above this.
3. *Theorem D at $a=1$.* It is not claimed that $s=0$ belongs to the set, and by Remark 3 of Section 8 the derivative at $s=0$ is $0$ if it exists.
4. *Theorem F for large $|\ell|$.* The constant $e$ in Step 1 is positive for every $\ell$, but tends to $0$ as $|\ell|\to\infty$. The claim is for fixed $\ell$.
5. *Singular laws.* For the Gaussian spectral density $\rho=e^{-|\xi|^2/2}$ the laws of $F$ and of $F(\lambda\,\cdot)$, $\lambda\ne1$, restricted to $B_R$ are mutually singular, because $F$ is real-analytic and its restriction to a disc determines $F$. This is why Step 2 replaces the dilated field by $F''$, where only the frequencies in $E_L$ are changed. The price is the error $r_L$, which is multiplied by $\kappa R^2\asymp R$ in Step 4, the same order as the gain $c_1R$, but with a small factor.
6. *Boundary terms.* In Theorem F the mean counts in $B_R$ and $B_{R+2}$ are compared directly, so no information on the error term in $\mathbb EN_\ell(R;F)=\nu\pi R^2+O(R)$ is needed. In Theorem E the error $O(R)$ is of the same order as the gain; the factor $K$ decides.

## 11. Match with the sheets

- **N225, Q2** ("Find the asymptotics of the variance of $N(R;F)$ … It is likely that under some assumptions, similar to those of Theorem 1, the variance … also grows as $\operatorname{vol}B(R)$"). Theorem F: the lower half of the volume order, for $d=2$, under a regularity condition on the spectral density only, at every level. Theorem D: for many anisotropic plane waves the variance at the nodal level is at least of order $R^3$, so it does *not* grow like $\operatorname{vol}B(R)$; here all assumptions of Theorem 1 of Nazarov and Sodin (no atoms, moments, not on a line) are satisfied. So some assumption beyond those of Theorem 1 is needed, also at level $0$. (At levels $\ell\ne0$ this was known for the isotropic plane wave: Beliaev–McAuley–Muirhead 2022.)
- **Question 2.26 of Beliaev–McAuley–Muirhead 2022** ("What is the order of $\operatorname{Var}(N_{\mathrm{LS}}(D_R,0))$ … for the RPW? Does it agree with the Bogomolny–Schmit prediction of order $R^2$?"): Theorem E gives the lower half of the order $R^2$ under the hypothesis on the second variation of $\nu$. The question stays open.
- **N096, N088.** Theorem E is a conditional statement for the plane wave, the local model of $f_n$. Its hypothesis concerns one function of one variable at $0$, not a limit $n\to\infty$ as in Corollary 3 of `constructor_A.md`. It does not transfer automatically to the sphere (Remark 5 of Section 8).

## 12. Novelty and credit

*Known.* The Chapman–Robbins inequality and its use for variances of component counts: Beliaev–McAuley–Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, Probab. Math. Phys. 3 (2022), 105–144, Theorem 2.15 (level shifts; for the random plane wave variance $\ge cR^3$ at levels $\ell\ne0$ where the mean density has a non-zero one-sided derivative). That a derivative of the mean density in a parameter gives a lower bound for fluctuations is their idea, and also the observation that about $R$ Fourier modes determine the plane wave in $B_R$ and that this produces the order $R^3$ (their Remark 2.16). Here the parameter is the spectral measure instead of the level, so the method works at level $0$, where the derivative in the level vanishes by symmetry. The mean count with error $O(R)$ and the continuity of $\nu$: Kurlberg–Wigman 2018. The existence of $\nu$: Nazarov–Sodin. Morse-type lemmas for the change of the count along a path and the Kac–Rice bound for the number of changes: Beliaev–McAuley–Muirhead 2020, 2022, 2025; the version here is proved from scratch. Volume-order lower bounds at every level for short-range fields: Beliaev–McAuley–Muirhead, Ann. Probab. 52 (2024), 882–922 (arXiv:2205.09085), Theorem 1.3, under strong decay and $\int q>0$, and items (3), (8) of the sheet N225 without the condition on $\int q$.
*New as far as I can tell:* Theorem D; inequality (1.1) and its consequence; Theorem F in the stated generality and the use of dilations.
*Searches (22 December 2026):* web search and arXiv listings for the Nazarov–Sodin constant, nodal components and variance, nodal domains and anisotropic waves, component counts of Gaussian fields, arithmetic random waves. Beliaev–McAuley–Muirhead (arXiv:2303.07823, Section 1) expect a variance of order $R^{d+1}$ for monochromatic waves at most levels, "with the possibility of anomalous levels with lower-order variance"; anisotropic waves are not discussed there.

## 13. Steps an auditor should attack hardest

1. Lemma 4.1: the three local pictures, in particular (c) at the boundary, and that several events at the same time $t_*$ are harmless.
2. Lemma 4.2: that the bound is linear in $\kappa=\sup(\mathbb E|U_1-U_0|^2)^{1/2}$ although only the difference of the values, not of the derivatives, is small.
3. Lemma 5.3: the reduction to $6R$ Fourier modes, the Hilbert–Schmidt norm on the real space $H$, and the order of the error terms.
4. Lemma 3.1: the constant, and that $N(R;F')$ is the same functional of the process $W^B$ as $N(R;F_a)$ is of $W$.
5. Theorem D: that $n(s)$ is Lipschitz (Lemma 5.2) and that the set of $s$ has positive measure; no regularity beyond this is used.
6. Theorem F, Step 3: formula (7.1), the property (7.2), and the uniformity in $|x|\le R$ of the third term; Step 4: that $C$ does not depend on $L$; Step 5: the order of the choices $c_1$, $C$, $L$, $R$.

## 14. Proposed sheet text for N225 (LaTeX)

```latex
\textbf{Theorem (anisotropic plane waves, nodal level).} For a smooth positive function $a$ on the unit circle with
$a(-\xi)=a(\xi)$ let $F_a$ be the stationary Gaussian field with spectral measure $a\,d\theta/2\pi$, and let $\nu(a)$ be the limit of
$\mathbb EN(R;F_a)/(\pi R^2)$. The function $\nu$ is not constant. If $\nu(a_0)\ne\nu(b)$, then for a set of $s\in(0,1)$ of positive measure
the field with $a_s=(1-s)a_0+sb$ satisfies $\operatorname{Var}N(R;F_{a_s})\ge c_sR^3$ for all large $R$. So the assumptions of Theorem~1 of
\cite{Sod16} do not imply that the variance grows as $\operatorname{vol}B(R)$, also at the nodal level.

\textbf{Remark (isotropic plane wave, conditional).} For every smooth $b$ with $b(-\xi)=b(\xi)$ and small $\varepsilon>0$
\[
R^2|\nu(1+\varepsilon b)-\nu(1)|\le CR+Ce^{CR\varepsilon^2}\bigl(\operatorname{Var}N(R;F)\bigr)^{1/2} .
\]
So if $|\nu(1+\varepsilon b)-\nu(1)|\ge c\varepsilon^2$ for one $b$ and all small $\varepsilon$, then $\operatorname{Var}N(R;F)\ge c'R^2$ for the
random plane wave. The hypothesis is open; numerical experiments support it for $b=\cos2\theta$.

\textbf{Theorem (spectral densities, $d=2$, every level).} Let the spectral measure of $F$ have a density $\rho$ with
$\int(1+|\xi|^{10})(\rho+(\xi\cdot\nabla\sqrt\rho)^2)\,d\xi<\infty$. Then for every $\ell\in\mathbb R$ the number of components of $\{F=\ell\}$ in
the disc of radius $R$ has variance at least $cR^2$ for all large $R$.

\emph{Proof in brief.} If a second law for the field in the disc has a bounded $\chi^2$-distance from the first one, then the square of the
difference of the mean counts is at most a constant times the variance. A plane wave has about $R$ degrees of freedom in the disc, so its
spectral density may be changed by a relative amount $R^{-1/2}$. The mean count is $\nu(a)\pi R^2+O(R)$, and $\nu$ is Lipschitz on the path
$a_s$ and not constant; at a point $s$ with $\nu'\ne0$ the mean changes by at least $cR^{3/2}$. For fields with a spectral density the
dilation by the factor $1+2/R$ increases the mean count by at least $cR$. The dilated field is modified at the frequencies at which its law is
too far from the original one; by a Kac--Rice estimate this changes the mean count by a small multiple of $R$ only.
```

## Errata after the audit

Added on 22 December 2026, 02:36 PT, when parts D and E were recorded. The text above is unchanged (md5 829282203fb0a0a31396692008af3cd4). No theorem, lemma or proof is affected. F1–F5 are the fixes of `audit_hostile_D.md`.

1. (F1; Section 12.) Theorem D (i), and the fact that $\nu$ is not constant, are known: P. Kurlberg and I. Wigman (Adv. Math. 330 (2018), 516–552, arXiv:1707.00766) prove that the constant depends continuously on the spectral measure (Theorem 1.3) and that it is $0$ for a measure on two antipodal points (Lemma 3.5). New as far as we can tell are Theorem D (ii), Theorem E and Theorem F.
2. (F2; Section 12, first sentence of "Known".) Beliaev, McAuley and Muirhead (Probab. Math. Phys. 3 (2022), 105–144, Theorems 2.7 and 2.15) do not use the Chapman–Robbins inequality. Their scheme is the one used here: change a parameter on which the mean count depends, and bound the distance of the two laws. Their parameter is the level (for the plane wave a level $\ell\ne0$, changed by multiplying the field by a constant); the distance is the total variation, with a lemma of Chatterjee.
3. (F3; Section 8, Remark 2.) "while $q$ decays only like $|x|^{-1}$ along the coordinate axes" is to be replaced by "while $q$ decays only like $|x|^{-1}$ in strips along the coordinate axes".
4. (F4; Section 8, Remark 3.) "So the argument for Theorem D cannot give more than $R^2$ for $a=1$" is to be replaced by "So the argument for Theorem D cannot give $R^3$ for $a=1$ if $\nu$ is differentiable there, and not more than $R^2$ if $\nu(1+\varepsilon b)-\nu(1)=O(\varepsilon^2)$".
5. (F5; Section 14.) The proposed sheet text is replaced by items (13)–(15) of the sheet N225. There the hypothesis of Theorem F contains that the distribution $\xi\cdot\nabla\sqrt\rho$ is a function, and the remark on the isotropic wave is marked as conditional.
6. Remarks (from Section 5 of the audit and from `blind_reconstruction_D.md`). The bound of Theorem D (ii) holds at every $s\in[0,1)$ with $\liminf_{\tau\to0+}\tau^{-1}|\nu(a_{s+\tau})-\nu(a_s)|>0$. Theorem F holds for the components of $\{F\ge\ell\}$ as well. In Theorem E the factor $e^{CR\varepsilon^2}$ may be replaced by $(e^{CR\varepsilon^2}-1)^{1/2}$. The hypothesis of Theorem F is satisfied, for instance, if the covariance function is a Schwartz function.

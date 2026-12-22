Curated by Paata Ivanisvili

# A linear lower bound: $\operatorname{Var}N(f_n)\ge c\,n$ (N096, goal (b); N088; N225 Q2)

Constructor A, fifth file. Written 22 December 2026, 01:37–01:45 PT. It improves Theorems B and B′ of `constructor_A2.md` by the factor $\log n$, and the proof is shorter. The file is self-contained.

**Status: PROVED (audit and blind reconstruction pending).** For random spherical harmonics of degree $n$ the variance of the number of nodal components is at least $c\,n$; for the random plane wave in a disc of radius $R$ it is at least $cR$. So the lower bound $n^\sigma$ of Nazarov and Sodin holds with $\sigma=1$.
**Not claimed:** anything of larger order (the conjectured order is $n^{2+o(1)}$), values of the constants, upper bounds.

---

## 1. Claims

$P_n$ is the Legendre polynomial with $P_n(1)=1$, $f_n$ the centred Gaussian random function on the unit sphere with covariance $P_n(x\cdot y)$, $N(f_n)$ the number of connected components of $\{f_n=0\}$. $F$ is the random plane wave, with covariance $J_0(|x-y|)$ on $\mathbb R^2$, and $N(R;F)$ the number of connected components of $\{F=0\}$ contained in the open disc $B_R=\{|x|<R\}$.

> **Theorem G.** There are $c>0$ and $n_0$ such that $\operatorname{Var}N(f_n)\ge c\,n$ for all $n\ge n_0$. The same holds for the number of nodal domains.
>
> **Theorem G′.** There are $c>0$ and $R_0$ such that $\operatorname{Var}N(R;F)\ge c\,R$ for all $R\ge R_0$.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Lemma 3.1 (the field at two points at distance $\ge1$) | [proved] |
| Lemma 4.1 (saddles with a loop) | [proved] |
| Lemma 5.1 (the count along a path of functions) | [proved] |
| Lemma 6.1 (Chapman–Robbins), Lemma 6.2 (the perturbation) | [proved] |
| Lemma 7.1 (number of marked saddles) | [proved] |
| Theorems G and G′ (Section 8) | [proved] |

*Idea.* As in `constructor_A2.md` write $f=\alpha f_1+\delta f_2$ with independent copies, now with $\delta=c_1/n$. Given $f_1$, there are about $\delta n^2=c_1n$ saddles $p$ of $f_1$ with $|f_1(p)|\le\delta$ at which one of the two resolutions of the crossing cuts off a small loop. For such *marked* saddles the sign of the critical value of $f$ near $p$, which is almost the sign of $\alpha f_1(p)+\delta f_2(p)$, enters the count additively. We compare the law of $f_2$ with a second law, which depends on $f_1$: the *variances* of the values $f_2(p)$ at the marked saddles are changed by the relative amount $\pm\tau$, $\tau=(\delta n^2)^{-1/2}$, with signs such that every loop becomes more likely. The changes at different saddles are almost orthogonal, so the second law is at bounded $\chi^2$-distance from the first one. The mean count increases by about $\tau\cdot\delta n^2=(\delta n^2)^{1/2}$ from the marked saddles. All other changes of the topology are counted with the Kac–Rice formula along the straight path between the two fields: their mean number is at most $C\delta n^{3/2}$, because the change of $f_2$ at a point $x$ away from the marked saddles is only of the order $\tau(\sum_pP_n(x\cdot p)^2)^{1/2}$. For $\delta=c_1/n$ the two numbers are $c\sqrt{c_1n}$ and $Cc_1\sqrt n$. If $c_1$ is small, the first one wins. By the Chapman–Robbins inequality the variance is at least a constant times $c_1n$.

---

## 3. Conventions; the field

*Two settings.* **(S)** $\mathbb X=\{x\in\mathbb R^3:|x|=\nu\}$, $\nu=\sqrt{n(n+1)}$, with geodesic distance $d$, $f(x)=f_n(x/\nu)$, $K(x,y)=P_n(\cos(d(x,y)/\nu))$, $\mathcal D=\mathbb X$, $N(u)$ the number of components of $\{u=0\}$, $\bar d(x,y)=\min(d(x,y),d(x,-y))$, $\sigma=(-1)^n$; so $f(-x)=\sigma f(x)$. **(P)** $\mathbb X=\mathbb R^2$, $f=F$, $K(x,y)=J_0(|x-y|)$, $n:=R$, $\mathcal D=B_R$, $N(u)=N(R;u)$, $\bar d(x,y)=d(x,y)=|x-y|$. In both cases $\Delta f=-f$, $\mathbb Ef(x)f(y)=K(x,y)$, and the area of $\mathcal D$ is between $n^2$ and $C n^2$. $\exp_x$ is the exponential map in some orthonormal basis of the tangent space at $x$ (in (P): $y\mapsto x+y$); derivatives of $u$ at $x$ are those of $u\circ\exp_x$ at $0$, and $B(x,r)$ are geodesic discs. $\mathcal H$ is the Hilbert space with reproducing kernel $K$ (in (S) the space of spherical harmonics of degree $n$), $k_x=K(x,\cdot)$; the linear functionals $u\mapsto\partial^\gamma u(x)$ on $\mathcal H$ are bounded, with norms $\le C_\gamma$ (Lemma 3.1(a)). $f$ is the standard Gaussian process on $\mathcal H$: for $h\in\mathcal H$ we write $\langle f,h\rangle$ for the Gaussian variable with $\langle f,k_x\rangle=f(x)$. $C,c$ are positive absolute constants; they do not depend on the number $c_1$ that is introduced in Section 7. "Large $n$" may depend on $c_1$.

**Lemma 3.1.** For large $n$:
(a) All derivatives of $K$ of order $\le6$ in $x$ and in $y$ are bounded by $C$, and $\iint_{\mathcal D\times\mathcal D}K^2\le Cn^3$. On sets $\{|y|,|y'|\le\varrho\}$ the functions $K(\exp_xy,\exp_xy')$ converge to $J_0(|y-y'|)$ with all derivatives, uniformly, as $n\to\infty$.
(b) The vector $(f,\nabla f)(x)$ has the covariance matrix $\operatorname{diag}(1,\frac12,\frac12)$.
(c) If $\bar d(x,y)\ge1$, then the vector $\mathcal Z=(f(x),\nabla f(x),f(y),\nabla f(y))$ has a density bounded by $C$, and $\mathbb E\big[|\nabla^2f(x)|^4+|\nabla^2f(y)|^4\,\big|\,\mathcal Z=\zeta\big]\le C(1+|\zeta|)^4$. The same holds for one point and $\mathcal Z=(f,\nabla f)(x)$.

*Proof.* (a) In (S), $K(x,y)=\Phi_n(|x-y|^2)$ with $\Phi_n(z)=\sum_{j\le n}\frac{(-1)^j}{(j!)^2}(\frac z4)^j\prod_{i<j}(1-\frac{i(i+1)}{\nu^2})$ (the hypergeometric formula for $P_n$, with $|x-y|^2=4\nu^2\sin^2\frac{d(x,y)}{2\nu}$). The coefficients are dominated by $4^{-j}(j!)^{-2}$ and converge to those of $J_0(\sqrt z)$; this gives the convergence. The bound for the derivatives follows from $|K|\le1$ and interior elliptic estimates for $\Delta u=-u$ in $x$ and in $y$. $\iint K^2=(4\pi\nu^2)^2/(2n+1)$ in (S), and in (P) $J_0(r)^2\le\frac C{1+r}$.
(b) $f$ and $\nabla f$ at $x$ are uncorrelated, $\operatorname{Cov}\nabla f(x)$ is a multiple of the identity by isotropy, and $\mathbb E|\nabla f|^2=-\mathbb Ef\Delta f=1$.
(c) By (a) it is enough to bound the determinant of $\Sigma=\operatorname{Cov}\mathcal Z$ from below. For the plane wave and $x\ne y$, $\Sigma$ is non-degenerate: since $J_0(|x-y|)$ is the mean of $e^{i\xi\cdot(x-y)}$ over the unit circle, a linear relation would mean $\lambda_0+i(\lambda_1\xi_1+\lambda_2\xi_2)+(\mu_0+i(\mu_1\xi_1+\mu_2\xi_2))e^{ir\xi_1}=0$ for all unit vectors $\xi=(\cos\zeta,\sin\zeta)$, $r=|x-y|$, with real coefficients; by analytic continuation it holds at $\zeta=\frac\pi2+it$, where $e^{ir\xi_1}=e^{r\sinh t}$ and $\xi_1=-i\sinh t$, $\xi_2=\cosh t$; $t\to+\infty$ gives $\mu_0=\mu_1=\mu_2=0$ and then $\lambda_0=\lambda_1=\lambda_2=0$. $\det\Sigma$ is continuous in $r$ and tends to $\frac1{16}$ as $r\to\infty$; so it is at least $c$ for $r\ge1$. In (S) the off-diagonal blocks are at most $C\bar d(x,y)^{-1/2}$ (the bound $|P_n(\cos\theta)|\le(\frac2{\pi n\sin\theta})^{1/2}$ and elliptic estimates), so $\det\Sigma\ge\frac1{32}$ for $\bar d\ge\varrho_0$, and for $1\le\bar d\le\varrho_0$ and large $n$ the claim follows from the convergence in (a) and from $f(-y)=\sigma f(y)$. Given $\mathcal Z=\zeta$ the second derivatives are Gaussian with bounded variances and means $O(|\zeta|)$. $\square$

---

## 4. Saddles with a loop

For $\varsigma\in\{\pm1\}$, a function $u$ on $\mathbb X$ and a point $p$ we say that $(u,p)$ *has the pattern* $\mathsf u$ *with sign* $\varsigma$ *and error* $\epsilon$ if $\|\varsigma\,u\circ\exp_p-\mathsf u\|_{C^3(\{|y|\le10\})}<\epsilon$ for some orthonormal basis of the tangent space at $p$.

**Lemma 4.1.** There are a function $\mathsf u$ on $\mathbb R^2$, which is a finite sum of functions $\cos\xi\cdot y$, $\sin\xi\cdot y$ with $|\xi|=1$, and numbers $\epsilon_0,c_3\in(0,\frac1{10})$, $C_3$ with $\mathsf u(0)=0$, $\nabla \mathsf u(0)=0$ and the following property. Let $v\in C^3(\{|y|\le10\})$ with $\|v-\mathsf u\|_{C^3}\le2\epsilon_0$. Then $v$ has exactly one critical point $y_v$ with $|y_v|\le9$ and $|v(y_v)|\le c_3$; $|y_v|\le\frac12$; it is a non-degenerate saddle, and $|v(y_v)-v(0)|\le C_3|\nabla v(0)|^2$. If $v(y_v)=0$, then $\{v=0\}$ contains a loop: a closed curve through $y_v$ in $\{|y|\le8\}$ that is smooth with $\nabla v\ne0$ except at $y_v$, where it leaves and returns along two different branches of $\{v=0\}$ that bound one of the two sectors of $\{v>0\}$ at $y_v$.

*Proof.* Let $w_0(y)=\cos y_2-\cos y_1=2\sin\frac{y_1+y_2}2\sin\frac{y_1-y_2}2$. $\nabla w_0$ vanishes exactly on $\pi\mathbb Z^2$, and both $w_0$ and $\nabla w_0$ vanish exactly on $\mathcal L=\{\pi k:k\in\mathbb Z^2,k_1+k_2\text{ even}\}$. The square $\mathcal S=\{|y_1-\pi|+|y_2|<\pi\}$ is a component of $\{w_0>0\}$; its corners $0,(\pi,\pi),(2\pi,0),(\pi,-\pi)$ belong to $\mathcal L$. Let $\mathcal L'=\mathcal L\cap\{0<|y|\le11\}$. There is a finite sum $w$ of functions $\cos\xi\cdot y,\sin\xi\cdot y$, $|\xi|=1$, with $w(0)=0$, $\nabla w(0)=0$, $w(z)=-1$ for $z\in\mathcal L'$. Otherwise there would be a non-trivial relation $\lambda_0+i(\lambda_1\xi_1+\lambda_2\xi_2)+\sum_{z\in\mathcal L'}\mu_ze^{i\xi\cdot z}=0$ with real coefficients on the unit circle, hence for $\xi=(\cos\zeta,\sin\zeta)$, $\zeta=\zeta_0+it$, $t\to\infty$; there $|e^{i\xi\cdot z}|=\exp(\frac{e^t}2|z|\sin(\zeta_0-\arg z)+O(e^{-t}))$, and for all but finitely many $\zeta_0$ the numbers $|z|\sin(\zeta_0-\arg z)$, $z\in\mathcal L'\cup\{0\}$, are different; so all coefficients vanish one after the other, beginning with the largest rate (the polynomial term belongs to $z=0$; it is $O(e^t)$, and it tends to $0$ only if $\lambda_0=\lambda_1=\lambda_2=0$).

Let $\mathsf u=w_0+\eta w$ with a small $\eta>0$, fixed now. Near $z\in\mathcal L'$ the only critical point of $\mathsf u$ is $z+O(\eta)$ with the value $-\eta+O(\eta^2)<0$, near $0$ it is $0$ with the value $0$, and off neighbourhoods of the points of $\mathcal L$ the function $|w_0|+|\nabla w_0|$ is bounded from below on $\{|y|\le10\}$. So $|\mathsf u|+|\nabla \mathsf u|\ge c$ on $\{r_0\le|y|\le10\}$ for every $r_0>0$, with $c=c(r_0)>0$. If $r_0<\frac12$ is small, the Hessian of $\mathsf u$ on $\{|y|\le2r_0\}$ is close to $\operatorname{diag}(1,-1)$. This gives all assertions on critical points for $\epsilon_0$ and $c_3$ small: in $\{r_0\le|y|\le9\}$ there is no critical point of $v$ with $|v|\le c_3$, in $\{|y|\le2r_0\}$ the gradient of $v$ is injective and has a zero $y_v$ with $|y_v|\le2|\nabla v(0)|$, and Taylor's formula gives the bound for $v(y_v)-v(0)$.

*The loop.* For $v=\mathsf u$: off small discs around its corners the boundary of $\mathcal S$ is a regular part of $\{w_0=0\}$, and $\{\mathsf u=0\}$ has regular arcs close to it. In a small disc around a corner $z\ne0$, $\mathsf u$ has one critical point, a saddle with a negative value. So $\{\mathsf u=0\}$ consists there of two arcs, each of which bounds one of the two components of $\{\mathsf u>0\}$ in this disc. One of these components is the corner of $\mathcal S$. Hence the arcs along the two sides of $\mathcal S$ at $z$ continue into each other. Following the boundary of $\mathcal S$ from $0$ along its four sides back to $0$ one obtains a curve in $\{|y|\le7\}$ that is a loop in the sense of the lemma; at $0$ it bounds the sector of $\{\mathsf u>0\}$ that contains the direction $e_1$. For general $v$ with $v(y_v)=0$: in a small disc around $y_v$ the Morse lemma describes $\{v=0\}$ as two branches that cross at $y_v$ and depend continuously on $v$ in $C^3$; outside this disc the loop of $\mathsf u$ is a compact regular arc of $\{\mathsf u=0\}$, transversal to the boundary of the disc, and $\{v=0\}$ has an arc close to it if $\epsilon_0$ is small. Together they form the loop of $v$. $\square$

---

## 5. The count along a path of functions

Let $u_t=(1-t)u_0+tu_1$, $t\in[0,1]$, with $C^3$ functions $u_0,u_1$ on $\mathbb X$ (in (P): on a neighbourhood of $\overline{B_R}$). Let $Y(t,x)=(u_t(x),\nabla u_t(x))\in\mathbb R^3$ for $x\in\overline{\mathcal D}$, and in (P) let $Y_\partial(t,x)=(u_t(x),\partial_su_t(x))\in\mathbb R^2$ for $x\in\partial B_R$, where $\partial_s$ is the derivative with respect to arc length on $\partial B_R$. A zero of $Y$ is called an *interior event*, a zero of $Y_\partial$ a *boundary event*. We say that the path is *generic* if all events have $0<t<1$, all interior events have $x\notin\partial B_R$, and the Jacobian determinants of $Y$ and $Y_\partial$ are not $0$ at the events.

**Lemma 5.1.** Let the path be generic. Then the number of events is finite, and one can assign to every event $\mathsf e$ a number $j(\mathsf e)\in\{-1,0,1\}$ such that
$$N(u_1)-N(u_0)=\sum_{\mathsf e}j(\mathsf e).$$
Moreover: let $\mathsf e=(t_*,p_*)$ be an interior event at which $p_*$ is a saddle of $u_{t_*}$, suppose that for some $\varsigma\in\{\pm1\}$ the function $\varsigma u_{t_*}$ has a loop at $p_*$ (in the sense of Lemma 4.1, with $v=\varsigma u_{t_*}$, $y_v=p_*$) in $\mathcal D$, and that no other event $(t_*,x)$ has $x$ on this loop. Let $\mathsf c(t)$ be the critical value of $u_t$ at the saddle near $p_*$. Then $j(\mathsf e)=1$ if $\varsigma\mathsf c(t)$ passes from positive to negative values at $t_*$, and $j(\mathsf e)=-1$ in the opposite case.

*Proof.* The events are isolated points of a compact set. At an interior event $\nabla u_t=0$, so the Jacobian is $\pm\partial_tu_t\det\nabla^2u_t$, and at a boundary event it is $\partial_tu_t\,\partial_s^2u_t$. Let $Z_t=\{u_t=0\}\cap\overline{\mathcal D}$. If there is no event at the time $t$, $Z_t$ is a compact one-dimensional manifold with boundary $Z_t\cap\partial\mathcal D$, transversal to $\partial\mathcal D$ ($\partial\mathcal D=\emptyset$ in (S)), and $N(u_t)$ is the number of its *closed* components, i.e. of those that do not meet $\partial\mathcal D$.

*Between events.* Let $I$ be a compact time interval without events. There is a $C^1$ vector field $X(t,x)$ on $I\times\overline{\mathcal D}$, tangent to $\partial\mathcal D$ there, with $\partial_tu_t+X\cdot\nabla u_t=0$ near $\{(t,x):x\in Z_t\}$: take multiples of $\nabla u_t$ near interior points of $Z_t$ and multiples of the tangent vectors of the circles $|x|=\mathrm{const}$ near points of $Z_t\cap\partial\mathcal D$, where $\partial_su_t\ne0$, and use a partition of unity (the condition is affine in $X$). The flow of $X$ carries $Z_t$ to $Z_{t'}$. So $N(u_t)$ is constant on $I$.

*At a time $t_*$ with events* at the points $p_1,\dots,p_k$, let $D_i$ be small disjoint closed discs around $p_i$ (contained in $\mathcal D$ if $p_i\notin\partial\mathcal D$). If the $D_i$ and then $\tau_1>0$ are small, then for $|t-t_*|\le\tau_1$ there are no events outside the $D_i$, $Z_t$ is transversal to the circles $\partial D_i$ and does not meet $\partial D_i\cap\partial\mathcal D$, and, as before, the parts of $Z_t$ outside the discs are isotopic to each other. In $D_i$ there are three possibilities.

(a) $p_i$ interior, $\det\nabla^2u_{t_*}(p_i)>0$: $u_t$ is strictly convex or concave in $D_i$, and its critical value has a non-zero derivative at $t_*$; $Z_t\cap D_i$ is empty on one side of $t_*$ and one closed curve on the other side.

(b) $p_i$ interior, $\det\nabla^2u_{t_*}(p_i)<0$: by the Morse lemma with a parameter $u_t=\mathsf c(t)+y_1^2-y_2^2$ in suitable coordinates, $\mathsf c'(t_*)\ne0$. $Z_t$ meets $\partial D_i$ in four points, the *ends*. $Z_t\cap D_i$ consists of two arcs that join the ends in one of two ways, according to the sign of $\mathsf c(t)$: if $\mathsf c(t)<0$, each arc bounds one of the two components of $\{u_t>0\}\cap D_i$; if $\mathsf c(t)>0$, each arc bounds one of the two components of $\{u_t<0\}\cap D_i$.

(c) $p_i\in\partial\mathcal D$: $\nabla u_{t_*}(p_i)\ne0$ is normal to $\partial\mathcal D$, and $\{u_t=0\}\cap D_i$ is one arc, a graph over $\partial\mathcal D$ (arc length, signed distance) of functions $g_t$ with $g_{t_*}=g_{t_*}'=0\ne g_{t_*}''$ and $\partial_tg_t\ne0$ at $p_i$, $t=t_*$. So the arc meets $\partial\mathcal D$ in two points on one side of $t_*$ and in no point on the other side. If the arc for $t=t_*$ lies outside $\mathcal D$, only an arc with both ends on $\partial\mathcal D$ appears or disappears, and the closed components are not affected. If it lies in $\overline{\mathcal D}$, one component of $Z_t$ is cut at two points of $\partial\mathcal D$, or two loose ends on $\partial\mathcal D$ are joined.

We pass from $Z_{t_*-\tau_1}$ to $Z_{t_*+\tau_1}$ by changing the parts in the discs one after the other, and let $j$ be the change of the number of closed components in the step that belongs to the event. In case (a) $j=\pm1$, in case (c) $|j|\le1$. In case (b) let $M$ be the union of the components that pass through $D_i$; it has one or two components before and after the step. If two of them are closed before the step, they are merged into one, and vice versa. If $M$ meets $\partial\mathcal D$, it contains at most one closed component before and after the step. So $|j|\le1$.

*The additional statement.* Let $\varsigma=1$; the case $\varsigma=-1$ follows by considering $-u_t$. Let $D_i$ be the disc of the event. The loop of $u_{t_*}$ outside $D_i$ is an arc of $Z_{t_*}$ without events that joins two ends $e_1,e_2$, which are the two ends that bound one component of $\{u_{t_*}>0\}\cap D_i$. This arc persists for $|t-t_*|\le\tau_1$ and is not affected by the changes in the other discs. By (b), if $\mathsf c(t)<0$, $e_1$ and $e_2$ are joined by an arc in $D_i$, which forms a closed component together with the arc of the loop, and the other two ends $e_3,e_4$ are joined by the second arc. If $\mathsf c(t)>0$, the two arcs in $D_i$ join $e_1,e_2$ to $e_3,e_4$; together with the loop they form a path from $e_3$ to $e_4$. So the configuration for $\mathsf c(t)<0$ has exactly one closed component more than the one for $\mathsf c(t)>0$. $\square$

---

## 6. A second law for the field

**Lemma 6.1 (Chapman–Robbins).** Let $G$ be a Hilbert–Schmidt operator on $\mathcal H$ and $\tau>0$ with $\tau\|G\|_{op}\le\frac18$. Let $X$ be a square integrable functional of the Gaussian process $f_2$ on $\mathcal H$. Then the law of $f_2'=(1+\tau G)f_2$, i.e. of the process $\langle f_2',h\rangle=\langle f_2,(1+\tau G^*)h\rangle$, is absolutely continuous with respect to that of $f_2$, and $|\mathbb EX(f_2')-\mathbb EX(f_2)|^2\le\operatorname{Var}X(f_2)\,(e^{5\tau^2\|G\|_{HS}^2}-1)$.

*Proof.* The covariance operator of $f_2'$ is $1+S$, $S=\tau(G+G^*)+\tau^2GG^*$, a self-adjoint Hilbert–Schmidt operator with $\|S\|_{op}<\frac3{10}$ and $\|S\|_{HS}\le\frac{17}8\tau\|G\|_{HS}$. In an orthonormal basis of eigenvectors of $S$ (eigenvalues $\sigma_i$) the coordinates of $f_2'$ are independent $N(0,1+\sigma_i)$ variables. The density of $N(0,1+\sigma)$ with respect to $N(0,1)$ has the second moment $(1-\sigma^2)^{-1/2}\le e^{\sigma^2}$ for $\sigma^2\le\frac34$. So the density $L$ of the law of $f_2'$ exists in $L^2$, $\mathbb EL^2\le e^{\|S\|_{HS}^2}\le e^{5\tau^2\|G\|_{HS}^2}$, and $\mathbb EX(f_2')-\mathbb EX(f_2)=\mathbb E[(X-\mathbb EX)(L-1)]$. $\square$

*The operator.* Let $I\subset\mathbb X$ be a finite set, $k=\#I$, $d_p\in\{\pm1\}$ for $p\in I$, $\Gamma=(K(p,q))_{p,q\in I}$ and $\mathcal E=\sum_{p\ne q\in I}K(p,q)^2=\|\Gamma-1\|_{HS}^2$. Let $P$ be the orthogonal projection in $\mathbb R^I$ onto the span of the eigenvectors of $\Gamma$ with eigenvalues in $[\frac12,\frac32]$, let $\Gamma_P^{-1}$ be the inverse of $\Gamma$ on the range of $P$, extended by $0$, and $D=\operatorname{diag}(d_p)$. Let $\mathrm{ev}:\mathcal H\to\mathbb R^I$, $\mathrm{ev}\,u=(u(p))_{p\in I}$; then $\mathrm{ev}^*c=\sum c_pk_p$ and $\mathrm{ev}\,\mathrm{ev}^*=\Gamma$. Put
$$G=\mathrm{ev}^*\,\Gamma_P^{-1}\,PDP\,\mathrm{ev} .\tag{6.1}$$

**Lemma 6.2.** (a) $\|G\|_{op}\le\sqrt3$, $\|G\|_{HS}^2\le3k$. (b) $(Gu)(p)=(PDP\,\mathrm{ev}\,u)_p$ for $p\in I$, and $\mathbb E|(Gf_2)(x)|^2\le6\sum_{q\in I}K(q,x)^2$ for all $x\in\mathbb X$. (c) Let $0<\tau\le\frac1{10}$ and $f_2'=(1+\tau G)f_2$. For $p\in I$, $\operatorname{Var}f_2'(p)=1+2\tau(d_p+e_p)+\tau^2e_p'$ with $|e_p|\le3$, $0\le e_p'\le\frac32$ and $\sum_{p\in I}|e_p|\le5\sqrt{k\mathcal E}$.

*Proof.* (a) $(\Gamma_P^{-1})^{1/2}\mathrm{ev}\,\mathrm{ev}^*(\Gamma_P^{-1})^{1/2}=P$, so $\|\mathrm{ev}^*(\Gamma_P^{-1})^{1/2}\|\le1$; $\|(\Gamma_P^{-1})^{1/2}\|\le\sqrt2$; $\|P\,\mathrm{ev}\|^2=\|P\Gamma P\|\le\frac32$. Hence $\|G\|_{op}\le\sqrt2\cdot1\cdot\sqrt{3/2}$ and $\|G\|_{HS}\le\sqrt3\,\|PDP\|_{HS}\le\sqrt{3k}$. (b) $\mathrm{ev}\,G=\Gamma\Gamma_P^{-1}PDP\,\mathrm{ev}=PDP\,\mathrm{ev}$. With $K_x=\mathrm{ev}\,k_x=(K(q,x))_q$ we have $\mathbb E|(Gf_2)(x)|^2=\|G^*k_x\|^2=\|\mathrm{ev}^*PDP\Gamma_P^{-1}K_x\|^2=\langle\Gamma PDP\Gamma_P^{-1}K_x,PDP\Gamma_P^{-1}K_x\rangle\le\frac32\cdot(2|K_x|)^2$. (c) $(f_2'(p))_{p\in I}=(1+\tau PDP)\,\mathrm{ev}f_2$ has the covariance matrix $(1+\tau PDP)\Gamma(1+\tau PDP)$. So the formula holds with $d_p+e_p=(PDP\Gamma)_{pp}$ and $e_p'=(PDP\Gamma PDP)_{pp}\in[0,\frac32]$, and $|e_p|\le1+\frac32$. Now $PDP\Gamma-D=PDP(\Gamma-1)-D(1-P)-(1-P)DP$. The sums of the moduli of the diagonal entries of the three terms are at most $\|PDP\|_{HS}\|\Gamma-1\|_{HS}\le\sqrt{k\mathcal E}$, $\operatorname{tr}(1-P)$ and $\|1-P\|_{HS}\|DP\|_{HS}\le(\operatorname{tr}(1-P))^{1/2}k^{1/2}$. The eigenvalues $\gamma$ of $\Gamma$ on the range of $1-P$ satisfy $(\gamma-1)^2>\frac14$, so $\operatorname{tr}(1-P)\le4\mathcal E$; it is also at most $k$, hence at most $2\sqrt{k\mathcal E}$. The sum is at most $5\sqrt{k\mathcal E}$. $\square$

---

## 7. Marked saddles

Let $0<c_1\le1$, $\delta=c_1/n$, $\alpha=\sqrt{1-\delta^2}$. Let $f_1,f_2$ be independent copies of $f$. Let $\mathsf u,\epsilon_0,c_3$ be as in Lemma 4.1. A point $p\in\mathbb X$ is called *marked* if $\nabla f_1(p)=0$, $\frac\delta2\le\alpha|f_1(p)|\le\delta$, and $(f_1,p)$ has the pattern $\mathsf u$ with some sign $\varsigma_p$ and error $\epsilon_0$; in (P) we require in addition $|p|<R-20$. In (S) fix a Borel set $\mathbb S_+\subset\mathbb X$ that contains exactly one of the points $x,-x$ for every $x$, and let $I$ be the set of all marked points in $\mathbb S_+$; in (P) let $I$ be the set of all marked points. For $p\in I$ we fix the sign $\varsigma_p$ ($\varsigma_p=1$ if both signs were possible). In (S) $(f_1,-p)$ then has the pattern $\mathsf u$ with the sign $\varsigma_{-p}:=\sigma\varsigma_p$, because $f_1(-x)=\sigma f_1(x)$. Let $k=\#I$ and $\mathcal E=\sum_{p\ne q\in I}K(p,q)^2$.

**Lemma 7.1.** Different points $p,q\in I$ satisfy $\bar d(p,q)\ge9$. There is an absolute constant $c_4>0$ such that for large $n$
$$2c_4\,\delta n^2\le\mathbb Ek\le C\delta n^2,\qquad\mathbb Ek^2\le C(\delta n^2)^2,\qquad\mathbb E\,\mathcal E\le C\delta^2n^3 .$$

*Proof.* If $p$ is marked, then by Lemma 4.1 (applied to $v=\varsigma_pf_1\circ\exp_p$) $p$ is the only critical point $q$ of $f_1$ in $B(p,9)$ with $|f_1(q)|\le c_3$. This proves the first claim, in (S) also for $q$ replaced by $-q$. The upper bounds follow from the Kac–Rice formulas for the critical points of $f_1$ with $|f_1|\le2\delta$ (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorems 6.2–6.4): by Lemma 3.1(c) the mean number of these points in $\mathcal D$ is at most $C\delta n^2$, and for a Borel function $w\ge0$ the mean of $\sum w(p,q)$ over the pairs with $\bar d(p,q)\ge1$ is at most $C\delta^2\iint w$. With $w=1$ and $w=K^2$ we get $\mathbb Ek^2\le\mathbb Ek+C\delta^2n^4$, where $\delta n^2=c_1n\ge1$, and $\mathbb E\mathcal E\le C\delta^2n^3$.

*Lower bound.* Let $\chi:C^3(\{|y|\le10\})\to[0,1]$ be continuous, $\chi(v)=1$ if $\|v-\mathsf u\|\le\frac{\epsilon_0}2$ and $\chi(v)=0$ if $\|v-\mathsf u\|\ge\epsilon_0$. By the Kac–Rice formula with marks (loc. cit., Theorem 6.4) and isotropy
$$\mathbb E\#\{\text{marked points}\}\ge|\mathcal D'|\int_{\delta/2\le\alpha|s|\le\delta}\mathbb E\big[|\det\nabla^2f_1(x)|\,\chi(f_1\circ\exp_x)\,\big|\,f_1(x)=s,\nabla f_1(x)=0\big]\,p(s)\,ds,$$
$\mathcal D'=\mathcal D$ in (S), $\mathcal D'=B_{R-20}$ in (P), $p(s)\ge c$ the density of $(f_1,\nabla f_1)(x)$ at $(s,0)$. By the regression formula $f_1\circ\exp_x$ has under this condition the law of $sm_n+g_n$, where $m_n=K(x,\exp_x\cdot)$ and $g_n$ is a centred Gaussian function whose covariance converges with all derivatives, uniformly on $\{|y|,|y'|\le10\}$, to that of the corresponding function $g_\infty=g-g(0)J_0(|\cdot|)-\sum_{i=1,2}\partial_ig(0)m^{(i)}$ for the random plane wave $g$ (with the regression functions $m^{(i)}$). So $sm_n+g_n\to g_\infty$ in law in $C^3$, uniformly in $|s|\le2\delta\to0$. The function $\mathsf u$ belongs to the support of the law of $g$ in $C^3(\{|y|\le10\})$, because the functions $\int_{|\xi|=1}a(\xi)e^{i\xi\cdot y}$ with $a\in L^2$, $a(-\xi)=\overline{a(\xi)}$, belong to the Cameron–Martin space of $g$ and have $\mathsf u$ in their closure. The map $g\mapsto g_\infty$ is continuous and maps $\mathsf u$ to $\mathsf u$. Hence $\mathbb P(\|g_\infty-\mathsf u\|<\frac{\epsilon_0}2)>0$. As $|\det\nabla^2v(0)|\ge c$ if $\chi(v)>0$, the conditional mean is at least an absolute constant for large $n$. The integral over $s$ has the length $\delta/\alpha$. This gives the lower bound with an absolute $c_4$ (in (S), $k$ is half of the number of the marked points). $\square$

---

## 8. Proof of Theorems G and G′

The proof is written for both settings (S) and (P). In (S) there are no boundary events, and $m_0=2$; in (P) $m_0=1$. Let $f_1,f_2,\delta=c_1/n,\alpha,I,k,\mathcal E,\varsigma_p$ be as in Section 7, and
$$\tau=(\delta n^2)^{-1/2}=(c_1n)^{-1/2},\qquad\theta_p=-\frac{\alpha f_1(p)}\delta,\quad\beta_p=-\varsigma_p,\quad d_p=\operatorname{sgn}(\beta_p\theta_p)\qquad(p\in I),$$
so that $\frac12\le|\theta_p|\le1$. Let $G$ be the operator (6.1) for $I$ and $(d_p)$. It depends on $f_1$ only. Let $f_2'=(1+\tau G)f_2$ and
$$g_t=(1+t\tau G)f_2,\qquad U_t=\alpha f_1+\delta g_t\qquad(0\le t\le1).$$
$U_0=\alpha f_1+\delta f_2$ has the law of $f$, $U_1=\alpha f_1+\delta f_2'$, and $U_t=(1-t)U_0+tU_1$. All these functions satisfy $\Delta u=-u$, and in (S) they belong to $\mathcal H$. So $N(U_t)\le Cn^2$ if $0$ is a regular value (Courant's theorem in (S); in (P) every component contained in $B_R$ is the outer boundary of a nodal domain whose first Dirichlet eigenvalue is $1$ and whose area is at least $\pi$, by the Faber–Krahn inequality). We write $\mathbb P_1,\mathbb E_1$ for the conditional probability and expectation given $f_1$.

**Step 1 (the two laws).** By Lemma 7.1 we can fix an absolute constant $K_0$ such that for the event $\mathcal A=\{k\le K_0\delta n^2\}$, which depends on $f_1$ only,
$$\mathbb E[k\mathbf 1_{\mathcal A}]\ge\mathbb Ek-\frac{\mathbb Ek^2}{K_0\delta n^2}\ge c_4\,\delta n^2 .\tag{8.1}$$
On $\mathcal A$, $5\tau^2\|G\|_{HS}^2\le15\tau^2k\le15K_0$ by Lemma 6.2(a), and $\tau\|G\|_{op}\le\frac18$ for large $n$. So Lemma 6.1, applied conditionally on $f_1$ to $X(f_2)=N(\alpha f_1+\delta f_2)$, gives for $Q:=\mathbb E_1[N(U_1)-N(U_0)]$
$$Q^2\le e^{15K_0}\operatorname{Var}(N(U_0)\,|\,f_1)\qquad\text{on }\mathcal A .\tag{8.2}$$

**Step 2 (the path is generic).** By Lemma 6.2(a) and Lemma 3.1(a),(b), for all $x$ and $t$ the covariance matrix of $(g_t,\nabla g_t)(x)$ given $f_1$ differs from $\operatorname{diag}(1,\frac12,\frac12)$ by at most $C\tau$, and the derivatives of $g_t$ of order $\le5$ have variances at most $C$. So given $f_1$ the Gaussian field $Y(t,x)=(U_t(x),\nabla U_t(x))$ has smooth paths and bounded densities (with a bound that depends on $\delta$), and the same holds for $Y_\partial$. Hence given $f_1$ the path $(U_t)$ is almost surely generic in the sense of Section 5: a field $\mathbb R^m\to\mathbb R^m$ with $C^2$ paths and bounded densities has almost surely no zero with vanishing Jacobian (Azaïs–Wschebor, Proposition 6.5), and it has no zeros in given sets of smaller dimension (Bulinskaya's lemma; Adler–Taylor, *Random Fields and Geometry*, Lemma 11.2.10).

**Step 3 (events near the points of $I$).** Let $p\in I$ and let $\mathcal G_p$ be the event that $\delta\|g_t\|_{C^3(B(p,10))}\le\frac{\epsilon_0}2$ for all $t\in[0,1]$. The functions $u=f_2$ and $u=Gf_2$ satisfy $\Delta u=-u$ and $\mathbb E_1u(x)^2\le3$. By elliptic estimates $\|u\|_{C^3(B(p,10))}^2\le C\int_{B(p,11)}u^2$, and by Jensen's inequality $\mathbb E_1\exp(c\int_{B(p,11)}u^2)\le C$ for a small $c$. So $\mathbb P_1(\mathcal G_p^c)\le Ce^{-c/\delta^2}$.
On $\mathcal G_p$ the function $v=\varsigma_pU_t\circ\exp_p$ satisfies $\|v-\mathsf u\|_{C^3(\{|y|\le10\})}\le2\epsilon_0$ for all $t$ (large $n$). By Lemma 4.1 $U_t$ has exactly one critical point $p(t)$ in $B(p,9)$ with $|U_t(p(t))|\le c_3$, it is a saddle with $d(p,p(t))\le\frac12$, and its value $\mathsf c_p(t)=U_t(p(t))$ satisfies, because $\nabla f_1(p)=0$,
$$|\mathsf c_p(t)-\delta(g_t(p)-\theta_p)|\le C_3\delta^2|\nabla g_t(p)|^2 .\tag{8.3}$$
So the events in $B(p,9)$ are the points $(t,p(t))$ with $\mathsf c_p(t)=0$; at each of them $\varsigma_pU_t$ has a loop at $p(t)$, contained in $B(p,8)\subset\mathcal D$, and there is no other event on the loop. (In (P) boundary events are not in $B(p,9)$ because $|p|<R-20$.) By Lemma 5.1 $j=1$ if $\beta_p\mathsf c_p=-\varsigma_p\mathsf c_p$ passes from negative to positive values, and $j=-1$ in the opposite case. The zeros of $\mathsf c_p$ are simple. Events that belong in this way to different points of $I$ (in (S): of $I\cup(-I)$) are different, because $d(p,p(t))\le\frac12$ and different points have distance at least $9$. Hence the sum of $j$ over the events in $B(p,9)$ is
$$J_p=\mathbf 1\{\beta_p\mathsf c_p(1)>0\}-\mathbf 1\{\beta_p\mathsf c_p(0)>0\}.$$
In (S) $U_t(-x)=\sigma U_t(x)$ and $\varsigma_{-p}=\sigma\varsigma_p$, so the events in $B(-p,9)$ give the same sum $J_p$.

**Step 4 (the gain).** *$\mathbb E_1[\sum_{p\in I}J_p\mathbf 1_{\mathcal G_p}]\ge c_5\tau k-C\tau\sqrt{k\mathcal E}-C(\tau^2+\delta)k$, $c_5>0$ absolute, for large $n$.*
Let $\pi_p(t)=\mathbb P_1(\beta_p(g_t(p)-\theta_p)>0)$, $t\in\{0,1\}$. By (8.3) on $\mathcal G_p$ the signs of $\mathsf c_p(t)$ and $g_t(p)-\theta_p$ can differ only if $|g_t(p)-\theta_p|\le C_3\delta|\nabla g_t(p)|^2$. By Step 2 the conditional density of $g_t(p)$ given $\nabla g_t(p)$ is at most $1$, so this has probability at most $C\delta$. Therefore
$$\mathbb E_1[J_p\mathbf 1_{\mathcal G_p}]\ge\pi_p(1)-\pi_p(0)-C\delta-Ce^{-c/\delta^2}.$$
$g_t(p)$ is centred Gaussian. If its variance is $v$, then $\pi_p(t)=H(v):=\Phi(-\beta_p\theta_pv^{-1/2})$, $\Phi$ the distribution function of $N(0,1)$ and $\phi$ its density. $H'(1)=\frac12\beta_p\theta_p\phi(\theta_p)$, and $|H''|\le C$ on $[\frac12,2]$ since $|\theta_p|\le1$. For $t=0$, $v=1$; for $t=1$, $v-1=2\tau(d_p+e_p)+\tau^2e_p'$ by Lemma 6.2(c), which is at most $C\tau$. As $\beta_p\theta_pd_p=|\theta_p|$,
$$\pi_p(1)-\pi_p(0)\ge\tau|\theta_p|\phi(\theta_p)-\tau|e_p|-C\tau^2\ge c_5\tau-\tau|e_p|-C\tau^2,\qquad c_5=\tfrac12\phi(1).$$
Sum over $p\in I$ and use $\sum|e_p|\le5\sqrt{k\mathcal E}$; the terms $Ce^{-c/\delta^2}$ are smaller than $\delta$.

**Step 5 (all other events).** Let $\mathcal D^*$ be $\mathcal D$ without the discs $B(p,9)$, $p\in I$, and in (S) also without the discs $B(-p,9)$. Let $\mathcal N_1$ be the number of interior events with $x\in\mathcal D^*$ and $\mathcal N_2$ the number of boundary events. *Then $\mathbb E\mathcal N_1\le C\delta n^{3/2}$, and in (P) $\mathbb E\mathcal N_2\le C\tau\delta n$.*

Let $z(x)=-\frac\alpha\delta(f_1(x),\nabla f_1(x))\in\mathbb R^3$. Then $Y(t,x)=0$ means $(g_t,\nabla g_t)(x)=z(x)$, and given $f_1$ the density of $Y(t,x)$ at $0$ is at most $C\delta^{-3}e^{-c|z(x)|^2}$ by Step 2. The Jacobian of $Y$ at an event has the modulus $\delta\tau|(Gf_2)(x)|\,|\det\nabla^2U_t(x)|$. Let $b(x)^2=6\sum_{q\in I}K(q,x)^2$; so $\mathbb E_1|(Gf_2)(x)|^2\le b(x)^2$ by Lemma 6.2(b). Given $f_1$ and $(g_t,\nabla g_t)(x)=z$, the Gaussian variable $(Gf_2)(x)$ has a variance $\le b(x)^2$ and a mean of modulus $\le Cb(x)|z|$, and $\nabla^2U_t(x)=\alpha\nabla^2f_1(x)+\delta\nabla^2g_t(x)$ has a fourth moment at most $C(|\nabla^2f_1(x)|+1+|z|)^4$. By the Kac–Rice formula for $Y$ given $f_1$ and the Cauchy–Schwarz inequality
$$\mathbb E_1\mathcal N_1\le\int_{\mathcal D^*}\delta\tau\,Cb(x)(1+|z|)(|\nabla^2f_1|+1+|z|)^2\,\delta^{-3}e^{-c|z|^2}dx\le C\tau\int_{\mathcal D^*}\delta^{-2}\,b\,(1+|\nabla^2f_1|)^2e^{-c'|z|^2}dx .$$
By the Cauchy–Schwarz inequality $\mathbb E\mathcal N_1\le C\tau(\mathcal I_1\mathcal I_2)^{1/2}$ with
$$\mathcal I_1=\mathbb E\int_{\mathcal D}\delta^{-2}(1+|\nabla^2f_1(x)|)^4e^{-c'|z(x)|^2}dx,\qquad\mathcal I_2=\mathbb E\int_{\mathcal D^*}\delta^{-2}b(x)^2e^{-c'|z(x)|^2}dx .$$
By Lemma 3.1(c) for one point, with $a=(f_1,\nabla f_1)(x)$, $\mathcal I_1\le Cn^2\delta^{-2}\int_{\mathbb R^3}(1+|a|)^4e^{-c'\alpha^2|a|^2/\delta^2}da\le C\delta n^2$. For $\mathcal I_2$ note that $\bar d(x,q)\ge1$ for $x\in\mathcal D^*$ and $q\in I$, and that the points of $I$ are critical points $q$ of $f_1$ with $|f_1(q)|\le2\delta$. By the Kac–Rice formula for $\nabla f_1$ with the marks $f_1(q)$ and $a=(f_1,\nabla f_1)(x)$, and by Lemma 3.1(c),
$$\mathcal I_2\le6\delta^{-2}\iint_{\bar d(x,q)\ge1}K(q,x)^2\int_{|s|\le2\delta}\int_{\mathbb R^3}C(1+|a|)^2e^{-c'\alpha^2|a|^2/\delta^2}\,da\,ds\,dq\,dx\le C\delta^{-2}\cdot\delta\cdot\delta^3\iint K^2\le C\delta^2n^3 .$$
So $\mathbb E\mathcal N_1\le C\tau(\delta n^2\cdot\delta^2n^3)^{1/2}=C\delta n^{3/2}$, because $\tau(\delta n^2)^{1/2}=1$.

In (P), $Y_\partial(t,x)=0$ means $(g_t,\partial_sg_t)(x)=z'(x):=-\frac\alpha\delta(f_1,\partial_sf_1)(x)$; the density of $Y_\partial(t,x)$ at $0$ given $f_1$ is at most $C\delta^{-2}e^{-c|z'|^2}$, the Jacobian is $\delta\tau|(Gf_2)(x)||\partial_s^2U_t(x)|$, and $\mathbb E_1|(Gf_2)(x)|^2\le3$. As before
$$\mathbb E\mathcal N_2\le C\tau\delta^{-1}\int_{\partial B_R}\mathbb E\big[(1+|\nabla^2f_1|+|\nabla f_1|)\,e^{-c'|z'(x)|^2}\big]ds(x)\le C\tau\delta^{-1}\cdot R\cdot\delta^2=C\tau\delta n .$$

**Step 6 (conclusion).** Let $\mathcal G=\bigcap_{p\in I}\mathcal G_p$. By Lemma 5.1 and Step 3, on $\mathcal G$
$$N(U_1)-N(U_0)\ge m_0\sum_{p\in I}J_p-\mathcal N_1-\mathcal N_2,$$
and $|N(U_1)-N(U_0)|\le Cn^2$ always. $\mathbb P_1(\mathcal G^c)\le Cke^{-c/\delta^2}$, so the contribution of $\mathcal G^c$ to all conditional expectations is at most $Cn^2k(k+1)e^{-c/\delta^2}$, whose mean tends to $0$ (on $\mathcal A$, $k\le K_0\delta n^2$). By Step 4, as $1\le m_0\le2$,
$$Q\,\mathbf 1_{\mathcal A}\ge\Big(c_5\tau k-C\tau\sqrt{k\mathcal E}-C(\tau^2+\delta)k-\mathbb E_1[\mathcal N_1+\mathcal N_2]\Big)\mathbf 1_{\mathcal A}-\varrho_n,\qquad\mathbb E|\varrho_n|\to0 .$$
Take the expectation. By (8.1), $\mathbb E[\tau k\mathbf 1_{\mathcal A}]\ge c_4\tau\delta n^2=c_4(\delta n^2)^{1/2}$. By Lemma 7.1, $\mathbb E\,\tau\sqrt{k\mathcal E}\le\tau(\mathbb Ek)^{1/2}(\mathbb E\mathcal E)^{1/2}\le C\tau(\delta n^2)^{1/2}(\delta^2n^3)^{1/2}=C\delta n^{3/2}$, $\tau^2\mathbb Ek\le C$, $\delta\,\mathbb Ek\le C\delta^2n^2\le C$, and $\tau\delta n=\delta^{1/2}\le1$. With Step 5
$$\mathbb E[Q\mathbf 1_{\mathcal A}]\ge c_4c_5(\delta n^2)^{1/2}-C_6\,\delta n^{3/2}-C_6=\Big(c_4c_5\sqrt{c_1}-C_6c_1\Big)\sqrt n-C_6 .$$
The constants $c_4,c_5,C_6,K_0$ do not depend on $c_1$. Now fix $c_1=\min\{1,(\frac{c_4c_5}{2C_6})^2\}$. Then $\mathbb E[Q\mathbf 1_{\mathcal A}]\ge\frac12c_4c_5\sqrt{c_1n}-C_6\ge c\sqrt n$ for large $n$, and by (8.2)
$$\operatorname{Var}N(f)\ge\mathbb E\operatorname{Var}(N(U_0)|f_1)\ge e^{-15K_0}\,\mathbb E[Q^2\mathbf 1_{\mathcal A}]\ge e^{-15K_0}\big(\mathbb E[Q\mathbf 1_{\mathcal A}]\big)^2\ge c\,n .$$
In (S) this is Theorem G; the number of nodal domains is $N(f_n)+1$ almost surely. In (P) it is Theorem G′. $\square$

*Order of the choices:* $\mathsf u,\epsilon_0,c_3$ (Lemma 4.1); $c_4$ (Lemma 7.1); $K_0$; $c_5,C_6$; $c_1$; $n_0$.

---

## 9. Remarks (no claims)

1. *Where the logarithm went.* In `constructor_A2.md` all saddles with $|f_1(p)|\le C\delta\sqrt{\log n}$ had to be controlled, because the values of $f_2$ at these saddles were fixed exactly. Here a saddle, or any other point, with $|f_1|\ge s\delta$ enters only with the weight $e^{-cs^2}$, the density of the event that $\delta f_2$ compensates $\alpha f_1$ there. This is the factor $e^{-c|z(x)|^2}$ in Step 5.
2. *What is not needed any more.* There is no exclusion of degenerate near-critical points, no sup-norm bound, no statement on pairs of near-critical points at short distance, and no reduction of $N$ to a function of signs. Only points at distance $\ge1$ from the marked saddles enter in Step 5.
3. *Why the method stops at order $n$.* The gain is $(\delta n^2)^{1/2}$ and the bound for the number of all other events is $C\delta n^{3/2}$; so $\delta$ has to be at most of the order $1/n$. The second number is a bound for the *number* of the other events, and their effects $j(\mathsf e)$ have different signs. To go further one needs information on the mean of $\sum j(\mathsf e)$ over these events, that is, on components of the nodal set that are not local. No such information is known to me. (See also Section 10 of `constructor_A2.md`.)

## 10. Sanity checks

1. *A field without loops.* For a sum of two plane waves there are no marked saddles, $c_4=0$, and the proof gives nothing, as it must.
2. *Signs.* If $\beta_p\theta_p>0$, the loop at $p$ is closed with probability less than $\frac12$, and a larger variance of $f_2(p)$ makes this event more likely; if $\beta_p\theta_p<0$, it is closed with probability more than $\frac12$, and a smaller variance makes it more likely. This is the choice of $d_p$. For $\theta_p=0$ a change of the variance has no effect; this is why $|f_1(p)|\ge\frac\delta{2\alpha}$ is required.
3. *Size of the second law.* $\|\tau G\|_{HS}^2\le3\tau^2k\asymp1$: the total cost is bounded although about $c_1n$ variances are changed. If all $f_2(p)$ were equal, then $\mathcal E=k(k-1)$, $\Gamma$ would have the eigenvalues $k,0,\dots,0$, $P=0$, and there would be no gain, as it must be.
4. *Consistency.* $c\,n$ is below the known upper bounds ($C_\gamma n^{10/3+\gamma}$ on the sheet N096) and below the numerical values $\operatorname{Var}N(f_n)\approx0.12\,n^2$ for $n\le160$. For $n=1,2$ the variance is $0$.
5. *Numerical test of Lemma 6.2.* `code_A5/lemma62.py`: matrices $P_n(p\cdot q)$ for random points at mutual distance $\ge9$ (in units of $1/\nu$, also from the antipodes), $n=60,120,240$, $k$ up to $400$, random signs $d_p$. $\|G\|_{op}\le1.40$ (bound $1.73$), $\|G\|_{HS}^2\le0.15\cdot3k$, $\sum|e_p|\le0.28\cdot5\sqrt{k\mathcal E}$, $\mathbb E|(Gf_2)(x)|^2\le0.15\cdot6\sum K^2$ at $200$ random points $x$; $\mathcal E\approx k^2/(2n+1)$. So all inequalities hold with a margin.

## 11. Match with the sheets, and what stays open

- **N096.** Verbatim: "$n^\sigma\lesssim\operatorname{Var}[N(f_n)]\lesssim n^{4-\sigma}$ with some $\sigma>0$"; goal (b) of the sheet: "$\operatorname{Var}N(f_n)\gtrsim n^\sigma$ with an explicit, larger $\sigma$". For the spherical harmonics $\sigma=1$ is reached. *Open:* the conjecture $n^{2+o(1)}$, every exponent larger than $1$, and general regular ensembles.
- **N088.** A lower bound only; the asymptotics $\operatorname{Var}N(f_n)\sim bn^2$ and the Gaussian limit stay open.
- **N225, Q2.** For the random plane wave at the nodal level $\operatorname{Var}N(R;F)\ge cR$. The order of the variance stays open; it lies between $R$ and $R^{10/3+\gamma}$.

## 12. Novelty and credit

*Known.* The resampling $f=\sqrt{1-\delta^2}f_1+\delta f_2$, the role of the near-critical saddles, and the additive term at a saddle where a nodal arc returns to itself: F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020), 123302 (arXiv:2006.07730), who obtain $n^\sigma$ with an unquantified $\sigma>0$. The Chapman–Robbins inequality is classical; for component counts it was used by Beliaev, McAuley and Muirhead (Probab. Math. Phys. 3 (2022), 105–144). Bounds for the number of changes of the topology along a path by the Kac–Rice formula: Beliaev–McAuley–Muirhead 2020–2025.
*New as far as I can tell:* Theorems G and G′; the comparison law that changes the variances of the resampled field at the marked saddles, conditionally on $f_1$, and its use together with a first-moment bound for all other events. (`constructor_A2.md`, with the bound $cn/\log n$, is part of this project; hostile audit and blind reconstruction found it valid on 22 December 2026.)
*Searches:* those of `constructor_A2.md`, Section 13, and of its audit; they were not repeated.

## 13. Steps an auditor should attack hardest

1. Lemma 5.1, additional statement: the sign rule for $j$ at a saddle with a loop, also if other events happen at the same time (in (S) always at the antipodal point).
2. Lemma 6.2: the use of the projection $P$ (the matrix $\Gamma$ may be singular), and the bound for $\sum|e_p|$.
3. Step 1: that $I,d_p,G,\mathcal A$ depend on $f_1$ only, so that Lemma 6.1 can be applied conditionally.
4. Step 4: the error $C\delta$ from the shift of the critical point, and $\delta k\ll\tau k$.
5. Step 5: the conditional Kac–Rice formula with the density $\delta^{-3}e^{-c|z|^2}$, the powers of $\delta$ in $\mathcal I_1$, $\mathcal I_2$, and that $x\in\mathcal D^*$ has distance $\ge1$ from all points of $I$ (and their antipodes).
6. Step 6: the order of the constants; $K_0,c_4,c_5,C_6$ must not depend on $c_1$.

## 14. Proposed sheet text for N096 (LaTeX)

```latex
\textbf{Theorem (lower bound).} There are $c>0$ and $n_0$ such that $\operatorname{Var}N(f_n)\ge c\,n$ for all $n\ge n_0$. The same holds for
the number of nodal domains. So for the spherical harmonics goal (b) holds with $\sigma=1$. For the random plane wave $F$ and the number
$N(R;F)$ of components of $\{F=0\}$ in the disc of radius $R$, $\operatorname{Var}N(R;F)\ge cR$ for $R\ge R_0$. No values of the constants are
given.

\emph{Proof in brief.} Write $f_n=\alpha f_1+\delta f_2$ with independent copies and $\delta=c_1/n$. Given $f_1$, consider the saddles $p$ of
$f_1$ with $\frac\delta2\le|f_1(p)|\le\delta$ at which one of the two resolutions of the crossing cuts off a small loop. By a local
construction and the Kac--Rice formula their mean number $k$ is at least $c\,\delta n^2$, and whether the loop is closed depends on the sign of
$\alpha f_1(p)+\delta f_2(p)$ up to a negligible error. Change the law of $f_2$, depending on $f_1$, so that the variances of the values
$f_2(p)$ change by the relative amount $\pm\tau$, $\tau=(\delta n^2)^{-1/2}$, with the signs for which every loop becomes more likely. Since
the values $f_2(p)$ are almost uncorrelated on average, the new law is at bounded $\chi^2$-distance from the old one. These saddles increase
the conditional mean of the count by at least $c\tau k\asymp(\delta n^2)^{1/2}$. All other changes of the topology along the straight path
between the two fields are counted by the Kac--Rice formula; their mean number is at most $C\delta n^{3/2}$, which is smaller if $c_1$ is small.
By the Chapman--Robbins inequality the variance is at least a constant times $\delta n^2=c_1n$.

\emph{Credit.} The resampling, the role of the near-critical saddles and the additive term at a saddle where a nodal arc returns to itself are
due to Nazarov and Sodin \cite{NS20}, who obtain $n^\sigma$ with an unquantified $\sigma>0$. New as far as we can tell: the local construction,
which gives a positive proportion of such saddles, and the comparison of laws, which needs no independence or separation of the saddles.
```

## Errata after the audit

Added on 22 December 2026, 02:36 PT, when parts D and E were recorded. The text above is unchanged (md5 e6388307ba8e09618153bb1ac33b9f7d). No theorem, lemma or proof is affected. F1–F7 are the fixes of `audit_hostile_E.md`.

1. (F1; Section 12.) Beliaev, McAuley and Muirhead (Probab. Math. Phys. 3 (2022), 105–144, Section 2.3) do not use the Chapman–Robbins inequality. The scheme (compare the count with its value under a second law that is close to the first one) is theirs; they use the total variation distance and a lemma of S. Chatterjee (Ann. Probab. 47 (2019), 2140–2171).
2. (F2; Section 14.) The count of all other changes of the topology along a path by the Kac–Rice formula is the method of Section 4 of the same paper. This credit belongs into the sheet text. New here are the exact count with signs in Lemma 5.1, the sign rule at a loop, and a second law that depends on $f_1$.
3. (F3; Section 14.) "Since the values $f_2(p)$ are almost uncorrelated on average, the new law is at bounded $\chi^2$-distance from the old one" gives the wrong reason. The distance is bounded for arbitrary correlations, because $\|G\|_{HS}^2\le3k$ (Lemma 6.2). The small correlations are needed for the change of the variances ($\sum|e_p|$) and for the bound of the change of $f_2$ away from the marked saddles.
4. (F4; Sections 2 and 14.) The *variances* of the values at the marked saddles change by the relative amount $\pm2\tau$ to first order, the *standard deviations* by $\pm\tau$.
5. (F5; status line and Section 11.) The exponent $\sigma=1$ is reached for the spherical harmonics; general regular ensembles are not treated in this file.
6. (F6; Section 10, item 4.) The value $\operatorname{Var}N(f_n)\approx0.12\,n^2$ is a Monte Carlo result; source: `targets/nodal-variance/constructor_A.md`.
7. (F7; Section 14.) "New …: the local construction, which gives a positive proportion of such saddles" needs more precision. Nazarov and Sodin (2020, Lemma 21 and Sections 12.4–12.8) also obtain an additive term at a positive proportion of their near-critical saddles, by a combinatorial argument on the graph of the nodal lines, for independent signs. New is that the loops have bounded size and that the additive effect does not depend on what happens at the other saddles.
8. The proposed text of Section 14 is replaced by the text on the sheets N096 and N225.

Curated by Paata Ivanisvili

# The variance of the component count is at least of volume order for every field with a non-singular spectral measure (N225, Q2)

Constructor A, sixth file. Written 22 December 2026, 01:50–01:56 PT. Self-contained; the method is that of `constructor_A5.md`, in the simplest situation.

**Status: PROVED (audit and blind reconstruction pending).** For every stationary Gaussian field on $\mathbb R^d$, $d\ge2$, with $C^3$ paths whose spectral measure is not singular, the number of components of a level set or of an excursion set in a ball or cube of size $R$ has a variance of at least $cR^d$, at every level.
**Consequence.** The constant $\sigma^2$ in Theorem 3 of Beliaev–McAuley–Muirhead (Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745) is always positive. This answers their Question 1.
**Not claimed:** anything for singular spectral measures (plane waves), exact orders, values of constants.

---

## 1. Claims

$d\ge2$. $F$ is a real centred stationary Gaussian field on $\mathbb R^d$ with $C^3$ paths, $\mathbb EF(x)F(y)=\int\cos(\xi\cdot(x-y))d\mu(\xi)$, $\mu\ne0$. $D$ is the open unit ball or the open cube $(-\frac12,\frac12)^d$, $D_R=RD$. For $\ell\in\mathbb R$, $N_{\rm LS}(R)$ and $N_{\rm ES}(R)$ are the numbers of connected components of $\{F=\ell\}$ and of $\{F\ge\ell\}$ that are contained in $D_R$.

> **Theorem H.** If $\mu$ is not singular with respect to Lebesgue measure, then for every $\ell\in\mathbb R$ and $\star\in\{\mathrm{LS},\mathrm{ES}\}$ there are $c>0$ and $R_0$ with $\operatorname{Var}N_\star(R)\ge cR^d$ for all $R\ge R_0$.
>
> **Corollary H1.** Let $K(x)=\int\cos(\xi\cdot x)d\mu$ belong to $L^1(\mathbb R^d)$, and suppose that $\sigma^2=\lim R^{-d}\operatorname{Var}N_\star(R)$ exists for the cube. Then $\sigma^2>0$, for every $\ell$ and $\star$.

*Proof of the corollary.* If $K\in L^1$, then $\mu$ has the continuous density $(2\pi)^{-d}\int K(x)\cos(\xi\cdot x)dx$, which is not $0$. $\square$

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Lemma 3.1 (decomposition and one- and two-point bounds) | [proved] |
| Lemma 4.1 (the count along a path) | [proved] |
| Lemma 5.1 (Chapman–Robbins), Lemma 5.2 (the perturbation) | [proved] |
| Lemma 6.1 (number of marked points) | [proved] |
| Theorem H (Section 7) | [proved] |

*Idea.* The spectral measure contains a piece with a bounded density with compact support. So $F=\Phi+\ell+\delta g$ with independent $\Phi$ and $g$, where $g$ is a stationary field with a square integrable covariance and $\delta$ is a small constant. Given $\Phi$, consider the local maxima $p$ of $\Phi$ of a standard shape with $\frac\delta2\le|\Phi(p)|\le\delta$; there are about $\delta R^d$ of them. If the value of $\Phi+\delta g$ at the maximum near $p$ passes from negative to positive values, a new small component appears. We compare the law of $g$ with a second law, which depends on $\Phi$: the variances of the values $g(p)$ at these points are changed by the relative amount $\pm\tau$, $\tau=(\delta R^d)^{-1/2}$, such that each of the small components becomes more likely. The cost, a $\chi^2$-distance, is bounded because the covariance of $g$ is square integrable. The mean count changes by about $c\,\tau\cdot\delta R^d=c\,(\delta R^d)^{1/2}$ from these points. All other changes of the topology are counted with the Kac–Rice formula; their mean number is at most $C\delta R^{d/2}$. If $\delta$ is small, the first number is larger. The rest of the field $F$ plays no role.

---

## 3. Decomposition

Let $\mu=\rho\,d\xi+\mu_{\rm sing}$, $\rho\ge0$ even and not almost everywhere $0$. Fix $M$ such that $\rho_1=\min(\rho,M)\mathbf 1_{\{|\xi|\le M\}}$ is not almost everywhere $0$. Let $\kappa_1=\int\rho_1>0$ and let $g$ be the stationary Gaussian field with spectral density $\rho_1/\kappa_1$; its covariance is $k(x)=\kappa_1^{-1}\int\rho_1\cos(\xi\cdot x)d\xi$, $k(0)=1$. All derivatives of $k$ are bounded and belong to $L^2(\mathbb R^d)$, because $\xi^\gamma\rho_1$ is bounded with compact support. For $0<\delta\le\frac12\sqrt{\kappa_1}$ let $g'$ be an independent copy of $g$, $F_2$ a stationary Gaussian field with spectral measure $\mu-\rho_1d\xi$, independent of $g,g'$, and
$$\Phi=F_2+\sqrt{\kappa_1-\delta^2}\,g'-\ell .$$
Then $\Phi+\delta g$ has the law of $F-\ell$, and $\Phi$, $g$ are independent. As $g,g'$ have $C^\infty$ paths, $F_2$ and $\Phi$ have $C^3$ paths almost surely. $C,c$ denote positive constants that depend on $d$, $\mu$, $M$, $\ell$ only, *not on $\delta$*; $\delta_0$ is a small constant of this kind, and always $0<\delta\le\delta_0$. "Large $R$" may depend on $\delta$. For a point $x$ let $A(x)=(\Phi(x),\nabla\Phi(x))\in\mathbb R^{d+1}$.

**Lemma 3.1.** (a) $A(x)$ has a density bounded by $C$, and $\mathbb E[|\nabla^2\Phi(x)|^q\,|\,A(x)=a]\le C_q(1+|a|)^q$.
(b) Let $r>0$. For $|x-y|\ge r$ the vector $(A(x),A(y))$ has a density bounded by $C(r)$, and $\mathbb E[|\nabla^2\Phi(x)|^q\,|\,A(x)=a,A(y)=a']\le C_q(r)(1+|a|+|a'|)^q$.
(c) $(g(x),\nabla g(x))$ has the covariance matrix $\operatorname{diag}(1,\Lambda)$ with a positive definite $\Lambda$.
(d) Let $\mathcal W$ be a non-empty open subset of $\{v\in C^3(\{|y|\le1\}):v(0)=0,\nabla v(0)=0\}$. There is $c>0$ such that for $\delta\le\delta_0$ and $|s|\le\delta_0$: $\mathbb P(\Phi(x+\cdot)-\Phi(x)\in\mathcal W\,|\,\Phi(x)=s,\nabla\Phi(x)=0)\ge c$.

*Proof.* (c) $g$ and $\nabla g$ are uncorrelated at a point, and $\Lambda=\kappa_1^{-1}\int\rho_1\,\xi\otimes\xi\,d\xi$ is positive definite, since $\rho_1$ is not supported in a hyperplane. (a), (b) $\Phi$ is the sum of independent fields, one of which is $\sqrt{\kappa_1-\delta^2}g'$ with $\kappa_1-\delta^2\ge\frac34\kappa_1$; so it is enough to bound from below the determinants of the covariance matrices of $(g,\nabla g)(x)$ and of $\mathcal Z=(g(x),\nabla g(x),g(y),\nabla g(y))$. The first one is $\det\Lambda$. A linear relation between the components of $\mathcal Z$ would mean $\lambda_0+i\lambda\cdot\xi+(\lambda_0'+i\lambda'\cdot\xi)e^{i\xi\cdot(y-x)}=0$ for almost every $\xi$ with $\rho_1(\xi)>0$, a set of positive measure. The left side is real-analytic, so it vanishes identically, and all coefficients are $0$ as $y\ne x$. So the determinant is positive for $y\ne x$; it depends continuously on $y-x$, and it tends to $(\det\Lambda)^2$ as $|y-x|\to\infty$, because $k$ and its derivatives tend to $0$. The second derivatives of $\Phi$ have bounded variances ($\mathbb E|\nabla^2F|^2<\infty$ for a field with $C^3$ paths), and conditional means are linear in $a,a'$ with bounded coefficients. (d) Let $\Phi_x=\Phi(x+\cdot)$ on $\{|y|\le1\}$. By the regression formula $\Phi_x=\Phi(x)b_0+\sum_i\partial_i\Phi(x)b_i+\Phi^\perp$ (up to the mean $-\ell$, which is included in the same way) with $C^3$ functions $b_i$ and a Gaussian field $\Phi^\perp$ that is independent of $A(x)$. All these objects depend continuously on $\delta\in[0,\delta_0]$ (in $C^3$, respectively in law in $C^3$), so by the portmanteau theorem it is enough to show that the probability is positive for $\delta=0$, $s=0$. For $\delta=0$, $\Phi_x$ has the law of $F-\ell$. The Cameron–Martin space of $F$ contains the functions $\int h\rho_1e^{i\xi\cdot y}d\xi$ with bounded $h$, $h(-\xi)=\overline{h(\xi)}$. They are dense in $C^3(\{|y|\le1\})$: a continuous linear functional on $C^3$ that vanishes on them is a distribution with compact support whose Fourier transform, a real-analytic function, vanishes where $\rho_1>0$, hence everywhere. So the support of the law of $\Phi_x$ in $C^3$ is the whole space, and the law of $\Phi_x$ given $A(x)=0$, which is the image of the law of $\Phi_x$ under the continuous projection $v\mapsto v-v(0)b_0-\sum\partial_iv(0)b_i$ (plus a fixed function), has the support $\{v:v(0)=0,\nabla v(0)=0\}$. $\square$

---

## 4. The count along a path

Let $u_0,u_1\in C^3(\mathbb R^d)$ and $u_t=(1-t)u_0+tu_1$. $N(u)$ denotes the number of components of $\{u=0\}$ (case LS) or of $\{u\ge0\}$ (case ES) that are contained in $D_R$. An *interior event* is a zero $(t,x)$, $t\in[0,1]$, $x\in\overline{D_R}$, of $Y(t,x)=(u_t(x),\nabla u_t(x))\in\mathbb R^{d+1}$. A *boundary event* is a point $(t,x)$, $t\in[0,1]$, with $x$ in the sphere $\partial D_R$, or in the relative interior of a $(d-1)$-dimensional face of the cube, such that $u_t(x)=0$ and the derivatives of $u_t$ at $x$ tangential to $\partial D_R$ vanish. The path is called *generic* if there are finitely many events, all with $t\in(0,1)$; all interior events have $x\in D_R$ and a non-vanishing Jacobian determinant of $Y$; and $\nabla u_0\ne0$ on $\{u_0=0\}\cap\overline{D_R}$, $\nabla u_1\neq0$ on $\{u_1=0\}\cap\overline{D_R}$.

**Lemma 4.1.** For a generic path
$$N(u_1)-N(u_0)=\sum_{\mathsf e}j(\mathsf e),\qquad j(\mathsf e)\in\{-1,0,1\},$$
where the sum is over all events. If $\mathsf e=(t_*,x_*)$ is an interior event and $\nabla^2u_{t_*}(x_*)$ is negative definite, then $j(\mathsf e)=\operatorname{sgn}\partial_tu_{t_*}(x_*)$.

*Proof.* The Jacobian of $Y$ at an interior event is $\pm\partial_tu_t\det\nabla^2u_t$. We follow the *counted* components, i.e. those contained in the open set $D_R$; they are compact. Let $\gamma$ be a counted component at the time $t$ such that no interior event $(t,x)$ has $x\in\gamma$. Then $\nabla u_t\ne0$ on the zero set in $\gamma$, and $\gamma$ is isolated from the other components. By the implicit function theorem (flow of a vector field $X$ with $\partial_tu_t+X\cdot\nabla u_t=0$ near the zero set in $\gamma$) $\gamma$ moves for times near $t$ as an isotopic family of components.

*Without interior events.* Such a family $\gamma_t$ stops to be counted, or starts to be counted, at a time $t_*$ only if $\gamma_{t_*}\subset\overline{D_R}$ meets $\partial D_R$ at a point $x$. There $u_{t_*}(x)=0$, and the hypersurface $\{u_{t_*}=0\}$ near $x$ lies in $\overline{D_R}$ (in the case ES, $\{u_{t_*}\ge0\}$ near $x$ lies in $\overline{D_R}$, hence also its boundary). The tangent hyperplane of this hypersurface at $x$ then lies in the tangent cone of $\overline{D_R}$ at $x$. At a point of a face of dimension $\le d-2$ of the cube this cone contains no hyperplane; so $x$ is in $\partial D_R$ of the ball or in the relative interior of a $(d-1)$-dimensional face, and the tangent hyperplane is that of $\partial D_R$. Hence $(t_*,x)$ is a boundary event. Different components have different points $x$. So at the time $t_*$ the number of counted components changes by at most the number of boundary events at this time.

*An interior event $(t_*,x_*)$.* Let $B$ be a small ball around $x_*$, $B\subset D_R$. By the Morse lemma with a parameter, $u_t=\mathsf c(t)+|y''|^2-|y'|^2$ in $B$ in suitable coordinates $y=(y',y'')$, $y'\in\mathbb R^i$, with $\mathsf c(t_*)=0$, $\mathsf c'(t_*)=\partial_tu_{t_*}(x_*)\ne0$. Outside $B$ nothing changes for $t$ near $t_*$ except by isotopy (other events at the same time are treated one after the other). If $i=d$ (a maximum), $\{u_t=0\}\cap B$ and $\{u_t\ge0\}\cap B$ are empty for $\mathsf c(t)<0$ and one small sphere, or one small ball, for $\mathsf c(t)>0$. This is the last claim of the lemma. If $i=0$ (a minimum), one component of $\{u_t=0\}$ disappears or appears, and in the case ES the number of components does not change. Let $1\le i\le d-1$. In the case LS the set $\{u_t=0\}\cap B$ is $\{|y'|^2-|y''|^2=\mathsf c(t)\}$; it consists of one or two connected pieces, on both sides of $t_*$, and for $\mathsf c(t)$ of one sign it is connected if $d\ge3$. In the case ES the set $\{u_t\ge0\}\cap B$ is connected for one sign of $\mathsf c(t)$ and has at most two connected pieces for the other sign. So for $d\ge3$, and for $d=2$ in the case ES, the change at $t_*$ consists of connecting two pieces, or of separating one piece into two, or of nothing; the number of components that pass through $B$ changes by at most $1$. If two components are connected, the new component is contained in $D_R$ if and only if both old ones are. So the number of counted components changes by at most $1$. In the case $d=2$, LS, $i=1$, two arcs in $B$ are replaced by two other arcs with the same four end points. The components through $B$ are one or two before and after. If there are two before, both counted, they are merged into one; if one of the components through $B$ is not contained in $D_R$, the same holds after the change, since the parts outside $B$ are the same, and there is at most one counted component through $B$ before and after. By symmetry the number of counted components changes by at most $1$. $\square$

---

## 5. A second law for $g$

Let $\mathcal H$ be the Hilbert space with the reproducing kernel $k(x-y)$, $k_x=k(x-\cdot)$; $g$ is the standard Gaussian process on $\mathcal H$, $\langle g,k_x\rangle=g(x)$. The functionals $u\mapsto\partial^\gamma u(x)$ on $\mathcal H$ have norms $\le C_\gamma$.

**Lemma 5.1 (Chapman–Robbins).** Let $G$ be a Hilbert–Schmidt operator on $\mathcal H$, $\tau>0$, $\tau\|G\|_{op}\le\frac18$. The law of $(1+\tau G)g$ is absolutely continuous with respect to that of $g$, and for every functional $X$ with $\mathbb EX(g)^2<\infty$
$$|\mathbb EX((1+\tau G)g)-\mathbb EX(g)|^2\le\operatorname{Var}X(g)\,(e^{5\tau^2\|G\|_{HS}^2}-1).$$

*Proof.* The covariance operator of $(1+\tau G)g$ is $1+S$ with $S=\tau(G+G^*)+\tau^2GG^*$, $\|S\|_{op}<\frac3{10}$, $\|S\|_{HS}\le\frac{17}8\tau\|G\|_{HS}$. In an eigenbasis of $S$ the coordinates are independent $N(0,1+\sigma_i)$ variables, and the density of $N(0,1+\sigma)$ with respect to $N(0,1)$ has the second moment $(1-\sigma^2)^{-1/2}\le e^{\sigma^2}$ if $\sigma^2\le\frac34$. So the density $L$ satisfies $\mathbb EL^2\le e^{\|S\|_{HS}^2}\le e^{5\tau^2\|G\|_{HS}^2}$, and the difference of the means is $\mathbb E[(X-\mathbb EX)(L-1)]$. $\square$

*The operator.* Let $I\subset\mathbb R^d$ be finite, $n_I=\#I$, $d_p\in\{\pm1\}$ ($p\in I$), $\Gamma=(k(p-q))_{p,q\in I}$, $\mathcal E=\sum_{p\ne q}k(p-q)^2=\|\Gamma-1\|_{HS}^2$, $P$ the orthogonal projection of $\mathbb R^I$ onto the span of the eigenvectors of $\Gamma$ with eigenvalues in $[\frac12,\frac32]$, $\Gamma_P^{-1}$ the inverse of $\Gamma$ on the range of $P$, extended by $0$, $\mathsf D=\operatorname{diag}(d_p)$, $\mathrm{ev}\,u=(u(p))_{p\in I}$, and
$$G=\mathrm{ev}^*\,\Gamma_P^{-1}\,P\mathsf DP\,\mathrm{ev}.\tag{5.1}$$
For $p\in I$ and $x\in\mathbb R^d$ let
$$E_p(x)=(Gg)(x)-d_p\,g(p)\,k(x-p),\qquad b_p(x)=(\mathbb EE_p(x)^2)^{1/2},\qquad b(x)=(\mathbb E(Gg)(x)^2)^{1/2}.$$

**Lemma 5.2.** (a) $\|G\|_{op}\le\sqrt3$ and $\|G\|_{HS}^2\le3n_I$. (b) $b(x)^2\le6\sum_{q\in I}k(x-q)^2$ and $b(x)^2\le3$. (c) For $0<r\le1$ let $k^*(y)=\sup_{|h|\le r}|k(y+h)|$. Then $\sum_{p\in I}\sup_{|x-p|\le r}b_p(x)^2\le C\sum_{p\ne q\in I}k^*(p-q)^2+C\mathcal E$ with an absolute constant $C$.

*Proof.* (a) $(\Gamma_P^{-1})^{1/2}\mathrm{ev}\,\mathrm{ev}^*(\Gamma_P^{-1})^{1/2}=P$ and $\|P\,\mathrm{ev}\|^2=\|P\Gamma P\|\le\frac32$, $\|(\Gamma_P^{-1})^{1/2}\|\le\sqrt2$. So $\|G\|_{op}\le\sqrt3$ and $\|G\|_{HS}\le\sqrt3\|P\mathsf DP\|_{HS}\le\sqrt{3n_I}$. (b) With $K_x=(k(x-q))_{q\in I}$, $(Gg)(x)=\langle v,\mathrm{ev}\,g\rangle$, $v=P\mathsf DP\Gamma_P^{-1}K_x$, and $\mathbb E(Gg)(x)^2=\langle\Gamma v,v\rangle\le\frac32|v|^2\le6|K_x|^2$, because $v$ is in the range of $P$ and $\|\Gamma_P^{-1}\|\le2$. Also $b(x)\le\|G\|_{op}\|k_x\|$. (c) Let $\mathbf e_p$ be the unit vectors of $\mathbb R^I$ and $K_x=k(x-p)\mathbf e_p+\kappa_x$, so $\kappa_x=(k(x-q)\mathbf 1_{q\ne p})_q$. Then $E_p(x)=\langle v,\mathrm{ev}\,g\rangle$ with
$$v=P\mathsf DP\Gamma_P^{-1}\kappa_x+k(x-p)w_p,\qquad w_p=P\mathsf DP\Gamma_P^{-1}\mathbf e_p-\mathsf D\mathbf e_p=P\mathsf D(\Gamma_P^{-1}-1)\mathbf e_p-(1-P)\mathsf D\mathbf e_p .$$
(Note $P\Gamma_P^{-1}=\Gamma_P^{-1}$.) By (b) the first part contributes at most $6|\kappa_x|^2$ to $\langle\Gamma v,v\rangle$, up to the factor $2$ in $\langle\Gamma(v+v'),v+v'\rangle\le2\langle\Gamma v,v\rangle+2\langle\Gamma v',v'\rangle$. For $|x-p|\le r$, $|\kappa_x|^2\le\sum_{q\ne p}k^*(p-q)^2$ ($k$ is even). It remains to bound $\sum_p\langle\Gamma w_p,w_p\rangle$. The eigenvalues $\gamma$ of $\Gamma$ on the range of $1-P$ satisfy $(\gamma-1)^2>\frac14$, so $\operatorname{tr}(1-P)\le4\mathcal E$ and $\operatorname{tr}((1-P)\Gamma)\le\operatorname{tr}(1-P)+(\operatorname{tr}(1-P))^{1/2}\mathcal E^{1/2}\le6\mathcal E$. Hence
$$\sum_p\langle\Gamma(1-P)\mathsf D\mathbf e_p,(1-P)\mathsf D\mathbf e_p\rangle=\operatorname{tr}\big(\mathsf D(1-P)\Gamma(1-P)\mathsf D\big)\le6\mathcal E,$$
$$\sum_p\langle\Gamma P\mathsf D(\Gamma_P^{-1}-1)\mathbf e_p,P\mathsf D(\Gamma_P^{-1}-1)\mathbf e_p\rangle\le\tfrac32\|\Gamma_P^{-1}-1\|_{HS}^2\le\tfrac32(4\mathcal E+\operatorname{tr}(1-P))\le12\,\mathcal E,$$
since $|\gamma^{-1}-1|\le2|\gamma-1|$ for $\gamma\ge\frac12$. $\square$

---

## 6. Marked points

Let $r_1\in(0,\frac12)$ be a small constant, fixed in Section 7. A point $p$ is *marked* if $p\in D_R$, $\operatorname{dist}(p,\partial D_R)\ge1$, $\nabla\Phi(p)=0$, $\frac\delta2\le|\Phi(p)|\le\delta$, and the function $v(y)=\Phi(p+y)-\Phi(p)$ satisfies $\|v+|y|^2\|_{C^3(\{|y|\le1\})}<\frac1{4d}$. Then $-\nabla^2\Phi\ge I$ on $B(p,1)$, so $p$ is a local maximum and the only critical point of $\Phi$ in $B(p,1)$, and
$$|\nabla\Phi(p+y)|\ge|y|,\qquad|\nabla^2\Phi(p+y)|\le3,\qquad|\nabla\Phi(p+y)-\nabla^2\Phi(p)y|+|\Phi(p+y)-\Phi(p)|\le C|y|^2\qquad(|y|\le1).\tag{6.1}$$
Let $I$ be the set of the marked points. It depends on $\Phi$ only. Different marked points have distance at least $1$. For $p\in I$ let $\theta_p=-\Phi(p)/\delta$, so $\frac12\le|\theta_p|\le1$, and $d_p=\operatorname{sgn}\theta_p$. Let $G$ be the operator (5.1) for these $I$ and $d_p$, $\mathcal E$ as above, and $\mathcal E^*=\sum_{p\ne q\in I}k^*(p-q)^2$ with $k^*$ from Lemma 5.2(c), $r=r_1$.

**Lemma 6.1.** There is $c_4>0$, independent of $\delta\le\delta_0$, such that for large $R$
$$2c_4\,\delta R^d\le\mathbb En_I\le C\delta R^d,\qquad\mathbb En_I^2\le C(\delta R^d)^2,\qquad\mathbb E[\mathcal E+\mathcal E^*]\le C\delta^2R^d .$$

*Proof.* We use the Kac–Rice formulas for the critical points of $\Phi$ with marks (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorems 6.2–6.4). Marked points are critical points with $|\Phi|\le\delta$; by Lemma 3.1(a) their mean number is at most $CR^d\delta$, and by Lemma 3.1(b) with $r=1$ the mean of $\sum_{p\ne q\in I}w(p-q)$ is at most $C\delta^2R^d\int w$ for every Borel function $w\ge0$. With $w=\mathbf 1$ on the ball of radius $CR$ we get $\mathbb En_I^2\le C\delta R^d+C\delta^2R^{2d}$. With $w=k^2$ and $w=(k^*)^2$ we get the last claim, because $k^*\in L^2$: by Sobolev's inequality $k^*(y)^2\le C\sum_{|\gamma|\le d}\int_{B(y,2)}|\partial^\gamma k|^2$. *Lower bound:* the set $\mathcal W$ of all $v$ with $v(0)=0$, $\nabla v(0)=0$ and $\|v+|y|^2\|_{C^3}<\frac1{4d}$ is open and contains $-|y|^2$. So by Lemma 3.1(d), and since $|\det\nabla^2v(0)|\ge1$ for $v\in\mathcal W$,
$$\mathbb En_I\ge|\{x\in D_R:\operatorname{dist}(x,\partial D_R)\ge1\}|\int_{\delta/2\le|s|\le\delta}c\,p(s,0)\,ds ,$$
where $p(s,0)$ is the density of $A(x)$ at $(s,0)$. It is at least $c$ for $|s|\le\delta_0$ and $\delta\le\delta_0$, because it depends continuously on $(s,\delta)$ and is positive. $\square$

---

## 7. Proof of Theorem H

We may assume that $\operatorname{Var}N_\star(R)<\infty$. Let $\tau=(\delta R^d)^{-1/2}$,
$$g_t=(1+t\tau G)g,\qquad U_t=\Phi+\delta g_t\qquad(0\le t\le1).$$
$U_0$ has the law of $F-\ell$, so $N(U_0)$ has the law of $N_\star(R)$ ($N$ as in Section 4). $\mathbb P_1,\mathbb E_1$ denote conditional probability and expectation given $\Phi$.

**Step 1 (two laws).** By Lemma 6.1 there is $K_0$, independent of $\delta$, such that $\mathcal A=\{n_I\le K_0\delta R^d\}$ satisfies $\mathbb E[n_I\mathbf 1_{\mathcal A}]\ge\mathbb En_I-\mathbb En_I^2/(K_0\delta R^d)\ge c_4\delta R^d$. On $\mathcal A$, $5\tau^2\|G\|_{HS}^2\le15K_0$, and $\tau\|G\|_{op}\le\frac18$ for large $R$. By Lemma 5.1, applied given $\Phi$ to $X(g)=N(\Phi+\delta g)$, for $Q=\mathbb E_1[N(U_1)-N(U_0)]$
$$Q^2\le e^{15K_0}\operatorname{Var}(N(U_0)|\Phi)\qquad\text{on }\mathcal A.\tag{7.1}$$

**Step 2 (Kac–Rice given $\Phi$).** By Lemma 5.2(a) and Lemma 3.1(c) the covariance matrix of $(g_t,\nabla g_t)(x)$ differs from $\operatorname{diag}(1,\Lambda)$ by at most $C\tau$, for all $x,t$, and all derivatives of $g_t$ of a fixed order have bounded variances. Let $z(x)=-\frac1\delta A(x)\in\mathbb R^{d+1}$. Given $\Phi$, $Y(t,x)=(U_t,\nabla U_t)(x)$ is a Gaussian field with $C^2$ paths, $Y(t,x)=0$ means $(g_t,\nabla g_t)(x)=z(x)$, and its density at $0$ is
$$\mathsf p_{t,x}=\delta^{-d-1}\,p_{(g_t,\nabla g_t)(x)}(z(x))\le C\delta^{-d-1}e^{-c|z(x)|^2}.\tag{7.2}$$
In the same way the fields formed by $U_t$ and its tangential derivatives on the $(d-1)$-dimensional faces of $\partial D_R$ (or on the sphere $\partial D_R$) are non-degenerate. So given $\Phi$ the path $(U_t)$ is almost surely generic in the sense of Section 4 (Azaïs–Wschebor, Proposition 6.5; Bulinskaya's lemma, Adler–Taylor, *Random Fields and Geometry*, Lemma 11.2.10). The Kac–Rice formula, also with signs and marks, holds for the interior events; the Jacobian of $Y$ has the modulus $|\partial_tU_t||\det\nabla^2U_t|$ with $\partial_tU_t=\delta\tau\,Gg$. Under the condition $Y(t,x)=0$ a Gaussian variable of the form $\langle g,h\rangle$ has a variance at most $\|h\|^2$ and a mean of modulus at most $C\|h\||z(x)|$.

**Step 3 (events near a marked point).** *Let $p\in I$, $V_p=B(p,r_1)$. If $r_1$ and then $\delta_0$ are small enough, then for large $R$*
$$\mathbb E_1\sum_{\mathsf e\in[0,1]\times V_p}j(\mathsf e)\ge c_5\tau-C\tau\sup_{V_p}b_p,\qquad c_5>0\text{ independent of }\delta .$$
Let $j'(\mathsf e)=\operatorname{sgn}\partial_tU_t(x)$ for an interior event $\mathsf e=(t,x)$. By Lemma 4.1 $j=j'$ if $\nabla^2U_t(x)$ is negative definite. As $-\nabla^2\Phi\ge I$ on $V_p$, this is the case if $\delta|\nabla^2g_t(x)|\le\frac12$. So
$$\mathbb E_1\sum j(\mathsf e)\ge\mathbb E_1\sum j'(\mathsf e)-2\,\mathbb E_1\#\{\mathsf e:\delta|\nabla^2g_t(x)|>\tfrac12\}.$$
Write $x=p+\delta w$, $|w|\le r_1/\delta$. By (6.1) $z(x)=(\theta_p,0)-(0,\nabla^2\Phi(p)w)+O(\delta|w|^2)$, and $|z(x)|\ge|w|$; also $|z(x)|\le C(1+|w|)$.

*The main term.* By the Kac–Rice formula with signs
$$\mathbb E_1\sum j'(\mathsf e)=\int_0^1\!\!\int_{V_p}\mathbb E_1\big[\delta\tau\,(Gg)(x)\,|\det\nabla^2U_t(x)|\,\big|\,Y(t,x)=0\big]\,\mathsf p_{t,x}\,dx\,dt,\qquad(Gg)(x)=d_pg(p)k(x-p)+E_p(x).$$
Under the condition, $g_t(x)=\theta_p+O(\delta|w|^2)$. The variable $g(p)-g_t(x)$ has the form $\langle g,h\rangle$ with $\|h\|\le C(|x-p|+\tau)\le C(\delta|w|+\tau)$, so $g(p)=\theta_p+\zeta$, where $\zeta$ has the conditional second moment at most $C(\delta+\tau)^2(1+|w|)^4$. Moreover $\nabla^2U_t(x)=\nabla^2\Phi(x)+\delta\nabla^2g_t(x)$; so $|\det\nabla^2U_t(x)|$ has bounded conditional moments up to a factor $(1+|w|)^C$, and for $|w|\le1$ its conditional mean is at least $\frac12$ if $\delta$ is small. As $d_p\theta_p=|\theta_p|\ge\frac12$ and $k(x-p)\ge\frac12$ on $V_p$ for small $r_1$, the contribution of $d_pg(p)k(x-p)$ to the integrand is at least
$$\delta\tau\,\mathsf p_{t,x}\Big(\tfrac18\mathbf 1\{|w|\le1\}-C(\delta+\tau)(1+|w|)^C\Big).$$
By (7.2) $\delta\,\mathsf p_{t,x}\,dx\le Ce^{-c|w|^2}dw$, and $\delta\,\mathsf p_{t,x}\,dx\ge c\,dw$ for $|w|\le1$. So the integral of this contribution is at least $c\tau-C(\delta+\tau)\tau$. The contribution of $E_p(x)$, whose conditional second moment is at most $Cb_p(x)^2(1+|w|)^2$, is at most $C\tau\sup_{V_p}b_p\int(1+|w|)^Ce^{-c|w|^2}dw$ in modulus.

*The events with a large Hessian.* By the Kac–Rice formula their mean number is at most
$$\int_0^1\!\!\int_{V_p}\delta\tau\,\mathbb E_1\big[|(Gg)(x)||\det\nabla^2U_t(x)|\mathbf 1\{\delta|\nabla^2g_t(x)|>\tfrac12\}\,\big|\,Y(t,x)=0\big]\mathsf p_{t,x}\,dx\,dt .$$
Under the condition the mean of $\delta\nabla^2g_t(x)$ is at most $C\delta(1+|w|)\le C(\delta+r_1)\le\frac14$ if $r_1$ and $\delta$ are small, and its variance is at most $C\delta^2$; so the event in the indicator has conditional probability at most $Ce^{-c/\delta^2}$. With $b(x)^2\le3$ and the Cauchy–Schwarz inequality the integral is at most $C\tau e^{-c/\delta^2}\le C\tau\delta$. Together this proves the claim for $\delta\le\delta_0$ and large $R$ ($\tau\to0$).

**Step 4 (all other interior events).** Let $D^*=D_R\setminus\bigcup_{p\in I}V_p$, and let $\mathcal N_1$ be the number of the interior events with $x\in D^*$. *Then $\mathbb E\mathcal N_1\le C\delta R^{d/2}$.* By Step 2 and the Cauchy–Schwarz inequality
$$\mathbb E_1\mathcal N_1\le\int_{D^*}\delta\tau\,Cb(x)(1+|z|)(|\nabla^2\Phi(x)|+1+|z|)^d\,\delta^{-d-1}e^{-c|z|^2}dx\le C\tau\int_{D^*}\delta^{-d}\,b\,(1+|\nabla^2\Phi|)^de^{-c'|z|^2}dx,$$
so $\mathbb E\mathcal N_1\le C\tau(\mathcal I_1\mathcal I_2)^{1/2}$ with $\mathcal I_1=\mathbb E\int_{D_R}\delta^{-d}(1+|\nabla^2\Phi|)^{2d}e^{-c'|z|^2}dx$ and $\mathcal I_2=\mathbb E\int_{D^*}\delta^{-d}b^2e^{-c'|z|^2}dx$. By Lemma 3.1(a)
$$\mathcal I_1\le CR^d\delta^{-d}\int_{\mathbb R^{d+1}}(1+|a|)^{2d}e^{-c'|a|^2/\delta^2}da\le C\delta R^d .$$
By Lemma 5.2(b), $b(x)^2\le6\sum_{q\in I}k(x-q)^2$, and $|x-q|\ge r_1$ for $x\in D^*$, $q\in I$. By the Kac–Rice formula for the critical points $q$ of $\Phi$ with the marks $\Phi(q)$ and $A(x)$ and by Lemma 3.1(b) with $r=r_1$
$$\mathcal I_2\le C\delta^{-d}\int_{D_R}\!\int_{\mathbb R^d}k(x-q)^2\int_{|s|\le\delta}\int_{\mathbb R^{d+1}}(1+|a|)^de^{-c'|a|^2/\delta^2}da\,ds\,dq\,dx\le C\delta^{-d}\cdot\delta\cdot\delta^{d+1}R^d\|k\|_{L^2}^2=C\delta^2R^d .$$
Hence $\mathbb E\mathcal N_1\le C(\delta R^d)^{-1/2}(\delta^3R^{2d})^{1/2}=C\delta R^{d/2}$.

**Step 5 (boundary events).** Let $\mathcal N_2$ be their number. On a $(d-1)$-dimensional face (or on the sphere, whose curvature is at most $1$) the Kac–Rice formula for $U_t$ and its $d-1$ tangential derivatives, with $z'(x)=-\frac1\delta(\Phi,\nabla_{tan}\Phi)(x)\in\mathbb R^d$ and $b\le\sqrt3$, gives
$$\mathbb E\mathcal N_2\le C\tau\int_{\partial D_R}\delta^{1-d}\,\mathbb E\big[(1+|\nabla^2\Phi|+|\nabla\Phi|)^{d-1}e^{-c'|z'(x)|^2}\big]dS(x)\le C\tau\,\delta^{1-d}\cdot\delta^d\cdot R^{d-1}=C\delta^{1/2}R^{d/2-1}.$$

**Step 6 (conclusion).** By Lemma 4.1 $N(U_1)-N(U_0)\ge\sum_{p\in I}\sum_{\mathsf e\in[0,1]\times V_p}j(\mathsf e)-\mathcal N_1-\mathcal N_2$ (the balls $V_p$ are disjoint, because $r_1<\frac12$ and different marked points have distance at least $1$). With Step 3 and $\sum_p\sup_{V_p}b_p\le(n_I\sum_p\sup_{V_p}b_p^2)^{1/2}\le C(n_I(\mathcal E+\mathcal E^*))^{1/2}$ (Lemma 5.2(c))
$$Q\ge c_5\tau n_I-C\tau\big(n_I(\mathcal E+\mathcal E^*)\big)^{1/2}-\mathbb E_1[\mathcal N_1+\mathcal N_2].$$
Multiply by $\mathbf 1_{\mathcal A}$ and take the expectation. By Step 1 and Lemma 6.1
$$\mathbb E[Q\mathbf 1_{\mathcal A}]\ge c_4c_5\tau\delta R^d-C\tau(\delta R^d)^{1/2}(\delta^2R^d)^{1/2}-C\delta R^{d/2}-C\delta^{1/2}R^{d/2-1}\ge\big(c_4c_5\sqrt\delta-C_6\delta\big)R^{d/2}-C_6\delta^{1/2}R^{d/2-1}.$$
$c_4,c_5,C_6,K_0$ do not depend on $\delta$. Fix $\delta\le\delta_0$ with $C_6\sqrt\delta\le\frac12c_4c_5$. Then $\mathbb E[Q\mathbf 1_{\mathcal A}]\ge\frac14c_4c_5\sqrt\delta\,R^{d/2}$ for large $R$, and by (7.1)
$$\operatorname{Var}N_\star(R)\ge\mathbb E\operatorname{Var}(N(U_0)|\Phi)\ge e^{-15K_0}\,\mathbb E[Q^2\mathbf 1_{\mathcal A}]\ge e^{-15K_0}\big(\mathbb E[Q\mathbf 1_{\mathcal A}]\big)^2\ge cR^d .\qquad\square$$

*Order of the choices:* $M,\rho_1,g$; $r_1$; $\delta_0$; $c_4,K_0,c_5,C_6$; $\delta$; $R_0$.

---

## 8. Remarks

1. *What is used of $F$.* Only that a piece of the spectral measure has a bounded density with compact support, and that the paths are $C^3$. The remaining part $F_2$ may have any correlations; it enters through one- and two-point bounds that follow from the independent piece $g'$.
2. *Relation to `constructor_A5.md`.* There the covariance of the resampled field satisfies $\iint K^2\asymp n^3$, and one has to take $\delta\asymp1/n$. Here $\iint k^2\asymp R^d$, and a constant $\delta$ is enough. As $\delta$ does not tend to $0$, errors of the form $C\delta$ per marked point, which are harmless there, have to be avoided; this is done by the Kac–Rice formula with signs in Step 3.
3. *A condition on $\mu$ is necessary.* If $\mu$ is carried by a hyperplane through $0$, there are no bounded components, and the variance is $0$. The same holds for $\ell=0$, $d=2$ and $\mu$ carried by four points $\pm\xi_1,\pm\xi_2$: $F$ is a sum of two plane waves whose amplitudes are almost surely different, and such a sum has no closed nodal line. For singular $\mu$ without such degeneracies the order of the variance is a different question: for the random plane wave and $\ell=0$ only $cR\le\operatorname{Var}\le C_\gamma R^{10/3+\gamma}$ is known (lower bound: `constructor_A5.md`, audit pending).
4. *Interpolation.* The proof gives a lower bound $c\,\delta R^d$ as long as $\delta\iint k^2\le c\,R^d$. For a singular $\mu$ with a power decay $|K(x)|\le C(1+|x|)^{-\gamma}$, also for the first derivatives, $0<\gamma<\frac d2$, one expects in this way $\operatorname{Var}\ge cR^{2\gamma}$, if marked points exist. This is not worked out here.

## 9. Sanity checks

1. *Constant field added.* $F=\zeta+F_0$ with a Gaussian constant $\zeta$: $\mu$ has an atom at $0$. The theorem applies if $F_0$ has a non-singular spectral measure. The true order is $R^{2d}$ at levels where the mean density is not constant, larger than the bound.
2. *A smooth field with $\int q=0$*, $F=q*W$, $q=\Delta e^{-|x|^2/2}$: the spectral density vanishes at $0$; the theorem applies. This was one of the cases excluded in the literature.
3. *Powers of $\delta$.* Gain: $\tau\cdot\delta R^d=(\delta R^d)^{1/2}$. Errors: $\tau(\delta R^d)^{1/2}(\delta^2R^d)^{1/2}=\delta R^{d/2}$, twice. Both have the power $R^{d/2}$; only the powers of $\delta$ decide.
4. *Independence of $\delta$ of the constants.* The density of $A(x)$ is bounded uniformly in $\delta$ because $\Phi$ contains $\sqrt{\kappa_1-\delta^2}g'$ and not only $F_2$.
5. *$\delta$ and the pattern.* At a marked point the Hessian is close to $-2I$, while $\Phi(p)$ is at most $\delta$: this has probability density of order $1$ in the value $\Phi(p)$, which gives $\mathbb En_I\asymp\delta R^d$.

## 10. Match with the sheets, and what stays open

- **N225, Q2** ("Find the asymptotics of the variance of $N(R;F)$ as $R\to\infty$. It is likely that under some assumptions, similar to those of Theorem 1, the variance of the random variable $N(R;F)$ also grows as $\operatorname{vol}B(R)$"). *Lower half:* true for every field with $C^3$ paths and a non-singular spectral measure, at every level, in every dimension $d\ge2$. *Asymptotics:* if moreover $K\in L^1$, then by Theorem 3 of Beliaev–McAuley–Muirhead 2025 $\operatorname{Var}N_\star(R)=\sigma^2R^d+o(R^d)$ for cubes, and $\sigma^2>0$ by Corollary H1. (Their Assumption 1 is satisfied: the paths are $C^3$; $\partial^\alpha K(x)\to0$ for $|\alpha|\le2$ by the Riemann–Lebesgue lemma, because $\mu$ has a density $\rho$ and $\int|\xi|^6\rho<\infty$ for a field with $C^3$ paths; and the support of $\mu$ contains an open set, because $\rho$ is continuous and not $0$.) So for all these fields Q2 is answered.
- **Items (3), (4), (8) of the sheet N225** and Theorem F of `constructor_A4.md` are contained in Theorem H and Corollary H1, for cubes and for balls (the cube $(-R,R)^d$ of the sheet is $D_{2R}$ here): their spectral measures have a density which is not $0$. The proofs there are different.
- **Open:** singular spectral measures, in particular the random plane wave; the exact order for long-range correlated fields; the value of $\sigma^2$.
- **N094.** Not touched: the ensembles there are not stationary fields on $\mathbb R^d$.

## 11. Novelty and credit

*Known.* D. Beliaev, M. McAuley, S. Muirhead: variance $\ge cR^2$ in the plane if $\int K\ne0$ and the mean density has a non-zero derivative in $\ell$ (Probab. Math. Phys. 3 (2022), 105–144); $\sigma^2>0$ for $F=q*W$ with $q$ decaying faster than $|x|^{-9d}$ and $\int q>0$ (Ann. Probab. 52 (2024), 882–922, Theorem 1.3); the existence of $\sigma^2$ for $K\in L^1$ (Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745, Theorem 3), with Question 1: "Is the constant $\sigma^2\ge0$ in Theorem 3 strictly positive in general?", and the comment "At present we only know how to verify $\sigma^2>0$ for a restricted class of fields …, which includes the Bargmann–Fock field, although we expect it to be true in general." M. McAuley, arXiv:2601.04002 (2026), refers to these papers for sufficient conditions. In this project: items (3), (4), (8) of the sheet N225 (white-noise fields $q*W$ with pointwise bounds for $q$). The use of the Chapman–Robbins inequality and of Kac–Rice bounds for changes of the topology: Beliaev–McAuley–Muirhead.
*New as far as I can tell:* Theorem H, the positive answer to Question 1, and the two ideas of the proof: to resample only a piece of the field with a bounded spectral density, and to compare two laws that differ in the variances at marked points.
*Searches (22 December 2026):* full text of arXiv:2601.04002 and arXiv:2303.07823; arXiv listings for the papers of Muirhead and McAuley up to December 2026, for Gaussian fields and the number of connected components, limiting variance, positivity.

## 12. Steps an auditor should attack hardest

1. Section 3: that $\Phi$ and $g$ are independent, $\Phi+\delta g$ has the law of $F-\ell$, and all constants are uniform in $\delta\le\delta_0$; Lemma 3.1(d).
2. Lemma 4.1: components that start or stop to be contained in $D_R$, in particular at edges and corners of the cube; saddles in dimension $d\ge3$.
3. Lemma 5.2(c): the algebra for $w_p$ and the two traces.
4. Step 3: the Kac–Rice formula with signs; the size of $\zeta$; that no error of order $\delta$ (instead of $\delta\tau$) appears; the choice of $r_1$ before $\delta_0$.
5. Step 4: that $|x-q|\ge r_1$ for $x\in D^*$, and the powers of $\delta$.
6. Step 6: $\delta$ is chosen after $c_4,c_5,C_6,K_0$, which must not depend on it.

## 13. Proposed sheet text for N225 (LaTeX)

```latex
\textbf{Theorem (all fields with a non-singular spectral measure).} Let $d\ge2$, and let $F$ be a stationary centred Gaussian field on $\R^d$ with
$C^3$ paths whose spectral measure is not singular with respect to Lebesgue measure. For every $\ell\in\R$ the numbers of connected
components of $\{F=\ell\}$ and of $\{F\ge\ell\}$ that are contained in a ball or cube of size $R$ have variance at least $cR^d$ for all large
$R$. If in addition the covariance is integrable, then by \cite[Theorem~3]{BMM25} the variance in the cube $[-\frac R2,\frac R2]^d$ is
$\sigma^2R^d+o(R^d)$, and $\sigma^2>0$. This answers Question~1 of \cite{BMM25} and, for these fields, Question~2.

\emph{Proof in brief.} Split off from $F$ an independent piece $\delta g$, where $g$ has a bounded spectral density with compact support and
$\delta$ is a small constant; so $F=\ell+\Phi+\delta g$. Near a local maximum $p$ of $\Phi$ of a standard shape with $\frac\delta2\le|\Phi(p)|\le\delta$ a
small component appears if the value of $\Phi+\delta g$ there passes from negative to positive values. There are about $\delta R^d$ such
points. Change the law of $g$, depending on $\Phi$, so that the variances of the values $g(p)$ change by the relative amount $\pm\tau$,
$\tau=(\delta R^d)^{-1/2}$, with the signs for which these components become more likely. As the covariance of $g$ is square integrable, the new
law is at bounded $\chi^2$-distance from the old one. The conditional mean of the count increases by at least $c(\delta R^d)^{1/2}$ from these
points, and by the Kac--Rice formula all other changes of the topology have a mean number of at most $C\delta R^{d/2}$. For small $\delta$ the
first number is larger, and the Chapman--Robbins inequality gives the claim.
```

## Errata after the audit

Added on 22 December 2026, 03:05 PT, when parts F and G were recorded. The text above is unchanged (md5 2cd8557c177cca934d4543257a30d527). No theorem, lemma or proof is affected. F1–F4 are fixes of `audit_hostile_F.md`.

1. (F1; Section 10.) Items (3) and (8) of the sheet N225 assume only $q\in C^3$ with bounds for the derivatives of order at most $3$. This guarantees $C^2$ paths of $q*W$, not $C^3$ paths. So (3) and (8) are contained in Theorem H if the paths are $C^3$; item (4) and Theorem F of `constructor_A4.md` (item (15) of the sheet) always are.
2. (F2; Sections 10 and 13.) Question 2 is about balls, Theorem 3 of Beliaev–McAuley–Muirhead (2025) about boxes. So "Q2 is answered" is to be read as: for integrable covariance the variance in cubes is $\sigma^2R^d+o(R^d)$ with $\sigma^2>0$; in balls Theorem H gives the lower bound $cR^d$.
3. (F3; Section 11.) Beliaev, McAuley and Muirhead do not use the Chapman–Robbins inequality. The scheme (compare the mean count under two laws of the field that are close to each other) is theirs (Probab. Math. Phys. 3 (2022), 105–144, Section 2.3); they use the total variation distance and a lemma of S. Chatterjee (Ann. Probab. 47 (2019), 2140–2171), and for the random plane wave the second law is a change of the amplitude of the field, that is, of all variances by the same factor. Positivity of the limiting variance under other hypotheses ($F=q*W$ with very fast decay, $\int q\ne0$, levels with a percolation assumption) is also in C. Hirsch, R. Lachièze-Rey, Ann. Appl. Probab. 36 (2026), 4430–4464, Theorem 5.
4. (F4; Sections 2 and 13.) "The cost … is bounded because the covariance of $g$ is square integrable" gives the wrong reason. The $\chi^2$-distance is bounded for arbitrary correlations, because $\|G\|_{HS}^2\le3n_I$ (Lemma 5.2(a)) and $n_I\le K_0\delta R^d$ on $\mathcal A$. The square integrability is needed for the effect of the change at the marked points (the terms $E_p$) and for the bound of the number of all other events. To first order the *variances* of the values $g(p)$ change by the relative amount $\pm2\tau$, the *standard deviations* by $\pm\tau$.
5. (Section 4.) Boundary events are finitely many because there are none on the faces of dimension at most $d-2$ (Bulinskaya's lemma: $d-1$ parameters, $d$ conditions). In the paragraph "Without interior events" one has to add: components that are counted at times $t_n\to t_*$ belong, for large $n$, to families $\gamma_t$ as described there. If several events happen at the same time, $j(\mathsf e)$ depends on the order in which they are treated; the rule for maxima does not.
6. (Section 13.) The proposed text is replaced by Theorem B of the sheet N225.

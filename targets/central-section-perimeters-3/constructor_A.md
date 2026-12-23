Curated by Paata Ivanisvili

# Constant perimeters of central sections: convex bodies that are only Hausdorff-close to the ball (N114, local question)

Constructor A. Problem N114 (Gardner, *Geometric Tomography*, Problem 7.6, existence; Alfonseca–Nazarov–Ryabogin–Yaskin 2023, Section 7, Problem 3). Started 22 December 2026, 05:46 PT; this version: see `MAIN_READY.txt`.

**Status: PROVED (the local question); the global question stays open.** Let $K\subset\mathbb R^3$ be an origin-symmetric convex body that is close to a ball in the Hausdorff metric. If all central sections of $K$ have the same perimeter, then $K$ is a ball (Theorem 1).
No smoothness of $K$ is assumed, only convexity. This answers Problem 3 of the survey "in a small neighbourhood of the unit ball", the form in which the survey says that the answer is not known; before, it was known for $C^2$ neighbourhoods (project result [CSP], Theorem A) and for bodies of revolution,
and it is false without convexity ([CSP], Theorem C). Theorem 2 is the two-body version with a stability estimate, where one of the two bodies is $C^2$-close to the ball. Not claimed: explicit constants, two bodies that are both only Hausdorff-close to the ball, and anything about bodies far from the ball.

## 0. Claims (self-contained)

*Definitions.* A convex body is a compact convex set with interior points; it is origin-symmetric if $K=-K$. For $u\in S^2$ let $\mathrm{per}_K(u)$ be the perimeter of the planar convex set $K\cap u^\perp$. $B$ is the closed unit ball. The radial function is $\rho_K(\theta)=\max\{t:t\theta\in K\}$, $\theta\in S^2$.
$\|\cdot\|_{H^{1/2}}$ is the Sobolev norm on $S^2$.

> **Theorem 1.** There is an absolute constant $\varepsilon_0>0$ with the following property. Let $K\subset\mathbb R^3$ be an origin-symmetric convex body such that $(1-\varepsilon_0)rB\subset K\subset(1+\varepsilon_0)rB$ for some $r>0$. If $\mathrm{per}_K(u)$ does not depend on $u\in S^2$, then $K$ is a ball.
>
> **Theorem 2.** There are absolute constants $\varepsilon_0>0$ and $C$ with the following property. Let $K_1,K_2\subset\mathbb R^3$ be origin-symmetric convex bodies with radial functions $\rho_1,\rho_2$, where $\rho_1\in C^2(S^2)$, $\|\rho_1-1\|_{C^2}\le\varepsilon_0$, and $(1-\varepsilon_0)B\subset K_2\subset(1+\varepsilon_0)B$.
> If $E=\mathrm{per}_{K_2}-\mathrm{per}_{K_1}$ belongs to $C^4(S^2)$ and $\|E\|_{C^4}\le\varepsilon_0$, then $\|\rho_2-\rho_1\|_{L^2(S^2)}\le C\,\|E\|_{H^{1/2}(S^2)}$. In particular, if $\mathrm{per}_{K_1}=\mathrm{per}_{K_2}$, then $K_1=K_2$.
>
> **Corollary 3.** (a) In the set of all origin-symmetric convex bodies in $\mathbb R^3$ whose central sections have equal perimeters, with the Hausdorff metric, the set of balls is open and closed. (b) Let $n\ge3$, let $K\subset\mathbb R^n$ be an origin-symmetric convex body with
> $(1-\varepsilon_0)rB\subset K\subset(1+\varepsilon_0)rB$, $\varepsilon_0$ from Theorem 1, and suppose that all sections of $K$ by two-dimensional subspaces have the same perimeter. Then $K$ is a ball.

**Claim ledger.** Theorem 1 [proved]; Theorem 2 [proved]; Corollary 3 [proved]; numerical checks of three identities in `code_A/checks.py`, `checks.out` [numerical, not used]; global question [open], see Section 10.

**The idea in five sentences.** Write $\rho=1+f$. The equation says $Rf=-I[G]$, with the Funk transform $R$ and a quadratic term $G\approx\frac12f_\tau^2$, and it gives $\|f\|_2\le C\||\nabla f|^2\|_2$. Convexity makes $f$ semiconcave, so $|\nabla f|^2\le C\mathcal Mf$ with the maximal function $\mathcal M$; this has the right scaling
but the constant is not small. A blow-up at a point at the scale $\lambda=|\nabla f(x)|$ makes the constant small: the local limit of the equation is the Monge–Ampère equation $\det D^2\psi=1$ on the whole plane for a convex $\psi$ which stays at bounded mean distance from $\frac12|z|^2$, and then $\frac12|z|^2-\psi$ is superharmonic and bounded in mean,
hence constant, although its gradient at $0$ has length $1$. Hence $|\nabla f|^2\le\eta\,\mathcal M_*f$ with $\eta$ as small as we like, and $f=0$.

## 1. Notation and elementary facts

$\sigma$ is the surface measure of $S^2$ (total mass $4\pi$), $g_0$ the metric, $\nabla,\nabla^2,\Delta$ gradient, covariant Hessian and Laplacian on $S^2$; the gradient $\nabla h(\theta)$ is regarded as a vector of $\theta^\perp\subset\mathbb R^3$. $B(x,r)\subset S^2$ is the closed geodesic ball, $\fint$ a mean value.
$C,c>0$ are absolute constants which may change from line to line. "Even" means $h(-\theta)=h(\theta)$. $J$ is the rotation by the angle $\pi/2$ in an oriented two-dimensional space; in $\theta^\perp$ we use $Jv=\theta\times v$. For a symmetric $2\times2$ matrix (or quadratic form) $A$:
$$A(Jv,Jv)=(\operatorname{tr}A)|v|^2-A(v,v).\tag{1.0}$$

**1.1 Incidence.** For $u\in S^2$ let $C_u=S^2\cap u^\perp$, with arc length. For a function $H(\theta,u)$, defined for (almost all) pairs of orthogonal unit vectors, let $I[H](u)=\int_{C_u}H(\theta,u)\,d\theta$. The invariant measure on the set of pairs gives, for bounded $H$ and $b$,
$$\int_{S^2}b(u)\,I[H](u)\,d\sigma(u)=\int_{S^2}\int_{C_\theta}H(\theta,u)\,b(u)\,du\,d\sigma(\theta).\tag{1.1}$$
$R$ is the Funk transform, $Rh=I[h]$ for functions $h$ of $\theta$ alone. Its multiplier on spherical harmonics of degree $k$ is $2\pi P_k(0)$, which is $0$ for odd $k$, and $c(1+k)^{-1/2}\le|P_k(0)|\le C(1+k)^{-1/2}$ for even $k$. So
$$\|Rh\|_{H^{1/2}}\le C\|h\|_{L^2},\qquad\|h\|_{L^2}\le C\|Rh\|_{H^{1/2}}\ \text{ for even }h.\tag{1.2}$$

**1.2 Perimeters.** Let $K$ be an origin-symmetric convex body and $\rho=\rho_K$: an even positive Lipschitz function. By Rademacher's theorem and Fubini's theorem, for almost every $u$ the function $\rho$ is differentiable at almost every point of $C_u$. For orthogonal unit vectors $\theta,u$, the vector $\tau=u\times\theta$ is a unit tangent vector of $C_u$ at $\theta$, and
$$\partial_\tau\rho(\theta)=\langle\nabla\rho(\theta),u\times\theta\rangle=\langle V(\theta),u\rangle,\qquad V=\theta\times\nabla\rho(\theta)=J\nabla\rho,\quad|V|=|\nabla\rho|.\tag{1.3}$$
Hence for almost every $u$
$$\mathrm{per}_K(u)=I[F](u),\qquad F(\theta,u)=\sqrt{\rho(\theta)^2+\langle V(\theta),u\rangle^2}.\tag{1.4}$$

**1.3 Normalization.** Let $K$ be as in Theorem 1, $\varepsilon_0\le\frac13$, and let $c$ be the common perimeter. Perimeter is monotone with respect to inclusion of planar convex sets, so $2\pi(1-\varepsilon_0)r\le c\le2\pi(1+\varepsilon_0)r$. Replace $K$ by $\frac{2\pi}cK$. Then
$$\mathrm{per}_K\equiv2\pi,\qquad\rho_K=1+f,\qquad\|f\|_\infty\le\tfrac{2\varepsilon_0}{1-\varepsilon_0}\le3\varepsilon_0 .\tag{1.5}$$
We have to show that $f=0$ if $\varepsilon_0$ is small.

**1.4 Convexity in central projection.** For $x\in S^2$ let $\theta_x(y)=(x+y)/\sqrt{1+|y|^2}$, $y\in x^\perp\cong\mathbb R^2$. This maps $x^\perp$ onto the open hemisphere with centre $x$ and $B(0,r)\subset x^\perp$ onto the cap $B(x,\arctan r)$ (interiors); $d\sigma=(1+|y|^2)^{-3/2}dy$, and $D\theta_x(0)=\mathrm{id}$.
Let $\|\cdot\|_K$ be the norm with unit ball $K$. The restriction of a norm to an affine plane is convex, so
$$p_x(y):=\|x+y\|_K=\frac{\sqrt{1+|y|^2}}{\rho_K(\theta_x(y))}\quad\text{is a convex function of }y\in x^\perp.\tag{1.6}$$
In the coordinates $y$ the metric is $\delta_{ij}+O(|y|^2)$ and the Christoffel symbols are $O(|y|)$ for $|y|\le1$.

**1.5 Maximal functions.** $\mathcal Mh(x)=\sup_{0<r\le\pi}\fint_{B(x,r)}|h|\,d\sigma$ and $\mathcal M_*h=(\mathcal M(|h|^{3/2}))^{2/3}$. By Hölder's inequality $\mathcal Mh\le\mathcal M_*h$. The maximal theorem on $L^{4/3}(S^2)$ gives
$$\|\mathcal M_*h\|_{L^2}=\|\mathcal M(|h|^{3/2})\|_{L^{4/3}}^{2/3}\le C\|h\|_{L^2}.\tag{1.7}$$
Moreover, for all $x$ and $0<r\le\pi$,
$$\fint_{B(x,r)}\mathcal Mh\,d\sigma\le C\,\mathcal M_*h(x).\tag{1.8}$$
*Proof of (1.8).* Let $y\in B(x,r)$. If $s\le r$, then $B(y,s)\subset B(x,2r)$ and $\fint_{B(y,s)}|h|\le\mathcal M(h1_{B(x,2r)})(y)$. If $r<s\le\pi$, then $B(y,s)\subset B(x,2s)$ and $\fint_{B(y,s)}|h|\le C\fint_{B(x,\min(2s,\pi))}|h|\le C\mathcal Mh(x)$.
So $\mathcal Mh\le\mathcal M(h1_{B(x,2r)})+C\mathcal Mh(x)$ on $B(x,r)$. By Hölder and the maximal theorem on $L^{3/2}$, $\fint_{B(x,r)}\mathcal M(h1_{B(x,2r)})\le C\big(\fint_{B(x,\min(2r,\pi))}|h|^{3/2}\big)^{2/3}\le C\mathcal M_*h(x)$. ∎

**1.6 Convergence of convex functions.** (i) If convex functions $\psi_n$ on $\mathbb R^2$ are bounded in $L^1(B(0,R))$ for every $R$ (for $n\ge n(R)$), then a subsequence converges locally uniformly to a convex function. (ii) If convex $\psi_n\to\psi$ locally uniformly, $\psi$ is differentiable at $z$, and $p_n\in\partial\psi_n(z)$, then $p_n\to\nabla\psi(z)$.
(iii) In the situation of (ii), $\nabla\psi_n\to\nabla\psi$ almost everywhere and in $L^2_{\rm loc}$.
*Proof.* (i) A convex function on $B(0,2R)$ is bounded from above on $B(0,R)$ by its means over discs of radius $R$, and from below by $\psi(z)\ge2\fint_{B(z,R/2)}\psi-\fint_{B(z,R)}\psi$ (average $\psi(z+w)\le\frac12\psi(z)+\frac12\psi(z+2w)$); so it is bounded on $B(0,R)$ and Lipschitz on $B(0,R/2)$ with constants that depend on the $L^1(B(0,2R))$ norm.
Use the Arzelà–Ascoli theorem. (ii) The $p_n$ are bounded. If $p_n\to p$ along a subsequence, then $\psi_n(z')\ge\psi_n(z)+\langle p_n,z'-z\rangle$ gives $p\in\partial\psi(z)=\{\nabla\psi(z)\}$. (iii) follows from (ii), since the gradients are locally uniformly bounded. ∎

## 2. Convexity bounds the gradient by means

**Lemma 2.1.** There are absolute constants $c_1>0$ and $C$ such that the following holds. Let $K$ be an origin-symmetric convex body, $f=\rho_K-1$, $\|f\|_\infty\le c_1$. Then at every point $x\in S^2$ at which $f$ is differentiable
$$|\nabla f(x)|^2\le C\,\mathcal Mf(x)\ (\le C\|f\|_\infty).$$

*Proof.* Let $\hat f=1-1/\rho_K=f/(1+f)$, so $|\hat f|\le2|f|$ and $\nabla\hat f(x)=\nabla f(x)/(1+f(x))^2$. By (1.6), $p(y)=\sqrt{1+|y|^2}\,(1-\hat f(\theta_x(y)))$ is convex on $x^\perp$, and $\nabla p(0)=-\nabla\hat f(x)=:v$. Assume $v\ne0$ and put $s=\min(|v|,\frac14)$, $e=v/|v|$ and
$$q(z)=s^{-2}(p(sz)-1)=N(z)+E(z),\qquad N(z)=s^{-2}\big(\sqrt{1+s^2|z|^2}-1\big)\in[0,\tfrac12|z|^2],\quad E(z)=-s^{-2}\sqrt{1+s^2|z|^2}\,\hat f(\theta_x(sz)).$$
$q$ is convex, $\nabla q(0)=v/s$, $|\nabla q(0)|\ge1$. Convexity gives $q(z)\ge q(0)+\langle v/s,z\rangle$, and the mean over $B(e,\frac12)$ is $\ge q(0)+1$. Averaging $q(z)\le\frac12(q(0)+q(2z))$ over $z\in B(0,\frac12)$ gives $q(0)\ge2\fint_{B(0,1/2)}q-\fint_{B(0,1)}q$. Therefore
$$\fint_{B(e,1/2)}q\ \ge\ 1+2\fint_{B(0,1/2)}q-\fint_{B(0,1)}q .$$
Here $\fint_{B(e,1/2)}N\le\frac12(1+\frac18)=\frac9{16}$, $\fint_{B(0,1/2)}N\ge0$ and $\fint_{B(0,1)}N\le\frac14$. So the means of $|E|$ over these three discs, with coefficients $1,2,1$, add up to at least $\frac34-\frac9{16}=\frac3{16}$. All three discs lie in $B(0,2)$, hence $\fint_{B(0,2)}|E|\ge c$, that is
$$\fint_{|y|<2s}|f(\theta_x(y))|\,dy\ \ge\ c\,s^2 .$$
If $\|f\|_\infty\le c_1$ with $c_1<c/16$, this excludes $s=\frac14$, so $s=|v|<\frac14$. The disc $\{|y|<2s\}$ corresponds to the cap $B(x,\arctan2s)$, and the density $(1+|y|^2)^{-3/2}$ is between $\frac12$ and $1$ there. So $|v|^2\le C\mathcal Mf(x)$, and $|\nabla f(x)|\le2|v|$. ∎

## 3. Functions with smooth dependence on the plane

For $H(\theta,u)=\sum_{\alpha\in\mathbb N_0^3}h_\alpha(\theta)\,u^\alpha$ (a fixed representation as a power series in $u\in\mathbb R^3$ with measurable coefficients) put
$$\mathsf N[H](\theta)=\sum_\alpha(1+|\alpha|)^5|h_\alpha(\theta)| .$$
Since $1+|\alpha+\beta|\le(1+|\alpha|)(1+|\beta|)$, we have $\mathsf N[HH']\le\mathsf N[H]\,\mathsf N[H']$ for the product representation.

**Lemma 3.1.** (a) $\|I[H]\|_{H^{1/2}(S^2)}\le C\,\|\mathsf N[H]\|_{L^2(S^2)}$. (b) If $\mathsf N[H](\theta)<\infty$, then the $C^4$ norm of $u\mapsto H(\theta,u)$ on the circle $C_\theta$ (derivatives with respect to arc length) is at most $C\,\mathsf N[H](\theta)$.

*Proof.* (a) $I[H](u)=\sum_\alpha u^\alpha\,Rh_\alpha(u)$. Multiplication by $u^\alpha$ has norm $\le1$ on $L^2(S^2)$ and $\le C(1+|\alpha|)$ on $H^1(S^2)$, hence $\le C(1+|\alpha|)$ on $H^{1/2}$ by interpolation. With (1.2), $\|I[H]\|_{H^{1/2}}\le C\sum_\alpha(1+|\alpha|)\|h_\alpha\|_{L^2}$. By the triangle inequality and Cauchy–Schwarz,
$\sum_\alpha(1+|\alpha|)\|h_\alpha\|_{L^2}\le\big(\sum_\alpha(1+|\alpha|)^{-4}\big)^{1/2}\big(\sum_\alpha(1+|\alpha|)^{6}\|h_\alpha\|^2_{L^2}\big)^{1/2}\le C\big\|\sum_\alpha(1+|\alpha|)^3|h_\alpha|\big\|_{L^2}$.
(b) On $C_\theta$ the monomial $u^\alpha$ is a trigonometric polynomial of degree $\le|\alpha|$ of the angle, bounded by $1$; by Bernstein's inequality its $j$-th derivative is at most $|\alpha|^j$, $j\le4$. ∎

Let $f=\rho-1$ and $V=J\nabla f$ be as in (1.3), and
$$F=\sqrt{(1+f)^2+\langle V,u\rangle^2},\qquad e=F-1,\qquad G=F-1-f,\qquad\bar e=|f|+|\nabla f|^2 .$$

**Lemma 3.2.** If $|f(\theta)|\le\frac12$ and $|\nabla f(\theta)|\le\frac18$, then, for the natural representations, $\mathsf N[G](\theta)\le C|\nabla f(\theta)|^2$, $\mathsf N[e](\theta)\le C\bar e(\theta)$ and $\mathsf N[e^2](\theta)\le C\bar e(\theta)^2$.

*Proof.* $\langle V,u\rangle^{2k}=\sum_{|\alpha|=2k}\binom{2k}\alpha V^\alpha u^\alpha$, so $\mathsf N[\langle V,u\rangle^{2k}]\le(1+2k)^5(|V_1|+|V_2|+|V_3|)^{2k}\le(1+2k)^5(3|\nabla f|^2)^k$. The binomial series is
$G=\sum_{k\ge1}\binom{1/2}k(1+f)^{1-2k}\langle V,u\rangle^{2k}$, where $|\binom{1/2}k|\le1$ and $(1+f)^{1-2k}\le2^{2k}$. So $\mathsf N[G]\le\sum_{k\ge1}(1+2k)^5(12|\nabla f|^2)^k\le C|\nabla f|^2$, because $12|\nabla f|^2\le\frac{12}{64}$. Finally $e=f+G$. ∎

**Lemma 3.3.** There is an absolute $c_2>0$: if $K$ is an origin-symmetric convex body with $\mathrm{per}_K\equiv2\pi$ and $\|f\|_\infty\le c_2$, $f=\rho_K-1$, then $\|f\|_{L^2}\le C\,\||\nabla f|^2\|_{L^2}$.

*Proof.* By Lemma 2.1, $|\nabla f|\le\frac18$ almost everywhere if $c_2$ is small. By (1.4), $2\pi=I[1+f+G]=2\pi+Rf+I[G]$ almost everywhere, so $Rf=-I[G]$. Since $f$ is even, (1.2), Lemma 3.1(a) and Lemma 3.2 give $\|f\|_2\le C\|I[G]\|_{H^{1/2}}\le C\|\mathsf N[G]\|_2\le C\||\nabla f|^2\|_2$. ∎

## 4. An exact identity

For $b\in C^\infty(S^2)$ even let $\mathcal Cb(x)=\frac12\int_{S^2}|\langle x,u\rangle|\,b(u)\,d\sigma(u)$ (cosine transform). It is well known that $\mathcal C$ is a bijection of the space $C^\infty_{\rm even}(S^2)$ onto itself; this also follows from the multipliers in Section 5, whose inverses grow like $k^{5/2}$.

**Lemma 4.1.** Let $b\in C^\infty_{\rm even}(S^2)$ and $w=\mathcal Cb$. For every $\theta\in S^2$, as quadratic forms on $T_\theta S^2=\theta^\perp$,
$$\int_{C_\theta}u\otimes u\;b(u)\,du=\nabla^2w(\theta)+w(\theta)g_0,\qquad\text{in particular}\quad\int_{C_\theta}b(u)\,du=\Delta w(\theta)+2w(\theta).$$

*Proof.* Let $W(x)=\frac12\int|\langle x,u\rangle|b(u)d\sigma(u)$, $x\in\mathbb R^3$, the extension of $w$ which is homogeneous of degree $1$. Since $b$ is even, $\nabla W(x)=\int_{\langle x,u\rangle>0}u\,b(u)\,d\sigma(u)$. For $|x|=1$ and $v\perp x$ the derivative of this in the direction $v$ is $\int_{C_x}\langle v,u\rangle\,u\,b(u)\,du$
(the half-sphere $\{\langle x+tv,u\rangle>0\}$ is bounded by a great circle which moves at $u\in C_x$ with normal velocity $\langle v,u\rangle$). So $D^2W(x)|_{x^\perp}=\int_{C_x}u\otimes u\,b$. For a function that is homogeneous of degree $1$, $D^2W(x)|_{x^\perp}=\nabla^2w+wg_0$. The second formula is the trace. ∎

**Proposition 4.2.** Let $K$ be an origin-symmetric convex body with $\mathrm{per}_K\equiv2\pi$, $f=\rho_K-1$. For every $w\in C^\infty_{\rm even}(S^2)$, with $b=\mathcal C^{-1}w$,
$$\int_{S^2}\Big[(2f+f^2)(\Delta w+2w)+w|\nabla f|^2+\nabla^2w(J\nabla f,J\nabla f)\Big]d\sigma=\int_{S^2}\int_{C_\theta}e(\theta,u)^2\,b(u)\,du\,d\sigma(\theta).\tag{4.1}$$

*Proof.* $F=1+e$ gives $F^2-1=2e+e^2$. By (1.4), $I[e]=\mathrm{per}_K-2\pi=0$ almost everywhere, hence $I[F^2-1]=I[e^2]$ almost everywhere. Here $F^2-1=2f+f^2+\langle V,u\rangle^2$. Multiply by $b(u)$, integrate over $S^2$ and use (1.1) on both sides. On the left the inner integral over $C_\theta$ is, by Lemma 4.1,
$(2f+f^2)(\Delta w+2w)+\nabla^2w(V,V)+w|V|^2$, and $V=J\nabla f$. ∎

In a flat chart, $\int D^2w(J\nabla f,J\nabla f)=-2\int w\det D^2f$ for smooth $f$. So the left side of (4.1) is the weak form of $2\Delta f-2\det\nabla^2f+$ (lower order), and the right side is quadratic in $e$.

## 5. The kernel of the inverse cosine transform

**Lemma 5.1.** For $w\in C^\infty_{\rm even}(S^2)$, $u\in S^2$ and $\operatorname{Re}s>-1$ let $T_sw(u)=\int_{S^2}|\langle x,u\rangle|^sw(x)\,d\sigma(x)$. For fixed $u$ this function of $s$ extends meromorphically to $\operatorname{Re}s>-5$, with at most simple poles at $s=-1$ and $s=-3$; on compact sets of $s$ without these points the extension is bounded uniformly in $u$ and continuous in $u$. Moreover
$$\mathcal C^{-1}w=c_0\,T_{-4}w,\qquad c_0=-\tfrac3{4\pi^2}.$$

*Proof.* With $W_u(p)=\int_0^{2\pi}w(pu+\sqrt{1-p^2}\,\omega(t))\,dt$, where $\omega(t)$, $0\le t\le2\pi$, runs through the unit circle of $u^\perp$ with unit speed, we have (since $d\sigma=dp\,dt$) $T_sw(u)=\int_{-1}^1|p|^sW_u(p)\,dp$. $W_u$ is even, bounded, and smooth on $[-\frac12,\frac12]$ with derivatives bounded uniformly in $u$. The part over $|p|\ge\frac12$ is entire in $s$, and
$$\int_{-1/2}^{1/2}|p|^sW_u\,dp=\int_{-1/2}^{1/2}|p|^s\big(W_u(p)-W_u(0)-\tfrac12W_u''(0)p^2\big)dp+\frac{2W_u(0)}{(s+1)2^{s+1}}+\frac{W_u''(0)}{(s+3)2^{s+3}},\tag{5.1}$$
where the first integral converges for $\operatorname{Re}s>-5$. This is the extension. Note that $\|T_{-4}w\|_\infty\le C\|w\|_{C^4}$.

For a spherical harmonic $Y$ of even degree $k=2m$ the Funk–Hecke formula gives $T_sY=\mu_k(s)Y$ with
$$\mu_k(s)=4\pi\int_0^1t^sP_k(t)\,dt=4\pi\,\frac{\prod_{j=0}^{m-1}(s-2j)}{\prod_{j=0}^m(s+2j+1)} .$$
(The integral is a rational function with denominator $\prod_{j=0}^m(s+2j+1)$ and numerator of degree at most $m$; it vanishes at $s=0,2,\dots,2m-2$ by orthogonality of $P_k$ to even polynomials of lower degree, and it is $\frac{1+o(1)}s$ as $s\to\infty$ because $P_k(1)=1$.) Therefore
$$\mu_k(1)\mu_k(-4)=16\pi^2\,\frac{\prod_{j<m}(1-2j)\,\prod_{j<m}(-4-2j)}{\prod_{j\le m}(2+2j)\,\prod_{j\le m}(2j-3)}=16\pi^2\cdot\frac1{2\cdot(-3)}=-\frac{8\pi^2}3,$$
since $\prod_{j\le m}(2+2j)=2\prod_{j<m}(4+2j)$, $\prod_{j\le m}(2j-3)=-3\prod_{j<m}(2j-1)$ and the signs $(-1)^m$ cancel. $\mathcal C=\frac12T_1$ has the multiplier $\frac12\mu_k(1)$. So $T_{-4}Y=-\frac{4\pi^2}3\,\mathcal C^{-1}Y$. The expansion of $w$ in spherical harmonics converges in $C^4$, and $|\mu_k(-4)|$ grows polynomially, so the formula holds for $w$. ∎

**Test functions.** Fix $\varphi\in C_c^\infty(\mathbb R^2)$ with support in $B(0,A)$, $A\ge1$. For $x_0\in S^2$ (and an isometry $x_0^\perp\cong\mathbb R^2$) and $0<\lambda\le\frac1{8A}$ let $w=w_{x_0,\lambda}\in C^\infty_{\rm even}(S^2)$ be given by $w(\pm\theta_{x_0}(y))=\varphi(y/\lambda)$, and $w=0$ on the great circle $x_0^\perp$. So $w$ is supported in the two caps $B(\pm x_0,A\lambda)$.

**Lemma 5.2.** Let $b=\mathcal C^{-1}w_{x_0,\lambda}$. There is $C_\varphi$, which depends only on $\varphi$, such that
(a) $|b(u)|\le C_\varphi\lambda^{-2}$ for all $u\in S^2$;
(b) if $r=\min(d(\theta,x_0),d(\theta,-x_0))\ge4A\lambda$ and $H\in C^4(C_\theta)$, then $\Big|\int_{C_\theta}H(u)b(u)\,du\Big|\le C_\varphi\,\lambda^2r^{-4}\|H\|_{C^4(C_\theta)}$;
(c) for every $H$ as in Section 3,
$$\Big|\int_{S^2}\int_{C_\theta}H(\theta,u)b(u)\,du\,d\sigma(\theta)\Big|\le C_\varphi\sup_{\lambda\le r\le\pi}\Big(\fint_{B(x_0,r)}\mathsf N[H]\,d\sigma+\fint_{B(-x_0,r)}\mathsf N[H]\,d\sigma\Big).$$

*Proof.* (a) Let $|p|\le\frac12$. The set of $t$ for which $pu+\sqrt{1-p^2}\,\omega(t)$ lies in the support of $w$ has measure $\le CA\lambda$, and the $j$-th derivative with respect to $p$ of $w$ along $p\mapsto pu+\sqrt{1-p^2}\,\omega(t)$ is $O(\lambda^{-j})$. So $|W_u^{(j)}(p)|\le C_\varphi\lambda^{1-j}$ for $|p|\le\frac12$, $j\le4$.
Use (5.1) with $\frac12$ replaced by $\lambda$ (same proof): at $s=-4$ the part over $|p|\le\lambda$ is at most $C\lambda\cdot\lambda^{1-4}+C\lambda^{-3}|W_u(0)|+C\lambda^{-1}|W_u''(0)|\le C_\varphi\lambda^{-2}$. The part over $\lambda\le|p|\le\frac12$ is at most $C_\varphi\lambda\int_\lambda^\infty p^{-4}dp\le C_\varphi\lambda^{-2}$, and the part over $|p|\ge\frac12$ is at most $16\int|w|d\sigma\le C_\varphi\lambda^2$.

(b) Only the even part of $H$ matters, so let $H$ be even. For $\operatorname{Re}s>-1$, by Fubini,
$$\int_{C_\theta}H(u)\,T_sw(u)\,du=\int_{S^2}w(x)\,|P_\theta x|^s\,A_s[H](\beta_x)\,d\sigma(x),\qquad A_s[H](\beta)=\int_0^{2\pi}H(\alpha)\,|\cos(\alpha-\beta)|^s\,d\alpha .\tag{5.2}$$
Here $\alpha$ is the angular coordinate on $C_\theta$, $P_\theta$ is the orthogonal projection onto $\theta^\perp$, and $\beta_x$ is the angular coordinate of $P_\theta x/|P_\theta x|$; indeed $\langle x,u\rangle=\langle P_\theta x,u\rangle=|P_\theta x|\cos(\alpha-\beta_x)$ for $u\in C_\theta$. If $x$ is in the support of $w$, then $d(x,\pm\theta)\ge r-A\lambda\ge\frac34r$, so $|P_\theta x|=\sin d(x,\theta)\ge\sin(\frac34r)\ge\frac r3$
(note $r\le\frac\pi2$). Hence $|P_\theta x|^s$ is an entire function of $s$, bounded for $x$ in the support of $w$, locally uniformly in $s$. Substituting $\alpha=\beta+\frac\pi2+t$ and using that $H$ is even,
$A_s[H](\beta)=2\int_{-\pi/2}^{\pi/2}|t|^s\big(\frac{\sin t}t\big)^sH(\beta+\frac\pi2+t)\,dt$; as in (5.1) this extends meromorphically to $\operatorname{Re}s>-5$ with poles at most at $-1,-3$, and $|A_{-4}[H](\beta)|\le C\|H\|_{C^4(C_\theta)}$. By Lemma 5.1 the left side of (5.2) also extends, and both sides are regular at $s=-4$. By uniqueness of analytic continuation
$$\int_{C_\theta}H(u)b(u)\,du=c_0\int_{S^2}w(x)\,|P_\theta x|^{-4}A_{-4}[H](\beta_x)\,d\sigma(x),\tag{5.3}$$
which is at most $C\,\|w\|_{L^1}(r/3)^{-4}\|H\|_{C^4}\le C_\varphi\lambda^2r^{-4}\|H\|_{C^4}$.

(c) Let $D_j=\{\theta:\min d(\theta,\pm x_0)\le2^j\cdot4A\lambda\}$, $j\ge0$. On $D_0$ use (a), on $D_{j+1}\setminus D_j$ use (b), and Lemma 3.1(b). The integral is at most
$$C_\varphi\lambda^{-2}\int_{D_0}\mathsf N[H]d\sigma+C_\varphi\sum_{j\ge0}\lambda^2(2^j\lambda)^{-4}\int_{D_{j+1}}\mathsf N[H]d\sigma ,$$
where the sum is over those $j$ with $2^j4A\lambda\le\frac\pi2$. As $\sigma(D_{j})\le C_\varphi(2^j\lambda)^2$, the terms are at most $C_\varphi2^{-2j}$ times the supremum in (c). ∎

[numerical] `code_A/checks.py`: $\mu_k(1)\mu_k(-4)=-8\pi^2/3$ for $k\le20$; Lemma 4.1 for a random even $b$ of degree $\le8$, error $10^{-14}$; for a Gaussian of width $\lambda$, $\lambda^2\max|b|\approx0.64$, and $\lambda^{-2}\sin^4r\int_{C_\theta}Hb$ is constant in $r$ for $r\ge4\lambda$, as (5.3) predicts.

## 6. A Liouville lemma

**Lemma 6.1.** Let $\psi:\mathbb R^2\to\mathbb R$ be convex and $g(z)=\frac12|z|^2-\psi(z)$. Assume
(i) $\displaystyle-\frac12\int_{\mathbb R^2}D^2\varphi(J\nabla\psi,J\nabla\psi)\,dz=\int_{\mathbb R^2}\varphi\,dz$ for all $\varphi\in C_c^\infty(\mathbb R^2)$ (that is, $\det D^2\psi=1$ in the weak sense), and
(ii) $\displaystyle\sup_{R\ge1}\fint_{B(0,R)}|g|\,dz<\infty$.
Then $g$ is constant.

*Proof.* *A formula.* For $h\in C^\infty$,
$$-\tfrac12\int D^2\varphi(J\nabla h,J\nabla h)\,dz=\int\varphi\det D^2h\,dz.\tag{6.1}$$
Indeed $X=J\nabla h$ is divergence free, so $\sum\partial_i\partial_j(X_iX_j)=\sum\partial_iX_j\,\partial_jX_i=\operatorname{tr}((JD^2h)^2)=-2\det D^2h$.

*Step 1: $\Delta\psi\ge2$ in the sense of distributions.* By Alexandrov's theorem, $D^2\psi$ is a matrix-valued Radon measure with values in the nonnegative symmetric matrices, and at almost every $z_0$ there is an expansion $\psi(z_0+z)=\psi(z_0)+\langle p,z\rangle+\frac12\langle\mathsf Az,z\rangle+o(|z|^2)$, where $\mathsf A=\mathsf A(z_0)\ge0$ is the density of the absolutely continuous part of $D^2\psi$. Fix such a $z_0$.
The convex functions $\psi_r(z)=r^{-2}(\psi(z_0+rz)-\psi(z_0)-r\langle p,z\rangle)$ converge to $\frac12\langle\mathsf Az,z\rangle$ locally uniformly as $r\to0$, and by 1.6(iii) their gradients converge in $L^2_{\rm loc}$. For $\varphi\in C_c^\infty$ let $\varphi_r(z)=\varphi((z-z_0)/r)$. Since $\nabla\psi_r(z)=r^{-1}(\nabla\psi(z_0+rz)-p)$, a change of variables gives
$$-\tfrac12\int D^2\varphi(J\nabla\psi_r,J\nabla\psi_r)dz=-\tfrac12r^{-2}\int D^2\varphi_r\big(J(\nabla\psi-p),J(\nabla\psi-p)\big)dz=-\tfrac12r^{-2}\int D^2\varphi_r(J\nabla\psi,J\nabla\psi)dz=r^{-2}\int\varphi_r\,dz=\int\varphi\,dz .$$
The terms with $p$ vanish: $\int D^2\varphi_r(Jp,J\nabla\psi)=0$ because $J\nabla\psi$ is divergence free in the sense of distributions, and $\int D^2\varphi_r(Jp,Jp)=0$. Let $r\to0$ and use (6.1) for $h=\frac12\langle\mathsf Az,z\rangle$: $\det\mathsf A\int\varphi=\int\varphi$. So $\det\mathsf A(z_0)=1$ and $\operatorname{tr}\mathsf A(z_0)\ge2$ for almost every $z_0$.
The singular part of $\Delta\psi=\operatorname{tr}D^2\psi$ is nonnegative, so $\Delta\psi\ge\operatorname{tr}\mathsf A\,dz\ge2\,dz$.

*Step 2.* So $\nu:=-\Delta g=\Delta\psi-2\ge0$ is a Radon measure. Let $m(r)$ be the mean of $g$ over the circle $|z|=r$. Then $m(r_2)-m(r_1)=-\int_{r_1}^{r_2}\frac{\nu(B(0,r))}{2\pi r}dr$ (for smooth $g$ this is the divergence theorem; in general mollify $g$ and pass to the limit). If $\nu(B(0,r_0))>0$ for some $r_0$, then $m(r)\le m(r_0)-c\log(r/r_0)$ for $r\ge r_0$ with $c>0$, and
$\fint_{B(0,R)}g=\frac2{R^2}\int_0^Rm(r)r\,dr\to-\infty$ as $R\to\infty$, which contradicts (ii). So $\nu=0$, $g$ is harmonic, and for $R\ge|z|+1$ we have $|g(z)|\le\fint_{B(z,R)}|g|\le4\fint_{B(0,2R)}|g|\le C$. By Liouville's theorem $g$ is constant. ∎

(Without (ii), $\psi$ is still a quadratic polynomial, by the theorem of Jörgens; we do not need it.)

## 7. The gradient bound with a small constant

**Proposition 7.1.** For every $\eta\in(0,1)$ there is $\varepsilon(\eta)>0$ with the following property. Let $K$ be an origin-symmetric convex body with $\mathrm{per}_K\equiv2\pi$ and $\|f\|_\infty\le\varepsilon(\eta)$, $f=\rho_K-1$. Then at every point $x$ at which $f$ is differentiable
$$|\nabla f(x)|^2\le\eta\,\mathcal M_*f(x).$$

*Proof.* Assume that this is false for some $\eta$. Then there are bodies $K_n$ with $\mathrm{per}_{K_n}\equiv2\pi$, $f_n=\rho_{K_n}-1$, $\varepsilon_n=\|f_n\|_\infty\to0$, and points $x_n$ of differentiability of $f_n$ such that
$$\lambda_n:=|\nabla f_n(x_n)|>0,\qquad\mathcal M_*f_n(x_n)<\eta^{-1}\lambda_n^2.\tag{7.1}$$
By Lemma 2.1, $\lambda_n^2\le C\varepsilon_n\to0$ and $|\nabla f_n|^2\le C\varepsilon_n$ almost everywhere. After rotations $x_n=x_0$ does not depend on $n$; identify $x_0^\perp$ with $\mathbb R^2$ and write $\theta=\theta_{x_0}$.

*(a) Blow-up.* Put
$$g_n(z)=\lambda_n^{-2}f_n(\theta(\lambda_nz)),\qquad\psi_n(z)=\lambda_n^{-2}\big(\|x_0+\lambda_nz\|_{K_n}-1\big),\qquad N_n(z)=\lambda_n^{-2}\big(\sqrt{1+\lambda_n^2|z|^2}-1\big),\qquad z\in\mathbb R^2 .$$
By (1.6), $\psi_n$ is convex and $1+\lambda_n^2\psi_n=(1+\lambda_n^2N_n)/(1+\lambda_n^2g_n)$, so
$$\psi_n=\frac{N_n-g_n}{1+\lambda_n^2g_n},\qquad g_n=\frac{N_n-\psi_n}{1+\lambda_n^2\psi_n},\qquad|\lambda_n^2g_n|\le\varepsilon_n.\tag{7.2}$$
For $R\ge1$ and $\lambda_nR\le1$ the disc $B(0,\lambda_nR)$ corresponds to a cap $B(x_0,\arctan\lambda_nR)$ of comparable measure, so by (7.1)
$$\Big(\fint_{B(0,R)}|g_n|^{3/2}dz\Big)^{2/3}\le C\lambda_n^{-2}\mathcal M_*f_n(x_0)\le C\eta^{-1}.\tag{7.3}$$
Since $0\le N_n\le\frac12|z|^2$, the $\psi_n$ are bounded in $L^1(B(0,R))$ for each $R$. By 1.6, for a subsequence, $\psi_n\to\psi$ locally uniformly, with $\psi$ convex on $\mathbb R^2$, and $\nabla\psi_n\to\nabla\psi$ in $L^2_{\rm loc}$. $N_n\to\frac12|z|^2$ in $C^1_{\rm loc}$. By (7.2),
$g_n\to g:=\frac12|z|^2-\psi$ locally uniformly, and $\nabla g_n\to\nabla g$ in $L^2_{\rm loc}$. By (7.3), $\sup_{R\ge1}\fint_{B(0,R)}|g|\le C\eta^{-1}$.

*(b) The gradient at $0$.* $\nabla g_n(0)=\lambda_n^{-1}\nabla f_n(x_0)$ has length $1$, and by (7.2) $\nabla\psi_n(0)=-\nabla g_n(0)/(1+f_n(x_0))^2$, so $|\nabla\psi_n(0)|\to1$. By 1.6(ii),
$$\text{if }\psi\text{ is differentiable at }0,\text{ then }|\nabla\psi(0)|=1.\tag{7.4}$$

*(c) The equation for $\psi$.* Let $\varphi\in C_c^\infty(\mathbb R^2)$, let $w_n=w_{x_0,\lambda_n}$ be the test function of Section 5, and $b_n=\mathcal C^{-1}w_n$. We divide (4.1), for $K_n$ and $w_n$, by $\lambda_n^2$.

*Left side.* The integrand is even and $w_n$ is supported in the two caps, so the left side is twice the integral over the hemisphere of $x_0$. In the coordinates $y=\lambda_nz$, on the support of $\varphi(z)$: $d\sigma=\lambda_n^2(1+O(\lambda_n^2))dz$; $f_n=\lambda_n^2g_n$; the coordinate vector of $\nabla f_n$ is $\lambda_n(\nabla g_n+O(\lambda_n^2|\nabla g_n|))$; and by 1.4
$$\nabla^2w_n=\lambda_n^{-2}\big(D^2\varphi(z)+O(\lambda_n^2)\big),\qquad\Delta w_n=\lambda_n^{-2}\big(\Delta\varphi(z)+O(\lambda_n^2)\big)$$
(the Christoffel symbols are $O(\lambda_n)$ and the first derivatives of $w_n$ are $O(\lambda_n^{-1})$). On compact sets $g_n$ is bounded and $\nabla g_n$ is bounded in $L^2$. Therefore
$$\lambda_n^{-2}\cdot(\text{left side})\ \to\ 2\int_{\mathbb R^2}\Big[2g\,\Delta\varphi+D^2\varphi(J\nabla g,J\nabla g)\Big]dz .\tag{7.5}$$
Indeed the terms $2f_n\Delta w_n$ and $\nabla^2w_n(J\nabla f_n,J\nabla f_n)$ give the two terms of the limit; $f_n^2\Delta w_n$ is $O(\varepsilon_n)$ times a term of the size of the first one; and $(2f_n+f_n^2)2w_n+w_n|\nabla f_n|^2$ contributes $O(\lambda_n^2)$ after division by $\lambda_n^2$.

*Right side.* By Lemma 5.2(c) and Lemma 3.2 (which applies since $\varepsilon_n\to0$), and because $\bar e_n=|f_n|+|\nabla f_n|^2$ is even,
$$|\text{right side}|\le C_\varphi\sup_{0<r\le\pi}\fint_{B(x_0,r)}\bar e_n^2\,d\sigma\le C_\varphi\|\bar e_n\|_\infty\sup_{0<r\le\pi}\fint_{B(x_0,r)}\bar e_n\,d\sigma .$$
Here $\|\bar e_n\|_\infty\le C\varepsilon_n$, and by Lemma 2.1 and (1.8), $\fint_{B(x_0,r)}\bar e_n\le C\fint_{B(x_0,r)}\mathcal Mf_n\le C\mathcal M_*f_n(x_0)\le C\eta^{-1}\lambda_n^2$ for all $r$ (note that $|f_n|\le\mathcal Mf_n$). So
$$|\text{right side}|\le C_\varphi\,\eta^{-1}\varepsilon_n\,\lambda_n^2=o(\lambda_n^2).\tag{7.6}$$

By (7.5) and (7.6), $\int[2g\Delta\varphi+D^2\varphi(J\nabla g,J\nabla g)]dz=0$ for all $\varphi\in C_c^\infty(\mathbb R^2)$. Insert $g=\frac12|z|^2-\psi$, $\nabla g=z-\nabla\psi$. We have
$\int|z|^2\Delta\varphi=4\int\varphi$; $\int D^2\varphi(Jz,Jz)=-2\int\varphi$ by (6.1); and $\int D^2\varphi(Jz,J\nabla\psi)=-\int\psi\,\Delta\varphi$, because $\sum_{i,j}\partial_i\partial_j\varphi\,(Jz)_i(J\nabla\psi)_j$ integrates to $-\int\sum_{i,j}\partial_i\varphi\,\partial_j(Jz)_i\,(J\nabla\psi)_j=-\int\langle\nabla\varphi,J(J\nabla\psi)\rangle=\int\langle\nabla\varphi,\nabla\psi\rangle=-\int\psi\Delta\varphi$. Hence
$$0=4\int\varphi-2\int\psi\Delta\varphi-2\int\varphi+2\int\psi\Delta\varphi+\int D^2\varphi(J\nabla\psi,J\nabla\psi)=2\int\varphi+\int D^2\varphi(J\nabla\psi,J\nabla\psi),$$
which is hypothesis (i) of Lemma 6.1.

*(d) Contradiction.* By Lemma 6.1, $g$ is constant. So $\psi=\frac12|z|^2+$ const is differentiable at $0$ with $\nabla\psi(0)=0$, contrary to (7.4). ∎

## 8. Proof of Theorem 1 and Corollary 3

Let $C_*$ be the constant of Lemma 3.3 and $C_{**}$ the constant in (1.7). Put $\eta=\frac1{2C_*C_{**}}$ (we may assume $C_*C_{**}\ge1$) and $\varepsilon_0=\frac13\min(\varepsilon(\eta),c_1,c_2,1)$. After the normalization (1.5), Lemma 3.3 and Proposition 7.1 (almost everywhere) give
$$\|f\|_2\le C_*\||\nabla f|^2\|_2\le C_*\eta\|\mathcal M_*f\|_2\le C_*C_{**}\eta\|f\|_2=\tfrac12\|f\|_2 .$$
So $f=0$ almost everywhere, hence everywhere by continuity, and $K$ is a ball. ∎

*Corollary 3.* (a) Balls are a closed set in the Hausdorff metric. If $K$ has equal section perimeters and is close enough to the ball $rB$, then $(1-\varepsilon_0)rB\subset K\subset(1+\varepsilon_0)rB$, and Theorem 1 applies. (b) For every three-dimensional subspace $L$ the body $K\cap L$ satisfies the hypotheses of Theorem 1, so it is a ball in $L$ with centre $0$; its radius is the common perimeter divided by $2\pi$. ∎

## 9. Proof of Theorem 2

Let $f_i=\rho_i-1$, $g=f_2-f_1=\rho_2-\rho_1$ and $\varepsilon=\max(\|f_1\|_{C^2},\|f_2\|_\infty,\|E\|_{C^4})$. $g$ is even and Lipschitz. In this section $g$ has this meaning; $\bar g=|g|+|\nabla g|^2$. We always assume that $\varepsilon$ is smaller than an absolute constant.

**9.1 Gradient bound.** *At every point $x$ of differentiability of $g$: $|\nabla g(x)|^2\le C\mathcal Mg(x)$; in particular $\|\nabla g\|_\infty^2\le C\varepsilon$.*
*Proof.* Let $p_i(y)=\sqrt{1+|y|^2}/\rho_i(\theta_x(y))$, $y\in x^\perp$; $p_2$ is convex by (1.6). Let $\hat g=p_1-p_2=\sqrt{1+|y|^2}\,\big(\frac g{\rho_1\rho_2}\big)(\theta_x(y))$. For $|y|\le1$ we have $\|p_1-\sqrt{1+|y|^2}\|_{C^2}\le C\varepsilon$, so $0\le D^2p_1\le(1+C\varepsilon)\,\mathrm{Id}$. Let $v=-\nabla\hat g(0)\ne0$, $s=\min(|v|,\frac14)$, $e=v/|v|$, and
$$q(z)=s^{-2}\big(p_2(sz)-p_1(0)-s\langle\nabla p_1(0),z\rangle\big)=N(z)+E'(z),\quad N(z)=s^{-2}\big(p_1(sz)-p_1(0)-s\langle\nabla p_1(0),z\rangle\big)\in\big[0,\tfrac{1+C\varepsilon}2|z|^2\big],\quad E'(z)=-s^{-2}\hat g(sz).$$
$q$ is convex and $\nabla q(0)=v/s$. The argument of Lemma 2.1 gives $\fint_{|y|<2s}|\hat g|\ge cs^2$ (with $\frac3{16}-C\varepsilon\ge\frac18$ in place of $\frac3{16}$), hence $s=|v|$ and $|\nabla\hat g(0)|^2\le C\mathcal Mg(x)$. Finally $\nabla\hat g(0)=\frac{\nabla g(x)}{\rho_1\rho_2}+g(x)\nabla\frac1{\rho_1\rho_2}(x)$, where $|\nabla\frac1{\rho_1\rho_2}|\le C\sqrt\varepsilon$
by Lemma 2.1 for $K_2$, and $|g(x)|^2\le2\varepsilon\mathcal Mg(x)$. ∎

**9.2 The difference of the perimeters.** Let $l_i=\langle J\nabla f_i,u\rangle$, $l=\langle J\nabla g,u\rangle=l_2-l_1$, $F_i=\sqrt{\rho_i^2+l_i^2}$, $D=F_2-F_1$, $a=1/F_1$. For a function $H(\theta,u)$ let $XH$ be its derivative in $\theta$ along $C_u$ (in the direction $\tau=u\times\theta$) with $u$ fixed. So $Xg=l$, $Xf_1=l_1$, $Xl_1=\nabla^2f_1(\tau,\tau)$. From $F_2^2-F_1^2=2F_1D+D^2$ and
$F_2^2-F_1^2=2\rho_1g+g^2+2l_1l+l^2$ we get $2D=a\,(2\rho_1g+g^2+2l_1l+l^2-D^2)$. For almost every $u$ we may integrate by parts along the closed curve $C_u$, since $al_1$ is $C^1$ and $g$ is Lipschitz: $I[al_1l]=I[al_1Xg]=-I[g\,X(al_1)]$. As $I[2D]=2E$, we obtain, almost everywhere,
$$I[2g+l^2]=2E+I[Z],\qquad Z=2g(1-a\rho_1)+(1-a)l^2-ag^2+aD^2+2g\,X(al_1).\tag{9.1}$$
*Claim:* with the natural power series in $u$, $\mathsf N[Z]\le C\varepsilon\,\bar g$ almost everywhere.
*Proof.* As in Lemma 3.2, $a=\sum_k\binom{-1/2}k\rho_1^{-1-2k}l_1^{2k}$ gives $\mathsf N[1-a]\le C\varepsilon$, $\mathsf N[1-a\rho_1]\le C\varepsilon$, $\mathsf N[a]\le C$. $\mathsf N[l]\le C|\nabla g|$. $\tau=u\times\theta$ is linear in $u$, so $\nabla^2f_1(\tau,\tau)$ is a quadratic polynomial in $u$ with coefficients $O(\varepsilon)$; and
$X(al_1)=\partial_1\Lambda(f_1,l_1)\,l_1+\partial_2\Lambda(f_1,l_1)\,\nabla^2f_1(\tau,\tau)$ with $\Lambda(s,l)=l((1+s)^2+l^2)^{-1/2}$, whose derivatives are power series in $l$ with coefficients that are smooth in $s$; so $\mathsf N[X(al_1)]\le C\varepsilon$. For $D$ we use
$$D=\sum_{k\ge0}\tbinom{1/2}k\big(\rho_2^{1-2k}l_2^{2k}-\rho_1^{1-2k}l_1^{2k}\big),\quad l_2^{2k}-l_1^{2k}=l\sum_{j=0}^{2k-1}l_2^jl_1^{2k-1-j},\quad|\rho_2^{1-2k}-\rho_1^{1-2k}|\le2k\,2^{2k}|g| .$$
Since $\mathsf N[l_1]\le C\varepsilon$ and $\mathsf N[l_2]\le C(\varepsilon+|\nabla g|)\le C\sqrt\varepsilon$, the series converge and $\mathsf N[D]\le C|g|+C(\varepsilon+|\nabla g|)|\nabla g|$. So $\mathsf N[aD^2]\le C(g^2+\varepsilon^2|\nabla g|^2+|\nabla g|^4)\le C\varepsilon\bar g$, by $\|g\|_\infty\le2\varepsilon$ and 9.1. The other terms of $Z$ are clear. ∎

**9.3 The $L^2$ estimate.** $I[2g]=2Rg$. By (9.1), (1.2) and Lemma 3.1(a), $\|g\|_2\le C\|E\|_{H^{1/2}}+C\||\nabla g|^2\|_2+C\varepsilon\|\bar g\|_2$. For small $\varepsilon$ the terms with $\varepsilon$ are absorbed:
$$\|g\|_2\le C\|E\|_{H^{1/2}}+C\||\nabla g|^2\|_2.\tag{9.2}$$

**9.4 The identity.** Multiply (9.1) by $b=\mathcal C^{-1}w$, $w\in C^\infty_{\rm even}$, and integrate. By (1.1) and Lemma 4.1, and since $\mathcal C$ is symmetric,
$$\int_{S^2}\big[2g(\Delta w+2w)+w|\nabla g|^2+\nabla^2w(J\nabla g,J\nabla g)\big]d\sigma=2\int_{S^2}(\mathcal C^{-1}E)\,w\,d\sigma+\int_{S^2}\int_{C_\theta}Z(\theta,u)\,b(u)\,du\,d\sigma(\theta).\tag{9.3}$$
Here $E$ is even and $\|\mathcal C^{-1}E\|_\infty\le C\|E\|_{H^4}\le C\|E\|_{C^4}$: the multipliers of $\mathcal C^{-1}$ on harmonics of even degree $k$ are $O((1+k)^{5/2})$, and $\|E_k\|_\infty\le C(1+k)^{1/2}\|E_k\|_2$ for the components, so $\|\mathcal C^{-1}E\|_\infty\le C\sum_k(1+k)^3\|E_k\|_2\le C\|E\|_{H^4}$.

**9.5 Small constant.** *For every $\eta\in(0,1)$ there is $\varepsilon(\eta)>0$ such that $\varepsilon\le\varepsilon(\eta)$ implies $|\nabla g(x)|^2\le\eta\mathcal M_*g(x)$ at every point of differentiability of $g$.*
*Proof.* Otherwise there are $K_{1,n},K_{2,n}$ with $\varepsilon_n\to0$ and points $x_n$ with $\lambda_n=|\nabla g_n(x_n)|>0$, $\mathcal M_*g_n(x_n)<\eta^{-1}\lambda_n^2$; $\lambda_n^2\le C\varepsilon_n\to0$ by 9.1. After rotations $x_n=x_0$. With $p_{i,n}$ and $\hat g_n=p_{1,n}-p_{2,n}$ as in 9.1 (at the point $x_0$) let
$$\psi_n(z)=\lambda_n^{-2}\big(p_{2,n}(\lambda_nz)-p_{1,n}(0)-\lambda_n\langle\nabla p_{1,n}(0),z\rangle\big)=\chi_n(z)-\lambda_n^{-2}\hat g_n(\lambda_nz),\qquad\chi_n(z)=\lambda_n^{-2}\big(p_{1,n}(\lambda_nz)-p_{1,n}(0)-\lambda_n\langle\nabla p_{1,n}(0),z\rangle\big).$$
$\psi_n$ is convex and $\chi_n\to\frac12|z|^2$ in $C^2_{\rm loc}$, because $D^2p_{1,n}(y)=\mathrm{Id}+O(\varepsilon_n+|y|)$. Let $\tilde g_n(z)=\lambda_n^{-2}g_n(\theta(\lambda_nz))$. Then $\lambda_n^{-2}\hat g_n(\lambda_nz)=m_n(z)\tilde g_n(z)$ with $m_n=\sqrt{1+\lambda_n^2|z|^2}/(\rho_{1,n}\rho_{2,n})(\theta(\lambda_nz))\to1$ uniformly on compact sets and
$|\nabla m_n|\le C\lambda_n$ there. As in (7.3), $\tilde g_n$ has bounded means of order $\frac32$ over $B(0,R)$, $1\le R\le\lambda_n^{-1}$. So, for a subsequence, $\psi_n\to\psi$ (convex), $\tilde g_n\to\tilde g:=\frac12|z|^2-\psi$ locally uniformly, gradients converge in $L^2_{\rm loc}$, and $\sup_{R\ge1}\fint_{B(0,R)}|\tilde g|<\infty$. At $0$:
$\nabla\psi_n(0)=-\lambda_n^{-1}\nabla\hat g_n(0)$, and $\nabla\hat g_n(0)=(1+O(\varepsilon_n))\nabla g_n(x_0)+O(|g_n(x_0)|)$ with $|g_n(x_0)|\le\mathcal M_*g_n(x_0)\le\eta^{-1}\lambda_n^2$; so $|\nabla\psi_n(0)|\to1$, and (7.4) holds.
Use (9.3) with $w_n=w_{x_0,\lambda_n}$ and divide by $\lambda_n^2$. The left side converges to the right side of (7.5) with $\tilde g$ in place of $g$. On the right side, $|\int(\mathcal C^{-1}E_n)w_n|\le C\|E_n\|_{C^4}\|w_n\|_{L^1}\le C_\varphi\varepsilon_n\lambda_n^2$, and by Lemma 5.2(c), the claim in 9.2, 9.1 and (1.8)
$$\Big|\int\int Z_nb_n\Big|\le C_\varphi\varepsilon_n\sup_{0<r\le\pi}\fint_{B(x_0,r)}\bar g_n\le C_\varphi\varepsilon_n\mathcal M_*g_n(x_0)\le C_\varphi\eta^{-1}\varepsilon_n\lambda_n^2 .$$
So $\int[2\tilde g\Delta\varphi+D^2\varphi(J\nabla\tilde g,J\nabla\tilde g)]=0$ for all $\varphi$, and we get the same contradiction as in Section 7. ∎

**9.6 End of the proof.** By (9.2), 9.5 and (1.7), $\|g\|_2\le C\|E\|_{H^{1/2}}+C\eta\|g\|_2$. Choose $\eta$ so small that $C\eta\le\frac12$, and then $\varepsilon_0\le\varepsilon(\eta)$. ∎

(For $K_1=B$ and $E=0$ this is a second derivation of Theorem 1, with $g=f$.)

## 10. What this says about N114, and what stays open

1. *Local question.* The survey says of its Problems 1–5: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball." For Problem 3 (N114) Theorem 1 gives the answer in a neighbourhood of the ball in the Hausdorff metric, the weakest natural topology: the ball is the only one. For Problem 4 (N115) Theorem 2 gives it if one of the two bodies is $C^2$-close to the ball and
the other one only Hausdorff-close. The case of two bodies that are both only Hausdorff-close stays open.
2. *Role of convexity.* The non-convex Lipschitz bodies of [CSP], Theorem C, satisfy (4.1) as well. Convexity enters in Lemma 2.1, in the compactness of the blow-up sequence, and in Lemma 6.1 (from $\det=1$ to trace $\ge2$ one needs $\mathsf A\ge0$).
3. *The global question is open.* The proof uses that $\rho$ is close to a constant in Lemma 3.3 (inversion of $R$) and in Proposition 7.1 (smallness of $e$). What the same method gives near other bodies, and in higher dimensions, is written in `constructor_A2.md` (separate file, separate checks).

## 11. Literature

*Read or used.* [CSP] = `targets/central-section-perimeters/constructor_A.md` (verified; paper `paper/central-section-perimeters`): the statement of the missing estimate (its Section 6), Theorems A and C. The present proof does not use [CSP] (the half-derivative estimate, there Lemma X, is replaced by the elementary Lemma 3.1). Survey: Alfonseca–Nazarov–Ryabogin–Yaskin 2023. Gardner's update of 14 September 2026: Problem 7.6 open "in all its versions".
*Facts quoted.* Alexandrov's theorem on second derivatives of convex functions: L. C. Evans, R. F. Gariepy, *Measure Theory and Fine Properties of Functions*, Section 6.4, Theorem 1 (first edition), with Section 6.3 (second derivatives as measures). Maximal theorem on spaces of homogeneous type: E. M. Stein, *Harmonic Analysis* (1993), Chapter I, Theorem 1. Rademacher's theorem, Bernstein's inequality, the Funk–Hecke formula and Liouville's theorem are standard.
The theorem of Jörgens (Math. Ann. 127 (1954), 130–134) is mentioned for orientation only.
*Search of 22 December 2026.* arXiv (abstracts: perimeters and central sections; equal perimeters and sections; surface area and central sections; geometric tomography and Monge–Ampère; nonlinear Funk transform; convex bodies, sections, small neighbourhood of the ball): no relevant paper. OpenAlex: works citing Ryabogin–Yaskin 2013 (7, none on this question), full-text searches for "perimeters of their central sections" (only the known papers of Yaskin 2010 and Ryabogin–Yaskin 2013).
*Verdict.* Theorem 1, Theorem 2: NEW AS FAR AS WE CAN TELL (see also the sweeps of December 2026 in `catalog/recheck/sweep2_D.md`, block N114/N115). *Method.* Compactness and blow-up with a Liouville theorem is a standard tool in elliptic regularity theory; the appearance of the determinant as the quadratic part of the perimeter was noted in [CSP], Lemma 1.4. New here: the exact identity (4.1) for non-smooth bodies, and the use of
$|\nabla f|^2\le\eta\mathcal M_*f$ to close the critical $L^2$ estimate.

## 12. Steps to attack

1. Lemma 5.2(b), the decay $\lambda^2r^{-4}$ for a fixed $\theta$ far from $\pm x_0$: analytic continuation of (5.2) to $s=-4$, uniform bound of $A_{-4}[H]$ by $\|H\|_{C^4}$.
2. (7.6): the mean of $\bar e_n^2$ over all caps around $x_0$ is $O(\varepsilon_n\lambda_n^2)$; this uses (7.1) at all radii up to $\pi$ and Lemma 2.1 at almost all points, not only at $x_0$.
3. (7.5): convergence of the quadratic term needs strong $L^2_{\rm loc}$ convergence of $\nabla g_n$, which comes from convexity.
4. Lemma 6.1, Step 1: the weak equation gives $\det\mathsf A=1$ at almost every point.
5. (4.1) and Lemma 4.1: signs and the factor in front of $\det$.
6. Section 9.2: the integration by parts and the bound of $\mathsf N[Z]$.

## 13. Proposed sheet text (LaTeX)

For N114, new item in *Our progress* (and the literature status "STILL OPEN" with "local version answered"):

```latex
\item[(iv)] \emph{The local question for convex bodies.} There is an absolute constant $\varepsilon_0>0$ such that every origin-symmetric convex body
$K\subset\R^3$ with $(1-\varepsilon_0)rB\subset K\subset(1+\varepsilon_0)rB$ for some $r>0$ and constant $\mathrm{per}_K$ is a ball. No smoothness is assumed.
So for Problem~3 of \cite{ANRY23} the answer in a small (Hausdorff) neighbourhood of the ball is that there is no other body; by (iii) this is false without
convexity. More generally, if $\|\rho_1-1\|_{C^2}\le\varepsilon_0$, $\|\rho_2-1\|_\infty\le\varepsilon_0$, $K_2$ is convex and
$E=\mathrm{per}_{K_2}-\mathrm{per}_{K_1}$ satisfies $\|E\|_{C^4}\le\varepsilon_0$, then $\|\rho_1-\rho_2\|_{L^2}\le C\|E\|_{H^{1/2}}$.
\emph{Proof in brief.} Let $\rho=1+f$ and $\mathrm{per}=2\pi$. The Funk transform of $f$ is minus the transform of a term of size $|\nabla f|^2$, and this
gives $\|f\|_2\le C\||\nabla f|^2\|_2$. For every even $w\in C^\infty(S^2)$
\[
\int_{S^2}\bigl[(2f+f^2)(\Delta w+2w)+w|\nabla f|^2+\nabla^2w(J\nabla f,J\nabla f)\bigr]d\sigma
=\int_{S^2}\int_{S^2\cap\theta^\perp}e(\theta,u)^2\,(\mathcal C^{-1}w)(u)\,du\,d\sigma(\theta),
\]
where $\mathcal C$ is the cosine transform, $J$ the rotation by $\pi/2$ and $e=\sqrt{\rho^2+(\partial\rho)^2}-1$. Convexity gives $|\nabla f|^2\le C\mathcal Mf$ with the maximal
function. If $|\nabla f(x)|^2=\lambda^2>\eta\,\mathcal M_*f(x)$ for a fixed $\eta$ while $\|f\|_\infty\to0$, then rescaling by $\lambda$ at $x$ leads to a convex function $\psi$ on the plane
with $\det D^2\psi=1$ and $\frac12|z|^2-\psi$ bounded in mean; this difference is superharmonic, hence constant, which contradicts the normalization of its gradient at $0$.
So $|\nabla f|^2\le\eta\,\mathcal M_*f$ with small $\eta$, and $\|f\|_2\le\frac12\|f\|_2$.
```

*Still open* on the sheet becomes: "the global question (bodies far from the ball)." For N115: "two bodies that are both only Hausdorff-close to the ball" (the global question N115 has a negative answer if the claim of `targets/central-section-perimeters-2` is confirmed).

## Errata after the audit (22 December 2026, 07:14 PT)

Audit: `audit_hostile_A.md`, md5 `543f95c0a554b6d9393b426c4ed73403`, Section 5 (F1–F7). The audited text is everything above this section (md5 `77900d5167c947e8f8303915b5237be0`). No theorem and no step of a proof changes.

- E1 (Section 11, missing credit). Convexity together with the maximal function was used before near the ball: M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball*, Adv. Math. 390 (2021), 107920, arXiv:2101.08384, Section 6 (Corollary 1, Lemma 2). The core of Lemma 2.1 is of the same kind.
  There the equation gains smoothness on high frequencies; here it does not, and the small constant $\eta$ of Proposition 7.1 takes the place of this gain. New here: the identity (4.1) for arbitrary convex bodies, the reduction to $\det D^2\psi=1$, the small constant.
- E2 (Section 9.2). The bound $|\rho_2^{1-2k}-\rho_1^{1-2k}|\le2k\,2^{2k}|g|$ is for $k\ge1$; the term $k=0$ is $g$. The estimate of $\mathsf N[D]$ already contains $C|g|$.
- E3 (Lemma 5.2(b)). The function $(\frac{\sin t}t)^sH(\beta+\frac\pi2+t)$ is in general not even in $t$; its odd Taylor terms have integral $0$ over $[-\frac\pi2,\frac\pi2]$. So four derivatives suffice, and the only poles are $-1$ and $-3$.
- E4 (Corollary 3(a)). Read: "in the set of all origin-symmetric convex bodies $K\subset\mathbb R^3$ for which $\mathrm{per}_K$ is constant".
- E5 (Section 7(c)). In the coordinates $z$ the rotation of $\theta^\perp$ is $J+O(\lambda_n^2)$ on compact sets. $J$ occurs twice, so its orientation at $-x_0$ does not matter.
- E6 (Section 13). The proposed text for the sheet is replaced; see the sheet N114.
- E7 (Section 10, item 3). `constructor_A2.md` did not exist at the time of the audit and is not part of this record.
- *Stronger form of Theorem 2.* The hypothesis $\|E\|_{C^4}\le\varepsilon_0$ is not needed, and the estimate is two-sided: `blind_reconstruction_A.md`, Theorem 2′ (another proof; read line by line by a second reader, see `AUDIT.md`).

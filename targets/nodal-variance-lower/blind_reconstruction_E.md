Curated by Paata Ivanisvili

# Blind reconstruction E (level 1): a linear lower bound for the variance of the number of nodal components

Work started 22 December 2026, 01:51 PT. From this repository only `blind_statements_E.md` was read. Sections 1-7 (all proofs) were on file at 03:19 PT, before any literature was opened; the literature search (Section 10) began at 03:23 PT. Later changes in Sections 1-7: the list of imported facts in 2.6, and small clarifications. No search result came from a copy of this repository. A status listing shown to me at the start of the session contained names of some other files of this folder (names only); I opened none of them.

## 1. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem G: $\operatorname{Var}N(f_n)\ge cn$, also for the number of nodal domains | **VALID** | complete proof, Sections 2-7 |
| Theorem G′: $\operatorname{Var}N(R;F)\ge cR$ | **VALID** | same proof, one additional boundary term of order $R^{3/2}$ |

*Idea.* $\operatorname{Var}N\ge(\mathbb E NT)^2/\mathbb E T^2$ for every $T$ with $\mathbb ET=0$. We take $T=\int_\Omega\theta(A(x))dx$, where $A(x)$ is a finite jet of $f$ at $x$ and $\theta(A(x))$ is the Gaussian divergence of $v(A(x))K(x,\cdot)$; here $v$ is a smooth function that is nonzero only if there is a saddle point with $|f|\lesssim\varepsilon$ very close to $x$ to which a small loop of the nodal set is attached. Integration by parts gives a Kac-Rice formula for $\mathbb E NT$: a sum over saddle points $p$ at level $0$ of (jump of $N$ at $p$)$\,\times V(p)$, $V(p)=\int_\Omega v(A(x))K(x,p)dx$. The part of $V(p)$ from $x$ near $p$ has the sign of the jump. The rest of $V(p)$ has variance $O(\varepsilon n)$ - this is the decisive cancellation - so it is negligible for $\varepsilon=\delta/n$, $\delta$ small. Finally $\mathbb ENT\ge cn^2$ and $\mathbb ET^2\le Cn^2/\varepsilon=Cn^3/\delta$.

## 2. Setting

**2.1 The two models.** They are treated together.
- **(P)** $X=\mathbb R^2$, $f=F$, $K(x,y)=J_0(|x-y|)$, $\ell=R$, $N=N(R;F)$, $X_\ell=B_R=\{|x|<R\}$, $\Omega=\{|x|<R/2\}$.
- **(S)** $\nu=\sqrt{n(n+1)}$, $X=\nu S^2$ (the sphere of radius $\nu$ with its Riemannian distance $d$ and area $dx$), $f(x)=f_n(x/\nu)$, $K(x,y)=P_n(\cos(d(x,y)/\nu))$, $\ell=n$, $N=N(f_n)$. Fix $o\in X$; $X_\ell$ is the open half sphere with centre $o$, $\Omega=\{d(x,o)<\nu/4\}$. $\mathcal H$ is the space of (rescaled) spherical harmonics of degree $n$; $h(-x)=(-1)^nh(x)$ for $h\in\mathcal H$.

In both cases $f$ is a smooth centred Gaussian field with covariance $K$, invariant in law under the isometries of $X$, $\Delta f+f=0$, $\mathbb Ef(x)^2=1$, $\mathbb E|\nabla f(x)|^2=1$. We put $Y_x=(f(x),\nabla f(x))$; its covariance is $\operatorname{diag}(1,\frac12,\frac12)$. For fixed $\ell$ the number $N$ is bounded, for $f$ and for all solutions $g$ of $\Delta g+g=0$ that have $0$ as a regular value: in (S) by Courant's theorem, in (P) by the Faber-Krahn inequality (every component of $\{g=0\}$ in $B_R$ is the outer boundary of a nodal domain in $B_R$, whose area is bounded below).

Derivatives at a point are taken in normal coordinates. The curvature of $X$ in (S) is $\nu^{-2}$, so all local constants are uniform in $n$. $c,C>0$ denote constants that depend only on the objects $M,\chi,\chi_1,\Psi,C_1$ fixed in Sections 3 and 4, *not* on $\ell,\delta$ and not on points. Throughout
$$\varepsilon=\delta/\ell,\qquad0<\delta\le1,$$
and $o(1)$ means: tends to $0$ as $\ell\to\infty$ for fixed $\delta$, uniformly in all points involved.

**2.2 The kernel.** We use the following facts.
- (K1) For all multiindices $\alpha,\beta$: $|\partial_x^\alpha\partial_y^\beta K(x,y)|\le C_{\alpha\beta}(1+d(x,y))^{-1/2}$, in (P) for all $x,y$, in (S) if $d(x,y)\le\frac34\pi\nu$. *Proof.* For $\alpha=\beta=0$ this is the standard bound of $J_0$ and Bernstein's inequality $(\sin\vartheta)^{1/2}|P_n(\cos\vartheta)|\le(2/\pi n)^{1/2}$ (in (S) even for $d(x,y)\le\frac56\pi\nu$). $K$ solves $\Delta u+u=0$ in each variable, so interior elliptic estimates in unit discs, first in $y$, then in $x$, give the general case.
- (K2) Let $k_n(r)=P_n(\cos(r/\nu))$. Then $|k_n^{(j)}(r)-J_0^{(j)}(r)|\le C(1+r^2)/n^2$ for $0\le r\le\nu$, $j=0,1,2$. *Proof.* $k_n''+\nu^{-1}\cot(r/\nu)k_n'+k_n=0$, so $w=k_n-J_0$ satisfies $w''+w'/r+w=g$, $g=(\frac1r-\frac1\nu\cot\frac r\nu)k_n'$, $|g|\le Cr/\nu^2$, because $|k_n'|\le1$. With $e=(w^2+w'^2)^{1/2}$ we have $ee'=w'(g-w'/r)\le e|g|$, $e(0)=0$, so $e(r)\le Cr^2/\nu^2$; then the equation bounds $w''$ (note $|w'|/r\le Cr/\nu^2$).
- (K3) In normal coordinates $K\to J_0(|y-y'|)$ in (S) as $n\to\infty$ with all derivatives, uniformly on compact sets (by (K1), (K2)).

**2.3 Expansion at a point.** Let $x\in X$, and let $(r,\vartheta)$ be polar coordinates around $x$ (this needs the choice of a unit tangent vector at $x$). By Graf's formula for $J_0$ and the addition theorem for $P_n$,
$$f(r,\vartheta)=\sum_{m}a_m(x)\,\mathcal J_m(r)\,e^{im\vartheta},\qquad a_{-m}=\overline{a_m},\tag{2.1}$$
where in (P) $m\in\mathbb Z$, $\mathcal J_m=J_{|m|}$, and in (S) $|m|\le n$, $\mathcal J_m(r)=\big(\frac{(n-|m|)!}{(n+|m|)!}\big)^{1/2}|P_n^{|m|}(\cos\frac r\nu)|$ for small $r$, continued analytically. The coefficients $a_0(x)\in\mathbb R$, $a_m(x)\in\mathbb C$ ($m\ge1$) are independent standard Gaussian variables ($\mathbb E|a_m|^2=1$, $\mathbb Ea_m^2=0$ for $m\ge1$). In (S) $\mathcal J_m\to J_{|m|}$ for fixed $m$, with all derivatives, uniformly on compact sets. We have $\mathcal J_0(r)=K(x,\cdot)$, and $\mathcal J_m(r)=\gamma_mr^m(1+O(r^2))$ with $\gamma_m\to1/(2^mm!)$. Comparing Taylor coefficients,
$$a_m(x)=c_m\,\big((\partial_1-i\partial_2)^mf\big)(x),\quad c_0=c_1=1,\ c_m\to1 ,\tag{2.2}$$
because $(\partial_1-i\partial_2)^m$ applied to a homogeneous polynomial of degree $m$ picks out the component $(y_1+iy_2)^m$, and in the Taylor polynomial of degree $m$ of (2.1) this component comes only from the term with index $m$. In particular $f(x)=a_0(x)$, $|\nabla f(x)|=|a_1(x)|$, and
$$\operatorname{Hess}f(x)=-\tfrac{a_0}2I+\tfrac{1+o(1)}2\begin{pmatrix}\operatorname{Re}a_2&-\operatorname{Im}a_2\\-\operatorname{Im}a_2&-\operatorname{Re}a_2\end{pmatrix}.\tag{2.3}$$
So at a point with $f(x)=0$: $|\det\operatorname{Hess}f(x)|=\frac{1+o(1)}4|a_2(x)|^2$. (In (P) the terms $o(1)$ are $0$.)

Another choice of the tangent vector multiplies $a_m(x)$ by $e^{im\alpha}$. Fix $M\ge3$ and let
$$A(x)=(a_0(x),a_1(x),\dots,a_M(x))\in\mathbb R\times\mathbb C^M=\mathbb R^{2M+1}.$$
$A(x)$ is a standard Gaussian vector; its density is denoted by $\gamma$. By (2.2) and (K1), $|\operatorname{Cov}(A(x),A(y))|\le C(1+d(x,y))^{-1/2}$, in (S) for $d(x,y)\le\frac34\pi\nu$. For $h_x:=K(x,\cdot)$ we have $a_0(x;h_x)=1$ and $a_m(x;h_x)=0$ for $m\ge1$. Moreover
$$f=f(x)h_x+f^\perp,\qquad f^\perp=\sum_{m\ne0}a_m(x)\mathcal J_me^{im\vartheta}\ \text{independent of}\ f(x).\tag{2.4}$$

**2.4 Nondegeneracy.** *Lemma 2.1. (a) If $y\ne x$, and in (S) also $y\ne-x$, $n\ge3$, then $(Y_x,Y_y)$ is a nondegenerate Gaussian vector. (b) There are $c,K_0>0$ such that the smallest eigenvalue of $\operatorname{Cov}(Y_x,Y_y)$ is at least $c\min(1,d(x,y))^{K_0}$ in (P) for all $x\neq y$. In (S) the same holds for $(\log n)^{-1}\le d(x,y)\le(\log n)^{K_0+1}$ and large $n$.*

*Proof.* (a), (P). Let $\omega=y-x$. A linear relation means $p(\kappa)+q(\kappa)e^{i\langle\omega,\kappa\rangle}=0$ for $|\kappa|=1$, with $p,q$ affine functions of $\kappa$. Put $\kappa=(\cos z,\sin z)$; both sides are entire functions of $z$. Let $\omega=|\omega|(\cos z_0,\sin z_0)$ and $z=z_0+\frac\pi2+i\tau$, $\tau\to+\infty$. Then $i\langle\omega,\kappa\rangle=|\omega|\sinh\tau$, $|p|\le Ce^\tau$, and $|q|\ge ce^{-\tau}$ for large $\tau$ unless $q=0$ identically. This is impossible, so $q=0$, and then $p=0$.

(a), (S). Identify $x,y$ with unit vectors. For $\zeta\in\mathbb C^3$ with $\zeta\cdot\zeta=0$ the function $(\zeta\cdot u)^n$ is a spherical harmonic of degree $n$. So a linear relation gives $(\zeta\cdot x)^{n-1}l_1(\zeta)+(\zeta\cdot y)^{n-1}l_2(\zeta)=0$ on the conic $\zeta\cdot\zeta=0$, with $l_1(\zeta)=(\alpha x+n\beta)\cdot\zeta$, $l_2(\zeta)=(\alpha'y+n\beta')\cdot\zeta$, $\beta\perp x$, $\beta'\perp y$. A linear form that is not $0$ has exactly two zeros on the conic, with multiplicity. $\zeta\cdot x$ has two different zeros there, and $\zeta\cdot y\ne0$ at these points (otherwise $\zeta$ would be a multiple of the real vector $x\times y\ne0$, which is not isotropic). So $l_2$ vanishes to order $\ge n-1$ at two points. As $2(n-1)>2$, $l_2=0$, so $\alpha'=0,\beta'=0$; then also $l_1=0$.

(b) In (P) $\det\operatorname{Cov}(Y_x,Y_y)=D(|x-y|)$, where $D$ is a real analytic function on $\mathbb R$ (in the frame given by the line $xy$ the entries are $J_0,J_0',J_0'',J_0'/r$), $D>0$ on $(0,\infty)$ by (a), and $D(r)\to\frac1{16}$ as $r\to\infty$. So $D(r)\ge c\min(1,r)^{K_0}$ for some $K_0$. The eigenvalues are bounded above, so the smallest one is $\ge cD$. In (S) the entries differ from those in (P) by $O((1+r^2)/n^2)$ by (K2), which is much smaller than $(\log n)^{-K_0}$ in the given range. $\square$

**2.5 Conditioning and tails.** $\mathbb P_p,\mathbb E_p$ denote the law of $f$ conditioned on $Y_p=0$, i.e. on $f(p)=0$, $\nabla f(p)=0$. It is again a *centred* Gaussian field; under it $a_0(p)=a_1(p)=0$ and $a_m(p)$, $m\ge2$, are independent standard Gaussian variables as before. For vectors $U,W$ of linear functionals of $f$
$$\operatorname{Cov}_p(U,W)=\operatorname{Cov}(U,W)-\operatorname{Cov}(U,Y_p)\operatorname{Cov}(Y_p)^{-1}\operatorname{Cov}(Y_p,W).\tag{2.5}$$
In (S) $\mathbb P_{-p}=\mathbb P_p$. The density of $Y_p$ at $0$ is $c_*=2(2\pi)^{-3/2}$ for all $p$.

*Lemma 2.2. For $k\in\mathbb N$ there are $c,C$ with $\mathbb P(\|f\|_{C^k(B(x,1))}>u)\le Ce^{-cu^2}$ and $\mathbb P_p(\|f\|_{C^k(B(x,1))}>u)\le Ce^{-cu^2}$ for all $x,p\in X$, $u>0$.* *Proof.* By elliptic estimates the norm is at most $C\|f\|_{L^2(B(x,2))}$. By Jensen's inequality $\mathbb E\exp(c\int_{B(x,2)}f^2)\le\sup_y\mathbb E\exp(c'f(y)^2)<\infty$ for small $c$, and the variances under $\mathbb P_p$ are not larger. $\square$

**2.6 Imported facts.**
- *Kac-Rice formula with weights.* Let $\mathcal T\subset\mathbb R^d$ be open, let $Z:\mathcal T\to\mathbb R^d$ be a Gaussian field with $C^1$ paths such that $Z(t)$ is nondegenerate for every $t$, let $Z'$ be a field with $C^1$ paths that is jointly Gaussian with $Z$, and $g\ge0$ bounded and continuous. Then for Borel sets $B\subset\mathcal T$
$$\mathbb E\sum_{t\in B,\,Z(t)=0}g(t,Z')=\int_B\mathbb E\big[|\det DZ(t)|\,g(t,Z')\,\big|\,Z(t)=0\big]\,p_{Z(t)}(0)\,dt,$$
and both sides are finite for compact $B$. The formula is local, so it holds on $d$-dimensional manifolds. (J.-M. Azaïs, M. Wschebor, *Level sets and extrema of random processes and fields*, Theorem 6.4, quoted from memory; I compared it with the statement in D. Armentano, J.-M. Azaïs, J. R. León, *On a general Kac-Rice formula for the measure of a level set*, arXiv:2304.07424, Theorems 2.2 and 6.1.)
- *Bulinskaya's lemma.* If $Z:\mathcal T\to\mathbb R^d$ has $C^1$ paths and the density of $Z(t)$ is bounded near $0$, locally uniformly in $t$, then almost surely $\det DZ(t)\ne0$ for all $t$ with $Z(t)=0$ (the same paper, Proposition 2.2). If $Z$ has values in $\mathbb R^{d'}$ with $d'>d$, then under the same hypotheses almost surely $Z$ has no zeros: cover a compact set by $Ch^{-d}$ cubes of side $h$; if $\|Z\|_{C^1}\le A$, a zero in a cube implies $|Z|\le CAh$ at its centre, and $h^{-d}(Ah)^{d'}\to0$.
- *Bernstein's inequality* $(\sin\vartheta)^{1/2}|P_n(\cos\vartheta)|\le(2/\pi n)^{1/2}$, $0\le\vartheta\le\pi$ (Szegő, *Orthogonal polynomials*, Theorem 7.3.3, quoted from memory; confirmed numerically for $n<60$ and $n=100,200,500$); the addition theorems for $J_0$ and $P_n$; interior elliptic estimates for $\Delta u+u=0$ in unit discs. Courant's theorem and the Faber-Krahn inequality are used only to see that $N$ is bounded for fixed $\ell$.

## 3. Jumps of $N$ and special saddle points

**3.1 Jumps.** Let $g$ be a smooth function on $X$, in (S) $g\in\mathcal H$, in (P) $\Delta g+g=0$. In (P) $N(g)$ is the number of components of $\{g=0\}$ that are contained in $B_R$, and $\partial_\tau$ is the derivative along $\partial B_R$ with respect to arc length. We call $g$ *regular* if $\nabla g\ne0$ on $\{g=0\}$ in (S), and in (P) if $\nabla g\ne0$ on $\{g=0\}\cap\overline{B_R}$ and $\partial_\tau g\ne0$ on $\{g=0\}\cap\partial B_R$. $N$ is constant along continuous (in $C^1$) paths of regular functions. We say that $g$ is *critical at $p$* if
- (S): $\{g=0,\nabla g=0\}=\{p,-p\}$ and $\det\operatorname{Hess}g(p)\ne0$;
- (P), $p\in B_R$: $p$ is the only point of $\overline{B_R}$ with $g=0,\nabla g=0$, $\det\operatorname{Hess}g(p)\ne0$, and $\partial_\tau g\ne0$ on $\{g=0\}\cap\partial B_R$;
- (P), $p\in\partial B_R$: $p$ is the only point of $\partial B_R$ with $g=0$, $\partial_\tau g=0$, $\partial_\tau^2g(p)\ne0$, and $\nabla g\ne0$ on $\{g=0\}\cap\overline{B_R}$.

At a critical point $p$ that is not on $\partial B_R$, $\operatorname{tr}\operatorname{Hess}g(p)=-g(p)=0$, so $p$ is a nondegenerate saddle.

*Lemma 3.1. Let $g$ be critical at $p$, let $b$ be a function of the same class (in (S) $b\in\mathcal H$, in (P) $\Delta b+b=0$; for instance $b=K(x,\cdot)$) and $b(p)\ne0$. For all small $\tau>0$ the functions $g\pm\tau b$ are regular, and $N(g+\tau b)$ depends only on $g$ and on the sign of $b(p)$. For $b(p)>0$ put $\sigma(g,p)=\lim_{\tau\downarrow0}[N(g+\tau b)-N(g-\tau b)]$ in (P), and one half of this limit in (S). Then $|\sigma(g,p)|\le1$. Moreover $\sigma(-g,p)=-\sigma(g,p)$, and $\sigma(g,-p)=(-1)^n\sigma(g,p)$ in (S).*

*Proof.* Let $b_0(p),b_1(p)$ have the same sign, $b_\lambda=(1-\lambda)b_0+\lambda b_1$. Away from $p$ (and $-p$) $|g|+|\nabla g|$, and on $\partial B_R$ $|g|+|\partial_\tau g|$, are bounded below. Near $p$ the function $g+\tau b_\lambda$ (or its restriction to $\partial B_R$ if $p\in\partial B_R$) has exactly one critical point, with critical value $\tau b_\lambda(p)+O(\tau^2)\ne0$. So $g+\tau b_\lambda$ is regular for $0<\tau\le\tau_0$, $\lambda\in[0,1]$. This gives the first statement. *Bound for $\sigma$.* Let $U$ be a small disc around the saddle $p$. The set $\{g=0\}$ has four ends $e_1,\dots,e_4$ on $\partial U$. Outside $U$ the sets $\{g\pm\tau b=0\}$ are small deformations of $\{g=0\}$; inside $U$ they consist of two arcs, which join $e_1e_2$ and $e_3e_4$ in one case, $e_2e_3$ and $e_4e_1$ in the other. Outside $U$ the four ends are joined in pairs, or they lead to $\partial B_R$. As the arcs do not cross, $e_1$ is not joined to $e_3$ outside $U$ if $e_2$ is joined to $e_4$; checking the possible cases, the number of closed components through $U$ changes by at most $1$. (Both $e_1e_2,e_3e_4$ joined outside: 2 against 1. Only $e_1e_2$ joined, the others lead to $\partial B_R$: 1 against 0. Only $e_1e_3$ joined, or none: no change.) In (S) this happens at $p$ and at $-p$, so $N$ changes by at most $2$. If $p\in\partial B_R$, then near $p$ the set $\{g=0\}$ is a smooth arc that touches $\partial B_R$; after the perturbation the arc does not meet $\partial B_R$ near $p$ in one case and crosses it twice in the other case. Only the component that contains this arc can gain or lose the property of being contained in $B_R$. The last statements follow from $N(-g)=N(g)$ and from $b(-p)=(-1)^nb(p)$. $\square$

**3.2 Special saddle points.** For $p\in X$ and $M\ge3$ let $\varrho_{p}=\sum_{|m|>M}a_m(p)\mathcal J_me^{im\vartheta}$ be the remainder in (2.1).

*Lemma 3.2. There are $M\ge3$, $r_0,\eta,\eta_1>0$ and $b_2,\dots,b_M\in\mathbb C$, $|b_2|>2\eta$, such that for all large $\ell$:*

*(a) If $g$ is critical at $p$ (in (P) with $B(p,r_0)\subset B_R$), if for some $\alpha\in\mathbb R$ $|e^{im\alpha}a_m(p)-b_m|\le\eta$ for $2\le m\le M$, and if $\|\varrho_p\|_{C^2(B(p,r_0))}\le\eta_1$, then $\sigma(g,p)=1$.*

*(b) $\mathbb P_p(\|\varrho_p\|_{C^2(B(p,r_0))}>\eta_1)\le\frac14$, and $\varrho_p$ is independent of $(a_2(p),\dots,a_M(p))$ under $\mathbb P_p$.*

*Proof. Step 1: a function with a loop.* Let $u(y)=2\sin\frac{y_1}{\sqrt2}\sin\frac{y_2}{\sqrt2}$, so $\Delta u+u=0$. The square $S_0=(0,\sqrt2\pi)^2$ is a component of $\{u>0\}$; its corners $0,q_1,q_2,q_3$ are nondegenerate saddles at level $0$, and $\nabla u\ne0$ on the open sides. The functionals $k\mapsto k(0),\partial_1k(0),\partial_2k(0),k(q_1),k(q_2),k(q_3)$ are linearly independent on the span of the plane waves $\cos\langle\kappa,y\rangle,\sin\langle\kappa,y\rangle$, $|\kappa|=1$: a relation would be $p(\kappa)+\sum\beta_je^{i\langle q_j,\kappa\rangle}=0$ on $|\kappa|=1$ with $p$ affine; with $\kappa=(\cos z,\sin z)$, $z=z_0+\frac\pi2+i\tau$, $e=(\cos z_0,\sin z_0)$ we have $|e^{i\langle q,\kappa\rangle}|=e^{\langle q,e\rangle\sinh\tau}$, and choosing $e$ with different positive numbers $\langle q_j,e\rangle$ and $\tau\to\infty$ we get $\beta_j=0$ one after the other, then $p=0$. So there is $k$ in this span with $k(0)=0,\nabla k(0)=0,k(q_j)=1$. Let $g_0=-u+\lambda k$ with small $\lambda>0$. Then $0$ is a nondegenerate saddle of $g_0$ at level $0$, and near $q_j$ the function $g_0$ has a saddle with value $\lambda+O(\lambda^2)>0$. So the component $\mathcal D$ of $\{g_0<0\}$ which contains the centre of $S_0$ is close to $S_0$ and
$$\partial\mathcal D\text{ is a Jordan curve through }0,\quad\nabla g_0\ne0\text{ on }\partial\mathcal D\setminus\{0\},\quad\overline{\mathcal D}\subset B(0,r_0-1),\ r_0:=10.\tag{3.1}$$
By the Morse lemma at $0$ and the implicit function theorem on the rest of $\partial\mathcal D$, (3.1) (with some component $\mathcal D$) remains true for all $C^2$ functions $\tilde g$ on $B(0,r_0)$ with $\tilde g(0)=0$, $\nabla\tilde g(0)=0$ and $\|\tilde g-g_0\|_{C^2(B(0,r_0))}\le4\eta_1$, for some $\eta_1>0$. We have $g_0=\sum_{|m|\ge2}b_mJ_{|m|}e^{im\vartheta}$, convergent in $C^2(B(0,r_0))$, and $b_2\ne0$, because $\operatorname{Hess}g_0(0)\ne0$.

*Step 2: choice of $M$ and $\eta$; proof of (b).* $\varrho_p$ solves $\Delta u+u=0$, so $\|\varrho_p\|_{C^2(B(p,r_0))}\le C\|\varrho_p\|_{L^2(B(p,r_0+1))}$, and since $\sum_m\mathcal J_m(r)^2=K(p,p)=1$,
$$\mathbb E\|\varrho_p\|^2_{L^2(B(p,r_0+1))}=\int_{B(p,r_0+1)}\Big(1-\sum_{|m|\le M}\mathcal J_m(r)^2\Big)dx .$$
For $n\to\infty$ this converges to the same integral with $J_{|m|}$, which tends to $0$ as $M\to\infty$. So for a suitable $M\ge3$ and all large $\ell$ the bound in (b) holds, and also $\|\sum_{|m|>M}b_mJ_{|m|}e^{im\vartheta}\|_{C^2(B(0,r_0))}\le\eta_1$. The independence is clear from 2.5. Now choose $\eta<|b_2|/2$ so small that $|a_m'-b_m|\le\eta$ ($2\le m\le M$) implies $\|\sum_{2\le|m|\le M}(a'_m\mathcal J_m-b_mJ_{|m|})e^{im\vartheta}\|_{C^2(B(0,r_0))}\le2\eta_1$ for large $\ell$.

*Step 3: proof of (a).* By Step 2, in suitable normal coordinates $g$ is $4\eta_1$-close to $g_0$ on $B(p,r_0)$, so it has (3.1) near $p$ with a component $\mathcal D$ of $\{g<0\}$. Let $U$ be a small disc around $p$ and let $e_1,e_2$ be the ends of $\partial\mathcal D$ on $\partial U$, $e_3,e_4$ the other two ends of $\{g=0\}$; $g<0$ in the sectors $e_1e_2$ and $e_3e_4$. Let $b(p)>0$, $\tau>0$ small. For $g+\tau b$ the critical value is positive, so the arcs of $\{g+\tau b=0\}$ in $U$ cut off the negative sectors: they join $e_1e_2$ and $e_3e_4$. For $g-\tau b$ they join $e_2e_3$ and $e_4e_1$. The arc $\partial\mathcal D\setminus U$ joins $e_1$ and $e_2$. So $\{g+\tau b=0\}$ has the closed component formed by $\partial\mathcal D\setminus U$ and the arc $e_1e_2$ in $U$ (up to small deformations), and all its other components correspond to the components of $\{g-\tau b=0\}$: the arc $e_3e_4$ in $U$ is replaced by the path $e_3\to e_2\to e_1\to e_4$ in $B(p,r_0)$. In (P) $B(p,r_0)\subset B_R$, so the property of being contained in $B_R$ is not affected, and $N(g+\tau b)-N(g-\tau b)=1$. In (S) $\{g\pm\tau b=0\}$ is symmetric with respect to $y\mapsto-y$, so the same happens at $-p$, and $N(g+\tau b)-N(g-\tau b)=2$. In both cases $\sigma(g,p)=1$. $\square$

*Remark 3.3.* The hypotheses in (a) cannot hold for $g$ and for $-g$ at the same time (with possibly different $\alpha$), since otherwise $1=\sigma(-g,p)=-\sigma(g,p)=-1$. The conditions on $a_2,\dots,a_M$ alone exclude each other as well: they are conditions on finitely many coefficients, and by 4.2, Step 1, functions $g$ that are critical at $p$, with given $a_2,\dots,a_M$ up to arbitrarily small changes and with $\|\varrho_p\|_{C^2(B(p,r_0))}\le\eta_1$, exist.

## 4. The test variable $T$ and a formula for $\mathbb E[NT]$

**4.1 Definitions.** Fix $M,r_0,\eta,\eta_1,b_m$ as in Lemma 3.2 and let $\kappa_1=|b_2|/2$. Let $B\ge0$, $B\not\equiv0$, be a smooth function on $\mathbb C^{M-1}$ with support in $\{|a_m-b_m|<\eta,\ 2\le m\le M\}$, and
$$\Psi_+(a_2,\dots,a_M)=\int_0^{2\pi}B(e^{2i\alpha}a_2,\dots,e^{iM\alpha}a_M)\,d\alpha,\qquad\Psi(a)=\Psi_+(a)-\Psi_+(-a).$$
By Remark 3.3 $\Psi_+(a)$ and $\Psi_+(-a)$ are not both positive, so $|\Psi(a)|=\Psi_+(a)+\Psi_+(-a)$. On $\{\Psi\ne0\}$ we have $|a_2|\ge\kappa_1$. By Lemma 3.2 and Lemma 3.1: *if $f$ is critical at $p$ (in (P): $B(p,r_0)\subset B_R$), $\Psi(a_2(p),\dots,a_M(p))\ne0$ and $\|\varrho_p\|_{C^2(B(p,r_0))}\le\eta_1$, then $\sigma(f,p)=\operatorname{sgn}\Psi(a_2(p),\dots,a_M(p))$.*

Let $\chi\in C_c^\infty(\mathbb R)$ be even, $0\le\chi\le1$, $\chi=1$ on $[-\frac2{\kappa_1},\frac2{\kappa_1}]$; let $\chi_1\in C^\infty([0,\infty))$, $0\le\chi_1\le1$, $\chi_1=1$ near $0$, $\chi_1=0$ on $[1,\infty)$. For $a=(a_0,\dots,a_M)\in\mathbb R\times\mathbb C^M$ put
$$v(a)=\varepsilon^{-1}\chi(a_0/\varepsilon)\,\chi_1(|a_1|^2/\varepsilon)\,\Psi(a_2,\dots,a_M),\qquad\theta(a)=a_0v(a)-\partial_{a_0}v(a).$$
Properties:
- (4.1) $v(-a)=-v(a)$; $v$ is even in $a_0$; $v(a_0,e^{i\alpha}a_1,\dots,e^{iM\alpha}a_M)=v(a)$. Hence $\int v(a)\,a\,\gamma(a)da=0$ (for the coordinate $a_0$ by evenness, for $a_m$, $m\ge1$, because the integral $I_m$ satisfies $I_m=e^{im\alpha}I_m$ for all $\alpha$).
- (4.2) $|v|\le C\varepsilon^{-1}$, $\int|v|da\le C\varepsilon$; $|\theta|\le C\varepsilon^{-2}$, $\int|\theta|da\le C$; $\theta(-a)=\theta(a)$, $\int\theta\gamma\,da=0$, because $\theta\gamma=-\partial_{a_0}(v\gamma)$.
- (4.3) If $v(a)\ne0$ or $\theta(a)\ne0$, then $|a_0|\le C\varepsilon$, $|a_1|\le\sqrt\varepsilon$, $|a_2|\ge\kappa_1$, $|a|\le C$.

By (4.1) $v(A(x))$ and $\theta(A(x))$ do not depend on the choice of the tangent vector at $x$; they are continuous in $x$. Define
$$T=\int_\Omega\theta(A(x))\,dx,\qquad V(y)=\int_\Omega v(A(x))\,K(x,y)\,dx .$$
$T$ is bounded (for fixed $\ell,\delta$) and $\mathbb ET=0$.

**4.2 The formula.** *Proposition 4.1. For $p\in X_\ell$ the field $f$ is $\mathbb P_p$-almost surely critical at $p$, so $\sigma(f,p)$ is defined $\mathbb P_p$-almost surely. In (S)*
$$\mathbb E[NT]=2c_*\int_{X_\ell}\mathbb E_p\big[|\det\operatorname{Hess}f(p)|\,\sigma(f,p)\,V(p)\big]\,dp .\tag{4.4}$$
*In (P)*
$$\Big|\mathbb E[NT]-c_*\int_{X_\ell}\mathbb E_p\big[|\det\operatorname{Hess}f(p)|\,\sigma(f,p)\,V(p)\big]\,dp\Big|\le C\delta R^{3/2}.\tag{4.5}$$

*Proof. Step 1: criticality.* Under $\mathbb P_p$ $a_2(p)\ne0$ almost surely, so $\det\operatorname{Hess}f(p)\ne0$. For $q\ne\pm p$ (in (P): $q\ne p$) $Y_q$ is nondegenerate under $\mathbb P_p$ by Lemma 2.1(a), with a density that is bounded for $q$ in compact subsets of $X\setminus\{\pm p\}$. The equation $Y_q=0$ has three scalar components, $q$ has two parameters; by Bulinskaya's lemma it has almost surely no solution $q\ne\pm p$. In the same way $f(q)=\partial_\tau f(q)=0$ has no solution $q\in\partial B_R$ in (P) (two equations, one parameter).

*Step 2: Kac-Rice formula for pairs $(p,t)$.* Fix $x\in\Omega$. Let $g_t=th_x+f^\perp$ with $f^\perp$ from (2.4), $\varphi(t)=(2\pi)^{-1/2}e^{-t^2/2}$. If $t$ is a standard Gaussian variable independent of $f^\perp$, then $g_t\sim f$. Let $\mathcal Z$ be the set of all $(p,t)$, $t\in\mathbb R$, $p\in X\setminus\{\pm x\}$ in (S), $p\in B_R\setminus\{x\}$ in (P), with $\Theta(p,t):=(g_t(p),\nabla g_t(p))=0$. *For every Borel function $G(p,g)\ge0$*
$$\mathbb E\sum_{(p,t)\in\mathcal Z}\varphi(t)G(p,g_t)=c_*\int|h_x(p)|\,\mathbb E_p\big[|\det\operatorname{Hess}f(p)|\,G(p,f)\big]\,dp,\tag{4.6}$$
*where the integral is over $X$ in (S) and over $B_R$ in (P). Almost surely $h_x(p)\ne0$ and $\det\operatorname{Hess}g_t(p)\ne0$ for all $(p,t)\in\mathcal Z$.* Indeed, $\Theta$ is a smooth Gaussian field on a three-dimensional manifold with values in $\mathbb R^3$. $\Theta(p,t)$ has the law of $Y_p$ conditioned on $f(x)=t$, which is nondegenerate by Lemma 2.1(a), with locally bounded density. So almost surely all zeros of $\Theta$ are nondegenerate, and the Kac-Rice formula with marks holds: the left side of (4.6) is $\int\!\!\int\varphi(t)\,\mathbb E[|\operatorname{Jac}|\,G(p,g_t)\mid\Theta(p,t)=0]\,q_{p,t}\,dp\,dt$, where $q_{p,t}$ is the density of $\Theta(p,t)$ at $0$. (The formula in 2.6 is for bounded continuous $G$. For $(p,t)$ in a compact set both sides are finite measures in $(p,t,f^\perp)$ that agree on such functions, so they agree for all Borel functions $G\ge0$; then use monotone convergence to get all $(p,t)$.) If $\Theta(p,t)=0$, then
$$|\operatorname{Jac}|=\left|\det\begin{pmatrix}\nabla g_t(p)&h_x(p)\\\operatorname{Hess}g_t(p)&\nabla h_x(p)\end{pmatrix}\right|=|h_x(p)|\,|\det\operatorname{Hess}g_t(p)| .$$
Finally $\varphi(t)q_{p,t}$ is the density of $(f(x),Y_p)$ at $(t,0)$, and $g_t$ given $\Theta(p,t)=0$ has the law of $f$ given $f(x)=t,Y_p=0$; so the integration over $t$ gives (4.6).

*Step 3: jumps.* The right side of (4.6) is finite for $G=1$, so almost surely $\mathcal Z$ is finite for $t$ in bounded sets. ($\Theta(\pm x,t)=0$ would imply $t=0$, $\nabla f^\perp(x)=0$, which has probability $0$.) By (4.6) with $G=\mathbf 1\{g\text{ is not critical at }p\}$ and Step 1, almost surely $g_t$ is critical at $p$ for all $(p,t)\in\mathcal Z$. We begin with (S). The function $t\mapsto N(g_t)$ is constant on intervals on which $g_t$ is regular, so it jumps only at values $t_*$ with $(p,t_*)\in\mathcal Z$, and by Lemma 3.1
$$N(g_{t_*+})-N(g_{t_*-})=\sum_{p:(p,t_*)\in\mathcal Z}\sigma(g_{t_*},p)\operatorname{sgn}h_x(p);\tag{4.7}$$
the sum has the two equal terms $p$ and $-p$. We have $A(x;g_t)=(t,A')$ with $A'=(a_1(x),\dots,a_M(x))$, a function of $f^\perp$. As $\theta\varphi=-\partial_t(v(t,A')\varphi(t))$ and $v$ has compact support,
$$\mathbb E[N\theta(A(x))]=-\mathbb E\int N(g_t)\,\partial_t\big(v(t,A')\varphi(t)\big)dt=\mathbb E\sum_{t_*}\big[N(g_{t_*+})-N(g_{t_*-})\big]v(t_*,A')\varphi(t_*).$$
By (4.7) and (4.6) (for the positive and the negative part of $G=\sigma(g,p)\operatorname{sgn}h_x(p)\,v(A(x;g))$)
$$\mathbb E[N\theta(A(x))]=c_*\int_Xh_x(p)\,\mathbb E_p\big[|\det\operatorname{Hess}f(p)|\,\sigma(f,p)\,v(A(x))\big]dp .$$
All quantities are bounded by integrable ones, so we can integrate over $x\in\Omega$ and use Fubini's theorem; this gives the integral over $X$ of $\mathbb E_p[|\det\operatorname{Hess}f(p)|\sigma(f,p)V(p)]$. The integrand has the same value at $p$ and $-p$, since $\mathbb P_{-p}=\mathbb P_p$, $V(-p)=(-1)^nV(p)$ and $\sigma(f,-p)=(-1)^n\sigma(f,p)$. This is (4.4).

*Step 4: the boundary in (P).* Here $N(g_t)$ has the additional jumps at the times $t$ for which $g_t=\partial_\tau g_t=0$ at some $p\in\partial B_R$. The Kac-Rice formula for $(g_t(p),\partial_\tau g_t(p))$ on $\partial B_R\times\mathbb R$ is proved as in Step 2, with $|\operatorname{Jac}|=|h_x(p)||\partial_\tau^2g_t(p)|$; almost surely $g_t$ is critical at $p$ (as in Step 1), and the jump is at most $1$ in absolute value. So the contribution of these jumps to $\mathbb E[N\theta(A(x))]$ is at most
$$C\int_{\partial B_R}|h_x(p)|\;\mathbb E\big[|\partial_\tau^2f(p)|\,|v(A(x))|\ \big|\ f(p)=\partial_\tau f(p)=0\big]\,|dp| .$$
For $x\in\Omega$, $p\in\partial B_R$ we have $|x-p|\ge\frac R2$, so $|h_x(p)|\le CR^{-1/2}$, and given $f(p)=\partial_\tau f(p)=0$ and $\partial_\tau^2f(p)$ the vector $A(x)$ has covariance $I-O(1/R)$, hence a bounded density. By (4.2) the conditional expectation is at most $C\varepsilon$. Integrating over $x\in\Omega$ we get at most $CR^2\cdot R\cdot R^{-1/2}\varepsilon=C\delta R^{3/2}$. $\square$

## 5. The three parts of $V(p)$

Put $C_1=18/\kappa_1$, $\varrho=C_1\sqrt\varepsilon$, $L=(\log\ell)^{K_0+1}$ with $K_0$ from Lemma 2.1. For $p\in X_\ell$ write $V(p)=V_1(p)+V_2(p)+V_3(p)$, the integrals over $x\in\Omega$ with $d(x,p)\le\varrho$, $\varrho<d(x,p)\le L$, and $d(x,p)>L$. In (S) $d(x,p)\le(\frac\pi2+\frac14)\nu<\frac34\pi\nu$ for $x\in\Omega$, $p\in X_\ell$, so (K1) can be used for all pairs of points in $\Omega\cup X_\ell$ that occur below (at least one of them is in $\Omega$).

**5.1 The near part.** *Lemma 5.1. $|V_1(p)|\le C$. Let $\kappa_0=\int_{\mathbb R^2}\chi_1(|\xi|^2)d\xi$ and $c_1=\frac12\kappa_0\,\mathbb E|\Psi(a_2,\dots,a_M)|>0$ for independent standard complex Gaussian $a_m$. If $B(p,\varrho)\subset\Omega$, then*
$$\mathbb E_p\big[|\det\operatorname{Hess}f(p)|\,\sigma(f,p)\,V_1(p)\big]\ge c_1-o(1).$$

*Proof.* $|V_1|\le C\varepsilon^{-1}\varrho^2\le C$. Let $H=\operatorname{Hess}f(p)$, $\bar a=(a_2(p),\dots,a_M(p))$ and $S=1+\|f\|_{C^{M+1}(B(p,1))}$. Under $\mathbb P_p$ we have for $x=\exp_p(\sqrt\varepsilon\,\xi)$, $|\xi|\le C_1$, by Taylor's formula and (2.2) (with suitable tangent vectors at $x$)
$$a_0(x)=\tfrac\varepsilon2\langle H\xi,\xi\rangle+O(\varepsilon^{3/2}S),\quad|a_1(x)|=\sqrt\varepsilon\,|H\xi|+O(\varepsilon S),\quad a_m(x)=a_m(p)+O(\sqrt\varepsilon\,S)\ (m\ge2).$$
Hence $\varepsilon v(A(x))=\chi(\frac12\langle H\xi,\xi\rangle)\chi_1(|H\xi|^2)\Psi(\bar a)+O(\sqrt\varepsilon\,S^2)$. Suppose $\Psi(\bar a)\ne0$. Then $|a_2(p)|\ge\kappa_1$, and by (2.3) $|H\xi|=\frac{1+o(1)}2|a_2(p)||\xi|$. If $\chi_1(|H\xi|^2)\ne0$, then $|H\xi|<1$, so $|\xi|\le\frac3{\kappa_1}<C_1$ and $\frac12|\langle H\xi,\xi\rangle|\le\frac2{\kappa_1}$, where $\chi=1$. Since $dx=(1+O(\varepsilon))\varepsilon\,d\xi$ and $K(x,p)=1+O(\varepsilon)$,
$$|\det H|\,V_1(p)=|\det H|\,\Psi(\bar a)\int_{\mathbb R^2}\chi_1(|H\xi|^2)d\xi+O(\sqrt\varepsilon\,S^4)=\kappa_0\Psi(\bar a)+O(\sqrt\varepsilon\,S^4).$$
By Lemma 2.2 $\mathbb E_pS^4\le C$. Let $\mathcal G$ be the event $\|\varrho_p\|_{C^2(B(p,r_0))}\le\eta_1$. By 4.1 and Step 1 of 4.2, $\sigma(f,p)\Psi(\bar a)=|\Psi(\bar a)|$ almost surely on $\mathcal G$ (in (P) $B(p,r_0)\subset B_R$ for large $R$), and in general $\sigma(f,p)\Psi(\bar a)\ge-|\Psi(\bar a)|$. By Lemma 3.2(b)
$$\mathbb E_p[\sigma(f,p)\kappa_0\Psi(\bar a)]\ge\kappa_0\,\mathbb E|\Psi(\bar a)|\,\big(\mathbb P_p(\mathcal G)-\mathbb P_p(\mathcal G^c)\big)\ge c_1 .\qquad\square$$

**5.2 Pairs of points at distance less than $(\log\ell)^{K_0+1}$.** *Lemma 5.2. There is $c_2>0$ such that for large $\ell$: if $v(A(x))\ne0$ or $\theta(A(x))\ne0$, if $|\nabla f(y)|\le\sqrt\varepsilon$ and $\varrho\le d(x,y)\le1$, then $\|f\|_{C^3(B(x,1))}\ge c_2/d(x,y)$.*

*Proof.* By (4.3) and (2.3) $|\operatorname{Hess}f(x)\zeta|\ge\frac{\kappa_1}3|\zeta|$, and $|\nabla f(x)|\le\sqrt\varepsilon$. By Taylor's formula in normal coordinates at $x$, with $d=d(x,y)$: $\frac{\kappa_1}3d\le3\sqrt\varepsilon+Cd^2\|f\|_{C^3(B(x,1))}$. As $3\sqrt\varepsilon\le3d/C_1=\frac{\kappa_1}6d$, the claim follows. $\square$

Let $r_\ell=c_3(\log\ell)^{-1/2}$, where $c_3>0$ is so small that by Lemma 2.2 $\|f\|_{C^3(B(x,1))}\ge c_2/r_\ell$ has probability at most $C\ell^{-20}$, under $\mathbb P$ and under all $\mathbb P_p$.

*Lemma 5.3. Let $w$ be $v$ or $\theta$. For $x,y\in\Omega$, $p\in X_\ell$ and large $\ell$:*
- *(i) if $\varrho<d(x,y)\le r_\ell$, then $\mathbb P(w(A(x))w(A(y))\ne0)\le C\ell^{-20}$, and the same holds for $\mathbb P_p$; if $\varrho<d(x,p)\le r_\ell$, then $\mathbb P_p(w(A(x))\ne0)\le C\ell^{-20}$;*
- *(ii) if $r_\ell<d(x,p)\le L$, then $\mathbb P_p(w(A(x))\ne0)\le C\varepsilon^2(\log\ell)^C$;*
- *(iii) if $r_\ell<d(x,y)\le L$, then $\mathbb P(w(A(x))w(A(y))\ne0)\le C\varepsilon^4(\log\ell)^C$; the same holds for $\mathbb P_p$ if in addition $d(x,p),d(y,p)>L$.*

*Proof.* (i) follows from Lemma 5.2 (under $\mathbb P_p$ we have $\nabla f(p)=0$) and the choice of $r_\ell$. (ii) By (4.3) the event is contained in $\{|f(x)|\le C\varepsilon,|\nabla f(x)|\le\sqrt\varepsilon\}$, whose probability is at most $C\varepsilon^2(\det\operatorname{Cov}_p(Y_x))^{-1/2}$, and $\det\operatorname{Cov}_p(Y_x)=\det\operatorname{Cov}(Y_x,Y_p)/\det\operatorname{Cov}(Y_p)\ge c(\log\ell)^{-C}$ by Lemma 2.1(b). (iii) In the same way the probability under $\mathbb P$ is at most $C\varepsilon^4(\det\operatorname{Cov}(Y_x,Y_y))^{-1/2}\le C\varepsilon^4(\log\ell)^C$. Under $\mathbb P_p$ the covariance matrix of $(Y_x,Y_y)$ is, by (2.5) and (K1), $\operatorname{Cov}(Y_x,Y_y)-O(L^{-1})$. The smallest eigenvalue of the first matrix is at least $c\min(1,r_\ell)^{K_0}\ge c(\log\ell)^{-K_0/2}$, which is much larger than $L^{-1}=(\log\ell)^{-K_0-1}$. $\square$

*Lemma 5.4 (middle part).* $\sup_{p\in X_\ell}\mathbb E_p\big[|\det\operatorname{Hess}f(p)|\,|V_2(p)|\big]=o(1)$.

*Proof.* $|K|\le1$ and $|v|\le C\varepsilon^{-1}$. By Hölder's inequality and Lemma 2.2 $\mathbb E_p[|\det\operatorname{Hess}f(p)||v(A(x))|]\le C\varepsilon^{-1}\mathbb P_p(v(A(x))\ne0)^{3/4}$, which for $\varrho<d(x,p)\le L$ is at most $C\varepsilon^{1/2}(\log\ell)^C+C\varepsilon^{-1}\ell^{-15}$ by Lemma 5.3. Multiply by the area $CL^2$. $\square$

**5.3 The far part.** *Lemma 5.5. Let $w_1,w_2$ be bounded functions on $\mathbb R^{2M+1}$ with support in $\{|a|\le C_5\}$. Let $(Z_1,Z_2)$ be a centred Gaussian vector with covariance $\begin{pmatrix}I-E_1&\Gamma\\\Gamma^T&I-E_2\end{pmatrix}$, $|E_1|,|E_2|,|\Gamma|\le c_4$, where $c_4>0$ is small (it depends on $M$ only; $C$ below depends on $M$ and $C_5$), and $Q=\mathbb E\,w_1(Z_1)w_2(Z_2)$.*
- *(i) If $w_1,w_2$ are odd and $\int w_i(a)a\gamma(a)da=0$, then $|Q|\le C\|w_1\|_{L^1}\|w_2\|_{L^1}\big(|E_1||E_2||\Gamma|+|\Gamma|^3\big)$.*
- *(ii) If $w_1,w_2$ are even, $E_1=E_2=0$ and $\int w_i\gamma\,da=0$, then $|Q|\le C\|w_1\|_{L^1}\|w_2\|_{L^1}|\Gamma|^2$.*

*Proof.* The density $q_{E_1,E_2,\Gamma}(a,b)$ is a smooth function of $(E_1,E_2,\Gamma)$, with bounds that are uniform for $|a|,|b|\le C_5$, and $q_{E_1,E_2,\Gamma}(-a,b)=q_{E_1,E_2,-\Gamma}(a,b)$. (i) $Q$ is an odd function of $\Gamma$. So $Q$ is the sum of its linear part in $\Gamma$ and of $O(\|w_1\|_{L^1}\|w_2\|_{L^1}|\Gamma|^3)$. As $\partial q/\partial\Gamma_{ij}=\partial_{a_i}\partial_{b_j}q$, the linear part is $\langle m_1(E_1),\Gamma m_2(E_2)\rangle$ with $m_i(E)=(I-E)^{-1}\int w_i(a)a\,\gamma_{I-E}(a)da$, where $\gamma_{I-E}$ is the centred Gaussian density with covariance $I-E$. $m_i$ is smooth in $E$ and $m_i(0)=0$, so $|m_i(E)|\le C\|w_i\|_{L^1}|E|$. (ii) $Q$ is an even function of $\Gamma$ and vanishes for $\Gamma=0$; use Taylor's formula of order 2. $\square$

*Lemma 5.6 (far part). There is $C_2$ with* $\sup_{p\in X_\ell}\mathbb E_p|V_3(p)|^2\le C_2\delta+o(1)$.

*Proof.* We have
$$\mathbb E_p|V_3(p)|^2=\iint_{d(x,p),d(y,p)>L}K(x,p)K(y,p)\,\mathbb E_p[v(A(x))v(A(y))]\,dx\,dy .$$
By (2.5) and (K1), $\operatorname{Cov}_p(A(x))=I-E_1$ with $|E_1|\le Cd(x,p)^{-1}\le CL^{-1}$, and similarly for $y$ with $E_2$; $|K(x,p)|\le Cd(x,p)^{-1/2}$. We split according to $d(x,y)$.

(a) $d(x,y)\le\varrho$. $A(x)$ has a bounded density under $\mathbb P_p$, so $\mathbb E_p|v(A(x))v(A(y))|\le C\varepsilon^{-1}\int|v|da\le C$ by (4.2). The contribution is at most $C\varrho^2\int_\Omega d(x,p)^{-1}dx\le C_2\varepsilon\ell=C_2\delta$.

(b) $\varrho<d(x,y)\le r_\ell$. By Lemma 5.3(i) $\mathbb E_p|v(A(x))v(A(y))|\le C\varepsilon^{-2}\ell^{-20}$; the contribution is $o(1)$.

(c) $r_\ell<d(x,y)\le L$. By Lemma 5.3(iii) $\mathbb E_p|v(A(x))v(A(y))|\le C\varepsilon^2(\log\ell)^C$. The contribution is at most $CL^2\varepsilon^2(\log\ell)^C\int_\Omega d(x,p)^{-1}dx\le C\varepsilon^2\ell(\log\ell)^C=o(1)$.

(d) $d(x,y)>L$. The cross covariance of $A(x)$ and $A(y)$ under $\mathbb P_p$ is $\Gamma$ with $|\Gamma|\le C\big(d(x,y)^{-1/2}+d(x,p)^{-1/2}d(y,p)^{-1/2}\big)$, by (2.5) and (K1). By (4.1), (4.2) and Lemma 5.5(i)
$$|\mathbb E_p[v(A(x))v(A(y))]|\le C\varepsilon^2\big(d(x,p)^{-1}d(y,p)^{-1}+d(x,y)^{-3/2}\big).$$
The contribution is at most
$$C\varepsilon^2\Big(\int_\Omega\frac{dx}{d(x,p)^{3/2}}\Big)^2+C\varepsilon^2\iint_{\Omega\times\Omega}\Big(\frac1{d(x,p)}+\frac1{d(y,p)}\Big)\frac{dx\,dy}{d(x,y)^{3/2}}\le C\varepsilon^2(\ell+\ell^{3/2})\le C\delta^2\ell^{-1/2}=o(1).\qquad\square$$

## 6. The second moment of $T$

*Lemma 6.1.* $\mathbb ET^2\le C\ell^3/\delta$ *for large $\ell$.*

*Proof.* $\mathbb ET^2=\iint_{\Omega\times\Omega}\mathbb E[\theta(A(x))\theta(A(y))]dxdy$, now with the unconditioned law. For $d(x,y)\le\varrho$ the integrand is at most $C\varepsilon^{-2}\,\mathbb E|\theta(A(x))|\le C\varepsilon^{-2}$ by (4.2), so this part is at most $C|\Omega|\varrho^2\varepsilon^{-2}\le C\ell^2\varepsilon^{-1}=C\ell^3/\delta$. For $\varrho<d(x,y)\le r_\ell$ it is at most $C\varepsilon^{-4}\ell^{-20}$, for $r_\ell<d(x,y)\le L$ at most $C\varepsilon^{-4}\varepsilon^4(\log\ell)^C$, by Lemma 5.3; these parts give at most $C\ell^2(\log\ell)^C$. For $d(x,y)>L$ we use Lemma 5.5(ii) with $\Gamma=\operatorname{Cov}(A(x),A(y))$, $|\Gamma|\le Cd(x,y)^{-1/2}$: the integrand is at most $Cd(x,y)^{-1}$, and this part is at most $C\ell^2\cdot\ell$. $\square$

## 7. Conclusion

Let $\Omega_-=\{p:B(p,\varrho)\subset\Omega\}$. The points $p\notin\Omega_-$ with $V_1(p)\ne0$ form a set of area at most $C\ell\sqrt\varepsilon$. By Lemma 5.1, Lemma 5.4, Lemma 5.6, the Cauchy-Schwarz inequality and $|\sigma|\le1$,
$$\int_{X_\ell}\mathbb E_p\big[|\det\operatorname{Hess}f(p)|\sigma(f,p)V(p)\big]dp\ \ge\ (c_1-o(1))|\Omega_-|-C\ell\sqrt\varepsilon-|X_\ell|\Big(o(1)+C\big(C_2\delta+o(1)\big)^{1/2}\Big).$$
Since $|\Omega|\ge c\ell^2$ and $|X_\ell|\le C\ell^2$, the right side is at least $\ell^2(c-C\sqrt\delta-o(1))$, where $c,C$ do not depend on $\delta$. Fix $\delta\in(0,1]$ so small that $C\sqrt\delta\le c/2$. By Proposition 4.1 (the error $C\delta R^{3/2}$ in (P) is $o(\ell^2)$)
$$\mathbb E[NT]\ge c_6\,\ell^2\qquad(\ell\ge\ell_0),\quad c_6>0 .$$
As $\mathbb ET=0$, $\mathbb E[NT]=\operatorname{Cov}(N,T)$, and by the Cauchy-Schwarz inequality and Lemma 6.1
$$\operatorname{Var}N\ \ge\ \frac{(\mathbb E[NT])^2}{\mathbb E[T^2]}\ \ge\ \frac{c_6^2\,\ell^4\,\delta}{C\,\ell^3}=c\,\ell\qquad(\ell\ge\ell_0).$$
This proves Theorem G′ ($\ell=R$) and the first statement of Theorem G ($\ell=n$). *Number of nodal domains.* If $0$ is a regular value of $f_n$, then $\{f_n=0\}$ is a union of $N(f_n)$ disjoint smooth Jordan curves, and its complement in $S^2$ has exactly $N(f_n)+1$ components. So the variances are equal. $\square$

## 8. Remarks

**8.1 Small $n$ and $R$.** The restriction to large $n,R$ is necessary. $\{f_1=0\}$ is a great circle, and $\{f_2=0\}$ is the intersection of $S^2$ with a quadratic cone given by a symmetric matrix of trace $0$, almost surely two closed curves. So $\operatorname{Var}N(f_1)=\operatorname{Var}N(f_2)=0$. By the Faber-Krahn inequality $N(R;F)=0$ if $R$ is smaller than the first zero of $J_0$.

**8.2 Why the bound is linear, and where the argument loses.** For a polynomial $G$ on $\mathbb R^{2M+1}$ we have $\mathbb E[\theta(A(x))G(A(x))]=\mathbb E[v(A(x))\,\partial_{a_0}G(A(x))]$. By (4.1) and since $\theta$ is even, $\theta(A(x))$ is orthogonal to all polynomials of degree $\le3$. So for $w_1=w_2=\theta$ one can replace $|\Gamma|^2$ by $|\Gamma|^4$ in Lemma 5.5(ii), and for $\ell^{-1}\le\varepsilon\le\ell^{-\kappa}$ with a fixed $\kappa>0$ the proof of Lemma 6.1 gives $\mathbb ET^2\le C\ell^2/\varepsilon$. The near part and the middle part of $V$ can also be treated for such $\varepsilon$. The only obstacle is the far part: part (a) of the proof of Lemma 5.6 is of order $\varepsilon\ell$, and not smaller (for points $x,y$ near the same saddle both factors have the same sign), so the Cauchy-Schwarz inequality is useful only for $\varepsilon\lesssim1/\ell$. If one could show for some larger $\varepsilon$ that the far part does not cancel the near part, i.e. $\int_{X_\ell}\mathbb E_p[|\det\operatorname{Hess}f(p)|\sigma(f,p)V_3(p)]dp\ge-\frac{c_1}2|\Omega|$, then $\operatorname{Var}N\ge c\,\varepsilon\,\ell^2$ would follow. This needs information on the dependence of the jump $\sigma(f,p)$, a global quantity, on the field far from $p$. I have no such information.

Another choice of the directions does not help in this argument: among all $h\in\mathcal H$ with $h(x)=1$ the function $K(x,\cdot)$ has the smallest norm in $L^2(X)$, namely $(|X|/(2n+1))^{1/2}$. The number of saddle points with $|f|\le\varepsilon=\delta/n$ is of order $\delta n$, comparable with $\dim\mathcal H=2n+1$: one cannot move more saddle values independently of each other.

**8.3 The role of the symmetries (4.1).** Without them $v(A(x))$ has in general a component of size $\varepsilon$ in the first Wiener chaos. Then in part (d) of the proof of Lemma 5.6 one only has $|\Gamma|$ instead of $|\Gamma|^3$, and absolute values give $\varepsilon^2\ell^{5/2}=\delta^2\ell^{1/2}$, which is too large.

**8.4 No logarithm is lost,** because only second moments of $V_3(p)$ at the saddle points are used, never its supremum.

## 9. Numerical checks (not used in the proofs)

Programs and outputs are in `code_blind_E/`.
- `check_formula.py`: formula (4.4) with $\Omega=X$, $n=5$, for five test functions $v$ with the symmetries (4.1), which are not concentrated (the formula does not need this). $60000$ samples for each side; $N$ and the jumps $\sigma(f,p)$ are counted on a grid of $81\times160$ points. Left side $\mathbb E[NT]$ against right side: $0.481\pm0.015$ and $0.500\pm0.035$; $0.599\pm0.023$ and $0.613\pm0.054$; $0.727\pm0.019$ and $0.704\pm0.049$; $1.180\pm0.030$ and $1.132\pm0.077$; $1.318\pm0.040$ and $1.268\pm0.098$. This confirms the formula with its constant and signs, and that the covariance with $N$ is positive.
- `check_loop.py`: an explicit function $g_0$ as in Lemma 3.2, Step 1 ($\lambda=0.15$), and its Bessel expansions with $M=6,9,\dots,20$: for $g+0.02$ the component $\mathcal D$ is detached and stays in $|y|<5.9$, for $g-0.02$ it is joined to the opposite sector.
- `check_second_moments.py`: the scaling in Lemma 5.6 and Lemma 6.1, with $\varepsilon=1/n$ and a Gaussian version of $v$. For $n=6,10,15$ (300 samples) and $n=20$ (150 samples), with $V_{\rm far}$ the part of $V(p)$ from $d(x,p)>2\pi$: $\mathbb E_p[V_{\rm far}^2]/(\varepsilon n)=0.060\pm0.006,\ 0.179\pm0.018,\ 0.196\pm0.018,\ 0.330\pm0.044$; divided by the contribution of the pairs $x,y$ near the diagonal: $0.58\pm0.06,\ 0.92\pm0.09,\ 0.78\pm0.07,\ 1.15\pm0.15$, so there is no sign of a contribution of distant pairs; $\varepsilon\,\mathbb E[T^2]/|\Omega|=0.025,\ 0.030,\ 0.030,\ 0.035$ with errors $0.002$ to $0.004$. This agrees with the two lemmas; the values of $n$ are too small to see the limits.

## 10. Literature

- F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020), arXiv:2006.07730: $\operatorname{Var}N(f_n)\ge n^\sigma$ for some $\sigma>0$ that is not specified. According to the introduction "the rigorous bounds we are aware of are much weaker" than the conjectured order $n^{2\pm\epsilon}$, namely $n^\sigma\lesssim\operatorname{Var}N(f_n)\lesssim n^{4-\sigma}$. Their proof also starts from saddle points with small critical values, but then uses a comparison with random loops on planar graphs of degree 4.
- D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, arXiv:1908.10708: for the random plane wave the variance is at least $cR^3$ at certain levels different from $0$; the level $0$ is excluded for the random plane wave.
- D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and applications*, arXiv:2303.07823: a covariance formula in terms of pivotal critical points (related to Proposition 4.1 in spirit), volume order of the variance for integrable correlations, and the upper bound $cR^{7/2}$ for the random plane wave. In the survey of known lower bounds only the power $R^\eta$ of the first paper is listed for the level $0$ of the random plane wave ("The exponent $\eta>0$ was not quantified but is small").
- F. Nazarov, M. Sodin, *On the number of nodal domains of random spherical harmonics*, Amer. J. Math. 131 (2009), arXiv:0706.2409: $\mathbb EN(f_n)\sim an^2$ and exponential concentration.

I searched arXiv by title and abstract (nodal domains, nodal components, variance, fluctuations, random plane wave, spherical harmonics) and found no linear lower bound at level $0$ for these two models. As far as this search shows, Theorem G and Theorem G′ are new.

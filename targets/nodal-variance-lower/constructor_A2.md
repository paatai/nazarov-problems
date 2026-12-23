Curated by Paata Ivanisvili

# An explicit unconditional lower bound: $\operatorname{Var}N(f_n)\ge c\,n/\log n$ (N096, goal (b); N088; N225 Q2)

Constructor A, second file. Written 21 December 2026, 22:35 PT (outline) and 23:20–23:29 PT (this text). It continues `constructor_A.md`, but it does not use it; this file is self-contained.

**Status: PROVED (audit and blind reconstruction pending).** For random spherical harmonics of degree $n$ the variance of the number of nodal components is at least $c\,n/\log n$; for the random plane wave in a disc of radius $R$ it is at least $cR/\log R$. So the lower bound $n^\sigma$ of Nazarov and Sodin (with an unquantified small $\sigma>0$) holds with every $\sigma<1$.
**Not claimed:** anything of larger order (the conjectured order is $n^{2+o(1)}$; Section 10 explains why the method stops at $n$), values of $c$ and $n_0$, upper bounds.

---

## 1. Claims

$P_n$ is the Legendre polynomial with $P_n(1)=1$. $f_n$ is the centred Gaussian random function on the unit sphere $\mathbb S^2$ with covariance $P_n(x\cdot y)$; $N(f_n)$ is the number of connected components of $\{f_n=0\}$. $F$ is the random plane wave, the centred Gaussian random function on $\mathbb R^2$ with covariance $J_0(|x-y|)$; $N(R;F)$ is the number of connected components of $\{F=0\}$ that are contained in the open disc $\{|x|<R\}$.

> **Theorem B.** There are $c>0$ and $n_0$ such that $\operatorname{Var}N(f_n)\ge c\,\dfrac n{\log n}$ for all $n\ge n_0$. The same holds for the number of nodal domains.
>
> **Theorem B′.** There are $c>0$ and $R_0$ such that $\operatorname{Var}N(R;F)\ge c\,\dfrac R{\log R}$ for all $R\ge R_0$.

(For $n=1$ the count is constant, and for $n=2$ it is almost surely equal to $2$; so some $n_0$ is needed.)

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Lemmas 4.1–4.5 (field: kernel, sup norm, one and two points, Kac–Rice bounds) | [proved] |
| Lemmas 5.1–5.5 (near-critical saddles; $N$ as a function of signs; private saddles) | [proved] |
| Lemmas 6.1, 6.2 (Gaussian vectors with few linear constraints) | [proved]; Lemma 6.2 also [numerical] |
| Lemmas 7.1, 7.2 (many private saddles) | [proved] |
| Theorem B (Section 8), Theorem B′ (Section 9) | [proved] |
| Section 10 (why the method stops at order $n$) | explanation, no claim |

*Idea.* Write $f=\alpha f_1+\delta f_2$ with independent copies $f_1,f_2$ of the field, $\alpha^2+\delta^2=1$, $\delta=c_1/(n\log n)$. Given $f_1$, the topology of $\{f=0\}$ changes only at those saddles $p$ of $f_1$ at which $|f_1(p)|$ is at most of the order $\delta\sqrt{\log n}$, and there it depends only on the sign of $\alpha f_1(p)+\delta f_2(p)$, up to small errors. For a positive proportion of the saddles with $|f_1(p)|\le\delta$ the saddle closes, or does not close, a small loop that hangs at $p$; each such *private* saddle contributes its own independent-looking term to $N$. The other signs enter through an unknown function. We condition on the exact values $f_2(p)$ at all saddles that are not private. The numbers $f_2(p)$ have the covariances $P_n(p\cdot q)$, and the sum of the squares of these covariances is, on average, only a small multiple of the number of private saddles, if $c_1$ is small. So the conditioning costs only few degrees of freedom, and the private signs still have a conditional variance of the order of their number, $n^2\delta\asymp n/\log n$. No information on the large components of the nodal set is needed.

---

## 3. Conventions

*Scaling.* Let $\nu=\sqrt{n(n+1)}$, let $\mathbb S=\{x\in\mathbb R^3:|x|=\nu\}$ with the induced metric $d$, area $4\pi\nu^2$, and $f(x)=f_n(x/\nu)$. Then $\Delta f=-f$ on $\mathbb S$, $\mathbb Ef(x)f(y)=K(x,y):=P_n(\cos(d(x,y)/\nu))$, $N(f)=N(f_n)$, $f(-x)=\sigma f(x)$ with $\sigma=(-1)^n$. The law of $f$ is invariant under $O(3)$. We write $L=\log n$. For $x,y\in\mathbb S$ let
$$\bar d(x,y)=\min(d(x,y),d(x,-y))\in[0,\pi\nu/2].$$

*Derivatives.* For $x\in\mathbb S$ and an orthonormal basis of $T_x\mathbb S$ we regard $f\circ\exp_x$ as a function on a disc in $\mathbb R^2$. Its first and second derivatives at $0$ are the components of $\nabla f(x)$ and of the Hessian $\nabla^2f(x)$. For $u\in C^\infty(\mathbb S)$ let $\|u\|_{C^k(E)}$ be the supremum over $x\in E$ of the derivatives of $u\circ\exp_x$ at $0$ of order $\le k$; $\|u\|_{C^k}=\|u\|_{C^k(\mathbb S)}$. For $|y|\le20$ and $n\ge n_0$ the metric coefficients in the coordinates $\exp_x$ and their derivatives are close to those of the plane, so the derivatives of order $\le4$ of $u\circ\exp_x$ at $y$ are bounded by $C\|u\|_{C^4}$. For a function $u$ with $\Delta u=-u$ we write $\nabla^2u(x)=-\frac{u(x)}2I+M_u(x)$, where $M_u(x)$ is symmetric with trace $0$; $|M|$ is the operator norm, so $M$ has the eigenvalues $\pm|M|$.

*Constants.* $C,C',c,c',\dots$ are positive absolute constants (in particular they do not depend on the number $c_1$ below), which may change from line to line; numbered constants are fixed. $n_0$ is a sufficiently large number, which may depend on all fixed constants, also on $c_1$; "for large $n$" means for $n\ge n_0$.

*Parameters* (used from Section 5 on), with $0<c_1\le1$ fixed at the very end:
$$\delta=\frac{c_1}{nL},\quad\alpha=\sqrt{1-\delta^2},\quad\mathsf M=A\sqrt L,\quad\Lambda=C_\Lambda\mathsf M,\quad h=n^{-1/3+\kappa},\ \kappa=\tfrac1{100},\quad\varepsilon'=\delta\mathsf M,\quad\varepsilon_1=3\varepsilon' .\tag{3.1}$$
$A$ is the constant of Lemma 4.2, $C_\Lambda$ is an absolute constant fixed in Section 5. For large $n$: $\varepsilon_1\le n^{-1}$, $h^3=n^{-1+3\kappa}$; so $\varepsilon_1\le n^{-3\kappa}h^3$.

---

## 4. The field

**Lemma 4.1 (covariance).** (a) For every $\varrho>0$ and $k$ the function $(y,y')\mapsto K(\exp_xy,\exp_xy')$ and its derivatives of order $\le k$ converge, uniformly on $\{|y|,|y'|\le\varrho\}$, to $J_0(|y-y'|)$ and its derivatives, as $n\to\infty$.
(b) $K$ and its covariant derivatives of order $\le4$ in $x$ and of order $\le4$ in $y$ are bounded in modulus by $C(1+\bar d(x,y))^{-1/2}$.
(c) $\displaystyle\iint_{\mathbb S\times\mathbb S}K^2=\frac{(4\pi\nu^2)^2}{2n+1}\le Cn^3$.

*Proof.* (a) $P_n(\cos\theta)=\sum_{j=0}^n\frac{(-n)_j(n+1)_j}{(j!)^2}\sin^{2j}(\theta/2)$ and $(-n+i)(n+1+i)=i(i+1)-\nu^2$. For $x,y\in\mathbb S$ at the angle $\theta$, $|x-y|^2=4\nu^2\sin^2(\theta/2)$. So $K(x,y)=\Phi_n(|x-y|^2)$ with
$$\Phi_n(z)=\sum_{j\ge0}\frac{(-1)^j}{(j!)^2}\Big(\frac z4\Big)^j\prod_{i<j}\Big(1-\frac{i(i+1)}{\nu^2}\Big)$$
(the product vanishes for $j>n$). The coefficients are bounded in modulus by $4^{-j}(j!)^{-2}$ and converge to those of $\Phi(z)=J_0(\sqrt z)$. So $\Phi_n\to\Phi$ locally uniformly on $\mathbb C$, with all derivatives. Moreover $|\exp_xy-\exp_xy'|^2\to|y-y'|^2$ with all derivatives, uniformly for $|y|,|y'|\le\varrho$.
(b) $|P_n(\cos\theta)|\le(\frac2{\pi n\sin\theta})^{1/2}$ for $0<\theta<\pi$ (Szegő, *Orthogonal Polynomials*, Theorem 7.3.3), $|P_n|\le1$, and $n\sin(d/\nu)\ge c\,\bar d$. This is the claim without derivatives. For fixed $x$, $K(x,\cdot)$ solves $\Delta u=-u$; interior elliptic estimates on discs of radius $1$ (uniform for large $n$) bound its derivatives at $y$ by $C\sup_{B(y,1)}|K(x,\cdot)|$. These derivatives are, as functions of $x$, again solutions of $\Delta u=-u$; apply the estimate once more.
(c) $\frac12\int_{-1}^1P_n^2dt=\frac1{2n+1}$. $\square$

**Lemma 4.2 (sup norm).** There is $A\ge1$ with $\mathbb P(\|f\|_{C^4}>A\sqrt{\log n})\le n^{-20}$ for large $n$.

*Proof.* By interior elliptic estimates $\|f\|_{C^4(B(x,1))}^2\le C\int_{B(x,2)}f^2$. Let $B=B(x,2)$; its area is at most $4\pi$. By Jensen's inequality, with $c_0=\frac1{16\pi}$, $\mathbb E\exp(c_0\int_Bf^2)\le\frac1{|B|}\int_B\mathbb E\exp(c_0|B|f(y)^2)dy\le\sqrt2$. So $\mathbb P(\|f\|_{C^4(B(x,1))}>s)\le Ce^{-cs^2}$. Cover $\mathbb S$ by $Cn^2$ discs of radius $1$. $\square$

**Lemma 4.3 (one point).** In an orthonormal frame at $x$ let $a=\frac12(f_{11}-f_{22})$, $b=f_{12}$ (the entries of $M_f(x)$). Then $f(x),f_1(x),f_2(x),a,b$ are independent centred Gaussian variables with variances $1,\frac12,\frac12,\sigma_n^2,\sigma_n^2$, and $\frac1{16}\le\sigma_n^2\le\frac14$ for large $n$. In particular $(f,\nabla f,a,b)(x)$ has a density bounded by $C$.

*Proof.* The law of $f\circ\exp_x$ is invariant under $O(2)$. Under rotations $f(x)$, $\nabla f(x)$ and $(a,b)$ transform with the weights $0,1,2$; so they are uncorrelated, and the covariance matrices of $\nabla f(x)$ and of $(a,b)$ are multiples of the identity. $\mathbb E|\nabla f|^2=-\mathbb E f\Delta f=1$, because $\Delta\,\mathbb Ef^2=0$. By Lemma 4.1(a), $\sigma_n^2$ converges to the corresponding variance for the covariance $J_0$, which is $\frac1{2\pi}\int_0^{2\pi}\cos^2\zeta\sin^2\zeta\,d\zeta=\frac18$. $\square$

**Lemma 4.4 (two points).** For $x,y\in\mathbb S$ let $\Sigma(x,y)$ be the covariance matrix of the vector $(f(x),\nabla f(x),f(y),\nabla f(y))\in\mathbb R^6$. For large $n$ and $\varrho=\bar d(x,y)>0$:
$$\det\Sigma(x,y)\ge c\,\min(\varrho,1)^{10}.\tag{4.1}$$
If moreover $0<\varepsilon\le1$, $\varrho\ge\varepsilon^{1/3}$ and $|s|,|s'|\le\varepsilon$, then
$$\mathbb E\big[|\det\nabla^2f(x)|\,|\det\nabla^2f(y)|\ \big|\ f(x)=s,\ f(y)=s',\ \nabla f(x)=\nabla f(y)=0\big]\le C .\tag{4.2}$$
If $\bar d(x,y)\ge1$, then $K(x,y)^2\le1-c$.

*Proof.* Since $f(-y)=\sigma f(y)$ and $y\mapsto-y$ is an isometry, we may assume $d(x,y)=\varrho\le\pi\nu/2$.

*Step 1: $\varrho\le\varrho_0$, with an absolute constant $\varrho_0$ fixed in Step 2.* Let $c(r)$, $0\le r\le\varrho$, be the geodesic from $x$ to $y$ with unit speed, $e(r)$ its unit normal field, $\varphi(r)=f(c(r))$ and $\psi(r)=\nabla f(c(r))\cdot e(r)$. The six variables are $\varphi(0),\varphi'(0),\psi(0),\varphi(\varrho),\varphi'(\varrho),\psi(\varrho)$. Let $W=(\varphi(0),\varphi'(0),\psi(0),A_1,A_2,A_3)$ with
$$A_1=\frac{\varphi'(\varrho)-\varphi'(0)}\varrho=\int_0^1\varphi''(\varrho t)dt,\qquad A_2=\frac{\psi(\varrho)-\psi(0)}\varrho=\int_0^1\psi'(\varrho t)dt,$$
$$A_3=-\frac{12}{\varrho^3}\Big(\varphi(\varrho)-\varphi(0)-\frac\varrho2(\varphi'(0)+\varphi'(\varrho))\Big)=\int_0^1\varphi'''(\varrho t)\,6t(1-t)dt$$
(the error formula of the trapezoidal rule for $\varphi'$). The linear map from the six variables to $W$ has a determinant of modulus $\varrho^{-1}\cdot\varrho^{-1}\cdot12\varrho^{-3}$. Hence $\det\Sigma=\frac{\varrho^{10}}{144}D_n(\varrho)$, $D_n(\varrho)=\det\operatorname{Cov}W$. By the integral formulas $D_n$ extends continuously to $\varrho=0$, and by Lemma 4.1(a) $D_n\to D$ uniformly on $[0,\varrho_0]$, where $D$ is the same determinant for the random plane wave $g$ (covariance $J_0$) and the points $0$, $\varrho e_1$. We show $D>0$ on $[0,\varrho_0]$. The covariance $J_0(|y-y'|)$ is the mean of $e^{i\xi\cdot(y-y')}$ over the unit circle $|\xi|=1$. So a linear combination of derivatives of $g$ at some points is $0$ almost surely if and only if the same combination of the functions $y\mapsto e^{i\xi\cdot y}$ vanishes for all unit $\xi$. For $\varrho>0$ a relation has the form
$$c_0+i(c_1\xi_1+c_2\xi_2)+\big(d_0+i(d_1\xi_1+d_2\xi_2)\big)e^{i\varrho\xi_1}=0,\qquad\xi=(\cos\zeta,\sin\zeta),\ \zeta\in\mathbb R,$$
with real $c_j,d_j$. Both sides are entire in $\zeta$, so it holds for $\zeta=\frac\pi2+it$, $t\in\mathbb R$, where $\xi_1=-i\sinh t$, $\xi_2=\cosh t$, $e^{i\varrho\xi_1}=e^{\varrho\sinh t}$:
$$c_0+c_1\sinh t+ic_2\cosh t+(d_0+d_1\sinh t+id_2\cosh t)e^{\varrho\sinh t}=0 .$$
As $t\to+\infty$, $d_0+d_1\sinh t+id_2\cosh t=O(e^te^{-\varrho\sinh t})\to0$; the coefficient of $e^t$ gives $d_1+id_2=0$, so $d_1=d_2=0$, and then $d_0=0$. As $t\to-\infty$ one gets $c_0=c_1=c_2=0$ in the same way. For $\varrho=0$ the six functionals are $g,\partial_1g,\partial_2g,\partial_1^2g,\partial_1\partial_2g,\partial_1^3g$ at $0$ and correspond to $1,\cos\zeta,\sin\zeta,\cos^2\zeta,\cos\zeta\sin\zeta,\cos^3\zeta$ (up to factors $\pm1,\pm i$), which are linearly independent. So $D>0$ on $[0,\varrho_0]$; $D$ is continuous, hence $D_n\ge c$ on $[0,\varrho_0]$ for large $n$, and (4.1) follows there.

*Step 2: $\varrho\ge\varrho_0$.* The diagonal blocks of $\Sigma$ are $\operatorname{diag}(1,\frac12,\frac12)$ (Lemma 4.3), and by Lemma 4.1(b) the entries of the off-diagonal blocks are at most $C\varrho_0^{-1/2}$. Choose $\varrho_0\ge1$ so large that $\det\Sigma\ge\frac1{32}$.

*Conditional moments.* Given the condition, the entries of the two Hessians are jointly Gaussian. Their conditional variances are not larger than the unconditional ones, which are bounded. For $\varrho\le\varrho_0$ the condition is $W=w:=(s,0,0,0,0,-12(s'-s)\varrho^{-3})$, and $|w|\le1+24\varepsilon\varrho^{-3}\le25$. The conditional means are the entries of $\operatorname{Cov}(\nabla^2f,W)\operatorname{Cov}(W)^{-1}w$; $\operatorname{Cov}(W)$ has bounded entries and a determinant bounded from below, so they are bounded. For $\varrho\ge\varrho_0$ use $\Sigma$ in place of $\operatorname{Cov}(W)$. This gives (4.2). Finally, $\det\Sigma\le(1-K^2)\cdot(\frac12)^4$ by Fischer's and Hadamard's inequalities, so (4.1) gives $1-K^2\ge c$ if $\bar d\ge1$. $\square$

**Lemma 4.5 (near-critical points).** For $0<\varepsilon\le1$ let $\mathcal T(\varepsilon)=\{p\in\mathbb S:\nabla f(p)=0,\ |f(p)|\le\varepsilon\}$. For large $n$ and all $\varepsilon\in(0,1]$:
(a) $\mathbb E\,\#\mathcal T(\varepsilon)\le C\varepsilon n^2$.
(b) For every bounded Borel function $w\ge0$ on $\mathbb S\times\mathbb S$: $\displaystyle\mathbb E\sum_{p,q\in\mathcal T(\varepsilon),\ \bar d(p,q)\ge1}w(p,q)\le C\varepsilon^2\iint_{\bar d(x,y)\ge1}w(x,y)\,dx\,dy$.
(c) If $\varepsilon^{1/3}\le\eta\le1$, then $\mathbb E\,\#\{(p,q)\in\mathcal T(\varepsilon)^2:\eta\le\bar d(p,q)\le1\}\le C\varepsilon^2n^2\eta^{-3}$.

*Proof.* $\nabla f$ is a smooth Gaussian field, $\nabla f(x)$ is non-degenerate, and $(\nabla f(x),\nabla f(y))$ is non-degenerate for $\bar d(x,y)>0$ by (4.1). So the Kac–Rice formulas for the expected number of zeros of $\nabla f$ and for its second factorial moment, with the mark $f$, hold (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorems 6.2–6.4; Adler–Taylor, *Random Fields and Geometry*, Theorem 11.2.1, Corollary 11.2.2; the indicator of $\{|f|\le\varepsilon\}$ is a decreasing limit of continuous functions). They express the quantity in (a) as the integral over $x\in\mathbb S$, $|s|\le\varepsilon$ of the conditional mean of $|\det\nabla^2f(x)|$ given $f(x)=s$, $\nabla f(x)=0$, times the density of $(f,\nabla f)(x)$ at $(s,0)$; both are bounded by Lemma 4.3. The quantity in (b) is the integral over $\{\bar d\ge1\}$ and $|s|,|s'|\le\varepsilon$ of $w(x,y)$ times the left side of (4.2) times the density of the vector in Lemma 4.4 at $(s,0,s',0)$, which is at most $(2\pi)^{-3}(\det\Sigma)^{-1/2}\le C$. For (c) the density is at most $C\varrho^{-5}$ by (4.1), and $\iint_{\eta\le\bar d\le1}\bar d(x,y)^{-5}dx\,dy\le Cn^2\int_\eta^1\varrho^{-5}\varrho\,d\varrho\le Cn^2\eta^{-3}$. $\square$

---

## 5. Near-critical saddles

Let $u,v\in C^\infty(\mathbb S)$ be real functions with $\Delta u=-u$, $\Delta v=-v$, $u(-x)=\sigma u(x)$, $v(-x)=\sigma v(x)$, and
$$F_s=\alpha u+s\,\delta v,\qquad s\in[0,1].$$
(Later $u=f_1$ and $v=f_2$, so $F_1=f$.) A point $x$ is called *$h$-degenerate* for $u$ if
$$|u(x)|\le h^3,\qquad|\nabla u(x)|\le h^2,\qquad|M_u(x)|\le\Lambda h .$$

> **Assumption (A).** $\|u\|_{C^4}\le\mathsf M$, $\|v\|_{C^4}\le\mathsf M$, and $u$ has no $h$-degenerate point.

**Lemma 5.1.** Let $f_1$ be a copy of $f$. The probability that $\|f_1\|_{C^4}>\mathsf M$ or that $f_1$ has an $h$-degenerate point is at most $n^{-1/4}$ for large $n$.

*Proof.* The first event has probability at most $n^{-20}$ (Lemma 4.2). Let $\|f_1\|_{C^4}\le\mathsf M$, let $x$ be $h$-degenerate and $d(x,y)\le h$. On the geodesic from $x$ to $y$ the components of $\nabla^2f_1$ in a parallel frame change by at most $C\mathsf Mh$. So, if $C_\Lambda$ is large, $|\nabla^2f_1|\le2\Lambda h$ on it, and therefore $|\nabla f_1(y)|\le h^2+2\Lambda h^2\le3\Lambda h^2$, $|f_1(y)|\le h^3+3\Lambda h^3\le4\Lambda h^3$, $|M_{f_1}(y)|\le3\Lambda h$. Take $y$ in a set of at most $Cn^2h^{-2}$ points such that the discs of radius $h$ around them cover $\mathbb S$. For one point $y$ the three inequalities have probability at most $C(\Lambda h^3)(\Lambda h^2)^2(\Lambda h)^2=C\Lambda^5h^9$ by Lemma 4.3. The sum is at most $C\Lambda^5n^2h^7=C\Lambda^5n^{-1/3+7\kappa}$. $\square$

For $u$ as in (A) let
$$T=\{p\in\mathbb S:\nabla u(p)=0,\ |u(p)|\le\varepsilon_1\},\qquad D_p=\{x:d(x,p)\le h\}\quad(p\in T).$$

**Lemma 5.2 (structure near $T$).** If $C_\Lambda$ is large enough (absolute) and $n$ is large, then (A) implies:

(i) For $p\in T$, $|M_u(p)|>\Lambda h$, and $p$ is the only critical point of $u$ in $B(p,10h)$. So all points of $T$ are saddles, $T$ is finite, two different points of $T$ have distance at least $10h$, the discs $D_p$ are pairwise disjoint, and $\#T\le n^3$.

(ii) If $s\in[0,1]$, $F_s(x)=0$ and $\nabla F_s(x)=0$, then $d(x,p)\le h/2$ for some $p\in T$.

(iii) For $p\in T$ and $s\in[0,1]$, $F_s$ has exactly one critical point in $D_p$. Its value $c_p(s)$ satisfies $|c_p(1)-\alpha u(p)-\delta v(p)|\le\dfrac{10\,\varepsilon'^2}{\Lambda h}$.

(iv) $\{F_s=0\}\cap\partial D_p$ consists of exactly four points, and $\{F_s=0\}$ is transversal to $\partial D_p$ there. In polar coordinates around $p$, with the axis $\theta=0$ along the eigenvector of $M_u(p)$ for the eigenvalue $|M_u(p)|$, one of these points is at a distance less than $\frac1{10}$ from each of the angles $\frac\pi4,\frac{3\pi}4,-\frac{3\pi}4,-\frac\pi4$. We call them the *ends* $1,2,3,4$ of $D_p$. They depend continuously on $s$.

(v) If $c_p(s)\ne0$, then $\{F_s=0\}\cap D_p$ is the union of two disjoint arcs, which join the end $1$ with $2$ and $3$ with $4$ if $c_p(s)>0$, and the end $1$ with $4$ and $2$ with $3$ if $c_p(s)<0$.

*Proof.* Let $p\in T$, $m=|M_u(p)|$. Since $|u(p)|\le\varepsilon_1\le h^3$ and $\nabla u(p)=0$, and $p$ is not $h$-degenerate, $m>\Lambda h$. We use the coordinates $y$ of $\exp_p$, with the first axis as in (iv), and $U(y)=u(\exp_py)$. For $|y|\le10h$
$$|\partial^2U(y)-\operatorname{diag}(m,-m)|\le\varepsilon_1+Ch\mathsf M\le\frac m{100},\tag{5.1}$$
if $C_\Lambda$ is large. So $\partial U(y)=A_yy$ with a matrix $A_y$ at distance at most $m/100$ from $\operatorname{diag}(m,-m)$, and $\partial U(y)\ne0$ for $0<|y|\le10h$. This is (i); $p$ is a saddle, because $\nabla^2u(p)$ has the eigenvalues $-\frac{u(p)}2\pm m$ and $|u(p)|<m$; the discs of radius $5h$ around the points of $T$ are disjoint, which gives $\#T\le Cn^2h^{-2}\le n^3$.

(ii) We have $\alpha|u(x)|=s\delta|v(x)|\le\varepsilon'$, so $|u(x)|\le2\varepsilon'\le h^3$, and in the same way $|\nabla u(x)|\le2\varepsilon'\le h^2$. As $x$ is not $h$-degenerate, $m:=|M_u(x)|>\Lambda h$. In the coordinates of $\exp_x$ let $U(y)=u(\exp_xy)$ and $H_0=\partial^2U(0)$. Its eigenvalues are $-\frac{u(x)}2\pm m$, so $|H_0^{-1}|\le\frac{1.01}m$. Let $\Theta(y)=y-H_0^{-1}\partial U(y)$ on $\{|y|\le4\varepsilon'/m\}$. Since $|\partial^2U(y)-H_0|\le C\mathsf M|y|$, $\Theta$ has the Lipschitz constant $\frac{1.01}m\,C\mathsf M\frac{4\varepsilon'}m\le\frac1{10}$, because $\mathsf M\varepsilon'm^{-2}\le\varepsilon'h^{-2}\to0$; and $|\Theta(0)|\le\frac{1.01}m2\varepsilon'$. So $\Theta$ maps this disc to itself and has a fixed point $y$; $p=\exp_xy$ is a critical point of $u$ with $d(x,p)\le4\varepsilon'/m\le h/2$. On the segment from $x$ to $p$, $|\partial U|\le2\varepsilon'+1.1\,m\cdot\frac{4\varepsilon'}m\le7\varepsilon'$, so $|u(p)|\le2\varepsilon'+\frac{4\varepsilon'}m7\varepsilon'\le3\varepsilon'=\varepsilon_1$, and $p\in T$.

(iii) Let $G=F_s\circ\exp_p$ on $\{|y|\le2h\}$. By (5.1), $\|v\|_{C^4}\le\mathsf M$ and $\delta\mathsf M\le m/1000$,
$$|\partial^2G(y)-\operatorname{diag}(m,-m)|\le\frac m{50}.\tag{5.2}$$
So $|\partial G(y)-\partial G(y')|\ge\frac{49}{50}m|y-y'|$, and there is at most one critical point. As $|\partial G(0)|\le\varepsilon'$, the map $y\mapsto y-\operatorname{diag}(m,-m)^{-1}\partial G(y)$ is a contraction of $\{|y|\le2\varepsilon'/m\}$ into itself, so there is a critical point $y_s$ with $|y_s|\le2\varepsilon'/m$. By Taylor's formula $|G(y_s)-G(0)|\le\varepsilon'\frac{2\varepsilon'}m+\frac12\cdot1.02\,m\frac{4\varepsilon'^2}{m^2}\le\frac{10\varepsilon'^2}{\Lambda h}$. For $s=1$, $G(0)=\alpha u(p)+\delta v(p)$.

(iv) $|G(0)|\le\varepsilon_1+\varepsilon'$, $|\partial G(0)|\le\varepsilon'$, and $mh^2\ge\Lambda h^3$ is much larger than $\varepsilon_1$. So (5.2) gives, for $|y|=h$, $y=h(\cos\theta,\sin\theta)$,
$$\Big|\frac{G(y)}{mh^2/2}-\cos2\theta\Big|\le\frac1{20},\qquad\Big|\frac{\partial_\theta G}{mh^2}+\sin2\theta\Big|\le\frac1{20}.$$
At zeros $|\cos2\theta|\le\frac1{20}$, hence $|\sin2\theta|>0.99$ and $\partial_\theta G\ne0$. So there is exactly one zero near each of the four angles, and it depends continuously on $s$ by the implicit function theorem. $\partial_\theta G\ne0$ means transversality.

(v) By (ii), (iii) the only point of $D_p$ at which $F_s$ and $\nabla F_s$ can vanish simultaneously is the critical point, and $c_p(s)\ne0$. So $\{G=0\}\cap D_p$ is a compact one-dimensional manifold with boundary, its boundary consists of the four ends, and it is the union of two arcs and possibly of closed curves. A closed curve would bound a disc $\Omega'\subset D_p$ with $G=0$ on $\partial\Omega'$; then $G$ would have a local maximum or minimum in $\Omega'$, but by (5.2) $\partial^2G$ is indefinite everywhere. So there are only the two arcs. Let $c_p(s)>0$. By (5.2), $\partial_2^2G<0$ and $\{\partial_2G=0\}$ is a graph $y_2=g(y_1)$ with $|g'|\le\frac1{49}$ through $y_s$; so $|g|\le\frac h{20}$ on $|y_1|\le h$. The function $y_1\mapsto G(y_1,g(y_1))$ has the second derivative $\partial_1^2G-(\partial_1\partial_2G)^2/\partial_2^2G>0$ and the critical value $c_p(s)$ at the first coordinate of $y_s$. So $G\ge c_p(s)>0$ on the graph. The graph divides $D_p$ into two parts; the ends $1,2$ lie in the upper part and $3,4$ in the lower part. The arcs do not cross the graph. This gives the pairing $\{1,2\},\{3,4\}$. If $c_p(s)<0$, exchange the roles of $y_1$ and $y_2$. $\square$

We fix $C_\Lambda$ according to Lemmas 5.1 and 5.2.

**Lemma 5.3 ($N$ as a function of signs).** Let (A) hold and let $n$ be large. There is a function $\Psi_u:\{\pm1\}^T\to\{0,1,2,\dots\}$, which depends only on $u$, such that for every $v$ as in (A) and every $s\in[0,1]$ with $c_p(s)\ne0$ for all $p\in T$
$$N(F_s)=\Psi_u\big((\operatorname{sgn}c_p(s))_{p\in T}\big).$$
If two sign vectors differ in one place, the values of $\Psi_u$ differ by at most $1$. Moreover $0\le\Psi_u\le n^4$.

*Proof.* Let $O=\mathbb S\setminus\bigcup_{p\in T}\operatorname{int}D_p$ and $Z_s=\{F_s=0\}\cap O$. By Lemma 5.2(ii),(iv), for every $s\in[0,1]$ the function $F_s$ has no zero with $\nabla F_s=0$ in $O$, and $Z_s$ is transversal to $\partial O$. So $Z_s$ is a compact one-dimensional manifold whose boundary is the set of the ends of all discs. There is a smooth vector field $Y(s,x)$ on $[0,1]\times O$, tangent to $\partial O$ at $\partial O$, with $\partial_sF_s+Y\cdot\nabla F_s=0$ on a neighbourhood of $\{(s,x):x\in Z_s\}$: near points of $\partial D_p\cap Z_s$ take $Y$ tangential to $\partial D_p$ and its translates $\{d(\cdot,p)=\mathrm{const}\}$, at interior points take a multiple of $\nabla F_s$, and use a partition of unity in $(s,x)$; the condition on $Y$ is affine. The flow of $Y$ maps $Z_0$ diffeomorphically onto $Z_s$ and moves the ends continuously, so it maps the end $j$ of $D_p$ for $s=0$ to the end $j$ of $D_p$ for $s$. Let $\mathcal P_u$ be the pairing of the $4\,\#T$ ends given by the arcs of $Z_0$, and $c_u$ the number of closed components of $Z_0$. They depend only on $F_0=\alpha u$, and they are the same for all $Z_s$. By Lemma 5.2(v), $\{F_s=0\}$ is $Z_s$ together with the arcs in the discs, whose pairing depends only on the signs. So $N(F_s)=\Psi_u(\operatorname{sgn}c_p(s))$, where $\Psi_u(b)$ is $c_u$ plus the number of cycles of the graph that has the ends as vertices and the pairs of $\mathcal P_u$ and the pairs
$$\{1,2\},\{3,4\}\ \text{of}\ D_p\ \text{if}\ b_p=1,\qquad\{1,4\},\{2,3\}\ \text{of}\ D_p\ \text{if}\ b_p=-1\tag{5.3}$$
as edges. If one sign changes, two edges are removed and two edges with the same four end points are inserted. This changes the number of cycles by at most $1$. Finally, the closed components of $Z_0$ are components of $\{u=0\}$ that are smooth closed curves without critical points; their number is at most the number of nodal domains of $u$ minus $1$, so $c_u\le n^2$ by Courant's theorem, and the number of cycles is at most $4\,\#T\le4n^3$. $\square$

(For the last bound: the curves are disjoint smooth closed curves on the sphere, so they divide the sphere into $c_u+1$ domains, and each of these contains a nodal domain of $u$.)

*Private saddles.* Let (A) hold. If an arc of $Z_0$ joins two ends of the same disc $D_p$, we call $p\in T$ *private*. These two ends are neighbours on $\partial D_p$: the sign of $u$ alternates on the four parts of $\partial D_p$ between the ends, and is constant along each side of the arc; if one leaves $D_p$ at the end $i$ with $u>0$ on the right side and returns at the end $j$ with $u>0$ on the right side, then $i,j$ have different parity. So $\{i,j\}$ is one of the pairs in (5.3). For a private $p$ we fix such an arc $a_p$, and let $\beta_p\in\{\pm1\}$ be the sign for which $\{i,j\}$ is one of the two pairs in (5.3). Everything is symmetric under $x\mapsto-x$: $T=-T$, $D_{-p}=-D_p$, $c_{-p}(s)=\sigma c_p(s)$; $-p$ is private if $p$ is private, and we take $a_{-p}=-a_p$. Fix a Borel set $\mathbb S_+\subset\mathbb S$ that contains exactly one of the points $x,-x$ for every $x$, and let $T_+=T\cap\mathbb S_+$. A sign vector $b\in\{\pm1\}^T$ is called *symmetric* if $b_{-p}=\sigma b_p$ for all $p$; the vector $(\operatorname{sgn}c_p(s))_p$ is symmetric.

**Lemma 5.4.** Let $I\subset T_+$ be a set of private points. There is a function $\Psi_{u,I}$ of the signs $b_p$, $p\in T_+\setminus I$, such that for all symmetric $b$
$$\Psi_u(b)=\Psi_{u,I}\big((b_p)_{p\in T_+\setminus I}\big)+2\sum_{p\in I}\mathbf 1\{b_p=\beta_p\}.$$

*Proof.* Let $p\in I\cup(-I)$, let $a_p$ join the ends $i,j$ of $D_p$, and let $k,l$ be the other two ends. If $b_p=\beta_p$, then (5.3) contains $\{i,j\}$ and $\{k,l\}$: the arc $a_p$ and the edge $\{i,j\}$ form a cycle, and $k,l$ are joined by an edge. If $b_p\ne\beta_p$, then (5.3) contains two pairs that join $i$ and $j$ to $k$ and $l$; together with $a_p$ they form a path from $k$ to $l$. So in both cases the number of cycles does not change if we remove $D_p$, its edges and $a_p$, put one edge $\{k,l\}$ instead, and add $\mathbf 1\{b_p=\beta_p\}$. The arcs $a_p$ are different for different $p$, so this can be done for all $p\in I\cup(-I)$ at the same time. The remaining number of cycles depends only on the signs outside $I\cup(-I)$, that is, for symmetric $b$, on $(b_p)_{p\in T_+\setminus I}$. It remains to see that $b_{-p}=\beta_{-p}$ if and only if $b_p=\beta_p$. The two pairs in (5.3) for $b_p=1$ are those for which the two parts of $\partial D_p$ with $u>0$ can be joined in $D_p$ without crossing the arcs, and for $b_p=-1$ this holds for the two parts with $u<0$. The map $x\mapsto-x$ maps $\{u>0\}$ to $\{\sigma u>0\}$. So it maps the pairs of $D_p$ for the sign $b_p$ to the pairs of $D_{-p}$ for the sign $\sigma b_p=b_{-p}$, and it maps the ends of $a_p$ to the ends of $a_{-p}$. This gives the factor $2$. $\square$

**Lemma 5.5 (idealized signs).** Let (A) hold and $n$ be large. For $p\in T_+$ let
$$\theta_p=-\frac{\alpha u(p)}\delta,\qquad\hat b_p=\operatorname{sgn}(v(p)-\theta_p),\qquad\hat b_{-p}=\sigma\hat b_p,\qquad\eta_*=\frac{10\,\delta\mathsf M^2}{\Lambda h}.$$
If $c_p(1)\ne0$ for all $p\in T$ and $v(p)\ne\theta_p$ for all $p\in T_+$, then $|N(F_1)-\Psi_u(\hat b)|\le2\,\#\{p\in T_+:|v(p)-\theta_p|\le\eta_*\}$.

*Proof.* By Lemma 5.2(iii), $|c_p(1)-\delta(v(p)-\theta_p)|\le10\varepsilon'^2/(\Lambda h)=\delta\eta_*$. So $\operatorname{sgn}c_p(1)=\hat b_p$ if $|v(p)-\theta_p|>\eta_*$. The two sign vectors $(\operatorname{sgn}c_p(1))$ and $\hat b$ differ in at most $2\#\{\dots\}$ places; use Lemma 5.3. $\square$

---

## 6. Two lemmas on Gaussian vectors

**Lemma 6.1 (conditioning).** Let $\Gamma$ be a symmetric positive semidefinite $m\times m$ matrix with $\Gamma_{ii}=1$, $\mathcal E=\sum_{i\ne j}\Gamma_{ij}^2$, let $X\sim N(0,\Gamma)$, and let $\{1,\dots,m\}=I\sqcup J$. There are an orthogonal projection $Q$ in $\mathbb R^I$ with $\operatorname{tr}Q\le4\mathcal E$ and, on an extension of the probability space, random vectors $Y,G$ in $\mathbb R^I$ such that
$$X_I=Y+2^{-1/2}G,\qquad G\sim N(0,1-Q),\qquad G\text{ is independent of }(X_J,Y),\qquad\operatorname{Var}Y_i\le1 .$$

*Proof.* Let $B\subset\mathbb R^m$ be the span of the eigenvectors of $\Gamma$ with eigenvalue less than $\frac12$. The matrix $\Gamma-1$ has at least $\dim B$ eigenvalues less than $-\frac12$, so $\frac14\dim B\le\|\Gamma-1\|_{HS}^2=\mathcal E$. Moreover $\langle\Gamma z,z\rangle\ge\frac12|P_{B^\perp}z|^2=\frac12\operatorname{dist}(z,B)^2$. Let $S$ be the conditional covariance matrix of $X_I$ given $X_J$. For $z\in\mathbb R^I$
$$\langle Sz,z\rangle=\min_{w\in\mathbb R^J}\operatorname{Var}(z\cdot X_I+w\cdot X_J)=\min_{w\in\mathbb R^J}\langle\Gamma(z+w),z+w\rangle\ge\tfrac12\operatorname{dist}(z,B+\mathbb R^J)^2 .$$
The orthogonal complement of $B+\mathbb R^J$ is the set of all $z\in\mathbb R^I$ that are orthogonal to $P_IB$, where $P_I:\mathbb R^m\to\mathbb R^I$ is the coordinate projection. Let $Q$ be the orthogonal projection of $\mathbb R^I$ onto $P_IB$. Then $\operatorname{tr}Q\le\dim B\le4\mathcal E$ and $S\ge\frac12(1-Q)$. Now $X_I=\mathbb E[X_I|X_J]+\Xi$ with $\Xi\sim N(0,S)$ independent of $X_J$, and in law $\Xi=\Xi'+2^{-1/2}G$ with independent $\Xi'\sim N(0,S-\frac12(1-Q))$ and $G\sim N(0,1-Q)$. Put $Y=\mathbb E[X_I|X_J]+\Xi'$. Finally $1=\operatorname{Var}X_i=\operatorname{Var}Y_i+\frac12\operatorname{Var}G_i$. $\square$

**Lemma 6.2 (few linear constraints).** Let $b_*>0$. There is $c_2=c_2(b_*)>0$ such that the following holds. Let $I$ be a finite set, $Q$ an orthogonal projection in $\mathbb R^I$, $G\sim N(0,1-Q)$, $\epsilon_i\in\{\pm1\}$, $b_i\in\mathbb R$, and $I^*=\{i\in I:|b_i|\le b_*,\ Q_{ii}\le\frac12\}$. Then
$$\operatorname{Var}\Big(\sum_{i\in I}\epsilon_i\mathbf 1\{G_i>b_i\}\Big)\ge c_2\,\#I^*-2\operatorname{tr}Q .$$

*Proof.* Let $t=\operatorname{tr}Q$ and $v_i=1-Q_{ii}=\operatorname{Var}G_i$. If $v_i=0$, the $i$-th term is constant and may be omitted (such $i$ are not in $I^*$). For the other $i$ put $g_i=G_i/\sqrt{v_i}$, $b_i'=b_i/\sqrt{v_i}$; for $i\ne j$ let $r_{ij}=\mathbb E g_ig_j=-Q_{ij}/\sqrt{v_iv_j}$. Let $\mathbf 1\{g_i>b_i'\}=\sum_{k\ge0}a_k(b_i')\tilde H_k(g_i)$ be the expansion into normalized Hermite polynomials. We have $\mathbb E\tilde H_k(g_i)\tilde H_l(g_j)=\mathbf 1\{k=l\}r_{ij}^k$, $\sum_{k\ge1}a_k(b)^2=\Phi(b)\Phi(-b)\le\frac14$ and $a_1(b)=\phi(b)$, where $\phi,\Phi$ are the density and the distribution function of $N(0,1)$. Let $\psi_i=\sum_{k\ge2}a_k(b_i')\tilde H_k(g_i)$. Then
$$\operatorname{Var}\psi_i=\Phi(b_i')\Phi(-b_i')-\phi(b_i')^2,\qquad|\operatorname{Cov}(\psi_i,\mathbf 1\{g_j>b_j'\})|=\Big|\sum_{k\ge2}a_k(b_i')a_k(b_j')r_{ij}^k\Big|\le\tfrac14r_{ij}^2\quad(i\ne j),\tag{6.1}$$
and the same bound holds for $\operatorname{Cov}(\psi_i,\psi_j)$. For $i\in I^*$, $v_i\ge\frac12$ and $|b_i'|\le\sqrt2b_*$. Let $c_2=\min_{|b|\le\sqrt2b_*}(\Phi(b)\Phi(-b)-\phi(b)^2)$. It is positive, because $\Phi(b)\Phi(-b)-\phi(b)^2=\sum_{k\ge2}a_k(b)^2$ and $\mathbf 1\{g>b\}$ is not an affine function of $g$. Let $S$ be the sum in the lemma and $\Psi=\sum_{i\in I^*}\epsilon_i\psi_i$. Since $Q^2=Q$, $\sum_{j\ne i}Q_{ij}^2=Q_{ii}-Q_{ii}^2=Q_{ii}v_i$. Hence
$$\sum_{i,j\in I^*,\,i\ne j}r_{ij}^2\le4\sum_iQ_{ii}v_i\le4t,\qquad\sum_{i\in I^*,\,j\notin I^*}r_{ij}^2\le2\sum_j\frac{Q_{jj}v_j}{v_j}\le2t .$$
So $\operatorname{Var}\Psi\ge c_2\#I^*-t$. The part of $S$ with $i\in I^*$ has the covariance $\operatorname{Var}\Psi$ with $\Psi$, because $\Psi$ is its projection to the chaoses of order $\ge2$. So $\operatorname{Cov}(S,\Psi)\ge\operatorname{Var}\Psi-\frac14\cdot2t$. If $c_2\#I^*\le2t$, there is nothing to prove. Otherwise $\operatorname{Var}\Psi>t$, and by the Cauchy–Schwarz inequality
$$\operatorname{Var}S\ge\frac{\operatorname{Cov}(S,\Psi)^2}{\operatorname{Var}\Psi}\ge\frac{(\operatorname{Var}\Psi-t/2)^2}{\operatorname{Var}\Psi}\ge\operatorname{Var}\Psi-t\ge c_2\#I^*-2t .\qquad\square$$

---

## 7. Many private saddles

**Lemma 7.1 (model).** There are an absolute constant $\varrho_1\le20$, a function $u_0\in C^\infty(\mathbb R^2)$, which is a finite sum $\sum_j(a_j\cos\xi_j\cdot y+b_j\sin\xi_j\cdot y)$ with $|\xi_j|=1$, and a number $\tau_0>0$ such that:

(i) $u_0(0)=0$, $\nabla u_0(0)=0$, and $\nabla^2u_0(0)$ is non-degenerate and indefinite.

(ii) Let (A) hold, let $n$ be large, $p\in T$, and suppose that for some $\varsigma\in\{\pm1\}$ and some orthonormal basis of $T_p\mathbb S$
$$\|\varsigma\,u\circ\exp_p-u_0\|_{C^3(\{|y|\le\varrho_1\})}<\tau_0 .\tag{7.1}$$
Then $p$ is private.

(iii) If (7.1) holds for $p$ and $u$ (without (A)), $\nabla u(p)=0$ and $|u(p)|$ is smaller than an absolute constant $c_3$, then $u$ has no critical point $q\ne p$ in $B(p,\varrho_1)$ with $|u(q)|\le c_3$, and $|\det\nabla^2u(p)|\ge c_3$.

*Proof.* *Construction.* Let $w_0(y)=\cos y_2-\cos y_1$. Then $\nabla w_0=(\sin y_1,-\sin y_2)$ vanishes exactly on $\pi\mathbb Z^2$, and $w_0(\pi k)=(-1)^{k_2}-(-1)^{k_1}$ vanishes exactly on $\mathcal L=\{\pi k:k\in\mathbb Z^2,\ k_1+k_2\text{ even}\}$. As $w_0=2\sin\frac{y_1+y_2}2\sin\frac{y_1-y_2}2$, $\{w_0=0\}$ is the union of the lines $y_1\pm y_2\in2\pi\mathbb Z$. The square $\mathcal S=\{|y_1-\pi|+|y_2|<\pi\}$ is a component of $\{w_0>0\}$; its corners are $0$ and $\mathsf z_1=(\pi,\pi)$, $\mathsf z_2=(2\pi,0)$, $\mathsf z_3=(\pi,-\pi)$; all four belong to $\mathcal L$. Let $\varrho_1=10$ and $\mathcal L'=\mathcal L\cap\{0<|y|\le\varrho_1+1\}$. We claim that there is a finite sum $w$ of functions $\cos\xi\cdot y$, $\sin\xi\cdot y$, $|\xi|=1$, with
$$w(0)=0,\quad\nabla w(0)=0,\quad w(z)\ne0\ (z\in\mathcal L'),\quad w(\mathsf z_1),w(\mathsf z_2),w(\mathsf z_3)<0 .$$
It suffices that the linear map $w\mapsto(w(0),\nabla w(0),(w(z))_{z\in\mathcal L'})$ from the span of these functions is onto. Otherwise there is a non-trivial relation $c_0+i(c_1\xi_1+c_2\xi_2)+\sum_{z\in\mathcal L'}d_ze^{i\xi\cdot z}=0$ for all unit vectors $\xi=(\cos\zeta,\sin\zeta)$, with real coefficients, hence for all $\zeta\in\mathbb C$. Take $\zeta=\zeta_0+it$, $t\to+\infty$. Then $i\xi\cdot z=\frac{e^t}2\,ie^{-i\zeta_0}(z'+iz'')+O(e^{-t})$ for $z=(z',z'')$, with real part $\frac{e^t}2|z|\sin(\zeta_0-\arg z)+O(e^{-t})$. For all but finitely many $\zeta_0$ the numbers $|z|\sin(\zeta_0-\arg z)$, $z\in\mathcal L'\cup\{0\}$, are different. So the terms with $z\in\mathcal L'$ and the polynomial term (which is $O(e^t)$ and belongs to the rate $0$) have different double exponential rates, and it follows, beginning with the largest rate, that all $d_z=0$; then $c_0+i(c_1\xi_1+c_2\xi_2)=0$ on the unit circle gives $c_0=c_1=c_2=0$. This proves the claim.

Let $u_0=w_0+\tau w$ with a small $\tau>0$, fixed now. (i) holds because $\nabla^2w_0(0)=\operatorname{diag}(1,-1)$. For small $\tau$:

- (7.2) $u_0$ has no point $y\ne0$, $|y|\le\varrho_1$, with $u_0(y)=0$ and $\nabla u_0(y)=0$. In fact near $z\in\mathcal L'$ the only critical point of $u_0$ is $z+O(\tau)$, with the value $\tau w(z)+O(\tau^2)\ne0$, near $0$ it is $0$, and off neighbourhoods of the points of $\mathcal L$ the sum $|w_0|+|\nabla w_0|$ is bounded from below.
- (7.3) There is an arc $a_0$ of $\{u_0=0\}$ in $\{|y|\le7\}$ that starts at $0$ in a direction close to the angle $\frac\pi4$, returns to $0$ in a direction close to the angle $-\frac\pi4$, and has $\nabla u_0\ne0$ at all its points except $0$. In fact, off small discs around the corners the boundary of $\mathcal S$ is a regular part of $\{w_0=0\}$, and $\{u_0=0\}$ is close to it. In a small disc around the corner $\mathsf z_i$, $i=1,2,3$, $u_0$ has one critical point, a saddle with a negative value. By the argument of Lemma 5.2(v) the set $\{u_0=0\}$ consists there of two arcs, each of which bounds one of the two parts of $\{u_0>0\}$; so the two sides of $\mathcal S$ at $\mathsf z_i$ continue into each other. In a small disc around $0$ the set $\{u_0=0\}$ consists of two curves that cross at $0$ (Morse lemma). So, following the boundary of $\mathcal S$ from $0$ along its four sides, one obtains $a_0$.

*(iii) and preparation.* By (7.2) there is $r_0\in(0,\frac12)$ such that $|\partial^2u_0(y)-\partial^2u_0(0)|\le\frac1{1000}$ for $|y|\le2r_0$ and $|u_0|+|\nabla u_0|\ge c$ on $\{r_0\le|y|\le\varrho_1\}$. If $\tau_0$ is small, (7.1) implies $|u|+|\nabla u|\ge\frac c2$ on $B(p,\varrho_1)\setminus B(p,r_0)$, and in $B(p,r_0)$ the Hessian of $u\circ\exp_p$ is close to $\pm\partial^2u_0(0)$, so $p$ is the only critical point there. This proves (iii) with some $c_3>0$.

*(ii)* We may assume $\varsigma=1$; the statement is invariant under $u\mapsto-u$ (this exchanges the signs of all functions and does not change $\{F_s=0\}$, $T$, and the arcs of $Z_0$). Let $U=u\circ\exp_p$ in the basis of (7.1). We have $\partial U(0)=0$, $|U(0)|\le\varepsilon_1$. As in Lemma 5.2(iv), for every $r\in[h,r_0]$ the set $\{U=0\}\cap\{|y|=r\}$ consists of exactly four points, one near each of the four angles at which $\partial^2u_0(0)(y,y)=0$, and $\{U=0\}$ is transversal to the circle there; here one uses $\varepsilon_1\ll h^2\le r^2$ and that $\partial^2U$ is close to $\partial^2u_0(0)=\operatorname{diag}(1,-1)+O(\tau)$ on $|y|\le2r_0$. So $\{U=0\}\cap\{h\le|y|\le r_0\}$ consists of four arcs, which join the four ends of $D_p$ to the four points on $|y|=r_0$. By (iii) $D_q\cap B(p,\varrho_1-1)=\emptyset$ for all $q\in T$, $q\ne p$. On $\{r_0\le|y|\le\varrho_1\}$, $U$ is $C^1$-close to $u_0$, and the part of $a_0$ in $\{|y|\ge r_0\}$ is a compact regular arc of $\{u_0=0\}$, which joins the points of $|y|=r_0$ near the angles $\frac\pi4$ and $-\frac\pi4$ and is transversal to the circle there. If $\tau_0$ is small, then $\{U=0\}$ has in $\{r_0\le|y|\le8\}$ an arc close to it, and this set does not meet the discs $D_q$, $q\ne p$. Together with two of the four arcs in the annulus it is an arc of $Z_0$ that joins two ends of $D_p$. So $p$ is private. $\square$

**Lemma 7.2 (number of private saddles).** Let $f_1$ be a copy of $f$, and let $\mathcal I$ be the set of all $p\in\mathbb S$ with $\nabla f_1(p)=0$, $\alpha|f_1(p)|\le\delta$ and (7.1) for $u=f_1$. There is an absolute constant $c_4>0$ such that for every event $\mathcal B$ with $\mathbb P(\mathcal B^c)\le n^{-1/4}$ and all large $n$
$$\mathbb E\big[\#\mathcal I\,\mathbf 1_{\mathcal B}\big]\ge2c_4\,\delta n^2 .$$

*Proof.* *Lower bound for the mean.* Let $\mathcal X$ be the space of functions $C^3(\{y\in\mathbb R^2:|y|\le\varrho_1\})$, and let $\chi:\mathcal X\to[0,1]$ be continuous with $\chi(U)=1$ if $\|U-u_0\|_{C^3}\le\tau_0/2$ and $\chi(U)=0$ if $\|U-u_0\|_{C^3}\ge\tau_0$. Fix orthonormal frames of the tangent spaces that are smooth on each of finitely many pieces of $\mathbb S$. Then $\#\mathcal I\ge\sum_p\chi(f_1\circ\exp_p)$, where the sum is over all $p$ with $\nabla f_1(p)=0$ and $|f_1(p)|\le\delta$. By the Kac–Rice formula with marks (Azaïs–Wschebor, Theorem 6.4, where the mark may be a continuous bounded function of a second random function $Y^x$, here of the derivatives of order $\le3$ of $f_1\circ\exp_x$ on $\{|y|\le\varrho_1\}$) and isotropy
$$\mathbb E\#\mathcal I\ge4\pi\nu^2\int_{-\delta}^{\delta}\mathbb E\big[|\det\nabla^2f_1(x)|\,\chi(f_1\circ\exp_x)\,\big|\,f_1(x)=s,\nabla f_1(x)=0\big]\,p(s)\,ds,$$
where $x\in\mathbb S$ is fixed and $p(s)\ge c$ is the density of $(f_1,\nabla f_1)(x)$ at $(s,0)$. By the regression formula $f_1\circ\exp_x=f_1(x)k_0+\partial_1f_1(x)k_1+\partial_2f_1(x)k_2+g_n$ with deterministic functions $k_0,k_1,k_2$ that are bounded in $\mathcal X$ and a Gaussian function $g_n$ that is independent of $(f_1,\nabla f_1)(x)$. So under the condition $f_1\circ\exp_x$ has the law of $sk_0+g_n$. By Lemma 4.1(a) the covariance of $g_n$ converges with all derivatives, uniformly for $|y|,|y'|\le\varrho_1$, to the covariance of $g_\infty$, the corresponding function for the random plane wave $g$: $g_\infty=g-g(0)J_0(|y|)-\partial_1g(0)k_1^\infty-\partial_2g(0)k_2^\infty$. Hence $g_n\to g_\infty$ in law in $\mathcal X$, and also $sk_0+g_n\to g_\infty$ uniformly in $|s|\le\delta$, since $\delta\to0$. The function $u_0$ is in the support of the law of $g$ in $\mathcal X$: the Cameron–Martin space of $g$ consists of the functions $\int_{|\xi|=1}a(\xi)e^{i\xi\cdot y}d\xi$ with $a\in L^2$, $a(-\xi)=\overline{a(\xi)}$, and finite sums of plane waves are limits of such functions in $\mathcal X$. The law of $g_\infty$ is the image of the law of $g$ under the continuous linear map $U\mapsto U-U(0)J_0(|\cdot|)-\partial_1U(0)k_1^\infty-\partial_2U(0)k_2^\infty$, which maps $u_0$ to itself. So $\mathbb P(\|g_\infty-u_0\|_{C^3}<\tau_0/2)>0$. As $|\det\partial^2U(0)|\ge c_3$ if $\chi(U)>0$ and $U$ is as in Lemma 7.1(iii), the conditional mean is at least an absolute constant for large $n$ and $|s|\le\delta$. This gives $\mathbb E\#\mathcal I\ge4c_4\delta n^2$ with an absolute $c_4>0$.

*Bad events.* If $p\ne q$ are points of $\mathcal I$, then $d(p,q)\ge\varrho_1$ by Lemma 7.1(iii) for large $n$, and also $d(p,-q)\ge\varrho_1$ if $q\ne-p$, because $-q\in\mathcal I$. ($\mathcal I=-\mathcal I$, since (7.1) allows the sign $\varsigma$.) So by Lemma 4.5(a),(b) with $\varepsilon=2\delta$ and $w=1$
$$\mathbb E(\#\mathcal I)^2\le2\,\mathbb E\#\mathcal I+C\delta^2n^4\le C(\delta n^2)^2,$$
because $\delta n^2=c_1n/L\to\infty$. Hence $\mathbb E[\#\mathcal I\,\mathbf 1_{\mathcal B^c}]\le C\delta n^2n^{-1/8}\le2c_4\delta n^2$ for large $n$. $\square$

---

## 8. Proof of Theorem B

Let $f_1,f_2$ be independent copies of $f$. Then $f:=\alpha f_1+\delta f_2$ has the law of the field, and $\operatorname{Var}N(f)\ge\mathbb E\operatorname{Var}(N(f)\,|\,f_1)$. We apply Section 5 with $u=f_1$, $v=f_2$; so $T$, $T_+$, $\theta_p$, $\hat b$, $\Psi_{f_1}$ are defined. Let
$$\mathcal B_1=\{\|f_1\|_{C^4}\le\mathsf M,\ f_1\text{ has no }h\text{-degenerate point}\},\qquad\mathcal B_2=\{\|f_2\|_{C^4}\le\mathsf M\}.$$
$\mathcal B_1$ depends only on $f_1$, $\mathcal B_2$ only on $f_2$; $\mathbb P(\mathcal B_1^c)\le n^{-1/4}$, $\mathbb P(\mathcal B_2^c)\le n^{-20}$. (The objects of Section 5 that depend on $u$ only, that is $T$, $T_+$, $\Psi_u$, private points, are defined on $\mathcal B_1$: the condition on $v$ in (A) is not needed for them.) On $\mathcal B_1$ let $\hat N=\Psi_{f_1}(\hat b)$. All sets and functions below depend measurably on $(f_1,f_2)$, since they are determined by finitely many zeros of $\nabla f_1$ and by open conditions.

**Step 1 ($\hat N$ replaces $N$).** *For large $n$, $\mathbb E[(N(f)-\hat N)^2\mathbf 1_{\mathcal B_1}]\le Cn^{2/3}$.*

Almost surely $f$ has no zero with $\nabla f=0$ (Bulinskaya's lemma), so on $\mathcal B_1\cap\mathcal B_2$ all $c_p(1)\ne0$, and Lemma 5.5 gives $|N(f)-\hat N|\le2\mathcal Y$ with $\mathcal Y=\#\{p\in T_+:|f_2(p)-\theta_p|\le\eta_*\}$. On $\mathcal B_1\cap\mathcal B_2^c$, $|N(f)-\hat N|\le n^2+n^4$ (Courant's theorem and Lemma 5.3), and this event contributes at most $4n^8n^{-20}$. Given $f_1$, the variables $f_2(p)$ are standard Gaussian with correlations $K(p,q)$. So $\mathbb P(|f_2(p)-\theta_p|\le\eta_*\,|\,f_1)\le\eta_*$, and for $\bar d(p,q)\ge1$ the probability that this happens for $p$ and for $q$ is at most $C\eta_*^2$ by the last assertion of Lemma 4.4. On $\mathcal B_1$ all different $p,q\in T_+$ have $\bar d(p,q)\ge10h$, because $T=-T$. By Lemma 4.5 with $\varepsilon=\varepsilon_1$ ($\varepsilon_1^{1/3}\le h$)
$$\mathbb E[\mathcal Y^2\mathbf 1_{\mathcal B_1}]\le\eta_*\,C\varepsilon_1n^2+C\eta_*^2\,\varepsilon_1^2n^4+\eta_*\,C\varepsilon_1^2n^2h^{-3}.$$
For large $n$, $\eta_*=10\delta\mathsf M^2/(\Lambda h)\le n^{-1}h^{-1}=n^{-2/3-\kappa}$ and $\varepsilon_1\le n^{-1}$. So the three terms are at most $Cn^{1/3-\kappa}$, $Cn^{2/3-2\kappa}$ and $Cn^{1/3-4\kappa}$.

**Step 2 (conditional variance of $\hat N$).** *On $\mathcal B_1$ let $\mathcal I_+=\mathcal I\cap T_+$, with $\mathcal I$ from Lemma 7.2, and $\mathcal E=\sum_{p\ne q\in T_+}K(p,q)^2$. Then $\operatorname{Var}(\hat N\,|\,f_1)\ge3c_2\,\#\mathcal I_+-C_5\,\mathcal E$, with $c_2=c_2(3\sqrt2)$ from Lemma 6.2 and an absolute constant $C_5$.*

$\mathcal I\subset T$ because $|f_1(p)|\le\delta/\alpha\le\varepsilon_1$ for $p\in\mathcal I$, and all $p\in\mathcal I$ are private by Lemma 7.1(ii). We fix $f_1\in\mathcal B_1$ and work with the conditional law. Let $X_p=f_2(p)$, $p\in T_+$; so $X\sim N(0,\Gamma)$ with $\Gamma=(K(p,q))$, $\Gamma_{pp}=1$. Let $I=\mathcal I_+$, $J=T_+\setminus\mathcal I_+$, and take $Q,Y,G$ from Lemma 6.1; $\operatorname{tr}Q\le4\mathcal E$. By Lemma 5.4
$$\hat N=\Psi_{f_1,I}\big((\hat b_p)_{p\in J}\big)+2\sum_{p\in I}\mathbf 1\{\hat b_p=\beta_p\} .$$
For $p\in I$, $\hat b_p=1$ means $X_p>\theta_p$, that is, $G_p>b_p:=\sqrt2(\theta_p-Y_p)$; so $\mathbf 1\{\hat b_p=\beta_p\}=\mathrm{const}+\beta_p\mathbf 1\{G_p>b_p\}$ almost surely. Let $\mathcal G$ be the $\sigma$-algebra generated by $X_J$ and $Y$. The first term of $\hat N$ and the numbers $b_p$ are $\mathcal G$-measurable, and $G$ is independent of $\mathcal G$. By Lemma 6.2 with $b_*=3\sqrt2$
$$\operatorname{Var}(\hat N)\ge\mathbb E\operatorname{Var}(\hat N\,|\,\mathcal G)=4\,\mathbb E\operatorname{Var}\Big(\sum_{p\in I}\beta_p\mathbf 1\{G_p>b_p\}\,\Big|\,\mathcal G\Big)\ge4\big(c_2\,\mathbb E\#I^*-2\operatorname{tr}Q\big),$$
$I^*=\{p\in I:|b_p|\le3\sqrt2,\ Q_{pp}\le\frac12\}$. For $p\in I$, $|\theta_p|=\alpha|f_1(p)|/\delta\le1$; so $|b_p|\le3\sqrt2$ if $|Y_p|\le2$. By Chebyshev's inequality $\mathbb P(|Y_p|>2)\le\frac14$, and at most $2\operatorname{tr}Q$ of the numbers $Q_{pp}$ exceed $\frac12$. So $\mathbb E\#I^*\ge\frac34\#I-2\operatorname{tr}Q$, and the claim follows with $C_5=4(8c_2+8)$.

**Step 3 (the correlations).** *$\mathbb E[\mathcal E\,\mathbf 1_{\mathcal B_1}]\le C_6\,\varepsilon_1^2n^3+C\varepsilon_1^2n^2h^{-3}\le C_7\,c_1^2\,\dfrac nL+Cn^{1-3\kappa}$.*

By Lemma 4.5(b) with $w=K^2$ and Lemma 4.1(c) the pairs with $\bar d(p,q)\ge1$ contribute at most $C\varepsilon_1^2n^3$; the pairs with $10h\le\bar d(p,q)\le1$ contribute at most $C\varepsilon_1^2n^2h^{-3}$ by Lemma 4.5(c) and $K^2\le1$. Here $\varepsilon_1^2n^3=9c_1^2A^2n/L$, and $\varepsilon_1^2n^2h^{-3}\le h^{-3}=n^{1-3\kappa}$.

**Step 4 (conclusion).** For random variables $N,\hat N$ with finite second moments, $\operatorname{Var}(N|f_1)\ge\frac12\operatorname{Var}(\hat N|f_1)-\mathbb E[(N-\hat N)^2|f_1]$. By Steps 1–3, by Lemma 7.2 with $\mathcal B=\mathcal B_1$ and $\#\mathcal I_+=\frac12\#\mathcal I$,
$$\begin{aligned}\operatorname{Var}N(f)&\ge\mathbb E[\mathbf 1_{\mathcal B_1}\operatorname{Var}(N(f)|f_1)]\ge\tfrac32c_2\,\mathbb E[\#\mathcal I_+\mathbf 1_{\mathcal B_1}]-\tfrac12C_5\,\mathbb E[\mathcal E\mathbf 1_{\mathcal B_1}]-Cn^{2/3}\\&\ge\tfrac32c_2c_4c_1\frac nL-\tfrac12C_5C_7c_1^2\frac nL-Cn^{1-3\kappa}-Cn^{2/3} .\end{aligned}$$
The constants $c_2,c_4,C_5,C_7$ do not depend on $c_1$. Now fix $c_1=\min(1,\,c_2c_4/(C_5C_7))$. Then the first two terms are together at least $c_2c_4c_1\,n/L$, and the last two are $o(n/L)$. This proves Theorem B. The number of nodal domains is $N(f)+1$ almost surely. $\square$

*Order of the choices:* $A$ (Lemma 4.2); $C_\Lambda$ (Section 5); $\varrho_1,u_0,\tau_0,c_3$ (Lemma 7.1); $c_4$; $c_2=c_2(3\sqrt2)$; $C_5,C_7$; $c_1$; $n_0$.

---

## 9. Proof of Theorem B′ (the random plane wave)

The proof is the same with $\mathbb S$ replaced by $\mathbb R^2$, $n$ by $R$, and no antipodal symmetry. The boundary of the disc needs two additional conditions. We write out everything that changes. Let $B_r=\{|x|<r\}$, $L=\log R$, and define the parameters by (3.1) with $R$ in place of $n$. The coordinates $\exp_x$ are the translations $y\mapsto x+y$, $\bar d(x,y)=|x-y|$.

**9.1 The field.** *Lemma 4.1:* $|\partial^\gamma[J_0(|x-y|)]|\le C(1+|x-y|)^{-1/2}$ for $|\gamma|\le8$ (the bound for $J_0$ and interior elliptic estimates), and $\iint_{B_R\times B_R}J_0(|x-y|)^2dx\,dy\le CR^2\int_0^{2R}\frac{r\,dr}{1+r}\le CR^3$. *Lemma 4.2:* $\mathbb P(\|F\|_{C^4(B_{R+30})}>A\sqrt L)\le R^{-20}$, same proof. *Lemma 4.3* holds with $\sigma^2=\frac18$. *Lemma 4.4* holds for all $x\ne y$ with $\varrho=|x-y|$: in the proof $D_n$ is replaced by $D$, no limit is needed. *Lemma 4.5* holds for the critical points in $B_{R+30}$ with $R$ in place of $n$; in (a) one may restrict to a Borel set $E\subset B_{R+30}$, with the bound $C\varepsilon|E|$.

**9.2 The good event for $F_1$.** Let $F=\alpha F_1+\delta F_2$ with independent copies $F_1,F_2$. Let $\partial_t$ be the derivative with respect to arc length along the circle $\partial B_R$. Let $\mathcal B_1$ be the event that

(a) $\|F_1\|_{C^4(B_{R+30})}\le\mathsf M$; (b) $F_1$ has no $h$-degenerate point in $B_{R+2}$; (c) $F_1$ has no critical point $p$ with $|F_1(p)|\le\varepsilon_1$ and $\big||p|-R\big|\le2h$; (d) there is no $x\in\partial B_R$ with $|F_1(x)|\le2\varepsilon'$ and $|\partial_tF_1(x)|\le2\varepsilon'$.

**Lemma 9.1.** $\mathbb P(\mathcal B_1^c)\le C(\log R)^{-1/2}$ for large $R$.

*Proof.* (a) and (b) fail with probability at most $R^{-1/4}$ (proof of Lemma 5.1). The expected number of the points in (c) is at most $C\varepsilon_1Rh\le Ch$ by Lemma 4.5(a). For (d) let $\varphi(t)$, $0\le t\le2\pi R$, be $F_1$ on $\partial B_R$ as a function of arc length. For large $R$ the vector $(\varphi,\varphi',\varphi'')(t)$ is Gaussian with a density bounded by $C$: up to $O(1/R)$ it is $(F_1,\partial_1F_1,\partial_1^2F_1)$ at a point, in a suitable frame, and the covariance matrix of this vector has the determinant $\frac12(\frac38-\frac14)=\frac1{16}$. Let (a) hold and suppose $|\varphi(t_0)|,|\varphi'(t_0)|\le2\varepsilon'$. Put $h_1=R^{-1/4}$. *Case 1:* $|\varphi''(t_0)|\ge h_1$. As $|\varphi'''|\le C\mathsf M$, we have $|\varphi''|\ge h_1/2$ for $|t-t_0|\le ch_1/\mathsf M$, which is larger than $4\varepsilon'/h_1$ for large $R$. So $\varphi'$ has a zero $t_1$ with $|t_1-t_0|\le4\varepsilon'/h_1$, and $|\varphi(t_1)|\le2\varepsilon'+\frac{4\varepsilon'}{h_1}\cdot2\varepsilon'\le3\varepsilon'$ (between $t_0$ and $t_1$ the function $|\varphi'|$ is at most $2\varepsilon'$, because $\varphi'$ is monotone there). By the Kac–Rice formula for $\varphi'$ with the mark $\varphi$ the expected number of such zeros $t_1$ is at most $CR\varepsilon'=Cc_1AL^{-1/2}$. *Case 2:* $|\varphi''(t_0)|<h_1$. Then at a point $t$ of a net of $\partial B_R$ with spacing $h_1$ we have $|\varphi''(t)|\le C\mathsf Mh_1$, $|\varphi'(t)|\le C\mathsf Mh_1^2$, $|\varphi(t)|\le C\mathsf Mh_1^3$. At one point this has probability at most $C\mathsf M^3h_1^6$, and there are at most $CR/h_1$ points: together at most $C\mathsf M^3Rh_1^5=C\mathsf M^3R^{-1/4}$. $\square$

**9.3 Structure.** Let $u=F_1$ and $v=F_2$ satisfy (a) for $u$ and for $v$, and (b)–(d) for $u$. Let $T=\{p\in B_R:\nabla u(p)=0,|u(p)|\le\varepsilon_1\}$. By (c) the discs $D_p$, $p\in T$, are contained in $B_{R-h}$. Lemma 5.2(i),(iii)–(v) hold for $p\in T$ with the same proof. *Lemma 5.2(ii) for $x\in\overline{B_R}$:* the proof gives a critical point $p$ of $u$ with $|p-x|\le h/2$ and $|u(p)|\le\varepsilon_1$; so $|p|\le R+h/2$, by (c) $|p|<R-2h$, and $p\in T$. *On $\partial B_R$:* if $s\in[0,1]$, $x\in\partial B_R$ and $F_s(x)=0$, then $\partial_tF_s(x)\ne0$; otherwise $|u(x)|\le\delta|v(x)|/\alpha\le2\varepsilon'$ and $|\partial_tu(x)|\le2\varepsilon'$, which contradicts (d). So $\{F_s=0\}$ is transversal to $\partial B_R$ for all $s\in[0,1]$.

*Lemma 5.3.* Let $O=\overline{B_R}\setminus\bigcup_{p\in T}\operatorname{int}D_p$ and $Z_s=\{F_s=0\}\cap O$; this is a compact one-dimensional manifold with boundary in $\partial O=\partial B_R\cup\bigcup\partial D_p$, transversal to $\partial O$ for all $s$. The vector field $Y$ is chosen tangent to all circles in $\partial O$. As before $Z_0$ is mapped to $Z_s$. If $c_p(s)\ne0$ for all $p\in T$, then $F_s$ has no singular zero in $\overline{B_R}$, and the components of $\{F_s=0\}$ that are contained in $B_R$ are closed curves; they are the closed components of $Z_s$ and the cycles that are composed of arcs of $Z_s$ and arcs in the discs. (Paths that end on $\partial B_R$ are not counted.) So $N(R;F_s)=\Psi_u((\operatorname{sgn}c_p(s))_{p\in T})$, where $\Psi_u(b)$ is $c_u$ plus the number of cycles of the graph whose vertices are the ends and the points of $Z_0\cap\partial B_R$. The replacement of two edges by two other edges with the same end points changes the number of cycles by at most $1$, also if there are paths. *Bounds:* Let $\gamma$ be a smooth closed curve in $B_R$ that is a component of the zero set of a plane wave $u$, $\nabla u\ne0$ on $\gamma$. The nodal domain of $u$ that lies inside $\gamma$ and has $\gamma$ in its boundary has $\gamma$ as its outer boundary, so different curves have different such domains; the first Dirichlet eigenvalue of this domain is $1$, so its area is at least $\pi j_{0,1}^2$ by the Faber–Krahn inequality. Hence there are at most $CR^2$ such curves. This bounds $c_u$, and also $N(R;F)$ almost surely. As $\#T\le CR^2h^{-2}$, we get $0\le\Psi_u\le R^4$.

*Private points, Lemmas 5.4, 5.5.* Now $T_+=T$, all sign vectors are allowed, and there is no factor $2$: $\Psi_u(b)=\Psi_{u,I}((b_p)_{p\in T\setminus I})+\sum_{p\in I}\mathbf 1\{b_p=\beta_p\}$ and $|N(R;F_1)-\Psi_u(\hat b)|\le\#\{p\in T:|v(p)-\theta_p|\le\eta_*\}$. The proofs are the same without the parts on symmetry.

**9.4 Many private saddles.** Let $\mathcal I$ be the set of all $p\in B_{R-20}$ with $\nabla F_1(p)=0$, $\alpha|F_1(p)|\le\delta$ and (7.1) for $u=F_1$. Lemma 7.1 holds; the arc found in its proof lies in $B(p,8)\subset B_R$. In Lemma 7.2 the mean is computed directly from the plane wave: $\mathbb E\#\mathcal I\ge4c_4\delta R^2$, and $\mathbb E(\#\mathcal I)^2\le C(\delta R^2)^2$ for large $R$. For an event $\mathcal B$ with $\mathbb P(\mathcal B^c)\le CL^{-1/2}$ we get $\mathbb E[\#\mathcal I\mathbf 1_{\mathcal B^c}]\le C\delta R^2L^{-1/4}$, so $\mathbb E[\#\mathcal I\mathbf 1_{\mathcal B}]\ge2c_4\delta R^2$ for large $R$.

**9.5 Conclusion.** Let $\mathcal B_2=\{\|F_2\|_{C^4(B_{R+30})}\le\mathsf M\}$. Steps 1–4 of Section 8 are repeated with $n$ replaced by $R$. *Step 1:* on $\mathcal B_1\cap\mathcal B_2$ Lemma 5.5 applies; on $\mathcal B_1\cap\mathcal B_2^c$ the difference is at most $CR^2+R^4$, and $\mathbb P(\mathcal B_2^c)\le R^{-20}$. So $\mathbb E[(N(R;F)-\hat N)^2\mathbf 1_{\mathcal B_1}]\le CR^{2/3}$. *Step 2:* with $I=\mathcal I$, $\Gamma=(J_0(|p-q|))_{p,q\in T}$ and $\mathcal E=\sum_{p\ne q\in T}J_0(|p-q|)^2$ one gets $\operatorname{Var}(\hat N|F_1)\ge\mathbb E\operatorname{Var}(\sum_{p\in I}\beta_p\mathbf 1\{G_p>b_p\}\,|\,\mathcal G)\ge\frac34c_2\#\mathcal I-C\mathcal E$. *Step 3:* $\mathbb E[\mathcal E\mathbf 1_{\mathcal B_1}]\le C\varepsilon_1^2R^3+C\varepsilon_1^2R^2h^{-3}\le Cc_1^2\frac RL+CR^{1-3\kappa}$. *Step 4:* $\operatorname{Var}N(R;F)\ge(c\,c_1-Cc_1^2)\frac RL-CR^{1-3\kappa}-CR^{2/3}$, with $c,C$ independent of $c_1$. Choose $c_1$ small, then $R$ large. $\square$

---

## 10. Why the method stops at order $n$ (explanation, no claim)

Let $\delta$ be larger, so that there are $k\gg n$ near-critical saddles. The space $\mathcal H_n$ of spherical harmonics of degree $n$ has the dimension $2n+1$. So the values of $f_2$ at the non-private saddles determine $f_2$, and nothing is left for the private ones. If one conditions on the *signs* of $f_2(p)-\theta_p$ at the non-private saddles only, then $f_2$ is confined to a cell of an arrangement of about $k$ hyperplanes in $\mathbb R^{2n+1}$; in the direction of one private value $f_2(p)$ such a cell has a typical width of order $n/k$, so about $k\cdot n/k=n$ private signs remain undecided. In both versions one obtains at most the order $n$.

To go further one has to use information on the function $\Psi_{u,I}$ of the other signs, that is, on the components of $\{f=0\}$ that are not local. The scenario that has to be excluded is a compensation: a change of the private sum by some amount could go along, through the common values of $f_2$, with the opposite change of $\Psi_{u,I}$. In terms of the chaos expansion this is the question whether $\operatorname{Cov}(N(f),\Xi)$ can be bounded from below for suitable local functionals $\Xi$ of $f$; the local part of $N$ gives a contribution of the expected order, and for the contribution of large components I know no upper bound better than the trivial one. This is the same difficulty as in Corollary 3 of `constructor_A.md`.

The factor $1/\log n$ comes from the requirement that all signs at saddles with $|f_1(p)|\ge\varepsilon_1$ are constant with high probability, that is, from $\|f_2\|_\infty\asymp\sqrt{\log n}$: the sum of the squared correlations over all saddles with $|f_1(p)|\le\varepsilon_1$ has the mean $\asymp(\varepsilon_1n^2)^2/n$, and this has to be smaller than the number $\delta n^2$ of useful saddles.

## 11. Sanity checks and edge cases

1. *Upper bounds and numerics.* $n/\log n$ is far below the known upper bounds ($n^{10/3+\gamma}$ on the sheet N096) and below the numerical values $\operatorname{Var}N/n^2\approx0.12$ for $n\le160$. No contradiction.
2. *Small $n$.* For $n=1,2$ the variance is $0$; the theorem is for $n\ge n_0$.
3. *A field for which the count is rigid.* The proof uses that private saddles exist with positive density; for a field with nodal lines without closed loops (two plane waves) Lemma 7.1 fails, as it must.
4. *Where independence is used.* Only $f_1$, $f_2$ are independent; the values $f_2(p)$ are not. If all $f_2(p)$ were equal, then $\mathcal E\asymp(\#T)^2$ and the bound in Step 2 would be empty, as it must be.
5. *Lemma 6.2 numerically* (`/tmp`, $m=60$, $\operatorname{tr}Q=1,\dots,15$, equal and very unequal $Q_{ii}$, $|b_i|\le1$, 600 choices of signs adapted to the range of $Q$): the smallest variance found is $6.6$, while the terms $\sum_i(\Phi(b_i)\Phi(-b_i)-\phi(b_i)^2)$ add up to $5.2$. So the bound is not violated and the loss $2\operatorname{tr}Q$ is generous.
6. *Lemma 4.4 numerically:* for the plane wave $\det\Sigma/\min(\varrho,1)^{10}$ is between $6.6\cdot10^{-7}$ and $5.4\cdot10^{-2}$ for $\varrho\in[0.15,20]$, and it tends to $\approx8.5\cdot10^{-7}$ as $\varrho\to0$.
7. *The exponent $\kappa$.* Needed: $n^2h^7\Lambda^5\to0$ (good event), i.e. $h\ll n^{-2/7}$, and $\varepsilon_1^2n^2h^{-3}\ll n/\log n$, i.e. $h\gg n^{-1/3}$; and $\varepsilon'\ll h^3$. Since $\frac27<\frac13$, there is room. 

## 12. Match with the sheets, and what stays open

- **N096.** Verbatim: "$n^\sigma\lesssim\operatorname{Var}[N(f_n)]\lesssim n^{4-\sigma}$ with some $\sigma>0$"; goal (b) of the sheet: "$\operatorname{Var}N(f_n)\gtrsim n^\sigma$ with an explicit, larger $\sigma$". *Reached* for every $\sigma<1$ (with $n/\log n$). *Open:* the conjecture $n^{2+o(1)}$; any exponent larger than $1$.
- **N088.** Theorem B is a lower bound only; the asymptotics $\operatorname{Var}N(f_n)\sim bn^2$ and the Gaussian limit stay open.
- **N225, Q2.** "Find the asymptotics of the variance of $N(R;F)$": for the random plane wave Theorem B′ gives the lower bound $cR/\log R$ at the nodal level, where only $R^\eta$ with an unquantified small $\eta>0$ was available. The order of the variance stays open (between $R/\log R$ and $R^{10/3+\gamma}$).

## 13. Novelty and credit

*Known.* F. Nazarov and M. Sodin (J. Math. Phys. 61 (2020), 123302; arXiv:2006.07730) proved $\operatorname{Var}N\ge n^\sigma$ with an unquantified $\sigma>0$. The first half of the present proof is their strategy: the resampling $f=\sqrt{1-\delta^2}f_1+\delta f_2$, the absence of degenerate near-critical points (their Section 7, here Lemma 5.1), the fact that the topology is determined by the signs of $f$ at the near-critical points of $f_1$ (their Section 6, here Lemmas 5.2, 5.3), and two-point estimates for these points (their Section 8, here Lemmas 4.4, 4.5). I wrote the proofs independently and adapted them to a much larger number of points. From there on the two proofs differ. They choose $\delta$ so small that the near-critical points are $L^{1-C\varepsilon}$-separated and have a number $L^{c\varepsilon}$ ($L$ the radius), replace the values of $f_2$ there by independent variables, and find good cycles in the resulting graph.
*New as far as I can tell:* (1) private saddles that are produced by a local construction with a positive density and for which the count is exactly additive (Lemmas 5.4, 7.1, 7.2); (2) the conditioning on all other signs through the exact values $f_2(p)$, controlled by the Hilbert–Schmidt norm of the correlation matrix (Lemma 6.1), together with the chaos of order $\ge2$ of the private sum (Lemma 6.2), which makes well-separated points unnecessary; (3) Theorems B and B′.
*Searches (21 December 2026):* web and arXiv searches for lower bounds of the variance of the number of nodal components (random plane wave, spherical harmonics, zero level), works citing Nazarov–Sodin 2020 and Beliaev–McAuley–Muirhead 2022 and 2025. The 2025 paper of Beliaev, McAuley and Muirhead (Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745, Section 1) describes the lower bound at level $0$ for the random plane wave as "$cR^\eta$ … The exponent $\eta>0$ was not quantified but is small". No explicit exponent was found.

## 14. Steps an auditor should attack hardest

1. Lemma 5.2(ii) and Lemma 5.3: all changes of topology between $\alpha f_1$ and $f$ happen in the discs $D_p$; the outer pairing does not depend on $f_2$.
2. Lemma 5.4: exact additivity for all private saddles simultaneously, with two saddles $\pm p$.
3. Lemma 6.1: the monotonicity of the Schur complement and the identification of $(B+\mathbb R^J)^\perp$.
4. Lemma 6.2: the terms with $j\notin I^*$, where $v_j$ may be very small.
5. Section 8, Step 2: that conditioning on $(X_J,Y)$ leaves $G$ with the covariance $1-Q$, and that $I$, $J$, $\beta_p$, $\theta_p$ depend only on $f_1$.
6. Lemma 4.4 for $\varrho\to0$ and the bound for the conditional Hessians when $\varrho\ge\varepsilon^{1/3}$; Lemma 4.5(c).
7. The order of the constants: $c_4,C_7$ must not depend on $c_1$.
8. Section 9: conditions (c) and (d) at the boundary, where the bad event has only the probability $O((\log R)^{-1/2})$.

## 15. Proposed sheet text (LaTeX)

For N096 (N088 and N225 with the obvious changes):

```latex
\textbf{Theorem (lower bound).} There are $c>0$ and $n_0$ such that $\operatorname{Var}N(f_n)\ge c\,n/\log n$ for all $n\ge n_0$. So goal (b)
holds with every $\sigma<1$. For the random plane wave $F$ and the number $N(R;F)$ of components of $\{F=0\}$ in the disc of radius $R$,
$\operatorname{Var}N(R;F)\ge cR/\log R$ for $R\ge R_0$. The constants are not effective.

\emph{Proof in brief.} Write $f_n=\alpha f_1+\delta f_2$ with independent copies and $\delta=c_1/(n\log n)$. Given $f_1$, with high probability the
nodal set changes its topology only at saddles $p$ of $f_1$ with $|f_1(p)|\le C\delta\sqrt{\log n}$, according to the sign of
$\alpha f_1(p)+\delta f_2(p)$. By a local construction and the Kac--Rice formula there are on average at least $c\,\delta n^2$ saddles with
$|f_1(p)|\le\delta$ at which one of the two resolutions cuts off a small loop; these signs enter $N$ additively. Condition on the values of $f_2$ at
all other near-critical saddles. The correlations $P_n(p\cdot q)$ of these values have a sum of squares with mean
$O(\delta^2n^4\log n/n)$, which is a small multiple of $\delta n^2$. By linear algebra the conditioning therefore costs only a small multiple of
$\delta n^2$ degrees of freedom, and the part of the additive signs in the Wiener chaoses of order at least $2$ still has a conditional variance of
order $\delta n^2=c_1n/\log n$. Nothing about the large components is used. The method cannot give more than order $n$, the dimension of the space of
spherical harmonics of degree $n$.

\emph{Credit.} The resampling and the reduction to signs at near-critical saddles go back to Nazarov and Sodin \cite{NS20}, who obtain $n^\sigma$ with
an unquantified $\sigma>0$. The additive (private) saddles and the conditioning argument are new as far as we can tell.
```

## Errata after the audit

Added on 22 December 2026, 01:47 PT, when parts B and C were recorded. The text above is unchanged (md5 6299a3b94f34f7e184f2835462605bd4). No theorem, lemma or proof is affected. F1–F6 are the fixes of `audit_hostile_B.md`.

1. (F1; Section 13, item (1) of "New as far as I can tell", and "Credit" in Section 15.) The additive term at a saddle where an arc of the nodal set returns to itself is due to Nazarov and Sodin (J. Math. Phys. 61 (2020), 123302, §§12.6–12.8, "good marked cycles"); the factor 2 for antipodal pairs is their §14.3.3. New as far as we can tell are the local construction, which gives such saddles with a positive density among the near-critical ones, the conditioning on the exact values at all other saddles (Lemmas 6.1 and 6.2), and the explicit exponent.
2. (F2; Sections 12 and 15.) Goal (b) of the sheet N096 is reached for the spherical harmonics only. The sheet asks it also for the regular ensembles of Nazarov and Sodin; these are not treated.
3. (F3; Section 12.) "any exponent larger than $1$" is to be replaced by "any exponent $\sigma\ge1$".
4. (F4, F5; Section 15.) "The constants are not effective" → "no values of the constants are given". The topology is determined by the sign of the critical value, which is $\alpha f_1(p)+\delta f_2(p)$ up to a negligible error. "The method cannot give more than order $n$" → "the method seems to be limited to the order $n$" (Section 10 is a heuristic). The text of Section 15 is replaced by the text on the sheets N096 and N225.
5. Cosmetic: $\|\cdot\|_{C^k}$ is a supremum of components, so $|\nabla v|\le\sqrt2\,\mathsf M$; in the proof of Lemma 5.2(iii) $|\partial G(0)|\le\sqrt2\,\varepsilon'$. All stated bounds stay true.
6. Remark (from `blind_reconstruction_B.md`, Lemma 6): the second and third Hermite coefficients of the indicator functions give a much better constant than $c_2(3\sqrt2)$ in Lemma 6.2.

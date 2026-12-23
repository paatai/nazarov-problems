Curated by Paata Ivanisvili

# The last case $\mathbb R^5$: a reduction to one inequality for two angles

Problem id: N110. Note of Constructor A, 22 December 2026, 13:15–13:53 PT. It continues `constructor_A.md` ([A]) to `constructor_A5.md` ([A5]), which are not changed.

**Status: PARTIAL.** After [A3], [A4], [A5] the only symmetry class of cohomogeneity one that is open is $SO(3)$ acting on the space $\mathbb R^5$ of real traceless symmetric $3\times3$ matrices, and there only bodies far from the ball. This note does **not** settle it. It contains
* a reduction [proved]: if the explicit inequality (I) below holds for all pairs of angles $y,y'\in[-\frac\pi6,\frac\pi6]$, then every $SO(3)$-invariant convex body in $\mathbb R^5$ with $P_K$ and $M_K$ constant is a ball, without any closeness or smoothness assumption (Theorem 34);
* strong numerical evidence for (I): the quotient of its two sides is at most $0.84$ on a grid [numerical, no error bounds].

So a certified evaluation of (I), a function of two real variables given by three-dimensional integrals of elementary functions, would complete the classification: *a convex body with $P_K$ and $M_K$ constant whose symmetry group has an orbit of codimension at most one in the sphere is a ball.*

## 1. Why the method of [A3]–[A5] does not work here

For $m=2,4,8$ the linear relation of [A] contains only derivatives at the orbit of $q$, and the sections near $q$ are explicit. For $m=1$ it is
$$c_2-c_1=\int_0^1\frac{(M_K-A_K)(u_s)}{s^2}\,ds ,\qquad F(u_s)=s,\tag{1.1}$$
so an upper bound for $M_K-A_K$ in all directions is needed. If one writes $\mathrm{vol}_4(K\cap(u^\perp+tu))$ as an integral over slices $\{\eta=\text{const}\}$ as in [A4, (1.1)], the second derivative in $t$ of the contribution of one slice has no fixed sign when $u$ is not near $q$ (for example, it is positive for $s=\frac12$, $\eta=-0.8\sqrt z$; `code_A6/slices.py` [numerical]). So a comparison slice by slice is impossible. The new idea is a comparison *orbit by orbit*. The positivity of the kernel $s^{-2}$ in (1.1) is essential; so this works for $m=1$ and not for $m=4,8$.

## 2. The formula orbit by orbit

$G=SO(3)$, $dg$ is the normalized Haar measure, $x(y)=\cos y\,q+\sin y\,q'$; $|y|\le\frac\pi6$ describes the unit vectors of the closed chamber. For unit vectors $x,N$ of the closed chamber, $u\in S^4$ and $\tau\in\mathbb R$ let
$$p(x,N;u)=\int_G|\langle N,g\cdot u\rangle|\,1_{\{\langle x,g\cdot u\rangle\langle N,g\cdot u\rangle<0\}}\,dg\ \ge0,$$
$$m(x,N;u,\tau)=-\int_G\langle N,g\cdot u\rangle1_{\{0<\langle x,g\cdot u\rangle<\tau\}}dg\ \ (\tau\ge0),\qquad m(x,N;u,\tau)=\int_G\langle N,g\cdot u\rangle1_{\{\tau<\langle x,g\cdot u\rangle<0\}}dg\ \ (\tau<0).$$

**Lemma 32.** Let $K$ be an invariant convex body, $A(u,t)=\mathrm{vol}_4(K\cap(u^\perp+tu))$. For $\mathcal H^4$-almost all $x\in\partial K$ let $N$ be the outer normal; choose $x$ on its orbit so that $x$ and $N$ are in the closed chamber ([A3, Lemma 15]). Then for all $u\in S^4$ and all $t$ with $K\cap(u^\perp+tu)\ne\emptyset$
$$(P_K-A_K)(u)=\int_{\partial K}p\Big(\frac x{|x|},N;u\Big)d\mathcal H^4,\qquad A(u,t)-A(u,0)=\int_{\partial K}m\Big(\frac x{|x|},N;u,\frac t{|x|}\Big)d\mathcal H^4 .$$

*Proof.* $P_K(u)=\frac12\int_{\partial K}|\langle N,u\rangle|$ and, by the divergence theorem in the two halves of $K$, $A_K(u)=\frac12\int_{\partial K}\operatorname{sgn}\langle x,u\rangle\langle N,u\rangle$. The difference is $\int_{\partial K}|\langle N,u\rangle|1_{\{\langle x,u\rangle\langle N,u\rangle<0\}}d\mathcal H^4$. For $t>0$ the divergence theorem for the constant field $u$ in $K\cap\{0<\langle\cdot,u\rangle<t\}$ gives $A(u,t)-A(u,0)=-\int_{\partial K\cap\{0<\langle x,u\rangle<t\}}\langle N,u\rangle d\mathcal H^4$ (at the end of the support interval by continuity), and similarly for $t<0$. $\partial K$ and $\mathcal H^4$ are invariant and $N(g\cdot x)=g\cdot N(x)$. So $u$ can be replaced by $g\cdot u$, and we average over $g\in G$. $\square$

## 3. A weight with nonpositive mass

If one estimates $\max_t\int m\,d\mathcal H^4$ by $\int\sup_\tau m\,d\mathcal H^4$, too much is lost for $x$ within about $3$ degrees of the walls. This is repaired by a weight. Let $\kappa=\frac\pi6-|y|$ (in radians), $\kappa_0=4^\circ=\frac\pi{45}$ and
$$k(y)=\frac{0.04}\kappa,\ \tau_0(y)=\tfrac12\quad\text{if }\kappa<\kappa_0;\qquad k(y)=-0.1,\ \tau_0(y)=1\quad\text{if }\kappa\ge\kappa_0 .$$

**Lemma 33.** Let $K$ be an invariant convex body and $y(x)$ the angle of $x\in\partial K$ in the chamber. Then $\int_{\partial K}k(y(x))|x|^{-2}d\mathcal H^4\le0$, and $\max_{\partial K}|x|\le2\min_{\partial K}|x|$.

*Proof.* Let $r(y)$, $|y|\le\frac\pi6$, be the arc $\partial K\cap\overline{D^+}$ in polar coordinates, and $\alpha=y'-y$ the angle from $x$ to $N$. As $|y'|\le\frac\pi6$, $\alpha\in[-\frac\pi6-y,\frac\pi6-y]$; and $(\ln r)'=-\tan\alpha$, $ds=\frac{r\,dy}{\cos\alpha}$. So
$$-\tan(\tfrac\pi6-y)\le(\ln r)'\le\tan(\tfrac\pi6+y).\tag{3.1}$$
Integration of (3.1) gives the second claim ($\ln\frac1{\cos60^\circ}=\ln2$). By Weyl's formula ($d\mathcal H^4=C_Wr^3\cos3y\,ds$) the integral is $C_W\int k(y)\cos3y\,\frac{r^2}{\cos\alpha}dy$. Let $b_1=r(-26^\circ)\cos56^\circ$, $b_2=r(26^\circ)\cos56^\circ$. By (3.1) $r(y)\le\frac{b_1}{\cos(30^\circ-y)}$ for $y\le-26^\circ$ and $r(y)\ge\frac{b_1}{\cos(30^\circ-y)}$ for $y\ge-26^\circ$.
On $[-30^\circ,-26^\circ]$ we have $k\cos3y=0.04\frac{\sin3\kappa}\kappa\le0.12$ and $\cos\alpha\ge\cos(30^\circ-y)$; the contribution is at most $0.12\,b_1^2\Sigma$, $\Sigma=\int_{56^\circ}^{60^\circ}\frac{d\theta}{\cos^3\theta}<0.4724$. On $[-26^\circ,0]$ the contribution is at most $-0.1\,b_1^2J$, $J=\int_0^{26^\circ}\frac{\cos3y}{\cos^2(30^\circ+y)}dy>0.5937$. As $0.12\cdot0.4724<0.0567<0.0593<0.1\cdot0.5937$, the sum is $\le0$. The same holds on $[0,30^\circ]$ with $b_2$. $\square$

## 4. The reduction

For $y,y'\in[-\frac\pi6,\frac\pi6]$ let
$$S(y,y')=\int_0^1\frac1{s^2}\,\sup_{\tau\in\mathbb R}\Big[m\big(x(y),x(y');u_s,\tau\big)-\tfrac12k(y)\min\big(\tau^2,\tau_0(y)^2\big)\Big]ds .$$
The supremum is $\ge0$ ($\tau=0$).

> **Inequality (I).** $S(y,y')\le p(x(y),x(y');q)$ for all $y,y'\in[-\frac\pi6,\frac\pi6]$, with equality only for $y=y'$ (then both sides are $0$).

> **Theorem 34 (reduction).** If (I) holds, then every $SO(3)$-invariant convex body $K\subset\mathbb R^5$ with $P_K$ and $M_K$ constant is a ball.

*Proof.* Let $P_K\equiv c_2$, $M_K\equiv c_1$, $t_0=\min_{\partial K}|x|$, $\psi(t)=\min(t^2,t_0^2)$. Fix $s$, and let $t$ be a point where $A(u_s,\cdot)$ is maximal. By Lemma 32 and Lemma 33
$$(M_K-A_K)(u_s)=\int_{\partial K}m\Big(\frac x{|x|},N;u_s,\frac t{|x|}\Big)d\mathcal H^4\le\int_{\partial K}\Big[m\Big(\frac x{|x|},N;u_s,\frac t{|x|}\Big)-\frac{k(y)}2\,\frac{\psi(t)}{|x|^2}\Big]d\mathcal H^4 .$$
Let $\tau=\frac t{|x|}$. Then $\frac{\psi(t)}{|x|^2}=\min(\tau^2,\frac{t_0^2}{|x|^2})$ and $\frac12\le\frac{t_0}{|x|}\le1$. So $-\frac k2\frac{\psi(t)}{|x|^2}\le-\frac k2\min(\tau^2,\tau_0(y)^2)$, both for $k>0$ and for $k<0$, and the integrand is at most the supremum in the definition of $S$. We multiply by $s^{-2}$ and integrate. By (1.1) (Theorem 2 of [A]; Lemma 8 of [A2] for bodies without smoothness), Tonelli's theorem, (I) and Lemma 32
$$c_2-c_1\le\int_{\partial K}S(y,y')\,d\mathcal H^4\le\int_{\partial K}p\Big(\frac x{|x|},N;q\Big)d\mathcal H^4=(P_K-A_K)(q)=c_2-c_1 .$$
The last equality holds because the largest section orthogonal to $q$ is central. So there is equality in (I) for almost every $x\in\partial K$, that is, $y=y'$ and $N=\frac x{|x|}$. Hence $|x|$ is constant on $\partial K$. $\square$

## 5. Explicit form of the two sides

Let $v$ be uniformly distributed on $S^2$ (the row of $g$ that belongs to the middle eigenvalue of $u$), $\ell_v(x)=\langle v,xv\rangle$, and $B_v(x)\in\mathbb R^2$ the traceless part of the compression of $x$ to $v^\perp$, normalized so that $|B_v(x)|$ is the difference of its eigenvalues. For diagonal $x,N$: $\ell_v(x)=\sum v_i^2x_i$ and $\langle B_v(x),B_v(N)\rangle=2\langle x,N\rangle-4\sum v_i^2x_iN_i+\ell_v(x)\ell_v(N)$. Then
$$p(x,N;q)=\frac1{\sqrt2\,\pi}\,\mathbb E_v\Big[|B_v(N)|-\frac{\langle B_v(N),B_v(x)\rangle}{|B_v(x)|}\Big].$$
For $u=u_\varepsilon$ with the middle eigenvalue $u_2=\frac{2\sin\varepsilon}{\sqrt6}$ let $a=\frac32u_2\ell_v(x)$, $b=\frac32u_2\ell_v(N)$, $R=\frac{\cos\varepsilon}{\sqrt2}|B_v(x)|$, $C=\frac{\langle B_v(N),B_v(x)\rangle}{|B_v(x)|^2}$. Given $v$, $\langle x,g\cdot u\rangle=a+R\cos\chi$ with a uniform angle $\chi$, and the conditional mean of $\langle N,g\cdot u\rangle$ given $\langle x,g\cdot u\rangle=a+h$ is $b+Ch$. So
$$m(x,N;u,\tau)=-\frac1\pi\,\mathbb E_v\Big[b\arcsin\frac hR-C\sqrt{R^2-h^2}\Big]_{h=h_0}^{h=h_1},$$
where $h_0,h_1$ are the numbers $-a$, $\tau-a$, truncated to $[-R,R]$.

## 6. Numerical evidence (no error bounds)

1. *The inequality (I).* `code_A6/two_angle.py` computes $S/p$ for $15$ values of $y$ (from $0.1^\circ$ to $30^\circ$ distance from the wall; the other half follows by symmetry) and up to $12$ values of $y'-y$. The largest value is $0.832$, at $4.1^\circ$ from the wall, where $k$ jumps to $-0.1$. At all distances $\le3.9^\circ$ it is at most $0.73$, and at all distances $\ge7^\circ$ at most $0.72$. It stays bounded away from $1$ both for $y'\to y$ (computed down to $|y'-y|=2^\circ$) and for $y$ close to the wall. Comparison of three resolutions: the error of the quadrature is up to about $0.1$ within $1^\circ$ of the wall and about $0.04$ elsewhere.
2. *Bodies.* `code_A6/constant_brightness.py`: for invariant bodies of constant brightness with the surface area density $1+\lambda f(F)$, $f$ odd, $|\lambda f|\le1$, the quotient of $\int_0^1(M_K-A_K)s^{-2}ds$ and $(P_K-A_K)(q)$, which has to be $1$ for a counterexample, is at most $0.50$; it is $0.500$ for $f(F)=F$, $\lambda\to0$, and $0.487$ for $\lambda=0.9$.
3. *Lemma 32 and the case $y=y'$.* `code_A6/check_lemma32.py`: the second formula of Lemma 32 against direct integration over hyperplanes, agreement up to $10^{-5}$ (relative to the volume of the unit ball of $\mathbb R^4$); and $-m(x,x;u_s,\tau)\ge0.18\min(\tau^2,1)$ on a grid, while (I) for $y=y'$ needs only $0.05$.
4. Without the weight ($k=0$) the quotient $S/p$ is between $0.48$ and $0.7$ if $x$ is at least $5^\circ$ away from the walls, but it is larger than $1$ at distances below $2^\circ$. So without a weight the criterion fails near the walls.

## 7. What is missing

A proof of (I). The margin is comfortable. The obstacle is uniformity: $S$ and $p$ vanish to the second order for $y'\to y$; the integrand of $S$ has its main part at $s\approx3\kappa$ if $x$ is at the distance $\kappa$ from the wall; and the densities of $\langle x,g\cdot u\rangle$ have square-root singularities. A certified computation has to factor out $\sin^2(y'-y)$ and $s^2$, and needs the scaling limit $\kappa\to0$. One possible way is to write $m=-\cos\alpha\,M_0(\tau)-\sin\alpha\,M_1(\tau)$, $\alpha=y'-y$, where $M_0,M_1$ do not depend on $y'$, and to use $\sup_\tau[\dots]\le\frac{\sin^2\alpha}2\sup_\tau\frac{(M_1/\tau)^2}{2\cos\alpha M_0/\tau^2+k}$ for the range of $\tau$ where the denominator is positive. The freedom in the choice of $k$ (it may also depend on $s$) has not been used.

## 8. Proposed sentence for the sheet N110 (after the text in Section 10 of [A5])

```latex
For the remaining class, $SO(3)$ in $\R^5$, uniqueness of the ball is reduced to an explicit inequality between two functions of two angles, which is true numerically with a margin of about $15$ per cent but is not proved.
```

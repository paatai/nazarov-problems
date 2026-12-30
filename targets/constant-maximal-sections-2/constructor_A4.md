Curated by Paata Ivanisvili

# N110: almost counterexamples in all directions; bodies with an axis of high order far from the ball

> **Dated notes, 30 December 2026.** The notes in brackets **[Note of 30 December 2026, ...]** were inserted by the integrator. They carry out the hostile audit `audit_hostile_A346.md` and the blind reconstruction `blind_reconstruction_A346.md`. Nothing else was changed; both checks used the text with md5 83907b55e319df23c18fc583b6ba56be.

Problem id: N110. Constructor A, fourth file, Tuesday 29 December 2026, 21:19 PT. Notation of `constructor_A2.md` ([A2]) and `constructor_A3.md` ([A3]); $n=d-1$, $\kappa_n$ = volume of the unit ball of $\mathbb R^n$.

**Status: PARTIAL.** Two results on the question itself. (a) In every dimension there are smooth convex bodies, not balls, arbitrarily close to a ball, with constant projections, whose maximal sections are constant *in all directions* up to an arbitrarily small fraction of the gap $c_2-c_1$, even in a Hölder norm. So uniqueness, if true, is not stable in these norms. (b) A counterexample with an axis of order $N$ has
$c_2-c_1\le C_dc_2/N^2$, for all convex bodies, without smoothness or closeness to a ball; together with [A3] this excludes counterexamples with a rotational symmetry of high order in a class of real-analytic bodies without any closeness assumption.

## 0. Claims

> **Theorem 14 (almost counterexamples).** Let $d\ge3$, $0\le\alpha<\frac{d-2}2$, $\eta>0$, and let $\mathcal W$ be a neighbourhood of $1$ in $C^\infty(S^{d-1})$. There are a convex body $K\subset\mathbb R^d$ with $C^\infty$ boundary of positive curvature, not a ball, with $h_K\in\mathcal W$, and constants $c_1<c_2$ such that
> $$P_K(u)=c_2\ \text{ for all }u\in S^{d-1},\qquad\|M_K-c_1\|_{C^\alpha(S^{d-1})}\le\eta\,(c_2-c_1).$$
> In particular ($\alpha=0$) $|M_K(u)-c_1|\le\eta(c_2-c_1)$ for all $u\in S^{d-1}$.

> **Theorem 15 (axis of order $N$).** Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation of order $N\ge2$ in some plane (see [A3]). If $M_K\equiv c_1$ and $P_K\equiv c_2$, then
> $$c_2-c_1\le\frac{|S^{d-1}|}{\pi\kappa_{d-1}}\Big(1-\cos\frac\pi N\Big)c_2 .\qquad\text{For }d=3:\quad c_2-c_1\le\frac4\pi\Big(1-\cos\frac\pi N\Big)c_2\le\frac{2\pi}{N^2}\,c_2 .$$

**[Note of 30 December 2026, audit issue 1 and blind reconstruction, Theorem 15; the statement becomes stronger. **Theorem 15 (axis of order $N$).** *Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation of order $N\ge2$ in a plane $E$. Then for every unit vector $u\in E$*
$$M_K(u)\ \ge\ \operatorname{vol}_{d-1}(K\cap u^\perp)\ \ge\ \cos\frac\pi N\;P_K(u)$$
*(for $N=2$ the last number is $0$; $K$ is placed such that the rotation is linear). In particular, if $M_K\equiv c_1$ and $P_K\equiv c_2$, then $c_2-c_1\le(1-\cos\frac\pi N)c_2\le\frac{\pi^2}{2N^2}c_2$ in every dimension.* Proof: for $y\in E^\perp$ let $K_y=\{x\in E:x+y\in K\}$; it is invariant under the rotation and, if it is not empty, contains $0$. Let $v\in E$ be a unit vector orthogonal to $u$, $h=\max_{K_y}\langle\cdot,v\rangle$ and $r=\max\{r\ge0:rv\in K_y\}$. A point $x\in K_y$ with $\langle x,v\rangle=h$ and its images under the rotation span a regular $N$-gon, which contains the disc of radius $|x|\cos\frac\pi N\ge h\cos\frac\pi N$; so $r\ge h\cos\frac\pi N$, and the same holds for $-v$. The sum of the numbers $r$ for $v$ and $-v$, integrated over $y$, is $\operatorname{vol}_{d-1}(K\cap u^\perp)$, and the sum of the numbers $h$ is $P_K(u)$. $\square$ Theorem 16 and its proof need no change.]**

> **Theorem 16.** For every $d\ge3$, $\rho>0$ and $A<\infty$ there is $N_1=N_1(\rho,A,d)$ such that the following holds. Let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation of order $N\ge N_1$ in some plane, with $P_K\equiv\kappa_{d-1}$ and $M_K$ constant, such that $h_K$ is holomorphic on $Q_\rho$ and $|h_K|\le A$ on $Q_\rho$. Then $K$ is a ball.

In Theorem 16 it is not assumed that $K$ is close to a ball. For comparison with Theorem 14: the bodies of revolution on the sheet (Part B (iv)) have $M_K=c_1$ exactly outside a set of directions of small measure, but on that set $M_K-c_1$ is as large as $c_2-c_1$.

**Ledger.** Theorems 14, 15, Lemmas 17, 18 [proved]; Theorem 16 [proved], given [A3], Theorem 10. The case of equal constants ($M_K\equiv P_K\equiv c$ implies a ball) [literature, see the sheet].

## 1. Theorem 14: the second-order form

**Lemma 17.** *Let $d\ge3$, $0\le\alpha<\frac{d-2}2$, $\eta>0$. There are an odd $l\ge3$, a spherical harmonic $\varphi\ne0$ of degree $l$ and $v>0$ with $\|V_\varphi-v\|_{C^\alpha(S^{d-1})}\le\eta v$.*

*Proof.* Let $P_l$ be the Legendre polynomial of degree $l$ in dimension $d$, $P_l(1)=1$. Let $l$ be odd and let $\varphi$ be the Gaussian random element of $H_l$ with $\mathbb E\varphi(x)\varphi(y)=P_l(\langle x,y\rangle)$. Constants $C,c$ depend on $d$ and $\alpha$. Fix $u$ and let $X(\theta)=\partial_u\varphi(\theta)$, $\theta\in C_u$. For $x=\cos\kappa\,\theta+\sin\kappa\,u$, $y=\cos\kappa'\theta'+\sin\kappa'u$ we have
$\langle x,y\rangle=\cos\kappa\cos\kappa'\langle\theta,\theta'\rangle+\sin\kappa\sin\kappa'$; so the derivative $\partial_\kappa\partial_{\kappa'}$ at $0$ gives
$$\mathbb EX(\theta)X(\theta')=P_l'(\langle\theta,\theta'\rangle),\qquad\theta,\theta'\in C_u .$$
*Mean value.* $\int_{C_u}\partial_u\varphi=|S|P_l'(0)\varphi(u)$ (rotation invariance, checked for $\varphi=P_l(\langle\cdot,u\rangle)$). So $\mathbb EV_\varphi(u)=|S|(P_l'(1)-P_l'(0)^2)=:v_l$, independent of $u$. As $P_l'(1)=\frac{l(l+d-2)}{d-1}$ and $P_l'(0)^2=O(l^{4-d})$, $v_l\ge cl^2$ for large $l$.

*Fluctuations.* $V_\varphi(u)=\|\Pi X\|^2_{L^2(C_u)}$, $\Pi$ the projection to the functions with mean $0$. By the Karhunen--Loève expansion $V_\varphi(u)=\sum\mu_i\xi_i^2$ with independent standard Gaussian $\xi_i$, where $\mu_i\ge0$ are the eigenvalues of $\Pi\mathsf K\Pi$, $\mathsf K$ the covariance operator. So $s^2:=\sum\mu_i^2\le\|\mathsf K\|_{HS}^2=\iint_{C_u\times C_u}P_l'(\langle\theta,\theta'\rangle)^2$.
$P_l'/P_l'(1)$ is the Legendre polynomial of degree $l-1$ in dimension $d+2$, and so $|P_l'(\cos a)|\le Cl^2(1+l\sin a)^{-d/2}$. Hence
$$s^2\le Cl^4\int_0^{\pi/2}(1+la)^{-d}a^{d-3}da\le Cl^{6-d}.$$
Since $\mathbb E e^{\tau(\xi^2-1)}\le e^{2\tau^2}$ for $|\tau|\le\frac14$ and $\max\mu_i\le s$, we get $\mathbb P(|V_\varphi(u)-v_l|\ge\lambda s)\le2e^{-\lambda/8}$ for $\lambda\ge1$.

*All directions.* $\varphi\mapsto V_\varphi$ is a quadratic map that commutes with rotations, and $H_l\otimes H_l$ contains $H_j$ only for $j\le2l$; so $F=V_\varphi-v_l$ is a spherical polynomial of degree at most $2l$, and $|\nabla F|\le2l\sup|F|$ (Bernstein), and $\sup|F|\le2\max_{\mathcal N}|F|$ for a $\frac1{4l}$-net $\mathcal N$ of $S^{d-1}$ with at most $Cl^{d-1}$ points. With $\lambda=C\log l$ the probability that $|F|\ge\lambda s$ at some point of $\mathcal N$ is less than $1$. So there is a $\varphi$ with $\sup|F|\le Cl^{\frac{6-d}2}\log l$. (Then $\varphi\ne0$ for large $l$,
because $v_l$ is larger.) By Bernstein's inequality and interpolation $\|F\|_{C^\alpha}\le Cl^\alpha\sup|F|$. Therefore
$$\|V_\varphi-v_l\|_{C^\alpha}\le C\,l^{\alpha-\frac{d-2}2}(\log l)\,v_l .$$
The factor tends to $0$ as $l\to\infty$. $\square$

## 2. Theorem 14: the bodies

**Lemma 18.** *For every integer $k\ge0$ there are $\epsilon,C>0$ such that for a convex body $K$ with $h_K=1+f$, $\|f\|_{C^{k+12}}\le\epsilon$: $\ \|P_K-M_K-\frac12V_f\|_{C^k(S^{d-1})}\le C\|f\|_{C^{k+12}}^3$.*

*Proof.* We use the notation of [A2], Section 4, with real $g\in SO(d)$. For $\epsilon$ small the implicit function theorem gives $\lambda_g(x,s)$ and the critical point $s_*(g)$ as in [A2], Lemma 7, and $P_K(ge_d)-M_K(ge_d)=\mathcal P(g)-\mathcal A(g,s_*(g))=:\mathcal E_f(g)$. $\mathcal P,\mathcal A$ are polynomials in the $2$-jets (with respect to $x$) of $H_g(\cdot,0)$, $h_{g,s}$, integrated over $S$.
All steps are compositions of $f$ and its derivatives with functions that are found by the implicit function theorem ($\lambda_g(x,s)$ from $\partial_\lambda H_g=s$, then $s_*(g)$ from $\partial_s\mathcal A(g,s)=0$). A composition $(f,\lambda)\mapsto f(g\,\frac{x+\lambda e_d}{\sqrt{1+\lambda^2}})$ is three times continuously differentiable from $C^{j+3}\times C^j$ to $C^j$; so each step
loses only a bounded number of derivatives, and $k+12$ is enough: $f\mapsto\mathcal E_f$ is three times continuously differentiable from a neighbourhood of $0$ in $C^{k+12}(S^{d-1})$ to $C^k$. **[Note of 30 December 2026, audit issue 3, the count of the derivatives: let $m=k+10$ and let $f$ be small in $C^m$. The map $f\mapsto H_f(g,x,\lambda)$ is affine and continuous into $C^m(SO(d)\times S\times[-r,r])$, and for compact $X$ the map $(\Phi,\sigma)\mapsto\Phi(\cdot,\sigma(\cdot))$ is of class $C^3$ from $C^{q+3}(X\times[-r,r])\times C^q(X;(-r,r))$ to $C^q(X)$. (1) By the implicit function theorem the solution $\lambda_f(g,x,s)$ of $\partial_\lambda H_f=s$, $|s|\le s_0$, lies in $C^{m-4}$ and depends on $f$ in the class $C^3$ (at $f=0$ the derivative is multiplication by $(1+\lambda^2)^{-3/2}$). (2) So $h_{g,s}=H_f(\cdot,\lambda_f)-s\lambda_f\in C^{m-4}$ and $\mathcal A(g,s)\in C^{m-6}$ depend on $f$ in the class $C^3$. (3) At $f=0$ we have $\partial_s^2\mathcal A(g,0)=-n\kappa_n\ne0$; so the zero $s_*(g)$ of $\partial_s\mathcal A(g,\cdot)$ near $0$, and $M_K(ge_d)=\mathcal A(g,s_*(g))$, lie in $C^{m-10}=C^k$ and depend on $f$ in the class $C^3$. $P_K$ is a polynomial in $f$ with values in $C^{m-2}$. So $k+10$ derivatives are enough.]** By [A2], Lemma 7(c), applied to $\tau f$ with a
spherical polynomial $f$ and $\tau\to0$, $\mathcal E_{\tau f}=\frac{\tau^2}2V_f+O(\tau^3)$. Spherical polynomials are dense, so $\mathcal E_0=0$, $D\mathcal E_0=0$, $D^2\mathcal E_0[f,f]=V_f$ for all $f$. Now use Taylor's formula. $\square$

**Proof of Theorem 14.** Let $\varphi\in H_l$, $v$ be as in Lemma 17 with $\eta/2$ in place of $\eta$, and let $w=(\Delta+n)\varphi$, an odd function in $H_l$, orthogonal to the linear functions because $l\ge3$. For small $\delta>0$ there is, by Minkowski's theorem, a convex body $K_\delta$ whose surface area measure has the density $1+\delta w$; we choose its position such that $h_{K_\delta}$ is orthogonal to the linear functions.
The operator $h\mapsto\det(\nabla^2h+h\,g)$ has at $h=1$ the derivative $\Delta+n$, which is an isomorphism from $C^{j+2,1/2}$ to $C^{j,1/2}$ (both modulo, resp. orthogonal to, the linear functions). By the implicit function theorem and the uniqueness in Minkowski's theorem $h_{K_\delta}=1+\delta\varphi+O(\delta^2)$ in $C^j$ for every $j$. So $K_\delta$ has a $C^\infty$ boundary of positive curvature
(elliptic regularity), $h_{K_\delta}\in\mathcal W$ for small $\delta$, and $K_\delta$ is not a ball, because $\varphi\notin H_0\oplus H_1$.

$P_{K_\delta}(u)=\frac12\int|\langle u,\theta\rangle|(1+\delta w)d\theta=\kappa_n=:c_2$, because $w$ is odd. Let $k\ge\alpha$ be an integer, $c_1=c_2-\frac12\delta^2v$. By Lemma 18 $M_{K_\delta}=c_2-\frac12\delta^2V_\varphi+O(\delta^3)$ in $C^k$, where $O$ depends on $\varphi$. So
$$\|M_{K_\delta}-c_1\|_{C^\alpha}\le\tfrac12\delta^2\|V_\varphi-v\|_{C^\alpha}+C_\varphi\delta^3\le\tfrac{\eta}2\cdot\tfrac12\delta^2v+C_\varphi\delta^3\le\eta(c_2-c_1)$$
for small $\delta$. $\square$

*Remarks.* 1. So there is no inequality $\operatorname{osc}M_K\ge\kappa\,(c_2-\min M_K)$ with $\kappa>0$ for the bodies with $P_K\equiv c_2$ near the ball, and a proof of uniqueness has to use at least $\frac{d-2}2$ derivatives of $M_K$. 2. For $d=3$ the numerical minimum of $\|V_\varphi-\overline{V_\varphi}\|_{H^\sigma}/\overline{V_\varphi}$ over odd polynomials of degree $\le L$ tends to $0$ as $L$ grows for $\sigma=0,1$, and stays
bounded away from $0$ for $\sigma=2$ (`log_A.md`) [numerical]. This suggests that uniqueness near the ball holds in a stable form if two derivatives of $M_K$ are used.

## 3. Proof of Theorem 15

Let $K$ be invariant under the rotation $\gamma$ of order $N$ in the plane $E$. For $x\in\mathbb R^d$ let $x_E$ be the component in $E$, and $f(x)=|x_E|$. With $S_E=\{u\in E:|u|=1\}$ and arc length on $S_E$, $f(x)=\frac14\int_{S_E}|\langle x,u\rangle|du$. **[Note of 30 December 2026, audit issue 6: for $u\in S_E$ the hyperplane $u^\perp$ contains $E^\perp$, hence the centroid of $K$, which is fixed by $\gamma$.]** Let $S_K$ be the surface area measure of $K$ and $A_K(u)=\operatorname{vol}_{d-1}(K\cap u^\perp)$. By Cauchy's formula $\int|\langle\nu,u\rangle|dS_K(\nu)=2P_K(u)$, so
$$\int f\,dS_K=\frac12\int_{S_E}P_K(u)\,du .$$
On the other hand $\int_{\partial K}\langle\nabla f,\nu\rangle d\mathcal H^{d-1}=\frac14\int_{S_E}\int_{\partial K}\operatorname{sgn}\langle x,u\rangle\langle u,\nu(x)\rangle\,d\mathcal H^{d-1}du=\frac14\int_{S_E}2A_K(u)du$, by the divergence theorem in $K\cap\{\langle x,u\rangle>0\}$ and in $K\cap\{\langle x,u\rangle<0\}$ (the flux of $u$ through $\partial K\cap\{\langle x,u\rangle>0\}$ is $A_K(u)$). Hence, with $\nabla f(x)=x_E/|x_E|$ and the
angle $\beta(x)\in[0,\pi]$ between $x_E$ and $\nu_E(x)$,
$$\frac12\int_{S_E}(P_K-A_K)\,du=\int_{\partial K}|\nu_E|\,(1-\cos\beta)\,d\mathcal H^{d-1} .\tag{3.1}$$
*$\beta\le\pi/N$ if $x_E\ne0$, $\nu_E\ne0$.* The points $\gamma^{\pm1}x$ are in $K$, so $\langle\gamma^{\pm1}x,\nu\rangle\le\langle x,\nu\rangle$. Since $\gamma^{\pm1}x-x=\gamma^{\pm1}x_E-x_E$, this says $\cos(\beta\mp\frac{2\pi}N)\le\cos\beta$ for both signs. With the upper sign: $\cos\beta-\cos(\beta-\frac{2\pi}N)=-2\sin(\beta-\frac\pi N)\sin\frac\pi N\ge0$, so $\beta\le\frac\pi N$ (as $0\le\beta\le\pi$ and $N\ge2$).

So the right side of (3.1) is at most $(1-\cos\frac\pi N)S(K)$, $S(K)$ the surface area. If $P_K\equiv c_2$, then $S(K)=\frac{|S^{d-1}|}{\kappa_{d-1}}c_2$ (Cauchy). If also $M_K\equiv c_1$, then $A_K\le c_1$, and
$$\pi(c_2-c_1)\le\frac12\int_{S_E}(P_K-A_K)du\le\Big(1-\cos\frac\pi N\Big)\frac{|S^{d-1}|}{\kappa_{d-1}}c_2 .\qquad\square$$

**[Note of 30 December 2026, audit issue 1: the surface area is not needed. $\int_{\partial K}|\nu_E|\,d\mathcal H^{d-1}=\int f\,dS_K=\frac12\int_{S_E}P_K(u)\,du$, so the right side of (3.1) is at most $(1-\cos\frac\pi N)\frac12\int_{S_E}P_K(u)\,du$, that is, $\int_{S_E}A_K\ge\cos\frac\pi N\int_{S_E}P_K$. If $P_K=c_2$ and $M_K=c_1$ on $S_E$, then $c_2-c_1\le(1-\cos\frac\pi N)c_2$.]**

(For $N\to\infty$, i.e. for bodies that are invariant under all rotations in $E$, this is the mirror argument of the sheet: $c_1=c_2$.)

## 4. Proof of Theorem 16

Suppose that there are convex bodies $K_i$, not balls, that satisfy the hypotheses with $N=N_i\to\infty$. Their diameters are bounded, because $|h_{K_i}|\le A$, and then their widths are bounded from below, because $P_{K_i}\equiv\kappa_{d-1}$ (a projection of $K_i$ along a direction orthogonal to a direction of small width has small volume). The centroid $b_i$ of $K_i$ is fixed by the rotation $\gamma_i$, so $K_i-b_i$ is $\gamma_i$-invariant. By Blaschke's selection theorem a subsequence of $K_i-b_i$ converges to a convex body $K_0$. $M$ and $P$ are continuous on convex bodies, and by Theorem 15 $M_{K_i}\to\kappa_{d-1}$.
So $M_{K_0}\equiv P_{K_0}\equiv\kappa_{d-1}$, and $K_0$ is a ball of radius $1$ with centre $0$. As $b_i\in K_i$, $|b_i|\le A$. So $f_i=h_{K_i}-\langle b_i,\cdot\rangle-1$ is holomorphic on $Q_\rho$, $|f_i|\le A'$ there with $A'=A'(\rho,A,d)$, and $\sup_{S^{d-1}}|f_i|\to0$. By the convexity of $\log M_{f_i}$ ([A2], 1.2)
$$\sup_{Q_{\rho/2}}|f_i|\le\big(\sup_{S^{d-1}}|f_i|\big)^{1/2}(A')^{1/2}\to0 .$$
By [A3], Theorem 10, for the radius $\rho/2$, $K_i-b_i$ is a ball for large $i$. This is a contradiction. $\square$

## 5. Steps that an auditor should attack

(1) Lemma 17: the bound of $P_l'$, the exponent of $s^2$, the union bound, and that $V_\varphi$ is a spherical polynomial of degree at most $2l$. (2) Lemma 18: the loss of derivatives, and that the second derivative of $\mathcal E$ at $0$ is $V$. (3) Theorem 15: the constant in $f=\frac14\int|\langle x,u\rangle|du$, the flux identity for non-smooth $K$, and the sign in $\beta\le\pi/N$. (4) Theorem 16: the translation by $b_i$.

## 6. Proposed additions to the text for the sheet

> (a) For every $d\ge3$ and $\eta>0$ there are smooth convex bodies $K\subset\mathbb R^d$, not balls, arbitrarily close to the unit ball in $C^\infty$, with $P_K\equiv c_2$ and $|M_K(u)-c_1|\le\eta(c_2-c_1)$ for *all* $u\in S^{d-1}$. So a proof of uniqueness cannot be based on an estimate that is stable in the uniform norm.
>
> (b) A convex body $K\subset\mathbb R^3$ with $M_K\equiv c_1$, $P_K\equiv c_2$ and an axis of order $N$ satisfies $c_2-c_1\le\frac4\pi(1-\cos\frac\pi N)c_2$.

**[Note of 30 December 2026, audit issue 1: in (b) read $c_2-c_1\le(1-\cos\frac\pi N)\,c_2$, in every dimension; the same in the status line (b) at the top.]**

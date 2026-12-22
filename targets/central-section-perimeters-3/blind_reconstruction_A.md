Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): constant perimeters of central sections near the ball

Problem N114 (with N115). Statements: `blind_statements_A.md`, md5 `d791bd025abfea352dae9de446c05834`. Started 22 December 2026, 06:20 PT. First version (all proofs) 06:31 PT; final version 06:47 PT (new notation in Section 5; Sections 10 and 12–14 added or extended; the proofs of Sections 2–9 are otherwise unchanged).

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID** | Section 9 |
| Theorem 2 | **VALID, and more is true:** the hypothesis on $\|E\|_{C^4}$ is not needed; $E\in H^{1/2}$ holds automatically, and the reverse inequality $\|E\|_{H^{1/2}}\le C\|\rho_2-\rho_1\|_{L^2}$ is true as well (Theorem 2′ below). The hypothesis on $K_1$ cannot be weakened to Hausdorff closeness in this form (Section 10) | Sections 2–8 |
| Corollary 3 | **VALID** | Section 9 |

Level 1 only, no hints. All proofs are complete and by hand. Nothing is imported except standard facts: the maximal theorem, the area formula, Liouville's theorem, the representation theory of $SO(3)$, values of Legendre functions at $0$.

**Theorem 2′.** There are absolute constants $\varepsilon_0>0$ and $C$ such that the following holds. Let $K_1,K_2\subset\mathbb R^3$ be origin-symmetric convex bodies, $\rho_1\in C^2$, $\|\rho_1-1\|_{C^2}\le\varepsilon_0$, $(1-\varepsilon_0)B\subset K_2\subset(1+\varepsilon_0)B$, and $E=\mathrm{per}_{K_2}-\mathrm{per}_{K_1}$. Then
$$C^{-1}\|E\|_{H^{1/2}}\le\|\rho_2-\rho_1\|_{L^2}\le C\|E\|_{H^{1/2}}.$$

**The route.** Let $f=\rho_2-\rho_1$.
1. Up to small multiples of $\|f\|_{L^2}$, $R^{-1}E$ is $G:=f+H$, where $H$ is the inverse Funk transform of $u\mapsto\frac12\int_{C_u}(\partial_\tau f)^2$. The quadratic term $H$ is **not** small compared with $f$: $K_2$ is only close to $B$ in the Hausdorff metric, so $f\sim\lambda^2$ may oscillate at the scale $\lambda$, and then $|\nabla f|^2\sim\lambda^2$ too.
2. There is an exact local formula, $(\Delta+2)H=|\nabla f|^2-\det\nabla^2f$. At small scales $\Delta G=\Delta f-\det D^2f=1-\det D^2\Phi$ with $\Phi=\frac12|y|^2-f$, and $\Phi$ is convex because $K_2$ is convex. So $G=0$ is the Monge–Ampère equation $\det D^2\Phi=1$ on its elliptic branch.
3. By blow-up and the theorem of Jörgens (entire convex solutions are quadratic polynomials) $|\nabla f|^2\le\delta\,\mathcal M(f)+C_\delta\,\mathcal M(G)$ pointwise, with a maximal function $\mathcal M$ that is bounded on $L^2$ and any $\delta>0$. So $\|H\|_{L^2}\le C\delta\|f\|_{L^2}+C_\delta'\|G\|_{L^2}$, which gives $\|f\|_{L^2}\le C\|G\|_{L^2}$.

No regularity theory is used, and $K_2$ may have edges and vertices.

## 1. Conventions

$C,c$ are positive absolute constants that may change. $\varepsilon_0\le1/100$ is a small absolute constant, fixed at the end. $S^2$ has the round metric; $\nabla,\nabla^2,\Delta$ are covariant; $\|h\|_{C^2}=\sup|h|+\sup|\nabla h|+\sup|\nabla^2h|$. $SS^2=\{(x,\tau):|x|=|\tau|=1,\ x\perp\tau\}$ is the unit tangent bundle with the measure $dx\,d\theta$, $\theta$ the angle in the fibre; $\partial_\theta$ is the derivative with respect to rotation of $\tau$ with $x$ fixed. For $(x,\tau)\in SS^2$ let $J\tau=x\times\tau$, so $\partial_\theta\tau=J\tau$. $C_u=S^2\cap u^\perp$ is oriented by $u=\gamma\times\dot\gamma$ ($\gamma$ the unit speed parametrisation). For a function $\Psi$ on $SS^2$
$$X\Psi(u)=\int_0^{2\pi}\Psi(\gamma(s),\dot\gamma(s))\,ds .$$
For a function $h$ on $S^2$ we have $Xh=Rh$. $\|E\|^2_{H^{1/2}}=\sum_l(1+l)\|E_l\|^2_{L^2}$, $E_l$ the part of degree $l$. For Lipschitz $h$: $\partial_\tau h(x)=\langle\nabla h(x),\tau\rangle$ for almost all $x$. "$w''\le c$ on an interval" means that $w-cs^2/2$ is concave.

Everywhere $K_1,K_2$ are as in Theorem 2′, $\rho_i$ are the radial functions, $f=\rho_2-\rho_1$. $f$ is even and Lipschitz, $|f|\le2\varepsilon_0$.

## 2. Lemma 1 (convex bodies near the ball)

**Lemma 1.** (a) $|\nabla\rho_2|\le C\sqrt{\varepsilon_0}$ a.e., so $|\nabla f|\le C\sqrt{\varepsilon_0}$. (b) If $\varepsilon_0$ is small, then $(f\circ\gamma)''\le2$ for every unit speed great circle $\gamma$.

*Proof.* Let $p=1/\rho_2$. On a great circle $\gamma(s)=\cos s\,a+\sin s\,b$, $p(\gamma(s))=\|\cos s\,a+\sin s\,b\|_{K_2}$ is the restriction to the unit circle of a convex 1-homogeneous function on $\mathbb R^2$, so $p''+p\ge0$ as a measure. Also $1-\varepsilon_0\le p\le1+2\varepsilon_0$.
(a) Let $p'(0)=\alpha>0$ (otherwise reverse the direction). Since $p''\ge-p\ge-2$, $p(s)\ge p(0)+\alpha s-s^2$ for $s\ge0$. With $s=\alpha/2$: $\alpha^2/4\le p(s)-p(0)\le3\varepsilon_0$. And $|\nabla\rho_2|=|\nabla p|/p^2$.
(b) $p'$ has locally bounded variation and $\rho_2=1/p$, so $\rho_2''=-p''/p^2+2p'^2/p^3\le1/p+2p'^2/p^3\le1+C\varepsilon_0$. And $(\rho_1\circ\gamma)''=\nabla^2\rho_1(\dot\gamma,\dot\gamma)\ge-\varepsilon_0$. $\square$

## 3. Lemma 2 (averages over great circles gain half a derivative)

**Lemma 2.** Let $\Psi,\partial_\theta^2\Psi\in L^2(SS^2)$ and $\Psi(x,-\tau)=\Psi(x,\tau)$. Then $X\Psi$ is even and
$$\|X\Psi\|_{H^{1/2}(S^2)}\le C\|\Psi\|_*,\qquad\|\Psi\|_*:=\|\Psi\|_{L^2(SS^2)}+\|\partial_\theta^2\Psi\|_{L^2(SS^2)} .$$
There is exactly one even function $S\Psi\in L^2(S^2)$ with $R(S\Psi)=X\Psi$, and $\|S\Psi\|_{L^2}\le C\|\Psi\|_*$. For even $E\in H^{1/2}$: $\|R^{-1}E\|_{L^2}\le C\|E\|_{H^{1/2}}$.

*Proof.* Evenness: $C_{-u}$ is $C_u$ with the other orientation. Identify $(x,\tau)$ with the matrix $g=(x\,|\,\tau\,|\,x\times\tau)\in SO(3)$. Let $k_i(s)$ be the rotation by the angle $s$ about the $i$-th coordinate axis. Then $g\mapsto gk_3(s)$ is the geodesic flow, $g\mapsto gk_1(\theta)$ is the rotation of $\tau$ by $\theta$, and $u=x\times\tau=ge_3$. So $X\Psi(ge_3)=\int_0^{2\pi}\Psi(gk_3(s))\,ds$.
By the Peter–Weyl theorem $L^2(SO(3))=\bigoplus_l M_l\otimes V_l$; right translations act on $V_l$, the irreducible representation of dimension $2l+1$, left translations act on $M_l$. A function $Y(ge_3)$ or $Y(ge_1)$ with a spherical harmonic $Y$ of degree $l$ lies in $M_l\otimes V_l$. Let $e_m\in V_l$, $|m|\le l$, be the unit weight vectors for $k_1$ and $z_l\in V_l$ the unit vector fixed by $k_3$. $X$ is $2\pi$ times the orthogonal projection onto the $k_3$-invariant functions, i.e. $2\pi\langle\cdot,z_l\rangle z_l$ on $V_l$. Let $\Psi=\sum_m\Psi_m$ with $\partial_\theta\Psi_m=im\Psi_m$. Then
$$\|(X\Psi_m)_l\|=2\pi\beta_{l,m}\|(\Psi_m)_l\|,\qquad\beta_{l,m}=|\langle e_m,z_l\rangle|=\Big(\frac{(l-|m|)!}{(l+|m|)!}\Big)^{1/2}|P_l^{|m|}(0)|$$
(norms in $L^2(SO(3))$; $V_l$ = spherical harmonics, $z_l$ zonal about $e_3$, $e_m$ = the harmonics with axis $e_1$, and $e_3$ lies on the equator of the axis $e_1$). Now $P_l^m(0)=0$ for $l+m$ odd and $|P_l^m(0)|=2^m\pi^{-1/2}\Gamma(\frac{l+m+1}2)/\Gamma(\frac{l-m}2+1)$ for $l+m$ even. With the duplication formula, for $l+m$ even,
$$\beta_{l,m}^2=\tfrac1\pi\,q\big(\tfrac{l-|m|}2\big)q\big(\tfrac{l+|m|}2\big),\qquad q(x)=\Gamma(x+\tfrac12)/\Gamma(x+1),\qquad c\le(x+1)^{1/2}q(x)\le C\quad(x\ge0).$$
As $(l-|m|+2)(1+|m|)\ge l+2$, we get $\beta_{l,m}\le C(1+|m|)^{1/4}(1+l)^{-1/2}$. For $m=0$ and even $l$: $\beta_{l,0}=|P_l(0)|\ge c(1+l)^{-1/2}$, and $R$ has the multiplier $2\pi P_l(0)$. Since $X\Psi$ is even, only even $l$ occur. So $\|X\Psi_m\|_{H^{1/2}}$ and $\|R^{-1}X\Psi_m\|_{L^2}$ are at most $C(1+|m|)^{1/4}\|\Psi_m\|$; sum over $m$ with the Cauchy–Schwarz inequality. $\square$

(Without smoothness in $\tau$ the lemma is false: $\Psi(x,\tau)=\psi(x\times\tau)$ gives $X\Psi=2\pi\psi$.)

## 4. Lemma 3 (the quadratic term is a Monge–Ampère term)

For the even Lipschitz function $f$ put $H:=S\big(\tfrac12(\partial_\tau f)^2\big)$, i.e. $RH(u)=\frac12\int_{C_u}(\partial_\tau f)^2$. By Lemma 2, $\|H\|_{L^2}\le C\||\nabla f|^2\|_{L^2}$.

**Lemma 3.** In the sense of distributions on $S^2$
$$(\Delta+2)H=\tfrac12\big[(\Delta+1)|\nabla f|^2-\nabla_i\nabla_j(\nabla^if\,\nabla^jf)\big].\tag{4.1}$$
(For smooth $f$ the right side is $|\nabla f|^2-\det\nabla^2f$.)

*Proof.* For a smooth symmetric 2-tensor $T$ let $XT(u)=\int_{C_u}T(\dot\gamma,\dot\gamma)$ and $\mathcal W(T)=(\Delta+1)\,\mathrm{tr}\,T-\nabla_i\nabla_jT^{ij}$. *Claim: if $T$ is invariant under $x\mapsto-x$, then $XT=Ra$, where $a$ is the even solution of $(\Delta+2)a=\mathcal W(T)$.*
(i) There is a smooth 1-form $\omega$ such that $T-\mathrm{sym}\nabla\omega=a g$ for a function $a$: the trace-free part of $\mathrm{sym}\nabla\omega$ is an elliptic operator on $\omega$ whose cokernel consists of the trace-free divergence-free tensors, i.e. of holomorphic quadratic differentials, and $S^2$ has none except $0$. By averaging, $\omega$ and $a$ may be taken invariant under the antipodal map. (ii) $X(\mathrm{sym}\nabla\omega)(u)=\int_{C_u}\frac d{ds}\omega(\dot\gamma)ds=0$, since $\gamma$ is a closed geodesic, and $X(ag)=Ra$. (iii) $\mathcal W(ag)=2(\Delta+1)a-\Delta a=(\Delta+2)a$. (iv) $\mathcal W(\mathrm{sym}\nabla\omega)=0$: let $D=\nabla^i\omega_i$. As $\mathrm{Ric}=g$, $\nabla^i\nabla_j\omega_i=\nabla_jD+\omega_j$, and by the Weitzenböck formula $\nabla^j\nabla^i\nabla_i\omega_j=D+\Delta D$. So $\nabla^i\nabla^j(\mathrm{sym}\nabla\omega)_{ij}=\frac12(D+\Delta D+\Delta D+D)=(\Delta+1)D$, and $D$ is the trace. $\Delta+2$ is invertible on even functions. This proves the claim.
For smooth even $f$ apply it to $T=\frac12\nabla f\otimes\nabla f$: $H=a$, which is (4.1). (By Bochner's formula the right side is $\frac12(|\nabla^2f|^2-(\Delta f)^2)+|\nabla f|^2=|\nabla f|^2-\det\nabla^2f$.) For Lipschitz $f$ take smooth even $f_j\to f$ in $W^{1,4}$. By Lemma 2 applied to $\frac12\partial_\tau(f_j-f)\,\partial_\tau(f_j+f)$ the corresponding $H_j$ tend to $H$ in $L^2$, and $\nabla f_j\otimes\nabla f_j\to\nabla f\otimes\nabla f$ in $L^2$. $\square$

## 5. Lemma 4 (expansion of $E$)

**Lemma 4.** Let $G:=f+H$. Then $R^{-1}E=G+e$ with $\|e\|_{L^2}\le C\sqrt{\varepsilon_0}\,\big(\|f\|_{L^2}+\||\nabla f|^2\|_{L^2}\big)$.

*Proof.* Let $\Lambda(r,q)=\sqrt{r^2+q^2}$; $\Lambda_1,\Lambda_2,\Lambda_{11},\dots$ are its partial derivatives. For every $u$, $\mathrm{per}_{K_i}(u)=\int_0^{2\pi}\Lambda(\rho_i,\rho_i')\,ds$, the length of the closed Lipschitz curve $\rho_i(\gamma(s))\gamma(s)$; $'$ is the derivative along $C_u$. By Fubini's theorem $\rho_i'=\partial_\tau\rho_i$ a.e. on $C_u$ for almost every $u$. By Taylor's formula, with $\rho_t=\rho_1+tf$,
$$\Lambda(\rho_2,\rho_2')-\Lambda(\rho_1,\rho_1')=\Lambda_1f+\Lambda_2f'+\int_0^1(1-t)\big[\Lambda_{11}f^2+2\Lambda_{12}ff'+\Lambda_{22}f'^2\big]_{(\rho_t,\rho_t')}dt,$$
$\Lambda_1,\Lambda_2$ at $(\rho_1,\rho_1')$. As $\rho_1\in C^2$, $\int_{C_u}\Lambda_2f'=-\int_{C_u}f\,(\Lambda_{12}\rho_1'+\Lambda_{22}\rho_1'')$ and $\rho_1''=\nabla^2\rho_1(\tau,\tau)$. So
$$E=Rf+X(af)+X\big(\tfrac12(\partial_\tau f)^2\big)+X(Q),\tag{5.1}$$
$$a=\Lambda_1-1-\Lambda_{12}\,\partial_\tau\rho_1-\Lambda_{22}\nabla^2\rho_1(\tau,\tau),\qquad Q=\int_0^1(1-t)\big[\Lambda_{11}f^2+2\Lambda_{12}f\partial_\tau f+(\Lambda_{22}-1)(\partial_\tau f)^2\big]dt .$$
The derivatives in $a$ are taken at $(\rho_1,\partial_\tau\rho_1)$, those in $Q$ at $(\rho_t,\partial_\tau\rho_t)$. We have $\Lambda_1=r/\Lambda$, $\Lambda_{11}=q^2/\Lambda^3$, $\Lambda_{12}=-rq/\Lambda^3$, $\Lambda_{22}=r^2/\Lambda^3$, where $r=\rho_1$ or $\rho_t$ is within $2\varepsilon_0$ of $1$, and $q=\partial_\tau\rho_1$ (at most $\varepsilon_0$) or $q=\partial_\tau\rho_t$ (at most $C\sqrt{\varepsilon_0}$, Lemma 1). $\partial_\theta$ replaces $\partial_\tau h$ by $\partial_{J\tau}h$, which has the same bound. So for $j\le2$: $|\partial_\theta^ja|\le C\varepsilon_0$ and $|\partial_\theta^jQ|\le C\sqrt{\varepsilon_0}(f^2+|\nabla f|^2)$. All functions in (5.1) are invariant under $\tau\mapsto-\tau$. Apply $R^{-1}$: $R^{-1}E=f+S(af)+H+S(Q)$, use Lemma 2 and $f^2\le2\varepsilon_0|f|$. $\square$

## 6. Lemma 5 (Jörgens' theorem for generalised solutions)

For a convex function $\Phi:\mathbb R^2\to\mathbb R$ let $M\Phi(A)=|\partial\Phi(A)|$ be its Monge–Ampère measure.

**Lemma 5.** If $M\Phi$ is the Lebesgue measure on $\mathbb R^2$, then $\Phi$ is a polynomial of degree 2.

This is known (Jörgens for smooth solutions). A short complete proof for generalised solutions:

*Proof.* For $\xi\in\mathbb R^2$ let $Y(\xi)$ be the unique minimum point of $\Phi(y)+\frac12|y|^2-\langle\xi,y\rangle$ and $Z(\xi)=\xi-Y(\xi)$. Then $Z(\xi)\in\partial\Phi(Y(\xi))$; conversely, if $\eta\in\partial\Phi(y)$, then $y=Y(y+\eta)$, $\eta=Z(y+\eta)$. Since $\partial\Phi$ is monotone, $|Y(\xi)-Y(\xi')|^2+|Z(\xi)-Z(\xi')|^2\le|\xi-\xi'|^2$. Moreover $Y=\nabla v$, $v(\xi)=\max_y(\langle\xi,y\rangle-\Phi(y)-\frac12|y|^2)$, so $v\in C^{1,1}$, and a.e. $DY=D^2v$ is symmetric with $0\le DY\le I$, $DZ=I-DY$.
$Y^{-1}(y)=y+\partial\Phi(y)$ is one point for almost all $y$, and $Z^{-1}(\eta)=\{y+\eta:\eta\in\partial\Phi(y)\}$ is at most one point for almost all $\eta$. By the area formula $\int_U\det DY=|Y(U)|$ and $\int_U\det DZ=|Z(U)|$ for Borel sets $U$. *These numbers are equal:* let $N$ be the null set where $\Phi$ is not differentiable; $|\partial\Phi(N)|=M\Phi(N)=0$. If $y=Y(\xi)\notin N$, $\xi\in U$, then $\partial\Phi(y)=\{Z(\xi)\}$. So $\partial\Phi(Y(U)\setminus N)\subset Z(U)\subset\partial\Phi(Y(U))$, and both ends have the measure $|Y(U)|$.
So $\det DY=\det(I-DY)=1-\mathrm{tr}\,DY+\det DY$, i.e. $\Delta v=1$ a.e. Then $v-\frac14|\xi|^2$ is harmonic with bounded second derivatives, so $D^2v$ is constant and $Y(\xi)=A\xi+b$. $Y$ is onto, since every $y$ has a subgradient; so $A$ is invertible, and $\partial\Phi(y)=\{A^{-1}(y-b)-y\}$. $\square$

**The weak Hessian.** For locally Lipschitz $w$ on $\mathbb R^2$ let $\mathcal H(w)=-\frac12\big(\Delta|\nabla w|^2-\partial_i\partial_j(\partial_iw\,\partial_jw)\big)$, a distribution. For smooth $w$, $\mathcal H(w)=\det D^2w$. By approximation: $\mathcal H(\Phi)=M\Phi$ for convex $\Phi$ (mollify: the gradients converge in $L^2_{loc}$, the Monge–Ampère measures weakly), and

(6.1)  $\mathcal H(\tfrac12|y|^2-w)=1-\Delta w+\mathcal H(w)$ for locally Lipschitz $w$.

## 7. Lemma 6 (the gradient is controlled by maximal functions)

Let $\mathcal M h(x)=\sup_{0<r\le\pi}\big(|B(x,r)|^{-1}\int_{B(x,r)}|h|^{3/2}\big)^{2/3}$, $B(x,r)$ geodesic balls of $S^2$. By the Hardy–Littlewood theorem with the exponent $4/3$, $\|\mathcal Mh\|_{L^2}\le C\|h\|_{L^2}$.

**Lemma 6.** (a) If $\varepsilon_0$ is small, then $|\nabla f|^2\le C_1\mathcal Mf$ at every point where $f$ is differentiable.
(b) For every $\delta>0$ there are $\varepsilon(\delta)>0$ and $k(\delta)<\infty$ such that $\varepsilon_0\le\varepsilon(\delta)$ implies
$$|\nabla f|^2\le\delta\,\mathcal Mf+k(\delta)\,\mathcal MG\qquad\text{at every point where $f$ is differentiable.}$$

*Proof of (a).* Let $\alpha=|\nabla f(x)|>0$; $\alpha\le C\sqrt{\varepsilon_0}\le1$. Let $\sigma\in T_xS^2$ be a unit vector that forms an angle $\le60°$ with $-\nabla f(x)$, and $\alpha/8\le s\le\alpha/4$. By Lemma 1 (b), $f(\exp_x(s\sigma))\le f(x)-\frac{\alpha s}2+s^2\le f(x)-\frac{\alpha s}4\le f(x)-\frac{\alpha^2}{32}$. So $\alpha^2/32\le|f(x)|+|f(y)|$ for all $y$ in a subset of $B(x,\alpha/4)$ that has at least a fixed fraction of its area. Average over $y$, and use $|f(x)|\le\mathcal Mf(x)$ ($f$ is continuous).

*Proof of (b).* Suppose that (b) is false for some $\delta\in(0,1)$. Then for $k=1,2,\dots$ there are bodies as in Theorem 2′ with $\varepsilon_0$ replaced by $\varepsilon_k\le1/k$, functions $f_k,G_k$ and points $x_k$ with $|\nabla f_k(x_k)|^2>\delta m_k+k\,g_k$, $m_k=\mathcal Mf_k(x_k)$, $g_k=\mathcal MG_k(x_k)$. By (a), $m_k>0$ and $g_k\le C_1m_k/k$. Put $\lambda_k=\sqrt{m_k}$; $\lambda_k^2\le\sup|f_k|\le2\varepsilon_k\to0$.

*The chart.* Choose coordinates with $x_k=e_3$ and use $y\in\mathbb R^2\mapsto x(y)=(y,1)/\sqrt{1+|y|^2}$. The metric is the identity at $y=0$. Let $P_{i}(y)=\|(y,1)\|_{K_i}=\sqrt{1+|y|^2}/\rho_i(x(y))$ (index $k$ omitted). $P_2$ is convex on $\mathbb R^2$; $P_1$ is $C^2$ and $\|P_1-\sqrt{1+|y|^2}\|_{C^2(\{|y|<1\})}\le C\varepsilon_k$. Since $f=\sqrt{1+|y|^2}\,(1/P_2-1/P_1)$,

(7.1)  $P_2-P_1=-\dfrac{P_1P_2}{\sqrt{1+|y|^2}}\,f(x(y)).$

*Blow-up.* Let $F_k(Y)=\lambda_k^{-2}f_k(x(\lambda_kY))$, $\tilde G_k(Y)=\lambda_k^{-2}G_k(x(\lambda_kY))$, and
$$\Phi_k(Y)=\lambda_k^{-2}\big[P_2(\lambda_kY)-P_1(0)-\lambda_k\nabla P_1(0)\cdot Y\big],\qquad\text{a convex function on }\mathbb R^2.$$
Since $D^2P_1(\lambda_kY)\to I$ uniformly on compact sets, $\lambda_k^{-2}[P_1(\lambda_kY)-P_1(0)-\lambda_k\nabla P_1(0)\cdot Y]\to\frac12|Y|^2$ in $C^1_{loc}$. So (7.1) reads

(7.2)  $\Phi_k=\tfrac12|Y|^2+o(1)-w_kF_k$, where $o(1)\to0$ in $C^1_{loc}$ and $w_k\to1$, $\nabla w_k\to0$ uniformly on compact sets.

By the definition of $m_k$ and $g_k$, for each $r>0$ and all $k\ge k(r)$

(7.3)  $\int_{|Y|<r}|F_k|^{3/2}\,dY\le Cr^2$,  $\int_{|Y|<r}|\tilde G_k|^{3/2}\,dY\le Cr^2k^{-3/2}\to0$.

So the convex functions $\Phi_k$ are bounded in $L^1$ of every disc, hence uniformly bounded and uniformly Lipschitz on every disc. After passing to a subsequence, $\Phi_k\to\Phi$ locally uniformly, $\Phi$ is convex, and $\nabla\Phi_k\to\nabla\Phi$ a.e. and boundedly on compact sets. By (7.2) the same convergence holds for $F_k\to F:=\frac12|Y|^2-\Phi$.

*The limit equation.* Test (4.1), written as $(\Delta+2)G=(\Delta+2)f+\frac12[(\Delta+1)|\nabla f|^2-\nabla_i\nabla_j(\nabla^if\nabla^jf)]$, with $\varphi(Y)$, $\varphi\in C_c^\infty(\mathbb R^2)$, $y=\lambda_kY$. With the rescaled metric $g_k(Y)=g(\lambda_kY)$, which tends to the Euclidean metric in $C^\infty_{loc}$, this is
$$\int\tilde G_k(\Delta_{g_k}+2\lambda_k^2)\varphi=\int F_k(\Delta_{g_k}+2\lambda_k^2)\varphi+\tfrac12\int\big[|\nabla F_k|^2(\Delta_{g_k}+\lambda_k^2)\varphi-\nabla^2\varphi(\nabla F_k,\nabla F_k)\big].$$
As $k\to\infty$: $0=\Delta F-\mathcal H(F)$ in the sense of distributions. By (6.1) $\mathcal H(\Phi)=1-\Delta F+\mathcal H(F)=1$, so $M\Phi$ is the Lebesgue measure. By Lemma 5, $\Phi$ and $F$ are polynomials of degree $\le2$. By (7.3) and Fatou's lemma $\int_{|Y|<r}|F|^{3/2}\le Cr^2$ for all $r$, so $F$ is constant.

*Contradiction.* $\Phi_k\to\frac12|Y|^2-\mathrm{const}$ locally uniformly, the $\Phi_k$ are convex and differentiable at $0$, so $\nabla\Phi_k(0)\to0$ and by (7.2) $\nabla F_k(0)\to0$. But $|\nabla F_k(0)|=\lambda_k^{-1}|\nabla f_k(x_k)|\ge\sqrt\delta$. $\square$

## 8. Proof of Theorem 2′

By Lemma 6 (a) and the maximal theorem $\||\nabla f|^2\|_{L^2}\le C\|f\|_{L^2}$. With (5.1) and Lemma 2, $\|E\|_{H^{1/2}}\le C(\|f\|_{L^2}+\||\nabla f|^2\|_{L^2})\le C\|f\|_{L^2}$. This is the left inequality, and Lemma 4 gives
$$\|G\|_{L^2}\le C\|E\|_{H^{1/2}}+C_2\sqrt{\varepsilon_0}\,\|f\|_{L^2}.\tag{8.1}$$
By Lemma 2 and Lemma 6 (b), $\|H\|_{L^2}\le C\||\nabla f|^2\|_{L^2}\le C_3\delta\|f\|_{L^2}+C_3k(\delta)\|G\|_{L^2}$. As $f=G-H$, the choice $\delta=1/(2C_3)$ gives for $\varepsilon_0\le\varepsilon(\delta)$
$$\|f\|_{L^2}\le C_4\|G\|_{L^2},\qquad C_4=2+2C_3k(\delta).$$
$\delta$, $k(\delta)$, $\varepsilon(\delta)$, $C_4$ are absolute constants. Insert (8.1) and take $\varepsilon_0$ so small that $C_4C_2\sqrt{\varepsilon_0}\le\frac12$. Then $\|f\|_{L^2}\le2C_4C\|E\|_{H^{1/2}}$. $\square$

Theorem 2 is the special case in which also $\|E\|_{C^4}\le\varepsilon_0$. If $E=0$, then $\rho_1=\rho_2$, i.e. $K_1=K_2$.

## 9. Theorem 1 and Corollary 3

**Theorem 1.** Let $r=1$ and let $\varepsilon_0'$ be the constant of Theorem 2′; take $\varepsilon_0\le\varepsilon_0'/2$. Let $\mathrm{per}_K\equiv L$. By the monotonicity of the perimeter of planar convex sets $2\pi(1-\varepsilon_0)\le L\le2\pi(1+\varepsilon_0)$. Let $K_1=tB$, $t=L/(2\pi)$; $\|\rho_1-1\|_{C^2}=|t-1|\le\varepsilon_0$. Then $E=\mathrm{per}_K-\mathrm{per}_{tB}=0$, so $K=tB$. $\square$

**Corollary 3.** Let $L$ be a 3-dimensional subspace. $K\cap L$ is an origin-symmetric convex body in $L$, $(1-\varepsilon_0)r(B\cap L)\subset K\cap L\subset(1+\varepsilon_0)r(B\cap L)$, and all its sections by 2-dimensional subspaces of $L$ have the same perimeter $c$. By Theorem 1 it is a ball, centred at $0$ by symmetry, of radius $c/(2\pi)$. Every point of $\mathbb R^n$ lies in some $L$, so $K$ is the ball of radius $c/(2\pi)$. $\square$

## 10. The hypothesis on $K_1$ is needed

**Proposition.** For every $\varepsilon\in(0,1/100)$ there are origin-symmetric convex bodies $K_1$ and $K_2^h$ ($0<h<h_0(\varepsilon)$) between $(1-\varepsilon)B$ and $(1+\varepsilon)B$ with
$$\|\rho_{K_2^h}-\rho_{K_1}\|_{L^2}\ge c(\varepsilon)h,\qquad\|\mathrm{per}_{K_2^h}-\mathrm{per}_{K_1}\|_{H^{1/2}}\le C(\varepsilon)h^2 .$$
So Theorem 2′ is false if $K_1$ is only assumed to satisfy $(1-\varepsilon_0)B\subset K_1\subset(1+\varepsilon_0)B$.

*Proof.* $K_1=B\cap\{|x_3|\le1-\varepsilon\}$, $K_2^h=\mathrm{conv}(K_1\cup\{\pm(1-\varepsilon+h)e_3\})$. For small $h$ this is $K_1$ with a flat cone of height $h$ on each of the two facets. The first inequality is clear. For the second use $p_i=1/\rho_i$; the length element is $\Lambda^*(p,p')=\sqrt{p^2+p'^2}/p^2$. Let $g=p_2-p_1$. It is supported in the cones over the facets, vanishes over their boundary, and $|g|+|\nabla g|\le C(\varepsilon)h$. On an arc of $C_u$ over a facet, $p_1=A\cos(s-s_1)$ is the gauge function of a straight line. Straight lines are extremals of the length, so $\Lambda^*_1-(\Lambda^*_2)'=0$ there, and $\int(\Lambda_1^*g+\Lambda_2^*g')=0$. So $E=X\Psi$ with $\Psi=\int_0^1(1-t)D^2\Lambda^*(p_1+tg,\partial_\tau(p_1+tg))[(g,\partial_\tau g)^2]\,dt$, $\|\Psi\|_*\le C(\varepsilon)h^2$, and Lemma 2 applies. $\square$

(The reason: the linearisation of the perimeter at $K_1$ is a Funk transform with the weight $p_1''+p_1$, which vanishes on facets. I did not examine whether $E\in C^4$ in this example, and I do not expect it because of the planes through the apex; so the example says nothing about variants in which $\|E\|_{C^4}$ is assumed to be small. In Theorem 2′ itself only $|\nabla^2\rho_1|\le\varepsilon_0$ a.e. is used.)

## 11. Remarks

* **Where convexity is used.** In Lemma 1 (b), i.e. $D^2F\le I$ after the blow-up. It selects the branch $D^2\Phi\ge0$ of $\det D^2\Phi=1$, on which Jörgens' theorem holds. This is consistent with the known failure without convexity.
* **Why $C^2$-smallness is easier.** If $|\nabla^2f|\le\varepsilon$, then $\||\nabla f|^2\|_{L^2}\le C\varepsilon\|f\|_{L^2}$, so $H$ is a small perturbation and Lemma 5 is not needed.
* **$H$ is really of the same size as $f$.** In the flat model $G=F+\frac12S(\nabla F\otimes\nabla F)$, $\Delta G=\Delta F-\det D^2F$: for an isolated facet, $F=-(b-\frac12|y|^2)_+$, one gets $G=\frac12F$; for an isolated vertex, $F=\frac12(\alpha-|y|)_+^2$, one gets $\|F\|_2/\|G\|_2=0.566$. Moreover $\|F\|_{L^2}\le C\|G\|_{L^2}$ is invariant under $F\mapsto\lambda^2F(\cdot/\lambda)$, so it cannot be obtained by taking $\varepsilon_0$ small.
* **The constants** are absolute but not explicit, since Lemma 6 (b) is proved by compactness.
* **Not covered:** two bodies that are both only Hausdorff close to the ball. By Section 10 their uniqueness cannot follow from an estimate of this form.

## 12. Checks (floating point, evidence only)

* `check_formulas.py`: the formula for $\beta_{l,m}$ ($l\le40$), Lemma 3 for a random even polynomial, and the expansion (5.1) hold up to rounding errors ($<10^{-14}$).
* `polytope_sections.cpp`: exact perimeters of all central sections and spherical harmonics up to degree 200, $K_1=B$, for 15 bodies: polytopes with 80 to 2000 facets, the ball with 6 to 300 facets cut off, hulls of the ball and 12 to 300 points. The ratio $\|\rho_2-1\|_{L^2}/\|E\|_{H^{1/2}}$ is between $0.106$ and $0.385$, also when $\sup|\rho_2-1|$ decreases from $0.05$ to $0.0016$. (For infinitesimal smooth perturbations it is between $0.159$ and $0.200$; the values for facets and vertices agree with the factors $2$ and $0.566$ of Section 11.)
* `check_polytopes.py`: the flat model for periodic piecewise linear $\Phi$ with 1 to 100 facets per cell: $\|F\|_2/\|G\|_2$ between $0.67$ and $1.16$.
* `worst_radial.py`: numerical maximisation of $\|F\|_2/\|G\|_2$ in the flat model over radial convex $\Phi$: largest value found $2.6$, stable under refinement (80 to 640 parameters). So the inequality of step 3 of the route has no visible tendency to fail.
* `check_sharpness.py`: the example of Section 10 with $\varepsilon=0.02$: $\|f\|_2/h\to0.207$, $\|E\|_{H^{1/2}}/h^2\to22.99$ for $h=4\cdot10^{-3},\dots,1.25\cdot10^{-4}$.

## 13. Literature (searched after the proofs were written, 06:43–06:45 PT)

* Alfonseca, Nazarov, Ryabogin, Yaskin, *Analysis and geometry near the unit ball* (2023), Problems 3 and 4: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball"; closeness to the ball is measured there in the Hausdorff distance (Section 2). Theorem 1 answers Problem 3 in such a neighbourhood. Yaskin (2010): polytopes. Howard, Nazarov, Ryabogin, Zvavitch: $C^1$ bodies of revolution. Rusu (2008): analytic deformations of the ball. Ryabogin, Yaskin (2013): counterexamples without symmetry.
* The theorem of Jörgens for generalised solutions is due to Caffarelli (see Caffarelli–Li, Comm. Pure Appl. Math. 56 (2003); quoted as "Caffarelli extended this result to viscosity solutions" in arXiv:2304.12060). The proof in Section 6 is the classical planar argument with the variable $\xi=y+\nabla\Phi$, written for generalised solutions; I did not need the source.
* arXiv and web searches for perimeters of central sections near the ball gave no further result. *Verdict:* Theorems 1, 2 (and 2′) and Corollary 3 are new as far as I can tell. The case in which both bodies are close to the ball in $C^2$ was known before.

## 14. Disclosure

06:20 PT: `/tmp/work/RULES_BLIND2.md` and `blind_statements_A.md`. 06:41 PT, after the first version: the sheets N114 and N115 (they contain the theorem for bodies $C^2$-close to the ball and the remark that a curvature bound is missing in the general case). No other file of the target folder, no hints, no forbidden folder. The file name `MAIN_READY.txt` in this folder was visible to me in a list of modified files; I did not open it. At 06:47 PT, when the report was complete, a `git status` for this folder also showed me the file name `audit_hostile_A.md`; I did not open it. No search result showed text from an older copy of this repository.

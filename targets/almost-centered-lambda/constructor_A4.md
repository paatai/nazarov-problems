Curated by Paata Ivanisvili

# N029, question (b) for bodies other than balls: the order in $\lambda$ is $1$ or $\lambda^2$, and the change takes place at the critical exponent $p_0(K)$ of the centred operator

Problem: N029 (Ivanisvili--Jaye--Nazarov 2017, §1.1). Role: constructor A, eighteenth pass, 22 December 2026. Fourth file of this target.

**Status: PROVED (constructor's claim; not yet audited).** Let $\varepsilon^*_K(p,\lambda)$ be the best constant in $\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p$, and let $p_0(K)=\sup\{p:\varepsilon_K^*(p,0)>0\}$ be the critical exponent of the centred operator (N023; $\frac n{n-2}\le p_0(K)$ for $n\ge3$, with equality for balls; $p_0(K)>\frac n{n-2}$ for example for cubes). As $\lambda\to0$:

| | $p<p_0(K)$ | $p>p_0(K)$ |
|---|---|---|
| $\partial K$ of class $C^3$ | order $1$ | order $\lambda^2$, exactly |
| $K$ a polytope (cubes) | order $1$ | between $\lambda^2$ and $\lambda^2\log\frac1\lambda$ |

So the answer to "is $\lambda^2$ sharp for every body and $p>\frac n{n-2}$?" is: no for $\frac n{n-2}<p<p_0(K)$ (for cubes this interval is not empty, and there the gain does not decay), yes for $p>p_0(K)$ if $K$ is smooth, and yes up to a logarithm if $K$ is a polytope. At $p=p_0(K)<\infty$ the order is between $\lambda^2$ and $\lambda$.

## 1. Claims (self-contained)

Notation: $K\subset\mathbb R^n$ centrally symmetric convex body, $A_rf(x)=|rK|^{-1}\int_{x+rK}f$, $M_\lambda f(x)=\sup\{A_rf(a):r>0,\|x-a\|_K\le\lambda r\}$ for $f\ge0$. $\mathcal S_K$ is the set of $0\le F\in L^1_{\rm loc}(\mathbb R^n)$ with $A_rF\le F$ a.e. for all $r>0$, and $\hat F(x)=\lim_{r\to0}A_rF(x)$.

> **Theorem 1.** If $\partial K\in C^3$ and $p>p_0(K)$, then $c\lambda^2\le\varepsilon^*_K(p,\lambda)\le C\lambda^2$ for $0<\lambda\le1$, with $c,C>0$ depending only on $K,p$.

> **Theorem 2.** If $K$ is a polytope and $p>p_0(K)$, then $c\lambda^2\le\varepsilon^*_K(p,\lambda)\le C\lambda^2\log\frac2\lambda$ for $0<\lambda\le1$.

> **Proposition 3.** (a) For $F\in\mathcal S_K$, $\hat F(x)\in[0,\infty]$ exists for all $x$, $\hat F=F$ a.e., $A_rF\le\hat F$ everywhere. (b) If $\partial K\in C^3$ and $0<\theta<1$, then $M_\lambda(F^\theta)\le(1+C\lambda^2)\hat F^\theta$ everywhere for all $F\in\mathcal S_K$, $0\le\lambda\le\lambda_0$, with $C,\lambda_0$ depending only on $K,\theta$. (c) If $K$ is a polytope, the same with $\lambda^2\log\frac1\lambda$.

## 2. Ledger, idea

| # | Claim | Tag |
|---|---|---|
| C1 | Proposition 3(a) | [proved], §3 (known in substance) |
| C2 | Lemma 4 (shift inequality for $\mathcal S_K$), smooth bodies and polytopes | [proved], §4, §6 |
| C3 | Proposition 3(b), (c) | [proved], §5, §6 |
| C4 | Theorems 1, 2: from fixed points to almost fixed points by compactness | [proved], §7 |
| C5 | lower bound $c\lambda^2$; the case $p<p_0(K)$ | first file; definition of $p_0(K)$ |

**The idea.** For $p>p_0(K)$ there are functions that are almost fixed by $M_0$ in $L^{p_1}$, $p_0(K)<p_1<p$. Take the power $f=F^{p_1/p}$ of such a function. For $F\in\mathcal S_K$ compare the average over $x+v+rK$, $\|v\|\le\lambda r$, with $F(x)$. The body $v+K$ is $(1-\lambda)K$ plus a thin layer. The average over $(1-\lambda)K$ is at most $F(x)$. The layer can be swept from the interior of $K$ by a non-negative function $\Psi$ with $\Delta\Psi=\mathbf 1_{\rm layer}-\lambda h$, $h$ bounded, $\Psi=0$ outside $v+K$. As $F$ is superharmonic, the excess is at most $C\lambda\cdot$(mean oscillation of $F$ on $x+v+rK$). The concave power $\theta=\frac{p_1}p$ gains $c\cdot$(oscillation)$^2$. The sum is at most $C\lambda^2$. For polytopes $h$ is unbounded like $\operatorname{dist}(\cdot,\text{edges})^{-1}$; this function is in $L^2$ up to a logarithm.

## 3. Preliminaries

If $T$ is linear and invertible, $M^{TK}_\lambda(f\circ T^{-1})=(M_\lambda^Kf)\circ T^{-1}$. So we may and do assume that $\int_Kw_iw_jdw=|K|\delta_{ij}$; the properties "$C^3$" and "polytope" are preserved. Constants $C,c$ depend on $K$ and later on $\theta,p$.

*Proof of Proposition 3(a).* Let $\phi_\epsilon$ be radial mollifiers and $F_\epsilon=F*\phi_\epsilon$. Then $A_rF_\epsilon\le F_\epsilon$ everywhere, and Taylor's formula, $r\to0$, gives $\Delta F_\epsilon\le0$. So $\Delta F\le0$ in the sense of distributions, and $F$ has a superharmonic representative $\tilde F$, lower semicontinuous, with $F_\epsilon\uparrow\tilde F$ as $\epsilon\downarrow0$. From $A_rF_\epsilon(x)\le F_\epsilon(x)\le\tilde F(x)$ we get $A_rF(x)\le\tilde F(x)$, and lower semicontinuity gives $\liminf_{r\to0}A_rF(x)\ge\tilde F(x)$. So $\hat F=\tilde F$. ∎

If $F$ is replaced by $F_\epsilon$ in an inequality between $A_1F(v)$, $\hat F(0)$ and integrals over bounded sets, we can let $\epsilon\to0$ at the end, because $F_\epsilon\to F$ in $L^1_{\rm loc}$ and $F_\epsilon(0)\uparrow\hat F(0)$. So in the proofs of the next lemma we may assume that $F$ is smooth, $F\in\mathcal S_K$.

## 4. The shift inequality for smooth bodies

**Lemma 4.** Let $\partial K\in C^3$. There is $C$ such that for $F\in\mathcal S_K$, $\hat F(x)<\infty$, $r>0$, $0\le\lambda\le\frac12$ and $\|v\|_K\le\lambda r$
$$A_rF(x+v)\le\hat F(x)+\frac{C\lambda}{|rK|}\int_{x+v+rK}|F(y)-\hat F(x)|\,dy .\tag{4.1}$$

*Proof.* We may assume $x=0$, $r=1$, $F$ smooth; $a=F(0)$, $\mu=-\Delta F\ge0$. Let $K_t=tv+(1-\lambda+t\lambda)K$, $0\le t\le1$. Then $K_0=(1-\lambda)K$, $K_1=v+K$, and $K_t=K_s+(t-s)(v+\lambda K)$ for $s<t$; as $0\in v+\lambda K$, $K_s\subset K_t$. The support function of $K_t$ is $h_{K_0}+t\,(\langle v,\cdot\rangle+\lambda h_K)$. So $\partial K_t$ moves with the normal speed $\tau(\nu)=\langle v,\nu\rangle+\lambda h_K(\nu)\ge0$, $\nu$ the outer normal, and
$$\int_{K_1}(F-a)=\int_{K_0}(F-a)+\int_0^1\int_{\partial K_t}(F-a)\,\tau\,dS\,dt,\qquad\int_{K_0}(F-a)\le0,\tag{4.2}$$
the last because $A_{1-\lambda}F(0)\le F(0)$.

*Claim:* for every $t$ there is a Lipschitz function $\Psi_t\ge0$, zero outside $K_t$, with $\Delta\Psi_t=\tau\,dS|_{\partial K_t}-\lambda h_t$ in the sense of distributions, where $h_t$ is zero outside $K_t$ and $|h_t|\le C$.
The bodies $K_t$ are translates of $\varrho K$, $\varrho\in[\frac12,1]$; so we describe $\Psi$ for a body $L=tv+\varrho K$. Let $d(y)=\operatorname{dist}(y,\partial L)$, $y\in L$. Since $\partial L\in C^3$, there is $\delta>0$, depending on $K$, with $d\in C^3(\{y\in L:d(y)\le\delta\})$ (with bounds that depend on $K$). There the nearest boundary point is $\xi=y-d\nabla d$ and the outer normal at $\xi$ is $\nu=-\nabla d(y)$. As $h_L(\nu)=\langle\xi,\nu\rangle$ and $h_L=t\langle v,\cdot\rangle+\varrho h_K$, the function $T(y)=\tau(\nu(\xi(y)))$ is
$$T=\langle v,-\nabla d\rangle+\tfrac\lambda\varrho\bigl(\langle y-d\nabla d,-\nabla d\rangle-t\langle v,-\nabla d\rangle\bigr).$$
So $T\in C^2$, with $C^2$ norm $\le C\lambda$ (since $|v|\le C\lambda$), and $T\ge0$. Let $\chi\in C^\infty(\mathbb R)$, $\chi=1$ on $[0,\frac\delta2]$, $\chi=0$ on $[\delta,\infty)$, $0\le\chi\le1$, and $\Psi=d\,T\,\chi(d)$ in $L$, $\Psi=0$ outside. Then $\Psi\ge0$ is Lipschitz, $C^2$ up to the boundary inside, with $|\Delta\Psi|\le C\lambda$ there, $\Psi=0$ and $-\partial_\nu\Psi=T=\tau$ on $\partial L$. This is the claim.

Since $F$ is smooth, $\int_{\partial K_t}(F-a)\tau\,dS=\int(F-a)\,d(\Delta\Psi_t)+\lambda\int h_t(F-a)=-\int\Psi_t\,d\mu+\lambda\int h_t(F-a)\le C\lambda\int_{K_t}|F-a|$. Insert this in (4.2); $K_t\subset K_1=v+K$. ∎

## 5. Proof of Proposition 3(b)

Let $x=0$, $r=1$ (dilations), $a=\hat F(0)$. If $a=\infty$ there is nothing to prove; if $a=0$, then $F=0$ a.e. Let $a=1$ (homogeneity), $\|v\|_K\le\lambda$, $m=A_1F(v)$. As $v+K\subset(1+\lambda)K$, $m\le(1+\lambda)^nA_{1+\lambda}F(0)\le(1+\lambda)^n\le2$ for small $\lambda$. If $m=0$, then $A_1(F^\theta)(v)=0$. Let $m>0$, $z=\frac{F-m}m\ge-1$ on $v+K$, and let a bar denote averages over $v+K$; $\bar z=0$. By the elementary inequality $(1+z)^\theta\le1+\theta z-c_\theta\frac{z^2}{1+|z|}$, $z\ge-1$,
$$A_1(F^\theta)(v)\le m^\theta(1-c_\theta Q),\qquad Q=\overline{\Bigl(\frac{z^2}{1+|z|}\Bigr)}\ge\frac{\zeta^2}{1+\zeta},\quad\zeta=\overline{|z|}\le2,\tag{5.1}$$
where the lower bound of $Q$ is the Cauchy--Schwarz inequality. If $m\le1$, the right side is $\le1$. If $m>1$, (4.1) gives $m-1\le C\lambda\,\overline{|F-1|}\le C\lambda(m\zeta+m-1)$, hence $m-1\le4C\lambda\zeta$ if $C\lambda\le\frac12$. So
$$A_1(F^\theta)(v)\le(1+4C\lambda\zeta)\bigl(1-\tfrac{c_\theta}3\zeta^2\bigr)\le1+4C\lambda\zeta-\tfrac{c_\theta}3\zeta^2\le1+\frac{12C^2}{c_\theta}\lambda^2 .\qquad∎$$

## 6. Polytopes: proof of Proposition 3(c)

Let $K$ be a polytope with facets $H$, outer unit normals $\nu_H$; $n\ge2$ (for $n=1$ every $K$ is an interval and §§4--5 apply). For $L=tv+\varrho K$ as in §4 let $E_L$ be the union of the faces of dimension $\le n-2$ of $L$ and $\rho_H(y)=h_L(\nu_H)-\langle y,\nu_H\rangle\ge0$, $y\in L$.

**Construction of $\Psi$.** Let $D$ be a regularized distance to $E_L$: $D\approx\operatorname{dist}(\cdot,E_L)$, $D\in C^\infty(\mathbb R^n\setminus E_L)$, $|\nabla D|\le C$, $|D^2D|\le C/D$. *There is $\kappa>0$, depending only on $K$, such that for $y\in L\setminus E_L$ at most one facet has $\rho_H(y)\le\kappa D(y)$.* Indeed, let $H\ne H'$. If $L\cap\{\rho_H=0\}\cap\{\rho_{H'}=0\}$ is empty, then $\max(\rho_H,\rho_{H'})\ge c$ on $L$. If not, it is a face of dimension $\le n-2$, and by Hoffman's error bound for linear inequalities $\operatorname{dist}(y,E_L)\le C\max(\rho_H(y),\rho_{H'}(y))$. Let $\eta\in C^\infty(\mathbb R)$, $0\le\eta\le1$, $\eta=1$ on $(-\infty,\frac12]$, $\eta=0$ on $[1,\infty)$, and with $\tau_H=\tau(\nu_H)\in[0,C\lambda]$
$$\Psi=\sum_H\tau_H\,\rho_H\,\eta\Bigl(\frac{\rho_H}{\kappa D}\Bigr)\ \text{in }L\setminus E_L,\qquad\Psi=0\ \text{elsewhere}.$$
At most one term is not zero at each point. $\Psi\ge0$; $\Psi$ is Lipschitz, because $\rho_H\le\kappa D$ where $\eta\ne0$; $\Psi=0$ on $\partial L$ and its inward normal derivative on the facet $H$ is $\tau_H$. In the interior $|\Delta\Psi|\le C\lambda/D$, which is locally integrable, since $\dim E_L\le n-2$. As $E_L$ has $(n-1)$-dimensional measure zero and $\Psi$ is Lipschitz, no further singular part appears: $\Delta\Psi=\tau\,dS|_{\partial L}-\lambda h$ with $|h|\le C/D$ in $L$. As in §4 we get for smooth $F\in\mathcal S_K$, $a=F(0)$, and then for all $F\in\mathcal S_K$ with $a=\hat F(0)<\infty$
$$\int_{v+K}(F-a)\le C\lambda\int_0^1\int_{K_t}\frac{|F-a|}{D_t}\,dy\,dt,\qquad D_t(y)=\operatorname{dist}(y,E_{K_t}).\tag{6.1}$$
(For the passage to the limit note that $F_\epsilon\uparrow\hat F$ and that $D_t^{-1}F$ is integrable by (6.2) below.)

**The part near the edges.** Let $\Lambda\ge1$, $\Lambda\lambda\le\frac12$ and $\sigma_t=\mathbf 1_{K_t}\mathbf 1_{D_t<\Lambda\lambda}D_t^{-1}dy$. *Claim:*
$$\int F\,d\sigma_t\le C\Lambda\lambda\log\tfrac1\lambda\,\hat F(0).\tag{6.2}$$
Let $\Gamma(y)=|y|^{2-n}$ for $n\ge3$. In the plane perpendicular to a face of dimension $n-2$ the function $D^{-1}$ has the integral $C\Lambda\lambda$ over the disc of radius $\Lambda\lambda$. So $\Gamma*\sigma_t(\xi)\le C\Lambda\lambda\int_{E}(|e-\xi|+\Lambda\lambda)^{2-n}de+C\Lambda\lambda\le C\Lambda\lambda\log\frac1\lambda$. Let $\varpi$ be the uniform probability measure on a ball $B(0,R)$ that contains $2K$. $\Gamma*\varpi\ge c$ on $2K$, so $\Gamma*\sigma_t\le A\,\Gamma*\varpi$ on the support of $\sigma_t$ with $A=C\Lambda\lambda\log\frac1\lambda$, hence everywhere (domination principle); also $\sigma_t(\mathbb R^n)\le A$. A superharmonic $F\ge0$ is $b+\Gamma*\mu$ with $b\ge0,\mu\ge0$; so $\int Fd\sigma_t\le A\int Fd\varpi\le A\hat F(0)$. For $n=2$ all $F\in\mathcal S_K$ are constant (positive superharmonic functions in the plane), and Proposition 3 is trivial.

**End of the proof.** Let $a=1$, and $m,z,Q$ as in §5, $m>1$. In (6.1) the region $D_t<\Lambda\lambda$ contributes at most $C\Lambda\lambda^2\log\frac1\lambda$ by (6.2) (applied to $F$ and to the constant $1$). In $D_t\ge\Lambda\lambda$ we use $|F-1|\le m|z|+(m-1)$ and
$$\int_{K_t\cap\{D_t\ge\Lambda\lambda\}}\frac{|z|}{D_t}\le\Bigl(\int_{K_t\cap\{D_t\ge\Lambda\lambda\}}D_t^{-2}\Bigr)^{1/2}\Bigl(\int_{|z|\le1}z^2\Bigr)^{1/2}+\frac1{\Lambda\lambda}\int_{|z|>1}|z|\le C\bigl(\log\tfrac1\lambda\bigr)^{1/2}Q^{1/2}+\frac C{\Lambda\lambda}\,Q ,$$
because $\frac{z^2}{1+|z|}\ge\frac12\min(z^2,|z|)$. Hence $m-1\le C\Lambda\lambda^2\log\frac1\lambda+C\lambda(\log\frac1\lambda)^{1/2}Q^{1/2}+\frac C\Lambda Q+C\lambda(m-1)$. The last term is absorbed. Insert this in (5.1), $m^\theta\le m$, and choose $\Lambda$ (depending on $K,\theta$) so large that $\frac{2C}\Lambda\le\frac{c_\theta}4$; note $Q\le2$. Then $A_1(F^\theta)(v)\le1+C\lambda^2\log\frac1\lambda+C\lambda(\log\frac1\lambda)^{1/2}Q^{1/2}-\frac{c_\theta}2Q\le1+C'\lambda^2\log\frac1\lambda$ for small $\lambda$. ∎

## 7. Proof of Theorems 1 and 2

The lower bounds are Theorem 1 of the first file. Let $\omega(\lambda)=\lambda^2$ if $\partial K\in C^3$ and $\omega(\lambda)=\lambda^2\log\frac1\lambda$ if $K$ is a polytope. Let $p>p_0(K)$, $p_1\in(p_0(K),p)$, $\theta=\frac{p_1}p$, and let $C,\lambda_0$ be the constants of Proposition 3 for this $\theta$, $(1+\lambda_0)^n\le2$. Fix $0<\lambda\le\lambda_0$. As $\varepsilon_K^*(p_1,0)=0$, there are $f_j\ge0$ with $\|f_j\|_{p_1}=1$, $\|M_0f_j\|_{p_1}\to1$. Let $g_j=M_0f_j-f_j\ge0$ a.e. From $(f+g)^{p_1}\ge f^{p_1}+g^{p_1}$ we get $\delta_j:=\|g_j\|_{p_1}\to0$; we may assume $\delta_j>0$ (replace $\delta_j$ by a larger null sequence). Let
$$X_j=\{x:\ M_\lambda(f_j^\theta)(x)>(1+2C\omega(\lambda))f_j(x)^\theta\}.$$

**Claim:** $\int_{X_j}f_j^{p_1}\to0$. Suppose that this is false; then, for a subsequence, $\int_{X_j}f_j^{p_1}\ge c_1>0$. $M_1$ is bounded on $L^{p_1}$, so for $Y_j=\{M_1g_j>\sqrt{\delta_j}f_j\}$ we have $\int_{Y_j}f_j^{p_1}\le\delta_j^{-p_1/2}\int(M_1g_j)^{p_1}\le C\delta_j^{p_1/2}\to0$. Hence there are $x_j\in X_j\setminus Y_j$ with $0<f_j(x_j)<\infty$, $M_0f_j(x_j)=f_j(x_j)+g_j(x_j)$ and $g_j(x_j)\le M_1g_j(x_j)$. Choose $r_j>0$, $v_j\in\lambda K$ with $A_{r_j}(f_j^\theta)(x_j+r_jv_j)>(1+2C\omega(\lambda))f_j(x_j)^\theta$ and put $F_j(y)=f_j(x_j+r_jy)/f_j(x_j)$, $G_j(y)=g_j(x_j+r_jy)/f_j(x_j)$. Then
(i) $A_sF_j\le F_j+G_j$ a.e., for all $s>0$; (ii) $A_sF_j(0)\le1+\sqrt{\delta_j}$ for all $s>0$; (iii) $A_RG_j(0)\le\sqrt{\delta_j}$ for all $R>0$; (iv) $A_1(F_j^\theta)(v_j)>1+2C\omega(\lambda)$.

*Compactness in $L^1_{\rm loc}$.* By (ii) $\int_{RK}F_j\le2|RK|$. Let $0\le\varphi\in C_c^\infty$, $\varphi=1$ on $RK$. By (i) $|F_j-A_sF_j|\le(F_j-A_sF_j+G_j)+G_j$, so $\int_{RK}|F_j-A_sF_j|\le\int(\varphi-A_s\varphi)F_j+2\int\varphi G_j\le C_\varphi s^2+C_\varphi\sqrt{\delta_j}$ for $s\le1$. For fixed $s$ the functions $A_sF_j$ are relatively compact in $L^1(RK)$, since $\|A_sF(\cdot+h)-A_sF\|_{L^1(RK)}\le\|F\|_{L^1((R+s+1)K)}\,|sK|^{-1}\|\mathbf 1_{sK}(\cdot+h)-\mathbf 1_{sK}\|_1$. So $(F_j)$ is relatively compact in $L^1(RK)$ for every $R$.
Pass to a subsequence with $F_j\to F$ in $L^1_{\rm loc}$ and $v_j\to v\in\lambda K$. By (i), (iii) $A_sF\le F$ a.e. for all $s$: $F\in\mathcal S_K$. By (ii) $A_sF(0)\le1$, so $\hat F(0)\le1$. As $|a^\theta-b^\theta|\le|a-b|^\theta$, $F_j^\theta\to F^\theta$ in $L^1_{\rm loc}$, and (iv) gives $A_1(F^\theta)(v)\ge1+2C\omega(\lambda)$. But by Proposition 3 $A_1(F^\theta)(v)\le(1+C\omega(\lambda))\hat F(0)^\theta\le1+C\omega(\lambda)$, a contradiction. This proves the claim.

**Conclusion.** Let $\mathsf f_j=f_j^\theta$, so $\|\mathsf f_j\|_p^p=\|f_j\|_{p_1}^{p_1}=1$. The inclusion $x+v+rK\subset x+(1+\lambda)rK$ and Jensen's inequality give $M_\lambda\mathsf f_j\le(1+\lambda)^nM_0\mathsf f_j\le2(M_0f_j)^\theta$,
$$\int(M_\lambda\mathsf f_j)^p\le(1+2C\omega(\lambda))^p\int f_j^{p_1}+2^p\int_{X_j}(f_j+g_j)^{p_1},$$
and the last integral tends to $0$. So $\varepsilon_K^*(p,\lambda)\le2C\omega(\lambda)$ for $\lambda\le\lambda_0$. For $\lambda_0<\lambda\le1$ use $\varepsilon^*_K(p,\lambda)\le\varepsilon^*_K(p,1)<\infty$. ∎

## 8. Sanity checks and remarks

1. *Linear functions.* If $F$ is close to $1+\epsilon\langle e,y\rangle$ on $K$, both sides of (4.1) exceed $1$ by amounts of the order $\lambda\epsilon$, and $Q\approx\epsilon^2$. The maximum of $\lambda\epsilon-c\epsilon^2$ is of the order $\lambda^2$. So the bound is attained for strictly superharmonic functions such as $(1+|x|^2)^{-\alpha/2}$ for balls (first file).
2. *Equilibrium potentials.* If $F=1$ on $K$ and $F<1$ outside, then $m\le1$, although $F$ has a kink on $\partial K$. In Lemma 4 the kink contributes $-\int\Psi_td\mu\le0$, with the right sign.
3. *Why $p_0(K)$ and not $\frac n{n-2}$.* For $p<p_0(K)$ $M_\lambda f\ge M_0f$ already has a gain that does not depend on $\lambda$. For $n\ge3$ the coincidence $p_0(K)=\frac n{n-2}$ is equivalent to $M_0$ having non-zero fixed points in $L^p$ for all $p>\frac n{n-2}$ (N023), which is true for balls and false for cubes.
4. *The question about $(1+|x|^2)^{-\alpha/2}$.* If $\int_Kw_iw_j=|K|\delta_{ij}$ and $|x|^{-\beta}\in\mathcal S_K$ for some $\beta>0$, then for $p>\frac n\beta$ and $\frac np<\alpha<\beta$ the function $f=(1+|x|^2)^{-\alpha/2}$ satisfies $M_\lambda f\le(1+C\lambda^2)f$ for every such $K$, without a logarithm: for $r\le c(1+|x|)$ use Taylor's formula, for larger $r$ the strict inequality in Jensen's inequality for the power $\alpha/\beta$. We do not know for which $K$ and $\beta$ the hypothesis holds; it fails for $\beta$ near $n-2$ if $p_0(K)>\frac n{n-2}$. The approach of this file does not need it.
5. *The logarithm for polytopes.* It comes from points $x$ and radii $r$ for which $F$ has dipole-like oscillations at many scales near the edges of $x+rK$. For a fixed $F$ this can happen only for few $x$, so the logarithm is probably not necessary in Theorem 2.

## 9. Match with the sheet

Question (b): "What is the quantitative behaviour of $\varepsilon^*(n,p,\lambda)$ as $\lambda\to0$?" For smooth bodies the answer is now complete except at the single exponent $p=p_0(K)$: order $1$ below it, order $\lambda^2$ above it. For polytopes the same up to a factor $\log\frac1\lambda$ above $p_0(K)$. The value of $p_0(K)$ is a question about the centred operator (N023); for balls $p_0=\frac n{n-2}$.

## 10. Literature

No paper with a quantitative dependence on $\lambda$ is known to us (searches of 22 December 2026, see the first and third files). Proposition 3(a) is standard. The exponents $p_0(K)$, $q_0(K)$ are due to Zbarsky (arXiv:1908.08487). *Verdict:* Theorems 1, 2 and Proposition 3(b), (c): NEW AS FAR AS WE CAN TELL.

## 11. The steps an auditor should attack hardest

1. §4: that $\Psi_t\ge0$ and that the surface term has the density $\tau$ exactly; the sign of $\int(F-a)d(\Delta\Psi_t)=-\int\Psi_td\mu$.
2. §4, (4.2): $\int_{K_0}(F-a)\le0$ uses $A_{1-\lambda}F(0)\le\hat F(0)$, the only place where $\mathcal S_K$ is used and not only superharmonicity.
3. §6: the function $\Psi$ near $E_L$ (no singular part of $\Delta\Psi$ on $E_L$) and (6.2).
4. §7: the limit function is in $\mathcal S_K$ with $\hat F(0)\le1$; the choice of $x_j$ outside $Y_j$.

## 12. Proposed sheet text (LaTeX)

```latex
\item[(xii)] \emph{Question (b) for other bodies} (eighteenth pass). Let $p_0(K)$ be the supremum of the exponents $p$ for which $\varepsilon^*(n,p,0)>0$, that is, for which the
centered operator of $K$ has a gain (problem sheet N023; $p_0(K)=\frac n{n-2}$ for balls, $p_0(K)>\frac n{n-2}$ for cubes, $n\ge3$). For $p<p_0(K)$ the gain does not decay as
$\lambda\to0$. If the boundary of $K$ is of class $C^3$ and $p>p_0(K)$, then $\varepsilon^*_K(n,p,\lambda)\asymp_{K,p}\lambda^2$; if $K$ is a polytope and $p>p_0(K)$, then
$c\lambda^2\le\varepsilon^*_K(n,p,\lambda)\le C\lambda^2\log\frac2\lambda$. Upper bound: let $F$ be a fixed point of $M_0$, $0<\theta<1$. The average of $F$ over $x+v+rK$, $\|v\|_K\le\lambda r$,
exceeds $F(x)$ by at most $C\lambda$ times the mean oscillation of $F$ on this body, because the layer $(v+K)\setminus(1-\lambda)K$ can be swept from the interior of $K$ and $F$ is
superharmonic; the concave power $F^\theta$ gains a multiple of the square of the oscillation; so $M_\lambda(F^\theta)\le(1+C\lambda^2)F^\theta$. Almost fixed points of $M_0$ in $L^{p_1}$,
$p_0(K)<p_1<p$, are treated by a compactness argument.
```

## Errata after the audit (22 December 2026, 06:53 PT; the text above is unchanged, md5 ea1641d0172aafbf69b53a937e2ee4a0)

No mathematical correction. Wording and references:

1. *Empty case.* The statements for $p>p_0(K)$ are empty if $p_0(K)=\infty$: this is so for $n\le2$, and for $n\ge3$ it is not known whether it can happen. The table and §9 are to be read with this condition.
2. *Other exponents.* A gain for *every* $p<p_0(K)$ is not contained in the definition of $p_0(K)$; it follows from Jensen's inequality, applied to powers of $f$ (`blind_reconstruction_A4.md`, Section 5, Step 0; also in N023). That there is no gain at $p=p_0(K)$ is part of the theorem of N023.
3. *§8, remark 4* uses $(1+|x|^2)^{-\beta/2}\in\mathcal S_K$. This function is $|x|^{-\beta}$ convolved with a positive multiple of $(1+|x|^2)^{-(2n-\beta)/2}$, and $\mathcal S_K$ is closed under such convolutions.
4. *§12:* the item on the sheet is (xvi); (xii) was taken.

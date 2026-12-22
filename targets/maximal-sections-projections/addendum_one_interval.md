Curated by Paata Ivanisvili

# Addendum: one interval of directions in every dimension (positive kernel)

22 December 2026, 12:31–12:36 PT, written by the recorder. State of knowledge: `constructor_A2.md` = [A2], `constructor_A3.md` = [A3], both blind reconstructions, and one sentence in the first version of `audit_hostile_A3.md` ("it seems that … for every $d\ge4$ the quadratic term in the second-order equation has a positive kernel"). The proof in Section 6 of `audit_hostile_A3.md` was opened only after this text was finished; after that, this paragraph, the hypothesis of Lemma A (it said $d\ge5$) and Section 4 were changed or added, nothing else.

> **Theorem A.** Let $d\ge7$ and $0<S_0<S_1<1$. There is $g_0\in C^\infty[0,1]$, constant near $0$, with $\operatorname{Var}g_0(St)=\frac1{1-S^2}$ and $g_0(S)-\mathbb E\,g_0(St)>0$ for $S_0\le S\le S_1$.

For $3\le d\le6$ this is [A2, Lemmas 8 and 9]. By [A2, Theorem 2] it follows that **[A2, Theorem 1] holds for every $d\ge3$, with the set of directions $\{a_0\le|\langle u,e\rangle|\le a_1\}$, and [A2, Theorem 3] for every $k\ge2$.**

**Notation.** $\alpha=\frac{d-2}2$, $\rho(t)=c(1-t^2)^{\alpha-1}$, $\mathcal A h(S)=\mathbb E\,h(St)$, $T(z)=\int_z^1\rho$ for $0\le z\le1$, $T(z)=0$ for $z\ge1$, $\theta=S\frac d{dS}$, $q=(1-S^2)^{-1}$, $\mathcal B_d=\mathcal A^{-1}$ as in [A3]. For smooth $g$, constant near $0$: $G=\theta g$, $\varphi=g-\mathcal Ag$, $\mathcal V(g)=\mathcal A(g^2)-(\mathcal Ag)^2$. Let $\mathcal Th(S)=\int_0^ST(z/S)h(z)\frac{dz}z$; since $\mathcal Th=\mathcal A[\int_0^{\cdot}h\frac{dz}z]$, we have $\theta\mathcal Th=\mathcal Ah$.

## 1. The kernel

**Lemma A.** *Let $d\ge4$. For $0<x<y$ there is a function $k_{x,y}\ge0$ on $(y,\infty)$, bounded for $a\le x<y<S\le b$ for every $0<a<b$, such that*
$$T(\tfrac yS)\big[T(\tfrac xS)-T(\tfrac xy)\big]=\int_y^ST(\tfrac zS)\,k_{x,y}(z)\,\frac{dz}z\qquad(S>y).\tag{1}$$

*Proof.* Use the variable $v=S^{-2}$, $\partial=\frac d{dv}$, $V=y^{-2}$, and $W^{-a}F(v)=\frac1{\Gamma(a)}\int_v^\infty(v'-v)^{a-1}F(v')dv'$, $W^0=\mathrm{id}$. Substituting $v'=v/t^2$ we get
$$v^{-1/2}\mathcal Ah=\tfrac c2\,\Gamma(\alpha)\,W^{-\alpha}\big[v^{-\alpha-1/2}h\big].\tag{2}$$
Apply $\theta=-2v\partial$ to (1): we need $\mathcal A[k_{x,y}1_{(y,\infty)}]=u$ with $u=\theta\{T(y\sqrt v)[T(x\sqrt v)-T(\frac xy)]\}$ for $v<V$, $u=0$ for $v\ge V$ (both sides of (1) vanish at $S=y$). Let $P_x=(1-x^2v)^{\alpha-1}$ and $\tau_x=-\partial T(x\sqrt v)=\frac c2xv^{-1/2}P_x$. Then
$$v^{-1/2}u=c\,F,\qquad F=x\,P_x\,T(y\sqrt v)+y\,P_y\,\big[T(x\sqrt v)-T(\tfrac xy)\big]\ \ (v<V),\qquad F=0\ \ (v\ge V).$$
Let $n=\alpha$ for even $d$ and $n=\alpha+\frac12$ for odd $d$. Near $V$ the function $F$ is $(V-v)^\alpha$ times a smooth function. As $\alpha>n-1$, the derivatives of $F$ of order $\le n-1$ are continuous and vanish at $V$, and $\partial^nF=O((V-v)^{\alpha-n})$ is integrable. So $F=W^{-n}(-\partial)^nF=W^{-\alpha}W^{\alpha-n}(-\partial)^nF$, and by (2)
$$k_{x,y}=\frac2{\Gamma(\alpha)}\,v^{\alpha+\frac12}\,W^{\alpha-n}\big[(-\partial)^nF\big]\tag{3}$$
is a solution, bounded as claimed ($\int_v^V(v'-v)^{-1/2}(V-v')^{-1/2}dv'=\pi$). $W^{\alpha-n}$ is the identity or $W^{-1/2}$, so it preserves positivity. *It remains to show $(-\partial)^nF\ge0$ on $(0,V)$.*
We have $(-\partial)^jP_x=(\alpha-1)(\alpha-2)\cdots(\alpha-j)\,x^{2j}(1-x^2v)^{\alpha-1-j}$. This is $\ge0$ for $j\le n-1$. For $j=n$ it is $0$ if $d$ is even, and if $d$ is odd it is equal to $-\frac12x^2(1-x^2v)^{-1}(-\partial)^{n-1}P_x$. Since $(-\partial)^iv^{-1/2}>0$ for all $i$, also $(-\partial)^i\tau_x\ge0$ for $i\le n-1$. By Leibniz' formula, with $Z=T(y\sqrt v)$ or $Z=T(x\sqrt v)-T(\frac xy)$, so that $Z\ge0$ and $-\partial Z=\tau_y$ or $\tau_x$,
$$(-\partial)^n[P\,Z]=\sum_{j=0}^{n-1}\binom nj(-\partial)^jP\cdot(-\partial)^{n-1-j}(-\partial Z)+(-\partial)^nP\cdot Z ,$$
and all terms of the sum are $\ge0$. For even $d$ the last term is $0$. Let $d$ be odd, so $d\ge5$, $n\ge2$. The functions $\tau_x,\tau_y$ are nonincreasing and $Z(V)=0$, so $Z\le(V-v)(-\partial Z)=\frac{1-y^2v}{y^2}(-\partial Z)$. Hence the last term is at least
$$-\tfrac12\,\frac{x^2(1-y^2v)}{y^2(1-x^2v)}\,(-\partial)^{n-1}P_x\cdot\tau_y\quad(P=P_x),\qquad-\tfrac12\,(-\partial)^{n-1}P_y\cdot\tau_x\quad(P=P_y).$$
The first fraction is $\le1$ because $x<y$. The term $j=n-1$ of the sum is $n\,(-\partial)^{n-1}P\cdot(-\partial Z)$, and $n>\frac12$. So $(-\partial)^nF\ge0$. $\square$

## 2. The equation for $G$

**Lemma B.** *Let $g$ be smooth on $(0,b]$ and constant near $0$. With $R[G](S)=\iint_{x<y<S}k_{x,y}(S)\,G(x)G(y)\frac{dx\,dy}{xy}$*
$$\varphi(S)=\int_0^SG(x)\big(1-T(\tfrac xS)\big)\frac{dx}x,\qquad\tfrac12\,\theta\,\mathcal V(g)=\mathcal A\big[\varphi\,G-R[G]\big],\qquad\text{so}\qquad\varphi\,G=\tfrac12\,\theta\,\mathcal B_d\mathcal V(g)+R[G].\tag{4}$$

*Proof.* $g(S)-g(St)=\int_{St}^SG\frac{dx}x$ gives the first formula. $g(St)-g(0)=\int G(x)1_{St\ge x}\frac{dx}x$, and the covariance of $1_{St\ge x}$ and $1_{St\ge y}$ is $T(\frac yS)-T(\frac xS)T(\frac yS)$ for $x\le y$. So
$$\mathcal V(g)(S)=2\iint_{x<y<S}\Big\{T(\tfrac yS)\big(1-T(\tfrac xy)\big)-T(\tfrac yS)\big[T(\tfrac xS)-T(\tfrac xy)\big]\Big\}G(x)G(y)\frac{dx\,dy}{xy}=2\,\mathcal T\big[\varphi G-R[G]\big](S)$$
by the first formula and (1). Apply $\theta$, and use that $\mathcal A$ commutes with $\theta$. $\square$

## 3. Proof of Theorem A

Let $g_*$ be the function of [A2, Lemma 6], defined and with $\theta g_*>0$ on $(0,4\sigma)$, $4\sigma<S_0$. Let $\chi_0,\zeta$ be smooth, $\chi_0$ nondecreasing, $\chi_0=0$ on $(-\infty,1]$, $\chi_0=1$ on $[2,\infty)$, $\zeta=0$ for $S\le2\sigma$, $\zeta=1$ for $S\ge3\sigma$. For small $\eta>0$ put $g_\eta=\int_0^S\chi_0(x/\eta)\,\theta g_*(x)\frac{dx}x$ on $(0,4\sigma)$; it is smooth, nondecreasing, $0$ on $[0,\eta]$. Let
$$q_\eta=(1-\zeta)\mathcal V(g_\eta)+\zeta q,\qquad Q_\eta=\mathcal B_dq_\eta .$$
Fix $S_2\in(S_1,1)$. As in [A2, Lemmas 8, 9], $Q_\eta\to\mathcal B_dq$ and $\theta Q_\eta\to\theta\mathcal B_dq$ uniformly on $[\sigma,S_2]$ as $\eta\to0$: on $(0,4\sigma)$ the function $\mathcal V(g_\eta)-q=\mathcal V(g_\eta)-\mathcal V(g_*)$ and all its $\theta$-derivatives are $O(\frac\eta S\log^2\frac1\eta)$ for $S\ge4\eta$ and $O(1)$ for $S\le4\eta$; $\mathcal B_d$ is a differential operator for even $d$, and for odd $d$ a differential operator followed by the operator $\mathcal B$ of [A2, (6.2)], whose kernel is $O(\tau\,d\tau)$ at $\tau=0$. Since $\mathcal B_dq=\sum S^{2j}/\mu_{2j}$, we can fix $\eta$ such that $Q_\eta\ge\frac12$ and $\theta Q_\eta>0$ on $[\sigma,S_2]$.

On $(0,2\sigma]$ the function $g=g_\eta$ satisfies $\mathcal V(g)=q_\eta$, hence $\varphi^2=Q_\eta+\Gamma[g]$ ([A3, (b)]), with $\varphi>0$ for $S>\eta$. Continue it to the right by [A3, (c)] as the solution of
$$g=\mathcal Ag+\sqrt{Q_\eta+\Gamma[g]}.\tag{5}$$
Let $(0,b)$, $b\le S_2$, be the largest interval on which the solution exists with $\varphi>0$. It is smooth there, and $\mathcal V(g)=\mathcal A(\varphi^2-\Gamma[g])=q_\eta$ by [A3, (3.3)]. So (4) gives $\varphi G=\frac12\theta Q_\eta+R[G]$ on $(0,b)$.

(i) *$G>0$ on $(\eta,b)$.* This is true on $(\eta,2\sigma]$. At the first zero $S_*>2\sigma$ of $G$ we would have $R[G](S_*)\ge0$ by Lemma A and $\theta Q_\eta(S_*)>0$, so $\varphi G>0$ there, a contradiction.
(ii) *Lower bound.* For $\sigma\le S<b$, by (4) and since $T$ is nonincreasing, $\varphi(S)\ge\int_0^\sigma G(x)(1-T(x))\frac{dx}x=:c_0>0$. So $Q_\eta+\Gamma[g]\ge c_0^2$.
(iii) *Upper bound.* Let $X(S)$ be the supremum over $S'\le S$ of the averages $|x_i(S')|$, $0\le i\le\beta$, of [A3, (3.1)]. By [A3, (a)] $|\Gamma[g]|\le CX^2$ (for odd $d$ the bracket is $\le CX^2\min(1,|\log\tau|)$, because $\theta x_i=r_i(x_{i+1}-x_i)$ for $i<\beta$). So $0\le g\le C(1+X)$ on $(0,b)$. By (i) $g$ is nondecreasing, so $X(S)\le C\int_0^Sg(z)(S-z)^{-1/2}dz$ for $S\ge\sigma$. Gronwall's inequality for weakly singular kernels bounds $g$ on $[\sigma,b)$.

By (ii), (iii) and [A3, (c)] the solution exists up to $S_2$. On $[3\sigma,S_2]\supset[S_0,S_1]$ we have $\mathcal V(g)=q_\eta=q$, and $\varphi>0$. Let $g_0$ be a smooth function on $[0,1]$ with $g_0=g$ on $[0,S_1]$. $\square$

*Remark.* The same proof works for $d=4,5,6$ (and for $d=3$ with [A2, (6.4)] in place of Lemma A). For $d=4$, $k_{x,y}(S)=2xy/S^2$; for $d=6$, $k_{x,y}(S)=\frac32XY(1+2X^2+2Y^2-5X^2Y^2)$ with $X=\frac xS$, $Y=\frac yS$. *Numerical check:* `kernel.py`: formula (3) against the moments $\iint k_{x,y}(1)x^iy^j\frac{dxdy}{xy}$, which can be computed exactly, and the sign of $(-\partial)^nF$ and of $k$ on a grid, for twelve values of $d$ between $4$ and $30$.

## 4. Comparison with Section 6 of `audit_hostile_A3.md`

Theorem A is stated and proved there too, by the same reader who audited [A3]. The equation $\varphi G=\frac12\theta Q+R[G]$ and the use of its signs are the same. The proofs of the positivity of the kernel are different: there $R[G](S)=\int_0^1\!\int_0^1G(Sa)G(Sb)\,r(a,b)\,da\,db$ with an explicit $r\ge0$ that comes from the product formula for Bessel functions; here $k_{x,y}$ is a fractional derivative in the variable $S^{-2}$, and the signs are read off from Leibniz' formula. The two kernels must agree after symmetrization, $\frac12(r(x,y)+r(y,x))=\frac{k_{x,y}(1)}{2xy}$. For $d=6$ both sides are $\frac34(1+2x^2+2y^2-5x^2y^2)$; `compare.py` finds agreement up to $5\cdot10^{-10}$ at about 390 random points for each of ten values of $d$ between $5$ and $20$. The upper bound that excludes a breakdown is obtained there from $r\le C$, here from $|\Gamma|\le CX^2$.

Curated by Paata Ivanisvili

# N105: one transference plan that gives the sharp dilation inequality in every dimension (Monge's map)

Problem: N105 (Bobkov--Nazarov 2007, §1, p. 56: "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one. Instead, here we apply the Lovász--Simonovits localization lemma ..."). Constructor A. Started 06:26 PT, 22 December 2026; finishing time at the end.

**Status: PROVED (constructor's claim, not yet audited).** For every $\kappa$-concave probability measure $\mu$ on $\mathbb R^n$, $-\infty<\kappa\le1$, and every Borel set $C$ with $\mu(C)>0$ there is a map $T$ with $T_\#\mu_C=\mu$ such that the density of a set $A\supset C$ on the initial pieces of the segments $[x,T(x)]$ implies the sharp inequality (1.5). $T$ is Monge's map: it is monotone on transport rays, and optimal for the cost $|x-y|$ if the first moment is finite. No smoothness, no moment condition and no full-dimensional support is needed. For the Knothe map and for the Brenier map (cost $|x-y|^2$) the same implication is false for every $n\ge2$ (sheet, Theorem t:two). *The proof for $n\ge2$ goes through the decomposition into transport rays, so it is also a localization argument. The question is answered in the literal sense; §6 says what is not achieved.*

## 1. Claims

Notation: $\mu_C=\mu(\cdot\cap C)/\mu(C)$; $|\cdot|$ is also the length of subsets of lines; $\varphi_{\kappa,\delta}(u)=(\delta u^\kappa+1-\delta)^{1/\kappa}$, $\varphi_{0,\delta}(u)=u^\delta$.

> **Theorem 1.** Let $n\ge1$, $-\infty<\kappa\le1$, let $\mu$ be a $\kappa$-concave probability measure on $\mathbb R^n$ and $C\subset\mathbb R^n$ a Borel set with $\mu(C)>0$. There is a Borel map $T:C\to\mathbb R^n$ with $T_\#\mu_C=\mu$ and the following properties.
> (a) There are a Borel set $C'\subset C$, $\mu(C\setminus C')=0$, and a 1-Lipschitz function $u:\mathbb R^n\to\mathbb R$ with $|x-T(x)|=u(x)-u(T(x))$ for all $x\in C'$. Hence $\sum_i|x_i-T(x_i)|\le\sum_i|x_i-T(x_{i+1})|$ for all finite cyclic sequences in $C'$. If $\int|x|\,d\mu<\infty$, then $T$ minimizes $\int|x-S(x)|\,d\mu_C(x)$ among all maps $S$ with $S_\#\mu_C=\mu$, and even among all couplings of $\mu_C$ and $\mu$.
> (b) Let $\delta\in(0,1)$ and let $A$ be a Borel set with $\mu(C\setminus A)=0$ and
> $$|A\cap[x,y]|\ge(1-\delta)|x-y|\qquad\text{for }\mu\text{-almost every }x\in C\text{ and all }y\in[x,T(x)].\tag{I$_T$}$$
> Then $\mu(A)\ge\varphi_{\kappa,\delta}(\mu(C))$.

$T$ does not depend on $\delta$, on $A$, or on the choice of $\kappa$.

> **Corollary 2.** Let $\mu$ be $\kappa$-concave with supporting convex set $K$, $A\subset K$ Borel, $\delta\in(0,1)$ and $\mu(A_\delta)>0$. Let $C$ be a Borel subset of $A_\delta$ with $\mu(C)=\mu(A_\delta)$. Then (I$_T$) holds for the map $T$ of Theorem 1, and (b) is (1.5): $\mu(A)\ge\varphi_{\kappa,\delta}(\mu(A_\delta))$.

> **Proposition 3 (uniqueness, no moment condition).** Let $n\ge2$, let $\mu$ in Theorem 1 have a density, let $K$ be the open convex set on which it is positive, and $0<\mu(C)<1$.
> (i) If $u_1,u_2$ are 1-Lipschitz and $\gamma_1,\gamma_2$ are couplings of $\mu_C$ and $\mu$ with $u_i(x)-u_i(y)=|x-y|$ for $\gamma_i$-almost all $(x,y)$, then $u_1-u_2$ is constant on $K$. So the function $u$ in (a) is determined on $K$ by $\mu$ and $C$ up to an additive constant, and so are its transport rays (the maximal sets $J\subset K$ with $|u(x)-u(y)|=|x-y|$ for $x,y\in J$).
> (ii) Up to null sets there is only one map $T$ with $T_\#\mu_C=\mu$ and the first property in (a) that is nondecreasing, in the order given by $u$, on almost every transport ray.

> **Theorem 4 (a second plan, by bisection).** Under the assumptions of Theorem 1, a map $T$ with $T_\#\mu_C=\mu$ and (b) can also be constructed from countably many bisections by hyperplanes. The proof uses only Borell's theorem and the theorem in dimension one. (No optimality is claimed.)

*Test.* Let $\mu$ be uniform on the unit ball $K$, $C=rK$, $A=RK$ with $R=1-\delta+\delta r$. Then $T(x)=x/r$, $u=-|x|$, (I$_T$) holds, and $\mu(A)=R^n=\varphi_{1/n,\delta}(\mu(C))$. So (b) is sharp here.

## 2. Ledger and known facts

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem 1, Corollary 2 | [proved], §§3, 4; uses (D1), (B1), (K1)--(K3) |
| C2 | Proposition 3 | [proved], §4.8; not needed for Theorem 1 |
| C3 | Theorem 4 | [proved], §5; uses (D1), (B1)--(B3) |
| C4 | Interpretation | discussion, §6 |

For $a,b>0$ let $M_\alpha(a,b;t)=(ta^\alpha+(1-t)b^\alpha)^{1/\alpha}$, $M_0=a^tb^{1-t}$, $M_\infty=\max$. A positive function $p$ on a convex set is *$\alpha$-concave* if $p^\alpha$ is concave ($0<\alpha<\infty$), $\log p$ is concave ($\alpha=0$), $p^\alpha$ is convex ($\alpha<0$), $p$ is constant ($\alpha=\infty$).

(D1) *Dimension one* (sheet, Theorem t:one; `paper/dilation-transport`, Theorem 1.2, for all Borel source sets at the end of its §8.2). Let $m$ be a $\kappa$-concave probability measure on $\mathbb R$, not a point mass, $I=(\alpha,\beta)$ its supporting interval, $D\subset I$ Borel, $s=m(D)\in(0,1)$, and $T$ the nondecreasing map with $m((\alpha,T(x)))=s^{-1}m(D\cap(\alpha,x))$. If $A\supset D$ is Borel and $|A\cap[x,y]|\ge(1-\delta)|x-y|$ for all $x\in D$, $y\in I\cap[x,T(x)]$, then $m(A)\ge\varphi_{\kappa,\delta}(s)$.
*Almost everywhere version:* it suffices that $m(D\setminus A)=0$ and that the inequality holds for $m$-almost every $x\in D$. Indeed, let $D'$ be the set of all $x\in D\cap A$ with $T(x)\in I$ for which the inequality holds for all $y\in[x,T(x)]$. It is Borel (it is enough to test $y=(1-t)x+tT(x)$ with rational $t$), $m(D\setminus D')=0$, and $D'$ has the same map $T$. *The map does not depend on the orientation of the line* (up to null sets).

(B1) *Borell 1975.* Let $\mu$ be $\kappa$-concave, $-\infty<\kappa\le1$, and let $d\ge1$ be the dimension of the affine hull $H$ of its support. Then $\kappa\le\frac1d$, and there is a convex set $K$, open in $H$, with $\mu(K)=1$, on which $\mu$ has a continuous, positive, $\alpha$-concave density, $\alpha=\frac\kappa{1-d\kappa}\in(-\frac1d,\infty]$. Conversely, every probability measure with such a density is $\kappa$-concave. If $d=0$, $\mu$ is a point mass.
(B2) If $\mu$ is $\kappa$-concave, $P$ is convex and $\mu(P)>0$, then $\mu(\cdot\cap P)/\mu(P)$ is $\kappa$-concave. (The means are homogeneous.)
(B3) If $\kappa$-concave probability measures $\mu_j$ converge weakly to a probability measure $\mu$, then $\mu$ is $\kappa$-concave (Borell 1974, Theorem 2.2). *Proof.* Let $X,Y$ be compact, $\mu(X)\mu(Y)>0$, let $X^\varepsilon,Y^\varepsilon$ be the open neighbourhoods and $F_\varepsilon$ the closure of $tX^\varepsilon+(1-t)Y^\varepsilon$. Then $\mu(F_\varepsilon)\ge\limsup\mu_j(F_\varepsilon)\ge\liminf M_\kappa(\mu_j(X^\varepsilon),\mu_j(Y^\varepsilon);t)\ge M_\kappa(\mu(X),\mu(Y);t)$; let $\varepsilon\to0$.

(K1)--(K3) *Klartag, Needle decompositions in Riemannian geometry* (Mem. AMS 249 (2017), no. 1180; numbers of arXiv:1408.6322), *for the manifold $K$, an open convex subset of $\mathbb R^n$, $n\ge2$, with the Euclidean metric and Lebesgue measure $\lambda$, and an arbitrary 1-Lipschitz function $u$ on $K$.* This weighted manifold is geodesically convex and of class $CD(0,n)$: the case $N=n$, constant weight, of the range $N\in(-\infty,1)\cup[n,\infty]$. (The memoir admits every measure with a smooth positive density; $\lambda(K)=\infty$ is allowed.) A *transport ray* is a maximal set $J\subset K$ with $|u(x)-u(y)|=|x-y|$ for all $x,y\in J$. Let $\mathcal R$ be the set of the relative interiors of the rays that are not single points, $S$ the union of the $I\in\mathcal R$ (in the memoir $T^\circ[u]$ and Strain$[u]$; $S$ is Borel by Lemma 2.9), and $E$ the set of the end points in $K$ of these rays.
(K1) [Lemmas 2.3--2.5] Every $I\in\mathcal R$ is an open segment, bounded or not, on which $u$ increases with slope 1. A point of $S$ lies in only one transport ray; so the $I\in\mathcal R$ are disjoint and $E\cap S=\emptyset$. $u$ is differentiable at the points of $S$, and $\nabla u(x)$ is the unit vector of the direction in which $u$ increases on the segment.
(K2) [Lemma 4.2; the proof uses only Lemmas 3.8 and 3.15, which hold for every 1-Lipschitz $u$] $\lambda(E)=0$.
(K3) [Theorem 1.4] There are a measure $\nu$ on $\mathcal R$ and measures $\lambda_I$ on $I$ such that $\lambda(B\cap S)=\int\lambda_I(B)\,d\nu(I)$ and $I\mapsto\lambda_I(B)$ is $\nu$-measurable for every measurable $B\subset K$; $\pi^{-1}(\mathcal G)$ is measurable for every $\nu$-measurable $\mathcal G\subset\mathcal R$, where $\pi:S\to\mathcal R$ is the projection; and for $\nu$-almost every $I$, $\lambda_I$ has a positive continuous density $f_I$ with respect to length for which $f_I^{1/(n-1)}$ is concave. (Definition 1.1 with $\kappa=0$, $N=n$: $f_I=e^{-\Psi}$, $\Psi''\ge(\Psi')^2/(n-1)$. In Example 3.22 $f_I$ is computed: a polynomial of degree at most $n-1$ with all roots real and outside $I$.)
*There is no moment condition in (K1)--(K3).* It occurs in Theorems 1.2 and 1.5 of the memoir, which we do not use.

## 3. Reductions

If $\mu(C)=1$, take $T(x)=x$, $u=0$; (b) is trivial, since $\mu(A)\ge\mu(C)=1$. This covers point masses. Let $\theta=\mu(C)\in(0,1)$. By (B1) we may replace $\mathbb R^n$ by the affine hull $H$ of the support (a 1-Lipschitz function on $H$ extends to $\mathbb R^n$ by the projection to $H$), and $C$, $A$ by their intersections with $K$. So *$\mu$ has a continuous, positive, $\alpha$-concave density $p$ on an open convex set $K\subset\mathbb R^n$, $\mu(K)=1$, $\kappa\le\frac1n$, $\alpha=\frac\kappa{1-n\kappa}$.*

*The case $n=1$.* Let $T$ be the nondecreasing map of (D1) for $m=\mu$, $D=C$; on the null set where $T(x)\notin K$ we put $T(x)=x$. Then (b) is (D1), almost everywhere version. For (a): if $T(x)>x$ and $T(y)<y$, then $[x,T(x)]$ and $[T(y),y]$ have at most one common point, and such a point is $T(x)=T(y)$, because $T$ is nondecreasing. It is the right end point of a component of $V=\bigcup\{[x,T(x)]:T(x)>x\}$; so there are only countably many such points. Let $u'=-1$ almost everywhere on $V$ and $u'=1$ on $\mathbb R\setminus V$. Then $u(x)-u(T(x))=|x-T(x)|$ for all $x$ in $C'=\{x\in C\cap K:T(x)\in K\}$. The other statements in (a) follow as in 4.6.

From now on $n\ge2$.

## 4. Proof of Theorem 1 for $n\ge2$

**4.1. A potential without a moment condition.** *There are a 1-Lipschitz function $u$ on $\mathbb R^n$ and a coupling $\gamma$ of $\mu_C$ and $\mu$ with $u(x)-u(y)=|x-y|$ for all $(x,y)\in\operatorname{supp}\gamma$.*
For large $R$ let $B_R$ be the closed ball of radius $R$ about $0$. The probability measures $\mu(\cdot|C\cap B_R)$ and $\mu(\cdot|B_R)$ have compact supports. So there are an optimal coupling $\gamma_R$ for the cost $|x-y|$ and a 1-Lipschitz function $u_R$ with $\int|x-y|\,d\gamma_R=\int(u_R(x)-u_R(y))\,d\gamma_R$ (Kantorovich duality), hence $u_R(x)-u_R(y)=|x-y|$ on $\operatorname{supp}\gamma_R$. Let $u_R(0)=0$. As $R\to\infty$, the marginals converge in total variation to $\mu_C$ and $\mu$; so the $\gamma_R$ are tight. For a sequence of $R$ we have $\gamma_R\to\gamma$ weakly and $u_R\to u$ locally uniformly, and $\gamma$ is a coupling of $\mu_C$ and $\mu$. Every $(x,y)\in\operatorname{supp}\gamma$ is a limit of points of $\operatorname{supp}\gamma_R$. So $u(x)-u(y)=|x-y|$.

**4.2. Almost every point lies on a ray.** *Let $u$ be 1-Lipschitz and $\gamma$ a coupling of $\mu_C$ and $\mu$ with $u(x)-u(y)=|x-y|$ $\gamma$-almost everywhere. Then $\mu(K\setminus S)=0$, and $x,y\in S$, $\pi(x)=\pi(y)$ for $\gamma$-almost all $(x,y)$.* Here $S,\pi,E$ belong to $u|_K$.
The marginals of $\gamma$ have densities and are carried by $K$. By (K2), $x,y\in K\setminus E$ for $\gamma$-almost all $(x,y)$. For such a pair either $x=y$, or $x,y$ lie in a common transport ray that is not a single point; then they lie in its relative interior, because $x,y\notin E$, and so $x,y\in S$, $\pi(x)=\pi(y)$. For measurable $B\subset K\setminus S$ it follows that
$$\mu_C(B)=\gamma(x\in B)=\gamma(x=y\in B)=\gamma(y\in B)=\mu(B).$$
For $B=C\setminus S$ this says $\theta^{-1}\mu(B)=\mu(B)$, so $\mu(B)=0$. For $B=K\setminus(S\cup C)$ it says $0=\mu(B)$.

**4.3. The conditional measures.** For $\nu$-almost every $I$ let $Z(I)=\int_Ip\,d\lambda_I>0$ and $\mu_I=p\lambda_I/Z(I)$. By (K3) and 4.2, $\int Z\,d\nu=\mu(S)=1$. So $Z(I)<\infty$ for almost every $I$, $\nu'=Z\nu$ is a probability measure, and
$$\mu(B)=\int\mu_I(B)\,d\nu'(I)\qquad(B\subset K\text{ measurable}).\tag{4.1}$$

**4.4. The needles are $\kappa$-concave.** Let $q=\frac1{n-1}$, $\frac1\beta=\frac1\alpha+\frac1q$ ($\beta=0$ if $\alpha=0$, $\beta=q$ if $\alpha=\infty$). *For $a,b,c,d>0$: $M_\alpha(a,b;t)\,M_q(c,d;t)\ge M_\beta(ac,bd;t)$.* This is Hölder's inequality. For $0<\alpha\le\infty$ apply it to $t(ac)^\beta+(1-t)(bd)^\beta$ with the exponents $\frac\alpha\beta,\frac q\beta$. For $\alpha=0$ use $M_q\ge M_0$. For $\alpha<0$ we have $\alpha>-\frac1n$, so $\frac1\beta<-n+(n-1)<0$ and $\frac\alpha\beta=1+\frac\alpha q\in(0,1)$, and with the exponents $\frac\beta\alpha$ and $-\frac q\alpha$
$$ta^\alpha+(1-t)b^\alpha=t(ac)^\alpha c^{-\alpha}+(1-t)(bd)^\alpha d^{-\alpha}\le M_\beta(ac,bd;t)^\alpha\,M_q(c,d;t)^{-\alpha};$$
now take the power $\frac1\alpha<0$.
On $I$ the function $p$ is $\alpha$-concave and $f_I$ is $q$-concave, so $pf_I$ is $\beta$-concave. For $\kappa\ne0$ we have $\frac1\alpha=\frac1\kappa-n$, hence $\frac1\beta=\frac1\kappa-n+(n-1)=\frac1\kappa-1$ and $\beta=\frac\kappa{1-\kappa}$; for $\kappa=0$, $\beta=0$. This is the exponent of (B1) for $d=1$. *So for $\nu'$-almost every $I$, $\mu_I$ is a $\kappa$-concave probability measure on the line through $I$, with supporting interval $I$ and with the same $\kappa$.*

**4.5. Balance.** *For $\nu'$-almost every $I$: $\mu_I(C)=\theta$, and $\mu_I(C\cap\{u>s\})\ge\theta\,\mu_I(\{u>s\})$ for all $s\in\mathbb R$.*
Let $\mathcal G\subset\mathcal R$ be $\nu$-measurable and $S_{\mathcal G}=\pi^{-1}(\mathcal G)$. By 4.2, $x\in S_{\mathcal G}$ if and only if $y\in S_{\mathcal G}$, for $\gamma$-almost all $(x,y)$. So $\mu_C(S_{\mathcal G})=\mu(S_{\mathcal G})$, that is $\int_{\mathcal G}\mu_I(C)\,d\nu'=\theta\,\nu'(\mathcal G)$. This holds for all $\mathcal G$ and gives the first statement. Since $u(y)\le u(x)$ $\gamma$-almost everywhere,
$$\mu(S_{\mathcal G}\cap\{u>s\})=\gamma(y\in S_{\mathcal G},u(y)>s)\le\gamma(x\in S_{\mathcal G},u(x)>s)=\mu_C(S_{\mathcal G}\cap\{u>s\}).$$
This gives the second statement for all rational $s$ and almost every $I$, and by continuity for all $s$.

**4.6. The map.** For $I$ as in 4.4 and 4.5 and $x\in C\cap I$ with $0<\mu_I(C\cap\{u<u(x)\})<\theta$ let $T(x)$ be the point of $I$ with
$$\mu_I(\{u<u(T(x))\})=\theta^{-1}\mu_I(C\cap\{u<u(x)\}).\tag{4.2}$$
It exists and is unique, because $\mu_I$ has a positive density on $I$. $T$ is nondecreasing on $C\cap I$ in the order given by $u$, and it maps $\mu_I(\cdot\cap C)/\theta$ to $\mu_I$. It is defined for almost every $x\in C$; elsewhere we put $T(x)=x$.
*Measurability.* By (K3), $x\mapsto\mu_{\pi(x)}(B)$ is measurable on $S$ for every measurable $B$. The right side of (4.2) is $\theta^{-1}$ times the supremum of $\mu_{\pi(x)}(C\cap\{u<\tau\})$ over the rational $\tau<u(x)$, so it is measurable in $x$, and $u(T(x))$ is the infimum of the rational $\tau$ for which $\mu_{\pi(x)}(\{u<\tau\})$ is at least the right side of (4.2). By (K1), $T(x)=x+(u(T(x))-u(x))\nabla u(x)$. So $T$ is measurable, and we change it on a null set to a Borel map.
*Push-forward.* By (4.1), $\mu_C(T^{-1}(B))=\int\theta^{-1}\mu_I(C\cap T^{-1}(B))\,d\nu'=\int\mu_I(B)\,d\nu'=\mu(B)$.
*Proof of (a).* By (4.2) and 4.5, $\mu_I(\{u<u(T(x))\})=1-\theta^{-1}\mu_I(C\cap\{u\ge u(x)\})\le1-\mu_I(\{u\ge u(x)\})=\mu_I(\{u<u(x)\})$. So $u(T(x))\le u(x)$, and $|x-T(x)|=u(x)-u(T(x))$, because both points lie on $I$. For $x_1,\dots,x_k\in C'$ and $x_{k+1}=x_1$ we get $\sum|x_i-T(x_i)|=\sum(u(x_i)-u(T(x_{i+1})))\le\sum|x_i-T(x_{i+1})|$. If $\int|x|\,d\mu<\infty$, then $u$ is integrable with respect to $\mu$ and $\mu_C$, and every coupling $\gamma'$ of $\mu_C$ and $\mu$ satisfies $\int|x-y|\,d\gamma'\ge\int(u(x)-u(y))\,d\gamma'=\int u\,d\mu_C-\int u\,d\mu=\int|x-T(x)|\,d\mu_C$.

**4.7. Proof of (b).** By (4.1), for $\nu'$-almost every $I$ we have $\mu_I(C\setminus A)=0$, and the inequality in (I$_T$) holds for $\mu_I$-almost every $x\in C\cap I$ and all $y\in[x,T(x)]\subset I$. On $C\cap I$ the map $T$ is the map of (D1) for $m=\mu_I$, $D=C\cap I$, $s=\theta$. By 4.4 and (D1), $\mu_I(A)\ge\varphi_{\kappa,\delta}(\theta)$. Integration with respect to $\nu'$ gives $\mu(A)\ge\varphi_{\kappa,\delta}(\theta)$. ∎

*Corollary 2.* The set $K\setminus A_\delta$ is analytic, so $A_\delta$ is measurable and $C$ exists. For almost every $x\in C$ the points $x$ and $T(x)$ lie in $K$. So for $y\in[x,T(x)]$ the segment $[x,y]$ lies in $K$ and contains the point $x\in A_\delta$, and (I$_T$) holds by the definition of $A_\delta$. ∎

**4.8. Proof of Proposition 3.** (i) For $m\in\mathbb N$ let $g=\min(\max(u_2-u_1,-m),m)$. The functions $u_1+g=\min(\max(u_2,u_1-m),u_1+m)$ and $u_2-g=\max(\min(u_1,u_2+m),u_2-m)$ are 1-Lipschitz. Hence $g(x)-g(y)=[(u_1+g)(x)-(u_1+g)(y)]-|x-y|\le0$ $\gamma_1$-almost everywhere, and $g(x)-g(y)=|x-y|-[(u_2-g)(x)-(u_2-g)(y)]\ge0$ $\gamma_2$-almost everywhere. Since $g$ is bounded, $\int(g(x)-g(y))\,d\gamma_i=\int g\,d\mu_C-\int g\,d\mu$ for $i=1,2$. So this number is $0$, and $g(x)=g(y)$ $\gamma_1$-almost everywhere. For $m\to\infty$ we get $(u_2-u_1)(x)=(u_2-u_1)(y)$, so $v=\frac12(u_1+u_2)$ satisfies $v(x)-v(y)=|x-y|$ $\gamma_1$-almost everywhere. By 4.2 and (K1), applied to $(u_1,\gamma_1)$, $(u_2,\gamma_2)$, $(v,\gamma_1)$, we have $|\nabla u_1|=|\nabla u_2|=|\frac12(\nabla u_1+\nabla u_2)|=1$ almost everywhere on $K$. So $\nabla u_1=\nabla u_2$ almost everywhere on $K$, and $u_1-u_2$ is constant on $K$.
(ii) Let $T_1$ be such a map, with the function $u_1$. By (i), $u_1-u$ is constant on $K$. By 4.2 for the coupling $(\mathrm{id},T_1)_\#\mu_C$, $T_1(x)\in\pi(x)$ for almost every $x\in C$. So for $\nu$-measurable $\mathcal G$ and $s\in\mathbb Q$, $\mu_C(\{x\in S_{\mathcal G}:u(T_1(x))<s\})=\mu(S_{\mathcal G}\cap\{u<s\})$. Hence for almost every $I$, $T_1$ maps $\mu_I(\cdot\cap C)/\theta$ to $\mu_I$. A nondecreasing map with this property is unique up to null sets. ∎ (The last step of (i) is Klartag's Corollary 4.7. For compactly supported densities (ii) is due to Feldman and McCann 2002.)

## 5. Proof of Theorem 4: bisection

By §3 let $n\ge2$, $\theta=\mu(C)\in(0,1)$, and let $\mu$ have a density. Let $\Pi_1,\Pi_2,\dots$ be an enumeration of all subspaces $\{x_i=s,\ x_k=s'\}$ with $i<k$ and $s,s'\in\mathbb Q$.

**5.1. Partitions.** We construct finite partitions $\mathcal P_0=\{\mathbb R^n\},\mathcal P_1,\mathcal P_2,\dots$ of $\mathbb R^n$ into convex Borel sets, each a refinement of the preceding one, with $\mu(P\cap C)=\theta\mu(P)$ for all $P\in\mathcal P_j$. Let $\Pi_j=\{x_i=s,x_k=s'\}$ and $P\in\mathcal P_{j-1}$. For $\phi\in\mathbb R$ let $\ell_\phi(x)=(x_i-s)\cos\phi+(x_k-s')\sin\phi$ and $H_\phi=\{\ell_\phi\ge0\}$. The function $\psi(\phi)=\mu(P\cap C\cap H_\phi)-\theta\mu(P\cap H_\phi)$ is continuous, because hyperplanes are null sets, and $\psi(\phi+\pi)=-\psi(\phi)$. So $\psi(\phi)=0$ for some $\phi=\phi_P$. We replace $P$ by $P\cap H_\phi$ and $P\setminus H_\phi$.

**5.2. The limit sets are at most one-dimensional.** Let $P_j(x)$ be the element of $\mathcal P_j$ that contains $x$, and $N(x)=\bigcap_j\overline{P_j(x)}$, a closed convex set. *$\dim N(x)\le1$ for every $x$.* Otherwise $N(x)$ contains a triangle $Q$. For some $i<k$ the projection $z\mapsto(z_i,z_k)$ is injective on the plane of $Q$. So the image of the relative interior of $Q$ is open in $\mathbb R^2$ and contains a rational point $(s,s')$; let $q$ be the point of $Q$ over it, and $\Pi_j=\{x_i=s,x_k=s'\}\ni q$. The function $\ell_\phi$ with $\phi=\phi_P$, $P=P_{j-1}(x)$, has a constant sign on $P_j(x)$, so $\ell_\phi\ge0$ on $Q$ or $\ell_\phi\le0$ on $Q$, and $\ell_\phi(q)=0$. Hence $\ell_\phi=0$ on $Q$. This is impossible: $\ell_\phi$ is a nonconstant affine function of $(z_i,z_k)$, and the image of $Q$ has interior points.

**5.3. Conditional measures.** Let $\mathcal F$ be the $\sigma$-algebra generated by all $\mathcal P_j$ and $x\mapsto\mu_x$ a regular conditional probability of $\mu$ given $\mathcal F$. By Lévy's theorem, for every bounded Borel function $g$ and $\mu$-almost every $x$
$$\int g\,d\mu_x=\lim_{j\to\infty}\frac1{\mu(P_j(x))}\int_{P_j(x)}g\,d\mu.$$
With $g=\mathbf 1_C$ this gives $\mu_x(C)=\theta$. With $g$ in a countable dense subset of $C_c(\mathbb R^n)$ it shows that the normalized restrictions of $\mu$ to $P_j(x)$ converge vaguely to $\mu_x$, and hence weakly, because $\mu_x$ is a probability measure. So for almost every $x$, $\mu_x$ is $\kappa$-concave by (B2) and (B3), it is carried by $N(x)$, and $\mu_x(K)=1$. It is not a point mass, because $0<\mu_x(C)<1$. By 5.2 and (B1) with $d=1$ it has a continuous positive density on an open segment $I_x$ (bounded or not), $\mu_x(I_x)=1$; $I_x\subset K$, because $K\cap I_x$ is convex and dense in $I_x$. Moreover $\mu_x(\{z:\mu_z=\mu_x\})=1$ for almost every $x$, because $z\mapsto\mu_z$ is an $\mathcal F$-measurable map to a Polish space.

**5.4. The map.** Let $\prec$ be the lexicographic order of $\mathbb R^n$; on a line it is one of the two natural orders. For almost every $x\in C$ let $T(x)$ be the point of $I_x$ with $\mu_x(\{z\prec T(x)\})=\theta^{-1}\mu_x(C\cap\{z\prec x\})$, if the right side is in $(0,1)$. The set of all $(x,y)$ with $y\in\operatorname{supp}\mu_x$ and $\mu_x(\{z\prec y\})=\theta^{-1}\mu_x(C\cap\{z\prec x\})\in(0,1)$ is Borel, and it is the graph of $T$; so $T$ is a Borel map on a Borel set. For almost every $x$ we have $\mu_z=\mu_x$ for $\mu_x$-almost every $z$; so on $C\cap I_x$ the map $T$ is $\mu_x$-almost everywhere the map of (D1) for $m=\mu_x$, $D=C\cap I_x$. Hence $T$ is defined almost everywhere on $C$, and $\mu_C(T^{-1}(B))=\int\theta^{-1}\mu_x(C\cap T^{-1}(B))\,d\mu(x)=\int\mu_x(B)\,d\mu(x)=\mu(B)$. (b) follows from (D1) for almost every $\mu_x$ and integration, as in 4.7. ∎

## 6. Answers to the five points of the task; what kind of proof is this?

(1) *Needles.* We use Theorem 1.4 of Klartag's memoir for Lebesgue measure on $K$ ($CD(0,n)$) and multiply the needles by $p$ (4.4). So no regularity of $p$ is needed, and all $\kappa\le\frac1n$ are treated together. If $p$ is smooth, one can use the memoir directly with $N=1/\kappa$: a smooth positive density $p$ on $K$ is $\frac\kappa{1-n\kappa}$-concave if and only if $(K,p\,dx)$ is of class $CD(0,N)$; $0<\kappa\le\frac1n$ is $N\ge n$, $\kappa=0$ is $N=\infty$, $\kappa<0$ is $N<0$; all these $N$ are admitted. Measurability of $T$: 4.6.
(2) *Not smooth, not positive everywhere, lower-dimensional support:* §3 and 4.4. Nothing is lost.
(3) *No first moment* (possible only for $\kappa\le-1$): 4.1 and 4.8. Nothing is lost except the word "optimal": the cost can be infinite, and optimality is replaced by the first part of (a), which still determines $u$ and $T$.
(4) *Final theorem:* Theorem 1 and Corollary 2. $T$ is optimal for the cost $|x-y|$.
(5) *Transport or localization?* Both.
*What is achieved.* The transport proofs of Bobkov (2003, 2007), to which the source refers, take a map $T$ from $\mu_C$ to $\mu$ and use $A$ only through its density on the segments $[x,T(x)]$. Theorem 1 shows that for a classical map this information is sufficient for the sharp inequality in every dimension. For the three classical maps the result is: Knothe no, Brenier no, Monge yes. The rays are not an auxiliary construction: they are determined by the transport problem (Proposition 3). In this literal sense the question has the answer *yes*, for all $n$ and all $\kappa$.
*What is not achieved.* The inequality is proved on each ray separately, by the theorem in dimension one, and then integrated. This is the structure of a localization proof, and the source contrasts the two methods ("Instead, here we apply the ... localization lemma"). No Jacobian estimate for the interpolations between $x$ and $T(x)$ in $\mathbb R^n$ is used. A proof for $n\ge2$ that does not decompose the measure into needles is not known; this is the remaining part of Problem 11.1(b) of `paper/dilation-transport`. Theorem 4 shows that the bare existence of a plan with (b) is cheap: every needle decomposition that fixes the proportion of $C$ gives one. The point of Theorem 1 is that the plan is a natural one.
*Earlier judgement.* The sheet, item (d), sketches this route for smooth densities with a finite first moment and says "we do not count it as an answer to the question"; Remark 8.12 of the paper says "we do not regard it as an answer". New are the complete proof, the generality, and the uniqueness of the map. Whether the status changes is a question of interpretation. My proposal: *answered in the literal sense; open is a proof without needles.*

## 7. Literature and credit

*Known.* Transport rays and Monge's problem: Sudakov 1979, Evans--Gangbo 1999, Trudinger--Wang 2001, Caffarelli--Feldman--McCann 2002, Ambrosio 2003; the unique optimal map that is monotone on rays, for compactly supported densities: Feldman--McCann 2002. Needles with a guiding function in the class $CD(\kappa,N)$, including $N<0$: Klartag 2017; metric measure spaces, $N<\infty$: Cavalletti--Mondino 2017. The sharp dilation inequality on weighted manifolds of class $CD(0,N)$ is attributed to Klartag (p. 65 of the memoir) by Tsuji 2021. He proves more general dilation inequalities with needles that fix the proportion of the dilated set and with one-dimensional estimates, and recovers this inequality by the decreasing rearrangement in dimension one (his Remark 4.2). Bisection: Payne--Weinberger 1960, Gromov--Milman 1987, Lovász--Simonovits 1993, Kannan--Lovász--Simonovits 1995; geometric localization: Fradelizi--Guédon 2004. The inequality (1.5): Nazarov--Sodin--Volberg 2002 ($\kappa=0$), Bobkov--Nazarov 2007, Fradelizi 2009. *From this project:* (D1).
*New as far as I can tell* (short search on 22 December 2026, and the searches recorded on the sheet): Theorem 1 as a statement about Monge's map, for all $\kappa$-concave measures. The devices (disintegrate Lebesgue measure and multiply by $p$; a potential as a limit of potentials on balls; truncation in 4.8) are simple and may be known. Theorem 4 is standard bisection combined with (D1).

## 8. The steps an auditor should attack hardest

1. 4.2: the use of (K2) and the pairs with $x=y$; (K1)--(K3) for the incomplete manifold $K$ and for a function $u$ that is not given as a maximizer.
2. 4.4: Hölder's inequality for $\alpha<0$ and the exponents.
3. 4.5 and 4.6: $T$ moves in the direction of decreasing $u$; measurability.
4. (D1) for Borel source sets and in the almost everywhere version.
5. 5.2 and 5.3: the dimension of $N(x)$; why $\mu_x$ is not a point mass.
6. §6: is the literal reading of the question fair?

## 9. Proposed text for the sheet (after the audit; replaces item (d) and the first paragraph of "What remains open")

Status line: "Dimension one: answered. Dimension $n\ge2$: answered in the literal sense, by Monge's map; the proof uses the decomposition into transport rays. Open: a proof without needles."

```latex
\begin{theorem}\label{t:three}
Let $n\ge2$, $-\infty<\kappa\le1$, let $\mu$ be a $\kappa$-concave probability measure on $\R^n$, and let $C$ be a Borel set with $\mu(C)>0$. There are a map $T$ with $T_\#\mu_C=\mu$ and a
$1$-Lipschitz function $u$ with $|x-T(x)|=u(x)-u(T(x))$ for almost every $x\in C$, such that for all $\delta\in(0,1)$ and all Borel sets $A\supset C$ condition \eqref{e:I} implies
$\mu(A)\ge\varphi(\mu(C))$. If $\int|x|\,d\mu<\infty$, then $T$ is optimal for the cost $|x-y|$ (Monge's problem).
\end{theorem}
So \eqref{e:I} is sufficient for Monge's map, and by Theorem~\ref{t:two} it is not sufficient for the Knothe map and the Brenier map. With $C\subset A_\delta$ this gives (1.5) in every dimension from the
segments of one transference plan. In this literal sense the question has a positive answer. \emph{Idea of the proof.} $T$ moves the mass along the transport rays of $u$ and is monotone on each ray. By
Klartag's theorem \cite{Kla17}, applied to the Lebesgue measure, the conditional measures of $\mu$ on the rays are again $\kappa$-concave, and mass balance shows that $C$ has the same proportion $\mu(C)$ on
almost every ray. Theorem~\ref{t:one} on each ray gives the result. So this is at the same time a localization argument, and it is close to known proofs \cite{Kla17,Tsu21}. A smooth density or a finite first moment is not needed.

\subsection*{What remains open}
A proof of (1.5) for $n\ge2$ by a transference plan that does not decompose the measure into needles. We do not know whether the Knothe map or the Brenier map suffices if one also uses the density of $A$ on other
segments through the points of $C$.
```

Final version, 22 December 2026, 06:40 PT.

---

## Errata after the audit (added by the recorder, 22 December 2026, 07:14 PT)

The text above is the version that was checked (md5 377fdf10edaee5789807c2131ec7dffb); it is not changed. The status line at the top describes the state before the checks. Both checks are positive (`audit_hostile_A.md`, `blind_reconstruction_A.md`, `AUDIT.md`). All corrections are minor; no argument changes.

* **F1 (Section 5.4, Theorem 4 only).** For $x$ in a null set the measure $\mu_x$ need not be carried by a segment. Then the set of pairs $(x,y)$ in 5.4 can contain several $y$ for one $x$, and it need not be a graph. *Correction:* let $G$ be a Borel set with $\mu(G)=1$ such that for all $x\in G$ the measure $\mu_x$ has the properties of 5.3 (it is $\kappa$-concave, $\mu_x(I_x)=1$ for an open segment $I_x\subset K$ on which it has a continuous positive density, $\mu_x(C)=\theta$, and $\mu_z=\mu_x$ for $\mu_x$-almost every $z$). In the definition of the set take only $x\in G\cap C$. For these $x$ the function $y\mapsto\mu_x(\{z\prec y\})$ is strictly increasing on $I_x$, so there is at most one $y$. The set is Borel and is the graph of $T$; its projection to the first coordinate is injective, so the domain of $T$ is a Borel set and $T$ is a Borel map.
* **F2 (Sections 6 and 9, interpretation).** Wherever the text says that the question is answered "in the literal sense", the following belongs to the same sentence: for $n\ge2$ the proof decomposes $\mu$ into the transport rays of $T$, that is, into needles; so it is also a localization argument, and the sharp inequality was stated with these needles before (F3). The status of N105 is *partial*. The text for the sheet in Section 9 is replaced by the text in Section 6 of `audit_hostile_A.md`.
* **F3 (Section 7, credit).** The sharp dilation inequality on manifolds is stated by Klartag himself: *Needle decompositions in Riemannian geometry*, Section 5.3, inequality (2), for geodesically convex weighted manifolds of class $CD(0,N)$, $N\in(-\infty,0)\cup[n,\infty]$, of total mass one. He writes: "It was suggested to us by S. Bobkov to consider dilations of subsets of a Riemannian manifold", and "A direct generalization to the Riemannian setting of the proofs in [8] and [23] shows that" the inequality holds; [8] is Bobkov--Nazarov 2007 and [23] is Fradelizi 2009. The passage is in the published memoir (2017); it is not in the arXiv version 1408.6322v1.

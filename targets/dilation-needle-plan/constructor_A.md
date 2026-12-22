Curated by Paata Ivanisvili

# N105: one transference plan that gives the sharp dilation inequality in every dimension (Monge's map)

Problem: N105 (Bobkov--Nazarov 2007, §1, p. 56: "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one."). Constructor A. Started 06:26 PT, 22 December 2026; finishing time at the end.

**Status: PROVED (constructor's claim, not yet audited).** For every $\kappa$-concave probability measure $\mu$ on $\mathbb R^n$, $-\infty<\kappa\le1$, and every Borel set $C$ with $\mu(C)>0$ there is a map $T$ with $T_\#\mu_C=\mu$, which depends only on $\mu$ and $C$, such that the density of a set $A\supset C$ on the initial pieces of the segments $[x,T(x)]$ implies the sharp inequality (1.5). $T$ can be taken to be a solution of Monge's problem for the cost $|x-y|$. No smoothness, no first moment and no full-dimensional support is needed. For the Knothe map and for the Brenier map (cost $|x-y|^2$) the same implication is false for $n\ge2$ (sheet, Theorem t:two). *For $n\ge2$ the proof goes through the decomposition into transport rays, so it is also a localization argument; see §6 for what this means for the question.*

## 1. Claims

$\mu_C=\mu(\cdot\cap C)/\mu(C)$; $|\cdot|$ is length on lines; $\varphi_{\kappa,\delta}(u)=(\delta u^\kappa+1-\delta)^{1/\kappa}$, $\varphi_{0,\delta}(u)=u^\delta$.

> **Theorem 1.** Let $n\ge1$, $-\infty<\kappa\le1$, let $\mu$ be a $\kappa$-concave probability measure on $\mathbb R^n$ and $C\subset\mathbb R^n$ a Borel set with $\mu(C)>0$. There is a Borel map $T:C\to\mathbb R^n$ with $T_\#\mu_C=\mu$ and the following properties.
> (a) There are a Borel set $C'\subset C$, $\mu(C\setminus C')=0$, and a 1-Lipschitz function $u:\mathbb R^n\to\mathbb R$ with $|x-T(x)|=u(x)-u(T(x))$ for $x\in C'$. Hence $\sum_i|x_i-T(x_i)|\le\sum_i|x_i-T(x_{i+1})|$ for all finite cyclic sequences in $C'$. If $\int|x|d\mu<\infty$, then $T$ minimizes $\int|x-S(x)|d\mu_C(x)$ among all maps $S$ with $S_\#\mu_C=\mu$, and $\int|x-y|d\gamma$ among all couplings $\gamma$ of $\mu_C$ and $\mu$.
> (b) Let $\delta\in(0,1)$ and let $A$ be a Borel set with $\mu(C\setminus A)=0$ and
> $$|A\cap[x,y]|\ge(1-\delta)|x-y|\qquad\text{for }\mu\text{-almost every }x\in C\text{ and all }y\in[x,T(x)].\tag{I$_T$}$$
> Then $\mu(A)\ge\varphi_{\kappa,\delta}(\mu(C))$.

$T$ does not depend on $\delta$, $A$, or on the choice of $\kappa$.

> **Corollary 2.** If $\mu$ is $\kappa$-concave with supporting convex set $K$, $A\subset K$ is Borel and $\mu(A_\delta)>0$, then (1.5), $\mu(A)\ge\varphi_{\kappa,\delta}(\mu(A_\delta))$, follows from (I$_T$) for the map $T$ of Theorem 1 for one set $C$.

> **Proposition 3 (uniqueness).** If $\int|x|d\mu<\infty$, $\mu$ has a density and $0<\mu(C)<1$, then the function $u$ in (a) is unique up to a constant $\mu$-almost everywhere, and $T$ is, up to null sets, the only optimal map for the cost $|x-y|$ that is nondecreasing on almost every transport ray of $u$.

> **Theorem 4 (a second plan, by bisection).** Under the assumptions of Theorem 1 there is a Borel map $T$ with $T_\#\mu_C=\mu$ and (b) that is obtained from infinitely many bisections by hyperplanes. The proof uses only Borell's theorem and the theorem in dimension one. (No optimality is claimed.)

## 2. Ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem 1, Corollary 2 | [proved], §§3, 4; uses (D1), (B1), (K1)--(K3) |
| C2 | Proposition 3 | [proved], §4.8; not needed for Theorem 1 |
| C3 | Theorem 4 | [proved], §5; uses (D1), (B1)--(B3) |
| C4 | Interpretation | discussion, §6 |

**Known facts that are used.**

(D1) *Dimension one* (sheet N105, Theorem t:one; `paper/dilation-transport`, Theorem 1.2, for all Borel sets $C$ at the end of its §8.2). Let $m$ be a $\kappa$-concave probability measure on $\mathbb R$, not a point mass, $I=(\alpha,\beta)$ its supporting interval, $D\subset I$ Borel, $s=m(D)\in(0,1)$, and let $T$ be the nondecreasing map with $m((\alpha,T(x)))=s^{-1}m(D\cap(\alpha,x))$. If $A\supset D$ is Borel and $|A\cap[x,y]|\ge(1-\delta)|x-y|$ for all $x\in D$, $y\in I\cap[x,T(x)]$, then $m(A)\ge\varphi_{\kappa,\delta}(s)$. *Almost everywhere version:* it is enough that $m(D\setminus A)=0$ and that the inequality holds for $m$-almost every $x\in D$. Indeed, the set $D'$ of all $x\in D\cap A$ with $T(x)\in I$ for which it holds is Borel (it is enough to test $y=(1-t)x+tT(x)$ for rational $t$), $m(D\setminus D')=0$, and $D'$ has the same map $T$.

(B1) *Borell 1975.* Let $\mu$ be $\kappa$-concave, $-\infty<\kappa\le1$, and let $d\ge1$ be the dimension of the affine hull $H$ of its support. Then $\kappa\le\frac1d$, and there is a convex set $K$, open in $H$, with $\mu(K)=1$, on which $\mu$ has a continuous positive density $p$ that is $\alpha$-concave, $\alpha=\frac\kappa{1-d\kappa}\in(-\frac1d,\infty]$ ($p$ is constant if $\kappa=\frac1d$). Conversely, such a density gives a $\kappa$-concave measure. If $d=0$, $\mu$ is a point mass.
(B2) If $\mu$ is $\kappa$-concave, $P$ convex and $\mu(P)>0$, then $\mu(\cdot\cap P)/\mu(P)$ is $\kappa$-concave (clear from the definition, because the means are homogeneous).
(B3) If $\kappa$-concave probability measures $\mu_j$ converge weakly to a probability measure $\mu$, then $\mu$ is $\kappa$-concave (Borell 1974, Theorem 2.2). *Proof.* For compact $X,Y$ with $\mu(X)\mu(Y)>0$ and their open $\varepsilon$-neighbourhoods, $\mu(\overline{tX^\varepsilon+(1-t)Y^\varepsilon})\ge\limsup\mu_j(\ldots)\ge\liminf M_\kappa(\mu_j(X^\varepsilon),\mu_j(Y^\varepsilon);t)\ge M_\kappa(\mu(X),\mu(Y);t)$; let $\varepsilon\to0$.

(K1)--(K3) *Klartag, Needle decompositions in Riemannian geometry (Mem. AMS 249 (2017), no. 1180; numbers of arXiv:1408.6322), for the manifold $M=K$, an open convex subset of $\mathbb R^n$, $n\ge2$, with the Euclidean metric and Lebesgue measure $\lambda$, and for an arbitrary 1-Lipschitz function $u:K\to\mathbb R$.* This weighted manifold is geodesically convex and of class $CD(0,n)$, i.e. $N=n$ is in the admissible range $(-\infty,1)\cup[n,\infty]$. A *transport ray* is a maximal set $J\subset K$ with $|u(x)-u(y)|=|x-y|$ for $x,y\in J$. Let $\mathcal R$ be the set of the relative interiors of the rays that are not single points, $S=\bigcup_{I\in\mathcal R}I$ (in the memoir: $T^\circ[u]$ and Strain$[u]$), and $E$ the set of the end points in $K$ of these rays (Ends$[u]$).
(K1) [Lemmas 2.3--2.5] Every $I\in\mathcal R$ is an open segment, bounded or not, on which $u$ increases with slope 1; the sets $I$ are disjoint; $u$ is differentiable on $S$ and $\nabla u(x)$ is the direction of the segment through $x$; a point of $S$ lies in only one transport ray.
(K2) [Lemma 4.2; its proof does not use that $u$ is a maximizer] $\lambda(E)=0$.
(K3) [Theorem 1.4] There are a measure $\nu$ on $\mathcal R$ and measures $\lambda_I$ on $I$ with $\lambda(B\cap S)=\int\lambda_I(B)d\nu(I)$ for all measurable $B\subset K$; $I\mapsto\lambda_I(B)$ is $\nu$-measurable; $\pi^{-1}(\mathcal G)$ is measurable for $\nu$-measurable $\mathcal G\subset\mathcal R$, where $\pi:S\to\mathcal R$ is the projection; and for $\nu$-almost every $I$, $\lambda_I$ has a positive density $f_I$ with respect to length such that $f_I^{1/(n-1)}$ is concave. (A $CD(0,n)$-needle has the density $e^{-\Psi}$ with $\Psi''\ge(\Psi')^2/(n-1)$, that is $(e^{-\Psi/(n-1)})''\le0$.)
*No integrability of $u$ and no moment condition occurs in (K1)--(K3).* The moment condition of the memoir belongs to Theorems 1.2 and 1.5, which are not used.

## 3. Reductions

If $\mu(C)=1$, take $T(x)=x$, $u=0$; then (b) is trivial, since $\mu(A)\ge\mu(C)=1$. This contains the point masses. Let $\theta=\mu(C)\in(0,1)$. By (B1) we may replace $\mathbb R^n$ by the affine hull of the support and $C$, $A$ by their intersections with $K$. So *$\mu$ has a continuous positive $\alpha$-concave density $p$ on an open convex set $K\subset\mathbb R^n$, $\kappa\le\frac1n$, $\alpha=\frac\kappa{1-n\kappa}$.* (A 1-Lipschitz function on the affine hull extends to $\mathbb R^n$.) For $n=1$ let $T$ be the nondecreasing map of (D1). A nondecreasing map on the line satisfies (a): this is classical, and it also follows as in 4.1--4.6 with the orientation of the components of $\{T(x)\ne x\}$. (b) is (D1). Let $n\ge2$.

## 4. Proof of Theorem 1 for $n\ge2$

**4.1. A potential without a moment condition.** *There are a 1-Lipschitz function $u$ on $\mathbb R^n$ and a coupling $\gamma$ of $\mu_C$ and $\mu$ such that $u(x)-u(y)=|x-y|$ for $\gamma$-almost all $(x,y)$.*
Let $B_R$ be the closed ball of radius $R$ with $\mu(C\cap B_R)>0$. For the cost $|x-y|$ and the two probability measures $\mu(\cdot|C\cap B_R)$ and $\mu(\cdot|B_R)$, which have compact supports, there are an optimal coupling $\gamma_R$ and a 1-Lipschitz function $u_R$ with $\int|x-y|d\gamma_R=\int(u_R(x)-u_R(y))d\gamma_R$ (Kantorovich--Rubinstein duality; the supremum is attained by Arzelà--Ascoli). So $u_R(x)-u_R(y)=|x-y|$ on $\operatorname{supp}\gamma_R$. We may assume $u_R(0)=0$. As $R\to\infty$, the marginals converge in total variation to $\mu_C$ and $\mu$, so the $\gamma_R$ are tight. For a sequence of $R$, $\gamma_R\to\gamma$ weakly and $u_R\to u$ locally uniformly. $\gamma$ is a coupling of $\mu_C$ and $\mu$. Every $(x,y)\in\operatorname{supp}\gamma$ is a limit of points $(x_R,y_R)\in\operatorname{supp}\gamma_R$, hence $u(x)-u(y)=|x-y|$.

**4.2. Almost every point lies on a ray.** We use (K1)--(K3) for $u|_K$. The marginals of $\gamma$ have densities and are carried by $K$. So for $\gamma$-almost all $(x,y)$ we have $x,y\in K\setminus E$. Let $(x,y)$ be such a pair, with $u(x)-u(y)=|x-y|$. *Either $x=y$, or $x,y\in S$ and $\pi(x)=\pi(y)$.* Indeed, if $x\ne y$, then $x,y$ lie in a common transport ray that is not a single point, and since $x,y\notin E$, they lie in its relative interior. So for measurable $B\subset K\setminus S$
$$\mu_C(B)=\gamma(x\in B)=\gamma(x=y\in B)=\gamma(y\in B)=\mu(B).$$
For $B=C\setminus S$ this gives $\mu(B)=\theta\mu(B)$, and for $B=K\setminus(S\cup C)$ it gives $0=\mu(B)$. As $\theta<1$, $\mu(K\setminus S)=0$.

**4.3. The conditional measures.** For $\nu$-almost every $I$ let $Z(I)=\int_Ip\,d\lambda_I>0$ and $\mu_I=p\lambda_I/Z(I)$. By (K3) and 4.2, $\int Z\,d\nu=\mu(S)=1$; so $Z(I)<\infty$ for almost every $I$, $\nu'=Z\nu$ is a probability measure, and
$$\mu(B)=\int\mu_I(B)\,d\nu'(I)\qquad(B\subset K\text{ measurable}).\tag{4.1}$$

**4.4. The needles are $\kappa$-concave.** $\mu_I$ has the density $pf_I/Z(I)$ on $I$, where $p$ is $\alpha$-concave, $\alpha>-\frac1n$, and $f_I$ is $q$-concave, $q=\frac1{n-1}$; so $\alpha+q>0$. By Hölder's inequality $M_\alpha(a,b;t)M_q(c,d;t)\ge M_\beta(ac,bd;t)$ for $a,b,c,d>0$ and $\frac1\beta=\frac1\alpha+\frac1q$ ($\beta=0$ if $\alpha=0$; $\beta=q$ if $\alpha=\infty$). [For $\alpha<0$: $\beta<0$, $\frac\alpha\beta=1+\frac\alpha q\in(0,1)$, and Hölder with the exponents $\frac\beta\alpha$ and $-\frac q\alpha$ gives $ta^\alpha+(1-t)b^\alpha=t(ac)^\alpha c^{-\alpha}+(1-t)(bd)^\alpha d^{-\alpha}\le M_\beta(ac,bd;t)^\alpha M_q(c,d;t)^{-\alpha}$; take the power $\frac1\alpha<0$. For $\alpha>0$ the inequality is Hölder's inequality for $(ac)^\beta$, $(bd)^\beta$.] So $pf_I$ is $\beta$-concave, and since $\frac1\alpha=\frac1\kappa-n$,
$$\frac1\beta=\frac1\kappa-n+(n-1)=\frac1\kappa-1,\qquad\beta=\frac\kappa{1-\kappa}.$$
This is the exponent of (B1) for $d=1$. *So $\mu_I$ is a $\kappa$-concave probability measure on the line of $I$ with the supporting interval $I$, for $\nu'$-almost every $I$, with the same $\kappa$.*

**4.5. Balance.** *For $\nu'$-almost every $I$: $\mu_I(C)=\theta$, and $\mu_I(C\cap\{u>s\})\ge\theta\,\mu_I(\{u>s\})$ for all $s\in\mathbb R$.*
Let $\mathcal G\subset\mathcal R$ be $\nu$-measurable and $S_{\mathcal G}=\pi^{-1}(\mathcal G)$. By 4.2, $x\in S_{\mathcal G}$ if and only if $y\in S_{\mathcal G}$, for $\gamma$-almost all $(x,y)$. So $\mu_C(S_{\mathcal G})=\mu(S_{\mathcal G})$, that is $\int_{\mathcal G}\mu_I(C)d\nu'=\theta\nu'(\mathcal G)$ for all $\mathcal G$; this is the first statement. Moreover $u(y)\le u(x)$ $\gamma$-almost everywhere, so
$$\mu(S_{\mathcal G}\cap\{u>s\})=\gamma(y\in S_{\mathcal G},u(y)>s)\le\gamma(x\in S_{\mathcal G},u(x)>s)=\mu_C(S_{\mathcal G}\cap\{u>s\}).$$
This holds for all $\mathcal G$, so the second statement holds for all rational $s$ and almost every $I$, and by continuity for all $s$.

**4.6. The map.** For $I$ as in 4.4 and 4.5 and $x\in C\cap I$ with $0<\mu_I(C\cap\{u<u(x)\})<\theta$ let $T(x)\in I$ be the point with
$$\mu_I(\{u<u(T(x))\})=\theta^{-1}\mu_I(C\cap\{u<u(x)\}).$$
It exists and is unique, because $\mu_I$ has a positive density on $I$. $T$ is nondecreasing on $I$ (with respect to $u$) and maps $\mu_I(\cdot\cap C)/\theta$ to $\mu_I$. It is defined for almost every $x\in C$. *Measurability:* the point of $I$ at which $u=\tau$ is $x+(\tau-u(x))\nabla u(x)$. So $T(x)=x+(\tau(x)-u(x))\nabla u(x)$, where $\tau(x)$ is the infimum of the rational $\tau$ with $\mu_{\pi(x)}(\{u<\tau\})\ge\theta^{-1}\mu_{\pi(x)}(C\cap\{u<u(x)\})$. By (K3), $x\mapsto\mu_{\pi(x)}(B)$ is measurable for every $B$, and $\mu_{\pi(x)}(C\cap\{u<u(x)\})=\sup\{\mu_{\pi(x)}(C\cap\{u<\tau'\}):\tau'\in\mathbb Q,\tau'<u(x)\}$. So $T$ is measurable; we change it on a null set to a Borel map.
*Push-forward:* by (4.1) and $\mu_I(C)=\theta$, $\mu_C(T^{-1}(B))=\int\theta^{-1}\mu_I(C\cap T^{-1}(B))d\nu'=\int\mu_I(B)d\nu'=\mu(B)$.
*Proof of (a).* By 4.5, $\mu_I(\{u<u(T(x))\})=1-\theta^{-1}\mu_I(C\cap\{u\ge u(x)\})\le1-\mu_I(\{u\ge u(x)\})=\mu_I(\{u<u(x)\})$. Hence $u(T(x))\le u(x)$, and $|x-T(x)|=u(x)-u(T(x))$, because both points lie on $I$. For $x_1,\dots,x_k\in C'$, $x_{k+1}=x_1$, we get $\sum|x_i-T(x_i)|=\sum(u(x_i)-u(T(x_{i+1})))\le\sum|x_i-T(x_{i+1})|$. If $\int|x|d\mu<\infty$, then $u$ is integrable for $\mu$ and $\mu_C$, and for every coupling $\gamma'$: $\int|x-y|d\gamma'\ge\int(u(x)-u(y))d\gamma'=\int u\,d\mu_C-\int u\,d\mu=\int|x-T(x)|d\mu_C$.

**4.7. Proof of (b).** By (4.1), for $\nu'$-almost every $I$ we have $\mu_I(C\setminus A)=0$, and the inequality in (I$_T$) holds for $\mu_I$-almost every $x\in C\cap I$ and all $y\in[x,T(x)]\subset I$. On $I$ the map $T$ is the map of (D1) for $m=\mu_I$, $D=C\cap I$, $s=\theta$. By 4.4 and (D1), $\mu_I(A)\ge\varphi_{\kappa,\delta}(\theta)$. Integration with respect to $\nu'$ gives $\mu(A)\ge\varphi_{\kappa,\delta}(\theta)$. ∎

*Corollary 2.* $A_\delta$ is universally measurable; choose a Borel set $C\subset A_\delta$ with $\mu(C)=\mu(A_\delta)$. For almost every $x\in C$ we have $T(x)\in K$, so for $y\in[x,T(x)]$ the segment $[x,y]$ lies in $K$ and contains $x\in A_\delta$. So (I$_T$) holds. ∎

**4.8. Proof of Proposition 3.** Let $u_1$ be 1-Lipschitz and let $T_1$ be an optimal map with $|x-T_1(x)|=u_1(x)-u_1(T_1(x))$ almost everywhere. Then $\int u_1d(\mu_C-\mu)$ is the minimal cost, so $u_1$ and $u$ both maximize $\int v\,d(\mu_C-\mu)$ over 1-Lipschitz functions $v$, and so does $v=\frac12(u+u_1)$. For every maximizer $v$ and every optimal coupling $\gamma$ we have $v(x)-v(y)=|x-y|$ $\gamma$-almost everywhere; so 4.2 applies to $v$ and gives $|\nabla v|=1$ almost everywhere on $K$. Hence $|\nabla u|=|\nabla u_1|=|\frac12(\nabla u+\nabla u_1)|=1$, $\nabla u=\nabla u_1$ almost everywhere, and $u-u_1$ is constant on $K$. By 4.2 and 4.5 every optimal coupling is a mixture of couplings of $\mu_I(\cdot\cap C)/\theta$ and $\mu_I$ on the rays $I$, and on each ray there is only one nondecreasing map. (The first part is Klartag's proof of his Corollary 4.7.) ∎

## 5. Proof of Theorem 4: bisection

Let $\theta=\mu(C)\in(0,1)$, $n\ge2$, and let $\mu$ have a density (§3). Let $\Pi_1,\Pi_2,\dots$ be an enumeration of all subspaces $\{x_i=s,\ x_k=s'\}$ with $i<k$ and $s,s'\in\mathbb Q$.

**5.1. Partitions.** We construct finite partitions $\mathcal P_0=\{\mathbb R^n\},\mathcal P_1,\dots$ of $\mathbb R^n$ into convex Borel sets, each a refinement of the preceding one, with $\mu(P\cap C)=\theta\mu(P)$ for all $P\in\mathcal P_j$. Let $\Pi_j=\{x_i=s,x_k=s'\}$ and $P\in\mathcal P_{j-1}$. For $\phi\in\mathbb R$ let $H_\phi=\{\ell_\phi\ge0\}$, $\ell_\phi(x)=(x_i-s)\cos\phi+(x_k-s')\sin\phi$. The function $\psi(\phi)=\mu(P\cap C\cap H_\phi)-\theta\mu(P\cap H_\phi)$ is continuous, because hyperplanes are null sets, and $\psi(\phi+\pi)=-\psi(\phi)$. So $\psi(\phi)=0$ for some $\phi=\phi_P$. We replace $P$ by $P\cap H_\phi$ and $P\setminus H_\phi$. Both sets are convex and have the required property.

**5.2. The limit sets are at most one-dimensional.** Let $P_j(x)$ be the element of $\mathcal P_j$ that contains $x$, and $N(x)=\bigcap_j\overline{P_j(x)}$. *$\dim N(x)\le1$ for every $x$.* Otherwise $N(x)$ contains a triangle $Q$. For some $i<k$ the projection $z\mapsto(z_i,z_k)$ is injective on the plane of $Q$. So the image of the relative interior of $Q$ is open and contains a rational point $(s,s')$. Let $\Pi_j=\{x_i=s,x_k=s'\}$; it contains a relative interior point $q$ of $Q$. By 5.1 the function $\ell_\phi$, $\phi=\phi_P$ with $P=P_{j-1}(x)$, has a constant sign ($\ge0$ or $\le0$) on $N(x)\supset Q$, and it vanishes at $q$. So it vanishes on $Q$. This is impossible, because $\ell_\phi$ is a nonzero affine function of $(z_i,z_k)$ and the image of $Q$ has interior points.

**5.3. Conditional measures.** Let $\mathcal F$ be the $\sigma$-algebra generated by all $\mathcal P_j$, and $x\mapsto\mu_x$ a regular conditional probability of $\mu$ given $\mathcal F$. By Lévy's theorem, for every bounded Borel function $g$ and $\mu$-almost every $x$
$$\int g\,d\mu_x=\lim_j\frac1{\mu(P_j(x))}\int_{P_j(x)}g\,d\mu .$$
With $g=\mathbf 1_C$: $\mu_x(C)=\theta$. With $g$ in a countable dense subset of $C_c(\mathbb R^n)$: $\mu(\cdot|P_j(x))\to\mu_x$ vaguely, hence weakly. So for almost every $x$, $\mu_x$ is $\kappa$-concave by (B2) and (B3), it is carried by $N(x)$, and $\mu_x(K)=1$. It is not a point mass, because $\mu_x(C)=\theta\in(0,1)$. By (B1) for $d=1$ it is a $\kappa$-concave measure with a continuous positive density on an open segment $I_x\subset K$, $\mu_x(I_x)=1$. Moreover $\mu_x(\{z:\mu_z=\mu_x\})=1$ for almost every $x$, because $z\mapsto\mu_z$ is an $\mathcal F$-measurable map to a Polish space.

**5.4. The map.** Let $\prec$ be the lexicographic order of $\mathbb R^n$; on every line it is one of the two natural orders. For almost every $x\in C$ let $T(x)\in I_x$ be the point with $\mu_x(\{z\prec T(x)\})=\theta^{-1}\mu_x(C\cap\{z\prec x\})$. The set of all $(x,y)$ such that $y\in\operatorname{supp}\mu_x$ and $\mu_x(\{z\prec y\})=\theta^{-1}\mu_x(C\cap\{z\prec x\})\in(0,1)$ is a Borel set, and it is the graph of $T$; so $T$ is a Borel map (on a Borel set of full measure). For almost every $x$ and $\mu_x$-almost every $z$ we have $\mu_z=\mu_x$; so on $I_x$ the map $T$ is the nondecreasing map of (D1) for $m=\mu_x$, $D=C\cap I_x$. Hence $\mu_C(T^{-1}(B))=\int\theta^{-1}\mu_x(C\cap T^{-1}(B))d\mu(x)=\int\mu_x(B)d\mu(x)=\mu(B)$. (b) follows from (D1) for almost every $\mu_x$ and integration, as in 4.7. ∎

## 6. In which sense is this a transport proof?

*What Theorem 1 says.* The scheme of Bobkov (2003, 2007), to which the source refers, is: take a map $T$ from $\mu_C$ to $\mu$, look at the segments $[x,T(x)]$, and use only the density of $A$ on them. For $n\ge2$ Theorem 1 shows that this information is sufficient for the sharp inequality (1.5), for a map that is defined by $\mu$ and $C$ alone, through a transport problem (Monge's cost $|x-y|$; unique in the sense of Proposition 3). With the known counterexamples the picture for the three classical maps is: Knothe no, Brenier no, Monge yes. In this literal sense the question of the source has the answer **yes in every dimension**, and for all $\kappa$.

*What it does not say.* (1) The proof of (b) for $n\ge2$ works on each transport ray separately; the inequality on the ray is the theorem in dimension one. This is a localization argument. In 4.1--4.5 the localization comes out of the transport problem itself (Evans--Gangbo, Klartag) and not from bisection, but the logical structure, "reduce to needles, then dimension one", is that of the known proofs. No estimate of a Jacobian of $T$, or of the interpolations between $x$ and $T(x)$, is used across the rays. (2) So the theorem does not give a proof of (1.5) that is independent of localization. Problem 11.1(b) of `paper/dilation-transport` asks for maps for which the implication "can be proved without a decomposition into needles"; this remains open. (3) Theorem 4 shows how little the word "plan" can mean: every needle decomposition that fixes the proportion of $C$ gives a plan. The point of Theorem 1 is that the plan is a natural one.
*The earlier judgement.* The sheet (item (d)) and the paper (Remark 8.12) mention this route for smooth densities with a finite first moment and "do not count it as an answer". What is new here: the complete proof for all $\kappa$-concave measures, and the formulation as a property of one classical transport map. Whether this changes the status is a question of interpretation. My proposal for the sheet: *dimension one: answered. Dimension $n\ge2$: answered in the literal sense (Theorem 1); open is a proof that does not decompose the measure into needles.*

## 7. Literature and credit

*Known:* Monge's problem and transport rays: Sudakov; Evans--Gangbo 1999; Caffarelli--Feldman--McCann 2002; Trudinger--Wang 2001; Ambrosio 2003; Feldman--McCann 2002 (uniqueness of the monotone optimal map, compact supports). The needle decomposition with a guiding function, for densities of class $CD(0,N)$ including $N<0$ and $N=\infty$: Klartag 2017. Cavalletti--Mondino 2017 extend it to nonsmooth spaces ($N$ finite). Tsuji 2021 derives sharp dilation inequalities from Klartag's theorem, with the proportion of the dilated set fixed on the needles and a rearrangement in dimension one. Bisection: Gromov--Milman, Lovász--Simonovits 1993, Kannan--Lovász--Simonovits 1995; as an extreme point theorem: Fradelizi--Guédon 2004. (1.5): Nazarov--Sodin--Volberg ($\kappa=0$), Bobkov--Nazarov, Fradelizi 2009. *From this project:* (D1).
*New as far as I can tell* (no new search was made; the searches of the sheet of December 2026 are used): Theorem 1 as a statement about Monge's map, and its proof for all $\kappa$-concave measures. The two devices (Lebesgue measure is disintegrated and then multiplied by $p$; the potential is a limit of potentials on balls) are simple and may be known.

## 8. The steps an auditor should attack hardest

1. 4.2: the use of (K2) and the case $x=y$; (K1)--(K3) for the incomplete manifold $K$ and for a function $u$ that is not a maximizer.
2. 4.4: Hölder's inequality for $\alpha<0$ and the bookkeeping of the exponents.
3. 4.5: monotonicity of $T$ in the direction of decreasing $u$.
4. (D1) for Borel sets $C$ and in the almost everywhere version.
5. 5.2 and 5.3: dimension of $N(x)$; $\mu_x$ is not a point mass.
6. §6: is the literal reading of the question fair?

First version complete: 22 December 2026, 06:32 PT.

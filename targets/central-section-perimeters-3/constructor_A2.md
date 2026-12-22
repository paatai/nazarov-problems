Curated by Paata Ivanisvili

# Constant perimeters of central sections: a global theorem for polars of zonoids, and what remains of N114

Constructor A, second file (the first one, `constructor_A.md`, is called [A1]; it is frozen). Problem N114 (Gardner, *Geometric Tomography*, Problem 7.6, existence). 22 December 2026; time and md5 in `MAIN_READY_2.txt`.

**Status: PROVED (Theorems 4 and 5, Proposition 6); the global question for arbitrary convex bodies stays open.** Theorem 4 is a global statement: no closeness to the ball is assumed. If the polar body of $K$ is a zonoid, equivalently if $K$ is the unit ball of a three-dimensional subspace of $L^1$, and all central sections of $K$ have the same perimeter, then $K$ is a ball.
Theorem 5 combines this with Theorem 1 of [A1]: the same holds for all bodies in a neighbourhood (Hausdorff metric) of this whole class. Proposition 6 reduces N114 to the sign of one explicit quantity $\mathcal T(K)$, which is nonnegative in all numerical experiments. Not claimed: $\mathcal T(K)\ge0$ for all convex bodies.

## 0. Claims (self-contained)

*Definitions.* As in [A1]: $B$ is the unit ball of $\mathbb R^3$, $\rho_K$ the radial function, $\mathrm{per}_K(u)$ the perimeter of $K\cap u^\perp$. $\|x\|_K=\min\{t\ge0:x\in tK\}$; so $\|\theta\|_K=1/\rho_K(\theta)$ on $S^2$. The polar body is $K^\circ=\{y:\langle x,y\rangle\le1\ \forall x\in K\}$; its support function is $\|\cdot\|_K$.
A zonoid is a limit, in the Hausdorff metric, of finite Minkowski sums of segments. An origin-symmetric convex body $L\subset\mathbb R^3$ is a zonoid if and only if its support function is $h_L(x)=\frac12\int_{S^2}|\langle x,u\rangle|\,d\nu(u)$ with a finite even Borel measure $\nu\ge0$ on $S^2$.

> **Theorem 4.** Let $K\subset\mathbb R^3$ be an origin-symmetric convex body such that $K^\circ$ is a zonoid (equivalently: the normed space $(\mathbb R^3,\|\cdot\|_K)$ is isometric to a subspace of $L^1[0,1]$). If $\mathrm{per}_K(u)$ does not depend on $u\in S^2$, then $K$ is a ball.
>
> **Theorem 5.** There is $\varepsilon_1>0$ with the following property. Let $K\subset\mathbb R^3$ be an origin-symmetric convex body with $\mathrm{per}_K\equiv2\pi$. If there is an origin-symmetric convex body $L$ such that $L^\circ$ is a zonoid and the Hausdorff distance of $K$ and $L$ is at most $\varepsilon_1$, then $K=B$.

Examples for Theorem 4: all ellipsoids, the unit balls of $\ell_p^3$ for $1\le p\le2$, the polars of all origin-symmetric zonotopes (such as the octahedron and the cuboctahedron, the polars of the cube and of the rhombic dodecahedron), and all bodies whose norm is close to the Euclidean one in $C^k$, $k$ large.

> **Proposition 6.** For an origin-symmetric convex body $K$ let $p=\|\cdot\|_K$ on $S^2$, and let $p_\delta$ be the mollifications of $p$ by rotations (Section 2). If $\mathrm{per}_K\equiv2\pi$, then the limit
> $$\mathcal T(K)=\lim_{\delta\to0}\int_{S^2}\Big(\mathrm{per}_K(u)-\int_{S^2\cap u^\perp}\rho_K\Big)\,(\mathcal C^{-1}p_\delta)(u)\,d\sigma(u)$$
> exists ($\mathcal C$ is the cosine transform), and $K$ is a ball as soon as $\mathcal T(K)\ge0$.

**Claim ledger.** Theorems 4, 5, Proposition 6 [proved; three elementary inequalities in one or two real variables are verified by interval arithmetic, `code_A/verify_theorem4.py`, output `verify_theorem4.out`]. $\mathcal T(K)\ge0$ for all convex $K$ [open; numerical support in Section 6].

**The idea.** $\mathrm{per}_K\ge R\rho_K$, so constant perimeter $2\pi$ gives $R\rho_K\le2\pi$, and we integrate this against the generating measure $\nu\ge0$ of the zonoid $K^\circ$. This gives $\mathrm{avg}(1/\rho)\ge1+\frac12\mathrm{avg}|\nabla\log\rho|^2$. On the other hand the average perimeter is $2\pi$, and the Poincaré inequality for even functions on $S^2$, whose first eigenvalue is $6$,
gives the opposite strict inequality if $\rho$ is not constant (the linearized comparison is $\frac1{6}+\frac14<\frac12$). Constant perimeter also gives a priori bounds for $\rho$, in whose range the second inequality can be checked.

## 1. A priori bounds

We write $\mathrm{avg}\,h=\frac1{4\pi}\int_{S^2}h\,d\sigma$. Let $\mathrm{per}_K\equiv2\pi$, $\rho=\rho_K$, $p=1/\rho$, $y=\log\rho$, $x=|\nabla y|$ (defined almost everywhere). $R$ is the Funk transform.

(1.1) $R\rho(u)\le2\pi$ for every $u$, because $\mathrm{per}_K(u)=\int_0^{2\pi}\sqrt{\rho^2+\rho_t^2}\,dt$ along $C_u=S^2\cap u^\perp$.

(1.2) $\mathrm{avg}\big[\rho\,\mathcal E(x)\big]=1$ with $\mathcal E(x)=\frac1{2\pi}\int_0^{2\pi}\sqrt{1+x^2\cos^2\psi}\,d\psi$. Indeed $\int_{S^2}\mathrm{per}_K\,d\sigma=\int_{S^2}\int_0^{2\pi}\sqrt{\rho^2+|\nabla\rho|^2\cos^2\psi}\,d\psi\,d\sigma$. By concavity of the square root, $1\le\mathcal E(x)\le\sqrt{1+x^2/2}\le1+x^2/4$.

(1.3) $\rho\le M_0:=\sqrt{\pi^2/4-1}=1.21136\ldots$ *Proof.* Let $\rho(x_M)=\max\rho=:M$. For every unit vector $e\perp x_M$ the section of $K$ by the plane of $x_M$ and $e$ contains the rhombus with vertices $\pm Mx_M$, $\pm\rho(e)e$, so $4\sqrt{M^2+\rho(e)^2}\le2\pi$. Hence $K\cap x_M^\perp$ lies in the disc of radius $\sqrt{\pi^2/4-M^2}$. Its perimeter is $2\pi$, so $\pi^2/4-M^2\ge1$. ∎

(1.4) $\rho\ge\mu_0:=0.56$. *Proof.* Let $\rho(x_m)=\min\rho=:\mu$ and suppose $\mu<0.56$. The ball $\mu B\subset K$ touches $\partial K$ at $\mu x_m$, so the supporting plane of $K$ there is orthogonal to $x_m$ and $K\subset\{|\langle x,x_m\rangle|\le\mu\}$. By (1.1) with $u=x_m$ there is a unit vector $e\perp x_m$ with $r:=\rho(e)\le1$. Let $S$ be the section of $K$ by the plane of $e$ and $x_m$, with coordinates
$(a,s)\leftrightarrow ae+sx_m$. $S$ is symmetric, contains $(0,\pm\mu)$, and $(r,0)\in\partial S$. A supporting line of $S$ at $(r,0)$ is not $\{s=0\}$, so it has the form $a-cs=r$, and we may assume $c\ge0$. By symmetry and (1.3), $S$ lies in $\Pi_c=\{|s|\le0.56,\ |a-cs|\le1,\ a^2+s^2\le M_0^2\}$. Perimeter is monotone for convex sets, so the perimeter of $\Pi_c$ is at least $2\pi$. But it is smaller than $2\pi$ for every $c\ge0$:

- Let $\ell=\sqrt{M_0^2-0.56^2}$. If $1+0.56c\le\ell$, the parallelogram lies in the disc and its half perimeter is $2+1.12\sqrt{1+c^2}\le3.1306<\pi$.
- If $c\ge3$, then $\Pi_c$ lies in the intersection of the disc of radius $M_0$ with a strip of half-width $1/\sqrt{1+c^2}\le1/\sqrt{10}$, and the half perimeter is at most $2.979$.
- In between, two vertices of the parallelogram are cut off by the circle and the half perimeter is
$$\sqrt{1+c^2}\,s_1+M_0\Big(\arcsin\frac{0.56}{M_0}-\arcsin\frac{s_1}{M_0}\Big)+(\ell+1-0.56c)+0.56\sqrt{1+c^2},\qquad s_1=\frac{-c+\sqrt{c^2+(1+c^2)(M_0^2-1)}}{1+c^2}.$$
Interval arithmetic gives the upper bound $3.1307<\pi$ [(V1) in `verify_theorem4.py`]. ∎

## 2. The zonoid inequality

**Mollification.** Let $\eta_\delta\ge0$ be a smooth probability density on $SO(3)$, invariant under $U\mapsto U^{-1}$, supported in the rotations by angles $\le\delta$, and $p_\delta(\theta)=\int_{SO(3)}p(U^{-1}\theta)\eta_\delta(U)\,dU$. For a norm $p$ the function $p_\delta$ is smooth and again (the restriction to $S^2$ of) a norm. $\int p_\delta=\int p$, $p_\delta\to p$ uniformly, and $\nabla p_\delta\to\nabla p$ in $L^2$ if $p$ is Lipschitz.
For $b\in C^\infty_{\rm even}$ and $w=\mathcal Cb=\frac12\int|\langle\cdot,u\rangle|b(u)d\sigma(u)$ we have $Rb=\Delta w+2w$ ([A1], Lemma 4.1) and $\int w=\pi\int b$.

**Lemma 2.1.** Let $K$ be an origin-symmetric convex body, $p=\|\cdot\|_K$, and $b_\delta=\mathcal C^{-1}p_\delta$. Then
$$\lim_{\delta\to0}\int_{S^2}(R\rho)\,b_\delta\,d\sigma=4\pi\,\big(2+\mathrm{avg}\,x^2\big),\qquad\int_{S^2}b_\delta\,d\sigma=4\,\mathrm{avg}\,p .$$
If $K^\circ$ is a zonoid, then $b_\delta\ge0$; if in addition $\mathrm{per}_K\equiv2\pi$, then
$$\mathrm{avg}\,\frac1\rho\ \ge\ 1+\tfrac12\,\mathrm{avg}\,x^2.\tag{2.1}$$

*Proof.* $R$ is symmetric, so $\int(R\rho)b_\delta=\int\rho\,Rb_\delta=\int\rho(\Delta p_\delta+2p_\delta)=-\int\langle\nabla\rho,\nabla p_\delta\rangle+2\int\rho p_\delta$, which tends to $-\int\langle\nabla\rho,\nabla p\rangle+8\pi=\int\frac{|\nabla p|^2}{p^2}+8\pi$, because $\rho=1/p$. And $|\nabla p|/p=x$. The second formula is $\int b_\delta=\frac1\pi\int p_\delta=\frac1\pi\int p$.
If $K^\circ$ is a zonoid with generating measure $\nu$, then $p_\delta=\frac12\int|\langle\cdot,u\rangle|\,d\nu_\delta(u)$ with $\nu_\delta=\int(U_*\nu)\,\eta_\delta(U)dU$, which has a smooth density; by injectivity of $\mathcal C$ on even functions this density is $b_\delta$, so $b_\delta\ge0$. Then (1.1) gives $\int(R\rho)b_\delta\le2\pi\int b_\delta=8\pi\,\mathrm{avg}\,p$; let $\delta\to0$. ∎

## 3. The opposite inequality

**Lemma 3.1.** Let $y$ be an even Lipschitz function on $S^2$ with $\log\mu_0\le y\le\log M_0$, $\rho=e^y$, $x=|\nabla y|$. Suppose
$$\text{(a)}\ \ \mathrm{avg}[\rho\,\mathcal E(x)]=1,\qquad\text{(b)}\ \ \mathrm{avg}\,\rho^{-1}\ge1+\tfrac12\mathrm{avg}\,x^2 .$$
Then $y\equiv0$.

*Proof.* *Step 1.* By (1.2) and the Cauchy–Schwarz inequality $1\le\mathrm{avg}[\rho\sqrt{1+x^2/2}]\le(\mathrm{avg}\,\rho^2)^{1/2}(1+\frac12\mathrm{avg}\,x^2)^{1/2}$, so by (b)
$$\mathrm{avg}\,\rho^2\cdot\mathrm{avg}\,\rho^{-1}\ge1.\tag{3.1}$$
Also $\mathrm{avg}\,\rho\le\mathrm{avg}[\rho\mathcal E(x)]=1$.

*Step 2. The functions $\varphi_k$.* For $1\le k\le1.612$ let $\varphi_k(t)=\int_0^t\sqrt{\frac12-\frac k4e^s}\,ds$, $t\le\log M_0$; this is well defined since $1.612\,M_0<2$. $\varphi_k$ is increasing and concave. Let $m_k$ be the number with $\varphi_k(m_k)=\mathrm{avg}\,\varphi_k(y)$; it lies between $\min y$ and $\max y$ and depends continuously on $k$. By Jensen's inequality $m_k\le\mathrm{avg}\,y\le\log\mathrm{avg}\,\rho\le0$.
*Claim: $m_k\ge-0.4$.* For every $k\in[1,1.612]$ there are $s,\ell'>0$ such that
$$s\rho^2+\frac1{s\rho}-2\le\ell'\big(\varphi_k(\log\rho)-\varphi_k(-0.4)\big)\qquad\text{for all }\rho\in[\mu_0,M_0]\tag{3.2}$$
[(V2); the script lists the parameters for 31 intervals of $k$]. By (3.1) the average of the left side is at least $2\sqrt{\mathrm{avg}\rho^2\,\mathrm{avg}\rho^{-1}}-2\ge0$. So $\mathrm{avg}\,\varphi_k(y)\ge\varphi_k(-0.4)$.

*Step 3. Choice of $k$.* Let $T(m)=1+\frac12\min(-m,0.16)$ for $m\in[-0.4,0]$. The function $h(k)=ke^{m_k}-T(m_k)$ is continuous on $[1,1.612]$; $h(1)\le1-1=0$, and $h(1.612)\ge0$ because $T(m)e^{-m}\le1.08\,e^{0.4}<1.612$. Fix $k$ with $h(k)=0$ and put $m=m_k$, $\tau=T(m)=ke^m$, $\mathsf q=e^{-m}$, $z=y-m$ and
$$\Phi(z)=\varphi_k(m+z)-\varphi_k(m)=\tfrac12\int_0^z\sqrt{2-\tau e^s}\,ds .$$
Then $\mathrm{avg}\,\Phi(z)=0$ by the definition of $m_k$.

*Step 4. A pointwise inequality.* For $m\in[-0.4,0]$, $\tau=T(m)$, $\mathsf q=e^{-m}$ and all $z$ with $\log\mu_0\le m+z\le\log M_0$,
$$P(m,z):=6\Phi(z)^2+0.93\,m\,\Phi(z)-\Big[\mathsf q(e^{-z}-1)+\tau(e^z-1)-(\tau-1)(\mathsf q-1)\Big]\ge0,\quad\text{with equality only for }m=z=0.\tag{3.3}$$
[(V3): the second derivatives show that $P$ is strictly convex on $[-0.03,0]\times[-0.06,0.06]$ with critical point $(0,0)$ and $P(0,0)=0$; on the rest of the region interval arithmetic gives $P>0$.] Near $(0,0)$ one has $P=\frac12m^2+0.035\,|m|z+\frac12z^2+\dots$

*Step 5. End.* Let $G(t)=e^{-t}-1+k(e^t-1)$. Then $\mathrm{avg}\,\rho^{-1}-1=\mathrm{avg}\,G(y)+k(1-\mathrm{avg}\,\rho)$, and by (a) and (1.2) $1-\mathrm{avg}\,\rho=\mathrm{avg}[\rho(\mathcal E(x)-1)]\le\frac14\mathrm{avg}[\rho x^2]$. So (b) implies
$$\mathrm{avg}\Big[x^2\Big(\frac12-\frac k4e^y\Big)\Big]\le\mathrm{avg}\,G(y).$$
The left side is $\mathrm{avg}\,|\nabla(\varphi_k\circ y)|^2$. The function $\varphi_k\circ y$ is even and Lipschitz, and the eigenvalues of $-\Delta$ on nonconstant even functions are $\ge6$, so the left side is at least $6\,\mathrm{avg}\,\Phi(z)^2$. The bracket in (3.3) is $G(m+z)$, since $ke^{y}=\tau e^z$ and $e^{-y}=\mathsf qe^{-z}$. With $\mathrm{avg}\,\Phi=0$ we get $\mathrm{avg}\,P(m,z)\le0$. By (3.3)
$P(m,z)=0$ almost everywhere, so $m=0$ and $z=0$ almost everywhere, that is, $y\equiv0$. ∎

## 4. Proof of Theorem 4

Multiply $K$ by a constant so that $\mathrm{per}_K\equiv2\pi$ (this does not change the class). By (1.3) and (1.4), $\log\mu_0\le y\le\log M_0$; (1.2) is hypothesis (a) of Lemma 3.1, and (2.1) is hypothesis (b). So $\rho\equiv1$. The equivalence in the statement is classical (Bolker 1969; Schneider–Weil 1983; Koldobsky 2005, Chapter 6): $\|\cdot\|_K$ is the norm of a subspace of $L^1$ if and only if it has a representation $\frac12\int|\langle x,u\rangle|d\nu(u)$, $\nu\ge0$. ∎

*Remark.* The proof uses only: $R\rho_K\le2\pi$ for all $u$, $\mathrm{avg}\,\mathrm{per}_K=2\pi$, and the bounds (1.3), (1.4).

## 5. Proof of Theorem 5

Suppose that there are $K_n\ne B$ with $\mathrm{per}_{K_n}\equiv2\pi$ and $L_n$ with $L_n^\circ$ zonoids and Hausdorff distance $d_H(K_n,L_n)\to0$. By (1.3), (1.4) all $K_n$ lie between $\mu_0B$ and $M_0B$, so for a subsequence $K_n\to K_0$, an origin-symmetric convex body, and $L_n\to K_0$. Sections by $u^\perp$ converge as well (all bodies contain $\mu_0B$), and perimeter is continuous on planar convex bodies; so $\mathrm{per}_{K_0}\equiv2\pi$.
Polarity is continuous on bodies between two fixed balls and the class of zonoids is closed, so $K_0^\circ$ is a zonoid. By Theorem 4, $K_0=B$. So $K_n\to B$, and Theorem 1 of [A1] gives $K_n=B$ for large $n$, a contradiction. ∎

## 6. What is left of N114

**6.1 Proof of Proposition 6.** Let $\mathrm{per}_K\equiv2\pi$. By Lemma 2.1, $\int\mathrm{per}_K\,b_\delta=2\pi\int b_\delta=8\pi\,\mathrm{avg}\,p$ and $\int(R\rho)b_\delta\to4\pi(2+\mathrm{avg}\,x^2)$. So the limit exists and
$$\mathcal T(K)=8\pi\Big(\mathrm{avg}\,\frac1\rho-1-\frac12\mathrm{avg}\,x^2\Big).$$
If $\mathcal T(K)\ge0$, then (b) of Lemma 3.1 holds, and as in Section 4 we get $\rho\equiv1$. ∎

So a counterexample to N114 must have $\mathcal T(K)<0$. For a smooth body $\mathcal T(K)$ is $\int(\mathrm{per}_K-R\rho_K)\,\mathcal C^{-1}p\,d\sigma$, for any $K$ (constant perimeters are not needed for this definition), and we may ask for its sign.

**6.2 The structure of $\mathcal T(K)$** [proved for smooth $K$]. Let $F=\sqrt{\rho^2+\rho_\tau^2}$ on the pairs $(\theta,\tau)$, $b=\mathcal C^{-1}p$ and $q=\nabla^2p+pg_0$. Convexity of $K$ means $q\ge0$. From $F^2=\rho^2+\rho_\tau^2$ we have $F-\rho=\frac{\rho_\tau^2}{2\rho}-\frac{(F-\rho)^2}{2\rho}$. By (1.1) and Lemma 4.1 of [A1]
$$\mathcal T(K)=\frac12\int_{S^2}\frac1\rho\,\big((\operatorname{tr}q)|\nabla\rho|^2-q(\nabla\rho,\nabla\rho)\big)\,d\sigma-\int_{S^2}\int_{C_\theta}\frac{(F-\rho)^2}{2\rho}\,b(u)\,du\,d\sigma(\theta).\tag{6.1}$$
The first term is nonnegative because $q\ge0$. The second one is of fourth order in the slopes: $0\le(F-\rho)^2/(2\rho)\le\rho x^4/8$. If $b\ge0$ (the case of Theorem 4), the sum is nonnegative, since $F\ge\rho$. In general $b$ changes sign. As a function of the direction $\tau$, the Fourier coefficient of $F$ at frequency $4$ is $-\frac{x^4}{64}\rho(1+o(1))$, and only the frequencies $\ge4$ are not local in (6.1):
the moments of $b$ over $C_\theta$ of orders $0$ and $2$ are given by $q(\theta)$, those of order $4,6,\dots$ are singular integrals of $q$.

**6.3 Numerical experiments** (`code_A/energy_test.py`, `energy_parts.py`, `energy_search.py`, `t_search.py`; norms $(\sum|\langle x,v_i\rangle|^q+\varepsilon|x|^q)^{1/q}$, harmonics up to degree $48$). Let $D=\mathrm{avg}\,x^2$. [numerical]

- For all tested bodies (ellipsoids up to aspect ratio $6$, boxes, smoothed octahedra, cubes, cuboctahedra, prisms, about $10^3$ random bodies with local minimization), $\mathcal T(K)/(8\pi D)$ was positive; the smallest value found for radial ratio $\le2.2$ was $0.04$. The nonlocal part (all frequencies $\ge4$ together, divided by $8\pi$) was at most $0.021\,D$ in absolute value for ratio $\le3.5$, and usually below $0.001D$.
- The inequality of Lemma 3.1 in the homogeneous form $\mathrm{avg}\frac1\rho\cdot\frac1{2\pi}\mathrm{avg}\,\mathrm{per}_K<1+\frac D2$ held for all tested bodies, with a gap $\ge0.04D$.
- So the inequality
$$\int_{S^2}\mathrm{per}_K\;\mathcal C^{-1}(\|\cdot\|_K)\,d\sigma\ \ge\ 4\,\mathrm{avg}(\|\cdot\|_K)\,\mathrm{avg}(\mathrm{per}_K)\qquad(K\text{ origin-symmetric and convex}),\tag{ZI}$$
with equality only for balls, was true in all experiments, with a gap between $0.16D$ and $1.2D$ (times $8\pi$). (ZI) implies a positive answer to N114.

**6.4 The missing estimate.** For N114 it is enough to show $\mathcal T(K)\ge-cD$ with a small absolute constant $c>0$ for bodies with $\mathrm{per}_K\equiv2\pi$ (Lemma 3.1 has some room). By (6.1) this is a bound for a singular integral of the curvature tensor $q\ge0$ against a function of the gradient that is of size $x^4/64$. For bodies with bounded $q$ it follows from $L^2$ bounds if the slopes are not too large. The difficulty is a uniform bound
for bodies with edges (where $q$ is a measure and the gradient jumps), together with constants that are good enough for slopes of order one. At an edge the two effects cancel, because there $b$ is concentrated on the direction of the edge, along which the derivative of $\rho$ does not jump.

## 7. Literature

*Quoted facts.* Zonoids and $L^1$: E. D. Bolker, *A class of convex bodies*, Trans. Amer. Math. Soc. 145 (1969), 323–345; R. Schneider, W. Weil, *Zonoids and related topics*, in: Convexity and Its Applications (1983), 296–317; A. Koldobsky, *Fourier Analysis in Convex Geometry*, Math. Surveys Monogr. 116 (2005).
*Verdict.* Theorems 4, 5 and Proposition 6: NEW AS FAR AS WE CAN TELL (searches as in [A1], Section 11). *Method.* The use of the generating measure of the polar body as a test measure is in the spirit of the Busemann–Petty problem (comparison of $\int A_K\,d\mu$ for a representing measure $\mu$; Lutwak, Gardner–Koldobsky–Schlumprecht 1999). The combination with the Poincaré inequality on even functions is new here as far as we can tell.

## 8. Steps to attack

1. (1.4): the reduction to the one-parameter family $\Pi_c$, and the range of $c$.
2. Lemma 3.1, Steps 2–4: the order of the choices ($k$ first, then $m_k$, then $\tau$), continuity of $k\mapsto m_k$, and that (3.2) is used with the same $k$.
3. The script: enclosures of $\Phi$ (concave integrand: trapezoidal rule below, midpoint rule above the integral), mean value form, second derivatives near $(0,0)$.
4. Lemma 2.1: the limit $\delta\to0$ for a norm that is only Lipschitz.
5. Theorem 5: uses Theorem 1 of [A1] at the end.

## 9. Proposed sheet text (LaTeX), after item (iv)

```latex
\item[(v)] \emph{A global result.} If the polar body $K^\circ$ is a zonoid, i.e.\ if $K$ is the unit ball of a three-dimensional subspace of $L^1$ (for instance an ellipsoid, the unit ball of $\ell_p^3$,
$1\le p\le2$, or the polar of a zonotope), and $\mathrm{per}_K$ is constant, then $K$ is a ball. No closeness to the ball is assumed. The same holds for all $K$ in a Hausdorff neighbourhood of this class (normalized by $\mathrm{per}_K\equiv2\pi$).
\emph{Proof in brief.} $\mathrm{per}_K\ge R\rho_K$ ($R$ the Funk transform). Integrating $R\rho_K\le2\pi$ against the generating measure of $K^\circ$ gives
$\operatorname{avg}\rho^{-1}\ge1+\frac12\operatorname{avg}|\nabla\log\rho|^2$. On the other hand $\operatorname{avg}\mathrm{per}_K=2\pi$ and the Poincar\'e inequality for even functions on $S^2$ (first eigenvalue $6$)
give the opposite strict inequality for nonconstant $\rho$ in the range $0.56\le\rho\le1.212$, which is forced by $\mathrm{per}_K\equiv2\pi$; three elementary inequalities are checked by interval arithmetic.
For a general convex body with $\mathrm{per}_K\equiv2\pi$ the same argument shows that $K$ is a ball if $\int(\mathrm{per}_K-R\rho_K)\,\mathcal C^{-1}\|\cdot\|_K\,d\sigma\ge0$ ($\mathcal C$ the cosine transform); in numerical experiments this quantity is positive for all convex bodies.
```

## Errata after the audit (22 December 2026, 08:20 PT)

Audit: `audit_hostile_A2.md`, md5 `ac5c40a8a4af4a7eb538a8042d477649`, Section 4 (F1–F6). The audited text is everything above this section (md5 `2252f4d93381babaf41609a6eb102e4a`). Theorems 4, 5, Proposition 6 and their proofs do not change.

- E1 (claim ledger, Sections 6.1 and 6.3, last sentence of Section 9). The expectation "$\mathcal T(K)\ge0$ for all convex bodies" is withdrawn. It was labelled open; by a remark of the auditor it is false: $\mathcal T(K)=0$ for the ball with disjoint pairs of opposite caps cut off, and $\mathcal T$ takes small negative values near such bodies (`audit_hostile_A2.md`, Section 5; one reader). Read "for all bodies that were tested".
- E2 (Section 6.4). That a bound $\mathcal T(K)\ge-cD$ is sufficient was stated without proof. The auditor verified it with $c=8\pi/200$ (same proof, `code_audit_A2/verify_variant.py`; one reader).
- E3 (formula (3.2)). The parameters $(s,\ell')$ are printed in `audit_hostile_A2.md`, Section 3.
- E4 (remark at the end of Section 4). Add the hypothesis that $K^\circ$ is a zonoid. In elementary form Proposition 6 says: $\mathrm{per}_K\equiv2\pi$ and $\mathrm{avg}\frac1\rho\ge1+\frac12\mathrm{avg}|\nabla\log\rho|^2$ imply $K=B$.
- E5 (examples). Zonotopes with interior points; $C^k$ with $k\ge4$. The isometric embedding of $\ell_p^3$, $1\le p\le2$, into $L^1$ is due to Bretagnolle, Dacunha-Castelle and Krivine (1966).
- E6 (context). The bodies of Theorem 4 are the polar projection bodies (Minkowski).
- *A simpler proof.* The inequality of Lemma 3.1 also follows from a planar inequality for the sections, `blind_reconstruction_A2.md`, Lemmas 1, 2 and Proposition 3. That proof needs one inequality in one real variable, which can be checked by hand (`AUDIT.md`, Part 2). It is the proof on the sheet.

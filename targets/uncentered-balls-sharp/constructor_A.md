Curated by Paata Ivanisvili

# N029, question (a) for Euclidean balls: the sharp lower bound $\|Mf\|_p\ge(\frac p{p-1})^{1/p}\|f\|_p$ in every dimension

Problem: N029 (Ivanisvili--Jaye--Nazarov 2017, §1.1): the true dependence of $A(n,p,\lambda)-1$ on the dimension $n$. Role: constructor A, eighteenth pass. Started 00:35 PT, report complete 01:10 PT, 22 December 2026.

**Status: PROVED (constructor's claim; not yet audited).** For the uncentered operator ($\lambda=1$) over Euclidean balls question (a) is answered completely:
$$A_{\rm ball}(n,p,1)=\Bigl(\frac p{p-1}\Bigr)^{1/p}\qquad\text{for every }n\ge1\text{ and every }1<p<\infty .$$
There is no dependence on $n$ at all. The reason is an exact identity: every bounded open set is a fractional disjoint union of balls that touch its complement.

What this changes on the sheet:
- *Still open* there: "the exact order of $\varepsilon^*(n,p,1)$ in $p$ and its sharp value". For balls the sharp value is now known in every dimension.
- *Conjecture in item (iv)*: "$c_{\rm ball}(n,p)\to\infty$" as $n\to\infty$. **It is false**: $c_K(n,p)\le\frac p{p-1}$ for every $n$ and every symmetric convex body $K$.
- *Fourth pass, §8 item 1*: (M2) with an absolute constant, i.e. the two-sided coverage (TSC$_\beta$) with $\beta$ independent of $n$. For balls it holds with the best constant $\beta=1$.
- *Second pass*: for cubes and every $n\ge2$ the inequality $\int_{\{Mf>t\}}f\le t|\{Mf>t\}|$ is false. For balls it is true in every dimension. Balls and cubes behave differently.

*Not claimed:* anything new on lower bounds for cubes.

## 1. Claims (self-contained)

**Notation.** $B(a,\rho)$ is the open, $\bar B(a,\rho)$ the closed Euclidean ball, $\beta=|B(0,1)|$. For $0\le f\in L^1_{\rm loc}(\mathbb R^n)$, $Mf(x)$ is the supremum of the averages of $f$ over all closed balls that contain $x$. $M^K$ is the same operator for the family $\{a+rK\}$, $K$ a centrally symmetric convex body, and $c_K(n,p)=\inf_{0\le f\in L^p,f\ne0}\|M^Kf\|_p^p/\|f\|_p^p$; so $A_K(n,p,1)=c_K(n,p)^{1/p}$.

> **Theorem 1.** Let $U\subset\mathbb R^n$ be bounded, open and non-empty. There is a finite Borel measure $m$, of total mass $|U|$, on the set of balls $B(a,\rho)\subset U$ with $\partial B(a,\rho)\cap U^c\ne\emptyset$, such that $\int|B|^{-1}\mathbf 1_B(y)\,dm(B)=1$ for a.e. $y\in U$.

> **Theorem 2.** For all $n\ge1$, $0\le f\in L^1_{\rm loc}(\mathbb R^n)$, $t>0$: $\ \int_{\{Mf>t\}}f\le t\,|\{Mf>t\}|$.

> **Theorem 3.** (a) $c_{\rm ball}(n,p)=\frac p{p-1}$ for all $n\ge1$, $1<p<\infty$. (b) $\inf_{0<|E|<\infty}|\{M\mathbf 1_E>t\}|/|E|=\frac1t$ for all $n\ge1$, $0<t<1$. (c) For every symmetric convex body $K$: $c_K(n,p)\le\frac p{p-1}$ and $\inf_E|\{M^K\mathbf 1_E>t\}|/|E|\le\frac1t$.

By linear invariance Theorems 1--3 hold for every ellipsoid in place of the ball.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Lemma 1 (finite sets: the solid angles add up to exactly 1) | [proved], §3 |
| C2 | Lemma 2 (approximation of an open set) | [proved], §4 |
| C3 | Theorem 2 | [proved], §5 |
| C4 | Theorem 1 | [proved], §6 |
| C5 | Theorem 3: lower bounds (a), (b) from Theorem 2; upper bounds (c) by multi-scale functions | [proved], §7 |
| C6 | Remarks of §8 (almost centred operator, hyperbolic space, other norms) | [proved], short; not used |
| C7 | The identity of Lemma 1 was confirmed for random sets, $n\le4$ | [numerical], §9 |

**The idea.** Let $U^c$ be a finite set $Z$, and let $C_z$ be the Voronoi cells. From $z\in Z$ send a ray in the direction $\omega$ and follow it until it leaves $C_z$, at the time $T_z(\omega)$. The balls $B(z+\tau\omega,\tau)$ have $z$ on the boundary, contain no point of $Z$ and increase with $\tau$; keep only the largest one, $B_z(\omega)=B(z+T_z(\omega)\omega,T_z(\omega))$, with the mass $|B_z(\omega)|d\sigma(\omega)$. In polar coordinates this mass is just the volume of the cell. How often is a point $y$ covered? $y$ is caught by the ray at the moment when the centre $c$ is equidistant from $y$ and $z$. The reflection in the bisector of $y$ and $z$ fixes $c$ and exchanges $z$ and $y$. So the solid angle, seen from $z$, of the rays that catch $y$ equals the solid angle, seen from $y$, of the common face of the cells of $y$ and $z$ in the Voronoi diagram of $Z\cup\{y\}$. The faces of the cell of $y$ fill the whole sphere of directions at $y$. Hence every $y$ is covered with total weight exactly one. Applied to $U=\{Mf>t\}$: on every ball that touches $U^c$ the average of $f$ is at most $t$, therefore the average of $f$ over $U$ is at most $t$.

## 3. The key lemma

$\sigma$ is the rotation invariant probability measure on $\mathbb S^{n-1}$ ($n=1$: mass $\frac12$ at $\pm1$). Let $Z\subset\mathbb R^n$ be finite and non-empty. For $z\in Z$ let
$$C_z=\{x:|x-z|<|x-z'|\ \ \forall z'\in Z\setminus\{z\}\},\qquad T_z(\omega)=\sup\{\tau\ge0:z+\tau\omega\in C_z\}\in(0,\infty],\ \ \omega\in\mathbb S^{n-1}.$$
$C_z$ is open, convex and contains $z$, so $z+\tau\omega\in C_z$ exactly for $0\le\tau<T_z(\omega)$. Explicitly, $T_z(\omega)$ is the minimum of $\frac{|z'-z|^2}{2\omega\cdot(z'-z)}$ over the $z'\in Z$ with $\omega\cdot(z'-z)>0$ ($\infty$ if there are none); so $T_z$ is a Borel function. If $T_z(\omega)<\infty$, put
$$B_z(\omega)=B\bigl(z+T_z(\omega)\omega,\ T_z(\omega)\bigr).$$
Then $z\in\partial B_z(\omega)$, and $B_z(\omega)\cap Z=\emptyset$, because $\operatorname{dist}(z+\tau\omega,Z)=\tau$ for $\tau<T_z(\omega)$ and hence for $\tau=T_z(\omega)$.

**Lemma 1.** Let $y\notin Z$ and suppose that $V=\{x:|x-y|<\operatorname{dist}(x,Z)\}$ is bounded. Then
$$\sum_{z\in Z}\sigma\{\omega:\ T_z(\omega)<\infty,\ y\in B_z(\omega)\}=1 .$$

*Proof.* $V$ is an intersection of finitely many open half-spaces that contain $y$. For $\theta\in\mathbb S^{n-1}$ let $s(\theta)\in(0,\infty)$ be the number with $y+s\theta\in V\iff s<s(\theta)$ ($s\ge0$), and $c(\theta)=y+s(\theta)\theta\in\partial V$. Then $|c(\theta)-y|=s(\theta)=\operatorname{dist}(c(\theta),Z)$. Put $\Theta_z=\{\theta:c(\theta)\in C_z\}$. These sets are disjoint, and for $\theta\in\Theta_z$, $|c(\theta)-z|=s(\theta)$.

*(i) $\sum_z\sigma(\Theta_z)=1$.* If $\theta$ is in no $\Theta_z$, then $c(\theta)$ is equidistant from $y$ and two different points $z,z'\in Z$, i.e. it lies on the two bisectors $H_{y,z}$, $H_{y,z'}$. These are different hyperplanes that do not contain $y$. Their intersection is empty or an affine subspace of dimension $n-2$; the directions from $y$ to its points lie in a linear subspace of dimension $n-1$, a set of $\sigma$-measure $0$. There are finitely many pairs.

*(ii) For $z\in Z$ let $e=\frac{y-z}{|y-z|}$ and let $\rho_z\omega=\omega-2(\omega\cdot e)e$. Then $\rho_z$ maps $\Omega_z:=\{\omega:T_z(\omega)<\infty,\ y\in B_z(\omega)\}$ onto $\Theta_z$.* Since $\rho_z$ is orthogonal, (ii) and (i) prove the lemma.

For $\tau>0$: $|z+\tau\omega-y|<\tau\iff|y-z|^2<2\tau\,\omega\cdot(y-z)\iff\omega\cdot e>0$ and $\tau>\tau_0(\omega):=\frac{|y-z|}{2\,\omega\cdot e}$. Let $\omega\in\Omega_z$. Then $\omega\cdot e>0$ and $\tau_0:=\tau_0(\omega)<T_z(\omega)$, so $c:=z+\tau_0\omega\in C_z$, $|c-y|=|c-z|=\tau_0=\operatorname{dist}(c,Z)$, and
$$c-y=\tau_0\omega-|y-z|e=\tau_0\bigl(\omega-2(\omega\cdot e)e\bigr)=\tau_0\,\rho_z\omega .$$
For each $z'\in Z$ the function $q(x)=|x-z'|^2-|x-y|^2$ is affine, $q(y)>0$ and $q(c)\ge0$; so $q>0$ on the half-open segment $[y,c)$, that is, $[y,c)\subset V$. Also $c\notin V$. So $s(\rho_z\omega)=\tau_0$, $c(\rho_z\omega)=c\in C_z$, and $\rho_z\omega\in\Theta_z$.

Conversely, let $\theta\in\Theta_z$, $c=c(\theta)$, $s=s(\theta)=|c-y|=|c-z|$, $\omega=\frac{c-z}s$. From $|c-y|=|c-z|$ we get $(c-z)\cdot e=\frac{|y-z|}2>0$. So $\tau_0(\omega)=s$, and as above $c-y=s\rho_z\omega$, i.e. $\theta=\rho_z\omega$. Since $c=z+s\omega\in C_z$ and $C_z$ is open, $s<T_z(\omega)$. If $T_z(\omega)$ were infinite, then for every $\tau>s$ we would have $\operatorname{dist}(z+\tau\omega,Z)=\tau>|z+\tau\omega-y|$, i.e. $z+\tau\omega\in V$, and $V$ would be unbounded. So $T_z(\omega)<\infty$ and $y\in B_z(\omega)$, $\omega\in\Omega_z$. ∎

## 4. Approximation of a bounded open set

Let $U\ne\emptyset$ be open, $U\subset B(0,R)$, $F=\bar B(0,10R)\setminus U$ (compact). For every integer $k>1/R$ let $Z_k\subset F$ be a finite set with $\operatorname{dist}(x,Z_k)\le\frac1k$ for all $x\in F$. We use the notation of §3 for $Z=Z_k$. For $y\in U$ let $d(y)=\operatorname{dist}(y,U^c)>0$.

**Lemma 2.** (a) Every open ball $B(a,\rho)$ that meets $U$ and contains no point of $Z_k$ satisfies $|a|<2R$ and $\rho\le3R$.
(b) For almost every $c\in U$ there is exactly one $z\in Z_k$ with $c\in C_z$, and $c\ne z$. Put $\omega=\frac{c-z}{|c-z|}$. Then $T_z(\omega)<\infty$, and $b_k(c):=B_z(\omega)$ contains $c$, contains no point of $Z_k$, and has $z$ on its boundary.
(c) Let $g_k(y)=\int_U\frac{\mathbf 1_{b_k(c)}(y)}{|b_k(c)|}dc$. Then $\int_{\mathbb R^n}g_k=|U|$, and $1-\bigl(\frac2{k\,d(y)}\bigr)^n\le g_k(y)\le1$ for all $y\in U$.

*Proof.* (a) Let $y\in U\cap B(a,\rho)$ and suppose $|a|\ge2R$. As $|y|<R$, there is $p\in[y,a]$ with $|p|=2R$; $p\in F$ and $|p-y|>R$. Since $|p-a|=|y-a|-|p-y|<\rho-R$, $B(p,R)\subset B(a,\rho)$. But $Z_k$ has a point at distance $\le\frac1k<R$ from $p$, a contradiction. So $|a|<2R$. There is $p$ with $|p|=2R$ and $|p-a|\le2R$; as $p\in F$, $\rho\le\operatorname{dist}(a,Z_k)\le2R+\frac1k\le3R$.
(b) The cells cover $\mathbb R^n$ up to finitely many hyperplanes. For $|c-z|<\tau<T_z(\omega)$ the ball $B(z+\tau\omega,\tau)$ contains $c$ (the distance from $c$ to its centre is $\tau-|c-z|$) and no point of $Z_k$. By (a) $|z+\tau\omega|<2R$ for these $\tau$. So $T_z(\omega)<\infty$. The rest was noted in §3.
(c) The first claim is Tonelli's theorem. Let $y\in U$. For $x\in V=\{x:|x-y|<\operatorname{dist}(x,Z_k)\}$ the ball $B(x,\operatorname{dist}(x,Z_k))$ contains $y$ and no point of $Z_k$; by (a) $V$ is bounded and Lemma 1 applies. In polar coordinates about $z$, $dc=\beta n\tau^{n-1}d\tau\,d\sigma(\omega)$ on $C_z=\{z+\tau\omega:0\le\tau<T_z(\omega)\}$; so, with $\Omega_z$ from §3,
$$g_k(y)=\sum_{z\in Z_k}\int_{\Omega_z}\frac1{\beta T_z(\omega)^n}\int_0^{T_z(\omega)}\mathbf 1_U(z+\tau\omega)\,\beta n\tau^{n-1}d\tau\,d\sigma(\omega)=\sum_{z\in Z_k}\int_{\Omega_z}\bigl(1-\delta_z(\omega)\bigr)d\sigma(\omega),\tag{4.1}$$
$$\delta_z(\omega)=T_z(\omega)^{-n}\int_0^{T_z(\omega)}\mathbf 1_{U^c}(z+\tau\omega)\,n\tau^{n-1}d\tau .$$
(By (b), $T_z(\omega)<\infty$ whenever the ray $\{z+\tau\omega:0<\tau<T_z(\omega)\}$ meets $U$, up to null sets.) By Lemma 1 $g_k(y)\le1$, and it remains to show $\delta_z(\omega)\le(\frac2{kd(y)})^n$ for $\omega\in\Omega_z$. The ball $B_z(\omega)$ contains $y$ and no point of $Z_k$, so by (a) its centre $z+T_z(\omega)\omega$ is in $B(0,2R)$; also $|z|\le10R$; hence the segment $z+\tau\omega$, $0\le\tau\le T_z(\omega)$, is in $\bar B(0,10R)$. If a point $c=z+\tau\omega$ of it, $\tau<T_z(\omega)$, is not in $U$, then $c\in F$ and $\tau=|c-z|=\operatorname{dist}(c,Z_k)\le\frac1k$. So $\delta_z(\omega)\le(kT_z(\omega))^{-n}$. Finally $z\in\partial B_z(\omega)$ and $y\in B_z(\omega)$ give $2T_z(\omega)>|y-z|\ge d(y)$. ∎

## 5. Proof of Theorem 2

*Step 1: $f\in L^1$ with compact support.* Let $U=\{Mf>t\}$. $U$ is open: if $x\in\bar B(a,\rho)$ and the average of $f$ over $\bar B(a,\rho)$ is $>t$, the same is true for $\bar B(a,\rho')$ with $\rho'>\rho$ close to $\rho$, and this ball contains a neighbourhood of $x$. $U$ is bounded: let $f=0$ outside $B(0,s)$; a ball that contains $x$, $|x|>s$, and on which the average of $f$ is positive has diameter $\ge|x|-s$, so this average is $\le\|f\|_1\beta^{-1}(\frac2{|x|-s})^n$, which is $\le t$ for large $|x|$. If $U=\emptyset$, there is nothing to prove.
Take $Z_k$, $b_k$, $g_k$ as in §4. For almost every $c\in U$ the closure of $b_k(c)$ contains a point $z\in Z_k\subset U^c$, so $|b_k(c)|^{-1}\int_{b_k(c)}f\le Mf(z)\le t$. By Tonelli
$$\int_Ufg_k\le\int_{\mathbb R^n}fg_k=\int_U\frac1{|b_k(c)|}\int_{b_k(c)}f\,dc\le t|U| .$$
By Lemma 2(c) $0\le g_k\le1$ on $U$ and $g_k\to1$ pointwise on $U$; dominated convergence gives $\int_Uf\le t|U|$.
*Step 2: general $f$.* Let $f_j=\min(f,j)\mathbf 1_{B(0,j)}$. By monotone convergence $Mf_j\uparrow Mf$, so the sets $\{Mf_j>t\}$ increase to $\{Mf>t\}$. Let $j\to\infty$ in $\int_{\{Mf_j>t\}}f_j\le t|\{Mf_j>t\}|$. ∎

## 6. Proof of Theorem 1

With the notation of §4 let $m_k$ be the image of the measure $\mathbf 1_U(c)dc$ under $c\mapsto(a,\rho)$, where $b_k(c)=B(a,\rho)$. By Lemma 2 it is a measure of mass $|U|$ on the compact set $X=\{(a,\rho):|a|\le2R,0\le\rho\le3R\}$. A subsequence converges weakly to a measure $m$ on $X$ of mass $|U|$. We have $\rho>|c-z|=\operatorname{dist}(c,Z_k)\ge d(c)$, so $m_k\{\rho<s\}\le|\{c\in U:d(c)<s\}|$; the set $\{\rho<s\}$ is open in $X$, so $m\{\rho<s\}\le|\{c\in U:d(c)<s\}|\to0$ as $s\to0$, and $m\{\rho=0\}=0$.
*Coverage.* Let $\varphi\in C_c(\mathbb R^n)$. The function $\Phi(a,\rho)$ = average of $\varphi$ over $B(a,\rho)$, $\Phi(a,0)=\varphi(a)$, is continuous on $X$, and $\int\Phi\,dm_k=\int\varphi g_k$. By Lemma 2(c) $g_k\to1$ on $U$ and $\int g_k=|U|$; so $\int_U|1-g_k|\to0$ and $\int_{U^c}g_k=|U|-\int_Ug_k\to0$. Hence $\int\Phi\,dm=\int_U\varphi$ for all $\varphi\in C_c$, which means $\int|B|^{-1}\mathbf 1_B(y)dm(B)=\mathbf 1_U(y)$ for a.e. $y$.
*The balls.* Let $(a,\rho)\in\operatorname{supp}m$, $\rho>0$. There are balls $b_{k_j}(c_j)=B(a_j,\rho_j)$, $k_j\to\infty$, with $(a_j,\rho_j)\to(a,\rho)$. If $u\in B(a,\rho)\setminus U$, then $|u|\le5R$, so $u\in F$, and $Z_{k_j}$ has a point at distance $\le1/k_j$ from $u$, which lies in $B(a_j,\rho_j)$ for large $j$: a contradiction with Lemma 2(b). So $B(a,\rho)\subset U$. The points $z_j\in Z_{k_j}\cap\partial B(a_j,\rho_j)$ have a limit point $z\in F$ with $|z-a|=\rho$; so $\partial B(a,\rho)\cap U^c\ne\emptyset$. ∎

## 7. Proof of Theorem 3

**Lower bounds.** By the Lebesgue differentiation theorem $Mf\ge f$ a.e., so Theorem 2 gives $t|\{Mf>t\}|\ge\int_{\{f>t\}}f$ for all $t>0$. For $f=\mathbf 1_E$, $0<t<1$, this is $|\{M\mathbf 1_E>t\}|\ge|E|/t$. Multiply by $pt^{p-2}$ and integrate over $t\in(0,\infty)$:
$$\|Mf\|_p^p\ge\int f(x)\int_0^{f(x)}pt^{p-2}dt\,dx=\frac p{p-1}\|f\|_p^p .$$

**Upper bounds, for every $K$.** For a bounded function $F\ge0$ and $\delta>0$ let $F^\delta(x)=\sup\{F(x'):|x'-x|\le\delta\}$. If $F$ is continuous at almost every point, then $F^\delta\to F$ a.e. as $\delta\to0$.

**Lemma 3.** Let $F\ge0$ be bounded, a.e. continuous and zero outside a bounded set. Let $g\ge0$ be bounded, measurable, $\mathbb Z^n$-periodic with mean $1$, $g_N(x)=g(Nx)$. For all $\delta,\eta>0$ there is $N_0$ with $M^K(Fg_N)\le\max\bigl(M^KF+\eta,\ \|g\|_\infty F^\delta\bigr)$ everywhere, for all integers $N\ge N_0$.
*Proof.* Let $x\in S=a+rK$. If $\operatorname{diam}S\le\delta$, the average of $Fg_N$ over $S$ is at most $\|g\|_\infty F^\delta(x)$. If $\operatorname{diam}S>\delta$, then $|S|\ge\kappa=\kappa(K,\delta)>0$. The functions $F\mathbf 1_S$ form a relatively compact set in $L^1(\mathbb R^n)$: $F$ vanishes outside some closed ball $\bar B_0$, by Blaschke's selection theorem every sequence of the convex sets $S\cap\bar B_0$ has a subsequence that is empty or converges in the Hausdorff metric, and Hausdorff convergence of convex bodies implies convergence of the indicator functions in $L^1$. Since $g_N\to1$ weak-$*$ in $L^\infty$, $\int\psi(g_N-1)\to0$ uniformly on relatively compact sets of $\psi\in L^1$. So for $N\ge N_0$ and all these $S$, $\int_SFg_N\le\int_SF+\eta\kappa\le|S|(M^KF(x)+\eta)$. ∎

*Construction.* Let $\theta=\frac\alpha\gamma\in(0,1)$ be rational ($\alpha,\gamma$ integers) and $g(x)=\theta^{-1}\mathbf 1\{x_1-\lfloor x_1\rfloor<\theta\}$. Let $F_0=\mathbf 1_{[0,1)^n}$ and $F_j=F_{j-1}g_{N_j}$, where $N_{j+1}$ is a multiple of $\gamma N_j$. Then $F_j=\theta^{-j}\mathbf 1_{E_j}$, $E_0\supset E_1\supset\dots$ and $|E_j|=\theta^j$, because $E_j$ is a union of slabs $\{x\in[0,1)^n:\frac i{\gamma N_j}\le x_1<\frac{i+1}{\gamma N_j}\}$ and the function $g_{N_{j+1}}$ has an integer number of periods in each of them.
Fix $J$ and $\eta\in(0,1)$. By Lemma 3 we can choose $\delta_1,N_1,\delta_2,N_2,\dots,\delta_J,N_J$ successively, $\delta_j$ so small that $\|F_{j-1}^{\delta_j}-F_{j-1}\|_p\le\eta$ and $|\{F_{j-1}^{\delta_j}>0\}|\le|E_{j-1}|+\eta$, and then $N_j$ so large that $M^KF_j\le\max(M^KF_{j-1}+\frac\eta J,\ \theta^{-1}F_{j-1}^{\delta_j})$. By induction
$$M^KF_J\le\eta+\max\Bigl(M^KF_0,\ \theta^{-1}\max_{0\le j<J}F_j^{\delta_{j+1}}\Bigr).\tag{7.1}$$

*Proof of (c), sets.* Take $J=1$, $\theta<t$ and $\eta<t-\theta$. By (7.1) $M^K\mathbf 1_{E_1}=\theta M^KF_1\le\theta\eta+\max(\theta,F_0^{\delta_1})$. This is $\le t$ where $F_0^{\delta_1}=0$. So $|\{M^K\mathbf 1_{E_1}>t\}|\le1+\eta$, while $|E_1|=\theta$. Let $\eta\to0$ and $\theta\uparrow t$: the infimum is $\le\frac1t$.

*Proof of (c), $L^p$.* For $\varrho>0$, (7.1) and $M^KF_J\le\theta^{-J}M^KF_0$ give
$$\|M^KF_J\|_p\le\Bigl\|\max\bigl(M^KF_0,\theta^{-1}\max_{j<J}F_j\bigr)\Bigr\|_p+J\theta^{-1}\eta+\eta|B(0,\varrho)|^{1/p}+\theta^{-J}\|\mathbf 1_{|x|>\varrho}M^KF_0\|_p .$$
($M^KF_0\in L^p$ by the maximal theorem, or directly: it is bounded and $O(|x|^{-n})$.) Let first $\varrho$ be large, then $\eta$ small: for fixed $\theta,J$ the last three terms are as small as we want, and
$$c_K(n,p)\le\frac{\|M^KF_0\|_p^p+\theta^{-p}\int(\max_{j<J}F_j)^p}{\|F_J\|_p^p},\qquad\|F_J\|_p^p=\theta^{J-Jp}.$$
$\max_{j<J}F_j$ is $\theta^{-j}$ on $E_j\setminus E_{j+1}$ for $j\le J-2$ and $\theta^{-(J-1)}$ on $E_{J-1}$. With $q=\theta^{p-1}<1$ the quotient is
$$q^J\|M^KF_0\|_p^p+\frac1\theta\Bigl[1+(1-\theta)\sum_{i=1}^{J-1}q^i\Bigr]\ \longrightarrow\ \frac1\theta\Bigl[1+\frac{(1-\theta)\theta^{p-1}}{1-\theta^{p-1}}\Bigr]\qquad(J\to\infty).$$
As $\theta\uparrow1$ (through rational numbers) the right side tends to $1+\frac1{p-1}=\frac p{p-1}$. ∎

Together with the lower bounds this proves (a) and (b).

## 8. Remarks (not part of the claims)

1. *Orlicz form.* For every absolutely continuous nondecreasing $\Psi\ge0$ on $[0,\infty)$ with $\Psi(0)=0$: $\int\Psi(Mf)\ge\int f(x)\int_0^{f(x)}\Psi'(t)\frac{dt}t\,dx$.
2. *Almost centred operators near $\lambda=1$.* Let $M_\lambda f(x)=\sup\{$averages of $f$ over $\bar B(a,r)$ with $|x-a|\le\lambda r\}$. If $U=\{M_\lambda f>t\}$ and $z\in\partial B(a,\rho)\cap U^c$, then the average of $f$ over $\bar B(a,\rho/\lambda)$ is $\le t$, so the average over $B(a,\rho)$ is $\le\lambda^{-n}t$. The proof of Theorem 2 gives $\int_{\{M_\lambda f>t\}}f\le\lambda^{-n}t|\{M_\lambda f>t\}|$ and $\|M_\lambda f\|_p^p\ge\lambda^n\frac p{p-1}\|f\|_p^p$. So for balls and fixed $n$ the constant is continuous at $\lambda=1$.
3. *Hyperbolic space.* Theorem 2 and the bound $\|Mf\|_p^p\ge\frac p{p-1}\|f\|_p^p$ hold for geodesic balls in $\mathbb H^n$, with the same proof: $|B(a,\rho)|=v(\rho)$ does not depend on $a$; Voronoi cells are star-shaped about their centres and the balls $B(\exp_z\tau\omega,\tau)$ increase with $\tau$, both by the triangle inequality; the bisector of $y$ and $z$ is totally geodesic and the reflection in it is an isometry that exchanges $y$ and $z$; $(\cdot)^n$ is replaced by $v$ in Lemma 2(c).
4. *Other norms.* For a norm with unit ball $K$ and cone measure $\sigma_K$ the solid angles of the same piece of the bisector, seen from $z$ and from $y$, are different. The coverage of $y$ by the largest bodies is then $\int w\,d\sigma_K$ with $w=\frac{1-\langle\theta^\circ,\omega\rangle}{1-\langle\omega^\circ,\theta\rangle}$, where $\omega,\theta\in\partial K$ are the directions from $z$ and $y$ to the point of the bisector and $\omega^\circ,\theta^\circ$ the dual unit vectors. $w\equiv1$ for ellipsoids. For the cube $w$ is not bounded from above or from below, and in the plane we observed coverages between $0.69$ and $1.49$ for random $Z$; by the second pass no other choice of the bodies can give $1$ for all $U$.

## 9. Sanity checks

1. $n=1$, $U=(0,1)$: the rays from $0$ and from $1$ both end at $\frac12$, both balls are $(0,1)$, each has weight $\frac12$. Theorem 2 is the classical one-dimensional inequality.
2. $Z$ = the vertices of an equilateral triangle, $y$ = its centre: from each vertex $y$ is caught exactly by the rays at an angle $<60^\circ$ to the direction of $y$; $3\cdot\frac{120}{360}=1$.
3. $f=\mathbf 1_{B(0,1)}$: $\{Mf>t\}\supset B(0,2t^{-1/n}-1)$, of volume $\ge\beta/t$. Consistent.
4. *Numerics* (`code_A/tiling_identity.py`): random $Z$ (6 to 60 points), random $y$ in the convex hull. The sum in Lemma 1 was $1.0000$ for $n=1$, between $0.9999$ and $1.0002$ for $n=2$ (equidistributed directions), between $0.984$ and $1.009$ for $n=3,4$ (random directions, sampling error of this size). (`code_A/sharpness_1d.py`): for $n=1$, $p=2$ the ratio $\|MF_J\|_2^2/\|F_J\|_2^2$ is $2.02$ for $\theta=\frac12$, $J=3$; all computed ratios lie between $\frac p{p-1}=2$ and the bound of §7.

## 10. Match with the sheet

The question: "What is the true order of $\varepsilon^*(n,p,\lambda)$ as $n\to\infty$, for instance for $\lambda=1$ and $K$ a ball or a cube". For $\lambda=1$ and $K$ a ball (or an ellipsoid): $\varepsilon^*(n,p,1)=(\frac p{p-1})^{1/p}-1$ for every $n$. For every $K$: $\varepsilon^*_K(n,p,1)\le(\frac p{p-1})^{1/p}-1$. *Still open:* the exact constant for cubes in dimension $n\ge2$ (between the bounds of the fourth pass and $\frac p{p-1}$) and for other bodies; exact constants for $\lambda<1$. The dependence on $\lambda\to0$ is treated in the target `almost-centered-lambda`.

## 11. Literature and novelty

*Read on 22 December 2026:* the source (arXiv:1602.05895, complete); A. K. Lerner, arXiv:2601.19272 (complete); the abstracts of W.-Y. Pan and X.-H. Dong, arXiv:2210.00526, W.-Y. Pan, arXiv:2211.15147, and V. Ciccone et al., arXiv:2610.10247 (upper norms); the first pages of K. F. Andersen and W.-S. Young, Pacific J. Math. 112 (1984) (reverse weak type for cubes, with the dyadic constant $2^{-n}$).
*Known:* $n=1$ (Lerner 2010; the rising sun lemma). For all $n$: $A(n,p,1)\ge(1+\frac1{(p-1)B(n)})^{1/p}$ with the Besicovitch constant (source). For rectangles with parallel sides the constant $(\frac p{p-1})^{1/p}$ (source, Corollary 1), and the exact rising sun lemma of Korenovskyy, Lerner and Stokolos (arXiv:math/0308211). For cubes $|\{M_Q\mathbf 1_E>t\}|\ge(1+\frac{1-t}{B_nt})|E|$ (Lerner 2026); Theorem 3(b) is the sharp form of this for balls, where $1+\frac{1-t}t=\frac1t$ corresponds to "$B_n=1$". For cubes the constant one is impossible (second pass of N029).
*Searched:* web searches for sharp lower bounds for the uncentered maximal function over balls, for multidimensional rising sun lemmas for balls, and for partitions of unity by empty balls or balls centred on the medial axis; arXiv abstracts (11 queries). Nothing found.
*Verdict:* Theorem 1, Theorem 2, Theorem 3(a),(b): NEW AS FAR AS WE CAN TELL. Theorem 3(c): the multi-scale functions are of the type that is known to be extremal for martingale maximal functions (Melas--Nikolidakis--Stavropoulos); for homothets of a body $K$ the statement is new relative to the sheet, which had it for cubes; it may be folklore. The idea of centred bodies that touch the complement comes from the third pass; new are the choice of the end point of the ray and the reflection.

## 12. The steps an auditor should attack hardest

1. Lemma 1(ii): both inclusions, in particular that $c=z+\tau_0\omega$ is the exit point from $V$ and that $T_z(\omega)<\infty$.
2. Lemma 2(c): formula (4.1) (only $c\in U$ are used, the balls may stick out of $U$) and the bound of $\delta_z(\omega)$, for which (a) is needed.
3. §5: the average over $b_k(c)$ is at most $t$ because its closure contains a point of $Z_k\subset\{Mf\le t\}$; $b_k(c)\subset U$ is not needed.
4. §7: Lemma 3 (uniformity in $S$ for all sizes $\operatorname{diam}S>\delta$, including very large $S$) and the order of the choices $\delta_1,N_1,\delta_2,\dots$ in (7.1).

## 13. Proposed sheet text (LaTeX)

```latex
\item[(ix)] \emph{Euclidean balls, $\lambda=1$: the exact constant in every dimension} (eighteenth pass). For balls (and ellipsoids)
\[
\int_{\{M_1f>t\}}f\le t\,|\{M_1f>t\}|\quad(0\le f\in L^1_{\rm loc}(\R^n),\ t>0),\qquad
\inf_{f\ge0}\frac{\|M_1f\|_p^p}{\|f\|_p^p}=\frac p{p-1}\quad\text{for all }n\ge1,\ 1<p<\infty ,
\]
so $\varepsilon^*_{\rm ball}(n,p,1)=(\frac p{p-1})^{1/p}-1$ does not depend on $n$; likewise $\inf_E|\{M_1\mathbf 1_E>t\}|/|E|=1/t$ for $0<t<1$. (For cubes and $n\ge2$ the
first inequality is false, see (ii).) The proof is an exact fractional tiling: for every bounded open $U$ there is a measure $m$ on the balls $B\subset U$ that touch the
complement of $U$ with $\int|B|^{-1}\mathbf 1_B\,dm(B)=1$ a.e.\ on $U$. If $U^c$ is a finite set $Z$, take the largest balls $B(z+\tau\omega,\tau)$, $z\in Z$, with
$z+\tau\omega$ in the closed Voronoi cell of $z$, with the weight $|B|\,d\sigma(\omega)$: the solid angle, seen from $z$, of the rays whose balls contain a point $y$ equals, by
reflection in the bisector of $y$ and $z$, the solid angle, seen from $y$, of the common face of the cells of $y$ and $z$ in the Voronoi diagram of $Z\cup\{y\}$, and these add
up to $1$. The upper bound $\varepsilon^*_K(n,p,1)\le(\frac p{p-1})^{1/p}-1$ holds for every symmetric convex body $K$ in every dimension (functions with many scales
$\theta^{-J}\mathbf 1_{E_J}$, $|E_J|=\theta^J$, $J\to\infty$, $\theta\to1$); in particular the conjecture $c_{\rm ball}(n,p)\to\infty$ in (iv) is false.
```
In (iv) *delete* "we conjecture $c_{\rm ball}(n,p)\to\infty$, i.e. ..." and add "(the infimum over all $f$ does not grow, see (ix))". In "Still open" *replace* "the exact order of $\varepsilon^*(n,p,1)$ in $p$ and its sharp value (for cubes, whether ... is attained)" *by* "the sharp value of $\varepsilon^*(n,p,1)$ for cubes and $n\ge2$", and *delete* "for balls, whether $\varepsilon^*$ indeed tends to infinity".

## Errata after the audit

22 December 2026, 02:00 PT, added by the recorder; the text above is unchanged (audited version: md5 e0cdf71e28cef33aaa24694a3c6dd682).

1. (F1, scope.) "Question (a) is answered completely" and "no dependence on $n$" refer to $\lambda=1$ and to Euclidean balls (ellipsoids) only. Two consequences for the order in $n$ are missing above: for $\lambda=1$ and *every* symmetric convex body the gain lies between two positive constants that depend only on $p$ (item (vii) of the sheet and Theorem 3(c)); for balls the same holds for every fixed $\lambda\in(0,1]$ (item (viii) of the sheet and $M_\lambda\le M_1$).
2. (F3, credits.) For $n=1$ the lower bound in Theorem 3(a) is Lerner's (J. Anal. Math. 112 (2010), Section 4). If every set $\{f>t\}$ has a cover by disjoint balls on which the average of $f$ is $t$, the constant $\frac p{p-1}$ follows from Pan and Dong, Theorem 3.6. The functions in Theorem 3(c) are of the type that is extremal for dyadic maximal operators (Melas, Nikolidakis and Stavropoulos, Proc. AMS 141 (2013)); for $n=1$ and for boxes such sets are in problem N024 of this collection, whose paper asked for the constant for balls (Problem 6.2). Theorem 3(c) is elementary.
3. (F4, wording.) In Theorem 1 the balls are *not* centred on the medial axis in general; this is true if the complement is finite. For a general bounded open $U$ the measure is $m=\frac1n\Delta\psi$ with the convex function $\psi(a)=\frac12(|a|^2-d(a)^2)$, $d$ the distance to the complement (`blind_reconstruction_A.md`, Section 2). It has the density $\frac{n-1}n$ near a flat piece of the boundary. It is the limit of the measures of §6.
4. (F6.) Remarks 3 and 4 of §8 are only outlined; they are not on the sheet. The factor $\lambda^n$ in remark 2 of §8 can probably be replaced by $\lambda$, see `addendum_B.md` (not yet checked by a second reader).
5. The proof on the sheet is not the proof of §§3--6. It is a short form of Section 2 of `blind_reconstruction_A.md`.

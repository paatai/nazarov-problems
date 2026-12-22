Curated by Paata Ivanisvili

# N029, addendum to `constructor_A.md`: averages over maximal inscribed bodies, a weak type inequality with constant one for balls, and the order $p^{-1}$ of the gain for general bodies

Role: constructor A, eighteenth pass, 22 December 2026. **Secondary results.** The main report `constructor_A.md` does not use this file. For Euclidean balls Theorem A2.2 is much weaker than Theorem 3 of the main report; its interest is in other bodies.

**Status: PROVED (constructor's claim; not yet audited).**

## 1. Claims (self-contained)

**Notation.** $K\subset\mathbb R^n$ is a centrally symmetric convex body, $\|\cdot\|$ its norm. For an open $U\subsetneq\mathbb R^n$ and $c\in U$: $r_U(c)=\min\{\|c-z\|:z\notin U\}$, $S_U(c)=c+r_U(c)K$ (the maximal inscribed body with centre $c$), $\mathcal A_U\varphi(c)=|S_U(c)|^{-1}\int_{S_U(c)}\varphi$. $\mathcal W(K)$ is the smallest constant with $|\{c\in U:\mathcal A_U\varphi(c)>\lambda\}|\le\frac{\mathcal W(K)}\lambda\int\varphi$ for all $U$, all $0\le\varphi\in L^1$ and $\lambda>0$. It is finite, since $\mathcal A_U\varphi$ is at most the centred maximal function of $\varphi$. $M^K$ is the uncentered maximal operator of $K$.

> **Theorem A2.1.** If $K$ is the Euclidean ball, then $|\{c\in U:\mathcal A_U\varphi(c)>\lambda\}|\le\frac1\lambda\int_U\varphi$ for all $n$, $U$, $\lambda>0$, $0\le\varphi\in L^1(\mathbb R^n)$. So $\mathcal W(K)\le1$ in every dimension.

> **Theorem A2.2.** There is an absolute $c>0$ such that for all $n\ge1$, all $K$, all $p\ge3$ and all $0\le f\in L^p(\mathbb R^n)$: $\|M^Kf\|_p^p\ge\bigl(1+\frac c{\max(1,\mathcal W(K))^2p}\bigr)\|f\|_p^p$.

> **Corollary A2.3.** For every $K\subset\mathbb R^n$ and $p\ge3$: $\|M^Kf\|_p^p\ge\bigl(1+\frac c{(n\log(n+1))^2p}\bigr)\|f\|_p^p$ with an absolute $c>0$.

(The source has $1+\frac1{(p-1)B(n)}$ with the Besicovitch constant, exponential in $n$. The fourth pass has $1+c_sp^{-s}$, $s>\frac32$, without dependence on $n$. By Theorem 3(c) of the main report the gain is at most $\frac1{p-1}$.)

**Question.** Is $\sup_n\mathcal W([-1,1]^n)<\infty$? By Theorem A2.2 this would give for cubes the gain $c/p$ in every dimension, which is the right order; the fourth pass has $c_sp^{-s}$ for every $s>1$. In random tests up to dimension 40 the ratio of the two sides was never larger than $0.57$ for cubes and $0.55$ for balls (§5).

## 2. Proof of Theorem A2.1

*Step 1: $U^c=Z$ finite.* We use the notation $C_z$, $T_z(\omega)$, $\sigma$, $\beta$ of §3 of the main report. For $c=z+\tau\omega$, $0<\tau<T_z(\omega)$, the maximal inscribed ball is $B(z+\tau\omega,\tau)$, and $dc=dv\,d\sigma(\omega)$ with $v=\beta\tau^n$, the volume of this ball. The balls increase with $\tau$, so $\Phi(v)=\int_{B(z+\tau\omega,\tau)}\varphi$ is nondecreasing, and $\{v:\Phi(v)>\lambda v\}\subset(0,\frac1\lambda\sup\Phi)$ has length at most $\frac1\lambda\sup\Phi=\frac1\lambda\int\varphi(y)\mathbf 1\{\omega\in A_z(y)\}dy$, where $A_z(y)=\{\omega:|y-z-\tau\omega|<\tau\text{ for some }\tau<T_z(\omega)\}$. Integrate over $\omega$ and sum over $z$: the measure in question is at most $\frac1\lambda\int\varphi(y)\sum_z\sigma(A_z(y))dy$.
*Claim: $\sum_z\sigma(A_z(y))\le1$ for $y\notin Z$.* As in Lemma 1(ii) of the main report, $\omega\in A_z(y)$ means that $\omega\cdot(y-z)>0$ and $\tau_0(\omega)<T_z(\omega)$, and then $c=z+\tau_0(\omega)\omega=y+\tau_0(\omega)\rho_z\omega\in C_z$ is the point where the ray from $y$ in the direction $\rho_z\omega$ leaves the convex set $V=\{x:|x-y|<\operatorname{dist}(x,Z)\}$. The exit point determines $z$, because the cells are disjoint. So the sets $\rho_zA_z(y)$, $z\in Z$, are disjoint, and $\sigma(\rho_zA_z(y))=\sigma(A_z(y))$.
*Step 2: general $U$.* Let $Z_1\subset Z_2\subset\dots$ be finite subsets of $U^c$ with dense union in $U^c$. For $c\in U$, $\operatorname{dist}(c,Z_k)\downarrow r_U(c)>0$, so the averages of $\varphi$ over $B(c,\operatorname{dist}(c,Z_k))$ converge to $\mathcal A_U\varphi(c)$. If $\mathcal A_U\varphi(c)>\lambda$, then $c$ belongs to the corresponding set for $Z_k$ for all large $k$, and Fatou's lemma and Step 1 give the bound $\frac1\lambda\int\varphi$. Finally the open ball $B(c,r_U(c))$ is contained in $U$, so $\varphi$ may be replaced by $\varphi\mathbf 1_U$. ∎

*Remark.* $\mathcal A_U$ is not bounded on $L^1$, not even for $U=B(0,1)\setminus\{0\}$: $\int_U\mathcal A_U\varphi=\int\varphi\rho_U$, where $\rho_U(y)\ge\int\mathbf 1\{|y-c|<|c|<\frac12\}\frac{dc}{\beta|c|^n}\to\infty$ as $y\to0$. The weak type inequality has no such loss.

## 3. Two lemmas for general $K$

**Lemma 2.** Let $U\ne\emptyset$ be open, $|U|<\infty$, $G\ge0$ measurable. Then $\int_U\mathcal A_UG\,dc\ge\frac12\int_UG$. (Third pass, case $\lambda=1$; repeated for completeness.)
*Proof.* By Tonelli $\int_U\mathcal A_UG=\int G\rho_U$ with $\rho_U(y)\ge\int_U\mathbf 1\{\|y-c\|<r(c)\}\frac{dc}{|K|r(c)^n}$. Let $r=r_U$ on $U$ and $r=0$ on $U^c$; $r$ is 1-Lipschitz for $\|\cdot\|$, and bounded because $|U|<\infty$. Fix $y\in U$. In polar coordinates $c=y+s\theta$, $\theta\in\partial K$, $dc=|K|ns^{n-1}ds\,d\sigma_K(\theta)$, with the cone probability measure $\sigma_K$. Fix $\theta$ and put $R(s)=r(y+s\theta)$, $s^*=\min\{s>0:R(s)\le s\}$. Then $R(s)>s$ on $[0,s^*)$, so there $y+s\theta\in U$ and $\|y-c\|<r(c)$; by continuity $R(s^*)=s^*>0$. So $\kappa(s)=s/R(s)$ is Lipschitz on $[0,s^*]$, $\kappa(0)=0$, $\kappa(s^*)=1$, and $\kappa'=\frac{R-sR'}{R^2}\le\frac{R+s}{R^2}=\frac{1+\kappa}R$ a.e. Hence
$$\int_0^{s^*}\frac{ns^{n-1}}{R(s)^n}ds=\int_0^{s^*}\frac{n\kappa^{n-1}}R\,ds\ge\int_0^{s^*}\frac{n\kappa^{n-1}\kappa'}{1+\kappa}ds=\int_0^1\frac{n\kappa^{n-1}}{1+\kappa}d\kappa\ge\frac12 .$$
Integration over $\theta$ gives $\rho_U(y)\ge\frac12$. ∎

**Lemma 3.** Put $\mathcal W=\max(1,\mathcal W(K))$. Then $\int_U(\mathcal A_U\varphi)^2\le8\mathcal W\int\varphi^2$ for all $U$ and $0\le\varphi\in L^2$.
*Proof.* $\{\mathcal A_U\varphi>\lambda\}\subset\{\mathcal A_U(\varphi\mathbf 1_{\varphi>\lambda/2})>\frac\lambda2\}$, and this set has measure $\le\frac{2\mathcal W}\lambda\int_{\varphi>\lambda/2}\varphi$. So $\int_U(\mathcal A_U\varphi)^2=\int_0^\infty2\lambda|\{\mathcal A_U\varphi>\lambda\}|d\lambda\le4\mathcal W\int\varphi\int_0^{2\varphi}d\lambda=8\mathcal W\int\varphi^2$. ∎

## 4. Proof of Theorem A2.2 and of Corollary A2.3

Let $p\ge3$, $0\le f\in L^p$, $f\ne0$, $g=M^Kf$, $A=(8\mathcal W)^{1/2}$, $G=\int g^p<\infty$, $h=g-f\ge0$ a.e. For $t>0$ let $U_t=\{g>t\}$, an open set with $|U_t|<\infty$, and $\mathcal A_t=\mathcal A_{U_t}$. We show
$$\int hg^{p-1}\ge\frac c{\mathcal W^2p}\,G .\tag{4.1}$$
This is enough: $f^p\le g^{p-1}f=g^p-g^{p-1}h$, so $\int f^p\le(1-\frac c{\mathcal W^2p})G$.

*(i) The basic inequality.* Let $c\in U_t$ and $S=S_{U_t}(c)$. $S$ contains a point $z\notin U_t$, so $\mathcal A_tf(c)\le g(z)\le t$. The interior of $S$ lies in $U_t$. Hence
$$\mathcal A_t(g-t)(c)=\mathcal A_tg(c)-t\le\mathcal A_tg(c)-\mathcal A_tf(c)=\mathcal A_th(c)\qquad(c\in U_t).\tag{4.2}$$

*(ii) Good and bad centres.* Let $\beta_t=\{c\in U_t:\mathcal A_th(c)>\frac t{16p}\}$. By (4.2) $\int_{U_t}\mathcal A_t(g-t)\le\frac t{16p}|U_t|+\int_{\beta_t}\mathcal A_t(g-t)$. Let $a=(16A)^{2/(p-2)}>1$ and $L=p(a-1)$. With $x=\frac1{p-2}\in(0,1]$ and $\Lambda=(16A)^2=2048\mathcal W$, $L=(2+\frac1x)(\Lambda^x-1)$ increases with $x$, so $L\le3(\Lambda-1)\le6144\,\mathcal W$. On $U_t$ $g-t=(a-1)t+(g-at)\le\frac Lpt+(g-at)_+$; by Cauchy--Schwarz and Lemma 3
$$\int_{U_t}\mathcal A_t(g-t)\le\frac t{16p}|U_t|+\frac{Lt}p|\beta_t|+A|U_t|^{1/2}\|(g-at)_+\|_2 .\tag{4.3}$$

*(iii) Integration over the levels.* Multiply (4.3) by $t^{p-2}$ and integrate over $t\in(0,\infty)$. By Lemma 2 the left side becomes at least $\frac12\int\int_0^gt^{p-2}(g-t)dt\,dx=\frac G{2p(p-1)}\ge\frac G{2p^2}$. The first term on the right gives $\frac G{16p^2}$. For the last one use Cauchy--Schwarz in $t$ and $\int_0^{g/a}t^{p-3}(g-at)^2dt=\frac{2a^{-(p-2)}g^p}{p(p-1)(p-2)}$: it is at most
$$A\Bigl(\frac Gp\Bigr)^{1/2}\Bigl(\frac{2a^{-(p-2)}G}{p(p-1)(p-2)}\Bigr)^{1/2}\le\frac{3A}{p^2}a^{-\frac{p-2}2}G=\frac{3G}{16p^2},$$
since $(p-1)(p-2)\ge\frac29p^2$ for $p\ge3$. As $\frac12-\frac1{16}-\frac3{16}=\frac14$, we get $\int_0^\infty t^{p-1}|\beta_t|dt\ge\frac G{4Lp}$.

*(iv) The weak type inequality.* $|\beta_t|\le\frac{16p\mathcal W}t\int_{U_t}h$, because the interiors of the bodies $S_{U_t}(c)$ lie in $U_t$, and $h\mathbf 1_{U_t}\in L^1$. So $\int_0^\infty t^{p-1}|\beta_t|dt\le16p\mathcal W\int h\int_0^gt^{p-2}dt\,dx=\frac{16p\mathcal W}{p-1}\int hg^{p-1}$. With (iii), $\int hg^{p-1}\ge\frac{p-1}{64\mathcal WLp^2}G\ge\frac G{96\cdot6144\,\mathcal W^2p}$. This is (4.1). ∎
(Measurability: $(c,t)\mapsto r_{U_t}(c)$ is continuous in $c$ and monotone in $t$.)

*Corollary A2.3.* $\mathcal A_U\varphi$ is at most the centred maximal function of $\varphi$ with respect to $K$, which is of weak type $(1,1)$ with constant $\le Cn\log(n+1)$ (E. M. Stein, J.-O. Strömberg, Ark. Mat. 21 (1983), 259--269). ∎

## 5. Numerics, remarks

1. `code_A/weaktype_rays.py` computes the measure exactly along the rays from the points of $Z$; only the direction is sampled. Random configurations (up to 14 obstacles, 11 point masses), 300 for each $n\in\{1,2,3,5,10,20,40\}$: the largest ratio $\lambda|\{\mathcal A_U\varphi>\lambda\}|/\int\varphi$ was about $\frac12$ (at most $0.55$ for balls and $0.57$ for cubes, with sampling error). Evidence only; extremal configurations for cubes, if the constant is unbounded, are probably not random. (Naive Monte Carlo over $c$ gives wrong values in dimension $\ge5$, because too few points hit the set.)
2. For the cube the proof of Theorem A2.1 fails: $\sum_z\sigma_K(A_z(y))=\int w\,d\sigma_K$ with the weight $w$ of §8 item 4 of the main report, which is unbounded; for special $Z$ and $y$ the sum is as large as we want.

## 6. The steps to attack hardest

(i) of §4 (the average of $f$ over $S$ is $\le t$ because the closed body $S$ contains a point of $U_t^c$); the bound of $L$ for all $p\ge3$; $\mathcal W$ enters twice, through $L$ and through (iv).

## 7. Additions after `MAIN_READY.txt` (credit)

For Theorem 3(c) of the main report: near-extremal functions of the same type (nested levels, a small part of each cell removed) were already used in this project for intervals and for boxes with parallel sides, see problem N024 and the target `maximal-lower-bound`; there the constant $(\frac p{p-1})^{1/p}$ is shown to be sharp on the line and for parallelepipeds in every dimension. The case of homothets of one body $K$ in the main report is easier than the case of all boxes, because small and large bodies can be separated by their diameter (Lemma 3). The lower bounds (Theorems 1, 2, 3(a),(b)) are not affected.

## Errata after the audit

22 December 2026, 02:00 PT, added by the recorder; the text above is unchanged (audited version: md5 7eb73422a369abc922113f2908ff5b3a; Section 7 was added after the audit and contains credits only).

1. (F2.) $\mathcal W(K)\ge1$ for *every* symmetric convex body $K$: take $\varphi=1$ on a bounded open set $U$ and $\varphi=0$ elsewhere; then $\mathcal A_U\varphi=1$ on $U$. So $\max(1,\mathcal W(K))=\mathcal W(K)$, and $\mathcal W(\text{ball})=1$ exactly. The random tests in Section 5 (ratio at most $0.57$) do not come near the constant and are no evidence for a bound of $\mathcal W$.
2. $\mathcal W([-1,1]^n)>1$ for all $n\ge2$: if $\mathcal W(K)=1$, then $\int_{\{M^Kf>t\}}f\le t|\{M^Kf>t\}|$ for all $f\ge0$ (audit, Section 3), and this is false for cubes and $n\ge2$ (item (ii) of the sheet). Whether $\sup_n\mathcal W([-1,1]^n)$ is finite is open.
3. Theorem A2.1 has a further use: applied to $(N-f)\mathbf 1_U$ it gives Theorem 2 of the main report in three lines (audit, Section 3.1).

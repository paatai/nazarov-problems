Curated by Paata Ivanisvili

# N029: a weak type inequality with constant one for maximal inscribed balls, and the order in $p$ of the dimension-free gain for Euclidean balls

Problem: N029 (Ivanisvili--Jaye--Nazarov 2017, §1.1), first item under "Still open" on the sheet: the exact order of $\varepsilon^*(n,p,1)$ in $p$; lead L6. Role: constructor A, eighteenth pass. Started 00:08 PT, 22 December 2026.

**Status: PROVED (constructor's claim; not yet audited).**

1. *A new covering-type lemma.* For an open set $U\subsetneq\mathbb R^n$ let $r(c)=\operatorname{dist}(c,U^c)$. The averages of $\varphi\ge0$ over the maximal inscribed Euclidean balls $B(c,r(c))$, $c\in U$, satisfy the weak type $(1,1)$ inequality **with constant 1 in every dimension**. The proof is elementary (Voronoi cells and a reflection).
2. *Consequence.* For Euclidean balls (and ellipsoids) $\|Mf\|_p^p\ge(1+\frac cp)\|f\|_p^p$ for all $n\ge1$, $p\ge3$, $f\ge0$, with an absolute constant $c$; so $\varepsilon^*_{\rm ball}(n,p,1)\ge c'p^{-2}$ in all dimensions. This is the right order for a bound that is uniform in $n$, since $\varepsilon^*_{\rm ball}(1,p,1)\asymp p^{-2}$. The sheet has $c\,p^{-3}$. No maximal theorem is used except the qualitative $L^p$ boundedness.

*About lead L6.* The lead asks whether dimension-free $L^q$ bounds for the centred operator, $q>1$, improve $p^{-3}$ to $p^{-2-\epsilon}$. This is already in the fourth pass (`targets/uncentered-maximal-dimension/constructor_D.md`, Theorem D4(s) and Corollary D5(s), audited as VALID): $\varepsilon^*\ge c_\epsilon p^{-2-\epsilon}$ for balls and cubes, $\ge c_\epsilon p^{-5/2-\epsilon}$ for all symmetric bodies. The sheet and the paper quote only $p^{-3}$; I suggest adding it. The present report removes the $\epsilon$ for balls.

*Not claimed:* the order $p^{-2}$, uniformly in $n$, for cubes (it is reduced to one question about the constant $\mathcal W(K)$); the order in $p$ for balls in a fixed dimension $n\ge2$ (it is probably larger than $p^{-2}$, see §6).

## 1. Claims (self-contained)

**Notation.** $K\subset\mathbb R^n$ centrally symmetric convex body, $\|\cdot\|=\|\cdot\|_K$. For an open $U\subsetneq\mathbb R^n$ and $c\in U$: $r_U(c)=\min\{\|c-z\|:z\notin U\}$, $S_U(c)=c+r_U(c)K$, $\mathcal A_U\varphi(c)=|S_U(c)|^{-1}\int_{S_U(c)}\varphi$. $\mathcal W(K)$ is the smallest constant with $|\{c\in U:\mathcal A_U\varphi(c)>\lambda\}|\le\frac{\mathcal W(K)}\lambda\int\varphi$ for all $U$, $\varphi\ge0$, $\lambda>0$. $M=M^K$ is the uncentered maximal operator over all $y+rK$, and $\varepsilon^*_K(n,p)=\varepsilon^*(n,p,1)$ is the largest $\varepsilon$ with $\|Mf\|_p\ge(1+\varepsilon)\|f\|_p$ for all $f\ge0$.

> **Theorem 1.** If $K$ is the Euclidean unit ball, then for all $n$, all open $U\subsetneq\mathbb R^n$, $0\le\varphi\in L^1$, $\lambda>0$: $|\{c\in U:\mathcal A_U\varphi(c)>\lambda\}|\le\frac1\lambda\int_U\varphi$. So $\mathcal W(K)\le1$.

> **Theorem 2.** There is an absolute $c>0$ such that for all $n\ge1$, all $K$, all $p\ge3$, all $0\le f\in L^p(\mathbb R^n)$: $\|M^Kf\|_p^p\ge\bigl(1+\frac c{\max(1,\mathcal W(K))^2p}\bigr)\|f\|_p^p$.

> **Corollary 3.** $c_1p^{-2}\le\inf_{n\ge1}\varepsilon^*_{\rm ball}(n,p)\le c_2p^{-2}$ for $p\ge3$ with absolute constants. The lower bound holds for all ellipsoids.

> **Corollary 4.** $\varepsilon^*_K(n,p)\ge c\,(n\log(n+1))^{-2}p^{-2}$ for all $n$, $K$, $p\ge3$.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem 1 | [proved], §3 |
| C2 | Lemma 2 (coverage from below), Lemma 3 ($L^2$ bound from the weak type) | [proved], §4; Lemma 2 is the case $\lambda=1$ of the verified third pass |
| C3 | Theorem 2 | [proved], §5 |
| C4 | Corollary 3 | [proved], §6 |
| C5 | Corollary 4 | [proved], given the theorem of Stein and Strömberg, §6 |
| C6 | In numerical tests up to dimension 40 the ratio of the two sides of Theorem 1 never exceeded $0.54$ (with sampling error) | [numerical] |

**The idea.** *Theorem 1.* Let $U^c=Z$ be finite. In the Voronoi cell of $z\in Z$ the centres are $c=z+\tau\omega$ with $r(c)=\tau$, and the balls $B(z+\tau\omega,\tau)$ increase with $\tau$. Along such a ray use the variable $v=|B(c,r(c))|$: volume is $dv\,d\sigma(\omega)$, and the set where a nondecreasing function $\Phi(v)$ exceeds $\lambda v$ has length at most $\frac1\lambda\sup\Phi$. So the measure in question is at most $\frac1\lambda\int\varphi(y)\,\Sigma(y)dy$, where $\Sigma(y)$ is the sum over $z$ of the solid angles, seen from $z$, of the rays whose balls ever catch $y$. At the moment when $y$ is caught, $c$ is equidistant from $y$ and $z$; reflecting in the bisector turns this into the solid angle seen from $y$, and for different $z$ these are disjoint. So $\Sigma\le1$. *Theorem 2.* Let $g=Mf$, $h=g-f$. On each level set $U_t=\{g>t\}$ the averages of $f$ over the maximal inscribed bodies are $\le t$, so $\mathcal A_{U_t}(g-t)\le\mathcal A_{U_t}h$ at every centre. If $h$ is small, this is contradictory except at the "bad" centres where $\mathcal A_{U_t}h>\frac t{16p}$, and their measure is controlled by the weak type inequality, without loss.

## 3. Proof of Theorem 1

$|\cdot|$ is the Euclidean norm, $B(c,r)$ the open ball, $\beta=|B(0,1)|$, $\sigma$ the rotation invariant probability measure on the sphere $\mathbb S^{n-1}$ ($n=1$: mass $\frac12$ at $\pm1$).

**Step 1: $U^c=Z=\{z_1,\dots,z_N\}$ finite.** Let $C_i=\{c:|c-z_i|<|c-z_j|\ \forall j\ne i\}$, open convex sets that contain $z_i$; their union has full measure. For $\omega\in\mathbb S^{n-1}$ let $T_i(\omega)=\sup\{\tau:z_i+\tau\omega\in C_i\}\in(0,\infty]$; then $z_i+\tau\omega\in C_i$ for $0\le\tau<T_i(\omega)$. For $c=z_i+\tau\omega$, $0<\tau<T_i(\omega)$, we have $r(c)=\tau$. In polar coordinates about $z_i$, $dc=\beta n\tau^{n-1}d\tau\,d\sigma(\omega)=dv\,d\sigma(\omega)$ with $v=\beta\tau^n=|B(c,r(c))|$.

If $\tau<\tau'$, then $B(z_i+\tau\omega,\tau)\subset B(z_i+\tau'\omega,\tau')$ by the triangle inequality. So for fixed $i,\omega$ the function $\Phi(v)=\int_{B(z_i+\tau\omega,\tau)}\varphi$ is nondecreasing on $(0,\beta T_i(\omega)^n)$, and $\{v:\Phi(v)>\lambda v\}\subset(0,\frac1\lambda\sup\Phi)$ has length at most
$$\frac1\lambda\sup\Phi=\frac1\lambda\int\varphi(y)\mathbf 1\{\omega\in A_i(y)\}dy,\qquad A_i(y)=\{\omega:\ |y-z_i-\tau\omega|<\tau\text{ for some }\tau<T_i(\omega)\}.$$
Integrating over $\omega$ and summing over $i$,
$$|\{c\in U:\mathcal A_U\varphi(c)>\lambda\}|\le\frac1\lambda\int\varphi(y)\sum_{i=1}^N\sigma(A_i(y))\,dy .\tag{3.1}$$

**Claim.** $\sum_i\sigma(A_i(y))\le1$ for every $y\notin Z$.

Let $e_i=\frac{y-z_i}{|y-z_i|}$. The inequality $|y-z_i-\tau\omega|<\tau$ means $|y-z_i|^2<2\tau\,\omega\cdot(y-z_i)$, that is, $\omega\cdot e_i>0$ and $\tau>\tau_0(\omega):=\frac{|y-z_i|}{2\omega\cdot e_i}$. So $A_i(y)=\{\omega:\omega\cdot e_i>0,\ \tau_0(\omega)<T_i(\omega)\}$. For $\omega\in A_i(y)$ put $c=z_i+\tau_0(\omega)\omega\in C_i$. Then $|c-y|=|c-z_i|=\tau_0$, and
$$c-y=\tau_0\omega-|y-z_i|e_i=\tau_0\bigl(\omega-2(\omega\cdot e_i)e_i\bigr)=\tau_0\,\rho_i\omega,$$
where $\rho_i$ is the reflection in the hyperplane orthogonal to $e_i$. Since $\rho_i$ preserves $\sigma$, $\sigma(A_i(y))=\sigma(\rho_iA_i(y))$. It remains to show that the sets $\rho_iA_i(y)$, $i=1,\dots,N$, are pairwise disjoint. Let $\omega'\in\rho_iA_i(y)\cap\rho_jA_j(y)$, $i\ne j$. Then there are $\tau,\tilde\tau>0$ with
$$c=y+\tau\omega'\in C_i,\ |c-y|=|c-z_i|;\qquad\tilde c=y+\tilde\tau\omega'\in C_j,\ |\tilde c-y|=|\tilde c-z_j|.$$
$C_i\cap C_j=\emptyset$, so $\tau\ne\tilde\tau$; let $\tau<\tilde\tau$ (the other case is symmetric). For every $l$ the function $q_l(x)=|x-z_l|^2-|x-y|^2$ is affine, $q_l(y)=|y-z_l|^2>0$, and $q_l(\tilde c)=|\tilde c-z_l|^2-|\tilde c-z_j|^2\ge0$ because $\tilde c\in C_j$. As $c$ is a point of the segment $[y,\tilde c]$ different from $\tilde c$, $q_l(c)>0$ for all $l$. For $l=i$ this contradicts $|c-y|=|c-z_i|$. This proves the claim, and (3.1) gives the theorem in this case.

**Step 2: general $U$.** Let $Z_1\subset Z_2\subset\dots$ be finite subsets of $U^c$ whose union is dense in $U^c$, and $r_k(c)=\operatorname{dist}(c,Z_k)$. For $c\in U$, $r_k(c)\downarrow r(c)>0$, so $\int_{B(c,r_k(c))}\varphi\to\int_{B(c,r(c))}\varphi$ (spheres have measure zero) and the same for the volumes. So if $\mathcal A_U\varphi(c)>\lambda$, then $\mathcal A_{\mathbb R^n\setminus Z_k}\varphi(c)>\lambda$ for all large $k$, and by Fatou's lemma and Step 1 $|\{c\in U:\mathcal A_U\varphi(c)>\lambda\}|\le\liminf_k\frac1\lambda\int\varphi=\frac1\lambda\int\varphi$. Finally $B(c,r(c))\subset U$ for $c\in U$, so $\varphi$ may be replaced by $\varphi\mathbf 1_U$. ∎

*Remark.* $\mathcal A_U$ is not bounded on $L^1$: $\int_U\mathcal A_U\varphi=\int\varphi\rho_U$ with an unbounded function $\rho_U$ (fourth pass, D6, for cubes; for balls take a half-space with a thin needle removed). The theorem says that this logarithmic failure disappears at the weak type endpoint, with constant one.

## 4. Two lemmas for general $K$

**Lemma 2.** Let $U\ne\emptyset$ be open, $|U|<\infty$, $G\ge0$ measurable. Then $\int_U\mathcal A_UG\,dc\ge\frac12\int_UG$.
*Proof.* By Fubini $\int_U\mathcal A_UG=\int G\rho_U$ with $\rho_U(y)\ge\int_U\mathbf 1\{\|y-c\|<r(c)\}\frac{dc}{|K|r(c)^n}$. Extend $r=r_U$ by $0$ outside $U$; $r$ is 1-Lipschitz for $\|\cdot\|$ and bounded, since $|U|<\infty$. Fix $y\in U$. Let $\sigma_K$ be the cone probability measure on $\partial K$, so $dc=|K|ns^{n-1}ds\,d\sigma_K(\theta)$ for $c=y+s\theta$. For $\theta\in\partial K$ put $R(s)=r(y+s\theta)$ and $s^*=\min\{s>0:s\ge R(s)\}\in(0,\infty)$. On $[0,s^*)$, $s<R(s)$, so $y+s\theta\in U$ and $\|y-c\|<r(c)$. The function $\kappa(s)=s/R(s)$ is locally Lipschitz on $[0,s^*)$, increases from $\kappa(0)=0$ to $1$ in the sense that $\kappa(s)\to1$ as $s\to s^*$ (if $R(s^*)>0$ by continuity; $R(s^*)=0$ is impossible, since $R(s)>s$ on $[0,s^*)$ and $s^*>0$), and $\kappa'=\frac{R-sR'}{R^2}\le\frac{R+s}{R^2}=\frac{1+\kappa}R$ a.e. Hence
$$\int_0^{s^*}\frac{ns^{n-1}}{R(s)^n}ds=\int_0^{s^*}\frac{n\kappa^{n-1}}Rds\ge\int_0^{s^*}\frac{n\kappa^{n-1}\kappa'}{1+\kappa}ds=\int_0^1\frac{n\kappa^{n-1}}{1+\kappa}d\kappa\ge\frac12 .$$
Integrate over $\theta$: $\rho_U(y)\ge\frac12$. ∎

**Lemma 3.** Put $\mathcal W=\max(1,\mathcal W(K))$. Then $\int_U(\mathcal A_U\varphi)^2\le8\,\mathcal W\int\varphi^2$ for all $U$ and $\varphi\ge0$ in $L^2$.
*Proof.* Since $\mathcal A_U(\varphi\mathbf 1_{\varphi\le\lambda/2})\le\frac\lambda2$, $\{\mathcal A_U\varphi>\lambda\}\subset\{\mathcal A_U(\varphi\mathbf 1_{\varphi>\lambda/2})>\frac\lambda2\}$ and this set has measure $\le\frac{2\mathcal W}\lambda\int_{\varphi>\lambda/2}\varphi$ ($\varphi\mathbf 1_{\varphi>\lambda/2}\in L^1$). So $\int_U(\mathcal A_U\varphi)^2=\int_0^\infty2\lambda|\{\mathcal A_U\varphi>\lambda\}|d\lambda\le4\mathcal W\int\varphi\int_0^{2\varphi}d\lambda=8\mathcal W\int\varphi^2$. ∎

($\mathcal W(K)<\infty$, because $\mathcal A_U\varphi$ is at most the centred maximal function of $\varphi$.)

## 5. Proof of Theorem 2

Let $p\ge3$, $0\le f\in L^p$, $f\ne0$, $g=Mf$, $\mathcal W=\max(1,\mathcal W(K))$, $A=(8\mathcal W)^{1/2}$. $M$ is bounded on $L^p$, so $G:=\int g^p<\infty$; $g$ is lower semicontinuous and $g\ge f$ a.e. Put $h=g-f\ge0$. For $t>0$ let $U_t=\{g>t\}$, an open set with $|U_t|<\infty$, and $\mathcal A_t=\mathcal A_{U_t}$. We shall show
$$\int hg^{p-1}\ge\frac{c}{\mathcal W^2p}\,G .\tag{5.1}$$
This is enough: $f^p\le g^{p-1}f=g^p-g^{p-1}h$, so $\int f^p\le(1-\frac c{\mathcal W^2p})G$ and $G\ge(1+\frac c{\mathcal W^2p})\int f^p$.

**5.1. The basic inequality.** Let $c\in U_t$, $S=S_{U_t}(c)$, $r=r_{U_t}(c)$. There is $z\notin U_t$ with $\|c-z\|=r$. For $\varrho>r$ the body $c+\varrho K$ contains $z$, so the average of $f$ over it is at most $g(z)\le t$; $\varrho\downarrow r$ gives $\mathcal A_tf(c)\le t$. The interior of $S$ lies in $U_t$, where $g>t$. Hence
$$\mathcal A_t(g-t)(c)=\mathcal A_tg(c)-t\le\mathcal A_tg(c)-\mathcal A_tf(c)=\mathcal A_th(c)\qquad(c\in U_t).\tag{5.2}$$

**5.2. Good and bad centres.** Let $\beta_t=\{c\in U_t:\mathcal A_th(c)>\frac t{16p}\}$. By (5.2)
$$\int_{U_t}\mathcal A_t(g-t)\,dc\le\frac t{16p}|U_t|+\int_{\beta_t}\mathcal A_t(g-t)\,dc.\tag{5.3}$$
Let $a=(16A)^{2/(p-2)}>1$ and $L=p(a-1)$. With $x=\frac1{p-2}\in(0,1]$ and $\Lambda=(16A)^2$, $L=(2+\frac1x)(\Lambda^x-1)=2(\Lambda^x-1)+\frac{\Lambda^x-1}x$ increases with $x$; so $L\le3(\Lambda-1)\le3\cdot256\cdot8\,\mathcal W=6144\,\mathcal W$. On $U_t$, $g-t=(a-1)t+(g-at)\le\frac Lpt+(g-at)_+$. So by the Cauchy--Schwarz inequality and Lemma 3
$$\int_{\beta_t}\mathcal A_t(g-t)\,dc\le\frac{Lt}p|\beta_t|+\int_{U_t}\mathcal A_t((g-at)_+)\,dc\le\frac{Lt}p|\beta_t|+A\,|U_t|^{1/2}\|(g-at)_+\|_2 .\tag{5.4}$$

**5.3. Integration over the levels.** Multiply by $t^{p-2}$ and integrate over $t\in(0,\infty)$. By Lemma 2,
$$\int_0^\infty t^{p-2}\int_{U_t}\mathcal A_t(g-t)\,dc\,dt\ge\frac12\int_0^\infty t^{p-2}\int(g-t)_+dx\,dt=\frac G{2p(p-1)}\ge\frac G{2p^2}.$$
$\int_0^\infty t^{p-2}\frac t{16p}|U_t|dt=\frac G{16p^2}$. By Cauchy--Schwarz in $t$, and $\int_0^{g/a}t^{p-3}(g-at)^2dt=a^{-(p-2)}g^p\frac2{(p-2)(p-1)p}$,
$$\int_0^\infty t^{p-2}A|U_t|^{1/2}\|(g-at)_+\|_2dt\le A\Bigl(\int t^{p-1}|U_t|dt\Bigr)^{1/2}\Bigl(\int t^{p-3}\|(g-at)_+\|_2^2dt\Bigr)^{1/2}=A\Bigl(\frac Gp\Bigr)^{1/2}\Bigl(\frac{2a^{-(p-2)}G}{p(p-1)(p-2)}\Bigr)^{1/2}\le\frac{3A}{p^2}a^{-\frac{p-2}2}G=\frac{3G}{16p^2},$$
since $(p-1)(p-2)\ge\frac29p^2$ for $p\ge3$. So (5.3), (5.4) give $\frac G{2p^2}\le\frac G{16p^2}+\frac{3G}{16p^2}+\frac Lp\int_0^\infty t^{p-1}|\beta_t|dt$, i.e.
$$\int_0^\infty t^{p-1}|\beta_t|\,dt\ge\frac G{4Lp}.\tag{5.5}$$

**5.4. The weak type inequality.** The bodies $S_{U_t}(c)$ are contained in $\overline{U_t}$ with interiors in $U_t$; so $|\beta_t|\le\frac{16p\,\mathcal W}t\int_{U_t}h$ ($h\mathbf 1_{U_t}\in L^1$, because $|U_t|<\infty$ and $h\in L^p$). Hence
$$\int_0^\infty t^{p-1}|\beta_t|dt\le16p\,\mathcal W\int h(x)\int_0^{g(x)}t^{p-2}dt\,dx=\frac{16p\,\mathcal W}{p-1}\int hg^{p-1}.$$
With (5.5): $\int hg^{p-1}\ge\frac{p-1}{64\,\mathcal WLp^2}G\ge\frac1{96\cdot6144\,\mathcal W^2p}G$. This is (5.1). ∎

(Measurability: $(c,t)\mapsto\mathcal A_t\varphi(c)$ is a Borel function on $\{(c,t):g(c)>t\}$, because $(c,t)\mapsto r_{U_t}(c)$ is monotone in $t$ and continuous in $c$.)

## 6. Proofs of the corollaries, and remarks

**Corollary 3.** By Theorem 1, $\mathcal W=1$ for the Euclidean ball, so $\|Mf\|_p\ge(1+\frac cp)^{1/p}\|f\|_p$ and $(1+\frac cp)^{1/p}-1\ge\frac1p\log(1+\frac cp)\ge\frac c{2p^2}$ (we may assume $c\le1$). If $K=TB$ with an invertible linear map $T$, the operator $M^K$ is conjugate to the operator of the ball by $f\mapsto f\circ T$, which multiplies all $L^p$ norms by the same factor. *Upper bound:* in dimension $n=1$ let $f=\mathbf 1_{[0,1]}$; $Mf=1$ on $[0,1]$ and $Mf(x)=\frac1{1+d}$ at distance $d$ from $[0,1]$. So $\|Mf\|_p^p=1+\frac2{p-1}$, $\varepsilon^*_{\rm ball}(1,p)\le\exp\bigl(\frac2{p(p-1)}\bigr)-1\le\frac4{p^2}$ for $p\ge3$. ∎

**Corollary 4.** $\mathcal A_U\varphi\le M_0^K\varphi$ (centred maximal function), so $\mathcal W(K)\le Cn\log(n+1)$ by the theorem of Stein and Strömberg. Insert this in Theorem 2. ∎

**Remarks.** 1. *The range $1<p<3$ for balls.* Theorem D4 of the fourth pass, $\|Mf\|_p^p\ge\bigl(1+\frac{\kappa_n^2}{\kappa_n^2+16(p-1)^2A^2}\bigr)\|f\|_p^p$, uses only the bound $\int\rho_U^2\le A^2|U|$, which by duality follows from Lemma 3 with $A^2=8$. So for Euclidean balls the results of the fourth pass hold without Stein's or Bourgain's theorem, and together with Theorem 2 we have $\|Mf\|_p^p\ge(1+\frac cp)\|f\|_p^p$ for all $p>1$, $n\ge1$.
2. *Cubes.* For cubes $\varepsilon^*_{\rm cube}(n,p,1)\le(\frac p{p-1})^{1/p}-1\asymp p^{-2}$ in every dimension (first pass), and $\ge c_\epsilon p^{-2-\epsilon}$ (fourth pass, D5(s)). By Theorem 2 the exact order $p^{-2}$, uniformly in $n$, would follow from $\sup_n\mathcal W([-1,1]^n)<\infty$. The proof of Theorem 1 does not extend: for a norm that is not Euclidean the solid angles seen from $z$ and from $y$ at a point of the bisector are different, and their ratio is unbounded for the cube. In numerical tests (dimension $\le5$) we saw no ratio above 0.8. **Question:** is $\mathcal W([-1,1]^n)$ bounded?
3. *Balls in a fixed dimension $n\ge2$.* For $f=\mathbf 1_B$ the gain is of the order $p^{-2/(n+1)}$, not $p^{-1}$, because small balls that touch $\partial B$ from inside can be moved outwards by $\approx\alpha^{2/(n+1)}$ at the cost $\alpha$. So for fixed $n\ge2$ the bound $c/p$ in Theorem 2 is probably not sharp; the infimum over $n$ is governed by $n=1$.
4. *The per-level inequality.* With Theorem 1 the proof of Proposition D2 gives $\frac12\int\frac{(f-t)_+}t\le\Lambda|\{Mf>t\}\setminus\{f>t\}|+\frac1\Lambda|\{Mf>t\}|$; the sharp per-level form (M2) is still open.

## 7. Sanity checks

1. *Dimension one, $U=(0,\infty)$, $\varphi=m\delta_y$* (limit of $L^1$ functions): $r(c)=c$, $y\in(0,2c)$ and $m>2c$: $c\in(\frac y2,\frac m2)$, measure $\le\frac m2$. $\Sigma(y)=\frac12$ (only the ray to the right).
2. *$U=\mathbb R^n\setminus\{z\}$:* $\Sigma(y)=\sigma\{\omega\cdot e>0\}=\frac12$.
3. *$y$ in the interior of the convex hull of $Z$:* the Voronoi cell of $y$ in $Z\cup\{y\}$ is bounded, every ray from $y$ leaves it, $\Sigma(y)=1$.
4. *Theorem 2, $n=1$, $f=\mathbf 1_{[0,1]}$:* the gain is $\frac2{p-1}$, consistent with $\frac cp$.
5. *Numerics* (`code_A/weaktype_rays.py`, evidence only): the measure is computed exactly along rays from the points $z_i$ and only the direction is sampled; 600 random configurations of up to 14 obstacles and 11 point masses for each $n\in\{1,2,3,5,10,20,40\}$; the largest ratio $\lambda|\{\cdot\}|/\int\varphi$ was $0.54$. (A naive Monte Carlo test in dimension 5 gave spurious values above 1 because too few points hit the set.)

## 8. Match with the sheet

The sheet lists as open "the exact order of $\varepsilon^*(n,p,1)$ in $p$ and its sharp value". For Euclidean balls the best bound that is uniform in the dimension is now known up to a constant: $\inf_n\varepsilon^*_{\rm ball}(n,p,1)\asymp p^{-2}$. For cubes the exponent is $2$ up to $\epsilon$ (fourth pass). *Still open:* cubes without the $\epsilon$; balls in fixed dimension $n\ge2$; sharp values.

## 9. Literature and novelty

*Read:* the fourth pass (`constructor_D.md`, §§0--2 and the statements D4(s), D5(s)) and its audit summary. *Searched* (22 December 2026): web search for weak type bounds of averages over balls of radius equal to the distance to the complement; arXiv abstracts "dimension-free" with "weak type" (13), "distance to the boundary" with "averaging operator" (1), "maximal function" with "Voronoi" (0), "uncentered" with "maximal" and "dimension" (5). Criado--Soria (arXiv:1304.3392) treat localized maximal operators (radii in a bounded set) with dimension-free constants; the operators $\mathcal A_U$ are not of this kind. Local maximal operators on domains (Kinnunen--Lindqvist and others) are studied without attention to the dimension.
*Verdict:* Theorem 1, Theorem 2, Corollary 3: NEW AS FAR AS WE CAN TELL. Lemma 2: third pass. Lemma 3: standard (Marcinkiewicz). The scheme "centred transport, duality, levels" is that of the third and fourth pass; new are Theorem 1 and the use of $g-t$ and of the bad centres instead of $f-t$, which gives $p^{-1}$ instead of $p^{-2}$ in the gain.

## 10. The steps an auditor should attack hardest

1. §3, the claim: disjointness of the reflected sets, in particular that $\tilde c\in C_j$ gives $q_l(\tilde c)\ge0$ for all $l$.
2. §3, Step 1: that $\{v:\Phi(v)>\lambda v\}$ has length at most $\frac1\lambda\sup\Phi$ and that $\sup\Phi$ over $\tau<T_i(\omega)$ is the integral of $\varphi$ over the union of the balls.
3. §5.2: the bound $L\le6144\,\mathcal W$ for all $p\ge3$; §5.3: the constants $\frac12-\frac1{16}-\frac3{16}=\frac14$.
4. §5.4: $\mathcal W$ enters twice (through $L$ and through the weak type), hence $\mathcal W^2$.

## 11. Proposed sheet text (LaTeX)

```latex
\item[(ix)] \emph{The order in $p$ for balls} (eighteenth pass). For an open set $U\subsetneq\R^n$ and $c\in U$ let $B_c$ be the largest Euclidean ball
with centre $c$ contained in $U$. Then $|\{c\in U:\ |B_c|^{-1}\int_{B_c}\varphi>\lambda\}|\le\lambda^{-1}\int_U\varphi$ for all $\varphi\ge0$ and
$\lambda>0$: a weak type inequality with constant one in every dimension. (Proof for $U^c$ finite: in the Voronoi cell of $z\in U^c$ the balls
$B_{z+\tau\omega}$ increase with $\tau$; the solid angle, seen from $z$, of the rays whose balls catch a given point $y$ equals, by reflection in the
bisector of $y$ and $z$, a solid angle seen from $y$, and these are disjoint for different $z$.) Used on the level sets of $Mf$ it gives, for
Euclidean balls, $\|M_1f\|_p^p\ge(1+\frac cp)\|f\|_p^p$ with an absolute constant $c>0$ for all $n\ge1$, $p>1$; hence
$\varepsilon^*_{\rm ball}(n,p,1)\ge c'p^{-2}$ in every dimension, and $\inf_n\varepsilon^*_{\rm ball}(n,p,1)\asymp p^{-2}$ for $p\ge2$, because the order is
$p^{-2}$ for $n=1$. For cubes the fourth pass gives $\varepsilon^*_{\rm cube}(n,p,1)\ge c_\epsilon p^{-2-\epsilon}$ for every $\epsilon>0$, and $p^{-2}$ is an
upper bound; for all symmetric convex bodies the exponent is at most $\frac52+\epsilon$.
```
and in "Still open": *replace* "the exact order of $\varepsilon^*(n,p,1)$ in $p$ and its sharp value" *by* "for cubes, whether the order $p^{-2}$ holds uniformly in $n$ without the $\epsilon$; the order in $p$ for balls in a fixed dimension $n\ge2$; sharp values".

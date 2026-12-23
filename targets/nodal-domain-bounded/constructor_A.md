Curated by Paata Ivanisvili

# N093. Bounded nodal domains for planar Gaussian fields whose spectral measure is comparable to that of a nonnegative covariance

Problem: N093 (Nazarov–Sodin 2016, Section 1.1.3), parts (a) and (b), $m=2$. Target `nodal-domain-bounded`. Constructor A. Started 00:15 PT, 22 December 2026.

**Status: PROVED (positive answer to part (a) for a large class of planar fields, with polynomial tails for part (b)).** Let $\rho$ be the spectral measure of a planar stationary Gaussian field $F$. If $c_1\rho_0\le\rho\le c_2\rho_0$ with *some* constants $0<c_1\le c_2$, where $\rho_0$ is the spectral measure of a pointwise nonnegative covariance, then (under mild regularity
and with spectral mass near $0$) all nodal domains of $F$ are bounded almost surely. Nothing is assumed about the sign of the covariance of $F$; there is no smallness condition, no symmetry, no decay rate. For instance every field with spectral density between $c(1+|\omega|^2)^{-N}$ and $C(1+|\omega|^2)^{-N}$, $N>5$, is covered, and so is the covariance $(b-|x|^2)e^{-|x|^2/2}$ for every $b>2$ (it is a covariance iff $b\ge2$).
With the symmetries of the square and $\kappa=O(|x|^{-\beta})$, $\beta>4$, the box-crossing property holds and $\operatorname{diam}(G_0)$, $\operatorname{vol}(G_0)$ have polynomial tails.
The case $\rho=\rho_0$ of part (a) is Alexander's theorem (1996). These seem to be the first smooth planar fields with a sign-changing covariance that tends to $0$ for which part (a) is answered.
**Not claimed:** the random plane wave (its spectral measure is not comparable to that of a nonnegative covariance, since the latter has mass near $0$); fields with a sharp spectral cut-off; values of the exponents.

---

## 1. Claims

$F$ is a real centred stationary Gaussian field on $\mathbb R^2$, $\kappa(x-y)=\mathbb E F(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$, $\rho$ finite and symmetric; $G_0$ is the component of $\mathbb R^2\setminus Z(F)$ that contains $0$.

**Definition.** $\rho$ is *comparable to the spectral measure of a nonnegative covariance* if there are a finite symmetric Borel measure $\rho_0$ and $0<c_1\le c_2<\infty$ with
$$c_1\rho_0\le\rho\le c_2\rho_0,\qquad\kappa_0(x):=\int e^{i\langle x,\omega\rangle}d\rho_0(\omega)\ge0\ \text{ for all }x\in\mathbb R^2.\tag{C}$$
We put $\theta:=c_1/c_2\in(0,1]$.

**(S)** $\int|\omega|^8d\rho<\infty$; $\rho$ has no atoms; $\rho\ge c\,d\omega$ on $\{|\omega|<\delta\}$ for some $c,\delta>0$. (If (C) holds with an integrable $\kappa_0\not\equiv0$, the last two conditions are automatic: $\rho_0$ has a continuous density, which at $0$ equals $(2\pi)^{-2}\int\kappa_0>0$.)

> **Theorem 1.** Assume (S) and (C). Then almost surely all components of $\mathbb R^2\setminus Z(F)$ are bounded. In particular $\mathbb P\{\operatorname{vol}(G_0)<\infty\}=1$. Moreover, almost surely all components of all level sets $\{F=a\}$, $a\in\mathbb R$, are bounded.

> **Corollary 2.** The conclusion of Theorem 1 holds in the following cases.
> (i) $\rho$ has a density $f$ with $c(1+|\omega|^2)^{-N}\le f(\omega)\le C(1+|\omega|^2)^{-N}$, $N>5$, $0<c\le C$.
> (ii) $F=h+\varepsilon M$ with any $\varepsilon>0$, any stationary Gaussian field $h$ with bounded, compactly supported spectral density, and an independent field $M$ with spectral density $(1+|\omega|^2)^{-6}$. (So $h$ may be a random wave with frequencies in a thin annulus.)
> (iii) $\kappa(x)=(b-|x|^2)e^{-|x|^2/2}$ with any $b>2$. (This function is a covariance if and only if $b\ge2$. It is negative for $|x|^2>b$; the field is isotropic and real analytic.) More generally: $\rho$ has a density $f$ with $c(1+|\omega|^2)^ke^{-|\omega|^2/2}\le f(\omega)\le C(1+|\omega|^2)^ke^{-|\omega|^2/2}$, $k\ge0$.

> **Theorem 3.** Assume (S), (C), that the law of $F$ is invariant under $(x_1,x_2)\mapsto(-x_1,x_2)$ and $(x_1,x_2)\mapsto(x_2,x_1)$, that $\partial^\alpha\kappa(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le2$, and that $|\kappa(x)|\le C|x|^{-\beta}$, $|x|\ge1$, with $\beta>4$.
> (a) For every $\varrho>0$ there is $c(\varrho)>0$ such that for all large $s$ the set $\{F>0\}$ joins the left and the right side of $[0,\varrho s]\times[0,s]$ inside this rectangle with probability in $[c(\varrho),1-c(\varrho)]$.
> (b) There are $c'>0$, $C'<\infty$ with $\mathbb P\{\operatorname{diam}(G_0)>R\}\le C'R^{-c'}$ and $\mathbb P\{\operatorname{vol}(G_0)>t\}\le C't^{-c'/2}$, $R,t\ge1$.

> Theorem 3 applies to the covariances in Corollary 2(iii) for every $b>2$, and to $F=h+\varepsilon M$ of Corollary 2(ii) for every $\varepsilon>0$ if $h$ is isotropic with a compactly supported spectral density of class $C^5$.

> **Lemma 4 (qualitative positive association, uniform in the scale).** Assume (C) and $\int|\omega|^2d\rho<\infty$. For $k\in\mathbb N$, $q>0$ there is $\eta=\eta(k,q,\theta)>0$ such that $\mathbb P(E_1\cap\dots\cap E_k)\ge\eta$ for all increasing events $E_1,\dots,E_k$ of $F$ with $\mathbb P(E_i)\ge q$. The same holds for decreasing events.

Together with Proposition B of `nodal-domain-tail` (for every planar field the unit disc meets a nodal domain of diameter $\ge R$ with probability $\ge1/(4R)$) Theorem 3 gives polynomial bounds on both sides.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Lemma 4 | [proved], Section 3; uses Pitt's theorem and Borell's reverse hypercontractivity |
| Theorem 1 | [proved], Sections 4–5; uses in addition Severo's uniqueness theorem (IMRN 2024, Theorem 1.1) |
| Corollary 2 | [proved], Section 6 |
| Theorem 3 | [proved], Section 7; uses in addition Beliaev–Muirhead–Rivera 2020, Corollary 1.2; the scale argument is Tassion's |
| random plane wave | not covered |

## 3. Qualitative positive association

Assume (C). Put $\rho_1=c_1\rho_0$, $\rho_2=\rho-\rho_1\ge0$. As $\rho_0\ge\rho/c_2$, $\rho_2\le(1-\theta)\rho$. Let $F_1,F_2$ be independent centred stationary Gaussian fields with spectral measures $\rho_1,\rho_2$; they have continuous versions if $\int|\omega|^2d\rho<\infty$. $F_1+F_2$ has the law of $F$. So we may assume
$$F=F_1+F_2,\qquad\operatorname{Cov}(F_1)=c_1\kappa_0\ge0,\qquad\rho_2\le(1-\theta)\rho.\tag{3.1}$$

*Increasing events.* An event is increasing if it can be obtained from the basic events $\{F>0\text{ on }K\}$, $K$ compact, by countable unions and countable intersections. For instance, if $D$ is a disc, an annulus or a polygon and $K,K'\subset D$ are closed arcs or polygonal sets, the event that a component of $\{F>0\}\cap D$ meets $K$ and $K'$ is a countable union of basic events up to a null set (cover a path by finitely many small
discs with rational data). An event is decreasing if its complement is increasing.

**Lemma 3.1 (conditional FKG).** Let $E_1,\dots,E_k$ be increasing events of $F$ (or all decreasing). Then almost surely $\mathbb P(E_1\cap\dots\cap E_k\mid F_2)\ge\prod_i\mathbb P(E_i\mid F_2)$.
*Proof.* Given $F_2=\varphi$, $F$ has the law of $F_1+\varphi$. The event $\{F_1+\varphi>0\text{ on }K\}=\bigcup_m\bigcap_M\{F_1(x_j)+\varphi(x_j)\ge\frac1m,\ j\le M\}$ ($(x_j)$ dense in $K$) is a monotone limit of increasing cylinder events of $F_1$. By Pitt's theorem finite-dimensional marginals of $F_1$ are positively associated. The inequality $\mathbb P(A\cap B)\ge\mathbb P(A)\mathbb P(B)$ is preserved by monotone limits in $A$ and
in $B$, and the monotone class generated by the lattice of increasing cylinder events is closed under countable unions and intersections. Iterate over $k$. $\square$

**Lemma 3.2 (events of $F$ and of $F_2$ are never almost disjoint).** Let $C_\theta=1/(1-\sqrt{1-\theta})$. For all $A\in\sigma(F)$, $\Phi\in\sigma(F_2)$
$$\mathbb P(A\cap\Phi)\ge\bigl(\mathbb P(A)\mathbb P(\Phi)\bigr)^{C_\theta}.$$
*Proof.* Let $\mathcal H,\mathcal H_2$ be the closed linear spans of $\{F(x)\}$, $\{F_2(x)\}$ in $L^2$. For $\xi=\sum c_jF(x_j)$ put $g=\sum c_je^{i\langle x_j,\cdot\rangle}$. The orthogonal projection of $\xi$ to $\mathcal H_2$ is $\sum c_jF_2(x_j)$, with second moment $\int|g|^2d\rho_2\le(1-\theta)\int|g|^2d\rho=(1-\theta)\mathbb E\xi^2$. So
$$|\mathbb E\xi\zeta|\le r\,\|\xi\|_2\|\zeta\|_2\quad(\xi\in\mathcal H,\ \zeta\in\mathcal H_2),\qquad r:=\sqrt{1-\theta}<1.$$
Approximating $A$ and $\Phi$ in measure by cylinder events we may assume that $A$ depends on a finite-dimensional subspace of $\mathcal H$ and $\Phi$ on one of $\mathcal H_2$. By the singular value decomposition there are orthonormal bases $X_1,\dots,X_m$ and $Y_1,\dots,Y_m$ of these spaces (add independent variables if the dimensions differ) with $\mathbb EX_iY_j=r_i\delta_{ij}$, $0\le r_i\le r$. Let $a=1-r\in(0,1]$. We claim that for all measurable $f,g\ge0$
$$\mathbb E f(X_1,\dots,X_m)g(Y_1,\dots,Y_m)\ge\|f\|_{L^a}\|g\|_{L^a},\tag{3.2}$$
norms with respect to the standard Gaussian measure. (For $a=1$, i.e. $r=0$, this is an identity.) *One pair.* Let $P_{r_i}$ be the Ornstein–Uhlenbeck (Mehler) operator and $\frac1a+\frac1{a'}=1$, $a'<0$. By the reverse Hölder inequality $\mathbb Ef(X_i)g(Y_i)=\mathbb E f\,P_{r_i}g\ge\|f\|_a\|P_{r_i}g\|_{a'}$, and by Borell's reverse hypercontractivity $\|P_{r_i}g\|_{a'}\ge\|g\|_a$, because $r_i^2\le r^2=(1-a)^2=\frac{1-a}{1-a'}$.
*Several pairs.* Induction: integrate first over $(X_1,Y_1)$ with the other variables fixed; this gives $\|f(\cdot,X_2,\dots)\|_a\|g(\cdot,Y_2,\dots)\|_a$, and the $L^a$ norm of $\|f(\cdot,x_2,\dots)\|_a$ is $\|f\|_a$. With $f=\mathbf 1_A$, $g=\mathbf 1_\Phi$, (3.2) is the claim. $\square$

**Proof of Lemma 4.** Let $X_i=\mathbb P(E_i|F_2)\in[0,1]$ and $W_j=X_1\cdots X_j$. By Lemma 3.1, $\mathbb P(E_1\cap\dots\cap E_k)\ge\mathbb EW_k$. $\mathbb EW_1=\mathbb P(E_1)\ge q$. Suppose $\mathbb EW_j\ge w_j>0$. Let $\Phi=\{W_j\ge w_j/2\}\in\sigma(F_2)$; as $W_j\le1$, $\mathbb P(\Phi)\ge w_j/2$. By Lemma 3.2
$$\mathbb EW_{j+1}\ge\frac{w_j}2\,\mathbb E[\mathbf 1_\Phi\mathbb P(E_{j+1}|F_2)]=\frac{w_j}2\,\mathbb P(E_{j+1}\cap\Phi)\ge\frac{w_j}2\Bigl(\frac{q\,w_j}2\Bigr)^{C_\theta}=:w_{j+1}>0 .$$
So $\eta(k,q,\theta)=w_k$ with $w_1=q$. $\square$

**Remark 3.3 (quantitative version for $\theta$ near $1$).** The projection $\mathcal H\to\mathcal H_2$ has norm $\le\sqrt{1-\theta}$, so conditioning on $F_2$ maps the $n$-th Wiener chaos over $\mathcal H$ into that over $\mathcal H_2$ with norm $\le(1-\theta)^{n/2}$. Hence $\operatorname{Var}\mathbb P(A|F_2)\le(1-\theta)\mathbb P(A)\mathbb P(A^c)$ for every $A\in\sigma(F)$ (Gebelein; Kolmogorov–Rozanov), and with Lemma 3.1 for increasing $A,B$
$$\mathbb P(A\cap B)\ge\mathbb P(A)\mathbb P(B)-(1-\theta)\bigl[\mathbb P(A)\mathbb P(A^c)\mathbb P(B)\mathbb P(B^c)\bigr]^{1/2}.$$
This is not used below.

## 4. Four arms

Let $B_n=\{|x|\le n\}$, $S_n=\partial B_n$, $\mathcal E_n=\{|x|\ge n\}$. (S) implies that $\kappa\in C^8$, that $F\in C^3$ a.s., and that $(F(x),\nabla F(x))$ is non-degenerate. So a.s. $\nabla F\ne0$ on $Z(F)$, and for fixed $n$ a.s. $F$ has finitely many zeros on $S_n$, all of them sign changes. For a relatively open arc $I\subset S_n$ let
$$A^\pm(I)=\{\text{some unbounded component of }\{\pm F>0\}\cap\mathcal E_n\text{ meets }I\}.$$
$A^+(I)$ is increasing and $A^-(I)$ is decreasing (up to null sets $A^+(I)$ is the intersection over integers $N>n$ of the events that $\{F>0\}\cap\{n\le|x|\le N\}$ has a component that meets $I$ and $S_N$: only finitely many components of this set meet $S_n$). Since $-F$ has the law of $F$, $\mathbb P(A^+(I))=\mathbb P(A^-(I))$.

**Lemma 4.1 (topology).** Let $I_1,I_2,I_3,I_4\subset S_n$ be disjoint arcs in cyclic order. On $A^+(I_1)\cap A^-(I_2)\cap A^+(I_3)\cap A^-(I_4)$ at least one of the sets $\{F>0\}$, $\{F<0\}$ has two different unbounded components.
*Proof.* Let $C_1,C_3$ (resp. $D_2,D_4$) be unbounded components of $\{F>0\}\cap\mathcal E_n$ (resp. $\{F<0\}\cap\mathcal E_n$) that meet the arcs in $x_1,x_3$ (resp. $x_2,x_4$).
*(i) $C_1\ne C_3$ and $D_2\neq D_4$.* Suppose $C_1=C_3$ and let $\sigma\subset C_1$ be a simple path from $x_1$ to $x_3$. We may assume that $\sigma$ meets $S_n$ only finitely often. Together with a simple path in $\operatorname{int}B_n$ from $x_3$ to $x_1$ it forms a Jordan curve $J$ (shorten $\sigma$ if necessary). The points $x_2$ and $x_4$ lie on different sides of $J$. $D_2$ and $D_4$ are connected subsets of
$\mathcal E_n$ that do not meet $\sigma$, so they do not meet $J$, and one of them lies in the bounded component of $\mathbb R^2\setminus J$, a contradiction. The same for $D_2,D_4$.
*(ii)* Suppose now that $C_1,C_3$ lie in one component of $\{F>0\}$ and $D_2,D_4$ in one component of $\{F<0\}$. Choose $N>n$ and paths $\pi_+\subset\{F>0\}\cap\operatorname{int}B_N$ from $x_1$ to $x_3$ and $\pi_-\subset\{F<0\}\cap\operatorname{int}B_N$ from $x_2$ to $x_4$. Let $\gamma_i$ be a simple path in $C_i$ ($i=1,3$) or $D_i$ ($i=2,4$) from $x_i$ to its first point $y_i$ on $S_N$. By (i) these four paths lie in different components, so they are
pairwise disjoint; hence $y_1,y_2,y_3,y_4$ lie on $S_N$ in this cyclic order. Now $y_1,y_3$ are joined in $\{F>0\}\cap B_N$ by $\gamma_1\cup\pi_+\cup\gamma_3$, and $y_2,y_4$ in $\{F<0\}\cap B_N$ by $\gamma_2\cup\pi_-\cup\gamma_4$. Two such curves in a disc intersect, but $\{F>0\}\cap\{F<0\}=\varnothing$. $\square$

## 5. Proof of Theorem 1

By (S) $F$ is ergodic, and the numbers $N_\pm$ of unbounded components of $\{\pm F>0\}$ are a.s. constant; they are equal because $F\sim-F$. By Severo's theorem (hypotheses: $F$ centred, stationary, ergodic, continuous; $\kappa\in C^8$; $(F(0),\nabla F(0))$ non-degenerate; $\rho$ has a uniformly positive density near $0$; positivity of $\kappa$ is not required) $\{F\ge0\}$ has at most one unbounded component a.s. As $\nabla F\neq 0$ on
$Z(F)$, the components of $\{F\ge0\}$ are the closures of those of $\{F>0\}$ (distinct components of $\{F>0\}$ have disjoint closures), so $N_+=N_-\le1$. Suppose, for a contradiction, that $N_+=N_-=1$.

*Step 1.* $\varepsilon_n:=1-\mathbb P(A^+(S_n))\to0$. Indeed, let $C$ be the unbounded component of $\{F>0\}$. With probability $\to1$ it meets $\operatorname{int}B_n$. Then every component of $C\cap\mathcal E_n$ meets $S_n$; there are finitely many of them, and $C\cap\mathcal E_n$ is unbounded, so one of them is unbounded.

*Step 2.* For angles $a<b\le a+2\pi$ let $I_{a,b}$ be the open arc and $p(a,b)=1-\mathbb P(A^+(I_{a,b}))$. $p$ is non-increasing in $b$. It is continuous in $b$: from the left because $I_{a,b}=\bigcup_kI_{a,b_k}$ if $b_k\uparrow b$; from the right because, if $b_k\downarrow b$ and $A^+(I_{a,b_k})$ holds for all $k$, then one of the finitely many components of $\{F>0\}\cap\mathcal E_n$ that meet $S_n$ is unbounded and meets all $I_{a,b_k}$; so it meets
$I_{a,b}$ or its closure contains the point $b$, and in the latter case $F(b)>0$ (as $F(b)\ne0$ a.s.) and it meets $I_{a,b}$ too. Finally $\lim_{b\downarrow a}p(a,b)\ge\mathbb P(F(a)<0)=\frac12$, because $F(a)\ge0$ if $A^+(I_{a,b})$ holds for all $b>a$.

*Step 3. Claim:* for all large $n$ there are $0=b_0<b_1<b_2<b_3<b_4=2\pi$ with $p(b_{j-1},b_j)\le\frac18$ for $1\le j\le4$.
Choose $b_1,b_2,b_3$ successively with $p(b_{j-1},b_j)=\frac18$, as long as $p(b_{j-1},2\pi)\le\frac18$ (possible by Step 2). If $p(b_{j-1},2\pi)>\frac18$ for some $j\le3$, stop and put $m=j$, $b_m=2\pi$. If this does not happen, put $m=4$, $b_4=2\pi$. (An empty arc has $p=1$; so if some $b_j=2\pi$, we stop at the next step at the latest.) The claim holds unless we are in the following situation: there are $m\le4$ arcs $I_1,\dots,I_m$ that cover $S_n$ up to finitely many points, with
$\mathbb P(A^+(I_i)^c)\ge\frac18$ for all $i$. An unbounded component that meets $S_n$ meets it in an open set, hence meets some $I_i$. The events $A^+(I_i)^c$ are decreasing. So by Lemma 4 in this situation
$$\varepsilon_n=\mathbb P\Bigl(\bigcap_iA^+(I_i)^c\Bigr)\ge\eta(4,\tfrac18,\theta)>0 ,$$
which is impossible for large $n$ by Step 1.

*Step 4.* Let $n$ be large and $I_1,\dots,I_4$ the arcs of the claim. By the symmetry $F\sim-F$ also $\mathbb P(A^-(I_j)^c)=\mathbb P(A^+(I_j)^c)\le\frac18$. So $\mathbb P(A^+(I_1)\cap A^-(I_2)\cap A^+(I_3)\cap A^-(I_4))\ge1-\frac48>0$. By Lemma 4.1, $N_+\ge2$ or $N_-\ge2$ with positive probability, a contradiction. So $N_+=N_-=0$: a.s. all components of $\{F>0\}$ and of $\{F<0\}$ are bounded.

*Level sets.* On this event, for $a>0$ every component of $\{F=a\}$ lies in a component of $\{F>0\}$ and is bounded; the same for $a<0$. For $a=0$: a component of $Z(F)$ is a component of the boundary of a component of $\{F>0\}$ (as $\nabla F\ne0$ on $Z(F)$), which is bounded. $\square$

## 6. Proof of Corollary 2

(i) $\rho_0=(1+|\omega|^2)^{-N}d\omega$; $\kappa_0(x)=c_N|x|^{N-1}K_{N-1}(|x|)>0$ (Matérn covariance). The eighth moment is finite for $N>5$, and the density is positive near $0$.
(ii) The spectral density of $F$ is $f=f_h+\varepsilon^2(1+|\omega|^2)^{-6}$ with $f_h\le A$, $f_h=0$ for $|\omega|>L$. So $\varepsilon^2(1+|\omega|^2)^{-6}\le f\le(\varepsilon^2+A(1+L^2)^6)(1+|\omega|^2)^{-6}$; use (i).
(iii) As $e^{-|x|^2/2}$ is the Fourier transform of $\frac1{2\pi}e^{-|\omega|^2/2}$ and $-\Delta e^{-|x|^2/2}=(2-|x|^2)e^{-|x|^2/2}$, the function $(b-|x|^2)e^{-|x|^2/2}$ is the Fourier transform of $\frac1{2\pi}(b-2+|\omega|^2)e^{-|\omega|^2/2}$, which is nonnegative iff $b\ge2$, and comparable to $(1+|\omega|^2)e^{-|\omega|^2/2}$ iff $b>2$. So let $f$ be
comparable to $(1+|\omega|^2)^ke^{-|\omega|^2/2}$. Put $g(\omega)=(1+|\omega|^2)^{k/2}e^{-|\omega|^2}$ and $\rho_0=(g*g)d\omega$. Then $\kappa_0=\hat g^2\ge0$, because $g$ is even and $\hat g$ is real. From $|\frac\omega2+v|^2+|\frac\omega2-v|^2=\frac{|\omega|^2}2+2|v|^2$
$$(g*g)(\omega)=e^{-|\omega|^2/2}\int\bigl[(1+|\tfrac\omega2+v|^2)(1+|\tfrac\omega2-v|^2)\bigr]^{k/2}e^{-2|v|^2}dv .$$
The two factors in the bracket are $\le2(1+|\omega|^2)(1+|v|^2)$, and for $|v|\le1$ they are $\ge\max(1,\frac{|\omega|^2}8)\ge\frac19(1+|\omega|^2)$. So $g*g$ is comparable to $(1+|\omega|^2)^ke^{-|\omega|^2/2}$. (S) is clear. $\square$

*Theorem 3 applies to (iii), and to (ii) with $h$ isotropic with spectral density $f_h\in C^5_c$:* the fields are isotropic, $\kappa_h(x)=O(|x|^{-5})$ by integration by parts, the covariance of $M$ decays exponentially, and $\partial^\alpha\kappa\to0$ for $|\alpha|\le2$ by the Riemann–Lebesgue lemma.

*More examples.* If $\rho$ is supported in the unit disc with a continuous density $f>0$ in the open disc and $f(\omega)\asymp(1-|\omega|)^{3/2}$ near the boundary, then (C) holds with $\rho_0=\mathbf 1_{D/2}*\mathbf 1_{D/2}$ ($D/2$ the disc of radius $\frac12$), $\kappa_0(x)=c\,(J_1(|x|/2)/|x|)^2\ge0$. So real analytic band-limited fields are included, but not those with a jump of the density at the boundary of the support: if $\rho_0$ has a bounded density and
$\kappa_0\ge0$, then $\kappa_0\in L^1$ and the density is continuous.


## 7. Proof of Theorem 3

The proof is the box-crossing argument of Tassion (Ann. Probab. 44 (2016), 3385–3398), in which positive association is used only to glue boundedly many events on each scale, whose probabilities have lower bounds that do not depend on the scale. Lemma 4 replaces it. We give all steps. The constants $\bar c_1,\bar c_2,\bar c_3,C_1,C_3$ and the function $\Psi$ depend only on $\theta$. We write $Q(k,q)$ for $\eta(k,q,\theta)$ of Lemma 4.

*Notation.* In this section $B_s=[-s,s]^2$, $A_{s}=B_{2s}\setminus\operatorname{int}B_s$. A *crossing* is a path in $\{F>0\}$. $f_s(\varrho)$ is the probability of a crossing of $[0,\varrho s]\times[0,s]$ from the left to the right side; by the symmetries the same for all translates, rotations by $\frac\pi2$ and reflections. $\mathcal A_s$ is the event that $\{F>0\}\cap A_s$ contains a closed curve that surrounds $B_s$. By duality, the symmetry under the diagonal reflection and $F\sim-F$,
$$f_s(1)=\tfrac12\qquad(s>0).\tag{7.1}$$

For $-\frac s2\le\alpha\le\beta'\le\frac s2$ let $\mathcal H_s(\alpha,\beta')$ be the event that there is a crossing in $B_{s/2}$ from its left side to $\{\frac s2\}\times[\alpha,\beta']$. For $0\le\alpha\le\frac s2$ let $\mathcal X_s(\alpha)$ be the event that there are a crossing $\gamma_{-1}$ in $B_{s/2}$ from $\{-\frac s2\}\times[-\frac s2,-\alpha]$ to $\{-\frac s2\}\times[\alpha,\frac s2]$, a crossing $\gamma_1$ in $B_{s/2}$ from
$\{\frac s2\}\times[-\frac s2,-\alpha]$ to $\{\frac s2\}\times[\alpha,\frac s2]$, and a crossing in $B_{s/2}$ from $\gamma_{-1}$ to $\gamma_1$.

**Lemma 7.1.** For every $s>0$ there is $\alpha_s\in[0,\frac s4]$ such that (P1) $\mathbb P(\mathcal X_s(\alpha))\ge \bar c_1$ for $0\le\alpha\le\alpha_s$; (P2) if $\alpha_s<\frac s4$, then $\mathbb P(\mathcal H_s(0,\alpha))\ge\frac18+\mathbb P(\mathcal H_s(\alpha,\frac s2))$ for $\alpha_s\le\alpha\le\frac s2$.
*Proof.* $\phi(\alpha)=\mathbb P(\mathcal H_s(0,\alpha))-\mathbb P(\mathcal H_s(\alpha,\frac s2))$ is continuous and non-decreasing on $[0,\frac s2]$, $\phi(0)\le0$, and $\mathbb P(\mathcal H_s(0,\frac s2))\ge\frac14$ by (7.1) and reflection. (Continuity is proved as in Section 5, Step 2.) Let $\alpha_s=\min(\frac s4,\inf\{\alpha:\phi(\alpha)\ge\frac18\})$, $\inf\varnothing=\infty$. (P2) is clear. For $\alpha\le\alpha_s$, $\phi(\alpha)\le\frac18$, so
$\frac14\le\mathbb P(\mathcal H_s(0,\frac s2))\le\mathbb P(\mathcal H_s(0,\alpha))+\mathbb P(\mathcal H_s(\alpha,\frac s2))\le\frac18+2\mathbb P(\mathcal H_s(\alpha,\frac s2))$, i.e. $\mathbb P(\mathcal H_s(\alpha,\frac s2))\ge\frac1{16}$. The four images of $\mathcal H_s(\alpha,\frac s2)$ under the reflections in the axes, and a crossing of $B_{s/2}$ from the bottom to the top, together imply $\mathcal X_s(\alpha)$. Lemma 4 gives (P1) with $\bar c_1=Q(5,\frac1{16})$. $\square$

**(7.2)** Let $\Psi(q)=Q(68,\min(q,\frac12))$. Then $\mathbb P(\mathcal A_s)\ge\Psi(q)$ if $f_s(2)\ge q$ or $f_s(\frac43)\ge q$. *Proof.* A crossing of $[0,4s]\times[0,s]$ is obtained from crossings of three translates of $[0,2s]\times[0,s]$ (shifts $0,s,2s$) and vertical crossings of the squares $[s,2s]\times[0,s]$, $[2s,3s]\times[0,s]$; or from crossings of nine translates of $[0,\frac{4s}3]\times[0,s]$ (shifts $\frac{js}3$, $0\le j\le8$) and vertical
crossings of the eight squares $[\frac{js}3,\frac{js}3+s]\times[0,s]$, $1\le j\le8$. $\mathcal A_s$ is implied by four crossings of $4s\times s$ rectangles. So $\mathcal A_s$ follows from at most $68$ events of probability $\ge\min(q,\frac12)$. Use Lemma 4. $\square$

**Lemma 7.2.** Let $\bar c_2=\Psi(Q(7,\bar c_1))$. If $\alpha_s\le2\alpha_{2s/3}$, then $\mathbb P(\mathcal A_s)\ge \bar c_2$.
*Proof.* *Case 1: $\alpha_s=\frac s4$.* By (P1) and translation, for every integer $j$ the event $E_j$ that there is a crossing in $[0,s]\times[\frac{js}4,\frac{(j+4)s}4]$ from $\{0\}\times[\frac{js}4,\frac{(j+1)s}4]$ to $\{0\}\times[\frac{(j+3)s}4,\frac{(j+4)s}4]$ has probability $\ge \bar c_1$. The endpoints of the paths in $E_j$ and $E_{j+1}$ on the line $x_1=0$ are interlaced, and the paths lie in $x_1\ge0$, so they intersect. Hence
$E_0\cap\dots\cap E_6$ gives a crossing in $[0,s]\times\mathbb R$ from height $\le\frac s4$ to height $\ge\frac{9s}4$, so a vertical crossing of $[0,s]\times[\frac s4,\frac{9s}4]$. By Lemma 4 $f_s(2)\ge Q(7,\bar c_1)$; use (7.2).
*Case 2: $\alpha_s<\frac s4$.* Let $a=\alpha_{2s/3}\le\frac s6$, $\mathcal R=(-\frac s6,-a)+B_{s/2}$, $\mathcal R'=(\frac s6,-a)+B_{s/2}$. Both contain $B_{s/3}$. The right side of $\mathcal R$ and of $B_{s/3}$ lie on $x_1=\frac s3$, the left sides of $\mathcal R'$ and of $B_{s/3}$ on $x_1=-\frac s3$. Let $E$ be the event of a crossing in $\mathcal R$ from its left side to $\{\frac s3\}\times[-a,a]$, and $E'$ the event of a crossing in $\mathcal R'$ from $\{-\frac s3\}\times[-a,a]$ to its right side. As $\alpha_s\le2a\le\frac s2$,
(P2) gives $\mathbb P(E)=\mathbb P(E')=\mathbb P(\mathcal H_s(0,2a))\ge\frac18$. By (P1) $\mathbb P(\mathcal X_{2s/3}(a))\ge \bar c_1$. On $\mathcal X_{2s/3}(a)$ the path $\gamma_1\subset B_{s/3}\subset\mathcal R$ joins $\{\frac s3\}\times[-\frac s3,-a]$ to $\{\frac s3\}\times[a,\frac s3]$ and separates $\{\frac s3\}\times[-a,a]$ from the left side of $\mathcal R$; so the path of $E$ meets $\gamma_1$, and the path of $E'$ meets $\gamma_{-1}$. So the three events give a crossing of
$\mathcal R\cup\mathcal R'$, a rectangle of width $\frac{4s}3$ and height $s$. Hence $f_s(\frac43)\ge Q(3,\bar c_1)\ge Q(7,\bar c_1)$ (note $\bar c_1\le\frac1{16}$); use (7.2). $\square$

**Lemma 7.3.** Let $\bar c_3=\Psi(Q(3,\bar c_2))$. If $t\ge4s$, $\mathbb P(\mathcal A_s)\ge \bar c_2$ and $\alpha_t\le s$, then $\mathbb P(\mathcal A_t)\ge \bar c_3$.
*Proof.* If $\alpha_t=\frac t4$, Case 1 above gives $\mathbb P(\mathcal A_t)\ge \bar c_2$. Otherwise by (P2), as $\alpha_t\le s\le\frac t2$, there is with probability $\ge\frac18$ a crossing in $[-t,0]\times[-\frac t2,\frac t2]$ from the left side to $\{0\}\times[0,s]$, and with the same probability a crossing in $[0,t]\times[-\frac t2,\frac t2]$ from $\{0\}\times[0,s]$ to the right side. If also $\mathcal A_s$ holds, both paths meet the closed curve around $B_s$ (they end in $B_s$ and start outside $B_{2s}$), and
$[-t,t]\times[-\frac t2,\frac t2]$ is crossed. So $f_t(2)\ge Q(3,\bar c_2)$ (note $\bar c_3\le\bar c_2\le\frac18$); use (7.2). $\square$

**Mixing.** By (S) the support of $\rho$ has interior points, so $(F(x),\nabla F(x),F(y),\nabla F(y))$ is non-degenerate for $x\ne y$. By Corollary 1.2 of Beliaev–Muirhead–Rivera there are $C_\kappa,s_\kappa$ such that for events $A_1,A_2$ that depend on the topology of $\{F>0\}$ in finite unions $D_1,D_2$ of closed square annuli and squares, with at most $l$ boundary components, contained in $B_u$ and at distance $\ge v\ge s_\kappa$,
$$|\mathbb P(A_1\cap A_2)-\mathbb P(A_1)\mathbb P(A_2)|\le C_\kappa l^2u^4\sup_{|x|\ge v}|\kappa(x)|\le C_\kappa l^2u^4v^{-\beta}.\tag{7.3}$$
(Their bound is $c\,|\mathcal F_1||\mathcal F_2|\max\int_{F_1\times F_2}|\kappa(x-y)|$ over pairs of strata, where $|\mathcal F_i|\le Cl$ is the number of strata of $D_i$; $c$ depends only on derivatives of $\kappa$ at $0$. Their hypothesis $\sup_{D_1\times D_2}|\partial^\alpha\kappa|<c'$, $|\alpha|\le2$, holds for $v\ge s_\kappa$.) No sign condition on $\kappa$ is required there.

**Lemma 7.4.** There are $C_1\ge4$ (depending on $\theta$) and $s_0=s_0(\kappa)$ such that, if $s\ge s_0$ and $\mathbb P(\mathcal A_s)\ge \bar c_2$, then $\alpha_{s'}\ge s$ for some $s'\in[4s,C_1s]$.
*Proof.* Let $J$ be such that $(1-\bar c_3)^J\le\frac1{32}$ and $C_1=4\cdot5^J$, $T=C_1s$. Suppose $\alpha_t<s$ for all $t\in[4s,C_1s]$. By Lemma 7.3 $\mathbb P(\mathcal A_{5^is})\ge \bar c_3$ for $1\le i\le J$. The annuli $A_{5^is}$, $1\le i\le J$, are contained in $B_{T/2}$ and have mutual distances $\ge s$. So by (7.3), applied $J$ times, the probability that none of the events $\mathcal A_{5^is}$ occurs is at most $\frac1{32}+C_{\kappa,J}s^{4-\beta}<\frac18$ for $s\ge s_0$.
On the other hand, by (P2) at the scale $T$ ($\alpha_T<s\le\frac T4$), with probability $\ge\frac18$ there is a crossing $\pi$ in $[-T,0]\times[-\frac T2,\frac T2]$ from the left side to $\{0\}\times[0,s]$ but no crossing there from the left side to $\{0\}\times[s,\frac T2]$. This excludes all $\mathcal A_{5^is}$: a closed curve in $A_{5^is}$ around $B_{5^is}$ contains an arc in $\{x_1\le0\}$ that joins $\{0\}\times[5^is,2\cdot5^is]$ to $\{0\}\times[-2\cdot5^is,-5^is]$ and separates
$\{0\}\times[0,s]$ from the left side; $\pi$ meets it, and so the left side is joined to $\{0\}\times[5^is,2\cdot5^is]\subset\{0\}\times[s,\frac T2]$. So $\frac18\le\mathbb P(\text{no }\mathcal A_{5^is})<\frac18$, a contradiction. $\square$

**Lemma 7.5.** There are $C_3$ (depending on $\theta$) and a sequence $s_1<s_2<\dots$, $s_1=s_1(\kappa)$, with $4s_i\le s_{i+1}\le C_3s_i$ and $\mathbb P(\mathcal A_{s_i})\ge \bar c_2$.
*Proof.* If $\alpha_s>2\alpha_{2s/3}$ for all $s\ge s_0$, then $\alpha_{(3/2)^ks}\ge2^{k-1}\alpha_{3s/2}>0$ for fixed $s\geq s_0$ and all $k\ge1$, which contradicts $\alpha_u\le\frac u4$. So there is $s_1\ge s_0$ with $\alpha_{s_1}\le2\alpha_{2s_1/3}$, and $\mathbb P(\mathcal A_{s_1})\ge \bar c_2$ by Lemma 7.2. Given $s_i\geq s_0$ with $\mathbb P(\mathcal A_{s_i})\ge \bar c_2$, Lemma 7.4 gives $s'\in[4s_i,C_1s_i]$ with $\alpha_{s'}\ge s_i\ge s'/C_1$. If $\alpha_u>2\alpha_{2u/3}$ for $u=(\frac32)^js'$,
$1\le j\le k$, then $2^ks'/C_1\le\alpha_{(3/2)^ks'}\le\frac14(\frac32)^ks'$, so $(\frac43)^k\le C_1/4$. So there are $k_0=k_0(\theta)$ and $j\le k_0$ such that $s_{i+1}=(\frac32)^js'$ satisfies $\alpha_{s_{i+1}}\le2\alpha_{2s_{i+1}/3}$. Then $\mathbb P(\mathcal A_{s_{i+1}})\ge \bar c_2$ and $4s_i\le s_{i+1}\le(\frac32)^{k_0}C_1s_i$. $\square$

*Proof of (a).* Let $\varrho>0$, let $s$ be large and let $s'=s_i$ be the largest element of the sequence with $s_i\le\frac s4$; so $s'\ge\frac s{4C_3}$. For $j=0,1,\dots,K$ let $z_j=(js',\frac s2)$, where $K$ is the least integer with $Ks'\ge\varrho s$; $K\le4C_3\varrho+1$. Let $\mathcal A_{s'}(z_j)$ be the translate of $\mathcal A_{s'}$; its closed curve $\gamma_j$ lies in $z_j+B_{2s'}\subset\mathbb R\times[0,s]$ and surrounds $z_j+B_{s'}$. Consecutive curves $\gamma_j,\gamma_{j+1}$ meet:
their interiors have common points; and $\gamma_j$ is not in the interior of $\gamma_{j+1}$, because it contains points with first coordinate $\leq js'-s'$, while $\gamma_{j+1}\subset z_{j+1}+B_{2s'}$ has first coordinates $\ge js'-s'$; in the same way $\gamma_{j+1}$ is not in the interior of $\gamma_j$. So if all $\mathcal A_{s'}(z_j)$ occur, $[0,\varrho s]\times[0,s]$ is crossed from left to right. By Lemma 4, $f_s(\varrho)\ge Q(K+1,\bar c_2)=:c_*(\varrho)$, which depends on $\varrho$ and $\theta$ only.
By duality and the symmetries $1-f_s(\varrho)=f_{\varrho s}(\frac1\varrho)\ge c_*(\frac1\varrho)$. $\square$

*Proof of (b).* Let $\mathcal A^-_s$ be the event $\mathcal A_s$ for $-F$; $\mathbb P(\mathcal A^-_{s_i})=\mathbb P(\mathcal A_{s_i})\ge \bar c_2$. Let $R\geq R_0$, and let $i$ run through the indices with $R^{1/2}\le s_i\le\frac R8$; there are at least $c\log R$ of them. If the component of $\{F>0\}$ that contains $0$ has diameter $>R$, it leaves $B_{R/4}$ (as $\operatorname{diam}B_{R/4}<R$), and then no $\mathcal A^-_{s_i}$ occurs. Order the indices increasingly. $A_{s_i}$ is at distance $\ge s_i-2s_{i-1}\ge\frac{s_i}2$ from $B_{2s_{i-1}}$,
which contains the annuli with smaller indices. So by (7.3), applied successively,
$$\mathbb P\Bigl(\bigcap_i(\mathcal A_{s_i}^-)^c\Bigr)\le(1-\bar c_2)^{c\log R}+\sum_iC_\kappa(\log R)^2s_i^{4-\beta}\le C'R^{-c'}.$$
By symmetry the same holds for $\{F<0\}$. Finally $\operatorname{vol}(G_0)\le\pi\operatorname{diam}(G_0)^2$. $\square$

## 8. What this gives for the question, and what stays open

*Part (a), $m=2$.* Known before: nonnegative covariances (Alexander 1996) and additive fields (Muirhead 2022; their covariance does not tend to $0$ along the axes). The case of a covariance that changes sign and tends to $0$ was open. Theorem 1 gives a positive answer whenever the spectral measure is comparable to that of a nonnegative covariance. In particular the answer is positive for *all* fields whose spectral density is comparable to
$(1+|\omega|^2)^{-N}$, $N>5$; Alexander's conjecture that no stationary Gaussian field on $\mathbb R^2$ is treelike (his Conjecture 3.11) is therefore true in this class.
*Part (b), $m=2$.* Theorem 3 gives polynomial upper bounds for the tail, and the box-crossing property, for fields with the symmetries of the square and decay $|x|^{-\beta}$, $\beta>4$, without any sign condition on the covariance.
*Why the plane wave is not covered.* If $\kappa_0\ge0$, $\kappa_0(0)>0$, then $\rho_0(\{|\omega|<\epsilon\})\ge c\,\epsilon^2$ for small $\epsilon$ (test $\kappa_0$ against $\epsilon^2\psi(\epsilon x)$ with $\psi\ge0$, $\psi(0)>0$, $\hat\psi\ge0$ supported in the unit disc). So $\rho$ must have mass near $0$. Severo's uniqueness theorem has the same restriction. But every smooth random wave with frequencies in an annulus becomes admissible after adding an arbitrarily small independent
Matérn field (Corollary 2(ii)); the constants deteriorate as $\varepsilon\to0$.
*Why some form of association is needed.* Stationarity, ergodicity, uniform finite energy and uniqueness of the unbounded components do not exclude coexistence of $N_+=N_-=1$: see the percolation process of Häggström and Mester (2009). Klausen and Kravitz (2026) ask whether finite-range dependence and finite energy are sufficient on $\mathbb Z^2$; this is open. In half-planes, and for fields with a rotation symmetry in the plane cut along a ray, no association is needed; see the companion targets `nodal-half-plane` and `nodal-slit-plane` (the latter covers the random plane wave).
*Smallest missing steps.* (1) Fields with no spectral mass near $0$: a substitute for positive association that does not use a level shift. (2) Densities with jumps, e.g. uniform on a disc. (3) Theorem 3 without the symmetries of the square.

## 9. Literature

Read: F. Severo, *Uniqueness of unbounded component for level sets of smooth Gaussian fields*, IMRN 2024, no. 11, 9002–9009, DOI 10.1093/imrn/rnad262 (hypotheses and proof; $\kappa\ge0$ is not assumed; the introduction says that boundedness at level $0$ "has only been proved for positively correlated fields"); V. Tassion, *Crossing probabilities for Voronoi percolation*, Ann. Probab. 44 (2016), 3385–3398, arXiv:1410.6773 (Sections 1–3); D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for
topological events of smooth Gaussian fields*, Ann. Probab. 48 (2020), 2845–2893, DOI 10.1214/20-AOP1438 (Corollaries 1.1, 1.2); V. Beffara, D. Gayet, *Percolation without FKG*, arXiv:1710.10644, version 3 (25 June 2026), introduction and Section 1; S. Muirhead, A. Rivera, H. Vanneuville, *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023) (introduction and Section 4; at level $0$ they exclude only unbounded components that meet the boundary of a half-plane or quarter-plane, for fields with the symmetries of the square); D. Vernotte, *Fractal behavior for nodal lines of smooth planar Gaussian fields at criticality*, arXiv:2410.01453 (statements; lower bounds for the length of crossings without positivity, nothing on boundedness); F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (lattice percolation in half-planes, no Gaussian fields); O. Häggström, P. Mester, *Some two-dimensional finite energy percolation processes*, Electron. Commun. Probab. 14 (2009), arXiv:1011.2872 (abstract). Quoted from memory, not reopened: C. Borell, *Positivity improving
operators and hypercontractivity*, Math. Z. 180 (1982), 225–234, DOI 10.1007/BF01318906 (reverse hypercontractivity); E. Mossel, R. O'Donnell, O. Regev, J. Steif, B. Sudakov, *Non-interactive correlation distillation, inhomogeneous Markov chains, and the use of the reverse Bonami–Beckner inequality*, Israel J. Math. 154 (2006), 299–336, DOI 10.1007/BF02773611 (the consequence for two correlated Gaussian vectors); L. D. Pitt, Ann. Probab. 10 (1982), 496–499.
**Correction to the literature.** Muirhead 2022 quotes Beffara–Gayet for a perturbative class of lattice Gaussian fields without positive correlations. In version 3 the authors write that the previous version was "crucially flawed"; the theorem now concerns the Ising model at high temperature and similar lattice models with a domain Markov property, the Gaussian application has been removed, and level lines of smooth Gaussian fields are mentioned as a natural direction which is "beyond what we were able to do".
Searched (22 December 2026): arXiv percolation AND "without FKG" (2), "maximal correlation" AND percolation (1, irrelevant), "box-crossing" AND Gaussian (2), "Gaussian field" AND bounded AND "nodal domains" (2), "planar percolation" (14), "reverse hypercontractivity" (30, none on percolation or random fields), "without FKG" (4); three web searches on box-crossing estimates without positive association and on approximate positive association. Nothing similar to Lemma 4, Theorem 1 or Theorem 3.

- Theorem 1, Corollary 2, Theorem 3, and Lemma 4 as a substitute for the FKG inequality: **NEW AS FAR AS WE CAN TELL.**
- Credit: Zhang's four-arm argument; Alexander's theorem for $\rho=\rho_0$; Severo's uniqueness theorem; Tassion's scale argument; Borell's inequality; Pitt's theorem.

**Remark (lattices).** The proof of Theorem 1 also works for site percolation $\{X_v>0\}$ on the triangular lattice, $X$ a stationary Gaussian field on the lattice whose spectral density is bounded above and below by positive constants: take for $F_1$ a small multiple of white noise. Uniqueness is then the theorem of Burton and Keane. In Step 3 the function $p$ has jumps, but by Lemma 4 adding one site to an arc $I$ changes $p(I)>\frac18$ to a number $\ge\eta(2,\frac18,\theta)$, so the arcs can be chosen with $p(I_j)\in[\eta(2,\frac18,\theta),\frac18]$.

## 10. Steps an auditor should attack hardest

1. Lemma 3.2: the hypotheses and the exponents in Borell's inequality ($q=a'<0<a<1$), the tensorization with one common exponent, and the approximation of infinite-dimensional events.
2. Lemma 3.1 for events that depend on infinitely many coordinates, for the field $F_1$ plus a fixed function.
3. The deduction of Lemma 4: $\Phi\in\sigma(F_2)$ and $E_{j+1}\in\sigma(F)$, not in $\sigma(F_1)$.
4. Section 5, Step 3: the case distinction, and that $\eta(4,\frac18,\theta)$ does not depend on $n$.
5. Lemma 4.1 (planar topology) and the use of Severo's theorem for $\{F>0\}$ instead of $\{F\ge0\}$.
6. Section 7: every application of Lemma 4 concerns events of the same monotonicity, boundedly many, with lower bounds independent of the scale; (7.3) is used for boundedly many annuli in Lemma 7.4 and with the factor $(\log R)^2$ at the end; the geometry of Lemma 7.2.
7. Whether the result contradicts any known or expected behaviour. (We found no contradiction: for these fields the spectral density is positive near $0$ and no treelike example is known.)

## 11. Proposed text for the sheet

```latex
\begin{quote}
\textbf{Partial result: a positive answer to (a) for $m=2$ without positive correlations.}

Let $F$ be a centred stationary Gaussian field on $\R^2$ with covariance $k$ and spectral measure $\rho$. Assume $\int|\lambda|^8d\rho<\infty$, that $\rho$ has no atoms, and that $\rho$ has a density bounded below by a positive constant near $0$. Assume further that
\[
c_1\rho_0\le\rho\le c_2\rho_0\qquad(0<c_1\le c_2<\infty)
\]
for some measure $\rho_0$ whose Fourier transform is nonnegative on $\R^2$.
\begin{itemize}
\item[(3)] Almost surely all nodal domains and all level lines of $F$ are bounded. In particular $\P\{\operatorname{vol}(G_0)<\infty\}=1$. No sign condition on $k$, no symmetry and no decay rate is assumed. For instance, the statement holds for every $\rho$ with a density between $c(1+|\lambda|^2)^{-N}$ and $C(1+|\lambda|^2)^{-N}$, $N>5$, for $k(x)=(b-|x|^2)e^{-|x|^2/2}$ with any $b>2$, and for $h+\varepsilon M$, where $h$ has any
bounded, compactly supported spectral density, $M$ is an independent field with spectral density $(1+|\lambda|^2)^{-6}$ and $\varepsilon>0$ is arbitrary.
\item[(4)] If moreover the law of $F$ is invariant under the symmetries of the square, $k$ and its derivatives of order $\le2$ tend to $0$, and $|k(x)|\le C|x|^{-\beta}$ with $\beta>4$, then the box-crossing property holds at level $0$, and $\P\{\operatorname{diam}(G_0)>R\}\le C'R^{-c'}$, $\P\{\operatorname{vol}(G_0)>t\}\le C't^{-c'/2}$. This applies to $k(x)=(b-|x|^2)e^{-|x|^2/2}$, $b>2$.
\end{itemize}
For $\rho=\rho_0$, (3) is Alexander's theorem. The random plane wave is not covered: a nonnegative covariance has spectral mass near $0$.
\end{quote}

\noindent\emph{Proof in brief.} Write $F=F_1+F_2$ with independent $F_1,F_2$ and spectral measures $c_1\rho_0$ and $\rho-c_1\rho_0\le(1-c_1/c_2)\rho$.
\begin{itemize}
\item \emph{Conditional positive association.} Given $F_2$, $F$ is a positively correlated field plus a fixed function, so by Pitt's theorem the FKG inequality holds for the conditional law.
\item \emph{Reverse hypercontractivity.} The correlation between linear functionals of $F$ and of $F_2$ is at most $r=(1-c_1/c_2)^{1/2}<1$. By Borell's inequality $\P(A\cap\Phi)\ge(\P(A)\P(\Phi))^{1/(1-r)}$ for all events $A$ of $F$ and $\Phi$ of $F_2$. So the conditional probability of $A$ given $F_2$ cannot be small on a set of positive probability. It follows that $k$ increasing events of probability $\ge q$ occur together with probability
$\ge\eta(k,q,c_1/c_2)>0$, at every scale.
\item \emph{(3).} Zhang's four-arm argument needs only this. The four arcs of a large circle are chosen by continuity, so no symmetry is used. Uniqueness of the unbounded components holds without positive correlations by a theorem of Severo \cite{Sev24}.
\item \emph{(4).} Tassion's box-crossing argument glues boundedly many events of probability bounded below on every scale; distant regions are asymptotically independent by \cite{BMR20}.
\end{itemize}

\noindent\emph{Novelty and credit.} These seem to be the first smooth fields with a sign-changing covariance that tends to $0$ for which the nodal domains are known to be bounded. In the revised version (June 2026) of \cite{BG26}, Beffara and Gayet prove box-crossing estimates for the high-temperature Ising model without positive association, withdraw an earlier claim on lattice
Gaussian fields, and describe level lines of smooth Gaussian fields as beyond their method. The ingredients (Pitt, Borell, Zhang, Tassion, Severo) are known; the substitute for the FKG inequality is new as far as we can tell.
```

Bibliography entries to add: `Sev24`, `BMR20` (data above); `BG26`: V. Beffara, D. Gayet, *Percolation without FKG*, arXiv:1710.10644, version 3 (June 2026); `Tas16`: V. Tassion, *Crossing probabilities for Voronoi percolation*, Ann. Probab. **44** (2016), no. 5, 3385–3398, DOI 10.1214/15-AOP1052; `Pit82`: L. D. Pitt, *Positively correlated normal variables are associated*, Ann. Probab. **10** (1982), no. 2, 496–499, DOI 10.1214/aop/1176993872;
`Bor82`: C. Borell, *Positivity improving operators and hypercontractivity*, Math. Z. **180** (1982), 225–234, DOI 10.1007/BF01318906.

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was 3cc904b001394ff25992f1b01e3b2ee3). Items 1–7 are the fixes F1–F7 of `audit_hostile_A.md`, Section 8; item 8 is the wish of `blind_reconstruction_A.md`, Section 7.1; items 9 and 10 come from the third reading. They concern credit, wording and precision; no proof changes. Section 11 is superseded by the sheet N093.

1. (F1, credit; header, Sections 8, 9, 11) V. Beffara and D. Gayet (arXiv:1710.10644, version 3, "Related works") report an unpublished result of H. Vanneuville (2024): a lower bound for the crossing probabilities of rectangles at all scales for the sign of a Gaussian field that need not be positively associated, under decay conditions that depend on the shape of the rectangle. It may overlap with Theorem 3(a) and has to be named. "These seem to be the first smooth planar fields ..." should read "we know of no earlier proof for smooth planar fields ...". For nonnegative covariances the box-crossing property under the same condition $\beta>4$ is Theorem 1.1 of A. Rivera, H. Vanneuville, *Quasi-independence for nodal lines*, Ann. Inst. Henri Poincaré Probab. Stat. 55 (2019), 1679–1711.
2. (F2, end of Section 1) "Together with Proposition B ... polynomial bounds on both sides" is not correct as it stands. The bound $1/(4R)$ concerns *some* nodal domain that meets the unit disc, not $G_0$.
3. (F3, Section 5) Severo's assumption III (a uniformly positive density near $0$) is used only in his Lemma 2.5, and there $\rho\ge c\,d\omega$ near $0$ is sufficient: Lebesgue measure on $\{|\omega|<\delta\}$ equals $w\rho$ with $0\le w\le1/c$. The sheet assumes a density near $0$.
4. (F4, Section 11, "Reverse hypercontractivity") The sentence "So the conditional probability of $A$ given $F_2$ cannot be small on a set of positive probability" is false; it can be small on a set of small probability. Correct: on every event of $F_2$ whose probability is bounded below, the conditional probability of $A$ given $F_2$ is bounded below on average.
5. (F5, header, Section 11) The case $\rho=\rho_0$ is Alexander's theorem only if also $\kappa\to0$ (his Theorem 3.4 assumes it).
6. (F6, Section 8) The fields with (S) and (C) satisfy $(\rho1)$–$(\rho4)$ of the source; $(\rho4)$ holds because $0\in\operatorname{spt}\rho$ (Appendix C.2 there). So the results concern the class of the question.
7. (F7, Section 9) The inequality (3.2) is contained in Theorem 1(ii) of W.-K. Chen, N. Dafnis, G. Paouris, *Improved Hölder and reverse Hölder inequalities for Gaussian random vectors*, Adv. Math. 280 (2015), 643–689, arXiv:1306.2410. The title of Mossel et al. ends with "... and the reverse Bonami–Beckner inequality".
8. (last sentence of Theorem 3) It applies to $\kappa(x)=(b-|x|^2)e^{-|x|^2/2}$, $b>2$, but not to all densities of the second sentence of Corollary 2(iii): these need not have the symmetries, and a jump of the density gives a covariance that decays only like $|x|^{-3/2}$. They are covered if they satisfy the symmetry and decay conditions of Theorem 3. *Dependence of the constants:* $c(\varrho)$ depends only on $\varrho$ and $c_2/c_1$; $c'$ depends only on $\beta$ and $c_2/c_1$; $C'$ and the range of $s$ depend on the law of $F$.
9. (Section 8, "Densities with jumps") Not all jumps are excluded: the density $(1+|\omega|^2)^ke^{-|\omega|^2/2}(1+\frac12\mathbf 1_{\{|\omega|<1\}})$ has a jump and is covered by Corollary 2(iii). Excluded are bounded densities that jump to $0$ at the boundary of their support, as said correctly at the end of Section 6.
10. (Lemma 4, stronger form) The blind reconstruction proves $\mathbb P(E_1\cap\dots\cap E_k)\ge\prod_i\mathbb P(E_i)^{c_2/c_1}$ for increasing events. The recursion in Section 3 is not needed. A short proof (Pitt's theorem and Theorem 1(ii) of Chen–Dafnis–Paouris for $k$ vectors) is on the sheet.

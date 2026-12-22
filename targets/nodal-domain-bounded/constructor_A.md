Curated by Paata Ivanisvili

# N093. Bounded nodal domains and polynomial tails without positive correlations: fields spectrally close to a nonnegative covariance

Problem: N093 (Nazarov–Sodin 2016, Section 1.1.3), parts (a) and (b), $m=2$. Target `nodal-domain-bounded`. Constructor A. Started 00:15 PT, 22 December 2026.

**Status: PROVED (partial answer: a class of planar fields).** For planar Gaussian fields whose spectral measure $\rho$ dominates, up to a factor $\theta>\frac89$, the spectral measure of a pointwise nonnegative covariance, all nodal domains are bounded almost surely. The class contains isotropic real analytic fields with covariances
that change sign and decay like $e^{-|x|^2/4}$. These seem to be the first smooth fields with a sign-changing covariance that tends to $0$ for which part (a) of the question is answered (positively). If $\theta$ is larger than an absolute constant $\theta_0<1$, the field has the symmetries of the square and $\kappa=O(|x|^{-\beta})$, $\beta>4$, then
$\operatorname{diam}(G_0)$ and $\operatorname{vol}(G_0)$ have polynomial tails.
**Not claimed:** the random plane wave (no part of its spectral measure belongs to a nonnegative covariance); any $\theta\le\frac89$; a value of $\theta_0$; exponents.

---

## 1. Claims

$F$ is a real centred stationary Gaussian field on $\mathbb R^2$, $\kappa(x-y)=\mathbb E F(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$, $\rho$ finite and symmetric; $G_0$ is the component of $\mathbb R^2\setminus Z(F)$ that contains $0$.

**Definition.** Let $0<\theta\le1$. $\kappa$ is *$\theta$-close to a nonnegative covariance* if there is a symmetric Borel measure $\rho_1$ with $\theta\rho\le\rho_1\le\rho$ and $\kappa_1(x):=\int e^{i\langle x,\omega\rangle}d\rho_1(\omega)\ge0$ for all $x\in\mathbb R^2$.

**(S)** $\int|\omega|^8d\rho<\infty$; $\rho$ has no atoms; $\rho\ge c\,d\omega$ on $\{|\omega|<\delta\}$ for some $c,\delta>0$.

> **Theorem 1.** Assume (S) and that $\kappa$ is $\theta$-close to a nonnegative covariance with $\theta>\frac89$. Then almost surely all components of $\mathbb R^2\setminus Z(F)$ are bounded. In particular $\mathbb P\{\operatorname{vol}(G_0)<\infty\}=1$. Moreover, almost surely all components of all level sets $\{F=a\}$, $a\in\mathbb R$, are bounded.

> **Corollary 2.** (i) Let $\kappa_0\ge0$ be a covariance with spectral measure $\rho_0$, and let $(1-a)\rho_0\le\rho\le(1+b)\rho_0$ with $a<1$, $\frac{1-a}{1+b}>\frac89$, and let $\rho$ satisfy (S). Then the conclusion of Theorem 1 holds for $F$.
> (ii) $\kappa(x)=\frac{13}{12}e^{-|x|^2/2}-\frac1{12}e^{-(|x|^2+16)/2}I_0(4|x|)$ is an isotropic covariance with $\kappa(x)<0$ for $|x|=4$ and $\kappa(x)=O(e^{-|x|^2/4})$, and the conclusion of Theorem 1 holds for the corresponding (real analytic) field.

> **Theorem 3.** There is an absolute constant $\theta_0<1$ with the following property. Assume (S), $\kappa$ is $\theta_0$-close to a nonnegative covariance, the law of $F$ is invariant under $(x_1,x_2)\mapsto(-x_1,x_2)$ and $(x_1,x_2)\mapsto(x_2,x_1)$, $\partial^\alpha\kappa(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le2$, and
> $|\kappa(x)|\le C|x|^{-\beta}$, $|x|\ge1$, with $\beta>4$. Then there are $c'>0$, $C'<\infty$ with $\mathbb P\{\operatorname{diam}(G_0)>R\}\le C'R^{-c'}$ and $\mathbb P\{\operatorname{vol}(G_0)>t\}\le C't^{-c'/2}$, $R,t\ge1$.

> **Lemma 4 (approximate positive association, uniform in the scale).** If $\kappa$ is $\theta$-close to a nonnegative covariance and $A,B$ are increasing events of $F$ (see Section 3), then
> $\mathbb P(A\cap B)\ge\mathbb P(A)\mathbb P(B)-(1-\theta)[\mathbb P(A)\mathbb P(A^c)\mathbb P(B)\mathbb P(B^c)]^{1/2}$.

Together with Proposition B of `nodal-domain-tail` (for every planar field the unit disc meets a nodal domain of diameter $\ge R$ with probability $\ge1/(4R)$) Theorem 3 gives polynomial bounds on both sides for these fields.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Lemma 4 and Lemma 3.3 | [proved], Section 3 |
| Theorem 1 | [proved], Sections 4–5; uses two published theorems (Pitt 1982; Severo 2024, Theorem 1.1) |
| Corollary 2 | [proved], Section 6 |
| Theorem 3 | [proved], Section 7; uses in addition Beliaev–Muirhead–Rivera 2020, Corollary 1.2; the scale argument is Tassion's |
| random plane wave | not covered |

## 3. Approximate positive association

Let $\kappa$ be $\theta$-close to a nonnegative covariance, $\rho_1$ as in the definition, $\rho_2=\rho-\rho_1$, so $0\le\rho_2\le(1-\theta)\rho$. Let $F_1,F_2$ be independent centred stationary Gaussian fields with spectral measures $\rho_1,\rho_2$. They have continuous versions (moments of $\rho$), and $F_1+F_2$ has the law of $F$. So we may assume
$$F=F_1+F_2,\qquad\kappa_1=\operatorname{Cov}(F_1)\ge0 .$$
Write $r^2:=1-\theta$.

*Increasing events.* For a compact set $K$ let $\{F>0\text{ on }K\}$ be the basic events. An event is increasing if it can be obtained from basic events by countable unions and countable intersections. For instance, for a compact set $D$ and closed sets $K,K'\subset D$, the event that a component of $\{F>0\}\cap D$ meets $K$ and $K'$ is, up to a null set, a countable union of basic events (cover a path by finitely many rational discs),
if $D,K,K'$ are discs, annuli, polygons or arcs. An event is decreasing if its complement is increasing. By Pitt's theorem the FKG inequality holds for the field $F_1$: $\{F_1+\varphi>0\text{ on }K\}=\bigcup_m\bigcap_M\{F_1(x_j)+\varphi(x_j)\ge\frac1m,\ j\le M\}$ for a dense sequence $(x_j)$ in $K$, finite-dimensional
marginals of $F_1$ are positively associated, and the inequality is preserved by monotone limits (the monotone class generated by the lattice of increasing cylinder events is closed under countable unions and intersections). (We only need events of this kind for $F_1+\varphi$, $\varphi$ a fixed continuous function.)

**Lemma 3.1 (conditional FKG).** Let $E_1,\dots,E_k$ be increasing events of $F$ (or all decreasing). Then almost surely $\mathbb P(E_1\cap\dots\cap E_k\mid F_2)\ge\prod_i\mathbb P(E_i\mid F_2)$.
*Proof.* Given $F_2=\varphi$, $F$ has the law of $F_1+\varphi$, and $\{F_1+\varphi\in E_i\}$ is an increasing event of $F_1$. $\square$

**Lemma 3.2 (maximal correlation).** For every event $A\in\sigma(F)$: $\operatorname{Var}\mathbb P(A\mid F_2)\le r^2\,\mathbb P(A)\mathbb P(A^c)$.
*Proof.* Let $\mathcal H$ be the closed linear span of $\{F(x)\}$ in $L^2$. For $\xi=\sum c_jF(x_j)$ put $h=\sum c_je^{i\langle x_j,\cdot\rangle}$. Then $\mathbb E[\xi|F_2]=\sum c_jF_2(x_j)$ and $\mathbb E\,\mathbb E[\xi|F_2]^2=\int|h|^2d\rho_2\le r^2\int|h|^2d\rho=r^2\mathbb E\xi^2$. So $T\xi=\mathbb E[\xi|F_2]$ is an operator of norm $\le r$ on $\mathcal H$, and $\xi-T\xi$ is independent of $F_2$.
Hence $\mathbb E[:\!\xi_1\cdots\xi_q\!:|F_2]=\,:\!T\xi_1\cdots T\xi_q\!:$ for Wick products. So conditioning on $F_2$ maps the $q$-th Wiener chaos over $\mathcal H$ into the $q$-th chaos with norm $\le r^q$. For $X=\mathbf 1_A=\sum_qX_q$: $\operatorname{Var}\mathbb E[X|F_2]\le\sum_{q\ge1}r^{2q}\mathbb EX_q^2\le r^2\operatorname{Var}X$. $\square$ (This is the classical theorem of Gebelein and of Kolmogorov and Rozanov.)

**Proof of Lemma 4.** $\mathbb P(A\cap B)=\mathbb E\,\mathbb P(A\cap B|F_2)\ge\mathbb E[\mathbb P(A|F_2)\mathbb P(B|F_2)]=\mathbb P(A)\mathbb P(B)+\operatorname{Cov}(\mathbb P(A|F_2),\mathbb P(B|F_2))$; use Lemma 3.2 and the Cauchy–Schwarz inequality. $\square$

**Lemma 3.3.** Let $E_1,\dots,E_k$ be increasing events (or all decreasing) with $\mathbb P(E_i)\ge q>0$ and suppose $r^2\le q/(8k)$. Then $\mathbb P(E_1\cap\dots\cap E_k)\ge Q(k,q):=\frac12(q/2)^k$.
*Proof.* Let $X_i=\mathbb P(E_i|F_2)$, $p_i=\mathbb EX_i\ge q$. By Chebyshev and Lemma 3.2 $\mathbb P(X_i<p_i/2)\le4r^2p_i/p_i^2\le4r^2/q$. So with probability $\ge1-4kr^2/q\ge\frac12$ all $X_i\ge q/2$. By Lemma 3.1 $\mathbb P(\bigcap E_i)\ge\mathbb E\prod X_i\ge\frac12(q/2)^k$. $\square$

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

By (S) $F$ is ergodic, and the numbers $N_\pm$ of unbounded components of $\{\pm F>0\}$ are a.s. constant; they are equal because $F\sim-F$. By Severo's theorem (hypotheses: $\kappa\in C^8$; $(F(0),\nabla F(0))$ non-degenerate; $\rho$ has a uniformly positive density near $0$; $F$ centred, stationary, ergodic, continuous) $\{F\ge0\}$ has at most one unbounded component a.s. As $\nabla F\neq 0$ on $Z(F)$, the components of $\{F\ge0\}$ are the closures of
those of $\{F>0\}$ (distinct components of $\{F>0\}$ have disjoint closures), so $N_+=N_-\le1$. Suppose, for a contradiction, that $N_+=N_-=1$.

*Step 1.* $\varepsilon_n:=1-\mathbb P(A^+(S_n))\to0$. Indeed, let $C$ be the unbounded component of $\{F>0\}$. With probability $\to1$ it meets $\operatorname{int}B_n$. Then every component of $C\cap\mathcal E_n$ meets $S_n$; there are finitely many of them, and $C\cap\mathcal E_n$ is unbounded, so one of them is unbounded.

*Step 2.* For angles $a<b\le a+2\pi$ let $I_{a,b}$ be the open arc and $p(a,b)=1-\mathbb P(A^+(I_{a,b}))$. $p$ is non-increasing in $b$. It is continuous in $b$: from the left because $\{F>0\}$ is open; from the right because, if $b_k\downarrow b$ and $A^+(I_{a,b_k})$ holds for all $k$, then one of the finitely many components of $\{F>0\}\cap\mathcal E_n$ that meet $S_n$ is unbounded and meets all $I_{a,b_k}$; so it meets
$I_{a,b}$ or its closure contains the point $b$, and in the latter case $F(b)>0$ (as $F(b)\ne0$ a.s.) and it meets $I_{a,b}$ too. Finally $\lim_{b\downarrow a}p(a,b)\ge\mathbb P(F(a)<0)=\frac12$.

*Step 3.* As $r^2=1-\theta<\frac19$, we can fix $t$ with $\frac{3r^2}{1+3r^2}<t<\frac14$. **Claim:** for all large $n$ there are $0=b_0<b_1<b_2<b_3<b_4=2\pi$ with $p(b_{j-1},b_j)\le t$ for $1\le j\le4$.
Choose $b_1,b_2,b_3$ successively with $p(b_{j-1},b_j)=t$, as long as $p(b_{j-1},2\pi)\le t$ (possible by Step 2). If $p(b_{j-1},2\pi)>t$ for some $j\le3$, stop and put $m=j$, $b_m=2\pi$. If this does not happen, put $m=4$, $b_4=2\pi$. The claim holds unless we are in the following situation: there are $m\le4$ arcs $I_1,\dots,I_m$ that cover $S_n$ up to finitely many points, with $p_i:=p(I_i)\ge t$ for all $i$.
In this situation let $X_i=\mathbb P(A^+(I_i)^c|F_2)$; $\mathbb EX_i=p_i$, $\operatorname{Var}X_i\le r^2p_i(1-p_i)$ by Lemma 3.2. An unbounded component that meets $S_n$ in an open set meets some $I_i$, so by Lemma 3.1, for decreasing events,
$$\varepsilon_n=\mathbb P\Bigl(\bigcap_iA^+(I_i)^c\Bigr)\ge\mathbb E\prod_iX_i .$$
Let $0<\delta<t$. Then $\mathbb P(X_i>\delta\ \forall i)\le\delta^{-4}\varepsilon_n$, so $1\le\delta^{-4}\varepsilon_n+\sum_i\mathbb P(X_i\le\delta)$, and by Cantelli's inequality
$$\mathbb P(X_i\le\delta)\le\frac{r^2p_i(1-p_i)}{r^2p_i(1-p_i)+(p_i-\delta)^2}\le\frac{r^2t(1-t)}{r^2t(1-t)+(t-\delta)^2},$$
since $p\mapsto(p-\delta)^2/(p(1-p))$ is increasing on $(\delta,1)$. If the situation occurred for infinitely many $n$, then letting $n\to\infty$ and $\delta\to0$ we would get $1\le4\frac{r^2(1-t)}{r^2(1-t)+t}$, i.e. $t\le3r^2(1-t)$, i.e. $t\le\frac{3r^2}{1+3r^2}$, a contradiction. This proves the claim.

*Step 4.* Let $n$ be large and $I_1,\dots,I_4$ the arcs of the claim. By the symmetry $F\sim-F$ also $\mathbb P(A^-(I_j)^c)=p(I_j)\le t$. So $\mathbb P(A^+(I_1)\cap A^-(I_2)\cap A^+(I_3)\cap A^-(I_4))\ge1-4t>0$. By Lemma 4.1, $N_+\ge2$ or $N_-\ge2$ with positive probability, a contradiction. So $N_+=N_-=0$: a.s. all components of $\{F>0\}$ and of $\{F<0\}$ are bounded.

*Level sets.* On this event, for $a>0$ every component of $\{F=a\}$ lies in a component of $\{F>0\}$ and is bounded; the same for $a<0$. For $a=0$: a component of $Z(F)$ is a component of the boundary of a component of $\{F>0\}$ (as $\nabla F\ne0$ on $Z(F)$), which is bounded. $\square$

**Remark 5.1.** For $\theta=1$ this is a proof of Alexander's theorem (under the additional hypotheses (S)). Using the conditional FKG inequality also for the pairs $A^+(I_1),A^+(I_3)$ and $A^-(I_2),A^-(I_4)$ one can lower $\frac89=0.888\ldots$ a little (to about $0.874$ for fields with the symmetries of the square). We do not pursue this. The method cannot give every $\theta>0$: if the influence of $F_2$ is not small, $F_2$ could decide from which direction the
unbounded components arrive.

## 6. Proof of Corollary 2

(i) Put $\rho_1=(1-a)\rho_0$. Then $\kappa_1=(1-a)\kappa_0\ge0$, $\rho_1\le\rho$ and $\rho_1\ge\frac{1-a}{1+b}\rho$.
(ii) Let $\rho_0=\frac1{2\pi}e^{-|\omega|^2/2}d\omega$, so $\kappa_0(x)=e^{-|x|^2/2}$, and $\rho=\bigl(1+\frac1{12}(1-J_0(4|\omega|))\bigr)\rho_0$. The factor $J_0(4|\omega|)$ is the mean of $e^{i\langle4e,\omega\rangle}$ over unit vectors $e$, so the covariance of $\rho$ is
$\frac{13}{12}e^{-|x|^2/2}-\frac1{12}\langle e^{-|x-4e|^2/2}\rangle_e=\frac{13}{12}e^{-|x|^2/2}-\frac1{12}e^{-(|x|^2+16)/2}I_0(4|x|)$. As $-0.403\le J_0\le1$, $\rho_0\le\rho\le(1+\frac{1.403}{12})\rho_0$, and $1/(1+\frac{1.403}{12})>0.895>\frac89$. (S) is clear. At $|x|=4$: $e^{-16}I_0(16)\ge\frac1{\sqrt{32\pi}}>0.099$, so $\kappa\le\frac{13}{12}e^{-8}-\frac{0.099}{12}<0.0004-0.008<0$. Finally $I_0(4|x|)\le e^{4|x|}$ gives
$\kappa=O(e^{-(|x|-4)^2/2})=O(e^{-|x|^2/4})$. $\square$

(The same with $\frac1{12}$ replaced by a smaller $\epsilon$ and $4$ by a larger number gives sign-changing examples for every $\theta<1$, so also for Theorem 3.)

## 7. Proof of Theorem 3

The proof is the box-crossing argument of Tassion (Ann. Probab. 44 (2016), 3385–3398), in which positive association is used finitely many times on each scale, for events whose probabilities have universal lower bounds. Lemma 3.3 replaces it. We give all steps. *Universal constants* $c_1,c_2,\dots$ do not depend on $\kappa$. $\theta_0$ is chosen at the end such that $r^2=1-\theta_0$ satisfies the condition
$r^2\le q/(8k)$ in each of the finitely many applications of Lemma 3.3 below.

*Notation.* In this section $B_s=[-s,s]^2$, $A_{s}=B_{2s}\setminus\operatorname{int}B_s$. A *crossing* is a path in $\{F>0\}$. $f_s(\varrho)$ is the probability of a crossing of $[0,\varrho s]\times[0,s]$ from the left to the right side; by the symmetries the same for all translates, rotations by $\frac\pi2$ and reflections. $\mathcal A_s$ is the event that $\{F>0\}\cap A_s$ contains a closed curve that surrounds $B_s$. By duality, the symmetry under the diagonal reflection and $F\sim-F$,
$$f_s(1)=\tfrac12\qquad(s>0).\tag{7.1}$$

For $-\frac s2\le\alpha\le\beta'\le\frac s2$ let $\mathcal H_s(\alpha,\beta')$ be the event that there is a crossing in $B_{s/2}$ from its left side to $\{\frac s2\}\times[\alpha,\beta']$. For $0\le\alpha\le\frac s2$ let $\mathcal X_s(\alpha)$ be the event that there are a crossing $\gamma_{-1}$ in $B_{s/2}$ from $\{-\frac s2\}\times[-\frac s2,-\alpha]$ to $\{-\frac s2\}\times[\alpha,\frac s2]$, a crossing $\gamma_1$ in $B_{s/2}$ from
$\{\frac s2\}\times[-\frac s2,-\alpha]$ to $\{\frac s2\}\times[\alpha,\frac s2]$, and a crossing in $B_{s/2}$ from $\gamma_{-1}$ to $\gamma_1$.

**Lemma 7.1.** For every $s>0$ there is $\alpha_s\in[0,\frac s4]$ such that (P1) $\mathbb P(\mathcal X_s(\alpha))\ge c_1$ for $0\le\alpha\le\alpha_s$; (P2) if $\alpha_s<\frac s4$, then $\mathbb P(\mathcal H_s(0,\alpha))\ge\frac18+\mathbb P(\mathcal H_s(\alpha,\frac s2))$ for $\alpha_s\le\alpha\le\frac s2$.
*Proof.* $\phi(\alpha)=\mathbb P(\mathcal H_s(0,\alpha))-\mathbb P(\mathcal H_s(\alpha,\frac s2))$ is continuous and non-decreasing on $[0,\frac s2]$, $\phi(0)\le0$, and $\phi(\frac s2)=\mathbb P(\mathcal H_s(0,\frac s2))\ge\frac14$ by (7.1) and reflection. Let $\alpha_s=\min(\frac s4,\inf\{\alpha:\phi(\alpha)\ge\frac18\})$. (P2) is clear. For $\alpha\le\alpha_s$, $\phi(\alpha)\le\frac18$, so
$\frac14\le\mathbb P(\mathcal H_s(0,\frac s2))\le\mathbb P(\mathcal H_s(0,\alpha))+\mathbb P(\mathcal H_s(\alpha,\frac s2))\le\frac18+2\mathbb P(\mathcal H_s(\alpha,\frac s2))$, i.e. $\mathbb P(\mathcal H_s(\alpha,\frac s2))\ge\frac1{16}$. The four images of $\mathcal H_s(\alpha,\frac s2)$ under the reflections in the axes, and a crossing of $B_{s/2}$ from the bottom to the top, together imply $\mathcal X_s(\alpha)$. Lemma 3.3 gives (P1) with $c_1=Q(5,\frac1{16})$. $\square$

**(7.2)** There is a universal function $\Psi$ with $\Psi(q)>0$ for $q>0$ such that $\mathbb P(\mathcal A_s)\ge\Psi(q)$ if $f_s(2)\ge q$ or $f_s(\frac43)\ge q$ (and $r^2$ is small depending on $q$). *Proof.* A crossing of $[0,4s]\times[0,s]$ is obtained from crossings of three translates of $[0,2s]\times[0,s]$ (shifts $0,s,2s$) and vertical crossings of the squares $[s,2s]\times[0,s]$, $[2s,3s]\times[0,s]$; or from crossings of nine translates of $[0,\frac{4s}3]\times[0,s]$ (shifts $\frac{js}3$, $0\le j\le8$) and vertical
crossings of the eight squares $[\frac{js}3,\frac{js}3+s]\times[0,s]$, $1\le j\le8$. $\mathcal A_s$ is implied by four crossings of $4s\times s$ rectangles. So $\mathcal A_s$ follows from at most $68$ events of probability $\ge\min(q,\frac12)$. Use Lemma 3.3. $\square$

**Lemma 7.2.** If $\alpha_s\le2\alpha_{2s/3}$, then $\mathbb P(\mathcal A_s)\ge c_2$.
*Proof.* *Case 1: $\alpha_s=\frac s4$.* By (P1) and translation, for every integer $j$ the event $E_j$ that there is a crossing in $[0,s]\times[\frac{js}4,\frac{(j+4)s}4]$ from $\{0\}\times[\frac{js}4,\frac{(j+1)s}4]$ to $\{0\}\times[\frac{(j+3)s}4,\frac{(j+4)s}4]$ has probability $\ge c_1$. The endpoints of the paths in $E_j$ and $E_{j+1}$ on the line $x_1=0$ are interlaced, and the paths lie in $x_1\ge0$, so they intersect. Hence
$E_0\cap\dots\cap E_6$ gives a crossing in $[0,s]\times\mathbb R$ from height $\le\frac s4$ to height $\ge\frac{9s}4$, so a vertical crossing of $[0,s]\times[\frac s4,\frac{9s}4]$. By Lemma 3.3 $f_s(2)\ge Q(7,c_1)$; use (7.2).
*Case 2: $\alpha_s<\frac s4$.* Let $a=\alpha_{2s/3}\le\frac s6$, $\mathcal R=(-\frac s6,-a)+B_{s/2}$, $\mathcal R'=(\frac s6,-a)+B_{s/2}$. Both contain $B_{s/3}$. The right side of $\mathcal R$ and of $B_{s/3}$ lie on $x_1=\frac s3$, the left sides of $\mathcal R'$ and of $B_{s/3}$ on $x_1=-\frac s3$. Let $E$ be the event of a crossing in $\mathcal R$ from its left side to $\{\frac s3\}\times[-a,a]$, and $E'$ the event of a crossing in $\mathcal R'$ from $\{-\frac s3\}\times[-a,a]$ to its right side. As $\alpha_s\le2a\le\frac s2$,
(P2) gives $\mathbb P(E)=\mathbb P(E')=\mathbb P(\mathcal H_s(0,2a))\ge\frac18$. By (P1) $\mathbb P(\mathcal X_{2s/3}(a))\ge c_1$. On $\mathcal X_{2s/3}(a)$ the path $\gamma_1\subset B_{s/3}\subset\mathcal R$ joins $\{\frac s3\}\times[-\frac s3,-a]$ to $\{\frac s3\}\times[a,\frac s3]$ and separates $\{\frac s3\}\times[-a,a]$ from the left side of $\mathcal R$; so the path of $E$ meets $\gamma_1$, and the path of $E'$ meets $\gamma_{-1}$. So the three events give a crossing of
$\mathcal R\cup\mathcal R'$, a rectangle of width $\frac{4s}3$ and height $s$. Hence $f_s(\frac43)\ge Q(3,c_1)$; use (7.2). $\square$

**Lemma 7.3.** If $t\ge4s$, $\mathbb P(\mathcal A_s)\ge c_2$ and $\alpha_t\le s$, then $\mathbb P(\mathcal A_t)\ge c_3$.
*Proof.* If $\alpha_t=\frac t4$, Case 1 above gives $\mathbb P(\mathcal A_t)\ge c_2$. Otherwise by (P2), as $\alpha_t\le s\le\frac t2$, there is with probability $\ge\frac18$ a crossing in $[-t,0]\times[-\frac t2,\frac t2]$ from the left side to $\{0\}\times[0,s]$, and with the same probability a crossing in $[0,t]\times[-\frac t2,\frac t2]$ from $\{0\}\times[0,s]$ to the right side. If also $\mathcal A_s$ holds, both paths meet the closed curve around $B_s$ (they end in $B_s$ and start outside $B_{2s}$), and
$[-t,t]\times[-\frac t2,\frac t2]$ is crossed. So $f_t(2)\ge Q(3,\min(\frac18,c_2))$; use (7.2). $\square$

**Mixing.** By (S) the support of $\rho$ has interior points, so $(F(x),\nabla F(x),F(y),\nabla F(y))$ is non-degenerate for $x\ne y$. By Corollary 1.2 of Beliaev–Muirhead–Rivera there are $C_\kappa,s_\kappa$ such that for events $A_1,A_2$ that depend on the topology of $\{F>0\}$ in finite unions $D_1,D_2$ of closed square annuli and squares, with at most $l$ boundary components, contained in $B_u$ and at distance $\ge v\ge s_\kappa$,
$$|\mathbb P(A_1\cap A_2)-\mathbb P(A_1)\mathbb P(A_2)|\le C_\kappa l^2u^4\sup_{|x|\ge v}|\kappa(x)|\le C_\kappa l^2u^4v^{-\beta}.\tag{7.3}$$
(Their hypothesis $\sup_{D_1\times D_2}|\partial^\alpha\kappa|<c$, $|\alpha|\le2$, holds for $v\ge s_\kappa$.) No sign condition on $\kappa$ is required there.

**Lemma 7.4.** There are a universal $C_1\ge4$ and $s_0=s_0(\kappa)$ such that, if $s\ge s_0$ and $\mathbb P(\mathcal A_s)\ge c_2$, then $\alpha_{s'}\ge s$ for some $s'\in[4s,C_1s]$.
*Proof.* Let $J$ be such that $(1-c_3)^J\le\frac1{32}$ and $C_1=4\cdot5^J$, $T=C_1s$. Suppose $\alpha_t<s$ for all $t\in[4s,C_1s]$. By Lemma 7.3 $\mathbb P(\mathcal A_{5^is})\ge c_3$ for $1\le i\le J$. The annuli $A_{5^is}$, $1\le i\le J$, are contained in $B_{T/2}$ and have mutual distances $\ge s$. So by (7.3), applied $J$ times, the probability that none of the events $\mathcal A_{5^is}$ occurs is at most $\frac1{32}+C_{\kappa,J}s^{4-\beta}<\frac18$ for $s\ge s_0$.
On the other hand, by (P2) at the scale $T$ ($\alpha_T<s\le\frac T4$), with probability $\ge\frac18$ there is a crossing $\pi$ in $[-T,0]\times[-\frac T2,\frac T2]$ from the left side to $\{0\}\times[0,s]$ but no crossing there from the left side to $\{0\}\times[s,\frac T2]$. This excludes all $\mathcal A_{5^is}$: a closed curve in $A_{5^is}$ around $B_{5^is}$ contains an arc in $\{x_1\le0\}$ that joins $\{0\}\times[5^is,2\cdot5^is]$ to $\{0\}\times[-2\cdot5^is,-5^is]$ and separates
$\{0\}\times[0,s]$ from the left side; $\pi$ meets it, and so the left side is joined to $\{0\}\times[5^is,2\cdot5^is]\subset\{0\}\times[s,\frac T2]$. So $\frac18\le\mathbb P(\text{no }\mathcal A_{5^is})<\frac18$, a contradiction. $\square$

**Lemma 7.5.** There are a universal $C_3$ and a sequence $s_1<s_2<\dots$, $s_1=s_1(\kappa)$, with $4s_i\le s_{i+1}\le C_3s_i$ and $\mathbb P(\mathcal A_{s_i})\ge c_2$.
*Proof.* If $\alpha_s>2\alpha_{2s/3}$ for all $s\ge s_0$, then $\alpha_{(3/2)^ks}\ge2^{k-1}\alpha_{3s/2}>0$ for fixed $s\geq s_0$ and all $k\ge1$, which contradicts $\alpha_u\le\frac u4$. So there is $s_1\ge s_0$ with $\alpha_{s_1}\le2\alpha_{2s_1/3}$, and $\mathbb P(\mathcal A_{s_1})\ge c_2$ by Lemma 7.2. Given $s_i\geq s_0$ with $\mathbb P(\mathcal A_{s_i})\ge c_2$, Lemma 7.4 gives $s'\in[4s_i,C_1s_i]$ with $\alpha_{s'}\ge s_i\ge s'/C_1$. If $\alpha_u>2\alpha_{2u/3}$ for $u=(\frac32)^js'$,
$1\le j\le k$, then $2^ks'/C_1\le\alpha_{(3/2)^ks'}\le\frac14(\frac32)^ks'$, so $(\frac43)^k\le C_1/4$. So there is a universal $k_0$ and $j\le k_0$ such that $s_{i+1}=(\frac32)^js'$ satisfies $\alpha_{s_{i+1}}\le2\alpha_{2s_{i+1}/3}$. Then $\mathbb P(\mathcal A_{s_{i+1}})\ge c_2$ and $4s_i\le s_{i+1}\le(\frac32)^{k_0}C_1s_i$. $\square$

*Choice of $\theta_0$.* Lemma 3.3 has been applied to families of at most $68$ events with probabilities $\ge q$, where $q$ runs through finitely many universal numbers ($\frac1{16}$, $c_1$, $Q(7,c_1)$, $Q(3,c_1)$, $\min(\frac18,c_2)$, $Q(3,\min(\frac18,c_2))$). Let $1-\theta_0$ be the minimum of the numbers $q/(8\cdot68)$. If $\kappa$ is $\theta_0$-close to a nonnegative covariance, all applications are justified.

*Conclusion.* Let $\mathcal A^-_s$ be the event $\mathcal A_s$ for $-F$; $\mathbb P(\mathcal A^-_{s_i})=\mathbb P(\mathcal A_{s_i})\ge c_2$. Let $R\geq R_0$, and let $i$ run through the indices with $R^{1/2}\le s_i\le\frac R8$; there are at least $c\log R$ of them. If the component of $\{F>0\}$ that contains $0$ has diameter $>R$, it leaves $B_{R/4}$ (as $\operatorname{diam}B_{R/4}<R$), and then no $\mathcal A^-_{s_i}$ occurs. Order the indices increasingly. $A_{s_i}$ is at distance $\ge s_i-2s_{i-1}\ge\frac{s_i}2$ from $B_{2s_{i-1}}$,
which contains the annuli with smaller indices. So by (7.3), applied successively,
$$\mathbb P\Bigl(\bigcap_i(\mathcal A_{s_i}^-)^c\Bigr)\le(1-c_2)^{c\log R}+\sum_iC_\kappa(\log R)^2s_i^{4-\beta}\le C'R^{-c'}.$$
By symmetry the same holds for $\{F<0\}$. Finally $\operatorname{vol}(G_0)\le\pi\operatorname{diam}(G_0)^2$. $\square$

## 8. What this gives for the question, and what stays open

*Part (a), $m=2$.* Known before: nonnegative covariances (Alexander 1996) and additive fields (Muirhead 2022, whose covariance does not tend to $0$ along the axes). The case of a covariance that changes sign and tends to $0$ was open. Theorem 1 answers (a) positively for a class of such fields which is open in a natural sense (Corollary 2(i): all spectral measures with density close to that of a nonnegative covariance).
*Part (b), $m=2$.* Theorem 3 gives the first polynomial upper bounds for the tail for fields with a sign-changing covariance that tends to $0$.
*Why the plane wave is not covered.* If $\kappa_1\ge0$, $\kappa_1(0)>0$, then $\rho_1(\{|\omega|<\epsilon\})\ge c\,\epsilon^2$ for small $\epsilon$ (test $\kappa_1$ against $\epsilon^2\psi(\epsilon x)$ with $\psi\ge0$, $\hat\psi\geq 0$ supported in the unit disc). So $\rho$ must have mass near $0$. The approximate FKG inequality of Lemma 4 therefore has no analogue for band-limited fields away from $0$.
*Smallest missing steps.* (1) Theorem 1 for $\theta\le\frac89$: one has to exclude that $F_2$ decides, at every scale, from which side the unbounded components arrive. (2) Fields with no spectral mass near $0$: a substitute for FKG and for uniqueness (Severo's theorem also needs mass near $0$).

## 9. Literature

Read: F. Severo, *Uniqueness of unbounded component for level sets of smooth Gaussian fields*, IMRN 2024, no. 11, 9002–9009, DOI 10.1093/imrn/rnad262 (published version, hypotheses and proof; the first arXiv version assumed $\kappa\ge0$, the published one does not); V. Tassion, *Crossing probabilities for Voronoi percolation*, Ann. Probab. 44 (2016), 3385–3398, arXiv:1410.6773 (Sections 1–3); D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for
topological events of smooth Gaussian fields*, Ann. Probab. 48 (2020), 2845–2893, DOI 10.1214/20-AOP1438 (Corollaries 1.1, 1.2); V. Beffara, D. Gayet, *Percolation without FKG*, arXiv:1710.10644, version 3 (June 2026), introduction and Section 1.
**Correction to the literature.** Muirhead 2022 (and the sheet's sources) quote Beffara–Gayet for a perturbative class of lattice Gaussian fields without positive correlations. In version 3 the authors write that the previous version was "crucially flawed"; the theorem now concerns the Ising model at high temperature (and models close to product measures with a domain Markov property), the Gaussian application has been removed, and level lines of smooth Gaussian fields are described as "beyond what we were able to do".
Searched (22 December 2026): arXiv percolation AND "without FKG" (2), "maximal correlation" AND percolation (1, irrelevant), "box-crossing" AND Gaussian (2), "Gaussian field" AND bounded AND "nodal domains" (2), "planar percolation" (14); three web searches on perturbative box-crossing estimates and approximate positive association. Nothing similar to Lemma 4, Theorem 1 or Theorem 3.

- Theorem 1, Corollary 2, Theorem 3, and the use of Lemma 4 in percolation: **NEW AS FAR AS WE CAN TELL.**
- Credit: Zhang's four-arm argument; Alexander's theorem for $\theta=1$; Severo's uniqueness theorem; Tassion's scale argument; Gebelein, Kolmogorov–Rozanov for maximal correlation; Pitt for positive association.

## 10. Steps an auditor should attack hardest

1. Lemma 3.2: the bound holds for every event of $F$ (not only of $F_1$ or $F_2$), with the constant $1-\theta$, uniformly in the scale.
2. Lemma 3.1 for events that depend on infinitely many coordinates, for the field $F_1$ plus a fixed function.
3. Section 5, Step 3: the case distinction, Cantelli's inequality, the limit $n\to\infty$ at fixed $t$.
4. Lemma 4.1 (planar topology) and the use of Severo's theorem for $\{F>0\}$ instead of $\{F\ge0\}$.
5. Section 7: that every application of Lemma 3.3 concerns events of the same monotonicity with universal lower bounds; that (7.3) is used only for boundedly many annuli in Lemma 7.4 and with the factor $(\log R)^2$ at the end; the geometry of Lemma 7.2.
6. Corollary 2(ii): signs and the ratio $0.895>\frac89$.

## 11. Proposed text for the sheet

```latex
\begin{quote}
\textbf{Partial result: bounded nodal domains for planar fields with sign-changing covariances that tend to $0$.}

Let $F$ be a centred stationary Gaussian field on $\R^2$ with covariance $k$ and spectral measure $\rho$. For $0<\theta\le1$ say that $k$ is \emph{$\theta$-close to a nonnegative covariance} if there is a symmetric measure $\rho_1$, $\theta\rho\le\rho_1\le\rho$, whose Fourier transform is
$\ge0$ on $\R^2$. Assume $\int|\lambda|^8d\rho<\infty$, that $\rho$ has no atoms, and that $\rho$ has a density bounded below by a positive constant near $0$.
\begin{itemize}
\item[(3)] If $k$ is $\theta$-close to a nonnegative covariance with $\theta>\frac89$, then almost surely all nodal domains and all level lines of $F$ are bounded. No symmetry and no decay rate is assumed. Example: $k(x)=\frac{13}{12}e^{-|x|^2/2}-\frac1{12}e^{-(|x|^2+16)/2}I_0(4|x|)$, an isotropic covariance with
$k<0$ on $|x|=4$ and $k=O(e^{-|x|^2/4})$.
\item[(4)] There is an absolute $\theta_0<1$ such that, if $k$ is $\theta_0$-close to a nonnegative covariance, the law of $F$ is invariant under the symmetries of the square, $k$ and its derivatives of order $\le2$ tend to $0$, and $|k(x)|\le C|x|^{-\beta}$ with $\beta>4$, then
$\P\{\operatorname{diam}(G_0)>R\}\le C'R^{-c'}$ and $\P\{\operatorname{vol}(G_0)>t\}\le C't^{-c'/2}$.
\end{itemize}
The random plane wave is not covered: a nonnegative covariance has spectral mass near $0$.
\end{quote}

\noindent\emph{Proof in brief.} Write $F=F_1+F_2$ with independent $F_1,F_2$ and spectral measures $\rho_1$, $\rho-\rho_1\le(1-\theta)\rho$.
\begin{itemize}
\item \emph{Conditional positive association.} Given $F_2$, $F$ is a positively correlated field plus a fixed function, so the FKG inequality holds for the conditional law.
\item \emph{Maximal correlation.} For every event $A$ of $F$, $\operatorname{Var}\P(A\mid F_2)\le(1-\theta)\P(A)\P(A^c)$. So for increasing $A,B$ one has $\P(A\cap B)\ge\P(A)\P(B)-(1-\theta)\bigl[\P(A)\P(A^c)\P(B)\P(B^c)\bigr]^{1/2}$, at every scale.
\item \emph{(3).} Zhang's four-arm argument uses positive association only a few times and survives this error if $1-\theta<\frac19$; four arcs of a large circle with equal chances are found by continuity, so no symmetry is needed. It yields two unbounded components of one sign, which contradicts Severo's uniqueness theorem
\cite{Sev24}, valid without positive correlations.
\item \emph{(4).} Tassion's box-crossing argument uses positive association finitely often on every scale, for events whose probabilities have universal lower bounds; the error is absorbed if $1-\theta$ is small. The asymptotic independence of distant regions is that of \cite{BMR20}.
\end{itemize}

\noindent\emph{Novelty and credit.} These seem to be the first smooth fields with a sign-changing covariance that tends to $0$ for which the nodal domains are known to be bounded. In the revised version (June 2026) of \cite{BG26}, Beffara and Gayet prove box-crossing estimates for the high-temperature Ising model without positive association, withdraw an earlier claim on lattice
Gaussian fields, and describe level lines of smooth Gaussian fields as beyond their method. The ingredients (Pitt, Zhang, Tassion, Severo, maximal correlation of Gaussian families) are known; their combination through the decomposition $F=F_1+F_2$ is new as far as we can tell.
```

Bibliography entries to add: `Sev24`, `BMR20` (data above); `BG26`: V. Beffara, D. Gayet, *Percolation without FKG*, arXiv:1710.10644, version 3 (June 2026); `Tas16`: V. Tassion, *Crossing probabilities for Voronoi percolation*, Ann. Probab. **44** (2016), no. 5, 3385–3398, DOI 10.1214/15-AOP1052; `Pit82`: L. D. Pitt, *Positively correlated normal variables are associated*, Ann. Probab. **10** (1982), no. 2, 496–499, DOI 10.1214/aop/1176993872.

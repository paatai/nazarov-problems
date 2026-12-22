Curated by Paata Ivanisvili

# N105 in dimension at least two: the Knothe plan and the Brenier plan do not give the sharp dilation inequality

Problem: N105 (Bobkov--Nazarov 2007, §1, p. 56: "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one"). Role: constructor A, eighteenth pass. Started 23:12 PT, report complete 23:50 PT, 21 December 2026.

**Status: PROVED (constructor's claim; not yet audited).** In dimension one the sharp inequality follows from the monotone plan $T:\mu_C\to\mu$ and the $\delta$-property on the initial pieces $[x,y]$ of its transport segments $[x,T(x)]$ (second pass, Theorem R, verified). For $n\ge2$ the paper of this project asks whether the same is true for the Knothe map or the Brenier map (`paper/dilation-transport/main.tex`, Problem "transference plans in higher dimensions"; for Knothe plans in the plane also Problem "Knothe plans in the plane"; the third pass ended with evidence, but no proof, for a negative answer). **We prove that the answer is no, for both maps, in every dimension $n\ge2$, for every $\delta\in(0,1)$ and for every $\kappa$, already for the uniform measure on a cube (Knothe) and on a disc or a disc times a cube (Brenier).** Even the first-order term is lost: with $h=1-\mu(C)\to0$ the information along all initial pieces allows $1-\mu(A)\ge(\delta+c_\delta)h$, while the sharp inequality would give $1-\mu(A)\le\delta h+O(h^2)$.

*What this means for the question.* The plans used by Bourgain and by Bobkov (Knothe) and the quadratic-cost plan are not "suitable" for $n\ge2$ if the only information on the set is the $\delta$-property along the segments of the plan. The plan that is optimal for the cost $|x-y|$ is suitable in every dimension (recalled in §7; this is the needle decomposition route, known in substance and checked in the second pass). So the three classical plans are now decided.

*Not claimed:* that a proof through the Knothe map is impossible if one also uses the $\delta$-property along other segments; anything on other plans.

## 1. Claims (self-contained)

**Notation.** $K\subset\mathbb R^n$ bounded, open, convex; $\mu$ the normalized Lebesgue measure on $K$; $\operatorname{mes}$ = length on segments; $\varphi_{\kappa,\delta}(u)=(\delta u^\kappa+1-\delta)^{1/\kappa}$ ($u^\delta$ for $\kappa=0$). For $C\subset K$ compact, $s=\mu(C)\in(0,1)$, $\mu_C=\frac1s\mu(\cdot\cap C)$. The Knothe map from $\mu_C$ to $\mu$ is the triangular map $(T_1(x_1),\dots,T_n(x_1,\dots,x_n))$ with $T_i$ nondecreasing in $x_i$ that pushes $\mu_C$ to $\mu$; the Brenier map is the gradient of a convex function that pushes $\mu_C$ to $\mu$. For a continuous $T:C\to\overline K$ and a Borel set $B\subset K\setminus C$:

(I) $\operatorname{mes}(B\cap[x,y])\le\delta|x-y|$ for every $x\in C$ and every $y\in[x,T(x)]$.

> **Theorem 1 (Knothe).** There is an absolute constant $c>0$ such that for all $n\ge2$ and $\delta\in(0,1)$, with $K=(0,1)^n$, there are compact sets $C_N\subset K$, $N\ge N_0$, with $\mu(C_N)<1$, $\mu(C_N)\to1$, such that the Knothe map $T_N$ from $\mu_{C_N}$ to $\mu$ has a continuous representative on $C_N$, and Borel sets $B_N\subset K\setminus C_N$ that satisfy (I) for $T_N$ and
> $$\mu(B_N)\ge(\delta+c\min(\delta,1-\delta))(1-\mu(C_N)).$$

> **Theorem 2 (Brenier).** The same holds for $K=\mathbb D\times(0,1)^{n-2}$ ($\mathbb D$ the unit disc) and the Brenier map.

> **Corollary 3.** For all $n\ge2$, $\delta\in(0,1)$, $\kappa\in(-\infty,1]$ there are $C$ compact and $A\supset C$ Borel in $K=(0,1)^n$ such that $B=K\setminus A$ satisfies (I) for the Knothe map from $\mu_C$ to $\mu$ and $\mu(A)<\varphi_{\kappa,\delta}(\mu(C))$. The same for $K=\mathbb D\times(0,1)^{n-2}$ and the Brenier map.

Since the uniform measure on a convex set in $\mathbb R^n$ is $\kappa$-concave for all $\kappa\le1/n$, the inequality $\mu(A)\ge\varphi_{\kappa,\delta}(\mu(C))$ would follow from the theorem of Bobkov and Nazarov if $C$ were contained in $A_\delta$. So (I) is strictly weaker than $C\subset A_\delta$, and too weak for the sharp form.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Lemma A (perturbation of the constant density $\delta$) and Lemma B (from densities to sets, stable under small changes of the map) | [proved], §3 |
| C2 | Theorem 1 | [proved], §§4, 6 |
| C3 | Theorem 2 | [proved], §§5, 6 |
| C4 | Corollary 3; negative answer to the two open problems of the paper quoted above | [proved], §6 |
| C5 | §7: the plan optimal for $|x-y|$ suffices for all $n$ | [recalled from the second pass; known route (Klartag, Tsuji)] |
| C6 | Numerical checks of the constraints, of the gain, and of all constants with $\alpha=1/40$ (`code_A/`) | [numerical] |

**The idea.** Replace $B$ by a density $\beta:K\setminus C\to[0,1]$; condition (I) becomes $\int_0^{t'}\beta(x+t(T(x)-x))dt\le\delta t'$. The constant density $\beta=\delta$ satisfies it, with equality on the segments that start at the boundary of $C$, and with the slack $\delta t_1$ on a segment that spends the time $t_1$ in $C$. Now perturb: on the segment from the boundary point $e(\theta)$ put $\beta=\delta+\varepsilon a(\theta)(2\lambda-1)$, $\lambda\in(0,1)$ the time, $a\ge0$. All initial integrals of $2\lambda-1$ are $\le0$, so the constraint is preserved on boundary segments; on the others the perturbation costs $O(\varepsilon t_1)$, which the slack absorbs. But the mass of $\beta$ increases if $a$ sits on the segments along which the segments spread out. For the plans in question the spreading rate changes sign from segment to segment if the boundary of $C$ has ripples whose wave length is comparable with the thickness of the gap $K\setminus C$; this gives a gain of the first order in $\mu(K\setminus C)$. For the plan that is optimal for $|x-y|$ this cannot happen, because each of its rays carries the share $s$ of $C$ (§7).

## 3. Two lemmas

**Setting.** $n=2$; $K\subset\mathbb R^2$ bounded, open, convex; $C\subset K$ relatively closed; $U=K\setminus C$; $T:C\to\overline K$ continuous; $V(x)=T(x)-x$, $\gamma_x(t)=x+tV(x)$, $0\le t\le1$. If $V(x)\ne0$, then $\operatorname{mes}(B\cap[x,\gamma_x(t')])=|V(x)|\cdot|\{t\in[0,t']:\gamma_x(t)\in B\}|$, so (I) is equivalent to
$$|\{t\in[0,t']:\gamma_x(t)\in B\}|\le\delta t'\qquad(x\in C,\ 0<t'\le1).\tag{3.1}$$
$|E|$ is the Lebesgue measure of a plane set $E$ or of a set $E\subset\mathbb R$. $J$ is $[0,1]$ or the circle $\mathbb R/2\pi\mathbb Z$. We assume:

(R1) There are $C^\infty$ functions $e,v:J\to\mathbb R^2$ such that $\Phi(\theta,\lambda)=e(\theta)+\lambda v(\theta)$ is a homeomorphism of $J\times[0,1]$ onto a compact set $\overline U_*$ with $U\subset\overline U_*\subset\overline K$, $|\overline U_*\setminus U|=0$, $\overline U_*\cap\overline C\subset\{\lambda=0\}$, and $\rho=|\det D\Phi|>0$ on $J\times[0,1]$. (We use $(\theta,\lambda)$ as coordinates on $\overline U_*$. $\Phi^{-1}$ is Lipschitz: for near points because $D\Phi$ is invertible, for distant points by injectivity and compactness.)

(R2) There are $\eta\in(0,1]$, $k\in(0,1]$ such that for every $x\in C$ either $\gamma_x([0,1])\cap U=\emptyset$, or there are $t_1\in[0,1)$, $\theta_1\in J$ with $\gamma_x(t)\notin U$ for $t\le t_1$, $\gamma_x(t)\in\overline U_*$ for $t_1\le t\le1$, and, writing $\gamma_x(t)=\Phi(\theta(t),\lambda(t))$,
$$|\lambda(t)-(t-t_1)|\le k\,t_1,\qquad|\theta(t)-\theta_1|\le k\,\eta\,t_1\qquad(t_1\le t\le1).$$

In the plane $\rho(\theta,\cdot)=|\det(e'+\lambda v',v)|$ is affine in $\lambda$, since $\det(e'+\lambda v',v)$ is affine and does not vanish. Put $r_0(\theta)=\rho(\theta,0)$, $r_1(\theta)=\rho(\theta,1)$.

**Lemma A.** Assume (R1), (R2). Let $\delta\in(0,1)$, $\varepsilon=\frac12\min(\delta,1-\delta)$, and let $a:J\to[0,1]$ be Lipschitz with constant $L/\eta$, where $(L+2)k\le2$. Put $\beta=\delta+\varepsilon a(\theta)(2\lambda-1)$ on $\overline U_*$. Then $0<\beta<1$,
$$\int_0^{t'}\mathbf 1_U\beta(\gamma_x(t))\,dt\le\delta t'\qquad(x\in C,\ 0\le t'\le1),\tag{3.2}$$
$$\int_U\beta\,dy=\delta|U|+\frac\varepsilon6\int_Ja(\theta)(r_1(\theta)-r_0(\theta))\,d\theta .\tag{3.3}$$
*Proof.* $|\varepsilon a(2\lambda-1)|\le\varepsilon<\min(\delta,1-\delta)$. For (3.2) we may assume that $\gamma_x$ enters $U$ and $t'>t_1$. Put $u=t-t_1$, $u'=t'-t_1$. By (R2), with $|2\lambda-1|\le1$ and $a\le1$,
$$a(\theta(t))(2\lambda(t)-1)\le a(\theta_1)(2u-1)+|a(\theta(t))-a(\theta_1)|+2|\lambda(t)-u|\le a(\theta_1)(2u-1)+(L+2)k\,t_1 .$$
Since $\int_0^{u'}(2u-1)du=u'^2-u'\le0$, the left side of (3.2) is at most $\delta u'+\varepsilon(L+2)kt_1\le\delta u'+\frac\delta2\cdot2t_1=\delta t'$. For (3.3) use $\rho=(1-\lambda)r_0+\lambda r_1$, $\int_0^1(2\lambda-1)\lambda\,d\lambda=\frac16$, $\int_0^1(2\lambda-1)(1-\lambda)d\lambda=-\frac16$ and $|\overline U_*\setminus U|=0$. ∎

**Lemma B.** Assume (R1), (R2) and let $\beta$ be as in Lemma A. Let $\ell$ be a $C^2$ function in a neighbourhood of $\overline U_*$ and $c_1>0$ such that $\frac d{dt}\ell(\gamma_x(t))\ge c_1$ whenever $x\in C$, $\gamma_x$ enters $U$ and $t_1\le t\le1$. Let $\eta_1>0$. Then there are a Borel set $B\subset U$ with $|B|\ge\int_U\beta\,dy-\eta_1$ and $\vartheta>0$ such that for every set $\tilde C\subset C$ and every map $\tilde T:\tilde C\to\overline K$ with $\sup_{\tilde C}|\tilde T-T|\le\vartheta$:
$$\operatorname{mes}(B\cap[x,y])\le\delta|x-y|\qquad\text{for all }x\in\tilde C,\ y\in[x,\tilde T(x)].$$
*Proof.* Let $\hat\lambda=\lambda$ on $\overline U_*$ and $\hat\lambda=0$ on $C$. This is well defined, and $\hat\lambda$ is Lipschitz on $\overline U_*\cup C\supset K$: if $y\in\overline U_*$, $y'\in C$, then the half-open segment $(y,y']$ lies in $K$ ($K$ is open and convex); let $y''$ be the last point for which $[y,y'']\subset\overline U_*$. Either $y''=y'$, or $y''$ is a limit of points of $K\setminus\overline U_*\subset C$; in both cases $y''\in\overline U_*\cap\overline C\subset\{\lambda=0\}$, so $|\hat\lambda(y)-\hat\lambda(y')|=|\lambda(y)-\lambda(y'')|\le\operatorname{const}|y-y'|$. For $\omega\in(0,\frac14)$ let $\chi(\lambda)=\min(1,(\lambda-\omega)_+/\omega)$, and $b=(1-\omega)\chi(\lambda)\beta$ on $\overline U_*$, $b=0$ on $C$. In the same way $b$ is Lipschitz. Let $\tau>0$ and
$$B=\{y\in U:\ \{\ell(y)/\tau\}<b(y)\},$$
where $\{\cdot\}$ is the fractional part. $\Lambda$ denotes constants that may depend on everything except $x$, $t'$, $\tau$, $\vartheta$.

Let $x\in\tilde C$, $\tilde\gamma(t)=x+t(\tilde T(x)-x)$, $M(t')=|\{t\in[0,t']:\tilde\gamma(t)\in B\}|$. We have $|\tilde\gamma-\gamma_x|\le\vartheta$ on $[0,1]$. If $\tilde\gamma(t)\in B$ and $t<1$, then $b(\tilde\gamma(t))>0$, so $\hat\lambda(\tilde\gamma(t))>\omega$ and, for small $\vartheta$, $\hat\lambda(\gamma_x(t))\ge\omega/2$. Since $\gamma_x(t)\in K$ and $\hat\lambda=0$ on $C$, $\gamma_x(t)\in U$; so $\gamma_x$ enters $U$, $t>t_1$, and by (R2) $\omega/2\le\lambda(t)\le(t-t_1)+kt_1\le t$. So:

(i) if $M(t')>0$, then $t'\ge\omega/2$; and only times $t\in(t_1,t']$ contribute.

On $[t_1,1]$ let $g(t)=\ell(\tilde\gamma(t))$. For small $\vartheta$, $g'\ge c_1/2$ there, and $|g''|\le\Lambda$. Divide $(t_1,t']$ into the intervals $P_j=\{t:j\tau\le g(t)<(j+1)\tau\}$. They have length $\le2\tau/c_1$, and all but at most two of them are complete, i.e. $g$ runs through the whole interval $[j\tau,(j+1)\tau)$. On a complete interval $P_j=[p,q)$ let $m_j=\sup_{P_j}b(\tilde\gamma)$. If $\tilde\gamma(t)\in B$, $t\in P_j$, then $g(t)<(j+m_j)\tau$. So these $t$ lie in $[p,p')$ with $g(p')-g(p)=m_j\tau$, and by the mean value theorem $\frac{p'-p}{q-p}=m_j\frac{g'(\xi_1)}{g'(\xi_2)}\le m_j+\Lambda\tau$. Since $b\circ\tilde\gamma$ is Lipschitz, $m_j\le b(\tilde\gamma(t))+\Lambda\tau$ on $P_j$. Hence $|\{t\in P_j:\tilde\gamma(t)\in B\}|\le\int_{P_j}b(\tilde\gamma(t))dt+\Lambda\tau|P_j|$, and with the two incomplete intervals
$$M(t')\le\int_{t_1}^{t'}b(\tilde\gamma)\,dt+\Lambda\tau\le\int_0^{t'}b(\gamma_x)\,dt+\Lambda(\vartheta+\tau)\le(1-\omega)\delta t'+\Lambda(\vartheta+\tau),$$
where we used $b\le(1-\omega)\mathbf 1_U\beta$ a.e. on $\gamma_x$ and (3.2). If $M(t')>0$, then $\omega\delta t'\ge\omega^2\delta/2$ by (i). So $M(t')\le\delta t'$ if $\Lambda(\vartheta+\tau)\le\omega^2\delta/2$. This is the assertion (if $\tilde T(x)=x$ it is trivial).

Measure of $B$: every point of $\overline U_*$ with $\lambda<1$ lies on a segment $\gamma_x$ with $x=e(\theta)$ or on a limit of such segments, so $|\nabla\ell|\ge c_1/\max|v|>0$ on $\overline U_*$. In local coordinates one of which is $\ell$, the continuity of $b$ and Fubini's theorem give $|B|\to\int_Ub\,dy$ as $\tau\to0$. And $\int_Ub\,dy\to\int_U\beta\,dy$ as $\omega\to0$ by dominated convergence. Choose first $\omega$, then $\tau$ and $\vartheta$. ∎

(In (R1), (R2) for $x=e(\theta)\in C$ we have $t_1=0$ and $\gamma_{e(\theta)}(\lambda)=\Phi(\theta,\lambda)$. In §4 the points $e(0),e(1)$ do not belong to $K$; they are limits of points of $C$, and $V$ extends continuously to them.)

## 4. The Knothe plan in the plane

**4.1. The core.** $K=(0,1)^2$, $\alpha=\frac1{40}$, $N\ge1000$ an integer, $\eta=1/N$,
$$h(x)=\eta\,g(x),\quad g(x)=1-\tfrac12\cos\pi x+\alpha\sin(2\pi Nx),\qquad C=\{x\in K:x_2\ge h(x_1)\}.$$
$0.475\le g\le1.525$, $\int_0^1g=1$, so $s=\mu(C)=1-\eta$ and $|U|=\eta$. Since $\eta N=1$, $h'(x)=\frac{\pi\eta}2\sin\pi x+2\pi\alpha\cos(2\pi Nx)$ and $|h'|\le0.173$.

The Knothe map from $\mu_C$ to $\mu$ is $T(x)=\bigl(x_1+D(x_1),\frac{x_2-h(x_1)}{1-h(x_1)}\bigr)$, where $x_1+D(x_1)=\frac1{1-\eta}\int_0^{x_1}(1-h)$, i.e.
$$D(x)=\frac\eta{1-\eta}\int_0^x(1-g)=\frac\eta{1-\eta}\Bigl[\frac{\sin\pi x}{2\pi}-\frac{\alpha\eta}{2\pi}(1-\cos2\pi Nx)\Bigr],\qquad D'=\frac\eta{1-\eta}(1-g).$$
$D(0)=D(1)=0$, $|D|\le0.17\eta$, $|D'|\le0.54\eta$. For $x\in C$,
$$\gamma_x(t)=(x_1+tD(x_1),\,x_2-tv_x),\qquad v_x=x_2-T_2(x)=\frac{h(x_1)(1-x_2)}{1-h(x_1)} .$$

**4.2. (R1).** $J=[0,1]$, $e(\theta)=(\theta,h(\theta))$, $v(\theta)=(D(\theta),-h(\theta))$; so $\Phi(\theta,\lambda)=(\theta+\lambda D(\theta),(1-\lambda)h(\theta))$, and $e+v=T(e)$ for $0<\theta<1$. We have
$$\rho=(1+\lambda D')h+(1-\lambda)h'D,\qquad r_0=h+h'D\ge0.44\eta,\qquad r_1=(1+D')h\ge0.47\eta .$$
Let $\overline U_*=\{0\le y_1\le1,\ 0\le y_2\le h(y_1)\}$. For fixed $\lambda$ the map $\theta\mapsto\theta+\lambda D(\theta)$ is an increasing bijection of $[0,1]$. Fix $y_1$ and let $\theta_\lambda$ be the solution of $\theta_\lambda+\lambda D(\theta_\lambda)=y_1$. Then $\frac{d\theta_\lambda}{d\lambda}=-\frac D{1+\lambda D'}$, and $H(\lambda)=(1-\lambda)h(\theta_\lambda)$ has $H'=-h-(1-\lambda)h'\frac D{1+\lambda D'}=-\frac\rho{1+\lambda D'}<0$, $H(0)=h(y_1)$, $H(1)=0$. So $\Phi$ is a continuous bijection of $[0,1]^2$ onto $\overline U_*$, a homeomorphism. $\overline U_*\cap\overline C$ is the graph of $h$ over $[0,1]$, i.e. $\{\lambda=0\}$.

**4.3. (R2) with $k=0.13$.** Let $x\in C$ and $\gamma_x(t_*)\in U$ for some $t_*$. Then $x_2<1.525\eta+v_x$ and $v_x\le\frac{1.525\eta}{1-1.525\eta}\le1.55\eta$, so $x_2\le3.1\eta$ and $v_x\ge h(x_1)(1-x_2)\ge0.46\eta$. The function $f(t)=h(x_1+tD(x_1))-(x_2-tv_x)$ has $f(0)\le0$, $f(t_*)>0$ and $f'\ge v_x-|h'||D|\ge0.46\eta-0.03\eta>0$. Let $t_1\in[0,1)$ be its zero. Then $\gamma_x(t)\in U$ only if $t>t_1$, and $\gamma_x(t)\in\overline U_*$ for $t\ge t_1$ (the second coordinate is $\ge T_2(x)\ge0$). Put $\theta_1=x_1+t_1D(x_1)$, so $\gamma_x(t_1)=e(\theta_1)$. We estimate:

- $|x_1-\theta_1|\le0.17\eta t_1$; $|h(x_1)-h(\theta_1)|\le0.173\cdot0.17\,\eta t_1\le0.03\eta t_1$; $|D(x_1)-D(\theta_1)|\le0.54\eta\cdot0.17\eta t_1\le0.001\eta t_1$.
- $0\le x_2-h(x_1)=t_1v_x+h(\theta_1)-h(x_1)\le1.58\eta t_1$; so $|v_x-h(x_1)|=h(x_1)\frac{x_2-h(x_1)}{1-h(x_1)}\le1.55\eta\cdot1.58\eta t_1\le0.0025\,\eta t_1$, and $|v_x-h(\theta_1)|\le0.033\,\eta t_1$.

Let $t\in[t_1,1]$, $u=t-t_1$, $\gamma_x(t)=\Phi(\theta,\lambda)$, $p=\theta-\theta_1$, $q=\lambda-u$. The two coordinates of this equation are $\theta+\lambda D(\theta)=\theta_1+uD(x_1)$ and $(1-\lambda)h(\theta)=h(\theta_1)-uv_x$; equivalently
$$p=u(D(x_1)-D(\theta_1))-qD(\theta_1)-\lambda(D(\theta)-D(\theta_1)),\qquad(1-\lambda)(h(\theta)-h(\theta_1))-q\,h(\theta_1)=u(h(\theta_1)-v_x).$$
The first gives $|p|\le0.001\eta t_1+0.17\eta|q|+0.54\eta|p|$, so $|p|\le0.172\eta|q|+0.0011\eta t_1$. The second gives $0.475\eta|q|\le0.173|p|+0.033\eta t_1\le0.03\eta|q|+0.034\eta t_1$, so $|q|\le0.08t_1$, and then $|p|\le0.02\eta t_1$. This is (R2) with $k=0.13$.

**4.4. The function $a$ and the gain.** $a(\theta)=\frac12(1-\cos2\pi N\theta)$ takes values in $[0,1]$ and has the Lipschitz constant $\pi N=\pi/\eta$; $L=\pi$ and $(L+2)k\le0.7\le2$. We have $r_1-r_0=D'h-h'D$. Here $|D'h|\le0.54\eta\cdot1.525\eta\le0.83\eta^2$, and
$$h'D=\frac{\alpha\eta}{1-\eta}\cos(2\pi N\theta)\sin(\pi\theta)+R,\qquad|R|\le\frac{\pi\eta}2\cdot0.17\eta+2\pi\alpha\cdot\frac{2\alpha\eta^2}{2\pi(1-\eta)}\le0.28\eta^2 .$$
Since $\int_0^1\cos(2\pi j\theta)\sin(\pi\theta)d\theta=\frac2{\pi(1-4j^2)}<0$ for $j\ge1$ and $|\cdot|\le\frac1{4j^2}$,
$$-\int_0^1a\cos(2\pi N\theta)\sin(\pi\theta)d\theta=-\frac12\Bigl[\int\cos(2\pi N\theta)\sin\pi\theta-\frac12\int\sin\pi\theta-\frac12\int\cos(4\pi N\theta)\sin\pi\theta\Bigr]\ge\frac1{2\pi}-\frac1{16N^2}.$$
As $\int_0^1a\,d\theta=\frac12$, we get $\int_0^1a(r_1-r_0)d\theta\ge\alpha\eta\bigl(\frac1{2\pi}-10^{-6}\bigr)-\frac12(0.83+0.28)\eta^2\ge0.0039\eta-0.56\eta^2\ge0.003\,\eta$ for $\eta\le10^{-3}$. By (3.3)
$$\int_U\beta\,dy\ge\delta\eta+\frac\varepsilon6\cdot0.003\,\eta=(\delta+5\cdot10^{-4}\varepsilon)(1-\mu(C)).\tag{4.1}$$

**4.5.** Lemma B applies with $\ell(y)=-y_2$: $\frac d{dt}\ell(\gamma_x(t))=v_x\ge0.46\eta$. So for every $\eta_1>0$ there is a Borel set $B\subset U$ with (I) for $T$ on $C$ and $|B|\ge(\delta+5\cdot10^{-4}\varepsilon)\eta-\eta_1$, and (I) is stable under small changes of $T$ and passage to subsets of $C$. This proves Theorem 1 for $n=2$ with the relatively closed cores $C$; compact cores are treated in §6.

## 5. The Brenier plan in the plane

We write $\mathbb R^2=\mathbb C$, $x\cdot y=\operatorname{Re}x\bar y$. $K=\mathbb D$, $|K|=\pi$; $\alpha=\frac1{40}$, $N\ge100$, $\eta=1/N$, $\sigma=1+\eta$, $W(z)=2\alpha\eta\,\bar z^{\,N-1}$.

**5.1. An explicit optimal map.** For $|y|\le1$ the map $z\mapsto\frac y\sigma+\frac12W(z)$ sends $\overline{\mathbb D}$ into itself ($\frac1{1+\eta}+\alpha\eta<1$) and is a contraction there with constant $\alpha$. Let $z=z(y)$ be its fixed point and
$$S(y)=\frac y\sigma+W(z(y)),\qquad z=\frac y\sigma+\tfrac12W(z).$$
Since $|z(y)|<1$, the implicit function theorem shows that $z$ and $S$ extend smoothly to a neighbourhood of $\overline{\mathbb D}$. Put $y'=y/\sigma$, $\omega(z)=2\alpha\eta z^{N-1}$ (so $W=\bar\omega$), $\varrho=\frac12|\omega'(z)|=\alpha\eta(N-1)|z|^{N-2}<\alpha$. From $dy'=dz-\frac12\overline{\omega'}d\bar z$ we get $dz=\frac{dy'+\frac12\overline{\omega'}\,d\bar y'}{1-\varrho^2}$, and from $S=y'+\overline{\omega(z)}$
$$\frac{\partial S}{\partial y'}=\frac{1+\varrho^2}{1-\varrho^2},\qquad\frac{\partial S}{\partial\bar y'}=\frac{\overline{\omega'}}{1-\varrho^2}.$$
$\partial S/\partial y'$ is real, so $S$ is the gradient of a function $\psi$; $\bigl|\frac{\partial S}{\partial\bar y'}\bigr|=\frac{2\varrho}{1-\varrho^2}<\frac{\partial S}{\partial y'}$, so the symmetric matrix $DS$ is positive definite and $\psi$ is convex; and the Jacobian of $S$ with respect to $y'$ is $\frac{(1+\varrho^2)^2-4\varrho^2}{(1-\varrho^2)^2}=1$, so $\det DS=\sigma^{-2}$ in the variable $y$. Hence $S$ is injective on $\overline{\mathbb D}$ (gradient of a strictly convex function on a convex set). Let
$$C=S(\overline{\mathbb D}),\qquad T=S^{-1}:C\to\overline{\mathbb D}.$$
$|S(y)|\le\frac1{1+\eta}+2\alpha\eta<1$, so $C$ is a compact subset of $\mathbb D$; $s=\mu(C)=\sigma^{-2}$, $1-s\le2\eta$; $S_\#\mu=\mu_C$. The convex function $\psi^*(x)=\sup_{|y|\le1}(x\cdot y-\psi(y))$ on $\mathbb R^2$ has the gradient $T(x)$ at the interior points $x$ of $C$. So **$T$ is the Brenier map from $\mu_C$ to $\mu$.**

The eigenvalues of $DS$ are $\frac1\sigma\frac{1\pm\varrho}{1\mp\varrho}$, so those of $DT$ are $\sigma\frac{1\mp\varrho}{1\pm\varrho}$ and
$$\|DT-I\|\le1.01\cdot\tfrac{1.025}{0.975}-1\le0.062\quad\text{on }C.\tag{5.1}$$
$V(x)=T(x)-x=y-S(y)=\frac\eta{1+\eta}y-W(z(y))$ with $y=T(x)$; $|W|\le0.05\eta$, $|V|\le1.05\eta$.

**5.2. Boundary segments.** $J=\mathbb R/2\pi\mathbb Z$, $e(\theta)=S(e^{i\theta})$, $v(\theta)=e^{i\theta}-S(e^{i\theta})=\frac\eta{1+\eta}e^{i\theta}-W(z_\theta)$, $z_\theta=z(e^{i\theta})$. So $\Phi(\theta,\lambda)=e^{i\theta}-(1-\lambda)v(\theta)$. Write $e^{-i\theta}v(\theta)=\nu+i\tau=\frac\eta{1+\eta}-w$, $w=e^{-i\theta}W(z_\theta)$. Then $0.94\eta\le\nu\le1.05\eta$, $|\tau|\le0.05\eta$, $|\nu+i\tau|\le1.05\eta$. Differentiating $z_\theta=\frac{e^{i\theta}}\sigma+\frac12\overline{\omega(z_\theta)}$ we find $|z_\theta'|\le\frac1{1-\alpha}\le1.026$, $|\frac d{d\theta}W(z_\theta)|\le2\alpha\cdot1.026\le0.0513$, so $|(\nu+i\tau)'|=|w'|\le0.052$.

*Jacobian.* $\partial_\theta\Phi=ie^{i\theta}-(1-\lambda)v'$, $\partial_\lambda\Phi=v$, $\bar vv'=(\nu-i\tau)(\nu'-\tau+i(\tau'+\nu))$, hence
$$\rho=|\operatorname{Im}(\bar v\,\partial_\theta\Phi)|=\nu+(1-\lambda)(\nu'\tau-\tau'\nu-\nu^2-\tau^2)\ge0.94\eta-0.055\eta-0.012\eta>0.8\eta .$$
$$r_1-r_0=\nu\tau'-\tau\nu'+\nu^2+\tau^2 .\tag{5.2}$$
*Homeomorphism.* $e^{-i\theta}\Phi=1-(1-\lambda)(\nu+i\tau)$. For fixed $\lambda$ the argument $\Theta(\theta,\lambda)=\theta+\arg(1-(1-\lambda)(\nu+i\tau))$ of $\Phi$ has $|\partial_\theta\Theta-1|\le\frac{0.052}{1-0.0105}\le0.053$; so $\theta\mapsto\Theta$ is a diffeomorphism of the circle. Along a fixed argument, $\lambda\mapsto|\Phi|$ has the derivative $\pm\rho/(|\Phi|\partial_\theta\Theta)\ne0$; since $|\Phi|<1$ at $\lambda=0$ and $|\Phi|=1$ at $\lambda=1$, it increases. Therefore $\Phi$ is a homeomorphism of $J\times[0,1]$ onto $\overline U_*=\{re^{i\vartheta}:R_0(\vartheta)\le r\le1\}$, where $r=R_0(\vartheta)$ is the equation of the closed curve $e(J)=S(\mathbb T)$. As $S$ is a homeomorphism of $\overline{\mathbb D}$ onto $C$, $\partial C=S(\mathbb T)$ and $C=\{r\le R_0(\vartheta)\}$. So $U=\mathbb D\setminus C\subset\overline U_*$, and (R1) holds. Also $R_0\ge1-1.05\eta$ and, since $|\partial_\theta|e(\theta)||\le|(\nu+i\tau)'|\le0.052$, $R_0$ is Lipschitz with constant $\frac{0.052}{1-0.053}\le0.055$.

**5.3. (R2) with $k=0.08$.** Let $x\in C$, $y=T(x)$, and suppose $\gamma_x(t_*)\in U$. For $\xi=\gamma_x(t)$, $0\le t\le1$: $|\xi-y|\le1.05\eta$ and $|\xi-\gamma_x(t_*)|\le1.05\eta$, so $|\xi|\ge1-2.1\eta$, $y\cdot\frac\xi{|\xi|}\ge|\xi|-|\xi-y|\ge1-3.15\eta$, and
$$V(x)\cdot\tfrac\xi{|\xi|}\ge0.99\eta(1-3.15\eta)-0.05\eta\ge0.9\eta,\qquad\bigl|V(x)\cdot\tfrac{i\xi}{|\xi|}\bigr|\le\eta\,\tfrac{|(y-\xi)\cdot i\xi|}{|\xi|}+0.05\eta\le0.061\eta .$$
So $f(t)=|\gamma_x(t)|-R_0(\arg\gamma_x(t))$ has $f'\ge0.9\eta-0.055\cdot\frac{0.061\eta}{1-2.1\eta}\ge0.89\eta>0$, $f(0)\le0<f(t_*)$. Let $t_1$ be its zero, $\gamma_x(t_1)=e(\theta_1)$. For $t\ge t_1$, $R_0\le|\gamma_x(t)|\le1$, so $\gamma_x(t)\in\overline U_*$. The segment $[x,e(\theta_1)]$ lies in $C$ and has the length $t_1|V(x)|\le1.05\eta t_1$; by (5.1), $E:=V(x)-V(e(\theta_1))=V(x)-v(\theta_1)$ satisfies $|E|\le0.062\cdot1.05\eta t_1\le0.066\eta t_1$.

Let $t\in[t_1,1]$, $u=t-t_1$, $\gamma_x(t)=\Phi(\theta,\lambda)$, $p=\theta-\theta_1\in(-\pi,\pi]$, $q=\lambda-u$. The equation $e^{i\theta}-(1-\lambda)v(\theta)=e^{i\theta_1}-(1-u)v(\theta_1)+uE$, multiplied by $e^{-i\theta_1}$, reads
$$(e^{ip}-1)-(1-\lambda)e^{-i\theta_1}(v(\theta)-v(\theta_1))+q\,(\nu+i\tau)(\theta_1)=ue^{-i\theta_1}E .$$
First, $|e^{ip}-1|\le3\cdot1.05\eta$, so $|p|\le3.2\eta$ and $|e^{ip}-1-ip|\le\frac{p^2}2\le0.016|p|$. Next, $|v'|=|(\nu+i\tau)'+i(\nu+i\tau)|\le0.063$. The imaginary part gives $|p|\le(0.016+0.063)|p|+0.05\eta|q|+|E|$, so $|p|\le0.055\eta|q|+1.09|E|$. The real part gives $0.94\eta|q|\le0.079|p|+|E|\le0.005\eta|q|+1.09|E|$, so $|q|\le1.17|E|/\eta\le0.078t_1$, and $|p|\le0.005\eta t_1+0.072\eta t_1\le0.08\eta t_1$. This is (R2) with $k=0.08$.

**5.4. The gain.** $a(\theta)=\frac12(1+\cos N\theta)$ has the Lipschitz constant $\frac N2$, so $L=\frac12$, $(L+2)k=0.2\le2$. By (5.2), $r_1-r_0\ge\nu\tau'-\tau\nu'=\operatorname{Im}\bigl(\overline{(\nu+i\tau)}(\nu+i\tau)'\bigr)=-\frac\eta{1+\eta}\operatorname{Im}w'+\operatorname{Im}(\bar ww')$. Since $|\bar ww'|\le0.05\eta\cdot0.052\le0.0026\eta$ and $\int_0^{2\pi}a=\pi$,
$$\int_0^{2\pi}a(r_1-r_0)\,d\theta\ge-\frac\eta{1+\eta}\int_0^{2\pi}a\operatorname{Im}w'\,d\theta-0.0082\eta=-\frac\eta{1+\eta}\cdot\frac N2\int_0^{2\pi}\sin(N\theta)\operatorname{Im}w\,d\theta-0.0082\eta .$$
From $z_\theta=e^{i\theta}(\frac1\sigma+\frac12w)$ we get the exact formula $w=2\alpha\eta\,e^{-iN\theta}\bigl(\frac1\sigma+\frac12\bar w\bigr)^{N-1}=2\alpha\eta\,b_Ne^{-iN\theta}(1+\frac\sigma2\bar w)^{N-1}$, $b_N=\sigma^{-(N-1)}\in[e^{-1},1]$. As $|\frac\sigma2\bar w|\le0.0253\eta$, $|(1+\frac\sigma2\bar w)^{N-1}-1|\le e^{0.0253}-1\le0.026$. So $\operatorname{Im}w=-2\alpha\eta b_N\sin(N\theta)+w_4$, $|w_4|\le0.0013\eta b_N$, and with $\int_0^{2\pi}\sin^2N\theta=\pi$, $\int_0^{2\pi}|\sin N\theta|=4$,
$$-\frac N2\int_0^{2\pi}\sin(N\theta)\operatorname{Im}w\,d\theta\ge b_N(\alpha\pi-0.0026)\ge\frac{0.0759}e\ge0.0279 .$$
Hence $\int a(r_1-r_0)d\theta\ge0.99\cdot0.0279\eta-0.0082\eta\ge0.019\eta$. By (3.3), $|U|=\pi(1-s)$ and $1-s\le2\eta$,
$$\frac1\pi\int_U\beta\,dy\ge\delta(1-s)+\frac{\varepsilon}{6\pi}0.019\eta\ge(\delta+5\cdot10^{-4}\varepsilon)(1-\mu(C)).\tag{5.3}$$

**5.5.** Lemma B applies with $\ell(y)=|y|$, because $\frac d{dt}|\gamma_x(t)|=V(x)\cdot\frac{\gamma_x(t)}{|\gamma_x(t)|}\ge0.9\eta$. This proves Theorem 2 for $n=2$, with the compact cores $C=C_N$. ∎

## 6. Compact cores, higher dimension, and the corollary

**Knothe, $n\ge2$.** Fix $N\ge1000$ and $\delta$, let $C,T$ be as in §4 and let $B,\vartheta$ be from Lemma B with $\eta_1=10^{-4}\varepsilon\eta$. For an integer $j>3N$ (so $\frac1j<\min h$) put $C_j=C\cap[\frac1j,1-\frac1j]^2$, $Q_j=[\frac1j,1-\frac1j]^{n-2}$ and $C^{(j)}=C_j\times Q_j$, a compact subset of $(0,1)^n$. The Knothe map from $\mu_{C^{(j)}}$ to $\mu$ is $(T_1^{(j)}(x_1),T_2^{(j)}(x_1,x_2),\iota_j(x_3),\dots,\iota_j(x_n))$ with
$$T_1^{(j)}(x_1)=\frac{\int_{1/j}^{x_1}(1-\frac1j-h)}{\int_{1/j}^{1-1/j}(1-\frac1j-h)},\qquad T_2^{(j)}(x)=\frac{x_2-h(x_1)}{1-\frac1j-h(x_1)},\qquad\iota_j(t)=\frac{t-1/j}{1-2/j}.$$
It is continuous on $C^{(j)}$, and $\tilde T_j=(T_1^{(j)},T_2^{(j)})\to T$ uniformly on $C_j$ as $j\to\infty$. For large $j$, $\sup_{C_j}|\tilde T_j-T|\le\vartheta$, so Lemma B gives (I) for $B$ and $\tilde T_j$ on $C_j$. Let $B'=B\times(0,1)^{n-2}$, $x=(x',x'')\in C^{(j)}$ and $\gamma(t)$, $0\le t\le1$, the segment from $x$ to its image. $\gamma(t)\in B'$ iff the projection $\gamma'(t)$ to the first two coordinates belongs to $B$, and $\gamma'$ is the segment from $x'\in C_j$ to $\tilde T_j(x')$ with the same parameter. So $|\{t\le t':\gamma(t)\in B'\}|\le\delta t'$ for all $t'$ (if $\tilde T_j(x')=x'$ the left side is $0$, as $x'\notin B$), and $B'$ satisfies (I). Finally $\mu(B')=|B|\ge(\delta+4\cdot10^{-4}\varepsilon)\eta$ and $1-\mu(C^{(j)})\to\eta$ as $j\to\infty$; so for large $j$, $\mu(B')\ge(\delta+3\cdot10^{-4}\varepsilon)(1-\mu(C^{(j)}))$, and $1-\mu(C^{(j)})\le2/N$ if $j$ is large. This is Theorem 1 with $C_N=C^{(j)}$, $j=j(N,\delta,n)$, and $c=10^{-4}$, since $\varepsilon=\frac12\min(\delta,1-\delta)$.

**Brenier, $n\ge3$.** Let $C$, $T$, $B$ be as in §5 (with $\eta_1$ small), $C^{(j)}=C\times Q_j$, $K=\mathbb D\times(0,1)^{n-2}$. The map $(x',x'')\mapsto(T(x'),\iota_j(x_3),\dots,\iota_j(x_n))$ is the gradient of a convex function and pushes $\mu_{C^{(j)}}$ to $\mu$. The rest is as before. ∎

**Corollary 3.** $\varphi=\varphi_{\kappa,\delta}$ is of class $C^2$ near $1$, $\varphi(1)=1$, $\varphi'(1)=\delta$; so $1-\varphi(1-h)=\delta h+O(h^2)$, $h\to0$. With $A=K\setminus B_N$ and $h=1-\mu(C_N)\to0$, $1-\mu(A)=\mu(B_N)\ge(\delta+c\min(\delta,1-\delta))h>1-\varphi(1-h)$ for large $N$. ∎

*Remark.* The same argument shows that (I) for these plans does not imply any inequality $\mu(A)\ge\psi(\mu(C))$ with $\psi(1)=1$ and $\psi'(1)=\delta$.

## 7. The plan that is optimal for the cost $|x-y|$ (recalled)

Let $\mu$ be $\kappa$-concave on $\mathbb R^n$ with a smooth positive density on an open convex set $K$ and $\int|x|d\mu<\infty$, let $C\subset K$ be relatively closed, $s=\mu(C)\in(0,1)$. Among the optimal maps from $\mu_C$ to $\mu$ for the cost $|x-y|$ take the one that is monotone along the transport rays. By Klartag's theorem with the guiding function $\mathbf 1_C/s-1$ the measure $\mu$ disintegrates along the rays into $\kappa$-concave one-dimensional measures, each of which gives the mass fraction $s$ to $C$; on each ray the map is the monotone map from the normalized restriction to $C$ onto the whole. So Theorem R of the second pass (dimension one) applies on each ray, and condition (I) along the segments of this one plan implies $\mu(A)\ge\varphi_{\kappa,\delta}(s)$. This was proved and checked in the second pass (`constructor_B.md`, K′; `audit_hostile_B.md`, §7; blind reconstruction R5), with the credits given there: the route is that of Klartag and Tsuji. The second pass did not count it as an answer, since it is a localization argument. We only point out the contrast: in every dimension $n\ge2$, condition (I) is sufficient for this plan and insufficient for the Knothe and Brenier plans.

*Consistency.* In the examples of §§4, 5 the density $\rho$ changes along many boundary segments by a relative amount of order $\alpha$, although $1-s$ is much smaller. On a needle this is impossible in the harmful direction: a $\kappa$-concave density with the fixed mass fraction $s$ in $C$ can increase along the part outside $C$ only by a factor $1+O(1-s)$ (compare the share condition in Lemma C4 of the third pass). So the gain used in §§4, 5 is not available for the plan of this section.

## 8. Sanity checks

1. $\varepsilon=0$: $\beta=\delta$ gives $\mu(B)=\delta(1-s)$, no violation. The violation needs $a(r_1-r_0)$ to have a positive integral of the first order in $1-s$; in dimension one $r_1=r_0$.
2. For the uniform square the sum $\int(r_1-r_0)\le2(1-\sqrt s)^2$ is always small (third pass, C6), so $a$ must be nonconstant; indeed for $a\equiv1$ the gain is $O((1-s)^2)$.
3. Slack: on a segment that spends the time $t_1$ in $C$ the constraint is $\int\le\delta t'$ although only $t'-t_1$ is spent in $U$. This is why interior segments are harmless, and why no combs are needed.
4. *Numerics* (`code_A/`, evidence only). `knothe_check.py`: for $\delta=0.5$, amplitude $0.05$, $\eta=1/400$ the relative gain is $3.19\cdot10^{-4}$, the room $1-\varphi_{1/2,\delta}(s)-\delta(1-s)$ divided by $1-s$ is $1.56\cdot10^{-4}$, and no constraint is violated on 320 segments for each of ten offsets (up to the discretization error $10^{-9}$). `brenier_check.py`: for $\delta=0.3$, amplitude $0.1$, $\eta=1/300$: gain $4.3\cdot10^{-4}$, room $3.5\cdot10^{-4}$, no violation; $\det DS\cdot\sigma^2=1$ and $DS$ symmetric to $10^{-10}$. `constants_check.py`: all constants of §§4, 5 for $\alpha=1/40$.

## 9. Match with the sheet, and what stays open

*Verbatim question:* "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one." Dimension one was answered in the second pass. For $n\ge2$ the sheet lists as open "a transference-plan proof for $n\ge2$ in general (for example, the Knothe plan without the monotonicity of the density along its rays)". The example is now refuted: with the information (I) the Knothe plan does not give the sharp inequality, and neither does the Brenier plan. The plan for the cost $|x-y|$ does.

*Open:* whether a proof through the Knothe map can work if one also uses the $\delta$-property along suitable segments that are not transport segments of the plan.

## 10. Literature and novelty

*Searched* (first, second and third pass, and the literature sweeps of December 2026): citing works of Bobkov--Nazarov, Fradelizi, Klartag, Tsuji; arXiv and web queries on "dilation inequality", "transport proof", "transference plan". Nobody studies which plans carry enough information. *Read for this note:* the project's NOTE, constructor and audit files of the target `dilation-transport`, and the open problems in its paper.
*Tools:* the explicit planar maps in §5 are the classical parametrization (Jörgens) of the solutions of $\det D^2\psi=1$ by holomorphic functions.
*Verdict:* Theorems 1, 2 and Corollary 3: NEW AS FAR AS WE CAN TELL. §7: KNOWN in substance.

## 11. The steps an auditor should attack hardest

1. (R2) in §4.3 and §5.3: the deviations of $\lambda$ and $\theta$ must be bounded by constants times $t_1$ (not only by small constants), since the slack is $\delta t_1$.
2. Lemma B: the initial pieces with small $t'$ (the set $B$ avoids a neighbourhood of $\partial C$), and the uniformity in $x$.
3. §4.4 and §5.4: the sign and the size of $\int a(r_1-r_0)$.
4. §5.1: that $T$ is the Brenier map ($DS$ symmetric, positive definite, constant determinant, convex domain $\mathbb D$).
5. §6: compact cores for the Knothe map.

## 12. Proposed sheet text (LaTeX), to be added under "Our progress"

```latex
\item[(v)] \emph{Dimension $n\ge2$: which plans carry enough information} (eighteenth pass). Let $\mu$ be the uniform measure on a convex body,
$C$ a compact set, $T$ a map that pushes $\mu(\cdot\cap C)/\mu(C)$ to $\mu$, and suppose that a set $A\supset C$ has density at least $1-\delta$
on every initial piece $[x,y]$ of every transport segment $[x,T(x)]$, $x\in C$. In dimension one, for the monotone map, this gives the sharp
inequality (item (iv)). For every $n\ge2$ and every $\delta\in(0,1)$ it does not, if $T$ is the Knothe map (example: a cube) or the Brenier map
(example: a disc times a cube): there are such sets with $\mu(C)\to1$ and
$1-\mu(A)\ge(\delta+c_\delta)(1-\mu(C))$, $c_\delta>0$, whereas the sharp inequality would give $1-\mu(A)\le\delta(1-\mu(C))+O((1-\mu(C))^2)$. This
answers in the negative the question, raised in the paper quoted below, whether item (iv) extends to these maps; in particular the monotonicity
hypothesis for the planar Knothe plans in (iv) cannot be dropped. For the map that is optimal for the cost $|x-y|$ and monotone along its rays the
condition is sufficient in every dimension; this is the needle decomposition argument mentioned in (iv). \emph{Idea of the examples:} $C$ is the
complement of a thin layer of thickness $\eta$ whose inner boundary has ripples of wave length about $\eta$. The density $\delta$ on the layer
satisfies the condition, with equality on the segments from $\partial C$ and with slack on the others. One adds
$\varepsilon a(\theta)(2\lambda-1)$, where $\lambda$ is the time on the segment from the boundary point with the parameter $\theta$ and
$a\ge0$; this respects the condition, and it increases the total mass by $\frac{\varepsilon}{6}\int a\,(r_1-r_0)\,d\theta$, where $r_0$, $r_1$ are the
densities of the family of segments at $\lambda=0$, $1$. The ripples make $r_1-r_0$ change its sign, and $a$ is placed where it is positive. For
the Brenier map the example is explicit, by means of the representation of the solutions of $\det D^2\psi=\mathrm{const}$ in the plane by
holomorphic functions.
```
and in the paragraph "Open": *replace* "a transference-plan proof for $n\ge2$ in general (for example, the Knothe plan without the monotonicity of the density along its rays)" *by* "whether a proof through the Knothe or the Brenier map is possible if one also uses the $\delta$-property along segments that are not transport segments; with transport segments alone it is impossible by (v)".

## 13. Errata after the audit (22 December 2026)

Both checks are positive (`AUDIT.md`); no argument changes. The text above is left as it was audited (md5 329c37156c1a0f1fa22194b15d56dd92) and is to be read with these corrections. The status line in §0 ("not yet audited") is out of date.

- **F1** (§6). "$\gamma(t)\in B'$ iff $\gamma'(t)\in B$" holds for $t<1$. For $t=1$ the point $\gamma(1)$ can lie on the boundary of $K$; this is one parameter, of measure $0$.
- **F2** (§5.3). Reason for $|e^{ip}-1|\le3\cdot1.05\eta$: since $E=V(x)-v(\theta_1)$, the equation reads $e^{i\theta}-e^{i\theta_1}=(1-\lambda)v(\theta)-v(\theta_1)+uV(x)$, and each of the three terms is at most $1.05\eta$.
- **F3** (§0, §1, §12). The answer to the two open problems of the paper holds for every $\kappa\le1/n$, since the uniform measure on a convex body in $\mathbb R^n$ is $\kappa$-concave only for these $\kappa$. For $1/n<\kappa\le1$ Corollary 3 is an inequality between the numbers $\mu(A)$ and $\varphi_{\kappa,\delta}(\mu(C))$ only.
- **F4** (§9). Third open problem of the paper (`prob:other-kappa`): condition (I) contains the condition on whole segments ($y=T(x)$). So this weaker condition does not suffice either, for the Knothe map of the uniform measure on $(0,1)^n$, $n\ge2$, $\kappa\le1/n$. The part of that problem about measures on the line with $\kappa\ne0$ stays open.
- **F5** (§0, §9, §12). The map that is optimal for $|x-y|$ is to be defined needle by needle for one fixed guiding function; the statement needs a smooth positive density and a finite first moment. It is known in substance and is a localization argument, so it is not an answer to the question of the source. "Impossible with transport segments alone" means: condition (I) is not enough. $c_\delta=c\min(\delta,1-\delta)$ with $c$ absolute; the constant in $O(\cdot)$ depends on $\kappa$ and $\delta$. The Knothe map is taken in the coordinates of the cube. Open are also proofs through other maps, not only through other segments.
- **F6** (§6). $C_N$ is the closure of its interior, so the continuous representative of the map on $C_N$ is unique.
- **Addition.** The Brenier map fails on the cube $(0,1)^n$ too: `blind_reconstruction_A.md`, Section 7. The text that is valid for the sheet is the one in `problems/N105-*/problem.tex`; §12 above is superseded.

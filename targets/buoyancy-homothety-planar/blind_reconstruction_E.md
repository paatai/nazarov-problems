Curated by Paata Ivanisvili

# Blind reconstruction (level 2): bodies of buoyancy in the plane that are affine images of the body

Monday 21 December 2026, Pacific time. Source of the statements: `blind_statements_E.md` only. No literature search was made.

## Verdicts

| Claim | Verdict | Where, remarks |
|---|---|---|
| Theorem D | **VALID, complete own proof** | Section 7. For all invertible `T` (also `det T < 0`) and all `delta` between `0` and the area of `K`; the regularity of `K` is proved from the equation. |
| Theorem E | **VALID, complete own proof** | Section 6. Equality holds also for every ellipse, so "only if" is "if and only if". |
| Lemma 1 | **VALID, complete own proof** | Section 1. True for every convex body `K`. |
| Lemma 2 | **VALID, complete own proof** | Section 2. True for every convex body `K`. |
| Lemma 3 | **VALID, complete own proof** | Sections 4 and 5. The formula for `a''` and the monotonicity of `G` are true for every convex body; the value of `G(0+)` uses `h_K` in `C^2`, `R > 0`. |

No theorem is imported except textbook facts (dominated convergence, compactness in `W^{1,2}` of the circle, area formula by the support function). Minkowski's inequality is needed for a function `t` that is not a support function; Section 3 contains a proof of this version with the equality case.

## 0. Conventions and basic facts

$e=e(\theta)$, $e'=(-\sin\theta,\cos\theta)$, $e''=-e$; $u\times v=\det(u,v)$, so $e\times e'=1$. $D$ is the diameter of $K$. Integrals without limits are over $[0,2\pi]$. For $f,g\in W^{1,2}(S^1)$ put
$$V[f,g]=\int (fg-f'g')\,d\theta .$$
$V$ is symmetric; $V[f,g]=\int (f+f'')g$ if $f\in C^2$; $V[f,\langle v,e\rangle]=0$ for all $f$ and all $v\in\mathbb R^2$. If $f\in C^2$ is the support function of a convex body $M$, then $|M|=\frac12V[f,f]$.

**(0.1) Continuity.** Let $w(\tau,\theta)$ be the length of the chord $K\cap\{\langle y,e\rangle=\tau\}$. On the open set $U$ of the lines that meet $\operatorname{int}K$, the endpoints of the chord depend continuously on the line. Indeed, for $p\in\operatorname{int}K$ and a unit vector $u$ let $r(p,u)=\max\{r:p+ru\in K\}$. If $(p_n,u_n)\to(p,u)$, then every limit point of $r(p_n,u_n)$ is $\le r(p,u)$ because $K$ is closed, and it is $\ge r(p,u)$ because $p+ru\in\operatorname{int}K$ for $0\le r<r(p,u)$. So $r$ is continuous, and a line near a line through $p$ passes through a point near $p$. Hence $w$ is continuous and positive on $U$.

The area $S(\tau,\theta)=|K\cap\{\langle y,e\rangle\ge\tau\}|$ is continuous in $(\tau,\theta)$ (dominated convergence), and $S_\tau=-w<0$ on $U$; for fixed $\theta$ it decreases on $U$ from $|K|$ to $0$. So for $0<s<|K|$ the number $t(s,\theta)$ exists, is unique, and its line meets $\operatorname{int}K$. If $(s_n,\theta_n)\to(s,\theta)$ and $\tau$ is a limit point of $t(s_n,\theta_n)$, then $S(\tau,\theta)=s$, so $\tau=t(s,\theta)$. Thus $t$ is continuous on $Q=(0,|K|)\times S^1$. Write the endpoints of the chord as
$$x^\pm(s,\theta)=t\,e+\bigl(m\pm\tfrac l2\bigr)e' ;$$
$te+me'$ is the midpoint of the chord. Then $l,m,x^\pm$ are continuous on $Q$, $l>0$, and $t_s=-1/l$ (inverse function theorem for $S(\cdot,\theta)$).

**(0.2) $\Phi(s,\cdot)$ is the support function of $sB_s(K)$.** Let $P(s,\theta)=\int_{C_s(\theta)}y\,dy$; so $\Phi=\langle P,e\rangle$. $P$ is continuous on $Q$, because $t$ is continuous (dominated convergence). If $A\subset K$, $|A|=s$, $C=C_s(\theta)$, then
$$\int_C\langle y,e\rangle dy-\int_A\langle y,e\rangle dy=\int_{C\setminus A}(\langle y,e\rangle-t)dy+\int_{A\setminus C}(t-\langle y,e\rangle)dy\ \ge 0,$$
with equality only if $A=C$ up to a null set. With $A=C_s(\theta')$: $\langle P(s,\theta'),e(\theta)\rangle\le\Phi(s,\theta)$, with equality only if $P(s,\theta')=P(s,\theta)$. So the convex hull of the closed curve $P(s,\cdot)$ has the support function $\Phi(s,\cdot)$, and its only boundary point with the outer normal $e(\theta)$ is $P(s,\theta)=s\cdot(\text{centroid of }C_s(\theta))$. This convex hull is $sB_s(K)$; in particular $B_s(K)$ is well defined.

**(0.3) Complementary caps.** $K\setminus C_s(\theta)$ is the cap $C_{|K|-s}(\theta+\pi)$ up to a null set. If the centroid of $K$ is $0$, then $P(|K|-s,\theta+\pi)=-P(s,\theta)$, that is
$$(|K|-s)\,B_{|K|-s}(K)=-\,s\,B_s(K).$$
A translation of $K$ by $v$ translates $B_s(K)$ by $v$. So for every $K$ the body $B_{|K|-s}(K)$ is the image of $B_s(K)$ under a map $x\mapsto -\lambda x+b$, $\lambda>0$, and $a(|K|-s)=a(s)$.

## 1. Lemma 1 (every convex body $K$)

**Claim.** On $Q$: $\Phi_s=t$, $\Phi_{ss}=-1/l$, $\Phi+\Phi_{\theta\theta}=l^3/12$, and also
$$t_\theta=m,\qquad P_\theta=\tfrac{l^3}{12}e',\qquad P_s=te+me',\qquad \Phi_\theta=\langle P,e'\rangle,\qquad \Phi_{\theta s}=t_\theta. \tag{1.1}$$

*Proof.* Let $M(\tau,\theta)$ be the midpoint of the chord at the level $\tau$. Then $P(s,\theta)=\int_{t(s,\theta)}^{h_K(\theta)}w(\tau,\theta)M(\tau,\theta)d\tau$, so $P_s=-w(t,\theta)M(t,\theta)t_s=M(t,\theta)=te+me'$. Hence $\Phi_s=\langle P_s,e\rangle=t$ and $\Phi_{ss}=t_s=-1/l$.

Fix $s,\theta$ and let $0<|\varepsilon|<\pi/2$, $\varepsilon\to0$. Use the coordinates $y=(t+v)e+ue'$ with $t=t(s,\theta)$. Since $e(\theta+\varepsilon)=\cos\varepsilon\,e+\sin\varepsilon\,e'$, a point $y\in K$ is in $C_s(\theta+\varepsilon)$ if and only if
$$v\ge v_\varepsilon(u):=(q_\varepsilon-u)\tan\varepsilon,\qquad q_\varepsilon:=\frac{t(s,\theta+\varepsilon)-t(s,\theta)\cos\varepsilon}{\sin\varepsilon}.$$
For a continuous function $g$ (and $1_K$ in the coordinates $(u,v)$) the substitution $v=zv_\varepsilon(u)$ gives
$$\int_{C_s(\theta+\varepsilon)}g\,dy-\int_{C_s(\theta)}g\,dy=-\int\!\!\int_0^1(g1_K)(u,zv_\varepsilon(u))\,v_\varepsilon(u)\,dz\,du. \tag{1.2}$$
Let $[u_-,u_+]$ be the range of $u$ on $K$. Take $g=1$; the left side of (1.2) is $0$. If $q_\varepsilon\notin[u_-,u_+]$, then $v_\varepsilon$ has a constant sign and no zero on $[u_-,u_+]$, and the right side is not $0$, because the points $(u,0)$ of the open chord are interior points of $K$. So $q_\varepsilon\in[u_-,u_+]$ is bounded. Let $q$ be a limit point of $q_\varepsilon$ for $\varepsilon\to0$. Along the corresponding sequence $-v_\varepsilon(u)/\varepsilon\to u-q$ uniformly on $[u_-,u_+]$, and $1_K(u,zv_\varepsilon(u))\to1$ if $|u-m|<l/2$ (interior points), $\to0$ if $|u-m|>l/2$ (points outside the closed set $K$). Divide (1.2) by $\varepsilon$; dominated convergence gives
$$0=\int_{m-l/2}^{m+l/2}(u-q)du=l\,(m-q).$$
So $q=m$, $q_\varepsilon\to m$, and this means $t_\theta=m$. With $g(y)=y$ in (1.2) we get $P_\theta=\int_{m-l/2}^{m+l/2}(te+ue')(u-m)du=\frac{l^3}{12}e'$. Finally $\Phi_\theta=\langle P_\theta,e\rangle+\langle P,e'\rangle=\langle P,e'\rangle$, $\Phi_{\theta\theta}=\langle P_\theta,e'\rangle-\langle P,e\rangle=\frac{l^3}{12}-\Phi$, and $\Phi_{\theta s}=\langle P_s,e'\rangle=m=t_\theta$. $\square$

**Consequence (regularity of the body of buoyancy).** For every convex body $K$ and every $0<s<|K|$ the support function $\Phi(s,\cdot)/s$ of $B_s(K)$ is in $C^2(S^1)$, and its radius of curvature $l(s,\theta)^3/(12s)$ is continuous and positive. The functions $\Phi,\Phi_\theta,t,t_\theta,t_s$ are continuous on $Q$.

## 2. Lemma 2 (every convex body $K$)

Fix $s\in(0,|K|)$.

**Step 1: $x^\pm(\theta)$, $m$, $l$ are Lipschitz in $\theta$.** Put $c_0=2\min(s,|K|-s)/D^2$. Let $x$ be an endpoint of the chord of $C_s(\theta)$ and let a support line of $K$ at $x$ be given. The chord divides the half plane of this support line into two angles $\psi_1+\psi_2=\pi$ with vertex $x$, which contain the two parts of $K$. Both parts are in the disc of radius $D$ about $x$, so $s\le\psi_1D^2/2$, $|K|-s\le\psi_2D^2/2$; hence $c_0\le\psi_i\le\pi-c_0$. Therefore:

(2.1) for every $z\in K\setminus\{x\}$ the angle at $x$ between the chord and the segment $[x,z]$ is at most $\pi-c_0$.

The lines of the caps for $\theta$ and $\theta+\varepsilon$ meet at $y_\varepsilon=te+q_\varepsilon e'$, and $y_\varepsilon\to te+me'\in\operatorname{int}K$ by Section 1. So for small $|\varepsilon|<c_0/2$ the point $y_\varepsilon$ is on both open chords. The triangle $y_\varepsilon,\ x=x^+(\theta),\ x'=x^+(\theta+\varepsilon)$ has the angle $|\varepsilon|$ at $y_\varepsilon$ (its sides at $y_\varepsilon$ have the directions $e'(\theta)$ and $e'(\theta+\varepsilon)$), and by (2.1) its angles $\beta$ at $x$ and $\beta'$ at $x'$ are at most $\pi-c_0$. So $\beta'=\pi-|\varepsilon|-\beta\ge c_0/2$, and the law of sines gives
$$|x-x'|=\frac{|x-y_\varepsilon|\sin|\varepsilon|}{\sin\beta'}\le\frac{D}{\sin(c_0/2)}|\varepsilon| .$$
This holds at every $\theta$ for all $|\varepsilon|<\varepsilon_0(\theta)$, with a constant that does not depend on $\theta$, and $x^+$ is continuous; so $x^+$ is Lipschitz with this constant. The same proof works for $x^-$. Then $m=\frac12\langle x^++x^-,e'\rangle$ and $l=|x^+-x^-|$ are Lipschitz.

**Step 2: $\frac12\int x^+\times(x^+)'d\theta=|K|$.** Let $p\in\operatorname{int}K$. For $\lambda\in[0,1]$ let $x_\lambda(\theta)$ be the endpoint in the direction $e'(\theta)$ of the chord of $K$ on the line $\langle y,e\rangle=(1-\lambda)t(s,\theta)+\lambda\langle p,e\rangle$. This line meets $\operatorname{int}K$ (its level is between two levels with this property), so $x_\lambda(\theta)\in\partial K$ is continuous in $(\lambda,\theta)$ by (0.1). Since $x_0=x^+$ and $x_1(\theta)=p+r(\theta)e'(\theta)$ with $r>0$, the curve $x^+$ has the winding number $1$ about $p$. In polar coordinates about $p$: $x^+(\theta)-p=\varrho(\varphi(\theta))\,e(\varphi(\theta))$, where $\varrho$ is the continuous positive radial function of $K-p$, $\varphi$ is Lipschitz, $\varphi(\theta+2\pi)=\varphi(\theta)+2\pi$. So
$$\tfrac12\int(x^+-p)\times(x^+)'d\theta=\tfrac12\int\varrho(\varphi(\theta))^2\varphi'(\theta)d\theta=\tfrac12\int_{\varphi(0)}^{\varphi(0)+2\pi}\varrho^2d\varphi=|K|,$$
and $\int p\times(x^+)'d\theta=0$.

**Step 3: computation.** From $x^+=te+(m+\frac l2)e'$ and $t_\theta=m$ we have for almost every $\theta$
$$(x^+)'=-\tfrac l2\,e+\bigl(t+m'+\tfrac{l'}2\bigr)e',$$
$$x^+\times(x^+)'=t\bigl(t+m'+\tfrac{l'}2\bigr)+\tfrac l2\bigl(m+\tfrac l2\bigr)=t^2+tm'+\tfrac12(tl)'+\tfrac{l^2}4 .$$
Since $\int tm'=-\int t_\theta m=-\int t_\theta^2$, integration and Step 2 give
$$\tfrac12\int(t^2-t_\theta^2)d\theta+\tfrac18\int l^2d\theta=|K| .\qquad\square$$

## 3. Minkowski's inequality for functions that are not support functions

**Proposition 3.** Let $f\in C^2(S^1)$ be the support function of a convex body $M$ with interior points, and $\rho=f+f''>0$. Then for every $g\in W^{1,2}(S^1)$
$$V[f,g]^2\ge V[f,f]\,V[g,g],$$
with equality if and only if $g=cf+\langle v,e\rangle$ with $c\in\mathbb R$, $v\in\mathbb R^2$.

*Proof.* Replacing $f$ by $f+\langle v,e\rangle$ changes neither $\rho$, $V[f,g]$, $V[f,f]$ nor the equality condition; so let $0\in\operatorname{int}M$, $f>0$. Let $Q(g)=-V[g,g]=\int(g'^2-g^2)$.

(a) *If $\int\rho g=0$, then $Q(g)\ge0$, with equality only for $g=\langle v,e\rangle$.* Let $\mu$ be the infimum of $Q(g)$ under the conditions $\int\rho g=0$, $\int\frac\rho fg^2=1$. A minimizing sequence is bounded in $L^2$, hence in $W^{1,2}$; a subsequence converges weakly in $W^{1,2}$ and uniformly, the conditions pass to the limit, and $Q$ is weakly lower semicontinuous. So $\mu$ is attained at some $g_0$, and with multipliers
$$\int(g_0'\eta'-g_0\eta)=\mu\int\tfrac\rho fg_0\eta+\nu\int\rho\,\eta\qquad\text{for all }\eta\in W^{1,2}$$
(the two conditions are independent at $g_0$, because $g_0=\mathrm{const}\cdot f$ contradicts $\int\rho g_0=0$; the first multiplier is $\mu$: take $\eta=g_0$). For $\eta=f$ the left side is $-V[f,g_0]=-\int\rho g_0=0$ and the right side is $0+\nu\int\rho f$, where $\int\rho f=2|M|>0$. So $\nu=0$, $g_0\in C^2$ and $g_0''+g_0=-\mu\frac\rho fg_0$.

Suppose $\mu<0$. As $\int\rho g_0=0$ and $g_0\not\equiv0$, $g_0$ changes sign; its zeros are simple, so there are finitely many, at least two, and one of the arcs between neighbouring zeros, $(\alpha,\beta)$, has length $\le\pi$. Let $g_0>0$ on it (otherwise take $-g_0$). Then
$$0<\int_\alpha^\beta|\mu|\tfrac\rho fg_0\sin(\theta-\alpha)d\theta=\int_\alpha^\beta(g_0''+g_0)\sin(\theta-\alpha)d\theta=\bigl[g_0'\sin(\theta-\alpha)-g_0\cos(\theta-\alpha)\bigr]_\alpha^\beta=g_0'(\beta)\sin(\beta-\alpha)\le0,$$
a contradiction. So $\mu\ge0$, which is the inequality. If $g\ne0$, $\int\rho g=0$ and $Q(g)=0$, then $\mu=0$ and a multiple of $g$ is a minimizer; so $g''+g=0$, $g=\langle v,e\rangle$.

(b) *General $g$.* Let $c=V[f,g]/V[f,f]$ and $g_1=g-cf$. Then $\int\rho g_1=V[f,g_1]=0$, so by (a) $V[g,g]=c^2V[f,f]+V[g_1,g_1]\le c^2V[f,f]=V[f,g]^2/V[f,f]$, with equality only if $g_1=\langle v,e\rangle$. The converse is clear. $\square$

## 4. Lemma 3: the formula for $a''$ and the monotonicity (every convex body $K$)

Put $I(s)=\int l(s,\theta)^2d\theta$. By (0.2) and Lemma 1, $a(s)=|sB_s(K)|=\frac12V[\Phi,\Phi]$. It is positive, because $P_\theta=\frac{l^3}{12}e'$ shows that the curve $P(s,\cdot)$ is not in a line.

**Derivatives.** By (1.1), $\Phi_s=t$, $\Phi_{\theta s}=t_\theta$, and $t,t_\theta$ are continuous on $Q$. So $(\Phi(s+\eta,\cdot)-\Phi(s,\cdot))/\eta\to t(s,\cdot)$ in $C^1(S^1)$ for $\eta\to0$, and
$$a'=V[\Phi,t]=\int t\,(\Phi+\Phi_{\theta\theta})d\theta=\tfrac1{12}\int t\,l^3d\theta .$$
Next, as $\Phi(s,\cdot)\in C^2$,
$$\frac{a'(s+\eta)-a'(s)}\eta=V\Bigl[\frac{\Phi(s+\eta,\cdot)-\Phi(s,\cdot)}\eta,\,t(s+\eta,\cdot)\Bigr]+\int\frac{l(s,\theta)^3}{12}\cdot\frac{t(s+\eta,\theta)-t(s,\theta)}\eta\,d\theta .$$
For $\eta\to0$ the first term tends to $V[t,t]$, since $t(s+\eta,\cdot)\to t(s,\cdot)$ in $C^1(S^1)$, and the second to $\int\frac{l^3}{12}\cdot(-\frac1l)$, since $t_s=-1/l$ is continuous on $Q$. So $a\in C^2((0,|K|))$ and
$$a''=V[t,t]-\tfrac1{12}I . \tag{4.1}$$
Lemma 2 says
$$V[t,t]=2|K|-\tfrac14I. \tag{4.2}$$
Together: $a''=2|K|-\frac13I$.

**The defect.** Let
$$\mathcal D(s)=V[\Phi,t]^2-V[\Phi,\Phi]V[t,t]=a'^2-2a\,V[t,t] .$$
By Proposition 3 with $f=\Phi(s,\cdot)$ (here $\rho=l^3/12>0$) and $g=t(s,\cdot)\in C^1$: $\mathcal D(s)\ge0$, and $\mathcal D(s)=0$ if and only if $t(s,\cdot)=c\,\Phi(s,\cdot)+\langle v,e\rangle$ for some $c,v$.

**$a'>0$ on $(0,|K|/2)$ and $a'(|K|/2)=0$.** By (0.3), $a(|K|-s)=a(s)$, so $a'(|K|/2)=0$. If $a'(s_0)=0$ for some $s_0\in(0,|K|)$, then $\mathcal D(s_0)\ge0$ gives $V[t,t]\le0$ at $s_0$, and by (4.1) $a''(s_0)\le-\frac1{12}I(s_0)<0$. So at every zero $a'$ changes its sign from $+$ to $-$, and the zeros are isolated. Two neighbouring zeros $s_1<s_2$ are impossible: $a'<0$ just after $s_1$ and $a'>0$ just before $s_2$ would give one more zero between them. So $|K|/2$ is the only zero, and $a'>0$ on $(0,|K|/2)$.

**$G$ is non-increasing.** For $G=(\frac12a'^2-2|K|a)a^{-4/3}$,
$$G'=a'a^{-7/3}\Bigl[a\,a''-2|K|a-\tfrac23a'^2+\tfrac83|K|a\Bigr]=a'a^{-7/3}\Bigl[a\bigl(a''+\tfrac23|K|\bigr)-\tfrac23a'^2\Bigr].$$
By (4.1) and (4.2), $|K|=\frac12V[t,t]+\frac18I$ and $a''+\frac23|K|=V[t,t]-\frac1{12}I+\frac13V[t,t]+\frac1{12}I=\frac43V[t,t]$. So
$$G'=-\tfrac23\,a'\,a^{-7/3}\,\mathcal D\ \le0\quad\text{on }(0,|K|/2), \tag{4.3}$$
and $G$ is continuous on $(0,|K|/2]$. $\square$

## 5. Lemma 3: the limit $s\to0$

Now $h=h_K\in C^2$, $R=h+h''>0$; so $0<R_0\le R\le R_1$. All $o(1)$ below are uniform in $\theta$.

The point of $\partial K$ with the outer normal $e(\varphi)$ is $x(\varphi)=h(\varphi)e(\varphi)+h'(\varphi)e'(\varphi)$, and $x'(\varphi)=R(\varphi)e'(\varphi)$. So the depth of $x(\theta+\alpha)$, $0\le\alpha\le\pi$, below the support line with the normal $e(\theta)$ is $\int_0^\alpha R(\theta+\psi)\sin\psi\,d\psi$, an increasing function of $\alpha$, and similarly for $x(\theta-\beta)$. Let the chord at the depth $H$ have the endpoints $x(\theta+\alpha)$, $x(\theta-\beta)$. Then $R_0(1-\cos\alpha)\le H$, so $\alpha\to0$ uniformly for $H\to0$, and by the uniform continuity of $R$
$$H=R(\theta)(1-\cos\alpha)(1+o(1)),\qquad\alpha=\sqrt{2H/R(\theta)}\,(1+o(1)),$$
and the same for $\beta$. The length of the chord is
$$\int_{-\beta}^{\alpha}R(\theta+\psi)\cos\psi\,d\psi=R(\theta)(\alpha+\beta)(1+o(1))=2\sqrt{2R(\theta)H}\,(1+o(1)),$$
and the area of the cap is $\int_0^H$ of it: $\frac43\sqrt{2R(\theta)}\,H^{3/2}(1+o(1))$. In particular there are $c_1,H_0>0$, independent of $\theta$, such that the cap of depth $H\le H_0$ has area at least $c_1H^{3/2}$. So the depth $H(s,\theta)=h(\theta)-t(s,\theta)$ of the cap of area $s<c_1H_0^{3/2}$ is at most $(s/c_1)^{2/3}$, and $H(s,\theta)\to0$ uniformly for $s\to0$. Hence
$$\frac{l^3}{s}=\frac{8(2R)^{3/2}H^{3/2}}{\frac43(2R)^{1/2}H^{3/2}}(1+o(1))=12R(\theta)(1+o(1)),\qquad t(s,\theta)=h(\theta)+o(1). \tag{5.1}$$

Consequences for $s\to0$:

* $I(s)=(12s)^{2/3}\bigl(\Omega(K)+o(1)\bigr)$.
* $t\le\Phi/s\le h$, so $\Phi(s,\cdot)/s\to h$ uniformly: $B_s(K)\to K$ in the Hausdorff metric, $a(s)=s^2(|K|+o(1))$.
* $a'(s)=\frac1{12}\int t\,l^3d\theta=s\bigl(\int hR\,d\theta+o(1)\bigr)=s\,(2|K|+o(1))$.

Let $F=\frac12a'^2-2|K|a$. Then $F(s)\to0$ for $s\to0$, and by Section 4
$$F'=a'(a''-2|K|)=-\tfrac13a'I=-\tfrac23\,12^{2/3}|K|\,\Omega(K)\,s^{5/3}(1+o(1)).$$
Integration from $0$ gives $F(s)=-\frac23\cdot\frac38\,12^{2/3}|K|\Omega(K)s^{8/3}(1+o(1))$, and
$$G(0+)=\lim_{s\to0}F(s)a(s)^{-4/3}=-\tfrac14\,12^{2/3}\,|K|\,\Omega(K)\,|K|^{-4/3}=-\tfrac14\,12^{2/3}\,\Omega(K)\,|K|^{-1/3}.\qquad\square$$

(One needs $F$ up to the order $s^{8/3}$, while $a'^2/2$ and $2|K|a$ are of the order $s^2$; the asymptotics of $a$ and $a'$ alone are not enough. The use of $F'$ solves this.)

## 6. Theorem E

**Inequality, $0<\delta\le|K|/2$.** By (4.2), $\mathcal D(\delta)\ge0$ reads $a'^2\ge2a(2|K|-\frac14I)$, that is $\frac12a'^2-2|K|a\ge-\frac14aI$. So at $s=\delta$
$$-\tfrac14\,a^{-1/3}I\ \le\ G(\delta)\ \le\ G(0+)=-\tfrac14\,12^{2/3}\,\Omega(K)|K|^{-1/3}, \tag{6.1}$$
$$\frac{I(\delta)^3}{144\,a(\delta)}\ \ge\ \frac{\Omega(K)^3}{|K|} .$$
The radius of curvature of $B_\delta(K)$ is $l^3/(12\delta)$, so $\Omega(B_\delta(K))=(12\delta)^{-2/3}I(\delta)$, and $|B_\delta(K)|=a(\delta)/\delta^2$. Hence the left side is exactly $\Omega(B_\delta(K))^3/|B_\delta(K)|$.

**Inequality, $|K|/2<\delta<|K|$.** By (0.3), $B_\delta(K)$ is the image of $B_{|K|-\delta}(K)$ under $x\mapsto-\lambda x+b$ with $\lambda>0$. Under this map $\Omega$ is multiplied by $\lambda^{2/3}$ and the area by $\lambda^2$, so $\Omega^3/|\cdot|$ does not change, and the case $|K|-\delta<|K|/2$ applies.

**Equality.** By the last remark we may assume $0<\delta\le|K|/2$. Equality implies $G(\delta)=G(0+)$ by (6.1), so the non-increasing function $G$ is constant on $(0,\delta]$. By (4.3) and $a'>0$, $a>0$ we get $\mathcal D(s)=0$ for all $s\in(0,\delta)$. By Proposition 3
$$t(s,\theta)=c(s)\Phi(s,\theta)+\langle v(s),e(\theta)\rangle,\qquad 0<s<\delta .$$
Apply $V[\Phi,\cdot]$: $c=a'/(2a)=\lambda'/\lambda$ with $\lambda:=a^{1/2}\in C^2$. So $c\in C^1$, and $\langle v(s),e(\theta)\rangle=t-c\Phi$ is $C^1$ in $s$, thus $v\in C^1$. As $\Phi_s=t$, we get $(\Phi/\lambda)_s=\langle v/\lambda,e\rangle$. Fix $s_0\in(0,\delta)$, put $\psi=\Phi(s_0,\cdot)/\lambda(s_0)$ and $z(s)=\int_{s_0}^sv/\lambda$. Then
$$\Phi(s,\theta)=\lambda(s)\bigl[\psi(\theta)+\langle z(s),e(\theta)\rangle\bigr],\qquad 0<s<\delta. \tag{6.2}$$
So all $B_s(K)$, $0<s<\delta$, are homothetic to each other. Let $\rho=\psi+\psi''>0$. Lemma 1 gives two consequences of (6.2):
$$\tfrac1{12}l^3=\Phi+\Phi_{\theta\theta}=\lambda(s)\rho(\theta),\qquad-\frac1l=\Phi_{ss}=\lambda''(s)\psi(\theta)+\langle(\lambda z)''(s),e(\theta)\rangle .$$
At $s=s_0$, with $k_0=(12\lambda(s_0))^{1/3}$ and $b=(\lambda z)''(s_0)$:
$$-\frac1{k_0}\,\rho(\theta)^{-1/3}=\lambda''(s_0)\psi(\theta)+\langle b,e(\theta)\rangle .$$
The left side is negative for all $\theta$, and $\langle b,e(\theta)\rangle$ has mean value $0$; so $\lambda''(s_0)\ne0$. Let $f=\psi+\langle b,e\rangle/\lambda''(s_0)$. Then $f+f''=\rho$ and $\rho^{-1/3}=\kappa f$ with the constant $\kappa=-k_0\lambda''(s_0)\neq0$. So $f$ has no zero, and it is the support function of a translate of a multiple of $B_{s_0}(K)$, so $\int f\rho>0$; hence $f>0$, $\kappa>0$ and
$$f^3(f+f'')=k:=\kappa^{-3}>0 .$$

*Solution of the equation.* From $f''+f=kf^{-3}$ we get $(f'^2+f^2+kf^{-2})'=2f'(f''+f-kf^{-3})=0$, so $f'^2+f^2+kf^{-2}=2E$ is constant. For $u=f^2$:
$$u''=2f'^2+2ff''=2f'^2+2kf^{-2}-2f^2=2(2E-f^2)-2f^2=4E-4u .$$
So $u=E+B\cos2(\theta-\theta_0)$ with $B\ge0$, and $E-B>0$ because $u>0$. Therefore
$$f(\theta)=\sqrt{(E+B)\cos^2(\theta-\theta_0)+(E-B)\sin^2(\theta-\theta_0)},$$
the support function of an ellipse. So $B_s(K)$ is homothetic to one fixed ellipse for all $0<s<\delta$. Let $s\to0$. By Section 5, $\Phi(s,\cdot)/s\to h_K$ uniformly and $\lambda(s)/s=(a(s)/s^2)^{1/2}\to|K|^{1/2}>0$; then (6.2) shows that $z(s)$ converges to some $z_0$, and $h_K=|K|^{1/2}(\psi+\langle z_0,e\rangle)$. So $K$ is an ellipse. $\square$

*Converse.* For a disc $B_\delta$ is a concentric disc, and $B_\delta(TK)=TB_{\delta/|\det T|}(K)$; so for every ellipse $B_\delta(K)$ is homothetic to $K$, and equality holds in Theorem E.

## 7. Affine invariance and Theorem D

**Proposition 7.** Let $M$ be a convex body with $h_M\in C^2$, $R_M=h_M+h_M''>0$, let $T$ be an invertible linear map (any sign of the determinant), $a\in\mathbb R^2$ (here $a$ is a vector, not the function $a(s)$) and $N=TM+a$. Then $h_N\in C^2$, $R_N>0$ and $\Omega(N)=|\det T|^{1/3}\,\Omega(M)$. So $\Omega(N)^3/|N|=\Omega(M)^3/|M|$.

*Proof.* Let $H_M$ be the extension of $h_M$ to $\mathbb R^2\setminus\{0\}$ that is homogeneous of degree $1$; it is $C^2$, and $D^2H_M(re(\varphi))=\frac1rR_M(\varphi)\,e'(\varphi)\otimes e'(\varphi)$ (the radial direction is in the kernel, and the second derivative of $H_M$ in the direction $e'$ at $e$ is $h_M+h_M''$). We have $H_N(u)=H_M(T^{\mathsf t}u)+\langle a,u\rangle$, so $h_N\in C^2$ and $D^2H_N(u)=T\,D^2H_M(T^{\mathsf t}u)\,T^{\mathsf t}$. Let $u=e(\theta)$, $T^{\mathsf t}e(\theta)=r\,e(\varphi)$ with $r=r(\theta)>0$, $\varphi=\varphi(\theta)$. Since $\langle T^{\mathsf t}e'(\theta),e'(\varphi)\rangle=e(\varphi)\times T^{\mathsf t}e'(\theta)=\frac1r\,T^{\mathsf t}e(\theta)\times T^{\mathsf t}e'(\theta)=\frac{\det T}r$,
$$R_N(\theta)=\langle D^2H_N(e)e',e'\rangle=\frac1rR_M(\varphi)\Bigl(\frac{\det T}r\Bigr)^2=\frac{(\det T)^2}{r^3}R_M(\varphi)>0,\qquad\varphi'(\theta)=\frac{T^{\mathsf t}e\times T^{\mathsf t}e'}{r^2}=\frac{\det T}{r^2}.$$
The map $\theta\mapsto\varphi(\theta)$ is a diffeomorphism of the circle, because $u\mapsto T^{\mathsf t}u/|T^{\mathsf t}u|$ is a bijection and $\varphi'\ne0$ (it reverses the orientation if $\det T<0$). So
$$\Omega(N)=\int\frac{|\det T|^{4/3}}{r^2}R_M(\varphi(\theta))^{2/3}d\theta=|\det T|^{1/3}\int R_M(\varphi(\theta))^{2/3}|\varphi'(\theta)|d\theta=|\det T|^{1/3}\Omega(M),$$
and $|N|=|\det T|\,|M|$. $\square$

**Proof of Theorem D.** Let $K$ be any convex body with $B_\delta(K)=TK+a$. By the consequence of Lemma 1 (which needs no regularity of $K$) the support function of $B_\delta(K)$ is in $C^2$ and its radius of curvature $l(\delta,\cdot)^3/(12\delta)$ is positive. By Proposition 7, applied to $M=B_\delta(K)$ and to the affine map $y\mapsto T^{-1}(y-a)$, the body $K=T^{-1}(B_\delta(K)-a)$ has the same regularity: $h_K\in C^2$, $h_K+h_K''>0$. So $K$ satisfies the hypotheses of Theorem E, and Proposition 7 gives $\Omega(B_\delta(K))^3/|B_\delta(K)|=\Omega(K)^3/|K|$. This is the equality case of Theorem E, so $K$ is an ellipse. $\square$

The proof uses only $|\det T|$, so $\det T<0$ is included; $\delta>|K|/2$ is included by (0.3) in Theorem E.

## 8. Checks

*Disc of radius 1 by hand.* With the half angle $\alpha$ of the cap: $s=\alpha-\sin\alpha\cos\alpha$, $t=\cos\alpha$, $l=2\sin\alpha$, $\Phi=\frac23\sin^3\alpha=l^3/12$, $a=\frac{4\pi}9\sin^6\alpha$, $a'=\frac{4\pi}3\sin^3\alpha\cos\alpha$, $a''=2\pi-\frac{8\pi}3\sin^2\alpha=2|K|-\frac13I$; Lemma 2 reads $\pi\cos^2\alpha+\pi\sin^2\alpha=\pi$; $G=-2(9/4)^{1/3}\pi^{2/3}$ is constant and equal to $-\frac14\,12^{2/3}\cdot2\pi\cdot\pi^{-1/3}$.

*Numerical test* (`code_blind_E/check.py`; the proofs do not use it).

* A random heptagon (no smoothness), `s/area` = 0.02, 0.1, 0.3, 0.5, 0.7: Lemma 2 holds up to `4e-7`, the formula for `a'` up to `1e-6`. The formula for `a''` agrees with central differences up to `2e-4`; at `s/area` = 0.02 the difference is `7e-3`, but this is the discretization: with 12000 directions and a larger step it is `3e-5` (5.95373 against 5.95376). The defect is positive and `G` decreases on the first four values: -4.944, -5.467, -5.569, -5.582.
* The smooth body `h = 1 + 0.05 cos 3 theta + 0.02 sin 4 theta`: the claimed limit is `G(0+) = -5.560956`; computed `G = -5.5650, -5.5752, -5.5988, -5.6121, -5.6146, -5.6147` at `s/area` = 0.001, 0.01, 0.1, 0.3, 0.45, 0.5. The quotient of Theorem E is `76.4304` for `K` and `76.635, 77.129, 78.244, 78.822, 78.915, 78.921` for the bodies of buoyancy; at `s/area` = 0.7 and 0.99 the values are those of 0.3 and 0.01, as (0.3) says.
* The ellipse with the half axes 2 and 1: the quotient is `78.9568` for `K` and for all tested `B_s(K)`, and `G` is constant, up to `3e-5`.

## Files opened

`/tmp/work/RULES_BLIND.md`; `targets/buoyancy-homothety-planar/blind_statements_E.md`; this report and my script `targets/buoyancy-homothety-planar/code_blind_E/check.py`. No other file of the repository was opened, no folder was listed except my own folder `code_blind_E/`, and no forbidden text was seen.

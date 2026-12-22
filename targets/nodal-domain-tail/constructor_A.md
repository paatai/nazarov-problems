Curated by Paata Ivanisvili

# N093. The tail of the nodal domain of the origin: exact exponents for planar additive fields

Problem: N093 (Nazarov–Sodin 2016, Section 1.1.3). Target `nodal-domain-tail`. Constructor A. Started 22:47 PT, 21 December 2026.

**Status: PROVED (partial answer: part (b) for a class of planar fields; lower bounds for all fields).** For planar additive fields $F(x_1,x_2)=g_1(x_1)+g_2(x_2)$ with equal variances, the only known class of smooth planar fields with sign-changing covariance for which $G_0$ is known to be
bounded (Muirhead 2022), the exact tail exponents are determined:
$$\mathbb P\{\operatorname{diam}(G_0)>R\}=R^{-\eta+o(1)},\quad\mathbb P\{\operatorname{vol}(G_0)>t\}=t^{-\eta/(2-\eta)+o(1)},\quad\eta=\frac{5-\sqrt{13+4\sqrt5}}2=0.15776\ldots,\ \ \frac\eta{2-\eta}=0.08563\ldots$$
In addition, elementary polynomial lower bounds for every planar field, with no correlation inequality (random plane wave included).
**Not claimed:** anything on part (a) for the random plane wave; the case $\operatorname{Var}g_1\ne\operatorname{Var}g_2$; bounds without the factor $R^{o(1)}$ for Gaussian fields.

---

## 1. Claims

$G_0$ is the component of $\mathbb R^m\setminus Z(F)$ that contains $0$. $\eta$ is as above.

> **Theorem A.** Let $F(x_1,x_2)=g_1(x_1)+g_2(x_2)$, $g_i(t)=\int q_i(t-s)dW_i(s)$ with independent white noises $W_1,W_2$ on $\mathbb R$ and real $q_i\in C^3(\mathbb R)$ such that
> $$|q_i^{(j)}(t)|\le C_0(1+|t|)^{-\beta}\ (0\le j\le3),\quad\beta>\tfrac12,\qquad\int q_1^2=\int q_2^2>0.\tag{H}$$
> Then $\displaystyle\lim_{R\to\infty}\frac{\log\mathbb P\{\operatorname{diam}(G_0)>R\}}{\log R}=-\eta$ and $\displaystyle\lim_{t\to\infty}\frac{\log\mathbb P\{\operatorname{vol}(G_0)>t\}}{\log t}=-\frac\eta{2-\eta}$.

> **Proposition B.** (i) Let $m\ge2$ and let $F$ be a centred stationary Gaussian field on $\mathbb R^m$ whose restriction to the plane $\Pi=\mathbb R^2\times\{0\}$ is a.s. $C^1$ with non-vanishing gradient (in $\Pi$) on its zero set (true under $(\rho1)$–$(\rho3)$). Then for $R\ge1$
> $$\mathbb P\{\text{the ball }|x|\le1\text{ meets a component of }\mathbb R^m\setminus Z(F)\text{ of diameter}\ge R\}\ge\tfrac1{4R}.$$
> (ii) Let $m=2$ and let $F$ be isotropic with spectral measure in $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$ (e.g. the random plane wave). For every $\varepsilon>0$ there is $c_\varepsilon>0$ with $\mathbb P\{\operatorname{diam}(G_0)>R\}\ge c_\varepsilon R^{-1-\varepsilon}$ and $\mathbb P\{\operatorname{vol}(G_0)>t\}\ge c_\varepsilon t^{-1-\varepsilon}$, $R,t\ge1$.

> **Proposition C (lattice model).** Let $(\alpha_i)_{i\in\mathbb Z},(\gamma_j)_{j\in\mathbb Z}$ be i.i.d. with a continuous distribution; $(i,j)\in\mathbb Z^2$ is open if $\alpha_i>\gamma_j$. Let $n(\mathcal C)$ be the number of columns plus the number of rows met by the nearest-neighbour open cluster of $(0,0)$. Then
> $ck^{-\eta}\le\mathbb P\{n(\mathcal C)\ge k\}\le Ck^{-\eta}$ for $k\ge1$.

Examples for (H): $q_i$ any Schwartz functions with equal $L^2$ norms, in particular both covariances $\cos(t)e^{-t^2}$ (the spectral density is a positive Schwartz function with a Schwartz square root).

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorem A | [proved], Sections 3–8 |
| Proposition C | [proved], Section 9 (independent derivation of the same $\eta$) |
| Proposition B | [proved], Section 10; elementary |
| exponent for $\operatorname{Var}g_1\ne\operatorname{Var}g_2$ | open |
| numerical checks of $\eta$ | [numerical], `code_A/check_exponent.py`; not used |

**Conventions.** $C,c>0$ are absolute constants unless dependence is indicated; $C_1,c_1$ in Lemma 5.3 are absolute. $u(H):=\sqrt{2\log H}$ for $H\ge1$; $\tau(u):=e^{u^2/2}$ for $u\ge0$ and $\tau(u):=1$ for $u<0$, so $\tau(u(H))=H$. We call $\tau(u)$ the *level* of the height $u$.

## 3. The exploration of a cluster of an additive function

Let $\varphi_1,\varphi_2:\mathbb R\to\mathbb R$ be continuous, $\kappa\in\mathbb R$, and let $\mathcal C_\kappa(\varphi)$ be the component of $\{(x_1,x_2):\varphi_1(x_1)+\varphi_2(x_2)>\kappa\}$ that contains $0$ (empty if $0$ is not in the set).

**Lemma 3.1.** Let $I,J$ be compact intervals containing $0$ in the interior, $M_1\ge\max_I\varphi_1$, $M_2\ge\max_J\varphi_2$, $\varphi_1\le\kappa-M_2$ at the endpoints of $I$ and $\varphi_2\le\kappa-M_1$ at the endpoints of $J$. Then $\mathcal C_\kappa(\varphi)\subset I\times J$.
*Proof.* On the boundary of $I\times J$ the sum is $\le\kappa$. $\square$

**Exploration.** Let $0\le T'<T''$ and heights $M_1^0,M_2^0$ be given. Start with $M_i=M_i^0$. *Step 1:* let $a_\pm$ be the smallest $t\ge T'$ with $\varphi_1(\pm t)\le\kappa-M_2$; put $M_1=\max(M_1^0,\max\{\varphi_1(t):|t|\ge T',-a_-\le t\le a_+\})$. *Step 2:* the same with the roles of the indices $1,2$ exchanged: let $b_\pm$ be the smallest $t\ge T'$ with
$\varphi_2(\pm t)\le\kappa-M_1$, and $M_2=\max(M_2^0,\max\{\varphi_2(t):|t|\ge T',-b_-\le t\le b_+\})$. Repeat steps 1 and 2 alternately. If at some step one of the numbers $a_\pm,b_\pm$ is $\ge T''$ (or does not exist), the exploration *leaves* $(-T'',T'')^2$ and stops. Let $\mathcal E_\kappa(\varphi;T',T'',M^0)$ be this event. It depends only on
$\varphi_i(t)$, $T'\le|t|\le T''$, and is increasing in $M_1^0,M_2^0$.

**Lemma 3.2.** If $M_i^0\ge\max_{|t|\le T'}\varphi_i$, $i=1,2$, and $\mathcal C_\kappa(\varphi)\not\subset(-T'',T'')^2$, then $\mathcal E_\kappa(\varphi;T',T'',M^0)$ occurs.
*Proof.* Otherwise $a_\pm,b_\pm,M_1,M_2$ increase to finite limits, $a_\pm,b_\pm\in(0,T'')$, or their limits are $\le T''$; by continuity $\varphi_1(\pm a_\pm)\le\kappa-M_2$, $\varphi_2(\pm b_\pm)\le\kappa-M_1$ in the limit, and $M_1\ge\max\varphi_1$ on $I=[-a_-,a_+]$, $M_2\ge\max\varphi_2$ on $J=[-b_-,b_+]$. By Lemma 3.1 $\mathcal C_\kappa(\varphi)\subset I\times J$, and as $\mathcal C_\kappa$ is open and avoids
the boundary of $I\times J$, it lies in the open rectangle, hence in $(-T'',T'')^2$. $\square$

**Crosses.** For $T>0$ let $\mathsf P_\kappa(\varphi;T)$ be the property: there are $x_1^*,x_2^*\in[-\frac T2,\frac T2]$ with $\varphi_i(x_i^*)\ge u(T)$ such that the cross $\{x_1^*\}\times[-T,T]\ \cup\ [-T,T]\times\{x_2^*\}$ is contained in the component of $0$ of $\{\varphi_1+\varphi_2>\kappa\}\cap[-T,T]^2$ (which we denote by $\mathcal C_\kappa^T(\varphi)$).

## 4. The Poisson model

Let $\mathcal P=(A^+,A^-,B^+,B^-)$ be independent Poisson processes on $\{t\in\mathbb R:|t|\ge1\}\times(0,\infty)$ with intensity $dt\,x^{-2}dx$; a point $(t,x)$ has position $t$ and *level* $x$. ($A^+$, $A^-$ model the high maxima and the deep minima of $g_1$; $B^\pm$ those of $g_2$.) The number of points with level $\ge x$ in a set of positions of length $\ell$ has mean $\ell/x$.

*Exploration from level $h>0$.* Start with $U=V=h$. Step 1: extend $I=(-a_-,a_+)$, where $a_\pm$ is the smallest $t\ge1$ such that $A^-$ has a point at position $\pm t$ with level $\ge V$; put $U=\max(h,\text{levels of the points of }A^+\text{ with position in }I)$. Step 2: extend $J=(-b_-,b_+)$, $b_\pm$ the smallest $t\ge1$ such that $B^-$ has a point at $\pm t$ with level $\ge U$; put
$V=\max(h,\text{levels of the points of }B^+\text{ in }J)$. Repeat. The exploration *dies* if a step after the first one brings no new maximum (then nothing changes any more).

The state after a step is $(s_u,s_v;U,V)$: $J$ has been extended with the threshold $s_u\le U$, $I$ with the threshold $s_v\le V$ ($0$ if not yet). It starts from $(0,0;h,h)$ and is dead iff $s_u=U$, $s_v=V$.

**(4.1) Law of a step.** *Given the past, if $I$ is extended from the threshold $s_v$ to $V>s_v$, then the largest level $U'$ of $A^+$ in the new part of $I$ satisfies $\mathbb P(U'\le x)=\bigl(\frac{x+s_v}{x+V}\bigr)^2$.* Proof: at each of the two ends there is a point of $A^-$ about which one knows only that its level is $\ge s_v$; so its level is $\ge V$ with probability $s_v/V$, and then this end does not move. Otherwise
the end moves by an exponential distance $L$ of mean $V$. (If $s_v=0$, the ends are $\pm1$ and move by such a distance.) The largest level of $A^+$ over a length $L$ is $\le x$ with probability $e^{-L/x}$, and $\mathbb E e^{-L/x}=\frac x{x+V}$. So each end contributes the factor $\frac{s_v}V+(1-\frac{s_v}V)\frac x{x+V}=\frac{x+s_v}{x+V}$. All these variables are independent
of the past given the state, because the new positions and the marks have not been inspected. $\square$ The same holds for $J$ with $(s_u,U)$ in place of $(s_v,V)$.

**The exponent.** Let $w=\frac{1+\sqrt{13+4\sqrt5}}2=2.8422\ldots$, the positive solution of $w^2-w=3+\sqrt5$, and $s:=w+3$, $\eta:=3-w=6-s$. So $5<s<6$ and $\eta\in(0,\frac12)$.

**(4.2)** $\displaystyle 2\int_0^\infty\!\!\int_0^\infty(1+q)^2(1+p)(1+p+q)^{-s}dp\,dq=\frac1{s-3}.$
*Proof.* $\iint p^iq^j(1+p+q)^{-c}dpdq=i!\,j!\,\Gamma(c-i-j-2)/\Gamma(c)$. Write $(1+q)^2(1+p)=(1+q)(1+p+q)+pq(1+q)$. The first part gives $\frac1{(s-2)(s-3)}+\frac1{(s-2)(s-3)(s-4)}=\frac1{(s-2)(s-4)}$, the second one $\frac{\Gamma(s-4)+2\Gamma(s-5)}{\Gamma(s)}=\frac1{(s-1)(s-2)(s-4)(s-5)}$. So (4.2) is equivalent to
$2(s-3)[(s-1)(s-5)+1]=(s-1)(s-2)(s-4)(s-5)$, i.e. to $2w(w^2-3)=(w^2-4)(w^2-1)$, i.e. to $(w^2-w)^2-6(w^2-w)+4=0$, i.e. to $w^2-w=3\pm\sqrt5$. $\square$

**The harmonic function.** For $0\le s_u\le U$, $0\le s_v\le V$, $U,V>0$ let
$$H(s_u,s_v;U,V)=\int_V^\infty\!\!\int_U^\infty\Bigl[(U+V')^2(V+U')^2-(s_u+V')^2(s_v+U')^2\Bigr](U'+V')^{-s}\,dU'dV'.$$

**Lemma 4.1.** (a) $0\le H\le C(U+V)^\eta$; $H$ is homogeneous of degree $\eta$ and vanishes only if $s_u=U$ and $s_v=V$.
(b) $\partial_VH=(s_u+V)^2\int_U^\infty(s_v+U')^2(U'+V)^{-s}dU'$ and $\partial_UH=(s_v+U)^2\int_V^\infty(s_u+V')^2(U+V')^{-s}dV'$.
(c) If $s_v<V$ and $U'$ has the law of (4.1), then $\mathbb E H(s_u,V;\max(U,U'),V)=H(s_u,s_v;U,V)$; and symmetrically for a step of $J$.
(d) If $s_v\le V/2$ and $U\le V$, then $H\ge cV^\eta$; if $s_u\le U/2$ and $V\le U$, then $H\ge cU^\eta$.

*Proof.* (a) With $X=(U+V')(V+U')$, $Y=(s_u+V')(s_v+U')$ the bracket is $(X-Y)(X+Y)$, $0\le X-Y\le U(V+U')+V(U+V')\le C(U+V)(U'+V')$, $X+Y\le2(U'+V')^2$. So the integrand is at most $C(U+V)(U'+V')^{3-s}$, integrable since $s>5$, with integral $C(U+V)^{6-s}$. The rest is clear.
(b) Let $S=U+V$. Differentiating in $V$ gives
$-\int_U^\infty[S^2(V+U')^2-(s_u+V)^2(s_v+U')^2](U'+V)^{-s}dU'+\int_V^\infty\!\int_U^\infty2(U+V')^2(V+U')(U'+V')^{-s}dU'dV'$. The first term of the first integral is $S^2\cdot S^{3-s}/(s-3)$. With $U'=U+p$, $V'=V+q$ the double integral is $2\iint(S+q)^2(S+p)(S+p+q)^{-s}dpdq=S^{5-s}/(s-3)$ by (4.2) and scaling. They cancel. The formula for $\partial_U$ follows by symmetry.
(c) The left side is $H(s_u,V;U,V)+\int_U^\infty\bigl(1-(\tfrac{x+s_v}{x+V})^2\bigr)\partial_UH(s_u,V;x,V)dx$ (integration by parts; the boundary term at infinity vanishes since $\eta<1$). By (b), $\partial_UH(s_u,V;x,V)=(V+x)^2\int_V^\infty(s_u+V')^2(x+V')^{-s}dV'$. So it is
$H(s_u,V;U,V)+\int_U^\infty\!\int_V^\infty[(x+V)^2-(x+s_v)^2](s_u+V')^2(x+V')^{-s}dV'dx$, which is $H(s_u,s_v;U,V)$ by the definition of $H$.
(d) If $U\le V$, $s_v\le V/2$, the bracket is $\ge(U+V')^2[(V+U')^2-(s_v+U')^2]\ge V'^2\cdot\frac V2\cdot2U'$. Integrate over $U',V'\ge V$. $\square$

**Lemma 4.2 (levels).** There are absolute $0<c<C$ such that for $0<h\le\ell$ the probability $p(h,\ell)$ that the exploration from level $h$ finds a level $\ge\ell$ (i.e. $\max(U,V)\ge\ell$ at some step) satisfies $c(h/\ell)^\eta\le p(h,\ell)\le C(h/\ell)^\eta$.

*Proof.* Let $h<\ell$, let $\sigma$ be the first step with $\max(U,V)\ge\ell$, and let $H_n$ be the value of $H$ after $n$ steps. By Lemma 4.1(c) $H_{n\wedge\sigma}$ is a martingale with $H_0=h^\eta H(0,0;1,1)$. Before $\sigma$ all thresholds are $<\ell$, so the explored set is bounded by the first points of $A^-,B^-$ with level $\ge\ell$ and contains finitely many points of $A^+,B^+$ of level $\geq h$; so a.s. either
$\sigma<\infty$ or the exploration dies, and then $H=0$. At the step $\sigma$, say $I$ is extended from $s_v$ to $V<\ell$ and finds $U'\ge\ell$ (while $U<\ell$). By (4.1), for $x\ge\ell$,
$$\mathbb P(U'\ge x\mid U'\ge\ell,\text{past})=\frac{(2x+V+s_v)(\ell+V)^2}{(2\ell+V+s_v)(x+V)^2}\in\Bigl[\frac\ell{2x},\frac{4\ell}x\Bigr],$$
because $x+V\le2x+V+s_v\le2(x+V)$, $2\ell+V\leq 2\ell+V+s_v\le2(\ell+V)$, $\frac{\ell+V}{x+V}\ge\frac\ell x$ and $\ell+V\le2\ell$. Since $\eta<1$, $\mathbb E[(U')^\eta\mid\sigma,\text{past}]\le C\ell^\eta$. So $\sup_nH_{n\wedge\sigma}$ is integrable and $h^\eta H(0,0;1,1)=\mathbb E[H_\sigma;\sigma<\infty]\le C\ell^\eta p(h,\ell)$. Conversely, with conditional probability $\ge\frac14$ we have $U'\ge2\ell$, and then the
state $(s_u,V;U',V)$ has $s_u\le\ell\le U'/2$, $V\le U'$, so $H_\sigma\ge c\ell^\eta$ by Lemma 4.1(d); hence $h^\eta H(0,0;1,1)\ge\frac c4\ell^\eta p(h,\ell)$. Steps of $J$ are treated in the same way. $\square$

For $\Lambda>1$ let $\mathcal D(h,\Lambda)$ be the event that the exploration from level $h$ leaves $(-\Lambda,\Lambda)^2$ (some $a_\pm$ or $b_\pm$ is $\ge\Lambda$); it depends only on the points of $\mathcal P$ with positions in $1\le|t|<\Lambda$. Let $X_\Lambda$ be the largest level of $A^+\cup B^+$ in $1\le|t|\le\Lambda$.

**Lemma 4.3 (space).** For $h\ge1$, $\Lambda>1$: (a) $\mathbb P(\mathcal D(h,\Lambda))\le C(h/\Lambda)^\eta$. (b) If moreover $h\le\Lambda$, then $\mathbb P(\mathcal D(h,\Lambda),X_\Lambda\ge x\Lambda)\le Cx^{-1}(h/\Lambda)^\eta$ for $x\ge1$.

*Proof.* (a) For $\Lambda\le2h$ this is trivial. Let $\Lambda>2h$. Suppose the exploration leaves $(-\Lambda,\Lambda)^2$, for the first time in a step with threshold $V$ (or $U$; the same). Either $V\ge\Lambda/16$; then $h\ge\Lambda/16$ or a level $\ge\Lambda/16$ has been found, which has probability $\le C(16h/\Lambda)^\eta$. Or $V<\Lambda/16$; then one of the four processes ($A^-$ or $B^-$, positive or negative positions) has no point of level $\ge\Lambda/16$ with
$\Lambda/2\le|t|<\Lambda$, which has probability $\le4e^{-8}$, and the exploration leaves $(-\Lambda/2,\Lambda/2)^2$, an event that depends only on $|t|<\Lambda/2$. By independence $\mathbb P(\mathcal D(h,\Lambda))\le C(h/\Lambda)^\eta+4e^{-8}\,\mathbb P(\mathcal D(h,\Lambda/2))$. Iterate until $\Lambda2^{-j}\le2h$; as $4e^{-8}2^\eta<\frac12$ the sum converges.
(b) By Mecke's formula the probability is at most the integral of $\mathbb P(\mathcal D(h,\Lambda)\text{ occurs for }\mathcal P+\delta_{(t,y)})$ over the added points $(t,y)$ of $A^+$ or $B^+$, $1\le|t|\le\Lambda$, $y\ge x\Lambda$, with respect to $dt\,y^{-2}dy$. If $\mathcal D(h,\Lambda)$ occurs with the added point, then $\mathcal D(h,|t|)$ occurs without it: otherwise the exploration stays in $(-|t|,|t|)^2$, never meets the added
point, and is not changed by it. So the probability is at most $\min(1,C(h/|t|)^\eta)$, and the integral is at most $\frac C{x\Lambda}\int_1^\Lambda(h/t)^\eta dt\le\frac{C}{x}(h/\Lambda)^\eta$, since $\eta<1$. $\square$

**Lemma 4.4 (good crossings).** For $\Lambda>1$ let $\mathcal G(\Lambda)$ be the event that the exploration from level $1$, restricted to positions $|t|\le\Lambda$, finds points $(t_1,y_1)\in A^+$, $(t_2,y_2)\in B^+$ with $|t_i|<\Lambda/2$, $y_i>\Lambda$, such that $y_1$ is larger than all levels of $B^-$, and $y_2$ larger than all levels of $A^-$, in $1\le|t|\le\Lambda$. There are absolute $c,\Lambda_0$ with
$\mathbb P(\mathcal G(\Lambda))\ge c\Lambda^{-\eta}$ for $\Lambda\ge\Lambda_0$.

*Proof.* Let $\theta\in(0,\frac18)$. Consider the step $\sigma$ at which a level $\ge\theta\Lambda$ is found first. By Lemma 4.2, $\mathbb P(\sigma<\infty)\ge c(\theta\Lambda)^{-\eta}$. If at this time the explored box is not in $(-\frac\Lambda4,\frac\Lambda4)^2$, then, since all thresholds used are $<\theta\Lambda$, one of four processes has no point of level $\ge\theta\Lambda$ in $\frac\Lambda8\le|t|<\frac\Lambda4$, and the exploration leaves
$(-\frac\Lambda8,\frac\Lambda8)^2$; by independence and Lemma 4.3(a) this has probability $\le4e^{-1/(8\theta)}C\Lambda^{-\eta}$. Fix $\theta$ so small that this is at most half of $c(\theta\Lambda)^{-\eta}$. So with probability $\ge c_\theta\Lambda^{-\eta}$ we have $\sigma<\infty$ and the box explored up to and including the step $\sigma$ lies in $(-\frac\Lambda4,\frac\Lambda4)^2$.
Suppose that in the step $\sigma$ the interval $I$ is extended, by a total length $L$. Given the past and $A^-$ (which determine the new box), the largest new level $U'$ satisfies $\mathbb P(U'\le x)=e^{-L/x}$, so $\mathbb P(U'\ge2\theta\Lambda\mid U'\ge\theta\Lambda)=\frac{1-e^{-L/2\theta\Lambda}}{1-e^{-L/\theta\Lambda}}\ge\frac12$.
So with probability $\ge\frac12c_\theta\Lambda^{-\eta}$ the following holds after the step $\sigma$: the explored box is in $(-\frac\Lambda4,\frac\Lambda4)^2$, all thresholds used so far are $<\theta\Lambda$, and, say, a point $(t^\circ,U^\circ)\in A^+$ with $U^\circ\ge2\theta\Lambda$, $|t^\circ|<\frac\Lambda4$ has been found (the other case is symmetric). Given this, the following events are independent of each other, and each has conditional probability bounded below by a constant that depends only on $\theta$:
 - $E_1$: the points of $B^-$ at the two ends of $J$ have levels $<U^\circ$ (probability $\ge\frac14$, since their levels are only known to be $\ge s_u$ with $s_u<\theta\Lambda\leq U^\circ/2$) and $B^-$ has no point of level $\ge U^\circ$ in the unexplored part of $|t|\le\Lambda$ (probability $\ge e^{-1/\theta}$). Then all levels of $B^-$ in $1\le|t|\le\Lambda$ are $<U^\circ$ and the next step extends $J$ over $[-\Lambda,\Lambda]$;
 - $E_2$: $B^+$ has a point $(t_2,y_2)$ with $y_2>\Lambda$, $\frac\Lambda4<|t_2|<\frac\Lambda2$; it is found when $J\supset[-\Lambda,\Lambda]$;
 - $E_3$: the points of $A^-$ at the ends of $I$ have levels $<\Lambda$, and $A^-$ has no point of level $\ge\Lambda$ in the unexplored part of $|t|\le\Lambda$. Then all levels of $A^-$ in $1\le|t|\le\Lambda$ are $<\Lambda<y_2$, and $I$ is extended over $[-\Lambda,\Lambda]$;
 - $E_4$: $A^+$ has a point $(t_1',y_1')$ with $y_1'>\Lambda$, $\frac\Lambda4<|t_1'|<\frac\Lambda2$.
On $E_1\cap\dots\cap E_4$ take $(t_1,y_1)=(t^\circ,U^\circ)$ if $U^\circ>\Lambda$ and $(t_1,y_1)=(t_1',y_1')$ otherwise; in both cases $y_1\geq U^\circ$ exceeds all levels of $B^-$ in $|t|\le\Lambda$. So $\mathcal G(\Lambda)$ occurs. $\square$

## 5. From the Gaussian processes to the Poisson model

By a linear change of variables in each coordinate and multiplication of $F$ by a constant we may assume
$$\mathbb E g_i(0)^2=1,\qquad\mathbb E g_i'(0)^2=4\pi^2,\qquad i=1,2 .$$
This changes diameters and areas by bounded factors and preserves (H). By Rice's formula $g_i$ then has $e^{-u^2/2}=1/\tau(u)$ upcrossings of the height $u$ per unit length on average. (H) implies that the covariances $K_i$ are of class $C^6$ with $K_i(t)=O(|t|^{-c})$, $c>0$; so $g_i\in C^2$ a.s. and $K_i(t)\log|t|\to0$.

**(5.1) Finite range.** Let $0<\varepsilon<\frac1{10}$, $R\ge2$, $r:=R^\varepsilon$, $\chi\in C_c^\infty(-\frac12,\frac12)$, $0\le\chi\le1$, $\chi=1$ on $[-\frac14,\frac14]$, and
$\varphi_i(t):=\int q_i(t-s)\chi((t-s)/r)dW_i(s)$. $\varphi_i(t)$ depends only on $W_i$ in $[t-\frac r2,t+\frac r2]$, and $\operatorname{Var}\varphi_i\le1$.

**Lemma 5.1.** There is $\varepsilon'=\varepsilon'(\varepsilon,\beta)>0$ such that with $\delta:=R^{-\varepsilon'}$, for $R\ge R_0$: $\mathbb P\{\sup_{|t|\le R^2}|g_i(t)-\varphi_i(t)|>\delta\}\le R^{-10}$, $i=1,2$.
*Proof.* The kernel of $g_i-\varphi_i$ and its derivative have $L^2$ norms $\le Cr^{\frac12-\beta}$ (constants depending on (H)). So the supremum over a unit interval has mean $\le Cr^{\frac12-\beta}$, and Gaussian concentration and a union bound give the claim. $\square$

**Lemma 5.2.** For $R\ge R_0$, every interval $E$ of length $\ge1$, $x\ge1$ and $\psi\in\{\pm\varphi_1,\pm\varphi_2\}$: $\mathbb P\{\sup_E\tau(\psi)\ge x\}\le C|E|/x$.
*Proof.* For $u=u(x)$ the event requires $\psi\ge u$ at the left endpoint (probability $\le e^{-u^2/2}$) or an upcrossing of $u$ in $E$; by Rice's formula the mean number is $|E|\frac{\|\psi'\|_2}{2\pi\|\psi\|_2}e^{-u^2/2\operatorname{Var}\psi}\le2|E|e^{-u^2/2}$. $\square$

**(5.2) Extreme values.** *As $T\to\infty$ the point processes of $(t/T,\tau(\pm g_i(t))/T)$, $t$ running over the local maxima of $\pm g_i$ with $\pm g_i(t)>0$, converge jointly in distribution (vaguely on $\mathbb R\times(0,\infty]$) to four independent Poisson processes with intensity $dt\,x^{-2}dx$.* This is the classical theorem for stationary Gaussian processes with $K(t)\log|t|\to0$: Leadbetter–Lindgren–Rootzén,
*Extremes and Related Properties of Random Sequences and Processes* (1983), Theorem 9.5.2 (maxima) and Theorem 11.1.5 with the discussion after it (independence of maxima and minima); in the form used here it is Proposition 2.3 of Muirhead 2022, with the coordinate $y=L_T(g-L_T)$, $L_T=\sqrt{2\log T}$, for which $\tau(g)/T=e^{y+y^2/2L_T^2}$.

**Lemma 5.3 (one block).** There are absolute $C_1,c_1>0$ with the following property. Let $\Lambda\ge\Lambda_0$ and $0<\varepsilon<\frac1{10}$. For $R\ge R_1(\Lambda,\varepsilon)$, all $T\in[R^{2\varepsilon},R]$ and $1\le h\le\Lambda$, with $X_T:=\max\{\tau(\varphi_i(t)):i=1,2,\ T+r\le|t|\le\Lambda T\}/(\Lambda T)$:
(a) $\mathbb E\bigl[\mathbf 1_{\mathcal E}\max(1,X_T)^{1/2}\bigr]\le C_1(h/\Lambda)^\eta$ for $\mathcal E=\mathcal E_{-2\delta}(\varphi;T+r,\Lambda T,(u(hT),u(hT)))$;
(b) $\mathbb P(\mathsf F_T)\ge c_1\Lambda^{-\eta}$, where $\mathsf F_T$ is the event that the exploration with $\kappa=2\delta$, $T'=T+r$, $T''=\Lambda T$, $M^0=(u(T),u(T))$, restricted to $|t|\le\Lambda T$, finds $t_1,t_2$ with $T+r\le|t_i|\le\frac12\Lambda T$, $\varphi_i(t_i)\ge u(\Lambda T)$, $\varphi_2>2\delta-\varphi_1(t_1)$ and $\varphi_1>2\delta-\varphi_2(t_2)$ on $T+r\le|t|\le\Lambda T$.

*Proof.* *Limits.* Fix $\Lambda,\varepsilon,h$ and let $R\to\infty$, $T=T(R)\in[R^{2\varepsilon},R]$ arbitrary. Then $r/T\to0$, $\delta\sqrt{\log R}\to0$, and by Lemma 5.1 $|g_i-\varphi_i|\le\delta$ on $|t|\le\Lambda T\le R^2$ with probability $\to1$. The expected number of points $t\in\frac12\mathbb Z$, $|t|\le\Lambda T$, with $\pm g_i(t)\ge u(T/2)$ is $O(1/\sqrt{\log T})$, so with probability $\to1$ all excursions of
$\pm g_i$ above $u(T/2)$ in this range are shorter than $1$. A change of a height $M\le C\sqrt{\log R}$ by $O(\delta)$ multiplies $\tau(M)$ by $1+o(1)$. By Skorokhod's theorem we may assume that in (5.2) the convergence is almost sure on $1\le|t|\le\Lambda$. For almost every realization of the limit there are finitely many points of level $\ge\frac12$ in this range, their levels and positions are pairwise different, the levels are different
from $h$, and no position is $\pm1,\pm\Lambda,\pm\Lambda/2$. The exploration of $\varphi$ uses only thresholds of level $\ge hT\geq T$; the first $t$ with $\varphi_1(t)\le\kappa-M_2$ is within distance $1$ of a local minimum of $g_1$ of level $\ge(1-o(1))\tau(M_2)$, and the maxima that it finds above $M^0$ are within $\delta$ of local maxima of $g_i$. So for large $R$ it makes the same steps as the exploration of the limiting Poisson model from level $h$ in
$(-\Lambda,\Lambda)^2$, with positions and levels converging after division by $T$. Hence for fixed $h,x$
$$\mathbb P(\mathcal E\cap\{X_T\ge x\})\to\mathbb P(\mathcal D(h,\Lambda)\cap\{X_\Lambda\ge x\Lambda\}),\qquad\liminf\mathbb P(\mathsf F_T)\ge\mathbb P(\mathcal G(\Lambda)).$$
Since $T(R)$ was arbitrary, the convergence is uniform in $T\in[R^{2\varepsilon},R]$. (b) follows from Lemma 4.4.
(a) $\mathbb E[\mathbf 1_{\mathcal E}\max(1,X_T)^{1/2}]=\mathbb P(\mathcal E)+\int_1^\infty\frac12x^{-1/2}\mathbb P(\mathcal E,X_T\ge x)dx$. By Lemma 5.2 $\mathbb P(X_T\ge x)\le C/x$, so the part of the integral over $x\ge x_\Lambda$ is $\le\Lambda^{-\eta}\leq (h/\Lambda)^\eta$ for a suitable $x_\Lambda$. $\mathbb P(\mathcal E,X_T\ge x)$ is increasing in $h$ and decreasing in $x$; so for $h\in[1,\Lambda]$, $x\in[1,x_\Lambda]$ it is enough to use the limits at the finitely
many points $h=2^i$, $x=2^j$ (rounding $h$ up and $x$ down; for $h>\Lambda/2$ use $\mathbb P(X_T\ge x)\le C/x$), and Lemma 4.3 gives $\mathbb P(\mathcal E,X_T\ge x)\le Cx^{-1}(h/\Lambda)^\eta$ for $R\ge R_1(\Lambda,\varepsilon)$, with an absolute $C$. Integrate. $\square$

## 6. The upper bound for the diameter

Fix $\varepsilon$ and $\Lambda\ge\Lambda_0$, let $T_k=\Lambda^k$, let $k_0$ be the least integer with $T_{k_0}\ge R^{2\varepsilon}$, and let $k\ge k_0$ with $T_k\le R$ below. Let $\mathcal F_k$ be the $\sigma$-field of $W_1,W_2$ on $[-T_k-\frac r2,T_k+\frac r2]$. Then $\varphi_i(t)$, $|t|\le T_k$, is $\mathcal F_k$-measurable, and $(\varphi_i(t))_{|t|\ge T_k+r}$ is independent of $\mathcal F_k$. Put
$$S_k=\{\mathcal C_{-2\delta}(\varphi)\not\subset(-T_k,T_k)^2\},\qquad Z_k=\max_{i,|t|\le T_k}\frac{\tau(\varphi_i(t))}{T_k}\vee1,\qquad a_k=\mathbb E[\mathbf 1_{S_k}Z_k^{1/2}],$$
$G_k=\max\{\tau(\varphi_i(t)):i=1,2,T_k\le|t|\le T_k+r\}/T_k$. $S_k,Z_k$ are $\mathcal F_k$-measurable, $S_{k+1}\subset S_k$, and by Lemma 5.2 $\mathbb P(Z_k\ge x)\le C/x$, so $a_k\le C$, and $\mathbb P(G_k\ge x)\le\frac{Cr}{xT_k}\le CR^{-\varepsilon}/x$ for $x\ge1$.

**Lemma 6.1.** For $k\ge k_0+2$, $T_k\le R$, $R\ge R_2(\Lambda,\varepsilon)$: $\ a_{k+1}\le C_1'\Lambda^{-\eta}a_k+C_\Lambda R^{-\varepsilon/3}(a_{k-1}+a_{k-2})$ with an absolute $C_1'$.

*Proof.* On $S_{k+1}$, $S_k$ occurs, and by Lemma 3.2 with $T'=T_k+r$, $T''=T_{k+1}$ and $M_i^0=u(hT_k)$, $h=\max(Z_k,G_k)$, the event $\mathcal E(h):=\mathcal E_{-2\delta}(\varphi;T_k+r,T_{k+1},(u(hT_k),u(hT_k)))$ occurs. Also $Z_{k+1}\le\max(1,h/\Lambda,X_{T_k})$.
(i) *Contribution of $\{G_k\le1\}$.* Here $h=Z_k$. By independence it is at most $\mathbb E[\mathbf 1_{S_k}\psi(Z_k)]$, $\psi(h)=\mathbb E[\mathbf 1_{\mathcal E(h)}\max(1,h/\Lambda,X_{T_k})^{1/2}]$. For $1\le h\le\Lambda$, $\psi(h)\le C_1(h/\Lambda)^\eta\le C_1\Lambda^{-\eta}h^{1/2}$ by Lemma 5.3(a), since $\eta<\frac12$. For $h>\Lambda$, $\psi(h)\le(h/\Lambda)^{1/2}+C\le C(h/\Lambda)^{1/2}\le C\Lambda^{-\eta}h^{1/2}$. So the contribution is $\le C_1'\Lambda^{-\eta}a_k$.
(ii) *Contribution of $\{G_k>1\}$.* We use only $S_{k+1}\subset S_{k-1}$ and $Z_{k+1}\le\max(1,Z_{k-1},G_{k-1},Y)$, $Y:=\max\{\tau(\varphi_i(t)):T_{k-1}+r\le|t|\le T_{k+1}\}/T_{k-1}$. So the contribution is at most
$\mathbb E[\mathbf 1_{S_{k-1}}\mathbf 1_{G_k>1}(1+Z_{k-1}^{1/2}+Y^{1/2}+G_{k-1}^{1/2})]$. $(Y,G_k)$ is independent of $\mathcal F_{k-1}$, so the first three terms give at most $2a_{k-1}\mathbb P(G_k>1)+a_{k-1}\mathbb E[Y^{1/2}\mathbf 1_{G_k>1}]\le a_{k-1}C_\Lambda R^{-\varepsilon/3}$ by Hölder's inequality with $\mathbb E Y^{3/4}\le C_\Lambda$. $G_{k-1}$ is independent of $\mathcal F_{k-2}$ and $G_k$ is independent of $(\mathcal F_{k-1},G_{k-1})$, so the
last term is at most $\mathbb P(G_k>1)\mathbb E[\mathbf 1_{S_{k-2}}G_{k-1}^{1/2}]\le CR^{-\varepsilon}a_{k-2}$. $\square$

Let $q=2C_1'\Lambda^{-\eta}$ and let $\Lambda$ be so large that $q<1$. By induction, $a_k\le C_\Lambda q^{k-k_0}$ for $k_0\le k$, $T_k\le\Lambda R$, if $R\ge R_3(\Lambda,\varepsilon)$: true for $k\le k_0+2$, and the second term in Lemma 6.1 is at most $C_\Lambda R^{-\varepsilon/3}(q^{-2}+q^{-3})C_\Lambda q^{k+1-k_0}\le\frac12C_\Lambda q^{k+1-k_0}$. As $\mathbb P(S_k)\le a_k$ we obtain:

**Proposition 6.2.** Let $\eta_\Lambda=\eta-\frac{\log(2C_1')}{\log\Lambda}$. For $R\ge R_3(\Lambda,\varepsilon)$ and $R^{2\varepsilon}\le\rho\le R$: $\ \mathbb P\{\mathcal C_{-2\delta}(\varphi)\not\subset(-\rho,\rho)^2\}\le C_\Lambda(\rho/R^{2\varepsilon})^{-\eta_\Lambda}$.

If $F(0)>0$, $\operatorname{diam}(G_0)>3R$ and $|g_i-\varphi_i|\le\delta$ on $[-2R,2R]$, then $G_0\not\subset(-R,R)^2$, and $\{F>0\}\subset\{\varphi_1+\varphi_2>-2\delta\}$ in $[-2R,2R]^2$, so $\mathcal C_{-2\delta}(\varphi)\not\subset(-R,R)^2$. With the symmetry $F\mapsto-F$ and Lemma 5.1, $\mathbb P\{\operatorname{diam}(G_0)>3R\}\le2C_\Lambda R^{-(1-2\varepsilon)\eta_\Lambda}+2R^{-10}$. Let $R\to\infty$, then $\varepsilon\to0$, $\Lambda\to\infty$:
$$\limsup_{R\to\infty}\frac{\log\mathbb P\{\operatorname{diam}(G_0)>R\}}{\log R}\le-\eta.\tag{6.1}$$

## 7. The lower bound for the diameter

Keep $\varepsilon,\Lambda,T_k,k_0$; let $k_1$ be the largest integer with $T_{k_1}\le R$. Let $\mathsf P_k:=\mathsf P_{2\delta}(\varphi;T_k)$, $\mathsf F_k:=\mathsf F_{T_k}$, $\mathsf G_k:=\{\varphi_i>2\delta-u(T_k)\text{ on }T_k\le|t|\le T_k+r,\ i=1,2\}$.

**(7.1)** $\mathsf P_k\cap\mathsf G_k\cap\mathsf F_k\subset\mathsf P_{k+1}$. *Proof.* Let $x_1^*,x_2^*$ be as in $\mathsf P_k$, $T'=T_k+r$. As $\varphi_i(x_i^*)\ge u(T_k)$, $\mathsf G_k$ implies that the cross extends: $\varphi_2>2\delta-\varphi_1(x_1^*)$ and $\varphi_1>2\delta-\varphi_2(x_2^*)$ on $[-T',T']$. Run the exploration of $\mathsf F_k$. At each stage let $x_1^\sharp$
be the point with the largest value of $\varphi_1$ among $x_1^*$ and the maxima of $\varphi_1$ found so far, define $x_2^\sharp$ in the same way, and let $I'=[-T',T']\cup I$, $J'=[-T',T']\cup J$ be the present intervals. Then $\varphi_i(x_i^\sharp)\ge M_i$. *Claim:* $\{x_1^\sharp\}\times J'\cup I'\times\{x_2^\sharp\}$ lies in the component of $0$ of $\{\varphi_1+\varphi_2>2\delta\}\cap[-T_{k+1},T_{k+1}]^2$.
This is true at the beginning. When $I$ is extended, then $\varphi_1>2\delta-M_2\ge2\delta-\varphi_2(x_2^\sharp)$ on the new part of $I$, so the horizontal segment is extended. If then a new maximum at $\hat t\in I$ replaces $x_1^\sharp$, then $\varphi_2>2\delta-\varphi_1(x_1^\sharp)\ge2\delta-\varphi_1(\hat t)$ on $J'$, so $\{\hat t\}\times J'$ is in the set, and it meets the horizontal segment. The same for $J$. This proves the claim.
At the end let $x_1^{**}$ be the one of $x_1^*,t_1$ with the larger value of $\varphi_1$. Then $\varphi_1(x_1^{**})\ge\varphi_1(t_1)\geq u(T_{k+1})$, $|x_1^{**}|\le\frac12T_{k+1}$, and $\varphi_2>2\delta-\varphi_1(x_1^{**})$ on $|t|\le T_{k+1}$: on $|t|\le T'$ because this holds with $x_1^*$, on $T'\le|t|\le T_{k+1}$ because it holds with $t_1$. So
$\{x_1^{**}\}\times[-T_{k+1},T_{k+1}]$ is in the set; it meets the horizontal segment through $x_2^\sharp$. The same for the second coordinate. $\square$

**(7.2)** For $R\ge R_4(\Lambda,\varepsilon)$, with $T:=T_{k_0}$: there is an event $\mathsf I\subset\mathsf P_{k_0}$ in $\mathcal F_{k_0}$ with $\mathbb P(\mathsf I)\ge T^{-5}$ and $\mathbb P(\mathsf G_{k_0}^c\mid\mathsf I)\to0$ as $R\to\infty$.
*Proof.* Let $M=u(T^2)$ and $\mathsf I=\{\varphi_i(0)\in[M,M+1],\ \varphi_i>2\delta-M\text{ on }[-T,T],\ i=1,2\}$. On $\mathsf I$ take $x_1^*=x_2^*=0$: $\varphi_i(0)\ge u(T^2)\ge u(T)$, and the cross lies in $\{\varphi_1+\varphi_2>2\delta\}$. $\mathbb P(\varphi_i(0)\in[M,M+1])\ge T^{-2.1}$. Given $\varphi_i(0)=m\in[M,M+1]$, $\varphi_i$ is a Gaussian process with mean $\rho_i(t)m$ and variance $(1-\rho_i(t)^2)\operatorname{Var}\varphi_i\le1$, $\rho_i$ the correlation function of $\varphi_i$. $\inf\rho_i\ge-1+2c_0$ with $c_0>0$ for
large $R$ ($|K_i(t)|<1$ for $t\ne0$, $K_i\to0$ at infinity, and $\rho_i\to K_i$ uniformly). Let $t_0$ be such that $|\rho_i|\le\frac1{10}$ for $|t|\ge t_0$. On $|t|\le t_0$ the conditional probability of $\{\inf\varphi_i\le2\delta-M\}$ tends to $0$, because the conditional mean exceeds $-M$ by at least $c_0M\to\infty$. For $t_0\le|t|\le T$ the infimum has to be at least $0.89M$ below the mean. For a centred Gaussian process with variance in $[\frac12,1]$ and bounded variance of the derivative, the probability that it exceeds $x\geq 1$ in an interval of length $1$ is
at most $Cxe^{-x^2/2}$ (Rice's formula). As $(0.89M)^2/2=1.58\ldots\log T$, the conditional probability is at most $CT\sqrt{\log T}\,T^{-1.58}\to0$. So $\mathbb P(\mathsf I)\ge\frac12T^{-4.2}\ge T^{-5}$. The same estimate on $T\le|t|\le T+r$ with the height $u(T)$ instead of $M$, where $|\rho_i(t)|m\to0$ uniformly because $K_i(t)=O(|t|^{-c})$, gives $\mathbb P(\mathsf G_{k_0}^c\mid\mathsf I)\le rT^{-1+o(1)}\to0$. $\square$

$\mathsf I\in\mathcal F_{k_0}$; $\mathsf F_k$ depends on $W$ in $T_k+\frac r2\le|s|\le T_{k+1}+\frac r2$, and $\mathsf G_k$ on $W$ in $T_k-\frac r2\le|s|\le T_k+\frac{3r}2$. So $\mathsf I,\mathsf F_{k_0},\mathsf F_{k_0+1},\dots$ are independent, and $\mathsf G_j$ is independent of all of them except $\mathsf F_{j-1},\mathsf F_j$ (and $\mathsf I$ if $j=k_0$). With $\Pi=\mathbb P(\mathsf I)\prod_{k_0\le k<k_1}\mathbb P(\mathsf F_k)$,
$$\mathbb P(\mathsf P_{k_1})\ge\Pi-\sum_{k_0\le j<k_1}\mathbb P\Bigl(\mathsf I\cap\bigcap_k\mathsf F_k\cap\mathsf G_j^c\Bigr)\ge\Pi\Bigl(1-\frac{\mathbb P(\mathsf G_{k_0}^c|\mathsf I)}{\mathbb P(\mathsf F_{k_0})}-\sum_{k_0<j<k_1}\frac{\mathbb P(\mathsf G_j^c)}{\mathbb P(\mathsf F_{j-1})\mathbb P(\mathsf F_j)}\Bigr)\ge\frac\Pi2$$
for $R\ge R_5(\Lambda,\varepsilon)$, because $\mathbb P(\mathsf F_k)\ge c_1\Lambda^{-\eta}$ and $\mathbb P(\mathsf G_j^c)\le CrT_j^{-1}\le CR^{-\varepsilon}$ (Lemma 5.2; the level of $u(T_j)-2\delta$ is $(1-o(1))T_j$). So
$$\mathbb P(\mathsf P_{k_1})\ge\tfrac12T_{k_0}^{-5}(c_1\Lambda^{-\eta})^{\log R/\log\Lambda}\ge c_\Lambda R^{-10\varepsilon-\eta-\log(1/c_1)/\log\Lambda}.\tag{7.3}$$
If $\mathsf P_{k_1}$ holds and $|g_i-\varphi_i|\le\delta$ on $[-R,R]$, then $\{\varphi_1+\varphi_2>2\delta\}\subset\{F>0\}$ in $[-R,R]^2$, and the component of $\{F>0\}$ that contains $0$ contains the cross, of size $T_{k_1}\ge R/\Lambda$. So $\mathbb P\{\operatorname{diam}(G_0)\ge R/\Lambda\}\ge\mathbb P(\mathsf P_{k_1})-2R^{-10}$. Let $R\to\infty$, $\varepsilon\to0$, $\Lambda\to\infty$; with (6.1) this proves the first half of Theorem A.

## 8. The volume

**Lower bound.** Let $T=T_{k_1}\in(R/\Lambda,R]$ and for $x\in\mathbb R^2$ let $\mathsf W(x)$ be the event that there are $x_1^*,x_2^*\in[-\frac T2,\frac T2]$ such that the cross $\{x_1+x_1^*\}\times[x_2-T,x_2+T]\cup[x_1-T,x_1+T]\times\{x_2+x_2^*\}$ lies in the component of $\{F>0\}$ that contains $x$. By Section 7 and stationarity $p:=\mathbb P(\mathsf W(x))\ge R^{-\eta-o(1)}$ (in the sense of the iterated limit).
Let $Q=[0,\frac T2]^2$. If $x,x'\in Q$ and $\mathsf W(x),\mathsf W(x')$ hold, then the vertical segment for $x$ meets the horizontal one for $x'$, since $|x_1+x_1^*(x)-x_1'|\le T$ and $|x_2'+x_2^*(x')-x_2|\le T$. So all $x\in Q$ with $\mathsf W(x)$ lie in one component of $\{F>0\}$. Let $\mathcal V$ be the set of these $x$ and $v=|\mathcal V|$; $\mathbb Ev=p|Q|$. The component of every $x\in\mathcal V$ has volume $\ge v$. By stationarity
$$|Q|\,\mathbb P\{\operatorname{vol}(G_0)\ge\tfrac12p|Q|\}\ge\mathbb E\bigl[v\,\mathbf 1_{v\ge p|Q|/2}\bigr]\ge\tfrac12p|Q|,\quad\text{so}\quad\mathbb P\{\operatorname{vol}(G_0)\ge\tfrac18pT^2\}\ge\tfrac12p .$$
As $pT^2\ge R^{2-\eta-o(1)}$ and $p\ge R^{-\eta-o(1)}$, for given large $t$ choose $R=t^{\frac1{2-\eta}+o(1)}$ with $\frac18pT^2\ge t$; then $\mathbb P\{\operatorname{vol}(G_0)>t\}\ge t^{-\frac\eta{2-\eta}-o(1)}$.

**Upper bound.** For $R\geq 2$, $\mathbb P\{\operatorname{vol}(G_0)>t\}\le\mathbb P\{G_0\not\subset[-R,R]^2\}+t^{-1}\int_{[-R,R]^2}\mathbb P\{x\in G_0\}dx$. Let $\varrho=\frac14\min(|x_1|,|x_2|)\ge R^{2\varepsilon}$. If $x\in G_0$, then $G_0\not\subset(-\varrho,\varrho)^2$, and $G_0$, the component of $x$, is not contained in $x+(-\varrho,\varrho)^2$. Replace $g_i$ by $\varphi_i$ (Lemma 5.1): up to probability $2R^{-10}$, for one of the two signs both
$\mathcal C_{-2\delta}(\pm\varphi)\not\subset(-\varrho,\varrho)^2$ and the same event for the pair $\varphi_i(x_i+\cdot)$ occur. The first depends on $\varphi_i$ on $[-\varrho,\varrho]$, the second on $\varphi_i$ on $[x_i-\varrho,x_i+\varrho]$, $i=1,2$; these intervals have distance $\ge2\varrho\ge r$ for both $i$, so the events are independent. By Proposition 6.2, $\mathbb P\{x\in G_0\}\le C_\Lambda(\varrho/R^{2\varepsilon})^{-2\eta_\Lambda}+2R^{-10}$. As $2\eta_\Lambda<1$,
$\int_{[-R,R]^2}\min(|x_1|,|x_2|)^{-2\eta_\Lambda}dx\le CR^{2-2\eta_\Lambda}$, and the points with $\varrho<R^{2\varepsilon}$ have total area $\le CR^{1+2\varepsilon}\le CR^{2-2\eta_\Lambda}$. So the integral is $\le C_\Lambda R^{2-2\eta_\Lambda+4\varepsilon}$. With (6.1) and $R=t^{1/(2-\eta)}$ both terms are $t^{-\frac\eta{2-\eta}+o(1)}$. This completes the proof of Theorem A. $\square$

## 9. The lattice model: proof of Proposition C and an independent derivation of $\eta$

The set of columns met by $\mathcal C$ and the set of rows met by $\mathcal C$ are intervals. Inspect the variables one by one. After $k$ inspected values the known part of the cluster is a product-like set with column interval $I$ and row interval $J$; let $M=\max_I\alpha$, $m=\min_J\gamma$. An end of $I$ is *blocked* if the next column value has been inspected and is $<m$; an end of $J$ is blocked if the next row value has been inspected and is $>M$. Let $(i,j)\in\{0,1,2\}^2$ be the numbers of blocked ends of $I$ and of $J$.
In the order of the $k$ inspected values the $i$ blocked column values are the lowest ones, followed by $m$; the $j$ blocked row values are the highest ones, preceded by $M$. The exploration is finished iff $i=j=2$. Rule: if $i<2$ inspect the next column at a non-blocked end; if $i=2$, $j<2$ inspect the next row at a non-blocked end.

The next value is uniformly distributed among the $k+1$ gaps of the present order, independently of this order. A new column value is blocked if it falls into one of the $i+1$ gaps below $m$; it is a new maximum if it falls into one of the $j+1$ gaps above $M$, and then it releases the blocked rows whose values are below it: $l$ of them for exactly one gap, $l=0,\dots,j$. In the other gaps nothing changes. So for $i<2$: $(i,j)\to(i+1,j)$ with probability $\frac{i+1}{k+1}$, $(i,j)\to(i,j-l)$ with probability $\frac1{k+1}$
for $1\le l\le j$. In the same way for $i=2$, $j<2$: $(2,j)\to(2,j+1)$ with probability $\frac{j+1}{k+1}$, $(2,j)\to(2-l,j)$ with probability $\frac1{k+1}$, $l=1,2$. Starting from $(0,0)$ at $k=2$ (given $\alpha_0>\gamma_0$) only the states $(0,0),(1,0),(2,0),(0,1),(1,1),(2,1)$ and the dead state $(2,2)$ occur. So the transition matrix on the living states is $1+\frac1{k+1}A$,
$$A=\begin{pmatrix}-1&1&0&0&0&0\\0&-2&2&0&0&0\\1&1&-3&0&0&1\\1&0&0&-2&1&0\\0&1&0&0&-3&2\\0&0&0&1&1&-4\end{pmatrix}.$$
Solving $Ah=\lambda h$ with $h_1=1$ gives $h=(1,\,1+\lambda,\,\frac{(1+\lambda)(2+\lambda)}2,\,1+\lambda,\,\lambda^2+3\lambda+1,\,\frac{(2+\lambda)(\lambda^2+4\lambda+1)}2)$ and the last equation $\lambda^4+10\lambda^3+31\lambda^2+30\lambda+4=0$, i.e. with $\lambda=-x$: $(x^2-5x)^2+6(x^2-5x)+4=0$, $x^2-5x+3=\pm\sqrt5$. Its smallest root is $x=\frac{5-\sqrt{13+4\sqrt5}}2=\eta$. For $\lambda=-\eta$ all entries of $h$ are positive
($1,\ 0.842,\ 0.776,\ 0.842,\ 0.552,\ 0.363$). So if $\xi_k$ is the state after $k$ values, $\mathbb E[h(\xi_k);\text{alive}]=h(\xi_2)\prod_{l=3}^k(1-\frac\eta l)\asymp k^{-\eta}$, and $h\asymp1$ on the living states: $\mathbb P(\text{alive after }k\text{ values})\asymp k^{-\eta}$. When the exploration ends after $k$ values, $n(\mathcal C)=k-4$. $\square$

For one quadrant ($i,j\in\mathbb Z_{\ge0}$) the same method, due to Moseman and Winkler, has two living states and gives the exponent $\frac{3-\sqrt5}2$.

## 10. Proof of Proposition B

(i) Let $f=F|_\Pi$ and $Q=[0,R]^2$. Almost surely the zero set of $f$ is a $C^1$ curve system, transversal to $\partial Q$ and not containing corners (Bulinskaya's lemma for $f$ on the sides). By planar duality exactly one of the following holds: $\{f>0\}\cap Q$ contains a path from the left to the right side; $\{f<0\}\cap Q$ contains a path from the bottom to the top. As $f$ and $-f$ have the same law, the probabilities of the events ``$\{f>0\}$ joins the left and the right side'' and ``$\{f>0\}$ joins the bottom and the top'' have sum $1$, so one of them is $\ge\frac12$. Say the first one. On this event a component of $\{f>0\}$, hence a
component of $\{F>0\}$, of diameter $\ge R$ meets the segment $\{R/2\}\times[0,R]$, which consists of at most $R+1\le2R$ segments of length $\leq 1$. So one of these is met with probability $\ge\frac12\cdot\frac1{2R}$, and it lies in a ball of radius $1$. Use stationarity. (No symmetry of the field is needed.)

(ii) $F$ is analytic. *Non-degeneracy:* for distinct $z_1,\dots,z_N$ the Gaussian vector $(F(z_i),\nabla F(z_i))_{i\le N}$ is non-degenerate. Otherwise $E(\omega)=\sum_i(c_i+\sqrt{-1}\langle v_i,\omega\rangle)e^{\sqrt{-1}\langle z_i,\omega\rangle}$, with coefficients not all zero, vanishes on a circle $|\omega|=s$, $s>0$ (rotation invariance of the spectral measure), hence on the complex curve $\omega_1^2+\omega_2^2=s^2$. On it take $\omega=s(\cos(\phi+\sqrt{-1}y),\sin(\phi+\sqrt{-1}y))$, $y\to\infty$: the real part of
$\sqrt{-1}\langle z,\omega\rangle$ is $\frac s2e^y\langle z,n_\phi\rangle+O(e^{-y})$ with a unit vector $n_\phi$ that rotates with $\phi$. For all but finitely many $\phi$ the numbers $\langle z_i,n_\phi\rangle$ are different, so the term with the largest one (among those with non-zero coefficients) dominates, a contradiction.

*Narrow places are rare.* Let $q$ be a closed unit square, $3q$ the concentric square of side $3$, and $\mathcal A_q$ the infimum of $|C\cap3q|$ over the nodal domains $C$ that meet $q$ and are not contained in $3q$. *For every $N$, $\mathbb P(\mathcal A_q\le a)\le C_Na^N$, $0<a<1$.* Proof: let $S=1+\|F\|_{C^2(5q)}$; all moments of $S$ are finite. Let $C$ be such a domain, $F>0$ on $C$, and take $N$ points $z_i\in C$ on a path in $C$ from $q$ to the boundary of $2q$, with mutual distances $\ge\frac1{2N}$. The disc
of radius $F(z_i)/(2S)\leq \frac12$ about $z_i$ lies in $C\cap3q$, so $F(z_i)\le CS|C\cap3q|^{1/2}$. In the sector of radius $|\nabla F(z_i)|/(2S)\le\frac12$ and opening $\frac{2\pi}3$ around the direction of $\nabla F(z_i)$, $F$ is positive by Taylor's formula, so $|\nabla F(z_i)|\le CS|C\cap3q|^{1/2}$. If $\mathcal A_q\le a$ and $S\le a^{-1/16}$, then $|F|+|\nabla F|\le Ca^{7/16}$ at the points of a net of mesh $a^{1/2}$ next to $z_1,\dots,z_N$. There are at most $C_Na^{-N}$ such $N$-tuples in the net, and for each of them the
probability is $\le C_N(a^{7/16})^{3N}$, because the density of $(F(z_i),\nabla F(z_i))_i$ is bounded uniformly for separated points in a bounded set. So $\mathbb P(\mathcal A_q\le a)\le C_Na^{5N/16}+\mathbb P(S>a^{-1/16})$. $\square$

Let $R\ge10$ and $a=R^{-\varepsilon}$. On the event $\mathcal X$ that $\{F>0\}$ joins the left and the right side of $Q=[0,R]^2$ (probability $\frac12$ by isotropy) let $C$ be a component of $\{F>0\}$ in the plane that contains a crossing. It meets at least $\frac R4$ of the unit squares $q=v+[0,1]^2$, $v\in\mathbb Z^2$, $q\cap Q\ne\varnothing$, with disjoint $3q$ (one for every fourth column), and is not contained in any $3q$. With probability $\ge1-C_NR^{2-\varepsilon N}$ all $\mathcal A_q\ge R^{-\varepsilon}$. So with probability $\ge\frac14$ for
large $R$ there is a component of diameter $\ge R$ and area $\ge\frac15R^{1-\varepsilon}$ within distance $3$ of $Q$. Then $\mathbb E|\{x:\operatorname{dist}(x,Q)\le3,\operatorname{diam}(G_x)\ge R,\operatorname{vol}(G_x)\ge\frac15R^{1-\varepsilon}\}|\ge\frac1{20}R^{1-\varepsilon}$, and by stationarity $\mathbb P\{\operatorname{diam}(G_0)\ge R,\operatorname{vol}(G_0)\ge\frac15R^{1-\varepsilon}\}\ge cR^{-1-\varepsilon}$. Rename $\varepsilon$. $\square$

## 11. What this gives for the question, and what stays open

*Part (b).* Theorem A gives the exact tail exponents for a class of planar fields that contains sign-changing covariances. These are the first exact tail exponents for $\operatorname{vol}(G_0)$, and the first class of smooth planar fields for which the exponents are known. The tail is extremely heavy: $\mathbb E\operatorname{vol}(G_0)^p<\infty$ for $p<0.0856\ldots$ and $=\infty$ for larger $p$. The exponents do not depend on $g_1,g_2$. They differ from the values conjectured for the Bernoulli
class ($\frac5{48}$ for the diameter), as Muirhead (2022, Section 1.3) conjectured for these fields.
*Part (a).* For fields as in Theorem A, $\mathbb P\{\operatorname{vol}(G_0)<\infty\}=1$ was known (Muirhead 2022).
*For every planar field, the random plane wave included:* Proposition B. Together with N091 (`nodal-large-components`, Corollary 3) this is all that is known at level $0$ for the plane wave: large nodal domains near a point have probability at least about $1/R$, and unbounded nodal lines, if they exist, are superlinear.
*Fields with $\kappa\to0$ and sign changes:* a positive answer to (a), with polynomial upper bounds for the tail, for fields whose spectral measure is comparable to that of a nonnegative covariance is in the separate target `nodal-domain-bounded`. *The plane cut along a ray, half-planes:* for all fields with a rotation symmetry, including the random plane wave, see `nodal-slit-plane`; rates in half-planes: `nodal-half-plane`.
*Open:* (a) and any upper bound for $\mathbb P\{R<\operatorname{diam}(G_0)<\infty\}$ for the plane wave and for general fields with $\kappa\to0$ and sign changes; additive fields with $\operatorname{Var}g_1\ne\operatorname{Var}g_2$ (then $G_0$ has sides $\ell$ and $\ell^{K_1(0)/K_2(0)}$; the same scheme reduces the exponent to a chain with kernels $\bigl(\frac{x^p+s^p}{x^p+V^p}\bigr)^2$, $p\neq1$, for which no explicit harmonic function was found);
$f=\sum_{i\le k}g_i(\langle x,v_i\rangle)$ with $k\ge3$.

## 12. Literature

Read: S. Muirhead, *Boundedness of the nodal domains of additive Gaussian fields*, Theory Probab. Math. Statist. 106 (2022), 143–155, arXiv:2111.09059v2 (statements, Section 1.3, proofs of Theorems 1.2, 1.8); E. R. Moseman, P. Winkler, *On a form of coordinate percolation*, Combin. Probab. Comput. 17 (2008), no. 6, 837–845, DOI 10.1017/S0963548308009474 (author's version, complete); G. Pete, *Corner percolation on $\mathbb Z^2$ and the square root of 17*, Ann. Probab. 36 (2008), 1711–1747, arXiv:math/0507457 (abstract and introduction).
Searched (21–22 December 2026): arXiv "coordinate percolation" (3), "corner percolation" (5), additive AND percolation AND Gaussian (21), "level sets" AND "additive Brownian motion" (1); web: exponents for $X_i+Y_j>0$, one-arm lower bounds without FKG.

- *Theorem A*: **NEW AS FAR AS WE CAN TELL.** Muirhead proves boundedness and box-crossing estimates and writes: "we conjecture this is also true in the stationary case" (that the exponents differ from those of Bernoulli percolation). For additive Brownian motion/corner percolation, a different universality class, Pete found the exponent $(5-\sqrt{17})/4$ for the diameter.
- *Proposition C*: for one quadrant Moseman and Winkler computed the exact percolation probability $\Theta(t)$, with critical exponent $(3-\sqrt5)/2$, by the order-statistics chain used in Section 9; the full-plane exponent is new as far as we can tell. The idea of Section 9 is theirs.
- *Proposition B(i)*: the duality argument is standard; for positively correlated fields a bound of the order $1/R$ for nodal arms is stated by Muirhead (arXiv:2206.10724), and much better bounds are known (Dewan–Muirhead 2023). We found no statement for fields without positive correlation. Not claimed as a new idea.

## 13. Steps an auditor should attack hardest

1. (4.1): independence of the unseen marks at the ends of $I$; the factor for both ends; the first steps with threshold $0$.
2. Lemma 4.1(b),(c): the identity (4.2) and the cancellation; check numerically with `code_A/check_exponent.py`.
3. Lemma 4.3(a): the events used in the recursion are independent (positions $|t|<\Lambda/2$ against $\Lambda/2\le|t|<\Lambda$); (b): Mecke's formula and the claim that an added maximum at $|t|$ is not seen before the exploration leaves $(-|t|,|t|)^2$.
4. Lemma 4.4: the conditioning on the explored box and on the size of the new level.
5. Lemma 5.3: the continuity of the exploration as a functional of the point processes; uniformity in $T$ and $h$; that $C_1,c_1$ do not depend on $\Lambda,\varepsilon$.
6. Lemma 6.1(ii): the treatment of the gaps $T_k\le|t|\le T_k+r$, which are not independent of their neighbours.
7. (7.1): the case where the old maximum $x_1^*$ is higher than the new one.
8. Section 8: all good points of $Q$ lie in one component.

## 14. Proposed text for the sheet

```latex
\begin{quote}
\textbf{Partial result: exact tail exponents for additive planar fields; lower bounds for all fields.}

Put $\eta=\frac12\bigl(5-\sqrt{13+4\sqrt5}\bigr)=0.15776\ldots$
\begin{itemize}
\item[(1)] Let $m=2$ and $F(x_1,x_2)=g_1(x_1)+g_2(x_2)$, where $g_i=q_i*W_i$ are independent stationary Gaussian processes of equal variance, $W_i$ white noise on $\R$, $q_i\in C^3$ and
$|q_i^{(j)}(t)|\le C(1+|t|)^{-\beta}$ for $j\le3$ and some $\beta>\frac12$. No sign condition is imposed; an example is $K_i(t)=\cos(t)e^{-t^2}$. Then
\[
\P\{\operatorname{diam}(G_0)>R\}=R^{-\eta+o(1)},\qquad\P\{\operatorname{vol}(G_0)>t\}=t^{-\eta/(2-\eta)+o(1)},\qquad\tfrac{\eta}{2-\eta}=0.0856\ldots
\]
\item[(2)] For every centred stationary Gaussian field satisfying $(\rho1)$--$(\rho3)$, $m\ge2$, the unit ball meets a nodal domain of diameter $\ge R$ with probability at least $1/(4R)$. For the random plane wave,
$\P\{\operatorname{diam}(G_0)>R\}\ge c_\varepsilon R^{-1-\varepsilon}$ and $\P\{\operatorname{vol}(G_0)>t\}\ge c_\varepsilon t^{-1-\varepsilon}$ for every $\varepsilon>0$.
\end{itemize}
Part (a) for the random plane wave remains open, and so does every upper bound for the tail there.
\end{quote}

\noindent\emph{Proof in brief.}
\begin{itemize}
\item \emph{(1), reduction.} The projections of $G_0$ (say $F>0$ on $G_0$) to the axes are found by extending two intervals alternately: the first one until $g_1\le-\max g_2$, the second one until $g_2\le-\max g_1$, the maxima being taken over the parts already seen. So only extremes matter. By the Poisson convergence of the high maxima
and the deep minima, in the coordinate $x=e^{u^2/2}$ for the height $u$, the exploration at every large scale is close to one scale-invariant Markov chain.
\item \emph{(1), exact solution.} If one interval is extended from the threshold $s$ to $V$, the new maximum $U'$ has the law $\P(U'\le x)=\bigl(\frac{x+s}{x+V}\bigr)^2$. With $w^2-w=3+\sqrt5$, $w>0$, the function
\[
\int_V^\infty\!\!\int_U^\infty\bigl[(U+V')^2(V+U')^2-(s_u+V')^2(s_v+U')^2\bigr](U'+V')^{-w-3}\,dU'\,dV'
\]
is harmonic for the chain, homogeneous of degree $3-w=\eta$, positive while the exploration is alive and zero when it dies. Optional stopping gives survival up to scale $R$ with probability of order $R^{-\eta}$.
\item \emph{(1), volume.} At scale $R$ all points of a square of side $R/2$ whose component contains a cross of size $R$ centred near them lie in the same component; so the component has area about $R^{2-\eta}$. The upper bound uses the two-point function.
\item \emph{(2).} In a square either $\{F>0\}$ joins the left and right sides or $\{F<0\}$ joins the bottom and the top.
\end{itemize}

\noindent\emph{Novelty and credit.} For these fields Muirhead \cite{Mui22} proved that $G_0$ is bounded and conjectured that the critical exponents differ from those of Bernoulli percolation. The exponents are new as far as we can tell. For the lattice analogue in one quadrant, Moseman and Winkler \cite{MW08} computed the percolation
probability, with critical exponent $(3-\sqrt5)/2$; their order-statistics method, extended to the full plane, gives $\eta$ again as minus the top eigenvalue of an explicit $6\times6$ matrix. For corner percolation, a discrete form of additive Brownian motion, Pete \cite{Pet08} found the exponent $(5-\sqrt{17})/4$. The duality argument in (2) is standard.
```

Bibliography entries to add: `MW08` and `Pet08` (data above; Pete: Ann. Probab. **36** (2008), no. 5, 1711–1747, DOI 10.1214/07-AOP373), `LLR83`: M. R. Leadbetter, G. Lindgren, H. Rootzén, *Extremes and Related Properties of Random Sequences and Processes*, Springer, New York, 1983, DOI 10.1007/978-1-4612-5449-2.

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was db7a682464d8a1b28f44a234ed1b815b). Items 1–7 are the fixes F1–F7 of `audit_hostile_A.md`, Section 6; items 8 and 9 come from the third reading and from `blind_reconstruction_A.md`. They concern hypotheses to be verified, credit and wording; no proof changes. Section 14 is superseded by the sheet N093.

1. (F1; Sections 1, 11) *The fields of Theorem A satisfy $(\rho1)$–$(\rho4)$ of the source, but they are degenerate members of its class.* The spectral measure is $\rho_1\otimes\delta_0+\delta_0\otimes\rho_2$ with $d\rho_i=|\hat q_i|^2d\lambda$. $(\rho1)$: $q_i''\in L^2$. $(\rho2)$: $\rho_i$ is absolutely continuous. $(\rho3)$: the two axes do not lie in one line. $(\rho4)$: let $\lambda_i\neq0$ be an accumulation point of $\operatorname{spt}\rho_i$. Second divided differences of $\cos(2\pi\lambda x)$ in the frequency, with three frequencies in $\operatorname{spt}\rho_i$ near $\lambda_i$, approximate $\varphi_i(x)=(1+\kappa x^2)\cos(2\pi\lambda_ix)$ uniformly on bounded sets. For small $\kappa>0$, $\varphi_i\le\varphi_i(0)=1$ on $[-a_i,a_i]$, $a_i=\frac1{2|\lambda_i|}$, and $\varphi_i(\pm a_i)<-1$. So $\varphi_1(x_1)+\varphi_2(x_2)$ is negative on the boundary of $[-a_1,a_1]\times[-a_2,a_2]$ and equals $2$ at $0$. *Degenerate:* the spectral measure is carried by two lines, and the covariance $K_1(x_1)+K_2(x_2)$ does not tend to $0$ along the coordinate axes.
2. (F2; Section 10(i)) $(\rho1)$–$(\rho3)$ suffice in Proposition B(i): for $a\ne0$ in $\mathbb R^2$, $(\rho3)$ gives $\operatorname{Var}\langle a,\nabla(F|_\Pi)\rangle=4\pi^2\int(a_1\lambda_1+a_2\lambda_2)^2d\rho>0$, so $(F,\nabla F|_\Pi)$ is non-degenerate at every point, and $F\in C^{1+\alpha}$ for all $\alpha<1$ by $(\rho1)$. Bulinskaya's lemma then applies in $Q$ and on its sides.
3. (F3; Sections 1, 11, 14) In Proposition B(ii) the event $\{\operatorname{vol}(G_0)>t\}$ contains $\{\operatorname{vol}(G_0)=\infty\}$, which is not excluded for the random plane wave. So B(ii) is not a lower bound for $\mathbb P\{t<\operatorname{vol}(G_0)<\infty\}$.
4. (F4; status line, Section 14) "Lower bounds for all fields" is too strong. For general fields only B(i) is proved; it concerns some nodal domain near the origin, not $G_0$.
5. (F5; status line, Section 11) Delete "this is all that is known at level $0$ for the plane wave" (see Muirhead–Rivera–Vanneuville 2023, Section 4.2, and the targets `nodal-slit-plane`, `nodal-half-plane`). Replace "the only known class of smooth planar fields with sign-changing covariance for which $G_0$ is known to be bounded" by "the first such class (Muirhead 2022)". Add "as far as we know" to "the first exact tail exponents" and to "the first class of smooth planar fields for which the exponents are known".
6. (F6) Every short form of Theorem A must contain "with equal variances".
7. (F7; Sections 12, 14) Moseman and Winkler compute the critical exponent $(3-\sqrt5)/2$ of the percolation probability $\Theta(t)$ as $t\downarrow t_c$, in one quadrant. The entry `LLR83` is not needed on the sheet.
8. (credit; `NOTE_credit_corner_percolation.md`) For corner percolation with arbitrary label probabilities the exponents of Pete were obtained by V. Jandhyala, *Universal exponents for corner percolation with biased line labels*, preprint 2612.02840v1 (16 December 2026, unrefereed). The statement was read, the proof was not checked.
9. (second proofs) The blind reconstruction has other proofs of Theorem A and Proposition B. (a) Upper bound for the diameter: a comparison with independent blocks and a restart at every scale, in place of the Poisson limit. (b) The harmonic function $H$ is a finite sum of powers with Gamma factors; in this form $H$ is defined without an integral and the martingale property follows from one derivative. (c) B(i): nested boundary curves in place of duality; this gives $1/\lceil R/1.9\rceil$. (d) In B(ii) the condition $a>0$ is needed only to exclude a constant field.

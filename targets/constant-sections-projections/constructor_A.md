Curated by Paata Ivanisvili

# N109: Bonnesen's uniqueness question has a negative answer in every odd dimension

Problem ids: N109 (main), remarks on N110. Role: Constructor A. Started 00:55 PT, report written 01:15–01:35 PT, 22 December 2026.

**Status: PROVED (counterexample).** For every $d\ge3$, $d\ne4$, there are two non-congruent convex bodies of revolution $K_1,K_2\subset\mathbb R^d$ with $C^\infty$
boundaries of positive curvature, as close to the unit ball as we wish in $C^\infty$, with $M_{K_1}\equiv M_{K_2}$ (maximal sections) and
$P_{K_1}\equiv P_{K_2}$ (projections). In particular the answer to Bonnesen's question of 1929 ($d=3$) is negative, also near the ball, and the
same holds in every odd dimension. (Even $d\ge4$, including $d=4$, is due to Nazarov, Ryabogin and Zvavitch.) Moreover the "smallest missing step" recorded on the sheet
(the form $B$ has no zero divisors among smooth odd functions modulo $H_1$) is false. Not claimed: anything about central sections
($A_{K_1}\equiv A_{K_2}$ in addition), about real-analytic pairs, or about N110 (both functions constant).

## 0. Claims

For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ put $M_K(u)=\max_t\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$ and
$P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$; $h_K$ is the support function. An isometry is $x\mapsto Rx+z$, $R\in O(d)$.

> **Theorem 1.** Let $d\ge3$, $d\ne4$. For every neighbourhood $\mathcal W$ of the constant $1$ in $C^\infty(S^{d-1})$ there are convex bodies of
> revolution $K_1,K_2\subset\mathbb R^d$ about the same axis $\mathbb Re$ with $h_{K_1},h_{K_2}\in\mathcal W$, $M_{K_1}\equiv M_{K_2}$ and $P_{K_1}\equiv P_{K_2}$ on
> $S^{d-1}$, such that $K_2$ is not the image of $K_1$ under any isometry. One can take $h_{K_1}(v)=1+(\text{odd polynomial of degree }9\text{ in }\langle v,e\rangle)$,
> and for this $K_1$ there is a family $K_2(c)$, $0<|c|<c_0$, of pairwise different bodies with these properties, $h_{K_2(c)}\to h_{K_1}$ in $C^\infty$ as $c\to0$.

> **Corollary.** For odd $d\ge3$ a convex body in $\mathbb R^d$ is in general not determined, up to isometries, by its maximal section function and its
> projection function. For $d=3$ this answers Bonnesen's question.

> **Theorem 2.** ($d=3$.) For odd $a,b\in C^1(S^2)$ let $B(a,b)(u)=\int_{C_u}\partial_ua\,\partial_ub-\frac1{2\pi}\int_{C_u}\partial_ua\int_{C_u}\partial_ub$, $C_u=S^2\cap u^\perp$.
> There are an odd polynomial $a$ of degree $9$ in $\langle\theta,e\rangle$ and an odd $b\in C^\infty(S^2)$, $b=b(\langle\theta,e\rangle)$, $b\not\equiv0$, vanishing near the
> equator $\{\langle\theta,e\rangle=0\}$, with $B(a,b)\equiv0$. Neither lies in $H_1$.

**Ledger.** Theorem 1 [proved]; Corollary [proved]; Theorem 2 [proved]; Lemmas 1.1–1.5, 2.1–2.3, 3.1–3.2, Prop. 4.1, Lemma 5.1, Prop. 5.2 [proved];
first-order formulas (5.1)–(5.2) and the values of $\sigma_d$ also checked numerically / in exact arithmetic (`code_A/first_order.py`); a zero divisor and an explicit pair were computed numerically (section 9) [numerical, not used in the proof].

**The idea in a few lines.** Work with bodies of revolution, and let $y=\langle v,e\rangle$ be the latitude of the normal. (1) $P_{K_1}=P_{K_2}$ is a local condition: with $r(y)$ the
radius of the parallel of $\partial K$ with normal latitude $y$, it says that $r(y)^{d-1}+r(-y)^{d-1}$ is the same for both bodies; it is solved in closed form
by one free function $\zeta$. (2) The remaining equation $M_{K(\zeta)}=M_{K_1}$ has the linearization
$E(T(z))=\nu(z)E(z)+(\text{Volterra term})$, where $z$ and $T(z)$ are the normal latitudes at the two ends of the maximal section. (3) $K_1$ is chosen so that at one latitude $y_0$ the two normals are
at equal latitudes and $T(z)-z$ has a double zero, with $\nu(y_0)>1$. Then solutions can start from zero at $y_0$: the equation has a
one-dimensional kernel consisting of functions that vanish for $z\le y_0$ and are flat there, and it is solvable for all right-hand sides, with tame estimates. (4) The
Nash–Moser theorem gives a curve of exact solutions.

---

## 1. Bodies of revolution

Fix $d\ge3$, a unit vector $e$, $m=\frac{d-2}2>0$, and $\kappa=\mathrm{vol}_{d-2}$ of the unit ball of $\mathbb R^{d-2}$. $\|\cdot\|_k$ is the $C^k$ norm on a compact interval or rectangle.
For $H\in C^\infty[-1,1]$ put
$$p_H=H-yH',\qquad q_H=p_H+(1-y^2)H'',\qquad X_H=yH+(1-y^2)H'.$$
Then, by direct differentiation,
$$X_H'=q_H,\qquad p_H'=-yH'',\qquad \big((1-y^2)p_H^2\big)'=-2y\,p_Hq_H.\tag{1.1}$$

**Lemma 1.1.** If $p_H,q_H>0$ on $[-1,1]$, then $h(v)=H(\langle v,e\rangle)$ is the support function of a convex body of revolution $K_H$ with $C^\infty$ boundary and positive curvature. The point
of $\partial K_H$ with outer normal $v=ye+\sqrt{1-y^2}\,\omega$ ($\omega\in S^{d-1}\cap e^\perp$) is $X_H(y)e+\sqrt{1-y^2}\,p_H(y)\omega$; the principal radii of curvature there are $p_H(y)$ ($d-2$ times)
and $q_H(y)$.
*Proof.* $h$ is $C^\infty$ on the sphere, and the gradient at $v$ of its 1-homogeneous extension is $Hv+H'(e-yv)$, which is the stated point. Its differential along the parallel is multiplication by $p_H$; along
the meridian $\frac{dv}{dy}=(1,-\frac y{\sqrt{1-y^2}})$ and, by (1.1), $\frac d{dy}(X_H,\sqrt{1-y^2}p_H)=q_H\cdot(1,-\frac y{\sqrt{1-y^2}})$. So the
restricted Hessian of the 1-homogeneous extension has eigenvalues $p_H,q_H>0$, which gives convexity and the rest. ∎

**Lemma 1.2 (projections).** Let $p_{H_i},q_{H_i}>0$, $\Theta_{H}:=p_H^{d-1}$. If $\Theta_{H_1}(y)+\Theta_{H_1}(-y)=\Theta_{H_2}(y)+\Theta_{H_2}(-y)$ on $[-1,1]$, then $P_{K_{H_1}}\equiv P_{K_{H_2}}$, and
$\mathrm{vol}_{d-1}(K_{H_1}\cap u^\perp)=\mathrm{vol}_{d-1}(K_{H_2}\cap u^\perp)$ for $u\perp e$.
*Proof.* The surface area measure of $K_H$ has density $f_H=p_H^{d-2}q_H$ (Lemma 1.1). As $H''=-p_H'/y$ (smooth at $0$), $f_H=\Theta_H-\frac{(1-y^2)\Theta_H'}{(d-1)y}$. The linear operator
$\Theta\mapsto\Theta-\frac{(1-y^2)\Theta'}{(d-1)y}$ maps odd functions to odd functions, so $f_{H_1}-f_{H_2}$ is odd, and Cauchy's formula $P_K(u)=\frac12\int_{S^{d-1}}|\langle u,v\rangle|f_K(v)\,dv$ gives $P_{K_{H_1}}=P_{K_{H_2}}$. If $u\perp e$,
the reflection in $u^\perp$ preserves $K_H$, so midpoints of mirror pairs show $K_H|u^\perp=K_H\cap u^\perp$. ∎

**Lemma 1.3 (sections).** For $x\in(0,1]$, $\tau\in\mathbb R$ put
$$N_H(x,\tau,y)=x(1-y^2)p_H(y)^2-(1-x)(\tau-X_H(y))^2,\qquad A_H(x,\tau)=\kappa\,x^{\frac{1-d}2}\int_{-1}^1N_H(x,\tau,y)_+^m\,q_H(y)\,dy.$$
Let $u\in S^{d-1}$, $s=\langle u,e\rangle\in[0,1)$, $x=1-s^2$. Then $\mathrm{vol}_{d-1}(K_H\cap(u^\perp+s\tau u))=A_H(x,\tau)$.
*Proof.* Write $u=se+\sqrt x\,\omega$. The slice of $K_H$ at axial coordinate $X=X_H(y)$ is a $(d-1)$-ball of radius $r=\sqrt{1-y^2}\,p_H(y)$; the hyperplane $\langle\cdot,u\rangle=t$ meets it in a
$(d-2)$-ball of radius$^2$ $r^2-(t-sX)^2/x$ (empty if negative), and the $(d-1)$-volume element of the hyperplane is $dX/\sqrt x$ times the $(d-2)$-volume. With $t=s\tau$, $dX=q_Hdy$ and $1+2m=d-1$ the
formula follows. ∎

**Lemma 1.4 (the maximal section near the ball).** There are $\tau_*\in(0,\frac14)$, an integer $r_0$ and a neighbourhood $\mathcal N$ of $1$ in $C^{r_0}[-1,1]$ such that for $H\in\mathcal N\cap C^\infty$, with $R=[\frac18,1]\times[-\tau_*,\tau_*]$:
(i) $p_H,q_H\in(\frac12,2)$.
(ii) For $(x,\tau)\in R$ the set $\{y\in[-1,1]:N_H(x,\tau,y)>0\}$ is an interval $(-y_-,y_+)$ with $y_\pm=y^H_\pm(x,\tau)\in[\frac14,1]$; $\pm\partial_yN_H<-\frac14$ for $\pm y\in[\frac14,1]$; $y_\pm^H(1,\tau)=1$; and $y_\pm^H\in C^\infty(R)$.
(iii) The function $D_H(x,\tau)=\int_{-y_-}^{y_+}N_H^{m-1}(\tau-X_H)q_H\,dy$ is $C^\infty$ on $R$, $\partial_\tau D_H>0$, and for each $x$ it has exactly one zero $\tau=\tau_H(x)\in(-\tau_*,\tau_*)$; $\tau_H\in C^\infty[\frac18,1]$.
(iv) If $s=\langle u,e\rangle\in[0,1)$ and $x=1-s^2\ge\frac18$, then $M_{K_H}(u)=A_H(x,\tau_H(x))$.
(v) The maps $H\mapsto y_\pm^H,A_H,D_H\in C^\infty(R)$ and $H\mapsto\tau_H\in C^\infty[\frac18,1]$ are smooth tame on $\mathcal N\cap C^\infty[-1,1]$ (see the conventions below).
(vi) $x\mapsto y_\pm^H(x,\tau_H(x))$ has derivative $\ge\frac14$ on $[\frac18,1]$ and maps $[\frac18,1]$ onto an interval that contains $[\frac25,1]$; for $H=1$ it is $\sqrt x$, and $\tau_1\equiv0$.

*Tame maps (conventions).* We use Hamilton's paper [Ham82]. Spaces $C^\infty(Q)$, $Q$ a compact interval or rectangle, are graded by the $C^k$ norms; they are tame: a linear extension operator of Seeley type [See64] makes $C^\infty(Q)$ a tame direct summand of
$C^\infty$ of a torus, which is tame by [Ham82, II.1.3.6]. Compositions of smooth tame maps are smooth tame. We use:
(T1) linear maps with $\|Lf\|_k\le C_k\|f\|_{k+r}$ for all $k$ are smooth tame: differentiation, restriction, extension, integration of $f(b,\theta)$ in $\theta$ against a fixed $L^1$ weight.
(T2) $f\mapsto F(\cdot,f(\cdot))$ with $F$ smooth, and the composition $(f,\varphi)\mapsto f(b,\varphi(b,\theta))$, are smooth tame [Ham82, II.2.2.6 and II.2.3.3] (stated there for compact manifolds; for rectangles the same proof works, or one extends $f$ and $\varphi$).
(T3) Let $F_0\in C^\infty(Q\times J)$ have for every $b\in Q$ exactly one zero $w_0(b)$ in the interval $J$, in its interior, with $\partial_wF_0(b,w_0(b))\neq0$. Then every $F$ in a $C^1$-neighbourhood has the same property, and $F\mapsto w_F\in C^\infty(Q)$ is smooth
tame. (Locally $w_F$ is a component of the inverse of $(b,w)\mapsto(b,F(b,w))$, so the tame estimate is the one of [Ham82, II.2.3.5]: differentiate $F(b,w_F(b))=0$ and interpolate. The derivative is $Dw_F[G]=-(G/\partial_wF)(b,w_F(b))$, so smoothness and tameness of all
derivatives follow by induction from (T2).)

*Proof of Lemma 1.4.* Extend $H$ to $[-\frac32,\frac32]$ by $1+\mathbb E(H-1)$, $\mathbb E$ a linear extension operator bounded in every $C^k$; values with $|y|>1$ do not enter the definitions and are used only to apply the implicit function theorem at $x=1$. For $H\equiv1$,
$$N_1=x-(y-(1-x)\tau)^2-x(1-x)\tau^2 .\tag{1.2}$$
For $\tau=0$: $N_1=x-y^2\ge\frac1{16}$ if $|y|\le\frac14$, and $\partial_yN_1=-2y$. So for $\tau_*$ and $\mathcal N$ small, $N_H>\frac1{32}$ for $|y|\le\frac14$ and $\pm\partial_yN_H<-\frac14$ for $\pm y\in[\frac14,\frac32]$; moreover $N_H(x,\tau,\pm1)=-(1-x)(\tau-X_H(\pm1))^2\le0$, with
equality only for $x=1$, since $X_H(\pm1)=\pm H(\pm1)$ is close to $\pm1$. This gives (ii), and (T3) applies to $y_\pm^H$, with $w=\pm y$ in the interval $[\frac14,\frac32]$. Next, $N_H=(y_+-y)Q_+$ with
$Q_+(x,\tau,y)=-\int_0^1\partial_yN_H(x,\tau,y+\theta(y_+-y))d\theta$, and $Q_+>0$ on $0\le y\le y_+$ (for $y\ge\frac14$ by the bound on $\partial_yN_H$, for $y\le\frac14$ since $N_H>0$). Hence for $j\in\{m-1,m\}$ and a smooth function $G$ of $(x,\tau,y)$
$$\int_0^{y_+}N_H^{j}G\,dy=y_+^{j+1}\int_0^1(1-\theta)^{j}\,[Q_+^{j}G](x,\tau,\theta y_+)\,d\theta ,\tag{1.3}$$
which is $C^\infty$ on $R$, and similarly for $\int_{-y_-}^0$. So $A_H,D_H\in C^\infty(R)$ and (v) follows for $y_\pm,A_H,D_H$ from (T1)–(T3). By (1.2) with $Y=y-(1-x)\tau$, $\tau-y=x\tau-Y$,
$$D_1(x,\tau)=x\tau\,\big(x-x(1-x)\tau^2\big)^{m-\frac12}\,\mathrm B(\tfrac12,m).\tag{1.4}$$
Hence $\partial_\tau D_1>0$ on $R$ for $\tau_*$ small, and $D_1(x,\pm\tau_*)$ has the sign $\pm$. Since $D_H\to D_1$ in $C^1(R)$ as $H\to1$ in $C^{r_0}$, (iii) follows, and (T3) gives (v) for $\tau_H$. (vi) is clear for $H=1$, where $y_\pm=\sqrt x$ and $\frac1{\sqrt8}<\frac25$, and follows for
$\mathcal N$ small.
(iv) For $0<m<1$ the functions $N_H(x,\tau',\cdot)_+^{m-1}$, $\tau'$ near $\tau$, are uniformly integrable by (ii), so for all $m>0$ one may differentiate under the integral sign:
$$\partial_\tau A_H=-2m\kappa(1-x)x^{\frac{1-d}2}D_H .\tag{1.5}$$
Let $s>0$. By the Brunn–Minkowski theorem $V(t)=\mathrm{vol}_{d-1}(K_H\cap(u^\perp+tu))$ satisfies: $V^{1/(d-1)}$ is concave on its support. By (1.5) and (iii) $V'(s\tau_H(x))=0$, and $V(s\tau_H(x))>0$; so this is the maximum. If $s=0$, $V$ is even in $t$ (reflection in $u^\perp$), so its maximum is $V(0)=A_H(1,\tau)$ for any $\tau$. ∎

**Lemma 1.5 (variation).** For $H\in\mathcal N\cap C^\infty$, $G\in C^\infty[-1,1]$, $(x,\tau)\in R$:
$$\frac{d}{dr}\Big|_{r=0}A_{H+rG}(x,\tau)=2m\kappa\,x^{\frac{3-d}2}\int_{-y_-}^{y_+}N_H^{m-1}\,p_Hq_H\,G\,dy .$$
*Proof.* Let $\delta p=G-yG'$, $\delta X=yG+(1-y^2)G'$, $\delta q=(\delta X)'$. Then $\delta N=2x(1-y^2)p\,\delta p+2(1-x)(\tau-X)\delta X$ and, integrating by parts ($N^m\delta X$ vanishes at the ends),
$\delta\int N^mq=\int mN^{m-1}[q\,\delta N-\partial_yN\,\delta X]$. By (1.1)
$$\partial_yN=-2x\,y\,pq+2(1-x)(\tau-X)q,\tag{1.6}$$
so the bracket is $2xpq\,[(1-y^2)\delta p+y\,\delta X]=2xpq\,G$. ∎

## 2. Perturbations that keep the projections

Fix $y_0\in(\frac12,1)$, $I=[y_0,1]$, and
$$\mathcal E=\{\zeta\in C^\infty(I):\ \zeta^{(j)}(y_0)=0\text{ for all }j\ge0\}.$$
$\mathcal E$ is a tame space (it is a tame direct summand of $C^\infty$ of a torus: extend by $0$ to the left of $y_0$ and by a Seeley extension with cut-off to the right of $1$; the projection back subtracts from $f$ the Seeley extension of $f|_{[y_0-1,y_0]}$ and restricts to $I$; compare [Ham82, II.1.3.8]).
For $\zeta\in\mathcal E$ let $O\zeta$ be the odd function on $[-1,1]$ equal to $\zeta$ on $I$ and to $0$ on $[0,y_0]$; it is $C^\infty$.

Let $H_1\in\mathcal N\cap C^\infty$ and $p_1=p_{H_1}$. For $\zeta$ small in $C^0$ put
$$p_\zeta=\big(p_1^{d-1}+O\zeta\big)^{\frac1{d-1}},\qquad H_\zeta(y)=H_1(y)-y\int_0^y\frac{p_\zeta(t)-p_1(t)}{t^2}\,dt .\tag{2.1}$$
The integrand vanishes for $|t|\le y_0$. We write $K_\zeta=K_{H_\zeta}$; $K_0=K_{H_1}$.

**Lemma 2.1.** (i) $H_\zeta=H_1$ on $[-y_0,y_0]$, $p_{H_\zeta}=p_\zeta$, and $\zeta\mapsto H_\zeta\in C^\infty[-1,1]$ is smooth tame near $0$. (ii) $P_{K_\zeta}\equiv P_{K_0}$, and $M_{K_\zeta}(u)=M_{K_0}(u)$ for $u\perp e$.
(iii) The derivative of $\zeta\mapsto H_\zeta$ in the direction $\eta\in\mathcal E$ is
$$G_\eta(\pm y)=\mp\,y\int_{y_0}^y\frac{\eta(t)}{(d-1)\,p_\zeta(\pm t)^{d-2}\,t^2}\,dt\quad(y\in I),\qquad G_\eta=0\text{ on }[-y_0,y_0].$$
*Proof.* (i) $p_H=H-yH'=-y^2(H/y)'$, so (2.1) gives $p_{H_\zeta}=p_\zeta$ for $y\neq0$; the rest is (T1), (T2). (ii) $p_\zeta^{d-1}-p_1^{d-1}=O\zeta$ is odd: Lemma 1.2; for $u\perp e$ use also $M=P$ there, by the last line of its proof. (iii) Differentiate (2.1). ∎

**Condition (C).** There is $x_0\in(\frac18,1)$ with $y_+^{H_1}(x_0,\tau_{H_1}(x_0))=y_-^{H_1}(x_0,\tau_{H_1}(x_0))=y_0$.

Write $y_\pm^\zeta(x)=y_\pm^{H_\zeta}(x,\tau_{H_\zeta}(x))$, $\tau_\zeta=\tau_{H_\zeta}$. If $\mathcal N$ is small, these are increasing diffeomorphisms of $[\frac18,1]$ onto their images (Lemma 1.4(vi)).

**Lemma 2.2.** Assume (C), $\mathcal N$ small. For $\zeta\in\mathcal E$ small in $C^{r}$ ($r$ a fixed integer): $M_{K_\zeta}(u)=M_{K_0}(u)$ for all $u$ with $1-\langle u,e\rangle^2\le x_0$; and $\tau_\zeta=\tau_0$, $y^\zeta_\pm=y^0_\pm$ on $[\frac18,x_0]$.
*Proof.* We may take $s=\langle u,e\rangle\ge0$. Let $x=1-s^2$.
*Case $\frac18\le x\le x_0$.* By (C) and monotonicity $[-y_-^0(x),y_+^0(x)]\subset[-y_0,y_0]$, where $H_\zeta=H_1$. So $N_{H_\zeta}(x,\tau_0(x),\cdot)$ is positive on $(-y_-^0,y_+^0)$ and vanishes at its ends; by Lemma 1.4(ii) for $H_\zeta$ this is its whole positivity set. Therefore
$D_{H_\zeta}(x,\tau_0(x))=D_{H_1}(x,\tau_0(x))=0$, so $\tau_\zeta(x)=\tau_0(x)$, and $M_{K_\zeta}(u)=A_{H_\zeta}(x,\tau_0(x))=A_{H_1}(x,\tau_0(x))=M_{K_0}(u)$.
*Case $0\le x<\frac18$.* Let $\Pi=u^\perp+tu$ realize $M_{K_0}(u)$, and let $\varepsilon_1$ be such that $|\nabla h_{K_0}(v)-v|\le\varepsilon_1$ on $S^{d-1}$ and $(1-\varepsilon_1)B\subset K_0\subset(1+\varepsilon_1)B$ ($\nabla$ of the 1-homogeneous extension; $\varepsilon_1$ is as small as we like if $\mathcal N$ is
small). Comparing volumes, $(1-\varepsilon_1)^2\le(1+\varepsilon_1)^2-t^2$, so $|t|\le2\sqrt{\varepsilon_1}$. If $z=\nabla h_{K_0}(v)\in\partial K_0\cap\Pi$, then $|\langle v,u\rangle|\le|t|+\varepsilon_1$, hence $|\langle v,e\rangle|\le|\langle v,u\rangle|+\sqrt{1-s^2}\le2\sqrt{\varepsilon_1}+\varepsilon_1+\frac1{\sqrt8}<\frac12<y_0$. In the open
zone $|\langle v,e\rangle|<y_0$ the support functions of $K_\zeta$ and $K_0$ coincide, so a neighbourhood of $\partial K_0\cap\Pi$ in $\partial K_0$ is contained in $\partial K_\zeta$. Consider $\Pi'=u^\perp+t'u$, $t'$ close to $t$. The relative boundary of $K_0\cap\Pi'$ is contained in $\partial K_\zeta$, hence
$K_0\cap\Pi'\subset K_\zeta\cap\Pi'$, and equality holds: a point of $K_\zeta\cap\Pi'$ outside $K_0\cap\Pi'$ would put a relative boundary point of $K_0\cap\Pi'$ into the relative interior of $K_\zeta\cap\Pi'$, which lies in the interior of $K_\zeta$. So $t'\mapsto\mathrm{vol}_{d-1}(K_\zeta\cap(u^\perp+t'u))$ equals the
function of $K_0$ near $t$ and has a local maximum at $t$; its $(d-1)$-th root is concave, so the maximum is global. ∎

Let $\mathcal F=\{f\in C^\infty[x_0,1]:f\text{ flat at }x_0,\ f(1)=0\}$ (a tame space, as $\mathcal E$), and
$$\mathcal M(\zeta)(x)=A_{H_\zeta}(x,\tau_\zeta(x))-A_{H_1}(x,\tau_0(x)),\qquad x\in[x_0,1].$$
By Lemma 1.4(iv) and Lemma 2.2, $M_{K_\zeta}\equiv M_{K_0}$ on $S^{d-1}$ if and only if $\mathcal M(\zeta)=0$ (for $\langle u,e\rangle<0$ use $M_K(-u)=M_K(u)$).

**Lemma 2.3.** Assume (C). There is an open neighbourhood $U$ of $0$ in $\mathcal E$ such that $H_\zeta\in\mathcal N$ and the conclusions of Lemma 2.2 hold for $\zeta\in U$, $\mathcal M:U\to\mathcal F$ is smooth tame and
$$D\mathcal M(\zeta)\eta\,(x)=2m\kappa\,x^{\frac{3-d}2}\int_{-y_-^\zeta(x)}^{y_+^\zeta(x)}N_{H_\zeta}(x,\tau_\zeta(x),y)^{m-1}\,p_{H_\zeta}q_{H_\zeta}G_\eta\,dy .$$
*Proof.* $\mathcal M(\zeta)$ is the restriction of a function that is smooth on $[\frac18,1]$ and vanishes on $[\frac18,x_0]$ (Lemma 2.2), so it is flat at $x_0$; it vanishes at $x=1$ by Lemma 2.1(ii). Smooth tameness: Lemmas 1.4(v), 2.1(i) and (T2). The derivative: chain rule, Lemma 1.5, and
$\partial_\tau A_{H_\zeta}(x,\tau_\zeta(x))=0$ by (1.5). ∎

## 3. The linearized equation

For $\alpha>0$ and $f\in\mathcal E$ let $I^\alpha f(y)=\frac1{\Gamma(\alpha)}\int_{y_0}^y(y-t)^{\alpha-1}f(t)dt$. On $\mathcal E$ we have $(I^\alpha f)'=I^\alpha(f')$, $I^\alpha I^\beta=I^{\alpha+\beta}$, $\|I^\alpha f\|_k\le C\|f\|_k$, and $I^\alpha$ is a bijection of $\mathcal E$ with the tame
inverse $D^\alpha=\partial^nI^{n-\alpha}$, $n=\lceil\alpha\rceil$.

**Lemma 3.1.** Let $\alpha>0$, $J$ an interval, $\Lambda$ a compact parameter set (rectangle) and $k\in C^\infty(\Lambda\times J)$. There is $\varkappa=\varkappa[k]\in C^\infty(\Lambda\times J\times J)$, depending linearly and tamely on $k$, such that whenever $[y_0,Y]\subset J$, $\eta\in C^\infty[y_0,Y]$ is flat at $y_0$ and
$E=I^\alpha\eta$:
$$\frac1{\Gamma(\alpha)}\int_{y_0}^Yk(\lambda,t)(Y-t)^{\alpha-1}\eta(t)\,dt=k(\lambda,Y)E(Y)+\int_{y_0}^Y\varkappa(\lambda,Y,t)E(t)\,dt .$$
($\varkappa$ does not depend on $y_0$.) At the diagonal $\varkappa(\lambda,Y,Y)=-\alpha\,\partial_tk(\lambda,Y)$.
*Proof.* Put $\tilde k(u)=u^{-1}(k(\lambda,Y-u)-k(\lambda,Y))=-\int_0^1\partial_tk(\lambda,Y-\theta u)d\theta$, smooth in $(\lambda,Y,u)$. Inserting $E=I^\alpha\eta$ and exchanging integrals, the identity holds for all $\eta$ if $\hat\varkappa(u):=\varkappa(\lambda,Y,Y-u)$ satisfies, for $0\le u\le Y-y_0$,
$\int_0^u\hat\varkappa(v)(u-v)^{\alpha-1}dv=u^{\alpha}\tilde k(u)$, that is, $I_0^\alpha\hat\varkappa=\Gamma(\alpha)^{-1}u^\alpha\tilde k$, where $I_0^\alpha$ is the fractional integral with base point $0$. Let $n=\lceil\alpha\rceil$. If $\alpha\notin\mathbb N$,
$$I_0^{n-\alpha}[u^\alpha\tilde k](u)=u^nk^\sharp(u),\qquad k^\sharp(u)=\tfrac1{\Gamma(n-\alpha)}\int_0^1(1-\theta)^{n-\alpha-1}\theta^\alpha\tilde k(\theta u)d\theta,$$
and we set $\hat\varkappa=\Gamma(\alpha)^{-1}(u^nk^\sharp)^{(n)}$ (if $\alpha=n$, $k^\sharp=\tilde k$). This is $C^\infty$, also for $u<0$ (the formula makes sense there), linear and tame in $k$. Since the derivatives of $u^nk^\sharp$ of order $<n$ vanish at $0$, $I_0^n\hat\varkappa=\Gamma(\alpha)^{-1}u^nk^\sharp=
\Gamma(\alpha)^{-1}I_0^{n-\alpha}[u^\alpha\tilde k]$, and $I_0^{n-\alpha}$ is injective on continuous functions, so $I_0^\alpha\hat\varkappa=\Gamma(\alpha)^{-1}u^\alpha\tilde k$. For $u=0$: $\int_0^1(1-\theta)^{\alpha-1}\hat\varkappa(\theta u)d\theta=\tilde k(u)$ gives $\hat\varkappa(0)/\alpha=-\partial_tk(\lambda,Y)$. ∎

Now let $\zeta\in U$, $H=H_\zeta$, $y_\pm=y_\pm^\zeta(x)$, $N(x,y)=N_H(x,\tau_\zeta(x),y)$, and define $Q_\pm(x,y)>0$ by $N(x,\pm y)=(y_\pm(x)-y)Q_\pm(x,y)$ (as in the proof of Lemma 1.4). Put
$$g_\pm(x,y)=Q_\pm(x,y)^{m-1}\,(p_Hq_H)(\pm y)\,y,\qquad k_\pm(x,t)=\frac{\Gamma(m+1)}{(d-1)\,p_H(\pm t)^{d-2}t^2}\int_0^1(1-\theta)^{m-1}g_\pm\big(x,t+\theta(y_\pm(x)-t)\big)d\theta .$$
These are smooth and positive for $x\in[\frac18,1]$, $t\in J:=[\frac38,1]$ (the points $t+\theta(y_\pm-t)$ stay in $[\frac14,1]$, where $Q_\pm>0$ on both sides of $y_\pm$ by Lemma 1.4(ii)), and, as $Q_\pm(x,y_\pm)=|\partial_yN(x,\pm y_\pm)|$,
$$k_\pm(x,y_\pm(x))=\frac{\Gamma(m)}{d-1}\cdot\frac{|\partial_yN(x,\pm y_\pm)|^{m-1}\,q_H(\pm y_\pm)}{y_\pm\,p_H(\pm y_\pm)^{d-3}} .\tag{3.1}$$
For $z\in[\frac25,1]$ let $x=x(z)=y_-^{-1}(z)$, $T(z)=T_\zeta(z)=y_+(x(z))$ (both lie in $J$ if $\mathcal N$ is small), and with $\varkappa_\pm(x,t)=\varkappa[k_\pm](x,y_\pm(x),t)$ from Lemma 3.1 with $\alpha=m+1$, $\Lambda=[\frac18,1]$:
$$\nu(z)=\frac{k_-(x,z)}{k_+(x,T(z))},\qquad L_1(z,t)=-\frac{\varkappa_+(x,t)}{k_+(x,T(z))},\qquad L_2(z,t)=\frac{\varkappa_-(x,t)}{k_+(x,T(z))}\qquad(x=x(z)).\tag{3.2}$$

**Lemma 3.2.** Let $\zeta\in U$, $\eta\in\mathcal E$, $E=I^{m+1}\eta$, $f\in\mathcal F$. Then $D\mathcal M(\zeta)\eta=f$ if and only if for all $z\in I$
$$E(T(z))=\nu(z)E(z)+\int_{y_0}^{T(z)}L_1(z,t)E(t)dt+\int_{y_0}^{z}L_2(z,t)E(t)dt+\tilde f(z),\qquad \tilde f(z)=-\frac{f(x)\,x^{\frac{d-3}2}}{2m\kappa\,k_+(x,T(z))}.\tag{3.3}$$
Moreover $T(y_0)=y_0$, $T(1)=1$, $\nu(1)=1$, $(L_1+L_2)(1,t)=0$ for $t\in I$; $T$ and $T_0$ have the same Taylor series at $y_0$, and $\nu(y_0)=\nu_0(y_0)$. The map $\zeta\mapsto(T_\zeta,\nu_\zeta,L_{1,\zeta},L_{2,\zeta})$ is smooth tame.
*Proof.* In Lemma 2.3 split the integral at $y=\pm y_0$ and insert $G_\eta$: the part $y>0$ is
$$-\int_{y_0}^{y_+}(y_+-y)^{m-1}g_+(x,y)\int_{y_0}^y\frac{\eta(t)\,dt}{(d-1)p_H(t)^{d-2}t^2}\,dy=-\frac1{\Gamma(m+1)}\int_{y_0}^{y_+}k_+(x,t)(y_+-t)^m\eta(t)\,dt,$$
and the part $y<0$ is $+\frac1{\Gamma(m+1)}\int_{y_0}^{y_-}k_-(x,t)(y_--t)^m\eta(t)dt$. By Lemma 3.1,
$$\frac{D\mathcal M(\zeta)\eta(x)}{2m\kappa x^{(3-d)/2}}=-k_+(x,y_+)E(y_+)-\int_{y_0}^{y_+}\varkappa_+(x,t)E\,dt+k_-(x,y_-)E(y_-)+\int_{y_0}^{y_-}\varkappa_-(x,t)E\,dt .\tag{3.4}$$
Dividing by $k_+$ gives (3.3); $x$ runs through $[x_0,1]$ when $z$ runs through $I$ (Lemma 2.2). $T(1)=1$ by Lemma 1.4(ii), $T(y_0)=y_0$ by (C) and Lemma 2.2. The left side of (3.4) vanishes at $x=1$ for every $\eta\in\mathcal E$, that is, for every $E\in\mathcal E$ (Lemma 2.1(ii)). Taking $E$ with support in $(y_0,1)$ we
get $(\varkappa_+-\varkappa_-)(1,\cdot)=0$ on $I$, and then $k_+(1,1)=k_-(1,1)$. For $x\le x_0$ all objects coincide with those of $\zeta=0$, and they are smooth in $x\in[\frac18,1]$; this gives the statement on Taylor series. Tameness: Lemmas 1.4(v), 2.1(i), 3.1 and (T1)–(T3). ∎

*Remark.* The argument at $x=1$ does not use (C): for every $H_1\in\mathcal N\cap C^\infty$ and every $y_0\in(\frac12,1)$ the functions (3.2) belonging to $H_1$ satisfy $\nu(1)=1$ and $(L_1+L_2)(1,t)=0$ for $t\in[y_0,1]$, because
the derivative of $A_{H_\zeta}(1,\cdot)$ in every direction $\eta$ is zero.

## 4. A linear functional equation

Let $I=[y_0,1]$. We consider quadruples $\mathfrak p=(T,\nu,L_1,L_2)$, $T,\nu\in C^\infty(I)$, $L_i\in C^\infty(I\times I)$, with
* (A1) $T(y_0)=y_0$, $T(1)=1$, $T(z)>z$ on $(y_0,1)$, $T'>0$, $T'(y_0)=1$, $T''(y_0)>0$, $T'(1)<1$;
* (A2) $\nu>0$, $\nu(y_0)>1$, $\nu(1)=1$;
* (A3) $(L_1+L_2)(1,t)=0$ for $t\in I$;
* (A4) $Q(z)<1$ for $z\in[y_0,1)$, where
$$Q(z)=\frac1{\nu(z)}\Big[\Big(\frac{1-T(z)}{1-z}\Big)^{1/2}+(1-z)^{-1/2}\int_I|L(z,t)|(1-t)^{1/2}dt\Big],\qquad L(z,t)=L_1(z,t)1_{t<T(z)}+L_2(z,t)1_{t<z}.$$
Write $\mathbf LE(z)=\int_IL(z,t)E(t)dt$ and $[\mathfrak p]_k=1+\|T\|_k+\|\nu\|_k+\|L_1\|_k+\|L_2\|_k$.

**Proposition 4.1.** Let $\mathfrak p_0$ satisfy (A1)–(A4). There is $\delta>0$ such that for the set $\mathfrak P_\delta$ of all quadruples $\mathfrak p$ with $\|\mathfrak p-\mathfrak p_0\|_{C^3}<\delta$, $T(y_0)=y_0$, $T'(y_0)=1$, $T(1)=1$, $\nu(1)=1$ and (A3), the following holds.
(a) For $\mathfrak p\in\mathfrak P_\delta$, $c\in\mathbb R$ and $f\in C^\infty(I)$ with $f(1)=0$ there is exactly one $E\in C^\infty(I)$ with
$$E\circ T=\nu E+\mathbf LE+f\ \text{ on }I,\qquad E(1)=c .\tag{4.1}$$
(b) If $f$ is flat at $y_0$, then $E$ is flat at $y_0$.
(c) For every $k\ge1$ there is $C_k$, independent of $\mathfrak p\in\mathfrak P_\delta$, with $\|E\|_k\le C_k\big(\|f\|_k+[\mathfrak p]_{k+1}(|c|+\|f\|_1)\big)$.

*Proof.* *Step 0: uniformity.* By (A1) $T_0(z)-z=(z-y_0)^2(1-z)g_0(z)$ with $g_0$ continuous and positive on $I$. If $\mathfrak p\in\mathfrak P_\delta$, then $T-T_0$ vanishes to second order at $y_0$ and vanishes at $1$, so $T-T_0=(z-y_0)^2(1-z)g$ with $\|g\|_0\le C\|T-T_0\|_{C^3}$. Hence for
$\delta$ small
$$T(z)-z\ge c_1(z-y_0)^2(1-z)\quad(z\in I),\tag{4.2}$$
with $c_1>0$ independent of $\mathfrak p$. Next, by (A3) $|(L_1+L_2)(z,t)|\le(1-z)\|L_1+L_2\|_1$, and $L=L_1+L_2$ for $t<z$, $L=L_1$ for $z<t<T(z)$; so
$$(1-z)^{-1/2}\int_I|L(z,t)|(1-t)^{1/2}dt\le C(1-z)^{1/2}+C\,(T(z)-z)\le C'(1-z)^{1/2}.\tag{4.3}$$
So $Q$ extends continuously to $z=1$ with $Q(1)=T'(1)^{1/2}$, and $\max_IQ_0<1$. The same estimate applied to differences shows $Q\to Q_0$ uniformly on $I$ as $\delta\to0$ (the term $|L_1+L_2|$ changes by at most $(1-z)\|(L_1+L_2)-(L_1^0+L_2^0)\|_1$, and the domain and the density in $\int_z^{T(z)}|L_1|$ change by
$O(\delta(1-z))$). Fix $\delta$ with $Q\le\theta<1$ on $I$ for all $\mathfrak p\in\mathfrak P_\delta$, and with $\nu\ge c_2>0$, $\nu(y_0)\ge1+c_2$, $0<T'$, $T'(1)\le1-c_2$.

*Step 1: existence, uniqueness, bound in $C^0$.* Let $\mathcal X=\{g\in C(I):\|g\|_*=\sup_{z<1}|g(z)|(1-z)^{-1/2}<\infty\}$, a Banach space. For $E=c+g$, (4.1) is equivalent to
$$g=\nu^{-1}(g\circ T-\mathbf Lg-F),\qquad F=f+c(\nu-1)+c\,\mathbf L1,\qquad g(1)=0 .$$
$F$ is smooth and $F(1)=0$ by (A2), (A3). By the definition of $Q$ the map $g\mapsto\nu^{-1}(g\circ T-\mathbf Lg-F)$ is a contraction of $\mathcal X$ with constant $\theta$. So there is a unique solution in $\mathcal X$, and $\|g\|_*\le(1-\theta)^{-1}\sup|F|\nu^{-1}(1-z)^{-1/2}\le C(\|f\|_1+|c|)$. A $C^1$ solution $E$ of
(4.1) has $E-c\in\mathcal X$, so uniqueness holds in $C^1$, and
$$\|E\|_0\le C(|c|+\|f\|_1).\tag{4.4}$$

*Step 2: products along orbits.* Let $w\in C(I)$, $w\ge0$, and $\bar\theta<1$, $r>0$ be such that $w\le\bar\theta$ on $V_0=[y_0,y_0+r]$ and on $V_1=[1-r,1]$. By (4.2) an orbit $z,Tz,T^2z,\dots$ (increasing) spends at most $n(r)$ steps outside $V_0\cup V_1$. So
$$\prod_{i<n}w(T^iz)\le C\bar\theta^{\,n}\quad(z\in I,\ n\ge0),\qquad C=(\max(1,\max w)/\bar\theta)^{n(r)} .\tag{4.5}$$
Consequently $v=w\cdot v\circ T+R$ has for $R\in C(I)$ exactly one solution $v\in C(I)$, and $\|v\|_0\le C(1-\bar\theta)^{-1}\|R\|_0$. We use this for $w_k=(T')^k/\nu$, $k\ge1$: $w_k(y_0)=1/\nu(y_0)<1$ and $w_k(1)=T'(1)^k<1$; for fixed $k$ the numbers $r,\bar\theta,C$ can be chosen for all $\mathfrak p\in\mathfrak P_\delta$ simultaneously.

*Step 3: smoothness.* Put $w_0=1/\nu$, $R_0=-\nu^{-1}(\mathbf LE+f)$, $R_{k+1}=R_k'+w_k'\cdot E^{(k)}\circ T$. We show by induction on $k\ge0$: $E\in C^k$ and $E^{(k)}=w_k\,E^{(k)}\circ T+R_k$. For $k=0$ this is (4.1). Suppose it holds for $k$. The function $R_k$ contains only derivatives of $E$ of order $\le k-1$ (the $j$-th derivative of $\mathbf LE$ contains $E,\dots,E^{(j-1)}$
at $z$ and $T(z)$, and integrals of $E$) and one integral expression, so $R_k\in C^1$. Let $u=E^{(k)}$, $u_0\equiv u(1)$ and $u_{n+1}=w_ku_n\circ T+R_k\in C^1$. Then $u_n(1)=u(1)$ and $(u_n-u)(z)=\prod_{i<n}w_k(T^iz)\cdot(u_0-u)(T^nz)$. This tends to $0$ uniformly: for $k\ge1$ by (4.5); for $k=0$ the products are bounded (near $1$ we have $|\nu-1|\le C(1-z)$ and
$1-T^iz$ decays geometrically), $(u_0-u)(T^nz)$ is small when $T^nz$ is close to $1$, and if $T^nz<1-r'$ then all but $n(r')$ of the first $n$ steps were in $V_0$, where $1/\nu\le\bar\theta<1$. Differentiating, $u_{n+1}'=w_{k+1}u_n'\circ T+w_k'u_n\circ T+R_k'$, where the last two terms converge uniformly; by Step 2 for $w_{k+1}$, $u_n'$ converges uniformly. So $u\in C^1$ and
$u'=w_{k+1}u'\circ T+R_{k+1}$.

*Step 4: estimates.* By Step 2, $\|E^{(k)}\|_0\le C_k\|R_k\|_0$ for $k\ge1$. By Leibniz' rule and the formula of Faà di Bruno, $R_k$, which is the $k$-th derivative of $\nu^{-1}(E\circ T-\mathbf LE-f)$ without the term $w_kE^{(k)}\circ T$, is the sum of $-(\nu^{-1}f)^{(k)}$, of terms
$\mathrm{const}\cdot(\nu^{-1})^{(i)}\,E^{(l)}\circ T\,\prod_{j=1}^lT^{(i_j)}$ with $l\le k-1$, $i_j\ge1$, $i+\sum(i_j-1)=k-l$, and of the analogous terms from $\mathbf LE$, which contain fewer derivatives. Since $\|\mathfrak p\|_{C^3}$ is bounded, the interpolation inequalities
[Ham82, II.2.2.1–2.2.2] bound the coefficient of $E^{(l)}\circ T$ by $C[\mathfrak p]_{k-l+1}$, and then $\|E\|_l[\mathfrak p]_{k-l+1}\le C(\|E\|_{k-1}+[\mathfrak p]_{k+1}\|E\|_0)$, as $(l,k-l+1)$ lies on the segment between $(k-1,2)$ and $(0,k+1)$. So $\|E\|_k\le C_k(\|f\|_k+[\mathfrak p]_{k}\|f\|_0+\|E\|_{k-1}+[\mathfrak p]_{k+1}\|E\|_0)$, and induction on $k$ together with (4.4) gives (c).

*Step 5: (b).* At $z=y_0$, (4.1) reads $E(y_0)=\nu(y_0)E(y_0)$, so $E(y_0)=0$. If $E^{(j)}(y_0)=0$ for $j<k$, differentiate (4.1) $k$ times at $y_0$: since $(\mathbf LE)^{(k)}(y_0)$ is a combination of $E^{(j)}(y_0)$, $j<k$, we get $T'(y_0)^kE^{(k)}(y_0)=\nu(y_0)E^{(k)}(y_0)$, and $T'(y_0)=1\ne\nu(y_0)$. ∎

## 5. The body $K_1$

For an even function $A$ on $[-1,1]$ and $0<z\le1$ let $\bar A(z)=\int_{-z}^zA(y)(z^2-y^2)^{m-1}dy\big/\int_{-z}^z(z^2-y^2)^{m-1}dy$. If $A=y^{2j}$ then $\bar A=c_jz^{2j}$ with
$c_j=\prod_{i<j}\frac{2i+1}{2i+d-1}\in(0,1)$ for $j\ge1$.

**Lemma 5.1 (first order).** Let $a$ be an odd polynomial, $A=a'$, $H=1+\varepsilon a$, and let $T_\varepsilon,\nu_\varepsilon$ be the functions of section 3 for $H$ (and $\zeta=0$), on $[\frac25,1]$. Then in $C^\infty[\frac25,1]$
$$T_\varepsilon(z)=z+\varepsilon X_0(z)+O(\varepsilon^2),\quad X_0=-2(1-z^2)(A-\bar A);\tag{5.1}$$
$$\nu_\varepsilon(z)=1+\varepsilon n_0(z)+O(\varepsilon^2),\quad n_0=-2(1-z^2)\Big(mA'+\frac{A-\bar A}z\Big).\tag{5.2}$$
*Proof.* All objects depend smoothly on $\varepsilon$, so only the first-order terms have to be computed; $O(\varepsilon^2)$ is suppressed. Here $p=1+\varepsilon(a-ya')$, $q=1+\varepsilon(a-ya'+(1-y^2)a'')$, $X=y+\varepsilon(ya+(1-y^2)a')$.
*$\tau_H$.* By Lemma 1.5 for $H=1$, $\partial_\varepsilon A_{1+\varepsilon a}(x,\tau)|_{\varepsilon=0}=2m\kappa x^{\frac{3-d}2}\int(N_1)_+^{m-1}a\,dy$. By (1.2), to first order in $\tau$, $N_1$ is $x-y^2$ translated by $(1-x)\tau$; so the $\tau$-derivative at $0$ is $2m\kappa x^{\frac{3-d}2}(1-x)\int(x-y^2)_+^{m-1}a'dy$. Comparing with (1.5),
$\partial_\varepsilon D_{1+\varepsilon a}(x,0)=-x\int(x-y^2)_+^{m-1}a'dy$ (first for $x<1$, then by continuity for $x=1$), while $\partial_\tau D_1(x,0)=x\int(x-y^2)_+^{m-1}dy$ by (1.4). Hence $\tau_H(x)=\varepsilon\tau_1(x)$, $\tau_1(x)=\bar A(\sqrt x)$.
*$T$.* With $z=\sqrt x$ and $\tau=\varepsilon\tau_1$: $N_H=x-y^2+2\varepsilon S(x,y)$, $S=x(1-y^2)(a-ya')+(1-x)y(\tau_1-ya-(1-y^2)a')$, which is odd in $y$, and $S(x,z)=z(1-x)(\tau_1-A(z))$. So $y_\pm(x)=z\pm\varepsilon(1-z^2)(\bar A-A)(z)$, which gives (5.1).
*$\nu$.* By (1.6), $|\partial_yN(x,y)|=2q\,[xyp+(1-x)(X-\tau)]$ for $y>0$. At $y=y_+$ the bracket is
$z+\varepsilon\{(1-x)(\tau_1-A)+xz(a-zA)+(1-x)(za+(1-x)A-\tau_1)\}=z(1+\varepsilon(a-zA))$ (all functions at $z$). So with (3.1), $\log k_+(x,y_+)=\mathrm{const}(x)+\varepsilon\varsigma(z)$ where
$$\varsigma=(m-1)\big[2(a-zA)+(1-z^2)A'\big]+\big[(a-zA)+(1-z^2)A'\big]-\frac{(1-z^2)(\bar A-A)}z-(d-3)(a-zA)=(1-z^2)\Big[mA'+\frac{A-\bar A}z\Big],$$
because $2(m-1)+1-(d-3)=0$. Replacing $a$ by $-a$ exchanges the roles of $\pm$ (reflection $y\to-y$), so $\log k_-(x,y_-)=\mathrm{const}(x)-\varepsilon\varsigma(z)$, and $\nu=k_-/k_+=1-2\varepsilon\varsigma$ (replacing the argument $\sqrt x$ by $y_-(x)$ changes only the $O(\varepsilon^2)$ term). ∎

*Profiles.* Let $\delta_*(w)=w(w-1)^2(w-\tfrac45)$ if $d=3$ and $\delta_*(w)=w^2(w-1)^2$ if $d\ge5$. Write $\delta_*=\sum_{j=1}^4\delta_jw^j$, $\beta_*=\sum\frac{\delta_j}{1-c_j}w^j$, $\bar\beta_*=\sum\frac{c_j\delta_j}{1-c_j}w^j$, so $\beta_*-\bar\beta_*=\delta_*$ and the mean of $\beta_*(y^2/s^2)$ is $\bar\beta_*(z^2/s^2)$ for every
$s>0$. There is $c_*>0$ with $\delta_*(w)\ge c_*(w-1)^2$ for $w\ge1$. The number that matters is $\sigma_d:=\bar\beta_*'(1)$ $(=\beta_*'(1)$, as $\delta_*'(1)=0)$:
$$\sigma_3=\frac{184}{25575}>0,\qquad \sigma_d=\frac{6D(D-3)(D+1)(D+2)(D+5)}{(D-1)(D+3)(D+7)(D^2+7D+15)(D^2+6D+15)}>0\ \ (D=d-1,\ d\ge5).\tag{5.3}$$
*Proof of (5.3).* With $\rho_j=\frac{c_j}{1-c_j}$: $d=3$: $c_j=\frac12,\frac38,\frac5{16},\frac{35}{128}$, $\rho_j=1,\frac35,\frac5{11},\frac{35}{93}$, $\delta_j=-\frac45,\frac{13}5,-\frac{14}5,1$, and $\sum j\delta_j\rho_j=-\frac45+\frac{78}{25}-\frac{42}{11}+\frac{140}{93}=\frac{184}{25575}$.
$d\ge5$: $\sigma_d=2(\rho_2-3\rho_3+2\rho_4)$, $\rho_2=\frac3{(D-1)(D+3)}$, $\rho_3=\frac{15}{(D-1)(D^2+7D+15)}$, $\rho_4=\frac{105}{(D-1)(D+7)(D^2+6D+15)}$; adding the fractions gives (5.3), since the numerator is $D^5+5D^4-7D^3-41D^2-30D=D(D-3)(D+1)(D+2)(D+5)$. ∎
(For $d=4$, $\bar\beta_*'=\delta_*/(2w)$ for every profile, so $\sigma=0$ always, and the construction gives nothing.)

**Proposition 5.2.** Let $d\ge3$, $d\ne4$. There are $y_0\in(\frac12,1)$ and $\varepsilon_0>0$ and, for $0<\varepsilon<\varepsilon_0$, odd polynomials $a_\varepsilon$ of degree $9$, with coefficients bounded in $\varepsilon$, such that $H_1=1+\varepsilon a_\varepsilon\in\mathcal N$, (C) holds, the quadruple (3.2) of $H_1$ (with $\zeta=0$) satisfies (A1)–(A4) on
$I=[y_0,1]$, and $a_\varepsilon'$ is not constant on $[0,y_0]$.
*Proof.* For $s\in[\frac12,1]$ (later $s=y_0$) and small $\mu,\lambda$ let
$$A(y)=-\beta_*\Big(\frac{y^2}{s^2(1+\mu)}\Big)-\lambda y^2,\qquad a(y)=\int_0^yA,\qquad H_1=1+\varepsilon a .$$
All objects of section 3 depend smoothly on $(\varepsilon,\mu,\lambda,s)$ and on $z,t\in[\frac25,1]$ ($\varkappa$ does not depend on the base point). For $\varepsilon=0$ the right and the left side coincide: $T=\mathrm{id}$, $\nu=1$, $L_1+L_2=0$. So
$$T=z+\varepsilon X(z),\quad\nu=1+\varepsilon n(z),\quad L_1+L_2=\varepsilon\,\ell(z,t),$$
with $X,n,\ell$ smooth in all variables and parameters, $\varepsilon=0$ included, and for every $\varepsilon$ (by the Remark after Lemma 3.2, and by continuity for $\varepsilon=0$)
$$X(1)=0,\qquad n(1)=0,\qquad \ell(1,t)=0\ (t>\tfrac12).\tag{5.4}$$
For $\varepsilon=0$, by Lemma 5.1 and $A-\bar A=-\delta_*(\frac{z^2}{s^2(1+\mu)})-\lambda(1-c_1)z^2$,
$$X=2(1-z^2)\Big[\delta_*\Big(\frac{z^2}{s^2(1+\mu)}\Big)+\lambda(1-c_1)z^2\Big],\qquad n=2(1-z^2)\Big[-mA'(z)+\frac{\bar A-A}z\Big].\tag{5.5}$$

*Constants and the choice of $y_0$.* Let $C_1$ be a bound for $|L_1|$ at $\varepsilon=0$ on $[\frac12,1]^2$ and $C_2$ a bound for $|\partial_z\ell|$ on $[\frac12,1]^2$ at $\varepsilon=\mu=\lambda=0$, for all $s\in[\frac12,1]$. $C_1,C_2,c_*,\sigma_d$ depend only on $d$. Let $\varepsilon=\mu=\lambda=0$, $s=y_0$, $h=1-y_0$. For $z\in I$ we have $w=z^2/y_0^2\in[1,y_0^{-2}]$. If $h$ is small, then
$\beta_*'(w)\ge\frac12\sigma_d$ there, so $-A'(z)=\frac{2z}{y_0^2}\beta_*'(w)\ge\frac{z}{y_0^2}\sigma_d$, and since $\delta_*(w)\ge0$ and $(1+z)z\ge y_0^2$,
$$n(z)\ge2m\sigma_d(1-z),\qquad \hat X(z):=\frac{X(z)}{1-z}\ge2\delta_*(w)\ge2c_*(w-1)^2\ge2c_*(z-y_0)^2\qquad(z\in I).\tag{5.6}$$
*Claim:* for $h$ small enough
$$n(z)+\tfrac14\hat X(z)>2C_2h^{3/2}(1-z)^{1/2}\qquad\text{for all }z\in I .\tag{5.7}$$
Put $1-z=\rho h$, $\rho\in[0,1]$. By (5.6) the left side is at least $2m\sigma_d\rho h+\frac{c_*}2(1-\rho)^2h^2$, the right side is $2C_2\rho^{1/2}h^2$. Choose $\rho_0\in(0,\frac12)$ with $2C_2\rho_0^{1/2}<\frac{c_*}8$. For $\rho\le\rho_0$ the second term suffices; for $\rho>\rho_0$ the first one does if $h<m\sigma_d\rho_0/C_2$. (For $\rho=0$ the left side is
positive and the right side is $0$.) Fix $y_0$ such that (5.6), (5.7) hold and $h\le\frac1{8C_1}$; put $s=y_0$ from now on.

*Exact double zero.* Solve for $(\mu,\lambda)$ the equations $X(y_0)=0$, $X'(y_0)=0$ (at parameter $\varepsilon$). At $\varepsilon=0$ they hold for $\mu=\lambda=0$, and by (5.5), as $\delta_*(1)=\delta_*'(1)=0$, at this point $\partial_\mu X(y_0)=0$, $\partial_\lambda X(y_0)=2(1-y_0^2)(1-c_1)y_0^2\neq0$,
$\partial_\mu X'(y_0)=-2(1-y_0^2)\delta_*''(1)\frac2{y_0}\neq0$. So the implicit function theorem gives smooth $\mu(\varepsilon),\lambda(\varepsilon)\to0$ such that for small $\varepsilon\geq0$ $X$ has a zero of order at least two at $y_0$. These parameters define $a_\varepsilon$. (C) holds with $x_0=y_-^{-1}(y_0)$, as $y_+(x_0)=T(y_0)=y_0$.

*(A1)–(A3).* As $\varepsilon\to0$, $X\to X|_{\varepsilon=0}$ in $C^3(I)$, and $X|_{\varepsilon=0}=(z-y_0)^2(1-z)g(z)$ with $g>0$ continuous on $I$, by (5.5) ($\delta_*(w)/(w-1)^2>0$ for $w\ge1$). As in Step 0 of section 4, for small $\varepsilon$, $X\ge c(z-y_0)^2(1-z)$ on $I$ with $c>0$, and $X''(y_0)>0$, $X'(1)<0$. So (A1) holds. $n(y_0)>0$ for small $\varepsilon$ by (5.6),
so $\nu(y_0)>1$; with (5.4) we have (A2), (A3).

*(A4).* $\frac{1-T(z)}{1-z}=1-\varepsilon\hat X(z)$, so its square root is $\le1-\frac\varepsilon2\hat X(z)$. By (5.4) $|\ell(z,t)|\le2C_2(1-z)$ for $\varepsilon$ small, and $|L_1|\le2C_1$; so
$$(1-z)^{-1/2}\int_I|L(z,t)|(1-t)^{1/2}dt\le2\varepsilon C_2(1-z)^{1/2}h^{3/2}+2C_1(T(z)-z)\le2\varepsilon C_2h^{3/2}(1-z)^{1/2}+\tfrac\varepsilon4\hat X(z),$$
because $T(z)-z=\varepsilon(1-z)\hat X(z)$ and $2C_1(1-z)\le2C_1h\le\frac14$. Hence $\nu(z)Q(z)\le1-\frac\varepsilon4\hat X+2\varepsilon C_2h^{3/2}(1-z)^{1/2}$, and $\nu(z)=1+\varepsilon n(z)$; so $Q<1$ as soon as $n+\frac14\hat X>2C_2h^{3/2}(1-z)^{1/2}$ on $I$. For $\varepsilon=0$ this is (5.7), a strict inequality between continuous functions on the compact interval $I$, and
$n,\hat X$ converge uniformly as $\varepsilon\to0$; so it holds for small $\varepsilon$.
Finally $a_\varepsilon'\to-\beta_*(y^2/y_0^2)$, which is not constant on $[0,y_0]$; and $\deg a_\varepsilon=9$. ∎

## 6. Proof of Theorem 1

Fix $H_1=1+\varepsilon a_\varepsilon$ from Proposition 5.2, with $\varepsilon$ so small that $h_{K_0}\in\mathcal W$, where $K_0=K_{H_1}$, and define
$$\Phi:U\to\mathcal F\times\mathbb R,\qquad\Phi(\zeta)=\big(\mathcal M(\zeta),\ (I^{m+1}\zeta)(1)\big).$$
$\Phi$ is smooth tame (Lemma 2.3; the second component is a continuous linear functional), $\Phi(0)=(0,0)$. Let $\mathfrak p_0=\mathfrak p_{\zeta=0}$ and $\delta$ as in Proposition 4.1. By Lemma 3.2, if $U$ is small then $\mathfrak p_\zeta=(T_\zeta,\nu_\zeta,L_{1,\zeta},L_{2,\zeta})\in\mathfrak P_\delta$ for $\zeta\in U$.

*Invertibility of the derivative.* Let $\zeta\in U$, $(f,c)\in\mathcal F\times\mathbb R$. By Lemma 3.2, $D\Phi(\zeta)\eta=(f,c)$ if and only if $E=I^{m+1}\eta$ satisfies (3.3) and $E(1)=c$. Here $\tilde f\in C^\infty(I)$ is flat at $y_0$ and $\tilde f(1)=0$. By Proposition 4.1 there is exactly one such $E\in C^\infty(I)$, and $E\in\mathcal E$. So $\eta=D^{m+1}E$ is the unique
solution; denote it $V(\zeta)(f,c)$.
*$V$ is tame:* by Proposition 4.1(c), the tameness of $\zeta\mapsto\mathfrak p_\zeta$ and of $(\zeta,f)\mapsto\tilde f$, and (T1).
*$V$ is continuous:* let $(\zeta_n,f_n,c_n)\to(\zeta,f,c)$. By Proposition 4.1(c) the solutions $E_n$ are bounded in every $C^k$, so every subsequence has a further subsequence that converges in $C^\infty(I)$; the limit solves the limit equation with $E(1)=c$ and is therefore $E$. So $E_n\to E$.
By [Ham82, II.3.1.1] (if the family of inverses of a smooth tame family of linear maps is continuous and tame, then it is smooth tame) $V$ is smooth tame. By the Nash–Moser theorem [Ham82, III.1.1.1] $\Phi$ is a bijection of a neighbourhood of $0$ in $\mathcal E$ onto a neighbourhood of $(0,0)$ in $\mathcal F\times\mathbb R$, with smooth tame inverse. Hence for $|c|<c_0$ there is
$\zeta_c\in U$ with
$$\mathcal M(\zeta_c)=0,\qquad(I^{m+1}\zeta_c)(1)=c,\qquad\zeta_c\to0\text{ in }C^\infty(I)\text{ as }c\to0 .$$
Put $K_1=K_0$, $K_2(c)=K_{\zeta_c}$, $0<|c|<c_0$. Then $P_{K_1}\equiv P_{K_2(c)}$ (Lemma 2.1(ii)), $M_{K_1}\equiv M_{K_2(c)}$ (Lemma 2.2 and the lines before Lemma 2.3), and $h_{K_2(c)}\to h_{K_1}$ in $C^\infty$. For different $c$ the $\zeta_c$ are different, hence so are the functions $p_{\zeta_c}$ and the bodies.

*No isometry maps $K_1$ onto $K_2=K_2(c)$.* Suppose $K_2=gK_1$. $K_2$ is not a ball: $H_{\zeta_c}=H_1=1+\varepsilon a_\varepsilon$ on $[-y_0,y_0]$, which is not of the form $\varrho+cy$ since $a_\varepsilon'$ is not constant. $K_2$ is a body of revolution about $\mathbb Re$ and about $g(\mathbb Re)$. If these lines were different, both would contain the centroid of $K_2$, and the rotations about the two axes would generate a group that acts transitively on
spheres around the centroid, so $K_2$ would be a ball. So $g(\mathbb Re)=\mathbb Re$, $g(x)=Rx+be$ with $Re=\pm e$, and therefore $H_{\zeta_c}(y)=H_1(\pm y)+by$ on $[-1,1]$. On $[-y_0,y_0]$ the left side is $H_1(y)$. With the sign $+$: $b=0$, so $H_{\zeta_c}=H_1$, $p_{\zeta_c}=p_1$, $\zeta_c=0$, a contradiction to $c\neq0$. With the sign $-$: $2\varepsilon a_\varepsilon(y)=by$ on
$[-y_0,y_0]$, so $a_\varepsilon'$ is constant on $[0,y_0]$, a contradiction. ∎

## 7. Proof of Theorem 2

Let $d=3$ ($m=\frac12$), $y_0\in(0,1)$, $w_0=y_0^2$, $A(y)=\beta_*(y^2/w_0)$ with $\delta_*=w(w-1)^2(w-\frac45)$, $a(y)=\int_0^yA$. For $b=b(y)$ odd, $b'=:B_1$ even, and $u$ with $\langle u,e\rangle=s$, $\varrho=\sqrt{1-s^2}$, the restriction of $\langle\cdot,e\rangle$ to $C_u$ is $\varrho\cos\alpha$, and $\partial_ua=sA$, $\partial_ub=sB_1$ on $C_u$. So
$$B(a,b)(u)=4s^2\int_0^\varrho\big(A(y)-\bar A(\varrho)\big)B_1(y)\frac{dy}{\sqrt{\varrho^2-y^2}} .$$
Look for $b(y)=\mathrm{sign}(y)\psi(y^2)$, $\psi\in\mathcal E_{w_0}:=\{\psi\in C^\infty[w_0,1]\text{ flat at }w_0\}$, $\psi=0$ on $[0,w_0]$. With $y^2=t$, $\varrho^2=r$, $\beta(t)=\beta_*(t/w_0)$, $\bar\beta(r)=\bar\beta_*(r/w_0)$, the condition $B(a,b)\equiv0$ becomes
$\int_{w_0}^r(\beta(t)-\bar\beta(r))\psi'(t)(r-t)^{-1/2}dt=0$ for $w_0<r\le1$. Put $\Psi=I^{1/2}\psi'$ (base point $w_0$) and $\Lambda=I^1\Psi$; $\psi\mapsto\Lambda=I^{1/2}\psi$ is a bijection of $\mathcal E_{w_0}$. By Lemma 3.1 with $\alpha=\frac12$, $k=\beta$, the condition is
$$\delta(r)\Psi(r)+\int_{w_0}^r\varkappa(r,t)\Psi(t)dt=0,\qquad\delta=\beta-\bar\beta=\delta_*(r/w_0),\qquad\varkappa(r,r)=-\tfrac12\beta'(r),$$
or, after an integration by parts, with $\gamma=\frac12\beta'$,
$$\delta(r)\Lambda'(r)=\gamma(r)\Lambda(r)+\int_{w_0}^r\partial_t\varkappa(r,t)\Lambda(t)\,dt\qquad(w_0<r\le1).\tag{7.1}$$
Here $\delta(r)>0$ for $r>w_0$, $\delta$ has a double zero at $w_0$, and $\gamma(w_0)=\frac{\sigma_3}{2w_0}>0$. Let $\mathsf e(r)=\exp(-\int_r^1\gamma/\delta)$ on $(w_0,1]$; $\mathsf e(r)\le\exp(-c/(r-w_0))$ near $w_0$, for some $c>0$. We have $(\delta\mathsf e)'=(\delta'+\gamma)\mathsf e\ge\frac{\gamma(w_0)}2\mathsf e$ near $w_0$, so $\int_{w_0}^r\mathsf e\le C\delta(r)\mathsf e(r)$ near $w_0$, and
then on $(w_0,1]$. Writing $\Lambda=\mathsf eg$, (7.1) becomes $g'(r)=\frac1{\delta(r)\mathsf e(r)}\int_{w_0}^r\partial_t\varkappa(r,t)\mathsf e(t)g(t)dt$, whose right side is at most $C\sup_{[w_0,r]}|g|$. So $g=1+\int_{w_0}^r(\dots)$ is a Volterra equation with a unique continuous solution $g$ on $[w_0,1]$, $g(w_0)=1$. The
function $\Lambda=\mathsf eg$ is $C^\infty$ on $(w_0,1]$ by (7.1), and by induction $|\Lambda^{(k)}|\le C_k\mathsf e(r)(r-w_0)^{-2k}$ near $w_0$. So $\Lambda\in\mathcal E_{w_0}$, $\Lambda\not\equiv0$, and $\psi=D^{1/2}\Lambda$ gives $b\in C^\infty$, odd, vanishing for $|y|\le y_0$, $b\not\equiv0$, with $B(a,b)\equiv0$. Since $A$ is not constant, $a\notin H_1$; $b\notin H_1$ because it vanishes near the
equator. ∎

*Remark (what this means for the earlier local theory).* With $\varphi=\frac12(b+a)$, $\chi=\frac12(b-a)$ we get $V_\varphi\equiv V_\chi$ and $\chi\ne\pm\varphi$ modulo $H_1$, where $V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{2\pi}(\int_{C_u}\partial_u\varphi)^2$. So uniqueness at second order, which holds for spherical polynomials (paper of N109), fails in $C^\infty$, even when one of the two
factors of $B$ is a polynomial. This explains the very small values of $\|B(a,b)\|$ found numerically for polynomials of degree up to $17$.

## 8. How the result bears on the problem, and what stays open

The sheet asks: do there exist, for odd $d\ge3$, convex bodies with $M_{K_1}\equiv M_{K_2}$, $P_{K_1}\equiv P_{K_2}$ that are not images of each other under an isometry? Theorem 1: yes, for every odd $d\ge3$, and arbitrarily close to the ball in $C^\infty$; this also answers the version "even in a small neighbourhood of the unit ball" of the survey [ANRY23, section 7, Problem 2].

Open: (1) the stronger version with equal central sections $A_{K_1}\equiv A_{K_2}$ in addition. For bodies of revolution this is a third equation; it is not addressed here. (2) Pairs with real-analytic boundaries ($K_1$ above is real-analytic, $K_2$ is not). (3) N110: a non-ball with both $M_K$ and $P_K$ constant; no body of revolution can do this, by the mirror argument of the N110 paper.

## 9. Numerical checks (not used in the proof)

* `code_A/first_order.py` ($d=3,5,6,7$; output `first_order.out`): Lemma 1.5 against finite differences (9 digits), (5.1) and (5.2) against symmetric differences in $\varepsilon$ (6–7 digits), the formula for $f_H$ in Lemma 1.2, and $\sigma_d$ in exact rational arithmetic.
* `code_A/zero_divisor.py` (output `zero_divisor.out`): a zero divisor as in Theorem 2, computed from the differential equation; the covariance that defines $B(a,b)$, computed by an independent quadrature, is $10^{-11}$ of the integral of the absolute value of the integrand.
* `code_A/pair_d3.py` (output `pair_d3.out`), $d=3$: a pair of bodies, in the version with a simple zero of $T(z)-z$ at $y_0$ (then the kernel element behaves like $(z-y_0)^{\log\nu/\log T'(y_0)}$, and $K_2$ has finite smoothness). $K_1$ has $H_1=1+0.005\,a$, $a$ a polynomial of degree $11$; the geometry
gives $y_0=0.70727$, $T'(y_0)-1=6.89\cdot10^{-4}$, $\nu(y_0)-1=2.65\cdot10^{-3}$, exponent $3.843$ (the first-order formulas of Lemma 5.1 predict $3.794$). The function $\zeta$ is expanded in $n_c$ basis functions with this behaviour at $y_0$. (i) The smallest singular value of the collocation matrix
of $D\mathcal M(0)$ is $4.1\cdot10^{-4}$, $1.0\cdot10^{-4}$, $9.1\cdot10^{-6}$ for $n_c=12,18,26$ (largest: about $10$): the kernel is there. (ii) For $\max|\zeta|=3\cdot10^{-6}$ and $n_c=26$ the kernel element alone gives $|M_{K_2}-M_{K_1}|\le6\cdot10^{-13}$ (the quadratic error), and Newton's method reduces this to
$2\cdot10^{-15}$, at the collocation directions and at independent directions, while the contribution of the right cap alone to $M_{K_2}-M_{K_1}$ is of size $10^{-7}$. The differences are computed from the homotopy form of Lemma 1.5, so they are not affected by cancellation.

## 10. Literature

Read: [NRZ13] (arXiv:1112.3976), the parts of [ANRY23] quoted on the sheet, the N109 and N110 papers and reports of this collection, [Ham82] (definitions and the theorems quoted).
Searched on 22 December 2026 (three web searches): Bonnesen's question, maximal ("inner") section function and projection ("brightness") function, Problem 8.9 of Gardner's book, odd dimensions, 2023–2026. Found: the even-dimensional theorem [NRZ13]; arXiv:2608.29505 (comparison problems for sections and projections); arXiv:2612.32525 (a counterexample to the Barker–Larman
problem in dimension 4: body of revolution, functional equations with small divisors). None treats Bonnesen's question in odd dimension, and the update of Gardner's book of September 2026 records a negative answer only for even $n\ge4$. One sentence needs attention: the overview of the report of the workshop "Applications of Harmonic Analysis to Convex Geometry" (Banff International Research Station, 26w5574, April 26 – May 1, 2026)
lists "the Klee and Bonnesen problems" among problems that harmonic analysis has helped to resolve, without a reference; we read this as a reference to [NRZ13], [NRZ14], and none of the talk titles in the report concerns this question.
Verdict: Theorem 1 and Theorem 2 are NEW AS FAR AS WE CAN TELL. Known ingredients: bodies of revolution as a source of counterexamples and the use of integral equations for them ([NRZ13], [NRZ14]), Cauchy's formula and the Brunn–Minkowski theorem, fractional integrals, the Nash–Moser theorem.

[ANRY23] M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, Analysis and geometry near the unit ball: proofs, counterexamples, and open questions, in: Harmonic Analysis and Convexity, De Gruyter, 2023, 445–468.
[Ham82] R. S. Hamilton, The inverse function theorem of Nash and Moser, Bull. Amer. Math. Soc. (N.S.) 7 (1982), 65–222. (Part II: tame spaces 1.3.6, 1.3.8; interpolation 2.2.1–2.2.2; tame maps 2.2.6, 2.3.3, 2.3.5; families of inverses 3.1.1. Part III: Theorem 1.1.1.)
[NRZ13] F. Nazarov, D. Ryabogin, A. Zvavitch, Non-uniqueness of convex bodies with prescribed volumes of sections and projections, Mathematika 59 (2013), 213–221.
[NRZ14] F. Nazarov, D. Ryabogin, A. Zvavitch, An asymmetric convex body with maximal sections of constant volume, J. Amer. Math. Soc. 27 (2014), 43–68.
[See64] R. T. Seeley, Extension of $C^\infty$ functions defined in a half space, Proc. Amer. Math. Soc. 15 (1964), 625–626.

## 11. Steps an auditor should attack hardest

1. Proposition 5.2, (A4): the diagonal dominance $Q<1$ near the pole $z=1$ and its uniformity in the order of choices ($C_1,C_2,\sigma_d,c_*$, then $y_0$, then $\varepsilon$).
2. Lemma 3.2: the reduction of the linearization to the functional equation, the sign of the two parts, and the identities at $x=1$.
3. Lemma 5.1, formula (5.2), and the positivity (5.3) for $d=3$ (the margin $\sigma_3\approx0.0072$ is small but the number is exact).
4. The use of the Nash–Moser theorem: tameness of $\mathcal M$ (Lemma 1.4(v)), uniqueness and tameness of the inverse for all $\zeta\in U$ (Proposition 4.1).
5. Lemma 2.2 for hyperplanes nearly orthogonal to the axis.

## 12. Proposed sheet text (LaTeX)

```latex
\textbf{Our progress:} claimed, audit pending --- the question is answered in the negative in every odd dimension, also near the ball.

\begin{theorem*}
Let $d\ge3$, $d\ne4$. In every $C^\infty$-neighbourhood of the unit ball of $\mathbb R^d$ there are two convex bodies of revolution
$K_1,K_2$ with $C^\infty$ boundaries of positive curvature such that $M_{K_1}\equiv M_{K_2}$ and $P_{K_1}\equiv P_{K_2}$ on
$S^{d-1}$, but $K_2$ is not the image of $K_1$ under an isometry of $\mathbb R^d$.
\end{theorem*}
\noindent In particular ($d=3$) a convex body in $\mathbb R^3$ is in general not determined by the areas of its maximal sections and of its
projections, which answers the question of Bonnesen; for odd $d$ this is the case left open in \cite{NRZ13,ANRY23}.

\emph{Proof in brief.} Write $h_K(v)=H(y)$, $y=\langle v,e\rangle$, and $p=H-yH'$. The condition $P_{K_1}\equiv P_{K_2}$ holds as soon as
$p_1^{d-1}$ and $p_2^{d-1}$ have the same even part, so for given $K_1$ there is one free function $\zeta$, the odd part of the difference. The
linearization of the remaining equation $M_{K_\zeta}\equiv M_{K_1}$ is, after a fractional integration of order $d/2$, a functional equation
$E(T(z))=\nu(z)E(z)+(\text{Volterra term})$, where $z$ and $T(z)$ are the latitudes of the normals at the two ends of the maximal section. The body
$K_1$, with $h_{K_1}=1+\varepsilon a(\langle v,e\rangle)$ and $a$ an odd polynomial of degree $9$, is chosen such that $T(z)-z$ has a double zero at
some $y_0\in(0,1)$ at which $\nu>1$. Then the equation is solvable with estimates in the space of smooth functions on $[y_0,1]$ that are flat at $y_0$, and
has a one-dimensional kernel there; the Nash--Moser theorem gives a curve of exact solutions $\zeta$.

\emph{Second order.} For $d=3$ the bilinear form $B$ has zero divisors: there are an odd polynomial $a$ of degree $9$ in $\langle\theta,e\rangle$ and
an odd zonal $b\in C^\infty(S^2)$, not linear, with $B(a,b)\equiv0$. So uniqueness at second order, which holds for spherical polynomials, fails for
smooth functions.

\emph{Still open:} whether one can have $A_{K_1}\equiv A_{K_2}$ (central sections) in addition when $d$ is odd; pairs with real-analytic boundaries;
the question for constant $M_K$ and $P_K$ (problem N110).

\emph{Credits.} Counterexamples among bodies of revolution, and integral equations for them, go back to \cite{GRYZ12,NRZ13,NRZ14}, where the
even-dimensional case is settled. The Nash--Moser theorem is used in the form of \cite{Ham82}.

\bibitem[Ham82]{Ham82} R.~S.~Hamilton, \emph{The inverse function theorem of Nash and Moser}, Bull. Amer. Math. Soc. (N.S.) \textbf{7} (1982),
no.~1, 65--222, DOI 10.1090/S0273-0979-1982-15004-2.
```

## 13. Errata after the audit (22 December 2026, 02:49 PT)

Everything above this section (389 lines) is unchanged; its md5 is 8da2001cc291b891cc2573ad4fc3e2e9 (`head -n 389 constructor_A.md | md5sum`). Hostile audits A and B and the blind reconstruction found no error in the mathematics. The changes concern literature, credits and small additions.

* **E1 (Section 10, workshop report; audit A, R1).** "We read this as a reference to [NRZ13], [NRZ14]" can be supported as follows. R. J. Gardner's *Corrections and Update*, Version 3.0 of 14 September 2026, which is later than the workshop, puts Problem 8.9(i) of his book (the present question) and Problem 8.8 (Klee) in its list of
solved problems, while its detailed report on Problem 8.9 credits [NRZ13] with a negative answer "when $n\ge4$ is even" and mentions nothing for odd $n$. Three of the five organizers of the workshop are authors of the papers that settled Klee's questions and the even-dimensional case. No solution in odd dimensions was found.
* **E2 (status, Theorem 1, Section 12; audit A, R2).** For every even $d\ge4$, $d=4$ included, non-uniqueness is Theorem 2 of [NRZ13], with $A_{K_1}\equiv A_{K_2}$ in addition. So for even $d\ge6$ Theorem 1 is weaker than the known result, and the new cases are the odd dimensions $d\ge3$. The sheet text proposed in Section 12 is replaced by the text on the sheet of N109.
* **E3 (Section 10; audit B, F1).** Missing credit: D. Ryabogin, V. Yaskin, *On counterexamples in questions of unique determination of convex bodies*, Proc. Amer. Math. Soc. 141 (2013), 2869–2874, arXiv:1201.0544, Corollary 2.3: in every dimension there are non-congruent convex bodies with equal central sections and equal projections. So the new point in odd
dimensions is the equality of the maximal sections together with the projections.
* **E4 (Theorem 1, addition; audit B, R1, and the blind reconstruction).** The bodies $K_2(c)$, $0<|c|<c_0$, are not only different but pairwise non-congruent. The proof is the last paragraph of Section 6: an isometry from $K_2(c)$ to $K_2(c')$ gives $H_{\zeta_{c'}}(y)=H_{\zeta_c}(\pm y)+by$, and on $[-y_0,y_0]$ both functions are equal to $H_1$. With the sign $+$ we get
$b=0$, $\zeta_c=\zeta_{c'}$ and $c=c'$; with the sign $-$, $a_\varepsilon$ would be linear on $[-y_0,y_0]$.
* **E5 (remark on $d=4$ after (5.3); audit B, R2).** The remark can be replaced by an exact statement. For $d=4$ ($m=1$) the condition $D_H(x,\tau)=\int(\tau-X_H)\,dX_H=0$ says that $\tau_H(x)$ is the midpoint of the axial interval, so $r(y_+)=r(-y_-)$ for $r=\sqrt{1-y^2}\,p_H$. As $r'=-yq_H/\sqrt{1-y^2}$, at a point with $T(y_0)=y_0$ we get
$T'(y_0)=q_H(-y_0)/q_H(y_0)$, and by (3.1) this is also $\nu(y_0)$, since $p_H(y_0)=p_H(-y_0)$. So a double zero of $T(z)-z$ forces $\nu(y_0)=1$, for every $K_1$, and the method cannot work for $d=4$.
* **E6 (Section 9).** The experiment described there has a simple zero of $T(z)-z$. Both audits computed pairs in the situation of the theorem (exact double zero, $\zeta$ flat at $y_0$): `audit_hostile_A.md`, Section 8, and `audit_hostile_B.md`, Section 7.

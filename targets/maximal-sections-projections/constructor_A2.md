Curated by Paata Ivanisvili

# Constant projections and constant maximal sections on almost all directions in $\mathbb R^3$

Problem id: N110 (Bonnesen: is a convex body with $M_K\equiv c_1$, $P_K\equiv c_2$ a ball?). Second report of Constructor A, 22 December 2026, 10:25–11:14 PT. It continues `constructor_A.md` ($\mathbb R^4$, verified), which is not changed; it does not use it.

**Status: PARTIAL (a theorem on a weakened form of the question, now in the dimension of the original question; the question itself stays open).** In $\mathbb R^3$ (and in $\mathbb R^4,\mathbb R^5,\mathbb R^6$) there are smooth convex bodies, arbitrarily close to the unit ball in $C^\infty$ and not balls, such that $P_K$ is constant on the whole sphere and $M_K$ is equal to a *smaller* constant $c_1<c_2$ for all directions outside a set of arbitrarily small measure.
Not claimed: anything about bodies with both functions constant everywhere (N110, Lemma V); hyperplane sections in $\mathbb R^d$, $d\ge7$. The bodies are bodies of revolution, and no body of revolution other than a ball satisfies both conditions for all directions, so this is not a step towards a counterexample.

## 1. Claims

$M_K(u)=\max_t\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$, $P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$, $h_K$ is the support function on $S^{d-1}$, $\kappa_n$ is the volume of the unit ball of $\mathbb R^n$. A body of revolution with the axis $\mathbb Re$, $|e|=1$, is a convex body invariant under all $T\in O(d)$ with $Te=e$.

> **Theorem 1.** Let $3\le d\le6$, $e\in S^{d-1}$, $0<a_0<a_1<1$, and let $\mathcal W$ be a neighbourhood of the constant $1$ in $C^\infty(S^{d-1})$. For every $c_1<\kappa_{d-1}$ that is close enough to $\kappa_{d-1}$ there is a convex body of revolution $K\subset\mathbb R^d$ with the axis $\mathbb Re$ and $C^\infty$ boundary of positive curvature, which is not a ball, such that $h_K\in\mathcal W$,
> $$P_K(u)=\kappa_{d-1}\ \text{ for all }u\in S^{d-1},\qquad M_K(u)=c_1\ \text{ for all }u\in S^{d-1}\text{ with }a_0\le|\langle u,e\rangle|\le a_1.$$

The remaining directions form a set whose measure tends to $0$ if $a_0\to0$, $a_1\to1$. For bodies of revolution $M_K=P_K$ at $u=\pm e$ and at $u\perp e$ (`constructor_A.md`, Proposition 2), so these directions cannot be included.

> **Corollary.** For every $\delta>0$ there is a convex body $K\subset\mathbb R^3$, not a ball, of constant brightness $P_K\equiv c_2$, with $M_K=c_1<c_2$ on a compact set of directions whose complement in $S^2$ has measure less than $\delta$.

Theorem 1 follows from a theorem that is valid in every dimension. For $t\in[0,1]$ let $\rho_d(t)=c_d(1-t^2)^{\frac{d-4}2}$, $\int_0^1\rho_d=1$; $\mathbb E$ and $\operatorname{Var}$ refer to this density.

> **Theorem 2 (from the second-order equation to bodies).** Let $d\ge3$ and $0<S_0<S_1<1$. Suppose that there is a function $g_0\in C^\infty[0,1]$, constant near $0$, with
> $$\operatorname{Var}_t\,g_0(St)=\frac1{1-S^2}\quad\text{and}\quad W_0(S):=g_0(S)-\mathbb E\,g_0(St)\ne0\qquad(S_0\le S\le S_1).\tag{1.1}$$
> Then for every neighbourhood $\mathcal W$ of $1$ in $C^\infty(S^{d-1})$ and every sufficiently small $\varepsilon>0$ there is a body of revolution $K$ with the axis $\mathbb Re$ and $C^\infty$ boundary of positive curvature, $h_K\in\mathcal W$, $P_K\equiv\kappa_{d-1}$ and
> $$M_K(u)=\kappa_{d-1}-\tfrac12|S^{d-2}|\,\varepsilon^2\qquad\text{for all }u\text{ with }S_0\le\sqrt{1-\langle u,e\rangle^2}\le S_1 .$$

> **Theorem 3 (lower-dimensional sections and projections).** Let $2\le k\le5$, $n>k$, $e\in S^{n-1}$, $0<a_0<a_1<1$. There are a convex body of revolution $K\subset\mathbb R^n$ with the axis $\mathbb Re$ and $C^\infty$ boundary of positive curvature, not a ball, and constants $c_1<c_2$ such that for every $k$-dimensional subspace $H\subset\mathbb R^n$
> $$\mathrm{vol}_k(K|H)=c_2,\qquad\max_{x\in\mathbb R^n}\mathrm{vol}_k(K\cap(H+x))=c_1\ \text{ if }\ a_0\le\sin\angle(e,H)\le a_1 .$$

**Ledger.**

| Statement | Tag |
|---|---|
| Theorem 1 ($3\le d\le6$), Corollary, Theorem 2 (all $d\ge3$), Theorem 3 | [proved]; no computation |
| Facts (F1)–(F5) and the rules (T1)–(T3) for tame maps | from `constant-sections-projections/constructor_A.md` (verified: two audits, one blind reconstruction), and [Ham82] |
| Nash–Moser theorem in the version [SR89] | [literature] |
| Example in $\mathbb R^3$ (Section 9) | [numerical], not part of the proof |
| (1.1) for even $d$, $8\le d\le20$ | [numerical], not claimed |
| N110, Lemma V | open |

**The idea in a few lines.** Let $\Theta$ be the $(d-1)$-st power of the principal radius of curvature along the parallels, as a function of the latitude of the normal. $P_K$ is constant if the even part of $\Theta$ is constant; the odd part is free: one free function $w$ on $[0,1]$. Near the ball, $M_K=\kappa_{d-1}-\varepsilon^2(\dots)$, and the second-order coefficient is a variance along the section. The equation (1.1) for this coefficient is a nonlinear Volterra equation. It can be continued as long as $W\ne0$, and $W>0$ is a matter of signs: for $d=3$ the equation has the form $W\cdot\theta g=$ (positive terms).
$W$ is also the first-order difference of the latitudes of the normals at the two ends of the maximal section. If it is not zero, then the linearization of the exact equation is a difference equation with a step of order $\varepsilon$ in a definite direction; it has a right inverse with estimates that are uniform in $\varepsilon$. A Nash–Moser theorem with uniform constants gives exact solutions for small $\varepsilon$.

## 2. Bodies of revolution near the ball

Fix $d\ge3$ and $e$; $m=\frac{d-2}2$, $\kappa=\kappa_{d-2}$, $\gamma=\frac12|S^{d-2}|$ (surface measure, $|S^1|=2\pi$). $\|\cdot\|_k$ is the $C^k$ norm on a compact interval or rectangle. [CSP] is `targets/constant-sections-projections/constructor_A.md`. For $H\in C^\infty[-1,1]$ put
$$p_H=H-yH',\qquad q_H=p_H+(1-y^2)H'',\qquad X_H=yH+(1-y^2)H'.$$

* **(F1)** [CSP, Lemma 1.1] If $p_H,q_H>0$ on $[-1,1]$, then $v\mapsto H(\langle v,e\rangle)$ is the support function of a body of revolution $K_H$ with $C^\infty$ boundary of positive curvature. ($y=\langle v,e\rangle$ is the latitude of the normal; $p_H(y),q_H(y)$ are the principal radii of curvature.)
* **(F2)** [CSP, Lemma 1.2, with $H_2=1$] If moreover $p_H(y)^{d-1}+p_H(-y)^{d-1}=2$ on $[-1,1]$, then $P_{K_H}\equiv\kappa_{d-1}$.
* **(F3)** [CSP, Lemma 1.3] Let $s=\langle u,e\rangle\in(0,1)$, $x=1-s^2$, $\tau\in\mathbb R$. Then $\mathrm{vol}_{d-1}(K_H\cap(u^\perp+s\tau u))=A_H(x,\tau)$, where
$$N_H(x,\tau,y)=x(1-y^2)p_H(y)^2-(1-x)(\tau-X_H(y))^2,\qquad A_H(x,\tau)=\kappa\,x^{\frac{1-d}2}\int_{-1}^1N_H(x,\tau,y)_+^m\,q_H(y)\,dy .$$
* **(F4)** [CSP, Lemma 1.5; the proof is valid for all $x\in(0,1)$ in the situation of Lemma 1 below] $\frac{d}{dr}\big|_{r=0}A_{H+rG}(x,\tau)=2m\kappa\,x^{\frac{3-d}2}\int_{\{N_H>0\}}N_H^{m-1}p_Hq_H\,G\,dy$.
* **(F5)** [CSP, Lemma 3.1] Let $\alpha>0$, $J$ an interval, $\Lambda$ a compact interval, $k\in C^\infty(\Lambda\times J)$, and $I^\alpha\eta(y)=\frac1{\Gamma(\alpha)}\int_{y_0}^y(y-t)^{\alpha-1}\eta(t)dt$. There is $\varkappa\in C^\infty(\Lambda\times J\times J)$, depending linearly and tamely on $k$, such that for $[y_0,Y]\subset J$ and $\eta\in C^\infty[y_0,Y]$ flat at $y_0$, with $E=I^\alpha\eta$,
$$\frac1{\Gamma(\alpha)}\int_{y_0}^Yk(\lambda,t)(Y-t)^{\alpha-1}\eta(t)\,dt=k(\lambda,Y)E(Y)+\int_{y_0}^Y\varkappa(\lambda,Y,t)E(t)\,dt .$$

*Tame maps.* We use the conventions of [CSP, Section 1] ([Ham82]): a map $P$ between spaces $C^\infty(Q)$, $Q$ compact intervals or rectangles (also with finitely many real parameters), is *smooth tame* if it is $C^\infty$ and if $P$ and each of its derivatives satisfies near every point estimates $\|P(f)\|_k\le C_k(1+\|f\|_{k+r})$ with a fixed $r$. Compositions of smooth tame maps are smooth tame.
(T1) linear maps with $\|Lf\|_k\le C_k\|f\|_{k+r}$, (T2) $f\mapsto F(\cdot,f(\cdot))$, $F$ smooth, and the composition $(f,\varphi)\mapsto f\circ\varphi$, (T3) the solution $w_F$ of $F(b,w_F(b))=0$ near a simple zero, are smooth tame.

**Lemma 1.** Let $0<x_*<x^*<1$. There are $\tau_*>0$, $r_0\in\mathbb N$ and a neighbourhood $\mathcal N$ of $1$ in $C^{r_0}[-1,1]$ such that for $H\in\mathcal N\cap C^\infty$ and $(x,\tau)\in R:=[x_*,x^*]\times[-\tau_*,\tau_*]$:
(i) $p_H,q_H\in(\frac12,2)$. (ii) $\{y\in[-1,1]:N_H(x,\tau,y)>0\}=(-y_-,y_+)$ with $y_\pm=y_\pm^H(x,\tau)\in(0,1)$, and $N_H(x,\tau,\pm y)=(y_\pm-y)Q_\pm(x,\tau,y)$ for $0\le y\le1$ with $Q_\pm>0$. (iii) $\tau\mapsto\partial_\tau A_H(x,\tau)$ has exactly one zero $\tau_H(x)$ in $(-\tau_*,\tau_*)$, and $M_{K_H}(u)=A_H(x,\tau_H(x))$ if $1-\langle u,e\rangle^2=x$. (iv) $y_\pm^H,Q_\pm,A_H$ and $\tau_H$ are $C^\infty$ and depend on $H$ in a smooth tame way.

*Proof* (as [CSP, Lemma 1.4]; here $x$ stays away from $0$ and $1$). For $H=1$ we have $N_1=x-(y-(1-x)\tau)^2-x(1-x)\tau^2$, so $N_1(x,0,y)=x-y^2$. Hence for small $\tau_*$ and $\mathcal N$ the function $N_H$ is, uniformly on $R$, so close in $C^1$ to $x-y^2$ that it is positive for $|y|\le\frac12\sqrt{x_*}$, that $\pm\partial_yN_H<-\frac12\sqrt{x_*}$ for $\frac12\sqrt{x_*}\le\pm y\le1$, and that it is negative for $y=\pm1$. This gives (ii);
$Q_\pm(x,\tau,y)=-\int_0^1\partial_\rho[N_H(x,\tau,\pm\rho)]_{\rho=y+\vartheta(y_\pm-y)}d\vartheta$ is smooth, positive for $y\ne y_\pm$ by the signs of $N_H$, and equal to $|\partial_yN_H|$ at $y=y_\pm$. By (T3) $y_\pm$ depends on $H$ in a smooth tame way, hence $Q_\pm$ too. For $j\in\{m-1,m\}$ and smooth $G$
$$\int_0^{y_+}N_H^jG\,dy=y_+^{j+1}\int_0^1(1-\vartheta)^j[Q_+^jG](x,\tau,\vartheta y_+)\,d\vartheta,$$
and similarly for $\int_{-y_-}^0$. So $A_H$ and $D_H:=\int_{-y_-}^{y_+}N_H^{m-1}(\tau-X_H)q_Hdy$ are smooth and depend on $H$ in a smooth tame way, and $\partial_\tau A_H=-2m\kappa(1-x)x^{\frac{1-d}2}D_H$. For $H=1$ we have $D_1(x,\tau)=\mathrm B(\frac12,m)\,x\tau\,(x-x(1-x)\tau^2)^{m-\frac12}$, which increases strictly in $\tau$ if $\tau_*$ is small; $D_H$ is close to $D_1$ in $C^1(R)$, so it has exactly one zero $\tau_H(x)$, (T3) applies to it,
and $\partial_\tau A_H$ changes its sign from $+$ to $-$ there. By (F3) and the Brunn–Minkowski theorem $A_H(x,\cdot)^{1/(d-1)}$ is concave where it is positive. So the critical point is the maximum. $\square$

**The bodies.** Let $w\in C^\infty[0,1]$ with $w=0$ near $0$, and let $|\varepsilon|\,\|w\|_0<1$. Put
$$p_{\varepsilon,w}(\pm y)=(1\pm\varepsilon w(y))^{\frac1{d-1}}\ (0\le y\le1),\qquad H_{\varepsilon,w}(y)=1-y\int_0^y\frac{p_{\varepsilon,w}(t)-1}{t^2}\,dt .\tag{2.1}$$
Since $p_H=-y^2(H/y)'$, the function $p_H$ of $H=H_{\varepsilon,w}$ is $p_{\varepsilon,w}$. By (F1), (F2), if $p_H,q_H>0$, then $K_{\varepsilon,w}:=K_{H_{\varepsilon,w}}$ is a smooth body of revolution with $P\equiv\kappa_{d-1}$. Moreover
$$H_{0,w}=1,\qquad H_{-\varepsilon,w}(y)=H_{\varepsilon,w}(-y),\tag{2.2}$$
so $K_{-\varepsilon,w}$ is the mirror image of $K_{\varepsilon,w}$ in $e^\perp$. If $w$ varies in a set where $w=0$ on a fixed interval $[0,y_1]$, then $(\varepsilon,w)\mapsto H_{\varepsilon,w}$ is smooth tame.

## 3. The rescaled equation

Fix $0<x_*<x^*<1$. For $(\varepsilon,w)$ with $H_{\varepsilon,w}\in\mathcal N$ let $\mathcal M(\varepsilon,w)(x)=A_{H_{\varepsilon,w}}(x,\tau_{H_{\varepsilon,w}}(x))$, $x\in[x_*,x^*]$. This is $M_{K_{\varepsilon,w}}(u)$ for $1-\langle u,e\rangle^2=x$. By (2.2) $\mathcal M(0,w)=\kappa_{d-1}$ and $\mathcal M(-\varepsilon,w)=\mathcal M(\varepsilon,w)$. So with
$$\Psi(\varepsilon,w):=\int_0^1(1-\lambda)\,(\partial_\varepsilon^2\mathcal M)(\lambda\varepsilon,w)\,d\lambda\qquad\text{we have}\qquad\mathcal M(\varepsilon,w)=\kappa_{d-1}+\varepsilon^2\Psi(\varepsilon,w),\tag{3.1}$$
and $\Psi$ is a smooth tame map with values in $C^\infty[x_*,x^*]$, defined for $(\varepsilon,w)$ near $\{0\}\times\{w\}$, *including* $\varepsilon=0$.

**Lemma 2.** Let $g_w(z)=-\frac1{d-1}\int_0^zw'(s)\frac{ds}s$ and $W_w(S)=g_w(S)-\mathbb E\,g_w(St)$. Then
$$\Psi(0,w)(x)=-\gamma\,(1-x)\operatorname{Var}_t\,g_w(\sqrt x\,t),\qquad\partial_\varepsilon\big|_{\varepsilon=0}\,y_+^{H_{\varepsilon,w}}(x,\tau_{H_{\varepsilon,w}}(x))=-(1-x)\,W_w(\sqrt x).\tag{3.2}$$

*Proof.* By (2.1) $H_{\varepsilon,w}=1+\varepsilon F+\varepsilon^2\Lambda+O(\varepsilon^3)$ with $F$ odd and $\Lambda$ even, $F-yF'=\frac w{d-1}$ on $[0,1]$. Differentiation gives $-yF''=\frac{w'}{d-1}$, and $F'(0)=0$; so $F'=g_w$ (extended to an even function).
Let $\varphi(v)=F(\langle v,e\rangle)$, $\psi(v)=\Lambda(\langle v,e\rangle)$, so $h_K=1+\varepsilon\varphi+\varepsilon^2\psi+O(\varepsilon^3)$. The radial function of $K$ is $1+\varepsilon\varphi+\varepsilon^2(\psi-\frac12|\nabla\varphi|^2)+O(\varepsilon^3)$. Fix $u$ with $\langle u,e\rangle=s>0$, $x=1-s^2$, and let $C=S^{d-1}\cap u^\perp$. The section of $K$ by $u^\perp+\varepsilon bu$ has, as seen from the point $\varepsilon bu$, in the direction $\omega\in C$ the radial function
$$1+\varepsilon\varphi(\omega)+\varepsilon^2\big(b\,\partial_u\varphi+\psi-\tfrac12|\nabla\varphi|^2-\tfrac12b^2\big)(\omega)+O(\varepsilon^3),$$
and its volume is $\frac1{d-1}\int_C(\cdot)^{d-1}$. As $\int_C\varphi=0$, the volume is $\kappa_{d-1}+\varepsilon^2\int_C\big[b\,\partial_u\varphi+\psi-\frac12|\nabla\varphi|^2-\frac12b^2+\frac{d-2}2\varphi^2\big]+O(\varepsilon^3)$. The projection $K|u^\perp$ has the support function $h_K|_C$, and its volume is
$\kappa_{d-1}+\varepsilon^2\int_C\big[\psi-\frac12|\nabla_C\varphi|^2+\frac{d-2}2\varphi^2\big]+O(\varepsilon^3)$. It is equal to $\kappa_{d-1}$ for all $\varepsilon$, so the last integral is zero. Since $|\nabla\varphi|^2=|\nabla_C\varphi|^2+(\partial_u\varphi)^2$, the volume of the section is $\kappa_{d-1}-\frac{\varepsilon^2}2\int_C(\partial_u\varphi-b)^2+O(\varepsilon^3)$, uniformly for bounded $b$. The maximum is attained at $b=\bar b+O(\varepsilon)$, $\bar b$ the mean value of $\partial_u\varphi$ on $C$.
On $C$ we have $\partial_u\varphi(\omega)=s\,g_w(\langle\omega,e\rangle)$, and $\langle\omega,e\rangle=\sqrt x\,t'$, where $|t'|$ has the density $\rho_d$ for the normalized measure of $C$. This gives the first formula.
For the second one, $s\tau_H=\varepsilon b$ gives $\tau_H=\varepsilon\,\mathbb E\,g_w(\sqrt xt)+O(\varepsilon^2)$. Inserting $p_H=1+\varepsilon(F-yF')$, $X_H=y+\varepsilon(yF+(1-y^2)F')$ into $N_H$ we get at $y=S=\sqrt x$
$$N_H=2\varepsilon\big[S^2(1-S^2)(F-SF')-(1-S^2)S(SF+(1-S^2)F'-\mathbb E\,g_w(St))\big]+O(\varepsilon^2)=-2\varepsilon S(1-S^2)W_w(S)+O(\varepsilon^2),$$
and $\partial_yN_H=-2S+O(\varepsilon)$. $\square$

## 4. The linearized equation

Let $g_0$ be as in Theorem 2, and $w_0(y)=-(d-1)\int_0^ysg_0'(s)\,ds$. Then $w_0\in C^\infty[0,1]$, $w_0=0$ near $0$, $g_{w_0}=g_0-g_0(0)$, and variances do not see the constant. Replacing $g_0$ by $-g_0$ if necessary we assume $W_0>0$ on $[S_0,S_1]$. Choose $\delta>0$ with $W_0>0$ on $[S_0-4\delta,S_1+4\delta]\subset(0,1)$, and put
$$x_*=(S_0-4\delta)^2,\qquad x^*=(S_1+4\delta)^2,\qquad\Omega=(S_0^2,S_1^2),\qquad y_1=S_0-3\delta .$$
Let $\chi\in C_c^\infty(\mathbb R)$ be equal to $1$ on $[S_0-2\delta,S_1+2\delta]$, with support in $(S_0-3\delta,S_1+3\delta)$. We consider $w=w_0+\chi v$, $v\in C^\infty(\mathbb R)$, and "near $(0,w_0)$" means: $|\varepsilon|<\varepsilon_1$ and $\|v\|_{C^r}<\delta_1$, where $\varepsilon_1,\delta_1,r$ are fixed numbers, adjusted finitely many times. We write $y(\varepsilon;x)=y_+^{H_{\varepsilon,w}}(x,\tau_{H_{\varepsilon,w}}(x))$. By (2.2) $y_-^{H_{\varepsilon,w}}=y(-\varepsilon;x)$.

**Lemma 3.** There are functions $a(\varepsilon;x)>0$ and $\varkappa(\varepsilon;x,t)$, $x\in[x_*,x^*]$, $t\in[y_1,1]$, which depend, like $y(\varepsilon;x)$, on $(\varepsilon,w)$ near $(0,w_0)$ in a smooth tame way (as elements of $C^\infty$ of the variables $x$, $t$), such that for $\varepsilon\ne0$, $\eta\in C^\infty[0,1]$ with $\eta=0$ on $[0,y_1]$, and $E(y)=\frac1{\Gamma(m+1)}\int_0^y(y-t)^m\eta(t)dt$
$$D_w\Psi(\varepsilon,w)\eta\,(x)=\frac{2m\kappa\,x^{\frac{3-d}2}}\varepsilon\Big[\mathcal J_{-\varepsilon}E(x)-\mathcal J_\varepsilon E(x)\Big],\qquad\mathcal J_\varepsilon E(x)=a(\varepsilon;x)\,E(y(\varepsilon;x))+\int_{y_1}^{y(\varepsilon;x)}\varkappa(\varepsilon;x,t)\,E(t)\,dt .\tag{4.1}$$

*Proof.* By (2.1) the derivative of $H_{\varepsilon,w}$ in the direction $\eta$ is $G(\pm y)=\mp\varepsilon y\int_0^y\frac{\eta(t)dt}{(d-1)p_H(\pm t)^{d-2}t^2}$, $0\le y\le1$. As $\partial_\tau A_H=0$ at $\tau_H(x)$, (F4) gives $D_w\mathcal M\,\eta=2m\kappa x^{\frac{3-d}2}\varepsilon(-J_++J_-)$ with
$$J_\pm=\int_0^{y_\pm}N_H(x,\tau_H,\pm y)^{m-1}(p_Hq_H)(\pm y)\,y\int_0^y\frac{\eta(t)\,dt}{(d-1)p_H(\pm t)^{d-2}t^2}\,dy=\frac1{\Gamma(m+1)}\int_{y_1}^{y_\pm}k_\pm(x,t)(y_\pm-t)^m\eta(t)\,dt,$$
$$k_\pm(x,t)=\frac{\Gamma(m+1)}{(d-1)p_H(\pm t)^{d-2}t^2}\int_0^1(1-\vartheta)^{m-1}\big[Q_\pm^{m-1}\,(p_Hq_H)(\pm\,\cdot)\,(\cdot)\big]_{\,t+\vartheta(y_\pm-t)}\,d\vartheta .$$
(Exchange the integrals; $N_H(x,\tau_H,\pm y)=(y_\pm-y)Q_\pm$.) $k_\pm$ is smooth and positive for $x\in[x_*,x^*]$, $t\in[y_1,1]$. (F5) with $\alpha=m+1$, $\Lambda=[x_*,x^*]$, $J=[y_1,1]$ gives $J_+=\mathcal J_\varepsilon E$ with $a=k_+(x,y_+)$ and $\varkappa(\varepsilon;x,t)=\varkappa[k_+](x,y_+,t)$. By (2.2) the reflection $y\mapsto-y$ turns $\varepsilon$ into $-\varepsilon$ and $k_-,y_-$ into $k_+,y_+$, so $J_-=\mathcal J_{-\varepsilon}E$. Divide by $\varepsilon^2$. $\square$

**Lemma 4 (right inverse, uniform in $\varepsilon$).** After adjusting $\varepsilon_1,\delta_1,r$ there are constants $C_k$ such that for $0<\varepsilon<\varepsilon_1$ and $\|v\|_{C^r}<\delta_1$ there is a linear map $V_\varepsilon(v):C^\infty(\overline\Omega)\to C_c^\infty(\mathbb R)$, with supports in a fixed compact set, such that
$$D_w\Psi(\varepsilon,w_0+\chi v)\big(\chi\,V_\varepsilon(v)f\big)=f\ \text{ on }\Omega,\qquad\|V_\varepsilon(v)f\|_k\le C_k\big(\|f\|_{k+r}+\|v\|_{k+r}\|f\|_0\big)\quad(k\ge0).\tag{4.2}$$

*Proof.* *Step 0: the equation.* Extend $f$ by a linear extension operator that is bounded in every $C^k$, and multiply by a cut-off function, so that $f\in C^\infty[x_*,x^*]$ and $f=0$ for $x\le(S_0-\delta)^2$. We look for $E\in C^\infty[0,S_1+2\delta]$, $E=0$ on $[0,S_0-2\delta]$, with
$$\mathcal J_{-\varepsilon}E(x)-\mathcal J_\varepsilon E(x)=\varepsilon\,\frac{x^{\frac{d-3}2}}{2m\kappa}\,f(x)\qquad\text{whenever }x\in[x_*,x^*],\ y(-\varepsilon;x)\le S_1+2\delta .\tag{4.3}$$
Given $E$, let $\eta=D^{m+1}E$ be the function on $[0,S_1+2\delta]$ with $I^{m+1}\eta=E$ ($D^{m+1}=\partial^nI^{n-m-1}$, $n=\lceil m+1\rceil$); it vanishes on $[0,S_0-2\delta]$ and $\|\eta\|_k\le C_k\|E\|_{k+n}$. Extend $\eta$ to a function $\tilde\eta\in C_c^\infty(\mathbb R)$ with $\tilde\eta=0$ on $(-\infty,S_0-2\delta]$, by a linear operator bounded in every $C^k$. Then $V_\varepsilon(v)f:=\tilde\eta$ satisfies the equation in (4.2):
for $x\in\Omega$ and small $\varepsilon$ both numbers $y(\pm\varepsilon;x)=\sqrt x+O(\varepsilon)$ are $\le S_1+\delta$, only the values of $\chi\tilde\eta$ on $[0,S_1+2\delta]$ enter, and there $\chi\tilde\eta=\eta$.

*Step 1: normal form.* By Lemma 2, $y(-\varepsilon;x)-y(\varepsilon;x)=\varepsilon\hat\lambda(\varepsilon;x)$, where $\hat\lambda$ depends on $(\varepsilon,w)$ in a smooth tame way and $\hat\lambda(0;x)=2(1-x)W_w(\sqrt x)$. If $\varepsilon_1,\delta_1$ are small, then $\hat\lambda\ge c_1>0$ on $[x_*,x^*]$, because $W_w$ is close to $W_0$. Moreover $x\mapsto y(-\varepsilon;x)$ is close to $\sqrt x$ in $C^1$; let $z\mapsto x(z)$ be its inverse function, defined for $z\in Z:=[y_1,S_1+2\delta]$, and
$$T(z)=y(\varepsilon;x(z))=z-\varepsilon\lambda(z),\qquad\lambda(z)=\hat\lambda(\varepsilon;x(z))\ge c_1 .$$
Dividing (4.3) by $a(-\varepsilon;x)$ and using $\int_{y_1}^{Tz}\varkappa(\varepsilon)E-\int_{y_1}^z\varkappa(-\varepsilon)E=\int_{y_1}^{Tz}(\varkappa(\varepsilon)-\varkappa(-\varepsilon))E-\int_{Tz}^z\varkappa(-\varepsilon)E$ we see that (4.3) is equivalent to
$$E(z)=E(Tz)+\varepsilon\Big\{b_0(z)E(Tz)+\int_{y_1}^{Tz}b_1(z,t)E(t)\,dt+\lambda(z)\int_0^1b_2\big(z,z-\varepsilon\sigma\lambda(z)\big)E\big(z-\varepsilon\sigma\lambda(z)\big)d\sigma+\tilde f(z)\Big\},\quad z\in Z,\tag{4.4}$$
$$b_0=\frac{a(\varepsilon;x)-a(-\varepsilon;x)}{\varepsilon\,a(-\varepsilon;x)},\quad b_1=\frac{\varkappa(\varepsilon;x,t)-\varkappa(-\varepsilon;x,t)}{\varepsilon\,a(-\varepsilon;x)},\quad b_2=-\frac{\varkappa(-\varepsilon;x,t)}{a(-\varepsilon;x)},\quad\tilde f=\frac{x^{\frac{d-3}2}f(x)}{2m\kappa\,a(-\varepsilon;x)},\qquad x=x(z).$$
($E(t)=0$ and the integrals are $0$ for $t\le y_1$.) All of $\lambda,b_0,b_1,b_2$ depend on $(\varepsilon,w)$ in a smooth tame way, also at $\varepsilon=0$. So with $B_k:=1+\|\lambda\|_k+\|b_0\|_k+\|b_1\|_k+\|b_2\|_k$ we have, uniformly in $\varepsilon\in(0,\varepsilon_1)$,
$$B_k\le C_k(1+\|v\|_{k+r}),\qquad B_2\le C\ (\text{increase the number }r\text{ in }\|v\|_{C^r}<\delta_1),\qquad\|\tilde f\|_k\le C_k(\|f\|_k+\|v\|_{k+r}\|f\|_0).\tag{4.5}$$
For $z\le S_0-2\delta$ we have $x(z)\le(S_0-\delta)^2$ if $\varepsilon_1$ is small, so $\tilde f(z)=0$ there and (4.4) holds with $E=0$.

*Step 2: a weighted norm.* Let $\|E\|_{(L)}=\sup_{z}e^{-Lz}|E(z)|$. Consider for given $j\ge0$ and $R\in C[0,S_1+2\delta]$, $R=0$ on $[0,S_0-2\delta]$, the equation
$$U(z)=T'(z)^jU(Tz)(1+\varepsilon b_0(z))+\varepsilon\lambda(z)\int_0^1b_2(z,z-\varepsilon\sigma\lambda)(1-\varepsilon\sigma\lambda'(z))^jU(z-\varepsilon\sigma\lambda)\,d\sigma+\varepsilon\,1_{j=0}\int_{y_1}^{Tz}b_1U\,dt+\varepsilon R(z)\tag{4.6}$$
for functions that vanish on $[0,S_0-2\delta]$. Let $C$ denote constants that depend only on $j$, $c_1$ and the bound of $B_1$. Since $|T'|\le1+C\varepsilon$, for $L\ge C$ the first term is at most $e^{Lz}\|U\|_{(L)}(1+C\varepsilon)e^{-2s}e^{C\varepsilon}\le e^{Lz}\|U\|_{(L)}(1+C\varepsilon)e^{-s}$, where $s:=\frac12\varepsilon Lc_1$. The second term is at most
$e^{Lz}\|U\|_{(L)}\,C\varepsilon\lambda\int_0^1e^{-\varepsilon\sigma(L\lambda-C)}d\sigma\le e^{Lz}\|U\|_{(L)}\,\frac CL(1-e^{-s})$, where we used $1-e^{-\xi s}\le\xi(1-e^{-s})$ for $\xi\ge1$. The third term is at most $e^{Lz}\|U\|_{(L)}\frac{C\varepsilon}L$. Because $se^{-s}\le1-e^{-s}$ and $\varepsilon=\frac{2s}{Lc_1}$, we have $C\varepsilon e^{-s}\le\frac{C'}L(1-e^{-s})$, and $\frac{\varepsilon}L\le\frac{C'}L(1-e^{-s})$ (consider $s\le1$ and $s\ge1$, and $\varepsilon\le1$, $L\ge1$). So the linear part of the right side of (4.6) has the norm
$\le e^{-s}+\frac{C''}L(1-e^{-s})\le1-\frac12(1-e^{-s})$ if $L=L_j$ is large. Hence (4.6) has exactly one solution, and
$$\|U\|_{(L)}\le\frac{2\varepsilon}{1-e^{-s}}\|R\|_{(L)}\le C\|R\|_{(L)}\qquad\text{uniformly for }0<\varepsilon<\varepsilon_1 .\tag{4.7}$$
*Step 3: existence and smoothness.* For $j=0$, $R=\tilde f$ this gives a unique continuous solution $E$ of (4.4), with $\|E\|_0\le C\|\tilde f\|_0$. It is $C^\infty$: suppose that $E$ is $C^\infty$ on $[0,z_1]$. For $z\le z_1+\frac12\varepsilon c_1$ we have $Tz\le z_1-\frac12\varepsilon c_1$. So on this interval (4.4) has the form $E(z)-\int_{z_1-\frac14\varepsilon c_1}^zb_2(z,t)E(t)dt=$ a $C^\infty$ function (for $z\ge z_1-\frac14\varepsilon c_1$), a linear Volterra equation of the second kind with smooth kernel. So $E\in C^\infty[0,z_1+\frac12\varepsilon c_1]$. Finitely many steps suffice.

*Step 4: estimates.* Differentiate (4.4) $k\ge1$ times. All terms with $E^{(k)}$ are those of (4.6) with $j=k$, $U=E^{(k)}$ (the derivatives of $\int_{y_1}^{Tz}b_1E$ contain only $E,\dots,E^{(k-1)}$ and $\int\partial_z^kb_1\,E$). In every other term there is a factor $\varepsilon$: derivatives of $T$ of order $\ge2$ are $-\varepsilon\lambda^{(i)}$. So $R=R_k$ is the sum of $\tilde f^{(k)}$ and of terms that contain $E^{(l)}$, $l\le k-1$, at points $\le z$, times products of derivatives of $\lambda,b_0,b_1,b_2$ (for instance $E^{(l)}(Tz)\prod_{j=1}^lT^{(i_j)}$, $\sum(i_j-1)=k-l$). By the interpolation inequalities [Ham82, II.2.2.1–2.2.2] and the bound of $B_1$ these products are $\le C_kB_{k-l+1}$; by the same inequalities and $B_2\le C$
$$\|R_k\|_0\le C_k\Big(\|\tilde f\|_k+\sum_{l<k}\|E\|_lB_{k-l+1}\Big)\le C_k\big(\|\tilde f\|_k+\|E\|_{k-1}+B_{k+1}\|E\|_0\big).$$
With (4.7) and induction on $k$: $\|E\|_k\le C_k(\|\tilde f\|_k+B_{k+1}\|\tilde f\|_0)$. Together with (4.5) and Step 0 this gives (4.2), with a larger $r$. $\square$

## 5. Proof of Theorem 2

**The Nash–Moser theorem** ([SR89], the Theorem of the introduction). Let $|\cdot|_s$ and $\|\cdot\|_{H^s}$ be the norms of the Sobolev spaces $H^s(\mathbb R)$ and $H^s(\Omega)$, $\Omega$ a bounded open interval. Let $\Phi$ map the functions $v\in H^\infty(\mathbb R)$ with $|v|_{3\ell}<\delta_2$ to $H^\infty(\Omega)$, where $\ell>0$ is an integer and $\delta_2>0$, and suppose that there are constants $C_1,C_2,(C_s)_{s\ge\ell}$ such that for these $v$ and all $h,h'\in H^\infty(\mathbb R)$
$$\|\Phi(v)\|_{H^s}\le C_s(1+|v|_{s+\ell})\ (s\ge\ell),\quad\|\Phi'(v)h\|_{H^{2\ell}}\le C_1|h|_{3\ell},\quad\|\Phi''(v)(h,h')\|_{H^{2\ell}}\le C_2|h|_{3\ell}|h'|_{3\ell},$$
and that there is a linear map $\psi(v):H^\infty(\Omega)\to H^\infty(\mathbb R)$ with $\Phi'(v)\psi(v)f=f$ and $|\psi(v)f|_s\le C_s(\|f\|_{H^{s+\ell}}+|v|_{s+\ell}\|f\|_{H^{2\ell}})$ for $s\ge\ell$. *If $\|\Phi(0)\|_{H^{2\ell}}$ is smaller than a positive number which depends only on $\ell$, $\delta_2$, $C_1$, $C_2$ and $(C_s)_{s\le D}$, $D=16\ell^2+43\ell+24$, then there is $v\in H^\infty(\mathbb R)$ with $\Phi(v)=0$, $|v|_{3\ell}\le\delta_2$.* (The solution is the limit of iterates which satisfy $|v_i|_{3\ell}<\delta_2$.)

*Proof of Theorem 2.* Put $\Phi_\varepsilon(v)=(\Psi(\varepsilon,w_0+\chi v)+\gamma)|_\Omega$ for $0<\varepsilon<\varepsilon_1$. $\Psi$ is smooth tame near $(0,w_0)$. For a map which is linear or bilinear in some variables, the tame estimates near $0$ extend by homogeneity. So there is $r$ with
$$\|\Psi(\varepsilon,w)\|_k\le C_k(1+\|v\|_{k+r}),\qquad\|D_w\Psi(\varepsilon,w)(\chi h)\|_k\le C_k(\|h\|_{k+r}+\|v\|_{k+r}\|h\|_r),$$
$$\|D_w^2\Psi(\varepsilon,w)(\chi h,\chi h')\|_k\le C_k(\|h\|_{k+r}\|h'\|_r+\|h\|_r\|h'\|_{k+r}+\|v\|_{k+r}\|h\|_r\|h'\|_r)$$
for $|\varepsilon|<\varepsilon_1$, $\|v\|_{C^r}<\delta_1$, $w=w_0+\chi v$, with constants that do not depend on $\varepsilon$. By (4.2) the same is true for the right inverse $\psi=V_\varepsilon(v)$. $C^k$ norms and Sobolev norms are comparable with a loss of at most two derivatives. So for every sufficiently large integer $\ell$ there is $\delta_2>0$ such that the hypotheses of the Nash–Moser theorem hold for all $\Phi_\varepsilon$, $0<\varepsilon<\varepsilon_1$, *with the same constants*.
By Lemma 2 and (1.1), $\Psi(0,w_0)=-\gamma$ on $\overline\Omega$. $\Psi$ is continuous at $(0,w_0)$, so $\|\Phi_\varepsilon(0)\|_{H^{2\ell}}\to0$ as $\varepsilon\to0$. So for all small $\varepsilon>0$ there is $v_\varepsilon\in H^\infty(\mathbb R)$ with $|v_\varepsilon|_{3\ell}\le\delta_2$ and $\Phi_\varepsilon(v_\varepsilon)=0$.

Let $w_\varepsilon=w_0+\chi v_\varepsilon\in C^\infty[0,1]$ and $K=K_{\varepsilon,w_\varepsilon}$. The neighbourhood $\mathcal W$ contains a $C^k$ neighbourhood of $1$ for some $k$; we choose $\ell$ with $3\ell\ge k+4$. Then $\|w_\varepsilon\|_{k+2}$ is bounded and (2.1) gives $\|H_{\varepsilon,w_\varepsilon}-1\|_{k}=O(\varepsilon)$. So for small $\varepsilon$ we have $h_K\in\mathcal W$ and $p_H,q_H>0$: $K$ is a smooth body of revolution of positive curvature with $P_K\equiv\kappa_{d-1}$. By (3.1) $\mathcal M(\varepsilon,w_\varepsilon)=\kappa_{d-1}-\gamma\varepsilon^2$ on $\overline\Omega=[S_0^2,S_1^2]$,
that is, $M_K(u)=\kappa_{d-1}-\gamma\varepsilon^2$ if $S_0^2\le1-\langle u,e\rangle^2\le S_1^2$ (for $\langle u,e\rangle<0$ use $M_K(-u)=M_K(u)$). $\square$

## 6. The second-order equation in dimension 3

In this section $d=3$, $\rho_3(t)=\frac2\pi(1-t^2)^{-1/2}$, $q(S)=\frac1{1-S^2}$. Functions on intervals $(0,b)$, $b\le1$, are regarded as functions of $\log S$; $\theta=S\frac d{dS}$. "Smooth" and "$C^s$ on $(0,b']$" refer to the variable $\log S\in(-\infty,\log b']$. We consider functions $g\in C^1(0,b)$ such that
$$G:=\theta g\ \text{ is bounded and continuous on }(0,b']\text{ for every }b'<b .\tag{6.1}$$
Let $\mathcal Ah(S)=\mathbb E\,h(St)=\frac2\pi\int_0^1\frac{h(St)\,dt}{\sqrt{1-t^2}}$. $\mathcal A$ commutes with $\theta$. Put
$$\bar g=\mathcal Ag,\quad v=\theta\bar g=\mathcal AG,\quad W=g-\bar g,\quad D(S,\tau)=\bar g(S)-\bar g(S\tau)=\int_\tau^1v(S\tau')\frac{d\tau'}{\tau'},\quad\mathcal V(g)=\mathcal A(g^2)-\bar g^2=\operatorname{Var}_tg(St).$$

**The inverse of $\mathcal A$.** Let $\mathfrak k(\tau)=(1-\tau^2)^{-1/2}-1$, so $0\le\mathfrak k\le\tau^2(1-\tau^2)^{-1/2}$, $\mathfrak k'(\tau)=\tau(1-\tau^2)^{-3/2}$, $\int_0^1\mathfrak k\frac{d\tau}\tau=\log2$. For $h\in C^1(0,b)$ such that $\theta h$ grows at most like a power of $|\log S|$ as $S\to0$ let
$$\mathcal Bh(S)=h(S)+\int_0^1(\theta h)(S\tau)\,\mathfrak k(\tau)\frac{d\tau}\tau=h(S)+\int_0^1\big(h(S)-h(S\tau)\big)\mathfrak k'(\tau)\,d\tau .\tag{6.2}$$
(Integration by parts.) Then $\mathcal B\mathcal Ah=h$. Indeed $h-\mathcal Ah=\frac2\pi\int_0^1(\theta h)(Sz)\frac{\arcsin z}z\,dz$ by parts, and, with $z=\tau t$,
$$\int_0^1(\mathcal A\theta h)(S\tau)\mathfrak k(\tau)\frac{d\tau}\tau=\frac2\pi\int_0^1(\theta h)(Sz)\Big[\int_z^1\frac{\mathfrak k(\tau)\,d\tau}{\tau\sqrt{\tau^2-z^2}}\Big]dz,\qquad\int_z^1\frac{\mathfrak k(\tau)\,d\tau}{\tau\sqrt{\tau^2-z^2}}=\frac\pi{2z}-\frac{\arccos z}z=\frac{\arcsin z}z .$$
$\mathcal B$ *is injective on $C^1$ functions that vanish near $0$:* if $h\ne0$ is such a function, there is $S$ with $|h(S)|=\max_{(0,S]}|h|>0$; if $h(S)>0$, then $h(S)-h(S\tau)\ge0$, and (6.2) gives $\mathcal Bh(S)\ge h(S)>0$; similarly if $h(S)<0$.

**Lemma 5.** Let $g$ satisfy (6.1). Then
$$W(S)=\int_0^1v(S\tau)\mathfrak k(\tau)\frac{d\tau}\tau=\int_0^1D\,\mathfrak k'\,d\tau,\qquad\mathcal B\,\mathcal V(g)=W^2+\int_0^1D^2\mathfrak k'\,d\tau,\tag{6.3}$$
$$\tfrac12\,\theta\,\mathcal B\,\mathcal V(g)=W\,G-R,\qquad R(S):=\int_0^1D(S,\tau)\,v(S\tau)\,\mathfrak k'(\tau)\,d\tau=\iint v(S\alpha)v(S\beta)\,d\mu(\alpha,\beta),\tag{6.4}$$
*where $\mu$ is a positive measure on $\{0<\alpha<\beta<1\}$ of total mass $\log2$.*

*Proof.* The first formula is $g=\mathcal B\bar g$. For fixed $S$ put $c=\bar g(S)$. As $\mathcal B1=1$, $\mathcal B[(\bar g-c)^2](S)=\mathcal B[\bar g^2](S)-2cg(S)+c^2$; by the second form of (6.2) the left side is $-\int_0^1D^2\mathfrak k'd\tau$. So $\mathcal B\mathcal V(g)=g^2-\mathcal B[\bar g^2]=g^2-2cg+c^2+\int D^2\mathfrak k'$ at $S$. Differentiate: $\theta W=G-v$, $\theta_SD=v(S)-v(S\tau)$, so $\frac12\theta\mathcal B\mathcal V(g)=W(G-v)+\int_0^1D(v(S)-v(S\tau))\mathfrak k'd\tau=WG-Wv+vW-R$.
(The integrals converge: $D=O(|\log\tau|)$ and $v$ is Hölder continuous with every exponent $<\frac12$.) Inserting $D=\int_\tau^1v(S\tau')\frac{d\tau'}{\tau'}$ into $R$ we get $d\mu=1_{\tau<\tau'}\mathfrak k'(\tau)\frac{d\tau'}{\tau'}d\tau$ with $\alpha=\tau$, $\beta=\tau'$; its mass is $\int|\log\tau|\mathfrak k'd\tau=\int\mathfrak k\frac{d\tau}\tau=\log2$. $\square$

So, if $G>0$ on $(0,S)$, then $v>0$, $W>0$, $R>0$ at $S$. This is the source of all signs. We also note
$$R\le W\cdot\sup_{(0,S]}v\quad\text{if }v\ge0 .\tag{6.5}$$

**The equation as a Volterra equation.** Let $Q$ be a smooth function. For $W\ne0$ the equation $\frac12\theta\mathcal B\mathcal V(g)=\frac12\theta Q$ reads
$$G=\frac{\frac12\theta Q+R[G]}{W[G]},\qquad R[G],\ W[G]\ \text{given by (6.3), (6.4) with }v=\mathcal AG .\tag{6.6}$$
(a) *Continuation.* Let $G$ be bounded and continuous on $(0,b]$, $b<1$, let $W(b)>0$, and let (6.6) hold at $S=b$. Then $G$ can be continued in a unique way to a continuous function on $(0,b+h]$ that satisfies (6.6) on $[b,b+h]$, where $h>0$ depends only on bounds for $\sup|G|$, $W(b)^{-1}$, $b^{-1}$ and $\|\theta Q\|_{C^1}$ near $b$. In fact, consider the continuous continuations with $|G-G(b)|\le1$ on $[b,b+h]$. For them
$v$ is bounded and Hölder continuous (exponent $\frac14$) with uniform constants, so by (6.3), (6.4) the right side of (6.6) differs little from $G(b)$ on $[b,b+h]$. If $G_1,G_2$ are two of them, then $|\mathcal A(G_1-G_2)|\le C\sqrt h\sup|G_1-G_2|$ on $(0,b+h]$. So for small $h$ the right side of (6.6) defines a contraction.
(b) *Smoothness.* In the variable $\log S$ the operator $\mathcal A$ is the convolution with $\frac2\pi e^{-\xi}(1-e^{-2\xi})^{-1/2}$, $\xi>0$. So it maps $C^s$ to $C^{s'}$ for $s'<s+\frac12$ ($s'$ not an integer), and by (6.3), (6.4) $W$ and $R$ are linear and quadratic superpositions of dilates of $v$ with finite measures. Let $G$ be bounded and continuous on $(0,b]$, let all derivatives $\theta^jG$ be bounded on $(0,b_0]$, $b_0<b$, and let (6.6) hold on $[b_0',b]$, $b_0'<b_0$, with $W>0$ there and $Q\in C^\infty$.
If $G\in C^s$ on $(0,b]$, then $v,W,R\in C^{s'}$ on $(0,b]$, so $G\in C^{s'}$ by (6.6). Hence $G$ is smooth on $(0,b]$.

**Lemma 6 (start, all $d\ge3$).** Let $A=(\operatorname{Var}\log t)^{-1/2}$ for the density $\rho_d$. There are $s_0>0$ and a convergent series $g_*(z)=A\log z+\sum_{k\ge1}a_kz^{2k}$, $0<z<s_0$, with $\operatorname{Var}_tg_*(St)=\frac1{1-S^2}$ for $0<S<s_0$. If $s_0$ is small, then $\theta g_*>0$ and $W_*:=g_*-\mathbb E\,g_*(S\,\cdot)>0$ on $(0,s_0)$.

*Proof.* Let $\mu_s=\mathbb Et^s$, $c_{jk}=\operatorname{Cov}(t^{2j},t^{2k})\in[0,\mu_{2(j+k)}]$, $d_n=\operatorname{Cov}(\log t,t^{2n})$. The variance is $A^2\operatorname{Var}\log t+\sum_nS^{2n}\big(2Aa_nd_n+\sum_{j+k=n}a_ja_kc_{jk}\big)$. So we need
$$a_n=\frac1{2Ad_n}\Big(1-\sum_{j+k=n,\ j,k\ge1}a_ja_kc_{jk}\Big)\qquad(n\ge1).$$
$d_n/\mu_{2n}=(\log\mu)'(2n)-(\log\mu)'(0)$ increases with $n$, since $s\mapsto\log\mu_s$ is strictly convex; so $d_n\ge c\mu_{2n}$, $c>0$. Also $\mu_{2n}\ge c'4^{-n}$. Hence $|a_n|\le C\big(4^n+\sum_{j+k=n}|a_j||a_k|\big)$, and $\sum|a_n|\zeta^n$ is majorized by the solution $y(\zeta)$, $y(0)=0$, of $y=C(\frac{4\zeta}{1-4\zeta}+y^2)$, which is analytic at $\zeta=0$. As $S\to0$, $\theta g_*\to A$ and $W_*\to-A\,\mathbb E\log t>0$. $\square$

**Lemma 7 (global solution for $d=3$).** The function $g_*$ extends to a smooth function on $(0,1)$ with $\mathcal V(g_*)=q$, $G_*:=\theta g_*>0$ and $W_*>0$ on $(0,1)$.

*Proof.* Let $q_2=\mathcal Bq$. Since $\mathcal B[S^{2n}]=S^{2n}/\mu_{2n}$, $q_2=\sum_{n\ge0}S^{2n}/\mu_{2n}$, so $\theta q_2>0$. By Lemma 5 $G_*$ solves (6.6) with $Q=q_2$ on $(0,s_0)$. Let $b\le1$ be maximal such that $G_*$ extends to a continuous solution of (6.6) with $G_*>0$ on $(0,b)$. Suppose $b<1$. We have $W_*=\int_0^Sv_*(z)\mathfrak k(z/S)\frac{dz}z$, and $\mathfrak k$ is increasing, so for $\frac b2\le S<b$
$$W_*(S)\ge\int_0^{b/2}v_*(z)\,\mathfrak k(z/b)\,\frac{dz}z=:c_b>0 .$$
Let $G^\sharp(S)=\sup_{(0,S]}G_*$. By (6.5), (6.6) and $v_*=\mathcal AG_*\le\mathcal AG^\sharp$ (a nondecreasing function), for $\frac b2\le S<b$
$$G^\sharp(S)\le G^\sharp(\tfrac b2)+\sup_{S'\le b}\frac{\theta q_2(S')}{2c_b}+\mathcal AG^\sharp(S),\qquad\mathcal AG^\sharp(S)\le\tfrac13G^\sharp(\tfrac S2)+\tfrac23G^\sharp(S),$$
because $\frac2\pi\arcsin\frac12=\frac13$. As $G^\sharp(\frac S2)\le G^\sharp(\frac b2)$, we get $G^\sharp(S)\le4G^\sharp(\frac b2)+C$ with $C$ independent of $S<b$: $G_*$ is bounded on $(0,b)$. Then $v_*$ is Hölder continuous up to $b$, and by (6.6) $G_*$ extends continuously to $(0,b]$. By (a) it extends to a solution on $(0,b+h]$. Decreasing $h$ we have $W>0$; and $G_*>0$ there, because at a first zero of $G_*$ the right side of (6.6) would be positive. This contradicts the choice of $b$. So $b=1$.

By (b) $g_*$ is smooth on $(0,1)$. By (6.4) $\theta(\mathcal B\mathcal V(g_*)-\mathcal Bq)=0$ on $(0,1)$, and $\mathcal V(g_*)=q$ on $(0,s_0)$. So $\mathcal B(\mathcal V(g_*)-q)=0$, and $\mathcal V(g_*)-q$ vanishes near $0$. As $\mathcal B$ is injective, $\mathcal V(g_*)=q$. $\square$

**Lemma 8 (removing the singularity at $0$).** Let $0<S_0<S_1<1$. There is $g_0\in C^\infty[0,1]$, constant near $0$, that satisfies (1.1) for $d=3$, with $W_0>0$ on $[S_0,S_1]$.

*Proof.* Let $\sigma=\frac12S_0$, $\chi_0\in C^\infty(\mathbb R)$ nondecreasing, $\chi_0=0$ on $(-\infty,1]$, $\chi_0=1$ on $[2,\infty)$, and $\zeta\in C^\infty(\mathbb R)$, $\zeta=0$ for $S\le\frac32\sigma$, $\zeta=1$ for $S\ge S_0$. For $0<\varrho<\sigma/8$ put $G_\varrho(z)=\chi_0(z/\varrho)G_*(z)$, $g_\varrho(z)=\int_0^zG_\varrho\frac{dz'}{z'}$ (smooth, zero on $[0,\varrho]$), and
$$q_\varrho=(1-\zeta)\mathcal V(g_\varrho)+\zeta q,\qquad Q_\varrho=\mathcal Bq_\varrho .$$
*Claim: $\theta Q_\varrho\to\theta q_2$ uniformly on $[\sigma,S_1]$ as $\varrho\to0$.* The variance does not change if a constant is added. So $\mathcal V(g_\varrho)=\mathcal V(g_*+\delta_\varrho)$, where $\delta_\varrho=0$ for $z\ge2\varrho$ and $0\le\delta_\varrho\le C\log\frac{2\varrho}z$ for $z<2\varrho$. In
$$\mathcal V(g_*+\delta_\varrho)-q=\mathcal A(2g_*\delta_\varrho+\delta_\varrho^2)-2\bar g_*\mathcal A\delta_\varrho-(\mathcal A\delta_\varrho)^2,\qquad\mathcal Ah(S)=\frac2\pi\int_0^S\frac{h(z)\,dz}{\sqrt{S^2-z^2}},$$
the integrals run over $z\le2\varrho$; so for $4\varrho\le S\le S_1$ this difference and its $\theta$-derivatives are $O(\frac\varrho S|\log\varrho|)$. For $S\le4\varrho$ they are $O(1)$. The same bounds hold for $h_\varrho:=q_\varrho-q=(1-\zeta)(\mathcal V(g_\varrho)-q)$. So for $S\in[\sigma,S_1]$, by (6.2) and $\mathfrak k(\tau)\le\tau^2(1-\tau^2)^{-1/2}$,
$$|\theta Q_\varrho-\theta q_2|(S)=|\mathcal B\theta h_\varrho|(S)\le C\varrho|\log\varrho|+C\int_0^1\min\Big(1,\frac{\varrho|\log\varrho|}{S\tau}\Big)\frac{\tau\,d\tau}{\sqrt{1-\tau^2}}=O(\varrho|\log\varrho|).$$
*Solution with the new past.* For $S\le\frac32\sigma$ we have $q_\varrho=\mathcal V(g_\varrho)$, so by Lemma 5 $WG-R=\frac12\theta Q_\varrho$ for $G=G_\varrho$ on $(0,\frac32\sigma]$, and $W>0$ for $S>\varrho$ because $G_\varrho\ge0$. So (6.6) holds on $[\sigma,\frac32\sigma]$. Continue it by (a) to the right of $\frac32\sigma$ as a solution $G$ of (6.6) with $Q=Q_\varrho$. Let $\Delta=G-G_*$ and $\Delta^\sharp(S)=\sup_{[\sigma,S]}|\Delta|$. For $z<\sigma$ we have $\Delta=0$ if $z\ge2\varrho$ and $|\Delta|\le C$ if $z<2\varrho$. So, as long as $\Delta^\sharp\le1$,
$$|v-v_*|(S)=|\mathcal A\Delta|(S)\le C\min\Big(1,\frac\varrho S\Big)+C\int_\sigma^S\frac{\Delta^\sharp(z)\,dz}{\sqrt{S-z}}\qquad(0<S\le S_1;\text{ the last integral is nondecreasing in }S).$$
By (6.3), (6.4) (finite measures without mass at $\tau=0$ and at $\alpha=0$) $|W-W_*|$ and $|R-R_*|$ on $[\sigma,S]$ are at most $o(1)+C\int_\sigma^S\frac{\Delta^\sharp(z)dz}{\sqrt{S-z}}$, where $o(1)\to0$ as $\varrho\to0$. As $W_*$ is bounded from below on $[\sigma,S_1]$, (6.6) for $G$ and for $G_*$ gives
$$\Delta^\sharp(S)\le o(1)+C\int_\sigma^S\frac{\Delta^\sharp(z)\,dz}{\sqrt{S-z}},\qquad\text{hence}\qquad\Delta^\sharp(S)\le o(1),$$
as long as $\Delta^\sharp\le1$ and $W\ge\frac12W_*$. By (a) and continuity, for small $\varrho$ the solution $G$ exists on $(0,S_1']$ for a given $S_1'\in(S_1,1)$ (take $S_1'$ instead of $S_1$ above), with $W\ge\frac12W_*>0$ on $[\sigma,S_1']$. By (b) it is smooth ($G=G_\varrho$ on $(0,\frac32\sigma]$).

Let $g=\int_0^zG\frac{dz'}{z'}$. By (6.4) $\theta(\mathcal B\mathcal V(g)-\mathcal Bq_\varrho)=0$ on $(\sigma,S_1')$, and $\mathcal V(g)=q_\varrho$ on $(0,\frac32\sigma]$. So $\mathcal B(\mathcal V(g)-q_\varrho)=0$ on $(0,S_1']$, and by injectivity $\mathcal V(g)=q_\varrho$, which is $q$ on $[S_0,S_1']$. Let $g_0$ be a smooth function on $[0,1]$ with $g_0=g$ on $[0,S_1]$. $\square$

## 7. The second-order equation in dimensions 4, 5, 6

Write $\mathcal A_d$ for the averaging with the density $\rho_d$. From $\mathcal A_dh(S)=c_dS^{3-d}\int_0^S(S^2-z^2)^{\frac{d-4}2}h(z)dz$ one gets
$$\Big(1+\frac\theta{d-3}\Big)\mathcal A_d=\mathcal A_{d-2}\ (d\ge5),\qquad(1+\theta)\mathcal A_4=\mathrm{id}.\tag{7.1}$$
As before $q=(1-S^2)^{-1}$, $\mathcal V_d(g)=\mathcal A_d(g^2)-(\mathcal A_dg)^2$, and for the function in question $\bar g=\mathcal A_dg$, $v=\theta\bar g$, $W=g-\bar g$, $D=\bar g(S)-\bar g(S\tau)$. Let $\mathcal B_4=1+\theta$, $\mathcal B_6=(1+\theta)(1+\frac\theta3)$, $\mathcal B_5=\mathcal B(1+\frac\theta2)$; so $\mathcal B_d\mathcal A_d=\mathrm{id}$. Each $\mathcal B_d$ is injective on smooth functions that vanish near $0$. For fixed $S$ and $c=\bar g(S)$, as in Lemma 5, $\mathcal B_d\mathcal V_d(g)=g^2-\mathcal B_d[\bar g^2]=W^2-\mathcal B_d[(\bar g-c)^2](S)$. Therefore
$$\mathcal B_4\mathcal V_4(g)=W^2,\qquad\mathcal B_6\mathcal V_6(g)=W^2-\tfrac23v^2,\qquad\mathcal B_5\mathcal V_5(g)=W^2-\frac32\int_0^1\frac{\tau^3D(S,\tau)^2}{(1-\tau^2)^{5/2}}\,d\tau .\tag{7.2}$$
The first two are clear, since $(\bar g-c)^2$ vanishes at $S$ to second order. For $d=5$: $(1+\frac\theta2)(\bar g-c)^2=(\bar g-c)^2+(\bar g-c)v$ is $0$ at $S$ and $D^2-Dv(S\tau)$ at $S\tau$; so $\mathcal B_5[(\bar g-c)^2](S)=\int_0^1(Dv(S\tau)-D^2)\mathfrak k'd\tau$. As $\partial_\tau D=-v(S\tau)/\tau$, $\int_0^1Dv(S\tau)\mathfrak k'd\tau=\frac12\int_0^1D^2(\tau\mathfrak k')'d\tau$, and $\frac12(\tau\mathfrak k')'-\mathfrak k'=\frac32\tau^3(1-\tau^2)^{-5/2}$.

Let $q_2=\mathcal B_dq=\sum_{n\ge0}S^{2n}/\mu_{2n}\ge1$ ($\mu_s=\mathbb Et^s$). *So for a solution of $\mathcal V_d(g)=q$ we have $W^2\ge q_2\ge1$ if $d\in\{4,5,6\}$.*

**Lemma 9.** Let $d\in\{4,5,6\}$. The function $g_*$ of Lemma 6 extends to a smooth function on $(0,1)$ with $\mathcal V_d(g_*)=q$ and $W_*>0$. For $0<S_0<S_1<1$ there is $g_0\in C^\infty[0,1]$, constant near $0$, that satisfies (1.1), with $W_0>0$.

*Proof.* *Global solution.* $d=4$: $W=\sqrt{q_2}$ and $\theta\bar g=W$ by (7.1); so $g_*=\bar g+W$ is given by an integral. $d=6$: with $n=\mathcal A_4g$, (7.1) and (7.2) give the system
$$\theta\bar g=3(n-\bar g),\qquad\theta n=g-n,\qquad g=\bar g+\sqrt{q_2+6(n-\bar g)^2},\tag{7.3}$$
whose right side is smooth and grows at most linearly; so the solution that is given near $0$ by $g_*$ exists on $(0,1)$. $d=5$: the equation is
$$g=\bar g+\sqrt{q_2+\Gamma[g]},\qquad\Gamma[g]=\int_0^1(Dv(S\tau)-D^2)\mathfrak k'd\tau=\frac32\int_0^1\frac{\tau^3D^2}{(1-\tau^2)^{5/2}}d\tau\ge0,\qquad v=\theta\mathcal A_5g .\tag{7.4}$$
Here $v$ is the convolution (in $\log S$) of $g$ with the derivative of $c_5e^{-\xi}(1-e^{-2\xi})^{1/2}$, an integrable function which is $O(\xi^{-1/2})$ at $0$ and $O(e^{-\xi})$ at $\infty$; $D=\int_\tau^1v(S\tau')\frac{d\tau'}{\tau'}$; so $\Gamma[g]$ is a quadratic superposition of dilates of $v$ with a finite measure ($\int_0^1\tau^3(1-\tau^2)^{-5/2}\log^2\tau\,d\tau<\infty$). Therefore continuation and smoothness hold as in (a), (b) of Section 6, with (7.4) instead of (6.6) (the root is $\ge1$).
*A priori bound:* from $\mathcal V_5(g)=q$ and (7.1), $q+\frac12\theta q=(1+\frac\theta2)\mathcal V_5(g)=\mathcal A_3(g^2)-2\bar g\,\mathcal A_3g+\bar g^2=\mathcal A_3[(g-c)^2](S)$, $c=\bar g(S)$, and this is $\ge(\mathcal A_3g-\bar g)^2=\frac14v^2$. So $v$ is bounded on $(0,b)$ for every $b<1$, hence also $D/\log\tau$, $\Gamma[g]$, and, on $[\frac b2,b)$, $\bar g$ and $g$. So the solution can be continued to $(0,1)$. In all three cases the function so obtained satisfies $\mathcal B_d(\mathcal V_d(g_*)-q)=0$, hence $\mathcal V_d(g_*)=q$, and $W_*\ge1$.

*Removing the singularity.* As in Lemma 8: $\sigma,\zeta,G_\varrho$ as there, $g_\varrho=g_*-\int_\cdot^{2\varrho}(G_\varrho-G_*)\frac{dz}z$ for $z<2\varrho$, $g_\varrho=g_*$ for $z\ge2\varrho$ (so $g_\varrho$ is smooth and constant on $(0,\varrho]$), $q_\varrho=(1-\zeta)\mathcal V_d(g_\varrho)+\zeta q$, $Q_\varrho=\mathcal B_dq_\varrho$. The same estimates (the density $\rho_d$ is smooth at $t=0$) give $Q_\varrho\to q_2$ uniformly on $[\sigma,S_1]$, and
$|\mathcal A_d(g_\varrho-g_*)|+|\mathcal A_4(g_\varrho-g_*)|+|\theta\mathcal A_d(g_\varrho-g_*)|=O(\frac\varrho S)$ for $S\ge4\varrho$, while $\theta\mathcal A_d(g_\varrho-g_*)=\mathcal A_d(G_\varrho-G_*)=O(1)$ for all $S$. The function $g=g_\varrho$ on $(0,\frac32\sigma]$ solves $W^2=Q_\varrho$, (7.3), (7.4) respectively, with $q_2$ replaced by $Q_\varrho$, with the positive root (for small $\varrho$, on $[\sigma,\frac32\sigma]$). Continue it to the right as a solution. By the continuous dependence of the solutions of ordinary differential equations ($d=4,6$), or by the weakly singular Gronwall inequality for $g-g_*$ as in Lemma 8 ($d=5$), the solution exists on $(0,S_1']$ for small $\varrho$ and is uniformly close to $g_*$ on $[\sigma,S_1']$, $S_1<S_1'<1$.
It is smooth, $W>0$ on $[\sigma,S_1']$, and $\mathcal B_d(\mathcal V_d(g)-q_\varrho)=0$ on $(0,S_1']$, so $\mathcal V_d(g)=q_\varrho=q$ on $[S_0,S_1']$. $\square$

## 8. Proofs of Theorems 1 and 3

*Theorem 1.* Let $S_0=\sqrt{1-a_1^2}$, $S_1=\sqrt{1-a_0^2}$. By Lemma 8 ($d=3$) or Lemma 9 ($d=4,5,6$) there is $g_0$ with (1.1). Apply Theorem 2 with $\varepsilon=\big(2(\kappa_{d-1}-c_1)/|S^{d-2}|\big)^{1/2}$. $K$ is not a ball because $M_K\ne P_K$. $\square$

*Theorem 3.* Let $d=k+1\in\{3,\dots,6\}$, let $K_0\subset\mathbb R^d$ be a body of Theorem 1, and let $K\subset\mathbb R^n$ be the body of revolution about $\mathbb Re$ with the same meridian. (Its boundary is smooth and has positive curvature.) Let $\dim H=k$, and let $F\supset H$ be a subspace of dimension $k+1$ that contains $e$. The reflection $\pi_F$ in $F$ (identity on $F$, $-1$ on $F^\perp$) maps $K$ onto itself, so $K|F=K\cap F$, and this body is congruent to $K_0$. Therefore $\mathrm{vol}_k(K|H)=\mathrm{vol}_k((K\cap F)|H)=c_2$.
For $x=x'+x''$, $x'\in F$, $x''\in F^\perp$, the sections of $K$ by $H+x'\pm x''$ have equal volumes, so by the Brunn–Minkowski theorem the section by $H+x'$ is not smaller. So the maximum over $x\in\mathbb R^n$ is the maximum over $x\in F$, which is $M_{K_0}(u)$ for the unit normal $u\in F$ of $H$, and $|\langle u,e\rangle|=\sin\angle(e,H)$. $\square$

## 9. Numerical example in $\mathbb R^3$ (not part of the proof)

`code_A2/example_r3.py` solves (1.1) for $d=3$, $S_0=0.35$, $S_1=0.8$ (residual $10^{-8}$; $\min W_0=0.998$) and forms the bodies $K_{\varepsilon,w_0}$, for which $P_K=\pi$ exactly. The number $(\pi-M_K)/(\pi\varepsilon^2)$, computed directly from (F3), differs from $1$ on this range by at most $1.5\cdot10^{-3}$ for $\varepsilon=0.02$ and by at most $3.7\cdot10^{-4}$ for $\varepsilon=0.01$ (the ratio is $4$, as (3.1) predicts for an even function of $\varepsilon$).
After four correction steps for $\varepsilon=0.02$ the difference is at most $1.2\cdot10^{-6}$, also at 41 directions that were not used. So this body of constant brightness $\pi$ has maximal sections of area $\pi(1-4\cdot10^{-4})$ for all planes whose normal makes with the axis an angle whose sine is between $0.35$ and $0.8$, up to a relative error $1.2\cdot10^{-6}$ of the difference $c_2-c_1$. The density of its area measure lies in $[0.27,1.73]$, so it is convex. `code_A2/check_limit.py` checks (6.2)–(6.4), (7.2) and the a priori bound for $d=5$ in 40-digit arithmetic at $S=\frac12$. `code_A2/check_second_order.py` checks both formulas of Lemma 2 for $d=3,4,5,6$ with the test function $w=y^3-2y^5$: agreement in 9 and in 5 digits. `code_A2/check_linearization.py` compares the formula for $D_w\mathcal M$ in the proof of Lemma 3 (with the kernels $k_\pm$) with a difference quotient of $M_K$ for $d=3,5$: agreement in 9 digits.

## 10. Remarks

1. *Dimensions $d\ge7$.* Theorem 2 and Lemma 6 hold for all $d$. For even $d$ (1.1) is a system of ordinary differential equations, which can be continued as long as $W\ne0$; numerically (`code_A2/even_dimensions.py`) $W_*^2\ge q_2$ for $0<S\le0.97$ and $d=8,10,12,16,20$. We have no proof for all $d$, so nothing is claimed for $d\ge7$.
   For $d=4$ Theorem 1 is Theorem 1 of `constructor_A.md`; the two proofs are independent of each other.
2. *What this says about N110.* Also in $\mathbb R^3$, and also for smooth bodies near the ball, uniqueness cannot be proved from the directions of a compact set that avoids $\pm e$ and $e^\perp$ alone. For bodies of revolution the obstruction is at $\pm e$ and $e^\perp$ only (Proposition 2 of `constructor_A.md`). In the language of the second-order problem let $V_\varphi(u)=\int_{C_u}(\partial_u\varphi-m_u)^2$, $C_u=S^{d-1}\cap u^\perp$, $m_u$ the mean value of $\partial_u\varphi$ on $C_u$; Lemma V says that smooth odd $\varphi$ with $V_\varphi=$ const are linear. For $3\le d\le6$ let $F$ be odd with $F'=g_*$ on $(0,1)$ (Lemmas 7, 9). Then $\varphi=F(\langle\cdot,e\rangle)$ is smooth outside $\{\pm e\}\cup e^\perp$, it is not linear, and $V_\varphi(u)$ is the same positive constant for all $u\notin\{\pm e\}\cup e^\perp$. So in Lemma V the smoothness of $\varphi$ at the poles and at the equator is essential.
3. Lemma V and N110 stay open. The attacks (1)–(3) of the task are discussed in Section 8 of `constructor_A.md`.

## 11. Literature and novelty

* [NRZ13]: "in any dimension $d\ge3$, it is not even known whether the conditions $M_K\equiv c_1$, $P_K\equiv c_2$ are incompatible for $c_1<c_2$." The survey [ANRY] (Problem 1) states the question for $\mathbb R^3$. We found no statement about the two conditions on a part of the sphere (search on 22 December 2026).
* [NRZ14] constructs in every dimension $d\ge3$ bodies of revolution with $M_K$ constant which are not balls. Their brightness is not constant (it would give a ball, since $M_K=P_K$ for $u\perp e$).
* J. Haddad, D. Ryabogin, *On convex bodies with constant non-central sections*, arXiv:2605.00299 (2026), use dynamical systems for section problems of bodies of revolution in $\mathbb R^4$ (sections tangent to a ball, no condition on projections).
* The formulas for $K_H$, $A_H$ and (F5) are from [CSP], where the Nash–Moser theorem was used for the uniqueness question N109. New here: the limiting equation (1.1), its positivity ($W>0$), and the right inverse that is uniform in the small lag.

Verdict: Theorems 1, 2, 3 NEW AS FAR AS WE CAN TELL.

## 12. Steps an auditor should attack hardest

1. Lemma 2 (second-order expansion; sign and size of the lag) and the formula (4.1). Numerical tests: Section 9.
2. Lemma 4, Step 2: the contraction with constants uniform in $0<\varepsilon<\varepsilon_1$ for every $j$ ($\varepsilon_1$ does not depend on $j$), and Step 4: that every lower-order term contains the factor $\varepsilon$.
3. Section 5: uniformity of the constants in $\varepsilon$, and the form of the theorem of [SR89].
4. (6.4) and the bound (6.5); the a priori bound in Lemma 7.
5. Lemma 8: the comparison with $g_*$ near $z=0$ and the passage from (6.6) to $\mathcal V(g)=q_\varrho$ (injectivity of $\mathcal B$).
6. (7.2) for $d=5$, and the a priori bound for $v$.

## 13. Proposed text for the sheet N110 (section "Our progress"; it replaces the text proposed in `constructor_A.md`)

```latex
\item[(iv)] \emph{Almost all directions.} The two conditions are compatible with $c_1<c_2$ outside a set of directions of arbitrarily small measure, also in $\R^3$. Let $3\le d\le6$, $e\in S^{d-1}$, $0<a_0<a_1<1$, and let $c_2$ be the volume of the unit ball of $\R^{d-1}$. For every $c_1<c_2$ close enough to $c_2$ there are convex
bodies of revolution $K\subset\R^d$ with the axis $\R e$, not balls, with $C^\infty$ boundary, close to the unit ball in $C^\infty$, such that $P_K\equiv c_2$ on $S^{d-1}$ and $M_K(u)=c_1$ for all $u$
with $a_0\le|\langle u,e\rangle|\le a_1$. For $u=\pm e$ and $u\perp e$ one has $M_K(u)=P_K(u)$ for every body of revolution, so these directions cannot be included. In $\R^n$, $n>k$, the same holds for sections and projections
of dimension $k$, $2\le k\le5$. \emph{Idea of the proof.} The odd part of $(\text{principal radius})^{d-1}$ as a function of the latitude of the normal is free if $P_K$ is constant. For bodies at the distance $\varepsilon$ from
the ball, $M_K=c_2-\varepsilon^2(\cdots)$, and the second-order coefficient is constant if $\operatorname{Var}_t g(St)=(1-S^2)^{-1}$, where $t\in[0,1]$ has a density proportional to $(1-t^2)^{(d-4)/2}$. This Volterra equation has a solution $g$ on
$0<S<1$ for which $W(S)=g(S)-\operatorname{E}g(St)$ has no zero. $\varepsilon W$ is, up to a factor, the difference of the latitudes of the normals at the two ends of the largest section; since it does not vanish, the linearization of the exact equation is a difference equation with
a step of order $\varepsilon$ in a fixed direction, with a right inverse that is bounded uniformly in $\varepsilon$, and the Nash--Moser theorem gives exact solutions. The question itself, and \emph{Lemma V}, stay open.
```

Bibliography: [ANRY] M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *Analysis and geometry near the unit ball: proofs, counterexamples and open questions* (survey, 2023). [Ham82] R. S. Hamilton, *The inverse function theorem of Nash and Moser*, Bull. Amer. Math. Soc. 7 (1982), 65–222. [NRZ13] F. Nazarov, D. Ryabogin, A. Zvavitch, *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*, Mathematika 59 (2013), 213–221. [NRZ14] F. Nazarov, D. Ryabogin, A. Zvavitch, *An asymmetric convex body with maximal sections of constant volume*, J. Amer. Math. Soc. 27 (2014), 43–68. [SR89] X. Saint Raymond, *A simple Nash–Moser implicit function theorem*, Enseign. Math. (2) 35 (1989), 217–226.

## 14. Code

In `code_A2/`, each with its output: `check_second_order.py` (Lemma 2), `check_linearization.py` (Lemma 3), `check_limit.py` (formulas (6.2)–(6.4), (7.2)), `example_r3.py` (the example of Section 9), `even_dimensions.py` (Remark 1). They are evidence, not part of the proof.

# Errata after the audit (22 December 2026; appended by the recorder, the text above is unchanged)

The hostile audit (`audit_hostile_A2.md`) and the blind reconstruction (`blind_reconstruction_A2.md`) found all claims VALID. No proof changes. The audit required E1–E4.

* **E1 (title, first paragraph, Section 13: "almost all directions").** This means: all directions outside a set of positive but arbitrarily small measure. It does not mean: all directions outside a null set. If $K$ is a body of revolution with $P_K\equiv c_2$ and $M_K=c_1<c_2$ in some direction, then $M_K\ne c_1$ in neighbourhoods of $\pm e$ and of $e^\perp$, because $M_K$ is continuous and $M_K=P_K$ at $\pm e$ and on $e^\perp$.
* **E2 (Section 10, Remark 2).** Two sentences say more than is proved. (a) "For bodies of revolution the obstruction is at $\pm e$ and $e^\perp$ only": proved is, for $3\le d\le6$, that the directions of a compact set that avoids $\pm e$ and $e^\perp$ give no obstruction near the ball. (b) "So in Lemma V the smoothness of $\varphi$ at the poles and at the equator is essential": the example is singular at both sets at the same time. It shows only that Lemma V becomes false if smoothness, and the equation $V_\varphi=$ const, are required only outside $\{\pm e\}\cup e^\perp$. Neither sentence is used on the sheet.
* **E3 (Section 5).** A self-contained proof of the Nash–Moser theorem in the form used here is in `supplement_A2.md`, which the audit checked. It covers the case, needed here, that $\Phi$ is defined only for $|v|_{3\ell}<\delta_2$ (in [SR89] the map is defined on all of $H^\infty(\mathbb R^n)$). With it the proof does not depend on the exact wording of [SR89], whose complete text was not available to the auditor.
* **E4 (Section 13).** The proposed text was written before the part on $\mathbb R^4$ was recorded. The text on the sheet is the one accepted by the audit (`audit_hostile_A2.md`, Section 7), with the wording of E1.
* **E5 (small points without consequence).** Proof of Lemma 7: in $G^\sharp(S)\le4G^\sharp(\frac b2)+C$ the constant $C$ is three times the second term of the inequality before it. Proof of Theorem 3: instead of the Brunn–Minkowski theorem one can use the inclusion $K\cap(H+x'+x'')-x''\subset K\cap(H+x')$; the translation by $-x''$ does not change the height and does not increase the distance from the axis.

Curated by Paata Ivanisvili

# Level 2 hints for the blind reconstruction (problem N109): definitions, reductions and statements of the intermediate results

No proofs and no reasons are given here. The final statements are Theorem 1 and Theorem 2 of `blind_statements_A.md`.

## 1. Profile functions

$d\ge3$, $e$ a unit vector, $m=\frac{d-2}2$, $\kappa$ = volume of the unit ball of $\mathbb R^{d-2}$, $\|\cdot\|_k$ = $C^k$ norm. A body of revolution about $\mathbb Re$ is described by
$H\in C^\infty[-1,1]$, $h_K(v)=H(\langle v,e\rangle)$; it is denoted $K_H$. Put
$$p_H=H-yH',\quad q_H=p_H+(1-y^2)H'',\quad X_H=yH+(1-y^2)H'.$$
If $p_H,q_H>0$, the boundary point with outer normal $ye+\sqrt{1-y^2}\,\omega$ is $X_H(y)e+\sqrt{1-y^2}\,p_H(y)\omega$, and the principal radii of curvature are $p_H$ ($d-2$ times) and $q_H$.

**Lemma 1.2.** Let $p_{H_i},q_{H_i}>0$. If $p_{H_1}^{d-1}(y)+p_{H_1}^{d-1}(-y)=p_{H_2}^{d-1}(y)+p_{H_2}^{d-1}(-y)$ on $[-1,1]$, then $P_{K_{H_1}}\equiv P_{K_{H_2}}$, and for $u\perp e$ the sections of the two bodies by $u^\perp$ have the
same volume.

For $x\in(0,1]$, $\tau\in\mathbb R$:
$$N_H(x,\tau,y)=x(1-y^2)p_H(y)^2-(1-x)(\tau-X_H(y))^2,\qquad A_H(x,\tau)=\kappa x^{\frac{1-d}2}\int_{-1}^1N_H(x,\tau,y)_+^m\,q_H(y)\,dy .$$

**Lemma 1.3.** If $s=\langle u,e\rangle\in[0,1)$ and $x=1-s^2$, then $\mathrm{vol}_{d-1}(K_H\cap(u^\perp+s\tau u))=A_H(x,\tau)$.

**Lemma 1.4.** There are $\tau_*\in(0,\frac14)$ and a neighbourhood $\mathcal N$ of $1$ in some $C^{r_0}[-1,1]$ such that for $H\in\mathcal N\cap C^\infty$ and $(x,\tau)\in R=[\frac18,1]\times[-\tau_*,\tau_*]$:
$\{y\in[-1,1]:N_H(x,\tau,y)>0\}=(-y_-,y_+)$ with $y_\pm=y_\pm^H(x,\tau)\in[\frac14,1]$, $\pm\partial_yN_H<-\frac14$ for $\pm y\in[\frac14,1]$, $y^H_\pm(1,\tau)=1$, $y_\pm^H\in C^\infty(R)$;
$D_H(x,\tau)=\int_{-y_-}^{y_+}N_H^{m-1}(\tau-X_H)q_H\,dy$ is $C^\infty$ on $R$, $\partial_\tau D_H>0$, and has for each $x$ exactly one zero $\tau_H(x)\in(-\tau_*,\tau_*)$, $\tau_H\in C^\infty[\frac18,1]$;
if $s=\langle u,e\rangle\in[0,1)$, $x=1-s^2\ge\frac18$, then $M_{K_H}(u)=A_H(x,\tau_H(x))$;
the maps $H\mapsto y_\pm^H,A_H,D_H,\tau_H$ are smooth tame; and $x\mapsto y_\pm^H(x,\tau_H(x))$ is increasing with derivative $\ge\frac14$, with image containing $[\frac25,1]$ (for $H=1$ it is $\sqrt x$, and $\tau_1=0$).

**Lemma 1.5.** For $H\in\mathcal N\cap C^\infty$, $G\in C^\infty[-1,1]$, $(x,\tau)\in R$:
$\ \frac d{dr}\big|_{r=0}A_{H+rG}(x,\tau)=2m\kappa x^{\frac{3-d}2}\int_{-y_-}^{y_+}N_H^{m-1}p_Hq_H\,G\,dy$.

## 2. The free function $\zeta$ and the space of flat functions

$y_0\in(\frac12,1)$, $I=[y_0,1]$, $\mathcal E=\{\zeta\in C^\infty(I):\zeta^{(j)}(y_0)=0\ \forall j\ge0\}$ (graded by the $C^k$ norms). $O\zeta$ = the odd function on $[-1,1]$ equal to $\zeta$ on $I$ and $0$ on $[0,y_0]$. For $H_1\in\mathcal N\cap C^\infty$, $p_1=p_{H_1}$ and small
$\zeta\in\mathcal E$:
$$p_\zeta=\big(p_1^{d-1}+O\zeta\big)^{\frac1{d-1}},\qquad H_\zeta(y)=H_1(y)-y\int_0^y\frac{p_\zeta(t)-p_1(t)}{t^2}dt,\qquad K_\zeta=K_{H_\zeta},\ K_0=K_{H_1}.$$

**Lemma 2.1.** $H_\zeta=H_1$ on $[-y_0,y_0]$; $p_{H_\zeta}=p_\zeta$; $\zeta\mapsto H_\zeta$ is smooth tame; $P_{K_\zeta}\equiv P_{K_0}$ and $M_{K_\zeta}(u)=M_{K_0}(u)$ for $u\perp e$; the derivative of $\zeta\mapsto H_\zeta$ in the direction $\eta$ is
$G_\eta(\pm y)=\mp y\int_{y_0}^y\frac{\eta(t)\,dt}{(d-1)p_\zeta(\pm t)^{d-2}t^2}$ for $y\in I$ and $0$ on $[-y_0,y_0]$.

**Condition (C)** (on $H_1$, $y_0$): there is $x_0\in(\frac18,1)$ with $y_+^{H_1}(x_0,\tau_{H_1}(x_0))=y_-^{H_1}(x_0,\tau_{H_1}(x_0))=y_0$.

Write $\tau_\zeta=\tau_{H_\zeta}$, $y^\zeta_\pm(x)=y_\pm^{H_\zeta}(x,\tau_\zeta(x))$.

**Lemma 2.2.** Assume (C), $\mathcal N$ small. For small $\zeta\in\mathcal E$: $M_{K_\zeta}(u)=M_{K_0}(u)$ whenever $1-\langle u,e\rangle^2\le x_0$, and $\tau_\zeta=\tau_0$, $y_\pm^\zeta=y_\pm^0$ on $[\frac18,x_0]$.

$\mathcal F=\{f\in C^\infty[x_0,1]:f$ flat at $x_0$, $f(1)=0\}$, $\ \mathcal M(\zeta)(x)=A_{H_\zeta}(x,\tau_\zeta(x))-A_{H_1}(x,\tau_0(x))$ for $x\in[x_0,1]$.

**Lemma 2.3.** Assume (C). On a neighbourhood $U$ of $0$ in $\mathcal E$ the map $\mathcal M:U\to\mathcal F$ is smooth tame, and
$$D\mathcal M(\zeta)\eta(x)=2m\kappa x^{\frac{3-d}2}\int_{-y^\zeta_-(x)}^{y^\zeta_+(x)}N_{H_\zeta}(x,\tau_\zeta(x),y)^{m-1}p_{H_\zeta}q_{H_\zeta}G_\eta\,dy .$$

## 3. The functional equation

$I^\alpha f(y)=\frac1{\Gamma(\alpha)}\int_{y_0}^y(y-t)^{\alpha-1}f(t)dt$ on $\mathcal E$ (a bijection of $\mathcal E$).

**Lemma 3.1.** Let $\alpha>0$, $k\in C^\infty(\Lambda\times J)$ ($\Lambda$ a compact parameter rectangle, $J$ an interval). There is $\varkappa=\varkappa[k]\in C^\infty(\Lambda\times J\times J)$, depending linearly and tamely on $k$ and not on $y_0$, such that for $[y_0,Y]\subset J$, $\eta$ flat at $y_0$ and $E=I^\alpha\eta$
$$\frac1{\Gamma(\alpha)}\int_{y_0}^Yk(\lambda,t)(Y-t)^{\alpha-1}\eta(t)dt=k(\lambda,Y)E(Y)+\int_{y_0}^Y\varkappa(\lambda,Y,t)E(t)dt;\qquad\varkappa(\lambda,Y,Y)=-\alpha\,\partial_tk(\lambda,Y).$$

For $\zeta\in U$, $H=H_\zeta$, $N(x,y)=N_H(x,\tau_\zeta(x),y)$, $y_\pm=y_\pm^\zeta(x)$, define $Q_\pm>0$ by $N(x,\pm y)=(y_\pm(x)-y)Q_\pm(x,y)$ and, for $t\in[\frac38,1]$,
$$k_\pm(x,t)=\frac{\Gamma(m+1)}{(d-1)p_H(\pm t)^{d-2}t^2}\int_0^1(1-\theta)^{m-1}\big[Q_\pm^{m-1}(x,y)\,(p_Hq_H)(\pm y)\,y\big]_{y=t+\theta(y_\pm-t)}d\theta,\qquad\varkappa_\pm(x,t)=\varkappa[k_\pm](x,y_\pm(x),t)\ \ (\alpha=m+1).$$
For $z\in[\frac25,1]$ let $x=x(z)$ be the solution of $y_-(x)=z$, and
$$T(z)=y_+(x),\quad\nu(z)=\frac{k_-(x,z)}{k_+(x,T(z))},\quad L_1(z,t)=-\frac{\varkappa_+(x,t)}{k_+(x,T(z))},\quad L_2(z,t)=\frac{\varkappa_-(x,t)}{k_+(x,T(z))}.$$

**Lemma 3.2.** Let $\zeta\in U$, $\eta\in\mathcal E$, $E=I^{m+1}\eta$, $f\in\mathcal F$. Then $D\mathcal M(\zeta)\eta=f$ if and only if on $I$
$$E(T(z))=\nu(z)E(z)+\int_{y_0}^{T(z)}L_1(z,t)E(t)dt+\int_{y_0}^zL_2(z,t)E(t)dt+\tilde f(z),\qquad\tilde f(z)=-\frac{f(x)x^{\frac{d-3}2}}{2m\kappa\,k_+(x,T(z))}.$$
Moreover $T(y_0)=y_0$, $T(1)=1$, $\nu(1)=1$, $(L_1+L_2)(1,t)=0$ for $t\in I$; $T_\zeta$ has the same Taylor series at $y_0$ as $T_0$, and $\nu_\zeta(y_0)=\nu_0(y_0)$; $\zeta\mapsto(T,\nu,L_1,L_2)$ is smooth tame. The statements at $z=1$ hold for $H_1$ (with $\zeta=0$) and
every $y_0\in(\frac12,1)$ also without (C).

## 4. The linear problem

Quadruples $\mathfrak p=(T,\nu,L_1,L_2)$ of $C^\infty$ functions on $I$ and $I\times I$, $L=L_1(z,t)1_{t<T(z)}+L_2(z,t)1_{t<z}$, $\mathbf LE(z)=\int_IL(z,t)E(t)dt$, $[\mathfrak p]_k=1+$ sum of the $C^k$ norms.
(A1) $T(y_0)=y_0$, $T(1)=1$, $T(z)>z$ on $(y_0,1)$, $T'>0$, $T'(y_0)=1$, $T''(y_0)>0$, $T'(1)<1$. (A2) $\nu>0$, $\nu(y_0)>1$, $\nu(1)=1$. (A3) $(L_1+L_2)(1,\cdot)=0$ on $I$.
(A4) for $z\in[y_0,1)$: $\ \big(\frac{1-T(z)}{1-z}\big)^{1/2}+(1-z)^{-1/2}\int_I|L(z,t)|(1-t)^{1/2}dt<\nu(z)$.

**Proposition 4.1.** Let $\mathfrak p_0$ satisfy (A1)–(A4). There is $\delta>0$ such that for all $\mathfrak p$ with $\|\mathfrak p-\mathfrak p_0\|_{C^3}<\delta$, $T(y_0)=y_0$, $T'(y_0)=1$, $T(1)=1$, $\nu(1)=1$ and (A3):
(a) for $c\in\mathbb R$ and $f\in C^\infty(I)$ with $f(1)=0$ there is exactly one $E\in C^\infty(I)$ with $E\circ T=\nu E+\mathbf LE+f$, $E(1)=c$; (b) if $f$ is flat at $y_0$, so is $E$;
(c) $\|E\|_k\le C_k(\|f\|_k+[\mathfrak p]_{k+1}(|c|+\|f\|_1))$ for $k\ge1$, with $C_k$ independent of $\mathfrak p$.

## 5. The body $K_1$ and the polynomial profile

For even $A$: $\bar A(z)=\int_{-z}^zA(y)(z^2-y^2)^{m-1}dy\big/\int_{-z}^z(z^2-y^2)^{m-1}dy$; for $A=y^{2j}$, $\bar A=c_jz^{2j}$, $c_j=\prod_{i<j}\frac{2i+1}{2i+d-1}$.

**Lemma 5.1.** Let $a$ be an odd polynomial, $A=a'$, $H=1+\varepsilon a$. For the functions $T_\varepsilon,\nu_\varepsilon$ of $H$ (with $\zeta=0$), in $C^\infty[\frac25,1]$ as $\varepsilon\to0$:
$$T_\varepsilon(z)=z-2\varepsilon(1-z^2)(A-\bar A)+O(\varepsilon^2),\qquad\nu_\varepsilon(z)=1-2\varepsilon(1-z^2)\Big(mA'+\frac{A-\bar A}z\Big)+O(\varepsilon^2).$$

Profile: $\delta_*(w)=w(w-1)^2(w-\frac45)$ for $d=3$, $\delta_*(w)=w^2(w-1)^2$ for $d\ge5$; $\delta_*=\sum\delta_jw^j$, $\beta_*=\sum\frac{\delta_j}{1-c_j}w^j$, $\bar\beta_*=\beta_*-\delta_*$. Then
$$\sigma_d:=\bar\beta_*'(1)>0:\qquad\sigma_3=\frac{184}{25575},\qquad\sigma_d=\frac{6D(D-3)(D+1)(D+2)(D+5)}{(D-1)(D+3)(D+7)(D^2+7D+15)(D^2+6D+15)},\ D=d-1\ge4 .$$

**Proposition 5.2.** Let $d\ge3$, $d\neq4$. There are $y_0\in(\frac12,1)$, $\varepsilon_0>0$ and, for $0<\varepsilon<\varepsilon_0$, small numbers $\mu(\varepsilon),\lambda(\varepsilon)\to0$ such that with
$$a_\varepsilon(y)=-\int_0^y\Big[\beta_*\Big(\frac{t^2}{y_0^2(1+\mu)}\Big)+\lambda t^2\Big]dt,\qquad H_1=1+\varepsilon a_\varepsilon,$$
$H_1\in\mathcal N$, condition (C) holds, the quadruple $(T,\nu,L_1,L_2)$ of $H_1$ (with $\zeta=0$) satisfies (A1)–(A4) on $I=[y_0,1]$, and $a_\varepsilon'$ is not constant on $[0,y_0]$.

## 6. Last step

Theorem 1 is obtained from the statements above for the map $\Phi(\zeta)=(\mathcal M(\zeta),(I^{m+1}\zeta)(1))$, $\Phi:U\to\mathcal F\times\mathbb R$, with the inverse function theorem of Nash and Moser in the form of R. S. Hamilton (Bull. Amer. Math. Soc. 7 (1982), 65–222, Part III, Theorem 1.1.1, and
Part II, Theorem 3.1.1). Theorem 2 is independent of sections 1–4 except for Lemma 3.1; in it $A=a'=\beta_*(y^2/y_0^2)$ with the profile for $d=3$, and $b(y)=\mathrm{sign}(y)\psi(y^2)$ with $\psi$ flat at $y_0^2$ and zero on $[0,y_0^2]$.

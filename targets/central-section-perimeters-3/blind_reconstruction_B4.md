Curated by Paata Ivanisvili

# Blind reconstruction B4 (second reader, level 2): constant perimeters of central sections, the global theorem (N114)

22 December 2026, FINAL VERSION, 13:02 PT (first version 12:53 PT). Statement: `blind_statements_A4.md` (md5 94a0a05d0d1672342c83fc1cb11e44db); hints: `blind_hints_A4.md` (md5 9fc4c6ab0b2eabd2b1d00bc1477f7183), opened at the start (level 2 from the start).

## Verdict

| Claim | Verdict | Proof |
|---|---|---|
| **Theorem A4.** An origin-symmetric convex body in $\mathbb R^3$ whose central sections all have the same perimeter is a ball. | **VALID**, own complete proof, computer-assisted | Sections 1–6 |
| (I) identities for smooth bodies and the total identity (3.3) | VALID, by hand; tested numerically | Sections 2, 3 |
| (P+) planar upper bound for $A_\theta(\varphi)$ | VALID, by hand (calibration); a table of $\log D$ in ball arithmetic | Lemma 4.1 |
| (P−) planar lower bound for $A_\theta(\varphi)$ | VALID; reduction to at most two vertices by hand, then interval arithmetic | Lemma 4.2, `verify_lower.cpp` |
| (F) pointwise inequalities $L_0\ge2^{-9}X$, $L_1\ge0$, $L_2\ge0$ | VALID, interval arithmetic | Proposition 5.1, `verify_point.cpp` |
| (E) end of the proof for bodies that are not smooth | VALID, by hand | Section 6 |

The multipliers, the planar bounds and the programs are my own.

**Read:** the two files above; `constructor_A.md` [A1], `constructor_A2.md` [A2], `constructor_A3.md` [A3]; the sheet N114; the rules. **Not opened:** `constructor_A4.md`, `NOTE_A4.md`, `ERRATA_A4.md`, `PLANAR_*.md`, `Q_CHECK.md`, all audits, all other blind files on A4, and the folders `code_A4`, `code_PL`, `code_PU`, `code_Q2`, `code_audit_A4`. *Disclosure:* at 11:44 PT I listed the running processes in order to see the load of the machine; the list showed command lines of programs of other readers (file names and a few numbers). I did not use them.

## 0. Notation

After a scaling $\mathrm{per}_K\equiv2\pi$. $p=\|\cdot\|_K$, $\rho=1/p$ on $S^2$ (radial function), $y=\log\rho$, $v=\nabla y$, $x=|v|$, $X=x^2$, $H=\nabla^2y$, $g$ the metric, $J$ the rotation by $\pi/2$ in $\theta^\perp$,
$$Q=g+v\otimes v-H=\rho\,(\nabla^2p+pg).$$
For smooth $K$ convexity means $Q\ge0$. $C_u=S^2\cap u^\perp$. For $\theta\in C_u$ let $\tau$ be a unit tangent vector of $C_u$ at $\theta$ and $n\in\{u,-u\}$ such that $(\tau,n)$ is positively oriented in $\theta^\perp$. Put
$$a=\langle v,\tau\rangle,\quad b=\langle v,n\rangle,\quad s=\sqrt{1+a^2},\qquad a^2+b^2=X .$$
Let $e_1=v/|v|$, $e_2=Je_1$, and let $\psi$ be the angle of $\tau$: $\tau=(C,S)$, $n=(-S,C)$, $C=\cos\psi$, $S=\sin\psi$; so $a=xC$, $b=-xS$. Functions of $(\theta,u)$ that do not change under $(\tau,n)\to(-\tau,-n)$ are functions of $u\in C_\theta$, or functions of $\psi$ with period $\pi$. $\langle G\rangle$ is the mean over $\psi$, and $|D|e^{2ij\psi}=2|j|e^{2ij\psi}$. $R$ is the Funk transform, $\mathcal Cb=\frac12\int|\langle\cdot,u\rangle|b(u)d\sigma(u)$ the cosine transform. For functions $f(y)$ or $f(\rho)$, $f'=\partial_yf=\rho\,\partial_\rho f$. $T=\rho-1$.

$(r,\varphi)$ are polar coordinates around $\theta$: the point $\cos r\,\theta+\sin r\,\tau_\varphi$, where $\tau_\varphi$ has the angle $\varphi$ with $e_1$. For an even Lipschitz function $w$ let
$$A^w_\theta(\varphi)=\int_{-\pi/2}^{\pi/2}\bigl(w(r,\varphi)-w(\theta)\bigr)\frac{dr}{|\sin r|},\qquad A_\theta=A^{\rho}_\theta .$$

## 1. A priori bounds

For $0<d\le\sqrt{\pi^2/4-1}$ let $h_d=\sqrt{\pi^2/4-d^2}\ge1$, let $\alpha=\alpha(d)\in[0,\frac\pi2]$ be the solution of $\alpha+\cos\alpha=\frac\pi{2h_d}$, $m(d)=h_d\sin\alpha$ and $D(d)=(d^{-2}+m(d)^{-2})^{-1/2}$. As $\alpha+\cos\alpha$ is increasing, $\alpha(d)$ increases with $d$; $m=\frac{\pi\sin\alpha}{2(\alpha+\cos\alpha)}$ increases with $\alpha$, because $\cos\alpha(\alpha+\cos\alpha)-\sin\alpha(1-\sin\alpha)=\alpha\cos\alpha+1-\sin\alpha>0$. So $m$ and $D$ are increasing.

**Lemma 1.1.** Let $\mathrm{per}_K\equiv2\pi$.
(a) If $W\in\partial K$, $|W|=d$, and $e\perp W$ is a unit vector, then $d^2+\rho(e)^2\le\frac{\pi^2}4$. Moreover $\rho\le M_0:=\sqrt{\pi^2/4-1}=1.21136\ldots$
(b) In the situation of (a) $\rho(e)\ge m(d)$. Hence $K$, and every plane section of $K$ through $0$ and $W$, contains the ball, respectively the disc, of radius $D(d)$ with centre $0$.
(c) If $K$ is not the unit ball, then $K$ contains the ball of radius $0.577$.
(d) Let $v\perp\theta$ be a vector such that the plane $\{z:\langle z,\theta-v\rangle=\rho(\theta)\}$ supports $K$ at $\rho(\theta)\theta$. Then $|v|\le x_{\max}(\rho(\theta))$, $x_{\max}(\rho)=\bigl(\rho^2/\max(0.577,D(\rho))^2-1\bigr)^{1/2}$. If $\rho$ is differentiable at $\theta$, then $v=\nabla y(\theta)$ is the only such vector.

*Proof.* (a) The section by the plane of $W$ and $e$ contains the rhombus $\pm W,\pm\rho(e)e$; perimeter is monotone for convex sets, so $4\sqrt{d^2+\rho(e)^2}\le2\pi$. For $d=\max\rho$ the section $K\cap W^\perp$ has the perimeter $2\pi$ and lies in the disc of radius $h_d$; so $h_d\ge1$.
(b) Let $r'$ be the minimum of the support function of $K\cap W^\perp$. This section lies in the intersection of a strip of half-width $r'$ and the disc of radius $h_d$. With $r'=h_d\sin\alpha'$ the perimeter of the intersection is $4h_d(\alpha'+\cos\alpha')$, so $\alpha'+\cos\alpha'\ge\frac\pi{2h_d}$ and $r'\ge m(d)$. $K$ contains the convex hull of $\pm W$ and the disc of radius $m(d)$ in $W^\perp$, whose inradius is $D(d)$.
(c) Let $r$ be the minimum of the support function of $K$, attained at the unit vector $z$; $K\subset\{|\langle\cdot,z\rangle|\le r\}$. If $r\ge1$, then $K$ contains the unit ball, all sections have perimeter $2\pi$, and $K$ is the unit ball. Let $r<1$, and let $R>r$ be the number for which the strip $|s|\le r$ and the disc of radius $R$ have an intersection of perimeter $2\pi$: $r=R\sin\alpha$, $R=\frac\pi{2(\alpha+\cos\alpha)}$. For every unit vector $e\perp z$ the section by the plane of $e,z$ contains a point of norm $\ge R$, hence one of norm $R$. Take such points $x_1,x_2$ for two orthogonal vectors $e$. Then $|\langle x_1,x_2\rangle|\le r^2$. The parallelogram with vertices $\pm x_1,\pm x_2$ lies in $K$; so $2\pi\ge2(|x_1-x_2|+|x_1+x_2|)\ge2\sqrt2\,(\sqrt{R^2-r^2}+\sqrt{R^2+r^2})$, that is $f(\alpha):=2(\alpha+\cos\alpha)-\sqrt2(\cos\alpha+\sqrt{1+\sin^2\alpha})\ge0$. $f'(\alpha)=2(1-\sin\alpha)+\sqrt2\sin\alpha\,(1-\frac{\cos\alpha}{\sqrt{1+\sin^2\alpha}})>0$ and $f(0.54)<-0.007$. So $\alpha>0.54$, and as $r=\frac{\pi\sin\alpha}{2(\alpha+\cos\alpha)}$ increases with $\alpha$, $r>0.5777$.
(d) The distance of the plane from $0$ is $\rho/\sqrt{1+|v|^2}$; by (b), (c) it is at least $\max(0.577,D(\rho))$. The section of the plane by the plane of $\theta,\tau$ is the line $\{Z\theta+Y\tau:Z-\langle v,\tau\rangle Y=\rho\}$, whose radial function has the logarithmic derivative $\langle v,\tau\rangle$ at $\theta$. ∎

## 2. Identities for smooth bodies

In this section $K$ is an origin-symmetric body with smooth positive radial function (convexity and constant perimeters are not needed).

**Lemma 2.1.** Let $\Psi(t,\xi)$ be smooth and even in $\xi$, and $I[\Psi](u)=\int_{C_u}\Psi(y,a)$. Then
$$\Delta_uI[\Psi]=\int_{C_u}\bigl\{\Psi_{tt}b^2+2b\Psi_{t\xi}H_{n\tau}+\Psi_{\xi\xi}\bigl(b^2-\det H\bigr)+(\Psi_t-a\Psi_{t\xi})H_{nn}\bigr\}.$$
*Proof* ([A3], Lemma 1, for $n=3$). Let $w\perp u$ be a unit vector, $A_t$ the rotation with $A_tu=\cos t\,u+\sin t\,w$, $y_t=y\circ A_t$ on $C_u$, $h=\langle\cdot,w\rangle$ on $C_u$, and $n=u$. Then $\dot y=-hb$, $\ddot y=h^2H_{nn}-hh'a$ at $t=0$ ($'$ = derivative along $C_u$), and $b'=H_{n\tau}$, $a'=H_{\tau\tau}$. Sum over two orthogonal $w$: $\sum h^2=\sum h'^2=1$, $\sum hh'=0$. So $\Delta_uI[\Psi]=\int\{\Psi_tH_{nn}+\Psi_\xi(H_{nn})'+\Psi_{tt}b^2+2\Psi_{t\xi}bH_{n\tau}+\Psi_{\xi\xi}(b^2+H_{n\tau}^2)\}$. Integrate the second term by parts. ∎

With $H=g+v\otimes v-Q$, that is $H_{\tau\tau}=1+a^2-Q_{\tau\tau}$, $H_{n\tau}=ab-Q_{n\tau}$, $H_{nn}=1+b^2-Q_{nn}$, one gets for $\Psi=e^t\sqrt{1+\xi^2}$ after a short computation (the terms with $Q_{nn}$ cancel)
$$\mathrm{per}(u)=\int_{C_u}\rho s,\qquad\Delta_u\mathrm{per}(u)=\int_{C_u}\mathsf E,\quad\mathsf E=\rho\Bigl\{\frac{b^2(2+3a^2)}s+\frac{1+b^2}{s^3}Q_{\tau\tau}-2ab\Bigl(\frac1s+\frac1{s^3}\Bigr)Q_{n\tau}-\frac{\det Q}{s^3}\Bigr\}.\tag{2.1}$$

**Total derivatives.** Along $C_u$ we have $\partial_\tau y=a$, $\partial_\tau a=H_{\tau\tau}$, $\partial_\tau b=H_{n\tau}$. So for every smooth $G(y,a,b)$, with
$$\partial_\tau[G]:=G_ya+G_a(1+a^2-Q_{\tau\tau})+G_b(ab-Q_{n\tau}),\qquad\int_{C_u}\partial_\tau[G]=0.\tag{2.2}$$

**Lemma 2.2 (pairing).** Let $w\in C^\infty_{\rm even}(S^2)$, $\theta\in S^2$, and let $G$ be a smooth function on $C_\theta$ with $G(-u)=G(u)$, written as a function of $\psi$. Then
$$\int_{C_\theta}G\,(R^{-1}w)\,du=w(\theta)\langle G\rangle+\frac1{4\pi}\int_0^{2\pi}(|D|G)(\varphi)\,A^w_\theta(\varphi)\,d\varphi .$$
*Proof.* Let $T_s w(u)=\int_{S^2}|\langle z,u\rangle|^sw(z)d\sigma(z)$, continued analytically in $s$. Its multiplier on harmonics of degree $k=2l$ is $4\pi\prod_{j<l}(s-2j)/\prod_{j\le l}(s+2j+1)$ ([A1], Lemma 5.1); at $s=-2$ this is $-4\pi(-1)^l\frac{(2l)!!}{(2l-1)!!}$. The multiplier of $R$ is $2\pi P_{2l}(0)=2\pi(-1)^l\frac{(2l-1)!!}{(2l)!!}$. So $R^{-1}=-\frac1{8\pi^2}T_{-2}$. By Fubini, for $\operatorname{Re}s>-1$, $\int_{C_\theta}G\,T_sw\,du=\int_{S^2}w(z)(\sin r)^sB_s(\varphi)d\sigma(z)$, where $B_s(\varphi)$ is the integral of $G(u)|\langle\tau_\varphi,u\rangle|^s$ over $C_\theta$. Write $w=w(\theta)+(w-w(\theta))$. The constant contributes $w(\theta)\int G\,T_s1$, which is $-8\pi^2w(\theta)\langle G\rangle$ at $s=-2$. In the second part $|w-w(\theta)|\le C\min(r,\pi-r)$, so both sides continue to $s=-2$. For $G=\cos2j(\psi-\psi_0)$ the vector $u$ has the angle $\psi\pm\frac\pi2$, and $\int_0^{2\pi}|\cos t|^s\cos(2jt)dt=\frac{2\pi\,\Gamma(1+s)}{2^s\Gamma(1+\frac s2+j)\Gamma(1+\frac s2-j)}\to-4\pi(-1)^jj$ as $s\to-2$; so $B_{-2}=-2\pi|D|G$. With $d\sigma=\sin r\,dr\,d\varphi$ and $\int_0^\pi(w(r,\varphi)-w(\theta))\frac{dr}{\sin r}=A^w_\theta(\varphi)$ ($w$ is even) the claim follows, first for trigonometric polynomials $G$ and then, as $B_s$ is continuous in the norm of $C^N$, for all $G$. ∎

**Lemma 2.3 (local identities).** For smooth functions $\Phi(y,X)$, $\Theta(y,X)$, $F(y)$ and every $w\in C^\infty_{\rm even}(S^2)$, with $M=\nabla^2w+wg$:
$$\int_{S^2}\bigl\{\Phi_yX+2\Phi_X(X+X^2-Q(v,v))+\Phi(2+X-\operatorname{tr}Q)\bigr\}d\sigma=0,\tag{2.3}$$
$$\int_{S^2}\bigl\{[2\Theta+\Theta_y+2(1+X)\Theta_X](X\operatorname{tr}Q-Q(v,v))+\Theta\operatorname{tr}Q-2(\Theta+X\Theta_X)\det Q\bigr\}d\sigma=0,\tag{2.4}$$
$$\int_{S^2}\int_{C_\theta}\mathsf G_F\,(R^{-1}w)(u)\,du\,d\sigma(\theta)=\int_{S^2}F(y)\,[X\operatorname{tr}M-M(v,v)]\,d\sigma,\tag{2.5}$$
$$\mathsf G_F=(F''+3F')a^2b^2-F'a^2-2F-4F'ab\,Q_{n\tau}+F'a^2Q_{nn}+2F\bigl[(1+X)\operatorname{tr}Q-Q(v,v)\bigr]-2F\det Q .$$
*Proof.* (2.3) is $\int\operatorname{div}(\Phi v)=0$, since $\langle\nabla X,v\rangle=2H(v,v)=2(X+X^2-Q(v,v))$ and $\Delta y=2+X-\operatorname{tr}Q$. (2.4): $q=pQ=\nabla^2p+pg$ and $\mathsf T=(\operatorname{tr}q)g-q$ is divergence free, $\langle\mathsf T,q\rangle=2\det q$, $\operatorname{tr}\mathsf T=\operatorname{tr}q$. For $\Omega=\rho^2\Theta$: $0=\int\operatorname{div}(\Omega\mathsf T\nabla p)=\int\mathsf T(\nabla\Omega,\nabla p)+\Omega(2\det q-p\operatorname{tr}q)$. Here $\nabla p=-pv$, $\nabla\Omega=\Omega_yv+2\Omega_X((1+X)v-Qv)$, $\mathsf T(v,v)=p(X\operatorname{tr}Q-Q(v,v))$ and $\mathsf T(Qv,v)=pX\det Q$ (Cayley–Hamilton). (2.5): $\mathcal C^{-1}w=(\Delta+2)R^{-1}w$ and $\int_{C_\theta}u\otimes u\,(\mathcal C^{-1}w)(u)du=M$ ([A1], Lemma 4.1). As $a^2=X-\langle v,u\rangle^2$, the right side is $\int_{S^2}I[F(y)a^2]\,\mathcal C^{-1}w\,d\sigma=\int_{S^2}(\Delta_u+2)I[F(y)a^2]\,R^{-1}w\,d\sigma$, and Lemma 2.1 with $\Psi=F(t)\xi^2$ gives $\mathsf G_F$. ∎

For $w=\rho-1$: $M=\rho(g+2v\otimes v-Q)+(\rho-1)g$ and
$$X\operatorname{tr}M-M(v,v)=(2\rho-1)X-\rho\,(X\operatorname{tr}Q-Q(v,v)).\tag{2.6}$$

## 3. The total identity

**Multipliers.** The data are: a number $c_2$ and polynomials in $T=\rho-1$: $h_1,h_3$; $h_{mj}$ ($m\in\{0,1,3\}$, $j\in\{1,2\}$); $F$; $\delta_d,\delta_q$; $\phi_j,\vartheta_j$ ($j=1,2,3$). Their coefficients are the 84 numbers in `code_blind_B4/certificate.txt`, multiples of $2^{-22}$ of absolute value at most $2.2$. Put $P_1=\frac X{1+X}$, $P_2=P_1^2$, $P_3=1-(1+X)^{-1/2}$ and
$$w_0=\tfrac12\bigl(\rho T-2FT-\delta_dT^2\bigr),\quad u_0=2FT+w_0-\tfrac12\delta_qT^2,\quad\Phi=u_0+\sum_j\phi_jP_j(X),\quad\Theta=w_0+\sum_j\vartheta_jP_j(X),\quad\delta_0=c_2-\delta_d-\delta_q .$$
$$\mathsf G=c_2(\rho s-1)-\mathsf E-\partial_\tau[\rho a]+\sum_m\partial_\tau[h_ma(s^{-m}-1)]+\sum_{m,j}\partial_\tau[h_{mj}\,a\,s^{-m}b^{2j}]+\mathsf G_F .\tag{3.1}$$
For $\theta\in S^2$ and a bounded function $A(\varphi)$ of period $\pi$ let
$$\begin{aligned}L=\;&T\langle\mathsf G\rangle+\frac1{4\pi}\int_0^{2\pi}(|D|\mathsf G)\,A\,d\varphi-F\bigl[(2\rho-1)X-\rho(X\operatorname{tr}Q-Q(v,v))\bigr]\\&+\{\text{integrand of (2.3)}\}+\{\text{integrand of (2.4)}\}.\end{aligned}\tag{3.2}$$

**Proposition 3.1.** For every smooth $K$: $\displaystyle\int_{S^2}L\big|_{A=A_\theta}d\sigma=\int_{S^2}R^{-1}(\rho-1)(u)\,\bigl[c_2(\mathrm{per}_K(u)-2\pi)-\Delta_u\mathrm{per}_K(u)\bigr]d\sigma(u).$ (3.3)

*Proof.* The invariant measure on pairs of orthogonal vectors, (2.1), (2.2), Lemma 2.2 with $w=\rho-1$, (2.5) and (2.6). ∎ (So for smooth $K$ with $\mathrm{per}_K\equiv2\pi$ the left side is $0$. The general case is in Section 6.)

**Structure of $L$.** $L=L_0+\langle L_1,Q\rangle+L_2\det Q$, where $L_0,L_1,L_2$ depend on $\rho$, $v$ and (affinely) on $A$. At $X=0$ the choice of $u_0,w_0$ gives $L_0=\delta_0T^2$, $L_1=\frac12\delta_qT^2g$, $L_2=\delta_dT^2$; everything else has the factor $X$. Explicitly, with $\kappa_m=\frac{1-s^{-m}}X$, that is $\kappa_1=\frac{C^2}{s(1+s)}$, $\kappa_3=\frac{C^2(1+s+s^2)}{s^3(1+s)}$, let
$$\begin{aligned}g_0&=-\rho\Bigl[\frac{S^2(2+3a^2)}s+2C^2\Bigr]+\frac{c_2\rho C^2}{1+s}-\sum_m\bigl[h_m'a^2\kappa_m+h_m(s^2\kappa_m+mC^2s^{-m})\bigr]\\&\quad+\sum_{m,j}X^{j-1}S^{2j}\bigl[h_{mj}'a^2s^{-m}+h_{mj}(s^{2-m}+(2j-m)a^2s^{-m})\bigr]+(F''+3F')XS^2C^2-F'C^2,\\
\alpha&=\rho\Bigl(\kappa_3-\frac{S^2}{s^3}\Bigr)+\sum_mh_m(\kappa_m+mC^2s^{-m-2})-\sum_{m,j}h_{mj}X^{j-1}S^{2j}(s^{-m}-ma^2s^{-m-2}),\\
\beta&=-2\rho SC\Bigl(\frac1s+\frac1{s^3}\Bigr)+\sum_{m,j}2jh_{mj}X^{j-1}S^{2j-1}C\,s^{-m}+4F'SC,\qquad\gamma=F'C^2,\qquad g_d=-\rho\kappa_3,\\
g_{11}&=\alpha C^2-\beta SC+\gamma S^2,\quad g_{22}=\alpha S^2+\beta SC+\gamma C^2,\quad g_{12}=\alpha SC+\tfrac12\beta(C^2-S^2)-\gamma SC;\end{aligned}$$
$$\begin{aligned}l_0&=\Phi_y+\Phi+2(1+X)\Phi_X+\tfrac2X(\Phi-u_0)-(2\rho-1)F,\qquad l_d=-2\bigl[\tfrac1X(\Theta-w_0)+\Theta_X\bigr],\\
l_{11}&=-2\Phi_X-\tfrac1X(\Phi-u_0)+\tfrac1X(\Theta-w_0),\quad l_{22}=(2T+\rho)F+2\Theta+\Theta_y+2(1+X)\Theta_X-\tfrac1X(\Phi-u_0)+\tfrac1X(\Theta-w_0),\quad l_{12}=0 .\end{aligned}$$
For $e=(\cos\omega,\sin\omega)$ let $g_e=\cos^2\!\omega\,g_{11}+\sin^2\!\omega\,g_{22}+\sin2\omega\,g_{12}$ and $l_e$ likewise. Then, with $\mathsf N[g]=\frac1{4\pi}\int_0^{2\pi}(|D|g)A\,d\varphi$,
$$L_0=\delta_0T^2+X\bigl(l_0+T\langle g_0\rangle+\mathsf N[g_0]\bigr),\quad L_1(e,e)=\tfrac12\delta_qT^2+X\bigl(l_e+T\langle g_e\rangle+\mathsf N[g_e]\bigr),\quad L_2=\delta_dT^2+X\bigl(l_d+T\langle g_d\rangle+\mathsf N[g_d]\bigr).\tag{3.4}$$
Terms of $\mathsf G$ that do not depend on $\psi$ are killed by $|D|$; this is why only $g_0,g_e,g_d$ occur in $\mathsf N$.

*Tests* [numerical]: (2.1) against finite differences ($3.63570319$ on both sides), (2.3), (2.4), Lemma 2.2, (2.5) by quadrature; (3.3) for a nonconvex trigonometric test body with **random** multipliers: $0.67435361$ and $0.67435394$ (`check_id.py`, `check_total.py`).

## 4. The planar problem

Let $\theta\in S^2$, $\tau\perp\theta$, $E$ the plane of $\theta,\tau$ with coordinates $(Z,Y)\leftrightarrow Z\theta+Y\tau$, $\rho_0=\rho(\theta)$, $P_0=(\rho_0,0)$, and let $\rho(r)$ be the radial function of $K\cap E$; it has the period $\pi$, and $\int_0^\pi\sqrt{\rho^2+\rho'^2}\,dr=\pi$. We need bounds for $\mathcal A=\int_{-\pi/2}^{\pi/2}(\rho-\rho_0)\frac{dr}{|\sin r|}$.

*A formula.* On a segment of a line that meets the axis $Y=0$ at $Z_0$, $\int\rho\frac{dr}{\sin r}=Z_0\log Y\big|$ (between the end points, $0<r<\pi$); equivalently, for an edge from $V$ to $V'$, $\int\rho\frac{dr}{\sin r}=\det(V,V')\,\Lambda(Y,Y')$ with $\Lambda(Y,Y')=\int_0^1\frac{dt}{Y+t(Y'-Y)}=\frac{\log Y'-\log Y}{Y'-Y}$. If the first edge from $P_0$ ends at the height $Y_1$ and the last edge to $-P_0$ begins at the height $Y_2$, then, by $\int_\varepsilon^{\pi/2}\frac{dr}{\sin r}=\log\cot\frac\varepsilon2$,
$$\mathcal A=\rho_0\log\frac{Y_1}{2\rho_0}+\rho_0\log\frac{Y_2}{2\rho_0}+(\text{integral of }\rho/\sin r\text{ over the part in between}).\tag{4.1}$$

**Lemma 4.1 (upper bound).** Let the line $Z-aY=\rho_0$ support $K\cap E$ at $P_0$. Then for every $\mu>0$
$$\mathcal A\le\mu\pi-2\rho_0\log D(\mu,|a|),\qquad D(\mu,a)=\mu\int_{-\pi/2}^{\pi/2}e^{\mu\cos t}\cos t\,dt+2\int_0^a\sinh\frac{\mu z}{\sqrt{1+z^2}}\,dz .$$

*Proof.* Let $\phi_0\in(0,\pi)$, $\cot\phi_0=a$, be the direction of the supporting line. Consider the curve from $P_0$ that consists of a segment of length $\ell_2$ in the direction $\phi_0$, an arc whose tangent angle $\phi$ runs from $\phi_0$ to $\phi_0+\pi$ with curvature $\frac1{\mu Y}$, and a segment of length $\ell_1$ in the direction $\phi_0+\pi$. On the arc $dY=\sin\phi\,ds$, $ds=\mu Y\,d\phi$, so $Y=Y_2e^{\mu(\cos\phi_0-\cos\phi)}$ with $Y_2=\ell_2\sin\phi_0$. The curve ends on the axis if $Y_1:=\ell_1\sin\phi_0=Y_2e^{2\mu\cos\phi_0}$, and it ends at $-P_0$ if
$$Y_2\Bigl[\cot\phi_0\,(1-e^{2\mu\cos\phi_0})+\mu\int_{\phi_0}^{\phi_0+\pi}e^{\mu(\cos\phi_0-\cos\phi)}\cos\phi\,d\phi\Bigr]=-2\rho_0,\quad\text{i.e. }\sqrt{Y_1Y_2}=\frac{2\rho_0}D,\ \ D=2\cot\phi_0\sinh(\mu\cos\phi_0)-\mu\int_{\phi_0}^{\phi_0+\pi}e^{-\mu\cos\phi}\cos\phi\,d\phi .$$
At $\phi_0=\frac\pi2$ this is the first term of $D(\mu,a)$, and $\frac{dD}{d\phi_0}=-\frac{2\sinh(\mu\cos\phi_0)}{\sin^2\phi_0}$, $da=-\frac{d\phi_0}{\sin^2\phi_0}$; so $D=D(\mu,|a|)>0$, and the scale can be chosen. Together with its image under $-1$ the curve is a closed convex curve $\Gamma$ of class $C^{1}$ with piecewise smooth curvature, symmetric about $0$. Let $\Gamma(r)$ be its radial function and $\tan\zeta=\Gamma'/\Gamma$, $|\zeta|<\frac\pi2$. The tangent angle is $r+\frac\pi2-\zeta$, so its curvature is $\kappa=(1-\zeta')\cos\zeta/\Gamma$. Hence
$$\pi=\int_0^\pi\sqrt{\rho^2+\rho'^2}\,dr\ge\int_0^\pi(\rho\cos\zeta+\rho'\sin\zeta)\,dr=\int_0^\pi\rho\,\cos\zeta\,(1-\zeta')\,dr=\int_0^\pi\rho\,\kappa\Gamma\,dr=\frac1\mu\int_{\rm arc}\rho\,\frac{dr}{\sin r},$$
because $\kappa\Gamma=\frac{\Gamma}{\mu Y}=\frac1{\mu\sin r}$ on the arc and $\kappa=0$ on the segments. In the sectors of the two segments $\rho\le\Gamma$, since the line supports $K\cap E$. Therefore $\mathcal A\le\mu\pi+\int_{\rm segments}(\Gamma-\rho_0)\frac{dr}{\sin r}-\rho_0\int_{\rm arc}\frac{dr}{\sin r}=\mu\pi+\rho_0\log\frac{Y_1Y_2}{4\rho_0^2}$ as in (4.1), and this is the claim. ∎

$D(\mu,a)$ increases with $a$; so the bound is weakest for $a=0$.

**Lower bound.** Let $V_0=(0,h)$, $h=\rho(\frac\pi2)$, $c=\sqrt{\rho_0^2+h^2}$. By Lemma 1.1
$$\max(0.577,m(\rho_0))\le h\le\min\Bigl(M_0,\sqrt{\tfrac{\pi^2}4-\rho_0^2}\Bigr),\qquad|W|\le M(h):=\sup\{d\le M_0:D(d)\le h\}\quad\text{for }W\in K\cap E.\tag{4.2}$$

**Lemma 4.2.** Let $0\le\lambda\le2$ and $M\ge\max(M(h),\rho_0,h)$. For $0<\alpha\le\beta\le\frac\pi2$ let $W_\alpha=M(\cos\alpha,\sin\alpha)=(Z_\alpha,Y_\alpha)$ and
$$G(\alpha,\beta)=\rho_0\log\frac{Y_\alpha}h+M^2\sin(\beta-\alpha)\,\Lambda(Y_\alpha,Y_\beta)+Z_\beta h\,\Lambda(Y_\beta,h)-\lambda\Bigl[|W_\alpha-P_0|+2M\sin\tfrac{\beta-\alpha}2+|V_0-W_\beta|-c\Bigr].$$
Suppose that $G(\alpha,\beta)\ge0$ whenever $\alpha\le\beta$ and $W_\alpha,W_\beta$ lie between the parallel lines $\ell_V=\{Y=h(1+Z/\rho_0)\}$ (through $V_0,-P_0$) and $\ell_P=\{Y=h(Z/\rho_0-1)\}$ (through $P_0,-V_0$). Then
$$\mathcal A\ge2\rho_0\log\frac h{2\rho_0}+\lambda(\pi-2c).$$

*Proof.* Let $\Gamma_1$ be the part of the curve in the first quadrant and $\Gamma_2$ the reflection $Z\to-Z$ of the part in the second quadrant. Both are convex arcs from $P_0$ to $V_0$; their lengths add up to $\pi$. No point of $K\cap E$ in the first quadrant lies above $\ell_V$ (otherwise a segment to $-P_0$ would meet the axis $Z=0$ above $V_0$) or below $\ell_P$. So $\Gamma_1$ and, by symmetry, $\Gamma_2$ lie in the set $\mathcal R$ of points of the closed quadrant that are not below the chord $P_0V_0$, are between $\ell_V$ and $\ell_P$, and have norm $\le M$. For a convex arc $\Gamma\subset\mathcal R$ from $P_0$ to $V_0$ let $\mathsf g(\Gamma)=\int_0^{\pi/2}(\rho_\Gamma-\rho_{\rm chord})\frac{dr}{\sin r}\ge0$ and $\mathsf e(\Gamma)=\mathrm{length}(\Gamma)-c$. By (4.1), $\mathcal A=2\rho_0\log\frac h{2\rho_0}+\mathsf g(\Gamma_1)+\mathsf g(\Gamma_2)$, and $\mathsf e(\Gamma_1)+\mathsf e(\Gamma_2)=\pi-2c$. So it is enough to show $\mathsf g-\lambda\mathsf e\ge0$ for all convex arcs in $\mathcal R$. By approximation with inscribed polygons (near $P_0$ all radial functions differ from $\rho_0$ by $O(r)$, uniformly) we may assume that $\Gamma$ is a polygon $P_0W_1\dots W_kV_0$.

*Step 1: vertices on the circle.* Fix the polar angles of the vertices. (i) As a function of the distance $d_i$ of $W_i$ from $0$, $\mathsf g$ is concave, since $\rho_\Gamma(r)=\sin(\beta'-\alpha')\bigl/\bigl(\frac{\sin(\beta'-r)}{d}+\frac{\sin(r-\alpha')}{d'}\bigr)$ on the edge between the angles $\alpha',\beta'$ is concave in $d$; and the length is convex. So $\mathsf g-\lambda\mathsf e$ is concave in $d_i$. The admissible $d_i$ form an interval; at its lower end $W_i$ lies on the chord $W_{i-1}W_{i+1}$; at its upper end a neighbouring vertex becomes flat, or $|W_i|=M$, or ($i=k$) $W_k\in\ell_V$, or ($i=1$) $W_1\in\ell_P$. (ii) If $W_k\in\ell_V$, move it along $\ell_V$. With $W_{k-1}=(Z_p,Y_p)$ and $Y=Y(W_k)$, the part of $\mathsf g$ that depends on $W_k$ is, since $\ell_V$ meets the axis at $-\rho_0$,
$$\det(W_{k-1},W_k)\Lambda(Y_p,Y)+\rho_0\log\frac Yh=\Bigl(Z_p+\rho_0-\frac{\rho_0Y_p}h\Bigr)\bigl[\log Y+Y_p\Lambda(Y_p,Y)\bigr]+\text{const},$$
where the first factor is positive because $W_{k-1}$ is below $\ell_V$. With $\kappa=Y/Y_p$ the second derivative of the bracket is $Y_p^{-2}\bigl(-\kappa^{-2}+\int_0^1\frac{2t^2dt}{(1+t(\kappa-1))^3}\bigr)$, and the substitution $t=\frac q{\kappa(1-q)+q}$ turns the integral into $\kappa^{-2}\int_0^1\frac{2q^2dq}{\kappa(1-q)+q}\le\kappa^{-2}$. So this is concave. For $k=1$ the part is $\rho_0\log\frac Y{2\rho_0}+\rho_0\log\frac Yh$, also concave. The length is convex along a line. The ends of the admissible interval are: $W_k=V_0$ (one vertex less), $W_{k-1}$ flat (one vertex less), or $|W_k|=M$. (iii) If $W_1\in\ell_P$ (which meets the axis at $\rho_0$; the ends of the interval are $P_0$, a flat $W_2$, or $|W_1|=M$), then with $W_2=(Z_n,Y_n)$ or $V_0$ the relevant part is $\bigl(\rho_0-Z_n+\frac{\rho_0Y_n}h\bigr)[\log Y+Y_n\Lambda(Y,Y_n)]+$ const, concave for the same reason.
Among all polygons with at most $k$ vertices $W_i$ (a compact set, on which $\mathsf g-\lambda\mathsf e$ is continuous) take a minimizer with the smallest number of vertices. Suppose that some $W_i$ is not on the circle. If $d_i$ is an interior point of its interval in (i), then the concave function is constant on this interval, and its lower end gives a minimizer with fewer vertices, a contradiction; at an upper end where a neighbour is flat there is a contradiction as well. So $W_i=W_k\in\ell_V$ or $W_i=W_1\in\ell_P$, and $W_i$ is an interior point of its interval in (ii) or (iii). Again the function is constant there, and we can move $W_i$ to $V_0$ or $P_0$, a contradiction. So all $W_i$ lie on the circle $|W|=M$ (or there is no vertex, and the value is $0$).

*Step 2: at most two vertices.* Let $W_\alpha,W_\gamma,W_\beta$ be three consecutive vertices on the circle, $\gamma-\alpha=2x$, $\beta-\gamma=2z$. If $W_\gamma$ is removed, $\mathsf g$ decreases by $\Delta\mathsf g=\iint_{\mathcal T}\frac{dA}Y$, $\mathcal T$ the triangle $W_\alpha W_\gamma W_\beta$ (in polar coordinates $dA=R\,dR\,dr$, $Y=R\sin r$), and by Jensen's inequality $\Delta\mathsf g\ge|\mathcal T|/\bar Y$, $\bar Y=\frac M3(\sin\alpha+\sin\gamma+\sin\beta)$. Here $|\mathcal T|=2M^2\sin x\sin z\sin(x+z)$, and the length decreases by $\Delta\mathsf e=2M(\sin x+\sin z-\sin(x+z))=8M\sin\frac x2\sin\frac z2\sin\frac{x+z}2$. So
$$\frac{\Delta\mathsf g}{\Delta\mathsf e}\ge\frac{6\cos\frac x2\cos\frac z2\cos\frac{x+z}2}{\sin\alpha+\sin\gamma+\sin\beta}=\frac{\frac32(1+\cos x+\cos z+\cos(x+z))}{\sin\alpha+\sin\gamma+\sin\beta}\ge2 .$$
For the last inequality note that $\beta\le\frac\pi2$ and the denominator is largest for $\beta=\frac\pi2$, when it is $1+\cos2z+\cos2(x+z)$; put $q=\cos z$, $\zeta=\cos(x+z)\in[\frac1{\sqrt2},1]$, $\cos x\ge\zeta$. Then $\frac34(1+\cos x+q+\zeta)-(2q^2+2\zeta^2-1)\ge\frac74+\frac34q-2q^2+\frac32\zeta-2\zeta^2$, which is decreasing in $q$, hence $\ge\frac12+\frac32\zeta-2\zeta^2=(1-\zeta)(2\zeta+\frac12)\ge0$. As $\lambda\le2$, removing $W_\gamma$ does not increase $\mathsf g-\lambda\mathsf e$. So $k\le2$, and for $k=1,2$ the value is $G(\alpha,\beta)$ ($\alpha=\beta$ for $k=1$). ∎

**Proposition 4.3** [interval arithmetic]. The file `lower_table.txt` contains a partition of $[0.577,M_0]$ into 127 intervals $I_i$ and numbers $c_i,\ell_i,s_i$. For $\rho_0\in I_i$ one has $\mathcal A\ge\ell(\rho_0):=\ell_i+s_i(\rho_0-c_i)$.

*Method* (`verify_lower.cpp`). For each $I_i$ the set of admissible $(\rho_0,h)$ is covered by rectangles. For a rectangle $\mathcal B$ a number $\lambda\in[0,2]$ is chosen (by floating point) and two things are verified: $2\rho_0\log\frac h{2\rho_0}+\lambda(\pi-2c)\ge\ell(\rho_0)$ on $\mathcal B$ (mean value form), and $G\ge0$ on the set of all $(\alpha,\beta)$ that are possible for some $(\rho_0,h)\in\mathcal B$, by bisection in $(\alpha,\beta)$. $M$ is a number $\ge\max(M(h),\rho_0+0.012,h+0.012)$ on $\mathcal B$ (a larger $M$ is allowed in Lemma 4.2; it avoids the degenerate points $W=P_0$, $W=V_0$). $M(h)$ is bounded from above by bisection with a lower bound of $D(d)$. $\Lambda$ decreases in both variables and $h\Lambda(Y,h)$ increases in $h$; so its values at corners are used, with $\Lambda(Y,Y')\ge\frac2{Y+Y'}$ if $Y\approx Y'$. Rectangles that violate (4.2) or $\pi\ge2c$ are skipped, and rectangles where the test fails are divided. Result: 68,684 rectangles, $1.39\cdot10^8$ boxes in $(\alpha,\beta)$, no failure.

Some values: $\ell(0.6)=0.211$, $\ell(0.8)=-0.284$, $\ell(1)=-1.119$, $\ell(1.1)=-1.669$, $\ell(1.2)=-2.164$; and $A^+(\rho,0)=1.09,\,0.73,\,0.06,\,-0.42,\,-1.03$ for $\rho=0.6,\,0.8,\,1,\,1.1,\,1.2$. For comparison: the rhombus with the vertices $\pm P_0,\pm(0,\sqrt{\pi^2/4-\rho_0^2})$ has $\mathcal A=2\rho_0\log\frac{\sqrt{\pi^2/4-\rho_0^2}}{2\rho_0}$, that is $-1.003$ for $\rho_0=1$.

## 5. The pointwise inequalities

Let $A^+(\rho,a)=\inf_\mu(\mu\pi-2\rho\log D(\mu,|a|))$; the program uses one value $\mu=\mu_i$ for each interval $I_i$. A triple $(\rho,v,A)$ is called *admissible* if $0.577\le\rho\le M_0$, $|v|\le x_{\max}(\rho)$ and $\ell(\rho)\le A(\varphi)\le A^+(\rho,\langle v,\tau_\varphi\rangle)$ for all $\varphi$.

**Proposition 5.1** [interval arithmetic]. For all admissible $(\rho,v,A)$: $L_0\ge2^{-9}X$, $L_1\ge0$ (as a quadratic form) and $L_2\ge0$.

*Reduction.* Let $\delta(\varphi)=A^+(\rho,x\cos\varphi)-\ell(\rho)$, computed with $\mu_i$. As $\int|D|g=0$ and $0\le A-\ell\le\delta$,
$$\mathsf N[g]=\frac1{2\pi}\int_0^\pi(|D|g)(A-\ell)\,d\varphi\ge-\frac1{2\pi}\int_0^\pi(|D|g)^-\,\delta\,d\varphi .\tag{5.1}$$
So by (3.4) it is enough to verify $\delta_\bullet\frac{T^2}X+l_\bullet+T\langle g_\bullet\rangle-\frac1{2\pi}\int(|D|g_\bullet)^-\delta>0$ (with $2^{-9}$ on the right side for $L_0$ and with $\frac12\delta_q$ for $L_1(e,e)$).

*Method* (`verify_point.cpp`). The set $\{\rho\in I_i,\,0\le x\le\max_{I_i}x_{\max}\}$ is divided into rectangles $\mathcal B$ with centre $(\rho_c,x_c)$ and half sides $(\eta_\rho,\eta_x)$.
1. *Centre.* The functions $g$ at $(\rho_c,x_c)$ are evaluated at the 64 nodes $\psi_j=\frac{j\pi}{64}$. Let $p_N$ be the trigonometric polynomial with the discrete Fourier coefficients of $g$ for the frequencies $|m|<32$. $g$ is analytic and bounded by a number $\mathsf M$ in the strip $\cosh(2\operatorname{Im}\psi)\le1.34$ (there $|1+XC^2|\ge\frac12$ for $X\le2.94$, and $|1+s|\ge1$), so the Fourier coefficients of $g$ are at most $\mathsf Mq^{|m|}$, $q=0.448$, and $\|(g-p_N)'\|_{L^2(0,\pi)}$ and $|\langle g\rangle-\langle p_N\rangle|$ are at most $2^{-14}$ (`gen_tables.py`, ball arithmetic; $\mathsf M<2800$).
2. *The integral.* $P=|D|p_N$ is evaluated at $\varphi_i=\frac{i\pi}{128}$. On each interval of length $\mathsf w=\frac\pi{128}$ we use $\int P^-\le\mathsf w\,\frac{P^-_i+P^-_{i+1}}2+\frac{\mathsf w^3}{12}\sup|P''|$ (trapezoidal rule for the convex function $(\cdot)^-$ of the linear interpolation), and $\sup\delta$ is taken over the interval and over $\mathcal B$ (monotonicity in $x|\cos\varphi|$, linearity in $\rho$).
3. *From the centre to $\mathcal B$.* $\||D|f\|_{L^2(0,\pi)}=\|f'\|_{L^2(0,\pi)}$ for functions with the period $\pi$. So the change of the integral is at most $\frac1{2\pi}\|\partial_\psi(g-g_c)\|_2\,\|\delta\|_2$, and $|\partial_\psi(g-g_c)|\le\eta_\rho\sup|\partial_\rho\partial_\psi g|+\eta_x\sup|\partial_x\partial_\psi g|$. These derivatives are computed with intervals and automatic differentiation on $\mathcal B\times[\psi_j,\psi_{j+1}]$. The local terms are treated by the mean value form.
4. *All directions $e$.* The lower bound for $L_1(e,e)/X$ is computed for $\omega_i=\frac{i\pi}{64}$, $0\le i\le32$ (the reflection $\psi\to-\psi$ gives the other half). For a fixed $A$ the form is $\mathsf a+\mathsf b\cos(2\omega-\omega_0)$, so its minimum is at least the minimum over the grid minus $|\mathsf b|(1-\cos\frac\pi{64})$; $|\mathsf b|$ is bounded in the same way as in (5.1).
5. If an inequality is not confirmed, $\mathcal B$ is divided. For rectangles with $0\in[x]$ the program needs $\delta_0,\delta_d,\delta_q\ge0$ on the interval of $\rho$; so these inequalities are verified on all $I_i$, and the case $X=0$ is included.

Result: 36,715 rectangles, no failure.

## 6. End of the proof

Let $K$ be an origin-symmetric convex body with $\mathrm{per}_K\equiv2\pi$ that is not the unit ball. Let $p_\varepsilon(\theta)=\int_{SO(3)}p(U^{-1}\theta)\eta_\varepsilon(U)dU$ be the mollifications of $p=\|\cdot\|_K$ by rotations ([A2], Section 2); they are smooth norms with unit balls $K_\varepsilon$. We write $\rho_\varepsilon,y_\varepsilon,v_\varepsilon,X_\varepsilon,Q_\varepsilon\ge0$, and so on. As $\varepsilon\to0$, $\rho_\varepsilon\to\rho$ uniformly, the Lipschitz constants are bounded, $v_\varepsilon\to v$ in $L^2$, and $\mathrm{per}_{K_\varepsilon}\to2\pi$ uniformly on $S^2$. $C$ denotes constants that do not depend on $\varepsilon,\varepsilon'$.

**6.1 Masses.** $\int(\operatorname{tr}Q_\varepsilon+\det Q_\varepsilon)d\sigma\le C$: (2.3) with $\Phi=1$ gives $\int\operatorname{tr}Q_\varepsilon=\int(2+X_\varepsilon)$, and (2.4) with $\Theta=1$ gives $2\int\det Q_\varepsilon=\int[2(X\operatorname{tr}Q-Q(v,v))+\operatorname{tr}Q]\le C\int\operatorname{tr}Q_\varepsilon$.

**6.2 The total identity in the limit.** *Claim:* let $\widetilde L_{\varepsilon,\varepsilon'}$ be $L$ for the body $K_\varepsilon$ with $A=A_\theta^{\rho_{\varepsilon'}}$. Then
$$\lim_{\varepsilon'\to0}\limsup_{\varepsilon\to0}\Bigl|\int_{S^2}\widetilde L_{\varepsilon,\varepsilon'}\,d\sigma\Bigr|=0.\tag{6.1}$$
Fix $\varepsilon'$, let $w=\rho_{\varepsilon'}-1$ and $k=R^{-1}w\in C^\infty_{\rm even}$. Let $\mathsf G_\varepsilon$ be (3.1) for $K_\varepsilon$. By (2.1), (2.2) and (2.5)
$$\int_{S^2}\int_{C_\theta}\mathsf G_\varepsilon\,k(u)\,du\,d\sigma=\int_{S^2}(\mathrm{per}_{K_\varepsilon}-2\pi)(c_2k-\Delta k)\,d\sigma+\int_{S^2}F(y_\varepsilon)[X_\varepsilon\operatorname{tr}M_{\varepsilon'}-M_{\varepsilon'}(v_\varepsilon,v_\varepsilon)]\,d\sigma,\qquad M_{\varepsilon'}=\nabla^2\rho_{\varepsilon'}+(\rho_{\varepsilon'}-1)g .$$
The first term on the right tends to $0$ as $\varepsilon\to0$, because $k$ is smooth and fixed. In the second one we replace $M_{\varepsilon'}$ by $M_\varepsilon$. The error is $\int F(y_\varepsilon)[X_\varepsilon\operatorname{tr}N-N(v_\varepsilon,v_\varepsilon)]$ with $N=\nabla^2f+fg$, $f=\rho_{\varepsilon'}-\rho_\varepsilon$. For smooth $y,f$
$$\int_{S^2}F(y)[X\operatorname{tr}N-N(v,v)]\,d\sigma=\int_{S^2}f\,\{2FX-F'H(Jv,Jv)-2F\det H\}\,d\sigma.\tag{6.2}$$
(The vector fields $Jv$ and $F(y)Jv$ are divergence free. So $\int F\,\nabla^2f(Jv,Jv)=\int f\,\nabla_j\bigl(F(Jv)^i\nabla_i(Jv)^j\bigr)$, and $\nabla_j(F(Jv)^i)\nabla_i(Jv)^j=F'\langle v,JHJv\rangle+F\operatorname{tr}((JH)^2)=-F'H(Jv,Jv)-2F\det H$, $(Jv)^i\nabla_j\nabla_i(Jv)^j=\mathrm{Ric}(Jv,Jv)=X$.) By 6.1 the error is at most $C\|\rho_{\varepsilon'}-\rho_\varepsilon\|_\infty$. On the left side we use Lemma 2.2 with this $w$, and replace $w(\theta)$ by $\rho_\varepsilon(\theta)-1$ in the term $w(\theta)\langle\mathsf G_\varepsilon\rangle$; since $|\mathsf G_\varepsilon|\le C(1+\operatorname{tr}Q_\varepsilon+\det Q_\varepsilon)$, the error is again at most $C\|\rho_{\varepsilon'}-\rho_\varepsilon\|_\infty$. Adding (2.3) and (2.4) for $K_\varepsilon$ we get $|\int\widetilde L_{\varepsilon,\varepsilon'}|\le C\|\rho_{\varepsilon'}-\rho_\varepsilon\|_\infty+o(1)$ as $\varepsilon\to0$, which is (6.1).

**6.3 The data are almost admissible.** *Claim:* for every $\eta>0$ there is $\varepsilon_0$ such that for $\varepsilon,\varepsilon'<\varepsilon_0$ and every $\theta$ there is an admissible triple $(\rho_1,v_1,A_1)$ (after a rotation that maps $\theta$ to a point $\theta_1$ and identifies the tangent planes) with $|\rho_\varepsilon(\theta)-\rho_1|+|v_\varepsilon(\theta)-v_1|+\sup_\varphi|A^{\rho_{\varepsilon'}}_\theta-A_1|\le\eta$. Suppose not; then there are $\varepsilon_n,\varepsilon_n'\to0$ and $\theta_n\to\theta_0$ for which this fails, and we may assume $v_{\varepsilon_n}(\theta_n)\to v_0$. The gradient of the norm $p_{\varepsilon_n}$ at $\theta_n$ is $p_{\varepsilon_n}(\theta_n)(\theta_n-v_{\varepsilon_n}(\theta_n))$, so $p_{\varepsilon_n}(z)\ge p_{\varepsilon_n}(\theta_n)\langle\theta_n-v_{\varepsilon_n}(\theta_n),z\rangle$ for all $z$. In the limit $\langle\theta_0-v_0,z\rangle\le\rho(\theta_0)$ for $z\in K$, that is, the plane of Lemma 1.1(d) with $v=v_0$ supports $K$ at $\rho(\theta_0)\theta_0$. Moreover $A^{\rho_{\varepsilon_n'}}_{\theta_n}\to A_{\theta_0}$ uniformly in $\varphi$: the part $|r|<r_0$ of the integrals is at most $Cr_0$ by the uniform Lipschitz bound, and on $|r|\ge r_0$ the integrands converge uniformly. By Lemma 1.1, Lemma 4.1 (with the slopes $\langle v_0,\tau_\varphi\rangle$) and Proposition 4.3, $(\rho(\theta_0),v_0,A_{\theta_0})$ is admissible, a contradiction.

**6.4 Conclusion.** $L_0,L_1,L_2$ are continuous functions of $(\rho,v,A)$ on bounded sets, uniformly, with the sup norm for $A$ (they are affine in $A$ with smooth kernels, and $\mathsf G$ is a smooth function of $a=\langle v,\tau\rangle$, $b=\langle v,n\rangle$). By 6.3 and Proposition 5.1, for every $\eta>0$ and all small $\varepsilon,\varepsilon'$: $L_0\ge2^{-9}X_\varepsilon-\eta$, $L_1\ge-\eta g$, $L_2\ge-\eta$ at the data of $\widetilde L_{\varepsilon,\varepsilon'}$. As $Q_\varepsilon\ge0$, 6.1 gives
$$\int_{S^2}\widetilde L_{\varepsilon,\varepsilon'}\,d\sigma\ge2^{-9}\int_{S^2}X_\varepsilon\,d\sigma-C\eta .$$
With (6.1) and $X_\varepsilon\to X$ in $L^1$ we get $\int_{S^2}|\nabla\log\rho|^2d\sigma\le C\eta$ for every $\eta>0$. So $\rho$ is constant, and $K$ is a ball. ∎

## 7. Computations

All programs are in `code_blind_B4/`; `run_all.sh` compiles them, writes the tables and repeats the verification (about 4 minutes on one core); a run in a clean copy of the folder gave identical outputs.

| Step | Program | Result |
|---|---|---|
| tables: $\cos,\sin$ at the nodes, $\mathsf M$ and the discretization error, $x_{\max}$ on $I_i$, lower bounds of $\log D(\mu_i,\frac k{512})$ | `gen_tables.py` (ball arithmetic, 100 bits) | $\mathsf M<2744$, error $<1.6\cdot10^{-5}<2^{-14}$, $\max x_{\max}<1.7080$ |
| Proposition 4.3 | `verify_lower.cpp` with `lower_table.txt` | VERIFIED: intervals 0–62 (31,866 rectangles, $3.3\cdot10^7$ boxes), 63–126 (36,818 rectangles, $1.07\cdot10^8$ boxes) |
| Proposition 5.1 | `verify_point.cpp` with `certificate.txt` | VERIFIED: 127 intervals, 36,715 rectangles, depth at most 7, 20 s |

*Arithmetic.* `iv.h`: intervals of doubles with directed rounding for $+,-,\times,/,\sqrt{\ }$. `verify_lower.cpp` also uses $\log,\sin,\cos$ of the C library, whose results (documented error below 1 ulp) are widened by 4 ulp. The multipliers are exact binary fractions.

*Tests* (floating point or quadruple precision; not part of the proof; `tests/results.txt`):
- interval operations: $2\cdot10^6$ random trials against quadruple precision, no violation; the derivatives used in step 3 of Section 5 against finite differences, deviation $3\cdot10^{-7}$;
- the certified lower bounds of $G$, $m$, $D$, $M(h)$ against quadruple precision: $8\cdot10^5$ comparisons, no violation;
- $L_0,L_1,L_2$ computed a second time directly from (3.1), (3.2) with symbolic differentiation, for 120 random $(\rho,x)$ and the worst $A$ in the box: the certified bounds (divided by $X$) are below the true minima, by at most $0.0013$, $0.0041$, $0.0009$;
- (3.3) with the final multipliers: $0.95343477$ and $0.95343481$;
- both planar bounds against random symmetric polygons of perimeter $2\pi$ that satisfy the conditions of Section 1, with hill climbing towards a violation: the smallest distance was $0.040$ (lower bound, $\rho_0=1.21$) and $0.035$ (upper bound, $\rho_0=0.67$).

| File | md5 |
|---|---|
| `certificate.txt` | e996ae7d30f6bb97e0704c768bdb8cf4 |
| `lower_table.txt` | e73b332ee5ef3922550a5de2dfad5b41 |
| `mu_table.txt` | 9fe6e42c5b55c1d030a0f18e3554afde |
| `iv.h` | 0a7162826144ef71f3996deadf2da399 |
| `verify_lower.cpp` | 42bf37a6d4aaca860bd1eee121efc055 |
| `verify_point.cpp` | 6882d64e256a0ed3b901caf6ee9819e5 |
| `gen_tables.py` | 498e9c2a11bd0f36b837501baf8ae2a8 |
| `verify_lower_0_62.txt` | 144514e580ae5d359fbb807d2ed1c14e |
| `verify_lower_63_126.txt` | f3bd6a9f60d16b53fe9260d389a1f1d0 |
| `verify_point.txt` | 75f4185595513376482a0362b5433c05 |
| `delta_table.txt` (written by `gen_tables.py`, 2 MB, not stored) | baa24ae8718bdde423e95bdacf7e1445 |

`search/` contains the programs that found the multipliers and the planar targets (linear programming, floating point); nothing in the proof depends on them.

## 8. Remarks

1. *Use of the hints.* All six hints were used. Three points are different or more precise than the hints: total derivatives of functions $G(y,y_\tau,y_n)$ are used, not only of $G(y,y_\tau)$; the equation $\mathrm{per}=2\pi$ integrated against a constant is useless here (its multiplier $c_1$ must be $0$: for a ball of radius $\rho$, where $Q=g$ and $X=0$, one has $L_0+\operatorname{tr}L_1+L_2=c_1T+c_2T^2$, and this must be $\ge0$ for all $T$ near $0$); and in the lower planar bound all vertices can be put on one circle, at most two of them.
2. *Room.* In floating point, with the final planar tables and the worst $A$ in the box, $L_0\ge0.0098X$, $L_1\ge0.019X$, $L_2\ge0.015X$ on a grid of 9,525 points. If $\delta$ is increased by $0.02$, all three are still positive on this grid.
3. *Where the hypotheses enter.* Convexity: $Q\ge0$, the planar bounds, Lemma 1.1. Symmetry: $R^{-1}$, the planar curves. Non-convex Lipschitz bodies with constant section perimeters exist (sheet N114, (iii)); for them $Q\ge0$ fails.
4. *Corrections to the statement.* None.

## 9. Literature

Searched after the proofs were written down (from 12:55 PT): two arXiv queries (central sections, perimeter, convex; constant perimeter, sections) and one web search on Gardner's Problem 7.6. They gave only the known papers (Yaskin 2010; Ryabogin–Yaskin 2013; the survey of Ryabogin, Yaskin and Zvavitch), and no proof or counterexample. The sheet N114 quotes Gardner's update of 14 September 2026, in which the problem is open. Verdict: NEW AS FAR AS I CAN TELL. No text of this repository was opened through a search.

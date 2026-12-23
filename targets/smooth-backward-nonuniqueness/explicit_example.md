Curated by Paata Ivanisvili

# N181: a short explicit example (one scalar parabolic equation on the circle)

Found on 21 December 2026 (PT) while the verified result was recorded. It is a simplification of Part VI of `constructor_A2.md`: the case $\theta=\frac12$, where the function $W$ is elementary, and one scalar equation instead of a $2\times2$ system.
It proves again, in about one page, the negative answer to the question of Nazarov and Zumbrun (Theorem 2 of `constructor_A.md`) and to Problem 3.4 of Lions and Malgrange (Corollary 4 there), with Gevrey order $s=2$. For the orders $1<s<2$ see `constructor_A.md`.
It was not part of the two checks of the target; its own checks are listed in Section 5.

## 1. Statement

Let $\mathbb T=\mathbb R/2\pi\mathbb Z$, $\kappa\in(0,1)$ and
$$b(x)=\frac1{1+\mathrm i\kappa\sin x},\qquad (b\partial_x)^2=b^2\partial_x^2+bb'\partial_x,\qquad\operatorname{Re}b^2=\frac{1-\kappa^2\sin^2x}{(1+\kappa^2\sin^2x)^2}>0 .$$

> **Theorem E.** For all $\varepsilon>0$ and $N\ge0$ and all sufficiently small $t_*>0$ there are $c\in C^\infty(\mathbb R\times\mathbb T;\mathbb C)$ with $c=0$ for $|t|\ge t_*$ and $|\partial_t^m\partial_x^nc|\le\varepsilon$ for $m+n\le N$, and
> $u\in C^\infty([0,\infty)\times\mathbb T;\mathbb C)$, such that
> $$u_t=(b\partial_x)^2u+c(t,x)u\quad\text{on }[0,\infty)\times\mathbb T,\qquad u(t,0)\ne0\ \ (0\le t<t_*),\qquad u(t,\cdot)=0\ \ (t\ge t_*). \tag{1}$$
> Moreover $c$ can be chosen with $|\partial_t^m\partial_x^nc|\le C_n^{m+1}(m!)^2$ for all $m,n\ge0$.

So backward uniqueness fails for one scalar strongly parabolic equation of second order in one space variable, whose leading coefficient $b^2$ is analytic, independent of $t$ and as close to $1$ as one likes, and whose zero order coefficient is $C^\infty$ and as small as one likes. The coefficients are complex; for real coefficients
(symmetric principal part) backward uniqueness holds by the theorem of Lions and Malgrange.

## 2. Proof of Theorem E

**The building block.** For $|x|\le\pi$ let $\mathsf y(x)=x+\mathrm i\kappa(1-\cos x)$. Then $\mathsf y'=1+\mathrm i\kappa\sin x=1/b$, so $b\partial_x[h(\mathsf y(x))]=h'(\mathsf y(x))$ for every entire function $h$. Put
$$a=\frac{\pi^2}\kappa,\qquad W(\tau,y)=\tau^{-1/2}\exp\frac{(y+\mathrm ia)^2}{4\tau}\quad(\tau>0,\ y\in\mathbb C).$$
A direct computation gives $W_\tau=-W_{yy}$ and $W_y=\frac{y+\mathrm ia}{2\tau}W$ ($W$ is the heat kernel at the complex point $\mathrm iy-a$). Let $\tau=t_*-t$ and
$$w(t,x)=W(t_*-t,\mathsf y(x))\qquad(t<t_*,\ |x|\le\pi).$$
Then $w_t=(b\partial_x)^2w$ for $|x|\le\pi$, $w$ has no zeros, and
$$|w(t,x)|=\tau^{-1/2}\exp\frac{x^2-(a+\kappa(1-\cos x))^2}{4\tau}\le\tau^{-1/2}\exp\Bigl(-\frac{a^2-\pi^2}{4\tau}\Bigr). \tag{2}$$
As $a>\pi$, $w$ and all its derivatives (which are $w$ times polynomials in $\tau^{-1}$ with bounded coefficients) tend to $0$ uniformly in $|x|\le\pi$ as $\tau\to0+$. But $w$ is not periodic in $x$.

**The solution.** Let $\zeta\in C^\infty(\mathbb R)$ be even, $0\le\zeta\le1$, $\zeta=1$ for $|x|\le\frac{2\pi}3$, $\zeta=0$ for $|x|\ge\frac{5\pi}6$. Let $U(t,\cdot)$ be the $2\pi$-periodic function with $U=\zeta w$ for $|x|\le\pi$, and for a function $f$ on $\mathbb T$ let
$$f^\sharp(x)=\overline{f(x-\pi)} .$$
The map $f\mapsto f^\sharp$ is an involution (it is applied for each fixed $t$). Since $b(x-\pi)=\frac1{1-\mathrm i\kappa\sin x}=\overline{b(x)}$, we have $((b\partial_x)^2f)^\sharp=(b\partial_x)^2f^\sharp$. Let
$$u=U+U^\sharp,\qquad F=U_t-(b\partial_x)^2U\qquad(t<t_*).$$
Then $u^\sharp=u$ and $u_t-(b\partial_x)^2u=F+F^\sharp$. From $w_t=(b\partial_x)^2w$ and $b\partial_xw=W_y(\tau,\mathsf y(x))$,
$$F=-2(b\zeta')(b\partial_xw)-\bigl((b\partial_x)^2\zeta\bigr)w=-\Bigl(\beta_0+\frac{\beta_1}\tau\Bigr)w,\qquad\beta_0=(b\partial_x)^2\zeta,\quad\beta_1=b\,\zeta'\,(\mathsf y+\mathrm ia). \tag{3}$$
$\beta_0,\beta_1$ are smooth and vanish outside $S=\{\frac{2\pi}3\le|x|\le\frac{5\pi}6\}$. So $F$ is supported in $S$, and $F^\sharp$ in $S+\pi=\{\frac\pi6\le|x|\le\frac\pi3\}$, which is disjoint from $S$.

**The key estimate.** Let $x\in S$ and $x_0=x-\pi\operatorname{sgn}x$, so $|x_0|=\pi-|x|\in[\frac\pi6,\frac\pi3]$, $\zeta(x_0)=1$ and $U^\sharp(t,x)=\overline{w(t,x_0)}$. Let
$$g(x)=(\mathsf y(x)+\mathrm ia)^2-\overline{(\mathsf y(x_0)+\mathrm ia)^2},\qquad E=e^{g(x)/(4\tau)},\qquad\text{so}\quad w(t,x)=E\,U^\sharp(t,x). \tag{4}$$
By (2) and $\cos x_0=-\cos x$,
$$\operatorname{Re}g(x)=x^2-x_0^2-\bigl(a+\kappa-\kappa\cos x\bigr)^2+\bigl(a+\kappa+\kappa\cos x\bigr)^2=\pi(2|x|-\pi)+4\kappa(a+\kappa)\cos x .$$
On $S$ we have $2|x|-\pi\le\frac{2\pi}3$ and $\cos x\le-\frac12$. Hence, by the choice of $a$,
$$\operatorname{Re}g\le\frac{2\pi^2}3-2\kappa a=-\frac{4\pi^2}3\quad\text{on }S,\qquad\text{so}\quad|E|\le e^{-\pi^2/(3\tau)}. \tag{5}$$
In words: on $S$ the first copy, whose cut-off produces the error $F$, is exponentially small compared with the second copy.

**The coefficient.** On $S$, $u=\zeta w+U^\sharp=(1+\zeta E)U^\sharp$ has no zeros by (5), and by (3), (4)
$$c:=\frac Fu=-\Bigl(\beta_0+\frac{\beta_1}\tau\Bigr)\frac E{1+\zeta E}\qquad(x\in S). \tag{6}$$
Put $c=c^\sharp$ on $S+\pi$, i.e. $c(t,x)=\overline{c(t,x-\pi)}$, and $c=0$ for all other $x$. Since $\beta_0,\beta_1$ vanish to infinite order at the boundary of $S$, $c$ is smooth in $x$. On $S$ we have $cu=F=F+F^\sharp$; on $S+\pi$, $cu=c^\sharp u^\sharp=(cu)^\sharp=F^\sharp=F+F^\sharp$; elsewhere both
sides vanish. So $u_t=(b\partial_x)^2u+cu$ for $t<t_*$.

**Estimates.** Let $K=\sup_S|\operatorname{Im}g|$, $G=\frac{4\pi^2}3$ and $\rho=\min(\frac12,\frac G{2(G+K)})$. For $x\in S$ and complex $\tau'$ with $|\tau'-\tau|\le\rho\tau$,
$$\operatorname{Re}\frac{g}{\tau'}=\frac{\operatorname{Re}g\operatorname{Re}\tau'+\operatorname{Im}g\operatorname{Im}\tau'}{|\tau'|^2}\le\frac{-(1-\rho)G+\rho K}{|\tau'|^2}\,\tau\le-\frac{G\tau}{2|\tau'|^2}\le-\frac{2G}{9\tau},$$
so $|e^{g/(4\tau')}|\le e^{-\omega/\tau}$ with $\omega=\frac G{18}$. Suppose $e^{-\omega/(2t_*)}\le\frac12$. Then for $0<\tau\le2t_*$ the right side of (6) is holomorphic in $\tau'$ on this disc, and it and its $x$-derivatives are there at most $C_n\tau^{-n-1}e^{-\omega/\tau}$, with $C_n$ depending on
$\kappa,\zeta,n$ only. By Cauchy's estimate
$$|\partial_t^m\partial_x^nc|\le C_n\,m!\,(\rho\tau)^{-m}\tau^{-n-1}e^{-\omega/\tau}\qquad(0<\tau\le2t_*). \tag{7}$$
So all derivatives of $c$ tend to $0$ as $\tau\to0+$, and $c$, extended by $0$ to $t\ge t_*$, is $C^\infty$ on $[-t_*,\infty)\times\mathbb T$. As $\sup_{\tau>0}\tau^{-k}e^{-\omega/\tau}=(\frac k{\mathrm e\omega})^k$, (7) gives $|\partial_t^m\partial_x^nc|\le\widetilde C_n^{m+1}(m!)^2$.
Finally multiply $c$ by $\chi(1+t/t_*)$, where $\chi\in C^\infty(\mathbb R)$, $\chi=0$ on $(-\infty,0]$, $\chi=1$ on $[1,\infty)$, $|\chi^{(m)}|\le C^{m+1}(m!)^2$; this changes $c$ only for $t<0$ and makes it $0$ for $t\le-t_*$. The products of the derivatives of $\chi(1+t/t_*)$, which are $O(t_*^{-m})$, with (7) are
$O(t_*^{-m-n-1}e^{-\omega/(2t_*)})$ for $m+n\le N$; so $c$ is as small as we like in $C^N$ if $t_*$ is small.

**End of the proof.** By (2), $u$, extended by $0$ to $t\ge t_*$, is $C^\infty$ on $[0,\infty)\times\mathbb T$, and (1) holds also for $t\ge t_*$, where both sides vanish. For $t<t_*$: $\zeta(0)=1$ and $U^\sharp(t,0)=\overline{U(t,-\pi)}=0$, so $u(t,0)=w(t,0)=\tau^{-1/2}e^{-a^2/(4\tau)}\ne0$. $\square$

## 3. Problem 3.4 of Lions and Malgrange

Let $V=H^1(\mathbb T;\mathbb C)$, $H=L^2(\mathbb T;\mathbb C)$ and $a(t;v,\varphi)=\int_{\mathbb T}(b^2v_x\overline{\varphi_x}+bb'v_x\overline\varphi-c(t,\cdot)v\overline\varphi)dx$. This form is $C^\infty$ in $t$ (Gevrey of order $2$). With $\alpha_0=\min\operatorname{Re}b^2>0$ and $|bb'|\le\kappa$,
$\operatorname{Re}a(t;v,v)\ge\alpha_0|v_x|^2-\kappa|v_x||v|-\sup|c||v|^2$, so $\operatorname{Re}a(t;v,v)+\lambda|v|^2\ge\frac{\alpha_0}2\|v\|_V^2$ for a suitable $\lambda$. With $T=t_*$ the function $u$ satisfies (1.1)–(1.4) of their paper: $u\in L^2(0,T;V)$, $u'\in L^2(0,T;H)$,
$u(t)$ is in the domain of the operator $A(t)=-(b\partial_x)^2-c(t,\cdot)$ of the form, $u'+A(t)u=0$, $u(T)=0$. But $u\ne0$. So their backward uniqueness theorem does not extend to forms that are $C^\infty$ in $t$ and only satisfy $\operatorname{Re}a(t;v,v)+\lambda|v|^2\ge\alpha\|v\|^2$.

## 4. The question of Nazarov and Zumbrun

**The equation $(Ae)'=-(I-P(t))e$.** Let $\mathcal V=H^1(\mathbb T;\mathbb C)$, regarded as a real Hilbert space with $\langle v,\varphi\rangle_{\mathcal V}=\operatorname{Re}\int(v_x\overline{\varphi_x}+v\overline\varphi)dx$, and $A=(1-\partial_x^2)^{-1}$ on $\mathcal V$, i.e.
$\langle Av,\varphi\rangle_{\mathcal V}=\operatorname{Re}\int v\overline\varphi\,dx$. $A$ is self-adjoint, compact, injective and positive. For $t\in\mathbb R$ define $P(t)\in\mathcal L(\mathcal V)$ by
$$\langle P(t)v,\varphi\rangle_{\mathcal V}=\operatorname{Re}\int\bigl((1-b^2)v_x\overline{\varphi_x}-bb'v_x\overline\varphi+c(t,\cdot)v\overline\varphi\bigr)dx .$$
Put $e(t)=e^{-t}u(t,\cdot)$. Then $e_t=-e+(b\partial_x)^2e+ce$, and since $\int(b\partial_x)^2e\,\overline\varphi=-\int(be_x)\,\partial_x(b\overline\varphi)=-\int(b^2e_x\overline{\varphi_x}+bb'e_x\overline\varphi)$,
$$\langle(Ae)',\varphi\rangle_{\mathcal V}=\operatorname{Re}\int e_t\overline\varphi=-\operatorname{Re}\int\bigl(e\overline\varphi+b^2e_x\overline{\varphi_x}+bb'e_x\overline\varphi-ce\overline\varphi\bigr)=-\langle e,\varphi\rangle_{\mathcal V}+\langle P(t)e,\varphi\rangle_{\mathcal V} .$$
With $s=\kappa\sin x$: $|1-b^2|=\frac{|s|\,|2+\mathrm is|}{1+s^2}\le2|s|\le2\kappa$, because $4+s^2\le4(1+s^2)^2$; and $|bb'|=\kappa|\cos x||b|^3\le\kappa$. Hence
$$\sup_t\|P(t)\|\le3\kappa+\sup|c|,\qquad\|P^{(m)}(t)\|\le\sup_x|\partial_t^mc(t,x)|\quad(m\ge1). \tag{8}$$
So $P\in C^\infty(\mathbb R;\mathcal L(\mathcal V))$, its norm is as small as we like, and $P(t)=P_\infty$, the operator with $c=0$, for $|t|\ge t_*$.

**The nonlinear equation.** Let $\gamma\in(0,\frac14]$. Let $\beta\in C^\infty(\mathbb R)$, $0\le\beta\le1$, $\beta=1$ on $(-\infty,1]$, $\beta=0$ on $[4,\infty)$, and for $r>0$ let $\vartheta(v)=\beta(\|v\|^2/r^2)v$ on $\mathcal V$. Then $\vartheta(v)=v$ for $\|v\|\le r$, $\|\vartheta\|\le2r$, and
$\|D\vartheta\|\le\Lambda:=1+8\sup|\beta'|$, which does not depend on $r$. On $\mathbb H=\mathbb R\oplus\mathcal V$ let
$$\mathbf A(\eta,v)=(\eta,Av),\qquad\mathcal G(\eta,v)=(0,\Psi(\eta)\vartheta(v)),\qquad\Psi(\eta)=P(-\log\eta)\ (\eta>0),\quad\Psi(\eta)=P_\infty\ (\eta\le0).$$
$\Psi$ is constant for $\eta\le e^{-t_*}$ and for $\eta\ge e^{t_*}$, so $\Psi\in C^\infty(\mathbb R;\mathcal L(\mathcal V))$. $\mathcal G$ is $C^\infty$, all its derivatives are bounded, $\mathcal G(0)=0$ and $\|D\mathcal G\|\le2r\sup\|\Psi'\|+\Lambda\sup\|P\|$. Choose $\kappa$ and then $t_*$ so small that
$\Lambda\sup\|P\|\le\frac\gamma2$, and then $r$ with $2r\sup\|\Psi'\|\le\frac\gamma2$. So $\mathcal G$ satisfies condition (1.2) of the source, with $\sup\|D\mathcal G\|\le\gamma$. Let $\delta>0$ with $\delta\sup_t\|e(t)\|\le r$ and
$$x_1(t)=(e^{-t},\delta e(t)),\qquad x_2(t)=(e^{-t},0)\qquad(t\ge0).$$
As $\Psi(e^{-t})=P(t)$ and $\vartheta(\delta e)=\delta e$, both are solutions of $\frac d{dt}(\mathbf Ax)=-x+\mathcal G(x)$. They are $C^\infty$ on $[0,\infty)$, bounded and exponentially decaying with all derivatives, equal for $t\ge t_*$, and different at every $t\in[0,t_*)$. $\square$

(If $\beta$ and $\chi$ are of Gevrey order $2$, so is $\mathcal G$, with constants uniform on $\mathbb H$: this is the computation of §3.9 of `constructor_A.md` with (7), (8). For the answer to the question it is not needed.)

## 5. Checks

* By machine: `code_record/check_sheet_proof.py`, output `check_sheet_proof.out`. The equation (1) with $u$ differentiated by finite differences only, at 16 points $x$ (in $S$, in $S+\pi$ and outside), three values of $\tau$ and $\kappa=0.3,\,0.8$: relative residual at most $1.1\cdot10^{-30}$ in 60-digit arithmetic. Formula and bound (5) and the bounds for $|1-b^2|$,
  $|bb'|$ on grids for five values of $\kappa$. The operator equation $(Ae)'=-(I-P)e$ in $H^1(\mathbb T)$ with $P(t)$ from its definition: relative error $10^{-11}$ to $10^{-14}$; the norm of $P(t)$ on 161 Fourier modes is below (8). $(|\partial_t^mc|/(m!)^2)^{1/m}$ stays bounded for $m\le20$.
* By hand: every step, by the recorder of the result, who found this form of the example; the identities (3), (5) and the bounds for $|1-b^2|$ also symbolically. For further readings see `AUDIT.md`.

## 6. Credit

The heat kernel at complex points, exponentially accurate approximate solutions for operators with complex coefficients, and the switch between two approximate solutions by an exponentially small lower order term (Pliś 1960, 1961, and the later literature on non-uniqueness in the Cauchy problem) are known tools; making the coefficient autonomous by an additional unknown is standard.
We have not found this example, or any example of backward non-uniqueness for a parabolic equation with coefficients that are $C^\infty$ in all variables, in the literature. The general non-uniqueness theorems for quasi-homogeneous operators that we looked at (R. Lascar, C. Zuily, Duke Math. J. 49 (1982), 137–162, in the version of the Séminaire EDP 1981–82, exp. 3; the class of
B. Dehman, J. Math. Kyoto Univ. 24 (1984), 453–471) concern operators whose second order part is real, so they do not contain it.

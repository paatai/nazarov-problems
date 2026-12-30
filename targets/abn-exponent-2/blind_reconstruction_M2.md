Curated by Paata Ivanisvili

# Blind reconstruction N131 (M2): two intervals of equal length against an arbitrary set

Level: 1 (only the statements file n131_blind_statements_M2.md and published literature were used). Started 2026-12-29 20:46 PST; proof found 22:05 PST; final version 22:45 PST.

## Status table

| statement | verdict | where |
|---|---|---|
| Claim 1 | **PROVED** as stated | Sections 1–6 |
| Claim 2 (both parts) | **PROVED** as stated | Section 7 |
| Claim 2, consequence for the exponent | **PROVED**; even with eta = 0 | Section 7 |
| Are the claims known? | interval case: yes (Abreu–Speckbacher, arXiv:2607.19192, 2026); two intervals: see Section 8 | Section 8 |

The proof below does not use the known interval case; it contains it (x_1 = x_2). Quoted: elementary Sturm–Liouville and Hardy space facts, and (only for the exponent) the asymptotics of the largest prolate eigenvalue.

## 1. What is proved, normalization, prolate function

$H^p=H^p(\mathbb C_+)$; $g\in L^1(\mathbb R)$ has *spectrum* in $K$ if $\int g(\xi)e^{-2\pi ix\xi}d\xi=0$ for $x\notin K$.

**Theorem A.** Let $c>0$, $\Sigma\subset\mathbb R$ measurable, $0<|\Sigma|<\infty$, $\lambda=\|P_IP_J\|^2$ for intervals with $|I|=|\Sigma|$, $|J|=2c$. Let $A\in L^1$, $A\ge0$, have spectrum in $[-c,c]$ and let $\mathsf H\in H^1$ with $|\mathsf H|\le A$ a.e. on $\mathbb R$. Then
$$\int_\Sigma(A+\operatorname{Re}\mathsf H)\,d\xi\le\lambda\int_{\mathbb R}A\,d\xi .$$

**Theorem A implies Claim 1.** Let $f\in L^2(S)$, $f_j=f1_{S_j}$, $F_j=\hat f_j$. Then $|\hat f|^2=A+\operatorname{Re}\mathsf H$ with $A=|F_1|^2+|F_2|^2$, $\mathsf H=2F_1\overline{F_2}$; $|\mathsf H|\le A$, $\int A=\|f\|^2$; $A$ has spectrum in $\bigcup(S_j-S_j)\subset[-c,c]$, and
$$\mathsf H(\xi)=2\iint f_1(x)\overline{f_2(y)}e^{2\pi i(y-x)\xi}dx\,dy,\qquad y-x\ge x_2-x_1\ge0,$$
so $\mathsf H\in H^1$. Hence $\|P_\Sigma P_Sf\|^2=\int_\Sigma|\hat f|^2\le\lambda\|f\|^2$. (Only here the order $x_1\le x_2$ and the common length $c$ are used.)

**Normalization.** $\|P_\Sigma P_S\|$ does not change under $(S,\Sigma)\to(\mathsf tS,\mathsf t^{-1}\Sigma)$, and Theorem A is invariant under the corresponding dilation. So let $|\Sigma|=2$, $I=(-1,1)$. Put $C=2\pi c$.

**Prolate function.** On $L^2(-c,c)$ consider $\mathcal Lf=-((c^2-x^2)f')'+4\pi^2x^2f$ (Legendre operator plus a bounded potential, bounded solutions at $\pm c$). It has a lowest eigenvalue $\chi$, which is simple; its eigenfunction $\psi$ is analytic on $[-c,c]$, can be taken $>0$ on $[-c,c]$, and is even. $\chi>0$, since $\chi\int\psi^2=\int(c^2-x^2)\psi'^2+4\pi^2\int x^2\psi^2$.

(P1) $\psi'<0$ on $(0,c)$. For $p=(c^2-x^2)\psi'$: $p(0)=p(c)=0$ and $p'=(4\pi^2x^2-\chi)\psi$ is first negative, then positive (it must change its sign on $(0,c)$, since otherwise $p$ would be strictly monotone, against $p(0)=p(c)=0$). So $p<0$ on $(0,c)$.

(P2) Let $F(\xi)=\int_{-c}^c\psi(x)e^{2\pi ix\xi}dx$ (entire, real and even on $\mathbb R$). There are $\nu>0$ and $\lambda\in(0,1)$ with
$$F(\xi)=\nu\psi(c\xi)\ \ (|\xi|\le1),\qquad \int_{-1}^1F(s)e^{-2\pi ixs}ds=\lambda\psi(x)\ \ (|x|\le c). \tag{1.1}$$
The kernel $\mathsf w(x,y)=e^{2\pi ixy/c}$ satisfies $\mathcal L_x\mathsf w=\mathcal L_y\mathsf w$ (direct computation), so $Gf(x)=\int_{-c}^cf(y)\mathsf w(x,y)dy$ commutes with $\mathcal L$; $G\psi$ is a bounded eigenfunction for $\chi$, so $G\psi=\nu\psi$, and $\nu>0$ because $G\psi(0)=\int\psi>0$. This is the first formula; inserting it gives the second one with $\lambda=\nu^2/c$. By Plancherel $\lambda\int\psi^2=\int_{-1}^1F^2<\int_{\mathbb R}F^2=\int\psi^2$. So $F>0$ on $[-1,1]$, and with
$$L=\tfrac{d}{d\xi}(1-\xi^2)\tfrac d{d\xi}+\chi-C^2\xi^2\qquad\text{we have }LF=0\text{ on }\mathbb C .$$
(Slepian–Pollak 1961.) That this $\lambda$ equals $\|P_IP_{[-c,c]}\|^2$ will come out at the end of Section 6.

## 2. The functions $O$ and $V$

$$O(z)=\int_0^c\psi(x)e^{2\pi ixz}dx\ \ (z\in\mathbb C),\qquad V(z)=\frac1{2\pi i}\int_{-1}^1\frac{F(s)}{s-z}ds\ \ (z\notin[-1,1]).$$
On $\mathbb R$ write $O=a+ib$; as $\psi$ is even, $a=\frac12F$, and $b(\xi)=\int_0^c\psi(x)\sin(2\pi x\xi)dx$ is odd. Let $\ell(\xi)=1+\log^+\frac1{|\xi^2-1|}$. $K$ denotes constants depending on $c$ only.

**Lemma 1.** (a) $O(z)\ne0$ for $\operatorname{Im}z\ge0$, and $K^{-1}\le|(z+i)O(z)|\le K$ there. (b) $b>0$ on $(0,\infty)$.

*Proof.* Integration by parts gives
$$2\pi iz\,O(z)=-\psi(0)+\Big[\psi(c)e^{2\pi icz}+\int_0^c(-\psi'(x))e^{2\pi ixz}dx\Big]. \tag{2.1}$$
By (P1) the bracket has modulus $\le\psi(c)+\int_0^c(-\psi')=\psi(0)$ if $\operatorname{Im}z\ge0$; for $z\ne0$ the inequality is strict (if $\operatorname{Im}z>0$ because $|e^{2\pi ixz}|<1$ for $x>0$; if $z\in\mathbb R\setminus\{0\}$ because the unimodular numbers $e^{2\pi ixz}$, $0<x<c$, are not all equal). So $O(z)\neq0$ for $z\ne0$, and $O(0)=\int_0^c\psi>0$. As $|z|\to\infty$ in $\operatorname{Im}z\ge0$ the integral in (2.1) tends to $0$ (approximate $-\psi'$ in $L^1$ by $C^1$ functions), so $\liminf|2\pi zO(z)|\ge\psi(0)-\psi(c)>0$. With continuity the two-sided bound follows. (b) Also by parts, $2\pi\xi\,b(\xi)=\psi(c)(1-\cos2\pi c\xi)+\int_0^c(-\psi'(x))(1-\cos2\pi x\xi)dx>0$ for $\xi>0$. $\square$

**Lemma 2.** (a) On $\mathbb R\setminus[-1,1]$, $V=iv$; on $(-1,1)$ the boundary value from $\mathbb C_+$ is $V=a+iv$, where $v(\xi)=\frac1{2\pi}\,\mathrm{p.v.}\!\int_{-1}^1\frac{F(s)}{\xi-s}ds$ is real and odd. $V|_{\mathbb C_+}$ continues analytically across $(-1,1)$. $|V|\le K\ell(\xi)/(1+|\xi|)$ on $\mathbb R$.
(b) In $\mathbb C_+$: $V=\lambda O+E$ with $E(z)=\int_c^\infty\Psi(x)e^{2\pi ixz}dx=e^{2\pi icz}E_1(z)$, $E_1\in H^2$, where $\Psi(x)=\int_{-1}^1F(s)e^{-2\pi ixs}ds$.
(c) With $\beta=2\pi c^2\psi(0)>0$: $\;LO=-i\beta z$ on $\mathbb C$, $\;LV=-i\lambda\beta z$ on $\mathbb C\setminus[-1,1]$.

*Proof.* (a) is the Plemelj formula ($\frac12F=a$); $F$ is entire, so the path $[-1,1]$ may be pushed into the lower half-plane; the bound is clear since $F$ is smooth on $[-1,1]$. (b) For $\operatorname{Im}z>0$, $\frac1{2\pi i(s-z)}=\int_0^\infty e^{-2\pi ix(s-z)}dx$, so $V(z)=\int_0^\infty\Psi(x)e^{2\pi ixz}dx$ with $\Psi\in L^2$, and $\Psi=\lambda\psi$ on $[0,c]$ by (1.1).
(c) Let $M_x=\partial_x(c^2-x^2)\partial_x+\chi-4\pi^2x^2$, so $M\psi=0$. Both $L_ze^{2\pi ixz}$ and $M_xe^{2\pi ixz}$ equal $[-4\pi^2x^2-4\pi^2c^2z^2+4\pi^2x^2z^2-4\pi ixz+\chi]e^{2\pi ixz}$. Integrating by parts twice, and using $\psi'(0)=0$,
$$LO=\int_0^c\psi\,M_xe^{2\pi ixz}dx=\big[(c^2-x^2)(\psi\,\partial_xe^{2\pi ixz}-\psi'e^{2\pi ixz})\big]_0^c=-c^2\psi(0)\,2\pi iz .$$
Next, a direct computation gives $(L_z-L_s)\frac1{s-z}=C^2(s+z)$. Since $LF=0$ and $1-s^2$ vanishes at $\pm1$,
$$LV=\frac1{2\pi i}\int_{-1}^1F(s)\Big(L_s\frac1{s-z}+C^2(s+z)\Big)ds=\frac{C^2z}{2\pi i}\int_{-1}^1F=\frac{C^2z}{2\pi i}\lambda\psi(0)=-i\lambda\beta z ,$$
because $\int sF=0$, $\int_{-1}^1F=\Psi(0)=\lambda\psi(0)$ and $C^2/2\pi=2\pi c^2$. $\square$

## 3. The key inequality: $d:=v-b>0$ on $(0,1)$

Let $X=O-V$ in $\mathbb C_+$. By Lemma 2(a) $X$ continues analytically across $(-1,1)$ and there $X=(a+ib)-(a+iv)=-i\,d$, $d$ odd and real analytic on $(-1,1)$. By Lemma 2(c)
$$LX=-i(1-\lambda)\beta z\qquad\text{in }\mathbb C_+\text{ and on }(-1,1). \tag{3.1}$$

**Lemma 3.** $d'(0)>0$, and $d>0$ on $(0,1)$.

*Proof.* *Step 1 (imaginary axis).* For $\eta>0$ let $y(\eta)=X(i\eta)$. It is real:
$$O(i\eta)=\int_0^c\psi(x)e^{-2\pi x\eta}dx,\qquad V(i\eta)=\frac1{2\pi i}\int_{-1}^1\frac{F(s)(s+i\eta)}{s^2+\eta^2}ds=\frac\eta{2\pi}\int_{-1}^1\frac{F(s)}{s^2+\eta^2}ds .$$
$y$ is smooth on $[0,\infty)$, $y(0)=X(0)=-i\,d(0)=0$, $y(\eta)\to0$ for $\eta\to\infty$. With $z=i\eta$, $X'(z)=-iy'$, $X''(z)=-y''$, (3.1) becomes
$$-\big((1+\eta^2)y'\big)'+(\chi+C^2\eta^2)\,y=(1-\lambda)\beta\,\eta\qquad(\eta\geq0). \tag{3.2}$$
The right side is positive for $\eta>0$, and $\chi>0$. If $y$ were negative somewhere, it would have a negative minimum at some $\eta_0\in(0,\infty)$; there $y'=0$, $y''\ge0$, and the left side of (3.2) would be $\le(\chi+C^2\eta_0^2)y(\eta_0)<0$, a contradiction. So $y\ge0$ and $y'(0)\ge0$. Suppose $y'(0)=0$. Then (3.2) at $\eta=0$ gives $y''(0)=0$, and its derivative at $\eta=0$ gives $-y'''(0)-2y'(0)+\chi y'(0)=(1-\lambda)\beta$, that is $y'''(0)<0$; so $y<0$ for small $\eta>0$, a contradiction. Hence $y'(0)>0$.

From $X=-id$ near $0$ we get $y'(0)=iX'(0)=d'(0)$. So $d'(0)>0$.

*Step 2 (the interval $(0,1)$).* On $(-1,1)$ (3.1) reads $Ld=(1-\lambda)\beta\xi$, and $La=\frac12LF=0$. Let $D=(1-\xi^2)(ad'-a'd)$. Then
$$D'=a\,Ld-d\,La=(1-\lambda)\beta\,\xi\,a>0\quad\text{on }(0,1),\qquad D(0)=a(0)d'(0)>0,$$
since $a=\frac12F>0$ on $[-1,1]$. So $D>0$ on $[0,1)$, $(d/a)'=D/((1-\xi^2)a^2)>0$, and $d(0)=0$ gives $d>0$ on $(0,1)$. $\square$

*Remark.* $d(\xi)=\frac\xi\pi\int_1^\infty\frac{F(s)}{s^2-\xi^2}ds$; so Lemma 3 says that these integrals of the oscillating tail of the prolate function are positive. The only idea is to look at them on the imaginary axis, where the prolate equation satisfies a maximum principle.

## 4. The weight $m$ and the function $\kappa_0$ (certificate for the interval $I=(-1,1)$)

On $\mathbb R\setminus\{\pm1\}$ (boundary values from $\mathbb C_+$ on $I$) let
$$m=2\operatorname{Re}\frac VO-\lambda=\lambda+2\operatorname{Re}\frac EO ,\qquad k=\lambda O^2+(O-O^*)E,\qquad \kappa_0=\frac k{O^2},$$
where $O^*(z)=\overline{O(\bar z)}$. The two forms of $m$ agree by Lemma 2(b).

**Lemma 4.** (a) $k\in H^1$, $\kappa_0$ is analytic in $\mathbb C_+$; on $\mathbb R$: $k=\lambda|O|^2+2ibV$ and
$$1_I-\kappa_0=\frac{(m-1_I)\,|O|^2}{O^2}. \tag{4.1}$$
(b) $m\ge1_I$ a.e.; more precisely $m\ge2-\lambda$ on $I$ and $m>0$ on $\mathbb R\setminus[-1,1]$. Hence $|1_I-\kappa_0|=m-1_I$.
(c) $|E/O|+|\kappa_0|+m\le K\ell$ on $\mathbb R$.

*Proof.* (a) $O,E\in H^2$, so $O^2,OE\in H^1$. $O^*(z)e^{2\pi icz}=\int_0^c\psi(x)e^{2\pi i(c-x)z}dx\in H^2$, so $O^*E=(O^*e^{2\pi icz})E_1\in H^1$. Thus $k\in H^1$, and $\kappa_0$ is analytic by Lemma 1(a). On $\mathbb R$, $O-O^*=2ib$ and $E=V-\lambda O$, so $k=\lambda O(O-2ib)+2ibV=\lambda|O|^2+2ibV$ (as $O-2ib=\bar O$).

*Formula (4.1).* By definition $m|O|^2=2\operatorname{Re}(V\bar O)-\lambda|O|^2$. Outside $[-1,1]$, $V=iv$: $m|O|^2=2vb-\lambda|O|^2=-k$, which is (4.1) there. On $I$, $V=a+iv$: $m|O|^2=2a^2+2vb-\lambda|O|^2$, so $(m-1)|O|^2=a^2-b^2+2vb-\lambda|O|^2$, and
$$O^2-k=(a^2-b^2+2iab)-\lambda|O|^2-2ib(a+iv)=a^2-b^2+2vb-\lambda|O|^2 .$$

(b) *On $I$:* $v=b+d$, so $V=O+id$ and $V/O=1+id\,\bar O/|O|^2$, $\operatorname{Re}(V/O)=1+bd/|O|^2$. Hence $m=2-\lambda+2bd/|O|^2$. Both $b$ and $d$ are odd and positive on $(0,1)$ (Lemmas 1(b), 3), so $bd\ge0$ and $m\ge2-\lambda>1$.
*Outside $[-1,1]$:* by the formula in (a), $\operatorname{Im}k=0$ on $\mathbb R\setminus[-1,1]$ and $\operatorname{Im}k=2ab$ on $I$. Since $k\in H^1$, $k(z)=\frac1\pi\int_{\mathbb R}\frac{\operatorname{Im}k(s)}{s-z}ds$ in $\mathbb C_+$, and letting $z\to\xi$, $|\xi|>1$,
$$k(\xi)=\frac1\pi\int_{-1}^1\frac{2a(s)b(s)}{s-\xi}ds=\frac1\pi\int_0^12a(s)b(s)\,\frac{2s}{s^2-\xi^2}\,ds<0 ,$$
because $ab$ is odd and $a,b>0$ on $(0,1)$. So $m|O|^2=-k>0$. With (4.1), $|1_I-\kappa_0|=|m-1_I|=m-1_I$.

(c) From $|V|\le K\ell/(1+|\xi|)$ and Lemma 1(a), $|V/O|\le K\ell$; hence $m\le K\ell$, $|E/O|=|V/O-\lambda|\le K\ell$, and $|\kappa_0|\le1+|1_I-\kappa_0|\le 1+m$. $\square$

**The two properties used below.** Let $g_n(\zeta)=\dfrac{(\zeta-1)(\zeta+1)}{(\zeta-1+\frac in)(\zeta+1+\frac in)}$. In $\overline{\mathbb C_+}$, $|g_n|\le1$, $g_n\to1$ off $\pm1$, and $|g_n|\,\ell\le K_n$ on $\mathbb R$.

**(4.2)** $g_n\kappa_0\in H^\infty$ and $g_nE_1/O\in H^\infty$. *Proof.* Let $O_1=(z+i)O$; $1/O_1\in H^\infty$ by Lemma 1(a). $\kappa_0=(z+i)^2k/O_1^2$ and $E_1/O=(z+i)E_1/O_1$ belong to the Smirnov class $N^+$: $k\in H^1$, $E_1\in H^2$, $1/O_1\in H^\infty$, the function $z+i$ is in $N^+$ because $1/(z+i)$ is bounded and outer, and $N^+$ is an algebra. By (c) their products with $g_n$ have bounded boundary values ($|E_1|=|E|$ on $\mathbb R$). A function in $N^+$ with bounded boundary values is in $H^\infty$ (Smirnov's maximum principle). $\square$

## 5. The map $\tau$ that carries $\Sigma$ to the interval

Let $\Sigma=\bigcup_{j=1}^N(\alpha_j,\beta_j)$, $\alpha_1<\beta_1<\alpha_2<\dots<\beta_N$, $|\Sigma|=\sum(\beta_j-\alpha_j)=2$. Put
$$e(z)=\prod_{j=1}^N\frac{z-\beta_j}{z-\alpha_j},\qquad \tau(z)=\frac{1+e(z)}{1-e(z)} .$$

**Lemma 5.** (a) $\tau$ is a real rational function that maps $\mathbb C_+$ into $\mathbb C_+$, and for $\xi\in\mathbb R$ (outside a finite set) $\tau(\xi)\in(-1,1)\iff\xi\in\Sigma$. (b) $\operatorname{Im}\tau(z)\ge\operatorname{Im}z$ in $\mathbb C_+$. (c) $\int_{\mathbb R}g(\tau(\xi))d\xi=\int_{\mathbb R}g(\eta)d\eta$ for measurable $g\ge0$.

*Proof.* (a) For $z\in\mathbb C_+$, $\log\frac{z-\beta_j}{z-\alpha_j}=\int_{\alpha_j}^{\beta_j}\frac{ds}{s-z}$, so $e(z)=\exp\int_\Sigma\frac{ds}{s-z}$ and $\operatorname{Im}\int_\Sigma\frac{ds}{s-z}=\int_\Sigma\frac{\operatorname{Im}z}{|s-z|^2}ds\in(0,\pi)$. So $e(z)\in\mathbb C_+$, and $w\mapsto\frac{1+w}{1-w}$ maps $\mathbb C_+$ to itself (real coefficients, determinant $2$). For real $\xi$ (not an end point) $e(\xi)$ is real, and $e(\xi)<0$ exactly for $\xi\in\Sigma$; and $\big|\frac{1+e}{1-e}\big|<1\iff e<0$.

(b) $\tau=\dfrac{\prod(z-\alpha_j)+\prod(z-\beta_j)}{\prod(z-\alpha_j)-\prod(z-\beta_j)}$. The denominator has degree $N-1$ with leading coefficient $\sum(\beta_j-\alpha_j)=2$, the numerator is $2z^N+\dots$. So $\tau(z)=z+O(1)$ at $\infty$. A real rational function that maps $\mathbb C_+$ into $\mathbb C_+$ has only real simple poles in $\mathbb C$, with negative residues; so
$$\tau(z)=z+\gamma_0-\sum_{i=1}^{r}\frac{\mu_i}{z-p_i},\qquad\mu_i>0, \tag{5.1}$$
and $\operatorname{Im}\tau(z)=\operatorname{Im}z\,\big(1+\sum\mu_i|z-p_i|^{-2}\big)$.

(c) (Boole.) $\tau'>0$ on $\mathbb R$ between the poles, and $\tau$ maps each of the $r+1$ intervals between consecutive poles (and $\pm\infty$) onto $\mathbb R$. So $\tau(\xi)=\eta$ has exactly $r+1$ solutions $\xi_i(\eta)$, all real and simple. They are the zeros of the polynomial $(\xi+\gamma_0-\eta)\prod(\xi-p_i)-\sum_i\mu_i\prod_{l\ne i}(\xi-p_l)$ of degree $r+1$, so by Vieta $\sum_i\xi_i(\eta)=\eta-\gamma_0+\sum p_i$, and $\sum_i\xi_i'(\eta)=1$. Substituting $\xi=\xi_i(\eta)$ on each interval, $\int g(\tau(\xi))d\xi=\int g(\eta)\sum_i\xi_i'(\eta)d\eta=\int g$. $\square$

(For $N=1$, $\Sigma=(\alpha,\alpha+2)$, $\tau(z)=z-\alpha-1$.) The map $\tau$ is the composition of the conformal map of a strip with the harmonic measure of $\Sigma$ and its conjugate function; it is the map behind the theorem of Stein and Weiss on the distribution of the Hilbert transform of $1_\Sigma$.

## 6. Proof of Theorem A and of Claim 1

Until the last paragraph $\lambda$ is the number in (1.1).

**Step 1: $\Sigma$ a finite union of bounded intervals, $|\Sigma|=2$.** (Intervals with a common end point are merged, so Section 5 applies.) $A$ is bounded, since $A\in L^1$ has compact spectrum. Let
$$\kappa=\kappa_0\circ\tau,\qquad \epsilon=\frac EO\circ\tau ,$$
analytic in $\mathbb C_+$. The functions $\kappa_0$ and $E/O$ are continuous on $\overline{\mathbb C_+}\setminus\{\pm1\}$ (Lemmas 1, 2), and $\tau$ is analytic off its finitely many poles and maps $\overline{\mathbb C_+}$ into itself; so the boundary values of $\kappa,\epsilon$ are, except at finitely many points, the compositions of the boundary values. By Lemma 5(a), (4.1) and Lemma 4(b) we have a.e. on $\mathbb R$
$$1_\Sigma-\kappa=(1_I-\kappa_0)\circ\tau,\qquad |1_\Sigma-\kappa|=(m-1_I)\circ\tau=m\circ\tau-1_\Sigma ,\qquad m\circ\tau=\lambda+2\operatorname{Re}\epsilon. \tag{6.1}$$
By Lemma 4(c) and Lemma 5(c), $|\kappa|+|\epsilon|\le K\,\ell\circ\tau$ and $\int\log^+\frac1{|\tau^2-1|}d\xi=\int\log^+\frac1{|\eta^2-1|}d\eta<\infty$; so $A\cdot(\ell\circ\tau)\in L^1$.

*(i) $\int_{\mathbb R}\mathsf H\,\kappa\,d\xi=0$.* By (4.2) $(g_n\kappa_0)\circ\tau\in H^\infty$, so $\mathsf H\cdot(g_n\kappa_0)\circ\tau\in H^1$ and its integral over $\mathbb R$ is $0$. As $n\to\infty$, $g_n\circ\tau\to1$ a.e. and the functions are dominated by $A\cdot K(\ell\circ\tau)\in L^1$.

*(ii) $\int_{\mathbb R}A\,\epsilon\,d\xi=0$.* On $\mathbb C_+$, $E=e^{2\pi icz}E_1$, hence on $\mathbb R$
$$A\cdot\Big(g_n\frac EO\Big)\circ\tau=\big[Ae^{2\pi ic\xi}\big]\cdot e^{2\pi ic(\tau(\xi)-\xi)}\cdot\Big(g_n\frac{E_1}O\Big)\circ\tau .$$
The first factor is in $H^1$, because $A$ has spectrum in $[-c,c]$. The second is the boundary function of $e^{2\pi ic(\tau(z)-z)}$, which is bounded by $1$ in $\mathbb C_+$ by Lemma 5(b). The third is in $H^\infty$ by (4.2). So the product is in $H^1$ and has integral $0$; let $n\to\infty$ as in (i).

*(iii) Conclusion.* By (i), $|\mathsf H|\le A$ and (6.1),
$$\int_\Sigma\operatorname{Re}\mathsf H=\operatorname{Re}\int(1_\Sigma-\kappa)\mathsf H\le\int(m\circ\tau-1_\Sigma)A .$$
Adding $\int_\Sigma A$ and using $m\circ\tau=\lambda+2\operatorname{Re}\epsilon$ and (ii),
$$\int_\Sigma(A+\operatorname{Re}\mathsf H)\le\int(m\circ\tau)A=\lambda\int A+2\operatorname{Re}\int\epsilon A=\lambda\int A .$$

**Step 2: general $\Sigma$, $|\Sigma|=2$.** There are finite unions $\Sigma_n$ of bounded intervals with $|\Sigma_n|=2$ and $|\Sigma\triangle\Sigma_n|\to0$ (approximate $\Sigma$ in measure, then change one end point or add a short interval to correct the measure). As $A+\operatorname{Re}\mathsf H$ is bounded by $2\|A\|_\infty$, the inequality passes to the limit.

**Step 3: $\lambda=\|P_IP_{[-c,c]}\|^2$.** By (1.1) $\psi$ is an eigenfunction of $P_{[-c,c]}\mathcal F^{-1}1_I\mathcal FP_{[-c,c]}$ with eigenvalue $\lambda$, so $\|P_IP_{[-c,c]}\|^2\ge\lambda$. Step 1 with $\Sigma=I$ and $A,\mathsf H$ from Section 1 for $S_1=[-c,0]$, $S_2=[0,c]$ give $\|P_IP_{[-c,c]}\|^2\le\lambda$.

This proves Theorem A, and by Section 1 **Claim 1: PROVED** (for all measurable $S_1\subset[x_1-c,x_1]$, $S_2\subset[x_2,x_2+c]$, $x_1\le x_2$, and all measurable $\Sigma$ with $0<|\Sigma|<\infty$). $\blacksquare$

*Remarks.* 1. $x_1=x_2$ is the known interval theorem, for which this is an independent proof. 2. The gap enters only through $\mathsf H\in H^1$. So one may replace $\hat f_2$ by $\hat f_2\,\bar\theta$ with any inner function $\theta$ of $\mathbb C_+$; $\theta=e^{2\pi ig\xi}$ is a translation of $f_2$ by $g\ge0$, i.e. an additional gap of length $g$. 3. Equality of the lengths is used only in "$A$ has spectrum in $[-c,c]$". For lengths $c_1\ne c_2$ the proof gives the bound with $2\max(c_1,c_2)$ in place of $|S|$.

## 7. Claim 2 and the exponent

**(7.1)** $C(S,\Sigma)=1/(1-\|P_\Sigma P_S\|)$ (also stated in the setting): for unit $f$, $\|(1-P_S)f\|^2+\|(1-P_\Sigma)f\|^2=2-\langle(P_S+P_\Sigma)f,f\rangle$, and for two orthogonal projections, not both $0$, $\sup_{\|f\|=1}\langle(P_S+P_\Sigma)f,f\rangle=1+\|P_\Sigma P_S\|$. So $C(S,\Sigma)$ is an increasing function of $\|P_\Sigma P_S\|\in[0,1)$. (For the pairs below $\|P_\Sigma P_S\|\le\sqrt\lambda<1$ by Claim 1.)

**First part.** Two disjoint intervals of equal length $c$ are, up to end points, $[x_1-c,x_1]$ and $[x_2,x_2+c]$ with $x_1\le x_2$, and $|S|=2c$. Claim 1 gives $\|P_\Sigma P_S\|\le\|P_IP_J\|$ with $|I|=|\Sigma|$, $|J|=|S|$; by (7.1) $C(S,\Sigma)\le C(J,I)$. (If $|\Sigma|=0$, both sides are $1$.)

**Second part.** Let $\mathcal F$ be the Fourier transform, $Rf(x)=f(-x)$. Write $\mathsf M_E$ for the multiplication by $1_E$ and $\mathsf B_E=\mathcal F^{-1}\mathsf M_E\mathcal F$. Then $\|\mathsf B_\Sigma\mathsf M_S\|=\|\mathsf M_\Sigma\mathcal F\mathsf M_S\|=\|\mathsf M_S\mathcal F^{-1}\mathsf M_\Sigma\|=\|\mathsf M_{-S}\mathcal F\mathsf M_\Sigma\|=\|\mathsf B_{-S}\mathsf M_\Sigma\|$ (adjoint, then $\mathcal F^{-1}=R\mathcal F$). So the pair $(S,\Sigma)$ has the same norm as the pair $(\Sigma,-S)$, and the first part applies to the latter when $\Sigma$ is a union of two disjoint intervals of equal length. The norm for intervals depends only on the product of the lengths. **PROVED.**

**The exponent.** Let $x=|S||\Sigma|$ and let $\lambda(x)=\|P_IP_J\|^2$ for $|I||J|=x$. It is the largest eigenvalue of the kernel $\frac{\sin\mathsf c(s-t)}{\pi(s-t)}$ on $L^2(-1,1)$ with $\mathsf c=\pi x/2$, and
$$1-\lambda=4\sqrt\pi\;\mathsf c^{1/2}e^{-2\mathsf c}(1+o(1))=2\sqrt2\,\pi\,\sqrt x\,e^{-\pi x}(1+o(1))\qquad(x\to\infty)$$
(W. H. J. Fuchs, *On the eigenvalues of an integral equation arising in the theory of band-limited signals*, J. Math. Anal. Appl. 9 (1964), 317–330). Since $1-\sqrt\lambda\ge\frac12(1-\lambda)$,
$$C(S,\Sigma)\le C(J,I)=\frac1{1-\sqrt{\lambda(x)}}\le\frac2{1-\lambda(x)} .$$
For $x\ge x_0$ the right side is $\le\frac{1}{\sqrt x}e^{\pi x}$ up to a constant, and for $x\le x_0$ it is bounded, because $\lambda$ is non-decreasing in $x$ and $\lambda(x_0)<1$. So for these pairs even
$$C(S,\Sigma)\le K_0\,\frac{e^{\pi|S||\Sigma|}}{\sqrt{1+|S||\Sigma|}}$$
with an absolute constant $K_0$; in particular the bound with $e^{(\pi+\eta)|S||\Sigma|}$ for every $\eta>0$. **PROVED.** (Check: for $\mathsf c=24$ the asymptotic value of $1-\lambda$ is $4.95\cdot10^{-20}$, the computed one $4.86\cdot10^{-20}$.) The factor $e^{\pi x}$ cannot be improved for these classes, since two intervals of length $c$ with a gap tending to $0$ approach one interval.

## 8. Are the claims correct as stated? Are they known?

**Correct as stated:** yes, both claims, with no extra hypothesis. The only degenerate case is $|\Sigma|=0$ in Claim 2 (trivial).

**Known part.** $S$ an interval, $\Sigma$ arbitrary (the case $x_1=x_2$ of Claim 1): conjectured by Donoho and Stark (SIAM J. Appl. Math. 49 (1989), 906–931, Conjecture 1); proved by them for $|S||\Sigma|\le0.8$ (IEEE Trans. Inform. Theory 39 (1993), 257–260), by O. Baeza-Guasch for $|S||\Sigma|\le1$ (arXiv:2307.04558), and without restriction by L. D. Abreu and M. Speckbacher (arXiv:2607.19192, July 2026, Theorem 1.1; preprint, not checked by me line by line). Their proof uses polynomials on the circle and a second variation under translations of blocks of zeros; the proof above is different and does not use it.

**Two intervals.** In a short search (30 December 2026, UTC) I found no source that states Claim 1 for $x_1<x_2$ or Claim 2. Related but different: arXiv:2307.04558v2, Proposition 4.1, shows that a *pointwise* comparison of Fourier transforms fails for two intervals (it says itself that this does not concern the operator norm); arXiv:2406.14921, Theorem 3, treats $\int_{-W/2}^{W/2}|\hat\chi_{I_1\cup I_2}|^2$ for characteristic functions only. A short search cannot prove novelty.

**Limits.** The method uses that the two parts lie in intervals of the *same* length $c$ and gives the constant for $2c$. It says nothing sharp about two intervals of different lengths, about three or more intervals, or about general pairs $S,\Sigma$.

## 9. The points that decide the validity; numerical checks

1. *Exact certificate.* $m-\lambda=2\operatorname{Re}(E/O)$ integrates to $0$ against every admissible $A$ (Section 6(ii)); this is algebra once $V=\lambda O+E$ (Lemma 2(b)) and $E=e^{2\pi icz}E_1$. It needs $O\ne0$ in the closed half-plane (Lemma 1(a), from the monotonicity of $\psi$ on $[0,c]$).
2. *Positivity $m\ge1_I$.* This is the only inequality about the prolate function that is not formal. Outside $I$ it is the sign of an integral; on $I$ it is Lemma 3 (maximum principle for (3.2)).
3. *Transport to arbitrary $\Sigma$.* The composition with $\tau$ keeps this orthogonality because $\operatorname{Im}\tau\ge\operatorname{Im}z$, and it keeps $H^\infty$.

Checks (not part of the proof; scripts in `n131_M2_blind_code`):
- (3.2): residual $O(h^2)$, and $y>0$, for $C=0.7,2,5$; $d>0$ and $m-1\ge1-\lambda$ at seven points of $(0,1)$ for $C=0.7,2,5,9$; $m>0$ at four points outside $I$ (`verify.py`, `verify2.py`).
- Equivalent form $\int_1^\infty F(s)s^{-2}ds>0$ of $d'(0)>0$ for $C=0.25,\dots,24$ (`pswf.py`, column "ratio(J)" $>1$; it tends to $\sqrt2$).
- Claim 1 directly: 59,063 random pairs ($\Sigma$ with 1–4 components, $|\Sigma|$ from $0.1$ to $3$, $c=1$, random gaps, partly $\Sigma$ adapted to the oscillation $1/(c+g)$): $\lambda(2c|\Sigma|)-\|P_\Sigma P_S\|^2\ge-5\cdot10^{-15}$, with the minimum for one interval against one interval (`verify3.py`).
- Supremum over $\Sigma$ by alternating maximization for eight gaps and six values of $|\Sigma|$: below $\lambda(2c|\Sigma|)$ for every positive gap; not monotone in the gap (`test1.py`).

**Second reading.** The complete text was read by a fresh reader who had only the statements file and this report. The reader re-derived every section, found no error and nothing that had to be repaired; the seven cosmetic remarks are incorporated. The reader also tried to violate Theorem A numerically for general admissible pairs ($A=|G|^2$, $\mathsf H=hG^2$, $h$ a Blaschke product of degree up to 4, also times $e^{2\pi ig\xi}$; $\Sigma$ with up to 4 components; optimization over $G$, zeros and end points): no violation; the largest value of the left side minus $\lambda\int A$ was of the size of the rounding error and occurred for constant $h$.

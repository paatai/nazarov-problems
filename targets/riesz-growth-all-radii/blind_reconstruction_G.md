Curated by Paata Ivanisvili

# N055, statements G: blind reconstruction

Start time (America/Los_Angeles): Wed Dec 30 12:51:19 AM PST 2026
End time (America/Los_Angeles): Wed Dec 30 02:02:03 AM PST 2026

Files read: the statement file (md5 96b440b763573c9dc3351637397bda9d), briefs/CHECK_BRIEF.md, and of `targets/reflectionless-square-function/constructor_A.md` (allowed) the claims and Sections 3-7. A text search in that file for the allowed facts also printed single lines of its later sections (7B, 10, 12); nothing from them was used. No level 2 request.

## Status table

| Claim | Verdict | Level | Where |
|---|---|---|---|
| 1 (Theorem G, main claim) | PROVED, for all non-integer $s\in(\frac43,3)$, $d>s+1$ | 1 | Part C, C5-C6 |
| 2 (Proposition 7.1, Liouville) | PROVED | 1 | Part B |
| 3 (Proposition 6.3, thinness) | PROVED, with the thickness $Ct^2/T$, no loss of powers of $T$ | 1 | Part C, C1-C4 |

Part B is independent of Part C. Part C uses Claim 2 only in Proposition C5. Numbers like (4.4), (F1), 6.1 refer to the text `constructor_A.md`, numbers like (B.4), (C.5) to this report.

# Part B. Proof of Claim 2

**B0. Conventions.** $k\ge2$, $k-1<s<k$, $\alpha=k+1-s\in(1,2)$, $\kappa_c=2(k-s)=2\alpha-2$. All functions and measures live on $\mathbb R^k$, $K=K_s$. $\Phi\in C_c^\infty(B(0,1))$ is radial, $\ge0$, $\int\Phi=1$, $\Phi>0$ on $B(0,\frac34)$; $g_r(x)=r^{-k}g(x/r)$. For a finite measure $\nu$: $u_r=\nu*\Phi_r$ and $\omega_\nu(r)=\|r\nabla u_r\|_{L^3(\mathbb R^k)}$.

(B.1) *If $\psi$ is Lipschitz with support in $B(0,R_0)$ and $\int\psi=0$, then $\|\nu*\psi_r\|_3\le C(\psi)\big[\omega_\nu(r)+\int_0^r\frac\delta r\omega_\nu(\delta)\frac{d\delta}\delta\big]$; $C(\psi)$ depends on $R_0$ and the Lipschitz norm.*

Proof. Let $\Theta(x)=x\Phi(x)$. Then $\delta\partial_\delta\Phi_\delta=-(\operatorname{div}\Theta)_\delta=-\delta\operatorname{div}\Theta_\delta$, so $\delta\partial_\delta(\Phi_\delta*\Phi_\delta)=-2(\delta\nabla\Phi_\delta)*\Theta_\delta$ and
$$\nu*\psi_r=\nu*\Phi_r*\Phi_r*\psi_r+2\int_0^r(\delta\nabla u_\delta)*\Theta_\delta*\psi_r\,\frac{d\delta}\delta .$$
As $\int\Theta=0$, $\|\Theta_\delta*\psi_r\|_1\le C\delta/r$. The function $\Phi*\psi\in C_c^\infty$ has integral $0$, so it is $\operatorname{div}\Xi$ with $\Xi\in C_c^\infty$, and the first term is $(r\nabla u_r)*\Xi_r$. $\square$

**B1. The cubic identity beyond $\kappa_c$.** Let $0<\kappa<\alpha$, $s'=s+\kappa<k+1$, $\sigma=s+\kappa/2$, $f\in C_c^\infty(\mathbb R^k)$ real, $w=(1-s')^{-1}|\cdot|^{1-s'}*f$ (smooth), $J_\kappa(f)=\int f\,R^sf\cdot\nabla w\,dx$. For $\kappa>\kappa_c$ let $\tau=\frac12(\kappa-\kappa_c)=\sigma-k\in(0,\frac{2-\alpha}2)$. For $x\in\mathbb R^k$ let $f^x_{lm}(\rho)=\int_{S}f(x+\rho\omega)Y_{lm}(\omega)d\omega$ and
$$M^x_{lm}(\xi)=\int_0^\infty\rho^{-\tau-i\xi}\big(f^x_{lm}(\rho)-f^x_{lm}(0)\big)\frac{d\rho}\rho ;$$
only for $l=0$ a term is subtracted; the integral converges absolutely ($f_{lm}^x(\rho)-f_{lm}^x(0)=O(\rho)$).

**Lemma B1.** *Let $\kappa_c<\kappa<\alpha$. With $\beta_l$ and $c=c(k,s,\kappa)$, $k_0$ from Theorem 4 (for $d=k$; the formulas make sense for $s'<k+1$)*
$$J_\kappa(f)=\int f(x)\sum_{l,m}\int_{\mathbb R}\big(\beta_l(\xi)+\gamma_\tau\big)|M^x_{lm}(\xi)|^2d\xi\,dx,\qquad\gamma_\tau=c\,\tau\,k_0(-i\tau).$$

Proof. *(a)* As in 3.1, $J_\kappa(f)=\int f(x)Q_x\,dx$, $Q_x=\int[(y-x)\cdot\nabla w(y)-(1-\frac\kappa2)(w(y)-w(x))]|y-x|^{-s-1}f(y)dy$: $w$ is smooth, so the integrand is $O(|y-x|^{-s})$, $s<k$. Let $x=0$ and expand $f$ and $w$ in spherical harmonics: $Q_0=\sum_{lm}Q^{lm}$, $Q^{lm}=\int_0^\infty[\rho w_{lm}'-(1-\frac\kappa2)(w_{lm}(\rho)-w_{lm}(0))]\rho^{k-s-1}f_{lm}(\rho)\frac{d\rho}\rho$.

*(b)* Let $\alpha_l(t)$ be the Funk–Hecke coefficient of the kernel $\alpha(t,\cdot)$ of 3.2. It is $O(e^{\kappa t/2})$ for $t\to-\infty$, $O(e^{-(1-\kappa/2)t})$ for $t\to\infty$ and $O(1+|t|^{k-s'})$ at $t=0$ (up to a logarithm if $s'=k$), so it is integrable for all $\kappa<\alpha$, analytic in $\kappa$, and (3.1), $\widehat\alpha_l=-\frac{C_1}{s'-1}k_l$, continues from $s'<k$ to $s'<k+1$. If $l\ge1$ or $\kappa<\kappa_c$, then $H_{lm}(t)=e^{(k-\sigma)t}f_{lm}(e^t)$ and $H'_{lm}$ are in $L^1\cap L^2$, and as in 3.2 $Q^{lm}=\int\beta_l(\xi)|\widehat H_{lm}(\xi)|^2d\xi$.

*(c) Crossing $\kappa_c$ for $l=0$.* Write $f_0=f_{00}$, $M(z)=\int_0^\infty\rho^{k-z}f_0(\rho)\frac{d\rho}\rho$. $f_0$ is a smooth even function with compact support, so $M$ is analytic in $\operatorname{Re}z<k$, continues to $\operatorname{Re}z<k+2$ with one simple pole, $M(z)=\frac{f_0(0)}{k-z}+\dots$ at $z=k$, and decays faster than every power on vertical lines. For $k<\operatorname{Re}z<k+2$, $M(z)=\int_0^\infty\rho^{k-z}(f_0(\rho)-f_0(0))\frac{d\rho}\rho$; so $M^x_{00}(\xi)=M(\sigma+i\xi)$ if $\sigma>k$. Since $\beta_0(\xi)=c\,\xi\operatorname{Im}k_0(\xi)$ and $k_0(-\xi)=\overline{k_0(\xi)}$, for $\kappa<\kappa_c$
$$Q^{00}=\int_{\mathbb R}\Pi(\xi)d\xi,\qquad\Pi(\xi)=\frac ci\,\xi\,k_0(\xi)M(\sigma+i\xi)M(\sigma-i\xi).$$
In a strip $|\operatorname{Im}\xi|<\delta_0$, for $\kappa$ near $\kappa_c$: $k_0$ is analytic (its poles are at $i(\sigma+2j)$ and $i(1-\frac\kappa2)-2ij$, $j\ge0$, so with $\delta_0<\min(1-\frac{\kappa}2,1+\frac\kappa2)$ there is none), $M(\sigma+i\xi)$ has its pole at $i\xi=k-\sigma$, where $k_0$ vanishes because of the factor $1/\Gamma(\frac{k-\sigma-i\xi}2)$, and $M(\sigma-i\xi)$ has its pole at $\xi_0=i(k-\sigma)$. For $\kappa<\kappa_c$ we have $\operatorname{Im}\xi_0>0$, so $Q^{00}=\int_{\operatorname{Im}\xi=-\delta}\Pi$. Both sides are analytic in $\kappa$ near $\kappa_c$ ($|k-\sigma|<\delta<\delta_0$), so this remains true for $\kappa>\kappa_c$ near $\kappa_c$, where $\xi_0=-i\tau$ lies between the two lines:
$$Q^{00}=\int_{\mathbb R}\Pi\,d\xi+2\pi i\operatorname{Res}_{\xi=-i\tau}\Pi .$$
Near $\xi_0$, $M(\sigma-i\xi)=\frac{f_0(0)}{i(\xi-\xi_0)}+\dots$, and $\sigma+i\xi_0=k+2\tau$. So the last term is $\frac{2\pi c}{i}\,\xi_0k_0(\xi_0)M(k+2\tau)f_0(0)=-2\pi c\,\tau k_0(-i\tau)f_0(0)M(k+2\tau)$. As $f_0(0)=|S|^{1/2}f(0)$ and $f_0(\rho)=|S|^{-1/2}\int_Sf(\rho\omega)d\omega$, it equals
$$2\pi\gamma_\tau\,f(0)\int\frac{f(0)-f(y)}{|y|^{k+2\tau}}dy .$$
Both sides of the resulting formula are analytic in $\kappa\in(\kappa_c,\alpha)$ (here $0<\tau<\frac12$, no other pole is met), so it holds for all these $\kappa$.

*(d)* Multiply by $f(x)$ and integrate. By symmetry ($2\tau<1$, absolute convergence)
$$\int f(x)^2\!\int\frac{f(x)-f(y)}{|x-y|^{k+2\tau}}dy\,dx=\frac12\iint\frac{(f(x)-f(y))^2(f(x)+f(y))}{|x-y|^{k+2\tau}}=\int f(x)\!\int\frac{(f(x)-f(y))^2}{|x-y|^{k+2\tau}}dy\,dx,$$
and by Parseval on $S$ and Plancherel in $\log\rho$ the inner integral of the last expression is $\sum_{lm}\int_0^\infty|f^x_{lm}(\rho)-f^x_{lm}(0)|^2\rho^{-2\tau}\frac{d\rho}\rho=\frac1{2\pi}\sum_{lm}\int|M^x_{lm}(\xi)|^2d\xi$. This gives the term with $\gamma_\tau$. $\square$

(B.2) In particular $\int f(x)\sum_{lm}\int|M^x_{lm}|^2d\xi\,dx=\pi\iint\frac{(f(x)-f(y))^2(f(x)+f(y))}{|x-y|^{k+2\tau}}dxdy$.

**B2. Lower bounds for the multipliers.** Fix $\tau_1<\frac{2-\alpha}2$ and let $0<\tau\le\tau_1$, $\kappa=\kappa_c+2\tau$. Constants depend only on $k,s,\tau_1$.

**Lemma B2.** *There are $c_2>0$, $N_0$ with $\beta_l(\xi)\ge c_2(1+l+|\xi|)^{-N_0}\min(1,\xi^2)$ for all $l\ge0$, $\xi\in\mathbb R$, and $\gamma_\tau\ge c_2\tau^2$.*

Proof. *$\gamma_\tau$.* $k_0(-i\tau)=\dfrac{\Gamma(\frac k2+\tau)\Gamma(\frac{k-1-s}2)}{\Gamma(-\tau)\Gamma(\frac{s+1}2)}$, $\frac{k-1-s}2\in(-\frac12,0)$, so $\Gamma(\frac{k-1-s}2)<0$, and $\frac1{\Gamma(-\tau)}=\frac{-\tau}{\Gamma(1-\tau)}$. Hence $k_0(-i\tau)\ge c\tau$; $c(k,s,\kappa)$ is bounded below.

*$\beta_l$.* Use the notation of 3.3, $\xi>0$, $\eta=\xi/2$: $a_l=\frac{l-1+\kappa/2}2>-\frac12$, $M=\frac{s+1}2$, $N=\frac{k+1-s'}2=\frac{\alpha-\kappa}2\in[N_1,\frac12)$ with $N_1=\frac{2-\alpha}2-\tau_1>0$. The arguments of 3.3 use only $N>0$, $N\le2$, so $0<\theta_l<\pi$ and $\beta_l(\xi)=c\,\xi|k_l(\xi)|\sin\theta_l>0$.

$l\ge1$: then $a_l\ge\kappa_c/4>0$. The term $n=0$ of the series in 3.3 gives $\theta_l\ge\int_{a_l}^{a_l+N}\eta\frac{(u+M)^2-u^2}{(u^2+\eta^2)((u+M)^2+\eta^2)}du\ge c\,\eta(1+l+\eta)^{-4}$, and by (3.5), $\pi-\theta_l\ge E_l\ge A_\eta(a_l+M+N)-A_\eta(a_l+M)\ge c\,\eta(1+l+\eta)^{-2}$ ($A_\eta$ increases, $N\le2$). So $\sin\theta_l\ge c\min(1,\eta)(1+l+\eta)^{-4}$. By Stirling's formula $|\Gamma(u+i\eta)|/|\Gamma(u+N+i\eta)|\ge c(1+u+\eta)^{-1}$ for $u\ge\kappa_c/4$, $0<N\le\frac12$; with $u=a_l$ and $u=a_l+M$ this gives $|k_l(\xi)|\ge c(1+l+\eta)^{-2}$.

$l=0$: for $\xi\ge\xi_1>0$ the bound follows from continuity and positivity on compact sets and, as in 3.4, from Stirling's formula for $\xi\to\infty$ ($|k_0|\eta^{2N}\to1$, $\theta_0=MN/\eta+O(\eta^{-2})$, uniformly). For $\xi\to0$ let $a=a_0$, $b=a_0+N=\frac{k-\sigma}2=-\frac\tau2$; so $-\frac12<a<b\le0$. Then $\xi^{-1}\operatorname{Im}k_0(\xi)$ converges, uniformly in $\tau\in[0,\tau_1]$, to
$$\frac12\,\frac{\Gamma(a+M)\Gamma(a)}{\Gamma(b)\Gamma(b+M)}\big[\Psi(b)-\Psi(a)-\Psi(b+M)+\Psi(a+M)\big]$$
(for $b=0$ this is read as the limit $-\frac{\Gamma(a+M)\Gamma(a)}{2\Gamma(M)}>0$). For $b<0$ the quotient is positive ($\Gamma(a),\Gamma(b)<0$) and the bracket is $\int_a^b(\Psi'(u)-\Psi'(u+M))du>0$, since $|u+n|<u+n+M$ for $u>-\frac12$, $n\ge0$. The limit is continuous in $\tau$, so it is bounded below, and $\beta_0(\xi)\ge c\,\xi^2$ for small $\xi$. $\square$

**B3. Centred square functions.** For $\phi\in C_c^\infty(\mathbb R^k)$ and $\lambda\in[\frac12,2]$ let $\phi^{(\lambda)}=\phi-\lambda^k\phi(\lambda\,\cdot)$ and $W_r[\phi](x)=r^{-k}\int\phi^{(\lambda)}(\frac{y-x}r)f(y)dy$.

**Lemma B3.** *Let $\mathcal B$ be a bounded set in $C_c^\infty(B(0,R_0))$. For $0<\tau\le\tau_1$, $0\le f\in C_c^\infty(\mathbb R^k)$, $\phi\in\mathcal B$, $\lambda\in[\frac12,2]$:*
$$\int f(x)\int_0^\infty|W_r[\phi](x)|^2r^{-2\tau}\frac{dr}r\,dx\le C(\mathcal B)\,J_\kappa(f),\qquad\kappa=\kappa_c+2\tau .$$

Proof. $\int\phi^{(\lambda)}=0$, so $f(y)$ may be replaced by $f(y)-f(x)$. With $\varphi_{lm}(u)=\int_S\phi^{(\lambda)}(u\omega)Y_{lm}(\omega)d\omega$, $W_r[\phi](x)=\sum_{lm}\int_0^\infty\varphi_{lm}(\frac\rho r)(\frac\rho r)^k(f^x_{lm}(\rho)-f^x_{lm}(0))\frac{d\rho}\rho$, and taking the Mellin transform in $r$,
$$\int_0^\infty r^{-\tau-i\xi}W_r[\phi](x)\frac{dr}r=\sum_{lm}M^x_{lm}(\xi)q_{lm}(\xi),\qquad q_{lm}(\xi)=\int_0^\infty\varphi_{lm}(u)u^{k+\tau+i\xi}\frac{du}u .$$
Since $\Delta_S=|x|^2\Delta-(x\cdot\nabla)^2-(k-2)x\cdot\nabla$ and $x\cdot\nabla$ map $\mathcal B$ into bounded sets, partial integration gives $|q_{lm}(\xi)|\le C_n(1+l+|\xi|)^{-n}$ for all $n$, and the same for $q_{lm}'$. By the substitution $u\to u/\lambda$ in the second part of $\phi^{(\lambda)}$, $q_{lm}(0)=(1-\lambda^{-\tau})\int_0^\infty\int_S\phi(u\omega)Y_{lm}d\omega\,u^{k+\tau}\frac{du}u$, so $|q_{lm}(0)|\le C_n\tau(1+l)^{-n}$. Hence $|q_{lm}(\xi)|^2\le C_n(1+l+|\xi|)^{-n}(\min(1,\xi^2)+\tau^2)$. There are at most $C(1+l)^{k}$ indices $m$ for each $l$. By Cauchy–Schwarz and Lemma B2, for large $n$
$$\Big|\sum_{lm}M^x_{lm}q_{lm}\Big|^2\le C\sum_{lm}(1+l+|\xi|)^{-N_0}(\min(1,\xi^2)+\tau^2)|M^x_{lm}|^2\le C\sum_{lm}(\beta_l(\xi)+\gamma_\tau)|M^x_{lm}(\xi)|^2 .$$
Integrate in $\xi$ (Plancherel) and against $f(x)dx$, and use Lemma B1. $\square$

**B4. Uniform coercivity.**

**Proposition B4.** *There is $c_4=c_4(k,s,\tau_1)>0$ with $J_\kappa(f)\ge c_4\int_0^\infty\omega_f(r)^3r^{-2\tau}\frac{dr}r$ for $0<\tau\le\tau_1$, $\kappa=\kappa_c+2\tau$, $0\le f\in C_c^\infty(\mathbb R^k)$.*

Proof. $\tau\in(0,\tau_1]$ is fixed; no constant depends on it. *(1) Two centres.* Let $\lambda=1+\varsigma$, $0<\varsigma\le\frac14$. For $z\in\mathbb R^k$, $r>0$ let $\psi(y)=\Phi_r(z-y)$, and for a centre $x$ let $\delta_{x,\lambda}\psi(y)=\lambda^k\psi(x+\lambda(y-x))$. A direct computation gives $\delta_{x',1/\lambda}\delta_{x,\lambda}\psi(y)=\psi(y+\varsigma(x'-x))$. Pairing with $f$ we get, for all $x,x'\in B(z,r)$,
$$u_r(z-\varsigma(x'-x))-u_r(z)=\langle f,\delta_{x',1/\lambda}\tilde\psi-\tilde\psi\rangle+\langle f,\delta_{x,\lambda}\psi-\psi\rangle,\qquad\tilde\psi=\delta_{x,\lambda}\psi .$$

Both terms on the right are, up to sign and factors $\lambda^{\pm k}$, of the form $W_r[\phi](\cdot)$: the second one at the centre $x$ with $\phi=\Phi(v-\cdot)$, $v=\frac{z-x}r$, and the dilation $\lambda$; the first one at the centre $x'$ with $\phi=\Phi(v'-\lambda\,\cdot)$, $v'=v-\lambda\frac{x'-x}r$, and the dilation $1/\lambda$. Here $|v|,|v'|\le4$. Let $S_r(x)$ be the supremum of the moduli of these functions at the centre $x$ over $|v|,|v'|\le4$. By Sobolev's inequality in $v$ and $v'$, $S_r(x)^2$ is at most a finite sum of integrals over $|v|\le5$ of $|W_r[\partial_v^\gamma\phi_v](x)|^2$, so by Lemma B3
$$\int_0^\infty P(r)r^{-2\tau}\frac{dr}r\le C\,J_\kappa(f),\qquad P(r)=\int f(x)S_r(x)^2dx ,$$
with $C$ independent of $\tau$ (and of $\varsigma$, since $\lambda$ stays in $[\frac12,2]$).

*(2) Integration.* Let $D(z,r)=r^{-k}\int_{B(z,r)}f$, and for $D(z,r)>0$ let $X,X'$ be independent with the law $f1_{B(z,r)}dx/\int_{B(z,r)}f$. By (1), $\mathbb E|u_r(z-\varsigma(X'-X))-u_r(z)|^2\le4\,\mathbb E\,S_r(X)^2$, so
$$\int D(z,r)\,\mathbb E|u_r(z-\varsigma(X'-X))-u_r(z)|^2dz\le4\int r^{-k}\int_{B(z,r)}f(x)S_r(x)^2dx\,dz=C\,P(r).\tag{B.3}$$

*(3) Four cases for a point $z$.* Let $0<\varsigma\ll\eta_1\ll1$, $p(z)=|r\nabla u_r(z)|$, $\mathcal Y(z)=\sup_{B(z,r)}r^2|\nabla^2u_r|$; note $p(z)\le CD(z,r)$.

(I) *There is no slab $\{y:|n\cdot(y-x_0)|<\eta_1r\}$ ($|n|=1$) that contains more than half of the mass of $f1_{B(z,r)}$, and $\mathcal Y(z)\le\varsigma^{-1/2}p(z)$.* Take $n=\nabla u_r(z)/|\nabla u_r(z)|$. For fixed $X$, $|n\cdot(X'-X)|\ge\eta_1r$ has probability $\ge\frac12$, and Taylor's formula gives $|u_r(z-\varsigma(X'-X))-u_r(z)|\ge\varsigma\eta_1p(z)-2\varsigma^2\mathcal Y(z)\ge\frac12\varsigma\eta_1p(z)$ on this event, if $\varsigma^{1/2}\le\frac{\eta_1}4$. So $p(z)^3\le C\,D(z,r)p(z)^2\le C(\varsigma\eta_1)^{-2}D(z,r)\mathbb E|\dots|^2$.

(II) *$\mathcal Y(z)>\varsigma^{-1/2}p(z)$.* Then $p(z)^3\le\varsigma^{3/2}\mathcal Y(z)^3$.

(III) *$D(z,8r)\ge\eta_1^{-1/2}D(z,r)$.* Since $u_{32r}(z)\ge cD(z,8r)$ and $u_{r/2}(z)\le CD(z,r)$, for small $\eta_1$ we have $u_{32r}(z)\ge2u_{r/2}(z)$, hence $D(z,8r)\le C\int_{r/2}^{32r}|\delta\partial_\delta u_\delta(z)|\frac{d\delta}\delta$ and
$$p(z)^3\le CD(z,r)^3\le C\eta_1^{3/2}\Big(\int_{r/2}^{32r}|\delta\partial_\delta u_\delta(z)|\frac{d\delta}\delta\Big)^3 .$$

(IV) *Some slab $T$ of half-width $\eta_1r$ contains more than half of the mass of $f1_{B(z,r)}$, and $D(z,8r)<\eta_1^{-1/2}D(z,r)$.* Cover $T\cap B(z,r)$ by $m\le C\eta_1^{-(k-1)}$ balls $B_i$ of radius $\eta_1r$ with centres in it, and let $D_i=(\eta_1r)^{-k}\int_{B_i}f$. The balls with $D_i<c_5\eta_1^{-1}D(z,r)$ contain together at most $mc_5\eta_1^{k-1}D(z,r)r^k\le\frac14\int_{B(z,r)}f$, if $c_5=c_5(k)$ is small. So the other (heavy) balls satisfy $\sum D_i\ge\frac14\eta_1^{-k}D(z,r)$, and by Hölder's inequality $\sum_{heavy}D_i^3(\eta_1r)^k\ge m^{-2}(\frac14\eta_1^{-k}D(z,r))^3(\eta_1r)^k\ge c\,\eta_1^{-2}D(z,r)^3r^k$. For $y$ in a heavy ball, $u_{4\eta_1r}(y)\ge cD_i\ge c\eta_1^{-1}D(z,r)\ge c\eta_1^{-1/2}D(z,8r)\ge c\eta_1^{-1/2}u_{4r}(y)\ge2u_{4r}(y)$, so $D_i\le C\int_{4\eta_1r}^{4r}|\delta\partial_\delta u_\delta(y)|\frac{d\delta}\delta$. The balls can be chosen with bounded overlap; therefore
$$p(z)^3\le CD(z,r)^3\le C\eta_1^2r^{-k}\int_{B(z,2r)}\Big(\int_{4\eta_1r}^{4r}|\delta\partial_\delta u_\delta(y)|\frac{d\delta}\delta\Big)^3dy .$$

*(4) Conclusion.* The kernels of $\delta\partial_\delta u_\delta=-f*(\operatorname{div}\Theta)_\delta$ and of $r^2\nabla^2u_r(\cdot+rv)$, $|v|\le1$, have integral $0$; so by (B.1), with $\bar\omega(r)=\omega_f(r)+\int_0^r\frac\delta r\omega_f(\delta)\frac{d\delta}\delta$, $\|\delta\partial_\delta u_\delta\|_3\le C\bar\omega(\delta)$, and by Sobolev's inequality in $v$, $\|\mathcal Y\|_3\le C\bar\omega(r)$. Integrate the four estimates over $z$ and use (B.3):
$$\omega_f(r)^3\le C(\varsigma\eta_1)^{-2}P(r)+C\varsigma^{3/2}\bar\omega(r)^3+C(\eta_1^{3/2}+\eta_1^2)\Big(\log\frac{16}{\eta_1}\Big)^2\int_{4\eta_1r}^{32r}\bar\omega(\delta)^3\frac{d\delta}\delta .$$
Multiply by $r^{-2\tau}\frac{dr}r$ and integrate over $(0,\infty)$. We have $\int_0^\infty\bar\omega^3r^{-2\tau}\frac{dr}r\le C\int_0^\infty\omega_f^3r^{-2\tau}\frac{dr}r=:C\mathcal I$ (Hölder and Fubini, as $\int_\delta^\infty\frac\delta rr^{-2\tau}\frac{dr}r\le\delta^{-2\tau}$), and for the last term we use $\int_0^\infty r^{-2\tau}\int_{4\eta_1r}^{32r}g(\delta)\frac{d\delta}\delta\frac{dr}r=\int_0^\infty g(\delta)\int_{\delta/32}^{\delta/(4\eta_1)}r^{-2\tau}\frac{dr}r\frac{d\delta}\delta\le32^{2\tau}\log\frac8{\eta_1}\int_0^\infty g(\delta)\delta^{-2\tau}\frac{d\delta}\delta$. So
$$\mathcal I\le C(\varsigma\eta_1)^{-2}CJ_\kappa(f)+C\Big[\varsigma^{3/2}+\eta_1^{3/2}\Big(\log\frac{16}{\eta_1}\Big)^3\Big]\mathcal I .$$
Fix first $\eta_1$ and then $\varsigma\le\eta_1^2/16$ so small that the bracket times $C$ is at most $\frac12$. $\mathcal I$ is finite: $\omega_f(r)\le C_fr$ for $r\le1$ and $\omega_f(r)^3\le C_fr^{-2k}$ for $r\ge1$. So $\mathcal I\le CJ_\kappa(f)$. $\square$

**B5. Commutators.** Let $\nu$ be a finite measure with compact support and $\nu(B(x,r))\le C_\nu r^{s-A}$ for all $x$, $r>0$, with some $A<1$. For Lipschitz $X:\mathbb R^k\to\mathbb R^k$ let
$$\langle\nu V,X\rangle=\frac12\iint K(x-y)\cdot(X(x)-X(y))d\nu(x)d\nu(y);$$
this converges absolutely, because $\int_{|x-y|<1}|x-y|^{1-s}d\nu(y)\le C\int_0^2r^{-A}dr$. Let $f_\varepsilon=\nu*\Phi_\varepsilon$, $V=K*\nu\in L^1_{loc}$, $V_\varepsilon=V*\Phi_\varepsilon$, $(\nu V)_\varepsilon(x)=\langle\nu V,\Phi_\varepsilon(x-\cdot)\,\cdot\rangle$ (that is, $(\nu V)_\varepsilon\cdot e=\langle\nu V,\Phi_\varepsilon(x-\cdot)e\rangle$), $r_\varepsilon=f_\varepsilon V_\varepsilon-(\nu V)_\varepsilon$, and $\Psi_\varepsilon=\nabla w$ for $f=f_\varepsilon$ and the exponent $\kappa=\kappa_c+2\tau$, $0<\tau\le\tau_1$. For $b,a>0$ let $\mathsf w_{b,a}(t)=t^b$ for $t\le1$, $t^{-a}$ for $t\ge1$.

**Lemma B5.** *With $\omega=\omega_\nu$, $b_*=\frac{\alpha-1}2$, $a_1=\frac12(2-\alpha+2\tau_1)$, $a_2=\alpha-1+2\tau$:*

(B.4) $\|r_\varepsilon\|_{3/2}\le C\varepsilon^{\alpha-1}\int_0^\infty\omega(r)^2\mathsf w_{b_*,a_1}(\tfrac r\varepsilon)\frac{dr}r$, $\quad\|\nabla V_\varepsilon\|_3\le C\varepsilon^{\alpha-2}\int_0^\infty\omega(r)\mathsf w_{1,a_1}(\tfrac r\varepsilon)\frac{dr}r$,

(B.5) $\|\Psi_\varepsilon\|_3\le C\varepsilon^{\alpha-1-\kappa}\int_0^\infty\omega(r)\mathsf w_{1,a_2}(\tfrac r\varepsilon)\frac{dr}r$,

(B.6) $\int|r_\varepsilon||\Psi_\varepsilon|dx\le C\varepsilon^{-2\tau}\int_0^\infty\omega(r)^3\mathsf w_{b_*,a_*}(\tfrac r\varepsilon)\frac{dr}r$, $\quad a_*=\min(a_1,a_2)>2\tau$.

*$C$ depends only on $k,s,\tau_1$; the right sides may be infinite.*

Proof. *(B.5) and the second part of (B.4).* Let $1=\chi_0+\sum_{j\ge1}\chi(2^{-j}\cdot)$ be a radial dyadic partition of unity, $\chi_0\in C_c^\infty(B(0,2))$, $\chi\in C_c^\infty(\frac12<|x|<2)$. The kernel of $\Psi_\varepsilon$ is $\nabla(\frac{|\cdot|^{1-s'}}{1-s'})*\Phi_\varepsilon=\nabla G_\varepsilon$, $G_\varepsilon=\varepsilon^{1-s'}G(\cdot/\varepsilon)$ with a smooth function $G$, $|\partial^\gamma G(x)|\le C(1+|x|)^{1-s'-|\gamma|}$. Then $\nabla G_\varepsilon=\sum_{j\ge0}\nabla(\chi_j(\cdot/\varepsilon)G_\varepsilon)$, and the $j$-th term is $r^{k-s'}\psi^{j}_r$ with $r=2^j\varepsilon$, $\int\psi^j=0$ and bounded Lipschitz norms. By (B.1) $\|\Psi_\varepsilon\|_3\le C\sum_j(2^j\varepsilon)^{k-s'}\bar\omega(2^j\varepsilon)$, where $k-s'=\alpha-1-\kappa=-(\alpha-1+2\tau)=-a_2$ and $\bar\omega(r)=\omega(r)+\int_0^r\frac\delta r\omega(\delta)\frac{d\delta}\delta$. This is (B.5): for $r'\le r\le2r'$ the kernel $r\nabla\Phi_r$ is a Lipschitz kernel with integral $0$ at the scale $r'$, so $\omega(r)\le C\bar\omega(r')$, and sums over dyadic radii are bounded by integrals. For $\nabla V_\varepsilon$ the kernel is $\nabla K_\varepsilon$, $K_\varepsilon=K*\Phi_\varepsilon$, and in the same way $\|\nabla V_\varepsilon\|_3\le C\sum_j(2^j\varepsilon)^{k-s-1}\bar\omega(2^j\varepsilon)$, $k-s-1=\alpha-2=-(2-\alpha)$, and $a_1<2-\alpha$.

*First part of (B.4).* For $\delta>0$ let $r_{\varepsilon,\delta}=(f_\delta)*\Phi_\varepsilon\,(V_\delta)*\Phi_\varepsilon-(f_\delta V_\delta)*\Phi_\varepsilon$. Then $r_{\varepsilon,\delta}\to r_\varepsilon$ pointwise for $\delta\to0$: symmetrizing in $(y,z)$, $\int f_\delta V_\delta\cdot X=\frac12\iint d\nu(y)d\nu(z)\int\Phi_\delta(q)(K*\Phi_\delta)(y-z+q)\cdot[X(y+q)-X(z-q)]dq$, the inner integral is $O(|y-z|^{1-s})$ and tends to $K(y-z)\cdot(X(y)-X(z))$. So by Fatou it is enough to bound $\|r_{\varepsilon,\delta}\|_{3/2}$ uniformly in $\delta$. Write $f_\delta=\int_0^\infty g_\rho\frac{d\rho}\rho$, $V_\delta=\int_0^\infty G_\sigma\frac{d\sigma}\sigma$ with $g_\rho=-\rho\partial_\rho(f_\delta*\Phi_\rho)=f_\delta*(\operatorname{div}\Theta)_\rho$, $G_\sigma=K*g_\sigma$. With $h_\rho=f_\delta*\Theta_\rho$ and $H_\sigma=K*h_\sigma$ (a matrix) we have $g_\rho=\rho\operatorname{div}h_\rho$, $G_\sigma=\sigma\operatorname{div}H_\sigma$. By (B.1)
$$\|g_\rho\|_3+\|\rho\nabla g_\rho\|_3+\|h_\rho\|_3\le C\bar\omega(\rho),\quad\|G_\sigma\|_3+\|\sigma\nabla G_\sigma\|_3+\|H_\sigma\|_3\le C\sigma^{\alpha-1}\hat\omega(\sigma),$$
$\hat\omega(\sigma)=\bar\omega(\sigma)+\int_\sigma^\infty(\frac\sigma r)^{2-\alpha}\bar\omega(r)\frac{dr}r$. [For $G_\sigma$, $H_\sigma$: the kernels are $\sigma^{k-s}(K*\operatorname{div}\Theta)_\sigma$, $\sigma^{k-s}(K*\Theta)_\sigma$; $K*\Theta$ is smooth, $O((1+|x|)^{-s-1})$ because $\int\Theta=0$, and has integral $0$ since $\widehat K(\xi)\widehat\Theta(\xi)=O(|\xi|^{2-\alpha})$; cut it dyadically and correct the integrals of the pieces by telescoping: a sum of kernels with integral $0$ at the scales $2^j\sigma$ with the factors $2^{-j(s+1-k)}$, $s+1-k=2-\alpha$. The same for the derivatives.]

For $a=g_\rho$, $b=G_\sigma$ let $\mathsf c(a,b)=a_\varepsilon b_\varepsilon-(ab)_\varepsilon$ ($a_\varepsilon=a*\Phi_\varepsilon$). We have $\|\mathsf c(g_\rho,G_\sigma)\|_{3/2}\le Cm(\rho,\sigma)\sigma^{\alpha-1}\bar\omega(\rho)\hat\omega(\sigma)$ with
- $m=\frac\varepsilon\rho\frac\varepsilon\sigma$ for $\rho,\sigma\ge\varepsilon$, from $\mathsf c(a,b)(x)=-\frac12\iint\Phi_\varepsilon(y)\Phi_\varepsilon(z)(a(x-y)-a(x-z))(b(x-y)-b(x-z))dydz$;
- $m=\frac\rho\sigma$ for $\rho<\varepsilon\le\sigma$: $\mathsf c(a,b)(x)=\int\Phi_\varepsilon(y)a(x-y)(b_\varepsilon(x)-b(x-y))dy$ with $a=\rho\operatorname{div}h_\rho$, integrate by parts; in the same way $m=\frac\sigma\rho$ for $\sigma<\varepsilon\le\rho$;
- $m=\min(\frac\rho\sigma,\frac\sigma\rho)$ for $\rho,\sigma<\varepsilon$: $\|a_\varepsilon\|_3\le C\frac\rho\varepsilon\bar\omega(\rho)$, $\|b_\varepsilon\|_3\le C\frac\sigma\varepsilon\sigma^{\alpha-1}\hat\omega(\sigma)$, and for $\rho\le\sigma$, $ab=\rho\operatorname{div}(h_\rho b)-\rho h_\rho\cdot\nabla b$, so $\|(ab)_\varepsilon\|_{3/2}\le C(\frac\rho\varepsilon+\frac\rho\sigma)\sigma^{\alpha-1}\bar\omega(\rho)\hat\omega(\sigma)$; symmetrically for $\sigma\le\rho$.

Integrate over $\frac{d\rho}\rho\frac{d\sigma}\sigma$ and use $\bar\omega(\rho)\hat\omega(\sigma)\le\bar\omega(\rho)^2+\hat\omega(\sigma)^2$: $\|r_{\varepsilon,\delta}\|_{3/2}\le C\varepsilon^{\alpha-1}\int(\bar\omega^2+\hat\omega^2)(r)\mathsf w_{\alpha-1,2-\alpha}(\frac r\varepsilon)\frac{dr}r$. By Cauchy–Schwarz and Fubini $\bar\omega,\hat\omega$ may be replaced by $\omega$ at the cost of a logarithm in the weight for $r>\varepsilon$, that is, with $\mathsf w_{b_*,a_1}$. *(B.6)* follows from Hölder's inequality, $\alpha-1+\alpha-1-\kappa=-2\tau$, and $\int\omega^2\mathsf w\le(\int\omega^3\mathsf w)^{2/3}(\int\mathsf w)^{1/3}$, $\int\omega\mathsf w'\le(\int\omega^3\mathsf w')^{1/3}(\int\mathsf w')^{2/3}$. $\square$

**B6. Regularity at small scales.** Let $\nu_\infty$ be the measure of Claim 2 and $R\ge1$; $\chi\in C_c^\infty(B(0,2R))$, $0\le\chi\le1$, $\chi=1$ on $B(0,R)$, $\nu=\chi\nu_\infty$, $\theta(x,r)=r^{-s}\nu_\infty(B(x,r)\cap B(0,10R))$. $C_R$ may depend on $R$ and on the constants in (L1), (L2), not on $\varepsilon$. By (L1), $\nu(B(x,r))\le C_Rr^{s-A}$; by (L2) $\int\int_0^\infty\theta^2r^{-\kappa_0}\frac{dr}rd\nu\le C_R$. Since $2k-2s=\kappa_c$,

(B.7) $\omega_\nu(r)^3\le C\int(r^{-k}\nu(B(x,r)))^3dx\le Cr^{-2k}\int\nu(B(y,2r))^2d\nu(y)\le Cr^{-\kappa_c}\int\theta(y,2r)^2d\nu(y)$, so $\int_0^1\omega_\nu^3r^{\kappa_c-\kappa_0}\frac{dr}r<\infty$.

*External term.* For Lipschitz $X$, (L3) for the field $\chi^2X$ gives, after subtraction and by antisymmetry,
$$\langle\nu V,X\rangle=\int X\cdot E\,d\nu,\qquad E(x)=\int K(x-y)(\chi(y)-\chi(x))d\nu_\infty(y)$$
(absolutely convergent by (L1), $A<1$, $a'>0$). For $x,z\in B(0,2R)$, $\varrho=|x-z|$, splitting at $|y-x|=2\varrho$ we get
$$|E(x)-E(z)|\le C_R\,\varrho\,[1+n(x,\varrho)+n(z,\varrho)],\quad n(x,\varrho)=\int_\varrho^R\theta(x,r)\frac{dr}r+\frac1\varrho\int_0^{6\varrho}\theta(x,r)dr .$$
[For $|y-x|\ge2\varrho$ the integrand of $E(x)-E(z)$ is $(K(x-y)-K(z-y))(\chi(y)-\chi(x))-K(z-y)(\chi(x)-\chi(z))$, at most $C\varrho|x-y|^{-s}$ (use $|\chi(y)-\chi(x)|\le C|x-y|$ in the first part); the part $|y-x|>R$ is at most $C_R\varrho$ by (L1). For $|y-x|<2\varrho$ use $|K(u)|\,|\chi(y)-\chi(x)|\le C|u|^{1-s}$.] Let $\kappa=\kappa_c+2\tau$. The function $\Psi_\varepsilon*\Phi_\varepsilon=\mathcal K_\varepsilon*\nu$ has an odd kernel with $|\mathcal K_\varepsilon(u)|\le C(\varepsilon+|u|)^{-s-\kappa}$, so
$$J^0_\varepsilon:=\int(\nu V)_\varepsilon\cdot\Psi_\varepsilon dx=\frac12\iint\mathcal K_\varepsilon(x-z)\cdot(E(x)-E(z))d\nu(x)d\nu(z),$$
$$|J^0_\varepsilon|\le C_R\int\int_0^{8R}\theta(x,r)r^{1-\kappa}(1+n_1(x,r))\frac{dr}rd\nu(x),\qquad n_1(x,r)=\sup_{r/2\le\varrho\le r}n(x,\varrho).$$

(B.8) *If $\kappa<1+\frac{\kappa_0}2$, then $|J_\varepsilon^0|\le C_{R,\kappa}$ for all $\varepsilon\in(0,1]$.*

Proof. By Cauchy–Schwarz the integral is at most $(\iint\theta^2r^{-\kappa_0})^{1/2}(\iint(1+n_1)^2r^{\lambda})^{1/2}$ with $\lambda=2-2\kappa+\kappa_0\in(0,2)$, and by Hardy's inequalities for the two parts of $n$ (weights $r^\lambda$ and $r^{\lambda-2}$) the second factor is bounded by $C_R(1+\iint\theta^2r^\lambda\frac{dr}rd\nu)^{1/2}\le C_R$. $\square$

*The basic inequality.* Let $0<\tau\le\tau_1$, $\kappa=\kappa_c+2\tau<1+\frac{\kappa_0}2$. As $J_\kappa(f_\varepsilon)=\int f_\varepsilon V_\varepsilon\cdot\Psi_\varepsilon=\int r_\varepsilon\cdot\Psi_\varepsilon+J^0_\varepsilon$, Proposition B4 for $f_\varepsilon$, (B.6) and (B.8) give $c_4\int_0^\infty\omega_{f_\varepsilon}^3r^{-2\tau}\frac{dr}r\le C\varepsilon^{-2\tau}\int_0^\infty\omega_\nu^3\mathsf w_{b_*,a_*}(\frac r\varepsilon)\frac{dr}r+C_R$. For $r\ge\varepsilon$, $\delta_0-\Phi_\varepsilon=\int_0^\varepsilon(\operatorname{div}\Theta)_\delta\frac{d\delta}\delta$ yields $\nu*(r\nabla\Phi_r)-f_\varepsilon*(r\nabla\Phi_r)=\int_0^\varepsilon\frac\delta r(\nu*\Theta_\delta)*(r^2\nabla^2\Phi_r)\frac{d\delta}\delta$, so by (B.1) $\omega_\nu(r)\le\omega_{f_\varepsilon}(r)+C\int_0^\varepsilon\frac\delta r\bar\omega_\nu(\delta)\frac{d\delta}\delta$. Therefore

(B.9) $\displaystyle\int_\varepsilon^\infty\omega_\nu^3r^{-2\tau}\frac{dr}r\le C_0\,\varepsilon^{-2\tau}\int_0^\infty\omega_\nu(r)^3\,\mathsf w_{b_*,a_*}\big(\tfrac r\varepsilon\big)\frac{dr}r+C_R\qquad(0<\varepsilon\le1)$,

*where $C_0$ depends only on $k,s,\tau_1$.*

**Lemma B6 (gap).** *There is $\gamma_0=\gamma_0(k,s,\tau_1)>0$: if (B.9) holds for some $\tau\in(0,\tau_1]$ and $\int_0^1\omega_\nu^3r^{\gamma-2\tau}\frac{dr}r<\infty$ for some $\gamma\in(0,\gamma_0]$, then $\int_0^1\omega_\nu^3r^{-2\tau}\frac{dr}r<\infty$.*

Proof (as Lemma 6.2, Step 1). Let $h(\varepsilon)$ be the left side of (B.9); it is finite, since $\omega_\nu(r)^3\le C_\nu r^{-2k}$ for $r\ge1$. If $h(0+)=\infty$, there is $\varepsilon_2\le1$ with $h(\varepsilon)>2C_R$, hence $h(\varepsilon)\le2C_0\varepsilon^{-2\tau}\int\omega_\nu^3\mathsf w(\frac r\varepsilon)\frac{dr}r$, for $\varepsilon\le\varepsilon_2$. Integrate against $\varepsilon^{\gamma-1}d\varepsilon$ over $(0,\varepsilon_2)$. The left side is $\gamma^{-1}Z$, $Z=\int_0^\infty\omega_\nu^3r^{-2\tau}\min(r,\varepsilon_2)^\gamma\frac{dr}r\in(0,\infty)$. On the right, $\int_0^\infty\varepsilon^{\gamma-2\tau}\mathsf w(\frac r\varepsilon)\frac{d\varepsilon}\varepsilon=r^{\gamma-2\tau}\int_0^\infty t^{2\tau-\gamma}\mathsf w(t)\frac{dt}t\le C_5r^{\gamma-2\tau}$ if $\gamma\le\frac{b_*}2$, because $a_*-2\tau\ge\min(\frac{2-\alpha-2\tau_1}2,\alpha-1)>0$; and for $r\ge\varepsilon_2$, $\int_0^{\varepsilon_2}\varepsilon^{\gamma-2\tau}(\frac\varepsilon r)^{a_*}\frac{d\varepsilon}\varepsilon\le C_5\varepsilon_2^{\gamma}r^{-2\tau}$. So $\gamma^{-1}Z\le2C_0C_5Z$, which is false for $\gamma\le\gamma_0:=\min(\frac{b_*}2,\frac1{4C_0C_5})$. $\square$

**Choice of $\kappa_0^*$.** If $\kappa_c>1$, let $\kappa_0^*=\frac{1+\kappa_c}2$ (and $\tau_1=\frac{2-\alpha}4$; it enters only through $a_1$). If $\kappa_c\le1$, let $\kappa_1=1+\frac{\kappa_c}8$ and $\tau_1=\frac{\kappa_1-\kappa_c}2$; $\tau_1<\frac{2-\alpha}2$ because $\kappa_1<\alpha=1+\frac{\kappa_c}2$. Let $\gamma_0=\gamma_0(k,s,\tau_1)$ and $\kappa_0^*=\kappa_c-\frac12\min(\gamma_0,\kappa_c)$.

**Proposition B7.** *Let $\kappa_0^*\le\kappa_0<\kappa_c$. There is $\kappa_*>1$ (depending on $k,s,\kappa_0$) such that $\int_0^1\omega_\nu(r)^3r^{\kappa_c-\kappa_*}\frac{dr}r<\infty$ for $\nu=\chi\nu_\infty$ and every $R$.*

Proof. If $\kappa_c>1$, this is (B.7) with $\kappa_*=\kappa_0>1$. Let $\kappa_c\le1$. For $0<\tau\le\tau_1$, $\kappa=\kappa_c+2\tau\le\kappa_1<1+\frac{\kappa_0}2$, since $\kappa_0\ge\frac{\kappa_c}2$; so (B.9) holds for all these $\tau$. By (B.7) $\int_0^1\omega_\nu^3r^{\kappa_c-\kappa_0}\frac{dr}r<\infty$ and $\kappa_c-\kappa_0\le\frac{\gamma_0}2$. Lemma B6 with $2\tau=\min(\frac{\gamma_0}2,2\tau_1)$ and $\gamma=2\tau+\kappa_c-\kappa_0\le\gamma_0$ gives a finite integral for this $\tau$. If the integral is finite for $\tau<\tau_1$, the lemma with $\tau'=\min(\tau+\frac{\gamma_0}2,\tau_1)$ and $\gamma=2\tau'-2\tau\le\gamma_0$ gives it for $\tau'$. After finitely many steps we reach $\tau_1$, that is $\kappa_*=\kappa_1$. $\square$

**B7. The maximum principle; end of the proof of Claim 2.** Let $V=K*\nu_\infty$. By (L1), for $\rho\ge1$

(B.10) $\frac1{|B(0,\rho)|}\int_{B(0,\rho)}|V|dx\le C\rho^{-s}\nu_\infty(B(0,2\rho))+C\int_{|y|>2\rho}|y|^{-s}d\nu_\infty(y)\le C\rho^{-a'}$.

Now $f_\varepsilon=\nu_\infty*\Phi_\varepsilon$, $V_\varepsilon=V*\Phi_\varepsilon$. By (L3) $(\nu_\infty V)_\varepsilon=0$, so $r_\varepsilon:=f_\varepsilon V_\varepsilon-(\nu_\infty V)_\varepsilon=f_\varepsilon V_\varepsilon$.

(B.11) *For every $R\ge4$ there are $\varepsilon_j\to0$ with $\|r_{\varepsilon_j}\|_{L^{3/2}(B(0,R/2))}\big(1+\|\nabla V_{\varepsilon_j}\|_{L^3(B(0,R/2))}\big)\to0$.*

Proof. Let $\nu=\chi\nu_\infty$ as in B6, and $r^\nu_\varepsilon$, $V^\nu_\varepsilon$ its quantities. On $B(0,\frac R2)$, $\varepsilon\le1$: $f_\varepsilon=\nu*\Phi_\varepsilon$, $V_\varepsilon=V_\varepsilon^\nu+(V_{out})_\varepsilon$ with $V_{out}=K*((1-\chi)\nu_\infty)$, $|V_{out}|+|\nabla V_{out}|\le C_R$ on $B(0,\frac{3R}4)$, and $r_\varepsilon(x)=r^\nu_\varepsilon(x)+\int\Phi_\varepsilon(x-y)((V_{out})_\varepsilon(x)-V_{out}(y))d\nu(y)=r_\varepsilon^\nu(x)+O(C_R\varepsilon f_\varepsilon(x))$. Let $\mathsf A(\varepsilon)=\int_0^\infty\omega_\nu^3\mathsf w_{b_*,a_1}(\frac r\varepsilon)\frac{dr}r+\|\nu*\Phi_\varepsilon\|_3^3$ in the case $\kappa_c>1$; in the case $\kappa_c\le1$ omit the last term, since then $\|\nu*\Phi_\varepsilon\|_3\le C_R+C\int_\varepsilon^1\bar\omega_\nu\frac{d\delta}\delta\le C_R'$ by Proposition B7 ($\kappa_*>\kappa_c$). By (B.4) and Hölder's inequality
$$\|r_\varepsilon\|_{L^{3/2}(B(0,R/2))}\le C_R(\varepsilon^{\alpha-1}\mathsf A^{2/3}+\varepsilon(1+\mathsf A^{1/3})),\quad\|\nabla V_\varepsilon\|_{L^3(B(0,R/2))}\le C_R(\varepsilon^{\alpha-2}\mathsf A^{1/3}+1).$$
We have $\int_0^1\varepsilon^{\kappa_c-\kappa_*}\mathsf A(\varepsilon)\frac{d\varepsilon}\varepsilon<\infty$: by Fubini and Proposition B7 this needs only $-b_*<\kappa_*-\kappa_c<a_1$. For $\kappa_c\le1$, $\kappa_*-\kappa_c=2\tau_1<a_1$. For $\kappa_c>1$, $0<\kappa_c-\kappa_0\le\frac{\kappa_c-1}2<\frac{\kappa_c}4=b_*$ as $\kappa_c<2$; the additional term is treated as in (B.7). So there are $\varepsilon_j\to0$ with $\mathsf A(\varepsilon_j)\le\varepsilon_j^{\kappa_*-\kappa_c}$. The product of the two main terms is $\varepsilon_j^{2\alpha-3}\mathsf A\le\varepsilon_j^{\kappa_*-1}\to0$ (recall $\kappa_c=2\alpha-2$). The other terms are at most $C_R$ times $\varepsilon_j^{\alpha-1}(1+\mathsf A^{2/3})$ or $\varepsilon_j(1+\mathsf A^{1/3})$, and tend to $0$ because $\frac23(\kappa_c-\kappa_*)_+\le\frac{\kappa_c-1}3<\frac{\kappa_c}2=\alpha-1$. $\square$

*The inequality for $H(v)$.* Let $L=(-\Delta)^{\alpha/2}$, that is $Lg(x)=c\,\mathrm{p.v.}\!\int(g(x)-g(y))|x-y|^{-k-\alpha}dy$. As $K=\nabla\frac{|\cdot|^{\alpha-k}}{1-s}$ and $L(|\cdot|^{\alpha-k}*g)=c'g$ with $c'>0$, we have $LV_\varepsilon=-c_1\nabla f_\varepsilon$, $c_1>0$ (first for $\chi(\cdot/\rho)f_\varepsilon$, then $\rho\to\infty$; all integrals converge by (B.10)). Fix a unit vector $e$, $v=V\cdot e$, $v_\varepsilon=V_\varepsilon\cdot e$, $\delta>0$, and $\eta\in C^\infty(\mathbb R)$ odd, non-decreasing, $\eta=0$ on $[-\delta,\delta]$, $\eta=\pm1$ for $\pm t\ge2\delta$; $H(t)=\int_0^t\eta$. $H$ is convex, $0\le H(t)\le|t|$, $H(t)>0$ for $|t|>\delta$.
From $H(b)\ge H(a)+\eta(a)(b-a)$ we get $\eta(v_\varepsilon)Lv_\varepsilon\ge L(H(v_\varepsilon))$ pointwise. Let $0\le\zeta\in C_c^\infty(B(0,\frac R2))$. Then
$$\int H(v_\varepsilon)L\zeta\,dx\le\int\zeta\,\eta(v_\varepsilon)Lv_\varepsilon\,dx=-c_1\int\zeta\,\eta(v_\varepsilon)\partial_ef_\varepsilon\,dx=c_1\int f_\varepsilon\big[\zeta\,\eta'(v_\varepsilon)\partial_ev_\varepsilon+\eta(v_\varepsilon)\partial_e\zeta\big]dx .$$
Where $\eta(v_\varepsilon)$ or $\eta'(v_\varepsilon)$ is not $0$ we have $|v_\varepsilon|\ge\delta$, so $f_\varepsilon\le\delta^{-1}f_\varepsilon|V_\varepsilon|=\delta^{-1}|r_\varepsilon|$. So the right side is at most $C_{\zeta,\delta}\int_{B(0,R/2)}|r_\varepsilon|(1+|\nabla V_\varepsilon|)dx$, which tends to $0$ for $\varepsilon=\varepsilon_j$ by (B.11) and Hölder's inequality. As $|L\zeta(x)|\le C_\zeta(1+|x|)^{-k-\alpha}$ and $V_\varepsilon\to V$ in $L^1((1+|x|)^{-k-\alpha}dx)$ (by (B.10)), we get

(B.12) $\int H(v)\,L\zeta\,dx\le0$ for all $0\le\zeta\in C_c^\infty(\mathbb R^k)$.

By approximation (cut-offs $\chi(\cdot/\rho)$, $\rho\to\infty$, dominated convergence) (B.12) holds for all smooth $\zeta\ge0$ with $|\partial^\beta\zeta(x)|\le C(1+|x|)^{-k-\alpha}$, $|\beta|\le2$. Let $p_t$ be the kernel of $e^{-tL}$, $p_t(x)\le Ct^{-k/\alpha}(1+|x|t^{-1/\alpha})^{-k-\alpha}$, and take $\zeta(y)=\int_0^T(p_t*\Phi_1)(x-y)dt$; then $L\zeta(y)=\Phi_1(x-y)-(p_T*\Phi_1)(x-y)$. So with $\rho=T^{1/\alpha}\ge1+|x|$
$$0\le(H(v)*\Phi_1)(x)\le\int H(v(y))(p_T*\Phi_1)(x-y)dy\le C\sum_{j\ge0}2^{-j\alpha}\frac1{|B(0,2^{j+1}\rho)|}\int_{B(0,2^{j+1}\rho)}|V|dy\le C\rho^{-a'}\to0$$
for $T\to\infty$. Hence $H(v)=0$, $|v|\le\delta$ almost everywhere. As $\delta>0$ and $e$ are arbitrary, $V=0$. Then $\nabla f_\varepsilon=-c_1^{-1}LV_\varepsilon=0$, so $f_\varepsilon$ is constant for all $\varepsilon$ and $\nu_\infty=c\,dx$; (L1) with $p=0$, $r=\rho\to\infty$ gives $c\rho^k\le C\rho^{s-a'}$, so $c=0$. This proves Claim 2. $\square$

*Remarks.* 1. (L2) was used only for $\nu_\infty\mathbf 1_{B(0,\rho)}$, in the form stated; with a smooth cut-off in (L2) nothing changes. 2. $A<1$ is used for the absolute convergence of (L3) and of $E$. 3. The exponent $\kappa_0^*$ comes from the constant $C_0$ in (B.9); it is not explicit if $\kappa_c\le1$. 4. If (L2) is known for all $\kappa_0<\kappa_c$ (with constants depending on $\kappa_0$), no $\kappa_0^*$ is needed.

# Part C. Proof of Claims 3 and 1

**C0. Setting.** $d>s+1$, $1<s<3$, $s\ne2$, $k=\lceil s\rceil\in\{2,3\}$ (so (P) holds), $\kappa_c=2(k-s)$. $\mu\ne0$ is nice and reflectionless; we normalize it to be 1-nice and, by a translation, $0\in\operatorname{supp}\mu$ (Claim 1 is invariant under translations). $\theta(x,r)=r^{-s}\mu(B(x,r))\le1$. All results of Sections 4 and 6 of the text hold with any centre $x_0$ instead of $0$. For $0<\kappa<\kappa_c$ let $h_\kappa(x_0,R)$ be the number $h_\kappa(R)$ of the text for the cut-off $\chi((\cdot-x_0)/R)$; it is finite (Lemma 6.2) and non-decreasing in $R$. Put
$$G(x_0,R)=\int_R^\infty\theta(x_0,r)\frac Rr\frac{dr}r=\frac R{s+1}\int\max(|y-x_0|,R)^{-s-1}d\mu(y).$$

(C.1) $G(x_0,4R)\le4G(x_0,R)$; $\ \mu(B(x_0,\Lambda R))\le(s+1)\Lambda^{s+1}R^sG(x_0,R)$ for $\Lambda\ge1$; $\ \int_R^\infty\theta(x,r)\frac Rr\frac{dr}r\le CG(x_0,R)$ for $|x-x_0|\le2R$ (as $B(x,r)\subset B(x_0,3r)$).

(C.2) $h_\kappa(x_0,R)\ge c\,\theta(x,r)^3r^{s-\kappa}$ if $B(x,r)\subset B(x_0,R)$: for $y\in B(x,r)$ and $2r\le r'\le3r$ the ball $B(y,r')$ contains $B(x,r)$.

**Proposition C1.** *Let $0<\kappa<\kappa_c$, $0<\delta\le1$. There is $C=C(d,s,\kappa,\delta)$ such that for all $x_0$, $R>0$ with $\mu(B(x_0,R))>0$*
$$h_\kappa(x_0,R)\le C\,q^\delta R^{s-\kappa}G(x_0,R)^3,\qquad q=\frac{R^sG(x_0,R)}{\mu(B(x_0,R))}\ \Big(\ge\frac1{s+1}\Big).$$

Proof. Let $x_0=0$, $m_R=\mu(B(0,R))$, $h(R)=h_\kappa(0,R)$, $G=G(0,R)$, $D=m_{4R}/m_R$.

*Step 1. For $0<\eta\le1$: $h(R)\le C\eta^2D^2h(4R)+C_\eta D^2m_{2R}R^{-\kappa}G^2$, $C$ independent of $\eta$.* We estimate $J^0(\kappa,\varepsilon,R)$ by (4.4) and (4.5); let $x,z\in B(0,2R)$, $\varrho=|x-z|<4R$. By (C.1), $N(x,\varrho)\le\int_\varrho^R\theta(x,t)\frac{dt}t+\frac1\varrho\int_0^{6\varrho}\theta(x,t)dt+CG$. By (F2), $|S_\varrho(z)|\le|S_R(z)|+C\int_\varrho^R\theta(z,t)\frac{dt}t+CG$ (the first integral is absent if $\varrho\ge R$), and since $|K_R(u)-K_R(u')|\le C|u-u'|\max(|u|,R)^{-s-1}$ for $|u-u'|\le4R$, $S_R$ varies on $B(0,2R)$ by at most $CG$. Let $\psi\in Lip_0$, $1_{B(0,R)}\le\psi\le1_{B(0,2R)}$, $\|\nabla\psi\|_\infty\le1/R$. By (F3), (F2) and oddness $\int S_R\psi\,d\mu=\lim_{\delta'\to0}\frac12\iint(K_R-K_{\delta'})(x-y)(\psi(x)-\psi(y))d\mu d\mu$, so with $\mathcal A=\int_{B(0,3R)}\frac1R\int_0^{2R}\theta(x,t)dt\,d\mu(x)$
$$\hat S:=\sup_{B(0,2R)}|S_R|\le C\frac{\mathcal A}{m_R}+CG .$$
Let $0<\eta_2\le1$. For $x\in B(0,3R)$ and $\eta_2R\le t\le2R$, $\theta(x,t)\le(\eta_2R)^{-s}m_{5R}\le C\eta_2^{-s}G$; for $t<\eta_2R$, $\theta(x,t)=\theta_{\nu'}(x,t)$ with $\nu'=\chi_{4R}\mu$. So by Cauchy–Schwarz
$$\mathcal A\le C_{\eta_2}m_{3R}G+\Big(m_{3R}\int_0^{\eta_2R}\frac{t^{2+\kappa}}{R^2}\frac{dt}t\,h(4R)\Big)^{1/2}\le C_{\eta_2}m_{3R}G+C\big(m_{3R}\,\eta_2^{2+\kappa}R^\kappa h(4R)\big)^{1/2}.$$
As in 4.5(ii), (4.4), (4.5) and Cauchy–Schwarz give, with $N_1(x,r)=\int_{r/4}^R\theta(x,t)\frac{dt}t+\frac1r\int_0^{6r}\theta(x,t)dt$,
$$|J^0|\le\frac CR\int d\nu(x)\int_\varepsilon^{16R}\theta_\nu(x,r)r^{1-\kappa}[N_1(x,r)+\hat S+G]\frac{dr}r\le C\big(H_\kappa(\varepsilon)\mathfrak B\big)^{1/2},$$
$$\mathfrak B=R^{-2}\int d\nu\int_0^{16R}r^{2-\kappa}N_1^2\frac{dr}r+m_{2R}R^{-\kappa}(\hat S+G)^2 .$$
By Hardy's inequalities the first term is at most $CR^{-2}\int d\nu\int_0^{100R}\theta(x,t)^2t^{2-\kappa}\frac{dt}t$; the part $t\le\eta R$ is at most $C\eta^2h(4R)$, and for $\eta R\le t\le100R$ we use $\theta(x,t)\le(\eta R)^{-s}m_{102R}\le C\eta^{-s}G$: at most $C_\eta m_{2R}R^{-\kappa}G^2$. In the second term choose $\eta_2^{2+\kappa}=\eta^2$ and use $m_{2R}m_{3R}\le D^2m_R^2$, $m_{3R}^2\le D^2m_R^2$. So $\mathfrak B\le C\eta^2D^2h(4R)+C_\eta D^2m_{2R}R^{-\kappa}G^2$. By Lemmas 6.1 and 6.2, $h(R)\le C\mathfrak B$.

*Step 2 (iteration).* Let $R_j=4^jR$, $m_j=m_{R_j}$. By (C.1), $m_j\le C4^{j(s+1)}R^sG=C4^{j(s+1)}q\,m_0$. Let $\Lambda>4$ and call $j$ *bad* if $m_{j+1}>\Lambda m_j$. The number $n_j$ of bad indices $<j$ satisfies $\Lambda^{n_j}\le m_j/m_0$ (masses are monotone), so $n_j\le\frac{\log C+j(s+1)\log4+\log^+q}{\log\Lambda}$. For bad $j$ use $h(R_j)\le h(R_{j+1})$; for the others Step 1 with $D\le\Lambda$. Let $L_0=2(s+4)$ and choose first $\Lambda=\Lambda(\delta)$ with $n_j\le\delta_1(j+\log^+_4q)+C$, $\delta_1=\min(\frac14,\frac\delta{L_0})$, and then $\eta$ with $C\eta^2\Lambda^2\le4^{-L_0}$. As $m_{2R_j}R_j^{-\kappa}G(0,R_j)^2\le CR_j^{s-\kappa}G(0,R_j)^3\le C4^{j(s-\kappa+3)}R^{s-\kappa}G^3$,
$$h(R)\le C_\delta\sum_{j\ge0}4^{-L_0(j-n_j)}4^{j(s-\kappa+3)}R^{s-\kappa}G^3+\liminf_{J\to\infty}4^{-L_0(J-n_J)}h(R_J).$$
Here $4^{-L_0(j-n_j)}\le C4^{-\frac34L_0j}\max(1,q)^{\delta}$, $\frac34L_0>s+3$, and $h(R_J)\le CR_J^{s-\kappa}$ by Proposition 6.3(a). So the sum is at most $C\max(1,q)^\delta R^{s-\kappa}G^3$ and the last term is $0$; and $\max(1,q)\le(s+1)q$. $\square$

**C2. The far field.** Let $T$ be large, $M=\mu(B(0,T))$, $a=\int_{|y|\ge T/8}|y|^{-s-1}d\mu$, $t=(M/a)^{1/(s+1)}$ (so $M=a\,t^{s+1}$; $a>0$, since by Theorem 2(a) of the text $\mu$ has no compact support, and $a\le C/T$). *We assume $t\le c_2T$ with a small constant $c_2=c_2(d,s)$, to be fixed in C4.* For $|x|\le\frac T{32}$:

(C.3) $\theta(x,r)\le at(t/r)^s$ for $t\le r\le\frac T{16}$, and $G(x,R)\le\int_R^t\theta(x,r)\frac Rr\frac{dr}r+C\,aR$ for $0<R\le t$.

[The first: $B(x,r)\subset B(0,T)$. For the second, the part $t\le r\le\frac T{16}$ gives at most $Cat\frac Rt$, and the part $r\ge\frac T{16}$ is $\frac{16R}TG(x,\frac T{16})\le CR(MT^{-s-1}+a)\le CaR$.]

**Lemma C2 (pointwise bound).** *Let $\frac{s-\kappa_c}3<A<1$. There is $C=C(d,s,A)$ such that $\theta(x,r)\le C\,at\,(t/r)^A$ for all $|x|\le\frac T{32}$ and $0<r\le t$.* (Note $\frac{s-\kappa_c}3=s-\frac{2k}3<1$.)

Proof. Fix $\kappa<\kappa_c$ with $3A>s-\kappa$ and $\delta\in(0,1]$ with $\delta s+s-\kappa-3A<0$. Let $C_9\ge1$ and suppose $\theta(x,r)>C_9at(t/r)^A$. Choose $r_1\in[r,t]$ with $\theta(x,r_1)r_1^A\ge\frac12\sup_{r\le r'\le t}\theta(x,r')r'^A$, $\theta_1=\theta(x,r_1)$; so $\theta_1\ge\frac12C_9at(t/r_1)^A$ and $\theta(x,r')\le2\theta_1(r_1/r')^A$ on $[r_1,t]$. For $R\in[r_1,t]$, (C.3) and $aR\le at\le2C_9^{-1}\theta_1(r_1/R)^A$ give $G(x,R)\le C\theta_1(r_1/R)^A$ (here $A<1$), and $\mu(B(x,R))\ge\theta_1r_1^s$, so $q\le C(R/r_1)^{s}$. By (C.2) and Proposition C1
$$c\,\theta_1^3r_1^{s-\kappa}\le h_\kappa(x,R)\le C(R/r_1)^{\delta s}R^{s-\kappa}\theta_1^3(r_1/R)^{3A},\quad\text{that is}\quad c\le C(R/r_1)^{\delta s+s-\kappa-3A}.$$
With $R=t$ this gives $t\le C_{10}r_1$, where $C_{10}$ does not depend on $C_9$. Then $\theta_1\le C_{10}^s\,M t^{-s}\cdot C=C\,at$, which contradicts $\theta_1\ge\frac12C_9at$ if $C_9$ is large. $\square$

Consequently, for $|x|\le\frac T{32}$ (as $s>1$, $A<1$)

(C.4) $\int_{|y|<T/8}|x-y|^{1-s}d\mu(y)\le C\,at^2$.

**C3. The localized identity and the size of the far field on the support.** $S_\delta$ is the function of 4.1.

*(1)* For $|x|<\frac T{16}$ and $0<\delta<\frac T{16}$ let $F(x)=S_\delta(x)-\int_{|y|<T/8}K_\delta(x-y)d\mu(y)$. By (F2) this does not depend on $\delta$, and $F(x)-F(x')=\int_{|y|\ge T/8}[K(x-y)-K(x'-y)]d\mu(y)$. Hence
$$F(x)=F(0)+\mathsf Ax+E_2(x),\quad|E_2(x)|\le C\frac{a|x|^2}T,\quad|F(x)-F(x')|\le Ca|x-x'|,$$
$$\mathsf A=\int_{|y|\ge T/8}|y|^{-s-1}\Big(I-(s+1)\frac{y\otimes y}{|y|^2}\Big)d\mu(y)=a\,(I-(s+1)\mathsf P),\qquad\mathsf P\ge0,\ \operatorname{tr}\mathsf P=1 .$$

*(2)* *If $X:\mathbb R^d\to\mathbb R^d$ is Lipschitz with support in $B(0,\frac T{16})$, then with $\mu_{in}=\mu\mathbf 1_{B(0,T/8)}$*

(C.5) $\frac12\iint K(x-y)\cdot(X(x)-X(y))d\mu_{in}(x)d\mu_{in}(y)+\int F\cdot X\,d\mu=0$.

[By (F3) $\int S_\delta\cdot X\,d\mu\to0$; insert the definition of $F$, symmetrize, and let $\delta\to0$; $|K_\delta(x-y)||X(x)-X(y)|\le C|x-y|^{1-s}$.]

*(3)* *For $\mu$-almost every $x$ with $|x|<\frac T{16}$, $F(x)=-\int_{|y|<T/8}K(x-y)d\mu(y)$ with an absolutely convergent integral.* [As $h_\kappa<\infty$, $\int_0^1\theta(x,r)^2r^{-\kappa}\frac{dr}r<\infty$, so $\int_0^1\theta(x,r)\frac{dr}r<\infty$ for $\mu$-a.e. $x$. For these $x$, (F2) shows that $S(x)=\lim_{\delta\to0}S_\delta(x)$ exists; by (F1), (F3) and dominated convergence $\int Sf\,d\mu=0$ for all $f\in Lip_0$, so $S=0$ $\mu$-a.e.]

**Lemma C3.** *$|F(x)|\le C_7\,at$ for all $x\in\operatorname{supp}\mu$ with $|x|\le\frac T{32}$; $C_7=C_7(d,s)$.*

Proof. $F$ is continuous, so it is enough to take $x$ as in (3). Let $Q=|F(x)|>0$, $e=F(x)/Q$. By (3) and (C.3), $Q\le C\int_0^t\theta(x,r)\frac{dr}r+C\,at$. Let $\epsilon_7\in(0,1)$ be a small constant depending on $d,s$, and suppose $Q\ge C_7at$, where $C_7\gg\epsilon_7^{-1}$. If we had $\theta(x,r)<\epsilon_7Q(r/t)^{1/2}$ for all $r\in(0,t]$, then $Q\le2C\epsilon_7Q+CQ/C_7$, which is false. So there is a largest scale, up to a factor $2$: some $r\in(0,t]$ with $\theta(x,r)\ge\frac12\epsilon_7Q_r$, $Q_r:=Q(r/t)^{1/2}$, and $\theta(x,r')\le\epsilon_7Q_{r'}$ for $2r\le r'\le t$. Then:
- $r\le\frac t8$, because $\theta(x,r')\le8^sat\le8^sQ/C_7$ for $\frac t8\le r'\le t$;
- $G(x,r)\le C\epsilon_7Q_r$ by (C.3) ($\theta(x,r')\le2^s\theta(x,2r)$ for $r\le r'\le2r$; $\int_r^tQ_{r'}\frac r{r'}\frac{dr'}{r'}\le2Q_r$; $ar\le at\frac rt\le C_7^{-1}Q_r$);
- $m:=\mu(B(x,r))\ge\frac12\epsilon_7Q_rr^s$, $\mu(B(x,4r))\le C\epsilon_7Q_rr^s\le Cm$, and by Proposition C1 at $(x,4r)$, where $q\le C$, $h_\kappa(x,4r)\le Cr^{s-\kappa}(\epsilon_7Q_r)^3$, for a fixed $\kappa<\kappa_c$.

Let $\phi$ be a Lipschitz function, $\phi=1$ on $B(x,r)$, $\phi=0$ off $B(x,2r)$, $|\nabla\phi|\le\frac1r$, and use (C.5) with $X=\phi e$. Since $|F-F(x)|\le Car\le CQ/C_7$ on $B(x,2r)$, $\int F\cdot X\,d\mu\ge\frac12Qm$. The first term of (C.5) is in modulus at most
$$\int_{B(x,2r)}\Big[\frac1r\int_{|x'-y|<r}|x'-y|^{1-s}d\mu(y)+\int_{|x'-y|\ge r,\,|y|<T/8}|x'-y|^{-s}d\mu(y)\Big]d\mu(x').$$
The second inner integral is at most $C\int_{2r}^t\theta(x,3r')\frac{dr'}{r'}+C\,at+C\theta(x,4r)\le C(\epsilon_7+C_7^{-1})Q$. The first is at most $\frac Cr\int_0^{2r}\theta(x',r')dr'$, and by Cauchy–Schwarz its integral is at most
$$\frac Cr\Big(h_\kappa(x,4r)\,\mu(B(x,2r))\,r^{2+\kappa}\Big)^{1/2}\le C\big(r^{s}(\epsilon_7Q_r)^3\cdot\epsilon_7Q_rr^s\big)^{1/2}=C(\epsilon_7Q_r)^2r^s\le C\epsilon_7Q\,m .$$
So (C.5) gives $\frac12Qm\le C(\epsilon_7+C_7^{-1})Qm$, a contradiction if $\epsilon_7$ is small and then $C_7$ is large. $\square$

**C4. Thinness (Claim 3).** Let $p_1\ge p_2\ge\dots\ge p_d\ge0$ be the eigenvalues of $\mathsf P$. As $\sum p_i=1$, $p_i\le\frac1{k+1}$ for $i\ge k+1$, so the corresponding $d-k$ eigenvalues of $\mathsf A$ satisfy
$$a(1-(s+1)p_i)\ge c_sa,\qquad c_s=\frac{k-s}{k+1}>0 .$$
Let $\mathbb R^d=E_+\oplus E_L$, $E_+$ spanned by $d-k$ such eigenvectors, $\dim E_L=k$; $x=x_++x_L$. Let $b_0=-(\mathsf A|_{E_+})^{-1}F(0)_+$ and $p=p(x)=x_+-b_0$, so $F(x)_+=\mathsf Ap+E_2(x)_+$.

**Proposition C4.** *There are $c_1,c_2\in(0,\frac1{32})$, $C_{11}$, depending only on $d,s$, such that if $t\le c_2T$, then $|p(x)|\le C_{11}(t^2+|x_L|^2)/T$ for all $x\in\operatorname{supp}\mu$ with $|x|\le\frac12c_1T$. In particular $|b_0|\le C_{11}t^2/T$, and $\operatorname{supp}\mu\cap B(0,t)$ lies in the $Ct^2/T$-neighbourhood of the $k$-plane $E_L$.*

*This is Claim 3, without any loss of powers of $T$.*

Proof. $C$ denotes constants depending on $d,s$. *(1) Rough bound.* For $x\in\operatorname{supp}\mu$, $|x|\le\frac T{32}$, Lemma C3 gives $c_sa|p|\le|\mathsf Ap|\le|F(x)|+|E_2(x)|$, so $|p(x)|\le C_8(t+|x|^2/T)$; for $x=0$: $|b_0|\le C_8t$.

*(2) The barrier.* Let $g(x)=|p|-b-\beta|x_L|^2$ with $\beta=C_\beta/T$, $b=C_bt^2/T$; the constants are chosen in the order $C_\beta$, $c_1$, $C_b$, $c_2$. Let $C_\beta\ge3C_8$, $c_1\le\min(\frac1{64},\frac1{6C_8},\frac1{4C_\beta})$ and $c_2\le\frac14c_1^2$. *If $x\in\operatorname{supp}\mu$ and $\frac12c_1T\le|x|\le c_1T$, then $g(x)<0$:* $t\le|x|^2/T$, so $|p|\le2C_8|x|^2/T$, $|x_+|\le|p|+|b_0|\le3C_8|x|^2/T\le\frac12|x|$, $|x_L|^2\ge\frac34|x|^2$ and $\beta|x_L|^2\ge\frac94C_8|x|^2/T>|p|$. Let $\Omega=\{|x|\le\frac12c_1T,\ g(x)>0\}$, $\Psi=g\mathbf 1_\Omega$, $X=\Psi\nabla g$. On $\operatorname{supp}\mu$ this $X$ coincides with a Lipschitz field with support in $B(0,c_1T)$ ($g_+\nabla g$ times a cut-off that is $1$ for $|x|\le\frac12c_1T$; $\nabla g$ is smooth where $g\ge0$, since there $|p|\ge b>0$). So (C.5) holds for $X$. $|\nabla g|\le2$ on $|x|\le c_1T$.

*(3) Self-interaction.* $|p|$ is convex and $-\beta|x_L|^2$ has second derivatives $\ge-2\beta$, so for all $x,y$
$$(x-y)\cdot\nabla g(x)\ge g(x)-g(y)-\beta|x-y|^2,\qquad(x-y)\cdot\nabla g(y)\le g(x)-g(y)+\beta|x-y|^2 .$$
For $x,y\in\operatorname{supp}\mu$ with $|x|,|y|\le c_1T$ we have $\Psi=g_+$ at both points by (2), and therefore
$$|x-y|^{s+1}K(x-y)\cdot(X(x)-X(y))\ge(g_+(x)-g_+(y))(g(x)-g(y))-\beta(\Psi(x)+\Psi(y))|x-y|^2\ge-\beta(\Psi(x)+\Psi(y))|x-y|^2 .$$
If $x\in\Omega$ and $c_1T<|y|<\frac T8$, then $X(y)=0$ and $|K(x-y)\cdot X(x)|\le2\Psi(x)(\frac12c_1T)^{-s}$. With (C.4) the first term of (C.5) is at least
$$-\int\Psi(x)\Big[\beta\int_{|y|<T/8}|x-y|^{1-s}d\mu(y)+C(c_1)MT^{-s}\Big]d\mu(x)\ge-C(C_\beta,c_1)\,\frac{a\,t^2}T\int\Psi\,d\mu,$$
because $MT^{-s}=at(t/T)^s\le at^2/T$.

*(4) The external force.* Let $x\in\operatorname{supp}\mu\cap\Omega$. By Lemma C3 $|F(x)_L|\le C_7at$, and $|x|^2\le3(|x_L|^2+|p|^2+b_0^2)$, so
$$F(x)\cdot\nabla g(x)=\frac p{|p|}\cdot\mathsf Ap+\frac p{|p|}\cdot E_2(x)-2\beta x_L\cdot F(x)\ge c_sa|p|-\frac{Ca}T(|x_L|^2+|p|^2+t^2)-2C_7\beta|x_L|at .$$
Now $|p|\le|x|+|b_0|\le c_1T$, so $\frac{C}T|p|^2\le\frac{c_s}8|p|$ for small $c_1$; $\frac CT|x_L|^2\le\frac{c_s}8\beta|x_L|^2$ for large $C_\beta$; and $2C_7\beta|x_L|t\le\frac{c_s}8\beta|x_L|^2+C\beta t^2$. Since $|p|>b+\beta|x_L|^2$ on $\Omega$,
$$F(x)\cdot\nabla g(x)\ge\tfrac78c_sa(b+\beta|x_L|^2)-\tfrac{c_s}4a\beta|x_L|^2-C(C_\beta)\frac{at^2}T\ge\tfrac78c_sab-C(C_\beta)\frac{at^2}T .$$

*(5)* By (C.5), (3) and (4), $0\ge\int\Psi\,d\mu\cdot\big[\frac78c_sC_b-C(C_\beta,c_1)\big]\frac{at^2}T$. For large $C_b$ this gives $\int\Psi\,d\mu=0$. So $\mu(\{|x|<\frac12c_1T,g(x)>0\})=0$; this set is open, so it does not meet $\operatorname{supp}\mu$. Hence $|p(x)|\le b+\beta|x_L|^2$ on $\operatorname{supp}\mu\cap B(0,\frac12c_1T)$; for $x=0$ this is $|b_0|\le b$, and $\operatorname{dist}(x,E_L)=|x_+|\le|p|+|b_0|$. $\square$

**C5. The density between the scales $w=t^2/T$ and $t$.**

**Proposition C5.** *For all $\varepsilon_0,\delta'\in(0,1)$ there is $T_0=T_0(\mu,\varepsilon_0,\delta')$ such that for $T\ge T_0$ with $t\le T^{1-\varepsilon_0}$*
$$\theta(0,r)\le T^{\delta'}at\qquad\text{for }wT^{\delta'}\le r\le t,\quad w=t^2/T .$$

Proof. Suppose that there are $T_j\to\infty$ with $t_j\le T_j^{1-\varepsilon_0}$ and $r\in[w_jT_j^{\delta'},t_j]$ with $\theta(0,r)>T_j^{\delta'}a_jt_j$. Let $a'=\frac{\delta'}4$ and let $r_j\in[r,t_j]$ satisfy $\theta(0,r_j)r_j^{a'}\ge\frac12\sup_{r\le r'\le t_j}\theta(0,r')r'^{a'}$; $\theta_j=\theta(0,r_j)$. Because $t_j/r\le t_j/(t_j^2T_j^{\delta'-1})\le T_j$ ($t_j\ge1$ for large $j$, as $t_j^{s+1}=M_j/a_j\ge cT_j$), we get $\theta_j\ge\frac12T_j^{\delta'}a_jt_j(r/r_j)^{a'}\ge\frac12T_j^{\delta'-a'}a_jt_j\ge T_j^{\delta'/2}a_jt_j$, and by Lemma C2, $t_j/r_j\ge T_j^{c}$ for some $c=c(\delta')>0$. Moreover

(C.6) $\theta(0,r')\le2\theta_j(r_j/r')^{a'}$ for $r_j\le r'\le t_j$, and by (C.3) $G(0,\rho r_j)\le C\theta_j\rho^{-a'}$ for $1\le\rho\le t_j/r_j$

(the term $Ca_j\rho r_j\le CT_j^{-\delta'/2}\theta_j\rho r_j/t_j$ is at most $C\theta_j\rho^{-a'}$).

*Rescaling.* Let $\lambda_j(B)=\mu(r_jB)/(\theta_jr_j^s)$; so $\lambda_j(B(0,1))=1$, $\lambda_j(B(0,\rho))\le2\rho^{s-a'}$ for $1\le\rho\le t_j/r_j$. Let $\kappa_0\in[\kappa_0^*,\kappa_c)$ with $\kappa_0^*$ from Claim 2, $\kappa_0>0$, and $\delta=\frac{a'}{4s}$. Proposition C1 at $(0,\rho r_j)$ with $\mu(B(0,\rho r_j))\ge\theta_jr_j^s$, so $q\le C\rho^{s}$, gives for the energy of $\lambda_j$ (cut-off at the radius $\rho$)

(C.7) $h_{\kappa_0}^{\lambda_j}(0,\rho)\le C\rho^{\delta s}\rho^{s-\kappa_0-3a'}\le C\rho^{s-\kappa_0-3a''}$, $\quad a''=\frac{a'}2$, $\quad1\le\rho\le t_j/r_j$,

with $C$ independent of $j$. By (C.2) for $\lambda_j$, for $|p|\le\rho$, $0<r'\le\rho$ (use the radius $2\rho$)

(C.8) $\lambda_j(B(p,r'))\le C\rho^{-a''}(\rho/r')^{A}r'^s$, $\quad A=\frac{s-\kappa_0}3$.
($\kappa_0\ge\kappa_0^*\ge\frac{\kappa_c}2$ gives $A\le\frac{2s-k}3<1$, and $A>0$.)

*The limit.* By a diagonal argument a subsequence of $\lambda_j$ converges weakly on $\mathbb R^d$ to a measure $\nu$ with $\nu(\overline{B(0,1)})\ge1$, so $\nu\ne0$. *Support:* by Proposition C4, $\operatorname{supp}\lambda_j\cap B(0,\rho)$ lies in the neighbourhood of a $k$-plane through $0$ with the width $C(t_j^2+\rho^2r_j^2)/(T_jr_j)\le Cw_j/r_j\le CT_j^{-\delta'}\to0$ (for $\rho\le t_j/r_j$; note $t_j\le\frac12c_1T_j$). After rotations and passing to a subsequence $\operatorname{supp}\nu$ is contained in a fixed $k$-plane through $0$, which we identify with $\mathbb R^k$. *(L1)* with $a''$ and $A$ follows from (C.8), since $\nu(B)\le\liminf\lambda_j(B)$ for open balls. *(L2)* with $\kappa_0$ and $a''$: for continuous $0\le\varphi\le1_{B(0,1)}$ and $0\le\chi'\le1_{B(0,\rho)}$ with compact supports in these balls and $0<r_*<r^*$,
$$\int\int_{r_*}^{r^*}\Big(r'^{-s}\int\varphi(\tfrac{y-x}{r'})\chi'(y)d\lambda_j(y)\Big)^2r'^{-\kappa_0}\frac{dr'}{r'}\chi'(x)d\lambda_j(x)\le h^{\lambda_j}_{\kappa_0}(0,\rho)\le C\rho^{s-\kappa_0-3a''};$$
the left side converges to the same expression for $\nu$ (the integrand is a continuous function of $(x,y,y')$ with compact support); let $\varphi\uparrow1_{B(0,1)}$, $\chi'\uparrow1_{B(0,\rho)}$, $r_*\to0$, $r^*\to\infty$.

*(L3).* Let $X:\mathbb R^k\to\mathbb R^k$ be Lipschitz with compact support in $B(0,\rho_0)$. With the orthogonal projection $\pi$ to $\mathbb R^k$ and a Lipschitz cut-off $\phi$ on $\mathbb R^{d-k}$, $\phi(0)=1$, let $\tilde X(x)=X(\pi x)\phi(x-\pi x)$, a compactly supported Lipschitz field on $\mathbb R^d$ with values in $\mathbb R^k$; we may assume its support is in $B(0,\rho_0)$. (C.5) for $x\mapsto\tilde X(\mathcal O_jx/r_j)$ (with the rotations $\mathcal O_j$, suppressed below) divided by $\theta_j^2r_j^{s}$ reads
$$\frac12\iint_{|x|,|y|<T_j/(8r_j)}K(x-y)\cdot(\tilde X(x)-\tilde X(y))d\lambda_jd\lambda_j=-\theta_j^{-1}\int F(r_jx)\cdot\tilde X(x)d\lambda_j(x).$$
By Lemma C3 the right side is at most $C\theta_j^{-1}a_jt_j\lambda_j(B(0,\rho_0))\le C(\rho_0)T_j^{-\delta'/2}\to0$. In the left side, the part $|x-y|<\eta$ is at most $C\sup_{|x|\le\rho_0+1}\lambda_j(B(0,\rho_0+1))\int_0^{2\eta}\theta_{\lambda_j}(x,r')dr'\le C(\rho_0)\eta^{1-A}$ by (C.8), and the part where $|x|\le\rho_0$, $|y|>\rho$ (or conversely), $\rho\ge2\rho_0$, is at most $C(\rho_0)\int_\rho^{\infty}\theta_{\lambda_j,in}(0,r')\frac{dr'}{r'}\le C(\rho_0)(\rho^{-a'}+\theta_j^{-1}a_jt_j)$ by (C.6) and (C.3). Both are small uniformly in $j$ if $\eta$ is small and $\rho$, $j$ are large; on the rest $K(x-y)\cdot(\tilde X(x)-\tilde X(y))$ is continuous and the weak convergence applies. The same bounds hold for $\nu$. So $\frac12\iint K(x-y)\cdot(X(x)-X(y))d\nu d\nu=0$ on $\mathbb R^k$.

Thus $\nu\neq0$ satisfies all assumptions of Claim 2 (with $a''$ in place of $a'$), in contradiction to Claim 2. $\square$

**C6. Proof of Claim 1 (Theorem G).** Let $\frac43<s<3$, $s\ne2$, $k=\lceil s\rceil$, and
$$g_1(s)=\frac{3s^2-2ks+2k}{6s+3-4k}=\begin{cases}\frac{3s^2-4s+4}{6s-5},&\frac43<s<2,\\[2pt]\frac{s^2-2s+2}{2s-3},&2<s<3.\end{cases}$$

**Theorem G (proved, for all non-integer $s\in(\frac43,3)$, $d>s+1$).** *$\lim_{R\to\infty}R^{-g}\mu(B(0,R))=\infty$ for every $g<g_1(s)$. Moreover $g_1(s)>\frac s2$.*

Proof. Suppose that for some $g<g_1(s)$ this is false. Then there are $T_j\to\infty$ with $\mu(B(0,T_j))\le CT_j^g$; replacing $g$ by a slightly larger number $<g_1(s)$ we may assume $M=\mu(B(0,T))\le T^g$ for $T=T_j$. As before $0\in\operatorname{supp}\mu$, and $a,t,w=t^2/T$ are the numbers of C2. Fix parameters $\varepsilon_0,\delta,\delta'\in(0,1)$, $\kappa<\kappa_c$; $C$ denotes constants that do not depend on $T$ and on these parameters if it stands in an exponent, and that may depend on them otherwise. By (7.1) of the text (with $\kappa$), $h_\kappa(0,R)\ge c>0$ for $R\ge R_0$. By (7.1) and Proposition 6.3(a), as in 7.2(a) of the text, $M\ge T^{g_0}$ for large $T$ with any $g_0<\frac{2k}{3s+3-2k}$.

*Case A: $t>T^{1-\varepsilon_0}$.* Then $a=Mt^{-s-1}\le T^{(s+1)\varepsilon_0}MT^{-s-1}$ and $G(0,\frac T8)\le C(MT^{-s}+aT)\le CT^{(s+1)\varepsilon_0}MT^{-s}$. In Proposition C1 at $(0,\frac T8)$, $q\le T^C$, so
$$c\le h_\kappa(0,\tfrac T8)\le CT^{C\delta+3(s+1)\varepsilon_0}\,T^{s-\kappa}(MT^{-s})^3,\qquad M^3\ge cT^{2s+\kappa-C(\delta+\varepsilon_0)} .$$
As $2s+\kappa_c=2k$, this gives $g\ge\frac{2k}3-C(\delta+\varepsilon_0+\kappa_c-\kappa)$.

*Case B: $t\le T^{1-\varepsilon_0}$.* Let $R=wT^{\delta'}$ with $\delta'<\varepsilon_0$; so $R\le tT^{\delta'-\varepsilon_0}\le t$. *$R\to\infty$:* $a\le C/T$ gives $t\ge c(MT)^{1/(s+1)}$ and $w\ge cT^{\frac{2(1+g_0)}{s+1}-1}$, and for $g_0\to\frac{2k}{3s+3-2k}$ the exponent tends to $\frac{3+2k-3s}{3s+3-2k}>0$ (it is $\frac{7-3s}{3s-1}$ for $k=2$ and $\frac{3-s}{s-1}$ for $k=3$). By Proposition C5 and (C.3), $G(0,R)\le\int_R^tT^{\delta'}at\frac Rr\frac{dr}r+CaR\le CT^{\delta'}at$. Since $q\le T^C$, Proposition C1 and (7.1) give
$$c\le h_\kappa(0,R)\le CT^{C(\delta+\delta')}w^{s-\kappa}(at)^3\le CT^{C(\delta+\delta'+\kappa_c-\kappa)}\,w^{3s-2k}(at)^3$$
(recall $s-\kappa_c=3s-2k$, and $1\le w\le T$). Insert $w=t^2/T$, $t=(M/a)^{1/(s+1)}$:
$$w^{3s-2k}(at)^3=a^{\frac{4k-3s}{s+1}}M^{\frac{6s+3-4k}{s+1}}T^{-(3s-2k)} .$$
Here $4k-3s>0$, $6s+3-4k>0$ and $a\le C/T$, so
$$M^{6s+3-4k}\ge cT^{(4k-3s)+(s+1)(3s-2k)-C(\delta+\delta'+\kappa_c-\kappa)},\qquad(4k-3s)+(s+1)(3s-2k)=3s^2-2ks+2k .$$
So $g\ge g_1(s)-C(\delta+\delta'+\kappa_c-\kappa)$.

*Conclusion.* One of the two cases occurs for infinitely many $T_j$. We have $g_1(s)\le\frac{2k}3$: for $k=2$ this is $9s^2-36s+32\le0$, that is $\frac43\le s\le\frac83$; for $k=3$ it is $s^2-6s+8\le0$, that is $2\le s\le4$. Since $\varepsilon_0$, then $\delta'<\varepsilon_0$, $\delta$ and $\kappa_c-\kappa$ can be chosen arbitrarily small, both cases contradict $g<g_1(s)$. Finally $g_1(s)>\frac s2$ is $8>3s$ for $k=2$ and $4>s$ for $k=3$. $\square$

# Part D. Remarks

1. *Main idea.* The exponent is the condition $1\lesssim\theta_t^3w^{s-\kappa_c}$, where $\theta_t=at$ is the density at the scale $t$ at which the far field and the total mass $M$ balance, and $w=t^2/T$ is the thickness of the measure there. Three facts give it: the main estimate for every ball in terms of the one number $G(x_0,R)$ (Proposition C1), thinness by a barrier (Proposition C4), and the density bound down to the scale $w$ by blow-up and the Liouville theorem (Proposition C5, Claim 2).
2. *Claim 2* is proved by the maximum principle for the components of $R^s\nu$, which are $\alpha$-harmonic off the support ($\alpha=k+1-s$). It needs regularity of order $\kappa>1$. For $s\ge k-\frac12$ this is gained from order $\kappa_0<\kappa_c=2(k-s)$ by the continuation of the cubic identity beyond $\kappa_c$ (Lemma B1), the uniform coercivity (Proposition B4), a commutator estimate (Lemma B5) and the gap lemma (Lemma B6).
3. *Points on which the validity depends most:* the sign and size of the residue term in Lemma B1; the uniformity in $\tau\to0$ in Proposition B4 (two centres, slab case); that $r_\varepsilon$ is quadratic in the oscillation (B.4); in Part C, Step 1 of Proposition C1 (mean value of $S_R$, doubling) and the self-interaction inequality in step (3) of Proposition C4.
4. *Slightly more than claimed.* Theorem G holds for all non-integer $s\in(\frac43,3)$, $d>s+1$. Claim 3 holds with the thickness $C(d,s)t^2/T$. The condition $t<T^{1-\varepsilon_0}$ is used only for Proposition C5; for Claim 3, $t\le c_2T$ is enough.
5. *Used from the text:* Theorem 4 with its proof (3.1–3.4), (F1)–(F3), (4.4), (4.5) and the way they are used in 4.4–4.5, Lemmas 6.1, 6.2, Proposition 6.3(a), (7.1), and the consequence $\mu(B(0,R))\ge R^{g_0}$, $g_0<\frac{2k}{3s+3-2k}$, of the last two. Lemma 5.1 and (5.2) were not needed. From the literature: Hardy's inequality, Stirling's formula, the kernel bound for $e^{-t(-\Delta)^{\alpha/2}}$, the interpolation-free estimates of B0.
6. *Numerical checks (no part of the proofs).* (a) $k=2$, $s=1.3,\,1.55,\,1.7,\,1.9$, four values of $\kappa\in(\kappa_c,\alpha)$, 25 non-negative functions each (Gaussian bumps, random fields), computed with the Fourier transform on a grid $1024^2$: $J_\kappa(f)\ge\pi\gamma_\tau\iint(f(x)-f(y))^2(f(x)+f(y))|x-y|^{-k-2\tau}$ in all cases, with the quotient tending to $1$ for $\kappa\to\alpha$, as Lemma B1 predicts. (b) $\operatorname{Im}k_l(\xi)>0$ for $k=2,3,4$, $l<40$, $10^{-4}\le\xi\le10^3$, 25 values of $s$ and 7 values of $\kappa\in(\kappa_c,\alpha)$, with the lower bound of Lemma B2.
7. *Not checked:* the literature on the Liouville theorem and on related results (novelty); the text `constructor_A.md` was used as given.

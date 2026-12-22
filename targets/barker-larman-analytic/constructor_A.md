Curated by Paata Ivanisvili

# Planar convex bodies with real-analytic boundaries and equal tangent chords

Target `barker-larman-analytic` (problem N116; first open question of Section 1.5 of the paper). Constructor A, version 1, Tuesday 22 December 2026, 02:20 PT.

[P] = `paper/barker-larman-counterexample/main.tex`, final version, md5 `c9571e2afa4d85a2b49484b9a7139d30`. A first draft of the proof is in `code_audit2/optional_analytic.diff` there; this file replaces it (more details; no stable manifold theorem; the Addendum is new).

---

## 0. Results

$B$ is the closed unit disc in $\mathbb R^2=\mathbb C$, $L_\theta=\{x:\langle x,e^{i\theta}\rangle=1\}$. For a convex body $K$ with $B\subset\operatorname{int}K$: $\ell_K(\theta)=\operatorname{length}(K\cap L_\theta)$, $\rho_K(\phi)=\max\{t\ge0:te^{i\phi}\in K\}$. $\|h\|_{C^k}=\max_{0\le i\le k}\sup|h^{(i)}|$.

**Theorem A.** Let $N\ge4$ be even, $1\le p<N/2$ coprime to $N$, $\beta=\pi p/N$, and let $\mathrm{Rot}$ be the rotation by $2\pi/N$ about the origin. For every integer $k\ge2$ and every $\varepsilon>0$ there is a convex body $K\subset\mathbb R^2$ with:
1. $\partial K$ is a real-analytic curve with positive curvature, and $\mathrm{Rot}^2K=K$. If $4\mid N$, then $K=-K$.
2. $\|\rho_K-\sec\beta\|_{C^k}<\varepsilon$ and $B\subset\operatorname{int}K$.
3. $\ell_K(\theta+\frac{2\pi}N)=\ell_K(\theta)$ for all $\theta$, that is, $\ell_K=\ell_{\mathrm{Rot}K}$.
4. $\mathrm{Rot}K\ne K$.

**Addendum.** There are $\rho_1,\delta_0,c,C>0$, depending only on $N$ and $p$, and bodies $K_\delta$, $0<\delta\le\delta_0$, with properties 1, 3, 4 and $B\subset\operatorname{int}K_\delta$, such that $\rho_{K_\delta}$ extends to a holomorphic function in the strip $|\operatorname{Im}\phi|<\rho_1$ with $|\rho_{K_\delta}-\sec\beta|\le C\delta$ there, and $\max_{\mathbb R}|\rho_{K_\delta}-\rho_{\mathrm{Rot}K_\delta}|\ge c\delta$.

**Corollary B.** Let $r\ge1$. For every $k\ge2$ and $\varepsilon>0$ there are two different convex bodies $K_1,K_2\subset\mathbb R^2$ with $\ell_{K_1}=\ell_{K_2}$ such that for $i=1,2$: $K_i=-K_i$, $\partial K_i$ is a real-analytic curve with positive curvature, $B\subset\operatorname{int}K_i$, $\|\rho_{K_i}-r\|_{C^k}<\varepsilon$. One can take for $K_2$ a rotation of $K_1$ about the origin.

*Proof of B from A.* The numbers $p/N$ with $N=2^m\ge4$ and $p<N/2$ odd are dense in $(0,\frac12)$. Take such $N,p$ with $|\sec\frac{\pi p}N-r|<\frac\varepsilon2$, the body $K$ of Theorem A for $\frac\varepsilon2$, and $K_1=K$, $K_2=\mathrm{Rot}K$. As $4\mid N$, both are centrally symmetric. $\square$

**Idea.** By [P, Theorem 2] we need a function $f$ of period $\varpi=2\pi/N$ such that *both* separatrix connections of the twist map $F_f$ are unbroken. We look at the two connections in complex time. The same point $u$ is passed on one of them at the time $x$, on the other one at the time $\psi(x)$, and $\psi(x)-x\approx-\frac23\tan\beta\,(u-\frac\varpi2)$. For complex $u$ the imaginary part of this shift depends on $u$. If the correction of $f$ has a pole at $u$, its effect on the $k$-th Fourier coefficients of the two splittings has the size $|e^{-2\pi ikx}|$ and $|e^{-2\pi ik\psi(x)}|$. So poles near the middle of the connection and poles nearer to its end act differently on the two splittings, and the more so the larger $k$ is. Hence the linearized problem is solvable for all frequencies at once, with a loss of finitely many derivatives only, and a Newton iteration in strips $|\operatorname{Im}x|\le\mathrm{const}/\delta$ converges.

---

## 1. Notation and quoted results

$N,p$ are fixed; $\beta=\pi p/N$, $\varpi=2\pi/N$. *Absolute* constants depend only on $N,p$. "$\delta$ small" means $0<\delta\le\delta_0$, $\delta_0$ absolute; if another parameter is named, $\delta_0$ may depend on it. $C,c>0$ are absolute constants that may change from line to line; $C_A$ may depend also on $A$, and $O_A(\cdot)$ has a constant that may depend on $A$. Cauchy's estimate is always used on discs of radius at most $1$ in the variable $x$; on such discs $\omega$ (defined in Lemma R) changes by a bounded factor. "Analytic on a closed set" means continuous there and analytic in the interior. $\sigma,\tau\in\{+,-\}$.

$$\Gamma_+(t)=2\cos^2\!\beta\,\big(\tan(\tfrac t2+\beta)-\tan\beta\big),\quad\Gamma_-(t)=-\Gamma_+(-t),\quad\gamma_\sigma=\Gamma_\sigma^{-1},\quad g(S)=2\arctan S-2\beta,\quad F_f(u,S)=\big(u-g(S+f(u)),\,S+f(u)\big).\tag{1.1}$$

$\Gamma_\sigma$ is analytic near $0$, $\Gamma_\sigma(0)=0$, $\Gamma_\sigma'(0)=1$, $\Gamma_\sigma''(0)=\sigma\tan\beta$, and $g(\tan\beta+\frac q{2\cos^2\beta})=\gamma_+(q)$.

$$\varphi_0(y)=\tfrac{4\delta^2}N\sin Ny,\qquad\mathfrak s(y)=\tfrac4N\sin\tfrac{Ny}2,\qquad\mathsf p(t)=\tfrac4N\arctan(e^{-2t}).\tag{1.2}$$

Elementary: $\sin\frac{N\mathsf p(t)}2=\frac1{\cosh2t}$, $\cos\frac{N\mathsf p(t)}2=\tanh2t$, $\mathsf p'=-\mathfrak s(\mathsf p)=-\frac4{N\cosh2t}$, $\mathsf p(0)=\frac\varpi2$, $\mathsf p(-\infty)=\varpi$, $\mathsf p(\infty)=0$. $\mathsf p$ maps $|\operatorname{Im}t|<\frac\pi4$ univalently onto $0<\operatorname{Re}u<\varpi$ ($e^{-2t}$ maps the strip onto the right half-plane, $\arctan$ maps this onto $0<\operatorname{Re}<\frac\pi2$). From the addition theorem,

$$\sin\frac{N(\mathsf p(T)-\mathsf p(T'))}2=\frac{\sinh2T'-\sinh2T}{\cosh2T\cosh2T'}=\frac{2\cosh(T+T')\sinh(T'-T)}{\cosh2T\,\cosh2T'} .\tag{1.3}$$

If $|\operatorname{Im}T|,|\operatorname{Im}T'|\le\frac3{20}$ and $|\operatorname{Re}T'|\le3$, then $|\cosh(T+T')|\ge ce^{|\operatorname{Re}(T+T')|}$, $|\sinh(T'-T)|\ge c\min\{1,|T-T'|\}e^{|\operatorname{Re}(T-T')|}$, $|\cosh2T|\le e^{2|\operatorname{Re}T|}$; as $|a+b|+|a-b|\ge2|a|$, (1.3) gives

$$\Big|\sin\frac{N(\mathsf p(T)-\mathsf p(T'))}2\Big|\ge c\min\{1,|T-T'|\}.\tag{1.4}$$

**Quoted from [P]** (both parts were checked several times):

**(Q1)** [P, Lemma 2.1, Theorem 2]. There is an absolute $\eta>0$ such that for every $C^2$ function $R$ of period $2\varpi$ with $|R-\tan\beta|,|R'|,|R''|\le\eta$ the curve $u\mapsto(1+iR(u))e^{iu}$ bounds a strictly convex body $K_R$, $B\subset\operatorname{int}K_R$, with a boundary of positive curvature; $\rho_{K_R}(u+\arctan R(u))=(1+R(u)^2)^{1/2}$; $\mathrm{Rot}K_R=K_{R(\cdot-\varpi)}$, $\mathrm{Rot}^2K_R=K_R$. If $f$ has period $\varpi$ and $F_f$ maps the graph of $R$ into itself, then $\ell_{K_R}=\ell_{\mathrm{Rot}K_R}$.

**(Q2)** [P, Lemma 9.1 with its proof]. Fix $\sigma$. Let $\widehat F(y,Q)=(y+\gamma_\sigma(\delta Q'),Q')$, $Q'=Q+\frac1\delta\varphi_0(y)$, $h_0=\frac{Q^2}2+\frac4{N^2}\cos Ny$, $\mathcal V_h=(\partial_Qh,-\partial_yh)$. There are functions $h_1,h_2,\dots$, independent of $\delta$, analytic in $|\operatorname{Im}y|<\frac12$, $|Q|<\frac52$, of period $\varpi$ in $y$, real for real arguments, such that for every $A\ge0$ the time-$\delta$ map $\Phi_A$ of $\mathcal V_{H_A}$, $H_A=\sum_{i\le A}\delta^ih_i$, satisfies $\widehat F-\Phi_A=O_A(\delta^{A+2})$ for $|\operatorname{Im}y|\le\frac14$, $|Q|\le2$. Here $h_{i+1}$ is determined, up to a constant, by $\widehat F=\Phi_i+\delta^{i+2}\mathcal V_{h_{i+1}}+O(\delta^{i+3})$.

Nothing else of [P] is used, in particular nothing from its Sections 5–8 (Gevrey norms, cut-off functions, corrections near the fixed points), Lemma 9.2 and Proposition 9.3.

---

## 2. The dynamical statement

For $\sigma=\pm$ and a real-analytic function $\varphi$ of period $\varpi$, a **loop for $(\sigma,\varphi)$** is a real-analytic $y:\mathbb R\to(0,\varpi)$ with

$$\Gamma_\sigma\big(y(x+1)-y(x)\big)-\Gamma_\sigma\big(y(x)-y(x-1)\big)=\varphi(y(x)),\qquad y'<0,\quad y(-\infty)=\varpi,\quad y(\infty)=0 .\tag{2.1}$$

**Proposition P.** There are absolute $\tau_*,\rho_0\in(0,1)$ such that for small $\delta$ there are a function $\varphi$ of period $\varpi$, analytic in $|\operatorname{Im}u|\le\rho_0$, and functions $y_+,y_-$, analytic in $|\operatorname{Im}x|\le\tau_*/(2\delta)$, all real for real arguments, such that $y_\sigma$ is a loop for $(\sigma,\varphi)$, for $\sigma=+$ **and** for $\sigma=-$. Moreover
* (i) $\varphi(0)=0$, $|\varphi'(0)-4\delta^2|\le C\delta^3$, $|\varphi(u)-\varphi'(0)u|\le C\delta^2|u|^3$ for $|u|\le\rho_0$;
* (ii) for every $T\ge1$ there is $C_T$ with $|y_\sigma(x)-\mathsf p(\delta x)|\le C_T\delta$ for $|\operatorname{Im}x|\le\tau_*/(2\delta)$, $|\operatorname{Re}x|\le T/\delta$, if $\delta$ is small depending on $T$.

Sections 4–6 prove P. Section 3 derives Theorem A and the Addendum from P.

---

## 3. Proposition P implies Theorem A and the Addendum

Let $\varphi,y_\pm$ be as in P, $f=-\varphi/(2\cos^2\!\beta)$.

### 3.1 Two invariant graphs
Define $U,L$ on $[0,\varpi]$ by $U=L=\tan\beta$ at the end points and, for $x\in\mathbb R$,

$$U(y_-(x))=\tan\beta-\frac{\Gamma_-(y_-(x)-y_-(x-1))}{2\cos^2\beta},\qquad L(y_+(x))=\tan\beta+\frac{\Gamma_+(y_+(x+1)-y_+(x))}{2\cos^2\beta}.\tag{3.1}$$

$y_\pm$ are real-analytic bijections $\mathbb R\to(0,\varpi)$ with $y_\pm'<0$, and $y_\pm(x+1)-y_\pm(x)\to0$ for $x\to\pm\infty$. So $U,L$ are continuous, real-analytic on $(0,\varpi)$, and $L<\tan\beta<U$ there. Since $-\Gamma_-(t)=\Gamma_+(-t)$,
$$g(U(y_-(x)))=y_-(x-1)-y_-(x),\qquad g(L(y_+(x)))=y_+(x+1)-y_+(x),$$
and by (2.1) $U(y_-(x+1))-U(y_-(x))=-\varphi(y_-(x))/(2\cos^2\beta)=f(y_-(x))$, $\;L(y_+(x-1))-L(y_+(x))=f(y_+(x))$. Inserting this into (1.1):
$$F_f\big(y_-(x),U(y_-(x))\big)=\big(y_-(x+1),U(y_-(x+1))\big),\qquad F_f\big(y_+(x),L(y_+(x))\big)=\big(y_+(x-1),L(y_+(x-1))\big).$$
Also $F_f$ fixes $(0,\tan\beta)$ and $(\varpi,\tan\beta)$, because $f(0)=f(\varpi)=0$. So $F_f$ maps the graphs of $U$ and of $L$ onto themselves. Let $R$ be the function of period $2\varpi$ with $R=U$ on $[0,\varpi]$ and $R=L(\cdot-\varpi)$ on $[\varpi,2\varpi]$. As $F_f$ commutes with $u\mapsto u+\varpi$, it maps the graph of $R$ onto itself.

### 3.2 A normal form at the fixed point
Let $\varphi$ be any function with (i), $\check\varphi(u):=-\varphi(-u)$ (it also satisfies (i), with the same derivative at $0$). Define $\kappa>0$ by $4\sinh^2\frac\kappa2=\varphi'(0)$ and $\lambda=e^{-\kappa}$; so $\delta\le\kappa\le3\delta$, $\varphi'(0)=\lambda^{-1}(1-\lambda)^2$.

**Lemma 3.1.** There are absolute $\varepsilon_0,c_0,C>0$, $4c_0<\frac\varpi2$, such that for small $\delta$:

(a) There is $\mathcal Y_\sigma=\mathcal Y_\sigma[\varphi]$, analytic in $|\zeta|\le\varepsilon_0$, real on the real axis, $|\mathcal Y_\sigma(\zeta)-\zeta|\le C|\zeta|^2$, unique with $\mathcal Y_\sigma(\zeta)=\zeta+O(\zeta^2)$ and
$$\Gamma_\sigma\big(\mathcal Y_\sigma(\lambda^2\zeta)-\mathcal Y_\sigma(\lambda\zeta)\big)-\Gamma_\sigma\big(\mathcal Y_\sigma(\lambda\zeta)-\mathcal Y_\sigma(\zeta)\big)=\varphi(\mathcal Y_\sigma(\lambda\zeta)).\tag{3.2}$$
(b) $\mathcal Y_{-\sigma}[\varphi](\zeta)=-\mathcal Y_\sigma[\check\varphi](-\zeta)$.

(c) $m_\sigma^{\pm1}(y)=\mathcal Y_\sigma(\lambda^{\pm1}\mathcal Y_\sigma^{-1}(y))$ are analytic in $|y|\le4c_0$, inverse to each other near $0$, $|m_\sigma^{\pm1}(y)-y|\le C\delta|y|$, and $m_{-\sigma}[\varphi](y)=-m_\sigma[\check\varphi](-y)$.

(d) There is $\varepsilon'>0$ (depending on $\delta$ and $\varphi$) such that: if $0<z_n<\varepsilon'$ $(n\ge0)$, $z_n\to0$ and $\Gamma_\sigma(z_{n+1}-z_n)-\Gamma_\sigma(z_n-z_{n-1})=\varphi(z_n)$ for $n\ge1$, then $z_{n-1}=m_\sigma^{-1}(z_n)$ for $n\ge1$.

*Proof.* (a) (variant of [P, Lemma 4.1].) Write $\mathcal Y=\sum_{k\ge1}c_k\zeta^k$, $c_1=1$, $\mu_k=1-\lambda^k$, $|\sum a_k\zeta^k|_\rho=\sum|a_k|\rho^k$ (submultiplicative). $D_1(\zeta)=\mathcal Y(\lambda^2\zeta)-\mathcal Y(\lambda\zeta)$ and $D_0(\zeta)=\mathcal Y(\lambda\zeta)-\mathcal Y(\zeta)$ have the coefficients $-\lambda^k\mu_kc_k$ and $-\mu_kc_k$. Let $\Gamma^\circ(t)=\Gamma_\sigma(t)-t=O(t^2)$ and $\varphi^\circ(y)=\varphi(y)-\varphi'(0)y=\sum_{j\ge3}\varphi_jy^j$; by (i), $\varphi^\circ(u)/u^3$ is bounded by $C\delta^2$ in $|u|\le\rho_0$, so $|\varphi_j|\le C\delta^2\rho_0^{3-j}$. Comparing the coefficients of $\zeta^k$ in (3.2) we get
$$d_kc_k=-[\Gamma^\circ(D_1)-\Gamma^\circ(D_0)]_k+[\varphi^\circ(\mathcal Y(\lambda\,\cdot))]_k,\qquad d_k=\mu_k^2-\lambda^{k-1}(1-\lambda)^2=(1-\lambda^{k-1})(1-\lambda^{k+1}).$$
For $k=1$ both sides are $0$. Let $\nu(\mathcal Y)=\kappa^{-1}\sum\mu_k|c_k|\rho^k$. Then $|D_0|_\rho,|D_1|_\rho\le\kappa\nu(\mathcal Y)$, and $|\mathcal Y|_\rho\le2\nu(\mathcal Y)$ because $\mu_k\ge\mu_1\ge\frac\kappa2$. If $\nu(\mathcal Y)\le c$, the right-hand side has norm at most $C\kappa^2(\nu(\mathcal Y)^2+\nu(\mathcal Y)^3)$. For $k\ge2$, $\mu_k/d_k\le1/(1-\lambda^{k-1})\le2/\kappa$. So the map $h=\sum_{k\ge2}c_k\zeta^k\mapsto h^{new}$ given by the recursion satisfies $\nu(h^{new})\le C(\nu(\mathcal Y)^2+\nu(\mathcal Y)^3)$, $\nu(\mathcal Y)\le\rho+\nu(h)$, and it has the Lipschitz constant $C(\rho+\nu(h))$ in the same sense. Hence for $\rho\le\varepsilon_0$ it is a contraction of $\{\nu(h)\le C'\rho^2\}$. The coefficients are determined recursively, so the fixed point is unique and does not depend on $\rho$. With $\rho=|\zeta|$: $|h(\zeta)|\le2\nu(h)\le C|\zeta|^2$.

(b) By $\Gamma_{-\sigma}(t)=-\Gamma_\sigma(-t)$ the function $-\mathcal Y_\sigma[\check\varphi](-\zeta)$ solves (3.2) for $(-\sigma,\varphi)$; use uniqueness. (c) $\mathcal Y_\sigma$ is univalent near $0$ and close to the identity, uniformly in $\delta$; $m_\sigma(y)-y=\mathcal Y_\sigma(\lambda\zeta)-\mathcal Y_\sigma(\zeta)$ for $y=\mathcal Y_\sigma(\zeta)$. The last formula is (b).

(d) Let $m=m_\sigma$, $w(y)=\Gamma_\sigma(y-m^{-1}(y))$. By (3.2), $w(m(y))=\Gamma_\sigma(m(y)-y)=w(y)+\varphi(y)$. Let $q_n=\Gamma_\sigma(z_n-z_{n-1})$ and $r_n=q_n-w(z_n)$, $n\ge1$; $r_n\to0$. Then $q_{n+1}=q_n+\varphi(z_n)=w(m(z_n))+r_n$, and
$$z_{n+1}-m(z_n)=\gamma_\sigma(w(m(z_n))+r_n)-\gamma_\sigma(w(m(z_n)))=(1+O(\varepsilon'))r_n .$$
So $r_{n+1}=q_{n+1}-w(z_{n+1})=r_n-[w(z_{n+1})-w(m(z_n))]=(1-w'(0)+O(\varepsilon'))r_n$ with $w'(0)=1-\lambda^{-1}$. (The constants in $O$ depend on $\delta,\varphi$.) If $\varepsilon'$ is small, $|r_{n+1}|\ge\frac{1+\lambda^{-1}}2|r_n|$ for all $n\ge1$. As $r_n\to0$, all $r_n$ vanish, that is, $z_n-z_{n-1}=z_n-m^{-1}(z_n)$. $\square$

### 3.3 $R$ near $0$ and $\varpi$
**Claim.** With $m_\pm=m_\pm[\varphi]$, for all real $u$ with $|u|<4c_0$,

$$R(u)=\tan\beta+\frac{\Gamma_+(m_-^{-1}(u)-u)}{2\cos^2\beta},\qquad R(\varpi+u)=\tan\beta+\frac{\Gamma_+(m_+(u)-u)}{2\cos^2\beta}.\tag{3.3}$$

So $R$ is real-analytic near $0$ and near $\varpi$, hence on $\mathbb R$, and it extends analytically to $|u|<4c_0$ and $|u-\varpi|<4c_0$ with $|R-\tan\beta|\le C\delta$ there.

*Proof.* For $u=0$ this is clear. In each of the following four cases Lemma 3.1(d) gives a relation for all $x$ near $+\infty$ or $-\infty$; both sides are real-analytic in $x$ as long as the argument of $m_\pm^{\pm1}$ is in $(-4c_0,4c_0)$, a half-line of values $x$, so the relation holds on this half-line.

*First formula, $u>0$.* $u=y_-(x)$. (d) with $\sigma=-$, $z_n=y_-(x-1+n)$: $y_-(x-1)=m_-^{-1}(y_-(x))$. Insert this in (3.1) and use $-\Gamma_-(t)=\Gamma_+(-t)$.

*First formula, $u<0$.* Here $R(u)=R(u+2\varpi)=L(\varpi+u)$. Let $v(x)=\varpi-y_+(x)$, so $v>0$ is increasing and $v(-\infty)=0$. From (2.1), with $\varphi(\varpi-v)=\varphi(-v)=-\check\varphi(v)$: $\Gamma_+(v(x-1)-v(x))-\Gamma_+(v(x)-v(x+1))=\check\varphi(v(x))$. So $z_n=v(x+1-n)$ satisfies the recursion in (d) for $(+,\check\varphi)$, and $v(x+1)=m_+[\check\varphi]^{-1}(v(x))=-m_-^{-1}(-v(x))$ by (c). For $u=-v(x)$: $\varpi+u=y_+(x)$ and $y_+(x+1)-y_+(x)=v(x)-v(x+1)=-u+m_-^{-1}(u)$. Insert this in (3.1).

*Second formula, $u>0$.* $R(\varpi+u)=L(u)$, $u=y_+(x)$, and $y_+(x+1)=m_+(y_+(x))$ by (d). *Second formula, $u<0$.* $R(\varpi+u)=U(\varpi+u)$. Let $v(x)=\varpi-y_-(x)=-u$. As before, for $(-,\check\varphi)$: $v(x-1)=m_-[\check\varphi](v(x))=-m_+(-v(x))=-m_+(u)$. So $y_-(x-1)-y_-(x)=v(x)-v(x-1)=-u+m_+(u)$, and $-\Gamma_-(y_-(x)-y_-(x-1))=\Gamma_+(m_+(u)-u)$. The last sentence of the claim follows from Lemma 3.1(c). $\square$

### 3.4 $R$ away from $0$ and $\varpi$
Fix an absolute $T$ with $\mathsf p(T)<\frac{c_0}2$, $\mathsf p(-T)>\varpi-\frac{c_0}2$. By (ii), $[c_0,\varpi-c_0]\subset y_\sigma([-\frac T\delta,\frac T\delta])$ for small $\delta$. Let $u_1=y_\sigma(x_1)\in[c_0,\varpi-c_0]$, $|x_1|\le T/\delta$, $h(s)=y_\sigma(x_1+\frac s\delta)$, $c_5=\min\{\frac{\tau_*}4,\frac14\}$. By (ii) with $T+1$, $|h(s)-\mathsf p(\delta x_1+s)|\le C\delta$ for $|s|\le2c_5$, so $|h'(s)-\mathsf p'(\delta x_1+s)|\le C\delta$ for $|s|\le c_5$. Since $|\mathsf p'(\delta x_1)|\ge c$ and $\mathsf p''$ is bounded, there is an absolute $c_6\le\frac12c_5$ with $|h'(s)-\mathsf p'(\delta x_1)|\le\frac12|\mathsf p'(\delta x_1)|$ for $|s|\le c_6$. So $h$ is univalent in $|s|<c_6$ and its image contains the disc $|u-u_1|<2\rho_2$, $\rho_2$ absolute. By (3.1), on this disc
$$U(h(s))=\tan\beta-\frac{\Gamma_-(h(s)-h(s-\delta))}{2\cos^2\beta}\ (\sigma=-),\qquad L(h(s))=\tan\beta+\frac{\Gamma_+(h(s+\delta)-h(s))}{2\cos^2\beta}\ (\sigma=+)$$
are analytic, and $|h(s\pm\delta)-h(s)|\le C\delta$. So $U$ and $L$ extend analytically to $|u-u_1|<2\rho_2$ with $|U-\tan\beta|,|L-\tan\beta|\le C\delta$.

Two discs with real centres that intersect have an interval of the real axis in common, and their intersection is connected. So all these extensions and those of 3.3 fit together: **$R$ extends analytically to a strip $|\operatorname{Im}u|<\rho_3$, $\rho_3>0$ absolute, with $|R-\tan\beta|\le C\delta$ there.**

### 3.5 The body
By Cauchy's estimate $\|R-\tan\beta\|_{C^k}\le C_k\delta$ on $\mathbb R$. For small $\delta$ (Q1) applies; put $K_\delta=K_R$. By 3.1 and (Q1), $\ell_{K_\delta}=\ell_{\mathrm{Rot}K_\delta}$ (property 3) and $\mathrm{Rot}^2K_\delta=K_\delta$; if $4\mid N$, then $-1$ is a power of $\mathrm{Rot}^2$, the rotation by $4\pi/N$. The curve $x(u)=(1+iR(u))e^{iu}$ is real-analytic and $x'(u)=e^{iu}(-R+i(1+R'))\ne0$. This is property 1.

*Property 4 and the lower bound.* Let $y_-(x_1)=\frac\varpi2$. By (ii), $|\delta x_1|\le C\delta$, and with $h$ as in 3.4, $y_-(x_1-1)-y_-(x_1)=h(-\delta)-h(0)=-\delta\mathsf p'(0)+O(\delta^2)=\frac{4\delta}N+O(\delta^2)$. So $R(\frac\varpi2)=U(\frac\varpi2)\ge\tan\beta+c\delta$; in the same way $R(\frac{3\varpi}2)=L(\frac\varpi2)\le\tan\beta-c\delta$. Let $\phi_1=\frac\varpi2+\arctan R(\frac\varpi2)$. Then $\rho_{K_\delta}(\phi_1)=(1+R(\frac\varpi2)^2)^{1/2}$, while $\rho_{\mathrm{Rot}K_\delta}(\phi_1)=(1+R(u'-\varpi)^2)^{1/2}$ with $u'+\arctan R(u'-\varpi)=\phi_1$, so $|u'-\frac\varpi2|\le C\delta$ and $R(u'-\varpi)=R(\frac{3\varpi}2)+O(\delta^2)$. Hence $\rho_{K_\delta}(\phi_1)-\rho_{\mathrm{Rot}K_\delta}(\phi_1)\ge c\delta$.

*The strip.* $\Theta(u)=u+\arctan R(u)$ is analytic in $|\operatorname{Im}u|<\rho_3$ and $|\Theta(u)-u-\beta|\le C\delta$. For $|\operatorname{Im}\phi|<\rho_1:=\frac{\rho_3}2$ the equation $\Theta(u)=\phi$ has exactly one solution with $|u-(\phi-\beta)|\le C\delta$ (write it as $u=\phi-\arctan R(u)$; this is a contraction, since $|(\arctan R)'|\le C\delta$ on $|\operatorname{Im}u|\le\frac34\rho_3$), analytic in $\phi$, real for real $\phi$. So $\rho_{K_\delta}(\phi)=(1+R(u)^2)^{1/2}$ extends to $|\operatorname{Im}\phi|<\rho_1$ and $|\rho_{K_\delta}-\sec\beta|\le C\delta$ there. This proves the Addendum, and property 2 for small $\delta$ by Cauchy's estimate. $\square$

---

## 4. Reference loops

**Lemma R.** There is an absolute $\tau_*\in(0,\frac1{20}]$ such that for every $A\ge1$ and every $\delta$ that is small depending on $A$ there are real numbers $\kappa_1,\mu$, the same for both signs, $|\kappa_1-2\delta|\le\delta^2$, $|\mu|\le C_A\delta^A$, and functions $y^0_+,y^0_-$, analytic in $|\operatorname{Im}x|\le2\tau_*/\delta$, real for real $x$, with the following properties. Put $\varphi^0=(1+\mu)\varphi_0$, $\omega(x)=1/\cosh(\kappa_1\operatorname{Re}x)$.

(a) $y^0_\sigma(x)=\mathsf p(T_\sigma(\delta x))$ with $T_\sigma$ analytic and injective in $|\operatorname{Im}t|\le2\tau_*$, $T_\sigma(0)=0$, $|T_\sigma'-1|\le C\delta$, $|\operatorname{Im}T_\sigma|\le3\tau_*$, $|2T_\sigma(\delta x)-\kappa_1x|\le C\delta$. Hence $y^0_\sigma$ is injective, $0<\operatorname{Re}y^0_\sigma<\varpi$, $(y^0_\sigma)'<0$ on $\mathbb R$, and
$$c\delta\omega\le|(y^0_\sigma)'|\le C\delta\omega,\qquad c\,\omega\le\big|\sin\tfrac{Ny^0_\sigma}2\big|\le C\omega .\tag{4.1}$$
(b) For $|\operatorname{Im}x|\le\frac{3\tau_*}{2\delta}$, $|\operatorname{Re}x|\le\frac2\delta$ the equations $y^0_+(x)=y^0_-(\psi(x))$, $y^0_-(x)=y^0_+(\psi^{-1}(x))$ define analytic functions, and
$$\big|\psi^{\pm1}(x)-x\pm\tfrac23\tan\beta\,(\mathsf p(\delta x)-\tfrac\varpi2)\big|\le C_A\delta .\tag{4.2}$$
(c) For $y=y^0_\sigma$ and $|\operatorname{Im}x|\le2\tau_*/\delta$,
$$\big|\Gamma_\sigma(y(x+1)-y(x))-\Gamma_\sigma(y(x)-y(x-1))-\varphi^0(y(x))\big|\le C_A\delta^{A+2}\omega(x)^2 .\tag{4.3}$$

*Proof.* Fix $\sigma$, let $H=H_A$, $\Phi=\Phi_A$ be as in (Q2).

**Critical points.** $(0,0)$ is a critical point of $h_0$. If it is one of $h_0,\dots,h_i$, then $\widehat F$ and $\Phi_i$ fix $(0,0)$ for all $\delta$, so $\mathcal V_{h_{i+1}}(0,0)=0$. So $(0,0)$ and by periodicity $(\varpi,0)$ are critical points of all $h_i$. We normalize $h_i(0,0)=0$ for $i\ge1$; then $h_i(\varpi,0)=0$.

**The function $h_1$.** With $V=\frac4N\sin Ny$ and $\gamma_\sigma(t)=t-\frac\sigma2\tan\beta\,t^2+O(t^3)$ we have $\widehat F=(y+\delta Q+\delta^2V-\frac\sigma2\tan\beta\,\delta^2Q^2,\ Q+\delta V)+O(\delta^3)$, and $\Phi_0=(y+\delta Q+\frac{\delta^2}2V,\ Q+\delta V+\frac{\delta^2}2V'Q)+O(\delta^3)$. So $\mathcal V_{h_1}=(\frac12V-\frac\sigma2\tan\beta\,Q^2,-\frac12V'Q)$, that is,
$$h_1=\tfrac2N\,Q\sin Ny-\tfrac\sigma6\tan\beta\,Q^3 .\tag{4.4}$$

**The separatrix of $H$.** Let $\mathcal N_r=\{y\in\mathbb C:\operatorname{dist}(y,[0,\varpi])\le r\}$ and let $r_0\le\frac18$ be absolute such that $|\mathfrak s|\le\frac32$ on $\mathcal N_{r_0}$ and $\mathfrak s$ vanishes there only at $0,\varpi$ (simple zeros, $\mathfrak s'(0)=2$, $\mathfrak s'(\varpi)=-2$). Since $h_0-\frac4{N^2}=\frac12(Q^2-\mathfrak s(y)^2)$, we have $H-H(0,0)=\frac12(Q^2-\mathfrak s^2)+\delta G$, $G=\sum_{1\le i\le A}\delta^{i-1}h_i$, and for $y\in\mathcal N_{r_0}$, $|Q|\le2$: $|G|\le C_A(|\mathfrak s(y)|+|Q|)^2$, $|\partial_QG|\le C_A(|\mathfrak s(y)|+|Q|)$. For $Q=-\mathfrak s(1+\delta P)$ the equation $H=H(0,0)$ reads
$$P+\tfrac\delta2P^2+\mathsf q(y,P)=0,\qquad\mathsf q(y,P)=\mathfrak s(y)^{-2}\,G\big(y,-\mathfrak s(y)(1+\delta P)\big).$$
$\mathsf q$ is bounded by $C_A$ for $|P|\le\delta^{-1/2}$, so its singularities at $y=0,\varpi$ are removable, and $|\partial_P\mathsf q|=\delta|\partial_QG/\mathfrak s|\le C_A\delta$. By the contraction principle there is a unique solution $P=P(y)$, $|P|\le C_A$, analytic in $\mathcal N_{r_0}$, real for real $y$. Put $Q_*=-\mathfrak s(1+\delta P)$. The graph $Q=Q_*(y)$ is a piece of a level set of $H$ on which $\partial_QH\ne0$ for $y\ne0,\varpi$. So the flow of $\mathcal V_H$ preserves it, and on it
$$\dot y=\partial_QH(y,Q_*(y))=-\mathfrak s(y)(1+\delta P_1(y)),\qquad P_1=P-\frac{\partial_QG(y,Q_*(y))}{\mathfrak s(y)} .\tag{4.5}$$
As $\frac2N\sin(Ny)/\mathfrak s=\cos\frac{Ny}2$, (4.4) gives $P=\cos\frac{Ny}2-\frac\sigma6\tan\beta\,\mathfrak s+O_A(\delta)$ and $\partial_QG/\mathfrak s=\cos\frac{Ny}2-\frac\sigma2\tan\beta\,\mathfrak s+O_A(\delta)$. So
$$P_1=\tfrac\sigma3\tan\beta\;\mathfrak s+\delta E,\qquad E\text{ analytic},\ |E|\le C_A\text{ on }\mathcal N_{r_0}.\tag{4.6}$$

**The number $\kappa_1$.** By (4.5) the numbers $-2(1+\delta P_1(0))$ and $+2(1+\delta P_1(\varpi))$ are eigenvalues of the linear parts of $\mathcal V_H$ at $(0,0)$ and at $(\varpi,0)$. These linear parts are equal by periodicity and have trace $0$. So $P_1(0)=P_1(\varpi)$, and by (4.6) $E(0)=E(\varpi)$. Put $\kappa_1=2\delta(1+\delta P_1(0))=2\delta+O_A(\delta^3)$. *Both signs give the same $\kappa_1$:* let $\widehat F_\sigma$ be the map for the sign $\sigma$. As $\varphi_0$ is odd and $\gamma_-(q)=-\gamma_+(-q)$, $\widehat F_-(-z)=-\widehat F_+(z)$. By induction on $i$ (the last sentence of (Q2)) $h_i$ for $\sigma=-$ is $h_i(-\,\cdot)$ for $\sigma=+$. So the linear parts at $(0,0)$ agree.

Since $E-E(0)$ and $\mathfrak s$ vanish at $0,\varpi$, (4.6) gives, for $\delta$ small depending on $A$ and with an **absolute** $C$,
$$|P_1(y)-P_1(0)|\le(C+C_A\delta)|\mathfrak s(y)|\le C|\mathfrak s(y)|\qquad(y\in\mathcal N_{r_0/2}).\tag{4.7}$$

**(a)** Let $\tau_*\le\frac1{20}$ be absolute with $\mathsf p(\{|\operatorname{Im}T|\le3\tau_*\})\subset\mathcal N_{r_0/4}$; this is possible since $|\operatorname{Im}\mathsf p(t+is)|\le\frac4N\frac{|s|}{\cos2s}$. By $\mathsf p'=-\mathfrak s(\mathsf p)$ the solution of (4.5) with $y=\frac\varpi2$ at the time $0$ is $\mathsf p(T_\sigma(t))$, where $T_\sigma$ is the inverse function of
$$t_\sigma(T)=\int_0^T\frac{dT'}{1+\delta P_1(\mathsf p(T'))} .\tag{4.8}$$
By (4.7) the integrand is $\frac{2\delta}{\kappa_1}+\delta\,\varrho(T')$, $|\varrho(T')|\le C|\mathfrak s(\mathsf p(T'))|\le Ce^{-2|\operatorname{Re}T'|}$ for $|\operatorname{Im}T'|\le3\tau_*$. So $t_\sigma(T)=\frac{2\delta}{\kappa_1}T+\delta\varrho_1(T)$ with $|\varrho_1|,|\varrho_1'|\le C$. For $|\operatorname{Im}t|\le2\tau_*$ the equation $T=\frac{\kappa_1}{2\delta}(t-\delta\varrho_1(T))$ has a unique solution in $|\operatorname{Im}T|\le3\tau_*$, by contraction. This is $T_\sigma(t)$; it is real for real $t$, and all statements on $T_\sigma$ follow. With $2T_\sigma(\delta x)=\kappa_1x+O(\delta)$, $|\operatorname{Im}2T_\sigma|\le\frac3{10}$ and $\cosh a\cos b\le|\cosh(a+ib)|\le\cosh a$ we get $c/\omega\le|\cosh2T_\sigma(\delta x)|\le C/\omega$, and (4.1) follows from the formulas after (1.2). We note
$$y^0_\sigma(x\pm1)=M^{\pm1}(y^0_\sigma(x)),\qquad M=\text{time-}\delta\text{ map of (4.5)}.\tag{4.9}$$

**(b)** For $|T|\le3$, by (4.8), (4.6) and $\mathfrak s(\mathsf p)=-\mathsf p'$: $t_\sigma(T)=T-\delta\int_0^TP_1(\mathsf p)\,dT'+O_A(\delta^2)=T+\frac\sigma3\delta\tan\beta\,(\mathsf p(T)-\frac\varpi2)+O_A(\delta^2)$. The equation $y^0_+(x)=y^0_-(\psi)$ means $T_+(\delta x)=T_-(\delta\psi)=:T$, that is, $\delta x=t_+(T)$, $\delta\psi=t_-(T)$. Subtract, and use $T=\delta x+O(\delta)$. The formula for $\psi^{-1}$ is obtained in the same way.

**(c)** Let $\mathsf e(y)=\Gamma_\sigma(M(y)-y)-\Gamma_\sigma(y-M^{-1}(y))-\varphi_0(y)$, $y\in\mathcal N_{r_0/2}$. We compare $\widehat F(y,Q_*(y))$ with $\Phi(y,Q_*(y))=(M(y),Q_*(M(y)))$ by (Q2). The second components give $\delta Q_*(y)+\varphi_0(y)=\delta Q_*(M(y))+O_A(\delta^{A+2})$; then the first ones give $\Gamma_\sigma(M(y)-y)=\delta Q_*(M(y))+O_A(\delta^{A+2})$. Using the last relation also at $M^{-1}(y)$ we get $\mathsf e=O_A(\delta^{A+2})$ on $\mathcal N_{r_0/2}$. $M$ fixes $0$ and $\varpi$, $M'(0)=e^{-\kappa_1}$, $M'(\varpi)=e^{\kappa_1}$, $\varphi_0'(0)=\varphi_0'(\varpi)=4\delta^2$. So $\mathsf e(0)=\mathsf e(\varpi)=0$ and $\mathsf e'(0)=\mathsf e'(\varpi)=2\cosh\kappa_1-2-4\delta^2$; by Cauchy's estimate this is $O_A(\delta^{A+2})$. Put $\mu=\mathsf e'(0)/(4\delta^2)$; it is the same for both signs. $\mathsf e-\mu\varphi_0$ has double zeros at $0,\varpi$ and is $O_A(\delta^{A+2})$, so by the maximum principle $|\mathsf e-\mu\varphi_0|\le C_A\delta^{A+2}|\mathfrak s|^2$ on $\mathcal N_{r_0/2}$. With (4.9) and (4.1) this is (4.3). $\square$

---

## 5. The linear problem

$\tau_*$ is fixed from now on. We use Lemma R with a fixed $A$; $\delta$ is small depending on $A$, but all constants $C,c$ are absolute.

### 5.1 Strips and arcs
$$b_0=\frac{8\tan\beta}{3N},\quad\mathsf d=\tfrac12b_0\tau_*,\quad\mathsf m=\tfrac1{10}b_0\tau_*,\quad d_0=\min\{\tfrac1{16},\tfrac{\mathsf m}4\},\quad s_+=0,\quad s_-=\tfrac1\delta .$$
Always $H\in[\frac{\tau_*}\delta-\frac12,\frac{\tau_*}\delta]$, $0<d\le d_0$, and
$$h_+=H-d,\quad h_-=H+\mathsf d-d,\quad S_\sigma(H)=\{|\operatorname{Im}x|\le h_\sigma+d\},\quad\mathcal A_\tau=\{s-ih_\tau:\ s\in\mathbb R,\ |s-s_\tau|\le1\}.$$
So $S_+(H)$ has the half-width $H$ and $S_-(H)$ the half-width $H+\mathsf d$. For small $\delta$ they lie in $|\operatorname{Im}x|\le\frac{5\tau_*}{4\delta}$. We shall correct $\varphi$ by functions with poles at the points $y_\tau(\xi)$, $\xi\in\mathcal A_\tau$: one arc of poles near the middle of the loop $y_+$, one nearer to the end of the loop $y_-$.

**(5.1)** For small $\delta$: $\ \operatorname{Im}(\psi(\xi)-\xi)\le-\mathsf d-\mathsf m$ for $\xi\in\mathcal A_+$, and $\ \operatorname{Im}(\psi^{-1}(\xi)-\xi)\le\mathsf d-\mathsf m$ for $\xi\in\mathcal A_-$.

*Proof.* From $\mathsf p'=-\frac4{N\cosh2t}$, for $0<\eta\le\frac1{10}$ and real $t$,
$$\operatorname{Im}\mathsf p(t-i\eta)=\frac4N\int_0^\eta\operatorname{Re}\frac1{\cosh(2t-2is)}\,ds,\qquad\operatorname{Re}\frac1{\cosh(2t-2is)}=\frac{\cosh2t\cos2s}{\cosh^22t-\sin^22s}.\tag{5.2}$$
For $t=0$ the last quotient is $1/\cos2s\ge1$; for $t=1$ it is at most $\cosh2/(\cosh^22-0.04)<0.27$. For $\xi\in\mathcal A_+$, $\delta\xi=-i\tau_*+O(\delta)$; by (4.2) the first left-hand side is $-\frac23\tan\beta\operatorname{Im}\mathsf p(-i\tau_*)+O_A(\delta)\le-b_0\tau_*+O_A(\delta)$, and $b_0\tau_*>0.6\,b_0\tau_*=\mathsf d+\mathsf m$. For $\xi\in\mathcal A_-$, $\delta\xi=1-i\tau_*+O(\delta)$, and the second one is $\frac23\tan\beta\operatorname{Im}\mathsf p(1-i\tau_*)+O_A(\delta)\le0.27\,b_0\tau_*+O_A(\delta)$, while $\mathsf d-\mathsf m=0.4\,b_0\tau_*$. $\square$

### 5.2 The kernel
$$\mathsf K(u,c)=\frac N2\Big(\frac{\sin(Nu/2)}{\sin(Nc/2)}\Big)^4\cot\frac{N(u-c)}2\qquad(c\notin\varpi\mathbb Z).\tag{5.3}$$
As a function of $u$ it has the period $\varpi$, zeros of order $\ge4$ on $\varpi\mathbb Z$, simple poles with residue $1$ on $c+\varpi\mathbb Z$, and no other poles.

### 5.3 Admissible pairs
A pair $(y_+,y_-)$ is **admissible** for $(H,d)$ if $y_\sigma$ is analytic in $S_\sigma(H)$, real for real $x$,

**(C1)** $|y_\sigma-y^0_\sigma|+|(y_\sigma-y^0_\sigma)'|\le\delta^4\omega$ on $S_\sigma(H)$, $\sigma=\pm$,

**(C2)** for all $\sigma,\tau$ and $\xi\in\mathcal A_\tau$ the function $\mathsf D_{\sigma\tau}(x,\xi)=\mathsf K(y_\sigma(x),y_\tau(\xi))\,y_\tau'(\xi)-\mathsf K(y^0_\sigma(x),y^0_\tau(\xi))\,(y^0_\tau)'(\xi)$ satisfies $\displaystyle\int_{\operatorname{Im}x=\pm h_\sigma}|\partial_x^2\mathsf D_{\sigma\tau}(x,\xi)|\,|dx|\le\delta$.

Consequences of (C1) (they hold at all points where the functions are defined and satisfy the inequality in (C1)):

**(5.4)** $c\delta\omega\le|y_\sigma'|\le C\delta\omega$, $\ c\omega\le|\sin\frac{Ny_\sigma}2|\le C\omega$, $\ y_\sigma'<0$ on $\mathbb R$.

**(5.5)** $|\sin\frac{N(y_\sigma(x)-y_\sigma(\xi))}2|\ge c\min\{1,\delta|x-\xi|\}$ if $|\operatorname{Re}\xi|\le\frac2\delta$.

**(5.6)** If $\tau\ne\sigma$, $\xi\in\mathcal A_\tau$ and $|\operatorname{Im}x|\le h_\sigma+\frac{\mathsf m}2$, then $|\sin\frac{N(y_\sigma(x)-y_\tau(\xi))}2|\ge c\delta$. In particular this holds for all $x\in S_\sigma(H)$, since $d\le\frac{\mathsf m}4$.

*Proof.* (5.4) is (4.1) and (C1). (5.5): for $y^0_\sigma$ it is (1.4) with $T=T_\sigma(\delta x)$, $T'=T_\sigma(\delta\xi)$, $|T-T'|\ge\frac12\delta|x-\xi|$; by (C1), $y_\sigma(x)-y_\sigma(\xi)$ differs from its value for $y^0_\sigma$ by at most $2\delta^4\min\{1,|x-\xi|\}$, which is much smaller. (5.6): $y^0_\tau(\xi)=y^0_\sigma(\xi')$ with $\xi'=\psi^{\pm1}(\xi)$, and (5.1) says $\operatorname{Im}\xi'\le-h_\sigma-\mathsf m$ in both cases [$\sigma=-,\tau=+$: $-h_+-\mathsf d-\mathsf m=-h_--\mathsf m$; $\sigma=+,\tau=-$: $-h_-+\mathsf d-\mathsf m=-h_+-\mathsf m$]. So $|x-\xi'|\ge\frac{\mathsf m}2$, and (5.5) for $y^0_\sigma$ gives $c\delta$; (C1) changes this by $O(\delta^4)$. $\square$

### 5.4 The main lemma
**Lemma L.** There are absolute $C,c_*,\rho_0>0$ such that for small $\delta$ the following holds. Let $(y_+,y_-)$ be admissible for $(H,d)$. Let $\mathsf E_\sigma$ $(\sigma=\pm)$ be analytic in $S_\sigma(H)$, real for real $x$, $|\mathsf E_\sigma|\le\mathsf a\,\omega^3$, $\int_{\mathbb R}\mathsf E_\sigma\,dx=0$. Then there is a function $V_1(u)=\sin^4(\frac{Nu}2)\,V_2(u)$ of period $\varpi$, real for real $u$, such that for **both** signs
$$\sum_{n\in\mathbb Z}\big[(V_1\circ y_\sigma)'-\mathsf E_\sigma\big](x+n)=0\qquad(x\in\mathbb R).\tag{5.7}$$
$V_2$ is analytic with $|V_2|\le C\mathsf a\,\delta^{-1}d^{-2}$ for $|\operatorname{Im}u|\le2\rho_0$ and in the discs of radius $c_*\delta d$ about the points $y_\sigma(x)$, $x\in S_\sigma(H-2d)$, $\sigma=\pm$.

*Proof.* **Step 1 (ansatz).** Let $\chi\in C_c^\infty(\mathbb R)$, $\operatorname{supp}\chi\subset[-1,1]$, $\sum_n\chi(s+n)=1$. For $g=(g^+,g^-)$, $g^\pm=(g^\pm_k)_{k\ge1}\in\ell^1$ (complex), put, with $\xi=s-ih_\tau$,
$$G_\tau(s)=\chi(s-s_\tau)\sum_{k\ge1}g^\tau_ke^{2\pi iks},\qquad\mathcal V(u)=\sum_{\tau=\pm}\int_{\mathbb R}G_\tau(s)\,\mathsf K(u,y_\tau(\xi))\,y_\tau'(\xi)\,ds,\qquad V_1(u)=\mathcal V(u)+\overline{\mathcal V(\bar u)}.$$
On the real axis $V_1\circ y_\sigma=O(\omega^4)$. We compute, for $k\ge1$ and $\sigma=\pm$,
$$\mathsf G^\sigma_k(g)=e^{2\pi kh_\sigma}\int_{\mathbb R}V_1(y_\sigma(x))\,e^{-2\pi ikx}\,dx .$$

**Step 2 (reference loops).** Let $y_\pm=y^0_\pm$, $\xi\in\mathcal A_\tau$. By (1.4) the function $x\mapsto\mathsf K(y^0_\sigma(x),y^0_\tau(\xi))(y^0_\tau)'(\xi)$ has in $|\operatorname{Im}x|\le\frac{3\tau_*}{2\delta}$ exactly one pole, at the point $x=\psi_{\sigma\tau}(\xi)$ with $y^0_\sigma(\psi_{\sigma\tau}(\xi))=y^0_\tau(\xi)$, that is, $\psi_{\sigma\sigma}=\mathrm{id}$, $\psi_{-+}=\psi$, $\psi_{+-}=\psi^{-1}$. Its residue is $(y^0_\tau)'(\xi)/(y^0_\sigma)'(\psi_{\sigma\tau}(\xi))=\psi_{\sigma\tau}'(\xi)$. The pole is in the lower half-plane, at a height $\ge-\frac{5\tau_*}{4\delta}$. On the lines $|\operatorname{Im}x|=\frac{3\tau_*}{2\delta}$ the function is at most $C\delta\omega^4$ by (4.1) and (1.4), and $\int\omega^4\le C/\delta$. We move the path from $\mathbb R$ to $\operatorname{Im}x=-\frac{3\tau_*}{2\delta}$:
$$\int_{\mathbb R}\mathsf K(y^0_\sigma(x),y^0_\tau(\xi))(y^0_\tau)'(\xi)e^{-2\pi ikx}dx=-2\pi i\,\psi_{\sigma\tau}'(\xi)\,e^{-2\pi ik\psi_{\sigma\tau}(\xi)}+O(e^{-3\pi k\tau_*/\delta}).$$
On $\mathbb R$ the part $\overline{\mathcal V(\bar u)}$ of $V_1$ is the conjugate of $\mathcal V$. Its integral against $e^{-2\pi ikx}$ is the conjugate of $\int\mathcal V(y^0_\sigma)e^{2\pi ikx}dx$; here we move the path to $\operatorname{Im}x=+\frac{3\tau_*}{2\delta}$, meet no pole, and get $O(e^{-3\pi k\tau_*/\delta})(\|g^+\|+\|g^-\|)$. Since $h_\sigma\le\frac{5\tau_*}{4\delta}$, and since $\int\chi(s-s_\sigma)e^{2\pi i(j-k)s}ds=\mathbf 1_{j=k}$, we obtain with $\tau=-\sigma$
$$\mathsf G_k^\sigma=-2\pi i\Big[g_k^\sigma+\sum_{j\ge1}\mathsf O^\sigma_{kj}g^\tau_j\Big]+O(e^{-\pi k\tau_*/(2\delta)})(\|g^+\|_{\ell^1}+\|g^-\|_{\ell^1}),\tag{5.8}$$
$$\mathsf O^\sigma_{kj}=\int\chi(s-s_\tau)e^{2\pi i(j-k)s}\,\mathsf e_k(s)\,ds,\qquad\mathsf e_k(s)=\psi_{\sigma\tau}'(\xi)\exp\big(2\pi k(h_\sigma-h_\tau)-2\pi ik(\psi_{\sigma\tau}(\xi)-\xi)\big).$$
Now $|\exp(-2\pi ik(\psi_{\sigma\tau}(\xi)-\xi))|=\exp(2\pi k\operatorname{Im}(\psi_{\sigma\tau}(\xi)-\xi))$ and $h_--h_+=\mathsf d$. So (5.1) gives **in both cases** $|\mathsf e_k(s)|\le(1+C_A\delta)e^{-2\pi k\mathsf m}$. By (4.2) and Cauchy's estimate (the distance to the boundary of the domain in Lemma R(b) is $\ge c/\delta$) the derivatives of orders $1,2,3$ of $\psi_{\sigma\tau}(\xi)-\xi$ are $O_A(\delta)$; so $|\mathsf e_k'|+|\mathsf e_k''|\le C_A\delta(1+k^2)e^{-2\pi k\mathsf m}\le C_A\delta$. Write $\mathsf e_k=\mathsf e_k(s_\tau)+(\mathsf e_k-\mathsf e_k(s_\tau))$. The first term contributes $\mathsf e_k(s_\tau)\mathbf 1_{j=k}$ to $\mathsf O_{kj}^\sigma$. For the second one two integrations by parts give at most $C_A\delta/(1+(j-k)^2)$. Hence $\sup_j\sum_k|\mathsf O^\sigma_{kj}|\le e^{-2\pi\mathsf m}+C_A\delta$, and on $\ell^1\oplus\ell^1$ with the norm $\max\{\|g^+\|,\|g^-\|\}$
$$\mathsf G=-2\pi i\,(1+\mathsf O+\mathsf S)\,g,\qquad\|\mathsf O\|\le e^{-2\pi\mathsf m}+C_A\delta,\quad\|\mathsf S\|\le C\delta,\tag{5.9}$$
where $\mathsf S$ is real-linear (it contains conjugates).

**Step 3 (admissible loops).** For an admissible pair the difference to Step 2 consists of integrals of $\mathsf D_{\sigma\tau}(x,\xi)e^{\mp2\pi ikx}$ over $\mathbb R$. For fixed $\xi\in\mathcal A_\tau$, $\mathsf D_{\sigma\tau}(\cdot,\xi)$ is analytic in $|\operatorname{Im}x|\le h_\sigma$: for $\tau=\sigma$ both terms have the simple pole $x=\xi$ with the residue $1$, and by (5.5) no other poles; for $\tau\ne\sigma$ there are no poles by (5.6). It decays like $\omega^4$ for $\operatorname{Re}x\to\pm\infty$. We move the path to $\operatorname{Im}x=\mp h_\sigma$ and integrate by parts twice; by (C2) each integral is at most $(2\pi k)^{-2}e^{-2\pi kh_\sigma}\delta$. So the contribution to $\mathsf G^\sigma_k$ is at most $Ck^{-2}\delta(\|g^+\|+\|g^-\|)$, and (5.9) holds for admissible pairs with another $\mathsf S$, $\|\mathsf S\|\le C\delta$. For small $\delta$, $\|\mathsf O+\mathsf S\|\le q_0:=\frac12(1+e^{-2\pi\mathsf m})<1$, and $g\mapsto\mathsf G(g)$ is invertible with an absolute bound for the inverse.

**Step 4 (solution).** Let $\mathsf b^\sigma_k=e^{2\pi kh_\sigma}(2\pi ik)^{-1}\int_{\mathbb R}\mathsf E_\sigma e^{-2\pi ikx}dx$, $k\ge1$. We move the path to $\operatorname{Im}x=-(h_\sigma+d)$, the boundary of $S_\sigma(H)$: $|\mathsf b_k^\sigma|\le C\mathsf a\,\delta^{-1}k^{-1}e^{-2\pi kd}$, so $\|\mathsf b^\sigma\|_{\ell^1}\le C\mathsf a(\delta d)^{-1}$. Let $\mathsf G(g)=\mathsf b$; then $\|g^\pm\|_{\ell^1}\le C\mathsf a(\delta d)^{-1}$. The left-hand side of (5.7) is a continuous function of period $1$ whose $k$-th Fourier coefficient is $\int_{\mathbb R}[(V_1\circ y_\sigma)'-\mathsf E_\sigma]e^{-2\pi ikx}dx$. For $k\ge1$ this is $2\pi ik\,e^{-2\pi kh_\sigma}(\mathsf G_k^\sigma-\mathsf b_k^\sigma)=0$; for $k\le-1$ it vanishes because everything is real on $\mathbb R$; for $k=0$ because $V_1(0)=V_1(\varpi)=0$ and $\int\mathsf E_\sigma=0$. This proves (5.7).

**Step 5 (bounds).** By (5.3), $V_1=\sin^4(\frac{Nu}2)V_2$ with $V_2(u)=\mathcal V_2(u)+\overline{\mathcal V_2(\bar u)}$ and
$$\mathcal V_2(u)=\sum_\tau\int_{\mathbb R}G_\tau(s)\,\frac N2\Big(\sin\frac{Ny_\tau(\xi)}2\Big)^{-4}\cot\frac{N(u-y_\tau(\xi))}2\;y_\tau'(\xi)\,ds .$$
$V_2$ is a single-valued analytic function outside the arcs $y_\tau(\mathcal A_\tau)$, their conjugates and their translates by $\varpi\mathbb Z$. On the arcs $|\sin\frac{Ny_\tau(\xi)}2|\ge c$ and $|y_\tau'|\le C\delta$ by (5.4), as $|\operatorname{Re}\xi|\le\frac2\delta$. For $u=y_\sigma(x)$, $x\in S_\sigma(H-2d)=\{|\operatorname{Im}x|\le h_\sigma-d\}$, we have $|\sin\frac{N(u-y_\tau(\xi))}2|\ge c\delta d$: for $\tau=\sigma$ by (5.5), because $|x-\xi|\ge d$; for $\tau\ne\sigma$ by (5.6). The same holds for the conjugate arcs, because $\overline{y_\tau(\xi)}=y_\tau(\bar\xi)$, and it remains true with a smaller constant if $u$ is changed by at most $c_*\delta d$. So $|V_2|\le C\,\frac{\mathsf a}{\delta d}\cdot\delta\cdot\frac1{\delta d}$. Finally, by (5.2) and (C1), $\operatorname{Im}y_\tau(\xi)\ge c$ for $\xi\in\mathcal A_\tau$. So for $|\operatorname{Im}u|\le2\rho_0$ with a small absolute $\rho_0$ the cotangents are bounded, and $|V_2|\le C\mathsf ad^{-1}$ there. $\square$

---

## 6. The iteration: proof of Proposition P

$a$ denotes absolute positive integers that may grow from line to line, finitely many times. $B$ is an absolute integer, chosen after all these $a$, much larger than they are. $\delta$ is small depending on $B$. We use Lemma R with $A=B$. (This is possible because the constants and exponents in Lemma L do not depend on $A$.) Put
$$d_j=2^{-j}d_0,\quad H_0=\frac{\tau_*}\delta,\quad H_{j+1}=H_j-4d_j,\quad e_j=\delta^B2^{-Bj}\qquad(j\ge0).$$
Then $H_j\ge\frac{\tau_*}\delta-8d_0\ge\frac{\tau_*}\delta-\frac12$.

**Induction claim.** Upper indices $j$ are indices, not powers. There are functions $\varphi^j$ of period $\varpi$, real for real $u$, and pairs $(y^j_+,y^j_-)$, starting with $\varphi^0,y^0_\pm$ from Lemma R, such that
* (I1) $(y^j_+,y^j_-)$ is admissible for $(H_j,d_j)$;
* (I2) $\varepsilon^j_\sigma(x):=\Gamma_\sigma(y(x+1)-y(x))-\Gamma_\sigma(y(x)-y(x-1))-\varphi^j(y(x))$, $y=y^j_\sigma$, is defined and satisfies $|\varepsilon^j_\sigma|\le e_j\omega^2$ on $S_\sigma(H_j)$;
* (I3) $\varphi^j=\varphi^0+\sum_{i<j}\nu_i$ with $\nu_i=(\sin^4(\tfrac{N\cdot}2)V_{2,i})'$, where $V_{2,i}$ is analytic and $|V_{2,i}|\le C(\delta d_i)^{-a}e_i$ for $|\operatorname{Im}u|\le2\rho_0$ and in the discs of radius $c_*\delta d_i$ about $y^i_\sigma(x)$, $x\in S_\sigma(H_i-2d_i)$;
* (I4) $|y^{i+1}_\sigma-y^i_\sigma|+|(y^{i+1}_\sigma-y^i_\sigma)'|\le C(\delta d_i)^{-a}e_i\,\omega$ on $S_\sigma(H_{i+1})$ for $i<j$.

For $j=0$: (I1) is trivial, (I2) is (4.3) with $A=B$.

### 6.1 One step
Assume the claim for $j$. We omit $j$ and $\sigma$ where possible: $y=y^j_\sigma$, $\varepsilon=\varepsilon^j_\sigma$, $H=H_j$, $d=d_j$, $e=e_j$. Let $\Delta(x)=y(x+1)-y(x)$ and $\mathsf E=y'\varepsilon$; $|\mathsf E|\le C\delta e\,\omega^3$.

*Mean value.* $\int_{\mathbb R}y'(x)[\Gamma_\sigma(\Delta(x))-\Gamma_\sigma(\Delta(x-1))]dx=\int(y'(x)-y'(x+1))\Gamma_\sigma(\Delta(x))dx=-\int\Delta'\,\Gamma_\sigma(\Delta)dx=0$, since $\Delta(\pm\infty)=0$. And $\int_{\mathbb R}y'\varphi^j(y)dx=-\int_0^\varpi\varphi^j\,du=0$, since $\varphi^j$ is the derivative of a function of period $\varpi$ ($\varphi^0=(1+\mu)\varphi_0$ and the $\nu_i$ are). So $\int_{\mathbb R}\mathsf E=0$.

Lemma L with $\mathsf a=C\delta e$ gives $V_1=\sin^4(\frac{Nu}2)V_2$ with $|V_2|\le Ce\,d^{-2}$. Put $\nu=V_1'$ and $\varphi^{j+1}=\varphi^j+\nu$. This is (I3). By (5.4) and Cauchy's estimate, for $x\in S_\sigma(H-2d)$ and $|v|\le\frac{c_*}2\delta d\,\omega(x)$,
$$|\nu(y(x)+v)|\le C(\delta d)^{-a}e\,\omega^3,\quad|\nu'(y(x)+v)|\le C(\delta d)^{-a}e\,\omega^2,\quad|\nu''(y(x)+v)|\le C(\delta d)^{-a}e .\tag{6.1}$$

*The linearized equation.* Let $r=y'(\nu(y)-\varepsilon)=(V_1\circ y)'-\mathsf E$. On $S_\sigma(H-2d)$, $|r|\le C(\delta d)^{-a}e\,\omega^3$, and $\sum_nr(x+n)=0$ by (5.7) and analytic continuation. So
$$q(x):=-\sum_{n\ge1}r(x+n)=\sum_{n\le0}r(x+n),\qquad z(x):=-\sum_{n\ge0}\frac{q(x+n)}{\mathsf P(x+n)},\qquad\mathsf P(x)=\Gamma_\sigma'(\Delta(x))\,y'(x)\,y'(x+1)$$
satisfy $q(x)-q(x-1)=r(x)$, $z(x+1)-z(x)=q(x)/\mathsf P(x)$, $|q|\le C(\delta d)^{-a}e\,\omega^3$ (use the first series for $\operatorname{Re}x\ge0$, the second one for $\operatorname{Re}x<0$) and, since $|\mathsf P|\ge c\delta^2\omega^2$ and $\sum_n\omega(x+n)\le C/\delta$, $|z|\le C(\delta d)^{-a}e$. Put
$$y^{j+1}_\sigma=y+y_1,\qquad y_1=y'z,\qquad\mathcal Ly_1:=\Gamma_\sigma'(\Delta(x))\big(y_1(x+1)-y_1(x)\big)-\Gamma_\sigma'(\Delta(x-1))\big(y_1(x)-y_1(x-1)\big)-(\varphi^j)'(y)\,y_1 .$$
With $y_1(x+1)-y_1(x)=y'(x+1)(z(x+1)-z(x))+\Delta'(x)z(x)$, $y_1(x)-y_1(x-1)=y'(x-1)(z(x)-z(x-1))+\Delta'(x-1)z(x)$ and the derivative $\varepsilon'=\Gamma_\sigma'(\Delta(x))\Delta'(x)-\Gamma_\sigma'(\Delta(x-1))\Delta'(x-1)-(\varphi^j)'(y)y'$ of (I2) we get
$$y'(\mathcal Ly_1-z\varepsilon')=\mathsf P(x)(z(x+1)-z(x))-\mathsf P(x-1)(z(x)-z(x-1))=q(x)-q(x-1)=r(x),$$
that is, $\mathcal Ly_1=\nu(y)-\varepsilon+z\varepsilon'$.

*The new error.* Let $\Delta_1(x)=y_1(x+1)-y_1(x)$ and $\mathsf Q(x)=\Gamma_\sigma(\Delta+\Delta_1)-\Gamma_\sigma(\Delta)-\Gamma_\sigma'(\Delta)\Delta_1$. Then
$$\varepsilon^{j+1}_\sigma=\varepsilon+\mathcal Ly_1-\nu(y)+\mathsf Q(x)-\mathsf Q(x-1)-\big[\varphi^j(y+y_1)-\varphi^j(y)-(\varphi^j)'(y)y_1\big]-\big[\nu(y+y_1)-\nu(y)\big]$$
$$=z\varepsilon'+\mathsf Q(x)-\mathsf Q(x-1)-[\dots]-[\dots].$$
On $S_\sigma(H-3d)$: $|\varepsilon'|\le Cd^{-1}e\,\omega^2$, $|y_1|\le C(\delta d)^{-a}e\,\omega$, and as $B$ is large this is much smaller than $\delta d\,\omega$. So $|z\varepsilon'|,|\mathsf Q|\le C(\delta d)^{-a}e^2\omega^2$, and by (6.1) $|\nu(y+y_1)-\nu(y)|\le C(\delta d)^{-a}e^2\omega^3$. For the first bracket we need $|(\varphi^j)''|\le C$ at the points $y(x)+v$, $x\in S_\sigma(H_j)$, $|v|\le\frac{c_*}2\delta d_j\omega(x)$. For $\varphi^0$ this is clear. For $\nu_i$, $i<j$: $S_\sigma(H_j)\subset S_\sigma(H_i-4d_i)$; $y^j_\sigma+v=y^i_\sigma+v'$ with $|v'|\le\sum_{l\ge i}C(\delta d_l)^{-a}e_l\omega+\frac{c_*}4\delta d_i\omega\le\frac{c_*}2\delta d_i\omega$ by (I4) and $d_j\le\frac12d_i$; so (6.1) for the step $i$ gives $|\nu_i''|\le C(\delta d_i)^{-a}e_i$, and the sum over $i$ is at most $1$. (The same remark shows that $\varphi^{j+1}(y^{j+1}_\sigma(x))$ is defined.) Altogether, on $S_\sigma(H_{j+1})$,
$$|\varepsilon^{j+1}_\sigma|\le C(\delta d_j)^{-a}e_j^2\,\omega^2=C\,d_0^{-a}\,\delta^{B-a}\,2^{(a-B)j}\,2^B\,e_{j+1}\,\omega^2\le e_{j+1}\omega^2,$$
because $B>a$ and $\delta$ is small depending on $B$. This is (I2) for $j+1$. (I4) for $i=j$ follows from the bound for $y_1$ on $S_\sigma(H-2d)$ and Cauchy's estimate with the radius $d$.

### 6.2 The new pair is admissible
*(C1).* $\sum_{i\le j}C(\delta d_i)^{-a}e_i\le C\,d_0^{-a}\delta^{B-a}\sum_i2^{(a-B)i}\le\delta^4$.

*(C2).* Let $h_\sigma,\mathcal A_\tau$ belong to $(H_{j+1},d_{j+1})$. We write $\mathsf D_{\sigma\tau}=\sum_{i\le j}\mathsf D^{(i)}$, where $\mathsf D^{(i)}(x,\xi)$ is the difference of $\mathsf K(y_\sigma(x),y_\tau(\xi))y_\tau'(\xi)$ for the pairs number $i+1$ and $i$. For $i\le j$ we have $H_{j+1}-d_{j+1}\le H_{i+1}-d_{i+1}$ (equality for $i=j$; for $i<j$, $H_{j+1}\le H_{i+2}=H_{i+1}-4d_{i+1}$). So these pairs are defined and satisfy the inequality in (C1) for $|\operatorname{Im}x|\le h_\sigma+d_{i+1}$ and on $\mathcal A_\tau$. Let $\varrho=\frac12d_{i+1}\le\frac{\mathsf m}8$ and $|\operatorname{Im}x|\le h_\sigma+\varrho$.
 - If $\tau\ne\sigma$, or $\tau=\sigma$ and $|x-\xi|\ge\frac\varrho2$, then $|\sin\frac{N(y_\sigma(x)-y_\tau(\xi))}2|\ge c\delta\varrho$ for both pairs by (5.5), (5.6), also on the segment between the two pairs of values. Since $\partial_u\mathsf K=O(\omega^3(\delta\varrho)^{-2})$ and $\partial_c\mathsf K=O(\omega^4(\delta\varrho)^{-2})$ there, (I4) gives $|\mathsf D^{(i)}(x,\xi)|\le C(\delta d_{i+1})^{-a}e_i\,\omega(x)^3$.
 - If $\tau=\sigma$ and $|x-\xi|<\frac\varrho2$, the same bound follows from the maximum principle in the disc $|x-\xi|\le\frac\varrho2$: $\mathsf D^{(i)}(\cdot,\xi)$ is analytic there, because both poles at $x=\xi$ have the residue $1$.

By Cauchy's estimate $|\partial_x^2\mathsf D^{(i)}|\le C(\delta d_{i+1})^{-a}e_i\,\omega^3$ for $|\operatorname{Im}x|\le h_\sigma$. We integrate over $\operatorname{Im}x=\pm h_\sigma$ (a factor $C/\delta$) and sum over $i$: the result is at most $C_{B}\delta^{B-a}\le\delta$. The induction is complete.

### 6.3 The limit
$H_j\ge\frac{\tau_*}{2\delta}$ for all $j$. By (I4) $y^j_\sigma$ and their derivatives converge uniformly in $|\operatorname{Im}x|\le\frac{\tau_*}{2\delta}$ to $y_\sigma,y_\sigma'$ with $|y_\sigma-y^0_\sigma|+|(y_\sigma-y^0_\sigma)'|\le\delta^4\omega$. So $y_\sigma$ is real on $\mathbb R$, $y_\sigma'<0$ there, $y_\sigma(-\infty)=\varpi$, $y_\sigma(\infty)=0$. By (I3) $\varphi^j\to\varphi$ uniformly in $|\operatorname{Im}u|\le\rho_0$, $\varphi$ is analytic there, real on $\mathbb R$, of period $\varpi$, and
$$\varphi=\varphi^0+\big(\sin^4(\tfrac{Nu}2)\,\widetilde V(u)\big)',\qquad|\widetilde V|\le\sum_iC(\delta d_i)^{-a}e_i\le\delta^{B-a}\le\delta^4\quad\text{for }|\operatorname{Im}u|\le2\rho_0 .\tag{6.2}$$
By (I2), $e_j\to0$, and the convergence on the real axis, $y_\sigma$ satisfies (2.1) with $\varphi$, for both signs.

(i) By (6.2) $\varphi(0)=0$, $\varphi'(0)=(\varphi^0)'(0)=4\delta^2(1+\mu)$, and $\varphi(u)-\varphi'(0)u=(1+\mu)\frac{4\delta^2}N(\sin Nu-Nu)+O(\delta^4|u|^3)=O(\delta^2|u|^3)$. (ii) $|T_\sigma(t)-t|\le C(1+|t|)\delta$ and $\mathsf p'$ is bounded in $|\operatorname{Im}t|\le3\tau_*$, so $|y_\sigma(x)-\mathsf p(\delta x)|\le\delta^4+C(1+T)\delta$. This proves Proposition P. $\square$

---

## 7. Claim ledger

| No. | Claim | Where | Status |
|---|---|---|---|
| 1 | Theorem A (all even $N\ge4$, $p<N/2$ coprime to $N$, all $k,\varepsilon$) | 3.5 | proved from P and (Q1) |
| 2 | Addendum (uniform complex strip, size $C\delta$, distance $\ge c\delta$) | 3.4, 3.5 | proved from P and (Q1) |
| 3 | Corollary B (all $r\ge1$, centrally symmetric) | 0 | proved from A |
| 4 | Lemma 3.1 (normal form, uniqueness of orbits that tend to the fixed point) | 3.2 | proved here |
| 5 | $R$ is real-analytic at the two fixed points, formulas (3.3) | 3.3 | proved here |
| 6 | Lemma R (reference loops; time shift (4.2); error (4.3)) | 4 | proved here from (Q2) |
| 7 | Gap inequalities (5.1) | 5.1 | proved here |
| 8 | Lemma L (one correction for both signs, all frequencies) | 5.4 | proved here |
| 9 | Proposition P (Newton iteration) | 6 | proved here |
| Q1 | [P, Lemma 2.1, Theorem 2] | – | quoted; checked by several audits |
| Q2 | [P, Lemma 9.1 with its proof] | – | quoted; checked by several audits |

Claims 1–9 have been read again line by line by the constructor. Nobody else has checked them yet.

**What a referee should check first.** (1) The sign and the size of the time shift (4.2): it comes from $P_1=\frac\sigma3\tan\beta\,\mathfrak s+O(\delta)$. (2) The two inequalities (5.1): the choice $\mathsf d=\frac12b_0\tau_*$ must beat the shift $-b_0\tau_*$ at $t=0$ and the shift $+0.27b_0\tau_*$ at $t=1$, so that both off-diagonal blocks in (5.8) are small for every $k\ge1$. (3) That the constants and exponents in Lemma L do not depend on $A=B$. (4) The mean value $\int\mathsf E_\sigma=0$ in 6.1 (exactness), which allows us to have no condition for $k=0$. (5) Condition (C2) is reproduced by the iteration (Section 6.2). (6) Both signs use one and the same function $V_1$.

## 8. What is not claimed
* Nothing about pairs $K_1,K_2$ that are not rotations of each other; no description of all pairs.
* No explicit formula and no explicit constants; no statement that $K$ is algebraic or that $f$ is entire.
* For $N\equiv2$ modulo $4$ the body $K$ is **not** centrally symmetric ($\mathrm{Rot}K=-K$).
* Nothing for $n\ge3$, nothing for inner bodies other than a disc.
* It is not claimed that the separatrices of $F_{f_0}$, $f_0=-\varphi_0/(2\cos^2\beta)$, coincide; $f$ is a small correction of a multiple of $f_0$.
* No uniformity in $N,p$: $\delta_0,\rho_1$ depend on them.
* Only the oddness of $p$ is used, not that $p$ is coprime to $N$; we do not state this as a theorem.

## 9. Numerical evidence (not used in the proofs)
In this folder, `code_A/iteration.py` with `output_iteration.txt` (double precision; $V_1$ with poles on the two arcs, exact nonlinear maps):
* *The operator of Lemma L*, frequencies $j,k\le3$, $\delta=0.1$ and $0.05$, pairs $(4,1),(6,1),(8,3),(12,3)$: the blocks "own loop" are the identity up to $0.016$ (quadrature on the arcs); the cross blocks have $\ell^1$ norms between $0.88$ and $1.01$ (limits for $\delta\to0$ according to (4.2): $0.73$ to $0.96$, all $<1$); condition numbers $3.6$ to $4.3$.
* *The iteration of Section 6* (only the frequencies $k\le4$ are corrected). The splittings of the two connections are closed together by one function $\varphi$; for example $(N,p)=(4,1)$, $\delta=0.25$: $(2\cdot10^{-6},2\cdot10^{-8})\to(2\cdot10^{-9},2\cdot10^{-9})\to(3\cdot10^{-12},2\cdot10^{-12})\to(2\cdot10^{-14},4\cdot10^{-15})$. The remaining error for larger $\delta$ is the uncorrected frequency $k=5$.

In `paper/barker-larman-counterexample/code_audit2/`:
* `bodies_newton.py`: for nine choices of $(N,p,\delta)$ a direct Newton iteration for the Fourier coefficients of $R$ (independent of this construction) converges; the coefficients decay geometrically; the chords, computed by intersecting $L_v$ with the curve, satisfy $\max|\ell_K(v+\varpi)-\ell_K(v)|\approx10^{-13}$ to $10^{-12}$, while $\mathrm{Rot}K\ne K$ and $\ell_K$ is not constant.
* `time_shift.py`: formula (4.2) for real and complex $x$, pairs $(4,1),(6,1),(8,3),(12,3)$; the error divided by $\delta$ tends to $0$.
* `pole_functionals.py`: the formula in Step 2 of Lemma L for $k=1,2$, both signs, both arcs, relative errors $10^{-20}$ to $10^{-28}$; the shifts in (5.1) divided by $b_0\tau_*$ are about $-1.01$ to $-1.03$ and $0.267$ to $0.274$ (needed: $\le-0.6$ and $\le0.4$).

## 10. Credit
The question is Problem 5 in Section 7 of Alfonseca, Nazarov, Ryabogin and Yaskin (2023), after Barker and Larman (2001, Conjecture 2); the case of $C^\infty$ boundaries is [P, Theorem 1 and Corollary 1]. The interpolating Hamiltonian (Q2) is standard (Benettin and Giorgilli 1994). Berger and Turaev (2019, Section 5) restore two broken separatrix connections by one smooth perturbation $(x,y)\mapsto(x,y+\psi(x))$, in a situation in which the second connection can be corrected without touching the first one; here this is not possible. A search on 22 December 2026 found no planar counterexample besides [P]; the statement on real-analytic boundaries is new as far as we can tell.

---

## Errata after the audit
(Added when the result was recorded, 22 December 2026. The text above is unchanged; md5 of the audited version 73a90dac3fc8c76562d4ef1d615bcf3f. No step of the proof changes.)

1. **Section 1, notation** (F1 of the hostile audit). The sentence "Cauchy's estimate is always used on discs of radius at most $1$ in the variable $x$; on such discs $\omega$ (defined in Lemma R) changes by a bounded factor" is not true for Section 3.4 (variable $s=\delta(x-x_1)$, discs of radius $c_5$) and for Step 2 of Lemma L (discs of radius $c/\delta$). Correct: "In Sections 5.3 to 6 Cauchy's estimate in the variable $x$ is used on discs of radius at most $1$; on such discs $\omega$ (defined in Lemma R) changes by a bounded factor."
2. **Section 10, credit** (F2). Add: P. Berger, *Coexistence of chaotic and elliptic behaviors among analytic, symplectic diffeomorphisms of any surface*, J. Éc. polytech. Math. 10 (2023), 525–547. Corollary B there gives a real-analytic area-preserving map of the disc with four pairs of unbroken separatrix connections, by a surgery on surfaces. It does not concern maps of the form $F_f$. Compare also S. Ushiki, C. R. Acad. Sci. Paris Sér. A-B 291 (1980), A447–A449: a real-analytic diffeomorphism of the plane that extends to an automorphism of $\mathbb C^2$ has no separatrix connections. The maps $F_f$ do not extend in this way, since $g$ is not an entire function.
3. **Section 7.** The last sentence of the ledger ("Nobody else has checked them yet") is obsolete, see `AUDIT.md`.

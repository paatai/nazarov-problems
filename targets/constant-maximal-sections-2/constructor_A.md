Curated by Paata Ivanisvili

# N110: constant maximal sections and constant projections. The ball is isolated among real-analytic solutions with a fixed radius of analyticity

Problem id: N110. Constructor A. Started Tuesday 29 December 2026, 16:20 PT. (Log of all ideas, with the failed ones: `log_A.md`.)

**Status: PARTIAL.** The question of the source (is there a convex body in $\mathbb R^3$, not a ball, with $M_K\equiv c_1$, $P_K\equiv c_2$?) is not decided. Proved: the first local rigidity theorem in an infinite-dimensional neighbourhood of the ball.

## 0. Claims

**Notation.** $x\cdot y=\sum x_iy_i$ on $\mathbb C^3$ (bilinear), $|x|$ the Hermitian norm, $Q=\{z\in\mathbb C^3:z\cdot z=1\}$, and for $\rho>0$
$$Q_\rho=\{z\in Q:\ |\operatorname{Im}z|<\sinh\rho\},$$
a complex neighbourhood of $S^2=Q\cap\mathbb R^3$. A function on $S^2$ *is holomorphic on $Q_\rho$* if it is the restriction of a holomorphic function on $Q_\rho$. (If $\varphi=\sum\varphi_k$ is the expansion in spherical harmonics, $\varphi_k\in H_k$, this holds iff $\limsup\|\varphi_k\|_{L^2}^{1/k}\le e^{-\rho}$.) For $\varphi\in C^1(S^2)$ and $u\in S^2$ let
$C_u=S^2\cap u^\perp$, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$, and
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{2\pi}\Big(\int_{C_u}\partial_u\varphi\Big)^2 .$$
$M_K(u)$ is the largest area of a section of $K$ by a plane orthogonal to $u$, $P_K(u)$ the area of the projection of $K$ to $u^\perp$, $h_K$ the support function on $S^2$.

> **Theorem A** (Lemma V for functions with a large radius of analyticity). There is an absolute constant $\rho_0$ with the following property. If $\varphi$ is a real odd function on $S^2$ that is holomorphic on $Q_{\rho_0}$, and $V_\varphi$ is constant, then $\varphi$ is the restriction of a linear function.

No bound for $\varphi$ is assumed. Theorem A contains all spherical polynomials (the known case) and all restrictions of entire functions on $\mathbb C^3$.

> **Theorem B** (the ball is isolated). There are absolute constants $\rho_0<\infty$ and $\varepsilon_0>0$ with the following property. Let $K\subset\mathbb R^3$ be a convex body such that $M_K$ and $P_K$ are constant, and such that $h_K=1+f$ on $S^2$, where $f$ is holomorphic on $Q_{\rho_0}$ and $|f|\le\varepsilon_0$ there. Then $K$ is a ball.

> **Theorem C** (reduction for every radius). Let $\rho>0$. Suppose that every real odd function that is holomorphic on $Q_\rho$ and has constant $V_\varphi$ is linear. Then there is $\varepsilon(\rho)>0$ such that every convex body $K\subset\mathbb R^3$ with constant $M_K$, $P_K$ and $h_K=1+f$, $f$ holomorphic and $|f|\le\varepsilon(\rho)$ on $Q_\rho$, is a ball.

Theorem B follows from A and C. In Theorem C nothing is assumed about the frequencies of $f$: high frequencies are excluded by the equation itself. For comparison: before, local rigidity was known only for $h_K-1\in\bigoplus_{k\le L}H_k$, with $\varepsilon=\varepsilon_L$ depending on $L$. The neighbourhood
in Theorem B contains many bodies with constant $P_K$ that are not balls (densities $1+\varepsilon\omega$ of the surface area measure, $\omega$ an odd spherical polynomial), so both hypotheses are used.

*Not claimed:* anything about bodies near the ball that are only smooth; Lemma V for real-analytic functions with a small radius; the existence of a counterexample.

## 1. Preliminaries

Constants $C,c>0$ are absolute unless a dependence is indicated, and may change from line to line.

**1.1. The complex rotation group.** Let $G=SO(3,\mathbb C)=\{g:g^Tg=1,\det g=1\}$, let $e_1,e_2,e_3$ be the standard basis, $d(g)=\log\|g\|$ (operator norm for the Hermitian norm of $\mathbb C^3$), and for $z\in Q$ let $t(z)\ge0$ be defined by $|\operatorname{Im}z|=\sinh t(z)$. If $z=a+ib$ then $|a|^2-|b|^2=1$, $a\cdot b=0$, so
$|z|^2=\cosh2t(z)$, and $Q_\rho=\{t(z)<\rho\}$. For $t\ge0$ let $a_t\in G$,
$$a_te_1=\cosh t\,e_1-i\sinh t\,e_3,\qquad a_te_2=e_2,\qquad a_te_3=\cosh t\,e_3+i\sinh t\,e_1 .$$
(a) Every $g\in G$ is $g=k_1a_tk_2$ with $k_1,k_2\in SO(3)$ and $t=d(g)$ (polar decomposition: $(g^*g)^{1/2}=\exp(iX)$ with $X$ real antisymmetric; $a_t$ is Hermitian with the eigenvalues $e^t,1,e^{-t}$).
(b) $d(gh)\le d(g)+d(h)$.
(c) If $x\in S^2$ then $t(gx)\le d(g)$. Indeed for $y\in S^2$
$$a_ty=(\cosh t\,y_1+i\sinh t\,y_3,\;y_2,\;\cosh t\,y_3-i\sinh t\,y_1),\qquad |\operatorname{Im}a_ty|=\sinh t\,(y_1^2+y_3^2)^{1/2}. \tag{1.1}$$
(d) Every $z\in Q$ with $t(z)=t$ is $ka_te_1$ for some $k\in SO(3)$.
(e) If $L\in so(3)$ is the generator of the rotations with unit speed about an axis and $\zeta\in\mathbb C$, then $d(e^{\zeta L})=|\operatorname{Im}\zeta|$. By (b)--(d), $t(e^{\zeta L}z)\le t(z)+|\operatorname{Im}\zeta|$ for $z\in Q$.

**1.2. Growth.** For $f\not\equiv0$ holomorphic on $Q_\rho$ let $M_f(t)=\max\{|f(z)|:t(z)\le t\}$, $0\le t<\rho$. *$\log M_f$ is a convex nondecreasing function of $t$.* For orthonormal $a,b\in\mathbb R^3$ the curve $\gamma_{a,b}(\zeta)=\cos\zeta\,a+\sin\zeta\,b$ satisfies $t(\gamma_{a,b}(\zeta))=|\operatorname{Im}\zeta|$, and these curves cover $Q$.
The function $f\circ\gamma_{a,b}$ is $2\pi$-periodic and holomorphic in $|\operatorname{Im}\zeta|<\rho$; by Hadamard's three lines theorem $y\mapsto\log\sup_x|f(\gamma_{a,b}(x+iy))|$ is convex. The supremum over all $(a,b)$ is convex and even in $y$ (as $\gamma_{a,-b}(\zeta)=\gamma_{a,b}(-\zeta)$), hence nondecreasing for $y\ge0$.
The maximum of two such functions has the same property. We write $N_f(t)$ for the right derivative of $\log M_f$; it is finite and nondecreasing, and $\log M_f(t')-\log M_f(t)=\int_t^{t'}N_f$.

**1.3. Cauchy estimates.** For $L$ as in (e) let $(Lf)(z)=\frac d{d\zeta}\big|_0f(e^{\zeta L}z)$. By (e), $M_{Lf}(t)\le\delta^{-1}M_f(t+\delta)$ if $t+\delta<\rho$. On $S^2$, for the generators $L_1,L_2,L_3$ of the rotations about the axes, $\langle\nabla f,\nabla g\rangle=\sum(L_if)(L_ig)$ and $\Delta=\sum L_i^2$; the right-hand sides are defined on $Q_\rho$.

**1.4. Components.** *If $\varphi$ is holomorphic on $Q_\rho$, $t<\rho$, and $\varphi_k\in H_k$ is its component of degree $k$, then*
$$\sup_{S^2}|\varphi_k|\le(2k+1)^2e^{-kt}M_\varphi(t),\qquad\sup_{S^2}|\nabla\varphi_k|\le k(2k+1)^2e^{-kt}M_\varphi(t). \tag{1.2}$$
*Proof.* For $g\in SO(3)$ let $\nu_g=ge_1-ige_2$ and $c(g)=\frac1{2\pi}\int_0^{2\pi}\varphi(\cos\beta\,ge_1+\sin\beta\,ge_2)e^{-ik\beta}d\beta$. Shifting the contour to $\operatorname{Im}\beta=-t$ gives $|c(g)|\le e^{-kt}M_\varphi(t)$. Replace $\varphi$ by $\varphi_k=(2k+1)\int_{SO(3)}\chi_k(h)\varphi(h^{-1}\cdot)dh$ ($\chi_k$ the character,
$\|\chi_k\|_{L^1}\le\|\chi_k\|_{L^2}=1$); the corresponding coefficient $c_k(g)$ satisfies $|c_k(g)|\le(2k+1)e^{-kt}M_\varphi(t)$. Let $\Phi$ be the harmonic homogeneous polynomial with $\Phi|_{S^2}=\varphi_k$. Since $\cos\beta\,ge_1+\sin\beta\,ge_2=\frac12(e^{i\beta}\nu_g+e^{-i\beta}\overline{\nu_g})$, $c_k(g)=2^{-k}\Phi(\nu_g)$.
Finally
$$\Phi(x)=(2k+1)2^{-k}\int_{SO(3)}\Phi(\nu_g)(\overline{\nu_g}\cdot x)^kdg :$$
the right-hand side is an equivariant map $H_k\to H_k$, so a multiple of $\Phi$ (Schur), and the factor is found from $\Phi(x)=(\nu_1\cdot x)^k$ at $x=\overline{\nu_1}$, because $|\nu_1\cdot\nu_g|=1-\langle ge_3,e_3\rangle$ is uniformly distributed on $[0,2]$. For $x\in S^2$, $|\overline{\nu_g}\cdot x|\le1$. This gives the first estimate, and Bernstein's
inequality on great circles gives the second. $\square$

**1.5. The form $V$ in the complex domain.** Let $f$ be holomorphic on $Q_\rho$, $g\in G$, $d(g)<\rho$, $x_\alpha=\cos\alpha\,e_1+\sin\alpha\,e_2$. Put
$$F_{f,g}(\alpha)=\frac{d}{d\kappa}\Big|_{\kappa=0}f\big(g(\cos\kappa\,x_\alpha+\sin\kappa\,e_3)\big),\qquad\mathcal V_f(g)=\int_0^{2\pi}F_{f,g}^2d\alpha-\frac1{2\pi}\Big(\int_0^{2\pi}F_{f,g}d\alpha\Big)^2 .$$
This is well defined by (c), holomorphic in $g$, and for $g\in SO(3)$ it is $V_f(ge_3)$. As $\cos\kappa\,x_\alpha+\sin\kappa\,e_3=e^{\kappa L}x_\alpha$ for a generator $L$ of unit speed, Cauchy's estimate gives
$$|F_{f,g}(\alpha)|\le\delta^{-1}M_f(d(g)+\delta)\qquad(d(g)+\delta<\rho). \tag{1.3}$$
$SO(3)$ is a totally real submanifold of $G$ of maximal dimension and $\{d(g)<\rho\}$ is connected. So if $V_f\equiv c$ on $S^2$, then $\mathcal V_f\equiv c$ on $\{d(g)<\rho\}$. If $f$ is linear, $F_{f,g}$ does not depend on $\alpha$; so adding a linear function to $f$ does not change $\mathcal V_f$.

**Lemma 1 (good radii).** For every $\kappa_0\in(0,1]$ there is $N_2(\kappa_0)$ with the following property. Let $N:[T,T+\kappa_0)\to[0,\infty)$ be nondecreasing with $N(T)\ge N_2(\kappa_0)$. Then there is $t\in[T,T+\kappa_0/2]$ such that, with $N=N(t)$ and $K=(\log N)^2$, the interval $|t'-t|\le2K/N$ lies in $[T,T+\kappa_0)$ and
$|N(t')-N|\le K^{-2}N$ on it.

*Proof.* Let $\tau_0=T$, and as long as $\tau_j<T+\kappa_0/4$ put $N_j=N(\tau_j)$, $K_j=(\log N_j)^2$, $\tau_{j+1}=\tau_j+8K_j/N_j$. Suppose that $N_{j+1}>(1+\frac12K_j^{-2})N_j$ for all these $j$. For $i\ge0$ let $\ell_i=\log(2^{i+1}N(T))$. The number of $j$ with $2^iN(T)\le N_j<2^{i+1}N(T)$ is at most
$1+\log2/\log(1+\frac12\ell_i^{-4})\le4\ell_i^4$, and each of these steps has length at most $8\ell_i^2/(2^iN(T))$. So $\sum_j(\tau_{j+1}-\tau_j)\le32\sum_i\ell_i^6/(2^iN(T))<\kappa_0/8$ if $N_2(\kappa_0)$ is large. Hence the process never leaves $[T,T+\kappa_0/8]$ and is infinite, and
$N_{j+1}/N_j>1+\frac12(\log N(T+\kappa_0/8))^{-4}$ for all $j$, which contradicts $N_j\le N(T+\kappa_0/8)<\infty$. So there is a first $j$ with $N_{j+1}\le(1+\frac12K_j^{-2})N_j$. Let $t=\frac12(\tau_j+\tau_{j+1})$ and $N=N(t)$, $K=(\log N)^2$. As $N\ge N_j$ and $x\mapsto(\log x)^2/x$ decreases for $x\ge e^2$,
$2K/N\le2K_j/N_j$, so $|t'-t|\le2K/N$ implies $t'\in[\tau_j,\tau_{j+1}]$ and $|N(t')-N|\le\frac12K_j^{-2}N_j\le K^{-2}N$ (for $N_2$ large, $K\le\sqrt2K_j$). $\square$

**Lemma 2 (lower bound at a good radius).** For every $t_1>0$ there are $c_1>0$ and $N_3$, depending only on $t_1$, with the following property. Let $\varphi\not\equiv0$ be holomorphic on $Q_\rho$ with $\varphi(-z)=-\varphi(z)$. Let $t_1\le t<\rho$, $N=N_\varphi(t)\ge N_3$, $K=(\log N)^2$, $t+K/N<\rho$, and
$$|N_\varphi(t')-N|\le K^{-2}N\quad\text{for }|t'-t|\le K/N. \tag{1.4}$$
Then there is $g\in G$ with $d(g)=t$ and $|\mathcal V_\varphi(g)|\ge c_1N^{3/2}M_\varphi(t)^2$.

*Idea.* At a point $z_0$ where $|\varphi|$ is largest on $\{t(z)\le t\}$ the function $\varphi$ grows like $e^{N\cdot}$ in the direction in which $t(z)$ grows, and along the complex great circle that is tangent to $\{t(z)=t\}$ at $z_0$ it is like a Gaussian of width $N^{-1/2}$. So on this circle $\partial_u\varphi$ has the size $NM$ on an arc of length $N^{-1/2}$: $\int(\partial_u\varphi)^2$
has the size $N^{3/2}M^2$, but $(\int\partial_u\varphi)^2$ only the size $NM^2$.

*Proof of Lemma 2.* Suppose the lemma is false for some $t_1>0$. Then there are $\rho_n>t_n\ge t_1$ and odd $\varphi_n$, holomorphic on $Q_{\rho_n}$, with $N_n=N_{\varphi_n}(t_n)\to\infty$, with (1.4), and with $\sup_{d(g)=t_n}|\mathcal V_{\varphi_n}(g)|=o(N_n^{3/2}M_{\varphi_n}(t_n)^2)$. All this is invariant under
$\varphi\mapsto C\varphi\circ k$, $k\in SO(3)$. So by (d) in 1.1 we may assume $\varphi_n(a_{t_n}e_1)=M_{\varphi_n}(t_n)=1$. In the estimates we omit the index $n$ and write $\lambda=N^{-1/2}$, $K=(\log N)^2$; $C,c$ may depend on $t_1$. Passing to a subsequence, $\tanh t_n\to a\in[\tanh t_1,1]$.

*Step 1.* Let $L=\log M_\varphi$, $L(t)=0$. By (1.4)
$$L(t+\tau)\le N\tau+K^{-2}N|\tau|\ \ (|\tau|\le K/N),\qquad L(t-\beta)\le-\tfrac12\min(N\beta,K)\ \ (0\le\beta\le t). \tag{1.5}$$

*Step 2 (geometry).* For $w\in\mathbb C^3$ one computes
$$|a_tw|^2=\cosh2t\,(|w_1|^2+|w_3|^2)+|w_2|^2-2\sinh2t\,\operatorname{Im}(w_3\overline{w_1}). \tag{1.6}$$
(i) *If $y\in S^2$, $w\in Q$, $|w-y|\le2/N$, then $t(a_tw)\le t-c\,y_2^2+C/N$.* By (1.6), $|a_ty|^2=\cosh2t-(\cosh2t-1)y_2^2$, so with $c'=1-1/\cosh2t_1$ and $\|a_t\|=e^t\le\sqrt2(\cosh2t)^{1/2}$ we get $|a_tw|/(\cosh2t)^{1/2}\le1-\frac12c'y_2^2+C/N$ and $\log(|a_tw|^2/\cosh2t)\le-c'y_2^2+C/N$. Here $|a_tw|^2=\cosh2t(a_tw)$. The derivative of
$\frac12\log\cosh2\tau$ is $\tanh2\tau\le1$. If $t(a_tw)\le t$, then $t-t(a_tw)\ge\frac12c'y_2^2-C/N$. If $t(a_tw)>t$, then $t(a_tw)-t\le C/N$ and $c'y_2^2\le C/N$. In both cases (i) holds.
(ii) *Let $w(s,\zeta)=\cos\zeta(\cos s\,e_1+\sin s\,e_2)+\sin\zeta\,e_3$. There is $r_0(t_1)>0$ such that for $|s|\le r$, $|\zeta|\le r^2$, $r\le r_0$,*
$$t(a_tw(s,\zeta))=t-\operatorname{Im}\zeta+\tfrac12\big(\coth t\,(\operatorname{Im}s)^2-\tanh t\,(\operatorname{Re}s)^2\big)+O(r^4) .$$
Let $s=x+iy$. Up to $O(r^4)$: $|\cos s|^2=1+y^2-x^2$, $|\sin s|^2=x^2+y^2$, $|\cos\zeta|^2=1$, $|\sin\zeta|^2=0$, $\operatorname{Im}(\sin\zeta\,\overline{\cos\zeta\cos s})=\operatorname{Im}\zeta$. So by (1.6) $\cosh2t(a_tw)-\cosh2t=(\cosh2t+1)y^2-(\cosh2t-1)x^2-2\sinh2t\operatorname{Im}\zeta+O(r^4\cosh2t)$. This is $O(r^2\cosh2t)$; Taylor's formula
for $\cosh2\tau$ at $\tau=t$ and $\frac{\cosh2t+1}{2\sinh2t}=\frac12\coth t$, $\frac{\cosh2t-1}{2\sinh2t}=\frac12\tanh t$ give (ii).

*Step 3 (limit at the maximum).* Let $\Phi_n(\sigma,\omega)=\varphi_n(a_{t_n}w(\lambda\sigma,\lambda^2\omega))$. Fix $R$. For large $n$ this is defined and holomorphic for $|\sigma|\le R,|\omega|\le R^2$, and by (ii) and (1.5)
$$|\Phi_n(\sigma,\omega)|\le\exp\big(-\operatorname{Im}\omega+\tfrac12(\coth t_n(\operatorname{Im}\sigma)^2-\tanh t_n(\operatorname{Re}\sigma)^2)+o(1)\big),\qquad\Phi_n(0,0)=1 .$$
By Montel's theorem a subsequence converges, locally uniformly on $\mathbb C^2$, to an entire function $\Phi$ with the same bound (without $o(1)$, and with $a$ in place of $\tanh t_n$, $1/a$ in place of $\coth t_n$) and $\Phi(0,0)=1$. For fixed $\sigma$ the entire function $\omega\mapsto\Phi(\sigma,\omega)e^{-i\omega}$ is bounded, so constant. Hence
$$\Phi(\sigma,\omega)=e^{i\omega}G(\sigma),\qquad G\text{ entire},\quad G(0)=1,\quad|G(\sigma)|\le e^{-a\sigma^2/2}\ (\sigma\in\mathbb R). \tag{1.7}$$

*Step 4 (circles through the maximum).* Let $b\in[-1,1]$, $\epsilon=b\lambda$, let $k_b\in SO(3)$ be the rotation with $k_be_1=e_1$, $k_be_2=\cos\epsilon\,e_2+\sin\epsilon\,e_3$, $k_be_3=\cos\epsilon\,e_3-\sin\epsilon\,e_2$, and let $g_b=a_{t_n}k_b$. Then $d(g_b)=t_n$. Let $F_b=F_{\varphi_n,g_b}$.
(iii) *For every $R$, $\lambda^2F_b(\lambda\sigma)\to ie^{ib\sigma}G(\sigma)$ uniformly for $|\sigma|\le R$, $b\in[-1,1]$ (along the subsequence).* We have $k_b(\cos\kappa\,x_\alpha+\sin\kappa\,e_3)=w(s(\kappa),\zeta(\kappa))$ with $\sin\zeta=\cos\kappa\sin\alpha\sin\epsilon+\sin\kappa\cos\epsilon$ and
$\tan s=(\cos\kappa\sin\alpha\cos\epsilon-\sin\kappa\sin\epsilon)/(\cos\kappa\cos\alpha)$. For $\alpha=\lambda\sigma$ this gives at $\kappa=0$: $\zeta=\lambda^2b\sigma+O(\lambda^4)$, $s=\lambda\sigma+O(\lambda^3)$, $\zeta'=1+O(\lambda^2)$, $s'=O(\lambda)$. So
$F_b(\lambda\sigma)=\lambda^{-2}\zeta'\,\partial_\omega\Phi_n+\lambda^{-1}s'\,\partial_\sigma\Phi_n$ at a point that converges to $(\sigma,b\sigma)$, and (iii) follows from Step 3, since derivatives converge as well.
(iv) *$|F_b(\alpha)|\le CN\exp(-c\min(N\sin^2\alpha,K))$ for all real $\alpha$.* (Here $c\le t_1$, as we may.) By Cauchy's estimate on $|\kappa|=1/N$, $|F_b(\alpha)|\le N\max|\varphi_n(a_{t_n}w)|$ over points $w=k_b(\cos\kappa\,x_\alpha+\sin\kappa\,e_3)$, for which $|w-y|\le2/N$ with $y=k_bx_\alpha$, $y_2^2=\sin^2\alpha\cos^2\epsilon\ge\frac12\sin^2\alpha$. By (i),
$t(a_{t_n}w)\le t_n-c\sin^2\alpha+C/N$, and (iv) follows from (1.5).

*Step 5 (conclusion).* As $\varphi_n$ is odd, $F_b(\alpha+\pi)=F_b(\alpha)$. By (iii), (iv) and dominated convergence (note that $\int_{|\sigma|\le\pi/2\lambda}e^{-cK}d\sigma\le\pi N^{1/2}e^{-c(\log N)^2}\to0$), uniformly in $b\in[-1,1]$,
$$N^{-3/2}\int_0^{2\pi}F_b^2\,d\alpha=2\int_{|\sigma|\le\pi/(2\lambda)}(\lambda^2F_b(\lambda\sigma))^2d\sigma\longrightarrow-2\int_{\mathbb R}G(\sigma)^2e^{2ib\sigma}d\sigma,\qquad\Big|\int_0^{2\pi}F_bd\alpha\Big|\le CN^{1/2}.$$
Hence $N^{-3/2}\mathcal V_{\varphi_n}(g_b)\to-2\int_{\mathbb R}G^2e^{2ib\sigma}d\sigma$. By assumption the limit is $0$ for all $b\in[-1,1]$. By (1.7) the integral is an entire function of $b$, so it vanishes for all real $b$, and $G^2=0$ on $\mathbb R$. This contradicts $G(0)=1$. $\square$

*Remark.* If $t\to\infty$ then $a=1$ and (1.7) forces $G(\sigma)=e^{-\sigma^2/2}$, and $\mathcal V_\varphi(g)=-(2\sqrt\pi+o(1))N^{3/2}\varphi(z_0)^2$ for $g=ka_t$. For small $t$ other functions $G$ are possible, and one circle is not enough; this is why the family $g_b$ is used.

## 2. Proof of Theorem A

We use the theorem on polynomials ([BCS], Theorem 5.1; the sheet, Part~B(iii)): *if $p\ne0$ is an odd spherical polynomial without component of degree $1$, then $V_p$ is not constant.* A short proof with the notation of Section 1: let $m\ge3$ be the degree of $p$, $\Phi$ the harmonic homogeneous polynomial of its component of degree $m$,
$\nu=e_1-ie_3$, and $k\in SO(3)$ with $\Phi(k\nu)\ne0$ (it exists by the formula in 1.4). As $t\to\infty$, $a_tw=\frac{e^t}2(w_1+iw_3)\nu+O(1)$, so $F_{p,ka_t}(\alpha)=i m\cos^{m-1}\!\alpha\,(e^t/2)^m\Phi(k\nu)+O(e^{(m-1)t})$ and
$\mathcal V_p(ka_t)=-m^2(e^t/2)^{2m}\Phi(k\nu)^2\big[\int_0^{2\pi}\cos^{2m-2}-\frac1{2\pi}(\int_0^{2\pi}\cos^{m-1})^2\big]+O(e^{(2m-1)t})$. The bracket is positive by the Cauchy--Schwarz inequality; so $\mathcal V_p$ is unbounded and $V_p$ is not constant. So for every $m$, by compactness of the unit sphere of the finite-dimensional space $\mathcal O_m=\bigoplus_{3\le k\le m,\,k\text{ odd}}H_k$ and homogeneity,
$$\operatorname{osc}V_p:=\max_{S^2}V_p-\min_{S^2}V_p\ \ge\ \kappa_m\sup_{S^2}|p|^2\qquad(p\in\mathcal O_m),\qquad\kappa_m>0. \tag{2.1}$$

**Lemma 3.** For every $m\in\mathbb N$ there are $T_m\ge1$ and $C_m$ such that the following holds for $T\ge T_m$. Let $\varphi$ be real and odd on $S^2$, holomorphic on $Q_\rho$, $\rho>T$, without component of degree $1$, and $M_\varphi(T)\le e^{mT}M_\varphi(0)$. Then $\operatorname{osc}V_\varphi\ge\frac18\kappa_mM_\varphi(0)^2$.

*Proof.* Let $p=\sum_{k\le m}\varphi_k$, $r=\sum_{k>m}\varphi_k$. By (1.2) $\sup_{S^2}(|r|+|\nabla r|)\le\sum_{k>m}(1+k)(2k+1)^2e^{-(k-m)T}M_\varphi(0)\le C_me^{-T}M_\varphi(0)$. So $\sup_{S^2}|p|\ge\frac12M_\varphi(0)$ if $T$ is large, and $\operatorname{osc}V_p\ge\frac14\kappa_mM_\varphi(0)^2$ by (2.1).
Moreover $\sup|\nabla p|\le m\sup|p|\le2mM_\varphi(0)$, so $|V_\varphi-V_p|\le2\pi(2\sup|\nabla p|\sup|\nabla r|+\sup|\nabla r|^2)\le C_me^{-T}M_\varphi(0)^2$ (with another $C_m$). $\square$

**Proof of Theorem A.** Let $c_1,N_3$ be the constants of Lemma 2 for $t_1=1$, and $N_2(1)$ that of Lemma 1. Choose an integer $m\ge\max(N_2(1),N_3)$ with $m^{3/2}>2\pi/c_1$, let $T=T_m$ (Lemma 3) and $\rho_0=T+1$. These are absolute constants.

Let $\varphi$ be real, odd, holomorphic on $Q_{\rho_0}$, $V_\varphi\equiv c$. Subtract the component of degree $1$; this changes neither the hypotheses nor $V_\varphi$. Suppose $\varphi\not\equiv0$. If $N_\varphi(T)<m$, then $\log M_\varphi(T)\le\log M_\varphi(0)+mT$, and Lemma 3 shows that $V_\varphi$ is not constant. So $N_\varphi(T)\ge m$.
By Lemma 1 with $\kappa_0=1$ there is $t\in[T,T+\frac12]$ with (1.4) and $t+K/N<\rho_0$, where $N=N_\varphi(t)\ge m$. By Lemma 2 there is $g$ with $d(g)=t$ and $|\mathcal V_\varphi(g)|\ge c_1N^{3/2}M_\varphi(t)^2$. By 1.5, $\mathcal V_\varphi(g)=c$. On the other hand (1.3) with $g=1$, $\delta=1$ gives
$0\le c=V_\varphi(e_3)\le2\pi M_\varphi(1)^2\le2\pi M_\varphi(t)^2$. Hence $m^{3/2}\le N^{3/2}\le2\pi/c_1$, a contradiction. $\square$

## 3. The exact equation in the complex domain

Let $K\subset\mathbb R^3$ be a convex body with $h_K=1+f$ on $S^2$, $f$ holomorphic on $Q_\rho$. Write $f=f_o+f_e$ with $f_o$ odd and $f_e$ even under $z\mapsto-z$.

**Lemma 4 (even part).** Suppose $P_K\equiv\pi$. If $t\ge0$, $0<\delta\le1$ and $t+4\delta<\rho$, then $M_{f_e}(t)\le C\delta^{-4}M_f(t+4\delta)^2$.

*Proof.* For $u\in S^2$ let $R\psi(u)=\int_{C_u}\psi$. The projection $K|u^\perp$ has the support function $h_K|_{C_u}$, so
$$P_K=\pi+Rf+\tfrac12R(f^2)-\tfrac12\int_{C_u}(\partial_\tau f)^2 ,$$
$\partial_\tau$ the derivative along $C_u$. Here $\int_{C_u}(\partial_\tau f)^2=R(|\nabla f|^2)-\int_{C_u}(\partial_uf)^2$, and by the tensor form of Funk's formula ([BCS], Lemma 7.1) $\int_{C_u}(\partial_uf)^2=R(\Delta+2)^{-1}D_e$, where $D_e$ is the even part of
$$D=(\Delta f)^2+\langle\nabla f,\nabla\Delta f\rangle+\tfrac12\Delta|\nabla f|^2+|\nabla f|^2 .$$
($\Delta+2$ is invertible on even functions, and $R$ kills odd functions.) As $R$ is injective on even functions, $P_K\equiv\pi$ gives
$$f_e=-\tfrac12(f^2)_e+\tfrac12(|\nabla f|^2)_e-\tfrac12(\Delta+2)^{-1}D_e\qquad\text{on }S^2. \tag{3.1}$$
All terms extend holomorphically: by 1.3, $|\nabla f|^2$ and $D$ are sums of products of two derivatives $L_{i_1}\cdots L_{i_k}f$ of total order at most $4$, each of order at most $3$, so they are bounded on $\{t(z)\le t\}$ by $C\delta^{-4}M_f(t+4\delta)^2$. It remains to see that
$(\Delta+2)^{-1}$ on even functions is bounded for the norm $M_\cdot(t)$, with an absolute constant. Let $\psi$ be even, $\psi_0$ its mean value. Then $(\Delta+2)^{-1}\psi=\frac12\psi_0-\int_0^\infty e^{2s}e^{s\Delta}(\psi-\psi_0)ds$, and $e^{s\Delta}\psi=\int_{SO(3)}\psi(k^{-1}\cdot)p_s(k)dk$ with the heat kernel
$p_s\ge0$, $\int p_s=1$. As $t(k^{-1}z)=t(z)$, the operator $e^{s\Delta}$ is a contraction for $M_\cdot(t)$. For $s\ge1$, on even functions of mean value $0$ one can replace $p_s$ by $\sum_{k\ge2\text{ even}}(2k+1)e^{-sk(k+1)}\chi_k$, which is $O(e^{-6s})$. So the integral converges and is bounded by $CM_\psi(t)$. $\square$

**The section function.** For $g\in G$, $\alpha,\lambda\in\mathbb C$, $|\lambda|<1$, let
$$H_g(\alpha,\lambda)=\sqrt{1+\lambda^2}\,\Big(1+f\Big(g\,\frac{x_\alpha+\lambda e_3}{\sqrt{1+\lambda^2}}\Big)\Big)=\sqrt{1+\lambda^2}+G_g(\alpha,\lambda).$$
As $(x_\alpha+\lambda e_3)/\sqrt{1+\lambda^2}=\cos\kappa\,x_\alpha+\sin\kappa\,e_3$ with $\kappa=\arctan\lambda$, this is defined if $d(g)+|\operatorname{Im}\alpha|+|\operatorname{Im}\arctan\lambda|<\rho$. For $g\in SO(3)$ and real $\alpha,\lambda$, $H_g(\alpha,\lambda)=h_K(gx_\alpha+\lambda ge_3)$, where $h_K$ is extended to $\mathbb R^3$ as a $1$-homogeneous function. Let
$$\mathcal P(g)=\frac12\int_0^{2\pi}\big(H_g(\alpha,0)^2-(\partial_\alpha H_g(\alpha,0))^2\big)d\alpha ,\qquad\text{so}\quad\mathcal P(g)=P_K(ge_3)\ \text{ for }g\in SO(3).$$

**Lemma 5.** There are absolute constants $c_2\in(0,1)$ and $C$ with the following properties. Let $0<\delta\le1$, $g_0\in G$, $d(g_0)+4\delta<\rho$, $\Lambda=M_f(d(g_0)+4\delta)\le c_2\delta^2$, and $d(g)<d(g_0)+\delta$.
(a) For $\alpha\in\mathbb R$, $|s|\le\delta/64$ the equation $\partial_\lambda H_g(\alpha,\lambda)=s$ has exactly one solution $\lambda=\lambda_g(\alpha,s)$ with $|\lambda|\le\delta/8$. It is holomorphic in $(g,s)$. Let $h_{g,s}(\alpha)=H_g(\alpha,\lambda)-\lambda s$ at $\lambda=\lambda_g(\alpha,s)$, and $\mathcal A(g,s)=\frac12\int_0^{2\pi}(h_{g,s}^2-(\partial_\alpha h_{g,s})^2)d\alpha$.
(b) $\partial_s\mathcal A(g,\cdot)$ has exactly one zero $s_*(g)$ in $|s|\le\delta/128$. It is holomorphic in $g$.
(c) $\big|\mathcal P(g)-\mathcal A(g,s_*(g))-\frac12\mathcal V_f(g)\big|\le C\delta^{-4}\Lambda^3$.
(d) If $g\in SO(3)$, then $\mathcal A(g,s_*(g))=M_K(ge_3)$.

*Proof.* For $|\operatorname{Im}\alpha|\le\delta$, $|\lambda|\le\delta/2$ we have $|G_g|\le2\Lambda$; so $|\partial_\alpha^i\partial_\lambda^jG_g|\le C\delta^{-i-j}\Lambda$ for $\alpha\in\mathbb R$, $|\lambda|\le\delta/4$, $i+j\le3$. (a) The equation is $\lambda=s-\partial_\lambda G_g-(\lambda(1+\lambda^2)^{-1/2}-\lambda)$. For $|\lambda|\le\delta/8$ and
$|s|\le\delta/64$ the right-hand side is bounded by $\frac\delta{64}+C\delta^{-1}\Lambda+|\lambda|^3\le\delta/8$ and its $\lambda$-derivative by $C\delta^{-2}\Lambda+2|\lambda|^2\le\frac12$, if $c_2$ is small. So it is a contraction. Moreover
$$|\lambda_g(\alpha,s)|\le2|s|+C\delta^{-1}\Lambda . \tag{3.2}$$
(b) Since $\partial_\lambda H_g=s$ at $\lambda_g$, $\partial_\alpha h_{g,s}=\partial_\alpha G_g(\alpha,\lambda_g)=O(\delta^{-1}\Lambda)$. For $f=0$ one has $h=\sqrt{1-s^2}$; in general $h_{g,s}=\sqrt{1-s^2}+O(\Lambda)$. So $\mathcal A(g,s)=\pi(1-s^2)+O(\Lambda+\delta^{-2}\Lambda^2)=\pi(1-s^2)+O(\Lambda)$ for $|s|\le\delta/64$, hence
$\partial_s\mathcal A=-2\pi s+O(\delta^{-1}\Lambda)$ for $|s|\le\delta/128$. If $c_2$ is small, Rouch\'e's theorem gives (b), and $|s_*(g)|\le C\delta^{-1}\Lambda$.
(c) Let $F_0(\alpha)=f(gx_\alpha)$ and $F(\alpha)=\partial_\lambda G_g(\alpha,0)=F_{f,g}(\alpha)$, $\bar F$ the mean of $F$; $|F|\le C\delta^{-1}\Lambda$. Choose $s_0=C'\delta^{-1}\Lambda$ with $s_0\ge2|s_*|$, $s_0\ge2|\bar F|$, and let $|s|\le s_0$. By (3.2) $\lambda=\lambda_g(\alpha,s)=O(\delta^{-1}\Lambda)$. By Taylor's formula
$G_g=F_0+F\lambda+O(\delta^{-4}\Lambda^3)$, and the equation for $\lambda$ gives $\lambda=s-F+O(\delta^{-3}\Lambda^2)$. Since $\Lambda\le\delta^2$,
$$h_{g,s}=1+F_0+\tfrac12\lambda^2-\lambda(s-F)+O(\delta^{-4}\Lambda^3)=1+F_0-\tfrac12(s-F)^2+O(\delta^{-4}\Lambda^3),\qquad\partial_\alpha h_{g,s}=F_0'+O(\delta^{-3}\Lambda^2).$$
As $F_0=O(\Lambda)$ and $F_0'=O(\delta^{-1}\Lambda)$, it follows that $\mathcal A(g,s)=\mathcal P(g)-\frac12\int_0^{2\pi}(s-F)^2d\alpha+\mathcal R(s)$ with $|\mathcal R|\le C\delta^{-4}\Lambda^3$ for $|s|\le s_0$. By Cauchy's estimate $|\mathcal R'(s_*)|\le C\delta^{-3}\Lambda^2$, so $0=\partial_s\mathcal A(g,s_*)$ gives
$|s_*-\bar F|\le C\delta^{-3}\Lambda^2$, and $\frac12\int(s_*-F)^2=\frac12\int(F-\bar F)^2+\pi(s_*-\bar F)^2=\frac12\mathcal V_f(g)+O(\delta^{-4}\Lambda^3)$.
(d) Let $g\in SO(3)$, $u=ge_3$, $s$ real. Then $\lambda\mapsto H_g(\alpha,\lambda)-\lambda s$ is convex on $\mathbb R$, and $\lambda_g(\alpha,s)$ is real, so $h_{g,s}(\alpha)=\min_\lambda(h_K(gx_\alpha+\lambda u)-\lambda s)$. This is the support function of the section $K\cap\{\langle x,u\rangle=s\}$ (translated by $-su$) in the direction $gx_\alpha$, so
$\mathcal A(g,s)$ is the area of the section. By Brunn's theorem its square root is concave in $s$ where it is positive, so the critical point $s_*(g)$, which is real, is the maximum. $\square$

**Corollary 6.** Let $M_K\equiv c_1$, $P_K\equiv c_2$, let $0<\delta_1\le1$, $5\delta_1<\rho$, and suppose $|f|\le c_2'\delta_1^2$ on $Q_\rho$, where $c_2'$ denotes the constant $c_2$ of Lemma 5. If $0<\delta\le\delta_1$, $g\in G$, $d(g)<\rho-4\delta_1$ and $\Lambda=M_f(d(g)+4\delta)\le c_2'\delta^2$, then
$$\big|(c_2-c_1)-\tfrac12\mathcal V_f(g)\big|\le C\delta^{-4}\Lambda^3. \tag{3.3}$$
*Proof.* Lemma 5 applies with $\delta=\delta_1$ to every $g$ in the connected open set $\mathcal U=\{d(g)<\rho-4\delta_1\}$. The functions $\mathcal P$ and $g\mapsto\mathcal A(g,s_*(g))$ are holomorphic on $\mathcal U$ and equal to the constants $c_2$, $c_1$ on the totally real submanifold $SO(3)$ of maximal dimension, so they are constant on $\mathcal U$. For $\delta<\delta_1$ the
solution $\lambda_g(\alpha,s)$ and the zero $s_*(g)$ of Lemma 5 for $\delta$ are, by uniqueness, those for $\delta_1$. Now (3.3) is Lemma 5(c). $\square$

## 4. Proof of Theorem C

Let $\rho>0$ be such that every real odd function which is holomorphic on $Q_\rho$ and has constant $V_\varphi$ is linear. Suppose that there is no $\varepsilon(\rho)$ as in the theorem. Then there are convex bodies $K_n$, not balls, with constant $M_{K_n},P_{K_n}$ and $h_{K_n}=1+f_n$, $f_n$ holomorphic on $Q_\rho$ and $\sup_{Q_\rho}|f_n|\to0$.

*Normalization.* Translating $K_n$ by the vector that gives the component of $f_n$ of degree $1$ and dilating, we may assume that this component is $0$ and that $P_{K_n}\equiv\pi$: by (1.2) the vectors tend to $0$, linear functions are bounded on $Q_\rho$, and the dilation factors tend to $1$. So still $\varepsilon_n:=\sup_{Q_\rho}|f_n|\to0$, and $f_n\not\equiv0$. Let $c_n=\pi-M_{K_n}\ge0$, let
$f_n=o_n+e_n$ be the decomposition into the odd and the even part, $m_n(t)=\max(M_{o_n}(t),M_{e_n}(t))$, and $N_n$ the right derivative of $\log m_n$ (see 1.2). $M_{f_n}\le2m_n\le2\varepsilon_n$.

**Claim 1.** *$\sup_nN_n(t_2)<\infty$ for every $t_2\in(0,\rho)$* (after omission of finitely many $n$).
Suppose that $N_n(t_2)\to\infty$ along a subsequence. Let $\kappa_0=\frac14\min(\rho-t_2,1)$. By Lemma 1 there are, for large $n$, $t_n\in[t_2,t_2+\kappa_0/2]$ such that with $N=N_n(t_n)\ge N_n(t_2)$, $K=(\log N)^2$, $m=m_n(t_n)$
$$|N_n(t')-N|\le K^{-2}N\ \text{ for }|t'-t_n|\le2K/N,\quad\text{so}\quad m_n(t'')\le e^{2N|t''-t'|}m_n(t')\le e^{8K}m \tag{4.1}$$
for $t',t''$ in this interval. Since $\log m_n(t_n+\kappa_0)\ge\log m+\kappa_0N$, we have $m\le\varepsilon_ne^{-\kappa_0N}$. So $N^be^{8K}m\to0$ for every $b$. By Lemma 4 with $\delta=1/N$, for $|t'-t_n|\le\frac32K/N$,
$$M_{e_n}(t')\le CN^4m_n(t'+4/N)^2\le CN^4m_n(t')^2\le\tfrac12m_n(t'). \tag{4.2}$$
Hence $m_n=M_{o_n}$ on this interval, $N_{o_n}=N_n$ in its interior, and $o_n$ satisfies the hypotheses of Lemma 2 (with $t_1=t_2$) at $t_n$. So there is $g_n$ with $d(g_n)=t_n$ and $|\mathcal V_{o_n}(g_n)|\ge c_1N^{3/2}m^2$, where $c_1=c_1(t_2)>0$. By (1.3) with $\delta=1/N$, (4.1) and (4.2),
$|F_{o_n,g_n}|\le CNm$, $|F_{e_n,g_n}|\le CN^5m^2$, so $|\mathcal V_{f_n}(g_n)-\mathcal V_{o_n}(g_n)|\le CN^6m^3$. Now apply Corollary 6 with $\delta_1=\frac12\kappa_0$, $g=g_n$, $\delta=1/N$ (then $d(g_n)\le\rho-3\kappa_0$, $\Lambda=M_{f_n}(t_n+4/N)\le Cm\le c_2'N^{-2}$): $|c_n-\frac12\mathcal V_{f_n}(g_n)|\le CN^4m^3$. Together
$$c_n\ge\tfrac12c_1N^{3/2}m^2-CN^6m^3\ge\tfrac14c_1N^{3/2}m^2$$
for large $n$. On the other hand let $\delta_2=\frac14\min(t_2,\delta_1)$. Corollary 6 with $g=1$, $\delta=\delta_2$ and (1.3) give $c_n\le CM_{f_n}(\delta_2)^2\delta_2^{-2}+C\delta_2^{-4}M_{f_n}(4\delta_2)^3\le C(t_2,\rho)m_n(t_2)^2\le C(t_2,\rho)m^2$. So $N^{3/2}\le C(t_2,\rho)$, a contradiction for large $n$.

**Claim 2 (limit).** Let $p_n=m_n(0)$. It is positive because $f_n\not\equiv0$. By Claim 1, for every $t_2<\rho$, $m_n(t_2)\le p_ne^{Bt_2}$ with $B=\sup_nN_n(t_2)$. So the functions $f_n/p_n$ are locally bounded on $Q_\rho$, and a subsequence converges locally uniformly to a holomorphic function $\varphi$, real on $S^2$. By Lemma 4 with $t=0$ and a fixed $\delta$,
$M_{e_n}(0)\le C_\rho p_n^2$. As $p_n\to0$, $\varphi$ is odd and $\sup_{S^2}|\varphi|=1$. It has no component of degree $1$. By Corollary 6 for $g\in SO(3)$ with a fixed $\delta$, $|c_n-\frac12V_{f_n}|\le C_\rho p_n^3$ on $S^2$. Dividing by $p_n^2$ we see that $V_\varphi=\lim2c_n/p_n^2$ is constant. By the hypothesis on $\rho$, $\varphi$ is linear, so
$\varphi=0$. This contradicts $\sup_{S^2}|\varphi|=1$ and proves Theorem C. $\square$

**Proof of Theorem B.** Let $\rho_0$ be the constant of Theorem A. The hypothesis of Theorem C holds for $\rho=\rho_0$. Take $\varepsilon_0=\varepsilon(\rho_0)$. $\square$

## 5. Consequences

**Proposition 7 (a priori estimate).** Let $0<t_2<\rho$. There is $B=B(t_2,\rho)$ such that every real odd $\varphi\not\equiv0$ that is holomorphic on $Q_\rho$ and has constant $V_\varphi\equiv c$ satisfies $N_\varphi(t_2)\le B$, so $M_\varphi(t_2)\le e^{Bt_2}\sup_{S^2}|\varphi|$. Consequently the set of these $\varphi$ with $\sup_{S^2}|\varphi|=1$ is compact for locally uniform convergence on $Q_\rho$.
*Proof.* Let $\kappa_0=\min(1,\rho-t_2)$, and suppose $N_\varphi(t_2)$ is so large that Lemma 1 applies on $[t_2,t_2+\kappa_0)$ and gives $t$ with $N=N_\varphi(t)\ge N_\varphi(t_2)\ge N_3(t_2)$. By Lemma 2 $c\ge c_1N^{3/2}M_\varphi(t)^2$, and by (1.3) with $\delta=\min(1,t_2)$ $c\le2\pi\delta^{-2}M_\varphi(t_2)^2$. So $N$ is bounded.
Compactness follows from Montel's theorem. $\square$

**Corollary 8 (families through the ball).** Let $K_\varepsilon$, $0<\varepsilon<\varepsilon_1$, be convex bodies with constant $M_{K_\varepsilon}$ and $P_{K_\varepsilon}$ such that $(h_{K_\varepsilon}-1)/\varepsilon\to\varphi$ in $C^3(S^2)$. If $\varphi$ is holomorphic on $Q_{\rho_0}$, then $\varphi$ is the sum of a constant and a linear function.
*Proof.* By the second-order formula of the sheet (Part~B(ii)) the even part of $\varphi$ is constant and $V$ is constant for its odd part. Apply Theorem A. $\square$

This was known if $\varphi$ is a spherical polynomial (Part~B(iii)).

**Remark 9 (where the hypotheses enter).** Constant $P_K$ is used in Lemma 4 (the even part of $f$ is quadratic in $f$) and in Corollary 6; constant $M_K$ in Corollary 6. The largest section enters only through the term $-\frac1{2\pi}(\int\partial_uf)^2$ of $V_f$, which is smaller by the factor $N^{-1/2}$ than the term $\int(\partial_uf)^2$ at the maximum on the boundary of a tube.
In the real domain the two terms have the same order at every point where $\partial_uf$ equals its mean, and this is the reason why the method of (A4) (maximum principle) does not apply to the maximal sections. In the complex domain the obstacle disappears.

## 6. The smooth category is different: high-frequency patterns

In Theorem C high frequencies are excluded by the equation, because the functions are holomorphic on a fixed neighbourhood. For smooth functions this is not so, at least not by a local argument. Suppose $\varphi=\varphi_0+\lambda^{-1}g(\lambda\,\cdot)$ near a point $\theta$, $\lambda\to\infty$. Put $m(u)=\frac1{2\pi}\int_{C_u}\partial_u\varphi_0-\partial_u\varphi_0(\theta)$ for
$u\perp\theta$, an odd function on the unit circle of the tangent plane. If $V_\varphi$ is constant up to $o(\lambda^{-1/2})$ near the directions $u\perp\theta$, then (stationary phase) the mean value of $(\partial_ug-m(u))^2$ over a line orthogonal to $u$ does not depend on the line, for every $u$. If $g$ depends on one variable only, this gives $(g'-m)^2=\mathrm{const}$, and a
$C^1$ function $g$ must be linear. In two variables there are other solutions.

**Proposition 10.** There are a bounded odd function $m$ on the unit circle of $\mathbb R^2$ and a real-analytic $g:\mathbb R^2\to\mathbb R$, not affine, such that $\nabla g$ is almost periodic with mean value $0$, all derivatives of $g$ of order $\ge1$ are bounded, and for every unit vector $u$ the mean value of $(\partial_ug-m(u))^2$ over the line $\{\langle y,u\rangle=z\}$ exists and does not depend on $z$.
For $m(u)=\langle p,u\rangle$ there is no such $g$.

*Proof of the last statement.* Let $\tilde g=g-\langle p,y\rangle$ and $T=\nabla\tilde g\otimes\nabla\tilde g$. The condition says that $\hat T(\xi)(\xi,\xi)=0$ for all frequencies $\xi\ne0$, i.e. $\operatorname{div}\operatorname{div}T=0$, i.e. $2\langle\nabla\tilde g,\nabla\Delta g\rangle+(\Delta g)^2+|\nabla^2g|^2=0$. Translate $g$ so that $|\Delta g|$ almost attains its supremum at $0$, and pass to a limit
of translates, for which the supremum is attained: there $\nabla\Delta g=0$, so $\Delta g=0$. Hence $\Delta g\equiv0$, then $\nabla^2g\equiv0$.

*Proof of existence.* Let $n\ge n_0$, $\Lambda=\{\nu\in\mathbb Z^n:\sum\nu_i=0\}$ with the basis vectors $\epsilon_i$ of $\mathbb Z^n$, $a_i=(x_i,\eta y_i)\in\mathbb R^2$, $x_1>\dots>x_n$, and $\xi(\nu)=\sum\nu_ia_i$. For almost all choices: (G) $\xi(\nu)\ne0$ for $\nu\ne0$, and $\xi(\nu)$ is parallel to $a_i-a_j$ only if $\nu\in\mathbb Z(\epsilon_i-\epsilon_j)$.
Let $u_\nu=\xi(\nu)/|\xi(\nu)|$. We look for $\nabla g=-\sum_{\nu\ne0}q_\nu u_\nu e^{i\langle\xi(\nu),y\rangle}$ with $q$ real and odd; this is the gradient of a real function. The condition on $g$ is
$$B(q,q)_\nu+2m(u_\nu)q_\nu=0\quad(\nu\ne0),\qquad B(q,q')_\nu=\sum_{\mu+\mu'=\nu}\langle u_\mu,u_\nu\rangle\langle u_{\mu'},u_\nu\rangle q_\mu q'_{\mu'} . \tag{6.1}$$
Let $\nu_{ij}=\epsilon_i-\epsilon_j$ and $A=\bigcup_{i<j}\mathbb Z\nu_{ij}\setminus0$. Fix $q_{\nu_{ij}}=1$ for $i<j$, and let $r$ be the rest of $q$. Let $m_{ij}=m(u_{\nu_{ij}}):=-\frac12B(q,q)_{\nu_{ij}}$ for $i<j$, and $m(u_\nu)=\pm M$ for $\nu\notin A$ (one sign on each half of a line). By (G) this is consistent, and (6.1) is the fixed point equation
$$r_{k\nu_{ij}}=-\operatorname{sgn}(k)\frac{B(q,q)_{k\nu_{ij}}}{2m_{ij}}\ (|k|\ge2),\qquad r_\nu=\mp\frac{B(q,q)_\nu}{2M}\ (\nu\notin A). \tag{6.2}$$
Norm: $\|r\|=\max\big(n\sup_{i<j}\sum_{|k|\ge2}|r_{k\nu_{ij}}|e^{\sigma|k|},\,M^{1/2}\sum_{\nu\notin A}|r_\nu|e^{\sigma|\nu|}\big)$, $|\nu|=\frac12\sum|\nu_i|$, $\sigma=\frac1{100}$. We consider $\|r\|\le2$; $O(\cdot)$ is uniform in $n$ and $M$.

*Main point: the wave $\nu_{ij}$ is the sum of the two waves $\nu_{ik},\nu_{kj}$ for each of the $n-2$ indices $k$, and all these interactions have the same sign.* Indeed $\langle u_{\nu_{ik}},u_{\nu_{ij}}\rangle=\operatorname{sgn}(x_i-x_k)+O(\eta^2)$ for $i<j$, and $q_{\nu_{ik}}=\operatorname{sgn}(x_i-x_k)$. In $\Lambda$ there is no other representation of $\nu_{ij}$ as a sum of two vectors
$\pm\nu_{ab}$, and the only representations by elements of $A$ that contain one with $|k|\ge2$ are $\nu_{ij}=k\nu_{ij}+(1-k)\nu_{ij}$. So
$$m_{ij}=-(n-2)(1+O(\eta^2))+O(\tfrac1n)+O(n^2M^{-1/2}),\qquad|m_{ij}|\ge n-3 \tag{6.3}$$
for $n\ge n_0$, $\eta\le\eta(n)$, $M\ge M(n)$. For $k\ge2$ the representations $k\nu_{ij}=\mu+\mu'$ with $\mu,\mu'\in A$ are $l\nu_{ij}+(k-l)\nu_{ij}$ and $k\nu_{ia}+k\nu_{aj}$, $a\ne i,j$. Hence
$$\sum_{k\ge2}e^{\sigma k}|B(q,q)_{k\nu_{ij}}|\le e^{2\sigma}+O(\tfrac1n)+2(n-2)\big(\tfrac{\|r\|}n\big)^2+O(n^2M^{-1/2})=e^{2\sigma}+O(\tfrac1n)$$
(the first term is $q_{\nu_{ij}}^2$ at $k=2$). With (6.3) and the same sum over $k\le-2$, the first component of the norm of the right-hand side of (6.2) is at most $n\,(e^{2\sigma}+O(\frac1n))/(n-3)<2$. The second component is at most $M^{1/2}\cdot O(n^4)/M<2$ for $M\ge M(n)$. In the same way the map is Lipschitz with a constant
$O(1/n)+O(n^4M^{-1/2})<\frac12$. So (6.2) has a solution with $\|r\|\le2$, and $|q_\nu|\le C_ne^{-\sigma|\nu|}$. As $|\xi(\nu)|\le C_n|\nu|$, $\nabla g$ extends holomorphically to a strip, and all its derivatives are bounded. For $u$ not parallel to any $\xi(\nu)$, $\nu\neq0$, the mean over lines orthogonal to $u$ is the mean over $\mathbb R^2$. $\square$

## 7. What this gives for the question, and what is missing

1. The question asks for a non-spherical body with $M_K\equiv c_1$, $P_K\equiv c_2$, "even in a small neighborhood of the unit ball" (survey of 2023). Theorem B answers the local question negatively for one natural small neighbourhood: the $\varepsilon_0$-ball around $1$ in the Banach space of bounded holomorphic functions on $Q_{\rho_0}$. The answer is not known for
$C^m$-neighbourhoods, nor for $Q_\rho$ with small $\rho$.
2. By Theorem C the local question for real-analytic bodies (any fixed $\rho$) is reduced to the second-order equation: *Lemma V for real-analytic functions*. High frequencies are no longer an obstacle there. What is missing is the exclusion of odd $\varphi$ with $V_\varphi=c$ whose maximal tube $Q_\rho$ has $0<\rho<\rho_0$. By Proposition 7 these form, up to scaling and for each lower
bound of the radius, a compact set. (The proof of Lemma 1 gives $N_\varphi(t)\le C_\rho(\rho-t)^{-1}\log^6\frac1{\rho-t}$, so $\log M_\varphi(t)=O(\log^7\frac1{\rho-t})$ as $t\to\rho$.) Heuristically, $\varphi$ is singular only at points of $\partial Q_\rho$ that lie on the complex characteristic set $\{\partial_u\varphi=\text{mean}\}$ (log, item 17).
3. For smooth functions Proposition 10 shows that no local argument at small scales can exclude high frequencies. Numerically (log, item 14) the infimum of $\|V_\varphi-\overline{V_\varphi}\|_{H^s}/\|\nabla\varphi\|^2$ is $0$ for $s=1$ and seems to be positive for $s=2$ among functions of moderate complexity.

## 8. Claim ledger

- Theorem A, Theorem B, Theorem C, Proposition 7, Corollary 8, Proposition 10, Lemmas 1--5: [proved] here. Used from the verified target [BCS] (`targets/bonnesen-constant-sections/`): Lemma 7.1 (tensor form of Funk's formula; it is also on the sheet, proof of (A4)). The theorem on polynomials (Theorem 5.1 there) is proved again in Section 2. Corollary 8 uses the second-order formula (Part~B(ii) of the
sheet).
- $\rho_0,\varepsilon_0$ are not computed; the proofs use two compactness arguments (Lemma 2 and (2.1)).
- Numerical statements are only in the log.

## 9. Literature

Read: the sheet and its bibliography; [BCS]; `targets/bonnesen-constant-2/NOTE.md`; the survey of Alfonseca, Nazarov, Ryabogin and Yaskin (2023), Section 7, Problem 1; Nazarov--Ryabogin--Zvavitch, arXiv:1112.3976 and arXiv:1201.0393 (introductions). Web search on 29 December 2026 ("constant maximal sections and constant projections", "inner section function and brightness function
constant"): no result on the question or on local rigidity. The method (asymptotics of a holomorphic function near a point where its modulus is maximal on the boundary of a growing domain, exceptional sets of radii) is that of Wiman and Valiron for entire functions; the domains $Q_t$ are the Grauert tubes of the round sphere. Its use for equations of integral geometry is new as far as we can tell.
Verdict: Theorems A, B, C NEW AS FAR AS WE CAN TELL.

## 10. Steps that an auditor should attack

(1) Lemma 2, Step 4(iv) and Step 5: the domination, in particular the part of the circle where $N\sin^2\alpha>K$, and the choice $K=(\log N)^2$. (2) Lemma 2, Step 3: the limit $\Phi=e^{i\omega}G(\sigma)$, and that for $t\to\infty$ nothing degenerates. (3) Lemma 1: the counting of steps. (4) Lemma 4: boundedness of $(\Delta+2)^{-1}$ on even functions for the sup norm on tubes.
(5) Lemma 5(c): the exponents of $\delta$; Corollary 6: the use of (c) with $\delta=1/N$ at a point $g$ with $d(g)=t_n$, and the identification of $s_*$ for different $\delta$. (6) Theorem C, Claim 1: the inequality $m\le\varepsilon_ne^{-\kappa_0N}$, which makes all powers of $N$ harmless, and (4.2). (7) Theorem A: the order of the choices $m$, $T=T_m$, $\rho_0=T+1$.

## 11. Proposed text for the sheet N110 (after the audit)

```latex
\item[(vii)] \emph{Local rigidity for real-analytic bodies} ($d=3$). For $\rho>0$ let $Q_\rho=\{z\in\C^3:z_1^2+z_2^2+z_3^2=1,\ |\operatorname{Im}z|<\sinh\rho\}$, a complex neighbourhood of $S^2$. There are absolute constants
$\rho_0,\varepsilon_0>0$ such that a convex body $K\subset\R^3$ with constant $M_K$ and constant $P_K$ is a ball if $h_K=1+f$, where $f$ extends to a holomorphic function on $Q_{\rho_0}$ with $|f|\le\varepsilon_0$. So the ball is an isolated solution in an infinite-dimensional space of bodies; in (iii) the degree of $f$ was
bounded. The corresponding case of Lemma~V holds without any bound: an odd function $\varphi$ that is holomorphic on $Q_{\rho_0}$ (for example the restriction of an entire function on $\C^3$) and for which $V_\varphi$ is constant is linear. For every smaller $\rho$ the same local rigidity ($|f|\le\varepsilon(\rho)$ on $Q_\rho$) follows if Lemma~V holds
for the functions that are holomorphic on $Q_\rho$. So for real-analytic bodies near the ball only the second-order equation is missing.

\emph{Idea of the proof.} Constant $M_K$ and $P_K$ give an identity between holomorphic functions, $c_2-c_1=\frac12V_f(u)+(\text{cubic terms})$, for complex $u$ also. Let $M(t)$ be the maximum of $|f|$ on $\{|\operatorname{Im}z|\le\sinh t\}$ and $N=(\log M)'(t)$. If $N$ is large, then for a suitable $t$ (as in the theory of Wiman and Valiron for
entire functions) $f$ looks near its maximum like $e^{N\zeta}$ in one complex direction and like a function of the scale $N^{-1/2}$ in the other one. On a complex great circle through this point $\int(\partial_uf)^2$ has the size $N^{3/2}M^2$, while $\frac1{2\pi}(\int\partial_uf)^2$, the term that comes from the choice of the largest section, has only
the size $NM^2$, and the cubic terms are much smaller, because $M\le\varepsilon e^{-cN}$. This contradicts $c_2-c_1=O(M^2)$. If $N$ is bounded, then $f$ is, up to its size, in a compact set of functions; if in addition $\rho$ is large, $f$ is close to a polynomial of bounded degree, and the theorem on polynomials in (iii) applies.

For smooth bodies nothing of this kind is known. At small scales the second-order equation does not exclude waves: there are real-analytic almost periodic functions $g$ on $\R^2$, not affine, and odd functions $m$ on the unit circle such that for every direction $u$ the mean of $(\partial_ug-m(u))^2$ is the same for all lines orthogonal to $u$.
```

Curated by Paata Ivanisvili

# N110 in every dimension: the ball is isolated among bodies with constant maximal sections and constant projections, in the real-analytic category

Problem id: N110. Constructor A, second file, begun Tuesday 29 December 2026, 19:00 PT. This file extends `constructor_A.md` ($d=3$) to all dimensions $d\ge3$, for which Nazarov, Ryabogin and Zvavitch state the question ("in any dimension $d\ge3$, it is not even known whether the conditions $M_K\equiv c_1$, $P_K\equiv c_2$ are incompatible"). It is self-contained.

**Status: PARTIAL.** Not decided: the question without hypotheses of analyticity and of closeness to the ball.

## 0. Claims

**Notation.** $d\ge3$, $n=d-1$. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$: $M_K(u)=\max_s\operatorname{vol}_{n}(K\cap\{\langle x,u\rangle=s\})$, $P_K(u)=\operatorname{vol}_n(K|u^\perp)$, $h_K$ the support function on $S^{d-1}$. $z\cdot w=\sum z_iw_i$ on $\mathbb C^d$, $|z|$ the Hermitian norm,
$$Q=\{z\in\mathbb C^d:z\cdot z=1\},\qquad Q_\rho=\{z\in Q:|\operatorname{Im}z|<\sinh\rho\}\supset S^{d-1}.$$
A function on $S^{d-1}$ is *holomorphic on $Q_\rho$* if it extends to a holomorphic function on $Q_\rho$ (denoted by the same letter). For $\varphi\in C^1(S^{d-1})$ let $C_u=S^{d-1}\cap u^\perp$, $|C|$ its measure, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$,
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C|}\Big(\int_{C_u}\partial_u\varphi\Big)^2 .$$
*Linear* means: $\theta\mapsto\langle b,\theta\rangle$. $H_k$ is the space of spherical harmonics of degree $k$.

> **Theorem 1.** There is $\rho_d<\infty$, depending only on $d$, such that every real odd function $\varphi$ on $S^{d-1}$ which is holomorphic on $Q_{\rho_d}$ and has constant $V_\varphi$ is linear.

> **Theorem 2.** There are $\rho_d<\infty$ and $\varepsilon_d>0$, depending only on $d$, with the following property. Let $K\subset\mathbb R^d$ be a convex body with $h_K=1+f$, where $f$ is holomorphic on $Q_{\rho_d}$ and $|f|\le\varepsilon_d$ there. If $M_K$ and $P_K$ are constant on some non-empty open subset of $S^{d-1}$, then $K$ is a ball.

> **Theorem 3.** Let $\rho>0$, and suppose that every real odd function which is holomorphic on $Q_\rho\subset\mathbb C^d$ and has constant $V_\varphi$ is linear. Then there is $\varepsilon=\varepsilon(\rho,d)>0$ such that the conclusion of Theorem 2 holds for all convex bodies $K\subset\mathbb R^d$ with $h_K=1+f$, $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon$ on $Q_\rho$.

> **Corollary 4.** Let $\rho>\rho_d$ and $A<\infty$. In the class of convex bodies $K\subset\mathbb R^d$ for which $h_K$ is holomorphic on $Q_\rho$ and $|h_K|\le A$ on $Q_\rho$, the unit ball has a neighbourhood in the Hausdorff metric in which all bodies with constant $M_K$ and constant $P_K$ are balls.

*Proof of Corollary 4.* Let $f=h_K-1$ and $M_f(t)=\max\{|f(z)|:z\in Q,|\operatorname{Im}z|\le\sinh t\}$. $\log M_f$ is convex (1.2 below), so $M_f(\rho')\le M_f(0)^{1-\rho'/\rho}(A+1)^{\rho'/\rho}$ for $\rho_d<\rho'<\rho$, and $M_f(0)$ is the Hausdorff distance of $K$ to the unit ball. Apply Theorem 2. $\square$

## 1. Preliminaries

$C,c>0$ depend only on $d$ unless something else is indicated, and may change.

**1.1. The complex rotation group.** $G=SO(d,\mathbb C)$, $d(g)=\log\|g\|$ for $g\in G$ (operator norm), $e_1,\dots,e_d$ the standard basis. For $z\in Q$ define $t(z)\ge0$ by $|\operatorname{Im}z|=\sinh t(z)$; then $|z|^2=\cosh2t(z)$, and $Q_\rho=\{t(z)<\rho\}$. Let $a_t\in G$ be the identity on $e_2,\dots,e_{d-1}$ and
$$a_te_1=\cosh t\,e_1-i\sinh t\,e_d,\qquad a_te_d=\cosh t\,e_d+i\sinh t\,e_1 .$$
(a) $g\in G$ has a polar decomposition $g=k\exp(iX)$, $k\in SO(d)$, $X\in so(d)$. If $\tau_1,\tau_2,\dots\ge0$ are the rotation speeds of $X$ in its invariant planes, then $d(g)=\max\tau_j$, and for $x\in S^{d-1}$ with components $x^{(j)}$ in these planes $|\operatorname{Im}gx|^2=\sum\sinh^2\tau_j|x^{(j)}|^2$. So $t(gx)\le d(g)$ for $x\in S^{d-1}$. The sets $\{d(g)<\rho\}$ are open and
connected, and $SO(d)$ is a totally real submanifold of $G$ of maximal dimension.
(b) $d(gh)\le d(g)+d(h)$; $d(e^{\zeta L})=|\operatorname{Im}\zeta|$ if $L$ is the generator of the rotations with unit speed in a plane.
(c) Every $z\in Q$ with $t(z)=t$ is $ka_te_1$ with $k\in SO(d)$. Hence $t(e^{\zeta L}z)\le t(z)+|\operatorname{Im}\zeta|$.

**1.2. Growth.** For $f\not\equiv0$ holomorphic on $Q_\rho$ let $M_f(t)=\max\{|f(z)|:t(z)\le t\}$, $0\le t<\rho$. *$\log M_f$ is convex and nondecreasing.* Indeed for orthonormal $a,b\in\mathbb R^d$ and $\gamma_{a,b}(\zeta)=\cos\zeta\,a+\sin\zeta\,b$ we have $t(\gamma_{a,b}(\zeta))=|\operatorname{Im}\zeta|$, these curves cover $Q$, and Hadamard's three lines theorem
applies to the periodic functions $f\circ\gamma_{a,b}$; the supremum over $(a,b)$ is even in $\operatorname{Im}\zeta$. The same holds for the maximum of two such functions. $N_f$ denotes the right derivative of $\log M_f$; it is nondecreasing and finite.

**1.3. Cauchy estimates.** If $L$ is as in (b) and $(Lf)(z)=\frac d{d\zeta}|_0f(e^{\zeta L}z)$, then $M_{Lf}(t)\le\delta^{-1}M_f(t+\delta)$ for $t+\delta<\rho$.

**1.4. Components.** *There is $A_d$ such that for $\varphi$ holomorphic on $Q_\rho$, $t<\rho$, with component $\varphi_k\in H_k$ of degree $k$,*
$$\sup_{S^{d-1}}(|\varphi_k|+|\nabla\varphi_k|)\le C(1+k)^{A_d}e^{-kt}M_\varphi(t). \tag{1.1}$$
*Proof.* For $g\in SO(d)$ let $\nu_g=ge_1-ige_2$, $c(g)=\frac1{2\pi}\int_0^{2\pi}\varphi(\cos\beta\,ge_1+\sin\beta\,ge_2)e^{-ik\beta}d\beta$. The shift of the contour to $\operatorname{Im}\beta=-t$ gives $|c(g)|\le e^{-kt}M_\varphi(t)$. Let $\chi_k$ be the character of the irreducible representation $H_k$; $\varphi_k=\dim H_k\int\chi_k(h)\varphi(h^{-1}\cdot)dh$ and $\|\chi_k\|_{L^1}\le1$.
So the coefficient $c_k(g)$ of $\varphi_k$ satisfies $|c_k(g)|\le\dim H_k\,e^{-kt}M_\varphi(t)$. If $\Phi$ is the harmonic homogeneous polynomial with $\Phi=\varphi_k$ on $S^{d-1}$, then $c_k(g)=2^{-k}\Phi(\nu_g)$, since $\cos\beta\,ge_1+\sin\beta\,ge_2=\frac12(e^{i\beta}\nu_g+e^{-i\beta}\overline{\nu_g})$. Moreover
$$\Phi(x)=\frac1{2^kI_k}\int_{SO(d)}\Phi(\nu_g)(\overline{\nu_g}\cdot x)^kdg,\qquad I_k=\int_{SO(d)}\big|\tfrac12\nu_1\cdot\nu_g\big|^{2k}dg , \tag{1.2}$$
because the integral is an equivariant linear map $H_k\to H_k$, so a multiple of the identity (Schur), and the factor is found from $\Phi(x)=(\nu_1\cdot x)^k$ at $x=\overline{\nu_1}$. As $|\frac12\nu_1\cdot\nu_g|\le1$ with equality for some $g$, $I_k\ge c(1+k)^{-d^2}$. For $x\in S^{d-1}$, $|\overline{\nu_g}\cdot x|\le1$. This gives the bound for $\varphi_k$, and
Bernstein's inequality on great circles the one for the gradient. $\square$

By (1.2), a harmonic homogeneous polynomial $\Phi\ne0$ does not vanish at all points $k\nu$, $k\in SO(d)$, $\nu=e_1-ie_d$. $\ (1.3)$

**1.5. The form $V$ in the complex domain.** Let $S=S^{d-1}\cap e_d^\perp$ (a sphere of dimension $d-2$), $|S|$ its measure. For $f$ holomorphic on $Q_\rho$, $g\in G$, $d(g)<\rho$, $x\in S$ let
$$F_{f,g}(x)=\frac d{d\kappa}\Big|_{\kappa=0}f\big(g(\cos\kappa\,x+\sin\kappa\,e_d)\big),\qquad\mathcal V_f(g)=\int_SF_{f,g}^2d\sigma-\frac1{|S|}\Big(\int_SF_{f,g}d\sigma\Big)^2 .$$
$\mathcal V_f$ is holomorphic in $g$, and $\mathcal V_f(g)=V_f(ge_d)$ for $g\in SO(d)$. By 1.1
$$|F_{f,g}(x)|\le\delta^{-1}M_f(d(g)+\delta)\qquad(d(g)+\delta<\rho). \tag{1.4}$$
If $V_f\equiv c$ on $S^{d-1}$, then $\mathcal V_f\equiv c$ on $\{d(g)<\rho\}$. Adding a linear function to $f$ adds a constant to $F_{f,g}$ and does not change $\mathcal V_f$.

## 2. Good radii, and a lower bound for $\mathcal V_\varphi$

**Lemma 1.** There is $C_*$ such that the following holds for $0<\kappa_0\le1$. Let $N:[T,T+\kappa_0)\to[0,\infty)$ be nondecreasing with $N(T)\ge C_*\kappa_0^{-2}$. Then there is $t\in[T,T+\kappa_0/2]$ such that, with $N=N(t)$ and $K=(\log N)^2$, the interval $|t'-t|\le2K/N$ lies in $[T,T+\kappa_0)$ and $|N(t')-N|\le K^{-2}N$ on it. *(We say: $t$ is good for $N$.)*

*Proof.* Let $\tau_0=T$, and as long as $\tau_j<T+\kappa_0/4$ put $N_j=N(\tau_j)$, $K_j=(\log N_j)^2$, $\tau_{j+1}=\tau_j+8K_j/N_j$. Suppose that $N_{j+1}>(1+\frac12K_j^{-2})N_j$ for all these $j$. For $i\ge0$ let $\ell_i=\log(2^{i+1}N(T))$. At most $1+\log2/\log(1+\frac12\ell_i^{-4})\le4\ell_i^4$ of the $N_j$ lie in $[2^iN(T),2^{i+1}N(T))$, and for each of them
$\tau_{j+1}-\tau_j\le8\ell_i^2/(2^iN(T))$. So $\sum_j(\tau_{j+1}-\tau_j)\le32\sum_i\ell_i^6/(2^iN(T))\le C(\log N(T))^6/N(T)<\kappa_0/8$ if $C_*$ is large. Hence the process does not leave $[T,T+\kappa_0/8]$ and is infinite, and $N_{j+1}/N_j$ is bounded from below by $1+\frac12(\log N(T+\kappa_0/8))^{-4}$, which contradicts $N_j\le N(T+\kappa_0/8)<\infty$. So there
is a first $j$ with $N_{j+1}\le(1+\frac12K_j^{-2})N_j$. Let $t=\frac12(\tau_j+\tau_{j+1})$, $N=N(t)$, $K=(\log N)^2$. Since $N\ge N_j$ and $(\log x)^2/x$ is decreasing for $x\ge e^2$, $2K/N\le2K_j/N_j$. So $|t'-t|\le2K/N$ implies $t'\in[\tau_j,\tau_{j+1}]$ and $|N(t')-N|\le\frac12K_j^{-2}N_j\le K^{-2}N$ ($C_*$ large, so that $K\le\sqrt2K_j$). $\square$

**Lemma 2.** For $B\ge1$ and $0<\kappa_0\le1$ there is $N_4=N_4(B,\kappa_0,d)$ with the following property. Let $L:[T,T+\kappa_0)\to\mathbb R$ be convex and nondecreasing with right derivative $N$, $N(T)\ge N_4$. Then there is $t\in[T,T+\kappa_0/2]$ that is good for $N$ (in the sense of Lemma 1, with an interval in $[T,T+\kappa_0)$), and
$$N(t)^{3-d/2}e^{2(L(t)-L(T))}\ge B .$$

*Proof.* Let $\kappa_j=2^{-j-4}\kappa_0$, $\theta_0=T+\kappa_0/8$, $\theta_{j+1}=\theta_j+2\kappa_j$ $(j\ge0)$; $\theta_j<T+\frac38\kappa_0$. If $N(\theta_j)\ge C_*\kappa_j^{-2}$, Lemma 1 gives a good $t_j\in[\theta_j,\theta_j+\frac12\kappa_j]$. We have $L(t_0)-L(T)\ge\frac18\kappa_0N(T)$ and $L(t_j)-L(T)\ge\kappa_{j-1}N(t_{j-1})$ for $j\ge1$.
If $d\le6$, $t=t_0$ has the required property for $N(T)$ large, as $N(t_0)^{3-d/2}\ge1$. Let $d>6$, $\beta=\frac d2-3$, and suppose that no $t$ with the required property exists. Then $N(t_j)>B^{-1/\beta}\exp(\frac2\beta(L(t_j)-L(T)))$ whenever $t_j$ is defined. If $B_0$ is a large constant (depending on $B,\kappa_0,d$) and $N(T)$ is large, we get by induction that all $t_j$ are defined and
$N(t_j)\ge B_0\kappa_j^{-3}$: for $j=0$ from $L(t_0)-L(T)\ge\frac18\kappa_0N(T)$, and for $j\ge1$ because $N(\theta_j)\ge N(t_{j-1})\ge B_0\kappa_{j-1}^{-3}\ge C_*\kappa_j^{-2}$ and $N(t_j)\ge B^{-1/\beta}\exp(\frac2\beta B_0\kappa_{j-1}^{-2})\ge B_0\kappa_j^{-3}$. So $N$ is unbounded on $[T,T+\frac12\kappa_0]$, a contradiction. $\square$

**Lemma 3 (lower bound at a good radius).** For every $t_1>0$ there are $c_1>0$ and $N_3$, depending only on $t_1$ and $d$, such that the following holds. Let $\varphi\not\equiv0$ be holomorphic on $Q_\rho$, $\varphi(-z)=-\varphi(z)$, $t_1\le t<\rho$, $N=N_\varphi(t)\ge N_3$, $K=(\log N)^2$, $t+K/N<\rho$ and
$$|N_\varphi(t')-N|\le K^{-2}N\quad\text{for }|t'-t|\le K/N. \tag{2.1}$$
Then there is $g\in G$ with $d(g)=t$ and $|\mathcal V_\varphi(g)|\ge c_1N^{3-d/2}M_\varphi(t)^2$.

*Proof.* Suppose this is false for some $t_1$. Then there are $\rho_i>t_i\ge t_1$ and odd $\varphi_i$, holomorphic on $Q_{\rho_i}$, with $N_i=N_{\varphi_i}(t_i)\to\infty$, (2.1), and $\sup_{d(g)=t_i}|\mathcal V_{\varphi_i}(g)|=o(N_i^{3-d/2}M_{\varphi_i}(t_i)^2)$. This is invariant under $\varphi\mapsto C\varphi\circ k$, $k\in SO(d)$; so by 1.1(c) we may
assume $\varphi_i(a_{t_i}e_1)=M_{\varphi_i}(t_i)=1$. We often omit the index $i$ and write $\lambda=N^{-1/2}$; $C,c$ may depend on $t_1$. We may assume $\tanh t_i\to a\in[\tanh t_1,1]$.

*Step 1.* Let $L=\log M_\varphi$, so $L(t)=0$. By (2.1)
$$L(t+\tau)\le N\tau+K^{-2}N|\tau|\ (|\tau|\le K/N),\qquad L(t-\beta)\le-\tfrac12\min(N\beta,K)\ (0\le\beta\le t). \tag{2.2}$$

*Step 2.* For $w\in\mathbb C^d$ let $w'=(w_2,\dots,w_{d-1})$. Then
$$|a_tw|^2=\cosh2t\,(|w_1|^2+|w_d|^2)+|w'|^2-2\sinh2t\operatorname{Im}(w_d\overline{w_1}). \tag{2.3}$$
(i) *If $y\in S^{d-1}$, $w\in Q$ and $|w-y|\le2/N$, then $t(a_tw)\le t-c|y'|^2+C/N$.* By (2.3) $|a_ty|^2=\cosh2t-(\cosh2t-1)|y'|^2$. With $c'=1-1/\cosh2t_1$ and $\|a_t\|=e^t\le(2\cosh2t)^{1/2}$ we get $|a_tw|(\cosh2t)^{-1/2}\le(1-c'|y'|^2)^{1/2}+C/N$, so $\log(\cosh2t(a_tw)/\cosh2t)\le-c'|y'|^2+C/N$. As $\frac12\log\cosh2\tau$ has the derivative
$\tanh2\tau\in[\tanh2t_1,1]$ for $\tau\ge t_1$ and at most $1$ everywhere, (i) follows, both if $t(a_tw)\le t$ and if $t(a_tw)>t$ (then $|y'|^2\le C/N$).
(ii) *For $s\in\mathbb C^{d-2}$, $\zeta\in\mathbb C$ let $w(s,\zeta)=\cos\zeta\big(\sqrt{1-s\cdot s}\;e_1+\sum_js_je_{j+1}\big)+\sin\zeta\,e_d\in Q$. There is $r_0(t_1)>0$ such that for $|s|\le r$, $|\zeta|\le r^2$, $r\le r_0$*
$$t(a_tw(s,\zeta))=t-\operatorname{Im}\zeta+\tfrac12\big(\coth t\,|\operatorname{Im}s|^2-\tanh t\,|\operatorname{Re}s|^2\big)+O(r^4).$$
Up to $O(r^4)$ we have $|w_1|^2=1-|\operatorname{Re}s|^2+|\operatorname{Im}s|^2$, $|w_d|^2=0$, $|w'|^2=|\operatorname{Re}s|^2+|\operatorname{Im}s|^2$, $\operatorname{Im}(w_d\overline{w_1})=\operatorname{Im}\zeta$. By (2.3), $\cosh2t(a_tw)-\cosh2t=(\cosh2t+1)|\operatorname{Im}s|^2-(\cosh2t-1)|\operatorname{Re}s|^2-2\sinh2t\operatorname{Im}\zeta+O(r^4\cosh2t)$, which is
$O(r^2\cosh2t)$, and (ii) follows from Taylor's formula and $\frac{\cosh2t\pm1}{2\sinh2t}=\frac12\coth t,\ \frac12\tanh t$.

*Step 3 (limit at the maximum).* Let $\Phi_i(\sigma,\omega)=\varphi_i(a_{t_i}w(\lambda\sigma,\lambda^2\omega))$, $\sigma\in\mathbb C^{d-2}$, $\omega\in\mathbb C$. For fixed $R$ and large $i$ it is holomorphic for $|\sigma|\le R$, $|\omega|\le R^2$, and by (ii), (2.2)
$$|\Phi_i(\sigma,\omega)|\le\exp\big(-\operatorname{Im}\omega+\tfrac12(\coth t_i|\operatorname{Im}\sigma|^2-\tanh t_i|\operatorname{Re}\sigma|^2)+o(1)\big),\qquad\Phi_i(0,0)=1.$$
A subsequence converges locally uniformly on $\mathbb C^{d-1}$ to an entire function $\Phi$ with $\Phi(0,0)=1$ and the limiting bound. For fixed $\sigma$, $\omega\mapsto\Phi(\sigma,\omega)e^{-i\omega}$ is entire and bounded, so constant:
$$\Phi(\sigma,\omega)=e^{i\omega}G(\sigma),\quad G\text{ entire on }\mathbb C^{d-2},\quad G(0)=1,\quad|G(\sigma)|\le e^{-a|\sigma|^2/2}\ (\sigma\in\mathbb R^{d-2}). \tag{2.4}$$

*Step 4 (spheres through the maximum).* Let $b\in\mathbb R^{d-2}$, $0<|b|\le1$, $\hat b=b/|b|$, $\epsilon=\lambda|b|$. Let $k_b\in SO(d)$ be the rotation by the angle $\epsilon$ in the plane of $\hat b':=\sum\hat b_je_{j+1}$ and $e_d$: $k_b\hat b'=\cos\epsilon\,\hat b'+\sin\epsilon\,e_d$, $k_be_d=\cos\epsilon\,e_d-\sin\epsilon\,\hat b'$; $k_0=1$. Let $g_b=a_{t_i}k_b$; $d(g_b)=t_i$. Let $F_b=F_{\varphi_i,g_b}$, and
$x(s)=\sqrt{1-|s|^2}\,e_1+\sum s_je_{j+1}\in S$ for $s\in\mathbb R^{d-2}$, $|s|\le1$.
(iii) *For every $R$: $\lambda^2F_b(x(\lambda\sigma))\to ie^{ib\cdot\sigma}G(\sigma)$ uniformly for $\sigma\in\mathbb R^{d-2}$, $|\sigma|\le R$, $|b|\le1$.* We have $k_b(\cos\kappa\,x(s)+\sin\kappa\,e_d)=w(s(\kappa),\zeta(\kappa))$ with $\sin\zeta(\kappa)=\cos\kappa\,(s\cdot\hat b)\sin\epsilon+\sin\kappa\cos\epsilon$ and
$\cos\zeta(\kappa)\,s(\kappa)=\cos\kappa\,(s-(1-\cos\epsilon)(s\cdot\hat b)\hat b)-\sin\kappa\sin\epsilon\,\hat b$. For $s=\lambda\sigma$, at $\kappa=0$: $\zeta=\lambda^2b\cdot\sigma+O(\lambda^4)$, $s(0)=\lambda\sigma+O(\lambda^3)$, $\zeta'=1+O(\lambda^2)$, $s'=O(\lambda)$. So $F_b(x(\lambda\sigma))=\lambda^{-2}\zeta'\partial_\omega\Phi_i+\lambda^{-1}s'\cdot\partial_\sigma\Phi_i$ at points that
converge to $(\sigma,b\cdot\sigma)$; use Step 3.
(iv) *$|F_b(x)|\le CN\exp(-c\min(N|x'|^2,K))$ for $x\in S$.* By Cauchy's estimate on $|\kappa|=1/N$, $|F_b(x)|\le N\max|\varphi_i(a_{t_i}w)|$ over $w=k_b(\cos\kappa\,x+\sin\kappa\,e_d)$. Here $|w-y|\le2/N$ for $y=k_bx$, and $|y'|\ge\cos\epsilon|x'|$. By (i) $t(a_{t_i}w)\le t_i-c|x'|^2+C/N$ (we take $c\le t_1$), and (iv) follows from (2.2).

*Step 5.* Since $\varphi_i$ is odd, $F_b(-x)=F_b(x)$. The measure on $S$ is $d\sigma(x(s))=(1-|s|^2)^{-1/2}ds$. By (iii), (iv) and dominated convergence (the region $|\sigma|\le N^{1/2}$ has the measure $CN^{(d-2)/2}$, and $N^{(d-2)/2}e^{-2c(\log N)^2}\to0$), uniformly for $|b|\le1$,
$$N^{\frac d2-3}\int_SF_b^2\,d\sigma\longrightarrow-2\int_{\mathbb R^{d-2}}G(\sigma)^2e^{2ib\cdot\sigma}d\sigma,\qquad\Big|\int_SF_b\,d\sigma\Big|\le CN\cdot N^{-(d-2)/2}.$$
The square of the second integral is $O(N^{4-d})=o(N^{3-d/2})$. So $N^{d/2-3}\mathcal V_{\varphi_i}(g_b)\to-2\int G^2e^{2ib\cdot\sigma}d\sigma$, and by assumption this is $0$ for $|b|\le1$. By (2.4) the integral is an entire function of $b\in\mathbb C^{d-2}$; so it is $0$ for all real $b$, and $G^2=0$ on $\mathbb R^{d-2}$, in contradiction to $G(0)=1$. $\square$

## 3. Proof of Theorem 1

**Lemma 4 (polynomials).** *If $p$ is an odd spherical polynomial on $S^{d-1}$ of degree $m\ge3$, then $V_p$ is not constant.* Consequently, for $\mathcal O_m=\bigoplus_{3\le k\le m,\,k\text{ odd}}H_k$ there is $\kappa_m^*=\kappa_m^*(d)>0$ with $\operatorname{osc}V_p:=\max V_p-\min V_p\ge\kappa_m^*\sup|p|^2$ for all real $p\in\mathcal O_m$.
*Proof.* Let $\Phi$ be the harmonic homogeneous polynomial of the component of degree $m$, $\nu=e_1-ie_d$, $\Phi(k\nu)\ne0$, $k\in SO(d)$ (see (1.3)). As $t\to\infty$, $a_tw=\frac{e^t}2(w_1+iw_d)\nu+O(1)$. So $F_{p,ka_t}(x)=imx_1^{m-1}(e^t/2)^m\Phi(k\nu)+O(e^{(m-1)t})$, and
$$\mathcal V_p(ka_t)=-m^2(e^t/2)^{2m}\Phi(k\nu)^2\Big[\int_Sx_1^{2m-2}d\sigma-\frac1{|S|}\Big(\int_Sx_1^{m-1}d\sigma\Big)^2\Big]+O(e^{(2m-1)t}).$$
The bracket is positive (Cauchy--Schwarz, $x_1^{m-1}$ is not constant on $S$). So $\mathcal V_p$ is not constant, and by 1.5 neither is $V_p$. The second statement follows by compactness and homogeneity. $\square$

**Lemma 5.** *For every $m\in\mathbb N$ there is $T_m=T_m(d)\ge1$ such that for $T\ge T_m$: if $\varphi$ is real and odd on $S^{d-1}$, holomorphic on $Q_\rho$, $\rho>T$, without component of degree $1$, and $M_\varphi(T)\le e^{mT}M_\varphi(0)$, then $\operatorname{osc}V_\varphi\ge\frac18\kappa_m^*M_\varphi(0)^2$.*
*Proof.* Let $p=\sum_{k\le m}\varphi_k$, $r=\varphi-p$. By (1.1) $\sup(|r|+|\nabla r|)\le C\sum_{k>m}(1+k)^{A_d}e^{-(k-m)T}M_\varphi(0)\le C_me^{-T}M_\varphi(0)$ on $S^{d-1}$. So $\sup|p|\ge\frac12M_\varphi(0)$ for large $T$, $\operatorname{osc}V_p\ge\frac14\kappa_m^*M_\varphi(0)^2$, and
$|V_\varphi-V_p|\le|S|(2\sup|\nabla p|\sup|\nabla r|+\sup|\nabla r|^2)\le C_me^{-T}M_\varphi(0)^2$, since $\sup|\nabla p|\le m\sup|p|\le2mM_\varphi(0)$. $\square$

**Proof of Theorem 1.** Let $c_1,N_3$ be the constants of Lemma 3 for $t_1=1$. Let $B=1+2|S|/c_1$ and let $m$ be an integer, $m\ge\max(N_3,N_4(B,1,d))$ (Lemma 2). Let $T=T_m$ and $\rho_d=T+1$.

Let $\varphi$ be real, odd, holomorphic on $Q_{\rho_d}$, $V_\varphi\equiv c$. We may subtract the component of degree $1$. Suppose $\varphi\not\equiv0$. If $N_\varphi(T)<m$, then $M_\varphi(T)\le e^{mT}M_\varphi(0)$, and $V_\varphi$ is not constant by Lemma 5. So $N_\varphi(T)\ge m$. Lemma 2 with $\kappa_0=1$ and $L=\log M_\varphi$ gives $t\in[T,T+\frac12]$ that is
good for $N_\varphi$, with $N(t)^{3-d/2}M_\varphi(t)^2\ge BM_\varphi(T)^2$, $N(t)\ge m\ge N_3$. By Lemma 3 there is $g$ with $d(g)=t$ and $|\mathcal V_\varphi(g)|\ge c_1BM_\varphi(T)^2>2|S|M_\varphi(T)^2$, and $\mathcal V_\varphi(g)=c$ by 1.5. But (1.4) with $g=1$, $\delta=1$ gives $0\le c\le|S|M_\varphi(1)^2\le|S|M_\varphi(T)^2$. This is a contradiction. $\square$

## 4. The exact equation

In this section $\rho>0$ is fixed, $C,c$ may depend on $\rho$ and $d$; $K$ is a convex body with $h_K=1+f$, $f$ holomorphic on $Q_\rho$ and $f=f_o+f_e$ its decomposition into the odd and the even part. $\kappa_n$ is the volume of the unit ball of $\mathbb R^n$, $n=d-1$, so $|S|=n\kappa_n$. We assume that $|f|$ is so small on $Q_\rho$ that $K$ has a $C^\infty$ boundary with positive curvature.

**Lemma 6 (even part).** *Suppose $P_K\equiv\kappa_n$. If $0<\delta\le1$, $t+2\delta<\rho$ and $\delta^{-2}M_f(t+\delta)\le1$, then $M_{f_e}(t)\le C\delta^{-4}M_f(t+\delta)^2$ (for $t\le\rho-2\delta$, with $C=C(\rho,d)$).*
*Proof.* Let $A_f=\nabla^2f+f\,g_{S^{d-1}}$ and let $\sigma_j$ be the elementary symmetric functions of the eigenvalues. The surface area measure of $K$ has the density $\det(I+A_f)=1+\sum_{j=1}^n\sigma_j(A_f)$, and $P_K(u)=\frac12\int|\langle u,v\rangle|\det(I+A_f)(v)dv$. The cosine transform is injective on even functions, and it maps the
constant $1$ to $\kappa_n$. So $P_K\equiv\kappa_n$ means that $\sum_{j\ge1}\sigma_j(A_f)$ is odd. As $\sigma_1(A_f)=(\Delta+n)f$,
$$f_e=-(\Delta+n)^{-1}\Big[\sum_{j=2}^n\sigma_j(A_f)\Big]_e . \tag{4.1}$$
($\Delta+n$ is invertible on even functions: its eigenvalues are $n-k(k+d-2)$, $k$ even.) Let $\tilde f(z)=\sqrt{z\cdot z}\,f(z/\sqrt{z\cdot z})$, holomorphic in a neighbourhood of $Q_\rho$ in $\mathbb C^d$. At $x\in S^{d-1}$ the matrix $D^2\tilde f(x)$ annihilates $x$ and is $A_f$ on $x^\perp$, so $\sigma_j(A_f)=\sigma_j(D^2\tilde f)$; this extends
holomorphically to $Q_\rho$. If $t(z)\le t$, then $\tilde f$ is bounded by $CM_f(t+\delta)$ on a ball around $z$ of radius $c\delta$, so $|\sigma_j(D^2\tilde f(z))|\le C(\delta^{-2}M_f(t+\delta))^j$. Finally $(\Delta+n)^{-1}$ is bounded on even functions for the norm $M_\cdot(t)$: for even $\psi$ with mean value $\psi_0$,
$(\Delta+n)^{-1}\psi=\frac{\psi_0}n-\int_0^\infty e^{ns}e^{s\Delta}(\psi-\psi_0)ds$, where $e^{s\Delta}\psi=\int_{SO(d)}\psi(k^{-1}\cdot)p_s(k)dk$ with a probability density $p_s$, so $e^{s\Delta}$ is a contraction for this norm; and for $s\ge1$, on even functions of mean $0$, $p_s$ can be replaced by
$\sum_{k\ge2\text{ even}}\dim H_k\,e^{-sk(k+d-2)}\chi_k=O(e^{-2ds})$. $\square$

**The section function.** For a $C^2$ function $q:S\to\mathbb C$ let $\mathsf V(q)=\frac1n\int_Sq\det(\nabla^2q+q\,g_S)d\sigma$; for a convex body in $\mathbb R^n=e_d^\perp$ with smooth support function $q$ this is the volume. By polarization $\mathsf V(q)=\mathsf V(q,\dots,q)$ with the symmetric multilinear form $\mathsf V(q_1,\dots,q_n)=\frac1n\int_Sq_1D(q_2,\dots,q_n)d\sigma$, where $D$ is
the mixed discriminant of the matrices $\nabla^2q_i+q_ig_S$ (Minkowski's mixed volume; the symmetry extends from support functions to all complex $C^2$ functions by multilinearity). For $g\in G$, $x\in S$ and $\lambda\in\mathbb C$, $|\lambda|<1$, let
$$H_g(x,\lambda)=\sqrt{1+\lambda^2}\Big(1+f\Big(g\,\frac{x+\lambda e_d}{\sqrt{1+\lambda^2}}\Big)\Big)=\sqrt{1+\lambda^2}+G_g(x,\lambda),\qquad\mathcal P(g)=\mathsf V(H_g(\cdot,0)).$$
The point in brackets is $g(\cos\kappa\,x+\sin\kappa\,e_d)$, $\kappa=\arctan\lambda$. For $g\in SO(d)$ and real $\lambda$, $H_g(x,\lambda)=h_K(gx+\lambda ge_d)$ with the $1$-homogeneous extension of $h_K$, and $\mathcal P(g)=P_K(ge_d)$.

**Lemma 7.** There are $c_2\in(0,1)$ and $C$, depending only on $d$, with the following properties. Let $0<\delta\le1$, $g_0\in G$, $d(g_0)+4\delta<\rho$, $\Lambda=M_f(d(g_0)+4\delta)\le c_2\delta^2$, and $d(g)<d(g_0)+\delta$.
(a) For $x\in S$, $|s|\le\delta/64$ the equation $\partial_\lambda H_g(x,\lambda)=s$ has exactly one solution $\lambda=\lambda_g(x,s)$ with $|\lambda|\le\delta/8$; it is holomorphic in $(g,s)$ and smooth in $x$. Let $h_{g,s}(x)=H_g(x,\lambda)-\lambda s$ at $\lambda=\lambda_g(x,s)$ and $\mathcal A(g,s)=\mathsf V(h_{g,s})$.
(b) $\partial_s\mathcal A(g,\cdot)$ has exactly one zero $s_*(g)$ in $|s|\le\delta/128$. It is holomorphic in $g$.
(c) $\big|\mathcal P(g)-\mathcal A(g,s_*(g))-\frac12\mathcal V_f(g)\big|\le C\delta^{-4}\Lambda^3$.
(d) If $g\in SO(d)$, then $\mathcal A(g,s_*(g))=M_K(ge_d)$.

*Proof.* In a chart of $S$ given by rotations $k=e^{\sum\beta_jL_j}$ of $e_d^\perp$, $G_g(kx_0,\lambda)$ is holomorphic for $|\beta|\le c\delta$, $|\lambda|\le\delta/2$ and bounded by $2\Lambda$. So derivatives of order $i$ in $x\in S$ and order $j$ in $\lambda$, $|\lambda|\le\delta/4$, $i+j\le3$, are $O(\delta^{-i-j}\Lambda)$. (a) The equation is $\lambda=s-\partial_\lambda G_g-(\lambda(1+\lambda^2)^{-1/2}-\lambda)$. For
$|\lambda|\le\delta/8$, $|s|\le\delta/64$ the right-hand side is bounded by $\frac\delta{64}+C\delta^{-1}\Lambda+|\lambda|^3\le\frac\delta8$ and its $\lambda$-derivative by $C\delta^{-2}\Lambda+2|\lambda|^2\le\frac12$. So it is a contraction, and $|\lambda_g(x,s)|\le2|s|+C\delta^{-1}\Lambda$, $\nabla_x\lambda_g=O(\delta^{-2}\Lambda)$.
(b) Since $\partial_\lambda H_g=s$ at $\lambda_g$, we have $\nabla h_{g,s}=(\nabla_xG_g)(x,\lambda_g)$, and with one more derivative
$$\nabla^2h_{g,s}=(\nabla_x^2G_g)(x,\lambda_g)+O(\delta^{-2}\Lambda\cdot\delta^{-2}\Lambda) , \tag{4.2}$$
which is $O(\delta^{-2}\Lambda)$. For $f=0$ one has $h=\sqrt{1-s^2}$; in general $h_{g,s}=\sqrt{1-s^2}+r_0$, $r_0=O(\Lambda)$. Expand $\mathsf V(\sqrt{1-s^2}+r_0)$ multilinearly: each term with $j\ge1$ factors $r_0$ is $O(\Lambda(\delta^{-2}\Lambda)^{j-1})$. So $\mathcal A(g,s)=\kappa_n(1-s^2)^{n/2}+O(\Lambda)$ for $|s|\le\delta/64$ and
$\partial_s\mathcal A=-n\kappa_ns(1-s^2)^{n/2-1}+O(\delta^{-1}\Lambda)$ for $|s|\le\delta/128$. If $c_2$ is small, Rouch\'e's theorem gives (b) and $|s_*(g)|\le C\delta^{-1}\Lambda$.
(c) Let $F_0(x)=f(gx)$, $F(x)=\partial_\lambda G_g(x,0)=F_{f,g}(x)$, $\bar F$ the mean of $F$ on $S$; $|F|\le C\delta^{-1}\Lambda$. Choose $s_0=C'\delta^{-1}\Lambda$ with $s_0\ge2|s_*|$, $s_0\ge2|\bar F|$, and let $|s|\le s_0$. Then $\lambda=\lambda_g(x,s)=O(\delta^{-1}\Lambda)$, $G_g(x,\lambda)=F_0+F\lambda+O(\delta^{-4}\Lambda^3)$, and $\lambda=s-F+O(\delta^{-3}\Lambda^2)$. Since $\Lambda\le\delta^2$,
$$h_{g,s}=1+F_0+\tfrac12\lambda^2-\lambda(s-F)+O(\delta^{-4}\Lambda^3)=1+F_0+r,\qquad r=-\tfrac12(s-F)^2+O(\delta^{-4}\Lambda^3)=O(\delta^{-2}\Lambda^2),$$
and by (4.2) $\nabla^2r=O(\delta^{-3}\Lambda|\lambda|)+O(\delta^{-4}\Lambda^2)=O(\delta^{-4}\Lambda^2)$. By multilinearity and symmetry
$$\mathsf V(1+F_0+r)=\mathsf V(1+F_0)+\int_Sr\det\big(\nabla^2F_0+(1+F_0)g_S\big)d\sigma+\sum_{j\ge2}\tbinom nj\mathsf V(\underbrace{r,\dots,r}_j,1+F_0,\dots,1+F_0).$$
The determinant is $1+O(\delta^{-2}\Lambda)$, and the terms with $j\ge2$ are $O(\delta^{-2}\Lambda^2\cdot\delta^{-4}\Lambda^2)=O(\delta^{-4}\Lambda^3)$. So
$\mathcal A(g,s)=\mathcal P(g)-\frac12\int_S(s-F)^2d\sigma+\mathcal R(s)$ with $|\mathcal R|\le C\delta^{-4}\Lambda^3$ for $|s|\le s_0$. By Cauchy's estimate $|\mathcal R'(s_*)|\le C\delta^{-3}\Lambda^2$, so $\partial_s\mathcal A(g,s_*)=0$ gives $|s_*-\bar F|\le C\delta^{-3}\Lambda^2$, and
$\frac12\int(s_*-F)^2=\frac12\int(F-\bar F)^2+\frac12|S|(s_*-\bar F)^2=\frac12\mathcal V_f(g)+O(\delta^{-4}\Lambda^3)$.
(d) Let $g\in SO(d)$, $u=ge_d$, $s$ real. $\lambda\mapsto H_g(x,\lambda)-\lambda s$ is convex on $\mathbb R$ and $\lambda_g(x,s)$ is real, so $h_{g,s}(x)=\min_\lambda(h_K(gx+\lambda u)-\lambda s)$. This is the support function of $K\cap\{\langle y,u\rangle=s\}$, translated by $-su$, in the direction $gx$; hence $\mathcal A(g,s)$ is the volume of the section. By Brunn's theorem its power $1/n$
is concave in $s$ where the volume is positive, so the real critical point $s_*(g)$ is the maximum. $\square$

**Corollary 8.** *Let $0<\delta_1\le1$, $5\delta_1<\rho$ and $|f|\le c_2\delta_1^2$ on $Q_\rho$. Then $M_K$ and $P_K$ are real-analytic on $S^{d-1}$. Suppose that they are constant on a non-empty open set. Then $M_K\equiv c'$, $P_K\equiv c''$ on $S^{d-1}$, and if $0<\delta\le\delta_1$, $d(g)<\rho-4\delta_1$ and $\Lambda=M_f(d(g)+4\delta)\le c_2\delta^2$, then*
$$\big|(c''-c')-\tfrac12\mathcal V_f(g)\big|\le C\delta^{-4}\Lambda^3 . \tag{4.3}$$
*Proof.* Lemma 7 applies with $\delta=\delta_1$ to every $g$ in the connected open set $\mathcal U=\{d(g)<\rho-4\delta_1\}$. The functions $\mathcal P$ and $g\mapsto\mathcal A(g,s_*(g))$ are holomorphic on $\mathcal U$ and equal to $P_K(ge_d)$, $M_K(ge_d)$ on $SO(d)$. This gives the first statement; $S^{d-1}$ is connected, so $M_K$, $P_K$ are constant, and then the two functions are constant on $\mathcal U$,
because $SO(d)$ is totally real of maximal dimension. For $\delta<\delta_1$ the solution $\lambda_g(x,s)$ and the zero $s_*(g)$ for $\delta$ are, by uniqueness, those for $\delta_1$. Now (4.3) is Lemma 7(c). $\square$

## 5. Proof of Theorems 3 and 2

Let $\rho>0$ be such that every real odd function which is holomorphic on $Q_\rho$ and has constant $V_\varphi$ is linear. Suppose that there is no $\varepsilon(\rho,d)$ as in Theorem 3. Then there are convex bodies $K_i$ $(i\in\mathbb N)$, not balls, with $M_{K_i}$, $P_{K_i}$ constant on non-empty open sets and $h_{K_i}=1+f_i$, $f_i$ holomorphic on $Q_\rho$, $\sup_{Q_\rho}|f_i|\to0$.
By Corollary 8, $M_{K_i}$ and $P_{K_i}$ are constant on $S^{d-1}$ for large $i$.

*Normalization.* Translate $K_i$ by the vector that gives the component of $f_i$ of degree $1$, and dilate so that $P_{K_i}\equiv\kappa_n$. By (1.1) the vectors tend to $0$, linear functions are bounded on $Q_\rho$, and the dilation factors tend to $1$. So we may assume that $f_i$ has no component of degree $1$, $P_{K_i}\equiv\kappa_n$, and still $\varepsilon_i:=\sup_{Q_\rho}|f_i|\to0$, $f_i\not\equiv0$. Let
$c_i=\kappa_n-M_{K_i}\ge0$, let $f_i=o_i+e_i$ be the decomposition into the odd and the even part, $m_i(t)=\max(M_{o_i}(t),M_{e_i}(t))$ and $N_i$ the right derivative of the convex function $\log m_i$. Then $M_{f_i}\le2m_i\le2\varepsilon_i$.

**Claim 1.** *$\limsup_iN_i(t_2)<\infty$ for every $t_2\in(0,\rho)$.*
Suppose $N_i(t_2)\to\infty$ along a subsequence. Let $\kappa_0=\frac14\min(\rho-t_2,1)$, let $c_1=c_1(t_2)$ be the constant of Lemma 3 for $t_1=t_2$, and let $B\ge1$ be a constant, depending on $t_2,\rho,d$, to be chosen below. By Lemma 2, applied to $\log m_i$ on $[t_2,t_2+\kappa_0)$, there are for large $i$ numbers $t_i\in[t_2,t_2+\kappa_0/2]$ such that with $N=N_i(t_i)\ge N_i(t_2)$, $K=(\log N)^2$, $m=m_i(t_i)$
$$N^{3-d/2}m^2\ge B\,m_i(t_2)^2,\qquad|N_i(t')-N|\le K^{-2}N\ \text{ for }|t'-t_i|\le2K/N,\ \text{ so }\ m_i(t'')\le e^{2N|t''-t'|}m_i(t')\le e^{8K}m \tag{5.1}$$
for $t',t''$ in this interval. Since $\log m_i(t_i+\kappa_0)\ge\log m+\kappa_0N$, we have $m\le\varepsilon_ie^{-\kappa_0N}$. So $N^be^{8K}m\to0$ for every $b$. By Lemma 6 with $\delta=1/N$, for $|t'-t_i|\le\frac32K/N$,
$$M_{e_i}(t')\le CN^4m_i(t'+1/N)^2\le CN^4m_i(t')^2\le\tfrac12m_i(t'). \tag{5.2}$$
Hence $m_i=M_{o_i}$ on this interval, $N_{o_i}=N_i$ in its interior, and $o_i$ satisfies the hypotheses of Lemma 3 (with $t_1=t_2$) at $t_i$. So there is $g_i$ with $d(g_i)=t_i$ and $|\mathcal V_{o_i}(g_i)|\ge c_1N^{3-d/2}m^2$. By (1.4) with $\delta=1/N$, (5.1) and (5.2),
$|F_{o_i,g_i}|\le CNm$, $|F_{e_i,g_i}|\le CN^5m^2$, so $|\mathcal V_{f_i}(g_i)-\mathcal V_{o_i}(g_i)|\le CN^6m^3$. Now apply Corollary 8 with $\delta_1=\frac12\kappa_0$, $g=g_i$, $\delta=1/N$ (then $d(g_i)\le\rho-3\kappa_0$, $\Lambda=M_{f_i}(t_i+4/N)\le Cm\le c_2N^{-2}$): $|c_i-\frac12\mathcal V_{f_i}(g_i)|\le CN^4m^3$. Together
$$c_i\ge\tfrac12c_1N^{3-d/2}m^2-CN^6m^3\ge\tfrac14c_1N^{3-d/2}m^2\ge\tfrac14c_1B\,m_i(t_2)^2$$
for large $i$. On the other hand let $\delta_2=\frac14\min(t_2,\delta_1)$. Corollary 8 with $g=1$, $\delta=\delta_2$ and (1.4) give $c_i\le CM_{f_i}(\delta_2)^2\delta_2^{-2}+C\delta_2^{-4}M_{f_i}(4\delta_2)^3\le C_2m_i(t_2)^2$ with $C_2=C_2(t_2,\rho,d)$. If we choose $B=1+4C_2/c_1$, this is a contradiction, since $m_i(t_2)>0$.

**Claim 2 (limit).** Let $p_i=m_i(0)>0$. By Claim 1, for every $t_2<\rho$ and large $i$, $m_i(t_2)\le p_ie^{bt_2}$ with $b=b(t_2)$. So the functions $f_i/p_i$ are locally bounded on $Q_\rho$, and a subsequence converges locally uniformly to a holomorphic function $\varphi$, real on $S^{d-1}$. By Lemma 6 with $t=0$ and a fixed $\delta$,
$M_{e_i}(0)\le C_\rho p_i^2$. As $p_i\to0$, $\varphi$ is odd and $\sup_{S^{d-1}}|\varphi|=1$. It has no component of degree $1$. By Corollary 8 for $g\in SO(d)$ with a fixed $\delta$, $|c_i-\frac12V_{f_i}|\le C_\rho p_i^3$ on $S^{d-1}$. Dividing by $p_i^2$ we see that $V_\varphi=\lim2c_i/p_i^2$ is constant. By the hypothesis on $\rho$, $\varphi$ is linear, so
$\varphi=0$. This contradicts $\sup|\varphi|=1$ and proves Theorem 3. $\square$

**Proof of Theorem 2.** Let $\rho_d$ be the constant of Theorem 1. The hypothesis of Theorem 3 holds for $\rho=\rho_d$. Take $\varepsilon_d=\varepsilon(\rho_d,d)$. $\square$

## 6. Remarks

1. *A priori estimate.* As in Claim 1, Lemmas 2, 3 and (1.4) show: for $0<t_2<\rho$ there is $B'(t_2,\rho,d)$ with $N_\varphi(t_2)\le B'$ for every odd $\varphi\not\equiv0$ that is holomorphic on $Q_\rho$ and has constant $V_\varphi$. So these functions, normalized by $\sup_{S^{d-1}}|\varphi|=1$, form a compact set for locally uniform convergence on $Q_\rho$.
2. *Families through the ball.* If $K_\epsilon$ are convex bodies with constant $M_{K_\epsilon}$ and $P_{K_\epsilon}$, and $(h_{K_\epsilon}-1)/\epsilon\to\varphi$ in $C^3$, then the even part of $\varphi$ is constant and its odd part has constant $V$ (second-order expansion, for $d=3$ on the sheet). If $\varphi$ is holomorphic on $Q_{\rho_d}$, then $\varphi$ is a constant plus a linear function, by Theorem 1.
3. *Other coefficients.* The second term of $V_\varphi$ enters the proof of Theorem 1 only in Lemma 3, Step 5, where it is of lower order, and in Lemma 4, where the bracket must not vanish. So let $\gamma\in\mathbb C$, $\gamma\ne\gamma_m:=\int_Sx_1^{2m-2}\big/\big(\int_Sx_1^{m-1}\big)^2$ for all odd $m\ge1$ ($\gamma_1=|S|^{-1}$ is the coefficient
of $V_\varphi$, and $\gamma_m>\gamma_1$ for $m\ge3$). Then the only odd $\varphi$ that is holomorphic on $Q_{\rho}$, $\rho=\rho_d(\gamma)$, and for which $\int_{C_u}(\partial_u\varphi)^2-\gamma\big(\int_{C_u}\partial_u\varphi\big)^2$ is constant is $\varphi=0$. The proof is the same (the component of degree $1$ is not subtracted, and Lemma 4 is used for all odd $m\ge1$).
4. *Not covered:* functions $\varphi$ that are holomorphic only on a small tube, or only smooth; bodies that are not close to a ball.

## 7. Claim ledger

- Theorems 1, 2, 3, Corollary 4, Lemmas 1--7, Corollary 8, Remarks 1 and 3: [proved] here, for all $d\ge3$. For $d=3$ they are Theorems A, B, C of `constructor_A.md` (there with a slightly weaker form of Theorem B: constancy on the whole sphere).
- Remark 2: [proved] for $d=3$ (with the second-order formula of the sheet); for $d>3$ the second-order formula is Lemma 7(c) for real $g$ and holomorphic $f$; for $C^3$ convergence it needs the same expansion in the $C^2$ category, which is not written here.
- Not decided: the question for bodies that are only smooth or have a small radius of analyticity, and for bodies far from the ball.

Classical facts used: Hadamard's three lines theorem, Schur's lemma, Cauchy's formula for projections, injectivity of the cosine transform on even functions, mixed volumes, Brunn's theorem, Montel's theorem, Rouch\'e's theorem. The estimate at good radii (Lemma 3) is an analogue of the Wiman--Valiron method for entire functions.

## 8. Steps that an auditor should attack

(1) (1.1) for all $d$: the constant $I_k$ and Schur's lemma. (2) Lemma 1: the counting argument, and the case that $N$ jumps. (3) Lemma 2: the induction for $d>6$. (4) Lemma 3: formula (2.3), the expansion (ii), the uniformity in $t\ge t_1$ up to $t=\infty$, the bound (iv), and the powers of $N$ in Step 5 for all $d$ (main term $N^{3-d/2}$, square of the mean
$N^{4-d}$). (5) Lemma 6: $\sigma_j(A_f)=\sigma_j(D^2\tilde f)$ and the bound of $(\Delta+n)^{-1}$ in the complex domain. (6) Lemma 7(c): the exponents of $\delta$, in particular the second derivatives of $r$. (7) Section 5: the order of the choices ($t_2$, then $c_1$, $C_2$, $B$, then $i\to\infty$), and that $m\le\varepsilon_ie^{-\kappa_0N}$ makes all powers of
$N$ harmless. (8) Theorem 1: the order of the choices $B$, $m$, $T=T_m$, $\rho_d=T+1$.

## 9. Proposed text for the sheet N110 (replaces the text proposed in `constructor_A.md`, Section 11, if this file passes the audit)

> **Theorem (local rigidity in the real-analytic category, all dimensions).** For every $d\ge3$ there are $\rho_d,\varepsilon_d>0$ such that the following holds. Let $K\subset\mathbb R^d$ be a convex body with $h_K=1+f$, where $f$ extends holomorphically to $Q_{\rho_d}=\{z\in\mathbb C^d:z\cdot z=1,|\operatorname{Im}z|<\sinh\rho_d\}$ and $|f|\le\varepsilon_d$ there. If $M_K$ and $P_K$ are
> constant, then $K$ is a ball. Moreover every real odd function $\varphi$ on $S^{d-1}$ that is holomorphic on $Q_{\rho_d}$ and has constant $V_\varphi$ is linear. For every $\rho>0$, if the second statement holds with $Q_\rho$, then the first one holds with $Q_\rho$ and some $\varepsilon(\rho,d)>0$.
>
> Open: the same for functions holomorphic on a small tube, or only smooth, and for bodies far from the ball.

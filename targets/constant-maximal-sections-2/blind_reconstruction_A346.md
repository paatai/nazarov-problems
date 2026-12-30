Curated by Paata Ivanisvili

# N110: blind reconstruction of the statements A3, A4, A6

Start time (America/Los_Angeles): Tue Dec 29 11:56:46 PM PST 2026
End time (America/Los_Angeles): Wed Dec 30 12:23:52 AM PST 2026

Files read: the two briefs and the three statement files. The problem sheet and the text `constructor_A2.md` were not opened (not needed); none of the forbidden files was opened. No level 2 request.

## Status table (level 1)

| Statement | Verdict | Where | Extra hypotheses |
|---|---|---|---|
| A3, (S) (may be used without proof; proved here too) | PROVED, level 1 | Part 2, Proposition 4 and its corollary | none |
| A3, Theorem 9 | PROVED, level 1 | Part 3 | none |
| A3, Theorem 10 | PROVED, level 1 | Part 4 | none |
| A3, Corollary 11 | PROVED, level 1 | Part 4 | none |
| A4, Theorem 14 | PROVED, level 1 | Part 5, Lemma 10 | none |
| A4, Theorem 15 | PROVED, level 1, with the better constant 1 | Part 5, (5.1) | none (weaker ones suffice) |
| A4, Theorem 16 | PROVED, level 1 | Part 5 | none |
| A6, Theorem 29 | PROVED, level 1 ($C_d$ by compactness, not explicit) | Part 6 | none |
| A6, Theorem 30 | PROVED, level 1 | Part 6 | none (oddness and orthogonality not needed) |
| A6, Theorem 31 | PROVED, level 1 | Part 6 | none |

## The idea

1. $\log m(\tau)$, $m(\tau)=\max|\varphi|$ on the closed tube $\overline Q_\tau$, is convex. If its slope is large at some level, there is a level where the slope $\ell$ is almost constant on an interval of length $\ell^{-1/2}$. Blow-up at a maximum point there, with the scale $1/\ell$ along the great circle and $\ell^{-1/2}$ across it, gives an entire function $F(\xi,\eta)$, and "$V$ constant" becomes: all integrals of $(\partial_\xi F)^2$ over the hyperplanes $\xi=-a-b\cdot\eta$ vanish. Hence $F=0$, a contradiction. So the slope is bounded. This is (S); it holds for approximate solutions, for convex bodies (the cubic errors are negligible at the chosen level) and uniformly for $\tau\to\infty$.
2. Solutions that are holomorphic on the whole quadric are polynomials (bounded slope at all levels), and polynomial solutions are linear (highest degree on the null cone).
3. Order of the rotation to infinity: compactness gives a limit that is invariant under all rotations of the plane $E$; then $V=0$ on $E$, so $V\equiv0$ and the limit is linear.
4. Theorem 15: slices parallel to $E$. Theorem 14: Gaussian random spherical harmonics of high degree and a perturbation of the Minkowski problem. Theorem 16: Theorem 15, compactness and Theorem 10. Theorems 29–31: compactness with 1 and 2.

# Part 0. Tools

**0.1. The quadric and the levels.** Let $d\ge3$, $z\cdot w=\sum z_iw_i$ (bilinear), $|z|^2=\sum|z_i|^2$, $S=S^{d-1}$, $Q=\{z\in\mathbb C^d:z\cdot z=1\}$. If $z=x+iv\in Q$ ($x,v$ real), then $|x|^2-|v|^2=1$, $x\cdot v=0$. The *level* $\tau(z)\ge0$ is defined by $|\operatorname{Im}z|=\sinh\tau(z)$; so $|z|^2=\cosh2\tau(z)$, $Q_\rho=\{\tau(z)<\rho\}$, and $\overline Q_\tau=\{\tau(z)\le\tau\}$ is compact. For an orthonormal pair $a,b\in\mathbb R^d$ and $w\in\mathbb C$ put $\gamma_{a,b}(w)=\cos w\,a+\sin w\,b\in Q$. As $\operatorname{Im}\gamma_{a,b}(x+iy)=\sinh y\,(-\sin x\,a+\cos x\,b)$,

(0.1) $\tau(\gamma_{a,b}(w))=|\operatorname{Im}w|$, and every $z\in Q$ is $\gamma_{a,b}(i\tau(z))$ for some pair ($a=x/|x|$, $b=v/|v|$; $b$ arbitrary if $v=0$).

$\mathcal O(Q_\rho)$ is the set of holomorphic functions on $Q_\rho$. If $\varphi\in\mathcal O(Q_\rho)$ vanishes on $S$, then $\varphi=0$ (all $\varphi\circ\gamma_{a,b}$ vanish on $\mathbb R$, use (0.1)). For $v\cdot z=0$ let $\partial_v\varphi(z)=d\varphi(z)[v]$. If $z,v\in S$, then $\partial_v\varphi(z)=\frac{d}{dw}\varphi(\gamma_{z,v}(w))|_{w=0}$, so by Cauchy and (0.1)

(0.2) $|\partial_v\varphi(z)|\le t^{-1}\max_{\overline Q_t}|\varphi|$ for $z,v\in S$, $z\perp v$, $0<t<\rho$.

**0.2. Rotations by complex angles.** For $t\in\mathbb C$ let $g_t$ be the linear map with $g_te_1=\cos t\,e_1+\sin t\,e_d$, $g_te_d=-\sin t\,e_1+\cos t\,e_d$, $g_te_i=e_i$ for $1<i<d$. It preserves $z\cdot w$ and $Q$, $g_tg_s=g_{t+s}$, and $g_t\gamma_{e_1,e_d}(w)=\gamma_{e_1,e_d}(w+t)$. Write $y=(y_1,y',y_d)$, $y'\in\mathbb C^{d-2}$. The first and last coordinates of $g_{i\tau}y$ are $y_1\cosh\tau-iy_d\sinh\tau$ and $iy_1\sinh\tau+y_d\cosh\tau$; hence for $\tau\ge0$

(0.3) $|g_{i\tau}y|^2=(|y_1|^2+|y_d|^2)\cosh2\tau+2\sinh2\tau\,\operatorname{Im}(\bar y_1y_d)+|y'|^2\le e^{2\tau}|y|^2$.

Let $\tau>0$, $y\in Q$, $\sigma=\tau(g_{i\tau}y)$. Then $\cosh2\sigma=|g_{i\tau}y|^2$, and since $\cosh$ is convex, $\sigma-\tau\le(\cosh2\sigma-\cosh2\tau)/(2\sinh2\tau)$. This gives:

(0.4) if $y\in S$: $\sigma\le\tau-\frac12\tanh\tau\,|y'|^2$. [By (0.3) $\cosh2\sigma=\cosh2\tau-2\sinh^2\tau|y'|^2$.]

(0.5) if $|\operatorname{Im}y|\le\kappa\le1$: $\sigma\le\tau+\frac52\coth(2\tau)\kappa$. [Let $y=x+iv$; $|y|^2=1+2|v|^2$, $\operatorname{Im}(\bar y_1y_d)=x_1v_d-v_1x_d\le|x||v|\le\sqrt2\kappa$, so $\cosh2\sigma\le(1+2\kappa^2)\cosh2\tau+2\sqrt2\kappa\sinh2\tau$; $1+\sqrt2<\frac52$.]

(0.6) always: $\sigma\le\tau+\operatorname{Im}y_d+|y_1-1||y_d|+\coth(2\tau)(|y_d|^2+|y'|^2)$. [$|y_1|^2\le1+|y_d|^2+|y'|^2$ and $\operatorname{Im}(\bar y_1y_d)\le\operatorname{Im}y_d+|y_1-1||y_d|$.]

(0.7) if $y,v\in S$, $y\perp v$, $|t|\le\frac12$ and $p=\gamma_{y,v}(t)$: $\tau(g_{i\tau}p)\le\tau-\frac12\tanh\tau\,|y'|^2+6\coth(2\tau)|t|$. [$|p-y|\le e^{|t|}-1\le2|t|$, $|p|\le e^{|t|}\le2$, so $|g_{i\tau}p|^2-|g_{i\tau}y|^2\le e^{2\tau}(|p|+|y|)|p-y|\le2\cosh2\tau\cdot3\cdot2|t|$.]

(0.8) if $y\in S$, $t\in\mathbb C$: $\tau(g_ty)\le|\operatorname{Im}t|$. [$g_t=g_{i\operatorname{Im}t}g_{\operatorname{Re}t}$, (0.4), and complex conjugation if $\operatorname{Im}t<0$.]

**0.3. Convexity.** Let $0\ne\varphi\in\mathcal O(Q_\rho)$, $m(\tau)=m_\varphi(\tau)=\max_{\overline Q_\tau}|\varphi|$ for $0\le\tau<\rho$, so $m(0)=\max_S|\varphi|>0$. *The function $\log m$, extended evenly to $(-\rho,\rho)$, is convex; so $\log m$ is non-decreasing on $[0,\rho)$, its right derivative $\Lambda=\Lambda_\varphi$ is finite, $\ge0$, non-decreasing, and $\log m(\tau_2)-\log m(\tau_1)=\int_{\tau_1}^{\tau_2}\Lambda$.*

Proof. For an orthonormal pair, $\varphi\circ\gamma_{a,b}$ is holomorphic and $2\pi$-periodic in the strip $|\operatorname{Im}w|<\rho$, so by the three lines theorem $y\mapsto\log\max_x|\varphi(\gamma_{a,b}(x+iy))|$ is convex (or $\equiv-\infty$). By (0.1) the supremum of these functions over all pairs is $\log\widetilde m(|y|)$, $\widetilde m(\tau)=\max_{\tau(z)=\tau}|\varphi|$. A supremum of convex functions is convex; $\widetilde m(|\cdot|)$ is even, hence non-decreasing on $[0,\rho)$, hence $\widetilde m=m$. In particular $m(\tau)$ is attained at a point of level exactly $\tau$. $\square$

If $\varphi$ is a polynomial of degree $\le D$, then $\varphi\circ\gamma_{a,b}$ is a trigonometric polynomial of degree $\le D$, and by Bernstein

(0.9) $m_\varphi(\tau)\le e^{D\tau}m_\varphi(0)$.

**0.4. The form $V$ for complex functions.** For a function $\psi$ that is holomorphic in a neighbourhood of $S$ in $Q$ (values in $\mathbb C$) and $e\in S$ let
$$V_\psi(e)=\int_{C_e}(\partial_e\psi)^2d\sigma-\frac1{|C|}\Big(\int_{C_e}\partial_e\psi\,d\sigma\Big)^2$$
(no absolute values). For real $\psi$ this is the $V_\psi$ of the statements. If $g\in SO(d)$, then $V_{\psi\circ g}(e)=V_\psi(ge)$.

**Lemma 0.** *Let $\varphi,r\in\mathcal O(Q_\rho)$, $c\in\mathbb C$ and $V_\varphi(e)=c+r(e)$ for $e\in S$. Then $V_{\varphi\circ kg_{i\tau}}(e)=c+r(kg_{i\tau}e)$ for all $e\in S$, $k\in SO(d)$, $0\le\tau<\rho$.*

Proof. For $|\operatorname{Im}t|<\rho$ the map $kg_t$ sends $S$ into $\overline Q_{|\operatorname{Im}t|}\subset Q_\rho$ by (0.8). So $\varphi\circ kg_t$ is defined near $S$, and $t\mapsto\varphi(kg_t\theta)$, $t\mapsto\partial_e(\varphi\circ kg_t)(\theta)$ and $t\mapsto r(kg_te)$ are holomorphic in the strip and continuous in $(t,\theta)$. Hence $t\mapsto V_{\varphi\circ kg_t}(e)-c-r(kg_te)$ is holomorphic in the strip; it vanishes for real $t$. So it vanishes for $t=i\tau$. $\square$

# Part 1. Growth lemma and blow-up

**Lemma 1 (choice of a level).** *Let $0<t_0<t_1<\rho$, $0\ne\varphi\in\mathcal O(Q_\rho)$, $\Lambda(t_0)\ge49(t_1-t_0)^{-2}$. There are $\ell\ge\Lambda(t_0)$ and $\tau$ such that with $s=\ell^{-1/2}$: $[\tau-s,\tau+s]\subset[t_0,t_1]$ and $\ell\le\Lambda\le2\ell$ on $[\tau-s,\tau+s]$. Hence*

(1.1) $m(\tau+x)\le e^{2\ell x}m(\tau)$, $m(\tau-x)\le e^{-\ell x}m(\tau)$ *for $0\le x\le s$; and $m(\sigma)\le e^{-\sqrt\ell}m(\tau)$ for $0\le\sigma\le\tau-s$.*

Proof. Let $\sigma_0=t_0$, $\lambda_i=\Lambda(\sigma_i)$. If $\Lambda(\sigma_i+2\lambda_i^{-1/2})>2\lambda_i$, put $\sigma_{i+1}=\sigma_i+2\lambda_i^{-1/2}$. As long as this goes on, $\lambda_i\ge2^i\lambda_0$, and all points $\sigma_i+2\lambda_i^{-1/2}$ are at most $t_0+2\lambda_0^{-1/2}\sum_{i\ge0}2^{-i/2}<t_0+7\lambda_0^{-1/2}\le t_1$. Since $\lambda_i\le\Lambda(t_1)<\infty$, the process stops at some $i$. Take $\ell=\lambda_i$, $\tau=\sigma_i+s$. Now integrate $\Lambda$ and use that $m$ is non-decreasing. $\square$

**Lemma 2 (injectivity).** *Let $n\ge1$, $G$ continuous on $\mathbb R\times\mathbb R^n$, $|G(\xi,\eta)|\le Ce^{-c|\eta|^2}$, and $\int_{\mathbb R^n}G(-a-b\cdot\eta,\eta)\,d\eta=0$ for all $a\in\mathbb R$, $b\in\mathbb R^n$. Then $G(\xi,\eta)$ does not depend on $\xi$.*

Proof. Let $\Psi\in C_c^\infty(\mathbb R\times\mathbb R^n)$ have support in $\{\lambda\ne0\}$. With $\mu=\lambda b$,
$$\widehat\Psi(\xi,\eta)=\iint\Psi(\lambda,\mu)e^{-i\lambda\xi-i\mu\cdot\eta}d\lambda d\mu=\int_{\mathbb R^n}k_b(\xi+b\cdot\eta)\,db,\quad k_b(x)=\int|\lambda|^n\Psi(\lambda,\lambda b)e^{-i\lambda x}d\lambda .$$
The function $(\lambda,b)\mapsto|\lambda|^n\Psi(\lambda,\lambda b)$ is smooth with compact support, so $|k_b(x)|\le C(1+|x|)^{-2}$ and $k_b=0$ for large $|b|$. By Fubini and the substitution $\xi=-a-b\cdot\eta$
$$\iint G\widehat\Psi=\int db\int da\,k_b(-a)\int G(-a-b\cdot\eta,\eta)d\eta=0 .$$
So the Fourier transform of the bounded function $G$ is supported in $\{\lambda=0\}$. For $h\in\mathcal S(\mathbb R^n)$ the bounded continuous function $g_h(\xi)=\int G(\xi,\eta)h(\eta)d\eta$ has a Fourier transform supported in $\{0\}$ (approximate the inverse transform of $h$ in $\mathcal S$ by functions with compact support). So $g_h$ is a polynomial, and being bounded it is constant. As $h$ is arbitrary, $G(\xi,\eta)=G(0,\eta)$. $\square$

**Proposition 3 (blow-up).** *Let $t_0>0$, and for $j=1,2,\dots$ let $\rho_j>t_0$, $0\ne\varphi_j\in\mathcal O(Q_{\rho_j})$, $m_j=m_{\varphi_j}$, $\tau_j\ge t_0$, $\ell_j\to\infty$, $s_j=\ell_j^{-1/2}$, $[\tau_j-s_j,\tau_j+s_j]\subset(0,\rho_j)$, and suppose (1.1) with $m_j,\tau_j,\ell_j,s_j$. Let $\mu_j=m_j(\tau_j)$. Choose $z_j$ with $\tau(z_j)=\tau_j$, $|\varphi_j(z_j)|=\mu_j$, write $z_j=\gamma_{a,b}(i\tau_j)$ and choose $k_j\in SO(d)$ with $k_je_1=a$, $k_je_d=b$; so $z_j=k_jg_{i\tau_j}e_1$. Let $\psi_j=\varphi_j\circ k_jg_{i\tau_j}$. Then the following two relations cannot both hold for $j\to\infty$:*

(1.2) $\sup_{e\in S}\big|\int_{C_e}\psi_jd\sigma\big|=o\big(\ell_j^{-(d-2)/2}\mu_j\big)$, 

(1.3) $\sup_{e\in S}|V_{\psi_j}(e)|=o\big(\ell_j^{2-(d-2)/2}\mu_j^2\big)$.

*(The numbers $\tau_j$ and $\rho_j$ need not be bounded. If all $\varphi_j$ are odd, then (1.2) is trivially true.)*

Proof. Let $c_0=\coth2t_0$, $c_1=\frac12\tanh t_0$; then $\coth2\tau_j\le c_0$, $\frac12\tanh\tau_j\ge c_1$. Note $\tau(k_jz)=\tau(z)$.

*Step 1 (bounds on $S$).* Let $E_j(y)=\exp(-\min(c_1\ell_j|y'|^2,\sqrt{\ell_j}))$. For $y,e\in S$, $e\perp y$ and large $j$

(1.4) $|\psi_j(y)|\le\mu_jE_j(y)$, $|\partial_e\psi_j(y)|\le e^{12c_0}\ell_j\mu_jE_j(y)$.

The first follows from (0.4) and (1.1). For the second, Cauchy on $|t|=1/\ell_j$ gives $|\partial_e\psi_j(y)|\le\ell_j\max_{|t|=1/\ell_j}|\psi_j(\gamma_{y,e}(t))|$, and by (0.7) the level of $g_{i\tau_j}\gamma_{y,e}(t)$ is at most $\tau_j+x$, $x=-c_1|y'|^2+6c_0/\ell_j$. If $x\ge0$, then $m_j(\tau_j+x)\le e^{2\ell_jx}\mu_j$; if $-s_j\le x\le0$, it is $\le e^{\ell_jx}\mu_j$; if $x<-s_j$, it is $\le e^{-\sqrt{\ell_j}}\mu_j$. In all cases it is $\le e^{12c_0}\mu_jE_j(y)$.

*Step 2 (limit functions).* For $(\xi,\eta)\in\mathbb C\times\mathbb C^{d-2}$ let $Y_j(\xi,\eta)=\big(\sqrt{1-\xi^2/\ell_j^2-\eta\cdot\eta/\ell_j},\ \eta/\sqrt{\ell_j},\ \xi/\ell_j\big)\in Q$ (principal root; defined on $|\xi|,|\eta|\le R$ for $j\ge j(R)$), and $F_j^\pm(\xi,\eta)=\psi_j(\pm Y_j(\xi,\eta))/\mu_j$. By (0.6), and since $\tau(-z)=\tau(z)$, the level of $g_{i\tau_j}(\pm Y_j)$ is at most $\tau_j+X_j/\ell_j$ with $X_j=\operatorname{Im}\xi+c_0|\eta|^2+o_R(1)$. For large $j$ we have $|X_j|\le\sqrt{\ell_j}$, so $\psi_j(\pm Y_j)$ is defined and $|F_j^\pm|\le\max(e^{X_j},e^{2X_j})$ by (1.1). By Montel we may pass to a subsequence with $F_j^\pm\to F^\pm$ locally uniformly on $\mathbb C^{d-1}$; $F^\pm$ are entire,

(1.5) $|F^+(0,0)|=1$, $|F^\pm(\xi,\eta)|\le\max(e^X,e^{2X})$, $X=\operatorname{Im}\xi+c_0|\eta|^2$, $(\xi,\eta)\in\mathbb C^{d-1}$,

and by (1.4) $|F^\pm(\xi,\eta)|\le e^{-c_1|\eta|^2}$ for real $(\xi,\eta)$.

*Step 3 (the relations in the limit).* Fix $a\in\mathbb R$, $b\in\mathbb R^{d-2}$ and let $e_j=n_j^{-1}(a/\ell_j,\,b/\sqrt{\ell_j},\,1)\in S$, $n_j\to1$. For large $j$ the part $|y'|\le\frac12$ of $C_{e_j}=\{y\in S:y\cdot e_j=0\}$ consists of two graphs over $\{|y'|\le\frac12\}$, one with $y_1>0$ and its image under $y\mapsto-y$; there $d\sigma=J_j(y')dy'$, $J_j\le4$ and $J_j(y')\to(1-|y'|^2)^{-1/2}$ uniformly. With $y'=\eta/\sqrt{\ell_j}$ the points of the first graph are $Y_j(\xi_j(\eta),\eta)$, $\xi_j(\eta)=\ell_jy_d=-(ay_1+b\cdot\eta)\to-a-b\cdot\eta$, and those of the second are $-Y_j(\xi_j(\eta),\eta)$. The rest of $C_{e_j}$, where $|y'|>\frac12$, contributes by (1.4) at most $C\mu_j\varepsilon_j$ to $\int\psi_j$ and at most $C\ell_j^2\mu_j^2\varepsilon_j$ to $\int(\partial_{e_j}\psi_j)^2$, $\varepsilon_j=e^{-\min(c_1\ell_j/4,\sqrt{\ell_j})}$; this is negligible, since $\varepsilon_j$ is smaller than every power of $\ell_j$. On $|\eta|\le\frac12\sqrt{\ell_j}$ we have $E_j\le e^{-c_1|\eta|^2}+e^{-\sqrt{\ell_j}}$, and $\int_{|\eta|\le\sqrt{\ell_j}/2}e^{-\sqrt{\ell_j}}d\eta\to0$. So by (1.4) dominated convergence applies:

(1.6) $\ell_j^{(d-2)/2}\mu_j^{-1}\int_{C_{e_j}}\psi_jd\sigma\to\int_{\mathbb R^{d-2}}(F^++F^-)(-a-b\cdot\eta,\eta)\,d\eta$.

Near $\pm e_1$ we have $\psi_j(y)=\mu_jF_j^\pm(\pm\ell_jy_d,\pm\sqrt{\ell_j}y')$, hence
$$\partial_{e_j}\psi_j(\pm Y_j(\xi,\eta))=\pm\frac{\mu_j}{n_j}\big(\ell_j\partial_\xi F_j^\pm+b\cdot\partial_\eta F_j^\pm\big)(\xi,\eta),$$
so $(\ell_j\mu_j)^{-1}\partial_{e_j}\psi_j(\pm Y_j(\xi_j(\eta),\eta))\to\pm\partial_\xi F^\pm(-a-b\cdot\eta,\eta)$, and, again by (1.4) and dominated convergence,

(1.7) $\ell_j^{(d-2)/2-2}\mu_j^{-2}\int_{C_{e_j}}(\partial_{e_j}\psi_j)^2d\sigma\to\int_{\mathbb R^{d-2}}\big[(\partial_\xi F^+)^2+(\partial_\xi F^-)^2\big](-a-b\cdot\eta,\eta)\,d\eta$.

By (1.4) also $|\int_{C_{e_j}}\partial_{e_j}\psi_jd\sigma|^2\le C\ell_j^2\mu_j^2\ell_j^{-(d-2)}=o(\ell_j^{2-(d-2)/2}\mu_j^2)$, because $d\ge3$.

*Step 4 (conclusion).* Suppose (1.2) and (1.3). By (1.6) and (1.7)
$$\int G_1(-a-b\cdot\eta,\eta)d\eta=0,\quad\int G_2(-a-b\cdot\eta,\eta)d\eta=0\quad(a\in\mathbb R,\ b\in\mathbb R^{d-2}),$$
$G_1=F^++F^-$, $G_2=(\partial_\xi F^+)^2+(\partial_\xi F^-)^2$. For real $(\xi,\eta)$ we have $|G_1|\le2e^{-c_1|\eta|^2}$ and, by (1.4) in the limit, $|G_2|\le Ce^{-2c_1|\eta|^2}$. [For real $(\xi,\eta)$ choose $a,b$ with $\xi=-a-b\cdot\eta$; the pointwise limit before (1.7) and (1.4) give $|\partial_\xi F^\pm(\xi,\eta)|\le e^{12c_0}e^{-c_1|\eta|^2}$.] By Lemma 2 with $n=d-2\ge1$, $G_1$ and $G_2$ do not depend on real $\xi$, and since they are entire, they do not depend on $\xi\in\mathbb C$.

For fixed $\eta$ let $\operatorname{Im}\xi\to-\infty$. By (1.5) $F^\pm(\xi,\eta)\to0$, and by Cauchy on $|\xi'-\xi|=1$ also $\partial_\xi F^\pm(\xi,\eta)\to0$. So $G_1=0$, that is $F^-=-F^+$, and $G_2=0$, that is $2(\partial_\xi F^+)^2=0$. So $F^+$ does not depend on $\xi$, and since it tends to $0$ for $\operatorname{Im}\xi\to-\infty$, $F^+=0$. This contradicts $|F^+(0,0)|=1$. $\square$

# Part 2. The a priori estimate (S) and entire solutions

**Proposition 4.** *Let $0<t_0<\rho$, $\eta_0<\infty$, let $\varphi_j\in\mathcal O(Q_\rho)$ be odd and $\ne0$, and $V_{\varphi_j}=c_j+r_j$ on $S$ with constants $c_j$ and $r_j\in\mathcal O(Q_\rho)$, $\sup_{Q_\rho}|r_j|\le\eta_0\,(\sup_S|\varphi_j|)^2$. Then $\sup_j\Lambda_{\varphi_j}(t_0)<\infty$.*

Proof. Otherwise $\Lambda_{\varphi_j}(t_0)\to\infty$ for a subsequence. Let $t_1=\frac12(t_0+\rho)$ and take $\tau_j,\ell_j\ge\Lambda_{\varphi_j}(t_0)\to\infty$ from Lemma 1; all assumptions of Proposition 3 hold ($\rho_j=\rho$). As $\varphi_j(-z)=-\varphi_j(z)$ on $Q_\rho$, $\psi_j$ is odd and (1.2) is trivial. For (1.3): by Lemma 0, $V_{\psi_j}(e)=c_j+r_j(k_jg_{i\tau_j}e)$. Since $t_0\le\tau_j-s_j$, (1.1) gives $m_j(\sigma)\le e^{-\sqrt{\ell_j}}\mu_j$ for $\sigma\le t_0$. So $|r_j|\le\eta_0m_j(0)^2\le\eta_0e^{-2\sqrt{\ell_j}}\mu_j^2$. For one $e\in S$, by (0.2) with $t=t_0/2$,
$$|c_j|\le|V_{\varphi_j}(e)|+|r_j(e)|\le2|C|(2/t_0)^2m_j(t_0/2)^2+\eta_0m_j(0)^2\le C(t_0,\eta_0,d)\,e^{-2\sqrt{\ell_j}}\mu_j^2 .$$
So (1.3) holds, a contradiction to Proposition 3. $\square$

**Corollary (statement (S)).** *Let $0<t<\rho$. There is $B=B(t,\rho,d)$ with $\sup_{Q_t}|\varphi|\le B\sup_S|\varphi|$ for every odd $\varphi\in\mathcal O(Q_\rho)$ with constant $V_\varphi$.*

Proof. $\log(m(t)/m(0))=\int_0^t\Lambda\le t\Lambda(t)$, and by Proposition 4 with $r_j=0$, $t_0=t$, the numbers $\Lambda_\varphi(t)$ of all these functions $\varphi\ne0$ are bounded. $\square$

**Facts on null vectors.** A vector $n\in\mathbb C^d$, $n\ne0$, $n\cdot n=0$ is $n=\lambda(a+ib)$ with $\lambda>0$ and $a,b$ orthonormal. The functions $\theta\mapsto(\theta\cdot n)^k$ belong to the complexified space $H_k$ and span it ($H_k$ is irreducible under $SO(d)$, $d\ge3$). If $p\in H_k$ is extended as a homogeneous harmonic polynomial to $\mathbb C^d$ and $n$ is null, then $p(n)=c_{k,d}\int_Sp(\theta)(\theta\cdot n)^kd\theta$ with $c_{k,d}\ne0$: in the reproducing kernel of $H_k$, a multiple of $\sum_ic_i(\theta\cdot x)^{k-2i}(\theta\cdot\theta)^i(x\cdot x)^i$, only the term $i=0$ survives for $x=n$. So a $p\in H_k$ that vanishes at all null vectors is $0$.

**Proposition 5.** *Let $\varphi$ be odd and holomorphic on the whole quadric $Q$, with $V_\varphi$ constant on $S$. Then $\varphi$ is linear, $\varphi(z)=\beta\cdot z$.*

Proof. Let $\varphi\ne0$, $m=m_\varphi$, $\Lambda=\Lambda_\varphi$ on $[0,\infty)$, $V_\varphi=c$.

*Step 1: $\Lambda$ is bounded.* If not, $\Lambda(\tau)\to\infty$. For large $j\in\mathbb N$ apply Lemma 1 with $t_0=j$, $t_1=j+1$: we get $\tau_j\in[j,j+1]$, $\ell_j\ge\Lambda(j)\to\infty$ with (1.1). Apply Proposition 3 with $\varphi_j=\varphi$, $\rho_j=j+2$ and $1$ instead of $t_0$. (1.2) holds as $\varphi$ is odd. By Lemma 0, $V_{\psi_j}=c$, and by (1.1) $\mu_j\ge e^{\sqrt{\ell_j}}m(0)$, so $|c|=o(\ell_j^{2-(d-2)/2}\mu_j^2)$ and (1.3) holds. This contradicts Proposition 3.

*Step 2: $\varphi$ is a polynomial.* Let $\Lambda\le D$, so $m(T)\le m(0)e^{DT}$. Let $k>D$, let $a,b$ be orthonormal, $\zeta(\theta)=\theta\cdot(a-ib)$, and let $g_t$ now be the rotation by the angle $t\in\mathbb C$ in the oriented plane $(a,b)$. Then $\zeta(g_t\theta)=e^{-it}\zeta(\theta)$. For real $t$, $\int_S\varphi\,\zeta^kd\theta=e^{-ikt}\int_S\varphi(g_t\theta)\zeta(\theta)^kd\theta$ by rotation invariance. The right side is holomorphic in $t\in\mathbb C$, so the equality holds for $t=-iT$, $T>0$. As $g_{-iT}S\subset\overline Q_T$ and $|\zeta|\le1$ on $S$,
$$\Big|\int_S\varphi\,\zeta^kd\theta\Big|\le e^{-kT}|S|\,m(T)\le|S|m(0)e^{-(k-D)T}\to0\quad(T\to\infty).$$
So $\varphi$ is orthogonal to $H_k$ for all $k>D$; hence $\varphi=\sum_{k\le D}\varphi_k$, $\varphi_k\in H_k$, $k$ odd, on $S$ and therefore on $Q$ (the $\varphi_k$ extended as homogeneous harmonic polynomials).

*Step 3: the degree is one.* Let $L$ be the largest $k$ with $\varphi_k\ne0$, and suppose $L\ge2$. Let $h\in SO(d)$, $n=h(e_1+ie_d)$. By 0.2, for $y\in S$,
$$hg_{i\tau}y=\tfrac12e^\tau(y_1-iy_d)\,n+O(1)\qquad(\tau\to\infty),$$
where the remainder is linear in $y$ with bounded coefficients. Hence $e^{-L\tau}\varphi(hg_{i\tau}y)\to2^{-L}\varphi_L(n)(y_1-iy_d)^L$; all these functions are polynomials in $y$ of degree $\le L$ and the coefficients converge, so the convergence holds together with the derivatives. By Lemma 0, $V_{e^{-L\tau}\varphi\circ hg_{i\tau}}(e_d)=e^{-2L\tau}c\to0$. So $\varphi_L(n)^2\,V_{Y}(e_d)=0$ for $Y(y)=(y_1-iy_d)^L$. On $C_{e_d}=\{y_d=0\}$ we have $\partial_{e_d}Y=-iLy_1^{L-1}$ and
$$V_Y(e_d)=-L^2\Big[\int_{C_{e_d}}y_1^{2L-2}d\sigma-\frac1{|C|}\Big(\int_{C_{e_d}}y_1^{L-1}d\sigma\Big)^2\Big]<0,$$
because $y_1^{L-1}$ is not constant on $C_{e_d}$. So $\varphi_L(n)=0$ for all $n=h(e_1+ie_d)$, hence for all null vectors, and $\varphi_L=0$, a contradiction. So $L=1$. $\square$

# Part 3. Theorem 9

**Lemma 6.** *Let $\varphi\in C^1(S)$ be real. (a) If $V_\varphi\equiv0$, then $\varphi(\theta)=\beta\cdot\theta+$ const. (b) If $V_\varphi$ is constant and $\varphi$ is invariant under all rotations of a two-dimensional plane $E$ (identity on $E^\perp$), then $\varphi(\theta)=\beta\cdot\theta+$ const.*

Proof. (a) By the equality case of Cauchy–Schwarz, for every $u\in S$ the continuous function $\theta\mapsto\partial_u\varphi(\theta)$ is constant on $C_u$; let $c(u)$ be its value, and $c(\lambda u)=\lambda c(u)$ for $\lambda\ge0$. For fixed $\theta\in S$ and $u\in S\cap\theta^\perp$ we have $c(u)=\langle\nabla\varphi(\theta),u\rangle$, so $c$ is linear on the hyperplane $\theta^\perp$. Since $d\ge3$, any two vectors lie in a common hyperplane $\theta^\perp$. So $c$ is additive and homogeneous on $\mathbb R^d$: $c(x)=\langle\beta,x\rangle$. Then $\nabla\varphi(\theta)$ is the orthogonal projection of $\beta$ to $\theta^\perp$, which is the gradient of $\theta\mapsto\langle\beta,\theta\rangle$ on $S$. So $\varphi-\langle\beta,\cdot\rangle$ is constant.

(b) Let $u\in E\cap S$ and let $v\in E\cap S$ be orthogonal to $u$. A point $\theta\in C_u$ is $\theta=xv+y$ with $y\in E^\perp$. The rotations of $E$ move $\theta$ with the velocity $\pm xu$, and $\varphi$ is constant along this motion, so $x\,\partial_u\varphi(\theta)=0$. The points with $x\ne0$ are dense in $C_u$, so $\partial_u\varphi=0$ on $C_u$ and $V_\varphi(u)=0$. As $V_\varphi$ is constant, $V_\varphi\equiv0$; use (a). $\square$

For $\varphi\in C(S)$ let $P_1\varphi(\theta)=\langle\beta,\theta\rangle$, $\beta=\frac d{|S|}\int_S\varphi(\theta)\theta\,d\theta$, be the orthogonal projection to the linear functions. Adding a linear function does not change $V$: $\partial_u\langle\beta,\cdot\rangle=\langle\beta,u\rangle$ is constant on $C_u$.

**Theorem 9 (proved).** *For every $d\ge3$, $\rho>0$ there is $n_0$ such that every real odd $\varphi\in\mathcal O(Q_\rho)$ with constant $V_\varphi$ that is invariant under a rotation of order $n\ge n_0$ in some plane is linear.*

Proof. Otherwise there are $n_j\to\infty$, planes $E_j$ and real odd non-linear $\varphi_j\in\mathcal O(Q_\rho)$ with constant $V_{\varphi_j}$, invariant under the rotation $R_j$ of order $n_j$ in $E_j$. $Q_\rho$ is invariant under $O(d)$, so we may assume $E_j=E$ (compose $\varphi_j$ with elements of $SO(d)$). $P_1$ commutes with $R_j$; so we may subtract $P_1\varphi_j$ (it is holomorphic on $Q$, odd, $R_j$-invariant) and assume $P_1\varphi_j=0$; still $\varphi_j\ne0$. Finally let $\sup_S|\varphi_j|=1$. By (S) with $t=\rho/2$, $|\varphi_j|\le B$ on $Q_{\rho/2}$. By Montel a subsequence converges locally uniformly on $Q_{\rho/2}$ to $\varphi$, and by (0.2) (applied to differences) in $C^1(S)$. So $\varphi$ is real, odd, $\sup_S|\varphi|=1$, $P_1\varphi=0$, and $V_\varphi=\lim V_{\varphi_j}$ is constant.

Let $R^\alpha$ be the rotation of $E$ by the angle $\alpha$. There are integers $q_j$ with $2\pi q_j/n_j\to\alpha$, and $\varphi_j(R_j^{q_j}\theta)=\varphi_j(\theta)$ gives $\varphi(R^\alpha\theta)=\varphi(\theta)$. By Lemma 6(b) and since $\varphi$ is odd, $\varphi$ is linear; so $\varphi=P_1\varphi=0$, a contradiction. $\square$

# Part 4. Theorem 10 and Corollary 11

**4.1. Sections and projections in terms of the radial function.** Let $e\in S$, $\omega\in C_e$. For a (complex) function $\psi$ defined near $S$ put $\chi_\omega(\beta)=\psi(\gamma_{\omega,e}(\beta))=\psi(\cos\beta\,\omega+\sin\beta\,e)$ and
$$R_\omega(\beta)=(1+\chi_\omega(\beta))\cos\beta,\qquad s_\omega(\beta)=(1+\chi_\omega(\beta))\sin\beta .$$
If $1+\psi$ is the radial function of a body $K$, then $\{R_\omega(\beta)\omega+s_\omega(\beta)e:|\beta|\le\frac\pi2\}$ is the part of $\partial K$ in the half-plane $\{R\omega+se:R\ge0\}$. We have $\chi_\omega(0)=\psi(\omega)$, $\chi_\omega'(0)=\partial_e\psi(\omega)$.

*Complex case.* Let $0<\kappa\le1$, $N_\kappa=\{y\in Q:|\operatorname{Im}y|<\kappa\}$, $\psi$ holomorphic on $N_\kappa$, $|\psi|\le\mu$, $\nu=384\kappa^{-3}\mu$. As $\sinh(3\kappa/4)<\kappa$, $\chi_\omega$ is holomorphic on $|\operatorname{Im}\beta|\le\frac34\kappa$, and Cauchy gives $|\chi_\omega^{(i)}|\le\nu$ for $|\operatorname{Im}\beta|\le\frac\kappa2$, $0\le i\le3$. *Real case.* $\psi=q\in C^3(S)$ real, and $\nu>0$ is a bound for $|\chi_\omega^{(i)}(\beta)|$, $i\le3$, for all $e,\omega$ and all real $\beta$; put $\kappa=1$ and read the discs below as real intervals.

Let $\nu\le c_*\kappa$, $c_*=c_*(d)$ small; $O(\cdot)$ has constants depending only on $d$.

(P) $R_\omega'(\beta)=0$ means $\beta=\arctan\frac{\chi_\omega'(\beta)}{1+\chi_\omega(\beta)}$. The right side is a contraction of $\{|\beta|\le2\nu\}$ into itself; let $\beta_\omega^*$ be its fixed point and $\mathcal P(\psi;e)=\frac1{d-1}\int_{C_e}R_\omega(\beta_\omega^*)^{d-1}d\sigma(\omega)$.

(M) For $|s|\le\frac\kappa8$, $s_\omega(\beta)=s$ means $\beta=\arcsin\frac s{1+\chi_\omega(\beta)}$; the right side is a contraction of $\{|\beta|\le\frac\kappa2\}$ into itself; let $\beta_\omega(s)$ be its fixed point, $A(s)=\frac1{d-1}\int_{C_e}R_\omega(\beta_\omega(s))^{d-1}d\sigma(\omega)$ and $\mathcal M(\psi;e)=A(s^*)$, where $s^*$ is a zero of $A'$ in $\{|s|<2\nu\}$ (it exists, and in the complex case it is unique, see below).

**Lemma 7.** *There are $c_*,C_*>0$ depending only on $d$ such that for $\nu\le c_*\kappa$ and all $e\in S$*

(4.1) $|\mathcal P(\psi;e)-\kappa_{d-1}-\int_{C_e}\psi\,d\sigma|\le C_*\nu^2$, 

(4.2) $|\mathcal P(\psi;e)-\mathcal M(\psi;e)-\frac12V_\psi(e)|\le C_*\nu^3$.

*(b) If $K$ is a convex body with $0\in\operatorname{int}K$ and radial function $1+q$, $q\in C^3(S)$, $\nu\le c_*$, then $P_K(e)=\mathcal P(q;e)$ and $M_K(e)=\mathcal M(q;e)$. (In the real case $A(s^*)$ does not depend on the choice of the zero $s^*$, see the proof.) (c) If $\psi_t$ satisfies the assumptions of the complex case with fixed $\kappa,\mu$ for all $t$ in an open set $D\subset\mathbb C$, and $\psi_t(y)$ is holomorphic in $(t,y)\in D\times N_\kappa$, then $\mathcal P(\psi_t;e)$ and $\mathcal M(\psi_t;e)$ are holomorphic in $t\in D$.*

Proof. Fix $e$; $\chi=\chi_\omega$; integrals are over $\omega\in C_e$ with $d\sigma$. For $|\beta|\le C\nu$ Taylor's formula gives $\chi(\beta)=\chi(0)+\chi'(0)\beta+O(\nu^3)$ and $\chi'(\beta)=\chi'(0)+O(\nu^2)$.

*$\mathcal P$.* From (P), $\beta^*=\chi'(0)+O(\nu^2)$. So $R(\beta^*)=(1+\chi(0)+\chi'(0)^2)(1-\frac12\chi'(0)^2)+O(\nu^3)=1+\chi(0)+\frac12\chi'(0)^2+O(\nu^3)$. As $|C|/(d-1)=\kappa_{d-1}$,

(4.3) $\mathcal P(\psi;e)=\kappa_{d-1}+\int\chi(0)+\frac12\int\chi'(0)^2+\frac{d-2}2\int\chi(0)^2+O(\nu^3)$,

which contains (4.1).

*$\mathcal M$.* Let $|s|\le2\nu$, $\beta=\beta_\omega(s)$. Then $\sin\beta=s/(1+\chi(\beta))$ gives $\beta=s+O(\nu^2)$, and $R=(1+\chi(\beta))\cos\beta=1+\chi(0)+\chi'(0)s-\frac12s^2+O(\nu^3)$. So

(4.4) $A(s)=\kappa_{d-1}+\int\chi(0)+s\int\chi'(0)-\frac12|C|s^2+\frac{d-2}2\int\chi(0)^2+O(\nu^3)$ for $|s|\le2\nu$.

Moreover $\frac{dR}{ds}=\frac{R'(\beta)}{s'(\beta)}=\frac{\chi'\cos\beta-(1+\chi)\sin\beta}{(1+\chi)\cos\beta+\chi'\sin\beta}=\chi'(0)-s+O(\nu^2)$, hence

(4.5) $A'(s)=\int R^{d-2}\frac{dR}{ds}=\int\chi'(0)-|C|s+O(\nu^2)$ for $|s|\le2\nu$.

The affine function $\int\chi'(0)-|C|s$ has one zero, it lies in $|s|\le\nu$, and on $|s|=2\nu$ its modulus is $\ge|C|\nu$. For small $c_*$, Rouché's theorem (complex case) shows that $A'$ has exactly one zero $s^*$ in $|s|<2\nu$; in the real case $A'(-2\nu)>0>A'(2\nu)$ gives a zero. In both cases $s^*=\frac1{|C|}\int\chi'(0)+O(\nu^2)$, and by (4.4)

(4.6) $\mathcal M(\psi;e)=\kappa_{d-1}+\int\chi(0)+\frac1{2|C|}\big(\int\chi'(0)\big)^2+\frac{d-2}2\int\chi(0)^2+O(\nu^3)$.

(4.3) minus (4.6) is (4.2), since $\chi_\omega'(0)=\partial_e\psi(\omega)$.

*(b)* The projection of $K$ to $e^\perp$ has the radial function $\omega\mapsto\max_{|\beta|\le\pi/2}R_\omega(\beta)$. As $R_\omega(\pm\frac\pi2)=0$, the maximum is at a zero of $R_\omega'$, where $|\tan\beta|\le\nu/(1-\nu)$, so $|\beta|\le2\nu$ and $\beta=\beta_\omega^*$. This is $P_K(e)=\mathcal P(q;e)$. For $|s|\le\frac18$ the point $se$ is in the interior of $K$, so each half-line $\{se+R\omega:R>0\}$ meets $\partial K$ exactly once, and this point belongs to the parameter $\beta_\omega(s)$. So $\operatorname{vol}_{d-1}(K\cap\{\langle x,e\rangle=s\})=A(s)$ for $|s|\le\frac18$. By Brunn–Minkowski the power $\frac1{d-1}$ of the section volume is concave on the interval where it is positive; so its value at any critical point $s^*$ is the maximum, $M_K(e)=A(s^*)$.

*(c)* The fixed points in (P) and (M) are uniform limits of iterates that start at $0$ and are holomorphic in $t$ (and $s$) and continuous in $\omega$. So $\mathcal P(\psi_t;e)$ and $A_t(s)$ are holomorphic in $t$ and $(t,s)$, and $s^*_t=\frac1{2\pi i}\oint_{|s|=2\nu}\frac{sA_t''(s)}{A_t'(s)}ds$. $\square$

*Remark.* If $\psi$ satisfies the assumptions for two pairs $(\kappa,\mu)$, $(\kappa',\mu')$, the two definitions give the same numbers. Let $\nu\le\nu'$. The fixed point in $|\beta|\le2\nu$ also lies in $|\beta|\le2\nu'$, where it is unique. The two functions $A$ agree for $|s|\le\frac18\min(\kappa,\kappa')$ for the same reason, and $2\nu\le2c_*\min(\kappa,\kappa')\le\frac18\min(\kappa,\kappa')$; so the zero $s^*$ for $(\kappa,\mu)$ is also a zero of the other $A'$ in $|s|<2\nu'$, where it is unique. The same holds for a real $q$ that satisfies the real and the complex assumptions.

**Lemma 8.** *(a) For $d\ge3$, $\rho>0$ there are $\varepsilon_1>0$, $C_1$ such that for every convex body $K$ with $h_K=1+f$, $f\in\mathcal O(Q_\rho)$, $|f|\le\varepsilon\le\varepsilon_1$ on $Q_\rho$, the radial function is $r_K=1+q$ with $q\in\mathcal O(Q_{\rho/2})$, $|q|\le C_1\varepsilon$ on $Q_{\rho/2}$. (b) If a convex body has the radial function $1+q$, $q\in C^1(S)$, $|q|\le\frac12$, and $D=\sup_S|\nabla q|$, then $0\le h_K-1-q\le\frac54D^2$ on $S$.*

Proof. (b) $h_K(\theta)=\max_\omega(1+q(\omega))\langle\omega,\theta\rangle\ge1+q(\theta)$. If $\alpha\in[0,\frac\pi2]$ is the angle between $\omega$ and $\theta$, then $(1+q(\omega))\cos\alpha\le(1+q(\theta)+D\alpha)\cos\alpha\le1+q(\theta)+D\alpha-\frac12(1-\cos\alpha)\le1+q(\theta)+D\alpha-\frac15\alpha^2$, and $D\alpha-\frac15\alpha^2\le\frac54D^2$.

(a) $C$ denotes constants depending on $d,\rho$. For $z\in Q_\rho$ let $\nabla f(z)\in\mathbb C^d$ have the components $df(z)[e_i-z_iz]$; it is holomorphic, $\nabla f(z)\cdot z=0$, and for $z\in S$ it is the gradient. Let $x(z)=(1+f(z))z+\nabla f(z)$, $N=x\cdot x=(1+f)^2+\nabla f\cdot\nabla f$. On $Q_{7\rho/8}$ we have $|\nabla f|\le C\varepsilon$, so for small $\varepsilon_1$ the maps $\Phi=N^{-1/2}x:Q_{7\rho/8}\to Q$ and $\delta(z)=\Phi(z)-z$ are holomorphic, $|\delta|\le C\varepsilon$. For $\theta\in S$, $x(\theta)$ is the point of $\partial K$ with outer normal $\theta$, so $r_K(\Phi(\theta))=N(\theta)^{1/2}$ ($h_K>0$, so $0\in\operatorname{int}K$).

*Inversion of $\Phi$.* Let $\pi(p)=p/\sqrt{p\cdot p}$. There is $\varsigma=\varsigma(\rho,d)>0$ such that for $w\in Q_{\rho/2}$, $|p-w|<2\varsigma$, $p\in\mathbb C^d$: $|p\cdot p-1|<\frac12$ and $\pi(p)\in Q_{7\rho/8}$. Put $\tilde\delta(p)=\delta(\pi(p))$; so $|\tilde\delta|\le C\varepsilon$ for $|p-w|<2\varsigma$ and $\tilde\delta$ has the Lipschitz constant $C\varepsilon$ on $|p-w|\le\varsigma$. For small $\varepsilon_1$ the map $p\mapsto w-\tilde\delta(p)$ is a contraction of $\{|p-w|\le\varsigma\}$ into itself; its fixed point $p(w)$ is holomorphic in $w\in Q_{\rho/2}$ (uniform limit of the iterates starting at $w$), and $|p(w)-w|\le C\varepsilon$. Let $\lambda=\sqrt{p\cdot p}$, $z=\pi(p)$. Then $w=p+\delta(z)=\lambda z+\Phi(z)-z$, and squaring ($w\cdot w=z\cdot z=\Phi\cdot\Phi=1$) gives $(\lambda-1)(\lambda-1+2\Phi(z)\cdot z)=0$. As $\lambda-1=O(\varepsilon)$ and $\Phi(z)\cdot z=1+O(\varepsilon)$, we get $\lambda=1$. So $p(w)\in Q_{7\rho/8}$ and $\Phi(p(w))=w$. If $w\in S$, all iterates are real, $p(w)\in S$ and $r_K(w)=N(p(w))^{1/2}$. So $q(w)=N(p(w))^{1/2}-1$, and $|q|\le C\varepsilon$ on $Q_{\rho/2}$. $\square$

**Lemma 9 (continuation).** *Let $0<t_1<\rho_1$. There is $\varepsilon_2=\varepsilon_2(d,\rho_1,t_1)>0$ such that for every convex body $K$ with radial function $1+q$, $q\in\mathcal O(Q_{\rho_1})$, $|q|\le\varepsilon_2$ on $Q_{\rho_1}$: (a) if $P_K$ is constant on a non-empty open subset of $S$, it is constant on $S$; the same holds for $M_K$. (b) If $P_K\equiv c_2$ and $M_K\equiv c_1$ on $S$, then $\mathcal P(q\circ kg_{i\tau};e)=c_2$ and $\mathcal M(q\circ kg_{i\tau};e)=c_1$ for $e\in S$, $k\in SO(d)$, $0\le\tau<t_1$.*

Proof. For real $x$ and $\tau\ge0$, $|\operatorname{Im}g_{i\tau}x|\le\sinh\tau\,|x|$, and $\|g_t\|\le e^{|\operatorname{Im}t|}$ by (0.3). So for $y=x+iv\in N_\kappa$, $|\operatorname{Im}t|<t_1$: $|\operatorname{Im}(kg_ty)|\le\sqrt{1+\kappa^2}\sinh t_1+e^{t_1}\kappa<\sinh\rho_1$, if $\kappa=\kappa(\rho_1,t_1)\in(0,1]$ is small. Let $384\kappa^{-3}\varepsilon_2\le c_*\kappa$. Then Lemma 7(c) applies to $\psi_t=q\circ kg_t$, $D=\{|\operatorname{Im}t|<t_1\}$: $p(t)=\mathcal P(\psi_t;e)$ and $m(t)=\mathcal M(\psi_t;e)$ are holomorphic in $D$. For real $t$, $1+\psi_t$ is the radial function of $(kg_t)^{-1}K$, so $p(t)=P_K(kg_te)$, $m(t)=M_K(kg_te)$ by Lemma 7(b). (b) follows by the identity theorem. (a) Let $u_0$ be in the open set, $u_1\in S$, and $k$ such that the great circle $kg_te_1=\cos t\,ke_1+\sin t\,ke_d$ starts at $u_0$ and contains $u_1$. With $e=e_1$ the function $p$ is constant near $t=0$, hence on $\mathbb R$. $\square$

**Theorem 10 (proved).** *For every $d\ge3$, $\rho>0$ there are $n_0$ and $\varepsilon>0$ such that a convex body $K\subset\mathbb R^d$ is a ball if it is invariant under a rotation of order $n\ge n_0$ in some plane, $h_K=1+f$, $f\in\mathcal O(Q_\rho)$, $|f|\le\varepsilon$ on $Q_\rho$, and $M_K$, $P_K$ are constant on a non-empty open subset of $S$.*

Proof. Suppose this is false for some $d,\rho$. Then for every $j\in\mathbb N$ there is a counterexample $K_j$ for $n_0=j$, $\varepsilon=1/j$: invariant under a rotation $R_j$ of order $n_j\ge j$ in a plane, which we may assume to be a fixed plane $E$ (rotate $K_j$; $j\ge2$). $C$ denotes constants depending on $d,\rho$ only; $j$ is large. Let $\rho_1=\rho/2$.

*Step 1 (normalization).* Let $h_{K_j}=1+f_j$ and $P_1f_j(\theta)=\langle b_j,\theta\rangle$. Then $|b_j|\le C/j$ and $R_jb_j=b_j$, so $K_j-b_j$ is again $R_j$-invariant, with $f_j(z)-b_j\cdot z$ instead of $f_j$. So we may assume $P_1f_j=0$ and $|f_j|\le C/j$ on $Q_\rho$. By Lemmas 8(a) and 9(a), $P_{K_j}\equiv c_2^j$ and $M_{K_j}\equiv c_1^j$ on $S$. As $(1-\frac Cj)B\subset K_j\subset(1+\frac Cj)B$ ($B$ the unit ball), $c_2^j\to\kappa_{d-1}$. A dilation of $K_j$ with a factor $1+O(1/j)$ gives $P_{K_j}\equiv\kappa_{d-1}$; still $P_1f_j=0$ and $|f_j|\le C/j$ on $Q_\rho$. By Lemma 8(a) $r_{K_j}=1+q_j$, $q_j\in\mathcal O(Q_{\rho_1})$, $|q_j|\le C/j$ on $Q_{\rho_1}$, $q_j\circ R_j=q_j$. As $K_j$ is not a ball, $q_j\ne0$. Let $m_j=m_{q_j}$, $\Lambda_j=\Lambda_{q_j}$, $\delta_j=m_j(0)=\sup_S|q_j|>0$, $t_0=\rho_1/4$.

*Step 2: $\sup_j\Lambda_j(t_0)<\infty$.* Otherwise, for a subsequence, $\Lambda_j(t_0)\to\infty$, and Lemma 1 with $t_1=\rho_1/2$ gives $\tau_j\in[t_0,\frac12\rho_1]$, $\ell_j\to\infty$ with (1.1). Let $\mu_j=m_j(\tau_j)$ and $\psi_j=q_j\circ k_jg_{i\tau_j}$ as in Proposition 3. Since $\Lambda_j\ge\ell_j$ on $[\tau_j,\rho_1)$ (monotonicity), $\log m_j(\frac34\rho_1)\ge\log\mu_j+\frac14\rho_1\ell_j$, so

(4.7) $\mu_j\le e^{-\rho_1\ell_j/4}$; hence $\ell_j^N\mu_j\to0$ for every $N$.

Let $\kappa_j=1/\ell_j$. By (0.5), $k_jg_{i\tau_j}$ maps $N_{\kappa_j}$ into $\overline Q_\sigma$ with $\sigma=\tau_j+C/\ell_j\le\tau_j+\ell_j^{-1/2}$, so $|\psi_j|\le C\mu_j$ on $N_{\kappa_j}$ by (1.1). The number $\nu$ of Lemma 7 for $\psi_j$, $\kappa_j$ is $\nu_j\le C\ell_j^3\mu_j$, and $\nu_j\le c_*\kappa_j$ by (4.7). By Lemma 9(b) (with $t_1=\frac34\rho_1$) $\mathcal P(\psi_j;e)=\kappa_{d-1}$ and $\mathcal M(\psi_j;e)=c_1^j$ for all $e\in S$. So (4.1) and (4.2) give, uniformly in $e\in S$,
$$\Big|\int_{C_e}\psi_jd\sigma\Big|\le C\ell_j^6\mu_j^2,\qquad\big|V_{\psi_j}(e)-2(\kappa_{d-1}-c_1^j)\big|\le C\ell_j^9\mu_j^3 .$$
By (4.7) the first is (1.2), and the right side of the second is $o(\ell_j^{2-(d-2)/2}\mu_j^2)$. To estimate $\kappa_{d-1}-c_1^j$ apply (4.2) to $q_j$ itself, with a fixed $\kappa$ such that $N_\kappa\subset Q_{t_0}$: with (0.2), $|\kappa_{d-1}-c_1^j|\le\frac12|V_{q_j}(e)|+Cm_j(t_0)^3\le Cm_j(t_0)^2\le Ce^{-2\sqrt{\ell_j}}\mu_j^2$ by (1.1), as $t_0\le\tau_j-s_j$. So (1.3) holds too. This contradicts Proposition 3.

*Step 3 (limit).* By Step 2, $m_j(t_0)\le e^{t_0\Lambda_j(t_0)}\delta_j\le B\delta_j$ with $B$ independent of $j$. So the functions $\varphi_j=q_j/\delta_j$ are bounded by $B$ on $Q_{t_0}$, and for a subsequence $\varphi_j\to\varphi$ locally uniformly on $Q_{t_0}$ and in $C^1(S)$; $\varphi$ is real on $S$ and $\sup_S|\varphi|=1$. Apply (4.1) and (4.2) to $q_j$ with a fixed $\kappa$, $N_\kappa\subset Q_{t_0}$; now $\nu\le C\delta_j$:
$$\Big|\int_{C_e}q_jd\sigma\Big|\le C\delta_j^2,\qquad|V_{q_j}(e)-2(\kappa_{d-1}-c_1^j)|\le C\delta_j^3 .$$
Divide by $\delta_j$ and $\delta_j^2$: $\int_{C_e}\varphi\,d\sigma=0$ for all $e$, so $\varphi$ is odd (the Funk transform is injective on even functions); and $V_\varphi(e)=\lim_j2(\kappa_{d-1}-c_1^j)\delta_j^{-2}$ does not depend on $e$. As in the proof of Theorem 9, $\varphi$ is invariant under all rotations of $E$, because $n_j\to\infty$. By Lemma 6(b) $\varphi$ is linear. By Lemma 8(b) and (0.2) $\sup_S|f_j-q_j|\le C\delta_j^2$, and $P_1f_j=0$, so $P_1\varphi=\lim P_1(q_j-f_j)/\delta_j=0$. Hence $\varphi=0$, which contradicts $\sup_S|\varphi|=1$. $\square$

*Remark.* Step 2 does not use the rotations. It is the nonlinear form of (S): for bodies with constant $M_K$, $P_K$ that are close to the ball in $\mathcal O(Q_\rho)$ and normalized as in Step 1, $\sup_{Q_{t_0}}|q|\le B\sup_S|q|$.

**Corollary 11 (proved).** *For every $\rho>0$ there are $N_0$ and $\varepsilon>0$ such that a convex body $K\subset\mathbb R^3$ with $h_K=1+f$, $f\in\mathcal O(Q_\rho)$, $|f|\le\varepsilon$ on $Q_\rho$, and with constant $M_K$ and constant $P_K$, is a ball if at least $N_0$ isometries of $\mathbb R^3$ map $K$ onto itself.*

Proof. Let $n_0,\varepsilon'$ be the constants of Theorem 10 for $d=3$, $\rho$. Let $b=\frac3{4\pi}\int_{S^2}h_K(\theta)\theta\,d\theta$ (Steiner point). If $g$ is an isometry with $gK=K$, then $gb=b$, because the Steiner point is equivariant under isometries. So with $K'=K-b$ the group $G$ of these isometries becomes a subgroup of $O(3)$ that leaves $K'$ invariant; it is closed. $h_{K'}=1+f'$, $f'(z)=f(z)-b\cdot z$, $|b|\le3\varepsilon$, so $|f'|\le\varepsilon(1+3\sqrt{\cosh2\rho})\le\varepsilon'$ on $Q_\rho$ if $\varepsilon$ is small. $M_{K'}=M_K$, $P_{K'}=P_K$.

Let $N_0=\max(122,4n_0)$ and $G^+=G\cap SO(3)$, a subgroup of index at most $2$. If $G$ is infinite, then $G^+$ is an infinite compact Lie group, its identity component is non-trivial and contains a circle group, that is, all rotations about some axis; in particular a rotation of order $n_0$. If $G$ is finite, then $|G^+|\ge N_0/2>60$. The finite subgroups of $SO(3)$ are cyclic of order $n$, dihedral of order $2n$, or have order $12$, $24$, $60$. So $G^+$ is cyclic or dihedral and contains a rotation by the angle $2\pi/n$ about an axis, $2n\ge N_0/2$, $n\ge n_0$. In both cases Theorem 10 shows that $K'$ is a ball. $\square$

# Part 5. Theorems 14, 15, 16

**Theorem 15 (proved, with the better constant $1$).** *Let $d\ge3$ and let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation $R$ of order $N\ge2$ in the plane $E$. Then for every $u\in E\cap S$*

(5.1) $P_K(u)-M_K(u)\le\big(1-\cos\frac\pi N\big)P_K(u)$.

*In particular, if $M_K\equiv c_1$ and $P_K\equiv c_2$, then $c_2-c_1\le(1-\cos\frac\pi N)c_2\le\frac{|S^{d-1}|}{\pi\kappa_{d-1}}(1-\cos\frac\pi N)c_2$.*

Proof. Let $v\in E\cap S$ be orthogonal to $u$. For $y\in E^\perp$ let $K_y=\{x\in E:x+y\in K\}$, a compact convex set (possibly empty) in $E$ with $RK_y=K_y$. If $K_y\ne\emptyset$, then $0\in K_y$, because $\frac1N\sum_{i<N}R^ix=0$ for $x\in E$. Let $h_y(v)=\max_{x\in K_y}\langle x,v\rangle$, $r_y(v)=\max\{r\ge0:rv\in K_y\}$, and $h_y=r_y=0$ if $K_y=\emptyset$. Then

(5.2) $r_y(\pm v)\ge\cos\frac\pi N\;h_y(\pm v)$.

For $N=2$ this is trivial. For $N\ge3$ take $x\in K_y$ with $\langle x,v\rangle=h_y(v)$; $K_y$ contains the regular $N$-gon with the vertices $R^ix$, and this contains the disc with centre $0$ and radius $|x|\cos\frac\pi N\ge h_y(v)\cos\frac\pi N$. The projection of $K$ to $u^\perp$ consists of the points $tv+y$, $y\in E^\perp$, $K_y\neq\emptyset$, $-h_y(-v)\le t\le h_y(v)$, and $K\cap u^\perp$ consists of the points $tv+y$ with $-r_y(-v)\le t\le r_y(v)$, $K_y\ne\emptyset$. So by Fubini and (5.2)
$$M_K(u)\ge\operatorname{vol}_{d-1}(K\cap u^\perp)=\int_{E^\perp}(r_y(v)+r_y(-v))dy\ge\cos\tfrac\pi N\int_{E^\perp}(h_y(v)+h_y(-v))dy=\cos\tfrac\pi N\,P_K(u).$$
This is (5.1). Finally $\frac{|S^{d-1}|}{\pi\kappa_{d-1}}=\frac{2\,\Gamma(\frac{d+1}2)}{\sqrt\pi\,\Gamma(\frac d2)}$ equals $1$ for $d=2$ and increases with $d$ (the logarithm of $\Gamma$ is convex), so it is $\ge1$. $\square$

**Theorem 16 (proved).** *For every $d\ge3$, $\rho>0$, $A<\infty$ there is $N_1$ such that a convex body $K\subset\mathbb R^d$ is a ball if it is invariant under a rotation of order $N\ge N_1$ in some plane, $P_K\equiv\kappa_{d-1}$, $M_K$ is constant, $h_K\in\mathcal O(Q_\rho)$ and $|h_K|\le A$ on $Q_\rho$.*

Proof. Otherwise there are bodies $K_j$ with these properties, not balls, invariant under rotations $R_j$ of order $N_j\to\infty$ in a plane that may be taken as a fixed plane $E$. Let $M_{K_j}\equiv c_1^j$, $h_j=h_{K_j}$. By Theorem 15, $\cos\frac\pi{N_j}\kappa_{d-1}\le c_1^j\le\kappa_{d-1}$, so $c_1^j\to\kappa_{d-1}$. By Montel a subsequence of $h_j$ converges locally uniformly on $Q_\rho$, in particular uniformly on $S$, to a function $h$; on $S$ it is the support function of a compact convex set $K_\infty$, and $K_j\to K_\infty$ in the Hausdorff metric. Volumes of projections are continuous, so $P_{K_\infty}\equiv\kappa_{d-1}>0$. Hence $K_\infty$ has interior points: if $K_\infty$ were contained in a hyperplane with normal $v$, then $P_{K_\infty}(u)=0$ for $u\perp v$.

$M_{K_\infty}\equiv\kappa_{d-1}$: for this claim only, translate all bodies by the same vector so that $0\in\operatorname{int}K_\infty$; then $h\ge2r>0$ on $S$, and uniform convergence gives numbers $\lambda_j\to1$, $\lambda_j\geq 1$, with $\lambda_j^{-1}K_\infty\subset K_j\subset\lambda_jK_\infty$; since $M$ is monotone and homogeneous of degree $d-1$, $M_{K_j}\to M_{K_\infty}$ pointwise. So $M_{K_\infty}\equiv P_{K_\infty}\equiv\kappa_{d-1}$, and by the fact that may be used, $K_\infty$ is a ball, of radius $1$ because $P_{K_\infty}\equiv\kappa_{d-1}$. Let $b$ be its centre: $h=1+\langle b,\cdot\rangle$ on $S$. So $h_j(z)\to1+b\cdot z$ locally uniformly on $Q_\rho$.

$P_1h_j=\langle b_j,\cdot\rangle$ with $R_jb_j=b_j$, so $b_j\in E^\perp$ ($N_j\ge2$), and $b=\lim b_j\in E^\perp$. Therefore $K_j'=K_j-b$ is invariant under $R_j$. It has $P_{K_j'}\equiv\kappa_{d-1}$, constant $M_{K_j'}$ and $h_{K_j'}=1+f_j$ with $f_j(z)=h_j(z)-1-b\cdot z\to0$ uniformly on $Q_{\rho/2}$. For large $j$ the statement (S) of the file A4 (this is Theorem 10, proved in Part 4) with $\rho/2$ shows that $K_j'$ is a ball, a contradiction. $\square$

**Lemma 10 (random spherical harmonics).** *Let $d\ge3$, $0\le\alpha<\frac{d-2}2$. There are $\varsigma>0$, $C$ and $k_0$ such that for every $k\ge k_0$ there are a real $\varphi\in H_k$ and a number $V^0>0$ with $\|V_\varphi-V^0\|_{C^\alpha(S)}\le Ck^{-\varsigma}V^0$.*

Proof. Let $Y_1,\dots,Y_{n}$ be a real orthonormal basis of $H_k\subset L^2(S)$, $a_i$ independent standard Gaussian variables, $f=(|S|/n)^{1/2}\sum a_iY_i$. By the addition theorem $\mathbb Ef(x)f(y)=G(x\cdot y)$, where $G$ is the Gegenbauer polynomial of degree $k$ and index $\frac{d-2}2$ with $G(1)=1$. Fix $e\in S$ and let $X(\omega)=\partial_ef(\omega)$, $\omega\in C_e$. Since $\gamma_{\omega,e}(x)\cdot\gamma_{\omega',e}(y)=\cos x\cos y\,\omega\cdot\omega'+\sin x\sin y$,
$$\mathbb EX(\omega)X(\omega')=\partial_x\partial_yG(\gamma_{\omega,e}(x)\cdot\gamma_{\omega',e}(y))|_{x=y=0}=G'(\omega\cdot\omega')=g\,r(\omega\cdot\omega'),\quad g=G'(1)>0,$$
where $r$ is the Gegenbauer polynomial of degree $k-1$ and index $\frac d2$ with $r(1)=1$. We have $|r|\le1$, $|r(-t)|=|r(t)|$, and $|r(\cos s)|\le C(ks)^{-d/2}$ for $0<s\le\frac\pi2$, $k\ge2$ (Szegő, Orthogonal polynomials, Theorem 7.32.2, for $P^{(a,a)}_{k-1}$, $a=\frac{d-1}2$, divided by $P^{(a,a)}_{k-1}(1)\sim ck^{a}$). On the sphere $C_e$ of dimension $d-2$ the angle $s$ to a fixed point has the density $c\sin^{d-3}s$, so
$$q_k:=\frac1{|C|}\int_{C_e}r(\omega_0\cdot\omega)^2d\sigma(\omega)\le C\int_0^{\pi/2}\min(1,(ks)^{-d})s^{d-3}ds\le Ck^{-(d-2)} .$$
*Mean.* $V^0:=\mathbb EV_f(e)=g|C|-\frac g{|C|}\iint r(\omega\cdot\omega')d\sigma d\sigma'\ge g|C|(1-q_k^{1/2})$. It does not depend on $e$, and $V^0\ge\frac12g|C|$ for large $k$.

*Fluctuation.* Let $F(e)=V_f(e)-V^0$. As $V_f(e)=\int_{C_e}(X-\bar X)^2d\sigma$ ($\bar X$ the mean of $X$ over $C_e$), $V_f(e)=\sum_i\kappa_i\xi_i^2$ with independent standard Gaussian $\xi_i$ and the eigenvalues $\kappa_i\ge0$ of $\Pi\mathcal K\Pi$, where $\mathcal K$ is the integral operator on $L^2(C_e)$ with the kernel $g\,r(\omega\cdot\omega')$ and $\Pi$ is the projection to the functions with mean $0$. So $F(e)=\sum\kappa_i(\xi_i^2-1)$, and for every $p\in[2,\infty)$ (moments of a quadratic form of Gaussian variables)
$$\mathbb E|F(e)|^p\le C_p\big(\sum\kappa_i^2\big)^{p/2}\le C_p\|\mathcal K\|_{HS}^p=C_p(g^2|C|^2q_k)^{p/2}\le C_p'(g\,k^{-(d-2)/2})^p .$$

*Hölder norm.* $f\mapsto V_f$ is a quadratic $SO(d)$-equivariant map from $H_k$ to $C(S)$; its polarization maps $H_k\otimes H_k$ onto a finite-dimensional invariant space, and $H_l$ does not occur in $H_k\otimes H_k$ for $l>2k$ (weights). So $F$ is a spherical polynomial of degree $\le2k$. On great circles it is a trigonometric polynomial of degree $\le2k$; Bernstein's inequality gives $\sup|\nabla F|\le2k\sup|F|$ and, iterated with the fields $x_i\partial_j-x_j\partial_i$, $\|F\|_{C^m}\le C_mk^m\sup|F|$; by interpolation $\|F\|_{C^\alpha}\le Ck^\alpha\sup|F|$. Moreover $|F|\ge\frac12\sup|F|$ on a cap of radius $1/(4k)$, so $\sup|F|\le Ck^{(d-1)/p}\|F\|_{L^p(S)}$. Hence
$$\mathbb E\|F\|_{C^\alpha}\le C_pk^{\alpha+\frac{d-1}p}\big(\mathbb E\|F\|_{L^p}^p\big)^{1/p}\le C_p'k^{\alpha+\frac{d-1}p-\frac{d-2}2}g .$$
Take $p$ so large that the exponent is at most $-\varsigma$, $\varsigma=\frac12(\frac{d-2}2-\alpha)>0$. There is a realization $\varphi=f$ with $\|F\|_{C^\alpha}\le Ck^{-\varsigma}g\le C'k^{-\varsigma}V^0$. $\square$

**Theorem 14 (proved).** *Let $d\ge3$, $0\le\alpha<\frac{d-2}2$, $\eta>0$, $\mathcal W$ a neighbourhood of $1$ in $C^\infty(S)$. There are a convex body $K$ with $C^\infty$ boundary of positive curvature, not a ball, $h_K\in\mathcal W$, and constants $c_1<c_2$ with $P_K\equiv c_2$ and $\|M_K-c_1\|_{C^\alpha(S)}\le\eta(c_2-c_1)$.*

Proof. *Step 1 (the bodies).* By Lemma 10 fix an odd $k\ge3$, $\varphi\in H_k$, $V^0>0$ with $\|V_\varphi-V^0\|_{C^\alpha}\le\frac\eta2V^0$. Let $\psi=(\Delta+d-1)\varphi=(d-1-k(k+d-2))\varphi$, an odd function in $H_k$. Fix an integer $m\ge\alpha+6$ such that $\mathcal W$ contains all $h\in C^\infty(S)$ with $\|h-1\|_{C^m}<w$, for some $w>0$. Let $X=\{h\in C^{m+2,1/2}(S):P_1h=0\}$, $Y=\{y\in C^{m,1/2}(S):P_1y=0\}$ and $\mathcal D(h)=\det(\nabla^2h+hI)$ (on the tangent spaces of $S$). If $h$ is $C^2$-close to $1$, it is the support function of a convex body whose surface area measure has the density $\mathcal D(h)$ on $S$; so $\int_S\mathcal D(h)\theta\,d\theta=0$. Hence $\mathcal D$ is a smooth map (a polynomial in the second derivatives) from a neighbourhood of $1$ in $X$ to $Y$, with $\mathcal D(1)=1$ and derivative $\Delta+d-1:X\to Y$ at $1$, which is an isomorphism (Schauder theory; the kernel of $\Delta+d-1$ is $H_1$). By the implicit function theorem there is a $C^\infty$ curve $\varepsilon\mapsto h_\varepsilon\in X$, $|\varepsilon|<\varepsilon_0$, $h_0=1$, with
$$\mathcal D(h_\varepsilon)=1+\varepsilon\psi,\qquad\partial_\varepsilon h_\varepsilon|_{\varepsilon=0}=(\Delta+d-1)^{-1}\psi=\varphi .$$
For small $|\varepsilon|$ the equation $\mathcal D(h)=1+\varepsilon\psi$ is elliptic at $h_\varepsilon$ and its right side is smooth and positive, so $h_\varepsilon\in C^\infty(S)$, $\nabla^2h_\varepsilon+h_\varepsilon I>0$, and $h_\varepsilon=h_{K_\varepsilon}$ for a convex body $K_\varepsilon$ with $C^\infty$ boundary of positive curvature; $h_\varepsilon\in\mathcal W$ for small $\varepsilon$. By Cauchy's formula, as $\psi$ is odd,
$$P_{K_\varepsilon}(u)=\tfrac12\int_S|\langle u,\theta\rangle|(1+\varepsilon\psi(\theta))d\theta=\tfrac12\int_S|\langle u,\theta\rangle|d\theta=\kappa_{d-1}\quad(u\in S).$$
For $\varepsilon\ne0$ the density $1+\varepsilon\psi$ is not constant, so $K_\varepsilon$ is not a ball.

*Step 2 (the maximal sections).* Claim:

(5.3) $\|M_{K_\varepsilon}-\kappa_{d-1}+\frac12\varepsilon^2V_\varphi\|_{C^\alpha(S)}\le C|\varepsilon|^3$ for small $\varepsilon$, with $C$ depending on $\varphi,m$.

The function $h_\varepsilon(\theta)$ is of class $C^{m+2}$ in $(\varepsilon,\theta)$. So $x_\varepsilon(\theta)=h_\varepsilon(\theta)\theta+\nabla h_\varepsilon(\theta)$ and $\Phi_\varepsilon=x_\varepsilon/|x_\varepsilon|$ are $C^{m+1}$ in $(\varepsilon,\theta)$, $\Phi_0=\mathrm{id}$, and the radial function $1+q_\varepsilon$ of $K_\varepsilon$, $q_\varepsilon(\omega)=|x_\varepsilon(\Phi_\varepsilon^{-1}(\omega))|-1$, is $C^{m+1}$ in $(\varepsilon,\omega)$ for small $\varepsilon$; $q_0=0$. In the notation of 4.1 (real case) let $A_\varepsilon(e,s)$ be the function $A$ for $\psi=q_\varepsilon$. By the implicit function theorem ($\beta_\omega(s)$ is defined by an equation with non-zero $\beta$-derivative) and with parametrizations $C_e=T_eC_{e_0}$, $T_e\in SO(d)$ locally smooth in $e$, $A_\varepsilon(e,s)$ is $C^{m+1}$ in $(\varepsilon,e,s)$ near $\{0\}\times S\times\{0\}$. As $A_0(e,s)=\kappa_{d-1}(1-s^2)^{(d-1)/2}$ has $\partial_s^2A_0(e,0)=-|C|\ne0$, the critical point $s^*_\varepsilon(e)$ is $C^m$ in $(\varepsilon,e)$, and so is $\mathbf M(\varepsilon,e):=M_{K_\varepsilon}(e)=A_\varepsilon(e,s_\varepsilon^*(e))$ (Lemma 7(b)). By Taylor
$$\mathbf M(\varepsilon,e)=\sum_{i\le2}\frac{\varepsilon^i}{i!}\partial_\varepsilon^i\mathbf M(0,e)+\frac{\varepsilon^3}2\int_0^1(1-x)^2\partial_\varepsilon^3\mathbf M(x\varepsilon,e)dx ,$$
and the last integral is bounded in $C^{m-3}(S)$, hence in $C^\alpha(S)$. The three coefficients can be found for each fixed $e$. By Lemma 8(b) $\sup_S|h_\varepsilon-1-q_\varepsilon|=O(\varepsilon^2)$, so $\partial_\varepsilon q_\varepsilon|_{\varepsilon=0}=\varphi$ and $q_\varepsilon=\varepsilon\varphi+O(\varepsilon^2)$ in $C^3(S)$. By Lemma 7 (real case, $\nu=O(\varepsilon)$) and $P_{K_\varepsilon}\equiv\kappa_{d-1}$,
$$\mathbf M(\varepsilon,e)=\kappa_{d-1}-\tfrac12V_{q_\varepsilon}(e)+O(\varepsilon^3)=\kappa_{d-1}-\tfrac12\varepsilon^2V_\varphi(e)+O(\varepsilon^3).$$
So the coefficients are $\kappa_{d-1},0,-V_\varphi(e)$, and (5.3) follows.

*Step 3.* Let $c_2=\kappa_{d-1}$, $c_1=\kappa_{d-1}-\frac12\varepsilon^2V^0<c_2$. By (5.3), for small $\varepsilon\neq0$
$$\|M_{K_\varepsilon}-c_1\|_{C^\alpha}\le\tfrac12\varepsilon^2\|V_\varphi-V^0\|_{C^\alpha}+C|\varepsilon|^3\le\tfrac12\varepsilon^2\cdot\tfrac\eta2V^0+C|\varepsilon|^3\le\eta\cdot\tfrac12\varepsilon^2V^0=\eta(c_2-c_1).\quad\square$$

# Part 6. Theorems 29, 30, 31

**Theorem 29 (proved).** *For every $d\ge3$ there is $C_d<\infty$ such that $\operatorname{osc}V_p\ge e^{-C_dL}(\sup_S|p|)^2$ for all $L\ge3$ and all real $p\in\mathcal O_L$.*

Proof. Otherwise for every $j\in\mathbb N$ there are $L_j\ge3$ and a real $p_j\in\mathcal O_{L_j}$ with $\operatorname{osc}V_{p_j}<e^{-jL_j}(\sup_S|p_j|)^2$; let $\sup_S|p_j|=1$. As in Lemma 10, $V_{p_j}$ is a spherical polynomial of degree at most $2L_j$. Let $c_j=V_{p_j}(e_1)$, $r_j=V_{p_j}-c_j$. Then $|r_j|\le e^{-jL_j}$ on $S$, and by (0.9) $|r_j|\le e^{(2\rho-j)L_j}$ on $\overline Q_\rho$. For fixed $\rho$ and $j\ge2\rho$ this is $\le1=(\sup_S|p_j|)^2$. So for every $t_0>0$ Proposition 4 with $\rho=t_0+1$, $\eta_0=1$ applies to the sequence $(p_j)_{j\ge2\rho}$: the numbers $\Lambda_{p_j}(t_0)$ are bounded, and $m_{p_j}(t_0)\le e^{t_0\Lambda_{p_j}(t_0)}\le B(t_0)$. By Montel and a diagonal argument a subsequence converges locally uniformly on the whole quadric $Q$ to a holomorphic function $\varphi$, and in $C^1(S)$. So $\varphi$ is odd, real on $S$, $\sup_S|\varphi|=1$, $P_1\varphi=0$, and $V_\varphi=\lim V_{p_j}$ is constant, since $\operatorname{osc}V_{p_j}\to0$. By Proposition 5 $\varphi$ is linear, so $\varphi=P_1\varphi=0$, a contradiction. $\square$

**A comparison.** For $u\in S$ the bilinear form $b_u(f,g)=\int_{C_u}\partial_uf\,\partial_ug-\frac1{|C|}\int_{C_u}\partial_uf\int_{C_u}\partial_ug$ is positive semidefinite and $b_u(f,f)\le|C|\sup|\nabla f|^2$. Since $V_f-V_g=b_u(f-g,f+g)$, for real $f,g\in C^1(S)$

(6.1) $\sup|V_f-V_g|\le|C|\,\|f-g\|_{C^1}\,(2\|f\|_{C^1}+\|f-g\|_{C^1})$.

**Theorem 30 (proved).** *Let $c_d=\min(\frac12,\frac1{20|C|})$. For every real odd $\varphi\in C^1(S)$, $\varphi\ne0$, orthogonal to the linear functions, with constant $V_\varphi$, and every $L\ge3$:*
$$\inf_{p\in\mathcal O_L}\|\varphi-p\|_{C^1}\ge c_de^{-C_dL}(\sup|\varphi|)^2/\|\varphi\|_{C^1}.$$

Proof. Let $p\in\mathcal O_L$, $\epsilon=\|\varphi-p\|_{C^1}$, $s=\sup|\varphi|$, $n=\|\varphi\|_{C^1}\ge s$. If $\epsilon\ge\frac s2$, then $\epsilon\ge\frac{s^2}{2n}$. If $\epsilon<\frac s2$, then $\sup|p|\ge\frac s2$, $\epsilon\le\frac n2$, and by (6.1) $\operatorname{osc}V_p=\operatorname{osc}(V_p-V_\varphi)\le2|C|\epsilon(2n+\epsilon)\le5|C|\epsilon n$. Theorem 29 gives $\frac14e^{-C_dL}s^2\le5|C|\epsilon n$. $\square$ (Oddness and orthogonality to the linear functions are not used.)

**Theorem 31 (proved).** *For $d\ge3$, $A<\infty$ there is $c=c(A,d)>0$ such that the following holds. Let $K$ be a convex body, not a ball, with $M_K$ constant, $P_K\equiv\kappa_{d-1}$, $h_K=1+f$, $f$ orthogonal to the linear functions, $\|f\|_{C^{12}}\le A\sup|f|$. If $L\ge3$ and $\sup|f|\le ce^{-C_dL}$, then $\inf_{p\in\mathcal O_L}\|f_o-p\|_{C^1}\ge ce^{-C_dL}\sup|f|$.*

Proof. $C$ depends only on $d$. Let $\delta=\sup|f|$; $\delta>0$, since $K$ is not a ball, and so $A\ge1$. Let $c$ be so small that $A^2\delta\le A^2c$ is as small as needed below; then also $\|f\|_{C^{12}}\le A\delta$ is small. Let $f_e$ be the even part of $f$.

(i) *$\|f_e\|_{C^1}\le CA^2\delta^2$.* The surface area measure of $K$ has the density $\det(\nabla^2h_K+h_KI)=1+(\Delta+d-1)f+q(f)$ with $\|q(f)\|_{C^1}\le C\|f\|_{C^3}^2$. By Cauchy's formula $P_K\equiv\kappa_{d-1}$ means that the cosine transform of $(\Delta+d-1)f+q(f)$ vanishes. The cosine transform is injective on even functions, so $(\Delta+d-1)f_e=-q(f)_e$. On even functions $\Delta+d-1$ has the eigenvalues $d-1-k(k+d-2)\ne0$, $k$ even, so it is invertible and $\|f_e\|_{C^2}\le C\|q(f)\|_{C^1}\le CA^2\delta^2$ (Schauder estimate).

(ii) *$\operatorname{osc}V_{f_o}\le CA^3\delta^3$.* By the fact that may be used and since $P_K-M_K$ is constant, $\operatorname{osc}V_f\le4C\|f\|_{C^{12}}^3\le CA^3\delta^3$. By (6.1) with $f$ and $f_o$, $\sup|V_f-V_{f_o}|\le C\cdot A^2\delta^2\cdot(A\delta+A^2\delta^2)\le CA^3\delta^3$.

(iii) Let $p\in\mathcal O_L$, $\epsilon=\|f_o-p\|_{C^1}$. If $\epsilon\ge\frac\delta4$, we are done with $c\le\frac14$. Let $\epsilon<\frac\delta4$. By (i) $\sup|f_o|\ge\delta-CA^2\delta^2\ge\frac\delta2$, so $\sup|p|\ge\frac\delta4$. By (ii) and (6.1), and $\|f_o\|_{C^1}\le\|f\|_{C^1}\le A\delta$,
$$\operatorname{osc}V_p\le\operatorname{osc}V_{f_o}+2\sup|V_{f_o}-V_p|\le C_1A^3\delta^3+C_1A\delta\epsilon,\qquad C_1=C_1(d).$$
Theorem 29 gives $\frac1{16}e^{-C_dL}\delta^2\le C_1A^3\delta^3+C_1A\delta\epsilon$. If $C_1A^3c\le\frac1{32}$, then $\delta\le ce^{-C_dL}$ implies $C_1A^3\delta^3\le\frac1{32}e^{-C_dL}\delta^2$, and so $\epsilon\ge\frac{1}{32C_1A}e^{-C_dL}\delta$. Take $c$ also $\le\frac1{32C_1A}$. $\square$

# Remarks

1. *What is not effective.* $B$ in (S), $n_0$, $\varepsilon$, $N_0$, $N_1$ and $C_d$ come from compactness arguments; no values are given. Theorem 15, Theorem 30 (given $C_d$) and Theorem 31 (given $C_d$) are effective.
2. *Consequences that the proofs give in addition.* (a) (S) holds for approximate solutions (Proposition 4) and in the nonlinear form for bodies (Step 2 of Theorem 10). (b) A real or complex odd function that is holomorphic on the whole quadric and has constant $V$ is linear (Proposition 5); with (S) and a diagonal argument there is $\rho_d<\infty$ such that $\varphi\in\mathcal O(Q_{\rho_d})$, $\varphi$ odd, $V_\varphi$ constant implies that $\varphi$ is linear. (c) Theorem 15 holds with the constant $1$ and pointwise for $u\in E$, without constancy of $M_K$ and $P_K$.
3. *Order of the constants in Theorem 10.* $d,\rho\to\rho_1=\rho/2$, $t_0=\rho_1/4$, $t_1=\rho_1/2$, continuation up to $\frac34\rho_1$ $\to$ $c_*,C_*$ (Lemma 7) $\to$ $\varepsilon_1,C_1,\varepsilon_2$ (Lemmas 8, 9) $\to$ contradiction sequence with $n_j\ge j$, $\varepsilon_j\le1/j$.
4. *Quoted facts.* Three lines theorem; Montel; Bernstein's inequality for trigonometric polynomials; injectivity of the Funk and of the cosine transform on even functions; Brunn–Minkowski; irreducibility of $H_k$ under $SO(d)$, $d\ge3$, and the addition theorem; Schauder estimates and the implicit function theorem; finite subgroups of $SO(3)$; Szegő's bound for Jacobi polynomials (Theorem 7.32.2); moments of quadratic forms of Gaussian variables. From the files: "$M_K\equiv P_K\equiv$ const implies ball" (Theorem 16) and the third order bound for $P_K-M_K-\frac12V_f$ (Theorem 31; it also follows from Lemmas 7 and 8). The text A2 was not needed.
5. *Numerical sanity checks* (no part of the proofs): the inequalities (0.4)–(0.7) at 200000 random points, $3\le d\le6$; the expansions (4.1), (4.2) for a cubic polynomial $q$, $d=3,4$, real and after a complex rotation $g_{0.6i}$ (errors of the orders $\varepsilon^2$ and $\varepsilon^3$); for $d=3$ and random harmonics of degree $k\le81$ the relative fluctuation of $V_\varphi$ is about $1.07\,k^{-1/2}$, as in Lemma 10.

Curated by Paata Ivanisvili

# Blind reconstruction A2: `blind_statements_A2.md` (Theorem G, Corollary H, Theorem B) and `blind_statements_A3.md` (Theorem I, Corollary J), problem N058

Started 05:56 PT, Tuesday 22 December 2026. Early skeleton, saved while working. Statements files: md5 46c3d0b1a4f28eaf48c3b3a6c13a3b2d (A2), 150e9436f8e869a94f3f507b03955488 (A3).

## 0. Verdicts (preliminary)

| Claim | Verdict |
|---|---|
| Theorem G (a), (b) | open |
| Corollary H (i), (ii) | open |
| Theorem B | open |
| Theorem I (a), (b) | open |
| Corollary J | open |

## 1. Reading and disclosures

Read: `/tmp/work/RULES_BLIND2.md`, `blind_statements_A.md`, `blind_statements_A2.md`, `blind_statements_A3.md` of this folder. No hint file has been opened (level 1). The git status shown at the start of this session listed the name `constructor_A2.md` of this folder; it was not opened.

## 2. Theorem B

**Proof.** Suppose that the estimate of Theorem B holds with a constant $C$ and that $\operatorname{Sym}F\ge c_0L^{-2s}$ a.e., $c_0>0$. Put $\bar f(\gamma)=\int_{\mathbb R}f(t,\gamma)dt$ and $I(f)=\int_{-1}^1\bar f(\gamma)(1-\gamma^2)^{(s-3)/2}d\gamma$ (absolutely convergent).

*Step 1: $I(f)\le0$.* Let $\sigma$ be the surface measure on $S=S^{d-1}$ and $g\ge0$ a continuous even function on $S$. For $R>1$ let $\nu_R$ be the image of $\mathbf 1_{1<\varrho<R}\,\varrho^{s-1}d\varrho\,g(\omega)d\sigma(\omega)$ under $(\varrho,\omega)\mapsto\varrho\omega$. It is a finite measure, its support does not contain $0$, and $\sup_{y,r}r^{-s}\nu_R(B(y,r))\le C_g$ with $C_g$ independent of $R$: the density is $\le\|g\|_\infty|y|^{s-d}\le\|g\|_\infty$ on $|y|>1$, so the claim is clear for $r\le1$; if $r\ge1$ and $|y|\le2r$, then $\nu_R(B(y,r))\le C\|g\|_\infty\int_0^{3r}\varrho^{s-1}d\varrho$; if $|y|>2r$, then it is $\le C\|g\|_\infty|y|^{s-d}r^d\le C\|g\|_\infty r^s$. As $\nu_R$ is even, $S_{\nu_R}(0)=0$. The hypothesis with $x=0$ gives
$$CC_g^2\ge\iint F(0;y,z)d\nu_Rd\nu_R=\iint_{S\times S}g(\omega)g(\omega')\int_{|t|<\log R}(\log R-|t|)f(t,\omega\cdot\omega')dt\,d\sigma d\sigma .$$
Here $\iint_{S\times S}\int|f(t,\omega\cdot\omega')|dt\,d\sigma d\sigma=c_d\int\!\!\int|f|(1-\gamma^2)^{(d-3)/2}d\gamma dt<\infty$, because $s<d$. Divide by $\log R$ and let $R\to\infty$:
$$\iint_{S\times S}\bar f(\omega\cdot\omega')g(\omega)g(\omega')d\sigma d\sigma\le0\qquad\text{for all continuous even }g\ge0.\tag{2.1}$$
*Averaging over $g$.* For $k\ge1$ let $C_k(\gamma)=\frac{d-s}2\sum_{i=1}^k\frac{\gamma^{2i}}i$. The function $C_k(\omega\cdot\omega')$ is positive definite on $S$, since $(\omega\cdot\omega')^{2i}=\langle\omega^{\otimes2i},\omega'^{\otimes2i}\rangle$. Let $G_k$ be the centred Gaussian function on $S$ with this covariance; it is a random even polynomial. $g_k=\exp(G_k-\frac12\mathbb EG_k^2)$ is continuous, even, positive, and $\mathbb Eg_k(\omega)g_k(\omega')=e^{C_k(\omega\cdot\omega')}$. Take the expectation in (2.1) for $g=g_k$ (Fubini: $e^{C_k}\le e^{C_k(1)}$). As $k\to\infty$, $e^{C_k(\gamma)}$ increases to $\exp(-\frac{d-s}2\log(1-\gamma^2))=(1-\gamma^2)^{-(d-s)/2}$. By dominated convergence
$$0\ge\iint\bar f(\omega\cdot\omega')\bigl(1-(\omega\cdot\omega')^2\bigr)^{-\frac{d-s}2}d\sigma d\sigma=c_d\int_{-1}^1\bar f(\gamma)(1-\gamma^2)^{\frac{d-3}2-\frac{d-s}2}d\gamma=c_dI(f).$$

*Step 2: $I(f)>0$.* Let $P=p^2$, $Q=q^2$, $R=r^2$, let $\mathcal C$ be the cone of the $(P,Q,R)$ that belong to triangles, and $dm=\mathrm{Area}^{s-3}dP\,dQ\,dR$ on $\mathcal C$. $dm$ and $\mathcal C$ are invariant under permutations of $x,y,z$. In the coordinates $\lambda=\log\sqrt{pq}$, $t=\log\frac pq$, $\gamma=\cos\theta$ we have $dm=c_s\,(pq)^s(1-\gamma^2)^{(s-3)/2}d\lambda\,dt\,d\gamma$ (since $dP\,dQ\,dR=8(pq)^3d\lambda\,dt\,d\gamma$ and $\mathrm{Area}=\frac12pq(1-\gamma^2)^{1/2}$). Let $\mathcal C_1=\{1<P+Q+R<e\}$. For fixed $(t,\gamma)$ the $\lambda$-section of $\mathcal C_1$ has length $\frac12$, and $F\,(pq)^s=f(t,\gamma)$. So $\int_{\mathcal C_1}|F|dm<\infty$ and $\int_{\mathcal C_1}F\,dm=\frac{c_s}2I(f)$. $\mathcal C_1$ is invariant under permutations, so $\int_{\mathcal C_1}\operatorname{Sym}F\,dm=\frac{3c_s}2I(f)\le0$. But $\int_{\mathcal C_1}\operatorname{Sym}F\,dm\ge c_0\int_{\mathcal C_1}L^{-2s}dm>0$. Contradiction. $\square$

*Remarks.* The evenness of $f$ in $t$ is not used. The proof shows what the obstruction is: $I(f)$ is, up to a factor, the integral of $F$ over "$s$-dimensional flat measures"; for integer $s$ one can take for $\nu$ Lebesgue measure on an $s$-plane through $x$ instead of the average over $g$.

## 3. Reductions

**3.1 The kernel.** Let $1<s<d$ and
$$B^*(x;y,z)=p^{-s-1}(r^{1-s}-q^{1-s})+q^{-s-1}(r^{1-s}-p^{1-s})+(s-1)[\mathsf K(y-x)\cdot\mathsf K(y-z)+\mathsf K(z-x)\cdot\mathsf K(z-y)].$$
By Theorem 2 of `riesz-square-function` it has the expansion (A3) with $b_l^*(\tau)=c\,\tau\operatorname{Im}k_l(\tau)$, $c>0$ (stated there for smooth densities $\rho\ge0$; by polarization for real smooth $\rho$). $\operatorname{Sym}B^*=2(s-1)\operatorname{Sym}[\mathsf K(x-y)\cdot\mathsf K(x-z)]$, because the terms with powers of two different sides cancel and each scalar product occurs twice. $|B^*|\le C\mathfrak M^{-s-1}\mathfrak m^{1-s}$: this is clear if all sides are comparable. If $r$ is much smaller than $p,q$, then $\mathsf K(y-z)\cdot[\mathsf K(y-x)-\mathsf K(z-x)]=O(r^{-s}\cdot r\,p^{-s-1})$. If $p$ is much smaller than $q,r$, then $r^{1-s}-q^{1-s}=(s-1)q^{-s}p\cos\theta+O(q^{-s-1}p^2)$ and $\mathsf K(y-x)\cdot\mathsf K(y-z)=-p^{-s}q^{-s}\cos\theta+O(p^{1-s}q^{-s-1})$, so the two leading terms cancel, and the other terms are $O(q^{-s-1}p^{1-s})$.

**Lemma 3.1.** Let $N=d+3-s$. (i) There are $A_0,c>0$ with $\tau\operatorname{Im}k_l(\tau)\ge c\tau^2(1+l+|\tau|)^{-N}$ for $l+|\tau|\ge A_0$. (ii) If $(s,d)$ is good and not exceptional, then it is positive, and $b_l^*(\tau)\ge c\min(1,\tau^2)(1+l+|\tau|)^{-N}$ for all $l\ge0$, $b_1^*(\tau)\ge c(1+|\tau|)^{-N}$. (iii) If $(s,d)$ is positive (in the sense of A3, with some form $B$), then there is a form $B$ with (A1)–(A3) and
$$b_l(\tau)\ge c\min(1,\tau^2)(1+l+|\tau|)^{-N}\ (l\ge0),\qquad b_1(\tau)\ge c(1+|\tau|)^{-N}.\tag{3.1}$$

*Proof.* (i) Let $\tau>0$, $z=\frac12(l+i\tau)$. Then $k_l=\frac{\Gamma(z+\frac s2)}{\Gamma(z+\frac{d+1}2)}\cdot\frac{\Gamma(\bar z-\frac12)}{\Gamma(\bar z+\frac{d-s}2)}$. By Stirling's formula $\log\frac{\Gamma(z+\alpha)}{\Gamma(z+\beta)}=(\alpha-\beta)\log z+\frac{(\alpha-\beta)(\alpha+\beta-1)}{2z}+O(|z|^{-2})$ for $\operatorname{Re}z\ge0$, $|z|\to\infty$. The logarithms contribute $-(d+1-s)\log|z|$, which is real. The coefficients of $\frac1z$ and $\frac1{\bar z}$ are $e_1=\frac18(s-d-1)(s+d-1)$ and $e_2=-\frac18(d+1-s)(d-s-3)$, and $e_2-e_1=\frac14(d+1-s)(s+1)>0$. So $\operatorname{Im}\log k_l=(e_2-e_1)\frac{\tau}{2|z|^2}+O(|z|^{-2})$, $|k_l|\approx|z|^{-(d+1-s)}$. This proves (i) for $\tau\ge\tau_0$, $\tau_0$ large. For $0<\tau\le\tau_0$ and large $l$ I differentiate: with $\psi=\Gamma'/\Gamma$
$$\frac d{d\tau}\log k_l=\tfrac i2\bigl[\psi(z+\tfrac s2)-\psi(\bar z-\tfrac12)+\psi(\bar z+\tfrac{d-s}2)-\psi(z+\tfrac{d+1}2)\bigr].$$
By $\psi(z+\alpha)=\log z+\frac{\alpha-1/2}z-\frac{\alpha^2-\alpha+1/6}{2z^2}+O(|z|^{-3})$ the terms of order $\frac1z$ add up to $\frac{d+1-s}2\bigl(\frac1{\bar z}-\frac1z\bigr)$, which is purely imaginary, and the terms of second order to $\frac{(s+1)(d+1-s)}{4}|z|^{-2}(1+o(1))$ for bounded $\tau$. So $\frac d{d\tau}\operatorname{Im}\log k_l\ge cl^{-2}$, and $\operatorname{Im}\log k_l(0)=0$.
(ii) By (i) only finitely many $l$ and $|\tau|\le A_0$ remain. For $l\ne1$ the function $\operatorname{Im}k_l(\tau)/\tau$ is continuous; it is positive for $\tau\neq0$ by assumption. At $\tau=0$ it is $\frac{k_l(0)}2\bigl[\psi(\frac{l+s}2)-\psi(\frac{l-1}2)-\psi(\frac{l+d+1}2)+\psi(\frac{l+d-s}2)\bigr]$. For $l\ge2$ we have $k_l(0)>0$, and the bracket is the difference of the increments of the strictly concave function $\psi$ over two intervals of the same length $\frac{s+1}2$, the first of which begins further to the left; so it is positive. For $l=0$ it is $\ge0$ by continuity, and $\neq0$ because the pair is not exceptional. For $l=1$: $\Gamma(-\frac{i\tau}2)=\frac{2i}\tau\Gamma(1-\frac{i\tau}2)$, so $\tau\operatorname{Im}k_1(\tau)$ is continuous, and at $0$ equal to $2\Gamma(\frac{1+s}2)/[\Gamma(\frac{1+d-s}2)\Gamma(\frac{d+2}2)]>0$. (A1), (A2), (A3) hold for $B=B^*$ by 3.1. (iii) Take $B+\epsilon B^*$ with small $\epsilon>0$: for $l+|\tau|\ge A_0$ use (i) and $b_l\ge0$; for the finitely many other $l$ and $|\tau|\le A_0$ we have $b_l\ge c'\tau^2$ and $b_l^*\ge-C\tau^2$ if $l\neq1$, $b_1\ge c'$ and $b_1^*\ge-C$. $\square$

**3.2 Theorem G and Corollaries H, J follow from Theorem I.** Let $(s,d)$ be good and not exceptional; then it is positive. *G(a)* is I(b) for $K=\mathsf K$ (whose components are multiples of kernels in $\mathcal K(s,M)$). *G(b)*: the real and imaginary parts of $K=|u|^{-s-i\sigma}Y(u/|u|)$ satisfy $|\partial^\alpha K|\le C(1+|\sigma|+n)^{|\alpha|+d/2}|u|^{-s-|\alpha|}$, $|\alpha|\le M$ (for the harmonic polynomial $Y$ of degree $n$: $\|Y\|_\infty\le Cn^{(d-2)/2}$ and Bernstein's inequality). So I(a) gives G(b) with $N_*=2M+d$.

*Corollary J.* If $\mathcal S_\mu$ or $R^s_\mu$ is bounded with norm $N$, then $\mu$ has growth $CN$ (Lemma 2.2 of the paper `square-function-direct`, stated and proved there for $0<s<d$). For a cube $Q$ and $\nu=\mathbf 1_Q\mu$ we have $\int S_\nu^2d\nu\le N^2\mu(Q)$, or $\int|R^s_\delta\nu|^2d\nu\le N^2\mu(Q)$. Theorem I gives $\int_Q|T_{K,\delta}(\mathbf 1_Q\mu)|^2d\mu\le CN^2\mu(Q)$ for all $Q$, $\delta$ and $K\in\mathcal K(s,M)$. The passage from this testing condition to the boundedness by Tolsa's $T1$ theorem (Adv. Math. 164 (2001), Theorem 1.3, growth exponent $s\in(0,d]$) is word for word Section 2.3 of the paper; the case $s\le1$ is not used there. After division of $\mu$ by $N$ the constant depends on $d,s,\varphi$ only. $\square$

*Corollary H.* (i) is J for $K=\mathsf K$. (ii) By J, $\|T_{K_{nm\sigma},\delta}\|_{L^2(\mu)\to L^2(\mu)}\le C(1+|\sigma|+n)^{N_*/2}$ uniformly in $\delta$ for $K_{nm\sigma}=|u|^{-s-i\sigma}Y_{nm}$ (constants depend on the norm of $R^s_\mu$). For $\psi$ with $\psi'\in L^1(0,\infty)$ write $\psi(|u|)=\psi(0+)+\int_0^\infty\psi'(t)\mathbf 1_{t<|u|}dt$. So $T_{\psi K_{nm\sigma},\delta}=\psi(0+)T_{K_{nm\sigma},\delta}+\int_0^\infty\psi'(t)T_{K_{nm\sigma},\max(\delta,t)}dt$ has norm $\le C(\|\psi\|_\infty+\|\psi'\|_1)(1+|\sigma|+n)^{N_*/2}$, and the sum over $n,m$ and $\int d\sigma$ converges by hypothesis (the series of kernels converges absolutely on $|u|>\delta$, as $\|Y_{nm}\|_\infty\le Cn^{(d-2)/2}\le C(1+n)^{N_*/2}$). If $\Omega\in C^M$ is odd, $\Omega=\sum\omega_{nm}Y_{nm}$ with $|\omega_{nm}|\le C_Mn^{-M}$ and one takes $\psi_{nm\sigma}d\sigma=\omega_{nm}\delta_0$ (the measure $d\sigma$ may be replaced by any measure in the argument; or apply J directly). $\square$

It remains to prove Theorem I. From now on $(s,d)$ is positive, $B$ is the form of Lemma 3.1 (iii), $\nu$ is a finite measure with growth $\Lambda$, $\delta>0$, and
$$\mathcal E=\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)<\infty .$$

## 4. What the Riesz transform controls

$(Y_{lm})_m$: real orthonormal basis of the spherical harmonics of degree $l$ in $L^2(S^{d-1},\sigma_1)$, $\sigma_1$ normalised; $D_l\le C(1+l)^{d-2}$ their number; $\sum_mY_{lm}(\omega)Y_{lm}(\omega')=D_lP_l(\omega\cdot\omega')$, $P_l(1)=1$, $|P_l|\le1$ on $[-1,1]$, $P_l(-\gamma)=(-1)^lP_l(\gamma)$. $\omega_y=\frac{y-x}{|y-x|}$.

**Lemma 4.1.** With $A_{lm}(\tau;x)=\int_{p>\delta}p^{-s-i\tau}Y_{lm}(\omega_y)d\nu(y)$ and $\mathbf w_l(\tau)=\min(1,\tau^2)(1+l+|\tau|)^{-N}$, $\mathbf w'(\tau)=(1+|\tau|)^{-N}$:
$$\int\Bigl[\sum_{l,m}\int\mathbf w_l|A_{lm}|^2d\tau+\sum_m\int\mathbf w'|A_{1m}|^2d\tau\Bigr]d\nu(x)\le C\mathcal E .$$

*Proof.* *Fixed $x$.* Let $\sigma=\mathbf 1_{\delta<p<\varrho}\nu$ and $\sigma_\epsilon=\sigma*\phi_\epsilon$ with a mollifier. $\sigma_\epsilon$ is a smooth density with compact support, and it has growth $C\Lambda$ with $C$ independent of $\epsilon$ (for $\varrho'\ge\epsilon$ enlarge the ball; for $\varrho'<\epsilon$ the density is $\le C\Lambda\epsilon^{s-d}$). By (A3) $\sum\int b_l|A^\epsilon_{lm}|^2d\tau=\iint B\,d\sigma_\epsilon d\sigma_\epsilon$. As $\epsilon\to0$, $A^\epsilon_{lm}(\tau)\to A_{lm}(\tau)$ for each $\tau$. On the supports $p,q>\frac\delta2$, so by (A2) $|B|\le C(\delta)(1+r^{1-s})$, and $\int_{r<\eta}r^{1-s}d\sigma_\epsilon(z)\le C\Lambda\eta$ uniformly in $\epsilon$; $B$ is continuous for distinct points. So the right side converges to $\iint B\,d\sigma d\sigma$. By Fatou's lemma ($b_l\ge0$) $\sum\int b_l|A_{lm}|^2d\tau\le\iint B\,d\sigma d\sigma$. Let $\varrho\to\infty$ in the same way ($B$ is bounded by $C(\delta)(1+r^{1-s})$ and $\nu$ is finite). By (3.1) the bracket in the lemma is $\le C\iint_{p,q>\delta}B(x;y,z)d\nu(y)d\nu(z)$.

*Integration over $x$.* Let $U_\delta=\{p,q,r>\delta\}$. On $U_\delta$ all functions are bounded, and by symmetry and (A1) $\iiint_{U_\delta}B\,d\nu^3=\frac13\iiint_{U_\delta}\operatorname{Sym}B\,d\nu^3=\frac{c_B}3\iiint_{U_\delta}\operatorname{Sym}[\mathsf K(x-y)\cdot\mathsf K(x-z)]d\nu^3=c_B\iiint_{U_\delta}\mathsf K(x-y)\cdot\mathsf K(x-z)d\nu^3$. If $p,q>\delta\ge r$, then $\frac12\le\frac pq\le2$, $|B|\le Cp^{-s-1}r^{1-s}$, and $\iint p^{-s-1}r^{1-s}\mathbf 1_{r\le\delta<p}d\nu d\nu\le C\Lambda\delta\cdot\Lambda\delta^{-1}$; similarly $|\mathsf K(x-y)\cdot\mathsf K(x-z)|\le Cp^{-2s}$ contributes $\le C\Lambda\delta^s\cdot\Lambda\delta^{-s}$. So $\iiint_{p,q>\delta}B\,d\nu^3=c_B\int|R^s_\delta\nu|^2d\nu+O(\Lambda^2\nu(\mathbb R^d))$. $\square$

**Averages.** Let $\zeta\in C_c^{N_1}((-4,4))$, where $N_1\ge\frac N2+2$ is a fixed integer, $t>0$, and
$$D^{\zeta,lm}_t(x)=\int p^{-s}\zeta'\bigl(\log\tfrac pt\bigr)Y_{lm}(\omega_y)d\nu(y).$$
These are averages of $\nu$ at the scale $t$ with cancellation: $\int\zeta'=0$. By growth $|D_t^{\zeta,lm}|\le C\Lambda\|\zeta'\|_\infty\|Y_{lm}\|_\infty$.

**Lemma 4.2.** For every $\kappa\in[1,2)$, $l\ge0$: $\ \sum_m\sum_{i\in\mathbb Z:\,2^{-i}\kappa\ge64\delta}\int|D^{\zeta,lm}_{2^{-i}\kappa}|^2d\nu\le C(1+l)^N\|\zeta\|_{C^{N_1}}^2\mathcal E.$

*Proof.* If $t\ge64\delta$, then $p\ge e^{-4}t>\delta$ whenever $\zeta'(\log\frac pt)\ne0$. So for the function $h(a)=\int_{p>\delta}p^{-s}\zeta'(\log p-a)Y_{lm}(\omega_y)d\nu(y)$ we have $D_t=h(\log t)$, and $|\hat h(\tau)|=|\widehat{\zeta'}(\pm\tau)||A_{lm}(\pm\tau)|\le C|\tau|(1+|\tau|)^{-N_1}\|\zeta\|_{C^{N_1}}|A_{lm}(\pm\tau)|$. By Sobolev's inequality on intervals of length $\frac12\log2$ and Plancherel's theorem $\sum_i|h(\log\kappa-i\log2)|^2\le C\int(1+\tau^2)|\hat h|^2d\tau\le C\|\zeta\|^2_{C^{N_1}}\int\tau^2(1+|\tau|)^{2-2N_1}|A_{lm}|^2d\tau$, and $\tau^2(1+|\tau|)^{2-2N_1}\le\min(1,\tau^2)(1+|\tau|)^{4-2N_1}\le(1+l)^N\mathbf w_l(\tau)$. Sum over $m$, integrate, and use Lemma 4.1. $\square$

(The part of Lemma 4.1 with $l=1$ and the weight $\mathbf w'$ will not be needed.)

## 5. Forms at one scale: an identity in $U(\mathfrak{sl}_2)$

**5.1 Vector fields on triangles.** Functions of a triangle are functions of $(P,Q,R)=(p^2,q^2,r^2)$. For a vertex and one of its two sides consider the vector field that dilates this side and keeps the other side and the angle fixed:
$$X=2P\partial_P+(P-Q+R)\partial_R,\ X'=2Q\partial_Q+(Q-P+R)\partial_R\ (\text{vertex }x;\ X=p\partial_p,\,X'=q\partial_q\text{ in the coordinates }p,q,\theta_x),$$
$$Y=2P\partial_P+(P+Q-R)\partial_Q,\ Y'=2R\partial_R+(Q+R-P)\partial_Q\ (\text{vertex }y;\ Y=p\partial_p,\,Y'=r\partial_r),$$
$$Z=2Q\partial_Q+(P+Q-R)\partial_P,\ Z'=2R\partial_R+(P+R-Q)\partial_P\ (\text{vertex }z;\ Z=q\partial_q,\,Z'=r\partial_r).$$
Let $\mathsf E=2(P\partial_P+Q\partial_Q+R\partial_R)$ be the generator of the dilations of the triangle. Then $X+X'=Y+Y'=Z+Z'=\mathsf E$. Put
$$H_x=X-\tfrac12\mathsf E,\quad H_y=Y-\tfrac12\mathsf E,\quad H_z=Z-\tfrac12\mathsf E,\quad E_s=\tfrac12\mathsf E+s .$$
These are linear vector fields. $H_x,H_y,H_z$ commute with $\mathsf E$, have divergence $0$, annihilate the area, and
$$[H_x,H_y]=H_y-H_x,\qquad[H_x,H_z]=-H_x-H_z,\qquad[H_y,H_z]=H_y-H_z .\tag{5.1}$$
(Direct computation; also checked by computer algebra, `check_fields.py`. They span a copy of $\mathfrak{sl}_2$: the shapes of triangles form the hyperbolic plane, and $H_x,H_y,H_z$ generate the translations along the sides of an ideal triangle.) For a function $G$
$$(X+s)(X'+s)G=(E_s+H_x)(E_s-H_x)G=(E_s^2-H_x^2)G=(pq)^{-s}\partial_{\log p}\partial_{\log q}\bigl[(pq)^sG\bigr],\tag{5.2}$$
derivatives at fixed $\theta_x$, and similarly at $y$ (sides $p,r$, angle $\theta_y$) and $z$ (sides $q,r$, angle $\theta_z$). These are the forms with cancellation in both sides at one vertex.

**Lemma 5.1.** Let $u,v$ be elements of an associative algebra with $[u,v]=u-v$, and let $\mu$ be a central element. Then
$$\bigl((u+2)^2+\mu\bigr)(v^2+\mu)-\bigl((v+2)^2+\mu\bigr)(u^2+\mu)=(4\mu+1)(u-v),$$
$$(u^2+\mu)\bigl((v-2)^2+\mu\bigr)-(v^2+\mu)\bigl((u-2)^2+\mu\bigr)=(4\mu+1)(u-v).\tag{5.3}$$

*Proof.* From $uv=vu+u-v$ we get $u^2v=vu^2+2u^2-uv-vu$, $v^2u=uv^2+2v^2-uv-vu$ and $uvu=vu^2+u^2-vu$. Hence
$[u^2,v^2]=u[u,v^2]+[u,v^2]u$ with $[u,v^2]=uv+vu-2v^2$, that is $[u^2,v^2]=u^2v+2uvu+vu^2-2uv^2-2v^2u=4(v+1)u^2-4(u+1)v^2+(u-v)$. The left side of the first identity is $[u^2,v^2]+4(u+1)v^2-4(v+1)u^2+\mu\{(u+2)^2-(v+2)^2+v^2-u^2\}=(u-v)+4\mu(u-v)$. The second identity follows from the first one by the anti-automorphism $u\mapsto-u$, $v\mapsto-v$, $\mu\mapsto\mu$ of the algebra generated by $u,v,\mu$ with this relation (it preserves the relation, since $[-v,-u]=-[u,v]=-(u-v)=(-u)-(-v)$, where the order of the products is reversed). $\square$

**Proposition 5.2.** There are polynomials $\mathcal D^{(w)}_v$, $\mathcal D_v$ ($v,w\in\{x,y,z\}$) with constant coefficients in the non-commuting operators $H_x,H_y,H_z,E_s$, such that for every smooth function $G$ of $(P,Q,R)$ and $w\in\{x,y,z\}$
$$(1-4E_s^2)H_wG=\sum_{v}(E_s^2-H_v^2)\mathcal D_v^{(w)}G,\qquad E_s^2(1-4E_s^2)G=\sum_v(E_s^2-H_v^2)\mathcal D_vG .\tag{5.4}$$

*Proof.* Let $\mu=-E_s^2$; it commutes with $H_x,H_y,H_z$, and $H_v^2+\mu=-(E_s^2-H_v^2)$. Let $\mathcal I$ be the set of the operators $\sum_v(H_v^2+\mu)A_v$, $A_v$ polynomials in $H_x,H_y,H_z,E_s$. It is a right ideal: $\mathcal IA\subset\mathcal I$. By (5.1) the pairs $(u,v)=(-H_x,-H_y),\ (H_x,-H_z),\ (H_y,H_z)$ satisfy $[u,v]=u-v$. By (5.3) $(4\mu+1)(H_y-H_x)$, $(4\mu+1)(H_x+H_z)$, $(4\mu+1)(H_y-H_z)$ belong to $\mathcal I$. Since $2H_x=(H_x+H_z)+(H_y-H_z)-(H_y-H_x)$, also $(4\mu+1)H_x$, and then $(4\mu+1)H_y$, $(4\mu+1)H_z\in\mathcal I$. Finally $\mu(4\mu+1)=(H_x^2+\mu)(4\mu+1)-(4\mu+1)H_x\cdot H_x\in\mathcal I$. $\square$

The point is that these identities are *local*: compact supports are preserved, and the operators are smooth up to the degenerate (collinear) triangles.

**5.3 Decomposition.** Let $I\Subset(0,\infty)$ be an open interval and $\mathcal T(I)$ the set of the functions $F=F(p,q,\gamma)$, $\gamma=\cos\theta_x$, in $C_c^\infty(I\times I\times[-1,1])$ (smooth up to $\gamma=\pm1$). In the coordinates $\lambda=\log\sqrt{pq}$, $t=\log\frac pq$, $\gamma$ we have
$$dm:=\mathrm{Area}^{s-3}dP\,dQ\,dR=c_se^{2s\lambda}(1-\gamma^2)^{\frac{s-3}2}d\lambda\,dt\,d\gamma,\quad\mathsf E=\partial_\lambda,\quad H_x=\partial_t,\quad H_y=(1-e^t\gamma)\partial_t+\tfrac12e^t\gamma\partial_\lambda+e^t(1-\gamma^2)\partial_\gamma,\tag{5.5}$$
and $H_z=-(1-e^{-t}\gamma)\partial_t+\frac12e^{-t}\gamma\partial_\lambda+e^{-t}(1-\gamma^2)\partial_\gamma$. So all these fields preserve $\mathcal T(I)$. Let
$$I_0(F)=\int F\,dm,\qquad I_1(F)=\int F\log(\mathrm{Area})\,dm .$$

**Lemma 5.3.** Let $F\in\mathcal T(I)$ with $I_0(F)=I_1(F)=0$, and let $I\Subset I'$. There are $F_1,N_x,N_y\in\mathcal T(I')$ with $F=E_s^2F_1+H_xN_x+H_yN_y$, and for every $k$ their $C^k$ norms are at most $C\|F\|_{C^{k'}}$, $k'=k'(k)$, $C=C(k,I,I')$.

*Proof.* Write $F=e^{-2s\lambda}F^\sharp(\lambda,t,\gamma)$. As $\mathsf E=\partial_\lambda$, $E_sF=e^{-2s\lambda}\frac12\partial_\lambda F^\sharp$. So $e^{-2s\lambda}\Psi$ with $\Psi$ of compact support is of the form $E_s^2F_1$, $F_1$ of compact support, if and only if $\int\Psi d\lambda=\int\lambda\Psi d\lambda=0$ for all $(t,\gamma)$. I write $\equiv$ for equality up to such terms and terms $H_xN_x+H_yN_y$. All supports below lie in $\mathcal T(I')$ if the auxiliary functions are chosen with small supports about suitable points (after a dilation let $0$ be an interior point of the $\lambda$-range and of the $t$-range). Put $d\sigma=(1-\gamma^2)^{(s-3)/2}dt\,d\gamma$.

(a) *Claim.* Let $M(t,\gamma)$ be smooth on $\mathbb R\times[-1,1]$ with compact support and $\iint M\,d\sigma=0$. There is a smooth function $k_1(t,\gamma)$ with compact support such that $e^{-2s\lambda}M\eta(\lambda)=H_xN_x+H_yN_y-e^{-2s\lambda}k_1\eta'(\lambda)$ for every $\eta\in C_c^\infty(\mathbb R)$, with suitable $N_x,N_y$, and $\iint k_1d\sigma=\frac14\iint M\log(1-\gamma^2)d\sigma$.
Let $\bar M(\gamma)=\int M\,dt$ and $\chi\in C_c^\infty(\mathbb R)$, $\int\chi=1$. Then $M-\chi\bar M=\partial_tn$ with $n$ of compact support, and $e^{-2s\lambda}(M-\chi\bar M)\eta=H_x(e^{-2s\lambda}n\eta)$. As $\int\bar M(1-\gamma^2)^{(s-3)/2}d\gamma=0$, the function
$$k(\gamma)=(1-\gamma^2)^{-\frac{s-1}2}\int_{-1}^\gamma\bar M(\gamma')(1-\gamma'^2)^{\frac{s-3}2}d\gamma'=-(1-\gamma^2)^{-\frac{s-1}2}\int_\gamma^1\bar M(\gamma')(1-\gamma'^2)^{\frac{s-3}2}d\gamma'$$
is smooth on $[-1,1]$: near $-1$ substitute $\gamma'=-1+(1+\gamma)\xi$ in the first formula; here $s>1$ is used. Put
$N_y=e^{-2s\lambda}\eta\chi k\,e^{-t}$ and $N_x'=e^{-2s\lambda}\eta\chi k\,(\gamma-e^{-t})$. By (5.5) $N_x'H_x+N_yH_y=e^{-2s\lambda}\eta\chi k\bigl[(1-\gamma^2)\partial_\gamma+\frac\gamma2\partial_\lambda\bigr]$. $H_x$ and $H_y$ have divergence $0$ with respect to $dm$, because they have divergence $0$ in the variables $P,Q,R$ and annihilate the area. So $H_xN_x'+H_yN_y$ is the divergence of this field with respect to $dm$:
$$H_xN_x'+H_yN_y=e^{-2s\lambda}\eta\chi(1-\gamma^2)^{-\frac{s-3}2}\partial_\gamma\bigl[(1-\gamma^2)^{\frac{s-1}2}k\bigr]+e^{-2s\lambda}\tfrac\gamma2\chi k\eta'=e^{-2s\lambda}\eta\chi\bar M+e^{-2s\lambda}\tfrac\gamma2\chi k\eta' .$$
So the claim holds with $k_1=\frac\gamma2k(\gamma)\chi(t)$. By partial integration $\int\bar M\log(1-\gamma^2)(1-\gamma^2)^{\frac{s-3}2}d\gamma=\int\log(1-\gamma^2)\,\partial_\gamma[(1-\gamma^2)^{\frac{s-1}2}k]d\gamma=2\int\gamma k(1-\gamma^2)^{\frac{s-3}2}d\gamma=4\iint k_1d\sigma$.

(b) Let $M=\int F^\sharp d\lambda$, $M_1=\int\lambda F^\sharp d\lambda$, and $\eta_0,\eta_1\in C_c^\infty(\mathbb R)$ with $\int\eta_0=1$, $\int\lambda\eta_0=0$, $\int\eta_1=0$, $\int\lambda\eta_1=1$. Then $F\equiv e^{-2s\lambda}(M\eta_0+M_1\eta_1)$. Since $\log\mathrm{Area}=2\lambda+\frac12\log(1-\gamma^2)-\log2$, the hypotheses say $\iint M\,d\sigma=0$ and $2\iint M_1d\sigma+\frac12\iint M\log(1-\gamma^2)d\sigma=0$. By (a) $e^{-2s\lambda}M\eta_0\equiv-e^{-2s\lambda}k_1\eta_0'$, and $-\eta_0'-\eta_1$ has vanishing moments of order 0 and 1. So $F\equiv e^{-2s\lambda}(k_1+M_1)\eta_1$, and $\iint(k_1+M_1)d\sigma=\frac14\iint M\log(1-\gamma^2)d\sigma+\iint M_1d\sigma=0$. By (a) again $F\equiv-e^{-2s\lambda}k_1^*\eta_1'$ with some smooth $k_1^*(t,\gamma)$, and $\int\eta_1'=0$, $\int\lambda\eta_1'=-\int\eta_1=0$. So $F\equiv0$. The bounds for the norms are clear from the construction. $\square$

**Proposition 5.4 (forms at one scale).** Let $F\in\mathcal T(I)$, $I_0(F)=I_1(F)=0$. There are $G_x,G_y,G_z\in\mathcal T(I')$ with $\|G_v\|_{C^k}\le C\|F\|_{C^{k'}}$ such that for all triangles
$$F(T)=\int_{\mathbb R}\tfrac12e^{-|\eta|}e^{2s\eta}\,\widehat G(e^\eta T)\,d\eta,\qquad\widehat G=\sum_{v\in\{x,y,z\}}(E_s^2-H_v^2)G_v .$$

*Proof.* In the notation of Lemma 5.3, $1-4E_s^2$ acts on $F^\sharp$ as $1-\partial_\lambda^2$. The inverse is the convolution with $\frac12e^{-|\lambda|}$, that is, $\mathcal AF(T)=\int\frac12e^{-|\eta|}e^{2s\eta}F(e^\eta T)d\eta$ satisfies $(1-4E_s^2)\mathcal AF=\mathcal A(1-4E_s^2)F=F$. $\mathcal A$ commutes with $H_v$ and $E_s$. By Lemma 5.3 and Proposition 5.2
$$F=\mathcal A(1-4E_s^2)\bigl(E_s^2F_1+H_xN_x+H_yN_y\bigr)=\mathcal A\sum_v(E_s^2-H_v^2)\bigl(\mathcal D_vF_1+\mathcal D_v^{(x)}N_x+\mathcal D_v^{(y)}N_y\bigr).\qquad\square$$

## 6. One scale: the estimate

**Proposition 6.1.** Let $I\Subset(0,\infty)$. There are $k_0$, $C_I$, $C$ depending on $d,s,I$ (and the constants in (3.1)) such that for $\kappa\in[1,2)$, $t_j=2^{-j}\kappa$ and all $F_j\in\mathcal T(I)$ with $\|F_j\|_{C^{k_0}}\le1$ and $I_0(F_j)=I_1(F_j)=0$
$$\sum_{j:\,t_j\ge C_I\delta}\Bigl|\iiint t_j^{-2s}F_j\bigl(\tfrac p{t_j},\tfrac q{t_j},\cos\theta_x\bigr)d\nu^3\Bigr|\le C\mathcal E .$$

*Proof.* Let $I\Subset I'=(\frac1{a},a)$ and $C_I=64a$. *Trivial bound:* if $|\Phi|\le1$ and $\Phi=0$ unless two sides with a common vertex are $\le at$ and $\le bt$, then $|\iiint t^{-2s}\Phi\,d\nu^3|\le C_ab^s\Lambda^2\nu(\mathbb R^d)$, by growth.

*Reduction.* Insert Proposition 5.4 (scaled by $t_j$). With $t=t_je^{-\eta}$ we have $t_j^{-2s}e^{2s\eta}\widehat G_j(e^\eta T/t_j)=t^{-2s}\widehat G_j(T/t)$. So the sum is at most $\int\frac12e^{-|\eta|}\sum_j|\iiint(t_je^{-\eta})^{-2s}\widehat G_j(T/(t_je^{-\eta}))d\nu^3|d\eta$. The terms with $t_je^{-\eta}<C_I\delta$ are at most $C\Lambda^2\nu(\mathbb R^d)$ each, and $\sum_{t_j\ge C_I\delta}\int_{e^\eta>t_j/(C_I\delta)}e^{-|\eta|}d\eta\le C$. For fixed $\eta$ the numbers $t_je^{-\eta}$ form again a geometric progression with ratio 2. So it is enough to prove for each vertex $v$ and all $G_j\in\mathcal T(I')$ with $\|G_j\|_{C^{k_1}}\le1$, with $\kappa$ arbitrary,
$$\sum_{j:\,t_j\ge C_I\delta}\Bigl|\iiint t_j^{-2s}\bigl[(E_s^2-H_v^2)G_j\bigr](T/t_j)\,d\nu^3\Bigr|\le C\mathcal E.\tag{6.1}$$

*The vertex $v=y$.* The sides at $y$ are $p$ and $r$, let $\gamma_y=\cos\theta_y$. On $\operatorname{supp}G_j$ we have $p,q\in I'$, $0\le r\le2a$, $q=(p^2+r^2-2pr\gamma_y)^{1/2}$ and $\gamma=(p-r\gamma_y)/q$. So $G_j$ is a smooth function of $(p,r,\gamma_y)\in I'\times[0,2a]\times[-1,1]$, with bounded derivatives. Let $\chi_0\in C_c^\infty((\frac12,2))$, $\sum_{i\in\mathbb Z}\chi_0(2^ir)=1$ for $r>0$. Then $G_j=\sum_{i\ge-i_0}G_j\chi_0(2^ir)$, and by (5.2) at the vertex $y$
$$(E_s^2-H_y^2)\bigl(G_j\chi_0(2^ir)\bigr)=(pr)^{-s}2^{-is}\,[\partial_a\partial_bg_{ij}](\log p,\log(2^ir),\gamma_y),\qquad g_{ij}(a,b,\gamma_y)=e^{s(a+b)}\chi_0(e^b)G_j\big|_{p=e^a,\,r=2^{-i}e^b}.$$
The functions $g_{ij}$ are bounded in $C^{k_1}$ uniformly in $i,j$ and have their supports in $[-\log a,\log a]\times[-\log2,\log2]\times[-1,1]$. (The sum over $i$ converges in the integral because of the factor $2^{-is}$ in the trivial bound: the $i$-th term is $O(1)$ and vanishes unless $p\le a$, $r\le2^{1-i}$.) I expand in $\gamma_y=\omega\cdot\omega'$: $g_{ij}=\sum_lg_{ijl}(a,b)P_l(\gamma_y)$. Since $\omega'\mapsto g_{ij}(a,b,\omega\cdot\omega')$ is a smooth function on the sphere, repeated application of the spherical Laplacian gives $\|g_{ijl}\|_{C^{k_2}}\le C(1+l)^{-k_3}$, where $k_2,k_3$ are as large as we like if $k_1$ is large. Finally, with a bounded open interval $J\subset(-4,4)$ if $a$ is small — in general one replaces $(-4,4)$ in Section 4 by a larger interval and 64 by a larger constant — and $\psi\in C_c^\infty(J)$ equal to 1 on the supports, $e_\alpha(a)=e^{2\pi i\alpha a/|J|}$: $g_{ijl}(a,b)=\sum_{\alpha,\beta\in\mathbb Z}c^{ijl}_{\alpha\beta}(\psi e_\alpha)(a)(\psi e_\beta)(b)$, $|c^{ijl}_{\alpha\beta}|\le C(1+l)^{-k_3}(1+|\alpha|+|\beta|)^{-k_2}$. So the integral in (6.1), restricted to the $i$-th piece, equals
$$2^{-is}\sum_{l,\alpha,\beta}c_{\alpha\beta}^{ijl}D_l^{-1}\sum_m\int D_{t_j}^{\psi e_\alpha,lm}(y)\,D^{\psi e_\beta,lm}_{2^{-i}t_j}(y)\,d\nu(y),$$
because $t_j^{-2s}(\frac p{t_j})^{-s}(\frac r{t_j})^{-s}=(pr)^{-s}$. Here is the point of the whole construction: *both* factors are averages with cancellation. For the $i$ with $2^{-i}t_j\ge C_I\delta$ use the Cauchy–Schwarz inequality in $(j,m,y)$ and Lemma 4.2: for fixed $i,l,\alpha,\beta$ the sum over $j$ is at most $C2^{-is}(1+l)^{N-k_3}(1+|\alpha|)^{N_1}(1+|\beta|)^{N_1}(1+|\alpha|+|\beta|)^{-k_2}\mathcal E$, which can be summed over $i\ge-i_0,l,\alpha,\beta$. For the $i$ with $2^{-i}t_j<C_I\delta$ use the trivial bound $C2^{-is}\Lambda^2\nu(\mathbb R^d)$; the sum over these $i$ is $\le C(\delta/t_j)^s\Lambda^2\nu(\mathbb R^d)$, and the sum over $j$ is $\le C\Lambda^2\nu(\mathbb R^d)$. This proves (6.1) for $v=y$. The vertex $z$ is the same with $q$ in place of $p$. For $v=x$ both sides $p,q$ are in $I'$, no partition is needed, and the rest of the argument is the same. $\square$

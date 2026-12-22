Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): boundedness of the boundary doubling index beyond the Dini condition

Work started at 01:02 PT, Tuesday 22 December 2026. From this repository only `blind_statements_A.md` was read. The first version, with all proofs of Sections 3–7, was saved at 01:15 PT; the search of the literature started at 01:20 PT.

## 1. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 (dichotomy with a rate) | **VALID** | Section 6 |
| Theorem 2 (boundedness under (2)) | **VALID** | Section 7 |
| Corollary 3 | **VALID** | Section 7 |
| Lemma 4 (no crossing of half-integers) | **VALID**, in a slightly stronger form | Section 5 |

No statement needs a correction. The proofs give a little more:

* in Lemma 4 the hypothesis $N_u(p,r_0)\le\mu_k-\frac12$ can be replaced by $N_u(p,r_0)\le\mu_k$, and the ball $B(p,64r_0)$ by $B(p,2r_0)$;
* $\rho_0$ and $\Phi$ can be chosen independent of $L$.

**Route.** (1) Near $p$ the domain is a graph over the tangent plane with Lipschitz constant $\tau\le2\omega(128r)$. (2) The theorem of Kukavica and Nyström, applied at an interior point at distance $\sim\tau r$ from $p$, makes $\log H(p,\cdot)$ convex in $\log r$ up to an error $O(\tau N)$. This gives the growth bound with an absolute exponent and the control at intermediate radii. (3) For harmonic functions in a half-space, $r^{-K}H(r)$ with $K=2k+1+d$ is a sum of odd powers of $r$, so it is convex in $\log r$ with a fixed gain. After flattening, $u$ is a small perturbation of such a function: the separated equation with half-integer growth $k+\frac12$ has a solution operator whose kernel is bounded by $1$, for all $k$ and $d$. The relative error is $O(\tau k)$. So $r^{-K}H(r)$ cannot start to decrease as $r\downarrow0$ when $\tau k$ is small.

## 2. Notation

$\ell=\log2$; $K_k=2k+1+d$, so $\mu_k=K_k\ell$; $S_+=\{\theta\in S^{d-1}:\theta_d>0\}$; $\mathbb R^d_+=\{z_d>0\}$; $B_r^+=B_r\cap\mathbb R^d_+$. $C(d)$ denotes constants that depend only on $d$ and may change from line to line; they never depend on $k$.

**Setting $(\tau,r)$.** $D\subset\mathbb R^d$ is a domain, $p\in\partial D$, $r>0$, $0<\tau<1$; in some orthonormal frame centred at $p$
$$D\cap B(p,2r)=\{y\in B(p,2r):y_d>g(y')\},\qquad g(0)=0,\quad\operatorname{Lip}(g)\le\tau ;$$
$u\in C(\overline D)$, $u\not\equiv0$, is harmonic in $D$ and $u=0$ on $\partial D\cap B(p,2r)$. (If $\operatorname{Lip}(g)=0$, every small $\tau>0$ is admissible.) Since $D$ is connected and $u$ is real analytic, $H_u(y,\varrho)>0$ for all $y\in\overline D$, $\varrho>0$.

## 3. Geometry and log-convexity

### Lemma A (graph over the tangent plane)
*Let $p\in\partial\Omega\cap B_{1/4}$, $0<R\le\frac12$ and $\varpi:=\omega(R)\le\frac14$. Let $n_0=(-\nabla f(p'),1)/\sqrt{1+|\nabla f(p')|^2}$ and take an orthonormal frame centred at $p$ with last axis $n_0$ and coordinates $Y=(Y',Y_d)$. There is $G:\{|Y'|<R/2\}\to\mathbb R$ with $G(0)=0$, $\operatorname{Lip}(G)\le\tan\varpi\le2\omega(R)$ and $\Omega\cap B(p,R/2)=\{Y\in B(p,R/2):Y_d>G(Y')\}$.*

*Proof.* For $q\in\mathbb R^{d-1}$ let $n(q)=(-q,1)/\sqrt{1+|q|^2}$. Then $|dn(q)\xi|^2=\frac{|\xi|^2}{1+|q|^2}-\frac{(q\cdot\xi)^2}{(1+|q|^2)^2}\le|\xi|^2$, so the angle between $n(q_1)$ and $n(q_2)$ is at most $|q_1-q_2|$. Put $F(y)=y_d-f(y')$ in $B(p,R)\subset B_{3/4}$. There $\nabla F$ is a positive multiple of $n(\nabla f(y'))$, which makes with $n_0$ an angle at most $|\nabla f(y')-\nabla f(p')|\le\omega(R)=\varpi$. Hence, in $B(p,R)$:
(1) $F$ is strictly increasing in the direction $n_0$;
(2) $\partial_eF\ge0$ for every unit vector $e$ that makes an angle at most $\frac\pi2-\varpi$ with $n_0$.
Let $P=(Y_1',t)\in B(p,R)$ with $F(P)=0$, let $|Y_2'|<R/2$ and $P_\pm=(Y_2',\,t\pm\tan\varpi\,|Y_2'-Y_1'|)$. If the segments $[P,P_\pm]$ lie in $B(p,R)$, then $F(P_-)\le0\le F(P_+)$ by (2). First take $P=p$: then $P_\pm\in B(p,R)$ because $\tan\varpi<1$. With (1) we get exactly one number $G(Y_2')$ with $F(Y_2',G(Y_2'))=0$ on the vertical chord of $B(p,R)$ over $Y_2'$; it satisfies $|G(Y_2')|\le\tan\varpi\,|Y_2'|$, and for $Y\in B(p,R)$ with $|Y'|<R/2$ we have $F(Y)>0$ if and only if $Y_d>G(Y')$. Now take $P=(Y_1',G(Y_1'))$ with $|Y_1'|<R/2$: the last coordinate of $P_\pm$ is at most $\frac32R\tan\frac14<\frac R2$ in modulus, so $P_\pm\in B(p,R)$, and we get $|G(Y_2')-G(Y_1')|\le\tan\varpi\,|Y_2'-Y_1'|$. Since $B(p,R)\subset B_1$, $\Omega\cap B(p,R)=\{F>0\}\cap B(p,R)$. $\square$

### Lemma B (log-convexity with an interior centre)
*In the setting $(\tau,r)$ with $\tau\le\frac14$ let $R,s>0$, $s>2\tau R$, $s+R<2r$, and $x=p+se_d$. Then $t\mapsto\log H_u(x,e^t)$ is convex on $(-\infty,\log R)$.*

*Proof.* Let $p=0$. For a function $\gamma$ with $\operatorname{Lip}(\gamma)\le\tau$ and $0\le t\le1$,
$$\gamma(ty')-t\gamma(y')=(1-t)\gamma(0)+(1-t)[\gamma(ty')-\gamma(0)]+t[\gamma(ty')-\gamma(y')]\le(1-t)\gamma(0)+2\tau t(1-t)|y'| .\tag{3}$$
So if $y_d>\gamma(y')$, $|y'|\le R'$ and $\sigma\ge\gamma(0)+2\tau R'$, $\sigma>\gamma(0)$, then the segment from $(0,\sigma)$ to $y$ lies in $\{y_d>\gamma(y')\}$: the height of its point $(ty',(1-t)\sigma+ty_d)$ minus $\gamma(ty')$ is at least $(1-t)(\sigma-\gamma(0)-2\tau t|y'|)+t(y_d-\gamma(y'))>0$. $(4)$

*Smooth domains from inside.* Let $R_2\in(s+R,2r)$. For small $\varepsilon>0$ let $g_\varepsilon$ be the mollification of $g$ at scale $\varepsilon$ plus $\tau\varepsilon$. Then $g_\varepsilon\in C^\infty$, $\operatorname{Lip}(g_\varepsilon)\le\tau$, $g\le g_\varepsilon\le g+2\tau\varepsilon$. Let $U_\varepsilon=\{y\in B_{R_2}:y_d>g_\varepsilon(y')\}\subset D$. By (4) with $\sigma=g_\varepsilon(0)+2\tau R_2<R_2$ it is star-shaped, hence a domain, and it satisfies the exterior cone condition. Let $\eta_\varepsilon=\max\{|u(y)|:|y|\le R_2,\ g(y')\le y_d\le g_\varepsilon(y')\}$; it tends to $0$ because $u$ is continuous and vanishes on the graph of $g$. Let $T_\varepsilon(a)=a-\max(-\eta_\varepsilon,\min(a,\eta_\varepsilon))$, and let $u_\varepsilon\in C(\overline{U_\varepsilon})$ be harmonic in $U_\varepsilon$ with $u_\varepsilon=0$ on the graph part of $\partial U_\varepsilon$ and $u_\varepsilon=T_\varepsilon(u)$ on the spherical part. These data are continuous, since $|u|\le\eta_\varepsilon$ where the two parts meet. On $\partial U_\varepsilon$ we have $|u_\varepsilon-u|\le\eta_\varepsilon$, so the same holds in $U_\varepsilon$ by the maximum principle.

*Application of the theorem of Kukavica and Nyström* with $D'=U_\varepsilon$, $u'=u_\varepsilon$ ($\not\equiv0$ for small $\varepsilon$), the point $x$, and a ball $B$ centred at $q_\varepsilon=(0,g_\varepsilon(0))\in\partial U_\varepsilon$ with radius slightly larger than $R+s$. For small $\varepsilon$: $B(x,R)\subset B\subset B_{R_2}$, $\partial U_\varepsilon\cap B$ is a piece of the graph of $g_\varepsilon$, $x\in U_\varepsilon$, and $U_\varepsilon\cap B(x,R)=\{y\in B(x,R):y_d>g_\varepsilon(y')\}$ is star-shaped with respect to $x$ by (4), because $s>g_\varepsilon(0)+2\tau R$. The theorem says that $\log H_{u_\varepsilon}(x,e^t)$ is convex for $t<\log R$. As $\varepsilon\to0$, $H_{u_\varepsilon}(x,\varrho)\to H_u(x,\varrho)$ for $\varrho<R$, because $|u_\varepsilon-u|\le\eta_\varepsilon$ in $U_\varepsilon$ and $|D\cap B_{R_2}\setminus U_\varepsilon|\to0$. So the convexity passes to the limit. $\square$

### Lemma C (consequences at the boundary point)
*In the setting $(\tau,r)$ with $\tau\le\frac1{1000}$ put $\delta=-\log(1-32\tau)$; then $32\tau\le\delta\le34\tau$. Let $L(t)=\log H_u(p,re^t)$ for $t\le\ell$ and $N=N_u(p,r)=L(\ell)-L(0)$.*
*(a) $N_u(p,\varrho)\le(1+300\tau)N$ for $\frac r4\le\varrho\le r$.*
*(b) If $K>0$ and $N\le K\ell$, then $L(t)\le L(0)+K(t+2\delta)$ for $0\le t\le\ell$, and $L(-\log(1+\tau))\ge L(0)-3\delta K$.*
*(c) If $K>0$ and $L(-\ell)\le L(0)-K\ell$, then $L(t)\le L(0)+K(t+2\delta)$ for $-\ell\le t\le0$.*

*Proof.* Let $p=0$, $r=1$, $s=8\tau$, $x=se_d$ and $\Lambda(t)=\log H_u(x,e^t)$. For every $R<2-s$ we have $s>4\tau>2\tau R$; so by Lemma B $\Lambda$ is convex on $(-\infty,\log(2-s))$. This interval contains $\ell-\delta$, since $2e^{-\delta}=2-64\tau<2-8\tau$. If $\varrho\ge\frac14$, then $s\le32\tau\varrho$; hence $B(x,\varrho(1-32\tau))\subset B(0,\varrho)\subset B(x,\varrho(1+32\tau))$, and $1+32\tau\le e^\delta$. Therefore
$$\Lambda(t-\delta)\le L(t)\quad(-2\ell\le t\le\ell),\qquad L(t)\le\Lambda(t+\delta)\quad(-2\ell\le t\le\ell-2\delta).\tag{5}$$
In particular $\Lambda(\ell-\delta)-\Lambda(\delta)\le L(\ell)-L(0)=N$, and by convexity
$$\Lambda(b)-\Lambda(a)\le\frac{b-a}{\ell-2\delta}\,N\qquad\text{if }a<b,\ a\le\delta,\ b\le\ell-\delta .\tag{6}$$
(a) Let $\varrho=e^t$. If $-2\ell\le t\le-2\delta$, then by (5), (6) $L(t+\ell)-L(t)\le\Lambda(t+\ell+\delta)-\Lambda(t-\delta)\le\frac{\ell+2\delta}{\ell-2\delta}N$. If $-2\delta<t\le0$, then $L(t+\ell)-L(t)\le L(\ell)-\Lambda(t-\delta)\le N+\Lambda(\delta)-\Lambda(t-\delta)\le N+\frac{4\delta}{\ell-2\delta}N$. Both factors equal $1+\frac{4\delta}{\ell-2\delta}\le1+300\tau$.
(b) For $0\le t\le\ell-2\delta$ write $t+\delta=(1-\vartheta)(-\delta)+\vartheta(\ell-\delta)$, $\vartheta=\frac{t+2\delta}\ell\in[0,1]$. By (5) and convexity $L(t)\le\Lambda(t+\delta)\le(1-\vartheta)L(0)+\vartheta L(\ell)\le L(0)+\vartheta K\ell$. For $t>\ell-2\delta$ use $L(t)\le L(\ell)\le L(0)+K\ell$. The second claim: $L(0)-L(-\log(1+\tau))\le\Lambda(\delta)-\Lambda(-\log(1+\tau)-\delta)\le\frac{2\delta+\tau}{\ell-2\delta}K\ell\le3\delta K$.
(c) For $-\ell\le t\le-2\delta$ write $t+\delta=(1-\vartheta)(-\ell-\delta)+\vartheta(-\delta)$, $\vartheta=\frac{t+2\delta+\ell}\ell\in[0,1]$. Then $L(t)\le\Lambda(t+\delta)\le(1-\vartheta)L(-\ell)+\vartheta L(0)\le L(0)-(1-\vartheta)K\ell=L(0)+K(t+2\delta)$. For $t>-2\delta$ use $L(t)\le L(0)$. $\square$

## 4. The half-space

Let $\{Y_{jm}\}$, $j\ge1$, be an orthonormal basis of $L^2(S_+)$ that consists of restrictions of spherical harmonics of degree $j$ which are odd in $\theta_d$. They are the Dirichlet eigenfunctions of $S_+$, with eigenvalues $\lambda_j^2$, $\lambda_j=\sqrt{j(j+d-2)}$; so $\{Y_{jm}/\lambda_j\}$ is an orthonormal basis of $W^{1,2}_0(S_+)$ with the norm $\|\nabla_\theta\cdot\|_2$. Note $2\lambda_j\le2j+d-2$.

### Lemma D (convexity with a gain)
*Let $k\ge1$ be an integer, $K=2k+1+d$, $\rho>1$. Let $v\in L^2(B_\rho^+)$ be harmonic in $B_\rho^+$, $v\in W^{1,2}(B^+_{r})$ with zero trace on $\{z_d=0\}$ for every $r<\rho$, and $h_v(r)=r^{-K}\int_{B_r^+}v^2$. Then $h_v(\rho)+h_v(1/\rho)\ge(\rho+\rho^{-1})\,h_v(1)$.*

*Proof.* The odd reflection of $v$ is harmonic in $B_\rho$. So $v(r\theta)=\sum_{j,m}\alpha_{jm}r^jY_{jm}(\theta)$ and $\int_{B_r^+}v^2=\sum_jc_jr^{2j+d}$ with $c_j\ge0$, for $r<\rho$, and for $r=\rho$ by monotone convergence. Hence $h_v(r)=\sum_jc_jr^{m_j}$, where $m_j=2j-2k-1$ is an odd integer. Since $|m_j|\ge1$, $\rho^{m_j}+\rho^{-m_j}\ge\rho+\rho^{-1}$. $\square$

### Lemma E (a solution operator for half-integer growth)
*Let $k\ge1$ be an integer, $\kappa=k+\frac12$, $0<s_0<s_1$, and let $F\in L^2(\mathbb R^d_+;\mathbb R^d)$ vanish outside $\{s_0<|z|<s_1\}$. There is $w$ with $w\in W^{1,2}(B_r^+)$ for every $r<\infty$, with zero trace on $\{z_d=0\}$ and $\Delta w=\operatorname{div}F$ in $\mathbb R^d_+$, such that*
$$r^{-\kappa}\,\|w(r\,\cdot)\|_{L^2(S_+)}\le\sqrt2\int_{s_0}^{s_1}s^{1-\kappa}\,\|F(s\,\cdot)\|_{L^2(S_+)}\,\frac{ds}s\qquad\text{for all }r>0 .\tag{7}$$

*Proof.* Write $F=F_r\theta+F_\theta$ (radial and tangential part), $r=e^t$, and
$$\gamma_{jm}(t)=e^{(1-\kappa)t}\int_{S_+}F_r(e^t\theta)Y_{jm}\,d\theta,\qquad\beta_{jm}(t)=e^{(1-\kappa)t}\int_{S_+}F_\theta(e^t\theta)\cdot\frac{\nabla_\theta Y_{jm}}{\lambda_j}\,d\theta .$$
By Parseval and Bessel $\sum(\gamma_{jm}^2+\beta_{jm}^2)(t)\le\Gamma(t)^2$, $\Gamma(t)=e^{(1-\kappa)t}\|F(e^t\cdot)\|_{L^2(S_+)}$. We look for $w(e^t\theta)=e^{\kappa t}\sum V_{jm}(t)Y_{jm}(\theta)$. Separation of variables turns $\Delta w=\operatorname{div}F$ into
$$(\partial_t+P)(\partial_t+Q)V_{jm}=(\partial_t+\kappa+d-2)\gamma_{jm}-\lambda_j\beta_{jm},\qquad P=\kappa-j,\quad Q=\kappa+j+d-2 .\tag{8}$$
Here $|P|\ge\frac12$ because $\kappa$ is a half-integer, $Q>0$ and $Q-P=2j+d-2$. For $a\ne0$ let $E_a(t)=e^{-at}1_{\{t>0\}}$ if $a>0$ and $E_a(t)=-e^{-at}1_{\{t<0\}}$ if $a<0$. Then $(\partial_t+a)E_a=\delta_0$, $|E_a|\le1$ and $|a|\,\|E_a\|_{L^1}=1$. By partial fractions
$$V_{jm}=\Bigl(\tfrac{j+d-2}{2j+d-2}E_P+\tfrac{j}{2j+d-2}E_Q\Bigr)*\gamma_{jm}-\tfrac{\lambda_j}{2j+d-2}\,(E_P-E_Q)*\beta_{jm}\tag{9}$$
solves (8). Both kernels are bounded by $1$ in modulus (for the second one use $2\lambda_j\le2j+d-2$). By Minkowski's inequality in $\ell^2$,
$$\Bigl(\sum V_{jm}(t)^2\Bigr)^{1/2}\le\int\Bigl[\Bigl(\sum\gamma_{jm}^2\Bigr)^{1/2}+\Bigl(\sum\beta_{jm}^2\Bigr)^{1/2}\Bigr]dt'\le\sqrt2\int\Gamma(t')\,dt',$$
which is (7).
*Regularity.* From (9), $|a|\|E_a\|_{L^1}=1$ and $\lambda_j/|\kappa-j|\le C(k,d)$ we get $\sum(\|\partial_tV_{jm}\|_{L^2(\mathbb R)}^2+\lambda_j^2\|V_{jm}\|^2_{L^2(\mathbb R)})\le C(k,d)\int\Gamma^2<\infty$ (this constant is used only here). Since $\int_{B_r^+}|\nabla w|^2=\int_{-\infty}^{\log r}e^{(2\kappa+d-2)t}\sum[(V_{jm}'+\kappa V_{jm})^2+\lambda_j^2V_{jm}^2]\,dt$ and $2\kappa+d-2>0$, $w\in W^{1,2}(B_r^+)$; its trace on $\{z_d=0\}$ is zero because the $Y_{jm}$ are in $W_0^{1,2}(S_+)$. For $\varphi\in C_c^\infty(\mathbb R^d_+)$ expand $\varphi(e^t\theta)=\sum\varphi_{jm}(t)Y_{jm}(\theta)$; by Parseval in $L^2(S_+)$ and in $W^{1,2}_0(S_+)$ the identity $\int\nabla w\cdot\nabla\varphi=\int F\cdot\nabla\varphi$ splits into the weak forms of (8). $\square$

*Remark.* The operator of Lemma E removes from the usual solution the harmonic polynomials of degree $\le k$ for $|z|$ small. This is why the error at the scale $\frac12$ is small relative to $2^{-K}$, uniformly in $k$.

## 5. Lemma 4

### Proposition F (one step)
*There is $c_1=c_1(d)\in(0,1)$ such that in the setting $(\tau,r)$: if $k\ge1$ is an integer, $\tau(1+\mu_k)\le c_1$ and $N_u(p,r)\le\mu_k$, then $N_u(p,\frac r2)\le\mu_k$.*

*Proof.* Let $p=0$, $r=1$, $H(\varrho)=H_u(0,\varrho)$, $\kappa=k+\frac12$, $K=2\kappa+d$; so $\mu_k=K\ell$ and $2\le K/\kappa\le2+d$. Let $\varepsilon=\varepsilon(d)\in(0,\frac18]$ be chosen at the end, and
$$a=\frac\varepsilon\kappa\le\frac1{12},\qquad\rho=2(1-4a)\in[\tfrac43,2) .$$
$c_1$ will be small, depending on $\varepsilon$ and $d$. We have $\tau K\le c_1/\ell$; so we may assume $\tau\le\min(a,\frac1{1000})$, and with $\delta$ from Lemma C, $\delta K\le34\tau K\le50c_1$ is as small as we like. Suppose that the claim fails: $H(1)>2^KH(\frac12)$. Put $A=H(1)$.

*Step 1 (all radii between $\frac12$ and $2$).* By hypothesis $N\le K\ell$, and $L(-\ell)<L(0)-K\ell$. So Lemma C (b), (c) give
$$H(\varrho)\le e^{2\delta K}A\,\varrho^K\quad(\tfrac12\le\varrho\le2),\qquad H\bigl(\tfrac1{1+\tau}\bigr)\ge e^{-3\delta K}A .\tag{10}$$

*Step 2 (flattening).* Let $\psi(y)=(y',y_d-g(y'))$. It has Jacobian $1$ and $|\psi(y)-y|\le\tau|y'|$; so $|y|/(1+\tau)\le|z|$ and $|z|\le(1+\tau)|y|$ for $z=\psi(y)$. Let $\tilde u=u\circ\psi^{-1}$. It is defined in $B^+_{2/(1+\tau)}$ and satisfies $\operatorname{div}(\mathcal A\nabla\tilde u)=0$ there, with $\mathcal A=D\psi(D\psi)^T$, $|\mathcal A-I|\le2\tau+\tau^2\le3\tau$. (Caccioppoli's inequality for the truncations $(\pm u-\varepsilon')_+$, whose supports in smaller balls are compact subsets of $D$, shows that $u$ is in $W^{1,2}$ of $D\cap B_{r'}$, $r'<2$, with zero trace on the graph; so $\tilde u\in W^{1,2}(B_{r'}^+)$ for $r'<\frac2{1+\tau}$, with zero trace on $\{z_d=0\}$.) Let $\tilde H(\varrho)=\int_{B_\varrho^+}\tilde u^2$. Then $H(\frac\varrho{1+\tau})\le\tilde H(\varrho)\le H((1+\tau)\varrho)$, and by (10), as $\tau\le\delta$,
$$\tilde H(\varrho)\le e^{3\delta K}A\,\varrho^K\quad(\tfrac12\le\varrho\le\tfrac2{1+\tau}),\qquad\tilde H(1)\ge e^{-3\delta K}A,\qquad\tilde H(\rho)\le H(2)\le2^KA .\tag{11}$$
In the last inequality $(1+\tau)\rho\le2$ was used. We take $c_1$ so small that $e^{3\delta K}\le2$.

*Step 3 (a harmonic function close to $\tilde u$).* Let $F=(I-\mathcal A)\nabla\tilde u$, so $\Delta\tilde u=\operatorname{div}F$ and $|F|\le3\tau|\nabla\tilde u|$. Put $s_0=1/\rho$, $F_{in}=F1_{\{|z|<s_0\}}$, $F_{out}=F1_{\{s_0<|z|<\rho\}}$. Let $w_{in}\in W^{1,2}_0(B_\rho^+)$ be the solution of $\Delta w_{in}=\operatorname{div}F_{in}$ in $B_\rho^+$, let $w_{out}$ be the function of Lemma E for $F_{out}$, and
$$w=w_{in}+w_{out},\qquad v=\tilde u-w .$$
Then $v$ is harmonic in $B_\rho^+$ and satisfies the hypotheses of Lemma D (note $\rho<\frac2{1+\tau}$).

*Step 4 (the error).* Claim: with $h_w(\varrho)=\varrho^{-K}\int_{B_\varrho^+}w^2$,
$$h_w(\varrho)\le C(d)\,\frac{\tau^2}{a^2}\,A\qquad(s_0\le\varrho\le\rho).\tag{12}$$
For a Lipschitz function $\varphi$ with support in $\{|z|<\frac2{1+\tau}\}$ the test function $\varphi^2\tilde u$ gives Caccioppoli's inequality $\int\varphi^2|\nabla\tilde u|^2\le5\int\tilde u^2|\nabla\varphi|^2$.

*$w_{out}$.* Take $\varphi=\zeta(|z|)\,|z|^{1-\kappa-d/2}$ with $\zeta=1$ on $[s_0,\rho]$, $\zeta=0$ outside $[s_0(1-a),\rho(1+a)]$, linear in between. The interval $[s_0(1-a),\rho(1+a)]$ lies in $[\frac12,\frac2{1+\tau}]$, because $s_0(1-a)=\frac{1-a}{2(1-4a)}\ge\frac12$ and $(1-4a)(1+a)(1+\tau)\le(1-4a)(1+a)^2\le1$. Since $|\zeta'|\le\frac2{a|z|}$ and $\kappa\le\frac1a$, $|\nabla\varphi|\le\frac{C(d)}a|z|^{-\kappa-d/2}$. Hence, with $2\kappa+d=K$,
$$\int_{s_0<|z|<\rho}|\nabla\tilde u|^2|z|^{2-K}dz\le\frac{C(d)}{a^2}\int_{s_0(1-a)<|z|<\rho(1+a)}\tilde u^2|z|^{-K}dz .$$
By partial summation and (11), for $\frac12\le\alpha<\beta\le\frac2{1+\tau}$, $\int_{\alpha<|z|<\beta}\tilde u^2|z|^{-K}dz\le\beta^{-K}\tilde H(\beta)+K\int_\alpha^\beta\tilde H(\varrho)\varrho^{-K-1}d\varrho\le2A(1+2\ell K)\le6KA$. So, with $\Gamma$ from the proof of Lemma E,
$$\int\Gamma^2dt=\int|F_{out}|^2|z|^{2-K}dz\le C(d)\,\frac{\tau^2}{a^2}\,KA .$$
By (7) and the Cauchy–Schwarz inequality on an interval of length $\log(\rho/s_0)\le2\ell$, $\|w_{out}(\sigma\cdot)\|^2_{L^2(S_+)}\le C(d)\frac{\tau^2}{a^2}KA\,\sigma^{2\kappa}$ for all $\sigma>0$. Integration over $0<\sigma<\varrho$ with $\sigma^{d-1}d\sigma$ gives a factor $\varrho^K/K$; the two factors $K$ cancel, and $h_{w_{out}}(\varrho)\le C(d)\frac{\tau^2}{a^2}A$.

*$w_{in}$.* Caccioppoli's inequality with $\varphi=1$ on $B_{s_0}$, $\varphi=0$ outside $B_{s_0(1+a)}$ gives $\int_{B_{s_0}^+}|\nabla\tilde u|^2\le\frac{5}{(s_0a)^2}\tilde H(s_0(1+a))\le\frac{40}{a^2}A\,s_0^K(1+a)^K$, and $(1+a)^K\le e^{aK}\le e^{\varepsilon(2+d)}\le C(d)$. As $\|\nabla w_{in}\|_2\le\|F_{in}\|_2$, and as $w_{in}$ vanishes on $\{z_d=0\}$, integration along vertical segments gives $\int_{B_\varrho^+}w_{in}^2\le\frac{\varrho^2}2\int|\nabla w_{in}|^2\le C(d)\frac{\tau^2}{a^2}A\,s_0^K$. For $\varrho\ge s_0$ this is at most $C(d)\frac{\tau^2}{a^2}A\varrho^K$. This proves (12).

*Step 5 (conclusion).* Let $\beta=C(d)\frac\tau a$ be the square root of the factor in (12). As $\frac\tau a=\frac{\tau\kappa}\varepsilon\le\frac{\tau K}{2\varepsilon}\le\frac{c_1}{2\ell\varepsilon}$, $\beta$ is small when $c_1$ is small. By (11) and (12), with $h_v(\varrho)=\varrho^{-K}\int_{B_\varrho^+}v^2$,
$$\sqrt{h_v(1)}\ge\bigl(e^{-\frac32\delta K}-\beta\bigr)\sqrt A,\qquad\sqrt{h_v(1/\rho)}\le\bigl(e^{\frac32\delta K}+\beta\bigr)\sqrt A,\qquad\sqrt{h_v(\rho)}\le\bigl((2/\rho)^{K/2}+\beta\bigr)\sqrt A ,$$
and $(2/\rho)^K=(1-4a)^{-K}\le e^{6aK}\le e^{6\varepsilon(2+d)}$. Lemma D gives, after division by $A>0$,
$$\bigl(\rho+\rho^{-1}\bigr)\bigl(e^{-\frac32\delta K}-\beta\bigr)^2\le\bigl(e^{\frac32\delta K}+\beta\bigr)^2+\bigl(e^{3\varepsilon(2+d)}+\beta\bigr)^2 .$$
For $\varepsilon\to0$ and then $c_1\to0$ the left side tends to $\frac52$ (as $\rho\ge2(1-\frac83\varepsilon)$) and the right side to $2$. So for a suitable $\varepsilon(d)$ and then a suitable $c_1(d)$ this is a contradiction. $\square$

### Proof of Lemma 4
Let $c_1$ be as in Proposition F, and assume $\tau(1+\mu_k)\le c_1$ and $N_u(p,r_0)\le\mu_k$. For every $i\ge0$ the setting $(\tau,2^{-i}r_0)$ holds. So Proposition F gives $N_u(p,2^{-i}r_0)\le\mu_k$ for all $i\ge0$ by induction. $\square$

## 6. Theorem 1

Let $\rho_0\in(0,\frac1{256}]$ be such that $\omega(128\rho_0)\le\frac1{2000}$, and
$$C_2=2+\mu_1=2+(3+d)\ell,\qquad c_2=\min\bigl(\tfrac{c_1}2,\tfrac1{600}\bigr).$$
Let $p\in\partial\Omega\cap B_{1/4}$, $0<r\le\rho_0$, $\omega_r:=\omega(128r)$ and suppose $N:=N_h(p,r)\le\frac{c_2}{\omega_r}-C_2$. By Lemma A with $R=128r\le\frac12$, $\Omega$ is in $B(p,64r)$ the region above a graph with Lipschitz constant at most $\tau:=2\omega_r\le\frac1{1000}$. So the setting $(\tau,r')$ holds for all $r'\le32r$.

Let $\frac r2\le r'\le r$. By Lemma C (a), $N_h(p,r')\le(1+600\,\omega_r)N\le N+600c_2\le N+1$. Let $k\ge1$ be the smallest integer with $\mu_k\ge N_h(p,r')$. Since $N_h\ge0$ and $\mu_{k+1}-\mu_k=2\ell\le\mu_1$, $\mu_k\le N_h(p,r')+\mu_1\le N+1+\mu_1$. Hence $\tau(1+\mu_k)\le2\omega_r(N+C_2)\le2c_2\le c_1$. By Lemma 4 with $r_0=r'$, $N_h(p,2^{-i}r')\le\mu_k\le N+C_2$ for all $i\ge0$. Every $\varrho\in(0,r]$ is of the form $2^{-i}r'$. This is the first claim.

*Consequence.* If the inequality $N_h(p,r)>\frac{c_2}{\omega(128r)}-C_2$ fails for one $r_1\in(0,\rho_0]$, then $N_h(p,\cdot)\le N_h(p,r_1)+C_2$ on $(0,r_1]$, and on $[r_1,\rho_0]$ the function is continuous. So $\sup_{(0,\rho_0]}N_h(p,\cdot)<\infty$. Otherwise the inequality holds for all $r\in(0,\rho_0]$, and $N_h(p,r)\to\infty$ since $\omega(0+)=0$. $\square$

## 7. Theorem 2 and Corollary 3

**Growth bound with an absolute exponent.** Let $p\in\partial\Omega\cap B_{1/4}$ and $0<r\le\rho_0$. By Lemma A with $R=4r$ the setting $(2\omega(4r),r)$ holds, and Lemma C (a) gives $N_h(p,\frac r2)\le(1+600\,\omega(4r))N_h(p,r)$. For $0<r<\rho_0$ choose $i\ge0$ with $r'=2^ir\in[\frac{\rho_0}2,\rho_0)$. With $M=M(h)$, $N_h(p,r)\le M\exp\bigl(600\sum_{j=0}^{i-1}\omega(2^{2-j}r')\bigr)$, and $\omega(2^{2-j}r')\le\frac1\ell\int_{2^{2-j}r'}^{2^{3-j}r'}\omega(t)\frac{dt}t$ because $\omega$ is nondecreasing. So
$$N_h(p,r)\le M\exp\Bigl(C_*\int_{8r}^{1}\omega(t)\frac{dt}t\Bigr)\quad\text{for }0<r<\rho_0,\qquad C_*:=\frac{600}\ell .\tag{13}$$

**$M(h)<\infty$.** $(x_0,r)\mapsto H_h(x_0,r)$ is continuous and positive on the compact set $(\partial\Omega\cap\overline{B_{1/4}})\times[\frac{\rho_0}2,\frac18]$.

**Proof of Theorem 2.** Let $J(r)=\omega(r)\exp(C_*\int_r^1\omega\frac{dt}t)$, so $\liminf_{r\to0}J(r)=0$ by (2). Given $M\ge0$ choose $r_*=r_*(M)\in(0,128\rho_0)$ with $(4M+C_2)J(r_*)\le c_2$, and put $\varrho_*=r_*/128<\rho_0$. By (13), and since $\int_{r_*/16}^{r_*}\omega\frac{dt}t\le4\ell\,\omega(128\rho_0)\le\frac{4\ell}{2000}$,
$$N_h(p,\varrho_*)\le Me^{4\ell C_*/2000}\exp\Bigl(C_*\int_{r_*}^1\omega\frac{dt}t\Bigr)\le\frac{4MJ(r_*)}{\omega(r_*)}\le\frac{c_2}{\omega(r_*)}-C_2=\frac{c_2}{\omega(128\varrho_*)}-C_2 ,$$
where $\omega\le J$ was used in the third inequality. By Theorem 1, $N_h(p,\varrho)\le N_h(p,\varrho_*)+C_2\le c_2/\omega(r_*)$ for $0<\varrho\le\varrho_*$. For $\varrho_*\le\varrho<\rho_0$ use (13), and for $\rho_0\le\varrho<\frac1{16}$ the definition of $M$. All bounds are uniform in $p$. So $S(h)\le\Phi(M(h))$ with
$$\Phi(M)=\max\Bigl(\frac{c_2}{\omega(r_*(M))},\ M\exp\Bigl(C_*\int_{r_*(M)/128}^1\omega\frac{dt}t\Bigr)\Bigr),$$
which depends only on $d$ and $\omega$. $\square$

**Proof of Corollary 3.** Let $c=\frac1{2C_*}$ and $\omega(r)\le c/\log\frac1r$ for $0<r\le r_1<1$. Then $\int_r^1\omega\frac{dt}t\le C(\omega,r_1)+c\log\log\frac1r$ for $r\le r_1$, so $J(r)\le C'\,(\log\frac1r)^{C_*c-1}=C'(\log\frac1r)^{-1/2}\to0$, and (2) holds. For the two examples $\limsup\omega(r)\log\frac1r$ is $c_1$ and $0$, and $\int_0\omega\frac{dt}t=\infty$, since $\int^\infty\frac{du}u=\int^\infty\frac{du}{u\log u}=\infty$.
*The classes contain domains whose normal is not Dini continuous:* if $\omega$ is one of these functions, made concave and nondecreasing on $(0,2]$ by a change away from $0$, let $f'(x)=\omega(|x|)$ for $d=2$ (and $f(y')=\int_0^{y_1}\omega(|x|)dx$ for $d\ge3$). By concavity $|f'(x)-f'(y)|\le\omega(|x-y|)$, and $|f'(x)-f'(0)|=\omega(|x|)$. So the boundedness of $S(h)$ for all domains with a given $\omega$ does not require the Dini condition.
*Finite order of vanishing.* If $S=S(h)<\infty$ and $x_0\in\partial\Omega\cap B_{1/4}$, then $H_h(x_0,2^{-i-1}r_1)\ge e^{-S}H_h(x_0,2^{-i}r_1)$ for a fixed $r_1<\frac1{16}$. So $H_h(x_0,r)\ge c_h\,r^{S/\ell}$ with $c_h>0$ for small $r$, and $h$ cannot vanish to infinite order at $x_0$. $\square$

## 8. Special cases, sharpness of Lemma 4, tests

* **Domains that are star-shaped with respect to $p$** (cones, convex domains): $N_h(p,\cdot)$ is nondecreasing and Theorem 1 is trivial.
* **Dini moduli:** then the exponential in (2) is bounded and (2) holds, so Theorem 2 contains the known theorem.
* **A condition of the type $\tau\mu_k\le c$ in Lemma 4 is necessary.** Let $d=2$, $\tau=\tan\alpha$ and $D=\{y_2>\tau\min(|y_1|,1)\}$. The conformal map $\Phi$ of the upper half-plane onto $D$ with $\Phi'(z)=z^{-2\alpha/\pi}(z^2-a^2)^{\alpha/\pi}$ (suitable $a>0$, $\Phi(0)=0$) satisfies $\Phi(z)\sim z$ at $\infty$ and $\Phi(z)\sim c\,z^{1/\beta}$ at $0$, with $\beta=\frac\pi{\pi-2\alpha}$. The function $u=\operatorname{Im}(\Phi^{-1})^k$ is harmonic in $D$ and vanishes on $\partial D$. So $N_u(0,r)\to(2k+2)\ell=\mu_k-\ell$ as $r\to\infty$ and $N_u(0,r)\to(2\beta k+2)\ell$ as $r\to0$, which is larger than $\mu_k$ as soon as $(\beta-1)k>\frac12$, that is, if $\alpha k>\frac\pi4-O(\alpha)$. With functions of two variables the same example works for all $d\ge2$. For $k=10$, $\tau(1+\mu_k)=1.70$ the computed values are $\mu_k-0.68$ at a large and $\mu_k+0.25$ at a small scale.
* **Numerical test of Proposition F for all $u$ at once** (`code_blind_A/test_onestep.py`; floating point). Let $e$ be the minimum of $[2^{K}H(\frac12)+2^{-K}H(2)]/H(1)$ over all $u$. It is $\frac52$ for a half-space, and $e>2$ implies the claim of Proposition F. For 48 planar domains (conformal images of the half-plane with Lipschitz constant $\tau$ and oscillation at different scales) and $k\in\{1,4,12,30\}$, and for the inside and the outside of balls in $\mathbb R^3$, $k\in\{1,4,10\}$, $\frac52-e$ is proportional to $\tau K$ for small $\tau K$, as in the proof, and at most $0.53\,\tau K$ in all cases. In the plane the largest ratio $(\frac52-e)/(\tau K)$ found is $0.37,0.43,0.49,0.52,0.53$ for $k=1,4,12,30,60$ (`test_large_k.py`), so it levels off.
* **Lemma E** was tested by convolution on a grid for $d=2,3,5$ (`check_kernel.py`): the residual of (8) is of the size of the discretisation error, and (7) holds with room. The algebra was checked symbolically (`check_identities.py`).

## 9. Literature (searched from 01:20 PT on; no result came from a copy of this repository)

* **The imported theorem.** In arXiv:2104.09012 (A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov) it is Lemma 3, with the hypotheses given in the statements file (there it is called Lemma 2). The page of the publisher of the original paper (I. Kukavica, K. Nyström, Proc. Amer. Math. Soc. 126 (1998), 441–446) did not give access to the text. So I prove the case that is needed in the Appendix, and nothing depends on the quotation.
* **Growth bound.** Lemma 4 of the same paper is $N_h(x_0,r)\le(1+\varepsilon)N_h(x_0,2r)$ for small Lipschitz constant; its proof gives $1+O(\tau)$ with an absolute constant, like Lemma C (a). The authors write that for Lipschitz domains they do not know whether the doubling index stays bounded.
* **Lemma 4, qualitative form.** D. Kriventsov, Z. Li, Rev. Mat. Iberoam. 41 (2025), no. 3, 837–866, arXiv:2307.10517, proof of Theorem 1.3, Step 1: for every $\mu$ different from the admissible degrees there is $r_0(d,\mu,\Omega)$ such that $N\le$ level $\mu$ at scale $r<r_0$ implies the same at scale $r/2$. This is proved by compactness, so $r_0$ depends on $\mu$ in an unspecified way. Theorem 1.3 itself is quoted correctly in the statements file. What Lemma 4 adds is the explicit and uniform condition $\tau(1+\mu_k)\le c_1(d)$; Theorems 1 and 2 need exactly this.
* **Finite order of vanishing.** Kriventsov and Li (Remark 1.7) mention only $C^{1,\mathrm{Dini}}$ and convex domains as cases in which it is known, and Y. Cai, J. Zhu, J. Zhuge (arXiv:2512.07297, December 2025) write that boundedness of the doubling index is unknown for less regular domains such as Lipschitz domains. X. Tolsa (Comm. Pure Appl. Math. 76 (2023), 305–336) proves for $C^1$ domains that the normal derivative does not vanish on a set of positive measure, and notes that his proof gives no bound for the frequency, not even pointwise. Known extensions of the boundedness beyond $C^{1,\mathrm{Dini}}$ use one-sided conditions: convex domains (V. Adolfsson, L. Escauriaza, C. Kenig, Rev. Mat. Iberoam. 11 (1995), 513–525), and domains that are almost convex with a Dini modulus (J. Zhu, J. Zhuge, arXiv:2303.02046, Remark 3.6). In the plane one can use conformal maps (S. Vita, arXiv:2405.04388, for domains with Dini mean oscillation of the normal).
* **Sharpness of the Dini condition in a different problem.** C. Kenig, Z. Zhao (arXiv:2212.01541): for every non-Dini modulus there is a domain and a *nonnegative* $u$ whose singular set has infinite $(d-2)$-dimensional measure. For nonnegative $u$ the doubling index is bounded. So this does not contradict Theorem 2.
* **Verdict.** I found no earlier version of Theorem 1 (rate), Theorem 2 or Corollary 3: new as far as I can tell. The mechanism of Lemma 4 is in Kriventsov–Li; the growth bound is known.

## 10. Imported facts

Standard: Dirichlet problem in domains with the exterior cone condition, maximum principle, Schauder regularity up to a $C^3$ boundary, Caccioppoli's inequality, spherical harmonics, reflection, unique continuation for harmonic functions. The three-ball theorem of Kukavica and Nyström is used only in Lemma B, for domains with $C^\infty$ boundary, and is proved in the Appendix.

## Appendix. The three-ball theorem for smooth boundaries

*Let $U$ be a domain, $B$ a ball centred on $\partial U$, $\partial U\cap B$ of class $C^3$, $u\in C(\overline U)$, $u\not\equiv0$, harmonic in $U$, $u=0$ on $\partial U\cap B$, $B(0,R)\subset B$, $0\in U$, and $U\cap B(0,R)$ star-shaped with respect to $0$. Then $t\mapsto\log H_u(0,e^t)$ is convex on $(-\infty,\log R)$.*

*Proof.* $u\in C^2(\overline U\cap B)$. Let $n$ be the outer normal. Then $y\cdot n(y)\ge0$ on $\partial U\cap B(0,R)$: otherwise $(1-\varepsilon)y\notin\overline U$ for small $\varepsilon>0$, and the same would hold for points of $U$ near $y$. Extend $u$ by $0$ and put $B_r=B(0,r)$,
$$i(r)=\int_{S^{d-1}}u(r\theta)^2d\theta,\qquad D(r)=\int_{B_r\cap U}|\nabla u|^2 .$$
The field $u\nabla u$, extended by $0$, is Lipschitz with divergence $|\nabla u|^21_U$. So $D(r)=\int_{\partial B_r\cap U}uu_\nu$ and $r\,i'(r)=2r^{2-d}D(r)$. If $D(r)=0$, then $u$ is constant in an open set, hence in $U$, and so $u\equiv0$ by the boundary condition; hence $D>0$, and then $i>0$, because $i(r)=0$ gives $D(r)=\int_{\partial B_r\cap U}uu_\nu=0$.
For $X=y|\nabla u|^2-2(y\cdot\nabla u)\nabla u$ we have $\operatorname{div}X=(d-2)|\nabla u|^2$. On $\partial B_r$, $X\cdot\nu=r|\nabla u|^2-2ru_\nu^2$; on $\partial U\cap B$, where $\nabla u=u_nn$, $X\cdot n=-(y\cdot n)u_n^2\le0$. Integrating $\operatorname{div}X$ over $U$ against a Lipschitz approximation of $1_{B_r}$ we get, for almost every $r<R$,
$$rD'(r)=\int_{\partial B_r\cap U}r|\nabla u|^2=(d-2)D(r)+2r\int_{\partial B_r\cap U}u_\nu^2+\int_{\partial U\cap B_r}(y\cdot n)u_n^2\ \ge\ (d-2)D(r)+\frac{2r\,D(r)^2}{r^{d-1}i(r)} ,$$
by the Cauchy–Schwarz inequality for $D=\int uu_\nu$. With $\mathcal N(r)=r^{2-d}D(r)/i(r)$ this says $rD'/D\ge d-2+2\mathcal N$, while $r\,i'/i=2\mathcal N$. Hence $r\mathcal N'/\mathcal N\ge0$. So $\mathcal N$ is nondecreasing, and $\log i(e^t)$ is convex, because its derivative is $2\mathcal N(e^t)$. Finally $H_u(0,r)=r^d\int_0^1\sigma^{d-1}i(r\sigma)\,d\sigma$; by Hölder's inequality an integral of log-convex functions of $t=\log r$ is log-convex, and the factor $e^{dt}$ does no harm. $\square$

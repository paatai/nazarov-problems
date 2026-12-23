Curated by Paata Ivanisvili

# N099: the boundary doubling index can tend to infinity in a $C^1$ domain (negative answer for every $d\ge3$)

- **Problem.** N099 (catalog P132-Q1): A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov [LMNN], remark after Lemma 4. The quantity on the sheet is the *doubling index* $N_h(x,r)$ (not the number of nodal domains); this report is about the doubling index.
- **Times (PT).** Target fixed Monday 21 December 2026, 23:20; this version: see the last line.
- **STATUS: PROVED (constructor's proof, not yet audited).** The question of the sheet is answered **negatively in every dimension $d\ge3$**, already for $C^1$ domains with arbitrarily small Lipschitz constant whose boundary is $C^\infty$ except at one point ($d=3$). The harmonic function vanishes to infinite order at that boundary point. So strong unique continuation at the boundary fails for $C^1$ domains.
- **Not claimed.** No rate, no optimal modulus of continuity, no explicit constants, nothing about many bad boundary points at once, nothing about the number of nodal domains. For $d=2$ the answer to the question is yes (known).

## Claims

> **Notation.** $d\ge3$, $y=(y',y_d)\in\mathbb R^{d-1}\times\mathbb R$, $B_r=B(0,r)$. For a Lipschitz $f:\mathbb R^{d-1}\to\mathbb R$, $f(0)=0$: $\Omega_f=\{|y|<1,\ y_d>f(y')\}$, $S_f=\{|y|<1,\ y_d=f(y')\}$. For $h\in C(\overline{\Omega_f})$ harmonic in $\Omega_f$, $h\not\equiv0$:
> $H_h(x,r)=\int_{B(x,r)\cap\Omega_f}h^2$, $N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)}$.
>
> **Theorem 1 ($d=3$).** For every $\varepsilon>0$ there are $f\in C^1(\mathbb R^2)\cap C^\infty(\mathbb R^2\setminus\{0\})$ with $f(0)=0$, $\nabla f(0)=0$, $\sup|\nabla f|\le\varepsilon$, $f(y')=0$ for $|y'|\ge\frac12$, and $h\in C(\overline{\Omega_f})$, $h\not\equiv0$, harmonic in $\Omega_f$, $h=0$ on $\overline{S_f}$, such that $\lim_{r\to0+}N_h(0,r)=+\infty$.
>
> **Theorem 2 ($d\ge4$).** For every $\varepsilon>0$ there are $f\in C^1(\mathbb R^{d-1})$, $f(0)=0$, $\nabla f(0)=0$, $\sup|\nabla f|\le\varepsilon$, $f\in C^\infty$ off the subspace $\{y_1=y_2=0\}$ of $\mathbb R^{d-1}$, and $h$ as in Theorem 1 with $\lim_{r\to0+}N_h(0,r)=+\infty$.
>
> **Corollary 3.** In both theorems, for every $K$: $\sup_{\Omega_f\cap B_r}|h|=O(r^K)$ as $r\to0$. Hence for $d\ge3$ the supremum $\sup\{N_h(x_0,r):x_0\in S_f\cap B_{1/4},0<r<\frac1{16}\}$ asked about on the sheet can be infinite for $C^1$ domains, and strong unique continuation at boundary points fails for $C^1$ domains.

## Claim ledger

| # | claim | tag |
|---|---|---|
| L1 | homogeneous solutions in circular cones; expansion at the vertex | [proved] §1 (classical) |
| L2 | the exponents of zonal and sectoral modes change their order when the cone is opened or closed a little | [proved] §2 |
| L3 | step lemma: a small smooth change of the boundary at one scale changes the cone angle a little and prescribes finitely many coefficients | [proved] §3 |
| L5 | stage lemma: passage from one dominating mode to a mode of higher degree | [proved] §4 |
| T1, T2, C3 | the main statements | [proved] §§5, 6 |
| — | numerical values of a few exponents (`code_A/exponents.py`) | [numerical], not used in the proof |

## 0. Idea

In the plane, or for rotationally symmetric domains and a fixed Fourier mode, the exponents of homogeneous solutions are ordered once and for all, and the doubling index cannot climb. In $\mathbb R^3$ there are two families of homogeneous solutions in a circular cone of half-angle $\gamma$ near $\frac\pi2$ that react differently to a change of $\gamma$: the *zonal* ones (exponent $\approx\pi j/\gamma$), and the *sectoral* ones, concentrated near the boundary equator when $\gamma\approx\frac\pi2$ (exponent $\approx m/\sin\gamma$ if $\gamma<\frac\pi2$, and $>m$ always). So a zonal exponent $N$ and a sectoral exponent $N+1$ of the half-space are in the opposite order in a slightly narrower cone, and similarly with the roles exchanged in a slightly wider cone; the change of angle that is needed tends to $0$ as $N\to\infty$. Now let $h$ look like the mode $X$ near $0$ in a half-space. Close the cone slowly (over many well separated scales) and keep $h$ equal to the mode $X$ by cancelling, after each small step, the finitely many lower modes that appear, by a tiny change of the boundary. This is possible because the linearized problem is onto: its matrix is given by Hadamard's formula, and the functions involved are linearly independent. In the narrow cone create a tiny multiple of the mode $X'$. There $X'$ decays more slowly than $X$, so after some time $X'$ dominates. Then return to the half-space and cancel $X$ and all other lower modes exactly. The net effect is $N\to N+1$, and the process can be repeated for ever with angles tending to $\frac\pi2$ and with changes of the boundary tending to $0$ in $C^1$. The scheme is a boundary version of the examples of Pliś and Miller for operators with Hölder coefficients.

---

## 1. Circular cones

Here $d=3$; $\theta\in[0,\pi]$ is the polar angle measured from $e_3$ and $\varphi$ the azimuth. For $0<\gamma<\pi$ let
$$K_\gamma=\{y\ne0:\theta(y)<\gamma\}=\{y_3>\cot\gamma\,|y'|\},\qquad\Sigma_\gamma=K_\gamma\cap\mathbb S^2 .$$
Put $J_0=[\frac\pi2-\frac1{5},\frac\pi2+\frac1{5}]$; for $\gamma\in J_0$, $|\cot\gamma|\le\tan\frac15<0.21$.

For an integer $m\ge0$ and $\nu\ge0$ let $p_{m,\nu}$ be the solution of
$$(\sin\theta\,p')'+\Bigl(\nu(\nu+1)\sin\theta-\frac{m^2}{\sin\theta}\Bigr)p=0\ \text{ on }(0,\pi),\qquad p(\theta)\theta^{-m}\to1\ (\theta\to0).\tag{1.1}$$
Explicitly $p_{m,\nu}(\theta)=(\sin\theta)^m{}_2F_1(m-\nu,m+\nu+1;m+1;\sin^2\frac\theta2)$, so $p_{m,\nu}(\theta)$ is continuous on $[0,\pi)$ and real-analytic in $(\nu,\theta)$, $0<\theta<\pi$. Separation of variables gives the Dirichlet eigenfunctions of $-\Delta_{\mathbb S^2}$ on $\Sigma_\gamma$: they are $p_{m,\nu}(\theta)\cos m\varphi$, $p_{m,\nu}(\theta)\sin m\varphi$ with $p_{m,\nu}(\gamma)=0$, and the eigenvalue is $\nu(\nu+1)$. Let $\nu_{m,0}(\gamma)<\nu_{m,1}(\gamma)<\dots$ be the positive roots $\nu$ of $p_{m,\nu}(\gamma)=0$.

**Labels.** $\mathcal M=\{(m,j,{\rm c}):m,j\ge0\}\cup\{(m,j,{\rm s}):m\ge1,j\ge0\}$. For $Y=(m,j,\sigma)\in\mathcal M$ let $\nu_Y(\gamma)=\nu_{m,j}(\gamma)$, $t_Y(\varphi)=\cos m\varphi$ if $\sigma={\rm c}$, $t_Y(\varphi)=\sin m\varphi$ if $\sigma={\rm s}$, and
$$\Phi_Y^\gamma=P_Y^\gamma(\theta)\,t_Y(\varphi),\qquad P_Y^\gamma=a_Y(\gamma)\,p_{m,\nu_Y(\gamma)},\ a_Y(\gamma)>0,\ \int_{\Sigma_\gamma}|\Phi_Y^\gamma|^2=1 .$$

**(C1)** $\{\Phi_Y^\gamma\}_{Y\in\mathcal M}$ is an orthonormal basis of $L^2(\Sigma_\gamma)$. Each $\nu_Y(\cdot)$ is continuous, positive and strictly decreasing; $p_{m,\nu_{m,j}(\gamma)}$ has exactly $j$ zeros in $(0,\gamma)$; $\nu_{m,j}(\frac\pi2)=m+2j+1$.

**(C2)** $P_Y^\gamma(\theta)$ is continuous in $(\gamma,\theta)$ for $0\le\theta\le\gamma$, $\partial_\theta P_Y^\gamma(\theta)$ for $0<\theta\le\gamma$, $|\nabla_{\mathbb S^2}\Phi^\gamma_Y|$ is bounded on $\Sigma_\gamma$ uniformly for $\gamma\in J_0$, and $\partial_\theta P_Y^\gamma(\gamma)\ne0$.

**(C3)** For every $\Lambda$ the set $\{Y\in\mathcal M:\nu_Y(\gamma)\le\Lambda\text{ for some }\gamma\in J_0\}$ is finite.

*Proof.* The basis property and the count of zeros are Sturm–Liouville theory for (1.1) (the condition at $\theta=0$ selects the finite-energy solutions). Monotonicity in $\gamma$ is domain monotonicity of eigenvalues (strict, because an eigenfunction does not vanish on an interval). If $p_{m,\nu}(\gamma)=0$, differentiate (1.1) in $\nu$, multiply by $p_{m,\nu}$ and integrate by parts:
$\sin\gamma\,\partial_\nu p_{m,\nu}(\gamma)\,p_{m,\nu}'(\gamma)=(2\nu+1)\int_0^\gamma p_{m,\nu}^2\sin\theta\,d\theta>0$. So the roots are simple and depend continuously on $\gamma$. Dirichlet eigenfunctions of the hemisphere are the spherical harmonics odd in $y_3$, i.e. $P_N^m(\cos\theta)t(\varphi)$ with $N-m$ odd, and $P^m_N$ has $(N-m-1)/2$ zeros in $(0,1)$; so $\nu_{m,j}(\frac\pi2)=m+2j+1$. (C2): analyticity of $p_{m,\nu}(\theta)$, the explicit formula near $\theta=0$, and uniqueness for the ODE (a nonzero solution has no double zero). (C3): by monotonicity $\nu_Y(\gamma)\ge\nu_Y(\frac\pi2+\frac15)$ for $\gamma\in J_0$, and the spectrum of $\Sigma_{\pi/2+1/5}$ is discrete with finite multiplicities. $\square$

Put
$$u_Y^\gamma(y)=|y|^{\nu_Y(\gamma)}\Phi_Y^\gamma(y/|y|),\qquad u_Y^{\gamma,*}(y)=|y|^{-1-\nu_Y(\gamma)}\Phi_Y^\gamma(y/|y|)\qquad(y\in K_\gamma).$$
Both are harmonic in $K_\gamma$, vanish on $\partial K_\gamma\setminus\{0\}$ and are smooth up to $\partial K_\gamma\setminus\{0\}$.

**Lemma 1 (expansion at the vertex).** Let $\varrho>0$ and let $F\in H^1(K_\gamma\cap B_\varrho)$ be harmonic in $K_\gamma\cap B_\varrho$ with zero trace on $\partial K_\gamma\cap B_\varrho$. There are unique numbers $c_Y=c_Y^\gamma(F)$ with $F=\sum_Yc_Yu_Y^\gamma$ in $L^2(K_\gamma\cap B_\varrho)$, and for $0<r\le\varrho$
$$\int_{K_\gamma\cap B_r}F^2=\sum_{Y\in\mathcal M}\frac{c_Y^2\,r^{2\nu_Y(\gamma)+3}}{2\nu_Y(\gamma)+3}.\tag{1.2}$$
In particular $\int_{B_{r}}F^2\ge(r/r')^{3}\int_{B_{r'}}F^2$ for $r'\le r\le\varrho$, and if $c_Y=0$ whenever $\nu_Y(\gamma)<\mu$, then $\int_{B_{2r}}F^2\ge2^{2\mu+3}\int_{B_r}F^2$ for $2r\le\varrho$ (integrals over $K_\gamma\cap B$).

*Proof.* Let $a_Y(r)=\int_{\Sigma_\gamma}F(r\omega)\Phi_Y^\gamma(\omega)d\omega$. Testing the equation with $k(|y|)\Phi_Y^\gamma(y/|y|)\in H_0^1$, $k\in C_c^\infty((0,\varrho))$, gives $(r^2a_Y')'=\nu_Y(\nu_Y+1)a_Y$, so $a_Y=c\,r^{\nu_Y}+c'r^{-1-\nu_Y}$. As $\int_0^\varrho a_Y'(r)^2r^2dr\le\int|\nabla F|^2<\infty$, $c'=0$. Parseval's identity on $\Sigma_\gamma$ and integration in $r$ give the rest. $\square$

## 2. Zonal and sectoral exponents change their order

Let $Z_j=(0,j,{\rm c})$ (zonal) and $S_j=(2j+1,0,{\rm c})$ (sectoral). By (C1), $\nu_{Z_j}(\frac\pi2)=2j+1$, $\nu_{S_j}(\frac\pi2)=2j+2$.

**Lemma 2.** For every $\delta\in(0,\frac15]$ there is $j(\delta)$ such that for all $j\ge j(\delta)$:
(a) $\nu_{Z_j}(\frac\pi2-\delta)>\nu_{S_j}(\frac\pi2-\delta)$;  (b) $\nu_{S_j}(\frac\pi2+\delta)>\nu_{Z_{j+1}}(\frac\pi2+\delta)$.

*Proof.* (i) *$\nu_{m,0}(\gamma)>m$ for $m\ge1$, $0<\gamma<\pi$.* Let $\nu=\nu_{m,0}(\gamma)$, $p=p_{m,\nu}>0$ on $(0,\gamma)$, and $q=\sin^m\theta=p_{m,m}$ (since $\operatorname{Re}(y_1+iy_2)^m$ is harmonic). Then $[\sin\theta(p'q-pq')]'=(m(m+1)-\nu(\nu+1))\sin\theta\,pq$. Integrating over $(0,\gamma)$: $\sin\gamma\,p'(\gamma)q(\gamma)=(m(m+1)-\nu(\nu+1))\int_0^\gamma\sin\theta\,pq\,d\theta$. The left side is negative, so $\nu>m$.

(ii) *$\limsup_{m\to\infty}\nu_{m,0}(\gamma)/m\le1/\sin\gamma$ for $0<\gamma<\frac\pi2$.* $\nu_{m,0}(\nu_{m,0}+1)$ is the minimum of $\int_0^\gamma(k'^2\sin\theta+m^2k^2/\sin\theta)d\theta\big/\int_0^\gamma k^2\sin\theta\,d\theta$. With a fixed $k\in C_c^\infty((\gamma-\eta,\gamma))$, $k\ne0$, this is $\le C_\eta+m^2/\sin^2(\gamma-\eta)$. Let $m\to\infty$, then $\eta\to0$.

(iii) *$\liminf_{j\to\infty}\nu_{0,j}(\gamma)/j\ge\pi/\gamma$ for $\gamma\in(0,\pi)$.* Let $\nu=\nu_{0,j}(\gamma)$; $v=(\sin\theta)^{1/2}p_{0,\nu}$ satisfies $v''+Qv=0$, $Q=(\nu+\frac12)^2+\frac1{4\sin^2\theta}$, and has $j+1$ zeros in $(0,\gamma]$. Fix $0<\eta<\min(1,\gamma)$. On $[\eta,\gamma]$, $Q\le(\nu+\frac12)^2+C_\eta$, so by Sturm's comparison theorem consecutive zeros in $[\eta,\gamma]$ are at distance $\ge\pi((\nu+\frac12)^2+C_\eta)^{-1/2}$, and there are at most $1+\frac{\gamma-\eta}\pi((\nu+\frac12)^2+C_\eta)^{1/2}$ of them. On $(0,\eta)$: let $\theta_1$ be the first zero of $p=p_{0,\nu}$. On $(0,\theta_1)$, $\sin\theta\,p'=-\nu(\nu+1)\int_0^\theta p\sin<0$, so $0<p\le1$ and $|p'|\le\nu(\nu+1)\tan\frac\theta2\le\nu(\nu+1)\theta$ for $\theta\le1$; hence $p\ge1-\nu(\nu+1)\theta^2/2$ and $\theta_1\ge\min(1,\frac1{\nu+1})$. For $\frac1{\nu+1}\le\theta\le1$, $\sin\theta\ge0.84\,\theta$ and $Q\le2(\nu+1)^2$, so there are at most $1+\eta(\nu+1)$ zeros in $(0,\eta)$. Altogether $j+1\le2+\eta(\nu+1)+\frac{\gamma-\eta}\pi((\nu+\frac12)^2+C_\eta)^{1/2}$. Since $\nu_{0,j}(\gamma)\to\infty$, $\limsup j/\nu_{0,j}(\gamma)\le\eta+\frac{\gamma-\eta}\pi$; let $\eta\to0$.

(iv) *$\nu_{0,j}(\gamma)+\frac12\le\pi(j+2)/\gamma$.* As $Q\ge(\nu+\frac12)^2$, every interval of length $\pi/(\nu+\frac12)$ in $(0,\gamma)$ whose closure lies in $(0,\gamma)$ contains a zero of $v$ in its closure; so $v$ has at least $\gamma(\nu+\frac12)/\pi-2$ zeros in $(0,\gamma)$, and it has exactly $j$.

(a) Let $\gamma=\frac\pi2-\delta$. By (iii) and (ii), $\liminf\nu_{Z_j}(\gamma)/(2j)\ge\frac\pi{2\gamma}$ and $\limsup\nu_{S_j}(\gamma)/(2j)\le\frac1{\sin\gamma}$; and $\sin\gamma>\frac{2\gamma}\pi$ on $(0,\frac\pi2)$ (Jordan's inequality, strict).
(b) Let $\gamma=\frac\pi2+\delta$. By (iv) and (i), $\nu_{Z_{j+1}}(\gamma)\le\frac{\pi(j+3)}\gamma-\frac12$ and $\nu_{S_j}(\gamma)>2j+1$; as $\pi/\gamma<2$, the first is smaller than $2j+1$ for large $j$. $\square$

(Numerical illustration, not used: at $\frac\pi2-0.1$, $\nu_{Z_{25}}=54.50$ and $\nu_{S_{25}}=53.03$, while at $\frac\pi2$ they are $51$ and $52$; at $\frac\pi2+0.1$, $\nu_{S_{25}}=51.38$ and $\nu_{Z_{26}}=49.80$, while at $\frac\pi2$ they are $52$ and $53$.)

## 3. The step lemma

**The class of domains.** For $\gamma\in J_0$, $0<r_0\le\frac12$ let $\mathcal F(\gamma,r_0)$ be the set of Lipschitz $f:\mathbb R^2\to\mathbb R$ with $f\in C^\infty(\mathbb R^2\setminus\{0\})$, $|\nabla f|\le\frac12$ on $\mathbb R^2\setminus\{0\}$, $f(y')=0$ for $|y'|\ge\frac12$ and
$$f(y')=\cot\gamma\,|y'|\quad\text{for }|y'|\le r_0 .$$
Then $\Omega_f\cap B_{r_0}=K_\gamma\cap B_{r_0}$, and $\Omega_f$ is a bounded Lipschitz domain.

**The boundary data.** Fix once and for all a label $X_1$ (chosen in §5). $u_{X_1}^{\pi/2}$ is a homogeneous harmonic polynomial, odd in $y_3$. Let $G(y)=\xi(|y|)u_{X_1}^{\pi/2}(y)$ with $\xi\in C^\infty$, $\xi=0$ on $[0,0.6]$, $\xi=1$ on $[0.9,\infty)$. If $y\in\overline{S_f}$ and $|y|\ge0.6$, then $|y'|\ge|y|/\sqrt{5/4}>\frac12$, so $y_3=f(y')=0$ and $G(y)=0$: $G=0$ on $\overline{S_f}$ for every $f$ in our classes. Let $h_f\in G+H_0^1(\Omega_f)$ be the harmonic function with these boundary values. It is continuous on $\overline{\Omega_f}$, $h_f=0$ on $\overline{S_f}$, $h_f=u_{X_1}^{\pi/2}$ on $\partial\Omega_f\cap\{|y|=1\}$, and $|h_f|\le G_\infty:=\max_{|y|=1}|u_{X_1}^{\pi/2}|$. **The data are the same for all $f$; only the domain will be changed.** We extend $h_f$ by $0$ to $B_1\setminus\Omega_f$; then $h_f\in H^1(B_1)$. If $f\in\mathcal F(\gamma,r_0)$, Lemma 1 applies to $h_f$ with $\varrho=r_0$; we write $c_Y^\gamma(h_f)$ for its coefficients.

**Lemma 3 (step lemma).** Let $\Gamma\subset J_0$ be a compact interval, $\mathcal L\subset\mathcal M$ finite, $X\in\mathcal L$, $0<\varepsilon\le\frac1{10}$. There is $\vartheta=\vartheta(\Gamma,\mathcal L,X,\varepsilon)\in(0,\frac1{100})$ with the following property. Let $\gamma,\gamma'\in\Gamma$, $|\gamma-\gamma'|\le\vartheta$, $f\in\mathcal F(\gamma,r_0)$, $h=h_f$, $0<s\le\vartheta r_0^3$, $\beta\in\mathbb R\setminus\{0\}$,
$$\|\beta^{-1}h(s\,\cdot)-u_X^\gamma\|_{L^2(K_\gamma\cap B_{16})}\le\vartheta,\tag{3.1}$$
and let $\tau=(\tau_Y)_{Y\in\mathcal L\setminus\{X\}}$ be real numbers with $|\tau|\le\vartheta$. Then there is $\hat f\in\mathcal F(\gamma',\frac s2)$ such that, with $\hat h=h_{\hat f}$,
$$\hat f(y')=f(y')\ \text{ for }|y'|\ge2s,\qquad|\nabla(\hat f-f)|\le\varepsilon\ \text{ on }\mathbb R^2\setminus\{0\};\tag{3.2}$$
$$c_Y^{\gamma'}(\hat h)=\beta s^{-\nu_Y(\gamma')}\tau_Y\ \ (Y\in\mathcal L\setminus\{X\}),\qquad c_X^{\gamma'}(\hat h)\ne0;\tag{3.3}$$
$$\|\hat h-h\|_{L^2(B_r)}\le\varepsilon\|h\|_{L^2(B_r)}\ \text{ for }\tfrac s4\le r\le1,\qquad\|\hat h-h\|_{L^2(B_r)}\le(s/r_0^3)^{1/2}\|h\|_{L^2(B_r)}\ \text{ for }\tfrac{r_0}2\le r\le1.\tag{3.4}$$

*Proof.* $C\ge1$ and $c>0$ denote constants depending only on $\Gamma,\mathcal L,X$ (not on $\gamma,\gamma',f,r_0,s,\beta,\tau,\varepsilon$); they may change. Let $\mathcal S=\mathcal L\setminus\{X\}$, $M=\#\mathcal S$.

**Step 0 (scaling).** Let $z=y/s$, $\Omega^s=s^{-1}\Omega_f$, $f_s(z')=s^{-1}f(sz')$, $H(z)=\beta^{-1}h(sz)$, $\rho=r_0/s$. Then $\rho\ge\vartheta^{-1}r_0^{-2}\ge400$, and $\Omega^s\cap B_\rho=K_\gamma\cap B_\rho$. By Caccioppoli's inequality (for $H$ and for $H-u_X^\gamma$, both harmonic in $K_\gamma\cap B_{16}$ with zero boundary values on $\partial K_\gamma$)
$$\|H\|_{L^2(B_{16})}+\|\nabla H\|_{L^2(B_9)}\le C,\qquad\|\nabla(H-u_X^\gamma)\|_{L^2(K_\gamma\cap B_8)}\le C\vartheta.\tag{3.5}$$

**Step 1 (choice of the perturbations).** Let $\mathcal A=\{z'\in\mathbb R^2:1<|z'|<2\}$. For $\psi\in C_c^\infty(\mathcal A)$ and $Y\in\mathcal S$ put
$$\mathsf M_Y^\gamma[\psi]=-\frac{\sin^2\gamma}{2\nu_Y(\gamma)+1}\,\partial_\theta P_X^\gamma(\gamma)\,\partial_\theta P_Y^\gamma(\gamma)\int_0^{2\pi}\!\!\int_0^\infty\psi(r\sin\gamma\cos\varphi,r\sin\gamma\sin\varphi)\,r^{\nu_X(\gamma)-\nu_Y(\gamma)-2}\,t_X(\varphi)t_Y(\varphi)\,dr\,d\varphi.\tag{3.6}$$
*For fixed $\gamma$ the functionals $\mathsf M_Y^\gamma$, $Y\in\mathcal S$, are linearly independent on $C_c^\infty(\mathcal A)$.* Indeed, if $\sum_Yc_Y\mathsf M_Y^\gamma=0$, then, since $\partial_\theta P_X^\gamma(\gamma)\,\partial_\theta P_Y^\gamma(\gamma)\ne0$ and $t_X\ne0$ a.e., $\sum_Yc_Y'r^{-\nu_Y(\gamma)}t_Y(\varphi)=0$ for $r$ in an interval and all $\varphi$, where $c_Y'$ is a nonzero multiple of $c_Y$. By orthogonality of the distinct functions $\cos m\varphi$, $\sin m\varphi$ this splits into relations $\sum_jc'_{(m,j,\sigma)}r^{-\nu_{m,j}(\gamma)}=0$ on an interval, and the exponents $\nu_{m,j}(\gamma)$, $j=0,1,\dots$, are distinct; so $c'=0$. Hence for every $\gamma_0\in\Gamma$ there are $\psi_1,\dots,\psi_M\in C_c^\infty(\mathcal A)$ with $\det(\mathsf M_Y^{\gamma_0}[\psi_i])_{Y,i}\ne0$. By (C1), (C2) these determinants are continuous in $\gamma$. By compactness of $\Gamma$ finitely many $M$-tuples suffice: for each $\gamma\in\Gamma$ we fix one of them, $(\psi_i)$, such that the matrix $\mathsf M^\gamma=(\mathsf M^\gamma_Y[\psi_i])_{Y,i}$ satisfies $\|(\mathsf M^\gamma)^{-1}\|\le C$, and $\|\psi_i\|_{C^2}\le C$.

**Step 2 (transport to a fixed domain).** Let $\chi\in C^\infty([0,\infty))$, $0\le\chi\le1$, $\chi=1$ on $[0,\frac12]$, $\chi=0$ on $[1,\infty)$; $\eta\in C_c^\infty(B_8)$, $0\le\eta\le1$, $\eta=1$ on $B_4$. For $q=(\kappa,p)\in\mathbb R\times\mathbb R^M$, $|q|:=|\kappa|+|p|$, put
$$\zeta_q(z')=\kappa|z'|\chi(|z'|)+\sum_{i=1}^Mp_i\psi_i(z'),\qquad T_q(z)=z+\zeta_q(z')\eta(z)e_3 .$$
There is $q_0=q_0(\Gamma,\mathcal L,X)>0$ such that for $|q|\le q_0$: $\|DT_q-I\|_\infty+\sup|T_q-{\rm id}|\le C|q|\le\frac14$, and $T_q$ is a bi-Lipschitz homeomorphism of $\mathbb R^3$, the identity off $B_8$, which maps every vertical line increasingly onto itself. *Claim:*
$$T_q(\Omega^s)=\Omega_q^s:=\{|z|<\tfrac1s,\ z_3>f_s(z')+\zeta_q(z')\}.\tag{3.7}$$
On a vertical line with $\zeta_q(z')=0$, $T_q$ is the identity. If $\zeta_q(z')\ne0$, then $|z'|<2<\rho$, so $f_s(z')=\cot\gamma|z'|$, and the point $(z',f_s(z'))$ lies in $B_4$, where $\eta=1$; so $T_q$ maps it to $(z',f_s(z')+\zeta_q(z'))$. As $T_q$ is increasing on vertical lines and the identity off $B_8\subset B_{1/s}$, (3.7) follows. So $\Omega_q^s=s^{-1}\Omega_{f_q}$ with
$$f_q(y')=f(y')+s\,\zeta_q(y'/s).$$
From now on $\kappa:=\cot\gamma'-\cot\gamma$, $|\kappa|\le C\vartheta$. Then $f_q=f$ for $|y'|\ge2s$, $f_q=\cot\gamma'|y'|$ for $|y'|\le\frac s2$, $|\nabla(f_q-f)|\le C|q|$; and since $f=\cot\gamma|y'|$ where $f_q\ne f$, $|\nabla f_q|\le0.21+C|q|\le\frac12$ there. So $f_q\in\mathcal F(\gamma',\frac s2)$.

Let $\hat H_q(z)=\beta^{-1}h_{f_q}(sz)$ and $\tilde H_q=\hat H_q\circ T_q$. Since $T_q={\rm id}$ on the support of $G(s\,\cdot)$ (as $8s<0.6$), $w_q:=\tilde H_q-H\in H_0^1(\Omega^s)$, and a change of variables in the weak equation of $\hat H_q$ gives, for all $\phi\in H_0^1(\Omega^s)$,
$$\int_{\Omega^s}A_q\nabla w_q\cdot\nabla\phi=-\int_{\Omega^s}(A_q-I)\nabla H\cdot\nabla\phi,\qquad A_q=\det(DT_q)\,(DT_q)^{-1}(DT_q)^{-\top}.\tag{3.8}$$
$A_q=I$ off $B_8$, $\|A_q-I\|_\infty\le C|q|\le\frac12$ (decrease $q_0$), $\|A_q-A_{q'}\|_\infty\le C|q-q'|$. Testing (3.8), and the difference of (3.8) for $q$ and $q'$, with the solutions themselves and using (3.5):
$$\|\nabla w_q\|_{L^2}\le C|q|,\qquad\|\nabla(w_q-w_{q'})\|_{L^2}\le C|q-q'|.\tag{3.9}$$
By Sobolev's inequality in $\mathbb R^3$ (functions of $H_0^1(\Omega^s)$ are extended by $0$),
$$\|w_q\|_{L^2(B_\varrho)}\le C\varrho\,\|w_q\|_{L^6}\le C\varrho\,|q|\qquad(\varrho>0).\tag{3.10}$$
For $q=(0,p)$ let $V=V_p=\sum_ip_i\psi_i(z')\eta(z)e_3$, a smooth vector field, and $\mathsf B[p]=(\operatorname{div}V)I-DV-DV^\top$. Then $|A_{(0,p)}-I-\mathsf B[p]|\le C|p|^2$. Let $w_p^{\rm lin}\in H_0^1(\Omega^s)$ solve $\int\nabla w_p^{\rm lin}\cdot\nabla\phi=-\int\mathsf B[p]\nabla H\cdot\nabla\phi$. From (3.8), (3.9)
$$\|\nabla(w_{(0,p)}-w_p^{\rm lin})\|_{L^2}\le C|p|^2 .\tag{3.11}$$

**Step 3 (the coefficients as integrals).** For $\gamma\in\Gamma$, $Y\in\mathcal L$ let $m_Y^\gamma(z)=a_0|z|^{-\nu_Y(\gamma)}\Phi_Y^\gamma(z/|z|)$ for $z\in K_\gamma$, $\frac18<|z|<\frac14$, and $m_Y^\gamma=0$ elsewhere, where $a_0^{-1}=\int_{1/8}^{1/4}r^2dr$. By Lemma 1, $c_Y^\gamma(F)=\int Fm_Y^\gamma dz$ if $F$ is as in Lemma 1 with $\varrho\ge\frac14$. By (C1), (C2) the map $\gamma\mapsto m_Y^\gamma\in L^2(\mathbb R^3)$ is continuous. In $B_{1/2}$ we have $T_q(z)=\mathsf S_\kappa(z):=z+\kappa|z'|e_3$, which is volume preserving and maps $K_\gamma$ onto $K_{\gamma'}$. Since $\{m_Y^\gamma:\gamma\in\Gamma\}$ is compact in $L^2$,
$$\varpi(\vartheta):=\max_{Y\in\mathcal L}\sup\bigl\{\|m_Y^{\gamma'}\circ\mathsf S_{\kappa}-m_Y^\gamma\|_{L^2}:\ \gamma,\gamma'\in\Gamma,\ |\gamma-\gamma'|\le\vartheta,\ \kappa=\cot\gamma'-\cot\gamma\bigr\}\to0\quad(\vartheta\to0).$$
In $B_{1/2}$, $\Omega_q^s$ coincides with $K_{\gamma'}$, so $\hat H_q$ has coefficients there, and for $Y\in\mathcal L$
$$E_Y(p):=c_Y^{\gamma'}(\hat H_{(\kappa,p)})=\int\hat H_{(\kappa,p)}m_Y^{\gamma'}=\int\tilde H_{(\kappa,p)}\,(m_Y^{\gamma'}\circ\mathsf S_\kappa)\,dz .$$
$E_Y$ is continuous in $p$, by (3.9) and (3.10). As $\|\tilde H_q\|_{L^2(B_{1/2})}\le C$, (3.9)–(3.11) give
$$E_Y(p)=\int\tilde H_{(0,p)}m_Y^\gamma+O(|\kappa|+\varpi(\vartheta))=c_Y^\gamma(H)+c_Y^\gamma(w_p^{\rm lin})+O(|p|^2+|\kappa|+\varpi(\vartheta)),\tag{3.12}$$
($w_p^{\rm lin}$ is harmonic in $K_\gamma\cap B_1$ with zero boundary values on $\partial K_\gamma$, because $\mathsf B[p]=0$ for $|z'|\le1$). By (3.1), $|c_Y^\gamma(H)-\delta_{XY}|=|\int(H-u_X^\gamma)m_Y^\gamma|\le C\vartheta$.

**Step 4 (the linear part).** *Claim:* for $Y\in\mathcal S$, $\ c_Y^\gamma(w_p^{\rm lin})=\sum_ip_i\mathsf M_Y^\gamma[\psi_i]+O\bigl(|p|(\vartheta+\rho^{-1/2})\bigr)$.

*Dual function.* Let $\chi_\rho(z)=\chi(|z|/\rho)$ and $W=\chi_\rho u_Y^{\gamma,*}+\omega$, where $\omega\in H_0^1(\Omega^s)$, $-\Delta\omega=g:=\Delta(\chi_\rho u_Y^{\gamma,*})=2\nabla\chi_\rho\cdot\nabla u_Y^{\gamma,*}+u_Y^{\gamma,*}\Delta\chi_\rho$. $g$ is supported in $\{\frac\rho2\le|z|\le\rho\}$ and $|g|\le C\rho^{-3}$, so $\|g\|_{L^{6/5}}\le C\rho^{-1/2}$ and $\|\nabla\omega\|_{L^2}\le C\|g\|_{L^{6/5}}\le C\rho^{-1/2}$. So $W$ is harmonic in $\Omega^s$, it vanishes on $\partial\Omega^s\setminus\{0\}$ (in the sense that $(1-k)W\in H_0^1(\Omega^s)$ if $k\in C_c^\infty$, $k=1$ near $0$), and near $0$, by Lemma 1, $W=u_Y^{\gamma,*}+\sum_Ld_Lu_L^\gamma$.

*Green's identity.* Let $w=w_p^{\rm lin}$ and let $k(|z|)$ be smooth, $k=0$ for $|z|\le\frac18$, $k=1$ for $|z|\ge\frac14$. Test the equation of $w$ with $kW\in H_0^1(\Omega^s)$ and the equation of $W$ with $kw$; note $k=1$ on $\operatorname{supp}\mathsf B[p]$:
$$\int\nabla w\cdot\nabla(kW)=-\int\mathsf B[p]\nabla H\cdot\nabla W,\qquad\int\nabla W\cdot\nabla(kw)=0 .$$
Subtract: $\int\nabla k\cdot(W\nabla w-w\nabla W)=-\int\mathsf B[p]\nabla H\cdot\nabla W$. The left side is $\int_{1/8}^{1/4}k'(r)\,r^2\int_{\Sigma_\gamma}(W\partial_rw-w\partial_rW)(r\omega)\,d\omega\,dr$. With $w=\sum_Lc_Lu_L^\gamma$ and orthogonality, the inner expression equals $c_Y(\nu_Y+(1+\nu_Y))$; the products of regular terms cancel. As $\int k'=1$,
$$(2\nu_Y(\gamma)+1)\,c_Y^\gamma(w_p^{\rm lin})=-\int_{\Omega^s}\mathsf B[p]\nabla H\cdot\nabla W\,dz .$$
On $\operatorname{supp}\mathsf B[p]\subset B_8\cap\{|z'|\ge1\}$ we have $W=u_Y^{\gamma,*}+\omega$, $|\nabla u^{\gamma,*}_Y|\le C$. By (3.5) the right side is $-\int_{K_\gamma}\mathsf B[p]\nabla u_X^\gamma\cdot\nabla u_Y^{\gamma,*}+O(|p|(\vartheta+\rho^{-1/2}))$.

*Hadamard's formula.* For $a,b$ harmonic and smooth near $\operatorname{supp}V\cap\overline{K_\gamma}$, a direct computation gives
$$\operatorname{div}\bigl[(V\cdot\nabla a)\nabla b+(V\cdot\nabla b)\nabla a-(\nabla a\cdot\nabla b)V\bigr]=\nabla a\cdot\bigl(DV+DV^\top-(\operatorname{div}V)I\bigr)\nabla b=-\mathsf B[p]\nabla a\cdot\nabla b .$$
If $a=b=0$ on $\partial K_\gamma$, then on $\partial K_\gamma$ the flux of the bracket through the boundary with outer normal $n$ is $(V\cdot n)\partial_na\,\partial_nb$. So
$$-\int_{K_\gamma}\mathsf B[p]\nabla u_X^\gamma\cdot\nabla u_Y^{\gamma,*}=\int_{\partial K_\gamma}(V\cdot n)\,\partial_nu_X^\gamma\,\partial_nu_Y^{\gamma,*}\,dS .$$
On $\partial K_\gamma$: $n=e_\theta$, $e_3\cdot n=-\sin\gamma$, $\partial_n=\frac1r\partial_\theta$, $dS=r\sin\gamma\,dr\,d\varphi$, $\partial_nu_X^\gamma=r^{\nu_X-1}\partial_\theta P_X^\gamma(\gamma)t_X(\varphi)$, $\partial_nu_Y^{\gamma,*}=r^{-\nu_Y-2}\partial_\theta P_Y^\gamma(\gamma)t_Y(\varphi)$, and $\eta=1$ on $\operatorname{supp}\psi_i(z')\cap\partial K_\gamma$. So the last integral is $(2\nu_Y+1)\sum_ip_i\mathsf M_Y^\gamma[\psi_i]$, by (3.6). This proves the claim.

**Step 5 (solving for $p$).** By (3.12) and Step 4, for $|p|\le\frac{q_0}2$, $|\kappa|\le\frac{q_0}2$, $Y\in\mathcal S$: $E_Y(p)=(\mathsf M^\gamma p)_Y+e_Y(p)$, $e$ continuous,
$$|e(p)|\le C\bigl(|p|^2+|p|\,\vartheta^{1/2}+\vartheta+\varpi(\vartheta)\bigr)$$
($\rho^{-1/2}\le\vartheta^{1/2}$, $|\kappa|\le C\vartheta$). Consider $p\mapsto(\mathsf M^\gamma)^{-1}(\tau-e(p))$ on $\{|p|\le p_*\}$. Its values are bounded by $C(\vartheta+p_*^2+p_*\vartheta^{1/2}+\varpi(\vartheta))$. First fix $p_*=p_*(\varepsilon,\Gamma,\mathcal L,X)\le\frac{q_0}2$ small (so that $Cp_*\le\frac14$, and more conditions below), then $\vartheta$ small depending on $p_*$, so that this bound is $\le p_*$. By Brouwer's theorem there is a fixed point $p$, $|p|\le p_*$, i.e. $E_Y(p)=\tau_Y$ for $Y\in\mathcal S$. Let $\hat f=f_{(\kappa,p)}$. Since $\hat H(z)=\beta^{-1}\hat h(sz)$, $c_Y^{\gamma'}(\hat H)=\beta^{-1}s^{\nu_Y(\gamma')}c_Y^{\gamma'}(\hat h)$; this is the first part of (3.3). Moreover $E_X(p)=\int(H+w_q)(m_X^{\gamma'}\circ\mathsf S_\kappa)=1+O(\vartheta+|q|+\varpi(\vartheta))\ge\frac12$ if $p_*$ and $\vartheta$ are small. (3.2) holds if $C(p_*+C\vartheta)\le\varepsilon$.

**Step 6 (the change of $h$).** $\hat H_q-H=w_q\circ T_q^{-1}+(H\circ T_q^{-1}-H)$. By (3.10) the first term is $\le C(1+\varrho)|q|$ in $L^2(B_\varrho)$. The second is supported in $B_8$; writing it as $\int_0^1\nabla H(z+t\xi(z))\cdot\xi(z)dt$ with $\xi=T_q^{-1}-{\rm id}$, $|\xi|+|D\xi|\le C|q|\le\frac12$, its $L^2$ norm is $\le C|q|\,\|\nabla H\|_{L^2(B_9)}\le C|q|$. So
$$\|\hat H_q-H\|_{L^2(B_\varrho)}\le C(1+\varrho)|q|\qquad(0<\varrho\le\tfrac1s).$$
Lower bounds for $H$: for $\frac14\le\varrho\le1$, $\|H\|_{L^2(B_\varrho)}\ge\|u_X^\gamma\|_{L^2(K_\gamma\cap B_{1/4})}-\vartheta\ge c$. For $1\le\varrho\le\rho$, $\|H\|_{L^2(B_\varrho)}\ge c\varrho^{3/2}$ by Lemma 1. For $\rho\le\varrho\le\frac1s$, $\|H\|_{L^2(B_\varrho)}\ge c\rho^{3/2}=c(r_0/s)^{3/2}$, while $1+\varrho\le\frac2s$. So the quotient $\|\hat H_q-H\|_{L^2(B_\varrho)}/\|H\|_{L^2(B_\varrho)}$ is at most $C|q|$ for $\frac14\le\varrho\le1$, at most $C|q|\varrho^{-1/2}$ for $1\le\varrho\le\rho$, and at most $C|q|s^{1/2}r_0^{-3/2}\le C|q|$ for $\varrho\ge\rho$ (as $s\le r_0^3$). With $C|q|\le C(p_*+C\vartheta)\le\frac\varepsilon2$ and $r=s\varrho$ this is (3.4): for $r\ge\frac{r_0}2$, $C|q|\varrho^{-1/2}\le\varepsilon(s/r_0)^{1/2}\le(s/r_0^3)^{1/2}$. $\square$

## 4. Domination, and one stage

**Definition.** Let $f\in\mathcal F(\gamma,r_0)$ and $X\in\mathcal M$. $h_f$ is *$X$-dominated* if $c_X^\gamma(h_f)\ne0$ and $c_Y^\gamma(h_f)=0$ for every $Y\ne X$ with $\nu_Y(\gamma)\le\nu_X(\gamma)$.

**Lemma 4 (waiting).** If $h_f$ is $X$-dominated and $\beta_s=c_X^\gamma(h_f)s^{\nu_X(\gamma)}$, then $\|\beta_s^{-1}h_f(s\,\cdot)-u_X^\gamma\|_{L^2(K_\gamma\cap B_{16})}\to0$ as $s\to0$.

*Proof.* Let $\nu_+=\min\{\nu_Y(\gamma):\nu_Y(\gamma)>\nu_X(\gamma)\}$ (it exists by (C3)). By Lemma 1, for $16s\le r_0$ the square of the norm is
$$c_X^{-2}s^{-2\nu_X-3}\sum_{\nu_Y\ge\nu_+}\frac{c_Y^2(16s)^{2\nu_Y+3}}{2\nu_Y+3}\le c_X^{-2}s^{-2\nu_X-3}\Bigl(\frac{16s}{r_0}\Bigr)^{2\nu_++3}\int_{B_{r_0}}h_f^2\to0.\qquad\square$$

**Lemma 5 (one stage).** Let $X\ne X'$ be labels and $\gamma_*\in J_0$ with
$$\nu_X(\gamma_*)>\nu_{X'}(\gamma_*).$$
Let $\Gamma$ be the closed interval with end points $\frac\pi2$ and $\gamma_*$, $\mu=\min_{\gamma\in\Gamma}\min(\nu_X(\gamma),\nu_{X'}(\gamma))$ and $0<\varepsilon\le\frac1{10}$. Let $f_0\in\mathcal F(\frac\pi2,r_0)$ be such that $h_{f_0}$ is $X$-dominated, and let $\epsilon_1,\epsilon_2,\dots$ be positive numbers. Then there are $k\ge1$ and $f_i\in\mathcal F(\gamma_i,r_i)$, $\gamma_i\in\Gamma$, $i=1,\dots,k$, with $\gamma_k=\frac\pi2$, $r_i\le\frac18r_{i-1}$ and, with $h_i=h_{f_i}$, for $i=1,\dots,k$:
(a) $f_i=f_{i-1}$ for $|y'|\ge4r_i$, and $|\nabla(f_i-f_{i-1})|\le\varepsilon$;
(b) $\|h_i-h_{i-1}\|_{L^2(B_r)}\le\varepsilon\|h_{i-1}\|_{L^2(B_r)}$ for $\frac{r_i}2\le r\le1$, and $\le\epsilon_i\|h_{i-1}\|_{L^2(B_r)}$ for $\frac{r_{i-1}}2\le r\le1$;
(c) $c_Y^{\gamma_i}(h_i)=0$ whenever $\nu_Y(\gamma_i)<\mu$;
(d) $h_k$ is $X'$-dominated.

*Proof.* Let $\mathcal L=\{Y\in\mathcal M:\nu_Y(\gamma)\le\max(\nu_X(\gamma),\nu_{X'}(\gamma))\text{ for some }\gamma\in\Gamma\}$. It is finite by (C3), and $X,X'\in\mathcal L$. Let $\vartheta=\min\{\vartheta(\Gamma,\mathcal L,X,\varepsilon),\vartheta(\Gamma,\mathcal L,X',\varepsilon)\}$ (Lemma 3), and let $\frac\pi2=g_0,g_1,\dots,g_J=\gamma_*$ be points of $\Gamma$ with $|g_i-g_{i-1}|\le\vartheta$.

All steps have the same form. Given $f_{i-1}\in\mathcal F(\gamma_{i-1},r_{i-1})$ such that $h_{i-1}$ is $L$-dominated, $L\in\{X,X'\}$, choose $s_i>0$ so small that $s_i\le\vartheta r_{i-1}^3$, $(s_i/r_{i-1}^3)^{1/2}\le\epsilon_i$ and (3.1) holds for $h_{i-1}$ with $L$ in place of $X$, $s=s_i$, $\beta=\beta_{s_i}$ (Lemma 4). Apply Lemma 3 with $L$ in place of $X$, some $\gamma'=\gamma_i$ and some $\tau$; let $f_i=\hat f$, $r_i=\frac{s_i}2$. Then (a) and (b) are (3.2) and (3.4), and $r_i\le\frac18r_{i-1}$.

*Phase 1: $J$ steps with $L=X$, $\gamma_i=g_i$, $\tau=0$ ($1\le i\le J$).* After step $i$, $c_Y^{g_i}(h_i)=0$ for all $Y\in\mathcal L\setminus\{X\}$ and $c_X^{g_i}(h_i)\ne0$. If $Y\ne X$ and $\nu_Y(g_i)\le\nu_X(g_i)$, then $Y\in\mathcal L$; so $h_i$ is $X$-dominated, and the next step is possible.

*Phase 2: one step with $L=X$, $\gamma_{J+1}=\gamma_J=\gamma_*$, $\tau_{X'}=\vartheta$ and $\tau_Y=0$ for $Y\in\mathcal L\setminus\{X,X'\}$.* Now $c_{X'}^{\gamma_*}(h_{J+1})\ne0$ and $c_Y^{\gamma_*}(h_{J+1})=0$ for $Y\in\mathcal L\setminus\{X,X'\}$. If $Y\ne X'$ and $\nu_Y(\gamma_*)\le\nu_{X'}(\gamma_*)$, then $Y\in\mathcal L$, and $Y\ne X$ because $\nu_X(\gamma_*)>\nu_{X'}(\gamma_*)$; so $c_Y^{\gamma_*}(h_{J+1})=0$. Hence $h_{J+1}$ is $X'$-dominated.

*Phase 3: $J$ steps with $L=X'$, $\gamma_{J+1+i}=g_{J-i}$, $\tau=0$ ($1\le i\le J$).* After each step $c_Y=0$ for all $Y\in\mathcal L\setminus\{X'\}$ (in particular for $Y=X$) and $c_{X'}\ne0$, so $h_{J+1+i}$ is $X'$-dominated. After the last step the angle is $g_0=\frac\pi2$. This proves (d) with $k=2J+1$.

(c): after every step the labels $Y$ with $c_Y^{\gamma_i}(h_i)\ne0$ are $X$, $X'$ or not in $\mathcal L$, and in the last case $\nu_Y(\gamma_i)>\max(\nu_X(\gamma_i),\nu_{X'}(\gamma_i))\ge\mu$. $\square$

## 5. Proof of Theorem 1

**Parameters.** Let $0<\varepsilon\le1$ and $\delta_1=\min(\frac\varepsilon4,\frac1{10})$. For $l\ge1$ let $j(\delta_1/l)$ be the numbers of Lemma 2; we may assume that they are nondecreasing in $l$. Let $j_1=j(\delta_1)$. The labels are
$$X_{2i-1}=Z_{j_1+i-1},\qquad X_{2i}=S_{j_1+i-1}\qquad(i\ge1).$$
Stage $n$ ($n\ge1$) leads from $X_n$ to $X_{n+1}$. Let $\delta_n=\delta_1/l_n$, where $l_n$ is the largest $l\le n$ with $j(\delta_1/l)\le j_1+\lfloor\frac{n-1}2\rfloor$. Then $\delta_n\le\delta_1$ is nonincreasing and $\delta_n\to0$. In stage $n$ take $\gamma_*=\gamma_*^{(n)}=\frac\pi2-\delta_n$ for odd $n$ and $\frac\pi2+\delta_n$ for even $n$. By Lemma 2, $\nu_{X_n}(\gamma_*^{(n)})>\nu_{X_{n+1}}(\gamma_*^{(n)})$. Let $\Gamma_n$ be the interval between $\frac\pi2$ and $\gamma_*^{(n)}$ and $\mu_n=\min_{\Gamma_n}\min(\nu_{X_n},\nu_{X_{n+1}})$. By (C3) (the labels $X_n$ are distinct) $\mu_n\to\infty$.

**Construction.** The boundary data are those of §3 with $X_1=Z_{j_1}$. Let $f_0=0\in\mathcal F(\frac\pi2,\frac12)$; then $h_{f_0}=u_{X_1}^{\pi/2}$ is $X_1$-dominated. Apply Lemma 5 successively for $n=1,2,\dots$, with $X=X_n$, $X'=X_{n+1}$, $\gamma_*=\gamma_*^{(n)}$, with $\delta_n$ in place of $\varepsilon$, starting from the last function of the previous stage, and with $\epsilon_i=2^{-i-10}$, where $i$ now counts all steps of all stages. We get $f_i\in\mathcal F(\gamma_i,r_i)$, $i\ge0$, $h_i=h_{f_i}$; let $n(i)$ be the stage of step $i\ge1$. Then $r_i\le\frac18r_{i-1}$, and:

(5.1) $f_i=f_{i-1}$ for $|y'|\ge4r_i$, $|\nabla(f_i-f_{i-1})|\le\delta_{n(i)}$, $|\gamma_i-\frac\pi2|\le\delta_{n(i)}$;

(5.2) $\|h_i-h_{i-1}\|_{L^2(B_r)}\le\frac1{10}\|h_{i-1}\|_{L^2(B_r)}$ for $\frac{r_i}2\le r\le1$, and $\le2^{-i-10}\|h_{i-1}\|_{L^2(B_r)}$ for $\frac{r_{i-1}}2\le r\le1$;

(5.3) $c_Y^{\gamma_i}(h_i)=0$ whenever $\nu_Y(\gamma_i)<\mu_{n(i)}$.

**The function $f$.** By (5.1), $f_l=f_i$ for $|y'|\ge4r_{i+1}$ and all $l\ge i$. So $f=\lim f_i$ exists, $f=f_i$ for $|y'|\ge4r_{i+1}$, $f(0)=0$, $f\in C^\infty(\mathbb R^2\setminus\{0\})$ and $f=0$ for $|y'|\ge\frac12$ (since $4r_1\le\frac14$). On $\{4r_{i+1}\le|y'|\le4r_i\}$, $i\ge1$, $f=f_i$, and there $f_{i-1}=\cot\gamma_{i-1}|y'|$, because $4r_i\le r_{i-1}$. Here $|\gamma_{i-1}-\frac\pi2|\le\delta_{n(i)}$ (if step $i$ is the first one of its stage, $\gamma_{i-1}=\frac\pi2$). So $|\nabla f|\le\tan\delta_{n(i)}+\delta_{n(i)}\le3\delta_{n(i)}$ there. Hence $|\nabla f|\le3\delta_1\le\varepsilon$ on $\mathbb R^2\setminus\{0\}$ and $\nabla f(y')\to0$ as $y'\to0$; so $f\in C^1(\mathbb R^2)$ and $\nabla f(0)=0$.

**The function $h$.** Let $i<l$ and $\varrho=8r_{i+1}$. Outside $B_\varrho$ the domains $\Omega_{f_i}$, $\Omega_{f_l}$, $\Omega_f$ coincide: the functions $f_i,f_l,f$ agree for $|y'|\ge4r_{i+1}$, and for $|y'|<4r_{i+1}$ they are bounded by $2r_{i+1}$, while $|y_3|>6r_{i+1}$ if moreover $|y|\ge\varrho$. The function $h_i-h_l$ is harmonic in $\Omega_f\setminus\overline{B_\varrho}$, continuous on the closure, $0$ on $\partial\Omega_f\setminus B_\varrho$, and bounded by $2G_\infty$. By the maximum principle $|h_i-h_l|\le2G_\infty\varrho/|y|$. So $h_i$ converges, uniformly on $\overline{\Omega_f}\setminus B_t$ for every $t>0$, to a function $h$ that is harmonic in $\Omega_f$, continuous on $\overline{\Omega_f}\setminus\{0\}$, bounded by $G_\infty$, zero on $\overline{S_f}\setminus\{0\}$ and equal to $u_{X_1}^{\pi/2}$ on $\partial\Omega_f\cap\{|y|=1\}$. In particular $h\not\equiv0$. Since all $h_i$ are bounded by $G_\infty$, also $h_i\to h$ in $L^2(B_1)$ (extensions by $0$).

**The doubling index.** Let $i\ge1$ and $\frac{r_{i+1}}2\le r\le1$. By (5.2), for $l\ge i+1$ we have $r\ge\frac{r_l}2$, so $\|h_{l+1}-h_l\|_{L^2(B_r)}\le2^{-l-11}\|h_l\|_{L^2(B_r)}$; and $\|h_{i+1}-h_i\|_{L^2(B_r)}\le\frac1{10}\|h_i\|_{L^2(B_r)}$. Hence
$$\|h-h_i\|_{L^2(B_r)}\le\Bigl(\tfrac{11}{10}\prod_{l>i}(1+2^{-l-11})-1\Bigr)\|h_i\|_{L^2(B_r)}\le\tfrac18\|h_i\|_{L^2(B_r)} .$$
Let now $\frac{r_{i+1}}2\le r\le\frac{r_i}2$. The estimate holds for $r$ and for $2r$, so $N_h(0,r)\ge N_{h_i}(0,r)-2\log\frac{9/8}{7/8}\ge N_{h_i}(0,r)-1$. Since $2r\le r_i$ and $\Omega_{f_i}\cap B_{r_i}=K_{\gamma_i}\cap B_{r_i}$, Lemma 1 and (5.3) give $N_{h_i}(0,r)\ge(2\mu_{n(i)}+3)\log2$. So
$$N_h(0,r)\ge(2\mu_{n(i)}+3)\log2-1\qquad\bigl(\tfrac{r_{i+1}}2\le r\le\tfrac{r_i}2,\ i\ge1\bigr).$$
As $i\to\infty$, $n(i)\to\infty$ (every stage has finitely many steps) and $\mu_{n(i)}\to\infty$. Hence $\lim_{r\to0}N_h(0,r)=\infty$.

**Continuity at $0$; infinite order.** Let $K\ge1$ and let $t_K\in(0,\frac14)$ be such that $N_h(0,r)\ge2K+3$ for $r\le t_K$. Then $H_h(0,2^{-l}t_K)\le e^{-(2K+3)l}H_h(0,t_K)$, so $H_h(0,r)\le C_Kr^{2K+3}$ for $r\le t_K$ (as $e>2$). The function $|h|$, extended by $0$, is subharmonic in $B_1\setminus\{0\}$; so for $y\in\Omega_f$, $|y|\le\frac{t_K}2$, the mean value inequality in $B(y,\frac{|y|}2)$ gives $|h(y)|^2\le C|y|^{-3}H_h(0,2|y|)\le C_K'|y|^{2K}$. So $h(y)\to0$ as $y\to0$, $h\in C(\overline{\Omega_f})$ with $h(0)=0$, and $\sup_{\Omega_f\cap B_r}|h|=O(r^K)$ for every $K$. This proves Theorem 1 and Corollary 3 for $d=3$. $\blacksquare$

## 6. Dimensions $d\ge4$ (Theorem 2)

Let $f,h$ be as in Theorem 1, $k=d-3$. Write points of $\mathbb R^d$ as $(y_1,y_2,x,y_d)$, $x\in\mathbb R^k$, and put $\tilde f(y_1,y_2,x)=f(y_1,y_2)$, $\tilde h(y_1,y_2,x,y_d)=h(y_1,y_2,y_d)$. If $(y_1,y_2,x,y_d)\in\Omega_{\tilde f}$, then $(y_1,y_2,y_d)\in\Omega_f$; so $\tilde h$ is defined, harmonic in $\Omega_{\tilde f}$, continuous on the closure, zero on $\overline{S_{\tilde f}}$ and $\not\equiv0$. $\tilde f\in C^1$, $|\nabla\tilde f|\le\varepsilon$, $\tilde f$ is smooth off $\{y_1=y_2=0\}$. With $F(t)=H_h(0,t)$, $b_k$ the volume of the unit ball of $\mathbb R^k$ and $(r^2-|z|^2)^{k/2}=\int_{|z|}^rkt(r^2-t^2)^{k/2-1}dt$,
$$H_{\tilde h}(0,r)=b_k\int_{B_r\cap\Omega_f}h(z)^2(r^2-|z|^2)^{k/2}dz=b_kk\,r^k\int_0^1F(r\sigma)\,\sigma(1-\sigma^2)^{k/2-1}d\sigma .$$
If $F(2t)\ge e^KF(t)$ for $t\le t_K$, then $H_{\tilde h}(0,2r)\ge2^ke^KH_{\tilde h}(0,r)$ for $r\le t_K$, i.e. $N_{\tilde h}(0,r)\ge K$. So $N_{\tilde h}(0,r)\to\infty$, and $|\tilde h(y)|\le\sup_{\Omega_f\cap B_{|y|}}|h|=O(|y|^K)$. $\blacksquare$

## 7. Sanity checks

1. *$d=2$.* The construction does not work in the plane, as it must not: the cross-section is an interval, the exponents $\pi j/\gamma$ of a sector are ordered for all angles, and there is no pair $X,X'$ with $\nu_X(\gamma_*)>\nu_{X'}(\gamma_*)$, $\nu_X<\nu_{X'}$ at the initial angle. The step lemma itself has a planar version (one can cancel lower modes), which is harmless.
2. *Rotationally symmetric domains and one Fourier mode.* Here only labels with the same $m$ occur, and their exponents are ordered; no contradiction with the two-dimensional character of that case.
3. *Dini domains.* In stage $n$ the angle has to change by at least $c/\nu_{X_n}(\frac\pi2)$ to interchange the order of two exponents that differ by $1$ (derivative of $\nu_Y$ in $\gamma$ is $O(\nu_Y)$: by (1.1), $\frac{d}{d\gamma}\log(\nu(\nu+1))=-\frac2{\sin\gamma}\langle\cos\theta\rangle$, where $\langle\cdot\rangle$ is the mean with weight $p_{m,\nu}^2\sin\theta$). As $\sum_n\nu_{X_n}(\frac\pi2)^{-1}=\sum\frac1{n+C}=\infty$, the total variation of the slope over dyadic scales is infinite, so $\nabla f$ is not Dini continuous, in agreement with the theorem of Adolfsson–Escauriaza and Kukavica–Nyström.
4. *Growth.* [LMNN, Lemma 4] allows at most $N_h(0,2^{-l})\le\prod(1+C\tau_i)$, $\tau_i$ the flatness at scale $2^{-i}$. In the construction one stage takes many scales, so $N_h$ grows much more slowly.
5. *Conical points.* By D. Kriventsov and Z. Li (arXiv:2307.10517, Theorem 1.3) at a conical point the doubling index has a limit which is a finite characteristic number or $+\infty$; they remark that the second case (failure of strong unique continuation) is not excluded by their theorem. In Theorem 1 the point $0$ is conical with tangent cone a half-space and the limit is $+\infty$.
6. *Formula (3.6)* for $\gamma=\frac\pi2$ and $Y=(0,0,{\rm c})$: $u_Y=ay_3$ with $a^2=\frac3{2\pi}$, $u_Y^*=ay_3|y|^{-3}$. The first variation $v$ of the solution under $y_3>\zeta(y')$ has boundary values $-\zeta\partial_3u_X$, and Poisson's formula gives $\partial_3v(0)=-\frac1{2\pi}\int\zeta\,\partial_3u_X|y'|^{-3}dy'$, so $c_Y=\frac{\partial_3v(0)}a=-\frac1{2\pi a}\int\zeta\,\partial_3u_X|y'|^{-3}dy'$. The boundary integral in Step 4 gives $\frac13\int(-\zeta)(\partial_3u_X)(a|y'|^{-3})dy'$, which is the same number because $\frac a3=\frac1{2\pi a}$.

## 8. Match with the sheet

- *Verbatim question:* "we know that the doubling index over balls centered on $\partial\Omega\cap B$ stays uniformly bounded. We do not know if this is still true for Lipschitz domains." Precise restatement on the sheet: is $\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap\frac14B,\ 0<r<R/16\}<\infty$? **Answer: no for every $d\ge3$**, for general Lipschitz domains, for Lipschitz domains with small constant and for $C^1$ domains. For $d=2$ the answer is yes (sheet, item (2)). So the question is settled in all dimensions, in both readings of "Lipschitz" recorded on the sheet.
- The quantitative form ((Q-quant) on the sheet) also fails for $d\ge3$, since already the qualitative one fails.
- *What stays open on the sheet:* whether the doubling index is bounded at log-spiral vertices with large twist and at log-periodic vertices; the optimal condition on the modulus of continuity of $\nabla f$ (the present proof is qualitative); the size of the set of bad boundary points (it has surface measure zero for small Lipschitz constant, by [Tol]). These are refinements, not the question of the source.
- The remark of the source that $N_h(x_0,r)=O(r^{-a})$ "is sufficient for our purposes" is not affected.

## 9. Literature

*Read.* The sheet N099 and its references; the target folder `boundary-doubling-lipschitz` (NOTE, constructor reports). Kriventsov–Li, arXiv:2307.10517 (abstract, introduction). Search results and abstracts of: Tolsa, arXiv:2004.10721; Kenig–Zhao, arXiv:2102.07281 and arXiv:2212.01541; Bourgain–Wolff, Colloq. Math. 60/61 (1990) 253–260; Wang, Rev. Mat. Iberoam. 11 (1995); Qin–Zhan, arXiv:2608.01683; Gallegos, arXiv:2201.12307; Zhu–Zhuge, arXiv:2303.02046.

*Searched (21–22 December 2026).* arXiv: abs "unique continuation" with boundary and $C^1$ (8 records), with boundary and Lipschitz (21), "infinite order" with boundary and harmonic (2), "doubling index" with boundary (13), "strong unique continuation" with boundary and counterexample (0); two web searches (failure of strong unique continuation at a boundary point of a $C^1$ or Lipschitz domain; unbounded boundary doubling index). The known negative results concern other questions: harmonic functions whose Cauchy data vanish on a boundary set of positive measure without vanishing on an open piece of the boundary (Bourgain–Wolff, Wang, Qin–Zhan), and large singular sets in non-Dini domains (Kenig–Zhao, "Examples of non-Dini domains with large singular sets").

*Verdict.* Theorems 1, 2 and Corollary 3: **NEW AS FAR AS WE CAN TELL.** *Credit for the method:* the idea of passing between modes of increasing frequency by using two families of modes that react differently to the coefficients goes back to A. Pliś (1963) and K. Miller (1974), for operators with Hölder continuous coefficients; the sweep note of this project (lead 7) proposed to look for a boundary version. The realization by circular cones, zonal and sectoral modes, and exact cancellation of lower modes by Hadamard's formula and Brouwer's theorem is new as far as we can tell.

## 10. Steps an auditor should attack hardest

1. Step 4 of Lemma 3 (Green's identity with the singular dual function, Hadamard's formula) and the linear independence in Step 1.
2. Step 3 of Lemma 3: uniformity of all constants in $\gamma\in\Gamma$, and the treatment of the change of the cone (the map $\mathsf S_\kappa$ is only Lipschitz on the axis; only $\|DT_q-I\|_\infty$ is used).
3. Step 6 and (3.4): the change of $h$ relative to $h$ on *all* balls $B_r$, $r\ge\frac s4$, also for $r>r_0$, where the domain is not a cone.
4. Lemma 5, Phase 2: after the creation step $h$ is already $X'$-dominated, although its $X'$-coefficient is tiny; all that matters is that every label with exponent $\le\nu_{X'}(\gamma_*)$ in the cone $K_{\gamma_*}$ has coefficient $0$.
5. Lemma 2 (order of the exponents), in particular (iii).
6. §5: the index bookkeeping in (5.2) and the final estimate for $N_h(0,r)$ at *all* small $r$.

The weakest step, in the sense of having the most moving parts, is Lemma 3. No deep theorem is quoted anywhere.

## 11. Proposed sheet text (LaTeX)

```latex
claimed, audit pending --- negative answer in every dimension $d\ge3$.

\begin{quote}
\textbf{Answer: no for every $d\ge3$, already for $C^1$ domains.} For $f:\R^{d-1}\to\R$ Lipschitz, $f(0)=0$, let $\Omega_f=\{|y|<1,\ y_d>f(y')\}$ and
$S_f=\{|y|<1,\ y_d=f(y')\}$. \emph{Theorem.} Let $d\ge3$ and $\varepsilon>0$. There are $f\in C^1(\R^{d-1})$ with $f(0)=0$, $\nabla f(0)=0$, $|\nabla f|\le\varepsilon$ (for
$d=3$ also $f\in C^\infty(\R^2\setminus\{0\})$), and a harmonic function $h\not\equiv0$ in $\Omega_f$, continuous on $\overline{\Omega_f}$, with $h=0$ on $S_f$, such that
$N_h(0,r)\to\infty$ as $r\to0$. Moreover $h$ vanishes to infinite order at $0$, so strong unique continuation at boundary points fails for $C^1$ domains. For $d=2$ the
answer is yes, see (2). So the Question is settled in all dimensions.

\emph{Proof in brief.} Let $d=3$ and let $K_\gamma$ be the circular cone of half-angle $\gamma$. Its homogeneous solutions $r^{\nu}\Phi$ with zero boundary values
form two families that react differently to a change of $\gamma$ near $\frac\pi2$: zonal ones, $\nu\approx\pi j/\gamma$, and sectoral ones, $\nu\approx m/\sin\gamma$ for $\gamma<\frac\pi2$ and
$\nu>m$ always. In the half-space let $X$ be a mode of degree $N$ of one family and $X'$ the mode of degree $N+1$ of the other family. In the cone $K_{\pi/2\mp\delta}$, for every
$\delta>0$ and $N\ge N(\delta)$, their exponents are in the opposite order. Step lemma: if $\Omega$ coincides with $K_\gamma$ near $0$ and $h$ is dominated by one mode at the
small scale $s$, then a change of the boundary at the scale $s$, small in $C^1$, replaces $\gamma$ by a nearby $\gamma'$ and gives prescribed values to the coefficients of any
finite set of other modes at the vertex; the linearized problem is onto by Hadamard's formula and the linear independence of $r^{-\nu_Y}t_Y(\varphi)$, and Brouwer's theorem solves the
nonlinear one. Now go from $\frac\pi2$ to $\frac\pi2\mp\delta$ in many small steps, keeping $h$ equal to $X$ up to faster decaying modes; create a small multiple of $X'$, which then
dominates at smaller scales; and return to $\frac\pi2$, cancelling $X$ and all other modes of degree at most $N+1$. This raises the degree by one. The boundary data on
$|y|=1$ are never changed, and the relative changes of $h$ on $B_r$ are summable, so that in the limit $N_h(0,r)\to\infty$. Letting $\delta\to0$ with $N\to\infty$ makes the boundary
$C^1$. For $d>3$ take the product with $\R^{d-3}$.

\emph{Credit.} The scheme is a boundary version of the examples of Pli\'s and Miller for operators with H\"older continuous coefficients. New as far as we can tell.

\noindent\emph{Still open} (refinements): the sharp condition on the modulus of continuity of $\nabla f$; log-spiral vertices with large twist; log-periodic vertices.
\end{quote}
% new bibliography entries
\bibitem{Pl63} A.~Pli\'s, \emph{On non-uniqueness in Cauchy problem for an elliptic second order differential equation}, Bull.\ Acad.\ Polon.\ Sci.\ S\'er.\ Sci.\ Math.\ Astronom.\ Phys.\ \textbf{11} (1963), 95--100.
\bibitem{Mi74} K.~Miller, \emph{Nonunique continuation for uniformly parabolic and elliptic equations in self-adjoint divergence form with H\"older continuous coefficients}, Arch.\ Rational Mech.\ Anal.\ \textbf{54} (1974), 105--117.
\bibitem{KL25} D.~Kriventsov, Z.~Li, \emph{Asymptotic expansions for harmonic functions at conical boundary points}, Rev.\ Mat.\ Iberoam.\ \textbf{41} (2025), 837--866; arXiv:2307.10517.
\bibitem{Tol23} X.~Tolsa, \emph{Unique continuation at the boundary for harmonic functions in $C^1$ domains and Lipschitz domains with small constant}, Comm.\ Pure Appl.\ Math.\ \textbf{76} (2023), 305--336; arXiv:2004.10721.
```

## 12. References

- [LMNN] A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, Geom. Funct. Anal. 31 (2021), 1219–1244; arXiv:2104.09012.
- [AE] V. Adolfsson, L. Escauriaza, Comm. Pure Appl. Math. 50 (1997), 935–969. [KN] I. Kukavica, K. Nyström, Proc. Amer. Math. Soc. 126 (1998), 441–446.
- [KL] D. Kriventsov, Z. Li, Rev. Mat. Iberoam. 41 (2025), 837–866; arXiv:2307.10517.
- [Tol] X. Tolsa, Comm. Pure Appl. Math. 76 (2023), 305–336; arXiv:2004.10721.
- [Pl] A. Pliś, Bull. Acad. Polon. Sci. Sér. Sci. Math. Astronom. Phys. 11 (1963), 95–100. [Mi] K. Miller, Arch. Rational Mech. Anal. 54 (1974), 105–117.
- [GT] D. Gilbarg, N. S. Trudinger, *Elliptic partial differential equations of second order*, Springer (standard facts only).

---

## Errata after the audit

*Added on 22 December 2026, 02:04 PT. The version that was audited and is quoted in the reports has the md5 a2762fb7e256bba8d4102bc55e63f142; nothing above this line was changed.*

The hostile audit (`audit_hostile_A.md`, 01:40 PT) and the blind reconstruction of level 1 (`blind_reconstruction_A.md`, 01:54 PT) confirm all claims. No step of a proof changes. The status line at the top ("not yet audited") and the label in §11 ("claimed, audit pending") are superseded: the results are **verified**. F1–F8 are the numbers of the audit.

1. **F1 (§11, step lemma).** "gives prescribed values to the coefficients of any finite set of other modes" → "gives prescribed values, *small relative to the dominating mode*, to the coefficients of any finite set of other modes" (Lemma 3 needs $|\tau|\le\vartheta$).
2. **F2 (§11).** The homogeneous solutions *contain* the two families; they do not consist of them (there are also the labels with $m\ge1$ and $j\ge1$, and zonal and sectoral modes are special cases). The exponents of $X$ and $X'$ are in the opposite order in $K_{\pi/2-\delta}$ if $X$ is zonal, and in $K_{\pi/2+\delta}$ if $X$ is sectoral.
3. **F3 (§§8, 11, open points).** Add: for $d=2$, a bound for $S(h)$ by the doubling indices at the scales between $R/64$ and $R/16$. (For $d\ge3$ there is none, by Theorems 1 and 2.)
4. **F4 (§§8, 11).** The answer is also negative for quasiconvex Lipschitz domains, because this class (J. Zhu, J. Zhuge, Adv. Math. 502 (2026), 111150, Definition 1.1) contains all $C^1$ domains.
5. **F5 (§§9, 11).** Add the reference J. M. Gallegos, *Size of the zero set of solutions of elliptic PDEs near the boundary of Lipschitz domains with small Lipschitz constant*, Calc. Var. Partial Differential Equations 62 (2023), no. 4, 113; arXiv:2201.12307. Its section "Further questions" asks: "Can there exist points with vanishing order $\infty$ in $\Sigma$ in the Lipschitz case?" Theorems 1 and 2 answer: yes for every $d\ge3$, even in $C^1$ domains.
6. **F6 (§11, bibliography).** The entry `KL25` is already on the sheet. The entries `Pl63`, `Mi74`, `Tol23` have to be cited in the text.
7. **F7 (§7, item 4; not part of the proof).** The inequality is misprinted. Correct: $N_h(0,2^{-l})\le N_h(0,2^{-4})\prod_{i=5}^{l}(1+C\tau_i)$, where $\tau_i$ is the flatness of the boundary at the scale $2^{-i}$.
8. **F8.** The label "verified" was to be used only after both checks; this condition is now satisfied.

The remarks in `constructor_A2.md` were checked in the audit and are correct; items 1–4 there make the order of the constants in Lemma 3 and the notation in its Step 4 explicit.

**Remarks of the blind reconstruction (no corrections).** (a) It suggests to state $\lim_{r\to0}\int_{B_{3r/2}}h^2/\int_{B_r}h^2=\infty$ in Theorem 1, because its own proof of Theorem 2 needs a factor smaller than $2$. The computation in §6 above needs only the factor $2$; so Theorem 2 does follow from Theorem 1 as stated. The stronger statement is true: in §5 the quotient of the integrals over $B_{\lambda r}$ and $B_r$ tends to $\infty$ for every $\lambda>1$, by the same estimate. (b) In dimension $d\ge4$ the index tends to infinity at every point of $\{y_1=y_2=0\}\cap S_{\tilde f}$. (c) "$C^1$ domain" in Corollary 3 is meant locally, near the point $0$, since $\Omega_f$ has an edge on the unit sphere; see item 7 of `constructor_A2.md` for a bounded domain whose whole boundary is $C^1$.

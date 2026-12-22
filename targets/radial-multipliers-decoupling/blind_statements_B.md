Curated by Paata Ivanisvili

# Statements for a blind reconstruction (target radial-multipliers-decoupling, constructor B)

Statements only, no proofs and no hints about the method. Problems N157, N160, N159, N219. Prepared Monday 21 December 2026 (Pacific time).

**Allowed reading:** this file; the problem sheets; published literature and the preprints named below. **Forbidden:** `constructor_A.md`, `constructor_B.md`, `blind_statements_A.md`, `audit_*`, `sph_d3_notes.md`, `code_*` of this folder, and `catalog/recheck/second_check_N157_*`.

## Definitions

* $\hat f(\xi)=\int_{\mathbb R^d}f(x)e^{-2\pi i\langle x,\xi\rangle}dx$; $m(D)$ is the Fourier multiplier with symbol $m$, $T_m=m(D)$. $\sigma_r$ is surface measure on $\{|x|=r\}\subset\mathbb R^d$ with total mass $|S^{d-1}|r^{d-1}$. $\rho_\lambda(\xi,\tau)=(1-|\xi|^2/\tau^2)_+^\lambda$ on $\mathbb R^d\times\mathbb R$.
* $p_1=\frac{2(d+1)}{d+3}$, $q_1=p_1'=\frac{2(d+1)}{d-1}$, $p_c=\frac{2d}{d+1}$, $q_c=p_c'=\frac{2d}{d-1}$.
* **(LS)$_d$:** for $q=q_c$, every $\chi_0\in C_c^\infty(\mathbb R^d\setminus\{0\})$ and $\varepsilon>0$: $\|e^{2\pi it|D|}\chi_0(D)g\|_{L^q(\mathbb R^d\times[R,2R])}\le CR^{\frac1q+\varepsilon}\|g\|_{L^q(\mathbb R^d)}$ for all $R\ge1$.
* **(RS)$_d$:** for $q=q_c$, all $C_0\ge1$, $\varepsilon>0$: if $D\ge1$, $\Theta\subset S^{d-1}$ is maximal $D^{-1}$-separated and $f_\theta$ ($\theta\in\Theta$) are Schwartz functions on $\mathbb R^{d+1}$ with $\hat f_\theta$ supported in $\{C_0^{-1}\le|\xi|\le C_0,\ |\frac\xi{|\xi|}-\theta|\le\frac{C_0}D,\ |\rho-|\xi||\le\frac{C_0}{D^2}\}$, then $\|\sum_\theta f_\theta\|_q\le CD^\varepsilon\|(\sum_\theta|f_\theta|^2)^{1/2}\|_q$.
* **$\mathrm{Sph}(p,d)$** (Heo–Nazarov–Seeger): let $\psi_\circ\in C^\infty(\mathbb R^d)$ be radial, supported in $|x|\le(100d)^{-1}$, with $\hat\psi_\circ$ vanishing to order $100d$ at $0$ and $\hat\psi_\circ\ne0$ on $\frac18\le|\xi|\le8$; $\psi=\psi_\circ*\psi_\circ$. There is $C$ such that for all $h$
$$\Big\|\int_{\mathbb R^d}\int_1^\infty h(y,r)\,\sigma_r*\psi(\cdot-y)\,dr\,dy\Big\|_{L^p(\mathbb R^d)}\le C\Big(\int_{\mathbb R^d}\int_1^\infty|h(y,r)|^pr^{d-1}dr\,dy\Big)^{1/p}.$$

**Convention.** $p_\sharp$ is either $p_1$ (no hypothesis) or $p_c$ (assuming (LS)$_d$ and (RS)$_d$). Each of Theorems 1–5 is claimed in both versions.

## Level 1: the claims

**Theorem 1.** Let $d\ge3$, $1<p<p_\sharp$, $0<a<b$. There is $C=C(d,p,a,b)$ such that $\|K*f\|_p\le C\|K\|_p\|f\|_p$ for all $f\in L^p(\mathbb R^d)$ and all radial $K\in L^p(\mathbb R^d)$ with $\mathrm{supp}\,\hat K\subset\{a\le|\xi|\le b\}$.

**Theorem 2.** Let $d\ge3$, $1<p<p_\sharp$, $\eta\ne0$ a Schwartz function. For every bounded radial $m$, $\|T_m\|_{L^p\to L^p}\asymp\sup_{t>0}t^{d/p}\|T_m[\eta(t\,\cdot)]\|_p$, with constants depending only on $d,p,\eta$.

**Theorem 3.** $\mathrm{Sph}(p,d)$ holds for $d\ge4$, $1\le p<p_\sharp$.

**Theorem 4.** Let $d\ge4$, $1<p<p_\sharp$, $\lambda=d(\frac1p-\frac12)-\frac12$. Then $\rho_\lambda(D)$ maps $L^p(\mathbb R^{d+1})$ to $L^{p,\infty}(\mathbb R^{d+1})$.

**Theorem 5.** Let $d\ge4$, $p_\sharp'<q<\infty$, $\alpha=\frac{d-1}2-\frac dq$. Then $\int_1^2\|e^{it\sqrt{-\Delta}}f\|_{L^q(\mathbb R^d)}^qdt\le C\|(I-\Delta)^{\alpha/2}f\|_{L^q(\mathbb R^d)}^q$.

**Theorem 6.** Let $d\ge2$ and assume (LS)$_d$. If $1<p<p_c$ and $\lambda>d(\frac1p-\frac12)-\frac12$, then $\rho_\lambda(D)$ is bounded on $L^p(\mathbb R^{d+1})$.

**Allowed black boxes.** J. Bourgain, C. Demeter, Ann. of Math. 182 (2015), 351–389, Theorem 1.2 ($\ell^2$ decoupling for the truncated cone in $\mathbb R^n$, $2\le p\le\frac{2n}{n-2}$). Y. Heo, F. Nazarov, A. Seeger, J. Geom. Anal. 21 (2011), 96–117, Corollary 1.3 (only for Theorem 4). Standard facts: Bessel asymptotics, Hardy–Littlewood, Fefferman–Stein and Littlewood–Paley theorems, Khinchin's inequality, sampling of band-limited functions, Mikhlin's theorem.

## Level 2: statements of the main steps (to be given only if level 1 fails)

Notation: $s=\frac{d-1}2$; parameters $P=(y,r)\in\mathbb R^d\times\mathbb R$; separated = mutual distances $\ge1$; $\pi_\omega(P)=r+\langle y,\omega\rangle$ for $\omega\in S^{d-1}$; $L_{D,\theta}(y,r)=(r+\langle y,\theta\rangle,\frac{y-\langle y,\theta\rangle\theta}D,\frac{\langle y,\theta\rangle}{D^2})$; $\{\lambda_{D,\theta}\}_{\theta\in\Theta_D}$ a smooth partition of unity on $S^{d-1}$ into caps of radius $2/D$ about a maximal $D^{-1}$-separated set. A *mask at scale $D$* (with constant $c_1$) is $m(P,\omega)=\sum_\theta\lambda_{D,\theta}(\omega)b_\theta(L_{D,\theta}P)$, where $|b_\theta|\le1$ and $b_\theta$ is a constant plus a Schwartz function on $\mathbb R^{d+1}$ with Fourier support in $\{|\cdot|\le c_1\}$. A *profile* is a Schwartz function $\phi$ on $\mathbb R$ with $\hat\phi\in C_c^\infty(\mathbb R\setminus0)$. $F_P=\check\chi*\sigma_r(\cdot-y)$ for a fixed radial $\chi\in C_c^\infty(\mathbb R^d\setminus0)$.

**S1 (masked flat estimate).** Let $q=q_1$ (or $q=q_c$ under (LS)$_d$, (RS)$_d$). For every profile $\phi$ and $k\in\mathbb N$ there is $c_1>0$ such that for $\varepsilon>0$, $0\le j\le k$, $10\le D_1\le\dots\le D_j$, masks $m_i$ at scales $D_i$, $Z\ge\max(2,D_j^2)$ and every separated finite $\mathcal P_0$ in a cube of side $Z$
$$\Big\|\sum_{P\in\mathcal P_0}a_P\prod_{i\le j}m_i(P,\omega)\phi(t-\pi_\omega P)\Big\|_{L^{q'}(S^{d-1}\times\mathbb R)}\le C_\varepsilon Z^\varepsilon\Big(\sum|a_P|^{q'}\Big)^{1/q'}.$$

**S2 (iteration, $d\ge3$).** Let $q>2$ satisfy S1, $\varsigma=\frac1{q-2}$, $k\in\mathbb N$, $\delta>0$. For dyadic $U\ge2$ and $1\le E\le U$ there are scales $D_i,X_i$ ($1\le i\le k$), $Z_k$, all powers of $U$ up to constants, with exponents independent of $U,E$, and with $X_i$ as large a power of $UD_i$ as desired, such that every separated set $\mathcal P_0$ of $N$ parameters with coefficients $|a_P|\le1$ admits masks $m_i\in[0,1]$ at scales $D_i$ with, for $\mathbf b_i=m_1\cdots m_i$,
$$\sum_{\ell(Q)=Z_k}\Big\|\sum_{P\in Q}a_P\mathbf b_k\phi(t-\pi_\omega P)\Big\|_{L^1}\le CU^\delta E^{-\varsigma(1-(2/q)^k)}N,\qquad\sum_{\ell(Q)=X_i}\Big\|\sum_{P\in Q}a_P(\mathbf b_{i-1}-\mathbf b_i)\phi(t-\pi_\omega P)\Big\|_{L^2}^2\le CU^\delta EN .$$

**S3 (scalar products, $d\ge3$).** For $K_{P,\mathbf a}(x)=\mathbf a(\frac{x-y}{|x-y|})\phi(|x-y|-r)$, $r,r'\ge1$, $D_0=|y-y'|$: $|\langle K_{P,\mathbf a},K_{P',\mathbf a'}\rangle|\le C\|\mathbf a\|_{C^J}\|\mathbf a'\|_{C^J}\frac{(rr')^s}{(1+D_0+|r-r'|)^s}(1+\min\{|D_0-(r+r')|,|D_0-|r-r'||\})^{-N}$, $J=J(d,N)$.

**S4 (level sets).** Let $q$ satisfy S1 and the corresponding estimate for one dyadic shell of radii, $p_\sharp=q'$. Let $\mathcal P$ be a finite separated set of parameters with $r\ge1$ – if $d=3$, a product $Y\times\mathcal R$ – and $\mathsf b>0$ a function on $\mathcal P$ – if $d=3$, a product $g(y)h(r)$. For $i\in\mathbb Z$ and dyadic $L$ let $E^i_L=\{L\le r<2L,2^i\le\mathsf b<2^{i+1}\}$, and for $P\in E^i_L$ let $\mathrm{dens}(P)=\sup\#(\mathcal B\cap\bigcup_{|i'-i|\le3}E_L^{i'})/\mathrm{rad}(\mathcal B)$ over balls $\mathcal B\ni P$ of $\mathbb R^{d+1}$ with $1\le\mathrm{rad}(\mathcal B)\le L$. If $1<p<p_\sharp$, there are $\kappa>0$, $C$ such that $|c_P|\le\mathsf b(P)$ and $\mathrm{dens}\ge u_0\ge1$ on $\mathcal P$ imply
$$\Big\|\sum_{P\in\mathcal P}c_PF_P\Big\|_{L^p(\mathbb R^d)}\le Cu_0^{-\kappa}\Big(\sum_{P=(y,r)}\mathsf b(P)^pr^{d-1}\Big)^{1/p}.$$

**S5 (large radii).** Let $1<p<p_\sharp$ and let $\psi$ be a radial Schwartz function whose Fourier transform vanishes to order $10d$ at $0$. There is $\varepsilon>0$ such that for $\ell\ge0$ and all $h$ – if $d=3$, $h(y,r)=g(y)\kappa(r)$ –
$$\Big\|\int_{\mathbb R^d}\int_{2^\ell}^\infty h(y,r)\psi*\sigma_r(\cdot-y)drdy\Big\|_p\le C2^{-\varepsilon\ell}\Big(\int_{2^\ell}^\infty\sum_{W}|W|\sup_{y\in W}|h(y,r)|^pr^{d-1}dr\Big)^{1/p},$$
the sum over the dyadic cubes $W$ of side $2^\ell$.

**S6 ($d=3$, incidences).** In the situation of S4 with $d=3$ let $\mathcal S_L=\{P\in E_L^i:u\le\mathrm{dens}(P)<2u\}$, $M_L=L^2\sum_{i'\ge i-3}2^{(i'-i)/10}\#E_L^{i'}$, $K_1(P,P')=\frac{rr'}{1+D_0}\sum_{\pm,\pm}(1+|r\pm r'\pm D_0|)^{-20}$. There are absolute $c>0$, $C$ such that $\sum_{P,P'\in\mathcal S_L,|P-P'|\ge V}K_1(P,P')\le Cu^CV^{-c}M_L$ for $1\le V\le L$, and the dyadic scales $\ge Cu^C$ can be divided into $C$ classes such that in each class $\sum K_1(P,P')\le Ct_0^{-c}\sum_LM_L$, where the first sum is over $P\in\mathcal S_L$, $P'\in\mathcal S_t$ with $t_0\le t\le L/100$ in the class, and $t_0$ is the smallest scale used.

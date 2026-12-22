Curated by Paata Ivanisvili

# The boundary singular set of a harmonic function in a $C^1$ domain has Minkowski dimension at most $d-2$

- **Problem.** N099 (catalog P132-Q1), follow-up question: how large is the set of boundary points where the doubling index is infinite? The same argument answers the first of the "Further questions" of J. M. Gallegos [G]: *"Is it true that $\dim_{\overline{\mathcal M}}\mathcal S'_\Sigma(u)\cap K$ is at most $d-2$ for any compact $K\subset\Sigma$ ($\epsilon_1\equiv1$)? What about the (slightly) easier case where $\Omega$ is a $C^1$ domain?"* Known before: $d-1-\epsilon_1(d)$ with a small $\epsilon_1(d)>0$ [G].
- **Time (PT).** Tuesday 22 December 2026, 01:10–02:20.
- **STATUS: PROVED (constructor's proof, not yet audited).** For $C^1$ domains the answer is **yes**: dimension $\le d-2$, which is sharp. For Lipschitz domains with constant $\tau$ the dimension is $\le d-2+\varepsilon(d,\tau)$ with $\varepsilon(d,\tau)\to0$ as $\tau\to0$.
- **Not claimed.** The bound $d-2$ for Lipschitz domains with a fixed small constant; finiteness of the $(d-2)$-measure (false in general for $C^1$ domains [KZ2]); rectifiability; variable coefficients; constants.

## Claims

> **Setting.** $d\ge2$, $B_r=B(0,r)$, $y=(y',y_d)$. $\Omega\subset\mathbb R^d$ is a domain with $\Omega\cap B_1=\{y\in B_1:y_d>f(y')\}$, $f:\{|y'|<1\}\to\mathbb R$ Lipschitz, $f(0)=0$; $h\in C(\overline\Omega)$, $h\not\equiv0$, is harmonic in $\Omega$ and $h=0$ on $\partial\Omega\cap B_1$. $H_h(x,r)=\int_{B(x,r)\cap\Omega}h^2$, $N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)}$. Let
> $$\mathcal S(h)=\{p\in\partial\Omega\cap B_{1/4}:\ h\text{ has a zero in }\Omega\cap B(p,r)\text{ for every }r>0\}$$
> (the set $\mathcal S'_\Sigma$ of [G]: the points near which $h$ changes sign). $\overline{\dim}_M$ is the upper Minkowski dimension.
>
> **Theorem 1.** If $f\in C^1$, with $\nabla f$ uniformly continuous, then $\overline{\dim}_M\,\mathcal S(h)\le d-2$.
>
> **Theorem 2.** For every $\varepsilon>0$ there is $\tau_*=\tau_*(d,\varepsilon)>0$ such that $\operatorname{Lip}f\le\tau_*$ implies $\overline{\dim}_M\,\mathcal S(h)\le d-2+\varepsilon$.
>
> **Corollary 3.** Let $f$ be as in Theorem 1 and let $\mathcal B(h)$ be the set of $p\in\partial\Omega\cap B_{1/4}$ with $N_h(p,r)\to\infty$ as $r\to0$. Then $\mathcal B(h)\subset\mathcal S(h)$, so $\overline{\dim}_M\,\mathcal B(h)\le d-2$.
>
> **Proposition 4 (points with the same index are in convex position, approximately).** Let $\lambda_0=(d+3)\log2$ and $c\in(0,1]$. There are $R=2^J\ge16$, $\eta\in(0,\frac14)$ and $\tau_0>0$, depending only on $d$ and $c$, with the following property. Let $D$ be $\tau_0$-flat in $B(p,64R)$ (see §1), $u\in C(\overline D)$, $u\not\equiv0$, harmonic in $D$, $u=0$ on $\partial D\cap B(p,64R)$, $N\ge\lambda_0$ and
> $$E\subset\{w\in\partial D\cap B(p,1):\ N_u(w,1)\ge(1-\eta)N,\ N_u(w,R)\le(1+\eta)N\}.$$
> Then for every $q\in E$ there is a unit vector $\xi\in\mathbb R^{d-1}$ with $\xi\cdot(w'-q')\le c$ for all $w\in E$ (coordinates of the frame of flatness).

Sharpness of Theorem 1: $h=y_1y_d$ in a half-space, $\mathcal S(h)=\{y_1=y_d=0\}\cap B_{1/4}$. The set $\mathcal B(h)$ can be nonempty for $d\ge3$ and can have dimension $d-3$ (`targets/lipschitz-cone-nodal-count/`).

## Claim ledger

| # | claim | tag |
|---|---|---|
| L1.1–L1.3 | flatness, log-convexity, one-scale growth bound | [proved] App. A (copied from `targets/boundary-doubling-modulus/`), from the cited theorem of Kukavica–Nyström |
| L1.4 | nearly constant index gives a nearly pure power | [proved] §1 |
| L2.1, L2.2 | index $\le(d+3)\log2$ at one scale implies one sign nearby | [proved] §2 (known in substance) |
| L3.1 | Carleman inequality | [proved] §3 (standard) |
| P4.1 | Proposition 4 for large $N$ | [proved] §4, main new step |
| P4 | Proposition 4 for all $N\ge\lambda_0$ | [proved] §5 |
| T1, T2, C3 | dimension bounds | [proved] §6 |

## 0. Idea

Suppose that the doubling index of $u$ at every point $w$ of a set $E\subset\partial D$ of diameter $\le2$ is almost equal to the same large number $N=2n\log2$ for all radii between $1$ and $R\gg1$. Comparing at the scale $R$ we get, after normalization, $|u(x)|\le|x-w|^ne^{o(n)}$ for every $w\in E$, and for $q\in E$ and every radius $\rho$ there is a point $x_*$ with $|x_*-q|=\rho$ and $|u(x_*)|\ge\rho^ne^{-o(n)}$. So $q$ is almost the point of $E$ nearest to $x_*$. If $q$ lies well inside the convex hull of $E$ in $\mathbb R^{d-1}$, this forces $x_*$ to be almost vertically above $q$, hence far from the boundary, and
$$|u(x)|\le e^{o(n)}\bigl(|x|^2-(2c|x'|-5)_+\bigr)^{n/2}$$
(with $q=0$) near $x_*$. This says that $u$, which grows like $|x|^n$ in the vertical direction, is concentrated near the vertical axis in *all* horizontal directions. For a harmonic function this is impossible: if $u\approx\operatorname{Re}e^{n(\phi+i\psi)}$, then $|\nabla\psi|=|\nabla\phi|$, $\nabla\psi\perp\nabla\phi$, and the amplitude must satisfy $\phi''(\xi,\xi)+\phi''(\nu,\nu)\ge0$ in the direction $\xi$ of $\nabla\psi$ ($\nu=\nabla\phi/|\nabla\phi|$). The rigorous form is a Carleman inequality in the interior; no estimate near the rough boundary is needed. So the points with the same index lie near the boundary of a convex set in $\mathbb R^{d-1}$, i.e. on a set of dimension $d-2$. Finally, at all scales except a proportion that tends to $0$, the index of a point of $\mathcal S(h)$ is almost constant over a long range of scales, because the index is almost monotone and bounded below. Counting gives the theorem.

---

## 1. Preliminaries

A domain $D$ is *$\tau$-flat in $B(p,s)$*, $p\in\partial D$, if in some orthonormal frame centred at $p$ we have $D\cap B(p,s)=\{y\in B(p,s):y_d>g(y')\}$ with $g:\{|y'|<s\}\to\mathbb R$, $g(0)=0$, $\operatorname{Lip}g\le\tau$. If $D$ is $\tau$-flat in $B(p,s)$ and $w\in\partial D\cap B(p,s)$, then $D$ is $\tau$-flat in $B(w,s-|w-p|)$, in the same frame moved to $w$. We say that $u$ is *admissible* in $B(p,s)$ if $D$ is a domain, $u\in C(\overline D)$, $u\not\equiv0$, $u$ is harmonic in $D$, and $u=0$ on $\partial D\cap B(p,s)$; $u$ is extended by $0$ to $B(p,s)\setminus D$. Then $u^2$ is subharmonic in $B(p,s)$, so
$$u(x)^2\le\frac{C_d}{t^d}\int_{B(x,t)\cap D}u^2\qquad(B(x,t)\subset B(p,s)).\tag{1.1}$$
Also $H_u(x,r)>0$ for $x\in\overline D$, since $D$ is connected.

**Lemma 1.1.** Let $\Omega$ be as in the setting. (a) If $\operatorname{Lip}f\le\tau$, then $\Omega$ is $\tau$-flat in $B(p,\frac34)$ for $p\in\partial\Omega\cap B_{1/4}$. (b) If $f\in C^1$, $|\nabla f|\le L$ and $\nabla f$ has the modulus of continuity $\omega$, $\omega(0+)=0$, then $\Omega$ is $2\omega(2s)$-flat in $B(p,s)$ for $p\in\partial\Omega\cap B_{1/4}$, if $s\le\frac14$ and $\omega(2s)\le\frac1{4(1+L)}$.

**Lemma 1.2.** Let $0<\tau\le\frac1{64}$, $R_1>0$, let $D$ be $\tau$-flat in $B(p,4R_1)$ and $u$ admissible in $B(p,4R_1)$. Put $x_1=p+4\tau R_1e_d$ (in the frame of the flatness). Then $G(t)=\log H_u(x_1,e^t)$ is convex on $(-\infty,\log R_1)$.

**Lemma 1.3.** Let $D$ be $\tau$-flat in $B(p,64\rho)$, $\tau\le\frac1{128}$, $u$ admissible in $B(p,64\rho)$. Then $N_u(p,\rho)\le(1+C_1\tau)N_u(p,2\rho)$ with $C_1=224$.

Proofs: Appendix A. The next lemma is the form in which the convexity will be used.

**Lemma 1.4.** Let $R\ge16$, $a:=16R\tau\le\frac18$, $\tau\le\frac1{64}$, let $D$ be $\tau$-flat in $B(p,64R)$, $u$ admissible in $B(p,64R)$, $w\in\partial D\cap B(p,1)$ and $x_w=w+ae_d$. Let $N>0$, $0<\eta\le\frac14$ and
$$N_u(w,1)\ge(1-\eta)N,\qquad N_u(w,R)\le(1+\eta)N .\tag{1.2}$$
Put $n=\frac N{2\log2}$ and $\varepsilon_1=2\eta+10a$. Then for $3\le s_1\le s_2\le R$
$$\Bigl|\log\frac{H_u(x_w,s_2)}{H_u(x_w,s_1)}-2n\log\frac{s_2}{s_1}\Bigr|\le2n\varepsilon_1\log\frac{s_2}{s_1}.\tag{1.3}$$

*Proof.* Lemma 1.2 with $R_1=4R$ at the point $w$: $G=G_w$ is convex on $(-\infty,\log4R)$, and $B(x_w,r-a)\subset B(w,r)\subset B(x_w,r+a)$. So
$$G(\log(2+a))-G(\log(1-a))\ge N_u(w,1)\ge(1-\eta)N,\qquad G(\log(2R-a))-G(\log(R+a))\le N_u(w,R)\le(1+\eta)N .$$
The first interval has length $\le\log2+3a$, the second has length $\ge\log2-2a$. So the mean slope of $G$ is $\ge\frac{(1-\eta)N}{\log2+3a}\ge2n(1-\eta)(1-5a)\ge2n(1-\varepsilon_1)$ on the first interval and $\le\frac{(1+\eta)N}{\log2-2a}\le2n(1+\eta)(1+5a)\le2n(1+\varepsilon_1)$ on the second. By convexity all one-sided derivatives of $G$ on $[\log(2+a),\log(R+a)]$ lie between these two numbers. $\square$

## 2. Small index implies one sign

**Lemma 2.1.** There is $\delta\in(0,\frac18)$, depending only on $d$, such that the following holds. Let $D\cap B_1=\{y\in B_1:y_d>g(y')\}$, $g(0)=0$, $\operatorname{Lip}g\le\frac1{10}$, $z(y)=y_d-g(y')$. Let $w\in C(\overline{D\cap B_1})$ be harmonic in $D\cap B_1$, $w=0$ on $\partial D\cap B_1$, $w\ge-\delta$ in $D\cap B_1$ and $w\ge1$ on $\{y\in D\cap B_1:z(y)\ge\delta\}$. Then $w>0$ in $D\cap B_{1/3}$.

*Proof.* *One step.* We show that there is $\kappa=\kappa(d)\in(0,1)$ such that for every $q\in\partial D\cap B_{1/2}$
$$w\ge-\kappa\delta\ \text{ in }D\cap B(q,\tfrac18),\qquad w\ge\kappa\ \text{ on }\{y\in D\cap B(q,\tfrac18):z(y)\ge\tfrac\delta8\}.\tag{2.1}$$
Let $V=\{y\in D\cap B(q,\frac14):0<z(y)<\delta\}$, let $y\in V\cap B(q,\frac18)$, let $X$ be Brownian motion started at $y$ and $T$ its exit time from $V$. Put $P_1=\mathbf P(z(X_T)=\delta)$, $P_2=\mathbf P(|X_T-q|=\frac14,z(X_T)<\delta)$. Then $w(y)=\mathbf E\,w(X_T)\ge P_1-\delta P_2$. *Upper bound for $P_2$.* For $x\in V$ the ball $B(x-2\delta e_d,\frac\delta2)$ lies in $\{z<0\}$. So Brownian motion started at $x$ leaves $V$ before it leaves $B(x,4\delta)$ with probability at least $c_0(d)>0$. To reach $\partial B(q,\frac14)$ from $y$ it has to leave at least $\frac1{32\delta}-1$ such balls successively. Hence $P_2\le(1-c_0)^{\frac1{32\delta}-1}$. *Lower bound for $P_1$.* Let $z(y)\ge\frac\delta8$. The tube $\{x:|x'-y'|<\frac\delta{20},\,-\frac\delta{20}<x_d-y_d<\delta\}$ lies in $\{z>0\}\cap B(q,\frac14)$, and $z>\delta-\frac\delta{200}+\frac\delta8>\delta$ on its top. So $P_1\ge c_1(d)>0$, the probability of leaving the tube through the top. Let $\kappa=\frac{c_1}2$ and choose $\delta$ so small that $(1-c_0)^{\frac1{32\delta}-1}\le\frac{c_1}2$. This proves (2.1) for $y\in V$; if $z(y)\ge\delta$, then $w(y)\ge1$.

*Iteration.* By (2.1) the function $\kappa^{-1}w(q+\frac y8)$ satisfies the hypotheses in the domain $8(D-q)$. Applying (2.1) at $0$ again and again, we get $w\ge\kappa^j$ on $\{y\in D\cap B(q,8^{-j}):z(y)\ge8^{-j}\delta\}$ for all $j\ge0$. For $0<t<1$ choose $j$ with $8^{-j}\delta\le t<8^{-j}$; so $w(q+te_d)>0$. Every $y\in D\cap B_{1/3}$ has the form $q+te_d$ with $q=(y',g(y'))\in B_{1/2}$ and $0<t<1$. $\square$

**Lemma 2.2.** There are $\theta\in(0,1)$ and $\tau_1>0$, depending only on $d$, such that: if $D$ is $\tau_1$-flat in $B(p,2r)$, $u$ is admissible in $B(p,2r)$ and $N_u(p,r)\le\lambda_0=(d+3)\log2$, then $u$ has no zero in $D\cap B(p,\theta r)$.

*Proof.* Let $p=0$, $r=1$. If the lemma is false, there are $D_i$, $\tau_i$-flat in $B_2$, $\tau_i\to0$, $\theta_i\to0$, and admissible $u_i$ with $H_{u_i}(0,1)=1$, $H_{u_i}(0,2)\le e^{\lambda_0}$ and a zero in $D_i\cap B_{\theta_i}$. We rotate so that the frames of flatness are the standard one. By (1.1) $u_i$ is bounded on compact subsets of $B_2$, uniformly in $i$, and by the uniform exterior cone condition and interior estimates the $u_i$ are equicontinuous there. So for a subsequence $u_i\to v$ uniformly on compact subsets of $B_2$, $v$ is harmonic in $B_2\cap\{y_d>0\}$ and $v=0$ in $B_2\cap\{y_d\le0\}$; $H_v(0,1)=1$ and $H_v(0,2)\le e^{\lambda_0}$ by Fatou's lemma. The odd extension of $v|_{\{y_d\ge0\}}$ is harmonic in $B_2$; let $\sum_{j\ge1}P_j$ be its expansion in homogeneous harmonic polynomials. They are orthogonal on half-spheres (all are odd in $y_d$), so $H_v(0,s)=\sum_jb_js^{2j+d}$ with $b_j\ge0$. If $P_1=0$, then $H_v(0,2)\ge2^{4+d}H_v(0,1)>e^{\lambda_0}$, a contradiction. So $P_1=\alpha y_d$ with $\alpha\ne0$, say $\alpha>0$. As $v/y_d$ is continuous up to $y_d=0$ with value $\alpha$ at $0$, there is $\theta_0\in(0,1)$ with $v\ge\frac12\alpha y_d$ in $B_{\theta_0}\cap\{y_d>0\}$. Let $\delta$ be as in Lemma 2.1 and $w_i(y)=\frac4{\alpha\theta_0\delta}u_i(\theta_0y)$. For large $i$ the function $w_i$ satisfies the hypotheses of Lemma 2.1 in $\theta_0^{-1}D_i$: on $\{z\ge\delta\}$ we have $y_d\ge\delta-\tau_i\ge\frac34\delta$, so $w_i\ge\frac32-o(1)\ge1$, and $w_i\ge-o(1)\ge-\delta$ everywhere in $B_1$ (use a slightly smaller $\theta_0$ to have uniform convergence on the closed ball). So $u_i>0$ in $D_i\cap B_{\theta_0/3}$, which contradicts the zero in $B_{\theta_i}$. $\square$

## 3. A Carleman inequality

**Lemma 3.1.** Let $U\subset\mathbb R^d$ be bounded and open and $\phi\in C^4(\overline U)$ real, with $\|\phi\|_{C^4}\le M_0$ and $|\nabla\phi|\ge m_0>0$. Let $\beta>0$ and suppose that at every point of $U$, with $\nu=\nabla\phi/|\nabla\phi|$,
$$\phi''(\nu,\nu)+\phi''(\xi,\xi)\le-2\beta\qquad\text{for all unit vectors }\xi\perp\nu.\tag{3.1}$$
Then there are $n_1$ and $c_2>0$ depending only on $d,M_0,m_0,\beta$ with
$$\int|\Delta w|^2e^{-2n\phi}\ge c_2n^3\int w^2e^{-2n\phi}\qquad\text{for all real }w\in C_c^\infty(U)\text{ and }n\ge n_1 .$$

*Proof.* Let $w=e^{n\phi}g$. Then $e^{-n\phi}\Delta w=Sg+Ag$ with $S=\Delta+n^2|\nabla\phi|^2$ (symmetric) and $A=2n\nabla\phi\cdot\nabla+n\Delta\phi$ (antisymmetric). So $\|Sg+Ag\|^2=\|Sg\|^2+\|Ag\|^2+\langle[S,A]g,g\rangle$ in $L^2$, and a direct computation gives
$$[S,A]g=n\bigl(4\,\partial_j(\phi_{jk}\partial_kg)+(\Delta^2\phi)g\bigr)-4n^3\phi''(\nabla\phi,\nabla\phi)g ,$$
$$\langle[S,A]g,g\rangle=-4n\int\phi''(\nabla g,\nabla g)+n\int(\Delta^2\phi)g^2-4n^3\int\phi''(\nu,\nu)|\nabla\phi|^2g^2 .$$
$C$ denotes constants depending on $d,M_0,m_0,\beta$. Let $b=2\beta+\phi''(\nu,\nu)\in C^2(\overline U)$ and $g_\nu=\nu\cdot\nabla g$. By (3.1) $\phi''(\zeta,\zeta)\le-b|\zeta|^2$ for $\zeta\perp\nu$, so $-\phi''(\nabla g,\nabla g)\ge b|\nabla g|^2-C|g_\nu||\nabla g|$. Integrating $bg\,Sg$ by parts, $\int b|\nabla g|^2=n^2\int b|\nabla\phi|^2g^2+\frac12\int(\Delta b)g^2-\int bg\,Sg$. Hence
$$\langle[S,A]g,g\rangle\ge8\beta n^3\int|\nabla\phi|^2g^2-4n\int bg\,Sg-Cn\|g\|^2-Cn\int|g_\nu||\nabla g| .$$
Here $4n|\int bg\,Sg|\le\frac14\|Sg\|^2+Cn^2\|g\|^2$. Since $2n|\nabla\phi|g_\nu=Ag-n(\Delta\phi)g$, we have $n|g_\nu|\le C(|Ag|+n|g|)$ and
$$Cn\int|g_\nu||\nabla g|\le\tfrac12\|Ag\|^2+C\|\nabla g\|^2+Cn^2\|g\|^2,\qquad C\|\nabla g\|^2=C\Bigl(n^2\int|\nabla\phi|^2g^2-\int g\,Sg\Bigr)\le\tfrac14\|Sg\|^2+Cn^2\|g\|^2 .$$
Altogether $\|Sg+Ag\|^2\ge8\beta m_0^2n^3\|g\|^2-Cn^2\|g\|^2\ge4\beta m_0^2n^3\|g\|^2$ for $n\ge n_1$. $\square$

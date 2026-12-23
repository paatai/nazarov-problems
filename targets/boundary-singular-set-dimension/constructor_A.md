Curated by Paata Ivanisvili

# In a $C^1$ domain the set of boundary points near which a harmonic function changes sign has Minkowski dimension at most $d-2$

- **Problem.** N099 (catalog P132-Q1), follow-up question: how large is the set of boundary points where the doubling index is infinite? The same argument answers the $C^1$ part, for the Laplace operator, of the first of the "Further questions" of J. M. Gallegos [G]: *"Is it true that $\dim_{\overline{\mathcal M}}\mathcal S'_\Sigma(u)\cap K$ is at most $d-2$ for any compact $K\subset\Sigma$ ($\epsilon_1\equiv1$)? What about the (slightly) easier case where $\Omega$ is a $C^1$ domain?"* Known before: $d-1-\epsilon_1(d)$ with a small $\epsilon_1(d)>0$ [G].
- **Time (PT).** Tuesday 22 December 2026, 01:10–01:30; last revision 01:50 after a line-by-line reading (no error in the proofs; title, credits and two sentences corrected).
- **STATUS: PROVED (constructor's proof, not yet audited).** For $C^1$ domains the answer is **yes**: dimension $\le d-2$, which is sharp. For Lipschitz domains with constant $\tau$ the dimension is $\le d-2+\varepsilon(d,\tau)$ with $\varepsilon(d,\tau)\to0$ as $\tau\to0$.
- **Not claimed.** Anything about the set $\{\partial_\nu h=0\}$, which is larger in $C^1$ domains and for which the bound $d-2$ fails even for positive $h$; the bound $d-2$ for Lipschitz domains with a fixed small constant; finiteness of $\mathcal H^{d-2}(\mathcal S(h))$ for $d\ge3$ (for $d=2$ the set is locally finite [G]); rectifiability; variable coefficients; constants.

## Claims

> **Setting.** $d\ge2$, $B_r=B(0,r)$, $y=(y',y_d)$. $\Omega\subset\mathbb R^d$ is a domain with $\Omega\cap B_1=\{y\in B_1:y_d>f(y')\}$, $f:\{|y'|<1\}\to\mathbb R$ Lipschitz, $f(0)=0$; $h\in C(\overline\Omega)$, $h\not\equiv0$, is harmonic in $\Omega$ and $h=0$ on $\partial\Omega\cap B_1$. $H_h(x,r)=\int_{B(x,r)\cap\Omega}h^2$, $N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)}$. Let
> $$\mathcal S(h)=\{p\in\partial\Omega\cap B_{1/4}:\ h\text{ has a zero in }\Omega\cap B(p,r)\text{ for every }r>0\}$$
> (the set $\mathcal S'_\Sigma$ of [G]: the points near which $h$ changes sign). $\overline{\dim}_M$ is the upper Minkowski dimension.
>
> **Theorem 1.** If $f\in C^1(\{|y'|<1\})$, then $\overline{\dim}_M\,\mathcal S(h)\le d-2$.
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

**Lemma 1.1.** Let $\Omega$ be as in the setting. (a) If $\operatorname{Lip}f\le\tau$, then $\Omega$ is $\tau$-flat in $B(p,\frac34)$ for $p\in\partial\Omega\cap B_{1/4}$. (b) If $f\in C^1$ and on $\{|y'|\le\frac34\}$ we have $|\nabla f|\le L$ and $\nabla f$ has the modulus of continuity $\omega$, $\omega(0+)=0$, then $\Omega$ is $2\omega(2s)$-flat in $B(p,s)$ for $p\in\partial\Omega\cap B_{1/4}$, if $s\le\frac14$ and $\omega(2s)\le\frac1{4(1+L)}$.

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
Let $V=\{y\in D\cap B(q,\frac14):0<z(y)<\delta\}$, let $y\in V\cap B(q,\frac18)$, let $X$ be Brownian motion started at $y$ and $T$ its exit time from $V$. Put $P_1=\mathbf P(z(X_T)=\delta)$, $P_2=\mathbf P(|X_T-q|=\frac14,z(X_T)<\delta)$. Then $w(y)=\mathbf E\,w(X_T)\ge P_1-\delta P_2$. *Upper bound for $P_2$.* For $x\in V$ the ball $B(x-2\delta e_d,\frac\delta2)$ lies in $\{z<0\}$. So Brownian motion started at $x$ leaves $V$ before it leaves $B(x,4\delta)$ with probability at least $c_0(d)>0$. To reach $\partial B(q,\frac14)$ from $y$ it has to leave at least $\frac1{32\delta}-1$ such balls successively. Hence $P_2\le(1-c_0)^{\frac1{32\delta}-1}$. *Lower bound for $P_1$.* Let $z(y)\ge\frac\delta8$. The tube $\{x:|x'-y'|<\frac\delta{20},\,-\frac\delta{20}<x_d-y_d<\delta\}$ lies in $\{z>0\}\cap B(q,\frac14)$, and $z>\delta-\frac\delta{200}+\frac\delta8>\delta$ on its top. So $P_1\ge c_1(d)>0$, the probability of leaving the tube through the top. Let $\kappa=\frac{c_1}2$ and choose $\delta\le\frac1{16}$ so small that $(1-c_0)^{\frac1{32\delta}-1}\le\frac{c_1}2$. This proves (2.1) for $y\in V$; if $z(y)\ge\delta$, then $w(y)\ge1$.

*Iteration.* By (2.1) the function $\kappa^{-1}w(q+\frac y8)$ satisfies the hypotheses in the domain $8(D-q)$. Applying (2.1) at $0$ again and again, we get $w\ge\kappa^j$ on $\{y\in D\cap B(q,8^{-j}):z(y)\ge8^{-j}\delta\}$ for all $j\ge1$. Every $y\in D\cap B_{1/3}$ has the form $q+te_d$ with $q=(y',g(y'))\in B_{1/2}$ and $t=z(y)>0$. If $t\ge\delta$, then $w(y)\ge1$ by hypothesis. If $t<\delta<\frac18$, choose $j\ge1$ with $8^{-j}\delta\le t<8^{-j}$; so $w(y)\ge\kappa^j>0$. $\square$

**Lemma 2.2.** There are $\theta\in(0,1)$ and $\tau_1>0$, depending only on $d$, such that: if $D$ is $\tau_1$-flat in $B(p,2r)$, $u$ is admissible in $B(p,2r)$ and $N_u(p,r)\le\lambda_0=(d+3)\log2$, then $u$ has no zero in $D\cap B(p,\theta r)$.

*Proof.* Let $p=0$, $r=1$. If the lemma is false, there are $D_i$, $\tau_i$-flat in $B_2$, $\tau_i\to0$, $\theta_i\to0$, and admissible $u_i$ with $H_{u_i}(0,1)=1$, $H_{u_i}(0,2)\le e^{\lambda_0}$ and a zero in $D_i\cap B_{\theta_i}$. We rotate so that the frames of flatness are the standard one. By (1.1) $u_i$ is bounded on compact subsets of $B_2$, uniformly in $i$, and by the uniform exterior cone condition and interior estimates the $u_i$ are equicontinuous there. So for a subsequence $u_i\to v$ uniformly on compact subsets of $B_2$, $v$ is harmonic in $B_2\cap\{y_d>0\}$ and $v=0$ in $B_2\cap\{y_d\le0\}$; $H_v(0,1)=1$ and $H_v(0,2)\le e^{\lambda_0}$ by Fatou's lemma. The odd extension of $v|_{\{y_d\ge0\}}$ is harmonic in $B_2$; let $\sum_{j\ge1}P_j$ be its expansion in homogeneous harmonic polynomials. They are orthogonal on half-spheres (all are odd in $y_d$), so $H_v(0,s)=\sum_jb_js^{2j+d}$ with $b_j\ge0$. If $P_1=0$, then $H_v(0,2)\ge2^{4+d}H_v(0,1)>e^{\lambda_0}$, a contradiction. So $P_1=\alpha y_d$ with $\alpha\ne0$, say $\alpha>0$. As $v/y_d$ is continuous up to $y_d=0$ with value $\alpha$ at $0$, there is $\theta_0\in(0,1)$ with $v\ge\frac12\alpha y_d$ in $B_{\theta_0}\cap\{y_d>0\}$. Let $\delta$ be as in Lemma 2.1 and $w_i(y)=\frac4{\alpha\theta_0\delta}u_i(\theta_0y)$. For large $i$ the function $w_i$ satisfies the hypotheses of Lemma 2.1 in $\theta_0^{-1}D_i$: on $\{z\ge\delta\}$ we have $y_d\ge\delta-\tau_i\ge\frac34\delta$, so $w_i\ge\frac32-o(1)\ge1$, and $w_i\ge-o(1)\ge-\delta$ everywhere in $B_1$. So $u_i>0$ in $D_i\cap B_{\theta_0/3}$, which contradicts the zero in $B_{\theta_i}$. $\square$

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

## 4. Proposition 4 for large index

**Proposition 4.1.** Let $c\in(0,1]$. There are $R=2^J\ge16$, $\eta\in(0,\frac14)$, $\tau_0>0$ and $N_0<\infty$, depending only on $d$ and $c$, such that the conclusion of Proposition 4 holds for $N\ge N_0$.

*Proof.* **4.0. Parameters.** Put
$$\kappa=\frac{c^2}{576},\qquad\kappa'=\frac\kappa8 .$$
Let $\rho\ge10$ be a large number depending on $c,d$; it has to satisfy
$$\rho\ge\frac{500}{c},\qquad\rho^2\ge\frac{2000}{\kappa'},\qquad\rho\ge\rho_1(c,d)\ \text{ (used in (4.8))}.\tag{4.1}$$
Then we fix, in this order: $\sigma_0=\frac1{(3d+8)\rho^2}$; $t=\frac{\sigma_0}5$; $R=2^J\ge8\rho$ with $\frac{16}R\le\frac{\sigma_0}{10}$; $\eta\in(0,\frac14)$ and $a_0\in(0,\frac18)$ with $2(2\eta+10a_0)\log R\le\frac{\sigma_0}{10}$ and $a_0\le\frac{\sigma_0}5$; $\tau_0=\frac{a_0}{16R}$. Finally $N_0$ is chosen large. $C_\rho$ denotes constants depending on $c,d$ (and so on $\rho,t,R$). Let $D,u,N,E$ be as in Proposition 4 with these parameters, $N\ge N_0$, $n=\frac N{2\log2}$, $a=16R\tau_0=a_0$ and $x_w=w+ae_d$ for $w\in E$.

Suppose that the conclusion fails for some $q\in E$. We move the origin to $q$, keeping the directions of the frame. So $q=0$, near the points considered $D$ is $\{y_d>g(y')\}$ with $g(0)=0$, $\operatorname{Lip}g\le\tau_0$, $|w|<2$ and $|w_d|\le2\tau_0$ for $w\in E$, and
$$\text{for every unit vector }\xi\in\mathbb R^{d-1}\text{ there is }w\in E\text{ with }\xi\cdot w'>c.\tag{4.2}$$

**4.1. All points of $E$ give the same power.** Every $w\in E$ satisfies (1.3) with $\varepsilon_1=2\eta+10a$. Since $B(x_w,R-2)\subset B(x_0,R)$,
$$\log H(x_w,R)\le\log H(x_w,R-2)+2n(1+\varepsilon_1)\log\frac R{R-2}\le\log H(x_0,R)+\frac{16n}R ,$$
and the same with $w$ and $0$ exchanged ($H=H_u$). Let $A=\log H(x_0,R)-2n\log R$. By (1.3), for all $w\in E$ and $3\le s\le R$,
$$|\log H(x_w,s)-A-2n\log s|\le2n\varepsilon_1\log R+\frac{16n}R\le\frac{\sigma_0}5n .\tag{4.3}$$

**4.2. Pointwise bounds.** Let $x\in D$, $w\in E$ and $4\le|x-w|\le\frac R2$. As $B(x,t)\subset B(x_w,|x-w|+a+t)$, (1.1) and (4.3) give
$$\log|u(x)|\le\tfrac A2+n\log|x-w|+n\Bigl(\frac{a+t}{|x-w|}+\frac{\sigma_0}{10}\Bigr)+\tfrac12\log\frac{C_d}{t^d}.$$
On the other hand, the maximum of $u^2$ on $\overline{B(x_0,\rho)\cap D}$ is at least $H(x_0,\rho)/|B_\rho|$. So for $N_0$ large we have, with $\sigma=\sigma_0$,
$$\log|u(x)|\le\tfrac A2+n\log|x-w|+\sigma n\qquad(x\in D,\ w\in E,\ 4\le|x-w|\le\tfrac R2),\tag{4.4}$$
and there is a point $x_*\in D$ (in $D$, because $u(x_*)\ne0$) with $|x_*-x_0|\le\rho$ and
$$\log|u(x_*)|\ge\tfrac A2+n\log\rho-\sigma n.\tag{4.5}$$

**4.3. Position of $x_*$.** $|x_*|\le\rho+a$. If $|x_*|<4$, then (1.1) and (4.3) with $s=6$ give $\log|u(x_*)|\le\frac A2+n\log6+\sigma n$, which contradicts (4.5) since $\rho\ge10$. So $|x_*|\ge4$, and (4.4) with $w=0$ gives $|x_*|\ge\rho e^{-2\sigma}$. Then $|x_*-w|\ge4$ for $w\in E$, and (4.4), (4.5) give $|x_*-w|\ge\rho e^{-2\sigma}$ for all $w\in E$. Hence
$$\rho^2(1-4\sigma)\le|x_*-w|^2=|x_*|^2-2x_*\cdot w+|w|^2\le(\rho+a)^2-2x_*'\cdot w'+4\tau_0(\rho+a)+4 ,$$
and $2x_*'\cdot w'\le4+4\sigma\rho^2+2a\rho+a^2+4\tau_0(\rho+a)\le5$. If $x_*'\ne0$, we use (4.2) with $\xi=x_*'/|x_*'|$ and get
$$|x_*'|\le\frac3c .\tag{4.6}$$
Let $X=(x_*)_d$. Since $|x_*|\ge\rho e^{-2\sigma}$ and $\frac3c\le\frac\rho{100}$, $|X|\ge0.9\rho$; and $X>g(x_*')\ge-\tau_0\frac3c$. So $0.9\rho\le X\le1.1\rho$.

**4.4. An upper bound near $x_*$.** Let
$$\mathcal R=\Bigl\{x:|x'|\le\frac{24}c,\ |x_d-X|\le\frac\rho{10}\Bigr\},\qquad\mathcal R_0=\Bigl\{x:|x'|\le\frac{12}c,\ |x_d-X|\le\frac\rho{20}\Bigr\}.$$
$x_*\in\mathcal R_0$. For $x$ in the $1$-neighbourhood of $\mathcal R$ we have $0.7\rho\le|x|\le1.25\rho$, $x_d\ge0.7\rho$, so $x\in D$ and $4\le|x-w|\le\frac R2$ for $w\in E$. If $x'\ne0$ choose $w\in E$ with $x'\cdot w'>c|x'|$. Then $|x-w|^2\le|x|^2-2c|x'|+4\tau_0|x|+4\le|x|^2-2c|x'|+5$. Using also $w=0$ we get
$$\log|u(x)|\le\tfrac A2+\tfrac n2\log\bigl(|x|^2-(2c|x'|-5)_+\bigr)+\sigma n\qquad(\operatorname{dist}(x,\mathcal R)\le1).\tag{4.7}$$

**4.5. The weight.** Let
$$\phi(x)=\log|x|-\kappa\frac{|x'|^2}{\rho^2}+\kappa'\frac{(x_d-X)^2}{\rho^2}.$$
In the variable $\hat x=x/\rho$ this is $\log\rho+\hat\phi(\hat x)$, $\hat\phi(\hat x)=\log|\hat x|-\kappa|\hat x'|^2+\kappa'(\hat x_d-\hat X)^2$, with $\hat X=X/\rho\in[0.9,1.1]$, considered for $|\hat x'|\le\frac{25}{c\rho}\le\frac1{20}$ and $|\hat x_d-\hat X|\le\frac18$.

*Claim: if $\rho\ge\rho_1(c,d)$, then $\hat\phi$ satisfies (3.1) there with $2\beta=\kappa$, and $\|\hat\phi\|_{C^4}\le M_0(d)$, $|\nabla\hat\phi|\ge\frac12$.*$\hfill(4.8)$

Let $\epsilon=\frac{25}{c\rho}$. The gradient $\nabla\hat\phi=\frac{\hat x}{|\hat x|^2}-2\kappa\hat x'+2\kappa'(\hat x_d-\hat X)e_d$ has horizontal part $O(\epsilon)$ and vertical part $\ge\frac12$. So $\nu=e_d+O(\epsilon)$ and $|\xi_d|=O(\epsilon)$ for unit vectors $\xi\perp\nu$. Moreover $\hat\phi''=|\hat x|^{-2}(I-2e\otimes e)-2\kappa I'+2\kappa'e_d\otimes e_d$ with $e=\hat x/|\hat x|=e_d+O(\epsilon)$, $I'=I-e_d\otimes e_d$. So
$$\hat\phi''(\nu,\nu)\le-|\hat x|^{-2}+2\kappa'+C\epsilon^2,\qquad\hat\phi''(\xi,\xi)\le|\hat x|^{-2}-2\kappa+C\epsilon^2 ,$$
and the sum is $\le-2\kappa+\frac\kappa4+2C\epsilon^2\le-\kappa$ if $\epsilon$ is small, depending on $\kappa$. This is the condition $\rho\ge\rho_1(c,d)$.

**4.6. Comparison on $\mathcal R\setminus\mathcal R_0$.** Let $\Psi(x)=\frac12\log(|x|^2-(2c|x'|-5)_+)$, the function in (4.7). *Claim:*
$$\Psi-\phi\le-\frac4{\rho^2}\qquad\text{on }\mathcal R\setminus\mathcal R_0.\tag{4.9}$$
If $\frac{12}c\le|x'|\le\frac{24}c$, then $2c|x'|-5\ge19$ and $|x|^2\le1.6\rho^2$, so $\Psi(x)\le\log|x|-\frac{19}{2|x|^2}\le\log|x|-\frac5{\rho^2}$, while $\log|x|-\phi(x)\le\kappa\frac{|x'|^2}{\rho^2}\le\frac1{\rho^2}$. If $\frac\rho{20}\le|x_d-X|\le\frac\rho{10}$ and $|x'|\le\frac{24}c$, then $\Psi(x)-\phi(x)\le\log|x|-\phi(x)\le\frac1{\rho^2}-\frac{\kappa'}{400}$, and $\frac{\kappa'}{400}\ge\frac5{\rho^2}$ by (4.1).

In the $1$-neighbourhood of $\mathcal R$ we have $|\nabla\Psi|\le\frac4\rho$. So (4.7), (4.9) and the interior estimate $|\nabla u(x)|\le\frac{C_d}t\sup_{B(x,t)}|u|$ give, since $\frac{4t}\rho\le\sigma$,
$$|u(x)|+|\nabla u(x)|\le C_\rho\,e^{\frac A2+n\phi(x)}\,e^{n(2\sigma-\frac4{\rho^2})}\qquad(x\in\mathcal R\setminus\mathcal R_0).\tag{4.10}$$

**4.7. Contradiction.** Let $\chi$ be a smooth function with compact support in the interior of $\mathcal R$, $\chi=1$ on $\mathcal R_0$, $0\le\chi\le1$, $|\nabla\chi|+|D^2\chi|\le C_\rho$. As $u$ is harmonic, $\Delta(\chi u)=2\nabla\chi\cdot\nabla u+u\Delta\chi$ is supported in $\mathcal R\setminus\mathcal R_0$, and by (4.10)
$$\int|\Delta(\chi u)|^2e^{-2n\phi}\le C_\rho\,e^A\,e^{n(4\sigma-\frac8{\rho^2})}.\tag{4.11}$$
On the other hand, by (4.7) and $\frac{a+2t}\rho\le\sigma$ we have $|u|\le e^{\frac A2}\rho^ne^{2\sigma n}$ in $B(x_*,2t)$, so $|\nabla u|\le\frac{C_d}te^{\frac A2}\rho^ne^{2\sigma n}$ in $B(x_*,t)$. With (4.5) we get $|u|\ge\frac12e^{\frac A2}\rho^ne^{-\sigma n}$ in $B(x_*,r_*)$, $r_*=c_dte^{-3\sigma n}$. This ball lies in $\mathcal R_0$, and there $\phi\le\log(\rho+a+t)+\kappa'\frac{t^2}{\rho^2}\le\log\rho+\sigma$. Therefore
$$\int(\chi u)^2e^{-2n\phi}\ge C_\rho^{-1}r_*^d\,e^Ae^{-2\sigma n}e^{-2\sigma n}\ge C_\rho^{-1}e^Ae^{-(3d+4)\sigma n}.\tag{4.12}$$
Lemma 3.1 in the variable $\hat x$, for $w=\chi u$ (the change of variables costs powers of $\rho$), and (4.11), (4.12) give
$$n^3\le C_\rho\exp\Bigl(n\Bigl((3d+8)\sigma-\frac8{\rho^2}\Bigr)\Bigr)=C_\rho\,e^{-7n/\rho^2}\qquad\text{if }n\ge n_1 .$$
This is false if $n$ is larger than a number depending only on $c$ and $d$. So for a suitable $N_0(c,d)$ the assumption (4.2) is impossible. $\square$

## 5. Proof of Proposition 4

Let $R_1,\eta_1,\tau_1',N_0$ be the parameters of Proposition 4.1 for the given $c$. If $R\ge R_1$ is a larger power of $2$, $\eta\le\eta_1/4$ and $\tau_0$ is small depending on $R$, then the hypotheses of Proposition 4 with $R,\eta,\tau_0$ imply those with $R_1,\eta_1,\tau_1'$, because $N_u(w,R_1)\le(1+C_1\tau_0)^{\log_2(R/R_1)}N_u(w,R)$ by Lemma 1.3. So it is enough to find parameters $(R_2,\eta_2,\tau_2')$ for $\lambda_0\le N\le N_0$: the same remark applies to them, and $R=\max(R_1,R_2)$, $\eta=\frac14\min(\eta_1,\eta_2)$ and $\tau_0$ small depending on $R$ serve for all $N\ge\lambda_0$.

Suppose that such parameters do not exist. Then there are $R_i=2^{J_i}\to\infty$, $\eta_i\to0$, $\tau_i\to0$ with $R_i\tau_i\to0$, domains $D_i$ that are $\tau_i$-flat in $B(p_i,64R_i)$, admissible $u_i$, numbers $N_i\in[\lambda_0,N_0]$, sets $E_i$ and points $q_i\in E_i$ such that for every unit $\xi\in\mathbb R^{d-1}$ there is $w\in E_i$ with $\xi\cdot(w'-q_i')>c$. We may assume $q_i=0$, that the frame of flatness is the standard one, $H_{u_i}(0,1)=1$, $N_i\to N_*\in[\lambda_0,N_0]$ and $\overline{E_i}\to E_*$ in the Hausdorff metric, $E_*\subset\{y_d=0\}\cap\overline{B_2}$ compact. By Lemma 1.3 and (1.2), for $0\le j\le J_i$, $N_{u_i}(w,2^j)\le(1+C_1\tau_i)^{J_i}(1+\eta_i)N_i\le2N_0$ for large $i$. So $H_{u_i}(0,2^j)\le e^{2N_0j}$, and as in the proof of Lemma 2.2 a subsequence converges uniformly on compact subsets of $\mathbb R^d$ to a function $v$, harmonic in $\{y_d>0\}$, zero in $\{y_d\le0\}$, $H_v(0,1)=1$. By Lemma 1.4, for every $w\in E_*$ and $3\le s_1\le s_2$,
$$\log\frac{H_v(w,s_2)}{H_v(w,s_1)}=\frac{N_*}{\log2}\log\frac{s_2}{s_1}.\tag{5.1}$$
So the odd extension of $v$ is a harmonic function of polynomial growth, i.e. a polynomial. Expand it at $w\in E_*$ in homogeneous harmonic polynomials of $y-w$, odd in $y_d$: $H_v(w,s)=\sum_{j=1}^mb_js^{2j+d}$, $b_j\ge0$, $b_m>0$. By (5.1) this is a constant times $s^{N_*/\log2}$ for $s\ge3$, so only $b_m\ne0$ and $N_*=(2m+d)\log2$. Hence $v$ is homogeneous of degree $m$ about every point $w\in E_*$, and $m\ge2$ because $N_*\ge\lambda_0>(2+d)\log2$. By Euler's identity $(y-w)\cdot\nabla v=mv$ for all $w\in E_*$, so $(w-\tilde w)\cdot\nabla v=0$ for $w,\tilde w\in E_*$. If the vectors $w'$, $w\in E_*$ (note $0\in E_*$), spanned $\mathbb R^{d-1}$, then $v$ would depend only on $y_d$, so $v=\alpha y_d$ and $m=1$, a contradiction. So there is a unit vector $\xi\in\mathbb R^{d-1}$ with $\xi\cdot w'=0$ for all $w\in E_*$, and then $\xi\cdot w'\le c$ for all $w\in E_i$ if $i$ is large: a contradiction. $\square$

## 6. Covering and counting

$C_d$ denotes constants depending only on $d$.

**Lemma 6.1.** Let $F\subset\mathbb R^{d-1}$, $\operatorname{diam}F\le2$, $c_0\in(0,1]$, and suppose that for each $q\in F$ there is a unit vector $\xi$ with $\xi\cdot(w-q)\le c_0$ for all $w\in F$. Then $F$ is covered by $C_dc_0^{-(d-2)}$ balls of radius $2c_0$.

*Proof.* Let $K$ be the closed convex hull of $F$. For $q\in F$ and $\xi$ as above, $\max_K\xi\cdot y\le\xi\cdot q+c_0$. So the ray $q+s\xi$ leaves $K$ at some $s\le c_0$ and $\operatorname{dist}(q,\partial K)\le c_0$. Let $z\in K$ and $\Sigma=\{y:|y-z|=3\}$. The nearest point projection $\pi$ onto $K$ is $1$-Lipschitz and $\pi(\Sigma)\supset\partial K$: if $y\in\partial K$ and $\nu$ is a unit outer normal of $K$ at $y$, then $\pi(y+s\nu)=y$ for all $s\ge0$, and $y+s\nu\in\Sigma$ for some $s$. Cover $\Sigma$ by $C_dc_0^{-(d-2)}$ balls of radius $c_0$ with centres on $\Sigma$, and replace each centre by its image under $\pi$. $\square$

**Lemma 6.2.** Let $R=2^J\ge16$, $0<\eta\le\frac14$, $\eta'=\frac\eta{20}$. There is $R'=2^{J'}\ge R$ depending only on $R,\eta$, and $\tau_2>0$ depending only on $R,\eta$, such that: let $D$ be $\tau_2$-flat in $B(p_0,64R')$, $u$ admissible in $B(p_0,64R')$, $p\in\partial D\cap B(p_0,1)$, and
$$N_u(q,R')\le(1+\eta')N_u(q,1)\qquad\text{for }q=p_0\text{ and }q=p.\tag{6.1}$$
Then with $N=N_u(p_0,1)$: $N_u(p,1)\ge(1-\eta)N$ and $N_u(p,R)\le(1+\eta)N$.

*Proof.* Let $a=16R'\tau_2$, $x_0=p_0+ae_d$ and $G(t)=\log H_u(x_0,e^t)$, convex on $(-\infty,\log4R')$ by Lemma 1.2. Since $B(p,2R')\supset B(x_0,2R'-1-a)$ and $B(p,R')\subset B(x_0,R'+1+a)$, $N_u(p,R')$ is at least the increment of $G$ over $[\log(R'+1+a),\log(2R'-1-a)]$, an interval of length $\ge\log2-\frac3{R'}$. Its mean slope there is at least the mean slope on $[\log(1-a),\log(2+a)]$, which is $\ge\frac N{\log2+3a}$. So for $R'$ large and then $\tau_2$ small $N_u(p,R')\ge(1-2\eta')N$, and by (6.1) $N_u(p,1)\ge(1-3\eta')N$. By symmetry $N=N_u(p_0,1)\ge(1-3\eta')N_u(p,1)$. (The roles of $p$ and $p_0$ can be exchanged, because we only used flatness in $B(p_0,32R')$.) By Lemma 1.3 and (6.1), $N_u(p,R)\le(1+C_1\tau_2)^{J'}N_u(p,R')\le(1+\eta')^2N_u(p,1)\le(1+\eta')^2(1-3\eta')^{-1}N\le(1+\eta)N$ if $\tau_2$ is small. $\square$

**6.3. Set-up.** Let $\Omega,h$ be as in Theorem 1 or 2, and let $t(r)$ be a number such that $\Omega$ is $t(r)$-flat in $B(p,64r)$ for every $p\in\partial\Omega\cap B_{1/4}$. By Lemma 1.1 we can take $t(r)=\tau$ for all $r\le\frac1{128}$ if $\operatorname{Lip}f\le\tau$; in the case of Theorem 1 we can take, for small $r$, a nondecreasing function $t$ with $t(r)\to0$ as $r\to0$.

Let $c=2^{-l}$, $l\ge1$ an integer. Let $R,\eta,\tau_0$ be the parameters of Proposition 4 for $\frac c8$ in place of $c$, and $R',\eta',\tau_2$ those of Lemma 6.2 for these $R,\eta$. Let $\tau_1$ be the constant of Lemma 2.2. Suppose that there is $r_*\in(0,\frac1{128}]$ with
$$t(r)\le\min\bigl(\tau_0,\tau_1,\tau_2,\tfrac1{128}\bigr)\qquad(0<r\le r_*)\tag{6.2}$$
(in the case of Theorem 1 this is true for small $r_*$; in the case of Theorem 2 it is a condition on $\tau$). Put $\rho_k=c^k\frac{r_*}{R'}$, $k\ge0$. If $p\in\mathcal S(h)$, then by Lemma 2.2
$$N_h(p,r)>\lambda_0\qquad(0<r\le r_*).\tag{6.3}$$
For $p\in\mathcal S(h)$ and $k\ge0$ we say that $k$ is *good* for $p$ if $N_h(p,R'\rho_k)\le(1+\eta')N_h(p,\rho_k)$, and *bad* otherwise.

**Lemma 6.4 (few bad scales).** Let $m=\lceil J'/l\rceil$ and $M_*=\sup\{N_h(p,\rho_k):p\in\partial\Omega\cap B_{1/4},0\le k<m\}$. Then $M_*<\infty$, and for every $p\in\mathcal S(h)$ and $K\ge1$ the number of bad $k\in\{0,\dots,K-1\}$ is at most
$$m+\frac m{\log(1+\eta')}\Bigl(\log\frac{M_*}{\lambda_0}+C_1\sum_{i=0}^{lK+J'}t(2^{-i}r_*)\Bigr).\tag{6.4}$$

*Proof.* $M_*<\infty$ by continuity and compactness. By Lemma 1.3 $N_h(p,r)\le N_h(p,2^ir)\exp\bigl(C_1\sum_{i'<i}t(2^{i'}r)\bigr)$ if $2^ir\le r_*$. Let $k\ge m$. Since $\rho_{k-m}=2^{lm}\rho_k\ge2^{J'}\rho_k=R'\rho_k$,
$$N_h(p,\rho_k)\le\beta_k\,N_h(p,R'\rho_k)\,e^{T_1},\qquad N_h(p,R'\rho_k)\le N_h(p,\rho_{k-m})e^{T_2},$$
where $\beta_k=(1+\eta')^{-1}$ and $T_1=0$ if $k$ is bad, $\beta_k=1$ if $k$ is good, and $T_1,T_2$ are $C_1$ times the sums of $t$ over the dyadic scales passed. We iterate this for $k$ in a fixed residue class modulo $m$, from the largest such $k\le K-1$ down to an index in $\{0,\dots,m-1\}$, and use (6.3) on the left: $\lambda_0\le M_*(1+\eta')^{-b}\exp(C_1\sum_it(2^{-i}r_*))$, where $b$ is the number of bad $k\ge m$ in this class. Sum over the $m$ classes. $\square$

**6.5. Counting.** Let $K\ge1$ and $\delta\in(0,1)$ be such that every $p\in\mathcal S(h)$ has at most $\delta K$ bad $k\in\{0,\dots,K-1\}$. For $\sigma\in\{\text{good},\text{bad}\}^K$ let $\mathcal S_\sigma$ be the set of $p\in\mathcal S(h)$ for which $k$ is of type $\sigma_k$, $0\le k<K$.

*Claim.* Let $B$ be an open ball of radius $\frac{\rho_k}2$, $0\le k<K$. Then $\mathcal S_\sigma\cap B$ is covered by $C_dc^{-(d-2)}$ balls of radius $\frac{\rho_{k+1}}2$ if $\sigma_k$ is good, and by $C_dc^{-(d-1)}$ such balls if $\sigma_k$ is bad.

*Proof.* We may assume that $F:=\mathcal S_\sigma\cap B$ is not empty; let $p_0\in F$. Then $F\subset B(p_0,\rho_k)$. We use the frame of flatness of $\Omega$ at $p_0$ in $B(p_0,64R'\rho_k)$, in which $\partial\Omega$ is the graph of a function $g$ with $\operatorname{Lip}g\le t(R'\rho_k)\le\frac1{128}$. If $\sigma_k$ is bad, cover the projection of $F$ to $\mathbb R^{d-1}$ by $C_dc^{-(d-1)}$ balls of radius $\frac c4\rho_k$ and lift them to the graph. If $\sigma_k$ is good, let $D=\rho_k^{-1}(\Omega-p_0)$, $u(y)=h(p_0+\rho_ky)$ and $E=\rho_k^{-1}(F-p_0)$. By (6.2) and Lemma 6.2, applied to $p_0$ and each point of $F$, the points of $E$ satisfy $N_u(w,1)\ge(1-\eta)N$ and $N_u(w,R)\le(1+\eta)N$ with $N=N_h(p_0,\rho_k)$, and $N\ge\lambda_0$ by (6.3). By Proposition 4 with $\frac c8$ in place of $c$, the projection $E'\subset\mathbb R^{d-1}$ of $E$ satisfies the hypothesis of Lemma 6.1 with $c_0=\frac c8$. So $E'$ is covered by $C_dc^{-(d-2)}$ balls of radius $\frac c4$. The part of the graph of $g$ over a ball of radius $\frac c4\rho_k$ is contained in a ball of radius $\frac c4\rho_k\sqrt{1+\frac1{128^2}}\le\frac{\rho_{k+1}}2$. $\square$

$\mathcal S(h)$ is covered by finitely many balls of radius $\frac{\rho_0}2$, say $C_h$. There are at most $2^K$ sequences $\sigma$, and $\mathcal S_\sigma\ne\emptyset$ only if $\sigma$ has at most $\delta K$ bad entries. Using the claim for $k=0,\dots,K-1$ we see that $\mathcal S(h)$ is covered by
$$C_h\,2^K\,C_d^K\,c^{-(d-2)K}\,c^{-\delta K}\tag{6.5}$$
balls of radius $\frac{\rho_K}2=c^K\frac{r_*}{2R'}$. If this holds for all large $K$, then
$$\overline{\dim}_M\,\mathcal S(h)\le d-2+\delta+\frac{\log(2C_d)}{l\log2}.\tag{6.6}$$

**Proof of Theorem 1.** Let $l$ be given and choose $r_*$ with (6.2). As $t(r)\to0$, the bound (6.4) is $o(K)$ as $K\to\infty$, uniformly in $p\in\mathcal S(h)$. So (6.6) holds for every $\delta>0$. Let $\delta\to0$ and then $l\to\infty$; $C_d$ does not depend on $l$. $\square$

**Proof of Theorem 2.** Let $\varepsilon\in(0,1)$. Choose $l$ with $\frac{\log(2C_d)}{l\log2}\le\frac\varepsilon2$. This fixes $R,\eta,\tau_0,R',\eta',\tau_2,m$. Let $\tau_*\le\min(\tau_0,\tau_1,\tau_2,\frac1{128})$ be so small that $\frac{m}{\log(1+\eta')}C_1l\tau_*\le\frac\varepsilon4$. If $\operatorname{Lip}f\le\tau_*$, then (6.2) holds with $r_*=\frac1{128}$, $t(r)=\tau_*$, and (6.4) is at most $\frac\varepsilon4K+C\le\frac\varepsilon2K$ for large $K$. So (6.6) with $\delta=\frac\varepsilon2$ gives the bound $d-2+\varepsilon$. $\square$

**Proof of Corollary 3.** Let $p\in(\partial\Omega\cap B_{1/4})\setminus\mathcal S(h)$. For small $r$ the set $\Omega\cap B(p,r)$ is contained in one component of $\Omega\cap B(p,2r)$, so $h$ has one sign in $\Omega\cap B(p,r)$ for some $r>0$, say $h>0$. Let $e=e_d$ be the vertical unit vector of the setting and $c_L\in(0,\frac14)$ such that $B(p+\frac s2e,c_Ls)\subset\Omega$ for small $s$. By the Carleson estimate and Harnack's inequality for positive harmonic functions vanishing on the boundary of a Lipschitz domain, $\sup_{\Omega\cap B(p,2s)}h\le C\inf_{B(p+\frac s2e,c_Ls)}h$, and the last ball lies in $\Omega\cap B(p,s)$. So $N_h(p,s)\le C$ for small $s$ and $p\notin\mathcal B(h)$. $\square$

## 7. Remarks and literature

1. *General compact sets.* By translation, rotation and scaling Theorem 1 gives $\overline{\dim}_M(\mathcal S'_\Sigma(u)\cap K)\le d-2$ for a harmonic $u$ in any $C^1$ domain, vanishing on an open piece $\Sigma$ of the boundary, and compact $K\subset\Sigma$. This is the statement asked for in [G] in the case of $C^1$ domains and the Laplace operator. The proof uses the $C^1$ property only in the form that near each point the boundary is, at each scale $r$, a Lipschitz graph with constant $t(r)\to0$, uniformly in the point (which is equivalent).
2. *Where the index is infinite.* By Corollary 3 this set has dimension $\le d-2$; the examples of the companion report have dimension $d-3$ (a point for $d=3$). We do not know the sharp bound.
3. *Lipschitz domains with a fixed small constant.* We do not claim $d-2$. The heuristic reason is that the trace of the nodal set on $\partial\Omega$ can turn by an angle of order $\tau$ at every scale.
4. *Interior.* For solutions in the interior, the set where the gradient is small was treated by B. Foster and J. Gallegos [FG] (harmonic functions) and by L. Teng, Z. Wang and J. Zhu [TWZ] (Lipschitz coefficients), who answer a question of Logunov and Malinnikova with the threshold $n-2$. The simplex lemma of [TWZ] is the interior analogue of Proposition 4.1 and also uses a Carleman inequality. Those results do not cover the boundary: a $C^1$ boundary cannot be flattened with Lipschitz coefficients. In Proposition 4.1 this difficulty disappears because the comparison takes place at distance $\rho\gg1$ from the boundary. For an exact half-space and $d\ge3$ the content of Proposition 4.1 follows from [TWZ] by odd reflection; what is new is that it is stable under a boundary that is only a graph with small Lipschitz constant, uniformly in $N$.
5. *Known for the boundary.* $\overline{\dim}_M\,\mathcal S(h)\le d-1-\epsilon_1(d)$ for Lipschitz domains with small constant [G] and for quasiconvex Lipschitz domains [Cai]; $\mathcal H^{d-2}(\mathcal S(h)\cap K)<\infty$ for $C^{1,\mathrm{Dini}}$ domains, where $\mathcal S(h)$ is the set $\{\nabla h=0\}$ [KZ1], [G]; estimates of quantitative strata of the critical set in convex domains [Mc]. In $C^1$ domains the set $\{\partial_\nu h=0\}$ can have infinite $(d-2)$-dimensional measure for a positive $h$ [KZ2]; for such $h$ the set $\mathcal S(h)$ is empty. The part of $\mathcal S(h)$ where the index stays bounded can be treated by blow-up arguments that are standard; the points of infinite index and the Minkowski dimension need Proposition 4.1.

*Searches (22 December 2026).* arXiv: "singular set"/"zero set"/"doubling index"/"unique continuation" with boundary and Lipschitz or $C^1$; papers citing [G] and [T] (Semantic Scholar). No paper with the bound $d-2$ for $C^1$ domains was found. *Verdict:* Theorems 1, 2, Corollary 3 and Proposition 4: NEW AS FAR AS WE CAN TELL.

## 8. Steps an auditor should attack hardest

1. §4.3: from (4.4), (4.5) to $|x_*'|\le\frac3c$; it uses all of $E$ and the smallness $4\sigma\rho^2+2a\rho+\dots\le1$.
2. §4.4–4.6: the bound (4.7) and its comparison with the weight; the order of choices $c\to\kappa\to\rho\to\sigma,t\to R\to\eta,a\to\tau_0\to N_0$.
3. Lemma 3.1 and the verification (4.8) of its hypothesis; the sign of (3.1).
4. Lemma 1.4: only two scales are needed because of convexity.
5. §5: compactness for bounded $N$.
6. §6: a common $N$ for all good points of a ball (Lemma 6.2); the count of bad scales (Lemma 6.4), uniform in $p$; the independence of $C_d$ from $c$.

The step with the most moving parts is §4. The only quoted theorem that is not textbook material is the convexity theorem of Kukavica and Nyström.

## 9. References

- [G] J. M. Gallegos, *Size of the zero set of solutions of elliptic PDEs near the boundary of Lipschitz domains with small Lipschitz constant*, Calc. Var. Partial Differential Equations 62 (2023); arXiv:2201.12307v3.
- [KN] I. Kukavica, K. Nyström, *Unique continuation on the boundary for Dini domains*, Proc. Amer. Math. Soc. 126 (1998), 441–446.
- [LMNN] A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, Geom. Funct. Anal. 31 (2021), 1219–1244; arXiv:2104.09012.
- [T] X. Tolsa, Comm. Pure Appl. Math. 76 (2023), 305–336; arXiv:2004.10721.
- [KZ1] C. Kenig, Z. Zhao, *Boundary unique continuation on $C^1$-Dini domains and the size of the singular set*, Arch. Ration. Mech. Anal. 245 (2022), 1–88.
- [KZ2] C. Kenig, Z. Zhao, *Examples of non-Dini domains with large singular sets*, Adv. Nonlinear Stud. 23 (2023), 20220058; arXiv:2212.01541.
- [Mc] S. McCurdy, *Unique continuation on convex domains*, arXiv:1907.02640.
- [Cai] Y. Cai, *Unique continuation at the boundary for divergence form elliptic equations on quasiconvex domains*, arXiv:2405.05044.
- [FG] B. Foster, J. Gallegos, *Propagation of smallness near codimension two for gradients of harmonic functions*, arXiv:2508.21214.
- [TWZ] L. Teng, Z. Wang, J. Zhu, *Propagation of smallness for gradients from sets of dimension greater than $n-2$*, arXiv:2612.35272.
- A. Logunov, E. Malinnikova, *Quantitative propagation of smallness for solutions of elliptic equations*, Proc. ICM 2018; arXiv:1711.10076.

## Appendix A. Proofs of Lemmas 1.1–1.3

*Lemma 1.1.* (a) Put $g(y')=f(p'+y')-f(p')$. (b) Let $v=\nabla f(p')$, $e=(-v,1)/\sqrt{1+|v|^2}$, $F(y)=y_d-f(y')$ for $|y'|<1$. So $F(p)=0$, $\nabla F(p)=\sqrt{1+|v|^2}\,e$, and $|\nabla F(y)-\nabla F(p)|\le\omega(2s)$ if $|y-p|\le\sqrt2s$. For $z\perp e$, $|z|<s$, $|\lambda|<s$ the point $p+z+\lambda e$ is at distance $<\sqrt2s$ from $p$, hence in $\{|y'|<1\}$, and
$$F(p+z+\lambda e)=\lambda\sqrt{1+|v|^2}+\mathcal E,\ |\mathcal E|\le\omega(2s)|z+\lambda e|;\qquad\partial_\lambda F(p+z+\lambda e)=\frac{1+\nabla f\cdot v}{\sqrt{1+|v|^2}}\ge\sqrt{1+|v|^2}-L\,\omega(2s)\ge\tfrac34 .$$
As $\omega(2s)\le\frac14$, $F(p+z\pm|z|e)$ has the sign $\pm$ for $z\ne0$. So for each $|z|<s$ there is exactly one $\lambda=g(z)\in(-s,s)$ with $F(p+z+\lambda e)=0$, $|g(z)|\le|z|$, and $F(p+z+\lambda e)>0$ if and only if $\lambda>g(z)$. Since $B(p,s)\subset B_1$ and $\Omega\cap B_1=\{F>0\}\cap B_1$, this is the required representation. If $q_i=p+z_i+g(z_i)e$, then $0=F(q_1)-F(q_2)=\sqrt{1+|v|^2}(g(z_1)-g(z_2))+\mathcal E'$ with $|\mathcal E'|\le\omega(2s)(|z_1-z_2|+|g(z_1)-g(z_2)|)$ (integrate $\nabla F$ along the segment, which stays in $B(p,\sqrt2s)$). Hence $\operatorname{Lip}g\le\frac{\omega(2s)}{1-\omega(2s)}\le2\omega(2s)$. $\square$

**Theorem KN** (Kukavica–Nyström [KN]; [LMNN, Lemma 3]). Let $D'$ be a domain, $B$ a ball centred on $\partial D'$ with $\partial D'\cap B$ of class $C^3$, $u'\in C(\overline{D'})$ harmonic in $D'$, $u'\not\equiv0$, $u'=0$ on $\partial D'\cap B$, $x\in D'$, $B(x,R)\subset B$, and $D'\cap B(x,R)$ star-shaped with respect to $x$. Then for $0<r_1<r_2<r_3<R$
$$\log\frac{H_{u'}(x,r_2)}{H_{u'}(x,r_1)}\le\frac{\log(r_2/r_1)}{\log(r_3/r_2)}\,\log\frac{H_{u'}(x,r_3)}{H_{u'}(x,r_2)} .$$

*Lemma 1.2.* Coordinates: $p=0$. *(i) Star-shapedness.* Let $g_1$ be defined on a ball of $\mathbb R^{d-1}$ (large enough for what follows) with $\operatorname{Lip}g_1\le\tau$, $E_1=\{y_d>g_1(y')\}$, $x=(b',g_1(b')+\gamma)$ with $\gamma>2\tau r$. If $y\in E_1\cap B(x,r)$, then $[x,y]\subset E_1$: for $z_t=x+t(y-x)$ the function $k(t)=g_1(b'+t(y'-b'))-(1-t)g_1(b')-tg_1(y')$ vanishes at $t=0,1$ and has Lipschitz constant $\le2\tau|y'-b'|$, so $k(t)\le2\tau r(1-t)$ and $(z_t)_d-g_1(z_t')=(1-t)\gamma+t(y_d-g_1(y'))-k(t)>0$ for $0\le t\le1$.

*(ii) Approximation.* For $\varsigma\in(0,\frac{R_1}4)$ let $g_\varsigma=g*\varphi_\varsigma+2\tau\varsigma$ on $\{|y'|<3.5R_1\}$, $\varphi_\varsigma$ a standard mollifier supported in $\{|y'|\le\varsigma\}$. $g_\varsigma\in C^\infty$, $\operatorname{Lip}g_\varsigma\le\tau$, $g<g_\varsigma\le g+3\tau\varsigma$. Let $D_\varsigma=\{y\in B_{3R_1}:y_d>g_\varsigma(y')\}\subset D$. It is star-shaped with respect to $(0,g_\varsigma(0)+R_1)$ (as in (i), with $6\tau R_1<R_1$), so it is a domain, and it is a Lipschitz domain. Let $\epsilon_\varsigma=\max\{|u(y)|:y\in\overline D\cap\overline{B_{3R_1}},\,y_d\le g(y')+3\tau\varsigma\}$; $\epsilon_\varsigma\to0$ as $\varsigma\to0$ because $u$ is uniformly continuous there and vanishes on the graph of $g$. Let $u_\varsigma\in C(\overline{D_\varsigma})$ be harmonic in $D_\varsigma$ with boundary values $0$ on the graph of $g_\varsigma$ and $\operatorname{sgn}(u)(|u|-\epsilon_\varsigma)_+$ on $\partial B_{3R_1}\cap\partial D_\varsigma$; these are continuous. On $\partial D_\varsigma$, $|u-u_\varsigma|\le\epsilon_\varsigma$; hence also in $D_\varsigma$.

*(iii) Conclusion.* Let $\varsigma$ be small and $z_\varsigma=(0,g_\varsigma(0))\in\partial D_\varsigma$. As $|z_\varsigma|\le3\tau\varsigma$ and $|x_1-z_\varsigma|\le4\tau R_1+3\tau\varsigma<\frac{R_1}8$, $B(x_1,R_1)\subset B(z_\varsigma,2R_1)\subset B_{3R_1}$. Theorem KN applies to $D_\varsigma,u_\varsigma$, $B=B(z_\varsigma,2R_1)$, $x=x_1$, $R=R_1$: by (i) with $\gamma=4\tau R_1-g_\varsigma(0)>2\tau R_1$ the set $D_\varsigma\cap B(x_1,R_1)$ is star-shaped with respect to $x_1$; $u_\varsigma\not\equiv0$ since $u\not\equiv0$ on the nonempty open set $D\cap B(x_1,r)$. Let $\varsigma\to0$: $H_{u_\varsigma}(x_1,r)\to H_u(x_1,r)>0$. So the three radii inequality holds for $u$, $x_1$ and $0<r_1<r_2<r_3<R_1$. This is the convexity of $G$. $\square$

*Lemma 1.3.* We may assume $\tau>0$. Take $R_1=8\rho$ in Lemma 1.2; $a=4\tau R_1=v\rho$, $v=32\tau\le\frac14$. Since $B(x_1,\rho-a)\subset B(p,\rho)$, $B(p,2\rho)\subset B(x_1,2\rho+a)$, $B(x_1,4\rho-a)\subset B(p,4\rho)$, convexity gives
$$N_u(p,\rho)\le G(\log(2\rho+a))-G(\log(\rho-a))\le\frac{\log\frac{2+v}{1-v}}{\log\frac{4-v}{2+v}}\bigl[G(\log(4\rho-a))-G(\log(2\rho+a))\bigr]\le\frac{\log2+2v}{\log2-v}\,N_u(p,2\rho),$$
and $\frac{\log2+2v}{\log2-v}\le1+7v$. $\square$

---

## Errata after the audit

*Added on 22 December 2026, 02:42 PT. The version that was audited and is quoted in the reports has the md5 7085f4dcdb309645f13de6cb0683e041; nothing above this line was changed.*

The hostile audit (`audit_hostile_A.md`, 02:03 PT) and the blind reconstruction of level 1 (`blind_reconstruction_A.md`, 02:28 PT; its main step has a different proof) confirm all claims. No step of a proof changes. The status line at the top ("not yet audited") is superseded: the results are **verified**. Items 1–7 are the fixes 1–7 of the audit.

1. **Credit: the case of a bounded index is known in substance (§7.5 and header).** C. Kenig, Z. Zhao, *A note on the critical set of harmonic functions near the boundary*, Trans. Amer. Math. Soc. 378 (2025), no. 5, 3721–3754, arXiv:2402.08881 [KZ3], §4: in every $C^1$ domain $h$ extends across the boundary, by a change of variables and odd reflection, to a solution of an equation $\operatorname{div}(A\nabla\tilde h)=0$ with continuous $A$. W. Jiang, J. Wang, *Geometric sets of elliptic equations with Dini coefficients*, arXiv:2609.17224 (September 2026) [JW], Theorem 4.8: for continuous $A$ and solutions whose doubling index is bounded by a constant on all balls, the quantitative singular strata $S^k_{\eta,r}$, $0\le k\le n-2$, have neighbourhoods of volume $\operatorname{Vol}(B_r(S^k_{\eta,r})\cap B_1)\le Cr^{n-k-\delta}$. Together with a one-sign lemma such as Lemma 2.1 this gives $\overline{\dim}_M\,\mathcal S(h)\le d-2$ in $C^1$ domains **if the index of $h$ is uniformly bounded near the boundary**. It need not be bounded (`targets/lipschitz-cone-nodal-count/`), and for equations with continuous coefficients unique continuation fails in general, so a bound has to be assumed there. The new point of Theorem 1 is that Proposition 4 is uniform in $N$. The last sentence of §7.5 ("can be treated by blow-up arguments that are standard") is to be read with these two references.
2. **Header, "Not claimed".** Instead of "for which the bound $d-2$ fails even for positive $h$" read "which can have infinite $(d-2)$-dimensional measure even for positive $h$ [KZ2]" (as in §7.5). [KZ2] does not give more. The stronger statement is true: §6 of the audit constructs a $C^1$ domain and a positive $h\in C^1(\overline\Omega)$, zero on the boundary, for which $\{\nabla h=0\}$ has dimension $d-1$. The recorder has checked this argument. It is not used, and no claim of novelty is made for it.
3. **Corollary 3.** Define $\mathcal B(h)$ by $\limsup_{r\to0}N_h(p,r)=\infty$ instead of $N_h(p,r)\to\infty$. The proof is the same, since it shows that $N_h(p,\cdot)$ is bounded near $0$ for $p\notin\mathcal S(h)$. The inclusion $\mathcal B(h)\subset\mathcal S(h)$ holds for every Lipschitz $f$: for a large Lipschitz constant $L$ replace "$\Omega\cap B(p,r)$ is contained in one component of $\Omega\cap B(p,2r)$" by the same statement for $B(p,C_Lr)$. The bound $d-2$ needs $f\in C^1$.
4. **[Mc] (§7.5), exact statement.** In convex domains the critical set at the boundary has *Hausdorff* dimension $\le d-2$, and *Minkowski* dimension $\le d-2$ outside the geometric singular set of $\partial\Omega$ (Theorem 1.2 there). Published: Rev. Mat. Iberoam. 39 (2023), no. 1, 1–28, DOI 10.4171/RMI/1389.
5. **Bibliographic data.** [G]: no. 4, Paper No. 113, DOI 10.1007/s00526-022-02426-x. [KZ1]: no. 1, arXiv:2102.07281. [Cai] is published: J. Math. Phys. 66 (2025), no. 2, 021502, DOI 10.1063/5.0227056 (the audit quotes it as a preprint).
6. **"The set $\mathcal B(h)$ can be nonempty … and can have dimension $d-3$".** The target `lipschitz-cone-nodal-count` is verified (`AUDIT.md` there). So this remark is now a proved statement.
7. **Proof of Lemma 1.1 (b).** Instead of "hence in $\{|y'|<1\}$" read "hence in $\{|y'|\le\frac34\}$"; this is the set on which the modulus of continuity $\omega$ is assumed.
8. **Two side remarks in `blind_statements_A.md` are wrong** (found by the blind reconstruction; that file is not changed, no claim is affected).
   - "finiteness of the $(d-2)$-dimensional measure for $C^1$ domains (false in general, Kenig–Zhao)": this is not true for $\mathcal S(h)$. The harmonic functions in the examples of [KZ2] are positive. For them $\mathcal S(h)=\varnothing$, and only the larger set $\{\partial_\nu h=0\}$ has infinite measure. The examples say nothing about $\mathcal S(h)$. Whether $\mathcal H^{d-2}(\mathcal S(h))<\infty$ in every $C^1$ domain, $d\ge3$, is open as far as we know. (Added on 22 December 2026, 20:50 PT: answered since, no in general; yes under the square Dini condition for functions with bounded doubling index; see `targets/boundary-sign-change-lipschitz/AUDIT.md`, Theorem 2, and `targets/boundary-sign-change-square-dini/AUDIT.md`.) For $d=2$ the set is finite on compact pieces of the boundary [G]; for $C^{1,\mathrm{Dini}}$ domains the measure is finite by [KZ1] and [G, Proposition 1.9].
   - The theorem of Kukavica and Nyström is Lemma 3 of [LMNN] in the arXiv version, not Lemma 2. The present file quotes it correctly.

On the sheet N099 the set $\mathcal S(h)$ is called $\mathcal Z(h)$, because $S(h)$ has another meaning there.

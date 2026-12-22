Curated by Paata Ivanisvili

# Blind reconstruction B3 (level 1): Theorems 2, 4, 5, 6 of `blind_statements_B.md`

## 0. Verdicts

| Theorem | Verdict | What is used | Where |
|---|---|---|---|
| **6** (all $d\ge2$, assuming (LS)$_d$) | **PROVED at level 1** | (LS)$_d$ and standard facts | Section 2 |
| **2 from 1** ($d\ge3$, $1<p<p_\sharp$, both versions of $p_\sharp$) | **PROVED at level 1** | Theorem 1 and standard facts | Section 3 |
| **5** ($d\ge4$, $p_\sharp=p_c$) | **PROVED at level 1** | Theorem 3 and standard facts | Section 4 |
| **4** ($d\ge4$, $p_\sharp=p_c$) | **PROVED at level 1** | Theorem 3 and the allowed black box [HNS2, Corollary 1.3] | Section 5 |

FIRST VERSION, 15:48 PT, 22 December 2026: all proofs complete; check of the source [HNS2] and of the literature still to come.

**Level 1.** Statements file: `blind_statements_B.md`, md5 e87fd72cb632e810904c5dc721e0f3a7; only the first half (lines 1–35) was opened, at 15:39 PT. Level 2 was not opened. Also read: the rules and `blind_reconstruction_A.md` (Sections 0–6, 8–11 and the beginning of 11b).

**What comes from `blind_reconstruction_A.md`.** The proof of Lemma 3.2 below is that of its Lemma 16, and Section 3.5 is its Step 5; both are written out here again. Everything else is different: the sum over the dyadic frequencies is done with the sharp function of Fefferman and Stein, in place of a stopping time decomposition and in place of the published reduction in Section 10 of Heo, Nazarov and Seeger (Acta Math.). Theorem 6 does not occur there.

**Route.** *Theorem 6.* The dual form of (LS)$_d$, applied for each fixed time $t$ to $G(y,u)=c(u)F(y,t-u)$ and then integrated in $t$, gives the norm $R^\varepsilon$ on $L^{p_c}$ for the part of the multiplier at distance $\sim1/R$ from the cone and at frequency $\sim1$. Interpolate with $L^1$. The sum over the dyadic frequencies costs only a factor $\log R$ (sharp function). *Theorem 2.* On $L^q$, $q=p'>2$, estimate the sharp function of $T_mf$. The kernels are split at the radius of the ball: the inner parts are local and are treated in $L^2$, the outer parts have a gain $L^{-\delta}$, which comes from interpolation of Theorem 1 with an $L^1$ estimate. *Theorem 5.* The same argument with half-waves in place of kernels. *Theorem 4.* Theorem 3 and [HNS2, Corollary 1.3].

## 1. Conventions and standard facts

$\hat f(\xi)=\int f(x)e^{-2\pi i\langle x,\xi\rangle}dx$, and $a(D)$ is the operator with multiplier $a$. If $a$ is even, then $\int(a(D)f)\,g=\int f\,(a(D)g)$; so $a(D)$ has the same norm on $L^p$ and on $L^{p'}$. All multipliers below are even. $\mathcal S_0(\mathbb R^n)=\{f\in\mathcal S:\hat f\in C_c^\infty(\mathbb R^n\setminus0)\}$ is dense in $L^q(\mathbb R^n)$, $1<q<\infty$. $⨍_B$ is the mean over $B$. $\mathsf M$ is the Hardy–Littlewood maximal function (balls that contain the point), and $F^\#(x)=\sup_{B\ni x}⨍_B|F-⨍_BF|$. For every number $c_B$ we have $⨍_B|F-⨍_BF|\le2⨍_B|F-c_B|$. Fix $\phi\in C_c^\infty((\frac12,2))$, $\phi\ge0$, with $\sum_{k\in\mathbb Z}\phi(2^{-k}s)=1$ for $s>0$. $C$ depends only on $d$, the exponents, the fixed cut-offs and on parameters named in the context. Put
$$\lambda(p)=d\big(\tfrac1p-\tfrac12\big)-\tfrac12 ;\qquad\lambda(1)=\tfrac{d-1}2,\quad\lambda(p_c)=0,\quad\lambda(p)>0\ \text{for }p<p_c ,$$
and $\lambda(p)$ is an affine function of $\frac1p$.

**(F1)** (Fefferman–Stein) $\|F\|_q\le C\|F^\#\|_q$ for $F\in L^q(\mathbb R^n)$, $1<q<\infty$.

**(F2)** (Littlewood–Paley) For $a\in C_c^\infty(\mathbb R^n\setminus0)$ and $2\le q<\infty$: $\big(\sum_k\|a(2^{-k}D)f\|_q^q\big)^{1/q}\le\big\|(\sum_k|a(2^{-k}D)f|^2)^{1/2}\big\|_q\le C\|f\|_q$.

**(F3)** Let $\hat g$ be supported in $\{|\zeta|\le4\cdot2^k\}$, let $B$ be a ball with centre $z_B$ and radius $\varrho\le2\cdot2^{-k}$, and $x\in B$. Then $|g(z)-g(z_B)|\le C2^k\varrho\,\mathsf Mg(x)$ for $z\in B$. (Write $g=2^{kn}\Phi(2^k\cdot)*g$ with a Schwartz function $\Phi$, $\hat\Phi=1$ on $\{|\zeta|\le4\}$, and estimate $\nabla g$.)

**(F4)** For $s>0$ let $\mathcal D_s$ be the grid of cubes $s(z+[0,1)^n)$, $z\in\mathbb Z^n$, and
$$N_{q,s}(G)=\Big(\sum_{W\in\mathcal D_s}|W|\Big(⨍_W|G|^2\Big)^{q/2}\Big)^{1/q},\qquad\mathsf A_sG(x)=\Big(\sum_{W\in\mathcal D_s,\ \operatorname{dist}(x,W)\le4s}⨍_W|G|^2\Big)^{1/2}.$$
If $B\ni x$ is a ball with radius in $[s,2s)$, then $(⨍_B|G|^2)^{1/2}\le C\mathsf A_sG(x)$, because $B$ is covered by the cubes in $\mathsf A_sG(x)$. Moreover $\|\mathsf A_sG\|_q\le C\,N_{q,s}(G)$ for $2\le q<\infty$. For $\frac1p+\frac1q=1$ the norm $N_{q,s}(G)$ is the supremum of $|\int Gg|$ over the bounded functions $g$ with compact support and $N_{p,s}(g)\le1$. If $p\le2$, then $\|g\|_p\le N_{p,s}(g)$ by Hölder's inequality.

**(F5)** (Half-waves) Let $E_r=e^{2\pi ir|D|}$ on $\mathbb R^d$, $r\in\mathbb R$, and let $\chi\in C_c^\infty(\mathbb R^d\setminus0)$ be radial. The kernel $e_r$ of $E_r\chi(D)$ is radial, and
$$|e_r(x)|\le C_N|r|^{-\frac{d-1}2}(1+||x|-|r||)^{-N}\ \ (|r|\ge1),\qquad|e_r(x)|\le C_N(1+|x|)^{-N}\ \ (|r|\le1). \tag{1.1}$$
Hence $\|E_r\chi(D)\|_{L^s\to L^s}\le\|e_r\|_1\le C(1+|r|)^{\frac{d-1}2}$ for all $r\in\mathbb R$, $1\le s\le\infty$.
*Proof.* The second estimate is clear ($N$ integrations by parts for the parts of the integral over dyadic... the symbol $e^{2\pi ir|\xi|}\chi(\xi)$ is smooth with bounded derivatives, uniformly in $|r|\le1$). Let $r\ge1$; the case $r\le-1$ follows by complex conjugation. If $|x|<r/2$, then the $\xi$-gradient $x+r\xi/|\xi|$ of the phase $\langle x,\xi\rangle+r|\xi|$ has length $\ge r/2$, and integration by parts gives $O(r^{-N})$. If $|x|\ge r/2$, use polar coordinates and $\int_{S^{d-1}}e^{2\pi is\langle\omega,\nu\rangle}d\omega=s^{-\frac{d-1}2}\sum_\pm e^{\pm2\pi is}a_\pm(s)$, $|a^{(j)}_\pm(s)|\le C_js^{-j}$ for $s\ge c>0$ (Bessel asymptotics): $e_r(x)=|x|^{-\frac{d-1}2}\sum_\pm\int\chi(\varrho)\varrho^{\frac{d-1}2}a_\pm(\varrho|x|)e^{2\pi i\varrho(r\pm|x|)}d\varrho$; integrate by parts in $\varrho$. $\square$

**(F6)** $|\hat\sigma_r(\xi)|\le Cr^{d-1}(1+r|\xi|)^{-\frac{d-1}2}$.

**(F7)** (Complex interpolation) The Riesz–Thorin theorem, also for bilinear maps and for the spaces $L^p(\Omega;\mathfrak H)$ with values in a Hilbert space $\mathfrak H$, where the measure and $\mathfrak H$ do not depend on $p$.

## 2. Theorem 6

Let $d\ge2$, $n=d+1$, and assume (LS)$_d$. Points of the frequency space are $\zeta=(\xi,\tau)\in\mathbb R^d\times\mathbb R$. For $\vartheta\in C_c^\infty((\frac12,2))$ and $R\ge8$ let
$$m_R(\zeta)=\vartheta\big(R(1-|\xi|^2/\tau^2)\big)\ \ (\tau\ne0),\quad m_R(\xi,0)=0,\qquad M_R(\zeta)=m_R(\zeta)\,\phi(|\tau|).$$
$m_R$ is homogeneous of degree $0$, and $m_R(\zeta)=\sum_{k\in\mathbb Z}M_R(2^{-k}\zeta)$.

**2.1. Proposition 1 (one frequency scale).** *For $1\le p\le p_c$ and $\varepsilon>0$: $\ \|M_R(D)\|_{L^p(\mathbb R^{d+1})\to L^p(\mathbb R^{d+1})}\le C_\varepsilon R^{\lambda(p)+\varepsilon}$.*

*Proof.* It is enough to consider the part $M_R^+$ of $M_R$ in $\{\tau>0\}$; the other part is its reflection.

*The kernel in $t$.* Let $|\xi|=\varrho>0$. In $a(\varrho,u)=\int_0^\infty\vartheta(R(1-\varrho^2/\tau^2))\phi(\tau)e^{2\pi iu\tau}d\tau$ substitute $s=R(1-\varrho^2/\tau^2)$, that is $\tau=\varrho(1+w(s)/R)$ with $w(s)=R\big((1-s/R)^{-1/2}-1\big)$. On $[\frac12,2]$ we have $\frac12\le w'\le1$, and all derivatives of $w$ are bounded, uniformly in $R\ge8$. So
$$a(\varrho,u)=R^{-1}e^{2\pi iu\varrho}\,b_R(\varrho,u/R),\qquad b_R(\varrho,v)=\varrho\int\vartheta(s)\,\phi\big(\varrho(1+w(s)/R)\big)\,w'(s)\,e^{2\pi iv\varrho w(s)}ds .$$
$b_R(\cdot,v)$ is supported in $(\frac14,2)$, since $1\le1+w/R\le\frac43$. Integration by parts in $s$ gives $|\partial_\varrho^ib_R(\varrho,v)|\le C_{i,N}(1+|v|)^{-N}$, uniformly in $R$. Hence, with $\beta_R(\kappa,v)=\int b_R(\varrho,v)e^{-2\pi i\kappa\varrho}d\varrho$,
$$b_R(\varrho,v)=\int\beta_R(\kappa,v)e^{2\pi i\kappa\varrho}d\kappa,\qquad|\beta_R(\kappa,v)|\le C_N(1+|\kappa|)^{-N}(1+|v|)^{-N}. \tag{2.1}$$
Let $\chi\in C_c^\infty(\mathbb R^d\setminus0)$ be radial with $\chi=1$ on $\{\frac14\le|\xi|\le2\}$. Then
$$M^+_R(D)F(\cdot,t)=\int d\kappa\ E_\kappa\chi(D)\ \mathcal T_\kappa F(\cdot,t),\qquad\mathcal T_\kappa F(\cdot,t)=\frac1R\int_{\mathbb R}\beta_R(\kappa,\tfrac uR)\,E_u\chi(D)F(\cdot,t-u)\,du. \tag{2.2}$$

*$p=1$.* By (F5) and (2.1) $\|M_R^+(D)\|_{1\to1}\le CR^{-1}\iint(1+|\kappa|)^{-N+\frac{d-1}2}(1+\frac{|u|}R)^{-N}(1+|u|)^{\frac{d-1}2}du\,d\kappa\le CR^{\frac{d-1}2}=CR^{\lambda(1)}$.

*$p=p_c$, dual form of (LS)$_d$.* For $U\ge1$ and $G\in L^{p_c}(\mathbb R^d\times[U,2U])$
$$\Big\|\int_U^{2U}E_u\chi(D)G(\cdot,u)\,du\Big\|_{L^{p_c}(\mathbb R^d)}\le C_\varepsilon U^{\frac1{q_c}+\varepsilon}\|G\|_{L^{p_c}(\mathbb R^d\times[U,2U])}. \tag{2.3}$$
Indeed, for $g\in L^{q_c}(\mathbb R^d)$ the integral of the function on the left against $g$ is $\int_U^{2U}\!\int G(y,u)\,(E_u\chi(D)g)(y)\,dy\,du$, and we use Hölder's inequality and (LS)$_d$. The same holds for the interval $[-2U,-U]$, because $\overline{E_u\chi(D)G}=E_{-u}\bar\chi(D)\bar G$ ($\chi$ is even).

Now fix $\kappa$ and $t$ and apply (2.3) to $G(y,u)=R^{-1}\beta_R(\kappa,\frac uR)F(y,t-u)$. For the part $\mathcal T_\kappa^UF$ of $\mathcal T_\kappa F$ in which $U\le|u|\le2U$ this gives
$$\|\mathcal T^U_\kappa F(\cdot,t)\|_{p_c}^{p_c}\le\Big(C_\varepsilon R^{-1}U^{\frac1{q_c}+\varepsilon}\sup_{U\le|u|\le2U}|\beta_R(\kappa,\tfrac uR)|\Big)^{p_c}\int_{U\le|u|\le2U}\|F(\cdot,t-u)\|_{p_c}^{p_c}du .$$
Integrate in $t$: the double integral is $2U\|F\|_{p_c}^{p_c}$. As $\frac1{q_c}+\frac1{p_c}=1$,
$$\|\mathcal T_\kappa^U\|_{p_c\to p_c}\le C_\varepsilon\,\frac UR\,U^\varepsilon\,(1+|\kappa|)^{-N}\Big(1+\frac UR\Big)^{-N}.$$
The sum over $U=1,2,4,\dots$ is $\le C_\varepsilon R^\varepsilon(1+|\kappa|)^{-N}$. The part $|u|\le1$ has norm $\le CR^{-1}(1+|\kappa|)^{-N}$ by (F5). Since $\|E_\kappa\chi(D)\|\le C(1+|\kappa|)^{\frac{d-1}2}$, integration in $\kappa$ gives $\|M_R^+(D)\|_{p_c\to p_c}\le C_\varepsilon R^\varepsilon$.

*$1<p<p_c$.* Interpolate; $\lambda(p)$ is affine in $\frac1p$. $\square$

**2.2. Proposition 2 (all frequency scales).** *Let $2<q<\infty$ and $A=\|M_R(D)\|_{L^q(\mathbb R^n)\to L^q(\mathbb R^n)}$. Then $\|m_R(D)f\|_q\le C(1+\log R)(1+A)\|f\|_q$ for $f\in\mathcal S_0(\mathbb R^n)$.*

*Proof.* Let $T_k=M_R(2^{-k}D)$. Then $\|T_k\|_{q\to q}=A$, and $m_R(D)f=\sum_kT_kf=:F$, where only finitely many terms are not $0$, since $\operatorname{supp}M_R\subset\{\frac12\le|\zeta|\le4\}$. So $F\in L^q$. As $|\partial^\alpha M_R|\le C_\alpha R^{|\alpha|}$, the kernel $K_k=2^{kn}K_0(2^k\cdot)$ of $T_k$ satisfies $|K_0(z)|\le C_N(1+|z|/R)^{-N}$.

Let $B$ be a ball with centre $z_B$ and radius $\varrho$, $x\in B$, and $2^{-l}\le\varrho<2^{1-l}$, $l\in\mathbb Z$. Let $\mu$ be the least integer with $2^\mu\ge R^2$, and $c_B=\sum_{k\le l}T_kf(z_B)$.

(a) $k\le l$. By (F3) $|T_kf(z)-T_kf(z_B)|\le C2^{k-l}\mathsf M(T_kf)(x)$ on $B$. The sum over $k\le l$ is at most $C\sup_k\mathsf M(T_kf)(x)$.

(b) $l<k\le l+\mu$. Here $⨍_B|T_kf|\le\mathsf M(T_kf)(x)$. The sum is at most $\mu\sup_k\mathsf M(T_kf)(x)$.

(c) $k>l+\mu$. Split $f=f\mathbf 1_{2B}+f\mathbf 1_{(2B)^c}$. The multiplier $\sum_{k>l+\mu}M_R(2^{-k}\cdot)$ is bounded by $\|\vartheta\|_\infty$; so
$$⨍_B\Big|\sum_{k>l+\mu}T_k(f\mathbf 1_{2B})\Big|\le\Big(|B|^{-1}C\int_{2B}|f|^2\Big)^{1/2}\le C\,\mathsf M(|f|^2)(x)^{1/2}.$$
For $z\in B$ and $y\notin2B$ we have $|z-y|\ge\varrho$ and $|x-y|\le3|z-y|$. So for $N=2n+2$
$$|T_k(f\mathbf 1_{(2B)^c})(z)|\le C2^{kn}(2^{-k}R)^N\int_{|z-y|\ge\varrho}\frac{|f(y)|}{|z-y|^N}dy\le CR^N(2^k\varrho)^{n-N}\mathsf Mf(x)\le C2^{(k-l)(\frac N2+n-N)}\mathsf Mf(x)=C2^{-(k-l)}\mathsf Mf(x),$$
because $R\le2^{\mu/2}\le2^{(k-l)/2}$. The sum over $k$ is at most $C\mathsf Mf(x)\le C\mathsf M(|f|^2)(x)^{1/2}$.

Together
$$F^\#(x)\le C\,\mathsf M(|f|^2)(x)^{1/2}+C(1+\log R)\Big(\sum_k\mathsf M(T_kf)(x)^q\Big)^{1/q}.$$
Since $q>2$, the maximal theorem on $L^{q/2}$ and on $L^q$ gives $\|F^\#\|_q\le C\|f\|_q+C(1+\log R)\big(\sum_k\|T_kf\|_q^q\big)^{1/q}$. Let $a\in C_c^\infty(\mathbb R^n\setminus0)$ with $a=1$ on $\{\frac12\le|\zeta|\le4\}$. Then $T_kf=T_ka(2^{-k}D)f$, and by (F2) $\big(\sum_k\|T_kf\|_q^q\big)^{1/q}\le A\big(\sum_k\|a(2^{-k}D)f\|_q^q\big)^{1/q}\le CA\|f\|_q$. Now use (F1). $\square$

**2.3. Proof of Theorem 6.** Let $1<p<p_c$, $\lambda>\lambda(p)$, $q=p'>2$. Then $\lambda>0$. Let $s=s(\zeta)=1-|\xi|^2/\tau^2\le1$ and $\vartheta(v)=v^\lambda\phi(v)\in C_c^\infty((\frac12,2))$. For $s>0$ we have $\sum_{j\in\mathbb Z}\phi(2^js)=1$, so
$$\rho_\lambda=m_\infty+\sum_{j\ge1}2^{-j\lambda}\,\vartheta(2^js),\qquad m_\infty=s^\lambda\sum_{j\le0}\phi(2^js).$$
$m_\infty$ is $0$ unless $\frac12<s\le1$, that is $|\xi|^2<\frac12\tau^2$. So $m_\infty$ is homogeneous of degree $0$ and smooth on $\mathbb R^n\setminus0$, and by Mikhlin's theorem $m_\infty(D)$ is bounded on $L^q$. The same is true for the terms with $j=1,2$. For $j\ge3$ the term $\vartheta(2^js)$ is $m_R$ with $R=2^j$. All these multipliers are even. By Proposition 1 and duality $\|M_{2^j}(D)\|_{q\to q}\le C_\varepsilon2^{j(\lambda(p)+\varepsilon)}$. By Proposition 2, for $f\in\mathcal S_0$,
$$\|\rho_\lambda(D)f\|_q\le C\|f\|_q+C_\varepsilon\sum_{j\ge3}2^{-j\lambda}(1+j)\big(1+2^{j(\lambda(p)+\varepsilon)}\big)\|f\|_q\le C\|f\|_q,$$
if $\varepsilon<\lambda-\lambda(p)$. (The series of multipliers converges boundedly and pointwise, so the series of functions converges to $\rho_\lambda(D)f$ in $L^2$.) So $\rho_\lambda(D)$ is bounded on $L^q$, and by duality on $L^p$. $\square$

## 3. Theorem 2 from Theorem 1

**Theorem 3.1.** *Let $d\ge2$ and $1<p<p_2<p_c$, and suppose that the conclusion of Theorem 1 holds in $\mathbb R^d$ for the exponents $p$ and $p_2$. Then the conclusion of Theorem 2 holds for the exponent $p$.*

For $d\ge3$ and $1<p<p_\sharp$ (with $p_\sharp=p_1$ or $p_\sharp=p_c$; $p_1<p_c$ since $(d+1)^2<d(d+3)$) take $p_2=\frac12(p+p_\sharp)$. This is Theorem 2 in both versions.

Let $q=p'$; so $q>q_c>2$. Let $m$ be bounded and radial, and
$$H_k=\mathcal F^{-1}[\phi(|\cdot|)\,m(2^k\cdot)],\qquad\mathfrak B=\sup_{k\in\mathbb Z}\|H_k\|_p .$$
The operator $T_k$ with multiplier $\phi(2^{-k}|\xi|)m(\xi)$ has the kernel $2^{kd}H_k(2^k\cdot)$. We show $\|T_m\|_{p\to p}\le C\mathfrak B$ (3.1–3.4) and $\mathfrak B\le C\sup_{t>0}t^{d/p}\|T_m[\eta(t\cdot)]\|_p$ (3.5).

**3.1. Preparations.** *Scaling.* If $K\in L^r$ is radial, $r\in\{p,p_2\}$, and $\operatorname{supp}\hat K\subset\{\frac\mu4\le|\xi|\le4\mu\}$, $\mu>0$, then
$$\|K*f\|_r\le C\mu^{-d+\frac dr}\|K\|_r\|f\|_r, \tag{3.1}$$
by Theorem 1 for the annulus $\{\frac14\le|\xi|\le4\}$ and $K=\mu^dK'(\mu\,\cdot)$. In particular (with (3.1) for $K=H_k$, $\mu=1$, and dilation) $\|T_k\|_{q\to q}=\|T_k\|_{p\to p}\le C\mathfrak B$.

*The function $\psi$.* Fix a radial $\psi\in C_c^\infty(\mathbb R^d)$, supported in the unit ball, with $\hat\psi(\xi)=O(|\xi|^{2d})$ at $0$ and $\hat\psi\ne0$ on $\{\frac14\le|\xi|\le4\}$; for instance $\psi=\Delta^d[\chi_*(\Lambda\,\cdot)]$ with a radial $\chi_*\in C_c^\infty$ supported in the unit ball, $\int\chi_*=1$, and a large number $\Lambda$. For radial $H\in L^{p_2}$ and $g\in L^{p_2}$
$$\|\psi*H*g\|_{p_2}\le C\|H\|_{p_2}\|g\|_{p_2}. \tag{3.2}$$
Indeed, let $\tilde\phi\in C_c^\infty((\frac14,4))$ be $1$ on $\operatorname{supp}\phi$. Then $\psi*H*g=\sum_{\mu\in2^{\mathbb Z}}\mathcal F^{-1}[\phi(\frac{|\cdot|}\mu)\hat\psi]*(\tilde\phi(\frac{|D|}\mu)H)*g$. The $L^1$ norm of the first factor is that of $\mathcal F^{-1}[\phi(|\zeta|)\hat\psi(\mu\zeta)]$. The derivatives of $\hat\psi(\mu\zeta)$ of order $\le d+1\le2d$ on $\operatorname{supp}\phi$ are $O(\mu^{2d})$ for $\mu\le1$ and $O(\mu^{-2d})$ for $\mu\ge1$; so this norm is $\le C\min(\mu^{2d},\mu^{-2d})$. By (3.1) the norm of the sum is at most $C\sum_\mu\min(\mu^{2d},\mu^{-2d})\mu^{-d+d/p_2}\|H\|_{p_2}\|g\|_{p_2}$, and the series converges.

**3.2. Lemma (gain for large radii).** *There is $\delta>0$ such that for $L\ge1$, every radial $H\in L^p$ with $H=0$ in $\{|x|<L\}$ and every $g\in L^q$: $\ N_{q,L}(\psi*H*g)\le CL^{-\delta}\|H\|_p\|g\|_q$.*

*Proof.* By (F4) and since $\psi$ and $H$ are even, it suffices to show for bounded $g$ with compact support
$$\|\psi*H*g\|_p\le CL^{-\delta}\|H\|_p\,N_{p,L}(g). \tag{3.3}$$
We may assume that $H=H_0(|x|)$ is bounded with compact support (truncate; $g\in L^1$). *Exponent $p_2$:* by (3.2) and (F4) $\|\psi*H*g\|_{p_2}\le C\|H\|_{p_2}N_{p_2,L}(g)$. *Exponent $1$:* let $r\ge L$ and $W\in\mathcal D_L$. The function $\psi*\sigma_r*(g\mathbf 1_W)$ is supported in an annulus of volume $\le Cr^{d-1}L$. By (F6) $|\hat\psi(\xi)\hat\sigma_r(\xi)|\le Cr^{\frac{d-1}2}|\xi|^{-\frac{d-1}2}|\hat\psi(\xi)|\le Cr^{\frac{d-1}2}$. By Cauchy–Schwarz and Plancherel
$$\|\psi*\sigma_r*(g\mathbf 1_W)\|_1\le C(r^{d-1}L)^{\frac12}r^{\frac{d-1}2}\|g\mathbf 1_W\|_2=CL^{-\frac{d-1}2}\,r^{d-1}\,|W|\Big(⨍_W|g|^2\Big)^{1/2}.$$
Since $\psi*H*g=\int_L^\infty H_0(r)\,\psi*\sigma_r*g\,dr$, summation over $W$ and integration in $r$ give $\|\psi*H*g\|_1\le CL^{-\frac{d-1}2}\|H\|_1N_{1,L}(g)$. *Interpolation:* the map $(H_0,g)\mapsto\psi*H*g$ is bilinear, $H_0\in L^r([L,\infty),r'^{d-1}dr')$, and $N_{r,L}(g)$ is the norm in $L^r$ of the measure space $\mathcal D_L$ with the masses $|W|$ and with values in $L^2([0,1)^d)$ (after translation and dilation of $W$). (F7) gives (3.3) with $\delta=(1-\theta)\frac{d-1}2$, $\frac1p=1-\theta+\frac\theta{p_2}$. $\square$

**3.3. Lemma (small radii).** *Let $H\in L^p$ be radial, $L>0$ and $H^{<L}=H\mathbf 1_{\{|x|<L\}}$. Then $|\widehat{H^{<L}}(\xi)|\le C\|H\|_p|\xi|^{-d/q}$.*

*Proof.* $\widehat{H^{<L}}=\int_0^LH_0(r)\hat\sigma_r\,dr$. By (F6) and Hölder's inequality with respect to $r^{d-1}dr$ the modulus is at most $C\|H\|_p\big(\int_0^\infty(1+r|\xi|)^{-\frac{(d-1)q}2}r^{d-1}dr\big)^{1/q}=C\|H\|_p|\xi|^{-d/q}$; the integral converges because $q>q_c=\frac{2d}{d-1}$. $\square$

**3.4. The estimate $\|T_m\|\le C\mathfrak B$.** Let $\mathfrak B<\infty$ and $f\in\mathcal S_0(\mathbb R^d)$. Let $\chi_0\in C_c^\infty(\{\frac14<|\xi|<4\})$ with $\chi_0(\xi)=1$ on $\operatorname{supp}\phi(|\cdot|)$, and $f_k=(\chi_0/\hat\psi)(2^{-k}D)f$. For a function $K$ put $K^{[k]}=2^{kd}K(2^k\cdot)$. Then
$$F:=T_mf=\sum_kT_kf,\qquad T_kf=\psi^{[k]}*H_k^{[k]}*f_k .$$
Only finitely many terms are not $0$, and $F\in L^q$. Let $B$ be a ball with centre $x_B$ and radius $\varrho$, $x\in B$, $2^{-l}\le\varrho<2^{1-l}$, and $c_B=\sum_{k\le l}T_kf(x_B)$.

(a) $k\le l$: as in Section 2.2(a), these terms contribute at most $C\sup_k\mathsf M(T_kf)(x)$ to $⨍_B|F-c_B|$.

For $k>l$ let $L=2^{k-l}\ge2$ and split $H_k=H_k^{<L}+H_k^{\ge L}$ into the parts in $\{|x|<L\}$ and $\{|x|\ge L\}$.

(b) *Inner parts.* The kernel $\psi^{[k]}*(H_k^{<L})^{[k]}$ is supported in $\{|x|\le2^{-k}+2^{-l}\}\subset\{|x|\le2\varrho\}$. So on $B$ we can replace $f_k$ by $f_k\mathbf 1_{3B}$. By Lemma 3.3 the multiplier $a_k$ of this kernel satisfies $|a_k(\xi)|\le C\mathfrak B\,\omega(2^{-k}\xi)$ with $\omega(\xi)=|\hat\psi(\xi)||\xi|^{-d/q}\le C\min(|\xi|,|\xi|^{-1})$. So $\sum_k|a_k|\le C\mathfrak B$, and by the Cauchy–Schwarz inequality
$$\Big\|\sum_{k>l}a_k(D)(f_k\mathbf 1_{3B})\Big\|_2^2\le\int\Big(\sum_k|a_k|\Big)\Big(\sum_{k>l}|a_k||\widehat{f_k\mathbf 1_{3B}}|^2\Big)\le C\mathfrak B^2\int_{3B}\sum_k|f_k|^2 .$$
With $S^2=\sum_k|f_k|^2$ the inner parts contribute at most $C\mathfrak B\,\mathsf M(S^2)(x)^{1/2}$ to $⨍_B|F-c_B|$.

(c) *Outer parts.* Let $G_{k,\ell}=\psi^{[k]}*(H_k^{\ge2^\ell})^{[k]}*f_k$, $\ell\ge1$. By (F4) with $s=2^{-l}=2^{\ell-k}$ the outer part with $k=l+\ell$ contributes at most $C\mathsf A_{2^{\ell-k}}G_{k,\ell}(x)$. Lemma 3.2, applied after the dilation $x\mapsto2^{-k}x$, gives
$$\|\mathsf A_{2^{\ell-k}}G_{k,\ell}\|_q\le C\,N_{q,2^{\ell-k}}(G_{k,\ell})\le C2^{-\delta\ell}\mathfrak B\|f_k\|_q .$$

Together
$$F^\#(x)\le C\Big(\sum_k\mathsf M(T_kf)(x)^q\Big)^{1/q}+C\mathfrak B\,\mathsf M(S^2)(x)^{1/2}+C\sum_{\ell\ge1}\Big(\sum_k\mathsf A_{2^{\ell-k}}G_{k,\ell}(x)^q\Big)^{1/q}.$$
We take $L^q$ norms. First term: $\|T_kf\|_q\le C\mathfrak B\|a(2^{-k}D)f\|_q$ with a fixed $a\in C_c^\infty(\mathbb R^d\setminus0)$, and (F2). Second term: the maximal theorem on $L^{q/2}$ and $\|S\|_q\le C\|f\|_q$ by (F2). Third term: $\big(\sum_k\|f_k\|_q^q\big)^{1/q}\le C\|f\|_q$ by (F2), and $\sum_\ell2^{-\delta\ell}<\infty$. So $\|F^\#\|_q\le C\mathfrak B\|f\|_q$, and by (F1) $\|T_mf\|_q\le C\mathfrak B\|f\|_q$ for $f\in\mathcal S_0$. By duality $\|T_mf\|_p\le C\mathfrak B\|f\|_p$ for $f\in\mathcal S_0$, and by density for all $f\in L^2\cap L^p$.

**3.5. Arbitrary test functions.** Let $\eta\ne0$ be a Schwartz function. A change of variables gives
$$t^{d/p}\,\|T_m[\eta(t\,\cdot)]\|_p=\|\mathcal F^{-1}[m(t\,\cdot)\hat\eta]\|_p\qquad(t>0). \tag{3.4}$$
Let $\mathfrak B_1$ be the supremum over $t>0$. *Lower bound for $\|T_m\|$:* the left side of (3.4) is at most $t^{d/p}\|T_m\|\|\eta(t\cdot)\|_p=\|T_m\|\|\eta\|_p$. *Upper bound:* there is an open ball $B_0$ whose closure does not contain $0$ and on which $|\hat\eta|\ge c>0$. For every $\xi\ne0$ there are $u>0$ and $\mathsf O\in O(d)$ with $u\mathsf O\xi\in B_0$. By compactness there are finitely many $(u_i,\mathsf O_i)$ such that the open sets $\{\xi:u_i\mathsf O_i\xi\in B_0\}$ cover $\{\frac12\le|\xi|\le2\}$. With a partition of unity we get $a_i\in C_c^\infty(\mathbb R^d)$ with $\phi(|\xi|)=\sum_ia_i(\xi)\hat\eta(u_i\mathsf O_i\xi)$. As $m$ is radial, $m(2^k\xi)=m(2^ku_i^{-1}\,u_i\mathsf O_i\xi)$. So
$$H_k=\sum_i\mathcal F^{-1}[a_i]*\mathcal F^{-1}\big[(m(2^ku_i^{-1}\cdot)\hat\eta)(u_i\mathsf O_i\,\cdot)\big],\qquad\|H_k\|_p\le\sum_i\|\mathcal F^{-1}a_i\|_1\,u_i^{-d+\frac dp}\,\mathfrak B_1\le C\mathfrak B_1 .$$
Hence $\mathfrak B\le C\mathfrak B_1$ and $\|T_m\|_{p\to p}\le C\mathfrak B_1$. This proves Theorem 3.1. $\square$

## 4. Theorem 5 from Theorem 3

Let $d\ge2$ be such that $\mathrm{Sph}(s,d)$ holds for all $1\le s<p_c$; by Theorem 3 (version $p_\sharp=p_c$) this is so for $d\ge4$. Let $q_c<q<\infty$, $p=q'\in(1,p_c)$, $\alpha=\frac{d-1}2-\frac dq>0$. Note $e^{it\sqrt{-\Delta}}=E_t$. Let $\psi$ now be the function in the definition of $\mathrm{Sph}$; $\hat\psi=\hat\psi_\circ^2\ne0$ on $\{\frac18\le|\xi|\le8\}$. Fix a radial $\chi_0\in C_c^\infty(\{\frac14<|\xi|<4\})$ with $\chi_0=1$ on $\{\frac12\le|\xi|\le2\}$.

**4.1. Lemma (half-waves).** *If $1\le s\le2$ and $\mathrm{Sph}(s,d)$ holds, then for $R\ge1$ and $H\in L^s(\mathbb R^d\times[R,2R])$*
$$\Big\|\int_R^{2R}E_r\chi_0(D)H(\cdot,r)\,dr\Big\|_{L^s(\mathbb R^d)}\le CR^{(d-1)(\frac1s-\frac12)}\|H\|_{L^s(\mathbb R^d\times[R,2R])}. \tag{4.1}$$

*Proof.* Let $H$ be bounded with compact support. $\chi_0/\hat\psi\in C_c^\infty(\mathbb R^d\setminus0)$ is radial. By (F5) the kernel of $E_r(\chi_0/\hat\psi)(D)$ is $k_r(|x|)$ with $|k_r(v)|\le C_NR^{-\frac{d-1}2}(1+|v-r|)^{-N}$, $v\ge0$, $r\in[R,2R]$. So $E_r\chi_0(D)h=\int_0^\infty k_r(v)\,\psi*\sigma_v*h\,dv$, and the function on the left of (4.1) is
$$\int_0^\infty\!\!\int G(y,v)\,(\psi*\sigma_v)(\cdot-y)\,dy\,dv,\qquad G(y,v)=\int_R^{2R}k_r(v)H(y,r)\,dr .$$
*Part $v\ge1$.* By $\mathrm{Sph}(s,d)$ its norm is at most $C\big(\int\!\int_1^\infty|G(y,v)|^sv^{d-1}dv\,dy\big)^{1/s}$. For $r\in[R,2R]$ we have $v^{\frac{d-1}s}\le CR^{\frac{d-1}s}(1+|v-r|)^{d-1}$. So $v^{\frac{d-1}s}|G(y,v)|\le CR^{(d-1)(\frac1s-\frac12)}\int_R^{2R}(1+|v-r|)^{-2}|H(y,r)|dr$, and Young's inequality in $v$ gives the claim. *Part $v<1$.* Here $\|\psi*\sigma_v\|_1\le C$ and $|k_r(v)|\le C_NR^{-N}$, so the norm is at most $C_NR^{-N}\int_R^{2R}\|H(\cdot,r)\|_sdr\le C_NR^{1-N}\|H\|_s$. $\square$

By duality (all multipliers are even), with $s=p$ and $\frac1p-\frac12=\frac12-\frac1q$,
$$\|E_r\chi_0(D)g\|_{L^q(\mathbb R^d\times[R,2R])}\le CR^{(d-1)(\frac12-\frac1q)}\|g\|_q\qquad(R\ge1). \tag{4.2}$$

**4.2. Lemma (gain for averages).** *There is $\delta>0$ such that for $1\le L\le R$ and $g\in L^q(\mathbb R^d)$*
$$\Big(\int_R^{2R}N_{q,L}\big(E_r\chi_0(D)g\big)^q\,dr\Big)^{1/q}\le CL^{-\delta}R^{(d-1)(\frac12-\frac1q)}\|g\|_q . \tag{4.3}$$

*Proof.* By duality it is enough to show, for bounded $H$ with compact support in $\mathbb R^d\times[R,2R]$,
$$\Big\|\int_R^{2R}E_r\chi_0(D)H(\cdot,r)\,dr\Big\|_p\le CL^{-\delta}R^{(d-1)(\frac1p-\frac12)}\Big(\int_R^{2R}N_{p,L}(H(\cdot,r))^pdr\Big)^{1/p}. \tag{4.4}$$
*An exponent $s\in(p,p_c)$:* (4.1) and $\|H(\cdot,r)\|_s\le N_{s,L}(H(\cdot,r))$ give (4.4) for $s$ in place of $p$, with $\delta=0$. *Exponent $1$:* we claim, for $r\in[R,2R]$ and $h$ supported in $W\in\mathcal D_L$,
$$\|E_r\chi_0(D)h\|_1\le C(r^{d-1}L)^{\frac12}\|h\|_2 . \tag{4.5}$$
Let $x_W$ be the centre of $W$, and let $\mathcal A_0$ be the set where $||x-x_W|-r|\le4dL$, and $\mathcal A_i$, $i\ge1$, the set where $2^{i-1}4dL<||x-x_W|-r|\le2^i4dL$. As $L\le R\le r$, $|\mathcal A_0|\le Cr^{d-1}L$, and by Cauchy–Schwarz and Plancherel $\int_{\mathcal A_0}|E_r\chi_0(D)h|$ is bounded by the right side of (4.5). For $x\in\mathcal A_i$, $i\ge1$, and $y\in W$ we have $||x-y|-r|\ge2^iL$; by (F5) $|E_r\chi_0(D)h(x)|\le C_Nr^{-\frac{d-1}2}(2^iL)^{-N}\|h\|_1\le C_Nr^{-\frac{d-1}2}(2^iL)^{-N}L^{\frac d2}\|h\|_2$. Since $|\mathcal A_i|\le C r^{d-1}(2^iL)^d$, the integral over $\mathcal A_i$ is at most $C2^{-i}r^{\frac{d-1}2}\|h\|_2$ if $N\ge2d+1$. This proves (4.5). As $\|h\|_2=|W|^{\frac12}(⨍_W|h|^2)^{\frac12}$ and $|W|=L^d$, the right side of (4.5) is $Cr^{\frac{d-1}2}L^{-\frac{d-1}2}|W|(⨍_W|h|^2)^{\frac12}$. Summation over $W$ and integration in $r$ give (4.4) for the exponent $1$ with $\delta=\frac{d-1}2$. *Interpolation* (F7) of these two estimates gives (4.4): the exponent of $R$ is affine in $\frac1p$, and $\delta=(1-\theta)\frac{d-1}2$ with $\frac1p=1-\theta+\frac\theta s$. $\square$

**4.3. Proof of Theorem 5.** By density we may assume that $f\in\mathcal S$ and that $\hat f$ has compact support. Let $P_k=\phi(2^{-k}|D|)$ and $P_{\le0}=\sum_{k\le0}P_k$. We show
$$\Big(\int_1^2\|E_tf\|_q^q\,dt\Big)^{1/q}\le C\|P_{\le0}f\|_{q}^{*}+C\Big(\sum_{k\ge1}2^{k\alpha q}\|P_kf\|_q^q\Big)^{1/q}, \tag{4.6}$$
where $\|P_{\le0}f\|_q^*$ is the supremum over $t\in[1,2]$ of $\|E_tP_{\le0}f\|_q$.

*The right side of (4.6) is at most $C\|(I-\Delta)^{\alpha/2}f\|_q$.* For $k\le0$ and $t\in[1,2]$ the function $(e^{2\pi it2^k|\xi|}-1)\phi(|\xi|)$ has derivatives $O(2^k)$; so the kernel of $(E_t-1)P_k$ has $L^1$ norm $\le C2^k$. The multiplier of $P_{\le0}$ is in $C_c^\infty$. So $E_tP_{\le0}=P_{\le0}+\sum_{k\le0}(E_t-1)P_k$ is bounded on $L^q$, uniformly in $t\in[1,2]$, and $\|f\|_q\le C\|(I-\Delta)^{\alpha/2}f\|_q$ because $\alpha>0$ (Bessel potentials). For the second term let $g=(I-\Delta)^{\alpha/2}f$; as $q\ge2$, it is at most $\|(\sum_{k\ge1}|2^{k\alpha}P_k(I-\Delta)^{-\alpha/2}g|^2)^{1/2}\|_q\le C\|g\|_q$ by the Littlewood–Paley theorem; the multipliers $2^{k\alpha}\phi(2^{-k}|\xi|)(1+4\pi^2|\xi|^2)^{-\alpha/2}$, $k\ge1$, are $\phi(|\cdot|)$ times functions with uniformly bounded derivatives, dilated by $2^k$.

*High frequencies.* Let $u_k(\cdot,t)=E_tP_kf$, $k\ge1$, and $u=\sum_{k\ge1}u_k$ (a finite sum). Since $u_k(\cdot,t)=\big(E_{2^kt}\chi_0(D)g_k\big)(2^k\cdot)$ with $g_k=(P_kf)(2^{-k}\cdot)$, (4.2) and (4.3) with $R=2^k$ give after a change of variables, for $1\le\ell\le k$,
$$\|u_k\|_{L^q(\mathbb R^d\times[1,2])}\le C2^{k\alpha}\|P_kf\|_q,\qquad\Big(\int_1^2N_{q,2^{\ell-k}}(u_k(\cdot,t))^qdt\Big)^{1/q}\le C2^{-\delta\ell}2^{k\alpha}\|P_kf\|_q . \tag{4.7}$$
(The exponent of $2^k$ is $-\frac{d+1}q+(d-1)(\frac12-\frac1q)+\frac dq=\alpha$.)

Fix $t\in[1,2]$, a ball $B$ with centre $x_B$ and radius $\varrho$, $x\in B$, $2^{-l}\le\varrho<2^{1-l}$, and $c_B=\sum_{1\le k\le l}u_k(x_B,t)$.

(a) $1\le k\le l$: by (F3) these terms contribute at most $C\sup_{k\ge1}\mathsf M(u_k(\cdot,t))(x)$ to $⨍_B|u(\cdot,t)-c_B|$.

(b) $l\ge0$ and $k>l$: put $\ell=k-l$, $1\le\ell\le k$. By (F4) $⨍_B|u_k(\cdot,t)|\le C\mathsf A_{2^{\ell-k}}(u_k(\cdot,t))(x)$. These terms contribute at most $C\sum_{\ell\ge1}\sup_{k\ge\ell}\mathsf A_{2^{\ell-k}}(u_k(\cdot,t))(x)$.

(c) $l<0$ and $k\ge1$. Then $\varrho\ge2$, hence $t\le\varrho$. We have $u_k=E_t\chi_0(2^{-k}D)P_kf$. The part with $P_kf\mathbf 1_{6B}$ has $L^2$ norm $\le C\|P_kf\mathbf 1_{6B}\|_2$. For $z\in B$ and $y\notin6B$ we have $|z-y|\ge5\varrho$, so $||z-y|-t|\ge\frac12|z-y|$, and by (F5), rescaled, the kernel of $E_t\chi_0(2^{-k}D)$ at $z-y$ is at most $C2^{kd}(2^k|z-y|)^{-d-1}$; so the part with $P_kf\mathbf 1_{(6B)^c}$ is at most $C\mathsf M(P_kf)(x)$ on $B$. Hence $⨍_B|u_k(\cdot,t)|\le C\mathsf M(|P_kf|^2)(x)^{1/2}$.

Together
$$u(\cdot,t)^\#(x)\le C\sup_{k\ge1}\mathsf M(u_k(\cdot,t))(x)+C\sum_{\ell\ge1}\sup_{k\ge\ell}\mathsf A_{2^{\ell-k}}(u_k(\cdot,t))(x)+C\sum_{k\ge1}\mathsf M(|P_kf|^2)(x)^{1/2}.$$
Take the norm in $L^q(\mathbb R^d\times[1,2])$ and estimate the suprema by $\ell^q$ sums. By the maximal theorem, (F4) and (4.7) the first two terms are at most $C\big(1+\sum_\ell2^{-\delta\ell}\big)\big(\sum_{k\ge1}2^{k\alpha q}\|P_kf\|_q^q\big)^{1/q}$. The third one is at most $C\sum_{k\ge1}\|P_kf\|_q\le C\big(\sum_{k\ge1}2^{-k\alpha p}\big)^{1/p}\big(\sum_{k\ge1}2^{k\alpha q}\|P_kf\|_q^q\big)^{1/q}$, and $\alpha>0$. By (F1) for each $t$, $\|u\|_{L^q(\mathbb R^d\times[1,2])}\le C\|u^\#\|_{L^q(\mathbb R^d\times[1,2])}$. This proves (4.6) and Theorem 5. $\square$

## 5. Theorem 4 from Theorem 3

[To be completed after the check of the source.] Let $d\ge4$, $1<p<p_c$, $\lambda=\lambda(p)$. Choose $p_1'\in(p,p_c)$. By Theorem 3 $\mathrm{Sph}(p_1',d)$ holds, and [HNS2, Corollary 1.3] gives the claim. $\square$

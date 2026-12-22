Curated by Paata Ivanisvili

# The set of boundary points near which a harmonic function changes sign: finite $(d-2)$-measure under the square Dini condition, quadratic dependence of the dimension on the Lipschitz constant

- **Problem.** Follow-up to N099 (catalog P132-Q1); converse direction to `targets/boundary-sign-change-lipschitz` (constructor report of the same day). There: for every modulus $\omega$ with $\int_0^1\omega^2\frac{dr}r=\infty$ there is a $C^{1,\omega}$ domain and a harmonic $h$ with bounded doubling index, zero on the boundary, such that the set $\mathcal Z(h)$ of boundary points near which $h$ changes sign is not of $\sigma$-finite $\mathcal H^{d-2}$ measure; and for every small $\tau$ a domain with Lipschitz constant $\tau$ with $\dim\mathcal Z(h)\ge d-2+c\tau^2$. Here both statements are shown to be sharp.
- **Time (PT).** Tuesday 22 December 2026, 03:32–04:07.
- **STATUS: PROVED (constructor's proof, not yet audited).** One external theorem is used for the measure bound: the discrete rectifiable Reifenberg theorem of Naber and Valtorta [NV, Theorem 3.4]; for rectifiability also [AT, Corollary 1.3].
- **Not claimed.** Dependence of the constants on the doubling index; anything about points with infinite doubling index; variable coefficients.

## Claims

> **Setting.** $d\ge3$, $y=(y',y_d)$, $\Omega\subset\mathbb R^d$ a domain with
> $$\Omega\cap B_1=\{y\in B_1:y_d>f(y')\},\qquad f:\{|y'|<1\}\to\mathbb R\ \text{Lipschitz},\ f(0)=0 .$$
> $h\in C(\overline\Omega)$, $h\not\equiv0$, is harmonic in $\Omega$ and $h=0$ on $\partial\Omega\cap B_1$. $H_h(p,r)=\int_{B(p,r)\cap\Omega}h^2$, $N_h(p,r)=\log\frac{H_h(p,2r)}{H_h(p,r)}$,
> $$\mathcal Z(h)=\{p\in\partial\Omega\cap B_{1/4}:\ h\text{ has a zero in }\Omega\cap B(p,r)\text{ for every }r>0\}.$$
> $\mathcal N(E,t)$ is the least number of balls of radius $t$ that cover $E$. We say that $\Omega$ is *square Dini* if $f\in C^1$ and
> $$|\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|),\quad\omega\ \text{nondecreasing},\quad\int_0^1\omega(r)^2\,\frac{dr}r<\infty .$$
>
> **Theorem 1.** Let $\Omega$ be square Dini and suppose that $S(h):=\sup\{N_h(p,r):p\in\partial\Omega\cap B_{1/4},0<r<\frac1{16}\}<\infty$. Then there is $C<\infty$ with
> $$\mathcal N(\mathcal Z(h)\cap B_{1/8},t)\le C\,t^{-(d-2)}\qquad(0<t<1).$$
> In particular $\mathcal H^{d-2}(\mathcal Z(h)\cap B_{1/8})<\infty$. Moreover $\mathcal Z(h)\cap B_{1/8}$ is $(d-2)$-rectifiable.
>
> **Theorem 2.** Let $\Omega$ be square Dini, $h$ arbitrary. Let $\mathcal B(h)$ be the set of $p\in\partial\Omega\cap B_{1/4}$ with $\sup_{0<r<1/16}N_h(p,r)=\infty$. Then $\mathcal Z(h)\setminus\mathcal B(h)$ is a countable union of sets of finite $\mathcal H^{d-2}$ measure, and it is $(d-2)$-rectifiable.
>
> **Theorem 3.** For every $\Lambda<\infty$ there are $\tau_\Lambda>0$ and $C_\Lambda<\infty$, depending only on $d$ and $\Lambda$, such that: if $\operatorname{Lip}f\le\tau\le\tau_\Lambda$ and $N_h(p,r_0)\le\Lambda$ for all $p\in\partial\Omega\cap B_{1/4}$ and one $r_0\in(0,2^{-10}]$, then
> $$\overline{\dim}_M\bigl(\mathcal Z(h)\cap B_{1/8}\bigr)\le d-2+C_\Lambda\,\tau^2 .$$

**Corollary 4 (with the companion report).** Let $\omega$ be a modulus of continuity ($\omega$ nondecreasing, $\omega(r)/r$ nonincreasing, $\omega(0+)=0$). The following are equivalent: (a) $\int_0^1\omega^2\frac{dr}r<\infty$; (b) $\mathcal H^{d-2}(\mathcal Z(h)\cap B_{1/8})<\infty$ for all $\Omega$ with modulus $\omega$ and all $h$ with $S(h)<\infty$; (c) the same with "$\sigma$-finite". The order $\tau^2$ in Theorem 3 is optimal.

(*Remarks.* $S(h)<\infty$ is automatic if $\omega(r)\le\frac{c_d}{\log(1/r)}$ for small $r$, by `targets/boundary-doubling-modulus`. For Dini domains the finiteness of the measure is known [KZ1]; that theorem concerns the larger set $\{h=0,\nabla h=0\}$, for which the Dini condition is sharp [KZ2].)

## 0. Idea

At a point $p$ of $\mathcal Z(h)$ with finite doubling index the function $h$ is, at small scales, close to homogeneous harmonic polynomials $P_{p,r}$ of one degree $m\ge2$, odd with respect to the tangent plane. The distance $D(p,r)$ to these polynomials satisfies a linear recursion with the flatness $\theta(r)$ of the boundary as forcing term; so $D(p,\cdot)$ is square summable over dyadic scales if $\theta$ is. (The polynomials themselves may turn; this is a first order effect and it is not summable.) If $q$ is a second point of the same degree at distance $\le r$, then comparison of the homogeneous parts of degree $m-1$ of $P_{p,r}(q-p+\cdot)$ and $P_{q,r}$ gives $|(q-p)\cdot\nabla P_{p,r}|\lesssim D$, so $q$ is within $C\,D\,r$ of a $(d-2)$-plane that depends only on $p$ and $r$. This is a bound for Jones' $\beta$-numbers, and the Reifenberg type theorem of Naber and Valtorta bounds the number of points of degree $m$. Points whose degree drops below $m$ at some scale are treated by induction on $m$. In Theorem 3 $\theta=\tau$ at all scales; then the Reifenberg theorem can be applied to blocks of $\approx\tau^{-2}$ scales, with a loss of a constant factor in each block.

## 1. Conventions, quoted results, the basic hypothesis

$k:=d-2\ge1$. $C\ge1$, $c>0$ depend only on $d$ and on the integer $m$ in question, and may change from line to line; other dependences are indicated. "Dyadic" always means: of the form $2^{-i}R$, $i\ge0$, for the $R$ in question; $\mathcal D=\{2^{-i}R:i\ge0\}$. Functions that vanish on a part of $\partial\Omega$ are extended by $0$ across it. $M_h(p,r)=\sup_{B(p,r)\cap\Omega}|h|$. For a unit vector $\nu$ let $\nu^\perp$ be the hyperplane orthogonal to it, and let $\mathcal P_l(\nu)$ be the space of homogeneous harmonic polynomials of degree $l$ on $\mathbb R^d$ that are odd under the reflection in $\nu^\perp$; so they vanish on $\nu^\perp$.

**Hypothesis (F).** Let $x\in\partial\Omega$, $R>0$, $\theta:(0,64R]\to[0,\frac1{10}]$ nondecreasing. (F) says: $h\in C(\overline\Omega)$, $h\not\equiv0$, is harmonic in $\Omega$, $h=0$ on $\partial\Omega\cap B(x,65R)$, and for every $p\in\partial\Omega\cap B(x,R)$ there is a unit vector $\nu_p$ such that for all $0<s\le64R$
$$\Omega\cap B(p,s)=\{p+z+\lambda\nu_p:\ z\perp\nu_p,\ \lambda>g(z)\}\cap B(p,s),\qquad g(0)=0,\ \operatorname{Lip}g\le\theta(s).$$
(Of course $g=g_{p,s}$; the vector $\nu_p$ does not depend on $s$.)

Two examples. (i) $\operatorname{Lip}f\le\tau$: $\nu_p=e_d$, $\theta\equiv\tau$. (ii) $f\in C^1$ with modulus $\omega$ and $|\nabla f|\le L$: $\nu_p$ the unit normal at $p$, $\theta(s)=2\omega(2s)$, if $\partial\Omega\cap B(x,R)\subset B_{1/4}$, $65R\le\frac18$ and $\omega(128R)\le\min(\frac1{4(1+L)},\frac1{20})$ (`boundary-doubling-modulus`, Lemma 1.1). In (i) we also need $B(x,65R)\subset B_1$.

**Quoted results.** Let $\mu_l=(2l+1+d)\log2$, $l\ge1$; for a homogeneous function of degree $l$ in a half-space $N=(2l+d)\log2=\mu_l-\log2$.
- **(Q1)** (`boundary-singular-set-dimension`, Lemma 2.2.) There are $\vartheta,\tau_1>0$: under (F) with $\theta\le\tau_1$, if $p\in\partial\Omega\cap B(x,R)$, $r\le R$ and $N_h(p,r)\le\mu_1$, then $h$ has no zero in $\Omega\cap B(p,\vartheta r)$.
- **(Q2)** (`boundary-doubling-modulus`, Lemma 4.) Under (F), if $\theta\le\tau$, $\tau(1+\mu_l)\le c_1(d)$, $p\in\partial\Omega\cap B(x,R)$, $r\le R$ and $N_h(p,r)\le\mu_l-\frac12$, then $N_h(p,2^{-i}r)\le\mu_l$ for all $i\ge0$.
- **(NV)** [NV, Theorem 3.4]. Let $1\le k<d$. There are $\delta_{NV}>0$ and $C_{NV}$ depending on $d$: let $\{B(x_j,r_j)\}$ be a finite family of disjoint balls in $B_2\subset\mathbb R^d$, $\mu=\sum_jr_j^k\delta_{x_j}$, and for $r>0$ let $\beta_\mu(z,r)^2=\inf_Lr^{-k-2}\int_{B(z,r)}\operatorname{dist}(y,L)^2d\mu(y)$ ($L$ runs over the $k$-dimensional affine planes). If $\int_{B(z,r)}\int_0^r\beta_\mu(y,s)^2\frac{ds}sd\mu(y)\le\delta_{NV}^2r^k$ for all balls $B(z,r)\subset B_2$, then $\sum_{x_j\in B_1}r_j^k\le C_{NV}$. (In [NV] $\mu$ has the factor $\omega_k=|B_1^k|$, which only changes $\delta_{NV}$; the condition is only needed for balls of not too small mass, and $\beta_\mu$ is replaced by $0$ if the mass is small. A stronger statement, with a complete proof, is the theorem "Discrete Reifenberg" in [ENV].)

As in the companion reports, by subharmonicity of $h^2$,
$$M_h(p,r)^2\le Cr^{-d}H_h(p,2r),\qquad H_h(p,r)\le Cr^dM_h(p,r)^2\qquad(p\in\partial\Omega\cap B(x,R),\ r\le R).\tag{1.1}$$

**Hypothesis $(H_m)$, $m\ge1$, for $(x,R,t)$, $0<t\le R$ dyadic.** (F) holds with
$$\theta\le\tau_m,\qquad\int_t^{64R}\theta(s)^2\frac{ds}s\le\tau_m^2,\tag{1.2}$$
and $N_h(p,s)\le\mu_m$ for all $p\in\partial\Omega\cap B(x,R)$ and all $s\in\mathcal D$. Here $\tau_m>0$ is a small constant, depending only on $d,m$, that is decreased finitely many times below; $\tau_m\le\tau_{m-1}$. If $(H_m)$ holds for $(x,R,t)$, $y\in\partial\Omega\cap B(x,R)$, $R'\in\mathcal D$, $R'\ge t$ and $B(y,R')\subset B(x,R)$, then $(H_m)$ holds for $(y,R',t)$.

$\mathcal Z=\mathcal Z(h)$ denotes in Sections 1–6 the set of all $p\in\partial\Omega\cap B(x,R)$ in every neighbourhood of which $h$ has zeros in $\Omega$.

## 2. Stopping scales and the linear estimate

*In Sections 2–5 $m\ge2$ is fixed.* Assume (F) with $\theta\le\tau_m$, and let $p\in\partial\Omega\cap B(x,R)$ with $N_h(p,s)\le\mu_m$ for all $s\in\mathcal D$; we call such points *$m$-points*. Let
$$r_p=\min\{r\in\mathcal D:\ N_h(p,s)>\mu_{m-1}-\tfrac12\ \text{ for all }s\in\mathcal D,\ s\ge r\};$$
$r_p=0$ if the inequality holds for all $s\in\mathcal D$, and $r_p=2R$ if $N_h(p,R)\le\mu_{m-1}-\frac12$. By (Q2) with $l=m-1$, $r=\frac{r_p}2$,
$$\text{if }r_p>0:\qquad N_h(p,s)\le\mu_{m-1}\quad\text{for all }s\in\mathcal D,\ s\le\tfrac{r_p}2 .\tag{2.1}$$
On $[r_p,R]$ the index lies in $(\mu_{m-1}-\frac12,\mu_m]$. By (1.1), for $r\le r'$ in $\mathcal D$, writing $M=M_h(p,\cdot)$,
$$M(r')\le C\Bigl(\frac{r'}r\Bigr)^{m+\frac12}M(r);\qquad M(r')\ge c\Bigl(\frac{r'}r\Bigr)^{m-\frac78}M(r)\ \text{ if }r\ge r_p .\tag{2.2}$$
(The second exponent: $\frac12\bigl(2m-1-\frac1{2\log2}\bigr)=m-0.8606\ldots$.) For an $m$-point $p$ and $r\in\mathcal D$ put
$$D(p,r)=\inf_{P\in\mathcal P_m(\nu_p)}\ \frac{\sup_{x\in B_r,\ p+x\in\Omega}|h(p+x)-P(x)|}{M_h(p,r)}\in[0,1].$$

**Lemma 2.1.** There are $\alpha\in(0,1)$ and $C$, depending on $d,m$, such that, if $\tau_m$ is small, for every $m$-point $p$ and $r\in\mathcal D$, $r_p\le r\le R$:
$$D(p,r)\le C\Bigl[\sum_{s\in\mathcal D,\,s\ge r_p}\min\Bigl(\frac rs,\frac sr\Bigr)^\alpha\theta(s)+\Bigl(\frac rR\Bigr)^\alpha+\Bigl(\frac{r_p}r\Bigr)^\alpha\Bigr].$$

*Proof.* Let $p=0$, $\nu_p=e_d$, $G_r=\Omega\cap B_r$, $\mathcal Q=\bigoplus_{l=1}^m\mathcal P_l(e_d)$. For $r\in\mathcal D$ let $Q_r\in\mathcal Q$ minimize $\mathbf e(r)=\sup_{G_r}|h-Q_r|$, and $\mathbf E(r)=\mathbf e(r)/M(r)\le1$. Since $G_r$ contains a ball of radius $\frac r4$ and $\mathcal Q$ has finite dimension, $\sup_{B_r}|Q_r|\le C\sup_{G_r}|Q_r|\le CM(r)$. Let $\lambda=2^{-n}$, $n=n(d,m)$ to be chosen.

*Step 1: $\mathbf E(\lambda r)\le\frac12\mathbf E(r)+C_\lambda\theta(r)$.* Let $w=h-Q_r$ in $G_r$. On $\partial\Omega\cap B_r$ we have $|w|=|Q_r|\le|x_d|\sup_{B_r}|\nabla Q_r|\le C\theta(r)M(r)$. Let $w_1$ be the bounded harmonic function in $G_r$ with boundary values $w$ on $\partial B_r\cap\Omega$ and $0$ on $\partial\Omega\cap B_r$. (Here and below the boundary values of bounded harmonic functions may be discontinuous on a set of finite $\mathcal H^{d-2}$ measure; the maximum principle holds, since such a set has capacity zero.) Then $|w-w_1|\le C\theta(r)M(r)$, $|w_1|\le\mathbf e(r)$, and, if $\tau_m$ is small, by comparison with positive homogeneous functions in circular cones that are slightly larger than a half-space
$$|w_1(x)|\le C\,\mathbf e(r)\Bigl(\frac{\operatorname{dist}(x,\partial\Omega)}r\Bigr)^{1/2}\qquad(x\in G_{3r/4}).$$
We extend $w_1$ by $0$. Let $v$ be the bounded harmonic function in the half-ball $\{|x|<\frac r2,x_d>0\}$ with $v=0$ for $x_d=0$ and $v=w_1$ on the spherical part. There $|w_1|\le C\mathbf e(r)\bigl((x_d/r)^{1/2}+\theta(r)^{1/2}\bigr)$; since $x_d^{1/2}$ is superharmonic for $x_d>0$, this bound holds for $v$ in the half-ball. We compare $v$ and $w_1$ on $U=G_{r/2}\cap\{x_d>0\}$: on the spherical part of $\partial U$ they are equal; on the rest of $\partial U$ either $v=0$ and $\operatorname{dist}(x,\partial\Omega)\le\theta(r)r$, or $w_1=0$ and $0<x_d\le\theta(r)r$. So $|w_1-v|\le C\mathbf e(r)\theta(r)^{1/2}$ in $U$. The odd extension of $v$ is harmonic in $B_{r/2}$ and bounded by $\mathbf e(r)$; let $V\in\mathcal Q$ be the sum of its homogeneous terms of degree $\le m$; then $|v-V|\le C(|x|/r)^{m+1}\mathbf e(r)$ for $|x|\le\frac r4$. For $x\in G_{\lambda r}$ with $x_d>0$ we get
$$|h-(Q_r+V)|\le C\theta(r)M(r)+C\theta(r)^{1/2}\mathbf e(r)+C\lambda^{m+1}\mathbf e(r),\tag{2.3}$$
and for $x\in G_{\lambda r}$, $x_d\le0$, the same bound holds, because there $|w_1|\le C\mathbf e(r)\theta(r)^{1/2}$ and $|V|\le C\theta(r)\mathbf e(r)$. So $\mathbf e(\lambda r)$ is at most the right side of (2.3), with $C$ independent of $\lambda$. By (2.2) $M(\lambda r)\ge c\lambda^{m+1/2}M(r)$. Hence $\mathbf E(\lambda r)\le C_3\lambda^{1/2}\mathbf E(r)+C_\lambda\theta(r)+C_\lambda\theta(r)^{1/2}\mathbf E(r)$. Choose $\lambda$ with $C_3\lambda^{1/2}\le\frac14$, and then $\tau_m$ with $C_\lambda\tau_m^{1/2}\le\frac14$.

*Step 2: the lower degrees.* Let $Q_r=\sum_{l=1}^mQ_{r,l}$, $Q_{r,l}\in\mathcal P_l(e_d)$, and $\mathbf a(r)=\sum_{l<m}\sup_{B_r}|Q_{r,l}|/M(r)$; $\mathbf a(r)\le C$. *Claim: if $\lambda r\ge r_p$, then $\mathbf a(r)\le\frac12\mathbf a(\lambda r)+C_\lambda(\mathbf E(r)+\mathbf E(\lambda r))$.* On $G_{\lambda r}$ we have $|Q_r-Q_{\lambda r}|\le\mathbf e(r)+\mathbf e(\lambda r)\le(\mathbf E(r)+\mathbf E(\lambda r))M(r)$, so $\sup_{B_{\lambda r}}|Q_{r,l}-Q_{\lambda r,l}|\le C(\mathbf E(r)+\mathbf E(\lambda r))M(r)$. By homogeneity $\sup_{B_r}|Q_{r,l}|=\lambda^{-l}\sup_{B_{\lambda r}}|Q_{r,l}|$. With $M(r)\ge c\lambda^{-(m-7/8)}M(\lambda r)$ from (2.2) we get, for $l\le m-1$,
$$\frac{\sup_{B_r}|Q_{r,l}|}{M(r)}\le C_4\lambda^{m-\frac78-l}\,\frac{\sup_{B_{\lambda r}}|Q_{\lambda r,l}|}{M(\lambda r)}+C_\lambda(\mathbf E(r)+\mathbf E(\lambda r)),\qquad\lambda^{m-\frac78-l}\le\lambda^{1/8}.$$
We choose $\lambda$ so small that also $C_4\lambda^{1/8}\le\frac12$ (before the choice of $\tau_m$).

*Step 3.* Let $2^{-1}=\lambda^{\alpha}$. Iterating Step 1 from the scale $\lambda^{-i}r$, $i$ maximal with $\lambda^{-i}r\le R$, down to $r$ we get $\mathbf E(r)\le C(\frac rR)^\alpha+C\sum_{i\ge1,\lambda^{-i}r\le R}\lambda^{i\alpha}\theta(\lambda^{-i}r)$. Iterating Step 2 from $r$ down to the last scale $\lambda^jr\ge r_p$ we get $\mathbf a(r)\le C(\frac{r_p}r)^\alpha+C\sum_{i\ge0,\lambda^ir\ge r_p}\lambda^{i\alpha}\mathbf E(\lambda^ir)$. We insert the first bound into the second; the sums over the intermediate scale converge geometrically, and $\sum_{i\ge0}\lambda^{i\alpha}(\lambda^ir/R)^\alpha\le C(r/R)^\alpha$. Finally $D(p,r)\le\mathbf E(r)+\mathbf a(r)$, because $|h-Q_{r,m}|\le\mathbf e(r)+\sum_{l<m}|Q_{r,l}|$ on $G_r$. $\square$

**Corollary 2.2.** Let $(1.2)$ hold and $t\le r_1\le r_2\le R$ in $\mathcal D$, $r_1\ge r_p$, $p$ an $m$-point. Then
$$\sum_{r\in\mathcal D,\,r_1\le r\le r_2}\bigl(D(p,r)^2+\theta(r)^2\bigr)\le C\Bigl[\tau_m^2+\Bigl(\frac{r_2}R\Bigr)^{2\alpha}+\Bigl(\frac{r_p}{r_1}\Bigr)^{2\alpha}\Bigr].$$

*Proof.* By Schur's test $\sum_{r\ge r_1}\bigl(\sum_s\min(\frac rs,\frac sr)^\alpha\theta(s)\bigr)^2\le C\sum_{s\in\mathcal D}\min(1,\frac s{r_1})^\alpha\theta(s)^2$. For $s\ge t$ use $\theta(s)^2\le\frac1{\log2}\int_s^{2s}\theta^2\frac{d\sigma}\sigma$ and (1.2). For $s<t\le r_1$ use $\theta(s)\le\theta(t)$ and sum the geometric series. $\square$

## 3. Points of the same degree are close to a $(d-2)$-plane

**Lemma 3.1.** Let $p$ be an $m$-point, $r\in\mathcal D$, $4r\le R$. There is a $k$-dimensional affine plane $L(p,r)$ through $p$ such that for every $m$-point $q\in B(p,r)$
$$\operatorname{dist}(q,L(p,r))\le C\,r\,\bigl(D(p,4r)+D(q,2r)+\theta(4r)\bigr).\tag{3.1}$$

*Proof.* If $D(p,4r)+D(q,2r)\ge\frac14$ there is nothing to prove, whatever $L(p,r)\ni p$ is. So assume $D(p,4r)<\frac14$ and let $P\in\mathcal P_m(\nu_p)$ attain $D(p,4r)$; it depends only on $p,r$. Let $M=M_h(p,4r)$; so $\frac12M\le\sup_{B_{4r}}|P|\le CM$. Let $q$ be an $m$-point as in the lemma, $D(q,2r)<\frac14$, and let $Q\in\mathcal P_m(\nu_q)$ attain $D(q,2r)$. Put $v=q-p$ and $\Delta=D(p,4r)+D(q,2r)$. For $|x|\le2r$, $q+x\in\Omega$ we have $|v+x|\le3r$ and
$$|P(v+x)-Q(x)|\le|P(v+x)-h(q+x)|+|h(q+x)-Q(x)|\le D(p,4r)M+D(q,2r)M_h(q,2r)\le\Delta\,M,$$
since $B(q,2r)\subset B(p,4r)$. The set of these $x$ contains a ball of radius $\frac r2$, so the polynomial $x\mapsto P(v+x)-Q(x)$ of degree $\le m$ is bounded by $C\Delta M$ on $B_r$, and so are its homogeneous parts. Since $P(v+x)=\sum_j\frac1{j!}(v\cdot\nabla)^jP(x)$ and $Q$ is homogeneous of degree $m$, its part of degree $m-1$ is $(v\cdot\nabla)P$. Thus $\sup_{B_r}|(v\cdot\nabla)P|\le C\Delta M$. Let $v=v_T+v_\nu\nu_p$, $v_T\perp\nu_p$. By (F) in $B(p,2r)$, $|v_\nu|\le\theta(2r)r$, and $\sup_{B_r}|\nabla P|\le CM/r$. Hence
$$\sup_{B_r}|(v_T\cdot\nabla)P|\le C(\Delta+\theta(2r))M.\tag{3.2}$$
Consider the quadratic form $\mathbf q(e)=\int_{\partial B_1}|(e\cdot\nabla)P|^2dS$, $e\in\nu_p^\perp$. Let $\xi$ be a unit eigenvector for its largest eigenvalue $\mathbf q(\xi)$; then $\mathbf q(e)\ge\mathbf q(\xi)(e\cdot\xi)^2$. We have $\mathbf q(\xi)\ge c\,(\sup_{B_1}|P|)^2$: by compactness it suffices that no $P\in\mathcal P_m(\nu_p)\setminus\{0\}$ satisfies $(e\cdot\nabla)P=0$ for all $e\in\nu_p^\perp$; such a $P$ would be a multiple of $(x\cdot\nu_p)^m$, which is not harmonic for $m\ge2$. By homogeneity (3.2) gives $|v_T\cdot\xi|\le Cr(\Delta+\theta(2r))$. Let $L(p,r)=p+\{e\in\nu_p^\perp:e\cdot\xi=0\}$, of dimension $d-2$. Then $\operatorname{dist}(q,L(p,r))\le|v_T\cdot\xi|+|v_\nu|$. (If $D(p,4r)\ge\frac14$, let $L(p,r)$ be any $k$-plane through $p$.) $\square$

## 4. Packing

**Lemma 4.1.** There are $\kappa,\kappa_0\in(0,\frac1{64})$, powers of $2$, depending on $d,m$, and $C_5$ depending only on $d$, such that, if $\tau_m$ is small, the following holds. Let (F), (1.2) hold, let $t\le\rho_0\le\kappa_0R$ in $\mathcal D$, and let $\{B(p_i,r_i)\}$ be a finite family of disjoint balls, $p_i\in\partial\Omega\cap B(x,\frac R2)$ $m$-points, $r_i\in\mathcal D$, $t\le r_i\le\rho_0$, $r_{p_i}\le\kappa r_i$. Then for every ball $B(z,\rho_0)$
$$\sum_{p_i\in B(z,\rho_0)}r_i^k\le C_5\,\rho_0^k .$$

*Proof.* Let $\delta_0^2=\sup_i\sum\{D(p_i,s)^2+\theta(s)^2:s\in\mathcal D,r_i\le s\le16\rho_0\}$. By Corollary 2.2 $\delta_0^2\le C(\tau_m^2+\kappa_0^{2\alpha}+\kappa^{2\alpha})$, which is as small as we like by the choice of $\kappa,\kappa_0$ and $\tau_m$. We show by induction on $r=2^{-l}\rho_0$, starting with small $r$:
$$\Sigma(z,r):=\sum\{r_i^k:p_i\in B(z,r),\ r_i\le r\}\le C_{NV}\,r^k\quad\text{for all }z\in\mathbb R^d.\tag{4.1}$$
If $r<\min r_i$ the sum is empty. Assume (4.1) for all radii $2^{-l}\rho_0<r$. Then for all $z$ and all $s\in\{2^j\rho_0:j\in\mathbb Z\}$, $s\le16r$,
$$\Sigma'(z,s):=\sum\{r_i^k:p_i\in B(z,s),r_i<s\}\le C_6s^k,\qquad C_6=C(d)(1+C_{NV}).\tag{4.2}$$
Indeed, for $s<r$ this is (4.1); for $r\le s\le16r$ cover $B(z,s)$ by $C(d)$ balls of radius $\frac r2$; the points with $r_i\le\frac r2$ are counted by (4.1), and there are at most $C(d)$ points in $B(z,s)$ with $\frac r2<r_i<s$, because the balls $B(p_i,r_i)$ are disjoint.

Fix $z$ and let $I=\{i:p_i\in B(z,r),r_i\le r\}$, $\mu=\sum_{i\in I}r_i^k\delta_{p_i}$. The balls $B(p_i,r_i)$, $i\in I$, lie in $B(z,2r)$. We verify the hypothesis of (NV), scaled to $B(z,2r)$, for a ball $B(z',\varrho)\subset B(z,2r)$. If $s\le r_i$, then $B(p_i,s)$ contains no other point $p_j$ (disjoint balls), so $\beta_\mu(p_i,s)=0$. If $s>r_i$, then all $p_j\in B(p_i,s)$ satisfy $r_j<s$. Let $r_i<s\le\varrho\,(\le2r)$ and let $\bar s\in\mathcal D$, $s\le\bar s<2s$. Then Lemma 3.1 for $p_i$, $\bar s$ gives
$$\beta_\mu(p_i,s)^2\le s^{-k-2}\int_{B(p_i,s)}\operatorname{dist}(y,L(p_i,\bar s))^2d\mu(y)\le C\bar s^{-k}\sum_{j\in I,\,p_j\in B(p_i,\bar s),\,r_j<\bar s}r_j^k\bigl[D(p_i,4\bar s)^2+D(p_j,2\bar s)^2+\theta(4\bar s)^2\bigr].$$
We multiply by $r_i^k$, integrate over $\frac{ds}s$ and sum over $i\in I$ with $p_i\in B(z',\varrho)$, $r_i<\varrho$. For the terms with $D(p_i,\cdot)$ and $\theta$ we use (4.2) for the sum over $j$; for the terms with $D(p_j,\cdot)$ we first sum over $i$ with (4.2) (note $r_i<\bar s$, $p_i\in B(p_j,\bar s)$). We get
$$\int_{B(z',\varrho)}\int_0^\varrho\beta_\mu(y,s)^2\frac{ds}sd\mu(y)\le C\,C_6\,\delta_0^2\sum\{r_j^k:p_j\in B(z',3\varrho),\ r_j<2\varrho\}\le C\,C_6^2\,\delta_0^2\,\varrho^k ,$$
by (4.2) with a radius between $3\varrho$ and $6\varrho\le12r$. If $\delta_0$ is small, this is at most $\delta_{NV}^2\varrho^k$, and (NV) gives (4.1) for $r$. For $r=\rho_0$ this is the lemma with $C_5=C_{NV}$. $\square$

(The constant $C$ in the smallness condition for $\delta_0$ depends on $d,m$; $C_5$ depends only on $d$.)

## 5. Deep points near a point where the degree drops

**Lemma 5.1.** For $\kappa,\rho\in(0,1)$ there are $\delta\in(0,\frac1{16}]$ and $\tau'\in(0,1)$, depending on $d,m,\kappa,\rho$, such that: let (F) hold with $\theta\le\tau'$, let all points of $\partial\Omega\cap B(x,R)$ be $m$-points, $r\in\mathcal D$, $r\le\delta R$, and let $p\in\mathcal Z\cap B(x,\frac R2)$ with $r_p\ge\kappa r$. Then the set $\{q\in\partial\Omega\cap B(p,8r):r_q\le\delta r\}$ is contained in the $\rho r$-neighbourhood of a $(d-3)$-dimensional affine plane. (For $d=3$: in a ball of radius $\rho r$, or it is empty.)

*Proof.* Suppose that this fails for some $\kappa,\rho$. After scaling to $r=1$ there are examples $(\Omega_i,h_i,R_i,p_i)$ with $\theta_i\le\tau_i'\to0$, $R_i\to\infty$, $\delta_i\to0$, for which the set $V_i=\{q\in\partial\Omega_i\cap B(p_i,8):r_q\le\delta_i\}$ is not contained in the $\rho$-neighbourhood of a $(d-3)$-plane. Choose $q_i\in V_i$; we may assume $q_i=0$, $\nu_{q_i}=e_d$. Let $u_i=h_i/M_{h_i}(0,1)$. By (2.2) for the point $0$, $|u_i(x)|\le C|x|^{m+1/2}$ for $1\le|x|\le R_i$ and $|u_i(x)|\le C|x|^{m-7/8}$ for $\delta_i\le|x|\le1$ (for all, not only dyadic $|x|$, with another $C$). By the uniform exterior cone condition a subsequence converges, locally uniformly, to a function $P$ which is harmonic in $\{x_d>0\}$ and zero in $\{x_d\le0\}$, $\sup_{B_1}|P|=1$. Its odd extension is a polynomial of degree at most $m$ which vanishes at $0$ of order at least $m$. So $P\in\mathcal P_m(e_d)$, $P\ne0$ (we use the same letter for the polynomial).

Let $q_i'\in V_i$, $q_i'\to w$ for a subsequence; $w\in e_d^\perp$. The same argument for $u_i(q_i'+\cdot)$ shows that $x\mapsto P(w+x)$ is homogeneous of degree $m$. Its homogeneous part of degree $m$ is $P(x)$. So $P(w+\cdot)=P$, i.e. $w$ is in the linear space $W=\{w\in e_d^\perp:P(w+\cdot)=P\}$. As $P$ is not a multiple of $x_d^m$, $\dim W\le d-2$. If $\dim W\le d-3$, then $V_i$ is contained in the $\rho$-neighbourhood of $W$ for large $i$, a contradiction. So $\dim W=d-2$. Then $P$ is a function of $x_d$ and of $x\cdot e$, with a unit vector $e\in e_d^\perp$, $e\perp W$, hence $P=c_0\operatorname{Im}(x\cdot e+\mathrm ix_d)^m$ with $c_0\ne0$. For a subsequence $p_i\to w'\in e_d^\perp$, $|w'|\le8$. *Claim: $w'\in W$.* Otherwise $\partial_dP(w')=c_0m(w'\cdot e)^{m-1}\ne0$, so the index of $P(w'+\cdot)$ (in the half-space) at $0$ tends to $(d+2)\log2$ as $s\to0$. Fix a dyadic $s$ for which it is less than $(d+\frac52)\log2$. For large $i$ $N_{h_i}(p_i,s)\le(d+3)\log2=\mu_1$, and by (Q1) $h_i$ has no zero near $p_i$, which contradicts $p_i\in\mathcal Z$. So $w'\in W$ and $u_i(p_i+\cdot)\to P(w'+\cdot)=P$. Hence $N_{h_i}(p_i,s)\to(2m+d)\log2=\mu_{m-1}+\log2$ for every fixed dyadic $s$. On the other hand $r_{p_i}\ge\kappa$, so by (2.1) $N_{h_i}(p_i,s)\le\mu_{m-1}$ for all dyadic $s\le\frac\kappa2$, a contradiction. $\square$

## 6. The covering estimate

**Proposition 6.1.** For every $m\ge1$ there are $\tau_m,\kappa_m\in(0,1)$ and $A_m<\infty$, depending only on $d,m$, such that: if $(H_m)$ holds for $(x,R,t)$, then
$$\mathcal N\bigl(\mathcal Z\cap B(x,\kappa_mR),t\bigr)\le A_m\Bigl(\frac Rt\Bigr)^{d-2}.$$

*Proof.* Induction on $m$. *$m=1$:* by (Q1) with $r=R$ every $p\in\partial\Omega\cap B(x,R)$ has a neighbourhood in which $h$ has no zero in $\Omega$. So $\mathcal Z=\emptyset$ and $A_1=0$.

Let $m\ge2$ and assume the proposition for $m-1$. We choose constants in this order: $\kappa,\kappa_0$ from Lemma 4.1; $\rho\in(0,\frac1{64})$, a power of $2$ depending only on $d$ (see (6.2)); $\delta,\tau'$ from Lemma 5.1 for $\kappa$ and $\rho$; $\kappa_m$, a power of $2$ with $\kappa_m\le\min(\frac{\kappa_0}8,\frac\delta8,\frac1{64})$; $\tau_m\le\min(\tau',\tau_{m-1})$, so small that all previous statements hold. For $T\ge1$ let
$$A(T)=\sup\ \mathcal N(\mathcal Z\cap B(x,\kappa_mR),t)\Bigl(\frac t{\kappa_mR}\Bigr)^k ,$$
over all $\Omega,h,x,R,t$ satisfying $(H_m)$ with $\frac Rt\le T$. $A(T)<\infty$, because $\mathcal N(B(x,R),t)\le C(R/t)^d$. We show
$$A(T)\le C_7\,\rho\,A(T)+C_8,\tag{6.1}$$
with $C_7$ depending only on $d$, and $C_8$ depending on $d,m$ and the constants chosen above, not on $T$. If $C_7\rho\le\frac12$, then $A(T)\le2C_8$, which proves the proposition.

By scaling let $R=1$, $t=2^{-n}$. If $t\ge\kappa_m$ then $\mathcal N\le C$. Let $t<\kappa_m$.

**Claim S.** *Let $p\in\mathcal Z\cap B(x,2\kappa_m)$ and $r=2^{-j}\in[t,\kappa_m]$ with $r_p\ge\kappa r$. Then $\mathcal N(\mathcal Z\cap B(p,5r),t)\le(C_7'\,\rho\,A(T)+C_8')\bigl(\frac rt\bigr)^k$, with $C_7'$ depending only on $d$.*

*Proof of Claim S.* Let $V=\{q\in\partial\Omega\cap B(p,8r):r_q\le\delta r\}$. By Lemma 5.1 ($r\le\kappa_m\le\delta$) $V$ is in the $\rho r$-neighbourhood of a $(d-3)$-plane. Let $\{z_j\}$ be a maximal subset of $V$ with mutual distances $\ge3\rho r$. The projections of the $z_j$ to the plane have mutual distances $\ge\sqrt5\,\rho r$ and lie in a ball of radius $8r$. So there are at most $C(d)\rho^{-(d-3)}$ points $z_j$, and $V\subset\bigcup_jB(z_j,3\rho r)$. Let $y\in\mathcal Z\cap B(p,5r)$. If $B(y,\rho r)$ meets $V$, then $y\in B(z_j,4\rho r)$ for some $j$.

(1) *The balls $B(z_j,4\rho r)$.* Let $R_1=4\rho r/\kappa_m$; it is a power of $2$ and $R_1\le4\rho\le\frac1{16}$. If $R_1>t$, then $(H_m)$ holds for $(z_j,R_1,t)$, since $B(z_j,R_1)\subset B(x,1)$, and $\frac{R_1}t\le T$. So $\mathcal N(\mathcal Z\cap B(z_j,4\rho r),t)\le A(T)(4\rho r/t)^k$. If $R_1\le t$, then $4\rho r\le t$ and one ball is enough. Together the balls $B(z_j,4\rho r)$ contribute at most
$$C(d)\rho^{-(d-3)}\Bigl[A(T)(4\rho)^{d-2}+1\Bigr]\Bigl(\frac rt\Bigr)^k\le\bigl[C_7'\,\rho\,A(T)+C(\rho)\bigr]\Bigl(\frac rt\Bigr)^k .$$

(2) *The other points.* Let $y\in\mathcal Z\cap B(p,5r)$ and $B(y,\rho r)\cap V=\emptyset$. Let $R_2$ be a power of $2$ with $\frac18\min(\rho,\delta)r<R_2\le\frac14\min(\rho,\delta)r$. Every $q\in\partial\Omega\cap B(y,R_2)$ is in $B(p,8r)\setminus V$, so $r_q>\delta r\ge4R_2$ and by (2.1) $N_h(q,s)\le\mu_{m-1}$ for all dyadic $s\le R_2$. If $R_2\ge t$, then $(H_{m-1})$ holds for $(y,R_2,t)$, and by the induction hypothesis $\mathcal N(\mathcal Z\cap B(y,\kappa_{m-1}R_2),t)\le A_{m-1}(R_2/t)^k\le A_{m-1}(r/t)^k$. The set of all such $y$ is covered by $C(\rho,\delta,\kappa_{m-1})$ balls $B(y_l,\kappa_{m-1}R_2)$ with centres in it. If $R_2<t$, it is covered by $C(\rho,\delta)$ balls of radius $t$. So these points contribute at most $C(\rho,\delta,\kappa_{m-1})(A_{m-1}+1)(\frac rt)^k$. $\square$

*Proof of (6.1).* *Case 1: there is $p\in\mathcal Z\cap B(x,\kappa_m)$ with $r_p\ge\kappa\kappa_m$.* Then Claim S with $r=\kappa_m$ applies, and $B(x,\kappa_m)\subset B(p,5\kappa_m)$.

*Case 2: $r_p<\kappa\kappa_m$ for all $p\in\mathcal Z\cap B(x,\kappa_m)$.* For these $p$ let $r_p^*=\max(\frac{r_p}\kappa,t)$; it is dyadic, $t\le r_p^*\le\kappa_m$, $r_p\le\kappa r_p^*$. By Vitali's covering lemma there are finitely many $p_i\in\mathcal Z\cap B(x,\kappa_m)$ such that with $r_i=r^*_{p_i}$ the balls $B(p_i,r_i)$ are disjoint and the balls $B(p_i,5r_i)$ cover $\mathcal Z\cap B(x,\kappa_m)$. By Lemma 4.1 with $\rho_0=\kappa_m$, $\sum_ir_i^k\le C_5\kappa_m^k$. If $r_i=t$, then $\mathcal N(B(p_i,5r_i),t)\le C(d)$. If $r_i>t$, then $r_{p_i}=\kappa r_i$ and Claim S applies with $p=p_i$, $r=r_i$. So
$$\mathcal N(\mathcal Z\cap B(x,\kappa_m),t)\le\sum_i\bigl[C_7'\rho A(T)+C_8'+C(d)\bigr]\Bigl(\frac{r_i}t\Bigr)^k\le C_5\bigl[C_7'\rho A(T)+C_8'+C(d)\bigr]\Bigl(\frac{\kappa_m}t\Bigr)^k .$$
This is (6.1) with $C_7=(1+C_5)C_7'$, which depends only on $d$. We choose $\rho$ with
$$(1+C_5)\,C_7'\,\rho\le\tfrac12 .\tag{6.2}$$
$\square$

## 7. Proofs of the theorems

**7.1. Theorem 1, the covering numbers.** Let $L=\sup|\nabla f|$, which is finite because $\nabla f$ has the modulus of continuity $\omega$. Choose an integer $m\ge1$ with $S(h)\le\mu_m$. By example (ii) in Section 1, (F) holds with $\theta(s)=2\omega(2s)$ for every $x\in\partial\Omega\cap\overline{B_{1/8}}$ if $R$ is small, and since $\int_0^{64R}\theta^2\frac{ds}s\to0$ and $\theta(64R)\to0$ as $R\to0$, we can fix $R=R(\Omega,m)$ such that (1.2) holds for all $t$. Also $R<\frac1{16}$, so $N_h(p,s)\le S(h)\le\mu_m$ for $p\in\partial\Omega\cap B(x,R)$, $s\in\mathcal D$. By Proposition 6.1 $\mathcal N(\mathcal Z(h)\cap B(x,\kappa_mR),t)\le A_m(R/t)^k$ for all dyadic $t\le R$. For the other $t<1$ we use that $\mathcal N(E,t)$ is nonincreasing in $t$. Finitely many of the balls $B(x,\kappa_mR)$ cover $\partial\Omega\cap\overline{B_{1/8}}$. This gives the bound for $\mathcal N$, and so $\mathcal H^{d-2}(\mathcal Z(h)\cap B_{1/8})<\infty$. The rectifiability follows from Theorem 2, since $\mathcal B(h)=\emptyset$.

**7.2. Theorem 2.** Let $\theta(s)=2\omega(2s)$. By example (ii) in Section 1 every $x\in\partial\Omega\cap B_{1/4}$ has a number $R_x>0$ such that (F) holds for $x$ and all $R\le R_x$. Let $p\in\mathcal Z(h)\setminus\mathcal B(h)$ and let $m$ be the least integer with $N_h(p,2^{-i})\le\mu_m$ for all large $i$. $m\ge2$, since otherwise $p\notin\mathcal Z(h)$ by (Q1). If $N_h(p,2^{-i})\le\mu_{m-1}-\frac12$ for some large $i$, then by (Q2) (here $\theta(2^{-i+6})(1+\mu_{m-1})\le c_1$ for large $i$) $N_h(p,2^{-i'})\le\mu_{m-1}$ for $i'\ge i$, a contradiction to the choice of $m$. So
$$\mathcal Z(h)\setminus\mathcal B(h)\subset\bigcup_{m\ge2,\,i\ge5}E_{m,i},\qquad E_{m,i}=\{p\in\mathcal Z(h):\ \mu_{m-1}-\tfrac12<N_h(p,2^{-i'})\le\mu_m\text{ for all }i'\ge i\}.$$
$\mathcal Z(h)$ is relatively closed in $\partial\Omega\cap B_{1/4}$ and $N_h(\cdot,r)$ is continuous on $\partial\Omega$; so $E_{m,i}$ is a Borel set. Fix $m$, $i$ and $x\in E_{m,i}$, and let $R=2^{-i_1}$ with $i_1\ge i$ so large that $B(x,R)\subset B_{1/4}$ and (F) and (1.2) hold for $(x,R,t)$ with the $\tau_m$ of Section 4 and for all $t$. Let $E=E_{m,i}\cap B(x,\frac R4)$. The points of $E$ are $m$-points with $r_p=0$.

*Finite measure.* Let $t\in\mathcal D$, $t\le\kappa_0R$, and let $\{p_l\}\subset E\cap B(z,\kappa_0R)$ be a maximal subset with mutual distances $\ge2t$. Lemma 4.1 with $r_l=t$ and $\rho_0=\kappa_0R$ (it uses only that the $p_l$ are $m$-points with $r_{p_l}\le\kappa r_l$) shows that it has at most $C(R/t)^k$ elements. Hence $\mathcal N(E\cap B(z,\kappa_0R),2t)\le C(R/t)^k$ and $\mathcal H^k(E)<\infty$. The same with $\rho_0=\varrho$ gives $\mathcal H^k(E\cap B(z,\varrho))\le C\varrho^k$ for dyadic, and hence for all, $\varrho\le\kappa_0R$ and all $z$.

*Rectifiability.* By Corollary 2.2 with $r_p=0$ and $r_1\to0$, $\sum_{r\in\mathcal D}D(p,r)^2\le C$ for $p\in E$, and by Lemma 2.1 $D(p,r)\le\bar D(r)$, where $\bar D(r)=C[\sum_{s\in\mathcal D}\min(\frac rs,\frac sr)^\alpha\theta(s)+(\frac rR)^\alpha]$ does not depend on $p$ and $\sum_{r\in\mathcal D}\bar D(r)^2<\infty$. By Lemma 3.1 all points of $E\cap B(p,r)$, $p\in E$, $r\in\mathcal D$, $4r\le R$, are at distance at most $Cr(\bar D(4r)+\bar D(2r)+\theta(4r))$ from the $k$-plane $L(p,r)$. With $\mathcal H^k(E\cap B(p,r))\le Cr^k$ we get $\int_0^1\beta_{\mathcal H^k|_E}(p,r)^2\frac{dr}r<\infty$ for all $p\in E$. By [AT, Corollary 1.3] $E$ is $k$-rectifiable. Countably many such sets $E$ cover $\mathcal Z(h)\setminus\mathcal B(h)$. $\square$

**7.3. Theorem 3.** Let $m$ be the least integer with $\Lambda\le\mu_m-\frac12$. Let $\operatorname{Lip}f\le\tau$. (F) holds with $\nu_p=e_d$ and $\theta\equiv\tau$, if $65R\le\frac18$ and $|x|\le\frac3{16}$. If $\tau_\Lambda(1+\mu_m)\le c_1$, then by (Q2) (for $p$ in place of $x$; note that $B(p,65r_0)\subset B_1$) $N_h(p,2^{-i}r_0)\le\mu_m$ for all $i\ge0$ and $p\in\partial\Omega\cap B_{1/4}$. We may assume $\tau>0$. Let $Q$ be the largest power of $2$ with $\tau^2\log(64Q)\le\tau_m^2$. If $\tau\le\tau_\Lambda$ is small, then $\log Q\ge\frac{\tau_m^2}{2\tau^2}$ and $\log\frac{\kappa_mQ}2\ge\frac{\tau_m^2}{4\tau^2}>0$. $(H_m)$ holds for $(x,R,\frac RQ)$ for every $R=2^{-i}r_0$ and $x\in\partial\Omega$, $|x|\le\frac3{16}$. Proposition 6.1 gives
$$\mathcal N\bigl(\mathcal Z(h)\cap B(x,\kappa_mR),\tfrac RQ\bigr)\le A_mQ^k\qquad(|x|\le\tfrac3{16},\ R=2^{-i}r_0).$$
Let $\varrho_0=\kappa_mr_0$ and $\varrho_n=\varrho_0q^{-n}$, $q=\frac{\kappa_mQ}2$. A ball of radius $\frac RQ$ that meets $\mathcal Z(h)$ is contained in a ball of radius $\frac{2R}Q=\frac{\kappa_mR}q$ with centre in $\mathcal Z(h)$. So by induction $\mathcal Z(h)\cap B(x,\varrho_0)$, $x\in\mathcal Z(h)\cap B_{1/8}$, is covered by $(A_mQ^k)^n$ balls of radius $\varrho_n$ with centres in $\mathcal Z(h)$. (All centres stay in $\{|x|\le\frac18+4\varrho_0\}\subset\{|x|\le\frac3{16}\}$.) We have $A_mQ^k=A_m(\frac2{\kappa_m})^kq^k$. So
$$\overline{\dim}_M(\mathcal Z(h)\cap B_{1/8})\le k+\frac{\log\bigl(\max(A_m,1)\,(2/\kappa_m)^k\bigr)}{\log q}\le d-2+C_\Lambda\tau^2 .\qquad\square$$

**7.4. Corollary 4.** (a)$\Rightarrow$(b) is Theorem 1, (b)$\Rightarrow$(c) is trivial. (c)$\Rightarrow$(a): let $\int_0^1\omega^2\frac{dr}r=\infty$. Theorem 2 of `boundary-sign-change-lipschitz` gives $f$ with modulus $\omega$ and $h$ on $\Omega_f=\{|y|<1,y_d>f(y')\}$ such that $\mathcal Z(h)\subset\partial\Omega_f\cap B_{1/4}$ is not $\sigma$-finite. *Localization.* There is $p\in\partial\Omega_f\cap\overline{B_{1/4}}$ such that $\mathcal Z(h)\cap B(p,\varepsilon)$ is not $\sigma$-finite for any $\varepsilon>0$; otherwise finitely many balls with $\sigma$-finite pieces of $\mathcal Z(h)$ would cover this compact set. Put
$$\tilde\Omega=2(\Omega_f-p),\qquad\tilde h(y)=h\bigl(p+\tfrac y2\bigr),\qquad\tilde f(y')=2\bigl[f\bigl(p'+\tfrac{y'}2\bigr)-f(p')\bigr].$$
As $B(p,\frac12)\subset B_{3/4}$, $\tilde\Omega\cap B_1=\{y\in B_1:y_d>\tilde f(y')\}$. We have $\tilde f(0)=0$, $\operatorname{Lip}\tilde f\le\operatorname{Lip}f$, and $\nabla\tilde f$ has the modulus $\omega(\frac r2)\le\omega(r)$. The set $\mathcal Z(\tilde h)\cap B_{1/8}$ contains $2(\mathcal Z(h)\cap B(p,\frac1{16})-p)$, so it is not $\sigma$-finite. *The index.* $S(\tilde h)<\infty$, because it involves only the index of $h$ at boundary points with $|p'|\le\frac38$ and radii $<\frac1{32}$. Indeed, let first $d=3$. For all $q\in\partial\Omega_f$ with $|q'|\le\frac12$ and $2^{-9}\le r\le2^{-8}$ we have $N_h(q,r)\le8\log2-\frac12$ by the proof of Lemma 2.1(b) of that report, so $N_h(q,r)\le8\log2$ for all $r\le2^{-8}$ by (Q2), and for $2^{-8}\le r<\frac1{16}$ the index is bounded because $H_h(q,r)\ge c$. For $d\ge4$, $h(x,z,y_d)=h_3(x,y_d)$, and $H_h((x,z,y_d),r)$ is between $cr^{d-3}H_{h_3}((x,y_d),\frac r2)$ and $Cr^{d-3}H_{h_3}((x,y_d),r)$. So (b) and (c) are false for $\tilde\Omega,\tilde h$.

*The order $\tau^2$ in Theorem 3 is optimal:* apply the same localization to the examples of Theorem 1 of that report, with "of Hausdorff dimension less than $\dim_H\mathcal Z(h)$" in place of "$\sigma$-finite". This gives $\tilde\Omega$, $\tilde h$ with $\operatorname{Lip}\tilde f\le\tau$, $\tilde f(0)=0$, $\dim_H(\mathcal Z(\tilde h)\cap B_{1/8})\ge d-2+c\tau^2$, and $N_{\tilde h}(p,2^{-10})\le\Lambda(d)$ for all $p\in\partial\tilde\Omega\cap B_{1/4}$. $\square$

## 8. Remarks

1. *What is new.* For Dini domains the finiteness of $\mathcal H^{d-2}(\mathcal Z(h)\cap K)$ and the rectifiability are contained in [KZ1]. The point here is the weaker, and by the companion report sharp, square Dini condition, and the quadratic rate in Theorem 3. In [KZ1] monotonicity of a frequency function is used, with an error that is linear in $\omega$; so the total error is finite only under the Dini condition. Here no monotone quantity is used. The linear recursion of Lemma 2.1 gives a bound for the distance to the homogeneous solutions, which is square summable under the square Dini condition.
2. *Why the square.* A first order perturbation turns the polynomials $P_{p,r}$ and moves $\mathcal Z(h)$, but the $(d-2)$-measure changes only in second order. The first order turning is not summable in general, so $\mathcal Z(h)$ need not have tangent planes in the sense of a $C^1$ manifold; it is still rectifiable.
3. *The set $\{h=0,\partial_\nu h=0\}$.* In $C^1$ domains that are not Dini this set can be larger than $\mathcal Z(h)$, already for positive $h$ [KZ2].
4. *Unbounded index.* If $S(h)=\infty$, Theorem 2 leaves the set $\mathcal B(h)$; its Minkowski dimension is at most $d-2$ (`boundary-singular-set-dimension`, Corollary 3).
5. *Theorem 3 and $\overline{\dim}_M\mathcal Z(h)\le d-2+\varepsilon(d,\tau)$* (`boundary-singular-set-dimension`, Theorem 2). There $\varepsilon$ does not depend on the index. In Theorem 3 the constant depends on the index, but the rate is the right one.

## 9. Steps to attack

1. Lemma 2.1, Step 1: linear dependence on $\theta$ (the maximum principle is applied to $h-Q_r$, whose boundary values are $-Q_r=O(\theta)$; the comparison of domains costs only $\theta^{1/2}$ times $\mathbf e(r)$). Step 2: the iteration for the lower degrees runs from small to large scales and starts at $r_p$.
2. Lemma 3.1: the plane depends on $p,r$ only; no symmetry of $P$ is needed.
3. Lemma 4.1: verification of the hypothesis of (NV), in particular the exchange of the sums for the terms $D(p_j,2\bar s)$, and that $C_5$ depends only on $d$.
4. Lemma 5.1: the alternative $\dim W=d-2$ is excluded by the point $p\in\mathcal Z$ at which the degree drops at the scale $r$.
5. Proposition 6.1: order of the constants ($\rho$ depends only on $d$; $\delta$ and $\kappa_m$ are chosen after $\rho$), and that the balls $B(z_j,4\rho r)$ are of the form $B(z_j,\kappa_mR_1)$ with $R_1\le1$ and $(H_m)$ for $(z_j,R_1,t)$.
6. Theorem 3: the hypothesis (1.2) with lower limit $t=\frac RQ$.

## 10. References

- [AT] J. Azzam, X. Tolsa, Characterization of $n$-rectifiability in terms of Jones' square function: Part II, Geom. Funct. Anal. 25 (2015), 1371–1412; arXiv:1501.01572.
- [ENV] N. Edelen, A. Naber, D. Valtorta, Quantitative Reifenberg theorem for measures, Math. Z. 310 (2025), no. 3; arXiv:1612.08052.
- [G] J. M. Gallegos, Size of the zero set of solutions of elliptic PDEs near the boundary of Lipschitz domains with small Lipschitz constant, Calc. Var. Partial Differential Equations 62 (2023); arXiv:2201.12307.
- [KZ1] C. Kenig, Z. Zhao, Boundary unique continuation on $C^1$-Dini domains and the size of the singular set, Arch. Ration. Mech. Anal. 245 (2022); arXiv:2102.07281.
- [KZ2] C. Kenig, Z. Zhao, Examples of non-Dini domains with large singular sets, arXiv:2212.01541.
- [NV] A. Naber, D. Valtorta, Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps, Ann. of Math. (2) 185 (2017), 131–227; arXiv:1504.02043.
- Companion reports in this project: `targets/boundary-doubling-modulus` (Lemmas 1.1 and 4), `targets/boundary-singular-set-dimension` (Lemma 2.2), `targets/boundary-sign-change-lipschitz` (Theorems 1 and 2).

---

## Errata after the audit

*Added on 22 December 2026, 04:36 PT. The version that was audited and is quoted in the reports has the md5 35b5dd7962ad732486f97401bbbb2a16; nothing above this line was changed.*

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction of level 1 (`blind_reconstruction_A.md`, a different complete proof) confirm all claims. No step of a proof changes. The status line at the top ("not yet audited") is superseded: the results are **verified**. R1–R6 are the numbers of the audit.

1. **R1 (credit; §0 and §8).** P. Mattila, M. Vuorinen, *Linear approximation property, Minkowski dimension, and quasiconformal spheres*, J. London Math. Soc. (2) 42 (1990), no. 2, 249–266, Theorem 4.16: if for all $p\in E$ and all small $r$ the set $E\cap B(p,r)$ lies in the $\delta r$-neighbourhood of a $k$-plane through $p$, then $\overline{\dim}_ME\le k+C(k)\delta^2$. By Lemmas 2.1 and 3.1 the points of one degree have this property with $\delta=C\tau$. So the square in Theorem 3 comes from a known principle.
2. **R2 (§7.4).** "For all $q\in\partial\Omega_f$ with $|q'|\le\frac12$" is to be read "for all $q\in S_f$ with $|q'|\le\frac12$" (item 1 of `constructor_A2.md`).
3. **R3 (scope).** The second of the "Further questions" of [G] (is the set $(d-2)$-rectifiable?) has the answer yes under the hypotheses of Theorem 1. Corollary 4 holds with the further equivalent condition (d) of `constructor_A2.md`, item 2.
4. **R4 (remarks after Corollary 4).** Instead of "that theorem concerns the larger set $\{h=0,\nabla h=0\}$, for which the Dini condition is sharp [KZ2]" read: "that theorem also treats the interior singular set; on the boundary of a Dini domain $\{\nabla h=0\}=\mathcal Z(h)$ [G, Proposition 1.9]. For the set $\{\nabla h=0\}$ the Dini condition is sharp [KZ2]."
5. **R5 (§8, Remark 2).** The sentence that $\mathcal Z(h)$ need not have tangent planes in the sense of a $C^1$ manifold is a heuristic remark; it is not proved here.
6. **R6 (§10).** [ENV]: Paper No. 45. [G]: no. 4, Paper No. 113. [KZ1]: no. 1, 1–88, with a correction on pp. 373–374. [KZ2]: Adv. Nonlinear Stud. 23 (2023), no. 1, Paper No. 20220058.
7. **Theorem 1, the constant.** $C$ depends only on $d$, $\omega$, $\sup|\nabla f|$ and $S(h)$, since the radius $R$ in 7.1 is fixed by conditions on $\omega$, $\sup|\nabla f|$ and $m$ only (audit, Section 2).
8. **Theorem 2, a stronger form (from the second proof; checked by the author of the audit; the sheet has the weaker form).** *$\mathcal B(h)$ is relatively closed in $\partial\Omega\cap B_{1/4}$, and for every compact $K\subset(\partial\Omega\cap B_{1/4})\setminus\mathcal B(h)$ the set $\mathcal Z(h)\cap K$ is $(d-2)$-rectifiable with finite $\mathcal H^{d-2}$ measure.* Proof: let $N_h(p,r)\le\mu_l-1$ for $0<r<\frac1{16}$, and let $r_0$ be so small that (Q2) applies with $\mu_l$ at all boundary points near $p$ and radii $\le r_0$. By continuity $N_h(p',r_0)\le\mu_l-\frac12$ for $p'\in\partial\Omega$ near $p$, so $N_h(p',2^{-i}r_0)\le\mu_l$ for all $i\ge0$. Hence $p'\notin\mathcal B(h)$, and $(H_l)$ holds for $(p,R,t)$ with a small $R$ and all $t$. Proposition 6.1 gives the finite measure near $p$, and Theorem 2 the rectifiability.

Not checked by a second reader, and not used on the sheet: Theorem U in Section 7 of the audit (one estimate that contains Theorems 1 and 3).

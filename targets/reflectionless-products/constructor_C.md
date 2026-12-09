# Constructor C (third pass) — a reflectionless measure that is not a product measure (P111-Q2 / N060)

Author line: Curated by Paata Ivanisvili. Third pass, 2026-12-09. Version 2. Tags: **[proved]** (complete proof
written here; audit pending), **[conditional on X]**, **[numerical]** (evidence only), **[failed]**.
Code: `code_C/spheres.py`, `code_C/mellin.py`, `code_C/poisson.py`, `code_C/poisson_tail.py`, `code_C/selfsim.py`, with text outputs `*.out`
(mpmath, 20–40 digits, single core at nice 10).

## Summary

* **Problem `prob:nonproduct` has a negative answer** [proved, Theorem C1]. Let $d\ge2$, $s\in(d-1,d)$,
  $\beta=s-d+1$, and $\sigma_r=\mathcal H^{d-1}|_{\{|x|=r\}}$. For every $\lambda>1$ there is exactly one exponent
  $\kappa=\kappa^*(\lambda)$ in $(\kappa_H,1+\beta)$, $\kappa_H=\frac{s+2-2d}2$, for which
  $$\mu_{\lambda,\kappa}=\sum_{j\in\mathbb Z}\lambda^{j\kappa}\,\sigma_{\lambda^j}$$
  is reflectionless for the $s$-Riesz transform. It is a diffuse measure with restricted growth, invariant under all
  rotations, carried by countably many concentric spheres that accumulate at the origin (which carries no mass) and at
  infinity. It is not invariant under any non-zero translation, so it is not the image of a product measure
  $m_{d-1}\otimes\nu$ under a rigid motion. For $\kappa\in(\kappa_H,1+\beta)\setminus\{\kappa^*\}$ the measure is not reflectionless.
* **Mechanism.** By rotation invariance the field is radial, so reflectionless becomes "the radial field vanishes on
  every sphere"; by exact self-similarity this is one equation $\Psi_\lambda(\kappa)=0$. Each sphere pushes outward on and
  outside itself and inward inside itself, so $\Psi_\lambda$ is strictly decreasing in $\kappa$ and tends to $-\infty$ at
  $1+\beta$. The key point is the sign at the integrability threshold $\kappa_H$: there the terms pair up under the
  inversion $r\mapsto1/r$, and each pair is a positive multiple of
  $$D(\rho)=\rho^s\varphi(\rho)+\varphi(1/\rho)=(1+\rho^{-1})\int_{S^{d-1}}\frac{1-y_1}{|\rho^{-1}e_1-y|^{s+1}}\,d\sigma(y)>0 .$$
  The one-dimensional analogue of this quantity vanishes identically. That is why the atomic examples of Theorem L of the
  paper have the spurious root $\kappa=\beta/2$ exactly at their (H1) threshold, while for spheres curvature makes the sign
  strict and puts the root above the threshold.
* **Every growth exponent in $(d,d+\beta)$ occurs** [proved, Theorem C3]. The map $\lambda\mapsto\kappa^*(\lambda)$ is continuous,
  $\kappa^*(\lambda)>1$ for every $\lambda>1$, $\kappa^*(\lambda)\to1$ as $\lambda\downarrow1$ and $\kappa^*(\lambda)\to1+\beta$ as $\lambda\to\infty$. Hence
  $\{\kappa^*(\lambda):\lambda>1\}=(1,1+\beta)$, and since $\mu_{\lambda,\kappa^*}(B(0,R))\asymp R^{\kappa^*+d-1}$, every exponent $a\in(d,d+\beta)$ is the
  growth exponent of a rotation-invariant reflectionless measure. The bound $\kappa^*>1$ comes from an exact Poisson
  summation formula
  $\Psi_\lambda(1)=\frac2{\log\lambda}\sum_{n\ge1}\operatorname{Re}M\big(1-\frac{2\pi in}{\log\lambda}\big)$, where $M$ is the Mellin transform of the sphere field,
  computed in closed form with the Riesz composition formula; $M(1)=0$ is the vanishing field of Lebesgue measure, and
  $0<\arg M(1-i\xi)<\pi/2$ for $\xi>0$ by a digamma monotonicity argument. Numerically, $\kappa^*$ is increasing in $\lambda$
  [numerical].
* **Dimension one: the exponents of Theorem L lie in $(1+\frac\beta2,1+\beta)$** [proved, Theorem C5]. The same method,
  with the symbol $H(z)=2\cos\frac{\pi\beta}2\Gamma(1-\beta)\frac{\Gamma(z)\Gamma(\beta-z)}{\Gamma(\frac\beta2-z)\Gamma(1+z-\frac\beta2)}$ of $k(1-u)$, shows
  $D(\kappa)>0$ on $(\beta,1+\frac\beta2]$ for every $\lambda>1$. So the measures $\nu_{\lambda,\kappa}$ with $\kappa\le1+\frac\beta2$ are never
  $k$-reflectionless. This proves the bound that Remark `rem:L`(b) of the paper states only numerically, makes rigorous for
  this family the "formal Mellin series computation" mentioned after Problem `prob:growth`, and is consistent with
  Conjecture `conj:growth`: the purely atomic self-similar half-line examples all grow faster than $R^{1+\beta/2}$.
* **Candidate (a) for all self-similar half-line measures** [proved, Theorem C6]. Let $\nu\ne0$ on $[0,\infty)$ satisfy
  $\nu(\lambda E)=\lambda^\kappa\nu(E)$ for one $\lambda>1$, with $0<\kappa<1+\beta$ and (H1) when $\kappa\ge\beta$. This covers atoms, Cantor-type and
  absolutely continuous cells. If $\nu$ is $k$-reflectionless, then $\kappa\ge1+\frac\beta2$, with equality only for $\nu=c\,t_+^{\beta/2}dt$. So
  Conjecture `conj:growth` holds in this class. The proof is a Parseval identity on the circle $\mathbb R/(\log\lambda)\mathbb Z$, where
  $\hat\rho_n$ are the Fourier coefficients of the image $\rho$ of $t^{-\kappa}\nu|_{[1,\lambda)}$ under $\log$:
  $\int_{[1,\lambda)}t^{\beta-2\kappa}(W(\lambda t)-W(t))\,d\nu=\frac{\lambda^{\kappa-\beta}-1}{\log\lambda}\big[H(\kappa)|\hat\rho_0|^2+2\sum_{n\ge1}\operatorname{Re}H(\kappa+\tfrac{2\pi in}{\log\lambda})|\hat\rho_n|^2\big]$.
  Every term is $\ge0$ by the strip positivity of $\operatorname{Re}H$ (Lemma 5.3). That positivity makes the even part of the periodized kernel
  positive-definite, which in turn makes the series absolutely convergent. Reflectionlessness forces the left side to be $0$.
* **Open.** Candidate (a) beyond self-similar measures, and the full description. The smallest missing lemma (§10) is a
  test function $g$ with $\int g\,d\nu=0$ that turns $\int gW_\nu\,d\nu$ into the positive Mellin form above for a general half-line
  $\nu$ with (H1) and growth $o(R^{1+\beta/2})$.

---------------------------------------------------------------------------------------------------------------

## 0. Setting and definitions

Throughout, $d\ge2$, $s\in(d-1,d)$, $\beta=s-d+1\in(0,1)$; note $s>1$. $K(x)=x|x|^{-s-1}$. We use the definitions of
[JNRT] as recalled in §1.2 of the paper `paper/reflectionless-products/main.tex` (version 2): a *measure* is a
non-atomic, non-negative, locally finite Borel measure; $\mu$ is *diffuse* if
$\iint_{C\times C}|x-y|^{1-s}d\mu\,d\mu<\infty$ for every compact $C$; *restricted growth at infinity* means
$\int_{|x|\ge1}|x|^{-s-1}d\mu<\infty$; the extended pairing $\langle R(f\mu),1\rangle_\mu$ ($f\in\operatorname{Lip}_0(\mathbb R^d)$, $\int f\,d\mu=0$) is
(eq:extpairing) of the paper; $\mu$ is *reflectionless* if it is diffuse, has restricted growth, and
$\langle R(f\mu),1\rangle_\mu=0$ for all such $f$. We use the paper's Lemma `lem:local`(a) (localization), whose statement we
recall: *if $\mu$ is diffuse with restricted growth, $\int f\,d\mu=0$, and $U$ is a bounded open set with
$\operatorname{dist}(\operatorname{supp}f,\mathbb R^d\setminus U)>0$, then $R(f\mu)$ is $\mu$-integrable on $\mathbb R^d\setminus U$ and*
$$\langle R(f\mu),1\rangle_\mu=\tfrac12\iint_{U\times U}K(x-y)[f(y)-f(x)]\,d\mu(x)d\mu(y)+\int_{\mathbb R^d\setminus U}R(f\mu)\,d\mu,\tag{0.1}$$
*the double integral converging absolutely.* (Its proof uses only diffuseness, restricted growth and $\|DK(z)\|=s|z|^{-s-1}$.)

Further notation: $\sigma=\sigma_1$ is the surface measure of the unit sphere $S^{d-1}$, $\omega=|S^{d-1}|=2\pi^{d/2}/\Gamma(\frac d2)$,
$\omega'=|S^{d-2}|$ ($\omega'=2$ for $d=2$), $\sigma_r=\mathcal H^{d-1}|_{\{|x|=r\}}$, so $\sigma_r(\mathbb R^d)=\omega r^{d-1}$ and
$\int F\,d\sigma_r=r^{d-1}\int F(ry)\,d\sigma(y)$. $\hat x=x/|x|$. Thresholds:
$$\kappa_D=\frac{s+1-2d}2,\qquad \kappa_H=\frac{s+2-2d}2=\kappa_D+\frac12,\qquad\text{so}\qquad \kappa_H-\beta=-\frac s2 .$$
Since $s<d$ and $d\ge2$: $-(d-1)<\kappa_D<\kappa_H<\frac{2-d}2\le0<1+\beta$ (the first inequality is $s>1$).

## 1. The field of one sphere

**Lemma 1.1 (definition, symmetry, scaling) [proved].** Let $\rho>0$.
(a) For $|x|\ne\rho$ the integral $F_\rho(x)=\int K(x-y)\,d\sigma_\rho(y)$ converges absolutely, with
$|F_\rho(x)|\le\int|x-y|^{-s}d\sigma_\rho(y)\le\omega\rho^{d-1}\,\big||x|-\rho\big|^{-s}$.
(b) For $|x|=\rho$ and $\varepsilon>0$, the truncated integral $F_\rho^\varepsilon(x)=\int_{|x-y|>\varepsilon}K(x-y)\,d\sigma_\rho(y)$ equals
$\frac1{2\rho}\int_{|x-y|>\varepsilon}|x-y|^{1-s}d\sigma_\rho(y)\;\hat x$; it is a non-negative multiple of $\hat x$, non-decreasing as
$\varepsilon\downarrow0$, and converges to the principal value
$$F_\rho(x):=\lim_{\varepsilon\to0}F^\varepsilon_\rho(x)=\rho^{-\beta}\varphi(1)\,\hat x,\qquad
\varphi(1):=\frac12\int_{S^{d-1}}|e_1-y|^{1-s}d\sigma(y)=\omega'\,2^{-1-\beta}B\Big(\frac{1-\beta}2,\frac{d-1}2\Big)\in(0,\infty).$$
(c) $F_0:=0$ at $x=0$; for $x\ne0$, $F_\rho(x)=f(|x|,\rho)\hat x$ with $f(r,\rho)=\rho^{-\beta}\varphi(r/\rho)$, where
$\varphi(u):=\hat x\cdot F_1(x)$ for $|x|=u$ (well defined: it depends only on $u$), $\varphi(1)$ being the principal value of (b).

*Proof.* (a) For $|y|=\rho$, $|x-y|\ge||x|-\rho|$, and $\sigma_\rho(\mathbb R^d)=\omega\rho^{d-1}$.
(b) Let $O$ be orthogonal with $Ox=x$. Then $O$ preserves $\sigma_\rho$ and the set $\{y:|x-y|>\varepsilon\}$, and $K(Oz)=OK(z)$, so
$OF^\varepsilon_\rho(x)=F^\varepsilon_\rho(x)$ (the integral converges absolutely, as $|K|\le\varepsilon^{-s}$ on the domain). The orthogonal maps
fixing $x\neq0$ fix no non-zero vector of $x^\perp$ (for $d=2$, the reflection in the line $\mathbb Rx$), so
$F^\varepsilon_\rho(x)\parallel\hat x$. For $|x|=|y|=\rho$, $(x-y)\cdot\hat x=(\rho^2-x\cdot y)/\rho=|x-y|^2/(2\rho)$, so
$\hat x\cdot F^\varepsilon_\rho(x)=\frac1{2\rho}\int_{|x-y|>\varepsilon}|x-y|^{1-s}d\sigma_\rho(y)$, which increases as $\varepsilon\downarrow0$ to
$\frac1{2\rho}\int|x-y|^{1-s}d\sigma_\rho(y)$ by monotone convergence. Scaling $y=\rho y'$, $x=\rho e$ ($|e|=1$) gives
$\frac1{2\rho}\rho^{d-1}\rho^{1-s}\int|e-y'|^{1-s}d\sigma(y')=\rho^{-\beta}\varphi(1)$. Finiteness and the closed form: with $t=y_1$,
$\int_{S^{d-1}}G(y_1)d\sigma(y)=\omega'\int_{-1}^1G(t)(1-t^2)^{(d-3)/2}dt$, $|e_1-y|^2=2-2t$, and $t=1-2v$,
$$2\varphi(1)=\omega'\int_{-1}^1(2-2t)^{\frac{1-s}2}(1-t^2)^{\frac{d-3}2}dt=\omega'\,2^{d-1-s}\int_0^1v^{\frac{d-2-s}2}(1-v)^{\frac{d-3}2}dv
=\omega'\,2^{-\beta}B\Big(\frac{d-s}2,\frac{d-1}2\Big),$$
finite since $d-s>0$; and $d-s=1-\beta$.
(c) The same symmetry argument applied to the absolutely convergent integral (a) gives $F_\rho(x)\parallel\hat x$ for
$x\ne0$, and $F_\rho(0)$ is fixed by every orthogonal map, hence $0$. By rotation invariance $\hat x\cdot F_\rho(x)$ depends only
on $|x|$. Scaling: $\int G\,d\sigma_\rho=\rho^{d-1}\int G(\rho y)d\sigma(y)$ and $K(\rho z)=\rho^{-s}K(z)$ give
$F_\rho(x)=\rho^{d-1-s}F_1(x/\rho)$ (also for the truncations, with $\varepsilon/\rho$), and $d-1-s=-\beta$. $\square$

**Lemma 1.2 (signs, asymptotics, bounds) [proved].**
(a) $\varphi$ is real-analytic on $[0,1)$ and on $(1,\infty)$, and $\varphi(u)<0$ for $0<u<1$.
(b) $\varphi(u)=-\frac{\beta\omega}d\,u+O(u^2)$ as $u\to0$; and $|\varphi(u)|\le\omega s\,u(1-u)^{-s-1}$ for $0\le u<1$.
(c) $0<\varphi(u)\le\omega(u-1)^{-s}$ for $u>1$, and $u^s\varphi(u)\to\omega$ as $u\to\infty$.

*Proof.* Let $\Phi(x)=\int|x-y|^{1-s}d\sigma(y)$ for $|x|\ne1$, and write $\Phi(x)=g(|x|)$ (rotation invariance). Off the
sphere, differentiation under the integral sign is legitimate (the integrand and its $x$-derivatives of every order
are bounded uniformly for $x$ in compact subsets of $\{|x|\ne1\}$), $\nabla_x|x-y|^{1-s}=(1-s)K(x-y)$ and
$\Delta_x|x-y|^{1-s}=(1-s)(d-1-s)|x-y|^{-1-s}$. Hence $F_1=\frac1{1-s}\nabla\Phi$, i.e.
$$\varphi(u)=\frac{g'(u)}{1-s}=-\frac{g'(u)}{s-1}\quad(u\ne1),\qquad \Delta\Phi(x)=(s-1)(s+1-d)\int|x-y|^{-1-s}d\sigma(y)>0,\tag{1.1}$$
using $s>1$ and $s>d-1$. Real-analyticity: $(x,y)\mapsto|x-y|^{1-s}$ is real-analytic on $\{|x|\ne1,|y|=1\}$ with
holomorphic extensions bounded locally uniformly in $y$, so $\Phi$ (hence $g$ and $\varphi$) is real-analytic off the sphere.
(a) For $0<r<1$, $r^{1-d}(r^{d-1}g'(r))'=\Delta\Phi>0$, and $r^{d-1}g'(r)\to0$ as $r\to0$ ($g'$ is bounded near $0$, $d\ge2$). So
$r^{d-1}g'(r)>0$ on $(0,1)$, and $\varphi=-g'/(s-1)<0$ there.
(b) For $|x|\le\frac12$ and $|y|=1$, the segment from $-y$ to $x-y$ stays at distance $\ge1-|x|$ from $0$, and
$\|DK(z)\|=s|z|^{-s-1}$, so $|K(x-y)-K(-y)-DK(-y)x|\le C|x|^2$ and $|K(x-y)-K(-y)|\le s|x|(1-|x|)^{-s-1}$ (the second bound
for all $|x|<1$). Since $\int K(-y)d\sigma(y)=0$ (odd integrand) and
$\int DK(-y)d\sigma(y)=\int(I-(s+1)yy^{\mathsf T})d\sigma(y)=\omega(1-\frac{s+1}d)I=-\frac{\beta\omega}dI$ (as $\int y_iy_j\,d\sigma=\frac\omega d\delta_{ij}$
and $s+1-d=\beta$), we get $F_1(x)=-\frac{\beta\omega}dx+O(|x|^2)$ and $|F_1(x)|\le\omega s|x|(1-|x|)^{-s-1}$.
(c) The bound is Lemma 1.1(a) with $\rho=1$. Positivity follows from Lemma 1.3 below:
$u^s\varphi(u)=D(u)-\varphi(1/u)>0$ since $D(u)>0$ and $\varphi(1/u)<0$ by (a). Finally
$u^s\varphi(u)=\int\frac{1-u^{-1}y_1}{|e_1-u^{-1}y|^{s+1}}d\sigma(y)\to\omega$ by dominated convergence. $\square$

**Lemma 1.3 (inversion inequality) [proved].** For $\rho>1$ put $r=1/\rho$ and $D(\rho)=\rho^s\varphi(\rho)+\varphi(r)$. Then
$$D(\rho)=(1+r)\int_{S^{d-1}}\frac{1-y_1}{|re_1-y|^{s+1}}\,d\sigma(y)>0 .$$
Moreover $D(\rho)\le(1+r)(1-r)^{-s-1}\int(1-y_1)d\sigma\le2\omega(1-r)^{-s-1}$ (as $|re_1-y|\ge1-r$), so $D$ is bounded on
$[\lambda,\infty)$ for every $\lambda>1$; $D(\rho)\to\omega$ as $\rho\to\infty$, and $D(\rho)\to2\varphi(1)$ as $\rho\downarrow1$ (dominated convergence, using
$|re_1-y|^2=(1-r)^2+2r(1-y_1)\ge r|e_1-y|^2$ and $1-y_1=\frac12|e_1-y|^2$).

*Proof.* For $|y|=1$, $|\rho e_1-y|^2=\rho^2-2\rho y_1+1=\rho^2|re_1-y|^2$, so
$$\rho^s\varphi(\rho)=\rho^s\int\frac{\rho-y_1}{\rho^{s+1}|re_1-y|^{s+1}}d\sigma(y)=\int\frac{1-ry_1}{|re_1-y|^{s+1}}d\sigma(y),\qquad
\varphi(r)=\int\frac{r-y_1}{|re_1-y|^{s+1}}d\sigma(y),$$
both integrals converging absolutely ($|re_1-y|\ge1-r>0$). Adding, the numerator is $1-ry_1+r-y_1=(1+r)(1-y_1)\ge0$, with
equality only at $y=e_1$. $\square$

*Remark 1.4 (one dimension).* For a single atom instead of a sphere ($d=1$, the "sphere" being the one point
$y_1=1$), the same computation gives $1-y_1=0$, i.e. $D\equiv0$: this is the inversion symmetry behind Remark `rem:L`(a)
of the paper (the field of $\nu_{\lambda,\beta/2}$ is constant on the atoms). For spheres, the numerator $(1+r)(1-y_1)$ is
strictly positive off one point: curvature breaks the symmetry with a definite sign.

## 2. The configuration of spheres

Fix $\lambda>1$ and $\kappa\in\mathbb R$; put $r_j=\lambda^j$, $w_j=\lambda^{j\kappa}$ ($j\in\mathbb Z$), $\mu=\mu_{\lambda,\kappa}=\sum_jw_j\sigma_{r_j}$,
$S_j=\{|x|=r_j\}$. Note $|r_i-r_j|\ge(1-\lambda^{-1})\max(r_i,r_j)$ for $i\ne j$.

**Lemma 2.1 (basic properties) [proved].**
(a) $\mu$ is a non-atomic locally finite Borel measure iff $\kappa>-(d-1)$; then $\mu(B(0,R))\asymp R^{\kappa+d-1}$ as $R\to\infty$.
(b) For $\kappa>-(d-1)$: $\mu$ has restricted growth at infinity iff $\kappa<1+\beta$.
(c) For $\kappa>-(d-1)$: $\mu$ is diffuse iff $\kappa>\kappa_D$.
(d) $\mu$ is invariant under every orthogonal map, and under no translation $x\mapsto x+v$ with $v\ne0$. In particular, for
no $\kappa$ is $\mu$ the image of a product measure $m_{d-1}\otimes\nu$ under a rigid motion.

*Proof.* (a) $\mu(\{x\})=0$ for every $x$ (each $\sigma_r$ is non-atomic and $0$ lies on no sphere). $\mu(B(0,R))=\omega\sum_{r_j<R}\lambda^{j(\kappa+d-1)}$ is finite iff the sum over $j\to-\infty$ converges, i.e. $\kappa+d-1>0$; then it is
$\asymp R^{\kappa+d-1}$. (b) $\int_{|x|\ge1}|x|^{-s-1}d\mu=\omega\sum_{j\ge0}\lambda^{j(\kappa+d-2-s)}$, finite iff $\kappa<s+2-d=1+\beta$.
(c) Every compact set lies in some $\overline{B(0,R)}$, and only finitely many spheres meet $\{\delta\le|x|\le R\}$ for $\delta>0$; on
finitely many spheres the energy is finite (see the self term below). So diffuseness is decided near $0$. Self terms:
$\iint_{S_j\times S_j}|x-y|^{1-s}d\sigma_{r_j}d\sigma_{r_j}=r_j^{2d-1-s}E_0$ with $E_0=\omega\cdot2\varphi(1)\in(0,\infty)$; cross terms, $i<j$:
$\iint_{S_i\times S_j}|x-y|^{1-s}\le\omega^2r_i^{d-1}r_j^{d-1}((1-\lambda^{-1})r_j)^{1-s}$ and $\ge\omega^2r_i^{d-1}r_j^{d-1}(2r_j)^{1-s}$. Hence
$\sum_{i,j\le0}w_iw_j\iint_{S_i\times S_j}|x-y|^{1-s}\asymp\sum_{j\le0}\lambda^{j(2\kappa+2d-1-s)}$ (the sum over $i<j$ of $\lambda^{i(\kappa+d-1)}$
is $\asymp\lambda^{j(\kappa+d-1)}$), which is finite iff $2\kappa+2d-1-s>0$, i.e. $\kappa>\kappa_D$.
(d) Rotation invariance is clear. Let $v\ne0$ and suppose $\tau_{v\#}\mu=\mu$; then $\operatorname{supp}\mu+v=\operatorname{supp}\mu$, where
$\operatorname{supp}\mu=\{0\}\cup\bigcup_jS_j$. The set $S_0+v\subset\operatorname{supp}\mu$ is connected and contains the points
$(1+|v|)\hat v$ and $(1-|v|)\hat v$, so $\{|z|:z\in S_0+v\}$ is the non-degenerate interval $[\,|1-|v||,1+|v|\,]$, which is not
contained in the countable set $\{0\}\cup\{r_j\}$. A product measure $m_{d-1}\otimes\nu$ is invariant under the translations by
$\mathbb R^{d-1}\times\{0\}$, and its image under a rigid motion $Tx=Ox+b$ is invariant under the translations by
$O(\mathbb R^{d-1}\times\{0\})\ne\{0\}$. $\square$

**Lemma 2.2 (the field of $\mu$) [proved].** Let $-(d-1)<\kappa<1+\beta$. For every $x\ne0$ the series
$F(x)=\sum_{j\in\mathbb Z}w_jF_{r_j}(x)$ (principal value in the term with $r_j=|x|$, if any) converges absolutely, and
$F(x)=\Psi(|x|)\hat x$ with
$$\Psi(r)=\sum_{j\in\mathbb Z}\lambda^{j(\kappa-\beta)}\varphi(r\lambda^{-j}),\qquad \Psi(\lambda r)=\lambda^{\kappa-\beta}\Psi(r)\quad(r>0).$$
In particular $\Psi(r_i)=\lambda^{i(\kappa-\beta)}\Psi(1)$, and
$$\Psi(1)=\Psi_\lambda(\kappa):=\varphi(1)+\sum_{j\ge1}\Big[\lambda^{j(\kappa-\beta)}\varphi(\lambda^{-j})+\lambda^{-j(\kappa-\beta)}\varphi(\lambda^j)\Big].$$

*Proof.* By Lemma 1.1(c), $w_jF_{r_j}(x)=\lambda^{j\kappa}r_j^{-\beta}\varphi(|x|/r_j)\hat x=\lambda^{j(\kappa-\beta)}\varphi(|x|\lambda^{-j})\hat x$. Fix
$r=|x|$. Terms with $r\lambda^{-j}\le\lambda^{-1}$: by Lemma 1.2(b), $|\varphi(u)|\le\omega s(1-\lambda^{-1})^{-s-1}u$ for $u\le\lambda^{-1}$, so these
terms are bounded by $C r\lambda^{j(\kappa-\beta-1)}$, summable as $j\to+\infty$ since $\kappa<1+\beta$. Terms with $r\lambda^{-j}\ge\lambda$: by Lemma
1.2(c), $|\varphi(u)|\le\omega(1-\lambda^{-1})^{-s}u^{-s}$ for $u\ge\lambda$, so they are bounded by $Cr^{-s}\lambda^{j(\kappa-\beta+s)}=Cr^{-s}\lambda^{j(\kappa+d-1)}$,
summable as $j\to-\infty$. At most two terms remain, finite by Lemma 1.1. The scaling identity follows by the index shift
$j\mapsto j+1$, and $\Psi(1)$ is the series regrouped by $j\leftrightarrow-j$. $\square$

**Proposition 2.3 (pointwise criterion for $\mu_{\lambda,\kappa}$) [proved].** Let $\kappa_H<\kappa<1+\beta$. Then $\mu$ is a diffuse measure
with restricted growth, $F$ is locally $\mu$-integrable, and for every $f\in\operatorname{Lip}_0(\mathbb R^d)$ with $\int f\,d\mu=0$,
$$\langle R(f\mu),1\rangle_\mu=-\int f(x)F(x)\,d\mu(x)\qquad(\text{absolutely convergent}).\tag{2.1}$$
Consequently $\mu$ is reflectionless iff $\Psi_\lambda(\kappa)=0$.

*Proof.* Diffuseness and restricted growth: Lemma 2.1, since $\kappa>\kappa_H>\kappa_D>-(d-1)$. Let
$\operatorname{supp}f\subset\overline{B(0,R_0)}$, choose $R\ge2R_0+1$ with $R\notin\{r_j\}$, and let $U=B(0,R)$; then
$\operatorname{dist}(\operatorname{supp}f,\mathbb R^d\setminus U)\ge1$ and (0.1) holds.

*Far part.* For $|x|\ge R$ and $|y|\le R_0$, $|K(x-y)-K(x)|\le s2^{s+1}R_0|x|^{-s-1}$ (segment argument, $|x|\ge2R_0$). Since
$\int f\,d\mu=0$, $R(f\mu)(x)=\int[K(x-y)-K(x)]f(y)d\mu(y)$, and by restricted growth Fubini's theorem applies:
$$\int_{U^c}R(f\mu)\,d\mu=\int f(y)\Big[\int_{U^c}\big(K(x-y)-K(x)\big)d\mu(x)\Big]d\mu(y)=-\int f(y)F^{\rm out}(y)\,d\mu(y),$$
where $F^{\rm out}(y)=\int_{U^c}[K(y-x)-K(-x)]d\mu(x)$ (oddness of $K$). For $|y|\le R_0$ the integrand is absolutely integrable,
so $F^{\rm out}(y)=\sum_{r_j>R}w_j\int[K(y-x)-K(-x)]d\sigma_{r_j}(x)$; in each term both pieces converge absolutely
($|y-x|\ge r_j-R_0$, $|x|=r_j$), $\int K(-x)d\sigma_{r_j}(x)=0$ (odd), and $\int K(y-x)d\sigma_{r_j}(x)=F_{r_j}(y)$. So
$F^{\rm out}(y)=\sum_{r_j>R}w_jF_{r_j}(y)$.

*Near part.* Let $I=\frac12\iint_{U\times U}K(x-y)[f(y)-f(x)]d\mu d\mu$. The integrand is bounded by $\operatorname{Lip}(f)|x-y|^{1-s}$,
integrable by diffuseness, and the diagonal is $\mu\times\mu$-null ($\mu$ is non-atomic), so $I=\lim_{\varepsilon\to0}I^\varepsilon$, $I^\varepsilon$ being
the integral over $\{|x-y|>\varepsilon\}$. For fixed $\varepsilon$ the two halves converge absolutely ($|K|\le\varepsilon^{-s}$, $\mu(U)<\infty$);
exchanging the variables in the half with $f(y)$ and using oddness,
$$I^\varepsilon=-\int_Uf(x)F^\varepsilon_U(x)\,d\mu(x),\qquad F^\varepsilon_U(x)=\int_{U\cap\{|x-y|>\varepsilon\}}K(x-y)\,d\mu(y)=\sum_{r_j<R}w_j\int_{|x-y|>\varepsilon}K(x-y)\,d\sigma_{r_j}(y).$$
Fix $x\in S_i$ with $r_i<R$. As $\varepsilon\to0$, the $j$-th term tends to $w_jF_{r_j}(x)$: for $j\ne i$ it equals $w_jF_{r_j}(x)$ as soon as
$\varepsilon<|r_i-r_j|$, and for $j=i$ use Lemma 1.1(b). Domination, uniformly in $\varepsilon$: the $i$-th term has norm
$\le w_ir_i^{-\beta}\varphi(1)$ (Lemma 1.1(b)); for $j\ne i$, $|\int_{|x-y|>\varepsilon}K(x-y)d\sigma_{r_j}(y)|\le\omega r_j^{d-1}|r_i-r_j|^{-s}
\le\omega(1-\lambda^{-1})^{-s}r_j^{d-1}\max(r_i,r_j)^{-s}$. Summing (with $J_R=\max\{j:r_j<R\}$ and $q=\lambda^{\kappa-\beta}$):
$$\sum_{j<i}w_j\omega r_j^{d-1}r_i^{-s}=\frac{\omega\,\lambda^{i(\kappa-\beta)}}{\lambda^{\kappa+d-1}-1},\qquad
\sum_{i<j\le J_R}w_jr_j^{d-1-s}=\sum_{i<j\le J_R}q^j\le C_1\big(q^i+q^{J_R}+(J_R-i)\big),$$
so the series is dominated by $G(x)=C\big(\lambda^{i(\kappa-\beta)}+1+|i|\big)$ on $S_i$, with $C=C(\lambda,\kappa,R,d,s)$. By dominated
convergence for series, $F^\varepsilon_U(x)\to F_U(x):=\sum_{r_j<R}w_jF_{r_j}(x)$, and $|F^\varepsilon_U|\le G$. Now
$$\int_{B(0,R)}G\,d\mu\le C\omega\sum_{i\le J_R}\lambda^{i(\kappa+d-1)}\big(\lambda^{i(\kappa-\beta)}+1+|i|\big)<\infty,$$
because $\kappa+d-1>0$ and $2\kappa+d-1-\beta>0$; the latter is exactly $\kappa>\kappa_H$ (as $d-1-\beta=2d-2-s$). Dominated
convergence in $x$ gives $I=-\int f F_U\,d\mu$.

*Conclusion.* By (0.1), $\langle R(f\mu),1\rangle_\mu=-\int f(F_U+F^{\rm out})d\mu=-\int fF\,d\mu$, since $F_U+F^{\rm out}=F$ on
$\operatorname{supp}f\cap\operatorname{supp}\mu\setminus\{0\}$ (Lemma 2.2) and $\mu(\{0\})=0$. The same bounds show $F\in L^1_{\rm loc}(\mu)$ (on $B(0,R)$,
$|F|\le G+\sup_{|y|\le R}|F^{\rm out}(y)|$, the latter finite by Lemma 2.2's estimates; apply with arbitrarily large $R$).
If $\Psi_\lambda(\kappa)=0$, then $\Psi(r_i)=0$ for all $i$ (Lemma 2.2), $F=0$ $\mu$-a.e., and $\mu$ is reflectionless by (2.1).
Conversely, let $\mu$ be reflectionless; fix $e\in\operatorname{Lip}_0$ with $\int e\,d\mu=1$ and put $c=\int eF\,d\mu\in\mathbb R^d$. For
$h\in\operatorname{Lip}_0$, $h-(\int h\,d\mu)e$ has mean zero, so $\int h(F-c)\,d\mu=0$; the locally finite vector measure $(F-c)\mu$
annihilates $\operatorname{Lip}_0$, hence $C_c$, so $F=c$ $\mu$-a.e. On $S_0$ this says $\Psi(1)\hat x=c$ for $\sigma$-a.e. $x\in S_0$; a
$\sigma$-full subset of $S_0$ contains two points with different $\hat x$, so $\Psi(1)=0$. $\square$

## 3. The main theorem

**Theorem C1 [proved].** Let $d\ge2$, $s\in(d-1,d)$, $\beta=s-d+1$, $\kappa_H=\frac{s+2-2d}2$, $\lambda>1$.
(i) $\Psi_\lambda$ is continuous and strictly decreasing on $(-(d-1),1+\beta)$, and $\Psi_\lambda(\kappa)\to-\infty$ as $\kappa\uparrow1+\beta$.
(ii) $\Psi_\lambda(\kappa_H)=\varphi(1)+\sum_{j\ge1}\lambda^{-js/2}D(\lambda^j)>0$.
(iii) Hence there is exactly one $\kappa^*=\kappa^*(\lambda)\in(-(d-1),1+\beta)$ with $\Psi_\lambda(\kappa^*)=0$, and $\kappa_H<\kappa^*<1+\beta$.
(iv) $\mu_{\lambda,\kappa^*}=\sum_{j\in\mathbb Z}\lambda^{j\kappa^*}\sigma_{\lambda^j}$ is reflectionless for the $s$-Riesz transform. For $\kappa\in(\kappa_H,1+\beta)$,
$\kappa\ne\kappa^*$, $\mu_{\lambda,\kappa}$ is diffuse with restricted growth but not reflectionless.
(v) $\mu_{\lambda,\kappa^*}$ is invariant under all rotations and under no non-zero translation; it is not the image of a
product measure under a rigid motion. Its support is $\{0\}\cup\bigcup_j\{|x|=\lambda^j\}$, the origin carries no mass, and
$\mu_{\lambda,\kappa^*}(B(0,R))\asymp R^{\kappa^*+d-1}$.

*Proof.* (i) Write $\Psi_\lambda(\kappa)=\varphi(1)+\sum_{j\ge1}a_j(\kappa)+\sum_{j\ge1}b_j(\kappa)$ with
$a_j=\lambda^{j(\kappa-\beta)}\varphi(\lambda^{-j})$, $b_j=\lambda^{-j(\kappa-\beta)}\varphi(\lambda^j)$. By Lemma 1.2, $\varphi(\lambda^{-j})<0<\varphi(\lambda^j)$, so
every $a_j$ and every $b_j$ is strictly decreasing in $\kappa$. Continuity: on $[\kappa_1,\kappa_2]\subset(-(d-1),1+\beta)$,
$|a_j|\le\omega s(1-\lambda^{-1})^{-s-1}\lambda^{j(\kappa_2-1-\beta)}$ and $|b_j|\le\omega(1-\lambda^{-1})^{-s}\lambda^{-j(\kappa_1+d-1)}$ (Lemma 1.2(b),(c);
$-(\kappa-\beta)-s=-(\kappa+d-1)$), so both series converge uniformly (Weierstrass). Limit: $u\mapsto|\varphi(u)|/u$ is continuous and
positive on $(0,\lambda^{-1}]$ with the positive limit $\beta\omega/d$ at $0$ (Lemma 1.2(a),(b)), so $|\varphi(u)|\ge c_1u$ there with
$c_1>0$; thus $\sum_ja_j\le-c_1\sum_{j\ge1}\lambda^{j(\kappa-1-\beta)}\to-\infty$ as $\kappa\uparrow1+\beta$, while $0<\sum_jb_j\le\sum_jb_j(0)<\infty$ for
$\kappa\ge0$.
(ii) At $\kappa=\kappa_H$, $\kappa-\beta=-s/2$, and $a_j+b_j=\lambda^{-js/2}\big[\varphi(\lambda^{-j})+\lambda^{js}\varphi(\lambda^j)\big]=\lambda^{-js/2}D(\lambda^j)>0$
by Lemma 1.3.
(iii) Intermediate value theorem and strict monotonicity; $\Psi_\lambda>0$ on $(-(d-1),\kappa_H]$ by (i), (ii).
(iv) Proposition 2.3, applicable since $\kappa_H<\kappa^*<1+\beta$, and strict monotonicity for the second claim.
(v) Lemma 2.1(a),(d). $\square$

**Corollary C2 (answer to `prob:nonproduct`) [proved].** For every $d\ge2$ and $s\in(d-1,d)$ there are reflectionless
measures for the $s$-Riesz transform that are not images of product measures under rigid motions; in fact, a
one-parameter family $\{\mu_{\lambda,\kappa^*(\lambda)}\}_{\lambda>1}$ of rotation-invariant ones (pairwise distinct, since
$\operatorname{supp}\mu_{\lambda,\kappa^*(\lambda)}$ determines $\lambda$); their dilates and positive multiples are reflectionless as well (the proof
of Theorem C1 applies verbatim to $\sum_j\lambda^{j\kappa}\sigma_{t\lambda^j}$, $t>0$). None of them is nice in the sense of [JN2]
($\mu(B(x,r))\le\Lambda r^s$ for all balls): for $x$ on a sphere and small $r$, $\mu(B(x,r))\asymp r^{d-1}\gg r^s$. This is consistent with
[JN2, Prop. 3.3] as quoted in §1.2 of the paper (for $s\in(d-1,d)$ the only nice reflectionless measure is $0$).

## 4. Where the exponent lies: $\kappa^*(\lambda)$ fills $(1,1+\beta)$

**Lemma 4.1 (local estimates) [proved].** There is $C=C(d,s)$ such that
(a) $|\varphi^{(m)}(u)|\le C|u-1|^{-\beta-m}$ for $m=0,1,2$ and $u\in[\frac12,2]\setminus\{1\}$;
(b) $|\varphi'|+|\varphi''|\le C$ on $[0,\frac12]$, and $|\varphi|+|\varphi'|+|\varphi''|\le Cu^{-s}$ on $[2,\infty)$;
(c) $\varphi(u)+\varphi(1/u)=2\varphi(1)+O(|u-1|^{1-\beta})$ as $u\to1$.

*Proof.* $\varphi^{(m)}(u)=e_1\cdot\partial_u^mF_1(ue_1)$ and $|D^mK(z)|\le C_m|z|^{-s-m}$, so $|\varphi^{(m)}(u)|\le C_m\int|ue_1-y|^{-s-m}d\sigma(y)$.
With $v=1-y_1$, $|ue_1-y|^2=(u-1)^2+2uv\ge(u-1)^2+v$ for $u\ge\frac12$, and for $a>d-1$,
$\int|ue_1-y|^{-a}d\sigma\le\omega'\int_0^2((u-1)^2+v)^{-a/2}v^{\frac{d-3}2}(2-v)^{\frac{d-3}2}dv\le C_a|u-1|^{d-1-a}$ (for $d=2$ the factor
$(2-v)^{-1/2}$ is integrable and the other factor is bounded near $v=2$). Take $a=s+m$; $d-1-s=-\beta$. This gives (a); (b) follows
from $|ue_1-y|\ge\frac12$ for $u\le\frac12$ and $|ue_1-y|\ge u/2$ for $u\ge2$. (c) By symmetry take $u=r<1$, $\delta=1-r\le\frac12$. By Lemma 1.3,
$\varphi(r)+\varphi(1/r)=D(1/r)-(r^{-s}-1)\varphi(1/r)$, and the last term is $O(\delta\cdot\delta^{-\beta})$ by (a). Next
$D(1/r)=(1+r)I(r)$ with $I(r)=\int(1-y_1)|re_1-y|^{-s-1}d\sigma$ and $I(1)=\frac12\int|e_1-y|^{1-s}d\sigma=\varphi(1)$. With $p=\frac{s+1}2$,
$|re_1-y|^2=\delta^2+2(1-\delta)v$, and the weight $v\cdot v^{(d-3)/2}$: the part $v\le\delta^2$ of $|I(r)-I(1)|$ is at most
$C\int_0^{\delta^2}v^{\frac{d-1}2}(\delta^{-2p}+v^{-p})dv\le C\delta^{d-s}$, and on $v\ge\delta^2$ the mean value theorem gives a difference
$\le C(\delta^2+\delta v)v^{-p-1}$, whose integral against $v^{\frac{d-1}2}dv$ is $\le C\delta^2\cdot\delta^{d-s-2}+C\delta$ (note
$\frac{d-1}2-p>-1>\frac{d-3}2-p$). So $D(1/r)=2\varphi(1)+O(\delta^{1-\beta})$, since $d-s=1-\beta$. $\square$

**Lemma 4.2 (Mellin transform of the sphere field) [proved; uses the classical Riesz composition formula].** For
complex $\kappa$ with $-(d-1)<\operatorname{Re}\kappa<1+\beta$, the integral $M(\kappa)=\int_0^\infty u^{\beta-\kappa-1}\varphi(u)\,du$ converges absolutely,
$M$ is holomorphic there, and
$$M(\kappa)=\frac{2\pi^{d/2}\,\Gamma(1-\frac\beta2)}{(s-1)\,\Gamma(\frac{s-1}2)}\cdot
\frac{\Gamma(\frac{d-1+\kappa}2)\,\Gamma(\frac{\beta+1-\kappa}2)}{\Gamma(\frac{1-\kappa}2)\,\Gamma(\frac{2d-s+\kappa}2)} .\tag{4.1}$$
On the real interval $(-(d-1),1+\beta)$, $M$ is real, $M'<0$, $M>0$ on $(-(d-1),1)$, $M(1)=0$, and $M<0$ on $(1,1+\beta)$.

*Proof.* Absolute convergence: near $0$, $|\varphi(u)|\le Cu$ (Lemma 1.2(b)) and $\beta-\operatorname{Re}\kappa+1>0$; near $1$, Lemma 4.1(a); near $\infty$,
$|\varphi(u)|\le Cu^{-s}$ and $\beta-\operatorname{Re}\kappa-1-s<-1$, i.e. $\operatorname{Re}\kappa>1-d$. Local uniformity gives holomorphy. For real $\kappa$, the
integrand $u^{\beta-\kappa-1}\varphi(u)$ is strictly decreasing in $\kappa$ for each $u\ne1$ ($\varphi<0$ on $(0,1)$, $\varphi>0$ on $(1,\infty)$), and
differentiating under the integral sign, $M'(\kappa)=\int(-\log u)u^{\beta-\kappa-1}\varphi(u)du<0$.
*Closed form.* The classical composition formula for Riesz kernels (the kernel form of $I_{\alpha_1}I_{\alpha_2}=I_{\alpha_1+\alpha_2}$; e.g.
Stein, *Singular integrals*, Ch. V §1, or Landkof, *Foundations of modern potential theory*, (1.1.3)) states: *for
$\alpha_1,\alpha_2>0$ with $\alpha_1+\alpha_2<d$ and $x\ne0$, $\int_{\mathbb R^d}|x-y|^{\alpha_1-d}|y|^{\alpha_2-d}dy=\frac{\gamma(\alpha_1)\gamma(\alpha_2)}{\gamma(\alpha_1+\alpha_2)}|x|^{\alpha_1+\alpha_2-d}$, where
$\gamma(\alpha)=\pi^{d/2}2^\alpha\Gamma(\frac\alpha2)/\Gamma(\frac{d-\alpha}2)$.* Let $\kappa\in(1-d,\beta-1)$ be real (a non-empty interval, since $\beta>2-d$), and
take $\alpha_1=d-(s-1)=2-\beta$, $\alpha_2=d-(1-\kappa)=d-1+\kappa$; then $\alpha_1,\alpha_2>0$ and $\alpha_1+\alpha_2<d$. So
$P(x)=\int|x-y|^{1-s}|y|^{\kappa-1}dy=c\,|x|^{\kappa+1-\beta}$ with $c=\gamma(\alpha_1)\gamma(\alpha_2)/\gamma(\alpha_1+\alpha_2)$. Since $|K(x-y)||y|^{\kappa-1}$ is
integrable in $y$, locally uniformly in $x\ne0$ ($s<d$, $\kappa-1>-d$, $\kappa-1-s<-d$), $\nabla P=(1-s)\int K(\cdot-y)|y|^{\kappa-1}dy$. On the other
hand, polar coordinates and Fubini give $\int K(e_1-y)|y|^{\kappa-1}dy=\int_0^\infty\rho^{\kappa-1}F_\rho(e_1)d\rho=\big[\int_0^\infty\rho^{\kappa-1-\beta}\varphi(1/\rho)d\rho\big]e_1
=M(\kappa)e_1$. Hence $M(\kappa)=\frac{c(\kappa+1-\beta)}{1-s}$; writing out $c$ and using $(\kappa+1-\beta)\Gamma(\frac{\beta-1-\kappa}2)=-2\Gamma(\frac{\beta+1-\kappa}2)$ gives
(4.1) on $(1-d,\beta-1)$, and (4.1) on the whole strip follows by analytic continuation. The sign statements follow from
(4.1): for $\kappa\in(-(d-1),1)$ all Gamma arguments are positive ($2d-s+\kappa>d-s+1>0$); at $\kappa=1$, $1/\Gamma(0)=0$; for
$\kappa\in(1,1+\beta)$, $\frac{1-\kappa}2\in(-\frac\beta2,0)$, so $\Gamma(\frac{1-\kappa}2)<0$. $\square$

*Remark.* $M(\kappa)$ is the radial field at $e_1$ of the density $|x|^{\kappa-1}dm_d=\int_0^\infty\rho^{\kappa-1}\sigma_\rho\,d\rho$. $M(1)=0$ says that
Lebesgue measure has zero field when it is truncated by balls centred at the origin; directly,
$\int_{B(0,R)}K(e_1-y)dy=\int_{B(0,R)}K(e_1-y)dy-\int_{B(e_1,R)}K(e_1-y)dy=O(R^{d-1}(R-1)^{-s})\to0$.

**Lemma 4.3 (Poisson summation) [proved].** Let $\lambda=e^\varepsilon>1$ and $\kappa\in(-(d-1),1+\beta)$ real. Then
$$\Psi_\lambda(\kappa)=\frac1\varepsilon\lim_{N\to\infty}\sum_{|n|\le N}M\Big(\kappa-\frac{2\pi in}\varepsilon\Big)=\frac1\varepsilon\Big[M(\kappa)+2\sum_{n\ge1}\operatorname{Re}M\Big(\kappa-\frac{2\pi in}\varepsilon\Big)\Big],$$
the last series being convergent.

*Proof.* Let $h(t)=e^{t(\kappa-\beta)}\varphi(e^{-t})$ ($t\ne0$), $h(0)=\varphi(1)$. By Lemma 2.2, $\Psi_\lambda(\kappa)=\sum_jh(j\varepsilon)$. By Lemmas 1.2, 4.1,
$|h(t)|\le C|t|^{-\beta}$ and $|h''(t)|\le C|t|^{-\beta-2}$ for $0<|t|\le\log2$, while $h,h',h''$ decay like $e^{-c|t|}$ at $\pm\infty$, with
$c=\min(1+\beta-\kappa,\kappa+d-1)>0$. So $h\in L^1(\mathbb R)$ and $\hat h(\xi)=\int h(t)e^{-i\xi t}dt=M(\kappa-i\xi)$ (substitute $u=e^{-t}$). The
$\varepsilon$-periodic function $P(t)=\sum_jh(t+j\varepsilon)$ lies in $L^1(0,\varepsilon)$, its Fourier coefficients are $\varepsilon^{-1}\hat h(2\pi n/\varepsilon)$, and $P(0)=\Psi_\lambda(\kappa)$.
Dini's test at $0$ (*if $P\in L^1(\mathbb T)$ and $\int_0^\eta|P(t)+P(-t)-2A|\,t^{-1}dt<\infty$, the symmetric partial sums of the Fourier
series of $P$ at $0$ converge to $A$*) applies with $A=P(0)$: for $|t|\le\varepsilon/2$,
$\sum_{j\ne0}|h(j\varepsilon+t)+h(j\varepsilon-t)-2h(j\varepsilon)|\le t^2\sum_{j\ne0}\sup_{|\tau-j\varepsilon|\le\varepsilon/2}|h''(\tau)|=O(t^2)$, and, with $u=e^{-t}$,
$h(t)+h(-t)=u^{\beta-\kappa}\varphi(u)+u^{\kappa-\beta}\varphi(1/u)=\varphi(u)+\varphi(1/u)+O(|t|^{1-\beta})=2\varphi(1)+O(|t|^{1-\beta})$ by Lemma 4.1. Finally
$\hat h(-\xi)=\overline{\hat h(\xi)}$ since $h$ is real. $\square$

**Lemma 4.4 (phase) [proved].** For every $\xi>0$, $0<\arg M(1-i\xi)<\frac\pi2$; in particular $\operatorname{Re}M(1-i\xi)>0$.

*Proof.* Put $\eta=\xi/2$, $A=\frac d2$, $B=\frac\beta2$. In (4.1) at $\kappa=1-2i\eta$, using $1/\Gamma(i\eta)=i\eta/\Gamma(1+i\eta)$ and
$\frac{2d-s+1}2=A+1-B$,
$$M(1-i\xi)=C_0\,i\eta\,\frac{\Gamma(A-i\eta)\,\Gamma(B+i\eta)}{\Gamma(1+i\eta)\,\Gamma(A+1-B-i\eta)},\qquad C_0=\frac{2\pi^{d/2}\Gamma(1-B)}{(s-1)\Gamma(\frac{s-1}2)}>0 .$$
For $x>0$ let $\theta(x)=\operatorname{Im}\log\Gamma(x+i\eta)$ (principal branch); then $\arg\Gamma(x-i\eta)=-\theta(x)$, and
$\theta'(x)=\operatorname{Im}\psi(x+i\eta)=\sum_{k\ge0}\frac{\eta}{(x+k)^2+\eta^2}$ ($\psi$ the digamma function), which is positive and strictly decreasing
in $x>0$. Hence an argument of $M(1-i\xi)$ is
$$\frac\pi2-\int_B^1\theta'(x)\,dx+\int_A^{A+1-B}\theta'(x)\,dx .$$
The two intervals have the same length $1-B$, and the second is the first translated by $A-B>0$ (as $A\ge1>B$), so the
second integral is smaller than the first: the argument is $<\frac\pi2$. And
$\int_B^1\theta'=\sum_{k\ge0}[\arctan\frac{k+1}\eta-\arctan\frac{k+B}\eta]<\sum_{k\ge0}[\arctan\frac{k+1}\eta-\arctan\frac k\eta]=\frac\pi2$, so the argument is $>0$. $\square$

**Theorem C3 [proved].** Let $\kappa^*(\lambda)$ be the exponent of Theorem C1.
(i) $\lambda\mapsto\kappa^*(\lambda)$ is continuous on $(1,\infty)$.
(ii) $\kappa^*(\lambda)>1$ for every $\lambda>1$.
(iii) $|\kappa^*(\lambda)-1|\le C(\log\lambda)^{1-\beta}$ for $1<\lambda\le2$, with $C=C(d,s)$; in particular $\kappa^*(\lambda)\to1$ as $\lambda\downarrow1$.
(iv) $\kappa^*(\lambda)\to1+\beta$ as $\lambda\to\infty$.
(v) $\{\kappa^*(\lambda):\lambda>1\}=(1,1+\beta)$. Consequently, for every $a\in(d,d+\beta)$ there is a rotation-invariant reflectionless
measure $\mu$ (namely $\mu_{\lambda,\kappa^*(\lambda)}$ with $\kappa^*(\lambda)=a-d+1$) with $\mu(B(0,R))\asymp R^a$ as $R\to\infty$ and as $R\to0$.

*Proof.* (i) On $[\lambda_1,\lambda_2]\times[\kappa_1,\kappa_2]\subset(1,\infty)\times(-(d-1),1+\beta)$ the bounds in the proof of Theorem C1(i) hold
uniformly (replace $\lambda$ by $\lambda_1$ in them), so $(\lambda,\kappa)\mapsto\Psi_\lambda(\kappa)$ is jointly continuous. Given $\lambda_0$ and $\delta>0$ small,
$\Psi_{\lambda_0}(\kappa^*_0-\delta)>0>\Psi_{\lambda_0}(\kappa^*_0+\delta)$ by strict monotonicity; by continuity these inequalities persist for $\lambda$ near $\lambda_0$, so
$|\kappa^*(\lambda)-\kappa^*_0|<\delta$.
(ii) By Lemma 4.3 with $\kappa=1$ and Lemma 4.2, $\Psi_\lambda(1)=\frac2\varepsilon\sum_{n\ge1}\operatorname{Re}M(1-\frac{2\pi in}\varepsilon)$, a convergent series of positive
terms (Lemma 4.4). So $\Psi_\lambda(1)>0$, and $\kappa^*>1$ because $\Psi_\lambda$ is strictly decreasing with zero $\kappa^*$.
(iii) Riemann sums. Let $\mathcal K=[\frac12,1+\frac\beta2]$ and $h_\kappa$ as in the proof of Lemma 4.3; the bounds there are uniform for
$\kappa\in\mathcal K$, and also $|h_\kappa'(t)|\le C|t|^{-\beta-1}$ for $0<|t|\le\log2$. Pair $\varepsilon h(j\varepsilon)$ with $\int_{j\varepsilon}^{(j+1)\varepsilon}h$ for $j\ge1$ and
with $\int_{(j-1)\varepsilon}^{j\varepsilon}h$ for $j\le-1$; each difference is at most $\varepsilon\int|h'|$ over the interval, and the uncovered piece is
$(-\varepsilon,\varepsilon)$. Hence
$$\big|\varepsilon\Psi_{e^\varepsilon}(\kappa)-M(\kappa)\big|\le\varepsilon\varphi(1)+\int_{-\varepsilon}^\varepsilon|h|+\varepsilon\int_{|t|\ge\varepsilon}|h'|\le C\varepsilon^{1-\beta}\qquad(\kappa\in\mathcal K,\ 0<\varepsilon\le\log2).$$
Let $c=\min_{\mathcal K}|M'|>0$. For $\delta\in(0,\frac\beta2]$, $M(1+\delta)\le-c\delta$ (Lemma 4.2). If $C\varepsilon^{1-\beta}<c\delta$, then $\Psi_{e^\varepsilon}(1+\delta)<0$, so
$\kappa^*<1+\delta$. With (ii), $|\kappa^*-1|\le\frac{2C}c\varepsilon^{1-\beta}$ when this is $\le\frac\beta2$; otherwise use $|\kappa^*-1|<\beta$.
(iv) Fix $\kappa\in(1,1+\beta)$. With $a_j,b_j$ as in Theorem C1(i),
$|\sum_ja_j|\le\omega s(1-\lambda^{-1})^{-s-1}\frac{\lambda^{\kappa-\beta-1}}{1-\lambda^{\kappa-\beta-1}}\to0$ and $0<\sum_jb_j\le\omega(1-\lambda^{-1})^{-s}\sum_{j\ge1}\lambda^{-j(\kappa+d-1)}\to0$ as
$\lambda\to\infty$. So $\Psi_\lambda(\kappa)\to\varphi(1)>0$, hence $\kappa^*(\lambda)>\kappa$ for large $\lambda$.
(v) By (i), the set is an interval; by (ii) and Theorem C1(iii) it lies in $(1,1+\beta)$; by (iii) and (iv) its infimum is $1$ and its
supremum $1+\beta$. Growth: $\mu(B(0,R))=\omega\sum_{\lambda^j<R}\lambda^{j(\kappa^*+d-1)}\asymp R^{\kappa^*+d-1}$ for all $R>0$. $\square$

*Remark 4.5.* (a) Lemma 4.3 also gives, for every real $\kappa$, $\varepsilon\Psi_\lambda(\kappa)=M(\kappa)+2\sum_{n\ge1}\operatorname{Re}M(\kappa-2\pi in/\varepsilon)$; the $n=0$
term is the continuum (the radial density $|x|^{\kappa-1}$, whose only reflectionless exponent is $\kappa=1$), and the $n\ne0$ terms
are the discreteness corrections. Theorem C3(ii) says the corrections are positive at the continuum exponent.
(b) By Stirling's formula the argument in Lemma 4.4 is $\frac\pi2-\frac{(A-B)(1-B)}\eta+O(\eta^{-2})$, so $\operatorname{Re}M(1-i\xi)\asymp\xi^{\beta-2}$; this
matches `mellin.out`, check (4), to 6 digits [numerical].
(c) Numerically $\kappa^*$ is strictly increasing in $\lambda$ (`spheres.out`); we do not prove this [numerical].

## 5. Dimension one: the exponents of Theorem L exceed $1+\frac\beta2$

Notation of the paper: $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$, $G_\lambda=\{\lambda^m:m\in\mathbb Z\}$, $\nu_{\lambda,\kappa}=\sum_{q\in G_\lambda}q^\kappa\delta_q$ ($0<\kappa<1+\beta$),
and $D(\kappa)=W(\lambda)-W(1)=\sum_{q\in G_\lambda}q^\kappa[k(\lambda-q)-k(1-q)]$ (paper, Lemma `lem:geometric`(c) and its proof). From the proof of
Theorem `thm:L`(ii),(iii) and Lemma `lem:pointwise`: *for $\frac\beta2<\kappa<1+\beta$, $\nu_{\lambda,\kappa}$ is $k$-reflectionless if and only if $D(\kappa)=0$*.
(If $D(\kappa)=0$ the induction in the proof of (ii) applies; conversely, (H1) holds for $\kappa>\frac\beta2$ by Lemma `lem:geometric`(a),
so a $k$-reflectionless $\nu_{\lambda,\kappa}$ has $W$ constant on the atoms by Lemma `lem:pointwise`, whence $D(\kappa)=0$.)

**Lemma 5.1 (the symbol) [proved].** For $0<\operatorname{Re}z<\beta$,
$$H(z):=\int_0^\infty u^{z-1}k(1-u)\,du=B(z,1-\beta)-B(\beta-z,1-\beta)=c_\beta\,\frac{\Gamma(z)\,\Gamma(\beta-z)}{\Gamma(\frac\beta2-z)\,\Gamma(1+z-\frac\beta2)},\qquad
c_\beta=2\cos\tfrac{\pi\beta}2\,\Gamma(1-\beta)>0 .$$
The right side is meromorphic on $\mathbb C$. In the closed strip $\beta\le\operatorname{Re}z\le1+\frac\beta2$ its only pole is $z=\beta$, a simple pole with
$H(z)=\frac{C_\beta'}{z-\beta}+O(1)$, $C'_\beta=\frac{c_\beta\Gamma(\beta)}{|\Gamma(-\beta/2)|\,\Gamma(1+\beta/2)}>0$. Moreover $H(\kappa)>0$ for real $\kappa\in(\beta,1+\frac\beta2)$,
$H(1+\frac\beta2)=0$, and $|H(z)|\le C(1+|\operatorname{Im}z|)^{\beta-1}$ on the closed strip minus a neighbourhood of $\beta$.

*Proof.* Split at $u=1$; $\int_1^\infty u^{z-1}(u-1)^{-\beta}du=B(\beta-z,1-\beta)$ (substitute $u=1/v$). With the reflection formula,
$\frac{\Gamma(\beta-z)}{\Gamma(1-z)}=\frac{\sin(\pi z)\Gamma(z)}{\sin(\pi(\beta-z))\Gamma(1-\beta+z)}$, so
$H=\Gamma(1-\beta)\frac{\Gamma(z)}{\Gamma(z+1-\beta)}\cdot\frac{\sin\pi(\beta-z)-\sin\pi z}{\sin\pi(\beta-z)}$ and $\sin\pi(\beta-z)-\sin\pi z=2\cos\frac{\pi\beta}2\sin\pi(\frac\beta2-z)$;
applying the reflection formula to $\sin\pi(\frac\beta2-z)$ and $1/\sin\pi(\beta-z)$ gives the product form. Poles of the right side: $z\in-\mathbb N_0$
(from $\Gamma(z)$) and $z\in\beta+\mathbb N_0$ (from $\Gamma(\beta-z)$); only $z=\beta$ lies in the strip. Near $z=\beta$, $\Gamma(\beta-z)=-\frac1{z-\beta}+O(1)$
and $\Gamma(-\frac\beta2)<0$. Signs on $(\beta,1+\frac\beta2)$: $\Gamma(\kappa)>0$, $\Gamma(\beta-\kappa)<0$, $\Gamma(\frac\beta2-\kappa)<0$ (arguments in $(-1,0)$),
$\Gamma(1+\kappa-\frac\beta2)>0$. $H(1+\frac\beta2)=0$ since $1/\Gamma(-1)=0$. The bound is Stirling's formula
$|\Gamma(x+iy)|=\sqrt{2\pi}|y|^{x-1/2}e^{-\pi|y|/2}(1+O(|y|^{-1}))$, uniform for $x$ in compact sets; the exponents add up to $\beta-1$. $\square$

**Lemma 5.2 (Poisson summation for $D$) [proved].** Let $\lambda=e^\varepsilon$ and $\beta<\kappa<1+\beta$. Then
$$D(\kappa)=\frac{\lambda^{\kappa-\beta}-1}\varepsilon\Big[H(\kappa)+2\sum_{n\ge1}\operatorname{Re}H\Big(\kappa-\frac{2\pi in}\varepsilon\Big)\Big],$$
with $H$ the meromorphic function of Lemma 5.1 and the series convergent.

*Proof.* Let $G(t)=e^{t\kappa}[k(\lambda-e^t)-k(1-e^t)]$ with $k(0)=0$, so $D(\kappa)=\sum_jG(j\varepsilon)$. As $t\to-\infty$, $G(t)=O(e^{t\kappa})$; as
$t\to+\infty$, $G(t)=O(e^{t(\kappa-1-\beta)})$ (mean value theorem); near $t=0$ and $t=\varepsilon$, $|G|\le C|t|^{-\beta}$, resp. $C|t-\varepsilon|^{-\beta}$. So $G\in L^1$, and
$\hat G(\xi)=\int_0^\infty u^{z-1}[k(\lambda-u)-k(1-u)]du$ with $z=\kappa-i\xi$; this is holomorphic in $0<\operatorname{Re}z<1+\beta$ and equals
$(\lambda^{z-\beta}-1)H(z)$ for $0<\operatorname{Re}z<\beta$ (substitute $u=\lambda v$ in the first term, $k(\lambda w)=\lambda^{-\beta}k(w)$), hence on the whole strip. At
$z_n=\kappa-2\pi in/\varepsilon$, $\lambda^{z_n-\beta}=\lambda^{\kappa-\beta}$. Periodize, $P(t)=\sum_jG(t+j\varepsilon)$, as in Lemma 4.3. Near $t=0$ the singular terms come
from $j=0$ and $j=1$ and add up to $a(t)k(1-e^t)$ with $a(t)=e^{(t+\varepsilon)\kappa}\lambda^{-\beta}-e^{t\kappa}$ smooth; since
$k(1-e^t)+k(1-e^{-t})=(1-e^{-t})^{-\beta}(1-e^{-\beta t})=O(|t|^{1-\beta})$ for $t>0$, and $(a(\pm t)-a(0))k(1-e^{\pm t})=O(|t|^{1-\beta})$, the symmetric
difference $P(t)+P(-t)-2P(0)$ is $O(|t|^{1-\beta})$ (the convention $k(0)=0$ is what makes $P(0)=\sum_jG(j\varepsilon)$ the right value); the
other terms are $C^2$ near $0$ with summable second derivatives. Dini's test gives the formula, and $H(\bar z)=\overline{H(z)}$. $\square$

**Lemma 5.3 (positivity on the strip) [proved].** $\operatorname{Re}H(z)>0$ whenever $\beta\le\operatorname{Re}z\le1+\frac\beta2$ and $z\notin\{\beta,1+\frac\beta2\}$.

*Proof.* By $H(\bar z)=\overline{H(z)}$ it suffices to take $z=\kappa-i\xi$, $\xi\ge0$; let $\theta(x)=\operatorname{Im}\log\Gamma(x+i\xi)$ and $w(x)=\frac{\xi}{x^2+\xi^2}$, so
$\theta'(x)=\sum_{k\ge0}w(x+k)$ for $x>0$ and $\int_0^\infty w=\frac\pi2$.
*Right edge* $\kappa=1+\frac\beta2$, $\xi>0$. Using $\Gamma(\frac\beta2-1+i\xi)=\frac{\Gamma(\frac\beta2+i\xi)}{\frac\beta2-1+i\xi}$, $\Gamma(-1+i\xi)=\frac{\Gamma(1+i\xi)}{(-1+i\xi)i\xi}$,
$\Gamma(2-i\xi)=(1-i\xi)\Gamma(1-i\xi)$ and $\Gamma(1+i\xi)\Gamma(1-i\xi)=\frac{\pi\xi}{\sinh\pi\xi}$,
$$H(1+\tfrac\beta2-i\xi)=\frac{c_\beta\sinh(\pi\xi)}{\pi}\cdot\frac{i\,\Gamma(1+\frac\beta2-i\xi)\Gamma(\frac\beta2+i\xi)}{1-\frac\beta2-i\xi},$$
with argument $\frac\pi2-\arctan\frac{2\xi}\beta+\arctan\frac{\xi}{1-\beta/2}\in(0,\frac\pi2)$, because $\theta(1+\frac\beta2)-\theta(\frac\beta2)=\arg(\frac\beta2+i\xi)$ and $\frac\beta2<1-\frac\beta2$.
*Left edge* $\kappa=\beta$, $\xi>0$. Similarly $H(\beta-i\xi)=c_\beta(1+\frac{i\beta}{2\xi})\frac{\Gamma(\beta-i\xi)\Gamma(1+i\xi)}{\Gamma(1-\frac\beta2+i\xi)\Gamma(1+\frac\beta2-i\xi)}$, with argument
$$\Phi(\xi)=\int_{1-\beta/2}^1\theta'+\int_\beta^{1+\beta/2}\theta'+\int_0^{\beta/2}w=\int_0^\infty m(x)w(x)\,dx,\qquad
m=\mathbf 1_{[0,\frac\beta2]}+\sum_{k\ge0}\big(\mathbf 1_{[1-\frac\beta2,1]}+\mathbf 1_{[\beta,1+\frac\beta2]}\big)(\cdot-k).$$
Let $N(X)=\int_0^X(m-1)$. A direct check gives $N\le0$ on $[0,\infty)$ and $N<0$ on a set of positive measure: on $[0,1+\frac\beta2]$, $m-1$ equals
$0,-1,0,1,0$ on the five intervals cut by $\frac\beta2,\min(\beta,1-\frac\beta2),\max(\beta,1-\frac\beta2),1$, so $N$ drops by $\min(\frac\beta2,1-\beta)$ and comes back to $0$
at $x=1$; on each later period $[k+\frac\beta2,k+1+\frac\beta2]$, $k\ge1$, the same pattern ($m=0$, then $1$, then $2$, then $1$) occurs, so $N$
again drops and returns to $0$ at $x=k+1$. Since $w'<0$ on $(0,\infty)$ and $Nw\to0$, integration by parts gives
$\Phi(\xi)-\frac\pi2=\int_0^\infty(m-1)w=-\int_0^\infty N\,w'<0$, while $\Phi>0$ termwise. So $\Phi(\xi)\in(0,\frac\pi2)$ and $\operatorname{Re}H(\beta-i\xi)>0$.
*Interior.* $U=\operatorname{Re}H$ is harmonic on $\Sigma=\{\beta<\operatorname{Re}z<1+\frac\beta2\}$ and $U\to0$ as $|\operatorname{Im}z|\to\infty$, uniformly (Lemma 5.1). Write
$H=\frac{C'_\beta}{z-\beta}+H_0$ near $\beta$, with $H_0$ holomorphic; on the line $\operatorname{Re}z=\beta$, $U=\operatorname{Re}H_0$, so $\operatorname{Re}H_0(\beta)=\lim_{\xi\to0}U(\beta-i\xi)\ge0$.
On $\Sigma\setminus\overline{B(\beta,r)}$ we have $U\ge0$ on the two lines, $U\ge\operatorname{Re}H_0\ge-o_r(1)$ on the arc $|z-\beta|=r$ (as
$\operatorname{Re}\frac{C'_\beta}{z-\beta}\ge0$ there), and $U\to0$ at infinity; by the minimum principle on truncated rectangles, $U\ge-o_r(1)$ there.
Letting $r\to0$, $U\ge0$ on $\Sigma$. Since $U(\kappa)=H(\kappa)>0$ on $(\beta,1+\frac\beta2)$, $U$ is not identically $0$, and the strong minimum
principle gives $U>0$ on $\Sigma$. $\square$

**Theorem C5 [proved].** For every $\lambda>1$ and every $\kappa\in(\beta,1+\frac\beta2]$, $D(\kappa)>0$; hence $\nu_{\lambda,\kappa}$ is not $k$-reflectionless.
Consequently every exponent $\kappa$ for which $\nu_{\lambda,\kappa}$ is $k$-reflectionless (they exist by Theorem `thm:L`(ii)) satisfies
$1+\frac\beta2<\kappa<1+\beta$, and the reflectionless families of parallel hyperplanes $m_{d-1}\otimes\nu_{\lambda,\kappa}$ of the paper have growth
$\asymp R^{d-1+\kappa}$ with $d+\frac\beta2<d-1+\kappa<d+\beta$.

*Proof.* In Lemma 5.2, $\lambda^{\kappa-\beta}-1>0$, $H(\kappa)\ge0$ (Lemma 5.1), and every $\operatorname{Re}H(\kappa-2\pi in/\varepsilon)$, $n\ge1$, is $>0$ (Lemma 5.3). So
$D(\kappa)>0$, and the criterion recalled at the start of this section applies ($\kappa>\beta>\frac\beta2$). For $\kappa\le\beta$ use Theorem
`thm:L`(iii). $\square$

*Remark 5.4.* (a) Lemma 5.2 also explains the paper's numerics: as $\lambda\to1$, $\varepsilon D(\kappa)/(\lambda^{\kappa-\beta}-1)\to H(\kappa)$, whose zero in
$(\beta,1+\beta)$ is $1+\frac\beta2$ (the exponent of $t_+^{\beta/2}dt$, Theorem `thm:I`). We do not prove uniqueness of the zero of $D$ on
$(1+\frac\beta2,1+\beta)$.
(b) `poisson.out` confirms Lemma 5.2 against the paper's series for $D$ (10 digits for $\beta\le\frac12$; for $\beta=0.8$, 12 digits in
`poisson_tail.out`, where the far tail of the $n$-series is taken from its leading asymptotics instead of being evaluated
at huge imaginary arguments), the closed form of $H$, $D>0$ on 60-point grids of $(\beta,1+\frac\beta2]$ for
$\lambda\in\{1.05,1.25,2,5,30,1000\}$, and $\operatorname{Re}H>0$ on a grid of the strip [numerical].

## 6. All self-similar half-line measures: the growth conjecture holds in this class

**Theorem C6 [proved].** Let $\lambda>1$, $0<\kappa<1+\beta$, and let $\nu\ne0$ be a locally finite Borel measure on $\mathbb R$ with
$\operatorname{supp}\nu\subset[0,\infty)$ and $\nu(\lambda A)=\lambda^\kappa\nu(A)$ for every Borel set $A$. Assume (H1) if $\kappa\ge\beta$. If $\nu$ is $k$-reflectionless, then
$\kappa\ge1+\frac\beta2$, and $\kappa=1+\frac\beta2$ only if $\nu=c\,t_+^{\beta/2}dt$ for some $c>0$. In particular, no such $\nu$ satisfies
$\nu([0,R])=o(R^{1+\beta/2})$: Conjecture `conj:growth` holds for $\lambda$-self-similar measures (under (H1) when $\kappa\ge\beta$).

*Proof.* Self-similarity gives $\nu(\{0\})=0$, $\nu([0,R])\asymp R^\kappa$ (so $\nu$ has restricted growth, as $\kappa<1+\beta$), $\nu((\lambda^{j-1},\lambda^j])>0$ for
all $j$, and $\int F\,d\nu=\lambda^\kappa\int F(\lambda r)\,d\nu(r)$ for Borel $F\ge0$.
*Case $\kappa<\beta$.* $\int_{[1,\infty)}\tau^{-\beta}d\nu=\sum_{m\ge0}\lambda^{m(\kappa-\beta)}\int_{[1,\lambda)}\tau^{-\beta}d\nu<\infty$, so by Theorem `thm:K` $\nu$ would be a single
atom, which it is not.
*Scaling of the field.* For admissible $t$, $\lambda t$ is admissible and, substituting $\tau=\lambda r$ in (eq:field) exactly as in Lemma
`lem:geometric`(b), $W(\lambda t)=\lambda^{\kappa-\beta}\big(W(t)+b\big)$ with $b=\int_{(1/\lambda,1]}r^{-\beta}d\nu(r)>0$. If $\nu$ is $k$-reflectionless, Lemma
`lem:pointwise` gives $W=c$ on a set $Z$ of full $\nu$-measure; $\lambda^{-1}Z$ also has full measure, so $W(t)=W(\lambda t)=c$ for $\nu$-a.e. $t$.
*Case $\kappa=\beta$.* Then $c=c+b$, impossible.
*Case $\beta<\kappa\le1+\frac\beta2$.* Let $\varepsilon=\log\lambda$, $\mathbb T=\mathbb R/\varepsilon\mathbb Z$, and let $\rho\ne0$ be the image of $t^{-\kappa}\nu|_{[1,\lambda)}$ under $t\mapsto\log t$
mod $\varepsilon$; by self-similarity $\int F(\tau)d\nu(\tau)=\int_{\mathbb T}\sum_jF(e^{y+j\varepsilon})e^{\kappa(y+j\varepsilon)}d\rho(y)$ for Borel $F\ge0$. For admissible
$t=e^x$, $E(t):=W(\lambda t)-W(t)=\int[k(\lambda t-\tau)-k(t-\tau)]d\nu(\tau)$ (absolutely convergent), and since
$k(\lambda e^x-e^y)-k(e^x-e^y)=e^{-\beta x}[k(\lambda-e^{y-x})-k(1-e^{y-x})]$,
$$e^{(\beta-\kappa)x}E(e^x)=\int_{\mathbb T}L_{\rm per}(x-y)\,d\rho(y),\qquad L_{\rm per}(v)=\sum_{j\in\mathbb Z}L(v+j\varepsilon),\quad L(v)=G(-v),$$
with $G$ as in Lemma 5.2 (so $L\in L^1(\mathbb R)$, its singular points $0,-\varepsilon$ are $\equiv0$ in $\mathbb T$, $|L_{\rm per}(v)|\le C|v|_{\mathbb T}^{-\beta}$, and the value
$L_{\rm per}(0)=\sum_jG(j\varepsilon)$ given by the convention $k(0)=0$ is the symmetric limit of $L_{\rm per}$ at $0$, by the proof of Lemma 5.2).
The Fourier coefficients are $\varepsilon^{-1}\int_{\mathbb T}L_{\rm per}(v)e^{-2\pi inv/\varepsilon}dv=\varepsilon^{-1}\hat G(-2\pi n/\varepsilon)=\varepsilon^{-1}(\lambda^{\kappa-\beta}-1)H(\kappa+\frac{2\pi in}\varepsilon)$.
*Energy.* For $t,\tau\in[1,\lambda)$ with $x=\log t$, $y=\log\tau$: if $|x-y|\le\frac\varepsilon2$ then $|x-y|_{\mathbb T}=|x-y|\ge|t-\tau|/\lambda$, and otherwise
$|x-y|_{\mathbb T}\ge\lambda^{-2}\min(|\lambda t-\tau|,|t-\lambda\tau|)$. Hence (H1) on $I=(0,\lambda^2)$ gives $\iint_{x\ne y}|x-y|_{\mathbb T}^{-\beta}d\rho\,d\rho<\infty$.
*The quadratic form.* By the energy bound and $|L_{\rm per}(v)|\le C|v|_{\mathbb T}^{-\beta}$, $L_{\rm per}(x-y)$ is $\rho\times\rho$-integrable (on the diagonal it is the
constant $L_{\rm per}(0)$, and $\rho$ is finite). So for $\rho$-a.e. $x$ the inner integral converges absolutely, and Fubini's theorem gives
$$Q:=\int_{\mathbb T}e^{(\beta-\kappa)x}E(e^x)\,d\rho(x)=\iint L_{\rm per}(x-y)\,d\rho(x)d\rho(y)=\iint L_{\rm sym}(x-y)\,d\rho(x)d\rho(y),$$
with $L_{\rm sym}(v)=\frac12(L_{\rm per}(v)+L_{\rm per}(-v))$ (exchange $x$ and $y$).
*Positive-definiteness of $L_{\rm sym}$.* $L_{\rm sym}$ is continuous on $\mathbb T$: away from $0$ because $L_{\rm per}$ is, and at $0$ because the symmetric limit of $L_{\rm per}$
there is $L_{\rm per}(0)$. Its Fourier coefficients are $a_n=\operatorname{Re}c_n$, where $c_n=\varepsilon^{-1}(\lambda^{\kappa-\beta}-1)H(\kappa+\frac{2\pi in}\varepsilon)$ (as $L_{\rm per}$ is real, $c_{-n}=\bar c_n$). For
$\beta<\kappa\le1+\frac\beta2$ we have $a_0=c_0\ge0$ (Lemma 5.1) and $a_n>0$ for $n\ne0$ (Lemma 5.3, using $\operatorname{Re}H(\bar z)=\operatorname{Re}H(z)$). By Lemma 5.2,
$\sum_na_n=D(\kappa)=L_{\rm per}(0)<\infty$, so $\sum|a_n|<\infty$. Hence $L_{\rm sym}(v)=\sum_na_ne^{2\pi inv/\varepsilon}$ uniformly on $\mathbb T$: both sides are continuous and have the
same Fourier coefficients. Integrating term by term against the finite measure $\rho\times\rho$,
$$Q=\sum_{n\in\mathbb Z}a_n|\hat\rho_n|^2=\frac{\lambda^{\kappa-\beta}-1}\varepsilon\Big[H(\kappa)|\hat\rho_0|^2+2\sum_{n\ge1}\operatorname{Re}H\Big(\kappa+\frac{2\pi in}\varepsilon\Big)|\hat\rho_n|^2\Big],\qquad \hat\rho_n=\int e^{2\pi inx/\varepsilon}d\rho(x).$$
*Conclusion.* If $\nu$ is $k$-reflectionless, $E=0$ $\nu$-a.e., so $Q=0$. Every term of the series is $\ge0$, so every term vanishes.
As $\hat\rho_0=\rho(\mathbb T)>0$, $H(\kappa)=0$, i.e. $\kappa=1+\frac\beta2$ (Lemma 5.1); and $\hat\rho_n=0$ for $n\ne0$, so $\rho$ is a multiple of Haar measure on $\mathbb T$.
Then $t^{-\kappa}d\nu=c\,dt/t$ on $[1,\lambda)$, and by self-similarity $\nu=c\,t^{\kappa-1}dt=c\,t_+^{\beta/2}dt$ on $(0,\infty)$. $\square$

*Remarks 6.1.* (a) The measures $\nu_{\lambda,\kappa}$ are the case $\rho=\delta_0$, where $Q=D(\kappa)$; Theorem C5 is the quantitative form
($D>0$) of this case. The measure $c\,t_+^{\beta/2}dt$ is self-similar for every $\lambda$ and is $k$-reflectionless (Theorem `thm:I`), so the
theorem is sharp. (b) For $\kappa\in(1+\frac\beta2,1+\beta)$ the bracket has a negative $n=0$ term $H(\kappa)|\hat\rho_0|^2$ that can be compensated,
and indeed Theorem `thm:L`(ii) gives reflectionless examples there. (c) In $\mathbb R^d$, by Theorem `thm:A` of the paper: a
reflectionless product measure $m_{d-1}\otimes\nu$ with $\nu$ as in Theorem C6 has growth at least $R^{d+\beta/2}$.
(d) [proved] The proof shows more. For $\beta<\kappa\le1+\frac\beta2$ and every $\lambda>1$, the even part $L_{\rm sym}$ of the periodized kernel is a
continuous positive-definite function on $\mathbb T$ with $L_{\rm sym}(0)=D(\kappa)>0$. In particular $|L_{\rm per}(v)+L_{\rm per}(-v)|\le2D(\kappa)$ for all $v$, and for
any atoms $x_1,\dots,x_n$ of a cell the matrix $(L_{\rm sym}(x_a-x_b))_{a,b}$ is positive semidefinite. `selfsim.out` checks the following.
  * Part (1): the change of variables against $E$ computed directly from the atoms of two-atom cells (15 digits).
  * Part (2): the Fourier transform $\int L(v)e^{-i\xi v}dv=(\lambda^{\kappa+i\xi-\beta}-1)H(\kappa+i\xi)$ by quadrature (14 digits, for $\xi$ on and off the lattice
    $2\pi\mathbb Z/\varepsilon$, both signs).
  * Part (3): $\max_v|L_{\rm sym}(v)|/L_{\rm sym}(0)<1$ for $\beta\in\{0.3,0.5,0.8\}$, $\lambda\in\{1.5,2,5\}$ and six values of $\kappa\in(\beta,1+\frac\beta2]$, and the failure
    of positive-definiteness at $\kappa=1+0.95\beta$, where $D(\kappa)<0$.

  All of these are [numerical].
(e) [proved] *The hypothesis (H1) is mild.* For $\lambda$-self-similar $\nu$ with $\kappa>\frac\beta2$, (H1) holds iff one cell has finite off-diagonal
$\beta$-energy: $E_{\rm cell}=\iint_{[1,\lambda^2)^2,\,t\ne\tau}|t-\tau|^{-\beta}d\nu\,d\nu<\infty$. Necessity is (H1) on $I=(0,\lambda^2)$. For sufficiency, let $A_i=[\lambda^i,\lambda^{i+1})$.
If $j\in\{i,i+1\}$, scaling gives $\iint_{A_i\times A_j}=\lambda^{i(2\kappa-\beta)}\iint_{A_0\times A_{j-i}}\le\lambda^{i(2\kappa-\beta)}E_{\rm cell}$. If $j\ge i+2$, then $|t-\tau|\ge(1-\lambda^{-1})\lambda^j$, so
$\iint_{A_i\times A_j}\le C\lambda^{-j\beta}\lambda^{(i+j)\kappa}$. Summing over $i\le j<J$ gives $\le C\sum_{j<J}\lambda^{j(2\kappa-\beta)}<\infty$, and $\nu(\{0\})=0$. So atomic cells with
finitely many atoms, cells with bounded density, and cells of finite $\beta$-energy (for instance Ahlfors-regular Cantor cells of dimension $>\beta$)
all satisfy (H1).

*Remark 6.2 (radial analogue) [conditional].* The same computation for a rotation-invariant measure $\mu=\int\sigma_\rho\,d\tau(\rho)$ with
$\tau(\lambda A)=\lambda^{\kappa+d-1}\tau(A)$ gives $\int_{\mathbb T}e^{(\beta-\kappa)x}\Psi(e^x)\,d\rho(x)=\varepsilon^{-1}\sum_nM(\kappa+\frac{2\pi in}\varepsilon)|\hat\rho_n|^2$, with no
renormalization (the radial field scales exactly). At $\kappa=1$ this is $>0$ unless $\rho$ is Haar measure, i.e. $\mu=c\,m_d$ (Lemmas 4.2,
4.4). Turning this into "a rotation-invariant self-similar reflectionless measure with $\kappa\le1$ is $c\,m_d$" needs (i) a pointwise
criterion for general radial measures (Proposition 2.3 covers only sphere configurations; a radial (H1)-type domination
hypothesis would be needed) and (ii) positivity of $\operatorname{Re}M$ on a strip $\kappa_0<\operatorname{Re}\kappa\le1$ (provable as in Lemma 5.3 once a left
boundary line with a sign is found). We have not done this.

## 7. Further remarks

*7.1 Curvature versus flatness.* In Theorem `thm:L`, the inversion symmetry $D\equiv0$ of Remark 1.4 makes $\kappa=\frac\beta2$ (the (H1)
threshold) a spurious root, at which the pointwise criterion fails. For spheres the inversion defect $D(\rho)>0$ (Lemma 1.3)
moves the value at the corresponding threshold $\kappa_H$ strictly to the positive side, so the true root is in the range
where Proposition 2.3 applies. Note $\kappa_H-\beta=-\frac s2$ plays the role of $\frac\beta2-\beta=-\frac\beta2$.

*7.2 Growth exponents of known reflectionless measures in $\mathbb R^d$, $s\in(d-1,d)$* (exponent $a$ with $\mu(B(0,R))\asymp R^a$):
one hyperplane $a=d-1$; $m_d$ and periodic product examples $a=d$; the half-space density (B1) and the mixed example (B2) $a=d+\frac\beta2$;
hyperplanes accumulating at a hyperplane (Theorem `thm:L`) $a\in(d+\frac\beta2,d+\beta)$ [proved here, Theorem C5]; concentric spheres
$a\in(d,d+\beta)$, every value attained [proved, Theorem C3]. Restricted growth forces $a\le s+1=d+\beta$.

*7.3 Cylinders [conditional on a $k$-variable version of Theorem `thm:A`].* For $1\le k\le d-2$, measures $m_k\otimes\mu'$ with $\mu'$ a
sphere configuration in $\mathbb R^{d-k}$ should be reflectionless for $R^s$ exactly when $\mu'$ is reflectionless for the $(s-k)$-Riesz
transform in $\mathbb R^{d-k}$ (note $s-k\in(d-k-1,d-k)$). The reduction would follow the paper's proof of Theorem `thm:A`, with
$\int_{\mathbb R^k}(|w|^2+|u|^2)^{-(s+1)/2}|w|\,dw$-type bounds (finite because $s-1>k$) giving the domination by $|u|^{1-(s-k)}$, integrable by the
diffuseness of $\mu'$. This would give non-product examples invariant under $k$ independent translations, for every
$0\le k\le d-2$. Not written out.

*7.4 The range $\kappa\in(\kappa_D,\kappa_H]$.* There $\mu_{\lambda,\kappa}$ is diffuse with restricted growth and $\Psi_\lambda(\kappa)>0$, but the domination
in Proposition 2.3 fails at the origin, and Proposition `prop:G` and Remark `rem:L`(a) of the paper show that the field can
mislead at an accumulation point. We claim nothing about these measures.

## 8. Numerical evidence (summary of `code_C/*.out`) [numerical]

*Closed forms.* $\varphi$ (hypergeometric, from the classical formula for sphere averages of $|x-y|^{1-s}$, used only in the code)
agrees with direct angular quadrature to $10^{-30}$; $\varphi(1)$ matches the truncated principal value; $\varphi'(0)=-\beta\omega/d$ to 12
digits; the Kelvin identity holds to $10^{-27}$; $\min D$ over $\rho\in(1,400]$ is positive (about $0.97\,\omega$), with $D(1+)=2\varphi(1)$,
$D(\infty)=\omega$. $M$ (4.1) agrees with the Mellin quadrature; $M(1)=0$.
*Exponent $\kappa^*(\lambda)$* (root of $\Psi_\lambda$, residual $<10^{-25}$; `spheres.out`):

| $(d,s)$ \ $\lambda$ | 1.1 | 1.5 | 2 | 4 | 10 | 100 | $1+\beta$ |
|---|---|---|---|---|---|---|---|
| (2, 1.2) | 1.0011 | 1.0145 | 1.0341 | 1.0826 | 1.1232 | 1.1611 | 1.2 |
| (2, 1.5) | 1.0078 | 1.0640 | 1.1288 | 1.2580 | 1.3473 | 1.4233 | 1.5 |
| (2, 1.8) | 1.0480 | 1.2397 | 1.3830 | 1.5664 | 1.6580 | 1.7290 | 1.8 |
| (3, 2.3) | 1.0053 | 1.0533 | 1.1052 | 1.1867 | 1.2309 | 1.2655 | 1.3 |
| (3, 2.5) | 1.0178 | 1.1288 | 1.2238 | 1.3477 | 1.4080 | 1.4540 | 1.5 |
| (3, 2.9) | 1.2553 | 1.6425 | 1.7452 | 1.8230 | 1.8539 | 1.8770 | 1.9 |
| (4, 3.5) | 1.0307 | 1.1904 | 1.2917 | 1.3931 | 1.4359 | 1.4680 | 1.5 |

All values lie in $(1,1+\beta)$ and increase with $\lambda$; the slow approach to $1$ for $\beta=0.9$ matches the rate $(\log\lambda)^{1-\beta}$ of
Theorem C3(iii). $\Psi_\lambda(\kappa_H)>0$ in all 42 cases, computed two ways (the series and the paired form of Theorem C1(ii)).
*Poisson identities.* Lemma 4.3 at $\kappa=1$ and Lemma 5.2 agree with direct summation to 12 digits (`poisson.out`,
`poisson_tail.out`). $\operatorname{Re}M(1-i\xi)>0$ on $\xi\in(0,2000]$ and matches the Stirling asymptotics of Remark 4.5(b).
*Theorem C6 ingredients* (`selfsim.out`). These are the change of variables, the Fourier transform of $L$, and positive-definiteness of $L_{\rm sym}$ on
54 parameter triples. Remark 6.1(d) gives the details.

## 9. Claims ledger

| Claim | Tag |
|---|---|
| Lemmas 1.1–1.3 (sphere field: PV, signs, $\varphi'(0)=-\beta\omega/d$, inversion inequality $D>0$) | [proved] |
| Lemma 2.1 (local finiteness iff $\kappa>1-d$; restricted growth iff $\kappa<1+\beta$; diffuse iff $\kappa>\kappa_D$; no translation invariance) | [proved] |
| Proposition 2.3 (pointwise criterion for sphere configurations, $\kappa_H<\kappa<1+\beta$) | [proved], uses the paper's Lemma `lem:local`(a) |
| Theorem C1 (unique $\kappa^*\in(\kappa_H,1+\beta)$; $\mu_{\lambda,\kappa^*}$ reflectionless, rotation invariant, not a rigid image of a product) | [proved] |
| Corollary C2 (`prob:nonproduct` answered negatively, all $d\ge2$, $s\in(d-1,d)$) | [proved] |
| Lemma 4.2 (closed form (4.1) of $M$) | [proved], uses the classical Riesz composition formula |
| Lemmas 4.3, 5.2 (Poisson summation; Dini's test) | [proved] |
| Lemmas 4.4, 5.1, 5.3 (phase/positivity of $M$, $H$) | [proved] |
| Theorem C3 ($\kappa^*$ continuous, $>1$, $\to1$, $\to1+\beta$; range $(1,1+\beta)$; every exponent in $(d,d+\beta)$) | [proved] |
| $\kappa^*$ increasing in $\lambda$ | [numerical] |
| Theorem C5 ($D>0$ on $(\beta,1+\frac\beta2]$; Theorem L exponents in $(1+\frac\beta2,1+\beta)$) | [proved] |
| Theorem C6 (self-similar half-line measures: $\kappa\ge1+\frac\beta2$, equality only for $c\,t_+^{\beta/2}dt$) | [proved], uses (H1) for $\kappa\ge\beta$ |
| Remark 6.1(d) ($L_{\rm sym}$ positive-definite for $\beta<\kappa\le1+\frac\beta2$) | [proved]; grid checks in `selfsim.out` [numerical] |
| Uniqueness of the zero of $D$ in $(1+\frac\beta2,1+\beta)$ | open; [numerical] (paper) |
| Remark 6.2 (radial self-similar analogue) | [conditional on a radial pointwise criterion and strip positivity of $\operatorname{Re}M$] |
| Remark 7.3 (cylinders $m_k\otimes\mu'$) | [conditional on a $k$-variable Theorem `thm:A`] |
| Measures with $\kappa\in(\kappa_D,\kappa_H]$ | no claim |

## 10. Novelty, sources, and what remains open

*Novelty.* As far as we can tell, the concentric-sphere measures $\mu_{\lambda,\kappa^*}$ are the first reflectionless measures for the
$s$-Riesz transform, $s\in(d-1,d)$, that are not images of product measures; the paper (version 2) lists every known example as
such an image and asks the question as Problem `prob:nonproduct`. The inversion inequality of Lemma 1.3 is elementary; we
did not find it stated elsewhere, nor the use of exact self-similarity plus Poisson summation to locate reflectionless
exponents (Theorems C3, C5, C6). The ingredients are classical and credited: the sphere-average and Riesz composition
formulas, Dini's test, Fourier uniqueness on the circle, Stirling's formula, the digamma series $\operatorname{Im}\psi(x+i\eta)=\sum_k\eta/((x+k)^2+\eta^2)$, and
the paper's Theorems A, I, K, L and Lemmas `lem:local`, `lem:pointwise`, `lem:geometric`. Theorem C6 makes rigorous, for
$\lambda$-self-similar measures under (H1), the "formal Mellin series computation" mentioned after Problem `prob:growth` of the paper.
*Literature check (web search, 2026-12-09; nothing downloaded into the repo).* The sources found are the following.
* The JNRT memoir (Mem. AMS 266, no. 1293, 2020; arXiv:1602.02821), whose examples are $m_d$, $\mathcal H^{d-1}|_L$ and $\sum_j\mathcal H^{d-1}|_{L+jv}$, followed by
"a full description … remains an interesting open problem".
* JN (arXiv:1309.6661), where Proposition 1.3 rules out nice ($s$-dimensional growth) examples, consistent with Corollary C2.
* The two-part series: Part I (arXiv:1409.8556, J. Anal. Math. 2018) and Part II (J. Eur. Math. Soc., doi:10.4171/jems/844). Proposition 3.3
of Part II is the result quoted by the paper as [JN2, Prop. 3.3].
* The $0<s<1$ non-existence paper (Ann. Acad. Sci. Fenn. Math. 40 (2015)).
* A December 2025 preprint (arXiv:2512.14534), which says that the structure of reflectionless measures for the Riesz transform "is not
well understood".
* A 2017 preprint (arXiv:1701.04500), which treats radial measures for a different question (the maximum principle).

None of these contains concentric-sphere reflectionless measures, a non-product example, or the Mellin/Poisson treatment of
self-similar measures. A search cannot rule out prior work, so the novelty claim stays provisional until an auditor checks it.

*Open.* (1) Candidate (a), Problem `prob:growth` and Conjecture `conj:growth`, for general (not self-similar) half-line measures.
**Smallest missing lemma:** for a general half-line measure $\nu$ with (H1) and growth $o(R^{1+\beta/2})$, a bounded compactly
supported Borel $g$ with $\int g\,d\nu=0$ for which $\int gW_\nu\,d\nu$ equals a positive Mellin form of the type
$\int\operatorname{Re}H(\kappa+i\xi)\,|\hat\rho(\xi)|^2d\xi$ (if $W_\nu=c$ $\nu$-a.e., then $\int gW_\nu\,d\nu=0$, a contradiction unless the form vanishes). For
$\lambda$-self-similar $\nu$, $g=\lambda^{-\kappa}(t/\lambda)^{\beta-2\kappa}\mathbf 1_{[\lambda,\lambda^2)}-t^{\beta-2\kappa}\mathbf 1_{[1,\lambda)}$ has $\int g\,d\nu=0$ by self-similarity, and
$\int gW\,d\nu=\int_{[1,\lambda)}t^{\beta-2\kappa}(W(\lambda t)-W(t))\,d\nu=Q$ is exactly the form of Theorem C6.

A second route is a closure lemma: vague limits of $k$-reflectionless half-line measures with uniform (H1) and growth bounds are
$k$-reflectionless. Together with Theorem C6, it would cover measures whose normalized dilates $\nu(R\,\cdot)/\nu([0,R])$ accumulate at a
self-similar measure. The paper has no such lemma, and we did not prove one. (2) The full description of reflectionless measures; in particular the radial
analogue of Theorem C6 (Remark 6.2) and the cylinders (Remark 7.3). (3) Uniqueness and monotonicity of $\kappa^*(\lambda)$, and
uniqueness of the zero of $D$.

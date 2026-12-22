Curated by Paata Ivanisvili

# Busemann's inequality for k-intersection bodies, all k < n/2: a sharp Hausdorff-Young inequality for homogeneous functions

Problem N118 (Koldobsky-Paouris-Zymonopoulou; Alfonseca-Nazarov-Ryabogin-Yaskin, inequality (5); Yaskin, real parameter).
Folder `targets/busemann-k-intersection-52/`. Role: constructor A. Started 06:58 PT, main proof found 07:43 PT, this version @@TIME@@ PT, 22 December 2026.

**Status: PROVED.** The conjecture is proved in full: for all $n\ge2$, all real $0<k<n/2$ (in particular all integers $1\le k<n/2$, whether or not $k$ divides $n$;
the first open case was $(5,2)$) and all origin-symmetric star bodies, with equality only for centred ellipsoids. For $n/2<k<n$ the reversed inequality follows by duality, so Yaskin's Question 1 has the answer yes in
both ranges. The statement is proved in a stronger form, for all complex functions on the sphere (Theorem 1): it is the Hausdorff-Young inequality for homogeneous functions of Gressman and Stein with the sharp constant.
The proof of the inequality is one page long and uses one theorem from the literature, the sharp Hausdorff-Young inequality of Babenko and Beckner; the equality cases use in addition Lieb's theorem that its extremizers are Gaussians.
Sections 4.8-4.10 contain consequences that are not needed for the question of the sheet (Corollaries 6, 7, Theorem 8, and Theorem 9, which is conditional on a theorem in a preprint of Christ).
Not claimed: anything about existence or regularity of $I_kK$; any inequality for $k>n/2$ other than the reversed one.

---

## 1. Claims

Conventions. $\hat f(\xi)=\int_{\mathbb R^n}f(x)e^{-2\pi ix\cdot\xi}dx$. $S=S^{n-1}$, $d\theta$ = surface measure on $S$, $\omega=|S|=2\pi^{n/2}/\Gamma(n/2)$. A star body is a compact set $K=\{x:\|x\|_K\le1\}$ with
$\|x\|_K=|x|/\rho_K(x/|x|)$, $\rho_K:S\to(0,\infty)$ continuous. $B_K$ is the centred ball with $|B_K|=|K|$.

> **Theorem 1.** Let $n\ge2$, let $0<k<n/2$ be real, $p=\frac n{n-k}$, $q=\frac nk$ (so $\frac1p+\frac1q=1$, $1<p<2$). Let $F\in L^p(S)$ be a complex function, extended to $\mathbb R^n\setminus0$ as a
> homogeneous function of degree $-n+k$. Then the distribution $\hat F$ is a locally integrable function, homogeneous of degree $-k$, and
> $$\Bigl(\int_S|\hat F|^q\,d\theta\Bigr)^{1/q}\le A_{n,k}\Bigl(\int_S|F|^p\,d\theta\Bigr)^{1/p},\qquad A_{n,k}=\frac{\pi^{\frac n2-k}\,\Gamma(\frac k2)}{\Gamma(\frac{n-k}2)}\;\omega^{\frac{2k}n-1}.\tag{1}$$
> There is equality for $F(x)=|x|^{-n+k}$. For $F\ne0$ equality holds if and only if $F(x)=c\,\langle Mx,x\rangle^{-(n-k)/2}$ for almost every $x$, with $c\in\mathbb C\setminus0$ and a real symmetric positive definite matrix $M$.

> **Corollary 2 (the conjecture).** Let $1\le k<n/2$ be an integer and let $K\subset\mathbb R^n$ be an origin-symmetric star body whose $k$-intersection body $I_kK$ exists. Then
> $|I_kK|\le|I_kB_K|$, that is $|I_kK|^k\le C_{n,k}|K|^{n-k}$ with the constant $C_{n,k}$ that gives equality for balls. Equality holds if and only if $K$ is a centred ellipsoid.

> **Corollary 3.** Let $n/2<k\le n-1$ be an integer and suppose that $I_kK$ exists. Then $|I_kK|\ge|I_kB_K|$, with equality if and only if $K$ is a centred ellipsoid. (For $k=n/2$ there is always equality; this is known.)
> So the question of Koldobsky, Paouris and Zymonopoulou has the answer yes for $k\le n/2$ and no for $k>n/2$, and for no $k\ne n/2$ is there equality for a body that is not an ellipsoid.

> **Corollary 4 (Yaskin's Question 1, real parameter).** Let $K$ be an origin-symmetric star body and $F_K=\|\cdot\|_K^{-n+k}$, $0<k<n$ real. Let $c_{n,k}$ be the constant for which the following relations are equalities for balls.
> (a) If $0<k<n/2$, then $\int_S|\widehat{F_K}|^{n/k}d\theta\le c_{n,k}|K|^{\frac nk-1}$.
> (b) If $n/2<k<n$, then $\int_S|\widehat{F_K}|^{n/k}d\theta\ge c_{n,k}|K|^{\frac nk-1}$, whenever $\widehat{F_K}$ is outside the origin a locally integrable function (otherwise the left side is understood as $+\infty$).
> In both cases equality holds if and only if $K$ is a centred ellipsoid. No sign condition on $\widehat{F_K}$ is needed. (In the notation of the sheet, (a) says $V_k(K)\le V_k(B_K)$, $V_k(K)=|\{\xi:|\widehat{F_K}(\xi)|>1\}|$.)

> **Corollary 5 (norm of the spherical Radon transform between the dual exponents).** For integers $1\le k<n/2$ let $R_k$ be the operator on even functions on $S$ with $\int_{S\cap H}R_kf\,d\sigma_{k-1}=\int_{S\cap H^\perp}f\,d\sigma_{n-k-1}$ for all
> $k$-dimensional subspaces $H$ (normalized measures). Then $\|R_kf\|_{L^{n/k}(\sigma_{n-1})}\le\|f\|_{L^{n/(n-k)}(\sigma_{n-1})}$ for all even complex $f\in L^{n/(n-k)}$; so the norm is $1$, as asked in the survey, formula (6).

Further consequences (not needed for the question of the sheet).

> **Corollary 6 (the $L^p$ Blaschke-Santal\'o inequality for $-1<p<0$).** Let $n\ge2$, $0<q<1$, let $M\subset\mathbb R^n$ be a star body, not necessarily symmetric, and $\rho_{\Gamma M}(\theta)=\bigl(\frac1{|M|}\int_M|x\cdot\theta|^{-q}dx\bigr)^{1/q}$ (the
> polar centroid body $\Gamma_p^\circ M$ with $p=-q$). Then $|M|\,|\Gamma M|\le|B|\,|\Gamma B|$, with equality if and only if $M$ is a centred ellipsoid. (Known if $n/q$ is an integer.)

> **Corollary 7 (Fourier mean bodies).** Let $n\ge2$, $0<p\le n/2$, let $E\subset\mathbb R^n$ be measurable, $0<|E|<\infty$, and $E^*$ a ball with $|E^*|=|E|$. Then
> $$\int_S\Bigl(\int_0^\infty r^{p-1}|\widehat{1_E}(r\theta)|^2dr\Bigr)^{n/p}d\theta\ \le\ \int_S\Bigl(\int_0^\infty r^{p-1}|\widehat{1_{E^*}}(r\theta)|^2dr\Bigr)^{n/p}d\theta ,$$
> with equality if and only if $E$ is an ellipsoid up to a null set. For convex bodies this is the affine inequality for the Fourier mean bodies $F_pE$, which was known for $p\le1$ and integer $n/p$; it was not known whether it can hold for any $p>1$.

> **Theorem 8 (negative parameters).** Let $n\ge1$, $0<p<2$, let $K\subset\mathbb R^n$ be a star body, not necessarily symmetric. Then $\int_S\bigl(\int_K|x\cdot\theta|^pdx\bigr)^{-n/p}d\theta\le\int_S\bigl(\int_{B_K}|x\cdot\theta|^pdx\bigr)^{-n/p}d\theta$, with equality if and
> only if $K$ is a centred ellipsoid. (The inequality is known: Lutwak and Zhang for $p\ge1$, Adamczak, Paouris, Pivovarov and Simanjuntak for $0<p<1$. New are the proof, which is the proof of Theorem 1 with $k=-p$, and the equality cases for $p<1$.)

> **Theorem 9 (stability; conditional on the theorem of Christ quoted in 4.10).** Let $0<k<n/2$ and let $\mathcal E$ be the set of all functions $c\langle Mx,x\rangle^{-(n-k)/2}$, $c\in\mathbb C$, $M$ positive definite. There is $\gamma=\gamma(n,k)>0$ such that for all $F\ne0$ as in Theorem 1
> $$\|\hat F\|_{L^q(S)}\le A_{n,k}\bigl(1-\gamma\,d(F)^2\bigr)\|F\|_{L^p(S)},\qquad d(F)=\inf_{E\in\mathcal E}\|F-E\|_{L^p(S)}/\|F\|_{L^p(S)} .$$
> In particular $|I_kK|\le(1-\gamma'\,d(K)^2)|I_kB_K|$ for all $K$ for which $I_kK$ exists, with $d(K)=\inf_E|K\triangle E|/|K|$, $E$ centred ellipsoids. (Item (5) of the sheet is the same for small $d(K)$, unconditionally.)

## 2. Claim ledger

| claim | tag |
|---|---|
| Lemma A (function $f$, Plancherel terms) | [proved] |
| Lemma B ($\hat F$ is a ray integral of $\hat f$) | [proved] |
| Lemma C (convex functional on rays) | [proved] |
| Theorem 1, inequality | [proved]; cites the sharp Hausdorff-Young inequality of Babenko and Beckner |
| Theorem 1, equality cases | [proved]; cites Lieb's theorem on extremizers of the Hausdorff-Young inequality |
| Lemma D (Fourier form of the definition of $I_kK$) | [proved] (known; proof included) |
| Corollaries 2-5 (the question of the sheet) | [proved] |
| Corollaries 6, 7 | [proved]; 7 uses the Riesz inequality and Burchard's theorem |
| Theorem 8 | [proved]; cites the same two theorems as Theorem 1 |
| Theorem 9 | [conditional on the main theorem of Christ, arXiv:1406.1210, an unrefereed preprint] |
| test on the sphere by multipliers, 12 pairs $(n,k)$, `code_A/check_sphere.py` | [numerical], not used |
| first approach with a polynomial instead of $J$, only $n-k\le4$ | [superseded], see `SKETCH.md` |

## 3. Idea

Let $N=\|\cdot\|_K$ and $f=e^{-\pi N^2}$. Then $\widehat{F_K}(\theta)$ is, up to a constant, the integral $\int_0^\infty r^{k-1}\hat f(r\theta)dr$ on the ray through $\theta$: a linear functional of the restriction $a(r)=\hat f(r\theta)$.
We look for a convex functional $J[a]$ on functions on a ray, such that (i) its derivative at the Gaussian $G(r)=e^{-\pi r^2}$ is exactly this linear functional, and (ii) the integral of $J$ over all rays is a combination of quantities of $\hat f$ that we
can compare with the ball. Since $r^{-(n-k)}=c\int_0^\infty x^{\kappa-1}G(r)^x\,dx$ with $\kappa=\frac{n-k}2$, and $G^x$ is the derivative of $a^{x+1}/(x+1)$ at $G$, the first choice is a superposition of the norms $\|\hat f\|_{x+1}^{x+1}$, $x>0$.
For $x\ge1$ the sharp Hausdorff-Young inequality says that these are largest for the ball. For $0<x<1$ the inequality goes the wrong way. But for $s<1$ the quadratic form $\int\hat f(\xi)\overline{\hat f(\sqrt s\,\xi)}d\xi$ depends only on $|K|$,
by Plancherel, and its derivative at $G$ is $G(r)^s$ plus a mirror term $s^{-n/2}G(r)^{1/s}$. So we use it for $x=s<1$ and subtract the mirror term from the weight at $x=1/s>1$: the new weight is $x^{\kappa-1}-x^{k/2-1}$. It is
nonnegative if and only if $k\le n/2$. The superposition of the quadratic forms is positive definite on every ray, again if and only if $k\le n/2$. So $J$ is convex.

## 4. Proofs

### 4.0 Two theorems that are used

**(HY)** (Babenko 1961 for even integers $Q$; Beckner 1975 in general.) Let $1<P\le2$, $\frac1P+\frac1Q=1$, $f\in L^P(\mathbb R^n)$ complex. Then $\|\hat f\|_Q\le\bigl(P^{1/P}Q^{-1/Q}\bigr)^{n/2}\|f\|_P$.

**(L)** (Lieb 1990.) If $1<P<2$, $f\ne0$ and there is equality in (HY), then $f(x)=C\exp(-\langle Mx,x\rangle+\langle b,x\rangle)$ almost everywhere, with $C\in\mathbb C$, $M$ real symmetric positive definite, $b\in\mathbb C^n$ (and $\langle b,x\rangle=\sum b_jx_j$).

Fix $n,k,p,q$ as in Theorem 1 and put
$$\kappa=\frac{n-k}2,\qquad c=\frac{\pi^\kappa}{\Gamma(\kappa)},\qquad m_0=\int_0^\infty t^{n-k-1}e^{-\pi t^2}dt,\qquad G(r)=e^{-\pi r^2}.$$
Since $k<n/2$, we have $\kappa>\frac n4>\frac k2$. If $F=0$ a.e. there is nothing to prove. By homogeneity we may assume $\int_S|F|^p\,d\theta=\omega$.

### 4.1 Lemma A

For $x\ne0$ let $N(x)=|F(x)|^{-1/(n-k)}\in(0,\infty]$, homogeneous of degree $1$ and positive a.e. Let $u(x)=F(x)/|F(x)|$ where $F(x)\ne0$ and $u=0$ elsewhere; $u$ is homogeneous of degree $0$. Put
$$f(x)=u(x)\,e^{-\pi N(x)^2}\qquad(e^{-\infty}=0).$$

**Lemma A.** (a) $\int_{\mathbb R^n}|f|^P\,dx=P^{-n/2}$ for all $P>0$. (b) $\int_{\mathbb R^n}f(x)\,\overline{s^{-n/2}f(x/\sqrt s)}\,dx=(1+s)^{-n/2}$ for all $s>0$.

*Proof.* In polar coordinates $\int e^{-\pi N^2}dx=\int_S\int_0^\infty r^{n-1}e^{-\pi r^2N(\theta)^2}dr\,d\theta=\int_0^\infty r^{n-1}e^{-\pi r^2}dr\int_SN(\theta)^{-n}d\theta=\frac1\omega\int_S|F|^{n/(n-k)}d\theta=1$, because
$\omega\int_0^\infty r^{n-1}e^{-\pi r^2}dr=\int_{\mathbb R^n}e^{-\pi|x|^2}dx=1$. By scaling $\int e^{-\pi\lambda N^2}dx=\lambda^{-n/2}$ for $\lambda>0$. (a) is the case $\lambda=P$. In (b) the factors $u(x)\overline{u(x/\sqrt s)}=|u(x)|^2$ disappear, and the integral is
$s^{-n/2}\int e^{-\pi N^2(1+1/s)}dx=s^{-n/2}(1+1/s)^{-n/2}$. $\square$

Let $g=\hat f$. Then $g$ is continuous, $|g|\le\int|f|=1$, and $\int|g|^2=\int|f|^2=2^{-n/2}$.

### 4.2 Lemma B

**Lemma B.** For almost every $\theta\in S$ the integral $\int_0^\infty r^{k-1}|g(r\theta)|dr$ is finite. The distribution $\hat F$ is the locally integrable function
$$\hat F(\xi)=\frac1{m_0}\int_0^\infty r^{k-1}g(r\xi)\,dr.\tag{2}$$

*Proof.* Let $\tilde A(\theta)=\int_0^\infty r^{k-1}|g(r\theta)|dr$. We split at $r=1$ and use $|g|\le1$ and the Cauchy-Schwarz inequality:
$$\tilde A(\theta)\le\frac1k+\Bigl(\int_1^\infty r^{2k-n-1}dr\Bigr)^{1/2}\Bigl(\int_0^\infty r^{n-1}|g(r\theta)|^2dr\Bigr)^{1/2}=\frac1k+(n-2k)^{-1/2}\Bigl(\int_0^\infty r^{n-1}|g(r\theta)|^2dr\Bigr)^{1/2}.$$
Hence $\tilde A\in L^2(S)$, because $g\in L^2(\mathbb R^n)$. So $\int_0^\infty r^{k-1}|g(r\xi)|dr=|\xi|^{-k}\tilde A(\xi/|\xi|)$ is locally integrable, and integrable against every Schwartz function.

For every $x\ne0$ we have $\int_0^\infty t^{n-k-1}f(tx)\,dt=u(x)N(x)^{-(n-k)}m_0=m_0F(x)$. Let $\varphi$ be a Schwartz function. $F$ is locally integrable and $\int|F\hat\varphi|<\infty$. By Fubini's theorem, by $\int f(tx)\hat\varphi(x)dx=\int t^{-n}g(\xi/t)\varphi(\xi)d\xi$, and
with $r=1/t$,
$$m_0\int F\hat\varphi\,dx=\int_0^\infty t^{n-k-1}\int f(tx)\hat\varphi(x)\,dx\,dt=\int_0^\infty t^{-k-1}\int g(\xi/t)\varphi(\xi)\,d\xi\,dt=\int\varphi(\xi)\int_0^\infty r^{k-1}g(r\xi)\,dr\,d\xi .$$
The first use of Fubini's theorem is justified by $\int_0^\infty t^{n-k-1}|f(tx)|dt=m_0|F(x)|$, the last one by the first part of the proof. $\square$

### 4.3 Lemma C: the inequality on a ray

Let $\mathcal H$ be the set of bounded measurable functions $a:(0,\infty)\to\mathbb C$ with $\int_0^\infty r^{n-1}|a|^2dr<\infty$. For $a,b\in\mathcal H$ put
$$B(a,b)=\int_0^1s^{\kappa-1}\int_0^\infty r^{n-1}a(r)\,\overline{b(\sqrt s\,r)}\,dr\,ds,\qquad A[a]=\int_0^\infty r^{k-1}a(r)\,dr,$$
$$J[a]=c\,\mathrm{Re}\,B(a,a)+c\int_1^\infty w(x)\int_0^\infty r^{n-1}|a(r)|^{x+1}dr\,dx,\qquad w(x)=\frac{x^{\kappa-1}-x^{\frac k2-1}}{x+1}.$$
$B(a,b)$ converges absolutely: by Cauchy-Schwarz the inner integral with absolute values is at most $s^{-n/4}\|a\|\,\|b\|$, where $\|a\|^2=\int r^{n-1}|a|^2$, and $\kappa-\frac n4>0$. $A[a]$ converges absolutely, as in the proof of Lemma B. We have $w>0$ on $(1,\infty)$
because $\kappa>k/2$. So $J[a]\in(-\infty,\infty]$ is well defined.

**Lemma C.** $0<A[G]<\infty$, $J[G]=\frac knA[G]$, and for every $a\in\mathcal H$
$$J[a]\ \ge\ J[G]\,\Bigl(\frac{|A[a]|}{A[G]}\Bigr)^{n/k}.\tag{3}$$

*Proof.* *Step 1: $\mathrm{Re}\,B(a,a)\ge0$ on $\mathcal H$.* Let $U a(v)=e^{nv/2}a(e^v)$, an isometry from $L^2(r^{n-1}dr)$ to $L^2(\mathbb R)$. Then $a(\sqrt s\,e^v)=s^{-n/4}e^{-nv/2}\,Ua(v+\frac12\log s)$, so with $s=e^{-2t}$
$$B(a,a)=2\int_0^\infty e^{-2\beta t}\int_{\mathbb R}Ua(v)\,\overline{Ua(v-t)}\,dv\,dt,\qquad\beta=\kappa-\frac n4=\frac{n-2k}4>0 .$$
By Plancherel's theorem on $\mathbb R$ the inner integral is $\int|\widehat{Ua}(\tau)|^2e^{2\pi it\tau}d\tau$. Hence
$$\mathrm{Re}\,B(a,a)=2\int_{\mathbb R}|\widehat{Ua}(\tau)|^2\,\frac{2\beta}{4\beta^2+4\pi^2\tau^2}\,d\tau\ \ge0 .$$

*Step 2: the tangent inequality.* We show that for all $a\in\mathcal H$
$$J[a]\ \ge\ J[G]+\mathrm{Re}\,A[a]-A[G].\tag{4}$$
Let $h=a-G\in\mathcal H$. By Step 1, applied to $h$, $\mathrm{Re}\,B(a,a)\ge B(G,G)+\mathrm{Re}\,(B(h,G)+B(G,h))$. Here
$$B(h,G)=\int_0^1x^{\kappa-1}\int_0^\infty r^{n-1}h(r)e^{-\pi xr^2}dr\,dx,$$
and with $\rho=\sqrt s\,r$ and then $x=1/s$
$$B(G,h)=\int_0^1s^{\kappa-1-\frac n2}\int_0^\infty\rho^{n-1}e^{-\pi\rho^2/s}\,\overline{h(\rho)}\,d\rho\,ds=\int_1^\infty x^{\frac k2-1}\int_0^\infty\rho^{n-1}e^{-\pi x\rho^2}\,\overline{h(\rho)}\,d\rho\,dx,$$
because $s^{\kappa-1-\frac n2}ds$ becomes $x^{\frac n2-\kappa+1-2}dx$ and $\frac n2-\kappa=\frac k2$. Next, for every $x\ge1$ the function $z\mapsto|z|^{x+1}$ is convex on $\mathbb C=\mathbb R^2$ and has the gradient $(x+1)G^x$ at the point $G>0$; so
$|a|^{x+1}\ge G^{x+1}+(x+1)G^x\,\mathrm{Re}\,h$. We multiply by $r^{n-1}w(x)\ge0$ and integrate. Together
$$J[a]\ge J[G]+c\,\mathrm{Re}\int_0^\infty r^{n-1}h(r)\Bigl[\int_0^1x^{\kappa-1}e^{-\pi xr^2}dx+\int_1^\infty x^{\frac k2-1}e^{-\pi xr^2}dx+\int_1^\infty\bigl(x^{\kappa-1}-x^{\frac k2-1}\bigr)e^{-\pi xr^2}dx\Bigr]dr .$$
The bracket is $\int_0^\infty x^{\kappa-1}e^{-\pi xr^2}dx=\Gamma(\kappa)(\pi r^2)^{-\kappa}=c^{-1}r^{-(n-k)}$, so the last term is $\mathrm{Re}\int_0^\infty r^{k-1}h(r)dr$. This is (4). All integrals converge absolutely, because the three terms of the bracket are nonnegative and
$\int_0^\infty r^{k-1}|h|dr<\infty$; the terms with $G$ alone are finite (Section 4.6). If the last integral in $J[a]$ is $+\infty$, then (4) is trivial.

*Step 3: dilations.* For $\lambda>0$ and $|\zeta|=1$ let $a_\lambda(r)=\zeta a(\lambda r)$. Then $J[a_\lambda]=\lambda^{-n}J[a]$ and $A[a_\lambda]=\zeta\lambda^{-k}A[a]$. For $a=G$, $\zeta=1$, (4) says $\lambda^{-n}J[G]\ge J[G]+(\lambda^{-k}-1)A[G]$ for all $\lambda>0$, with equality at
$\lambda=1$. So the derivatives at $\lambda=1$ agree: $nJ[G]=kA[G]$. For general $a$ choose $\zeta$ with $\zeta A[a]=|A[a]|$. Then (4) gives
$$J[a]\ \ge\ \lambda^{n-k}|A[a]|-\lambda^n\bigl(1-\tfrac kn\bigr)A[G]\qquad\text{for all }\lambda>0 .$$
If $A[a]\ne0$ take $\lambda^k=|A[a]|/A[G]$: the right side is $\lambda^nA[G](1-1+\frac kn)=\lambda^nJ[G]$, which is (3). If $A[a]=0$ let $\lambda\to0$. $\square$

### 4.4 The inequality of Theorem 1

For $\theta\in S$ let $a_\theta(r)=g(r\theta)$. Since $g$ is bounded and in $L^2(\mathbb R^n)$, $a_\theta\in\mathcal H$ for a.e. $\theta$. By Lemma B, $A[a_\theta]=m_0\hat F(\theta)$. By Lemma C and integration over $S$
$$J[G]\Bigl(\frac{m_0}{A[G]}\Bigr)^q\int_S|\hat F|^qd\theta\le\int_SJ[a_\theta]\,d\theta=c\int_0^1s^{\kappa-1}\,\mathrm{Re}\int_{\mathbb R^n}g(\xi)\overline{g(\sqrt s\,\xi)}\,d\xi\,ds+c\int_1^\infty w(x)\int_{\mathbb R^n}|g|^{x+1}d\xi\,dx .\tag{5}$$
(In the first term Fubini's theorem applies, since $\int|g(\xi)g(\sqrt s\,\xi)|d\xi\le s^{-n/4}\|g\|_2^2$; the second term is nonnegative.)

*First term.* $g(\sqrt s\,\cdot)$ is the Fourier transform of $s^{-n/2}f(\cdot/\sqrt s)$. By Parseval's formula and Lemma A(b), $\int g(\xi)\overline{g(\sqrt s\,\xi)}d\xi=(1+s)^{-n/2}$.

*Second term.* Let $x\ge1$, $Q=x+1\ge2$, $P=Q/(Q-1)\in(1,2]$. By (HY) and Lemma A(a)
$$\int|g|^Q\le\bigl(P^{1/P}Q^{-1/Q}\bigr)^{nQ/2}\bigl(P^{-n/2}\bigr)^{Q/P}=P^{\frac{nQ}{2P}}\,Q^{-\frac n2}\,P^{-\frac{nQ}{2P}}=Q^{-n/2}.\tag{6}$$

So the right side of (5) is at most
$$c\int_0^1s^{\kappa-1}(1+s)^{-n/2}ds+c\int_1^\infty w(x)(x+1)^{-n/2}dx .$$
On the other hand $\int_0^\infty r^{n-1}G(r)G(\sqrt s\,r)dr=\frac1\omega(1+s)^{-n/2}$ and $\int_0^\infty r^{n-1}G^{x+1}dr=\frac1\omega(x+1)^{-n/2}$, so this number is $\omega J[G]$. It is finite and positive (Section 4.6). Therefore
$$\int_S|\hat F|^q\,d\theta\le\omega\Bigl(\frac{A[G]}{m_0}\Bigr)^q\qquad\text{if }\int_S|F|^pd\theta=\omega .$$
For $F=|x|^{-n+k}$ we have $f=e^{-\pi|x|^2}$, $g=e^{-\pi|\xi|^2}$ and $\hat F=A[G]/m_0$ on $S$, so there is equality. With $A[G]=\frac12\pi^{-k/2}\Gamma(\frac k2)$ and $m_0=\frac12\pi^{-\kappa}\Gamma(\kappa)$ and by homogeneity we get (1). $\square$

### 4.5 Equality in Theorem 1

Let $F$ satisfy $\int_S|F|^p=\omega$ and equality in (1). Then the right side of (5) equals $\omega J[G]$; the first terms agree, so $\int_1^\infty w(x)\bigl[(x+1)^{-n/2}-\int|g|^{x+1}\bigr]dx=0$. The bracket is nonnegative by (6) and $w>0$ on $(1,\infty)$. So for almost
every $x>1$ there is equality in (HY) for $f$, with $P=(x+1)/x\in(1,2)$. By (L), $f(x)=C\exp(-\langle Mx,x\rangle+\langle b,x\rangle)$ a.e. For almost every $\theta\in S$ this holds at $x=r\theta$ for almost every $r>0$. Then $f(r\theta)\neq0$, and we compare the moduli:
$-\pi r^2N(\theta)^2=\log|C|-r^2\langle M\theta,\theta\rangle+r\,\mathrm{Re}\langle b,\theta\rangle$ for a.e. $r>0$. Hence $|C|=1$, $\mathrm{Re}\langle b,\theta\rangle=0$ and $\pi N(\theta)^2=\langle M\theta,\theta\rangle$. The phase $u(\theta)=C\exp(ir\,\mathrm{Im}\langle b,\theta\rangle)$ does not depend on
$r$, so $u(\theta)=C$. So $F(\theta)=C\,(\langle M\theta,\theta\rangle/\pi)^{-(n-k)/2}$ for a.e. $\theta$.

Conversely let $F(x)=c|Tx|^{-n+k}$ with an invertible matrix $T$ (every positive definite $M$ is $T^*T$). For any $F$ and $F_T(x)=F(Tx)$ we have $\widehat{F_T}(\xi)=|\det T|^{-1}\hat F(T^{-*}\xi)$. If $h\ge0$ is homogeneous of degree $-n$, then
$\int_Sh(T\theta)d\theta=|\det T|^{-1}\int_Sh\,d\theta$. The functions $|F|^p$ and $|\hat F|^q$ are homogeneous of degree $-n$. So $\|F_T\|_{L^p(S)}=|\det T|^{-1/p}\|F\|_{L^p(S)}$ and $\|\widehat{F_T}\|_{L^q(S)}=|\det T|^{-1+1/q}\|\hat F\|_{L^q(S)}$, and $-1+\frac1q=-\frac1p$. The quotient in (1) does not change, and
for $F=|x|^{-n+k}$ it is $A_{n,k}$. $\square$

*Remark (equality for star bodies without Lieb's theorem).* Let $F=F_K\ge0$ and suppose equality in (1). The function $Q\mapsto\int|g|^Q$ is continuous on $[2,\infty)$ (dominated convergence, $|g|\le1$). So (6) is an equality for all $Q\ge2$, in particular for $Q=4$:
$\int(f*f)^2=\int(f_B*f_B)^2$ with $f_B=e^{-\pi|x|^2}$. The superlevel sets of $f$ are the dilates of $K$, and those of $f_B$ are the balls of the same volumes. So Riesz's inequality is an equality for almost all dilates of $K$, and Burchard's theorem shows that $K$ is a centred ellipsoid, as in the paper on the case $k\mid n$.

### 4.6 Finiteness of $J[G]$, and a check of the constant

$\omega J[G]/c=\int_0^1s^{\kappa-1}(1+s)^{-n/2}ds+\int_1^\infty(x^{\kappa-1}-x^{\frac k2-1})(1+x)^{-\frac n2-1}dx$. Both integrals are finite, because $\kappa>0$ and $\kappa-1-\frac n2-1=-\frac k2-2$. In the first integral write $1=\frac{1+s}{1+s}$ and substitute $x=1/s$ in the part with $s$:
$\int_0^1s^{\kappa}(1+s)^{-\frac n2-1}ds=\int_1^\infty x^{\frac k2-1}(1+x)^{-\frac n2-1}dx$. So the sum is $\int_0^\infty x^{\kappa-1}(1+x)^{-\frac n2-1}dx=\Gamma(\kappa)\Gamma(\frac k2+1)/\Gamma(\frac n2+1)$, and
$J[G]=\frac{\pi^\kappa}{\omega}\frac{\Gamma(\frac k2+1)}{\Gamma(\frac n2+1)}=\frac kn\cdot\frac12\pi^{-k/2}\Gamma(\tfrac k2)=\frac knA[G]$, in agreement with Lemma C.

### 4.7 Lemma D and Corollaries 2-5

**Lemma D** (Koldobsky). Let $1\le k\le n-1$ be an integer, let $K,L$ be origin-symmetric star bodies with $L=I_kK$, i.e. $\mathrm{vol}_k(L\cap H)=\mathrm{vol}_{n-k}(K\cap H^\perp)$ for all $k$-dimensional subspaces $H$. Then $\hat F_K=\frac{n-k}k\|\cdot\|_L^{-k}$, where $F_K=\|\cdot\|_K^{-n+k}$.

*Proof.* (a) Let $\Gamma$ be even, homogeneous of degree $-n+k$ and $C^\infty$ outside $0$. Then $\hat\Gamma$ is homogeneous of degree $-k$ and $C^\infty$ outside $0$. We claim $\int_{S\cap H}\hat\Gamma=\int_{S\cap H^\perp}\Gamma$. For $\varepsilon>0$ write $\xi=(y,z)$, $y\in H$, $z\in H^\perp$, and use $\int\hat\Gamma\psi=\int\Gamma\hat\psi$ with
$\psi(y,z)=\varepsilon^{-(n-k)}e^{-\pi|y|^2-\pi|z|^2/\varepsilon^2}$, $\hat\psi(y,z)=e^{-\pi|y|^2-\pi\varepsilon^2|z|^2}$. On the left put $z=\varepsilon z'$. For $|y|\ge\varepsilon|z'|$ we have $\hat\Gamma(y,\varepsilon z')=\hat\Gamma(y,0)+O(\varepsilon|z'||y|^{-k-1})$, and for $|y|<\varepsilon|z'|$ we have
$|\hat\Gamma(y,\varepsilon z')|\le C(\varepsilon|z'|)^{-k}$. As $\dim H=k$, the left side is $\log\frac1\varepsilon\int_{S\cap H}\hat\Gamma+O(1)$. In the same way (now $\dim H^\perp=n-k$ and the degree is $-(n-k)$) the right side is $\log\frac1\varepsilon\int_{S\cap H^\perp}\Gamma+O(1)$. Divide by $\log\frac1\varepsilon$ and let $\varepsilon\to0$.
(b) By polar coordinates $L=I_kK$ means $\frac1k\int_{S\cap H}\rho_L^k=\frac1{n-k}\int_{S\cap H^\perp}\rho_K^{n-k}$ for all $H$. Let $\eta\ge0$ be a smooth function on $SO(n)$ with integral $1$ and $\Gamma_\eta(x)=\int\eta(v)\Gamma(vx)dv$. The relation for the subspaces $vH$, averaged with $\eta$, and (a) for the smooth function $(F_K)_\eta$ give
$\frac1k\int_{S\cap H}(\rho_L^k)_\eta=\frac1{n-k}\int_{S\cap H}\widehat{(F_K)_\eta}$ for all $H$. The spherical Radon transform is injective on even continuous functions, so $\widehat{(F_K)_\eta}=\frac{n-k}k(\|\cdot\|_L^{-k})_\eta$. Let $\eta$ run through an approximate identity: both sides converge as tempered distributions. $\square$

*Proof of Corollary 2.* Let $L=I_kK$. By Lemma D, $\int_S|\hat F_K|^{n/k}=(\frac{n-k}k)^{n/k}\int_S\rho_L^n=(\frac{n-k}k)^{n/k}\,n|L|$, and $\int_S|F_K|^{n/(n-k)}=\int_S\rho_K^n=n|K|$. So (1) is $\frac{n-k}k(n|L|)^{k/n}\le A_{n,k}(n|K|)^{(n-k)/n}$, with equality for balls. The $n$-th power is the claim. Equality means
$\|x\|_K^2=\mathrm{const}\cdot\langle Mx,x\rangle$, first a.e. and then, by continuity, everywhere. $\square$

*Proof of Corollary 3.* If $L=I_kK$, then $K=I_{n-k}L$, by the definition with $H^\perp$ in place of $H$. Since $n-k<n/2$, Corollary 2 gives $|K|^{n-k}\le C_{n,n-k}|L|^k$, with equality only if $L$ is a centred ellipsoid; then $K=I_{n-k}L$ is one too, because $I_{n-k}$ commutes with linear maps up to the usual factor (or by Lemma D). For balls
there is equality, so $C_{n,n-k}^{-1}|K|^{n-k}=|I_kB_K|^k$. $\square$

*Proof of Corollary 4.* (a) is Theorem 1 for $F=F_K$, because $\int_S|F_K|^{n/(n-k)}d\theta=\int_S\rho_K^nd\theta=n|K|$; for equality see the proof of Corollary 2. (Since $|\widehat{F_K}(r\theta)|>1$ if and only if $r<|\widehat{F_K}(\theta)|^{1/k}$, we have
$V_k(K)=\frac1n\int_S|\widehat{F_K}|^{n/k}d\theta$.)
(b) Let $k'=n-k\in(0,\frac n2)$ and let $H$ be the function with which $\widehat{F_K}$ agrees outside $0$. It is homogeneous of degree $-k=-n+k'$. We may assume $H\in L^{n/k}(S)=L^{n/(n-k')}(S)$. Then $H$ is locally integrable on $\mathbb R^n$, and
$\widehat{F_K}-H$ is a distribution supported at $0$ and homogeneous of degree $-k>-n$. Derivatives of the point mass have degrees $\le-n$, so $\widehat{F_K}=H$. $F_K$ is even, hence $\hat H=F_K$. Theorem 1 for $H$ and $k'$ says
$$(n|K|)^{\frac{n-k}n}=\|F_K\|_{L^{n/k'}(S)}\le A_{n,n-k}\|H\|_{L^{n/(n-k')}(S)}=A_{n,n-k}\Bigl(\int_S|\widehat{F_K}|^{n/k}d\theta\Bigr)^{k/n},$$
with equality for balls. This is (b). If equality holds, then $H=c\langle Mx,x\rangle^{-k/2}$, so $F_K=\hat H$ is a multiple of $\langle M^{-1}x,x\rangle^{-(n-k)/2}$, and $K$ is a centred ellipsoid. $\square$

*Proof of Corollary 5.* For smooth even $f$ and $F(x)=|x|^{-n+k}f(x/|x|)$ part (a) of the proof of Lemma D gives $R_kf=\hat F|_S/A_0$ with the constant $A_0$ for which $R_k1=1$. So (1) says $\|R_kf\|_q\le\|f\|_p$. By density $R_k$ extends to $L^p_{\rm even}$. $\square$

### 4.8 Corollaries 6 and 7

*Proof of Corollary 6.* Let $k=q\in(0,1)$; since $n\ge2$ we have $k<n/2$. Put $F(u)=\rho_M(u)^{n-q}$ and $F_e(u)=\frac12(F(u)+F(-u))$ on $S$. In polar coordinates $\int_M|x\cdot\theta|^{-q}dx=\frac1{n-q}\int_SF(u)|u\cdot\theta|^{-q}du=\frac1{n-q}\int_SF_e(u)|u\cdot\theta|^{-q}du$.
For even $F_e$ and $0<q<1$ we have $\widehat{F_e}(\theta)=c_q\int_SF_e(u)|u\cdot\theta|^{-q}du$ with $c_q=(2\pi)^{-q}\Gamma(q)\cos\frac{\pi q}2>0$, because $\int_0^\infty r^{q-1}\cos(2\pi rt)dr=c_q|t|^{-q}$. So by Theorem 1
$$n|\Gamma M|=|M|^{-n/q}\int_S\Bigl(\int_M|x\cdot\theta|^{-q}dx\Bigr)^{n/q}d\theta=C|M|^{-n/q}\|\widehat{F_e}\|_{L^{n/q}(S)}^{n/q}\le C'|M|^{-n/q}\|F_e\|_{L^{n/(n-q)}(S)}^{n/q}\le C'|M|^{-n/q}\bigl(n|M|\bigr)^{\frac{n-q}q}=\frac{C''}{|M|},$$
where $C,C',C''$ depend only on $n,q$. All steps are equalities for balls. If equality holds, then $\|F_e\|=\|F\|$ in the strictly convex space $L^{n/(n-q)}(S)$, so $F$ is even, and $M$ is a centred ellipsoid by Theorem 1. $\square$

(The formula for $\widehat{F_e}$ is classical (Koldobsky). It also follows from Lemma B: for the function $f$ of 4.1 one computes $\int_0^\infty r^{q-1}\hat f(r\theta)dr=c_q\int f(x)|x\cdot\theta|^{-q}dx$ as an Abel mean.)

*Proof of Corollary 7.* Let $\alpha=n-p\in[\frac n2,n)$, $g_E(x)=|E\cap(E+x)|$ and $F(x)=\int_0^\infty t^{\alpha-1}g_E(tx)dt$, homogeneous of degree $-\alpha=-n+p$. *Step 1* (Haddad and Ludwig): $\int_SF^{n/\alpha}d\theta$ is at most its value for $E^*$, with equality only for ellipsoids. Let $\rho=F^{1/\alpha}$ on $S$,
$\rho_R=\min\{\rho,R\}$, and let $L_R$ be the star-shaped set with radial function $\rho_R$. Then
$$n|L_R|\le\int_S\rho_R^{n-\alpha}\rho^\alpha d\theta=\int_{\mathbb R^n}g_E(x)\|x\|_{L_R}^{-(n-\alpha)}dx=\int\!\!\int1_E(y)1_E(y-x)\|x\|_{L_R}^{-(n-\alpha)}dy\,dx\le\Bigl(\frac{|L_R|}{|B|}\Bigr)^{\frac{n-\alpha}n}\int g_{E^*}(x)|x|^{-(n-\alpha)}dx$$
by Riesz's inequality, since the superlevel sets of $\|x\|_{L_R}^{-(n-\alpha)}$ are dilates of $L_R$. So $|L_R|$ is bounded, and with $R\to\infty$ we get $|L|^{\alpha/n}\le C\int g_{E^*}|x|^{-(n-\alpha)}dx$, with equality for $E=E^*$, when $L$ is a ball. Equality forces equality in Riesz's inequality for $E$, $E$ and
almost all dilates of $L$; by Burchard's theorem $E$ is an ellipsoid. *Step 2.* $g_E$ is bounded and integrable and $\widehat{g_E}=|\widehat{1_E}|^2$ is bounded and integrable. So $F$ is locally integrable, and as in the proof of Lemma B $\hat F(\xi)=\int_0^\infty r^{p-1}|\widehat{1_E}(r\xi)|^2dr$. For
$p<\frac n2$ Theorem 1 with $k=p$ and Step 1 give $\|\hat F\|_{L^{n/p}(S)}\le A_{n,p}\|F\|_{L^{n/\alpha}(S)}\le A_{n,p}\|F_{E^*}\|_{L^{n/\alpha}(S)}=\|\widehat{F_{E^*}}\|_{L^{n/p}(S)}$; the last equality holds because $F_{E^*}$ is constant on $S$. For $p=\frac n2$ use the spherical Parseval formula
$\int_S|\hat F|^2=\int_S|F|^2$ for homogeneous functions of degree $-\frac n2$ in place of Theorem 1. Conversely, both sides of the claim are the same for $E$ and $TE+x_0$, $\det T=1$. $\square$

For convex $K$ the body $F_pK$ is defined by $\rho_{F_pK}(\theta)^p=\frac p{|K|}\int_0^\infty|\widehat{1_K}(r\theta)|^2r^{p-1}dr$ (up to the normalization of the Fourier transform, which gives a dilation by an absolute constant). So Corollary 7 says $|K|^{\frac{p-n}p}|F_pK|\le|B|^{\frac{p-n}p}|F_pB|$ for $0<p\le\frac n2$.

### 4.9 Proof of Theorem 8

Let $k=-p\in(-2,0)$, and $\kappa=\frac{n-k}2>\frac n2$, $c$, $G$, $w$, $B$, $J$ as in 4.0 and 4.3. Again $w>0$ on $(1,\infty)$, because $\kappa>0>\frac k2$, and $\beta=\frac{n-2k}4>0$. The integral for $J[G]$ in 4.6 is finite, because $-\frac k2-2<-1$.

*Reduction to symmetric bodies.* Let $K_e$ be the star body with $\rho_{K_e}^{n+p}(u)=\frac12(\rho_K^{n+p}(u)+\rho_K^{n+p}(-u))$. Then $\int_{K_e}|x\cdot\theta|^pdx=\int_K|x\cdot\theta|^pdx$, and $|K_e|\ge|K|$ by concavity of $t\mapsto t^{n/(n+p)}$, with equality only if $K=-K$. The right side of the claim is a
negative power of $|K|$ times a constant, so the claim for $K_e$ implies the one for $K$. So let $K=-K$, and by scaling $|K|=|B|$.

*The ray inequality.* Let $a\in\mathcal H$ be real with $\int_0^\infty r^{k-1}|a-G|dr<\infty$. Put $A[a]=\int_0^\infty r^{k-1}(a(r)-1)dr\in(-\infty,\infty]$. For $a=G$ this is $A[G]=\frac12\pi^{-k/2}\Gamma(\frac k2)<0$, by analytic continuation or by one integration by parts. Step 1 and Step 2 of the proof of Lemma C hold word for word: all integrals with $h=a-G$
converge absolutely, since $\int_0^\infty r^{k-1}|h|dr<\infty$. So $J[a]\ge J[G]+\int_0^\infty r^{k-1}(a-G)dr=J[G]+A[a]-A[G]$. The hypothesis on $a$ is satisfied by $a_\lambda(r)=a(\lambda r)$ too, if $\int_0^\infty r^{k-1}|G-G(\lambda\,\cdot)|dr<\infty$, which is true. As in Step 3, $nJ[G]=kA[G]$ (both factors on the right are negative), and
$$J[a]\ge\lambda^{n}\bigl(1+\tfrac pn\bigr)|A[G]|-\lambda^{n+p}|A[a]|\qquad(\lambda>0)$$
if $A[a]<0$; with $\lambda^p=|A[G]|/|A[a]|$ this gives $J[a]\ge J[G]\bigl(|A[a]|/|A[G]|\bigr)^{-n/p}$.

*Integration.* Let $f=e^{-\pi\|x\|_K^2}$ and $g=\hat f$, real and even, $g(0)=\int f=1$. For all $\theta$ we have $0\le1-g(r\theta)=\int f(x)(1-\cos2\pi rx\cdot\theta)dx\le Cr^2$. So $a_\theta(r)=g(r\theta)$ satisfies the hypotheses for a.e. $\theta$, and
$A[a_\theta]=-\int f(x)\int_0^\infty r^{-p-1}(1-\cos2\pi rx\cdot\theta)dr\,dx=-C_p\int f(x)|x\cdot\theta|^pdx=-C_{n,p}\int_K|x\cdot\theta|^pdx$ with positive constants. Lemma A and the estimates of the two terms of (5) in 4.4 do not depend on the sign of $k$. So $\int_SJ[a_\theta]d\theta\le\omega J[G]$, and
$$\int_S\Bigl(\int_K|x\cdot\theta|^pdx\Bigr)^{-n/p}d\theta\le\omega\,\bigl(|A[G]|/C_{n,p}\bigr)^{-n/p},$$
with equality for $K=B$. If equality holds, then as in 4.5 $f$ is a Gaussian, and $K$ is a centred ellipsoid. $\square$

## 5. What this means for the question on the sheet

* The question of Koldobsky, Paouris and Zymonopoulou and the conjecture (5) of the survey are settled for all $1\le k<n/2$: yes, with equality only for centred ellipsoids. For $k>n/2$ the reversed inequality holds. Nothing remains open in the statement of the sheet.
* The version with a real parameter $k$ (Yaskin, Question 1) is settled too: all real $0<k<n/2$, all origin-symmetric star bodies.
* Items (1), (3), (4), (9) of the section "Our progress" are special cases or weaker forms, except for the additional information in (2), (5), (8), (10). The inequality (7) of the sheet is also independent (its right side is not a constant).
* The case $k\mid n$ was proved in the project by the Brascamp-Lieb-Luttinger inequality. The new proof does not use rearrangements; it uses the sharp Hausdorff-Young inequality on $\mathbb R^n$ for all exponents $Q\ge2$ at the same time.

## 6. Literature

(To be completed after the search; see the final version of this section.)

## 7. Steps that an auditor should attack

1. Lemma C, Step 2: the mirror term and the exponent bookkeeping $\kappa-1-\frac n2\to\frac k2-1$; the sign of $w$; the convexity inequality for complex $a$.
2. Lemma C, Step 1: positivity needs $\beta=(n-2k)/4>0$.
3. Lemma B: the identification of the distribution $\hat F$ with the ray integral, for $F$ only in $L^p(S)$.
4. The use of (HY) in (6): exponents and normalization of the Fourier transform; the constant is exactly $Q^{-n/2}$.
5. Equality: the exact form of Lieb's theorem ($M$ real, $b$ complex).
6. Lemma D for bodies whose radial functions are only continuous.

## 8. Proposed text for the sheet

(To be completed with the literature section.)

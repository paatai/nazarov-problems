Curated by Paata Ivanisvili

# Busemann's inequality for k-intersection bodies, all k < n/2: a sharp Hausdorff-Young inequality for homogeneous functions

Problem N118 (Koldobsky-Paouris-Zymonopoulou; Alfonseca-Nazarov-Ryabogin-Yaskin, inequality (5); Yaskin, real parameter).
Folder `targets/busemann-k-intersection-52/`. Role: constructor A. Started 06:58 PT, main proof found 07:43 PT, this version 08:04 PT, 22 December 2026.

**Status: PROVED.** The conjecture is proved in full: for all $n\ge2$, all real $0<k<n/2$ (in particular all integers $1\le k<n/2$, whether or not $k$ divides $n$;
the first open case was $(5,2)$) and all origin-symmetric star bodies, with equality only for centred ellipsoids. For $n/2<k<n$ the reversed inequality follows by duality, so Yaskin's Question 1 has the answer yes in
both ranges. The statement is proved in a stronger form, for all complex functions on the sphere (Theorem 1): it is the Hausdorff-Young inequality for homogeneous functions of Gressman and Stein with the sharp constant.
The proof of the inequality is one page long and uses one theorem from the literature, the sharp Hausdorff-Young inequality of Babenko and Beckner; the equality cases use in addition Lieb's theorem that its extremizers are Gaussians.
Further consequences that are not needed for the question of the sheet are in a separate file, `constructor_A2.md`; nothing here depends on it.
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
> $k$-dimensional subspaces $H$ (normalized measures). Then $\|R_kf\|_{L^{n/k}(\sigma_{n-1})}\le\|f\|_{L^{n/(n-k)}(\sigma_{n-1})}$ for all even complex $f\in L^{n/(n-k)}$; so the norm is $1$ (compare formula (6) in Section 4 of the survey).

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
$\int(f*f)^2=\int(f_B*f_B)^2$ with $f_B=e^{-\pi|x|^2}$. The superlevel sets of $f$ are the dilates of $K$, and those of $f_B$ are the balls of the same volumes. Hence for almost all $a,b,c>0$ Riesz's inequality is an equality for $aK$, $bK$ and the superlevel set $\{f*f>c\}$, and Burchard's theorem shows that $K$ is a centred ellipsoid, as in the paper on the case $k\mid n$. (This remark is not used.)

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
there is equality, so $C_{n,n-k}^{-1}|K|^{n-k}=|I_kB_K|^k$. Conversely, if $K$ is a centred ellipsoid, then so is $L$ by Lemma D, and there is equality in Corollary 2 for $L$. $\square$

*Proof of Corollary 4.* (a) is Theorem 1 for $F=F_K$, because $\int_S|F_K|^{n/(n-k)}d\theta=\int_S\rho_K^nd\theta=n|K|$; for equality see the proof of Corollary 2. (Since $|\widehat{F_K}(r\theta)|>1$ if and only if $r<|\widehat{F_K}(\theta)|^{1/k}$, we have
$V_k(K)=\frac1n\int_S|\widehat{F_K}|^{n/k}d\theta$.)
(b) Let $k'=n-k\in(0,\frac n2)$ and let $H$ be the function with which $\widehat{F_K}$ agrees outside $0$. It is homogeneous of degree $-k=-n+k'$. We may assume $H\in L^{n/k}(S)=L^{n/(n-k')}(S)$. Then $H$ is locally integrable on $\mathbb R^n$, and
$\widehat{F_K}-H$ is a distribution supported at $0$ and homogeneous of degree $-k>-n$. Derivatives of the point mass have degrees $\le-n$, so $\widehat{F_K}=H$. $F_K$ is even, hence $\hat H=F_K$. Theorem 1 for $H$ and $k'$ says
$$(n|K|)^{\frac{n-k}n}=\|F_K\|_{L^{n/k'}(S)}\le A_{n,n-k}\|H\|_{L^{n/(n-k')}(S)}=A_{n,n-k}\Bigl(\int_S|\widehat{F_K}|^{n/k}d\theta\Bigr)^{k/n},$$
with equality for balls. This is (b). If equality holds, then $H=c\langle Mx,x\rangle^{-k/2}$, so $F_K=\hat H$ is a multiple of $\langle M^{-1}x,x\rangle^{-(n-k)/2}$, and $K$ is a centred ellipsoid. $\square$

*Proof of Corollary 5.* For smooth even $f$ and $F(x)=|x|^{-n+k}f(x/|x|)$ part (a) of the proof of Lemma D gives $R_kf=\hat F|_S/A_0$ with the constant $A_0$ for which $R_k1=1$. So (1) says $\|R_kf\|_q\le\|f\|_p$. By density $R_k$ extends to $L^p_{\rm even}$. $\square$

## 5. What this means for the question on the sheet

* The question of Koldobsky, Paouris and Zymonopoulou and the conjecture (5) of the survey are settled: yes for all $1\le k<n/2$ and all origin-symmetric star bodies for which $I_kK$ exists, with equality only for centred ellipsoids. The first open case $(5,2)$ is included. For $k>n/2$ the reversed inequality holds.
* Yaskin's Question 1 (real parameter, no sign condition, both ranges, equality cases) is settled with the answer yes.
* Nothing remains open in the statement of the sheet. Items (1), (3), (4), (6), (7) of the section "Our progress" and the inequality $V_k(K)\le V_k(B_K)$ in item (9) are now special cases or weaker forms. Additional information, which does not follow from Theorem 1, is in items (2) (several bodies), (5) and (9) (a quadratic remainder term), (8) for $k<n/4$ and (10) (iterates). (For $k\ge n/4$ item (8) follows from Corollary 2, applied to $K$ and to $I_kK$, and from Parseval's formula if $k=n/4$.)
* The proof does not use rearrangements. The known case $k\mid n$ gets a new proof. The case $k=1$ is a proof of Busemann's intersection inequality from the sharp Hausdorff-Young inequality.

## 6. Literature

Read (sources in /tmp, not in the repository): Yaskin arXiv:2208.03882 (introduction, preliminaries, the theorems on general star bodies; of the local theorem only the statement); Gressman and Stein, author's preprint of 2005 (complete); Langharst, Manui, Zvavitch arXiv:2601.20117v3 (introduction and the statements on volume inequalities); Haddad and Ludwig
arXiv:2212.12194 (statements); Adamczak, Paouris, Pivovarov, Simanjuntak arXiv:2211.16263 (statements for negative exponents); Christ arXiv:1406.1210 (introduction); the sheet; the papers of the project on this problem in part. Searches on 22 December 2026 (web and arXiv): Busemann inequality for $k$-intersection bodies; works citing Yaskin; sharp Hausdorff-Young
inequality for homogeneous functions or distributions; sharp $L^p$-$L^q$ bounds for the cosine transform with negative exponent; $L^p$ Blaschke-Santal\'o inequality for negative $p$. No solution of the problem and no sharp form of Theorem 1 was found.

| claim | verdict |
|---|---|
| (1) with some constant instead of $A_{n,k}$ | KNOWN: Gressman and Stein, J. Anal. Math. 100 (2006), Theorem 1, "a la Hausdorff-Young", for regular homogeneous distributions, also for non-isotropic dilations and complex degree; they derive it from the Hausdorff-Young inequality by interpolation, since $F$ is in weak $L^p$. For even functions with the factor $(n/2k)^{k/2}$: Yaskin 2024, Theorem 2 |
| (1) with the sharp constant, equality cases | NEW AS FAR AS WE CAN TELL. Known before for $F=F_K$: $k=1$ (Busemann 1953); $k\mid n$, and real $k$ near $n/m$ with $m$ even (this project); $0<k<1$ with integer $n/k$ (Adamczak et al., Theorem 2.3), and all $0<k<1$ if $n$ is a power of $2$ (for $n=2$ Lieb 1983; see item (9) of the sheet); $k=n/2$ (Plancherel); near ellipsoids (Yaskin; this project) |
| Corollaries 2-5 | NEW AS FAR AS WE CAN TELL, except for the cases just listed |

Credit for the ideas: that a homogeneous function is a Mellin average of the dilates of $e^{-\pi\|x\|_K^2}$ and its Fourier transform a ray integral is standard (Koldobsky's book). The deep input is the theorem of Babenko and Beckner, and Lieb's theorem for equality. The use of a convex functional with the prescribed derivative at the optimizer is a standard duality argument; what seems to be new is the functional
$J$: the exponents $x+1<2$, for which the Hausdorff-Young inequality goes in the wrong direction, are replaced by the quadratic forms $\langle\hat f,\hat f(\sqrt s\,\cdot)\rangle$, which depend only on the volume.

References used in the proofs: K. I. Babenko, Izv. Akad. Nauk SSSR Ser. Mat. 25 (1961), 531-542 (English: Amer. Math. Soc. Transl. (2) 44 (1965), 115-128). W. Beckner, Ann. of Math. 102 (1975), 159-182, DOI 10.2307/1970980. E. H. Lieb, Invent. Math. 102 (1990), 179-208, DOI 10.1007/BF01233426. The exact form of (HY) and of Lieb's theorem
($M$ real, $b$ complex) was checked in the introduction of Christ's paper, with the same normalization of the Fourier transform; the original papers were not at hand.

## 7. Steps that an auditor should attack

1. Lemma C, Step 2: the mirror term $B(G,h)$ and the exponents ($s^{\kappa-1-n/2}ds\to x^{k/2-1}dx$); the sign of $w$; convexity for complex $a$; absolute convergence for functions $a$ with $J[a]=\infty$.
2. Lemma C, Step 1: positivity needs $\beta=(n-2k)/4>0$.
3. Lemma B: the distribution $\hat F$ is the ray integral, for $F$ only in $L^p(S)$ (so for bodies with $\rho_K$ only continuous).
4. (6): exponents and normalization in (HY); the result is exactly $Q^{-n/2}$, and it must be used for all $Q\ge2$, not only near $n/k$.
5. The first term of (5): it does not depend on $F$ (Lemma A(b)); this uses that $u$ is homogeneous of degree $0$.
6. Equality: the exact form of Lieb's theorem, and the comparison on rays.
7. Lemma D for bodies whose radial functions are only continuous.
8. Corollary 4(b): the identification $\widehat{F_K}=H$ and the use of Theorem 1 for a function $H$ that may change sign.

Independent numerical test (not used): `code_A/check_sphere.py`, output `check_sphere.txt`. Zonal functions (real, complex, positive with thin spikes) on $S^{n-1}$, multipliers of spherical harmonics, 12 pairs $(n,k)$ including $(5,2)$: the quotient of the two sides of (1) stays below $1$ up to rounding, also along the monotone iteration $F\mapsto|\hat F|^{q-2}\hat F$, and ellipsoids give $1$ to nine digits. It does not use any
formula of the proof.

## 8. Proposed text for the sheet

*Literature status* (replace): "SOLVED in this project for all $1\le k<n/2$ (item (0) below); for every $n/2<k<n$ the question as printed in \cite{KPZ11} has a negative answer, by \cite[Theorem~5]{Yas24} and duality, and the reversed inequality holds (item (0))."

*Our progress* (new first item; the label "verified" only after audit and blind reconstruction; until then "claimed, audit pending"):

```latex
\begin{enumerate}
\item[(0)] \textbf{The conjecture holds for all $1\le k<n/2$ and all star bodies}, with equality only for centred ellipsoids; for $n/2<k<n$ the reversed inequality holds, with the same
equality cases. More generally, let $0<k<n/2$ be real, $p=\frac n{n-k}$, $q=\frac nk$, and let $F\in L^p(S^{n-1})$ be a complex function, extended to $\R^n\setminus\{0\}$ as a homogeneous
function of degree $-n+k$. Then
\[
\|\widehat F\|_{L^q(S^{n-1})}\le A_{n,k}\|F\|_{L^p(S^{n-1})},
\]
where $A_{n,k}$ is the constant that gives equality for $F=|x|^{-n+k}$; equality holds only for $F(x)=c\,\langle Mx,x\rangle^{-(n-k)/2}$ with $c\in\C$ and a positive definite matrix $M$. This is the
Hausdorff--Young inequality for homogeneous functions of Gressman and Stein \cite[Theorem~1]{GS06} with the sharp constant. It answers Yaskin's question for a real parameter
\cite[Question~1]{Yas24} for all origin-symmetric star bodies and all real $0<k<n$, $k\ne n/2$. Items (1), (3), (4), (6), (7) and the inequality in (9) without the remainder term are now special cases or weaker forms.
\end{enumerate}

\smallskip\noindent\textbf{Proof of (0).} Let $\|F\|_p^p=|S^{n-1}|$, $N=|F|^{-1/(n-k)}$, $u=F/|F|$, $f=u\,e^{-\pi N^2}$ and $g=\widehat f$. Then $\int|f|^P=P^{-n/2}$ for all $P>0$, and
\[
\int g(\xi)\overline{g(\sqrt s\,\xi)}\,d\xi=\int f(x)\,\overline{s^{-n/2}f(x/\sqrt s)}\,dx=(1+s)^{-n/2}\qquad(s>0),
\]
because $u$ is homogeneous of degree $0$. By the sharp Hausdorff--Young inequality \cite{Bec75}, $\int|g|^{Q}\le Q^{-n/2}$ for all $Q\ge2$. For $F=|x|^{-n+k}$ we have $g=e^{-\pi|\xi|^2}$ and equality. Since
$F$ is a multiple of $\int_0^\infty t^{n-k-1}f(t\,\cdot)\,dt$, $\widehat F(\theta)$ is the same multiple of $A[a_\theta]=\int_0^\infty r^{k-1}a_\theta(r)\,dr$, where $a_\theta(r)=g(r\theta)$. Let $\kappa=\frac{n-k}2$, $c=\pi^\kappa/\Gamma(\kappa)$, $G(r)=e^{-\pi r^2}$, and for functions $a$ on $(0,\infty)$
\[
J[a]=c\,\mathrm{Re}\int_0^1s^{\kappa-1}\!\int_0^\infty r^{n-1}a(r)\overline{a(\sqrt s\,r)}\,dr\,ds
+c\int_1^\infty\frac{x^{\kappa-1}-x^{k/2-1}}{x+1}\int_0^\infty r^{n-1}|a(r)|^{x+1}\,dr\,dx .
\]
The first term is a nonnegative quadratic form: after the substitution $r=e^v$ it is a convolution form with the kernel $e^{-(n-2k)|t|/2}$. The weight in the second term is nonnegative because $\kappa>k/2$. So $J$ is convex. Its derivative
at $G$ in the direction $h$ is
\[
c\,\mathrm{Re}\int_0^\infty r^{n-1}h\Bigl[\int_0^1x^{\kappa-1}G^x\,dx+\int_1^\infty x^{\frac k2-1}G^x\,dx+\int_1^\infty(x^{\kappa-1}-x^{\frac k2-1})G^x\,dx\Bigr]dr=\mathrm{Re}\int_0^\infty r^{k-1}h\,dr,
\]
since $c\int_0^\infty x^{\kappa-1}e^{-\pi xr^2}dx=r^{-(n-k)}$; the second integral comes from the factor $a(\sqrt s\,r)$, with $x=1/s$. Hence $J[a]\ge J[G]+\mathrm{Re}A[a]-A[G]$. Replace $a(r)$ by $\zeta a(\lambda r)$, $|\zeta|=1$, and optimize over
$\lambda>0$: $J[a]\ge J[G]\,(|A[a]|/A[G])^{n/k}$. Integrate this for $a=a_\theta$ over $\theta\in S^{n-1}$. By the two facts above $\int_{S^{n-1}}J[a_\theta]\,d\theta\le|S^{n-1}|\,J[G]$. This is the claim. If equality holds, then the Hausdorff--Young inequality is an equality for $f$ and almost all $Q>2$, so $f$ is a Gaussian by
Lieb's theorem \cite{Lie90}. For $F=\|\cdot\|_K^{-n+k}$ we get the conjecture, since $\rho_{I_kK}^k=\frac k{n-k}\widehat F$ on $S^{n-1}$. For $k>n/2$ apply the result to $\widehat F$ and $n-k$. $\square$
```

*What remains* (replace): "Nothing in the statement of the problem." (A sentence on neighbouring inequalities can be added after the audit of `constructor_A2.md`.)

*Credit* (add): "(0): The inequality with a constant that is not sharp is due to Gressman and Stein \cite{GS06}, and for even functions, with the constant $(n/2k)^{k/2}$, to Yaskin \cite{Yas24}. The proof uses the theorems of Babenko \cite{Bab61}, Beckner \cite{Bec75} and Lieb \cite{Lie90}. The sharp constant and the equality cases are new as far as we can tell."

*Bibliography* (add):

```latex
\bibitem[Bab61]{Bab61} K.~I.~Babenko, \emph{An inequality in the theory of Fourier integrals}, Izv. Akad. Nauk SSSR Ser. Mat. \textbf{25} (1961), 531--542 (Russian); English transl.: Amer. Math. Soc. Transl. (2)
\textbf{44} (1965), 115--128.
\bibitem[GS06]{GS06} P.~T.~Gressman, E.~M.~Stein, \emph{Regularity of the Fourier transform on spaces of homogeneous distributions}, J. Anal. Math. \textbf{100} (2006), 211--222, DOI 10.1007/BF02916761.
\bibitem[Lie90]{Lie90} E.~H.~Lieb, \emph{Gaussian kernels have only Gaussian maximizers}, Invent. Math. \textbf{102} (1990), no.~1, 179--208, DOI 10.1007/BF01233426.
```

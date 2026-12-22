Curated by Paata Ivanisvili

# N118, part 2: equality without Lieb's theorem, stability for all bodies, and three neighbouring inequalities

Problem N118. Folder `targets/busemann-k-intersection-52/`. Role: constructor A. This version 08:19 PT, 22 December 2026.
[A] = `constructor_A.md` (frozen, md5 29ba841028e9985446702696125483c2). Its notation, Theorem 1 and Lemmas A, B, C are used here. Nothing in [A] depends on this file.

**Status: PROVED** (Proposition 1, Theorems 2, 3, Corollaries 4, 5). Theorem 2 uses, besides [A], the local theorem of the finished paper `paper/busemann-k-intersection-local` (Theorem 4(a) there). None of the results is needed for the question of the sheet, which is settled by [A].
Not claimed: a value of any constant in Theorem 2; Corollary 4 for $n/2<p<n$; uniqueness of the solutions of $I_k(I_kK)=cK$.

---

## 1. Claims

> **Proposition 1.** The equality cases in Theorem 1 of [A] can be proved without Lieb's theorem. So Theorem 1 of [A], with its equality cases, depends only on the sharp Hausdorff-Young inequality (and not on its equality cases).

For an origin-symmetric star body $K$ and real $0<k<n/2$ let $V_k(K)=\frac1n\int_S|\widehat{F_K}|^{n/k}d\theta$, $F_K=\|\cdot\|_K^{-n+k}$; if $k$ is an integer and $I_kK$ exists, then $|I_kK|/|I_kB_K|=V_k(K)/V_k(B_K)$. Let $d(K)=\inf_E|K\triangle E|/|K|$, where $E$ runs over all centred ellipsoids; $0\le d(K)\le1$.

> **Theorem 2 (stability for all bodies).** Let $n\ge2$ and let $0<k<n/2$ be real. There is $c=c(n,k)>0$ such that for every origin-symmetric star body $K\subset\mathbb R^n$
> $$V_k(K)\le e^{-c\,d(K)^2}\,V_k(B_K).$$
> In particular $|I_kK|\le e^{-c\,d(K)^2}|I_kB_K|$ if $k$ is an integer and $I_kK$ exists. If $n/2<k\le n-1$ is an integer and $I_kK$ exists, then $|I_kK|\ge e^{c\,d(I_kK)^2}|I_kB_K|$ with $c=c(n,k)>0$. The exponent $2$ is optimal.

> **Theorem 3 (polar centroid bodies, all $-1<p<2$).** Let $n\ge2$, $-1<p<2$, let $K\subset\mathbb R^n$ be a star body, not necessarily symmetric, and let $\Gamma_pK$ be the set with the radial function
> $$\rho_{\Gamma_pK}(\theta)=\Bigl(\frac1{|K|}\int_K|x\cdot\theta|^p\,dx\Bigr)^{-1/p}\quad(p\ne0),\qquad\rho_{\Gamma_0K}(\theta)=\exp\Bigl(-\frac1{|K|}\int_K\log|x\cdot\theta|\,dx\Bigr).$$
> Then $|K|\,|\Gamma_pK|\le|B|\,|\Gamma_pB|$, $B$ the unit ball, with equality if and only if $K$ is a centred ellipsoid.

(Known: $p\ge1$ with the equality cases; the inequality for $0\le p<1$, and for $-1<p<0$ if $n/|p|$ is an integer. See Section 4.)

> **Corollary 4 (Fourier mean bodies).** Let $n\ge2$ and $0<p\le n/2$. (a) Let $E\subset\mathbb R^n$ be measurable, $0<|E|<\infty$, and let $E^*$ be a ball with $|E^*|=|E|$. Then
> $$\int_S\Bigl(\int_0^\infty r^{p-1}|\widehat{1_E}(r\theta)|^2dr\Bigr)^{n/p}d\theta\ \le\ \int_S\Bigl(\int_0^\infty r^{p-1}|\widehat{1_{E^*}}(r\theta)|^2dr\Bigr)^{n/p}d\theta ,$$
> with equality if and only if $E$ is an ellipsoid (with any centre) up to a null set.
> (b) For nonnegative $\chi\in L^s(\mathbb R^n)$, $s=\frac{2n}{2n-p}$, $\bigl(\int_S(\int_0^\infty r^{p-1}|\hat\chi(r\theta)|^2dr)^{n/p}d\theta\bigr)^{p/n}\le D_{n,p}\|\chi\|_{L^s}^2$, where $D_{n,p}$ gives equality for $\chi_0(x)=(1+|x|^2)^{-(2n-p)/2}$; for $\chi\ne0$ equality holds only for $\chi=a\,\chi_0\circ\phi$ with $a>0$ and an invertible affine map $\phi$.

> **Corollary 5 (Radon transform).** Let $d\ge1$ be an integer and $0<k<\frac{d+1}2$ real, $P=\frac{d+1}{d+1-k}$, $Q=\frac{d+1}k$. For a Schwartz function $g$ on $\mathbb R^d$, $\omega\in S^{d-1}$, $s\in\mathbb R$ let $R_kg(\omega,s)=\int_{\mathbb R}|2\pi\tau|^{k-1}\hat g(\tau\omega)e^{2\pi i\tau s}d\tau$ (so $R_1g(\omega,s)=\int_{y\cdot\omega=s}g$ is the
> Radon transform, and $R_k=|\partial_s|^{k-1}R_1$). Then
> $$\Bigl(\int_{S^{d-1}}\int_{\mathbb R}|R_kg|^Q\,ds\,d\omega\Bigr)^{1/Q}\le(2\pi)^{k-1}2^{1/P}A_{d+1,k}\,\|g\|_{L^P(\mathbb R^d)} .$$
> $R_k$ extends to $L^P(\mathbb R^d)$, and for the extension equality holds, for $g\ne0$, if and only if $g(y)=c\,\langle M(1,y),(1,y)\rangle^{-(d+1-k)/2}$ a.e., with $c\in\mathbb C$ and a positive definite $(d+1)\times(d+1)$ matrix $M$.

## 2. Claim ledger

| claim | tag |
|---|---|
| Lemma 1 (deficit on rays), Lemma 2 (Gaussian on rays implies Gaussian) | [proved] |
| Proposition 1 | [proved]; from [A] and Lemmas 1, 2 |
| Proposition S (almost equality implies $d(K)$ small) | [proved]; from [A] and Lemmas 1, 2 |
| Theorem 2 | [proved]; Proposition S and Theorem 4(a) of `paper/busemann-k-intersection-local` |
| Theorem 3 | [proved]; only the sharp Hausdorff-Young inequality is cited |
| Corollary 4 | [proved]; (a) cites Riesz and Burchard, (b) the affine inequality of Haddad and Ludwig |
| Corollary 5 | [proved] from Theorem 1 of [A] |
| `code_A/a2check.py` (Theorem 3 for $n=2$, Corollary 4(a) for cubes) | [numerical], not used |

## 3. Proofs

### 3.0 Recalled from [A]

$\kappa=\frac{n-k}2$, $c_\kappa=\pi^\kappa/\Gamma(\kappa)$ (called $c$ in [A]), $G(r)=e^{-\pi r^2}$, $w(x)=\frac{x^{\kappa-1}-x^{k/2-1}}{x+1}>0$ for $x>1$, $\mathcal H$ the bounded functions $a$ on $(0,\infty)$ with $\int r^{n-1}|a|^2<\infty$, $B(a,b)=\int_0^1s^{\kappa-1}\int_0^\infty r^{n-1}a(r)\overline{b(\sqrt sr)}drds$,
$A[a]=\int_0^\infty r^{k-1}a\,dr$, $J[a]=c_\kappa\mathrm{Re}B(a,a)+c_\kappa\int_1^\infty w(x)\int_0^\infty r^{n-1}|a|^{x+1}drdx$. If nothing is thrown away, Step 2 of the proof of Lemma C is the identity (for $a=G+h\in\mathcal H$, $J[a]<\infty$)
$$J[a]=J[G]+\mathrm{Re}\,(A[a]-A[G])+c_\kappa\mathrm{Re}\,B(h,h)+c_\kappa\int_1^\infty w(x)\int_0^\infty r^{n-1}\bigl(|G+h|^{x+1}-G^{x+1}-(x+1)G^x\mathrm{Re}\,h\bigr)dr\,dx,\tag{1}$$
where $\mathrm{Re}B(h,h)=2\int_{\mathbb R}|\widehat{Uh}(\tau)|^2\frac{2\beta}{4\beta^2+4\pi^2\tau^2}d\tau\ge0$, with equality only for $h=0$ a.e. ($\beta=\frac{n-2k}4>0$), and the last integrand is $\ge0$.

### 3.1 The deficit on a ray

For $a\in\mathcal H$ let $\lambda=(|A[a]|/A[G])^{1/k}$, and $G_a(r)=\zeta e^{-\pi r^2/\lambda^2}$ with $\zeta=A[a]/|A[a]|$ if $A[a]\ne0$; $G_a=0$ if $A[a]=0$.

**Lemma 1.** There is $c_1=c_1(n,k)>0$ such that for all $a\in\mathcal H$ with $|a|\le1$ and $J[a]<\infty$
$$J[a]-J[G]\,\lambda^n\ \ge\ c_1\int_0^\infty r^{n-1}|a(r)-G_a(r)|^4\,dr .$$

*Proof.* (E) There is an absolute constant $c_2\in(0,1]$ with $|z+h|^Q\ge|z|^Q+Q|z|^{Q-2}\mathrm{Re}(\bar zh)+c_2|h|^Q$ for $z,h\in\mathbb C$, $3\le Q\le4$. For $\varphi(t)=|z+th|^Q$ satisfies $\varphi''(t)\ge Q|z+th|^{Q-2}|h|^2$, and $|z+th|\ge|h||t-t_0|$ with $t_0=-\mathrm{Re}(\bar zh)/|h|^2$. So
$\varphi(1)-\varphi(0)-\varphi'(0)=\int_0^1(1-t)\varphi''(t)dt\ge Q|h|^Q\int_0^1(1-t)\min\{1,|t-t_0|^2\}dt$, and the last integral is bounded below for $t_0\in\mathbb R$. ($z=0$ shows $c_2\le1$.)

Let $A[a]\ne0$ and $b(r)=\bar\zeta a(\lambda r)=G(r)+h(r)$. Then $A[b]=\lambda^{-k}|A[a]|=A[G]$ and $J[b]=\lambda^{-n}J[a]$. By (1), $\mathrm{Re}B(h,h)\ge0$ and (E),
$$\lambda^{-n}J[a]-J[G]\ \ge\ c_\kappa c_2\int_2^3w(x)\int_0^\infty r^{n-1}|h|^{x+1}dr\,dx=\lambda^{-n}c_\kappa c_2\int_2^3w(x)\int_0^\infty r^{n-1}|a-G_a|^{x+1}dr\,dx .$$
Here $|a-G_a|\le2$, so $|a-G_a|^4\le2|a-G_a|^{x+1}$ for $2\le x\le3$. If $A[a]=0$, then $J[a]\ge c_\kappa\int_2^3w\int r^{n-1}|a|^{x+1}drdx$, and the claim follows in the same way. $\square$

### 3.2 A function that is Gaussian on all rays together with its Fourier transform

**Lemma 2.** Let $f=u\,e^{-\pi N^2}\in L^1(\mathbb R^n)$, $f\neq0$, with $N$ homogeneous of degree $1$, $0<N\le\infty$ a.e., $u$ homogeneous of degree $0$, $|u|=1$ where $N<\infty$. Suppose that $g=\hat f\in L^1(\mathbb R^n)$ and that for almost every $(r,\theta)\in(0,\infty)\times S$
$$g(r\theta)=\zeta(\theta)\,e^{-\pi r^2P(\theta)},\qquad|\zeta(\theta)|=1,\quad0<P(\theta)\le\infty .$$
Then $f(x)=C\,e^{-\pi\langle Mx,x\rangle}$ a.e. with $|C|=1$ and a real symmetric positive definite matrix $M$.

*Proof.* *Step 1.* $g$ is continuous. So for almost every $\theta$ the formula holds for all $r>0$ (the right side is $0$ if $P(\theta)=\infty$). Let $r\to0$: $g(0)=\zeta(\theta)$ if $P(\theta)<\infty$, and $g(0)=0$ if $P(\theta)=\infty$. As $g\ne0$, the first case occurs, so $|g(0)|=1$, the second case does not occur, and $\zeta=g(0)$ a.e. Let $r_0>0$
be such that $g\neq0$ on $\{|\xi|\le r_0\}$. The continuous function $g(r_0\theta)/g(0)$ equals $e^{-\pi r_0^2P(\theta)}$ a.e., so it has values in $(0,1]$, and $P$ is a.e. equal to a continuous function $P:S\to[0,\infty)$. Then $g(r\theta)=g(0)e^{-\pi r^2P(\theta)}$ for all $\theta\in S$, $r\ge0$. Since $g\in L^1$, $f$ is a.e. equal to a continuous function, the
inverse transform of $g$; we call it $f$ again. The same argument gives $f(r\theta)=f(0)e^{-\pi r^2N(\theta)^2}$ for all $r,\theta$, with $|f(0)|=1$ and $N^2:S\to[0,\infty)$ continuous.

*Step 2: $N>0$ on $S$.* Let $f_1=f/f(0)=e^{-\pi N^2}>0$ and $g_1=\widehat{f_1}=g/f(0)$. Then $g_1(\xi)=g_1(0)e^{-\pi|\xi|^2P(\xi/|\xi|)}$ with $g_1(0)=\int f_1>0$; so $g_1>0$, and $\int g_1=f_1(0)=1$. If $N(\theta_0)=0$, then $1=f_1(\theta_0)=\int g_1(\xi)\cos(2\pi\theta_0\cdot\xi)d\xi$, so $\int g_1(\xi)(1-\cos2\pi\theta_0\cdot\xi)d\xi=0$. This is impossible, since the integrand is
positive outside a null set.

*Step 3.* By compactness $N(x)\ge c_0|x|$ with $c_0>0$. So $f_1\le e^{-\pi c_0^2|x|^2}$ and $g_1\in C^\infty(\mathbb R^n)$. Let $L$ and $H$ be the homogeneous Taylor polynomials of $g_1$ at $0$ of degree $1$ and $2$. We have $g_1(r\theta)=g_1(0)+rL(\theta)+r^2H(\theta)+O(r^3)$, and on the other hand $g_1(r\theta)=g_1(0)(1-\pi r^2P(\theta)+O(r^4))$; so $L=0$ and $P(\theta)=-H(\theta)/(\pi g_1(0))$. Hence $|\xi|^2P(\xi/|\xi|)=\langle M'\xi,\xi\rangle$ with a
real symmetric $M'\ge0$, and $M'$ is positive definite, since $g_1\in L^1$. So $f_1$ is the inverse transform of a Gaussian, $f_1=f_1(0)e^{-\pi\langle M'^{-1}x,x\rangle}$, $f_1(0)=1$. $\square$

*Remark.* If $f=e^{-\pi\|x\|_K^2}$ with a star body $K$, only Step 3 is needed: $g(0)=\int f>0$, and $f$ has all moments.

### 3.3 Proof of Proposition 1

Let $\int_S|F|^pd\theta=\omega$ and let equality hold in (1) of [A]. As in 4.5 of [A] both sides of (5) of [A] are equal to $\omega J[G]$. So for almost every $\theta$ there is equality in Lemma C for $a_\theta(r)=g(r\theta)$, and since $|g|\le1$, Lemma 1 gives $g(r\theta)=\zeta(\theta)e^{-\pi r^2/\lambda(\theta)^2}$ for almost every $r$ ($P=\lambda^{-2}$; if
$A[a_\theta]=0$ then $a_\theta=0$ and $P=\infty$). Moreover $\int_{\mathbb R^n}|g|=\frac1\omega\int_S\lambda(\theta)^nd\theta=\frac1\omega\int_S\bigl(\frac{|A[a_\theta]|}{A[G]}\bigr)^{n/k}d\theta=1$ by the equality, and $\int|f|=1$. Lemma 2 gives $f=Ce^{-\pi\langle Mx,x\rangle}$, that is $u=C$, $N^2=\langle Mx,x\rangle$ and $F=C\langle Mx,x\rangle^{-(n-k)/2}$ a.e. $\square$

### 3.4 Stability

**Proposition S.** Let $0<k<n/2$, and let $K_i$ be origin-symmetric star bodies with $V_k(K_i)/V_k(B_{K_i})\to1$. Then $d(K_i)\to0$.

*Proof of Theorem 2 from Proposition S.* By Theorem 4(a) of `paper/busemann-k-intersection-local` there are $\delta_0,c_0>0$, depending on $n,k$, with $V_k(K)\le e^{-c_0d(K)^2}V_k(B_K)$ if $d(K)\le\delta_0$; the optimality of the exponent is proved there too. By Proposition S there is $\eta\in(0,1)$ with $V_k(K)\le(1-\eta)V_k(B_K)$ if $d(K)>\delta_0$; and $1-\eta\le e^{-\eta}\le e^{-\eta d(K)^2}$.
So $c=\min\{c_0,\eta\}$. Let now $k>n/2$ and $L=I_kK$. Then $K=I_{n-k}L$ and $|K|\le e^{-c\,d(L)^2}|I_{n-k}B_L|$. For balls $|I_{n-k}B_L|^{n-k}=C|L|^k$ and $|K|^{n-k}=C|I_kB_K|^k$ with the same $C=C_{n,n-k}$. So $|I_kB_K|^k\le e^{-c(n-k)d(L)^2}|L|^k$. $\square$

*Proof of Proposition S.* The quotient and $d$ are invariant under dilations; so let $|K_i|=|B|$. Let $f_i=e^{-\pi\|x\|_{K_i}^2}$, $g_i=\widehat{f_i}$: real, even, continuous, $\int f_i=1$, $|g_i|\le1$, $\|g_i\|_2^2=\|f_i\|_2^2=2^{-n/2}$. Let $\delta_i=1-V_k(K_i)/V_k(B)\to0$. For $\theta\in S$ let $\lambda_i(\theta)\in[0,\infty)$ and $\zeta_i(\theta)\in\{1,-1\}$ be the numbers of
Lemma 1 for $a(r)=g_i(r\theta)$, and $G_i(r\theta)=\zeta_i(\theta)e^{-\pi r^2/\lambda_i(\theta)^2}$ ($G_i(r\theta)=0$ and $\zeta_i(\theta)=1$ if $\lambda_i(\theta)=0$).

*Step 0: $\|g_i-G_i\|_{L^2(\mathbb R^n)}\to0$.* Since $A[g_i(\cdot\,\theta)]=m_0\widehat{F_{K_i}}(\theta)$, we have $\frac1\omega\int_S\lambda_i^nd\theta=V_k(K_i)/V_k(B)=1-\delta_i$. So (5) and the estimates of its right side in 4.4 of [A], together with Lemma 1, give
$$c_1\int_{\mathbb R^n}|g_i-G_i|^4d\xi\le\omega J[G]-J[G]\int_S\lambda_i^nd\theta=\omega J[G]\,\delta_i .$$
Moreover $\int|G_i|^sd\xi=s^{-n/2}\frac1\omega\int_S\lambda_i^nd\theta=s^{-n/2}(1-\delta_i)$ for $s>0$. Hence
$$\|g_i-G_i\|_2^2=\|g_i\|_2^2-\|G_i\|_2^2-2\langle g_i-G_i,G_i\rangle\le2^{-n/2}\delta_i+2\|g_i-G_i\|_4\|G_i\|_{4/3}\to0 .$$

Let $V_i=\{r\theta:0\le r<\lambda_i(\theta)\}$. This is a star-shaped set (if $x\in V_i$ and $0\le s\le1$, then $sx\in V_i$), $|V_i|=(1-\delta_i)|B|$, and $|G_i|\ge e^{-\pi t^2}$ on $tV_i$ for $t>0$.

*Step 1: tightness of $V_i$.* We show: there are matrices $D_i$ with $|\det D_i|=1$ and a number $R_1=R_1(n)$ such that $|D_iV_i\setminus R_1B|\to0$. We omit the index $i$ where possible. For $y\in\mathbb R^n$ let $\sigma(y)=\bigl(\int f(x)\sin^2(2\pi x\cdot y)dx\bigr)^{1/2}$. Since $|\sin(\alpha+\beta)|\le|\sin\alpha|+|\sin\beta|$, $\sigma(y+y')\le\sigma(y)+\sigma(y')$, and $\sigma(-y)=\sigma(y)$. As $f\ge0$ and $\int f=1$,
$$1-|g(y)|\ge\int f\,(1-|\cos2\pi x\cdot y|)dx\ge\tfrac12\sigma(y)^2,\qquad g(2y)=1-2\sigma(y)^2 .\tag{2}$$
So $\{\sigma\le\frac12\}\subset\{y:g(2y)\ge\frac12\}$ has measure at most $2^{-n}\cdot4\|g\|_2^2\le4$.

Let $s_0=\frac1{4\sqrt2\,n}$, let $t=t(n)>0$ with $\pi t^2=s_0^2/2$, and $Y=\{y\in tV:|g(y)|\ge1-s_0^2\}$. On $tV$ we have $|G|\ge e^{-\pi t^2}\ge1-s_0^2/2$, so $|g-G|\ge s_0^2/2$ on $tV\setminus Y$, and $|tV\setminus Y|\le4s_0^{-4}\|g-G\|_2^2\to0$. By (2), $\sigma\le\sqrt2s_0$ on $Y$.
For $x\in tV$ let $b(x)=|\{s\in(0,1]:sx\notin Y\}|$. As $sx\in tV$, $\int_{tV}b\,dx=\int_0^1|\{x\in tV:sx\in tV\setminus Y\}|ds\le\int_0^1\min\{|tV|,s^{-n}|tV\setminus Y|\}ds\to0$. So $Y'=\{x\in tV:b(x)\le\frac18\}$ satisfies $|tV\setminus Y'|\to0$.
Let $x\in Y'$ and $|s|\le\frac12$. The set $\Lambda=\{s'\in(0,1]:s'x\in Y\}$ has measure at least $\frac78$, and $\Lambda$, $\Lambda+s$ lie in an interval of length at most $\frac32<\frac74$; so there is $s'\in\Lambda\cap(\Lambda+s)$, and $sx=s'x-(s'-s)x$. Hence $\sigma(sx)\le2\sqrt2s_0$. For $x_1,\dots,x_n\in Y'$ and $|s_j|\le\frac12$ we get
$\sigma(\sum s_jx_j)\le2\sqrt2ns_0=\frac12$. So the parallelepiped $\{\sum s_jx_j:|s_j|\le\frac12\}$ has measure at most $4$, that is
$$|\det(x_1,\dots,x_n)|\le4\qquad\text{for all }x_1,\dots,x_n\in Y' .$$
For large $i$ we have $|Y'|>0$, and the supremum $\Delta$ of these determinants is positive. Choose $x_j\in Y'$ with $|\det(x_1,\dots,x_n)|\ge\Delta/2$. By Cramer's rule every $x\in Y'$ is $\sum c_jx_j$ with $|c_j|\le2$. Let $D$ be the linear map with $Dx_j=me_j$, $m=|\det(x_1,\dots,x_n)|^{1/n}\le4$. Then $|\det D|=1$ and $DY'\subset[-2m,2m]^n\subset tR_1B$ with
$R_1=8\sqrt n/t$. Hence $|DV\setminus R_1B|=t^{-n}|D(tV)\setminus tR_1B|\le t^{-n}|tV\setminus Y'|\to0$.

If $T$ is a linear map with $|\det T|=1$, then for $f\circ T^{-1}$ in place of $f$ the functions $g$, $G$ are replaced by $g\circ T^*$, $G\circ T^*$, and $V$ by $(T^*)^{-1}V$. The numbers $\delta_i$ and $d(K_i)$ do not change if $K_i$ is replaced by $TK_i$. With $T=(D_i^*)^{-1}$ we may assume from now on that $D_i$ is the identity: $|V_i\setminus R_1B|\to0$.

*Step 2: equicontinuity.* If $\lambda_i(\theta)\le2R_1$, then $\int_\rho^\infty r^{n-1}|G_i(r\theta)|^2dr\le\int_\rho^\infty r^{n-1}e^{-\pi r^2/(2R_1^2)}dr$. The directions with $\lambda_i(\theta)>2R_1$ contribute to $\int|G_i|^2$ at most $2^{-n/2}\frac1\omega\int_{\{\lambda_i>2R_1\}}\lambda_i^nd\theta\le C_n|V_i\setminus R_1B|\to0$, since $\lambda^n\le(1-2^{-n})^{-1}(\lambda^n-R_1^n)$ for $\lambda>2R_1$. By Step 0
$$\lim_{\rho\to\infty}\limsup_{i\to\infty}\int_{|\xi|>\rho}|g_i|^2d\xi=0 .$$
Since $\|f_i(\cdot+y)-f_i\|_2^2=\int|g_i|^2|e^{2\pi iy\cdot\xi}-1|^2d\xi\le(2\pi\rho|y|)^2+4\int_{|\xi|>\rho}|g_i|^2d\xi$, it follows that
$$e(y_0):=\limsup_{i\to\infty}\ \sup_{|y|\le y_0}\|f_i(\cdot+y)-f_i\|_2^2\ \to0\qquad(y_0\to0).$$

*Step 3: tightness of $K_i$.* Let $0<y_0\le1$. (i) *There is $R=R(n,y_0)$ such that $|x|\le R$ for every $x$ with $|2K_i\cap B(x,y_0)|\ge\frac12|y_0B|$.* Let $|x|\ge2$, and let $\Theta\subset S$ be the set of the directions of the points of $2K_i\cap B(x,y_0)$; these points satisfy $|x|/2\le|z|\le2|x|$. So $\frac12y_0^n|B|\le|\Theta|\cdot2y_0(2|x|)^{n-1}$. On the other hand $2K_i$ is star-shaped, so
$2^n|B|=|2K_i|\ge\frac1n|\Theta|(|x|/2)^n$. Together $|x|\le C_ny_0^{-(n-1)}$; let $R$ be the maximum of this number and $2$. (ii) Let $Z_i=\{x\in K_i:|2K_i\cap B(x,y_0)|<\frac12|y_0B|\}$. If $x\in K_i$ and $x+y\notin2K_i$, then $f_i(x)-f_i(x+y)\ge e^{-\pi}-e^{-4\pi}=:c_3>0$. Hence
$$\tfrac12|y_0B||Z_i|\le\int_{y_0B}|\{x\in K_i:x+y\notin2K_i\}|dy\le|y_0B|\,c_3^{-2}\sup_{|y|\le y_0}\|f_i(\cdot+y)-f_i\|_2^2 .$$
By (i) and (ii), $\limsup_i|K_i\setminus R(n,y_0)B|\le2c_3^{-2}e(y_0)$. As $y_0$ is arbitrary, $\lim_{R\to\infty}\limsup_i|K_i\setminus RB|=0$. (Here $n\ge2$ is used.) As in Step 2, with $K_i$ and $f_i$ in place of $V_i$ and $G_i$, this gives $\lim_{\rho\to\infty}\limsup_i\int_{|x|>\rho}f_i^2dx=0$.

*Step 4: the limit.* By Steps 2, 3 and the theorem of Fr\'echet, Kolmogorov and Riesz, $(f_i)$ is relatively compact in $L^2(\mathbb R^n)$. Pass to a subsequence with $f_i\to f$ in $L^2$ and a.e.; then $g_i\to g:=\hat f$ in $L^2$, and by Step 0, for a further subsequence, $G_i\to g$ a.e. For almost every $\theta$ there is convergence at $r\theta$ for almost every $r$. Since
$f_i(r\theta)=e^{-\pi r^2/\rho_{K_i}(\theta)^2}$, the numbers $\rho_{K_i}(\theta)$ converge in $[0,\infty]$, and $f(r\theta)=e^{-\pi r^2N(\theta)^2}$ with $N(\theta)=\lim\rho_{K_i}(\theta)^{-1}\in(0,\infty]$; $N(\theta)=0$ is excluded for a.e. $\theta$ because $f\in L^2$. In the same way $\lambda_i(\theta)$ converges to some $\lambda(\theta)\in[0,\infty)$, the signs $\zeta_i(\theta)$ converge if
$\lambda(\theta)>0$, and $g(r\theta)=\zeta(\theta)e^{-\pi r^2P(\theta)}$ with $P=\lambda^{-2}\in(0,\infty]$. By homogeneity $\int f=2^{n/2}\int f^2=2^{n/2}\lim\int f_i^2=1$ and $\int|g|=2^{n/2}\int|g|^2=2^{n/2}\int f^2=1$. By Lemma 2, $f=e^{-\pi\langle Mx,x\rangle}$ (the constant is $1$, because $f>0$). Let $E=\{\langle Mx,x\rangle\le1\}$, a centred ellipsoid. We have $K_i=\{f_i\ge e^{-\pi}\}$ and $f\ne e^{-\pi}$ a.e.;
so $1_{K_i}\to1_E$ a.e., and with the tightness of Step 3 $|K_i\triangle E|\to0$. So $d(K_i)\to0$ for the subsequence. Every subsequence of the original sequence has a further subsequence with this property. $\square$

### 3.5 Proof of Theorem 3

Let $k=-p\in(-2,1)$; since $n\ge2$, $k<n/2$. Let $\kappa=\frac{n-k}2>0$ and $c_\kappa,G,w,B,J$ as in 3.0. We have $w>0$ on $(1,\infty)$, because $\kappa>k/2$, and $\beta=\frac{n-2k}4>0$. $J[G]$ is finite, because the integrand of the second integral in 4.6 of [A] is $O(x^{-k/2-2})$ and $k>-2$. The proof of (4) in [A] uses only these facts and $\int_0^\infty r^{k-1}|h|dr<\infty$. So for all $a\in\mathcal H$ with $\int_0^\infty r^{k-1}|a-G|dr<\infty$
$$J[a]\ge J[G]+\mathrm{Re}\int_0^\infty r^{k-1}(a-G)\,dr,\quad\text{with equality only if }a=G\text{ a.e.}\tag{3}$$

*Symmetrization.* It is enough to prove the claim for symmetric $K$. Let $\rho_{K_e}(u)=\bigl(\frac12\rho_K(u)^{n+p}+\frac12\rho_K(-u)^{n+p}\bigr)^{1/(n+p)}$. In polar coordinates $\int_K|x\cdot\theta|^pdx=\frac1{n+p}\int_S\rho_K(u)^{n+p}|u\cdot\theta|^pdu$ for $p\neq0$; so the integral is the same for $K$ and $K_e$. The product $|K||\Gamma_pK|$ is
$|K|^{1+n/p}\frac1n\int_S(\int_K|x\cdot\theta|^pdx)^{-n/p}d\theta$. If $p>0$, then $|K_e|\ge|K|$ by concavity of $\tau\mapsto\tau^{n/(n+p)}$, and $1+\frac np>0$. If $-1<p<0$, then $|K_e|\le|K|$ by convexity, and $1+\frac np<0$. In both cases $|K||\Gamma_pK|\le|K_e||\Gamma_pK_e|$, with equality only if $K=-K$. For $p=0$: $|K_e|=|K|$, and
$\int_K\log|x\cdot\theta|dx=\frac1n\int_S\rho_K^n\log|u\cdot\theta|du+\frac1n\int_S\rho_K^n\log\rho_Kdu-\frac{|K|}n$; the first integral is the same for $K_e$, the second is not larger for $K_e$, by strict convexity of $\tau\log\tau$. So $\rho_{\Gamma_0K}\le\rho_{\Gamma_0K_e}$, with equality only if $K=-K$. Since $|K||\Gamma_pK|$ is invariant under dilations, let $K=-K$ and $|K|=|B|$ from now on.

Let $f=e^{-\pi\|x\|_K^2}$, $g=\hat f$, $a_\theta(r)=g(r\theta)=\int f(x)\cos(2\pi rx\cdot\theta)dx$. Then $\int f=1$, and $0\le1-a_\theta(r)\le C r^2$. For a function $h$ on $\mathbb R^n$ that is homogeneous of degree $p$, $\int fh=\int_0^\infty2\pi te^{-\pi t^2}\int_{tK}h\,dx\,dt=C_{n,p}\int_Kh\,dx$, $C_{n,p}>0$, if $\int_K|h|<\infty$; and
$\int f(x)\log|x\cdot\theta|dx=\frac1{|K|}\int_K\log|x\cdot\theta|dx+C_n$, since $|K|=|B|$.

*The integral over a ray.* We claim that for almost every $\theta$ the function $a_\theta$ satisfies the hypothesis of (3), and that with constants $C_p>0$, $C_0$ that depend only on $n,p$
$$\begin{aligned}-1<p<0:&\quad\int_0^\infty r^{k-1}a_\theta\,dr=C_p\int_K|x\cdot\theta|^pdx,\\0<p<2:&\quad\int_0^\infty r^{k-1}(1-a_\theta)\,dr=C_p\int_K|x\cdot\theta|^pdx,\\p=0:&\quad\int_0^\infty(a_\theta-G)\frac{dr}r=C_0-\frac1{|K|}\int_K\log|x\cdot\theta|dx .\end{aligned}\tag{4}$$
Near $r=0$ the integrals in (3) converge absolutely, because $k>0$ or $a_\theta-G=O(r^2)$ and $k>-2$. At infinity: for $k<0$ because $a_\theta$ is bounded; for $0\le k<n/2$ and a.e. $\theta$ by the Cauchy-Schwarz inequality, as in Lemma B of [A]. The case $0<p<2$ of (4) is Tonelli's theorem with $\int_0^\infty r^{-p-1}(1-\cos2\pi rs)dr=C|s|^p$. For $-1<p<0$ we have
for $\varepsilon>0$ by Fubini's theorem $\int_0^\infty e^{-\varepsilon r}r^{k-1}a_\theta dr=\int f(x)\Gamma(k)\mathrm{Re}(\varepsilon+2\pi ix\cdot\theta)^{-k}dx$; here $|\mathrm{Re}(\varepsilon+2\pi is)^{-k}|\le(2\pi|s|)^{-k}$ and the limit for $\varepsilon\to0$ is $\cos(\frac{\pi k}2)(2\pi|s|)^{-k}$, $s\ne0$; $\int f(x)|x\cdot\theta|^{-k}dx<\infty$; use dominated convergence on both sides. For
$p=0$ let $\psi_\varepsilon(s)=\int_0^\infty e^{-\varepsilon r}(\cos2\pi rs-e^{-\pi r^2})\frac{dr}r$. Since $\int_0^\infty e^{-\varepsilon r}(\cos2\pi rs-1)\frac{dr}r=-\frac12\log(1+4\pi^2s^2/\varepsilon^2)$ and $\int_0^\infty e^{-\varepsilon r}(1-e^{-\pi r^2})\frac{dr}r=\log\frac1\varepsilon+C+o(1)$, we have $\psi_\varepsilon(s)=-\frac12\log(\varepsilon^2+4\pi^2s^2)+C+o(1)$ with $o(1)$
independent of $s$. For $\varepsilon\le1$ this is bounded by $|\log2\pi|s||+\log(1+2\pi|s|)+C$, which is integrable for $s=x\cdot\theta$ with the weight $f$. So $\int_0^\infty e^{-\varepsilon r}(a_\theta-G)\frac{dr}r=\int f(x)\psi_\varepsilon(x\cdot\theta)dx\to C-\int f(x)\log(2\pi|x\cdot\theta|)dx$. This proves (4).

*Conclusion.* Let $\lambda=\lambda(\theta)>0$ and $a_{\theta,\lambda}(r)=a_\theta(\lambda r)$; this function satisfies the hypothesis of (3) too, because $\int_0^\infty r^{k-1}|G(\lambda r)-G(r)|dr<\infty$. We choose $\lambda$ such that $\int_0^\infty r^{k-1}(a_{\theta,\lambda}-G)dr=0$. For $p\neq0$ this is possible, and
$\lambda(\theta)^k=\int_Kh_\theta/\int_Bh_\theta$ with $h_\theta(x)=|x\cdot\theta|^p$, by (4) for $K$ and for $B$ (for which $a_\theta=G$) and homogeneity; that is, $\lambda(\theta)=\rho_{\Gamma_pK}(\theta)/\rho_{\Gamma_pB}$, where $\rho_{\Gamma_pB}$ is a constant. For $p=0$ we have $\int_0^\infty(a_{\theta,\lambda}-G)\frac{dr}r=\int_0^\infty(a_\theta-G)\frac{dr}r-\log\lambda$, so $\lambda(\theta)=\rho_{\Gamma_0K}(\theta)/\rho_{\Gamma_0B}$ again.
By (3), $J[a_\theta]=\lambda^nJ[a_{\theta,\lambda}]\ge\lambda(\theta)^nJ[G]$. The estimates of the right side of (5) in 4.4 of [A] do not depend on $k$. So
$$J[G]\int_S\lambda(\theta)^nd\theta\le\int_SJ[a_\theta]d\theta\le\omega J[G],\qquad\text{i.e. }|\Gamma_pK|\le|\Gamma_pB| .$$

*Equality.* Then for a.e. $\theta$ equality holds in (3) for $a_{\theta,\lambda}$, so $g(r\theta)=e^{-\pi r^2/\lambda(\theta)^2}$ for all $r$. By Step 3 of the proof of Lemma 2 ($f$ has a Gaussian bound, $g(0)=1$, $g\in L^2$) $g$ and $f$ are Gaussian, and $K$ is a centred ellipsoid. Conversely, $|K||\Gamma_pK|$ is invariant under $K\mapsto TK$, $T\in GL(n)$, because $\Gamma_p(TK)=(T^*)^{-1}\Gamma_pK$. $\square$

### 3.6 Proof of Corollary 4

Let $\alpha=n-p\in[\frac n2,n)$. For a nonnegative $\chi\in L^1\cap L^\infty$, $\chi\neq0$, let $g_\chi(x)=\int\chi(y)\chi(y+x)dy$ and $F_\chi(x)=\int_0^\infty t^{\alpha-1}g_\chi(tx)dt$. $g_\chi$ is even, continuous, bounded and integrable, $g_\chi(0)>0$, so $F_\chi$ is even, homogeneous of degree $-\alpha=-n+p$, positive, and finite for a.e. $x$.

*(i)* *If $F_\chi\in L^{n/\alpha}(S)$, then $\widehat{F_\chi}(\xi)=\int_0^\infty r^{p-1}|\hat\chi(r\xi)|^2dr$ a.e., and $\|\widehat{F_\chi}\|_{L^{n/p}(S)}\le A_{n,p}\|F_\chi\|_{L^{n/\alpha}(S)}$, with equality if $\chi$ is radial.* We have $\widehat{g_\chi}=|\hat\chi|^2$, bounded and integrable. So $\int_0^\infty r^{p-1}|\hat\chi(r\theta)|^2dr$ is integrable over $S$ ($r^{p-1}$ is integrable near $0$, and
$r^{p-1}\le r^{n-1}$ for $r\ge1$), and the formula follows as in the proof of Lemma B of [A]. For $p<\frac n2$ the inequality is Theorem 1 of [A] with $k=p$. For $p=\frac n2$ it is the equality $\|\hat F\|_{L^2(S)}=\|F\|_{L^2(S)}$ for homogeneous functions of degree $-\frac n2$ (Gressman and Stein, Theorem 2), and $A_{n,n/2}=1$. If $\chi$ is radial, then $F_\chi$ is a multiple of $|x|^{-n+p}$.

*(a)* Let $\chi=1_E$. We show $\|F_\chi\|_{L^{n/\alpha}(S)}\le\|F_{1_{E^*}}\|_{L^{n/\alpha}(S)}$, with equality only for ellipsoids (Haddad and Ludwig for convex bodies; same proof). Let $\rho=F_\chi^{1/\alpha}$ on $S$, $\rho_R=\min\{\rho,R\}$, $L_R$ the star-shaped set with the radial function $\rho_R$, $\|x\|_{L_R}=|x|/\rho_R(x/|x|)$. Then
$$n|L_R|\le\int_S\rho_R^{n-\alpha}\rho^\alpha d\theta=\int_{\mathbb R^n}g_\chi(x)\|x\|_{L_R}^{-(n-\alpha)}dx\le\Bigl(\frac{|L_R|}{|B|}\Bigr)^{\frac{n-\alpha}n}\int g_{1_{E^*}}(x)|x|^{-(n-\alpha)}dx$$
by Riesz's inequality; for all superlevel sets of $\|x\|_{L_R}^{-(n-\alpha)}$ are dilates of $L_R$, and its symmetric decreasing rearrangement is $(|L_R|/|B|)^{(n-\alpha)/n}|x|^{-(n-\alpha)}$. So $|L_R|^{\alpha/n}\le C(n,p,|E|)$, with equality for $E^*$, where $L_R$ is a ball if $R$ is large. For $R\to\infty$ we get the claim. If equality holds, then $|L_\infty|<\infty$, the computation is valid for $R=\infty$, and
Riesz's inequality is an equality for $E$, $E$ and almost every dilate of $L_\infty$. We choose a dilate of volume less than $2^n|E|$. Burchard's theorem says that $E$ is an ellipsoid up to a null set. With (i), $\|\widehat{F_\chi}\|_{L^{n/p}}\le A_{n,p}\|F_\chi\|_{L^{n/\alpha}}\le A_{n,p}\|F_{1_{E^*}}\|_{L^{n/\alpha}}=\|\widehat{F_{1_{E^*}}}\|_{L^{n/p}}$, which is (a). Conversely, let $E=TE^*+x_0$, $|\det T|=1$.
Then $|\widehat{1_E}(\xi)|=|\widehat{1_{E^*}}(T^*\xi)|$, and $\int_Sh(T^*\theta)d\theta=\int_Sh\,d\theta$ for $h$ homogeneous of degree $-n$.

*(b)* The affine Hardy-Littlewood-Sobolev inequality of Haddad and Ludwig (arXiv:2212.12194, Theorem 1, with $n-p$ for their $\alpha$) says $\|F_\chi\|_{L^{n/\alpha}(S)}\le C\|\chi\|_{L^s}^2$ for all nonnegative $\chi\in L^s$, with equality, for $\chi\ne0$, precisely for $\chi=a\chi_0\circ\phi$. With (i) this gives (b) for $\chi\in L^1\cap L^\infty$. For general $\chi\in L^s$ let $\chi_j=\min\{\chi,j\}1_{jB}$. Then
$F_{\chi_j}\uparrow F_\chi\in L^{n/\alpha}(S)$, so $F_{\chi_j}\to F_\chi$ in $L^{n/\alpha}(S)$ and $\widehat{F_{\chi_j}}\to\widehat{F_\chi}$ in $L^{n/p}(S)$; and $\widehat{\chi_j}\to\hat\chi$ in $L^{2n/p}(\mathbb R^n)$. Pass to a subsequence for which both sequences converge a.e. By Fatou's lemma $\int_0^\infty r^{p-1}|\hat\chi(r\theta)|^2dr\le\widehat{F_\chi}(\theta)$ for a.e. $\theta$, and
$\|\widehat{F_\chi}\|_{L^{n/p}}\le A_{n,p}\|F_\chi\|_{L^{n/\alpha}}\le C'\|\chi\|_{L^s}^2$. So (b) holds, and equality in (b) implies equality in the inequality of Haddad and Ludwig. Conversely $\chi_0\in L^1\cap L^\infty$ is radial, so for $\chi_0$ all steps are equalities; both sides of (b) are multiplied by $|\det T|^{-2+p/n}$ if $\chi$ is replaced by $\chi(T\cdot+x_0)$. $\square$

### 3.7 Proof of Corollary 5

Let $n=d+1$ and write $x=(x_1,x')\in\mathbb R\times\mathbb R^d$. If $h\ge0$ is homogeneous of degree $-n$ on $\mathbb R^n$, then
$$\int_Sh\,d\theta=\int_{\mathbb R^d}\bigl(h(1,y)+h(-1,-y)\bigr)dy=\int_{S^{d-1}}\int_{\mathbb R}h(s,\omega)\,ds\,d\omega .\tag{5}$$
Let $F(x)=|x_1|^{-n+k}g(x'/x_1)$ for $x_1\neq0$. $F$ is even, homogeneous of degree $-n+k$, and by (5) $\int_S|F|^Pd\theta=2\int|g|^Pdy$; here $P=\frac n{n-k}$. Let $g$ be a Schwartz function. For a Schwartz function $\varphi$ on $\mathbb R^n$, with $x'=x_1y$,
$$\int F\hat\varphi\,dx=\int_{\mathbb R}|x_1|^{k-1}\int g(y)\hat\varphi(x_1,x_1y)dy\,dx_1=\int\varphi(\xi)\int_{\mathbb R}|x_1|^{k-1}e^{-2\pi ix_1\xi_1}\hat g(x_1\xi')\,dx_1\,d\xi ;$$
the double integral converges absolutely, because $\int|x_1|^{k-1}|\hat g(x_1\xi')|dx_1\le C|\xi'|^{-k}$ and $k<\frac{d+1}2\le d$. So $\hat F(s,\omega)=\int|\tau|^{k-1}\hat g(\tau\omega)e^{-2\pi i\tau s}d\tau=(2\pi)^{1-k}R_kg(\omega,-s)$, and by (5) $\int_S|\hat F|^Qd\theta=(2\pi)^{(1-k)Q}\int_{S^{d-1}}\int_{\mathbb R}|R_kg|^Qdsd\omega$. Now Theorem 1 of [A] for $F$ is the claim. The map
$g\mapsto F$ is, up to the factor $2^{1/P}$, an isometry of $L^P(\mathbb R^d)$ onto the even functions in $L^P(S)$. So $R_k$ extends, and the equality cases are those of Theorem 1 of [A]; they are even functions. $\square$

## 4. Literature and credit

* Proposition 1, Lemma 2: we found no source. That equality in the sharp Hausdorff-Young inequality forces a Gaussian is Lieb's theorem; here less is needed, because $f$ is Gaussian on every ray from the start.
* Theorem 2: near the ellipsoids this is Theorem 4(a) of `paper/busemann-k-intersection-local`; for $k=1$ and all bodies it follows from Drouot, J. Funct. Anal. 268 (2015), Theorem 2 (see that paper). For real $k$ near $n/m$, $m$ even, and all bodies: sheet, item (9). The tightness argument in Step 1 is the one for almost equality in Riesz's inequality in the project's target
  `busemann-k-intersection-2` (determinants of points of a star-shaped set), applied to positive definite functions; here no rearrangement inequality is needed. The rest as far as we can tell new.
* Theorem 3: $p\ge1$: Lutwak and Zhang, J. Differential Geom. 47 (1997), Theorem B, with the equality cases. $0\le p<1$, and $-1<p<0$ with $n/|p|\in\mathbb N$: Adamczak, Paouris, Pivovarov and Simanjuntak, arXiv:2211.16263, Theorems 2.2 and 2.3 (inequality; equality cases only for $p\ge1$, as quoted in arXiv:2601.20117v3, theorem on the $L^p$ Blaschke-Santal\'o inequality). For $-1<p<0$ and
  $n$ a power of $2$, symmetric bodies: paper `busemann-k-intersection`, Remark 7.3 ($n=2$: Lieb 1983). New as far as we can tell: the inequality for the other $-1<p<0$, the equality cases for $p<1$, and one proof for all $-1<p<2$. By the argument of Langharst, Manui and Zvavitch their inequality for the polar mean zonoids $Z_p^\circ K$ then holds for all $p>-1$; they say so.
* Corollary 4: (a) was known for convex bodies, $p\le1$ and integer $n/p$ (Langharst, Manui, Zvavitch, Theorem 15; they do not know whether it can hold for any $p>1$), and for all sets of finite measure and integer $n/p\ge2$ (paper `busemann-k-intersection`, Corollary 7.2). (b) was known for integer $n/p\ge2$ (there, Proposition 5(c)), and it is shown there (Proposition 5(b)) that (b) for $p<n/2$ follows
  from the inequality of Theorem 1 for positive functions. Step (a) for $F_\chi$ and the inequality used in (b) are due to Haddad and Ludwig.
* Corollary 5: for $k=1$ this is the sharp endpoint inequality for the Radon transform $L^{(d+1)/d}\to L^{d+1}$; extremizers: Christ (arXiv:1106.0719); boundedness: Oberlin and Stein (1982). For $d=1$ it is the sharp Hardy-Littlewood-Sobolev inequality of Lieb on $\mathbb R$ with dual exponents. The connection with $k$-intersection bodies by a central projection is noted in Remark 7.5 of the local paper. For other $k$ we found no
  source; the literature on this corollary was not searched systematically.

## 5. Steps that an auditor should attack

1. Lemma 2, Step 1: that $\zeta$ and $u$ are constant and $P,N^2$ continuous; Step 3: a homogeneous function of degree $2$ that is a Taylor polynomial.
2. Proposition S, Step 0: the exact form of (5) of [A] with the deficit; $\|g-G\|_4\to0$ and equal $L^2$ norms give $L^2$ convergence.
3. Step 1: subadditivity of $\sigma$; signs of $g$ do not matter because of (2); the measure bounds.
4. Step 3: that star-shapedness and $n\ge2$ exclude mass at infinity.
5. Theorem 3: finiteness of $J[G]$ for $-2<k\le0$; formula (4) for $p=0$; the symmetrization for $p<0$ and $p=0$.
6. Theorem 2 uses Theorem 4(a) of the local paper for real $k$.

## 6. Remarks for the sheet

Item (2) of the sheet (several bodies): if all $k_i\le n/2$, it follows from Corollary 2 of [A] (and Parseval's formula for $k_i=n/2$) and H\"older's inequality with the exponents $n/k_i$; it contains more only if one of the $k_i$ is larger than $n/2$. Item (5) and the remainder in item (9) are contained in Theorem 2 above, whose proof uses item (5). Item (10) and the results on iterates near ellipsoids are independent.

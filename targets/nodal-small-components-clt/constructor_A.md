Curated by Paata Ivanisvili

# The number of small nodal components of random spherical harmonics: exact variance asymptotics with a logarithm, and a central limit theorem (N088, local part)

Constructor A. Started Tuesday 22 December 2026, 00:35 PT.

**Status: PROVED (audit and blind reconstruction pending), for a local version of the question.** For every fixed $\rho$ the number $N_\rho(f_n)$ of nodal components of diameter at most $\rho/n$ equals its mean plus $b_\rho\int H_4(f_n)$ plus an error of order $n$ in $L^2$. Hence $\operatorname{Var}N_\rho(f_n)=576\,b_\rho^2\,n^2\log n+O(n^2)$, and $N_\rho(f_n)$ is asymptotically Gaussian if $b_\rho\ne0$. The number $b_\rho$ is explicit: it is the coefficient of $T^4$ in the mean number of small components after a plane wave of amplitude $T$ has been added to the random plane wave.
**Not claimed:** anything about the number $N(f_n)$ of *all* components; that $b_\rho\neq0$ (numerically $b_\rho<0$ for all $\rho$ that were tried, see 9.1). So the asymptotic order $n^2\log n$ is proved only under the condition $b_\rho\ne0$.

---

## 1. Claims

*Notation.* $f_n$ is the centred Gaussian random function on the unit sphere $\mathbb S^2$ with covariance $P_n(\cos\angle(x,y))$ (random spherical harmonic of degree $n$). $N_\rho(f_n)$ is the number of connected components $\gamma$ of $\{f_n=0\}$ with $\operatorname{diam}\gamma\le\rho/n$ (geodesic distance). $H_4(t)=t^4-6t^2+3$ and
$$h_n=n(n+1)\int_{\mathbb S^2}H_4(f_n)\,d\sigma ,\qquad\sigma(\mathbb S^2)=4\pi .$$
$g$ is the random plane wave, the centred Gaussian random function on $\mathbb R^2$ with covariance $J_0(|x-y|)$. For $T\in\mathbb R$ let $\nu_\rho(T)$ be the mean number per unit area of the connected components of diameter at most $\rho$ of the zero set of
$$g(y)+T\cos(y_1+\varphi),$$
where $\varphi$ is uniformly distributed on $[0,2\pi]$ and independent of $g$ (this random field is stationary). $j=2.404\ldots$ is the first positive zero of $J_0$.

> **Theorem 1.** Let $\rho>2j$.
> (a) The limit $b_\rho=\frac83\lim_{T\to0}T^{-4}\big(\nu_\rho(T)-\nu_\rho(0)\big)$ exists and is finite.
> (b) There is $C=C(\rho)$ such that for all $n\ge2$
> $$N_\rho(f_n)=\mathbb E N_\rho(f_n)+b_\rho h_n+R_n,\qquad\mathbb E R_n^2\le C n^2 .$$
> (c) $\big|\operatorname{Var}N_\rho(f_n)-576\,b_\rho^2\,n^2\log n\big|\le Cn^2$ for all $n\ge2$.
> (d) If $b_\rho\neq0$, then the normalized variable $\big(N_\rho(f_n)-\mathbb EN_\rho(f_n)\big)/\sqrt{\operatorname{Var}N_\rho(f_n)}$ converges in law to the standard normal law; its Wasserstein distance to the normal law is at most $C/\sqrt{\log n}$. Moreover its correlation with $h_n$ tends to $\operatorname{sgn}b_\rho$.

(For $\rho<2j$ and large $n$ there are no components of diameter $\le\rho/n$, by the Faber–Krahn and the isodiametric inequalities.)

The theorem is a special case of a statement on general local functionals, Proposition 5.1.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: modes at a point, recurrences and asymptotics for their correlations at two points | [proved] |
| Section 4: the local functional and its stability | [proved] |
| Proposition 5.1: variance and fourth chaos of a rotation invariant local functional | [proved] |
| Section 6: $b_\rho$ and plane waves | [proved] |
| Section 7: central limit theorem for $h_n$ | [proved]; known (Marinucci–Wigman 2014), short proof included |
| Theorem 1 | [proved] |
| $b_\rho<0$ | [numerical], 9.1 |
| Remark 9.2: what happens if $b_\rho=0$ | [heuristic], not claimed |

*Idea.* $N_\rho$ is the integral over the sphere of a bounded local functional $\psi_x$ of the field near $x$. Expand the field at $x$ in Fourier–Bessel type modes $a_k(x)$, $|k|\le n$. The conditional expectation of $\psi_x$ given the modes $|k|\le K$ is, in the chaos of order $q$, correlated at distance $D$ by at most $(CK/\sqrt D)^q$, because the correlations of the modes at two points are $O(D^{-1/2})$. The dependence of $\psi_x$ on the modes $|k|>K$ is exponentially small in $K$. So one can sum over $K=1,2,4,\dots$, and the constants do not see any logarithm. For $q\ge6$ the correlations are integrable, which gives $O(n^2)$; $q=2$ and odd $q$ do not contribute, by invariance; for $q=4$ the correlation is $9b_\rho^2|\omega|^4$ with $|\omega|^2\approx2/(\pi D)$, plus oscillating terms, plus $O(D^{-3})$. This gives $n^2\log n$ with an explicit constant, and it also shows that $N_\rho-b_\rho h_n$ has no logarithm.

---

## 3. Modes at a point

*Conventions.* For $2\le n<\infty$ let $\nu=\nu_n=\sqrt{n(n+1)}$, $X=X_n=\{x\in\mathbb R^3:|x|=\nu\}$ with the geodesic distance $d$ and the area measure $dx$, $|X|=4\pi\nu^2$. Let $f(x)=f_n(x/\nu)$; its covariance is $K(x,y)=P_n(\cos\theta)$, $\theta=d(x,y)/\nu$, and $\Delta f=-f$. For $n=\infty$ let $X=\mathbb R^2$, $f=g$, $K(x,y)=J_0(|x-y|)$. Then $h_n=\int_XH_4(f(x))\,dx$, and $N_\rho(f_n)$ is the number of components of $\{f=0\}$ of diameter $\le\rho_n:=\rho\nu_n/n$; $\rho_\infty=\rho$. Let
$$D(x,y)=\nu\sin(d(x,y)/\nu)\quad(n<\infty),\qquad D(x,y)=|x-y|\quad(n=\infty).$$
$\mathcal H_n$ is the Hilbert space with the reproducing kernel $K$, complexified, with the inner product $\langle\cdot,\cdot\rangle$ linear in the first variable; for $n<\infty$ it is the space of spherical harmonics of degree $n$ (on $X$), of dimension $2n+1$, and $f$ is a standard Gaussian vector in its real part: $\mathbb E\langle f,u\rangle\overline{\langle f,v\rangle}=\langle v,u\rangle$. $C,c$ are absolute positive constants, $C_\rho$ etc. depend on the indicated quantities.

*Modes.* Fix $x\in X$ and a unit tangent vector $e$ at $x$. Let $(r,\varphi)$ be geodesic polar coordinates at $x$, $\varphi$ measured from $e$. For $n<\infty$ and $0\le k\le n$ let
$$\lambda_k(r)=\Big(\frac{(n-k)!}{(n+k)!}\Big)^{1/2}(\sin\theta)^kP_n^{(k)}(\cos\theta),\quad\theta=r/\nu;\qquad\lambda_{-k}=(-1)^k\lambda_k ;$$
for $n=\infty$ let $\lambda_k=J_k$, $k\in\mathbb Z$. Put $E_k=E_k^{x,e}=\lambda_k(r)e^{ik\varphi}$, $|k|\le n$. By the addition theorems (Legendre; Gegenbauer–Graf) $K(y,y')=\sum_kE_k(y)\overline{E_k(y')}$, so $(E_k)$ is an orthonormal basis of $\mathcal H_n$. Hence
$$f=\sum_{|k|\le n}a_kE_k,\qquad a_k=a_k(x,e)=\langle f,E_k\rangle,\qquad\mathbb Ea_k\overline{a_l}=\delta_{kl},\qquad a_{-k}=(-1)^k\overline{a_k}. \tag{3.1}$$
For $K\ge0$ let $\mathcal G_K^x$ be the $\sigma$-field generated by $a_k(x,e)$, $|k|\le K$ (it does not depend on $e$).

**Lemma 3.1.** $|\lambda_k(r)|\le\min\big(1,\frac{(r/2)^{|k|}}{|k|!}\big)$.

*Proof.* $\sum_k|E_k(y)|^2=K(y,y)=1$. For $k\ge0$, $|P_n^{(k)}(t)|\le P_n^{(k)}(1)=\frac{(n+k)!}{2^kk!(n-k)!}$ on $[-1,1]$ and $\frac{(n+k)!}{(n-k)!}=\prod_{l=1}^k(\nu^2-l(l-1))\le\nu^{2k}$; so $|\lambda_k|\le\frac{(\nu\sin\theta)^k}{2^kk!}$. For $J_k$ the bound is standard. $\square$

*Two points.* Let $x,y\in X$, $y\neq\pm x$, $\theta=d(x,y)/\nu\in(0,\pi)$ (for $n=\infty$: $x\ne y$), let $e$ be the direction at $x$ of the geodesic from $x$ to $y$ and $e'$ its parallel transport to $y$. Put
$$t_{kl}=\mathbb E\,a_k(x,e)\overline{a_l(y,e')}=\langle E_l^{y,e'},E_k^{x,e}\rangle ,\qquad\lambda_i=\lambda_i(d(x,y)),\qquad\omega=\lambda_0-i\lambda_1,\qquad\varpi_m=\tfrac12\big(\omega\,i^m+\overline\omega\,i^{-m}\big)\ (m\in\mathbb Z).$$
So $\varpi_0=\lambda_0$, $\varpi_1=\lambda_1$, $\varpi_{m+2}=-\varpi_m$.

**Lemma 3.2.** The numbers $t_{kl}$ are real, and with $\alpha_k=\sqrt{(n+k)(n-k+1)}$, for $|k|,|l|\le n$ and $n<\infty$,
$$\tfrac12(\alpha_{k+1}t_{k+1,l}+\alpha_kt_{k-1,l})=\frac{k\cos\theta-l}{\sin\theta}\,t_{kl},\qquad\tfrac12(\alpha_{l+1}t_{k,l+1}+\alpha_lt_{k,l-1})=\frac{k-l\cos\theta}{\sin\theta}\,t_{kl},\tag{3.2}$$
$$t_{00}=\lambda_0,\quad t_{10}=\lambda_1,\quad t_{01}=-\lambda_1,\quad t_{11}=\lambda_0+\frac{1-\cos\theta}{\nu\sin\theta}\lambda_1 .\tag{3.3}$$
For $n=\infty$, $t_{kl}=J_{k-l}(D)$.

*Proof.* Let $n<\infty$. For $u\in\mathbb R^3$ let $L_u\phi(z)=\nabla\phi(z)\cdot(u\times z)$ be the generator of the rotations about $u$, acting on functions on $X$. It is skew-adjoint on $\mathcal H_n$, linear in $u$, $[L_u,L_v]=-L_{u\times v}$, and $\sum_iL_{u_i}^2=-n(n+1)$ on $\mathcal H_n$ for an orthonormal basis $(u_i)$. Let $\hat x=x/\nu$, $\hat y=y/\nu$ and $e^\perp=\hat x\times e$. Then $L_{\hat x}E_k^x=ikE_k^x$. Put $L_\pm=L_e\pm iL_{e^\perp}$; then $L_+^*=-L_-$ and $\overline{L_+\phi}=L_-\overline\phi$. In the polar coordinates $(\theta,\varphi)$ at $x$, $L_+=ie^{i\varphi}(\partial_\theta+i\cot\theta\,\partial_\varphi)$ (the raising operator of angular momentum, up to the factor $i$). So for $0\le k\le n$, by the definition of $\lambda_k$,
$$L_+E_k=i\,(\partial_\theta\lambda_k-k\cot\theta\,\lambda_k)\,e^{i(k+1)\varphi}=-i\alpha_{k+1}E_{k+1}\qquad(\alpha_{n+1}=0),$$
because $\frac{(n-k)!}{(n+k)!}=\alpha_{k+1}^2\frac{(n-k-1)!}{(n+k+1)!}$. From $L_-=-L_+^*$ we get $L_-E_k=-i\alpha_kE_{k-1}$ for $k\ge1$. Conjugation, $E_{-k}=(-1)^k\overline{E_k}$ and $\alpha_{1-k}=\alpha_k$ give $L_+E_k=-i\alpha_{k+1}E_{k+1}$ for $k<0$, and then $L_-E_k=-i\alpha_kE_{k-1}$ for $k\le0$. Hence for all $|k|\le n$
$$L_eE_k=-\tfrac i2(\alpha_{k+1}E_{k+1}+\alpha_kE_{k-1}).$$
Now $\hat y=\cos\theta\,\hat x+\sin\theta\,e$, so $ilE_l^y=L_{\hat y}E_l^y=\cos\theta L_{\hat x}E_l^y+\sin\theta L_eE_l^y$. Take the inner product with $E_k^x$ and move $L_{\hat x}$, $L_e$ to $E_k^x$ with a minus sign: $il\,t_{kl}=ik\cos\theta\,t_{kl}-\frac i2\sin\theta(\alpha_{k+1}t_{k+1,l}+\alpha_kt_{k-1,l})$. This is the first formula. The second follows in the same way from $\hat x=\cos\theta\,\hat y-\sin\theta\,e'$. The reflection in the plane through $0,x,y$ maps $E_k^x$ to $\overline{E_k^x}$ and $E_l^y$ to $\overline{E_l^y}$, so $t_{kl}$ is real.
(3.3): $E_0^y=K(y,\cdot)$, so $t_{k0}=\overline{E_k^x(y)}=\lambda_k(d(x,y))$; and $t_{01}=E_1^y(x)=\lambda_1e^{i\pi}$. Since $\lambda_1(r)=\frac r2+O(r^3)$, (3.1) gives $a_1(x,e)=(\partial_e-i\partial_{e^\perp})f(x)$. With $\kappa(s)=P_n(\cos(s/\nu))$ one has $\kappa'=-\lambda_1$, $\mathbb E\partial_ef(x)\partial_{e'}f(y)=-\kappa''(d)$, $\mathbb E\partial_{e^\perp}f(x)\partial_{e'^\perp}f(y)=\nu^{-2}P_n'(\cos\theta)=\lambda_1/(\nu\sin\theta)$, and the mixed terms vanish by reflection. So $t_{11}=-\kappa''+\frac{\lambda_1}{\nu\sin\theta}$, and $-\kappa''=\kappa+\frac{\cot\theta}\nu\kappa'$ gives (3.3).
For $n=\infty$: $g(y)=\int e^{iy\cdot\xi(\vartheta)}dW(\vartheta)$, $\xi(\vartheta)=(\cos\vartheta,\sin\vartheta)$, $\mathbb E\,dW(\vartheta)\overline{dW(\vartheta')}=\delta(\vartheta-\vartheta')\frac{d\vartheta}{2\pi}$, so by the Jacobi–Anger formula $a_k(x)=\int e^{ix\cdot\xi(\vartheta)}i^ke^{-ik\vartheta}dW(\vartheta)$, and $t_{kl}=i^{k-l}\int e^{-iD\cos\vartheta}e^{-i(k-l)\vartheta}\frac{d\vartheta}{2\pi}=J_{k-l}(D)$. $\square$

**Lemma 3.3.** There are absolute constants $c_0\in(0,1)$ and $C$ such that for all $n\in[2,\infty]$ and all $x,y$ with $D=D(x,y)\ge1$:
(a) $\omega=\sqrt{\frac2{\pi D}}\,\big(e^{-i\Psi}+O(\frac1D)\big)$ with $\Psi=(n+\frac12)\theta-\frac\pi4$ ($n<\infty$), $\Psi=D-\frac\pi4$ ($n=\infty$).
(b) If $K\ge1$ is an integer with $K^2\le c_0D$, then for $|k|,|l|\le K$
$$|t_{kl}|\le CD^{-1/2},\qquad|t_{kl}-\varpi_{k-l}|\le CK^2D^{-3/2}.$$

*Proof.* (a) For $n<\infty$ this is Theorem 8.21.13 in Szegő's *Orthogonal Polynomials* for $P_n=P_n^{(0,0)}$ and for $P_n'=\frac{n+1}2P_{n-1}^{(1,1)}$ (valid for $\frac cn\le\theta\le\pi-\frac cn$, and $D\ge1$ is such a range): $\lambda_0=(\frac2{\pi n\sin\theta})^{1/2}(\cos\Psi+O(\frac1{n\sin\theta}))$ and $\lambda_1=\nu^{-1}\sin\theta P_n'(\cos\theta)=(\frac2{\pi n\sin\theta})^{1/2}(\sin\Psi+O(\frac1{n\sin\theta}))$; replacing $n\sin\theta$ by $D=\nu\sin\theta$ changes a relative amount $O(1/n)\leq O(1/D)$. For $n=\infty$ these are the asymptotics of $J_0,J_1$.
(b) Let $n<\infty$. If $c_0$ is small, $K\le n/2$, so $\alpha_{k+1}^2=\nu^2-k(k+1)\ge\nu^2/4$ for $|k|<K$, and $|\alpha_k^2-\alpha_{k+1}^2|=2|k|$ gives $|1-\alpha_k/\alpha_{k+1}|\le8K/\nu^2\le8K/D$. Let first $l\in\{0,1\}$ and $M=\max_{|k|\le K}|t_{kl}|$. By (3.2), for $|k|<K$,
$$|t_{k+1,l}+t_{k-1,l}|\le\Big(\frac{8K}D+\frac{2(K+1)}{\alpha_{k+1}\sin\theta}\Big)M\le\frac{16K}DM .$$
Starting from $k=0,1$ and going up and down we get $|t_{kl}-\hat t_{kl}|\le\frac{16K^2}{D}M$ for $|k|\le K$, where $\hat t_{0l}=t_{0l}$, $\hat t_{1l}=t_{1l}$, $\hat t_{k+2,l}=-\hat t_{kl}$. If $16c_0\le\frac12$, then $M\le2\max(|t_{0l}|,|t_{1l}|)$. By (3.3) and (a), $|t_{0l}|,|t_{1l}|\le CD^{-1/2}$ and $|t_{kl}-\varpi_{k-l}|\le\frac2D|\lambda_1|\le CD^{-3/2}$ for $k,l\in\{0,1\}$. So (b) holds for $|k|\le K$, $l\in\{0,1\}$. Now fix $k$, $|k|\le K$, and argue in the same way with the second recurrence in (3.2), starting from $l=0,1$. For $n=\infty$ use $J_{m+1}+J_{m-1}=\frac{2m}DJ_m$. $\square$

**Corollary 3.4.** There is an absolute $C_1$ such that for all $n\in[2,\infty]$, $x,y\in X$, $D=D(x,y)$, $K\ge1$, $q\ge1$ and all $\Phi\in L^2(\mathcal G_K^x)$, $\Phi'\in L^2(\mathcal G_K^y)$ in the Wiener chaos of order $q$,
$$|\mathbb E\,\Phi\overline{\Phi'}|\le\min\big(1,C_1KD^{-1/2}\big)^q\,\|\Phi\|_2\|\Phi'\|_2 .$$

*Proof.* The matrix $\mathcal T=(t_{kl})_{|k|,|l|\le K}$ is a contraction. Its norm $\tau$ is at most its Hilbert–Schmidt norm, which is at most $(2K+1)CD^{-1/2}$ if $K^2\le c_0D$, by Lemma 3.3; if $K^2>c_0D$, then $C_1KD^{-1/2}\ge1$ for $C_1\ge c_0^{-1/2}$. By the singular value decomposition we may choose orthonormal bases $(\xi_i)$, $(\eta_i)$ of the two (real) Gaussian spaces spanned by the modes such that $\mathbb E\xi_i\eta_{i'}=\tau_i\delta_{ii'}$, $0\le\tau_i\le\tau$. In the bases of products of normalized Hermite polynomials of total degree $q$ in $(\xi_i)$ and in $(\eta_i)$, the bilinear form $\mathbb E\Phi\Phi'$ is diagonal with entries $\prod\tau_i^{\beta_i}$, $\sum\beta_i=q$. $\square$

**Lemma 3.5.** For $n<\infty$, $x\in X$ and $K\ge1$: $\int_X\min(1,C_1KD(x,y)^{-1/2})^6\,dy\le CK^4$ and $\int_X\min(1,C_1KD(x,y)^{-1/2})^4\,dy\le CK^4\big(1+\log^+\frac n{K^2}\big)$.

*Proof.* The integrals are twice the integrals over $\{\theta\le\frac\pi2\}$, where $D\ge\frac2\pi d(x,y)$ and the area element is at most $2\pi r\,dr$, $r=d(x,y)\le\frac{\pi\nu}2$. So they are at most $4\pi\int_0^{\pi\nu/2}\min(1,CK^2/r)^{p/2}r\,dr$ with $p=6$ and $p=4$. $\square$

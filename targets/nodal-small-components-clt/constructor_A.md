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

---

## 4. The local functional and its stability

Fix $\rho>2j$ and $n_0(\rho)$ so large that $\rho_n\le\rho+1$ and $\rho+10\le\nu_n/10$ for $n\ge n_0(\rho)$. In this section $n\in[n_0(\rho),\infty]$, and constants may depend on $\rho$. $B(x,r)$ is the open geodesic disc, $B=B(x,\rho+5)$. For a function $u$ near $\overline B$, $\|u\|_{C^2(B)}$ is the sup norm on $B$ of $u$ and its covariant derivatives up to order 2. A *solution* is a real function $u$ on $X$ with $\Delta u=-u$; for $n<\infty$ these are the real elements of $\mathcal H_n$. A *closed nodal curve* of $u$ is a connected component $\gamma$ of $\{u=0\}$ that is a smooth Jordan curve with $\nabla u\ne0$ on $\gamma$. For a solution $u$ let
$$\psi_x(u)=\sum_{\gamma:\ \operatorname{diam}\gamma\le\rho_n}w_\gamma(x),\qquad w_\gamma(x)=\frac{(1-d(x,\gamma))_+}{\int_X(1-d(z,\gamma))_+dz},$$
the sum over all closed nodal curves $\gamma$ of $u$ with $\operatorname{diam}\gamma\le\rho_n$. Only curves $\gamma\subset B(x,\rho_n+1)\subset B(x,\rho+2)$ contribute.

**Lemma 4.1.** (a) For $n<\infty$, almost surely $\int_X\psi_x(f)\,dx=N_\rho(f_n)$. (b) $0\le\psi_x(u)\le C_\rho$ for every solution $u\not\equiv0$. (c) $\psi_{\iota x}(u)=\psi_x(u\circ\iota)$ for every isometry $\iota$ of $X$, and $\psi_x(tu)=\psi_x(u)$ for real $t\neq0$.

*Proof.* (a) Almost surely $0$ is a regular value of $f$; then all components are closed nodal curves, and $\int w_\gamma=1$. (c) is clear. (b) If $p\in\gamma$, then $d(\cdot,\gamma)\le\frac12$ on $B(p,\frac12)$, so $w_\gamma\le C$. It remains to bound the number of closed nodal curves $\gamma\subset B':=B(x,\rho+2)$. The set $X\setminus B'$ is connected and disjoint from $\gamma$; let $\operatorname{int}\gamma\subset B'$ be the component of $X\setminus\gamma$ that does not contain it. Let $\Omega_\gamma$ be the nodal domain in $\operatorname{int}\gamma$ whose boundary contains $\gamma$ (it exists and is unique since $\nabla u\ne0$ on $\gamma$). If $\Omega_\gamma=\Omega_{\gamma'}$ with $\gamma\ne\gamma'$, then $\gamma'\subset\overline{\Omega_\gamma}\setminus\gamma\subset\operatorname{int}\gamma$ and likewise $\gamma\subset\operatorname{int}\gamma'$. But $\gamma'\subset\operatorname{int}\gamma$ implies that the connected set $X\setminus\operatorname{int}\gamma\supset\gamma\cup(X\setminus B')$ does not meet $\gamma'$, so it is disjoint from $\operatorname{int}\gamma'$, a contradiction. So the domains $\Omega_\gamma$ are pairwise disjoint. The first Dirichlet eigenvalue of $\Omega_\gamma$ is $1$; in the coordinates $\exp_x$ the metric on $B'$ is comparable with the Euclidean one with a factor at most $2$, so $|\Omega_\gamma|\ge c$ by the Faber–Krahn inequality. Hence there are at most $C|B'|$ curves. $\square$

(Measurability: on the open set of $(x,u)$ where $0$ is a regular value of $u$, $\psi_x(u)$ is continuous except where a component has diameter exactly $\rho_n$; so $\psi$ is a Borel function on a set of full measure.)

**Lemma 4.2.** (a) For $z\in X$ and an orthonormal frame at $z$, $f(z),\partial_1f(z),\partial_2f(z)$ are independent, centred Gaussian with variances $1,\frac12,\frac12$. (b) Let $a,b\in X$ with $3\le d(a,b)\le\rho+2$, and let $\partial_\perp$ be the derivative orthogonal to the geodesic through $a,b$. The vector $(f(a),f(b),\partial_\perp f(a),\partial_\perp f(b))$ has a density bounded by $C_\rho$ (if $n_0(\rho)$ is large).

*Proof.* (a) $P_n'(1)=\nu^2/2$ gives $K(z,z')=1-\frac{d(z,z')^2}4+O(d^4)$, and $f(z)$ is independent of $\nabla f(z)$ by isotropy. (b) By reflection in the geodesic, $(f(a),f(b))$ and $(\partial_\perp f(a),\partial_\perp f(b))$ are independent. With $s=d(a,b)$ the correlation coefficients of the two pairs are $\kappa(s)=P_n(\cos\frac s\nu)$ and, by the proof of (3.3), $2\nu^{-2}P_n'(\cos\frac s\nu)=\frac{2\lambda_1(s)}{\nu\sin(s/\nu)}$. As $n\to\infty$ they converge to $J_0(s)$ and $2J_1(s)/s$, uniformly on $[3,\rho+2]$ (by (6.2) below, whose proof uses only Section 3, or by the Mehler–Heine formula). For $s>0$ both limits are of modulus $<1$, since $J_0(s)=\int e^{is\cos\vartheta}\frac{d\vartheta}{2\pi}$ and $2J_1(s)/s=\int e^{is\cos\vartheta}2\sin^2\vartheta\frac{d\vartheta}{2\pi}$. $\square$

**Lemma 4.3 (stability).** Let $v$ be a deterministic solution with $\|v\|_{C^2(B)}\le1$, let $F=f+v$, and let $u'$ be another random solution on the same probability space. Then for every $\varepsilon\in(0,1)$
$$\mathbb E|\psi_x(F)-\psi_x(u')|\le C_\rho\Big(\mathbb P\big(\|F-u'\|_{C^2(B)}>\varepsilon\big)+\varepsilon^{1/5}\Big).$$

*Proof.* As $\psi_x$ is bounded, we may assume $\varepsilon\le\varepsilon_0(\rho)$. Let $Q=\varepsilon^{-1/40}$, $\beta=\varepsilon^{1/4}$, $\eta=\varepsilon^{1/2}$, $B''=B(x,\rho+3)$. Consider the events
(1) $\|F\|_{C^2(B)}\le Q$; (2) $|F|+|\nabla F|\ge\beta$ on $B''$; (3) there are no $a,b\in B''$ with $|d(a,b)-\rho_n|\le\eta$, $F(a)=F(b)=0$, $\partial_\perp F(a)=\partial_\perp F(b)=0$; (4) $\|F-u'\|_{C^2(B)}\le\varepsilon$.

*Probabilities.* (1) fails with probability at most $Ce^{-cQ^2}\le C\varepsilon$ (Fernique; the norm $\|f\|_{C^2(B)}$ has a Gaussian tail uniformly in $n$, by Lemma 3.1 and (3.1), see (4.1)). Suppose that (1) holds and (2) fails. Then at a point $z'$ of a fixed net of $B''$ with spacing $\beta/Q$ we have $|F(z')|,|\nabla F(z')|\le3\beta$. By Lemma 4.2(a) the probability is at most $C(Q/\beta)^2\beta^3=C\varepsilon^{1/5}$. Suppose that (1) holds and (3) fails. The set of pairs $(a,b)$ with $|d(a,b)-\rho_n|\le\eta$ has 4-dimensional volume at most $C\eta$ and is covered by $C\eta^{-3}$ balls of radius $\eta$ in $B''\times B''$; at the centre of one of them the four quantities in (3) are at most $CQ\eta$ in modulus (note $\rho_n>4$). By Lemma 4.2(b) the probability is at most $C\eta^{-3}(Q\eta)^4=CQ^4\eta=C\varepsilon^{2/5}$. (Adding the deterministic $v$ does not change bounds for densities.)

*On the event (1)–(4)* let $u_s=F+s(u'-F)$, $0\le s\le1$. If $z\in B''$ and $u_s(z)=0$, then $|F(z)|\le\varepsilon$, so $|\nabla F(z)|\ge\beta-\varepsilon$ and $|\nabla u_s(z)|\ge\beta-2\varepsilon\ge\beta/2$. So the zero sets $\{u_s=0\}\cap B''$ move by the flow of the vector field $-(u'-F)\nabla u_s/|\nabla u_s|^2$, of speed at most $2\varepsilon/\beta=2\varepsilon^{3/4}$. Every closed nodal curve $\gamma\subset B(x,\rho+\frac52)$ of $F$ is carried to a closed nodal curve $\gamma'$ of $u'$ in the $2\varepsilon^{3/4}$-neighbourhood of $\gamma$, and conversely (reverse the flow). The diameters differ by at most $4\varepsilon^{3/4}<\eta$. If $\operatorname{diam}\gamma=d(a,b)$ with $a,b\in\gamma$, then the tangents of $\gamma$ at $a$ and $b$ are orthogonal to the geodesic through $a,b$, so $\partial_\perp F(a)=\partial_\perp F(b)=0$; by (3), $|\operatorname{diam}\gamma-\rho_n|>\eta$ for every closed nodal curve $\gamma\subset B''$ of $F$. So $\gamma\mapsto\gamma'$ is a bijection between the curves in $B(x,\rho+\frac52)$ of diameter $\le\rho_n$ that can contribute to $\psi_x(F)$ and to $\psi_x(u')$, and $|w_\gamma(x)-w_{\gamma'}(x)|\le C\varepsilon^{3/4}$. There are at most $C$ curves, so $|\psi_x(F)-\psi_x(u')|\le C\varepsilon^{3/4}$ on this event. $\square$

*Tails of the mode expansion.* By Lemma 3.1 and interior elliptic estimates for $\Delta u=-u$,
$$\|E_k\|_{C^2(B)}\le\frac{C_\rho^{|k|}}{|k|!}\quad(|k|\le n),\qquad\text{so for }f_{\le K}:=\sum_{|k|\le K}a_kE_k:\quad\mathbb E\|f-f_{\le K}\|_{C^2(B)}\le C_\rho4^{-K}\quad(K\ge0). \tag{4.1}$$

**Corollary 4.4.** $\big\|\psi_x(f)-\mathbb E[\psi_x(f)\,|\,\mathcal G_K^x]\big\|_2\le\epsilon_K:=C_\rho2^{-K/10}$ for all $K\ge0$ and $n\in[n_0(\rho),\infty]$.

*Proof.* The left side is at most $\|\psi_x(f)-\psi_x(f_{\le K})\|_2$, because $\psi_x(f_{\le K})$ is $\mathcal G^x_K$-measurable. (For $n<\infty$, $f_{\le K}\in\mathcal H_n$ is again a solution.) Use Lemma 4.3 with $v=0$, $u'=f_{\le K}$, $\varepsilon=2^{-K}$, Markov's inequality with (4.1), and $|\psi_x|\le C$. $\square$

---

## 5. Rotation invariant local functionals

$J_q$ denotes the projection of $L^2$ (of the probability space generated by $f$) onto the Wiener chaos of order $q$, and $:\cdot:$ the Wick product (for complex linear combinations of Gaussian variables). In this section $n<\infty$.

**Proposition 5.1.** Let $2\le n<\infty$ and let $\psi_x(u)$ be a Borel function of $(x,u)\in X\times\mathcal H_n$ (defined for almost all $u$) such that $\psi_{\iota x}(u)=\psi_x(u\circ\iota)$ for all isometries $\iota$ of $X$, and $\psi_x(-u)=\psi_x(u)$. Let $\epsilon_0\ge\epsilon_1\ge\dots$ be such that $\|\psi_x(f)\|_2\le\epsilon_0$, $\|\psi_x(f)-\mathbb E[\psi_x(f)|\mathcal G_K^x]\|_2\le\epsilon_K$ for $K\ge1$, and
$$S:=\epsilon_0+\sum_{i\ge0}2^{8(i+1)}\epsilon_{2^i}<\infty .$$
Let $N=\int_X\psi_x(f)\,dx$,
$$A_k=\mathbb E\big[\psi_x(f):\!\overline{a_{k_1}}\,\overline{a_{k_2}}\,\overline{a_{k_3}}\,\overline{a_{k_4}}\!:\big]\ (k\in\mathbb Z^4,|k|_\infty\le n),\qquad b=\frac1{4!}\sum_kA_k\,i^{\,k_1+k_2-k_3-k_4}.$$
Then with absolute constants $C$:
(a) $\sum_{q\ge6}\|J_qN\|_2^2\le CS^2n^2$;
(b) $\|J_4N-b\,h_n\|_2^2\le CS^2n^2$, and $\big|\|J_4N\|_2^2-576\,b^2n^2\log n\big|\le CS^2n^2$; $|b|\le CS$;
(c) $J_qN=0$ for odd $q$; if in addition $\psi_x(tu)=\psi_x(u)$ for all real $t\ne0$, then $J_2N=0$.

*Proof.* By the invariance the law of $\psi_x(f)$ and the numbers $A_k$ do not depend on $x$ or on the frame $e$. $J_qN=\int_XJ_q\psi_xdx$.

(c) $J_q\psi_x$ is multiplied by $(-1)^q$ under $f\mapsto-f$. So $J_qN=0$ for odd $q$. $J_2N$ is of the form $\langle Mf,f\rangle-\operatorname{tr}M$ with a symmetric $M$ that commutes with the rotations; $\mathcal H_n$ is irreducible, so $M=\beta I$, and $\beta\,\mathbb E(|f|^2-2n-1)^2=\mathbb E[N(|f|^2-2n-1)]=0$, if $N$ is a function of $f/|f|$, which is independent of $|f|$.

(a) Let $\Delta_0(x)=\mathbb E[\psi_x|\mathcal G_1^x]$ and $\Delta_i(x)=\mathbb E[\psi_x|\mathcal G_{2^i}^x]-\mathbb E[\psi_x|\mathcal G_{2^{i-1}}^x]$ for $i\ge1$. This vanishes if $2^{i-1}\ge n$; $\psi_x=\sum_i\Delta_i(x)$, $\|\Delta_0\|\le\epsilon_0$ and $\|\Delta_i\|_2\le\epsilon_{2^{i-1}}$. Let $J_{\ge6}=\sum_{q\ge6}J_q$. By Corollary 3.4 and the Cauchy–Schwarz inequality, $|\mathbb EJ_{\ge6}\Delta_i(x)J_{\ge6}\Delta_i(y)|\le\min(1,C_12^iD^{-1/2})^6\|\Delta_i\|_2^2$. So by Lemma 3.5
$$\Big\|\int_XJ_{\ge6}\Delta_i(x)dx\Big\|_2^2\le\iint|\mathbb EJ_{\ge6}\Delta_i(x)J_{\ge6}\Delta_i(y)|\,dx\,dy\le C\,|X|\,2^{4i}\|\Delta_i\|_2^2 .$$
Taking square roots and summing over $i$ gives $\|J_{\ge6}N\|_2\le Cn(\epsilon_0+\sum_{i\ge1}4^i\epsilon_{2^{i-1}})\le CSn$.

(b) *Step 1: the coefficients.* Since the $a_k$, $|k|\le n$, are orthonormal in the sense of (3.1), $J_4\psi_x=\frac1{4!}\sum_kA_k:\!a_{k_1}a_{k_2}a_{k_3}a_{k_4}\!:$ and $\|J_4\psi_x\|^2=\frac1{4!}\sum_k|A_k|^2$. The conditional expectation given $\mathcal G_K^x$ keeps the terms with $|k|_\infty\le K$. So $\sum_{2^{i-1}<|k|_\infty\le2^i}|A_k|^2=4!\|J_4\Delta_i\|^2\le24\,\epsilon_{2^{i-1}}^2$ for $i\ge1$, and $\sum_{|k|_\infty\le1}|A_k|^2\le24\epsilon_0^2$. There are at most $(2^{i+1}+1)^4$ terms in each sum, so by Cauchy–Schwarz
$$\sum_k|A_k|(1+|k|_\infty)^6\le C\Big(\epsilon_0+\sum_{i\ge1}2^{2i}2^{6i}\epsilon_{2^{i-1}}\Big)\le CS. \tag{5.1}$$
In particular $|b|\le CS$.

*Step 2: the covariance.* Let $D=D(x,y)\ge1$ and use the frames $e,e'$ of Section 3 at $x$ and $y$. By Wick's formula and the symmetry of $A$,
$$\Gamma(x,y):=\mathbb E\,J_4\psi_x\,J_4\psi_y=\frac1{4!}\sum_{k,l}A_k\overline{A_l}\prod_{s=1}^4t_{k_sl_s} .$$
Let $m=\max(1,|k|_\infty,|l|_\infty)$. If $m^2\le c_0D$, then $|\prod t_{k_sl_s}-\prod\varpi_{k_s-l_s}|\le Cm^2D^{-3}$ by Lemma 3.3(b). If $m^2>c_0D$, then this difference is at most $C\le Cm^6D^{-3}$, since $|t_{kl}|\le1$ and $|\varpi|\le|\omega|\le C$. With (5.1) we may replace $t$ by $\varpi$ with an error at most $CS^2D^{-3}$. Next,
$$\prod_s\varpi_{k_s-l_s}=2^{-4}\sum_{\varsigma\in\{\pm1\}^4}\omega^{p}\,\overline\omega^{\,4-p}\prod_si^{\varsigma_sk_s}\overline{\prod_si^{\varsigma_sl_s}},\qquad p=p(\varsigma)=\#\{s:\varsigma_s=1\}.$$
Let $\beta(\varsigma)=\sum_kA_k\prod_si^{\varsigma_sk_s}$; it depends only on $p(\varsigma)$, and $\beta(\varsigma)=24b$ if $p(\varsigma)=2$. There are six such $\varsigma$, and $\frac1{4!}\cdot\frac6{16}\cdot(24b)^2=9b^2$. Hence, with constants $\beta_1,\beta_2$ that do not depend on $x,y$, $|\beta_1|,|\beta_2|\le CS^2$,
$$\Gamma(x,y)=9b^2|\omega|^4+\operatorname{Re}\big(\beta_1|\omega|^2\omega^2+\beta_2\,\omega^4\big)+O(S^2D^{-3})\qquad(D\ge1). \tag{5.2}$$

*Step 3: integration.* $\|J_4N\|^2=|X|\int_X\Gamma(x,y)dy$. The part $\{D<1\}$ of $X$ has area $\le C$, and $|\Gamma|\le\epsilon_0^2$ there. For $D\ge1$ use $dy=2\pi\nu^2\sin\theta\,d\theta$, $D=\nu\sin\theta$ and Lemma 3.3(a). First $\int_{D\ge1}D^{-3}dy\le2\pi\nu^{-1}\int_{\sin\theta\ge1/\nu}\sin^{-2}\theta\,d\theta\le C$. Next $|\omega|^4=\frac4{\pi^2D^2}(1+O(\frac1D))$ and
$$\int_{D\ge1}\frac{4}{\pi^2D^2}dy=\frac8\pi\int_{\sin\theta\ge1/\nu}\frac{d\theta}{\sin\theta}=\frac{16}\pi\log n+O(1).$$
Finally $|\omega|^2\omega^2=\frac4{\pi^2D^2}(e^{-2i\Psi}+O(\frac1D))$, $\omega^4=\frac4{\pi^2D^2}(e^{-4i\Psi}+O(\frac1D))$ with $\Psi'(\theta)=n+\frac12$, and one integration by parts gives $\big|\int_{\sin\theta\ge1/\nu}\frac{e^{-2i\Psi}}{\sin\theta}d\theta\big|\le\frac1{2n+1}\big(2\nu+\int_{\sin\theta\ge1/\nu}\frac{|\cos\theta|}{\sin^2\theta}d\theta\big)\le C$, and the same for $e^{-4i\Psi}$. Altogether
$$\|J_4N\|^2=4\pi\nu^2\Big(9b^2\cdot\frac{16}\pi\log n+O(S^2)\Big)=576\,b^2n^2\log n+O(S^2n^2).$$

*Step 4.* Let $\psi^\circ_x=\psi_x-bH_4(f(x))$. As $f(x)=a_0(x)$, $H_4(f(x))=\,:\!a_0^4\!:$ is $\mathcal G_0^x$-measurable, belongs to the chaos of order 4, and has the coefficients $A_k=4!$ for $k=0$ and $0$ otherwise. So $\psi^\circ$ satisfies the hypotheses with $\epsilon_K$ unchanged for $K\ge1$ and $\epsilon_0^\circ\le\epsilon_0+5|b|\le CS$, and its number $b$ is $b^\circ=b-b=0$. By Step 3, $\|J_4N-bh_n\|^2=\|J_4\int\psi^\circ\|^2\le CS^2n^2$. $\square$

---

## 6. The number $b_\rho$ and plane waves

For $n\in[n_0(\rho),\infty]$ let $\psi$ be the functional of Section 4, and let $A_k^{(n)}$ $(k\in\mathbb Z^4)$ and $b^{(n)}$ be defined as in Proposition 5.1 (for $n=\infty$ with $f=g$, $x=0$). For $k\in\mathbb Z^4$ with $|k|_\infty=M\ge1$ the Wick product in $A_k$ is orthogonal to $L^2(\mathcal G_{M-1}^x)$, so by Corollary 4.4
$$|A^{(n)}_k|\le5\,\epsilon_{|k|_\infty-1}\le C_\rho2^{-|k|_\infty/10}\qquad(n_0(\rho)\le n\le\infty); \tag{6.1}$$
the series for $b^{(\infty)}$ converges absolutely. The same bound holds for $\sigma^{(n)}_k:=\mathbb E[\psi_x(f)(|a_k|^2-1)]$, $k\in\mathbb Z$. By rotation about $x$, $A_k=0$ unless $k_1+\dots+k_4=0$; with $a_{-k}=(-1)^k\overline{a_k}$ this shows that $b^{(n)}$ is real.

**Lemma 6.1.** $\sum_{k\in\mathbb Z}\sigma_k^{(\infty)}=0$, and $|b^{(n)}-b^{(\infty)}|\le C_\rho n^{-1/20}$ for $n_0(\rho)\le n<\infty$.

*Proof.* *Step 1: convergence of the modes.* For $n<\infty$ let $E_k^{(n)}$ be the functions $E_k\circ\exp_x$ on $\mathbb R^2$. We claim
$$\sum_{|k|\le n}\|E_k^{(n)}-E_k^{(\infty)}\|_{C^2(B(0,\rho+6))}\le C_\rho n^{-2}. \tag{6.2}$$
Let $0\le k\le n$, $w=y_1+iy_2$, $z=y_1^2+y_2^2$. From $P_n^{(k)}(\cos\theta)=\frac{(n+k)!}{2^kk!(n-k)!}\,{}_2F_1(k-n,n+k+1;k+1;\sin^2\frac\theta2)$,
$$E_k^{(n)}(y)=c_{n,k}\frac{(w/2)^k}{k!}\,s_n(z)^kF_{n,k}(z),\qquad c_{n,k}=\prod_{l=1}^k\Big(1-\frac{l(l-1)}{\nu^2}\Big)^{1/2},\quad s_n(z)=\frac{\nu\sin(\sqrt z/\nu)}{\sqrt z},$$
$$F_{n,k}(z)=\sum_{m\ge0}\frac{(-1)^m}{m!\,(k+1)_m}\prod_{i=0}^{m-1}\Big(1-\frac{(k+i)(k+i+1)}{\nu^2}\Big)^{+}\Big(\nu\sin\frac{\sqrt z}{2\nu}\Big)^{2m},$$
and $E_k^{(\infty)}=\frac{(w/2)^k}{k!}\sum_m\frac{(-1)^m(z/4)^m}{m!(k+1)_m}$. These formulas extend to complex $y_1,y_2$. For $|y_1|,|y_2|\le\rho+8$ we have $|s_n(z)-1|\le C_\rho\nu^{-2}$, $|(\nu\sin\frac{\sqrt z}{2\nu})^2-\frac z4|\le C_\rho\nu^{-2}$, $0\le1-c_{n,k}\le k^3\nu^{-2}$, and the product over $i$ differs from $1$ by at most $m(k+m)^2\nu^{-2}$. So $|E_k^{(n)}(y)-E_k^{(\infty)}(y)|\le\frac{C_\rho^{k}(1+k)^3}{k!}\nu^{-2}$ there. Cauchy's estimates give the same for derivatives, and (6.2) follows; for $k<0$ use $E_{-k}=(-1)^k\overline{E_k}$.

*Step 2: convergence of $\psi$.* Take the same variables $a_k$ for $g$ and for $f=f^{(n)}$ ($|k|\le n$). By (6.2) and (4.1), $\mathbb E\|f^{(n)}\circ\exp_x-g\|_{C^2(B(0,\rho+5))}\le C_\rho n^{-2}$. We claim that
$$\mathbb E|\psi_x(f^{(n)})-\psi_0(g)|\le C_\rho n^{-1/5}. \tag{6.3}$$
This is proved as Lemma 4.3 with $F=g$, $u'=f^{(n)}\circ\exp_x$, $\varepsilon=1/n$ (that $u'$ is a solution was used there only for the boundedness of $\psi_x(u')$, which holds by Lemma 4.1). The only change is that $\psi_x(f^{(n)})$ is computed with the distances and areas of $X_n$, which in the coordinates $\exp_x$ differ from the Euclidean ones on $B(0,\rho+5)$ by $O(n^{-2})$, and with $\rho_n=\rho\sqrt{1+1/n}$ instead of $\rho$. So the diameters of corresponding curves, compared with $\rho_n$ and $\rho$, differ by at most $4\varepsilon^{3/4}+C_\rho/n<\eta=n^{-1/2}$ for large $n$, and the weights by $C_\rho n^{-3/4}$.

*Step 3.* By (6.3) and boundedness, $|A_k^{(n)}-A_k^{(\infty)}|\le5\|\psi_x(f^{(n)})-\psi_0(g)\|_2\le C_\rho n^{-1/10}$, and the same for $\sigma_k$. With (6.1), $|b^{(n)}-b^{(\infty)}|\le C_\rho\sum_k\min(n^{-1/10},2^{-|k|_\infty/10})\le C_\rho n^{-1/10}(1+\log n)^4$. For $n<\infty$, $\sum_{|k|\le n}\sigma^{(n)}_k=\mathbb E[\psi_x(f)(|f|^2-2n-1)]=0$, since $\psi_x(f)$ is a function of $f/|f|$. Let $n\to\infty$ (dominated convergence by (6.1)). $\square$

**Lemma 6.2.** For $0<|T|\le\frac14$: $\nu_\rho(T)=\nu_\rho(0)+\frac38b^{(\infty)}T^4+O_\rho\big(T^6\log^3\frac1{|T|}\big)$. In particular the limit in Theorem 1(a) exists and $b_\rho=b^{(\infty)}$.

*Proof.* Let $w=w^\varphi$, $w(y)=\cos(y_1+\varphi)$. This is a solution with $\|w\|_{C^2}\le1$. The field $G_T=g+Tw$ (with random $\varphi$) is stationary, and $\int_{\mathbb R^2}w_\gamma(x)dx=1$ for every closed nodal curve; comparing $\int_{\{|x|<R\}}\psi_x(G_T)dx$ with the number of curves in slightly smaller and larger discs and letting $R\to\infty$ we get $\nu_\rho(T)=\mathbb E\psi_0(G_T)$ (almost surely all components of $\{G_T=0\}$ of finite diameter are closed nodal curves, by Bulinskaya's lemma). By the Jacobi–Anger formula $w=\sum_kw_kE_k$ with $w_k=\frac12(e^{i\varphi}i^k+e^{-i\varphi}i^{-k})$, $|w_k|\le1$. Let $m\ge1$ and $w_{\le m}=\sum_{|k|\le m}w_kE_k$. By (4.1), $\|w-w_{\le m}\|_{C^2(B)}\le C_\rho4^{-m}$. Lemma 4.3 for fixed $\varphi$, $v=Tw$, $u'=g+Tw_{\le m}$, $\varepsilon=C_\rho4^{-m}$ gives
$$|\mathbb E\psi_0(g+Tw)-\mathbb E\psi_0(g+Tw_{\le m})|\le C_\rho2^{-m/3}.$$
By the Cameron–Martin formula, $\mathbb E\psi_0(g+Tw_{\le m})=\mathbb E\big[\psi_0(g)\exp(TY-\frac{T^2}2V)\big]$ with $Y=\sum_{|k|\le m}w_k\overline{a_k}$ (real) and $V=\sum_{|k|\le m}|w_k|^2\le2m+1$. The exponential equals $\sum_q\frac{T^q}{q!}:\!Y^q\!:$ in $L^2$, with $\|:\!Y^q\!:\|_2=\sqrt{q!}\,V^{q/2}$. Hence, if $T^2(2m+1)\le\frac12$,
$$\mathbb E\psi_0(g+Tw_{\le m})=\sum_{q\le5}\frac{T^q}{q!}\sum_{|k|_\infty\le m}\mathbb E\big[\psi_0(g):\!\overline{a_{k_1}}\cdots\overline{a_{k_q}}\!:\big]w_{k_1}\cdots w_{k_q}+O_\rho\big((T^2m)^3\big).$$
Average over $\varphi$. In $w_{k_1}\cdots w_{k_q}=2^{-q}\sum_{\varsigma\in\{\pm1\}^q}e^{i\varphi\sum\varsigma_s}i^{\sum\varsigma_sk_s}$ only the terms with $\sum\varsigma_s=0$ remain; so odd $q$ do not contribute. For $q=2$ we get $\frac{T^2}2\cdot\frac12\sum_{|k_1|,|k_2|\le m}\mathbb E[\psi_0:\!\overline{a_{k_1}}\,\overline{a_{k_2}}\!:]\,i^{k_1-k_2}=\frac{T^2}4\sum_{|k|\le m}\sigma_k^{(\infty)}$, because only $k_2=-k_1$ contributes and $\overline{a_k}\,\overline{a_{-k}}\,i^{2k}=|a_k|^2$. By Lemma 6.1 and (6.1) this is $O_\rho(T^22^{-m/10})$. For $q=4$ there are $6$ sign patterns, and by symmetry we get $\frac{T^4}{4!}\cdot\frac6{16}\sum_{|k|_\infty\le m}A_k^{(\infty)}i^{k_1+k_2-k_3-k_4}=\frac38T^4\big(b^{(\infty)}+O_\rho(2^{-m/20})\big)$ by (6.1). Choose $m=\lceil100\log\frac1{|T|}\rceil$ (for $|T|$ small; for the other $T$ the claim is trivial). $\square$

*Remark (spectral form).* Let $\nu_\rho[\mu]$ be the density of the components of diameter $\le\rho$ for the stationary Gaussian field with spectral measure $\mu$, and $\mu_0$ the uniform measure on the unit circle. In the same way $\nu_\rho[(1-\tau)\mu_0+\frac\tau2(\delta_e+\delta_{-e})]=\nu_\rho(0)+3b_\rho\tau^2+o(\tau^2)$. So $576b_\rho^2=16\kappa_\rho^2$, where $\kappa_\rho$ is the second derivative of this density at $\tau=0$. This is the form of the heuristic prediction L2 in `catalog/recheck/sweep2_C2.md`, which is thus a theorem for components of bounded size.

---

## 7. Central limit theorem for $h_n$

**Lemma 7.1.** $\|h_n\|_2^2=576\,n^2\log n+O(n^2)$, and the Wasserstein distance between the law of $h_n/\|h_n\|_2$ and the standard normal law is at most $C/\sqrt{\log n}$, $n\ge2$.

(Known: D. Marinucci, I. Wigman, *On nonlinear functionals of random spherical eigenfunctions*, Comm. Math. Phys. 327 (2014) 849–872, with a better rate. A short proof is included to keep the note self-contained.)

*Proof.* The first claim is Proposition 5.1(b) for $\psi_x=H_4(f(x))$, $b=1$. Let $\mathfrak e_x=K(x,\cdot)\in\mathcal H_n$, a unit vector with $\langle\mathfrak e_x,\mathfrak e_y\rangle=K(x,y)$ and $\langle f,\mathfrak e_x\rangle=f(x)$. Then $h_n=I_4(\mathfrak g)$, $\mathfrak g=\int_X\mathfrak e_x^{\otimes4}dx$, $\|\mathfrak g\|^2=\frac1{24}\|h_n\|_2^2$. By the fourth moment theorem of Nualart and Peccati in the form of Nourdin and Peccati (*Normal Approximations with Malliavin Calculus*, Cambridge 2012, Theorem 5.2.6 and (5.2.6)) the Wasserstein distance is at most $C\max_{r=1,2,3}\|\mathfrak g\otimes_r\mathfrak g\|\,\|\mathfrak g\|^{-2}$, and $\|\mathfrak g\otimes_1\mathfrak g\|=\|\mathfrak g\otimes_3\mathfrak g\|$.
*$r=3$:* $\mathfrak g\otimes_3\mathfrak g=\iint K(x,y)^3\mathfrak e_x\otimes\mathfrak e_y\,dxdy$, considered as an operator on $\mathcal H_n$, commutes with $SO(3)$, so it is a multiple of the identity; its trace is $\iint K^4=\|\mathfrak g\|^2$. Hence $\|\mathfrak g\otimes_3\mathfrak g\|^2=\|\mathfrak g\|^4/(2n+1)$.
*$r=2$:* $\|\mathfrak g\otimes_2\mathfrak g\|^2=\int_{X^4}K(x_1,x_2)^2K(x_2,x_3)^2K(x_3,x_4)^2K(x_4,x_1)^2=\operatorname{tr}\mathcal M^4$ with the integral operator $\mathcal M$ on $L^2(X)$ with kernel $K^2$. It is self-adjoint with norm at most $\sup_x\int K(x,y)^2dy=\frac{4\pi\nu^2}{2n+1}\le Cn$, and $\operatorname{tr}\mathcal M^2=\iint K^4=\|\mathfrak g\|^2$. So $\|\mathfrak g\otimes_2\mathfrak g\|^2\le Cn^2\|\mathfrak g\|^2\le\frac{C}{\log n}\|\mathfrak g\|^4$. $\square$

---

## 8. Proof of Theorem 1

(a) is Lemma 6.2. Let $n\ge n_0(\rho)$. By Lemma 4.1 the functional $\psi$ of Section 4 satisfies the invariance hypotheses of Proposition 5.1, including $\psi_x(tu)=\psi_x(u)$, and by Corollary 4.4 its number $S$ is bounded by $C_\rho$. Also $N:=\int_X\psi_x(f)dx=N_\rho(f_n)$ almost surely. By Proposition 5.1,
$$N_\rho(f_n)-\mathbb EN_\rho(f_n)=J_4N+\sum_{q\ge6}J_qN=b^{(n)}h_n+R_n',\qquad\mathbb E|R_n'|^2\le C_\rho n^2,$$
$$\operatorname{Var}N_\rho(f_n)=\|J_4N\|^2+\sum_{q\ge6}\|J_qN\|^2=576\,(b^{(n)})^2n^2\log n+O_\rho(n^2).$$
By Lemmas 6.1, 6.2 and 7.1, $|b^{(n)}-b_\rho|\,\|h_n\|_2\le C_\rho n^{-1/20}\,n\sqrt{\log n}\le C_\rho n$, and $|(b^{(n)})^2-b_\rho^2|\,n^2\log n\le C_\rho n^2$. This proves (b) and (c) for $n\ge n_0(\rho)$; for smaller $n$ all quantities are bounded, since $N_\rho(f_n)\le n^2$ by Courant's theorem.
(d) Let $b_\rho\ne0$, $\mathsf s=\sqrt{\operatorname{Var}N_\rho(f_n)}$. By (b), $\|(N_\rho-\mathbb EN_\rho)-b_\rho h_n\|_2\le Cn$ and so $|\mathsf s-|b_\rho|\|h_n\|_2|\le Cn$. Since $\|h_n\|_2\ge cn\sqrt{\log n}$, the normalized variable differs from $\operatorname{sgn}(b_\rho)h_n/\|h_n\|_2$ by at most $C/\sqrt{\log n}$ in $L^2$. Now use Lemma 7.1. The correlation with $h_n$ is $\operatorname{sgn}b_\rho+O(1/\sqrt{\log n})$. $\square$

---

## 9. Remarks (not part of the claims)

**9.1. Is $b_\rho\ne0$? [numerical]** Monte Carlo for random spherical harmonics (`code_A/small_components_mc.py`; a component of small diameter is counted as the outer boundary of a nodal domain of the same diameter; 20 grid points per wavelength; outputs `code_A/mc_n20.txt`, `code_A/mc_n40.txt`): regression coefficient of $N_\rho(f_n)$ on $h_n$, with standard error.

| $\rho$ | 5.2 | 5.5 | 6 | 7 | 10 | 16 | 40 | all components |
|---|---|---|---|---|---|---|---|---|
| $n=20$, 4000 samples, $\times10^{-4}$ | $-0.29\pm0.08$ | $-2.6\pm0.4$ | $-8.2\pm0.7$ | $-12.3\pm1.0$ | $-12.3\pm1.0$ | $-11.6\pm1.1$ | $-10.8\pm1.1$ | $-10.3\pm1.1$ |
| $n=40$, 1500 samples, $\times10^{-4}$ | $-0.36\pm0.13$ | $-2.6\pm0.6$ | $-10.4\pm1.3$ | $-16.1\pm1.9$ | $-16.5\pm2.0$ | $-16.1\pm2.0$ | $-15.3\pm2.1$ | $-14.9\pm2.1$ |

At finite $n$ the regression coefficient differs from $b_\rho$ by $O(1/\log n)$, and the values still grow with $n$ in modulus (the heuristic value for all components is about $-3.4\cdot10^{-3}$, from `catalog/recheck/sweep2_C2.md`, L2: $16\kappa^2\approx0.0066=576b^2$). All values are negative. So one should expect $b_\rho<0$ for all $\rho>2j$, that is, variance of order exactly $n^2\log n$. This is not proved here.

**9.2. If $b_\rho=0$ for some $\rho$.** Then $\operatorname{Var}N_\rho(f_n)=O(n^2)$ by Theorem 1(c); the lower bound $cn^2$ of `targets/nodal-variance-lower/constructor_A3.md` (Theorem C there, under review) would give the exact order $n^2$. The limit law would then be different: at the scale $n$ the fourth chaos is dominated by the squares of the quadratic functionals $\int_{\mathbb S^2}(f_n^2-1)Y$ with spherical harmonics $Y$ of *bounded* even degree $\ge2$, which are asymptotically Gaussian, so a limit of the type $\sum\beta_i(Z_i^2-1)+\text{(independent Gaussian)}$ is to be expected. In this heuristic picture a local count cannot have both a variance of exact order $n^2$ and Gaussian fluctuations, unless all $\beta_i$ vanish.

**9.3. All components.** $N(f_n)=\lim_{\rho\to\infty}N_\rho(f_n)$, but the constants above depend on $\rho$: large components are functionals of long range. The theorem shows what one has to expect for $N(f_n)$: variance $576\,b_\infty^2n^2\log n$ with $b_\infty=\lim b_\rho$, if this limit exists and is not $0$, and Gaussian fluctuations. So in the Bogomolny–Schmit prediction the form $\operatorname{Var}N(f_n)\sim bn^2$ should be off by a factor $\log n$, while the Gaussian law should be right. Neither is proved for $N(f_n)$.

**9.4. Other counts.** Proposition 5.1 applies to every bounded (or $L^2$) rotation invariant local statistic that is stable in the sense of Corollary 4.4, for instance to $\sum_\gamma\chi(n\operatorname{diam}\gamma)$ with a bounded Lipschitz function $\chi$ of compact support, to the number of components of bounded diameter with a prescribed number of holes, or to counts restricted by the enclosed area.

## 10. Match with the sheet, literature, novelty

*N088* asks for $\operatorname{Var}N(f_n)\sim bn^2$ and for the asymptotic normality of the number $N(f_n)$ of all nodal components. Theorem 1 answers the analogous questions for the number of components of diameter at most $\rho/n$, for every fixed $\rho$: the variance is $576b_\rho^2n^2\log n+O(n^2)$, and the fluctuations are Gaussian if $b_\rho\ne0$. The original question stays open.

*What is known.* (i) D. Marinucci and I. Wigman (Comm. Math. Phys. 327 (2014) 849–872, arXiv:1209.1841): variance and central limit theorem for $\int H_q(f_n)$, with the order $n^{-2}\log n$ for $q=4$. (ii) The logarithm and the dominance of the fourth chaos for the nodal length (I. Wigman, Comm. Math. Phys. 298 (2010) 787–831; D. Marinucci, M. Rossi, I. Wigman, Ann. Inst. H. Poincaré Probab. Stat. 56 (2020) 374–390) and for the number of critical points (V. Cammarota, I. Wigman, Stochastic Process. Appl. 127 (2017) 3825–3869). (iii) L. Gass, arXiv:2501.07356v3: variance asymptotics and central limit theorems for functionals $\int F(X(v))dv$ of a *finite-dimensional* stationary Gaussian field $X$ (a random wave with finitely many derivatives); no component counts (the full text contains no statement on connected components). (iv) The vanishing of the second chaos for invariant functionals: L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi, arXiv:2512.17076. (v) For component counts: `targets/nodal-variance-lower/constructor_A3.md` (this project, under review), $cn^2\le\operatorname{Var}N_\rho(f_n)\le Cn^2(\log n)^5$; the present note was written after reading it, and Section 4 follows its Sections 3–5 with a different weight. For stationary fields with integrable correlations there are the results of Beliaev, McAuley and Muirhead (Ann. Probab. 52 (2024) 882–922), which do not cover random waves.

*New as far as we can tell:* the exact variance asymptotics and the central limit theorem for a count of nodal components of random spherical harmonics (Theorem 1); the telescoping over the number of modes, which removes the logarithms that come from a truncation at $\log n$ modes; Lemmas 3.2–3.3, the uniform asymptotics for the correlations of modes by the recurrences (3.2). The central limit theorem for $h_n$ and the general picture (fourth chaos, logarithm) are not new. *Searches* (22 December 2026): the full texts of (i) and (iii); the searches recorded in `catalog/recheck/sweep2_C2.md` for N088 (variance and limit theorems for nodal counts, Betti numbers and excursion sets of random waves), 21 December 2026.

## 11. Steps an auditor should attack hardest

1. Lemma 3.2: the recurrences (3.2) and the values (3.3) (checked numerically for $n=9$, error $10^{-13}$), and the induction in Lemma 3.3(b), in particular near the antipode.
2. Proposition 5.1(b), Step 2: the replacement of $t$ by $\varpi$ for *all* $k,l$, with the error $D^{-3}$, and the count $\frac1{4!}\cdot\frac6{16}\cdot24^2=9$.
3. The constant $576$: $4\pi\cdot9\cdot\frac{16}\pi$. For $\psi=H_4(f(x))$ it has to agree with the known $\operatorname{Var}\int_XH_4=24\iint P_n^4$.
4. Lemma 4.3: the probability of event (3) (sharp cut-off of the diameter), and the bijection of the curves.
5. Lemma 6.2: the coefficient $\frac38$, the vanishing of the $T^2$ term, and the interchange of $T\to0$ with $m\to\infty$.
6. The use of $\epsilon_K$ in Corollary 4.4: $f_{\le K}$ must be a spherical harmonic of the same degree (it is, on the sphere).

## 12. Proposed text for the sheet N088

```latex
\begin{quote}
\textbf{Partial result (components of bounded size).} Let $f_n$ be the random spherical harmonic and, for fixed $\rho>2j$
($j$ the first zero of $J_0$), let $N_\rho(f_n)$ be the number of nodal components of diameter at most $\rho/n$. Let
$h_n=n(n+1)\int_{\mathbb S^2}(f_n^4-6f_n^2+3)\,d\sigma$, and let $\nu_\rho(T)$ be the mean number per unit area of the components of
diameter at most $\rho$ of the zero set of $g(y)+T\cos(y_1+\varphi)$, where $g$ is the random plane wave (covariance $J_0$) and
$\varphi$ is an independent uniform phase. Then $b_\rho=\frac83\lim_{T\to0}T^{-4}(\nu_\rho(T)-\nu_\rho(0))$ exists,
\[
N_\rho(f_n)=\mathbb E N_\rho(f_n)+b_\rho h_n+R_n,\quad \mathbb E R_n^2\le C_\rho n^2,\qquad
\operatorname{Var}N_\rho(f_n)=576\,b_\rho^2\,n^2\log n+O_\rho(n^2),
\]
and if $b_\rho\ne0$, then $N_\rho(f_n)$ is asymptotically normal, with Wasserstein distance $O((\log n)^{-1/2})$.
Monte Carlo ($n=20,40$) gives $b_\rho<0$ for all tested $\rho$; $b_\rho\neq0$ is not proved.
\end{quote}
\noindent So for the components of bounded size the variance is of order $n^2\log n$, not $n^2$ (if $b_\rho\ne0$), and the
fluctuations are Gaussian. \emph{Mechanism:} the count is an integral of a bounded local functional; conditioned on the modes
of order at most $K$ at a point, its chaos component of order $q$ has correlations at most $(CK/\sqrt D)^q$ at distance $D/n$,
and the dependence on higher modes is exponentially small. The chaoses of order $\ge6$ give $O(n^2)$, those of order $2$ and of
odd order vanish by invariance, and the fourth one is $b_\rho h_n+O(n)$. \emph{Open:} the number of all components, for which
large components have to be controlled.
```

---

## 13. Errata after the audit (22 December 2026)

*Status now:* Theorem 1 passed the hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`); see `AUDIT.md`. The text above is unchanged. No argument has to be changed; the following points are corrections of wording, numbers and credits.

1. **Theorem 1(d), range of $n$.** Read "for $n\ge n_1(\rho)$". For small $n$ the variance can be $0$: for $n=2$ the nodal set consists of two ovals, so $N_\rho(f_2)=2$ if $\rho\ge2\pi$, and the normalized variable is not defined.
2. **Section 10 (ii), credit.** For the number of critical points the full asymptotic correlation with $\int H_4(f_n)$, and with it the central limit theorem, is known: V. Cammarota, D. Marinucci, *On the correlation of critical points and angular trispectrum for random spherical harmonics*, J. Theoret. Probab. 35 (2022), 2269–2303, arXiv:1907.05810. Together with Marinucci, Rossi and Wigman (2020), who have the $L^2$ equivalence for the nodal length, this is the closest known result to Theorem 1(b), (d).
3. **9.1, numbers.** The regression coefficients at $n=20,40$ are not approximations of $b_\rho$. They are of the form $b_\rho(\log n+c_1)/(\log n+c_2)$ with $c_2=2.67$, and $|b_\rho|$ is about three times larger for $\rho\ge6$. Also, the program adds $0.9$ of a grid step to every diameter, about $0.15$ too much, so the columns $5.2$, $5.5$ belong to $\rho\approx5.05$, $5.35$. Direct simulations in the plane give $b_\rho\approx-3.5\cdot10^{-4}$, $-1.3\cdot10^{-3}$, $-2.9\cdot10^{-3}$, $-4.1\cdot10^{-3}$, $-4.5\cdot10^{-3}$ for $\rho=5.2,5.5,6,7,12$ (audit, Section 5; reconstruction, 10.3). The sign is not affected.
4. **Sections 4 and 6, constants.** The constants $C_\rho$ are bounded for $\rho$ in bounded subsets of $(2j,\infty)$. The assumption $\rho>2j$ is not used in the proof; for $\rho<2j$ the theorem is trivial with $b_\rho=0$.
5. **Lemma 7.1 and Theorem 1(d), rates.** The distance of $h_n/\|h_n\|$ to the normal law is $O(1/\log n)$, also in the Wasserstein distance (reconstruction, 9.1; in total variation Marinucci and Wigman, Proposition 3.4). Moreover $\mathbb E[h_nR_n]=O(n^2)$ (reconstruction, 7.1), so the correlation of $N_\rho(f_n)$ with $h_n$ is $\operatorname{sgn}b_\rho+O(1/\log n)$. The rate $1/\sqrt{\log n}$ in Theorem 1(d) comes from $R_n$ and is not improved.
6. **9.2 and Section 10 (v).** Theorem C of `targets/nodal-variance-lower` is verified now, in the form $cn^2\le\operatorname{Var}N_\rho(f_n)\le Cn^2\log n$. The leading term $576\,b_\rho^2n^2\log n$ was also found independently in `targets/nodal-variance-lower/audit_hostile_C.md`, Section 3 (there $b_4=24b_\rho$).
7. **Section 12.** The proposed text is replaced by the text on the sheet N088.

Curated by Paata Ivanisvili

# Blind statements A (level 1): the upper tail of the number of nodal components at the speed of the volume

Written 22 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them. The new content is in the claims A, B, C; claim D then follows from the verified reductions of Section 4.

## 1. Definitions

$m\ge2$. For a real function $u$, $Z(u)=\{u=0\}$ and $N(u;U)$ is the number of connected components of $Z(u)$ contained in $U$. $\mathbb P^*$ is outer probability.

**The field $F$.** $F$ is a centred stationary Gaussian field on $\mathbb R^m$ with covariance $\int e^{i\xi\cdot(x-y)}\varrho(\xi)d\xi$, $\varrho(-\xi)=\varrho(\xi)$, and $c_\varrho e^{-\alpha|\xi|^2}\le\varrho(\xi)\le C_\varrho e^{-\beta|\xi|^2}$ for a.e. $\xi$, where $0<\beta\le\alpha$, $0<c_\varrho\le C_\varrho$. The Bargmann–Fock field, with covariance $e^{-|x-y|^2/2}$, is a special case. $\ell\in\mathbb R$ is a level.

**The ensembles** on a compact manifold $X$, with a parameter $L\ge1$:
- (K) Kostlan's ensemble: $X=\mathbb S^m$, $f=f_n$ the Gaussian homogeneous polynomial of degree $n=L^2$ in $m+1$ variables with $\mathbb Ef_n(x)f_n(y)=(x\cdot y)^n$.
- (T) $X=\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$, $f=\sum_{k\in\mathbb Z^m}c_ke^{ik\cdot x}$, $c_{-k}=\bar c_k$, the $c_k$ independent up to this relation and circular for $k\ne0$, $\mathbb E|c_k|^2\le g_+L^{-m}$, $c_k=0$ for $|k|>\Lambda_0L$, and $\mathbb E|c_k|^2\ge g_-L^{-m}$ for all $k$ in some ball of radius $\delta_0L$.
- (S) $X=\mathbb S^m$, $f=\sum_{j\le L}\sum_kc_{j,k}Y_{j,k}$, $(Y_{j,k})_k$ an orthonormal basis of the real spherical harmonics of degree $j$, $c_{j,k}$ independent centred Gaussian, $\mathbb Ec_{j,k}^2=\sigma_j^2\le g_+L^{-m}$, and $\sigma_j^2\ge g_-L^{-m}$ for all integers $j\in[\alpha_1L,\alpha_2L]$; $0\le\alpha_1<\alpha_2\le1$.

"The constants of the ensemble" are $m,\ell$ and $\Lambda_0,g_\pm,\delta_0$ resp. $g_\pm,\alpha_1,\alpha_2$.

**Peaks.** For $F$: almost surely $\ell$ is a regular value of $F$. For every bounded component $\Gamma$ of $\{F=\ell\}$ let $\Omega_\Gamma$ be the component of $\mathbb R^m\setminus\{F=\ell\}$ that touches $\Gamma$ from inside, and choose one point of $\Omega_\Gamma$ (the peak of $\Gamma$) at which $|F-\ell|$ attains its maximum over $\overline{\Omega_\Gamma}$. Different $\Gamma$ have different $\Omega_\Gamma$. For the ensembles: choose one point of maximum of $|f-\ell|$ in every component of $X\setminus\{f=\ell\}$. $\mathcal P$ is the set of the peaks.

## 2. Claims

**Claim A (core estimate on $\mathbb R^m$).** For $a\in\mathbb Z^m$ let $\kappa_a$ be the number of peaks of $F$ in $a+[0,1)^m$. For every $\eta>0$ there are $M<\infty$ and $c,C>0$ such that for every finite non-empty $\mathcal C\subset\mathbb Z^m$
$$\mathbb P^*\Big\{\sum_{a\in\mathcal C}\kappa_a\mathbf 1\{\kappa_a\ge M\}\ge\eta|\mathcal C|\Big\}\le Ce^{-c|\mathcal C|}.$$

**Claim B (core estimate for the ensembles).** Let $\mathcal C\subset X$ be a maximal set of points with mutual geodesic distances at least $1/L$, and for $a\in\mathcal C$ let $\kappa_a$ be the number of peaks within the distance $1/L$ from $a$. For every $\eta>0$ there are $M,L_0<\infty$ and $c,C>0$, depending only on $\eta$ and the constants of the ensemble, such that for $L\ge L_0$
$$\mathbb P^*\Big\{\sum_{a\in\mathcal C}\kappa_a\mathbf 1\{\kappa_a\ge M\}\ge\eta L^m\Big\}\le Ce^{-cL^m}.$$

**Claim C (the cost of many components in one ball).** Let $F$ be the Bargmann–Fock field, $\ell=0$, $B=\{|x|<1\}$. There are $c,C,p>0$ such that for all integers $\kappa\ge2$
$$\exp(-C\kappa^{1+1/m}\log\kappa)\le\mathbb P\{N(F;B)\ge\kappa\}\le C\exp\big(-c\,\kappa^{1+1/m}(\log\kappa)^{-p}\big).$$

**Claim D (upper tails).** (i) Let $S\ni0$ be a bounded open convex set and $\nu(\ell)=\lim_{t\to\infty}t^{-m}\mathbb EN(F-\ell;(0,t)^m)$. For every $\varepsilon>0$ there are $c,C>0$, $R_0$ with $\mathbb P\{N(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}$ for $R\ge R_0$. (ii) For the ensembles, for every $\varepsilon>0$ there are $c,C>0$ with $\mathbb P\{N(f-\ell;X)\ge\mathbb EN(f-\ell;X)+\varepsilon L^m\}\le Ce^{-cL^m}$ for all $L\ge1$.

**Claim E (fields holomorphic in a strip).** Let $F=q*W$, $W$ white noise on $\mathbb R^m$, $q\not\equiv0$ real, holomorphic in $\{|\operatorname{Im}z|<\tau\}$ with $|q(z)|\le A(1+|\operatorname{Re}z|)^{-\gamma}$ there, $\gamma>m$, and $\int e^{-b|\xi|}|\hat q(\xi)|^{-2}d\xi<\infty$ for some $b<\infty$. Then Claim A holds for $F$.

## 3. Published results that may be used as black boxes

Standard facts on Gaussian measures; the Kac–Rice formula or the area formula; Bézout's theorem in the form of Milnor (non-degenerate real solutions of $m$ polynomial equations); elementary facts on Chebyshev polynomials.

## 4. Verified reductions (earlier results of this project; not to be reproved)

- (R1) If Claim A holds for $F$ and $\ell$, then Claim D(i) holds for $F$ and $\ell$. (Gaussian isoperimetry; all exceptional events other than that of Claim A have probability at most $e^{-cR^m}$.)
- (R2) If Claim B holds for an ensemble and $\ell$, then Claim D(ii) holds for it.
- (R3) For the ensembles, the number of components of $X\setminus\{h=\ell\}$ is at most $C L^{qm}$ for every $h\not\equiv\ell$ in the span of the ensemble; $q=2$ for (K), $q=1$ for (T), (S).

## 5. Not claimed

- Values of the constants, dependence on $\varepsilon$ or $\eta$, the exponent $p$ in Claim C.
- Lower bounds for the upper tails in Claim D.
- Fields outside the classes above.

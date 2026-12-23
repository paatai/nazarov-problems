Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 2, level 1 (problem N118)

Only definitions, hypotheses, conclusions, and the facts that may be used. Task: find complete proofs, or a counterexample. The four statements are independent of each other.

## Definitions

* Conventions as in `blind_statements_A.md`: $S=S^{n-1}$ with the surface measure $d\theta$, $\omega=|S|$, $\hat f(\xi)=\int f(x)e^{-2\pi ix\cdot\xi}dx$, homogeneous extensions, origin-symmetric star bodies, $\|x\|_K$, $\rho_K$, $B_K$, centred ellipsoids, $I_kK$. $B$ is the closed unit ball of $\mathbb R^n$.
* A star body that is not assumed to be symmetric is a compact set $K=\{0\}\cup\{x\ne0:|x|\le\rho_K(x/|x|)\}$ with $\rho_K:S\to(0,\infty)$ continuous.
* For an origin-symmetric star body $K$ and real $0<k<n/2$: $F_K=\|\cdot\|_K^{-n+k}$, $V_k(K)=\frac1n\int_S|\widehat{F_K}|^{n/k}\,d\theta$. If $k$ is an integer and $I_kK$ exists, then $|I_kK|/|I_kB_K|=V_k(K)/V_k(B_K)$.
* $d(K)=\inf_E|K\triangle E|/|K|$, where $E$ runs over all centred ellipsoids.

## Facts that may be used

(F1) Theorem 1 of `blind_statements_A.md` (the inequality with its equality cases). A proof of it may be used too, if you have found one.

(F2) (Local theorem.) Let $n\ge2$, $0<k<n/2$ real. There are $\delta_0,c_0>0$, depending only on $n,k$, such that $V_k(K)\le e^{-c_0d(K)^2}V_k(B_K)$ for every origin-symmetric star body $K$ with $d(K)\le\delta_0$.

(F3) The affine Hardy-Littlewood-Sobolev inequality of Haddad and Ludwig (arXiv:2212.12194, Theorem 1), and other published theorems with exact reference.

## Statements

**Theorem 2.** Let $n\ge2$ and let $0<k<n/2$ be real. There is $c=c(n,k)>0$ such that $V_k(K)\le e^{-c\,d(K)^2}V_k(B_K)$ for every origin-symmetric star body $K\subset\mathbb R^n$. If $n/2<k\le n-1$ is an integer, then there is $c=c(n,k)>0$ such that $|I_kK|\ge e^{c\,d(I_kK)^2}|I_kB_K|$ for every origin-symmetric star body $K$ for which $I_kK$ exists.

**Theorem 3.** Let $n\ge2$ and $-1<p<2$. Let $K\subset\mathbb R^n$ be a star body, not necessarily symmetric. Let $\Gamma_pK$ be the star-shaped set with the radial function
$$\rho_{\Gamma_pK}(\theta)=\Bigl(\frac1{|K|}\int_K|x\cdot\theta|^p\,dx\Bigr)^{-1/p}\quad(p\ne0),\qquad\rho_{\Gamma_0K}(\theta)=\exp\Bigl(-\frac1{|K|}\int_K\log|x\cdot\theta|\,dx\Bigr).$$
Then $|K|\,|\Gamma_pK|\le|B|\,|\Gamma_pB|$, with equality if and only if $K$ is a centred ellipsoid.

**Corollary 4.** Let $n\ge2$ and $0<p\le n/2$.
(a) Let $E\subset\mathbb R^n$ be measurable with $0<|E|<\infty$, and let $E^*$ be a ball with $|E^*|=|E|$. Then
$$\int_S\Bigl(\int_0^\infty r^{p-1}|\widehat{1_E}(r\theta)|^2dr\Bigr)^{n/p}d\theta\ \le\ \int_S\Bigl(\int_0^\infty r^{p-1}|\widehat{1_{E^*}}(r\theta)|^2dr\Bigr)^{n/p}d\theta ,$$
with equality if and only if $E$ is, up to a null set, an ellipsoid with any centre.
(b) Let $s=\frac{2n}{2n-p}$ and $\chi_0(x)=(1+|x|^2)^{-(2n-p)/2}$. For all nonnegative $\chi\in L^s(\mathbb R^n)$
$$\Bigl(\int_S\Bigl(\int_0^\infty r^{p-1}|\hat\chi(r\theta)|^2dr\Bigr)^{n/p}d\theta\Bigr)^{p/n}\le D_{n,p}\,\|\chi\|_{L^s(\mathbb R^n)}^2 ,$$
where $D_{n,p}$ is the constant that gives equality for $\chi_0$. For $\chi\neq0$ equality holds if and only if $\chi=a\,\chi_0\circ\phi$ with $a>0$ and an invertible affine map $\phi$ of $\mathbb R^n$.

**Corollary 5.** Let $d\ge1$ be an integer, $0<k<\frac{d+1}2$ real, $P=\frac{d+1}{d+1-k}$, $Q=\frac{d+1}k$. For a Schwartz function $g$ on $\mathbb R^d$ let
$$R_kg(\omega,s)=\int_{\mathbb R}|2\pi\tau|^{k-1}\,\hat g(\tau\omega)\,e^{2\pi i\tau s}\,d\tau,\qquad\omega\in S^{d-1},\ s\in\mathbb R$$
($R_1g$ is the Radon transform of $g$; $S^0=\{1,-1\}$ carries the counting measure). Then
$$\Bigl(\int_{S^{d-1}}\int_{\mathbb R}|R_kg|^Q\,ds\,d\omega\Bigr)^{1/Q}\le(2\pi)^{k-1}\,2^{1/P}A_{d+1,k}\,\|g\|_{L^P(\mathbb R^d)},$$
with $A_{n,k}$ as in Theorem 1. So $R_k$ extends to $L^P(\mathbb R^d)$. For $0\ne g\in L^P(\mathbb R^d)$ equality holds if and only if $g(y)=c\,\langle M(1,y),(1,y)\rangle^{-(d+1-k)/2}$ for almost every $y$, with $c\in\mathbb C$ and a real symmetric positive definite $(d+1)\times(d+1)$ matrix $M$.

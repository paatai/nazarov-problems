# Constructor A — N078 (P067-Q8): large and huge deviations of smooth linear statistics of GEF zeros

Mechanisms: (upper bound on probabilities) Jensen's inequality over a lattice cell, which reduces the exponential moment of the
smooth statistic to a product of moments of $|\hat F|$ at the points of a translated lattice, plus an explicit bound for the joint
Gaussian density at those points; (lower bound on probabilities) suppression of the first $n_0$ Taylor coefficients of the
recentred GEF (a "well" of $\log|\hat F|$), with conditional first and second moment estimates. Notation as in `NOTE.md` §2.

## 0. Results (summary; all tags refer to proofs written below, hostile audit and blind reconstruction pending)

Let $h\in C^2_0(\mathbb C)$ be real, $h\not\equiv0$, $\operatorname{supp}h\subset D(0,R_0)$, $G=\|\Delta h\|_\infty$,
$A_+=\max(-\Delta h)$, $A_-=\max\Delta h$, $P_\pm(r,\lambda)=\mathbb P\{\pm\bar n(r,h)>\lambda\}$; the task's event
$\{r|\bar n(r,h)|>t\}$ is $\{|\bar n|>\lambda\}$ with $\lambda=t/r$.

- **Theorem A** [proved, §2] (upper bound, all $r>0$, all $\lambda$). If $L>0$ is such that the Gram matrices of normalized Fock
  kernels on subsets of translates of $L\mathbb Z^2$ have eigenvalues in $[\Lambda_-,\Lambda_+]$, $\Lambda_->0$ (true for
  $L^2\ge3.17$ by Gershgorin; for all $L^2>\pi$ by the Seip–Wallstén interpolation theorem), then for every
  $0<\theta<2/(L^2A_+)$,
  $$\log P_+(r,\lambda)\le-2\pi\theta r^2\lambda+\frac{\pi(R_0r+2\sqrt2L)^2}{L^2}\,\kappa(L,\theta),$$
  with an explicit finite $\kappa$. Same for $P_-$ with $A_-$.
- **Corollary A1** [proved; sharp slope conditional on the cited Seip–Wallstén theorem, elementary slope $0.99\cdot4/A_\pm$]:
  $\liminf_{\lambda\to\infty}\inf_{r\ge1}\frac{-\log P_\pm(r,\lambda)}{r^2\lambda}\ge\frac{4}{A_\pm}$.
- **Corollary A2** [proved] fixed or small $\lambda$: $-\log P_\pm(r,\lambda)\ge c\,\frac{\lambda^2}{R_0^2G^2\max(9,\,2\log(144R_0^4G^2/\lambda^2))}\,r^2$
  for $0<\lambda\le\lambda_*:=1.68R_0^2G$ and $r\ge r_1(\lambda)$, $c=\pi/3.36$; and $-\log P_\pm\ge\frac{\pi r^2\lambda}{9G}$ for
  $\lambda\ge2.2R_0^2G$, $r\ge 6\sqrt2/R_0$. In $t$-units: $\log\mathbb P\{\pm r\bar n>t\}\le-c'\,t^2/\log(C'r/t)$ for $1\le t\le r$.
- **Theorem B** [proved, §3] (lower bound, well construction). For every fixed $\lambda>0$:
  $\limsup_{r\to\infty}r^{-2}(-\log P_\pm(r,\lambda))\le 4\lambda/A_\pm$. For every $\delta>0$ there are $\lambda_0,c_0,r_0$ with
  $-\log P_\pm(r,\lambda)\le(\frac4{A_\pm}+\delta)r^2\lambda$ for $r\ge r_0$, $\lambda_0\le\lambda\le c_0r^2$.
- **Theorem C** [proved from A and B, §4]. (a) $t\asymp r$: $\log\mathbb P\{r|\bar n(r,h)|>t\}\asymp-r^2$, more precisely for
  $t=\kappa r$: $c(\kappa)\le\liminf\frac{-\log\mathbb P\{\pm r\bar n>\kappa r\}}{r^2}\le\limsup\ldots\le\frac{4\kappa}{A_\pm}$.
  (b) $r\ll t\ll r^3$: $\log\mathbb P\{\pm r\bar n(r,h)>t\}=-(1+o(1))\frac{4\,rt}{A_\pm}$ and
  $\log\mathbb P\{r|\bar n(r,h)|>t\}=-(1+o(1))\frac{4\,rt}{\|\Delta h\|_\infty}$ (sharp constant conditional on Seip–Wallstén;
  unconditionally the constants are within the factor $0.99$).
  (c) Cramér threshold: $\Lambda_r(\theta)=\log\mathbb Ee^{\theta r^2\bar n(r,h)}=O(r^2)$ for $0\le\theta<4/A_+$ and
  $\Lambda_r(\theta)\ge c\,r^4$ for $\theta>4/A_+$.
  (d) Tsirelson's Gaussian asymptotics $\log\mathbb P\{r\bar n>t\sigma\|\Delta h\|_2\}\sim-t^2/2$ fail at $t=Kr$ whenever
  $K>8\sigma\|\Delta h\|_2/A_+$; so "$t/r\to0$" in P067-Q7 cannot be weakened to "$t\le Kr$" for large $K$.
- Open [C8]: existence and value of $J_\pm(\kappa)=\lim r^{-2}(-\log\mathbb P\{\pm r\bar n>\kappa r\})$ for fixed $\kappa$ (we only have
  $c(\kappa)\le J\le4\kappa/A_\pm$; $J\sim4\kappa/A_\pm$ as $\kappa\to\infty$); the small-$\kappa$ lower bound on probabilities of
  order $e^{-C\kappa^2r^2}$ in the range $1/\log^2r\lesssim\kappa\lesssim1$; sharp constants for $t\asymp r^3$ and $t\gg r^3$.

New versus known: the identity of §1 and Lemmas 2.2, 2.3, 3.4, 3.5 are standard tools; Theorems A, B, C are new as far as we
can tell (no unconditional large/huge deviation result for smooth statistics is known, `NOTE.md` §3; literature check pending).

## 1. Preliminaries

**1.1 (Representation).** [standard] For an entire $F\not\equiv0$ with zeros $a$ (with multiplicity), $\frac1{2\pi}\Delta\log|F|=
\sum_a\delta_a$ in $\mathcal D'$. For $\phi\in C^2_0$ this gives $\sum_a\phi(a)=\frac1{2\pi}\int\Delta\phi\,\log|F|\,dm$ (mollify
$\phi$: $\phi_\epsilon\to\phi$, $\Delta\phi_\epsilon\to\Delta\phi$ uniformly with supports in a fixed compact set; $\log|F|\in
L^1_{loc}$ and the zero counting measure is locally finite). With $\phi=h(\cdot/r)$, $\Delta\phi=r^{-2}(\Delta h)(\cdot/r)$,
$\int\Delta\phi\cdot\frac{|z|^2}{2}=\int\phi\,\Delta\frac{|z|^2}2=2r^2\int h$ and $\int(\Delta h)(z/r)\,dm=0$:
$$X_r:=2\pi r^2\,\bar n(r,h)=\int_{\mathbb C}g_r(z)\Bigl(u(z)+\frac\gamma2\Bigr)dm(z),\qquad g_r(z):=(\Delta h)(z/r),\ u=\log|\hat F|.\tag{1.1}$$
$|g_r|\le G$, $\operatorname{supp}g_r\subset D(0,R_0r)$, $-A_+\le g_r\le A_-$.

**1.2 (One-point law).** [standard] $\hat F(z)$ is a standard complex Gaussian for every $z$, so $|\hat F(z)|^2\sim\mathrm{Exp}(1)$,
$\mathbb E|\hat F(z)|^\theta=\Gamma(1+\frac\theta2)$ for $\theta>-2$ (and $=\infty$ for $\theta\le-2$), $\mathbb Eu(z)=-\frac\gamma2$.
$\mathbb E\hat F(z)\overline{\hat F(w)}=K(z,w):=e^{z\bar w-(|z|^2+|w|^2)/2}$, $|K(z,w)|=e^{-|z-w|^2/2}$; $\mathbb E\hat F(z)\hat F(w)=0$.

**1.3 (Translations).** [standard] For $z_0\in\mathbb C$, $F_{z_0}(z)=F(z+z_0)e^{-z\bar z_0-|z_0|^2/2}$ is again a GEF (same covariance,
centred circular Gaussian), and $|\hat F_{z_0}(z)|=|F(z+z_0)|e^{-\Re(z\bar z_0)-|z_0|^2/2-|z|^2/2}=|\hat F(z+z_0)|$.

**1.4 (The function $\phi$).** $\phi(x):=\log\Gamma(1+x)+\gamma x$ on $(-1,\infty)$ is convex with $\phi(0)=\phi'(0)=0$, so
$\phi\ge0$; $\phi(x)=\sum_{k\ge2}\frac{(-1)^k\zeta(k)}kx^k$ for $|x|<1$, hence $\phi(x)\le\zeta(2)x^2$ for $|x|\le\frac12$
(since $\zeta(k)\le\zeta(2)$, $1/k\le1/2$, $\sum_{j\ge0}2^{-j}=2$). Numerically $\max_{|x|\le1/2}\phi(x)/x^2=1.135$ [numerical,
`code_A/constants.py`]. $\phi(x)\to+\infty$ as $x\downarrow-1$.

## 2. Upper bound on the probabilities (Theorem A)

**Lemma 2.1 (Jensen over a lattice cell).** Let $L>0$, $Q=[0,L)^2\subset\mathbb R^2=\mathbb C$, and for $y\in Q$
$$S(y):=\sum_{k\in\mathbb Z^2}g_r(y+Lk)\Bigl(u(y+Lk)+\frac\gamma2\Bigr)\quad(\text{a finite sum}).$$
Then a.s. $X_r=\int_QS(y)\,dm(y)$, and for every $\theta\in\mathbb R$: $\ \mathbb Ee^{\theta X_r}\le\frac1{L^2}\int_Q\mathbb E\,
e^{\theta L^2S(y)}\,dm(y)\le\sup_{y\in Q}\mathbb Ee^{\theta L^2S(y)}$.

*Proof.* $\mathbb C$ is the disjoint union of $Q+Lk$, $k\in\mathbb Z^2$; a.s. $u\in L^1_{loc}$, so Fubini gives $X_r=\int_QS$.
Then $\theta X_r=\frac1{L^2}\int_Q\theta L^2S(y)\,dm(y)$ is an average with respect to the probability measure $L^{-2}dm|_Q$;
Jensen's inequality for $\exp$ gives $e^{\theta X_r}\le L^{-2}\int_Qe^{\theta L^2S(y)}dm(y)$ pointwise on the probability space.
Take expectations (Tonelli; $(y,\omega)\mapsto S(y)$ is jointly measurable). $\square$

**Lemma 2.2 (Gaussian vectors with almost diagonal covariance).** Let $V=(V_1,\dots,V_N)$ be a centred circular complex
Gaussian vector ($\mathbb EVV^T=0$) with covariance $\Sigma=\mathbb EVV^*$, $\Sigma_{jj}=1$, all eigenvalues in
$[\Lambda_-,\Lambda_+]$, $\Lambda_->0$. Then for all real $\theta_1,\dots,\theta_N>-2$,
$$\mathbb E\prod_{j=1}^N|V_j|^{\theta_j}\le\Bigl(\frac{\Lambda_+}{\Lambda_-}\Bigr)^N\prod_{j=1}^N\Lambda_+^{\theta_j/2}\,
\Gamma\Bigl(1+\frac{\theta_j}2\Bigr).$$

*Proof.* $V$ has density $\pi^{-N}(\det\Sigma)^{-1}e^{-v^*\Sigma^{-1}v}$ on $\mathbb C^N$. Since $v^*\Sigma^{-1}v\ge|v|^2/\Lambda_+$,
$\det\Sigma\ge\Lambda_-^N$ and the integrand $\prod|v_j|^{\theta_j}$ is nonnegative,
$$\mathbb E\prod_j|V_j|^{\theta_j}\le\frac{1}{\Lambda_-^N}\prod_{j=1}^N\frac1\pi\int_{\mathbb C}|v|^{\theta_j}e^{-|v|^2/\Lambda_+}dm(v)
=\frac1{\Lambda_-^N}\prod_j\Lambda_+^{1+\theta_j/2}\Gamma\Bigl(1+\frac{\theta_j}2\Bigr),$$
using $\frac1\pi\int_{\mathbb C}|v|^{\theta}e^{-|v|^2/a}dm(v)=\int_0^\infty(as)^{\theta/2}e^{-s}a\,ds=a^{1+\theta/2}\Gamma(1+\theta/2)$. $\square$

**Lemma 2.3 (lattice Gram matrices).** Let $L>0$, $y\in\mathbb C$, and $z_1,\dots,z_N$ distinct points of $y+L\mathbb Z^2$. The
matrix $\Sigma_{jk}=K(z_j,z_k)$ is the covariance of $(\hat F(z_j))_j$; it is Hermitian, $\Sigma_{jj}=1$,
$|\Sigma_{jk}|=e^{-|z_j-z_k|^2/2}$, and:
1. (Gershgorin) all eigenvalues lie in $[1-\epsilon_L,1+\epsilon_L]$, $\epsilon_L:=\sum_{m\in\mathbb Z^2\setminus\{0\}}
   e^{-L^2|m|^2/2}=\vartheta(L^2/2)^2-1$, $\vartheta(a)=\sum_{j\in\mathbb Z}e^{-aj^2}$. Moreover $\epsilon_L<1$ for
   $L^2\ge3.17$ ($\epsilon_L=0.9978$ at $L^2=3.17$; threshold $L^2=3.1663$) and $\epsilon_L\le4.1e^{-L^2/2}$, $\epsilon_3=0.04493$,
   for $L\ge3$ [the numerical values: `code_A/constants.py`; the bound $4.1e^{-a}$, $a=L^2/2\ge4.5$, follows from
   $\vartheta(a)\le1+2e^{-a}(1+2e^{-3a})$, so $\vartheta^2-1\le4e^{-a}(1+2e^{-3a})+4e^{-2a}(1+2e^{-3a})^2\le4.05e^{-a}$].
2. (Interpolation; cited) If $L^2>\pi$, there is $c_L>0$ (independent of $N$, $y$ and the points) with $\lambda_{\min}(\Sigma)\ge
   c_L$. Indeed $\Sigma$ is the Gram matrix of the normalized reproducing kernels $\tilde k_{z_j}$ of the Fock space
   $\mathcal F=\{f\text{ entire}:\frac1\pi\int|f|^2e^{-|z|^2}dm<\infty\}$, and $y+L\mathbb Z^2$ is uniformly discrete with
   density $L^{-2}<\pi^{-1}$, hence a set of interpolation for $\mathcal F$ (K. Seip, J. Reine Angew. Math. 429 (1992) 91–106,
   and K. Seip–R. Wallstén, ibid. 107–113: a uniformly discrete set is interpolating for the Fock space with weight
   $e^{-\alpha|z|^2}$ iff its upper Beurling density is $<\alpha/\pi$; here $\alpha=1$). By the open mapping theorem there is
   $M$ such that every $b\in\ell^2$ is interpolated, $\langle f,\tilde k_{z}\rangle=b_z$, by some $f$ with $\|f\|\le M\|b\|$;
   taking $b=a$ for finitely supported $a$ gives $\|a\|^2=\langle f,\sum a_j\tilde k_{z_j}\rangle\le M\|a\|\,\|\sum a_j
   \tilde k_{z_j}\|$, i.e. $a^*\Sigma a\ge M^{-2}\|a\|^2$. [conditional on the cited theorem]

*Proof of 1.* Gershgorin: each eigenvalue lies within $\sup_j\sum_{k\ne j}|\Sigma_{jk}|\le\sum_{m\ne0}e^{-L^2|m|^2/2}$ of $1$,
because $z_k-z_j$ runs over distinct points of $L\mathbb Z^2\setminus\{0\}$. $\square$

**Theorem 2.4 (Theorem A).** Let $L$ be such that, for all finite subsets of all translates $y+L\mathbb Z^2$, the eigenvalues of
$\Sigma$ lie in $[\Lambda_-,\Lambda_+]$ with $\Lambda_->0$, $\Lambda_+\ge1$ (e.g. $L^2\ge3.17$, $\Lambda_\pm=1\pm\epsilon_L$; or
$L^2>\pi$, $\Lambda_-=c_L$, $\Lambda_+=1+\epsilon_L$). Let $0<\theta<\frac{2}{L^2A_+}$ and
$$\kappa(L,\theta):=\log\frac{\Lambda_+}{\Lambda_-}+\frac{\theta L^2G}{2}\log\Lambda_++\max\Bigl\{\phi(x):-\frac{\theta L^2A_+}2\le
x\le\frac{\theta L^2A_-}2\Bigr\}<\infty .$$
Then for all $r>0$ and all $\lambda\in\mathbb R$,
$$\log\mathbb E\,e^{\theta X_r}\le N_r\,\kappa(L,\theta),\qquad \log P_+(r,\lambda)\le-2\pi\theta r^2\lambda+N_r\,\kappa(L,\theta),
\qquad N_r\le\frac{\pi(R_0r+2\sqrt2L)^2}{L^2}.$$
The same holds for $P_-(r,\lambda)$ with $A_+$ and $A_-$ interchanged (apply it to $-h$).

*Proof.* Fix $y\in Q$, let $K_y=\{k:g_r(y+Lk)\ne0\}$ and $\theta_k=\theta L^2g_r(y+Lk)$ for $k\in K_y$. Then
$\theta_k\in[-\theta L^2A_+,\theta L^2A_-]$, in particular $\theta_k>-2$, and
$e^{\theta L^2S(y)}=\prod_{k\in K_y}|\hat F(y+Lk)|^{\theta_k}e^{\gamma\theta_k/2}$. By Lemma 2.2 applied to
$V=(\hat F(y+Lk))_{k\in K_y}$ (Lemma 2.3 gives the eigenvalue bounds),
$$\log\mathbb Ee^{\theta L^2S(y)}\le|K_y|\log\frac{\Lambda_+}{\Lambda_-}+\sum_{k\in K_y}\Bigl[\frac{\theta_k}2\log\Lambda_+
+\phi\Bigl(\frac{\theta_k}2\Bigr)\Bigr]\le|K_y|\,\kappa(L,\theta),$$
since $\log\Gamma(1+x)+\gamma x=\phi(x)$, $\log\Lambda_+\ge0$ and $|\theta_k|\le\theta L^2G$. All three terms of $\kappa$ are
$\ge0$ (§1.4), so $|K_y|$ may be replaced by $N_r:=\sup_y|K_y|$. Points $y+Lk\in D(0,R_0r)$ have $Lk\in D(0,R_0r+\sqrt2L)$, so
the disjoint cells $Lk+Q$ lie in $D(0,R_0r+2\sqrt2L)$; hence $N_r\le\pi(R_0r+2\sqrt2L)^2/L^2$. Lemma 2.1 gives
$\log\mathbb Ee^{\theta X_r}\le N_r\kappa$, and Chernoff's inequality $P_+(r,\lambda)=\mathbb P\{X_r>2\pi r^2\lambda\}\le
e^{-2\pi r^2\lambda\theta}\mathbb Ee^{\theta X_r}$ finishes the proof. $\square$

Remarks. (i) Only $\Delta h\in L^\infty$ with compact support is used (e.g. $h\in C^{1,1}_0$). (ii) The restriction
$\theta<2/(L^2A_+)$ comes only from $\mathbb E|\zeta|^{\theta_k}<\infty\iff\theta_k>-2$, i.e. from $\mathbb P\{|\zeta|<e^{-s}\}
\approx e^{-2s}$; the exponent $2\pi\theta\to4\pi/(L^2A_+)$ approaches $4/A_+$ as $L^2\downarrow\pi$, the critical density
$1/\pi$ of the Fock space, which is also the density of zeros. This is the same constant as in the construction of §3.

**Corollary 2.5 (huge deviations, sharp slope).** For every $\delta>0$ there is $\lambda_1(\delta,h)$ such that for all $r\ge1$
and $\lambda\ge\lambda_1$: $-\log P_+(r,\lambda)\ge(\frac4{A_+}-\delta)r^2\lambda$ [conditional on Lemma 2.3(2)];
unconditionally (Gershgorin, $L^2=3.17$): $-\log P_+(r,\lambda)\ge(\frac{4\pi}{3.17A_+}-\delta)r^2\lambda$, and
$\frac{4\pi}{3.17}=0.991\cdot4$.

*Proof.* Take $L^2=\pi(1+\delta')$ (resp. $L^2=3.17$) and $\theta=\frac{2(1-\delta')}{L^2A_+}$, so
$2\pi\theta=\frac{4}{A_+}\frac{1-\delta'}{1+\delta'}$ (resp. $\frac{4\pi(1-\delta')}{3.17A_+}$); choose $\delta'$ so that this is
$\ge\frac4{A_+}-\frac\delta2$ (resp. $\ge\frac{4\pi}{3.17A_+}-\frac\delta2$). For $r\ge1$, $N_r\le\pi(R_0+2\sqrt2L)^2r^2/L^2$, so
Theorem 2.4 gives $-\log P_+\ge r^2[(2\pi\theta)\lambda-\pi(R_0+2\sqrt2L)^2\kappa/L^2]\ge(2\pi\theta-\frac\delta2)r^2\lambda$
once $\lambda\ge\lambda_1:=2\pi(R_0+2\sqrt2L)^2\kappa(L,\theta)/(\delta L^2)$. $\square$

**Corollary 2.6 (fixed and small $\lambda$; MDP range).** Let $L\ge3$ and $0<\theta\le\frac1{L^2G}$. Then
$\kappa(L,\theta)\le2.6\,\epsilon_L+0.42\,\theta^2L^4G^2$, and for $r\ge2\sqrt2L/R_0$ (so that $N_r\le4\pi R_0^2r^2/L^2$):
1. if $\lambda\ge2.2\,R_0^2G$: $-\log P_\pm(r,\lambda)\ge\frac{\pi}{9G}r^2\lambda$ (with $L=3$);
2. if $0<\lambda\le1.68\,R_0^2G$: with $L^2=\max\bigl(9,\,2\log\frac{144R_0^4G^2}{\lambda^2}\bigr)$,
   $$-\log P_\pm(r,\lambda)\ge\frac{\pi\,\lambda^2r^2}{3.36\,R_0^2G^2L^2}.$$
   In $t$-units ($\lambda=t/r$, $1\le t\le1.68R_0^2Gr$, $r$ large): $\log\mathbb P\{\pm r\bar n>t\}\le-\frac{\pi t^2}{3.36R_0^2G^2
   \max(9,2\log(144R_0^4G^2r^2/t^2))}$.

*Proof.* With $\epsilon=\epsilon_L\le0.045$: $\log\frac{1+\epsilon}{1-\epsilon}\le\frac{2\epsilon}{1-\epsilon}\le2.1\epsilon$;
$\frac{\theta L^2G}2\log(1+\epsilon)\le\frac\epsilon2$; and $|x|\le\theta L^2G/2\le\frac12$ gives $\phi(x)\le\zeta(2)x^2\le
\frac{\pi^2}{24}\theta^2L^4G^2\le0.42\,\theta^2L^4G^2$. So $-\log P_+\ge r^2\bigl[2\pi\theta\lambda-\frac{4\pi R_0^2}{L^2}
(2.6\epsilon_L+0.42\theta^2L^4G^2)\bigr]$.
(1) $L=3$, $\theta=\frac1{9G}$: the bracket is $\frac{2\pi\lambda}{9G}-\frac{4\pi R_0^2}{9}(0.117+0.42)\ge\frac{2\pi\lambda}{9G}
-0.75R_0^2\ge\frac{\pi\lambda}{9G}$ when $\lambda\ge2.2R_0^2G$ (as $\frac{\pi\cdot2.2}{9}=0.768$).
(2) $\theta=\frac{\lambda}{1.68R_0^2L^2G^2}\le\frac1{L^2G}$ (as $\lambda\le1.68R_0^2G$) maximizes $2\pi\theta\lambda-1.68\pi R_0^2
L^2G^2\theta^2$, with value $\frac{\pi\lambda^2}{1.68R_0^2L^2G^2}$. The remaining term is $\frac{10.4\pi R_0^2\epsilon_L}{L^2}
\le\frac{\pi\lambda^2}{3.36R_0^2L^2G^2}$ as soon as $\epsilon_L\le\frac{\lambda^2}{34.95R_0^4G^2}$ ($10.4\cdot3.36=34.94$),
which holds since $\epsilon_L\le4.1e^{-L^2/2}\le\frac{4.1\lambda^2}{144R_0^4G^2}=\frac{\lambda^2}{35.1R_0^4G^2}$. $\square$

Consequence for fixed $\lambda>0$: $\liminf_{r\to\infty}r^{-2}(-\log P_\pm(r,\lambda))\ge c(\lambda)>0$ with
$c(\lambda)\ge\frac{\pi\lambda}{9G}$ ($\lambda\ge2.2R_0^2G$) and $c(\lambda)\ge\frac{\pi\lambda^2}{3.36R_0^2G^2L(\lambda)^2}$
($\lambda\le1.68R_0^2G$); by monotonicity in $\lambda$ the intermediate range is covered by the value at $1.68R_0^2G$.

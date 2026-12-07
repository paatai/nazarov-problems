# Constructor A — N078 (P067-Q8): large and huge deviations of smooth linear statistics of GEF zeros

Mechanisms: (upper bound on probabilities) Jensen's inequality over a lattice cell, which reduces the exponential moment of the
smooth statistic to a product of moments of $|\hat F|$ at the points of a translated lattice, plus an explicit bound for the joint
Gaussian density at those points; (lower bound on probabilities) suppression of the first $n_0$ Taylor coefficients of the
recentred GEF (a "well" of $\log|\hat F|$), with conditional first and second moment estimates, and, for small deviations, a
Gaussian tilt of the same coefficients with the relative-entropy change of measure. Notation as in `NOTE.md` §2.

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
- **Theorem B** [proved, §3] (lower bounds on probabilities). Well (Prop. 3.4): for every fixed $\lambda>0$,
  $\limsup_{r\to\infty}r^{-2}(-\log P_\pm(r,\lambda))\le 4\lambda/A_\pm$ (Cor. 3.5); for every $\delta>0$ there are
  $\lambda_0,c_0,r_0$ with $-\log P_\pm(r,\lambda)\le(\frac4{A_\pm}+\delta)r^2\lambda$ for $r\ge r_0$, $\lambda_0\le\lambda\le c_0r^2$
  (Cor. 3.6). Tilt (Prop. 3.8): $\limsup_r r^{-2}(-\log P_\pm(r,\lambda))\le C_h\lambda^2$ for $0<\lambda\le\lambda_h$ (Cor. 3.9).
- **Theorem C** [proved from A and B, §4]. (a) $t\asymp r$ (Thm 4.1): $\log\mathbb P\{r|\bar n(r,h)|>t\}\asymp-r^2$; for
  $t=\kappa r$: $c(\kappa)\le\liminf\frac{-\log\mathbb P\{\pm r\bar n>\kappa r\}}{r^2}\le\limsup\ldots\le\min(\frac{4\kappa}{A_\pm},
  C_h\kappa^2)$, with $c(\kappa)\gtrsim\kappa^2/\log(e/\kappa)$ for small $\kappa$ and $c(\kappa)\sim4\kappa/A_\pm$ as $\kappa\to\infty$.
  (b) $r\ll t\ll r^3$: $\log\mathbb P\{\pm r\bar n(r,h)>t\}=-(1+o(1))\frac{4\,rt}{A_\pm}$ and
  $\log\mathbb P\{r|\bar n(r,h)|>t\}=-(1+o(1))\frac{4\,rt}{\|\Delta h\|_\infty}$ (sharp constant conditional on Seip–Wallstén;
  unconditionally the constants are within the factor $0.99$).
  (c) Threshold of the cumulant generating function (Prop. 4.3): $\Lambda_r(\theta)=\log\mathbb Ee^{\theta r^2\bar n(r,h)}=O(r^2)$
  for $0\le\theta<4/A_+$ (unconditionally for $\theta<\frac{4\pi}{3.17A_+}$) and $\Lambda_r(\theta)\ge c\,r^4$ for $\theta>4/A_+$.
  (d) (Cor. 4.4) Tsirelson's Gaussian asymptotics $\log\mathbb P\{r\bar n>t\sigma\|\Delta h\|_2\}\sim-t^2/2$ fail at $t=Kr$ whenever
  $K>8\sigma\|\Delta h\|_2/A_+$; so "$t/r\to0$" in P067-Q7 cannot be weakened to "$t\le Kr$" for large $K$.
- Open [C8, §5]: existence and value of $J_\pm(\kappa)=\lim r^{-2}(-\log\mathbb P\{\pm r\bar n>\kappa r\})$ for fixed $\kappa$ (we only
  have $c(\kappa)\le J\le C(\kappa)$, with matching first-order behaviour only as $\kappa\to\infty$); the factor $\log(1/\kappa)$
  for small $\kappa$; lower bounds on probabilities and sharp constants for $t=cr^3$ with large $c$ and for $t\gg r^3$.

New versus known: §1 and Lemmas 2.2, 2.3, 3.1, 3.3, 3.7 are standard tools (Lemma 2.3(2) and Lemma 3.3(c) are cited theorems);
Lemma 2.1, Theorem 2.4, Propositions 3.4, 3.8 and all corollaries in §2–§4 are new as far as we can tell (no unconditional
large or huge deviation result for smooth statistics is known, `NOTE.md` §3; literature check pending).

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
because $z_k-z_j$ runs over distinct points of $L\mathbb Z^2\setminus\{0\}$. Hand check at $L^2=3.17$ ($a=1.585$):
$\vartheta(a)\le1+2(e^{-a}+e^{-4a}+10^{-6})\le1.41343$, so $\epsilon_L\le0.99778<1$; $\epsilon_L$ decreases in $L$. $\square$

*Uniformity in $y$.* Expanding the exponent gives $K(z+y,w+y)=e^{i\Im(z\bar y)}K(z,w)e^{-i\Im(w\bar y)}$, so the Gram matrix of
$y+\{z_j\}$ is $D\Sigma D^*$ with $D$ diagonal unimodular: its spectrum does not depend on $y$, and the constant $c_L$ in (2)
may be taken as the one for $L\mathbb Z^2$ itself.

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

## 3. Lower bounds on the probabilities (Theorem B)

**3.0 Setting.** $A_+>0$: if $\Delta h\ge0$ everywhere then $\int\Delta h=0$ forces $\Delta h\equiv0$, and a compactly supported
harmonic function vanishes. Fix $w_0$ with $\Delta h(w_0)=-A_+$ and $\eta\in(0,1]$ with $\Delta h<0$ on $\bar D(w_0,3\eta)$; put
$A_\eta:=\min_{\bar D(w_0,\eta)}(-\Delta h)\in(0,A_+]$; $A_\eta\to A_+$ as $\eta\to0$ by continuity. Let $\rho:=\eta r$.

*Recentring.* With $\Phi:=F_{rw_0}$ (a GEF, §1.3) and $\tilde g(z):=g_r(z+rw_0)=\Delta h(w_0+z/r)$, the substitution
$z\mapsto z+rw_0$ in (1.1) gives $X_r=\int\tilde g\,(\log|\hat\Phi|+\frac\gamma2)\,dm$. Here $\tilde g\le-A_\eta$ on $D(0,\rho)$,
$\tilde g\le0$ on $D(0,3\rho)$, $|\tilde g|\le G$, $|\operatorname{supp}\tilde g|\le\pi R_0^2r^2$. Since only the law matters, we
write $\Phi=\sum_{n\ge0}\xi_ne_n$, $e_n(z)=z^n/\sqrt{n!}$, with $\xi_n$ i.i.d. standard complex Gaussian, and $\tilde u:=\log|\hat\Phi|$.

*Parameters.* $\rho^2\ge8$, $1\le s\le\rho^2/9$, $n_0:=\lceil\rho^2+3\rho\sqrt s\rceil$. Then $n_0\le2\rho^2+1\le2.125\rho^2$, so
$2\sqrt{n_0}\le2.92\rho<3\rho$. Put $P:=\sum_{n<n_0}\xi_ne_n$, $T:=\Phi-P$ (independent),
$p_<(z):=\mathbb E|\hat P(z)|^2=e^{-|z|^2}\sum_{n<n_0}|z|^{2n}/n!=\mathbb P\{\mathrm{Poi}(|z|^2)<n_0\}$, $p_\ge:=1-p_<=\mathbb E|\hat T|^2$.

**Lemma 3.1 (Poisson tails).** [standard] For $N\sim\mathrm{Poi}(\mu)$, $x\ge0$: $\mathbb P\{N\ge\mu+x\}\le\exp(-\frac{x^2}{2(\mu+x/3)})$
and $\mathbb P\{N\le\mu-x\}\le\exp(-\frac{x^2}{2\mu})$ (Chernoff's bound $\exp(-\mu\,\mathsf h(\pm x/\mu))$,
$\mathsf h(v)=(1+v)\log(1+v)-v$, with $\mathsf h(v)\ge\frac{v^2}{2(1+v/3)}$ for $v\ge0$ and $\mathsf h(v)\ge\frac{v^2}2$ for
$-1\le v\le0$). Consequently:
(P1) $p_\ge(z)\le e^{-27s/8}\le e^{-2s}$ for $|z|\le\rho$;  (P2) $p_<(z)\le e^{-9|z|^2/32}$ for $|z|^2\ge4n_0$, in particular
for $|z|\ge3\rho$.

*Proof.* (P1) $\mathrm{Poi}(\mu)$ is stochastically increasing in $\mu$, so $p_\ge(z)\le\mathbb P\{\mathrm{Poi}(\rho^2)\ge\rho^2+x\}$,
$x=n_0-\rho^2\ge3\rho\sqrt s$; $x\mapsto\frac{x^2}{2(\mu+x/3)}$ increases, and at $x=3\rho\sqrt s$, using $\sqrt s\le\rho/3$, it is
$\frac{9\rho^2s}{2(\rho^2+\rho\sqrt s)}\ge\frac{27s}8$. (P2) $\mu=|z|^2\ge4n_0$, $x=\mu-n_0\ge\frac34\mu$. $\square$

**Lemma 3.2 (the well event).** [elementary] $\mathcal W:=\{|\xi_n|\le e^{-s},\ 0\le n<n_0\}$ has
$\mathbb P(\mathcal W)\ge e^{-n_0(2s+\log2)}$. Conditionally on $\mathcal W$: $T$ is independent of $(\xi_n)_{n<n_0}$ with its
unconditional law; $\mathbb E[|\hat P(z)|^2\mid\mathcal W]\le e^{-2s}p_<(z)$; and on $\mathcal W$, $|\hat P(z)|^2\le n_0e^{-2s}p_<(z)$
for all $z$.

*Proof.* $\mathbb P\{|\xi|\le e^{-s}\}=1-e^{-e^{-2s}}\ge e^{-2s}-\frac12e^{-4s}\ge\frac12e^{-2s}$. $\mathcal W\in\sigma(\xi_n:n<n_0)$.
Given $\mathcal W$ the $\xi_n$, $n<n_0$, are i.i.d., rotation invariant (mean $0$) and bounded by $e^{-s}$, so the cross terms
vanish and $\mathbb E[|\hat P|^2\mid\mathcal W]=\sum_{n<n_0}\mathbb E[|\xi_n|^2\mid\mathcal W]|e_n|^2e^{-|z|^2}\le e^{-2s}p_<$. The
last claim is Cauchy–Schwarz. $\square$

**Lemma 3.3 (one-point facts).** [standard] Let $\zeta$ be standard complex Gaussian and $b\in\mathbb C$.
(a) $\mathbb E\log|b+\zeta|=-\frac\gamma2+\frac12\int_0^{|b|^2}\frac{1-e^{-v}}v\,dv\in[-\frac\gamma2,-\frac\gamma2+\frac{|b|^2}2]$.
(b) $\operatorname{Var}\log|b+\zeta|\le2$. (Numerically the supremum is $\pi^2/24=0.411$, attained at $b=0$, and the variance
decreases in $|b|$ [numerical, `code_A/constants.py`].)
(c) (Kolmogorov–Rozanov; Gebelein for scalars) [cited: A. N. Kolmogorov, Yu. A. Rozanov, Theory Probab. Appl. 5 (1960),
204–208] If $(U,V)$ is a Gaussian vector in $\mathbb R^m\times\mathbb R^n$, then for all $f,g$ with $f(U),g(V)\in L^2$,
$|\operatorname{Cov}(f(U),g(V))|\le\varrho_{\max}\sqrt{\operatorname{Var}f(U)\operatorname{Var}g(V)}$, where $\varrho_{\max}$ is
the largest correlation of a linear functional of $U$ with a linear functional of $V$. For $U,V$ jointly circular complex
Gaussian (viewed in $\mathbb R^2$; means arbitrary) with $\operatorname{Var}U=\alpha$, $\operatorname{Var}V=\beta$,
$\mathbb E(U-\mathbb EU)\overline{(V-\mathbb EV)}=c$, one has $\varrho_{\max}=|c|/\sqrt{\alpha\beta}$ (the real cross-covariance is
$\frac{|c|}2$ times a rotation, the real covariances are $\frac\alpha2I$, $\frac\beta2I$).

*Proof of (a).* Averaging over $\arg\zeta$ (Jensen's formula
$\frac1{2\pi}\int_0^{2\pi}\log|b+\varrho e^{i\vartheta}|d\vartheta=\max(\log|b|,\log\varrho)$) and writing $|\zeta|^2=E\sim\mathrm{Exp}(1)$,
$x=|b|^2$: $\mathbb E\log|b+\zeta|=\frac12\mathbb E\max(\log x,\log E)=\frac12[(1-e^{-x})\log x+\int_x^\infty e^{-v}\log v\,dv]=
\frac12[\log x+E_1(x)]$, and $\log x+E_1(x)=-\gamma+\int_0^x\frac{1-e^{-v}}v\,dv$; the integrand lies in $[0,1]$.
*Proof of (b).* $\operatorname{Var}X\le\mathbb E(X-c)^2$ for every $c$; let $X=\log|b+\zeta|$. If $|b|\le1$ take $c=0$: the density
of $b+\zeta$ is $\le1/\pi$, so $\mathbb P\{X<-t\}\le e^{-2t}$ and $\mathbb E[X^2;X<0]\le\int_0^\infty2te^{-2t}dt=\frac12$; and
$0\le X\le\log(1+|\zeta|)\le|\zeta|$ on $\{X\ge0\}$, so $\mathbb E[X^2;X\ge0]\le1$. If $|b|>1$ take $c=\log|b|$, $X-c=\log|1+w|$,
$w=\zeta/b$ with density $\frac{|b|^2}\pi e^{-|b|^2|w|^2}$, which is $\le\frac{|b|^2}{\pi}e^{-|b|^2/4}\le\frac4{\pi e}$ on
$\{|w|\ge\frac12\}\supset\{|1+w|<\frac12\}$. Hence $\mathbb P\{X-c<-t\}\le\frac4ee^{-2t}$ for $t\ge\log2$, and
$\mathbb E[(X-c)^2;X<c]\le(\log2)^2+\frac4e(\log2+\frac12)\frac14\le0.92$; also $\mathbb E[(X-c)^2;X\ge c]\le\mathbb E|w|^2\le1$.
So $\operatorname{Var}X\le\max(1.5,1.92)\le2$. $\square$

**Proposition 3.4 (the well).** In the setting 3.0, assume moreover $s\ge1.34$ and $n_0\ge n_*(G)$, where $n_*(G)$ is the least
integer $\ge1$ such that $G(1+n)\frac{32\pi}9e^{-9n/8}\le1$ and $4G^2(\frac{64\pi}9)^2e^{-9n/8}\le1$ for all $n\ge n_*(G)$. Then
$$\mathbb P\Bigl\{X_r\ge A_\eta\pi\rho^2(s-1.33)-7\pi G\rho^2-6\pi GR_0r-12.5\,G-3\Bigr\}\ \ge\ \tfrac14\,e^{-n_0(2s+\log2)}.$$

*Proof.* Split $\mathbb C=D_\rho\cup\mathrm{Ann}\cup\mathrm{Out}$, $D_\rho=D(0,\rho)$, $\mathrm{Ann}=D(0,2\sqrt{n_0})\setminus D_\rho$,
$\mathrm{Out}=\{|z|\ge2\sqrt{n_0}\}$, and $X_r=Y_{\rm in}+Y_{\rm ann}+Y_{\rm out}$ accordingly. $|\mathrm{Ann}|\le\pi(4n_0-\rho^2)\le
\pi(7\rho^2+4)$, and $\tilde g\le0$ on $D_\rho\cup\mathrm{Ann}\subset D(0,3\rho)$. We show that each of the following events has
conditional probability $\ge\frac34$ given $\mathcal W$; then their intersection has conditional probability $\ge\frac14$.

(E1) *Inner region.* Let $M_1=\int_{D_\rho}|\tilde g|\ge A_\eta\pi\rho^2$ and $\mu_1=|\tilde g|\mathbb 1_{D_\rho}dm/M_1$. By Lemma 3.2,
(P1) and independence, $\mathbb E[\int|\hat\Phi|^2d\mu_1\mid\mathcal W]=\int(\mathbb E[|\hat P|^2\mid\mathcal W]+p_\ge)d\mu_1\le
2e^{-2s}$; by Markov, $E_1:=\{\int|\hat\Phi|^2d\mu_1\le8e^{-2s}\}$ has conditional probability $\ge\frac34$. On $E_1$, Jensen
gives $\int\tilde u\,d\mu_1\le\frac12\log(8e^{-2s})=-s+\frac32\log2$, so
$Y_{\rm in}=-M_1\int\tilde u\,d\mu_1-\frac\gamma2M_1\ge M_1(s-\frac32\log2-\frac\gamma2)\ge A_\eta\pi\rho^2(s-1.33)$
($\frac32\log2+\frac\gamma2=1.3283$, and $s\ge1.34$).

(E2) *Annulus.* Let $M_2=\int_{\rm Ann}|\tilde g|\le G\pi(7\rho^2+4)$ (if $M_2=0$ there is nothing to prove). As in (E1),
$\mathbb E[\int_{\rm Ann}|\tilde g||\hat\Phi|^2\mid\mathcal W]\le\int_{\rm Ann}|\tilde g|(e^{-2s}p_<+p_\ge)\le M_2$; on
$E_2:=\{\int_{\rm Ann}|\tilde g||\hat\Phi|^2\le4M_2\}$ (conditional probability $\ge\frac34$) Jensen gives
$\int_{\rm Ann}|\tilde g|\tilde u\le M_2\log2$, so $Y_{\rm ann}\ge-(\log2+\frac\gamma2)M_2\ge-0.99\,\pi G(7\rho^2+4)\ge
-7\pi G\rho^2-12.5G$.

(E3) *Outer region.* Condition on $P$ with $(\xi_n)_{n<n_0}\in\mathcal W$; then $\hat\Phi(z)=\hat P(z)+\hat T(z)$ with $\hat P(z)$
fixed and $\hat T(z)\sim N_{\mathbb C}(0,p_\ge(z))$. On Out, $p_<\le e^{-9n_0/8}\le e^{-9/8}<\frac12$ by (P2), so
$p_\ge\ge\frac12$. *Mean:* by Lemma 3.3(a) with $b=\hat P(z)/\sqrt{p_\ge(z)}$,
$|\mathbb E[\tilde u(z)\mid P]+\frac\gamma2|\le\frac12|\log p_\ge(z)|+\frac{|\hat P(z)|^2}{2p_\ge(z)}\le p_<(z)+n_0p_<(z)$
(using $-\log(1-x)\le2x$ for $x\le\frac12$ and Lemma 3.2), hence
$|\mathbb E[Y_{\rm out}\mid P]|\le G(1+n_0)\int_{|z|^2\ge4n_0}e^{-9|z|^2/32}dm=G(1+n_0)\frac{32\pi}9e^{-9n_0/8}\le1$.
*Variance:* by Lemma 3.3(b),(c), $|\operatorname{Cov}(\tilde u(z),\tilde u(w)\mid P)|\le2|\varrho_T(z,w)|$ with
$\varrho_T=\mathbb E\hat T(z)\overline{\hat T(w)}/\sqrt{p_\ge(z)p_\ge(w)}$. Since $\mathbb E\hat T(z)\overline{\hat T(w)}=K(z,w)-
\mathbb E\hat P(z)\overline{\hat P(w)}$, $|K(z,w)|=e^{-|z-w|^2/2}$ and $|\mathbb E\hat P(z)\overline{\hat P(w)}|\le\sqrt{p_<(z)p_<(w)}$,
on Out$^2$: $|\varrho_T|\le2(e^{-|z-w|^2/2}+\sqrt{p_<(z)p_<(w)})$. Therefore
$$V_{\rm out}:=\operatorname{Var}(Y_{\rm out}\mid P)\le4\Bigl[G\cdot2\pi\int|\tilde g|+G^2\Bigl(\int_{\rm Out}\sqrt{p_<}\Bigr)^2\Bigr]
\le8\pi^2G^2R_0^2r^2+4G^2\Bigl(\frac{64\pi}9\Bigr)^2e^{-9n_0/8}\le8\pi^2G^2R_0^2r^2+1 .$$
By Chebyshev, $E_3:=\{Y_{\rm out}\ge-1-2\sqrt{V_{\rm out}}\}$ has conditional probability $\ge\frac34$ given $P$, hence given
$\mathcal W$; on $E_3$, $Y_{\rm out}\ge-1-2(2\sqrt2\pi GR_0r+1)\ge-6\pi GR_0r-3$.

On $\mathcal W\cap E_1\cap E_2\cap E_3$ the three bounds add up to the claim, and
$\mathbb P(\mathcal W\cap E_1\cap E_2\cap E_3)\ge\frac14\mathbb P(\mathcal W)$. $\square$

**Corollary 3.5 (fixed $\lambda$).** [proved] For every $\lambda>0$:
$\limsup_{r\to\infty}r^{-2}\bigl(-\log P_+(r,\lambda)\bigr)\le\frac{4\lambda}{A_\eta}+\eta^2\bigl(3.4+\frac{14G}{A_\eta}\bigr)$ for each
admissible $\eta$, hence $\le\frac{4\lambda}{A_+}$. The same for $P_-$ with $A_-$.

*Proof.* Fix $\eta$ and put $s:=1.34+\frac{7G}{A_\eta}+\frac{2\lambda}{A_\eta\eta^2}$ (independent of $r$). For $r$ large,
$\rho^2=\eta^2r^2\ge\max(8,9s,n_*(G))$ and $\frac{6GR_0}{A_\eta\eta^2r}+\frac{12.5G+3}{\pi A_\eta\eta^2r^2}<0.01$, so the threshold in
Proposition 3.4 exceeds $\pi r^2[A_\eta\eta^2(s-1.34)-7G\eta^2]=2\pi r^2\lambda$. Hence
$-\log P_+(r,\lambda)\le n_0(2s+\log2)+\log4$ with $n_0=\eta^2r^2+O(r)$, and
$\eta^2(2s+\log2)=\frac{4\lambda}{A_\eta}+\eta^2(2.68+\log2+\frac{14G}{A_\eta})$. Let $\eta\to0$. For $P_-$ replace $h$ by $-h$. $\square$

**Corollary 3.6 (growing $\lambda$).** [proved] For every $\delta>0$ there are $\lambda_0,c_0,r_0>0$ (depending on $h,\delta$) such
that $-\log P_\pm(r,\lambda)\le(\frac4{A_\pm}+\delta)r^2\lambda$ whenever $r\ge r_0$ and $\lambda_0\le\lambda\le c_0r^2$.

*Proof.* Let $\epsilon\in(0,\frac1{10}]$ and $\eta$ be such that $\frac4{A_\eta}(1+2\epsilon)(1+\epsilon)^2+\epsilon\le\frac4{A_+}+\delta$.
Take $s=\frac{2\lambda}{A_\eta\eta^2}+s_1$, $s_1=1.35+\frac{7G}{A_\eta}$. If $r\ge r_0$ (so that $\rho^2\ge\max(8,n_*(G),1/\epsilon)$,
$s_1\le\frac{\epsilon^2\rho^2}{18}$ and the two $r$-dependent error terms above are $<0.01$) and $\lambda\le c_0r^2$ with
$c_0=\frac{\epsilon^2A_\eta\eta^4}{36}$, then $s\le\frac{\epsilon^2\rho^2}9$ (so $s\le\rho^2/9$ and $3\rho\sqrt s\le\epsilon\rho^2$),
and Proposition 3.4 gives $X_r>2\pi r^2\lambda$ with probability $\ge\frac14e^{-n_0(2s+\log2)}$, where $n_0\le\rho^2(1+2\epsilon)$.
If moreover $\lambda\ge\lambda_0$ with $\lambda_0$ so large that $s\ge\frac{\log2}{2\epsilon}$, $2s_1\le\frac{2\epsilon\lambda}{A_\eta\eta^2}$
and $\log4\le\epsilon r_0^2\lambda_0$, then
$-\log P_+\le\rho^2(1+2\epsilon)(1+\epsilon)^2\frac{4\lambda}{A_\eta\eta^2}+\epsilon r^2\lambda\le(\frac4{A_+}+\delta)r^2\lambda$. $\square$

**3.7 Gaussian tilt (small $\lambda$).** The well costs at least $\log2$ per suppressed coefficient, which is wasteful for small
$\lambda$. Instead shrink the first $n_0$ coefficients slightly.

**Lemma 3.7 (change of measure).** [standard] If $Q\ll\mathbb P$ and $Q(E)>0$, then
$\log\mathbb P(E)\ge\log Q(E)-\frac{H(Q|\mathbb P)+e^{-1}}{Q(E)}$, $H(Q|\mathbb P)=\mathbb E_Q\log\frac{dQ}{d\mathbb P}$.

*Proof.* Let $\ell=\log\frac{dQ}{d\mathbb P}$. $\mathbb P(E)\ge\mathbb E_Q[e^{-\ell};E]\ge Q(E)\exp(-\mathbb E_Q[\ell;E]/Q(E))$ by
Jensen, and $\mathbb E_Q[\ell;E]\le H(Q|\mathbb P)+\mathbb E_Q[\ell_-]$, $\mathbb E_Q[\ell_-]=\mathbb E_{\mathbb P}[\frac{dQ}{d\mathbb P}
(\log\frac{dQ}{d\mathbb P})_-]\le\sup_{0<x<1}x\log\frac1x=e^{-1}$. $\square$

**Proposition 3.8.** In the setting 3.0 let $0<a\le0.1$, $s:=\log\frac1a$, assume $s\le\rho^2/9$, and let $Q$ be the law under
which the $\xi_n$ are independent, $\xi_n\sim N_{\mathbb C}(0,e^{-2a})$ for $n<n_0$ and $\xi_n\sim N_{\mathbb C}(0,1)$ for $n\ge n_0$. Then
(i) $H(Q|\mathbb P)=n_0(e^{-2a}-1+2a)\le2a^2n_0$;
(ii) $\mathbb E_QX_r\ge A_\eta\pi\rho^2a(1-a^2e^{2a})-23\,Ga\,e^{-81\rho^2/32}$;
(iii) $\operatorname{Var}_QX_r\le\frac{\pi^4e^{2a}}{24}G^2R_0^3r^3\le5\,G^2R_0^3r^3$.

*Proof.* (i) $H(N_{\mathbb C}(0,\sigma^2)|N_{\mathbb C}(0,1))=\sigma^2-1-\log\sigma^2$, and $e^{-x}-1+x\le x^2/2$ for $x\ge0$.
(ii) Under $Q$, $\hat\Phi(z)\sim N_{\mathbb C}(0,\sigma_Q^2(z))$, $\sigma_Q^2=e^{-2a}p_<+p_\ge=1-(1-e^{-2a})p_<\in[e^{-2a},1]$, so
$\mathbb E_QX_r=\frac12\int\tilde g\log\sigma_Q^2\,dm$ (Lemma 3.3(a) with $b=0$). On $D(0,3\rho)$ both factors are $\le0$; on
$D_\rho$, (P1) gives $p_\ge\le a^2$, so $\sigma_Q^2\le e^{-2a}+2a^3$ and $-\log\sigma_Q^2\ge2a(1-a^2e^{2a})$. On $\{|z|\ge3\rho\}$,
$|\log\sigma_Q^2|\le2(1-e^{-2a})p_<\le4ap_<$ and $\int_{|z|\ge3\rho}p_<\le\frac{32\pi}9e^{-81\rho^2/32}$ by (P2).
(iii) Under $Q$ the field $\hat\Phi$ is centred circular Gaussian with covariance
$K_Q(z,w)=e^{-(|z|^2+|w|^2)/2}\sum_n\sigma_n^2(z\bar w)^n/n!$, $\sigma_n^2\in\{e^{-2a},1\}$; orthogonality of $\bar w^n$ in
$L^2(e^{-|w|^2}dm)$ gives $\int|K_Q(z,w)|^2dm(w)=\pi e^{-|z|^2}\sum_n\sigma_n^4|z|^{2n}/n!\le\pi$. By Lemma 3.3(c) and
$\operatorname{Var}\log|N_{\mathbb C}(0,\sigma^2)|=\pi^2/24$: $|\operatorname{Cov}_Q(\tilde u(z),\tilde u(w))|\le\frac{\pi^2}{24}
\frac{|K_Q(z,w)|}{\sigma_Q(z)\sigma_Q(w)}\le\frac{\pi^2}{24}e^{2a}|K_Q(z,w)|$. By Cauchy–Schwarz in $w$,
$\int|K_Q(z,w)||\tilde g(w)|dm(w)\le\sqrt\pi\,\|\tilde g\|_2\le\pi GR_0r$; integrating against $|\tilde g(z)|$
($\|\tilde g\|_1\le\pi GR_0^2r^2$) gives (iii). $\square$

**Corollary 3.9 (small fixed $\lambda$).** [proved] For every admissible $\eta$ and $0<\lambda\le0.04A_\eta\eta^2$:
$\limsup_{r\to\infty}r^{-2}(-\log P_+(r,\lambda))\le\frac{8.21\,\lambda^2}{A_\eta^2\eta^2}$. Same for $P_-$ with $-h$.

*Proof.* Let $0<\epsilon\le0.2$ and choose $a\in(0,0.1]$ with $A_\eta\eta^2a(1-a^2e^{2a})=2\lambda(1+\epsilon)$; this is possible since
$a\mapsto a(1-a^2e^{2a})$ increases on $[0,0.1]$ from $0$ to $0.0988>0.096\ge\frac{2\lambda(1+\epsilon)}{A_\eta\eta^2}$. For $r$ large
($\rho^2\ge\max(8,9\log\frac1a)$), Proposition 3.8 gives $\mathbb E_QX_r\ge2\pi r^2\lambda(1+\epsilon)-23Ga$, so by Chebyshev
$Q\{X_r\le2\pi r^2\lambda\}\le\frac{5G^2R_0^3r^3}{(2\pi r^2\lambda\epsilon-23Ga)^2}\to0$. Lemma 3.7 with $E=\{X_r>2\pi r^2\lambda\}$
gives $\limsup r^{-2}(-\log P_+)\le\lim r^{-2}2a^2n_0=2a^2\eta^2\le\frac{8\lambda^2(1+\epsilon)^2}{(0.9877)^2A_\eta^2\eta^2}$. Let
$\epsilon\to0$. $\square$

Remark 3.10. With the exact formula $\operatorname{Cov}(\log|U|,\log|V|)=\frac14\mathrm{Li}_2(|\varrho|^2)$ for centred circular
Gaussians (Sodin–Tsirelson 2004) one gets $\operatorname{Var}_QX_r=O(r^2)$ and Corollary 3.9 extends to $t=\lambda r\to\infty$;
in that range the Gaussian asymptotics are already known (`NOTE.md` §3), so we do not pursue it. The constant in Corollary 3.9 is
not optimal: the tilt only uses a disc where $\Delta h\le-A_\eta$.

## 4. Consequences (Theorem C)

Recall $\mathbb P\{r|\bar n(r,h)|>t\}=P_+(r,\lambda)+P_-(r,\lambda)$ with $\lambda=t/r$, so
$\max(P_+,P_-)\le\mathbb P\{r|\bar n|>t\}\le2\max(P_+,P_-)$: the two-sided rate is the smaller of the one-sided rates, and
$\max(A_+,A_-)=\|\Delta h\|_\infty=G$. For the $P_-$ statements replace $h$ by $-h$, which swaps $A_+$ and $A_-$.

**Theorem 4.1 ($t\asymp r$: order $r^2$).** [proved] For every $\kappa>0$,
$$0<c_\pm(\kappa):=\liminf_{r\to\infty}\frac{-\log\mathbb P\{\pm r\bar n(r,h)>\kappa r\}}{r^2}\le
\limsup_{r\to\infty}\frac{-\log\mathbb P\{\pm r\bar n(r,h)>\kappa r\}}{r^2}=:C_\pm(\kappa)<\infty ,$$
with, for $\kappa\le1.68R_0^2G$, $c_\pm(\kappa)\ge\frac{\pi\kappa^2}{3.36R_0^2G^2\max(9,\,2\log(144R_0^4G^2/\kappa^2))}$ (Cor. 2.6);
for $\kappa\ge2.2R_0^2G$, $c_\pm(\kappa)\ge\frac{\pi\kappa}{9G}$ (Cor. 2.6); $C_\pm(\kappa)\le\frac{4\kappa}{A_\pm}$ for all $\kappa$
(Cor. 3.5); $C_\pm(\kappa)\le\frac{8.21\kappa^2}{A_{\pm,\eta}^2\eta^2}$ for $\kappa\le0.04A_{\pm,\eta}\eta^2$ (Cor. 3.9; $A_{\pm,\eta}$
is $A_\eta$ for $\pm h$). Moreover $\lim_{\kappa\to\infty}c_\pm(\kappa)/\kappa=\lim_{\kappa\to\infty}C_\pm(\kappa)/\kappa=4/A_\pm$
[the lower limit conditional on Lemma 2.3(2); unconditionally $\liminf_\kappa c_\pm(\kappa)/\kappa\ge\frac{4\pi}{3.17A_\pm}$].
So $\log\mathbb P\{r|\bar n(r,h)|>t\}\asymp-r^2$ for $t\asymp r$, with an $h$-dependent constant that is $\asymp\kappa^2$ up to a
factor $\log(1/\kappa)$ as $\kappa\to0$ and $\sim4\kappa/\|\Delta h\|_\infty$ as $\kappa\to\infty$.

*Proof.* Combine Corollaries 2.5, 2.6, 3.5, 3.9 with $\lambda=\kappa$. For the limits as $\kappa\to\infty$: Corollary 2.5 gives
$c_\pm(\kappa)\ge(\frac4{A_\pm}-\delta)\kappa$ for $\kappa\ge\lambda_1(\delta)$. $\square$

**Theorem 4.2 ($r\ll t\ll r^3$: sharp asymptotics).** [proved; the sharp constant in the upper bound on probabilities is
conditional on Lemma 2.3(2), unconditionally within the factor $0.991$] If $t=t(r)$ with $t/r\to\infty$ and $t/r^3\to0$, then
$$\log\mathbb P\{\pm r\bar n(r,h)>t\}=-(1+o(1))\frac{4\,rt}{A_\pm},\qquad
\log\mathbb P\{r|\bar n(r,h)|>t\}=-(1+o(1))\frac{4\,rt}{\|\Delta h\|_\infty}.$$

*Proof.* $\lambda=t/r\to\infty$, $\lambda/r^2\to0$ and $r^2\lambda=rt$. Given $\delta>0$, Corollary 2.5 gives
$-\log P_\pm\ge(\frac4{A_\pm}-\delta)rt$ once $\lambda\ge\lambda_1(\delta)$, and Corollary 3.6 gives
$-\log P_\pm\le(\frac4{A_\pm}+\delta)rt$ once $r\ge r_0$ and $\lambda_0\le\lambda\le c_0r^2$. $\square$

At the upper end, for $t=cr^3$ with $0<c\le c_0(\delta)$, the same two corollaries give
$(\frac4{A_\pm}-\delta)cr^4\le-\log\mathbb P\{\pm r\bar n>cr^3\}\le(\frac4{A_\pm}+\delta)cr^4$ for large $r$ [proved]: order $r^4$
for small $c$.

**Proposition 4.3 (exponential moments at speed $r^2$).** Let $\Lambda_r(\theta)=\log\mathbb Ee^{\theta r^2\bar n(r,h)}$, $\theta>0$.
(i) [proved] If $\theta<\frac{4\pi}{3.17A_+}$ (unconditionally), or $\theta<\frac4{A_+}$ (conditional on Lemma 2.3(2)), then
$\Lambda_r(\theta)\le C(h,\theta)(r+1)^2$ for all $r>0$. (ii) [proved] If $\theta>\frac4{A_+}$, then
$\Lambda_r(\theta)\ge c(h,\theta)r^4$ for all large $r$.

*Proof.* (i) $\theta r^2\bar n=\frac\theta{2\pi}X_r$. Choose $L^2\in[3.17,\frac{4\pi}{\theta A_+})$ (resp. $L^2\in(\pi,\frac{4\pi}{\theta A_+})$),
so $\frac\theta{2\pi}<\frac2{L^2A_+}$, and apply Theorem 2.4: $\Lambda_r(\theta)\le N_r\kappa(L,\frac\theta{2\pi})$.
(ii) Let $\delta=\frac12(\theta-\frac4{A_+})$ and $c_0,\lambda_0,r_0$ as in Corollary 3.6; for $r\ge r_0$ with $c_0r^2\ge\lambda_0$,
$\Lambda_r(\theta)\ge\theta r^2\cdot c_0r^2+\log P_+(r,c_0r^2)\ge(\theta-\frac4{A_+}-\delta)c_0r^4=\delta c_0r^4$. $\square$

So the speed-$r^2$ cumulant generating function has a threshold at $\theta=4/A_+$, matching the linear slope of
Theorem 4.2; no Gärtner–Ellis argument at speed $r^2$ can give a rate function with superlinear growth.

**Corollary 4.4 (Gaussian asymptotics fail at $t\asymp r$).** [proved] In the survey normalization (`NOTE.md` §3), Tsirelson's
asymptotics $\log\mathbb P\{r\bar n>t\sigma\|\Delta h\|_2\}=-(\frac12+o(1))t^2$, $\sigma^2=\zeta(3)/(16\pi)$, fail along $t=Kr$
for every $K>\frac{8\sigma\|\Delta h\|_2}{A_+}$: there,
$\limsup_r r^{-2}(-\log\mathbb P\{r\bar n>Kr\sigma\|\Delta h\|_2\})\le\frac{4K\sigma\|\Delta h\|_2}{A_+}<\frac{K^2}2$.

*Proof.* Corollary 3.5 with $\lambda=K\sigma\|\Delta h\|_2$. $\square$

For small $K$ Theorem 4.1 is consistent with the Gaussian value $\frac{K^2}2$ (our bounds are $\gtrsim K^2/\log(1/K)$ and
$\lesssim K^2$); whether the Gaussian constant persists for small fixed $K$ is open.

**Remark 4.5 (regime $t\gg r^3$).** [conditional on Krishnapur's overcrowding theorem, `NOTE.md` §3] Theorem 2.4 still gives
$-\log P_\pm(r,\lambda)\ge(\frac4{A_\pm}-\delta)r^2\lambda$ for all $\lambda\ge\lambda_1$, but this is not sharp when $\lambda\gg r^2$:
since $|n(r,h)|\le\|h\|_\infty\,n(R_0r)$ and $|\mathbb En(r,h)|\le\frac{r^2}\pi\|h\|_1$, the event $\{\pm\bar n>\lambda\}$ forces
$n(R_0r)>(\lambda-\frac{r^2}\pi\|h\|_1)/\|h\|_\infty$; for $\lambda=r^\beta$, $\beta>2$, and any $\beta'<\beta$, Krishnapur's theorem
(with monotonicity in the threshold) gives $-\log P_\pm(r,r^\beta)\ge r^{2\beta'}$ for large $r$, i.e.
$-\log P_\pm\ge\lambda^{2-o(1)}\gg r^2\lambda$. A matching lower bound on the probabilities in this regime is not proved here.
For the lower tail with $h\ge0$, $P_-(r,\lambda)=0$ once $\lambda\ge\frac{r^2}\pi\int h$.

## 5. What remains open (C8)

1. *Existence and value of the rate function for fixed $\kappa$.* We have $c_\pm(\kappa)\le C_\pm(\kappa)$ with explicit bounds
   but not $c_\pm=C_\pm$. Heuristically (`NOTE.md` §4(B)) the cost of lowering $\log|\hat F|$ by a profile $\psi\ge0$ is about
   $\frac2\pi\int\psi$ for deep wells and about $\frac{2}{\pi\zeta(3)}\int\psi^2$ in the Gaussian regime; a rigorous variational
   formula would need a large deviation principle for $\log|\hat F|$ at speed $r^2$ interpolating between the two mechanisms of
   §3.
2. *Small $\kappa$.* The factor $\log(1/\kappa)$ between Cor. 2.6 and Cor. 3.9 comes from Jensen over a cell of side
   $L\approx\sqrt{2\log(1/\kappa)}$, which inflates the variance proxy by $L^2$. Removing it (and identifying the constant with the
   Gaussian value $\frac{8\pi\kappa^2}{\zeta(3)\|\Delta h\|_2^2}$, `NOTE.md` §3) needs a sharper decoupling.
3. *$t=cr^3$ with large $c$, and $t\gg r^3$.* Lower bounds on the probabilities (an overcrowding construction near the maximum
   of $\pm h$) and the sharp constants are not done.
4. *Unconditional sharp slope.* The constant $4/A_\pm$ in the upper bound on probabilities uses the Seip–Wallstén
   interpolation theorem to take $L^2\downarrow\pi$; Gershgorin alone stops at $L^2=3.1663$ (factor $0.991$).

## 6. Numerical evidence (not part of any proof)

`code_A/constants.py` (mpmath, 30 digits) [numerical]: $\epsilon_L=\vartheta(L^2/2)^2-1$ equals $1.01497$ at $L^2=\pi$, $0.99777$
at $L^2=3.17$, $0.97998$ at $L^2=3.2$, $0.61631$ at $L^2=4$, $0.044930$ at $L^2=9$; the Gershgorin threshold $\epsilon_L=1$ is
$L^2=3.1662866$. $\sup_b\operatorname{Var}\log|b+\zeta|=0.41123=\pi^2/24$ at $b=0$ (values $0.34397$ at $|b|=1$, $0.00503$ at
$|b|=10$). $\max_{|x|\le1/2}\phi(x)/x^2=1.135$. These confirm that the constants used in §2–§3 ($\epsilon_L<1$ for $L^2\ge3.17$,
$\epsilon_3\le0.045$, $\operatorname{Var}\le2$, $\phi(x)\le\zeta(2)x^2$) are valid, with room to spare except for $\epsilon_L$ near
the threshold.

`code_A/well_check.py` (Monte Carlo, 400 samples per row, Taylor series truncated at degree 259, grid step $0.25$ on $D_\rho$)
[numerical]: average of $\log|\hat\Phi|$ over $D_\rho$.

| $\rho$, $s$, $n_0$, $a$ | well (given $\mathcal W$) | freq. of E1 | tilt ($Q$) | untilted |
|---|---|---|---|---|
| $3,\ 1,\ 18,\ 0.1$ | $-1.629$ (sd $0.12$) | $1.000$ | $-0.396$ | $-0.291$ |
| $4,\ 1.5,\ 31,\ 0.1$ | $-2.131$ (sd $0.08$) | $1.000$ | $-0.385$ | $-0.290$ |
| $5,\ 2,\ 47,\ 0.05$ | $-2.625$ (sd $0.07$) | $1.000$ | $-0.340$ | $-0.296$ |

The well value is $\approx-s-\frac\gamma2-\frac12\log2$ (the conditioned coefficients have $\mathbb E[|\xi|^2\mid\mathcal W]\approx
e^{-2s}/2$), below the bound $-s+\frac32\log2$ used in (E1); the tilted value matches $-a-\frac\gamma2$ and the untilted one
$-\frac\gamma2=-0.2886$.

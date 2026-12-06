# Blind reconstruction: asymptotic normality of GEF linear statistics (Hölder, Lipschitz, $L^p$)

**Role:** blind reconstructor. **Level:** 1 (only the original hypotheses and claimed conclusions were given).
**Phase 1** below was written *before* opening any other file in `targets/gef-normality/`. The only sources read
were `targets/ROLES.md`, the TeX of Nazarov–Sodin, "Fluctuations in random complex zeroes: asymptotic normality
revisited" (IMRN 2011; `data/src/P064`, cited as **[NS-IMRN]**), and Nazarov–Sodin, "Correlation functions for random
complex zeroes: strong clustering and local universality" (CMP 2012; `data/src/P063`, cited as **[NS-CMP]**).

**Phase-1 outcome:** all three claims are true. Independent proofs follow. The key step is Theorem A, a cumulant bound
$|\kappa_k(n(H))|\le C_k\,\varepsilon(H)^{k-2}\operatorname{Var} n(H)$, with $\varepsilon(H)$ a "local amplitude" of $H$.
Theorem A implies (Q2) at once. (Q1) needs one extra case ($\Delta h\in L^2$), which (Q2) does not cover. The bounded
and $L^p$ versions follow from Theorem A plus truncation.

---

## 0. Setting and notation

* $F(z)=\sum_{n\ge0}\zeta_n z^n/\sqrt{n!}$ is the GEF; $F^*(z)=e^{-|z|^2/2}F(z)$; $U(x)=\log|F^*(x)|$.
  The zero set $\mathcal Z_F$ is a.s. simple and locally finite, with first intensity $\rho_1\equiv 1/\pi$.
* For a real, bounded, Borel, compactly supported $H$ put $n(H)=\sum_{a\in\mathcal Z_F}H(a)$ (all moments are finite,
  because the $k$-point functions are bounded, see (C) below). Then $n(R,h)=n(h(\cdot/R))$ and $\sigma(R,h)^2=\operatorname{Var}n(R,h)$.
* $\kappa(X_1,\dots,X_k)$ is the joint cumulant, $\kappa_k(X)=\kappa(X,\dots,X)$, and
  $\Lambda_k(f_1,\dots,f_k):=\kappa\big(n(f_1),\dots,n(f_k)\big)$. This is a symmetric $k$-linear form. For $k\ge2$
  it does not change if each $n(f_i)$ is replaced by $n(f_i)-\mathbb E n(f_i)$.
* Fix once and for all a **radial** $\chi\in C_0^\infty(\mathbb R^2)$, $\operatorname{supp}\chi\subset D(0,1)$, $\int\chi=1$.
  For bounded compactly supported $H$ set
  $$H_L:=H*\chi\in C_0^\infty,\qquad H_H:=H-H_L,$$
  $$\varepsilon(H):=\|H_H\|_\infty+\|D^2H_L\|_\infty,\qquad B(H)^2:=\|H_H\|_{2}^2+\|\Delta H_L\|_{2}^2 ,$$
  where $D^2$ is the Hessian with the operator norm and all norms are over $\mathbb R^2$ with area measure $dA$.
  Since $\Delta$ is the trace of $D^2$, $\|\Delta H_L\|_\infty\le 2\|D^2H_L\|_\infty$.
* $\operatorname{diam}(z_1,\dots,z_k)=\max_{i,j}|z_i-z_j|$. $\Pi(k)$ is the set of partitions of $[k]=\{1,\dots,k\}$.
  For $\gamma\in\Pi(k)$ with blocks $B_1,\dots,B_j$, the map $\iota_\gamma:\mathbb C^j\to\mathbb C^k$ is the diagonal embedding $(\iota_\gamma w)_i=w_s$ for $i\in B_s$.

## 1. Cited inputs (exact form used)

**(V) Variance formula** [NS-IMRN, Thm 2.1]. For real $H\in L^1\cap L^2(\mathbb R^2)$:
$\operatorname{Var}n(H)=\int|\widehat H(\lambda)|^2M(\lambda)\,dA(\lambda)$ with
$M(\lambda)=\pi^3|\lambda|^4\sum_{\alpha\ge1}\alpha^{-3}e^{-\pi^2|\lambda|^2/\alpha}$ and $\widehat H(\lambda)=\int H(x)e^{-2\pi i\langle\lambda,x\rangle}dA(x)$.
I re-checked the following directly. There are absolute constants $0<m_0\le m_1$ with
$m_0\min(|\lambda|^4,1)\le M(\lambda)\le m_1\min(|\lambda|^4,1)$, and $M(\lambda)/|\lambda|^4\to\pi^3\zeta(3)$ as $\lambda\to0$.
(For $|\lambda|\le1$ the series lies in $[e^{-\pi^2},\zeta(3)]$. For $|\lambda|\ge1$ it is $\asymp(\pi^2|\lambda|^2)^{-2}$, so $M\asymp 1/\pi$.)
By scaling, $\sigma(R,h)^2=R^2\int|\widehat h(\lambda)|^2M(\lambda/R)\,dA(\lambda)$.

*Consequence V1.* $B(H)^2\le C_\chi\operatorname{Var}n(H)$. Indeed $\widehat{H_H}=(1-\widehat\chi)\widehat H$ and
$|1-\widehat\chi(\lambda)|\le C\min(|\lambda|^2,1)$, since $\chi$ is radial, so $\widehat\chi(0)=1$ and $\nabla\widehat\chi(0)=0$.
Also $\widehat{\Delta H_L}=-4\pi^2|\lambda|^2\widehat\chi\widehat H$, and $|\lambda|^4|\widehat\chi(\lambda)|^2\le C\min(|\lambda|^4,1)$ because $\widehat\chi$ is Schwartz.
*Consequence V2.* $\operatorname{Var}n(H)\le m_1\|H\|_2^2$.
*Consequence V3.* $\|D^2f\|_{L^2}\le\|\Delta f\|_{L^2}$ for $f\in C_0^\infty$, since $|D^2f|^2\le\sum_{ij}|\partial_{ij}f|^2$ and $\sum_{ij}\lambda_i^2\lambda_j^2=|\lambda|^4$.

**(P) Potential representation.** A.s. $\Delta\log|F|=2\pi\sum_a\delta_a$ in $\mathcal D'$ and $\Delta(|x|^2/2)=2$. So
$\frac1{2\pi}\Delta U=n_F-\frac1\pi dA$, and for $f\in C^2_0$, a.s.
$$n(f)-\mathbb E n(f)=\frac1{2\pi}\int\Delta f\,U\,dA .$$
For every $w$, $T_wF(z)=F(z+w)e^{-z\bar w-|w|^2/2}$ is again a GEF and $|T_wF(z)|e^{-|z|^2/2}=|F^*(z+w)|$.
So $(|F^*(x)|)_x$ is **stationary**. Each $F^*(x)$ is a standard complex Gaussian, and
$r(x,y):=\mathbb E F^*(x)\overline{F^*(y)}=e^{i\operatorname{Im}(x\bar y)}e^{-|x-y|^2/2}$.

**(C) $k$-point functions** [NS-CMP, Thms 1.3, 1.4 and Claims 4.1–4.3]. The $k$-point functions $\rho_k$ of $\mathcal Z_F$ are
bounded on $\mathbb C^k$ (Thm 1.3). They cluster at Gaussian rate (Thm 1.4: $|\rho(Z)-\rho(Z_I)\rho(Z_J)|\le C_ke^{-\frac12(d-\Delta_k)^2}$ for $d=d(Z_I,Z_J)\ge2\Delta_k$; for smaller $d$ use boundedness).
Hence the hypotheses of [NS-CMP, Claim 4.1] hold with a fast-decreasing $\phi$, and the truncated (Ursell) functions satisfy
$|\rho_j^T(w)|\le C_j\tilde\phi(c_j\operatorname{diam}w)$. They are symmetric and translation invariant.
The dyadic-shell proof of [NS-CMP, Claim 4.2], run with the extra weight $(1+\operatorname{diam}w)^m$ (allowed because $\phi$ decays faster than any power), gives for all $j\ge1$, $m\ge0$:
$$A_{j,m}:=\sup_{w_j}\int_{\mathbb C^{j-1}}(1+\operatorname{diam}w)^m|\rho_j^T(w)|\,dA(w_1)\cdots dA(w_{j-1})<\infty .$$
Cumulant formula [NS-CMP, Claim 4.3]: for bounded Borel compactly supported $H$,
$\kappa_k(n(H))=\sum_{\gamma\in\Pi(k)}\int\prod_{B\in\gamma}H(w_B)^{|B|}\rho^T_{|\gamma|}(w)\,dw$.

**(MM) Method of moments.** Suppose the $X_R$ have all moments finite, $\kappa_1(X_R)\to0$, $\kappa_2(X_R)\to1$ and
$\kappa_k(X_R)\to0$ for every $k\ge3$. Then all moments converge to the Gaussian ones (moments are polynomials in cumulants).
The normal law is determined by its moments, so $X_R\Rightarrow N(0,1)$.

**(GI) Gaussian interpolation (standard; proof sketched).** Let $\zeta^0,\zeta^1$ be independent centred circular complex
Gaussian vectors in $\mathbb C^n$ with covariances $\Gamma^0,\Gamma^1$, and put $\zeta^{(t)}=\sqrt{1-t}\,\zeta^0+\sqrt t\,\zeta^1$, whose covariance is $(1-t)\Gamma^0+t\Gamma^1$.
Let $\Phi\in C^2(\mathbb C^n;\mathbb R)$ have derivatives of order $\le2$ of polynomial growth. Then on $(0,1)$
$$\tfrac{d}{dt}\mathbb E\Phi(\zeta^{(t)})=\sum_{l,m}(\Gamma^1-\Gamma^0)_{lm}\,\mathbb E\big[\partial_{\zeta_l}\partial_{\bar\zeta_m}\Phi(\zeta^{(t)})\big],$$
and $t\mapsto\mathbb E\Phi(\zeta^{(t)})$ is continuous on $[0,1]$. *Proof.* Differentiate under $\mathbb E$ (dominated convergence).
Then apply complex Gaussian integration by parts $\mathbb E[Z_l\Psi(Z)]=\sum_m\mathbb E[Z_l\bar Z_m]\,\mathbb E[\partial_{\bar Z_m}\Psi(Z)]$, valid for circular $Z$ since $\mathbb E Z_lZ_m=0$, to $\zeta^0$ and $\zeta^1$ separately. Finally use Hermitian symmetry to combine the conjugate terms. $\square$

## 2. Lemma 1: joint cumulants of the log-potential decay like Gaussians

For pairwise distinct $x_1,\dots,x_k$ let $K_k(x):=\kappa\big(U(x_1),\dots,U(x_k)\big)$. $K_k$ is continuous: each $F^*(x^0_l)\neq0$ a.s., and moments are uniformly integrable by Step 0 below.

**Lemma 1.** For each $k\ge2$ there is $C_k$ such that $|K_k(x)|\le C_k\exp\!\big(-\operatorname{diam}(x)^2/(2(k-1)^2)\big)$.
Consequently, for $a\neq b$,
$\int_{\mathbb C^{k-2}}|K_k(x)|\prod_{l\ne a,b}dA(x_l)\le C'_k e^{-|x_a-x_b|^2/(4(k-1)^2)}=:\Phi_K(x_a-x_b)$, and $\Phi_K\in L^1$.

*Proof.* Write $\zeta_l=F^*(x_l)$ and $m(S)=\mathbb E\prod_{l\in S}\log|\zeta_l|$, with $m(\emptyset)=1$.

*Step 0 (uniform moments).* By Hölder's inequality, $|m(S)|\le \mathbb E|\log|\zeta||^{|S|}=:a_{|S|}<\infty$. This bound is uniform, even for nearly coincident points.

*Step 1 (decoupling).* Let $[k]=I\sqcup J$ with $I,J\ne\emptyset$ and $|r_{ij}|\le\frac12$ for all $i\in I$, $j\in J$, where $r_{ij}=\mathbb E\zeta_i\bar\zeta_j$. Claim: for all $S$,
$|m(S)-m(S\cap I)m(S\cap J)|\le b_k\sum_{i\in I,j\in J}|r_{ij}|$.
Let $\Gamma=(r_{lm})$. Let $\Gamma^0$ agree with $\Gamma$ on $I\times I$ and $J\times J$ and vanish elsewhere. $\Gamma^0$ is the covariance of $(\zeta_I,\zeta'_J)$ with $\zeta'_J$ an independent copy, so it is PSD. Apply (GI) with $\Gamma^1=\Gamma$.
For $\eta\in(0,1]$ take $f_\eta(\zeta)=\frac12\log(|\zeta|^2+\eta^2)$ and $\Phi_\eta=\prod_{l\in S}f_\eta(\zeta_l)$.
Then $|f_\eta(\zeta)|\le g(\zeta):=|\log|\zeta||+\log(1+|\zeta|)$ and $|\partial f_\eta(\zeta)|=|\bar\partial f_\eta(\zeta)|\le 1/(2|\zeta|)$.
Since $\Gamma-\Gamma^0$ vanishes on the diagonal blocks, only mixed derivatives with $l\in I\cap S$, $m\in J\cap S$ (or the reverse) appear. Each equals $\partial f_\eta(\zeta_l)\,\bar\partial f_\eta(\zeta_m)\prod_{s\in S\setminus\{l,m\}}f_\eta(\zeta_s)$.
Under $\Gamma(t)$ the pair $(\zeta_i^{(t)},\zeta_j^{(t)})$ with $i\in I$, $j\in J$ has covariance $\begin{pmatrix}1&tr_{ij}\\ t\bar r_{ij}&1\end{pmatrix}$ and $|tr_{ij}|\le\frac12$. Its density is therefore $\le\frac{4}{3\pi^2}e^{-\frac23(|u|^2+|v|^2)}$, so $\mathbb E\big[|\zeta_i^{(t)}|^{-3/2}|\zeta_j^{(t)}|^{-3/2}\big]\le c_1<\infty$.
Hölder with exponents $(3/2,3)$, and generalized Hölder with all $\zeta_s^{(t)}$ standard (the diagonal of $\Gamma(t)$ is 1), give
$\mathbb E\big|\partial_{\zeta_i}\partial_{\bar\zeta_j}\Phi_\eta(\zeta^{(t)})\big|\le\frac14c_1^{2/3}\big(\mathbb E\, g(\zeta)^{3(k-2)}\big)^{1/3}=:c_2(k)$, uniformly in $t$ and $\eta$.
Hence $|\mathbb E\Phi_\eta(\zeta^{(1)})-\mathbb E\Phi_\eta(\zeta^{(0)})|\le 2c_2(k)\sum_{I\times J}|r_{ij}|$.
Here $\zeta^{(1)}\overset d=\zeta$, and under $\Gamma^0$ the $I$- and $J$-parts are independent with the true marginals. Let $\eta\downarrow0$, using dominated convergence by $\prod g(\zeta_l)$. This proves the claim with $b_k=2c_2(k)$.

*Step 2 (moments to cumulants).* $K_k=P_k\big((m(S))_S\big)$, where $P_k(m)=\sum_{\pi\in\Pi(k)}(-1)^{|\pi|-1}(|\pi|-1)!\prod_{B\in\pi}m(B)$.
The family $m'(S):=m(S\cap I)m(S\cap J)$ is the moment family of a vector whose $I$- and $J$-parts are independent, so $P_k(m')=0$. Both families lie in a fixed box, and $P_k$ is Lipschitz there with constant $L_k$. So
$|K_k(x)|\le L_kb_k\sum_{I\times J}|r_{ij}|\le L_kb_kk^2e^{-d(X_I,X_J)^2/2}$, because $|r_{ij}|=e^{-|x_i-x_j|^2/2}$.

*Step 3 (geometry).* Let $D=\operatorname{diam}(x)$. Join $x_i,x_j$ when $|x_i-x_j|<D/(k-1)$. If this graph were connected, all distances would be $<D$, which is impossible. So some component $I$ has $d(X_I,X_J)\ge D/(k-1)$.
If $D/(k-1)\ge\sqrt{2\log2}$, Step 2 applies. Otherwise $|K_k|\le\max|P_k|\le 2\max|P_k|\,e^{-D^2/(2(k-1)^2)}$.
For the consequence, $e^{-D^2/(2(k-1)^2)}\le e^{-|x_a-x_b|^2/(4(k-1)^2)}\prod_{l\neq a,b}e^{-|x_l-x_a|^2/(4(k-1)^2(k-2))}$, because $D\ge|x_l-x_a|$ for every $l$. $\square$

## 3. Lemma 2: the cumulant measure of the zeros, its decay, and two sum rules

Define the signed, locally finite measure on $\mathbb C^k$
$$\kappa_k^\mu:=\sum_{\gamma\in\Pi(k)}(\iota_\gamma)_*\big(\rho^T_{|\gamma|}(w)\,dA^{|\gamma|}(w)\big).$$
It is well defined because $\rho^T$ is symmetric, and it includes all diagonal ("self-interaction") parts.

**Lemma 2(a) (representation).** For bounded Borel compactly supported real $f_1,\dots,f_k$:
$\Lambda_k(f_1,\dots,f_k)=\int f_1(z_1)\cdots f_k(z_k)\,d\kappa_k^\mu(z)$, and the integral converges absolutely.

*Proof.* Both sides are symmetric $k$-linear forms. They agree on the diagonal $f_1=\dots=f_k=h$ by the cumulant formula in (C). A symmetric $k$-linear form is determined by its diagonal (polarization: $\Lambda(f_1,\dots,f_k)=\frac1{k!}\sum_{S\subseteq[k]}(-1)^{k-|S|}\Lambda(f_S,\dots,f_S)$ with $f_S=\sum_{i\in S}f_i$). Absolute convergence follows from (b) below. $\square$

**Lemma 2(b) (decay).** Fix $k\ge2$ and $m\ge0$.
(i) For every index $b$ and Borel $G\ge0$: $\int(1+\operatorname{diam}z)^mG(z_b)\,d|\kappa_k^\mu|(z)\le D_{k,m}\int G\,dA$.
(ii) For $a\ne b$ there are $c_0=c_0(k,m)$ and $0\le\Phi=\Phi_{k,m}\in L^1(\mathbb C)$ such that for all Borel $F\ge0$ on $\mathbb C^2$
$$\int(1+\operatorname{diam}z)^mF(z_a,z_b)\,d|\kappa_k^\mu|\le c_0\!\int\! F(v,v)\,dA(v)+\iint F(u,v)\Phi(u-v)\,dA(u)dA(v).$$
With the extra weight $|z_a-z_b|^2$ the diagonal term disappears: $\int(1+\operatorname{diam}z)^m|z_a-z_b|^2F(z_a,z_b)\,d|\kappa_k^\mu|\le\iint F(u,v)\Phi(u-v)$.

*Proof.* We have $|\kappa_k^\mu|\le\sum_\gamma(\iota_\gamma)_*(|\rho^T_{|\gamma|}|dA)$ and $\operatorname{diam}\iota_\gamma(w)=\operatorname{diam}w$. Bound (i), with $D_{k,m}=\sum_\gamma A_{|\gamma|,m}$, follows from Fubini, symmetry and the definition of $A_{j,m}$.
For (ii): if $a,b$ lie in the same block of $\gamma$, the contribution is $\le A_{|\gamma|,m}\int F(v,v)$, and it is $0$ under the weight $|z_a-z_b|^2$.
If they lie in different blocks $s\ne s'$, the contribution is $\iint F(u,v)\Phi_\gamma(u-v)$. Here $\Phi_\gamma(u-v)=\int(1+\operatorname{diam}w)^m|\rho^T(w)|\prod_{r\ne s,s'}dw_r$ with $w_s=u$, $w_{s'}=v$; it depends only on $u-v$ by translation invariance, and $\|\Phi_\gamma\|_1\le A_{|\gamma|,m}$.
Finally $|z_a-z_b|^2\le\operatorname{diam}^2$, so the weighted version follows by replacing $m$ with $m+2$. $\square$

**Lemma 2(c) (sum rules: charge neutrality and vanishing dipole).** Let $k\ge2$, $i\neq b$ indices, $K\subset\mathbb C$ compact, $m\ge0$.
Let $\Psi$ be a Borel function of $z_{-i}=(z_j)_{j\ne i}$ with $|\Psi(z_{-i})|\le C(1+\operatorname{diam}z_{-i})^m\mathbf 1_K(z_b)$. Then for $q(z)\in\{1,\operatorname{Re}z,\operatorname{Im}z\}$,
$$\int q(z_i)\,\Psi(z_{-i})\,d\kappa_k^\mu(z)=0\qquad\text{(absolutely convergent).}$$

*Proof.* Absolute convergence: $|q(z_i)|\le C_K(1+\operatorname{diam}z)$ when $z_b\in K$; then apply (b)(i).

*Step 1: $\Psi=\otimes_{j\ne i}f_j$ with $f_j\in C_0^2$, $\operatorname{supp}f_j\subset D(0,\rho)$.*
Let $\eta\in C_0^\infty$, $0\le\eta\le1$, $\eta=1$ on $D(0,1)$, $\operatorname{supp}\eta\subset D(0,2)$, and $\eta_T=\eta(\cdot/T)$.
Then $q\eta_T\in C_0^\infty$. By (a), and by (P) with Fubini (justified by Step 0 of Lemma 1),
$$\int(q\eta_T)(z_i)\Psi\,d\kappa_k^\mu=\Lambda_k(q\eta_T,(f_j))=(2\pi)^{-k}\!\int\Delta(q\eta_T)(x_i)\prod_{j\ne i}\Delta f_j(x_j)\,K_k(x)\,dx .$$
Since $\Delta q=0$, $\Delta(q\eta_T)=q\Delta\eta_T+2\nabla q\cdot\nabla\eta_T$ is supported in $\{T\le|x_i|\le2T\}$ and is $O(1/T)$ there. On that support $\operatorname{diam}x\ge T-\rho$, so by Lemma 1 the right side is $O\big(T\,e^{-(T-\rho)^2/(2(k-1)^2)}\big)\to0$. The left side tends to $\int q(z_i)\Psi\,d\kappa_k^\mu$ by dominated convergence.

*Step 2: $\Psi\in C_c(\mathbb C^{k-1})$.* Take $\operatorname{supp}\Psi\subset Q_0^{k-1}$ with $Q_0\Subset Q_1$ squares, and $\theta\in C_0^\infty$, $0\le\theta\le1$, $\theta=1$ on $Q_0$, $\operatorname{supp}\theta\subset Q_1$.
Stone–Weierstrass gives polynomials $P_n$ with $\sup_{Q_1^{k-1}}|\Psi-P_n|\le1/n$. Then $\Psi_n:=P_n\prod_{j\ne i}\theta(z_j)$ is a finite sum of products of $C_0^\infty$ functions, is supported in $Q_1^{k-1}$, and satisfies $\|\Psi-\Psi_n\|_\infty\le1/n$ (where $\prod\theta\ne1$ we have $\Psi=0$).
Apply Step 1 to each product and use dominated convergence.

*Step 3.* So the locally finite signed measure $E\mapsto\int q(z_i)\mathbf 1_E(z_{-i})\,d\kappa_k^\mu$ on $\mathbb C^{k-1}$ annihilates $C_c$, hence vanishes. The identity therefore holds for bounded Borel $\Psi$ with bounded support.

*Step 4.* For general $\Psi$, apply Step 3 to $\Psi\mathbf 1_{\{\operatorname{diam}z_{-i}\le T\}}$, which is bounded with bounded support since $z_b\in K$. Let $T\to\infty$ by dominated convergence. $\square$

*Remark.* For $k=2$, Lemma 2(c) says $\int\rho_2^T(z,w)dA(z)=-\rho_1$ (perfect screening) and $\int(z-w)\rho_2^T(z,w)\,dA(z)=0$. For $k=3$ it gives $\int\rho_3^T(z_1,z_2,z_3)dA(z_1)=-2\rho_2^T(z_2,z_3)$. These are the familiar one-component-plasma sum rules; here they follow from $\frac1{2\pi}\Delta U=n_F-\frac1\pi$ together with Lemma 1. The **dipole** rule ($q$ linear) is essential below.

## 4. Theorem A (the cumulant bound)

**Theorem A.** For each $k\ge3$ there is $C_k$, depending only on $k$ and $\chi$, such that for every real, bounded, Borel, compactly supported $H$:
$$|\kappa_k(n(H))|\le C_k\,\varepsilon(H)^{k-2}\,B(H)^2\le C_kC_\chi\,\varepsilon(H)^{k-2}\operatorname{Var}n(H).$$

*Proof.* Write $\varepsilon=\varepsilon(H)$ and $R(z,w):=H_L(z)-H_L(w)-\nabla H_L(w)\cdot(z-w)$. By Taylor's formula with integral remainder,
$$|R(z,w)|\le\tfrac12\varepsilon|z-w|^2,\qquad |R(z,w)|\le|z-w|^2\,G(z,w),\quad G(z,w):=\int_0^1|D^2H_L(w+t(z-w))|\,dt .$$
Also $\|H_H\|_\infty\le\varepsilon$ and $\|\Delta H_L\|_\infty\le2\varepsilon$. Note that $H_H$ is bounded Borel and supported in $\operatorname{supp}H+\overline{D(0,1)}$, which is compact.
By multilinearity and symmetry, $\kappa_k(n(H))=\sum_{l=0}^k\binom kl\Lambda_k(H_L^{\times(k-l)},H_H^{\times l})$. We bound each term by $C_k\varepsilon^{k-2}B(H)^2$.

*Case $l=0$ (pure low frequency).* By (P), $n(H_L)-\mathbb E n(H_L)=\frac1{2\pi}\int\Delta H_L\,U$. By Fubini,
$\Lambda_k(H_L,\dots,H_L)=(2\pi)^{-k}\int\prod_s\Delta H_L(x_s)\,K_k(x)\,dx$. Bound $k-2$ factors by $2\varepsilon$ and use Lemma 1 and Young's inequality:
$|\cdot|\le(2\pi)^{-k}(2\varepsilon)^{k-2}\iint|\Delta H_L(x_1)||\Delta H_L(x_2)|\Phi_K(x_1-x_2)\le C_k\varepsilon^{k-2}\|\Delta H_L\|_2^2 .$

*Case $l\ge1$.* Order the variables so that $z_1,\dots,z_{k-l}$ carry $H_L$ and $z_{k-l+1},\dots,z_k$ carry $H_H$. The **anchor** is $z_k$.
By Lemma 2(a), $\Lambda_k=\int\prod_{s\le k-l}H_L(z_s)\prod_{s>k-l}H_H(z_s)\,d\kappa_k^\mu$.
Write $H_L(z_s)=P_s+R_s$ with $P_s:=H_L(z_k)+\nabla H_L(z_k)\cdot(z_s-z_k)$ and $R_s:=R(z_s,z_k)$, and expand the product over subsets $A\subseteq[k-l]$:
$$\Lambda_k=\sum_{A}\int\prod_{s\in A}P_s\prod_{s\in[k-l]\setminus A}R_s\prod_{s>k-l}H_H(z_s)\,d\kappa_k^\mu .$$
Every term converges absolutely: $|P_s|\le C_H(1+\operatorname{diam}z)$, $|R_s|\le\varepsilon\operatorname{diam}^2$, $|H_H(z_k)|\le\varepsilon\mathbf 1_{\operatorname{supp}H_H}(z_k)$, then Lemma 2(b)(i).
If $A\ne\emptyset$, let $i=\min A$, so $i<k$. Then $P_i=c_0(z_k)+c_1(z_k)\operatorname{Re}z_i+c_2(z_k)\operatorname{Im}z_i$ with bounded continuous $c_r$. The remaining factor $\Psi(z_{-i})$ depends only on $z_{-i}$ and satisfies $|\Psi|\le C(1+\operatorname{diam}z_{-i})^{2k}\mathbf 1_{\operatorname{supp}H_H}(z_k)$. By Lemma 2(c) with $b=k$ the term vanishes. Hence
$$\Lambda_k(H_L^{\times(k-l)},H_H^{\times l})=\int\prod_{s\le k-l}R(z_s,z_k)\prod_{s>k-l}H_H(z_s)\,d\kappa_k^\mu .$$
*Sub-case $l\ge2$.* Keep $|H_H(z_{k-1})||H_H(z_k)|$ and bound the other $l-2$ high factors by $\varepsilon$ and each $R_s$ by $\frac12\varepsilon\operatorname{diam}^2$. Lemma 2(b)(ii) with $F(u,v)=|H_H(u)||H_H(v)|$ gives
$|\Lambda_k|\le\varepsilon^{k-2}(c_0+\|\Phi\|_1)\|H_H\|_2^2$.
*Sub-case $l=1$.* Here $k-1\ge2$ low variables. Bound $R_2,\dots,R_{k-1}$ by $\frac12\varepsilon\operatorname{diam}^2$ and $|R_1|\le|z_1-z_k|^2G(z_1,z_k)$. The no-diagonal form of Lemma 2(b)(ii) with $F(u,v)=G(u,v)|H_H(v)|$, followed by the substitution $u=v+y$ and Cauchy–Schwarz, gives
$$|\Lambda_k|\le\varepsilon^{k-2}\!\int_0^1\!\!\int\Phi(y)\!\int|H_H(v)||D^2H_L(v+ty)|\,dv\,dy\,dt\le\varepsilon^{k-2}\|\Phi\|_1\|H_H\|_2\|D^2H_L\|_2 ,$$
and $\|D^2H_L\|_2\le\|\Delta H_L\|_2$ by V3.

In all cases $|\Lambda_k(\cdot)|\le C_k\varepsilon^{k-2}(\|H_H\|_2+\|\Delta H_L\|_2)^2\le2C_k\varepsilon^{k-2}B(H)^2$. Summing over $l$ and applying V1 finishes the proof. $\square$

*Why both sum rules are needed.* With only charge neutrality, the remainder would be first order, $|H_L(z)-H_L(w)|\le|z-w|\int_0^1|\nabla H_L|$. The $l=1$ case would then produce $\|\nabla H_L\|_2$, which is **not** controlled by $\operatorname{Var}n(H)$ because $|\lambda|^2\gg|\lambda|^4$ at low frequency. The dipole rule upgrades the remainder to second order, and $\|D^2H_L\|_2\le\|\Delta H_L\|_2\lesssim\sigma$.

## 5. Consequences

### 5.1 Local amplitude of Hölder functions, and the cumulant bound in the form of (Q2)

**Lemma 3.** If $0<\alpha\le1$, $h\in C^\alpha_0$ and $H=h(\cdot/R)$, then $\varepsilon(H)\le c_\chi[h]_\alpha R^{-\alpha}$, with $c_\chi=\int(1+|y|)(|\chi|+|D^2\chi|)\,dA$ independent of $\alpha$.
If $h\in C^2_0$, then $\varepsilon(H)\le c'_\chi\|D^2h\|_\infty R^{-2}$.

*Proof.* $[H]_\alpha=R^{-\alpha}[h]_\alpha$, and $|H_H(x)|=|\int(H(x)-H(x-y))\chi(y)\,dy|\le[H]_\alpha\int|y|^\alpha|\chi|$.
Since $\int D^2\chi=0$, $D^2H_L(x)=\int(H(x-y)-H(x))D^2\chi(y)\,dy$, so $|D^2H_L|\le[H]_\alpha\int|y|^\alpha|D^2\chi|$.
In the $C^2$ case, use $\int y\chi(y)\,dy=0$ ($\chi$ radial) to subtract $\nabla H(x)\cdot y$, and $D^2H_L=(D^2H)*\chi$. $\square$

**Corollary A (the claimed cumulant bound).** For $h\in C^\alpha_0$, $0<\alpha\le1$, $k\ge3$, $R>0$:
$$|\kappa_k(n(R,h))|\le C_k\,[h]_\alpha^{\,k-2}R^{-\alpha(k-2)}\sigma(R,h)^2 ,$$
with $C_k$ depending only on $k$. This is Theorem A combined with Lemma 3.

### 5.2 Claim (Q2): VALID (proved)

**Theorem Q2.** Let $0<\alpha\le1$ and $h\in C^\alpha_0$. If $R^\alpha\sigma(R,h)\to\infty$, then $X_R:=(n(R,h)-\mathbb En(R,h))/\sigma(R,h)\Rightarrow N(0,1)$.

*Proof.* $\kappa_1(X_R)=0$ and $\kappa_2(X_R)=1$. For $k\ge3$, Corollary A gives $|\kappa_k(X_R)|\le C_k\big([h]_\alpha/(R^\alpha\sigma(R,h))\big)^{k-2}\to0$. Conclude with (MM). $\square$

This answers the second question of [NS-IMRN, §1.4] affirmatively. It also strictly contains [NS-IMRN, Thm 1.2], whose hypothesis $\sigma>R^{-\alpha+\epsilon}$ implies $R^\alpha\sigma\to\infty$.
The hypothesis cannot be weakened to $R^\alpha\sigma\ge c>0$: for $h_\alpha=|x|^\alpha\psi$ with $0<\alpha<1$, $R^\alpha\sigma(R,h_\alpha)$ tends to a positive limit and the fluctuations are not normal ([NS-IMRN, §5.2, Prop. 5.2]; cited, not re-proved).

### 5.3 Claim (Q1): VALID (proved), with one case that (Q2) does not cover

**Theorem Q1.** If $h\not\equiv0$ is Lipschitz with compact support, then $n(R,h)$ has asymptotically normal fluctuations. This covers $C^1_0$, the first question of [NS-IMRN, §1.4].

*Proof.* Here $h\in L^1\cap L^2$ and $[h]_1=\operatorname{Lip}(h)$. By (V),
$R^2\sigma(R,h)^2\ge m_0\int_{|\lambda|\le R}|\widehat h|^2|\lambda|^4\,dA\uparrow m_0(16\pi^4)^{-1}\|\Delta h\|_2^2\in(0,\infty]$, with $\Delta h$ in the distributional sense.

*Case (b): $\Delta h\notin L^2$.* Then $R\sigma(R,h)\to\infty$, and Theorem Q2 with $\alpha=1$ applies.

*Case (a): $\Delta h\in L^2$, i.e. $h\in W^{2,2}$.* Then $R\sigma$ stays bounded, so **(Q2) alone does not apply**. Argue as follows.
(i) By (V) and dominated convergence ($R^4M(\lambda/R)\to\pi^3\zeta(3)|\lambda|^4$, dominated by $m_1|\lambda|^4$), $R^2\sigma(R,h)^2\to\frac{\zeta(3)}{16\pi}\|\Delta h\|_2^2>0$. A compactly supported $h$ with $\Delta h=0$ is harmonic and hence zero.
(ii) For $g\in C_0^\infty$, $g\not\equiv0$: Lemma 3 gives $\varepsilon\lesssim R^{-2}$. Also $\sigma(R,g)\ge cR^{-1}$ by (V), since $\widehat g$ is real-analytic and $\not\equiv0$. Theorem A then gives $|\kappa_k|/\sigma^k\lesssim R^{-(k-2)}\to0$, so $g$ is normal by (MM).
(iii) Let $h_\delta=h*\phi_\delta\in C_0^\infty$. By (V), $\operatorname{Var}n(R,h-h_\delta)\le m_1R^{-2}(16\pi^4)^{-1}\|\Delta(h-h_\delta)\|_2^2$, and $\|\Delta(h-h_\delta)\|_2\to0$.
With (i), $\big\|X_R-\tfrac{\sigma(R,h_\delta)}{\sigma(R,h)}Y_R\big\|_{L^2}\le C\|\Delta(h-h_\delta)\|_2/\|\Delta h\|_2+o_R(1)$, where $Y_R$ is the normalized statistic of $h_\delta$, and $\sigma(R,h_\delta)/\sigma(R,h)\to\|\Delta h_\delta\|_2/\|\Delta h\|_2$.
Test against bounded Lipschitz $\varphi$ and let $R\to\infty$, then $\delta\to0$. $\square$

### 5.4 Bounded and $L^p$ versions: VALID (proved, in the precise form below)

**Theorem B ($p=\infty$).** If $h$ is bounded, Borel and compactly supported, and $\sigma(R,h)\to\infty$, then $n(R,h)$ is asymptotically normal.
*Proof.* $\varepsilon(h(\cdot/R))\le(1+\|\chi\|_1+\|D^2\chi\|_1)\|h\|_\infty$ for every $R$, so Theorem A gives $|\kappa_k|/\sigma^k\le C_k(c\|h\|_\infty/\sigma)^{k-2}\to0$. $\square$
This strengthens [NS-CMP, Thm 1.5], which assumes $\sigma\ge R^\delta$. That paper's bound $|s_k|\le C_k\|h\|_\infty^kR^2$ is replaced here by $C_k\|h\|_\infty^{k-2}\sigma^2$.

**Theorem C ($2<p<\infty$).** If $h\in L^p(\mathbb R^2)$ is real with compact support and
$$\tau(R):=\sigma(R,h)\,R^{-2/p}\to\infty,$$
then $n(R,h)$ is asymptotically normal. The statistic is a.s. well defined and has finite variance, because $\rho_1$ is absolutely continuous and $h\in L^2$.
Equivalently, the sufficient condition is $\sigma(R,h)/R^{2/p}\to\infty$. In particular $\sigma(R,h)\ge R^{2/p+\delta}$ for some $\delta>0$ suffices.

*Proof.* Put $s=\sigma(R,h)$ and truncate at $M:=s/\tau$: $h_M=h\mathbf 1_{|h|\le M}$, $h^M=h-h_M$.
By V2, $\operatorname{Var}n(R,h^M)\le m_1R^2\|h^M\|_2^2\le m_1R^2M^{2-p}\|h\|_p^p$. Hence $\operatorname{Var}n(R,h^M)/s^2\le m_1\|h\|_p^p\,\tau^{p-2}\cdot R^2s^{-p}=m_1\|h\|_p^p\tau^{-2}\to0$.
So $\sigma_M:=\sigma(R,h_M)=s(1+o(1))$. Apply Theorem A to $H=h_M(\cdot/R)$, which satisfies $|H|\le M$, so $\varepsilon(H)\le cM$. For $k\ge3$ this gives $|\kappa_k(n(R,h_M))|/\sigma_M^k\le C_k(cM/\sigma_M)^{k-2}=C_k\big(c(1+o(1))/\tau\big)^{k-2}\to0$.
By (MM), $n(R,h_M)$ normalized is asymptotically $N(0,1)$; Slutsky's lemma then handles $h^M$. $\square$

*Remarks.*
(1) The case $p=\infty$ in the form "$\sigma\ge R^\delta$" also follows from Theorem C, since a bounded $h$ lies in $L^q$ for all $q$. Theorem B needs only $\sigma\to\infty$.
(2) The threshold $R^{2/p}$ is a Lyapunov-type condition. Heuristically it is sharp on the power scale: $h=|x|^{-\beta}\psi$ with $\beta<2/p$ lies in $L^p$, has $\sigma\asymp R^\beta$ by (V), and is dominated by the few zeros near the origin. I have **not** proved abnormality for this example and claim no sharpness.
(3) For $p\le2$ the condition cannot hold, because $\sigma(R,h)\lesssim R\|h\|_2$ by V2.

## 6. What is and is not claimed (Phase 1)

| Claim | Phase-1 status | Where |
|---|---|---|
| Cumulant bound $|\kappa_k|\le C_k[h]_\alpha^{k-2}R^{-\alpha(k-2)}\sigma^2$ | **proved** (Theorem A + Lemma 3) | §§2–5.1 |
| (Q2) $R^\alpha\sigma\to\infty\Rightarrow$ normal, $0<\alpha\le1$ | **proved** | §5.2 |
| (Q1) every Lipschitz compactly supported $h\not\equiv0$ | **proved**; the case $\Delta h\in L^2$ ($R\sigma$ bounded) needs the separate $W^{2,2}$ argument | §5.3 |
| $L^\infty$: $\sigma\to\infty\Rightarrow$ normal | **proved** | Thm B |
| $L^p$, $2<p<\infty$: $\sigma R^{-2/p}\to\infty\Rightarrow$ normal | **proved** | Thm C |
| Sharpness of $R^{2/p}$ | heuristic only, **not claimed** | Rem. (2) |
| Hypothesis of (Q2) cannot be weakened to $R^\alpha\sigma\ge c$ | known ([NS-IMRN] abnormal examples), cited | §5.2 |

**Points a hostile reader should check first.**
(i) The dipole sum rule (Lemma 2(c)) for test functions with polynomial growth, which rests on the Gaussian decay in Lemma 1.
(ii) The Gaussian interpolation in Lemma 1 for $\log$-singular $\Phi$: the regularization $f_\eta$ and the pairwise-density bound for cross pairs. Only cross pairs enter, so no $\delta$-terms appear.
(iii) The $l=1$ case of Theorem A, which uses $\|D^2H_L\|_2\le\|\Delta H_L\|_2$.
(iv) The $W^{2,2}$ case of (Q1).


---

# Phase 2: comparison with `constructor_A.md` (opened only after Phase 1 above was written)

## P2.1 What constructor A claims (the parts covered by my level-1 claims)

* **A-Theorem C.** For $0\le\alpha\le1$, $|\kappa_k(n(R,h))|\le C_k[h]_\alpha^{k-2}R^{-\alpha(k-2)}\sigma^2$, with $[h]_0:=2\|h\|_\infty$. Hence (Q2), and the bounded case "$\sigma\to\infty\Rightarrow$ normal".
* **A-Corollary C1 (Q1).** Proved by the same case split as mine: A-Lemma C4 ($h\notin W^2_2\Rightarrow R\sigma\to\infty$) and A-Prop. C3 ($h\in W^2_2$).
* **A-Theorem L.** $h\in L^p$, $2<p<\infty$, compact support, $\liminf R^{-2/p}\sigma>0\Rightarrow$ normal.
  **A-Theorem wL.** $h\in L^{p,\infty}$ and $R^{-2/p}\sigma\to\infty\Rightarrow$ normal.
  **A-Prop. S.** $|x|^{-s}\psi\in L^{2/s,\infty}\setminus L^{2/s}$ is abnormal with $R^{-s}\sigma\to c_s>0$, so wL is sharp.
* A also proves **A-Theorem Z**, a counterexample for a Besov reading of NS's remark on $-1<\alpha<0$. It is **not** among my level-1 claims and I have not reconstructed it, so I give no verdict on it.

## P2.2 Mechanisms: genuinely different, same final inequality

* **A** keeps the low-frequency part as a potential functional $A_g=\int g\bar U$, with $g=(2\pi R^2)^{-1}\Delta h_L(\cdot/R)$. It bounds **mixed** joint cumulants of $(A_g,N_\phi)$ through Lemma M:
  $|\kappa_k(A_g+N_\phi)|\le C_k(\|g\|_k^k+\|\phi\|_k^k)$. Lemma M rests on a weighted Kac–Rice identity with $\log$ weights (M1), a logarithmic majorant (M3), decoupling of mixed configurations via [NS-CMP, Claim 3.3] (M4), and Ursell decay (M5–M6). No cancellation is used beyond [V].
* **Mine (Phase 1)** uses no mixed objects. Everything is expressed through the zero process's cumulant measure $\kappa_k^\mu$ ([NS-CMP] inputs only). The large but smooth factor $H_L$ is handled by two **sum rules**, charge neutrality and vanishing dipole. These are derived from $\frac1{2\pi}\Delta U=n_F-\frac1\pi$ and the Gaussian decay of log-potential cumulants (Lemma 1, by Gaussian interpolation). A second-order Taylor expansion about an anchor point then leaves only remainders of size $\varepsilon|z-w|^2$.
* The two routes end at **the same bound**, $C_k\varepsilon^{k-2}\sigma^2$ with $\varepsilon\asymp[h]_\alpha R^{-\alpha}$ and $C_k$ depending only on $k$. They share no non-standard lemma. A uses mixed Kac–Rice and needs no sum rules; I use sum rules and need no mixed Kac–Rice. So the cumulant bound is now independently established.

## P2.3 Spot-checks of A's written proof

| Item | Checked | Result |
|---|---|---|
| M3: conditional-variance lower bound (RKHS sup formula, test polynomial $\prod(w-w_l)\prod(1-w/w_l)$, $\|p\|_{\mathcal F}\le2^m\sqrt{m!}$) and the hypercontractive step $\|P\|_2\le3^D\|P\|_1$ | line by line | correct |
| M4 Steps 2–4: density comparison ($D_N=2^N(N(4/3)^{N+1}+2)$, using $\frac{40}{9e}<2$) and the doubling substitution ($2^{j+m}\cdot2^{-N}\cdot2^m=1$) | line by line | correct |
| §2.1 splitting constants; the exponent count $2-2k+(2-\alpha)(k-2)+2=-\alpha(k-2)$ in A-Theorem C | line by line | correct |
| A-Lemma C4 and A-Prop. C3 (the $W^2_2$ case: representation, truncation at $T=\log R$, $|\kappa_k|/\sigma^k\lesssim(\log R)^{k-2}R^{2-k}$) | line by line | correct (my Phase-1 proof of this case differs: smooth approximation plus Theorem A) |
| A-Theorem L ($\varepsilon(t)=\int_{|h|>t}|h|^p\to0$ refinement plus Janson) and A-Theorem wL (distribution-function bounds) | line by line | correct |
| A-Prop. S (the smooth tail $m_R$ has all moments via the potential; $G_1\ge0$ gives $\mathbb E(\sum G_1(a))^{2/s}=\infty$) | line by line | correct |
| M1 (Azaïs–Wschebor with truncated $\log$ weights, then $M\to\infty$), M2 bijection, M5–M6 (Ursell decay with the log majorant) | read, not re-derived | no error seen; not needed for my verdicts, because Phase 1 proves the same bound without them |

*Observation.* A-Theorems L and wL use only the case $g=0$ of Lemma M. That case is just $|\kappa_k(N_\phi)|\le C_k\|\phi\|_k^k$, which follows directly from the [NS-CMP] inputs: in each block term, apply weighted AM–GM $\prod_B|\phi(w_B)|^{|B|}\le\sum_B\frac{|B|}{k}|\phi(w_B)|^k$ and then Lemma 2(b)(i). So the $L^p$ results do not depend on the non-standard parts of Lemma M at all.

## P2.4 Discrepancies and how they resolve

1. **$L^p$ threshold.** My blind Theorem C (§5.4) needs $\sigma R^{-2/p}\to\infty$. A-Theorem L needs only $\liminf\sigma R^{-2/p}>0$. That is strictly stronger and **correct**: I re-derived it from the observation above plus Janson's theorem. There is no conflict; my Phase-1 statement is a special case.
   My Remark (2), heuristic sharpness of $R^{2/p}$, is made precise by A in the **weak**-$L^p$ form (A-Prop. S). In **strong** $L^p$, the borderline $\liminf>0$ is already enough.
2. **Use of Janson's theorem.** A-Theorem L controls only cumulants of order $>p$, so it needs [Janson 1988, Thm 1], quoted with correct hypotheses. [NS-CMP] uses the same theorem. My Phase-1 $L^p$ proof avoids Janson by forcing all cumulants $\ge3$ to vanish, at the price of the stronger hypothesis.
3. **Name clash.** My "Theorem C" (§5.4, $L^p$) is unrelated to A's "Theorem C" (Hölder).
4. I found no mathematical error in the parts of `constructor_A.md` relevant to the three claims.

## P2.5 Verdicts (level 1)

| Claim | Verdict | Version audited, and remarks |
|---|---|---|
| **(Q2)** $h\in C^\alpha_0$, $0<\alpha\le1$, $R^\alpha\sigma\to\infty\Rightarrow$ normal, via $|\kappa_k|\le C_k[h]_\alpha^{k-2}R^{-\alpha(k-2)}\sigma^2$ | **VALID** | Independent reconstruction (Theorem A, sum-rule route) gives exactly the claimed bound and conclusion; A's route (Lemma M) is different and spot-checked. Sharp: $R^\alpha\sigma\ge c$ is not enough ([NS-IMRN, Prop. 5.2]). |
| **(Q1)** every compactly supported Lipschitz $h\not\equiv0$ is normal | **VALID** | Both proofs split on $\Delta h\in L^2$. The $W^2_2$ case ($R\sigma$ bounded) is **not** covered by (Q2) and is handled separately in both. |
| **($L^p$)** precise form: $p=\infty$, bounded $h$ with $\sigma\to\infty$; $2<p<\infty$, $h\in L^p$ with $\liminf R^{-2/p}\sigma>0$; and (A) $h\in L^{p,\infty}$ with $R^{-2/p}\sigma\to\infty$, which is sharp | **VALID** | Blind Phase 1 proved the bounded case and the $L^p$ case under $\sigma R^{-2/p}\to\infty$. The refinement to $\liminf>0$ and the weak-$L^p$ and sharpness statements were verified in Phase 2, not blindly. The $\liminf$ version relies on Janson's theorem. |

**Recommendation to the coordinator.** Promote the cumulant bound, (Q2) and (Q1) only together with the hostile audit. Two independent proofs of the cumulant bound now exist (A's Lemma M route and the sum-rule route above), and either suffices. The hostile audit of A should concentrate on M1 and M5–M6, or simply adopt the sum-rule proof, which needs only [NS-CMP] Thms 1.3/1.4 and Claims 4.1–4.3, [NS-IMRN] Thm 2.1, and Gaussian interpolation. A-Theorem Z was not assessed here.

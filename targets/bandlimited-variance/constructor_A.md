Curated by Paata Ivanisvili

# bandlimited-variance: Constructor A (N094, band-limited ensembles on closed Riemannian manifolds), version 1

**STATUS: PROVED** (constructor's claim; hostile audit and blind reconstruction pending).

**Main result.** Let $(M,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$, $V\in C^\infty(M)$ real, $P=-\Delta_g+V$,
$P\varphi_j=t_j^2\varphi_j$ an orthonormal eigenbasis, $\alpha\in[0,1)$, and $f_T=\sum_{\alpha T\le t_j\le T}\xi_j\varphi_j$ with $\xi_j$ i.i.d. $N(0,1)$.
Then $\operatorname{Var}N(f_T)\ge cT^m$ for $T\ge T_0$, with $c>0$ and $T_0$ depending on $(M,g,V,\alpha)$ (not effective). Almost surely
$\Omega-1\le N\le\Omega-1+b_1(M;\mathbb F_2)$ for the number $\Omega$ of nodal domains, hence $\operatorname{Var}\Omega(f_T)\ge c'T^m$.

**Route.** Theorem C of the verified file `targets/trig-variance-lower/constructor_A.md` (version 2, md5 d32cf67f…; cited as [TV]) applied
to $M_T=(M,(4T)^2g)$, with bumps $\chi(\sqrt{P+c}/T)(\cdot,p)$. All spectral input comes from one cited theorem, the small-time heat
kernel expansion [BGV, Theorem 2.30], plus finite propagation speed (proved here). The two-point non-degeneracy (H4) at large distances,
including antipodal-type points where the kernel is of order $T^{m-1}$, is obtained without any geodesic analysis: the band
indicator is split into a smooth multiplier (rapid decay by finite propagation speed) and two thin edge windows (small by
Cauchy–Schwarz against the diagonal), Proposition 4.3.

---

## 0. Claim ledger

| # | Claim | Tag | Where |
|---|---|---|---|
| 1 | **Theorem 2(a).** $\operatorname{Var}N(f_T)\ge cT^m$ for $T\ge T_0$; $c,T_0$ depend on $(M,g,V,\alpha)$, not effective. | [proved] (modulo [BGV, Thm 2.30], [GS, Thm 1.6] and [TV, Theorem C], all stated with hypotheses below) | §5 |
| 2 | **Lemma 6.1.** If $0$ is a regular value of $f\in C^\infty(M)$, then $\Omega-1\le N\le\Omega-1+b_1(M;\mathbb F)$ for every field $\mathbb F$, in particular $\mathbb F=\mathbb F_2$. | [proved] | §6 |
| 3 | **Theorem 2(b).** $\operatorname{Var}\Omega(f_T)\ge c'T^m$ for $T\ge T_0'$. | [proved] | §6 |
| 4 | Lemma 2.1 (finite propagation speed for $\cos(t\sqrt{P+c})$, with potential). | [proved] (standard; proof given) | §2.2 |
| 5 | Lemma 2.2 (heat-kernel derivative bounds) and Lemma 2.3 (weighted local Weyl bound with derivatives). | [proved] from [BGV, Thm 2.30] | §2.3 |
| 6 | Lemma 2.4 (local scaling limits with derivatives, uniform on $M$: Gaussian, continuous and sharp-window multipliers, moving edges; window bound). | [proved] | §2.4 |
| 7 | Lemma 2.5 (localized kernels: $\lvert\partial^\alpha_x\partial^\beta_yw(\sqrt{P+c}/T)(x,y)\rvert\le C_NT^{m+\lvert\alpha\rvert+\lvert\beta\rvert}(1+Td(x,y))^{-N}$ for even $w\in C^\infty_c(\mathbb R)$). | [proved] | §2.5 |
| 8 | Lemma 3.1 (limit field: 1-jet, conditional 2-jet and two-point non-degeneracy for the annulus spectral measure). | [proved] | §3 |
| 9 | Propositions 4.1–4.6: (H0)–(H5) of Theorem C hold for $\mathcal L=[T_*,\infty)$. | [proved] | §4 |
| 10 | Remark 7.2: on the round $\mathbb S^2$ the normalized band kernel at antipodal points equals exactly $(-1)^{l_1}/(l_1+1-l_0)$ or $(-1)^{l_1}/(l_1+1+l_0)$ (equal or opposite parities of the extreme degrees $l_0,l_1$ of the band): of exact order $1/T$, i.e. order $T^{m-1}$ unnormalized. Our proof needs only $o(1)$. | [proved] | §7 |
| 11 | Numerics on $\mathbb S^2$: antipodal decay, localization of the bump kernel, positivity of two-point determinants. | [numerical] | §8 |
| 12 | Literature: volume-order (or any power) lower bound for $\operatorname{Var}N$ of band-limited ensembles on a general closed manifold, any $m\ge2$: not found. On the round $\mathbb S^2$ a bound $T^\sigma$ (small $\sigma$) follows from [NS20] for regular isotropic ensembles. | NEW AS FAR AS WE CAN TELL (volume order; general $M$; $m\ge3$) | §9 |
| 13 | Planned middle-range argument through Fourier decay of the annulus measure. | [failed] in the sense of *not needed*: replaced by the smooth/edge split of Proposition 4.3, which covers all distances $\ge R_1$ at once | §4.3 |

No claim is conditional on an unproved statement. Cited theorems: [BGV, Theorem 2.30] (heat kernel expansion), [GS, Theorem 1.6]
(finite second moment of the number of critical points), [TV, Theorem C] (one-bump theorem, hostile-audited, VALID WITH FIXES (F1), fix
applied in its version 2). Bulinskaya's lemma is taken from [KVL, Lemma 6.1], with its short proof recalled in Proposition 4.2. Each
cited result is stated below with its exact hypotheses.

---

## 1. Setting, normalization, and the one-bump theorem

### 1.1 The ensemble

$(M,g)$ is a closed connected Riemannian manifold of dimension $m\ge2$, $dV$ its volume, $d=d_g$ its distance. $V\in C^\infty(M)$ is
real and $P=-\Delta_g+V$, self-adjoint on $L^2(M,dV)$ with discrete spectrum $\mu_1\le\mu_2\le\dots\to\infty$ and a real orthonormal
eigenbasis $\varphi_j\in C^\infty(M)$, $P\varphi_j=\mu_j\varphi_j$. Finitely many $\mu_j$ are negative; for $\mu_j\ge0$ put $t_j=\sqrt{\mu_j}$.
For $\alpha\in[0,1)$ and $T\ge1$ the band is $\Lambda_T:=\{j:\alpha^2T^2\le\mu_j\le T^2\}$ (negative eigenvalues are never in the band;
see Remark 7.4 for the other convention), and
$$f_T:=\sum_{j\in\Lambda_T}\xi_j\varphi_j,\qquad K_T(x,y):=\mathbb E f_T(x)f_T(y)=\sum_{j\in\Lambda_T}\varphi_j(x)\varphi_j(y).$$
$\Lambda_T$ is a union of eigenspaces, so the law of $f_T$ does not depend on the choice of the basis. For $V=0$ this is the
band-limited ensemble of Sarnak–Wigman [SW]. When $0$ is a regular value of $f$, $N(f)$ is the number of components of
$Z(f)=f^{-1}(0)$ and $\Omega(f)$ the number of components of $M\setminus Z(f)$ (nodal domains). $D_T:=\#\Lambda_T$.

### 1.2 Shift and spectral multipliers

Fix $c:=1+\max(0,-\min_MV)$, so $V+c\ge1$, and put $P_c:=P+c$, $\tau_j:=(\mu_j+c)^{1/2}\ge1$ (as $\mu_j\ge\min V$ by the Rayleigh quotient).
For a bounded Borel function $w$ on $[0,\infty)$ such that $\sup_s(1+s^2)^k|w(s)|<\infty$ for every $k$, put
$$\mathcal K_T[w](x,y):=\sum_jw(\tau_j/T)\,\varphi_j(x)\varphi_j(y),$$
the kernel of $w(\sqrt{P_c}/T)$; the series converges in $C^\infty(M\times M)$ (Lemma 2.3 and Cauchy–Schwarz). Then
$$K_T=\mathcal K_T[\mathbf 1_{I_T}],\qquad I_T:=[a_T/T,\,b_T/T],\quad a_T:=(\alpha^2T^2+c)^{1/2},\ b_T:=(T^2+c)^{1/2},$$
and $a_T/T\in[\alpha,\alpha+\sqrt c/T]$, $b_T/T\in[1,1+\sqrt c/T]$. The heat kernel is $p_t:=\mathcal K_{t^{-1/2}}[e^{-s^2}]$, i.e.
$p_t(x,y)=\sum_je^{-t\tau_j^2}\varphi_j(x)\varphi_j(y)$, the kernel of $e^{-tP_c}$.

### 1.3 Rescaling and charts

Fix $\kappa:=4$. Let $O(M)$ be the bundle of $g$-orthonormal frames, compact. For $(q,e)\in O(M)$ write
$\exp_{q,e}(a):=\exp_q(\sum_ia_ie_i)$, $a\in\mathbb R^m$. Fix $r_0\in(0,1]$ with $4r_0<\operatorname{inj}(M,g)$ such that for all
$(q,e)\in O(M)$ and $|a|\le4r_0$: $\exp_{q,e}$ is a diffeomorphism of $B(0,4r_0)$ onto its image and
$\frac12|\eta|\le|d\exp_{q,e}(a)\eta|_g\le2|\eta|$ (possible since $d\exp_{q,e}(0)$ is an isometry and $O(M)$ is compact). In
these normal coordinates $d(\exp_{q,e}a,q)=|a|$, and
$$\mathcal D_{q,e}(a,b):=d(\exp_{q,e}a,\exp_{q,e}b)^2\ \text{ is }C^\infty\text{ in }(q,e,a,b)\text{ for }|a|,|b|\le2r_0,\qquad
\tfrac14|a-b|^2\le\mathcal D_{q,e}(a,b)\le4|a-b|^2\ \text{ for }|a|,|b|\le r_0 .\tag{1.1}$$
(Smoothness: $d^2$ is smooth on $\{d<\operatorname{inj}\}$ and $d(\exp_{q,e}a,\exp_{q,e}b)\le|a|+|b|\le4r_0$. Upper bound: image of the segment.
Lower bound: for $|a|,|b|\le r_0$ a minimizing geodesic from $\exp_{q,e}a$ to $\exp_{q,e}b$ has length $\le2r_0$, so it stays in
$B(q,3r_0)=\exp_{q,e}B(0,3r_0)$; its preimage has Euclidean length at most twice its length.)
Let $g_T:=(\kappa T)^2g$, $M_T:=(M,g_T)$, so $d_T=\kappa T\,d$ and $\operatorname{vol}(M_T)=(\kappa T)^m\operatorname{vol}(M)$. For $R\ge4$,
$T\ge R/(\kappa r_0)$ and $(q,e)\in O(M)$, the **rescaled chart** is
$$E^R_{q,e}:B(0,R)\to M,\qquad E^R_{q,e}(u):=\exp_{q,e}(u/(\kappa T)).$$
It is an embedding with $\frac12|\eta|\le|dE^R_{q,e}(u)\eta|_{g_T}\le2|\eta|$ and $d_T(E^R_{q,e}u,q)=|u|$. For every $p\in M$ fix a frame
$e(p)$ (any choice) and put $E_p:=E^4_{p,e(p)}$; these are the charts of [TV] §2.1 for $M_T$. A derivative $\partial_u$ in a rescaled
chart equals $(\kappa T)^{-1}\partial_a$ in the underlying normal coordinates.

The **rescaled kernels** are $\mathcal K^R_{T,q,e}[w](u,v):=(\kappa T)^{-m}\mathcal K_T[w](E^R_{q,e}u,E^R_{q,e}v)$ on $B(0,R)^2$, and the
**limit kernels** are
$$k_w(z):=(2\pi)^{-m}\int_{\mathbb R^m}w(\kappa|\zeta|)\,e^{i\langle\zeta,z\rangle}\,d\zeta,\qquad k:=k_{\mathbf 1_{[\alpha,1]}} .$$
$k$ is the covariance of the stationary isotropic Gaussian field $F_\infty$ on $\mathbb R^m$ with spectral measure
$\mu:=(2\pi)^{-m}\mathbf 1_{\mathcal A}(\zeta)\,d\zeta$, $\mathcal A:=\{\alpha/\kappa\le|\zeta|\le1/\kappa\}$. (Heuristic: in normal coordinates the spectral
projector of $\sqrt P$ for $[\alpha T,T]$ is close to the Euclidean one, $(2\pi)^{-m}\int_{\alpha T\le|\eta|\le T}e^{i\langle\eta,x-y\rangle}d\eta$; with
$x-y=(u-v)/(\kappa T)$ and the factor $(\kappa T)^{-m}$ this is $k(u-v)$.)

**Normalized field.** $s_T:=(\kappa T)^m$, $\tilde f_T:=s_T^{-1/2}f_T=\langle X,Y\rangle$ with $X=(\xi_j)_{j\in\Lambda_T}\sim N(0,I_{D_T})$ and
$Y_j:=s_T^{-1/2}\varphi_j$, linearly independent. The reproducing-kernel space is $H_T=\{\langle a,Y\rangle\}$ with
$\|\langle a,Y\rangle\|_{H_T}=|a|$. $N(\tilde f_T)=N(f_T)$ and $\Omega(\tilde f_T)=\Omega(f_T)$. In the chart $E_p$,
$$\mathbb E\,\tilde f_T(E_pu)\tilde f_T(E_pv)=\mathcal K^4_{T,p,e(p)}[\mathbf 1_{I_T}](u,v)=:K_{T,p}(u,v).$$

### 1.4 The one-bump theorem (cited from [TV] §2, verbatim in content)

*Setting.* For each $L$ in an unbounded set $\mathcal L\subset[1,\infty)$, $(M_L,g_L)$ is a closed Riemannian $m$-manifold, $m\ge2$, with
distance $d_L$ and volume $dV$, and $f_L=\langle X,Y\rangle=\sum_{a=1}^DX_aY_a$, $X\sim N(0,I_D)$, $Y\in C^\infty(M_L,\mathbb R^D)$ with
$Y_1,\dots,Y_D$ linearly independent. $H=\{\langle a,Y\rangle:a\in\mathbb R^D\}$ with $\|\langle a,Y\rangle\|_H=|a|$. *Charts:* for every
$p\in M_L$ a smooth embedding $E_p:B(0,4)\to M_L$, $E_p(0)=p$, $\frac12|\eta|\le|dE_p(v)\eta|_{g_L}\le2|\eta|$. For a function $h$:
$h^p:=h\circ E_p$, $J^h_p(v):=(h^p(v),\nabla h^p(v))\in\mathbb R^{m+1}$ (Euclidean derivatives in the chart),
$\|h\|_{[x]}:=\sup\{|\partial^\alpha h^q(v)|:q\in M_L,\ |v|\le1,\ E_q(v)=x,\ |\alpha|\le2\}$; $F_p:=f_L^p$, $J_p:=J^{f_L}_p$.

*Hypotheses* (all constants independent of $L\in\mathcal L$, of $p,q\in M_L$ and of the points):
- **(H0)** The charts above exist, and $\mathbb EN(f_L)^2<\infty$ for each $L$.
- **(H1)** $\operatorname{Cov}J_p(v)\ge\lambda_1I_{m+1}$ for $|v|\le2$.
- **(H2)** $|\partial_v^\alpha\partial_w^\beta\mathbb E[F_p(v)F_p(w)]|\le\Lambda_1$ for $|\alpha|,|\beta|\le m+4$ and $v,w\in\bar B(0,3)$.
- **(H3)** $\operatorname{Var}(\langle A,\nabla^2F_p(v)\rangle\mid J_p(v))\ge\lambda_3|A|^2$ for all $A\in\operatorname{Sym}_m$ (Frobenius norm), $|v|\le2$.
- **(H4)** For every $r\in(0,1]$ there are $c(r)>0$ and $L(r)$ with $\det\operatorname{Cov}(J_p(v),J_q(w))\ge c(r)$ whenever $L\ge L(r)$,
  $|v|,|w|\le2$ and $d_L(E_p(v),E_q(w))\ge r$.
- **(H5)** There are $\rho_0\ge1$, $C_\Phi,C_G,C_s<\infty$, a function $\varepsilon(\rho)\to0$ ($\rho\to\infty$) and $c_J(\rho)>0$ such that for
  every $\rho\ge\rho_0$ and $L\ge L_5(\rho)$ there are points $p_1,\dots,p_J\in M_L$ with $d_L(p_i,p_j)\ge\rho$ ($i\ne j$),
  $J\ge c_J(\rho)\operatorname{vol}(M_L)$, and $\varphi_1,\dots,\varphi_J\in H$ with, writing $\Phi_j:=\varphi_j^{p_j}$: (i) $\Phi_j\ge\frac12$ on
  $\bar B(0,2)$ and $\|\Phi_j\|_{C^3(\bar B(0,3))}\le C_\Phi$; (ii) the Gram matrix $G=(\langle\varphi_i,\varphi_j\rangle_H)$ has $\|G\|_{op}\le C_G$;
  (iii) $\sum_j\|\varphi_j\|_{[x]}\le C_s$ for every $x\in M_L$, and $\int_{M_L}|\varphi_j|\,dV\le C_s$ for every $j$; (iv)
  $\sum_{j\ne i}\|\varphi_j^{p_i}\|_{C^3(\bar B(0,3))}\le\varepsilon(\rho)$ for every $i$.

**Theorem C ([TV] §2.2).** Under (H0)–(H5) there are $c_*>0$, $\rho_*\ge\rho_0$ and $L_*$, depending only on $m$ and on the constants and
functions in (H0)–(H5), such that for all $L\in\mathcal L$ with $L\ge L_*$: $\operatorname{Var}N(f_L)\ge c_*J\ge c_*c_J(\rho_*)\operatorname{vol}(M_L)$,
where $J$ is the number of sites of (H5) with $\rho=\rho_*$.

We apply it with $\mathcal L:=[T_*,\infty)$, $M_L:=M_T$, $f_L:=\tilde f_T$, $Y=(Y_j)_{j\in\Lambda_T}$, $H=H_T$, and the charts $E_p$ of §1.3.

### 1.5 Statement

**Theorem 2.** In the setting of §1.1:
(a) there are $c>0$ and $T_0$, depending on $(M,g,V,\alpha)$, with $\operatorname{Var}N(f_T)\ge cT^m$ for all $T\ge T_0$;
(b) for every $f\in C^\infty(M)$ with $0$ a regular value, $\Omega(f)-1\le N(f)\le\Omega(f)-1+b_1(M;\mathbb F_2)$; almost surely $0$ is a
regular value of $f_T$ ($T\ge T_0$), and $\operatorname{Var}\Omega(f_T)\ge c'T^m$ for $T\ge T_0'$.

For $V=0$, $N(f_T)/T^m$ converges in probability to a positive constant [SW, (1.4)] (from [NS16]), so (a) is of volume order. No upper
bound for $\operatorname{Var}N$ is claimed.

---

## 2. Spectral inputs

All constants in §2 depend on $(M,g,V,c)$ and on the indicated parameters, never on $T$, on points or on frames.

### 2.1 The cited heat-kernel expansion

**[BGV, Theorem 2.30]** (with Theorem 2.26 there for $\Phi_0$). Let $p_t(x,y,H)$ be the heat kernel of a generalized Laplacian $H$ (a
second-order operator on $\mathcal E\otimes|\Lambda|^{1/2}$ with principal symbol $|\xi|^2_g$) on a compact Riemannian manifold of
dimension $n$. There exist smooth sections $\Phi_i\in\Gamma(M\times M,\mathcal E\boxtimes\mathcal E^*)$ such that, for every $N>n/2$, the kernel
$k^N_t(x,y,H):=\psi(d(x,y)^2)\,q_t(x,y)\sum_{i=0}^Nt^i\Phi_i(x,y,H)\,|dy|^{1/2}$ of [BGV, (2.7)] is asymptotic to $p_t$:
$$\big\|\partial_t^k\big(p_t(x,y,H)-k^N_t(x,y,H)\big)\big\|_\ell=O\big(t^{N-n/2-\ell/2-k}\big)\qquad(t\to0),$$
$\|\cdot\|_\ell$ a $C^\ell$ norm on $M\times M$. The leading term $\Phi_0(x,y,H)$ is the parallel transport $\tau(x,y)$ (for the connection
of $H$) along the unique geodesic joining $x$ and $y$; in particular $\Phi_0(x,x,H)=\mathrm{Id}$. Here $\psi$ is a smooth cutoff, equal to
$1$ near $0$ and to $0$ beyond a radius below the injectivity radius, and $q_t$ is "modelled on the Euclidean heat kernel" [BGV, §2.5]: in
normal coordinates around $y$ it is $(4\pi t)^{-n/2}e^{-d(x,y)^2/4t}$ times a smooth half-density factor built from the Jacobian $j$ of
$\exp_y$ (with $j(y,y)=1$), which equals the coordinate half-density at $x=y$. (Our text copy of [BGV] garbles the displayed formulas for
$q_t$ and $k^N_t$; we use only the structure just described.)
[BGV, Prop. 2.17, 2.36]: the heat kernel is unique, and for symmetric $H$ the operator with kernel $p_t$ is $e^{-tH}$, $H$ having discrete
spectrum with smooth eigenvectors.

*Application.* $\mathcal E$ is the trivial line bundle and $H$ is $P_c$ acting on half-densities, $u|dV|^{1/2}\mapsto(P_cu)|dV|^{1/2}$; this is a
symmetric generalized Laplacian whose connection is the trivial one ($P_c=-\Delta_g+(V+c)$ has no first-order part), so
$\tau\equiv1$. Its heat kernel is $p_t(x,y)|dV(x)|^{1/2}|dV(y)|^{1/2}$ with $p_t$ as in §1.2. Hence:

**(S1)** There are $\varepsilon_0\in(0,r_0]$, a cutoff $\psi\in C^\infty(\mathbb R)$ with $\psi=1$ on $[0,\varepsilon_0^2/4]$, and functions
$\Theta_i\in C^\infty(M\times M)$ with $\Theta_0(x,x)=1$, such that for all $N>m/2$ and $\ell\ge0$ (below only $N\ge m+1$ is used), as $t\to0$,
$$\Big\|p_t-(4\pi t)^{-m/2}e^{-d^2/4t}\,\psi(d^2)\sum_{i=0}^Nt^i\Theta_i\Big\|_{C^\ell(M\times M)}=O\big(t^{N-m/2-\ell/2}\big).$$
($\Theta_i:=\Phi_i$ times the smooth factor that converts $q_t|dy|^{1/2}$ into $(4\pi t)^{-m/2}e^{-d^2/4t}|dV(x)|^{1/2}|dV(y)|^{1/2}$ on the
support of $\psi(d^2)$; this factor equals $1$ on the diagonal.) Only two features are used below: the $\Theta_i$ are smooth, and
$\Theta_0=1$ on the diagonal; the latter is the classical $p_t(x,x)=(4\pi t)^{-m/2}(1+O(t))$ (Minakshisundaram–Pleijel). (If only $0<\inf\Theta_0(x,x)\le\sup\Theta_0(x,x)<\infty$ were known, every argument below would go
through with the limit kernel at $p$ multiplied by $\Theta_0(p,p)$.)

*Eigenfunction expansion.* For $t>0$ and multi-indices $\alpha,\beta$ (derivatives in any local coordinates),
$\sum_je^{-t\tau_j^2}\partial^\alpha\varphi_j(x)\partial^\beta\varphi_j(y)=\partial_x^\alpha\partial_y^\beta p_t(x,y)$, absolutely convergent. Indeed the $j$-th
coefficient of $p_{t/2}(x,\cdot)$ is $e^{-t\tau_j^2/2}\varphi_j(x)$; differentiating under the integral, that of $\partial_x^\alpha p_{t/2}(x,\cdot)\in L^2$ is
$e^{-t\tau_j^2/2}\partial^\alpha\varphi_j(x)$, and Parseval applied to $p_t(x,y)=\langle p_{t/2}(x,\cdot),p_{t/2}(\cdot,y)\rangle$ gives the claim.

### 2.2 Finite propagation speed

**Lemma 2.1.** Let $u\in C^\infty(M)$ with $\operatorname{supp}u\subset K$, and $t\in\mathbb R$. Then $\cos(t\sqrt{P_c})u$ vanishes outside
$K_{|t|}:=\{x:d(x,K)\le|t|\}$. Consequently, if $g$ is an even function on $\mathbb R$ with $\hat g\in L^1$ supported in $[-S,S]$, then for
$T>0$ the operator $g(\sqrt{P_c}/T)$ satisfies $\langle g(\sqrt{P_c}/T)u,v\rangle=0$ whenever $d(\operatorname{supp}u,\operatorname{supp}v)>S/T$.

*Proof.* $U(t):=\cos(t\sqrt{P_c})u=\sum_j\cos(t\tau_j)\langle u,\varphi_j\rangle\varphi_j$. Since $u\in C^\infty=\bigcap_k\operatorname{Dom}(P_c^k)$, the coefficients decay
faster than any power of $\tau_j$, and by Lemma 2.3 below (with $T=1$) the series and its $t$-derivatives converge in $C^\infty$, so
$U\in C^\infty(\mathbb R\times M)$, $\partial_t^2U+P_cU=0$, $U(0)=u$, $\partial_tU(0)=0$, and $U$ is even in $t$. Let $t\ge0$ (by evenness), let $x_0$ with
$d_0:=d(x_0,K)>t$, and choose $\delta>0$ with $t<d_0-2\delta$. Let $\rho(x):=d(x_0,x)$ (Lipschitz, $|\nabla\rho|\le1$ a.e.) and let
$h\in C^\infty(\mathbb R)$ be non-increasing with $h=1$ on $(-\infty,d_0-2\delta]$, $h>0$ on $(-\infty,d_0-\delta)$, $h=0$ on $[d_0-\delta,\infty)$. Put
$e:=\frac12(|\partial_tU|^2+|\nabla U|^2+(V+c)U^2)\ge0$ and $\mathcal F(s):=\int_Mh(\rho(x)+s)\,e(s,x)\,dV(x)$. $\mathcal F$ is Lipschitz and, for
a.e. $s$, integrating by parts against the Lipschitz function $h(\rho+s)$ and using the equation,
$$\mathcal F'(s)=\int_Mh'(\rho+s)\big(e-\partial_tU\langle\nabla U,\nabla\rho\rangle\big)\,dV\le0,$$
because $h'\le0$ and $e-\partial_tU\langle\nabla U,\nabla\rho\rangle\ge\frac12(|\partial_tU|-|\nabla U|)^2\ge0$. At $s=0$, $e(0,\cdot)$ vanishes off $K$, where
$\rho\ge d_0$ and $h(\rho)=0$; so $\mathcal F(0)=0$, hence $\mathcal F(s)=0$ for $s\ge0$. Thus $e(t,x)=0$, so $U(t,x)=0$ (as $V+c\ge1$), whenever
$\rho(x)+t<d_0-\delta$, in particular at $x=x_0$. For the consequence: $g(s)=\frac1\pi\int_0^S\hat g(\sigma)\cos(\sigma s)\,d\sigma$, so by the
spectral theorem $g(\sqrt{P_c}/T)=\frac1\pi\int_0^S\hat g(\sigma)\cos((\sigma/T)\sqrt{P_c})\,d\sigma$ strongly on $L^2$, and each
$\langle\cos((\sigma/T)\sqrt{P_c})u,v\rangle$, $0\le\sigma\le S$, vanishes. $\square$ [proved; standard: Cheeger–Gromov–Taylor [CGT],
Sikora [Sik], Kerkyacharian–Petrushev [KP, (2.30)]]

### 2.3 Heat-kernel bounds and a weighted local Weyl bound

**Lemma 2.2.** For multi-indices $\alpha,\beta$ there is $C$ such that for all $(q,e)\in O(M)$ and $|a|,|b|\le r_0$:
(a) $\big|\partial_a^\alpha\partial_b^\beta\,[p_t(\exp_{q,e}a,\exp_{q,e}b)]\big|\le Ct^{-(m+|\alpha|+|\beta|)/2}$ for $0<t\le1$;
(b) $\sum_je^{-t\tau_j^2}\big|\partial_a^\alpha[\varphi_j(\exp_{q,e}a)]\big|^2\le C\,t^{-m/2-|\alpha|}$ for $0<t\le1$, and $\le Ce^{-(t-1)}$ for $t\ge1$.

*Proof.* (a) Take $N:=m+1+|\alpha|+|\beta|$ in (S1). The remainder has $C^{|\alpha|+|\beta|}$ norm $O(1)$ for $t\le t_0$, and for
$t\in[t_0,1]$ both $p_t$ and the main term are bounded in $C^{|\alpha|+|\beta|}$ ($p$ is smooth on $(0,\infty)\times M\times M$); composing with
$(a,b)\mapsto(\exp_{q,e}a,\exp_{q,e}b)$ costs a factor bounded uniformly over $O(M)$. In the main term write $\mathcal D=\mathcal D_{q,e}(a,b)$. Derivatives
falling on $\psi(\mathcal D)\sum_it^i\Theta_i$ are bounded. For the Gaussian factor, $\partial^\gamma e^{-\mathcal D/4t}$ is $e^{-\mathcal D/4t}$ times a sum of
products $\prod_k(-\partial^{\gamma_k}\mathcal D/4t)$ with $\sum_k\gamma_k=\gamma$. Since $\mathcal D\ge0$ is smooth and vanishes on $\{a=b\}$, its first
derivatives vanish there, so $|\partial^{\gamma_k}\mathcal D|\le C|a-b|^{(2-|\gamma_k|)_+}$, and each factor is at most
$Ct^{-|\gamma_k|/2}(1+|a-b|^2/t)$ (for $t\le1$). With $e^{-\mathcal D/4t}\le e^{-|a-b|^2/16t}$ from (1.1),
$|\partial^\gamma e^{-\mathcal D/4t}|\le C\,t^{-|\gamma|/2}\sup_{s\ge0}(1+s)^{|\gamma|}e^{-s/16}$. With the prefactor $(4\pi t)^{-m/2}$ this gives (a).
(b) For $t\le1$ the sum equals $\partial_a^\alpha\partial_b^\alpha[p_t(\exp_{q,e}a,\exp_{q,e}b)]|_{b=a}$ (§2.1), bounded by (a). For $t\ge1$ use $\tau_j\ge1$:
$e^{-t\tau_j^2}\le e^{-(t-1)}e^{-\tau_j^2}$, and the case $t=1$. $\square$ [proved]

**Lemma 2.3 (weighted local Weyl bound).** For every multi-index $\alpha$ and $k>m/2+|\alpha|$ there is $C$ with
$$\sum_j\big(1+\tau_j^2/T^2\big)^{-k}\big|\partial_a^\alpha[\varphi_j(\exp_{q,e}a)]\big|^2\le C\,T^{m+2|\alpha|}\qquad(T\ge1,\ (q,e)\in O(M),\ |a|\le r_0).$$
In particular $\#\{j:\tau_j\le T\}\le CT^m$.

*Proof.* $(1+s^2)^{-k}=\Gamma(k)^{-1}\int_0^\infty\sigma^{k-1}e^{-\sigma}e^{-\sigma s^2}d\sigma$. Insert $s=\tau_j/T$, sum (Tonelli) and apply Lemma 2.2(b) with
$t=\sigma/T^2$: the left side is at most $\Gamma(k)^{-1}\big(\int_0^{T^2}\sigma^{k-1}e^{-\sigma}C(\sigma/T^2)^{-m/2-|\alpha|}d\sigma+\int_{T^2}^\infty\sigma^{k-1}e^{-\sigma}C\,d\sigma\big)
\le C'T^{m+2|\alpha|}$, the first integral converging since $k>m/2+|\alpha|$. For the count, take $\alpha=0$, $a=0$ (every $x$ is
$\exp_{x,e}0$), use $\mathbf 1_{\tau\le T}\le2^k(1+\tau^2/T^2)^{-k}$ and integrate $\sum_{\tau_j\le T}\varphi_j(x)^2$ over $M$. $\square$ [proved]

*Consequences.* (i) If $\sup_s(1+s^2)^{k}|w(s)|<\infty$ for all $k$, the series $\mathcal K_T[w]$ and all its termwise derivatives converge
absolutely and uniformly (tails: $\sum_{\tau_j>\Lambda}(1+\tau_j^2/T^2)^{-k}|\partial^\alpha\varphi_j|^2\le(1+\Lambda^2/T^2)^{-1}CT^{m+2|\alpha|}$ for $k-1>m/2+|\alpha|$),
so $\mathcal K_T[w]\in C^\infty(M\times M)$ and may be differentiated termwise. (ii) **Cauchy–Schwarz domination**: for such $w$, any points
$x=\exp_{q,e}a$, $y=\exp_{q',e'}b$ and any $\alpha,\beta$,
$$\big|\partial_a^\alpha\partial_b^\beta\mathcal K_T[w](x,y)\big|\le\Big(\sum_j|w(\tau_j/T)||\partial^\alpha_a\varphi_j(x)|^2\Big)^{1/2}\Big(\sum_j|w(\tau_j/T)||\partial^\beta_b\varphi_j(y)|^2\Big)^{1/2}.\tag{2.1}$$

### 2.4 Local scaling limits with derivatives, uniform on $M$

Fix $R\ge4$ and $k\ge0$. Below, $T\ge R/(\kappa r_0)$, $\|\cdot\|_{C^k}$ is the $C^k$ norm on $\bar B(0,R)^2$ in the variables $(u,v)$, and
"uniformly" means uniformly over $O(M)$.

**Lemma 2.4.** (a) (*Gaussians*) For $\sigma>0$ and $w_\sigma(s):=e^{-\sigma s^2}$,
$\sup_{O(M)}\|\mathcal K^R_{T,q,e}[w_\sigma]-k_{w_\sigma}(u-v)\|_{C^k}\to0$ as $T\to\infty$; here $k_{w_\sigma}(z)=\kappa^{-m}(4\pi\sigma)^{-m/2}e^{-|z|^2/(4\sigma\kappa^2)}$.
(b) (*continuous multipliers*) The same holds for every continuous $w$ on $[0,\infty)$ with compact support.
(c) (*window bound*) There is $C=C(m)$ such that for every $s_0\in[0,2]$, $\delta\in(0,1]$, and Borel functions $h_T$ with
$|h_T|\le\mathbf 1_{[s_0-\delta,s_0+\delta]}$ on $[0,\infty)$:
$$\limsup_{T\to\infty}\ \sup\Big\{(\kappa T)^{-m}\big|\partial_u^\alpha\partial_v^\beta\big[\mathcal K_T[h_T](E^R_{q,e}u,E^R_{q',e'}v)\big]\big|\Big\}\le C\delta,$$
the sup over $(q,e),(q',e')\in O(M)$ (two independent charts), $|u|,|v|\le R$ and $|\alpha|,|\beta|\le k$; and $\sup_T|\partial^\gamma k_{h_T}|\le C\delta$ for
$|\gamma|\le2k$.
(d) (*sharp windows, moving edges*) Let $0\le a<b\le2$ and intervals $I'_T=[a'_T,b'_T]$ with $a'_T\to a$, $b'_T\to b$. Then
$\sup_{O(M)}\|\mathcal K^R_{T,q,e}[\mathbf 1_{I'_T}]-k_{\mathbf 1_{[a,b]}}(u-v)\|_{C^k}\to0$. In particular, with $I_T$ of §1.2,
$$\sup_{O(M)}\big\|K^R_{T,q,e}-k(u-v)\big\|_{C^k(\bar B(0,R)^2)}\to0,\qquad K^R_{T,q,e}:=\mathcal K^R_{T,q,e}[\mathbf 1_{I_T}].\tag{2.2}$$

*Proof.* (a) Put $t:=\sigma/T^2$ and write $\mathcal K_T[w_\sigma]=p_t$ by (S1) as main term plus remainder, composed with
$(u,v)\mapsto(\exp_{q,e}(u/\kappa T),\exp_{q,e}(v/\kappa T))$. Each $\partial_u$ or $\partial_v$ produces a factor $(\kappa T)^{-1}$, so the remainder contributes at
most $(\kappa T)^{-m-\ell}\,O(t^{N-m/2-\ell/2})=O(T^{-2N})$ to the $C^\ell$ norm. The main term is
$$\kappa^{-m}(4\pi\sigma)^{-m/2}\exp\Big(-\frac{G_T(u,v)}{4\sigma\kappa^2}\Big)\,\psi(\cdot)\sum_{i=0}^N(\sigma/T^2)^i\,\Theta_i\big(\exp_{q,e}\tfrac{u}{\kappa T},\exp_{q,e}\tfrac{v}{\kappa T}\big),
\qquad G_T(u,v):=(\kappa T)^2\mathcal D_{q,e}\big(\tfrac u{\kappa T},\tfrac v{\kappa T}\big).$$
For $T$ large $\psi(\cdot)\equiv1$ on $B(0,R)^2$ by (1.1), and the $\Theta$-sum tends to $\Theta_0(q,q)=1$ in $C^k$, uniformly (each derivative
gives $(\kappa T)^{-1}$). For $G_T$: in normal coordinates $g_{ij}(c)=\delta_{ij}+O(|c|^2)$ uniformly over $O(M)$; comparing lengths of the
segment $[a,b]$ and of the pulled-back minimizing geodesic (as in (1.1)) gives $\mathcal D_{q,e}(a,b)=|a-b|^2(1+O(|a|^2+|b|^2))$, so
$\mathcal R:=\mathcal D_{q,e}-|a-b|^2=O(|(a,b)|^4)$. A smooth function that is $O(|z|^4)$ has vanishing Taylor polynomial of degree 3, so
$|\partial^\gamma\mathcal R(z)|\le C|z|^{(4-|\gamma|)_+}$ uniformly. Hence $\partial^\gamma[G_T-|u-v|^2]=(\kappa T)^{2-|\gamma|}(\partial^\gamma\mathcal R)(\cdot/\kappa T)=O_R(T^{-2})$ for
every $\gamma$, i.e. $G_T\to|u-v|^2$ in $C^k$ uniformly, and the main term tends to
$\kappa^{-m}(4\pi\sigma)^{-m/2}e^{-|u-v|^2/(4\sigma\kappa^2)}=k_{w_\sigma}(u-v)$, the last identity being the Gaussian Fourier integral.

(b) Polynomials in $e^{-s^2}$ form a unital algebra of continuous functions on the one-point compactification $[0,\infty]$ that
separates points ($e^{-s^2}$ is injective there, with value $0$ at $\infty$). By Stone–Weierstrass, for $\varepsilon>0$ there is a polynomial
$Q$ with $|w(s)e^{s^2}-Q(e^{-s^2})|\le\varepsilon$ on $[0,\infty)$ ($we^{s^2}$ is continuous with compact support). So
$\pi(s):=e^{-s^2}Q(e^{-s^2})=\sum_iq_iw_{i+1}(s)$ satisfies $|w-\pi|\le\varepsilon e^{-s^2}$. By (a), $\mathcal K^R_{T,q,e}[\pi]\to k_\pi$ uniformly in $C^k$. For
$\eta:=w-\pi$, (2.1) and Lemma 2.2(b) with $t=T^{-2}$ give $(\kappa T)^{-m}|\partial_u^\alpha\partial_v^\beta\mathcal K_T[\eta](\dots)|\le\varepsilon\,(\kappa T)^{-m-|\alpha|-|\beta|}\,CT^{m+|\alpha|+|\beta|}\le C\varepsilon$,
and $|\partial^\gamma k_\eta(z)|\le(2\pi)^{-m}\int|\eta(\kappa|\zeta|)||\zeta|^{|\gamma|}d\zeta\le C\varepsilon$. As $\varepsilon$ is arbitrary, (b) follows.

(c) Let $\eta_\delta$ be continuous with $\mathbf 1_{[s_0-\delta,s_0+\delta]}\le\eta_\delta\le\mathbf 1_{[s_0-2\delta,s_0+2\delta]}$ on $[0,\infty)$. For $x=E^R_{q,e}(u)$, with
$\partial_u=(\kappa T)^{-1}\partial_a$:
$$(\kappa T)^{-m-2|\alpha|}\sum_j|h_T(\tau_j/T)||\partial_a^\alpha\varphi_j(x)|^2\le\partial_u^\alpha\partial_v^\alpha\mathcal K^R_{T,q,e}[\eta_\delta](u,v)\big|_{v=u}
\ \longrightarrow\ (2\pi)^{-m}\!\int\eta_\delta(\kappa|\zeta|)\,\zeta^{2\alpha}d\zeta$$
uniformly, by (b) (note $\partial_u^\alpha\partial_v^\alpha e^{i\langle\zeta,u-v\rangle}=\zeta^{2\alpha}e^{i\langle\zeta,u-v\rangle}$). The limit is at most $(2\pi)^{-m}$ times the volume
of the shell $\{(s_0-2\delta)_+\le\kappa|\zeta|\le s_0+2\delta\}$, whose radii are $\le4/\kappa=1$ and whose thickness is $\le4\delta/\kappa=\delta$; so it is
$\le(2\pi)^{-m}|\mathbb S^{m-1}|\delta$, and $|\zeta^{2\alpha}|\le1$ there. Apply (2.1) to the pair $x=E^R_{q,e}(u)$, $y=E^R_{q',e'}(v)$. The bound for
$k_{h_T}$ is the same shell estimate. $\square$

(d) Let $\delta\in(0,1]$. Choose $w_\delta$ continuous with compact support in $[0,\infty)$, $0\le w_\delta\le1$, $w_\delta=\mathbf 1_{[a,b]}$ off
$W_\delta:=[a-\delta,a+\delta]\cup[b-\delta,b+\delta]$ (if $a=0$: $w_\delta=1$ on $[0,b-\delta]$). For $T$ large, $a'_T,b'_T$ lie within $\delta$ of
$a,b$, so $|\mathbf 1_{I'_T}-w_\delta|\le\mathbf 1_{[a-\delta,a+\delta]}+\mathbf 1_{[b-\delta,b+\delta]}$ and $|\mathbf 1_{[a,b]}-w_\delta|\le$ the same. Then
$\mathcal K^R[\mathbf 1_{I'_T}]-k_{\mathbf 1_{[a,b]}}=(\mathcal K^R[w_\delta]-k_{w_\delta})+\mathcal K^R[\mathbf 1_{I'_T}-w_\delta]-k_{\mathbf 1_{[a,b]}-w_\delta}$; the first term tends to $0$ by
(b), and the other two are $\le2C\delta$ in $C^k$ in the limit by (c) (split each multiplier over the two windows). Let $\delta\to0$. (2.2) is
the case $a=\alpha$, $b=1$, $I'_T=I_T$. $\square$ [proved]

### 2.5 Localized kernels of smooth multipliers

**Lemma 2.5.** Let $w\in C^\infty_c(\mathbb R)$ be even. For all $\alpha,\beta$ and $N\ge0$ there is $C$ such that for $T\ge1$, $(q,e),(q',e')\in O(M)$,
$|a|,|b|\le r_0$, $x=\exp_{q,e}a$, $y=\exp_{q',e'}b$:
$$\big|\partial_a^\alpha\partial_b^\beta\,\mathcal K_T[w](x,y)\big|\le C\,T^{m+|\alpha|+|\beta|}\,\big(1+T\,d(x,y)\big)^{-N}.$$

*Proof.* Fix $k>m/2+\max(|\alpha|,|\beta|)$. Let $r:=d(x,y)$. If $Tr\le4$, (2.1) with $|w(s)|\le C(1+s^2)^{-k}$ and Lemma 2.3 give the bound.
Let $Tr>4$ and $S:=Tr/2>2$. Fix an even $\rho\in C^\infty(\mathbb R)$, $0\le\rho\le1$, $\rho=0$ on $[-\frac12,\frac12]$, $\rho=1$ off $(-1,1)$. With
$\hat w(\sigma)=\int w(s)e^{-i\sigma s}ds$ (even, Schwartz), define $g_2$ by $\hat g_2(\sigma):=\hat w(\sigma)\rho(\sigma/S)$ and $g_1:=w-g_2$, so $\hat g_1=\hat w(1-\rho(\cdot/S))$
is supported in $[-S,S]$ and $g_1,g_2$ are even and Schwartz.
*Step 1: $g_2$ is small.* $(1+s^2)^kg_2(s)=\frac1{2\pi}\int[(1-\partial_\sigma^2)^k\hat g_2](\sigma)e^{i\sigma s}d\sigma$, and by Leibniz (derivatives of $\rho(\cdot/S)$ are
bounded for $S\ge1$) $|(1-\partial^2_\sigma)^k\hat g_2(\sigma)|\le C_{k,N}(1+|\sigma|)^{-N-2}\mathbf 1_{|\sigma|\ge S/2}$. Hence
$\sup_s(1+s^2)^k|g_2(s)|\le C_{k,N}S^{-N}$, and by (2.1) and Lemma 2.3, $|\partial_a^\alpha\partial_b^\beta\mathcal K_T[g_2](x,y)|\le C S^{-N}T^{m+|\alpha|+|\beta|}$.
*Step 2: $g_1$ does not reach $(x,y)$.* $\mathcal K_T[g_1]=\mathcal K_T[w]-\mathcal K_T[g_2]$ is smooth (consequence (i) of §2.3). By Lemma 2.1 with
support of $\hat g_1$ in $[-S,S]$, $\langle g_1(\sqrt{P_c}/T)u,v\rangle=0$ whenever $d(\operatorname{supp}u,\operatorname{supp}v)>S/T=r/2$; taking $u,v$ supported in small balls around
any $(x',y')$ with $d(x',y')>r/2$ shows that the smooth kernel $\mathcal K_T[g_1]$ vanishes on the open set $\{d>r/2\}\ni(x,y)$, with all derivatives.
So $\partial_a^\alpha\partial_b^\beta\mathcal K_T[w](x,y)=\partial_a^\alpha\partial_b^\beta\mathcal K_T[g_2](x,y)$, bounded by Step 1 with $S^{-N}=2^N(Tr)^{-N}$. $\square$ [proved]

This is the method of Cheeger–Gromov–Taylor [CGT] and of Kerkyacharian–Petrushev [KP, Theorem 3.1] (Dirichlet spaces with doubling,
Poincaré and Davies–Gaffney/finite speed; there for $V=0$ and without derivatives; see also Filbir–Mhaskar [FM] for the manifold
version with Gaussian heat-kernel bounds). We give the proof because we need derivatives, the potential $V$, and the two-chart form.

**Corollary 2.6 (rescaled form).** For $w$ as in Lemma 2.5, $N\ge0$ and $|\alpha|,|\beta|\le k$ there is $C$ with, for $T\ge4/(\kappa r_0)$,
all $(q,e),(q',e')\in O(M)$ and $|u|,|v|\le4$:
$$(\kappa T)^{-m}\big|\partial_u^\alpha\partial_v^\beta\big[\mathcal K_T[w](E^4_{q,e}u,E^4_{q',e'}v)\big]\big|\le C\big(1+d_T(E^4_{q,e}u,E^4_{q',e'}v)\big)^{-N}.$$
*Proof.* $\partial_u=(\kappa T)^{-1}\partial_a$ and $(1+Td)^{-N}=(1+d_T/\kappa)^{-N}\le\kappa^N(1+d_T)^{-N}$. $\square$ [proved]

---

## 3. The limit field

$F_\infty$ is the centered stationary Gaussian field on $\mathbb R^m$ with covariance $k$ (spectral measure $\mu=(2\pi)^{-m}\mathbf 1_{\mathcal A}\,d\zeta$,
$\mathcal A=\{\alpha/\kappa\le|\zeta|\le1/\kappa\}$, which has non-empty interior since $\alpha<1$). $k$ is real, even and real-analytic with all
derivatives bounded. Jets of $F_\infty$ are defined through the covariance; for real coefficients,
$$\operatorname{Var}\Big(\sum_{(\gamma,z)}c_{\gamma,z}\,\partial^\gamma F_\infty(z)\Big)=\int\Big|\sum_{(\gamma,z)}c_{\gamma,z}(i\zeta)^\gamma e^{i\langle\zeta,z\rangle}\Big|^2d\mu(\zeta),\tag{3.1}$$
since $\mathbb E[\partial^\gamma F_\infty(z)\partial^{\gamma'}F_\infty(z')]=\partial^\gamma_z\partial^{\gamma'}_{z'}k(z-z')=\int(i\zeta)^\gamma e^{i\langle\zeta,z\rangle}\,\overline{(i\zeta)^{\gamma'}e^{i\langle\zeta,z'\rangle}}\,d\mu$.

**Lemma 3.1.** (a) $\operatorname{Cov}(F_\infty(0),\nabla F_\infty(0))=\operatorname{diag}(\sigma_0,\sigma_1I_m)$ with $\sigma_0=\mu(\mathbb R^m)>0$ and $\sigma_1=\int\zeta_1^2d\mu>0$.
(b) $\gamma_3:=\min_{A\in\operatorname{Sym}_m,|A|=1}\operatorname{Var}\big(\langle A,\nabla^2F_\infty(0)\rangle\mid F_\infty(0),\nabla F_\infty(0)\big)>0$.
(c) For every $u\ne0$ the Gaussian vector $(F_\infty(0),\nabla F_\infty(0),F_\infty(u),\nabla F_\infty(u))\in\mathbb R^{2m+2}$ is non-degenerate.

*Proof.* (a) $\mathbb E F\partial_iF=\int(-i\zeta_i)d\mu=0$ and $\mathbb E\partial_iF\partial_jF=\int\zeta_i\zeta_jd\mu=\sigma_1\delta_{ij}$ by the symmetries of $\mathcal A$.
(b) The conditional variance is $\min_{c_0\in\mathbb R,c\in\mathbb R^m}\operatorname{Var}(\langle A,\nabla^2F(0)\rangle-c_0F(0)-\langle c,\nabla F(0)\rangle)$, which by (3.1) equals
$\min\int|\langle A\zeta,\zeta\rangle+c_0+i\langle c,\zeta\rangle|^2d\mu\ge\min_{c_0}\int(\langle A\zeta,\zeta\rangle+c_0)^2d\mu$ (real and imaginary parts). This vanishes only
if $\langle A\zeta,\zeta\rangle$ is constant a.e. on $\mathcal A$, hence on its interior; then $\nabla_\zeta\langle A\zeta,\zeta\rangle=2A\zeta=0$ on an open set, so $A=0$.
The conditional variance is a continuous function of $A$ (a quadratic form, by (a)), so its minimum on the unit sphere is positive.
(c) If a real combination $a_0F(0)+\langle a,\nabla F(0)\rangle+b_0F(u)+\langle b,\nabla F(u)\rangle$ has variance $0$, by (3.1)
$\Psi(\zeta):=a_0+i\langle a,\zeta\rangle+e^{i\langle\zeta,u\rangle}(b_0+i\langle b,\zeta\rangle)$ vanishes $\mu$-a.e., hence on the interior of $\mathcal A$ (continuity),
hence on $\mathbb R^m$ ($\Psi$ is real-analytic). With $\epsilon:=u/|u|$ and $\zeta=s\epsilon$, $s\in\mathbb R$: $a_0+is\langle a,\epsilon\rangle+e^{is|u|}(b_0+is\langle b,\epsilon\rangle)=0$;
the functions $1,s,e^{is|u|},se^{is|u|}$ are linearly independent, so $a_0=b_0=\langle a,\epsilon\rangle=\langle b,\epsilon\rangle=0$. Then with $\zeta=s\epsilon+\theta$,
$\theta\perp\epsilon$: $\langle a,\theta\rangle+e^{is|u|}\langle b,\theta\rangle=0$ for all $s$, so $\langle a,\theta\rangle=\langle b,\theta\rangle=0$. Hence $a=b=0$. $\square$ [proved]

---

## 4. Verification of (H0)–(H5)

Constants: $\lambda_1:=\frac12\min(\sigma_0,\sigma_1)$, $\Lambda_1:=1+\max_{|\gamma|\le2m+8}\sup|\partial^\gamma k|$, $\lambda_3:=\frac12\gamma_3$. Recall
$F_p=\tilde f_T\circ E_p$ and $\mathbb E[F_p(v)F_p(w)]=K_{T,p}(v,w)$.

### 4.1 (H1)–(H3)

**Proposition 4.1.** There is $T_1$ such that for $T\ge T_1$ and every $p\in M$, (H1), (H2), (H3) hold with $\lambda_1,\Lambda_1,\lambda_3$.

*Proof.* $\mathbb E[\partial^\gamma F_p(v)\partial^{\gamma'}F_p(w)]=\partial_v^\gamma\partial_w^{\gamma'}K_{T,p}(v,w)\to\partial_v^\gamma\partial_w^{\gamma'}k(v-w)$ uniformly in $p$ and
$v,w\in\bar B(0,4)$, $|\gamma|,|\gamma'|\le m+4$, by (2.2) ($R=4$, $k=2m+8$). (H1): by stationarity and Lemma 3.1(a) the limit of $\operatorname{Cov}J_p(v)$
is $\operatorname{diag}(\sigma_0,\sigma_1I)\ge2\lambda_1I$. (H2): the limits are bounded by $\Lambda_1-1$. (H3): let $\Sigma$ be the covariance of
$(J_p(v),\nabla^2F_p(v))$ and $\mathfrak S(\Sigma)$ the Schur complement, i.e. the quadratic form
$A\mapsto\operatorname{Var}(\langle A,\nabla^2F_p(v)\rangle\mid J_p(v))$. On $\{\Sigma:\Sigma_{JJ}\ge\lambda_1I\}$, $\mathfrak S$ is continuous, uniformly on bounded sets; $\Sigma$
converges uniformly to the limit covariance, for which $\mathfrak S\ge\gamma_3$ on the unit sphere (Lemma 3.1(b)). $\square$ [proved]

### 4.2 (H0)

**Proposition 4.2.** For $T\ge T_1$: the charts $E_p$ exist; almost surely $0$ is a regular value of $f_T$; and
$\mathbb EN(f_T)^2<\infty$, $\mathbb E\Omega(f_T)^2<\infty$.

*Proof.* Charts: §1.3. *Regular value.* [KVL, Lemma 6.1] (Bulinskaya): *if $U\subset\mathbb R^d$ is open, $K\subset U$ compact and
$W:U\to\mathbb R^{d'}$, $d'>d$, a random field with $C^1$ paths such that each $W(v)$ has a density bounded by $D_0$ on $\{|w|\le1\}$, uniformly
in $v\in U$, then a.s. $W$ has no zero in $K$.* (Proof, for completeness: take $U''$ open with $K\subset U''$, $\bar U''\subset U$ compact,
$r':=\operatorname{dist}(K,\mathbb R^d\setminus U'')$, and $E_A:=\{\sup_{\bar U''}|DW|\le A\}$. On $E_A$, a zero $v_0\in K$ gives $|W|\le A|v-v_0|$ on $B(v_0,r')$, so
$\operatorname{Leb}\{v\in U'':|W(v)|\le\epsilon\}\ge\omega_d(\epsilon/A)^d$ for $\epsilon\le\min(1,Ar')$, while its expectation is $\le\operatorname{Leb}(U'')D_0\omega_{d'}\epsilon^{d'}$; by
Markov, $P(E_A\cap\{\text{zero in }K\})\lesssim_A\epsilon^{d'-d}\to0$, and $P(E_A^c)\to0$ as $A\to\infty$.) Apply it to
$W=J_q:B(0,2)\to\mathbb R^{m+1}$, $K=\bar B(0,1)$, with $D_0=(2\pi\lambda_1)^{-(m+1)/2}$ by (H1), and cover $M$ by finitely many $E_q(B(0,1))$. *Moments.* If $0$ is a regular value of $f$, then $\Omega(f)\le\#\operatorname{Crit}(f)$: on the
closure of a nodal domain $U$, $|f|$ attains its maximum at a point of $U$ ($|f|>0$ on $U$, $=0$ on $\partial U$), a local extremum of $f$; nodal
domains are disjoint. With Lemma 6.1, $N(f),\Omega(f)\le\#\operatorname{Crit}(f)+b_1(M;\mathbb F_2)$. Now **[GS, Theorem 1.6]**: *let $p,d$ be positive
integers, $M$ a smooth manifold of dimension $d$ and $f$ a Gaussian random field from $M$ to $\mathbb R$ with a.s. $C^{p+1}$ sample paths; assume
that for every $x\in M$ there exists a chart $\phi$ defined around $x$ such that the Gaussian vector $(\partial^\alpha_\phi f(x))_{|\alpha|\le p}$ is
non-degenerate; then for every compact $K\subset M$, $\mathbb E[\#Z(\nabla f,K)^p]<+\infty$* (here $\partial^\alpha_\phi f:=\partial^\alpha(f\circ\phi^{-1})\circ\phi$).
Take $p=2$, $K=M$, $\phi=E_x^{-1}$: $f_T$ is smooth, and the covariance of $(F_x(0),\nabla F_x(0),(\partial^\gamma F_x(0))_{|\gamma|=2})$ has determinant
$\det\operatorname{Cov}J_x(0)\cdot\det(\text{conditional covariance of the second derivatives})>0$ by (H1) and (H3). So
$\mathbb E(\#\operatorname{Crit}f_T)^2<\infty$. $\square$ [proved]

### 4.3 Decorrelation at large distances (the far part of (H4))

**Proposition 4.3.** For every $\eta>0$ there are $R_1(\eta)\ge1$ and $T(\eta)$ such that for $T\ge T(\eta)$, all $p,q\in M$ and $|v|,|w|\le2$
with $d_T(E_pv,E_qw)\ge R_1(\eta)$:
$$\big|\partial_v^\alpha\partial_w^\beta\,\mathbb E[F_p(v)F_q(w)]\big|\le\eta\qquad(|\alpha|,|\beta|\le1).$$

*Proof.* $\mathbb E[F_p(v)F_q(w)]=(\kappa T)^{-m}\mathcal K_T[\mathbf 1_{I_T}](E_pv,E_qw)$. Let $\delta\in(0,1]$, with $\delta<\alpha/2$ if $\alpha>0$. Choose an even
$w_\delta\in C^\infty_c(\mathbb R)$ with $0\le w_\delta\le1$: if $\alpha>0$, $\operatorname{supp}w_\delta\cap[0,\infty)\subset(\alpha-\delta,1+\delta)$ and $w_\delta=1$ on
$[\alpha+\delta,1-\delta]$; if $\alpha=0$, $\operatorname{supp}w_\delta\subset(-1-\delta,1+\delta)$ and $w_\delta=1$ on $[-1+\delta,1-\delta]$. For $T\ge\sqrt c/\delta$ the edges of
$I_T$ are within $\delta$ of $\alpha$ and $1$, so on $[0,\infty)$
$$\mathbf 1_{I_T}=w_\delta+h_T,\qquad|h_T|\le\mathbf 1_{[\alpha-\delta,\alpha+\delta]}+\mathbf 1_{[1-\delta,1+\delta]} .$$
*Smooth part.* By Corollary 2.6 ($N=1$), $(\kappa T)^{-m}|\partial_v^\alpha\partial_w^\beta\mathcal K_T[w_\delta](E_pv,E_qw)|\le C_\delta(1+d_T(E_pv,E_qw))^{-1}$.
*Edge part.* By Lemma 2.4(c) (two charts, $R=4$, $s_0\in\{\alpha,1\}$), $\limsup_T$ of the corresponding quantity for $h_T$ is at most $2C\delta$,
uniformly in $p,q,v,w$, **whatever the distance**. Choose $\delta$ with $2C\delta\le\eta/4$, then $R_1(\eta)$ with $C_\delta(1+R_1)^{-1}\le\eta/2$, then
$T(\eta)\ge\max(\sqrt c/\delta,4/(\kappa r_0))$ such that the edge part is $\le\eta/2$ for $T\ge T(\eta)$. $\square$ [proved]

*What this does at antipodal-type points.* The edge part is controlled only by the diagonal values (2.1) and is $O(\delta)$, not $O(T^{-1})$. On the
round $\mathbb S^2$ the normalized kernel at antipodal points is of exact order $1/T$ (Remark 7.2); the proposition does not see this, and does
not need to: it asks only that the normalized cross-covariance be small, uniformly over all pairs at rescaled distance $\ge R_1$, including
pairs joined by many geodesics. No geodesic-flow or conjugate-point information enters.

### 4.4 The near part of (H4), and (H4)

**Proposition 4.4.** For $0<r\le R<\infty$ there are $c(r,R)>0$ and $T(r,R)$ such that $\det\operatorname{Cov}(J_p(v),J_q(w))\ge c(r,R)$ whenever
$T\ge T(r,R)$, $|v|,|w|\le2$ and $r\le d_T(E_pv,E_qw)\le R$.

*Proof.* Let $x:=E_pv$, $y:=E_qw$, $R':=R+4$, and let $\tilde E:=E^{R'}_{x,e}$ for some frame $e$ at $x$ ($T\ge R'/(\kappa r_0)$). Then $y=\tilde E(u_y)$
with $|u_y|=d_T(x,y)\in[r,R]$. Put $\tilde F:=\tilde f_T\circ\tilde E$, $\tilde J(u):=(\tilde F(u),\nabla\tilde F(u))$. By (2.2) with radius $R'$, the covariance of
$(\tilde J(0),\tilde J(u_y))$ converges, uniformly in $x$, $e$ and $|u_y|\le R$, to that of $(J_\infty(0),J_\infty(u_y))$, whose determinant is positive
and continuous in $u$, hence $\ge2c'(r,R)>0$ on $\{r\le|u|\le R\}$ (Lemma 3.1(c)). So $\det\operatorname{Cov}(\tilde J(0),\tilde J(u_y))\ge c'$ for $T$
large. Near $v$, $E_p=\tilde E\circ\psi_1$ with $\psi_1:=\tilde E^{-1}\circ E_p$, so $J_p(v)=\operatorname{diag}(1,D\psi_1(v)^T)\tilde J(0)$; likewise
$J_q(w)=\operatorname{diag}(1,D\psi_2(w)^T)\tilde J(u_y)$. All three charts satisfy $\frac12|\eta|\le|dE\eta|_{g_T}\le2|\eta|$, so $\|D\psi_i\|,\|D\psi_i^{-1}\|\le4$ and
$|\det D\psi_i|\ge4^{-m}$. Hence $\det\operatorname{Cov}(J_p(v),J_q(w))\ge4^{-4m}c'=:c(r,R)$. $\square$ [proved]

**Proposition 4.5 ((H4)).** For $r\in(0,1]$ put $\eta:=\lambda_1/(2(m+1))$, $R_1:=R_1(\eta)$ (Proposition 4.3),
$c(r):=\min\big(c(r,R_1),(3/4)^{m+1}\lambda_1^{2m+2}\big)$, $L(r):=\max(T_1,T(\eta),T(r,R_1))$. Then (H4) holds.

*Proof.* If $d_T(E_pv,E_qw)\le R_1$, Proposition 4.4. Otherwise write $\operatorname{Cov}(J_p(v),J_q(w))=\begin{pmatrix}\mathsf A&\mathsf B\\ \mathsf B^T&\mathsf C\end{pmatrix}$
with $\mathsf A,\mathsf C\ge\lambda_1I_{m+1}$ (H1) and, by Proposition 4.3, entries of $\mathsf B$ at most $\eta$, so $\|\mathsf B\|\le(m+1)\eta=\lambda_1/2$. Then
$\det=\det\mathsf A\,\det\mathsf C\,\det(I-\mathsf C^{-1/2}\mathsf B^T\mathsf A^{-1}\mathsf B\mathsf C^{-1/2})\ge\lambda_1^{2m+2}(1-\tfrac14)^{m+1}$. $\square$ [proved]

### 4.5 (H5): bumps, sites, Gram matrix, tails

Fix $\chi\in C^\infty_c((\alpha,1))$, $\chi\ge0$, $\chi\not\equiv0$, with $\operatorname{supp}\chi\subset[\alpha+\delta_\chi,1-\delta_\chi]$, $\delta_\chi>0$; $s\mapsto\chi(|s|)$ is even
and in $C^\infty_c(\mathbb R)$ (it vanishes near $0$). Then $k_\chi(0)=(2\pi)^{-m}\int\chi(\kappa|\zeta|)d\zeta>0$ and, since $|\zeta|\le1/\kappa$ on the support,
for $|z|\le2$: $|\langle\zeta,z\rangle|\le2/\kappa=\frac12$ and
$$k_\chi(z)=(2\pi)^{-m}\int\chi(\kappa|\zeta|)\cos\langle\zeta,z\rangle\,d\zeta\ \ge\ \cos(\tfrac12)\,k_\chi(0)\ \ge\ 0.87\,k_\chi(0).\tag{4.1}$$
(This is where $\kappa=4$ is used.) Put $\lambda:=5/(8k_\chi(0))$, so $\lambda k_\chi\ge0.54$ on $\bar B(0,2)$.

*Bumps lie in $H_T$.* Let $T_\chi:=(c/((\alpha+\delta_\chi)^2-\alpha^2))^{1/2}$. For $T\ge T_\chi$, $\chi(\tau_j/T)\ne0$ forces
$\mu_j=\tau_j^2-c\in[(\alpha+\delta_\chi)^2T^2-c,(1-\delta_\chi)^2T^2]\subset[\alpha^2T^2,T^2]$, i.e. $j\in\Lambda_T$. Define for $p\in M$
$$\varphi_p:=\lambda\,s_T^{-1/2}\sum_{j\in\Lambda_T}\chi(\tau_j/T)\varphi_j(p)\,Y_j\in H_T,\qquad\text{i.e.}\qquad\varphi_p(x)=\lambda\,(\kappa T)^{-m}\mathcal K_T[\chi](x,p),$$
and $\langle\varphi_p,\varphi_{p'}\rangle_{H_T}=\lambda^2(\kappa T)^{-m}\mathcal K_T[\chi^2](p,p')$.

*Packing in $M_T$.* By compactness there are $0<c_0\le C_0$ with $c_0s^m\le\operatorname{vol}_g B_g(x,s)$ for $0<s\le\operatorname{diam}M$ and
$\operatorname{vol}_gB_g(x,s)\le C_0s^m$ for all $s>0$; in $M_T$ the same holds for $B_T(x,r)$, $r\le\kappa T\operatorname{diam}M$. Let $\{p_j\}$ be
$\rho$-separated in $M_T$, $\rho\ge1$, $\rho\le\kappa T\operatorname{diam}M$. The balls $B_T(p_j,\rho/2)$ are disjoint, so
$\#\{j:d_T(x,p_j)<s\}\le(C_0/c_0)(1+2s/\rho)^m$ for every $x$ and $s>0$. With $N:=m+2$ this gives, with $C_P$ depending only on $m,c_0,C_0$:
$$\textstyle\sum_j(1+d_T(x,p_j))^{-N}\le C_P,\qquad\sum_{j\ne i}(1+d_T(p_i,p_j))^{-N}\le C_P\rho^{-N},\qquad\int_{M_T}(1+d_T(x,p))^{-N}dV_T(x)\le C_P .\tag{4.2}$$
(First: count $j$ with $n\le d_T<n+1$; second: $n\rho\le d_T<(n+1)\rho$, $n\ge1$; third: $\operatorname{vol}_TB_T(p,n+1)\le C_0(n+1)^m$.) A maximal
$\rho$-separated set is $\rho$-dense, so $J\ge\operatorname{vol}(M_T)/(C_0\rho^m)$.

**Proposition 4.6 ((H5)).** (H5) holds with $\rho_0:=12$, $c_J(\rho):=1/(C_0\rho^m)$, the sites a maximal $\rho$-separated set of $M_T$, the
bumps $\varphi_{p_j}$, and constants $C_\Phi,C_G,C_s$ and $\varepsilon(\rho)=C\rho^{-m-2}$ independent of $T\ge L_5(\rho)$.

*Proof.* Let $C_2$ be the constant of Corollary 2.6 for $w\in\{\chi,\chi^2\}$, $N=m+2$, orders $\le3$.
(i) $\Phi_j(v)=\varphi_{p_j}(E_{p_j}v)=\lambda\,\mathcal K^4_{T,p_j,e(p_j)}[\chi](v,0)\to\lambda k_\chi(v)$ in $C^3(\bar B(0,3))$ uniformly (Lemma 2.4(b)), so for $T$ large
$\Phi_j\ge0.54-0.04>\frac12$ on $\bar B(0,2)$ by (4.1), and $\|\Phi_j\|_{C^3}\le\lambda\|k_\chi\|_{C^3}+1=:C_\Phi$.
(ii) $|G_{ij}|\le\lambda^2C_2(1+d_T(p_i,p_j))^{-N}$, so by Schur's test and (4.2) $\|G\|_{op}\le\max_i\sum_j|G_{ij}|\le\lambda^2C_2(1+C_P)=:C_G$.
(iii) If $E_q(v)=x$, $|v|\le1$, $|\gamma|\le2$: $|\partial_v^\gamma[\varphi_{p_j}(E_qv)]|=\lambda(\kappa T)^{-m}|\partial_v^\gamma\mathcal K_T[\chi](E_qv,E_{p_j}0)|\le\lambda C_2(1+d_T(x,p_j))^{-N}$.
Sum over $j$ with (4.2): $\sum_j\|\varphi_{p_j}\|_{[x]}\le\lambda C_2C_P$; and $\int_{M_T}|\varphi_{p_j}|dV_T\le\lambda C_2C_P$. Put $C_s:=\lambda C_2C_P$.
(iv) For $|v|\le3$, $d_T(E_{p_i}v,p_i)=|v|\le3$, so for $\rho\ge12$ and $j\ne i$, $d_T(E_{p_i}v,p_j)\ge d_T(p_i,p_j)/2$, and
$\|\varphi_{p_j}\circ E_{p_i}\|_{C^3(\bar B(0,3))}\le\lambda C_22^N(1+d_T(p_i,p_j))^{-N}$; by (4.2) the sum over $j\ne i$ is $\le\lambda C_22^NC_P\rho^{-N}=:\varepsilon(\rho)$.
$L_5(\rho)$: $T\ge\max(T_\chi,4/(\kappa r_0),\rho/(\kappa\operatorname{diam}M))$ and large enough for (i). $\square$ [proved]

---

## 5. Proof of Theorem 2(a)

Let $T_*:=\max(T_1,T_\chi,4/(\kappa r_0),1)$ and $\mathcal L:=[T_*,\infty)$, $M_L:=M_T$, $f_L:=\tilde f_T$. For $T\in\mathcal L$: (H0) by Proposition 4.2,
(H1)–(H3) by Proposition 4.1, (H4) by Proposition 4.5 (with $L(r)$ there), (H5) by Proposition 4.6 (with $L_5(\rho)$ there); all constants
are independent of $T$, of the points and of the frames. Theorem C gives $c_*>0$, $\rho_*\ge12$, $L_*$ with, for $T\ge T_0:=\max(T_*,L_*)$,
$$\operatorname{Var}N(f_T)=\operatorname{Var}N(\tilde f_T)\ge c_*\,c_J(\rho_*)\operatorname{vol}(M_T)=\frac{c_*\,\kappa^m\operatorname{vol}(M,g)}{C_0\,\rho_*^m}\,T^m=:c\,T^m .$$
$c$ and $T_0$ depend on $(M,g,V,\alpha)$ (through $c$, $\chi$, $r_0$, $C_0$, the convergence rates in Lemma 2.4 and the constants of Theorem C),
and are not effective. $\square$ [proved]

---

## 6. Nodal domains: Theorem 2(b)

**Lemma 6.1.** Let $M$ be closed and connected, $f\in C^\infty(M)$ with $0$ a regular value, $N=N(f)$, $\Omega=\Omega(f)$. For every field
$\mathbb F$: $\ \Omega-1\le N\le\Omega-1+b_1(M;\mathbb F)$. In particular $N\le\Omega-1+b_1(M;\mathbb F_2)$ (and even $\le\Omega-1+b_1(M;\mathbb Q)$).

*Proof.* If $Z:=f^{-1}(0)=\emptyset$, then $N=0$, $\Omega=1$. Otherwise $Z$ is a closed hypersurface with components $Z_1,\dots,Z_N$. Since
$\nabla f\ne0$ on $Z$, the map $(z,s)\mapsto\exp_z(s\nabla f(z)/|\nabla f(z)|)$ is, for small $\varepsilon>0$, a diffeomorphism of $Z\times(-\varepsilon,\varepsilon)$
onto an open neighbourhood $W$ of $Z$, with $\pm f>0$ on $Z\times(0,\pm\varepsilon)$ (tubular neighbourhood; $Z$ compact). Put $A:=W$, $B:=M\setminus Z$;
then $A\cup B=M$ and $A\cap B\cong Z\times((-\varepsilon,0)\cup(0,\varepsilon))$ has $2N$ components. Every component $U$ of $B$ contains one of
these: $\bar U\cap Z\ne\emptyset$ ($M$ is connected and $U$ is open and closed in $B$), and near $z\in\bar U\cap Z$ the set $U$ meets, hence
contains, a connected collar piece. So $\Omega\le2N<\infty$. The Mayer–Vietoris sequence with coefficients in $\mathbb F$,
$$H_1(M)\xrightarrow{\ \partial\ }H_0(A\cap B)\xrightarrow{\ i\ }H_0(A)\oplus H_0(B)\xrightarrow{\ j\ }H_0(M)\to0,$$
is exact, with dimensions $b_1(M;\mathbb F)$, $2N$, $N+\Omega$, $1$ ($A\simeq Z$). So $\dim\operatorname{im}i=\dim\ker j=N+\Omega-1$ and
$\dim\ker i=2N-(N+\Omega-1)=N-\Omega+1$; and $\ker i=\operatorname{im}\partial$ has dimension between $0$ and $b_1(M;\mathbb F)$. $\square$ [proved]

(On $\mathbb S^m$ this gives $\Omega=N+1$, as in N094 item (2); on $\mathbb T^m$ it gives Rozenshein's $V-1\le N\le V+m-1$, weaker than the
sharp $N\le V\le N+1$ of [TV] Corollary B, which uses the cup-product structure of $\mathbb T^m$.)

**Proof of Theorem 2(b).** The inequalities are Lemma 6.1. For $T\ge T_0$, $0$ is a.s. a regular value of $f_T$ (Proposition 4.2), so
$\mathcal E:=N(f_T)-\Omega(f_T)+1\in[0,b]$ a.s., $b:=b_1(M;\mathbb F_2)$, and $\operatorname{Var}\mathcal E\le b^2/4$. As $\Omega=N+1-\mathcal E$ and all second
moments are finite (Proposition 4.2), $(\operatorname{Var}\Omega)^{1/2}\ge(\operatorname{Var}N)^{1/2}-(\operatorname{Var}\mathcal E)^{1/2}\ge(cT^m)^{1/2}-b/2$. For
$T\ge T_0':=\max(T_0,(b^2/c)^{1/m})$ this is $\ge\frac12(cT^m)^{1/2}$, so $\operatorname{Var}\Omega(f_T)\ge c'T^m$ with $c':=c/4$. $\square$ [proved]

---

## 7. Remarks

**7.1 What is used about the band.** Only: (i) the local limit is the same at every point and its spectral measure has non-empty interior
(Lemma 3.1); (ii) a smooth multiplier $\chi\ge0$ fits strictly inside the band (bumps in $H_T$); (iii) the edges of the band, after the shift
by $c$, converge to fixed multiples of $T$ (Lemma 2.4(d), Proposition 4.3). Replacing $T$ by $\beta T$, the theorem holds verbatim for bands
$[\alpha T,\beta T]$, $0\le\alpha<\beta$. Nothing is assumed about the geodesic flow, conjugate points, or isometries.

**7.2 Antipodal points (where the kernel is of order $T^{m-1}$).** On the round $\mathbb S^2$ ($V=0$), $t_l=\sqrt{l(l+1)}$, the band is
$l_0\le l\le l_1$ with $l_1=\lfloor\sqrt{T^2+1/4}-1/2\rfloor\sim T$, $l_0\sim\alpha T$, and by the addition theorem
$K_T(x,y)=\frac1{4\pi}\sum_{l=l_0}^{l_1}(2l+1)P_l(\cos\theta)$. Since $P_l(-1)=(-1)^l$ and $\sum_{l=0}^n(-1)^l(2l+1)=(-1)^n(n+1)$,
$$\frac{K_T(x,-x)}{K_T(x,x)}=\frac{(-1)^{l_1}(l_1+1)+(-1)^{l_0}l_0}{(l_1+1)^2-l_0^2}=\begin{cases}(-1)^{l_1}/(l_1+1-l_0),&l_0\equiv l_1\pmod2,\\(-1)^{l_1}/(l_1+1+l_0),&\text{otherwise,}\end{cases}$$
of exact order $1/T$; unnormalized, $K_T(x,-x)$ is of order $T=T^{m-1}$. [proved] This is the regime of "points joined by many geodesics".
Proposition 4.3 handles it without knowing this: the smooth part of the multiplier is negligible at rescaled distance $\ge R_1$ by finite
propagation speed, whatever the geodesics do, and the edge part is $O(\delta)$ by Cauchy–Schwarz against the diagonal. For comparison, the
sharp local Weyl law of Hörmander [Hö68, Thm 4.4] (with derivatives near the diagonal: [CH16, (4)–(5)], for $V=0$) gives remainders
$O(T^{m-1})$; we use neither it nor any off-diagonal rate.

**7.3 Upper bounds.** We do not bound $\operatorname{Var}N(f_T)$ from above. The normalized band kernel decays only like
$(1+d_T)^{-(m+1)/2}$ near the diagonal (Bessel asymptotics of $k$), so even the order $T^m$ of the variance from above is open here; compare
N094 item (3) for the trigonometric ball ($T^m\lesssim\operatorname{Var}N\lesssim T^{(3m-1)/2}$).

**7.4 Conventions.** (a) If the negative eigenvalues are included in the band when $\alpha=0$, i.e. $f_T=\sum_{\mu_j\le T^2}\xi_j\varphi_j$, then
$K_T=\mathcal K_T[\mathbf 1_{[0,b_T/T]}]$ and everything goes through (Lemma 2.4(d) with $a=a'_T=0$; Proposition 4.3 with the left window at $0$;
bumps are unchanged). (b) The theorem concerns $f_T$ as defined; $N$ and $\Omega$ are scale invariant, so normalizing $f_T$ by
$D_T^{-1/2}$, $T^{-m/2}$ or pointwise by $K_T(x,x)^{-1/2}$ changes nothing (the last is a positive smooth function for $T$ large, by (2.2)).

**7.5 Why $\alpha<1$.** For monochromatic windows $[T-\omega,T]$ ($\alpha=1$) there is no room for a smooth multiplier of width $\asymp T$
inside the band, and the band is itself a thin window: the edge part of Proposition 4.3 is then the whole kernel, which need not decorrelate
(on the round $\mathbb S^m$, spherical harmonics satisfy $f(-x)=\pm f(x)$). This is the spherical-harmonics case listed under "What remains" on the
N094 sheet.

**7.6 The round-sphere fallback** (Gegenbauer kernels, needlets) suggested in the plan is not needed: §§2–4 cover every closed $(M,g)$,
the round $\mathbb S^m$ included.

---

## 8. Numerics (evidence only; [numerical])

Script `code_A/s2_band_checks.py`, output `code_A/s2_band_checks_output.txt` (run with `nice -n 10`, 2 threads, under one second).
Round $\mathbb S^2$, $V=0$, $\kappa=4$, rescaled distance $D=4T\theta$, $\alpha\in\{0,\frac12\}$, $T\in\{25,50,100,200\}$:
- the computed $K_T(x,-x)/K_T(x,x)$ agrees with the formula of Remark 7.2 to all printed digits ($T\,k_T(\pi)=\pm1$ for $\alpha=0$, and
  $\in\{\pm\frac23,\pm2\}$ for $\alpha=\frac12$);
- the largest entry of the normalized two-point cross-covariance of the 1-jets over $D\ge R$ decreases in $R$ and, for $R=160$, in $T$
  ($0.080,0.040,0.026,0.025$ for $\alpha=0$; $0.074,0.048,0.029,0.028$ for $\alpha=\frac12$);
- the smallest two-point 1-jet determinant over $D\ge r$ is positive and stable in $T$: $\approx5\cdot10^{-12}$ ($r=1$), $\approx3.8\cdot10^{-6}$
  ($r=4$), $\approx0.25$–$0.29$ ($r=16$); it scales like $D^{10}$ as $D\to0$, as expected for two 1-jets in dimension $2$ (orders $D,D^3,D$
  for the three degenerating combinations);
- the bump kernel $\chi(\sqrt{P+1}/T)(\cdot,p)$, normalized at $p$, is $0.98$ ($\alpha=0$) and $0.96$ ($\alpha=\frac12$) at $D=2$ (compare (4.1):
  $\ge0.87$), and its maximum over $D\ge256$ is $\approx10^{-5}$ ($\alpha=0$) and $\approx7\cdot10^{-4}$ ($\alpha=\frac12$), independently of $T$.

---

## 9. Literature and novelty

**Verdict: NEW AS FAR AS WE CAN TELL** for the volume-order lower bound $\operatorname{Var}N(f_T)\ge cT^m$ (and for any power-of-$T$ lower bound)
on a general closed $(M,g)$, for every $m\ge2$, with or without potential. **Partly known on the round $\mathbb S^2$:** there the ensemble
($\alpha<1$, $V=0$) is isotropic, $C^{3+}$-smooth uniformly at scale $1/T$, and its normalized kernel decays like a power of the distance
all the way to the antipodal point (order $1/T$ there, Remark 7.2), so it appears to be "regular" in the sense of [NS20] (§II there: isotropy,
uniform $C^{3+\nu}$ smoothness, $|K_L(x,y)|\lesssim(1+d_L(x,y))^{-\gamma}$), and [NS20, Theorem] then gives $\operatorname{Var}N\ge T^\sigma$ for a small
unquantified $\sigma>0$. [NS20] do not state this example (they say "there are many natural regular Gaussian ensembles" and treat spherical
harmonics separately, since antipodal symmetry violates their decay condition); we have not checked the uniform $C^{3+\nu}$ bound beyond
what Lemma 2.4 gives. Nothing comparable is stated for $m\ge3$ or without isometries. The N094 sheet already records [NS20] for "regular
isotropic ensembles on $\mathbb S^2(L)$".

**What is in print about these ensembles** (abstracts or relevant sections read; sources in /tmp only):
- Sarnak–Wigman [SW] (arXiv 1312.7858, 1510.08500): band-limited ensembles on general $(M,g)$, $V=0$; local limits, $N\sim c\operatorname{vol}(M)T^m$ in probability
  ((1.4) there, via [NS16]), limiting distribution of topologies and nestings. First-order laws only.
- Nazarov–Sodin [NS16]: law of large numbers for $N/\operatorname{vol}$ for ensembles with translation-invariant local limits (Theorem 3 there). No
  variance bounds. [NS20]: $\operatorname{Var}N\ge L^\sigma$ for regular isotropic ensembles on $\mathbb S^2(L)$ and for spherical harmonics.
- Gayet–Welschinger [GW-u] (1503.01582): for elliptic self-adjoint pseudo-differential $P$ (including $-\Delta+V$), $\alpha=0$, every closed
  hypersurface type appears in balls of radius $L^{-1}$ with probability $\ge p_\Sigma$, hence $\mathbb E b_i\gtrsim L^{n}$; [GW-b] (1406.0934): upper
  bounds for expected Betti numbers. Means only.
- Beliaev–Wigman [BW] (1606.05766, nodal domain volumes), Eswarathasan–Wigman (1910.10784, directions), Canzani–Sarnak (1412.4437,
  1701.00034, monochromatic topology), Rivera (1611.02018, 1801.06999, expected components), Beliaev–Muirhead–Wigman [BMW] (1901.09000,
  mean conservation and connectivity measures), Muirhead–Wigman (2406.09659, giant component for spherical ensembles), Gayet (2104.05276,
  high excursion sets): means, limit measures, or percolation; no variance lower bounds.
- Stecconi–Todino [ST] (2607.09946): variance of the **nodal volume** of Riemannian random waves, of exact order $1/D_T$ (relative) for every
  non-monochromatic window on any compact manifold. Gass (2005.06389): a.s. nodal volume. Ancona–Gass–Letendre–Stecconi (2501.10226): cumulants of
  nodal volume and critical points. Local functionals only; component counts are non-local.
- Beliaev–Muirhead–Rivera [BMR20] (1811.08169): covariance formula for topological events on manifolds; strong mixing and lower concentration
  (upper bounds on lower tails). Beliaev–McAuley–Muirhead [BMM24, BMM25], McAuley [McA26]: Euclidean variance asymptotics and CLTs.
- Canzani–Hanin [CH16] and Hörmander [Hö68]: local Weyl law with remainder (not needed here).
- Concentration (upper bounds on fluctuations), monochromatic ensembles in dimension 2 only: Nazarov–Sodin (spherical harmonics),
  Rozenshein (arithmetic random waves), Priya (2012.10302, plane waves and small balls). Wigman's survey (2206.10020, §3.7) notes
  that for monochromatic waves on general manifolds no nontrivial lower bound is known even for the variance of the nodal *volume*.

**Searches (arXiv API, Dec. 21, 2026):** `abs:"band-limited" AND abs:variance` (20 hits), `abs:"band limited" AND abs:nodal` (10),
`abs:"band-limited" AND abs:components` (100, scanned for nodal/topology titles), `abs:"nodal domains" AND abs:variance AND abs:manifold` (0),
`abs:"nodal components" AND abs:variance` (1), `abs:"number of nodal" AND abs:fluctuations` (4), `abs:"random waves" AND abs:"nodal domains"
AND abs:variance` (0), `abs:"Riemannian manifold" AND abs:"nodal" AND abs:"lower bound" AND abs:variance` (0), `au:Wigman AND abs:variance` (19),
`au:Stecconi AND abs:nodal` (6), `au:Gayet AND abs:random` (14), `abs:"monochromatic" AND abs:variance AND abs:components` (3),
`abs:"nodal domains" AND abs:"band-limited"` (1), `abs:"Betti numbers" AND abs:variance AND abs:random` (9), `abs:"connected components" AND
abs:"Riemannian manifold" AND abs:variance` (0), `abs:"random waves" AND abs:Riemannian AND abs:variance` (4), `abs:"spectral projector" AND
abs:nodal` (0), `au:Sodin AND abs:variance` (9), `au:Muirhead AND abs:variance` (2), `au:Canzani AND abs:random` (9), `au:Beliaev AND
abs:manifold` (4), `abs:"nodal set" AND abs:"lower bound" AND abs:variance` (0), `abs:"number of nodal domains" AND abs:variance` (1),
`abs:"Riemannian random waves"` (4); plus the abstracts of 2607.09946, 1503.01582, 2006.07730, 1811.08169, 2104.05276, 2005.06389,
1611.02018, and the variance passages of [NS20], [BMW], [BW] and Wigman's 2023 survey. Web searches (general search engine, same day):
"variance number of nodal domains band-limited random functions Riemannian manifold lower bound", "fluctuations number of nodal
components random waves compact manifold variance order volume", "lower bound variance number of nodal components Gaussian ensemble
compact manifold 2026 arXiv", "\"band-limited\" random functions \"number of nodal domains\" variance central limit theorem manifold"
(hits: [NS20], [ST], [BW], Wigman's survey, Priya, Gass, Canzani–Hanin, Rivera's thesis; none with a lower bound for the component
count beyond [NS20]). No lower bound for $\operatorname{Var}N$ or $\operatorname{Var}\Omega$ of band-limited ensembles on manifolds was found
other than [NS20] on $\mathbb S^2$.

**Credit for the method.** The one-bump mechanism is [NS20, §13.6] with a Hoeffding projection (as recorded for N094 item (4)); Theorem C is
[TV]. The localized-kernel estimate is the method of [CGT], [Sik], [KP, Theorem 3.1]; the heat kernel input is [BGV, Theorem 2.30]. New here:
the verification of (H1)–(H5) on an arbitrary $(M,g)$ with potential, in particular the uniform two-point non-degeneracy at all distances
without geodesic hypotheses (Proposition 4.3), and Lemma 6.1 in this generality (elementary).

---

## 10. Steps an auditor should attack hardest

1. **(S1) from [BGV, Theorem 2.30].** The passage from half-densities to the scalar kernel with respect to $dV_g$; that $P_c$ is a generalized
   Laplacian whose connection is trivial; $\Theta_0(x,x)=1$ ($\Phi_0=\tau$, $j(x,x)=1$). Only smoothness of $\Theta_i$ and $\Theta_0(x,x)=1$ are
   used, and the remark after (S1) says what survives if only $0<\Theta_0(x,x)$ were known.
2. **Uniformity over $O(M)$ in Lemma 2.4(a).** The expansion $\mathcal D_{q,e}(a,b)=|a-b|^2+O(|(a,b)|^4)$ with derivative bounds uniform over frames,
   and the cost of composing $C^\ell(M\times M)$ remainders with rescaled normal charts.
3. **Lemma 2.4(b)–(d).** The Stone–Weierstrass approximation with error $\le\varepsilon e^{-s^2}$ (not merely $\le\varepsilon$) is what makes the
   Cauchy–Schwarz domination (2.1) by the heat kernel diagonal work; check that the window bound (c) is uniform over all $h_T$ with
   $|h_T|\le\mathbf 1_J$, which is what allows moving edges $a_T/T,b_T/T$ in (d) and in Proposition 4.3.
4. **Lemma 2.1 (finite propagation speed with potential).** The energy identity with the Lipschitz weight $h(\rho+s)$, and the passage from
   $\cos(t\sqrt{P_c})$ to $g(\sqrt{P_c}/T)$ with $\hat g$ supported in $[-S,S]$.
5. **Lemma 2.5.** Smoothness of $\mathcal K_T[g_1]$ and the vanishing of a smooth kernel on the open set $\{d>r/2\}$; Schwartz tail bounds for
   $g_2$ uniform in $S\ge1$; the two-chart derivatives.
6. **Proposition 4.3 (far decorrelation).** The core new step: the edge part is bounded by $O(\delta)$ uniformly in the pair of points, by
   (2.1) and the diagonal window bound, so no information about geodesics, conjugate points or the size of the kernel at antipodal-type
   points is needed. Check that the case $\alpha=0$ (left window at $0$, negative eigenvalues) and the requirement that $w_\delta$ be even and
   smooth are handled.
7. **Proposition 4.4.** The larger chart $\tilde E$ of radius $R+4$; the transfer of jets between charts with determinant factors; uniformity of
   (2.2) for radius $R'$ (constants depend on $R'$, which depends on $r$ only through $R_1(\eta)$, a fixed number).
8. **(H5)(i).** Positivity (4.1) with $\kappa=4$: $|\langle\zeta,z\rangle|\le\frac12$ on the support for $|z|\le2$; the normalization $\lambda=5/(8k_\chi(0))$
   gives $0.54$; uniform $C^3$ convergence of the bump profile.
9. **Bumps in $H_T$.** After the shift by $c$, $\chi(\tau_j/T)\ne0$ must force $j\in\Lambda_T$ (threshold $T_\chi$).
10. **(H0).** [GS, Theorem 1.6] requires non-degeneracy of the full 2-jet at every point in some chart; this is (H1) plus (H3) at $v=0$. Check
    $N,\Omega\le\#\operatorname{Crit}+b_1$.
11. **Lemma 6.1.** Mayer–Vietoris dimensions; two-sidedness of each $Z_i$ (from $\nabla f\ne0$); finiteness of $\Omega$.
12. **Application of Theorem C** with the continuum parameter set $\mathcal L=[T_*,\infty)$ (Theorem C allows any unbounded $\mathcal L\subset[1,\infty)$),
    and with $M_L$ the same manifold for all $L$ up to scaling.

---

## 11. Proposed text for the N094 sheet (item number left as (N))

To be added to "Our progress" after item (6):

```latex
\smallskip
\noindent Let $(M,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$, $V\in C^\infty(M)$ real, $P=-\Delta_g+V$ with a
real orthonormal eigenbasis $P\varphi_j=t_j^2\varphi_j$, $\alpha\in[0,1)$, and $f_T=\sum_{\alpha T\le t_j\le T}\xi_j\varphi_j$ with $\xi_j$
i.i.d.\ $N(0,1)$ (for $V=0$ these are the band-limited ensembles of Sarnak--Wigman \cite{SW}). Let $N(f_T)$ and $\Omega(f_T)$ be the numbers
of components of $Z(f_T)$ and of $M\setminus Z(f_T)$.
\begin{itemize}
\item[(N)] \emph{Band-limited ensembles on compact manifolds.} $\operatorname{Var}N(f_T)\ge c\,T^m$ for every $T\ge T_0$, with constants
$c>0$ and $T_0$ that depend on $(M,g,V,\alpha)$ and are not effective. Almost surely $\Omega-1\le N\le\Omega-1+b_1(M;\mathbb F_2)$, so
$\operatorname{Var}\Omega(f_T)\ge c'\,T^m$ for $T\ge T_0'$.
\end{itemize}
For $V=0$, $N(f_T)/T^m$ converges in probability to a positive constant \cite[(1.4)]{SW} (from \cite{NS16}), so (N) gives the volume
order from below. No upper bound of this order is known for these ensembles; the normalized kernel decays only like
$(1+T\,d(x,y))^{-(m+1)/2}$ near the diagonal.
```

For "Proof in brief":

```latex
\noindent\emph{Item (N).} The one-bump theorem behind (4) is applied on $(M,(4T)^2g)$, with bumps $\chi(\sqrt{P+c}/T)(\cdot,p)$,
$0\le\chi\in C^\infty_c((\alpha,1))$, $c$ a constant with $P+c\ge1$. Its hypotheses follow from two inputs: the small-time heat kernel
expansion of $P+c$ \cite[Theorem~2.30]{BGV}, and finite propagation speed for $\cos(t\sqrt{P+c})$. Gaussian multipliers, then continuous
ones (Stone--Weierstrass), then sharp windows give the local limit of the rescaled kernel with all derivatives, uniformly on $M$: the
stationary field on $\R^m$ whose spectral measure is uniform on an annulus. Finite propagation speed gives
$|\partial^\alpha_x\partial^\beta_y\chi(\sqrt{P+c}/T)(x,y)|\le C_NT^{m+|\alpha|+|\beta|}(1+T\,d(x,y))^{-N}$, which controls the Gram matrix
and the tails of the bumps. Two-point non-degeneracy at large distances, including points joined by many geodesics (antipodal points
of the round sphere, where the kernel is of order $T^{m-1}$), comes from splitting the band indicator into a smooth multiplier, negligible
at large rescaled distance, and two thin edge windows, small by Cauchy--Schwarz against the diagonal. Finite second moments follow from
Gass--Stecconi \cite[Theorem~1.6]{GS}, since $N,\Omega\le\#\mathrm{Crit}(f_T)+b_1(M;\mathbb F_2)$. The inequality between $N$ and $\Omega$ is
the Mayer--Vietoris sequence for $M=W\cup(M\setminus Z)$, $W$ a collar of $Z$.
```

For the credit list:

```latex
\item Item (N): we found no lower bound for $\operatorname{Var}N$ of band-limited ensembles of the order $T^m$, or of any power of $T$, on
a general closed manifold or for $m\ge3$ (searches of Dec.~21, 2026). On the round $\mathbb S^2$ with $\alpha<1$ the ensemble is isotropic
and its correlations decay like a power of the distance (at antipodal points the normalized kernel is of order $1/T$), so the bound
$T^\sigma$ of \cite{NS20} for regular isotropic ensembles appears to apply; this case is not stated there. New are the volume order, general
$(M,g)$ and $V$, all $m\ge2$, and the two-point non-degeneracy at all distances without hypotheses on the geodesic flow.
```

For "What remains":

```latex
\item For band-limited ensembles on compact manifolds: an upper bound of order $T^m$ for $\operatorname{Var}N(f_T)$; monochromatic windows
($\alpha=1$), where the proof of (N) fails (no smooth multiplier fits in the band, and antipodal-type correlations need not decay);
effective constants.
```

New bibliography entries:

```latex
\bibitem{SW} P.~Sarnak, I.~Wigman, \emph{Topologies of nodal sets of random band-limited functions}, Comm.\ Pure Appl.\ Math.\
\textbf{72} (2019), 275--342; arXiv:1510.08500.
\bibitem{BGV} N.~Berline, E.~Getzler, M.~Vergne, \emph{Heat Kernels and Dirac Operators}, Grundlehren Math.\ Wiss.\ \textbf{298},
Berlin, 1992.
\bibitem{GS} L.~Gass, M.~Stecconi, \emph{The number of critical points of a Gaussian field: finiteness of moments}, arXiv:2305.17586.
```
(Volume and pages of [SW] are from memory and should be checked before use; the arXiv record 1510.08500 gives the journal reference
"Communications on pure and applied mathematics (CPAM), 2018" (online publication); the arXiv number is certain.)

---

## 12. References

- [BGV] N. Berline, E. Getzler, M. Vergne, *Heat Kernels and Dirac Operators*, Grundlehren 298, 1992: Theorem 2.26, Theorem 2.30,
  Propositions 2.17, 2.36 (text checked from a copy in /tmp).
- [GS] L. Gass, M. Stecconi, *The number of critical points of a Gaussian field: finiteness of moments*, arXiv:2305.17586: Theorem 1.6
  (statement checked).
- [TV] `targets/trig-variance-lower/constructor_A.md`, version 2 (md5 d32cf67fd414a36f103096f178536889, 1010 lines): §2 (Theorem C) and §3
  (its proof); hostile audit `audit_hostile_A.md` (Theorem C: VALID WITH FIXES (F1), fixed in version 2); verdict in `AUDIT.md`.
- [KVL] `targets/kostlan-variance-lower/constructor_A.md`, Lemma 6.1 (Bulinskaya-type lemma, proved there).
- [KP] G. Kerkyacharian, P. Petrushev, *Heat kernel based decomposition of spaces of distributions in the framework of Dirichlet spaces*,
  Trans. Amer. Math. Soc. 367 (2015); arXiv:1210.6237: finite speed (2.30), Theorem 3.1 (statements checked).
- [CGT] J. Cheeger, M. Gromov, M. Taylor, *Finite propagation speed, kernel estimates for functions of the Laplace operator, and the geometry
  of complete Riemannian manifolds*, J. Differential Geom. 17 (1982), 15–53.
- [Sik] A. Sikora, *Riesz transform, Gaussian bounds and the method of wave equation*, Math. Z. 247 (2004), 643–662.
- [FM] F. Filbir, H. N. Mhaskar, localized kernels for diffusion polynomials on manifolds (J. Fourier Anal. Appl., 2010); cited for context
  only, not checked.
- [Hö68] L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968), 193–218 (Theorem 4.4, as quoted in [CH16]).
- [CH16] Y. Canzani, B. Hanin, *$C^\infty$ scaling asymptotics for the spectral projector of the Laplacian*, arXiv:1602.00730, eqs. (4)–(5).
- [SW] P. Sarnak, I. Wigman, *Topologies of nodal sets of random band limited functions*, arXiv:1312.7858 and arXiv:1510.08500 (full version).
- [NS16] F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian
  random functions*, J. Math. Phys. Anal. Geom. 12 (2016).
- [NS20] F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020); arXiv:2006.07730.
- [GW-u] D. Gayet, J.-Y. Welschinger, *Universal components of random nodal sets*, arXiv:1503.01582. [GW-b] D. Gayet, J.-Y. Welschinger,
  *Betti numbers of random nodal sets of elliptic pseudo-differential operators*, arXiv:1406.0934.
- [BW] D. Beliaev, I. Wigman, *Volume distribution of nodal domains of random band-limited functions*, arXiv:1606.05766.
- [BMW] D. Beliaev, S. Muirhead, I. Wigman, *Mean conservation of nodal volume and connectivity measures for Gaussian ensembles*,
  arXiv:1901.09000.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*, arXiv:1811.08169.
- [ST] M. Stecconi, A. P. Todino, *Statistics on Yau's conjecture: variance asymptotics*, arXiv:2607.09946.
- Other works listed in §9 by arXiv number.

---

## 13. Progress log (PT)

- 08:20 Folder created. Before this: reading of [TV] (Theorem C and its audit), [KVL] Lemma 6.1, the N094 sheet, the plan (§2 of
  `TENTH_PASS_CANDIDATES.md`); citations checked ([BGV] 2.17, 2.26, 2.30, 2.36; [GS] 1.6; [KP] 2.30, 3.1; [CH16] (4)–(5); [NS20] §II);
  first literature searches.
- 08:23 §§0–1 saved (ledger, setting, Theorem C quoted, statement).
- 08:27 §2 saved (heat kernel, finite propagation speed, weighted Weyl bound, scaling limits, localized kernels).
- 08:30 §§3–4 saved (limit field; (H0)–(H5)). The planned middle-range argument via Fourier decay of the annulus measure was replaced by the
  smooth/edge split of Proposition 4.3, which covers all distances $\ge R_1$ at once.
- 08:33 §§5–8 saved (Theorem 2(a), Lemma 6.1 and Theorem 2(b), remarks, numerics on $\mathbb S^2$).
- 08:36 Second batch of searches; §§9–13 saved.
- 08:45 Proofreading pass: cross-references fixed (Proposition 4.3, Propositions 4.1–4.6); annulus renamed $\mathcal A$ (clash with the
  matrix $A$ in Lemma 3.1(b)); [SW, (1.4)] is convergence in probability, not of the mean, and the text now says so; the [BGV] quote
  reduced to what the text copy shows; $N\ge m+1$ in (S1); Bulinskaya's proof recalled inline; web searches added to §9; one numerical
  range corrected in §8.

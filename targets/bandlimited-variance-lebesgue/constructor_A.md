Curated by Paata Ivanisvili

# Constructor A — target `bandlimited-variance-lebesgue` (N094): Lebesgue constants of band projectors and $T^{(3m-1)/2}$ on every closed manifold

**STATUS: PROVED** for (L1) and (L2) on every closed manifold, for every smooth $V$ and every $0\le\alpha<1$ (both conventions at
$\alpha=0$). **(L3) is CONDITIONAL on (V1)** (Theorem 5.1 of `targets/bandlimited-variance-upper/constructor_A.md`), which passed the
hostile audit (VALID WITH FIXES, fixes in the sheet text only) and whose blind reconstruction is under way.

**Summary.**
- (L1) $\sup_x\int_M|K_T(x,y)|\,dV(y)\le C\,T^{(m-1)/2}$ for $T\ge1$ (Theorem 4.1, Corollary 4.2). The proof uses one imported theorem,
  the sharp local Weyl law of Avakumović–Levitan–Hörmander for $Q=(P+c)^{1/2}$ (Theorem A, with Theorem B to see that $Q$ is a
  pseudodifferential operator to which it applies). Finite propagation speed is proved here (Lemma 3.1, energy method).
- The route of audit R3 is followed with one change: the Hadamard parametrix of step 2 is not needed. Smoothing at every dyadic scale
  $r\in[1/\lambda,r_0]$ (multiplier with Fourier support in $|t|<r/2$), finite propagation speed at that scale, and orthogonality with
  the unit-window Weyl bound give the $L^2$ tail bound $\int_{d(x,y)>r/2}|\chi_\lambda(x,y)|^2dV(y)\le C\lambda^{m-1}/r$ (Prop. 3.4).
  Cauchy–Schwarz on dyadic shells then gives $\lambda^{(m-1)/2}$. This is the finite-propagation-speed argument of Sogge 2002 (§3, for
  Riesz means on manifolds with boundary), specialised to $\delta=0$, $p=1$.
- (L2) $\iint|\tilde K_T|\le C\,T^{-(m+1)/2}$ for $T\ge T_1$ (Corollary 4.3). The lower bound $K_T(x,x)\ge c\,T^m$ is derived here
  from Theorem A as well (Lemma 4.4), and agrees with [BV] Lemma 2.4(d).
- (L3) $\operatorname{Var}N(f_T),\operatorname{Var}\Omega(f_T)\le C\,T^{(3m-1)/2}$ for $T\ge T_0$ on every closed manifold
  (Corollary 5.1), conditional on (V1).
- Literature (§6): (L1) is classical. [CT91]: primary source NOT read; the publisher's page refused automated access. Its zbMATH review
  gives the setting and says that Theorems 1–2 give sharp $L^1$/$L^\infty$ norm estimates of Riesz means of every order $\delta\ge0$.
  (L3) is NEW AS FAR AS WE CAN TELL.

---

## 0. Statement

$(M,g)$ closed connected, $m\ge2$, $dV$ the Riemannian measure, $V\in C^\infty(M)$ real, $P=-\Delta_g+V$ with eigenvalues
$\mu_1\le\mu_2\le\dots$ and a real orthonormal eigenbasis $(\varphi_j)$ of $L^2(M,dV)$, $0\le\alpha<1$. The band is
$B_T=\{j:\alpha^2T^2\le\mu_j\le T^2\}$; at $\alpha=0$ either convention is allowed: (i) $B_T=\{j:\mu_j\le T^2\}$, or
(ii) $B_T=\{j:0\le\mu_j\le T^2\}$. $K_T(x,y)=\sum_{j\in B_T}\varphi_j(x)\varphi_j(y)$ is the kernel of the band projector and the
covariance of $f_T=\sum_{j\in B_T}\xi_j\varphi_j$; $\tilde K_T(x,y)=K_T(x,y)/(K_T(x,x)K_T(y,y))^{1/2}$ where $K_T(x,x)>0$.

**Theorem L.** (L1) $\sup_{x\in M}\int_M|K_T(x,y)|\,dV(y)\le C\,T^{(m-1)/2}$ for $T\ge1$. (L2) There is $T_1$ with $\min_xK_T(x,x)>0$
and $\iint_{M\times M}|\tilde K_T|\,dV\,dV\le C\,T^{-(m+1)/2}$ for $T\ge T_1$. (L3) If (V1) holds, then
$\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$ and $\operatorname{Var}\Omega(f_T)\le C\,T^{(3m-1)/2}$ for $T\ge T_0$. Constants depend on
$(M,g,V,\alpha)$.

## 1. Claim ledger

| # | Claim | Tag | Where |
|---|---|---|---|
| L0 | Band projector = difference of two spectral projectors of $Q=(P+c)^{1/2}$ (both $\alpha=0$ conventions) | [proved] | Lemma 2.1 |
| A | Sharp local Weyl law for $Q$; unit-window bound $W_k(x)\le C(1+k)^{m-1}$ | [cited: Hörmander 1968 with Seeley 1967; theorem numbers not checked in the sources] | §2 |
| L-FPS | Finite propagation speed for $\cos(tQ)$, $|t|<r_0$ | [proved] (energy method) | Lemma 3.1 |
| L-M | Multiplier bound $|\mathbf 1_{[0,\lambda]}(\tau)-g_{\lambda,r}(\tau)|\le C_N(1+r|\tau-\lambda|)^{-N}$ | [proved] | Lemma 3.2 |
| L-S | Kernel of $g_{\lambda,r}(Q)$ continuous and supported in $d(x,y)\le r/2$ | [proved, given L-FPS and A] | Lemma 3.3 |
| L-T | $L^2$ tail: $\int_{d(x,y)>r/2}|\chi_\lambda(x,y)|^2dV(y)\le C\lambda^{m-1}/r$, $1/\lambda\le r\le r_0$ | [proved, given A] | Prop. 3.4 |
| L1 | $\sup_x\int|\chi_\lambda(x,y)|dV(y)\le C\lambda^{(m-1)/2}$; hence (L1) | [proved, given A] | Thm 4.1, Cor. 4.2 |
| LW | $K_T(x,x)=(2\pi)^{-m}\omega_m(1-\alpha^m)T^m+O(T^{m-1})$ uniformly | [proved, given A] | Lemma 4.4 |
| L2 | $\iint|\tilde K_T|\le CT^{-(m+1)/2}$, $T\ge T_1$ | [proved, given A] | Cor. 4.3 |
| L3 | $\operatorname{Var}N,\operatorname{Var}\Omega\le CT^{(3m-1)/2}$ on every closed manifold | [conditional on (V1)] | Cor. 5.1 |
| Lit | (L1) classical ([CT91] per review; method [Sog02]); (L3) NEW AS FAR AS WE CAN TELL | (search result) | §6 |
| Num | On $\mathbb S^2$: tail ratio of Prop. 3.4 and $\Lambda(\lambda)/\lambda^{1/2}$ bounded for $8\le\lambda\le512$ | [numerical] | §4, Remark 4.6 |

## 2. Set-up and the imported theorems

Fix $c:=\max(1,1-\min_MV)$. Then $c\ge1$, $W:=V+c\ge1$ on $M$ and $\mu_j+c\ge1$ for all $j$ (since
$\langle P\varphi,\varphi\rangle\ge\min V\|\varphi\|^2$). Put
$\nu_j:=(\mu_j+c)^{1/2}\ge1$, $Q:=(P+c)^{1/2}$ (spectral calculus: $Q\varphi_j=\nu_j\varphi_j$), and for $\lambda>0$
$$\chi_\lambda(x,y):=\sum_{\nu_j\le\lambda}\varphi_j(x)\varphi_j(y),\qquad\chi^<_\lambda(x,y):=\sum_{\nu_j<\lambda}\varphi_j(x)\varphi_j(y),\qquad
W_k(x):=\sum_{k\le\nu_j<k+1}\varphi_j(x)^2\ (k\in\mathbb Z_{\ge0}),$$
all finite sums. $\Lambda(\lambda):=\sup_x\int_M|\chi_\lambda(x,y)|\,dV(y)$. Since the spectrum is discrete, $\chi^<_\lambda=\chi_{\lambda'}$ for
$\lambda'\in[\max\{\nu_j:\nu_j<\lambda\},\lambda)$ (and $\chi^<_\lambda=0$ if $\lambda\le1$), so $\sup_x\int|\chi^<_\lambda(x,y)|dV(y)\le\sup_{\lambda'<\lambda}\Lambda(\lambda')$.

**Lemma 2.1 (band = difference of partial sums).** Let $T\ge1$, $\lambda_+:=(T^2+c)^{1/2}$, $\lambda_-:=(\alpha^2T^2+c)^{1/2}$. Then
$K_T=\chi_{\lambda_+}-\chi^<_{\lambda_-}$ if $\alpha>0$; at $\alpha=0$, $K_T=\chi_{\lambda_+}$ in convention (i) and
$K_T=\chi_{\lambda_+}-\chi^<_{c^{1/2}}$ in convention (ii).
*Proof.* $\mu_j\le T^2\iff\nu_j\le\lambda_+$ and $\mu_j<\alpha^2T^2\iff\nu_j<\lambda_-$ ($s\mapsto(s+c)^{1/2}$ is increasing on $[-c,\infty)$);
$\mu_j<0\iff\nu_j<c^{1/2}$. $\square$ [proved]

**Theorem A (sharp local Weyl law; Avakumović 1956, Levitan 1952, Hörmander 1968).** Let $X$ be a closed $n$-manifold with a smooth
positive density, and $Q$ a first-order classical elliptic pseudodifferential operator on $X$, self-adjoint and positive on $L^2$, with
principal symbol $q(x,\xi)>0$; let $Qe_j=\nu_je_j$ with $(e_j)$ orthonormal. Then, uniformly in $x\in X$,
$$\sum_{\nu_j\le\lambda}|e_j(x)|^2=(2\pi)^{-n}\int_{\{q(x,\xi)<\lambda\}}d\xi+O(\lambda^{n-1}),\qquad\lambda\ge1,$$
with $d\xi$ the density on $T^*_xX$ dual to the given density. Citation: [Hö68] (Acta Math. 121), the main theorem on the spectral
function. The statement for $Q=\sqrt{-\Delta_g}$, with references [Av], [Le], [Hö68], is eq. (3)–(4) of [SZ02] (arXiv:math/0103172, read);
the general first-order statement is the subject of [Sog17, §4.2 "The Sharp Weyl Formula", p. 126] (table of contents read; the
preface says it follows Hörmander's paper). *The theorem number inside [Hö68] and [Sog17] was not checked; the books and the Acta paper
were not opened.*

**Theorem B (Seeley).** If $L$ is a positive self-adjoint elliptic differential operator of order 2 with smooth coefficients on a closed
manifold, then $L^{1/2}$ (spectral calculus) is a classical elliptic pseudodifferential operator of order 1 with principal symbol
$\sigma_L(x,\xi)^{1/2}$. Citation: [See67] (complex powers $L^s$ are classical pseudodifferential operators of order $2\operatorname{Re}s$).
*Not opened; standard.*

*Check of hypotheses for $L=P+c=-\Delta_g+W$:* second order, smooth coefficients, elliptic with principal symbol $|\xi|^2_g$, symmetric
for $dV$ on a closed manifold hence self-adjoint on $H^2$, and $L\ge1$. So $Q=L^{1/2}$ is first-order classical elliptic, self-adjoint,
positive, with $q(x,\xi)=|\xi|_{g(x)}$, and $(2\pi)^{-m}\int_{|\xi|_{g(x)}<\lambda}d\xi=(2\pi)^{-m}\omega_m\lambda^m$ ($\omega_m$ the volume of
the unit ball of $\R^m$), independent of $x$.

**Consequences used below** [proved, given A]. With $k_m:=(2\pi)^{-m}\omega_m$ and the error constant $C_A$ of Theorem A:
- (A1) $W_k(x)\le C_W(1+k)^{m-1}$ for all $x$, $k\ge0$. Indeed $W_0=0$ (as $\nu_j\ge1$) and $W_1(x)\le\chi_2(x,x)\le k_m2^m+C_A2^{m-1}$.
  For $k\ge2$ and $k':=k-\frac12$, $W_k(x)\le\sum_{\nu_j\le k+1}\varphi_j(x)^2-\sum_{\nu_j\le k'}\varphi_j(x)^2$, which is at most
  $k_m((k+1)^m-k'^m)+2C_A(k+1)^{m-1}\le C(1+k)^{m-1}$.
- (A2) $\chi_\lambda(x,x)\le C(1+\lambda)^m$; $\#\{j:\nu_j\le\lambda\}\le C(1+\lambda)^m$ (integrate over $M$).
- (A3) $\chi_\lambda(x,x)=k_m\lambda^m+O(\lambda^{m-1})$ and $\chi^<_\lambda(x,x)=k_m\lambda^m+O(\lambda^{m-1})$ uniformly, $\lambda\ge1$ (the second
  as a limit of the first from below, the main term being continuous).

Elementary facts: $\operatorname{vol}B(x,s)\le C_Vs^m$ for all $x$ and $s>0$ (normal coordinates for $s\le\operatorname{inj}(M,g)$, and
$\operatorname{vol}M\le(\operatorname{vol}M/\operatorname{inj}^m)s^m$ beyond). For $F$ bounded with $|F(\tau)|\le C(1+\tau)^{-m-1}$, the series
$\sum_jF(\nu_j)\varphi_j(x)\varphi_j(y)$ converges absolutely and uniformly on $M\times M$. Indeed,
$\sum_{k\le\nu_j<k+1}|\varphi_j(x)\varphi_j(y)|\le W_k(x)^{1/2}W_k(y)^{1/2}$ by Cauchy–Schwarz, and (A1) applies. Its sum is the
continuous kernel of $F(Q)$.

## 3. Finite propagation speed and the $L^2$ tail bound

Let $r_0:=\min(1,\operatorname{inj}(M,g)/2)$.

**Lemma 3.1 (finite propagation speed).** Let $f\in C^\infty(M)$ and $u(t,x):=\sum_j\cos(t\nu_j)\langle f,\varphi_j\rangle\varphi_j(x)$. Then
$u\in C^\infty(\R\times M)$, $u_{tt}-\Delta_gu+Wu=0$, $u(0)=f$, $u_t(0)=0$. If $f\equiv0$ on $B(x_0,R)$ with $0<R\le r_0$, then $u(t,x_0)=0$
for $|t|<R$.

*Proof.* Smoothness: $|\langle f,\varphi_j\rangle|=\nu_j^{-2N}|\langle L^Nf,\varphi_j\rangle|\le\nu_j^{-2N}\|L^Nf\|_2$, and
$\|\varphi_j\|_{C^k}\le C_k\nu_j^{2s}$ for $2s>k+m/2$ (elliptic regularity $\|\varphi\|_{H^{2s}}\le C\|L^s\varphi\|_2$ and Sobolev embedding). With
(A2) ($\sum_j\nu_j^{-m-1}<\infty$) the series and all its $(t,x)$-derivatives converge uniformly; termwise it solves the equation with the
stated data. Since $u(-t)=u(t)$, take $0\le t<R$. For $0\le s<R$ let
$$E(s):=\tfrac12\int_{B(x_0,R-s)}\big(u_t^2+|\nabla u|^2+Wu^2\big)(s,\cdot)\,dV\ \ge0 .$$
For radii $<\operatorname{inj}$ the geodesic balls have smooth boundary and, in geodesic polar coordinates,
$\frac{d}{ds}\int_{B(x_0,R-s)}F(s,\cdot)dV=\int_{B(x_0,R-s)}\partial_sF\,dV-\int_{\partial B(x_0,R-s)}F\,d\sigma$. Green's formula
$\int_B\langle\nabla u,\nabla u_t\rangle=-\int_Bu_t\Delta_gu+\int_{\partial B}u_t\partial_\nu u\,d\sigma$ and the equation give
$$E'(s)=\int_{\partial B(x_0,R-s)}\Big(u_t\partial_\nu u-\tfrac12\big(u_t^2+|\nabla u|^2+Wu^2\big)\Big)d\sigma\le0,$$
because $u_t\partial_\nu u\le\frac12(u_t^2+|\nabla u|^2)$ and $W\ge0$. $E(0)=0$ since $f\equiv0$ on $B(x_0,R)$ and $u_t(0)=0$. Hence $E\equiv0$ on
$[0,R)$, so $u_t(s,\cdot)=0$ on $B(x_0,R-s)$. For $x\in B(x_0,R-t)$ and $s\in[0,t]$, $x\in B(x_0,R-s)$, so
$u(t,x)=f(x)+\int_0^tu_t(s,x)ds=0$. $\square$ [proved — standard energy argument]

**The multipliers.** Fix $\hat\rho\in C_c^\infty(\R)$ real, even, $\operatorname{supp}\hat\rho\subset[-\frac12,\frac12]$, $\hat\rho(0)=1$, and
$\rho(\tau):=(2\pi)^{-1}\int\hat\rho(t)e^{it\tau}dt$: real, even, Schwartz, $\int\rho=1$. For $\lambda\ge1$, $0<r\le1$ let $\rho_r(\tau):=r\rho(r\tau)$
(so $\hat\rho_r(t)=\hat\rho(t/r)$), $m_\lambda:=\mathbf 1_{[-\lambda,\lambda]}$ and $g_{\lambda,r}:=m_\lambda*\rho_r$.

**Lemma 3.2.** (a) $g_{\lambda,r}$ is real, even and Schwartz, with $\hat g_{\lambda,r}(t)=2t^{-1}\sin(\lambda t)\,\hat\rho(t/r)$, supported in
$|t|\le r/2$. (b) For every $N$ there is $C_N$ (depending only on $\rho,N$) with
$|m_\lambda(\tau)-g_{\lambda,r}(\tau)|\le C_N(1+r|\tau-\lambda|)^{-N}$ for all $\tau\ge0$.

*Proof.* (a) $\hat m_\lambda(t)=\int_{-\lambda}^\lambda e^{-it\tau}d\tau=2\sin(\lambda t)/t$, and the convolution of a bounded compactly supported
function with a Schwartz function is Schwartz. (b) $g_{\lambda,r}(\tau)=\int_{r(\tau-\lambda)}^{r(\tau+\lambda)}\rho(u)\,du$. Let
$\theta(a):=\int_{|u|\ge a}|\rho(u)|du\le C_N(1+a)^{-N}$ for $a\ge0$. If $0\le\tau\le\lambda$:
$|1-g_{\lambda,r}(\tau)|\le\theta(r(\lambda-\tau))+\theta(r(\lambda+\tau))\le2C_N(1+r(\lambda-\tau))^{-N}$. If $\tau>\lambda$:
$|g_{\lambda,r}(\tau)|\le\theta(r(\tau-\lambda))$. $\square$ [proved]

**Lemma 3.3 (support of the smoothed kernel).** For $\lambda\ge1$ and $0<r\le r_0$, $G_{\lambda,r}(x,y):=\sum_jg_{\lambda,r}(\nu_j)\varphi_j(x)\varphi_j(y)$
is continuous on $M\times M$ and vanishes when $d(x,y)>r/2$.

*Proof.* Continuity: §2 (Schwartz decay of $g_{\lambda,r}$). By (a) and evenness, $g_{\lambda,r}(\tau)=(2\pi)^{-1}\int\hat g_{\lambda,r}(t)\cos(t\tau)dt$.
For $f,h\in C^\infty(M)$, Fubini ($\int|\hat g_{\lambda,r}|<\infty$, $\sum_j|\langle f,\varphi_j\rangle\langle h,\varphi_j\rangle|\le\|f\|_2\|h\|_2$) gives
$$\iint G_{\lambda,r}(x,y)h(x)f(y)\,dV\,dV=(2\pi)^{-1}\int_{|t|\le r/2}\hat g_{\lambda,r}(t)\,\langle u_f(t),h\rangle\,dt,$$
with $u_f(t)=\cos(tQ)f$ as in Lemma 3.1. Let $d(x_0,y_0)>r/2$, pick $\eta>0$ with $d(x_0,y_0)>r/2+3\eta$, and let $\operatorname{supp}f\subset B(y_0,\eta)$,
$\operatorname{supp}h\subset B(x_0,\eta)$. For $x\in B(x_0,\eta)$ put $R:=\min(d(x,y_0)-\eta,r_0)$; then $R>r/2$ (as $d(x,y_0)-\eta>r/2+\eta$ and
$r_0\ge r$), and $f\equiv0$ on $B(x,R)$. Lemma 3.1 gives $u_f(t,x)=0$ for $|t|\le r/2$. So the right side vanishes for all such $f,h$, and by
continuity $G_{\lambda,r}(x_0,y_0)=0$. $\square$ [proved, given Lemma 3.1 and (A1)]

**Proposition 3.4 ($L^2$ tail bound).** There is $C_1$ such that for all $x\in M$, $\lambda\ge1$ and $1/\lambda\le r\le r_0$:
$$\int_{\{y:\,d(x,y)>r/2\}}|\chi_\lambda(x,y)|^2\,dV(y)\le C_1\,\lambda^{m-1}/r .$$

*Proof.* Since $\nu_j\ge1>0$, $m_\lambda(\nu_j)=\mathbf 1_{\nu_j\le\lambda}$. By Lemma 3.3, $\chi_\lambda(x,y)=\chi_\lambda(x,y)-G_{\lambda,r}(x,y)$ for
$d(x,y)>r/2$. The difference is the uniformly convergent series $\sum_ja_j\varphi_j(y)$, $a_j:=(m_\lambda-g_{\lambda,r})(\nu_j)\varphi_j(x)$. Its
coefficients are square-summable by the estimate below, so Parseval gives
$$\int_{d(x,y)>r/2}|\chi_\lambda(x,y)|^2dV(y)\le\sum_j(m_\lambda-g_{\lambda,r})(\nu_j)^2\varphi_j(x)^2\le C_N^2\,4^N\sum_{k\ge0}(1+r|k-\lambda|)^{-2N}W_k(x).$$
Here Lemma 3.2(b) is used with $\sup_{\tau\in[k,k+1)}(1+r|\tau-\lambda|)^{-1}\le2(1+r|k-\lambda|)^{-1}$ (as $r\le1$). Take $N=m+1$ and use (A1):
- $k\le2\lambda$: $(1+k)^{m-1}\le(3\lambda)^{m-1}$ and $\sum_{k\in\mathbb Z}(1+r|k-\lambda|)^{-2N}\le2+2\int_0^\infty(1+rs)^{-2N}ds\le4/r$;
- $k>2\lambda$: $|k-\lambda|\ge k/2$, so the sum is $\le\sum_{k>2\lambda}(rk/2)^{-2N}(2k)^{m-1}\le Cr^{-2N}\lambda^{m-2N}=C\frac{\lambda^{m-1}}r(r\lambda)^{1-2N}\le C\frac{\lambda^{m-1}}r$,
  as $r\lambda\ge1$. $\square$ [proved, given A]

## 4. Proof of (L1) and (L2)

**Theorem 4.1.** $\Lambda(\lambda)\le C\lambda^{(m-1)/2}$ for $\lambda\ge1$ (and $\chi_\lambda=0$ for $\lambda<1$).

*Proof.* Fix $x$. By orthonormality and (A2), $\int_M|\chi_\lambda(x,y)|^2dV(y)=\chi_\lambda(x,x)\le C_2\lambda^m$ ($\lambda\ge1$).
If $\lambda<2/r_0$: $\int|\chi_\lambda(x,\cdot)|\le(\operatorname{vol}M)^{1/2}(C_2\lambda^m)^{1/2}\le C$. Let $\lambda\ge2/r_0$, $s_k:=2^{k+1}/\lambda$
($k\ge0$), and let $K\ge0$ be the largest integer with $s_K\le r_0$ (it exists as $s_0=2/\lambda\le r_0$); so $s_K>r_0/2$. Split $M$ into
$A_{-1}=\{d(x,y)\le1/\lambda\}$, $A_k=\{s_k/2<d(x,y)\le s_k\}$ ($0\le k\le K$) and $A_\infty=\{d(x,y)>s_K\}\subset\{d(x,y)>r_0/2\}$.
Cauchy–Schwarz on each piece:
- $\int_{A_{-1}}|\chi_\lambda|\le(C_V\lambda^{-m})^{1/2}(C_2\lambda^m)^{1/2}=C$;
- $\int_{A_k}|\chi_\lambda|\le(C_Vs_k^m)^{1/2}(C_1\lambda^{m-1}/s_k)^{1/2}=C(\lambda s_k)^{(m-1)/2}=C\,2^{(k+1)(m-1)/2}$ (Prop. 3.4 with
  $r=s_k\in[2/\lambda,r_0]$). Since $m\ge2$, the sum over $0\le k\le K$ is $\le C\,2^{(K+1)(m-1)/2}=C(\lambda s_K)^{(m-1)/2}\le C(\lambda r_0)^{(m-1)/2}$;
- $\int_{A_\infty}|\chi_\lambda|\le(\operatorname{vol}M)^{1/2}(C_1\lambda^{m-1}/r_0)^{1/2}$ (Prop. 3.4 with $r=r_0\ge1/\lambda$).

The total is $\le C\lambda^{(m-1)/2}$, uniformly in $x$. $\square$ [proved, given A]

**Corollary 4.2 ((L1)).** $\sup_x\int_M|K_T(x,y)|\,dV(y)\le C\,T^{(m-1)/2}$ for $T\ge1$, every $0\le\alpha<1$, both conventions at $\alpha=0$.

*Proof.* Lemma 2.1 and §2: the left side is $\le\Lambda(\lambda_+)+\sup_{\lambda'<\lambda_-}\Lambda(\lambda')$ (second term absent in convention (i);
$\lambda_-$ replaced by $c^{1/2}$ in convention (ii)). Theorem 4.1 gives $\le C(T^2+c)^{(m-1)/4}+C\max(1,\lambda_-)^{(m-1)/2}\le C'T^{(m-1)/2}$. $\square$
[proved, given A]

**Lemma 4.4 (diagonal).** Uniformly in $x$, $K_T(x,x)=k_m(1-\alpha^m)T^m+O(T^{m-1})$ for $T\ge1$ (both conventions at $\alpha=0$). Hence there is
$T_1$ with $K_T(x,x)\ge\frac12k_m(1-\alpha^m)T^m>0$ for $T\ge T_1$.

*Proof.* Lemma 2.1 and (A3): $K_T(x,x)=k_m(\lambda_+^m-\lambda_-^m)+O(T^{m-1})$, and $\lambda_+^m=T^m+O(T^{m-2})$, $\lambda_-^m=\alpha^mT^m+O(1+T^{m-2})$ for
$\alpha>0$; at $\alpha=0$ the subtracted term is $0$ or $\chi^<_{c^{1/2}}(x,x)=O(1)$. $\square$ [proved, given A] (The same leading term is [BV]
Lemma 2.4(d), $k_W=(2\pi)^{-m}\omega_m(1-\alpha^m)$, used in Theorem 5.2 of `bandlimited-variance-upper`.)

**Corollary 4.3 ((L2)).** For $T\ge T_1$: $\iint_{M\times M}|\tilde K_T|\,dV\,dV\le\frac{2}{k_m(1-\alpha^m)T^m}\operatorname{vol}(M)\sup_x\int_M|K_T(x,y)|dV(y)\le CT^{-(m+1)/2}$.
$\square$ [proved, given A]

**Remark 4.5.** (a) The Hadamard parametrix (step 2 of audit R3) is the classical route to the stronger pointwise bound
$|G_{\lambda,r_0}(x,y)|\le C\lambda^m(1+\lambda d(x,y))^{-(m+1)/2}$ (not proved here, not used). It is not needed, because the $L^1$ norm is
controlled scale by scale through finite propagation speed and orthogonality. (b) Only (A1) enters the proof of Theorem 4.1; the full Weyl asymptotics enter only
Lemma 4.4. (c) The bound is sharp in order for $\chi_\lambda$ on $\mathbb S^m$ (spherical Lebesgue constants $\asymp n^{(m-1)/2}$:
[Gro14] for $m=2$; Kushpel, arXiv:1505.00190, for rank-one symmetric spaces). Not used.

**Remark 4.6 (numerics, evidence only).** `code_A/tail_check_s2.py` (output `code_A/tail_check_s2_output.txt`, under 1 s) treats the round
$\mathbb S^2$ with $V=0$, $c=1$, $\nu_l=(l(l+1)+1)^{1/2}$, using zonal sums by the Legendre recurrence on a $\theta$-grid of $400\lambda$ points.
For $\lambda=8,\dots,512$:
- $\max_{r\in[1/\lambda,1]}r\lambda^{-1}\int_{d>r/2}|\chi_\lambda(x,y)|^2dV(y)$ stays at $0.137$ (Prop. 3.4);
- $\Lambda(\lambda)/\lambda^{1/2}$ rises slowly from $1.389$ to $1.570$, towards Gronwall's constant $2^{3/2}\pi^{-1/2}\approx1.596$ (Theorem 4.1).

[numerical]

## 5. Consequence for the variance

**Corollary 5.1 ((L3)).** Assume (V1): $\operatorname{Var}N(f_T)\le C\,T^m(1+T^m\iint|\tilde K_T|)$ for $T\ge T_0$ (Theorem 5.1 of
`targets/bandlimited-variance-upper/constructor_A.md`, for every smooth $V$, every $0\le\alpha<1$, both conventions). Then for
$T\ge\max(T_0,T_1)$:
$$\operatorname{Var}N(f_T)\le C\,T^m\big(1+C\,T^{(m-1)/2}\big)\le C'\,T^{(3m-1)/2},\qquad\operatorname{Var}\Omega(f_T)\le2\operatorname{Var}N(f_T)+b^2/2\le C''\,T^{(3m-1)/2},$$
where $\Omega=N+1-\mathcal E$ with $0\le\mathcal E\le b:=b_1(M;\mathbb F)$ a.s. ([BV] Lemma 6.1; Cor. 5.3 of `bandlimited-variance-upper`).
[conditional on (V1), which passed the hostile audit (`bandlimited-variance-upper/audit_hostile_A.md`, C6: holds) and is awaiting blind
reconstruction]

So, once (V1) is verified, $c\,T^m\le\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$ on every closed manifold, for every smooth $V$ and $\alpha<1$, and
Remark 6.5(c) and the sphere/torus restriction of (V3) in `bandlimited-variance-upper` are superseded.

*How far (V1) can go.* On $\mathbb S^m$ with $\alpha=0$ and constant $V$, $K_T$ is a partial sum of zonal kernels, so
$\int|K_T(x,y)|dV(y)$ does not depend on $x$ and equals the spherical Lebesgue constant, which is $\asymp T^{(m-1)/2}$ ([Gro14] for $m=2$,
Kushpel arXiv:1505.00190 in general; cited, not re-read). There the right side of (V1) is $\asymp T^{(3m-1)/2}$, so (V1) gives nothing
better. [cited] For $\alpha>0$ the audit's numerics show $T^{(m+1)/2}\iint|\tilde K_T|$ bounded and not tending to $0$ on $\mathbb S^2$,
$\mathbb S^3$ (audit §6(b)). [numerical]

## 6. Literature

**[CT91]** L. Colzani, G. Travaglini, J. Funct. Anal. 96 (1991), no. 1, 1–30, DOI 10.1016/0022-1236(91)90070-L (Crossref: issue 1, pages
1–30, February 1991). *Primary source NOT read*: the publisher's article page answered HTTP 403 to direct download and a redirect
(307) to the fetch service, so the open archive could not be reached from here. The Milano-Bicocca repository record
(boa.unimib.it/handle/10281/18957) has the authors' abstract but no full text ("Fulltext none"). The abstract: the eigenvalues $\{\lambda^2\}$
and eigenvectors of a second order elliptic differential operator on a compact $N$-manifold; "we study the kernels and the operator norms
of the operators $\{R^\delta_\Lambda\}$ on $L^p(M)$, $1\le p\le2(N+1)/(N+3)$", plus weak type $(p,p)$ at $\delta=N/p-(N+1)/2$. The zbMATH
review (Zbl 0726.58048, read through the zbMATH API) gives:
- *Setting:* $M$ a smooth connected compact $N$-manifold without boundary; $\{\lambda^2\}$, $\{\phi_\lambda\}$ the eigenvalues and an orthonormal
  system of eigenfunctions of a positive elliptic second-order differential operator with smooth coefficients, self-adjoint for a
  positive density $d\mu$. The Riesz means are $R^\delta_\Lambda f(x)=\int_M\sum_{\lambda<\Lambda}(1-\lambda^2/\Lambda^2)^\delta\phi_\lambda(x)\overline{\phi_\lambda(y)}f(y)d\mu(y)$, $\delta\ge0$.
- "Theorems 1 and 2 contain sharp estimates for the norms of the operators $\{R^\delta_\Lambda\}$ on the spaces $L^1(M)$, $L^\infty(M)$ and
  $L^p(M)$, $1\le p\le2(N+1)/(N+3)$."
- Theorem 3: weak type $(p,p)$ at the critical index $\delta=N/p-(N+1)/2$.
- [AT08, Thm 4.2] (as reported in audit F3) quotes the two-sided order $\Lambda^{(N-1)/2-\delta}$, $0\le\delta<(N-1)/2$.

*What Theorem 1 gives at $\delta=0$, as far as can be said without the paper:* $R^0_\Lambda$ is the partial-sum projector $\chi^<_\Lambda$ (strict
inequality, as in our $\chi^<$), and its $L^1\to L^1$ norm is $\sup_y\int|\chi^<_\Lambda(x,y)|d\mu(x)$, which by symmetry of the kernel equals
our $\Lambda$. So, if Theorem 1 states the sharp $L^1$ bound at $\delta=0$, it is (L1) for partial sums with order
$\Lambda^{(N-1)/2}$. The hypotheses hold for $P+c$ (positive, second order, smooth coefficients, self-adjoint for $dV$). The exact
statement and the constant's dependence were not checked.

**Hörmander's Riesz-means paper** [Hö69]: "On the Riesz means of spectral functions and eigenfunction expansions for elliptic
differential operators", in *Some Recent Advances in the Basic Sciences*, Vol. 2, Yeshiva Univ., New York (data as in [Sog02], ref. [9];
year 1966 there, publication 1969 in other listings; pages not checked). Not available online; not read. It is the origin of the
kernel estimates for Riesz means via the wave equation; whether it states the $\delta=0$ case explicitly was not checked.

**Sogge.**
- [Sog02] (arXiv:math/0202032 v4, read): §3 proves $L^1$ bounds for Bochner–Riesz means on manifolds *with* boundary for
  $\delta>(n-1)/2$ "using only the eigenfunction estimates and the finite propagation speed of the wave equation". The argument is a
  dyadic time decomposition, the kernel support of each piece by finite propagation speed, Hölder on balls of radius $2^j/\lambda$, and
  orthogonality with unit-band bounds (his Lemma 3.2). Our §3–4 is this argument at $\delta=0$, $p=1$, on a closed manifold.
- [Sog17] *Fourier Integrals in Classical Analysis*, 2nd ed. (table of contents read): §4.2 "The Sharp Weyl Formula", §5.2 "Estimates for
  Riesz Means". Not opened beyond the preview.
- *Hangzhou Lectures* (Ann. of Math. Stud. 188, 2014): not opened.

**Gronwall 1914** (Trans. AMS 15, no. 1, 1–30, DOI 10.1090/S0002-9947-1914-1500962-6; Crossref record re-fetched today): Lebesgue
constants of Laplace series on $\mathbb S^2$, order $n^{1/2}$ (content as reported in audit F3; paper not opened). **Kushpel**,
"Lebesgue constants on compact manifolds", arXiv:1505.00190 v1 (abstract read). It gives sharp asymptotics for the norms of Fourier
projections on two-point homogeneous manifolds (spheres, real, complex and quaternionic projective spaces, Cayley plane), extending
Fejér (circle) and Gronwall ($\mathbb S^2$). It covers these spaces only, not general closed manifolds.

**Novelty of (L3).** I reuse the searches of `bandlimited-variance-upper/audit_hostile_A.md` §5 (40 arXiv API queries, 558 results;
OpenAlex citing works of BMM25, NS16, SW, BMR20, NS20, BMM24; 4 web searches on Lebesgue constants on manifolds) and of
`bandlimited-variance-upper/constructor_A.md` §8 (39 arXiv queries, citation lists). They found no upper bound $o(T^{2m})$ with a rate for
$\operatorname{Var}N(f_T)$ on a closed manifold. Added here:
- two web searches: Sogge's local Weyl and Riesz-means bounds (found [SZ02], [Sog02], the [Sog17] preview and Zelditch's survey
  arXiv:0903.3420), and the full text of [CT91] (found only the repository record and the MaRDI/zbMATH pages);
- Crossref, zbMATH API and arXiv API look-ups for [CT91], [Hö68], [See67], [Av], [Gro14], [Sog02], [SZ02], [Kus].

None of them bounds a nodal variance. **Verdict: (L1) KNOWN** (classical: [Hö68]+[Sog02] method; [CT91] per review). **(L3) NEW AS FAR AS WE CAN TELL**: it combines
(V1), itself new, with classical (L1).

## 7. Steps an auditor should attack hardest

1. **Theorem A for $Q=(P+c)^{1/2}$ with a potential.** Check that [Hö68] covers first-order classical elliptic positive self-adjoint
   operators (not only $\sqrt{-\Delta_g}$), and that [See67] makes $Q$ such an operator; alternatively a version of the local Weyl law for
   second-order operators with lower-order terms. Theorem numbers were not checked in the sources.
2. **Lemma 3.1.** The energy identity on shrinking geodesic balls (radii $<\operatorname{inj}$), the sign $W\ge0$, and the reduction in
   Lemma 3.3 to balls of radius $\le r_0$ when $d(x_0,y_0)$ is large.
3. **Lemma 3.3.** The Fourier support $|t|\le r/2$ and the use of evenness ($\cos(tQ)$ instead of $e^{itQ}$); the Fubini step; passing from
   the weak statement to the pointwise vanishing of the continuous kernel.
4. **Prop. 3.4.** The window bound $\sup_{[k,k+1)}(1+r|\tau-\lambda|)^{-1}\le2(1+r|k-\lambda|)^{-1}$ needs $r\le1$; the tail $k>2\lambda$ needs
   $r\lambda\ge1$.
5. **Theorem 4.1.** The dyadic bookkeeping: $s_k\in[2/\lambda,r_0]$, $s_K>r_0/2$, $A_\infty\subset\{d>r_0/2\}$, geometric sum for $m\ge2$.
6. **Endpoints.** $\chi^<$ versus $\chi$ (Lemma 2.1), the convention $\mu_j\ge0$ at $\alpha=0$, and finitely many negative $\mu_j$.
7. **(L3)** uses (V1) exactly as stated in Theorem 5.1 of `bandlimited-variance-upper` (normalized kernel, every smooth $V$).

## 8. Proposed sheet text (N094; replaces the corresponding parts of item (9) once (V1) is verified)

**(a) Item (9), lines 210–215.** Replace
```latex
$\iint_{M\times M}|\tilde K_T|\,dV\,dV\le C\,T^{-m/2}$; hence $\operatorname{Var}N(f_T)\le C\,T^{3m/2}$. On the round $\mathbb S^m$ and on
the flat $\mathbb T^m=\R^m/2\pi\Z^m$, with $V$ constant, $\iint|\tilde K_T|\le C\,T^{-(m+1)/2}$, hence
$\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$. The same bounds hold for $\operatorname{Var}\Omega(f_T)$. The constants $C$, $T_0$
```
by
```latex
$\sup_{x\in M}\int_M|K_T(x,y)|\,dV(y)\le C\,T^{(m-1)/2}$, so that $\iint_{M\times M}|\tilde K_T|\,dV\,dV\le C\,T^{-(m+1)/2}$; hence
$\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$. The same bound holds for $\operatorname{Var}\Omega(f_T)$. The constants $C$, $T_0$
```
and in the next paragraph (lines 217–218) replace
```latex
So $T^m\lesssim\operatorname{Var}N(f_T)\lesssim T^{3m/2}$ on every closed manifold, by (7) and (9), and
$\operatorname{Var}N(f_T)\lesssim T^{(3m-1)/2}$ on round spheres and flat tori. No upper bound of order $T^m$ is known for these
```
by
```latex
So $T^m\lesssim\operatorname{Var}N(f_T)\lesssim T^{(3m-1)/2}$ on every closed manifold, by (7) and (9). No upper bound of order $T^m$ is known for these
```

**(b) Proof in brief (lines 349–354).** Replace the text from "The second follows by Cauchy--Schwarz and" through "by Yudin's argument as in
(3)." by
```latex
The second is a Lebesgue-constant bound. The band projector is the difference of two spectral projectors $\chi_\lambda$ of
$Q=(-\Delta_g+V+c)^{1/2}$, at $\lambda=(T^2+c)^{1/2}$ and $\lambda=(\alpha^2T^2+c)^{1/2}$. For $1/\lambda\le r\le r_0$, smoothing
$\mathbf 1_{[0,\lambda]}$ by a Schwartz function with Fourier transform supported in $|t|<r/2$ gives, by finite propagation speed for
$\cos(tQ)$, a kernel supported in $d(x,y)\le r/2$. The remainder is a rapidly decreasing sum over windows of length $1/r$ around
$\lambda$, so orthogonality and the sharp local Weyl law $\sum_{k\le\nu_j<k+1}\varphi_j(x)^2\lesssim k^{m-1}$ \cite{Hor68} (for $Q$, a
pseudodifferential operator by \cite{See67}) give $\int_{d(x,y)>r/2}|\chi_\lambda(x,y)|^2\,dV(y)\lesssim\lambda^{m-1}/r$. Cauchy--Schwarz on
the shells $d(x,y)\approx2^k/\lambda$ gives $\int_M|\chi_\lambda(x,y)|\,dV(y)\lesssim\lambda^{(m-1)/2}$; this is the argument of
\cite[\S3]{Sog02} at $\delta=0$. With $K_T(x,x)\asymp T^m$ uniformly (the local Weyl law again), $\iint|\tilde K_T|\lesssim T^{-(m+1)/2}$.
```
("Nodal domains: as in (7)." stays.)

**(c) Credit (lines 446, 450–453).** In "gives $R^{(3m-1)/2}$, the exponent of (9) on spheres; that case is not stated there" delete
"on spheres". Replace "and the bound $T^{-m/2}$ for the $L^1$ norm of the normalized kernel from the local Weyl law." by "and the use of
the Lebesgue-constant bound for the band projector to bound $\operatorname{Var}N(f_T)$." Replace the last two sentences
("The Lebesgue-constant bounds behind ... is the ball case of (3).") by
```latex
The Lebesgue-constant bound $\sup_x\int_M|K_T(x,y)|\,dV(y)\lesssim T^{(m-1)/2}$ is classical: \cite{Gro14} on $\mathbb S^2$,
\cite[Theorem~1.1]{Lif} for lattice balls, and \cite{CT91} for eigenfunction expansions of second-order elliptic operators on compact
manifolds (Riesz means of every order $\delta\ge0$); the proof sketched above is the finite-propagation-speed argument of
\cite[\S3]{Sog02} with the local Weyl law of \cite{Hor68}. For $\alpha=0$, $V=0$ on $\mathbb T^m$, (9) is the ball case of (3).
```

**(d) "What remains" (lines 466–470).** Replace
```latex
\item For band-limited ensembles on compact manifolds: the order of $\operatorname{Var}N(f_T)$, which lies between $T^m$ (7) and
$T^{3m/2}$ (9), with $T^{(3m-1)/2}$ on round spheres and flat tori. On a general closed manifold the first bound of (9) gives
$T^{(3m-1)/2}$ as soon as $\sup_x\int_M|K_T(x,y)|\,dV(y)\lesssim T^{(m-1)/2}$; bounds of this order for the Lebesgue constants of
eigenfunction expansions on compact manifolds are in \cite{CT91}, and this step has not been checked. Reaching $T^m$ requires the
```
by
```latex
\item For band-limited ensembles on compact manifolds: the order of $\operatorname{Var}N(f_T)$, which lies between $T^m$ (7) and
$T^{(3m-1)/2}$ (9). Reaching $T^m$ requires the
```

**(e) Header (line 45).** Replace
```latex
$c\,T^m\le\operatorname{Var}N(f_T)\le C\,T^{3m/2}$, with $C\,T^{(3m-1)/2}$ on round spheres and flat tori, also for nodal
```
by
```latex
$c\,T^m\le\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$, also for nodal
```

**(f) Audit records (line 499).** Replace "\item item (9): \texttt{targets/bandlimited-variance-upper/AUDIT.md}." by
```latex
\item item (9): \texttt{targets/bandlimited-variance-upper/AUDIT.md} and, for the Lebesgue-constant bound,
\texttt{targets/bandlimited-variance-lebesgue/AUDIT.md}.
```

**(g) Bibliography.** \cite{Sze} is then no longer cited (it was cited only in the sphere sentences removed by (b) and (c)); delete
`\bibitem{Sze}`. Add:
```latex
\bibitem{Hor68} L.~H\"ormander, \emph{The spectral function of an elliptic operator}, Acta Math.\ \textbf{121} (1968), 193--218,
DOI 10.1007/BF02391913.
\bibitem{See67} R.~T.~Seeley, \emph{Complex powers of an elliptic operator}, in: Singular Integrals, Proc.\ Sympos.\ Pure Math.\
\textbf{10}, Amer.\ Math.\ Soc., Providence, RI, 1967, 288--307.
\bibitem{Sog02} C.~D.~Sogge, \emph{Eigenfunction and Bochner Riesz estimates on manifolds with boundary}, Math.\ Res.\ Lett.\
\textbf{9} (2002), no.~2, 205--216, DOI 10.4310/MRL.2002.v9.n2.a7; arXiv:math/0202032.
```
Provenance (Crossref records fetched today): [Hor68] DOI 10.1007/BF02391913, Acta Math. 121, 193–218, 1968; [See67] DOI
10.1090/pspum/010/0237943, Proc. Sympos. Pure Math. (Singular Integrals), pp. 288–307, 1967 (volume 10 from the DOI); [Sog02] DOI
10.4310/MRL.2002.v9.n2.a7, Math. Res. Lett. 9, issue 2, 205–216, 2002 (arXiv record has no journal reference). [CT91], [Gro14] are
already on the sheet (audit §7(h)).

## 9. References

- [Av] V. G. Avakumović, Über die Eigenfunktionen auf geschlossenen Riemannschen Mannigfaltigkeiten, Math. Z. 65 (1956), no. 1,
  327–344, DOI 10.1007/BF01473886 (Crossref).
- [Le] B. M. Levitan, On the asymptotic behavior of the spectral function of a self-adjoint differential equation of the second order,
  Izv. Akad. Nauk SSSR Ser. Mat. 16 (1952), 325–352 (data not checked).
- [Hö68] L. Hörmander, The spectral function of an elliptic operator, Acta Math. 121 (1968), 193–218, DOI 10.1007/BF02391913
  (Crossref).
- [Hö69] L. Hörmander, On the Riesz means of spectral functions and eigenfunction expansions for elliptic differential operators,
  Some Recent Advances in the Basic Sciences, Vol. 2, Yeshiva Univ., New York.
- [See67] R. T. Seeley, Complex powers of an elliptic operator, in: Singular Integrals, Proc. Sympos. Pure Math. 10, Amer. Math.
  Soc., 1967, 288–307, DOI 10.1090/pspum/010/0237943 (Crossref).
- [CT91] L. Colzani, G. Travaglini, Estimates for Riesz kernels of eigenfunction expansions of elliptic differential operators on
  compact manifolds, J. Funct. Anal. 96 (1991), no. 1, 1–30; Zbl 0726.58048.
- [AT08] L. Aizenberg, N. Tarkhanov, Stable expansions in homogeneous polynomials, Contemp. Math. 455 (2008) (via audit F3).
- [SZ02] C. D. Sogge, S. Zelditch, Riemannian manifolds with maximal eigenfunction growth, Duke Math. J. 114 (2002), 387–437
  (arXiv journal reference); arXiv:math/0103172 (read: eqs. (3)–(4) and the reference list).
- [Sog02] C. D. Sogge, Eigenfunction and Bochner Riesz estimates on manifolds with boundary, Math. Res. Lett. 9 (2002), no. 2,
  205–216, DOI 10.4310/MRL.2002.v9.n2.a7 (Crossref); arXiv:math/0202032 v4 (read).
- [Sog17] C. D. Sogge, Fourier Integrals in Classical Analysis, 2nd ed., Cambridge Tracts in Math. 210, Cambridge Univ. Press, 2017
  (series number and year from the publisher's preview).
- [Gro14] T. H. Gronwall, On the degree of convergence of Laplace's series, Trans. Amer. Math. Soc. 15 (1914), no. 1, 1–30,
  DOI 10.1090/S0002-9947-1914-1500962-6 (Crossref).
- [Kus] A. Kushpel, Lebesgue constants on compact manifolds, arXiv:1505.00190 (abstract read).
- [BV] `targets/bandlimited-variance/constructor_A.md` (VERIFIED): Lemma 2.4(d), Lemma 6.1.

## 10. Progress log (PT, from `TZ=America/Los_Angeles date`)

- 11:31 start; read the task, `targets/ROLES.md`, `bandlimited-variance-upper/audit_hostile_A.md` in full, the N094 sheet (item (9) as
  recorded, proof in brief, credit, "What remains", header, bibliography).
- 11:33–11:37 literature: Crossref and zbMATH API for [CT91]; ScienceDirect refused (403 / 307); web search found [SZ02], [Sog02],
  [Sog17] preview; [Sog02] §3 read (finite-propagation-speed route).
- 11:38 sections 0–10 saved (proof of (L1) by dyadic smoothing, without the parametrix).
- 11:41–11:43 Crossref records for [Hö68], [See67], [Av], [Gro14], [Sog02]; arXiv records for [SZ02], [Kus]. Fixes made: $c\ge1$, the
  dyadic radii renamed $s_k$, the sphere remark tagged, and one sentence dropped from the "What remains" proposal. Numerics
  `code_A/tail_check_s2.py` run (Remark 4.6).
- 11:44 [CT91]: repository record (abstract, no full text) read; the Acta and Springer PDFs of [Hö68] are not reachable from here.
  (A1) proof wording fixed; Remark 4.5(a) tagged "not proved here, not used". Complete version.

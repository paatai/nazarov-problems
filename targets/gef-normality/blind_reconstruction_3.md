# Blind reconstruction 3 — target `gef-normality` — level 1

**Role:** blind reconstructor. **Level:** 1 (only the hypotheses and the claimed conclusions of (M), (Lp-a), (Lp-b), as
stated in the task message, were given).

**Read before Phase 1 was written:** `targets/ROLES.md`; `data/src/P063/main.tex` (Nazarov–Sodin, *Correlation functions
for random complex zeroes: strong clustering and local universality*, CMP 2012, arXiv:1005.4113: §1, §2, §3 including
Claims 3.1–3.3, §4 including Claims 4.1–4.4, Appendix); `data/src/P064/main.tex` (Nazarov–Sodin, *Fluctuations in random
complex zeroes: asymptotic normality revisited*, IMRN 2011, arXiv:1003.4251: §1, §2 including Theorem 1.1 and
Corollaries 2.4–2.6); the statement pages of Azaïs–Wschebor's book (Theorems 6.2–6.4, from the authors' online version)
and the zbMATH review of Janson (1988), only to quote statements exactly.
**No file in `targets/gef-normality/` (other than this output file) and no file in `paper/gef-normality/` was opened
before Phase 1 below was complete and saved.** Phase 2 (comparison) is appended at the end.

---

# PHASE 1 — independent reconstruction

## 0. Outcome of Phase 1

| claim | status | where |
|---|---|---|
| (M) mixed cumulant bound | **[proved]** | Theorem 5.4 |
| (Lp-a) $L^p$, $\liminf R^{-2/p}\sigma>0$ | **[proved]** (given (M)) | Theorem 6.3 |
| (Lp-b) $L^{p,\infty}$, $R^{-2/p}\sigma\to\infty$ | **[proved]** (given (M)) | Theorem 6.4 |

Black boxes used: **BB1** (NS CMP 2012, Claim 3.3), **BB2** (Azaïs–Wschebor, Theorem 6.4 under the hypotheses of
Theorem 6.2), **BB3** (Janson 1988, Theorem 1). **BB4** (NS IMRN 2011, Theorem 1.1) is used only in remarks. Everything else
(non-degeneracy, local bounds near coinciding points, simple zeros, the mixed moment/cumulant formulas, integrability of
truncated functions) is proved below. In particular NS CMP Claims 4.1–4.4 are *not* used: their content is re-proved in an
extended "mixed" form (field points + zero points), which is what (M) needs; see Remark 5.5 for the pure-zero shortcut.

Architecture of the proof of (M): define *mixed correlation functions* $\rho(X;Z)$ (densities of
$\mathbb E[\prod_i\bar U(x_i)\sum^{\neq}\psi(a)]$) by Gaussian integrals; prove the explicit majorant
$|\rho(X;Z)|\le C\,\Lambda(X;Z)$, $\Lambda=\prod_i\big(1+\sum_l\log^-|x_i-z_l|\big)$, which captures the logarithmic
singularity of $\bar U$ at zeros (§3.4–3.6); prove clustering $|\rho(W)-\rho(W_I)\rho(W_J)|\le C\Lambda(W)e^{-d^2/8}$ from
BB1 and a Gaussian density-comparison lemma (§3.7); identify $\rho$ with the Kac–Rice densities (BB2, with truncation of
the unbounded weights; §4); deduce decay and integrability of the truncated (Ursell) functions (§5.1); write joint
cumulants as sums of integrals of truncated functions (§5.2); conclude with a Hölder–Young inequality for kernels
(Lemma 2.1), which converts integrability of the truncated functions into the $\|\cdot\|_k^k$ bound with constants
independent of supports.

---

## 1. Notation, conventions, black boxes

### 1.1 Notation

* $F(z)=\sum_{n\ge0}\xi_n z^n/\sqrt{n!}$, $\xi_n$ i.i.d. standard complex Gaussian (density $\pi^{-1}e^{-|\zeta|^2}$).
  $\mathbb E[F(z)\overline{F(w)}]=e^{z\bar w}$, $\mathbb E[F(z)F(w)]=0$. $\mathcal Z=\mathcal Z_F$, $dA$ = Lebesgue measure
  (on $\mathbb C$ or $\mathbb C^N$). $F^*(x)=e^{-|x|^2/2}F(x)$, $\bar U(x)=\log|F^*(x)|+\gamma/2$.
* $u_x(w):=\log|w|-\tfrac12|x|^2+\tfrac12\gamma$ for $x,w\in\mathbb C$ ($u_x(0)=-\infty$). Thus $\bar U(x)=u_x(F(x))$.
* Complex Gaussian vectors are centered and circular ($\mathbb E VV^{T}=0$); $\Gamma=\mathbb E VV^*$ is the covariance;
  $V\sim CN(0,\Gamma)$. For $\Gamma>0$ on $\mathbb C^N$:
  $p_\Gamma(w)=\pi^{-N}(\det\Gamma)^{-1}e^{-\langle\Gamma^{-1}w,w\rangle}$, $\langle a,b\rangle=\sum a_i\bar b_i$.
  If $V'\sim CN(0,\Gamma)$ and $M$ is an invertible complex matrix, $MV'\sim CN(0,M\Gamma M^*)$ and
  $p_{M\Gamma M^*}(w)=|\det M|^{-2}p_\Gamma(M^{-1}w)$.
* Scalar facts: if $\zeta\sim CN(0,v)$ then $\mathbb E|\zeta|^{2K}=K!\,v^K$, $\log|\zeta|=\frac12\log v+\log|\zeta_0|$ with
  $\zeta_0\sim CN(0,1)$, $\mathbb E\log|\zeta_0|=-\gamma/2$, and $\mathbb E|\log|\zeta_0||^K<\infty$ for all $K$. If
  $Y\sim CN(0,\Sigma)$, $\Sigma>0$ on $\mathbb C^{N'}$, then $Q=\langle\Sigma^{-1}Y,Y\rangle$ is a sum of $N'$ independent
  $\mathrm{Exp}(1)$ variables ($Q\sim\mathrm{Gamma}(N',1)$).
* $L(t):=\log^-t=\max(0,-\log t)$ ($t>0$). $\int_{\mathbb C}L(|y|)\,dA(y)=2\pi\int_0^1 r\log(1/r)\,dr=\pi/2$.
* $\sum^{\neq}$ denotes a sum over ordered tuples of **pairwise distinct** zeros of $F$.
* $\Pi(T)$ = set of partitions of a finite set $T$ ($\Pi(\emptyset)=\{\emptyset\}$); $|\pi|$ = number of blocks.
* Joint cumulants $\kappa(X_1,\dots,X_k)$ of random variables with all moments finite are multilinear, symmetric, and are
  characterized by the moment–cumulant relations
  $\mathbb E\prod_{r\in S'}X_r=\sum_{\sigma\in\Pi(S')}\prod_{D\in\sigma}\kappa(X_D)$ for all nonempty $S'\subseteq\{1,\dots,k\}$
  (here $X_D=(X_r)_{r\in D}$); $\kappa_k(X)=\kappa(X,\dots,X)$.

### 1.2 Black boxes (exact statements)

**BB1** [NS CMP 2012, Claim 3.3]. For each $k\ge1$ there is $\Delta=\Delta(k)$ with the following property. Let
$z_1,\dots,z_k\in\mathbb C$ and let $\{1,\dots,k\}=I\sqcup J$ with $I,J\ne\emptyset$ and
$d=d(Z_I,Z_J)=\inf\{|z_i-z_j|:i\in I,j\in J\}\ge\Delta$. Then for any functionals
$L^If=\sum_{i\in I}[\alpha_if(z_i)+\beta_if'(z_i)]$, $L^Jf=\sum_{j\in J}[\alpha_jf(z_j)+\beta_jf'(z_j)]$,
$$\big|\mathbb E\{L^IF\,\overline{L^JF}\}\big|\le C(k)\,e^{-\frac12(d-\Delta)^2}\big\{\mathbb E|L^IF|^2+\mathbb E|L^JF|^2\big\}.$$
($F$ is the GEF; there are no further hypotheses.) Put $C^*(n):=\max_{k\le n}C(k)$, $\Delta^*(n):=\max_{k\le n}\Delta(k)$.

**BB2** [J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley 2009, Theorem 6.4 under the
hypotheses of Theorem 6.2]. Let $U\subset\mathbb R^d$ be open, $Z:U\to\mathbb R^d$ a random field, $u\in\mathbb R^d$, such
that (i) $Z$ is Gaussian; (ii) a.s. $t\mapsto Z(t)$ is $C^1$; (iii) for each $t\in U$, $\mathrm{Var}\,Z(t)$ is
non-degenerate; (iv) $\mathbb P\{\exists t\in U:\ Z(t)=u,\ \det Z'(t)=0\}=0$. Let for each $t\in U$ a random field
$Y^t:W\to\mathbb R^n$ ($W$ a topological space) be given with (a) $Y^t(w)$ measurable in $(\omega,t,w)$ and a.s. continuous
in $(t,w)$; (b) for each $t$ the process $(s,w)\mapsto(Z(s),Y^t(w))$ on $U\times W$ is Gaussian. Let
$g:U\times C(W,\mathbb R^n)\to\mathbb R$ be bounded and continuous for the topology of uniform convergence on compacts.
Then for each compact $I\subset U$:
$\ \mathbb E\sum_{t\in I,\,Z(t)=u}g(t,Y^t)=\int_I\mathbb E\big(|\det Z'(t)|\,g(t,Y^t)\,\big|\,Z(t)=u\big)\,p_{Z(t)}(u)\,dt,$
the conditional expectation being the Gaussian-regression version.

**BB3** [S. Janson, Ann. Probab. 16 (1988) 305–312, Theorem 1]. Let $X_n$ be real random variables with all moments finite
(for $n$ large). If $\mathbb EX_n\to\mu$, $\mathrm{Var}\,X_n\to\sigma^2>0$, and for some fixed $m\ge3$,
$\kappa_j(X_n)\to0$ for every $j\ge m$, then $X_n\to N(\mu,\sigma^2)$ in distribution.

**BB4** [NS IMRN 2011, Theorem 1.1] (remarks only). For non-zero $h\in(L^1\cap L^2)(\mathbb R^2)$ and $R>0$,
$\sigma(R,h)^2=R^2\int|\hat h(\lambda)|^2M(\lambda/R)\,dA(\lambda)$, $M(\lambda)=\pi^3|\lambda|^4\sum_{\alpha\ge1}
\alpha^{-3}e^{-\pi^2|\lambda|^2/\alpha}\simeq\min(|\lambda|^4,1)$.

---

## 2. Elementary lemmas

**Lemma 2.1 (Hölder–Young inequality for kernels).** Let $n\ge1$, $K\ge0$ measurable on $\mathbb C^n$, and
$M:=\max_{1\le s\le n}\sup_{y_s}\int_{\mathbb C^{n-1}}K\prod_{s'\ne s}dA(y_{s'})<\infty$ (for $n=1$, $M:=\sup K$). Let
$q_1,\dots,q_n\in[1,\infty)$ with $\sum_s1/q_s=1$ and $f_s\ge0$ measurable. Then
$$\int_{\mathbb C^n}\prod_sf_s(y_s)\,K(y)\,dA(y)\le M\prod_s\|f_s\|_{q_s}.$$
*Proof.* If some $\|f_s\|_{q_s}=0$ the integrand vanishes a.e.; if some norm is $\infty$ there is nothing to prove. By
homogeneity let all norms be $1$. Young's inequality $\prod_sa_s\le\sum_sa_s^{q_s}/q_s$ ($a_s\ge0$) and Tonelli give
$\int\prod f_sK\le\sum_sq_s^{-1}\int f_s(y_s)^{q_s}\big[\int K\,d(\text{other }y)\big]dA(y_s)\le\sum_sq_s^{-1}M=M$. $\square$

**Lemma 2.2 (Gaussian density comparison).** Let $\Gamma,\Gamma_0$ be positive definite $N\times N$ Hermitian matrices,
$0<\eta\le\frac12$, $(1-\eta)\Gamma_0\le\Gamma\le(1+\eta)\Gamma_0$. Put $q_0(w)=\langle\Gamma_0^{-1}w,w\rangle$,
$q(w)=\langle\Gamma^{-1}w,w\rangle$. Then for all $w\in\mathbb C^N$:
(a) $q_0/(1+\eta)\le q\le q_0/(1-\eta)$; (b) $p_\Gamma(w)\le(1-\eta)^{-N}e^{\eta q_0(w)}p_{\Gamma_0}(w)$;
(c) if moreover $\eta\le1/(4N)$: $|p_\Gamma(w)-p_{\Gamma_0}(w)|\le4N\eta\,(1+q_0(w))\,e^{\eta q_0(w)}p_{\Gamma_0}(w)$.

*Proof.* $A=\Gamma_0^{-1/2}\Gamma\Gamma_0^{-1/2}$ has spectrum in $[1-\eta,1+\eta]$, so
$\det\Gamma/\det\Gamma_0\in[(1-\eta)^N,(1+\eta)^N]$ and $A^{-1}$ has spectrum in $[(1+\eta)^{-1},(1-\eta)^{-1}]$; with
$v=\Gamma_0^{-1/2}w$, $q=\langle A^{-1}v,v\rangle$, $q_0=|v|^2$: (a). Then
$p_\Gamma/p_{\Gamma_0}=(\det\Gamma_0/\det\Gamma)e^{q_0-q}\le(1-\eta)^{-N}e^{\eta q_0/(1+\eta)}$, giving (b), and
$p_\Gamma/p_{\Gamma_0}\ge(1+\eta)^{-N}e^{-\eta q_0/(1-\eta)}\ge(1+\eta)^{-N}e^{-2\eta q_0}$. For (c): since
$-\log(1-\eta)\le2\eta$ and $2N\eta\le\frac12$, $(1-\eta)^{-N}\le e^{2N\eta}\le1+2N\eta e^{1/2}\le1+4N\eta$; hence
$p_\Gamma/p_{\Gamma_0}-1\le(1+4N\eta)e^{\eta q_0}-1\le(4N\eta+\eta q_0)e^{\eta q_0}$ and
$1-p_\Gamma/p_{\Gamma_0}\le(1-(1+\eta)^{-N})+(1-e^{-2\eta q_0})\le N\eta+2\eta q_0$. Both are
$\le4N\eta(1+q_0)e^{\eta q_0}$. $\square$

**Lemma 2.3 (non-degeneracy).** If $x_1,\dots,x_j,z_1,\dots,z_m\in\mathbb C$ are pairwise distinct, the complex Gaussian
vector $(F(x_1),\dots,F(x_j),F(z_1),F'(z_1),\dots,F(z_m),F'(z_m))$ has positive definite covariance.

*Proof.* Let $\mathcal LF=\sum_ia_iF(x_i)+\sum_l(b_lF(z_l)+b'_lF'(z_l))$. Since the Taylor series of $F$ and $F'$ converge in
$L^2(\Omega)$ and the $\xi_n$ are orthonormal, $\mathbb E|\mathcal LF|^2=\sum_n|\mathcal L e_n|^2/n!$ with $e_n(z)=z^n$. If
this vanishes, $\mathcal L$ annihilates all polynomials. By Hermite interpolation with distinct nodes (prescribed values at
the $x_i$, values and first derivatives at the $z_l$; $j+2m$ conditions, degree $<j+2m$) each of the $j+2m$ coefficients
of $\mathcal L$ is the value of $\mathcal L$ on a suitable polynomial, hence $0$. $\square$

**Lemma 2.4 (simple zeros).** Almost surely $F$ has no multiple zero.

*Proof.* Let $Q=[0,1]^2$ and $M_F=\sup_{Q}|F''|$ ($<\infty$ a.s.). Split $Q$ into $N^2$ closed squares $S$ of side $1/N$
with centres $c_S$. If $z\in S$, $F(z)=F'(z)=0$ and $M_F\le M$, Taylor's formula on $[z,c_S]\subset S$ gives
$|F'(c_S)|\le M/N$, $|F(c_S)|\le M/N^2$. The density of $(F(c),F'(c))\in\mathbb C^2$ is bounded by
$C_Q=\sup_{c\in Q}(\pi^2\det\mathrm{Cov})^{-1}=\sup_Q\pi^{-2}e^{-2|c|^2}<\infty$
($\mathrm{Cov}=e^{|c|^2}\begin{psmallmatrix}1&c\\ \bar c&1+|c|^2\end{psmallmatrix}$). Hence
$\mathbb P(\{\text{multiple zero in }Q\}\cap\{M_F\le M\})\le N^2C_Q\,\pi(M/N^2)^2\,\pi(M/N)^2\to0$ ($N\to\infty$). Let
$M\to\infty$ and cover $\mathbb C$ by countably many unit squares. $\square$

**Lemma 2.5 (projective shifts).** For $c\in\mathbb C$, $T_cF(z):=F(z+c)e^{-z\bar c-|c|^2/2}$ has the law of $F$ (both are
centered circular Gaussian processes with covariance $e^{z\bar w}$: $e^{(z+c)(\bar w+\bar c)-z\bar c-c\bar w-|c|^2}=e^{z\bar w}$).
Pathwise, $|T_cF(z)|e^{-|z|^2/2}=|F^*(z+c)|$ and $\mathcal Z_{T_cF}=\mathcal Z_F-c$. $\square$

**Lemma 2.6 (clusters).** For points $y_1,\dots,y_n$ and $D>0$ let $\mathcal G_D$ be the graph with an edge $ss'$ iff
$|y_s-y_{s'}|<D$. Distinct connected components are at distance $\ge D$ and each component has diameter $<(n-1)D$. If
$n\ge2$, the points are distinct and $D:=\mathrm{diam}/(n-1)$, then $\mathcal G_D$ is disconnected. (Obvious: a path has at
most $n-1$ edges; if $\mathcal G_D$ were connected the pair realizing the diameter would be at distance $<(n-1)D$.) $\square$

---

## 3. Mixed correlation functions

### 3.1 Definitions

A **typed configuration** is $W=(X;Z)$ with *field points* $X=(x_1,\dots,x_j)\in\mathbb C^j$ and *zero points*
$Z=(z_1,\dots,z_m)\in\mathbb C^m$, $j,m\ge0$, $|W|=n=j+m\ge1$. It is **admissible** if its $n$ points are pairwise
distinct (an open set of full measure in $\mathbb C^{n}$). Put
$$V_A=(F(z_l))_{l\le m}\in\mathbb C^m,\quad V_B=\big((F(x_i))_{i\le j},(F'(z_l))_{l\le m}\big)\in\mathbb C^{j+m},\quad
V_W=(V_A,V_B)\in\mathbb C^{N},\ N=j+2m,$$
and $\Gamma_W=\mathrm{Cov}(V_W)$, positive definite for admissible $W$ (Lemma 2.3). For
$w_B=((w_i)_{i\le j},(w'_l)_{l\le m})$ let
$$\Phi_W(w_B)=\prod_{i}u_{x_i}(w_i)\prod_l|w'_l|^2,\qquad|\Phi|_W(w_B)=\prod_i|u_{x_i}(w_i)|\prod_l|w'_l|^2,\qquad
q_W(w_B)=\langle\Gamma_W^{-1}(0,w_B),(0,w_B)\rangle,$$
$$\rho(W)=\int_{\mathbb C^{j+m}}\Phi_W(w_B)\,p_{\Gamma_W}(0,w_B)\,dA(w_B),\qquad
\Psi_\theta(W)=\int|\Phi|_W\,(1+q_W)\,e^{\theta q_W}\,p_{\Gamma_W}(0,\cdot)\,dA\in[0,\infty]\quad(\theta\ge0),$$
$$\Lambda(W)=\prod_{i=1}^j\Big(1+\sum_{l=1}^mL(|x_i-z_l|)\Big)\in[1,\infty).$$
($p_{\Gamma_W}(0,w_B)$ is the density of $V_W$ at the point with $A$-coordinates $0$.) $\rho(W)$ converges absolutely when
$\Psi_0(W)<\infty$, and then $|\rho(W)|\le\rho^{\rm abs}(W):=\int|\Phi|_Wp_{\Gamma_W}(0,\cdot)\le\Psi_0(W)$. Conventions:
$\rho(\emptyset)=\Psi_\theta(\emptyset)=\Lambda(\emptyset)=1$; if $m=0$ there are no $A$-coordinates. By Prop. 4.1 below,
$\rho(X;Z)$ is the density of $Z\mapsto\mathbb E[\prod_i\bar U(x_i)\sum^{\neq}\psi]$; for $j=0$ it is the $m$-point function
of $\mathcal Z_F$, for $m=0$ it equals $\mathbb E\prod_i\bar U(x_i)$. All three functions are invariant under permutations
of the field points among themselves and of the zero points among themselves.

It is convenient to index configurations by a finite **typed label set** $T=T_f\sqcup T_z$ with positions
$(y_s)_{s\in T}$; $W_T$ is the configuration with field points $y_s$ ($s\in T_f$) and zero points $y_t$ ($t\in T_z$), and
$W_B$ ($B\subseteq T$) its sub-configurations.

**Observations.** (O1) For every partition $\pi$ of $T$: $\prod_{B\in\pi}\Lambda(W_B)\le\Lambda(W_T)$ (each field label
$s$ lies in one block $B(s)$, and $1+\sum_{t\in B(s)\cap T_z}L\le1+\sum_{t\in T_z}L$). (O2) $\Lambda(W+c)=\Lambda(W)$.
(O3) For $R\ge1$, $s_0\in T$, $|T|=n$, and $y_{s_0}$ fixed:
$$\int_{\{|y_s-y_{s_0}|\le R\ \forall s\}}\Lambda(W_T)\prod_{s\ne s_0}dA(y_s)\le(n+1)^n(\pi R^2)^{n-1},\qquad
\int_{\{|y_s|\le R\ \forall s\}}\Lambda(W_T)\prod_{s}dA(y_s)\le(n+1)^n(\pi R^2)^{n}.$$
Indeed $\Lambda=\sum_\tau\prod_{s\in\mathrm{dom}\,\tau}L(|y_s-y_{\tau(s)}|)$ over the $\le(m+1)^j\le(n+1)^n$ partial maps
$\tau:T_f\rightharpoonup T_z$; for each term integrate first over the free field labels (each factor
$\int L(|y_s-y_t|)dA(y_s)\le\pi/2\le\pi R^2$, or $\pi R^2$ if $s\notin\mathrm{dom}\,\tau$), then over the zero labels (a
possible factor $L(|y_{s_0}-y_t|)$ coming from a fixed field label $s_0$ integrates in $y_t$ to $\le\pi/2$; otherwise
$\le\pi R^2$). In particular $\Lambda$ is locally integrable, with only logarithmic singularities on
$\{x_i=z_l\}$.

### 3.2 Translation invariance

**Lemma 3.1.** For admissible $W$, $c\in\mathbb C$, $\theta\ge0$: $\Psi_\theta(W+c)=\Psi_\theta(W)$, and
$\rho(W+c)=\rho(W)$ whenever $\Psi_0(W)<\infty$.

*Proof.* Let $E_c(z)=e^{z\bar c+|c|^2/2}$, so $F(z+c)=E_c(z)\,T_cF(z)$ and
$F'(z+c)=E_c(z)[(T_cF)'(z)+\bar c\,T_cF(z)]$. Hence $V_{W+c}(F)=M\,V_W(T_cF)$ with $M(v_A,v_B)=(D_Av_A,D_Bv_B+Ev_A)$,
$D_A=\mathrm{diag}(E_c(z_l))$, $D_B=\mathrm{diag}(E_c(x_i);E_c(z_l))$. By Lemma 2.5, $V_W(T_cF)\sim CN(0,\Gamma_W)$, so
$\Gamma_{W+c}=M\Gamma_WM^*$. Since $M(0,v_B)=(0,D_Bv_B)$:
$p_{\Gamma_{W+c}}(0,D_Bv_B)=|\det D_A|^{-2}|\det D_B|^{-2}p_{\Gamma_W}(0,v_B)$ and $q_{W+c}(D_Bv_B)=q_W(v_B)$. Moreover
$u_{x+c}(E_c(x)v)=\log|v|+\mathrm{Re}(x\bar c)+\frac{|c|^2}2-\frac{|x+c|^2}2+\frac\gamma2=u_x(v)$, so
$\Phi_{W+c}(D_Bv_B)=\Phi_W(v_B)\prod_l|E_c(z_l)|^2=\Phi_W(v_B)|\det D_A|^2$ (same for $|\Phi|$). Substituting
$w_B=D_Bv_B$, $dA(w_B)=|\det D_B|^2dA(v_B)$, all factors cancel. $\square$

### 3.3 Conditional structure

**Lemma 3.2.** Let $W$ be admissible with $m\ge1$, $P(\zeta)=\prod_l(\zeta-z_l)$, $\Gamma_A=\mathrm{Cov}(V_A)$,
$\Sigma=\mathrm{Cov}(V_B)-\mathrm{Cov}(V_B,V_A)\Gamma_A^{-1}\mathrm{Cov}(V_A,V_B)$. Then:

(a) $p_{\Gamma_W}(0,w_B)=p_{\Gamma_A}(0)\,p_\Sigma(w_B)$ and $q_W(w_B)=\langle\Sigma^{-1}w_B,w_B\rangle$.

(b) There is a centered circular Gaussian process $G$, a.s. entire, such that
$Y:=\big((P(x_i)G(x_i))_{i\le j},(P'(z_l)G(z_l))_{l\le m}\big)\sim CN(0,\Sigma)$; $Y$ is the regression residual
$V_B-\mathbb E[V_B\mid V_A]$, i.e. the conditional law of $V_B$ given $V_A=0$.

(c) For $x\notin\{z_1,\dots,z_m\}$: $\mathbb E|G(x)|^2\ge v_-:=\big[m!\,(1+\max_l|z_l|)^{2m}\big]^{-1}$.

(d) If $r\ge1$ and $|z_l|\le r$ for all $l$, then $\mathbb E|G(x)|^2\le v_+:=4S(r)^2$ for all $|x|\le r$ (including
$x\in Z$), where $S(r)=\sum_{n\ge0}(2r)^n/\sqrt{n!}$.

(e) $\det\Gamma_A\ge\big(\prod_{n=0}^{m-1}n!\big)^{-1}\prod_{l<l'}|z_l-z_{l'}|^2$.

For $m=0$, (a), (b) hold with $p_{\Gamma_A}(0):=1$, $P:=1$, $G:=F$.

*Proof.* (a) Block elimination: $\det\Gamma_W=\det\Gamma_A\det\Sigma$ and $(\Gamma_W^{-1})_{BB}=\Sigma^{-1}$.

(b) Let $k(x)=(e^{x\bar z_l})_{l}$ (row; $k(x)_l=\mathbb E F(x)\overline{F(z_l)}$) and $c(x)=k(x)\Gamma_A^{-1}$, an entire
row vector with $c(z_l)=e_l^T$. Then $F^Z(x):=F(x)-c(x)V_A$ is uncorrelated with, hence independent of, $V_A$; it is a.s.
entire and $F^Z(z_l)=0$ identically. Thus $G:=F^Z/P$ is a.s. entire (removable singularities). Each $G(x)$ is an a.s. limit
of linear combinations of values of $F$, so $G$ is a centered circular Gaussian process. As
$\mathrm{Cov}(F(x_i),V_A)\Gamma_A^{-1}=c(x_i)$ and $\mathrm{Cov}(F'(z_l),V_A)\Gamma_A^{-1}=c'(z_l)$, the residual is
$V_B-\mathrm{Cov}(V_B,V_A)\Gamma_A^{-1}V_A=((F^Z(x_i))_i,((F^Z)'(z_l))_l)=((P(x_i)G(x_i))_i,(P'(z_l)G(z_l))_l)$ (as
$P(z_l)=0$), whose covariance is $\Sigma$.

(c) $\mathbb E|F^Z(x)|^2=\min_{a\in\mathbb C^m}\mathbb E|F(x)-\sum_la_lF(z_l)|^2$ (orthogonal projection), and
$\mathbb E|F(x)-\sum a_lF(z_l)|^2=\sum_{n\ge0}|x^n-\sum_la_lz_l^n|^2/n!\ge(m!)^{-1}\sum_{n=0}^m|x^n-\sum_la_lz_l^n|^2$.
With $P(\zeta)=\sum_{n=0}^mp_n\zeta^n$: $\sum_np_n(x^n-\sum_la_lz_l^n)=P(x)-\sum_la_lP(z_l)=P(x)$; by Cauchy–Schwarz and
$\sum|p_n|^2\le(\sum|p_n|)^2\le\prod_l(1+|z_l|)^2$, $\sum_{n\le m}|x^n-\sum a_lz_l^n|^2\ge|P(x)|^2\prod_l(1+|z_l|)^{-2}$.
Divide by $|P(x)|^2\ne0$.

(d) For $|x|\le r$, $x\notin Z$, take $a_l=P(x)/((x-z_l)P'(z_l))$. The residue theorem for
$\zeta\mapsto F(\zeta)P(x)/((\zeta-x)P(\zeta))$ on $|\zeta|=2r$ (simple poles at $x,z_1,\dots,z_m$, residues $F(x)$ and
$-a_lF(z_l)$) gives $F(x)-\sum_la_lF(z_l)=\frac1{2\pi i}\oint_{|\zeta|=2r}\frac{F(\zeta)P(x)\,d\zeta}{(\zeta-x)P(\zeta)}$. On
$|\zeta|=2r$, $|\zeta-x|\ge r$, $|P(\zeta)|\ge r^m$, so $|F(x)-\sum a_lF(z_l)|\le2r^{-m}|P(x)|\max_{|\zeta|=2r}|F|$, and
$\|\max_{|\zeta|=2r}|F|\|_{L^2(\Omega)}\le\|\sum_n|\xi_n|(2r)^n/\sqrt{n!}\|_{L^2(\Omega)}\le S(r)$ (Minkowski). Hence
$\mathbb E|G(x)|^2\le4r^{-2m}S(r)^2\le v_+$. For $x=z_l$: $G(x')\to G(z_l)$ a.s. as $x'\to z_l$, and variances of
a.s.-convergent centered Gaussians converge.

(e) $F=f+g$ with $f=\sum_{n<m}\xi_nz^n/\sqrt{n!}$ and $g$ independent of $f$, so
$\Gamma_A\ge\mathrm{Cov}(f(z_l))_{l}=\mathcal VD\mathcal V^*$, $\mathcal V=(z_l^n)_{l,\,0\le n<m}$,
$D=\mathrm{diag}(1/n!)$, and $\det(\mathcal VD\mathcal V^*)=|\det\mathcal V|^2\det D$ (Vandermonde). $\square$

### 3.4 Local bound (the logarithmic singularity of $\bar U$ at zeros)

**Proposition 3.3.** For $n\ge1$, $r\ge1$ there is $C_{\rm loc}(n,r)<\infty$ such that for every admissible $W$ with
$|W|=n$ and all points in $\bar D(0,r)$, and every $\theta\in[0,\frac14]$: $\ \Psi_\theta(W)\le C_{\rm loc}(n,r)\Lambda(W)$.

*Proof.* Let $N_B=j+m$. By Lemma 3.2(a), and since $e^{\theta\langle\Sigma^{-1}w,w\rangle}p_\Sigma(w)=(1-\theta)^{-N_B}
p_{\Sigma/(1-\theta)}(w)$,
$$\Psi_\theta(W)=p_{\Gamma_A}(0)(1-\theta)^{-N_B}\,\mathbb E\Big[|\Phi|_W(Y_\theta)\big(1+\tfrac{Q}{1-\theta}\big)\Big],\qquad
Y_\theta=(1-\theta)^{-1/2}Y,\ \ Q=\langle\Sigma^{-1}Y,Y\rangle\sim\mathrm{Gamma}(N_B,1),$$
with $Y$ as in Lemma 3.2(b). For $\theta\le\frac14$: $(1-\theta)^{-N_B}\le(4/3)^n$, $1+Q/(1-\theta)\le\frac43(1+Q)$,
$|u_x(cw)|\le|u_x(w)|+1$ for $c=(1-\theta)^{-1/2}\in[1,2/\sqrt3]$, and $|Y_{\theta,l}'|^2\le\frac43|Y'_l|^2$. With
$Y_i=P(x_i)G(x_i)$: $|u_{x_i}(Y_i)|\le\sum_l|\log|x_i-z_l||+|\log|G(x_i)||+\frac{r^2}2+\frac\gamma2$, and
$|\log t|\le L(t)+\log(2r)$ for $0<t\le2r$. Hence, with $a_r:=2+\frac{r^2}2+\frac\gamma2+n\log(2r)\ge1$,
$$1+|u_{x_i}(Y_{\theta,i})|\le a_r\Big(1+\sum_lL(|x_i-z_l|)\Big)\big(1+|\log|G(x_i)||\big),$$
so that, using $Y'_l=P'(z_l)G(z_l)$,
$$\Psi_\theta(W)\le(4/3)^{2n+1}a_r^{\,j}\,\Lambda(W)\cdot\Big[p_{\Gamma_A}(0)\prod_l|P'(z_l)|^2\Big]\cdot
\mathbb E\Big[\prod_i(1+|\log|G(x_i)||)\prod_l|G(z_l)|^2(1+Q)\Big].$$
*The bracket:* $\prod_l|P'(z_l)|^2=\prod_{l<l'}|z_l-z_{l'}|^4$, so by Lemma 3.2(e)
$p_{\Gamma_A}(0)\prod_l|P'(z_l)|^2\le\pi^{-m}\prod_{n<m}n!\,\prod_{l<l'}|z_l-z_{l'}|^2\le\pi^{-m}\prod_{n<m}n!\,(2r)^{m(m-1)}$.
*The expectation:* by Hölder with $K=j+m+1$ factors it is at most
$\prod_i\|1+|\log|G(x_i)||\|_K\prod_l\|G(z_l)\|_{2K}^2\,\|1+Q\|_K$. Since $G(x_i)\sim CN(0,v_i)$ with
$v_i\in[v_-,v_+]$ (Lemma 3.2(c),(d); $x_i\notin Z$ by admissibility), $\|\log|G(x_i)|\|_K\le\frac12\max(|\log v_-|,
|\log v_+|)+\|\log|\zeta_0|\|_K$; $\|G(z_l)\|_{2K}^2=(K!)^{1/K}\mathrm{Var}\,G(z_l)\le Kv_+$; $\|Q\|_K<\infty$ depends only
on $N_B,K$. All bounds depend only on $(n,r)$. For $m=0$ the same computation applies with $G=F$,
$\mathrm{Var}\,F(x)=e^{|x|^2}\in[1,e^{r^2}]$, $\Lambda=1$. $\square$

*Comment.* This is where the logarithmic singularity of $\bar U$ at zeros is handled: under the Palm-type conditioning on
zeros at $z_1,\dots,z_m$, $\bar U(x_i)=\sum_l\log|x_i-z_l|+\log|G(x_i)|+O_r(1)$ with $G(x_i)$ a non-degenerate Gaussian,
uniformly in the configuration; the deterministic part produces exactly the factor $\Lambda$, and the Vandermonde factors
from $p_{\Gamma_A}(0)$ and from $\prod|F'(z_l)|^2$ cancel (Lemma 3.2(e)).

### 3.5 Covariance comparison (from BB1)

**Lemma 3.4.** (a) Let $W$ be admissible, $|W|=n\ge2$, its labels split as $I\sqcup J$ (nonempty) with
$d=d(W_I,W_J)\ge\Delta^*(n)$, and $\eta:=2C^*(n)e^{-(d-\Delta^*(n))^2/2}$. Then
$(1-\eta)\Gamma_{IJ}\le\Gamma_W\le(1+\eta)\Gamma_{IJ}$, where $\Gamma_{IJ}=\Gamma_{W_I}\oplus\Gamma_{W_J}$ (block-diagonal
part of $\Gamma_W$ for the coordinates of $V_W$ grouped by labels).
(b) There is $D_1(n)\ge\Delta^*(n)$ such that for every admissible $W$ with $|W|\le n$, the components $W_1,\dots,W_N$ of
$\mathcal G_{D_1(n)}(W)$ satisfy $\frac{15}{16}\Gamma_{\rm bl}\le\Gamma_W\le\frac{17}{16}\Gamma_{\rm bl}$,
$\Gamma_{\rm bl}=\oplus_c\Gamma_{W_c}$, and $\mathrm{diam}\,W_c\le(n-1)D_1(n)$.

*Proof.* (a) For $\delta\in\mathbb C^N$, $\langle\Gamma_W\delta,\delta\rangle=\mathbb E|\mathcal L F|^2$ with
$\mathcal LF=\sum_c\bar\delta_c(V_W)_c$, a functional of the form in BB1 for the $|W|$ points of $W$ (values at field points,
values and derivatives at zero points). Split $\mathcal L=L^I+L^J$ by labels; then
$\langle\Gamma_{IJ}\delta,\delta\rangle=\mathbb E|L^IF|^2+\mathbb E|L^JF|^2$ and
$\langle\Gamma_W\delta,\delta\rangle-\langle\Gamma_{IJ}\delta,\delta\rangle=2\,\mathrm{Re}\,\mathbb E[L^IF\overline{L^JF}]$,
which by BB1 ($k=|W|$; $d-\Delta(k)\ge d-\Delta^*(n)\ge0$) is at most $\eta\langle\Gamma_{IJ}\delta,\delta\rangle$ in absolute
value. (b) Choose $D_1(n)\ge\Delta^*(n)$ so that $\eta_1=2C^*(n)e^{-(D_1-\Delta^*)^2/2}$ satisfies
$(1+\eta_1)^n\le\frac{17}{16}$, $(1-\eta_1)^n\ge\frac{15}{16}$. Apply (a) successively to $W_1$ vs
$W_2\cup\dots\cup W_N$, then to $W_2$ vs $W_3\cup\dots\cup W_N$, etc. (each time $\le n$ points, separation
$\ge D_1(n)$, Lemma 2.6), and compose the operator inequalities (if $\Gamma'\le(1+\eta)\Gamma''$ then
$\Gamma_1\oplus\Gamma'\le(1+\eta)(\Gamma_1\oplus\Gamma'')$). $\square$

### 3.6 Global bound

**Proposition 3.5.** For each $n$ there is $C_{\rm glob}(n)$ such that for every admissible $W$ with $|W|\le n$ and every
$\theta\in[0,\frac18]$: $\Psi_\theta(W)\le C_{\rm glob}(n)\Lambda(W)$. In particular $\rho(W)$ converges absolutely and
$|\rho(W)|\le\rho^{\rm abs}(W)\le C_{\rm glob}(n)\Lambda(W)$.

*Proof.* Take the clusters $W_c$ of Lemma 3.4(b). By Lemma 2.2(a),(b) with $\eta=\frac1{16}$, at $w=(0,w_B)$:
$q_W\le\frac{16}{15}q_{\rm bl}$ and $p_{\Gamma_W}\le(\frac{16}{15})^Ne^{q_{\rm bl}/16}p_{\Gamma_{\rm bl}}$, so
$(1+q_W)e^{\theta q_W}p_{\Gamma_W}\le(\frac{16}{15})^{N+1}(1+q_{\rm bl})e^{\theta'q_{\rm bl}}p_{\Gamma_{\rm bl}}$ with
$\theta'=\frac{16}{15}\theta+\frac1{16}<\frac14$. Since $\Gamma_{\rm bl}$ is block diagonal and the $A$-coordinates split
along the clusters, $p_{\Gamma_{\rm bl}}(0,w_B)=\prod_cp_{\Gamma_{W_c}}(0,w_{B_c})$, $q_{\rm bl}=\sum_cq_{W_c}$, and
$1+\sum_cq_{W_c}\le\prod_c(1+q_{W_c})$; also $|\Phi|_W=\prod_c|\Phi|_{W_c}$. Hence
$\Psi_\theta(W)\le(\frac{16}{15})^{2n+1}\prod_c\Psi_{\theta'}(W_c)$. Translate each $W_c$ so that one of its points is at
$0$; it then lies in $\bar D(0,r_n)$, $r_n=\max(1,(n-1)D_1(n))$. Lemma 3.1 and Proposition 3.3 give
$\Psi_{\theta'}(W_c)\le C_{\rm loc}(|W_c|,r_n)\Lambda(W_c)$, and $\prod_c\Lambda(W_c)\le\Lambda(W)$ by (O1). $\square$

### 3.7 Clustering

**Proposition 3.6.** For $n\ge2$ there is $C_{\rm cl}(n)$ such that for every admissible $W$ with $|W|=n$ and every split
$I\sqcup J$ of its labels into nonempty sets,
$$|\rho(W)-\rho(W_I)\rho(W_J)|\le C_{\rm cl}(n)\,\Lambda(W)\,e^{-d(W_I,W_J)^2/8}.$$

*Proof.* Let $d=d(W_I,W_J)$, $N=j+2m\le2n$. Choose $D_2(n)\ge2\Delta^*(n)$ such that
$\eta(d)=2C^*(n)e^{-(d-\Delta^*(n))^2/2}\le\frac1{8n}$ for $d\ge D_2(n)$. For such $d$, Lemma 3.4(a) gives
$(1-\eta)\Gamma_{IJ}\le\Gamma_W\le(1+\eta)\Gamma_{IJ}$ with $\eta\le\min(\frac1{4N},\frac18)$, and Lemma 2.2(c) at
$w=(0,w_B)$ gives $|p_{\Gamma_W}-p_{\Gamma_{IJ}}|\le4N\eta(1+q_{IJ})e^{\eta q_{IJ}}p_{\Gamma_{IJ}}$, where
$q_{IJ}=q_{W_I}+q_{W_J}$ and $p_{\Gamma_{IJ}}(0,w_B)=p_{\Gamma_{W_I}}(0,w_{B_I})p_{\Gamma_{W_J}}(0,w_{B_J})$. Since
$\Phi_W=\Phi_{W_I}\Phi_{W_J}$, Fubini gives $\int\Phi_Wp_{\Gamma_{IJ}}(0,\cdot)=\rho(W_I)\rho(W_J)$ (all integrals absolutely
convergent by Prop. 3.5). Subtracting,
$$|\rho(W)-\rho(W_I)\rho(W_J)|\le4N\eta\,\Psi_\eta(W_I)\Psi_\eta(W_J)\le8n\eta\,C_{\rm glob}(n)^2\Lambda(W_I)\Lambda(W_J)
\le8n\eta\,C_{\rm glob}(n)^2\Lambda(W),$$
and $\eta\le2C^*(n)e^{-d^2/8}$ because $d-\Delta^*\ge d/2$. For $d<D_2(n)$, Prop. 3.5 and (O1) give
$|\rho(W)-\rho(W_I)\rho(W_J)|\le(C_{\rm glob}+C_{\rm glob}^2)\Lambda(W)\le(C_{\rm glob}+C_{\rm glob}^2)
e^{D_2^2/8}e^{-d^2/8}\Lambda(W)$. $\square$

---

## 4. Kac–Rice representation of mixed moments (unbounded weights)

**Proposition 4.1.** Let $j,m\ge0$, $j+m\ge1$; $g_1,\dots,g_j$ real bounded Borel functions on $\mathbb C$ with compact
support; $\psi$ a real bounded Borel function on $\mathbb C^m$ with compact support ($\psi\equiv1$ if $m=0$). Then
$$\mathbb E\Big[\prod_{i=1}^jA_{g_i}\cdot\sum\nolimits^{\neq}_{(a_1,\dots,a_m)}\psi(a_1,\dots,a_m)\Big]
=\int_{\mathbb C^{j}\times\mathbb C^m}\prod_ig_i(x_i)\,\psi(Z)\,\rho(X;Z)\,dA(X)\,dA(Z),\tag{4.1}$$
and both sides converge absolutely:
$\mathbb E[\prod_i\int|g_i||\bar U|dA\cdot\sum^{\neq}|\psi|]=\int\prod_i|g_i||\psi|\rho^{\rm abs}\le
C_{\rm glob}(j+m)\int\prod_i|g_i||\psi|\Lambda<\infty$ (by (O3)).

*Proof.* (i) $m=0$: for distinct $x_i$, $(F(x_i))_i\sim CN(0,\Gamma_X)$, so $\mathbb E\prod\bar U(x_i)=\rho(X;\emptyset)$;
moreover $\mathbb E\prod|\bar U(x_i)|\le\mathbb E|\bar U(0)|^j<\infty$ (Hölder, stationarity), and Fubini gives (4.1).

(ii) $m\ge1$, $X$ fixed with distinct points. Let $U_X=\{Z\in\mathbb C^m:\ z_l\text{ pairwise distinct},\ z_l\notin
\{x_1,\dots,x_j\}\}$ (open in $\mathbb R^{2m}$), $Z(t)=(F(z_1),\dots,F(z_m))$ for $t=Z\in U_X$, $u=0$,
$Y^t\equiv(F(x_1),\dots,F(x_j))\in\mathbb R^{2j}$ ($W$ a one-point space), $g(t,y)=G(y)$ with $G$ bounded continuous on
$\mathbb C^j$. Hypotheses of BB2: (i) Gaussian; (ii) $C^1$ (holomorphic) paths; (iii) $\mathrm{Var}\,Z(t)>0$ by
Lemma 2.3 (a circular complex vector is non-degenerate as a real vector iff its complex covariance is positive definite);
(iv) $\{\exists t:\ Z(t)=0,\ \det Z'(t)=0\}\subset\{F\text{ has a multiple zero}\}$, null by Lemma 2.4; (a), (b) trivially.
The real Jacobian of the holomorphic map $t\mapsto Z(t)$, whose complex Jacobian is $\mathrm{diag}(F'(z_l))$, has
$|\det Z'(t)|=\prod_l|F'(z_l)|^2$. The Gaussian regression of $(F(x_i),F'(z_l))$ on $Z(t)=V_A$ is described in
Lemma 3.2(b), so by Lemma 3.2(a) the integrand of BB2 equals
$\rho^G(X;Z):=\int G(w_X)\prod_l|w'_l|^2p_{\Gamma_W}(0,w_B)\,dA(w_B)$, $W=(X;Z)$ admissible. Hence for compact
$I\subset U_X$: $\mathbb E[G(F(X))\cdot\#\{\text{ordered }m\text{-tuples of distinct zeros in }I\}]=\int_I\rho^G(X;Z)dA(Z)$.

(iii) For $G\ge0$ both sides are measures in $I$ on the Borel sets of $U_X$ which agree on compact sets; they are finite
on compacts because the right side is $\le\|G\|_\infty\int_I\rho(\emptyset;Z)dA\le\|G\|_\infty C_{\rm glob}(m)|I|$
(Prop. 3.5 — a purely analytic bound, so there is no circularity). Compact subsets of $U_X$ form a $\pi$-system generating
its Borel $\sigma$-field and exhaust $U_X$; by the uniqueness theorem for measures the two sides agree on all Borel subsets
of $U_X$. Since a.s. no zero lies at an $x_i$ and $\mathbb C^m\setminus U_X$ is Lebesgue-null and contains no tuple of
distinct zeros avoiding $X$, we get $\mathbb E[G(F(X))\sum^{\neq}\psi]=\int\psi\,\rho^G(X;\cdot)\,dA$ for $\psi=\mathbf1_B$,
hence (linearity, monotone limits) for every bounded Borel $\psi\ge0$ with compact support.

(iv) *Unbounded weights.* $G_M(w)=\prod_i\min(|u_{x_i}(w_i)|,M)$ is bounded continuous on $\mathbb C^j$ and increases to
$\prod_i|u_{x_i}(w_i)|$; monotone convergence on both sides gives
$\mathbb E[\prod_i|\bar U(x_i)|\sum^{\neq}\psi]=\int\psi\rho^{\rm abs}(X;\cdot)\le C_{\rm glob}\int\psi\Lambda(X;\cdot)<\infty$.
Then $G^s_M(w)=\prod_iT_M(u_{x_i}(w_i))$, $T_M(s)=\max(-M,\min(M,s))$, is bounded continuous (the $i$-th factor equals
$-M$ near $w_i=0$), $|G^s_M|\le\prod|u_{x_i}|$ and $G^s_M\to\prod_iu_{x_i}$ off $\{\exists i:\,w_i=0\}$. This set is null both
for the law of $F(X)$ and for the conditional law of Lemma 3.2(b) ($P(x_i)\ne0$, $\mathrm{Var}\,G(x_i)\ge v_->0$).
Dominated convergence on both sides gives $\mathbb E[\prod_i\bar U(x_i)\sum^{\neq}\psi]=\int\psi\rho(X;\cdot)$; signed
$\psi$ by linearity.

(v) Integrate over $X$ against $\prod g_i(x_i)$: $(X,\omega)\mapsto\prod_ig_i(x_i)\bar U(x_i)\sum^{\neq}\psi$ is jointly
measurable; Tonelli for the absolute version (finite by (iv) and (O3)) and then Fubini give (4.1). $\square$

**Corollary 4.2.** (a) $\rho(\emptyset;z)=1/\pi$ (Edelman–Kostlan intensity: $p_{F(z)}(0)=1/(\pi e^{|z|^2})$,
$\mathrm{Var}(F'(z)\mid F(z))=e^{|z|^2}$), so $\mathbb E\#(\mathcal Z\cap B)=|B|/\pi$; in particular for a Lebesgue-null
set $E$, a.s. $\mathcal Z\cap E=\emptyset$. (b) $\mathbb E\#(\mathcal Z\cap K)^k<\infty$ for compact $K$ (write
$\#^k=\sum_{m\le k}S(k,m)(\#)_m$ and use (4.1) with $j=0$ and $\rho(\emptyset;Z)\le C_{\rm glob}(m)$). (c) $A_g$ and $N_\varphi$
($g,\varphi$ bounded Borel, compact support) have all moments: $\mathbb E|A_g|^k\le\|g\|_1^k\mathbb E|\bar U(0)|^k$
(Jensen, stationarity), $|N_\varphi|\le\|\varphi\|_\infty\#(\mathcal Z\cap\mathrm{spt}\,\varphi)$. (d) For Borel
$f\ge0$: $\mathbb E\sum_af(a)=\pi^{-1}\int f$ and $\mathbb E\sum_{a\ne b}f(a)f(b)=\iint f\otimes f\,\rho(\emptyset;\cdot,\cdot)
\le C_{\rm glob}(2)(\int f)^2$ (monotone convergence from bounded compactly supported truncations). $\square$

---

## 5. Truncated functions, cumulants, and (M)

### 5.1 Truncated (Ursell) mixed functions

For a typed label set $T$ and admissible $W_T$ let
$$\rho^T(W_T)=\sum_{\pi\in\Pi(T)}(-1)^{|\pi|-1}(|\pi|-1)!\prod_{B\in\pi}\rho(W_B),\qquad\text{equivalently}\qquad
\rho(W_T)=\sum_{\pi\in\Pi(T)}\prod_{B\in\pi}\rho^T(W_B)$$
(Möbius inversion on the partition lattice — the same combinatorics as the moment–cumulant relations, cf. NS CMP (4.2),
(4.3)); set $\rho^T=0$ on non-admissible configurations. $\rho^T$ is translation invariant (Lemma 3.1). Note
$\rho^T=\rho=\mathbb E\bar U=0$ for a single field label and $=1/\pi$ for a single zero label.

**Proposition 5.1 (decay of truncated functions).** For each $n\ge1$ there are $C_T(n)<\infty$, $c_n>0$ such that for every
typed $T$ with $|T|=n$ and admissible $W_T$:
$\ |\rho^T(W_T)|\le C_T(n)\,\Lambda(W_T)\,e^{-c_n\,\mathrm{diam}(W_T)^2}.$

*Proof.* Induction on $n$; $n=1$ is clear. Let $n\ge2$; $\mathrm{diam}(W_T)>0$. By Lemma 2.6 with
$D=\mathrm{diam}/(n-1)$ choose a component $I$ of $\mathcal G_D$ and $J=T\setminus I$; then $d(W_I,W_J)\ge D$. Separating in
the inversion formula the partition $\{T\}$, the partitions refining $\{I,J\}$ (whose total is
$\rho(W_I)\rho(W_J)$, by the inversion formulas for $I$ and $J$), and the set $\mathfrak M$ of the remaining partitions
(those $\pi\ne\{T\}$ having a block meeting both $I$ and $J$):
$$\rho^T(W_T)=\rho(W_T)-\rho(W_I)\rho(W_J)-\sum_{\pi\in\mathfrak M}\prod_{B\in\pi}\rho^T(W_B).$$
For $\pi\in\mathfrak M$ the block $B_0$ meeting $I$ and $J$ has $2\le|B_0|\le n-1$ and $\mathrm{diam}(W_{B_0})\ge D$; by the
induction hypothesis and (O1), $|\prod_B\rho^T(W_B)|\le(\max_{n'<n}C_T(n'))^n\Lambda(W_T)e^{-c'D^2}$,
$c'=\min_{n'<n}c_{n'}$. Proposition 3.6 bounds the first difference by $C_{\rm cl}(n)\Lambda(W_T)e^{-D^2/8}$. Hence the
claim with $c_n=\min(\frac18,c')/(n-1)^2$. $\square$

**Corollary 5.2 (integrability, uniform).** For typed $T$, $|T|=n$, and $s_0\in T$:
$$\sup_{y_{s_0}\in\mathbb C}\int_{\mathbb C^{n-1}}|\rho^T(W_T)|\prod_{s\ne s_0}dA(y_s)\le\mathsf M(n):=C_T(n)(n+1)^n\Big[\pi^{n-1}+
\sum_{\ell\ge1}(\pi4^\ell)^{n-1}e^{-c_n4^{\ell-1}}\Big]<\infty .$$
*Proof.* Split into $\{\mathrm{diam}\le1\}$ and the shells $\{2^{\ell-1}<\mathrm{diam}\le2^\ell\}$, on which all
$|y_s-y_{s_0}|\le2^\ell$; apply Prop. 5.1 and (O3) with $R=2^\ell$. $\square$

This is the step where integrability near coinciding points matters: near the diagonals $x_i=z_l$ the truncated functions
may be unbounded, but only through $\Lambda$, which is integrable with the explicit bound (O3); near $z_l=z_{l'}$ or
$x_i=x_{i'}$ they are bounded.

### 5.2 Mixed cumulant formula

**Proposition 5.3.** Let $k\ge1$, $S=\{1,\dots,k\}=S_f\sqcup S_z$, $g,\varphi$ real bounded Borel with compact support,
$X_r=A_g$ ($r\in S_f$), $X_r=N_\varphi$ ($r\in S_z$). For $\gamma\in\Pi(S_z)$ let $T_\gamma=S_f\sqcup\gamma$ be the typed label
set with field labels $r\in S_f$ (weight $f_r=g$) and zero labels $\beta\in\gamma$ (weight $f_\beta=\varphi^{|\beta|}$), and
for $B\subseteq T_\gamma$ put $t(B)=\int\prod_{s\in B}f_s(y_s)\,\rho^T(W_B)\prod_{s\in B}dA(y_s)$ (absolutely convergent by
Cor. 5.2). Then
$$\kappa(X_1,\dots,X_k)=\sum_{\gamma\in\Pi(S_z)}t(T_\gamma).$$

*Proof.* Fix a nonempty $S'\subseteq S$ and write $S'_f=S'\cap S_f$, $S'_z=S'\cap S_z$; $T^{S'}_\gamma$ is defined
likewise for $\gamma\in\Pi(S'_z)$.

*Moments.* A.s. $\prod_{r\in S'_z}N_\varphi=\sum_{(a_r)\in\mathcal Z^{S'_z}}\prod_r\varphi(a_r)$ (finite sums). Grouping the
tuples according to the partition $\{r\sim r'\iff a_r=a_{r'}\}$ yields
$\sum_{\gamma\in\Pi(S'_z)}\sum^{\neq}_{(b_\beta)_{\beta\in\gamma}}\prod_\beta\varphi(b_\beta)^{|\beta|}$. Multiplying by
$\prod_{r\in S'_f}A_g$ and applying Prop. 4.1 (with $\psi(Z)=\prod_\beta\varphi^{|\beta|}(z_\beta)$):
$\mathbb E\prod_{r\in S'}X_r=\sum_{\gamma\in\Pi(S'_z)}m(T^{S'}_\gamma)$, $m(T)=\int\prod f_s\,\rho(W_T)$.

*Expansion.* Inserting $\rho(W_T)=\sum_{\pi\in\Pi(T)}\prod_{B\in\pi}\rho^T(W_B)$ and using Fubini (blocks involve
disjoint variables; each $t(B)$ converges absolutely): $m(T^{S'}_\gamma)=\sum_{\pi\in\Pi(T^{S'}_\gamma)}\prod_{B\in\pi}t(B)$.

*Re-indexing.* The map $(\gamma,\pi)\mapsto(\sigma,(\gamma_D)_{D\in\sigma})$, where for $B\in\pi$
$D(B)=(B\cap S'_f)\cup\bigcup_{\beta\in B\cap\gamma}\beta$, $\sigma=\{D(B):B\in\pi\}\in\Pi(S')$ and
$\gamma_{D(B)}=B\cap\gamma\in\Pi(D(B)\cap S'_z)$, is a bijection from
$\{(\gamma,\pi):\gamma\in\Pi(S'_z),\ \pi\in\Pi(T^{S'}_\gamma)\}$ onto
$\{(\sigma,(\gamma_D)_D):\sigma\in\Pi(S'),\ \gamma_D\in\Pi(D\cap S'_z)\}$ (inverse: $\gamma=\bigcup_D\gamma_D$,
$\pi=\{(D\cap S'_f)\cup\gamma_D:D\in\sigma\}$; each such set is nonempty because $D$ is). Under it the typed set $B$ equals
$T^D_{\gamma_D}$ with the same weights. Therefore
$$\mathbb E\prod_{r\in S'}X_r=\sum_{\sigma\in\Pi(S')}\prod_{D\in\sigma}\tau(D),\qquad
\tau(D):=\sum_{\gamma_D\in\Pi(D\cap S_z)}t(T^D_{\gamma_D}),$$
where $\tau(D)$ depends only on $D$.

*Identification.* $(\kappa(X_D))_D$ and $(\tau(D))_D$ satisfy the same relations for all nonempty $S'\subseteq S$; the term
$\sigma=\{S'\}$ isolates the value at $S'$ in terms of values on proper subsets, so by induction on $|S'|$,
$\tau(S')=\kappa(X_{S'})$. Take $S'=S$. $\square$

### 5.3 Proof of (M)

**Theorem 5.4 = (M).** For every $k\ge2$ there is $C_k$ such that for all real bounded Borel $g,\varphi$ with compact
support, $|\kappa_k(A_g+N_\varphi)|\le C_k(\|g\|_k^k+\|\varphi\|_k^k)$. One may take
$C_k=2^k\,\mathrm{Bell}(k)\max_{n\le k}\mathsf M(n)$; it does not depend on the supports.

*Proof.* By multilinearity, $\kappa_k(A_g+N_\varphi)=\sum_{S_f\subseteq S}\kappa(X^{S_f}_1,\dots,X^{S_f}_k)$ with $X^{S_f}$
as in Prop. 5.3. For each $S_f$ and $\gamma\in\Pi(S_z)$, apply Lemma 2.1 to $K=|\rho^T(W_{T_\gamma})|$ (constant
$\le\mathsf M(|T_\gamma|)$ by Cor. 5.2, for either type of fixed label), with exponents $q_r=k$ for $r\in S_f$ and
$q_\beta=k/|\beta|$ for $\beta\in\gamma$ ($\sum1/q=(|S_f|+|S_z|)/k=1$):
$$|t(T_\gamma)|\le\mathsf M\,\|g\|_k^{|S_f|}\prod_{\beta\in\gamma}\||\varphi|^{|\beta|}\|_{k/|\beta|}
=\mathsf M\,\|g\|_k^{|S_f|}\|\varphi\|_k^{|S_z|}\le\mathsf M\,(\|g\|_k^k+\|\varphi\|_k^k)$$
(weighted AM–GM). Sum over the $\le2^k\mathrm{Bell}(k)$ pairs $(S_f,\gamma)$. $\square$

**Remark 5.5.** (1) With $g=0$: $|\kappa_k(N_\varphi)|\le C_k\|\varphi\|_k^k\le C_k\|\varphi\|_\infty^{k-2}\|\varphi\|_2^2$ for
bounded compactly supported $\varphi$, no regularity. A shorter route for this pure-zero case: NS CMP Theorems 1.3 and
1.4 give boundedness and clustering of $\rho_k$ with the fast decreasing $\phi(x)=e^{-x^2/8}$ (for $d<2\Delta_k$ use
boundedness), i.e. the hypotheses of their Claim 4.1; Claims 4.1–4.2 give $\sup_{z_k}\int|\rho_k^T|<\infty$; Claim 4.3 is
Prop. 5.3 with $S_f=\emptyset$; and Lemma 2.1 replaces their Claim 4.4, which only gives
$|s_k(h)|\le C_k\|h\|_\infty^kA(\mathrm{spt}\,h)$ — *not* sufficient for (Lp-a) (see Remark 6.6). (2) The proof gives more:
$|\kappa(A_{g_1},\dots,A_{g_j},N_{\varphi_1},\dots,N_{\varphi_m})|\le C\sum_{\gamma}\prod\|\cdot\|$ with the Hölder
exponents above.

---

## 6. (Lp-a) and (Lp-b)

### 6.1 Unbounded test functions

**Lemma 6.1.** Let $\psi$ be real, Borel, compactly supported, $\psi\in L^2(\mathbb C)$. Then: (a) $n(\psi)=\sum_{a\in\mathcal Z}
\psi(a)$ is a.s. a finite sum, and changing $\psi$ on a null set changes $n(\psi)$ only on a null event (Cor. 4.2(a));
(b) $n(\psi)\in L^2(\Omega)$, $\mathbb En(\psi)=\pi^{-1}\int\psi$; (c) $\mathrm{Var}\,n(\psi)\le C_2\|\psi\|_2^2$ with
$C_2$ the constant of (M) for $k=2$. Consequently $\sigma(R,\psi)^2\le C_2R^2\|\psi\|_2^2$ for all $R>0$.

*Proof.* (a) $\mathcal Z$ is locally finite and $\psi$ has compact support. (b) By Cor. 4.2(d),
$\mathbb En(|\psi|)^2\le\pi^{-1}\|\psi\|_2^2+C_{\rm glob}(2)\|\psi\|_1^2<\infty$ ($\psi\in L^1$ by compact support), and
$\mathbb En(\psi^\pm)=\pi^{-1}\int\psi^\pm$. (c) For $\psi_M=\psi\mathbf1_{|\psi|\le M}$, (M) with $k=2$, $g=0$ gives
$\mathrm{Var}\,n(\psi_M)\le C_2\|\psi_M\|_2^2\le C_2\|\psi\|_2^2$, and
$\mathbb E|n(\psi)-n(\psi_M)|^2\le\pi^{-1}\|\psi-\psi_M\|_2^2+C_{\rm glob}(2)\|\psi-\psi_M\|_1^2\to0$. Scaling:
$n(R,\psi)=n(\psi(\cdot/R))$, $\|\psi(\cdot/R)\|_2^2=R^2\|\psi\|_2^2$. $\square$

(Equivalently, BB4 gives $\sigma(R,\psi)^2\le\|M\|_\infty R^2\|\psi\|_2^2$, NS IMRN Corollary 2.4.) Note that $n(R,h)$ for
unbounded $h\in L^p$ may have *infinite* moments of order $>p$ (e.g. $\mathbb E\,n(R,|h|)^k\ge\pi^{-1}R^2\int|h|^k$), so its
cumulants need not exist; this is why one must truncate before using cumulants.

**Truncation.** For $T>0$ write $h_T=h\mathbf1_{|h|\le T}$, $h^T=h\mathbf1_{|h|>T}$. Then a.s.
$\bar n(R,h)=\bar n(R,h_T)+\bar n(R,h^T)$, and by Lemma 6.1 and Minkowski in $L^2(\Omega)$:
$$\sigma(R,h^T)^2\le C_2R^2\int_{|h|>T}h^2,\qquad|\sigma(R,h)-\sigma(R,h_T)|\le\sigma(R,h^T).\tag{6.1}$$
$n(R,h_T)=N_{\varphi_R}$ with $\varphi_R=h_T(\cdot/R)$ bounded and compactly supported: all moments are finite (Cor. 4.2)
and by (M) with $g=0$,
$$|\kappa_k(n(R,h_T))|\le C_k\|\varphi_R\|_k^k=C_kR^2\int_{|h|\le T}|h|^k.\tag{6.2}$$

**Lemma 6.2.** Let $h$ be real, compactly supported, $h\in L^2$, $\sigma(R,h)>0$ for large $R$. Suppose there are
$T(R)>0$ and $m_0\ge3$ with (i) $\sigma(R,h^{T(R)})/\sigma(R,h)\to0$ and (ii)
$\kappa_k(n(R,h_{T(R)}))/\sigma(R,h)^k\to0$ for every $k\ge m_0$. Then $h$ is normal.

*Proof.* By (6.1) and (i), $a_R:=\sigma(R,h_{T(R)})/\sigma(R,h)\to1$. $Y_R:=\bar n(R,h_{T(R)})/\sigma(R,h_{T(R)})$ has all
moments, $\mathbb EY_R=0$, $\mathrm{Var}\,Y_R=1$, and $\kappa_k(Y_R)=a_R^{-k}\kappa_k(n(R,h_{T(R)}))/\sigma(R,h)^k\to0$ for
$k\ge m_0$. For any sequence $R_\nu\to\infty$, BB3 gives $Y_{R_\nu}\to N(0,1)$. Now
$\bar n(R,h)/\sigma(R,h)=a_RY_R+b_R$ with $\mathbb Eb_R^2=(\sigma(R,h^{T(R)})/\sigma(R,h))^2\to0$; by Slutsky
$\bar n(R_\nu,h)/\sigma(R_\nu,h)\to N(0,1)$. The sequence being arbitrary, the convergence holds as $R\to\infty$. $\square$

### 6.2 The two theorems

**Theorem 6.3 = (Lp-a).** Let $2<p<\infty$, $h$ real, compactly supported, $h\in L^p(\mathbb R^2)$, and
$\liminf_{R\to\infty}R^{-2/p}\sigma(R,h)>0$. Then $h$ is normal.

*Proof.* There are $c_*>0$, $R_0$ with $\sigma(R,h)\ge c_*R^{2/p}$ for $R\ge R_0$; $h\in L^2$ by Hölder. Let
$\varepsilon(t)=\int_{|h|>t}|h|^p\to0$ ($t\to\infty$, dominated convergence), $T(R)=R^{2/p}$, $m_0=\max(3,\lfloor p\rfloor+1)$.
(i) $\int_{|h|>T}h^2\le T^{2-p}\varepsilon(T)$, so by (6.1)
$\sigma(R,h^{T(R)})^2\le C_2R^2R^{2(2-p)/p}\varepsilon(R^{2/p})=C_2R^{4/p}\varepsilon(R^{2/p})$, and the ratio in (i) is
$\le(C_2\varepsilon(R^{2/p}))^{1/2}/c_*\to0$.
(ii) For $k\ge m_0$ (so $k>p$) and $1\le M\le T$:
$\int_{|h|\le T}|h|^k\le M^k|\mathrm{spt}\,h|+T^{k-p}\varepsilon(M)$. By (6.2), with $R^2T(R)^{k-p}=R^{2k/p}$,
$$\frac{|\kappa_k(n(R,h_{T(R)}))|}{\sigma(R,h)^k}\le\frac{C_k}{c_*^k}\Big[M^k|\mathrm{spt}\,h|\,R^{2-2k/p}+\varepsilon(M)\Big].$$
Since $2-2k/p<0$, the $\limsup_{R\to\infty}$ is $\le C_kc_*^{-k}\varepsilon(M)$ for every $M$; let $M\to\infty$. Lemma 6.2
applies. $\square$

**Theorem 6.4 = (Lp-b).** Let $2<p<\infty$, $h$ real, compactly supported, $[h]_p^p:=\sup_tt^p|\{|h|>t\}|<\infty$, and
$R^{-2/p}\sigma(R,h)\to\infty$. Then $h$ is normal.

*Proof.* $h\in L^2$ (compact support, $p>2$). Layer-cake: for $T>0$,
$\int_{|h|>T}h^2=T^2|\{|h|>T\}|+\int_T^\infty2t|\{|h|>t\}|dt\le\frac p{p-2}[h]_p^pT^{2-p}$, and for $k>p$,
$\int_{|h|\le T}|h|^k=\int_0^Tkt^{k-1}|\{t<|h|\le T\}|dt\le\frac k{k-p}[h]_p^pT^{k-p}$. With $T(R)=R^{2/p}$:
(i) $\sigma(R,h^{T(R)})^2\le C_2\frac p{p-2}[h]_p^pR^{4/p}=o(\sigma(R,h)^2)$;
(ii) $|\kappa_k(n(R,h_{T(R)}))|\le C_k\frac k{k-p}[h]_p^pR^{2k/p}=o(\sigma(R,h)^k)$ for every $k>p$.
Lemma 6.2 with $m_0=\max(3,\lfloor p\rfloor+1)$ applies. $\square$

### 6.3 Remarks requested by the task

**Remark 6.5 (why the height $\approx R^{2/p}$).** With $T=\tau R^{2/p}$ the tail bound is
$R^2\int_{|h|>T}h^2\lesssim\tau^{2-p}R^{4/p}\times[\varepsilon\text{ or }1]$ and the main bound is
$R^2\int_{|h|\le T}|h|^k\lesssim\tau^{k-p}R^{2k/p}\times[\varepsilon'\text{ or }1]$ ($L^p$ or $L^{p,\infty}$): $R^{2/p}$ is
exactly the height at which both are of the order of $(R^{2/p})^2$, resp. $(R^{2/p})^k$, i.e. of the assumed size of
$\sigma^2$, resp. $\sigma^k$. (It is also the size of the contribution $R^{2/p}|a|^{-2/p}$ of a single zero $a$ at distance
$O(1)$ from a singularity $|x|^{-2/p}$ of $h$, the extremal profile of $L^{p,\infty}$.)

**Remark 6.6 (why $\liminf>0$ suffices for $L^p$ but not for $L^{p,\infty}$).** For $h\in L^p$ the tails carry the extra
factors $\varepsilon(T)\to0$ (variance of the cut-off part) and $\varepsilon(M)$ (the $M$-splitting in (ii)), so both
requirements of Lemma 6.2 hold with $\sigma\asymp R^{2/p}$. For $h\in L^{p,\infty}$ these factors are absent: if
$\sigma\asymp R^{2/p}$, the normalized tail is $\lesssim\tau^{2-p}$ (small only if $\tau\gg1$) while the normalized
$k$-th cumulant of the bounded part is $\lesssim C_k\tau^{k-p}$ (small only if $\tau\ll1$); no choice of $T(R)$ makes both
small, so the method gives nothing, and the hypothesis $R^{-2/p}\sigma\to\infty$ is what closes the gap (Theorem 6.4, with
$\tau=1$). This is not a proof that the $\liminf$ version fails for $L^{p,\infty}$. Heuristic evidence that it does
[not proved]: for $h_0(x)=|x|^{-2/p}\chi(x)$ ($\chi$ smooth cut-off, $\chi=1$ near $0$), $h_0\in L^{p,\infty}\setminus L^p$,
$|\hat h_0(\lambda)|\asymp|\lambda|^{2/p-2}$ at infinity, so BB4 gives $\sigma(R,h_0)^2\asymp R^{4/p}$ (both terms of
NS IMRN (1.1) are $\asymp R^{4/p}$); thus $\liminf R^{-2/p}\sigma\in(0,\infty)$, while the zero nearest to the origin
contributes $R^{2/p}|a_0|^{-2/p}$, of the order of $\sigma$, with a power tail of index $p$ — the mechanism of the abnormal
examples of NS IMRN §§1.6, 5.1. Also, Claim 4.4-type bounds ($\|h_T\|_\infty^k|\mathrm{spt}|$) or the weaker
$\|\varphi\|_\infty^{k-2}\|\varphi\|_2^2$ bound would give, for $\varphi_R=h_T(\cdot/R)$ with $T=R^{2/p}$, only
$\|\varphi_R\|_\infty^{k-2}\|\varphi_R\|_2^2/\sigma^k\lesssim R^{2-4/p}\to\infty$ (and no other admissible choice of
$T(R)$ helps for a general $h\in L^p$, since the tail condition forces $T(R)\ge\delta(R)R^{2/p}$ with $\delta(R)\to0$
arbitrarily slowly): the $\|\cdot\|_k^k$ form of (M) is essential for this proof.

**Remark 6.7 (role of hyperuniformity in (Lp-a)).** The proofs use only *upper* bounds of Poisson type: the variance bound
$\sigma(R,\psi)^2\lesssim R^2\|\psi\|_2^2$ and the cumulant bound (M), neither of which sees hyperuniformity. Hyperuniformity
(the multiplier $M(\lambda)\simeq|\lambda|^4$ near $0$ in BB4) is the reason a *lower* bound on $\sigma(R,h)$ must be
assumed at all: by BB4, $\sigma(R,h)^2\simeq R^{-2}\int_{|\lambda|\le R}|\hat h|^2|\lambda|^4+R^2\int_{|\lambda|\ge R}|\hat
h|^2$, which is $O(R^{-2})$ for $h\in W^{2,2}$ and $\asymp R$ for indicators of nice domains; so the hypothesis
$\sigma\gtrsim R^{2/p}$ forces enough high-frequency mass (for $2<p<4$, more than an indicator of a smooth domain has).
For a non-hyperuniform process (e.g. Poisson, $\sigma^2\asymp R^2\|h\|_2^2$) the same truncation proves normality of every
compactly supported $h\in L^p$, $p>2$, with no variance hypothesis. In the proof, the lossy upper bound for the cut-off
part is harmless because it is compared only with $\sigma(R,h)\ge c_*R^{2/p}$, never with $\sigma(R,h^T)$ itself.

### 6.4 Phase 1 status

* (M): **[proved]** (Theorem 5.4), modulo BB1, BB2.
* (Lp-a): **[proved]** (Theorem 6.3), modulo (M) with $g=0$ and BB3.
* (Lp-b): **[proved]** (Theorem 6.4), modulo (M) with $g=0$ and BB3.
* Numerical spot checks (evidence only, script in `/tmp/br3_checks.py`, not saved in the repo): Lemma 2.2(c) on random
  Hermitian pairs (max ratio 0.30 ≤ 1); Lemma 3.2(c),(d),(e) for random configurations (all ratios on the correct side of
  1; (e) is nearly sharp, min ratio 1.004); Lemma 2.1 on random discrete kernels (max ratio 0.47 ≤ 1).

*End of Phase 1 (saved before any file of the target or of the paper was opened).*

---

# PHASE 2 — comparison with the constructor and the paper

**Opened in Phase 2 (only after Phase 1 was saved):** `targets/gef-normality/constructor_A.md` §0 (notation, cited results),
§1 (Lemma M: M1–M6 and §1.8), §3 (Part L: Theorem L, Theorem wL, Proposition S), §6 (ledger);
`paper/gef-normality/main.tex` §1 (statements `thm:Lp`, `thm:mixed` and surrounding text), §2 (the preliminaries invoked in
§§3, 5: (F1)–(F4), (V1)–(V4), (D), (AW), (H), (G), `lem:nondeg`, `lem:simple`, `lem:fock`), §3 (all), §5 (all); the compiled
`main.pdf` only to read off theorem numbers. To check one attribution I re-opened NS CMP Claim 4.4 and its proof
(`data/src/P063/main.tex`, l. 1290–1316). Nothing else in `targets/gef-normality/` (other reconstructions, audits, notes,
code) was opened.

*Protocol note.* After Phase 1 was first saved, and before any file listed above was opened, two wording corrections were
made in Phase 1: in Prop. 4.1(iv) a garbled parenthesis was replaced by "the $i$-th factor equals $-M$ near $w_i=0$", and a
qualifier about the choice of $T(R)$ was added to Remark 6.6. Phase 1 was not edited after Phase 2 began.

*Numbering.* In the compiled paper, `thm:mixed` is **Theorem 1.6** and `thm:Lp` is **Theorem 1.4** (Theorem 1.3 is the
Lipschitz theorem, Theorem 1.5 the Besov theorem). The statements called "Theorem 1.5 'mixed'" and "Theorem 1.3 'Lp'" in the
task are these two, identified by label and content. The lemmas of §3 are: 3.1 `lem:major`, 3.2 `lem:KR`,
3.3 `lem:decouple`, 3.4 `lem:ursell`, 3.5 `lem:cumexp`, 3.6 `lem:integrated`; Lemma 2.4 is `lem:fock`. Line numbers
below refer to `main.tex`.

## P2.1 Statements

* Theorem 1.6 (l. 139–145) is (M) verbatim: $k\ge2$, real bounded Borel $g,\varphi$ with compact support,
  $|\kappa_k(A_g+N_\varphi)|\le C_k(\|g\|_k^k+\|\varphi\|_k^k)$, $C_k$ independent of the supports. Constructor's Lemma M
  (summary table) is the same.
* Theorem 1.4(a),(b) (l. 112–119) are (Lp-a), (Lp-b) verbatim (with $h$ real and compactly supported in both). Theorem
  1.4(c) adds the sharpness example $h_s=|x|^{-s}\psi$.

## P2.2 Correspondence of the proofs of (M)

| step | Phase 1 | constructor_A | paper | comparison |
|---|---|---|---|---|
| mixed correlation function | $\rho(X;Z)$, §3.1 | $\mu(Y)$, §1.1 | $\mu(Y)$, §3.1 | identical (Gaussian integral at zero-point coordinates $0$, weights $\prod u_{x_i}\prod|w'_l|^2$) |
| majorant | $\Lambda$ | $\mathcal N$ | $\mathcal N$ | identical; (O1) = supermultiplicativity (eq:supermult) |
| $|\mu|\le C\mathcal N$ | Props. 3.3 (local; Vandermonde cancellation) + 3.5 (globalized with BB1) | M3 | Lemma 3.1 | different routes, both correct; see (b) |
| weighted Kac–Rice | Prop. 4.1 | M1 | Lemma 3.2 | same truncation scheme, different domain; see (c) |
| decoupling | Lemma 3.4 + Prop. 3.6 | M4 | Lemma 3.3 | same covariance sandwich from BB1, different density comparison; see (d) |
| Ursell decay | Prop. 5.1 (induction on $n$) | M5 | Lemma 3.4 | telescoping instead of induction; see (e) |
| cumulant expansion | Prop. 5.3 | M2 | Lemma 3.5 | identical bijection $(\gamma,\pi)\leftrightarrow(\sigma,(\gamma_D)_D)$ and uniqueness argument |
| $L^k$ step | Lemma 2.1 + Cor. 5.2 | M6 | Lemma 3.6 | equivalent Hölder arguments; see (f) |
| conclusion | Thm. 5.4 | §1.8 | §3.7 | identical exponents $q=k$ (field labels), $k/|\beta|$ (zero blocks), then Young |

Line-by-line checks (each item was verified by hand; "OK" means no discrepancy affecting validity).

**(a) Definitions (l. 302–331).** $\mu(Y)=\int\Psi_Yp_Y(v,0)$ is my $\rho(W)$ up to the order of coordinates; $\nu$ uses the
weights $1+|\ell_i|$. Continuity of $\mu,\nu$ on $\mathcal O_{j,m}$ (l. 317; locally uniform Gaussian bound on $p_Y(\cdot,0)$
and dominated convergence) is correct and gives the measurability needed later. Local integrability of $\mathcal N$
(l. 331): for fixed $x$ a term may contain several factors in the same $z_l$, which is why $\log^-\in L^q_{\rm loc}$ for all
$q$ is invoked — correct. OK.

**(b) Lemma 3.1 (l. 335–359) = M3 vs Props. 3.3, 3.5.** The paper's bound is global in one step: Hölder with exponents
$2,2j,\dots,2j$; (H) gives $(\mathbb E_cP^2)^{1/2}\le9^m\mathbb E_cP$ for the degree-$2m$ polynomial $P=\prod|F'(z_l)|^2$
of the (nondegenerate, centred) conditional Gaussian vector; $p_W(0)\mathbb E_cP=\rho_m\le C_m$ by NS CMP Theorem 1.3 (via
(F4), l. 230); and Lemma 2.4 gives $\mathrm{Var}(F^*(x_i)\mid W)\ge(4^mm!)^{-1}\prod_l\min(1,|x_i-z_l|^2)$. I checked Lemma 2.4:
the antilinear isometry to the Fock space, the identification of the conditional variance with
$\sup\{|f(0)|^2:\|f\|_{\mathcal F}\le1,\ f(w_l)=0\}$, the test polynomial ($|p(0)|=\prod\min(1,|w_l|)$,
$\|p\|_{\mathcal F}\le\sum|c_k|\sqrt{k!}\le2^m\sqrt{m!}$), and the reduction to $x_i=0$ by the projective shift (each
$G(z_l-x_i)$ is a non-zero multiple of $F(z_l)$, so the conditioning $\sigma$-field is the same). Then
$\log(1/\tilde s_i)\le\frac12\log(4^mm!)+\sum_l\log^-|x_i-z_l|$ and $\tilde s_i\le1$ give exactly the factor $\mathcal N$,
as in my Prop. 3.3 (there through the explicit factor $\prod_l|x_i-z_l|$ of $F^Z=PG$). OK. *Difference in inputs:* the paper
uses NS CMP Theorem 1.3 and hypercontractivity; Phase 1 avoided both (Lemma 3.2(e) Vandermonde cancellation, local bound,
then globalization by BB1), so (M) also holds with the smaller input set {NS CMP Claim 3.3, Azaïs–Wschebor Theorem 6.4}. Both
extra inputs are published results whose hypotheses fit (distinct points; polynomial in a finite-dimensional centred
Gaussian vector). Not a gap.

**(c) Lemma 3.2 (l. 363–400) = M1 vs Prop. 4.1.** The paper applies (AW) on $U_m=\{t_l\text{ distinct}\}$, which contains
tuples with $t_l=x_i$; this is legitimate because the weights $G_{T,i}=\max(-T,\min(T,\ell_i))$ are bounded and continuous
(value $-T$ at $0$), so no nondegeneracy of $F(x_i)$ given $Z(t)$ is needed in (AW), and the rewriting of the conditional
expectation through the joint density $p_{(x;t)}(v,0)$ is used only for $(x;t)\in\mathcal O_{j,m}$, i.e. for a.e. $t$. The
hypotheses of (AW) are checked as in my Prop. 4.1(ii) (real Jacobian $\prod|F'(t_l)|^2$; (iv) from simple zeros). $T\to\infty$:
left side dominated by $\|\Phi\|_\infty n_F(K)^m\prod|\bar U(x_i)|$ (moments from (F4)); right side, pointwise convergence off
$\{v_i=0\}$ (Lebesgue-null) and domination by $\widetilde\Psi p$, then by $\nu\le K_{j,m}\mathcal N$ in $t$. Extension from
$C_c$ to Borel sets via signed measures agreeing on $C_c(V)$, $\bar V\subset U_m$ — correct. Phase 1 instead excluded the
$x_i$ from the domain and extended through positive weights and a $\pi$–$\lambda$ argument. Equivalent. OK.

**(d) Lemma 3.3 (l. 408–447) = M4 vs Lemma 3.4, Prop. 3.6.** Sandwich $(1-r)\Gamma_0\le\Gamma\le(1+r)\Gamma_0$ from (D)
in the product form (eq:D) (obtained by optimizing $tL^I$, $t^{-1}L^J$; checked); $r\le\frac14<2C^*_n$ forces
$d>\Delta^*_n$, so (D) is applicable — OK. Density comparison $|p_\Gamma-p_{\Gamma_0}|\le D_Nr\,p_{2\Gamma_0}$: I checked
$|\det A^{-1}-1|\le Nr(1-r)^{-N-1}$, $w^*A^{-1}w\ge\frac45|w|^2$, $|e^{-a}-e^{-b}|\le|a-b|e^{-\min(a,b)}$,
$\sup_{s\ge0}se^{-3s/10}=10/(3e)$, hence the constant $\frac43\cdot\frac{10}{3e}=\frac{40}{9e}\le2$, and the factor $2^N$ from
the normalization of $p_{2\Gamma_0}$; $D_N$ is increasing. Doubling: $v=\sqrt2v'$ produces
$2^{-N_\star}\cdot2^{j_\star+m_\star}\cdot2^{m_\star}=1$ and $|\ell(\sqrt2v)|\le1+|\ell(v)|$, so each factor is $\le\nu(Y_\star)$.
Phase 1 obtained the same estimate with the weights $(1+q)e^{\theta q}$ (Lemma 2.2(c), Prop. 3.5). OK.

**(e) Lemma 3.4 (l. 449–468) = M5 vs Prop. 5.1.** I checked: the graph argument; that the decoupled functional
$\tilde\mu(Y_B)=\mu(Y_{B\cap I})\mu(Y_{B\cap J})$ has Ursell function $w$ ($=\mu^T$ on blocks inside $I$ or inside $J$, $0$
otherwise), hence $\tilde\mu^T(Y)=0$; the telescoping (exactly one factor $\mu(Y_{B_0})-\tilde\mu(Y_{B_0})$ per term, nonzero
only if $B_0$ meets $I$ and $J$, at separation $d'\ge d\ge D/(n-1)$); $r^*_{|B_0|}(d')\le r^*_n(d)$ (since $C^*,\Delta^*$ are
monotone in $n$) and $D_{2|B_0|}\le D_{2n}$; all majorants are over the blocks of one partition of $Y$; the case
$r^*_n(d)>\frac14$; and $(a-b)_+^2\ge\frac12a^2-b^2$. This route needs no induction; Phase 1 used induction on $n$. Both give
$|\mu^T|\le K'_n\mathcal Ne^{-c_n\mathrm{diam}^2}$. OK.

**(f) Lemma 3.6 (l. 494–507) = M6 vs Lemma 2.1, Cor. 5.2.** The paper bounds $|\mu^T|$ by a translation-invariant majorant
$K'_n\Theta(y_2-y_1,\dots)$ and applies Hölder in the base point; $\Theta\in L^1(\mathbb C^{n-1})$ by
$\mathrm{diam}^2\ge\frac1{n-1}\sum|t_k|^2$, expansion of $\mathcal N$, integration of each logarithmic factor in its own
potential variable ($\int\log^-=\pi/2$), and at most one remaining factor $\log^-|t_k|$ against a Gaussian. Correct;
exponents in $[1,\infty]$ allowed; $B_1=1/\pi$ correct. Phase 1 used the kernel version (sup over the fixed label of the
integral, plus Young's inequality $\prod a_s\le\sum a_s^{q_s}/q_s$). Equivalent. OK.

**(g) Lemma 3.5 (l. 473–490) = M2 and §3.7 (l. 509–518) = §1.8.** Same as my Prop. 5.3 and Thm. 5.4 (moments by grouping
equal zeros, Fubini over disjoint variables, the bijection, uniqueness of cumulants; exponents $k$ and $k/|B|$,
$\|\varphi^{|B|}\|_{k/|B|}=\|\varphi\|_k^{|B|}$, Young). $C_k$ depends only on $k$. OK.

## P2.3 (Lp-a), (Lp-b): paper §5 (l. 601–669), constructor §3

* **(Lp-a)** (l. 604–621; constructor Thm. L) coincides with my Thm. 6.3: $h\in L^1\cap L^2$; $T=R^{2/p}$;
  $\|h^>\|_2^2\le T^{2-p}\varepsilon(T)$ and (V1) give $\mathrm{Var}\,n(R,h^>)\le C_MR^{4/p}\varepsilon(R^{2/p})=o(\sigma^2)$;
  Theorem 1.6 with $g=0$ gives $|\kappa_k(X_R)|\le C_kR^2\|h^{\le}\|_k^k$; for $k>p$ the paper splits at $\delta T$
  ($\|h^\le\|_k^k\le(\delta T)^{k-p}\|h\|_p^p+T^{k-p}\varepsilon(\delta T)$ — checked), Phase 1 at a fixed height $M$ (both
  valid); $R^2T^{k-p}=R^{2k/p}$; then (J) with $m=\lfloor p\rfloor+1\ge3$ and Slutsky. Finite moments of $X_R$ from (F4). OK.
* **(Lp-b)** (l. 623–637; constructor Thm. wL) coincides with my Thm. 6.4: layer-cake bounds
  $\|h^>\|_2^2\le\frac p{p-2}wT^{2-p}$ and $\|h^\le\|_k^k\le\frac k{k-p}wT^{k-p}$ (checked), $T=R^{2/p}$, normalized cumulants
  $\le C_k\frac k{k-p}w(R^{2/p}/\sigma)^k\to0$. OK.
* *Differences of inputs.* The variance of the unbounded cut-off part is bounded via (V1) (NS IMRN Theorem 1.1, which covers
  real $h\in L^1\cap L^2$); Phase 1 derived the same bound from (M) with $k=2$ and truncation (Lemma 6.1). Consistent.
* **Theorem 1.4(c)** (l. 639–669; constructor Prop. S), checked: $n(R,h_s)=R^sn(1,G_R)$; $m_R\in C^\infty_c$ vanishes on
  $D(0,\frac12)$; $|\Delta m_R|\le C_\psi|x|^{-s-2}$ with $C_\psi=s^2+4s\varrho\|\nabla\psi\|_\infty+2\varrho^2\|\Delta\psi\|_\infty$
  (each of the three terms checked); Cauchy in $L^2(\mathbb P)$ by (V2); $Y_\infty\in\bigcap_{q<\infty}L^q$ by (EK), Minkowski
  and Fatou; $\bar n(1,G_1)\notin L^{2/s}$ from $(\sum G_1(a))^q\ge\sum G_1(a)^q$ and the first-moment formula; hence
  $X_\infty\notin L^{2/s}$, $X_\infty$ is not Gaussian, and $c_s\in(0,\infty)$. This proves what my Remark 6.6 offered only as a
  heuristic: in (Lp-b), "$\to\infty$" cannot be weakened to "$\liminf>0$". The remark at l. 121 (the exponent $2/p$ in (a)
  cannot be lowered, via $h_s\in L^p$ for $s<2/p$) is also correct.
* Hyperuniformity is not used in either proof, in agreement with my Remark 6.7 (only Poisson-type upper bounds are used;
  hyperuniformity is the reason a lower bound on $\sigma$ must be assumed). The paper's remark on hyperuniformity (l. 146)
  concerns Theorem 1.1 only. No discrepancy.

## P2.4 Discrepancies and gaps found

1. **Attribution of the Hölder step (wording; must be fixed, no mathematical consequence).** l. 154: "the Hölder argument
   of \cite[Claim~4.4]{NS12} gives the bound in terms of $L^k$ norms". NS CMP Claim 4.4 states
   $|s_k(h)|\le C_k\|h\|_\infty^kA(\mathrm{spt}\,h)$, and its proof replaces $|h|^{p_j}$ by $\|h\|_\infty^{p_j}\mathbf 1_G$; it
   contains no Hölder inequality (`data/src/P063/main.tex`, l. 1290–1316). The $L^k$-norm form (Lemma 3.6 plus the choice of
   exponents in §3.7) is a short but genuine refinement, and it is essential: with the Claim 4.4 form, or even with
   $\|\varphi\|_\infty^{k-2}\|\varphi\|_2^2$, the normalized cumulants in (Lp-a) are only bounded by $\lesssim R^{2-4/p}$
   (Phase 1, Remark 6.6). Suggested wording: "a Hölder refinement of the argument of \cite[Claim~4.4]{NS12} (which gives
   $C_k\|h\|_\infty^kA(\mathrm{spt}\,h)$) gives the bound in terms of $L^k$ norms". The sentence at l. 156 ("for $g=0$ … a minor
   variant of Claims 4.1–4.4") is acceptable once this is said. The constructor's heading of M6 ("cf. P063 Claim 4.4") is
   fine.
2. **Janson for a continuous parameter (optional).** (MM) and (J) (l. 184–189) are stated for $X_R$, $R\to\infty$, while
   Janson's theorem concerns sequences. The passage is immediate (apply it along an arbitrary sequence $R_\nu\to\infty$, as
   in Phase 1 Lemma 6.2), but one sentence would make it explicit.
3. **Extra inputs (not a gap).** Lemma 3.1 uses NS CMP Theorem 1.3 and hypercontractivity (see P2.2(b)); both are correctly
   cited and applicable, and Phase 1 shows they can be dispensed with.

No mathematical gap was found in §3 or §5 of the paper, or in the corresponding constructor sections, relative to (M),
(Lp-a), (Lp-b).

## P2.5 Verdicts (level 1)

| claim | verdict | basis |
|---|---|---|
| (M) = Theorem 1.6 (`thm:mixed`) | **VALID** | independent proof (Phase 1, Thm. 5.4); paper §3 checked line by line; different but correct routes for the log majorant, the density comparison and the Ursell decay |
| (Lp-a) = Theorem 1.4(a) | **VALID** | Phase 1 Thm. 6.3 = paper §5 proof of (a), same truncation height $R^{2/p}$ |
| (Lp-b) = Theorem 1.4(b) | **VALID** | Phase 1 Thm. 6.4 = paper §5 proof of (b); sharpness 1.4(c) also checked |

Fix required: item 1 of P2.4 (attribution wording at l. 154, consequently l. 156). Optional: item 2.

*End of Phase 2.*

# Constructor A — continuous-factorization (P131-Q2), mechanism: chaos expansion + shear invariance + heat-kernel
# (replica) estimates

## 0. Results (tags; all [proved] items are pending hostile audit and blind reconstruction)
Model (W) of NOTE.md §2.1: white-in-time Gaussian noise mollified in space by $\phi\ge0$, bounded, supported in
$\bar B(0,\rho/2)$; $R=\phi*\check\phi$; $d\ge3$. Standing assumption (A) (§1.3) holds in the whole open L² region
$\beta^2<\beta^2_{L^2}$ (Lemma 3 + Lemma 4) and, with explicit constants $M=1$, $\varrho=\beta^2K$, in the
Khasminskii region $\beta^2K<1$.

- **Theorem 1 (tilted factorization, every endpoint)** [proved]. Under (A), for $t-s\ge t_0:=4^{(d+2)/(d-2)}$, all
  $x,y\in\R^d$, $v:=(y-x)/(t-s)$:
  $\big\langle\big|Z_{x,s}^{y,t}/p_{t-s}(y-x)-Z_{x,s}^{\infty,(v)}Z_{-\infty}^{y,t,(v)}\big|\big\rangle\le
  C_F\,(t-s)^{-(d-2)/(d+2)}$.
- **Theorem 2 (HKLN form, all σ<1, full sub-ballistic range)** [proved]. Under (A), for $t-s\ge t_0$ and
  $|y-x|\le t-s$: $\langle|\delta_{x,s}^{y,t}|\rangle\le C_F(t-s)^{-(d-2)/(d+2)}+2\mathfrak m^{1/2}C_D
  \big(|y-x|/(t-s)\big)^{(d-2)/(2(d-1))}$. Hence for every $\sigma<1$:
  $\sup_{|x-y|\le(t-s)^\sigma}\langle|\delta^{y,t}_{x,s}|\rangle\le C(t-s)^{-\theta(\sigma)}$,
  $\theta(\sigma)=\min\{\frac{d-2}{d+2},\frac{(1-\sigma)(d-2)}{2(d-1)}\}$ (d=3: $\min\{1/5,(1-\sigma)/4\}$), and
  $\lim_{\varepsilon\to0}\limsup_{t-s\to\infty}\sup_{|x-y|\le\varepsilon(t-s)}\langle|\delta|\rangle=0$ (HKLN remark 1).
- Prop. 6 (zero-displacement factorization with rate, plus an L² statement for the truncated product) [proved].
- Prop. 7 (continuity of the limiting partition function in the drift) [proved].
- Prop. 8 (sharpness: along every ballistic ray $y-x=v(t-s)$, $v\ne0$, $\langle|\delta|\rangle\to c_\infty(v)>0$, so
  the untilted form holds exactly in the sub-ballistic range) [proved].
- Lemma 2 (shear identities) [proved; the shear invariance itself is known/standard].
- Lemma 4 (finite exponential moment at 0 ⇒ uniform in the starting point) [proved].
- §6: model (C) (time-correlated fields), weak disorder beyond L², Poissonian model: [open]/[conditional]; the smallest
  missing lemma for model (C) is stated in §6.3.
- §7: numerical sanity checks of the algebraic identities and of the drift-continuity scaling [numerical].

All constants depend only on $(d,\rho,R(0),\|R\|_1,\beta,M,\varrho)$; they are listed in §8.

## 1. Setting and preliminaries

### 1.1 Noise, multiple integrals
$H=L^2(\R\times\R^d)$, points $(r,w)$ (time, space). $W$ is an isonormal Gaussian process on $H$ under $Q$
(expectation $\langle\cdot\rangle$). For $n\ge1$ write $\Delta_n(a,b)=\{a<r_1<\dots<r_n<b\}$. For $f\in
L^2((\R\times\R^d)^n)$ supported in $\{r_1<\dots<r_n\}$ let $I_n(f)$ be the multiple Wiener–Itô integral of the
symmetrization $\tilde f$ (equivalently the iterated Itô integral). Then $\langle I_n(f)I_m(g)\rangle=\mathbf
1_{n=m}\,n!\langle\tilde f,\tilde g\rangle=\mathbf 1_{n=m}\langle f,g\rangle_{L^2}$ (for simplex-supported $f,g$ the
permuted copies have disjoint supports, so $n!\langle\tilde f,\tilde g\rangle=\langle f,g\rangle$). $I_0(c)=c$.

**Product rule for disjoint time windows** (standard). If $g$ is supported in $((a,b)\times\R^d)^k$ and $h$ in
$((a',b')\times\R^d)^m$ with $b\le a'$, then $I_k(g)I_m(h)=I_{k+m}(g\otimes h)$, $(g\otimes
h)(r,w)=g(r_{\le k},w_{\le k})h(r_{>k},w_{>k})$. (Product formula for multiple integrals: all contractions
$g\otimes_\ell h$, $\ell\ge1$, integrate a product of functions with disjoint time supports, hence vanish.)
Consequently, if $F=\sum_k I_k(g_k)$, $G=\sum_m I_m(h_m)$ in $L^2$ with such supports, then $F,G$ are independent and
$FG=\sum_n I_n(\sum_{k+m=n}g_k\otimes h_m)$ in $L^2$ (orthogonality and $\|FG\|_2=\|F\|_2\|G\|_2$).

### 1.2 Partition functions (chaos definitions)
$p_r(z)=(2\pi r)^{-d/2}e^{-|z|^2/(2r)}$, $p^{(a)}_r(z)=p_r(z-ra)$ ($a\in\R^d$; $p^{(0)}=p$). For
$z=(z_1,\dots,z_n)$ put $\Phi(z;w)=\prod_{j=1}^n\phi(z_j-w_j)$. Basic identity (Fubini):
$$\textstyle\int\Phi(z;w)\Phi(z';w)\,dw=\prod_{j=1}^nR(z_j-z'_j).\qquad(1.1)$$
- Point-to-point ($s<t$): $f_n^{x,s;y,t}(r,w)=\mathbf 1_{\Delta_n(s,t)}(r)\int\pi^{x,s;y,t}_r(z)\Phi(z;w)dz$,
  $\pi_r^{x,s;y,t}(z)=\prod_{j=1}^{n+1}p_{r_j-r_{j-1}}(z_j-z_{j-1})/p_{t-s}(y-x)$ ($z_0=x,z_{n+1}=y,r_0=s,r_{n+1}=t$),
  the density of the Brownian bridge $(x,s)\to(y,t)$ at times $r_1<\dots<r_n$.
  $Z^{y,t}_{x,s}:=p_{t-s}(y-x)\sum_{n\ge0}\beta^nI_n(f_n^{x,s;y,t})$ ($f_0=1$).
- Forward point-to-line with drift $a$, $T\in(s,\infty]$: $g_n^{x,s;T,(a)}(r,w)=\mathbf 1_{\Delta_n(s,T)}(r)\int
  \prod_{j=1}^np^{(a)}_{r_j-r_{j-1}}(z_j-z_{j-1})\Phi(z;w)dz$ ($z_0=x,r_0=s$); $Z^{T,(a)}_{x,s}:=\sum_n\beta^n
  I_n(g_n^{x,s;T,(a)})$; $Z^{\infty,(a)}_{x,s}$ for $T=\infty$; drop $(a)$ when $a=0$.
- Backward with drift $a$, $S\in[-\infty,t)$: $h_n^{S;y,t,(a)}(r,w)=\mathbf 1_{\Delta_n(S,t)}(r)\int\prod_{j=1}^n
  p^{(a)}_{r_{j+1}-r_j}(z_{j+1}-z_j)\Phi(z;w)dz$ ($z_{n+1}=y,r_{n+1}=t$); $Z^{y,t,(a)}_S:=\sum_n\beta^nI_n(h_n)$.
Convergence of the series in $L^2(Q)$ follows from Lemma 1 and (A) below (for the point-to-point function at finite
$t$ it holds for every β, since its chaos norms are $\le(tR(0))^n/n!$ by Lemma 1(ii)).
*Remark (Feynman–Kac).* For a fixed path $B$, the Wick exponential $\exp(\beta W(\eta_B)-\frac{\beta^2}2
\|\eta_B\|^2)$, $\eta_B(r,w)=\mathbf 1_{(s,t)}(r)\phi(B_r-w)$, $\|\eta_B\|^2=(t-s)R(0)$, has chaos kernels
$\beta^n\eta_B^{\otimes n}\mathbf 1_{\Delta_n}$; averaging over the bridge (resp. drifted BM) gives the kernels above.
So these are the usual normalized Brownian-polymer partition functions (MSZ, CCM); this remark is not used below.
$\langle Z^{y,t}_{x,s}\rangle=p_{t-s}(y-x)$, $\langle Z^{T,(a)}_{x,s}\rangle=1$; $\delta^{y,t}_{x,s}$ is defined by
$Z^{y,t}_{x,s}=p_{t-s}(y-x)(Z^\infty_{x,s}Z^{y,t}_{-\infty}+\delta^{y,t}_{x,s})$.

### 1.3 Replica process, the constants $a_k$, assumption (A)
$X$ = Brownian motion with covariance $2I$ (transition density $p_{2r}$), $P_x$ its law from $x$;
$I(J)=\int_JR(X_r)dr$. Since $R\ge0$: $E_x\int_{\Delta_k(0,\infty)}\prod_jR(X_{r_j})dr=E_x[I(0,\infty)^k/k!]$. Put
$$a_k:=\sup_xE_x\big[I(0,\infty)^k/k!\big]\ (a_0=1),\qquad K:=a_1=\sup_x\textstyle\int g(x-z)R(z)dz,\quad
g(z)=\int_0^\infty p_{2r}(z)dr=\frac{\Gamma(d/2-1)}{4\pi^{d/2}}|z|^{2-d}.$$
**(A)** There are $M\ge1$, $\varrho\in(0,1)$ with $\beta^{2k}a_k\le M\varrho^k$ for all $k\ge0$. Put
$\mathfrak m:=M/(1-\varrho)$.

**Lemma 1 (second moments = replica functionals)** [proved]. For $a,b\in\R^d$, $T\le\infty$, $n\ge1$:
(i) $\langle g_n^{0,0;T,(a)},g_n^{0,0;T,(b)}\rangle=E_0\int_{\Delta_n(0,T)}\prod_jR(X_{r_j}+r_j(a-b))\,dr$; in particular
$\|g_n^{0,0;T,(a)}\|^2=E_0\int_{\Delta_n(0,T)}\prod R(X_{r_j})dr\le a_n$; the backward kernels satisfy the same with
$X_{r}-r(a-b)$ in backward time $r\mapsto t-r$.
(ii) For measurable $G\subset\Delta_n(0,t)$ and every $y$:
$\|f_n^{0,0;y,t}\mathbf 1_G\|^2=(4\pi t)^{d/2}\int_Gdr\int dv\prod_{j=1}^{n+1}p_{2(r_j-r_{j-1})}(v_j-v_{j-1})
\prod_{j=1}^nR(v_j)$ with $v_0=v_{n+1}=0$ — independent of $y$.
Hence $\langle(Z^{T,(a)}_{0,0})^2\rangle=E_0e^{\beta^2I(0,T)}$ for every $a$ (all these second moments are $\le\mathfrak m$
under (A)), and $\langle Z^{T,(a)}_{0,0}Z^{T}_{0,0}\rangle=E_0\exp(\beta^2\int_0^TR(X_r+ra)dr)$.

*Proof.* (i) By (1.1) and Tonelli, $\langle g^{(a)},g^{(b)}\rangle=\int dr\int\!\!\int dz\,dz'\prod
p^{(a)}(\Delta z)p^{(b)}(\Delta z')\prod R(z_j-z'_j)=E\otimes E'\int\prod R(B_{r_j}+r_ja-B'_{r_j}-r_jb)dr$ with
$B,B'$ independent standard BMs from 0, and $B-B'\overset d=X$. For the backward kernels the positions are those of a
BM run backward from $y$ with drift $-a$ (resp. $-b$). (ii) By (1.1), $\|f_n\mathbf 1_G\|^2=\int_Gdr\int\!\!\int
dz\,dz'\prod_{j=1}^{n+1}p_{\Delta r_j}(\Delta z_j)p_{\Delta r_j}(\Delta z'_j)\prod_{j\le n}R(z_j-z'_j)/p_t(y)^2$.
Use $p_r(e)p_r(e')=p_{r/2}(\frac{e+e'}2)\,p_{2r}(e-e')$ (compare exponents: $|e|^2+|e'|^2=2|\frac{e+e'}2|^2+
\frac12|e-e'|^2$; prefactors $(2\pi r)^{-d}=(\pi r)^{-d/2}(4\pi r)^{-d/2}$) and the unimodular change of variables
$u_j=(z_j+z'_j)/2$, $v_j=z_j-z'_j$ ($u_0=0,u_{n+1}=y,v_0=v_{n+1}=0$). The $u$-integral is
$\int\prod p_{\Delta r_j/2}(\Delta u_j)du=p_{t/2}(y)$ (Chapman–Kolmogorov), and $p_{t/2}(y)/p_t(y)^2=(\pi t)^{-d/2}
(2\pi t)^d=(4\pi t)^{d/2}$. The last claims follow by summing over $n$ and using
$\sum_n\beta^{2n}\int_{\Delta_n}\prod F(r_j)dr=\exp(\beta^2\int F)$. ∎

**Lemma 3 (when (A) holds)** [proved]. (i) If $\beta^2K<1$, (A) holds with $M=1$, $\varrho=\beta^2K$; moreover
$K\le R(0)\rho^2/(2(d-2))$. (ii) If $\beta^2<\beta^2_{L^2}:=\sup\{\gamma:E_0e^{\gamma I(0,\infty)}<\infty\}$, then
for any $\gamma\in(\beta^2,\beta^2_{L^2})$, (A) holds with $\varrho=\beta^2/\gamma$, $M=M_\gamma:=\sup_xE_x
e^{\gamma I(0,\infty)}<\infty$ (Lemma 4). (iii) Under (A), $\sup_xE_xe^{p\beta^2I(0,\infty)}\le M/(1-p\varrho)$ for
$1\le p<1/\varrho$.
*Proof.* (i) Markov property at $r_1$: $E_x\int_{\Delta_k}\prod R=E_x\int_0^\infty R(X_{r_1})\,E_{X_{r_1}}[\int
_{\Delta_{k-1}}\prod R]\,dr_1\le a_{k-1}K$, so $a_k\le K^k$. $g$ is radially decreasing, so $\sup_x(g*\mathbf
1_{B_\rho})=(g*\mathbf 1_{B_\rho})(0)$ (rearrangement inequality) $=\frac{\Gamma(d/2-1)}{4\pi^{d/2}}\cdot\frac{2
\pi^{d/2}}{\Gamma(d/2)}\cdot\frac{\rho^2}2=\frac{\rho^2}{2(d-2)}$; and $R\le R(0)\mathbf 1_{\bar B_\rho}$.
(ii) $e^{\gamma I}\ge\gamma^kI^k/k!$ gives $a_k\le M_\gamma\gamma^{-k}$. (iii) $E_xe^{p\beta^2I}=\sum_kp^k\beta^{2k}
E_x[I^k/k!]\le M\sum(p\varrho)^k$. ∎

**Lemma 4 (uniform exponential moments)** [proved]. Let $\gamma>0$ with $\Phi(0):=E_0e^{\gamma I(0,\infty)}<\infty$.
Choose $\delta>0$ with $e^{\gamma R(0)\delta}P_0(|X_\delta|>2\rho)\le\frac12$. Then $\sup_xE_xe^{\gamma
I(0,\infty)}\le2e^{\gamma R(0)\delta+3\rho^2/(2\delta)}\Phi(0)$.
*Proof.* For $N>0$ let $\Phi_N(x)=E_xe^{\gamma I(0,N)}\in[1,e^{\gamma R(0)N}]$ and $S_N=\sup_x\Phi_N(x)<\infty$.
(a) If $|x|>\rho$, let $\tau_\rho$ be the hitting time of $\bar B_\rho$; $R(X_r)=0$ for $r<\tau_\rho$, so by the strong
Markov property $\Phi_N(x)=E_x[\mathbf 1_{\tau_\rho<N}\Phi_{N-\tau_\rho}(X_{\tau_\rho})]+P_x(\tau_\rho\ge N)\le
\sup_{|y|\le\rho}\Phi_N(y)$ (as $1\le\Phi_{N'}\le\Phi_N$ for $N'\le N$). Hence $S_N=\sup_{|y|\le\rho}\Phi_N(y)$.
(b) For $|y|\le\rho$: $I(0,N)\le R(0)\delta+I(\delta,N+\delta)$, so by the Markov property at δ,
$\Phi_N(y)\le e^{\gamma R(0)\delta}E_y[\Phi_N(X_\delta)]$. On $\{|z|\le3\rho\}$,
$p_{2\delta}(z-y)=p_{2\delta}(z)e^{(2z\cdot y-|y|^2)/(4\delta)}\le e^{3\rho^2/(2\delta)}p_{2\delta}(z)$, and
$\int p_{2\delta}(z)\Phi_N(z)dz=E_0e^{\gamma I(\delta,N+\delta)}\le\Phi(0)$; on $\{|z|>3\rho\}$ use $\Phi_N\le S_N$
and $P_y(|X_\delta|>3\rho)\le P_0(|X_\delta|>2\rho)$. So $S_N\le e^{\gamma R(0)\delta+3\rho^2/(2\delta)}\Phi(0)+
S_N/2$, i.e. $S_N\le2e^{\gamma R(0)\delta+3\rho^2/(2\delta)}\Phi(0)$; let $N\to\infty$ (monotone convergence). ∎

**Lemma 5 (one long gap)** [proved]. Let $c_1:=2\|R\|_1(4\pi)^{-d/2}/(d-2)$ and, for $k\ge1$, $T>0$,
$L_k(T):=\sup_xE_x\int_{\Delta_k(0,\infty)}\mathbf 1\{r_k\ge T\}\prod_jR(X_{r_j})dr$. Then
$L_k(T)\le c_1k^{d/2}T^{1-d/2}\max_{1\le l\le k}a_{l-1}a_{k-l}$; under (A),
$\beta^{2k}L_k(T)\le\beta^2c_1M^2k^{d/2}\varrho^{k-1}T^{1-d/2}$.
*Proof.* With $r_0=0$, $\{r_k\ge T\}\subset\bigcup_{l=1}^k\{r_l-r_{l-1}\ge T/k\}$. Fix $l$ and integrate from the
inside: the variables $r_{l+1},\dots,r_k$ contribute $\le a_{k-l}$ given $X_{r_l}$ (Markov property); then $r_l$
contributes $\le\sup_y\int_{T/k}^\infty E_yR(X_u)du\le\|R\|_1\int_{T/k}^\infty(4\pi u)^{-d/2}du=c_1(T/k)^{1-d/2}$;
then $r_1,\dots,r_{l-1}$ contribute $\le a_{l-1}$. Sum over $l$. Under (A),
$\beta^{2k}a_{l-1}a_{k-l}=\beta^2(\beta^{2(l-1)}a_{l-1})(\beta^{2(k-l)}a_{k-l})\le\beta^2M^2\varrho^{k-1}$. ∎

**Corollary 5′ (rates for point-to-line functions)** [proved]. Under (A), for every $a$, $(x,s)$, $(y,t)$, $T>0$:
$\langle(Z^{s+T,(a)}_{x,s}-Z^{\infty,(a)}_{x,s})^2\rangle\le C_AT^{1-d/2}$ and
$\langle(Z^{y,t,(a)}_{t-T}-Z^{y,t,(a)}_{-\infty})^2\rangle\le C_AT^{1-d/2}$, $C_A:=\beta^2c_1M^2\sum_{k\ge1}
k^{d/2}\varrho^{k-1}$; all these functions have second moment $\le\mathfrak m$.
*Proof.* The difference has kernels $g_n\mathbf 1\{r_n\ge s+T\}$ (resp. $h_n\mathbf 1\{r_1\le t-T\}$), whose
squared norms are $\le L_n(T)$ by Lemma 1(i) (translation and time reversal). Sum $\beta^{2n}L_n(T)$. ∎

## 2. Shear invariance (Lemma 2)
For $u\in\R^d$ let $S_u(r,w)=(r,w+ru)$ (a measure-preserving bijection of $\R\times\R^d$), $U_uf=f\circ S_u$
(unitary on $H$), $U_u^{\otimes n}f=f\circ S_u^{\times n}$ (coordinatewise; it preserves simplex supports), and
$W^u(f):=W(U_uf)$. $W^u$ is again an isonormal process, so $W^u\overset d=W$, and
$$I_n^{W^u}(f)=I_n^{W}(U_u^{\otimes n}f).\qquad(2.1)$$
(For $f=e^{\otimes n}$, $\|e\|=1$: $I^{W^u}_n(e^{\otimes n})=H_n(W^u(e))=H_n(W(U_ue))=I^W_n((U_ue)^{\otimes n})$,
$H_n$ the Hermite polynomial; extend by polarization, linearity and isometry to symmetric $f$; for simplex-supported
$f$ use $\widetilde{f\circ S_u^{\times n}}=\tilde f\circ S_u^{\times n}$.)

**Lemma 2** [proved]. Let $t>0$, $y\in\R^d$, $v=y/t$. As functionals of the noise:
(a) $Z^{y,t}_{0,0}[W]/p_t(y)=Z^{0,t}_{0,0}[W^{-v}]/p_t(0)$; (b) $Z^{\infty,(v)}_{0,0}[W]=Z^{\infty}_{0,0}[W^{-v}]$;
(c) $Z^{y,t,(v)}_{-\infty}[W]=Z^{0,t}_{-\infty}[W^{-v}]$; the same with $\infty,-\infty$ replaced by finite $T$, $S$.
Hence $\tilde\delta^{y,t}_{0,0}:=Z^{y,t}_{0,0}/p_t(y)-Z^{\infty,(v)}_{0,0}Z^{y,t,(v)}_{-\infty}$ satisfies
$\tilde\delta^{y,t}_{0,0}[W]=\delta^{0,t}_{0,0}[W^{-v}]$, so $\tilde\delta^{y,t}_{0,0}\overset d=\delta^{0,t}_{0,0}$.
*Proof.* (a) Bridge identity: with $z_j=\tilde z_j+r_jv$ ($j=0,\dots,n+1$; $\tilde z_0=\tilde z_{n+1}=0$),
$\prod_{j=1}^{n+1}p_{\Delta r_j}(\Delta z_j)/p_t(y)=\prod_{j=1}^{n+1}p_{\Delta r_j}(\Delta\tilde z_j)/p_t(0)$
(expand $|\Delta\tilde z_j+\Delta r_jv|^2/\Delta r_j=|\Delta\tilde z_j|^2/\Delta r_j+2\Delta\tilde z_j\cdot
v+\Delta r_j|v|^2$ and sum: the cross terms telescope to $2(\tilde z_{n+1}-\tilde z_0)\cdot v=0$, the last terms to
$t|v|^2=|y|^2/t$). Hence $f_n^{0,0;y,t}(r,w)=f_n^{0,0;0,t}(r,w-rv)=U_{-v}^{\otimes n}f_n^{0,0;0,t}(r,w)$ and by
(2.1) $I^W_n(f^{0,0;y,t}_n)=I^{W^{-v}}_n(f^{0,0;0,t}_n)$. (b) $I^{W^{-v}}_n(g_n)=I^W_n(g_n(\cdot,\cdot-rv))$ and
$g_n(r,w-rv)=\int\prod p_{\Delta r_j}(\Delta z_j)\prod\phi(z_j-w_j+r_jv)dz$; substituting $z_j=\tilde z_j-r_jv$
($\tilde z_0=0$) turns $p_{\Delta r_j}(\Delta z_j)$ into $p_{\Delta r_j}(\Delta\tilde z_j-\Delta r_jv)=p^{(v)}
_{\Delta r_j}(\Delta\tilde z_j)$, i.e. into $g^{(v)}_n$. (c) Same substitution for $j=1,\dots,n+1$ with
$\tilde z_{n+1}=0+tv=y$, turning $h^{-\infty;0,t}_n(r,w-rv)$ into $h^{-\infty;y,t,(v)}_n(r,w)$. ∎

By space-time translation invariance of $W$, $(Z^{y,t}_{x,s},Z^{\infty,(a)}_{x,s},Z^{y,t,(a)}_{-\infty})\overset
d=(Z^{y-x,t-s}_{0,0},Z^{\infty,(a)}_{0,0},Z^{y-x,t-s,(a)}_{-\infty})$ jointly.

## 3. Zero-displacement factorization (Prop. 6)
**Proposition 6** [proved]. Assume (A). Let $t\ge4$, $1\le\tau\le t/4$, $A:=Z^{0,t}_{0,0}/p_t(0)$,
$P_\tau:=Z^{\tau}_{0,0}Z^{0,t}_{t-\tau}$. Then
$$\langle(A-P_\tau)^2\rangle\le C_G\tau^{1-d/2}+C_E(\tau/t)^2,$$
$C_G:=2\beta^2c_1M^3\sum_{n\ge1}(n+1)^{d/2+1}n^{d/2}\varrho^{n-1}$, $C_E:=\mathfrak m^2(2c_2^2+64d(d+2)+16\rho^4)$,
$c_2:=d\,2^{d/2+1}$. Consequently, for $t\ge t_0=4^{(d+2)/(d-2)}$ (take $\tau=t^{4/(d+2)}$):
$$\langle|A-Z^\infty_{0,0}Z^{0,t}_{-\infty}|\rangle\le C_F\,t^{-(d-2)/(d+2)},\qquad C_F:=(C_G+C_E)^{1/2}+
2(\mathfrak mC_A)^{1/2}.$$

*Proof.* **Kernels.** $A=\sum\beta^nI_n(f_n)$, $f_n=f_n^{0,0;0,t}$. By §1.1 (windows $(0,\tau)$ and $(t-\tau,t)$ are
disjoint as $\tau<t/2$), $P_\tau=\sum_n\beta^nI_n(F_n)$, $F_n=\sum_{k=0}^ng^\tau_k\otimes h^\tau_{n-k}$,
$g^\tau_k=g_k^{0,0;\tau}$, $h^\tau_m=h_m^{t-\tau;0,t}$. With $r_0=0$, $r_{n+1}=t$ let
$E_k=\{r\in\Delta_n(0,t):r_k<\tau,\ r_{k+1}>t-\tau\}$ ($0\le k\le n$; disjoint) and
$G_n=\Delta_n(0,t)\setminus\bigcup_kE_k=\{\exists j:\tau\le r_j\le t-\tau\}$. $F_n$ vanishes on $G_n$, and on $E_k$
$$f_n=\int\Lambda_k D_k\,\Phi(z;w)dz,\quad F_n=\int\Lambda_k\Phi(z;w)dz,\quad \Lambda_k=\prod_{j=1}^kp_{\Delta
r_j}(\Delta z_j)\prod_{j=k+2}^{n+1}p_{\Delta r_j}(\Delta z_j),\quad D_k=\frac{p_{r_{k+1}-r_k}(z_{k+1}-z_k)}{p_t(0)}$$
($z_0=z_{n+1}=0$). Thus $\langle(A-P_\tau)^2\rangle=\Sigma_1+\Sigma_2$,
$\Sigma_1=\sum_n\beta^{2n}\|f_n\mathbf 1_{G_n}\|^2$, $\Sigma_2=\sum_n\beta^{2n}\sum_k\|(f_n-F_n)\mathbf 1_{E_k}\|^2$.

**Σ₁ (an interaction in the middle window).** By Lemma 1(ii),
$\|f_n\mathbf 1_{G_n}\|^2=(4\pi t)^{d/2}\int_{G_n}dr\int dv\prod_{l=1}^{n+1}p_{2\Delta r_l}(\Delta v_l)\prod_{l=1}^n
R(v_l)$. For $r\in\Delta_n(0,t)$ let $i(r)$ be the smallest index of a longest gap; $\Delta r_{i}\ge t/(n+1)$, so
$(4\pi t)^{d/2}p_{2\Delta r_i}(\Delta v_i)\le(n+1)^{d/2}$. If $r\in G_n$ and $i(r)=i$, the middle point $r_j$ lies
either left of the long gap ($j\le i-1$, so $r_{i-1}\ge\tau$) or right of it ($j\ge i$, so $t-r_i\ge\tau$). After
removing the long-gap factor the $v$-integral factorizes into a left chain (from $v_0=0$ through $v_1..v_{i-1}$) and a
right chain (through $v_i..v_n$ to $v_{n+1}=0$). Relaxing the time domain to a product of two free simplices (the
integrand is $\ge0$) and reading the right chain backward ($\bar r=t-r$, $p$ even), Lemma 1(i)/Lemma 5 give
$$\|f_n\mathbf 1_{G_n}\|^2\le(n+1)^{d/2}\sum_{i=1}^{n+1}\big[L_{i-1}(\tau)a_{n-i+1}+a_{i-1}L_{n-i+1}(\tau)\big]
\quad(L_0:=0).$$
Under (A), for $1\le k\le n$: $\beta^{2n}L_k(\tau)a_{n-k}\le\beta^2c_1M^2k^{d/2}\varrho^{k-1}\tau^{1-d/2}\cdot
M\varrho^{n-k}\le\beta^2c_1M^3n^{d/2}\varrho^{n-1}\tau^{1-d/2}$. Summing over $i$ ($n+1$ terms, two brackets) and $n$:
$\Sigma_1\le C_G\tau^{1-d/2}$.

**Σ₂ (the long-gap factor).** By (1.1), $\|(f_n-F_n)\mathbf 1_{E_k}\|^2=\int_{E_k}dr\int\!\!\int dz\,dz'\,
\Lambda_k\Lambda_k'(D_k-1)(D_k'-1)\prod R(z_j-z'_j)$ (primes: evaluated at $z'$). As $R\ge0$, $|xy|\le
(x^2+y^2)/2$ and the integrand is symmetric under $z\leftrightarrow z'$ ($R$ even), this is
$\le\int_{E_k}\!\int\!\!\int\Lambda_k\Lambda'_k|D_k-1|^2\prod R$. On $E_k$, $\Delta:=r_{k+1}-r_k\in(t-2\tau,t]
\subset[t/2,t]$ and $D_k=(t/\Delta)^{d/2}e^{-|\zeta|^2/(2\Delta)}$, $\zeta=z_{k+1}-z_k$; so $|D_k-1|\le((t/\Delta)
^{d/2}-1)+|\zeta|^2/(2\Delta)$, and with $x=2\tau/t\le\frac12$: $(1-x)^{-d/2}-1\le\frac d2x(1-x)^{-d/2-1}\le
d2^{d/2}x$. Hence $|D_k-1|\le c_2\tau/t+|\zeta|^2/t$ and $|D_k-1|^2\le2c_2^2(\tau/t)^2+16(|z_k|^4+|z_{k+1}|^4)/t^2$.
The weight-free part: $\sum_n\beta^{2n}\sum_k\int_{E_k}\!\int\!\!\int\Lambda\Lambda'\prod R=\sum_{k,m}\beta^{2k+2m}
\|g^\tau_k\|^2\|h^\tau_m\|^2\le\mathfrak m^2$. The weight $|z_k|^4$ involves only the forward chain (times in
$\Delta_k(0,\tau)$). In the variables $u_l=(z_l+z'_l)/2$, $v_l=z_l-z'_l$ the forward chain density is
$\prod_{l\le k}p_{\Delta r_l/2}(\Delta u_l)p_{2\Delta r_l}(\Delta v_l)$; on $\{R(v_k)>0\}$, $|v_k|\le\rho$, so
$|z_k|^4=|u_k+v_k/2|^4\le8|u_k|^4+\rho^4/2$, and $\int\prod p_{\Delta r_l/2}(\Delta u_l)|u_k|^4du=E|N(0,\frac{r_k}2
I_d)|^4=d(d+2)r_k^2/4\le d(d+2)\tau^2/4$. So the forward sum with weight $|z_k|^4$ is $\le(2d(d+2)\tau^2+\rho^4/2)
\sum_k\beta^{2k}\|g^\tau_k\|^2$, and the full sum with this weight is $\le(2d(d+2)\tau^2+\rho^4/2)\mathfrak m^2$; the
same holds for $|z_{k+1}|^4$ (backward chain, $u$-variance $(t-r_{k+1})/2\le\tau/2$; for $k=0$ or $k=n$ the weight
is $0$). Altogether, using $\tau\ge1$,
$\Sigma_2\le\mathfrak m^2t^{-2}[2c_2^2\tau^2+32(2d(d+2)\tau^2+\rho^4/2)]\le C_E(\tau/t)^2$.

**Limits.** $P_\tau-Z^\infty Z^{0,t}_{-\infty}=(Z^\tau-Z^\infty)Z^{0,t}_{t-\tau}+Z^\infty(Z^{0,t}_{t-\tau}-Z^{0,t}
_{-\infty})$; by Cauchy–Schwarz and Cor. 5′, $\langle|P_\tau-Z^\infty Z_{-\infty}|\rangle\le2(\mathfrak mC_A)^{1/2}
\tau^{(2-d)/4}$. With $\tau=t^{4/(d+2)}$: $\tau^{1-d/2}=(\tau/t)^2=t^{-2(d-2)/(d+2)}$; $\tau\le t/4$ iff $t\ge t_0$. ∎

## 4. Drift continuity (Prop. 7)
**Proposition 7** [proved]. Assume (A) and $0<|a|\le1$. Then
$\|Z^{\infty,(a)}_{0,0}-Z^\infty_{0,0}\|_{L^2}\le C_D|a|^{\frac{d-2}{2(d-1)}}$ and
$\|Z^{y,t,(a)}_{-\infty}-Z^{y,t}_{-\infty}\|_{L^2}\le C_D|a|^{\frac{d-2}{2(d-1)}}$, with
$C_D:=2C_A^{1/2}+2^{1/4}\big((2M/(1-\varrho))^{1/p_0}c_{p_0'}\big)^{1/2}$, $p_0=\frac{1+\varrho}{2\varrho}$,
$p_0'=\frac{1+\varrho}{1-\varrho}$, $c_m:=(\mu_{2m}^{1/(2m)}+\frac12)(1+e^{(2m-1)/2})$, $\mu_k=E|N(0,1)|^k$.
*Proof.* Let $T=|a|^{-2/(d-1)}\ge1$. By Cor. 5′, $\|Z^{\infty,(a)}-Z^{T,(a)}\|_2+\|Z^T-Z^\infty\|_2\le
2C_A^{1/2}T^{(2-d)/4}=2C_A^{1/2}|a|^{\frac{d-2}{2(d-1)}}$. By Lemma 1,
$\langle(Z^{T,(a)}-Z^T)^2\rangle=2E_0[F_T]-2E_0[F_T(X+a\cdot)]$, $F_T=\exp(\beta^2I(0,T))$. Cameron–Martin for
$X=\sqrt2\tilde B$: the law of $(X_r+ra)_{r\le T}$ has density $M_T=\exp(\frac12a\cdot X_T-\frac14|a|^2T)$, so
$\langle(Z^{T,(a)}-Z^T)^2\rangle=2E_0[F_T(1-M_T)]\le2\|F_T\|_{p_0}\|1-M_T\|_{p_0'}$. Lemma 3(iii) with
$p_0\varrho=\frac{1+\varrho}2$: $\|F_T\|_{p_0}\le(2M/(1-\varrho))^{1/p_0}$. $M_T=e^{Y-\sigma^2/2}$ with
$Y\sim N(0,\sigma^2)$, $\sigma^2=|a|^2T/2$, $\sigma=2^{-1/2}|a|^{(d-2)/(d-1)}\le1$. From $|e^u-1|\le|u|(1+e^u)$ and
Hölder, $\|M_T-1\|_m\le\|Y-\frac{\sigma^2}2\|_{2m}(1+\|M_T\|_{2m})\le(\sigma\mu_{2m}^{1/(2m)}+\frac{\sigma^2}2)(1+
e^{(2m-1)\sigma^2/2})\le c_m\sigma$. So $\|Z^{T,(a)}-Z^T\|_2\le(2(2M/(1-\varrho))^{1/p_0}c_{p_0'}\sigma)^{1/2}=
2^{1/4}((2M/(1-\varrho))^{1/p_0}c_{p_0'})^{1/2}|a|^{\frac{d-2}{2(d-1)}}$. The backward case is identical after time
reversal (drift $-a$, Lemma 1(i)). ∎

## 5. Main theorems
**Theorem 1** (statement in §0) [proved]. *Proof.* By translation invariance reduce to $(x,s)=(0,0)$; by Lemma 2,
$\tilde\delta^{y,t}_{0,0}\overset d=\delta^{0,t}_{0,0}=A-Z^\infty_{0,0}Z^{0,t}_{-\infty}$; apply Prop. 6. ∎

**Theorem 2** (statement in §0) [proved]. *Proof.* $\delta^{y,t}_{x,s}=\tilde\delta^{y,t}_{x,s}+(Z^{\infty,(v)}
_{x,s}Z^{y,t,(v)}_{-\infty}-Z^\infty_{x,s}Z^{y,t}_{-\infty})$, and the bracket has $L^1$ norm
$\le\|Z^{\infty,(v)}-Z^\infty\|_2\|Z^{(v)}_{-\infty}\|_2+\|Z^\infty\|_2\|Z^{(v)}_{-\infty}-Z_{-\infty}\|_2\le
2\mathfrak m^{1/2}C_D|v|^{(d-2)/(2(d-1))}$ (Prop. 7, Cor. 5′). Add Theorem 1. For $|y-x|\le(t-s)^\sigma$,
$|v|\le(t-s)^{\sigma-1}$. ∎

**Corollary (L² form for truncations)** [proved]. Under (A), $t-s\ge t_0$, $\tau=(t-s)^{4/(d+2)}$, $v=(y-x)/(t-s)$:
$\big\langle\big(Z^{y,t}_{x,s}/p_{t-s}(y-x)-Z^{s+\tau,(v)}_{x,s}Z^{y,t,(v)}_{t-\tau}\big)^2\big\rangle\le(C_G+C_E)
(t-s)^{-2(d-2)/(d+2)}$ (Prop. 6 + Lemma 2 with finite $T,S$); the two factors are independent. This is the
quantitative analogue of Vargas' L² statement (his Thm 2.9), valid for every endpoint.

**Proposition 8 (the tilt is necessary at ballistic scale)** [proved]. Assume (A), fix $v\ne0$ and let
$y-x=v(t-s)$. Then $\lim_{t-s\to\infty}\langle|\delta^{y,t}_{x,s}|\rangle=c_\infty(v):=\langle|\hat A\hat B-\hat A'\hat
B'|\rangle>0$, where $(\hat A,\hat A')\overset d=(Z^{\infty,(v)}_{0,0},Z^\infty_{0,0})$, $(\hat B,\hat B')\overset d=
(Z^{0,0,(v)}_{-\infty},Z^{0,0}_{-\infty})$, and the two pairs are independent. So the untilted (HKLN) form fails
along every ballistic ray; with Theorem 2, the sub-ballistic range of HKLN remark 1 is sharp for it.
*Proof.* Put $A=Z^{\infty,(v)}_{x,s}$, $A'=Z^\infty_{x,s}$, $B=Z^{y,t,(v)}_{-\infty}$, $B'=Z^{y,t}_{-\infty}$; then
$\delta=\tilde\delta+(AB-A'B')$ and $\langle|\tilde\delta|\rangle\to0$ (Theorem 1). Let $\tau=(t-s)/3$ and let
$A_\tau,A'_\tau$ (resp. $B_\tau,B'_\tau$) be the truncations at $s+\tau$ (resp. $t-\tau$). The pairs $(A_\tau,A'_\tau)$
and $(B_\tau,B'_\tau)$ depend on the noise in disjoint time windows, so they are independent (§1.1), and by
translation invariance their joint law depends only on τ. Realize $(\hat A,\hat A',\hat A_\tau,\hat A'_\tau)$ and
$(\hat B,\hat B',\hat B_\tau,\hat B'_\tau)$ from two independent copies of the noise. Then
$\langle|A_\tau B_\tau-A'_\tau B'_\tau|\rangle=\langle|\hat A_\tau\hat B_\tau-\hat A'_\tau\hat B'_\tau|\rangle$, and by
Cor. 5′ and Cauchy–Schwarz each of the two truncations changes the $L^1$ norm by at most
$4(\mathfrak mC_A)^{1/2}\tau^{(2-d)/4}$. Hence $|\langle|\delta|\rangle-c_\infty(v)|\le\langle|\tilde\delta|\rangle+
8(\mathfrak mC_A)^{1/2}\tau^{(2-d)/4}\to0$.
Positivity: if $c_\infty=0$ then $\hat A\hat B=\hat A'\hat B'$ a.s.; by Fubini, for a.e. value $(b,b')$ of
$(\hat B,\hat B')$, $\hat Ab=\hat A'b'$ a.s., and taking means ($\langle\hat A\rangle=\langle\hat A'\rangle=1$) gives
$b=b'$; since $P(\hat B>0)>0$, $\hat A=\hat A'$ a.s. But by Lemma 1 (let $T\to\infty$ with Cor. 5′ and monotone
convergence), $\langle(\hat A-\hat A')^2\rangle=2\sum_{n\ge1}\beta^{2n}(J_n(0)-J_n(v))$ with
$J_n(v):=E_0\int_{\Delta_n(0,\infty)}\prod_jR(X_{r_j}+r_jv)dr$. Write $R(z)=(2\pi)^{-d}\int\hat R(k)e^{ik\cdot z}dk$,
$\hat R=|\hat\phi|^2\in L^1$, $\hat R\ge0$. With $K_l=k_l+\dots+k_n$ and $E_0e^{i\sum_jk_j\cdot X_{r_j}}=
e^{-\sum_l|K_l|^2(r_l-r_{l-1})}$, Fubini gives $J_n(v)=(2\pi)^{-dn}\int dk\prod\hat R(k_j)\int_{\Delta_n}dr\,
e^{-\sum_l|K_l|^2\Delta r_l}e^{i\sum_jr_jk_j\cdot v}$. The absolute integrand is the integrand for $v=0$, which is
integrable by Tonelli with integral $J_n(0)<\infty$. So $J_n(v)\le J_n(0)$, and for $n=1$, $J_1(v)=(2\pi)^{-d}\int
\hat R(k)\frac{|k|^2}{|k|^4+(k\cdot v)^2}dk<(2\pi)^{-d}\int\hat R(k)|k|^{-2}dk=J_1(0)$. The inequality is strict
because $\hat\phi$ is real-analytic and $\not\equiv0$ ($\phi$ has compact support), so $\hat R>0$ a.e. Hence
$\langle(\hat A-\hat A')^2\rangle\ge2\beta^2(J_1(0)-J_1(v))>0$, a contradiction. ∎

## 6. Discussion, scope, gaps
### 6.1 What is new, what is known (for the literature check)
- Shear invariance of white-in-time models is known (Comets' Saint-Flour notes, LNM 2175, eq. (4.1.5), for the
  Poissonian model, quoted secondhand, book not read;
  HKNL arXiv:2605.23222, remark 2 after Thm 2, for slopes). Diffusive-scale continuum local limit theorems without
  rate: Kifer 1997, Vargas 2006.
- Not found in the sources we read: (F_σ) for σ>1/2 in a fully continuous model (the openness block lists P131-Q2 as
  STILL OPEN; HKNL "plan to address this problem"). Theorems 1–2 settle P131-Q2 for model (W) throughout the open L²
  region, with explicit polynomial rates. The mechanism (shear + drift continuity) is short; experts may consider it
  folklore. Tag for the literature agent: NEW AS FAR AS WE CAN TELL, to be checked against citing works of Vargas
  2006, Comets–Cosco–Mukherjee 2018/2019, Cosco–Nakajima–Nakashima 2022, Dunlap–Gu–Ryzhik–Zeitouni.
- Interpretation: in model (W) the ballistic regime is no harder than the diffusive one once the limits are tilted
  (Theorem 1 holds for all $y$); the only cost of using untilted limits is the drift-continuity term.

### 6.2 Scope of the hypotheses
- $\phi\ge0$ is used for absolute bounds (Σ₂, Lemma 4); compact support of $\phi$ is used in Lemma 4 and Σ₂ (the bound
  $|v_k|\le\rho$). For sign-changing or non-compact $R$ with $\int|R|(x)(1+|x|^4)dx<\infty$ the proofs adapt with
  $|R|$ and the weights $|x|^4|R(x)|$ in place of $R$ [conditional; not written].
- The rates are not optimal. Heuristically $\|Z^{\infty,(a)}-Z^\infty\|_2\asymp|a|^{(d-2)/2}$ (the drift is felt
  after time $|a|^{-2}$, and the tail after time $T$ is $T^{1-d/2}$); the Hölder step loses this. §7 checks the
  heuristic numerically for d=3.
- Weak disorder beyond the L² region: [open]. One would need $L^p$ ($1<p<2$) versions of Prop. 6 and Prop. 7 (Junk's
  discrete method, arXiv:2307.05097; Junk–Lacoin arXiv:2611.02998). Lemma 2 (exact shear) still reduces Theorem 1 to
  zero displacement in every phase, so the only missing input beyond L² is a zero-displacement $L^1$ factorization
  with a rate plus $L^1$ drift continuity.
- Poissonian environment (Comets–Yoshida, as in Vargas): shear invariant (Lebesgue intensity is shear invariant);
  replica functionals depend only on $B-B'$ (tube overlap volume). The same proof should apply with Poisson chaos
  [conditional; not written].

### 6.3 Model (C) (fields correlated in time) — the remaining gap and the smallest missing lemma
Shear invariance fails (the sheared covariance is $C_v(r,x)=C(r,x+rv)$) and the annealed point-to-point function is
not $p_{t-s}(y-x)$ (NOTE.md §2.2). A natural reformulation is $Z^{y,t}_{x,s}=\langle Z^{y,t}_{x,s}\rangle(\hat
Z^\infty_{x,s}\hat Z^{y,t}_{-\infty}+\delta)$ with annealed normalizations. Through the shear, every endpoint becomes
zero displacement for the field with covariance $C_v$. So the smallest missing lemma is:
**(M1)** for a compactly time-supported covariance $C$ ($C(r,\cdot)=0$ for $|r|>r_0$) of fast spatial decay and β
small, the zero-displacement factorization (Prop. 6) holds uniformly over the family $\{C_v:|v|\le v_0\}$, and the
normalized limiting partition functions are continuous in $v$ in $L^2$.
Evidence for (M1): for $|v|r_0\ll1$, $C_v$ is a small perturbation of $C$; for small β the annealed bridge measure is a
weak short-range self-interaction of the Brownian bridge, for which cluster-expansion local limit theorems are
standard. Against: the effective diffusivity depends on $v$, so the annealed kernel is not Gaussian at ballistic
scale; the replica interaction is nonlocal in time, so Lemma 1(ii) (the exact $y$-independence) fails. [open]

## 7. Numerical sanity checks [numerical; evidence only]
Code: `code_A/checks.py` (runs in about 12 s); output: `code_A/checks_output.txt`. Results in §7.1 below.

### 7.1 Results
1. Identity $p_r(e)p_r(e')=p_{r/2}(\frac{e+e'}2)p_{2r}(e-e')$ (Lemma 1(ii)), d=3, 1000 random cases: max relative
   error $2.3\cdot10^{-14}$.
2. Bridge/shear identity of Lemma 2(a), d=3, 300 random cases ($n\le5$), in log form: max error $7.7\cdot10^{-16}$.
3. Example $d=3$, $\phi=\mathbf 1_{B(0,1/2)}$ ($\rho=1$), $R(z)=\frac\pi{12}(2+s)(1-s)^2$ for $s=|z|<1$ (lens volume);
   $\|R\|_1=(\pi/6)^2$ is reproduced. Exact first-order term (elementary, d=3): the coefficient of $\beta^2$ in
   $\|Z^{\infty,(a)}_{0,0}-Z^\infty_{0,0}\|_2^2=2(E_0e^{\beta^2I}-E_0e^{\beta^2\int_0^\infty R(X_r+ra)dr})$ is $2D_1(a)$,
   $D_1(a)=\int R\,(g-G^{(a)})=\int_0^1sR(s)\big[1-\frac{1-e^{-s|a|}}{s|a|}\big]ds$, using
   $G^{(a)}(z)=\int_0^\infty p_{2r}(z-ra)dr=e^{(z\cdot a-|z||a|)/2}/(4\pi|z|)$. Numerically $D_1(a)/|a|=1.0202,\
   1.0545,\ 1.0724,\ 1.0815,\ 1.0862,\ 1.0885\ (\times10^{-2})$ for $|a|=0.4,0.2,0.1,0.05,0.025,0.0125$, approaching
   $\|R\|_1/(8\pi)=1.0908\cdot10^{-2}$. So at first order the squared distance is linear in $|a|$ ($=|a|^{d-2}$),
   i.e. the distance scales like $|a|^{1/2}$, whereas Prop. 7 proves $|a|^{1/4}$ in d=3.
4. Monte Carlo (same example, $\beta^2=2$, 4000 paths, $T=200$, step $0.01$, common random numbers):
   $E_0[e^{\beta^2I(0,T)}]\approx1.111$ and $\frac12\|Z^{T,(a)}-Z^T\|_2^2=E_0[e^{\beta^2I(0,T)}-e^{\beta^2\int_0^T
   R(X_r+ra)dr}]\approx0.0024\pm0.0009,\ 0.0041\pm0.0011,\ 0.0098\pm0.0012,\ 0.0197\pm0.0014$ for $|a|=0.1,0.2,0.4,0.8$;
   the ratio to $|a|$ is $0.021$–$0.025$, close to the first-order value $\beta^2\|R\|_1/(8\pi)\approx0.022$. This is
   consistent with the heuristic exponent of §6.2 (evidence only).
5. Constants of §8 in the same example with $\beta^2=1$ (Khasminskii case; here $K=\int_0^1sR(s)ds=\pi/60\approx0.052$):
   $t_0=1024$, $\varrho=0.052$, $\mathfrak m=1.055$, $C_A=1.4\cdot10^{-2}$, $C_G=0.21$, $C_E=1.7\cdot10^3$,
   $C_F=41.8$, $C_D=2.8$. Thus Theorem 1 gives $\langle|\tilde\delta|\rangle\le41.8\,(t-s)^{-1/5}$ for $t-s\ge1024$:
   explicit, but useful (less than 1) only for $t-s>41.8^5\approx1.3\cdot10^8$. The constants are far from sharp.

## 8. Constants (all explicit; dependence only on $d,\rho,R(0),\|R\|_1,\beta,M,\varrho$)
- Model: $\operatorname{supp}\phi\subset\bar B(0,\rho/2)$, $\operatorname{supp}R\subset\bar B(0,\rho)$, $0\le R\le
  R(0)$, $\|R\|_1=(\int\phi)^2$.
- (A): $\beta^{2k}a_k\le M\varrho^k$; $\mathfrak m=M/(1-\varrho)$. Khasminskii case: $M=1$, $\varrho=\beta^2K$,
  $K\le R(0)\rho^2/(2(d-2))$ (Lemma 3(i)). L² case: $\varrho=\beta^2/\gamma$ for any $\gamma\in(\beta^2,
  \beta^2_{L^2})$, $M=M_\gamma\le2e^{\gamma R(0)\delta+3\rho^2/(2\delta)}E_0e^{\gamma I(0,\infty)}$ with δ as in Lemma 4.
- $c_1=2\|R\|_1(4\pi)^{-d/2}/(d-2)$ (Lemma 5); $c_2=d\,2^{d/2+1}$ (Prop. 6).
- $C_A=\beta^2c_1M^2\sum_{k\ge1}k^{d/2}\varrho^{k-1}$ (Cor. 5′).
- $C_G=2\beta^2c_1M^3\sum_{n\ge1}(n+1)^{d/2+1}n^{d/2}\varrho^{n-1}$, $C_E=\mathfrak m^2(2c_2^2+64d(d+2)+16\rho^4)$
  (Prop. 6).
- $t_0=4^{(d+2)/(d-2)}$ (d=3: 1024), $\tau=(t-s)^{4/(d+2)}$, $C_F=(C_G+C_E)^{1/2}+2(\mathfrak mC_A)^{1/2}$ (Prop. 6,
  Theorem 1).
- $p_0=\frac{1+\varrho}{2\varrho}$, $p_0'=\frac{1+\varrho}{1-\varrho}$ (conjugate exponents, $p_0\varrho=\frac{1+\varrho}2
  <1$), $\mu_q=E|N(0,1)|^q=2^{q/2}\Gamma(\frac{q+1}2)/\sqrt\pi$, $c_m=(\mu_{2m}^{1/(2m)}+\frac12)(1+e^{(2m-1)/2})$,
  $C_D=2C_A^{1/2}+2^{1/4}\big((2M/(1-\varrho))^{1/p_0}c_{p_0'}\big)^{1/2}$ (Prop. 7).
- Theorem 2: for $|x-y|\le(t-s)^\sigma$, $t-s\ge t_0$: $\langle|\delta|\rangle\le(C_F+2\mathfrak m^{1/2}C_D)
  (t-s)^{-\theta(\sigma)}$, $\theta(\sigma)=\min\{\frac{d-2}{d+2},\frac{(1-\sigma)(d-2)}{2(d-1)}\}$.

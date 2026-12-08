# Blind reconstruction — continuous-factorization (model (W)), level 1 (statements only)

Role: blind reconstructor, **level 1**. Files read: `targets/ROLES.md`, `NOTE.md` §2 and §3 only,
`catalog/papers/P131.md`. Not read: any other file of the target (constructor/audit/code files), PROGRESS/STATE/REPORT,
problems.yaml. The proofs below were reconstructed from the hypotheses only; no comparison with a constructor proof
was possible under the blindness rule (that comparison is left to the coordinator).

## Verdicts (summary)

| claim | verdict | exponents obtained |
|---|---|---|
| M1 (tilted factorization) | **VALID** | $(d-2)/(d+2)$, uniform in $x,y$ (all $v\in\mathbb R^d$); holds for all $t-s\ge1$ after enlarging $C_F$ |
| M2 (HKLN form) | **VALID** (stronger) | second term $(\lvert y-x\rvert/(t-s))^{(d-2)/d}$, which implies the claimed $(d-2)/(2(d-1))$ since $\lvert v\rvert\le1$; hence $\theta(\sigma)=\min\{\frac{d-2}{d+2},(1-\sigma)\frac{d-2}{d}\}$ |
| M3 (sharpness) | **VALID for $\beta\neq0$** | limit exists, $c_\infty(v)>0$, with rate $\lvert\langle\lvert\delta\rvert\rangle-c_\infty(v)\rvert\le C(t-s)^{-(d-2)/(d+2)}$ uniformly in $v$. Literally false at $\beta=0$ ((A) holds trivially there, and $\delta\equiv0$): the hypothesis $\beta\ne0$ must be stated. |

All proofs are complete and self-contained modulo standard facts (Wiener–Itô chaos calculus, Cameron–Martin, Brownian
bridge densities, transience of BM in $d\ge3$), each stated where used.

---

## 0. Conventions

* $E=\mathbb R\times\mathbb R^d$, $H=L^2(E)$, $W$ isonormal on $H$, $I_n$ the $n$-th multiple Wiener–Itô integral. For a
  time set $J\subset\mathbb R$, $\Delta_n(J)=\{(r_1,\dots,r_n)\in J^n:\ r_1<\dots<r_n\}$. All kernels below are supported
  in $\{(r,w)\in E^n: r\in\Delta_n(\mathbb R)\}$; for such $f,g$ we set $I_n(f):=I_n(\tilde f)$ ($\tilde f$ = symmetrization)
  and then $\langle I_n(f)I_n(g)\rangle=\langle f,g\rangle_{L^2(E^n)}$ (the $n!$ permuted copies of $f$ have disjoint supports,
  so $n!\langle\tilde f,\tilde g\rangle=\langle f,g\rangle$), and $I_n(f)\perp I_m(g)$ for $n\ne m$.
* $q_u(z):=(4\pi u)^{-d/2}e^{-|z|^2/4u}$ = transition density of $X$ := Brownian motion with covariance $2I$; $P_x$ :
  $X_0=x$. $I(J):=\int_J R(X_r)\,dr$; $I:=I(0,\infty)$. Note $q_u(z)\le(4\pi u)^{-d/2}$ and $q_u(z-uv)\le(4\pi u)^{-d/2}$.
* $a_k:=\sup_xE_x[I^k/k!]$, $e_k:=E_0[I^k/k!]\le a_k$, and for $\ell>0$
  $b_k(\ell):=E_0[(I^k-I(0,\ell)^k)/k!]=\int_{\Delta_k(0,\infty)}\mathbf 1\{r_k>\ell\}E_0[\prod_iR(X_{r_i})]\,dr$
  (time-ordered expansion of $I^k/k!$; Tonelli). $b_0\equiv0$.
* $R=\phi*\check\phi$ is even, $0\le R$, $\|R\|_1=(\int\phi)^2<\infty$, $\int\phi(b-w)\phi(b'-w)\,dw=R(b-b')$.
* **(A)**: $\beta^{2k}a_k\le M\varrho^k$ for all $k\ge0$ ($M\ge1$, $\varrho\in(0,1)$). Fix once and for all
  $p:=(1+\varrho^{-1})/2\in(1,\varrho^{-1})$ and $q:=p/(p-1)$.
* $T:=t-s$, $v:=(y-x)/T$.

### 0.1 The $\Xi$ formalism (path measures → chaos expansions)

A *path measure* $P$ on a time set $J$ (finite union of intervals) is the law of a process $(B_r)_{r\in J}$ in
$\mathbb R^d$ with absolutely continuous finite-dimensional marginals. For $g\in L^1(P)$ (a function of the path) put
$$f_n^{gP}(r,w):=\mathbf 1_{\Delta_n(J)}(r)\,E^P\Big[g\prod_{j=1}^n\phi(B_{r_j}-w_j)\Big],\qquad
\Xi(gP):=\sum_{n\ge0}\beta^nI_n(f_n^{gP})$$
whenever $\sum_n\beta^{2n}\|f_n^{gP}\|^2<\infty$. $\Xi$ is linear in $gP$.

**Identification with the objects of the statement.** Directly from the chaos kernels in NOTE §2.1:
* $\mathcal W_{x,s}^{y,t}:=Z_{x,s}^{y,t}/p_{t-s}(y-x)=\Xi(\mathrm{Br}_{x,s}^{y,t})$, Brownian bridge (covariance $I$) on
  $[s,t]$ from $x$ to $y$ (the kernel $\int\prod p\cdot p_{t-s}(y-x)^{-1}\prod\phi\,dz$ is $E^{\rm Br}[\prod\phi(B_{r_j}-w_j)]$).
* $Z^{T}_{x,s}=\Xi(P^{\to}_{x,s}|_{[s,T]})$, $Z^\infty_{x,s}=\Xi(P^{\to}_{x,s})$, where $P^{\to}_{x,s}$ = BM from $x$ at
  time $s$ on $[s,\infty)$ (integrating the point-to-point kernel in $y$ removes the last heat kernel);
  $Z^{\infty,(a)}_{x,s}=\Xi(P^{\to,(a)}_{x,s})$ with $B_r=x+(r-s)a+\hat B_{r-s}$ (kernel with $p^{(a)}$).
* $Z^{y,t}_{S}=\Xi(P^{\leftarrow}_{y,t}|_{[S,t]})$, $Z^{y,t}_{-\infty}=\Xi(P^{\leftarrow}_{y,t})$ with $B_r=y+\hat B_{t-r}$,
  $r\le t$; $Z^{y,t,(a)}_{-\infty}=\Xi(P^{\leftarrow,(a)}_{y,t})$ with $B_r=y-(t-r)a+\hat B_{t-r}$ (the backward kernel is
  $\int\prod_{j=2}^{n+1}p^{(a)}_{r_j-r_{j-1}}(z_j-z_{j-1})\prod\phi(z_j-w_j)\,dz$, $z_{n+1}=y$, which is the
  f.d. density of this process; forward increments have mean $a\cdot$(time)).
  ($\hat B$ = standard BM from 0.)

**Lemma 1 (replica formula).** Let $\mu=gP$ on $J$, $\mu'=g'P'$ on $J'$, and $B\sim P$, $B'\sim P'$ independent. If
$E^{P\otimes P}[|g(B)g(\bar B)|e^{\beta^2\int_JR(B_r-\bar B_r)dr}]<\infty$ ($\bar B$ an independent copy) then
$\Xi(\mu)\in L^2(Q)$ with $\|\Xi(\mu)\|_2^2=E^{P\otimes P}[g(B)g(\bar B)e^{\beta^2\int_JR(B_r-\bar B_r)dr}]$, and if
also the analogous condition holds for $\mu'$ and for the pair, then
$$\langle\Xi(\mu)\Xi(\mu')\rangle=E^{P\otimes P'}\Big[g(B)g'(B')\exp\Big(\beta^2\int_{J\cap J'}R(B_r-B'_r)\,dr\Big)\Big].$$
*Proof.* For $r\in\Delta_n(J\cap J')$, Fubini (justified by Tonelli applied to $|g||g'|$) and
$\int\phi(b-w)\phi(b'-w)dw=R(b-b')$ give $\int f^\mu_n(r,w)f^{\mu'}_n(r,w)\,dw=E[gg'\prod_jR(B_{r_j}-B'_{r_j})]$;
outside $\Delta_n(J\cap J')$ the product of kernels vanishes. Multiply by $\beta^{2n}$, integrate over $r$, sum over $n$,
and use the pathwise identity $\sum_n\beta^{2n}\int_{\Delta_n(K)}\prod_jh(r_j)\,dr=e^{\beta^2\int_Kh}$ for $h\ge0$; the
exchange of $E$, $\int dr$, $\sum_n$ is justified by absolute convergence (same computation with $|g||g'|$). Orthogonality
of chaoses and the isometry of §0 give the claim. $\square$

**Lemma 2 (products over disjoint time slabs).** Let $J_1=[\alpha_1,\alpha_2]$, $J_2=[\alpha_3,\alpha_4]$ with
$\alpha_2<\alpha_3$, $P_i$ path measures on $J_i$ with $\Xi(P_i)\in L^2$. Then $\Xi(P_1)$, $\Xi(P_2)$ are independent and
$\Xi(P_1)\Xi(P_2)=\Xi(P_1\otimes P_2)$, where $P_1\otimes P_2$ is the law on $J_1\cup J_2$ of independent pieces.
*Proof.* Independence: the two variables are measurable w.r.t. $W$ restricted to the orthogonal subspaces
$L^2(J_i\times\mathbb R^d)$. For kernels with time supports in $J_1$ resp. $J_2$, all contractions vanish, so the product
formula gives $I_k(f)I_m(g)=I_{k+m}(f\otimes g)$; and $f_n^{P_1\otimes P_2}=\sum_{k+m=n}f^{P_1}_k\otimes f^{P_2}_m$ (the
first $k$ ordered times lie in $J_1$, the rest in $J_2$). The partial sums converge in $L^2$ because
$\|XY-X_NY_N\|_2\le\|X-X_N\|_2\|Y\|_2+\|X_N\|_2\|Y-Y_N\|_2$ for independent factors. $\square$

**Lemma 3 (restriction).** For $P$ on $J$ and $J'\subset J$: $f_n^{P|_{J'}}=f_n^P\mathbf 1_{\Delta_n(J')}$, hence
$\|\Xi(P)-\Xi(P|_{J'})\|_2^2=\|\Xi(P)\|_2^2-\|\Xi(P|_{J'})\|_2^2$ (orthogonal kernels). $\square$

**Lemma 4 (translation/shear invariance in law).** Let $U(r,w)=(r+c,\,w+x_0+rv)$ ($c\in\mathbb R$, $x_0,v\in\mathbb R^d$),
a Lebesgue-measure-preserving bijection of $E$, and for a path measure $P$ on $J$ let $U_*P$ be the law on $J+c$ of
$\tilde B_{r+c}=B_r+x_0+rv$. If $\Xi(P_1),\dots,\Xi(P_k)\in L^2$, then $(\Xi(U_*P_i))_{i\le k}$ has the same joint law
as $(\Xi(P_i))_{i\le k}$.
*Proof.* $uh:=h\circ U^{-1}$ is unitary on $H$ and $f_n^{U_*P}=u^{\otimes n}f_n^P$ (direct substitution in the kernel).
$W^u(h):=W(uh)$ is again an isonormal process on $H$, so $W^u\overset d=W$; its $n$-th multiple integral of $f$ equals
$I_n(u^{\otimes n}f)$ (true for $f=h^{\otimes n}$, $\|h\|=1$, since $I_n(h^{\otimes n})=H_n(W(h))$ with $H_n$ the Hermite
polynomial, then by linearity and $L^2$-continuity). Hence $\Xi(U_*P_i)$ is the same measurable functional of $W^u$ as
$\Xi(P_i)$ is of $W$ (identify both along a common subsequence of polynomial approximations, a.s.), and equality of
joint laws follows from $W^u\overset d=W$. $\square$

**Lemma 5 (replica laws of the objects).** In Lemma 1 the relevant process is the replica difference $B-B'$:
(a) two independent bridges $\mathrm{Br}_{x,s}^{y,t}$: $(B-B')_{s+u}$, $u\in[0,T]$, is a covariance-$2I$ bridge
$X^{\mathrm{br},T}$ from $0$ to $0$ (the linear parts cancel) — independent of $x,y$;
(b) two copies of $P^{\to,(a)}_{x,s}$: $(B-B')_{s+u}=X_u$ under $P_0$; two copies of $P^{\leftarrow,(a)}_{y,t}$:
$(B-B')_{t-u}=X_u$ under $P_0$ — independent of $a$;
(c) $P^{\to,(v)}_{x,s}$ against $P^{\to}_{x,s}$: $X_u+uv$; $P^{\leftarrow,(v)}_{y,t}$ against $P^{\leftarrow}_{y,t}$:
$X_u-uv$.
Consequently (with $I^v:=\int_0^\infty R(X_u+uv)du$, and $E_0e^{\beta^2I^{-v}}=E_0e^{\beta^2I^v}$ because $R$ is even and
$-X\overset d=X$):
$$\|\mathcal W_{x,s}^{y,t}\|_2^2=E\,e^{\beta^2\int_0^TR(X^{\mathrm{br},T}_u)du},\quad
\|Z^{\infty,(a)}_{x,s}\|_2^2=\|Z^{y,t,(a)}_{-\infty}\|_2^2=E_0e^{\beta^2I}=:m,$$
$$\langle Z^{\infty,(v)}_{x,s}Z^{\infty}_{x,s}\rangle=\langle Z^{y,t,(v)}_{-\infty}Z^{y,t}_{-\infty}\rangle
=E_0e^{\beta^2I^v}=:c_v,\qquad \|Z^{\infty,(v)}_{x,s}-Z^\infty_{x,s}\|_2^2=\|Z^{y,t,(v)}_{-\infty}-Z^{y,t}_{-\infty}\|_2^2=2(m-c_v).$$
(Finiteness of all these is proved in §1.) $\square$

---

## 1. Consequences of (A)

**Lemma 6 (exponential moments).** For $\gamma\ge0$ put $S_\gamma:=\sum_k\gamma^ka_k$. Then
$\sup_xE_xe^{\gamma I}\le S_\gamma$ (expand and use $E_x[I^k/k!]\le a_k$), and under (A)
$$m\le S_{\beta^2}\le \frac{M}{1-\varrho},\qquad S:=S_{p\beta^2}\le \sum_kM(p\varrho)^k=\frac{2M}{1-\varrho}$$
(since $p\varrho=(1+\varrho)/2$). By Jensen, $E_xe^{\beta^2 I}\le S^{1/p}$. $\square$

**Lemma 7 (tail of the replica overlap).** (In Lemmas 7–8, $m,n,j,k$ are summation indices; elsewhere $m:=E_0e^{\beta^2I}$.)
For $m\ge1$, $\ell>0$:
$$b_m(\ell)\le c_1\Big(\frac m\ell\Big)^{\frac{d-2}2}\sum_{j=1}^me_{j-1}a_{m-j},\qquad c_1:=\frac{2\|R\|_1}{(d-2)(4\pi)^{d/2}} .$$
Consequently, under (A),
$$\tau(\ell):=\sum_m\beta^{2m}b_m(\ell)=E_0\big[e^{\beta^2I}-e^{\beta^2I(0,\ell)}\big]\le K_1\,\ell^{-\frac{d-2}2},
\qquad K_1:=c_1\beta^2M^2\sum_{m\ge1}m^{d/2}\varrho^{m-1}<\infty .$$
*Proof.* Pass to the gaps $u_i=r_i-r_{i-1}$ ($r_0=0$); $\Delta_m(0,\infty)\leftrightarrow(0,\infty)^m$ with Jacobian 1, and
$E_0\prod_{i=1}^mR(X_{r_i})=\int\prod_{i=1}^mq_{u_i}(x_i-x_{i-1})R(x_i)\,dx$ ($x_0=0$). If $r_m=\sum_iu_i>\ell$ then
some $u_j\ge\ell/m$, so $\mathbf 1\{r_m>\ell\}\le\sum_{j=1}^m\mathbf 1\{u_j\ge\ell/m\}$. Fix $j$ and bound
$q_{u_j}(x_j-x_{j-1})\le(4\pi u_j)^{-d/2}$; the integrand then factorizes into a function of $(x_1,\dots,x_{j-1})$ and a
function of $(x_j,\dots,x_m)$:
$$\Big[\int\prod_{i<j}q_{u_i}(x_i-x_{i-1})R(x_i)\Big]\,(4\pi u_j)^{-d/2}\,
\Big[\int R(x_j)\prod_{i>j}q_{u_i}(x_i-x_{i-1})R(x_i)\Big].$$
Integrating over $u_1,\dots,u_{j-1}\in(0,\infty)$ the first bracket gives $E_0[I^{j-1}/(j-1)!]=e_{j-1}$; integrating
over $u_{j+1},\dots,u_m$ the last gives $\int R(x)E_x[I^{m-j}/(m-j)!]dx\le\|R\|_1a_{m-j}$; and
$\int_{\ell/m}^\infty(4\pi u)^{-d/2}du=(4\pi)^{-d/2}\frac{2}{d-2}(m/\ell)^{(d-2)/2}$ (here $d\ge3$ is used). For the
consequence: $\beta^{2m}e_{j-1}a_{m-j}=\beta^2(\beta^{2(j-1)}e_{j-1})(\beta^{2(m-j)}a_{m-j})\le\beta^2M^2\varrho^{m-1}$,
and the sum over $j$ contributes a factor $m$. The identity $\tau(\ell)=E_0[\dots]$ is Tonelli. $\square$

**Lemma 8 (Brownian bridge bounds).** Let $X^{\mathrm{br},T}$ be the covariance-$2I$ bridge from $0$ (time $0$) to $0$
(time $T$), $I^{\rm br}(K):=\int_KR(X^{\mathrm{br},T}_u)du$, and $J_\ell:=[0,\ell]\cup[T-\ell,T]$. Under (A), for all
$T>0$ and $0<\ell<T/2$:
1. $E\,e^{\beta^2I^{\rm br}(0,T)}\le K_2:=M^2\sum_{k\ge0}(k+1)^{d/2+1}\varrho^k$;
2. $D(T,\ell):=E\big[e^{\beta^2I^{\rm br}(0,T)}-e^{\beta^2I^{\rm br}(J_\ell)}\big]\le K_3\,\ell^{-\frac{d-2}2}$,
   $K_3:=2c_1\beta^2M^3\sum_{k\ge1}(k+1)^{d/2}k^{d/2+1}\varrho^{k-1}$.

*Proof.* For $0<r_1<\dots<r_k<T$ the bridge density gives, with gaps $u_i=r_i-r_{i-1}$, $i=1,\dots,k+1$ ($r_0=0$,
$r_{k+1}=T$, $x_0=x_{k+1}=0$),
$$E\prod_{i=1}^kR(X^{\mathrm{br},T}_{r_i})=\frac1{q_T(0)}\int\prod_{i=1}^{k+1}q_{u_i}(x_i-x_{i-1})\prod_{i=1}^kR(x_i)\,dx .$$
Since $\sum_{i=1}^{k+1}u_i=T$, some $u_j\ge T/(k+1)$, and then $q_{u_j}(\cdot)\le(4\pi T/(k+1))^{-d/2}=(k+1)^{d/2}q_T(0)$.
Hence, bounding $\mathbf 1\le\sum_{j=1}^{k+1}\mathbf 1\{u_j\ge T/(k+1)\}$ and replacing $q_{u_j}$ by this constant, the
integral factorizes:
$$E\prod_{i=1}^kR(X^{\mathrm{br},T}_{r_i})\le(k+1)^{d/2}\sum_{j=1}^{k+1}F_{j-1}(u_1,\dots,u_{j-1})\,F_{k+1-j}(u_{k+1},u_k,\dots,u_{j+1}),$$
where $F_n(u_1,\dots,u_n):=E_0\prod_{i=1}^nR(X_{u_1+\dots+u_i})$; for the second factor we read the chain backwards from
$x_{k+1}=0$ (using $q_u(z)=q_u(-z)$), i.e. it is $E_0\prod_{i\ge j}R(X_{T-r_i})$. For fixed $j$ the map
$(r_1,\dots,r_k)\mapsto(u_1,\dots,u_{j-1},u_{j+1},\dots,u_{k+1})$ is an affine injection of $\Delta_k(0,T)$ into
$(0,\infty)^k$ with Jacobian $\pm1$. Therefore
$$\int_{\Delta_k(0,T)}E\prod_iR(X^{\mathrm{br},T}_{r_i})\,dr\le(k+1)^{d/2}\sum_{n=0}^ke_ne_{k-n},$$
and (1) follows from $E e^{\beta^2I^{\rm br}(0,T)}=\sum_k\beta^{2k}\int_{\Delta_k(0,T)}E\prod R\,dr$ (Tonelli) and
$\beta^{2k}e_ne_{k-n}\le M^2\varrho^k$.
For (2): $e^{\beta^2I^{\rm br}(0,T)}-e^{\beta^2I^{\rm br}(J_\ell)}=\sum_k\beta^{2k}\int_{\Delta_k(0,T)}
\mathbf 1\{\exists i:\ r_i\in(\ell,T-\ell)\}\prod_iR(X^{\rm br}_{r_i})\,dr$. In the $j$-th term above, if some
$r_i\in(\ell,T-\ell)$ then either $i\le j-1$, whence $r_{j-1}=u_1+\dots+u_{j-1}>\ell$, or $i\ge j$, whence
$T-r_j=u_{j+1}+\dots+u_{k+1}>\ell$. So the same computation gives
$$\int_{\Delta_k(0,T)}\mathbf 1\{\exists i: r_i\in(\ell,T-\ell)\}E\prod_iR(X^{\rm br}_{r_i})\,dr
\le(k+1)^{d/2}\sum_{n=0}^k\big[b_n(\ell)e_{k-n}+e_nb_{k-n}(\ell)\big].$$
By Lemma 7, $\beta^{2k}b_n(\ell)e_{k-n}\le c_1\ell^{-(d-2)/2}n^{(d-2)/2}\sum_{j=1}^n\beta^{2k}e_{j-1}a_{n-j}e_{k-n}
\le c_1\beta^2M^3\ell^{-(d-2)/2}n^{d/2}\varrho^{k-1}$; summing over $n\le k$, using the symmetry $n\leftrightarrow k-n$, and
then over $k$ gives (2). $\square$

*Remark.* Lemma 8 is the only place where the polynomial weight in (A) matters: the bridge pinning costs the factor
$(k+1)^{d/2}$, which (A)'s geometric decay absorbs. Lemmas 5–8 show that every object of the statement is in $L^2(Q)$
under (A), with $\sup_T\|\mathcal W^{y,t}_{x,s}\|_2^2\le K_2$.

---

## 2. M1 (tilted factorization) — VALID

**Theorem M1.** Under (A) there is $C_F=C_F(d,\beta,M,\varrho,\|R\|_1)$ such that for all $x,y\in\mathbb R^d$ and
$T=t-s\ge T_0:=4^{(d+2)/(d-2)}$, with $v=(y-x)/T$,
$$\big\langle\big|\mathcal W^{y,t}_{x,s}-Z^{\infty,(v)}_{x,s}Z^{y,t,(v)}_{-\infty}\big|\big\rangle\le C_F\,T^{-\frac{d-2}{d+2}} .$$
(For $T<T_0$ the left side is $\le\|\mathcal W\|_2+\|Z^{\infty,(v)}\|_2\|Z^{(v)}_{-\infty}\|_2\le K_2^{1/2}+m$, so the
bound holds for all $T\ge1$ after enlarging $C_F$.)

**Step 0 (reduction to $x=y=0$, $s=0$).** Apply Lemma 4 with $U(r,w)=(r+s,\,w+x+rv)$. Then
$U_*\mathrm{Br}^{0,T}_{0,0}=\mathrm{Br}^{y,t}_{x,s}$ (bridge plus a linear function), $U_*P^{\to}_{0,0}=P^{\to,(v)}_{x,s}$,
and $U_*P^{\leftarrow}_{0,T}=P^{\leftarrow,(v)}_{y,t}$ (indeed $\hat B_{T-r}+x+rv=y-(t-r')v+\hat B_{t-r'}$ with
$r'=r+s$). Hence the triple $(\mathcal W^{y,t}_{x,s},Z^{\infty,(v)}_{x,s},Z^{y,t,(v)}_{-\infty})$ has the law of
$(\mathcal W^{0,T}_{0,0},Z^\infty_{0,0},Z^{0,T}_{-\infty})$, and the $L^1$ norm in question is the same. (Alternatively:
every quantity below is an $L^2$ norm computed by Lemma 1, and by Lemma 5 these depend only on replica differences, which
are unchanged by the shear; so the computation below applies verbatim to general $x,y$.)

Fix $T\ge T_0$ and $\ell:=T^{4/(d+2)}$; then $1\le\ell\le T/4$. Set
$$\mathcal W:=\Xi(\mathrm{Br}),\ \mathrm{Br}:=\mathrm{Br}^{0,T}_{0,0};\quad \widetilde{\mathcal W}:=\Xi(\mathrm{Br}|_{J_\ell});\quad
A:=\Xi(P^{\to}_{0,0}|_{[0,\ell]})=Z^\ell_{0,0};\quad B:=\Xi(P^{\leftarrow}_{0,T}|_{[T-\ell,T]})=Z^{0,T}_{T-\ell};$$
$F:=Z^\infty_{0,0}$, $G:=Z^{0,T}_{-\infty}$. Then
$$\langle|\mathcal W-FG|\rangle\le\|\mathcal W-\widetilde{\mathcal W}\|_2+\|\widetilde{\mathcal W}-AB\|_2+\langle|AB-FG|\rangle .$$

**Step 1 (middle slab).** By Lemmas 3, 1, 5(a): $\|\mathcal W-\widetilde{\mathcal W}\|_2^2=\|\mathcal W\|^2-\|\widetilde{\mathcal W}\|^2
=D(T,\ell)\le K_3\ell^{-(d-2)/2}$ (Lemma 8(2)).

**Step 2 (outer slabs vs point-to-line limits).** By Lemmas 3, 1, 5(b): $\|F-A\|_2^2=E_0e^{\beta^2I}-E_0e^{\beta^2I(0,\ell)}
=\tau(\ell)$ and likewise $\|G-B\|_2^2=\tau(\ell)$; $\|B\|_2^2\le\|G\|_2^2=m$, $\|F\|_2^2=m$. So
$$\langle|AB-FG|\rangle\le\|A-F\|_2\|B\|_2+\|F\|_2\|B-G\|_2\le2(m\tau(\ell))^{1/2}\le2(mK_1)^{1/2}\ell^{-(d-2)/4}.$$

**Step 3 (heat-kernel mismatch).** By Lemma 2, $AB=\Xi(P_\ell)$ with $P_\ell:=P^{\to}_{0,0}|_{[0,\ell]}\otimes
P^{\leftarrow}_{0,T}|_{[T-\ell,T]}$. Comparing finite-dimensional densities at times in $J_\ell$ that include $\ell$ and
$T-\ell$ (bridge: $\prod p\cdot p_{T-2\ell}(z_{T-\ell}-z_\ell)\cdot\prod p\,/p_T(0)$; $P_\ell$: the same without the
middle factor and the denominator), $\mathrm{Br}|_{J_\ell}=\psi\,P_\ell$ with
$$\psi=\psi(B_\ell,B_{T-\ell}),\qquad \psi(a,b)=\frac{p_{T-2\ell}(b-a)}{p_T(0)}=\Big(\frac T{T-2\ell}\Big)^{d/2}e^{-|b-a|^2/2(T-2\ell)} .$$
So $\widetilde{\mathcal W}-AB=\Xi((\psi-1)P_\ell)$ and, by Lemma 1 (its integrability condition is the bound proved now),
$$\|\widetilde{\mathcal W}-AB\|_2^2=E^{P_\ell\otimes P_\ell}\big[(\psi-1)(\psi'-1)e^{\beta^2I_1}e^{\beta^2I_2}\big],$$
where $B,B'$ are independent paths with law $P_\ell$ (not the variable $B$ of Step 2), $\psi'=\psi(B'_\ell,B'_{T-\ell})$, $I_1=\int_0^\ell R(B_r-B'_r)dr$,
$I_2=\int_{T-\ell}^TR(B_r-B'_r)dr$. For $T\ge4\ell$: $(T/(T-2\ell))^{d/2}\le2^{d/2}$, $(1-x)^{-d/2}-1\le d2^{d/2}x$ for
$x=2\ell/T\le1/2$, and $1-e^{-y}\le y$ with $y\le|b-a|^2/T\le2(|a|^2+|b|^2)/T$, so
$$|\psi(a,b)-1|\le2^{d/2+1}\big(d\ell+|a|^2+|b|^2\big)/T .$$
Under $P_\ell\otimes P_\ell$ the four pieces (forward/backward parts of $B$ and $B'$) are independent;
$(a,a',I_1):=(B_\ell,B'_\ell,I_1)$ is independent of $(b,b',I_2):=(B_{T-\ell},B'_{T-\ell},I_2)$. Expanding
$(d\ell+|a|^2+|b|^2)(d\ell+|a'|^2+|b'|^2)$ into nine products $g_1(a,a')g_2(b,b')$, each expectation factorizes, and by
Hölder ($1/p+1/q=1$) and Lemma 6 (note $I_1\le\int_0^\infty R(X_r)dr$ for the covariance-$2I$ BM $X=B-B'$ extended
beyond $\ell$; similarly $I_2$ after time reversal),
$E[g_1e^{\beta^2I_1}]\le S^{1/p}\|g_1\|_q$, $E[g_2e^{\beta^2I_2}]\le S^{1/p}\|g_2\|_q$. With
$m_q:=\|\,|N|^2\|_q$ ($N$ standard Gaussian in $\mathbb R^d$), $\|\,|a|^2\|_q=\ell m_q$ and
$\|\,|a|^2|a'|^2\|_q=(\ell m_q)^2$, so the nine terms sum to at most $S^{2/p}\ell^2(d+2m_q)^2$. Hence
$$\|\widetilde{\mathcal W}-AB\|_2\le K_4\,\ell/T,\qquad K_4:=2^{d/2+1}S^{1/p}(d+2m_q).$$

**Step 4 (conclusion).** $\langle|\mathcal W-FG|\rangle\le(K_3^{1/2}+2(mK_1)^{1/2})\ell^{-(d-2)/4}+K_4\ell/T$, and with
$\ell=T^{4/(d+2)}$ both $\ell^{-(d-2)/4}$ and $\ell/T$ equal $T^{-(d-2)/(d+2)}$. So M1 holds with
$C_F=K_3^{1/2}+2(mK_1)^{1/2}+K_4$. The constant is uniform in $x,y$, i.e. in the slope $v\in\mathbb R^d$ (no restriction
$|v|\le1$ is needed for M1). $\square$

*Where the exponent comes from.* $L^2$ truncation error $\ell^{-(d-2)/4}$ (probability that two independent copies meet
after time $\ell$ is $\asymp\ell^{-(d-2)/2}$) against the heat-kernel mismatch $\ell/T$; balancing gives
$(d-2)/(d+2)$. (Remark, **not proved**: since $E^{P_\ell}[\psi]=1$, the leading part of Step 3 cancels, and a finer
analysis of the tilted second moment should improve the mismatch term to about $\sqrt\ell/T$ for $d\ge5$, which would
give the exponent $(d-2)/d$; I did not carry this out. The claimed exponent is what the argument above proves.)

---

## 3. M2 (HKLN form) — VALID, with a better slope exponent

Recall $\delta^{y,t}_{x,s}=\mathcal W^{y,t}_{x,s}-Z^\infty_{x,s}Z^{y,t}_{-\infty}$.

**Lemma 9 (slope correction of the point-to-line limits).** Under (A), for $0<|v|\le1$ ($v=0$ is trivial):
$$0\le m-c_v\le K_5\,|v|^{\frac{2(d-2)}d},\qquad\text{hence}\qquad
\|Z^{\infty,(v)}_{x,s}-Z^\infty_{x,s}\|_2=\|Z^{y,t,(v)}_{-\infty}-Z^{y,t}_{-\infty}\|_2\le(2K_5)^{1/2}|v|^{\frac{d-2}d},$$
with $K_5:=\tfrac12S^{1/p}c_q+K_1$, $c_q:=\tfrac12\,2^{1/(2q)}e^{q}\,(1+\|N_1^2\|_{2q})$, $N_1$ a standard normal.
*Proof.* $c_v\le m$ by Cauchy–Schwarz (Lemma 5). Fix $L\ge1$. Since $\tau^v(L):=E_0[e^{\beta^2I^v}-e^{\beta^2I^v(0,L)}]\ge0$
(where $I^v(0,L)=\int_0^LR(X_u+uv)du$),
$$m-c_v=\Delta_L+\tau(L)-\tau^v(L)\le|\Delta_L|+K_1L^{-(d-2)/2},\qquad \Delta_L:=E_0e^{\beta^2I(0,L)}-E_0e^{\beta^2I^v(0,L)} .$$
Cameron–Martin ($X=\sqrt2\,\hat W$): the law of $(X_u+uv)_{u\le L}$ has density
$D_L=\exp(v\cdot X_L/2-|v|^2L/4)=e^{Y-\sigma^2/2}$ w.r.t. that of $(X_u)_{u\le L}$, where $Y:=v\cdot X_L/2\sim N(0,\sigma^2)$,
$\sigma^2=|v|^2L/2$. So $\Delta_L=E_0[e^{\beta^2I(0,L)}(1-D_L)]$. Because $R$ is even and $-X\overset d=X$, the pair
$(I(0,L),Y)$ has the same law as $(I(0,L),-Y)$, so $E_0[e^{\beta^2I(0,L)}Y]=0$ (integrable by Hölder). Thus
$$|\Delta_L|=\big|E_0[e^{\beta^2I(0,L)}(1+Y-e^{Y-\sigma^2/2})]\big|\le S^{1/p}\,\|1+Y-e^{Y-\sigma^2/2}\|_q .$$
Pointwise $|e^{Y-\sigma^2/2}-1-Y|\le e^Y(1-e^{-\sigma^2/2})+\tfrac12Y^2e^{|Y|}\le\tfrac12e^{|Y|}(\sigma^2+Y^2)$, and for
$\sigma\le1$, $\|\tfrac12e^{|Y|}(\sigma^2+Y^2)\|_q\le\tfrac12\|e^{|Y|}\|_{2q}\|\sigma^2+Y^2\|_{2q}\le c_q\sigma^2$
(using $Ee^{2q|Y|}\le2e^{2q^2\sigma^2}$). Hence $|\Delta_L|\le\tfrac12S^{1/p}c_q|v|^2L$ whenever $|v|^2L\le2$. Choose
$L:=|v|^{-4/d}\ge1$; then $|v|^2L=|v|^{2(d-2)/d}\le1$ and $L^{-(d-2)/2}=|v|^{2(d-2)/d}$. The $L^2$ identity is Lemma 5(c). $\square$

(Without the symmetry step one gets $|\Delta_L|\le S^{1/p}\|1-D_L\|_q\le C|v|\sqrt L$, and $L=|v|^{-2/(d-1)}$ gives
exactly the claimed $\|Z^{\infty,(v)}-Z^\infty\|_2\le C|v|^{(d-2)/(2(d-1))}$; the symmetric version is strictly better
for every $d\ge3$ because $(d-2)/d>(d-2)/(2(d-1))\iff d>2$.)

**Theorem M2.** Under (A), for $T\ge T_0$ and $|y-x|\le T$:
$$\langle|\delta^{y,t}_{x,s}|\rangle\le C_F\,T^{-\frac{d-2}{d+2}}+C_2\Big(\frac{|y-x|}{T}\Big)^{\frac{d-2}{d}},\qquad C_2:=2(2mK_5)^{1/2}.$$
Since $|v|\le1$ and $(d-2)/d\ge(d-2)/(2(d-1))$, this implies the claimed bound with exponent $(d-2)/(2(d-1))$.
*Proof.* $\langle|\delta|\rangle\le\langle|\mathcal W-Z^{\infty,(v)}Z^{(v)}_{-\infty}|\rangle
+\|Z^{\infty,(v)}-Z^\infty\|_2\|Z^{(v)}_{-\infty}\|_2+\|Z^\infty\|_2\|Z^{(v)}_{-\infty}-Z_{-\infty}\|_2$; apply M1, Lemma 9
and $\|Z^{(v)}_{-\infty}\|_2^2=\|Z^\infty\|_2^2=m$. $\square$

**Corollaries.** (i) For $\sigma<1$ and $|x-y|\le T^\sigma$ we have $|v|\le T^{\sigma-1}\le1$, so
$\sup_{|x-y|\le T^\sigma}\langle|\delta|\rangle\le(C_F+C_2)T^{-\theta(\sigma)}$ with
$$\theta(\sigma)=\min\Big\{\frac{d-2}{d+2},\ (1-\sigma)\frac{d-2}{d}\Big\}\ \ \ge\ \ \min\Big\{\frac{d-2}{d+2},\ (1-\sigma)\frac{d-2}{2(d-1)}\Big\}\ \text{(claimed)}.$$
(ii) $\sup_{|x-y|\le\varepsilon T}\langle|\delta|\rangle\le C_FT^{-(d-2)/(d+2)}+C_2\varepsilon^{(d-2)/d}$ for $\varepsilon\le1$,
so $\lim_{\varepsilon\to0}\limsup_{T\to\infty}\sup_{|x-y|\le\varepsilon T}\langle|\delta|\rangle=0$ (strong form F_sb).

*On sharpness of the slope term (remark).* Termwise Cauchy–Schwarz gives
$e^v_k:=E_0[(I^v)^k/k!]=\langle f_k^{P^{\to,(v)}},f_k^{P^{\to}}\rangle\le e_k$, so
$m-c_v=\sum_k\beta^{2k}(e_k-e^v_k)\ge\beta^2(e_1-e^v_1)$. In $d=3$, $e_1-e^v_1=\int R(z)\big(G(z)-G^v(z)\big)dz$ with
$G^v(z)=\int_0^\infty q_u(z-uv)du=e^{(v\cdot z-|v||z|)/2}/(4\pi|z|)$, so $e_1-e^v_1=\frac{|v|\,\|R\|_1}{8\pi}(1+O(|v|))$
(the odd part $v\cdot z$ integrates to 0 against even $R$). Hence in $d=3$,
$\|Z^{\infty,(v)}-Z^\infty\|_2\ge\beta(\|R\|_1|v|/4\pi)^{1/2}(1+o(1))$: the $L^2$ slope exponent is at most $1/2$ there,
versus $1/3$ proved (and $1/4$ claimed). Not needed for the verdict.

---

## 4. M3 (sharpness on ballistic rays) — VALID for $\beta\ne0$

By Lemma 4 (translation), $\langle|\delta^{x+vT,s+T}_{x,s}|\rangle=\langle|\delta^{vT,T}_{0,0}|\rangle=:\Lambda_T(v)$
depends only on $(T,v)$, so "along a ray" means $T\to\infty$ with $v$ fixed.

**Definition of $c_\infty(v)$.** On a product space carry two independent white noises $W,W'$ and put
$F_1:=Z^{\infty,(v)}_{0,0}(W)$, $F_2:=Z^\infty_{0,0}(W)$, $G_1:=Z^{0,0,(v)}_{-\infty}(W')$, $G_2:=Z^{0,0}_{-\infty}(W')$,
and $c_\infty(v):=E|F_1G_1-F_2G_2|$.

**Theorem M3.** Under (A), for every $v\in\mathbb R^d$ and $T\ge T_0$:
$|\Lambda_T(v)-c_\infty(v)|\le C_3T^{-(d-2)/(d+2)}$ with $C_3:=C_F+8\cdot3^{(d-2)/4}(mK_1)^{1/2}$ (uniform in $v$).
Moreover $E(F_1G_1-F_2G_2)^2=2(m^2-c_v^2)$, and if $\beta\ne0$ and $v\ne0$ then $m>c_v$, hence $c_\infty(v)>0$.
If $\beta=0$ then $\delta\equiv0$ and $c_\infty\equiv0$ (so M3 needs $\beta\ne0$).

*Proof.* Fix $T\ge T_0$ and $\ell:=T/3$ (so $\ell<T-\ell$). Write $F^v:=Z^{\infty,(v)}_{0,0}$, $F:=Z^\infty_{0,0}$,
$G^v:=Z^{vT,T,(v)}_{-\infty}$, $G:=Z^{vT,T}_{-\infty}$ (all on the noise $W$), and their truncations
$A^v:=\Xi(P^{\to,(v)}_{0,0}|_{[0,\ell]})$, $A:=\Xi(P^{\to}_{0,0}|_{[0,\ell]})$,
$B^v:=\Xi(P^{\leftarrow,(v)}_{vT,T}|_{[T-\ell,T]})$, $B:=\Xi(P^{\leftarrow}_{vT,T}|_{[T-\ell,T]})$.

(a) By M1, $\mathcal W^{vT,T}_{0,0}=F^vG^v+\varepsilon_T$ with $\langle|\varepsilon_T|\rangle\le C_FT^{-(d-2)/(d+2)}$; hence
$|\Lambda_T(v)-\langle|F^vG^v-FG|\rangle|\le C_FT^{-(d-2)/(d+2)}$.

(b) By Lemmas 3, 1, 5(b) (replica differences of equally drifted copies are undrifted),
$\|F^v-A^v\|_2^2=\|F-A\|_2^2=\|G^v-B^v\|_2^2=\|G-B\|_2^2=\tau(\ell)$, and all eight $L^2$ norms are $\le m^{1/2}$.
So $\big|\langle|F^vG^v-FG|\rangle-\langle|A^vB^v-AB|\rangle\big|\le4(m\tau(\ell))^{1/2}$.

(c) $(A^v,A)$ is measurable w.r.t. the noise on $[0,\ell]$ and $(B^v,B)$ w.r.t. the noise on $[T-\ell,T]$; these are
independent (Lemma 2). By Lemma 4 with $U(r,w)=(r-T,w-vT)$, $(B^v,B)$ has the law of
$(G_1^\ell,G_2^\ell):=(Z^{0,0,(v)}_{-\ell},Z^{0,0}_{-\ell})$. Hence $\langle|A^vB^v-AB|\rangle=E|A^v(W)G^\ell_1(W')-A(W)G^\ell_2(W')|$
on the product space, and by the same estimates as in (b) (now with the independent noises),
$\big|E|A^vG^\ell_1-AG^\ell_2|-c_\infty(v)\big|\le4(m\tau(\ell))^{1/2}$.

Combining (a)–(c) with Lemma 7 ($\tau(T/3)\le K_1(T/3)^{-(d-2)/2}$) and $(d-2)/4\ge(d-2)/(d+2)$:
$|\Lambda_T(v)-c_\infty(v)|\le C_FT^{-\frac{d-2}{d+2}}+8(mK_1)^{1/2}3^{\frac{d-2}4}T^{-\frac{d-2}4}\le C_3T^{-\frac{d-2}{d+2}}$.

Second moment: by independence of $(F_1,F_2)$ and $(G_1,G_2)$ and Lemma 5,
$E(F_1G_1-F_2G_2)^2=EF_1^2EG_1^2+EF_2^2EG_2^2-2E[F_1F_2]E[G_1G_2]=2m^2-2c_v\cdot c_v$ (the backward cross moment is
$E_0e^{\beta^2I^{-v}}=c_v$).

Positivity: $m-c_v=\tfrac12\|F_1-F_2\|_2^2\ge\tfrac12\beta^2\|f_1^{P^{\to,(v)}_{0,0}}-f_1^{P^{\to}_{0,0}}\|^2$ (first chaos).
With $g_r:=\phi*p_r$ (nonzero, in $L^1\cap L^2$, since $\phi\ge0$, $\phi\not\equiv0$), $f_1^{P^{\to,(v)}}(r,w)=g_r(rv-w)$ and
$f_1^{P^{\to}}(r,w)=g_r(-w)$. For $r>0$ and $v\ne0$ these are distinct translates of $g_r$ (Fourier:
$\hat g_r(\xi)(e^{i\xi\cdot rv}-1)=0$ a.e. would force $\hat g_r=0$), so the $L^2(dw)$ distance is positive for every
$r>0$ and the $L^2(dr\,dw)$ distance is positive. Hence $m>c_v>0$ when $\beta\ne0$, so $E(F_1G_1-F_2G_2)^2>0$, so
$F_1G_1\ne F_2G_2$ with positive probability, i.e. $c_\infty(v)>0$. If $\beta=0$, every $\Xi(\cdot)\equiv1$, so
$\delta\equiv0$. $\square$

*Consistency.* $c_\infty(v)\le(2(m^2-c_v^2))^{1/2}\le2(m(m-c_v))^{1/2}\le2(mK_5)^{1/2}|v|^{(d-2)/d}\to0$ as $v\to0$ (for
$|v|\le1$), matching M2; for $d=3$ the remark after M2 gives $E(F_1G_1-F_2G_2)^2=2(m-c_v)(m+c_v)\ge2m\beta^2(e_1-e_1^v)\gtrsim\beta^2|v|$,
so in $d=3$ the $L^2$ size of the limit lies between $c|v|^{1/2}$ and $C|v|^{1/3}$ for small $|v|$ (the $L^1$ size
$c_\infty(v)$ is only bounded above by it; no lower bound of the same order is claimed).

---

## 5. Numerics (evidence only) — `code_blind/check_d3.py`

$d=3$, $\phi=\mathbf 1_{B(0,1/2)}$ ($\rho=1$, $R$ = volume of the intersection of two balls), scipy quadrature
(relative accuracy $\sim10^{-8}$):
* Slope term: $(e_1-e_1^v)/(|v|\|R\|_1/8\pi)=0.951,\,0.983,\,0.995,\,0.998,\,0.9995$ for
  $|v|=0.3,0.1,0.03,0.01,0.003$, confirming the $d=3$ lower bound in the remark after M2.
* Bridge, first order ($k=1$): $\int_0^TE R(X^{\rm br}_r)dr=0.1025,\,0.1045,\,0.1047$ ($T=10,100,1000$) $\to2e_1=0.1047$,
  below the Lemma 8(1) bound $2^{3/2}\cdot2e_1=0.296$; middle part $\int_\ell^{T-\ell}$ times $\ell^{1/2}$ is
  $\approx0.021$–$0.024$ for $\ell=1,3,10$ (the $\ell^{-(d-2)/2}$ rate of Lemma 8(2)), below the bound
  $2^{3/2}\cdot2b_1(\ell)$; $b_1(\ell)\le c_1\ell^{-1/2}$ holds (0.01201 ≤ 0.01231, etc.).
These check constants and rates of the first-order terms only; they are not part of any proof.

## 6. Issues and notes for the coordinator

1. **M3 needs $\beta\ne0$** (and $\phi\not\equiv0$, already in NOTE §2.1). At $\beta=0$, (A) holds trivially and
   $\delta\equiv0$, so "$c_\infty(v)>0$" fails. Fix: add "$\beta>0$".
2. **M1 is uniform in the slope.** No restriction $|y-x|\le t-s$ is needed for M1; only M2's second term uses $|v|\le1$.
   "$t-s$ large enough" can be dropped (all $t-s\ge1$, larger constant).
3. **M2 exponent.** The proof gives slope exponent $(d-2)/d$, which is better than the claimed $(d-2)/(2(d-1))$; the
   gain comes from the reflection symmetry ($R$ even), which kills the first-order Girsanov term. The plain Girsanov
   argument gives exactly the claimed exponent. So $\theta(\sigma)=\min\{(d-2)/(d+2),(1-\sigma)(d-2)/d\}$ is available.
   In $d=3$ the true $L^2$ slope exponent of $\|Z^{\infty,(v)}-Z^\infty\|_2$ is at most $1/2$ (rigorous lower bound
   above), so $1/3$ is not sharp either.
4. **Conventions that matter.** (i) The backward drifted kernel "with $p$ replaced by $p^{(a)}$" corresponds to the path
   $y-(t-r)a+\hat B_{t-r}$ (forward-in-time velocity $+a$); with this convention the tilt in M1 is $+v$ on both factors.
   (ii) $\delta$ is defined through the bridge-normalized $\mathcal W=Z/p_{t-s}(y-x)$; all statements are about
   $\mathcal W$.
5. **Ingredients worth checking in an audit** (all proved above): Lemma 8 (largest-gap factorization of the bridge,
   which is where (A)'s geometric decay absorbs the $(k+1)^{d/2}$ pinning cost); the exact density
   $\psi=p_{T-2\ell}(B_{T-\ell}-B_\ell)/p_T(0)$ of the bridge on $[0,\ell]\cup[T-\ell,T]$ relative to the product of
   forward and backward Brownian motions; and the Hölder step in M1 Step 3, which uses only $p<1/\varrho$ (each Hölder
   application involves a single exponential factor, never $e^{2\beta^2I}$).
6. **Not used:** positivity of $Z$, Chapman–Kolmogorov for the chaos-defined $Z$, or anything beyond (A); the
   L²-region remark of the task (that (A) holds for $\beta^2<\beta^2_{L^2}$) was not needed.

## 7. Final verdicts

* **M1: VALID**, exponent $(d-2)/(d+2)$ (as claimed), uniform in $x,y$.
* **M2: VALID**, with $\langle|\delta|\rangle\le C_F(t-s)^{-(d-2)/(d+2)}+C(|y-x|/(t-s))^{(d-2)/d}$ for $|y-x|\le t-s$
  (which implies the claimed $(d-2)/(2(d-1))$ form), $\theta(\sigma)=\min\{\frac{d-2}{d+2},(1-\sigma)\frac{d-2}d\}$, and the
  strong form $\lim_{\varepsilon\to0}\limsup_{T}\sup_{|x-y|\le\varepsilon T}\langle|\delta|\rangle=0$.
* **M3: VALID for $\beta\ne0$** (false as literally stated at $\beta=0$): $\langle|\delta^{x+vT,s+T}_{x,s}|\rangle\to
  c_\infty(v)=E|F_1G_1-F_2G_2|>0$ (independent pairs, see §4), at rate $T^{-(d-2)/(d+2)}$ uniformly in $v$.

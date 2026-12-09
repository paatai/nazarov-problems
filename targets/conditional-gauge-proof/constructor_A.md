# Constructor A — N174: probabilistic mechanisms for the reverse Jensen bound (1.10)

Author: Curated by Paata Ivanisvili. Version 2 (complete draft, §0–§9). Nothing here is audited. Notation as in `NOTE.md` §2:
generator $\Delta$ (so $E_x\int_0^{\tau_\Omega}f(X_t)dt=Gf(x)$ with $G$ the Green function of $-\Delta$), $h=G(\cdot,y)$, $P^y_x$ the
$h$-process, $Y=\int_0^\zeta q(X_t)dt$, $m=E^y_xY$, $u_y=E^y_\cdot[e^Y]$ (conditional gauge), $g=E_\cdot[e^{\int_0^{\tau}q}]$,
$\theta=\sup Gq$, $M_y=\sup_xE^y_xY$, $M=\sup_yM_y$. (S) is the target $E^y_x[e^Y]\le e^{Cm}$.

## 0. Summary (tags)
* **R (renewal lemma)** [proved, §2]: $E^y_x[e^Y]=1+E^y_x\int_0^\zeta q(X_t)u_y(X_t)dt$. Hence $E^y_x[e^Y]\le\exp(m\sup u_y)$ and
  $E^y_x[Y^k]\le k!\,m\,M_y^{k-1}$. The "small $m$" issue disappears as soon as the conditional gauge is bounded; in the bounded
  regime $M<\infty$, (S) is *equivalent* to a uniform bound on the conditional gauge ($C\le\sup u$, $\sup u\le e^{CM}$).
* **K$'$** [proved, §2.3]: conditional Kato smallness $M<1$ $\Rightarrow$ (S) with $C=(1-M)^{-1}$, on any domain. On $\mathbb R^n$,
  $n\ge3$: $\theta<2^{2-n}$ suffices, $C=(1-2^{n-2}\theta)^{-1}$ ($n=3$: $\theta<1/2$).
* **Q** [proved, citing CGT, §2.4]: (S) with a $q$-dependent constant for Kato-class $q$ with $\|T\|<1$ on bounded Lipschitz
  domains; for constant potentials $q=c1_\Omega$, $c<\lambda_1$, the constant depends only on $(\Omega,\|T\|)$.
* **Kelvin** [proved, §3]: on $\mathbb R^n$ ($n\ge3$) the conditioned problem is exactly the unconditioned one for the Kelvin
  transform $q^*$ of $q$: $E^y_x[Y^k]=E_{x^*}[(\int_0^\infty q^*(B_s)ds)^k]$ for all $k$, $\|T_{q^*}\|=\|T_q\|$, $Gq^*(x^*)=m$;
  so (S) on $\mathbb R^n$ is equivalent to FNV Thm 3.1 (unconditioned gauge) for the Newtonian kernel.
* **Average / reduction** [proved, §4]: $\int\mathcal G(y,z)\nu(dz)\le\|G\nu\|_\infty\,g(y)$; spherical means of $u_y$ around $y$ are
  $\le g(y)\le(1-\theta)^{-1}$ for every $\theta<1$; and on $\mathbb R^n$ the interior conditional gauge is bounded by
  $2^{n-2}(1-\theta)^{-1}$ times the boundary conditional gauge of the ball $B(x,|x-y|/2)$ from its centre.
* **Energy form of $\|T\|<1$** [proved, §5]: $\|T\|<1$ $\iff$ $\langle\mu,\mathcal G\mu\rangle\le C\langle\mu,G\mu\rangle$ for all
  $\mu\ge0$, with $C=(1-\|T\|)^{-1}$; and the Doob-transform reading (Schur test).
* **Examples** [proved / numerical, §6]: on $\mathbb R^3$, $M>\theta$ occurs ($M/\theta\ge1.26$ for a uniform ball potential,
  numerically), so K$'$ does not cover $\theta<1$; in the half-space (and the ball) Kato smallness $\theta_H\le A_nb$ coexists with
  $M_H=\infty$: the model case on domains with boundary already contains the unbounded regime.
* **Missing lemmas** [§7]: ML1 (boundary conditional gauge of a ball from its centre, uniform under $\theta<1$) gives (S$_\theta$)
  on $\mathbb R^n$ for all $\theta<1$; ML2 (a chain/return lemma) is what the unbounded regime needs.

## 1. Setup and standard identities [proved; standard]
Let $p_t(x,z)$ be the (symmetric) transition density of $X$ killed on leaving $\Omega$; $\int_0^\infty p_tdt=G$. For $y\in\Omega$,
$h=G(\cdot,y)$ is positive, harmonic in $\Omega\setminus\{y\}$ and excessive. The $h$-process has finite-dimensional laws
$$P^y_x(X_{t_1}\in dz_1,\dots,X_{t_k}\in dz_k,\ t_k<\zeta)=p_{t_1}(x,z_1)\cdots p_{t_k-t_{k-1}}(z_{k-1},z_k)\frac{h(z_k)}{h(x)}dz_1\cdots dz_k ,$$
it is a strong Markov process, and $X_{\zeta-}=y$ a.s. (Doob; Chung–Zhao 1995). For $f\ge0$, by Tonelli,
$$E^y_x\int_0^\zeta f(X_t)dt=\int_0^\infty\!\!\int p_t(x,z)f(z)\frac{h(z)}{h(x)}dz\,dt=\frac{1}{G(x,y)}\int G(x,z)f(z)G(z,y)\,dz. \tag{1.1}$$
**Kac.** $Y^k=k!\int_{0<t_1<\dots<t_k<\zeta}\prod q(X_{t_i})dt$; the $k$-point formula and the substitution $s_i=t_i-t_{i-1}$ give
$E^y_x[Y^k]=k!\,G_{k+1}(x,y)/G(x,y)$, hence $E^y_x[e^Y]=\mathcal G(x,y)/G(x,y)$ (FNV (1.9)) and $m=G_2(x,y)/G(x,y)$.
Jensen gives $\mathcal G\ge Ge^{G_2/G}$.

## 2. The renewal lemma and the bounded regime
### 2.1 Lemma R [proved]
For $x\ne y$: $\displaystyle E^y_x[e^Y]=1+E^y_x\int_0^\zeta q(X_t)\,u_y(X_t)\,dt$, and for $k\ge1$, with $\phi_k(z):=E^y_z[Y^k]/k!$,
$\phi_k(x)=E^y_x\int_0^\zeta q(X_t)\phi_{k-1}(X_t)dt$.

*Proof.* Put $R_t=\int_t^\zeta q(X_s)ds$. Pathwise, $t\mapsto e^{R_t}$ is absolutely continuous on $[0,\zeta]$ when $Y<\infty$, with
derivative $-q(X_t)e^{R_t}$, so $e^Y=1+\int_0^\zeta q(X_t)e^{R_t}dt$; if $Y=\infty$ both sides are $\infty$. On $\{t<\zeta\}$,
$R_t=Y\circ\theta_t$, and by the Markov property of $P^y$ at the fixed time $t$,
$E^y_x[q(X_t)e^{R_t}1_{t<\zeta}]=E^y_x[q(X_t)u_y(X_t)1_{t<\zeta}]$. Integrate in $t$ (Tonelli). Same with
$Y^k/k!=\int_0^\zeta q(X_t)R_t^{k-1}/(k-1)!\,dt$. $\square$

### 2.2 Corollary (small $m$; bounded regime) [proved]
(a) $E^y_x[e^Y]\le1+m\,\Gamma_y\le e^{m\Gamma_y}$, $\Gamma_y:=\sup_zu_y(z)$.
(b) $E^y_x[Y^k]\le k!\,m\,M_y^{k-1}$ (induction: $\sup\phi_1=M_y$, $\phi_k\le m\sup\phi_{k-1}$ pointwise with $m=\phi_1$).
(c) If (S) holds with constant $C$ for all $x$ (fixed $y$) then $\Gamma_y\le e^{CM_y}$. Hence when $M<\infty$:
(S) for all $x,y$ $\iff$ $\Gamma:=\sup_y\Gamma_y<\infty$, with best constants related by $C\le\Gamma\le e^{CM}$.

So the obstacle "for small means one needs $E[e^Y]-1\lesssim EY$" is not an obstacle: it is automatic, *with linear dependence on
$m$*, from boundedness of the conditional gauge. The moment bound (b) is of the requested form $j!C^j\,m$ (better than
$j!C^j(m+m^j)$) but only useful when $M_y<1$.

### 2.3 Theorem K$'$ [proved]
If $M=\sup_{x,y}G_2(x,y)/G(x,y)<1$ then for all $x\ne y$: $E^y_x[e^Y]\le1+\frac{m}{1-M}\le e^{m/(1-M)}$.
*Proof.* Sum 2.2(b): $\sum_{k\ge0}E[Y^k]/k!\le1+\sum_{k\ge1}mM^{k-1}$. (Equivalently: Khasminskii for $P^y$ gives
$\Gamma\le(1-M)^{-1}$, then 2.2(a).) $\square$

*Application to $\mathbb R^n$, $n\ge3$* ($G=c_n|x-y|^{2-n}$). Since $|x-y|^{n-2}\le(|x-z|+|z-y|)^{n-2}\le2^{n-3}(|x-z|^{n-2}+|z-y|^{n-2})$
(convexity of $t^{n-2}$, $n\ge3$),
$$\frac{G(x,z)G(z,y)}{G(x,y)}\le2^{n-3}\big(G(x,z)+G(z,y)\big),\qquad\text{so}\qquad M\le2^{n-3}\sup_{x,y}(Gq(x)+Gq(y))\le2^{n-2}\theta .\tag{2.1}$$
Hence $\theta<2^{2-n}$ $\Rightarrow$ (S) with $C=(1-2^{n-2}\theta)^{-1}$. For $n=3$ the 3G constant is $1$ (triangle inequality) and
$\theta<1/2$ suffices. The constant $2^{n-3}$ in (2.1) is attained at the midpoint $z=(x+y)/2$.

*Ball / bounded domains.* The 3G inequality for bounded Lipschitz domains is $G_D(x,z)G_D(z,y)/G_D(x,y)\le
c_3(|x-z|^{2-n}+|z-y|^{2-n})$ (with the *free* kernel on the right; a version with $G_D$ on the right is false near the boundary,
cf. §6.2). Thus K$'$ applies when $2c_3\sup_x\int_Dc_n|x-z|^{2-n}q(z)dz<1$; the domain's own Kato norm $\theta_D=\sup G_Dq$
does **not** suffice (§6.2). In FNV's language the natural quantity is $\sup_x G_D(qm)/m$ with the modifier $m$: from the
quasi-metric property of $G_D/(m\otimes m)$ one gets $G_D(x,z)G_D(z,y)/G_D(x,y)\le\kappa(G_D(x,z)\frac{m(z)}{m(x)}+G_D(z,y)\frac{m(z)}{m(y)})$,
so $M\le2\kappa\sup_xG_D(qm)(x)/m(x)$ and K$'$ applies when this is $<1$.

### 2.4 Qualitative (S) from the conditional gauge theorem [proved, citing CGT]
Let $D$ be a bounded Lipschitz domain, $n\ge3$ (or $n=2$ with the logarithmic Kato class), $q\ge0$ in the Kato class, $\|T\|<1$.
Then $\lambda_1(-\Delta-q)\ge(1-\|T\|)\lambda_1(-\Delta)>0$, so $(D,q)$ is gaugeable (gauge theorem), and the CGT
(Zhao 1983; Cranston–Fabes–Zhao 1988; Chung–Zhao 1995) gives $\Gamma(D,q)=\sup_{x,y}u_y(x)<\infty$. By 2.2(a),
$\mathcal G\le G\exp(\Gamma(D,q)\,G_2/G)$. For a constant potential $q=c1_D$ with $c<\lambda_1(D)$ one has $\|T\|=c/\lambda_1(D)$,
so $q$ is a function of $\|T\|$ and $\Gamma=\Gamma(D,\|T\|)$: (S) holds with $C=C(D,\|T\|)$, by a proof whose only analytic inputs
are those of the CGT (3G inequality, Harnack). The dependence of $\Gamma$ on general $q$ (gauge size and Kato modulus) is exactly
what (S) forbids, and $M=\infty$ is excluded here; so §2.4 does not answer the question, it locates it.

## 3. Kelvin transform: on $\mathbb R^n$ the conditioned problem is the unconditioned one [proved]
$n\ge3$, $\Omega=\mathbb R^n$, $G=c_n|x-y|^{2-n}$. Fix $y$; $I(w)=y+(w-y)/|w-y|^2$ (involution of $\mathbb R^n\setminus\{y\}$). Facts:
$|I(a)-I(b)|=|a-b|/(|a-y||b-y|)$; $|\det DI(w)|=|w-y|^{-2n}$. Put $x^*=I(x)$ and
$$q^*(w):=|w-y|^{-4}\,q(I(w))\qquad(\text{so }(q^*)^*=q).$$
**Theorem 3.1.** For all $x\ne y$, $k\ge0$: $E^y_x[Y^k]=E_{x^*}\big[(\int_0^\infty q^*(B_s)ds)^k\big]$, $B$ = Brownian motion (generator
$\Delta$) on $\mathbb R^n$ from $x^*$. Hence $E^y_x[e^{\lambda Y}]=E_{x^*}[e^{\lambda\int_0^\infty q^*(B_s)ds}]$ for all $\lambda\ge0$
and $m=Gq^*(x^*)$. Moreover $\|T_{q^*}\|_{L^2(q^*)}=\|T_q\|_{L^2(q)}$, $M_y=\sup Gq^*$, and $Gq(z)=E^y_{I(z)}[\int_0^\zeta q^*(X_t)dt]$.

*Proof.* Kac for $B$: $E_{x^*}[(\int q^*)^k]/k!=\int G(x^*,w_1)q^*(w_1)G(w_1,w_2)\cdots G(w_{k-1},w_k)q^*(w_k)\,dw$. In §1's formula
$E^y_x[Y^k]/k!=\int G(x,z_1)q(z_1)\cdots G(z_{k-1},z_k)q(z_k)G(z_k,y)\,dz/G(x,y)$ substitute $z_i=I(w_i)$:
$G(z_i,z_{i+1})=G(w_i,w_{i+1})|w_i-y|^{n-2}|w_{i+1}-y|^{n-2}$, $G(x,z_1)=G(x^*,w_1)|x^*-y|^{n-2}|w_1-y|^{n-2}$,
$G(z_k,y)=c_n|w_k-y|^{n-2}$, $G(x,y)=c_n|x^*-y|^{n-2}$, $q(z_i)dz_i=q^*(w_i)|w_i-y|^{4-2n}dw_i$. Each $|w_i-y|$ appears with total
exponent $(n-2)+(n-2)+(4-2n)=0$, and the factors $c_n|x^*-y|^{n-2}$ cancel. For $k=1$ the same computation gives
$G(x,z)G(z,y)q(z)dz/G(x,y)=G(x^*,w)q^*(w)dw$. Exponential moments: sum over $k$ (Tonelli). Norms: $U\varphi(w)=|w-y|^{2-n}\varphi(I(w))$
satisfies $\int(U\varphi)^2q^*dw=\int\varphi^2q\,dz$ and $\langle U\varphi,T_{q^*}U\varphi\rangle_{q^*}=\langle\varphi,T_q\varphi\rangle_q$
(same substitution), so $U$ is unitary $L^2(q)\to L^2(q^*)$ and intertwines the (positive, self-adjoint) $T$'s. The last two
claims are the $k=1$ identity read in both directions ($I$ is an involution). $\square$

(The identity is in fact one of path laws up to a time change: $I(B)$ is the $h$-process run with the clock $\int|B_s-y|^{-4}ds$,
by the Kelvin identity $\Delta(K[u])=|w-y|^{-n-2}(\Delta u)\circ I$, $K[u]=|w-y|^{2-n}u\circ I$. Moments suffice here.)

**Corollary 3.2 (equivalence).** Fix $\rho<1$, $C>0$. TFAE: (i) (S) with constant $C$ for all $q$ with $\|T_q\|\le\rho$ and all
$x\ne y$ in $\mathbb R^n$; (ii) $E_z[e^{\int_0^\infty p(B_s)ds}]\le e^{C\,Gp(z)}$ for all $p\ge0$ with $\|T_p\|\le\rho$ and all $z$
(FNV Thm 3.1, upper bound, for the Newtonian kernel). *Proof:* given $(p,z)$ pick $y\ne z$, put $q=p^*$, $x=I(z)$; then
$q^*=p$, $x^*=z$, $\|T_q\|=\|T_p\|$; apply Thm 3.1; and conversely. $\square$

So on $\mathbb R^n$ the "conditioning" is removable: (S) is a statement about the *unconditioned* gauge. Under the dictionary,
$\theta=\sup Gq$ becomes the conditional Kato norm of $q^*$ for the single pole $y$, and $M_y$ becomes the plain Kato norm of $q^*$.
Hence (S$_\theta$) on $\mathbb R^n$ $\iff$ "a potential which is $\theta$-small ($\theta<1$) for Brownian motion conditioned to hit one
point has a bounded gauge" — a *two-pole* statement (poles $y$ and $\infty$), which is where the 3G constant is lost.
In $n=2$ the analogue is conformal invariance: for simply connected $\Omega$ one may assume $\Omega=\mathbb D$, $y=0$.

## 4. Averaged conditional gauge, and reduction to a boundary conditional gauge
**Lemma 4.1** [proved]. Any domain with Green function; $q\ge0$; $\nu\ge0$ a Borel measure with $\|G\nu\|_\infty<\infty$. Then
$$\int\mathcal G(y,z)\,\nu(dz)\le\|G\nu\|_\infty\;g(y).$$
*Probabilistic proof.* Let $L$ be the PCAF with Revuz measure $\nu$ (exists since $G\nu$ is bounded; $E_zL_\infty=G\nu(z)$), $A_t=\int_0^tq$.
Kac/Revuz: $\int\mathcal G(y,z)\nu(dz)=E_y\int_0^\infty e^{A_t}dL_t$. From $e^{A_t}=1+\int_0^tq(X_s)e^{A_s}ds$ and Fubini,
$\int_0^\infty e^{A_t}dL_t=L_\infty+\int_0^\infty q(X_s)e^{A_s}(L_\infty-L_s)ds$; by the Markov property at $s$,
$E_y[L_\infty-L_s\mid\mathcal F_s]=G\nu(X_s)\le\|G\nu\|_\infty$ on $\{s<\tau\}$, so
$E_y\int e^{A}dL\le\|G\nu\|_\infty(1+E_y\int_0^\tau q(X_s)e^{A_s}ds)=\|G\nu\|_\infty E_ye^{A_\tau}$. (Kernel check:
$\int\mathcal G(y,z)\nu(dz)=\sum_k(Gq)^k(G\nu)(y)\le\|G\nu\|_\infty\sum_k(Gq)^k1(y)$.) $\square$

**Corollary 4.2 (spherical means; every $\theta<1$)** [proved]. $\mathbb R^n$, $n\ge3$, $\theta<1$. For every $y$ and $R>0$,
$$\frac{1}{|S(y,R)|}\int_{S(y,R)}E^y_z[e^Y]\,d\sigma(z)\le g(y)\le\frac1{1-\theta}.$$
*Proof.* Newton: $G\sigma_{y,R}=c_n\min(R,|\cdot-y|)^{2-n}\le c_nR^{2-n}=G(z,y)$ for $z\in S(y,R)$; apply Lemma 4.1, symmetry of
$\mathcal G$, and Khasminskii $g\le(1-\theta)^{-1}$. $\square$ So for the full range $\theta<1$ the conditional gauge is bounded *on
average over every sphere centred at the pole*; what is missing is a pointwise (Harnack-type) step.

**Proposition 4.3 (reduction)** [proved]. $\mathbb R^n$, $n\ge3$, $\theta<1$, $x\ne y$, $r=|x-y|/2$, $B=B(x,r)$, $\tau=\tau_B$. Let
$u^B(x,w)=E_x[e^{A_\tau}\mid X_\tau=w]$ (boundary conditional gauge; a version of the conditional expectation, $w\in\partial B$). Then
$$E^y_x[e^Y]\le\frac{2^{n-2}}{1-\theta}\ \operatorname*{ess\,sup}_{w\in\partial B}u^B(x,w).$$
*Proof.* Assume first $q$ bounded with compact support (then $\mathcal G$ is continuous off the diagonal); the general case follows by
monotone convergence $q_j\uparrow q$ (both sides are monotone in $q$; $\theta_j\le\theta$). Since $y\notin\bar B$, the strong Markov
property at $\tau$ applied to $E_x\int_0^\infty e^{A_t}f(X_t)dt$ with $f$ supported near $y$ gives
$\mathcal G(x,y)=E_x[e^{A_\tau}\mathcal G(X_\tau,y)]=\int u^B(x,w)\mathcal G(w,y)\sigma_{x,r}(dw)$ ($X_\tau$ is uniform on
$\partial B$). Bound $u^B$ by its sup and use Lemma 4.1 with $\nu=\sigma_{x,r}$: $\int\mathcal G(y,w)\sigma_{x,r}(dw)\le c_nr^{2-n}g(y)
=2^{n-2}G(x,y)g(y)$. $\square$
By translation/dilation ($q\mapsto\lambda^2q(\lambda\cdot+a)$ preserves $\theta$), the right side only involves the quantity
$$\Lambda(n,\theta):=\sup\Big\{\operatorname*{ess\,sup}_{|w|=1}E_0\big[e^{\int_0^{\tau_{B(0,1)}}q(X_t)dt}\,\big|\,X_\tau=w\big]:\ q\ge0,\ \sup_{\mathbb R^n}Gq\le\theta\Big\}.$$
**Corollary 4.4** [conditional on ML1: $\Lambda(n,\theta)<\infty$]. (S$_\theta$) on $\mathbb R^n$ for every $\theta<1$, with
$C=2^{n-2}\Lambda(n,\theta)/(1-\theta)$ (Prop. 4.3 + Cor. 2.2(a)).
Variant: a scale-invariant Harnack inequality for positive solutions of $(\Delta+q)v=0$ with constant $C_H(n,\theta)$ also suffices:
apply it along a chain of $N(n)$ balls covering $S(y,R)$ inside $\{R/2<|z-y|<2R\}$, where $\mathcal G(\cdot,y)$ is such a solution,
and combine with Cor. 4.2: $u_y\le C_H^{N(n)}(1-\theta)^{-1}$. Conversely, the probabilistic proof of Harnack via
$v(z)=\int K(z,w)u^B(z,w)v(w)\sigma(dw)$, $u^B\ge1$, $K(z,\cdot)/K(z',\cdot)\le3^n$ on $B(z_0,r)\subset B(z_0,2r)$, shows
$C_H\le3^n\sup u^B$: Harnack and ML1 (from points of the half-size ball) are the same kind of statement.

## 5. Probabilistic readings of $\|T\|<1$
**5.1 Doob transform (Schur test)** [proved]. If $\varphi>0$ is excessive (positive superharmonic, finite a.e.) and $G(q\varphi)\le
\rho\varphi$, then $\|T\|\le\rho$ (Schur's test) and, for the Doob $\varphi$-process, $\sup_xE^\varphi_x\int_0^\zeta q=\sup G(q\varphi)/\varphi\le\rho$,
so $\sup_xE^\varphi_x[e^{A_\zeta}]\le(1-\rho)^{-1}$ (Khasminskii). Conversely if $\|T\|<\rho<1$ and $f\ge0$ is bounded with compact
support, $\psi=Gf\in L^2(\omega)$ (trace inequality) and $\varphi=\psi+\rho^{-1}G(qF)$, $F=\sum_k\rho^{-k}T^k\psi\in L^2(\omega)$, is a
Green potential with $G(q\varphi)=\rho(\varphi-\psi)\le\rho\varphi$. So **$\|T\|<1$ iff some Doob transform makes $q$ Khasminskii-small.**
Obstruction: the conditioned process is the transform by $h=G(\cdot,y)$, and a $\varphi$ with $\varphi\asymp G(\cdot,y)$ and
$G(q\varphi)\le\rho\varphi$ exists iff the conditional gauge of $q/\rho$ is bounded — circular.

**5.2 Energy form** [proved]. For every $\mu\ge0$ with $\langle\mu,G\mu\rangle<\infty$:
$$\langle\mu,\mathcal G\mu\rangle\le\frac{\langle\mu,G\mu\rangle}{1-\|T\|};\qquad\text{conversely, if }\langle\mu,\mathcal G\mu\rangle\le C\langle\mu,G\mu\rangle\ \forall\mu\ \text{then}\ \|T\|\le1-\tfrac1C .$$
*Proof.* With $f=G\mu$: $\langle\mu,G(qG)^k\mu\rangle=\langle f,T^{k-1}f\rangle_{L^2(\omega)}$ ($k\ge1$), so
$\langle\mu,\mathcal G\mu\rangle\le\langle\mu,G\mu\rangle+\|f\|^2_\omega/(1-\|T\|)$, and $\|f\|_\omega^2=\int(G\mu)^2q\le\|T\|\int|\nabla G\mu|^2=
\|T\|\langle\mu,G\mu\rangle$. Converse: take $\mu=\varphi\,q\,dx$, $\varphi\ge0$ with $\langle\varphi,T\varphi\rangle\ge(r-\varepsilon)\|\varphi\|^2$,
$r=\|T\|$ (possible since $T$ is positivity preserving); Jensen on the spectral measure gives
$\sum_{k\ge1}\langle\varphi,T^k\varphi\rangle\ge\|\varphi\|^2\frac{r-\varepsilon}{1-r+\varepsilon}$, while $\langle\varphi,T\varphi\rangle\le r\|\varphi\|^2$. $\square$
In path language: $\langle\mu,\mathcal G\mu\rangle=\int\mu(dx)E_x\int_0^\infty e^{A_t}dL^\mu_t$ and $\langle\mu,G\mu\rangle=\int\mu(dx)E_xL^\mu_\infty$:
**$\|T\|<1$ is a symmetric Khasminskii condition** — start and finish both distributed by $\mu$, no supremum over starting points.
FNV use it for $\mu=f\,q\,dx$, $f=(G(x,\cdot)G(\cdot,y))^{1/2}$ (the geometric mean of the occupation densities from $x$ and from $y$;
$f^2/G(x,y)$ is the conditioned occupation density): $\sum_k\langle f,T^kf\rangle\le G_2(x,y)/(1-\|T\|)$.

## 6. Examples
**6.1 $M>\theta$ in $\mathbb R^3$** [numerical]. $q=\lambda1_{B(0,1)}$, $\theta=Gq(0)=\lambda/2$. For $x,y$ on a diameter line,
$M\ge G_2(x,y)/G(x,y)=\frac{\lambda}{4\pi}\int_{B_1}\frac{|x-y|\,dz}{|x-z||z-y|}$. Adaptive quadrature (`code_A/ratio_M_theta.py`,
cylindrical coordinates, scipy `quad`): ratio $G_2/(G\theta)$ for $x=-se_1,y=se_1$: $0.361\,(s=0.1)$, $1.043\,(0.4)$, $1.230\,(0.6)$,
$1.260\,(0.7)$, $1.253\,(0.8)$, $1.1416\,(1.0$; equals $\pi-2$ to 5 digits$)$, $0.636\,(2.0)$; maximum over axis pairs $1.2616$ at
$s\approx0.730$. So $M/\theta\ge1.26$ (3G bound: $\le2$), and for $\theta>0.793$ Khasminskii for $P^y$ fails although $\theta<1$.

**6.2 Domains with boundary: Kato smallness does not give the bounded regime** [proved]. $H=\{z_n>0\}$, $n\ge3$,
$G_H(x,z)=c_n|x-z|^{2-n}\phi(t)$, $t=x_nz_n/|x-z|^2$, $\phi(t)=1-(1+4t)^{-(n-2)/2}$, so $a_n\min(1,t)\le\phi(t)\le b_n\min(1,t)$.
Let $s_k=2^{-k}$, $B_k=B(s_ke_n,s_k/4)$ (disjoint, $\subset H$), $q=b\sum_{k\ge1}s_k^{-2}1_{B_k}$.
(i) $\theta_H=\sup G_Hq\le A_nb$: with $r=|x|$, the term of $B_k$ is $\le1/(32(n-2))$ always (potential of a uniform ball is maximal
at its centre); $\le C x_ns_k^{n-1}|x-s_ke_n|^{-n}\le Cr/s_k$ if $s_k\ge4r$; $\le Cs_k^{n-2}r^{2-n}$ if $s_k\le r/4$; at most 4 values of
$k$ remain; geometric sums give $A_n$. (ii) For $x=\frac{s_K}2e_n$, $y=e_n$ and $z\in B_k$, $k\le K$: $|x-z|\in[s_k/4,2s_k]$,
$G_H(x,z)\ge c\,s_k^{2-n}s_K/s_k$, $G_H(z,y)\ge c\,s_k$, $G_H(x,y)\le Cs_K$, so $G_H(x,z)G_H(z,y)/G_H(x,y)\ge c's_k^{2-n}$ and
$E^y_xY\ge\sum_{k\le K}c's_k^{2-n}\,b\,s_k^{-2}|B_k|=c''bK$. Hence $M_H=\infty$ while $\theta_H\le A_nb$ (and $\|T\|\le A_nb<1$).
The same construction at a boundary point of a ball works (two-sided estimate $G_B\asymp|x-z|^{2-n}\min(1,\delta_x\delta_z/|x-z|^2)$).
Consequences: (a) on the ball/half-space the model case under Kato smallness already lies in the unbounded regime, so the renewal
lemma cannot finish it; (b) the conditional gauge is unbounded there ($u_y(x)\ge e^{m}$), and (S) must be proved as a genuine
"exponential of the mean" bound. Mechanism visible in the example (heuristic, not proved): the conditioned path climbs the chain
$B_K,\dots,B_1$; for $A_j=\{w:w_n\le s_j,|w|\le1\}$ the $h$-transform formula gives
$P^y_z(T_{A_j}<\zeta)=E_z[h(X_{T_{A_j}});T_{A_j}<\tau]/h(z)\le\sup_{A_j}h/h(z)\asymp s_j/s_k$ for $z$ at height $s_k$ (since
$h=G_H(\cdot,y)\asymp w_n$ on $\{|w|\le1,w_n\le1/2\}$); so returns to $B_j$ after passing height $s_k$ are geometrically rare, each
visit costs a factor $\le1+Cb$, which suggests $E[e^Y]\le e^{C'bK}$.

## 7. Missing lemmas (smallest concrete statements found)
**ML1 (model case, full range).** $\Lambda(n,\theta)<\infty$ for all $\theta<1$ (definition in §4). Gives (S$_\theta$) on
$\mathbb R^n$ with $C=2^{n-2}\Lambda/(1-\theta)$ by Cor. 4.4. *Evidence for:* true — FNV (via Thm 3.2 for the ball's modifiable
kernel and a boundary limit $y\to w$) or ground-state transform + Littman–Stampacchia–Weinberger/boundary Harnack; so ML1 is
not at risk, only its *probabilistic proof* is. *Partial:* the boundary 3G inequality for the ball,
$G_B(0,z)K(z,w)/K(0,w)\le c_b(G(0,z)+G(z,w))$, plus Khasminskii proves $\Lambda\le(1-2c_b\theta)^{-1}$ for $\theta<1/(2c_b)$ —
no better than K$'$. *Equivalent forms:* (a) scale-invariant Harnack for $(\Delta+q)v=0$ with $C_H(n,\theta)$, probabilistically;
(b) by Kelvin at $w$: bounded gauge for Brownian motion in a half-space conditioned to stay there (normal part a 3-dimensional Bessel
process), for the transformed potential. *Why hard:* the conditioning to exit at $w$ makes the path cross all scales at $w$, and every
one-step decomposition loses a fixed factor $>1$ (§9).
**ML2 (unbounded regime; needed for balls/half-spaces already under Kato smallness, and for $\|T\|<1$).** A chain/return lemma for
$P^y_x$: decompose the path at the last exits from the Apollonius regions $\{F\le\tau^{2k}\}$, $F=D(x,\cdot)/D(y,\cdot)$ (the
probabilistic version of FNV's future-minimum construction); show that (i) between consecutive last exits the path is dominated
by an *unconditioned* path with endpoint weights $f=(G(x,\cdot)G(\cdot,y))^{1/2}$ up to a factor $\tau^{\beta}$ per mark, and (ii)
the $f$-weighted unconditioned clusters are controlled by the energy form 5.2, $\sum_k\langle f,T^kf\rangle\le G_2/(1-\|T\|)$.
Item (ii) is proved (5.2); item (i) is FNV's pointwise chain estimate, for which no pathwise (stopping-time) version was found.
A weaker necessary statement that a proof would have to contain: $P^y_x(\text{hit }B)\le\exp(C\,m(x,y)-\inf_Bm(\cdot,y))$ for Whitney
balls $B$ (this follows from (S) by Jensen at the hitting time; a direct probabilistic proof of it would be a first step).

## 8. Novelty check (OpenAlex `cites:W2128340447`: 25 records, titles/abstracts screened; the only probabilistic one, an
unrefereed 2026 random-walk preprint, applies FNV Cor. 3.3 analytically; arXiv `all:"conditional gauge"`: 17 records, none
relevant; OpenAlex abstracts of Chen 2002, Chen–Song 2002, Cranston–Fabes–Zhao 1988 read; catalogue openness check of
2026-12-06)
| claim | verdict |
|---|---|
| Lemma R, Cor. 2.2(a)(b) | KNOWN technique (first-step identity $u=1+G^h(qu)$ behind Khasminskii's lemma); the remark that it gives (1.10) with $C=\sup u$ and settles small $m$: NEW AS FAR AS WE CAN TELL, but immediate |
| Cor. 2.2(c) (equivalence in the bounded regime) | NEW AS FAR AS WE CAN TELL (immediate) |
| Thm K$'$, (2.1) | KNOWN in substance (conditional Khasminskii + 3G: Zhao 1983, Chung–Zhao 1995); explicit constant $2^{n-3}$ elementary |
| §2.4 (CGT $\Rightarrow$ (S$_q$); constant potentials) | ingredients KNOWN (CGT); deduction NEW AS FAR AS WE CAN TELL, immediate |
| Thm 3.1 (Kelvin) | Kelvin transform of conditioned Brownian motion and of Schrödinger potentials ($q^*=|w-y|^{-4}q\circ I$) are classical; the consequence Cor. 3.2 ((S) on $\mathbb R^n$ $\iff$ FNV Thm 3.1 for the Newtonian kernel; $\|T\|$ Kelvin-invariant): NEW AS FAR AS WE CAN TELL |
| Lemma 4.1 | KNOWN type (standard Feynman–Kac potential estimate) |
| Cor. 4.2, Prop. 4.3, Cor. 4.4 | NEW AS FAR AS WE CAN TELL |
| 5.1, 5.2 | KNOWN (Schur test; form inequality $-\Delta-q\ge(1-\|T\|)(-\Delta)$); the path reading is a reformulation |
| 6.1 | numerical observation |
| 6.2 | phenomenon KNOWN in spirit (it motivates Chen's classes defined through conditioned occupation measures); the explicit example NEW AS FAR AS WE CAN TELL |
No result above is a probabilistic proof of (S) under $\|T\|<1$, nor of (S$_\theta$) for the full range $\theta<1$.

## 9. Failed attempts [failed]
* One-step decompositions of $P^y_x$ at the hitting time of the bisector, of $S(y,|x-y|/2)$, or at the last exit from
  $B(y,r)$ (via time reversal: the post-exit piece is a Brownian motion from $y$ dominated with factor $2^{n-2}$, the pre-exit piece
  is $P^w_x$ with $w\in S(y,r)$): each returns a conditional gauge between two new points at comparable distance times a factor
  $2^{n-2}/(1-\theta)>1$; no contraction.
* Three-piece decomposition (first hit of the bisector / middle / last exit): the middle piece is $P^{w'}_w$ with $w,w'$ on the
  bisector, of the same difficulty.
* Multi-scale Khasminskii over dyadic shells around $y$ with $\prod(1-\beta_k)^{-1}\le(1-\sum\beta_k)^{-1}$: works if $\beta_k$ are
  the shell contributions *seen from $y$*, but Khasminskii needs suprema over starting points in the shell, which are not small.
* Supermartingale $\exp(Y_t+Cv_y(X_t))$, $v_y=E^y_\cdot Y$: drift $-(C-1)q+C^2|\nabla v_y|^2$, not $\le0$ where $q=0$.
* Ground-state transform $\mathcal G(x,y)=g(x)g(y)G_{g^2}(x,y)$ ($g\in[1,(1-\theta)^{-1}]$, $G_{g^2}$ = Green function of
  $-\nabla\cdot(g^2\nabla)$): reduces (S$_\theta$) on $\mathbb R^n$ to $G_{g^2}\lesssim G$, which needs De Giorgi–Nash–Moser /
  Littman–Stampacchia–Weinberger (analytic); capacity comparison alone gives only weak-$L^{n/(n-2)}$ bounds.
* Pointwise use of Lemma 4.1 with $\nu=G(x,\cdot)q\,dz$: $\|G\nu\|_\infty=\sup_zG_2(z,x)=\infty$.

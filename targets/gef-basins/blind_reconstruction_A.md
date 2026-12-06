# Blind reconstruction A — Theorem A (gradient-flow basins of the GEF)

- Role: blind reconstructor (protocol `targets/ROLES.md`).
- **Level used: 1** (original hypotheses and claimed conclusion only).
- Phase 1 below was written **before** any other file in `targets/gef-basins/` was opened. Material consulted during
  Phase 1: `targets/ROLES.md`; the TeX source of Nazarov–Sodin–Volberg, *Transportation to random zeroes by the gradient
  flow*, GAFA 2007 (`data/src/P037/`, Sections 1, 2, 7, 8, 12); Abreu 2022 (arXiv:2210.06721), only to cross-check the
  numerical values 1/3 and 4/3 (his Theorem 1).
- NSV numbering used below (GAFA numbering = TeX labels): Thm 1.1 = `th.partition`, Thm 1.3 = `th.longcurve`,
  Lemma 7.1 = Hessian formula, Lemma 7.2 = `lemma.16`, Lemma 7.3 = `lemma.17`, Lemmas 2.4/2.6 = `lemma2.4`/`lemma2.6`.

---

## Phase 1 — independent reconstruction

### 0. Outcome

| part | outcome | mechanism |
|---|---|---|
| (A3) | **proved** | Kac–Rice formula for the Gaussian field $G(w)=(T_wf)'(0)$, whose zero set is $\operatorname{Crit}U$ |
| (A1) | **proved** | transversality in finitely many Taylor coefficients: first-variation (Melnikov-type) formula for the splitting of a saddle–saddle connection under polynomial perturbations $f\mapsto f+p$; non-vanishing of that variation for some polynomial via Walsh's approximation theorem; Lebesgue-null bad parameter set; Fubini |
| (A2) | **proved** | mass transport (Lebesgue measure $\leftrightarrow$ saddles; saddles $\leftrightarrow$ maxima) using (A1), (A3) and NSV Thm 1.1 |

No part resisted. The proof uses only the NSV statements listed in §1.4 and the standard theorems listed in §1.5.
Logical structure: (A3) and (A1) are independent of each other; (A2) uses both. The proof of (A1) is purely local
(transversality + Fubini); it does not use the long gradient curve theorem.

### 1. Setting, conventions, cited results

**1.1 Notation.** $f(z)=\sum_{k\ge0}\xi_kz^k/\sqrt{k!}$ with $\xi_k$ i.i.d. standard complex Gaussian (density
$\pi^{-1}e^{-|\zeta|^2}$). A.s. $f$ is entire and $f\not\equiv0$; $\mathbb E f(z)\overline{f(w)}=e^{z\bar w}$. $H$ denotes
the space of entire functions with the topology of locally uniform convergence (a Polish space); $f$ is an $H$-valued
random variable, and every event or random variable below is a function of $f$.

Identify $\mathbb R^2=\mathbb C$; for $a,b\in\mathbb C$ put $\langle a,b\rangle=\operatorname{Re}(a\bar b)$ and
$a\wedge b=\operatorname{Im}(\bar ab)=a_1b_2-a_2b_1$. For real $C^1$ functions, $\nabla u\leftrightarrow
u_x+iu_y=2\partial_{\bar z}u$; for holomorphic $q$, $\nabla\operatorname{Re}q\leftrightarrow\overline{q'}$.

$\Omega_f=\{f\neq0\}$, $U=U_f=\log|f|-\tfrac12|z|^2$ on $\Omega_f$. Then

$$\nabla U=\overline{f'/f}-z,\qquad X:=-\nabla U=z-\overline{f'/f},\qquad \Delta U=-2,\qquad \operatorname{div}X=2\quad\text{on }\Omega_f. \tag{1.1}$$

$\varphi_t=\varphi^f_t$ is the maximal local flow of $\dot Z=X(Z)$ on $\Omega_f$; its orbits are the gradient curves,
oriented in the direction of decreasing $U$. Since $\frac{d}{dt}U(\varphi_tx)=-|\nabla U(\varphi_tx)|^2$:

**(U1)** $U$ is strictly decreasing along every non-constant orbit.

**1.2 Critical points.** For $w\in\Omega_f$ let $\kappa(w)=(f'/f)'(w)$. Since $U_{z\bar z}=-\frac12$ and
$U_{zz}=\frac12\kappa$,
$U(w+h)=U(w)+\langle\nabla U(w),h\rangle+\tfrac12\big(\operatorname{Re}(\kappa(w)h^2)-|h|^2\big)+O(|h|^3)$, so
$\operatorname{Hess}U(w)$ has eigenvalues $-1\pm|\kappa(w)|$ and $\det\operatorname{Hess}U(w)=1-|\kappa(w)|^2$ (NSV
Lemma 7.1). A nondegenerate critical point is a local maximum if $|\kappa|<1$ and a saddle if $|\kappa|>1$; there are no
local minima in $\Omega_f$. At a saddle $s$, $DX(s)=-\operatorname{Hess}U(s)$ has eigenvalues

$$\nu(s)=1+|\kappa(s)|>2,\qquad -\mu(s)=1-|\kappa(s)|<0, \tag{1.2}$$

and at a local maximum both eigenvalues $1\mp|\kappa|$ of $DX$ are positive (a source). **The strict inequality
$\nu(s)>2=\operatorname{div}X$ is the key quantitative input of §3** (it makes the first-variation integral converge at
the source saddle).

**1.3 Translations.** $T_wf(z)=f(z+w)e^{-z\bar w-|w|^2/2}$. NSV Lemma 2.4: $U_{T_wf}(z)=U_f(z+w)$. NSV Lemma 2.6:
$T_wf\overset{d}{=}f$. $T_w:H\to H$ is a homeomorphism. Hence every object built from $U$ (critical points,
separatrices, basins, counts) is translation covariant and its law is translation invariant. For fixed $w$ write
$T_wf(z)=\sum_j\xi^{(w)}_jz^j/\sqrt{j!}$: the $\xi^{(w)}_j$ are i.i.d. standard complex Gaussian and
$(T_wf)^{(j)}(0)=\sqrt{j!}\,\xi^{(w)}_j$. Directly from the definition,

$$T_wf(0)=e^{-\frac{|w|^2}2}f(w),\quad (T_wf)'(0)=e^{-\frac{|w|^2}2}\big(f'(w)-\bar wf(w)\big),\quad
(T_wf)''(0)=e^{-\frac{|w|^2}2}\big(f''-2\bar wf'+\bar w^2f\big)(w). \tag{1.3}$$

Hence $w\in\Omega_f$ is a critical point of $U$ iff $(T_wf)'(0)=0$, and then, using $f'(w)=\bar wf(w)$,

$$\kappa(w)=\frac{f''(w)}{f(w)}-\bar w^2=\frac{(T_wf)''(0)}{T_wf(0)}. \tag{1.4}$$

**1.4 Results cited from NSV** (hypothesis in each case: $f$ is the GEF).

- **[NSV-T1.1]** Almost surely every basin $B(a)$ is bounded by finitely many smooth gradient curves, has area $\pi$, and
  $\mathbb C=\bigcup_{a\in\mathcal Z_f}B(a)$ up to a Lebesgue-null set (countably many smooth curves).
- **[NSV-L7.2]** Almost surely every critical point of $U$ is nondegenerate, and $\operatorname{Crit}U$ has no finite
  accumulation point.
- **[NSV-L7.3]** Almost surely every (maximal) gradient curve $\Gamma$ has a starting point $s(\Gamma)\in\operatorname{Crit}U$
  and a terminating point $t(\Gamma)\in\mathcal Z_f\cup\operatorname{Crit}U$.
- (elementary) Almost surely all zeros of $f$ are simple. [Write $f=\xi_0+h$ with $h$ independent of $\xi_0$ and a.s.
  non-constant; a multiple zero at $w$ forces $h'(w)=0$ and $\xi_0=-h(w)$; the critical values of a non-constant entire
  $h$ form a countable set; Fubini.]

**1.5 Standard theorems cited (with hypotheses).**

**(K) Kac–Rice formula** [Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley 2009,
Thm 6.2 and Thm 6.4 (the latter with a one-point space $W$)]. Let $\mathcal U\subset\mathbb R^d$ be open and
$Z:\mathcal U\to\mathbb R^d$ a Gaussian random field such that (i) a.s. $Z\in C^1(\mathcal U)$; (ii)
$\operatorname{Var}Z(t)$ is nondegenerate for every $t\in\mathcal U$; (iii)
$\mathbb P\{\exists t\in\mathcal U:\ Z(t)=0,\ \det Z'(t)=0\}=0$. Let $Y^t\in\mathbb R^{d'}$ ($t\in\mathcal U$) be random
vectors, jointly measurable in $(\omega,t)$ and a.s. continuous in $t$, such that for each $t$ the family
$\{Z(s)\}_{s\in\mathcal U}\cup\{Y^t\}$ is jointly Gaussian, and let $g:\mathcal U\times\mathbb R^{d'}\to\mathbb R$ be bounded
and continuous. Then for every compact $I\subset\mathcal U$
$$\mathbb E\sum_{t\in I,\ Z(t)=0}g(t,Y^t)=\int_I\mathbb E\big[|\det Z'(t)|\,g(t,Y^t)\,\big|\,Z(t)=0\big]\,p_{Z(t)}(0)\,dt,$$
the conditional expectation being the one given by Gaussian regression.

**(SM) Local invariant manifolds of a hyperbolic saddle, with parameters** [e.g. Hirsch–Pugh–Shub, *Invariant
Manifolds*, LNM 583 (1977); Palis–de Melo, *Geometric Theory of Dynamical Systems* (1982), Ch. 2 §6; equivalently, apply
the $C^r$ centre-unstable / centre-stable manifold theorem to the suspended field $(\dot c,\dot x)=(0,X(c,x))$ at
$(c_*,p_*)$ and intersect with the invariant slices $\{c\}\times\mathbb R^2$]. Let $\mathcal O\subset\mathbb R^k\times\mathbb R^2$
be open, $X\in C^r(\mathcal O;\mathbb R^2)$ with $r\ge1$, $\varphi^c_t$ the flow of $X(c,\cdot)$, and $(c_*,p_*)\in\mathcal O$
with $X(c_*,p_*)=0$ and $D_xX(c_*,p_*)$ having eigenvalues $\lambda_+>0>\lambda_-$. Then there are a neighbourhood $V$ of
$c_*$, numbers $\rho,\delta>0$ and $C^r$ maps $p:V\to\mathbb R^2$, $w^u,w^s:V\times(-\delta,\delta)\to\mathbb R^2$ such that
for every $c\in V$: $p(c_*)=p_*$, $X(c,p(c))=0$; $\sigma\mapsto w^u(c,\sigma)$ is a $C^r$ embedding with
$w^u(c,0)=p(c)$, $\partial_\sigma w^u(c,0)$ an eigenvector of $D_xX(c,p(c))$ for its positive eigenvalue, whose image is
$W^u_\rho(c):=\{y\in B(p(c),\rho):\ \varphi^c_t(y)\in B(p(c),\rho)\ \forall t\le0\}$, and $\varphi^c_t(y)\to p(c)$ as
$t\to-\infty$ for $y\in W^u_\rho(c)$; symmetrically for $w^s$ (negative eigenvalue, $t\ge0$, $t\to+\infty$).

**(W) Walsh's theorem** (1926; a special case of Mergelyan's theorem). If $K\subset\mathbb C$ is a Jordan arc
(homeomorphic image of $[0,1]$), every continuous $\phi:K\to\mathbb C$ is a uniform limit on $K$ of polynomials.

**(D) Descriptive set theory** [Kechris, *Classical Descriptive Set Theory*, Thm 21.10 and §29]. The projection of a
Borel subset of a product of Polish spaces is analytic; analytic sets are universally measurable; universally measurable
sets form a $\sigma$-algebra which is stable under preimages by Borel maps.

**(F) Fubini–Tonelli for complete product measures** [Folland, *Real Analysis*, Thm 2.39]: for $\sigma$-finite $\mu,\nu$
and $F\ge0$ measurable for the completion of $\mu\otimes\nu$, a.e. section is measurable for the completed factor, the
partial integrals are measurable for the completed other factor, and the iterated integrals equal the double integral.

Also used: the implicit function theorem (IFT); continuous / $C^r$ dependence of ODE solutions on initial data and
parameters (for continuity, parameters may lie in a metric space); Lindelöf's property of second countable spaces; an
embedded $C^1$ hypersurface of $\mathbb R^n$ is Lebesgue-null.

**1.6 Separatrices and connections.** Let $s$ be a nondegenerate saddle of $U_f$. By (SM) with $k=0$, the points
$x\neq s$ whose backward orbit converges to $s$ form exactly two orbits, leaving $s$ tangentially to $\pm e^u$ ($e^u$ a
unit eigenvector of $DX(s)$ for $\nu(s)$): the two **descending separatrices** of $s$ (gradient curves starting at $s$).
The points $x\ne s$ whose forward orbit converges to $s$ form exactly two orbits, arriving tangentially to $\pm e^s$: the
two **ascending separatrices** of $s$ (gradient curves terminating at $s$; traversed upwards they end at their starting
point, which is how (A2) phrases "ascending separatrices terminating at $m$"). By (U1): no non-constant orbit has a
local maximum $m$ as forward limit ($U$ would decrease to the strict local maximum value $U(m)$), and no orbit has a zero
as backward limit ($U$ increases backwards). A **saddle–saddle connection** is an orbit $\gamma$ with backward limit a
saddle $s$ and forward limit a saddle $s'$; by (U1) $U(s)>U(s')$, so $s\ne s'$, and $\gamma$ is at the same time a
descending separatrix of $s$ and an ascending separatrix of $s'$.

**1.7 Measurability.** The map $(f,z)\mapsto X_f(z)$ is continuous on the open set $\{(f,z)\in H\times\mathbb C: f(z)\ne0\}$
and locally Lipschitz in $z$, locally uniformly in $f$ (Cauchy estimates). Hence the maximal flow
$(f,t,x)\mapsto\varphi^f_t(x)$ is defined on an open subset of $H\times\mathbb R\times\mathbb C$ and is continuous there, and
the maximal existence times $t_\pm(f,x)$ are lower/upper semicontinuous. Consequently conditions such as "$s$ is a
nondegenerate saddle of $U_f$", "$t_-(f,x)=-\infty$ and $\varphi^f_t(x)\to s$ as $t\to-\infty$ with
$(\varphi^f_tx-s)/|\varphi^f_tx-s|\to\epsilon e^u(s)$" (with $e^u(s)$ normalised by $\arg e^u(s)\in[0,\pi)$), "the
forward limit of $x$ is the zero $a$", or "$\mathcal M_\gamma(z^k)\neq0$" (see (3.1), a limit of continuous truncated
integrals) are Borel conditions on $(f,x,s,a,\dots)$: they are countable Boolean combinations, over rational times and
tolerances, of open and closed conditions. Every event and random variable used below is obtained from such Borel
conditions by existential quantifiers over finitely many points of $\mathbb C$ (projections) followed by countable Boolean
operations; existential quantifiers are only ever applied to Borel conditions. By (D) all of them are universally
measurable. Probabilities and expectations are taken with respect to the completion of $\mathbb P$, and (F) applies.

### 2. Proof of (A3)

Let $G(w)=(T_wf)'(0)=e^{-|w|^2/2}\big(f'(w)-\bar wf(w)\big)$, $w\in\mathbb C$. It is a centred Gaussian field
$\mathbb R^2\to\mathbb R^2$ (its values are linear functionals of the Gaussian process $f$), a.s. $C^\infty$, and
$G(w)\sim N_{\mathbb C}(0,1)$ for every $w$, so $\operatorname{Var}G(w)=\frac12I_2$ is nondegenerate and
$p_{G(w)}(0)=1/\pi$.

*Zeros of $G$.* $G(w)=0$ iff $f'(w)=\bar wf(w)$. If $f(w)\ne0$ this says $w\in\operatorname{Crit}U$; if $f(w)=0$ it forces
$f'(w)=0$, a multiple zero, which a.s. does not occur. So a.s. $\{G=0\}=\operatorname{Crit}U$.

*Jacobian.* Differentiating (1.3),

$$\partial_wG=(T_wf)''(0)+\tfrac{\bar w}{2}G(w),\qquad \partial_{\bar w}G=-T_wf(0)-\tfrac{w}{2}G(w). \tag{2.1}$$

[Indeed $\partial_wG=e^{-|w|^2/2}\big(f''-\bar wf'-\frac{\bar w}2(f'-\bar wf)\big)$ and
$e^{-|w|^2/2}(f''-\bar wf')=(T_wf)''(0)+\bar wG(w)$; and $\partial_{\bar w}G=e^{-|w|^2/2}\big(-f-\frac w2(f'-\bar wf)\big)$.]
For a $C^1$ map $F:\mathbb C\to\mathbb C$, $\det DF=|\partial_wF|^2-|\partial_{\bar w}F|^2$. Hence at a critical point $w$,
by (1.4),

$$\det DG(w)=|(T_wf)''(0)|^2-|T_wf(0)|^2=|T_wf(0)|^2\big(|\kappa(w)|^2-1\big)=-e^{-|w|^2}|f(w)|^2\det\operatorname{Hess}U(w). \tag{2.2}$$

Consequences: (a) by [NSV-L7.2] and the simplicity of zeros, a.s. $\det DG\ne0$ at every zero of $G$, i.e. hypothesis
(iii) of (K) holds; (b) a critical point $w$ is a saddle iff $\det DG(w)>0$ and a local maximum iff $\det DG(w)<0$.

*Conditional law.* For fixed $w$, by (2.1) and §1.3,
$(G,\partial_wG,\partial_{\bar w}G)(w)=\big(\xi_1,\ \sqrt2\,\xi_2+\frac{\bar w}2\xi_1,\ -\xi_0-\frac w2\xi_1\big)$ with
$\xi_j=\xi^{(w)}_j$ i.i.d. $N_{\mathbb C}(0,1)$. Since $(\xi_0,\xi_2)$ is independent of $\xi_1$, the Gaussian-regression
conditional law of $(\partial_wG,\partial_{\bar w}G)(w)$ given $G(w)=0$ is the law of $(\sqrt2\xi_2,-\xi_0)$, and the
conditional law of $\det DG(w)$ is the law of $2Y-X$ with $X=|\xi_0|^2$, $Y=|\xi_2|^2$ i.i.d. $\mathrm{Exp}(1)$ — the same
for every $w$.

*Kac–Rice.* Apply (K) with $Z=G$, $Y^t=(\partial_xG(t),\partial_yG(t))\in\mathbb R^4$ (jointly Gaussian with
$\{G(s)\}_s$, being an a.s. limit of difference quotients), and $g_n(t,y)=\min\big(1,n(\det y)_+\big)$, where $\det y$ is
the determinant of the real $2\times2$ matrix $y$; $g_n$ is bounded and continuous. For compact $I$,
$$\mathbb E\sum_{t\in I,\ G(t)=0}g_n\big(t,DG(t)\big)=\frac{|I|}{\pi}\,\mathbb E\Big[|2Y-X|\min\big(1,n(2Y-X)_+\big)\Big].$$
As $n\to\infty$, $g_n(t,DG(t))\uparrow\mathbf 1\{\det DG(t)>0\}$; monotone convergence on both sides and (b) give
$$\mathbb E\#\{\text{saddles in }I\}=\frac{|I|}{\pi}\,\mathbb E(2Y-X)_+,\qquad
\mathbb E\#\{\text{local maxima in }I\}=\frac{|I|}{\pi}\,\mathbb E(X-2Y)_+$$
(the second with $\min(1,n(\det y)_-)$). For $r\ge0$: $\mathbb P(2Y-X>r)=\mathbb E\,e^{-(X+r)/2}=\frac23e^{-r/2}$ and
$\mathbb P(X-2Y>r)=\mathbb E\,e^{-2Y-r}=\frac13e^{-r}$; hence $\mathbb E(2Y-X)_+=\frac43$ and $\mathbb E(X-2Y)_+=\frac13$.
So the saddles $\Sigma$ and the local maxima $M$ form stationary point processes with intensities

$$\lambda_\Sigma=\frac{4}{3\pi},\qquad \lambda_M=\frac{1}{3\pi}.$$

*Zeros.* With $Z(w)=T_wf(0)=e^{-|w|^2/2}f(w)$: $\partial_wZ=(T_wf)'(0)+\frac{\bar w}2Z$ and $\partial_{\bar w}Z=-\frac w2Z$,
so at a zero $\det DZ=|(T_wf)'(0)|^2=|\xi^{(w)}_1|^2$, independent of $Z(w)=\xi^{(w)}_0$; hypothesis (iii) holds because
zeros are a.s. simple. (K) gives $\mathbb E\#\{\text{zeros in }I\}=|I|\,\mathbb E|\xi_1|^2/\pi=|I|/\pi$.

(Consistency: $\frac1\pi-\frac4{3\pi}+\frac1{3\pi}=0$, the Euler-characteristic balance; the values agree with Abreu 2022,
Thm 1, after his normalisation.) $\qquad\blacksquare$ (A3)

### 3. Proof of (A1)

**3.1 Reduction.** Let $E$ be the event that some gradient curve starts at a saddle and terminates at a saddle, $D$ the
event that $U$ has a degenerate critical point ($\mathbb P(D)=0$ by [NSV-L7.2]), and $E'$ the event that $U$ has a
saddle–saddle connection between nondegenerate saddles. Then $E\subset E'\cup D$, and it suffices to prove
$\mathbb P(E')=0$. Everything in 3.2–3.4 is deterministic.

**3.2 The first-variation (Melnikov) functional of a connection.**

*Lemma 3.0 (exponential approach along an unstable branch).* In the setting of (SM), at a fixed parameter $c$, define
$h$ by $X(c,w^u(c,\sigma))=h(\sigma)\,\partial_\sigma w^u(c,\sigma)$ (possible because the curve is invariant). Then $h$ is
continuous, $h(\sigma)=\lambda_+\sigma+o(\sigma)$, and along the branch $\{w^u(c,\sigma):\sigma>0\}$ the flow is
$\dot\sigma=h(\sigma)$. Consequently, for $\eta\in(0,\lambda_+)$ and $0<\sigma_1<\bar\sigma$ ($\bar\sigma$ small enough),
the time $\tau(\sigma_1)$ needed to go from $w^u(c,\sigma_1)$ to $w^u(c,\bar\sigma)$ satisfies
$\tau(\sigma_1)\le(\lambda_+-\eta)^{-1}\log(\bar\sigma/\sigma_1)$, i.e. $\sigma_1\le\bar\sigma\,e^{-(\lambda_+-\eta)\tau(\sigma_1)}$.

*Proof.* $X(c,w^u(c,\sigma))=D_xX(c,p(c))\big(w^u(c,\sigma)-p(c)\big)+o(\sigma)=\lambda_+\sigma\,\partial_\sigma w^u(c,0)+o(\sigma)$
and $\partial_\sigma w^u(c,\sigma)=\partial_\sigma w^u(c,0)+o(1)$; comparing gives $h(\sigma)=\lambda_+\sigma+o(\sigma)$.
Then $\tau(\sigma_1)=\int_{\sigma_1}^{\bar\sigma}d\sigma/h(\sigma)$ and $h(\sigma)\ge(\lambda_+-\eta)\sigma$ on
$(0,\bar\sigma]$. $\square$

*Definition.* Let $f\in H$ and let $\gamma$ be a saddle–saddle connection of $U_f$ from the nondegenerate saddle $s$ to
the nondegenerate saddle $s'$, parametrised as an orbit: $\gamma(t)=\varphi^f_t(\gamma(0))$, $t\in\mathbb R$. For a
polynomial (or entire function) $p$ put

$$\mathcal M_\gamma(p)=\int_{\mathbb R}e^{-2t}\,\big(\nabla U\wedge\nabla\operatorname{Re}(p/f)\big)(\gamma(t))\,dt. \tag{3.1}$$

*Convergence.* Let $K=\gamma(\mathbb R)\cup\{s,s'\}$, a compact subset of $\Omega_f$. By Lemma 3.0 at $s$ (with
$\lambda_+=\nu(s)>2$ by (1.2), and $\eta\in(0,\nu(s)-2)$), $|\gamma(t)-s|\le Ce^{(\nu(s)-\eta)t}$ for $t\le0$. Since
$|\nabla U(\gamma(t))|\le L|\gamma(t)-s|$ and $\nabla\operatorname{Re}(p/f)$ is bounded on $K$, the integrand of (3.1)
is $O(e^{(\nu(s)-\eta-2)t})$ as $t\to-\infty$ and $O(e^{-2t})$ as $t\to+\infty$: the integral converges absolutely.
Moving the base point from $\gamma(0)$ to $\gamma(t_0)$ multiplies $\mathcal M_\gamma$ by $e^{2t_0}>0$, so the statement
"$\mathcal M_\gamma|_{P_N}\not\equiv0$" does not depend on the base point.

*Complex form.* Along $\gamma$, $\nabla U\leftrightarrow A:=\overline{f'/f}-z=-\gamma'$; with
$\nabla\operatorname{Re}q\leftrightarrow\overline{q'}$ and $a\wedge b=\operatorname{Im}(\bar ab)$ we get
$\nabla U\wedge\nabla\operatorname{Re}q=\operatorname{Im}(\bar A\,\overline{q'})=-\operatorname{Im}(Aq')=\operatorname{Im}(q'\gamma')$.
Hence, with the weight $w(\gamma(t)):=e^{-2t}>0$ on $\gamma$,

$$\mathcal M_\gamma(p)=\operatorname{Im}\int_\gamma w(z)\,(p/f)'(z)\,dz,\qquad
\int_\gamma w\,|dz|=\int_{\mathbb R}e^{-2t}|\nabla U(\gamma(t))|\,dt<\infty. \tag{3.2}$$

**Lemma 3.1 (non-vanishing).** For every connection $\gamma$ as above there is a polynomial $p$ with
$\mathcal M_\gamma(p)\ne0$.

*Proof.* Suppose $\mathcal M_\gamma(p)=0$ for all polynomials $p$.
(i) For entire $h$ with Taylor polynomials $h_m$: $h_m/f\to h/f$ locally uniformly on $\Omega_f$, so
$(h_m/f)'\to(h/f)'$ uniformly on $K$; by (3.2) and dominated convergence, $\operatorname{Im}\int_\gamma w\,(h/f)'\,dz=0$
for every entire $h$.
(ii) Given a polynomial $P$, take a polynomial $Q$ with $Q'=P$ and $h=Qf$; then $(h/f)'=P$, so
$\operatorname{Im}\int_\gamma wP\,dz=0$; with $iP$ in place of $P$ also $\operatorname{Re}\int_\gamma wP\,dz=0$. Thus
$\int_\gamma wP\,dz=0$ for all polynomials $P$.
(iii) $K$ is a Jordan arc: $t\mapsto\gamma(t)$ is injective by (U1) and extends continuously to $[-\infty,+\infty]$ with
distinct end values $s\ne s'$ not on $\gamma(\mathbb R)$. By (W) and dominated convergence ($w\in L^1(|dz|)$),
$\int_\gamma w\phi\,dz=0$ for every $\phi\in C(K)$.
(iv) Let $\tau=\gamma'/|\gamma'|$ (continuous on $\gamma(\mathbb R)$) and $\chi\in C(K)$ with $0\le\chi\le1$, $\chi=0$
near $s,s'$ and $\chi=1$ on $\gamma([-1,1])$. For $\phi=\chi\bar\tau$ we get
$0=\int_\gamma w\chi\,\bar\tau\,\tau\,|dz|=\int_\gamma w\chi\,|dz|>0$, a contradiction. $\square$

**3.3 Polynomial perturbations: the splitting function and its first variation.** Fix $N\ge0$ and $g\in H$. For
$c=(c_0,\dots,c_N)\in\mathbb C^{N+1}\cong\mathbb R^{2N+2}$ put $p_c(z)=\sum_{k\le N}c_kz^k$, $f_c=g+p_c$, $U_c=U_{f_c}$,
$X_c=-\nabla U_c$, with flow $\varphi^c_t$. The map $(c,z)\mapsto X_c(z)=z-\overline{f_c'(z)/f_c(z)}$ is real-analytic
on the open set $\mathcal O=\{(c,z):f_c(z)\ne0\}$, so the flow is real-analytic on its open domain. For
$e\in\mathbb C^{N+1}$ the directional derivatives are

$$\partial_eU_c=\operatorname{Re}(p_e/f_c),\qquad \partial_eX_c=-\nabla\operatorname{Re}(p_e/f_c),\qquad
X_c\wedge\partial_eX_c=\nabla U_c\wedge\nabla\operatorname{Re}(p_e/f_c). \tag{3.3}$$

Let $P_N$ be the polynomials of degree $\le N$, and

$$A_N(g)=\{c\in\mathbb C^{N+1}:\ U_c\text{ has a connection }\gamma\text{ between nondegenerate saddles with }\mathcal M_\gamma|_{P_N}\not\equiv0\}.$$

*Standing notation for Lemmas 3.2–3.3.* Let $c_*\in A_N(g)$, let $\gamma_*$ be a connection of $U_{c_*}$ from $s_*$ to
$s'_*$ with $\mathcal M_{\gamma_*}|_{P_N}\not\equiv0$, $x_*=\gamma_*(0)$, and let $J$ be a compact segment through $x_*$
with unit direction $e_J$ and unit normal $n_J$, transversal to $\gamma_*$: $X_{c_*}(x_*)\wedge e_J\ne0$. Apply (SM) to
$X$ at $(c_*,s_*)$ and at $(c_*,s'_*)$ ($k=2N+2$, $r\ge1$ arbitrary): on a neighbourhood $V_1$ of $c_*$ we obtain the
saddle continuations $s(c),s'(c)$ (by IFT uniqueness these are the only zeros of $X_c$ near $s_*,s'_*$) and $C^1$ maps
$w^u(c,\sigma)$ (at $s(c)$), $w^s(c,\sigma)$ (at $s'(c)$), oriented (replace $\sigma$ by $-\sigma$ if needed) so that
$\gamma_*$ contains $w^u(c_*,\sigma)$ and $w^s(c_*,\sigma)$ for small $\sigma>0$. For $c\in V_1$ let $W^u_+(c)$ be the
orbit of $X_c$ through $w^u(c,\sigma)$, $\sigma>0$ small (the descending separatrix of $s(c)$ continuing $\gamma_*$), and
$W^s_+(c)$ the orbit through $w^s(c,\sigma)$, $\sigma>0$ small (the ascending separatrix of $s'(c)$ continuing
$\gamma_*$). Fix $\bar\sigma\in(0,\delta)$ small, $T^u,T^s>0$ with
$\varphi^{c_*}_{T^u}(w^u(c_*,\bar\sigma))=x_*=\varphi^{c_*}_{-T^s}(w^s(c_*,\bar\sigma))$, and take
$\rho<\frac13\min(|x_*-s_*|,|x_*-s'_*|)$ in (SM).

**Lemma 3.2 (crossing points).** There are $r>0$, a relatively open subsegment $J_0\ni x_*$ of $J$, and $C^1$ maps
$u,v:B(c_*,r)\to J_0$ with $u(c_*)=v(c_*)=x_*$, such that for all $(c,x)\in B(c_*,r)\times J_0$:
$x\in W^u_+(c)\iff x=u(c)$, and $x\in W^s_+(c)\iff x=v(c)$.

*Proof.* (Existence.) $F(c,t):=\langle\varphi^c_t(w^u(c,\bar\sigma))-x_*,n_J\rangle$ is $C^1$ near $(c_*,T^u)$,
$F(c_*,T^u)=0$ and $\partial_tF(c_*,T^u)=\langle X_{c_*}(x_*),n_J\rangle\ne0$ by transversality. By the IFT there are
$r_1,\theta>0$ and a $C^1$ map $\tau^u$ on $B(c_*,r_1)$ such that for $(c,t)\in B(c_*,r_1)\times(T^u-\theta,T^u+\theta)$:
$F(c,t)=0\iff t=\tau^u(c)$. Put $u(c)=\varphi^c_{\tau^u(c)}(w^u(c,\bar\sigma))$: it is $C^1$, lies on the line of $J$
and on $W^u_+(c)$, and is close to $x_*$ when $c$ is close to $c_*$.
(Uniqueness.) If the claim failed for all $r$ and $J_0$, there would be $(c_n,x_n)\to(c_*,x_*)$ with
$x_n\in J\cap W^u_+(c_n)$ and $x_n\ne u(c_n)$. Write $x_n=\varphi^{c_n}_{t_n}(w^u(c_n,\bar\sigma))$, $t_n\in\mathbb R$.
– If $t_n\to-\infty$ along a subsequence: for $t_n\le0$, $x_n\in W^u_\rho(c_n)\subset B(s(c_n),\rho)$, incompatible with
$x_n\to x_*$ and $s(c_n)\to s_*$.
– If $t_n\to+\infty$ along a subsequence: choose $T>T^u$ and $\eta>0$ with
$U_{c_*}\big(\varphi^{c_*}_T(w^u(c_*,\bar\sigma))\big)<U_{c_*}(x_*)-2\eta$ (possible since $U_{c_*}(\gamma_*(t))\downarrow
U_{c_*}(s'_*)<U_{c_*}(x_*)$). By continuity and (U1), for large $n$ with $t_n\ge T$,
$U_{c_n}(x_n)\le U_{c_n}\big(\varphi^{c_n}_T(w^u(c_n,\bar\sigma))\big)<U_{c_*}(x_*)-\eta$, contradicting
$U_{c_n}(x_n)\to U_{c_*}(x_*)$ (joint continuity of $(c,z)\mapsto U_c(z)$ on $\mathcal O$).
– So $(t_n)$ is bounded; along a subsequence $t_n\to\bar t$, and $\varphi^{c_*}_{\bar t}(w^u(c_*,\bar\sigma))=x_*$, whence
$\bar t=T^u$ by (U1). For large $n$, $(c_n,t_n)\in B(c_*,r_1)\times(T^u-\theta,T^u+\theta)$ and $F(c_n,t_n)=0$ (as
$x_n\in J$), so $t_n=\tau^u(c_n)$ and $x_n=u(c_n)$: contradiction.
The statement for $v$ is proved identically with $F^s(c,t)=\langle\varphi^c_{-t}(w^s(c,\bar\sigma))-x_*,n_J\rangle$: in the
uniqueness step, $x_n=\varphi^{c_n}_{t_n}(w^s(c_n,\bar\sigma))$ with $t_n\to+\infty$ is excluded by
$W^s_\rho(c_n)\subset B(s'(c_n),\rho)$, $t_n\to-\infty$ is excluded by (U1) since $U_{c_*}$ increases backwards along
$\gamma_*$ to $U_{c_*}(s_*)>U_{c_*}(x_*)$, and bounded $t_n$ is handled by IFT uniqueness. Finally shrink $r$ so that
$u,v$ take values in $J_0$. $\square$

**Lemma 3.3 (first variation of the splitting).** Let $D(c)=\langle u(c)-v(c),e_J\rangle$ on $B(c_*,r)$ (so
$u-v=D\,e_J$). Then $D\in C^1$, and for every $e\in\mathbb C^{N+1}$

$$\big(X_{c_*}(x_*)\wedge e_J\big)\,dD(c_*)[e]=\mathcal M_{\gamma_*}(p_e).$$

In particular $dD(c_*)\ne0$.

*Proof.* Write $X=X_{c_*}$, $\partial$ for the derivative in the direction $e$ at $c=c_*$, and
$\Theta(t):=e^{-2t}\big(X\wedge\partial X_c\big)(\gamma_*(t))$; by (3.3), $\Theta$ is the integrand of (3.1) for
$\gamma=\gamma_*$, $p=p_e$. Let $x(t,c)$ be a $C^1$ family of solutions of $\dot x=X_c(x)$ with
$x(t,c_*)=\gamma_*(t-t_0)$. Then $\xi(t):=\partial x(t,c)$ solves $\dot\xi=DX(x)\xi+\partial X_c(x)$, and by the identity
$(Ba)\wedge b+a\wedge(Bb)=(\operatorname{tr}B)\,a\wedge b$ ($B$ a real $2\times2$ matrix) together with
$\frac{d}{dt}X(x)=DX(x)X(x)$ and $\operatorname{tr}DX=\operatorname{div}X=2$, the function $m(t)=X(x(t,c_*))\wedge\xi(t)$
satisfies

$$\dot m=2m+(X\wedge\partial X_c)(x(t,c_*)),\qquad\text{i.e.}\qquad
\frac{d}{dt}\big(e^{-2t}m(t)\big)=e^{-2t}(X\wedge\partial X_c)(x(t,c_*)). \tag{3.4}$$

*Unstable side.* For $\sigma_1\in(0,\bar\sigma]$ let $T_1=T_1(\sigma_1)$ satisfy $\varphi^{c_*}_{T_1}(w^u(c_*,\sigma_1))=x_*$,
and let $u_{\sigma_1}(c)=\varphi^c_{\tau_{\sigma_1}(c)}(w^u(c,\sigma_1))$ be the crossing point built as in Lemma 3.2 from
$w^u(c,\sigma_1)$ ($\tau_{\sigma_1}(c_*)=T_1$). Since $u_{\sigma_1}(c)\in W^u_+(c)\cap J_0$ for $c$ near $c_*$, the
uniqueness part of Lemma 3.2 gives $u_{\sigma_1}=u$ near $c_*$. Take $x(t,c)=\varphi^c_t(w^u(c,\sigma_1))$ (so
$x(t,c_*)=\gamma_*(t-T_1)$). Then $\partial u=\xi(T_1)+X(x_*)\,\partial\tau_{\sigma_1}$, hence
$X(x_*)\wedge\partial u=m(T_1)$. Integrating (3.4) over $[0,T_1]$ and substituting $t\mapsto t+T_1$,
$$X(x_*)\wedge\partial u=e^{2T_1}m(0)+\int_{-T_1}^{0}\Theta(t)\,dt,\qquad m(0)=X\big(w^u(c_*,\sigma_1)\big)\wedge\partial w^u(c,\sigma_1).$$
Here $|m(0)|\le C\sigma_1$ ($X$ is Lipschitz near $s_*$ and vanishes there; $\partial w^u(c,\sigma)$ is bounded for
$|\sigma|\le\bar\sigma$ because $w^u\in C^1$), and by Lemma 3.0 (with $\lambda_+=\nu(s_*)>2$, $0<\eta<\nu(s_*)-2$)
$\sigma_1\le Ce^{-(\nu(s_*)-\eta)T_1}$. Hence $e^{2T_1}|m(0)|\le Ce^{(2-\nu(s_*)+\eta)T_1}\to0$ as $\sigma_1\to0$ (then
$T_1\to\infty$). The left side does not depend on $\sigma_1$, so $X(x_*)\wedge\partial u=\int_{-\infty}^0\Theta\,dt$.

*Stable side.* With $x(t,c)=\varphi^c_t(w^s(c,\sigma_2))$ and $\varphi^{c_*}_{-T_2}(w^s(c_*,\sigma_2))=x_*$ (so
$x(t,c_*)=\gamma_*(t+T_2)$) and $v=v_{\sigma_2}$ near $c_*$: $\partial v=\xi(-T_2)-X(x_*)\partial\tau^s_{\sigma_2}$, so
$X(x_*)\wedge\partial v=m(-T_2)$, and integrating (3.4) over $[-T_2,0]$,
$X(x_*)\wedge\partial v=e^{-2T_2}m(0)-\int_0^{T_2}\Theta\,dt$ with $m(0)$ bounded; letting $\sigma_2\to0$
($T_2\to\infty$), $X(x_*)\wedge\partial v=-\int_0^\infty\Theta\,dt$.

Subtracting, $X(x_*)\wedge(\partial u-\partial v)=\int_{\mathbb R}\Theta\,dt=\mathcal M_{\gamma_*}(p_e)$, and
$\partial u-\partial v=dD(c_*)[e]\,e_J$. Since $\mathcal M_{\gamma_*}(p_e)\ne0$ for some $e$ and
$X(x_*)\wedge e_J\ne0$, $dD(c_*)\ne0$. $\square$

**3.4 The bad parameter set is null.**

**Lemma 3.4.** For every $N\ge0$ and every $g\in H$, $A_N(g)$ is Lebesgue-null in $\mathbb C^{N+1}$.

*Proof.* *Index set.* A *saddle branch* over an open ball $V\subset\mathbb C^{N+1}$ is a continuous map $s:V\to\mathbb C$
such that for all $c\in V$, $(c,s(c))\in\mathcal O$ and $s(c)$ is a nondegenerate saddle of $U_c$. Two saddle branches
over $V$ that agree at one point agree on $V$ (the coincidence set is closed, and open by IFT uniqueness; $V$ is
connected). Hence the branches over $V$ inject into the set of nondegenerate saddles of $U_{c_V}$ ($c_V$ the centre of
$V$), which is discrete in $\Omega_{f_{c_V}}$, hence countable. For a branch $s$, the unstable eigenline of
$DX_c(s(c))$ depends continuously on $c$; as $V$ is contractible it has a continuous unit section $e^u_s(c)$, fixed by
requiring $\arg e^u_s(c_V)\in[0,\pi)$; likewise a stable section $e^s_s(c)$. Let $\mathcal I$ be the set of tuples
$\iota=(V,s,s',\epsilon,\epsilon',J)$ with $V$ a ball with rational centre and radius, $s,s'$ saddle branches over $V$,
$\epsilon,\epsilon'\in\{\pm1\}$, and $J$ a compact segment with endpoints in $\mathbb Q+i\mathbb Q$. $\mathcal I$ is
countable. For $\iota\in\mathcal I$ and $c\in V$ let $W^u_\epsilon(c)$ be the descending separatrix of $s(c)$ leaving
$s(c)$ tangentially to $\epsilon e^u_s(c)$, and $W^s_{\epsilon'}(c)$ the ascending separatrix of $s'(c)$ arriving
tangentially to $\epsilon'e^s_{s'}(c)$, and put
$$I_\iota=\big\{(c,x)\in V\times J:\ x\in W^u_\epsilon(c)\cap W^s_{\epsilon'}(c),\ X_c(x)\wedge e_J\ne0,\ \mathcal M_{\gamma_{c,x}}|_{P_N}\not\equiv0\big\},$$
where $\gamma_{c,x}$ is the orbit of $X_c$ through $x$ (a connection from $s(c)$ to $s'(c)$).

*Claim 1: $A_N(g)\subset\bigcup_{\iota}\pi(I_\iota)$, $\pi(c,x)=c$.* Let $c\in A_N(g)$ with connection $\gamma$ from $a$ to
$b$ and $\mathcal M_\gamma|_{P_N}\not\equiv0$. By the IFT, $a,b$ continue as saddle branches over some $B(c,r_0)$; pick
a rational ball $V$ with $c\in V\subset B(c,r_0)$ and restrict the branches to $V$. Choose $\epsilon,\epsilon'$ with
$\gamma=W^u_\epsilon(c)=W^s_{\epsilon'}(c)$. Choose $y\in\gamma$ with unit normal $n$; for small $\eta>0$ and rational
points $q_\pm$ close enough to $y\pm\eta n$, the segment $J=[q_-,q_+]$ crosses $\gamma$ (intermediate value theorem)
at a point $x$ close to $y$, transversally (continuity). Then $(c,x)\in I_\iota$.

*Claim 2: each $\pi(I_\iota)$ is null.* Let $(c_*,x_*)\in I_\iota$ and $\gamma_*=\gamma_{c_*,x_*}$. We are in the
standing notation of 3.3 with $s_*=s(c_*)$, $s'_*=s'(c_*)$ (by IFT uniqueness the (SM) continuations coincide with
$s(\cdot),s'(\cdot)$ near $c_*$). Since $\partial_\sigma w^u(c,0)$ and $\epsilon e^u_s(c)$ are continuous non-vanishing
vectors in the same line, and positively proportional at $c_*$ (because $\gamma_*=W^u_\epsilon(c_*)$ contains
$w^u(c_*,\sigma)$, $\sigma>0$), they are positively proportional for $c$ near $c_*$; hence $W^u_+(c)=W^u_\epsilon(c)$ near
$c_*$, and likewise $W^s_+(c)=W^s_{\epsilon'}(c)$. By Lemma 3.2, for $(c,x)\in O:=B(c_*,r)\times J_0$,
$(c,x)\in I_\iota$ implies $x=u(c)=v(c)$, i.e. $D(c)=0$. By Lemma 3.3 and the IFT, after shrinking $r$,
$\{c\in B(c_*,r):D(c)=0\}$ is an embedded $C^1$ hypersurface, hence null. Thus every point of $I_\iota$ has a
neighbourhood $O$ in $V\times J$ with $\pi(I_\iota\cap O)$ null; by Lindelöf countably many such $O$ cover $I_\iota$, so
$\pi(I_\iota)$ is null. Claims 1–2 and the countability of $\mathcal I$ prove the lemma. $\square$

**3.5 Conclusion of (A1).** For $N\ge0$ let
$E_N=\{f\in H:\ U_f$ has a connection $\gamma$ between nondegenerate saddles with $\mathcal M_\gamma|_{P_N}\not\equiv0\}$.
By Lemma 3.1, $E'=\bigcup_NE_N$. Each $E_N$ is the projection to $H$ of the Borel set of $(f,x,s,s')$ such that $s,s'$
are nondegenerate saddles of $U_f$, $t_\pm(f,x)=\pm\infty$, $\varphi^f_t(x)\to s$ ($t\to-\infty$), $\varphi^f_t(x)\to s'$
($t\to+\infty$), and $\mathcal M(f,x,az^k)\ne0$ for some $k\le N$, $a\in\{1,i\}$ ($\mathcal M$ is real-linear in $p$);
by §1.7 and (D), $E_N$ is analytic.

Write $f=\sum_{k\le N}\xi_kz^k/\sqrt{k!}+g_N$, where $g_N=\sum_{k>N}\xi_kz^k/\sqrt{k!}$ is independent of
$\xi^{(N)}=(\xi_0,\dots,\xi_N)$, whose law $\gamma_N$ has a density on $\mathbb C^{N+1}$. With
$L(\xi)=(\xi_k/\sqrt{k!})_{k\le N}$ (a linear isomorphism) and the continuous map $\Psi(g,\xi)=g+p_{L(\xi)}$, the set
$\Psi^{-1}(E_N)$ is analytic, hence measurable for the completion of $\mathrm{law}(g_N)\otimes\gamma_N$, and by (F)
$$\mathbb P(f\in E_N)=\int_H\gamma_N\big(\{\xi:\ g+p_{L(\xi)}\in E_N\}\big)\,d\,\mathrm{law}(g_N)(g)
=\int_H\gamma_N\big(L^{-1}(A_N(g))\big)\,d\,\mathrm{law}(g_N)(g)=0$$
by Lemma 3.4. Hence $\mathbb P(E')\le\sum_N\mathbb P(E_N)=0$ and $\mathbb P(E)\le\mathbb P(E')+\mathbb P(D)=0$.
$\qquad\blacksquare$ (A1)

*Remark.* Of the GEF, §3 uses only: the first $N+1$ coefficients have, conditionally on the others, an absolutely
continuous law on $\mathbb C^{N+1}$ (for every $N$); and $\nu(s)>2=\operatorname{div}X$ at saddles, which holds for every
potential $\log|F|-\frac12|z|^2$ with $F$ entire. It does not use NSV Thm 1.1/1.3.

### 4. Proof of (A2)

Notation: $\mathcal Z$ zeros, $\Sigma$ saddles, $M$ local maxima. For $s\in\Sigma$, $a\in\mathcal Z$, $m\in M$:
$n(s,a)\in\{0,1,2\}$ = number of descending separatrices of $s$ terminating at $a$; $n'(s,m)\in\{0,1,2\}$ = number of
ascending separatrices of $s$ starting at $m$ (i.e. "terminating at $m$" when traversed upwards).
$S(a)=\sum_{s\in\Sigma}n(s,a)$, $\deg(m)=\sum_{s\in\Sigma}n'(s,m)$. For $x\in\bigcup_aB(a)$, $a_x$ is the zero with
$x\in B(a_x)$; by [NSV-T1.1] and translation invariance, a.s. $a_x$ is defined for a.e. $x$, and for each fixed $x$, $a_x$
is a.s. defined.

**Lemma 4.1.** Almost surely, for every saddle $s$: both descending separatrices of $s$ terminate at zeros of $f$, and
both ascending separatrices of $s$ start at local maxima. Hence $\sum_{a}n(s,a)=2=\sum_mn'(s,m)$ for all $s\in\Sigma$.

*Proof.* Work on the full-measure event where [NSV-L7.2], [NSV-L7.3] and (A1) hold. A descending separatrix $\Gamma$ of
$s$ has $t(\Gamma)\in\mathcal Z\cup\operatorname{Crit}U$; it is not a local maximum (§1.6); it is not a saddle by (A1)
(all critical points are nondegenerate, so a critical $t(\Gamma)$ which is not a maximum is a saddle); so
$t(\Gamma)\in\mathcal Z$. An ascending separatrix $\Gamma$ of $s$ has $s(\Gamma)\in\operatorname{Crit}U$, which is not a
saddle by (A1), hence a local maximum. $\square$

**Lemma 4.2 (mass transport on $\mathbb Z^2$-translations).** Suppose that for each realisation, $\tau(A,B)\in[0,\infty]$
($A,B\subset\mathbb C$ Borel) is countably additive in each argument, that each $\tau(A,B)$ is a (completion-)measurable
random variable, and that $\mathbb E\,\tau(A+k,B+k)=\mathbb E\,\tau(A,B)$ for all $k\in\mathbb Z^2$ (identifying
$\mathbb Z^2=\mathbb Z+i\mathbb Z$). Then, for $Q=[0,1)^2$, $\mathbb E\,\tau(Q,\mathbb C)=\mathbb E\,\tau(\mathbb C,Q)$.

*Proof.* By countable additivity and Tonelli,
$\mathbb E\tau(Q,\mathbb C)=\sum_{k}\mathbb E\tau(Q,Q+k)=\sum_k\mathbb E\tau(Q-k,Q)=\mathbb E\tau(\mathbb C,Q)$. $\square$

**Theorem 4.3.** $\mathbb E\,S(a_0)=\frac83$.

*Proof.* Put $\tau(A,B)=\int_A\sum_{s\in\Sigma\cap B}n(s,a_x)\,dx$. It is countably additive in $A$ (integral) and in $B$
(sum of non-negative terms over the countable set $\Sigma$); measurability: for each $j$, the set
$\{(f,x):\sum_{s\in\Sigma\cap B}n(s,a_x)\ge j\}$ is the projection of the Borel set expressing "there are $j$ distinct
pairs $(s_i,\epsilon_i)$ with $s_i\in B$ a nondegenerate saddle and points $y_i$ on the descending separatrix leaving
$s_i$ tangentially to $\epsilon_ie^u(s_i)$ whose forward limit is $a_x$", so it is universally measurable (§1.7, (D)),
and (F) applies. Translation covariance: $\tau_f(A+k,B+k)=\tau_{T_kf}(A,B)$ (the potential of $T_kf$ is $U_f(\cdot+k)$),
and $T_kf\overset d=f$; so Lemma 4.2 applies. Now $\tau(Q,\mathbb C)=\int_QS(a_x)\,dx$, and a.s., by [NSV-T1.1] (basins
disjoint, of area $\pi$, covering $\mathbb C$ up to a null set) and Lemma 4.1,
$$\tau(\mathbb C,Q)=\sum_{s\in\Sigma\cap Q}\int_{\mathbb C}n(s,a_x)\,dx=\sum_{s\in\Sigma\cap Q}\sum_{a\in\mathcal Z}n(s,a)\,|B(a)|=2\pi\,\#(\Sigma\cap Q).$$
By (A3), $\mathbb E\tau(\mathbb C,Q)=2\pi\lambda_\Sigma=\frac83$. On the other hand, by (F) and translation invariance
($S(a_x)(f)=S(a_0)(T_xf)$, $T_xf\overset d=f$), $\mathbb E\tau(Q,\mathbb C)=\int_Q\mathbb E\,S(a_x)\,dx=\mathbb E\,S(a_0)$.
$\square$

**Theorem 4.4.** Let $\mathbb P^0_M$ be the Palm distribution of the stationary point process $M$ (intensity
$\lambda_M=\frac1{3\pi}\in(0,\infty)$ by (A3)):
$\mathbb P^0_M(\cdot)=(\lambda_M|B|)^{-1}\mathbb E\sum_{m\in M\cap B}\mathbf 1\{T_mf\in\cdot\}$ ($0<|B|<\infty$; independent of
$B$). Then $\mathbb E^0_M[\deg(0)]=8$.

*Proof.* Put $\tau(A,B)=\sum_{s\in\Sigma\cap A}\sum_{m\in M\cap B}n'(s,m)$ (countably additive, measurable and covariant as
before). By Lemma 4.1, $\tau(Q,\mathbb C)=2\,\#(\Sigma\cap Q)$, while $\tau(\mathbb C,Q)=\sum_{m\in M\cap Q}\deg(m)$. Lemma
4.2 and (A3) give $\mathbb E\sum_{m\in M\cap Q}\deg(m)=2\lambda_\Sigma=\frac8{3\pi}$. Since $\deg(m)(f)=\deg(0)(T_mf)$,
$\mathbb E^0_M[\deg(0)]=\lambda_M^{-1}\,\mathbb E\sum_{m\in M\cap Q}\deg(m)=\frac{8/(3\pi)}{1/(3\pi)}=8$. $\square$

$\blacksquare$ (A2)

*Remarks.* (1) Transporting from zeros to saddles instead gives $\lambda_{\mathcal Z}\,\mathbb E^0_{\mathcal Z}[S]=2\lambda_\Sigma$,
i.e. the Palm mean $\mathbb E^0_{\mathcal Z}[S(0)]=\frac83$ too; it coincides with $\mathbb E S(a_0)$ because the basin of
$a_0$ is area-biased and all basins have the same area $\pi$. (2) Without (A1) the same transports give only
$\mathbb E S(a_0)\le\frac83$ and $\mathbb E^0_M\deg\le8$. (3) (Sketch, not needed for Theorem A.) NSV's neighbour count $N_z$ (Section 12)
should satisfy $N_z\le\#\{s:n(s,a_z)\ge1\}\le S(a_z)$ under (A1) (a common boundary curve of $B(a_z)$ and $B(a')$ ends at
a saddle whose two descending separatrices go to $a_z$ and $a'$), which would give $\mathbb E N_z\le\frac83$; equality
can fail pathwise (a saddle with both separatrices at $a_z$, or two saddles joining the same pair of basins). Theorem A
is stated for $S$, for which the identity is exact.

### 5. Where the argument could resist (self-assessment)

- The only non-elementary external inputs are (K), (SM) with $C^1$ dependence on parameters, and (W); all are standard
  theorems whose hypotheses were checked above. NSV inputs: Lemma 2.4/2.6 (covariance), Lemma 7.2 (nondegeneracy),
  Lemma 7.3 (start/end points; used only in (A2)), Thm 1.1 (area $\pi$ and covering; used only in (A2)).
- The delicate points of (A1) are: (i) the convergence of the first-variation integral at the source saddle, which needs
  exactly $\nu(s)>2=\operatorname{div}X$ (true for every saddle, by (1.2)); (ii) the need for perturbations of arbitrary
  finite degree — perturbing $\xi_0$ alone gives the functional $\eta\mapsto\operatorname{Im}(\eta\int_\gamma w(1/f)'dz)$,
  which I cannot show to be non-zero for every connection, so a proof using only $\xi_0$ (or a fixed finite set of
  coefficients) would need an extra argument; (iii) organising the bad parameter set as a countable union of $C^1$
  hypersurfaces, done here by indexing saddle branches over rational balls, separatrix sides and rational transversal
  segments, combined with the local uniqueness of crossing points (which relies on (U1) to exclude long excursions);
  (iv) measurability, handled via analytic sets.
- Nothing in the argument was numerical.

---

## Phase 2 — comparison and verdict

- **Level used: 1.**
- **Version compared:** `constructor_A.md`, 62 003 bytes, last modified 2026-12-06 06:20 UTC, SHA-256 prefix
  `4bae3531ff1f0113`. Phase 1 above (§§0–5; SHA-256 prefix `db714a63a3c96c44` before this section was appended) was
  complete before I opened that file, and it was not changed afterwards.
- **Material opened in Phase 2:** `constructor_A.md`. I did not open the other files of `targets/gef-basins/`
  (`constructor_A2.md`, `NOTE.md`, `literature.md`, the `code_*` and other `scratch_*` folders). I re-ran, unmodified, the
  constructor's script `scratch_A/melnikov_check2.py`. To check the constructor's side claims I re-read NSV `section7.tex`
  (Lemmas 7.1–7.3) and Abreu's e-print source (definition (Expectation), Theorem 1 and the sentence after it, eqs. (crit)
  and (Dhess)).

### P2.1 Result

**Verdict: VALID.** Phase 1 proved (A1), (A2) and (A3) independently. `constructor_A.md` proves the same statements with
the same constants, and its arguments are correct; I found no gap.

- For (A3) and (A2) the mechanisms coincide in substance.
- For (A1) the two proofs share the essential ideas: a Melnikov integral with weight \(e^{-2t}\); its convergence from
  \(\lambda_u>2=\operatorname{div}X\); non-vanishing via Walsh/Mergelyan on the connecting arc; and absolute continuity
  of finitely many Taylor coefficients. They differ in how the bad set is organised.

The remarks in P2.6 are presentational; none requires a fix.

### P2.2 Statement-level agreement

| item | Phase 1 | constructor_A.md | agree |
|---|---|---|---|
| orientation, separatrices, \(S(a)\) with multiplicity, \(\deg(m)\), \(a_0\) | §1.6, §4 | §1.3 | yes |
| (A1) no saddle–saddle connection | §3 | Thm A1, §3 | yes |
| (A2) \(\mathbb E\,S(a_0)=8/3\); Palm mean of \(\deg\) over maxima \(=8\) | Thms 4.3, 4.4 | Thm A2, §6.5 | yes |
| (A3) intensities \(1/\pi\), \(4/(3\pi)\), \(1/(3\pi)\) | §2 | Thm A3, §5 | yes |
| each saddle sends 2 separatrices to zeros and 2 to maxima | Lemma 4.1 | Prop. 4.1 | yes |
| Palm mean of \(S\) over zeros \(=8/3\) | §4, Remark (1) | §6.5 ("Equivalently") | yes |

### P2.3 Part-by-part comparison

**(A3).** Both proofs apply the Kac–Rice formula (Azaïs–Wschebor Thms 6.2/6.4) to a Gaussian field whose zero set is a.s.
\(\operatorname{Crit}U\). The constructor uses \(F=f'-\bar zf\); I use \(G(w)=(T_wf)'(0)=e^{-|w|^2/2}F(w)\).

- *Constant Rice density.* With \(G\), the one-point law is \(N_{\mathbb C}(0,1)\) at every \(w\) by construction, so
  constancy is immediate. With \(F\), the constructor proves it from the translation identity
  \(F_f(z+w)=e^{w\bar z+|z|^2/2}F_{T_zf}(w)\), which I re-derived.
- *Saddles versus maxima.* Both find the conditional Jacobian law \(2Y-X\) (\(X,Y\) i.i.d. Exp(1)). Both identify saddles
  by a positive Jacobian: their (5.1) and my (2.2) differ only by the factor \(e^{-|w|^2}\). Both pass to
  \(\mathbf 1\{\det>0\}\) via \(\min(1,k(\det)_+)\) and monotone convergence.
- *Hypotheses.* Both verify the no-degenerate-zero hypothesis with NSV Lemma 7.2 and simplicity of zeros.

The constructor adds a second proof (§5.3) that needs only the unweighted Thm 6.2: \(\mathbb E\,\mathrm{wind}(F|_{\partial
Q_R})=4R^2/\pi\), hence \(\lambda_S-\lambda_M=1/\pi\). I checked:

- \(\partial_s\log F_f(z)=\bar zu+(\sqrt2\xi_2'u-\xi_0'\bar u)/\xi_1'\);
- integrability, from \(\mathbb E|\xi|^{-1}=\sqrt\pi\) and \(\mathbb E|\xi|=\sqrt\pi/2\);
- the random term has mean zero;
- \(\operatorname{Im}\oint_{\partial Q_R}\bar z\,dz=2|Q_R|\).

Phase 1 has no counterpart to this second proof; it confirms the result independently.

**(A1).** Shared skeleton:

1. Reduction to nondegenerate saddles by NSV Lemma 7.2.
2. Localisation by countably many rational data.
3. A splitting function that vanishes exactly at the localised connections.
4. A first-variation formula for the splitting under \(f\mapsto f+(\text{polynomial})\):
   \(X(p)\wedge\delta(\text{splitting})=\int e^{-2t}(X\wedge\delta X)(\gamma(t))\,dt\). The weight comes from
   \(\operatorname{div}X\equiv2\). Convergence at the source saddle comes from \(\lambda_u=\nu(s)>2\) (their (1.1), my
   (1.2)).
5. Non-vanishing for some polynomial direction: the closure of the connection is an arc, so Walsh/Mergelyan applies.
6. Probability zero from absolute continuity of finitely many Taylor coefficients.

The two Melnikov identities are the same formula:

- My integrand \(\nabla U\wedge\nabla\operatorname{Re}(p/f)\) equals their
  \(X\wedge Y=\operatorname{Im}\big(G\overline{(h/f)'}\big)\), since \(X=-\nabla U\) and \(Y=-\nabla\operatorname{Re}(h/f)\).
- My left side \((X(x_*)\wedge e_J)\,dD[e]\) is their \(X(p)\wedge D_h\Delta_\kappa\), with \(\Delta=D\,e_J\).

Differences, each checked:

- *Transversal.* The constructor uses the level set \(\{U=\ell\}\), \(\ell\in\mathbb Q\). This is canonical: uniqueness
  of the crossing point follows at once from strict monotonicity of \(U\) (their Lemma 2.1(a)). I use a rational segment
  \(J\), which needs the three-case uniqueness argument of my Lemma 3.2.
- *Localisation.* The constructor uses types \(\kappa=(D_1,D_2,\ell,e_1,\sigma_1,e_2,\sigma_2)\) defined on all of \(H\),
  which give Borel sets directly. I use saddle branches over rational balls in coefficient space, with signs and segments.
  Both index sets are countable.
- *Boundary term at \(-\infty\).* The constructor writes \(\xi^u\) as a vector tangent to the local unstable graph plus
  \(\partial_t\psi^u\,e_s\). This gives \(|\vartheta_u|\le K|X(\gamma)|\), which together with the exponential bound
  (3.3) kills the boundary term. I start the perturbed orbit at \(w^u(c,\sigma_1)\), bound
  \(|m(0)|\le C\sigma_1\), apply Lemma 3.0, and let \(\sigma_1\to0\), using that the crossing point \(u\) does not depend
  on \(\sigma_1\). The two treatments are equivalent, and both use exactly \(\lambda_u>2\).
- *Non-vanishing.* The constructor approximates \(iG\) by \((h/f)'\) on the arc and gets
  \(M_f(h)\le-A+B\|(h/f)'-iG\|_K<0\) with \(h\in(\mathbb Q+i\mathbb Q)[z]\). I argue by contradiction:
  \(\int_\gamma w\phi\,dz=0\) for all \(\phi\in C(K)\), then take \(\phi=\chi\bar\tau\). The idea is the same: approximate,
  on the arc, a multiple of the conjugate unit tangent (\(iG=-i|X|\bar\tau\); my \(\chi\bar\tau\)). Their version is
  quantitative and needs only a countable family of directions.
- *Null set.* The constructor fixes \((\kappa,h)\). For every \(f\), the parameters \(t\) with
  \(f+th\in C_{\kappa,h}\) are isolated: \(t\mapsto\Delta_\kappa(f+th)\) is a \(\mathbb C\)-valued \(C^1\) function with
  nonzero derivative at its zeros. Tonelli on \(H\times\mathbb R\) and quasi-invariance of the law under \(f\mapsto f+th\)
  finish the argument. I fix \(N\) and the tail \(g\), show that \(A_N(g)\subset\mathbb C^{N+1}\) is locally contained in
  \(C^1\) hypersurfaces, and then use Lindelöf and Fubini over \((\xi_0,\dots,\xi_N)\). Both are correct; theirs is
  lighter, since it handles one real parameter at a time.
- *Invariant manifolds.* The constructor needs (SM3), continuity in the \(C^1\) field (used for Borel measurability), and
  (SM4), \(C^1\) dependence on one real parameter. I need \(C^1\) dependence on finitely many real parameters. These are
  standard and cited from the same sources (Hirsch–Pugh–Shub; Palis–de Melo; the suspension trick).
- *Measurability.* The constructor uses explicit Borel sets: \(C_\kappa\) is relatively closed in the open set
  \(O_\kappa\), and \(D_h\Delta_\kappa\) is a pointwise limit of continuous difference quotients. I use analytic sets,
  universal measurability and the completed Fubini theorem. Both are valid.

Both proofs observe that perturbing \(\xi_0\) alone does not obviously suffice (my §5(ii); their Lemma 3.3 uses polynomial
directions of arbitrary degree). Neither uses the long gradient curve theorem for (A1).

**Global structure of separatrices (my Lemma 4.1, their Prop. 4.1).** The conclusions are the same. I cite NSV Lemma 7.3
(start and end points of every gradient curve) directly. The constructor goes back to NSV Thm 1.3 and argues that it covers
unoriented arcs, which is what bounds ascending curves. This matches NSV's own proof of Lemma 7.3, which uses Thm 1.3 to
show that gradient curves "cannot escape to or come from infinity" (`section7.tex`). Both routes therefore rest on the same
NSV input, used the same way; the constructor's version is more explicit. The remaining steps are identical: zeros are
sinks, no orbit terminates at a maximum, and (A1) excludes saddle endpoints.

**(A2).** Both proofs use mass transport over \(\mathbb Z^2\)-translations.

- *Degree.* The transports are identical: saddles to maxima, with weight \(n'(s,m)\).
- *\(S(a_0)\).* I use a single transport, Lebesgue measure to saddles, with weight \(n(s,a_x)\). The constructor uses
  two. First, Prop. 6.4 transports Lebesgue measure to zeros and shows, via NSV Thm 1.1, that the law seen from \(a_0\) is
  the Palm law of the zeros. Second, zeros are transported to saddles. The composite computation is the same:
  \(\mathbb E\,S(a_0)=\pi\cdot2\lambda_\Sigma=8/3\).

Their Prop. 6.4 is a slightly stronger by-product, which I recorded only as Remark (1).

### P2.4 Checks performed on constructor_A.md

I read the file line by line and found no issue in any of the following:

- Lemma 1.1 (simple zeros).
- Lemmas 2.1–2.4, including the identity \(Aa\wedge b+a\wedge Ab=\operatorname{tr}A\;a\wedge b\).
- Lemma 3.1 (i)–(iv), Steps 1–3; in particular, that \(q(f)\) lies on the selected branch, and that the crossing time is
  unique and continuous.
- Lemma 3.2: the formula for \(Y\); the mixed-partials step; the tangency estimate; \(g'(0)=\lambda_u\); the bound (3.3);
  the stable side; the final subtraction.
- Lemma 3.3: the arc property (via Lemma 2.1(a) and R9); \(A\in(0,\infty)\); the inequality
  \(M_f(h)\le-A+B\|\cdot\|\); the chain of approximations \(P\to Q\to fQ\to T_n\to h\).
- Lemma 3.4.
- §3.5, Steps 1–4: Borel measurability of \(C_{\kappa,h}\); the covering; isolation; Tonelli plus quasi-invariance.
- Prop. 4.1: Borel–Cantelli with outer measure; the last-exit argument; items (i)–(iii).
- §5.1: the covariance \((1-|z-w|^2)e^{z\bar w}\); (5.1); the translation identity; the law at \(0\);
  \(\mathbb P(2E_2-E_0>x)=\frac23e^{-x/2}\).
- §§5.2–5.3 as described above, and the Euler check.
- §6.1, the Palm normalisation.
- Lemma 6.2: points, branches, basins, and item (d).
- Lemma 6.3.
- Prop. 6.4, including covariance via \(T_{a-w}T_w=cT_a\) and phase invariance.
- The arithmetic of Thm A2: \(2\pi\cdot\frac4{3\pi}=\frac83\) and \(2\cdot\frac{4/(3\pi)}{1/(3\pi)}=8\).

### P2.5 Side claims of constructor_A.md, checked against the sources

- *NSV Lemma 7.1 lacks the square.* Confirmed. `section7.tex` prints \(\Delta=1-|(f'/f)'|\), but its proof gives
  \(4(U_{z\bar z}^2-|U_{zz}|^2)=1-|(f'/f)'|^2\), and the proof of Lemma 7.2 uses the square.
- *Abreu's normalisation.* Confirmed. His densities are taken with respect to \(d\nu=dz/\pi\) (definition
  (Expectation)). The sentence right after his Theorem 1, however, states \(\mathbb E\,\mathcal X_{\max}(\Omega)=\frac13|\Omega|\)
  with Lebesgue \(|\Omega|\), which is off by a factor \(\pi\). Read in \(\nu\)-units, his Theorem 1 gives exactly the
  values in (A3).
- *Sign of Abreu's \(D(F)\).* Confirmed. At critical points,
  \(\det D(F)=|\nabla''\nabla'F|^2-|\nabla'\nabla'F|^2=|f|^2(1-|\kappa|^2)\). This is positive at maxima and equals minus
  the Jacobian of \(z\mapsto f'-\bar zf\). As the constructor says, this is harmless.
- *Abreu does not verify Rice hypothesis (iv) or justify the sign restriction.* Consistent with what I read: he writes the
  sign-restricted Kac–Rice integrals directly. I did not check his whole paper for this. Theorem A does not use it.
- *Numerics.*
  - N1, re-run: \(\lambda_u(s_1)=2.100262\) and \(\lambda_s(s_2)=-2.611534\). The relative differences between the
    splitting derivative and the Melnikov integral are \(9.7\cdot10^{-6}\), \(1.85\cdot10^{-5}\) and
    \(2.67\cdot10^{-5}\) for \(h=i,\,iz,\,iz^2\), as reported.
  - N2 (Monte Carlo intensities): not re-run.
  - Both are tagged [numerical], and no proof uses either of them.

### P2.6 Minor remarks (presentational; validity does not depend on them)

1. R7 (SM3), (SM4) is cited only at chapter level; the constructor's §7 says so. The statements are standard, and Phase 1
   cites the same theorems in the same way.
2. Lemma 6.2 is written as a sketch, as the constructor states. I checked each construction and found it correct. An
   alternative that avoids explicit Borel versions is universal measurability of analytic sets, as in my §1.7.
3. Lemma 3.1(i), Step 2: the fact that \(q(f)\) lies on the \(\sigma_1\)-selected branch uses
   \((\psi^u_{X_{f_0}})'(0)=0\) together with (SM3). This is clear but left implicit.
4. §6.5, Remark 1 relies on `NOTE.md` for \(N(a)\le S(a)\). This lies outside Theorem A, and I did not check it (I did
   not open `NOTE.md`). My §4 Remark (3) makes the same observation, as an unproved sketch.

### P2.7 Verdict

**VALID** (level 1). The blind reconstruction succeeded for (A1), (A2) and (A3). It agrees with `constructor_A.md` in the
statements, the constants and the essential mechanisms. The written proof in `constructor_A.md` is correct; I found no gap,
and no fixes are required.

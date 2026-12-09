# Constructor B — N174 / P096-Q1, missing lemma ML1

Status (2026-12-09): ML1 **not proved**. Obtained: four proved structural facts about ML1 (Duhamel–Poisson identity,
localisation to the exit point, scale-summability at the exit point, an exact return bound for the conditioned path), an exact
reformulation of ML1 as an elliptic-measure density bound for the ground-state-transformed operator, a rigorous obstruction to
every scale-by-scale "sup over the sphere" argument, and a **bypass**: (S$_\theta$) on $\mathbb R^n$ for every $\theta<1$ does not
need ML1 — it follows from an interior lemma implied by ML1 (MLB below) whose only known proof is Moser's Harnack inequality for a
uniformly elliptic divergence-form operator with ellipticity ratio $(1-\theta)^{-2}$. No code was written (no numerics).

## 0. Setting (from NOTE §2, constructor_A §4, §7)
$n\ge3$; $X$ Brownian motion with generator $\Delta$; $G(x,z)=c_n|x-z|^{2-n}$, $c_n=((n-2)|S^{n-1}|)^{-1}$; $q\ge0$ with
$\sup_{\mathbb R^n}Gq\le\theta<1$ ("admissible"); $A_t=\int_0^tq(X_s)ds$; $\gamma:=(1-\theta)^{-1}$; $g(x)=E_x e^{A_\infty}$ the free gauge,
$1\le g\le\gamma$ (Khasminskii). $B=B(0,1)$, $\tau=\tau_B$, $\sigma$ = normalised surface measure on $\partial B$,
$K(z,w)=(1-|z|^2)|z-w|^{-n}$ (Poisson kernel w.r.t. $\sigma$; $K(0,\cdot)=1$), $G_B$, $\mathcal G_B=\sum_{k\ge0}G_B(qG_B)^k$ the
Feynman–Kac Green function of $B$, $u^B(x,w)=E_x[e^{A_\tau}\mid X_\tau=w]$, $P^w_x$ the law conditioned on $X_\tau=w$ (Doob transform
by $K(\cdot,w)$).

**ML1.** $\Lambda(n,\theta):=\sup_q\operatorname{ess\,sup}_wu^B(0,w)<\infty$ for every $\theta<1$. (ML1 is *true* — FNV for the ball plus the
boundary 3G bound $E^z_0A\le2c_3\theta$ and a boundary limit — only a probabilistic proof is missing.)

WLOG $q=0$ off $B$ (restriction lowers $Gq$ and does not change $u^B$), and $q$ bounded (monotone limits: every quantity below is
monotone in $q$ and passes to the limit by monotone convergence).

## 1. Results

### B1. Duhamel–Poisson identity [proved]
For $x\in B$, the measure $E_x[e^{A_\tau};X_\tau\in dw]$ has $\sigma$-density
$$P_q(x,w)=K(x,w)+\int_B\mathcal G_B(x,z)\,q(z)\,K(z,w)\,dz,\qquad\text{so}\qquad u^B(0,w)=1+\int_B\mathcal G_B(0,z)q(z)K(z,w)\,dz$$
(this formula is a version of the conditional expectation). Equivalently $u^B(0,w)=1+E^w_0\int_0^\tau q(X_t)\,u_B(0,X_t)\,dt$ with
$u_B(0,z)=\mathcal G_B(0,z)/G_B(0,z)$ (time-reversed form of the renewal identity of constructor_A §2).

*Proof.* $e^{A_\tau}=1+\int_0^\tau q(X_s)e^{A_s}ds$. For bounded Borel $f$ on $\partial B$, Fubini and the Markov property at the fixed
time $s$ on $\{s<\tau\}$ give $E_x[e^{A_\tau}f(X_\tau)]=E_xf(X_\tau)+E_x\int_0^\tau q(X_s)e^{A_s}Hf(X_s)ds$, $Hf(z)=E_zf(X_\tau)=\int
K(z,w)f(w)\sigma(dw)$; the second term is finite because $E_x\int_0^\tau qe^{A_s}ds=E_xe^{A_\tau}-1\le\gamma-1$. Expanding
$e^{A_s}=\sum_kA_s^k/k!$ and iterating the Markov property, $E_x\int_0^\tau F(X_s)e^{A_s}ds=\int\mathcal G_B(x,z)F(z)dz$ for $F\ge0$.
Take $F=qHf$ and use Tonelli. The second form: $\mathcal G_B(0,z)=G_B(0,z)u_B(0,z)$ and $G_B(0,z)K(z,w)/K(0,w)$ is the occupation
density of $P^w_0$. $\square$

### B2. Localisation: only the potential near the exit point matters [proved]
For every $\varepsilon\in(0,2]$,
$$u^B(0,w)\le1+\frac{2\,\theta}{(1-\theta)\,\varepsilon^{n-1}}+\int_{B\cap B(w,\varepsilon)}\mathcal G_B(0,z)q(z)K(z,w)\,dz .$$
In particular $q=0$ on $B(w,\varepsilon)$ implies $u^B(0,w)\le1+2\theta\gamma\varepsilon^{1-n}$, uniformly over admissible $q$.

*Proof.* For $|z-w|\ge\varepsilon$: $K(z,w)\le2(1-|z|)|z-w|^{-n}\le2|z-w|^{1-n}\le2\varepsilon^{1-n}$ (using $1-|z|\le|z-w|$). Split B1
and use $\int_B\mathcal G_B(0,z)q(z)dz=E_0e^{A_\tau}-1\le E_0e^{A_\infty}-1=g(0)-1\le\gamma-1=\theta\gamma$. $\square$

### B3. Scale-summability at the exit point [proved]
Let $r_j=2^{-j}$, $A_j(w)=\{z\in B:r_{j+1}\le|z-w|<r_j\}$, $\theta_j(w)=r_{j+1}^{2-n}\int_{A_j(w)}q$. Then for every $w\in\partial B$
$$\sum_{j\ge0}\theta_j(w)\le2^{n-2}c_n^{-1}\,Gq(w)\le2^{n-2}c_n^{-1}\theta .$$
*Proof.* On $A_j$, $|z-w|<2r_{j+1}$, so $r_{j+1}^{2-n}\le2^{n-2}|z-w|^{2-n}$; sum over $j$ and use $Gq(w)=c_n\int|z-w|^{2-n}q\le\theta$
(the hypothesis holds at every point of $\mathbb R^n$, in particular at $w$). $\square$

First-order term [proved]: $m_w=E^w_0A_\tau=\int G_B(0,z)K(z,w)q(z)dz\le2^n(n-1)\,\theta$. (On $|z|\le\frac12$: $K\le2^n$, $G_B\le G$, so the
part is $\le2^nGq(0)$. On $|z|\ge\frac12$: $G_B(0,z)=c_n(|z|^{2-n}-1)\le c_n(n-2)2^{n-1}(1-|z|)$ by the mean value theorem,
$K\le2(1-|z|)|z-w|^{-n}$ and $(1-|z|)^2\le|z-w|^2$, so $G_BK\le(n-2)2^n\,G(z,w)$ and the part is $\le(n-2)2^nGq(w)$.) *Contrast:* in constructor_A's half-space example 6.2 (Dirichlet kernel small,
free kernel infinite) every scale carries mass $\asymp b$ and the sum diverges; the **free** Kato hypothesis of ML1 is exactly what
makes the scale masses at the exit point summable (a Dini-type condition in scale). This is why ML1 sits in the bounded regime.

### B4. Exact return bound for the conditioned path [proved]
For $z\in B$, $0<|z-w|<r$, and $T_r=\inf\{t:|X_t-w|\ge r\}$: $\;P^w_z(T_r<\tau)\le(|z-w|/r)^n.$

*Proof.* Doob transform: $P^w_z(T_r<\tau)=E_z[K(X_{T_r},w);T_r<\tau]/K(z,w)$. Write $K(\zeta,w)=h_0(\zeta)|\zeta-w|^{-n}$, $h_0=1-|\zeta|^2$; on
$\{|\zeta-w|=r\}$, $K=h_0r^{-n}$. $h_0\ge0$ is superharmonic ($\Delta h_0=-2n$), bounded, $h_0=0$ on $\partial B$, so by optional stopping
$E_z[h_0(X_{T_r});T_r<\tau]\le E_zh_0(X_{T_r\wedge\tau})\le h_0(z)$. Hence $P^w_z(T_r<\tau)\le r^{-n}h_0(z)/K(z,w)=(|z-w|/r)^n$. $\square$

So excursions of the conditioned path back to larger scales are geometrically rare (constant 1, exponent $n$).

### B5. Ground-state (gauge) transform: exact reformulation of ML1 [proved]
Let $P^g_x$ be the Doob transform of the Feynman–Kac semigroup by $g$: $dP^g_x/dP_x|_{\mathcal F_\tau}=e^{A_\tau}g(X_\tau)/g(x)$ (a probability
since $g(x)=E_x[e^{A_\tau}g(X_\tau)]$ by the strong Markov property at $\tau$). Under $P^g_x$, $X$ is the diffusion with generator
$L^g=\Delta+2\nabla\log g\cdot\nabla=g^{-2}\nabla\!\cdot(g^2\nabla)$, i.e. a time change of the symmetric divergence-form diffusion with
conductivity $a=g^2\in[1,\gamma^2]$. With $\omega^x_g$ = law of $X_\tau$ under $P^g_x$ (the elliptic measure of $\nabla\cdot(g^2\nabla)$; time
changes do not alter exit laws) and $\omega^x$ = harmonic measure,
$$u^B(x,w)=\frac{g(x)}{g(w)}\,\frac{d\omega^x_g}{d\omega^x}(w),\qquad\text{hence}\qquad(1-\theta)\,\frac{d\omega^0_g}{d\sigma}\le u^B(0,\cdot)\le\frac1{1-\theta}\,\frac{d\omega^0_g}{d\sigma}.$$
So **ML1 $\iff$ the elliptic measure of $\nabla\cdot(g^2\nabla)$ on the unit ball, seen from the centre, has density $\le\Lambda'(n,\theta)$
with respect to surface measure, uniformly over gauges $g$ of admissible potentials.** Every admissible gauge is
$g=1+G\mu$ with $\mu=qg\ge0$ and $\|G\mu\|_\infty\le\theta\gamma$ (bounded, superharmonic, $\to1$ at infinity); conversely every
$g=1+G\mu$ with $\|G\mu\|_\infty\le\theta'<1$ is the gauge of an admissible potential ($q:=\mu/g$, $Gq\le G\mu\le\theta'$; the Neumann
series $g_q$ satisfies $g_q\le g$, and $h=g-g_q=G(qh)$ with $\|G(q\,\cdot)\|_{\infty\to\infty}\le\theta'<1$ forces $h=0$).

*Proof.* $E_x[e^{A_\tau}F(X_\tau)]=g(x)E^g_x[F(X_\tau)/g(X_\tau)]$ by definition; take $F=1_E$ and divide by $\omega^x(E)$. Generator:
$g^{-1}(\Delta+q)(gf)=\Delta f+2\nabla\log g\cdot\nabla f$ because $\Delta g=-qg$; and $g^{-2}\nabla\cdot(g^2\nabla f)$ is the same expression
(for bounded compactly supported $q$, $g\in C^{1,\alpha}$ and Girsanov applies; general $q$ by monotone limits of the identity's
two sides). Bounds: $g(0)/g(w)\in[1-\theta,\gamma]$. $\square$

*Reading.* For general measurable conductivities in $[1,\Gamma]$ elliptic measure can be singular (Caffarelli–Fabes–Kenig,
Modica–Mortola; cited from memory, not re-checked), so a proof of ML1 must use that $\sqrt a=g$ is superharmonic with a global
bound — by B3 applied to $\mu$, $\mu$ has summable scale masses at *every* boundary point ("Dini in measure"). (Heuristic, not
proved:) interior Harnack chains do not suffice, since chaining from $0$ to the corkscrew points $A_r(w)$ loses $C^{\log(1/r)}=r^{-\alpha}$.

### B6. Bypass: (S$_\theta$) on $\mathbb R^n$ for every $\theta<1$ without ML1 [conditional on MLB; proved if Moser's Harnack is admitted as an analytic input]
**MLB (Harnack for the ground-state diffusion, probabilistic form).** There is $c=c(n,\theta)>0$ such that for every admissible $q$,
every ball $B(z,2\rho)$ and all $x,x'\in B(z,\rho)$: $\omega^x_{g,B(z,2\rho)}\ge c\,\omega^{x'}_{g,B(z,2\rho)}$ (exit laws of $P^g$ from $B(z,2\rho)$).

MLB is equivalent to the elliptic Harnack inequality $\sup_{B(z,\rho)}u\le c^{-1}\inf_{B(z,\rho)}u$ for positive solutions of
$\nabla\cdot(g^2\nabla u)=0$ in $B(z,2\rho)$ (⇐: $u(x)=\int u\,d\omega^x_g$; ⇒: apply Harnack to $x\mapsto\omega^x_g(E)$), so it holds with
$c^{-1}=C_M(n,\gamma^2)$, Moser's constant for ellipticity ratio $\gamma^2$ (scale-invariant). MLB is **implied by ML1** (taken from all
points of the half ball): with $\omega^x_q:=E_x[e^{A_\tau};X_\tau\in\cdot]=u^B(x,\cdot)\,\omega^x$, ML1 and $u^B\ge1$ give
$\omega^x_q\le\Lambda\omega^x\le\tfrac43 3^n\Lambda\,\omega^{x'}\le\tfrac43 3^n\Lambda\,\omega^{x'}_q$, and B5 ($\omega^x_g=\frac{g(\cdot)}{g(x)}\omega^x_q$) turns this into
MLB with $c^{-1}=\tfrac43 3^n\gamma^2\Lambda$. The converse direction is not available: MLB compares two exit laws of the *same*
operator and never compares with Euclidean harmonic measure, which is exactly the boundary content of ML1.

**Theorem B6.** MLB $\Rightarrow$ for all $x\ne y$ in $\mathbb R^n$: $E^y_x[e^Y]\le\exp\big(\gamma^2c^{-N(n)}\,E^y_xY\big)$; with Moser,
$C(n,\theta)=\gamma^2C_M(n,\gamma^2)^{N(n)}$.

*Proof.* Take $q$ bounded with compact support (general $q$: both sides of (S) are monotone in $q$, $\theta$ does not increase, monotone
convergence). Fix $y$, $R>0$, $S=S(y,R)$, $v=\mathcal G(\cdot,y)$, a positive solution of $(\Delta+q)v=0$ in $\{R/2<|z-y|<2R\}$ (finite
there: $v=G(\cdot,y)+G(qv)$, $qv\in L^1$ because the spherical means of $v$ are finite by Cor. 4.2, and routine bootstrapping gives
$v\in W^{2,p}_{loc}$ off $y$), and $u=v/g$.
Since $\Delta g=-qg$: $\nabla\cdot(g^2\nabla u)=g\Delta v-v\Delta g=g(\Delta+q)v=0$ (all functions $W^{2,p}_{loc}$ there). Cover $S$ by a
connected chain of $N(n)$ balls $B(z_i,R/4)$, $z_i\in S$, with $B(z_i,R/2)$ inside the annulus; MLB (as Harnack) gives
$\sup_Su\le c^{-N}\inf_Su$. As $1\le g\le\gamma$: $\sup_Sv\le\gamma\sup_Su\le\gamma c^{-N}\inf_Su\le\gamma c^{-N}\inf_Sv\le\gamma c^{-N}\,\mathrm{mean}_Sv$, and by
constructor_A Cor. 4.2 (Lemma 4.1 + Newton + Khasminskii, all probabilistic) $\mathrm{mean}_Sv\le\gamma\,G(\cdot,y)|_S$. So $u_y\le\gamma^2c^{-N}$ on
every sphere centred at $y$, i.e. $\sup u_y\le\gamma^2c^{-N}$, and the renewal identity (constructor_A Cor. 2.2(a)) gives
$E^y_x[e^Y]\le1+E^y_xY\sup u_y\le\exp(\gamma^2c^{-N}E^y_xY)$. $\square$

Status: every step is probabilistic except MLB; with MLB supplied by Moser's Harnack this is a complete (semi-probabilistic) proof of
(S$_\theta$) on $\mathbb R^n$ for the whole range $\theta<1$, but by NOTE §6 a De Giorgi–Nash–Moser main step does not count, so as a
*probabilistic* proof it is [conditional on MLB]. (It is also a special case of FNV, since $\theta<1\Rightarrow\|T\|\le\theta$.)

### B7. Obstruction to scale-by-scale sup arguments [proved]
Let $\xi_j=(1-r_j)w$, $\rho_j=\frac18r_j(j+1)^{-2/(n-2)}$, $q=b\sum_{j\ge1}\rho_j^{-2}1_{B(\xi_j,\rho_j)}$. Then (i) $\sup Gq\le b/(n-2)$, so $q$
is admissible with $\theta=b/(n-2)$ (any $\theta<1$); (ii) for every $j$,
$E^w_{\xi_j}\big[e^{A_{\tau'}}\big]\ge1+\kappa_nb/(2n)$, $\tau'$ = exit from $B(\xi_j,\rho_j)$, $\kappa_n=\frac{63}{80}(8/9)^n$. Hence any bound of the
form $u^B(0,w)\le\prod_j\sup_{\xi\in S(w,r_j)\cap B}E^w_\xi[e^{A_{\sigma_j}}]$ with $\sigma_j\ge\tau'$ when started at $\xi_j$ (strong Markov at the
hitting times of $S(w,r_j)$, forward or time-reversed) is $+\infty$ for this $q$, although $u^B(0,w)<\infty$ (ML1 is true).

*Proof.* (i) The potential of $1_{B(\xi,\rho)}$ is $\le\rho^2/(2(n-2))$ everywhere and equals $\frac{\rho^n}{n(n-2)}|x-\xi|^{2-n}$ for
$|x-\xi|\ge\rho$. The $\xi_j$ lie on a segment with $|\xi_i-\xi_j|=|r_i-r_j|\ge\max(r_i,r_j)/2$; if $\xi_{j_0}$ is nearest to $x$, then
$|x-\xi_j|\ge r_j/4$ for $j\ne j_0$, so $Gq(x)\le\frac b{2(n-2)}+\frac b{n(n-2)}\sum_j(4\rho_j/r_j)^{n-2}\le\frac b{2(n-2)}+\frac{b\,\pi^2}{6n(n-2)2^{n-2}}\le\frac
b{n-2}$. (ii) Up to $\tau'$ the conditioned occupation density is $G_{B(\xi_j,\rho_j)}(\xi_j,z)K(z,w)/K(\xi_j,w)$; for $|z-\xi_j|\le\rho_j\le r_j/8$,
$|z-w|\le\frac98r_j$, $1-|z|\ge\frac78r_j$, and $(1+|z|)/(2-r_j)\ge\frac9{10}$, so $K(z,w)/K(\xi_j,w)\ge\kappa_n$; thus
$E^w_{\xi_j}A_{\tau'}\ge\kappa_nb\rho_j^{-2}E_{\xi_j}\tau'=\kappa_nb/(2n)$ ($E\tau_{B(x,\rho)}=\rho^2/(2n)$ for generator $\Delta$), and $e^a\ge1+a$. $\square$

Lesson: per-scale factors must be *averaged* over the gauge-weighted hitting law of each sphere (the bumps of B7 are hit with
probability $\asymp(\rho_j/r_j)^{n-2}$), never bounded by a sup.

## 2. Mechanisms tried and where each failed
1. **Khasminskii for $P^w$ with the boundary 3G bound** — gives $\Lambda\le(1-2c_b\theta)^{-1}$ only for $\theta<1/(2c_b)$ [known, constructor_A].
2. **B1 + sup bootstrap**: $u^B(0,w)\le1+m_w\sup_zu_B(0,z)$ with $m_w\le C_n\theta$ (B3); closes only if $C_n\theta<1$. Same range as 1.
3. **Scale-by-scale strong Markov at $S(w,r_j)$** (forward, or for the time-reversed process started at $w$): each factor is a sup over
   the sphere and is $\ge1+c\,b$ for the admissible $q$ of B7; the product diverges. [failed, rigorously, B7]
4. **Additive multiscale via B1 + constructor_A Lemma 4.1.** B1 is *additive* over the shells $A_j(w)$: with $T$ the hitting time of
   $\bar B(w,r_j)$, $\mu_j=E_0[e^{A_T};T<\tau,X_T\in\cdot]$, symmetry of $\mathcal G_B$ and Lemma 4.1 give the rigorous bound
   $\int_{A_j}\mathcal G_B(0,z)qK(z,w)dz\le2\gamma\,\theta_j(w)\,\|G\mu_j\|_\infty/r_{j+1}$, so with B2, B3:
   $$u^B(0,w)\le1+C_n\gamma\theta\big(1+\sup_j\|G\mu_j\|_\infty/r_j\big).$$
   Thus ML1 $\Leftarrow$ ML1$^\flat$: $\|G\mu_r\|_\infty\le D(n,\theta)\,r$ for the gauge-weighted hitting law $\mu_r$ of $\bar B(w,r)$ (holds for
   $q=0$ with $D_0(n)$). A fixed, non-small $D$ per scale suffices (additivity + B3), which is the right structure. **Failure:** the
   mass part of ML1$^\flat$ is ML1 truncated at scale $r$ and averaged over a cap — essentially ML1 again; inducting on scales gives
   $D_{k+1}\le D_k(1+CD_k\theta_k)$ (the averaged local cost carries the factor $D_k$), a Riccati recursion that closes only for
   $C D_0\sum\theta_k<1$, i.e. small $\theta$.
5. **Lemma 4.1 directly with $\nu=qK(\cdot,w)dz$**: $\|G_B\nu\|_\infty=\sup_zK(z,w)E^w_zA_\tau=\infty$ unless $q$ vanishes near $w$. [failed]
6. **Kelvin transform at $w$**: maps the problem to Brownian motion in a half-space conditioned to stay there (normal part Bessel(3)),
   with hypothesis "conditional Kato norm $\le\theta$ for a pole outside the half-space" — equivalent, not easier.
7. **Gauge transform + interior Harnack for ML1** (B5): density bounds for elliptic measure are boundary-regularity statements;
   Harnack chains to the boundary lose $r^{-\alpha}$. Needs the superharmonic/Dini-in-measure structure of $g$, for which no
   probabilistic mechanism was found. (For (S$_\theta$) itself the interior Harnack suffices — B6.)

## 3. Smallest missing lemma
**MLB** (§1, B6): scale-invariant comparability of exit laws, $\omega^x_g\ge c(n,\theta)\,\omega^{x'}_g$ on $\partial B(z,2\rho)$ for
$x,x'\in B(z,\rho)$, for the reversible diffusion with generator $g^{-2}\nabla\cdot(g^2\nabla)$, where $g\in[1,(1-\theta)^{-1}]$ is the gauge of
an admissible potential — equivalently, the elliptic Harnack inequality for $\nabla\cdot(g^2\nabla)$ proved by probabilistic means. MLB
contains no potential any more (only the ellipticity ratio $(1-\theta)^{-2}$), is implied by ML1 (not conversely, as far as known), and with B6 gives (S$_\theta$)
on $\mathbb R^n$ for all $\theta<1$. A probabilistic proof of Harnack for symmetric diffusions whose Dirichlet form is comparable to
Brownian motion's (e.g. a Krylov–Safonov-type "hit a set of half measure with probability $\ge c$" estimate plus the covering
argument) would close (S$_\theta$). ML1 itself (boundary version) additionally needs ML1$^\flat$ (mechanism 4) with a constant per scale.

## 4. Claims ledger
| id | claim | tag |
|----|-------|-----|
| B1 | Duhamel–Poisson identity $u^B(0,w)=1+\int\mathcal G_B(0,z)qK(z,w)dz$ | [proved] |
| B2 | Localisation: $q=0$ on $B(w,\varepsilon)$ ⇒ $u^B(0,w)\le1+2\theta\gamma\varepsilon^{1-n}$ | [proved] |
| B3 | $\sum_j\theta_j(w)\le2^{n-2}\theta/c_n$; $m_w\le2^n(n-1)\theta$ | [proved] |
| B4 | $P^w_z(T_r<\tau)\le(|z-w|/r)^n$ | [proved] |
| B5 | $u^B(x,w)=\frac{g(x)}{g(w)}\frac{d\omega^x_g}{d\omega^x}(w)$; ML1 ⇔ elliptic-measure density bound for $\nabla\cdot(g^2\nabla)$ | [proved] |
| B6 | MLB ⇒ (S$_\theta$) on $\mathbb R^n$, all $\theta<1$, $C=\gamma^2c^{-N(n)}$; with Moser $C=\gamma^2C_M(n,\gamma^2)^{N(n)}$ | [conditional on MLB] ([proved] with Moser's Harnack as cited analytic input) |
| B7 | Admissible $q$ for which every scale-by-scale sup bound is $+\infty$ | [proved] |
| M4 | ML1 ⇐ ML1$^\flat$ ($\|G\mu_r\|_\infty\le Dr$) | [proved] reduction; ML1$^\flat$ itself [failed] beyond small $\theta$ |
| ML1 | $\Lambda(n,\theta)<\infty$ for all $\theta<1$, probabilistically | [failed] (not proved) |
| — | numerics | none ([numerical]: no items) |

## 5. Novelty
B1, B2, B4 and B5 are standard tools (Feynman–Kac/Duhamel, Doob $h$-transforms, the ground-state transform) applied to ML1; the
reformulations (ML1 as an elliptic-measure density bound for $\nabla\cdot(g^2\nabla)$; ML1 ⇐ ML1$^\flat$) and the obstruction B7 are new as
stated but elementary. The observation that (S$_\theta$) on $\mathbb R^n$ needs only the interior Harnack inequality for the ground-state
diffusion (not the boundary statement ML1) — giving a proof of (S$_\theta$) for the full range $\theta<1$ whose only non-probabilistic step
is Moser's Harnack — is, in spirit, the classical "ground-state transform + Harnack" route for Schrödinger operators (Aizenman–Simon,
Chiarenza–Fabes–Garofalo; not re-checked) and yields a special case of FNV's theorem. It is not a probabilistic proof in the sense of
NOTE §6, and nothing here justifies changing N174's status ("no progress"). No literature search was done in this run.

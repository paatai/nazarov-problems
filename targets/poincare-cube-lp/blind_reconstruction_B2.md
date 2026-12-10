# Blind reconstruction B2 — statement R2 (level 2), poincare-cube-lp (N205)

Role: blind reconstructor, **level 2** (statement R2 + the constructor's strategy hint, no proof). Read: `targets/ROLES.md`,
`blind_statements_B.md` (notation, R2), `NOTE.md`, `constructor_A.md`, `paper/poincare-cube-lp/main.tex` (κ_p^G, Problem
prob:gauss). Not read: `constructor_B.md`, `code_B/`, `audit_hostile_B.md`, `code_hostile_B/`, `blind_reconstruction_B.md`,
`code_blind_B/`, the second-pass sections of `AUDIT.md`. Code (evidence only): `code_blind_B2/`.
Tags: [proved] (proof in this file) / [numerical] (evidence only) / [not reconstructed].

STATUS (final, 2026-12-10): R2 proved (§§1–7), comparison with the hint in §8, numerical checks in §9.

## 0. Verdict
**R2 [proved], with a non-explicit $p_0<2$** (§7, Theorem 7.2). No extra hypotheses: all $p\in[p_0,2)$, all
$\psi\in W^{1,p}(\gamma_1)$ (sign-changing allowed), exactly as stated in `blind_statements_B.md`.

Route (close to the level-2 hint, with three changes listed in §8):
density (Lemma 2.7) → **global compactness** (Prop. 7.1: a normalized counterexample sequence converges to $\pm Z$, so
$\mathbb E\psi'\neq0$ and the perturbation $g$ is small) → **local theorem** near the affine functions (Prop. 6.1), built from
the main term $\Phi_p(a+Z)\ge c_1\delta$ (Lemma 3.1), the linear term $O(\delta)\|g\|_p$ (Lemma 4.1) and the quadratic
remainder, which is split at $\mathbb EQ_p(g')=\varepsilon_2\delta$: below, crude bounds are absorbed by $c_1\delta$; above, a
blow-up (Lemma 5.1) in which $t^{-\delta}\to1$ ($t^2=\mathbb EQ_p(g')$) and the gradient spikes are removed by a vanishing-$L^1$
lemma plus a Gaussian Hardy inequality (Lemmas 2.4, 2.6).

---

## 1. Notation and pointwise inequalities
Throughout $p\in[\frac32,2)$, $\delta=2-p\in(0,\frac12]$, $p'=p/(p-1)\in(2,3]$, $\varphi(x)=(2\pi)^{-1/2}e^{-x^2/2}$,
$Z\sim\gamma_1$, $\mathbb E$ the expectation, $\|\cdot\|_q$ the norm of $L^q(\gamma_1)$.
$W^{1,p}(\gamma_1)=\{u\in W^{1,1}_{loc}(\mathbb R):u,u'\in L^p(\gamma_1)\}$; its elements have locally absolutely continuous
(AC) representatives, which we always use. "Lipschitz" means globally Lipschitz on $\mathbb R$; such $g$ has $|g(x)|\le C(1+|x|)$,
a bounded a.e. derivative, and lies in $W^{1,q}(\gamma_1)$ for every $q<\infty$.
$\mathrm{Ent}_p(\psi)=\mathbb E|\psi|^p-|\mathbb E\psi|^p$, $\Phi_p(\psi)=\mathbb E|\psi'|^p-\mathrm{Ent}_p(\psi)$.
Homogeneity: $\Phi_p(\lambda\psi)=|\lambda|^p\Phi_p(\psi)$ for $\lambda\in\mathbb R$; constants have $\Phi_p=0$.

$$F(y)=|y|^{p-2}y\ (F(0)=0),\qquad R(y,h)=|y+h|^p-|y|^p-pF(y)h,\qquad Q(s)=R(1,s)=|1+s|^p-1-ps .$$
(When $p$ varies we write $F_p,R_p,Q_p$.) $\frac d{dy}|y|^p=pF(y)$; $|y|^p$ is convex, so $R\ge0$, $Q\ge0$. For fixed $y,h$,
$r\mapsto|y+rh|^p$ is $C^1$ with derivative $pF(y+rh)h$, and $r\mapsto F(y+rh)$ is AC with derivative $(p-1)|y+rh|^{p-2}h$,
which is integrable because $p-2>-1$. Hence (Taylor with integral remainder, valid for $C^1$ functions with AC derivative)
$$R(y,h)=p(p-1)\int_0^1(1-r)|y+rh|^{p-2}h^2\,dr .\tag{1.1}$$

**Lemma 1.1** [proved]. Let $p\in[\frac32,2]$. For all real $x,y,h,s$:
(a) $|F(x)-F(y)|\le2^{\delta}|x-y|^{p-1}$;
(b) $0\le R(y,h)\le2^{\delta}|h|^p$;
(c) $Q(s)\ge\frac{p(p-1)}2\,2^{-\delta}s^2$ for $|s|\le1$, and $Q(s)\ge\frac14|s|^p$ for $|s|\ge1$. In particular
$Q(s)\ge\frac14\min(s^2,|s|^p)$ for all $s$.

*Proof.* (a) Let $x>y$. If $0\le y<x$: $t\mapsto t^{p-1}$ is concave with value $0$ at $0$, hence subadditive, so
$x^{p-1}-y^{p-1}\le(x-y)^{p-1}\le 2^\delta(x-y)^{p-1}$; the case $y<x\le0$ follows by oddness of $F$. If $y<0<x$:
$F(x)-F(y)=x^{p-1}+|y|^{p-1}\le2^{1-(p-1)}(x+|y|)^{p-1}=2^{\delta}(x-y)^{p-1}$ by concavity of $t^{p-1}$
($\frac{A^q+B^q}2\le(\frac{A+B}2)^q$, $q=p-1\in(0,1]$).
(b) $R\ge0$ by convexity. $R(y,h)=p\int_0^1(F(y+rh)-F(y))h\,dr\le p\int_0^12^\delta(r|h|)^{p-1}|h|\,dr=2^\delta|h|^p$ by (a).
(c) If $|s|\le1$ then $0\le|1+rs|\le2$ for $r\in[0,1]$, so $|1+rs|^{p-2}\ge2^{-\delta}$ and (1.1) with $y=1$ gives
$Q(s)\ge p(p-1)2^{-\delta}s^2\int_0^1(1-r)dr$. If $s\ge1$, write $Q(s)=s^pf(1/s)$ with $f(u)=(1+u)^p-u^p-pu^{p-1}$, $u\in(0,1]$;
$f'(u)=p[(1+u)^{p-1}-u^{p-1}-(p-1)u^{p-2}]\le0$ (concavity of $t^{p-1}$), so $f(u)\ge f(1)=2^p-1-p\ge2^{3/2}-\frac52>0.32$
($2^p-1-p$ is increasing in $p$ on $[\frac32,2]$: derivative $2^p\ln2-1>0$). If $s\le-1$, put $\sigma=-s\ge1$, $u=1/\sigma$:
$Q(s)=(\sigma-1)^p-1+p\sigma=\sigma^p[(1-u)^p-u^p+pu^{p-1}]$ and, as $u^p\le u^{p-1}$, $(1-u)^p\ge(1-u)^2$, $u^{p-1}\ge u$,
the bracket is $\ge(1-u)^2+(p-1)u\ge(1-u)^2+\frac u2\ge\frac7{16}$. Finally $\frac{p(p-1)}22^{-\delta}\ge\frac38\cdot2^{-1/2}>\frac14$,
and $\min(s^2,|s|^p)$ equals $s^2$ for $|s|\le1$ and $|s|^p$ for $|s|\ge1$. $\square$

**Corollary 1.2** [proved]. If $g$ is Lipschitz and $\varepsilon:=\mathbb EQ(g')\le\frac14$, then $\mathbb E|g'|^p\le2(4\varepsilon)^{p/2}$.
*Proof.* By Jensen ($p/2<1$) and 1.1(c), $\mathbb E[|g'|^p\mathbf 1_{|g'|\le1}]\le(\mathbb E[g'^2\mathbf 1_{|g'|\le1}])^{p/2}\le(4\varepsilon)^{p/2}$, and
$\mathbb E[|g'|^p\mathbf 1_{|g'|>1}]\le4\varepsilon\le(4\varepsilon)^{p/2}$ because $4\varepsilon\le1$. $\square$

## 2. Gaussian tools
**Lemma 2.1 (integration by parts)** [proved]. If $h$ is locally AC, $|h(x)|\le C(1+|x|)^m$ for some $C,m$, and
$h'\varphi\in L^1(\mathbb R)$, then $\mathbb E[Zh(Z)]=\mathbb E[h'(Z)]$. In particular $\mathbb E[Zg]=\mathbb E[g']$ for Lipschitz $g$.
*Proof.* $\int_{-R}^Rh(x)x\varphi(x)dx=[-h\varphi]_{-R}^R+\int_{-R}^Rh'\varphi\,dx$ (as $-\varphi'=x\varphi$); let $R\to\infty$. $\square$

**Lemma 2.2 ($L^q$ Poincaré; Maurey–Pisier)** [proved]. For $q\in[1,2]$ and Lipschitz $g$:
$\|g-\mathbb Eg\|_q\le\frac\pi2\|Z\|_q\|g'\|_q\le\frac\pi2\|g'\|_q$.
*Proof* (the argument of G. Pisier, *Probabilistic methods in the geometry of Banach spaces*, LNM 1206, 1986). Let $X,Y$ be
independent $N(0,1)$ and, for $\theta\in[0,\frac\pi2]$, $X_\theta=X\sin\theta+Y\cos\theta$, $Y_\theta=X\cos\theta-Y\sin\theta$; for
each $\theta$, $(X_\theta,Y_\theta)$ are independent $N(0,1)$. For $(X,Y)\ne0$, $\theta\mapsto X_\theta$ is smooth with derivative
$Y_\theta$, which vanishes for at most one $\theta$, so the preimage of the null set where $g$ is not differentiable is null and
($\theta\mapsto g(X_\theta)$ being Lipschitz) $g(X)-g(Y)=\int_0^{\pi/2}g'(X_\theta)Y_\theta\,d\theta$. Hölder in $\theta$ and Tonelli:
$\mathbb E|g(X)-g(Y)|^q\le(\frac\pi2)^{q-1}\int_0^{\pi/2}\mathbb E|g'(X_\theta)|^q|Y_\theta|^qd\theta=(\frac\pi2)^q\mathbb E|g'(Z)|^q\,\mathbb E|Z|^q$.
Finally $\mathbb E|g(X)-\mathbb Eg|^q=\mathbb E|\mathbb E[g(X)-g(Y)\mid X]|^q\le\mathbb E|g(X)-g(Y)|^q$ (conditional Jensen), and
$\mathbb E|Z|^q\le1$. $\square$

**Lemma 2.3 (Hermite facts)** [standard; proof recalled]. Let $u\in W^{1,2}(\gamma_1)$. Then $\mathrm{Var}\,u\le\mathbb Eu'^2$, with
equality iff $u(x)=\alpha+\beta x$ a.e.; and if $\mathbb Eu=\mathbb E[Zu]=0$ then $\mathbb Eu^2\le\frac12\mathbb Eu'^2$.
*Proof.* Let $H_0=1$, $H_{n+1}=xH_n-H_n'$ (probabilists' Hermite polynomials), $h_n=H_n/\sqrt{n!}$; $(h_n)_{n\ge0}$ is an
orthonormal basis of $L^2(\gamma_1)$ (e.g. V. I. Bogachev, *Gaussian Measures*, AMS 1998, §1.3). Since $(h_n\varphi)'=(h_n'-xh_n)\varphi
=-\sqrt{n+1}\,h_{n+1}\varphi$, integration by parts on $[S,R]$ gives $\int_S^Ru'h_n\varphi=[uh_n\varphi]_S^R+\sqrt{n+1}\int_S^Ruh_{n+1}\varphi$.
As $uh_n\varphi\in L^1(\mathbb R)$ there are $R_j\to\infty$, $S_j\to-\infty$ along which the boundary terms vanish; the integrals
converge ($u',u\in L^2(\gamma_1)$). So $\mathbb E[u'h_n]=\sqrt{n+1}\,c_{n+1}$ with $c_n=\mathbb E[uh_n]$, and by Parseval
$\mathbb Eu'^2=\sum_{n\ge1}nc_n^2$, $\mathrm{Var}\,u=\sum_{n\ge1}c_n^2$. Both claims follow ($c_0=\mathbb Eu$, $c_1=\mathbb E[Zu]$). $\square$

**Lemma 2.4 (Gaussian tails)** [proved]. Let $M\ge2$.
(a) If $u$ is locally AC with $\mathbb Eu^2\le C$ and $\mathbb Eu'^2\le C$, then $\mathbb E[u^2\mathbf 1_{|Z|>M}]\le10C/(M-1)$.
(b) (Hardy inequality on a Gaussian tail.) If $q\in(1,2]$, $W$ is locally AC on $[M,\infty)$, $W(M)=0$ and
$\int_M^\infty|W|^q\varphi<\infty$, then $\int_M^\infty|W|^q\varphi\le(q/M)^q\int_M^\infty|W'|^q\varphi$. Symmetrically on $(-\infty,-M]$.

*Proof.* (b) $|W|^q$ is locally AC with derivative $q|W|^{q-2}WW'$. For $R>M$, using $-\varphi'=x\varphi$ and $W(M)=0$,
$\int_M^R|W|^qx\varphi=-|W(R)|^q\varphi(R)+q\int_M^R|W|^{q-2}WW'\varphi\le q\,S^{1/q'}D^{1/q}$ (Hölder), where
$S=\int_M^\infty|W|^q\varphi$, $D=\int_M^\infty|W'|^q\varphi$. Letting $R\to\infty$: $MS\le qS^{1/q'}D^{1/q}$, so $S\le(q/M)^qD$.
(a) Let $T=\int_M^\infty u^2\varphi\le C$. For $R>M$, $\int_M^Ru^2x\varphi=u(M)^2\varphi(M)-u(R)^2\varphi(R)+\int_M^R2uu'\varphi
\le u(M)^2\varphi(M)+2\sqrt{TC}$ (Cauchy–Schwarz), so letting $R\to\infty$, $MT\le u(M)^2\varphi(M)+2\sqrt{TC}$. For
$x\in[M-1,M]$, $u(M)^2\le2u(x)^2+2\int_{M-1}^Mu'^2$ (Cauchy–Schwarz on an interval of length $\le1$); multiplying by
$\varphi(M)\le\varphi(y)$ ($y\in[M-1,M]$, $\varphi$ decreasing on $[0,\infty)$) and integrating over $x\in[M-1,M]$:
$u(M)^2\varphi(M)\le2\int_{M-1}^Mu^2\varphi+2\int_{M-1}^Mu'^2\varphi\le4C$. Hence $MT\le4C+2\sqrt{TC}\le5C+T$, i.e. $T\le5C/(M-1)$.
The same on $(-\infty,-M]$ (apply it to $u(-x)$). $\square$

**Lemma 2.5 (compactness of $W^{1,2}(\gamma_1)\hookrightarrow L^2(\gamma_1)$)** [proved]. Let $u_k$ be Lipschitz with
$\mathbb Eu_k=0$ and $\mathbb Eu_k'^2\le C$. Then a subsequence converges locally uniformly and in $L^2(\gamma_1)$ to some
$u_*\in W^{1,2}(\gamma_1)$, with $u_k'\rightharpoonup u_*'$ weakly in $L^2(\gamma_1)$, $\mathbb Eu_*=0$ and
$\mathbb Eu_*'^2\le\liminf_k\mathbb Eu_k'^2$.
*Proof.* $u_k\in W^{1,2}(\gamma_1)$, so $\mathbb Eu_k^2\le C$ (Lemma 2.3). On $[-M,M]$: $|u_k(x)-u_k(y)|\le|x-y|^{1/2}(C/\varphi(M))^{1/2}$,
and integrating $|u_k(0)|\le|u_k(x)|+(C/\varphi(1))^{1/2}$ over $x\in[-1,1]$ against $\gamma_1$ gives
$|u_k(0)|\gamma_1([-1,1])\le C^{1/2}+(C/\varphi(1))^{1/2}$. Arzelà–Ascoli and a diagonal argument give a subsequence converging
locally uniformly to a continuous $u_*$. By Fatou and Lemma 2.4(a), $\mathbb E[u_*^2\mathbf 1_{|Z|>M}]\le10C/(M-1)$, so
$\limsup_k\mathbb E(u_k-u_*)^2\le\limsup_k\mathbb E[(u_k-u_*)^2\mathbf 1_{|Z|\le M}]+40C/(M-1)=40C/(M-1)$ for every $M\ge2$:
$u_k\to u_*$ in $L^2(\gamma_1)$, and $\mathbb Eu_*=0$. A further subsequence has $u_k'\rightharpoonup H$ weakly in $L^2(\gamma_1)$; for
$\zeta\in C_c^\infty(\mathbb R)$, $\int u_k\zeta'dx=-\int u_k'\zeta\,dx=-\mathbb E[u_k'\zeta/\varphi]\to-\int H\zeta\,dx$ and
$\int u_k\zeta'dx\to\int u_*\zeta'dx$, so $u_*'=H$ weakly, $u_*\in W^{1,2}(\gamma_1)$, and $\mathbb EH^2\le\liminf\mathbb Eu_k'^2$
(weak lower semicontinuity of the norm). $\square$

**Lemma 2.6 (spikes carry no function mass)** [proved]. Let $q_k\in[\frac32,2]$ and let $V_k$ be Lipschitz with $V_k(0)=0$,
$\mathbb E|V_k'|\to0$ and $\sup_k\mathbb E|V_k'|^{q_k}=:C_V<\infty$. Then $\mathbb E|V_k|^{q_k}\to0$ and
$\mathbb E|V_k-\mathbb EV_k|^{q_k}\to0$.
*Proof.* Fix $M\ge2$. For $|x|\le M$: $|V_k(x)|\le\int_{-M}^M|V_k'|dx\le\mathbb E|V_k'|/\varphi(M)=:\eta_k$. For $x\ge M$ write
$V_k(x)=V_k(M)+W_k(x)$ with $W_k(M)=0$; Lemma 2.4(b) gives $\int_M^\infty|W_k|^{q_k}\varphi\le(2/M)^{q_k}C_V$, so
$\int_M^\infty|V_k|^{q_k}\varphi\le2\eta_k^{q_k}+2(2/M)^{q_k}C_V$; the same on $(-\infty,-M]$. Thus
$\mathbb E|V_k|^{q_k}\le5\eta_k^{q_k}+4(2/M)^{3/2}C_V$. Since $\eta_k\to0$ and $q_k\ge\frac32$, $\limsup_k\mathbb E|V_k|^{q_k}\le4(2/M)^{3/2}C_V$
for every $M$, hence $\mathbb E|V_k|^{q_k}\to0$. Then $|\mathbb EV_k|\le\|V_k\|_{q_k}\to0$ and
$\mathbb E|V_k-\mathbb EV_k|^{q_k}\le2^{q_k-1}(\mathbb E|V_k|^{q_k}+|\mathbb EV_k|^{q_k})\to0$. $\square$

*Meaning.* If $V_k'$ lives on steep pieces (height $J$, width $w$: $\mathbb E|V_k'|\approx J$, $\mathbb E|V_k'|^q\approx J^qw^{1-q}$),
bounded $L^q$ cost with $w\to0$ forces $J\to0$, and the Gaussian tail inequality prevents the mass of $V_k$ from escaping to
infinity. This is how the "tall narrow spikes of $g'$" of the hint are handled.

**Lemma 2.7 (density, continuity)** [proved]. For $1\le p<\infty$, $C_c^\infty(\mathbb R)$ is dense in $W^{1,p}(\gamma_1)$ for the norm
$\|u\|_p+\|u'\|_p$, and $\Phi_p$ is continuous for this norm.
*Proof.* Let $\chi\in C_c^\infty$, $0\le\chi\le1$, $\chi=1$ on $[-1,1]$, $\mathrm{supp}\,\chi\subset[-2,2]$, $|\chi'|\le2$, $\chi_R=\chi(\cdot/R)$.
For $\psi\in W^{1,p}(\gamma_1)$: $\psi\chi_R\to\psi$ and $(\psi\chi_R)'=\psi'\chi_R+\psi\chi_R'\to\psi'$ in $L^p(\gamma_1)$ (dominated
convergence; $|\psi\chi_R'|\le\frac2R|\psi|$). $\psi\chi_R\in W^{1,p}(\mathbb R,dx)$ with support in $[-2R,2R]$ (there
$\varphi\ge\varphi(2R)>0$), so standard mollifications converge to it in $W^{1,p}(\mathbb R,dx)$ with supports in $[-2R-1,2R+1]$, hence
in $W^{1,p}(\gamma_1)$ ($\varphi\le\varphi(0)$). Continuity: $\psi\mapsto\mathbb E|\psi'|^p$, $\mathbb E|\psi|^p$ are continuous on
$L^p$, and $\psi\mapsto\mathbb E\psi$ on $L^p(\gamma_1)\subset L^1(\gamma_1)$. $\square$

## 3. Main term: affine functions
**Lemma 3.1** [proved]. For $\delta\in(0,\frac12]$ and $a\in\mathbb R$,
$$\Phi_p(a+Z)=1+|a|^p-\mathbb E|a+Z|^p=1-\tfrac{p(p-1)}2K(a,\delta),\qquad K(a,\delta):=2\int_0^1s\,\mathbb E|a+sZ|^{-\delta}ds,$$
and $K(a,\delta)\le1+1.32\,\delta+15\,\delta^2$. Consequently $\Phi_p(a+Z)\ge0.18\,\delta-15.5\,\delta^2\ge c_1\delta$ with
$c_1:=0.1$, for all $a\in\mathbb R$ and $\delta\in(0,\delta_M]$, $\delta_M:=0.005$.

*Proof.* (Formula.) $\psi=a+Z$ has $\psi'\equiv1$ and $\mathbb E\psi=a$, which gives the first equality. Let $f(s)=\mathbb E|a+sZ|^p$, $s\in[0,1]$. Since $|\partial_s|a+sz|^p|=p|F(a+sz)||z|\le p(|a|+|z|)^{p-1}|z|$, $f\in C^1[0,1]$
with $f'(s)=p\,\mathbb E[F(a+sZ)Z]$ (dominated convergence). For $s>0$, $h(z)=F(a+sz)$ is locally AC with
$h'(z)=s(p-1)|a+sz|^{p-2}$, $h'\varphi\in L^1$ and $|h(z)|\le(|a|+|z|)^{p-1}$; Lemma 2.1 gives
$\mathbb E[F(a+sZ)Z]=s(p-1)\mathbb E|a+sZ|^{-\delta}$. Hence $\mathbb E|a+Z|^p-|a|^p=f(1)-f(0)=p(p-1)\int_0^1s\,\mathbb E|a+sZ|^{-\delta}ds$.

(Bound for $|a|\ge3$.) Let $Y=a+sZ$, $0<s\le1$. For $0<y<1$, $y^{-\delta}-1=e^{\delta\log(1/y)}-1\le\delta\log(1/y)y^{-\delta}
\le\delta\log(1/y)y^{-1/2}$ ($e^x-1\le xe^x$ for $x\ge0$; $\delta\le\frac12$), and $y^{-\delta}\le1$ for $y\ge1$. The density of $Y$ is
$s^{-1}\varphi((y-a)/s)$, which for $|y|<1$ is $\le s^{-1}\varphi(2/s)\le\varphi(2)<0.054$ (as $|y-a|>2$, and $s\mapsto s^{-1}e^{-2/s^2}$ is
increasing on $(0,1]$). Since $\int_{-1}^1\log(1/|y|)|y|^{-1/2}dy=8$, $\mathbb E|Y|^{-\delta}\le1+0.054\cdot8\,\delta\le1+0.44\,\delta$, and
$K(a,\delta)\le1+0.44\,\delta$.

(Bound for $|a|<3$.) Taylor–Lagrange gives $e^x\le1+x+\frac{x^2}2e^{\max(x,0)}$; with $x=-\delta\log|Y|$,
$$|Y|^{-\delta}\le1-\delta\log|Y|+\tfrac{\delta^2}2\log^2|Y|\,\max(1,|Y|^{-\delta}).$$
(i) $\mathbb E[-\log|Y|]\le\mathbb E[(\log\frac1{|Y|})_+]=\int_0^1\mathbb P(|Y|<r)\frac{dr}r$ (layer cake, $(\log\frac1y)_+=\int_0^1\mathbf 1_{y<r}\frac{dr}r$).
In dimension one $\mathbb P(|a+sZ|<r)\le\mathbb P(s|Z|<r)$: the $a$-derivative of $\Phi_N(\frac{r-a}s)-\Phi_N(\frac{-r-a}s)$ ($\Phi_N$ the
normal distribution function) is $s^{-1}(\varphi(\frac{r+a}s)-\varphi(\frac{r-a}s))$, which has the sign of $-a$. And
$\mathbb P(s|Z|<r)\le\min(1,2\varphi(0)r/s)$. With $c=s/(2\varphi(0))$, $\int_0^1\min(1,r/c)\frac{dr}r\le1+\log_+\frac1c$. Since
$2\varphi(0)<1$ and $\int_0^bs\log\frac bs\,ds=\frac{b^2}4$:
$2\int_0^1s\,\mathbb E[-\log|Y|]\,ds\le1+2\cdot\frac{(2\varphi(0))^2}4=1+\frac1\pi<1.32$.
(ii) $\log^2y\le y$ for $y\ge1$ and the density of $Y$ is $\le\varphi(0)/s$, so, with $\int_{-1}^1\log^2|y|\,|y|^{-1/2}dy=32$,
$\mathbb E[\log^2|Y|\max(1,|Y|^{-\delta})]\le\mathbb E|Y|+32\varphi(0)/s\le4+32\varphi(0)/s$, and
$\frac{\delta^2}2\cdot2\int_0^1s(4+32\varphi(0)/s)ds=\delta^2(2+32\varphi(0))<15\delta^2$.
Adding, $K(a,\delta)\le1+1.32\,\delta+15\,\delta^2$ for $|a|<3$, hence for all $a$.

(Conclusion.) $P:=\frac{p(p-1)}2=1-\frac32\delta+\frac12\delta^2\in(0,1]$, so $\Phi_p(a+Z)=1-PK\ge1-P-(1.32\delta+15\delta^2)
=0.18\delta-15.5\delta^2$, which is $\ge0.1\delta$ for $\delta\le0.08/15.5$. $\square$

Remark. The true first-order coefficient at $a=0$ is $\frac12(2-\gamma_E-\log2)=0.3648\ldots$ ($\Phi_p(Z)=1-\mathbb E|Z|^p$),
matching the numerical "$1+0.365\delta$" for linear functions in `main.tex`; the value $c_1=0.1$ is crude but sufficient (owner
directive: constants are not chased). Numerical check of the lemma: §9.

## 4. Linear term
**Lemma 4.1** [proved]. Put $\Lambda_1(z)=1+(2+|z|)\log(3+|z|)$, $\Lambda_2(z)=8+\frac{z^2}2+2|z|\log(3+|z|)$ and
$C_L:=\max(\|\Lambda_1(Z)\|_3,\|\Lambda_2(Z)\|_3)<\infty$. For every $\delta\in(0,\frac12]$ and $a\in\mathbb R$ there is an affine
$\ell_a(z)=\alpha+\beta z$ with $|F(a+z)-\ell_a(z)|\le\delta\max(\Lambda_1(z),\Lambda_2(z))$ for all $z$; hence
$\|F(a+Z)-\ell_a(Z)\|_{p'}\le C_L\delta$ ($p'\le3$). Consequently, for Lipschitz $g$ with $\mathbb Eg=0$ and $\mathbb Eg'=0$:
$$|\mathbb E[F(a+Z)g]|=|\mathbb E[(F(a+Z)-\ell_a(Z))g]|\le C_L\,\delta\,\|g\|_p .$$
*Proof.* The identity uses $\mathbb Eg=0$ and $\mathbb E[Zg]=\mathbb Eg'=0$ (Lemma 2.1); then Hölder.
*Case $|a|\le2$*, $\ell_a(z)=a+z$. For $|y|\ge1$: $|F(y)-y|=|y|(1-|y|^{-\delta})\le\delta|y|\log|y|$. For $0<|y|<1$:
$|F(y)-y|=|y|(|y|^{-\delta}-1)\le\delta|y|^{1-\delta}\log\frac1{|y|}\le\delta|y|^{1/2}\log\frac1{|y|}\le\frac{2\delta}e$. So
$|F(y)-y|\le\delta(1+|y|\log(1+|y|))$, and with $|a+z|\le2+|z|$ this is $\le\delta\Lambda_1(z)$.
*Case $|a|>2$.* By oddness of $F$ and $z\mapsto-z$ we may take $a>2$; $\ell_a(z)=F(a)+F'(a)z$, $F'(y)=(1-\delta)|y|^{-\delta}$,
$r(z)=F(a+z)-\ell_a(z)$. If $|z|\le a/2$: on $[a/2,3a/2]\subset[1,\infty)$, $|F''(y)|=(1-\delta)\delta y^{-1-\delta}\le\delta$, so
$|r(z)|\le\frac\delta2z^2$. If $|z|>a/2$ (so $|z|>1$): $r(z)=z\int_0^1(F'(a+sz)-F'(a))ds$ ($F$ is locally AC), and
$|F'(y)-F'(a)|\le||y|^{-\delta}-1|+(1-a^{-\delta})\le\delta|\log|y||\max(1,|y|^{-1/2})+\delta\log(2|z|)$ (mean value theorem for
$t\mapsto e^{-\delta t}$). Substituting $y=a+sz$, the part of the segment $[a,a+z]$ inside $[-1,1]$ contributes at most
$\frac1{|z|}\int_{-1}^1|\log|y||\,|y|^{-1/2}dy=\frac8{|z|}$, and outside $[-1,1]$ the integrand is $\log|y|\le\log(3|z|)$. So
$|r(z)|\le\delta|z|(\frac8{|z|}+\log(3|z|)+\log(2|z|))\le\delta(8+2|z|\log(3+|z|))\le\delta\Lambda_2(z)$. $\square$

## 5. Quadratic remainder near the affine functions: blow-up
**Lemma 5.1** [proved]. For every $\varepsilon_2>0$ there are $\varepsilon_B\in(0,\frac14]$ and $\delta_B\in(0,\frac12]$ such that: for all
$\delta\in(0,\delta_B]$, $a\in\mathbb R$ and Lipschitz $g$ with $\mathbb Eg=0$, $\mathbb Eg'=0$ and
$\varepsilon_2\delta\le\mathbb EQ(g')\le\varepsilon_B$,
$$\mathbb E\,R(a+Z,g)\le\tfrac34\,\mathbb EQ(g').$$
*Proof.* If not, there are $\varepsilon_2>0$ and, for every $k$, $\delta_k\in(0,\frac1k]$, $a_k\in\mathbb R$ and Lipschitz $g_k$ with
$\mathbb Eg_k=\mathbb Eg_k'=0$, $\varepsilon_2\delta_k\le t_k^2:=\mathbb EQ_{p_k}(g_k')\le\frac1k$ and
$\mathbb ER_{p_k}(a_k+Z,g_k)>\frac34t_k^2$. Write $p=p_k$, $\delta=\delta_k$, $t=t_k$ when no confusion arises.

1. *The factor $t^{-\delta}$ is harmless:* $1\le t_k^{-\delta_k}=(t_k^2)^{-\delta_k/2}\le(\varepsilon_2\delta_k)^{-\delta_k/2}\to1$ (for $k\ge1$, $t_k\le1$).
2. *Blow-up and splitting.* $G_k:=g_k/t_k$ is Lipschitz with $\mathbb EG_k=\mathbb EG_k'=0$. Put $u_k=G_k'\mathbf 1_{|t_kG_k'|\le1}$,
   $v_k=G_k'\mathbf 1_{|t_kG_k'|>1}$, $U_k(x)=\int_0^xu_k$, $V_k(x)=\int_0^xv_k$ (Lipschitz), $\bar U_k=U_k-\mathbb EU_k$,
   $\bar V_k=V_k-\mathbb EV_k$. Then $G_k=G_k(0)+U_k+V_k$ and, since $\mathbb EG_k=0$, $G_k=\bar U_k+\bar V_k$.
3. *Smooth part.* By Lemma 1.1(c), $Q(t_kG_k')\ge\frac{p(p-1)}22^{-\delta}t_k^2u_k^2$ on $\{|t_kG_k'|\le1\}$, so
   $\mathbb Eu_k^2\le\frac2{p(p-1)}2^{\delta}=:\theta_k\to1$.
4. *Spike part.* By Lemma 1.1(c), $|t_kG_k'|^p\le4Q(t_kG_k')$ on $\{|t_kG_k'|>1\}$, so $\mathbb E[|t_kG_k'|^p\mathbf 1_{|t_kG_k'|>1}]\le4t_k^2$.
   Hence $\mathbb E|v_k|^p\le4t_k^{2-p}\le4$, $\mathbb P(|t_kG_k'|>1)\le4t_k^2$, and by Hölder
   $\mathbb E|v_k|\le(\mathbb E|v_k|^p)^{1/p}\,\mathbb P(|t_kG_k'|>1)^{1/p'}\le4\,t_k^{2/p'}\to0$. Lemma 2.6 ($q_k=p_k$, $C_V=4$):
   $\|\bar V_k\|_{p_k}\to0$.
5. *Limit.* Lemma 2.5 applied to $\bar U_k$ ($\mathbb E\bar U_k=0$, $\mathbb E\bar U_k'^2=\mathbb Eu_k^2\le\theta_k$): along a subsequence
   $\bar U_k\to U_*$ in $L^2(\gamma_1)$, $\mathbb EU_*=0$, $\mathbb EU_*'^2\le\lim\theta_k=1$. Moreover, by Lemma 2.1,
   $\mathbb E[Z\bar U_k]=\mathbb E[ZG_k]-\mathbb E[Z\bar V_k]=\mathbb EG_k'-\mathbb E[Z\bar V_k]=-\mathbb E[Z\bar V_k]$, and
   $|\mathbb E[Z\bar V_k]|\le\|Z\|_3\|\bar V_k\|_{p_k}\to0$; so $\mathbb E[ZU_*]=0$. Lemma 2.3: $\mathbb EU_*^2\le\frac12\mathbb EU_*'^2\le\frac12$.
6. *Contradiction.* By Lemma 1.1(b), $R(a_k+Z,g_k)\le2^{\delta}|g_k|^p=2^\delta t_k^p|G_k|^p$, so, using Minkowski and
   $\|\cdot\|_{p}\le\|\cdot\|_2$,
   $$\tfrac34<\frac{\mathbb ER(a_k+Z,g_k)}{t_k^2}\le2^{\delta_k}t_k^{-\delta_k}\big(\|\bar U_k\|_2+\|\bar V_k\|_{p_k}\big)^{p_k}\ \longrightarrow\ \|U_*\|_2^2\le\tfrac12 ,$$
   by steps 1, 4, 5. Contradiction. $\square$

Remarks. (1) The lower threshold $\mathbb EQ(g')\ge\varepsilon_2\delta$ is used only in step 1; without it $t^{-\delta}$ may blow up
(e.g. $t=e^{-1/\delta^2}$), and the cheap bound $R\le2^\delta|h|^p$ would no longer be sharp in the limit. The regime below the
threshold is handled in §6 against the main term $c_1\delta$. (2) No weight $|a+Z|^{-\delta}$ and no control of $a$ is needed:
$R(y,h)\le2^\delta|h|^p$ holds for every $y$ and is asymptotically sharp ($R_2(y,h)=h^2$).

## 6. Local theorem near the affine functions
**Proposition 6.1** [proved]. There are $\delta_1\in(0,\frac12]$ and $\varepsilon_0\in(0,\frac14]$ such that for all
$\delta\in(0,\delta_1]$, $a\in\mathbb R$ and Lipschitz $g$ with $\mathbb Eg=0$, $\mathbb Eg'=0$ and $\varepsilon:=\mathbb EQ(g')\le\varepsilon_0$:
$$\Phi_p(a+Z+g)\ge\tfrac{c_1}2\,\delta\qquad(c_1=0.1).$$
*Proof.* (Expansion.) All quantities are finite ($g$ Lipschitz). As $\mathbb Eg'=0$, $\mathbb E|1+g'|^p=1+\varepsilon$; as $\mathbb Eg=0$,
$|\mathbb E(a+Z+g)|^p=|a|^p$; and $\mathbb E|a+Z+g|^p=\mathbb E|a+Z|^p+p\,\mathbb E[F(a+Z)g]+\mathbb ER(a+Z,g)$. Hence
$$\Phi_p(a+Z+g)=\Phi_p(a+Z)+\varepsilon-p\,\mathbb E[F(a+Z)g]-\mathbb ER(a+Z,g).\tag{6.1}$$
(Size of $g$.) By Corollary 1.2 and Lemma 2.2, $\|g\|_p\le\frac\pi2\|g'\|_p\le\frac\pi2\,2^{1/p}(4\varepsilon)^{1/2}\le5\,\varepsilon^{1/2}$, so by
Lemma 4.1 the linear term satisfies $p|\mathbb E[F(a+Z)g]|\le C_4\delta\varepsilon^{1/2}$, $C_4:=10C_L$. By Lemma 3.1,
$\Phi_p(a+Z)\ge c_1\delta$ for $\delta\le\delta_M$.
Fix $\varepsilon_2:=c_1/224$, and let $\varepsilon_B,\delta_B$ be given by Lemma 5.1 for this $\varepsilon_2$; put $\varepsilon_0:=\varepsilon_B$.
*Regime (i): $\varepsilon\le\varepsilon_2\delta$.* By Lemma 1.1(b), Lemma 2.2 and Corollary 1.2,
$\mathbb ER(a+Z,g)\le2^\delta\mathbb E|g|^p\le2^{1/2}(\frac\pi2)^2\cdot2(4\varepsilon)^{p/2}\le7(4\varepsilon_2\delta)^{p/2}=28\,\varepsilon_2\delta\,(4\varepsilon_2\delta)^{-\delta/2}$.
For $\delta\le\delta_i$ (some $\delta_i>0$, since $(4\varepsilon_2\delta)^{-\delta/2}\to1$ as $\delta\to0$) the last factor is $\le2$, so
$\mathbb ER\le56\varepsilon_2\delta=\frac{c_1}4\delta$. The linear term is $\le C_4\delta(\varepsilon_2\delta)^{1/2}\le\frac{c_1}4\delta$ for
$\delta\le c_1^2/(16C_4^2\varepsilon_2)$. By (6.1), $\Phi_p(a+Z+g)\ge c_1\delta-\frac{c_1}4\delta-\frac{c_1}4\delta+\varepsilon\ge\frac{c_1}2\delta$.
*Regime (ii): $\varepsilon_2\delta\le\varepsilon\le\varepsilon_0$, $\delta\le\delta_B$.* Lemma 5.1 gives $\mathbb ER\le\frac34\varepsilon$, and
$C_4\delta\varepsilon^{1/2}\le\frac{c_1}2\delta+\frac{C_4^2}{2c_1}\delta\varepsilon$, so by (6.1)
$\Phi_p(a+Z+g)\ge\frac{c_1}2\delta+\varepsilon(\frac14-\frac{C_4^2}{2c_1}\delta)\ge\frac{c_1}2\delta$ for $\delta\le c_1/(2C_4^2)$.
Take $\delta_1:=\min\{\delta_M,\delta_B,\delta_i,c_1^2/(16C_4^2\varepsilon_2),c_1/(2C_4^2)\}$. $\square$

## 7. Global compactness and the proof of R2
**Proposition 7.1** [proved]. Let $\delta_k\to0$, $\eta_k\to0$, and let $\psi_k\in C_c^\infty(\mathbb R)$ satisfy $\mathbb E|\psi_k'|^{p_k}=1$ and
$\mathrm{Ent}_{p_k}(\psi_k)\ge1-\eta_k$. Then along a subsequence $b_k:=\mathbb E\psi_k'\to\pm1$, and for $k$ large, with
$a_k:=\mathbb E\psi_k/b_k$ and $g_k:=(\psi_k-\mathbb E\psi_k)/b_k-Z$: $g_k$ is Lipschitz, $\mathbb Eg_k=\mathbb Eg_k'=0$,
$\psi_k=b_k(a_k+Z+g_k)$, and $\mathbb EQ_{p_k}(g_k')=|b_k|^{-p_k}-1\to0$.
*Proof.* Let $m_k=\mathbb E\psi_k$, $h_k=\psi_k-m_k$ ($h_k'=\psi_k'$ continuous with compact support), $L_k:=\exp(\delta_k^{-1/2})$, and
split $h_k'=u_k+v_k$, $u_k=h_k'\mathbf 1_{|h_k'|\le L_k}$, $v_k=h_k'\mathbf 1_{|h_k'|>L_k}$; $U_k,V_k,\bar U_k,\bar V_k$ as in Lemma 5.1, so
$h_k=\bar U_k+\bar V_k$ (because $\mathbb Eh_k=0$).
(1) $\mathbb Eu_k^2\le L_k^{2-p_k}\mathbb E|h_k'|^{p_k}=e^{\sqrt{\delta_k}}\to1$; $\mathbb E|v_k|\le L_k^{1-p_k}=\exp(-(1-\delta_k)\delta_k^{-1/2})\to0$;
$\mathbb E|v_k|^{p_k}\le1$. Lemma 2.6: $\|\bar V_k\|_{p_k}\to0$. Lemma 2.5: along a subsequence $\bar U_k\to U_*$ in $L^2(\gamma_1)$,
$u_k=\bar U_k'\rightharpoonup U_*'$ weakly in $L^2(\gamma_1)$, $\mathbb EU_*=0$, $\mathbb EU_*'^2\le1$.
(2) Since $\mathbb Eh_k=0$, $\mathrm{Ent}_{p_k}(\psi_k)=\mathbb E|m_k+h_k|^{p_k}-|m_k|^{p_k}=\mathbb ER_{p_k}(m_k,h_k)\le2^{\delta_k}\|h_k\|_{p_k}^{p_k}$
(Lemma 1.1(b)), and $\|h_k\|_{p_k}\le\|\bar U_k\|_2+\|\bar V_k\|_{p_k}\to\|U_*\|_2$. Therefore
$1-\eta_k\le2^{\delta_k}(\|\bar U_k\|_2+\|\bar V_k\|_{p_k})^{p_k}$, and letting $k\to\infty$ gives $1\le\mathbb EU_*^2$.
(3) Lemma 2.3: $\mathbb EU_*^2\le\mathbb EU_*'^2\le1$, so equality holds and $U_*=\beta Z$ with $\beta^2=1$.
(4) $b_k=\mathbb Eh_k'=\mathbb Eu_k+\mathbb Ev_k\to\mathbb EU_*'=\beta$ (weak convergence tested against $1$; $|\mathbb Ev_k|\le\mathbb E|v_k|\to0$).
(5) For $k$ large $b_k\ne0$; $g_k=h_k/b_k-Z$ is $C^\infty$ with bounded derivative, $\mathbb Eg_k=0$, $\mathbb Eg_k'=b_k/b_k-1=0$,
$\psi_k=m_k+h_k=b_k(a_k+Z+g_k)$, and $\mathbb EQ_{p_k}(g_k')=\mathbb E|1+g_k'|^{p_k}-1-p_k\mathbb Eg_k'=\mathbb E|h_k'|^{p_k}|b_k|^{-p_k}-1=|b_k|^{-p_k}-1\to0$. $\square$

**Theorem 7.2 (R2)** [proved]. There is $\delta_0\in(0,\frac12]$ such that $\mathbb E|\psi'(Z)|^p\ge\mathbb E|\psi(Z)|^p-|\mathbb E\psi(Z)|^p$
for every $p\in[2-\delta_0,2)$ and every $\psi\in W^{1,p}(\gamma_1)$. ($\delta_0$ is not explicit: it comes from a contradiction
argument; $\delta_0\le\delta_1$ of Prop. 6.1.)
*Proof.* If not, for every $k$ there are $\delta_k\in(0,\min(\frac1k,\delta_1)]$ and $\tilde\psi_k\in W^{1,p_k}(\gamma_1)$ with
$\Phi_{p_k}(\tilde\psi_k)<0$. By Lemma 2.7 there is $\psi_k\in C_c^\infty$ with $\Phi_{p_k}(\psi_k)<0$; $\psi_k$ is not constant, and by
homogeneity we may take $\mathbb E|\psi_k'|^{p_k}=1$, so $\mathrm{Ent}_{p_k}(\psi_k)>1$. Prop. 7.1 ($\eta_k=0$) gives, along a subsequence,
$\psi_k=b_k(a_k+Z+g_k)$ with $g_k$ Lipschitz, $\mathbb Eg_k=\mathbb Eg_k'=0$, $\mathbb EQ_{p_k}(g_k')\to0$. For $k$ large
$\mathbb EQ_{p_k}(g_k')\le\varepsilon_0$, and Prop. 6.1 gives $\Phi_{p_k}(\psi_k)=|b_k|^{p_k}\Phi_{p_k}(a_k+Z+g_k)\ge|b_k|^{p_k}\frac{c_1}2\delta_k>0$,
a contradiction. $\square$

**Remark 7.3 (stronger form, same proof)** [proved]. There is $\delta_0'>0$ such that
$\mathrm{Ent}_p(\psi)\le(1-\frac\delta{40})\,\mathbb E|\psi'|^p$ for all $p\in[2-\delta_0',2)$, $\psi\in W^{1,p}(\gamma_1)$.
*Proof.* $\Phi^\flat_p(\psi):=(1-\frac\delta{40})\mathbb E|\psi'|^p-\mathrm{Ent}_p(\psi)$ is continuous on $W^{1,p}(\gamma_1)$ and
$p$-homogeneous. If the claim fails, we get as above $\psi_k\in C_c^\infty$, $\mathbb E|\psi_k'|^{p_k}=1$,
$\mathrm{Ent}_{p_k}(\psi_k)>1-\frac{\delta_k}{40}$; Prop. 7.1 applies with $\eta_k=\delta_k/40$. With $\varepsilon_k=\mathbb EQ_{p_k}(g_k')\le\varepsilon_0\le\frac14$
and $\mathbb E|\psi_k'|^{p_k}=|b_k|^{p_k}(1+\varepsilon_k)$, Prop. 6.1 gives
$\Phi^\flat_{p_k}(\psi_k)=|b_k|^{p_k}[\Phi_{p_k}(a_k+Z+g_k)-\frac{\delta_k}{40}(1+\varepsilon_k)]\ge|b_k|^{p_k}\delta_k(0.05-\frac{1.25}{40})>0$. $\square$
(This is the qualitative analogue of the stronger claim "$\mathrm{Ent}_p\le(1-0.00285\delta)\mathbb E|\psi'|^p$" listed under R2 in
`blind_statements_B.md`; the constant $1/40$ is whatever the crude $c_1$ gives and is not optimized. Numerically the best
constant is $\approx0.363$, §9, so both constants are consistent.)

## 8. Comparison with the hint and with the statement
The written proof (`constructor_B.md`) was not read, as instructed; the comparison is with the level-2 hint only.

*Agreement with the hint.* Same architecture: reduction to smooth functions; normalization $\psi=a+Z+g$ with
$\mathbb Eg=\mathbb Eg'=0$; the gradient term kept exact as $\mathbb EQ_p(g')$; main term $\Phi_p(a+Z)\ge c\delta$ uniformly in $a$
(Lemma 3.1); linear term $O(\delta)\|g\|_p$ from orthogonality to $\{1,x\}$ (Lemma 4.1); quadratic remainder by a blow-up as
$\delta\to0$ in which steep pieces of $g'$ must be ruled out (Lemma 5.1 with Lemma 2.6).

*Differences (none of them changes the statement).*
1. **No separate case $\mathbb E\psi'=0$.** The global compactness step (Prop. 7.1) shows that any normalized counterexample
   sequence has $\mathbb E\psi_k'\to\pm1$, so this case never arises near the threshold. R4 is neither reconstructed nor used.
2. **Large perturbations are not handled directly.** Prop. 7.1, a compactness argument at scale 1 that uses the same spike
   lemma, shows that $\mathbb EQ_{p_k}(g_k')\to0$ along any counterexample sequence, so only the small regime $\mathbb EQ\le\varepsilon_0$
   needs a local analysis.
3. **The quadratic remainder is split at $\mathbb EQ_p(g')=\varepsilon_2\delta$.** Below this threshold the crude bound
   $\mathbb ER\le2^\delta\mathbb E|g|^p\lesssim(\mathbb EQ)^{p/2}$ is absorbed by the main term $c_1\delta$. Above it, the blow-up factor
   $t^{-\delta}$ tends to $1$, so the pointwise bound $R(y,h)\le2^\delta|h|^p$ is sharp in the limit. As a result no weighted
   estimate involving $|a+Z|^{-\delta}$ is needed, no bound on $a$ is needed, and no explicit split of the gradient at a large
   height is needed (the truncations at $|tg'|=1$ and at $|h'|=L_k$ only appear inside the contradiction arguments). The
   Poincaré inequality on the complement of $\{1,x\}$ is used only at $p=2$, in the limit (constant $\frac12$, Lemma 2.3).

*Discrepancy with the statement R2:* none. R2 is proved as stated, with a non-explicit $p_0$.
*Not reconstructed:* the explicit value $p_0=2-10^{-6}$ and the explicit constant $0.00285$ quoted in `blind_statements_B.md`.
They were not attempted (owner directive on constants). R1, R3, R4, R5 were not part of this task. (Lemma 3.1 is a weak form
of R5, with constant $0.1$ for $\delta\le0.005$ instead of $0.0228$ on $[1.9,2)$.)

*Points a hostile auditor should look at.* (a) Lemma 5.1, step 1 (where the threshold is used) and step 6 (Minkowski plus
$R\le2^\delta|h|^p$). (b) Lemma 2.6 together with Lemma 2.4(b). (c) Prop. 7.1(2)–(3): the bound
$\mathrm{Ent}_p(\psi)\le2^\delta\mathbb E|\psi-\mathbb E\psi|^p$ and the equality case of the Gaussian Poincaré inequality. (d) The
numerical constants of Lemma 3.1: the proof needs only some $c_1>0$, and they are checked numerically in §9. (e) Uniformity:
Lemmas 3.1 and 4.1 are uniform in $a\in\mathbb R$, and Lemma 5.1 and Prop. 7.1 do not involve $a$ at all.

*Suggested verdict line for `AUDIT.md`* (to be copied by the coordinator; this agent writes only this file): **Blind
reconstruction B2 of R2 (level 2): VALID as a reconstruction. R2 is proved with a non-explicit $p_0<2$ by density, global
compactness and a local blow-up analysis near $a+Z$. It agrees with the level-2 strategy, with the three simplifications above.
The explicit $p_0=2-10^{-6}$ is not reconstructed. The written proof was not read, so agreement with it is not checked.**

## 9. Numerical evidence [numerical] (`code_blind_B2/`, 2 threads, `nice -n 10`)
- `check_lemmas.py` → `check_lemmas_output.txt`.
  - Lemma 1.1(b): the maximum of $R/(2^\delta|h|^p)$ over random $(y,h)$ with $|h|\ge10^{-3}|y|$ is $0.99998$.
  - Lemma 1.1(c): the ratios to the two lower bounds are at least $1.00004$ and $1.314$.
  - Lemma 3.1, on a grid of $a\in[0,10^6]$ and $\delta\in[10^{-4},\frac12]$, computed by 40-digit quadrature: the bound
    $K\le1+1.32\delta+15\delta^2$ holds everywhere, with $\max_a(K-1)/\delta=1.135$ at $\delta=10^{-4}$. The true
    $\min_a\Phi_p(a+Z)/\delta$ is $0.3648$ ($\delta=10^{-4}$) and $0.3639$ ($\delta=0.005$), always attained at $a=0$; the lemma
    claims only $\ge0.1$.
  - Lemma 4.1: $C_L=\|\Lambda_2(Z)\|_3=11.51$. The pointwise inequality holds with ratio $\le0.346$, and the actual
    $\sup_a\|F(a+Z)-\ell_a(Z)\|_{p'}/\delta$ is about $2.3$.
- `check_R_highprec.py` → `check_R_highprec_output.txt`. A first double-precision run of Lemma 1.1(b) over unrestricted
  $(y,h)$ reported a ratio of $292$. This was catastrophic cancellation for $|h|\ll|y|$: at the same points in 80-digit
  arithmetic the maximum is $0.9983$, and on a structured grid it is $0.99998$. The supremum is $p/2<1$, approached at
  $y=-h/2$ as $p\to2$.
- `gauss1d_ratio.py` → `gauss1d_ratio_output.txt`. Minimum of $\mathbb E|\psi'|^p/\mathrm{Ent}_p(\psi)$ over continuous
  piecewise-linear $\psi$ (240 cells on $[-6,6]$, constant outside, analytic gradient checked by finite differences, 23 starts
  including affine, even, odd, step-like and random functions):

  | $p$ | min ratio | $1/\mathbb E\lvert Z\rvert^p$ (linear $\psi$) | (min − 1)/δ |
  |---|---|---|---|
  | 1.5 | 1.12159 | 1.16274 | 0.243 |
  | 1.9 | 1.03488 | 1.03593 | 0.349 |
  | 1.95 | 1.01786 | 1.01811 | 0.357 |
  | 1.99 | 1.003634 | 1.003643 | 0.363 |

  Every start stays above 1. The values agree with `constructor_A.md` §6 ($1.1216$, $1.03487$, $1.003633$) and with the
  "$1+0.365\delta$" of `main.tex`. This is evidence that R2 holds with a margin of order $\delta$; it is not part of the proof.

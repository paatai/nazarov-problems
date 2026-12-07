# Blind reconstruction B (level 1) — claims Q1, Q2, Q3 of N135 / P006-Q1

Author: Curated by Paata Ivanisvili. Role: blind reconstructor, **level 1** (only the hypotheses and the claimed
conclusions were given; no lemma statements, no proof sketches other than the published draft of [NP]).

Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; the archived draft of [NP] (`kkr.tex`, kept in /tmp, read in full).
Not read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, `AUDIT.md`, any other audit/blind file. Hence the
"compare with the written proof" step of the protocol is done against the [NP] draft only (§8); the comparison with
constructor A is left to the coordinator.

## 0. Verdicts

| claim | verdict | level | what is proved here |
|---|---|---|---|
| Q1 (formula (*)) | **VALID** | 1 | unconditional; Lemma A + Proposition C + Lemma D + Lemma E (§§2–5, §6.2) |
| Q2 (triangle, μ(α)=2) | **VALID, conditional on (T)** | 1 | immediate from Q1 and (T) (§6.3) |
| Q3 (no parallel sides) | **VALID, conditional on (T)** | 1 | unconditional decomposition $L_\lambda=\frac{2s}{\pi^3}\log^2\lambda+\sum_{\Gamma\ \rm irr}\|\beta_\Gamma\|_1+O(\log^{3/2}\lambda)$ (Theorem 6.1), then (T) (§6.4) |

Key ideas. (i) Column-by-column Euler–Maclaurin (Lemma B) turns $\mathcal D_\lambda$ into
$\widetilde{\mathcal D}_\lambda-\sum_\Gamma\varepsilon_\Gamma e(\lambda\nu_\Gamma s)\beta_\Gamma(t+\alpha_\Gamma s)$ plus an $L^1$-error $O(\log\lambda)$
(Proposition C), for every polygon. (ii) $\widetilde{\mathcal D}_\lambda$ has $t$-sections of $L^1$-norm $\le C\log\lambda/|s|$, while each
boundary sum has the same $t$-section norm for every $s$; splitting at $|s|=1/\log\lambda$ separates them with loss
$O(\log\lambda\log\log\lambda)$ (Lemma E). (iii) Each boundary sum is, up to $O(\log\lambda)$ in $L^1$, a partial Fourier sum of a measure
of mass $O(\log\lambda)$ (rational approximation, Lemma D), hence weak type $C\log\lambda/y$ by Kolmogorov, hence concentrated on a
set of measure $e^{-\sqrt{\log\lambda}}$ off which its $L^1$-norm is $O(\log^{3/2}\lambda)$; two sheared copies with different slopes see each
other's concentration set only with weight $\le C e^{-\sqrt{\log\lambda}}$ (Fubini), so sides with different slopes do not interact
(Lemma F). (iv) The continuous kernel: divergence-theorem edge formula + disjoint angular sectors, one per side, each giving
$\frac{2}{\pi^3}\log^2R+O(\log R)$ (Lemma A).

External results used (classical, hypotheses checked where used): Dirichlet's approximation theorem; the Gauss–Green formula
for polygons; Parseval's identity; Kolmogorov's weak-type (1,1) theorem for the conjugate function on $\mathbb T$. **No result of
[NP] is used as a black box** (their §1 derivation, the bound $I_\lambda=O(\log^2\lambda)$ of their §3, the concentration property (5),
and the §6 outline are all re-proved below, in the generality needed).

## 1. Setting, conventions, elementary facts

Notation. $e(x)=e^{2\pi i x}$; $\{x\}$ fractional part; $\psi(x)=\{x\}-\frac12$; $\|x\|$ distance to $\mathbb Z$; $\mathbb T=\mathbb R/\mathbb Z$ with
Lebesgue measure $\mu$; for 1-periodic $g$, $\|g\|_1=\int_0^1|g|$; $Q=[-\frac12,\frac12]^2$; $D_J(\tau)=\sum_{j=0}^{J}e(j\tau)$;
$\mathcal L(x)=1+\log(1+x)$. Constants $C$ may depend on $W$ (resp. $\alpha$) and change from line to line, but never depend on
$\lambda,t,s,\theta$; "absolute" means independent of everything. $\lambda\ge3$ is real unless said otherwise.

### 1.1 Polygons
A *polygon* is a compact $W\subset\mathbb R^2$ with $W=\overline{\operatorname{int}W}$ whose boundary is the union of finitely many
nondegenerate closed segments (*sides*) with pairwise disjoint relative interiors, no side containing an endpoint of a side in
its relative interior (endpoints = *vertices*). Convexity and connectedness are not assumed. ("No two sides parallel" is a
hypothesis of Lemma A and of Q3 only.)

*Half-disc property.* If $P$ lies in the relative interior of a side $\Gamma$, a small disc $B\ni P$ meets $\partial W$ only in
$\Gamma$; the two open half-discs of $B\setminus\Gamma$ are connected and disjoint from $\partial W$, so each lies in $\operatorname{int}W$ or in
$\mathbb R^2\setminus W$; not both in $\operatorname{int}W$ (else $P\in\operatorname{int}W$), not both outside (else $P\notin\overline{\operatorname{int}W}$). The
side of $\Gamma$ on which $\operatorname{int}W$ lies is locally constant, hence constant, along the (connected) relative interior.

For a non-vertical side write $\Gamma=\{(x,\alpha_\Gamma x+\nu_\Gamma):a_\Gamma\le x\le b_\Gamma\}$, $a_\Gamma<b_\Gamma$, and $\varepsilon_\Gamma=+1$ if
$\operatorname{int}W$ lies below $\Gamma$ ("upper side"), $\varepsilon_\Gamma=-1$ if above ("lower side"). Vertical sides have slope $\infty$, counted
as rational. $N_W$ = number of sides, $X_W$ = set of $x$-coordinates of vertices, $v=|X_W|$.

### 1.2 Kernels
$\mathcal D_\lambda(t,s)=\sum_{(m,n)\in\lambda W\cap\mathbb Z^2}e(mt+ns)$, $L_\lambda(W)=\iint_Q|\mathcal D_\lambda|$,
$\widetilde{\mathcal D}_\lambda(t,s)=\iint_{\lambda W}e(xt+ys)\,dx\,dy=\lambda^2F_W(\lambda t,\lambda s)$ with $F_W(\xi)=\int_W e(x\cdot\xi)\,dx$, hence
$$\iint_Q|\widetilde{\mathcal D}_\lambda|=\iint_{[-\lambda/2,\lambda/2]^2}|F_W(\xi)|\,d\xi. \tag{1.1}$$
For a non-vertical side $\Gamma$ put $y_\Gamma(x)=\alpha_\Gamma x+\lambda\nu_\Gamma$ (the side $\lambda\Gamma$ of $\lambda W$ is the graph of $y_\Gamma$ over
$[\lambda a_\Gamma,\lambda b_\Gamma]$) and define the **boundary sum**
$$\beta_\Gamma(\tau)=\beta_{\Gamma,\lambda}(\tau)=\sum_{m\in\mathbb Z\cap(\lambda a_\Gamma,\lambda b_\Gamma)}\psi\big(\alpha_\Gamma m+\lambda\nu_\Gamma\big)\,e(m\tau),
\qquad B_\Gamma(t,s)=e(\lambda\nu_\Gamma s)\,\beta_\Gamma(t+\alpha_\Gamma s)=\sum_{m}\psi(y_\Gamma(m))\,e\big(mt+y_\Gamma(m)s\big).$$
Note $\int_{-1/2}^{1/2}|B_\Gamma(t,s)|\,dt=\|\beta_\Gamma\|_1$ for every $s$ (a $t$-interval of length 1 of a 1-periodic function), so
$\iint_Q|B_\Gamma|=\|\beta_\Gamma\|_1$.

### 1.3 Elementary facts
**(F1) Dirichlet sums.** For integers $N_1\le N_2$, $L=N_2-N_1+1$: $|\sum_{N_1}^{N_2}e(n\tau)|=|\sin\pi L\tau/\sin\pi\tau|\le\min(L,\frac1{2\|\tau\|})$,
so $\int_{\mathbb T}|\sum_{N_1}^{N_2}e(n\tau)|\,d\tau\le 2[\frac12+\int_{1/(2L)}^{1/2}\frac{d\tau}{2\tau}]=1+\log L$. Hence for any real interval
$I$ of length $\le x$, $\|\sum_{n\in I\cap\mathbb Z}e(n\cdot)\|_1\le\mathcal L(x)$.

**(F2) Continuous Dirichlet kernel.** For $A\le B$, $K(\tau)=\int_A^Be(x\tau)dx$ satisfies $|K(\tau)|\le\min(B-A,\frac1{\pi|\tau|})$; this majorant
is symmetric decreasing, so for every interval $J$ of length 1, $\int_J|K|\le\int_{-1/2}^{1/2}\min(B-A,\frac1{\pi|\tau|})d\tau\le\mathcal L(B-A)$
(for $B-A\ge 2/\pi$ the middle integral is $\frac2\pi(1+\log\frac{\pi(B-A)}2)\le\mathcal L(B-A)$; otherwise it is $\le B-A<1$).

**(F3) Sum minus integral.** Let $h(\tau)=\frac1{e(\tau)-1}-\frac1{2\pi i\tau}$, holomorphic on $|\tau|<1$ (removable singularity at 0),
$C_h=\sup_{|\tau|\le3/4}|h|<\infty$. For real $A<B$ and $E(\tau)=\sum_{m\in(A,B)\cap\mathbb Z}e(m\tau)-\int_A^Be(x\tau)dx$:
$|E(\tau)|\le C_0:=2+2C_h$ for $|\tau|\le\frac34$. *Proof.* If $(A,B)$ contains no integer, $|E|\le B-A\le1$. Else let $m_1,m_2$ be the least
and largest integers in $(A,B)$; for $\tau\ne0$,
$E=\frac{[e((m_2+1)\tau)-e(B\tau)]-[e(m_1\tau)-e(A\tau)]}{2\pi i\tau}+h(\tau)\,[e((m_2+1)\tau)-e(m_1\tau)]$, and
$0<m_2+1-B\le1$, $0<m_1-A\le1$, $|e(u\tau)-e(w\tau)|\le2\pi|\tau||u-w|$ give $|E|\le2+2C_h$; $E(0)\in[-1,1]$. $\square$

**(F4) Abel.** $\sum_{j=0}^Jje(j\tau)=JD_J(\tau)-\sum_{j=0}^{J-1}D_j(\tau)$ and $|D_j|\le\min(J+1,\frac1{2\|\tau\|})$ for $j\le J$, so
$\|\sum_{j=0}^Jje(j\cdot)\|_1\le2J\,\mathcal L(J)$.

**(F5) Shear lemma.** For $g\in L^1(\mathbb T)$, measurable $E\subset\mathbb T$ and reals $\alpha'\ne\alpha''$:
$$\iint_Q\mathbf 1_E(t+\alpha's)\,|g(t+\alpha''s)|\,dt\,ds\le\Big(1+\frac1{|\alpha'-\alpha''|}\Big)\mu(E)\,\|g\|_1,\qquad
\iint_Q\mathbf 1_E(t+\alpha s)|g(t+\alpha s)|\,dt\,ds=\int_E|g|.$$
*Proof.* For fixed $s$ substitute $u=t+\alpha''s$ (the $u$-range is an interval of length 1, integrand 1-periodic): the left side
equals $\int_{\mathbb T}|g(u)|\big[\int_{-1/2}^{1/2}\mathbf 1_E(u+\delta s)ds\big]du$, $\delta=\alpha'-\alpha''$ (Tonelli). The bracket is
$|\delta|^{-1}\int_{u-|\delta|/2}^{u+|\delta|/2}\mathbf 1_E\le|\delta|^{-1}\lceil|\delta|\rceil\mu(E)\le(1+|\delta|^{-1})\mu(E)$. The identity is the
same substitution with $\alpha'=\alpha''$. $\square$ (This is the inequality stated without proof in [NP, §6].)

**(F6) Weak type of partial Fourier sums of measures.** There is an absolute $C_K$ such that for every finite complex Borel
measure $\nu$ on $\mathbb T$, all integers $N_1\le N_2$ and $y>0$:
$\mu\{\tau:|\sum_{N_1\le n\le N_2}\hat\nu(n)e(n\tau)|>y\}\le C_K\|\nu\|/y$.
*Proof.* Kolmogorov's theorem (e.g. Zygmund, *Trigonometric Series*, Vol. I, Ch. IV; Katznelson, *An Introduction to Harmonic
Analysis*, Ch. III): $\mu\{|\tilde f|>y\}\le C\|f\|_1/y$ for $f\in L^1(\mathbb T)$, $\tilde f$ the conjugate function; for real-analytic $f$,
$\tilde f=\sum_n(-i\,\mathrm{sgn}\,n)\hat f(n)e(n\cdot)$ (absolutely convergent). For such $f$, $P_+f:=\sum_{n\ge0}\hat f(n)e(n\cdot)=\frac12(f+i\tilde f+\hat f(0))$,
so $\mu\{|P_+f|>y\}\le C\|f\|_1/y$; and $S_{[N_1,N_2]}f=e_{N_1}P_+(e_{-N_1}f)-e_{N_2+1}P_+(e_{-N_2-1}f)$ ($e_N(\tau)=e(N\tau)$), so
$\mu\{|S_{[N_1,N_2]}f|>y\}\le C_K\|f\|_1/y$. For a measure $\nu$ let $f_r=P_r*\nu$ (Poisson kernel, $0<r<1$): $f_r$ is real-analytic,
$\|f_r\|_1\le\|\nu\|$, $\hat f_r(n)=r^{|n|}\hat\nu(n)$, so $S_{[N_1,N_2]}f_r\to S_{[N_1,N_2]}\nu$ uniformly (finitely many coefficients). For
$y'<y$ and $r$ close to 1, $\{|S\nu|>y\}\subset\{|Sf_r|>y'\}$, whence $\mu\{|S\nu|>y\}\le C_K\|\nu\|/y'$; let $y'\uparrow y$. $\square$

## 2. Lemma A — the continuous kernel

**Lemma A.** Let $W$ be a polygon whose $s$ sides are pairwise non-parallel. Then for $R\ge2$
$$\iint_{[-R,R]^2}|F_W(\xi)|\,d\xi=\frac{2s}{\pi^3}\log^2R+O(\log R),\qquad\text{hence}\qquad
\iint_Q|\widetilde{\mathcal D}_\lambda|=\frac{2s}{\pi^3}\log^2\lambda+O(\log\lambda)\quad(\lambda\ge4)$$
(by (1.1) with $R=\lambda/2$, and $\log^2(\lambda/2)=\log^2\lambda+O(\log\lambda)$). For $W_\alpha$ ($s=3$, slopes $0,\infty,\alpha$) this is the second half
of Q1: $\iint_Q|\widetilde{\mathcal D}_\lambda|=\frac6{\pi^3}\log^2\lambda+O_\alpha(\log\lambda)$.

*Proof.* (a) *Edge formula.* Orient $\partial W$ so that $\operatorname{int}W$ is on the left; side $\Gamma$ runs from $P_\Gamma$ to $P'_\Gamma$,
$d_\Gamma=P'_\Gamma-P_\Gamma$, $\ell_\Gamma=|d_\Gamma|$; the outward normal is $n_\Gamma=(d_{\Gamma,2},-d_{\Gamma,1})/\ell_\Gamma$. With
$\operatorname{div}_x(\xi\,e(x\cdot\xi))=2\pi i|\xi|^2e(x\cdot\xi)$ and Gauss–Green for polygons (triangulate $\operatorname{int}W$; interior edges cancel),
for $\xi\ne0$, writing $[\xi,d]=\xi_1d_2-\xi_2d_1=\ell\,(\xi\cdot n)$:
$$F_W(\xi)=\sum_\Gamma G_\Gamma(\xi),\qquad G_\Gamma(\xi)=\frac{[\xi,d_\Gamma]\,\big(e(P'_\Gamma\cdot\xi)-e(P_\Gamma\cdot\xi)\big)}{(2\pi i)^2|\xi|^2\,(d_\Gamma\cdot\xi)},$$
using $\int_\Gamma e(x\cdot\xi)d\sigma=\ell_\Gamma\frac{e(P'_\Gamma\cdot\xi)-e(P_\Gamma\cdot\xi)}{2\pi i\,d_\Gamma\cdot\xi}$ (value $\ell_\Gamma e(P_\Gamma\cdot\xi)$ if $d_\Gamma\cdot\xi=0$). Hence
$$|G_\Gamma(\xi)|=\frac{|[\xi,d_\Gamma]|\,|\sin(\pi d_\Gamma\cdot\xi)|}{2\pi^2|\xi|^2|d_\Gamma\cdot\xi|}\le\frac{\ell_\Gamma}{2\pi^2|\xi|\,|d_\Gamma\cdot\xi|}.\tag{2.1}$$
(Checked on the unit square and on $W_\alpha$, where it reproduces $F=\frac1{(2\pi i)^2}[\frac{\alpha}{t(t+\alpha s)}-\frac{e(t)}{ts}+\frac{e(t+\alpha s)}{(t+\alpha s)s}]$;
also numerically against quadrature, `code_blindB/unit_tests.py`.)

(b) *Sectors.* Let $\theta_0\in(0,\pi/2]$ be the least angle between the lines spanned by two different sides, $\varepsilon=\sin(\theta_0/4)$,
$\Sigma_\Gamma=\{\xi\ne0:|d_\Gamma\cdot\xi|\le\varepsilon\ell_\Gamma|\xi|\}$ = the double cone of directions within angle $\theta_0/4$ of the line
$d_\Gamma^\perp$. Since the angle between lines is a metric on directions, the $\Sigma_\Gamma$ are pairwise disjoint. By (2.1),
$|G_{\Gamma'}(\xi)|\le(2\pi^2\varepsilon|\xi|^2)^{-1}$ whenever $\xi\notin\Sigma_{\Gamma'}$. Hence $|F_W|\le s(2\pi^2\varepsilon|\xi|^2)^{-1}$ off
$\bigcup\Sigma_\Gamma$, and $\big||F_W|-|G_\Gamma|\big|\le(s-1)(2\pi^2\varepsilon|\xi|^2)^{-1}$ on $\Sigma_\Gamma$; also $|F_W|\le\operatorname{area}W$
everywhere. Since $\{|\xi|\le R\}\subset[-R,R]^2\subset\{|\xi|\le\sqrt2R\}$ and $\int_{1\le|\xi|\le\sqrt2R}|\xi|^{-2}=2\pi\log(\sqrt2R)$,
$$\iint_{[-R,R]^2}|F_W|=\sum_\Gamma\iint_{\Sigma_\Gamma\cap\{1\le|\xi|\le R\}}|G_\Gamma|+O(\log R)+\sum_\Gamma O\Big(\iint_{\Sigma_\Gamma\cap\{R\le|\xi|\le\sqrt2R\}}|G_\Gamma|\Big).\tag{2.2}$$

(c) *Coordinates adapted to $\Gamma$.* Write $\xi=x\,u+y\,u^\perp$ with $u=d_\Gamma/\ell_\Gamma$, $u^\perp$ its rotation by $90^\circ$ (a rotation, so
measure preserving). Then $d_\Gamma\cdot\xi=\ell x$, $|[\xi,d_\Gamma]|=\ell|y|$ ($\ell=\ell_\Gamma$), $\Sigma_\Gamma=\{|x|\le\varepsilon'|y|\}$ with
$\varepsilon'=\tan(\theta_0/4)\le\tan(\pi/8)<\frac12$, and on $\Sigma_\Gamma$: $|y|\le|\xi|\le2|y|$. By (2.1)
$$|G_\Gamma|=\frac{|y|\,|\sin\pi\ell x|}{2\pi^2(x^2+y^2)|x|}\le\frac{\min(\pi\ell,1/|x|)}{2\pi^2|y|},\qquad
\int_{|x|\le X}\min(\pi\ell,\tfrac1{|x|})dx\le2\big(1+\log^+(\pi\ell X)\big),$$
so for $0<Y_1<Y_2$:
$\iint_{\Sigma_\Gamma\cap\{Y_1\le|y|\le Y_2\}}|G_\Gamma|\le\frac2{\pi^2}\log\frac{Y_2}{Y_1}\big(1+\log^+(\pi\ell\varepsilon'Y_2)\big)$. $\quad(2.3)$
Since $\Sigma_\Gamma\cap\{R\le|\xi|\le\sqrt2R\}\subset\{R/2\le|y|\le\sqrt2R\}$, the last sum in (2.2) is $O(\log R)$. Likewise
$\Sigma_\Gamma\cap\{1\le|\xi|\le R\}$ differs from $\Omega_\Gamma=\{|x|\le\varepsilon'|y|,\ 1\le|y|\le R\}$ only inside
$\{\frac12\le|y|\le1\}\cup\{\frac R2\le|y|\le R\}$, which costs $O(\log R)$ by (2.3).

(d) *Main term.* On $\Omega_\Gamma$ put $H=\frac{|\sin\pi\ell x|}{2\pi^2|x||y|}$; then $0\le H-|G_\Gamma|=H\frac{x^2}{x^2+y^2}\le\frac{|x|}{2\pi^2|y|^3}$, whose
integral over $|x|\le\varepsilon'|y|$ is $\le\frac{\varepsilon'^2}{2\pi^2|y|}$, total $O(\log R)$. With $K(Z)=\int_0^Z\frac{|\sin\pi w|}w dw$ and
$\int_{-X}^X\frac{|\sin\pi\ell x|}{|x|}dx=2K(\ell X)$:
$$\iint_{\Omega_\Gamma}H=\frac2{\pi^2}\int_1^R K(\ell\varepsilon'y)\frac{dy}y .$$
*Claim:* $K(Z)=\frac2\pi\log Z+O(1)$ uniformly for $Z\ge Z_0:=\ell\varepsilon'$. Indeed for $Z\ge1$,
$K(Z)=K(1)+\frac2\pi\log Z+\int_1^Z(|\sin\pi w|-\frac2\pi)\frac{dw}w$, and with $P(w)=\int_1^w(|\sin\pi v|-\frac2\pi)dv$ (1-periodic, since
$\int_k^{k+1}|\sin\pi v|=\frac2\pi$, and $|P|\le1$) the last integral is $\frac{P(Z)}Z+\int_1^Z\frac{P}{w^2}\in[-2,2]$; for $Z_0\le Z\le1$ both
$K(Z)\le\pi$ and $|\log Z|\le\log(1/Z_0)$. Therefore
$\iint_{\Omega_\Gamma}H=\frac2{\pi^2}\cdot\frac2\pi\cdot\frac{\log^2R}2+O(\log R)=\frac2{\pi^3}\log^2R+O(\log R)$. Summing over the $s$ sides gives
the lemma. $\square$

## 3. Column decomposition (all polygons)

**Lemma B (one column).** For real $y_1\le y_2$ and real $s$,
$$\sum_{n\in\mathbb Z\cap[y_1,y_2]}e(ns)=\int_{y_1}^{y_2}e(ns)dn-\psi(y_2)e(y_2s)-\psi(-y_1)e(y_1s)+2\pi is\int_{y_1}^{y_2}\psi(n)e(ns)dn,$$
and for $|s|\le\frac12$ the last term equals $-\sum_{r\ne0}c_r(s)\big(e(y_2(r+s))-e(y_1(r+s))\big)$ with $c_r(s)=\frac{s}{2\pi i\,r(r+s)}$,
$\sum_{r\ne0}|c_r(s)|\le c_*:=\frac{2\log2}{\pi}$.

*Proof.* $\psi$ is right-continuous of bounded variation with $d\psi=dn-\sum_{k\in\mathbb Z}\delta_k$. Integration by parts for
Stieltjes integrals over the closed interval (atoms at both endpoints included), with $f(n)=e(ns)$:
$\int_{[y_1,y_2]}f\,d\psi=f(y_2)\psi(y_2)-f(y_1)\psi(y_1^-)-\int_{y_1}^{y_2}\psi f'$, and $\psi(y^-)=-\psi(-y)$ for all real $y$ (check $y\notin\mathbb Z$
and $y\in\mathbb Z$ separately). Since $\int_{[y_1,y_2]}f\,d\psi=\int_{y_1}^{y_2}f-\sum_{k\in[y_1,y_2]}f(k)$ and $f'=2\pi isf$, the identity follows
(sanity checks: $y_1=y_2=0$; $[y_1,y_2]=[0.3,0.7]$). For the series: periodize $f\mathbf 1_{[y_1,y_2]}$ to
$\Phi(n)=\sum_kf(n+k)\mathbf 1_{[y_1,y_2]}(n+k)\in L^\infty(\mathbb T)$; Parseval with $\hat\psi(r)=-\frac1{2\pi ir}$ ($r\ne0$), $\hat\psi(0)=0$, gives
$\int_{y_1}^{y_2}\psi(n)e(ns)dn=\int_{\mathbb T}\psi\Phi=-\sum_{r\ne0}\frac1{2\pi ir}\int_{y_1}^{y_2}e(n(r+s))dn$, absolutely convergent as $|r+s|\ge\frac12$.
Multiply by $2\pi is$. Finally $\sum_{r\ne0}|c_r(s)|\le\frac1{2\pi}\sum_{r\ge1}\frac1{r(r-1/2)}=\frac1\pi\sum_{r\ge1}\frac1{r(2r-1)}=\frac{2\log2}\pi$. $\square$

**Proposition C.** Let $W$ be any polygon (parallel sides allowed) and $\lambda\ge3$. Then
$$\mathcal D_\lambda=\widetilde{\mathcal D}_\lambda-\sum_{\Gamma\ \text{non-vertical}}\varepsilon_\Gamma B_\Gamma+R_\lambda,\qquad\iint_Q|R_\lambda|\le C_W\log\lambda,\tag{3.1}$$
and, for $0<|s|\le\frac12$, $\int_{-1/2}^{1/2}|\widetilde{\mathcal D}_\lambda(t,s)|\,dt\le C_W\log\lambda/|s|$. $\quad(3.2)$

*Proof.* Let $M_{\rm exc}=\{m\in\mathbb Z:m/\lambda\in X_W\}$ ($|M_{\rm exc}|\le v$) and $\mathrm{col}(x)=\{y:(x,y)\in\lambda W\}$.

*Step 1 (structure of a column).* Let $x_0\notin\lambda X_W$. A point of the line $\{x=x_0\}$ in $\partial(\lambda W)$ is not a vertex, so it lies
in the relative interior of exactly one side (relative interiors are disjoint, and a non-vertex point of a side is in its relative
interior), which is non-vertical (vertical sides lie on lines $x\in\lambda X_W$); conversely every non-vertical $\Gamma$ with
$\lambda a_\Gamma<x_0<\lambda b_\Gamma$ meets the line once, at height $y_\Gamma(x_0)$. These finitely many heights are distinct; the open
segments of the line between them avoid $\partial(\lambda W)$, hence each lies in $\operatorname{int}(\lambda W)$ or outside $\lambda W$ (the two
unbounded ones outside). By the half-disc property, just above $y_\Gamma(x_0)$ the line is inside iff $\Gamma$ is a lower side, just
below iff $\Gamma$ is upper. Hence $\mathrm{col}(x_0)=\bigcup_{i}[y_{1,i},y_{2,i}]$ (disjoint, nondegenerate), the upper endpoints $y_{2,i}$ being
exactly the $y_\Gamma(x_0)$ with $\Gamma$ upper and the lower endpoints $y_{1,i}$ those with $\Gamma$ lower. Consequently, for $s\ne0$,
$$g(x_0,s):=\int_{\mathrm{col}(x_0)}e(ys)dy=\frac1{2\pi is}\sum_{\Gamma:\ \lambda a_\Gamma<x_0<\lambda b_\Gamma}\varepsilon_\Gamma\,e(y_\Gamma(x_0)s).\tag{3.3}$$

*Step 2 (apply Lemma B to each interval of each non-exceptional column).* Using $-\psi(-y)=\psi(y)+\mathbf 1_{\mathbb Z}(y)$, for
$m\notin M_{\rm exc}$ and $|s|\le\frac12$:
$$\sum_{n\in\mathrm{col}(m)}e(ns)=g(m,s)-\sum_\Gamma{}^{(m)}\varepsilon_\Gamma\psi(y_\Gamma(m))e(y_\Gamma(m)s)+\sum_{\Gamma\ \rm lower}{}^{(m)}\mathbf 1_{\mathbb Z}(y_\Gamma(m))e(y_\Gamma(m)s)
-\sum_{r\ne0}c_r(s)\sum_\Gamma{}^{(m)}\varepsilon_\Gamma e\big(y_\Gamma(m)(r+s)\big),$$
where $\sum^{(m)}$ runs over non-vertical sides with $\lambda a_\Gamma<m<\lambda b_\Gamma$.

*Step 3 (sum over $m$ with weights $e(mt)$).* $\mathcal D_\lambda=X+S_1-\sum_\Gamma\varepsilon_\Gamma B^\flat_\Gamma+Z+S_3$, where
$X=\sum_{m\in M_{\rm exc}}e(mt)\sum_{n\in\mathrm{col}(m)}e(ns)$; $S_1=\sum_{m\notin M_{\rm exc}}e(mt)g(m,s)$; $B^\flat_\Gamma$ is $B_\Gamma$ with
$m\in M_{\rm exc}$ removed; $Z=\sum_{\Gamma\ \rm lower}\sum_{m\notin M_{\rm exc},\,\lambda a_\Gamma<m<\lambda b_\Gamma,\,y_\Gamma(m)\in\mathbb Z}e(mt+y_\Gamma(m)s)$;
$S_3=-\sum_{r\ne0}c_r(s)\sum_\Gamma\varepsilon_\Gamma e(\lambda\nu_\Gamma(r+s))\sum_{m\in(\lambda a_\Gamma,\lambda b_\Gamma)\setminus M_{\rm exc}}e\big(m(t+\alpha_\Gamma(r+s))\big)$.

*Step 4 (estimates; $\mathcal L_\lambda:=\mathcal L(\lambda\operatorname{diam}W)\le C\log\lambda$).*
- $X$: for $m\in M_{\rm exc}$, $\mathrm{col}(m)$ is a compact subset of a line whose relative boundary lies in $\partial(\lambda W)$, which meets the
  line in at most $N_W$ connected pieces (points or segments). The left endpoints of two distinct components of $\mathrm{col}(m)$ cannot lie in
  the same piece (that piece would be a segment inside $\lambda W$ joining them), so $\mathrm{col}(m)$ is a union of at most $N_W$ intervals of
  length $\le\lambda\operatorname{diam}W$ and
  $\int_0^1|\sum_{n\in\mathrm{col}(m)}e(ns)|ds\le N_W\mathcal L_\lambda$ by (F1). So $\iint_Q|X|\le vN_W\mathcal L_\lambda$.
- $Z$: on a line of irrational slope there is at most one lattice point. If $\alpha_\Gamma=p/q$ ($q\ge1$, $\gcd(p,q)=1$), the lattice points of
  the line $y=y_\Gamma(x)$ are empty or $\{(m_0+jq,n_0+jp)\}_{j\in\mathbb Z}$; those counted form $j\in I$ ($I$ an integer interval, $|I|\le\lambda\operatorname{diam}W+1$)
  minus at most $v$ values. Since $(t,s)\mapsto qt+ps$ maps $\mu\otimes\mu$ on $\mathbb T^2$ to $\mu$ on $\mathbb T$ ($(q,p)\ne0$; compare Fourier
  coefficients), $\iint_Q|\sum_{j\in I}e(j(qt+ps))|=\|\sum_{j\in I}e(j\cdot)\|_1\le\mathcal L_\lambda$. So $\iint_Q|Z|\le N_W(\mathcal L_\lambda+v)$.
- $S_3$: for each $s$, $\int_{-1/2}^{1/2}|S_3|dt\le c_*N_W(\mathcal L_\lambda+v)$ by (F1).
- $B_\Gamma-B^\flat_\Gamma$: at most $v$ terms of modulus $\le\frac12$.
- $S_1-\widetilde{\mathcal D}_\lambda$: by Fubini and (3.3), for $s\ne0$,
  $\widetilde{\mathcal D}_\lambda(t,s)=\int e(xt)g(x,s)dx=\frac1{2\pi is}\sum_\Gamma\varepsilon_\Gamma e(\lambda\nu_\Gamma s)\int_{\lambda a_\Gamma}^{\lambda b_\Gamma}e(x(t+\alpha_\Gamma s))dx$
  and $S_1=\frac1{2\pi is}\sum_\Gamma\varepsilon_\Gamma e(\lambda\nu_\Gamma s)\sum_{m\in(\lambda a_\Gamma,\lambda b_\Gamma)\setminus M_{\rm exc}}e(m(t+\alpha_\Gamma s))$. The first
  formula and (F2) give (3.2). Let $A_*=\max_\Gamma|\alpha_\Gamma|$, $s_0=\min(\frac12,\frac1{4A_*})$. (i) $|s|\le\lambda^{-2}$: $|S_1|\le\sum_m|g(m,s)|\le
  C\lambda^2$ and $|\widetilde{\mathcal D}_\lambda|\le\lambda^2\operatorname{area}W$, contribution $\le C$. (ii) $\lambda^{-2}\le|s|\le s_0$: $|t+\alpha_\Gamma s|\le\frac34$,
  so by (F3) $|S_1-\widetilde{\mathcal D}_\lambda|\le N_W(C_0+v)/(2\pi|s|)$, contribution $\le C\log\lambda$. (iii) $s_0\le|s|\le\frac12$: by (F1),(F2) the
  $t$-integrals of $|S_1|$ and $|\widetilde{\mathcal D}_\lambda|$ are $\le N_W(\mathcal L_\lambda+v)/(2\pi s_0)$.

Collecting, $R_\lambda=X+(S_1-\widetilde{\mathcal D}_\lambda)+\sum_\Gamma\varepsilon_\Gamma(B_\Gamma-B_\Gamma^\flat)+Z+S_3$ has $\iint_Q|R_\lambda|\le C_W\log\lambda$. $\square$

*Triangle case.* For $W_\alpha$: the bottom side ($\alpha_\Gamma=0$, $\nu=0$, lower) gives $B=-\frac12\sum_{0<m<\lambda}e(mt)$; the vertical side gives
nothing; the hypotenuse ($y=\alpha x$ on $[0,1]$, upper) gives $B=\beta(t+\alpha s)$ with $\beta(\tau)=\sum_{0<m<\lambda}\psi(\alpha m)e(m\tau)$, and
$\|\beta-S_\lambda(\alpha;\cdot)\|_1\le1+\frac12\mathcal L(\lambda)$, $S_\lambda(\alpha;\tau)=\sum_{0\le m\le\lambda}\{\alpha m\}e(m\tau)$. So (3.1) is the [NP, §1]
formula $\mathcal D_\lambda=\widetilde{\mathcal D}_\lambda-S_\lambda(\alpha;t+\alpha s)+R$, $\iint|R|\le C\log\lambda$ (NP's draft has two harmless sign
slips: the sign of the $D_\lambda(t)$ term and of the sawtooth series).

## 4. Lemma D — inhomogeneous sums

For real $\alpha,\theta$ and an integer $J\ge2$ put $\beta_{\alpha,\theta,J}(\tau)=\sum_{j=0}^J\{\alpha j+\theta\}e(j\tau)$.

**Lemma D.** Let $p/q$ ($\gcd(p,q)=1$, $1\le q\le J$) satisfy $|q\alpha-p|<1/J$ (it exists by Dirichlet's theorem, which gives $1\le q\le J$ with
$|q\alpha-p|\le\frac1{J+1}$; reduce the fraction), $c=\lfloor q\theta\rfloor$, and let $\varphi_q$ be the
1-periodic continuous function with $\varphi_q(x)=x$ on $[0,\frac{q-1}q]$, linear from $\frac{q-1}q$ to $0$ on $[\frac{q-1}q,1]$. Then
- (D1) $\beta_{\alpha,\theta,J}=\sum_{k\in\mathbb Z}\hat\varphi_q(k)e(kc/q)D_J(\cdot+kp/q)+\mathcal R$ with $\|\mathcal R\|_1\le C\log J$ ($C$ absolute);
- (D2) $\|\beta_{\alpha,\theta,J}\|_1\le C\log^2J$, absolute $C$, uniformly in $\alpha,\theta$;
- (D3) if $\alpha=p/q$ then $\|\beta_{\alpha,\theta,J}\|_1\le C(1+\log q)\log J$, uniformly in $\theta$;
- (D4) $\mu\{|\beta_{\alpha,\theta,J}|>y\}\le C_1\log J/y$ for all $y>0$ ($C_1$ absolute);
- (D5) for $y_0>0$ and $E=\{|\beta_{\alpha,\theta,J}|>y_0\}$: $\mu(E)\le C_1\log J/y_0$ and $\int_{\mathbb T\setminus E}|\beta_{\alpha,\theta,J}|\le C_1\log J\,(1+\log^+\frac{y_0}{C_1\log J})$.
  With $y_0=C_1\log J\,e^{\sqrt{\log J}}$: $\mu(E)\le e^{-\sqrt{\log J}}$ and $\int_{\mathbb T\setminus E}|\beta|\le2C_1\log^{3/2}J$ ($J\ge3$).

*Proof.* $\varphi_q(k/q)=\{k/q\}$ for all $k\in\mathbb Z$. $\varphi_q''=q\delta_0-q\delta_{(q-1)/q}$, so $\hat\varphi_q(k)=\frac{q(1-e(k/q))}{(2\pi ik)^2}$ ($k\ne0$; NP's
formula up to the sign convention), $|\hat\varphi_q(k)|=\frac{q|\sin(\pi k/q)|}{2\pi^2k^2}\le\min(\frac1{2\pi|k|},\frac q{2\pi^2k^2})$, $\hat\varphi_q(0)=\frac{q-1}{2q}$; hence
$\sum_k|\hat\varphi_q(k)|\le2+\log q$ and the Fourier series of $\varphi_q$ converges absolutely. Put $\gamma=\alpha-p/q$ ($|\gamma|J<1/q$),
$\eta=\theta-c/q\in[0,\frac1q)$, $r_j=(pj+c)\bmod q$, $x_j=r_j/q=\varphi_q(\frac{pj+c}q)$, $\epsilon_j=\eta+\gamma j\in(-\frac1q,\frac2q)$ for $0\le j\le J$. Then
$\{\alpha j+\theta\}=\{x_j+\epsilon_j\}=x_j+\epsilon_j-\kappa_j$, $\kappa_j=\lfloor x_j+\epsilon_j\rfloor\in\{-1,0,1\}$; $\kappa_j=-1$ iff $r_j=0$ and $\epsilon_j<0$;
$\kappa_j=1$ iff $r_j=q-1$ and $\epsilon_j\ge\frac1q$ (as $1-x_j<\frac2q$ forces $r_j=q-1$). So
$$\beta_{\alpha,\theta,J}(\tau)=\sum_k\hat\varphi_q(k)e(\tfrac{kc}q)D_J(\tau+\tfrac{kp}q)+\eta D_J(\tau)+\gamma\sum_{j=0}^Jje(j\tau)-\sum_{j=0}^J\kappa_je(j\tau)$$
(interchange justified by absolute convergence). $\|\eta D_J\|_1\le\mathcal L(J)$; $|\gamma|\,\|\sum je(j\cdot)\|_1\le\frac1{qJ}2J\mathcal L(J)$ by (F4).
$\{j:r_j=r\}$ is one residue class mod $q$, on which $\epsilon_j$ is affine in $j$; so each of $\{j:\kappa_j=-1\}$, $\{j:\kappa_j=1\}$ is a set of
consecutive terms of an arithmetic progression of difference $q$, and $\sum_j\kappa_je(j\tau)$ is a combination of two sums
$e(j'\tau)\sum_{i=0}^{L}e(iq\tau)$, each of $L^1$-norm $\|D_L\|_1\le\mathcal L(J)$. This proves (D1), and (D2) follows with (F1):
$\|\beta\|_1\le(2+\log q)\mathcal L(J)+C\log J$, $q\le J$. (D3): if $\alpha=p/q$ and $J\ge q$, use this $p/q$ itself ($\gamma=0$, so
$\epsilon_j=\eta<\frac1q$ and $\kappa_j=0$); if $J<q$, (D2) gives $C\log^2J\le C\log q\log J$. (D4): the main term in (D1) is
$S_{[0,J]}\nu$ for $\nu=\sum_k\hat\varphi_q(k)e(kc/q)\delta_{-kp/q}$, $\|\nu\|\le2+\log q\le C\log J$; by (F6) and Chebyshev for $\mathcal R$,
$\mu\{|\beta|>2y\}\le\mu\{|S_{[0,J]}\nu|>y\}+\mu\{|\mathcal R|>y\}\le C\log J/y$. (D5): $\int_{E^c}|\beta|=\int_0^{y_0}\mu\{y<|\beta|\le y_0\}dy\le
\int_0^{y_0}\min(1,\frac{C_1\log J}y)dy$. $\square$

**Windows.** For real $A<B$ with $B-A\ge4$, real $\alpha,\theta$, and $\beta(\tau)=\sum_{m\in\mathbb Z\cap(A,B)}\psi(\alpha m+\theta)e(m\tau)$: with $m_0$ the
least integer in $(A,B)$ and $J+1$ the number of them ($B-A-2\le J\le B-A$),
$|\beta|=|\beta_{\alpha,\theta+\alpha m_0,J}-\frac12D_J|$. So (D2)–(D5) hold for $\beta$ with $\log J$ replaced by $C\log(B-A)$ (add the Dirichlet
kernel: $L^1$-norm $\le\mathcal L(J)$, weak type by Chebyshev). In particular, for every non-vertical side $\Gamma$ of a polygon and
$\lambda\ge\lambda_0(W)$:
$$\|\beta_\Gamma\|_1\le C\log^2\lambda;\qquad\|\beta_\Gamma\|_1\le C_\Gamma\log\lambda\ \text{ if }\alpha_\Gamma\in\mathbb Q;\qquad
\exists E_\Gamma:\ \mu(E_\Gamma)\le Ce^{-\sqrt{\log\lambda}},\ \int_{\mathbb T\setminus E_\Gamma}|\beta_\Gamma|\le C\log^{3/2}\lambda.\tag{4.1}$$
(All uniform in the shift $\lambda\nu_\Gamma$; window length $\lambda(b_\Gamma-a_\Gamma)$.) The $\psi$- versus $\{\cdot\}$-normalisation and open versus closed
windows change $\beta_\Gamma$ by at most two unimodular terms plus $\frac12\times$ a Dirichlet sum, i.e. by $O(\log\lambda)$ in $L^1$.

## 5. Separation lemmas

**Lemma E ($\widetilde{\mathcal D}_\lambda$ versus $s$-spread functions).** Let $\Phi$ be measurable on $Q$ with $\int_{-1/2}^{1/2}|\Phi(t,s)|dt\le M$ for every
$s$. Then for $\lambda\ge e^2$:
$\Big|\iint_Q|\widetilde{\mathcal D}_\lambda-\Phi|-\iint_Q|\widetilde{\mathcal D}_\lambda|-\iint_Q|\Phi|\Big|\le C_W\log\lambda\log\log\lambda+\frac{4M}{\log\lambda}$.

*Proof.* $\big||a-b|-|a|-|b|\big|\le2\min(|a|,|b|)\le2|a|\mathbf 1_{|s|\ge\delta}+2|b|\mathbf 1_{|s|<\delta}$. With $\delta=1/\log\lambda\le\frac12$, (3.2) gives
$\iint_{|s|\ge\delta}|\widetilde{\mathcal D}_\lambda|\le2C_W\log\lambda\log\frac1{2\delta}$, and $\iint_{|s|<\delta}|\Phi|\le2\delta M$. $\square$

**Lemma F (different slopes do not interact).** Let $g_1,\dots,g_k\in L^1(\mathbb T)$, $\alpha_1,\dots,\alpha_k$ pairwise distinct reals, $\theta_i\in\mathbb R$,
$|\omega_i|=1$, and $E_1,\dots,E_k\subset\mathbb T$ measurable. Then $H(t,s)=\sum_i\omega_ie(\theta_is)g_i(t+\alpha_is)$ satisfies
$$\sum_i\|g_i\|_1\ \ge\ \iint_Q|H|\ \ge\ \sum_i\|g_i\|_1-\sum_i\int_{\mathbb T\setminus E_i}|g_i|-2\sum_{i\ne j}\Big(1+\frac1{|\alpha_i-\alpha_j|}\Big)\mu(E_j)\|g_i\|_1 .$$
*Proof.* Upper bound: triangle inequality and $\iint_Q|g_i(t+\alpha_is)|=\|g_i\|_1$. Lower bound: let $h_i=\omega_ie(\theta_is)g_i(t+\alpha_is)$,
$A_i=\{(t,s)\in Q:t+\alpha_is\in E_i\}$, $A_i'=A_i\setminus\bigcup_{j\ne i}A_j$ (pairwise disjoint). Then
$\iint_Q|H|\ge\sum_i\big[\iint_{A_i'}|h_i|-\sum_{j\ne i}\iint_{A_i}|h_j|\big]$ and $\iint_{A_i'}|h_i|\ge\iint_{A_i}|h_i|-\sum_{j\ne i}\iint_{A_j}|h_i|$.
By (F5), $\iint_{A_i}|h_i|=\|g_i\|_1-\int_{\mathbb T\setminus E_i}|g_i|$ and $\iint_{A_j}|h_i|\le(1+|\alpha_i-\alpha_j|^{-1})\mu(E_j)\|g_i\|_1$; relabel. $\square$

## 6. The decomposition theorem and Q1–Q3

**Theorem 6.1.** (a) For every polygon $W$ and $\lambda\ge3$:
$L_\lambda(W)=\iint_Q|\widetilde{\mathcal D}_\lambda|+\iint_Q\big|\sum_\Gamma\varepsilon_\Gamma B_\Gamma\big|+O(\log\lambda\log\log\lambda)$.
(b) If no two sides of $W$ are parallel ($s$ sides), then, unconditionally and for **all** slopes,
$$L_\lambda(W)=\frac{2s}{\pi^3}\log^2\lambda+\sum_{\Gamma:\ \alpha_\Gamma\notin\mathbb Q}\|\beta_\Gamma\|_1+O(\log^{3/2}\lambda).$$

*Proof.* (a) By (3.1), $L_\lambda=\iint_Q|\widetilde{\mathcal D}_\lambda-\Phi|+O(\log\lambda)$ with $\Phi=\sum_\Gamma\varepsilon_\Gamma B_\Gamma$; $\int|\Phi(t,s)|dt\le
\sum_\Gamma\|\beta_\Gamma\|_1\le C\log^2\lambda$ by (4.1); apply Lemma E (for $3\le\lambda<\max(e^2,\lambda_0)$ all quantities are bounded and
$\log\lambda\log\log\lambda\ge\log3\,\log\log3>0$). (b) Rational non-vertical sides have $\|\beta_\Gamma\|_1\le C\log\lambda$ by (4.1), so
$\iint|\Phi|=\iint|\Phi_{\rm irr}|+O(\log\lambda)$, $\Phi_{\rm irr}=\sum_{\alpha_\Gamma\notin\mathbb Q}\varepsilon_\Gamma B_\Gamma$. The irrational slopes are pairwise
distinct; Lemma F with $g_\Gamma=\beta_\Gamma$, $E_\Gamma$ from (4.1) gives
$\iint|\Phi_{\rm irr}|=\sum\|\beta_\Gamma\|_1+O(\log^{3/2}\lambda)+O(e^{-\sqrt{\log\lambda}}\log^2\lambda)$. Lemma A finishes. $\square$

### 6.2 Q1 — VALID (unconditional)
Apply Theorem 6.1(a) to $W_\alpha$, $\alpha>0$ arbitrary. By the triangle case of §3, $\Phi=-B_{\rm bottom}+\beta(t+\alpha s)$ with
$\iint|B_{\rm bottom}|\le\frac12\mathcal L(\lambda)$ and $\|\beta\|_1=I_\lambda(\alpha)+O(\log\lambda)$; since $\iint_Q|\beta(t+\alpha s)|=\|\beta\|_1$,
$$L_\lambda(W_\alpha)=\iint_Q|\widetilde{\mathcal D}_\lambda|+I_\lambda(\alpha)+O(\log\lambda\log\log\lambda),\qquad \iint_Q|\widetilde{\mathcal D}_\lambda|=\frac6{\pi^3}\log^2\lambda+O(\log\lambda)$$
(Lemma A, $s=3$). Constants depend on $\alpha$ through $s_0=\min(\frac12,\frac1{4\alpha})$ and the angles of $W_\alpha$. The input
$I_\lambda(\alpha)=O(\log^2\lambda)$ (NP's "well-known" bound) is (D2). For integers $3\le\lambda<e^2$ the statement is trivial.

### 6.3 Q2 — VALID, conditional on (T)
If $\mu(\alpha)=2$ (irrational), (T) gives $I_\lambda(\alpha)=\frac2{\pi^3}\log^2\lambda+o(\log^2\lambda)$, so by Q1
$L_\lambda(W_\alpha)=\frac8{\pi^3}\log^2\lambda+o(\log^2\lambda)$. Since $\lambda W_\alpha\cap\mathbb Z^2=\{0\le m\le\lambda,\,0\le n\le\alpha m\}$ depends only on
$\lfloor\lambda\rfloor$, the limit $L_\lambda/\log^2\lambda\to8/\pi^3$ also holds along real $\lambda\to\infty$. The golden ratio $\frac{1+\sqrt5}2=[1;1,1,\dots]$ has bounded
partial quotients, so $|\alpha-p/q|\ge c/q^2$ and $\mu=2$; $W_\alpha$ then has a side of irrational slope and the limit exists. Only the homogeneous
part of (T) is used here.

### 6.4 Q3 — VALID, conditional on (T)
Let $W$ have $s$ sides, no two parallel, the irrational slopes $\alpha_\Gamma$ ($s'$ of them) all with $\mu(\alpha_\Gamma)=2$. For such $\Gamma$,
$\beta_\Gamma$ equals, up to $O(\log\lambda)$ in $L^1$ (§4, last sentence), $\sum_{M_1\le m\le M_2}\{\alpha_\Gamma m+\theta\}e(m\tau)$ with $\theta=\lambda\nu_\Gamma$,
$M_1,M_2$ the extreme integers of $(\lambda a_\Gamma,\lambda b_\Gamma)$, $M_2-M_1=\lambda(b_\Gamma-a_\Gamma)+O(1)$ and
$\max(|M_1|,|M_2|)\le\rho_\Gamma(M_2-M_1)$ for $\lambda\ge\lambda_0$, $\rho_\Gamma=\frac{2\max(|a_\Gamma|,|b_\Gamma|)+1}{b_\Gamma-a_\Gamma}$. The shift $\theta$ varies with
$\lambda$, so the uniformity of (T) in $\theta$ is genuinely needed (uniformity in the window is automatic: shifting the window only
changes $\theta$, by the reduction in §4). (T) gives $\|\beta_\Gamma\|_1=\frac2{\pi^3}\log^2\lambda+o(\log^2\lambda)$, and Theorem 6.1(b) gives
$$L_\lambda(W)=\frac{2}{\pi^3}(s+s')\log^2\lambda+o(\log^2\lambda).\qquad\square$$
Vertical and horizontal sides are rational and enter only through $s$ (Lemma A).

## 7. Numerical sanity checks (evidence only — never used in the proofs)

Code: `code_blindB/polykernel.py` (chunked FFT; midpoint rule on $Q$ with oversampling 4; oversampling 8 changes the values by
$\lesssim0.1\%$), `unit_tests.py` (edge formula vs quadrature to ~$10^{-14}$, also $10^{-7}$ from a line; lattice sets vs brute force),
`run_triangle.py`, `run_polygon.py`, `fit_dtilde.py`. Columns: $L=L_\lambda$, $\widetilde{}=\iint_Q|\widetilde{\mathcal D}_\lambda|$, $R=\iint_Q|R_\lambda|$ from (3.1),
"sep" $=\iint|\widetilde{\mathcal D}_\lambda-\Phi|-\iint|\widetilde{\mathcal D}_\lambda|-\iint|\Phi|$, "int" $=\iint|\Phi|-\sum_\Gamma\|\beta_\Gamma\|_1$ (all non-vertical sides),
"tot" $=L-\iint|\widetilde{\mathcal D}_\lambda|-\sum_{\rm irr}\|\beta_\Gamma\|_1$.

**Triangle $W_\alpha$, $\alpha=\frac{1+\sqrt5}2$** (Q1):

| λ | L | ∬\|D̃\| | R | R/log λ | I_λ(α) | L−∬\|D̃\|−I_λ | (L−∬\|D̃\|−I_λ)/(log λ·loglog λ) | ∬\|D̃\|−(6/π³)log²λ |
|---|---|---|---|---|---|---|---|---|
| 8 | 4.0135 | 3.1602 | 2.4320 | 1.170 | 1.3685 | −0.515 | −0.338 | 2.323 |
| 32 | 7.0761 | 5.7920 | 3.4228 | 0.988 | 2.0162 | −0.732 | −0.170 | 3.468 |
| 128 | 11.2130 | 9.1834 | 4.5555 | 0.939 | 2.9683 | −0.939 | −0.123 | 4.628 |
| 512 | 16.2544 | 13.3338 | 5.5115 | 0.884 | 4.1095 | −1.189 | −0.104 | 5.803 |
| 1024 | 19.1652 | 15.6805 | 5.9970 | 0.865 | 4.7719 | −1.287 | −0.096 | 6.383 |
| 2048 | 22.3175 | 18.2168 | 6.5135 | 0.854 | 5.4925 | −1.392 | −0.090 | 6.967 |
| 4096 | 25.6828 | 20.9380 | 7.0522 | 0.848 | 6.2190 | −1.474 | −0.084 | 7.550 |

The remainder of Proposition C is $\approx0.85\log\lambda$; the defect in (*) is $\approx-0.18\log\lambda$ (ratio to $\log\lambda$: $-0.191,-0.186,
-0.183,-0.177$ for $\lambda=512,\dots,4096$); $\iint|\widetilde{\mathcal D}_\lambda|-\frac6{\pi^3}\log^2\lambda$ increases by $\approx0.84$ per unit of
$\log\lambda$ (consistent with the $O(\log\lambda)$ of Lemma A).

**Triangle $W_\alpha$ for other $\alpha$** (Q1 is claimed for every $\alpha>0$): $\alpha=1$ (rational, $I_\lambda(1)=0$) and $\alpha=0.110001$ (as
stored in double precision; at these $\lambda$ it behaves like an irrational with the extremely good approximation $11/100$,
$|\alpha-\frac{11}{100}|=10^{-6}$):

| α | λ | L | ∬\|D̃\| | R/log λ | I_λ(α) | L−∬\|D̃\|−I_λ | (L−∬\|D̃\|−I_λ)/(log λ·loglog λ) |
|---|---|---|---|---|---|---|---|
| 1 | 16 | 4.6694 | 4.0308 | 1.034 | 0 | 0.639 | 0.226 |
| 1 | 256 | 11.3590 | 10.6206 | 0.859 | 0 | 0.738 | 0.078 |
| 1 | 2048 | 18.4384 | 17.5212 | 0.814 | 0 | 0.917 | 0.059 |
| 0.110001 | 16 | 2.7722 | 1.7996 | 0.799 | 1.4971 | −0.525 | −0.186 |
| 0.110001 | 256 | 8.8979 | 6.7640 | 0.740 | 3.3822 | −1.248 | −0.131 |
| 0.110001 | 2048 | 15.9651 | 12.5010 | 0.722 | 5.0742 | −1.610 | −0.104 |

(Intermediate values $\lambda=64,1024$ fit the same pattern.) In all cases the defect of (*) is a small, slowly varying multiple of
$\log\lambda$.

**Triangle with two irrational sides** (vertices $(0,0),(1,0),(x_2,\phi x_2)$, $x_2=\sqrt2/(\phi+\sqrt2)$; slopes $0,-\sqrt2,\phi$):

| λ | L | ∬\|D̃\| | R/log λ | sep | int | tot | tot/log λ |
|---|---|---|---|---|---|---|---|
| 16 | 4.7405 | 3.8589 | 0.832 | −0.983 | −0.767 | −0.351 | −0.127 |
| 64 | 8.3887 | 6.7309 | 0.742 | −1.342 | −1.134 | −0.752 | −0.181 |
| 256 | 13.1332 | 10.3461 | 0.706 | −1.684 | −1.446 | −1.075 | −0.194 |
| 1024 | 19.1157 | 14.7233 | 0.691 | −2.027 | −1.707 | −1.303 | −0.188 |

**Quadrilateral with four irrational sides, no two parallel** (vertices $(0,0)$, $(1,-1/\phi)$, $(1.5,-1/\phi+\frac{1+\sqrt2}2)$, $(0.6,0.6\phi)$;
slopes $-1/\phi,\ 1+\sqrt2,\ -0.42416\ldots,\ \phi$; two lower and two upper sides):

| λ | L | ∬\|D̃\| | R/log λ | sep | int | tot | tot/log λ |
|---|---|---|---|---|---|---|---|
| 16 | 6.1604 | 4.9161 | 0.466 | −0.803 | −1.542 | −1.940 | −0.700 |
| 64 | 11.1392 | 8.4420 | 0.416 | −1.169 | −2.411 | −2.887 | −0.694 |
| 256 | 17.8418 | 12.9611 | 0.417 | −1.469 | −3.304 | −3.836 | −0.692 |
| 1024 | 26.3336 | 18.4726 | 0.398 | −1.711 | −4.131 | −4.652 | −0.671 |

**Leading coefficient of $\iint_Q|\widetilde{\mathcal D}_\lambda|$** (Lemma A; `fit_dtilde.py`, $\lambda=16,32,\dots,4096$, least squares
$a\log^2\lambda+b\log\lambda+c$): $W_\phi$: $a=0.19567$; two-irrational-side triangle: $a=0.19532$; theory $6/\pi^3=0.19351$;
quadrilateral ($s=4$, values of the quadrilateral table above, $\lambda=16,\dots,1024$): $a=0.25830$, theory $8/\pi^3=0.25801$. The normalised
residual $(\iint|\widetilde{\mathcal D}_\lambda|-\frac6{\pi^3}\log^2\lambda)/\log\lambda$ decreases monotonically and flattens
($W_\phi$: $1.044\to0.912$; other triangle: $0.856\to0.778$), as expected for an $O(\log\lambda)$ error with a positive constant term.

In both polygons the interaction defect between different slopes is $\approx-0.25\log\lambda$ resp. $\approx-0.6\log\lambda$ (a vanishing fraction of
$\log^2\lambda$; the proof gives $O(\log^{3/2}\lambda)$), and the total defect of Theorem 6.1(b) is $O(\log\lambda)$ in this range. The 2-D
integrals $\iint_Q|B_\Gamma|$ agree with the 1-D norms $\|\beta_\Gamma\|_1$ to 3–4 digits (grid check). These runs do not test (T).

## 8. Comparison with [NP]; remarks; weak points

1. *[NP] §1 (derivation of (*)).* Same mechanism as Proposition C specialised to $W_\alpha$ (semi-discrete kernel $S_1$, integration by
   parts in $n$, sawtooth series), and the same separation at $|s|=1/\log\lambda$. Differences: I use the closed-interval Euler–Maclaurin
   formula with $\psi$ (symmetric in the two endpoints), which handles every polygon, exceptional columns and lattice points on lower
   sides; [NP]'s draft has two harmless sign slips. The input "$I_\lambda=O(\log^2\lambda)$" that [NP] call well known is proved in their §3;
   it is (D2) here (uniform in $\alpha$ and in the shift).
2. *[NP] §2 (5) and §3.* My (D4)–(D5) are their weak-type/concentration argument, extended to shifted sums; the only new point is
   the bookkeeping of the carries $\kappa_j$ (the "several Dirichlet kernels in the error term" mentioned in [NP] §6).
3. *[NP] §6 outline.* [NP] use trapezoids under each side relative to a horizontal line; their identity
   $\chi_W=\sum\varepsilon(\Gamma)\chi_{T(\Gamma)}+\sum_{\varepsilon(\Gamma)=-1}\chi_\Gamma$ ignores the vertical segments over vertices where closed trapezoids
   overlap — harmless (1-D Dirichlet kernels), and handled here by the exceptional columns $X$. Their separation of different slopes
   via (5) and the shear inequality is exactly Lemma F + (F5) (same constant $\frac{1+|\alpha'-\alpha''|}{|\alpha'-\alpha''|}$). Their treatment of
   *parallel* sides (invariant means $\mathcal M_\alpha$, Proposition 2) is not needed for Q3 and was not reconstructed.
4. *[NP] §0 item 2 (continuous kernel, attributed to earlier work).* Lemma A proves it, with error $O(\log\lambda)$, for polygons without
   parallel sides.
5. *By-product.* Theorem 6.1(b) holds for **all** slopes (Liouville ones included): for a polygon without parallel sides the
   existence of $\lim L_\lambda/\log^2\lambda$ is equivalent to the existence of $\lim\sum_{\rm irr}\|\beta_\Gamma\|_1/\log^2\lambda$, and it reduces the
   polygon question entirely to 1-D shifted sums. With [NP] Prop. (4) (when its proof is redone for shifted sums) this is
   consistent with non-existence for slopes of exponent $>2$; not claimed here.
6. *Weak points for an auditor.* (i) (F6) rests on Kolmogorov's theorem (classical; the passage to measures is written out).
   (ii) The polygon class of §1.1 (regular closed, no vertex inside a side). Lower-dimensional appendages would add 1-D sums along
   segments, $O(\log\lambda)$ in $L^1$ — not needed for Q1–Q3. (iii) Q3 uses (T) with its uniformity in $\theta$ (the shift
   $\lambda\nu_\Gamma+\alpha_\Gamma m_0$ moves with $\lambda$); Q2 uses only the homogeneous case $\theta=0$, window $[0,\lambda]$. (iv) The constant
   $2s/\pi^3$ of Lemma A uses that every side has its own sector; with parallel sides the sector of a direction is shared and the
   constant changes ([NP] Prop. 2 I) — irrelevant for Q1–Q3 (a triangle never has parallel sides).

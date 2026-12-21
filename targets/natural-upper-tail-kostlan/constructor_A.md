Curated by Paata Ivanisvili

# The upper tail of the nodal count of Kostlan's ensemble at speed $n$ (N095) — Constructor C

**STATUS: PROVED** (complete written proof of Theorems 1–5 and Proposition 12.9 below; audit pending). Tags as in `targets/ROLES.md`. Version 1, Monday 21 December 2026, 14:05 PT.
Repository files used (both audited): **[KU]** = `targets/kostlan-upper-tail/constructor_A.md` (version 2), **[KL]** = `targets/kostlan-lower-tail/constructor_A.md`.
The brief `targets/NATURAL_SPEED_BRIEF.md` is not used as a source; §13 lists where this proof departs from it.

## 0. Statements

Kostlan's ensemble on $\mathbb S^m$, $m\ge2$: $f=f_n$ is the centred Gaussian homogeneous polynomial of degree $n$ in $m+1$ variables with $\mathbb Ef(x)f(y)=(x\cdot y)^n$.
$N(f)$ is the number of connected components of $Z(f)=\{x\in\mathbb S^m:f(x)=0\}$, $\nu=\nu_{BF}(m)$ is the Nazarov–Sodin constant of the Bargmann–Fock field on $\mathbb R^m$,
$V_n=\operatorname{vol}(\mathbb S^m)n^{m/2}$, so $\mathbb EN(f_n)=(\nu+o(1))V_n$.

> **Theorem 1 ($m=2$; the natural speed).** For every $\varepsilon>0$ there are $c>0$, $C<\infty$ such that for all $n\ge1$: $\ \mathbb P\{N(f_n)>(\nu+\varepsilon)4\pi n\}\le Ce^{-cn}$.

> **Theorem 2 (every $m\ge2$; speed $n$).** For every $m\ge2$ and $\varepsilon>0$ there are $c>0$, $C<\infty$ such that for all $n\ge1$: $\ \mathbb P\{N(f_n)>(\nu+\varepsilon)V_n\}\le Ce^{-cn}$.

> **Theorem 3 (joint exponential tails, $m=2$; this is Lemma U\_K$^{(k)}$ of [KU] §12.10 for $k=m=2$).** Let $m=2$, $R\ge1$. There are $C<\infty$, $c>0$ depending only on $R$ such that for all $n\ge1$, every finite family
> of charts $(c_a,O_a)_{a\in\mathcal S}$ with pairwise projective angles $\delta(c_a,c_b)\ge2/\sqrt n$, all compact convex $E_a\subset\bar B(0,R)\subset\mathbb R^2$ and all integers $\kappa_a\ge1$:
> $$\mathbb P\{N(P_{c_a,O_a};E_a)\ge\kappa_a\ \ \forall a\in\mathcal S\}\le\prod_{a\in\mathcal S}Ce^{-c\kappa_a}.$$
> For $m\ge3$ the same holds with the right side replaced by $C^{|\mathcal S|}\exp(-c(\sum_a\kappa_a)^{2/m})$.

> **Theorem 4 (core estimate, every $m\ge2$).** Let $R,A\ge1$, $\eta>0$. There are $M\in\mathbb N$, $c>0$, $C<\infty$ depending only on $(m,R,A,\eta)$ such that for all $n\ge1$ and every finite family $(c_j)_{j\in\mathcal J}$ in $\mathbb S^m$
> (repetitions allowed) with $\#\{j:\delta(c_j,x)\le R/\sqrt n\}\le A$ for all $x\in\mathbb S^m$:
> $$\mathbb P^*\Big\{\sum_{j\in\mathcal J}\big(\#(Y\cap\mathfrak B_R(c_j))-M\big)_+\ge\eta n^{m/2}\Big\}\le Ce^{-cn}.$$

Here $Y$ is the set of *peaks* (§2; one for every nodal domain in projective space), $\mathfrak B_R(c)$ is the ball of radius $R$ in the natural chart at $c$ (§1), and $\mathbb P^*$ is outer probability.

> **Theorem 5 (every level; stated in full in 12.3).** For every $m\ge2$, $t\in\mathbb R$, $\varepsilon>0$ the number $N_t(f_n)$ of components of $\{x\in\mathbb S^m:f_n(x)=t\}$ satisfies $\mathbb P\{N_t(f_n)>(\nu_t+\varepsilon)V_n\}\le Ce^{-cn}$, where $\nu_t$ is the density of components of $\{F=t\}$ for the Bargmann–Fock field $F$ on $\mathbb R^m$; $\nu_0=\nu_{BF}$.

> **Proposition 12.9 (optimality for $m=2$).** For $m\ge2$ and every $\Lambda_0<\infty$: $\mathbb P\{N(f_n)\ge\Lambda_0V_n\}\ge e^{-Cn^{m/2}}$ for $n\ge n_0$. So for $m=2$ the speed $n$ in Theorem 1 cannot be improved, for any $\varepsilon>0$.

Corollaries (12.1, 12.2): two-sided concentration at speed $n$ for every $m\ge2$ (with [KL] Theorem A), which for $m=2$ is the natural speed; the same upper tail for components of diameter $\ge\delta/\sqrt n$ (trivially, $N^{\ge\delta}\le N$).

*Reading order.* Theorems 1–4 are proved in §§1–11 and do not use §12. Theorem 5 is written as a complete list of changes to §§2–11 together with four short lemmas.

*Outline.* A cell with many components sits in a maximal ball of radius $r\ge1$ (natural units) that contains at least $C_0r^{2m}$ peaks. In such a ball polynomial approximation of degree $D\asymp(\text{load})^{1/m}\gg r^2$ forces most peaks to have tiny
values $|f|\le e^{-cD}$ (§4), with a gain that grows if the peaks cluster (§5). One picks $k=\lceil r^2\rceil$ of the peaks so that the total smallness $\approx e^{-ckD}$ beats the blow-up of the joint density of $(f,\nabla f)$ at $k$ points, which is at most
$\exp(Ck^2+C\sum_{\rm pairs}\log\frac{2r}{|x-y|})$, also jointly for many separated balls (§6). A first-moment bound (§7) gives probability $\exp(-c\,C_0^{1/m}\log C_0\sum r_i^4)$ for a family of loaded balls, and a union bound over Vitali families (§8) finishes the core. The bulk of the
argument is the one of [KU] (§§10, 11).

## 1. Setting and quoted facts

**1.1 Conventions.** $C,c>0$ denote constants that depend only on $m$ and may change from line to line; numbered constants are fixed. $\mathbb P^*$ is outer probability (monotone, countably subadditive, equal to $\mathbb P$ on events). $z\cdot w=\sum z_iw_i$ is bilinear on
$\mathbb C^{m+1}$; $\bar B(x,\rho)$ is a closed Euclidean ball. $\delta(x,y)=\arccos|x\cdot y|\in[0,\pi/2]$ is the projective angle, a metric on $\mathbb{RP}^m=\mathbb S^m/\{\pm1\}$; $\pi:\mathbb S^m\to\mathbb{RP}^m$. Points of $\mathbb S^m$ are identified with their classes when only $\delta$ matters. For $c\in\mathbb S^m$, $r>0$:
$$\mathfrak B_r(c)=\{x\in\mathbb S^m:\sqrt n\tan\delta(x,c)\le r\},$$
$$x\in\mathfrak B_r(c)\Rightarrow\delta(x,c)\le r/\sqrt n;\qquad\delta(x,c)\le t/\sqrt n,\ t\le\sqrt n\ \Rightarrow\ x\in\mathfrak B_{2t}(c)\tag{1.1}$$
($\arctan s\le s$; $\tan s\le2s$ on $[0,1]$).

**1.2 Packing.** If $\mathcal A\subset\mathbb S^m$ has pairwise projective angles $\ge\tau/\sqrt n$, $0<\tau\le2$, then for all $x\in\mathbb S^m$, $t\ge0$
$$\#\{a\in\mathcal A:\delta(a,x)\le t/\sqrt n\}\le C_m\Big(\frac{1+t}\tau\Big)^m,\qquad|\mathcal A|\le C_m\tau^{-m}n^{m/2}.\tag{1.2}$$
*Proof.* Replace $a$ by $\pm a$ so that $d(a,x)=\delta(a,x)$ ($d$ the geodesic distance). The balls $B_d(a,\tau/(2\sqrt n))$ are disjoint ($d\ge\delta$) and lie in $B_d(x,(t+\tau/2)/\sqrt n)$; compare volumes ($c\varrho^m\le\operatorname{vol}B_d(\cdot,\varrho)$ for $\varrho\le\pi/2$, $\le C\varrho^m$ always). For the second bound compare with
$\operatorname{vol}(\mathbb S^m)$. $\square$

**1.3 Charts** ([KU] §3). For $c\in\mathbb S^m$ and a linear isometry $O:\mathbb R^m\to c^\perp$ (extended $\mathbb C$-linearly):
$$\psi_{c,O}(u)=\frac{c+Ou/\sqrt n}{|c+Ou/\sqrt n|},\qquad P_{c,O}(w)=f\Big(c+\frac{Ow}{\sqrt n}\Big)\ (w\in\mathbb C^m),\qquad f^{c,O}=f\circ\psi_{c,O}=\varrho P_{c,O}\ \text{on }\mathbb R^m,\quad\varrho(u)=(1+|u|^2/n)^{-n/2}\in[e^{-|u|^2/2},1].\tag{1.3}$$
$P_{c,O}$ is a polynomial with real coefficients, of degree $\le n$. $\psi_{c,O}$ is a diffeomorphism of $\mathbb R^m$ onto the hemisphere $\{x\cdot c>0\}$ and $\tan\delta(\psi_{c,O}(u),c)=|u|/\sqrt n$, so $\pi\circ\psi_{c,O}$ is a homeomorphism of $\mathbb R^m$ onto an open dense subset of $\mathbb{RP}^m$ and maps $\bar B(0,r)$ bijectively onto
$\pi(\mathfrak B_r(c))$. The *chart point* of $y\in\mathfrak B_r(c)$ is the $u\in\bar B(0,r)$ with $\pi\psi_{c,O}(u)=\pi(y)$; then $|f(y)|=|f^{c,O}(u)|$, as $f(-x)=(-1)^nf(x)$.
*Re-centring* ([KU] (3.5)): let $u_*\in\mathbb R^m$, $|u_*|\le n$, $c'=\psi_{c,O}(u_*)$, $O'$ an isometry onto $c'^\perp$. On a half-space $H_*\ni u_*$ there is an injective projective map $T'$ with $f^{c,O}=f^{c',O'}\circ T'$ and $\psi_{c,O}=\psi_{c',O'}\circ T'$, $T'(u_*)=0$, $\|DT'(u_*)\|\le1$, $\|D^2T'(u_*)\|\le2$;
$T'$ maps segments onto segments; and if $|u_*||h|\le n/2$ then $u_*+h\in H_*$ and $|T'(u_*+h)|\le2|h|$.

**1.4 Covariances** ([KU] (3.1), (3.2)). For $z\in\mathbb C^{m+1}$, $\varphi\in\mathbb R$ let $X(z,\varphi)=\operatorname{Re}(e^{i\varphi}f(z))$. Then $\sup_\varphi X(z,\varphi)=|f(z)|$ and $|\operatorname{Cov}(X(z,\varphi),X(z',\varphi'))|\le\max(|z\cdot\bar z'|^n,|z\cdot z'|^n)$.

**1.5 Theorems used.**
- (T1) *Borell–TIS*: for a centred Gaussian family $(X_t)_{t\in T}$, $T$ countable, with $\sup X_t<\infty$ a.s. and $\sigma^2=\sup\operatorname{Var}X_t$: $\mathbb E\sup X_t<\infty$ and $\mathbb P\{\sup X_t\ge\mathbb E\sup X_t+u\}\le e^{-u^2/(2\sigma^2)}$, $u\ge0$ (Adler–Taylor, *Random Fields and Geometry*, Theorem 2.1.1).
- (T2) *Milnor* (Proc. Amer. Math. Soc. 15 (1964), 275–280, Theorem 3): if $X\subset\mathbb R^m$ is defined by polynomial inequalities $p_1\ge0,\dots,p_s\ge0$ of total degree $d=\sum\deg p_i$, the sum of the Betti numbers of $X$ is at most $\frac12(2+d)(1+d)^{m-1}$.
- (T3) For all $n\ge1$, $k\ge1$, Kostlan's ensemble on $\mathbb S^k$ a.s. has no singular zero (no $x$ with $f(x)=0$, $\nabla f(x)=0$): [KL] Lemma 10.2, last statement. *Reason:* for each $x$ the vector $(f(x),\nabla f(x))$ is Gaussian with covariance $\operatorname{diag}(1,n,\dots,n)$, so in a chart the density of $(f^{c,O},\nabla f^{c,O})(u)$ is bounded locally uniformly in $u$, and Bulinskaya's lemma applies to this $C^1$ map from a $k$-dimensional set to
  $\mathbb R^{k+1}$ (Adler–Taylor, Lemma 11.2.10; Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Proposition 6.11).
- (T4) *Jordan–Brouwer*: a compact connected embedded smooth hypersurface $\Gamma\subset\mathbb R^m$ has a complement with exactly two components, $D_\Gamma$ bounded and $E_\Gamma$ unbounded, and $\partial D_\Gamma=\partial E_\Gamma=\Gamma$ (Guillemin–Pollack, *Differential Topology*, Ch. 2 §5; Lima, Amer. Math. Monthly 95 (1988)).

**Lemma 1.1.** Let $p$ be a real polynomial on $\mathbb R^m$ of degree $\le d$. Then $\{p\ne0\}$ has at most $(1+2d)^m$ components.
*Proof.* Let $U_1,\dots,U_N$ be distinct components, $z_i\in U_i$, $\epsilon=\min p(z_i)^2>0$. The set $X=\{p^2-\epsilon\ge0\}$ is contained in $\{p\ne0\}$ and contains the $z_i$, which lie in distinct components of $\{p\ne0\}$, hence of $X$. By (T2), $N\le\frac12(2+2d)(1+2d)^{m-1}\le(1+2d)^m$. $\square$

## 2. Peaks

Fix an outcome for which $f$ has no singular zero (T3). $|f|$ and $Z(f)$ are invariant under $x\mapsto-x$. For every component $\mathcal D$ of $\mathbb{RP}^m\setminus\pi(Z(f))$ choose a maximum point $y_{\mathcal D}\in\overline{\mathcal D}$ of $|f|$; $Y$ is the set of these *peaks*. (No measurability of the choice is claimed; all bounds are for $\mathbb P^*$ and hold for every choice.)
We write $Y\cap\mathfrak B$ for $\{y\in Y:y\in\pi(\mathfrak B)\}$. For a polynomial $P$ on $\mathbb R^m$ and $E\subset\mathbb R^m$ let $N(P;E)$ be the number of components of $\{u\in\mathbb R^m:P(u)=0\}$ contained in $E$; by (1.3), $N(P_{c,O};E)=N(f^{c,O};E)$.

**Lemma 2.1.** Let $(c,O)$ be a chart, $P=P_{c,O}$.
(a) For compact convex $E\subset\mathbb R^m$: $N(P;E)\le\#(Y\cap\psi_{c,O}(E))$. In particular $N(P;E)\le\#(Y\cap\mathfrak B_r(c))$ if $E\subset\bar B(0,r)$.
(b) $|Y|\le(3n)^m$.
(c) If $y\in Y$ has chart point $u$ then $f^{c,O}(u)\ne0$ and $\nabla f^{c,O}(u)=0$.
(d) Two distinct peaks with chart points $u\ne u'$ are never in the same component of $\{P\ne0\}\subset\mathbb R^m$. In particular the segment $[u,u']$ contains a zero of $P$.
*Proof.* (c) $|f|>0$ on $\mathcal D$, so $|f(y_{\mathcal D})|>0$, $y_{\mathcal D}\in\mathcal D$, which is open; so $|f|$ has a local maximum with $f\ne0$ at $y_{\mathcal D}$, and $\nabla f=0$ there. In particular distinct domains have distinct peaks.
(d) If $u,u'$ were in one component of $\{P\ne0\}$, their images under the continuous map $\pi\psi_{c,O}$ would be in one component of $\mathbb{RP}^m\setminus\pi(Z(f))$, which has only one peak.
(b) Every $\mathcal D$ is open, so it meets the dense set $\pi\psi_{c,O}(\mathbb R^m)$ and contains the image of a component of $\{P\ne0\}$. By Lemma 1.1, $|Y|\le(1+2n)^m\le(3n)^m$.
(a) Let $\Gamma\subset E$ be a component of $Z(P)\cap\mathbb R^m$. At a zero, $\nabla f^{c,O}=\varrho\nabla P$, so $\nabla P\ne0$ on $Z(P)$; hence $\Gamma$ is a compact connected embedded smooth hypersurface with a collar $W\cong\Gamma\times(-1,1)$, $W\cap Z(P)=\Gamma$. $\mathbb R^m\setminus E$ is connected and unbounded ($m\ge2$) and misses $\Gamma$,
so $D_\Gamma\subset E$. The half collar $W\cap D_\Gamma$ is connected and misses $Z(P)$; let $\Omega_\Gamma$ be the component of $\mathbb R^m\setminus Z(P)$ containing it. Then $\Omega_\Gamma\subset D_\Gamma$ and $\Gamma\subset\partial\Omega_\Gamma$. *The map $\Gamma\mapsto\Omega_\Gamma$ is injective:* let $\Omega_\Gamma=\Omega_{\Gamma'}$, $\Gamma\ne\Gamma'$. Then
$\Gamma'\subset\partial\Omega_\Gamma\subset D_\Gamma\cup\Gamma$, so $\Gamma'\subset D_\Gamma$, and by symmetry $\Gamma\subset D_{\Gamma'}$. But $\Gamma'\subset D_\Gamma$ implies that the connected unbounded set $E_\Gamma\cup\Gamma$ misses $\Gamma'$, so $\Gamma\subset E_{\Gamma'}$, a contradiction. Since $\overline{\Omega_\Gamma}\subset E$ is compact and
$\partial\Omega_\Gamma\subset Z(P)$, the image $\pi\psi_{c,O}(\Omega_\Gamma)$ is open, connected and has its boundary in $\pi(Z(f))$: it is a component $\mathcal D$ of $\mathbb{RP}^m\setminus\pi(Z(f))$, and its peak lies in $\pi\psi_{c,O}(\Omega_\Gamma)\subset\pi\psi_{c,O}(E)$ by (c). Distinct $\Gamma$ give distinct $\mathcal D$ and distinct peaks. $\square$

## 3. Growth

Let $\alpha_0=\frac1{20}$. For $x\in\mathbb S^m$ and $\mathfrak B\subset\mathbb S^m$ put
$$M_x=\sup\big\{|f(x+v/\sqrt n)|\,e^{-4|v|^2}:\ v\in\mathbb C^{m+1},\ x\cdot v=0,\ |v|\le\alpha_0\sqrt n\big\},\qquad M(\mathfrak B)=\sup_{x\in\mathfrak B}M_x.$$
In a chart $(x,O)$, $v=Ow$: $|P_{x,O}(w)|\le M_xe^{4|w|^2}$ for $|w|\le\alpha_0\sqrt n$. Clearly $|f(x)|\le M_x$ and $M_{-x}=M_x$.

**Lemma 3.1 (kernel).** Let $\delta\in[0,\pi/2]$, $0\le\rho_1,\rho_2\le\sqrt n/10$, $q=\cos\delta+(\rho_1+\rho_2)\sin\delta/\sqrt n+\rho_1\rho_2/n$. Then $q^n\le e^{3(\rho_1^2+\rho_2^2)}e^{-n\delta^2/8}$.
*Proof.* Let $a=\sqrt n\delta$. If $\delta\le\pi/3$: $1-\cos\delta=2\sin^2(\delta/2)\ge0.45\delta^2$, so $n(q-1)\le-0.45a^2+(\rho_1+\rho_2)a+\rho_1\rho_2\le-0.25a^2+\frac54(\rho_1+\rho_2)^2+\rho_1\rho_2\le-0.25a^2+3(\rho_1^2+\rho_2^2)$, and $q^n\le e^{n(q-1)}$. If $\delta>\pi/3$: $q\le\frac12+0.2+0.01\le e^{-0.34}$ and
$q^n\le e^{-0.34n}\le e^{-n\delta^2/8}$ since $\delta^2/8\le\pi^2/32<0.31$. $\square$

**Lemma 3.2.** There are $C_1'\ge1$ and $n_1$, depending only on $m$, such that for $n\ge n_1$:
(a) $\mathbb EM(\mathfrak B_r(c))\le C_1'r^m$ for all $c$ and $1\le r\le\sqrt n$;
(b) if $(c_i,r_i)_{i\in I}$ is a finite family, $1\le r_i\le\sqrt n$, $\delta(c_i,c_{i'})\ge2(r_i+r_{i'})/\sqrt n$ for $i\ne i'$ and moreover $\sum_{i'\ne i}e^{-n\delta(c_i,c_{i'})^2/32}\le1$ for every $i$, and $t_i\ge2C_1'r_i^m$, then $\mathbb P\{M(\mathfrak B_{r_i}(c_i))>t_i\ \forall i\in I\}\le\prod_{i\in I}e^{-t_i^2/16}$.
*Proof.* (a) *One small ball.* Let $\Psi_a=\sup_{w\in\mathbb C^m}|P_{a,O}(w)|e^{-|w|^2}$ (independent of $O$). By [KU] (3.4), $P_{a,O}(w)\overset d=\sum_{|\beta|\le n}c_{n,\beta}\xi_\beta w^\beta/\sqrt{\beta!}$ with i.i.d. $N(0,1)$ variables and $0<c_{n,\beta}\le1$; since $\sup_{s\ge0}s^be^{-s^2}/\sqrt{b!}=(b/2e)^{b/2}/\sqrt{b!}\le2^{-b/2}$ ($b!\ge(b/e)^b$),
$\mathbb E\Psi_a\le\sum_\beta2^{-|\beta|/2}=(\sum_b2^{-b/2})^m$. *Claim:* $M_x\le e^3\Psi_a$ if $x\in\mathfrak B_1(a)$, $n\ge100$. We may take $x\cdot a>0$. Let $\delta=\delta(x,a)\le1/\sqrt n$, $z=x+v/\sqrt n$ with $x\cdot v=0$, $|v|\le\alpha_0\sqrt n$, and $\alpha=a\cdot z=\cos\delta+a\cdot v/\sqrt n$. As
$a\cdot v=(a-(a\cdot x)x)\cdot v$, $|a\cdot v|\le\sin\delta|v|\le|v|/\sqrt n$. So $|\alpha|\le1+|v|/n$, $|\alpha|^n\le e^{|v|}$, and $|\alpha|\ge1-\frac1{2n}-\frac{\alpha_0}{\sqrt n}\ge0.95$. Now $z=\alpha(a+Ow/\sqrt n)$ with $w=\sqrt nO^{\mathsf T}z/\alpha$, $|w|\le(\sqrt n\sin\delta+|v|)/0.95$, so $|w|^2\le2.3(1+|v|^2)$ and
$|f(z)|e^{-4|v|^2}=|\alpha|^n|P_{a,O}(w)|e^{-4|v|^2}\le e^{|v|-4|v|^2+2.3+2.3|v|^2}\Psi_a\le e^3\Psi_a$. *Large balls.* A maximal subset of $\mathfrak B_r(c)$ with pairwise angles $\ge\frac1{2\sqrt n}$ has at most $Cr^m$ points $a$ by (1.2), and the balls $\mathfrak B_1(a)$ cover $\mathfrak B_r(c)$ by (1.1). So $\mathbb EM(\mathfrak B_r(c))\le Cr^me^3\mathbb E\Psi_a$.
(b) $M(\mathfrak B_{r_i}(c_i))=\sup X_i$, $X_i(x,v,\varphi)=e^{-4|v|^2}X(x+v/\sqrt n,\varphi)$ over $x\in\mathfrak B_{r_i}(c_i)$, $x\cdot c_i>0$, $x\cdot v=0$, $|v|\le\alpha_0\sqrt n$; by continuity over a countable dense set of parameters; it is finite. For $z=x+v/\sqrt n$, $z'=x'+v'/\sqrt n$ and $\delta=\delta(x,x')$,
$|z\cdot\bar z'|$ and $|z\cdot z'|$ are at most $\cos\delta+(|v|+|v'|)\sin\delta/\sqrt n+|v||v'|/n$ ($|x\cdot v'|=|(x-(x\cdot x')x')\cdot v'|\le\sin\delta|v'|$), so by 1.4 and Lemma 3.1 the covariance of $X_i(x,v,\varphi)$ and $X_{i'}(x',v',\varphi')$ is at most $e^{-n\delta(x,x')^2/8}$. For $i=i'$ this is $\le1$. For $i\ne i'$,
$\delta(x,x')\ge\delta(c_i,c_{i'})-(r_i+r_{i'})/\sqrt n\ge\frac12\delta(c_i,c_{i'})$, so it is $\le e^{-n\delta(c_i,c_{i'})^2/32}$. Let $T=(\sum t_i^2)^{1/2}$, $\beta_i=t_i/T$, $\Upsilon=\sum\beta_iM(\mathfrak B_{r_i}(c_i))$, the supremum of the family $\sum_i\beta_iX_i(\cdot)$. By Schur's test each member has variance $\le1+1=2$. $\mathbb E\Upsilon\le\sum\beta_iC_1'r_i^m\le T/2$, and
$\Upsilon>T$ on the event in question. By (T1) its probability is $\le e^{-(T/2)^2/4}=\prod e^{-t_i^2/16}$. $\square$

**Lemma 3.3 (local consequences).** There is $C_2'=C_2'(m)$ such that for $n\ge n_1$ (enlarged if necessary):
(a) for every chart $(c,O)$, $|u|\le\sqrt n$, $x=\psi_{c,O}(u)$: $\|D^2f^{c,O}(u)\|\le C_2'M_x$;
(b) for $x\in\mathbb S^m$ and $|u|\le1$: $\|D^2f^{x,O}(u)\|\le C_2'M_x$;
(c) for $x\in\mathbb S^m$, $D\in\mathbb N$, $1\le D\le\alpha_0^2n$ and $0<\rho'\le\sqrt D/2$ the Taylor polynomial $T_D$ of $P_{x,O}$ at $0$ of degree $\le D$ satisfies $|P_{x,O}-T_D|\le M_x(\rho'/\sqrt D)^De^{4D}$ on $\{|w|\le\rho'\}$.
*Proof.* (b) $f^{x,O}$ extends to $|w|\le2$ as $(1+w\cdot w/n)^{-n/2}P_{x,O}(w)$, which is holomorphic there and bounded by $CM_x$ ($n\ge1600$, so $2\le\alpha_0\sqrt n$). Cauchy's estimates give the bound for $|u|\le1$, also for the gradient. (a) Re-centre at $u_*=u$: $f^{c,O}=f^{x,O'}\circ T'$, so $\|D^2f^{c,O}(u)\|\le\|D^2f^{x,O'}(0)\|+2|\nabla f^{x,O'}(0)|\le CM_x$ by the
proof of (b). (c) Let $p_j$ be the homogeneous part of degree $j$ of $P_{x,O}$. For $|w|\le\sqrt D$, $p_j(w)=\frac1{2\pi}\int_0^{2\pi}P_{x,O}(e^{i\theta}w)e^{-ij\theta}d\theta$, so $|p_j|\le M_xe^{4D}$ on $|w|\le\sqrt D\,(\le\alpha_0\sqrt n)$ and by homogeneity $|p_j|\le(\rho'/\sqrt D)^jM_xe^{4D}$ on $|w|\le\rho'$. Sum over $j>D$: $\sum_{j>D}(\rho'/\sqrt D)^j\le2(\rho'/\sqrt D)^{D+1}\le(\rho'/\sqrt D)^D$. $\square$

## 4. Most peaks in a crowded ball have tiny values

**Lemma 4.1.** There are $c_1\in(0,1)$, $C_1\ge1$, depending only on $m$, such that the following holds for $n\ge n_1$. Let $(c,O)$ be a chart, $1\le r\le\sqrt n/2$, $Y'\subset\bar B(0,r)$ the set of chart points of $Y\cap\mathfrak B_r(c)$, $M_*\ge M(\mathfrak B_r(c))$, and $G(y)=\log(M_*/|f^{c,O}(y)|)$ for $y\in Y'$. Then $G\ge0$, and
> **(H)** for $x\in Y'$, $0<\rho\le2r$, $q=\#(Y'\cap\bar B(x,\rho))$, $\lambda=\log\dfrac{q^{1/m}}{C_1\rho^2}$: if $q\ge2$ and $\lambda\ge1$, then $G(y)\ge c_1q^{1/m}\lambda$ for at least $q/2$ of the points $y\in Y'\cap\bar B(x,\rho)$.

*Proof.* $G\ge0$ because $|f(y)|\le M_y\le M_*$. Let $c_0=\min(\frac1{18},\frac{\alpha_0^2}3)$. Put $\hat x=\psi_{c,O}(x)$ and re-centre at $x$: since $|x|\cdot\rho\le2r^2\le n/2$, $T'$ maps $Y'\cap\bar B(x,\rho)$ injectively into $\bar B(0,2\rho)$, and the images are the chart points at $\hat x$ of the same peaks. Write $P=P_{\hat x,O'}$, $M=M_{\hat x}\le M_*$.
*Case 1: $c_0q^{1/m}\ge1$.* Let $D=\lfloor c_0q^{1/m}\rfloor\ge\frac12c_0q^{1/m}$. By Lemma 2.1(b), $q\le(3n)^m$, so $1\le D\le3c_0n\le\alpha_0^2n$. We require
$$C_1\ge2\cdot9e^{8}\cdot e^3/c_0,\qquad\text{so that}\qquad\frac D{9e^8\rho^2}\ge\frac{c_0C_1}{2\cdot9e^8}\,e^\lambda\ge e^{\lambda+3}.\tag{4.1}$$
In particular $3\rho\le\sqrt D/2$. Lemma 3.3(c) with $\rho'=3\rho$ gives $|P-T_D|\le\tau$ on $|w|\le3\rho$ with $\tau=M\exp(-\frac D2\log\frac D{9e^8\rho^2})\le Me^{-\frac D2(\lambda+3)}$.
*At most $(9D)^m$ of the points $u\in T'(Y'\cap\bar B(x,\rho))$ have $|P(u)|>2\tau$.* Let $p(u)=(T_D(u)^2-\tau^2)(9\rho^2-|u|^2)$, of degree $\le2D+2$. If $|u|\le2\rho$ and, say, $P(u)>2\tau$, then $T_D(u)>\tau$, and on the component $U$ of $\{p\ne0\}$ that contains $u$ we have $|\cdot|<3\rho$ and $T_D>\tau$ (neither factor vanishes on the connected set $U$), so $P\ge T_D-\tau>0$ on $U$. The same holds with
$-P$. So $U$ is a connected subset of $\{P\ne0\}$, and by Lemma 2.1(d) different peaks give different components $U$. By Lemma 1.1 there are at most $(1+2(2D+2))^m\le(9D)^m$ of them.
As $D\le q^{1/m}/18$, $(9D)^m\le2^{-m}q\le q/2$. For the other points, at least $q/2$ in number, $|f(y)|\le|P(u)|\le2\tau$ (by (1.3), $\varrho\le1$), so $G(y)\ge\frac D2(\lambda+3)-\log2\ge\frac D2\lambda\ge\frac{c_0}4q^{1/m}\lambda$.
*Case 2: $c_0q^{1/m}<1$.* From $\lambda\ge1$, $\rho^2\le q^{1/m}/(eC_1)\le1/(c_0C_1)\le\frac1{16}$ by (4.1). Let $y,y'$ be two different points of $Y'\cap\bar B(x,\rho)$, $u,u'$ their images under $T'$; $|u|,|u'|\le2\rho\le\frac12$. By Lemma 2.1(d) the segment $[u,u']$ contains a zero $z$ of $f^{\hat x,O'}$, and $\nabla f^{\hat x,O'}(u)=0$ (Lemma 2.1(c)). Taylor's formula and Lemma 3.3(b) give
$|f(y)|=|f^{\hat x,O'}(u)-f^{\hat x,O'}(z)|\le\frac12C_2'M|u-z|^2\le8C_2'M_*\rho^2$. As $q\ge2$, this applies to every $y\in Y'\cap\bar B(x,\rho)$. So $G(y)\ge\log\frac1{8C_2'\rho^2}=\lambda+\log\frac{C_1}{8C_2'q^{1/m}}\ge\lambda\ge c_0q^{1/m}\lambda$, if also $C_1\ge8C_2'/c_0$.
Take $c_1=c_0/4$ and $C_1=\max(18e^{11}/c_0,8C_2'/c_0)$. $\square$

## 5. The averaging lemma (deterministic)

For $x\ne y$ in $\bar B(0,r)$ let $\ell(x,y)=\log\dfrac{2r}{|x-y|}\ge0$. For a finite set $Y'$, $\operatorname{avg}G$ is the mean over $Y'$ and $\operatorname{avg}\ell$ the mean over the ordered pairs $x\ne y$ of $Y'$.

**Lemma 5.1.** Let $m\ge2$, $c_1\in(0,1)$, $C_1\ge1$. There are $c_2\in(0,1)$ and $C_2\ge1$ depending only on $(m,c_1,C_1)$ such that: if $r\ge1$, $C_0\ge C_2$, $Y'\subset\bar B(0,r)\subset\mathbb R^m$ is finite with $\mathcal K:=|Y'|\ge C_0r^{2m}$, and $G:Y'\to[0,\infty)$ satisfies (H) with these $c_1,C_1$, then
$$\operatorname{avg}G\ \ge\ c_2\,\mathcal K^{1/m}\max(\lambda_0,\operatorname{avg}\ell),\qquad\lambda_0:=\frac1{2m}\log C_0.\tag{5.1}$$
*Proof.* Let $C_2\ge\max(e^{2m},(4C_1)^{2m})$, so $\lambda_0\ge1$ and $\log\frac{C_0^{1/m}}{4C_1}\ge\lambda_0$. Let $\rho_t=2r2^{-t}$, $q_t(x)=\#(Y'\cap\bar B(x,\rho_t))\ge1$, $\mu_t(x)=\log\frac{q_t(x)^{1/m}}{C_1\rho_t^2}$, $t=0,1,2,\dots$; $q_0(x)=\mathcal K$. Put $s=\operatorname{avg}G/\mathcal K^{1/m}$.
*Step 1.* $\sum_{x\in Y'\cap\bar B(y,\rho)}1/q(x,\rho)\le A_m$ for all $y\in Y'$, $\rho>0$, where $q(x,\rho)=\#(Y'\cap\bar B(x,\rho))$: cover $\bar B(y,\rho)$ by $A_m$ sets $B'$ of diameter $\le\rho$; for $x\in Y'\cap B'$, $q(x,\rho)\ge\#(Y'\cap B')$, so each $B'$ contributes at most $1$. By (H), for $x$ with $q_t(x)\ge2$, $\mu_t(x)\ge1$ the mean of $G$ over
$Y'\cap\bar B(x,\rho_t)$ is $\ge\frac{c_1}2q_t(x)^{1/m}\mu_t(x)$. Summing over $x$ and exchanging sums,
$$\operatorname{avg}_x\big[q_t^{1/m}\mu_t\mathbf 1\{q_t\ge2,\mu_t\ge1\}\big]\le\frac2{c_1}\cdot\frac1{\mathcal K}\sum_{y}G(y)\sum_{x\in Y'\cap\bar B(y,\rho_t)}\frac1{q_t(x)}\le B_1\operatorname{avg}G,\qquad B_1=2A_m/c_1.\tag{5.2}$$
For $t=0$: $\mu_0(x)=\log\frac{\mathcal K^{1/m}}{4C_1r^2}\ge\log\frac{C_0^{1/m}}{4C_1}\ge\lambda_0\ge1$, so $s\ge\lambda_0/B_1$. This is half of (5.1).
*Step 2.* If $q_t(x)\ge2$ and $q_t(x)\ge2^{-mt}\mathcal K$, then $\mu_t(x)\ge\log\frac{2^{-t}\mathcal K^{1/m}4^t}{4C_1r^2}\ge\lambda_0+t\log2\ge1$. By (5.2),
$$\operatorname{avg}_x\Big[\Big(\frac{q_t}{\mathcal K}\Big)^{1/m}\mathbf 1\{q_t\ge2,\ q_t\ge2^{-mt}\mathcal K\}\Big]\le w_t:=\frac{B_1s}{\lambda_0+t\log2}.\tag{5.3}$$
*Step 3.* Let $\eta_t(x)=\frac{q_t(x)-1}{\mathcal K-1}\le\frac{q_t(x)}{\mathcal K}$ and $g(t)=\operatorname{avg}_x\eta_t(x)$, the proportion of ordered pairs $x\ne y$ with $|x-y|\le\rho_t$; $g(0)=1$, and $g(t)=0$ for large $t$. *Claim:* $\max_x\eta_{t+1}(x)\le g(t)^{1/2}$. Let $q'=q_{t+1}(x)$. For each of the $q'$ points $y\in Y'\cap\bar B(x,\rho_{t+1})$ we have
$\bar B(y,\rho_t)\supset\bar B(x,\rho_{t+1})$, so $q_t(y)\ge q'$; hence $g(t)\ge\frac{q'}{\mathcal K}\cdot\frac{q'-1}{\mathcal K-1}\ge\eta_{t+1}(x)^2$. Split $\operatorname{avg}\eta_{t+1}$ according to $q_{t+1}<2^{-m(t+1)}\mathcal K$ or not (and note $\eta_{t+1}=0$ if $q_{t+1}=1$); in the second part write $\eta_{t+1}\le(\max\eta_{t+1})^{1-\frac1m}(q_{t+1}/\mathcal K)^{1/m}$ and use (5.3):
$$g(t+1)\le2^{-m(t+1)}+g(t)^{\theta}\,w_{t+1},\qquad\theta=\frac12\Big(1-\frac1m\Big)\in[\tfrac14,\tfrac12).\tag{5.4}$$
*Step 4.* Let $p=\frac1{1-\theta}=\frac{2m}{m+1}$; **$p>1$ because $m\ge2$**. *Claim:* there is $B=B(m)$ with $g(t)\le B(w_t^p+2^{-t})$ for all $t\ge0$. For $t=0$ take $B\ge1$. Induction: $w_t\le2w_{t+1}$ since $\lambda_0\ge\log2$; $(a+b)^\theta\le a^\theta+b^\theta$; and $p\theta+1=p$. So
$$g(t)^\theta w_{t+1}\le B^\theta w_t^{p\theta}w_{t+1}+B^\theta2^{-\theta t}w_{t+1}\le B^\theta2^{p\theta}w_{t+1}^p+B^\theta(2^{-t}+w_{t+1}^p),$$
the last term by Young's inequality with exponents $1/\theta$ and $1/(1-\theta)=p$. With (5.4), $g(t+1)\le B^\theta(2^{p\theta}+1)w_{t+1}^p+(1+2B^\theta)2^{-(t+1)}\le B(w_{t+1}^p+2^{-(t+1)})$ if $B$ is large depending on $m$ ($\theta<1$).
*Step 5.* If $\rho_{t'+1}<|x-y|\le\rho_{t'}$ then $\ell(x,y)\le(t'+1)\log2=\log2\cdot\#\{t\ge0:|x-y|\le\rho_t\}$. So $\operatorname{avg}\ell\le\log2\sum_{t\ge0}g(t)$. As $g\le1$, $g(t)\le\min(1,Bw_t^p)+B2^{-t}$, and $w_t\le\frac{B_1s}{t\log2}$ for $t\ge1$; since $p>1$, $\sum_{t\ge1}\min(1,(X/t)^p)\le C_p(1+X)$ for all $X\ge0$, so
$\operatorname{avg}\ell\le C(1+s)\le C(1+B_1)s$, the last step because $s\ge\lambda_0/B_1\ge1/B_1$. $\square$

**Corollary 5.2 (choice of $k$ points).** Let $C_*\ge1$. There is $C_3=C_3(m,c_1,C_1,C_*)\ge C_2$ such that if in Lemma 5.1 $C_0\ge C_3$ and $k=\lceil r^2\rceil$, there is $S\subset Y'$ with $|S|=k$ and
$$\sum_{y\in S}G(y)-C_*\sum_{\{x,y\}\subset S,\,x\ne y}\ell(x,y)\ \ge\ \mathsf Y(r):=\frac{c_2}2\,C_0^{1/m}\lambda_0\,r^4.$$
*Proof.* $k\le2r^2\le\mathcal K$. For a uniformly random $k$-subset $S$ the expectation of the left side is $k\operatorname{avg}G-C_*\binom k2\operatorname{avg}\ell\ge k\operatorname{avg}G\,(1-\frac{C_*k}{2c_2\mathcal K^{1/m}})\ge\frac k2\operatorname{avg}G$, because $\frac{C_*k}{2c_2\mathcal K^{1/m}}\le\frac{C_*}{c_2C_0^{1/m}}\le\frac12$ for $C_0\ge(2C_*/c_2)^m$. And
$\frac k2\operatorname{avg}G\ge\frac{r^2}2c_2C_0^{1/m}r^2\lambda_0$. $\square$

## 6. Joint densities of $(f,\nabla f)$ at clusters of points in separated balls

**6.1 The Hilbert space.** $\mathcal H$ is the space of real homogeneous polynomials of degree $n$ on $\mathbb R^{m+1}$ with the inner product that makes $\{(n!/\alpha!)^{1/2}x^\alpha\}$ orthonormal (Bombieri's norm). $f$ is the standard Gaussian vector of $\mathcal H$. So for linear functionals $u_1,\dots,u_N$ on $\mathcal H$ the vector $(u_a(f))$ is centred Gaussian with covariance
matrix $UU^{\mathsf T}$, $U:\mathcal H\to\mathbb R^N$, $Uh=(u_a(h))_a$. The reproducing kernel $(x\cdot y)^n$ is $O(m+1)$-invariant, hence so is the norm, and for each chart $(c,O)$ the polynomials
$$e_\beta^{c}(x)=\Big(\frac{n!}{(n-|\beta|)!\,\beta!}\Big)^{1/2}(c\cdot x)^{n-|\beta|}(O^{\mathsf T}x)^\beta,\qquad\beta\in\mathbb Z^m_{\ge0},\ |\beta|\le n,\tag{6.1}$$
form an orthonormal basis. For $h\in\mathcal H$ write $P^h_c(w)=h(c+Ow/\sqrt n)$, $w\in\mathbb C^m$ (so $P^f_c=P_{c,O}$). Then $P_c^{e_\beta}(w)=c_{n,\beta}w^\beta/\sqrt{\beta!}$ with $c_{n,\beta}^2=\prod_{j<|\beta|}(1-\frac jn)$, and $c_{n,\beta}^2\ge2^{-|\beta|}$ for $|\beta|\le n/2$. For $d\le n$ let $\mathcal H^{(d)}_c=\operatorname{span}\{e^c_\beta:|\beta|\le d\}=\{h:\deg P^h_c\le d\}$ and $\Pi^{(d)}_c$
the orthogonal projection onto it.

**Lemma 6.1.** For $1\le d\le n/2$ and $h\in\mathcal H$: $\|\Pi_c^{(d)}h\|\le C2^d\sup\{|P_c^h(w)|:|w|\le\sqrt{md}\}$.
*Proof.* If $P^h_c(w)=\sum h_\beta w^\beta$, then $\|\Pi_c^{(d)}h\|^2=\sum_{|\beta|\le d}h_\beta^2\beta!/c_{n,\beta}^2\le\sum_{|\beta|\le d}h_\beta^2\beta!2^{|\beta|}$. Cauchy's estimate on the polydisc $\{|w_l|\le\sqrt d\}$ gives $|h_\beta|\le d^{-|\beta|/2}\sup|P^h_c|$, and $\beta!\le d^{|\beta|}$ for $|\beta|\le d$. There are at most $(d+1)^m\le C2^d$ indices, so the sum is $\le C4^d\sup^2$. $\square$

**Lemma 6.2 (interpolation with doubled nodes; Kergin's polynomial in Micchelli's form, proved here).** Let $x_1,\dots,x_k\in\bar B(0,r)\subset\mathbb R^m$ (any positions). There is a linear map $\mathcal L$ from real polynomials on $\mathbb C^m$ to real polynomials of degree $\le2k-1$ such that for every $g$: (i) $\mathcal Lg-g$ and its gradient vanish at every $x_b$;
(ii) $\sup_{|w|\le\rho}|\mathcal Lg|\le2\sup\{|g(w)|:|w|\le r+2e(\rho+r)\}$ for every $\rho\ge0$.
*Proof.* Let $(y_1,\dots,y_{2k})=(x_1,x_1,x_2,x_2,\dots,x_k,x_k)$. For $a_1,\dots,a_{j+1}\in\mathbb C^m$ let $\int_{[a_1\dots a_{j+1}]}F=\int_{\sigma_i\ge0,\sum\sigma_i\le1}F\big(\sum_{i\le j}\sigma_ia_i+(1-\sum_{i\le j}\sigma_i)a_{j+1}\big)d\sigma_1\cdots d\sigma_j$ (total mass $1/j!$; $F(a_1)$ if $j=0$), and $D_v=\sum v_l\partial_l$. For a polynomial $F$,
$$\int_{[a_1\dots a_jw]}F-\int_{[a_1\dots a_ja_{j+1}]}F=\int_{[a_1\dots a_{j+1}w]}D_{w-a_{j+1}}F:\tag{6.2}$$
integrate the right side first in $\sigma_{j+1}\in[0,\mu]$, $\mu=1-\sum_{i\le j}\sigma_i$; the integrand is $-\frac{d}{d\sigma_{j+1}}F(\sum_{i\le j}\sigma_ia_i+\sigma_{j+1}a_{j+1}+(\mu-\sigma_{j+1})w)$. Define
$$\mathcal Lg(w)=\sum_{j=0}^{2k-1}\int_{[y_1\dots y_{j+1}]}D_{w-y_1}\cdots D_{w-y_j}g$$
(for fixed $w$ the vectors $w-y_i$ are constant), a real polynomial in $w$ of degree $\le2k-1$, linear in $g$. Applying (6.2) successively to $F=D_{w-y_1}\cdots D_{w-y_j}g$, $a_i=y_i$, $j=0,\dots,2k-1$, and adding,
$$g(w)-\mathcal Lg(w)=\int_{[y_1\dots y_{2k}w]}D_{w-y_1}\cdots D_{w-y_{2k}}g=\sum_{l_1,\dots,l_{2k}}\prod_{i=1}^{2k}(w-y_i)_{l_i}\int_{[y_1\dots y_{2k}w]}\partial_{l_1}\cdots\partial_{l_{2k}}g.$$
The last integrals are polynomials in $w$ and every $x_b$ occurs twice among the $y_i$, so each summand vanishes to second order at $x_b$: (i). (ii) Let $|w|\le\rho$, $v_i=w-y_i$, $|v_i|\le\rho+r$, $|a|\le r$, $\mathsf S=\sup_{|w'|\le r+2e(\rho+r)}|g|$. For $j\ge1$, $\zeta\mapsto g(a+\sum_{i\le j}\zeta_iv_i)$ is bounded by $\mathsf S$ on $|\zeta_i|\le2e/j$, so Cauchy's estimate gives
$|D_{v_1}\cdots D_{v_j}g(a)|\le(j/2e)^j\mathsf S\le2^{-j}j!\,\mathsf S$. The simplex has mass $1/j!$, so the $j$-th term of $\mathcal Lg(w)$ is $\le2^{-j}\mathsf S$. $\square$

**Lemma 6.3 (decay away from the centre).** Let $c,c'\in\mathbb S^m$, $d\le n/2$, $h\in\mathcal H_c^{(d)}$, $0\le\rho\le\sqrt n/10$. Then $\sup_{|w|\le\rho}|P^h_{c'}(w)|\le6^de^{4\rho^2}e^{-n\delta(c,c')^2/32}\|h\|$.
*Proof.* Changing the sign of $c'$ we may assume $c\cdot c'=\cos\delta$, $\delta=\delta(c,c')$. Let $z=c'+O'w/\sqrt n$, $|w|\le\rho$. Then $|c\cdot z|\le q:=\cos\delta+\rho\sin\delta/\sqrt n$ and $|O^{\mathsf T}z|\le\sin\delta+\rho/\sqrt n$. By (6.1), Cauchy–Schwarz and $\sum_{|\beta|=j}\frac{j!}{\beta!}|v^\beta|^2=|v|^{2j}$,
$$|h(z)|^2\le\|h\|^2\sum_{|\beta|\le d}|e_\beta^c(z)|^2=\|h\|^2\sum_{j\le d}\binom nj|c\cdot z|^{2(n-j)}|O^{\mathsf T}z|^{2j}.$$
For $j\le d\le n/2$, $n\le2(n-j)\le2n$, so by Lemma 3.1 ($\rho_1=\rho$, $\rho_2=0$) $|c\cdot z|^{2(n-j)}\le\max(q^n,q^{2n})\le e^{6\rho^2-n\delta^2/8}$. With $b=n|O^{\mathsf T}z|^2\le2n\delta^2+2\rho^2$: $\sum_{j\le d}\binom nj|O^{\mathsf T}z|^{2j}\le\sum_{j\le d}\frac{b^j}{j!}\le32^d\sum_j\frac{(b/32)^j}{j!}\le32^de^{n\delta^2/16+\rho^2/16}$.
So $|h(z)|^2\le\|h\|^232^de^{7\rho^2-n\delta^2/16}$. $\square$

**Lemma 6.4 (one ball).** There is $C_5=C_5(m)$ such that: let $1\le r$, $k=\lceil r^2\rceil$, $d=2k-1\le n/2$, $x_1,\dots,x_k\in\bar B(0,r)$ distinct, and $\mathsf D:\mathcal H_c^{(d)}\to\mathbb R^{(m+1)k}$, $\mathsf Dh=(P^h_c(x_b),\nabla P^h_c(x_b))_{b\le k}$. Then $\det(\mathsf D\mathsf D^{\mathsf T})\ge\exp\big(-C_5k^2-4(m+1)\sum_{b'<b}\ell(x_b,x_{b'})\big)$.
*Proof.* For $b'<b$ let $e_{bb'}=\frac{x_b-x_{b'}}{|x_b-x_{b'}|}$ and
$$p_{b,0}(w)=\prod_{b'<b}\Big(\frac{(w-x_{b'})\cdot e_{bb'}}{|x_b-x_{b'}|}\Big)^2,\qquad p_{b,l}(w)=(w-x_b)_l\,p_{b,0}(w)\quad(1\le l\le m).$$
Degrees are $\le2k-1=d$, so there are $h_{b,l}\in\mathcal H^{(d)}_c$ with $P^{h_{b,l}}_c=p_{b,l}$. All $p_{b,l}$ vanish to second order at $x_{b'}$, $b'<b$; $p_{b,0}(x_b)=1$; $p_{b,l}(x_b)=0$, $\partial_jp_{b,l}(x_b)=\delta_{jl}$. So the matrix $\mathsf D\Theta$, $\Theta e_{(b,l)}=h_{b,l}$, is block triangular with diagonal blocks of determinant $1$. By Cauchy–Binet and Cauchy–Schwarz,
$1=\det(\mathsf D\Theta)^2\le\det(\mathsf D\mathsf D^{\mathsf T})\det(\Theta^{\mathsf T}\Theta)$, and $\det(\Theta^{\mathsf T}\Theta)\le\prod\|h_{b,l}\|^2$ (Hadamard). For $|w|\le\sqrt{md}\le2\sqrt mr$ ($d\le4r^2$), $|p_{b,0}(w)|\le\prod_{b'<b}\big(\frac{(2\sqrt m+1)r}{|x_b-x_{b'}|}\big)^2\le C^k\exp(2\sum_{b'<b}\ell(x_b,x_{b'}))$, and $|p_{b,l}|\le Cr$ times this. By Lemma 6.1 ($\Pi h=h$),
$\log\|h_{b,l}\|\le Ck+\log(Cr)+2\sum_{b'<b}\ell(x_b,x_{b'})$, and $\log r\le r^2\le k$. Sum over the $(m+1)k$ pairs $(b,l)$. $\square$

**Constants.** $\gamma_1:=1+2e(2\sqrt m+1)$, $\gamma_2:=\frac1{10\gamma_1}\,(<\frac1{16})$. A family $(c_i,r_i)_{i\in I}$ is **admissible with constant $L$** if $I$ is finite, $1\le r_i\le\gamma_2\sqrt n$ and $\delta(c_i,c_{i'})\ge L(r_i+r_{i'})/\sqrt n$ for $i\ne i'$.

**Proposition 6.5 (many balls).** There is $L=L(m)\ge2$ such that for every admissible family with constant $L$, $k_i=\lceil r_i^2\rceil$ and distinct points $x_{i,1},\dots,x_{i,k_i}\in\bar B(0,r_i)$ ($i\in I$), the Gaussian vector $\big(P_{c_i,O_i}(x_{i,b}),\nabla P_{c_i,O_i}(x_{i,b})\big)_{i\in I,b\le k_i}$ has a density bounded by
$$\prod_{i\in I}\exp\Big(C_6k_i^2+2(m+1)\sum_{b<b'}\ell_i(x_{i,b},x_{i,b'})\Big),\qquad\ell_i(x,y)=\log\frac{2r_i}{|x-y|},\quad C_6=C_6(m).$$
Moreover $\sum_{i'\ne i}e^{-n\delta(c_i,c_{i'})^2/64}\le\frac12$ for every $i\in I$.
*Proof.* Let $d_i=2k_i-1\le4r_i^2\le4\gamma_2^2n\le n/2$, $\mathcal H_i=\mathcal H^{(d_i)}_{c_i}$, $\Pi_i=\Pi^{(d_i)}_{c_i}$, $N_i=(m+1)k_i$, $N=\sum N_i$, $U_i:\mathcal H\to\mathbb R^{N_i}$, $U_ih=(P^h_{c_i}(x_{i,b}),\nabla P^h_{c_i}(x_{i,b}))_b$, $\mathsf D_i=U_i|_{\mathcal H_i}$, and let $\mathsf R_i:\mathcal H\to\mathcal H_i$ be the linear map with $P^{\mathsf R_ih}_{c_i}=\mathcal L_i[P^h_{c_i}]$, $\mathcal L_i$ from
Lemma 6.2 for the nodes $x_{i,b}$. By Lemma 6.2(i), $U_ih=U_i\mathsf R_ih=\mathsf D_i\mathsf R_ih$ for all $h\in\mathcal H$. By Lemma 6.1, $\sqrt{md_i}\le2\sqrt mr_i$ and Lemma 6.2(ii),
$$\max(\|\mathsf R_ih\|,\|\Pi_ih\|)\le C2^{d_i}\sup\{|P^h_{c_i}(w)|:|w|\le\gamma_1r_i\},\qquad h\in\mathcal H.\tag{6.3}$$
Let $\Delta_{ii'}=\sqrt n\,\delta(c_i,c_{i'})$. For $i'\ne i$ and $h\in\mathcal H_{i'}$, Lemma 6.3 (with $\rho=\gamma_1r_i\le\sqrt n/10$) and (6.3) give
$$\max(\|\mathsf R_ih\|,\|\Pi_ih\|)\le\|h\|\exp\big(C_7(r_i^2+r_{i'}^2)-\tfrac1{32}\Delta_{ii'}^2\big)\le\|h\|e^{-\Delta_{ii'}^2/64},\tag{6.4}$$
the last step if $L^2\ge64C_7$, because $\Delta_{ii'}^2\ge L^2(r_i^2+r_{i'}^2)$. The centres have pairwise angles $\ge2L/\sqrt n\ge2/\sqrt n$, so by (1.2) $\sum_{i'\ne i}e^{-\Delta_{ii'}^2/64}\le\sum_{t\ge\lfloor2L\rfloor}C(2+t)^me^{-t^2/64}\le\frac12$ for $L\ge L(m)$, which also fixes $L$.
Let $\mathsf T:\bigoplus_i\mathcal H_i\to\mathcal H$, $\mathsf T(h_i)=\sum h_i$ (orthogonal direct sum). For $i\ne i'$, $|\langle h_i,h_{i'}\rangle|=|\langle h_i,\Pi_ih_{i'}\rangle|\le e^{-\Delta_{ii'}^2/64}\|h_i\|\|h_{i'}\|$, so by Schur's test $\|\mathsf T\|^2\le\frac32\le2$. Let $\mathsf A=I+\mathsf E$ on $\bigoplus\mathcal H_i$, $(\mathsf Ah)_i=h_i+\sum_{i'\ne i}\mathsf R_ih_{i'}$; by (6.4) and Schur's test $\|\mathsf E\|\le\frac12$, hence
$\|\mathsf A^{\mathsf T}h\|\ge\frac12\|h\|$, i.e. $\mathsf A\mathsf A^{\mathsf T}\ge\frac14I$. With $U=(U_i)_i$ and $\mathsf D=\bigoplus\mathsf D_i$,
$$U_i\mathsf Th=\sum_{i'}U_ih_{i'}=\mathsf D_ih_i+\sum_{i'\ne i}\mathsf D_i\mathsf R_ih_{i'}=\mathsf D_i(\mathsf Ah)_i,\qquad\text{i.e. }U\mathsf T=\mathsf D\mathsf A.$$
As $\mathsf T\mathsf T^{\mathsf T}\le2I$: $\ UU^{\mathsf T}\ge\frac12U\mathsf T\mathsf T^{\mathsf T}U^{\mathsf T}=\frac12\mathsf D\mathsf A\mathsf A^{\mathsf T}\mathsf D^{\mathsf T}\ge\frac18\mathsf D\mathsf D^{\mathsf T}$. $UU^{\mathsf T}$ is the covariance matrix of the vector, so by Lemma 6.4 its determinant is $\ge8^{-N}\prod_i\det(\mathsf D_i\mathsf D_i^{\mathsf T})\ge8^{-N}\prod_i\exp(-C_5k_i^2-4(m+1)\sum_{b<b'}\ell_i)$, and the density is
$\le(2\pi)^{-N/2}\det(UU^{\mathsf T})^{-1/2}$. $\square$

## 7. Families of loaded balls

**Lemma 7.1 (first moment).** Let $(c_i,r_i)_{i\in I}$ be admissible with the constant $L$ of Proposition 6.5, $n\ge n_1$, $k_i=\lceil r_i^2\rceil$, $f_i=f^{c_i,O_i}$, $M_i\ge e$ and $Z_i\ge0$ real numbers. Let $\mathcal T$ be the set of outcomes for which, for every $i\in I$, $M(\mathfrak B_{r_i}(c_i))\le M_i$ and there are $k_i$ distinct points $x_{i,b}\in\bar B(0,r_i)$ with
$\nabla f_i(x_{i,b})=0$, $f_i(x_{i,b})\ne0$ and
$$\sum_{b}\log\frac{M_i}{|f_i(x_{i,b})|}\ \ge\ Z_i+4(m+1)\sum_{b<b'}\ell_i(x_{i,b},x_{i,b'}).\tag{7.1}$$
Then $\mathbb P^*(\mathcal T)\le\prod_{i\in I}\exp\big(-\tfrac12Z_i+C_8k_i(r_i^2+\log M_i)\big)$ with $C_8=C_8(m)$.
*Proof.* Let $\mathcal X=\prod_i\bar B(0,r_i)^{k_i}$, $K_i=C_2'M_i$ (so $\|D^2f_i\|\le K_i$ on $\bar B(0,r_i)$ if $M(\mathfrak B_{r_i}(c_i))\le M_i$, by Lemma 3.3(a)). For $\epsilon\in(0,1)$ let $Q_\epsilon\subset\mathcal X$ be the (random, jointly measurable) set of all $x=(x_{i,b})$ with distinct $x_{i,1},\dots,x_{i,k_i}$ for each $i$, such that
$$|\nabla f_i(x_{i,b})|\le K_i\epsilon,\quad0<|f_i(x_{i,b})|\le M_i\quad\forall i,b,\qquad\text{and (7.1) holds with }Z_i-1\text{ in place of }Z_i\ \forall i.\tag{7.2}$$
Let the outcome be in $\mathcal T$ with points $x^0\in\mathcal X$. If $\epsilon$ is small (depending on the outcome) and $x\in\mathcal X$, $|x_{i,b}-x^0_{i,b}|\le\epsilon$ for all $i,b$, then $x\in Q_\epsilon$: the segment $[x^0_{i,b},x_{i,b}]$ lies in $\bar B(0,r_i)$, so $|\nabla f_i(x_{i,b})|\le K_i\epsilon$; $|f_i|\le M_i$ on $\bar B(0,r_i)$; and both sides of (7.1) are continuous
near $x^0$. Since $\bar B(y,\epsilon)\cap\bar B(0,r_i)$ contains a ball of radius $\epsilon/2$ for $y\in\bar B(0,r_i)$, $\epsilon\le r_i$, we get $|Q_\epsilon|\ge v_\epsilon:=\prod_i(\omega_m(\epsilon/2)^m)^{k_i}$ for all small $\epsilon$ ($\omega_m$ the volume of the unit ball, $|\cdot|$ Lebesgue measure). So $\mathcal T\subset\liminf_{l\to\infty}\{|Q_{1/l}|\ge v_{1/l}\}$, and by Fatou, Markov and Fubini
$$\mathbb P^*(\mathcal T)\le\liminf_{\epsilon=1/l\to0}v_\epsilon^{-1}\,\mathbb E|Q_\epsilon|=\liminf v_\epsilon^{-1}\int_{\mathcal X}\mathbb P\{x\in Q_\epsilon\}\,dx.$$
Fix $x\in\mathcal X$ with distinct points in each ball. The vector $(f_i(x_{i,b}),\nabla f_i(x_{i,b}))_{i,b}$ is obtained from the vector of Proposition 6.5 by the linear maps $f_i=\varrho P$, $\nabla f_i=\varrho\nabla P+P\nabla\varrho$, of determinant $\varrho(x_{i,b})^{m+1}\ge e^{-(m+1)r_i^2/2}$; so its density is at most $p(x)=\prod_i\exp(C_6k_i^2+\frac{m+1}2k_ir_i^2+2(m+1)\Sigma_i(x))$, $\Sigma_i(x)=\sum_{b<b'}\ell_i(x_{i,b},x_{i,b'})$. By
(7.2) and $\mathbf 1\{\sum_b\log(M_i/|t_b|)\ge z\}\le e^{-z/2}\prod_b(M_i/|t_b|)^{1/2}$, $\int_{-M}^M(M/|t|)^{1/2}dt=4M$,
$$\mathbb P\{x\in Q_\epsilon\}\le p(x)\prod_i(\omega_mK_i^m\epsilon^m)^{k_i}(4M_i)^{k_i}\exp\big(-\tfrac12(Z_i-1)-2(m+1)\Sigma_i(x)\big).$$
The terms $\Sigma_i(x)$ cancel. Dividing by $v_\epsilon$ and integrating over $\mathcal X$, whose volume is $\prod(\omega_mr_i^m)^{k_i}$,
$$\mathbb P^*(\mathcal T)\le\prod_ie^{-Z_i/2+1/2}\big(\omega_mr_i^m\cdot2^mC_2'^mM_i^m\cdot4M_i\big)^{k_i}e^{C_6k_i^2+\frac{m+1}2k_ir_i^2}\le\prod_ie^{-Z_i/2+C_8k_i(r_i^2+\log M_i)},$$
since $k_i\le2r_i^2$, $r_i\ge1$, $\log M_i\ge1$. $\square$

**Proposition 7.2 (loaded balls).** There are $c_3>0$, $C_9\ge1$, $n_2\in\mathbb N$ depending only on $m$ such that for $n\ge n_2$, $C_0\ge C_9$ and every family $(c_i,r_i)_{i\in I}$ admissible with the constant $L=L(m)$ of Proposition 6.5:
$$\mathbb P^*\big\{\#(Y\cap\mathfrak B_{r_i}(c_i))\ge C_0r_i^{2m}\ \ \forall i\in I\big\}\le\prod_{i\in I}\exp\big(-c_3\Lambda r_i^4\big),\qquad\Lambda:=C_0^{1/m}\log C_0.$$
*Proof.* Take $C_*=4(m+1)$, $c_1,C_1$ from Lemma 4.1, $c_2$ from Lemma 5.1, $C_0\ge C_3$ (Corollary 5.2). Put $\mathsf Y_i=\mathsf Y(r_i)=\frac{c_2}2C_0^{1/m}\lambda_0r_i^4$, $M_i=\exp(C_0^{1/m}r_i^2)$, $\alpha_i=\{M(\mathfrak B_{r_i}(c_i))>M_i\}$ and $\gamma_i=\{\#(Y\cap\mathfrak B_{r_i}(c_i))\ge C_0r_i^{2m}\}$. For $I'\subset I$:
(1) $\mathbb P(\bigcap_{I'}\alpha_i)\le\prod_{I'}e^{-\mathsf Y_i}$. This is Lemma 3.2(b) with $t_i=M_i$ (its hypotheses hold: $L\ge2$ and the last claim of Proposition 6.5), since $M_i\ge2C_1'r_i^m$ and $M_i^2/16\ge\mathsf Y_i$ for all $r_i\ge1$ if $C_0$ is large (with $\mathsf X=C_0^{1/m}$: $\lambda_0=\frac12\log\mathsf X$ and $e^{2\mathsf Xr^2}\ge\frac{(2\mathsf Xr^2)^3}6$).
(2) $\mathbb P^*(\bigcap_{I'}(\gamma_i\setminus\alpha_i))\le\prod_{I'}e^{-\mathsf Y_i/4}$. On this event (up to a null set) Lemma 4.1 applies in the chart $(c_i,O_i)$ with $M_*=M_i$ to the set $Y'_i$ of chart points of $Y\cap\mathfrak B_{r_i}(c_i)$, and Corollary 5.2 gives $S_i\subset Y'_i$, $|S_i|=k_i$, with $\sum_{S_i}\log\frac{M_i}{|f_i|}\ge\mathsf Y_i+4(m+1)\sum_{\{x,y\}\subset S_i}\ell_i(x,y)$. The points
of $S_i$ are distinct critical points of $f_i$ with $f_i\ne0$ (Lemma 2.1(c)). So Lemma 7.1 applies with $Z_i=\mathsf Y_i$, and $C_8k_i(r_i^2+\log M_i)\le2C_8r_i^4(1+C_0^{1/m})\le4C_8C_0^{1/m}r_i^4\le\frac14\mathsf Y_i$ if $\lambda_0\ge32C_8/c_2$.
Finally $\bigcap_I\gamma_i\subset\bigcup_{I'\subset I}\big(\bigcap_{I'}\alpha_i\cap\bigcap_{I\setminus I'}(\gamma_i\setminus\alpha_i)\big)$, and each of these $2^{|I|}$ sets has outer probability at most $\min(\prod_{I'}e^{-\mathsf Y_i},\prod_{I\setminus I'}e^{-\mathsf Y_i/4})\le\prod_Ie^{-\mathsf Y_i/8}$ (geometric mean). So the probability is $\le\prod_I2e^{-\mathsf Y_i/8}\le\prod_Ie^{-\mathsf Y_i/16}$ if $C_0$ is large, and
$\mathsf Y_i/16=\frac{c_2}{64m}\Lambda r_i^4$. $\square$

## 8. Proof of Theorem 4 (core estimate)

It is enough to treat $n\ge n_3(m,R,A,\eta)$ (enlarge $C$).

**8.1 Unit balls.** Let $\mathcal N\subset\mathbb S^m$ be a maximal set with pairwise projective angles $\ge\frac1{2\sqrt n}$. By (1.1), (1.2): the balls $\mathfrak B_1(a)$, $a\in\mathcal N$, cover $\mathbb S^m$; $|\mathcal N|\le Cn^{m/2}$; each point lies in at most $A_m'$ of them. Put $\kappa_a=\#(Y\cap\mathfrak B_1(a))$ and, for $C_0\ge C_9$ to be chosen, $\mathcal A=\{a\in\mathcal N:\kappa_a\ge C_0\}$.
For $j\in\mathcal J$ let $\mathcal N_j$ be the set of $a$ with $\mathfrak B_1(a)\cap\mathfrak B_R(c_j)\ne\emptyset$; then $\delta(a,c_j)\le(R+1)/\sqrt n$, so $|\mathcal N_j|\le C(R+2)^m$, and each $a$ is in at most $CA$ of the sets $\mathcal N_j$ (cover the ball of radius $(R+1)/\sqrt n\le2R/\sqrt n$ about $a$ by $C$ balls of radius $R/\sqrt n$). If
$$M\ge C(R+2)^mC_0\tag{8.1}$$
then $(\#(Y\cap\mathfrak B_R(c_j))-M)_+\le\sum_{a\in\mathcal N_j}(\kappa_a-C_0)_+$, hence $\sum_j(\#(Y\cap\mathfrak B_R(c_j))-M)_+\le CA\sum_{a\in\mathcal A}\kappa_a$. So it suffices to find, for every $\eta'>0$, a $C_0=C_0(m,\eta')\ge C_9$ with $\mathbb P^*\{\sum_{\mathcal A}\kappa_a\ge\eta'n^{m/2}\}\le Ce^{-cn}$; then use $\eta'=\eta/(CA)$.

**8.2 Maximal balls and Vitali selection (deterministic).** For $a\in\mathcal A$ let $r_a=\max\{r\in3^{\mathbb Z_{\ge0}}:\#(Y\cap\mathfrak B_r(a))\ge C_0r^{2m}\}$. $r=1$ is allowed, and by Lemma 2.1(b) $r_a^{2m}\le(3n)^m/C_0$, so $1\le r_a\le(3C_0^{-1/m})^{1/2}\sqrt n\le\gamma_2\sqrt n$ if $C_0\ge(3/\gamma_2^2)^m$. Go through $\mathcal A$ in the order of decreasing $r_a$ and select $a$ if $\delta(a,a')\ge L(r_a+r_{a'})/\sqrt n$ for all
previously selected $a'$. The selected set $I$ with the radii $r_i$ is an admissible family with constant $L$, and every $a\in\mathcal A$ has $i(a)\in I$ with $r_{i(a)}\ge r_a$, $\delta(a,i(a))\le2Lr_{i(a)}/\sqrt n$. So for $i(a)=i$, $\mathfrak B_1(a)\subset\mathfrak U_i:=\{x:\delta(x,i)\le(2L+1)r_i/\sqrt n\}$. *Claim:* $\#(Y\cap\mathfrak U_i)\le C_LC_0r_i^{2m}$, $C_L=(6(2L+1))^{2m}$. If
$(2L+1)r_i\le\sqrt n$, then $\mathfrak U_i\subset\mathfrak B_{r'}(i)$ for the smallest $r'\in3^{\mathbb Z_{\ge0}}$ with $r'\ge2(2L+1)r_i$ by (1.1); $r_i<r'\le6(2L+1)r_i$, and by maximality of $r_i$ the load of $\mathfrak B_{r'}(i)$ is $<C_0r'^{2m}$. If $(2L+1)r_i>\sqrt n$, then $\#Y\le(3n)^m\le(3(2L+1)^2r_i^2)^m$. Since points lie in at most $A_m'$ balls $\mathfrak B_1(a)$,
$$\sum_{a\in\mathcal A}\kappa_a\le\sum_{i\in I}A_m'\#(Y\cap\mathfrak U_i)\le A_m'C_LC_0\sum_{i\in I}r_i^{2m}.$$
**$L$, $C_L$, $A_m'$ depend only on $m$, not on $C_0$.** So if $\sum_{\mathcal A}\kappa_a\ge\eta'n^{m/2}$, there is an admissible family with centres $i\in I\subset\mathcal N$ and radii $r_i\in3^{\mathbb Z_{\ge0}}$ such that
$$\#(Y\cap\mathfrak B_{r_i}(i))\ge C_0r_i^{2m}\ \ \forall i\in I,\qquad\sum_{i\in I}r_i^{2m}\ge\Theta:=\frac{\eta'n^{m/2}}{A_m'C_LC_0}.\tag{8.2}$$

**8.3 Union bound for $m=2$.** Now $r_i^{2m}=r_i^4$. By Proposition 7.2 and (8.2), the sum running over all admissible families with $\sum r_i^4\ge\Theta$,
$$\mathbb P^*\Big\{\sum_{\mathcal A}\kappa_a\ge\eta'n\Big\}\le\sum_{(I,(r_i))}\prod_{i\in I}e^{-c_3\Lambda r_i^4}\le e^{-\frac12c_3\Lambda\Theta}\prod_{a\in\mathcal N}\Big(1+\sum_{l\ge0}e^{-\frac12c_3\Lambda81^l}\Big)\le\exp\big(-\tfrac12c_3\Lambda\Theta+2|\mathcal N|e^{-\frac12c_3\Lambda}\big),$$
if $c_3\Lambda\ge2$. Here $\Lambda\Theta=\frac{\eta'n}{A_2'C_L}C_0^{-1/2}\log C_0$ and $|\mathcal N|\le Cn$. Since $e^{-\frac12c_3C_0^{1/2}\log C_0}$ decays faster than any power of $C_0$, we can choose $C_0=C_0(\eta')$ with $2Ce^{-\frac12c_3\Lambda}\le\frac14c_3\frac{\eta'}{A_2'C_L}C_0^{-1/2}\log C_0$. Then the probability is $\le e^{-\frac14c_3\Lambda\Theta}=e^{-c(\eta')n}$. $\square$ (Theorem 4, $m=2$)

**8.4 Union bound for $m\ge3$.** Let $n$ be so large that $\Theta\ge1$ and let $l_0\ge0$ be the integer with $3^{2ml_0}\le\Theta<3^{2m(l_0+1)}$. For a family as in (8.2) let $n_l=\#\{i:r_i=3^l\}$. If no $r_i$ is $\ge3^{l_0}$, then $\sum_{l<l_0}n_l3^{2ml}\ge\Theta$; with $w_l=\frac14\max(2^{-l},2^{-(l_0-l)})$, $\sum_{0\le l<l_0}w_l<1$, so some $l<l_0$ has $n_l\ge w_l\Theta3^{-2ml}$. Hence the event is contained in
$\mathcal E_\infty\cup\bigcup_{l<l_0}\mathcal E_l$: $\mathcal E_\infty$ = some ball $\mathfrak B_{3^l}(a)$, $a\in\mathcal N$, $l\ge l_0$, $3^l\le\gamma_2\sqrt n$, has load $\ge C_03^{2ml}$; $\mathcal E_l$ = there is an admissible family of exactly $q_l:=\lceil w_l\Theta3^{-2ml}\rceil$ balls of radius $3^l$ with centres in $\mathcal N$, all with load $\ge C_03^{2ml}$. By Proposition 7.2,
$$\mathbb P^*(\mathcal E_\infty)\le|\mathcal N|\sum_{l\ge l_0}e^{-c_3\Lambda81^l}\le2|\mathcal N|e^{-c_3\Lambda81^{l_0}},\qquad\mathbb P^*(\mathcal E_l)\le\binom{|\mathcal N|}{q_l}e^{-c_3\Lambda81^lq_l}\le\exp\Big(q_l\Big[\log\frac{e|\mathcal N|}{q_l}-c_3\Lambda81^l\Big]\Big).$$
Using $w_l\ge2^{-l}/4$: $\frac{|\mathcal N|}{q_l}\le\frac{Cn^{m/2}2^l3^{2ml}}\Theta\le\frac{C C_0}{\eta'}2^l3^{2ml}$, so the first logarithm is $\le C(l+1)+\log\frac{C_0}{\eta'}\le\frac12c_3\Lambda81^l$ for all $l\ge0$ if $C_0=C_0(m,\eta')$ is large (recall $\Lambda=C_0^{1/m}\log C_0$). Using $w_l\ge2^{-(l_0-l)}/4$ and $m\ge3$:
$$81^lq_l\ge\tfrac14\,2^{-(l_0-l)}3^{2ml_0-2ml+4l}=\tfrac14\,81^{l_0}\big(3^{2m-4}/2\big)^{l_0-l}\ge\tfrac14\,81^{l_0}.$$
So $\mathbb P^*(\mathcal E_l)\le\exp(-\frac18c_3\Lambda81^{l_0})$, and $81^{l_0}\ge(3^{-2m}\Theta)^{2/m}=\frac1{81}\Theta^{2/m}=c(\eta',C_0)\,n$. There are $l_0\le C\log n$ values of $l$ and $|\mathcal N|\le Cn^{m/2}$, so the total is $\le Ce^{-cn}$. $\square$ (Theorem 4, $m\ge3$)

## 9. Proof of Theorem 3 (joint tails in separated balls)

Write $P_a=P_{c_a,O_a}$ and $N_a=\#(Y\cap\mathfrak B_R(c_a))$; $N(P_a;E_a)\le N_a$ by Lemma 2.1(a). Fix $C_0=C_0(m)\ge\max(C_9,(3/\gamma_2^2)^m)$ with $c_3\Lambda\ge2$. *Small $n$.* Let $n<n_4(R)$, where $n_4\ge n_2$ is such that $R\le\gamma_2\sqrt n$ for $n\ge n_4$. By Lemma 1.1 $N(P_a;E_a)\le(3n_4)^m$, so the probability is $0$ or every
$\kappa_a\le(3n_4)^m$, and the claim holds for $C\ge e^{c(3n_4)^m}$. Let $n\ge n_4$.
Let $\mathcal S'=\{a:\kappa_a\ge C_0R^{2m}\}$. On $\{N_a\ge\kappa_a\ \forall a\in\mathcal S\}$ put, for $a\in\mathcal S'$, $r_a=\max\{r\in R\,3^{\mathbb Z_{\ge0}}:\#(Y\cap\mathfrak B_r(c_a))\ge C_0r^{2m}\}\ge R$. The selection of 8.2 (with $\mathcal S'$, $R\,3^{\mathbb Z_{\ge0}}$ and $\mathfrak B_R(c_a)$ in place of $\mathcal A$, $3^{\mathbb Z_{\ge0}}$ and $\mathfrak B_1(a)$;
$R\le r_i$ gives $\mathfrak B_R(c_a)\subset\mathfrak U_i$) yields $I\subset\mathcal S'$ such that $(c_i,r_i)_{i\in I}$ is admissible with constant $L$, all its balls have load $\ge C_0r_i^{2m}$, and
$$\sum_{a\in\mathcal S'}\kappa_a\le\sum_{a\in\mathcal S'}N_a\le A_RC_LC_0\sum_{i\in I}r_i^{2m},\qquad A_R:=\sup_x\#\{a:x\in\mathfrak B_R(c_a)\}\le C(1+R)^m\ \text{by (1.2) with }\tau=2.\tag{9.1}$$
Let $c_R=(A_RC_LC_0)^{-1}$ and let $\mathfrak F$ be the set of admissible families $(I,(r_i))$ with $I\subset\mathcal S'$, $r_i\in R3^{\mathbb Z_{\ge0}}$ and $\sum_Ir_i^{2m}\ge c_R\sum_{\mathcal S'}\kappa_a$ (a condition on the family only, as the $\kappa_a$ are given); $\Xi:=\min_{\mathfrak F}\sum_Ir_i^4$. By Proposition 7.2 and a union bound over $\mathfrak F$,
$$\mathbb P\{N(P_a;E_a)\ge\kappa_a\ \forall a\}\le\sum_{\mathfrak F}\prod_Ie^{-c_3\Lambda r_i^4}\le e^{-\frac12c_3\Lambda\Xi}\prod_{a\in\mathcal S'}\Big(1+\sum_{l\ge0}e^{-\frac12c_3\Lambda R^481^l}\Big)\le2^{|\mathcal S'|}e^{-\frac12c_3\Lambda\Xi}.$$
$m=2$: $\Xi\ge c_R\sum_{\mathcal S'}\kappa_a$, so the bound is $\prod_{\mathcal S'}2e^{-c\kappa_a}$, $c=\frac12c_3\Lambda c_R$; for $a\notin\mathcal S'$, $1\le e^{cC_0R^4}e^{-c\kappa_a}$. $m\ge3$: $\sum r_i^4\ge(\sum r_i^{2m})^{2/m}$ because $2/m\le1$, so $\Xi\ge(c_R\sum_{\mathcal S'}\kappa_a)^{2/m}$, and
$(\sum_{\mathcal S}\kappa_a)^{2/m}\le(\sum_{\mathcal S'}\kappa_a)^{2/m}+C_0R^{2m}|\mathcal S|$. $\square$

*Remark 9.1.* For one ball ($|\mathcal S|=1$): $\mathbb P\{N(P_{c,O};E)\ge\kappa\}\le Ce^{-c\kappa^{2/m}}$, uniformly in $n$ and $c$. With Theorem 3 ($m=2$) and Lemma H′ of `targets/nodal-concentration-bf/constructor_B.md` in place of Theorem 4 one gets a second derivation of the bound for (E3) in §10.

## 10. Proof of Theorem 1 ($m=2$)

The event shrinks as $\varepsilon$ grows, so let $0<\varepsilon\le1$, $\eta=\varepsilon/7$, $V=4\pi n$. We use the objects of [KU] §§3, 6, 9: the cells $C_j$, $j\in J$, of side $s'\in[s/2,s]$ and their centred charts $\psi_j=\psi_{c_j,O_j}$, $c_j\in C_j$; $f_j=f\circ\psi_j$; the compact convex sets $K_j^{+t}$ with
$K_j^{+3}\subset\bar B(0,R_s)$, $R_s=\sqrt2s+3$ ([KU] (3.9)); $S_j=N(f_j;K_j^{+2})$; the truncated finite-range counts $\tilde X_j\in[0,M]$; the numbers $B_1,B_2,B_3$ of bad cells; the family $\mathcal E_{\rm co}$ of arcs; $v_{\min}=(1+m)^{-(m+1)/2}(s/2)^m$, $|J|=(m+1)K^m$, $K=\lceil2\sqrt n/s\rceil$. In every dimension
$$b_mn^{m/2}\le v_{\min}|J|\le V_n/2,\qquad b_m=(m+1)^{(1-m)/2}\tag{10.1}$$
(the lower bound from $K\ge2\sqrt n/s$, the upper one is [KU] (3.6)).

*Parameters.* Choose, in this order, $n_1(\eta)$ and $s$ as in [KU] §10 ((n1), (s1), (s2)). Then, **in place of (M) there**, $M\in\mathbb N$ with
$$M\ge\max(\eta v_{\min},\,M_4),\qquad M_4:=M(m,R_s,A'_m,\eta b_m)\text{ from Theorem 4},\quad A'_m:=A_m(4\sqrt m+1)^m\ (A_m\text{ from [KU] (3.7)}).\tag{10.2}$$
Then $\bar\delta=\eta v_{\min}/(3M)\in(0,1]$, and $\mu$, $r$, $P$ as in (μ), (r) there, and $n_0$ as in (n0) there without the condition involving $P_1$ (the constants $D_J(R_s)$, $C_J(R_s)$, $P_1$, $M_0$ are not needed; $n_J(\sqrt2)$ is kept, for [KU] Lemma 9.4). Nothing chosen before $M$ depends on $M$, and Theorem 4 does not involve $\mu,r$.

*Deterministic step.* Let $n\ge n_0$. By [KU] (10.1), a.s.
$$N(f)\le2\sum_J\tilde X_j+2\sum_J(S_j-M)_++2M(B_1+B_2+B_3)+2\sum_{e\in\mathcal E_{\rm co}}\#(Z(f)\cap e).\tag{10.3}$$
*Exceptional events* (numbered as in [KU] §10). (E1) $\sum_{\mathcal E_{\rm co}}\#(Z\cap e)>\eta v_{\min}|J|$; (E2) $\sum_J\tilde X_j\ge\sum_J\mathbb E\tilde X_j+\eta v_{\min}|J|$; (E4)–(E6) $B_i\ge\bar\delta|J|$, $i=1,2,3$. By [KU] §10 (Proposition E\_K, Hoeffding's inequality over colour classes, Lemma 9.8) each of these five events has probability
$\le C'e^{-c'|J|}$ with $C',c'>0$ depending on the parameters only. *None of these bounds uses Proposition J\_K or Lemma H*; Proposition J\_K enters [KU] §10, apart from (E3), only through the one-chart mean $C_1(\sqrt2)$ in Lemma 9.4.
(E3) $\sum_J(S_j-M)_+\ge\eta v_{\min}|J|$. $K_j^{+2}\subset\bar B(0,R_s)$ is compact and convex, so by Lemma 2.1(a) $S_j=N(P_{c_j,O_j};K_j^{+2})\le\#(Y\cap\mathfrak B_{R_s}(c_j))$. If $\delta(c_j,x)\le R_s/\sqrt n$, then $\delta(C_j,x)\le R_s/\sqrt n$, and by [KU] (3.7) this holds for at most $A_m(2R_s/s+2\sqrt m)^m\le A'_m$ indices $j$ ($s\ge16$). By (10.1), (10.2)
and Theorem 4 with $(R,A,\eta)\to(R_s,A'_m,\eta b_m)$:
$$\mathbb P(\text{E3})\le\mathbb P^*\Big\{\sum_{j\in J}\big(\#(Y\cap\mathfrak B_{R_s}(c_j))-M\big)_+\ge\eta b_mn^{m/2}\Big\}\le Ce^{-cn}.\tag{10.4}$$
*Conclusion.* As in [KU] §10: $\sum_J\mathbb E\tilde X_j\le\frac12(\nu+\eta)V+2\eta v_{\min}|J|$ (Lemma 9.4 there, (s2), (r), (n1) and antipodal symmetry), so outside (E1)–(E6), by (10.3) and $M\cdot3\bar\delta|J|=\eta v_{\min}|J|$,
$$N(f)\le(\nu+\eta)V+(6+2+2+2)\eta v_{\min}|J|\le(\nu+7\eta)V=(\nu+\varepsilon)V.$$
The probability of the union is $\le C'e^{-c'|J|}+Ce^{-cn}\le C''e^{-c''n}$, because $|J|\ge12n/s^2$. For $n<n_0$ enlarge $C$. $\blacksquare$

## 11. Proof of Theorem 2 ($m\ge3$)

For $m\ge3$ the proof of [KU] Theorem C (§12.7 there) has slow terms of two kinds: (E3), and the events (E1$_k$), $2\le k\le m-1$, for the components of $Z(f)$ on the pieces of great $k$-spheres that make up the cell walls. **The new point is that the walls lie in only $Cn^{(m-k)/2}$ different great $k$-spheres, and on each of them $f$ is the
$k$-dimensional Kostlan ensemble of the same degree, for which Theorem 4 again gives speed $n$.** The constant $M^{(k)}$ of Theorem 4 does not depend on $s$, so the walls cost $O(M^{(k)}s^{m-1})\ll s^m$ per cell.

**11.1 The walls.** Notation of [KU] 12.4: $\mathcal G^{(k)}$ is the family of the $k$-dimensional pieces $G$ (images under the face charts $y_i(\cdot/\sqrt n)$ of $k$-dimensional faces of cubes of side in $[\frac89,1]$ of the lattice $-\sqrt n\mathbf 1+\frac{s'}{\lceil s'\rceil}\mathbb Z^m$, contained in the walls $\partial Q_j$); $\mathbb S_G$ is the great
$k$-sphere containing $G$; $N^\circ(G)$ is the number of components of $Z(f|_{\mathbb S_G})$ contained in the relative interior of $G$ ($k\ge2$), resp. the number of zeros of $f$ in it ($k=1$).
- *Number of great spheres.* $\mathbb S_G$ is determined by the face chart $i$ ($m+1$ choices), the set of the $k$ free coordinates, and the values of the $m-k$ fixed coordinates, each of which lies in the lattice and in $[-\sqrt n,\sqrt n]$ (at most $\frac94\sqrt n+1\le4\sqrt n$ values). So $\mathfrak S_k:=\{\mathbb S_G:G\in\mathcal G^{(k)}\}$ has at most $C_{10}n^{(m-k)/2}$ elements.
- *The field.* For $\Sigma\in\mathfrak S_k$, $\Sigma=\mathbb S^m\cap\mathsf L$, $\dim\mathsf L=k+1$, the restriction of $f$ to $\mathsf L$ is a centred Gaussian homogeneous polynomial of degree $n$ with covariance $(x\cdot y)^n$: Kostlan's ensemble on $\Sigma\cong\mathbb S^k$. Let $Y_\Sigma$ be a set of peaks for $f|_\Sigma$ (§2 in dimension $k\ge2$) and $\mathfrak B^\Sigma_R(c)$ the balls of §1 in $\Sigma$.
- *Counts.* By [KU] (12.3), $G=\psi_G(E_G)$ with a $k$-chart $\psi_G$ centred at $c_G\in\mathbb S_G$ and a compact convex $E_G\subset\bar B(0,\sqrt m)\subset\mathbb R^k$. So for $k\ge2$, by Lemma 2.1(a) in dimension $k$, $N^\circ(G)\le\#(Y_\Sigma\cap\mathfrak B^\Sigma_{\sqrt m}(c_G))$, $\Sigma=\mathbb S_G$.
- *Overlap.* By [KU] (12.4), for $x\in\Sigma$: $\#\{G\in\mathcal G^{(k)}:\mathbb S_G=\Sigma,\ \delta(c_G,x)\le\sqrt m/\sqrt n\}\le A_{\mathcal G}(1+\sqrt m)^m=:A''_m$, independent of $s$ and $n$.

**11.2 Parameters.** $0<\varepsilon\le1$, $\eta=\varepsilon/7$, $V=V_n$. First let, for $2\le k\le m-1$,
$$\eta_k=\frac{\eta\,b_m}{2C_{10}(m-1)(m-1)!},\qquad M^{(k)}:=M(k,\sqrt m,A''_m,\eta_k)\ \text{ from Theorem 4 in dimension }k.\tag{11.1}$$
These depend only on $(m,\varepsilon)$. Then choose $s\ge16$ subject to the conditions (s1$_m$) and (s2) of [KU] 12.7 ($C'_{\rm fr}(s+1)^{m-1}\le\eta v_{\min}$) and, in place of (s1$_m'$) there,
$$2m3^{m-1}(s+1)^{m-1}\max_{2\le k\le m-1}M^{(k)}\le\frac{\eta v_{\min}}{2(m-1)(m-1)!}\tag{11.2}$$
(possible, since $v_{\min}=c\,s^m$). Then $M$ as in (10.2) with $R_s=\sqrt ms+3$, then $\bar\delta,\mu,r,n_0$ as in [KU] 12.7 (item (5) there), again without the conditions that involve $P_1$, $P_{\mathcal G}$, $D_J(R_s)$ and $M_0$.

**11.3 Exceptional events.** By [KU] (12.1), (9.2), (9.3) (as in 12.7 (1) there), a.s.
$$N(f)\le2\sum_J\tilde X_j+2\sum_J(S_j-M)_++2M(B_1+B_2+B_3)+2(m-1)!\sum_{k=1}^{m-1}\sum_{G\in\mathcal G^{(k)}}N^\circ(G).\tag{11.3}$$
(E2), (E4)–(E6) and (E1$_1$) $=\{\sum_{\mathcal G^{(1)}}N^\circ(G)>x\}$, $x:=\frac{\eta v_{\min}|J|}{(m-1)(m-1)!}$, have probability $\le C'e^{-c'|J|}$ by [KU] 12.7 ((E1$_1$) by Proposition E\_K and (s1$_m$)), and $|J|\ge cn^{m/2}\ge cn$. (E3) is (10.4), proved above for every $m\ge2$.
(E1$_k$) $=\{\sum_{\mathcal G^{(k)}}N^\circ(G)>x\}$, $2\le k\le m-1$. For $\Sigma\in\mathfrak S_k$ let $\mathcal E_\Sigma$ be the event that $\sum_{G\in\mathcal G^{(k)},\mathbb S_G=\Sigma}\big(\#(Y_\Sigma\cap\mathfrak B^\Sigma_{\sqrt m}(c_G))-M^{(k)}\big)_+\ge\eta_kn^{k/2}$. By Theorem 4 in dimension $k$ (family $(c_G)$, $R=\sqrt m$, $A=A''_m$), $\mathbb P^*(\mathcal E_\Sigma)\le Ce^{-cn}$ with constants
depending only on $(m,\varepsilon)$. Outside $\bigcup_\Sigma\mathcal E_\Sigma$, by 11.1, [KU] (12.2) ($|\mathcal G^{(k)}|\le2m3^{m-1}(s+1)^{m-1}|J|$), (11.2), (11.1) and (10.1),
$$\sum_{G\in\mathcal G^{(k)}}N^\circ(G)\le M^{(k)}|\mathcal G^{(k)}|+|\mathfrak S_k|\,\eta_kn^{k/2}\le\frac{\eta v_{\min}|J|}{2(m-1)(m-1)!}+C_{10}\eta_kn^{m/2}\le\frac x2+\frac x2=x.$$
So $\mathbb P(\text{E1}_k)\le C_{10}n^{(m-k)/2}Ce^{-cn}\le C'e^{-c'n}$.

**11.4 Conclusion.** The means: $\sum_J\mathbb E\tilde X_j\le\frac12(\nu+\eta)V+2\eta v_{\min}|J|$ ([KU] Lemma 12.6, (s2), (r), (n1)). Outside all events (11.3) gives
$N(f)\le(\nu+\eta)V+(6+2+2)\eta v_{\min}|J|+2(m-1)!\,(m-1)x=(\nu+\eta)V+12\eta v_{\min}|J|\le(\nu+7\eta)V$ by (10.1). The exceptional events have total probability $\le Ce^{-cn}$; for $n<n_0$ enlarge $C$. $\blacksquare$

## 12. Corollaries and complements

**Corollary 12.1 (two-sided concentration) [proved].** For every $m\ge2$, $\varepsilon>0$: $\mathbb P\{|N(f_n)-\nu V_n|>\varepsilon V_n\}\le Ce^{-cn}$. (Upper tail: Theorem 2; lower tail: [KL] Theorem A, speed $n^{m/2}\ge n$.) For $m=2$ this is concentration at the natural speed on both sides.

**Corollary 12.2 (large components) [proved, trivial].** For $\delta>0$ and $m\ge2$, $\mathbb P\{N^{\ge\delta}(f_n)>(\nu+\varepsilon)V_n\}\le Ce^{-cn}$, since $N^{\ge\delta}\le N$. For $m\ge3$ this improves the speed $n^{m/(2(m-1))}$ of [KU] Theorem B″; for $m=2$ it contains [KU] Theorem B′\_K.

### 12.3 All levels: statement

For $t\in\mathbb R$ let $N_t(f_n)$ be the number of components of $\{x\in\mathbb S^m:f_n(x)=t\}$ ($f_n$ has variance $1$ on $\mathbb S^m$, so $t$ is in the natural normalisation). Let $F$ be the Bargmann–Fock field on $\mathbb R^m$ (covariance $e^{-|u-u'|^2/2}$), $\Lambda^\circ(a)=(-\frac a2,\frac a2)^m$ and
$$\nu_t:=\sup_{a>0}a^{-m}\,\mathbb EN(F-t;\Lambda^\circ(a)).$$

> **Theorem 5 (every level).** Let $m\ge2$, $t\in\mathbb R$, $\varepsilon>0$. There are $c>0$, $C<\infty$ depending only on $(m,t,\varepsilon)$ such that for all $n\ge1$: $\ \mathbb P\{N_t(f_n)>(\nu_t+\varepsilon)V_n\}\le Ce^{-cn}$.

For $t=0$, $\nu_0=\nu_{BF}$ (Lemma 12.4), and this is a second derivation of Theorem 2 in which the mean of $N(f_n)$ on the sphere (NS16, Theorem 3) is not used. $T:=|t|+1$; $\tau$ stands for $t$ or $-t$; constants $C_t$ depend on $(m,t)$.

**Lemma 12.4.** (i) $\nu_t<\infty$, and $\nu_t=\lim_{a\to\infty}a^{-m}\mathbb EN(F-t;\Lambda^\circ(a))$; $\nu_{-t}=\nu_t$; $\nu_0=\nu_{BF}$. (ii) $\mathbb EN(F-t;\Pi)\le\nu_t\operatorname{vol}\Pi$ for every open parallelepiped $\Pi$.
*Proof.* Counts are superadditive over disjoint open sets and monotone. (i) $\Lambda^\circ(ka)$ contains $k^m$ disjoint translates of $\Lambda^\circ(a)$; stationarity gives $\mathbb EN(F-t;\Lambda^\circ(ka))\ge k^m\mathbb EN(F-t;\Lambda^\circ(a))$, so the supremum is the limit. It is finite: by the argument of Lemma 2.1(a) every component of $\{F=t\}$ in a convex open $U$ surrounds a domain containing a local extremum of $F$, and
$\mathbb E\#\{x\in U:\nabla F(x)=0\}=\operatorname{vol}(U)(2\pi)^{-m/2}\mathbb E|\det D^2F(0)|$ by the Kac–Rice formula. $-F$ has the law of $F$; for $t=0$ use NS16, Theorem 1. (ii) Let $\Pi=x_0+L((0,1)^m)$. The cube $\Lambda^\circ(a)$ contains at least $a^m/\operatorname{vol}\Pi-C_\Pi a^{m-1}$ disjoint translates of $\Pi$ by vectors of $L(\mathbb Z^m)$; superadditivity, stationarity and $a\to\infty$ give $\nu_t\ge\mathbb EN(F-t;\Pi)/\operatorname{vol}\Pi$. $\square$

### 12.4 The core estimate at level $t$

A.s. $t$ is a regular value of $f$ on $\mathbb S^m$, and of $f|_\Sigma$ for each of finitely many great spheres $\Sigma$ (Bulinskaya, as in (T3)). $\{f=t\}$ is not antipodally symmetric, so we work on $\mathbb S^m$: for every component $\mathcal D$ of $\mathbb S^m\setminus\{f=t\}$ choose a maximum point of $|f-t|$ on $\overline{\mathcal D}$; $Y_t\subset\mathbb S^m$ is the set of these points. *Caps:*
$\mathfrak B_r^+(c)=\psi_{c,O}(\bar B(0,r))$, so $\mathfrak B_r(c)=\mathfrak B_r^+(c)\cup\mathfrak B_r^+(-c)$.

> **Proposition 12.5.** (i) *Theorem 4 holds with $\#(Y_t\cap\mathfrak B_R^+(c_j))$ in place of $\#(Y\cap\mathfrak B_R(c_j))$, with constants depending also on $t$.* (ii) *For every chart, every compact convex $E\subset\bar B(0,R)$ and $\kappa\ge1$: $N(f^{c,O}-t;E)\le\#(Y_t\cap\mathfrak B_R^+(c))$ and $\mathbb P\{N(f^{c,O}-t;E)\ge\kappa\}\le Ce^{-c\kappa^{2/m}}$, $C,c$ depending on $(m,R,t)$. In particular $\mathbb EN(f^{c,O}-t;E)^2\le C(m,R,t)$.*

*Proof.* The proof of §§2–9 with the following changes.
(a) *§2.* In a chart, $f^{c,O}-t=\varrho\,g_c$ on $\mathbb R^m$ with $g_c(u)=P_{c,O}(u)-t(1+|u|^2/n)^{n/2}$. The proof of Lemma 2.1(a), (c), (d) applies with $g_c$ for $P$, $\mathbb S^m$ for $\mathbb{RP}^m$ and $\psi_{c,O}$ for $\pi\psi_{c,O}$, for compact convex $E\subset\mathbb R^m$ and for points of $Y_t$ in the hemisphere $\{x\cdot c>0\}$: $N(f^{c,O}-t;E)\le\#(Y_t\cap\psi_{c,O}(E))$; at chart points $f^{c,O}\ne t$, $\nabla f^{c,O}=0$;
two different points of $Y_t$ are not in one component of $\{g_c\ne0\}$. In place of (b): $|Y_t|\le2(1+4n)^m\le(10n)^m$. Indeed each $\mathcal D$ is open, so it contains the image of a component of $\{g_{\sigma c}\ne0\}$ for some $\sigma=\pm1$; and each component of $\{g_c\ne0\}$ contains a component of $\{p\ne0\}$, where $p=P_{c,O}^2-t^2(1+|u|^2/n)^n=g_c\cdot(P_{c,O}+t(1+|u|^2/n)^{n/2})$ is a polynomial of degree $\le2n$, a.s.
not identically $0$; apply Lemma 1.1.
(b) *§3.* $g_x(w)=P_{x,O}(w)-t(1+w\cdot w/n)^{n/2}$ is holomorphic for $|w|<\sqrt n$, and $|1+w\cdot w/n|^{n/2}\le e^{|w|^2/2}$; so $|g_x(w)|\le(M_x+|t|)e^{4|w|^2}$ for $|w|\le\alpha_0\sqrt n$, and Lemma 3.3(c) holds for $g_x$ with $M_x+|t|$ in place of $M_x$ (the homogeneous expansion is now an infinite series, convergent in $|w|<\sqrt n$). Lemma 3.3(a), (b) concern $D^2f^{c,O}=D^2(f^{c,O}-t)$ and are unchanged.
(c) *§4.* Lemma 4.1 holds for the set $Y'$ of chart points of $Y_t\cap\mathfrak B_r^+(c)$, $M_*\ge M(\mathfrak B_r(c))+|t|$ and $G=\log(M_*/|f^{c,O}-t|)$, with $c_0=\min(\frac1{18},\frac{\alpha_0^2}{10})$: replace $P$ by $g_{\hat x}$ in Case 1 ($|f(y)-t|\le|g_{\hat x}(u)|$) and $f^{\hat x,O'}$ by $f^{\hat x,O'}-t$ in Case 2.
(d) *§§5, 6* are unchanged. Proposition 6.5 bounds the density at every value, hence also that of $(f_i(x_{i,b})-t,\nabla f_i(x_{i,b}))$.
(e) *§7.* In Lemma 7.1 replace $f_i$ by $f_i-t$ and the hypothesis $M(\mathfrak B_{r_i}(c_i))\le M_i$ by $M(\mathfrak B_{r_i}(c_i))+|t|\le M_i$. Proposition 7.2 becomes: for admissible families and $C_0\ge C_9(m,t)$, $\mathbb P^*\{\#(Y_t\cap\mathfrak B^+_{r_i}(c_i))\ge C_0r_i^{2m}\ \forall i\}\le\prod_ie^{-c_3\Lambda r_i^4}$. In its proof $\alpha_i=\{M(\mathfrak B_{r_i}(c_i))+|t|>M_i\}\subset\{M(\mathfrak B_{r_i}(c_i))>M_i/2\}$ if
$M_i\ge e^{C_0^{1/m}}\ge2|t|$, and Lemma 3.2(b) gives $\prod e^{-M_i^2/64}\le\prod e^{-\mathsf Y_i}$.
(f) *§8.* Let $\kappa_a=\#(Y_t\cap\mathfrak B_1(a))$ (both caps), $\mathcal A=\{\kappa_a\ge2C_0\}$, $r_a=\max\{r\in3^{\mathbb Z_{\ge0}}:\#(Y_t\cap\mathfrak B_r(a))\ge2C_0r^{2m}\}$. 8.1 and 8.2 hold with $2C_0$ for $C_0$ and $(10n)^m$ for $(3n)^m$ ($10\le36$ in the second case of the claim). For every selected $i$ one of the caps $\mathfrak B^+_{r_i}(\sigma_ii)$, $\sigma_i=\pm1$, has load $\ge C_0r_i^{2m}$; the family $(\sigma_ii,r_i)$ is admissible because
admissibility involves projective angles only. The union bounds 8.3, 8.4 now also run over the signs; the factor $2^{|I|}$ is absorbed by $2e^{-c_3\Lambda r_i^4}\le e^{-\frac12c_3\Lambda r_i^4}$. This proves (i).
(ii) The first claim is (a). For the second let $n$ be large (for bounded $n$ the count is bounded) and $\kappa\ge2C_0R^{2m}$, $C_0=C_0(m,t)$ fixed. On the event, $r=\max\{r\in R3^{\mathbb Z_{\ge0}}:\#(Y_t\cap\mathfrak B_r(c))\ge2C_0r^{2m}\}$ satisfies $\kappa<2C_0(3r)^{2m}$ and $r\le\gamma_2\sqrt n$, and one cap of radius $r$ has load $\ge C_0r^{2m}$. So the probability is at most
$\sum_{r\in R3^{\mathbb Z_{\ge0}},\,r^4\ge c\kappa^{2/m}}2e^{-c_3\Lambda r^4}\le Ce^{-c\kappa^{2/m}}$. $\square$

### 12.5 Means, zeros on arcs, near-critical points at level $\tau$

Cells $C_j$, charts $\psi_j$, $f_j=f\circ\psi_j$, sets $K_j^{+a}$, $F_{r,j}$, $G_{r,j}$ are those of [KU] §§3, 9 for the given $s\ge16$.

**Lemma 12.6 (means).** For $s\ge16$, $\eta'>0$ there is $n(s,\eta',t)$ such that for $n\ge n(s,\eta',t)$, all $j\in J$ and $\tau=\pm t$: $\ \mathbb EN(f_j-\tau;K_j^{+2})\le\nu_t\operatorname{vol}_n(C_j)+C_t(s+1)^{m-1}+\eta'$.
*Proof.* By [KU] (3.8) and [KL] Lemma 8.1, $K_j=T_j(Q_j)$, $T_j(u_j+h)=A_jh/(1+b_j\cdot h)$, $u_j$ the centre of $Q_j$, $|b_j|\le n^{-1/2}$, the singular values of $A_j$ lie in $[(1+m)^{-1},1]$ and $|\det A_j|=|e_i+v_j|^{-(m+1)}$, $v_j=u_j/\sqrt n$. For $|h|\le\sqrt ms/2$ and $\sqrt n\ge ms^2$, $|T_j(u_j+h)-A_jh|\le2|h|^2/\sqrt n\le1$. So with $I_j=[-\frac{s'}2,\frac{s'}2]^m$:
$K_j^{+2}\subset A_jI_j+\bar B(0,3)$. For $\omega\ge0$ put $\Pi_j(\omega)=A_j\big((-\frac{s'}2-\omega(1+m),\frac{s'}2+\omega(1+m))^m\big)$; since $|A_j^{-1}|\le1+m$, $A_jI_j+\bar B(0,\omega')\subset\Pi_j(\omega)$ for $\omega'<\omega$.
*Claim: $\mathbb EN(f_j-\tau;K_j^{+2})\le\mathbb EN(F-\tau;\Pi_j(5))+\eta'$ for $n\ge n(s,\eta',t)$.* Otherwise there are $n_l\to\infty$ and $j_l$ violating it; pass to a subsequence with $A_{j_l}\to A_*$, $s'_l\to s'_*$, and let $\Pi_*(\omega)$ be defined with $A_*$, $s'_*$. For large $l$, $K_{j_l}^{+2}\subset E_*:=\overline{\Pi_*(\frac72)}$, a compact convex set, and $U_*:=\Pi_*(4)\subset\Pi_{j_l}(5)$; $E_*\subset U_*$.
$f_{j_l}$ has the law of a field $h_{n_l}$, and $h_n\to F$ a.s. in $C^2(\bar U_*)$ ([KL] Lemma 11.1). A.s. $\tau$ is a regular value of $F$, so $\max(|F-\tau|,|\nabla F|)\ge3\mu$ on $\bar U_*$ for some random $\mu>0$, and $\max(|h_{n_l}-\tau|,|\nabla h_{n_l}|)\ge2\mu$ there for large $l$. The stability lemma [KL] 9.1 with $u=h_{n_l}-\tau$, $g=F-h_{n_l}$, thresholds $\mu_1$ for $|u|$ and $\mu$ for $|\nabla u|$,
$\mu_1\le\mu$ so small that $\mu_1/\mu<\operatorname{dist}(E_*,\partial U_*)$, applies as soon as $\sup_{\bar U_*}|g|<\mu_1$ and maps the components of $\{h_{n_l}=\tau\}$ contained in $E_*$ injectively to components of $\{F=\tau\}$ contained in $U_*$. (The lemma is local: only values in the tube $W_\Gamma\subset U_*$ enter.) So $\limsup_lN(h_{n_l}-\tau;E_*)\le N(F-\tau;U_*)$ a.s. By Proposition 12.5(ii) (for the levels $\pm t$) the variables
$N(h_{n_l}-\tau;E_*)$ are bounded in $L^2$, hence uniformly integrable, and Fatou's lemma gives $\limsup_l\mathbb EN(h_{n_l}-\tau;E_*)\le\mathbb EN(F-\tau;U_*)\le\mathbb EN(F-\tau;\Pi_{j_l}(5))$ for large $l$: a contradiction.
By Lemma 12.4, $\mathbb EN(F-\tau;\Pi_j(5))\le\nu_t|\det A_j|(s'+10(1+m))^m\le\nu_t|\det A_j|s'^m+C_t(s+1)^{m-1}$, and $\operatorname{vol}_n(C_j)=\int_{Q_j}|e_i+u/\sqrt n|^{-(m+1)}du\ge|\det A_j|s'^m-C s^{m+1}/\sqrt n$ ([KL] 8.3), the integrand being Lipschitz in $u/\sqrt n$. $\square$

**Lemma 12.7 (Proposition E\_K of [KU] at level $\tau$).** For $A\ge1$ there are $\theta>0$, $C'\ge1$ depending on $(A,m,T)$ such that for $n\ge400$, $|\tau|\le T$ and every $A$-admissible family $\mathcal E$ of arcs ([KU] §6): $\mathbb E\exp(\theta\sum_{e\in\mathcal E}\#(\{f=\tau\}\cap e))\le C'^{|\mathcal E|}$.
*Proof.* The proof in [KU] with $\phi_e(\zeta)=f(c_e+\zeta b_e/\sqrt n)-\tau(1+\zeta^2/n)^{n/2}$, holomorphic for $|\zeta|<\sqrt n$. By homogeneity the points of $\{f=\tau\}$ on $e$ are zeros $\zeta\in[-0.55,0.55]$ of $\phi_e$; $\phi_e(0)=f(c_e)-\tau$; and $\max_{|\zeta|\le2}|\phi_e|\le\Psi_e^*+e^2T$ with $\Psi_e^*$ as in [KU]. Jensen's formula gives $\#(\{f=\tau\}\cap e)\le\log_2\frac{\Psi_e^*+e^2T}{|f(c_e)-\tau|}$. *First factor:* with $N=|\mathcal E|$,
$\Phi^2=\sum(\Psi_e^*)^2$, $Y_\Phi=(\Phi-\mathbb E\Phi)_+$ and $\bar m,\sigma_{\rm E}$ as in [KU], AM–GM gives $\prod_e(\Psi_e^*+e^2T)^{2a}\le(\frac2N\Phi^2+2e^4T^2)^{aN}\le\big((4\bar m^2+2e^4T^2)e^{Y_\Phi^2/(N\bar m^2)}\big)^{aN}$, whose expectation is $\le2(4\bar m^2+2e^4T^2)^{aN}$ if $a\le\bar m^2/(4\sigma_{\rm E}^2)$. *Second factor:* on the classes of [KU] every subvector of $(f(c_e))$ has density
$\le\pi^{-|S|/2}$, hence so has $(f(c_e)-\tau)$, and the bound $4^N$ follows as there. $\square$

**Lemma 12.8 (near-critical points at level $\tau$).** With $\mathrm{Crit}_\mu(u;E)$ as in [KU] Remark 5.3, [KU] Lemma 10.2′ and Lemma 9.7 hold for $f^{c,O}-\tau$ in place of $f^{c,O}$, with $\mu_*,\mu_c$ independent of $\tau\in\mathbb R$; and so does (9.6) there, for $F_{r,j}-\tau$, $f_j-\tau$.
*Proof.* Lemma 10.2′ uses the bound $D_m'$ for the density of $(f^{c,O},\nabla f^{c,O})(u)$ at net points, which is uniform in the value. (9.6): if $|F_{r,j}-\tau|,|\nabla F_{r,j}|\le\mu$ and $|G_{r,j}|,|\nabla G_{r,j}|<\mu$ at a point, then $|f_j-\tau|,|\nabla f_j|\le2\mu$. Lemma 9.7: fix $\rho$, $q$ and $T_1$ with $T_1\ge2m_*(\rho+2)$, $e^{-T_1^2/(16\sigma_N(\rho+2)^2)}\le q/2$, and
$\alpha_j=\{\Psi^*_{c_j,O_j}(\rho+2)>T_1\}$. Off $\alpha_j$, Cauchy's estimates give $\|D^2f^{c_j,O_j}\|\le K=K(\rho,T_1,m)$ on $\bar B(0,\rho+1)$. Let $\mu\le K$, $h=\mu/(K\sqrt m)$. If $x\in\mathrm{Crit}_\mu(f^{c_j,O_j}-\tau;E_j)$ and $y$ is the nearest point of $h\mathbb Z^m$, then $|y-x|\le\frac\mu{2K}\le\frac12$ and $|f^{c_j,O_j}(y)-\tau|,|\nabla f^{c_j,O_j}(y)|\le2\mu$. By [KU] (N3) and (3.3) the joint
density of the vectors $(f^{c_j,O_j},\nabla f^{c_j,O_j})(y_j)$, $j\in G$, is $\le C(\rho)^{|G|}$, so the probability that such $y_j$ exist for all $j\in G$ is $\le(C(\rho)h^{-m}(4\mu)^{m+1})^{|G|}\le(C(\rho,T_1)\mu)^{|G|}$. Conclude as in [KU]: the joint probability is $\le(\frac q2+(C(\rho,T_1)\mu)^{1/2})^{|S|}\le q^{|S|}$ for $\mu\le\mu_c(q,\rho)$. $\square$

### 12.6 Proof of Theorem 5

Since $f(-x)=(-1)^nf(x)$, $\{f=t\}\cap(-C_j)$ is the antipode of $\{f=(-1)^nt\}\cap C_j$. All sums $\sum_\tau$ below run over the two (possibly equal) levels $t$ and $(-1)^nt$. For $m\ge3$ let $\mathcal G=\bigcup_k\mathcal G^{(k)}$ be the family of 11.1, $N^\circ_\tau(G)$ the number of components of $\{f|_{\mathbb S_G}=\tau\}$ contained in $\operatorname{relint}G$ ($k\ge2$), resp. of points of $\{f=\tau\}$ in it ($k=1$). For $m=2$ let $\mathcal G=\mathcal G^{(1)}=\mathcal E_{\rm co}$ and
$N^\circ_\tau(e)=\#(\{f=\tau\}\cap e)$. Put, as in [KU] §9 with $f-\tau$, $F_r-\tau$ for $f$, $F_r$:
$$\tilde X^\tau_j=\min(N(F_{r,j}-\tau;K_j^{+1}),M)\,\mathbf 1[\mathrm{Crit}_\mu(F_{r,j}-\tau;K_j^{+2})=\varnothing],\quad S^\tau_j=N(f_j-\tau;K_j^{+2}),$$
$B_1^\tau=\#\{j:\mathrm{Crit}_\mu(F_{r,j}-\tau;K_j^{+2})\ne\varnothing\}$, $B_2^\tau=\#\{j:\mathrm{Crit}_{2\mu}(f_j-\tau;K_j^{+2})\ne\varnothing\}$, $B_3=\#\{j:\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}$. The stability lemma [KL] 9.1 for $u=f_j-\tau$, $g=-G_{r,j}$ and for $u=F_{r,j}-\tau$, $g=G_{r,j}$ gives [KU] (9.2), (9.3) at level $\tau$, and the topological arguments of [KU] (9.1), Lemma 12.1 and (12.1) apply to $\{f=t\}$ (a.s. $f\ne\pm t$ at the
countably many vertices). So a.s.
$$N_t(f)\le\sum_\tau\Big[\sum_J\tilde X_j^\tau+\sum_J(S_j^\tau-M)_++M(B_1^\tau+B_2^\tau+B_3)+(m-1)!\sum_{k=1}^{m-1}\sum_{G\in\mathcal G^{(k)}}N_\tau^\circ(G)\Big].\tag{12.1}$$
*Parameters.* $0<\varepsilon\le1$, $\eta=\varepsilon/7$, $V=V_n$, $x=\frac{\eta v_{\min}|J|}{(m-1)(m-1)!}$. Choose in this order: $\eta_k$ as in (11.1) and $M^{(k)}$ from Proposition 12.5(i) in dimension $k$ (levels $\pm t$), $2\le k\le m-1$ (for $m=2$ there is no such $k$, and (11.2) and the events (E1$_k$), $k\ge2$, are void); $s\ge16$ with (11.2), $C_t(s+1)^{m-1}\le\eta v_{\min}$ (Lemma 12.6) and $2|\mathcal G^{(1)}|\log C'\le\theta x$ for the constants of Lemma 12.7 belonging to the admissibility constant of $\mathcal G^{(1)}$, which does not depend on $s$
([KU] Lemma 6.1, (12.4); possible as $|\mathcal G^{(1)}|\le C(s+1)^{m-1}|J|$); $M\ge\eta v_{\min}$ and $\ge$ the constant of Proposition 12.5(i) for $(m,R_s,A_m',\eta b_m)$; $\bar\delta=\eta v_{\min}/(3M)$; $\mu$ and $r$ as in [KU] §10, resp. 12.7, with Lemma 12.8 for [KU] Lemmas 9.7, 10.2′; $n_0$, also $\ge n(s,\eta v_{\min},t)$.
*Means.* By (9.2) at level $\tau$, $\tilde X_j^\tau\le S_j^\tau$ unless $\sup_{K_j^{+2}}|G_{r,j}|\ge\mu$. With Lemma 12.6, the choice of $s$ and $r$, and $\sum_J\operatorname{vol}_n(C_j)=V/2$: $\sum_\tau\sum_J\mathbb E\tilde X_j^\tau\le\nu_tV+2\cdot3\eta v_{\min}|J|$.
*Exceptional events,* for each $\tau$: (E1$_1$) $\sum_{\mathcal G^{(1)}}N^\circ_\tau>x$: probability $\le e^{-\theta x/2}$ by Lemma 12.7 and Chebyshev. (E1$_k$), $k\ge2$: as in 11.3 with Proposition 12.5(i) on each $\Sigma\in\mathfrak S_k$, since $N^\circ_\tau(G)\le\#(Y_{\tau,\Sigma}\cap\mathfrak B^{\Sigma,+}_{\sqrt m}(c_G))$: probability $\le Ce^{-cn}$. (E2) $\sum_J\tilde X_j^\tau\ge\sum_J\mathbb E\tilde X_j^\tau+\eta v_{\min}|J|$: Hoeffding, since
$\tilde X_j^\tau$ is a function of $F_r|_{\psi_j(K_j^{+2})}$ with values in $[0,M]$. (E3) $\sum_J(S_j^\tau-M)_+\ge\eta v_{\min}|J|$: probability $\le Ce^{-cn}$ by Proposition 12.5. (E4)–(E6) $B_1^\tau,B_2^\tau,B_3\ge\bar\delta|J|$: the proof of [KU] Lemma 9.8 with Lemma 12.8. All probabilities are $\le Ce^{-cn}$.
*Conclusion.* Outside these events (12.1) gives $N_t(f)\le\nu_tV+6\eta v_{\min}|J|+2(1+1+1+1)\eta v_{\min}|J|\le(\nu_t+7\eta)V=(\nu_t+\varepsilon)V$, because $v_{\min}|J|\le V/2$. $\blacksquare$

### 12.7 The speed $n$ is optimal for $m=2$

> **Proposition 12.9 [proved].** Let $m\ge2$ and $\Lambda_0<\infty$. There are $C<\infty$ and $n_0$ depending only on $(m,\Lambda_0)$ such that $\ \mathbb P\{N(f_n)\ge\Lambda_0V_n\}\ge e^{-Cn^{m/2}}$ for all $n\ge n_0$.

So for $m=2$ and every $\varepsilon>0$, $\ e^{-C(\varepsilon)n}\le\mathbb P\{N(f_n)>(\nu+\varepsilon)4\pi n\}\le C'(\varepsilon)e^{-c(\varepsilon)n}$ for large $n$: the speed in Theorem 1 cannot be improved. For $m\ge3$ the logarithm of the upper tail lies between $-Cn^{m/2}$ and $-cn$.

*Proof.* *The pattern.* Let $q\in\mathbb N$, $T_q$ the Chebyshev polynomial, $S(u)=\sum_{l=1}^mT_q(\sqrt mu_l)^2-\frac12$ (degree $2q$), $\mathsf Q=[-\frac1{\sqrt m},\frac1{\sqrt m}]^m\subset\bar B(0,1)$. The points of $[-1,1]$ where $|T_q|=1$ cut $[-1,1]$ into $q$ intervals, each with one zero of $T_q$; so $\mathsf Q$ is cut into $q^m$ boxes with $S\ge\frac12$ on the boundary of each box and $S=-\frac12$ at one interior
point. *If $\varphi$ is continuous near $\mathsf Q$ and $|\varphi-S|\le\frac14$ on $\mathsf Q$, every box contains a component of $\{\varphi=0\}$ in its interior*: $\varphi$ changes sign in the box and is positive on its boundary, so $\{\varphi=0\}$ meets the open box, and a component that meets it cannot leave it.
*The planted polynomials.* Let $n\ge200qm$ and let $H_c\in\mathcal H$ be the polynomial with $P^{H_c}_c=S$, i.e. $H_c\in\mathcal H_c^{(2q)}$. As $|T_q(z)|\le(2|z|+1)^q$, $|S|\le e^{Cq\log(q+1)}$ on $|w|\le\sqrt{2qm}$. By Lemma 6.1 and Lemma 6.3 with $\rho=\sqrt{2qm}$ there is $\beta_q\le Cq\log(q+1)$ with
$$\|H_c\|\le e^{\beta_q},\qquad\sup_{|w|\le\sqrt{2qm}}|P^{H_c}_{c'}(w)|\le e^{\beta_q}e^{-n\delta(c,c')^2/32},\qquad|\langle H_c,H_{c'}\rangle|\le\|H_c\|\,\|\Pi_c^{(2q)}H_{c'}\|\le e^{3\beta_q}e^{-n\delta(c,c')^2/32}\tag{12.2}$$
(enlarge $\beta_q$ for the last bound). Let $(c_i)_{i\in I}$ be a maximal set in $\mathbb S^m$ with pairwise projective angles $\ge\varrho_q/\sqrt n$, $\varrho_q\ge4$. By (1.2) with $\tau=2$ and $e^{-\Delta^2/32}\le e^{-\varrho_q^2/64}e^{-\Delta^2/64}$ for $\Delta\ge\varrho_q$, $\sum_{i'\ne i}e^{-n\delta(c_i,c_{i'})^2/32}\le Ce^{-\varrho_q^2/64}$, so with $\varrho_q^2=64(\beta_q+C)\le C'q\log(q+1)$ the sum over $i'\ne i$ of the second bounds in (12.2) (with $c=c_{i'}$, $c'=c_i$) is $\le\frac18$. By maximality
$|I|\ge c\varrho_q^{-m}n^{m/2}$, and $|I|\le Cn^{m/2}$.
Let $h=A\sum_{i\in I}H_{c_i}$, $A\ge1$. By (12.2), $\|h\|^2\le A^2|I|\,C e^{3\beta_q}\le C(A,q)n^{m/2}$.
*Counting.* $A^{-1}P^{f+h}_{c_i}=S+A^{-1}P^f_{c_i}+\sum_{i'\ne i}P^{H_{c_{i'}}}_{c_i}$. The last sum is $\le\frac18$ on $\bar B(0,1)$. $\sup_{\bar B(0,1)}|P^f_c|\le e\Psi_c$ with $\mathbb E\Psi_c\le C$ (proof of Lemma 3.2(a)), so for a suitable $A=A(m)$ the event $\{\sup_{\bar B(0,1)}|P^f_{c_i}|>A/8\}$ has probability $\le\frac18$ for each $i$, and by Markov's inequality with probability $\ge\frac34$ it fails for at least $|I|/2$ indices $i$.
For these $i$, $\psi_{c_i,O_i}(\bar B(0,1))$ contains at least $q^m$ components of $Z(f+h)$, and so does its antipode; all these sets are disjoint because $\varrho_q\ge4$. So with probability $\ge\frac34$,
$$N(f+h)\ge|I|q^m\ge c\Big(\frac{q^2}{\varrho_q^2}\Big)^{m/2}n^{m/2}\ge c\Big(\frac q{C\log(q+1)}\Big)^{m/2}n^{m/2}\ge\Lambda_0V_n$$
if $q=q(m,\Lambda_0)$ is large. *Cameron–Martin.* For the standard Gaussian vector $f$ of $\mathcal H$ and the event $\mathcal B=\{N(\cdot)\ge\Lambda_0V_n\}$,
$\mathbb P\{f\in\mathcal B\}=\mathbb E\big[\mathbf 1\{f+h\in\mathcal B\}e^{-\langle h,f\rangle-\|h\|^2/2}\big]\ge e^{-2\|h\|-\|h\|^2/2}\big(\tfrac34-\mathbb P\{\langle h,f\rangle>2\|h\|\}\big)\ge\tfrac12e^{-2\|h\|-\|h\|^2/2}\ge e^{-Cn^{m/2}}$. $\square$

## 13. Departures from the brief

No step of the brief that is needed for Kostlan's ensemble turned out to be false. The following were changed, repaired or replaced.
1. *Peaks* (brief §1) are taken in $\mathbb{RP}^m$, one for every nodal domain there, so that $x$ and $-x$ (at which $(f,\nabla f)$ is the same up to sign, i.e. degenerate) never occur together. Only the cell counts $S_j$ and the wall counts $N^\circ(G)$ are bounded by peaks (Lemma 2.1(a)); the passage from peaks to $N(f)$ on the sphere is not needed.
2. *Growth* (§3). The supremum must be taken in charts **re-centred at every point** $x$ of the ball ($M_x$ in §3 above). A supremum over a complex ball in the one chart at $c$ gives $|P_c(x+w)|\le Me^{Cr|w|+C|w|^2}$; the factor $e^{Cr|w|}$ spoils the approximation as soon as the relevant degree $D$ is below $r^2$, and such degrees do occur in Step 2 of Lemma 5.1 (small clusters). The weight $e^{-4|v|^2}$ makes the
   supremum local and its covariances summable; no weights $\theta_i$ are needed for the large suprema (Lemma 3.2(b)).
3. *Averaging lemma* (§4): true as stated; full proof in §5 with threshold $2^{-mt}$ (for growth of order 2 one may take $\beta=1$).
4. *Loads.* The exact loads $\mathcal K_i$ need not be fixed. With $M_i=\exp(C_0^{1/m}r_i^2)$ and the lower bound $C_0r_i^{2m}$ everything is a function of $r_i$, and there is no union over $\mathcal K_i$; $c'$ need not be small because $\lambda_0\asymp\log C_0$ is large.
5. *Many balls* (§5, (5.1)). Riesz representatives, orthonormal bases of the $U_i$, windows and the conjugation are replaced by the operator identity $U\mathsf T=\mathsf D\mathsf A$, $\mathsf A=I+\mathsf E$, with the spaces $\mathcal H_i$ of polynomials of degree $\le2k_i-1$ in the chart at $c_i$ (the window is the factor $(c_i\cdot x)^{n-\deg}$). The Kergin–Micchelli bound is proved with radius $r+2e(\rho+r)$ instead of
   $r+2(\rho+r)$, which is sufficient.
6. *Kac–Rice* (§6) is replaced by the elementary first-moment Lemma 7.1 (volume of the set of near-solutions), which needs no Kac–Rice theorem, no nondegeneracy beyond the density bound, and no measurability of the choice of peaks or of $S$.
7. *Union bound for $m\ge3$* (§7). A pigeonhole over the radii $3^l$ with the one-sided weights $2^{-l}$ gives an exponent smaller than $2/m$, and with $2^{-(l_0-l)}$ alone the entropy per ball is $\log n$ at $l=0$; the two-sided weights $w_l=\frac14\max(2^{-l},2^{-(l_0-l)})$ of 8.4 cure both.
8. *Size of the balls.* It suffices that $r_i\le\gamma_2\sqrt n$ with $\gamma_2=\gamma_2(m)$; no bound for $Lr_i$ is needed (8.2 treats the case $(2L+1)r_i>\sqrt n$ by $|Y|\le(3n)^m$). As required, $L$ depends only on $m$.
9. *Levels.* The brief asks for them only "if cheap". They are not covered by the antipodal bookkeeping of §§2–8: at a level $t\ne0$ two peaks may be antipodal, where $(f,\nabla f)$ is degenerate; one works with caps and keeps the fuller cap of each ball (12.4(f)). The cell means are obtained by comparison with the Bargmann–Fock field (Lemma 12.6), without a mean asymptotics on the sphere.
10. *Walls for $m\ge3$* (§8). The truncated wall counts $b_C$ of the brief are not used. Instead Theorem 4 is applied in dimension $k$ on each of the $O(n^{(m-k)/2})$ great $k$-spheres that contain the walls (§11).

## 14. Order of the constants; ledger

*Order.* Depending only on $m$, in this order: $\alpha_0$; $C_1',C_2'$ (§3); $c_0,c_1,C_1$ (Lemma 4.1); $c_2,C_2$ (Lemma 5.1); $C_*=4(m+1)$, then $C_3$ (Corollary 5.2); $\gamma_1,\gamma_2$; $C_5$ (Lemma 6.4); $C_7$, then $L$, then $C_6$ (Proposition 6.5); $C_8$ (Lemma 7.1); $C_9,c_3$ (Proposition 7.2: $C_0\ge C_9$ is a lower bound on the load parameter); $A_m',C_L$ (8.2).
Then, in Theorem 4: $\eta,A,R\to\eta'\to C_0(\eta')\to M\to n_3$. In Theorem 1: $\varepsilon\to\eta\to s\to M\to\bar\delta\to\mu\to r\to n_0$. In Theorems 2 and 5: $\varepsilon\to\eta\to\eta_k\to M^{(k)}\to s\to M\to\bar\delta\to\mu\to r\to n_0$ (in Theorem 5 all of them may depend on $t$, and $c_0$, $C_9$ are replaced by the values in 12.4).

| # | Claim | Tag | Depends on |
|---|---|---|---|
| 1 | Lemma 1.1 (components of $\{p\ne0\}$) | [proved] | Milnor 1964, Thm 3 |
| 2 | Lemma 2.1 (peaks) | [proved] | (T3), (T4), 1 |
| 3 | Lemmas 3.1–3.3 (kernel, suprema, local bounds) | [proved] | [KU] (3.1)–(3.5), Borell–TIS |
| 4 | Lemma 4.1 (property (H)) | [proved] | 1–3 |
| 5 | Lemma 5.1, Corollary 5.2 (averaging; choice of $k$ peaks) | [proved; uses $m\ge2$] | — |
| 6 | Lemmas 6.1–6.4 (norms, interpolation, decay, one ball) | [proved] | Lemma 3.1 |
| 7 | Proposition 6.5 (joint density for many balls) | [proved] | 6, (1.2) |
| 8 | Lemma 7.1, Proposition 7.2 (families of loaded balls) | [proved] | 3–7 |
| 9 | **Theorem 4** (core estimate, all $m\ge2$) | [proved] | 8, Lemma 2.1(b), (1.2) |
| 10 | **Theorem 3** (joint exponential tails for $m=2$ = Lemma U\_K$^{(2)}$ for $m=2$; exponent $2/m$ for $m\ge3$) | [proved] | 8 |
| 11 | **Theorem 1** ($m=2$, speed $n$) | [proved] | 9; [KU] §§6, 9, 10 without (E3) |
| 12 | **Theorem 2** (all $m\ge2$, speed $n$) | [proved] | 9 in dimensions $2,\dots,m$; [KU] 12.4, 12.6, 12.7 without (E3), (E1$_k$), $k\ge2$ |
| 13 | Corollaries 12.1, 12.2 | [proved] | 11, 12, [KL] Theorem A |
| 14 | Proposition 12.5 (Theorem 4 and one-ball tails at level $t$) | [proved; written as changes to §§2–9] | 2–9 |
| 14a | Lemmas 12.4, 12.6–12.8 (means by comparison with Bargmann–Fock; zeros on arcs; near-critical points at level $\tau$) | [proved] | 14; [KL] 8.1, 9.1, 11.1; [KU] §§5, 6, 8, 9 |
| 14b | **Theorem 5** (every level, all $m\ge2$, speed $n$) | [proved; checked more lightly than Theorems 1–4] | 14, 14a, [KU] §9, 12.4 |
| 14c | Proposition 12.9 (lower bound $e^{-Cn^{m/2}}$; optimality of the speed for $m=2$) | [proved] | Lemmas 3.2, 6.1, 6.3, (1.2), Cameron–Martin |
| 15 | Numerical checks (below) | [numerical] | `code_A/check_core.py` |

*What stays open.* For $m\ge3$ the natural speed $n^{m/2}$ (at any level). The loss is in the choice of only $k=\lceil r^2\rceil$ of the $\ge C_0r^{2m}$ peaks of a loaded ball: with $k$ points in arbitrary position interpolation of values and gradients needs degree $\asymp k$, and the density bound costs $e^{Ck^2}$. For the exponent $r^{2m}$ one would have to use $\asymp r^{2m}$ peaks at once, that is, to control the position of the
peaks relative to algebraic hypersurfaces of degree $\ll r^2$ and not only their clustering at points.

*Numerics* (`code_A/check_core.py`, output `code_A/check_core.out`, a few seconds; $m=2$; evidence only). (1) Lemma 6.3: over $2\cdot10^4$ random $(n,d,\rho,\delta,w)$ the logarithm of the ratio of the two sides is $\le-1.84$. (2) Lemma 6.2(ii) for exponentials and clustered nodes: ratio $\le0.008$. (3) Lemma 6.4: $\log\det(\mathsf D\mathsf D^{\mathsf T})+4(m+1)\sum\ell\ge0$ in all tests ($k\le5$, clusters of relative size down to
$10^{-4}$). (4) Proposition 6.5: three balls with $k=3$ clustered points each, $n=400$, exact joint covariance from the kernel in 120-digit arithmetic: $\log\det UU^{\mathsf T}-\sum_i\log\det\mathsf D_i\mathsf D_i^{\mathsf T}$ is between $-2.2$ and $2.1$ for centre distances $3$ to $14$ (claim: $\ge-N\log8=-56.1$ for large separation); with one large ball ($k=7$) and three small ones ($k=1,2,1$), $n=900$, distances $6$ to $12$, the difference is between $0$ and $3$. A first version of this test replaced $\mathcal H$ by polynomials of degree $\le45$ in one chart,
which cannot represent functions near the other two centres, and gave meaningless large negative values; it was discarded. (5) The combinatorial core of Lemma 5.1 (with $s$ replaced by the supremum over $t$ of $(1+t\log2)$ times the left side of (5.3)): $\operatorname{avg}\ell/(1+s)\le1.01$ over random hierarchical clusters. (3)–(5) use small random samples; they test the algebra, not the constants.

## 15. Steps an auditor should attack hardest

1. **Lemma 4.1**: the count of peaks with $|P|>2\tau$ by components of $\{p\ne0\}$ and Lemma 2.1(d); $D\le\alpha_0^2n$; the order $c_0\to C_1$; Case 2 (few points, small $\rho$); the use of charts re-centred at $x$ while $q$ is counted in the chart at $c$.
2. **Lemma 5.1**, Steps 2–5: the threshold $2^{-mt}$, the recursion (5.4) with $\theta=\frac12(1-\frac1m)$, the exponent $p=\frac{2m}{m+1}>1$, and that $B$, hence $c_2$, does not depend on $C_0$, $r$, $\mathcal K$.
3. **Proposition 6.5**: the identity $U\mathsf T=\mathsf D\mathsf A$ (it uses $U_i=\mathsf D_i\mathsf R_i$ on all of $\mathcal H$), the bound (6.4) for balls of very different radii, and the choice of $L$ before $C_0$.
4. Lemma 6.2: identity (6.2), the double vanishing at repeated nodes, the bound with radius $r+2e(\rho+r)$ independent of the positions of the nodes.
5. Lemma 7.1: $\mathcal T\subset\liminf\{|Q_{1/l}|\ge v_{1/l}\}$; the cancellation of the terms $2(m+1)\Sigma_i(x)$; the factor $\varrho^{-(m+1)}$.
6. 8.2–8.4: maximality of $r_a$ over *all* powers of $3$; the count of families in 8.3; the choice of $C_0(\eta')$; the two uses of $w_l$ in 8.4.
7. §§10, 11: that no other term of [KU] §10 and 12.7 uses the joint part of Propositions J\_K, J\_K$^{\rm mix}$; that $M^{(k)}$ is fixed before $s$; the number of great $k$-spheres.
8. §12 (Theorem 5): the bound $|Y_t|\le(10n)^m$ for non-homogeneous level sets; the choice of one of two antipodal caps in 12.4(f); the comparison with the Bargmann–Fock field in Lemma 12.6 (local use of the stability lemma, uniform integrability from Proposition 12.5(ii)); the bookkeeping of the two levels $t$, $(-1)^nt$ in (12.1).
9. Proposition 12.9: $\varrho_q^2\le C'q\log(q+1)$ against $q^2$, and the norm of $h$.
10. The quoted form of Milnor's Theorem 3, checked against the original paper (only the consequence Lemma 1.1, $\#\le C_md^m$, is needed; it also follows from Warren, Trans. Amer. Math. Soc. 133 (1968), Theorem 2, or from the refined Bézout count of [KU] §12.2).

## 16. Literature

Short check on 21 December 2026 (two web searches; the sources were read through the search results only), on top of the 2026 searches recorded in [KU] §2 and in `targets/kostlan-upper-tail/AUDIT.md`. Exponential concentration of the nodal count on both sides is known for random spherical harmonics on $\mathbb S^2$ (Nazarov–Sodin 2009), for arithmetic random waves on $\mathbb T^2$ (Rozenshein) and for related Laplace eigenfunctions (Lakshmi Priya, arXiv:2012.10302).
Rivera–Vanneuville (arXiv:1711.05009) prove lower-tail bounds for planar stationary fields and state that for Kostlan polynomials concentration is "not known (neither from below nor from above)". McAuley (arXiv:2601.04002) has superpolynomial concentration for stationary fields. For Kostlan's ensemble, Diatta–Lerario, Gayet–Welschinger and Ancona bound probabilities of counts of the order of the *maximal* count;
Aguirre–Nguyen–Wang (arXiv:2402.08773) treat the number of real roots of random polynomials in one variable. Muirhead–Wigman (arXiv:2406.09659) prove concentration for the *area* of the giant excursion component of Kostlan's ensemble (upper deviations at speed $n$), not for the number of components. We found no upper tail near the mean for the nodal count of Kostlan's ensemble beyond the speed $\sqrt n$ of [KU]. **New as far as we can tell**; the search was short.

## 17. Proposed text for the N095 sheet

*(Item, Kostlan's ensemble, upper tail at speed $n$.)* Let $f_n$ be Kostlan's ensemble on $\mathbb S^m$, $m\ge2$, and $V_n=\operatorname{vol}(\mathbb S^m)n^{m/2}$. For every $\varepsilon>0$ there are $c,C>0$ with
$$\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le Ce^{-cn}\qquad(n\ge1).$$
For $m=2$ this is the natural speed, and it is optimal: $\mathbb P\{N(f_n)\ge\Lambda n\}\ge e^{-C(\Lambda)n}$ for every $\Lambda$ and large $n$. Together with the lower tail of item (8) it gives $\mathbb P\{|N(f_n)-4\pi\nu_{BF}n|>\varepsilon n\}\le Ce^{-cn}$ on $\mathbb S^2$. For $m=2$ the component counts in balls of radius $R/\sqrt n$ with separated centres have joint tails $\prod_aCe^{-c\kappa_a}$, uniformly in $n$. The same upper tail holds for the number of components of $\{f_n=t\}$, $t\in\mathbb R$, with $\nu_{BF}$ replaced by the density $\nu_t$ of components of $\{F_{BF}=t\}$.

*Idea of the proof.* Only one term of the argument of item (10) was slower than the volume: the excess over a fixed level $M$ of the component counts of unit cells. In every nodal domain take a maximum point of $|f|$ (a peak). If a cell contains many peaks, consider the largest ball around it, of radius $r/\sqrt n$, that contains at least $C_0r^{2m}$ peaks. In this ball $f$ is approximated by polynomials of
degree $D\asymp C_0^{1/m}r^2$ up to $e^{-cD\log C_0}$, and a polynomial of degree $D$ separates at most $CD^m$ peaks; so most peaks satisfy $|f|\le e^{-cD\log C_0}$. If the peaks cluster, the approximation is better on the clusters, and an averaging argument shows that the mean of $\log(1/|f|)$ over the peaks is at least $cC_0^{1/m}r^2$ times the mean of $\log(2r/|x-y|)$ over pairs of peaks (this uses
$m\ge2$). A random choice gives $k=\lceil r^2\rceil$ peaks at which $\sum\log(1/|f|)$ exceeds both $cC_0^{1/m}r^4\log C_0$ and a large multiple of $\sum_{\rm pairs}\log(2r/|x-y|)$. The joint density of $(f,\nabla f)$ at $k$ points of the ball is at most $\exp(Cr^4+C\sum_{\rm pairs}\log(2r/|x-y|))$, by test polynomials that are products of squares of linear factors. For many balls with separated centres the
densities multiply: interpolation with doubled nodes (Kergin, Micchelli) turns the influence of the other balls into a small perturbation $I+E$ of the identity on the direct sum of the spaces of low-degree polynomials at the centres. So a family of loaded balls has probability at most $\prod\exp(-cC_0^{1/m}\log C_0\,r_i^4)$, and a union bound over disjoint families gives the excess term at speed $n$. For $m\ge3$ the components that
cross cell walls are counted on $O(n^{(m-k)/2})$ great $k$-spheres, $2\le k<m$, on which $f_n$ is again Kostlan's ensemble of degree $n$.

*Still open for this ensemble:* the speed $n^{m/2}$ of the upper tail for $m\ge3$; the lower tail at levels $t\ne0$ was not considered here.

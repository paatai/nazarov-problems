# Blind reconstruction — target `nodal-concentration-bf` (level 1: statements only)

Role: blind reconstructor (`targets/ROLES.md`). Level 1 (only the hypotheses (W1)–(W3), the definitions and the three claimed
statements L1–L3 were given). Date 2026-12-08.

Files read in this target folder: `NOTE.md` §§1–3 only. Not read: `constructor_A.md`, any audit file, any `code_*` folder other than
my own `code_blind/`, PROGRESS/STATE/REPORT, problems entries. Literature used only for standard tools: Nazarov–Sodin 2016
(Theorem 1, quoted as (T1) in NOTE §1), Pitt 1982 (association of positively correlated Gaussian vectors), Borell–TIS, Dudley's
entropy bound, Hoeffding's inequality, Cameron–Martin, Steiner's formula. Because of blindness no line-by-line comparison with the
constructor's written proof is made here; the coordinator should do the comparison.

STATUS: complete.

## 0. Verdicts

| claim | verdict |
|---|---|
| L1 (lower tail, speed vol S(R), class (WN), β > 2) | **VALID** — complete independent proof in §2 |
| L2 (P{N_S(R;F)=0} ≥ p₀^{vol S(R)+√2 R per S+2π} for BF; speed R² optimal) | **VALID** — proof in §3 |
| L3 (upper tail at speed vol S(R) ⇒ exponential tail of unit-box count, finite range) | **VALID** — proof in §4 |

What had to be made precise (none changes a statement):
- L1: c = c(ε, q) and R₀ = R₀(ε, q, S). The order of choices L → M → δ → r → m matters; it is legitimate because the
  instability bound (Lemma P) is uniform in the truncation radius r. The remainder $G_r=(q-q_r)*W$ only needs to be sup-small on a
  box (no gradient control needed); β > 2 enters only through a Schur bound for the Lipschitz constant of the
  $\ell^2$-of-sups functional in the Borell–TIS step (Lemma G).
- L2: $p_0=\mathbb P(\min_{[0,1]^2}F>0)$ ($\approx0.204$ numerically); the exponent is the Steiner bound for the number of closed unit
  lattice squares meeting $\bar S(R)$. "Speed optimal" requires 0 < ε < ν (ν > 0 for BF). The argument works for every (WN) field
  with $K\ge0$.
- L3: $N(F;\Lambda(0,1))$ read as components contained in the box (the convention of $N_S$); the hypothesis is needed for one
  ε only (ε = 1 gives c = c(1)/(ν+1)); only finite range and stationarity are used.

## 1. Conventions and standard facts used

**Boxes, counts.** $\Lambda(x,\ell)=x+(-\ell/2,\ell/2)^2$ (open square), $\bar\Lambda$ its closure. For $f\in C(\mathbb R^2)$,
$Z(f)=f^{-1}(0)$; for a bounded open $U$, $N(f;U)$ := number of connected components of $Z(f)$ **contained in** $U$ (value in
$\{0,1,\dots,\infty\}$). $N_S(R;f)=N(f;S(R))$, $S(R)=RS$. "per" = perimeter ($\mathcal H^1$ of the boundary).

**(N1) Locality.** For bounded open $U$, a set $C\subset U$ is a component of $Z(f)$ iff it is a component of the compact set
$K=Z(f)\cap\bar U$. Hence $N(f;U)$ depends only on $f|_{\bar U}$.
*Proof.* (⇒) $C$ is a connected subset of $K$, so $C\subset C'$ for a component $C'$ of $K$; $C'$ is a connected subset of $Z(f)$,
so $C'\subset C$. (⇐) Let $C\subset U$ be a component of $K$. In a compact Hausdorff space a component is the intersection of the
clopen sets containing it, and this family is closed under finite intersections. The compact sets $V\cap(K\cap\partial U)$ ($V$
clopen in $K$, $V\supset C$) have empty intersection (as $C\cap\partial U=\emptyset$), so one of them is empty: there is $V_0$
clopen in $K$ with $C\subset V_0\subset U$. $V_0$ is compact, hence closed in $Z(f)$; and $V_0=K\cap O$ with $O$ open, so
$V_0=Z(f)\cap(O\cap U)$ is open in $Z(f)$. Thus $V_0$ is clopen in $Z(f)$ and contains the component $\tilde C$ of $Z(f)$
containing $C$; $\tilde C$ is a connected subset of $K$ containing $C$, so $\tilde C=C$. □

**(N2) Superadditivity.** If $U_1,\dots,U_m\subset U$ are pairwise disjoint open sets then $N(f;U)\ge\sum_iN(f;U_i)$
(components contained in disjoint sets are distinct, and all are contained in $U$).

**(N3) Measurability.** On the set $\mathcal G_U$ of $f\in C^2$ for which $0$ is a regular value on $\bar U$, each component of $Z(f)$
in $U$ has a thin gradient-flow collar inside $U$ (as in Lemma S below), so $N(g;U)\ge N(f;U)$ for $g$ sup-close to $f$ on $\bar U$:
$N(\cdot;U)$ is lower semicontinuous at points of $\mathcal G_U$, hence Borel on $\mathcal G_U$. All fields below lie in
$\mathcal G_U$ a.s. (Lemma P with $r=\infty$, resp. its truncated version), so every count used is a random variable. Events
such as (Stab$_\delta$) below are measurable because minima of continuous random functions over compact sets are infima over
rational points.

**White noise.** $W$ is the isonormal Gaussian process on $L^2(\mathbb R^2)$; for $h\in L^2$, $(h*W)(x):=W(h(x-\cdot))$, a
centered stationary Gaussian process with $\mathbb E[(h*W)(x)(h*W)(y)]=\int h(x-z)h(y-z)\,dz$.
For a Borel set $A$ let $\mathcal F(A)=\sigma(W(\varphi):\varphi\in L^2,\ \varphi=0\text{ a.e. off }A)$ (completed). For pairwise
disjoint $A_1,\dots,A_m$ these σ-algebras are independent (jointly Gaussian, uncorrelated families). If $\operatorname{supp}h\subset
\bar B(0,a)$, then $(h*W)(x)$ is $\mathcal F(\bar B(x,a))$-measurable, and a continuous version restricted to a closed set $E$ is
$\mathcal F(E+\bar B(0,a))$-measurable (it is determined by its values at the countably many rational points of $E$, up to limits).

**Lemma A (sup bound).** Let $h\in C^1(\mathbb R^2)$ with $h,|\nabla h|\in L^2$, $X=h*W$. Then $X$ has a continuous version and for
every closed square $Q$ of side $\ell$:
$\mathbb E\sup_Q|X|\le\|h\|_2+C_D\,\ell\,\|\nabla h\|_2$ and $\mathbb E\sup_Q|X|^2\le(\|h\|_2+C_D\ell\|\nabla h\|_2)^2+4\|h\|_2^2$,
with $C_D$ an absolute constant.
*Proof.* $h(u+v)-h(u)=\int_0^1\nabla h(u+\tau v)\cdot v\,d\tau$ and Minkowski give
$\mathbb E(X_s-X_t)^2=\|h(\cdot+(s-t))-h\|_2^2\le|s-t|^2\|\nabla h\|_2^2$. So the canonical metric satisfies
$d(s,t)\le\|\nabla h\|_2|s-t|$ and the covering numbers satisfy $N(Q,d,u)\le\lceil\sqrt2\,\ell\|\nabla h\|_2/u\rceil^2$, $=1$ for
$u\ge\sqrt2\ell\|\nabla h\|_2$. Dudley's entropy bound gives a continuous version and
$\mathbb E\sup_{s,t\in Q}|X_s-X_t|\le C\int_0^{\sqrt2\ell\|\nabla h\|_2}\sqrt{\log N(Q,d,u)}\,du=C_D\ell\|\nabla h\|_2$; add
$\mathbb E|X_{t_0}|\le\|h\|_2$. For the second moment apply two-sided Borell–TIS to $\sup_Q|X|=\sup_{t\in Q\cap\mathbb Q^2,\pm}(\pm X_t)$
(σ² = $\|h\|_2^2$): $\mathbb E(\sup|X|-\mathbb E\sup|X|)^2\le\int_0^\infty 2u\cdot 2e^{-u^2/(2\sigma^2)}du=4\sigma^2$. □

**Lemma B (regularity).** If $h\in C^3(\mathbb R^2)$ and $\partial^\alpha h\in L^2$ for $|\alpha|\le3$, then $h*W$ has a $C^2$ version
and $\partial^\alpha(h*W)=(\partial^\alpha h)*W$ (continuous versions) for $|\alpha|\le2$.
*Proof.* For $|\alpha|\le2$, $\partial^\alpha h\in C^1$ with $\partial^\alpha h,\nabla\partial^\alpha h\in L^2$, so Lemma A gives
continuous versions $X_\alpha$ of $(\partial^\alpha h)*W$. Fix $|\alpha|\le1$, $j$, $x$, $t$. The Riemann sums of
$\int_0^tX_{\alpha+e_j}(x+se_j)ds$ converge a.s. (continuity) to the pathwise integral and in $L^2(\Omega)$ to
$W\big(\int_0^t\partial^{\alpha+e_j}h(x+se_j-\cdot)ds\big)=W\big(\partial^\alpha h(x+te_j-\cdot)-\partial^\alpha h(x-\cdot)\big)$
(Riemann sums of the continuous $L^2$-valued map $s\mapsto\partial^{\alpha+e_j}h(x+se_j-\cdot)$, plus the fundamental theorem of
calculus pointwise). So $X_\alpha(x+te_j)-X_\alpha(x)=\int_0^tX_{\alpha+e_j}(x+se_j)ds$ a.s.; simultaneously for rational $x,t$,
then for all $x,t$ by continuity. Hence $X_\alpha\in C^1$ with $\partial_jX_\alpha=X_{\alpha+e_j}$; apply to $\alpha=0$ and $|\alpha|=1$. □

**(BT) Borell–TIS.** $(X_t)_{t\in T}$ centered Gaussian, $T$ countable, $\sup_TX_t<\infty$ a.s. ⇒ $\mathbb E\sup_TX_t<\infty$ and
$\mathbb P(\sup_TX_t-\mathbb E\sup_TX_t>u)\le\exp(-u^2/(2\sigma_T^2))$, $\sigma_T^2=\sup_T\mathbb EX_t^2$ (two-sided with factor 2).

**(Ho) Hoeffding.** Independent $Y_1,\dots,Y_m\in[0,M]$: $\mathbb P(\sum(Y_i-\mathbb EY_i)\le-t)\le\exp(-2t^2/(mM^2))$.

**(Pi) Pitt (Ann. Probab. 10 (1982) 496–499).** A Gaussian vector with pairwise nonnegative covariances is associated; hence for
coordinatewise nondecreasing events $A_1,\dots,A_m$: $\mathbb P(\bigcap A_i)\ge\prod\mathbb P(A_i)$.

**(K) Planar convex geometry.** For a bounded open convex $K$ and $t>0$, $K_{-t}:=\{x:B(x,t)\subset K\}$ satisfies
$\operatorname{vol}(K\setminus K_{-t})\le t\operatorname{per}K$ (coarea formula for $d=\operatorname{dist}(\cdot,\mathbb R^2\setminus K)$,
$|\nabla d|=1$ a.e.; the level sets $\{d=s\}$ are boundaries of the convex sets $\{d\ge s\}\subset\bar K$, whose perimeters are
$\le\operatorname{per}K$). Steiner: $\operatorname{vol}(\bar K+\bar B(0,t))=\operatorname{vol}K+t\operatorname{per}K+\pi t^2$.
Consequence used twice: if $\Lambda_k=\Lambda(Dk,D)$ ($k\in\mathbb Z^2$) is the tiling by squares of side $D$, then
$\#\{k:\Lambda_k\subset S(R)\}\,D^2\ge\operatorname{vol}(S(R)_{-2D})\ge R^2\operatorname{vol}S-2DR\operatorname{per}S$
(a point $x$ with $B(x,2D)\subset S(R)$ lies in some $\bar\Lambda_k\subset\bar B(x,\sqrt2D)\subset S(R)$).

## 2. L1 — lower tail at speed vol S(R) for the class (WN)

Claim. Under (W1)–(W3): for every ε > 0 there are c > 0, R₀ with
$\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le2e^{-c\operatorname{vol}S(R)}$ for all R ≥ R₀.

### 2.1 Truncation and its elementary properties
Fix $\chi\in C_c^\infty(\mathbb R^2)$, $0\le\chi\le1$, $\chi=1$ on $B(0,1)$, $\operatorname{supp}\chi\subset B(0,2)$. For $r\ge1$:
$\chi_r=\chi(\cdot/r)$, $q_r=q\chi_r$, $h_r=q-q_r=q(1-\chi_r)$, $F_r=q_r*W$, $G_r=h_r*W$. Then $F=F_r+G_r$ (continuous versions;
they agree a.s. at all rational points, hence everywhere). Write $r=\infty$ for $F$ itself ($q_\infty=q$).

- (T1') $q_r\in C^3$, $\operatorname{supp}q_r\subset\bar B(0,2r)$, and since $|\partial^\gamma\chi_r|\le\|\partial^\gamma\chi\|_\infty$ for
  $r\ge1$, Leibniz gives $K_3:=\sup_{r\in[1,\infty]}\sum_{|\alpha|\le3}\|\partial^\alpha q_r\|_2\le C_\chi\sum_{|\alpha|\le3}\|\partial^\alpha q\|_2<\infty$ (W1).
- (T2') For $|\alpha|\le3$: $\|\partial^\alpha h_r\|_2\le C_\chi\sum_{\gamma\le\alpha}\|\partial^\gamma q\|_{L^2(|x|\ge r)}\to0$ ($r\to\infty$),
  because every $\partial^\gamma(1-\chi_r)$ vanishes on $B(0,r)$ and is bounded uniformly in $r\ge1$.
- (T3') $|h_r|\le|q|\le A(1+|x|)^{-\beta}$ (W2).
- (T4') By Lemma B, $F,F_r,G_r$ have $C^2$ versions with $\partial^\alpha F_r=(\partial^\alpha q_r)*W$ etc. $F_r|_E$ is
  $\mathcal F(E+\bar B(0,2r))$-measurable (finite range $4r$).
- (T5') Nondegeneracy. $\sigma^2:=\operatorname{Var}F(0)=\|q\|_2^2>0$ by (W3). $\Sigma:=\operatorname{Cov}\nabla F(0)=(\langle\partial_iq,\partial_jq\rangle)_{ij}$
  is positive definite: otherwise $a\cdot\nabla q\equiv0$ for a unit vector $a$, so $q$ is constant on every line parallel to $a$, and
  $q\in L^2$ forces $q\equiv0$. $\mathbb E[F(0)\partial_jF(0)]=\int q\,\partial_jq=\lim_r\frac12\int\partial_j(q_r^2)=0$, so $F(0)$ and
  $\nabla F(0)$ are independent; the same holds for $F_r$, with $\sigma_r^2=\|q_r\|_2^2\to\sigma^2$, $\Sigma_r\to\Sigma$ by (T2').
  Fix $r_0\ge1$ with $\sigma_r^2\ge\sigma^2/2$ and $\det\Sigma_r\ge\det\Sigma/2$ for all $r\in[r_0,\infty]$.

### 2.2 Lemma S (deterministic stability; only $f$ needs a gradient condition, $g$ is merely continuous)
Let $\ell>2$, $\Lambda=\Lambda(x_0,\ell)$, $\Lambda'=\Lambda(x_0,\ell-2)$, $\delta\in(0,1)$, and $f\in C^2(\mathbb R^2)$ with
(Stab$_\delta$): $|\nabla f(x)|\ge\sqrt\delta$ for every $x\in\bar\Lambda$ with $|f(x)|\le\delta$.
Then $N(g;\Lambda)\ge N(f;\Lambda')$ for every $g\in C(\mathbb R^2)$ with $\sup_{\bar\Lambda}|g-f|<\delta$.

*Proof.* Let γ be a component of $Z(f)$ contained in $\Lambda'$. As $|\nabla f|\ge\sqrt\delta$ on γ, the implicit function theorem
makes $Z(f)$ an embedded $C^2$ arc near each point of γ; γ is compact and connected, hence an embedded circle. On the open set
$U'=\{x\in\Lambda:\nabla f(x)\ne0\}$ the field $V=\nabla f/|\nabla f|^2$ is $C^1$. For $p\in\gamma$ let $x_p(\cdot)$ be the maximal
solution in $U'$ of $\dot x=V(x)$, $x(0)=p$; then $\frac d{dt}f(x_p(t))=1$, i.e. $f(x_p(t))=t$.
*Flow lines reach the levels ±δ inside a ball of radius √δ.* While $|t|\le\delta$ and $x_p(t)$ is defined, $|f(x_p(t))|\le\delta$
and $x_p(t)\in\Lambda$, so $|\dot x_p|=|\nabla f(x_p)|^{-1}\le\delta^{-1/2}$ and $|x_p(t)-p|\le|t|\delta^{-1/2}\le\sqrt\delta$. Since
$\operatorname{dist}(p,\mathbb R^2\setminus\Lambda)\ge1>\sqrt\delta$, the trajectory stays in the compact set
$\bar B(p,\sqrt\delta)\cap\{|f|\le\delta\}\subset U'$; a maximal solution leaves every compact subset of $U'$, so $x_p$ is defined on
$[-\delta,\delta]$ with values in $\bar B(p,\sqrt\delta)\subset\Lambda$. Put $\Phi_\gamma(p,t)=x_p(t)$ on $\gamma\times[-\delta,\delta]$
(continuous by continuous dependence) and $T_\gamma=\Phi_\gamma(\gamma\times[-\delta,\delta])\subset\Lambda$ (compact).
(i) *Injectivity, disjointness.* If $x_p(t)=x_{p'}(t')$ with $p\in\gamma$, $p'\in\gamma'$ (components in $\Lambda'$), then
$t=t'$ (apply $f$), and by uniqueness the two solutions coincide, so $p=p'$. Thus $\Phi_\gamma$ is injective and
$T_\gamma\cap T_{\gamma'}=\emptyset$ for $\gamma\ne\gamma'$.
(ii) *Boundary.* $\Phi_\gamma$ is continuous and injective on the 2-manifold $\gamma\times(-\delta,\delta)$, hence open (invariance
of domain). So $O_\gamma=\Phi_\gamma(\gamma\times(-\delta,\delta))\subset\operatorname{int}T_\gamma$ and
$\partial T_\gamma\subset\Phi_\gamma(\gamma\times\{\pm\delta\})$, where $|f|=\delta$.
(iii) Let $g$ be as stated. On $\partial T_\gamma$, $|g|\ge|f|-|g-f|>0$; $g<0$ on $\Phi_\gamma(\gamma\times\{-\delta\})$ and $g>0$ on
$\Phi_\gamma(\gamma\times\{\delta\})$. Along $t\mapsto x_p(t)$ the intermediate value theorem gives $z\in O_\gamma$ with $g(z)=0$. Let
$C$ be the component of $Z(g)$ containing $z$. As $C\cap\partial T_\gamma=\emptyset$, $C=(C\cap\operatorname{int}T_\gamma)\sqcup
(C\setminus T_\gamma)$ with both parts relatively open; $C$ is connected and meets $\operatorname{int}T_\gamma$, so
$C\subset T_\gamma\subset\Lambda$. By (i) different γ give different $C$. □

### 2.3 Lemma P (instability is unlikely, uniformly in the truncation radius)
Fix $\ell\ge1$, $Q=\bar\Lambda(0,\ell)$. For $r\in[r_0,\infty]$, $\delta\in(0,1)$ let $E_r(\delta)=\{F_r$ satisfies (Stab$_\delta$) on $Q\}$
(i.e. $|\nabla F_r|\ge\sqrt\delta$ wherever $x\in Q$, $|F_r(x)|\le\delta$). $E_r(\delta)$ grows as δ decreases. Claim: for every
$\eta>0$ there is $\delta(\eta,\ell)\in(0,1)$ such that $\mathbb P(E_r(\delta)^c)\le\eta$ for all $r\in[r_0,\infty]$ and all
$\delta\le\delta(\eta,\ell)$.

*Proof.* Let $\|D^2f\|:=|\partial_{11}f|+2|\partial_{12}f|+|\partial_{22}f|$ (≥ operator norm of the Hessian). Lemma A applied to
$\partial^\alpha q_r$ ($|\alpha|=2$; these are $C^1$ with $\partial^\alpha q_r,\nabla\partial^\alpha q_r\in L^2$) and (T1') give
$\mathbb E\sup_Q\|D^2F_r\|\le4(1+C_D\ell)K_3=:C_2(\ell)$ for all $r\in[1,\infty]$. For $T>0$ let $D_T=\{\sup_Q\|D^2F_r\|\le T\}$;
$\mathbb P(D_T^c)\le C_2(\ell)/T$. Partition $Q$ into $N_\delta=\lceil\ell/\sqrt\delta\rceil^2\le4\ell^2/\delta$ closed squares $Q_i$
of side $\le\sqrt\delta$, centres $y_i$. If $x\in Q_i$ violates (Stab$_\delta$) and $D_T$ holds, then $|x-y_i|\le\sqrt{\delta/2}$ and
Taylor's formula on the segment $[x,y_i]\subset Q$ give $|\nabla F_r(y_i)|<(1+T)\sqrt\delta$ and
$|F_r(y_i)|\le\delta+\sqrt\delta\sqrt{\delta/2}+\tfrac T2\cdot\tfrac\delta2\le(2+T)\delta$. By independence of
$F_r(y_i)\sim N(0,\sigma_r^2)$ and $\nabla F_r(y_i)\sim N(0,\Sigma_r)$ and (T5'),
$\mathbb P(|F_r(y_i)|\le(2+T)\delta,\ |\nabla F_r(y_i)|<(1+T)\sqrt\delta)\le\frac{2(2+T)\delta}{\sqrt{2\pi}\,\sigma_r}\cdot
\frac{\pi(1+T)^2\delta}{2\pi\sqrt{\det\Sigma_r}}\le\frac{2(2+T)(1+T)^2\delta^2}{\sigma\sqrt{\det\Sigma}}$. A union bound gives
$\mathbb P(E_r(\delta)^c)\le\frac{C_2(\ell)}T+\frac{8\ell^2(2+T)(1+T)^2}{\sigma\sqrt{\det\Sigma}}\,\delta$.
Take $T=2C_2(\ell)/\eta$, then $\delta(\eta,\ell)$ making the second term $\le\eta/2$. Nothing depends on $r\in[r_0,\infty]$. □
(With $r=\infty$ this contains Bulinskaya's lemma: a.s. $0$ is a regular value of $F$ on $Q$.)

### 2.4 Lemma L (the truncated count is asymptotically not smaller)
Let $\ell>4$, $\Lambda^-=\Lambda(0,\ell-2)$, $\Lambda^{--}=\Lambda(0,\ell-4)$, $M\in\mathbb N$. Then
$\liminf_{r\to\infty}\mathbb E[N(F_r;\Lambda^-)\wedge M]\ge\mathbb E[N(F;\Lambda^{--})\wedge M]$.

*Proof.* Given $\eta>0$, Lemma P (side $\ell-2$, $r=\infty$) gives δ with $\mathbb P(E_\infty(\delta)^c)\le\eta$. On
$E_\infty(\delta)\cap\{\sup_{\bar\Lambda^-}|G_r|<\delta\}$, Lemma S ($f=F$, outer box $\Lambda^-$, inner box $\Lambda^{--}$,
$g=F_r=F-G_r$) gives $N(F_r;\Lambda^-)\ge N(F;\Lambda^{--})$. By Lemma A and (T2'),
$\mathbb E\sup_{\bar\Lambda^-}|G_r|\le\|h_r\|_2+C_D\ell\|\nabla h_r\|_2\to0$, so $\mathbb P(\sup|G_r|\ge\delta)\le\eta$ for large $r$.
Hence $\mathbb E[N(F_r;\Lambda^-)\wedge M]\ge\mathbb E[N(F;\Lambda^{--})\wedge M]-2M\eta$ for large $r$. □

### 2.5 Lemma G (few boxes where the far field is not small) — the only place where β > 2 is used
Let $L\ge1$, $\Lambda_k=\Lambda(Lk,L)$, $I\subset\mathbb Z^2$ finite, $n=|I|\ge1$, $e_r:=\mathbb E\sup_{\bar\Lambda(0,L)}|G_r|^2$, and
$\sigma_*^2:=A^2a_Lb_L$ with $a_L:=\int_{\mathbb R^2}(1+\operatorname{dist}(y,\bar\Lambda(0,L)))^{-\beta}dy\le L^2+\int_0^\infty(4L+2\pi s)(1+s)^{-\beta}ds$
and $b_L:=\sup_y\sum_{k\in\mathbb Z^2}(1+\operatorname{dist}(y,\bar\Lambda_k))^{-\beta}\le9+\sum_{j\ge2}8j(1+(j-1)L)^{-\beta}$
(at most $8j$ boxes have $\ell^\infty$-index distance $j$ from a box containing $y$, and they are at distance $\ge(j-1)L$); both
are finite **because β > 2**. Then (a) $e_r\to0$ as $r\to\infty$; (b) if $\delta,\theta>0$ and $e_r\le\theta\delta^2/4$:
$\mathbb P\big(\#\{k\in I:\sup_{\bar\Lambda_k}|G_r|\ge\delta\}\ge\theta n\big)\le\exp\!\big(-\theta\delta^2n/(8\sigma_*^2)\big)$.

*Proof.* (a) Lemma A and (T2'): $e_r\le(\|h_r\|_2+C_DL\|\nabla h_r\|_2)^2+4\|h_r\|_2^2\to0$.
(b) Let $v_k=\sup_{\bar\Lambda_k}|G_r|$ and $\Psi=(\sum_{k\in I}v_k^2)^{1/2}$. As $\#\{k:v_k\ge\delta\}\le\delta^{-2}\Psi^2$, it suffices to
bound $\mathbb P(\Psi\ge\delta\sqrt{\theta n})$. By continuity, $\Psi=\sup_\tau X_\tau$, $X_\tau=\sum_{k\in I}a_k\varsigma_kG_r(x_k)$, over the
countable set of $\tau=((a_k),(\varsigma_k),(x_k))$ with $a_k\in\mathbb Q_{\ge0}$, $\sum a_k^2\le1$, $\varsigma_k=\pm1$,
$x_k\in\bar\Lambda_k\cap\mathbb Q^2$. Here $X_\tau=W(\varphi_\tau)$, $\varphi_\tau(y)=\sum_ka_k\varsigma_kh_r(x_k-y)$, and with
$H_k(y):=\sup_{x\in\bar\Lambda_k}|h_r(x-y)|\le A(1+\operatorname{dist}(y,\bar\Lambda_k))^{-\beta}$ (T3'):
$\operatorname{Var}X_\tau=\sup_{\|f\|_2\le1}\big(\sum_ka_k\varsigma_k(h_r*f)(x_k)\big)^2\le\sup_{\|f\|_2\le1}\sum_k\big(\textstyle\int H_k|f|\big)^2
\le\sup_k\|H_k\|_1\cdot\sup_y\sum_kH_k(y)\le\sigma_*^2$
(Cauchy–Schwarz in $k$, then Schur's test: $(\int H_k|f|)^2\le\|H_k\|_1\int H_kf^2$, summed over $k$). Also
$\mathbb E\Psi\le(\mathbb E\Psi^2)^{1/2}=(ne_r)^{1/2}\le\tfrac12\delta\sqrt{\theta n}$ by stationarity. By (BT),
$\mathbb P(\Psi\ge\delta\sqrt{\theta n})\le\mathbb P(\Psi-\mathbb E\Psi\ge\tfrac12\delta\sqrt{\theta n})\le e^{-\theta\delta^2n/(8\sigma_*^2)}$. □

### 2.6 Proof of L1
Fix ε > 0 and S. If ε ≥ ν the event is empty (N ≥ 0 ≥ (ν−ε)vol S(R)); assume 0 < ε < ν. Choose, **in this order**:
1. $L\ge5$ with $\mathbb E N(F;\Lambda(0,L-4))\ge(\nu-\varepsilon/16)L^2$ — possible by (T1) for the open unit square
   ($\mathbb EN(F;\Lambda(0,L'))/L'^2\to\nu$; and $(L-4)^2/L^2\to1$).
2. $M\in\mathbb N$ with $\mathbb E[N(F;\Lambda(0,L-4))\wedge M]\ge(\nu-\varepsilon/8)L^2$ (monotone convergence).
3. $\eta=\varepsilon L^2/(16M)$ and $\delta=\delta(\eta,L)\in(0,1)$ from Lemma P with $\ell=L$:
   $\mathbb P(E_r(\delta)^c)\le\eta$ for **all** $r\in[r_0,\infty]$.
4. $\theta=\varepsilon L^2/(8M)$.
5. $r\ge r_0$ so large that $\mathbb E[N(F_r;\Lambda(0,L-2))\wedge M]\ge(\nu-\varepsilon/8)L^2-\varepsilon L^2/16$ (Lemma L, $\ell=L$) and
   $e_r\le\theta\delta^2/4$ (Lemma G(a)). (Choosing r after δ is legitimate only because Lemma P is uniform in r.)
6. $m\in\mathbb N$ with $(m-1)L>4r$.

For $k\in\mathbb Z^2$: $\Lambda_k=\Lambda(Lk,L)$, $\Lambda_k^-=\Lambda(Lk,L-2)$, $E_k=\{F_r$ satisfies (Stab$_\delta$) on $\bar\Lambda_k\}$,
$Y_k=(N(F_r;\Lambda_k^-)\wedge M)\mathbf 1_{E_k}\in[0,M]$, $B_k=\{\sup_{\bar\Lambda_k}|G_r|\ge\delta\}$.
- (a) Stationarity: $Y_k\overset d=Y_0$ and $\mathbb EY_0\ge\mathbb E[N(F_r;\Lambda(0,L-2))\wedge M]-M\,\mathbb P(E_0^c)\ge(\nu-\varepsilon/4)L^2$.
- (b) $Y_k$ is $\mathcal F(\bar\Lambda_k+\bar B(0,2r))$-measurable ((N1), (T4')). If $k\ne k'$, $k\equiv k'\pmod m$, then
  $|k-k'|_\infty\ge m$, $\operatorname{dist}(\bar\Lambda_k,\bar\Lambda_{k'})\ge(m-1)L>4r$, so the enlarged sets are disjoint: within
  each residue class $a\in\{0,\dots,m-1\}^2$ the $Y_k$ are independent.
- (c) On $E_k\cap B_k^c$, Lemma S ($f=F_r$, outer box $\Lambda_k$, inner box $\Lambda_k^-$, $g=F$, $\sup_{\bar\Lambda_k}|g-f|=\sup|G_r|<\delta$)
  gives $N(F;\Lambda_k)\ge N(F_r;\Lambda_k^-)\ge Y_k$; on $E_k^c$, $Y_k=0$. Hence $N(F;\Lambda_k)\ge Y_k-M\mathbf 1_{B_k}$ always.

Let $I=\{k:\Lambda_k\subset S(R)\}$, $n=|I|$; by (K), $\operatorname{vol}S(R)\ge nL^2\ge\operatorname{vol}S(R)-2LR\operatorname{per}S$. By (N2) and (c):
$$N_S(R;F)\ \ge\ \sum_{k\in I}N(F;\Lambda_k)\ \ge\ \sum_{k\in I}Y_k-M\,\#\{k\in I:B_k\}.\qquad(\star)$$
*Event Ω₁*: for every class, with $I_a=I\cap(a+m\mathbb Z^2)$ and $t=\varepsilon L^2n/(4m^2)$,
$\sum_{I_a}Y_k>\mathbb E\sum_{I_a}Y_k-t$. By (Ho) and $|I_a|\le n$: $\mathbb P(\Omega_1^c)\le m^2e^{-2t^2/(nM^2)}=m^2e^{-\varepsilon^2L^4n/(8m^4M^2)}$.
On Ω₁: $\sum_IY_k\ge n\mathbb EY_0-m^2t\ge(\nu-\varepsilon/2)L^2n$.
*Event Ω₂*: $\#\{k\in I:B_k\}<\theta n$. Lemma G(b): $\mathbb P(\Omega_2^c)\le e^{-\theta\delta^2n/(8\sigma_*^2)}$.
On Ω₁∩Ω₂, by (⋆): $N_S(R;F)\ge(\nu-\varepsilon/2)L^2n-M\theta n=(\nu-5\varepsilon/8)L^2n\ge(\nu-5\varepsilon/8)\operatorname{vol}S(R)-2\nu LR\operatorname{per}S
\ge(\nu-\varepsilon)\operatorname{vol}S(R)$ once $R\ge16\nu L\operatorname{per}S/(3\varepsilon\operatorname{vol}S)$.
With $c_0=\min\{\varepsilon^2L^4/(8m^4M^2),\ \theta\delta^2/(8\sigma_*^2)\}$ and $n\ge\operatorname{vol}S(R)/(2L^2)$ (true for
$R\ge4L\operatorname{per}S/\operatorname{vol}S$):
$$\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le(m^2+1)e^{-c_0\operatorname{vol}S(R)/(2L^2)}\le2e^{-c\operatorname{vol}S(R)},\qquad c=\frac{c_0}{4L^2},$$
for all $R\ge R_0$, where $R_0$ also ensures $(m^2+1)e^{-c\operatorname{vol}S(R)}\le2$. □

### 2.7 Bookkeeping for L1
- c depends on ε (through L, M, δ, θ, r, m) and on q, not on S; R₀ depends on ε and S. The claim allows this.
- (W1) to order 3: $C^2$ sample paths (Lemma B; needed for the gradient flow in Lemma S and Taylor in Lemma P) and the
  r-uniform Hessian bound $K_3$ (Lemma P). (W2) with β > 2: only $a_L,b_L<\infty$ in Lemma G (β > 1 suffices for $q\in L^2$).
  (W3): σ > 0, det Σ > 0. Theorem (T1) of NS: only $\mathbb EN(F;\Lambda(0,L))/L^2\to\nu$; a.s. convergence and ν > 0 are not used.
- No step needs exponential moments of N: the lower tail only uses the truncation $N\wedge M$ (Cramér's obstruction concerns the
  upper tail only).

## 3. L2 — P{N_S(R;F)=0} ≥ p₀^{vol S(R)+√2 R per S+2π} for Bargmann–Fock; optimality of speed R²

Let $F$ be BF, covariance $K(x-y)=e^{-|x-y|^2/2}>0$; $F$ has $C^2$ (indeed real-analytic) paths. Put $Q_0=[0,1]^2$ and
$p_0:=\mathbb P(\min_{Q_0}F>0)$.

**Step 1: $p_0>0$.** The law μ of $F|_{Q_0}$ is a centered Gaussian measure on the separable Banach space $C(Q_0)$; its
Cameron–Martin space is the RKHS of $K$ restricted to $Q_0$, which contains $\kappa_0=K(\cdot-0)|_{Q_0}$ with norm $\le K(0)^{1/2}=1$. Let
$h=2e\,\kappa_0$; since $|x|^2\le2$ on $Q_0$, $h\ge2$ on $Q_0$, and $\|h\|_{CM}\le2e$. Then $\{\|F-h\|_\infty<1\}\subset\{\min_{Q_0}F>1\}$,
and the Cameron–Martin shift inequality for the symmetric convex set $B=\{\|\varphi\|_\infty<1\}$ gives
$\mu(h+B)\ge e^{-\|h\|_{CM}^2/2}\mu(B)\ge e^{-2e^2}\mu(B)$, and $\mu(B)>0$ because $0$ lies in the topological support of a centered
Gaussian measure. So $p_0\ge e^{-2e^2}\mathbb P(\sup_{Q_0}|F|<1)>0$. Also $p_0\le\mathbb P(F(0)>0)=1/2$.

**Step 2: association.** Let $Q_1,\dots,Q_m$ be distinct closed unit lattice squares $z_i+Q_0$, $z_i\in\mathbb Z^2$. Claim:
$\mathbb P(\min_{\cup Q_i}F>0)\ge p_0^m$. For $\eta>0$ and $N\in\mathbb N$ let $D_N=2^{-N}\mathbb Z^2$ and
$A_i^{N,\eta}=\{F(x)>\eta\ \forall x\in Q_i\cap D_N\}$. The finite Gaussian vector $(F(x))_{x\in\cup_iQ_i\cap D_N}$ has positive
covariances, and the $A_i^{N,\eta}$ are nondecreasing events, so by (Pi) and stationarity (integer translates)
$\mathbb P(\bigcap_iA_i^{N,\eta})\ge\prod_i\mathbb P(A_i^{N,\eta})\ge\mathbb P(\min_{Q_0}F>\eta)^m$. As $N\to\infty$,
$\bigcap_iA_i^{N,\eta}$ decreases to $\{F>\eta$ on the dyadic points of $\cup Q_i\}\subset\{\min_{\cup Q_i}F\ge\eta\}\subset\{\min_{\cup Q_i}F>0\}$
(continuity, density). Hence $\mathbb P(\min_{\cup Q_i}F>0)\ge\mathbb P(\min_{Q_0}F>\eta)^m$ for every $\eta>0$; let $\eta\downarrow0$.

**Step 3: counting.** Let $Q_1,\dots,Q_m$ be the closed unit lattice squares meeting $\bar S(R)$. They cover $\bar S(R)$, have
disjoint interiors and diameter $\sqrt2$, so $\bigcup Q_i\subset\bar S(R)+\bar B(0,\sqrt2)$ and by Steiner (K)
$m\le\operatorname{vol}S(R)+\sqrt2\operatorname{per}S(R)+2\pi=\operatorname{vol}S(R)+\sqrt2R\operatorname{per}S+2\pi$.
On $\{\min_{\cup Q_i}F>0\}$ we have $Z(F)\cap S(R)=\emptyset$, hence $N_S(R;F)=0$. By Step 2 and $p_0\in(0,1)$:
$$\mathbb P\{N_S(R;F)=0\}\ \ge\ p_0^{\,m}\ \ge\ p_0^{\operatorname{vol}S(R)+\sqrt2R\operatorname{per}S+2\pi}\qquad\text{for every }R>0.\ \square$$

**Step 4: optimality of the speed.** For BF, ν > 0 (NS 2016, the spectral density $\propto e^{-2\pi^2|\lambda|^2}$ is positive
everywhere; this is the cited NS positivity criterion). For $0<\varepsilon<\nu$,
$\{N_S(R;F)=0\}\subset\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}$, so
$\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\ge\exp\{-\log(1/p_0)(R^2\operatorname{vol}S+\sqrt2R\operatorname{per}S+2\pi)\}$,
i.e. $\liminf_R R^{-2}\log\mathbb P\{\cdots\}\ge-\log(1/p_0)\operatorname{vol}S>-\infty$. No bound $e^{-\phi(R)}$ with
$\phi(R)/R^2\to\infty$ can hold; together with L1 the lower-tail speed for BF is exactly $R^2$ (for ε < ν; for ε ≥ ν the event is
empty, so "optimal" is meant for ε < ν). □

Remark. L2 extends verbatim to every (WN) field with $K\ge0$ everywhere (e.g. $q\ge0$): Step 2 only needs $K\ge0$, and in Step 1
one takes $h=c\sum_iK(\cdot-y_i)$ over a fine grid $\{y_i\}\subset Q_0$, which lies in the RKHS and is positive on $Q_0$ because $K$ is
continuous with $K(0)>0$.

## 4. L3 — upper tail at speed vol S(R) forces an exponential tail of the unit-box count (finite range)

Claim. $F=q*W$, $q$ compactly supported with (W1)–(W3). If for every ε > 0 there are $c(\varepsilon)>0$, $R(\varepsilon)$ with
$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le e^{-c(\varepsilon)\operatorname{vol}S(R)}$ for $R\ge R(\varepsilon)$, then
$\mathbb P\{N(F;\Lambda(0,1))\ge k\}\le Ce^{-ck}$ for all $k\ge0$.
(Reading: $N(F;\Lambda(0,1))$ = number of components of $Z(F)$ contained in the open unit box — the same convention as $N_S$.)

*Proof.* Only the hypothesis with ε = 1 is used; write $c_1=c(1)$. Let $\operatorname{supp}q\subset\bar B(0,a)$ and $D=2a+2$. For
$z\in\mathbb Z^2$ let $X_z=N(F;\Lambda(Dz,1))$. By (N1), $X_z$ is a function of $F|_{\bar\Lambda(Dz,1)}$, which is
$\mathcal F(\bar\Lambda(Dz,1)+\bar B(0,a))$-measurable; for $z\ne z'$, $\operatorname{dist}(\bar\Lambda(Dz,1),\bar\Lambda(Dz',1))\ge D-1>2a$,
so these sets are disjoint and the $X_z$ are independent; by stationarity they are distributed as $X:=N(F;\Lambda(0,1))$.
Let $I_R=\{z:\Lambda(Dz,1)\subset S(R)\}$. It contains $\{z:\Lambda(Dz,D)\subset S(R)\}$, so by (K)
$|I_R|\ge(\operatorname{vol}S(R)-2DR\operatorname{per}S)/D^2\ge\operatorname{vol}S(R)/(2D^2)$ for $R\ge R_2$. By (N2), $N_S(R;F)\ge\sum_{z\in J}X_z$ for every $J\subset I_R$.

Let $p_k=\mathbb P(X\ge k)$ and $k_0=4(\nu+1)D^2$. Fix $k\ge k_0$ with $p_k>0$ and put $m_R=\lfloor(\nu+1)\operatorname{vol}S(R)/k\rfloor+1$, so
$km_R>(\nu+1)\operatorname{vol}S(R)$ and $m_R\le\operatorname{vol}S(R)/(4D^2)+1\le|I_R|$ for $R\ge R_3$. Choosing $J\subset I_R$ with $|J|=m_R$:
$$e^{-c_1\operatorname{vol}S(R)}\ \ge\ \mathbb P\{N_S(R;F)>(\nu+1)\operatorname{vol}S(R)\}\ \ge\ \mathbb P(X_z\ge k\ \forall z\in J)=p_k^{\,m_R}\qquad(R\ge\max(R(1),R_2,R_3)).$$
So $\log(1/p_k)\ge c_1\operatorname{vol}S(R)/m_R\ge c_1\operatorname{vol}S(R)/\big((\nu+1)\operatorname{vol}S(R)/k+1\big)$; letting $R\to\infty$,
$p_k\le e^{-c_1k/(\nu+1)}$ for every $k\ge k_0$ (trivially if $p_k=0$). For $k<k_0$, $p_k\le1\le e^{c_1k_0/(\nu+1)}e^{-c_1k/(\nu+1)}$.
Hence the claim with $c=c_1/(\nu+1)$, $C=e^{c_1k_0/(\nu+1)}$. □

Remarks. (i) Only finite range, stationarity and locality (N1) are used; (W1)–(W3) only make $F$ a continuous field with finite ν.
(ii) Equivalently: upper concentration at speed $R^2$ requires $\mathbb Ee^{\theta X}<\infty$ for some θ > 0 — the Cramér obstruction
noted by Rivera–Vanneuville, made rigorous here for finite-range fields. (iii) If instead $N(F;\Lambda(0,1))$ meant components *meeting* the box, the variables would no longer be
local and the proof above would not apply as written; the claim as stated uses the "contained in" convention.

## 5. Numerical evidence (evidence only; `code_blind/p0_bf.py`, output `code_blind/p0_bf.out`)
BF sampled through the exact series $F(x)=e^{-|x|^2/2}\sum_{j,k\le J}a_{jk}x_1^jx_2^k/\sqrt{j!k!}$ on squares centred at 0
(truncation error < 1e-12 for the J used), minimum taken over a grid.
- $p_0=\mathbb P(\min_{[0,1]^2}F>0)\approx0.204\pm0.001$ (2·10⁵ samples, 41×41 grid; 81×81 grid gives 0.205 ± 0.002). So the L2 bound
  reads $\mathbb P\{N_S(R;F)=0\}\ge e^{-1.59(\operatorname{vol}S(R)+\sqrt2R\operatorname{per}S+2\pi)}$ numerically.
- Association (L2 Step 2): $\mathbb P(F>0\text{ on }[0,2]^2)\approx0.046\ge p_0^4\approx0.0017$;
  $\mathbb P(F>0\text{ on }[0,3]^2)\approx0.0063\ge p_0^9\approx6\cdot10^{-7}$ (consistent; the product bound is far from tight).
- Steiner count (L2 Step 3): for discs of radius 0.3…55.5 (two centres) the number of closed unit lattice squares meeting the disc
  is always below $\pi R^2+2\sqrt2\pi R+2\pi$ (max excess −5.2).
No numerics were attempted for the speed in L1 (speed $R$ versus $R^2$ cannot be distinguished at simulable sizes).

## 6. Notes for the coordinator
- Blindness: the constructor's proof was not read, so no comparison is recorded; the reconstruction above is self-contained
  modulo the standard tools listed in §1 and Theorem (T1) of NS 2016.
- Points a hostile auditor should check against the written proof (where an error would most likely hide):
  1. **Order of quantifiers in L1**: δ must be chosen before the truncation radius r, which needs the instability bound to be
     uniform in r (Lemma P: uses $\sup_r\|\partial^\alpha q_r\|_2$ for $|\alpha|\le3$ and $\sigma_r,\det\Sigma_r$ bounded below).
  2. **The far field is not finite range**: the count of boxes with $\sup|G_r|\ge\delta$ is controlled by Borell–TIS for the
     $\ell^2$-of-sups norm $\Psi$, whose Lipschitz constant $\sigma_*$ is bounded by a Schur test needing β > 2 (Lemma G). Per-box
     bounds combined by a union bound cannot give $e^{-cR^2}$, because the far fields of different boxes are correlated.
  3. **Stability transfer**: only the truncated field $F_r$ needs the gradient condition; the perturbation $G_r$ only needs to be
     sup-small (Lemma S), so no control of $\nabla G_r$ is needed (the hint's "or its gradient" is not required).
  4. Unbounded box counts are handled by truncating at M; the M·#(bad boxes) loss is absorbed by θ = εL²/(8M).
- L3 is elementary (independence over separated unit boxes) and uses only ε = 1; L2 uses only $K\ge0$ (Pitt) plus $p_0>0$.

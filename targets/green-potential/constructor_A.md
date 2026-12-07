# Constructor A — N006 / P011-Q3 (necessity of the NTV Green-potential conditions)

Version 2. Notation and normalisations as in `NOTE.md` §2. Tags: [proved] (= written proof, audit pending), [conditional on X],
[numerical], [failed].

**Precise statement attacked.** For integrable $w,v\ge0$ on $\mathbb T$ (also: finite positive measures), does boundedness of
$H=i(I-2P_+):L^2(w^{-1})\to L^2(v)$ imply each of (8.2), (8.3), (8.4), (8.5), (8.6) (with Poisson extensions, $u'=\partial_zu$,
$G$ the Green function of $\mathbb D$, conditions holding with some finite constant)? **Answer obtained: no, for each of the five**
— unconditionally for (8.2), (8.3), (8.5), (8.6); for (8.4) conditionally on a published theorem (LSUT). (8.1) *is* necessary.

## 0. Summary of results

* **Prop. 1 [proved].** (8.1) is necessary: $\sup_{z}w(z)v(z)\le\|H\|^2_{L^2(w^{-1})\to L^2(v)}$.
* **Prop. 2 [proved].** One-weight case $w=1/v$, $v\in A_2(\mathbb T)$: all of (8.1)–(8.6) hold, with constants depending only on
  $Q=\sup_z v(z)w(z)$ (and on $[v]_{A_2}$ for (8.4)). So the one-weight case is not decisive.
* **Thm. 3 [proved] (answer to Q(8.2), Q(8.3), Q(8.5), Q(8.6): NO).** There is a pair of integrable weights $w,v$ on $\mathbb T$
  with supports in two disjoint closed arcs (so $H:L^2(w^{-1})\to L^2(v)$ is bounded, and (8.1), (8.4) hold) for which (8.2),
  (8.3), (8.5), (8.6) all fail. Mechanism: $w$ is "point-mass-like" at infinitely many scales; then $G(|v'|^2w)/v$ behaves like the
  logarithmic potential of $w$, which is unbounded. Quantitative form: smeared unit point masses of width $\delta$ give
  $\|H\|\le C$ while the constants in (8.2), (8.3), (8.5), (8.6) are $\gtrsim\log(1/\delta)$.
* **Thm. 3+ [proved].** Same conclusion with $w,v>0$ a.e.: add $\kappa e^{-1/\mathrm{dist}(t,D)}$ ($D$ = atom centres and $0$) to both weights.
* **Lemma 4 [proved].** For supports in disjoint closed arcs, (8.1) and (8.4) always hold. Hence (8.4) cannot be refuted this way.
* **Thm. 5 [conditional on the theorem of Lacey–Sawyer–Uriarte-Tuero that their Cantor pair is bounded].** For that pair
  ($v$ = Cantor measure, $w$ = point masses at the zeros of $\mathcal Hv$ in the gaps), $\|H_0\|=\infty$, i.e. (8.4) fails, and
  $G(|v'|^2w)=\infty$ at a point. Mechanism: testing $H_0$ against $g=v$ forces $\sum_zw(\{z\})P(v,G_z)^2<\infty$, a global dual pivotal
  sum, which diverges (one unit per generation).
* **Thm. 6 [conditional on the same theorem].** Absolutely continuous version: truncation to $N$ generations (oscillation argument),
  smearing of the atoms, and gluing of rescaled copies give $w,v\in L^1(\mathbb T)$ with $H$ bounded and $\|H_0\|=\infty$
  ($\|H_0\|\gtrsim\sqrt N$ on the $N$-th copy, $\|H\|$ uniformly bounded).

## 1. Preliminaries

**(P1) Harnack gradient bound.** For a finite positive measure $\mu$ on $\mathbb T$ and $u=P[\mu]$: $P_z(t)=\mathrm{Re}\frac{t+z}{t-z}$,
so $|\nabla_zP_z(t)|=\frac{2}{|t-z|^2}=\frac{2}{1-|z|^2}P_z(t)$ and $|\nabla u(z)|\le\frac{2u(z)}{1-|z|^2}$, i.e. $|u'/u|\le\frac1{1-|z|^2}$.

**(P2) Green's formula with dilations.** For $U\in C^2(\mathbb D)$ and $0<\rho<1$ put $U_\rho(z)=U(\rho z)\in C^\infty(\overline{\mathbb D})$. Then
$U_\rho(z)=\int U_\rho P_z\,dm-\frac1{2\pi}\int_{\mathbb D}G(z,\zeta)\Delta U_\rho(\zeta)\,dA(\zeta)$, and
$\int G(z,\zeta)\Delta U_\rho(\zeta)dA(\zeta)=\int_{|\xi|<\rho}G(z,\xi/\rho)(\Delta U)(\xi)\,dA(\xi)$. If $\Delta U\ge\mu\ge0$
(density) then Fatou ($\rho\to1$) gives $G(\mu)(z)\le 2\pi\liminf_{\rho\to1}\bigl(\int U_\rho P_z\,dm-U_\rho(z)\bigr)$.

**(P3) Chain rule.** For harmonic $u_1,u_2$ and $F\in C^2$: $\Delta F(u_1,u_2)=\sum_{i,j}F_{ij}\nabla u_i\cdot\nabla u_j$.

**(P4) Lower bound for $G$.** $G(z,\zeta)=-\log|\varphi_z(\zeta)|\ge\frac12(1-|\varphi_z(\zeta)|^2)=\frac{(1-|z|^2)(1-|\zeta|^2)}{2|1-\bar z\zeta|^2}$.
In $\mathbb H$: $G_{\mathbb H}(z,\zeta)=\frac12\log\bigl(1+\frac{4\,\mathrm{Im}z\,\mathrm{Im}\zeta}{|z-\zeta|^2}\bigr)\ge\frac12\frac{X}{1+X}$, $X=\frac{4\,\mathrm{Im}z\,\mathrm{Im}\zeta}{|z-\zeta|^2}$.
Two consequences used below (write $z=x_0+iy$, $\zeta=x_0+re^{i\theta}$, $\eta=\mathrm{Im}\zeta$):
  (G1) if $r\le y/2$ then $|z-\zeta|\in[y/2,3y/2]$, $X\le8$, so $G\ge\frac{8\eta}{81y}$;
  (G2) if $r\ge2y$ then $|z-\zeta|\in[r/2,3r/2]$, $X\le8$, so $G\ge\frac{8y\eta}{81r^2}$.

**(P5) Cayley transfer.** $\Phi(\zeta)=\frac{\zeta-i}{\zeta+i}:\mathbb H\to\mathbb D$; on $\mathbb R$, $dm(\Phi(t))=\frac{dt}{\pi(1+t^2)}$ and
$P_{\Phi(\zeta)}(\Phi(t))=\frac{\eta(1+t^2)}{(\xi-t)^2+\eta^2}$ ($\zeta=\xi+i\eta$). Hence for $F\in L^1(\frac{dt}{1+t^2})$ and $f=F\circ\Phi^{-1}$:
$P_{\mathbb D}[f]\circ\Phi=P_{\mathbb H}[F]$, $P_{\mathbb H}[F](\zeta)=\frac1\pi\int\frac{\eta F(t)}{(\xi-t)^2+\eta^2}dt$. Moreover
$G_{\mathbb D}(\Phi\zeta,\Phi\zeta')=G_{\mathbb H}(\zeta,\zeta')$, $\partial_\zeta(u\circ\Phi)=(u'\circ\Phi)\Phi'$, $dA(\Phi\zeta)=|\Phi'(\zeta)|^2dA(\zeta)$.
Consequently, for $w=W\circ\Phi^{-1}$, $v=V\circ\Phi^{-1}$ (functions), every quantity in (8.1)–(8.3), (8.5), (8.6) is
transported exactly: e.g. $G_{\mathbb D}(|v'|^2w)\circ\Phi=G_{\mathbb H}(|V'|^2W)$, $K_{\mathbb D}\circ\Phi=K_{\mathbb H}$,
$M_{\mathbb D}\circ\Phi=M_{\mathbb H}$, $N_{\mathbb D}\circ\Phi=N_{\mathbb H}$ (each density carries exactly one factor $|\Phi'|^2$).

## 2. Prop. 1 — necessity of (8.1) [proved]

**Proposition 1.** Let $w,v\ge0$ be integrable on $\mathbb T$ and suppose $\int|Hf|^2v\,dm\le\|H\|^2\int|f|^2w^{-1}dm$ for all
$f\in L^2(w^{-1})$. Then $w(z)v(z)\le\|H\|^2$ for every $z\in\mathbb D$.

*Proof.* Fix $z$, let $b(\zeta)=\frac{\zeta-z}{1-\bar z\zeta}$ ($|b|=1$ on $\mathbb T$), $k_z(\zeta)=(1-\bar z\zeta)^{-1}$, $\psi_z(\zeta)=\zeta k_z(\zeta)$.
Note $f\in L^2(w^{-1})\Rightarrow f\in L^1$ ($\int|f|\le\|f\|_{L^2(w^{-1})}\|w\|_1^{1/2}$). From $b=-z+(1-|z|^2)\sum_{n\ge1}\bar z^{n-1}\zeta^n$ one
computes on monomials: $[P_+,b]\zeta^j=0$ ($j\ge0$) and $[P_+,b]\bar\zeta^j=(1-|z|^2)\bar z^{j-1}k_z$ ($j\ge1$). Hence for trigonometric
polynomials, and by continuity (both sides are continuous from $L^1$ into distributions) for $f\in L^1$:
$[P_+,b]f=(1-|z|^2)\,k_z\int f\psi_z\,dm$. Since $H=i(I-2P_+)$, $[H,b]f=-2i(1-|z|^2)k_z\int f\psi_z\,dm$. As multiplication by
$b$ is an isometry of $L^2(w^{-1})$ and of $L^2(v)$, $\|[H,b]f\|_{L^2(v)}\le2\|H\|\|f\|_{L^2(w^{-1})}$. Now
$\|k_z\|_{L^2(v)}^2=\int\frac{v\,dm}{|1-\bar z\zeta|^2}=\frac{v(z)}{1-|z|^2}$, so
$2\sqrt{(1-|z|^2)v(z)}\,|\int f\psi_z dm|\le2\|H\|\|f\|_{L^2(w^{-1})}$. Take $f=w\bar\psi_z$: $\|f\|^2_{L^2(w^{-1})}=\int w|\psi_z|^2dm=\frac{w(z)}{1-|z|^2}=\int f\psi_zdm$.
This gives $\sqrt{(1-|z|^2)v(z)}\sqrt{w(z)/(1-|z|^2)}\le\|H\|$. $\square$

(Remark: the same argument gives $\sup_z w(z)v(z)\le4\|P_+\|^2$ for the Riesz projection — Sarason's necessity of his condition.
Literature check pending; this is surely classical.)

## 3. Prop. 2 — the one-weight case [proved]

**Proposition 2.** Let $v\in A_2(\mathbb T)$ and $w=1/v$ on $\mathbb T$. Then, with $Q:=\sup_z v(z)w(z)$:
(a) $1\le v(z)w(z)\le Q<\infty$;
(b) $G(|v'|^2w)\le\frac{\pi Q}{2}(2\log Q+3Q)\,v$ and $G(|w'|^2v)\le\frac{\pi Q}{2}(2\log Q+3Q)\,w$  [(8.2), (8.3)];
(c) $G(|\nabla\log w|^2)\le2\pi\log Q$, $G(|\nabla\log v|^2)\le2\pi\log Q$, hence $K=G(|w'v'|)\le\frac{\pi}{2}Q\log Q$;
(d) $M\le C(Q)\,w$, $N\le C(Q)\,v$ with $C(Q)=\frac{\pi Q\log Q}{16}\bigl(2\pi(2\log Q+3Q)+\pi Q\bigr)$  [(8.5), (8.6)];
(e) $\|H_0\|_{L^2(w^{-1})\to L^2(v)}\le C(Q,[v]_{A_2})$  [(8.4)].

*Proof.* (a) $vw\ge1$ by Cauchy–Schwarz: $1=(\int v^{1/2}v^{-1/2}P_z\,dm)^2\le P[v]P[v^{-1}]$. $Q<\infty$: by Hunt–Muckenhoupt–Wheeden
(Trans. AMS 176 (1973)) the conjugate function is bounded on $L^2(v)$ for $v\in A_2$; $H$ differs from it by $f\mapsto-i\hat f(0)$,
bounded on $L^2(v)$ since $|\hat f(0)|\le\|f\|_{L^2(v)}\|v^{-1}\|_1^{1/2}$. Prop. 1 with $w^{-1}=v$ gives $Q\le\|H\|^2_{L^2(v)\to L^2(v)}$.

(b) Let $\Psi=v\log(vw)\ge0$ and $U=2\Psi+3Q\,w^{-1}\ge0$. By (P3) with $\Psi(x,y)=x\log x+x\log y$:
$\Delta\Psi=\frac{|\nabla v|^2}{v}+\frac{2\nabla v\cdot\nabla w}{w}-\frac{v|\nabla w|^2}{w^2}$. Using $\frac{2|\nabla v||\nabla w|}{w}\le\frac12\frac{|\nabla v|^2}{v}+2\frac{v|\nabla w|^2}{w^2}$,
$\frac12\frac{|\nabla v|^2}{v}\le\Delta\Psi+3\frac{v|\nabla w|^2}{w^2}$, and $\frac{v|\nabla w|^2}{w^2}\le Q\frac{|\nabla w|^2}{w^3}=\frac Q2\Delta(w^{-1})$ (as $v\le Q/w$). So
$\Delta U\ge|\nabla v|^2/v$. Also $U\le(2\log Q+3Q)v$ (as $w^{-1}\le v$). By (P2), $\int U_\rho P_zdm-U_\rho(z)\le(2\log Q+3Q)\int v(\rho t)P_z(t)dm(t)=(2\log Q+3Q)v(\rho z)$.
Letting $\rho\to1$: $G(|\nabla v|^2/v)\le2\pi(2\log Q+3Q)v$. Finally $|v'|^2w=\frac14|\nabla v|^2w\le\frac Q4\frac{|\nabla v|^2}{v}$. The
hypothesis $1\le vw\le Q$ is symmetric in $(v,w)$, so the same proof gives the bound for $G(|w'|^2v)$ and $G(|\nabla w|^2/w)\le2\pi(2\log Q+3Q)w$.

(c) $\Delta\log w=-|\nabla\log w|^2$. By (P2) and Jensen ($P[\log h]\le\log P[h]$), $-\int\log w(\rho t)P_z(t)dm\le\log\int w(\rho t)^{-1}P_zdm\le\log\int v(\rho t)P_zdm=\log v(\rho z)$
(using $w^{-1}\le v$), so $\log w(\rho z)-\int\log w(\rho t)P_zdm\le\log(vw)(\rho z)\le\log Q$; $\rho\to1$ gives the claim; same for $v$. Then
$|w'v'|=\frac14|\nabla w||\nabla v|\le\frac{wv}8(|\nabla\log w|^2+|\nabla\log v|^2)\le\frac Q8(\cdots)$.

(d) $\frac{|w'||v'|}{v}=\frac{|\nabla w||\nabla v|}{4v}\le\frac18\bigl(\frac{|\nabla w|^2}{w}+\frac{w|\nabla v|^2}{v^2}\bigr)$; $G(|\nabla w|^2/w)\le2\pi(2\log Q+3Q)w$ by (b);
$\frac{w|\nabla v|^2}{v^2}\le Q\frac{|\nabla v|^2}{v^3}=\frac Q2\Delta(v^{-1})$ and by (P2), $\frac1{2\pi}G(\Delta v^{-1})\le\lim\int v(\rho t)^{-1}P_zdm\le\lim\int w(\rho t)P_zdm=w(z)$.
Hence $M=G(K\frac{|w'||v'|}{v})\le\|K\|_\infty\frac18(2\pi(2\log Q+3Q)+\pi Q)w$. $N$: symmetric.

(e) Let $d\mu=|\frac{w'}{w}||\frac{v'}{v}|(1-|z|)dA\le\frac18(|\nabla\log w|^2+|\nabla\log v|^2)(1-|z|)dA$. *Carleson:* for an arc $J$ with
centre $e^{i\theta_J}$, $S(J)=\{re^{i\theta}:e^{i\theta}\in J,\ 1-|J|/2\pi\le r<1\}$, $z_J=(1-|J|/2\pi)e^{i\theta_J}$, (P4) gives
$G(z_J,\zeta)\ge\frac{1-|\zeta|}{4\pi|J|}$ on $S(J)$; with (c), $\mu(S(J))\le\frac18\cdot4\pi|J|\cdot2\cdot2\pi\log Q=2\pi^2\log Q\,|J|$.
*Embedding:* take the dyadic arcs $I$ and Whitney regions $T_I\subset S(I)$ (tiling $\mathbb D$); $a_I:=\mu(T_I)$ satisfies
$\sum_{I\subset J}a_I\le2\pi^2\log Q|J|$. For $z\in T_I$, $|f(z)|\le P[|f|](z)\le C_0\inf_IMf$ ($M$ = Hardy–Littlewood maximal operator;
standard non-tangential bound). For a Carleson sequence, $\sum_Ia_I\inf_Ih\le C_{\rm carl}\int h$ (layer-cake: $\{I:\inf_Ih>\lambda\}$
consists of arcs inside $\{h>\lambda\}$; sum over maximal ones). Since $\inf_I Mf\cdot\inf_IMg\le\inf_I(Mf\,Mg)$,
$|(H_0f,g)|\le\int|f(z)||g(z)|d\mu\le C_0^2\,2\pi^2\log Q\cdot2\pi\int Mf\,Mg\,dm\le C\|Mf\|_{L^2(v)}\|Mg\|_{L^2(v^{-1})}$, and
Muckenhoupt's theorem ($v,v^{-1}\in A_2$) bounds this by $C(Q,[v]_{A_2})\|f\|_{L^2(v)}\|g\|_{L^2(v^{-1})}$; here $L^2(w^{-1})=L^2(v)$ on $\mathbb T$. $\square$

*Remarks.* (i) Power weights $|\theta|^\alpha$ ($|\alpha|<1$), products of powers, $\log$-factors, oscillating $A_2$ weights are all
covered; no explicit asymptotics are needed. (ii) The only place where one-weight structure enters (b)–(d) is the lower bound
$vw\ge1$ (it makes $\Psi\ge0$ and gives $w^{-1}\le v$). In two-weight situations $vw$ can be tiny, and this is exactly where (8.2)
breaks (Thm. 3).

## 4. Lemma 4 — separated supports [proved]

**Lemma 4.** Let $w,v\ge0$ be integrable, supported in closed arcs $A_w,A_v\subset\mathbb T$ with $\mathrm{dist}(A_w,A_v)=d>0$ (chordal; angular
distance $\alpha$). Then (i) $\|H\|_{L^2(w^{-1})\to L^2(v)}\le(1+\cot\frac\alpha2)\|w\|_1^{1/2}\|v\|_1^{1/2}$; (ii) (8.1) holds; (iii)
$\|H_0\|\le\frac{8\pi}{d^2}\|w\|_1^{1/2}\|v\|_1^{1/2}$, so (8.4) holds.

*Proof.* (i) $f\in L^2(w^{-1})$ vanishes a.e. off $A_w$; for $\theta\in A_v$, $Hf(\theta)=-i\hat f(0)+\frac1{2\pi}\int f(\tau)\cot\frac{\theta-\tau}{2}d\tau$
(no principal value), so $|Hf(\theta)|\le(1+\cot\frac\alpha2)\|f\|_{L^1(m)}\le(1+\cot\frac\alpha2)\|w\|_1^{1/2}\|f\|_{L^2(w^{-1})}$. (ii) Prop. 1.
(iii) By (P1), the density of $H_0$ is $\le\frac{1-|z|}{(1-|z|^2)^2}\le\frac1{1-|z|^2}$, so its kernel satisfies
$h(s,t)\le\int\frac{1-|z|^2}{|s-z|^2|t-z|^2}dA\le\frac4{d^2}\int(P_z(s)+P_z(t))dA(z)=\frac{8\pi}{d^2}$ for $s\in A_w$, $t\in A_v$ (use
$\max(|s-z|,|t-z|)\ge d/2$ and $\int_{\mathbb D}P_z(s)dA(z)=\pi$). Then $|(H_0f,g)|\le\frac{8\pi}{d^2}\|f\|_{L^1}\|g\|_{L^1}$ and Cauchy–Schwarz. $\square$

## 5. Theorem 3 — (8.2), (8.3), (8.5), (8.6) are not necessary [proved]

Work in $\mathbb H$ and transfer by (P5). Put $V=\chi_{[2,3]}$ and, for $n\ge1$,
$x_n=2^{-n}$, $a_n=n^{-2}$, $\delta_n=4^{-n}e^{-n^3}$, $J_n=[x_n-\delta_n,x_n+\delta_n]$, $W=\sum_{n\ge1}\frac{a_n}{2\delta_n}\chi_{J_n}$.
The $J_n$ are disjoint subsets of $(0,1)$, $\|W\|_{L^1}=\sum a_n=\pi^2/6$. Let $w=W\circ\Phi^{-1}$, $v=V\circ\Phi^{-1}$ on $\mathbb T$.

**Theorem 3.** $H:L^2(w^{-1})\to L^2(v)$ is bounded and (8.1), (8.4) hold, but
$\sup_{\mathbb D}\frac{G(|v'|^2w)}{v}=\sup\frac{G(|w'|^2v)}{w}=\sup\frac{M}{w}=\sup\frac{N}{v}=\infty$.

*Proof.* $w,v$ are integrable on $\mathbb T$ ($dm=\frac{dt}{\pi(1+t^2)}$) and supported in the disjoint closed arcs $\Phi([0,1])$, $\Phi([2,3])$:
Lemma 4 gives boundedness, (8.1), (8.4). By (P5) it suffices to show that the four ratios are unbounded on $\mathbb H$ for $(W,V)$.

*Facts about $V$.* $V=\mathrm{Im}\frac1\pi\log\frac{\zeta-3}{\zeta-2}$, so $|\nabla V|=\frac1{\pi|\zeta-2||\zeta-3|}\ge\frac1{12\pi}$ on $\{|\zeta|\le1\}$, i.e.
$|V'|\ge\frac1{24\pi}$ there. For $|\xi|\le1$, $0<\eta\le1$: $\frac{\eta}{17\pi}\le V(\xi+i\eta)\le\frac\eta\pi\int_2^3\frac{dt}{(t-1)^2}=\frac{\eta}{2\pi}$.

*Facts about one smeared atom.* $P[\frac1{2\delta}\chi_{[x-\delta,x+\delta]}]=\mathrm{Im}F$, $F'(\zeta)=\frac1{\pi((\zeta-x)^2-\delta^2)}$. With $r=|\zeta-x|\ge2\delta$:
gradient $\in[\frac{4}{5\pi r^2},\frac{4}{3\pi r^2}]$; value $\ge\frac{4\eta}{9\pi r^2}$ and $\le\frac{16\eta}{9\pi r^2}$ if $r\ge4\delta$.

*Separation.* If $|\zeta-x_n|\le2^{-n-3}$ and $m\ne n$ then $\mathrm{dist}(\zeta,J_m)\ge2^{-n-2}$ (for $m>n$: $|x_m-x_n|\ge2^{-n-1}$,
$\delta_m\le4^{-n-1}$; for $m<n$: $\mathrm{dist}(x_n,J_m)\ge2^{-m-1}-4^{-m}e^{-m^3}\ge2^{-m-2}\ge2^{-n-1}$). So the atoms $m\ne n$
contribute at most $\frac{\pi}{6}4^{n+2}$ to $|\nabla W|$ and at most $\frac\pi64^{n+2}\eta$ to $W$. Let
$\rho_n=\frac{\sqrt{12/5}}{\pi n}2^{-n-2}$ ($\le2^{-n-3}$, and $\rho_n\gg\delta_n$). For $r=|\zeta-x_n|\in[2\delta_n,\rho_n]$:
$|\nabla W|\ge\frac{2a_n}{5\pi r^2}$; for $r\in[4\delta_n,\rho_n]$: $W\le\frac{3a_n\eta}{\pi r^2}$; and $W(x_n+iy)\le\frac{2a_n}{\pi y}$ for $\delta_n\le y\le\rho_n$
(the bound $\frac\pi64^{n+2}s\le\frac{a_n}{\pi s}$ holds for $s\le\rho_n$).

(8.2). At $\zeta=x_n+iy$, $y=\delta_n$: integrate over $D=\{2y\le r\le\frac12\}$ ($r=|\zeta'-x_n|$), where $|V'|^2\ge c_v=\frac1{576\pi^2}$,
$W\ge\frac{4a_n\eta'}{9\pi r^2}$ (positivity: drop the other atoms) and (G2). Then
$G(|V'|^2W)(\zeta)\ge c_v\frac{8y}{81}\frac{4a_n}{9\pi}\int_D\frac{\eta'^2}{r^4}dA'=\frac{16c_va_ny}{729}\log\frac1{4y}$, while $V(\zeta)\le\frac{y}{2\pi}$. Ratio
$\ge\frac{32\pi c_v}{729}a_n\log\frac1{4\delta_n}\ge c\,a_nn^3=c\,n\to\infty$.

(8.3). At $\zeta=x_n+i\rho_n$: integrate over $D_n=\{2\delta_n\le r\le\rho_n/2\}$ with (G1), $|W'|^2\ge\frac{a_n^2}{25\pi^2r^4}$, $V\ge\frac{\eta'}{17\pi}$:
$G(|W'|^2V)(\zeta)\ge\frac{8}{81\rho_n}\frac{a_n^2}{25\pi^2}\frac1{17\pi}\frac\pi2\log\frac{\rho_n}{4\delta_n}$, and $W(\zeta)\le\frac{2a_n}{\pi\rho_n}$. Ratio
$\ge\frac{2a_n}{81\cdot25\cdot17\,\pi}\log\frac{\rho_n}{4\delta_n}\gtrsim n\to\infty$.

$K$ near the atoms. For $\zeta'$ with $r'=|\zeta'-x_n|\in[4\delta_n,\rho_n/4]$ integrate over $\{2r'\le|\zeta''-x_n|\le4r'\}$: there
$|W'|\ge\frac{a_n}{5\pi r''^2}$, $|V'|\ge\frac1{24\pi}$, $|\zeta'-\zeta''|\in[r',5r']$, $X\le16$, so $G(\zeta',\zeta'')\ge\frac{2\eta'\eta''}{425r'^2}$, giving
$K(\zeta')\ge c_Ka_n\frac{\eta'}{r'}$, $c_K=\frac{8}{51000\pi^2}$.

(8.5). On $\{4\delta_n\le r'\le\rho_n/4\}$: $K\frac{|W'||V'|}{V}\ge c_Ka_n\frac{\eta'}{r'}\cdot\frac{a_n}{5\pi r'^2}\cdot\frac1{24\pi}\cdot\frac{2\pi}{\eta'}=\frac{c_Ka_n^2}{60\pi r'^3}$.
At $\zeta=x_n+iy$, $y=\rho_n/4$, with (G1) over $\{4\delta_n\le r'\le y/2\}$: $M(\zeta)\ge\frac{8}{81y}\frac{c_Ka_n^2}{60\pi}2\log\frac{y}{8\delta_n}$; with
$W(\zeta)\le\frac{2a_n}{\pi y}$ the ratio is $\ge\frac{8c_K}{81\cdot60}a_n\log\frac{\rho_n}{32\delta_n}\to\infty$.

(8.6). On the same annulus $\frac{|W'|}{W}\ge\frac{1}{15\eta'}$, so $K\frac{|W'||V'|}{W}\ge\frac{c_Ka_n}{360\pi r'}$. At $\zeta=x_n+iy$, $y=4\delta_n$, with (G2)
over $\{2y\le r'\le\rho_n/4\}$: $N(\zeta)\ge\frac{8y}{81}\frac{c_Ka_n}{360\pi}2\log\frac{\rho_n}{8y}$, and $V(\zeta)\le\frac y{2\pi}$; ratio
$\ge\frac{32c_K}{81\cdot360}a_n\log\frac{\rho_n}{32\delta_n}\to\infty$. $\square$

**Corollary 3' (quantitative) [proved].** For $W_\delta=\frac1{2\delta}\chi_{[-\delta,\delta]}$, $V=\chi_{[2,3]}$ (transferred to $\mathbb T$):
$\|H\|\le C$ uniformly in $\delta\in(0,\frac14)$ (Lemma 4; $\|w\|_{L^1(m)}\le\frac1\pi$), while the best constants in (8.2), (8.3), (8.5), (8.6)
are $\ge c\log\frac1\delta$ (same computation with a single atom, $a=1$; with no other atoms the radius $\rho_n$ is replaced by any fixed
$\rho\le\frac18$). Point-mass limit: for the measure $w=\delta_{\Phi(0)}$ the integrands of $G(|w'|^2v)$ and of $M$ behave like
$\frac{\sin^2\theta}{r}$, $\frac{\sin\theta}{r}$ in polar coordinates at the atom, so $G(|w'|^2v)\equiv+\infty$ and $M\equiv+\infty$; and $G(|v'|^2w)/v\simeq\log\frac1y$
along $\Phi(iy)$.

*Remarks.* (1) For bounded weights (8.2), (8.3) always hold: $G(|v'|^2)=\frac\pi4(P[v^2]-v^2)$ (Green's formula, $\Delta v^2=2|\nabla v|^2$), so
$G(|v'|^2w)\le\frac\pi4\|w\|_\infty\|v\|_\infty v$. Thus only the quantitative question (constant vs. $\|H\|$) is meaningful for bounded
weights, and Cor. 3' answers it negatively. (2) Heuristic meaning: where $v\simeq c\,\mathrm{Im}z$ (near $\mathrm{supp}\,w$, away from
$\mathrm{supp}\,v$), $G(|v'|^2w)/v$ is comparable to the logarithmic potential $\int\log\frac1{|x-t|}w(t)dt$ — finiteness of which is
not implied by boundedness of $H$. (3) Adding a *constant* $\epsilon>0$ to both weights of Thm. 3 does not work: heuristically
$G(|v'|^2w)/(v+\epsilon)\lesssim\frac{y}{y+\epsilon}\sum_na_n\log\frac1{\max(y,\delta_n)}$ stays bounded. The perturbation must vanish at the atoms:

### 5.1 Theorem 3+ (a.e. positive weights) [proved]
Let $D=\{0\}\cup\{x_n\}_{n\ge1}$, $d(t)=\mathrm{dist}(t,D)$, $\kappa=\frac1{200}$, $U(t)=\kappa e^{-1/d(t)}$ ($t\in\mathbb R$), and $\tilde W=W+U$, $\tilde V=V+U$,
$\tilde w=\tilde W\circ\Phi^{-1}$, $\tilde v=\tilde V\circ\Phi^{-1}$. Then $\tilde w,\tilde v\in L^1(\mathbb T)$ are positive off the countable closed set $\Phi(D)$,
$H:L^2(\tilde w^{-1})\to L^2(\tilde v)$ is bounded (hence (8.1) holds), and (8.2), (8.3), (8.5), (8.6) all fail.

*Key bounds.* Since $s\mapsto e^{-1/s}$ increases and $d(t)\le|t-x_n|$: $\int_{\mathbb R}\frac{U(t)}{(t-x_n)^2}dt\le\kappa\int\frac{e^{-1/|s|}}{s^2}ds=2\kappa$. In the cone
$\Gamma_n=\{\zeta:\eta\ge|\xi-x_n|\}$ one has $|t-x_n|\le|t-\xi|+\eta\le2|\zeta-t|$, hence (U1) $P[U](\zeta)\le\frac{8\kappa}\pi\eta$ and (U2)
$|\nabla P[U](\zeta)|\le\frac1\pi\int\frac{U(t)dt}{|\zeta-t|^2}\le\frac{8\kappa}\pi=\frac1{25\pi}$ on $\Gamma_n$.

*Boundedness.* Let $f\in L^2(\tilde w^{-1})$ ($\subset L^1$), $A=\Phi(\bigcup_nJ_n)$, $f_A=f\chi_A$, $f_B=f-f_A$. (i) Off $A$, $\tilde w=U\circ\Phi^{-1}\le1$, so
$\int|Hf_B|^2\tilde v\,dm\le2\|Hf_B\|_2^2\le2\|f_B\|_2^2\le2\|f\|^2_{L^2(\tilde w^{-1})}$. (ii) $\int|Hf_A|^2v\,dm\le C\|f_A\|_1^2\le C\|\tilde w\|_1\|f\|^2$ (Lemma 4 argument). (iii)
For $\int|Hf_A|^2u\,dm$ ($u=U\circ\Phi^{-1}$) transfer to $\mathbb R$ (§6.4): $Hf_A\circ\Phi=\frac1\pi\mathcal HF_A+c$, $|c|\le\|F_A\|_{L^1}$, so it suffices to bound
$\int|\mathcal HF_A|^2U\,dt$ by $C\int|F_A|^2\tilde W^{-1}dt$. Write $F_A=\sum_nF_n$, $F_n=F\chi_{J_n}$, $N_n=\{|t-x_n|<2\delta_n\}$ (disjoint). Off $N_n$,
$|\mathcal HF_n(t)|\le\frac{2\|F_n\|_1}{|t-x_n|}$, so $|\mathcal HF_A|^2\le2\bigl(\sum_n\chi_{N_n}|\mathcal HF_n|\bigr)^2+2\bigl(\sum_n\frac{2\|F_n\|_1}{|t-x_n|}\bigr)^2$. First part: $U\le\kappa e^{-1/(2\delta_n)}$
on $N_n$ and $\|\mathcal HF_n\|_2^2\le\pi^2\|F_n\|_2^2\le\pi^2(\frac{a_n}{2\delta_n}+1)\int_{J_n}|F|^2\tilde W^{-1}$, and $e^{-1/(2\delta_n)}(\frac{a_n}{2\delta_n}+1)\le1$. Second part:
Cauchy–Schwarz with $\|F_n\|_1^2\le(a_n+2\delta_n\kappa)\int_{J_n}|F|^2\tilde W^{-1}\le2a_n\int_{J_n}|F|^2\tilde W^{-1}$ gives
$\bigl(\sum_n\frac{\|F_n\|_1}{|t-x_n|}\bigr)^2\le2\bigl(\int|F_A|^2\tilde W^{-1}\bigr)\sum_n\frac{a_n}{(t-x_n)^2}$, and $\int U\sum_n\frac{a_n}{(t-x_n)^2}dt\le2\kappa\sum a_n$. $\square$

*Lower bounds.* Repeat §5 with all area integrals restricted to $\Gamma_n$ (angular factors become $\int_{\pi/4}^{3\pi/4}\sin^2=\frac\pi4+\frac12$ and
$\int_{\pi/4}^{3\pi/4}\sin=\sqrt2$ instead of $\frac\pi2$ and $2$), using: numerators only increase when $W\to\tilde W$, $V\to\tilde V$ except through the
gradients, and on $\Gamma_n\cap\{|\zeta|\le1\}$: $|\nabla\tilde V|\ge\frac1{12\pi}-\frac1{25\pi}\ge\frac1{24\pi}$; $|\nabla\tilde W|\ge\frac{2a_n}{5\pi r^2}-\frac1{25\pi}\ge\frac{a_n}{5\pi r^2}$ for
$2\delta_n\le r\le\rho_n$ (as $\frac{a_n}{\rho_n^2}\ge4^{n}$); denominators: $\tilde V\le(\frac1{2\pi}+\frac{8\kappa}\pi)\eta\le\frac{\eta}{\pi}$ on $\Gamma_n$ (for $|\xi|\le1$, $\eta\le1$),
$\tilde W(x_n+iy)\le\frac{2a_n}{\pi y}+\frac{8\kappa}{\pi}y\le\frac{3a_n}{\pi y}$ ($y\le\rho_n$), and $\tilde W\le\frac{3a_n\eta}{\pi r^2}+\frac{8\kappa}\pi\eta\le\frac{4a_n\eta}{\pi r^2}$ on $\Gamma_n$, $4\delta_n\le r\le\rho_n$,
so $\frac{|\tilde W'|}{\tilde W}\ge\frac1{40\eta}$ there; $\tilde K(\zeta')\ge c\,a_n\frac{\eta'}{r'}$ for $4\delta_n\le r'\le\rho_n/4$ (integrate over the cone part of
$\{2r'\le r''\le4r'\}$). All test points $x_n+iy$ lie in $\Gamma_n$. Each of the four ratios is then $\ge c\,a_n\log\frac{\rho_n}{32\delta_n}\gtrsim n$ with a
new absolute $c>0$. $\square$

## 6. (8.4) is not necessary: the Lacey–Sawyer–Uriarte-Tuero Cantor pair [conditional on a published theorem]

### 6.1 The pair and what is used from the source
Source (checked in the TeX, arXiv:1001.4043): M. Lacey, E. Sawyer, I. Uriarte-Tuero, *A two weight inequality for the Hilbert
transform assuming an energy hypothesis*, J. Funct. Anal. 263 (2012) 305–363, §"A Counterexample to the Pivotal Conditions",
Theorem `t.example`. Notation there: $\mathcal H\mu(x)=\mathrm{p.v.}\int\frac{d\mu(y)}{x-y}$ (no $\frac1\pi$); the inequality (e.H<) is
$\|\mathcal H(\sigma f)\|_{L^2(\omega)}\lesssim\|f\|_{L^2(\sigma)}$, understood (their Definition `def inequality`) for compactly supported
$f\in L^2(\sigma)$ with smooth truncations $T_\varepsilon$, uniformly in $\varepsilon$. So $\sigma$ plays the role of our $w$ and $\omega$ of our $v$.

* $E$ = middle-third Cantor set, $I^k_j$ ($1\le j\le2^k$) the closed generation-$k$ intervals, $|I^k_j|=3^{-k}$, $K_k=\bigcup_jI^k_j$;
  $\omega$ = Cantor measure, $\omega(I^k_j)=2^{-k}$; $G^k_j$ = open middle third of $I^k_j$, $|G^k_j|=3^{-k-1}$.
* $z^k_j$ = the unique zero of $\mathcal H\omega$ in $G^k_j$; $\sigma=\sum_{k\ge0}\sum_js_k\delta_{z^k_j}$, $s_k=(2/9)^k$. Write $Z_k=\{z^k_j\}_j$,
  $Z_{<N}=\bigcup_{k<N}Z_k$, $k(z)$ for the level, $s_z=s_{k(z)}$, $G_z$ for the gap containing $z$.
* **Cited (LSUT, Thm `t.example`):** $(\omega,\sigma)$ satisfies (e.H<). **What we use:** for every finitely supported $f$ on $\bigcup_kZ_k$,
  $$\textstyle\int\bigl|\sum_zf(z)s_z\frac{1}{x-z}\bigr|^2d\omega(x)\le\mathfrak N^2\sum_z|f(z)|^2s_z.\qquad(\mathrm{LSUT})$$
  (For such $f$ and $\varepsilon<\min_z\mathrm{dist}(z,E)$, $T_\varepsilon(f)=-\sum_zf(z)s_z(x-z)^{-1}$ on $E=\mathrm{supp}\,\omega$.) LSUT derive
  `t.example` from their main theorem (energy hypothesis) after checking $A_2$, the two testing conditions and the energy
  condition; alternatively (LSUT) would follow from the later characterisation (Lacey–Sawyer–Shen–Uriarte-Tuero + Lacey, Duke 2014)
  once $A_2$ and testing are verified. *Audit points:* (1) LSUT verify the testing conditions on the Cantor intervals $I^\ell_r$ and
  state that the general case "follows easily" (TeX lines 4186–4188, 4265–4267). (2) Their main theorem uses the weak boundedness
  property (e.W), which their Proposition `wbc` derives from $A_2$ + testing, but the proof there is given "assuming that $\omega$ and
  $\sigma$ have no point masses, as the general case is hard" (TeX line 776) — and the example's $\sigma$ is atomic. The route through
  the 2014 characterisation avoids (e.W): it needs only the full Poisson $A_2$ condition $\sup_IP(I,\omega)P(I,\sigma)<\infty$ (which is
  LSUT's (A2)), both testing conditions, and no common point masses (true here: $\omega$ has no atoms). So (LSUT) rests on LSUT's
  verification of $A_2$ and of the two testing conditions for this pair.

**(F1) Zeros stay away from the gap ends [proved].** Let $\theta_0=3u_0$ where $u_0\in(0,\frac16)$ solves $h(-u_0)=3$ for
$h(u)=\mathcal H\omega(\frac12+u)$, $|u|<\frac16$. Then $|z^k_j-\dot z^k_j|\le\theta_0|G^k_j|$ ($\dot z$ = centre) and, with $c_0:=\frac12-\theta_0>0$,
$\mathrm{dist}(z,\partial G_z)\ge c_0|G_z|$.
*Proof.* $h$ is odd ($\omega$ is symmetric about $\frac12$), strictly decreasing ($h'=-\int(\frac12+u-t)^{-2}d\omega<0$), and $h(u)\to\pm\infty$ as
$u\to\mp\frac16$ (as $\omega([\frac13-\delta,\frac13])\simeq\delta^{\log2/\log3}$). Let $a$ be the left end of $I^k_j$. Self-similarity
($\omega|_{I^k_j}$ is the image of $2^{-k}\omega$ under $x\mapsto a+3^{-k}x$) gives $\mathcal H(\omega\chi_{I^k_j})(a+3^{-k}s)=(3/2)^k\mathcal H\omega(s)$.
For $x\in G^k_j$: organise $E\setminus I^k_j$ by ancestors — for $m<k$ the part in $I^m_{(m)}\setminus I^{m+1}_{(m+1)}$ has mass $2^{-m-1}$ and lies at
distance $\ge|G^m|=3^{-m-1}$ — so $|\mathcal H(\omega\chi_{(I^k_j)^c})(x)|\le\sum_{m<k}2^{-m-1}3^{m+1}\le3(3/2)^k$. At the zero, $(3/2)^k|h(s-\frac12)|\le3(3/2)^k$,
so $|s-\frac12|\le u_0$, i.e. $|z-\dot z|\le u_03^{-k}=3u_0|G^k_j|$. $\square$

**(F2) Separation [proved].** For atoms $z\ne z'$: $|z-z'|\ge c_0\max(|G_z|,|G_{z'}|)$. For $N>k(z)$: $\mathrm{dist}(z,K_N)\ge c_0|G_z|\ge c_03^{-N}$.
(If $z'\in I^{k}_j\supset G_z$ then $z'$ lies in a child of $I^k_j$, at distance $\ge\mathrm{dist}(z,\partial G_z)$; otherwise $|z-z'|\ge|G_z|$. The
nearest points of $K_N$ to $z$ are the ends of $G_z$.)

**(F3) Three sums [proved].** With $P(\mu,I):=\int\frac{|I|}{(|I|+\mathrm{dist}(t,I))^2}d\mu(t)$ and $\sigma(I^{m})=\frac95(2/9)^{m}$:
 (a) $P(\sigma_N,I^N_i)\le C_1(2/3)^N$, $C_1=\frac{63}{5c_0^2}$, where $\sigma_N=\sum_{z\in Z_{<N}}s_z\delta_z$;
 (b) for $z\in Z_k$, $k<N$: $\sum_i\omega(I^N_i)\frac{|I^N_i|}{(|I^N_i|+\mathrm{dist}(z,I^N_i))^2}\le C_23^{-N}(9/2)^k$, $C_2=\frac9{c_0^2}+\frac97$;
 (c) for $z\in Z_k$: $\sum_{z'\ne z}s_{z'}|z-z'|^{-2}\le C_32^k$, $C_3=\frac{99}{5c_0^2}$.
*Proof.* (a) $z\in Z_{<N}$ is not in $I=I^N_i$. Let $m\le N-1$ be maximal with $z\in I^m_{(m)}$ (the ancestor of $I$). Either $z$ is the atom of
$G^m_{(m)}$ (distance to $I$ $\ge c_03^{-m-1}$ by (F1)) or $z$ lies in the sibling of $I^{m+1}_{(m+1)}$ (distance $\ge3^{-m-1}$, total mass
$\le\frac25(2/9)^m$). So $P(\sigma_N,I)\le\sum_{m<N}\frac75(2/9)^m\,3^{-N}\,\frac{9^{m+1}}{c_0^2}\le\frac{63}{5c_0^2}(2/3)^N$.
(b) The $2^{N-k}$ intervals inside $I^k_j\supset G_z$ are at distance $\ge c_03^{-k-1}$: total $\le\frac{9}{c_0^2}3^{-N}(9/2)^k$. Those in the sibling of
$I^{m+1}_{(m+1)}$, $m<k$ ($2^{N-m-1}$ intervals at distance $\ge3^{-m-1}$) give $\le\frac92 3^{-N}(9/2)^m$; summing over $m<k$ gives $\le\frac973^{-N}(9/2)^k$.
(c) Atoms in the two children of $I^k_j$: mass $\le\frac45(2/9)^k$, distance $\ge c_03^{-k-1}$: $\le\frac{36}{5c_0^2}2^k$. For $m<k$, atoms in
$I^m_{(m)}\setminus I^{m+1}_{(m+1)}$: mass $\le\frac75(2/9)^m$, distance $\ge c_03^{-m-1}$: $\le\frac{63}{5c_0^2}2^m$; sum $\le\frac{63}{5c_0^2}2^k$. $\square$

### 6.2 Theorem 5 (measures) [conditional on (LSUT)]
**Theorem 5.** For the measure pair $(w,v)=(\sigma,\omega)$ (transported to $\mathbb T$ by (P5)): $H(\cdot\,w):L^2(w)\to L^2(v)$ is bounded,
(i) $G(|v'|^2w)=+\infty$ at $\Phi(\frac12+i)$, so (8.2) fails; (ii) $\|H_0\|=\infty$, so (8.4) fails.
*Proof.* Boundedness: (LSUT) and the transfer of §6.4. (i) Let $D^k_j=\{|\xi-z^k_j|<\frac{c_0}2|G^k_j|,\,0<\eta<\frac{c_0}4|G^k_j|\}$. There
$\mathrm{dist}(\xi,E)\ge\frac{c_0}{2}|G|\ge2\eta$, so (as in (C2) below) $\partial_\eta v\ge\frac{12}{25\pi}(9/2)^k$, $|v'|^2\ge\frac14(\frac{12}{25\pi})^2(81/4)^k$;
$w\ge\frac{s_k\eta}{\pi|\zeta-z|^2}$; $G_{\mathbb H}(\frac12+i,\zeta)\ge\eta$ (by (P4): $X\in[\frac{16}5\eta,\frac12]$). The half disc of radius $\frac{c_0}{4}|G|$ about $z$
lies in $D^k_j$ and $\int_{\text{half disc}}\frac{\eta^2}{|\zeta-z|^2}dA=\frac\pi4(\frac{c_0}4|G|)^2$. Each $D^k_j$ contributes
$\ge c\,(81/4)^k(2/9)^k9^{-k}=c\,2^{-k}$ ($c>0$ absolute); the $D^k_j$ are disjoint; $2^k$ of them per level; the sum diverges, while
$v(\frac12+i)<\infty$. (ii) This is the case "$\epsilon=0$, $N=\infty$" of Step C below: with $\phi=(3/2)^{k}$ on $Z_k$, $k<N$, and $g=v$,
$(H_0(\phi w),v)\ge c\,N$ while $\|\phi\|_{L^2(w)}=\sqrt N$, $\|v\|_{L^2(v^{-1})}=1$ (constants as in Step C; atoms need no smearing). $\square$

### 6.3 Theorem 6 (absolutely continuous weights) [conditional on (LSUT)]
**Theorem 6.** There are $w,v\in L^1(\mathbb T)$, $w,v\ge0$, supported in a closed arc, such that $H:L^2(w^{-1})\to L^2(v)$ is bounded and
$\|H_0\|_{L^2(w^{-1})\to L^2(v)}=\infty$. Hence (8.4) is not necessary.

Throughout, $\mathcal H$ is unnormalised and on $\mathbb R$; the passage to $\mathbb T$ is in §6.4.

**Step A (truncation).** Let $\omega_N:=(3/2)^N\chi_{K_N}dx$ (so $\omega_N(I^N_i)=\omega(I^N_i)=2^{-N}$). Claim: for $f$ on $Z_{<N}$,
$\int|\mathcal H(f\sigma_N)|^2d\omega_N\le B_1^2\|f\|^2_{L^2(\sigma_N)}$, $B_1^2=2\bigl(2\mathfrak N^2+2(1+c_0^{-1})^4C_1C_2\bigr)$.
*Proof.* Take $f$ real (complex $f$: split, which costs the outer factor 2). $F=\mathcal H(f\sigma_N)$ is smooth near $K_N$ by (F2). Fix
$I=I^N_i$. For $x\in I$, $y\in I\cap E$: $F(x)^2\le2F(y)^2+2\,\mathrm{osc}_I(F)^2$; averaging in $y$ against $\omega|_I/\omega(I)$ and integrating in
$x$ against $\omega_N|_I$: $\int_IF^2d\omega_N\le2\int_IF^2d\omega+2\,\omega(I)\,\mathrm{osc}_I(F)^2$. For $x\in I$ and $z\in Z_{<N}$, (F2) gives
$|x-z|\ge\mathrm{dist}(z,I)\ge c_0|I|$, hence $|x-z|\ge(1+c_0^{-1})^{-1}(|I|+\mathrm{dist}(z,I))$ and
$\mathrm{osc}_I(F)\le|I|\sup_I|F'|\le|I|\sum_z|f(z)|s_z|x-z|^{-2}\le(1+c_0^{-1})^2P(|f|\sigma_N,I)$. By Cauchy–Schwarz
$P(|f|\sigma_N,I)^2\le P(\sigma_N,I)P(f^2\sigma_N,I)$, so by (F3a,b)
$\sum_i\omega(I^N_i)P(|f|\sigma_N,I^N_i)^2\le C_1(2/3)^N\sum_zf(z)^2s_z\,C_23^{-N}(9/2)^{k(z)}=C_1C_2\sum_zf(z)^2s_z(2/9)^{N-k(z)}\le C_1C_2\|f\|^2$.
Finally $\int F^2d\omega\le\mathfrak N^2\|f\|^2$ by (LSUT). $\square$

**Step B (smearing).** Fix $\epsilon\in(0,\epsilon_*]$ ($\epsilon_*$ below, $\epsilon_*\le c_0/2$), $\epsilon_N=\epsilon3^{-N}$, $J_z=[z-\epsilon_N,z+\epsilon_N]$ and
$W_N:=\sum_{z\in Z_{<N}}\frac{s_z}{2\epsilon_N}\chi_{J_z}$, $V_N:=(3/2)^N\chi_{K_N}$. Claim: $\int|\mathcal H(gW_N)|^2V_N\le B_2^2\int g^2W_N$ for all
$g\in L^2(W_N)$, $B_2=B_1+2\sqrt2\,\epsilon(1+c_0^{-1})^2\sqrt{C_1C_2}$.
*Proof.* Real $g$ (then split). Let $\bar g(z)$, $|g|^-(z)$ be the averages of $g$, $|g|$ over $J_z$. For $x\in K_N$,
$\mathcal H(gW_N)(x)=\mathcal H(\bar g\sigma_N)(x)+R(x)$ with $R(x)=\sum_z\frac{s_z}{2\epsilon_N}\int_{J_z}g(t)\bigl[\frac1{x-t}-\frac1{x-z}\bigr]dt$. As
$|x-z|\ge c_03^{-N}\ge2\epsilon_N$, $|\frac1{x-t}-\frac1{x-z}|\le\frac{2\epsilon_N}{|x-z|^2}$, so for $x\in I^N_i$: $|R(x)|\le2\epsilon(1+c_0^{-1})^2P(|g|^-\sigma_N,I^N_i)$ and,
as in Step A, $\|R\|^2_{L^2(\omega_N)}\le4\epsilon^2(1+c_0^{-1})^4C_1C_2\sum_zs_z(|g|^-(z))^2$. Jensen: $\sum_zs_z\bar g(z)^2\le\sum_zs_z(|g|^-(z))^2\le\|g\|^2_{L^2(W_N)}$.
Apply Step A to $\bar g$. $\square$

**Step C (lower bound for $H_0$; $\mathbb H$ version).** Let $W_N(\zeta)$, $V_N(\zeta)$ be the Poisson extensions to $\mathbb H$. Put
$\rho:=\min\bigl(\frac{c_0}{4},\sqrt{27/(80C_3)}\bigr)$, $\epsilon_*:=\min(\frac{c_0}2,\frac\rho{24})$ and, for $z\in Z_{<N}$,
$S_z:=\{\zeta:\ 4\epsilon_N\le|\zeta-z|\le\rho|G_z|,\ \eta\ge|\xi-z|\}$ (a truncated cone above $z$). The $S_z$ are pairwise disjoint by (F2).
For $\zeta\in S_z$, $k=k(z)$, $r=|\zeta-z|$:
 (C1) $|\nabla W_N(\zeta)|\ge\frac{s_z}{2\pi r^2}$ and $W_N(\zeta)\le\frac{3s_z\eta}{\pi r^2}$, hence $\frac{|W_N'|}{W_N}\ge\frac1{12\eta}$;
 (C2) $|V_N'(\zeta)|\ge\frac12\partial_\eta V_N(\zeta)\ge\frac{6}{25\pi}(9/2)^k$;
 (C3) if $\phi\ge\phi_z\ge0$ on $J_z$ then $P[\phi W_N](\zeta)\ge\phi_z\frac{4s_z\eta}{9\pi r^2}$.
*Proof.* Single smeared atom of mass $s$ and half-width $\delta$ at $z$ (§5): for $r\ge4\delta$, gradient $\in[\frac{4s}{5\pi r^2},\frac{4s}{3\pi r^2}]$, value
$\in[\frac{4s\eta}{9\pi r^2},\frac{16s\eta}{9\pi r^2}]$. This gives (C3) by positivity. For $z'\ne z$, $\mathrm{dist}(\zeta,J_{z'})\ge|z-z'|-\rho|G_z|-\epsilon_N\ge\frac12|z-z'|$
(by (F2), as $\rho+\frac{\rho}{24}<\frac{c_0}{2}$), so by (F3c) the other atoms contribute at most $\frac4\pi C_32^k$ to $|\nabla W_N|$ and $\frac4\pi C_32^k\eta$ to
$W_N$. Since $r\le\rho3^{-k-1}$, $\frac{s_z}{r^2}\ge\frac{9\cdot2^k}{\rho^2}\ge\frac{80C_3}{3}2^k$, so $\frac4\pi C_32^k\le\frac{3}{20}\frac{s_z}{\pi r^2}$ and
$|\nabla W_N|\ge(\frac45-\frac3{20})\frac{s_z}{\pi r^2}\ge\frac{s_z}{2\pi r^2}$, $W_N\le(\frac{16}9+\frac3{20})\frac{s_z\eta}{\pi r^2}\le\frac{3s_z\eta}{\pi r^2}$; and $|W'|=\frac12|\nabla W|$. (C2):
$|\xi-z|\le\eta\le\rho|G_z|$ gives $\xi\in G_z$ and $\mathrm{dist}(\xi,K_N)\ge(c_0-\rho)|G_z|\ge2\eta$; for $|\xi-t|\ge2\eta$,
$\partial_\eta\frac{\eta}{(\xi-t)^2+\eta^2}=\frac{(\xi-t)^2-\eta^2}{((\xi-t)^2+\eta^2)^2}\ge\frac{12}{25(\xi-t)^2}$, so
$\partial_\eta V_N\ge\frac{12}{25\pi}\int_{I^k_j}\frac{V_N(t)dt}{(\xi-t)^2}\ge\frac{12}{25\pi}\frac{\omega_N(I^k_j)}{|I^k_j|^2}=\frac{12}{25\pi}(9/2)^k$ ($I^k_j\supset G_z$). $\square$

Consequently, with $\mathcal B_N(\phi):=\int_{\mathbb H}P[\phi W_N]\,|V_N'|\,\frac{|W_N'|}{W_N}\,\eta\,dA$ and $\int_{S_z}\frac{\eta}{r^2}dA=\sqrt2(\rho|G_z|-4\epsilon_N)\ge\frac{\rho}{\sqrt2}|G_z|$:
$$\mathcal B_N(\phi)\ge\sum_{z\in Z_{<N}}\phi_z\frac{4s_z}{9\pi}\cdot\frac1{12}\cdot\frac{6}{25\pi}\Bigl(\frac92\Bigr)^{k(z)}\frac{\rho}{\sqrt2}3^{-k(z)-1}=c_*\sum_z\phi_zs_z\Bigl(\frac32\Bigr)^{k(z)},\quad c_*=\frac{\sqrt2\rho}{675\pi^2}.$$
With $\phi=(3/2)^{k}$ on $J_z$, $z\in Z_k$: $\mathcal B_N(\phi)\ge c_*\sum_{k<N}2^k(\frac29)^k(\frac94)^k=c_*N$, while $\|\phi\|^2_{L^2(W_N)}=\sum_{k<N}2^k(\frac29)^k(\frac94)^k=N$ and
$\|1\|^2_{L^2(V_N)}=1$. So the $\mathbb H$-form of $H_0$ (density $\frac{|W'||V'|}{WV}\eta$, tested on $f=\phi W_N$, $g=V_N$) has norm $\ge c_*\sqrt N$.

**Step D (gluing).** Let $T_N(x)=2^{-N}+8^{-N}x$, $L_N=T_N([0,1])$ ($N\ge1$); $\mathrm{dist}(L_N,L_M)\ge2^{-\min(N,M)-2}$. Put
$W:=\sum_{N\ge1}W_N\circ T_N^{-1}$, $V:=\sum_{N\ge1}V_N\circ T_N^{-1}$ (densities on $[0,1]$; $\|W_N\circ T_N^{-1}\|_1\le\frac958^{-N}$, $\|V_N\circ T_N^{-1}\|_1=8^{-N}$).
*Boundedness.* Dilation invariance gives $\int|\mathcal H(g\,W_N\circ T_N^{-1})|^2V_N\circ T_N^{-1}\le B_2^2\int g^2\,W_N\circ T_N^{-1}$. Gluing lemma
[proved]: if $(\sigma_N,\omega_N)$ live on $L_N$ with $\|\mathcal H(\cdot\sigma_N)\|_{L^2(\sigma_N)\to L^2(\omega_N)}\le B$ and
$\Sigma:=\sum_{N\ne M}\sigma_N(\mathbb R)\omega_M(\mathbb R)\mathrm{dist}(L_N,L_M)^{-2}<\infty$, then $\|\mathcal H(\cdot\sum\sigma_N)\|^2_{L^2(\sum\sigma_N)\to L^2(\sum\omega_N)}\le2B^2+2\Sigma$
(diagonal terms plus $|\mathcal H(f_N\sigma_N)|\le\mathrm{dist}^{-1}\sigma_N(\mathbb R)^{1/2}\|f_N\|_{L^2(\sigma_N)}$ on $L_M$ and Cauchy–Schwarz in $N$). Here
$\Sigma\le\frac95\sum_{N\ne M}8^{-N-M}4^{\min(N,M)+2}<\infty$.
*Failure of (8.4).* Fix $N\ge4$ and test with $f=\phi W$, $\phi=(3/2)^{k}$ on $T_N(J_z)$ ($z\in Z_k$, $k<N$), $0$ elsewhere, and $g=V\chi_{L_N}$.
On $T_N(S_z)$ (where $\eta\le8^{-N}$, $\mathrm{dist}(\zeta,L_M)\ge2^{-N-3}$ for $M\ne N$): the other copies contribute $\le\frac{9}{35\pi}4^{N+3}$ to $|\nabla W|$
and $\le\frac{9}{35\pi}4^{N+3}\eta$ to $W$; this is at most $\frac3{20}\cdot\frac{s}{\pi r^2}$ (resp. $\frac3{20}\cdot\frac{s\eta}{\pi r^2}$), where $s=8^{-N}s_z$ is the own mass and
$\frac{s}{\pi r^2}\ge\frac{9\cdot2^k}{\pi\rho^2}8^N$ (because $\rho^2\le\frac1{64}<\frac{105}{1280}2^{N+k}$). Together with the own copy's other atoms (another $\frac3{20}$, by
scaling) the perturbations are $\le\frac3{10}$ of the main terms, so $|\nabla W|\ge(\frac45-\frac3{10})\frac{s}{\pi r^2}$, $W\le(\frac{16}9+\frac3{10})\frac{s\eta}{\pi r^2}\le\frac{3s\eta}{\pi r^2}$:
(C1) holds verbatim;
$\partial_\eta$ of the other copies is $\ge0$ there (they are at distance $\ge2\eta$), so (C2) holds for $V$ after scaling; and the other copies
contribute $\le\frac{64}{7\pi}4^N\eta\le V^{(N)}(\zeta)$ (as $V^{(N)}(\zeta)\ge\frac{0.92}{\pi}8^N\eta$ and $N\ge4$), so $g/V\ge\frac12$ on $T_N(S_z)$. By scaling
($P[F\circ T^{-1}]\circ T=P[F]$, $\eta\,dA\mapsto r^3\eta\,dA$, each logarithmic derivative $\mapsto r^{-1}$), the $\mathbb H$-form is
$\ge\frac12c_*\,8^{-N}N$ (the $\frac12$ from $g/V\ge\frac12$), while $\|\phi\|^2_{L^2(W)}=8^{-N}N$ and $\|g\|^2_{L^2(V^{-1})}=\int_{L_N}V=8^{-N}$. Ratio
$\ge\frac12c_*\sqrt N\to\infty$.

### 6.4 Transfer between $\mathbb R$ and $\mathbb T$ [proved]
For $F\in L^1(\mathbb R)$ supported in $[0,1]$ and $f=F\circ\Phi^{-1}$ (so $f\,dm=F\frac{dt}{\pi(1+t^2)}$): with $e^{i\theta}=\Phi(x)$, $e^{i\tau}=\Phi(t)$ one has
$\cot\frac{\theta-\tau}{2}=\frac{1+tx}{x-t}$ and $d\tau=\frac{2dt}{1+t^2}$, so the conjugate function is
$\tilde f(\Phi(x))=\frac1\pi\int F(t)\bigl(\frac1{x-t}+\frac{t}{1+t^2}\bigr)dt$ ($\Phi$ preserves orientation). Hence $Hf\circ\Phi=\frac1\pi\mathcal HF+c_F$ with the
constant $c_F=\frac1\pi\int F(t)\frac{t}{1+t^2}dt-\frac i\pi\int\frac{F(t)}{1+t^2}dt$, $|c_F|\le\|F\|_{L^1(dt)}$. As
$\frac1{2\pi}\le\frac{1}{\pi(1+t^2)}\le\frac1\pi$ on $[0,1]$, $\|f\|_{L^2(w^{-1})}\simeq\|F\|_{L^2(W^{-1})}$, $\|\cdot\|_{L^2(v)}\simeq\|\cdot\|_{L^2(V)}$, and
$\|F\|_{L^1}\le\|W\|_1^{1/2}\|F\|_{L^2(W^{-1})}$, boundedness of $\mathcal H:L^2(W^{-1})\to L^2(V)$ is equivalent to boundedness of $H:L^2(w^{-1})\to L^2(v)$
(same for measures). For $H_0$: $|\frac{w'}{w}||\frac{v'}{v}|dA$ is conformally invariant (each factor $|\Phi'|^{-1}$ against $|\Phi'|^2$ from $dA$),
$f(\Phi\zeta)=P_{\mathbb H}[F](\zeta)$, and $1-|\Phi(\zeta)|\ge\frac12(1-|\Phi(\zeta)|^2)=\frac{2\eta}{|\zeta+i|^2}\ge\frac\eta2$ for $|\zeta|\le1$. So the $\mathbb H$ lower bounds of
Steps C–D give lower bounds for $\|H_0\|$ on $\mathbb T$ up to an absolute factor. $\square$

## 6.5 Numerical evidence [numerical — evidence only, not proof]
Code in `code_A/`, outputs `code_A/n1_output.txt`, `code_A/n2_output.txt` (1–2 threads).
* **N1** (`n1_single_atom.py`; adaptive 2-D quadrature in log-polar coordinates, rel. tol. $10^{-7}$). (a) Cayley transfer: the
  disc Poisson integral of $w=W\circ\Phi^{-1}$ at $\Phi(\zeta)$ agrees with $P_{\mathbb H}[W](\zeta)$ to $10^{-14}$ at random points.
  (b) One smeared atom $W_\delta$, $V=\chi_{[2,3]}$: $R_2(\delta)=G(|V'|^2W_\delta)(i\delta)/V(i\delta)=0.0964,\,0.1574,\,0.2185,\,0.2796,\,0.3407$ for
  $\delta=10^{-2},10^{-4},\dots,10^{-10}$: slope $0.01326$ per unit of $\log\frac1\delta$, matching the model value $\frac1{24\pi}=0.013263$ from
  $|V'(0)|^2=\frac1{144\pi^2}$, $W\approx\frac{\eta}{\pi r^2}$, $G\approx\frac{2\delta\eta}{r^2}$, $V(i\delta)\approx\frac{\delta}{6\pi}$. (c) $R_3(\delta)=G(|W_\delta'|^2V)(iy)/W_\delta(iy)$, $y=0.05$: same slope
  $0.01326$. (The rigorous constants in §5 are far smaller; only the $\log\frac1\delta$ growth matters.)
* **N2** (`n2_cantor_pair.py`; zeros of $\mathcal H\omega$ by Brent's method with a self-similar multipole evaluation of $\mathcal H\omega$, 40
  moments, error $<3^{-40}$; $\omega$ discretised by level-$(N+5)$ midpoints; $\omega_N$ by 10-point Gauss–Legendre per level-$N$ interval;
  norms = square roots of top Gram eigenvalues):

  | $N$ | atoms | $\|\mathcal H\|$, zeros, $\omega$ | zeros, $\omega_N$ | centres, $\omega$ | $\|\mathcal H\omega\|_{L^2(\dot\sigma_N)}$ | $\sum s_za_z^2$ |
  |---|---|---|---|---|---|---|
  | 4 | 15 | 4.3040 | 4.0503 | 4.0874 | 0.972 | 101.4 |
  | 6 | 63 | 4.5361 | 4.3344 | 4.2839 | 1.283 | 156.6 |
  | 8 | 255 | 4.6492 | 4.5208 | 4.4565 | 1.532 | 212.0 |
  | 10 | 1023 | 4.7014 | 4.6307 | 4.6128 | 1.746 | 267.3 |
  | 12 | 4095 | 4.7250 | 4.6815 | 4.7562 | 1.936 | 322.6 |

  With atoms at the zeros the increments decay geometrically (ratio $\approx0.67$; limits $\approx4.74$ for $\omega$ and $\approx4.72$ for $\omega_N$),
  consistent with (LSUT) and with Step A. With atoms at the centres the dual testing quantity grows like $\sqrt{0.31N}$ (its square
  increases by $\approx0.35$ per generation), as the source predicts. The global dual pivotal sum grows by exactly $27.66$ per
  generation (it drives $\|H_0\|\gtrsim\sqrt N$). Observed $\max|z-\dot z|/|G|=0.245$ (levels $\le11$), so $c_0\approx0.25$ (the proof of (F1)
  gives $c_0\ge0.11$, using $u_0=0.1295$ computed numerically; the proof itself needs only $u_0<\frac16$).

## 7. Claim ledger (constructor A)
| id | claim | tag |
|----|-------|-----|
| A1 | Prop. 1: $\sup wv\le\|H\|^2$, so (8.1) is necessary | [proved] (§2) |
| A2 | Prop. 2: one-weight $w=1/v$, $v\in A_2$ ⇒ (8.1)–(8.6) hold | [proved] (§3) |
| A3 | Lemma 4: separated supports ⇒ $H$ bounded, (8.1), (8.4) hold | [proved] (§4) |
| A4 | Thm. 3: one a.c. pair on $\mathbb T$ with $H$ bounded and (8.2), (8.3), (8.5), (8.6) all failing | [proved] (§5) |
| A5 | Cor. 3': $\|H\|\le C$ while constants in (8.2), (8.3), (8.5), (8.6) $\gtrsim\log\frac1\delta$ | [proved] (§5) |
| A5+ | Thm. 3+: the same with $w,v>0$ a.e. | [proved] (§5.1) |
| N1–N2 | log-growth slope $\frac1{24\pi}$ (single atom); bounded $\|\mathcal H\|$ for truncated Cantor pairs at the zeros, growth at the centres | [numerical] (§6.5) |
| A6 | (F1)–(F3), Steps A–D, gluing lemma, transfer | [proved] (§6) |
| A7 | Thm. 5: LSUT measure pair violates (8.2), (8.4) | [conditional on (LSUT) = LSUT Thm `t.example`, published] (§6.2) |
| A8 | Thm. 6: a.c. pair with $H$ bounded and (8.4) failing | [conditional on (LSUT)] (§6.3) |

## 8. Remaining gap / smallest missing lemma
* The only non-elementary input is (LSUT): $\int|\sum_zf(z)s_z(x-z)^{-1}|^2d\omega\le\mathfrak N^2\sum|f(z)|^2s_z$ for the Cantor pair (all
  finitely supported $f$). It is a published theorem, but see the two audit points in §6.1. **Smallest missing lemma** for an
  unconditional Thm. 6: for the pair $(\sigma,\omega)$ of §6.1, (i) $\sup_IP(I,\omega)P(I,\sigma)<\infty$, (ii)
  $\int_I|\mathcal H(\chi_I\sigma)|^2d\omega\le C\sigma(I)$ and (iii) $\int_I|\mathcal H(\chi_I\omega)|^2d\sigma\le C\omega(I)$ for **all** intervals $I$. Given these, the 2014
  characterisation gives (LSUT). (iii) is the delicate one: it is exactly where the atoms must sit at the zeros of $\mathcal H\omega$;
  with atoms at the centres, (iii) for $I=[0,1]$ appears to fail: $\|\mathcal H\omega\|^2_{L^2(\dot\sigma_N)}$ grows by $\approx0.35$ per generation
  [numerical] (N2). Evidence for (LSUT): N2 (norms of the truncations converge, up to $4095$ atoms) [numerical].
* Not addressed: (8.4) with a.e. positive, doubling or $A_\infty$ weights; (8.2)–(8.6) with doubling or $A_\infty$ weights on both sides
  (Thm. 3+ has $w,v>0$ a.e. but very irregular; Prop. 2 shows that the one-weight $A_2$ case satisfies everything). A natural
  next question is whether (8.2)–(8.6) become necessary when both weights are doubling.


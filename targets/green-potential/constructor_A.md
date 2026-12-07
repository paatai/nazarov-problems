# Constructor A — N006 / P011-Q3 (necessity of the NTV Green-potential conditions)

Version 1 (first save). Notation and normalisations as in `NOTE.md` §2. Tags: [proved], [conditional on X], [numerical], [failed].

## 0. Summary of results

* **Prop. 1 [proved].** (8.1) is necessary: $\sup_{z}w(z)v(z)\le\|H\|^2_{L^2(w^{-1})\to L^2(v)}$.
* **Prop. 2 [proved].** One-weight case $w=1/v$, $v\in A_2(\mathbb T)$: all of (8.1)–(8.6) hold, with constants depending only on
  $Q=\sup_z v(z)w(z)$ (and on $[v]_{A_2}$ for (8.4)). So the one-weight case is not decisive.
* **Thm. 3 [proved] (answer to Q(8.2), Q(8.3), Q(8.5), Q(8.6): NO).** There is a pair of integrable weights $w,v$ on $\mathbb T$
  with supports in two disjoint closed arcs (so $H:L^2(w^{-1})\to L^2(v)$ is bounded, and (8.1), (8.4) hold) for which (8.2),
  (8.3), (8.5), (8.6) all fail. Mechanism: $w$ is "point-mass-like" at infinitely many scales; then $G(|v'|^2w)/v$ behaves like the
  logarithmic potential of $w$, which is unbounded. Quantitative form: smeared unit point masses of width $\delta$ give
  $\|H\|\le C$ while the constants in (8.2), (8.3), (8.5), (8.6) are $\gtrsim\log(1/\delta)$.
* **Lemma 4 [proved].** For supports in disjoint closed arcs, (8.1) and (8.4) always hold. Hence (8.4) cannot be refuted this way.
* **Thm. 5 [conditional on the theorem of Lacey–Sawyer–Uriarte-Tuero that their Cantor pair is bounded].** For that pair
  ($v$ = Cantor measure, $w$ = point masses in the gaps), $\|H_0\|=\infty$, i.e. (8.4) fails, and $G(|v'|^2w)=\infty$ at a point.
  (Section 6; a.c. version via truncation is sketched there.)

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
$\|H\|\le C$ uniformly in $\delta\in(0,\frac14)$, while the best constants in (8.2), (8.3), (8.5), (8.6) are $\ge c\log\frac1\delta$ (same
computation with one atom, $a=1$, $\rho=\frac{\sqrt{12/5}}{\pi}\cdot\frac14$ replaced by any fixed small radius). Point-mass limit: for the measure
$w=\delta_{\Phi(0)}$, $G(|w'|^2v)\equiv+\infty$ and $M\equiv+\infty$.

*Remarks.* (1) For bounded weights (8.2), (8.3) always hold: $G(|v'|^2)=\frac\pi4(P[v^2]-v^2)$ (Green's formula, $\Delta v^2=2|\nabla v|^2$), so
$G(|v'|^2w)\le\frac\pi4\|w\|_\infty\|v\|_\infty v$. Thus only the quantitative question (constant vs. $\|H\|$) is meaningful for bounded
weights, and Cor. 3' answers it negatively. (2) Heuristic meaning: where $v\simeq c\,\mathrm{Im}z$ (near $\mathrm{supp}\,w$, away from
$\mathrm{supp}\,v$), $G(|v'|^2w)/v$ is comparable to the logarithmic potential $\int\log\frac1{|x-t|}w(t)dt$ — finiteness of which is
not implied by boundedness of $H$. (3) The weights vanish on large sets; a.e.-positive variants: for the quantitative family add
small constants (boundedness persists, ratios change continuously); a single a.e.-positive pair is not attempted here.

## 6. (8.4): the Lacey–Sawyer–Uriarte-Tuero Cantor pair [conditional]

Source checked: M. Lacey, E. Sawyer, I. Uriarte-Tuero, *A two weight inequality for the Hilbert transform assuming an energy
hypothesis*, J. Funct. Anal. 263 (2012) 305–363, arXiv:1001.4043, section "A Counterexample to the Pivotal Conditions",
Theorem (label t.example): $\omega$ = middle-third Cantor measure on $[0,1]$ ($\omega(I^k_j)=2^{-k}$, $|I^k_j|=3^{-k}$),
$G^k_j$ = open middle third of $I^k_j$, $z^k_j$ = the unique zero of $H\omega$ in $G^k_j$, $\sigma=\sum_{k\ge0}\sum_{j\le2^k}s_k\delta_{z^k_j}$,
$s_k=(2/9)^k$. They prove (via their main theorem, whose energy hypothesis they verify) that $\|H(\sigma f)\|_{L^2(\omega)}\lesssim\|f\|_{L^2(\sigma)}$
(smooth truncations, uniformly). Also, $|z^k_j-\dot z^k_j|\le\theta_0|G^k_j|$ with an absolute $\theta_0<\frac12$ ($\dot z$ = centre); a
self-similarity proof: on $G^k_j$, $H(\omega\chi_{I^k_j})(\dot z+3^{-k}s)=(3/2)^kh(s)$ with $h=H\omega(\frac12+\cdot)$ odd, decreasing, $\pm\infty$ at
$\mp\frac16$, while $|H(\omega\chi_{(I^k_j)^c})|\le A(3/2)^k$ on $G^k_j$ with $A$ absolute. Put $c_0=\frac12-\theta_0$, so
$\mathrm{dist}(z^k_j,E)\ge c_0|G^k_j|$, $|G^k_j|=3^{-k-1}$.

**Theorem 5 [conditional on LSUT Thm t.example].** For $(w,v)=(\sigma,\omega)$ (measures on $\mathbb R$; conditions read in $\mathbb H$):
(i) $G(|v'|^2w)(\frac12+i)=+\infty$ (so (8.2) fails); (ii) $\|H_0\|=\infty$ (so (8.4) fails).

*Proof.* (i) On $D^k_j=\{|\xi-z^k_j|<\frac{c_0}2|G^k_j|,\,0<\eta<\frac{c_0}4|G^k_j|\}$: $\mathrm{dist}(\xi,E)\ge2\eta$, hence
$\partial_\eta v\ge\frac{12}{25\pi}\int\frac{d\omega(t)}{(\xi-t)^2}\ge\frac{12}{25\pi}\frac{2^{-k}}{9^{-k}}$ (only $\omega(I^k_j)$ used, $|\xi-t|\le3^{-k}$); $w\ge\frac{s_k}{\pi}\frac{\eta}{|\zeta-z|^2}$;
$G(\frac12+i,\zeta)\ge\frac8{21}\eta$. Each $D^k_j$ contributes $\ge c\,(81/4)^k(2/9)^k9^{-k}=c\,2^{-k}$; there are $2^k$ of them at level $k$;
the sum over $k$ diverges. (ii) For $f=\phi\sigma$ ($\phi\ge0$ finitely supported on atoms) and $g=\omega$: in a small sector
$\{|\zeta-z|<\rho|G_z|,\ \eta>|\xi-z|\}$ around an atom $z$ of level $k$ the atom dominates $w$ and $\nabla w$ (other atoms contribute
$O(2^k)$ to $|\nabla w|$ and $O(2^k\eta)$ to $w$, versus $s_k/(\pi|\zeta-z|^2)\gtrsim2^k\rho^{-2}$); hence $f\frac{|w'|}{w}\ge\frac{\phi(z)s_k}{8\pi|\zeta-z|^2}$,
$|v'|\ge c\int\frac{d\omega}{(z-t)^2}$, and $(H_0f,\omega)\ge c\sum_z\phi(z)s_za_z$, $a_z=|G_z|\int\frac{d\omega(t)}{(z-t)^2}\ge c'(3/2)^k$. Boundedness of
$H_0$ would give $\sum_z\phi(z)s_za_z\le C\|\phi\|_{L^2(\sigma)}\omega(\mathbb R)^{1/2}$, i.e. $\sum_zs_za_z^2<\infty$; but
$\sum_zs_za_z^2\ge c\sum_k2^k(2/9)^k(9/4)^k=\infty$ (this is the divergent dual pivotal sum of LSUT). $\square$

*A.c. version (sketch, to be completed).* Truncate: $\sigma_N$ = atoms of level $<N$, $\omega_N=(3/2)^N\chi_{K_N}$ (uniform on level-$N$
intervals), atoms smeared to width $\epsilon3^{-N}$. Uniform boundedness given LSUT: $\|H(f\sigma_N)\|^2_{L^2(\omega_N)}\le2\|H(f\sigma_N)\|^2_{L^2(\omega)}
+C\sum_i\omega(I^N_i)P(|f|\sigma_N,I^N_i)^2$ (oscillation of $H(f\sigma_N)$ on $I^N_i$ is $\lesssim P(|f|\sigma_N,I^N_i)$ since atoms are at distance
$\ge c_03^{-N}$), and the last sum is $\le C\|f\|^2_{L^2(\sigma_N)}$ by Cauchy–Schwarz and the explicit bounds $P(\sigma_N,I^N_i)\le C(2/3)^N$,
$\sum_i\omega(I^N_i)P(\sigma_N,I^N_i)\frac{|I^N_i|}{(|I^N_i|+\mathrm{dist}(z,I^N_i))^2}\le C(2/9)^{N-k}$ for an atom $z$ of level $k<N$. Smearing costs
$O(\epsilon)$. Then $\|H_0\|\gtrsim\sqrt N$ for the $N$-th pair; gluing rescaled copies on separated arcs (cross terms controlled by
$\sum_{N\ne M}\|w_N\|_1\|v_M\|_1\mathrm{dist}(J_N,J_M)^{-2}<\infty$) would give a single a.c. pair with $H$ bounded and (8.4) failing.

## 7. Claim ledger (constructor A)
| id | claim | tag |
|----|-------|-----|
| A1 | Prop. 1: $\sup wv\le\|H\|^2$ | [proved] (§2) |
| A2 | Prop. 2: one-weight $A_2$ ⇒ (8.1)–(8.6) | [proved] (§3) |
| A3 | Lemma 4: separated supports ⇒ $H$ bounded, (8.1), (8.4) | [proved] (§4) |
| A4 | Thm. 3: (8.2), (8.3), (8.5), (8.6) not necessary (single a.c. pair on $\mathbb T$) | [proved] (§5) |
| A5 | Cor. 3': quantitative failure ($\log\frac1\delta$) with bounded $\|H\|$ | [proved] (§5) |
| A6 | Thm. 5: LSUT pair (measures) violates (8.2) and (8.4) | [conditional on LSUT Thm t.example] (§6) |
| A7 | a.c. pair with $H$ bounded and (8.4) failing | [conditional on LSUT + sketch in §6 to be completed] |
